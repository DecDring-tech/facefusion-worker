# Product 07 — Trades Quote & Invoice Template (UK) — VAT, reverse charge & CIS

**File:** `Trades-Quote-and-Invoice-Template-UK.xlsx` — 0 formula errors. Tested all modes on the example (£1,800 labour,
£1,750 materials): no VAT £3,550 · VAT 20% £4,260 · reverse charge £3,550 with £710 VAT shown, not added, plus the
reverse-charge wording · VAT + CIS £3,900 · reverse charge + CIS £3,190 (CIS £360 = 20% of labour only).

**Independent review (18 Dec) found 10 problems; all fixed and re-tested on copies (65 formulas, 0 errors):**
- **Serious:** choosing 20% from the CIS drop-down (stored as a number) made the deduction £3.60 instead of £360. The rate now works
  whether it's stored as a number or as text, and a blank rate shows "SET THE CIS RATE".
- **VAT options brought up to date:** the 5% note no longer says energy-saving materials. Installing energy-saving materials in homes
  is zero-rated until 31 March 2027 (HMRC Notice 708/6), so "VAT 0% (zero-rated)" has been added, along with "Reverse charge 5%".
  The sheet now says "one VAT rate per document".
- A red "ENTER YOUR VAT NUMBER" warning shows if VAT is chosen but no VAT number is entered.
- New "Your name (if a sole trader)" field, which prints on both documents.
- A red warning shows if a line isn't marked Labour or Materials (otherwise CIS would be skipped on it).
- A blank quantity counts as 1, so the line no longer disappears.
- Each line is rounded to the penny, so the printed lines add up to the subtotal.
- The How to use tab now says to enter materials at cost and put any mark-up on a Labour line (CIS is taken from any mark-up).
- The quantity format has been fixed, and the header now reads "Unit price £ (ex VAT)".

## ⚠️ Before listing — Dec
1. Make one real quote and one real invoice with it (your details on your copy). 15 min. Also open it once in Google Sheets
   (File → Import) and check the CIS and VAT drop-downs work there, because the listing says it works in Google Sheets.
2. If you or your accountant spot anything an invoice of yours normally has that's missing, tell Claude.
3. Screenshots: Quote (no VAT), Invoice (VAT 20%), Invoice (reverse charge + CIS), My details.

## Etsy listing
**Title:** Trades Invoice & Quote Template UK | VAT, Construction Reverse Charge & CIS Deduction | Roofer Builder Spreadsheet

**Price:** £7

**Description:**
A quote and invoice template made for UK trades — it handles the awkward bits automatically.

• Pick the VAT treatment: not VAT registered, VAT 20%, 5% or 0%, or the construction domestic reverse charge at 20% or 5% (VAT shown but not added, with the required wording)
• Turn on CIS and it takes the deduction off the labour lines only (not materials, plant hire or VAT)
• Mark each line Labour or Materials — subtotals, VAT and amount due calculate themselves
• Your business, bank and VAT details entered once and shown on every quote and invoice (plus your own name if you're a sole trader)
• Red warnings if a VAT number is missing, the CIS rate isn't set, or a line isn't marked Labour or Materials
• Quote includes validity period and a "hidden defects priced separately" note; invoice includes tax point, payment terms and reference
• Prints neatly or saves as PDF

What you get: 1 × Excel file (.xlsx) with Quote and Invoice tabs. Works in Excel and Google Sheets. Instant download.

Please note: a template, not tax advice. Check gov.uk if you're unsure which VAT treatment applies to a job. It does not include the cancellation notice and model cancellation form you must give homeowners for jobs agreed at their home or by phone/email.

How it was made: designed and tested by a UK roofer; the spreadsheet was built with the help of AI tools.

**Tags (13):** invoice template uk · trades invoice · quote template · cis invoice · reverse charge vat · roofer invoice · builder invoice · invoice spreadsheet · self employed uk · vat invoice · spreadsheet template · editable spreadsheet · trades template
