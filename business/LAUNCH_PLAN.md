# Test launch plan — new direction (written 19/12/2026)

**The aim:** find out, within 4–6 weeks and for well under £500, whether any of these products sell. Then put the money and time
into the ones that do. The products are chosen from **sales evidence** (`DEMAND_EVIDENCE.md`), not from our trade.

**Honest expectation:** the most likely result for the first 3 months is £0–£300 in total. Most new Etsy shops sell little at first, and
sales history and reviews build slowly. This is a cheap, measured test, not a promise. Nothing here is guaranteed.

---

## 1. What goes up first (wave 1: 6 listings)
| # | Product | Why it's in wave 1 | Price | State |
|---|---|---|---|---|
| 39 | UK Budget Planner | The strongest evidence: the biggest digital category on Etsy. Few listings are UK-specific | £4 | Built, tested, reviewed (9 fixed) |
| 41 | UK Wedding Planner | A 2025 shop reached 652 sales; buyers have an urgent, one-off need | £5 | Built, tested, reviewed (14 fixed) |
| 40 | UK CV Template Pack | Shops with 51k–115k sales; we only need a UK angle | £4 | Built, reviewed (6 fixed) |
| 37 | MTD for Income Tax checker | Timely: MTD starts April 2026 (over £50k) and April 2027 (over £30k), and January is the Self Assessment month. It suits any sole trader or landlord, not just trades | £4 | Built, tested, reviewed (14 fixed) |
| 42 | UK Debt Payoff Planner (snowball / avalanche) | A strong sub-niche of budgeting, and it pairs with 39 | £4 | Ready (reviewed, 14 points fixed) |
| 43 | UK Side Income & Online Selling Tracker | Evidence row 5: seller tax trackers sell mostly in January (Self Assessment), which is now. UK evidence is weak: expect 0–15 sales | £4 | Built, tested, reviewed (12 fixed) |

**Wave 2** (weeks 2–4, only once wave 1 is live): narrow routine printables (**built: 44 Visual Routine Cards**, A4 + US Letter, not UK-only; reviewed, 12 points fixed; needs one test print); more CV designs (a 2-page version, a graduate CV);
a wedding "on the day" pack. **Ready to list once 39, 42 and 43 are live:** Bundle 8, the UK Money Planner Bundle (39 + 42 + 43, £9 instead of £12; `products/BUNDLE-LISTING.md`). We build more of whatever gets views and favourites, and drop what doesn't.

The trade products (01–38) stay unlisted for now, apart from 37. Etsy evidence for trade templates is weak (shops show 1–10 sales).
They're there if a buyer ever asks.

## 2. Shop identity (replaces the roofer-only version in `products/SHOP_SETUP.md`)
The new products are for households, couples and job seekers, so the shop shouldn't be "for roofers".
- **Name ideas** (plain, no trade marks known): SortedSheetsUK · PlainPlanUK · TidySumsUK · HomeSheetsUK.
  Check each on Etsy, Google and the UK IPO trade mark search before choosing.
- **Shop title:** Simple spreadsheets and templates for UK life: budgets, weddings, CVs and tax.
- **About:** "Clear, UK-specific templates in pounds and UK spelling. Every spreadsheet has built-in checks, and its formulas are tested
  against an independent calculation. I use AI tools to help build them, and I check and test each one before it's listed."
  Only say "I test each one" once Dec has done the step for that product in `products/TEST_DAY.md` (steps 29, 31, 32, 33, 34 and 35).

## 3. What Dec does (about 2 hours in total, spread over a week)
**Now shorter (20 Dec):** the 3-step short path at the top of `START_HERE.md` replaces most of this list; the Excel/Word test day is optional.
1. **Open the Etsy shop** in your own name, with your own bank details (60–90 min). Etsy may charge a one-off set-up fee, which it shows at sign-up.
   Never paste passwords or bank details into this chat.
2. **Make an Etsy developer app** so Claude can create draft listings (`etsy_lister/README`). Give Claude the key through the secure form only.
3. **Test the 6 wave-1 products** in real Excel or Word (`products/TEST_DAY.md` steps 29, 31, 32, 33, 34, 35; about 75 min). Tell Claude anything odd.
4. **Look over each draft** Claude creates (launch order, announcement and FAQ: `products/SHOP_SETUP.md` §0; 43 and 37 first, for January), answer Etsy's "how it was made" (AI) question honestly, and press Publish.
5. **Once a week (10 min):** send Claude the numbers from Etsy's Stats page (views, visits, favourites and orders for each listing), or a screenshot of it.

