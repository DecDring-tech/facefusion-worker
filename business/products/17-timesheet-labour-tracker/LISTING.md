# Product 17 — Trades Team Timesheet & Labour Cost Tracker

**File:** `Trades-Timesheet-and-Labour-Cost-Tracker.xlsx`. Rebuild with `build_timesheet.py`; it has 9,727 formulas and 0 errors.
It uses MINIFS and MAXIFS (first and last day on a job), so it needs Excel 2019 / Microsoft 365 or Google Sheets.

**Worked example (made-up people, checked by hand):**
- Rates: A is an employee at £15.50/h. B is a subcontractor at £180/day (8-hour day). C is a subcontractor at £22/h.
- Week of Mon 07/12/2026:
  - A: 15.5 h = £240.25.
  - B: 12 h = 1.5 days = £270.
  - C: 6 h = £132.
  - Total: 33.5 h, £642.25.
- Jobs:
  - J101: 20 h, 2 people, £366.
  - J102: 13.5 h, 3 people, £276.25.
  - J103: 8 h, 1 person, £124 (the following week, so not in that week's pay).
- With 20% employer on-cost: J101 = (124 + 62) × 1.2 + 180 = £403.20. J102 = £287.10. J103 = £148.80. All correct.
- Edge cases (fixed 18 Dec after review): if hours per day is blank, it shows "SET HOURS/DAY" instead of errors (and the cell rejects 0 or blank). Typing a job ref twice is flagged and no longer distorts the check.
- Checks: a name not on the Team tab shows "NOT IN TEAM" and is counted. Hours with no job ref are counted.
- Speed: "People per job" uses a running helper column on the timesheet, not a big array formula, so 1,500 lines stay quick.

Deliberately **not** payroll. It gives gross pay from hours × rate. It points to PAYE, holiday pay, minimum wage, CIS and the
gov.uk employment status check, and does no tax maths. There are no rates in it that go out of date.

## ⚠️ Before listing — Dec
1. Put in last month's real hours for your team (or yourself plus a labourer). Do the weekly pay and per-job totals match what you paid?
2. Is a day-rate person working a half day handled the way you'd pay it (hours ÷ 8 × day rate)? If you pay half days differently, say so.
3. Screenshots: Weekly Pay, Jobs, and the Timesheet with the name drop-down open.

## Etsy listing
**Title:** Timesheet Spreadsheet UK | Labour Cost per Job Tracker | Weekly Pay Hours | Builder Roofer Trades Team

**Price:** £7

**Description:**
Know exactly what your labour cost on every job, and what everyone's owed each week, without a paper diary.

• Team list: employees and subcontractors, paid per hour or per day
• Timesheet: one quick line per person per job per day. Pick the name from a drop-down
• Weekly pay: type any date and see each person's hours, days and gross pay for that week
• Labour by job: total hours, number of people, labour cost and first/last day on each job
• Optional employer on-cost % (employer NI, pension, holiday pay) added to job costs
• Built-in checks: names not on your team list, hours with no job ref

What you get: 1 × Excel file (.xlsx). Works in Excel 2019 / Microsoft 365 and Google Sheets (older Excel versions aren't supported). Instant download.
It shows gross pay only. It is not payroll software, and doesn't work out tax, NI or CIS deductions.

How it was made: designed and tested by a UK roofer. The spreadsheet was built with the help of AI tools.

**Tags (13):** timesheet template · labour cost · job costing · weekly timesheet · trades spreadsheet · builder spreadsheet · roofer spreadsheet · subcontractor log · staff hours · small business uk · spreadsheet template · editable spreadsheet · time tracker
