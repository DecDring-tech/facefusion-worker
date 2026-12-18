# Product 19 — Roof Repair Price List Builder

**File:** `Roof-Repair-Price-List-Builder.xlsx`. Rebuild with `build_repairs.py`; it has 403 formulas and 0 errors.
Only Excel-2007-era functions are used. Not yet opened in Google Sheets (see TEST_DAY.md, Sitting 3).

**Worked example (made-up times and costs, checked by hand):**
- £250 day rate over 8 h = £31.25/h per person. Materials +15%, access +10%, £120 minimum, round up to £5.
- Repoint chimney: 2 × 6 h × £31.25 = £375, plus materials £25 × 1.15 = £28.75, plus tower £180 × 1.1 = £198. Total £601.75, rounded up to **£605**.
- Moss removal: 2 × 3 h × £31.25 = £187.50 + £17.25 = £204.75 → **£205**. Emergency tarp: £93.75 + £34.50 = £128.25 → **£130**.
- Small jobs (tiles, gutters, downpipe, patch) all come out under £120, so they show the **£120 minimum**.
- Per-unit items have no minimum and round up to £1: ridge tile £28.04 → **£29**; dry ridge per metre £72.18 → **£73**;
  lead per metre £81.38 → **£82**; vent tile £51.95 → **£52**.
- VAT mode (Settings: VAT-registered = Yes): the guide shows VAT-inclusive prices rounded **up**, so the price shown is never
  below the real one: £120 → £144, £605 → £726, £82 → £99, £73 → £88, £52 → £63.
- The Price Guide tab shows "from £X" for whole jobs and plain £X for per-unit items (the unit is in "What's included"), plus a
  minimum-charge line. Items marked Show = No are left out and the list closes up.

Edge case (fixed 18 Dec after review): the rounding step must be above 0 (the cell rejects 0 or blank). If it is cleared anyway, prices are left unrounded instead of dropping to the minimum.

Honesty built in: "from" prices with "final price confirmed after inspection". The Start Here tab points out that displayed
prices must not mislead (DMCC Act 2024 / CMA) and that householders should see prices including VAT where it applies.

## ⚠️ Before listing — Dec
1. **Replace every example time and material cost with your own.** They are made up. Check the 12 starter repairs are the ones
   you actually get asked for; add or remove lines.
2. Price three recent repairs with it and compare with what you charged.
3. Screenshots: Repairs tab, Price Guide tab (printed), Settings.

## Etsy listing
**Title:** Roof Repair Price List Template UK | Roofing Pricing Calculator | Roofer Price Guide

**Price:** £7

**Description:**
Stop guessing repair prices on the phone. Work out each repair once from your own time, materials and access costs, then quote
it the same way every time.

• Settings: your day rate, materials mark-up, access mark-up, minimum charge, rounding, VAT
• Repairs: each repair's people, hours, materials and access give a price automatically
• "Job" items respect your minimum charge. "Per unit" items (per tile, per metre) are priced to add on
• Price Guide: a clean "prices from" list to print, send or put on your website, with VAT added if you're registered
• Comes with 12 common roof repairs as made-up examples. Replace them with your own figures

What you get: 1 × Excel file (.xlsx), made for Microsoft Excel. Instant download.
The example times and costs are for illustration only. Use your own.

How it was made: designed for UK roofers. The spreadsheet was built with the help of AI tools.

**Tags (13):** roof repair prices · price list template · roofing pricing · roofer spreadsheet · pricing calculator · price guide · trades pricing · quote calculator · builder spreadsheet · trades spreadsheet · small business uk · spreadsheet template · editable spreadsheet
