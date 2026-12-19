# Product 32 — Supplier Invoice & Statement Checker (UK trades)

**File:** `Supplier-Invoice-and-Statement-Checker.xlsx`. Rebuild with `build_supplier.py`; it has 25,568 formulas and 0 errors.
Only long-standing Excel functions are used (SUMIFS, COUNTIFS, SUMPRODUCT, INDEX, MATCH, TEXT, DATE; no macros). Made for desktop Excel; not
tested in Google Sheets or Numbers.
Tabs: Start Here · Dashboard · Settings · Suppliers (20) · Invoices (1,000 rows of invoices, credit notes and payments) · Lists (hidden).

What it does: for trades who buy on account (builders' merchants, roofing suppliers, plant and scaffold hire). Each invoice's
due date from the supplier's terms ("days after invoice date", "days after month end", "end of month following", or a due date
typed for one invoice); payments and credit notes clear the oldest invoices first; what's overdue and what's due in the next
7 days (changeable); disputed invoices kept out of what's due; each supplier's balance; and the supplier's statement balance
compared with your own records on the statement date. Flags mistyped rows, unknown suppliers, the same invoice reference typed
twice, a supplier balance in credit, rows dated after the check date, and inserted or deleted rows.

No legal or tax rules are worked out: it only adds up what's typed. Start Here says late payment can mean charges or interest
under the supplier's terms or the late payment law, without giving figures.

**Worked example (made-up, checked by hand, as at 19/12/2026):**
- Builders merchant (end of month following): invoices £640 (5 Oct), £1,206.20 (22 Oct), £880 (18 Nov), £415.50 (8 Dec);
  payment £640 and credit note £60 = £700 → the £640 invoice is cleared, £1,146.20 of the 22 Oct invoice is left and was due
  30/11 (19 days overdue), £880 due 31/12, £415.50 due 31/01/2027. Balance £2,441.70. Statement at 30/11 says £2,086.20; your
  records at 30/11 say £2,026.20 (£2,726.20 invoices − £700) → £60 difference (the credit note isn't on their statement).
- Roofing supplies (30 days): £1,450 (3 Nov, 16 days overdue), £860 (20 Nov, due 20/12), £320 disputed (wrong colour ridge
  tiles). Balance £2,630; statement £2,310 at 30/11 matches.
- Plant hire (14 days): £156 paid by card → cleared; £192 due 21/12.
- Dashboard: overdue £2,596.20; due soon £1,052; to pay now and soon £3,648.20; disputed £320; owed in total £5,263.70.
- Re-tested on copies: "days after month end" (10/11 + 30 → 30/12), part payments across two invoices (£650 against £500 +
  £300 → £150 left), a supplier name with a non-breaking space and different case, the same reference twice (both flagged),
  a future-dated invoice (not counted, noted), unknown supplier, a disputed payment, "ten" as an amount, a due date before the
  invoice date, an unknown type, #N/A pasted in, a bad supplier row (its invoices flagged), statement date without a balance,
  a payment bigger than all invoices (balance in credit, noted), bad settings (today used), real LibreOffice row deletes on
  Invoices and Suppliers and an insert (all warned; figures stay right).

- Independent review: 4 bugs + 12 points, all fixed and re-tested. Fixed: a payment dated after the check date showed as
  counted; a disputed invoice stayed "disputed £320" after being paid (payments now go to undisputed invoices first, then
  any left over to disputed ones: £2,500 against £2,310 undisputed + £320 disputed → £130 disputed left); * and ? in names
  matched other suppliers or types; typing over 'Left to pay' or the Dashboard totals wasn't caught; oldest-first sums
  moved to SUMIFS/COUNTIFS (much faster in Excel); last payment ignores future-dated payments; days typed with "end of month
  following" flagged; checks below row 5,000; taller CHECKS box; clearer wording on oldest-first and the colour key.

## ⚠️ Before listing — Dec
1. Put in one real supplier's last statement and the invoices and payments behind it. Does the file's balance match the
   statement (or show the right difference)? Are the due dates what the merchant uses?
2. Screenshots: the Dashboard and the Invoices tab.

## Etsy listing
**Title:** Supplier Invoice Tracker UK | Builders Merchant Statement Checker | What You Owe and When | Trades Spreadsheet

**Price:** £5

**Description:**
Buy on account from a builders' merchant or roofing supplier? This spreadsheet keeps track of what you owe each supplier and
when it's due, and checks their monthly statement against your own records.

• Type each invoice, credit note and payment (from the paperwork)
• Due dates worked out from each supplier's terms: days after invoice, days after month end, or end of month following
• Payments and credits clear the oldest invoices first, as many supplier statements do
• Overdue and due-in-the-next-7-days totals, so you can see what to pay this week
• Disputed invoices kept separate
• Statement check: your balance on the statement date next to theirs, with the difference
• Flags missing or mistyped entries and invoices typed twice, with a list of what to fix

What you get: 1 × Excel file (.xlsx) for up to 20 suppliers and 1,000 invoices, credit notes and payments. Made for desktop
Microsoft Excel. Instant download.
It only adds up what you type: it isn't accounting or legal advice, and it doesn't connect to your bank or your suppliers.

How it was made: designed for UK roofers and trades. The spreadsheet was built with the help of AI tools.

**Tags (13):** supplier invoices · statement checker · builders merchant · trade account · invoice tracker · accounts payable · bills tracker · small business uk · sole trader uk · roofer spreadsheet · trades spreadsheet · spreadsheet template · bookkeeping uk
