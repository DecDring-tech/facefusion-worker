# Product 24 — Roof Inspection & Storm Damage Report Builder (UK roofers)

**File:** `Roof-Inspection-and-Storm-Damage-Report-UK.xlsx`. Rebuild with `build_report.py`; it has 871 formulas and 0 errors.
Only long-standing Excel functions are used (SUMPRODUCT, INDEX, SMALL; no macros).
Tabs: Start Here · Report · Settings · Job details · Findings (60 rows, all shown on the report) · Lists.

What it does: the roofer types what was seen, area by area. The Report tab is a printable A4 report for the customer.
The front page shows the job details, how the roof was inspected and what couldn't be seen, a summary count by condition, the estimate,
the fixed notes and a signature line. The findings follow, most urgent first; the print area grows with the number of findings. Each finding has what was seen, the recommendation, the likely cause (marked as opinion), photo references and an estimate, with or without VAT.
The fixed wording says it is a visual inspection, not a structural survey, and that the insurer decides on cover.
Start Here has pointers to the HSE (work at height) and the Consumer Contracts Regulations (cancellation rights when a customer
agrees at home), and a warning that an inaccurate report can be insurance fraud. There's no legal wording beyond those lines.

**Worked example (made-up storm job, checked by hand):**
- 7 findings:
  - Urgent: rear slope, 5 tiles missing and 2 cracked, £320.
  - Damaged: ridge, £450; chimney flashing, £180; loft insulation, £90.
  - Wear: gutter clear, £75.
  - OK: front slope.
  - Not inspected: rear valley.
- The report lists them in that order. Summary: Urgent 1, Damaged 3, Wear 1, OK 1, Not inspected 1.
- Estimate £1,115 with no VAT. With VAT registered set to Yes: VAT at 20% = £223, total £1,338.
- Re-tested on a copy with broken input: a price typed as "£450", a price with no recommendation, an area not in the list, an urgent finding
  with no recommendation, no inspection date and no business name. The 4 bad finding rows are flagged and left off the report.
  A red "CHECK BEFORE SENDING" line lists all the problems. The estimate drops to £665.
- Independent review (18 Dec): 2 bugs (more than 40 findings dropped without a warning; a row inserted in the middle was ignored)
  and 19 smaller points. All fixed, then re-tested on 11 copies: 45 priced findings all shown and the total matches the lines;
  inserted rows, rows typed below row 65 and error values are flagged; a VAT rate typed as 20 is caught; 17.5% shows as 17.5%;
  three £100.004 prices total £300.00; a priced 'Not inspected' row (e.g. tower access) stays on the report; all checks list every problem.

## ⚠️ Before listing — Dec
1. Use it on your next inspection, or a recent one from your photos (on a copy). Does the report read like something you'd hand a customer?
   Are any areas or conditions missing from the lists?
2. Check the four fixed lines at the bottom of the report (valid for X days, visual inspection only, cause is opinion, photos on request) are what you'd say.
3. Screenshots: the Report tab, the Findings tab.
4. Print it from your Excel (File > Print preview) and check the page breaks look right.

## Etsy listing
**Title:** Roof Inspection Report Template UK | Storm Damage Report | Inspection Findings & Estimate | Roofer Spreadsheet

**Price:** £6

**Description:**
After a storm or a leak, customers (and their insurers) want something in writing. This turns your notes into a tidy roof inspection report.

• Job details: customer, property, date, why you inspected, how you looked (ground, ladder, drone, scaffold) and what you couldn't see
• Findings area by area (ridge, slopes, valleys, chimney, flashings, flat roof, gutters, loft…): what you saw, condition, likely cause, photo numbers, what you recommend, your price
• The printable report puts the summary, estimate and notes on the front page, then every finding: urgent first, then damaged, wear, OK and not inspected
• Estimate total, with VAT added if you're VAT registered
• Plain wording that it's a visual inspection, not a structural survey, and that the insurer decides on cover
• Flags missing or mistyped entries, and rows it can't read, in red before you send it

What you get: 1 × Excel file (.xlsx), made for Microsoft Excel. Instant download.
This is a template for recording what you saw. It isn't legal, insurance or structural advice. Always record what you actually found.

How it was made: designed for UK roofers. The spreadsheet was built with the help of AI tools.

**Tags (13):** roof inspection · storm damage · roof report · roofer template · inspection report · roofing estimate · roof repair report · roof repair quote · trades spreadsheet · roofer spreadsheet · small business uk · self employed uk · spreadsheet template
