# Product 29 — Sole Trader Cash Book with Self Assessment boxes (UK roofers and trades)

**File:** `Sole-Trader-Cash-Book-UK.xlsx`. Rebuild with `build_cashbook.py`; it has 40,687 formulas and 0 errors.
Only long-standing Excel functions are used (SUMPRODUCT, INDEX, MATCH, SMALL, TEXT; no macros). Made for desktop Excel; not tested
in Google Sheets or Numbers.
Tabs: Start Here · Dashboard · Settings · Money in and out (1,500 rows) · Lists (hidden).

What it does: one row per payment in or out for one tax year (6 April to 5 April). Each row gets a category that maps to a box on
HMRC's self-employment pages (2026 forms, for 2025-26: full SA103F boxes 15–16 income, 17–30 expenses; short SA103S boxes 9, 10,
20, 21/22, 38; checked on gov.uk 19 Dec 2026). The Dashboard shows turnover (box 15, including CIS taken off), each expense box
as HMRC's full form wants it (boxes 17–30 the total including any not allowable part, boxes 32–45 that part), box 31 and box 46,
box 47/48, profit after adding back the not allowable part, the same again if equipment bought is treated as an expense, total
CIS for box 81, the short-form figures, CIS taken off subcontractors versus paid over to HMRC, a 13-line month table (April to
March plus 1–5 April), and the money that isn't income or expense (equipment, drawings, own tax, loan repayments, own money,
loans and tax refunds in, transfers). Refunds go in the same category's other column and reduce that box. Rows dated outside
the tax year and broken rows are left out and listed.

Facts on Start Here, checked on gov.uk on 19 Dec 2026: cash basis is "the standard way" for sole traders (traditional accounting is
a choice); under cash basis equipment such as tools and vans is usually claimed as an allowable expense, cars differ; records are
kept at least 5 years after the 31 January deadline; Making Tax Digital for Income Tax applies over £50,000 (2024-25 income) from
6 April 2026, over £30,000 (2025-26) from 6 April 2027 and over £20,000 (2026-27) from 6 April 2028; CIS contractors pay the
deductions they make to HMRC. The file is NOT MTD software and doesn't work out tax, capital allowances or losses.

**Worked example (made-up, checked by hand; tax year 2026-27):**
- Income: £4,000 received + £1,000 CIS taken off (one job) and £180 cash → box 15 £5,180; box 81 / SA103S box 38 £1,000.
- Expenses (total / not allowable / allowable): materials £1,250 (17); sub paid £560 + £140 CIS taken off = £700 (18); fuel £85
  (20); phone £40 / £12 / £28 (23); bank charges £8.50 (26). Box 31 £2,083.50; box 46 £12; allowable £2,071.50.
- Box 47 £3,096.50; profit after adding back box 46 £3,108.50 (= SA103S box 21); £2,788.50 if the £320 ladder is an expense.
- The £140 CIS paid to HMRC in June is shown against the £140 taken off and isn't counted twice. Drawings £1,500 aren't an expense.
- A £600 payment dated 30/03/2026 is flagged "NO: LEFT OUT" (last tax year). Months: April £5,000 / £1,363; May £180 / £708.50.
- First tests on copies: 13 kinds of broken row are flagged and left out; categories typed in lower case or with non-breaking
  spaces are still recognised; 5 April 2027 counts and 6 April doesn't; transfers show in and out; changing the tax year works;
  a typed-over green cell, a bad tax year and text below row 1505 show on CHECKS.
- Independent review (19 Dec): 10 findings, all fixed and re-tested on copies:
  - boxes 17–30 held only the allowable part; HMRC's notes say they're the total, with the not allowable part repeated in
    32–45 (otherwise that part is taxed twice). Now total / not allowable / allowable, with box 47 and the profit after adding
    back box 46 both shown;
  - a tax refund (e.g. a CIS repayment) or a loan received had no category and would have been counted as income: new
    "not income" categories for both, and for loan repayments;
  - refunds: a supplier refund (money in on an expense category) now reduces that box; a customer refund (money out on work
    done) reduces turnover;
  - 1–5 April at the end of the year was added to the first April in the month table: now its own line;
  - short form (SA103S) users got full-form box numbers: the Dashboard now has a short-form block (boxes 9, 10, 20, 21/22, 38),
    and Start Here says the numbers are from the 2026 forms (2025-26) and to check them for the year;
  - equipment bought: profit is now also shown with equipment treated as an expense;
  - CIS taken off a subcontractor now goes on the payment row (so it lands in the right month and year); paying it to HMRC
    later uses its own category and isn't counted again; the Dashboard compares the two;
  - VAT paid / VAT repayment categories (box 30 / box 16, from HMRC's notes), entertaining marked not allowable, loan
    interest only in box 25;
  - CIS taken off is only accepted on work done (box 15) and subcontractor rows;
  - not allowable part now works on equipment (e.g. a van with private use); the profit / loss wording is rounded so it can't
    say "net loss £0.00".
  - Re-tested: 17 new cases (both refunds, tax refund, loan in/out, van with private use, VAT both ways, entertaining, 3 April,
    CIS in the wrong places, an old category name) give the hand-worked figures; 0.30 income against 0.10 + 0.20 + 50 shows
    a £50 loss with no rounding left over.
  - The reviewer filled all 1,500 rows at random: every total matched an independent calculation to the penny; recalc about
    4 seconds.
  - Not done: the 'rows to fix' list is outside the Dashboard's print area (it's on screen in column G).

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
• Categories match the expense boxes on the full self-employment pages (SA103F), with the short-form (SA103S) totals too
• CIS: what you received plus what was taken off goes into turnover; the CIS total for the return is added up for you
• Part-personal costs (like a phone) split into the business part and the personal part
• Pay subcontractors under CIS? The CIS you take off is added in, and checked against what you've paid HMRC
• Refunds from suppliers and to customers go in the same category and reduce the total
• Drawings, your own tax payments, loans, tax refunds, money you put in and transfers kept out of income and expenses
• Profit so far, and a month-by-month table of money in and money out
• Highlights broken or out-of-year rows in pink and amber, with a list of what to fix

What you get: 1 × Excel file (.xlsx), made for desktop Microsoft Excel. Instant download.
This is a record-keeping spreadsheet, not tax advice and not Making Tax Digital software: it doesn't send anything to HMRC or
work out your tax bill, capital allowances or losses. Check figures with HMRC guidance or an accountant.

How it was made: designed for UK roofers and trades. The spreadsheet was built with the help of AI tools.

**Tags (13):** cash book · bookkeeping uk · self assessment · sole trader · self employed uk · cis spreadsheet · tax return uk · expense tracker · income tracker · roofer spreadsheet · trades spreadsheet · small business uk · spreadsheet template
