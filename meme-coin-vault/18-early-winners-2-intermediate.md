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

## 18.12 — Volume quality & buy/sell ratios early on

**Level:** 🟡 Intermediate

**What it is**
- **Volume quality** is the share of reported volume that comes from real, independent people making genuine bets. The rest is wash trades, volume bots, MEV sandwich trades and arbitrage churn.
- The **buy/sell ratio** compares the count or value of buys with sells over a window. DexScreener and Birdeye show transaction counts, buy/sell volume and maker counts per timeframe ⏳.
- **Net flow** is buy value minus sell value. It is the cleanest single answer to "is money actually coming in?"
- On young coins, volume is the easiest metric to fake and the most aggressively faked, because it drives trending lists (→ 6.10, 10.13).
- What you are really estimating is **organic net demand**: new money from new, independent wallets.

**What it's used for**
- Confirming price moves, and rejecting coins whose activity is manufactured.
- Spotting distribution. Watch for buy-heavy *counts* alongside sell-heavy *value*: many small buys, few big sells.
- Detecting trending-list manipulation, where volume bots are combined with paid boosts.
- Seeing when momentum is fading before price makes it obvious.

**How to use it**
1. **Transactions vs makers** per timeframe. Heuristic ⏳: on a young coin, more than about 5–10 transactions per maker in the 5-minute or 1-hour window suggests bots churning (→ 6.10).
2. **Counts vs value.** Compare buy count, buy volume, sell count and sell volume. Many small buys with a few large sells means someone big is distributing into retail.
3. **Net flow.** Work out rough net flow over 5 minutes, 1 hour and 6 hours. Positive net flow with rising price and rising holders is the confirming pattern.
4. **Volume vs liquidity.** Heuristic: on a young coin, 24-hour volume of 5–20x liquidity can be organic mania. Much more than that, with a flat price and flat holders, is suspicious.
5. **Trade sizes.** Scan the tape for identical sizes, metronome-like timing, and wallets that buy then sell within seconds. All three point to wash trading or bots.
6. **Trader histories.** Click 5–10 random traders. Real traders have histories across many tokens. Bots and fresh wallets have traded only this one.
7. **MEV.** Remove sandwich pairs around large buys from your mental volume count. Some terminals flag MEV bots ⏳ (→ 5.10).
8. **Consolidation behaviour.** Healthy volume falls during consolidation and expands on breakouts. Constant, uniform volume whatever the price does looks like a bot.
9. **Volume vs holders.** Check against holder growth (→ 18.11). Volume rising without holders rising is churn.
10. **Buy/sell ratio.** Heuristic ⏳: a count ratio of about 1.1–2 buys per sell with a rising price is typical of healthy early demand. Extreme ratios (5:1 or more) with little price impact often mean buys are split into tiny orders by bots, or sellers are using a few large orders.

**Why it's good**
- The data is visible, fast and available on every screener.
- Net flow and maker counts are much harder to fake convincingly than gross volume.
- Volume patterns often reveal distribution before price breaks down.
- Checking volume quality is one of the quickest ways to reject a coin, so it saves time.

**Why it's bad / risks / limitations**
- Volume bots are cheap, especially on Solana, and increasingly randomise size, timing and wallets ⏳.
- Some legitimate projects use market makers, which blurs the line between "fake" and "supported" volume (→ 10.13).
- Order splitting and bundling can manipulate buy/sell counts.
- Aggregators disagree, and different timeframes give different ratios, so one snapshot can mislead.
- In the first few minutes the sample is too small to mean much.

**Expert notes**
- A ratio weighted by value beats a ratio by count. One 40 SOL sell outweighs eighty 0.1 SOL buys.
- "Volume without price" (huge volume, flat price) is either a large seller absorbing demand, which is bearish, or wash trading. Either way it is not breakout fuel.
- "Price without volume" (price up on thin volume) is fragile, especially at low liquidity (→ 5.11).
- Check who is selling. Large sells from early or insider wallets are distribution. Sells spread across many small wallets are normal profit-taking.
- DexScreener trending rank depends on several factors, including paid boosts ⏳ (→ 11.10). A trending rank is a marketing signal, not proof of demand.
- Watch whether each dip is met by *larger* buys. Rising absorption size on dips is one of the stronger organic signals (heuristic).
- A sudden crowd of buyers paying unusually high priority fees often means bots competing, not retail discovering the coin.
- Paying for fake volume to mislead buyers is market manipulation and can be illegal (→ 12.8). It is described here only so you can defend against it.

