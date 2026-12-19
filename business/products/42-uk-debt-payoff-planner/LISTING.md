# Product 42 — UK Debt Payoff Planner spreadsheet (snowball vs avalanche, debt-free date, month-by-month plan)

**Why this one:** chosen from sales evidence, not from our trade (see `business/DEMAND_EVIDENCE.md` #1, 19/12/2026): UK-specific budget and
money spreadsheets, debt payoff included, were the strongest category found (the biggest shops show 29,000–177,000 sales), and most big shops
are US-made ($, US wording). This one is in £, with UK free-help pointers (MoneyHelper, StepChange, National Debtline, Citizens Advice).
Honest warning from the same report: UK-only shops found so far had 0–1 sales, so this is a test, not a sure thing.

**File:** `UK-Debt-Payoff-Planner.xlsx`. Rebuild with `build_debt.py`; it has 39,369 formulas and 0 errors.
It uses only long-standing Excel functions (SUM, SUMIF, SUMPRODUCT, COUNTIF, INDEX, MIN, MAX, ROUND, DATE) and no macros. Made for desktop Excel; not tested in Google Sheets or Numbers.
Tabs: Start Here · Dashboard · Debts (up to 10) · Snowball (360 months) · Avalanche (360 months).

**What it does:**
- **Debts:** name, what you owe now, APR %, minimum monthly payment, notes; the total you can pay each month and the month you start.
- **Snowball and Avalanche:** month by month for up to 30 years: interest, minimum paid, extra paid and what's left on each debt.
  Both pay every minimum, then put everything left over on one debt at a time (snowball: smallest starting balance first; avalanche: highest APR first).
- **Dashboard:** months to debt-free, the debt-free month, total interest and total paid for each method side by side, one sentence saying which
  saves how much, when each debt is cleared, and a line chart of the total owed until debt-free (it stretches to fit, up to 30 years).
- **Warnings:** if the monthly amount doesn't cover the minimums (it then points to free help, not "pay more"), if a minimum is less than a
  month's interest, if the first month is in the past, or if the debts aren't cleared within 30 years (then the totals say "Not cleared").
- **Typing traps caught:** an APR typed as 0.249 or 24.9% (Excel stores both as 0.249) and a minimum typed as a percentage.
- **Priority bills first:** Start Here and the Debts tab say to keep up with rent or mortgage, council tax, energy, court fines and
  hire-purchase car finance first; the planner is for credit cards, store cards, overdrafts, catalogues, loans and similar.
- **Checks:** text in amounts, rates outside 0–100%, error values, deleted, inserted, cut or cleared rows, and typed-over figures (including a
  hidden month-by-month re-check of the interest). All are flagged on the Dashboard.

**Honest limits (in the file and the listing):** each APR is turned into a monthly rate ((1 + APR)^(1/12) − 1, because a UK APR is a compounded
yearly rate) and rates and minimums stay as typed. Real statements will differ (daily interest, fees, 0% deals ending, minimums that fall
as the balance falls). It's a guide, not financial or debt advice.

**Legal / FCA pointer:** this is a general calculator that works only on what the buyer types; it doesn't recommend a product, a lender or a
debt solution, and it mustn't. Keep the listing free of "get out of debt fast" promises and of any loan or consolidation suggestion (that
could stray into credit promotion or debt advice, which need FCA authorisation). It points to free, regulated help instead.

**Worked example** (made up; £900 a month from January 2027; 6 debts, £14,420 in all):
- Credit card A £3,200 at 24.9% (min £96), store card £650 at 29.9% (£25), car finance £7,400 at 9.9% (£245), overdraft £900 at 39.9% (£30),
  credit card B £1,850 at 19.9% (£55), catalogue £420 at 44.9% (£20).
- Snowball: 18 months, debt-free June 2028, £1,634.04 interest. Avalanche: 18 months, June 2028, £1,594.27 interest.
- "Avalanche saves £39.77 in interest, and both finish in the same month."

