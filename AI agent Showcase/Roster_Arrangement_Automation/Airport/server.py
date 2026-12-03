#!/usr/bin/env python3
"""
Roster Copilot backend.

Serves the dashboard and exposes an authenticated API that reads and writes the
roster workbook, so copilot changes can be persisted instead of living only in
the browser session.

Auth: every write requires `Authorization: Bearer <APP_API_KEY>`.
The key is read from .env next to this file (or the APP_API_KEY env var).

Run:
    python server.py                # http://127.0.0.1:8765
    PORT=9000 python server.py
"""
import json
import os
import secrets
import sys
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

try:
    import openpyxl
except ImportError:
    sys.exit("openpyxl is required:  python -m pip install openpyxl")

BASE = os.path.dirname(os.path.abspath(__file__))
ENV_PATH = os.path.join(BASE, ".env")
DEFAULT_WORKBOOK = os.path.join(BASE, "data file_filled_roster_v3.xlsx")
WORKBOOK = os.environ.get("ROSTER_WORKBOOK") or DEFAULT_WORKBOOK
PAGE = "roster_copilot.html"
PORT = int(os.environ.get("PORT", "8765"))

# sheet row, required skill, is_night  (order matches the dashboard's slot list)
SLOTS = [(4, "D", 0), (5, "D", 1), (7, "D", 0), (8, "D", 1), (10, "D", 0), (11, "D", 1),
         (13, "E", 0), (14, "E", 1), (16, "E", 0), (17, "E", 1), (19, "F", 0), (20, "F", 1)]
SHEETS = {"dec": "Roster_Dec", "jan": "Roster_Jan_2027"}
DAYS = 31


def load_key():
    """Read APP_API_KEY from .env, falling back to the environment."""
    if os.path.exists(ENV_PATH):
        with open(ENV_PATH, encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                k, v = line.split("=", 1)
                if k.strip() == "APP_API_KEY":
                    return v.strip().strip('"').strip("'")
    return os.environ.get("APP_API_KEY")


API_KEY = load_key()


def read_roster():
    """Return staff + both month grids from the workbook."""
    wb = openpyxl.load_workbook(WORKBOOK, data_only=False)
    st = wb["Staff"]
    staff = []
    for r in range(2, st.max_row + 1):
        sid = st.cell(row=r, column=2).value
        if not sid:
            continue
        staff.append({
            "id": str(sid).strip(),
            "name": st.cell(row=r, column=1).value,
            "cert": {"D": st.cell(row=r, column=4).value == "Y",
                     "E": st.cell(row=r, column=5).value == "Y",
                     "F": st.cell(row=r, column=6).value == "Y"},
        })
    months = {}
    for key, sheet in SHEETS.items():
        ws = wb[sheet]
        grid = []
        for d in range(1, DAYS + 1):
            row = []
            for srow, _sk, _ni in SLOTS:
                v = ws.cell(row=srow, column=1 + d).value
                row.append(str(v).strip() if v else None)
            grid.append(row)
        months[key] = {"key": "2026-12" if key == "dec" else "2027-01",
                       "name": "December 2026" if key == "dec" else "January 2027",
                       "grid": grid}
    return {"staff": staff, "months": months}


def write_roster(payload):
    """Write one or both month grids back into the workbook."""
    known = {p["id"] for p in read_roster()["staff"]}
    wb = openpyxl.load_workbook(WORKBOOK, data_only=False)
    written = {}
    for key, grid in payload.items():
        if key not in SHEETS:
            raise ValueError("unknown month: %s" % key)
        ws = wb[SHEETS[key]]
        if len(grid) != DAYS:
            raise ValueError("%s: expected %d days, got %d" % (key, DAYS, len(grid)))
        count = 0
        for di, row in enumerate(grid):
            if len(row) != len(SLOTS):
                raise ValueError("%s day %d: expected %d slots" % (key, di + 1, len(SLOTS)))
            for si, val in enumerate(row):
                if val is not None and val not in known:
                    raise ValueError("unknown staff id: %r" % (val,))
                ws.cell(row=SLOTS[si][0], column=2 + di).value = val
                if val:
                    count += 1
        written[key] = count
    wb.save(WORKBOOK)
    return written


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=BASE, **kwargs)

    # ---------- helpers ----------
    def _json(self, code, obj):
        body = json.dumps(obj).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def _authorised(self):
        hdr = self.headers.get("Authorization", "")
        token = hdr[7:].strip() if hdr.startswith("Bearer ") else ""
        if not API_KEY:
            self._json(500, {"error": "no API key configured on the server"})
            return False
        if not token or not secrets.compare_digest(token, API_KEY):
            self._json(401, {"error": "unauthorised", "hint": "send Authorization: Bearer <APP_API_KEY>"})
            return False
        return True

    def log_message(self, fmt, *args):
        sys.stderr.write("%s  %s\n" % (self.log_date_time_string(), fmt % args))

    # ---------- routes ----------
    def do_GET(self):
        # never serve dotfiles (.env holds the API key) or the server source
        if any(seg.startswith(".") for seg in self.path.split("/") if seg) or self.path.startswith("/server.py"):
            return self._json(403, {"error": "forbidden"})
        if self.path == "/api/health":
            return self._json(200, {"ok": True, "workbook": os.path.basename(WORKBOOK),
                                    "keyConfigured": bool(API_KEY)})
        if self.path.startswith("/api/roster"):
            try:
                return self._json(200, read_roster())
            except PermissionError:
                return self._json(423, {"error": "workbook is locked — close it in Excel and retry"})
            except Exception as exc:
                return self._json(500, {"error": str(exc)})
        if self.path in ("/", "/index.html"):
            self.path = "/" + PAGE
        return super().do_GET()

    def do_POST(self):
        if self.path != "/api/roster":
            return self._json(404, {"error": "not found"})
        if not self._authorised():
            return
        try:
            length = int(self.headers.get("Content-Length") or 0)
            payload = json.loads(self.rfile.read(length) or b"{}")
            if "grid" in payload and "month" in payload:
                payload = {payload["month"]: payload["grid"]}
            written = write_roster(payload)
            return self._json(200, {"ok": True, "saved": written,
                                    "workbook": os.path.basename(WORKBOOK)})
        except PermissionError:
            return self._json(423, {"error": "workbook is locked — close it in Excel and retry"})
        except ValueError as exc:
            return self._json(400, {"error": str(exc)})
        except Exception as exc:
            return self._json(500, {"error": str(exc)})


def main():
    if not API_KEY:
        print("WARNING: no APP_API_KEY found in .env — writes will be rejected.")
    if not os.path.exists(WORKBOOK):
        print("WARNING: workbook not found: %s" % WORKBOOK)
    print("Roster Copilot  →  http://127.0.0.1:%d" % PORT)
    print("Workbook        :  %s" % os.path.basename(WORKBOOK))
    print("API key         :  %s" % ("configured" if API_KEY else "MISSING"))
    ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()


if __name__ == "__main__":
    main()
