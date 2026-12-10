# 18 — Finding Early Winners · Part 2: 🟡 Intermediate Signals

> Part 1 covered the odds, the maths and fast rejection rules. Part 2 is about **reading the signals a young coin gives off**:
> the bonding curve, graduation, holders, volume, social attention, community, dev behaviour and catalysts. The theme of every
> topic is the same question: *is this demand genuine, or is it manufactured?* After this part you should be able to look at a
> coin that has passed your first-five-minutes filter (→ 18.8) and judge whether the activity behind it is real.
> **Honest framing:** even coins with "healthy" signals usually fail. These signals improve your odds on small, asymmetric bets.
> They do not find guaranteed winners. All numeric ranges below are **heuristics**, not rules, and many are platform-dependent ⏳.
> **Not financial advice.**

**Contents**
18.9 Reading the bonding-curve stage · 18.10 Graduation & migration dynamics · 18.11 Holder growth & distribution ·
18.12 Volume quality & buy/sell ratios · 18.13 Social velocity: organic vs paid · 18.14 Genuine vs bot community ·
18.15 Dev & team behaviour signals · 18.16 Catalyst hunting · Part summary · Quick-reference card

---

## 18.9 — Reading the bonding-curve stage: what healthy early buying looks like

**Level:** 🟡 Intermediate

**What it is**
- The bonding-curve stage is the pre-DEX phase on launchpads such as pump.fun, LetsBonk and Four.meme ⏳. A formula sets the price, and every buy and sell shows up in one public feed (→ 4.5).
- "Reading" the curve means interpreting the trade tape, holder list and curve progress to judge whether buying comes from many independent people or from the dev, a bundle, snipers or bots.
- The curve is constant-product with virtual reserves (→ 10.3), so early buys move the price a lot. A few wallets can paint a convincing chart for very little money.
- Healthy early buying is a pattern, not one number: unique buyers keep rising, buy sizes vary, sells get absorbed, no wallet dominates, and price climbs in steps rather than one vertical candle.
- This is where most tokens die. pump.fun graduation rates have been reported at around or under 1–2% for long stretches ⏳ (→ 4.6), so your default assumption for any curve token is "this goes to zero".
- Curve market caps are tiny, from a few thousand dollars at launch up to the graduation threshold ⏳. That is why both the upside and the manipulation are concentrated here.

**What it's used for**
- Cutting thousands of daily launches down to a handful worth a small, speculative position before graduation.
- Spotting real attention early. The curve stage is often the cheapest point at which organic demand is visible on-chain.
- Rejecting tokens whose "momentum" is entirely made by bundles, snipers or volume bots before you become their exit liquidity (→ 9.6, 9.7).
- Setting expectations for graduation: who will be holding, and how much sell pressure is waiting (→ 18.10).
- Producing consistent, repeatable observations you can later feed into a scoring system (→ 18.25) instead of trading on gut feel.

**How to use it**
1. Open the token on a terminal that labels wallet types (GMGN, Axiom, Photon, BullX ⏳) and on the launchpad page. Note its age, curve progress % and holder count.
2. Check the dev wallet first: how much it bought at launch, whether it has sold, and how its previous launches went (→ 6.8, 18.15).
3. Check the bundle, sniper and insider readouts. Heuristic ⏳: combined bundle + sniper holdings above roughly 15–20% of supply at this stage is a serious red flag, and under about 5–10% is cleaner. Terminal labels are imperfect, so treat these as minimums.
4. Check the top-10 holders, excluding the bonding-curve account (it holds the unsold tokens and shows as the "largest holder"). Heuristic: a top-10 under about 25–30% is healthier, and above about 40% means a few wallets control the chart.
5. Scroll the trade tape. Look for many different wallets buying different amounts (0.1, 0.37, 1.2, 0.05 SOL). Repeated round numbers in quick succession are a warning.
6. Watch how sells are handled. In a healthy curve, a 1–2 SOL sell is bought back by several unrelated wallets within minutes. In a weak one, price bleeds and nobody steps in.
7. Write down the holder count every few minutes. Heuristic: progress rising together with tens of new holders every few minutes is a good sign. Progress jumping while holders stay flat means a few big wallets are pushing it.
8. Read the launchpad comments and linked socials. Real people joke, post memes and ask questions. Bot spam, or silence, is a bad sign (→ 18.13, 18.14).
9. Decide your size before you buy. A curve position is a lottery ticket and should be an amount you are fully prepared to lose (→ 8.2, 18.27).
10. Write down your exit triggers before entry (dev sells, a bundle dumps, holders stall) so you are not deciding under pressure.

