# Product 35 — VAT Threshold Tracker (UK)

**File:** `VAT-Threshold-Tracker-UK.xlsx`. Rebuild with `build_vat.py`; it has 958 formulas and 0 errors.
Only long-standing Excel functions are used (SUMIFS, SUMPRODUCT, INDEX, MATCH, DATE, TEXT; no macros) plus one chart. Made for
desktop Excel; not tested in Google Sheets or Numbers.
Tabs: Start Here · Dashboard · Settings · Monthly sales (36 months) · Next 30 days.

**Who it's for:** sole traders and small trades businesses that aren't VAT registered and want to see how close they are.

**What it does:** you type each month's taxable sales. It shows:
- the rolling 12-month total, how many months are missing, the % of the threshold and the room left;
- the most you can take next month before going over;
- the register-by date and the registration start date if you go over;
- a rough projection at your last-3-month average;
- a separate "next 30 days alone" check.

Thresholds are Settings cells, not hard-coded.

**Rules used** (checked on gov.uk, 19/12/2026):
- Registration threshold £90,000 for the last 12 months: gov.uk/register-for-vat.
- Register within 30 days of the end of the month you went over. Registration starts on the first day of the second month after. gov.uk's example (over on 15 July → register by 30 August, effective 1 September) matches what the file gives.
- Next 30 days alone: register by the end of the 30 days; registration starts on the date you realised. gov.uk's example (£100,000 contract on 1 May → register by 30 May, effective 1 May) matches what the file gives.
- Taxable turnover includes zero-rated, reduced-rated and domestic reverse charge supplies, and leaves out exempt and out-of-scope sales.
- Deregistration threshold £88,000: gov.uk/register-for-vat/cancel-your-registration.
- Exception: you can apply if you can show your taxable supplies won't go over the deregistration threshold in the next 12 months (gov.uk "Apply for an exception from registering for VAT"). The file points to this and never says you qualify.
- Late registration: VAT is owed from the date you should have registered, and there may be a penalty (gov.uk).

**Worked example** (made up; started trading 6 Jan 2025; 23 months typed, Jan 2025 to Nov 2026):
- Last 12 months: £87,600 (97%), with £2,400 room left.
- Most you can take in December 2026 before going over: £7,600.
- At the last-3-month average of £8,100, it would go over in about December 2026.
- Status: "CLOSE: 97.3% of the threshold. Take £7,600.00 or less next month…".

**How it was checked:** every month's rolling total, months missing, next-month limit, and "OVER" register-by and start dates were compared with an independent Python calculation (calendar months, gov.uk rules). 0 differences across 7 cases:
- the example;
- going over then dropping back under;
- over with the register-by date already passed;
- no start date (earlier months flagged as missing);
- bad inputs;
- two random 36-month sets with different start months.

Also tested in real LibreOffice: a cut row is flagged and not counted; deleted and inserted rows are flagged. Bad inputs flagged include text sales, minus figures, an exempt amount with no sales, an empty month before the latest, a threshold typed as text, and #N/A.

**Independent review (19/12/2026):** 13 findings, all fixed and re-tested.
- The Dashboard reported the latest "went over" month; it now reports the first, which is when the duty to register arose. It also says when you went over more than once.
- A blank month during an over period restarted the dates.
- An empty first month moved with today's date; it is now required.
- A start date part-way through the table gave a false "empty month" warning.
- Wording:
  - when a sale counts: deposits count when received;
  - capital assets (your own van or tools) can be left out;
  - the threshold was £85,000 before April 2024;
  - "take £X or less", shown to the penny;
  - "at least X%" when months are missing;
  - "could be earlier" when months are missing;
  - typed-over Dashboard figures are flagged;
  - the started-after-table check;
  - "gov.uk: VAT is due from the start date".

After the fixes: 0 differences in the 7 original cases, plus the reviewer's 11 cases checked by hand (going over twice, a gap during an over period, a start part-way through, a start before the table, over with months missing, pennies at the limit, before April 2024, close with months missing, an empty first month).

## ⚠️ Before listing — Dec
1. Re-check the £90,000 and £88,000 figures on gov.uk on the day you list (and every April).
2. Put in your own last 12–24 months of sales (from invoices). Does the 12-month total match what you'd expect?
3. Screenshots: the Dashboard and the Monthly sales tab.

## Etsy listing
**Title:** VAT Threshold Tracker UK | Rolling 12 Month Turnover Check | When to Register for VAT | Sole Trader and Trades Spreadsheet

**Price:** £4

**Description:**
The VAT threshold isn't checked once a year. It's your last 12 months of taxable sales, checked at the end of every month. This
spreadsheet keeps that running total for you, so you can see how close you are and plan before you go over.

• Type each month's sales: it works out your rolling 12-month total and the % of the threshold
• Shows the room left and the most you can take next month before going over
• If you go over: the register-by date and the date your registration would start, worked out from the gov.uk rules
• A separate check for one big contract that could take you over in the next 30 days on its own
• A rough projection at your recent average, clearly labelled as a guide, not a forecast
• Notes on what counts (full value before CIS, zero-rated included, exempt and your own van or tools left out) with gov.uk pages to check
• Thresholds are settings you can update when they change
• Flags missing months and mistyped entries

What you get: 1 × Excel file (.xlsx), made for desktop Microsoft Excel. Instant download.
It only adds up what you type. It isn't tax or accounting advice: if you're close to or over the threshold, talk to an accountant.

How it was made: designed for UK sole traders and trades. The spreadsheet was built with the help of AI tools; the rules were
checked against gov.uk in December 2026.

**Tags (13):** vat threshold · vat registration · vat tracker · turnover tracker · rolling turnover · sole trader uk · self employed uk · small business uk · trades spreadsheet · vat spreadsheet · bookkeeping uk · roofer spreadsheet · business tracker
