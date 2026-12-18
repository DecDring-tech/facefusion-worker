# Product 02 — UK Flat Roof Quote & Materials Calculator (GRP, EPDM, torch-on felt)

**File:** `UK-Flat-Roof-Quote-Calculator-GRP-EPDM-Felt.xlsx` — 100 formulas, 0 errors. Example job (32.9 m² deck + 1.69 m²
upstands — 150 mm walls, 75 mm kerbs — 24.5 m edges) checked against worked examples for all three systems: GRP 3 resin / 3 topcoat / 3 mat / 2 catalyst
(10% resin waste); EPDM 41 m² membrane, 2 + 1 adhesive tins; felt 5 underlay + 8 cap rolls; 13 deck boards. GRP example quote £3,700.06
(was £3,593.81 before the review fixes).

## ⚠️ Before listing — Dec (same rule as product 01)
1. Run one real flat-roof job you've priced (any system) through it and compare with what you ordered. Tell Claude what's off.
2. Put your supplier's coverage rates in the System data tab (resin kg/m², roll sizes, adhesive coverage).
3. Screenshots: Job tab, System data tab, Quantities (one per system), Quote.

## Etsy listing
**Title:** UK Flat Roof Quote Calculator | GRP Fibreglass, EPDM Rubber & Torch-On Felt Materials Estimator | Roofer Spreadsheet Template

**Price:** £10 (or £29 in the Roofer's Business Bundle).

**Description:**
Work out a flat roof's materials and a customer quote from your own measurements and prices — GRP fibreglass, EPDM rubber or torch-on felt. Designed for UK roofers.

Enter up to 6 areas (length × width), your drip edge, wall upstand and kerb lengths, and pick the system. It works out:
• Deck area plus upstand area
• GRP: resin and topcoat packs, glass mat rolls, catalyst, trims
• EPDM: membrane m² (with upstand/turn-down allowance), deck and contact adhesive tins, trims
• Felt: underlay and cap sheet rolls, primer, gas, trims
• New OSB3 deck boards, insulation boards and vapour control layer (optional) — insulation shown as its own quote line with its own VAT rate (installing insulation in homes is zero-rated until 31 March 2027)
• Labour, strip-out, access, skip, your markup, your profit, VAT on/off
• A printable customer quote with your address, payment terms and exclusions (joists, falls, rotten timber priced separately)
• A Checks box that flags a missing system choice, numbers typed as text, heights typed in mm instead of metres and VAT/markup typed wrongly

Every coverage rate (resin per m², roll sizes, adhesive coverage) is on its own tab so you can match your supplier's data sheet. Opens with an example job and example prices so you can see how it works.

What you get: 1 × Excel file (.xlsx). Works in Excel and Google Sheets. Instant download.

Please note: an estimating aid — you are responsible for checking quantities and prices before you quote. It does not include the cancellation notice you must give homeowners for jobs agreed at their home. Always follow the system manufacturer's installation guide and hot-works rules. Coverage rates are typical values; edit them to match your products.

How it was made: designed for UK roofers; the spreadsheet was built with the help of AI tools and the formulas were checked against worked examples. (Change to "designed and tested by a UK roofer" only after Dec's TEST_DAY test — see SHOP_SETUP.md.)

**Tags (13):** flat roof calculator · grp roof calculator · epdm calculator · roofing calculator · roofer spreadsheet · roof quote template · fibreglass roof · rubber roof · felt roof · roofing estimate · trades spreadsheet · uk roofing · editable spreadsheet

## Independent review (18 Dec 2026) — found 13 issues, all fixed and re-tested
1. **A system name not in the list (e.g. "Rubber", "EPDM ") dropped all membrane materials and the quote said "torch-on felt"** (£1,022 under-quote). Now the dropdown refuses other entries, the Checks box says PICK A SYSTEM, and the quote says [CHECK SYSTEM] (tested).
2. **A typed date showed as a number on the quote.** Now dd/mm/yyyy (tested).
3. **VAT "Y" gave £0 VAT; VAT rate 20 (not 20%) gave £71,876 VAT.** Yes/No dropdown enforced; "Y"/"yes" accepted; rate limited to 0–25%; a bad choice prints [CHECK THE VAT CHOICE] (tested).
4. **Upstand height in mm (150) or lengths in mm went through silently.** Number validation on every input; Checks box flags heights over 1 m, rates over 25%, markup over 200%, areas over 500 m² (tested: 150 → "UPSTAND HEIGHT MUST BE IN METRES").
5. **Phone lost its leading 0.** Business cells are text now (tested 07700900123).
6. **Quote didn't add up by 1p with VAT.** Every quote line and the VAT are rounded to the penny (tested: £4,411.63 + £738.58 = £5,150.21).
7. **Insulation:** now with 5% waste, a vapour control layer line, its own quote line and its own VAT rate (default 0%, Notice 708/6 ⏳ until 31 Mar 2027); "including insulation" no longer shown when 0 boards; notes on GRP overlay deck and never torching onto foam (tested: 30 m² → 11 boards, 2 VCL rolls).
8. **"Designed and tested by a working UK roofer"** removed until the real test.
9. **Quote missing address and payment terms; nothing on cancellation rights.** Address and payment-terms input cells added; How-to and listing say homeowner jobs agreed at home need the cancellation info and model form, which this file does NOT include (no AI-written legal notice).
10. **Disposal could be charged twice.** "Strip-out & disposal" is now "Strip-out labour"; the skip covers disposal.
11. **Kerbs used the wall upstand height; resin had no waste.** Separate kerb height (default 75 mm) and 10% resin/topcoat waste.
12. **Quote text:** blank validity no longer prints "valid for  days"; "edge trims and upstands" only when there are edges; title is now QUOTATION in black, portrait.
13. **Text in number cells gave #VALUE!.** Areas now ignore text (shown as 0) and the Checks box says A NUMBER IS TYPED AS TEXT (tested "5m"); negatives are ignored and flagged.

⚠️ Not tested in Google Sheets yet — open it there once before listing.
