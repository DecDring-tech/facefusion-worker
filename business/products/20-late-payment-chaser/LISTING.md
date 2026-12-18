# Product 20 — Late Payment & Invoice Chaser (UK trades)

**File:** `Late-Payment-Invoice-Chaser-UK.xlsx`. Rebuild with `build_latepay.py`; it has 2,437 formulas and 0 errors.
Only Excel-2007-era functions are used, so it works in any Excel and in Google Sheets.
Tabs: Start Here · Dashboard · Settings · Invoices (200 rows) · Reminder Wording.

**Law used (business customers only):** Late Payment of Commercial Debts (Interest) Act 1998.
- Interest = Bank of England base rate + 8% a year, simple interest. The rate is fixed for the half-year in which
  the debt became late, using the base rate on 31 Dec or 30 Jun.
- Fixed recovery sum per invoice: £40 (under £1,000), £70 (£1,000–£9,999.99), £100 (£10,000+).
- Homeowners are not covered. The sheet shows no interest for them and says why.

**⏳ Rates typed on 18 Dec 2026, and they need checking.** These were the figures in news and commentary sources; none were
checked against gov.uk itself:
- 3.75% for debts that became late in Jan–Jun 2026 and Jul–Dec 2026, so 11.75% to claim.
- 4.00% for Jan–Jun 2027, so 12%. The rate went to 4% on 5 Nov 2026; news reports say it was held on 17 Dec 2026.
  The independent review could not find the 17 Dec outcome on the Bank of England site.

Before listing, check all three rows on gov.uk ("Late commercial payments: charging interest") and the Bank of England site.
Every January and July a new row is needed: buyers are told to add it, and the sheet shows ADD RATE when one is missing.
The Commercial Payments Bill was going through Parliament in 2026. If it becomes law (60-day payment cap, interest that
can't be contracted out of), update the Start Here and Settings wording. Add a "check the late-payment rules" line to the
February re-check.

**Worked example (made-up invoices, as at 18/12/2026, checked by hand):**
- Total still owed £13,220. Of that, £9,640 is late and £3,580 is not due yet. Seven invoices are not fully paid.
- How late: 1–30 days £6,750 (2 invoices); 31–60 days £1,740 (2); over 90 days £1,150 (1, Mr Taylor, 112 days).
- INV-102 (business, £1,260, due 08/11/2026, 40 days late): 1,260 × 11.75% × 40 ÷ 365 = £16.22, plus £70 fixed, so £1,346.22 in total.
- INV-104 (business, £12,400, £6,000 part-paid, due 29/11/2026, 19 days late): 6,400 × 11.75% × 19 ÷ 365 = £39.15, plus £70 fixed.
  The fixed sum is based on the £6,400 that is late, not the £12,400 invoice.
- Four invoices to chase today. Interest £55.37 and fixed sums £140 could be added for business customers. Average 13.5 days
  from invoice to paid in full.

**Edge cases tested on a copy (after an independent review on 18 Dec found 6 bugs, all fixed and re-tested):**
- Missing rate: the rate is looked up for the exact half-year (1 Jan / 1 Jul). If that row is missing, or its rate is blank,
  the invoice shows ADD RATE and the Dashboard counts it. Tested with a debt that became late in Aug 2027 and no Jul 2027 row.
- Text in the rate table no longer breaks other rows. The rate cells only accept 0–20%, so typing 4 instead of 4% is refused.
- Last instalment paid late: £10,000 invoice, £9,000 part-paid, the rest paid 60 days late. Interest is on £1,000 only
  (£19.32, not £193.15), and the fixed sum is £70.
- An amount pasted as text ("£1,260") shows CHECK AMOUNT, with no silent "Paid".
- "As at" a past date (10/10/2026): later invoices are left out, and INV-101 (paid 20/10) counts as still owed. £7,260 owed.
- An invoice date with a time gives whole days late.
- A business invoice with no terms typed uses 30 days (the legal default). Homeowner invoices use your usual terms (14 in the example).
- An invoice that became late on 10/01/2027 uses 12%: £1,000 × 12% × 30 ÷ 365 = £9.86, with a £70 fixed sum.
- £999.99 gets the £40 fixed sum and £1,000 gets £70.
- A row with no invoice date shows ADD DATE and causes no errors.

## ⚠️ Before listing — Dec
1. Check the three interest-rate rows on gov.uk (2 min, see above).
2. Type in 5–10 of your own real invoices (on a copy). Does the Dashboard match what you know you're owed?
   Does "Chase now?" flag the right people?
3. Read the Reminder Wording tab. Is it how you'd actually talk to customers? Change anything that doesn't sound like you.
   The final business reminder mentions the 1998 Act. Leave it out if you're not comfortable with it.
4. Screenshots: Dashboard, Invoices (with the red CHASE cells), Settings rate table.

## Etsy listing
**Title:** Late Payment Tracker UK | Invoice Chaser Spreadsheet | Who Owes Me Money | Trades Debt Tracker | Roofer Builder

**Price:** £7

**Description:**
Chasing money is the worst part of the job. This shows who owes you what, how late it is, and who to chase today.

• One row per invoice: customer, business or homeowner, invoice date, total, payment terms
• Works out the due date, days late and how much is still owed, including part-payments
• Groups what you're owed by how late it is: 1–30, 31–60, 61–90 and 90+ days
• "Chase now?" turns red when it's time to chase again (you choose how often)
• For business customers, it works out the late-payment interest and the fixed £40/£70/£100 sum UK law lets you add
  (Late Payment of Commercial Debts (Interest) Act 1998). Homeowners aren't covered by that law, and the sheet shows no interest for them
• Dashboard: total owed, how much is late, who's been late longest, and the average number of days you wait to get paid
• Polite reminder wording for texts and emails (friendly, second, and final), ready to copy and edit

The interest rate depends on the Bank of England base rate. It's in a table you update each January and July, and the
sheet tells you where to check.

What you get: 1 × Excel file (.xlsx). Works in Excel and Google Sheets. Instant download.
This is a record-keeping tool, not legal advice. Please check the figures and rates before you rely on them. Before taking anyone
to court, read the gov.uk guidance or speak to a solicitor.

How it was made: designed and tested by a UK roofer. The spreadsheet was built with the help of AI tools.

**Tags (13):** late payment uk · invoice tracker · debt tracker · who owes me · unpaid invoices · payment chaser · trades spreadsheet · roofer spreadsheet · builder spreadsheet · small business uk · self employed uk · spreadsheet template · invoice reminder
