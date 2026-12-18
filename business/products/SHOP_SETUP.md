# Etsy shop set-up pack (for Dec — about 60–90 minutes the first time)

Rules to keep the shop safe (from `../03-marketplace-products-research.md`):
- A real person (you) must be involved in every product: you test it on real jobs, and you look over and publish every listing yourself. Claude's lister (`business/etsy_lister/`) only uses Etsy's official API to make DRAFTS of named products in your own shop; nothing goes live until you've checked the draft, answered Etsy's "how it was made" AI question and pressed publish (or told Claude "publish NN" after checking it). No mass auto-posting.
- Disclose AI use on every listing (the "How it was made" line is already in each `LISTING.md`) and tick Etsy's AI question honestly.
- No brand names in titles, tags or images (Marley, Redland, Checkatrade, HMRC logo, Excel logo…). Writing "made for Microsoft Excel" in the description is fine. Only add "works in Google Sheets" for a file once it has been checked there.
- No fake reviews, and don't ask friends to buy and review — that's illegal (DMCC Act 2024) and against Etsy's rules.
- Each listing's "How it was made" line says *designed and tested by a UK roofer*. Only list a product after you've done its test in `TEST_DAY.md`. If you list one you haven't tested, change that line to "designed for UK roofers".

## 1. Shop name (pick one, then check it)
Ideas (plain, describes what you sell, no trademarks I know of):
- RoofersToolbox UK — RooferSheets — TradeSheetsUK — SiteToolsUK — RoofCalcUK — VanDeskUK
Before choosing: search the name on Etsy, Google and the UK IPO trade mark search (gov.uk → "search for a trade mark").
Don't pick a name that's already a trade mark or a company in trades software.

## 2. Shop profile text
**Shop title (headline):** Spreadsheets, calculators and forms for UK roofers and trades.

**About (story):**
> I'm a working UK roofer. I got fed up with pricing jobs on the back of a receipt and chasing CIS statements, so I put together the tools I wanted: quote calculators for pitched and flat roofs, a job costing tracker, invoice templates that handle VAT, reverse charge and CIS, and the paperwork I use on site.
>
> I run each tool on a real job of mine before it goes in the shop. They're built for Microsoft Excel (each listing says which version). I use AI tools to help build and check the spreadsheets, and I check and adjust everything myself.

_(Dec: only list a product once you've done its "run one real job through it" step — otherwise that sentence isn't true. Every product has also had an independent check for errors and misleading claims; that is not the same as a real-job test.)_
>
> Questions or something not working? Message me. I reply within 1–2 working days.

(Change any line that isn't true for you before posting it.)

**Announcement:** New: roofing quote calculators for pitched and flat roofs (GRP, EPDM, felt). Instant download, made for Microsoft Excel.

## 3. Policies (Etsy fills most of these in; your answers)
- **Digital items:** instant download. Because it's digital content delivered straight away, buyers agree at checkout that they lose the 14-day cancellation right. Etsy handles this wording.
- **Refunds:** "If a file won't open or doesn't work as described, message me and I'll fix it or refund you." UK consumer law gives buyers remedies for faulty digital content anyway (Consumer Rights Act 2015), so don't say "no refunds ever".
- **Privacy:** use Etsy's standard privacy policy. You only get buyers' data through Etsy.

## 4. FAQ (paste into the shop's FAQ)
- **Does it work on my phone?** The spreadsheets are made for Excel, which has a free phone app. Editing is easiest on a laptop or tablet.
- **Do I need Excel?** Each listing says what it's made for. Only say Google Sheets works for a file once it has been opened and checked there (TEST_DAY.md, Sitting 3).
- **Will it work for my exact tiles?** The tile and slate data is editable. Put in the cover width and gauge from your manufacturer's data sheet.
- **Is the tax stuff official?** No. It's a record-keeping and estimating aid, not tax advice or Making Tax Digital software. Check gov.uk or ask your accountant.
- **Can I share it with my mate?** Please don't. It's licensed for one business. Buy one each and it keeps the tools coming.

## 5. Listing photos (digital items need previews showing what the buyer gets)
For each product, 5–7 images, at least 2000 px on the shortest side:
1. Hero: **already made**: `etsy-thumbnail.png` in each product folder (3000 × 2250, a real render of the file + title).
   When you upload it, Etsy may show a square crop in search results. Use the thumbnail crop tool in the listing editor so the title stays visible.
2. The inputs tab with example figures.
3. The results or quote tab.
4. A phone screenshot (in the Excel app, or in Google Sheets once that file has been checked there).
5. "What's included" image: **already made**: `etsy-whats-inside.png` in each spreadsheet folder, built from the file's real tab names (`make_inside.py`).
6. A real photo: the printed quote or form on a clipboard, van seat or roof job (no customer addresses visible).
Free tool for adding titles to screenshots: Canva (free plan). Don't use other sellers' mock-ups or paid fonts you haven't licensed.

## 6. Launch order (7 days, about 30 minutes a day once the products are tested)
- Day 1: shop set-up (this page) + list **01 Pitched roof calculator**
- Day 2: list **02 Flat roof calculator**
- Day 3: list **07 Quote & invoice template**
- Day 4: list **05 Job costing tracker**
- Day 5: list **08 Job forms**, plus **03 CIS tracker** if tested
- Day 6: list **09 Tax pot planner**, plus **10 Log book** printable (and KDP paperback)
- Day 7: list the **Bundle** (only once 01, 02, 05, 07 and 08 are all live), and **04 CIS contractor pack** only if a real CIS contractor has checked it
Spacing them out looks natural and lets you fix problems early. Don't pay for Etsy Ads until a listing has had a few organic sales.

## 7. After launch
- Tell me which products get views but no sales (title/photo problem) and which get no views (search problem). I'll rewrite titles and tags.
- Post a short "I made this for myself" in your local trade Facebook groups only where the group rules allow it, and say it's yours.
- Every February: I re-check the tax figures and you re-upload the updated files.

## Rule added 18 Dec 2026 — cancellation notices (from the product 02/08 reviews)
None of our quote products (01, 02, 07) or the paperwork pack (08) include the cancellation information or the model
cancellation form a roofer must give homeowners for jobs agreed at the customer's home or by phone/email (Consumer
Contracts Regulations 2013). Each one now says so in the file and the listing. We do NOT write our own cancellation
notice (same reason as §5.7: legal wording written by AI shouldn't be sold) — buyers are pointed to their trade body or
the official model form on legislation.gov.uk. A possible later product: only if a solicitor or trade body writes/checks it.
