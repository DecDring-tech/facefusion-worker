# 17 — Rug Avoidance Mastery · Part 2: 🟡 Intermediate Forensics

Part 1 taught the basic checks: safety-checker reports, mint and freeze authority, LP burns and honeypot tests. Part 2 covers the rugs those checks miss, the ones that come from **people** rather than contract switches: hidden insider supply, bundles, snipers, serial-rugger devs, linked wallet clusters, faked volume and faked communities.
After this part you should be able to take a token that "passes RugCheck", open an explorer, GMGN/Axiom, Bubblemaps and the token's socials, and within 10–20 minutes produce your own estimate of **how much supply one group really controls, who they are, and whether the activity around the token is real**.
Every threshold here is a **rule of thumb that traders use, not a law**. Thresholds shift with the token's age and stage, the chain and the current meta (⏳). Use them to decide where to look harder, not as a pass/fail stamp. *Not financial advice.*

**Contents**
- 17.9 Holder distribution red flags
- 17.10 Bundle detection step by step
- 17.11 Sniper & insider supply analysis
- 17.12 Dev wallet forensics: funding source, history, serial ruggers
- 17.13 Cluster & Bubblemaps analysis
- 17.14 Fake volume, wash trading & bot-made charts
- 17.15 Social due diligence: account age, follower quality, renamed accounts
- 17.16 Website, Telegram & Discord red flags
- Part summary · Quick-reference card

**Builds on:** → 6.6–6.10, 6.12 (research basics) · → 9.6–9.11 (scam types) · → 10.7 (bundle forensics) · → 16.2 (60-second rug check) · → Part 1 (17.1–17.8)

---

## 17.9 — Holder distribution red flags

**Level:** 🟡 Intermediate

**What it is**
- Holder distribution is how a token's supply is split across wallets. A **red flag** is a pattern showing that one party, or a few, can crash the price whenever they choose.
- This goes beyond the single "top 10 %" figure from 6.6. You read the **shape** of the list, the **quality** of the wallets, their **age**, their **cost basis** and the **trend** over time.
- A holder list is a list of *addresses*, not *people*. The real work is turning addresses into **entities**: one person can own 40 addresses, and one address (a CEX) can hold funds for a million people.
- There are four layers of analysis: **concentration** (how much the top holders own), **independence** (whether they are really separate), **quality** (real wallets vs fresh/dust wallets) and **behaviour** (whether they are accumulating or distributing).

**What it's used for**
- Estimating the **maximum sudden sell pressure**: how much of the pool's SOL/ETH the top entities could pull out if they sold together.
- Finding hidden dev or insider supply that the screener's "dev holds 0%" label misses.
- Deciding position size, or deciding not to enter at all. High concentration means smaller size or a pass (→ 17.30).
- Monitoring a position you already hold. Changes in distribution often show up **before** the price moves.

**How to spot & avoid it**
1. **Pull the holder list from at least two sources:** the explorer's holders tab (Solscan / Etherscan / Basescan) plus a terminal such as GMGN, Axiom or Birdeye. Labels, exclusions and refresh speed differ between tools ⏳.
2. **Remove wallets that aren't dump risk:** the bonding-curve account (pre-graduation on pump.fun-style launchpads, the curve is usually the #1 "holder"), the AMM pool vault, burn/incinerator addresses, labelled CEX wallets, and genuine lock/vesting contracts.
3. **Verify every exclusion by clicking it.** A wallet a tool calls "LP" should be owned by the DEX program. On EVM, a so-called "locker" or "staking" contract that the deployer owns is **dev supply**, not locked supply (→ 17.7).
4. **Recompute top-10 and top-20 % on circulating supply** after exclusions. Many screeners show these numbers with the pool included or excluded inconsistently ⏳.
5. **Apply concentration rules of thumb** (post-graduation, ex-pool): top 10 under ~20% is comfortable; 20–30% calls for caution; **over 30% is a red flag** (matching 16.2); over ~50% means one group decides your fate. These figures are heuristics, not laws.
6. **Single-wallet rules of thumb:** any unexplained wallet over ~5% deserves a click-through. Over ~10% is an instant NO (16.2) unless it's provably benign, such as a labelled CEX or a public vesting contract.
7. **Read the shape, not just the total.** Organic lists decay smoothly (3.1%, 2.4%, 1.9%, 1.5%…). A **"staircase"** of many near-identical balances (fifteen wallets each holding 1.1–1.3%) is the classic fingerprint of one buyer splitting supply.
8. **Check the age of the top 20–50 holders.** If more than roughly a third are fresh wallets (created hours before launch, no other history), treat them as one entity until proven otherwise.
9. **Read the "fresh wallet %" or similar metric** on GMGN/Axiom ⏳, then verify a sample by hand. Definitions of "fresh" vary between tools (by wallet age, transaction count or both).
10. **Check holder P&L and cost basis** (GMGN-style holder PnL views ⏳). Top wallets sitting on 20–100× unrealised gains are an **overhang**: supply that profits from selling into you.
11. **Look for dust inflation.** If holder count is high but most wallets hold under $1–2 worth, the holder number is padding (→ 9.8). Count wallets holding more than ~$50–100 instead.
12. **Compare the holder-count trend with price over the last hours.** Price up with meaningful holders rising is healthy. Price up with holders flat or falling means accumulation by a few, or fake holders being cleaned out.
13. **Watch for transfers, not just sells.** A top holder moving tokens to several new wallets is often preparing a quieter distributed sell.
14. **Re-run the check after graduation or migration.** Distribution can change completely at that moment, and some insiders exit exactly there (→ 17.17).

**Why it's good**
- It's fast, free and objective. Concentration is visible on-chain to anyone, and no marketing can hide it completely.
- It catches many dangerous tokens before you spend time on charts or socials.
- It gives you a number you can feed into sizing and scoring (→ 17.26, 17.30).
- Distribution trend is one of the few signals that can warn you *during* a trade, not just before it.

**Why it's bad / risks / limitations**
- **Stage matters.** A ten-minute-old curve token is naturally concentrated, and the same numbers mean something different at $20k than at $20M market cap.
- **Splitting defeats top-10 metrics.** Supply split across 200 wallets of 0.2% each looks perfect on a top-10 view. Only cluster analysis (→ 17.13) catches it.
- **Labels lag and are sometimes wrong.** Mislabelled pools, unlabelled CEX wallets and stale caches all distort the numbers ⏳.
- Benign large holders exist: exchanges, publicly disclosed treasuries, vesting contracts and market makers. Not every whale is a rugger.
- It's only a snapshot. Distribution can change in one block, so a clean list at minute 5 tells you little about minute 50.

**Expert notes**
- Think in **"effective top 10"**: the top 10 *entities* after you merge linked wallets. That's the number that matters, and it's usually much worse than the screener's figure.
- Always compare concentration with **liquidity**. In a constant-product pool (→ 10.2), selling an amount equal to the pool's whole token reserve pulls out ~50% of its SOL/ETH and cuts the price by ~75%. If any single entity holds that much, one decision ends your trade.
- **Trend beats snapshot.** The healthiest pattern is top-entity concentration slowly falling while the number of wallets holding more than ~$100 keeps rising. That's distribution to *new* people.
- Exact-duplicate percentages (two wallets each holding precisely 2.000% or the same raw amount) almost never happen by chance. Treat them as a link.
- A brand-new meme with a **CEX deposit address** among its top holders usually means someone is staging tokens to sell on a CEX (or an OTC deal). Without an announced listing, that's a warning, not a bull signal.
- Top holders that **never sell** while price rises 10× aren't necessarily diamond hands. They can be warehousing supply for a single coordinated exit. Check their links (→ 17.13).
- On EVM, also check **contract holders**: a "rewards", "marketing" or "staking" contract the dev controls is dev supply under another name (→ 17.18).

