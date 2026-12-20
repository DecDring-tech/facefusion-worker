# Etsy lister: puts our products on YOUR Etsy shop as drafts

This tool uploads the products in `business/products/` to **your own** Etsy shop through Etsy's official
connection for sellers (the "Open API v3"). It creates **drafts** only: nothing goes live until you have looked at it
and said yes. It never lists product 18 (the guarantee certificate is on hold until a solicitor approves the wording).

**Important:** Etsy bans "bot-generated listings without human involvement" (rules from 22 Oct 2026). This tool
types the listings in for you, but **you** still check each draft, add your own photos, answer Etsy's AI question and
press Publish (or tell Claude to publish that product). See `../products/SHOP_SETUP.md`.

---

## Cloud route (19 Dec 2026): Claude runs it, Dec never opens a terminal
1. Dec opens the shop and makes the app (steps 1–2 below), then tells Claude "done" plus the app's **keystring**. The keystring
   is the app's public id: it appears in the Etsy approval link anyway. The **shared secret is never put in chat**.
2. Claude calls the secure credential form for host `api.etsy.com`, header `x-api-key`. Dec types `keystring:shared_secret`
   (the two codes joined by a colon) into the form. The session's network proxy adds that header to every call; this
   process only ever holds a placeholder (`ETSY_VIA_PROXY=1`).
3. Claude runs `ETSY_VIA_PROXY=1 ETSY_API_KEY=<keystring> python3 etsy_lister.py auth --start` and sends Dec the link.
   Dec clicks **Allow**. The browser then shows "can't connect" at localhost. That's expected. Dec copies that whole address and
   sends it to Claude. The code in it works once, only with the verifier saved on Claude's machine, and expires in minutes.
   Claude runs `auth --finish '<address>'`.
4. Claude runs `shop-text --yes` (shop announcement), `list 43 37 --create`, then `publish 43 37 --yes`, and the
   rest on the days in `../products/SHOP_SETUP.md` §0, after Dec has looked through `../review-page/` and said "publish".
5. Every week Claude runs `stats` (views, favourites, sales and gross £ per listing, plus the LAUNCH_PLAN §5 verdict) and saves
   it to `stats/YYYY-MM-DD.md`. Only totals are kept: no buyer names, addresses or messages. ⏳ VERIFY that Etsy's API still
   returns `views` on the first run; if not, use the Stats page in Shop Manager for views.
⏳ The approval (`.tokens.json`) lives only on Claude's cloud machine. If that machine is replaced, step 3 is done again
(one more Allow click). `state.json` (listing ids) is also not in git, so Claude copies each new listing id into `../WORK_LOG.md` to rebuild it if needed.

## What YOU have to do (about 1 hour, once)

### 1. Open your Etsy shop (in your own name)
1. Go to etsy.com/sell and sign up with **your** name and email.
2. Etsy asks for: photo ID, your bank account (for payouts), a debit or credit card (for fees), your address and date of
   birth. Use your own details. The account, money and tax are all in your name.
3. Pick the shop name (ideas and checks in `../products/SHOP_SETUP.md` section 1), fill in the profile and policies from
   that file.
4. Etsy makes you add a first listing to open the shop. You can add product 01 by hand (copy the text from its
   `LISTING.md`) and let the tool do the rest, or follow Etsy's steps and delete that listing afterwards.

### 2. Create your "Seller App" (this gives you the keys)
Etsy says: *"New apps are created as Seller Apps, for sellers building tools for their own shop. Eligible sellers are
approved within minutes."* You need an **active shop in good standing** first (step 1).
1. Logged in as yourself, go to **developers.etsy.com** and choose to create / register an app.
2. Name it something like "My shop lister". Describe it honestly: "Uploads my own digital products to my own shop as drafts".
3. In the app's settings add this **callback URL** exactly (⏳ the setting may be called "Callback URLs" or "Redirect URIs"):
   `https://localhost:3003/etsy-callback`
4. Under **Your Apps** you will see two codes: the **keystring** and the **shared secret**. Treat the shared secret like a password.
   **Do not paste either into a chat.**

### 3. Put the keys in your terminal (they're never saved in the project)
Open a terminal in the project folder and type the lines below. With `read -rs`, what you type or paste is **hidden**, so
it won't show on screen. After each `read` line, paste the code and press Enter.
```bash
read -rs ETSY_API_KEY && export ETSY_API_KEY          # paste the keystring, press Enter
read -rs ETSY_SHARED_SECRET && export ETSY_SHARED_SECRET   # paste the shared secret, press Enter
```
These only last until you close that terminal. (On Windows, use WSL or ask Claude for the PowerShell version.)

