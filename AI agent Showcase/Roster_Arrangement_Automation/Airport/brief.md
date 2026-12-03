# Duty Roster Brief — Dec 2026 & Jan 2027

**Owner:** Team Manager  
**Last updated:** 3 Dec 2026

## Goal

Produce the monthly duty roster for the team: a 20-person pool covering 3 driver posts, 2 equipment-operator posts and 1 team-leader post, on both day and night shifts, every day of the month. Current scope: **December 2026** and **January 2027**.

The finished roster must be **fully covered** (no empty slot on any day), **skill-legal** (nobody rostered to a post they are not qualified for), **fair** (workload and weekend burden spread evenly), and **rest-compliant** (no one overworked).

## Facts

### Workbook

- File: `C:\Users\ngai0\OneDrive\桌面\classroom work case\data file_filled_roster_v2.xlsx`
- Three sheets: `Staff` (reference only), `Roster_Dec` (December 2026), and `Roster_Jan_2027`  
  (January 2027). Both month sheets use the identical layout and the identical rules below —  
  the only differences are the dates in row 1 and the roster values.

### Staff pool — `Staff` sheet

- 20 staff, rows 2–21.  
  |  |  |  |  |  |  |  
  | --- | --- | --- | --- | --- | --- |
- Columns: `A Name | B Staff ID | C Staff Number | D Driving Skill | E Equipment Operation Skill | F Team Leader Eligibility`
- Skill cells hold `Y` or are blank. Every staff holds **at least 2** of the 3 skills.
- Eligible headcount: **Driving 13 · Equipment Operation 15 · Team Leader 15**
- Staff ID format: **initials** — first letter of first name + first letter of last name (e.g. `Derek Ho` → `DH`). If two staff share the same initials, append a sequence number to the later one (`DH`, `DH2`, `DH3`…). All 20 current IDs are unique, so no suffix is in use.

### Roster layout — `Roster_Dec` sheet

- Row 1: dates. `B1` = 2026-12-01 … `AF1` = 2026-12-31 (**31 day columns, B–AF**).
- Row 2: day-of-week formulas `=TEXT(B1,"ddd")` — do not overwrite.
- Rows 3, 6, 9, 12, 15, 18: blank spacer rows — leave empty.
- Duty rows — 12 slots per day:

| Row     | Position                           |
| ------- | ---------------------------------- |
| 4 / 5   | Driver 1 — Day / Night             |
| 7 / 8   | Driver 2 — Day / Night             |
| 10 / 11 | Driver 3 — Day / Night             |
| 13 / 14 | Equipment Operator 1 — Day / Night |
| 16 / 17 | Equipment Operator 2 — Day / Night |
| 19 / 20 | Team Leader — Day / Night          |

### Workload to fill

- 12 slots/day × 31 days = **372 assignments**.
- Average load: **18.6 duty days per person** across the 20 staff.
- Per post: Driver 186 slots ÷ 13 eligible ≈ 14 each; Equipment Operator 124 ÷ 15 ≈ 8 each; Team Leader 62 ÷ 15 ≈ 4 each.
- Capacity check: 20 staff × 31 days = 620 staff-days available for 372 slots (60% utilisation), so full coverage *with* the rest rules is achievable — no need to bend a rule to get coverage.

### Shifts and calendar

- Day shift 07:00–19:00 · Night shift 19:00–07:00 (12 h). **Confirmed.**
- **No public holidays are treated as special days.** Saturday and Sunday are the only special days, so the fairness rule applies to weekend duty only — public holidays are rostered exactly like an ordinary weekday.
- **December 2026** — 1 Dec is a Tuesday; **8 weekend days**.
- **January 2027** — 1 Jan is a Friday; **10 weekend days**.
- **Month boundary** — the last 3 days of the previous month carry into the next: anyone with 3 consecutive days ending on the last day must rest on the 1st, and a Night shift on the last day bars a Day shift on the 1st.

## Examples

Correct entries — exactly one Staff ID per cell, nothing else:

| Cell  | Meaning                  | Value |
| ----- | ------------------------ | ----- |
| `B4`  | 1 Dec, Driver 1 — Day    | `JW`  |
| `B5`  | 1 Dec, Driver 1 — Night  | `ES`  |
| `C19` | 2 Dec, Team Leader — Day | `QH`  |

Incorrect: `Derek Ho` (name, not ID) · `DH / BC` (two IDs in one cell) · `D.H.` or `dh` (wrong form — uppercase, no punctuation) · a blank cell.

## Standards

The roster is acceptable only when **all** of these hold:

1. **Full coverage** — every one of the 372 duty cells in `B4:AF20` (excluding spacer rows) is filled.
2. **Skill legality** — Driver posts only `Driving Skill = Y`; Equipment Operator posts only `Equipment Operation Skill = Y`; Team Leader posts only `Team Leader Eligibility = Y`. No exceptions.
3. **One duty per day** — a staff appears at most once in any single day column, whatever the post or shift.
4. **Rest rule** — no more than **3 consecutive calendar days** on duty; the 4th day must be off.
5. **No night-to-day turnaround** — a Night shift may not be followed by a Day shift the next day. Night→Night and Day→Night are fine.
6. **Fair distribution** — total duty days per staff within **±2** of the 18.6 average; weekend duties spread evenly, so no one carries a disproportionate share. No public holidays are in scope, so there is no holiday burden to balance.
7. **Continuity** — keep a staff on the same post across consecutive days where the rest rules allow, to reduce handover churn.
8. **Format** — Staff ID only, uppercase initials exactly as they appear on the `Staff` sheet, stored as text.

## Boundaries

- **Do not** invent, rename or substitute a Staff ID. Only the 20 on the `Staff` sheet may be used.
- **Do not** edit the `Staff` sheet, any skill value, any Staff Number, or any staff record.
- **Do not** overwrite row 1 dates, row 2 weekday formulas, column A labels, or the spacer rows.
- **Do not** rename sheets, insert/delete rows or columns, or otherwise change the workbook structure.
- **Do not** write names, notes, colours or comments into duty cells — Staff ID only.
- **Do not** leave a slot blank to satisfy a rest rule. If the constraints genuinely cannot all be met on a given day, **fill the day anyway** and report the exception explicitly in the summary — never a silent blank.
- **Do not** touch any other month's sheet.
- Out of scope: pay rates, overtime, leave balances, transport and HR records. This brief covers rostering only.

## Confirmed decisions

All open questions have been answered by the team manager. These are settled inputs, not assumptions, and they supersede any earlier wording in this brief.

| # | Question               | Answer                                  | Effect on the roster                                                                                                                    |
| - | ---------------------- | --------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------- |
| 1 | Shift windows          | **07:00–19:00 Day / 19:00–07:00 Night** | Confirmed as the 12-hour pattern; no change to slot structure.                                                                          |
| 2 | Public holidays        | **None treated as special**             | Only Sat/Sun count as special days — 8 in Dec 2026, 10 in Jan 2027. Holiday dates are rostered like any weekday.                        |
| 3 | Leave / unavailability | **None**                                | All 20 staff available every day of both months; no carve-outs and no backup pool needed.                                               |
| 4 | Night→day turnaround   | **Prohibited**                          | A Night shift followed by a Day shift the next day is a hard violation (Standards #5). A minimum-rest compromise is **not** acceptable. |
