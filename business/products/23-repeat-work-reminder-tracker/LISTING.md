# Product 23 — Repeat Work & Maintenance Reminder Tracker (UK roofers)

**File:** `Repeat-Work-and-Maintenance-Reminder-Tracker-UK.xlsx`. Rebuild with `build_repeat.py`; it has 7,991 formulas and 0 errors.
Only long-standing Excel functions are used (SUMPRODUCT, INDEX, SMALL, DATE; no macros, no EDATE).
Tabs: Start Here · Dashboard · Settings · Customers (500 rows) · Lists.

What it answers: "Which past customers are due their gutter clear, moss treatment or roof check again, who should I contact
this week, and what is that work worth?" It gives a short reminder text for each person, ending with a STOP opt-out.
There are no tax figures in it. The contact rules are pointers to the ICO's guidance on PECR (electronic marketing,
soft opt-in) and UK GDPR, not legal advice. The contact list only includes people marked "Yes" for contact.

**Worked example (made-up customers, 'today' set to 18/12/2026 on a test copy, checked by hand):**
- Mrs Patel, gutter clear: done 02/12/2025, every 12 months → due 02/12/2026, 16 days overdue → on the contact list.
- Mr Jones, moss treatment: done 20/11/2024, every 24 months → due 20/11/2026, 28 days overdue → first on the contact list (soonest due).
- Dave, gutter clear: due 10/11/2026 (12 months, the usual), but texted on 09/12 → held off the list for 21 days ("OVERDUE, contacted 09/12").
- Sarah, roof check: booked for 12/01/2027 → "Booked", not on the list.
- Mr Green: marked "No - stop" → never on the list.
- Tom: due 20/12 but contact "Not asked" → "Due soon, ask in person if OK to text (don't text to ask)", not on the list.
- Dashboard:
  - 2 to contact now (£475);
  - 3 overdue and not booked (£595);
  - 1 due within 30 days (£110);
  - 1 booked (£75).
  - By month: Dec 2026 has 2 jobs (£205) and Mar 2027 has 1 (£75).
  - By area: North 1 / £95, South 2 / £490, Villages 1 / £120.
- Reminder text: "Hi Mr Jones, it's Example Roofing. Your moss removal & treatment was last done in November 2024. Would you
  like me to book it in again? Last time it was £380. If you'd rather not get these reminders, reply STOP."
- Re-tested on copies:
  - 'Today' moved to 31/12: Dave is back on the list after the 21-day gap and Tom shows OVERDUE (3 to contact, £595).
  - Dave's last contact moved to 20/11: he is back on the list.
  - A booking date that has passed → "BOOKING PASSED 10/12: done? Update Last done" (red, counted on the Dashboard).
  - 8 broken rows are flagged and left out of everything:
    - text date, months 18.5, "yes please", an area not in Settings, last done in the future, −£5, contacted in the future, no repeat job.

- Independent review (18 Dec): no calculation errors (month-end dates, call rules, ordering, 505th row, 56 eligible rows,
  empty sheet all correct). It raised contact-law and wording points. All are fixed and re-tested on copies:
  - A customer marked "No - stop" on one row is now blocked on every row with the same phone (spaces ignored) or the same
    name + address: "STOP ON ANOTHER ROW". Under PECR an opt-out covers the person, not one job.
  - "Ask if OK to contact" now says "ask in person if OK to text (don't text to ask)", because a text asking for consent is marketing too.
    Start Here says when to mark "Yes".
  - "Call list" is now "Contact list". Start Here adds that the soft opt-in doesn't cover calls, and that you mustn't make
    marketing calls to TPS-registered numbers unless the person has said they're happy for you to call.
  - A blank business name is flagged in Settings and no text is produced. Texts must say who they're from.
  - Duplicate rows (same name, address and job) are flagged, so nobody is texted twice.
  - Rows typed below the table or inserted rows are reported on the Dashboard ("a row has no formulas").
  - Texts keep pence (£95.50, not £96) and keep capitals in job names ("UPVC fascia clean").
  - A "Yes" row with no phone or email is flagged. "Due today" is its own status.
  - Area-list blanks and spaces are handled. The labels are corrected ("No area, or not in your list").
  - The print area leaves out the long text column.
  - Start Here adds the privacy notice and the ICO data protection fee self-assessment pointers.

## ⚠️ Before listing — Dec
1. Put in 10–20 of your past repeat customers (on a copy). Mark 'Yes' only where they agreed or the soft opt-in applies (Start Here).
   Is the contact list who you'd actually get in touch with?
2. Read the reminder text out loud. Change it in your head to how you'd say it. If you want different wording,
   tell Claude and the formula will be changed (it must keep the STOP line).
3. Screenshots: the Dashboard contact list, the Customers tab.

## Etsy listing
**Title:** Repeat Work Reminder Tracker UK | Gutter Clearing & Roof Maintenance Customer List | Roofer Spreadsheet

**Price:** £6

**Description:**
Gutter clears, moss treatments and roof checks come round every year, if you remember to ask. This keeps every repeat customer on one list and shows who is due.

• One row per customer per repeat job: when it was last done, the price, and how often it's needed
• Works out the next due date and shows overdue, due soon, booked, or contacted recently
• A contact list on the Dashboard of who is due or overdue, has said it's OK to contact, isn't booked, and hasn't been
  contacted in the last few weeks, soonest first
• A short reminder text for each person to copy into a message, with an opt-out line at the end
• What the due work is worth at last time's prices, month by month for the next 12 months, and by area
• Leaves out anyone marked "No - stop" (on any of their rows) and flags duplicates, missing or mistyped dates, and mistyped prices, months and choices

What you get: 1 × Excel file (.xlsx). Instant download.
"Worth" figures use the prices you typed. They're a guide, not a forecast. Contacting customers about your services is covered
by UK rules (PECR and UK GDPR). The file points you to the ICO's guidance; it isn't legal advice.

How it was made: designed for UK roofers. The spreadsheet was built with the help of AI tools.

**Tags (13):** gutter cleaning · roof maintenance · customer tracker · repeat customers · reminder tracker · roofer spreadsheet · trades spreadsheet · customer list · service reminder · small business uk · self employed uk · spreadsheet template · maintenance log
