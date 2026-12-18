# Product 09 — Self-Employed Tax Pot & Irregular Income Planner (England, Wales & NI)

**File:** `Self-Employed-Tax-Pot-Planner-UK.xlsx` — 0 formula errors. Tax maths hand-checked with 2026/27 rUK rates (editable on
the Rates tab): £40,000 profit → income tax £5,486 + Class 4 £1,645.80; £110,000 → £33,432 + £3,456.60 (allowance taper);
£125,140 → £42,516 + £3,759.40. Payments on account and next-January total checked (£5,795.70 in the example). 106 formulas, 0 errors after the review fixes below.

## ⚠️ Before listing — Dec
1. Put in your real figures for last tax year and compare its estimate with your actual tax calculation. 20 min.
2. **Every February/March:** Claude re-checks the rates on gov.uk and updates the file before the new tax year (re-upload the file).
3. Screenshots: Monthly (with the "On track" line), Payments, Budget.

## Etsy listing
**Title:** Self Employed Tax Calculator UK Spreadsheet | Tax Pot Savings Planner, Payments on Account, Irregular Income Budget

**Price:** £8

**Description:**
Helps you plan for the January tax bill. Set up with 2026/27 rates — check gov.uk each year.

Made for UK sole traders (England, Wales & Northern Ireland). Each month, enter what came in (before any CIS deduction), your business expenses and any CIS tax deducted. The planner:
• Estimates your income tax and Class 4 National Insurance for the year (rates editable — check gov.uk each year)
• Tells you how much to put in your tax pot this month, and whether your pot is on track
• Works out your payments on account (31 January and 31 July) and the estimated total due next January
• Irregular-income budget: your monthly needs, a safety buffer target, and a steady "pay yourself" amount for lumpy months
• Handles CIS deductions already taken by contractors (enter your income gross; the CIS counts towards your bill), including the 80% rule for payments on account
• Flags amounts typed as text, and CIS that looks too high for gross income

Opens with example figures so you can see how it works.

What you get: 1 × Excel file (.xlsx). Works in Excel and Google Sheets. Instant download.

Please note: estimates only — not for Scotland or limited companies, and it ignores other income, student loans and pension contributions. It does not cover VAT (if you're VAT-registered, enter figures excluding VAT), Class 2 NI or the trading allowance. It's a savings guide, not a tax return or tax advice.

How it was made: designed for UK self-employed tradespeople; the spreadsheet was built with the help of AI tools.

**Tags (13):** self employed uk · tax calculator uk · tax pot · sole trader uk · self assessment · payments on account · budget spreadsheet · irregular income · tradesman budget · cis tax · money planner · spreadsheet template · uk spreadsheet

## Independent review (18 Dec 2026) — fixed
The tax maths (allowance taper, bands, Class 4, payments on account) was confirmed correct against gov.uk at 8 profit levels. Fixed:
1. CIS: income column now says "BEFORE CIS deduction (gross)", with a red note on the Monthly tab and How-to (entering net + CIS double-counted the deduction — a £60k gross subbie would have saved £0 instead of £1,888.60). A check flags CIS of 25%+ of income.
2. "Set aside this month" is now worked out on the year to date, so CIS and quiet/loss months even out (brackets = over-saved); the on-track test uses the amount owed so far. The lumpy-income case no longer says "Behind by £6,559" against a £1,651.80 bill.
3. Number validation with error messages on all inputs; a CHECKS cell flags text amounts; no #DIV/0!.
4. 80% rule: new Rates input (last year's total before CIS) — payments on account are skipped when over 80% was paid at source, for last year and next year.
5. VAT note (enter ex-VAT; pot doesn't cover VAT returns). 6. Listing: no more "never get caught out", "tax savings" tag → "tax pot", 2026/27 rates named.
7. Months with expenses but no income now count. 8. New "Paid to HMRC out of the pot" column; pot balance is net of it; overpaid payments on account show in brackets with a refund note.
9. How-to notes: 6 April tax year start, Class 2 NI, trading allowance, student loans; profit override accepts a loss.