### 4. Approve access once
```bash
python3 business/etsy_lister/etsy_lister.py auth
```
1. It prints a link. Open it in the browser where you are logged in to Etsy and click **Allow access**. The tool asks for five permissions:
   **read and write your listings**, **read your shop** and **change your shop's text** (announcement, message to buyers), and
   **read your orders** (`transactions_r`). Etsy's order data includes buyers' names, addresses and messages. The tool only
   adds up sales per listing for the weekly `stats` and never saves or shows anything about a buyer.
2. Your browser then goes to an address starting `https://localhost:3003/etsy-callback?code=...` and probably says
   "can't connect". That's normal.
3. Copy that whole address from the address bar and paste it **into the terminal** (not into a chat). Press Enter.
4. It prints your **shop id**. Then type: `export ETSY_SHOP_ID=` followed by that number.

The approval is stored in `business/etsy_lister/.tokens.json` (private, never committed). It renews itself every hour and
lasts 90 days if unused. After that, run `auth --force` (or, in the cloud route, `auth --start`) again.

### 5. Choose the category once
```bash
python3 business/etsy_lister/etsy_lister.py taxonomy --search template
```
This prints Etsy's categories with "template" in the name, with their numbers. Choose the one that Etsy's own listing form
suggests when you type "spreadsheet template" (the category you'd pick by hand), then `export ETSY_TAXONOMY_ID=<number>`.
The tool won't create anything until this is set.

### 6. After the tool has made a draft
In **Shop Manager → Listings → Drafts**, open each draft and:
- check the title, price, description and tags;
- add your own photos (Job tab, results, a phone screenshot, a real photo; see SHOP_SETUP §5);
- answer Etsy's question on how the item was made, including the AI question (the tool can't set this, because Etsy's API has no field for it);
- only if you have done the product's TEST_DAY test, keep "designed and tested by a UK roofer". If not, change it to
  "designed for UK roofers";
- then press **Publish**, or tell Claude "publish 01" and it runs `publish 01 --yes`.

---

## What Claude runs (after your steps)
```bash
python3 business/etsy_lister/etsy_lister.py parse -v          # checks every listing against the shop rules
python3 business/etsy_lister/etsy_lister.py list 01            # dry run: shows exactly what would be sent
python3 business/etsy_lister/etsy_lister.py list 01 --create   # makes the DRAFT, uploads its images (thumbnail, what's-inside, then any etsy-preview-N.png) + the file
python3 business/etsy_lister/etsy_lister.py publish 01 --yes   # only after you've checked the draft and said so
python3 -m unittest business/etsy_lister/test_etsy_lister.py   # tests (no internet)
```
- One or a few products at a time, following the launch order in SHOP_SETUP §6. `--create` refuses to run without named products.
- Running `--create` again **updates** the same draft and doesn't make a duplicate. The listing numbers are kept in `state.json`
  (private). Changed files are replaced. A price change is NOT sent; change the price in Shop Manager.
- If Etsy refuses a `.xlsx`/`.docx` file, add `--zip`. That sends those files inside a `.zip`. Etsy's help page lists
  `.zip` and `.pdf` but not `.xlsx` or `.docx`.
- Bundles (`B1`, `B2`, `B3`) are sent as one `.zip`, because a listing can hold at most 5 files. They have no picture yet, so add
  one before publishing. List a bundle only after its products are live.

## Costs, and no promises
- **Listing fee: 0.20 USD for each listing you publish**, and again every time it renews (every 4 months, or when it sells).
  Source: Etsy Help, "Fees and Listing Multiple Quantities", checked 18 Dec 2026. Drafts are free. All 19 products + 3 bundles
  would cost about 22 × $0.20 = $4.40, which Etsy charges in pounds.
- Etsy also takes fees on every sale (transaction fee, payment processing fee, regulatory operating fee, and Offsite Ads
  if a sale comes from an Etsy advert). ⏳ The full fees page (etsy.com/legal/fees) blocked our check, so confirm the current
  rates there. Our research figures are in `../03-marketplace-products-research.md`.
- **Sales are not guaranteed.** Most Etsy listings sell little or nothing, and many shops never make a sale (see the research file).
  This tool saves typing. It does not bring buyers.

## Files
| File | What it is | In git? |
|---|---|---|
| `etsy_lister.py` | the tool (Python standard library only) | yes |
| `test_etsy_lister.py` | tests with a fake Etsy (no internet) | yes |
| `.tokens.json` | your Etsy approval | **no** (ignored) |
| `state.json` | which Etsy listing number belongs to which product | **no** (ignored) |
| `plan.json`, `build/` | generated by `parse` / `list` | no (ignored) |

Your keys are read from the terminal's environment (`ETSY_API_KEY`, `ETSY_SHARED_SECRET`, `ETSY_SHOP_ID`, `ETSY_TAXONOMY_ID`).
The tool never prints them and never writes them to a file.
