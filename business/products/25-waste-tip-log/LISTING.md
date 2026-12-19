# Product 25 — Waste & Tip Log (UK roofers and trades)

**File:** `Waste-and-Tip-Log-UK.xlsx`. Rebuild with `build_waste.py`; it has 9,025 formulas and 0 errors.
Only long-standing Excel functions are used (SUMPRODUCT, INDEX, MATCH, SMALL, EDATE; no macros). Made for desktop Excel; not tested in Google Sheets or Numbers.
Tabs: Start Here · Dashboard · Settings · Carriers (30 rows) · Waste log (500 rows) · Lists.

What it does: one row per skip, tip run or collection, with the date, job, waste type, quantity, who took it, the ticket or
waste transfer note number, the cost, what was charged to the customer and any scrap money. Each row gets a "keep note until" date
(2 years, or 3 for hazardous types; both editable in Settings) and a net cost.
The Carriers tab holds everyone who takes the waste, with their registration / permit / licence number, the date they were last looked up
on the public register and any expiry date. Its status says OK, not checked, re-check due, expiring soon or expired.
The Dashboard shows totals for a date range, a job lookup, totals by waste type and by carrier, and two "to sort out" lists:
carriers needing attention and log rows with problems or warnings.
Start Here has pointers only (duty of care, the public registers for each UK nation, usual keep periods in England, own-van registration,
fly-tipping responsibility, HSE asbestos guidance, scrap metal dealer licences). There's no legal wording beyond those pointers.

**Worked example (made-up, checked by hand; today 19/12/2026):**
- 6 loads, Nov–Dec 2026. Cost £673; charged to customers £605; scrap money £120; net cost −£52 (came out ahead).
- Job lookup "Elm Rd re-roof": 3 loads, cost £520, charged £520, scrap £120, net −£120.
- Dates 01/12–31/12: 2 loads, cost £108, charged £40, net £68.
- Carriers: the own-van registration expiring 10/01/2027 shows "EXPIRES … CHECK IT'S RENEWED"; the scrap dealer with no check date shows
  "NOT CHECKED", and its log row carries the warning "Carrier not yet checked on the register".
- Re-tested on copies:
  - 7 kinds of broken row: future date, date as text, carrier name misspelt, "£10" as text, quantity as text, negative money,
    unknown waste type. Each one is flagged and left out of the totals, and listed on the Dashboard. Extra spaces and lower case still
    match, in the log and on the Carriers tab.
  - An asbestos row gets a 3-year keep date and a hazardous warning.
  - Two carriers with the same name, and a carrier type not in the list, are flagged.
  - An inserted row with no formulas, something typed below row 505, keep-years typed as text and a text "From" date all show on the
    Dashboard CHECKS line, with 0 formula errors.
  - Today set to 01/01/2029: 6 notes past their keep date; carriers due a re-check; the own-van registration shows "EXPIRED".
- Independent review (19 Dec): 4 bugs (a carrier name with an extra space dropped its loads; an error value in a carrier name or a job
  name broke the checks or the job lookup; rows inserted at the very top were left out with no warning) and 17 smaller points.
  All fixed except sheet protection (left off so buyers can change the file). Re-tested on 11 more copies, 0 formula errors except the
  pasted error values themselves:
  - A missing ticket number is now a warning and the load still counts. A hazardous load stays amber only until its consignment
    note number is typed in.
  - The job lookup shows how many of that job's rows are left out because of problems.
  - Wildcards such as "*" no longer match. Spaces in money cells count as blank. Times inside dates are ignored.
  - Re-check dates use whole months (31 Jan + 1 month = 28 Feb). You can add your own waste and carrier types in the spare list rows.
  - The Dashboard warns when the test date is on, and when rows were inserted at the top.
  - Wording: own-van carriers usually need the upper tier in England; old felt can be hazardous; scrap-licence pointer limited to
    England, Wales and Scotland; "EXPIRED: DON'T GIVE THEM WASTE UNTIL RENEWED".
  - The Waste log prints only the rows you've used.

## ⚠️ Before listing — Dec
1. Put a month of your real skips and tip runs in (on a copy). Are any waste types or carrier types missing? Do the totals match your receipts?
2. Look up your skip firm and tip on the public register once, so the Carriers tab is real.
3. Screenshots: the Dashboard, the Waste log, the Carriers tab.
4. Before each listing or relist, check gov.uk for changes: waste carrier registration is being reformed in England and digital
   waste tracking is being phased in. Update the Start Here pointers if they've changed.

## Etsy listing
**Title:** Waste and Tip Log UK | Skip Hire & Waste Transfer Note Record | Carrier Register Check Log | Roofer Trades Spreadsheet

**Price:** £5

**Description:**
Every skip, tip run and scrap trip in one place, with the ticket number, so you can find it when someone asks, and see what waste really costs on each job.

• One row per load: date, job, waste type, quantity, who took it, ticket or waste transfer note number
• Cost, what you charged the customer, and scrap money received, with the net cost per load
• Job lookup: type a job name to see its waste costs
• Totals for any dates, by waste type and by carrier or site
• Carriers tab: registration / permit / licence numbers, when you last looked each one up on the public register, and expiry dates
• Status flags when a carrier hasn't been checked, is due a re-check, or their registration is about to run out
• A "keep until" date for each note (editable keep periods; hazardous types kept longer)
• Flags missing or mistyped entries in red, and lists everything to sort out on the Dashboard

What you get: 1 × Excel file (.xlsx), made for desktop Microsoft Excel. Instant download.
This is a record-keeping template. It isn't legal advice: check the official guidance on waste duty of care for your nation.

How it was made: designed for UK roofers and trades. The spreadsheet was built with the help of AI tools.

**Tags (13):** waste log · skip hire · waste transfer note · tip receipts · roofer spreadsheet · trades spreadsheet · builder records · duty of care · waste carrier · job costing · small business uk · self employed uk · spreadsheet template
