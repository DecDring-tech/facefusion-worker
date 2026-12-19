# Product 29 — Sole Trader Cash Book with Self Assessment boxes (UK roofers and trades)

**File:** `Sole-Trader-Cash-Book-UK.xlsx`. Rebuild with `build_cashbook.py`; it has 36,152 formulas and 0 errors.
Only long-standing Excel functions are used (SUMPRODUCT, INDEX, MATCH, SMALL, TEXT; no macros). Made for desktop Excel; not tested
in Google Sheets or Numbers.
Tabs: Start Here · Dashboard · Settings · Money in and out (1,500 rows) · Lists (hidden).

What it does: one row per payment in or out for one tax year (6 April to 5 April). Each row gets a category that maps to a box on
HMRC's self-employment pages (SA103F 2026: boxes 15–16 income, 17–30 expenses; checked on gov.uk 19 Dec 2026). The Dashboard shows
turnover (box 15, including CIS taken off), each expense box with the allowable and the not-allowable (personal) part, box 31 and
box 46 totals, net profit or loss before capital allowances (box 47/48), total CIS deductions for box 81, a month-by-month table,
and the money that isn't income or expense (equipment bought, drawings, own tax paid, own money in, transfers). Rows dated outside
the tax year and broken rows are left out and listed.

Facts on Start Here, checked on gov.uk on 19 Dec 2026: cash basis is "the standard way" for sole traders (traditional accounting is
a choice); under cash basis equipment such as tools and vans is usually claimed as an allowable expense, cars differ; records are
kept at least 5 years after the 31 January deadline; Making Tax Digital for Income Tax applies over £50,000 (2024-25 income) from
6 April 2026, over £30,000 (2025-26) from 6 April 2027 and over £20,000 (2026-27) from 6 April 2028; CIS contractors pay the
deductions they make to HMRC. The file is NOT MTD software and doesn't work out tax, capital allowances or losses.

**Worked example (made-up, checked by hand; tax year 2026-27):**
- Income: £4,000 received + £1,000 CIS taken off (one job) and £180 cash → box 15 £5,180; box 81 £1,000.
- Expenses: materials £1,250 (17); sub paid £560 + £140 CIS paid to HMRC = £700 (18); fuel £85 (20); phone £40 with £12
  personal → £28 (23) and £12 not allowable; bank charges £8.50 (26). Box 31 £2,071.50; box 46 £12.
- Net profit before capital allowances £3,108.50. Ladder £320 shown separately; drawings £1,500 not an expense.
- A £600 payment dated 30/03/2026 is flagged "NO: LEFT OUT" (last tax year). Months: April £5,000 / £1,363; May £180 / £568.50; June
  £0 / £140.
- Re-tested on copies: 13 kinds of broken row (money in and out on one row, no amount, an income category with money out, CIS on
  an expense, not-allowable part bigger than the amount, text or minus amounts, text dates, an error value, a category not in the
  list, own-money-in typed as money out, a lone description) are flagged and left out; a category typed in lower case with extra
  or non-breaking spaces is still recognised; 5 April 2027 counts, 6 April 2027 is left out; transfers show in and out; changing
  the tax year to 2025 picks up only the 30/03/2026 row; a typed-over green cell, a bad tax year and text below row 1505 show on
  CHECKS.

## ⚠️ Before listing — Dec
1. Put in one real month from your bank statement. Do the categories fit how you (or your accountant) sort things?
2. Ask your accountant whether they'd accept these box totals, and whether they'd rather have VAT in or out.
3. Screenshots: the Dashboard (box table and months) and the Money in and out tab.
4. Print the Money in and out tab once in real Excel: it should stop at the last used row (LibreOffice ignores this).

## Etsy listing
**Title:** Sole Trader Cash Book UK | Self Assessment Box Totals | CIS Bookkeeping Spreadsheet for Roofers and Trades | Tax Year

**Price:** £6

**Description:**
At the end of the tax year, do you hand your accountant a carrier bag of receipts? This cash book sorts every payment into the
same boxes as the self-employment pages of the Self Assessment return as you go.

• One row per payment in or out, for one tax year (6 April to 5 April)
• Categories match the SA103 expense boxes (materials, subcontractors, van and travel, phone, insurance and more)
• CIS: what you received plus what was taken off goes into turnover; the CIS total for the return is added up for you
• Part-personal costs (like a phone) split into the business part and the personal part
• Drawings, your own tax payments, money you put in and transfers kept out of income and expenses
• Profit so far, and a month-by-month table of money in and money out
• Highlights broken or out-of-year rows in pink and amber, with a list of what to fix

What you get: 1 × Excel file (.xlsx), made for desktop Microsoft Excel. Instant download.
This is a record-keeping spreadsheet, not tax advice and not Making Tax Digital software: it doesn't send anything to HMRC or
work out your tax bill, capital allowances or losses. Check figures with HMRC guidance or an accountant.

How it was made: designed for UK roofers and trades. The spreadsheet was built with the help of AI tools.

**Tags (13):** cash book · bookkeeping uk · self assessment · sole trader · self employed uk · cis spreadsheet · tax return uk · expense tracker · income tracker · roofer spreadsheet · trades spreadsheet · small business uk · spreadsheet template