**How it was checked:**
- **Independent Python model** of both methods, month by month. It was compared on months to debt-free, total interest and paid, the total owed
  at months 1, 2, 5, 12, 60 and 360, and the payoff month of every debt.
- **Random tests.** 42 random workbooks gave 0 differences (re-run after the review fixes): 1–10 debts, 0% to 99.9% APR, zero balances and minimums, monthly amounts below,
  at and above the minimums, bad values ("lots", 150%, APR 0.249, minimum £0.50, no name), and start months from 2026 to 2030. Some never clear (interest bigger than
  the payments): these show "Over 30 years" and "Not cleared".
- **Error values** (=NA(), =1/0) in the monthly amount, start month and debt rows stay in their own cells. Two leaks (start month into the
  month column; debt names into the schedule headers) were found and fixed.
- **Real LibreOffice row operations,** each named by CHECKS on the Dashboard: cutting a debt row, deleting or inserting a Debts row, clearing a
  row's formulas, typing over a schedule's paid or interest figure, and deleting a schedule row.
- **Independent review (19/12/2026):** confirmed the maths by hand (months 1–3) and found 14 points, all dealt with: APR typed as a % gave
  interest 100× too low with "All OK" (now caught); nothing about priority debts (added); APR ÷ 12 overstated interest by 11–17% at card
  rates (now converted properly); the listing promised an interest warning the file didn't give (added); a monthly amount below the
  minimums showed "Over 30 years" everywhere (now blank, with a free-help message); unreadable schedule print-out (now prints month, paid
  and owed only); a mostly flat chart with one line hiding the other (now stretches to fit; snowball line thicker); "Tracker" in the
  title and a "budget planner" tag (changed); a date before the start when nothing is owed ("Nothing owed"); minimums on £0 debts counted
  (not now); "smallest debt" wording (now "smallest starting balance"); a past start month (note added); "suits you" wording (now
  "compare"). Left as is: TEXT(…,"mmmm yyyy") in one Dashboard sentence may show oddly in non-English Excel.

## ⚠️ Before listing — Dec (about 10 minutes)
1. Open it once in real Excel (desktop, or the free Excel for the web). No "repair" message; the Dashboard should say All OK, and the chart
   should show two lines (if it's blank, tell Claude: Excel may be hiding chart data in hidden columns).
2. Put in two or three real (or made-up) debts from a statement. Does the first month's interest look about right against the statement?
3. Screenshots: Dashboard and Debts. Use the clean file (example data).

## Etsy listing
**Title:** UK Debt Payoff Planner Spreadsheet | Debt Snowball & Avalanche Calculator, Debt Free Date, Credit Card Payoff Plan in £

**Price:** £4

**Description:**
See when you could be debt-free, and compare the two best-known ways to pay debts off, in pounds.

• Up to 10 debts: credit cards, store cards, overdraft, car finance, catalogue, loans
• Snowball (smallest debt first) and avalanche (highest interest first), side by side
• Your debt-free month and the total interest with each method
• Month-by-month plan for each debt: interest, minimum, extra and what's left
• When each debt is cleared, and a chart of what you owe falling
• Warnings if your monthly amount doesn't cover the minimums, or a minimum doesn't cover its interest
• Reminds you to keep up with priority bills (rent, council tax, energy) first
• Built-in checks flag typos and mistakes

What you get: 1 × spreadsheet file (.xlsx), made for Microsoft Excel on a computer. It isn't made for Google Sheets, Apple Numbers or phones. Instant download.
It comes with made-up example debts so you can see how it works. Clear them and add your own.

Please note: it's a simple calculator, not financial or debt advice. Each APR is turned into a monthly rate, so real statements will differ a little. If you're struggling with debt, free and confidential help is available from MoneyHelper, StepChange, National Debtline and Citizens Advice.

How it was made: the spreadsheet was built with the help of AI tools, and the month-by-month results were checked against an independent calculation.

**Tags (13):** debt payoff · debt snowball · debt avalanche · debt tracker · debt free · payoff planner · credit card payoff · debt calculator · uk debt planner · money planner · debt spreadsheet · finance planner · snowball method
