# Product 27 — Job Variations & Extras Log (UK roofers and trades)

**File:** `Job-Variations-and-Extras-Log-UK.xlsx`. Rebuild with `build_extras.py`; it has 13,059 formulas and 0 errors.
Only long-standing Excel functions are used (SUMPRODUCT, INDEX, MATCH, SMALL; no macros). Made for desktop Excel; not tested in
Google Sheets or Numbers.
Tabs: Start Here · Dashboard · Settings · Jobs (100 rows) · Extras (500 rows) · Lists.

What it does: the Jobs tab holds each job's original agreed price. The Extras tab has one row per extra or change: date raised,
what it is, reason, price before VAT (a minus number for a saving), answer (Priced / waiting, Agreed, Declined, Withdrawn),
answer date, who agreed, how (signed, email, text, verbal), where the proof is, work status, invoice number and date.
Each row gets a next step: CHASE (no answer after the Settings number of days), DONE, NOT INVOICED, WORK STARTED BEFORE A YES,
AGREED BY WORD ONLY: CONFIRM IN WRITING, or a plain status. The Dashboard has the to-do list, totals, a job lookup (original
price, agreed extras, revised price, VAT, invoiced, done-not-invoiced, savings to take off, waiting) and a list of that job's
extras to print or copy for the customer.

**Worked example (made-up, checked by hand; today 19/12/2026, chase after 7 days):**
- 3 jobs, 7 extras.
- Elm Rd re-roof: £8,400 + agreed extras £500 (£420 + £260 − £180 saving) = £8,900; VAT £1,780; £10,680 incl. VAT.
  Invoiced £420; done but not invoiced £260 (and agreed by word only); saving £180 still to take off.
- Church St chimney: £185 waiting 18 days (CHASE) and £95 waiting 4 days.
- Park Ave flat roof: £340 waiting with work already in progress (WORK STARTED BEFORE A YES); £150 declined.
- All jobs: agreed £500 (3), waiting £620 (3), to chase £185 (1), done not invoiced £260 (1), started before a yes £340 (1),
  word-only £260 (1), declined £150 (1).
- Re-tested on a copy: 11 kinds of broken extra (job not on Jobs, future date, date as text, reason not in list, price as text,
  agreed with no answer date, answer before the date raised, no "agreed by", "how" not in list, invoiced but not agreed,
  work not in list) are flagged and left out; job names match ignoring capitals and extra spaces; chasing starts on day 7
  exactly; duplicate job names (with a stray space) and a text price on Jobs are flagged; something typed below row 505 and
  the test date show on CHECKS. Job lookup counts the left-out rows for that job (10).
- Independent review: next (not listed until its fixes are in).

## ⚠️ Before listing — Dec
1. Put in 2–3 recent jobs that had extras. Does the to-do list match what you'd chase? Did any agreed extras get missed off an invoice?
2. Are the reasons right for roofing (add your own on the Lists tab)?
3. Screenshots: the Dashboard, the Extras tab, the job lookup with a job's extras list.

## Etsy listing
**Title:** Job Variations Log UK | Extras and Changes Tracker | Extra Work Record | Variation Order | Roofer Trades Spreadsheet

**Price:** £5

**Description:**
Stop doing extras for free. Log every extra and change on a job, get a yes before you start, and make sure every agreed extra ends up on the invoice.

• One row per extra: what it is, why, the price (or a saving), the answer and the date
• Who agreed and how (signed, email, text or word only) and where the proof is
• Next step for every extra: chase an answer, add it to the invoice, confirm in writing
• To-do list on the Dashboard, oldest first
• Job lookup: original price, agreed extras, revised price with or without VAT, invoiced so far, still to invoice
• A list of each job's extras you can print or copy for the customer
• Highlights missing or mistyped entries in pink, with a list of what to fix

What you get: 1 × Excel file (.xlsx), made for desktop Microsoft Excel. Instant download.
This is a record-keeping template, not legal advice. It doesn't make an agreement binding; it helps you keep a clear record of what was agreed.

How it was made: designed for UK roofers and trades. The spreadsheet was built with the help of AI tools.

**Tags (13):** variations log · extra work record · variation order · change order · job extras · roofer spreadsheet · trades spreadsheet · builder template · contractor template · roofing business · small business uk · self employed uk · spreadsheet template
