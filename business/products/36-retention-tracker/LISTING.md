# Product 36 — Retention Money Tracker (UK subcontractors)

**File:** `Retention-Money-Tracker.xlsx`. Rebuild with `build_retention.py`; it has 6,329 formulas and 0 errors.
Only long-standing Excel functions are used (SUMPRODUCT, INDEX, MATCH, SMALL, DATE, TEXT; no macros). Made for desktop Excel; not tested in Google Sheets or Numbers.
Tabs: Start Here · Dashboard · Settings · Jobs (200 rows).

**Who it's for:** roofers and other trades who work as subcontractors and have retention held back by main contractors.

**What it does:** for each job it works out:
- retention held: value × %, or the figure typed from the user's own payment notices;
- part 1, released at practical completion (usual share in Settings, or per job);
- the rest at the end of the defects period, that many months later (the 31st falls on the last day of shorter months);
- what's been paid back, set against part 1 first;
- what's due now (released on or before the check date: "ask for it"; when they must actually pay is in the subcontract), what's due soon, what's due later, and what's waiting for a completion date.

The Dashboard shows the totals (which must add up, and the file checks that they do) and a 15-line chase list: due now first, then due soon, by date. A job with a second part due soon says so in its status ("+ £X due soon…"). No legal rules are worked out. The %, the share and the periods come from the user's subcontract, and Start Here says so.

**Worked example** (made up; firms marked "(example)"; checked against 18/12/2026, due soon = 60 days, usual terms 50% at completion and 12 months defects):
- 7 jobs.
- Still held: £7,996.25. Due now: £2,755 (3 jobs: £1,095 since 28/11/2025, £1,200 since 14/03/2026, £460 since 04/12/2026).
- Due soon: £2,081.25 (09/01/2027 and 06/02/2027).
- Due later: £460. Waiting for completion: £2,700. One job is all paid back.

**How it was checked:**
- Every job's held, still owed, overdue, next due amount and date, and the Dashboard totals were compared with an independent Python calculation.
- 600 random jobs over 3 sets of settings gave 0 differences. The random jobs included completion on the 31st and on 29/02/2028, a check date and due date on the same day, the last day of "due soon" and the day after, share 0%/75%/100%, defects 0/6/13/24 months, typed retention figures, and partial paybacks between the two parts. 1p rounding is half-up.
- The chase list comes out in date order.
- Bad inputs flagged and left out of the totals: text value, "5" instead of 5%, negative held figure, more paid back than held, a text date, "50" instead of 50%, 1.5 months, a name with no figures, and settings typed wrongly.
- Real LibreOffice cut of input cells and row delete are flagged, with no double counting. A row whose formulas were cut or cleared is flagged.

**Independent review (19/12/2026):** 9 findings, all fixed and re-tested.
- The example's fixed check date is now shown on the Dashboard, with "clear Settings B5 to use today". Start Here says to clear it too.
- Both parts due on the same date now show the full amount.
- A pasted error in the date, share, months or paid-back cell no longer breaks the totals.
- The chase list shows a second part that's due soon.
- "Overdue" is renamed "due now: ask for it", with a pointer to the subcontract's payment terms.
- The "retention held" hint now says to use the total before releases.
- A row's lost formulas are flagged, and so are typed-over Dashboard cells.
- The listing says "often 3–5%".

After the fixes: 0 differences on the 600 random jobs, and the reviewer's cases are correct.

## ⚠️ Before listing — Dec
1. Put in your real jobs with retention (or ones you've had): do the amounts and dates match your payment notices?
2. Screenshots: the Dashboard (chase list) and the Jobs tab.

## Etsy listing
**Title:** Retention Money Tracker UK | Subcontractor Retentions Owed and Due Dates | Roofing and Construction Trades Spreadsheet

**Price:** £4

**Description:**
Retention is easy to forget: often 3–5% of every payment, held back for months and sometimes years after you've left site. This
spreadsheet keeps every job's retention in one place and tells you what's due, what's overdue and who to chase.

• One row per job: the value and %, or the retention figure from your payment notices
• Part released at practical completion and the rest after the defects period, using your own terms (set once, change per job)
• Paid back so far, still owed, due now, due soon and due later
• A chase list on the dashboard: due now first, then due soon, by date
• Jobs still waiting for a completion date are counted but kept separate
• Flags mistyped entries (like 5 instead of 5%) and leaves them out of the totals until fixed

What you get: 1 × Excel file (.xlsx), made for desktop Microsoft Excel. Instant download.
It only adds up what you type: the terms come from your subcontract. It isn't legal or accounting advice.

How it was made: designed for UK roofers and trades working as subcontractors. The spreadsheet was built with the help of AI tools.

**Tags (13):** retention tracker · retention money · subcontractor · construction uk · roofer spreadsheet · trades spreadsheet · builder spreadsheet · contractor tracker · payment tracker · small business uk · sole trader uk · roofing business · cash flow
