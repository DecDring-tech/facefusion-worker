# Product 12 — UK Leadwork Calculator (chimney flashings, back gutters, soakers & any lead piece)

**File:** `UK-Leadwork-Calculator-Chimney-Flashings.xlsx` — 530 formulas, 0 errors. Weight uses BS EN 12588 thicknesses
(code 4 = 1.80 mm = 20.41 kg/m²). Example hand-checked: 0.9 m × 0.75 m chimney (back gutter now code 5) + 2 × 1.5 m abutment
pieces → 1.938 m², 42.3 kg; lead £135.21 net, £148.73 with 10% waste (rolls bought would be £274.34); rolls: code 4 — 150 mm ×2,
240/300 mm ×1; code 5 — 450 mm ×1; quote £1,229.66 ex VAT (pieces + waste basis).
With soakers on (100 mm gauge, 65 mm lap): 18 soakers of 190 mm × 180 mm, 2 rolls of code 3 180 mm, quote £1,270.21.

## ⚠️ Before listing — Dec (important for this one)
1. The chimney helper's widths and codes are TYPICAL starting points. **Check them against how you actually do chimneys**
   and LSTA guidance, and tell Claude your usual sizes — they become the defaults. 20–30 min.
2. Run one real chimney job through it and compare the lead you actually used.
3. Screenshots: Chimney helper, Pieces, Order & Quote.

## Etsy listing
**Title:** Leadwork Calculator UK | Chimney Flashing, Back Gutter, Soakers & Lead Roll Estimator | Roofer Spreadsheet

**Price:** £9

**Description:**
Work out the lead for a chimney (or any leadwork) — weight, cost, and an estimate of the rolls to order.

• Chimney helper: enter the chimney width and side length — it suggests the front apron, back gutter, cover flashing, step flashings and soakers (widths and codes editable)
• Add any other pieces: valleys, abutments, dormers, bays
• Weight and cost per piece from the lead code (codes 3–8, BS EN 12588 thicknesses)
• Rolls to order, by width and code, with a waste allowance — each piece has to fit in a roll, and pieces over your maximum length (often 1.5 m) are flagged for splitting
• Checks that flag unknown codes, text in number cells, mm typed instead of metres and widths you don't stock
• Charge lead as the rolls you buy or the pieces used plus waste
• Labour, access, markup, profit, VAT on/off, and a printable customer quote (your costs and profit stay off it)

Opens with an example chimney and example prices — put in your merchant's price per kg.

What you get: 1 × Excel file (.xlsx). Works in Excel and Google Sheets. Instant download.

Please note: an estimating aid — check sizes, quantities and prices before you order or quote. Suggested widths and codes are typical starting points: follow the lead manufacturer's / Lead Sheet Training Academy guidance for piece sizes, maximum lengths, laps and fixing, and HSE guidance on working with lead. It does not include cancellation wording for homeowner quotes — use your trade body's or the legislation.gov.uk model form.

How it was made: designed for UK roofers; the spreadsheet was built with the help of AI tools.

**Tags (13):** leadwork calculator · lead flashing · chimney flashing · roofing calculator · roofer spreadsheet · lead roll · back gutter · lead soakers · roofing estimate · uk roofing · trades spreadsheet · spreadsheet template · editable spreadsheet

## Independent review (18 Dec 2026) — fixed
Lead weights per code were confirmed against BS EN 12588. Fixed:
1. Rolls: each piece must fit in a roll (pieces per roll per row) — 3 × 1.6 m now orders 3 rolls, not 2; pieces longer than a roll and over the max piece length (Lead data B13, default 1.5 m from manufacturer fitting guides) are flagged.
2. Lead cost now includes waste, and you choose "Pieces" (used + waste, default) or "Rolls" (what you buy) — both shown.
3. Unknown codes, text codes ("5 "), widths not stocked and blanks are flagged per row and in a CHECKS box (Order & Quote and a red line on the quote) instead of silently costing £0.
4. Yes/No cells read the first letter and have stop-alert dropdowns; "y" works, anything else is flagged.
5–6. Range validation (chimney 0.2–3 m, piece length 0.05–6 m, widths 50–1000 mm, waste 0–50%, gauge); mm typed instead of m flagged; no #DIV/0!/#VALUE! cascades in the tested cases.
7. Soaker length = gauge + head lap + 25 mm (190 mm for plain tiles, was 275); soaker width 180 mm; back gutter default code 5; "Typical length" wording.
8. New printable Quote tab: business/customer details, date (dd/mm/yyyy), ref, validity, description including the extra pieces, no costs or profit on it.
9. Cancellation pointer (no AI legal wording) and "you are responsible for checking" note; lead safety now points to HSE / manufacturer guidance.
10. Listing: "exactly" and "in a couple of minutes" removed; tag "soakers" → "lead soakers"; "(not VAT registered)" → "No VAT charged".
11–14. Patination oil in sundries; ROUNDed price and VAT; duplicate roll widths flagged; 8 roll widths (180 and 540 added); How-to wording fixed.