**Worked example** *(hypothetical)*
- $FROGX trades at $400k market cap, 2 hours after graduating, with 1,200 holders. The screener shows "Top 10: 41%".
- The #1 holder (21%) is the PumpSwap pool vault, which you verify is owned by the DEX program. Ex-pool, the top 10 is about 24%: caution, but not alarming on its own.
- Positions #4–#19 are sixteen wallets each holding 1.4–1.6%, roughly 24% in total. All were created about 3 hours before launch and have no other history: a textbook staircase.
- Of the 1,200 holders, around 700 hold under $2 each. The realistic count of meaningful holders is closer to 300.
- **Verdict:** the effective top entity probably controls ~24% on its own, more than the pool's own ~21% token reserve. By constant-product maths, one full sell from that group would pull out roughly half the pool's SOL. Pass, or at most a tiny "lottery" size with a hard exit plan.

**Related:** → 6.6 Holder distribution · → 9.8 Fake holders · → 17.10 Bundle detection · → 17.13 Cluster analysis · → 17.26 Rug-risk scoring · → 10.2 AMM math

---

## 17.10 — Bundle detection step by step

**Level:** 🟡 Intermediate

**What it is**
- A **bundle** (in rug-forensics language) is a set of buys from several wallets that execute **together with, or immediately after, token creation**, controlled by one party. The aim is to grab cheap supply while looking like many independent early buyers (→ 9.6).
- On **Solana**, this usually means a **Jito bundle**: a group of transactions that land together and in a fixed order (historically capped at 5 transactions per bundle ⏳), or one transaction that buys for several wallets at once.
- On **EVM chains**, the equivalent is several wallets buying in the same block as the liquidity add (often via private builders such as Flashbots), or a single contract call that buys and distributes to many addresses.
- **Bundle % ≠ sniper %.** Snipers are fast buyers who may be independent strangers (→ 17.11). Bundlers are, by definition, one party wearing many masks. Tools often blur the two, so you have to separate them yourself.
- The single launchpad **"dev buy"** in the creation transaction (on pump.fun-style platforms) is disclosed and shown as the dev's holding. The concern is **multi-wallet** buying that hides how much the dev side really holds.

**What it's used for**
- Finding the **true insider share** that "dev holds 0%" or "top 10: 18%" hides.
- Spotting launches built to dump: large bundles are a strong predictor of a sharp sell-off at the first spike or at graduation.
- Sizing the remaining **overhang**: how much bundled supply is still unsold and waiting.

