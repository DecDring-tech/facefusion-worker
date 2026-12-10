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
- **Verdict:** the effective top entity probably controls ~24% on its own, more than the ~22% pool share. One sell from that group could take out most of the pool's SOL. Pass, or at most a tiny "lottery" size with a hard exit plan.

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
