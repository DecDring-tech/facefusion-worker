# Product 03 — CIS Subcontractor Tracker (UK Construction Industry Scheme)

**File:** `CIS-Subcontractor-Tracker.xlsx` — 7,200 formulas, 0 errors (rebuilt 18 Dec after the independent review). Example checked against worked examples:
labour = gross − materials; CIS 20% of labour only; tax months 6th–5th (24 Apr → month 1, 8 May → month 2); one statement row per
contractor per month on a new Statements tab; flags "Statement overdue" (after the 19th) and "Paid differs from expected" (£50 short);
year: gross £4,400, materials £800, CIS should be £720 vs £540 on statements entered, net £3,630.
Tax year is a setting (enter 2026 for 2026/27, 2027 for 2027/28), so one file covers any year — list it as "2026/27 & 2027/28".

## ⚠️ Before listing — Dec
1. Put in 2–3 months of your own real CIS payments and statements (on your copy). Do the numbers match your statements? 20 min.
2. Re-check gov.uk CIS guidance is unchanged (rates 20/30/0%, labour only) — Claude will re-check each February.
3. Screenshots: Payments (examples with one red check), Summary.

## Etsy listing
**Title:** CIS Tracker Spreadsheet UK 2026/27 & 2027/28 | Construction Industry Scheme Subcontractor Deductions Log
⏳ Update the tax years in the title each April.

**Price:** £9

**Description:**
Keep track of every CIS payment and deduction — and spot missing statements and short payments before tax return time.

Made for self-employed subcontractors in UK construction (roofers, builders, plasterers, electricians, labourers…).

For each payment, enter the gross amount (ex VAT), the materials part and what you were actually paid. For each monthly payment and deduction statement, enter one row. The tracker:
• Works out the labour part and the CIS that should have been deducted (20%, 30% or 0%)
• Shows what you should have been paid, and flags any difference
• Puts every payment in the right CIS tax month (6th to 5th)
• Shows when each statement is due (the 19th after the tax month) and flags overdue ones
• Compares each monthly statement with your own payments for that contractor and month
• Flags common mistakes: dates or amounts typed as text, wrong rates, payments outside the tax year, contractors not in your list
• Totals by tax month and by contractor, plus year totals to help with your Self Assessment

Set the tax year once (works for 2026/27, 2027/28 and later years). Room for 400 payments, 120 statements and 20 contractors. Opens with 3 example payments and 2 example statements.

What you get: 1 × Excel file (.xlsx). Works in Excel and Google Sheets. Instant download.

Please note: a record-keeping aid, not tax advice and not Making Tax Digital software. Use the figures on your contractors' statements for your tax return, and ask an accountant if unsure.

How it was made: designed for UK trades; the spreadsheet was built with the help of AI tools and the formulas were checked against worked examples. (Change to "tested by a UK roofer" only after Dec's TEST_DAY test — see SHOP_SETUP.md.)

**Tags (13):** cis tracker · cis spreadsheet · subcontractor uk · construction tax · self employed uk · tax return uk · cis deductions · builder spreadsheet · roofer spreadsheet · trades spreadsheet · self assessment · spreadsheet template · editable spreadsheet

## Independent review (18 Dec 2026) — found 12 issues; product rebuilt, all re-tested
1. **Default rate typed as 30% (a number) made CIS 100× too small (£3 instead of £300).** Rates are now read whether typed as 30%, 0.3, 30 or "30%" (tested).
2. **Statements were entered per payment, but HMRC statements are monthly per contractor** — two payments with one £400 statement could count £800. New Statements tab: one row per contractor per month, compared with your payments for that month; duplicates flagged (tested: two £1,000 payments + one £400 statement → £400, OK).
3. **Payments dropped out of totals while showing OK** (5 Apr with a time, text dates, blank dates). Dates now compared as whole days; text/blank dates and other-year dates are flagged in red and counted on the Summary (tested: 5 Apr 2027 09:30 → month 12).
4. **"No statement yet" count was wrong both ways.** Now each payment shows its statement due date (19th after the tax month) and "STATEMENT OVERDUE" only once that date has passed (as-at date in Settings).
5. **Names with * ? ~, leading "<>" or a trailing space broke the by-contractor table.** All matching is now exact (trimmed, case-insensitive); an "Other / not in the list" row and a total that ties to the year totals were added, with a warning (tested).
6. **Bad entries not blocked** (rate 20 → £20,000; "Gross" → #VALUE!; "1,500" as text left out). Validations now stop bad entries; text numbers and bad rates are flagged; no #VALUE! anywhere (tested).
7. **Statement marked received with no CIS showed OK.** Now "ADD THE CIS FROM THE STATEMENT".
8. **Refunds and gross-blank rows.** "REFUND / CREDIT – CHECK IT" and "ADD THE GROSS AMOUNT" flags (tested).
9. **"Red rows" wording / statement due date.** How-to corrected; due dates shown.
10. **CIS wording:** materials, plant hire and consumables at cost; mark-up counts as labour; limited companies reclaim through payroll (EPS), not Self Assessment.
11. **Listing overclaims** ("tested by a UK roofer", "ready for your Self Assessment") toned down.
12. **Rows beyond 401** now give a red warning on the Summary.

⚠️ Not tested in Google Sheets yet — open it there once before listing (7,200 formulas; check it isn't slow).