**Worked example (hypothetical)**
- **Token G**, last hour: 4,200 transactions from 210 makers (20 per maker). Buy/sell count is about 1.05. Price is flat within ±3% and holders rose by only 12. That is bot churn, and G gets rejected.
- **Token H**, last hour: 1,350 transactions from 640 makers (about 2.1 per maker). Buy count is about 1.6:1, buy volume $92k against sell volume $61k, so net flow is about +$31k. Holders rose by 230 and price is up 45%.
- H looks organic. Drilling in, though, about $25k of the sells came from two early wallets. That is distribution, so you want to see those wallets finish selling before sizing up.
- A reasonable action is a small starter position in H with a plan to add only if net flow stays positive after the two wallets exit.
- If net flow turns negative while price holds up, that is the warning to trim. Most coins in H's position still fade within days.

**Related:** → 6.10 Volume authenticity & wash trading · → 9.8 Fake volume & fake holders · → 10.13 Market making & volume bots · → 11.10 DexScreener boosts · → 18.11 Holder growth

---

## 18.13 — Social velocity: organic vs paid attention

**Level:** 🟡 Intermediate

**What it is**
- **Social velocity** is how fast attention is changing: mentions, unique posters, views and searches over time.
- **Organic attention** is unprompted: posts, memes and reposts by people with no financial arrangement with the project.
- **Paid attention** includes KOL posts paid in cash or token allocations, raid groups, engagement farms, bot replies and paid placement (DexScreener boosts, ads) ⏳.
- Velocity matters more than level. A coin going from 20 to 400 unique posters in a day is more interesting than one stuck at a steady 2,000 shill posts.
- Paid attention isn't automatically bad (clearly disclosed ads exist), but undisclosed shilling is deceptive. In the UK, promoting cryptoassets is a regulated financial promotion, and unauthorised promotion can be a criminal offence (→ 12.11).

**What it's used for**
- Early detection, because social activity often moves before price.
- Working out what stage the coin is at: organic seeding → organic spread → KOL wave → mainstream → exhaustion.
- Avoiding becoming the exit liquidity for a paid campaign (→ 18.19).
- Judging whether a meme can spread beyond crypto Twitter, which is what separates large winners from small pumps (→ 18.4).

**How to use it**
1. Search the ticker and the contract address on X (Latest tab). Count unique authors per hour, and repeat over several hours to get a trend.
2. Compare unique authors with total posts. A few accounts posting repeatedly is a raid. Many authors posting once or twice each is genuine spread.
3. Check the authors' account age, follower-to-engagement ratio and posting history. Shill-only accounts post a new contract address every few hours.
4. Look for **derivative content**: original memes, edits, videos and fan art. This is the hardest thing to fake at scale.
5. Look for synchronised KOL posts. Several influencers posting within the same hour, with similar wording or the same contract address, suggests a paid round. Check whether their known wallets bought before posting (→ 6.14).
6. Check beyond crypto Twitter: TikTok, Reddit, Instagram and news outlets (→ 18.20). Attention from outside crypto is the most valuable kind.
7. Use tools with care: social dashboards, mindshare trackers and Google Trends ⏳. X's API restrictions on post-to-earn apps in early 2026 disrupted some of these tools (→ 6.12) ⏳.
8. Note paid placement, such as DexScreener boosts and ads, and log it as paid attention, not organic.
9. Map the timing. If price moved first and shills arrived afterwards, insiders were early. If social moved first and price followed, organic discovery may be happening.

**Why it's good**
- Meme coins have no cash flows. Attention *is* the fundamental, so measuring its quality goes straight to what drives price (→ 7.1).
- Organic velocity is hard to fake at scale over many hours, even if a burst is easy to fake.
- It catches the off-chain half of the story that on-chain tools cannot see.
- Tracking unique authors over time needs only a search bar and a notebook.