## 4. Money (well under £500; nothing spent until the shop is open)
| Item | When | Cost |
|---|---|---|
| Listing fees ($0.20 each, renewed every 4 months or on each sale) | Day 1 | about £1 |
| eRank Basic (keyword research) | optional, months 1–3 | about £5 a month |
| Etsy Ads, on the 2 listings with the most views | from day 15, for 30 days, £2–3 a day | £60–£90 |
| Etsy's fees on each sale (6.5% transaction, 4% + 20p payment processing, and a 20p renewal; Etsy adds VAT to its fees if you're not VAT-registered) | taken from each sale | about 75–95p on a £4 sale, so you keep about £3.10 |
| **Total by week 6** | | **about £65–£110**, with the rest held back |

**Stop rule:** if wave 1 has no sales by day 45 *and* fewer than 100 views per listing, stop the ads. Report back honestly, and rethink
before spending more.

## 5. Measure and double down (weekly)
Claude runs `etsy_lister.py stats` every week and saves the table to `etsy_lister/stats/` with this verdict for each listing.
| What the stats show after 2 weeks | What it usually means | What we change |
|---|---|---|
| Under about 50 views | Search isn't finding it | Title, tags and the first photo (eRank keywords) |
| Views, but almost no favourites | The photo or price doesn't appeal | New first image; try a lower price |
| Favourites, but no sales | Close, but not convinced | Description, more preview images, a price test (£3 vs £5) |
| Any sales | There's demand | 2–3 related products and a bundle, and ads on that listing |

### If something sells: what to build next (ready-made plan, so the reaction takes days, not weeks)
Build these only after real sales of the listing in the first column. Each idea comes from the same evidence rows in
`DEMAND_EVIDENCE.md`. Each one goes through the usual checks: random tests against an independent calculation, an independent
review and an honest listing.
| If this sells | Build next (2–3) | Bundle | Ads test |
|---|---|---|---|
| 39 Budget planner | UK bills and subscriptions tracker; sinking funds / savings pots; a couple's shared budget | 39 + new ones (and Bundle 8) | £1/day for 2 weeks on 39 only |
| 42 Debt payoff | Credit card / BNPL payment tracker; "no-spend month" challenge sheet | Bundle 8 | Only if 42 has 2+ sales |
| 43 Side income | Mileage and use-of-home log; Vinted/eBay stock and profit sheet; "tax to set aside" sheet | 43 + new ones | No: the season is short (January) |
| 37 MTD checker | Quarterly update record sheet (income and expenses by quarter, for sole traders and landlords) | 37 + 43 | No |
| 41 Wedding planner | "On the day" timeline and supplier contacts; hen/stag budget splitter; editable PDF signs | Wedding bundle | £1/day if 41 has 2+ sales |
| 40 CV pack | 2-page CV; graduate/school-leaver CV; career-change CV | CV bundle (all designs) | No: crowded, ads costly |
| 44 Routine cards | Chore chart with the same icons; school-morning visual timetable; extra card pack (holidays, swimming, dentist) | Routine bundle | Only after 3+ sales |
Spend rule: beyond the one §4 ads test (the 2 most-viewed listings from day 15), ads go only on a listing that has already sold:
at most £30 per listing per test, stopped after £15 of spend with no sale. Total spend stays inside the §4 budget.

## 6. Admin and law (pointers, not advice)
- **Tax:** Etsy income is extra trading income. It goes on your Self Assessment (tell your accountant). Since 2024, Etsy reports
  sellers' sales to HMRC once they pass 30 sales or about €2,000 a year (the digital platform reporting rules).
- **VAT:** Etsy says it collects and pays VAT on digital downloads bought by UK and EU buyers. Check the VAT section of your shop settings.
- **Consumer law:** digital downloads lose the 14-day cancellation right only if the buyer agrees to that before the download. Etsy's
  checkout handles this, but be fair with refunds for files that don't work.
- **Honesty:** no fake reviews. Don't ask friends to buy and review (this is illegal under the DMCC Act 2024, and against Etsy's rules).
  Disclose AI use on every listing. Never claim a product will save money or get someone a job.
