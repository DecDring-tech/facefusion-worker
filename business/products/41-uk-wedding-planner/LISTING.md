# Product 41 — UK Wedding Planner spreadsheet (budget and payments, guest list and RSVPs, meals, tables, checklist)

**Why this one:** chosen from sales evidence, not from our trade (see `business/DEMAND_EVIDENCE.md` #3, 19/12/2026). Wedding planning
template shops on Etsy show 9,000–25,000 sales, and one shop that started in 2025 reached 652. That's the best sign we found that a new
shop can get going. Buyers have a one-off, urgent need. This one is made for UK weddings: £, register office notice, day and evening guests.

**File:** `UK-Wedding-Planner.xlsx`. Rebuild with `build_wedding.py`; it has 5,986 formulas and 0 errors.
It uses only long-standing Excel functions (SUMIF, SUMPRODUCT, COUNTIF, INDEX/MATCH, SMALL, TEXT) and no macros. Made for desktop Excel; not tested in Google Sheets or Numbers.
Tabs: Start Here · Dashboard · Budget (60 lines) · Guests (300) · Tables (30) · Checklist (100) · Settings.

**What it does:**
- **Budget:** each thing you're paying for has a category, estimate, final price, paid so far and next payment date. It shows still to pay, and flags overdue (pink), due soon (amber) and paid in full (green). It also catches a payment that is more than the price.
- **Guests:** day or evening invitation, RSVP (Yes / No / waiting), meal (up to 6 choices set in Settings), dietary needs and table number. Each guest's status reads "Coming: day", "Waiting for RSVP" or "no meal chosen yet".
- **Tables:** guests on each table, seats left, and pink when a table is over its seats. It also counts day guests who are coming but have no table yet.
- **Checklist:** 31 suggested jobs counted back from the wedding date (weeks before), including giving notice of marriage. Each job is done, overdue or due soon, and you can add up to 100.
- **Dashboard:** days to go; budget, planned cost, over or under, paid, still to pay, the overdue and due-soon amounts, and the earliest unpaid payment date; guest numbers; meal counts; dietary needs to pass on; jobs done and overdue; and a chart of paid and still to pay for each category.
- **Checks:** wrong categories, text in amounts, bad dates, wrong RSVP, meal or table values, error values, deleted, inserted or cut rows, typed-over totals, and typing below the tables. All are flagged on the Dashboard.

**Legal pointer, not advice:** the file says that in England and Wales you give notice at least 29 days before, that the rules differ in
Scotland and Northern Ireland, and to check gov.uk or the council. The 29 days is from gov.uk's "Marriages and civil partnerships in England and Wales" guidance as we understood it. It was not re-read online today.
⏳ Check it on gov.uk before listing.

**Worked example** (made up: Alex & Jordan, Saturday 4 September 2027, "today" set to 19/12/2026, budget £21,000):
- 259 days to go. Planned cost £20,615 (£385 under budget); paid £4,215; still to pay £16,400.
- The DJ's £500 balance was due 01/12/2026, so it shows as overdue (pink).
- 44 day and 12 evening invitations: 27 coming to the day, 7 to the evening only, 3 not coming, and 19 waiting. Meals: beef 7, salmon 8, vegetarian 4, vegan 4, children's 2; 2 day guests haven't chosen yet. 3 dietary needs to pass on.
- Checklist: 6 done, 4 overdue, 1 due soon.

**How it was checked:**
- **Independent Python model.** Every budget line (cost, still to pay, status), the Dashboard money figures and the 17 category totals were compared with it. So was every guest's status, the 8 guest counts, the meal counts, all 30 tables and their status, the no-table count, every checklist "do by" date and status, and the 4 checklist counts.
- **Random tests.** 50 random workbooks gave 0 differences: up to 60 budget lines, 300 guests and 100 jobs each, with 23 of the first 30 having valid settings. They included lower-case and padded values ("day", " beef ", " Cake "), unknown categories, meals and RSVPs, tables 0, 31, 2.5 and "T1", fractional weeks, text amounts, dates before 2000, and duplicate meal names.
- **Error values** (=NA(), =1/0) in all 29 kinds of input stay in their own row. One leak through the guest meal, table and diet helpers, and the Dashboard meal names, was found and fixed.
- **Real LibreOffice row operations.** Each of these is named by CHECKS on the Dashboard:
  - cutting a guest line;
  - deleting a budget row;
  - inserting a checklist row;
  - clearing a row's formulas;
  - typing over a budget, Dashboard or Tables figure;
  - typing below a table.

## ⚠️ Before listing — Dec (about 15 minutes)
1. Open it once in real Excel (desktop, or the free Excel for the web). There should be no "repair" message, the drop-downs should work, and the Dashboard should say All OK.
2. Try it on a made-up (or a friend's real) wedding: 5 suppliers, 10 guests, change the date. Does everything make sense?
3. Screenshots: Dashboard, Guests and Budget. Use the clean file (example data).

## Etsy listing
**Title:** UK Wedding Planner Spreadsheet | Wedding Budget, Guest List & RSVP Tracker, Table Plan, Checklist | Wedding Planning Template in £

**Price:** £5

**Description:**
Plan your wedding in one spreadsheet, made for UK weddings and in pounds.

• Wedding budget: estimate, final price, deposits paid and still to pay, with overdue and due-soon payments flagged
• Guest list for up to 300 guests: day or evening, RSVP, meal choice, dietary needs and table number
• Meal counts and dietary needs to send to your caterer
• Table plan check: guests per table and any table over its seats
• Checklist of 31 jobs counted back from your wedding date (move any of them, or add your own)
• Dashboard: days to go, money, guest numbers, meals and jobs overdue, with a chart
• Built-in checks flag typos and mistakes

What you get: 1 × spreadsheet file (.xlsx), made for Microsoft Excel on a computer. It isn't made for Google Sheets, Apple Numbers or phones. Instant download.
It comes with made-up example details so you can see how it works. Clear them and add your own.

Please note: it's a planning tool, not legal advice. The checklist reminds you to give notice of marriage, but check the current rules for where you're marrying.

How it was made: the spreadsheet was built with the help of AI tools, and the formulas were checked against an independent calculation.

**Tags (13):** wedding planner · wedding budget · guest list · rsvp tracker · wedding checklist · uk wedding · seating plan · wedding spreadsheet · wedding template · table plan · bride to be · wedding organiser · engagement gift
