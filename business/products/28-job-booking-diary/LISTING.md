# Product 28 — Job Booking Diary & Forward Work Planner (UK roofers and trades)

**File:** `Job-Booking-Diary-and-Work-Planner-UK.xlsx`. Rebuild with `build_booking.py`; it has 8,296 formulas and 0 errors.
Only long-standing Excel functions are used (WORKDAY, NETWORKDAYS, SUMPRODUCT, INDEX, MATCH, SMALL; no macros). Made for desktop
Excel; not tested in Google Sheets or Numbers.
Tabs: Start Here · Dashboard · To do (printable) · Settings · Days off · Jobs (200 rows) · Lists (hidden).

What it does: each job has a team, status (Quoted, Booked, In progress, Finished, Postponed, Cancelled), start date and working
days. The file works out the first working day and the planned finish, skipping weekends and the Days off list (England and Wales
bank holidays 2026–2028 from gov.uk, plus your own). It flags two jobs for the same team on the same days, and lists what's not
done before a start (materials, scaffold or skip, deposit, telling the customer) within the reminder days. Jobs whose dates have
passed are flagged for a status update. The Dashboard has jobs and value by status, deposits not received, working days and weeks
booked ahead per team, each team's next free working day (gaps count) and the day after its last booking, and a 12-week planner of days booked per team per week (amber =
full, pink = more than the working days).

**Worked example (made-up, checked by hand; today Sat 19/12/2026, reminders 10 days):**
- 7 jobs, 2 teams. Booked 4 (£13,030), in progress 1 (£3,100), quoted 1 (£7,200), postponed 1.
- Oak Lane: Mon 04/01/2027, 8 days → finish Wed 13/01. High St (in progress from 14/12, 6 days) → finish Mon 21/12.
- Mill St (22/12, 3 days → 24/12) and Elm Rd (23/12, 2 days → 24/12) are both Team B: CLASH on both. Mill St also: starts in 3 days,
  materials not ordered, £300 deposit not in.
- Team A: 11 working days booked ahead (2.2 weeks); next free working day Tue 22/12 (after High St); free after the last
  booking Mon 18/01/2027. Team B: 5 days (1.0); next free Mon 21/12 (its next job starts 22/12); free after the last booking Tue 29/12
  (25 and 28 Dec are bank holidays).
- Planner (starts next week on a weekend): week of 21/12 has 4 working days; Team B has 5 booked (pink). Week of 28/12 has 3.
- Re-tested on a copy:
  - a Saturday start begins Monday; a Good Friday start (26/03/2027) begins Tuesday 30/03 after Easter Monday; a 3-day job from
    Thu 24/12/2026 finishes Wed 30/12;
  - booked with dates passed, booked but should have started, in progress past the planned finish: each gets its own next step;
  - 13 kinds of broken row (no team, team not in Settings, no start date, days as text, 2.5 days, in progress with a future start,
    scaffold "maybe", customer told as text, price as text) are flagged and left out; a bad Days off row and something typed below row 205 show on CHECKS.
- Independent review (19 Dec): 7 bugs and about 14 smaller points. Fixed:
  - a future date in materials / scaffold / told-the-customer (e.g. the day the scaffold goes up) dropped the whole job from every
    figure; future dates are now fine, and "Not needed" / "N/A" works for materials and scaffold (labour-only jobs);
  - two jobs with the same name were both dropped; names no longer have to be different;
  - "next free day" ignored gaps (Team A showed 18/01 though free from 22/12); it now finds the first working day with no job,
    and "free after the last booking" is shown separately;
  - an error value in Settings reminder days, or pasted into a green Jobs cell, broke the CHECKS box; both are caught;
  - renaming a team silently left its jobs out with CHECKS saying All OK; CHECKS now counts left-out rows and the message says
    "renamed? change it here too"; only booked / in-progress jobs need a valid team;
  - Finished jobs no longer need a start date and working days.
  - Smaller: planner starts with next week at weekends; to-do sorted soonest start first; "Jobs in a clash" wording; "rows to fix"
    overflow line; inserted-row and lost-formula messages name the row and say what to do; A4 paper; Days off note wraps and its
    print stops at the last entry; Lists tab hidden; Start Here says Days off apply to all teams, Mon–Fri only, overrunning jobs.
  - Also found while fixing: a print-area formula with "&" wasn't escaped in the file's XML, which made LibreOffice hang; the
    build now escapes it (products 22–27 checked: their files are valid).
  - Not done: sheet protection; Saturday working (WORKDAY.INTL) — Mon–Fri is stated in the listing and Start Here.
  - Re-tested on copies: worked-example figures as above; each bug's steps now give the right result; 0 formula errors except
    the pasted error values themselves.

## ⚠️ Before listing — Dec
1. Put in your next 4–6 weeks of work. Do the finish dates and the planner match how you actually work (Saturdays?)?
2. Is "weeks booked ahead" the figure you'd tell a customer who asks "how soon can you start"?
3. Screenshots: the Dashboard (planner), the Jobs tab, the To do tab.
4. Print the Jobs and To do tabs once in real Excel: they should stop at the last used row (LibreOffice ignores this).

## Etsy listing
**Title:** Job Booking Diary UK | Roofer Work Planner | Weeks Booked Ahead | Job Scheduler with Bank Holidays | Trades Spreadsheet

**Price:** £6

**Description:**
How far ahead are you booked? When does each job finish if it starts on Monday? Which jobs clash? This booking diary works it out.

• One row per job: team, status, start date and working days
• Planned finish worked out for you, skipping weekends, bank holidays and your own days off
• England and Wales bank holidays 2026–2028 filled in (change them for Scotland or Northern Ireland)
• Clash check: the same team booked on the same days
• Before each start: materials, scaffold or skip, deposit and telling the customer, on a to-do list
• Working days and weeks booked ahead per team, and the next free day
• 12-week planner of days booked per team each week
• Highlights missing or mistyped entries in pink, with a list of what to fix

What you get: 1 × Excel file (.xlsx), made for desktop Microsoft Excel. Instant download.
Working days are Monday to Friday. Finish dates are planning estimates: weather and other delays aren't known in advance.

How it was made: designed for UK roofers and trades. The spreadsheet was built with the help of AI tools.

**Tags (13):** job planner · work scheduler · booking diary · roofer spreadsheet · trades spreadsheet · job scheduling · work diary · builder planner · contractor planner · roofing business · small business uk · self employed uk · spreadsheet template
