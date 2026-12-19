# Product 26 — Van & Yard Stock Tracker (UK roofers and trades)

**File:** `Van-and-Yard-Stock-Tracker-UK.xlsx`. Rebuild with `build_stock.py`; it has 19,824 formulas and 0 errors.
Only long-standing Excel functions are used (SUMPRODUCT, INDEX, MATCH, SMALL, MOD; no macros). Made for desktop Excel; not tested in
Google Sheets or Numbers.
Tabs: Start Here · Dashboard · Settings · Items (200 rows) · Movements (1,000 rows) · Lists.

What it does: the Items tab lists what you keep (category, unit, where it's kept, reorder level, cost per unit, supplier).
The Movements tab records each change: stock count (sets the item to what was counted), bought / delivered, used on job,
returned from job, written off. Quantities are always typed as plus numbers; the type decides in or out.
Each item shows stock now, value at cost, and a status: OK, REORDER, OUT OF STOCK, BELOW ZERO or None in stock.
The Dashboard has the reorder list (problems first), stock value, totals by movement type for any dates, a job lookup for materials
used from stock, and stock value by place (van / yard) and by category. A delivery at a different price from the Items tab gets a
"update it if prices have changed" warning. The year-end pointer says the accountant decides the stock figure.

**Worked example (made-up, checked by hand; today 19/12/2026):**
- 8 items counted on 01/12, then 10 movements in December.
- Stock now: tiles 72, dry ridge 2, battens 46, membrane 1, lead 2, tile clips 2, sealant 5, copper nails 4. Value £739.40.
- Reorder: dry ridge, membrane and tile clips (at or below their levels).
- By place: Van 1 £441.00, Van 2 £72.00, Yard £226.40.
- Movements: bought £324.00; used £488.20; returned £13.20; written off £14.50.
- Job "Elm Rd re-roof": used £372.80, returned £13.20, materials from stock £359.60.
- The lead delivery at £98 (Items says £95) shows the price warning.
- Re-tested on copies:
  - A recount part-way through (tiles counted 60 on 16/12, then 10 used the same day) gives 50, and it goes on the reorder list.
    Using more than you have shows BELOW ZERO first in the list. Using the last sealant shows OUT OF STOCK.
  - 9 kinds of broken movement (item not on Items, minus quantity, quantity as text, no job on "used", future date,
    type not in list, quantity 0, cost "£7" as text) and 3 broken items (same name with a trailing space, category not in list,
    place not in Settings) are flagged and left out. Item names match ignoring extra spaces and capitals.
  - The date filter (09/12 09:00 to 10/12) gives used £183.40. An inserted row with no formulas, something typed below the range,
    two places with the same name and the test date being on all show on the Dashboard CHECKS line.
  - Error values pasted into an item name or a job name are flagged; the totals carry on without them.
- Independent review (19 Dec): 2 bugs (sorting the Items tab gave items each other's stock; an error value in a place or category
  name broke the whole workbook) and 15 smaller points. Fixed: stock now follows the item when Items is sorted; places and
  categories are matched on error-safe helper keys; a typed-over green cell is flagged; whole numbers show without a stray ".";
  decimal stock is rounded (0.3 − 3 × 0.1 = 0, OUT OF STOCK); the reorder list and the items-to-fix list are separate;
  'Movements rows used' is shown and Start Here says what to do when it's full; wording on same-day counts, renaming,
  removing rows, today's cost per unit and year-end counts. Not done: sheet protection (left off so buyers can adapt the file).
  Re-tested on 7 more copies: sort, error values, typed-over cells, decimals, job-box error — 0 formula errors except the
  pasted error values themselves; worked-example figures unchanged.

## ⚠️ Before listing — Dec
1. Count what's in your van (and yard) once and put it in as stock counts. Use it for two weeks. Do the numbers match the van?
2. Are any categories missing (add them on the Lists tab)? Does the reorder list tell you what you'd actually want to order?
3. Screenshots: the Dashboard, the Items tab, the Movements tab.
4. The independent review is next. Don't list until its fixes are in.

## Etsy listing
**Title:** Van Stock Tracker UK | Roofing Materials Inventory & Reorder List | Yard Stock Value | Roofer Trades Spreadsheet

**Price:** £5

**Description:**
Know what's in the van before you get to the job. Count once, then log what comes in and what goes out, and it keeps track for you.

• Items list: category, unit, which van or yard, reorder level, cost per unit, supplier
• Log stock counts, deliveries, materials used on each job, returns and write-offs
• Stock now and a status for every item: OK, reorder, out of stock, or below zero (something's been missed)
• Reorder list on the Dashboard, with the supplier
• Stock value at the cost per unit you've set, by van / yard and by category
• Job lookup: what each job used from stock, less what came back
• Flags a delivery at a different price, so your costs stay up to date
• Highlights missing or mistyped entries in pink, with a list of what to fix

What you get: 1 × Excel file (.xlsx), made for desktop Microsoft Excel. Instant download.
This is a record-keeping template. Stock value is as at today, at the cost per unit you type; your accountant decides the figure for your accounts.

How it was made: designed for UK roofers and trades. The spreadsheet was built with the help of AI tools.

**Tags (13):** van stock · stock tracker · inventory template · roofing materials · reorder list · roofer spreadsheet · trades spreadsheet · builder stock · job costing · materials tracker · small business uk · self employed uk · spreadsheet template