**How to spot & avoid it (hands-on workflow)**
1. **Start with the terminal metrics.** Open the CA in GMGN, Axiom or Photon and note "Bundler %" / "bundled at launch" and "bundle % still held" ⏳. Write the numbers down so you can check them against your own findings.
2. **Find the creation transaction.** On Solscan, open the token mint and go to the oldest activity (or use the launchpad page's trade list sorted oldest-first). Note the **creation slot**, the creator and the fee payer.
3. **List every buy in the creation slot and the next ~3 slots.** On Solana a slot is roughly 0.4 seconds, so four slots is under two seconds. Record wallet, amount (SOL and tokens), % of supply and order.
4. **Open each early buy transaction.** Look for:
   - a SOL transfer to one of Jito's published **tip accounts** (evidence of a bundle);
   - a **fee payer different from the buyer** (someone else paid for this wallet's trade, which is a hard link);
   - **several buyer wallets inside one transaction**, which is definitive.
5. **Trace each early wallet's funding.** Open its first incoming SOL transfer; Solscan, GMGN and similar tools may show a "funded by" field ⏳. A shared funder, a funding chain (A→B→C) or funding from the dev is a link.
6. **Check funding timing.** Wallets funded minutes before launch, holding exactly enough SOL for one buy plus fees, are throwaway bundle wallets, not people.
7. **Check size patterns.** Identical sizes (2.00, 2.00, 2.00 SOL), stepped sizes (1.91, 1.93, 1.95) or sizes that land each wallet on a near-identical token balance are fingerprints.
8. **Check what happened next.** Use the token's **transfers** view, not just swaps. Bundled wallets often send tokens to fresh wallets within minutes to break the visible link. Those tokens are **still bundled supply**.
9. **Sum it up in three numbers:** bundled % at launch; % sold since; % still held, *including* tokens moved to secondary wallets.
10. **Compare with the terminal's figure.** If your manual total is much higher, trust yours and note that the tool's heuristic missed hops.
11. **On EVM,** find the block with the pool creation and first liquidity add (the pair's creation/`Mint` events on Etherscan/Basescan), list the buys in that block and the next one or two, and check the same fingerprints: shared funder, identical amounts, one contract buying for many addresses.
12. **Decide using rules of thumb** (bundle supply still held, linked to the dev side): under ~5% is usually tolerable; 5–15% calls for caution and smaller size; **over ~15% is a NO** (matching 16.2); over ~30% bundled at launch tells you the launch was built for insiders, even if they've since sold.

**Why it's good**
- Bundling is the most common way modern launchpad tokens hide insider supply, so detecting it removes a large class of rugs.
- The evidence is on-chain and permanent. Slot numbers, fee payers and funding transfers can't be edited later.
- Once you've done the manual walk-through a few times, you know how far to trust each terminal's "bundle %" figure.

**Why it's bad / risks / limitations**
- **False positives:** independent sniper bots also land in the creation slot, and big CEX hot wallets fund thousands of unrelated users.
- **False negatives:** skilled bundlers fund through several hops, different CEX accounts, bridges or older "aged" wallets, and randomise sizes to beat simple detectors.
- You can't always prove a Solana transaction was in a Jito bundle from a normal explorer alone. Tip transfers and ordering are strong evidence, but not every bundle leaves an obvious tip in every transaction ⏳.
- Tool definitions differ: some count "same-slot buys", others "same-bundle buys", others use their own heuristics ⏳. The same token can show 8% on one terminal and 30% on another.
- It takes 10–20 minutes by hand, and on a fast launch the price may have moved before you finish. That's an argument for passing, not for skipping the check.

**Expert notes**
- **One link proves little. Three independent links build a case:** for example, shared funder + same slot + near-identical size, or same fee payer + later transfers to a common wallet.
- **Bundled-and-sold vs bundled-and-held** are different risks. A bundle that sold in the first minutes has removed its overhang but showed intent. A bundle that is *still holding* at 5× is a loaded gun.
- Watch the bundle around **graduation/migration** (→ 17.17). A common pattern is to hold through the curve to make the token "look strong", then exit into the fresh DEX liquidity.
- **"Aged" wallets** (wallets with months of trivial activity) are sometimes used to beat "fresh wallet" filters. Look for aged wallets that were all topped up from the same source shortly before launch.
- **Rent and dust sweep-back** is a late link. Bundle wallets often send their leftover SOL (or closed-account rent) back to a common wallet hours later, proving after the fact that they were one entity.
- On pump.fun-style launches, the dev buy is visible and capped by the curve maths, which is why hidden **multi-wallet** buying became the preferred concealment method. Treat "dev holds 0%" as meaningless until the bundle check is done.
- A "low bundle %" on a token that launched with **no visible trading for several slots**, then sudden simultaneous buys from linked wallets, may be bundling *after* creation. Extend your window beyond slot 0.

**Worked example** *(hypothetical)*
- $MOONPUP launches on a Solana launchpad. GMGN shows "Bundler: 6%".
- On Solscan, the creation slot contains the dev buy (2%) and **7 other buys of 1.50–1.52 SOL each**. Five of those transactions include a tip transfer to a Jito tip account.
- Six of the seven wallets were funded 4–9 minutes before launch with 1.56 SOL each, from a single intermediary wallet. That intermediary was itself funded from a wallet that also funded the deployer.
- Each bundle wallet got about 3.1% of supply (~21.7% in total). Within 15 minutes, four of them **transferred** (not sold) their tokens to eight fresh wallets. The terminal now counts only the remaining three as "bundlers", hence the 6%.
- **Your number:** about 21.7% bundled, about 0% sold, about 21.7% still held by the dev side, plus the 2% dev buy, so roughly 24% dev-controlled. That's well over the ~15% line. **Pass.**

**Related:** → 9.6 Bundled launches · → 10.6 MEV & Jito · → 10.7 Bundle detection forensics · → 17.11 Snipers & insiders · → 17.13 Cluster analysis · → 17.17 Launchpad rug patterns

---
## 17.11 — Sniper & insider supply analysis

**Level:** 🟡 Intermediate

**What it is**
- **Snipers** are bots or fast traders that buy in the first seconds or blocks of a launch. Many are **independent professionals** with no link to the dev; they buy everything early and sell fast (→ 8.8).
- **Insiders** are wallets with **privileged information or access**: the dev's friends, team wallets, pre-briefed KOLs, paid call-group operators, or anyone who knew the CA, time or narrative before the public did.
- The two overlap in practice. Insiders often **pose as snipers** so their early buys look like normal bot activity rather than an allocation.
- Terminals now label these groups ("Sniper", "Insider", "Bundler", "Dev", "KOL", and on some tools labels like "rat trader" for insider-like wallets) and show what share each group still holds ⏳. Label definitions vary between tools and change often.
- **Sniper/insider supply analysis** answers three questions: how much cheap supply sits in early hands, **who** those hands belong to, and **how fast they are leaving**.

**What it's used for**
- Quantifying **overhang**: tokens bought at a tiny fraction of the current price that are likely to be sold into later buyers.
- Telling apart an **unlucky** early dump (independent snipers taking profit) and a **designed** dump (insiders exiting a launch built for them).
- Timing: many traders wait for the sniper flush to finish before considering an entry (→ 8.11).
- Spotting launches where a KOL or call group was **front-running its own audience** (→ 17.22).

**How to spot & avoid it**
1. **Read the group metrics first:** sniper count, sniper % held, insider %, top-holder PnL. Note which tool and time you read them at ⏳.
2. **Open the "first buyers" panel** (for example GMGN's first-70-buyers view, which marks each wallet as holding, partly sold, sold out or bought more ⏳). This is the fastest overhang gauge available.
3. **Count retention.** If most of the first ~70 buyers are **still fully holding** at 10×+ from their entry, a lot of very profitable supply hasn't been sold yet.
4. **Click the biggest snipers.** An **independent sniper bot** usually has thousands of tokens in its history, buys and sells across many launches within minutes, and uses a consistent tool. A **fresh wallet** whose only trade is this token is far more likely to be an insider.
5. **Check the pre-announcement window.** Find the first public CA post (X, Telegram, launchpad stream) and compare its timestamp with the first buys. **Buys before the CA was public, from wallets that aren't bots,** mean someone was told.
6. **Check KOL-linked wallets.** Wallet-tracking tools (GMGN, Cielo, Arkham labels ⏳) tag many known KOL wallets. A KOL wallet buying 2–20 minutes *before* that KOL posts the call is front-running (→ 17.22).
7. **Check whether "snipers" are linked to each other or to the dev,** using the funding and transfer checks from 17.10 and 17.13. Linked snipers are insiders, whatever the label says.
8. **Measure sell velocity.** In the trades list, filter by the early wallets. Are they selling in steady chunks into every pump (distribution) or did they exit cleanly in one go (done)?
9. **Estimate overhang in money terms:** tokens still held by snipers and insiders × current price, then compare with the pool's SOL/ETH side. If the overhang is larger than the pool, the chart has a ceiling until it's absorbed.
10. **Rules of thumb:** snipers + insiders still holding **over ~15% is a red flag** (16.2); over ~25% is a pass for most traders; insider-labelled supply over ~10% on its own deserves real caution. Heuristics only.
11. **Re-check after each pump.** Early wallets that sold 30% at the first spike and are now quietly selling the rest into a second leg are telling you who the exit liquidity is.

**Why it's good**
- It turns vague worry ("is this sniped?") into a measurable overhang you can compare with liquidity.
- First-buyer panels and labels make a decent first pass possible in under a minute ⏳.
- It helps you separate normal launch mechanics (snipers exist on every hot launch) from tokens designed to fleece buyers.

**Why it's bad / risks / limitations**
- Labels are heuristics. A genuine early believer can be tagged "insider", and a careful insider can be tagged nothing at all.
- Independent snipers aren't harmless. Their profit-taking still hits your position, even if it isn't a scam.
- KOL wallet labels cover only **known** wallets. Many promoters use unlabelled or rotating wallets.
- Pre-announcement buying isn't always insider trading. Bots watch launchpad feeds and buy instantly, before any post exists. The key is whether the early wallets are **bots with history** or **fresh wallets with no history**.
- Insider or front-running behaviour can be illegal in some jurisdictions and contexts (→ 12.8), but in an unregulated meme market you should assume no one will stop it.

**Expert notes**
- **A clean holder list *after* the sniper flush is a better signal than a clean list at launch.** It means the cheap supply has already been sold to people who chose the token at a higher price (→ 9.7).
- **Snipers who hold for hours without selling are suspicious.** Profit-taking bots rarely sit through a 5× without trimming. Patient "snipers" are often insiders waiting for a bigger exit.
- Insider wallets tend to **stage exits around catalysts**: a KOL wave, a DexScreener boost or ad, a rumoured CEX listing, or graduation. Mark those moments on the chart and watch the early wallets then.
- Look at **entry price spread**. Real snipers enter over the first few seconds at rising prices. Insiders often all share an almost identical entry because they bought in the same slot or bundle.
- The **"dev sold" alert** is a weaker signal than insider retention. A dev selling 2% matters less than an unlabelled 20% cluster that hasn't moved yet.
- On celebrity/political launches, the biggest "insider" is often the **official allocation** itself. Analyse unlocks and team wallets as insider supply (→ 17.23).
- If the panel shows nearly all early buyers **sold out** and the price is still holding with rising meaningful holders, overhang risk is lower. Remaining risk then comes from new whales, not launch insiders.

**Worked example** *(hypothetical)*
- $GOBLIN is 40 minutes old, at $1.1M market cap, with $95k of pool liquidity (about half in SOL). The terminal shows "Snipers: 31, holding 12%; Insiders: 9%".
- The first-buyers panel shows 52 of the first 70 wallets still **fully holding**, at an average entry around $30k market cap (≈37× up).
- Of the 31 snipers, 19 are well-known bot wallets with thousands of past trades; 12 are fresh wallets created the same morning, all funded via one exchange withdrawal pattern within a 6-minute window.
- The 12 fresh "snipers" hold about 8% and the "insiders" another 9%: roughly 17% of supply sitting at ~37× profit. At $1.1M market cap that's about $187k of tokens, against roughly $47k of SOL in the pool.
- **Verdict:** linked early supply of ~17% is over the ~15% line, and the overhang is about 4× the SOL side of the pool. Any rally is likely to be sold into. Pass, or wait to see whether those 12 wallets exit before reconsidering.

**Related:** → 8.8 Sniping new launches · → 8.11 Second-leg plays · → 9.7 Sniper & dev-insider dumps · → 17.10 Bundle detection · → 17.22 KOL-coordinated dumps · → 17.23 Celebrity launches

---

## 17.12 — Dev wallet forensics: funding source, history, serial ruggers

**Level:** 🟡 Intermediate

**What it is**
- Dev wallet forensics is the investigation of the **deployer/creator wallet** and, more importantly, the **wallets upstream of it**: who funded it, what else they funded and what they did before.
- 6.8 covered the basics: checking the dev's previous launches. Here we go deeper: **tracing funding 2–4 hops back**, mapping a **launcher network**, and reading **exit flows** (where proceeds go).
- **Serial ruggers** run launches like a factory: many fresh deployer wallets funded from a small set of hubs, launching dozens or hundreds of tokens, dumping each, and recycling the SOL/ETH into the next launch.
- The key mindset shift: **the deployer wallet is disposable; the funding hub is the identity.** A "clean, brand-new dev" often just means a fresh mask on a known face.

**What it's used for**
- Predicting behaviour from track record: a hub whose last 60 deployers all sold within 30 minutes will very likely do it again.
- Linking a "fresh" dev to past rugs that the screener's "dev history" panel doesn't show.
- Spotting a dev who is **selling secretly** through other wallets while the "dev holding" figure stays flat.
- Building your own **blacklist** of funders, deployers and patterns (→ 17.29).

**How to spot & avoid it**
1. **Identify the creator correctly.** On pump.fun-style launchpads, use the creator shown on the coin page or in RugCheck/GMGN. On EVM, use the explorer's "Contract Creator". Note that the **fee payer** of the creation transaction can differ from the creator. Record both.
2. **Read the dev's direct history.** Launchpad profiles list coins created. GMGN-style dev panels summarise "created X tokens, Y migrated/graduated" ⏳. On Etherscan/Basescan, filter the deployer's transactions for contract creations.
3. **For the last 5–10 launches, record:** peak market cap, time from launch to the dev's first sell, % the dev sold in the first hour, and where the token is now.
4. **Trace funding one hop back.** Open the deployer's first incoming SOL/ETH transfer. Solscan and Etherscan may show a "Funded by" field on the address page ⏳. Note the funder's address and the amount.
5. **Trace hops two to four.** Repeat for the funder and its funder. You're looking for a **hub**: a wallet that funded many deployers, many bundle wallets, or both.
6. **Check what else the hub funded.** If the hub sent 1–3 SOL to dozens of wallets that each deployed a token, you've found a launcher network. Check a few of those tokens' outcomes.
7. **Follow the exit flows.** After past launches, where did the dev's proceeds go: a CEX deposit address, a bridge, a mixer, or **straight into new deployer wallets**? Recycling into new deployers is the clearest serial-rugger tell.
8. **Check the dev's current token movements.** Look at transfers out of the dev wallet since launch. Tokens sent to fresh wallets that then sell is **dev selling in disguise**, even while "dev holds X%" looks unchanged.
9. **Check creator-fee behaviour where relevant.** Some launchpads pay creators a share of trading fees (pump.fun introduced creator rewards in 2025 ⏳). Claiming fees isn't a red flag in itself, but a dev who claims fees and has sold every token is farming, not building.
10. **On EVM, look for clone contracts.** Token Sniffer-style tools flag contracts similar to known scams ⏳. A deployer that keeps reusing the same bytecode with a tax switch or hidden mint is an instant pass (→ 17.18).
11. **Rules of thumb:** dev/funder linked to **any** confirmed rug is an instant NO. More than ~5 prior launches with zero graduations and fast dev exits: pass. Any previous token where the dev dumped more than half their bag within an hour: pass. Dev holding over ~5% (16.2): caution. Heuristics only.
12. **Save what you find.** Note funder addresses and tags in your wallet tracker (GMGN, Cielo or your own list ⏳) so the next launch from that hub is flagged instantly.

**Why it's good**
- Track records are hard to fake. Past on-chain behaviour can't be deleted, only hidden behind hops.
- Hub-level tracing defeats the "fresh wallet every launch" trick that makes surface-level dev checks useless.
- A personal blacklist compounds: each investigation makes the next one faster.

**Why it's bad / risks / limitations**
- **CEX withdrawals break the trail.** If the deployer was funded straight from a major exchange hot wallet, you usually can't see the person behind it.
- **Bridges, mixers and privacy tools** also break or blur the chain. Treat a mixer-funded deployer as a negative signal, but you won't get attribution.
- **Innocent shared funders exist.** Trading bots, launchpad routers, faucets and payment services touch thousands of unrelated wallets. A shared link to one of those proves nothing.
- Time cost: four-hop tracing takes 15–30 minutes. On a fast launch, decide upfront whether the trade is worth that time. If not, the default answer is no.
- Rug history isn't the only risk. A clean dev can still abandon a token, get hacked or sell for personal reasons.

**Expert notes**
- **CEX withdrawal fingerprints still leak information.** Several deployer or bundle wallets funded from the same exchange within a few minutes, with identical odd amounts (e.g. 3.137 SOL each), are probably one person even though the exchange hides the source.
- Serial ruggers often **reuse off-chain assets**: the same image host, metadata patterns, website template, Telegram bot or X account style. Off-chain reuse can link launches when on-chain links are broken (→ 17.15, 17.16).
- The dangerous combination is a **clean-looking dev plus a dirty cluster**. Sophisticated teams keep the deployer squeaky clean and do all the buying through bundles and "snipers" (→ 17.10, 17.11). Dev forensics must always be paired with cluster work.
- **"Dev bought back" is not reassurance.** Buy-backs from the dev wallet can be theatre to reset the "dev sold" alarm while linked wallets keep selling.
- For a CTO token (→ 4.14, 17.21), the original dev's history matters less than the **new** leaders' wallets: check whether the "community" wallets that took over are funded from the same hub as the original dev.
- Name services (ENS on Ethereum, SNS/.sol on Solana) and Arkham entity labels sometimes attach a real identity to a hub. Treat them as leads, not proof, and never publish personal details of private individuals.
- Keep a **two-list system**: a hard blacklist (confirmed rug funders, instant NO) and a watchlist (suspicious, size down). Review both monthly; launch networks rotate (⏳).

**Worked example** *(hypothetical)*
- $SPARK's deployer is 20 minutes old and has launched nothing before. The screener's dev panel shows "0 previous tokens" and looks clean.
- Hop 1: the deployer was funded with 2.04 SOL by wallet H1. Hop 2: H1 was funded by H0, which sent between 2.0 and 2.1 SOL to **47 different wallets** over the past three weeks.
- You open 8 of those 47: each deployed exactly one token, each token peaked between $40k and $150k, and in every case the deployer and a set of same-slot buyers sold within 25 minutes.
- Exit flows: proceeds from six of those eight launches went back to H0 within a day, and then out to fresh deployer wallets.
- **Verdict:** $SPARK comes from a launcher factory with a 0-for-8 track record in your sample. Add H0 and H1 to your blacklist. Pass, regardless of how good the meme or chart looks.

**Related:** → 6.8 Dev wallet history · → 4.14 CTOs · → 10.9 On-chain analytics · → 17.10 Bundle detection · → 17.13 Cluster analysis · → 17.21 CTO traps · → 17.29 Forensic post-mortems

---
## 17.13 — Cluster & Bubblemaps analysis

**Level:** 🟡 Intermediate

**What it is**
- **Cluster analysis** means grouping wallets that are probably controlled by the same entity, then treating the group's combined holdings as one position.
- **Bubblemaps** draws a token's top holders as bubbles sized by supply share and links wallets that have interacted. The V2 app (launched 2025) added features such as **"Magic Nodes"** to reveal indirect links through intermediary wallets, and **"Time Travel"** to replay how the map looked earlier ⏳ (names and availability may change).
- Other cluster views exist: GMGN and some terminals have their own bubble or cluster panels, and Arkham's visualiser graphs fund flows between addresses ⏳.
- Clusters are built from **link types**: token transfers between holders, a shared funding source, shared timing (same slot or block), shared behaviour (identical sizes, simultaneous sells), and later sweep-backs to a common wallet.
- 6.7 introduced the tool. This topic is about **reading maps rigorously**: link quality, cluster shapes, innocent vs guilty connections, and turning a picture into a number.

**What it's used for**
- Converting "200 small holders" into "**one entity with 28%**". It's the main defence against supply-splitting (→ 17.9) and bundles (→ 17.10).
- Checking whether a cluster connects to the **dev**, in which case its holdings count as dev holdings.
- Watching an open position: a cluster beginning to sell or move tokens is one of the clearest exit signals there is (→ 17.27, 17.28).
- Post-mortems: maps of rugged tokens show you what the set-up looked like beforehand (→ 17.29).

**How to use it (and spot what matters)**
1. **Open the token in Bubblemaps** (or the terminal's cluster view) on the correct chain. Paste the CA rather than searching by name; copycat tickers are common.
2. **Hide or mark the non-people first:** pool/curve accounts, burn addresses, CEX wallets and contracts. Most tools let you toggle these or label them ⏳.
3. **Identify every connected cluster** and **sum each cluster's %**. Write down the biggest cluster and the total of all clusters.
4. **Click each link to see its type.** A direct token transfer between two holders is strong. A shared SOL/ETH funder is strong if the funder is a private wallet, and weak if it's a CEX or a widely used bot or router.
5. **Use indirect-link features** (Magic Nodes-style) to reveal hub wallets that sit outside the top-holder list but funded many bubbles ⏳.
6. **Check for a link to the dev or deployer.** Any cluster touching the dev, or the dev's funder (→ 17.12), counts as dev-controlled supply.
7. **Use Time Travel or historical views** to see *when* the cluster formed. A cluster that existed from the first minute is a launch allocation. One that formed later may be a whale accumulating ⏳.
8. **Cross-check suspicious clusters on the explorer:** same slot/block buys (→ 17.10), identical amounts, the same fee payer, funding minutes before launch.
9. **Treat isolated equal-sized bubbles with suspicion.** A row of bubbles of near-identical size with **no visible links** is often a cluster whose links are hidden through CEX withdrawals. Check their creation times and funding amounts.
10. **Rules of thumb:** any single non-benign cluster over **~10%** is a red flag; all clusters combined over **~20–25%** is a pass for most traders; any cluster linked to the dev is added to "dev holdings" and judged against the ~5% dev line (16.2). Heuristics only.
11. **Re-open the map during the trade.** Bubbles shrinking inside a cluster, or new links appearing as tokens move to fresh wallets, are distribution in progress.

**Why it's good**
- It does in seconds what would take hours of explorer work, and it's especially strong at revealing **supply-splitting**.
- Visual shapes are memorable. After a few dozen maps, you recognise a factory launch at a glance.
- Public, shareable maps have exposed insider structures in high-profile launches. For example, Bubblemaps and other on-chain analysts published cluster analyses during the **LIBRA** episode in February 2025 (→ 13.11).

**Why it's bad / risks / limitations**
- **No lines doesn't mean no links.** CEX withdrawals, multi-hop funding, bridges and mixers can all remove visible connections.
- **Lines don't always mean guilt.** CEX hot wallets, airdrop distributors, market makers, trading-bot fee wallets and launchpad routers create links between unrelated users.
- Maps show only the **top holders** (roughly the top 100–250 depending on version and settings ⏳). Many small sybil wallets below that cut-off are invisible.
- Maps can lag the chain, especially on fast-moving new launches ⏳.
- A map is an interpretation. Two analysts can draw different conclusions from the same picture, so always verify the key links on an explorer.

**Expert notes**
- **Learn the cluster shapes:**
  - **Hub-and-spoke:** one funder sends SOL/ETH to many wallets that all buy. This is the classic launch allocation or bundle.
  - **Daisy chain:** A→B→C→D funding or token passing, used to add distance from the dev.
  - **Fan-out after launch:** one early wallet sends tokens to many fresh wallets. This is someone preparing a distributed sell or dressing up holder count.
  - **Twins:** pairs of wallets with identical balances and timing. Usually one person.
- **Weight links by strength.** Direct token transfer, same fee payer, or funding from a private wallet: strong. Same CEX withdrawal window with identical odd amounts: medium. Same CEX hot wallet days apart: weak.
- **Clusters selling into strength** is the moment to act. A cluster that held through a 10× and starts trimming on volume spikes is distributing, whatever the chart looks like.
- A **cluster that grows** during a pump (new links forming as one entity adds) can mean a whale accumulating, which is less sinister. Check whether the cluster bought on the open market at rising prices or received tokens from early wallets.
- After graduation, **pool-adjacent bubbles** (wallets that received LP-related tokens or fees) deserve a look on platforms where LP isn't fully burned ⏳ (→ 17.7, 17.25).
- Combine three independent signals before you call a cluster: **link (transfer or funding), timing, and size**. Two of three is suspicious; three of three is close to proof.
- Arkham or Nansen entity labels (→ 6.14) can tell you **who** a cluster is: a known fund, exchange or market maker changes the interpretation completely.

**Worked example** *(hypothetical)*
- $BLOBCAT is at $2.4M market cap. The screener shows top 10 (ex-pool) at 19%, a "healthy" figure.
- Bubblemaps shows one large hub-and-spoke cluster: 23 wallets, each 0.6–1.0%, **26%** in total, all linked through a Magic Nodes-style intermediary that funded each with 0.8 SOL two hours before launch.
- A second, smaller cluster of 4 wallets (4%) is linked through one CEX hot wallet, with withdrawals on different days. That's a weak link, so you note it but don't count it.
- Time Travel shows the big cluster existed from the first minute and hasn't sold. Yesterday, 3 of its wallets transferred tokens to 9 brand-new wallets.
- **Verdict:** one entity holds ~26%, which is over the ~10% single-cluster line, and is beginning a fan-out. Pass. If you already hold, this is an exit signal (→ 17.28).

**Related:** → 6.7 Bubblemaps · → 6.14 Wallet-tracking tools · → 10.9 On-chain analytics · → 13.11 LIBRA · → 17.9 Holder distribution · → 17.10 Bundle detection · → 17.12 Dev forensics

---

## 17.14 — Fake volume, wash trading & bot-made charts

**Level:** 🟡 Intermediate

**What it is**
- **Wash trading** is one entity trading with itself, usually across many wallets, to fake demand. **Volume bots** are paid services that automate this (→ 9.8, 10.13).
- **Maker/transaction inflation** is many tiny trades from many wallets that make the "makers" and "txns" counts look like a crowd.
- **Bot-made charts** (sometimes called "painted" charts) are price action shaped by bots: steady staircase uptrends, perfectly even candles, or a "support" level defended by scripted buys, designed to look organic and calm.
- **Buy-count spam** is a stream of tiny buys (often fractions of a cent to a few dollars) that turns the transaction feed green and triggers Telegram buy-bot alerts while larger wallets quietly sell.
- Faking volume to deceive buyers is **market manipulation** and is illegal in many jurisdictions (→ 12.8). It's described here so you can spot it, not reproduce it.

**What it's used for**
- Getting onto **trending lists** and passing volume filters on screeners and terminals, which brings in real buyers.
- Creating **false confidence**: "$3M volume on a $500k coin, it must be hot."
- Masking distribution: bot buys absorb attention while insiders sell into real buyers (→ 17.20).
- Faking a **floor** so buyers think the price is being supported.

**How to spot & avoid it**
1. **Volume vs liquidity:** 24h volume of 50–100× liquidity **with a flat price** is suspicious (9.8). Real manias can reach high multiples, but they move the price.
2. **Transactions per maker:** divide txns by makers (DexScreener shows both per timeframe ⏳). Rule of thumb: an average above ~20–30 trades per maker on a small token is bot-like.
3. **Average trade size:** divide volume by transactions. If the typical trade is a few dollars while volume is in the millions, most of the "activity" is micro-churn.
4. **Buy count vs buy volume:** many more buys than sells **by count**, but sell **volume** greater than buy volume, means tiny bot buys covering larger real sells. Check both numbers.
5. **Net flow:** compare buy volume with sell volume in SOL/ETH, not counts. Huge gross volume with net flow near zero is churn, not demand.
6. **Trade-size patterns:** filter the trades list by size. Repeated identical amounts, round numbers, or buy-sell pairs of equal size seconds apart are classic bot fingerprints.
7. **Timing patterns:** trades at regular intervals (every 3, 5 or 10 seconds), or one buy per block for long stretches, are machines.
8. **Chart texture:** look at the 1-minute and 1-second charts. Long runs of near-identical small green candles, perfectly smooth staircases, or a price pinned flat for hours with heavy volume are painted.
9. **Click 5–10 traders:** fresh wallets that trade only this token, funded from the same source, often cycling SOL back to a hub, are bot wallets. Real traders have histories across many tokens.
10. **Holder growth vs volume:** if volume explodes but the number of holders with meaningful balances doesn't grow, the activity isn't bringing in new people.
11. **The bot-off test:** look at periods when volume suddenly collapses to near zero. Organic tokens fade gradually; botted tokens go silent instantly when the service stops (or the budget runs out).
12. **Treat trending status as unverified.** Trending lists use activity metrics that can be gamed. Paid boosts and ads (→ 11.10) are disclosed, but they also aren't proof of demand ⏳.

**Why it's good**
- Most fake-volume patterns are visible with free tools in a few minutes once you know which ratios to compute.
- Spotting it keeps you out of tokens whose whole appeal is fake, which is a large share of trending micro-caps on any given day.
- It also stops you **overestimating your exit**: fake volume doesn't buy your bag when you sell.

**Why it's bad / risks / limitations**
- Modern bots **randomise** sizes, timing and wallets, so detection is about probability, not certainty.
- On Solana, **MEV and arbitrage bots** (sandwichers, arbitrageurs) add real but non-demand volume to most active tokens (→ 10.6). That isn't wash trading by the project, but it inflates the numbers all the same.
- Some legitimate teams run **market-making** to keep spreads tight, which muddies the signal (→ 10.13).
- A token can have fake volume *and* a real meme. Botting proves the team is willing to manipulate perception; it doesn't guarantee the token will go to zero.
- Thresholds vary with chain fees and the current meta ⏳. Cheap chains make faking cheap, so high transaction counts mean less there.

**Expert notes**
- **Weight evidence by cost to fake.** Transaction counts are nearly free on Solana. Makers are cheap. Net SOL inflow from **new, independent wallets holding meaningful size** is expensive to fake, so weight it most.
- **Buy-count bots plus a quiet whale sell-off** is one of the most common slow-rug set-ups (→ 17.20). The feed looks green, the price drifts down, and the buy-bot channel in Telegram celebrates every $2 buy.
- **"Painted" uptrends are often too smooth.** Organic meme charts are violent, with wicks, flushes and squeezes. A 6-hour, 45-degree staircase with tiny pullbacks on a micro-cap should make you more suspicious, not less.
- **Fake floors** usually show as a **wall of small, regular buys** at one level. When those buys stop, the price can fall through the "floor" in one candle. Check whether the defending wallets are linked to the dev (→ 17.13).
- Volume bots and some trading tools route trades through particular programs or wallets. If many trades share the same unusual route, fee wallet or intermediate hub, treat that cluster's volume as one source ⏳.
- **Holder-to-volume ratio over time** is a good composite: real tokens add meaningful holders roughly in line with volume, while botted tokens show volume going up and holders going sideways.
- If a team **admits** to running volume bots "for visibility", treat it as disclosure of manipulation, not transparency. Size down or pass.

**Worked example** *(hypothetical)*
- $ZAP, at $600k market cap, shows **$4.8M** 24h volume, 61,000 transactions, 1,900 makers and $70k liquidity, and sits #8 on a trending list.
- Ratios: volume/liquidity is about 69× while price is +4% on the day (flat for that much volume). Txns/maker is about 32. Average trade is about $79, but the median trade on the size filter is under $3.
- Buys outnumber sells about 3:1 by count, but sell volume is 12% higher than buy volume. Net flow: about −$270k of SOL left the pool in 24h.
- Clicking traders: 7 of 10 sampled wallets are under 2 days old, trade only $ZAP, and send their SOL back to one of two hub wallets every few hours.
- **Verdict:** botted volume masking net selling. Liquidity is real but shrinking, and the "demand" is fake. Pass.

**Related:** → 6.10 Volume authenticity · → 9.8 Fake volume & holders · → 10.13 Market making & volume bots · → 11.10 DexScreener boosts · → 12.8 Market manipulation law · → 17.20 Slow rugs · → 17.24 Pre-rug chart patterns

---
## 17.15 — Social due diligence: account age, follower quality, renamed accounts

**Level:** 🟡 Intermediate

**What it is**
- Social due diligence is checking whether the **people and accounts** around a token are what they claim to be: the project's X account, the dev's personal account, the promoters, and the crowd replying under posts.
- It covers three areas. **Account age and history:** when the account was made, and what it posted before this token. **Follower quality:** real people or bought, botted or farmed followers. **Identity continuity:** renamed, recycled or impersonating accounts.
- Meme coins are attention assets, so faked attention is a direct form of fraud. Bought followers and bot replies manufacture the social proof that turns browsers into buyers (→ 9.9).
- 6.12 gave the overview. This topic gives **concrete checks and rules of thumb** you can run in about 5–10 minutes.

**What it's used for**
- Catching **renamed accounts**: an old account with 80k followers that was a giveaway page, a sports fan page or a previous rug last month, now rebranded as "the official $TOKEN".
- Separating **organic attention** (people who chose to talk about it) from **purchased attention** (bought followers, engagement farms, paid shills).
- Linking a "new" project to **past rugs** through recycled accounts, art styles, admins or writing patterns (→ 17.12).
- Spotting **impersonation**: fake "official" accounts for real celebrities, brands, viral animals or news events (→ 9.10).

**How to spot & avoid it**
1. **Confirm which account is official.** Start from the CA. Does the X account link to the exact CA, and does the token's on-chain metadata or DexScreener profile link back to that same account? One-way links prove nothing.
2. **Check the join date.** An account days old claiming "the community since 2021" is lying. An account with a recent join date but **many** followers was almost certainly boosted.
3. **Read X's account-information panel** where available. In late 2025 X began showing an "About this account" section with details such as join date, an approximate country/region and the **number of username changes** ⏳ (features and availability change).
4. **Check handle history** with third-party lookup tools or archives where they still work ⏳. Rule of thumb: **one** rename before the token is worth investigating; **several** renames is a pass unless there's a clear, honest explanation.
5. **Scroll back to the first posts.** If the timeline was deleted down to the token launch, or the oldest surviving posts are about a different coin, product or giveaway, the account is recycled.
6. **Check follower-to-engagement ratio.** Rough rule of thumb: if typical posts get likes from **well under ~0.1%** of followers (for example, under 50 likes on 60k followers), the follower count is probably inflated. Engagement norms vary by niche ⏳.
7. **Sample 20 followers.** Default avatars, random-number handles, created in the same month, following thousands and followed by almost no one: that's a bought follower base. Real followers have varied ages and real timelines.
8. **Check "followed by" / known followers.** If no one you recognise follows the account, it's unknown at best. Smart-follower scoring tools (TweetScout-style ⏳) can speed this up.
9. **Read the replies, not the likes.** Generic copy-paste replies ("LFG 🚀", "next 100x gem", "dev based") from low-quality accounts within seconds of posting are bots or engagement farms. Critical replies hidden or ignored is another tell.
10. **Search the ticker and CA on X, sorted by latest.** Organic tokens produce varied posts: memes, jokes, complaints, art. Purchased campaigns produce **identical wording** across many accounts within a short window.
11. **Check the dev's or team's personal accounts** if they claim to be public. Look for real history outside crypto, prior projects and how those ended. Old posts promoting previous rugs are a strong negative.
12. **Check verification badges correctly.** On X, a blue check can be bought with a subscription. Gold (organisations) and grey (government) badges mean something different ⏳. A blue check is **not** proof of identity.
13. **For real-world memes** (a viral animal, a person, a news event), check whether the original creator or subject has **endorsed or disowned** the token. Fake affiliation claims are common (→ 13.15).

**Why it's good**
- Social fakery is cheap to buy but also fairly cheap to detect, and a fake social layer usually means the rest of the project is fake too.
- Renamed-account and impersonation checks are quick and catch some of the most direct deceptions.
- Organic meme production is one of the hardest things to fake at scale, so checking for it is a genuine positive signal as well as a filter.

**Why it's bad / risks / limitations**
- **AI-generated accounts and replies** are increasingly convincing, so the "obviously a bot" tell is fading ⏳.
- Third-party X tools come and go with API access changes. Handle-history and scoring tools may stop working without notice ⏳.
- Many legitimate meme coins start with **brand-new accounts**, because that's how memes are launched. A new account alone is normal; a new account **pretending to be old or big** is the red flag.
- Real KOLs with real audiences still take undisclosed paid deals, so a strong account doesn't mean honest promotion (→ 17.22).
- Social checks say nothing about **on-chain** supply. A token can have genuinely organic hype and still be 30% bundled (→ 17.10). Always combine both.

**Expert notes**
- **Inflated followers with real engagement** is ambiguous (an old account that grew legitimately). **Inflated followers with dead engagement** is fakery. The *combination* matters more than either number.
- **Look at who quote-posts,** not just who replies. Organic attention produces quote-posts with original takes; paid attention produces replies and reposts.
- **Recycled-account fingerprints** carry over between rugs: the same banner layout, the same bio formula, the same posting times, the same handful of "community" accounts replying first. Save screenshots in your post-mortem notes (→ 17.29).
- **Engagement pods and raid groups** (→ 11.6) produce bursts of engagement from the same 30–200 accounts on every post. Check whether the same names appear in the first replies on multiple posts.
- **A dev who deletes critical replies or blocks people asking about holder concentration** is managing perception, not building a community.
- **Time-zone and language mismatches** (an account claiming to be a US meme community that only posts in one non-US time window, with machine-translated phrasing) are weak signals on their own but useful when combined with others.
- Undisclosed paid promotion can breach advertising rules, and in the UK the FCA's financial promotion rules apply to cryptoasset promotions (→ 12.7, 12.11) ⏳. You can't rely on enforcement, but disclosure (or its absence) is a useful honesty test.

**Worked example** *(hypothetical)*
- $HAMSTR's X account has 48k followers and a blue check, and its bio says "OG community since 2022".
- The account panel shows it joined in 2019 with **4 username changes**. The oldest surviving post is from 9 days ago. Search archives turn up the previous handle: a giveaway account that promoted a token that went to zero last spring.
- Engagement: the last 10 posts average 31 likes (≈0.06% of followers). A sample of 20 followers shows 14 with default avatars and number-suffixed handles, mostly created in the same two months.
- Replies: the first 15 replies on each post come from the same ~25 accounts posting "🚀 LFG 100x". A latest-sorted search for the ticker shows 40 near-identical posts in one hour.
- **Verdict:** recycled account, bought followers, farmed engagement, and a link to a previous failed token. Pass, and add the account to your watchlist for future launches.

**Related:** → 6.12 Social analysis · → 9.9 Fake socials & shills · → 9.10 Impersonation scams · → 11.3 X · → 11.6 Raids & engagement farming · → 12.11 Promoter legal risk · → 17.16 Website/Telegram/Discord · → 17.22 KOL dumps

---

## 17.16 — Website, Telegram & Discord red flags

**Level:** 🟡 Intermediate

**What it is**
- The token's **off-chain infrastructure** (website, Telegram group, Discord server, link hubs) can reveal how much effort and honesty sits behind a project, and is also a common **attack surface** for scams that steal funds directly (→ 9.11).
- **Website red flags** include very new domains, cloned templates, copied text, fake partners, mismatched CAs and wallet-connect prompts on a site that has no reason to need them.
- **Telegram and Discord red flags** include padded member counts, fake verification bots, admin impersonation, censorship of questions, and "presale" or "claim" instructions that send you off-chain.
- Two separate risks: the **rug risk** (the project is set up to extract money from buyers) and the **drain risk** (the group or site is set up to steal your keys, session or funds). One malicious link can cost you more than the token ever could.

**What it's used for**
- Checking claims of age, team, partners and roadmap against **verifiable timestamps**.
- Avoiding **wallet drainers, session hijacks and malware** that spread through fake verification and "airdrop" flows.
- Judging community quality: real discussion vs scripted hype and banned critics.
- Linking launches: the same template, bot set-up or admin accounts reused across past rugs (→ 17.12, 17.29).

**How to spot & avoid it**
1. **Reach every link from the CA outwards,** never from a DM or reply. Use the links on the token's verified DexScreener/launchpad profile and the official X account, and check they all agree (→ 17.4).
2. **Check domain age** with a WHOIS/RDAP lookup. Rule of thumb: a domain registered days before launch is normal for a meme. A domain registered days before launch on a project claiming a **multi-year history or roadmap** is a lie.
3. **Check certificate-transparency logs** (e.g. crt.sh) and the **Wayback Machine**. The first certificate and first archived snapshot show when the site really appeared, and what it looked like before (sometimes a previous token).
4. **Search a distinctive sentence** from the site in quotes. Identical copy across several token sites usually means a template farm, and the other sites are often dead tokens.
5. **Verify the CA on the website** character by character against the one you're about to trade. Some scam sites show a different CA, or swap it after launch.
6. **Treat "Connect Wallet" on a meme site as a warning.** A pure meme coin rarely needs you to connect to its website. "Claim", "airdrop", "stake to unlock" or "migrate your tokens" pages are classic drainer bait (→ 2.10).
7. **Reverse-image search team photos** and check claimed partners on the partners' own channels. Fake "backed by" logos are common.
8. **Telegram join flow:** if joining requires a bot to "verify you're human" by opening a web app, entering a phone number or code, connecting a wallet, or **pasting anything into your computer**, leave immediately (→ 9.11).
9. **Telegram activity check:** compare total members with online members and with the number of distinct people actually chatting. Rule of thumb: a "20k member" group with a handful of distinct chatters and an online figure in the low dozens has padded or dead membership. Normal ratios vary ⏳.
10. **Ask a fair, specific question** in the group, such as "why is wallet X holding 12%?". Getting banned, deleted or mocked for a polite on-chain question is a strong red flag.
11. **Watch for off-chain payment instructions:** "send SOL to this address for presale/whitelist", "DM an admin to buy the dip at a discount". These are scams; legitimate meme buys happen on-chain through a DEX.
12. **Check admins:** how many, how old their accounts are, and whether they match the admins listed on the official X. Note their exact usernames, because impostors use near-identical spellings.
13. **Discord:** check the server's creation date. Discord IDs are "snowflakes" that encode a creation timestamp, which you can decode with developer mode and an online snowflake decoder. Be wary of verification bots that ask for wallet signatures or links outside Discord.
14. **Check analytics where available.** Telegram analytics sites (TGStat/Combot-style ⏳) can show member-growth curves. Sudden vertical jumps of thousands of members in an hour usually mean bought members.

**Why it's good**
- Timestamps from WHOIS, certificate logs and archives can't be faked retroactively, so they're strong evidence against false age claims.
- Most drainer and malware flows are defeated by a few strict personal rules: never verify with a wallet, never paste commands, never trust DMs.
- Community behaviour under pressure (how admins treat hard questions) reveals intent better than any roadmap.

**Why it's bad / risks / limitations**
- **A good website proves almost nothing.** Professional sites cost little and templates are everywhere. Some of the most polished projects have been the biggest rugs.
- **A bad website proves little too.** Many genuine memes have a one-page site, or none at all.
- Telegram groups are easy to **lock and spin up again**. A clean new group after a rug can hide the history of the old one.
- Entering groups exposes you to scammers watching for newcomers. Every interaction carries some security risk (→ 2.11).
- Member-count and analytics tools differ in accuracy and can disappear or change ⏳.

**Expert notes**
- **Template and infrastructure reuse links rugs.** The same site template, the same hosting set-up, the same Telegram bot configuration or the same admin accounts across launches can link projects when on-chain links are broken. Record these in your post-mortems (→ 17.29).
- **"Chat locked, only admins can post"** is sometimes used legitimately during raids or spam waves, but a permanently locked group with constant hype announcements and no way to ask questions is a broadcast channel for exit liquidity.
- **Buy-bot alerts in Telegram show only buys,** not the sells or transfers happening at the same time. A group full of 🟢 alerts while the chart drifts down is a slow-rug set-up (→ 17.14, 17.20).
- **Telegram user IDs** roughly increase over time, so a very high numeric ID suggests a newer account. It's a rough heuristic only, but useful for spotting a team of admins all created the same week ⏳.
- **Sudden "migration" announcements** ("we're moving to a new contract, swap your tokens on this site") are one of the most dangerous messages a group can post. Verify on-chain and through multiple official channels, and assume it's a drainer until proven otherwise (→ 17.25).
- **The worst sign is a group that is compromised but looks official.** A hacked admin account posting a "surprise airdrop" link can drain hundreds of wallets in minutes. The rule "never connect your main wallet to a link from a group" protects you even from genuine projects that get hacked.
- If you clicked something suspicious, follow the emergency steps in 16.8 and 2.16 immediately: move funds from a clean device, revoke approvals (Revoke.cash for EVM), and treat the device as compromised if you ran any command.

**Worked example** *(hypothetical)*
- $SHIBO's website claims "building since 2023" with a roadmap of partnerships and a "Stake to earn 400% APY" button.
- WHOIS shows the domain was registered 6 days ago. crt.sh shows the first certificate issued 5 days ago. The Wayback Machine has a capture from 3 months earlier showing the same domain for a different token, now dead.
- A sentence from the "About" section appears word for word on four other token sites. Three of those tokens are at near-zero market cap.
- The Telegram shows 18,400 members, 37 online and 6 distinct chatters in the last hour. Joining required a "Safeguard"-style bot asking you to log in through a web page. A polite question about the top holder got the asker banned within a minute.
- **Verdict:** false age claims, recycled domain, template farm, a likely session-hijack verification flow and censorship. Don't connect anything. Leave the group, pass on the token, and record the domain and bot name in your notes.

**Related:** → 2.10 Wallet drainers · → 2.11 Phishing · → 9.11 Telegram & Discord scams · → 11.4 Telegram · → 11.5 Discord · → 11.9 Branding & website · → 16.8 "I've been scammed" checklist · → 17.15 Social due diligence

---

## Part summary — key takeaways

- **"Passes RugCheck" is where forensics starts, not where it ends.** Part 2 rugs come from people and supply structure, not contract switches.
- **Convert addresses into entities.** The number that matters is the *effective* top 10 after merging linked wallets, and it's usually worse than the screener's figure.
- **Read the shape of the holder list.** Staircases of near-identical balances, exact-duplicate percentages and fresh-wallet blocks are supply-splitting fingerprints.
- **Always compare concentration with liquidity.** If any one entity could drain most of the pool's SOL/ETH side, one decision ends your trade.
- **Bundle % from a terminal is a starting point.** Walk the creation slot, fee payers, funding and later transfers yourself; tokens moved to fresh wallets are still bundled supply.
- **Separate independent snipers from insiders.** Bots with long histories that sell fast are normal; fresh "snipers" that hold quietly are usually insiders.
- **Measure overhang in money terms** (early supply × price vs pool depth), not as a vague worry.
- **The deployer is disposable; the funder is the identity.** Trace 2–4 hops back and follow where past proceeds went.
- **A clean dev plus a dirty cluster is the modern rug set-up.** Dev forensics and cluster analysis must always go together.
- **No lines doesn't mean no links, and lines don't always mean guilt.** Weight links by strength and look for link + timing + size together.
- **Weight volume evidence by cost to fake.** Net inflow from new, independent, meaningful wallets beats transaction counts, makers and trending ranks.
- **A green buy feed with a falling price** is often tiny bot buys covering real sells, the start of a slow rug.
- **Social fakery is cheap to buy and fairly cheap to detect.** Check join dates, username changes, engagement ratios, follower samples and copy-paste replies.
- **Timestamps don't lie.** WHOIS, certificate logs and archive snapshots expose false age claims and recycled domains.
- **Off-chain links are a drain risk as well as a rug risk.** Never verify with a wallet, never paste commands, never trust DMs.
- **Every threshold here is a rule of thumb.** Use them to decide where to dig and how to size, and remember that no check makes a meme coin safe (→ 17.30).

## Quick-reference card

| # | Check | Where (⏳ tools change) | Comfortable-ish | Caution | Pass / red flag (rules of thumb) |
|---|---|---|---|---|---|
| 17.9 | Top-10 ex-pool/burn/CEX | Explorer holders + GMGN/Axiom | < ~20% | 20–30% | > ~30% (> ~50% = one group decides) |
| 17.9 | Largest unexplained wallet | Holders tab | < ~3% | ~5% (click it) | > ~10% |
| 17.9 | Fresh/no-history wallets in top 20–50 | Terminal fresh %, manual sample | Few | ~20–30% | > ~⅓ with similar sizes |
| 17.10 | Bundle supply still held (incl. moved tokens) | Terminal + Solscan creation slot | < ~5% | 5–15% | > ~15% (> ~30% at launch = insider launch) |
| 17.11 | Snipers + insiders still holding | First-buyers panel, labels | Mostly sold, price holding | 10–15% | > ~15% (> ~25% most pass) |
| 17.11 | Overhang vs pool SOL/ETH side | Manual calc | Overhang < pool | ≈ pool | Overhang several × pool |
| 17.12 | Dev / funder history | Dev panel, funding hops 1–4 | Linked to graduated, held tokens | No history (neutral) | Any confirmed rug link; > ~5 launches, 0 graduations; serial fast dumps |
| 17.12 | Dev holding (incl. linked clusters) | Holders + clusters | < ~2% | 2–5% | > ~5% |
| 17.13 | Largest non-benign cluster | Bubblemaps / cluster view | < ~5% | 5–10% | > ~10%; all clusters > ~20–25% |
| 17.14 | Volume / liquidity (flat price) | DexScreener | Price moves with volume | 20–50× | 50–100×+ with flat price |
| 17.14 | Txns per maker | DexScreener | < ~10 | 10–20 | > ~20–30 |
| 17.14 | Net flow vs buy count | Trades list, size filter | Net inflow, growing holders | Mixed | Green feed, net outflow |
| 17.15 | X account integrity | Account panel, archives, follower sample | Honest age, varied followers | 1 rename; low engagement | Several renames, bought followers, copy-paste replies |
| 17.16 | Website / Telegram / Discord | WHOIS, crt.sh, Wayback, group behaviour | Claims match timestamps; questions answered | Thin site, quiet group | False age, wallet-connect "claim", verify-bot login, bans for questions |

**Order of work (≈10–20 minutes):** 60-second check (16.2) → holders & shape (17.9) → bundle walk (17.10) → first buyers & overhang (17.11) → dev & funder hops (17.12) → cluster map (17.13) → volume ratios (17.14) → socials (17.15) → site & groups (17.16) → size or pass (→ 17.26, 17.30).
