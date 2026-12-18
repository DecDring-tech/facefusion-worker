# Product 22 — Scaffold & Skip Hire Tracker (UK roofers and builders)

**File:** `Scaffold-and-Skip-Hire-Tracker-UK.xlsx`. Rebuild with `build_hire.py`; it has 8,435 formulas and 0 errors.
Only long-standing Excel functions are used (SUMPRODUCT, INDEX, SMALL, COUNTIF; no macros).
Tabs: Start Here · Dashboard · Settings · Hires (300 rows) · Lists.

What it answers: "What is every scaffold, skip and bit of hired kit costing me right now? Which ones need an off-hire call
before the extra weeks start? Which permits run out, and which scaffolds are due an inspection? Did I charge the customer enough?"
There are no tax or legal figures in it, so nothing needs a yearly re-check. The inspection interval is a setting
(7 days to start with) with a pointer to the HSE; the sheet doesn't state the law.

**Worked example (made-up hires, 'today' set to 18/12/2026 on a test copy, checked by hand):**
- 12 Elm Road scaffold: up 02/11, 6 weeks included (£1,150), £95 per extra week. The included hire ended 14/12;
  46 days so far = 4 days over = 1 extra week (part weeks charged as full weeks) → cost so far £1,245 against £1,400 charged.
  Alert: "EXTRA WEEKS: 1 so far (£95). Off-hire it?"
- Elm Road skip: up 07/12, 2 weeks included, permit ends 20/12 → "Included hire ends in 3 days. Permit ends in 2 days."
- 4 Mill Lane scaffold: off-hire asked 15/12 and not down yet, last inspected 08/12 → "Off-hire asked 15/12 (3 days ago), not down yet.
  INSPECTION OVERDUE (last 08/12)." (It is still standing, so the reminder keeps going until it is down.)
- 9 Station Road (finished): up 28/09, down 24/11 = 57 days, 6 weeks included → 15 days over = 3 extra weeks × £90 = £270.
  Cost £1,320 against £1,200 charged → "COST OVER WHAT YOU CHARGED by £120.00" (red).
- 31 Oak Close: booked for 04/01/2027, so it shows as "Booked" with no cost so far.
- Dashboard: 4 on site (2 scaffolds £1,895, 1 skip £280, 1 other £120), £95 of extra weeks running; all 5 hires so far
  cost £3,615 (£365 of it extra weeks) against £3,820 charged.
- Re-tested on copies:
  - Charges stopping on the off-hire date: Mill Lane 22 days; Station Road 53 days = 2 extra weeks = £1,230.
  - Part weeks charged by the day: Elm Road 4/7 × £95 → £1,204.29.
  - 7 broken rows (negative price, down before up, "£150" typed as text, a text date, no date up, no type,
    a future off-hire date) are flagged in the Check column, counted on the Dashboard and left out of the totals.
  - 'Today' moved to 06/01/2027: extra-week, permit-ended, inspection-overdue and no-inspection-logged alerts all appear.
  - The November date filter gives 2 hires, £1,895 cost and £2,150 charged.

- Independent review (18 Dec) found 4 bugs and 12 smaller points. All are fixed and re-tested on copies:
  - A blank "weeks included" cell used to charge every day as extra weeks. It is now flagged: "WEEKS INCLUDED? (0 = weekly hire)".
  - Weekly-only hires used to show as red "extra weeks". Now 0 weeks included = weekly hire:
    - a tower up yesterday is 1 week, £95;
    - one up 7 days with a £20 delivery charge costs £115 and says "Off-hire by 18/12 to avoid another week";
    - weekly charges are not counted as "extra weeks" on the Dashboard.
  - A last-inspection date in the future is flagged (it used to switch the reminder off).
  - A blank "each extra week £" is flagged. Type 0 if there is none.
  - Dates before 2000 or more than 2 years ahead (e.g. a pasted 6) are flagged "DATE LOOKS WRONG". They used to add £264,880.
  - The action list shows red alerts first, then amber, and has 50 rows. In a test with 35 alerts, the overdue inspection was 3rd.
  - Rows that need a check go into the action list as "CHECK THIS ROW: …", so a problem with a row no longer hides its alerts.
  - The inspection reminder now keeps going after an off-hire request until the scaffold is down. "Inspection due TODAY" shows red.
  - Types must match exactly ("Scafold" → TYPE NOT IN LIST), and a cell with only a space no longer counts as a row.
  - Settings, Dashboard-date and >50-alert messages are combined in CHECKS.
  - The helper columns are hidden. Every hire row prints, and the Dashboard prints landscape. A trailing "6." number format is fixed.
  - The drop-down's data validation is written without the leading "=".
  - Start Here now explains weekly hires, inspection after high winds, the day-count check, waste transfer notes, and the other UK registers.

## ⚠️ Before listing — Dec
1. Put in your current and recent scaffold and skip hires (on a copy). Compare the cost with your suppliers' last invoices.
   If they don't match, check how your supplier counts weeks and when it stops charging, and set the Settings to suit.
2. Check the alert wording reads right to a roofer, and that "Other hire" covers towers, hoists and so on the way you'd use it.
3. Screenshots: the Dashboard (with the action list), the Hires tab with the red "cost over" row.

## Etsy listing
**Title:** Scaffold & Skip Hire Tracker UK | Off-Hire Alerts | Permit End Dates | Hire Cost Spreadsheet Roofer Builder

**Price:** £6

**Description:**
Ever paid for an extra week of scaffold because nobody rang to off-hire it? This keeps every scaffold, skip and bit of hired kit on one list.

• One row per hire: job, supplier, date up, weeks included, price, and the charge for each extra week
• Works out the cost so far, the extra weeks being charged, and when the included hire ends
• An action list (shown when you open the file) of anything that needs a call: included hire ending soon, extra weeks running, off-hire asked but not collected,
  a council permit ending, a scaffold inspection reminder you set
• Compares what each hire cost with what you charged the customer, and shows any that cost you more (in red)
• Totals for what's on site now, and for any date range
• Flags rows with a missing or mistyped date or amount, or dates in the wrong order, in red. They're left out of the totals until fixed.

Weekly-only hire (towers, plant) works too: type 0 weeks included and the weekly price.
Settings let you match how your suppliers charge: charges stopping on the off-hire request date or the date it comes down,
and part weeks charged as a full week or by the day.

What you get: 1 × Excel file (.xlsx). Instant download.
The costs are estimates from the dates and prices you type in. Suppliers' terms differ (for example, whether the day it goes up counts as day 1), so check one of your invoices first.
The inspection and permit reminders are reminders only. They aren't an inspection record or safety advice, and they don't replace the HSE guidance or your permit conditions.

How it was made: designed for UK roofers. The spreadsheet was built with the help of AI tools.

**Tags (13):** scaffold hire · skip hire · hire tracker · off hire reminder · roofer spreadsheet · builder spreadsheet · trades spreadsheet · scaffold tracker · job costing · small business uk · self employed uk · spreadsheet template · construction uk
