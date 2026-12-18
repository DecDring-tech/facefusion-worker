# Product 01 — UK Pitched Roof Quote & Materials Calculator

**File:** `UK-Pitched-Roof-Quote-Calculator.xlsx` (Excel; opens in Google Sheets). 129 formulas, 0 errors (checked by recalculation),
example job checked against worked examples: 87.9 m² roof → 935 tiles, 66 battens (16 courses × 9 m × 2 slopes + 10% waste), 3 membrane rolls, 24 ridge tiles (now with waste), quote £7,607 (was £7,534 before the review fixes).

## ⚠️ Before listing — Dec must do this (Etsy rules since 22 Oct 2026, see `../../03-marketplace-products-research.md`)
1. **Use it on one real job** (or a recent one you priced by hand) and compare quantities with what you actually ordered. 20–30 min.
2. Fix anything that's off for how you work — tell Claude what, and it will update the file.
3. Replace the Tile data figures with the data-sheet figures of 2–3 tiles you really use (optional but better).
4. Take 4–5 screenshots (Job tab filled in, Quantities tab, Quote tab, Tile data tab, the file on a phone in Sheets).
5. List it with the AI disclosure below — that line must stay in.

## Etsy listing

**Title (≤140 chars):**
UK Roofing Quote Calculator Spreadsheet | Pitched Roof Materials, Tiles, Battens, Membrane | Roofer Spreadsheet Template

**Price:** £12 (Etsy adds VAT for UK/EU buyers on top).  **Launch price option:** £9 for the first 2 weeks — only if it's a genuine time-limited sale using Etsy's sale tool.

**Description:**
Work out a pitched roof's materials list and a customer-ready quote from your own measurements and prices — designed for UK roofers.

Enter each slope (width, run and pitch, or a measured rafter length), your ridge, hip, valley, eaves and verge lengths, and pick your tile or slate. The calculator works out:
• Roof area for gable and hipped slopes (pitch-corrected)
• Tiles/slates needed (from cover width and gauge — editable for your product), with your own price per tile type
• Plain tiles and slates: extra eaves and top courses, and tile-and-a-half / slate-and-a-half for the verges
• A hip length helper (true hip length from plan run and pitch)
• Battens (worked out course by course, in lengths), membrane (in rolls), ridge & hip tiles
• Dry ridge, dry verge, eaves, valleys, lead
• Labour, strip-out, scaffold and skip costs
• Your markup, your profit, and VAT on/off (for VAT-registered and non-registered traders)
• A printable customer quote with your business details and exclusions (e.g. rotten timbers priced separately)

Includes typical data for large and small interlocking concrete tiles, plain tiles, natural slate 500×250 and 600×300, and fibre cement slate, plus a pitch check that warns if a slope is below the typical minimum pitch for the tile chosen, and a Checks box that flags missing prices, a tile type that isn't in the list, numbers typed as text and slopes with no area.

You enter YOUR merchant prices once — the file opens with an example job and example prices so you can see how it works.

What you get: 1 × Excel file (.xlsx). Works in Microsoft Excel and Google Sheets (free). Instant download.

Please note: this is an estimating aid. You are responsible for checking quantities and prices before you quote. It does not include the cancellation notice you must give homeowners for jobs agreed at their home. Always check on site and follow the manufacturer's fixing specification and BS 5534. Tile sizes and gauges in the file are typical values — edit them to match your product.

How it was made: designed for UK roofers; the spreadsheet was built with the help of AI tools and the formulas were checked against worked examples. (Change to "designed and tested by a UK roofer" only after Dec's TEST_DAY test — see SHOP_SETUP.md.)

Digital download — no physical item will be sent.

**Tags (13, ≤20 chars each):**
roofing calculator · roofer spreadsheet · roof quote template · roofing estimate · tile calculator · batten calculator · roofing business · trades spreadsheet · builder template · uk roofing · quote template · editable spreadsheet · roofing materials

**Category:** choose the closest "templates / spreadsheets" digital category Etsy shows when you type "spreadsheet template".
**Who made it:** I did (with AI assistance disclosed) · **What is it:** A finished product · **When was it made:** 2020–2026.

## Also list on
- Gumroad / Payhip (same text) — link from Dec's own Facebook/roofer groups where allowed.
- Bundle later: "Roofer's Business Bundle" (products 01, 02, 05, 07, 08) at £29.

## Independent review (18 Dec 2026) — found 11 issues, all fixed and re-tested
An independent reviewer tried to break the file. What it found and what changed:
1. **A tile type not in the list gave 0 tiles with no warning.** Now the Job tab "Checks" box, the pitch check and the Quantities tab all say TILE TYPE NOT FOUND (tested).
2. **Dropdowns let anything be typed.** Tile type and VAT Yes/No now refuse other entries; VAT accepts "yes"/"Y" (tested: VAT £1,521.33 on £7,606.63).
3. **Slope mistakes went unnoticed** (pitch typed as "35°" gave 0 area; width with no run; negative widths subtracted area). New Check column on each slope row (A NUMBER IS TEXT / NEGATIVE NUMBER / NO AREA), negative areas are ignored, and number-only validation is on the slope and length cells (all tested).
4. **Quote date showed a number and phone numbers lost the leading 0.** Fixed: date shows dd/mm/yyyy, phone cell is text (tested with 07700900123).
5. **One tile price for every tile type.** Prices now sit on the Tile data tab, one per type; the Checks box warns when the chosen type has no price (tested).
6. **Plain tiles/slates missed the eaves and top courses and tile-and-a-half; battens missed a course per slope.** Added an eaves + top course for double-lap types, tile-and-a-half for verges (every other course) and battens counted course by course per slope. Example: plain tiles on the 88 m² example → 6,024 tiles, 98 tile-and-a-half, 207 batten lengths (checked by hand: 50 courses × 9 m × 2 slopes × 1.1 ÷ 4.8 m).
7. **Measuring guidance.** Run now says "incl. overhang"; a hip helper gives true hip length = √(2·run² + rise²) (tested: 4 m plan run at 35° → 6.31 m).
8. **Prices tab now says ex VAT if VAT-registered.**
9. **Sources wording toned down:** tile data rows say "check the data sheet"; batten size "depends on rafter spacing and covering — check BS 5534 / the tile maker"; Building Regs line now says ask local building control. Slopes entered by rafter length only are flagged as not pitch-checked.
10. **Added "You are responsible for checking quantities and prices before you quote"** to the file and this listing; removed "in 10 minutes".
11. **Nits:** quote no longer says "custom (type your own)"; dry ridge/verge/eaves/valley only listed when priced; ridge tiles now include waste; note that 10% waste is low for hipped/valley roofs.

⚠️ Not tested in Google Sheets yet — open it there once before listing.