**Why it's bad / risks / limitations**
- Followers, likes, replies and views are cheap to buy, and AI-generated replies and accounts are increasingly convincing.
- Search results on X are filtered and personalised, so what you see is incomplete ⏳.
- By the time organic velocity is obvious, price has often already moved a lot. Social confirms as often as it leads.
- Echo chambers make every coin look as if it is "going to $1B" (→ 14.7).
- Social tooling changes quickly with platform API and policy changes ⏳, so a workflow that worked last quarter may break.

**Expert notes**
- The single best organic signal is **unprompted meme production**: people making their own content without being asked or paid (→ 6.12).
- Engagement from accounts with a reputation *outside* crypto shilling (artists, journalists, niche communities) is worth more than any number of crypto KOLs.
- Paid waves have a recognisable shape: a sharp burst of posts with the contract address in a 30–90 minute window, then a fast drop-off (heuristic). Organic spread looks more like a rising, uneven curve.
- "Contract address in every reply" is a shill tell. Organic posters often talk about the meme without mentioning the token at all.
- Engagement is suspicious when like counts are high but replies are generic and quote-posts are rare. Real interest produces arguments, jokes and quote-posts.
- Real stories have their own momentum. MOODENG (2024) is the textbook case: a baby hippo at a Thai zoo was already viral on mainstream social media, so the token rode attention it did not have to buy (→ 13.15).
- A KOL wave arriving *after* sustained organic growth is normal and can extend a run. A KOL wave arriving *instead of* organic growth usually marks the top of a paid pump (→ 7.8).
- Remember the legal side. Coordinated undisclosed promotion and front-running your own calls can be fraud or manipulation (→ 12.8, 12.11). Learn to spot it; do not join it.

**Worked example (hypothetical)**
- **Token J**: unique posters per hour on X went 4 → 9 → 22 → 51 over four hours. Posts vary in wording, several are original edits of the meme, and a mid-sized non-crypto meme page reposted the image without mentioning the token.
- **Token K**: 300 posts in 40 minutes from about 35 accounts, most of them under 6 months old, nearly all including the contract address and the same three emojis. Then six KOLs posted within 20 minutes of each other.
- On-chain, two of those KOL-linked wallets bought K about 15 minutes before posting.
- J has rising organic velocity. K is a paid campaign whose promoters are positioned to sell into their followers.
- Size J small and watch whether velocity holds over the next day. Skip K, or at most treat it as a fast scalp with a strict exit, knowing you are trading against the promoters.

**Related:** → 6.12 Social analysis · → 9.9 Fake socials, bots & paid shills · → 11.6 Raids & engagement farming · → 7.8 KOLs & influencers · → 18.19 KOL dynamics · → 18.20 Cross-platform signals

---

## 18.14 — Genuine community vs bot community

**Level:** 🟡 Intermediate

**What it is**
- A coin's community is the people in its Telegram, X Community, Discord and reply threads who hold it, talk about it and promote it.
- A **genuine community** is real people who chose to be there. A **bot community** is fake accounts that inflate member counts and spam hype.
- In between is a **mercenary community**: real people paid in tokens, whitelist spots or raid rewards to engage. They are real, but they leave when the payments stop.
- Community matters because meme coins are kept alive by holders who create content and buy dips. Without that, every pump is a one-off (→ 11.1).
- Faking a community's *size* is cheap. Faking its *behaviour* over days, especially through drawdowns, is hard.

**What it's used for**
- Judging whether a coin can survive its first major dump and form a base for a second leg (→ 18.23).
- Telling coins with lasting staying power from coins sustained by a marketing budget.
- Spotting coordinated scams that use fake communities to manufacture social proof (→ 9.9, 9.11).
- Finding the real community leaders. They often matter more than the dev, especially after a CTO (→ 4.14).

