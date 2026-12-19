# Product 31 — Van Mileage vs Actual Costs Checker & Working-from-Home Flat Rate (UK sole traders)

**File:** `Van-Mileage-vs-Actual-Costs-Checker-UK.xlsx`. Rebuild with `build_simplified.py`; it has 8,240 formulas and 0 errors.
Only long-standing Excel functions are used (SUMPRODUCT, INDEX, MATCH, TEXT; no macros). Made for desktop Excel; not tested in
Google Sheets or Numbers.
Tabs: Start Here · Dashboard · Settings · Vehicles (5) · Costs (800 rows) · Home (12 months) · Lists (hidden).

What it does: for each vehicle, the business share of its running costs (actual costs method) next to HMRC's flat rate per
business mile (simplified expenses), which is more, and which method the owner can use: stuck on the flat rate if they already
use it for that vehicle; no flat rate if they've ever claimed capital allowances, the vehicle's cost as an expense, or its actual
costs in an earlier year (BIM75005: you can only change method when the vehicle is replaced). Parking, tolls and congestion
charges for business trips are added on top of either (BIM75005). The Home tab gives the working-from-home flat rate month by month.

Rules and rates (gov.uk "Simplified expenses" vehicles and working-from-home pages, checked 19 Dec 2026): cars and goods vehicles
55p a mile for the first 10,000 business miles and 25p after, motorcycles 24p, for 2026-27 (45p / 25p / 24p before 6 April 2026);
flat rate is instead of buying and running costs (insurance, repairs, servicing, fuel); parking, tolls, congestion charges
and other travel on top; once on
the flat rate for a vehicle, stay on it while it's used for the business; no flat rate for a vehicle already claimed through
capital allowances or as an expense; sole traders and partnerships with no company partners; working from home only at 25+ hours a
month: 25–50 £10, 51–100 £18, 101+ £26; phone and internet not included. The 10,000 miles at the higher rate is for all cars
and vans on the flat rate together (ITTOIA 2005 s94F(3)–(4), checked on legislation.gov.uk 19 Dec 2026): the file gives it to
vehicles already on the flat rate first, then to the others in row order. Rates for 2027-28 onwards aren't known
yet: CHECKS asks for them, and the 2026-27 rates are used until they're typed in.

**Worked example (made-up, checked by hand; tax year 2026-27):**
- Transit: 18,000 miles, 14,500 business (80.6%); running costs £6,150 (fuel, insurance, repairs, tyres, road tax, MOT, finance
  interest; a fuel receipt from March 2026 is flagged as last tax year and left out) → actual £4,954.17; the car below is
  already on the flat rate and uses 2,000 of the 10,000 higher-rate miles, so flat rate 8,000 × 55p + 6,500 × 25p = £6,025;
  flat rate £1,070.83 more; parking £64 on top.
- Old Caddy (cost already claimed as an expense): flat rate not allowed; actual 50% of £1,600 = £800.
- Car (already on the flat rate): must stay on it; 2,000 × 55p = £1,100; parking £12.
- Vehicle claim £7,925; parking £76; working from home £84 (months of 30, 30, 60, 20, 0, 45, 110, 40 hours → £10, £10, £18,
  £0, £0, £10, £26, £10); total £8,085. A note says the flat-rate cars and vans have 16,500 miles between them.
- Independent review found 11 points (main one: the 10,000 miles was applied per vehicle, overclaiming £600 in this
  example; also tolls belong on top, the switching rule, unflagged row deletes); all fixed and re-tested: both vehicles on the
  flat rate (£6,625 + £500 = 10,000 × 55p + 6,500 × 25p), two vans choosing it (£9,125 for 24,500 miles), a £40 toll added on
  top, a vehicle with costs but 0 miles flagged, real LibreOffice row deletes on Vehicles, Costs and Home and an insert all
  warned in CHECKS.
- Re-tested on copies: a motorcycle (4,000 × 24p = £960); exactly 10,000 miles (£5,500); 2025-26 (45p: Transit £5,625, car £900);
  2027-28 (CHECKS asks for the rates; typed rates are used); business miles more than total miles, Yes and Yes on both questions,
  "maybe" for Yes/No, an unknown vehicle, an unknown cost type, text or minus amounts, hours as text are all flagged and left out;
  vehicle names in a different case or with spaces still match; 50.5 hours = £10, 101 = £26, 25 = £10.

## ⚠️ Before listing — Dec
1. Put in your van's real miles and last year's van costs (from the cash book or bank statement). Do the two figures look right
   to you and your accountant?
2. Did you ever claim the van's cost, capital allowances or its actual costs? Check the Yes/No answers match what your accountant did.
3. Screenshots: the Dashboard and the Vehicles tab.

## Etsy listing
**Title:** Van Mileage Rate vs Actual Costs Calculator UK | Simplified Expenses | Working From Home Flat Rate | Sole Trader

**Price:** £5

**Description:**
Self-employed: should you claim 55p a mile for your van, or the actual costs? Once you choose a method for a vehicle you have
to stick with it until you replace the vehicle, so it's worth working out both. This spreadsheet does it for each vehicle.

• Business share of your real running costs (fuel, insurance, repairs, tyres, MOT, road tax, lease, finance interest)
• HMRC's flat rate per business mile: 55p for the first 10,000 miles and 25p after for cars and vans in 2026-27, 24p for motorcycles
• Which is more, and whether the flat rate is open to you (not if you've claimed the van's cost or its actual costs before)
• Parking, tolls and congestion charges for business trips added on top
• Shares the 10,000 miles at 55p across all your cars and vans on the flat rate
• Working from home flat rate, month by month, from the hours you work at home
• Highlights missing or mistyped entries, with a list of what to fix

What you get: 1 × Excel file (.xlsx), made for desktop Microsoft Excel. Instant download.
Rates checked on gov.uk in December 2026; HMRC can change them each tax year. Not tax advice: it doesn't include the cost of
buying a vehicle and doesn't work out your tax. For sole traders and partnerships with no company partners:
not for limited companies (they can't use simplified expenses). Check with gov.uk or an accountant before you choose.

How it was made: designed for UK roofers and trades. The spreadsheet was built with the help of AI tools.

**Tags (13):** mileage allowance · van mileage · mileage rate uk · simplified expenses · sole trader uk · self employed uk · working from home · expense calculator · tax return uk · van running costs · trades spreadsheet · small business uk · spreadsheet template
