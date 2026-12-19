# START HERE — Dec, read this first when you're back

## ⚡ SHORT PATH (19 Dec 2026, evening) — your whole job is 3 steps
1. Open the Etsy shop at etsy.com/sell in your own name (ID, bank, card; ~30 min).
2. Make the developer app at developers.etsy.com. Send Claude "done" + the keystring (public app id); the shared secret goes only in the secure form Claude sends. Click Allow once.
3. Look through the six listings on one page (`review-page/index.html`, also a private claude.ai page Claude made) and say "publish".
Claude then uploads everything and puts them live on the planned days. The Excel/Word test day (`products/TEST_DAY.md`) is now
optional: the files were tested in LibreOffice and pass the official Office file-format rules plus a check for the usual Excel
"repair" causes (`products/excel_audit.py`, all 37 spreadsheets and the 10 CV-pack Word files), but have not been opened in
Microsoft Excel/Word itself. Any buyer problem gets a fixed file.

## ⭐ UPDATE 19 Dec 2026 — the new plan (read this before the rest)
You asked for "something that works, not something I'll like", so the roofing products are on hold and the next products were picked
from **sales evidence** (`DEMAND_EVIDENCE.md`): what already sells in volume on Etsy, not what fits your trade.
- **Wave 1 is built, tested and independently reviewed** (6 products, all in `products/`):
  39 UK Budget Planner (£4) · 41 UK Wedding Planner (£5) · 40 UK CV Template Pack (£4) · 37 MTD for Income Tax checker (£4) · 42 UK Debt Payoff Planner (£4) · 43 UK Side Income & Online Selling Tracker (£4, for the January tax-return rush).
  Each spreadsheet was checked against an independent calculation on dozens of random examples and has built-in error checks.
  Every reviewer finding was fixed.
- **The whole plan is in `LAUNCH_PLAN.md`:** a new, non-roofing shop identity, your ~2 hours of steps, spend well under £500
  (about £65–£110 by week 6, nothing spent until the shop is open), a weekly measure-and-double-down table, and a day-45 stop rule.
- **What only you can do:** open the Etsy shop in your name, make the Etsy developer app (key through the secure form only), test the
  six files once in real Excel/Word (`products/TEST_DAY.md` steps 29, 31–35, about 75 min), then check and publish the drafts I create.
- **Honest expectation:** not guaranteed. The same research found UK-only shops with 0–1 sales; most new listings take weeks to get seen.
  Money made so far: £0, because nothing is listed yet.

The rest of this page is the earlier (roofing) plan, kept for reference.

## The honest headline
- **Trading:** about 400 strategy and setting tests on gold minute data, 2023–2026, with real costs. That covers ICT, London breakout,
  zone recovery/hedging, 30 classic strategies, plus US500, EUR/USD and silver on the same years of minute data. 0 of 236 passed across the four markets. **Nothing passed.** There is no "click start" trading bot
  that makes money, and I won't pretend there is. Proof: `gold-research/FINDINGS_GOLD.md` §13–14.
- **Long-term money:** the Golden Butterfly portfolio works (`GOLDEN_BUTTERFLY.md`) — for when there's capital.
- **Money now:** two businesses are built and ready. Neither is guaranteed. They need you for the legal bits only,
  because accounts and payments have to be in a real person's name.

## Route B — digital products (fastest to switch on; about 2½–3½ hours for the first five, about 6½ hours to get everything listed)
Nineteen products ready to list (two also as KDP paperbacks) and three bundles are finished in `business/products/`. They are UK roofing calculators, a CIS tracker, job costing,
an invoice template, a day-rate calculator, a tools/van register, a team timesheet, a roof survey notebook, a repair price list builder, a late-payment chaser, an enquiry & marketing tracker and job forms. A guarantee certificate is also built, but it is held back: AI-written guarantee wording shouldn't be sold unless a solicitor approves it. All are formula-checked, and 01–05, 07, 08 and 14–21 have also been through an independent "try to break it" review, with every finding fixed and re-tested.
**New (18 Dec): I type the listings in for you.** `business/etsy_lister/` uses Etsy's official seller API to put every product
into your shop as a draft (title, description, tags, price, images, download file). You check and publish; Etsy bans listings with
no human involvement, so your check is required. Read `etsy_lister/README.md`.
1. Open an Etsy seller account in your name (30 min). Your ID, a bank account and a card are needed. Listing fee $0.20 per listing.
   Then create a "Seller App" at developers.etsy.com (10 min) and tell me. I'll send a secure form for the key. Never paste it in chat.
2. For each product: use it once on a real job, tell me anything that's off, and take screenshots. **`products/TEST_DAY.md`** puts
   all of them into 3 sittings (about 4 hours) by testing most of them on the same real job.
   **This step is required, not optional.** Since 22 Oct 2026 Etsy bans listings made with no human involvement,
   and your real-world testing is what makes them genuinely yours.
3. I create the drafts. You open each one, check it, answer Etsy's "how was it made / AI" question honestly, and press Publish (2–3 min each).
   The first listing image is already made for each product (`etsy-thumbnail.png`, a real render of the file). Add your own photos/screenshots after it.
   **Suggested first five** (quickest to test, widest appeal): 07 quote & invoice template, 14 day-rate calculator,
   01 pitched roof calculator, 05 job costing tracker, 15 tools & van register. List the rest over the following weeks.
4. Realistic: £0 in month 1. Most likely £0–£300/month in year 1, more if 2–4 products catch on. See `03-marketplace-products-research.md`.

## Route A — the roofer kit, sold by a rep (bigger, slower)
Everything is in `business/route-a/`:
- pitch script, objections, rep agreement, recruitment ad
- client checklists and client templates
- demo website, leaflet, and a step-by-step tool set-up guide
1. Register as a sole trader with HMRC (if you aren't already) and pay the ICO fee of £52 (25 min).
2. Start the GoHighLevel 14-day trial, or the cheap DIY version, following `06-setup-guide.md` (1–2 hours). Set up the demo number.
3. Post the rep ad (`04-recruitment-ad.md`). I can screen the replies if you paste them in.
4. Or skip the rep for the first three clients. You know roofers, and three founding clients at £195 are the proof this works.
5. Realistic: it loses money until about 2 clients (~£75/month in tools). About £450–£500/month profit at 5 clients and about £1,100/month at 10.

## What I need from you (only things I legally can't do)
- [ ] Etsy account + Seller App (Route B; then I create the drafts) and/or GoHighLevel or Twilio account plus a business bank account (Route A)
- [ ] Try each product on a real job and tell me what to fix
- [ ] Decide: rep, or sell the first 3 kits yourself?
- [ ] Never paste passwords or API keys into the chat. Use the account settings pages.

## Still running in the background
- US500, EUR/USD and silver: tested on the same four years of minute data on 18 Dec, nothing passed (FINDINGS §14).
- `business/WORK_LOG.md` has an hourly record of what was done.