**Why it's good**
- Everything is visible. On a standard launchpad curve, every trade and wallet is on-chain and shown in real time.
- Standard curve contracts remove some classic scam routes, such as a hidden mint or a dev-controlled LP that can be pulled during the curve ⏳. The risk moves to supply concentration and dumping.
- Low entry market caps mean the rare winner gives very asymmetric returns on a small stake.
- Your pattern recognition improves quickly because you can watch hundreds of curves in a week. The feedback loop is short.

**Why it's bad / risks / limitations**
- Most curves fail however healthy their first ten minutes look. "Healthy" improves the odds; it does not create them.
- Bundlers now spread supply across dozens of fresh wallets with random sizes and timing, so terminal labels miss a lot of insider supply (→ 10.7).
- Because the early curve is steep, a single dev or sniper sell can wipe out a large share of your position (often 30–60% in an illustrative case) within seconds.
- You compete with bots and full-time traders who see the same feeds faster than you do.
- Screen time is huge and pushes people to overtrade. Many intermediate traders lose more to fees, slippage and priority tips than to rugs (→ 5.8 Slippage, 5.9 Priority fees, 8.15).

**Expert notes**
- Look at how buy sizes are spread, not just how many buys there are. Organic retail produces a messy mix of sizes. Bot farms and bundles often cluster at near-identical amounts.
- A "staircase" (push, pause, small pullback absorbed, push again) usually comes from many participants. A single vertical candle to 80% progress in under a couple of minutes usually means a coordinated push (heuristic).
- Where the money came from matters more than the label. If 15 "different" buyers were funded from the same wallet or exchange withdrawal minutes before launch, treat them as one holder (→ 6.7 Bubblemaps).
- A dev who holds a modest bag and does nothing for the first 20–30 minutes is neutral. A dev who sells into the first surge has told you almost everything.
- Launchpad comments are a weak but useful signal. Real humans argue and joke; bots repeat "LFG" and emojis.
- Features that highlight coins near graduation, such as King of the Hill or "final stretch" lists ⏳, concentrate attention there. That also makes those coins targets for coordinated pumps (→ 15 Glossary).
- Pros track **holder retention**: what share of wallets that bought in the first 10 minutes still hold at 30 minutes. High early churn means flippers, not believers.
- Platform parameters change ⏳ (fees, creator rewards, graduation threshold, curve shape). Re-check them whenever a launchpad announces an update, because they change what "healthy" looks like.

**Worked example (hypothetical)**
- **Token A** launched 25 minutes ago. Curve 48%, 210 holders. The dev holds 2.1% and hasn't sold, the bundle readout is 4%, and the top-10 (excluding the curve) is 19%.
- About 70% of A's last 100 trades are buys from 80+ different wallets, sized from 0.03 to 2.5 SOL. A 3 SOL sell was absorbed within 4 minutes.
- **Token B** launched 6 minutes ago. Curve 81%, 64 holders, bundle readout 31%, top-10 (excluding the curve) 52%. The tape shows twelve buys of about 0.5 SOL each within 10 seconds.
- B *looks* stronger on progress, but the data says a few wallets own its chart and will probably sell at or near graduation. A is better structured.
- Even so, a sensible plan for A is small: about 0.5% of a speculative bankroll, a first take-profit at 2–3x, and an exit if the dev sells or holders stall for 20+ minutes. Most "A-type" coins still fail.

**Related:** → 4.5 pump.fun & bonding curves · → 8.9 Trading the bonding curve · → 10.3 Bonding curve math · → 9.6 Bundled launches · → 18.8 First-five-minutes filter · → 18.10 Graduation dynamics

---

## 18.10 — Graduation & migration dynamics as a signal

**Level:** 🟡 Intermediate

**What it is**
- Graduation (also "bonding" or "migration") is when a launchpad curve completes and the platform seeds a DEX pool with the money raised plus a reserved slice of tokens (→ 4.6).
- Destinations ⏳: pump.fun → PumpSwap (since March 2025), LetsBonk → Raydium, Four.meme → PancakeSwap, Believe → Meteora. Base launchpads such as Zora and Clanker trade in Uniswap pools from the start, so "graduation" means something different there.
- As a signal, you read three things: how the token reached graduation, the holder structure it migrated with, and how the new pool behaves over the first minutes and hours.
- Graduation is not bullish in itself. It is a **liquidity event**, and many graduates fall 50–90% within an hour (→ 4.6).
- Time-to-graduate, holders at graduation and post-migration absorption are three of the most-watched intermediate signals.

**What it's used for**
- Telling apart coins that graduated on broad organic demand from coins pushed over the line by bundles.
- Timing entries: near graduation, on the post-migration dip, or later on a reclaim.
- Deciding whether to hold a curve position through migration or take profit into it.
- Getting DEX-level visibility. Graduates appear on DexScreener, Birdeye, GeckoTerminal and wider screeners, which brings a new wave of buyers and sellers.

