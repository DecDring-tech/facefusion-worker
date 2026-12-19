# Product 39 — UK Budget Planner spreadsheet (monthly budget, money in & out, savings goals)

**Why this one:** chosen from sales evidence, not from our trade (see `business/DEMAND_EVIDENCE.md`, 19/12/2026). Budget
spreadsheets are the strongest-selling Etsy digital category we found: top shops show 93,000–177,000 sales. Most are made for the US.
This one is made for UK households: £, any 12 months (January–December or April–March), UK bill names, and council tax over 10 months.

**File:** `UK-Budget-Planner.xlsx`. Rebuild with `build_budget.py`; it has 19,373 formulas and 0 errors.
It uses only long-standing Excel functions (SUMIFS, SUMIF, INDEX/MATCH, SUMPRODUCT, TEXT) and no macros. Made for desktop Excel; not tested in Google Sheets or Numbers.
Tabs: Start Here · Dashboard · This month · Money in & out (1,500 lines) · Plan (60 categories) · Actual by month · Savings goals · Settings.

**What it does:**
- **Plan:** up to 60 categories in 6 groups (Income, Bills, Everyday, Fun, Savings, Debt). Each has a usual monthly amount, and any month can be different (no council tax in February and March, a yearly car insurance bill, Christmas).
- **Money in & out:** one line per payment: date, what, category (drop-down) and amount, with a filter on each column. Each line's status says whether it's money in or out, or what's wrong. A minus amount counts as a refund, and the Dashboard points out any minus amounts (many banks show spending as minus numbers).
- **This month:** plan against actual for each group and category, what's left, and pink "OVER by £…" or amber "Nearly all used" flags. Saving or paying off more than planned shows as "£… more than planned", not as overspending.
- **Actual by month:** every category for all 12 months; actual and plan to date (up to the month shown), the difference, and the full-year plan.
- **Dashboard:** money in, spending, saved + debt paid and left over, month by month, to date and for the year (actual and planned); saved + debt paid as a share of money in; the months with more out than in; and a chart.
- **Savings goals:** up to 12 goals; how much a month each needs to reach its target by its date.
- **Checks:** lines dated outside the 12 months, unknown categories, duplicate category names, negative amounts, text in a number, error values, deleted, inserted or cut rows, and typed-over totals are all flagged. None of them are counted silently.

**Not included, and the file says so:** it isn't connected to a bank, it only adds up what you type, and it isn't financial advice.
It points to MoneyHelper (free, government-backed) for debt help.

**Worked example** (made up; 12 months from April 2026, filled in for April–November, showing November):
- Plan: take-home pay £2,450 + Child Benefit £105 (paid every 4 weeks, so June has two payments); rent £950; council tax £165 for 10 months; energy £140; food £420; and so on. Emergency fund £150 and a holiday pot £75 a month; credit card £100.
- November: money in £2,555; bills £1,360 (all on plan); everyday £510.09 of £600; fun £238.16 of £456; left over £121.75 against a planned −£186 (Christmas £350 planned, £140 spent so far). Fuel is flagged "OVER by £1.91".
- To November: money in £20,545; spending £16,879.99; saved + debt £2,525 (12% of money in); left over £1,140.01, against £482 planned to date. One month (September) had more going out than coming in, because of the £512.40 car insurance.
- Goals: an emergency fund of £4,500 by December 2027 with £1,350 saved needs £262.50 a month (counted from today's date, so it changes as time passes).

**How it was checked:**
- **Independent Python model.** Every Plan row's check and yearly plan, every line's status, all 60 × 12 Actual cells, the Dashboard's 12 months × 5 figures, and This month's group totals were compared with it.
- **Random tests.** 80 random workbooks gave 0 differences (40 before the review and 40 after it): 8–45 categories, 150–400 lines each. They included start months from 2025 to 2027, every view month (and an empty one or one outside the 12 months), and missing or invalid groups and lowercase groups. They also had duplicate, padded, upper-case and number names, names with * or < in them, overrides and text in amounts, dates before and after the 12 months, text dates, unknown, padded and wildcard (* ?) categories, minus (refund), text, empty and zero amounts, and 3-decimal amounts. The to-date columns were compared as well.
- **Error values** (=NA(), =1/0) in every kind of input stay in their own row, and the CHECKS line names them.
- **Real LibreOffice row operations.** Each of these is named by CHECKS on the Dashboard:
  - cutting a line and pasting it elsewhere;
  - deleting a Plan row;
  - inserting a row;
  - clearing a row's formulas;
  - typing over an Actual cell, a Dashboard figure or a planned figure;
  - typing below the tables.

- **Independent review (19/12/2026):** 9 findings (5 medium, 4 low, none high). All were fixed and re-tested:
  - a category typed with * or ? no longer slips into another category;
  - "Actual by month" now compares to date with the plan to date, and the Dashboard has "To <month>" and "Full year" rows;
  - saving or paying off more than planned now counts as better, not as "OVER";
  - the label is now "Saved + debt paid ÷ money in";
  - minus amounts count as refunds, with a reminder about bank exports;
  - "Bill Tracker" was taken out of the title and tags (there are no due dates or paid ticks);
  - the buyer-facing description now says it isn't for Google Sheets, Numbers or phones;
  - no false warning when the year hasn't started yet;
  - a filter on Money in & out;
  - better clearing and next-year instructions;
  - validation on Savings goals;
  - drop-down lists written in the standard form.

## ⚠️ Before listing — Dec (about 20 minutes)
1. Open it once in real Excel (desktop, or the free Excel for the web). It has only been checked in LibreOffice so far. There should be no "repair" message, the drop-downs (Group, Category) should work, and the Dashboard should say All OK.
2. Put in one month from your own bank statement (a copy of the file). Does each total match the statement?
3. Screenshots: Dashboard (chart), This month, and Plan. Use the clean file (example data).

## Etsy listing
**Title:** UK Budget Planner Spreadsheet | Monthly Budget, Expense Tracker, Savings Goals & Spending Tracker in £ | Household Budget Template

**Price:** £4

**Description:**
A simple monthly budget made for UK households, in pounds. Plan each month, log what comes in and goes out, and see where your money goes.

• Plan up to 60 categories in 6 groups: Income, Bills, Everyday, Fun, Savings and Debt
• Any month can be different: council tax over 10 months, yearly insurance, Christmas
• Start your year in any month: January, or April for the UK tax year
• Money in & out log with 1,500 lines, a category drop-down and filters
• "This month" page: plan vs actual, what's left, and over-budget flags
• Year view: every category, month by month, against your plan
• Dashboard: money in, spending, saving and left over for each month, with a chart and your savings rate
• Savings goals: how much a month you need to save to hit each target by its date
• Built-in checks flag typos, dates outside your year and categories that don't exist

What you get: 1 × spreadsheet file (.xlsx), made for Microsoft Excel on a computer. It isn't made for Google Sheets, Apple Numbers or phones. Instant download. It comes with made-up example figures so you can see how it works. Clear them and add your own.

Please note: it isn't connected to your bank. You type (or paste) your payments in, without minus signs (a minus amount counts as a refund). It isn't financial advice. For free help with debt, see MoneyHelper.

How it was made: the spreadsheet was built with the help of AI tools, and the formulas were checked against an independent calculation.

**Tags (13):** budget planner · uk budget · monthly budget · budget spreadsheet · budget by month · savings tracker · expense tracker · household budget · money planner · finance planner · spending tracker · budget template · savings goals
