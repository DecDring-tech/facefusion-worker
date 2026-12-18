# Product 15 — Tools, Ladder & Van Register (insurance list, ladder checks, renewal dates)

**File:** `Tools-Ladder-and-Van-Register.xlsx`. Rebuild with `build_register.py`; it has 558 formulas and 0 errors.
It uses MAXIFS and MINIFS, so it needs Excel 2019 / Microsoft 365 or Google Sheets. Say so in the listing.

**Worked example (made-up items, checked by hand on 18 Dec 2026):**
- 5 tools, £1,014 of kit in total (sold/scrapped items are left out of the total), £434 of it kept in the van. Against a £1,000 tools-in-van limit that is "Within limit".
- Missing: 1 item with no serial number, 1 with no photo, 2 with no receipt.
- Ladders:
  - L1 was checked on 15/12/2026, so its next check is 15/03/2027 → OK.
  - L2 was last checked on 01/09/2026 on a 90-day cycle → OVERDUE by 18 days.
  - L3 failed its check → OUT OF USE.
- Dates: public liability and tool insurance are due in 22 days, inside the 30-day warning → DUE SOON. Next thing due: public liability renewal.

Ladder logic (fixed 18 Dec after review): only **detailed** checks reset the due date. A pre-use check can't hide an overdue
detailed check. The latest check of any type that is a Fail marks the ladder OUT OF USE. The check log holds 2,000 lines.

Deliberately **not** a safety document. The ladder tab is only a record of checks, and it points to the HSE leaflet INDG455.
It makes no claim about legal compliance. There are no risk assessments or method statements (see product 08's note).

## ⚠️ Before listing — Dec
1. Put in your own tools (20 min, with photos of the serial plates). Does the van total match what you'd tell an insurer?
2. Add your real ladders and your real renewal dates. Do the countdowns and colours look right?
3. Is anything missing that a roofer would want in it, e.g. a harness/lanyard inspection log? Tell Claude and it will be added
   the same way: a record only.
4. Screenshots: Dashboard, Tools tab (with amber "missing serial" cells), Dates tab (red/amber), Ladder Checks.

## Etsy listing
**Title:** Tool Inventory Spreadsheet UK | Van Tools Insurance List | Ladder Inspection Log | MOT & Renewal Tracker | Tradesman Spreadsheet

**Price:** £6

**Description:**
If your van is broken into tonight, could you give the police and your insurer every serial number and what you paid?

• Tool list: make, model, serial number, date bought, value, where it's kept, photo and receipt ticks
• Dashboard: total kit value, value left in the van vs your insurance limit, items missing serials, photos or receipts
• Ladder checks log: each ladder's last check, next check due, and anything overdue or failed highlighted
• Dates: MOT, service, van tax, insurance renewals, Self Assessment deadlines, cards. It counts down the days, with red and amber warnings
• Comes with made-up example rows so you can see how it works

What you get: 1 × Excel file (.xlsx). Works in Excel 2019 / Microsoft 365 and Google Sheets (older Excel versions aren't supported). Instant download.
It's a record-keeping tool, not a safety or legal document. Follow your ladder manufacturer's instructions and HSE guidance.

How it was made: designed and tested by a UK roofer. The spreadsheet was built with the help of AI tools.

**Tags (13):** tool inventory · tool register · van tools list · ladder inspection · inspection log · mot reminder · renewal tracker · tradesman template · trades spreadsheet · insurance list · small business uk · spreadsheet template · editable spreadsheet
