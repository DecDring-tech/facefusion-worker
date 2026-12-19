# Product 34 — 13-Week Cash Flow Forecast for Trades (UK)

**File:** `13-Week-Cash-Flow-Forecast-Trades.xlsx`. Rebuild with `build_cashflow.py`; it has 14,577 formulas and 0 errors.
Only long-standing Excel functions are used (SUMPRODUCT, INDEX, MATCH, DATE, TEXT; no macros) plus one line chart. Made for
desktop Excel; not tested in Google Sheets or Numbers.
Tabs: Start Here · Dashboard · Settings · Money in (300 rows) · Money out (300 rows) · Lists (hidden).

What it does: money in (how sure: Confirmed / Likely / Hopeful) and money out, one-off or repeating (weekly, every 2 or 4
weeks, monthly, optional end date), spread over 13 weeks from a start date (empty = this week's Monday). Each week: money in
confirmed and likely, money out, net, the week-end balance counting confirmed + likely money in, the balance counting
confirmed only, hopeful money (shown, never counted), and a "look at" flag (over the overdraft limit, overdrawn, below your
buffer, over the limit if likely money is late ("Over limit if likely is late"), or a mid-week dip risk when the week's bills could go before its money in).
Balances are week-end balances, and this is said on the Dashboard and in Start Here. Lowest balance and its week, weeks below the buffer, weeks over the limit, a
balance chart. Monthly repeats on the 31st fall on the last day of shorter months. One-offs dated before week 1 are left out
and flagged. Formula cells are locked (no password) so they can't be typed over; a cut or dragged row, a typed-over
Dashboard figure and inserted or deleted rows are all flagged. No tax or lending rules worked out; Start Here says to check tax and VAT dates and amounts with gov.uk or an
accountant.

**Worked example (made-up, week 1 = 21/12/2026, £3,200 in the bank, £2,000 overdraft, £1,000 buffer):** 11 money-in rows
(one, Taylor £380 dated 10/12, left out and flagged) and 10 money-out rows (weekly wages £650, fuel £90, drawings £400;
monthly van finance £320, insurance £85, phone £45; merchant accounts £2,100 / £1,650 / £1,400; Self Assessment example
figure £4,200 on 31/01). Totals over 13 weeks: in confirmed £10,800, likely £14,650, out £25,120, hopeful £1,620.
Lowest balance £−795 in the week of 01/02/2027 (2 weeks below the buffer, none over the limit); £3,530 at the end of week 13;
counting confirmed money only, £−11,120 by week 13 (the "over limit if likely money is late" flag).
**How it was checked:** all 13 weeks (in confirmed, likely, hopeful, out, both balances) were compared with an independent
Python calculation of the same rules: 0 differences.
**Independent review (19/12/2026):** 9 findings, all fixed and re-tested: the careful-view warning was hidden behind
"below your buffer"; a bill with no type was left out (type is now optional); an empty start date double-counted
payments made earlier in the week (now starts today, and Settings names the exact start); a cut row was counted twice
(now flagged and not counted); typed-over Dashboard figures weren't caught (now locked and checked); no mid-week warning;
blank overdraft limit; tag wording; no fortnightly repeat (added). After the fixes: 0 differences on 2,700 random rows
over 3 start dates (incl. the 2028 leap year) checked day by day, plus cut, drag, delete, insert and typed-over tests. The same comparison passed on copies with monthly repeats from the 31st
(31/01 → 28/02), from 30/11 (30/12, 30/01, 28/02), every 4 weeks, a weekly repeat that started before week 1 with an end
date, lower-case and non-breaking-space entries, an empty start date (this week's Monday), and real LibreOffice row deletes
and inserts (warned). Bad input flagged: a date typed as text, a minus amount, an unknown "how sure" or type, an end date on
a one-off, an end date before the start, #N/A pasted in, a bank balance typed as text.

## ⚠️ Before listing — Dec
1. Put in your real bank balance and the next 3 months you know about (jobs, wages, van, merchants, tax). Does it look right?
2. Screenshots: the Dashboard (with the chart) and the Money in tab.

## Etsy listing
**Title:** 13 Week Cash Flow Forecast UK | Trades Small Business Bank Balance Planner | Money In and Out by Week | Spreadsheet

**Price:** £5

**Description:**
Big payments in and out never land in the same week. This spreadsheet shows your bank balance at the end of each of the next
13 weeks, so you can see a tight week coming while there's still time to chase a customer or move a bill.

• Money in, marked Confirmed, Likely or Hopeful (hopeful money is shown but never counted)
• Money out: wages, materials, van, finance, drawings, tax, VAT, anything
• One-off or repeating: weekly, every 2 weeks, every 4 weeks or monthly, with an optional end date
• Two balances each week: with likely money, and confirmed money only (the careful view)
• Flags weeks below your buffer or over your overdraft limit, and shows the lowest point
• Balances are at the end of each week, with a warning when a week's bills could go out before its money comes in
• A chart of the balance week by week
• Flags missing or mistyped entries, with a check box on the dashboard

What you get: 1 × Excel file (.xlsx), made for desktop Microsoft Excel. Instant download.
It only adds up the dates and amounts you type: it isn't accounting, tax or lending advice and it doesn't connect to your bank.

How it was made: designed for UK roofers and trades. The spreadsheet was built with the help of AI tools.

**Tags (13):** cash flow forecast · cashflow template · bank balance · money planner · small business uk · sole trader uk · trades spreadsheet · roofer spreadsheet · budget planner · weekly budget · self employed uk · business planner · spreadsheet template
