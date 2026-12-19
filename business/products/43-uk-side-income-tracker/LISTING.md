# Product 43 — UK Side Income & Online Selling Tracker spreadsheet (own items vs trading, £1,000 allowance, platform report check)

**Why this one:** chosen from sales evidence, not from our trade (see `business/DEMAND_EVIDENCE.md` #5, 19/12/2026): UK sole-trader and
reseller tax trackers are a real, seasonal demand, and January (the 31 January Self Assessment deadline) is the window, which is now.
Honest warning from the same report: **direct UK evidence is weak** (one UK shop selling MTD sheets shows 4 sales). The expected result is
**0–15 sales, mostly in January**. It's a cheap test, listed in time for January.

**File:** `UK-Side-Income-Tracker.xlsx`. Rebuild with `build_side.py`; it has 9,325 formulas and 0 errors.
It uses only long-standing Excel functions (SUM, SUMPRODUCT, COUNTIF, IF, DATE, YEAR, MONTH, ROUND, TEXT) and no macros.
Made for desktop Excel and tested in LibreOffice; not tested in Google Sheets or Numbers.
Tabs: Start Here · Dashboard · Sales (500 lines) · Other Costs (200 lines) · Settings.

**What it does:**
- **Sales:** date, where (from your own list of up to 15 places), item, type, amount received, item cost, fees, postage you paid, notes.
  The type keeps **own unwanted items** (the loft clear-out) apart from **trading** (bought to resell, made to sell, services).
  Profit per trading line; a status per line ("Trading sale: sold at a loss", "Own item over £6,000: Capital Gains Tax may apply").
- **Other Costs:** packaging, materials bought in bulk and other selling costs not tied to one sale, by tax year.
- **Dashboard (for the tax year you choose, 6 April to 5 April):** trading sales (gross), costs, profit using your costs, profit using the
  £1,000 trading allowance instead, and which is lower; own items sold (number and total) and any over £6,000; a plain-English line on
  what gov.uk says for those figures, with the right dates (for 2025-26: register by 5 October 2026 — or now, if missed — and file online and
  pay by 31 January 2027, plus any payments on account); a loss note when costs are more than sales;
  sales, costs and profit by month with a chart.
- **Platform report check (calendar year you choose):** for each online platform, the number of sales of goods and the total received,
  against the reporting thresholds (30 sales or 2,000 euros, about £1,700). Own items count too; fully refunded £0 lines don't. It says when a
  platform is likely to report you ("probably not reported" when under), and that being reported doesn't by itself mean tax is due.
  Services are shown separately: the limits are for goods, so services are usually reported whatever the amount.
- **Checks:** bad dates, places not in the list, types not in the list, text or negative amounts, error values, duplicate place names,
  inserted, deleted, cut or cleared rows, something typed below a table, and typed-over totals. All are flagged on the Dashboard.

**Rules used (checked on gov.uk on 19/12/2026; in the file as short quotes and pointers, not advice):**
- Trading allowance "up to £1,000 a year", gross income; £1,000 or less: usually no need to tell HMRC; over: register by 5 October after
  the tax year; allowance OR expenses, not both — https://www.gov.uk/guidance/tax-free-allowances-on-property-and-trading-income
- **Allowance rising to £3,000 (found 19/12/2026, after the first build):** "The government is increasing the trading allowance to £3,000
  from 6 April 2027"; "for the tax year 2027 to 2028 onwards"; the Self Assessment reporting threshold rises with it; "Legislation in the
  Finance Bill 2026-27" (not law yet) — https://www.gov.uk/government/publications/income-tax-increasing-the-trading-allowance/increasing-the-trading-allowance
  (published 28 October 2026). The file now uses £1,000 up to 2026-27 and £3,000 from 2027-28 (both editable in Settings), and says so.
  **Seasonal re-check:** once the Finance Bill passes (spring 2027), confirm, then update the title/description to mention £3,000.
- Personal possessions: "you probably do not have to pay Income Tax"; over £6,000 "you may need to pay Capital Gains Tax"; sets count
  together; "You're probably trading if you sell goods that you have: bought intending to sell for a profit; made, including items you make
  for a hobby" — https://www.gov.uk/guidance/check-if-you-need-to-tell-hmrc-about-your-income-from-online-platforms
- Platform reporting from 1 January 2024; not reported if "fewer than 30 sales of goods in a calendar year" and "less than 2,000 euros
  (about £1,700)"; "does not automatically mean you owe tax" — https://www.gov.uk/guidance/selling-goods-or-services-on-a-digital-platform
- Online return and payment 31 January; paper 31 October — https://www.gov.uk/self-assessment-tax-returns/deadlines
- **Not covered (said in the file):** other income, Scottish bands, VAT, National Insurance, Universal Credit, sets of items, cars and
  short-life items. Services: gov.uk's platform guidance gives the 30 / 2,000 euro exception for goods only. Whether the platform thresholds are per platform is not stated on gov.uk; the file checks each platform separately and
  says each platform works out its own figures.

**Honest limits / legal pointer:** a record-keeping tool with gov.uk pointers, not tax advice. It doesn't decide whether someone is trading;
the buyer chooses the type. The allowance, € amount and years are editable in Settings in case rules change. Re-check the gov.uk pages each
January and April. Keep "HMRC-approved", "tax-proof", "avoid tax" and income promises out of the listing.

**Worked example** (made up; tax year 2025-26, which is what a January 2027 buyer files; the file opens on it): 16 sales on 5 places
(3 own items, 13 trading) and 3 other costs.
- Trading sales £1,488.50; costs on sales £707.05; other costs £66.25; profit using costs £715.20; using the allowance £488.50 → "Using the allowance".
- Own items: 3 sold, £210, none over £6,000. Platform check 2025: goods under the thresholds on every platform ("probably not reported");
  the one service sale is flagged "Services: usually reported, any amount".

**How it was checked:** see the bottom of this file (filled in after the tests and review).

## ⚠️ Before listing — Dec (about 10 minutes)
1. Open it once in real Excel (desktop, or the free Excel for the web). No "repair" message; the Dashboard should say All OK and show the chart.
2. Type two or three real sales from a platform statement. Do the totals match the statement?
3. Screenshots: Dashboard and Sales. Use the clean file (example data).
4. List it before January if possible: the demand is mostly in January.

## Etsy listing
**Title:** UK Side Hustle Income Tracker Spreadsheet | Online Selling & Reseller Profit Log, £1,000 Trading Allowance, Self Employed

**Price:** £4

**Description:**
Keep track of what you sell online or on the side, and see your tax-year figures in pounds.

• Log up to 500 sales: where, what, amount received, item cost, fees and postage
• Keeps your own unwanted items apart from trading (bought to resell, made to sell, services)
• Tax-year totals (6 April to 5 April): sales, costs and profit
• Compares the trading allowance with your actual costs and shows which gives the lower profit (£1,000 now; the announced rise to £3,000 from 6 April 2027 is built in and editable)
• Shows the dates that apply to your figures (register by 5 October, file and pay by 31 January) and what to do if you've missed one
• Checks each online platform against the 30 sales / 2,000 euros reporting thresholds
• Flags any own item sold for over £6,000
• Sales and profit by month, with a chart
• Built-in checks flag missing or invalid entries

What you get: 1 × spreadsheet file (.xlsx), made for Microsoft Excel on a computer. It isn't made for Google Sheets, Apple Numbers or phones. Instant download.
It comes with made-up example sales so you can see how it works. Clear them and add your own.

Please note: this is a record-keeping tool with pointers to GOV.UK guidance (checked December 2026), not tax advice. It doesn't work out the tax or National Insurance you owe, and it isn't connected to or approved by HMRC. Rules change, and other income can change the answer: check GOV.UK or ask an accountant about your own situation.

How it was made: the spreadsheet was built with the help of AI tools, and its totals were checked against an independent calculation.

**Tags (13):** side hustle tracker · reseller tracker · online selling log · self employed uk · trading allowance · sales tracker · profit tracker · small business uk · income tracker · expense tracker · self assessment · craft business · uk tax year

## How it was checked
- **Independent Python model** of every Dashboard figure: tax-year totals, the allowance comparison and label, own items and the £6,000 count,
  sales/costs/own items by month, every platform row (counts, totals, wording) and every line's status.
- **Random tests:** 120 random workbooks, 0 differences (45 after the review fixes, then 30 more after the £1,000/£3,000 year-based allowance was added): 0–155 sales, 1–8 places, dates across 2023–2028
  including 1–10 April, own items over £6,000, £0 sales, platforms crossing 30 sales or £1,700, losses, bad dates, unknown places and types,
  text and negative amounts, case and space differences, and broken Settings (bad years, duplicate names, Yes/No typos).
- **Error values** (=NA(), =1/0) in 44 input cells across Settings, Sales and Other Costs stay in their own cells. One leak (an error in Type
  reached the Dashboard through AND()) was found and fixed.
- **Real LibreOffice row operations,** each flagged by CHECKS: cutting a sale row, deleting or inserting Sales rows, clearing a row's
  formulas, typing over a profit or platform figure, deleting an Other Costs or Settings row, and typing below a table. Sorting the sales
  (by date or amount) keeps every total right.
- **Independent review (19/12/2026),** with the four gov.uk pages read live. 12 points, all dealt with:
  1. the 5 October date has passed for the January buyer: now says "missed it? register now" (HMRC sets a deadline 3 months from its letter);
  2. costs could be counted twice (bulk materials in both places) and the cash basis timing: "count each cost once" and a cash-basis note added, example fixed;
  3. no refund route: guidance added, and £0 lines no longer count as platform sales;
  4. a loss showed "Allowance covers it": now "A loss: costs are more" plus a note that a loss can be claimed on a return;
  5. services were under-warned: now "usually reported, any amount";
  6. "not reported" sounded certain: now "probably not reported";
  7. the default tax year didn't suit the January buyer: now opens on 2025-26, with a line saying so;
  8. the allowance exceptions (income from an employer or a connected company or partnership): added;
  9. payments on account: mentioned;
  10. sorting is blocked by protection in Excel: Start Here says how (unprotect, sort, protect);
  11. mileage and simplified expenses pointer, one copy per tax year, "not connected to or approved by HMRC" and "doesn't work out the tax you owe": added;
  12. "flag typos and mistakes" overstated: now "flag missing or invalid entries"; the title ending changed.
