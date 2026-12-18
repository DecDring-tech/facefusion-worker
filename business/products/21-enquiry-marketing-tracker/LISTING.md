# Product 21 — Enquiry & Marketing Tracker (UK trades)

**File:** `Enquiry-and-Marketing-Tracker-UK.xlsx`. Rebuild with `build_enquiry.py`; it has 1,562 formulas and 0 errors.
Only Excel-2007-era functions are used, so it works in any Excel and in Google Sheets.
Tabs: Start Here · Dashboard · Settings (up to 12 sources, margin) · Enquiries (300 rows) · Spend (200 rows).

What it answers: "Which adverts, lead sites and listings actually bring me paying work, and which just cost money?"
There are no tax or legal figures in it, so nothing needs a yearly re-check.

**Worked example (made-up enquiries Oct–Dec 2026, 30% margin, checked by hand):**
- 18 enquiries, 17 quotes, 8 jobs won and 6 lost (win rate 8 ÷ 14 answered = 57%; 3 still waiting),
  £14,780 of work won, £720 of marketing spend.
- Lead-buying site: 6 enquiries, 5 quotes, 2 won (£220 + £650 = £870) and 2 lost; spend £120 + £95 + £70 = £285.
  Cost £47.50 per enquiry and £142.50 per job won. Estimated profit 870 × 30% − 285 = **−£24** (shown in red).
- Trade directory site: 1 job won at £3,200, spend £255, estimated profit £705.
- Leaflets: £140 spent and no jobs yet, so −£140.
- Word of mouth: £8,780 won at no cost. Three quotes (£12,380) are waiting for an answer.
- Date filter tested on a copy: November 2026 only gives 7 enquiries, £1,030 won, £220 spent, £89 estimated profit.
  That matches by hand.
- Independent review (18 Dec) found 9 issues. All are fixed and re-tested on copies:
  - A quote with no outcome counts as waiting (4 / £14,380).
  - "Won" with no quote shows ADD QUOTE £ and is left out, so a win rate over 100% can no longer happen.
  - The win rate is won ÷ (won + lost).
  - A duplicate source name shows DUPLICATE and is ignored (totals stay 18 / £720).
  - A name with * ? ~ is flagged, because those act as wildcards.
  - Text dates and text amounts are flagged (DATE IS TEXT / AMOUNT IS TEXT).
  - A time on the last day is included: 30/11 14:30 is in a November filter.
  - A To date before the From date shows a warning.
  - A refund typed as −£20 brings spend down to £700.
- Problem rows (source not in the list, no source, no amount) are flagged in red, counted on the Dashboard, and left out of
  the figures until they're fixed.

The default source names are generic ("Online map listing / reviews", "Lead-buying site", "Trade directory site",
"Social media") so there are no brand names in images. Buyers rename them to the sites they use.

## ⚠️ Before listing — Dec
1. Put in your own enquiries for the last 2–3 months (on a copy) and what you paid for adverts and leads.
   Does the Dashboard match your gut feeling about which ones are worth it? If it surprises you, check why. That is the selling point.
2. Are the 10 default sources the right ones for a UK roofer? Rename or add any that are missing.
3. Screenshots: the Dashboard (with the red loss on the lead site), the Enquiries tab, the Spend tab.

## Etsy listing
**Title:** Marketing Tracker UK | Enquiry Log & Lead Source Tracker | Cost Per Job Won | Trades Spreadsheet Roofer Builder

**Price:** £7

**Description:**
Paying for leads, directory listings, leaflets or adverts? This shows which ones actually bring paying work, and which just cost money.

• Log every enquiry: date, customer, where they found you, job type, quote, and won/lost/waiting
• Log every marketing cost: lead fees, monthly listings, leaflets, adverts, signage
• For each source it shows enquiries, quotes, jobs won and lost, win rate, work won, money spent, cost per enquiry and cost per job won
• An estimated profit after marketing for each source, using your usual margin (red when a source loses you money)
• Pick dates to look at one month, a quarter or a whole year
• Shows quotes still waiting for an answer, so you can follow them up
• Flags rows with a missing or mistyped date, source or amount in red (they're left out of the figures until you fix them)

Comes with 10 common sources (word of mouth, website, online map listing, trade directory, lead-buying site, social
media, van signage, leaflets…). Rename them or add your own.

What you get: 1 × Excel file (.xlsx). Works in Excel and Google Sheets. Instant download.
The estimated profit uses one margin for every job, so it's a rough guide. Money spent in one month (leaflets, signage, a yearly
listing) can bring jobs months later, so look at a few months together. This is a record-keeping tool, not financial advice.

How it was made: designed and tested by a UK roofer. The spreadsheet was built with the help of AI tools.

**Tags (13):** marketing tracker · lead tracker · enquiry log · cost per lead · advertising tracker · trades marketing · roofer spreadsheet · builder spreadsheet · trades spreadsheet · small business uk · self employed uk · spreadsheet template · customer enquiries
