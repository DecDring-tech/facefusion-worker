# Product 37 — Making Tax Digital for Income Tax: checker and deadline planner (UK sole traders and landlords)

**File:** `MTD-Income-Tax-Checker-Deadlines.xlsx`. Rebuild with `build_mtd.py`; it has 744 formulas and 0 errors.
It uses only long-standing Excel functions (SUMPRODUCT, INDEX, MATCH, DATE, TEXT) and no macros. Made for desktop Excel; not tested in Google Sheets or Numbers.
Tabs: Start Here · Dashboard · Settings · Income (tax years 2024-25 to 2029-30) · Deadlines (2026-27 to 2030-31, 25 rows).

**Who it's for:** sole traders (roofers and other trades) and landlords who want to know if and when Making Tax Digital for
Income Tax applies to them. The big group right now is people over £30,000 in 2025-26, who start on 6 April 2027.

**What it does:**
- **Income tab.** Per tax year, it adds self-employment turnover and property income (both before expenses) into qualifying income. If the user started trading part-way through a year, they type the months and the turnover is scaled up to a full year, as HMRC does. Property held for part of a year has to be scaled up by the user, as gov.uk says.
- **Threshold test.** It tests each year against gov.uk's thresholds: over £50,000 in 2024-25 → from 6 April 2026; over £30,000 in 2025-26 → 6 April 2027; over £20,000 in 2026-27 → 6 April 2028. Later years assume £20,000; this is labelled as an assumption and can be changed in Settings.
- **Start date.** It shows the earliest year that triggers MTD, flags estimates (years not over yet), and says if the start could be earlier because a year has no figures.
- **Opting out.** It says when income has been under the threshold for 3 finished tax years in a row since the user started MTD, so they may be able to opt out ("check gov.uk").
- **Missing figures.** If a year that could decide the answer has no figures, the headline says "CAN'T TELL YET" instead of "NOT".
- **Deadlines tab.** From the start year (or an earlier year if the user volunteers), it lists the 4 quarterly updates and the tax return for each year. Standard periods (to 5 July/5 Oct/5 Jan/5 Apr) or calendar periods (to 30 June/30 Sept/31 Dec/31 Mar) can be chosen. Deadlines are 7 Aug, 7 Nov, 7 Feb, 7 May and 31 Jan.
- **Each deadline row.** The user types the date sent. The row shows sent on time / sent late / LATE: send it now / due in N days / ready to send.
- **Penalty points.** It shows whether a late one may give a penalty point, under gov.uk's rules (Dec 2026):
  - no points for late quarterly updates in 2026-27;
  - none in the first year for April 2026 and April 2027 starters;
  - none for volunteers' quarterly updates;
  - tax returns always can.
- **Dashboard.** It gives the answer in one line, why, whether it could be earlier, the next MTD deadline, the late and possible-point counts, the last normal Self Assessment return and the next normal return still due. It also has a chart of income against the threshold.
- **One business or more.** Start Here and the Deadlines tab say that updates are sent for EACH self-employment and property business (a trade and a rental = 2 a quarter); the Notes column is for that.

**What it doesn't do:** it is NOT MTD software. It doesn't keep digital records or send anything to HMRC. The file says this on Start Here and on the Dashboard.

**Sources (gov.uk, read 19/12/2026):**
- "Find out if and when you need to use Making Tax Digital for Income Tax" (updated 26 Mar 2026)
- "Work out your qualifying income" (11 Sep 2026)
- "Send quarterly updates" and "Submit your tax return" (18 Nov 2026)
- "Penalties for Making Tax Digital for Income Tax" (19 Nov 2026)
- "Find out if you can get an exemption" (10 Dec 2026)
- "Choose the right software" (13 Jul 2026)

⏳ Re-check every April and after each Budget.

**Worked example** (made up; checked against 18/12/2026):
- Income: 2024-25 £41,800 (not over £50k). 2025-26 £36,400 + £4,800 half-share rent = £41,200, over £30k → **MTD from 6 April 2027, in 109 days**. 2026-27 estimate £49,000.
- Next MTD deadline: quarterly update 1 for 2027-28, 07/08/2027. Next normal return: 2025-26, due 31/01/2027 (in 44 days). The 2026-27 return is the last normal one, due 31/01/2028. In the first year, late quarterly updates give no penalty point.

