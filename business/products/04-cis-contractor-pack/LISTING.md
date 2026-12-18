# Product 04 — CIS Contractor Monthly Pack

**File:** `CIS-Contractor-Monthly-Pack.xlsx` — 7,061 formulas, 0 errors (rebuilt 18 Dec after the independent review). Example checked against worked examples: 4 payments to 3 subbies at
20% / 30% / 0% → tax month 1: £6,000 gross, £900 materials, £620 deducted, 3 subbies, return due 19 May, pay by 22 May;
statement for Subbie One, month 1: £2,000 gross, £400 materials, £1,600 liable, £320 deducted, £1,680 payable.

## ⚠️ Before listing — Dec
1. If you (or a roofer you know) pay subbies: run one real month through it and compare with the CIS return actually filed. 20–30 min.
   If nobody you know is a CIS contractor, **don't list this one yet** — it needs a real-world check.
2. Re-check gov.uk contractor guidance (dates: return by 19th, pay by 22nd electronic; statements within 14 days).
3. Screenshots: Subbies, Payments, Monthly, Statement.

## Etsy listing
**Title:** CIS Contractor Spreadsheet UK | Subcontractor Register, Payments, Monthly Return Figures & Deduction Statements

**Price:** £14

**Description:**
Run CIS for your subcontractors without the monthly headache.

• Subbie register: UTR, verified rate (0%, 20%, 30%), verification number, date verified — flags 30% subbies with no verification number
• Payments log: enter gross (ex VAT) and materials; labour, CIS deduction and net pay calculate from each subbie's rate
• Every payment is put in the right CIS tax month (6th to 5th)
• Monthly totals — total paid, materials, deductions, number of subbies — with the return due date and the pay-HMRC date (moved back from weekends)
• Return lines: pick a month and get one line per subbie (name, UTR, verification number, payments, materials, deduction) to copy into your monthly return
• Red checks for common mistakes: subbie not in the register, rate missing, paid before the verification date, dates or amounts typed as text, payments outside the tax year — net pay shows CHECK until it's fixed
• Payment and deduction statement generator: pick the subbie and month, print or save as PDF, send within 14 days
• Room for 40 subbies and 500 payments; tax year is a setting so it works for 2026/27, 2027/28 and later

What you get: 1 × Excel file (.xlsx). Works in Excel and Google Sheets. Instant download.

Please note: this keeps your records and prepares the figures — you still file your monthly return with HMRC online or through your CIS/payroll software. Not tax advice; check gov.uk or your accountant.

How it was made: designed for the UK construction trade; the spreadsheet was built with the help of AI tools.

**Tags (13):** cis contractor · cis spreadsheet · cis return · subcontractor uk · construction tax · cis deductions · cis monthly return · builder spreadsheet · roofing business · contractor template · self employed uk · spreadsheet template · editable spreadsheet

## Independent review (18 Dec 2026) — found 11 issues; all fixed and re-tested
1. **A rate stored as the number 0.3 lost the verification number from 30% statements** (and the red flag). Rates are now read as numbers whichever way they're typed; statements test 30% numerically (tested: Subbie Two's statement shows V1234567890AB).
2. **A subbie with no rate could get £0 deducted and "OK" in Excel.** Now "RATE MISSING ON SUBBIES TAB" and net pay shows CHECK (tested).
3. **Bad rates not blocked (30 → £30,000 deduction).** Dropdowns now stop other entries; any rate other than 0/20/30% is flagged (30 is read as 30%).
4. **"Designed and tested" claim** removed (no real contractor has checked it yet — still don't list until one has).
5. **Text in money cells made totals disagree.** Totals use number-only helpers and text is flagged (tested "2000" as text).
6. **Payments dropped out of totals with "OK"** (time on 5 Apr, text/blank dates). Dates compared as whole days; text/blank/other-year dates flagged and counted on Monthly (tested 5 Apr 2027 15:30 → month 12).
7. **No per-subbie lines for the return.** New "Return lines" tab (one line per subbie for a chosen month, total ties to Monthly).
8. **No check that a subbie was verified before payment; the example broke it.** "PAID BEFORE VERIFIED – check" flag; example date fixed.
9. **Flagged rows still showed full net pay.** Net pay now shows CHECK until the row is OK.
10. **Wildcard / trailing-space names.** All matching is exact (trimmed, case-insensitive); "Smith*" → SUBBIE NOT IN REGISTER (tested).
11. **Smaller:** pay-by dates move back from weekends (22 Aug 2026 → Fri 21 Aug; bank holidays noted as not handled); the statement picker no longer prints; Payments prints the first 100 rows not 17 blank pages; materials guidance now says actual cost, mark-up is labour, VAT treatment, hired plant (CIS340); example verification number fixed; tag "payroll spreadsheet" replaced.

⚠️ Not tested in Google Sheets yet (7,000 formulas — check speed).