**How to use it**
1. Join with a separate, low-value Telegram or X profile. Never act on DMs from "admins" or "support", which are almost always scams (→ 9.11).
2. Compare active chatters with members. Heuristic: only a small share of members ever talk. But 10,000 members with five people chatting suggests bought members, while a very high message rate from the same 20 accounts suggests bots.
3. Read for message variety. Real chats wander off-topic, argue, joke and reference earlier conversations. Bot chats repeat "LFG", "🚀" and "next 100x" with no context.
4. Ask a specific, slightly awkward question, such as "why did the dev wallet move tokens yesterday?" Watch whether admins answer honestly, deflect, or ban you.
5. Check time-zone spread. Activity at all hours from different regions points to organic spread. Activity that switches on only during "raid times" points to coordination.
6. Look for community-made content: memes, stickers, art, videos, websites, music. Count the distinct creators, not the number of posts.
7. Check whether raids are organic (members choose to post) or run by raid bots and paid raid services that reward engagement ⏳ (→ 11.6).
8. Where groups use holder-verification bots ⏳, active members can be cross-checked against on-chain holders. Members who hold nothing are a warning sign.
9. Revisit after a big drop. A genuine community keeps posting memes and buying. A bot or mercenary community goes silent or turns to "dev rugged" spam.

**Why it's good**
- Community quality is one of the few signals that predict *staying power*, not just the next hour's move.
- Behaviour-based tests (variety, honesty, reaction to drawdowns) cost you nothing and are hard for scammers to fake.
- Genuine communities often produce the cross-platform content that brings in buyers from outside crypto (→ 18.20).
- Joining the group yourself gives you information that on-chain dashboards can't.

**Why it's bad / risks / limitations**
- Token groups are full of phishing links, fake admins and drainer "verification" bots (→ 2.10 Wallet drainers, 2.11 Phishing, 9.11). One careless click can empty a wallet.
- AI-driven bots now produce context-aware, varied messages, which makes "message variety" a weaker test than it used to be ⏳.
- Genuine communities can still be wrong. Lots of sincere believers have held coins to zero (→ 14.6).
- Communities are echo chambers that push you towards confirmation bias and oversized positions (→ 14.7).
- Assessing a community takes time. In fast markets, the price may have moved before you finish.

**Expert notes**
- The strongest community test is behaviour during a 50%+ drawdown. Survival plus continued meme production is a much better signal than any amount of hype at all-time highs.
- Look for **ownership culture**: members who speak as if the coin is theirs ("we", "our meme") and organise without being asked. That is what powered many successful CTOs (→ 11.8).
- Moderation quality matters. Good mods remove scams fast and tolerate criticism. Bad mods delete every critical question, which is often a sign of an insider-run group.
- One or two highly active, credible community leaders who are not the dev is a strong positive. Check that they hold, and that they are not being paid undisclosed fees to promote.
- Telegram member counts drift up as spam accounts join any public group. Compare *growth of active participants* over time instead.
- A vibrant community before graduation is rare and valuable. Most curve-stage "communities" are the dev and a few friends, so give some benefit of the doubt early and judge harder later.
- Cross-check community claims ("whales accumulating", "CEX listing soon") against on-chain data and official sources. Unverifiable hype is a classic distribution tactic (→ 9.5).
- A community that exists mainly to farm raid rewards or airdrops is mercenary. Its engagement metrics will look excellent until the rewards stop.

**Worked example (hypothetical)**
- **Token L** Telegram: 1,900 members, about 120 unique chatters a day. Members post homemade stickers and argue about which exchange to ask for a listing. When asked about a dev transfer, an admin linked the transaction and explained that it went to a market-making account, with the amount disclosed.
- After a 55% drop over two days, L's chat slowed but kept producing memes, and holder count fell only 6%.
- **Token M** Telegram: 14,000 members, about 15 unique chatters a day. Nearly every message is "🚀🚀 LFG" with no replies to each other, and asking about the top holder got the question deleted and the asker muted.
- During M's own 50% drop the chat went silent, and holders fell 40% in a day.
- L shows a genuine community and M a bot or mercenary one. Even so, L's honest admin and loyal holders do not guarantee a winner. They mean it is one of the few worth keeping on a watchlist.

**Related:** → 11.1 Why community is everything · → 11.4 Telegram · → 11.6 Raids & engagement farming · → 9.11 Telegram & Discord scams · → 14.7 Confirmation bias · → 18.13 Social velocity

---
