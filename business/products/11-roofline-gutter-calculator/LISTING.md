# Product 11 — UK Fascia, Soffit & Guttering (Roofline) Quote Calculator

**File:** `UK-Fascia-Soffit-Guttering-Quote-Calculator.xlsx` — 170 formulas, 0 errors. Example hand-checked (two 9 m gutter runs,
29 m fascia, 18 m soffit, 2 downpipes × 5.2 m): 7 fascia + 4 soffit + 6 gutter lengths, 4 unions, 32 brackets (26 + 1 extra at each
union and outlet), 4 stop ends, 2 outlets, 6 downpipe lengths (a 5.2 m pipe needs 3 × 2.5 m), 8 clips, 2 shoes, 2 offset sets;
quote £2,534.38 ex VAT (was £2,500.38 before the review fixes, which round per run instead of pooling all runs).

## ⚠️ Before listing — Dec
1. Run one real roofline job through it and compare with your order. Check bracket spacing against the gutter system you use. 20 min.
2. Screenshots: Job tab, Quantities, Quote. Optional later: add it to the Roofer's Business Bundle. Ask Claude, who will update the bundle listing, price and contents together.

## Etsy listing
**Title:** Fascia Soffit Guttering Quote Calculator UK | Roofline Materials Estimator Spreadsheet | Roofer Gutter Template

**Price:** £9

**Description:**
Price a roofline job and get an order list in stock lengths, worked out run by run.

Enter each run (front, back, sides) in metres: fascia, soffit and gutter lengths, plus corners, outlets, stop ends and downpipes. It works out:
• Fascia and soffit boards, gutter and downpipe lengths, with a waste allowance
• Gutter unions, brackets (your spacing, plus extra brackets at joints, outlets and corners if your system needs them), stop ends, outlets and corners
• Downpipe clips, shoes and offset sets
• Allowances for trims, vents and fixings (£ per metre, set by you)
• Labour, strip-out, access, skip, your markup and profit, VAT on/off
• A printable customer quote
• Checks that flag text in number cells, negatives, millimetres typed instead of metres and downpipes with no height

Stock lengths, bracket spacing and prices are all editable for the system you use. Opens with an example job.

What you get: 1 × Excel file (.xlsx). Works in Excel and Google Sheets. Instant download.

Please note: an estimating aid — check the quantities and prices before you order or quote. Follow the gutter and roofline manufacturer's fitting instructions.
It does not include cancellation wording: for homeowner jobs agreed at their home or remotely, use your trade body's or the legislation.gov.uk model cancellation form.

How it was made: designed for UK roofers; the spreadsheet was built with the help of AI tools.

**Tags (13):** guttering calculator · fascia calculator · soffit calculator · roofline quote · gutter quote · roofing calculator · roofer spreadsheet · upvc fascia · trades spreadsheet · roof quote template · uk roofing · spreadsheet template · editable spreadsheet

## Independent review (18 Dec 2026) — fixed
An independent check found 14 issues; all fixed and re-tested on copies (0 formula errors in every case):
1. VAT now reads the first letter (Yes/yes/Y), the dropdown shows an error, and anything else prints "CHECK VAT" instead of claiming "Not VAT registered".
2. Date is a real date and prints dd/mm/yyyy (typed text dates print as typed). 3. Phone/business cells are text, so a leading 0 is kept.
4. Cancellation reminder and "you are responsible for checking" note added to the How-to tab and this listing (no AI-written legal wording).
5–7. Each run row has a Check (text in a number cell, negative, over 50 m = mm typed?, downpipe with no height, height with no downpipes, fittings with no gutter); a CHECKS box on the Job tab, and a red "CHECK BEFORE SENDING" line on the quote.
8. Lengths are rounded up per run (no more pooled under-ordering on short runs); "exact" and "in minutes" removed from the listing.
9. Quote lines and VAT are rounded to the penny, so they add up to the printed total.
10. Quote description is built from what is in the job (a gutter-only job no longer says "fascia (0.0 m)"); new gutter-only strip-out rate; sundries per m of fascia + gutter.
11. Validation with error messages on markup, VAT rate (20 or 20% both work), validity days, stock lengths, spacings and prices; blank spacing gives 0 and a CHECK, not #DIV/0!; negatives are ignored and flagged.
12. Optional extra brackets per joint/outlet/corner (default 1 — set to your system). 13. Trims/vents/fixings now labelled as £/m allowances.
14. Quote prints portrait; the unused D22 cell is replaced by the CHECKS box.