**How to use it**
1. **Time-to-graduate.** Heuristic ⏳: under about 5 minutes from launch is very often bundled or coordinated. Twenty minutes to several hours with steadily growing holders fits organic discovery better. A grind lasting days can mean a small dedicated community, or a dev slowly propping it up.
2. **Holders at graduation.** Heuristic ⏳: a few hundred or more unique holders, with the top-10 (excluding the pool) under about 25–30%, is a better base than under about 100 holders with one dominant cluster.
3. **Dev and bundle positions at migration.** Did they sell into the final stretch, or do they still hold a large slice that will hang over the price?
4. **The first 5–15 minutes after migration.** Does price find buyers after the first dump, or trend straight down with sells outnumbering buys?
5. **Reclaim behaviour.** Price recovering to or above the graduation level as new holders arrive is one of the stronger early-life signals (heuristic).
6. **The pool.** Confirm it on DexScreener: correct pair, expected liquidity, LP burned or protocol-controlled (→ 4.10).
7. **Profile updates.** Watch for DexScreener profile and social updates and the "DEX paid" badge, and note who paid and when (→ 11.10, 18.15).
8. **Your play.** Decide in advance whether you will (a) take curve profits into graduation, (b) hold a reduced bag through it, or (c) wait for a post-migration base before entering.

**Why it's good**
- Migration happens the same way for every successful launchpad token, so you can compare many tokens on one yardstick.
- On major launchpads the platform seeds the pool, so the dev cannot pull the LP ⏳.
- Post-migration price action quickly separates tokens with real buyers from tokens whose only demand was curve speculators.
- Terminal "migrated" lists give a manageable funnel of graduates rather than the full firehose of launches ⏳.

**Why it's bad / risks / limitations**
- The "graduation pump" is often the top. Snipers, bundlers and curve flippers exit into the visibility spike.
- Fast graduation can be organic in a frenzy, such as a big news event, so speed alone can mislabel a coin.
- Instant migration to PumpSwap changed older patterns ⏳. Heuristics from the 2024 Raydium-migration era may not carry over.
- Graduation rates and behaviour swing with platform incentives (creator-fee changes, campaigns) ⏳ and with overall market mood.
- Volume bots often switch on right after migration to push a token onto trending lists (→ 18.12).

**Expert notes**
- Think of **supply overhang at migration**. Curve buyers sitting on 5–20x are a wall of potential sells. In healthy graduates that wall is spread across many small holders, not a few.
- The depth of the first post-migration dip tells you something. A 30–50% flush bought back within an hour by new wallets is more constructive than a 20% dip followed by a slow bleed on falling volume (heuristic).
- Note the price at which the bundle and sniper wallets fully exit. Once they are out, the remaining structure can be cleaner, and some traders deliberately wait for that.
- Graduating in a cold market means far less than graduating during a hot meta. Compare against how many other tokens graduated that day.
- The same meme may graduate several times on different tokens and launchpads. The one with the best structure and the earliest credible community usually wins "OG" status (→ 18.16).
- Watch price continuity from curve to DEX. Large gaps or odd first trades in the new pool often mean bots racing for position.
- Launches on Base, Zora and Clanker behave differently: there is a pool from minute one and different creator-fee economics ⏳. Don't import pump.fun heuristics blindly.

**Worked example (hypothetical)**
- **Token C** graduates 2 hours after launch with about 520 holders. The dev holds 1.5% and the top-10 is 21%.
- Within 3 minutes of migration C drops 38% as curve buyers take profit. Over the next 40 minutes about 180 new holders arrive, buys outnumber sells about 1.4 to 1, and price reclaims the graduation level.
- **Token D** graduates 3 minutes after launch with 90 holders and a top-10 of 58%. After migration it dumps 70%, the holder count falls, and the "DEX paid" badge appears only after the dump, as if someone is trying to attract a second wave.
- C is the better candidate. D is a likely exit-liquidity trap.
- Even for C, the most likely outcome is still a fade. Size accordingly and take your initial stake out early (→ 8.6).

**Related:** → 4.6 Graduation/migration · → 4.10 LP burning & locking · → 8.9 Trading the bonding curve · → 18.9 Curve stage · → 18.12 Volume quality · → 18.22 Market-cap milestones

---

## 18.11 — Holder growth & distribution as momentum signals

**Level:** 🟡 Intermediate

