# Product 13 — Roofing Materials Price Tracker (compare merchants, track price rises)

**File:** `Roofing-Materials-Price-Tracker.xlsx` — 10,989 formulas, 0 errors (LibreOffice recalc; open once in Excel and Google Sheets
before listing). Example checked: tiles — latest £1.21 / £1.18 / £1.16 at three merchants → cheapest £1.16 (Merchant C, 22/11/2026),
price for quotes £1.218 with a 5% buffer; change +8.0% (Merchant A £1.12 → £1.21); membrane +8.8% (Merchant A £68 → £74).
Uses MAXIFS/MINIFS (Excel 2019+/Microsoft 365 and Google Sheets — say so in the listing).

## ⚠️ Before listing — Dec
1. Log a month of your real receipts (10–20 lines) and check the Compare tab tells you something useful. Also open the file in Google Sheets once and check the Compare tab shows the same numbers (not yet tested there). 20 min.
2. Replace the example item list with the items roofers really buy most (it becomes the default list).
3. Screenshots: Compare (with green cheapest cells), Price log.

## Etsy listing
**Title:** Building Materials Price Tracker UK | Compare Merchants & Track Price Rises | Roofer Builder Spreadsheet

**Price:** £6

**Description:**
Prices go up between quoting and buying. See the latest price you've logged at each merchant and which of them is cheapest.

• Log prices from receipts and merchant quotes in seconds (date, merchant, item, price)
• See the latest logged price at up to 4 merchants side by side, the cheapest highlighted, with its date (old prices greyed out)
• See how much each merchant's price has changed since you first logged it
• Checks that flag dates typed as text, missing or text prices, and names not on your lists
• Get a "price for quotes" with your own buffer for rises, ready to paste into your quote calculator
• Comes with a starter list of common roofing materials. Edit it for any trade (up to 60 items, 4 merchants, 1,500 price lines).

What you get: 1 × Excel file (.xlsx). Made for Excel (Microsoft 365 / Excel 2019 or later); should also work in Google Sheets. Instant download.

How it was made: designed for UK roofers; the spreadsheet was built with the help of AI tools.

**Tags (13):** price tracker · materials tracker · building materials · roofer spreadsheet · builder spreadsheet · merchant prices · trades spreadsheet · cost tracker · quote prices · uk trades · small business uk · spreadsheet template · editable spreadsheet

## Independent review (18 Dec 2026) — fixed
Rebuilt the Compare logic after an independent check found the "Change" column compared different merchants (example showed +0.9% for tiles when Merchant A actually rose 8.0%):
1. Change is now each merchant's own first → latest price (on different days), averaged — tiles +8.0%, membrane +8.8%.
2–4. Blank, zero, negative or text prices and text dates no longer become the "cheapest" or cause #DIV/0!: each Price log row has a Check (column F) and only OK rows count; a CHECKS cell on Compare says how many rows were left out. Old example rows with merchants not on the Lists tab are left out (and flagged) instead of feeding the change.
5. Dropdowns and date/price validation now stop bad entries; names match ignoring case and extra spaces; duplicate names on Lists flagged.
6. "Date of that price" column, and prices older than a set number of days (default 90) are greyed.
7. 1,500 log rows, with a warning if anything is typed below. 8. Two prices on the same day: the one lower down the log (the correction) wins — no averaging.
9. No wildcard problems: names with * ? ~ match exactly. 10. Ties show both merchants ("A / B").
11. Listing: "exactly" removed, change wording fixed, limits stated, Google Sheets claim softened until tested.
12. Print areas: Compare on one page, Price log rows 1–101 with repeated header, Lists 1 page. 13. VAT note (÷1.2 for standard-rated receipts), header wrap, price for quotes no longer rounded to the penny per unit.