**How it was checked:**
- An independent Python model of the rules was compared with every Income row (qualifying income, start date, status text) and every Deadlines row (period, deadline, penalty text, status text). It was also compared with the start year, the next deadline and the late counts on the Dashboard.
- 32 random scenarios gave 0 differences (the last 10 were run after the final fixes). They used check dates from 2026 to 2031, including deadline days exactly; standard and calendar periods; volunteer years; thresholds exactly at £20k/£30k/£50k and 1p over; and an edited later threshold. Sent dates fell on the deadline, 1 day late, early, more than 10 days before the period end, after the check date, and before the start.
- 5 targeted cases: no start year at all; volunteering with no start year; opting out after 3 low years; a missing earlier year; and a start after the file's years.
- Bad inputs are flagged: text in figures, negative figures, months that aren't 1–12, error values pasted in, a date sent in the future, too early, or before the start, and settings typed wrongly.
- These were tested with real LibreOffice operations:
  - cutting an income row or a sent date, deleting a Deadlines row, inserting an Income row, and clearing a row's hidden formulas are all flagged;
  - a typed-over deadline or Dashboard figure is flagged, and the next deadline doesn't use the typed-over value.
- Fixed during testing:
  - an opt-out check that errored when there was no start year;
  - an unclear message when the start falls after the file's years;
  - the threshold line on the chart was drawn as a smooth curve, which wrongly suggested the threshold falls gradually.

**Independent review (19/12/2026):** 14 findings, all fixed and re-tested.
- Part-year trading is now scaled up to a full year (months column), with a note to scale up part-year property income.
- The opt-out message only counts finished years since MTD started (it fired on future estimates and pre-MTD years).
- A missing year that could decide the answer now gives "CAN'T TELL YET", not "NOT".
- "Next deadline" is now "Next MTD deadline", and the next normal Self Assessment return is shown too.
- An error value (#N/A, #DIV/0!) pasted into any input now stays in its own row and is flagged; before, it broke about 430 cells.
- Updates are per business: said on Start Here and the Deadlines tab.
- The volunteer penalty text is "£200 at 4 points; 2 while you're a volunteer"; the last normal return is named for volunteers.
- "£50,000.01 is over £50,000" now shows pence near the threshold.
- "Means MTD from" shows only on the year that decides it.
- Calendar periods: a note that the first MTD year's records start on 6 April.
- Later-year threshold wording: £20,000 (£20,000 or less is exempt), not "assumed".
- A sent date over 90 days late asks "is the year right?".
- Listing: "up to 2030-31", the "bookkeeping uk" tag swapped, shorter capital-letter messages.

After the fixes: 0 differences on 20 more random scenarios, the reviewer's repros give the right answers, and error values in each input are contained.

## ⚠️ Before listing — Dec
1. Put in your own turnover from your last two tax returns (and any property income). Does the answer match what HMRC or your accountant told you?
2. Re-check the thresholds and deadlines on gov.uk on the day you list.
3. Screenshots: the Dashboard and the Deadlines tab.

## Etsy listing
**Title:** Making Tax Digital Income Tax Checker UK | Do I Need MTD, Start Date and Quarterly Deadlines | Sole Trader Landlord Spreadsheet

**Price:** £4

**Description:**
Making Tax Digital for Income Tax started in April 2026 for people over £50,000, and from 6 April 2027 it covers sole traders and
landlords with more than £30,000 of qualifying income in 2025-26. This spreadsheet tells you, on gov.uk's published rules, whether
and when it applies to you, and then lists every deadline.

• Type your turnover and property income (before expenses) for each tax year; started part-way through a year? It scales it up, as HMRC does
• See whether you're over £50,000, £30,000 or £20,000 for the year that counts, and the date you'd start
• Flags estimates and missing years that could make your start date earlier
• Every quarterly update and tax return deadline from your start year (up to 2030-31), with standard or calendar periods
• Type the date you send each one: on time, late, due soon and "may give a penalty point" are shown
• Dashboard: the answer in one line, your next deadline, anything late, and a chart of income against the threshold

Important: this is a planning and checking spreadsheet. It is NOT Making Tax Digital software: it doesn't keep your digital records
or send anything to HMRC. You'll still need software that works with MTD. Rules can change, so check gov.uk. Not tax advice.

What you get: 1 × Excel file (.xlsx), made for desktop Microsoft Excel. Instant download.

How it was made: designed for UK sole traders and trades. The spreadsheet was built with the help of AI tools, and the formulas were checked against an independent calculation.

**Tags (13):** making tax digital · mtd income tax · quarterly updates · sole trader uk · self assessment · tax deadlines · landlord uk · self employed uk · small business uk · roofer spreadsheet · trades spreadsheet · tax planner · income tax uk