**What it is**
- **Holder growth** is how fast new unique wallets acquire the token. **Distribution** is how the supply is spread across wallets.
- Together they show whether a price move is backed by broadening ownership or by a few wallets passing tokens around.
- Raw holder counts on explorers include dust wallets, bots, pool and curve accounts, exchange and bridge wallets, and spam-airdrop recipients, so they need cleaning.
- Useful derived metrics: new holders per hour, holder retention, top-10 and top-50 share over time, median holding size, and the share of fresh wallets.
- Distribution works as a momentum signal because wider ownership means more people promoting the coin (and more potential sellers), while concentration means a fragile price.

**What it's used for**
- Checking that price and volume momentum comes from more people, not from the same money changing hands.
- Reading insider behaviour. Top holders shrinking while price rises can be good (supply spreading to new buyers) or bad (insiders exiting into you). Context decides which.
- Ranking candidates side by side. Holder growth per unit of market-cap growth is a useful comparison.
- Catching fake holders, such as airdropped dust or bot wallets used to make a coin look popular (→ 9.8).

**How to use it**
1. Record the holder count at fixed intervals: every 15–30 minutes early on, then daily. Terminals, Birdeye, Solscan and GMGN show holder history ⏳.
2. Clean the count. Exclude pool and curve accounts, the burn address and exchange or bridge wallets. Where the tool allows, filter out dust balances (for example, holders worth under $1–5).
3. Compare holder growth with price. Heuristic: price up 3x with holders up 3x or more is healthier than price up 3x with holders up 20%.
4. Watch the top-10 share. A gradual fall as new holders arrive is typical of a healthy early life. A rising top-10 share during a pump means a few wallets are accumulating, which could be smart money or a cabal.
5. Run Bubblemaps (→ 6.7) to find clusters, and treat connected wallets as one holder when you measure concentration.
6. Check the fresh-wallet share. Heuristic ⏳: if a large share of top holders (say 30–40% or more) are brand-new wallets funded just before buying, they are probably one entity.
7. Check retention. Do the wallets that bought the first pump still hold after the first dip?
8. Look at holding sizes. A healthy coin develops a long tail of many small and medium holders, not a barbell of whales and dust.
9. Watch for falling holder counts. Holders dropping while price moves sideways means people are leaving and nobody is replacing them.

**Why it's good**
- Holders are harder to fake at scale than volume. Every fake holder costs a wallet, fees and tokens, and leaves an on-chain trail.
- Holder growth often speeds up before the biggest price moves as attention spreads, so it can lead price.
- It works across chains and platforms with small adjustments.
- It is easy to track by hand in a spreadsheet and makes good journal input (→ 18.30).

**Why it's bad / risks / limitations**
- Airdropping dust to thousands of wallets inflates holder counts cheaply, especially on Solana.
- Holder counts lag in fast moves, and tools disagree on what they count ⏳.
- Lots of holders doesn't mean they won't sell. A coin with 20,000 holders can still dump if they are all flippers.
- Concentration figures can mislead when large holders are exchange wallets, market makers, or a locked or vesting team allocation.
- Sophisticated insiders split supply across hundreds of wallets so the distribution *looks* flat.

**Expert notes**
- **Market cap per holder** is a useful ratio. A high figure early (for example $1M market cap with 150 holders) means very few people support the price, which makes it fragile (heuristic).
- Compare holders with **makers** on DexScreener. Many makers but slow holder growth means traders rotate in and out instead of staying.
- Smart-money wallets among the holders are a separate signal (→ 18.17). Many "smart" labels are gamed (→ 18.18).
- Healthy coins often keep adding holders while price consolidates. New participants accumulating during a pause is one of the better setups.
- Watch the rate of change. Holder growth slowing while price speeds up often comes just before a local top.
- A falling top-10 share can mean insiders selling (visible as sells or transfers out of those wallets) or dilution by new buyers. Check which one it is.
- On EVM chains, check whether large "holders" are contracts (lockers, vesting, multisigs) before counting them as concentration. On Solana, check whether they are program-owned accounts ⏳.

**Worked example (hypothetical)**
- **Token E** at $400k market cap: holders rose from 1,100 to 2,600 in 24 hours, the clustered top-10 fell from 24% to 17%, few of the top-50 are fresh wallets, and the median holding is about $60.
- **Token F** at the same $400k: holders rose from 900 to 4,800 in 24 hours, but 3,500 of the new holders have under $0.50 each and all appeared within one 10-minute window. That is a dust airdrop.
- After cleaning, F's real holder count barely changed, and its top-10 is 46%.
- E shows genuine broadening; F's "growth" is cosmetic.
- E still needs other confirmation (volume quality, social signals) and remains a small, high-risk bet.

**Related:** → 6.6 Holder distribution analysis · → 6.7 Bubblemaps & clusters · → 9.8 Fake volume & fake holders · → 18.12 Volume quality · → 18.17 Smart-money tracking

---
