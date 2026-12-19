# Product 30 — Team Holiday & Leave Planner (UK small firms and trades)

**File:** `Team-Holiday-and-Leave-Planner-UK.xlsx`. Rebuild with `build_holiday.py`; it has 13,327 formulas and 0 errors.
Only long-standing Excel functions are used (SUMPRODUCT, INDEX, MATCH, MID, WEEKDAY, EDATE; no macros, no NETWORKDAYS.INTL). Made
for desktop Excel; not tested in Google Sheets or Numbers.
Tabs: Start Here · Dashboard · Settings · Bank holidays · Staff (30 people) · Leave (500 rows) · Lists (hidden).

What it does: each person has their own working days (Y under Mon–Sun). The file works out holiday for the leave year (5.6 weeks,
28-day cap, pro rata for part-time, starters and leavers by calendar days, plus any extra company days and carry-over), the bank
holidays on their working days (if bank holidays come out of the allowance), holiday taken and booked, and what's left. Leave rows
count only that person's working days and skip bank holidays. Sick, unpaid and other leave are counted separately. Flags:
overlapping rows, leave before joining or after leaving, no working days in the dates, more booked than the allowance, and for
leavers the days built up and not taken (or taken but not built up). The Dashboard shows everyone's balance, who's off today, and a
12-week calendar of how many people are off each day (pink above your limit, grey on bank holidays). England and Wales bank
holidays 2026–2028 (gov.uk) are filled in.

Facts on Start Here, checked on gov.uk on 19 Dec 2026 (holiday-entitlement-rights pages): 5.6 weeks; 28-day cap ("staff working
6 days a week are only entitled to 28 days"); 3 days a week = 16.8 days; bank holidays can be included; first-year accrual 1/12 a
month; gov.uk examples round up to the nearest half day; untaken statutory leave must be paid on leaving; deductions for
over-taken leave only if agreed in writing beforehand; notice = twice the leave plus 1 day (refusal: the length plus 1 day) unless
the contract differs; default leave year starts on the first day of the job; holiday builds up while off sick; irregular-hours and
part-year workers use 12.07% of hours (leave years starting from 1 April 2024), which this file does NOT handle (stated).

**Worked example (made-up, checked by hand; leave year 01/04/2026–31/03/2027, today Sat 19/12/2026, bank holidays included):**
- The leave year has 10 bank holidays (both Easters fall in it: 3 and 6 April 2026, 26 and 29 March 2027).
- Dave (Mon–Fri, 2 days carried over): 30 days; 10 bank holidays; 10 taken (10–21 Aug); 3 booked (29–31 Dec); 7 left; 1 sick day.
- Sam (Mon–Wed): 16.8 days; 6 bank holidays (Mondays only); 3 taken (13–17 July counts Mon–Wed only); half day booked 21/12; 7.3 left.
- Lee (started 01/10/2026): 28 × 182/365 = 13.96; 5 bank holidays; 3 booked (22–24 Dec); 5.96 left.
- Jo (leaving 31/12/2026): 28 × 275/365 = 21.10; 7 bank holidays; 5 taken, 2 booked; 7.1 days built up and not taken, flagged
  for the final pay.
- Calendar (limit 1 off at once): week of 21/12 — Mon 1, Tue 2, Wed 2 (pink: 2 clash days), Thu 1, Fri 25th grey.
- Re-tested on copies: a Mon–Sat worker (capped at 28; 24/12–02/01 = 6 working days, skipping 25 and 28 Dec and 1 Jan; 26 Dec
  and 2 Jan Saturdays count and show on the calendar); a starter on 01/02/2027 working Mondays only (0.91 days, 1 bank holiday:
  flagged "over by 0.09"); a booking across the year end counts only this year's days and is marked "PART"; overlaps, leave
  before joining / after leaving, a misspelt name, Thu–Fri leave for a Mon–Wed worker, half day on a multi-day row, a text last
  day, a duplicate name (any case), no working days ticked and leaving before starting are all flagged and left out; lower-case
  types work; unpaid days count separately.

## ⚠️ Before listing — Dec
1. Put in your real team (or yourself plus one worker) and this year's holidays. Do the balances match what you'd tell them?
2. Do you include bank holidays in the allowance? Try the setting both ways.
3. Screenshots: the Dashboard (balances and calendar) and the Leave tab.

## Etsy listing
**Title:** Staff Holiday Planner UK | Annual Leave Tracker Spreadsheet | Bank Holidays, Part Time Pro Rata | Small Business Team

**Price:** £6

**Description:**
How many days has each of your lads got left? Who's off next week? This planner works it out for a small team.

• Holiday for the year worked out for each person: 5.6 weeks, pro rata for part-time, starters and leavers
• Each person's own working days: a 3-day worker's week off only counts 3 days
• Bank holidays: in the allowance or on top, your choice (England and Wales 2026–2028 filled in)
• Holiday taken, booked and left, plus sick and unpaid days
• Leavers: days built up and not taken, for the final pay
• 12-week calendar of how many people are off each day, pink when too many are off at once
• Flags overlapping bookings, mistyped names and leave after someone's leaving date

What you get: 1 × Excel file (.xlsx), made for desktop Microsoft Excel. Instant download.
Not for workers with irregular hours (they build up holiday as a share of hours worked: use gov.uk's calculator). Not legal
advice: check your contracts and gov.uk.

How it was made: designed for UK small firms and trades. The spreadsheet was built with the help of AI tools.

**Tags (13):** holiday planner · annual leave · leave tracker · staff holiday · holiday tracker · small business uk · employee planner · team planner · bank holidays · rota planner · trades spreadsheet · hr spreadsheet · spreadsheet template
