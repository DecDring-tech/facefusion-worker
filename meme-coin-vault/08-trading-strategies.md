# 08 — Trading Strategies

> How people actually try to trade meme coins, and what the maths says about each approach. This section covers edge, sizing, risk, entries, exits, the main styles (sniping, bonding-curve, momentum, dip, copy, rotation, long-term holding) and the EV maths and journaling that hold it all together.
> **Not financial advice.** Most meme coin trades lose money, and most strategies stop working once enough people use them. Treat this section as a way to understand the game and size your risk, not a recipe for profit. Read Section 09 (Scams) and Section 14 (Mindset & Bankroll) first.

**Contents**
8.1 Defining your edge · 8.2 Position sizing · 8.3 Risk management rules · 8.4 Entry strategies · 8.5 Exit strategies & take-profit ladders · 8.6 Initials out & moonbags · 8.7 Stop losses in meme coins · 8.8 Sniping new launches · 8.9 Trading the bonding curve · 8.10 Momentum / breakout trading · 8.11 Dip buying & second-leg plays · 8.12 Copy trading & wallet tracking · 8.13 Narrative / meta rotation · 8.14 Holding "blue-chip" memes long-term · 8.15 Expected value & win-rate math · 8.16 Trade journaling & review

---

## 8.1 — Defining your edge

**Level:** 🟠 Advanced

**What it is:** An *edge* is a repeatable reason your trades should make money on average, after fees, over many trades. It's the thing you do better, faster or more cheaply than the people on the other side of your trade. Without an edge, trading is just paying fees to gamble.

**What it's used for:** Deciding *whether* to trade at all, and which style to use. Meme coins are a near-zero-sum game: every dollar of profit comes from someone else's loss, minus the fees taken by platforms, bots, validators and MEV searchers (bots that profit from transaction ordering, see 5.10). Over a large population the average participant loses money.

**How to use it:**
1. Write down in one sentence why you expect to win: e.g. "I spot strong narratives on X within the first hour, before KOLs post about them."
2. Name the edge type. Common ones: **information** (you know first), **speed/infrastructure** (better RPCs and bots), **analysis** (you read holder and bundle data better, see 6.6–6.7), **discipline** (you take profits and cut losses when others don't), **cost** (lower fees).
3. Test it: log at least 50–100 trades under the same rules (→ 8.16) and calculate EV (→ 8.15).
4. If the numbers don't show positive EV after fees, you don't have an edge yet. Shrink your size or stop.

**Why it's good:** It turns vague "I'm good at this" feelings into something you can measure. It stops you trying every style at once.

**Why it's bad / risks:** Edges fade. When everyone copies the same wallets or the same pump.fun filters, the advantage goes away. Small samples mislead: 10 good trades in a hot market can be pure luck. Survivorship bias is everywhere. You only see the screenshots of winners posting PnL (profit and loss), never the thousands of quiet losers.

**Expert notes:** For most retail traders the only real edge is **discipline plus bankroll management**: avoiding rugs, sizing small, and taking profits consistently. Speed edges belong to teams with dedicated infrastructure (private RPCs, Jito bundles, co-located servers), and you're unlikely to beat them with a phone app. Re-check your edge every month. Changes in the market (fee changes, new launchpads, a new meta) can kill a strategy almost overnight. ⏳

**Related:** → 8.15 Expected value & win-rate math · → 8.16 Trade journaling · → 1.12 Realistic expectations · → 14.1 Why psychology matters most

---

## 8.2 — Position sizing

**Level:** 🔵 Beginner

**What it is:** Position sizing means deciding how much money goes into each trade. For meme coins it's the single most important risk control, because stop losses often fail (→ 8.7) and any token can go to zero in one block.

**What it's used for:** Keeping any single loss, or any losing streak, small enough that you survive to keep trading.

**How to use it:**
1. Define your **trading bankroll**: money set aside purely for meme trading that you can lose entirely (→ 14.9). Example: $2,000.
2. Choose a **risk per trade**. Common guidance for very volatile assets is 1–2% of bankroll for high-risk plays, sometimes up to ~5% for higher-conviction, more liquid coins.
3. For new or low-cap meme coins, **assume the whole position can go to zero**, so position size = risk amount. At 2% of $2,000, that's **$40 per trade**.
4. For more liquid coins where an exit plan is realistic, you can size from your invalidation point: position = risk ÷ expected loss %. With a $40 risk and a planned exit at −40%: $40 ÷ 0.40 = **$100 position**. Add a buffer for slippage (price moving against you while the order fills, see 5.8), because in meme coins the real loss is often bigger than planned.
5. Recalculate after big wins or losses. Size is a % of *current* bankroll, not starting bankroll.

**Why it's good:** At 2% risk, 10 full losses in a row cost about 18% of the bankroll (0.98¹⁰ ≈ 0.817), which you can recover from. At 20% risk per trade, 10 losses leave about 11% (0.8¹⁰ ≈ 0.107), which is effectively ruin.

**Why it's bad / risks:** Small sizes feel "pointless" next to the 100x screenshots, which tempts people to oversize. And very small positions lose a bigger share to fixed costs: a $0.50 priority fee plus a 1% bot fee on a $10 trade is a 6% round-trip cost.

**Expert notes:** The **Kelly criterion** gives the growth-maximising bet fraction: f* = p − (1 − p) ÷ b, where p is the win probability and b is the net payoff ratio (average win ÷ average loss). Example: p = 0.30, average win +150%, average loss −50% → b = 3 → f* = 0.30 − 0.70/3 ≈ 0.067 (6.7%). Pros use **half or quarter Kelly** (≈1.5–3.5%) because their estimates of p and b are noisy, and over-betting Kelly is far more damaging than under-betting. Also size by **liquidity**: keep your position to a small fraction of pool liquidity (e.g. under ~1–2%) so you can exit without crushing the price (→ 5.11).

**Related:** → 8.3 Risk management rules · → 8.15 EV math · → 14.9 Bankroll management · → 5.11 Price impact & thin liquidity

---

## 8.3 — Risk management rules

**Level:** 🔵 Beginner

**What it is:** A small set of hard rules, written *before* you trade, that cap how much damage any trade, day or week can do. Position sizing (8.2) is one rule. This topic covers the rest.

**What it's used for:** Stopping emotional decisions (FOMO, tilt, revenge trading, see Section 14) from turning a bad day into a blown account.

**How to use it:** Pick numbers and write them down. A common template:
1. **Max risk per trade:** 1–2% of bankroll (5% absolute ceiling).
2. **Max daily loss:** e.g. −6%. Hit it and you stop for the day, no exceptions.
3. **Max weekly drawdown:** e.g. −15%. Hit it and you take 3 days off and halve your size when you return.
4. **Max open positions:** e.g. 5, so you can actually watch them.
5. **Max exposure to one narrative:** e.g. 15% across all "AI agent" coins combined, because they tend to dump together.
6. **Security rules:** trade only from a hot "trading wallet". Keep the bulk of funds in a vault wallet (→ 2.8). Run the 60-second rug check (→ 16.2) before every buy.
7. **Fee budget:** track total fees each month.

**Worked fee example:** 200 trades/month at $50 each, with a 1% terminal/bot fee on buys and sells (a common level on many Solana terminals and Telegram bots ⏳), comes to 400 fills × $0.50 = **$200/month in platform fees**, before priority fees and slippage. On a $2,000 bankroll that's a 10% monthly hurdle you must beat just to break even.

**Why it's good:** Rules decided while calm beat decisions made mid-pump. A daily loss limit stops the classic spiral: lose, chase, oversize, lose bigger.

**Why it's bad / risks:** Rules only work if you obey them, and most people break them exactly when it matters. Overly tight rules can also stop you trading a genuinely good setup, but that cost is much smaller than the cost of having no rules.

**Expert notes:** Automate where you can. Use separate wallets with fixed daily funding. Many terminals (Axiom, GMGN, Photon, BullX ⏳) let you preset buy amounts, so you can't "accidentally" ape 10x size. Consider a **"cool-off after a big win" rule** too: euphoria causes as many blow-ups as tilt (→ 14.11).

**Related:** → 8.2 Position sizing · → 14.5 Revenge trading & tilt · → 14.10 Rules & routines · → 16.2 60-second rug check

---

## 8.4 — Entry strategies

**Level:** 🟡 Intermediate

**What it is:** Your method for deciding *when* and *at what price/market cap* to buy. In meme coins, entries are usually framed in **market cap (mcap)**, not price. "Entered at 300k" means the total market value was about $300,000 when you bought (→ 1.8).

**What it's used for:** Getting a better risk/reward and avoiding being "exit liquidity", meaning the late buyer whose purchase lets earlier holders sell.

**How to use it:** Common entry approaches:
1. **Pre-defined zones:** decide in advance, e.g. "I'll buy if it holds above 1M mcap after a pullback, not while it's going vertical."
2. **Scale in:** split entries into 2–3 parts (e.g. 40% / 30% / 30%) at different mcaps or times, so one bad fill doesn't define the trade.
3. **Confirmation entry:** wait for a sign of strength, such as a higher low on the 5-minute chart, rising unique holders, or volume returning after a dip (→ 6.11).
4. **Limit orders:** set buy limits at your level using Jupiter's trigger/limit orders or terminal limit orders (→ 5.12) instead of chasing green candles.
5. **Checklist gate:** no entry unless the safety checks pass: mint/freeze authority, LP status, top-holder concentration, bundle check (→ 6.15, 16.1).

**Worked example:** You like a token at $800k mcap with $120k liquidity. Plan: $30 at $800k, $20 more only if it retests $650k and holds for 15 minutes, invalidation (planned exit) below $500k. If it rips straight to $2M without a retest, you hold your $30 starter and do *not* chase with the remaining $20.

**Why it's good:** A planned entry separates analysis from emotion and usually improves your average price. Scaling in reduces the regret of "I bought the top".

**Why it's bad / risks:** Waiting for pullbacks means you'll miss some runners, which is fine and expected. Scaling in can turn into averaging down into a dying coin (→ 14.6). Limit orders can fill during a rug, exactly when you least want them to.

**Expert notes:** Entries matter less than exits and sizing, but entering on the **first green spike** is statistically one of the worst spots in meme coins, because that's where snipers and insiders distribute (sell to buyers). Watch whether early wallets are selling into your entry (GMGN and Axiom show top-holder and dev activity ⏳). If they are, you're the exit liquidity.

**Related:** → 8.5 Exit strategies · → 8.10 Momentum / breakout trading · → 8.11 Dip buying · → 6.11 Chart reading · → 5.12 Limit orders

---

## 8.5 — Exit strategies & take-profit ladders

**Level:** 🟡 Intermediate

**What it is:** A pre-written plan for selling. A **take-profit (TP) ladder** sells portions of your position at increasing price or market-cap targets, instead of trying to sell everything at the exact top.

**What it's used for:** Locking in gains in a market where most tokens eventually fall back toward zero, even after huge runs. The most common way meme traders lose is **round-tripping**: being up big and riding it all the way back down (→ 14.4).

**How to use it:**
1. Before buying, write down your targets and invalidation (→ 16.4 Exit plan template).
2. Pick a ladder. Example for a $200 buy at $500k mcap:
   - **TP1 at 2x ($1M):** sell 50% of tokens → **$200 realised** (initial recovered, see 8.6).
   - **TP2 at 4x ($2M):** sell 25% of original tokens → 0.25 × $200 × 4 = **$200**.
   - **TP3 at 10x ($5M):** sell 15% → 0.15 × $200 × 10 = **$300**.
   - **Moonbag:** keep 10%, worth $200 at 10x, ride or trail it.
3. Outcomes: if it only reaches 2x then dies, you're roughly breakeven (minus fees). If it hits 10x, you've realised **$700 on $200 (3.5x)** plus a moonbag. All-in holders who "waited for 10x" and saw it reverse at 6x got nothing.
4. Place orders where possible (terminal TP orders, Jupiter limit orders ⏳) so you don't depend on being awake.
5. Add a **time exit**: e.g. if nothing has happened in 24–48h, sell. Dead money has an opportunity cost.

**Why it's good:** Ladders remove the impossible job of picking the top. They guarantee you bank something on every run, and they balance regret: you sold some (good if it dumps) and kept some (good if it runs).

**Why it's bad / risks:** You'll always under-earn the perfect "sold the top" trade. In thin liquidity, large sells cause big price impact, so check how much you can sell per transaction (→ 5.11). Automated TP orders can fail or slip in congested blocks.

**Expert notes:** Adapt ladders to market cap and liquidity. Low caps need earlier, more aggressive TPs. Larger, CEX-listed memes can use wider targets. Some traders ladder by **% gain from entry** while others ladder by **mcap milestones** where profit-taking clusters (round numbers like $1M, $10M, $100M often act as resistance). A **trailing stop** on the moonbag (e.g. sell if it falls 40% from its high) protects gains on big runners. Remember that in many jurisdictions every sell is a taxable disposal (→ 12.1).

**Related:** → 8.6 Initials out & moonbags · → 8.7 Stop losses · → 5.13 How to sell properly · → 14.4 Greed & round-tripping · → 16.4 Exit plan template

---

## 8.6 — Initials out & moonbags

**Level:** 🔵 Beginner

**What it is:** **"Taking initials"** means selling enough of a position to recover the amount you originally put in, usually at 2x (selling half). What remains is often called a **"free ride"** or, if it's a small leftover kept for a possible huge run, a **moonbag**.

**What it's used for:** Removing the risk of a total loss on a trade that has already worked, while keeping upside exposure.

**How to use it:**
1. Buy $100 of a token.
2. When the position is worth $200 (2x), sell 50% → $100 back in SOL/ETH/USDC. Fees and slippage mean you'll typically need to sell slightly more than 50%.
3. Decide the role of the remaining half: keep laddering out (→ 8.5), or keep a small moonbag (e.g. 5–15% of the original tokens) that you're happy to watch go to zero.
4. Move the recovered initial out of your trading wallet, or at least mark it mentally as "back in the bankroll".
5. Optionally set a trailing stop or a "sell if it drops below my TP1 mcap" rule on the remainder.

**Why it's good:** It's psychologically powerful. With your initial safe, you can hold the remainder calmly through volatility instead of panic-selling. It directly reduces round-tripping. It's simple enough for beginners to follow every time.

**Why it's bad / risks:**
- **The "free money" fallacy:** the remaining tokens aren't free. They're $100 of *your* profit, and treating them as "house money" leads to reckless holding or adding.
- Selling half at 2x on a coin that runs 50x "costs" you a lot of theoretical upside. Many traders then abandon the rule after one painful miss, which is a mistake.
- Moonbags spread across dozens of dead coins create clutter, wallet dust and messy tax records.

**Expert notes:** The 2x initials rule is a heuristic, not a law. On very early, very risky entries (e.g. pre-bond pump.fun tokens), some traders take initials at 1.5x or earlier because the chance of a −90% wipe is so high. On established coins, they may take initials later. Evaluate the moonbag as if you were buying it fresh today: "Would I buy this amount at this mcap right now?" If not, it's probably a bag you're holding from attachment (→ 14.6).

**Related:** → 8.5 Exit strategies & TP ladders · → 14.4 Greed & round-tripping · → 14.6 Sunk-cost & bag-holding

---

## 8.7 — Stop losses in meme coins

**Level:** 🟡 Intermediate

**What it is:** A **stop loss** is a rule or order to sell if the price falls to a set level, capping your loss. On centralised exchanges (CEXs) it's a native order type. On DEXs there's no built-in stop: it's either a **mental stop** (you sell manually) or an **automated order** run by a terminal or bot (Axiom, GMGN, Photon, BullX, Trojan, Maestro etc. ⏳) that watches the price and submits a sell when triggered.

**What it's used for:** Limiting losses on trades that go wrong, especially slow bleeds, failed breakouts and lost narratives.

**How to use it:**
1. Define your **invalidation** before entry: the level at which your reason for buying is clearly wrong (e.g. "loses the $600k support on the 15m chart").
2. Choose the type:
   - **Price/mcap stop:** sell if mcap < X.
   - **Percentage stop:** e.g. −30% to −50% (meme volatility makes −10% stops trigger on noise).
   - **Time stop:** sell after N hours if the expected move hasn't happened.
   - **Trailing stop:** sell if price drops X% from its highest point.
3. Set the automated order with realistic slippage and priority fees so it actually fills when triggered (→ 5.8, 5.9).
4. Size from the stop (→ 8.2), but assume worse fills than planned.

**Why it's good:** It stops a −30% loss becoming a −95% loss in a slow rug or a dead narrative. It removes the "it'll come back" hope (→ 14.6).

**Why it's bad / risks:**
- **Gaps:** a dev dump or LP pull (a rug) can drop the price 90% in one block. Your stop triggers *after* the crash and fills at the bottom. **Stops don't protect against rugs**. Only position sizing and pre-trade checks do.
- **Stop hunting / wicks:** thin pools wick hard. Bots and larger traders can push price through obvious levels, trigger stops, and buy back lower.
- **Custodial trust:** automated orders on many terminals require their backend to hold signing access to your wallet (often an embedded/custodial wallet). That's platform risk (→ 9.14).
- **Execution failure:** during congestion, stop transactions can fail or land late (→ 5.14).

**Expert notes:** Many experienced meme traders skip hard stops on micro-caps and instead **size so small that the position itself is the stop**. They use stops mainly on larger, more liquid coins. Avoid stops at obvious round numbers. A **liquidity-based stop** is also useful: if pool liquidity drops sharply (an LP pull, or whales draining it), exit, whatever the price.

**Related:** → 8.2 Position sizing · → 9.2 Hard rug pulls · → 9.3 Soft rugs & slow rugs · → 5.12 Limit orders & automated orders

---

## 8.8 — Sniping new launches

**Level:** 🔴 Expert

**What it is:** **Sniping** means buying a token in the first block or seconds after it launches or after liquidity is added, before most humans can see it. Snipers use bots that watch the chain or launchpad (e.g. new pump.fun mints, new Raydium/PumpSwap/Uniswap pools) and fire buys automatically, often via **Jito bundles** on Solana or private relays/builders on EVM chains (→ 10.6).

**What it's used for:** Getting the lowest possible entry on a fresh token, aiming to sell into the first wave of human buyers.

**How to use it (conceptually):**
1. Run or rent a sniper bot (Telegram bots such as Banana Gun, Maestro or Trojan offer snipe features ⏳, and advanced users write their own using fast RPCs like Helius or Triton).
2. Set filters: deployer history, socials present, initial dev buy size, token-account settings, no freeze/mint authority, tax limits on EVM.
3. Set tight buy amounts, high priority fees/tips, and automatic sells (e.g. sell 100% at +80% or after 60 seconds).
4. Track every result (→ 8.16). Profitability lives or dies on aggregate stats, not single wins.

**Why it's good:** When it works, entry prices are tiny fractions of where most buyers enter, so a single runner can pay for many failed snipes.

**Why it's bad / risks:**
- **Brutal competition:** you're racing professional teams with better infrastructure. Many retail snipers mostly pay tips and fees.
- **Most launches die:** the large majority of new pump.fun-style tokens never graduate, so most snipes are on dead coins.
- **Traps:** devs deploy honeypots (tokens you can't sell, see 9.4), malicious tax contracts, or "bait" tokens built specifically to farm snipers, with fake socials and the dev dumping on bot buys.
- **Fees add up:** tips, priority fees and bot fees on hundreds of failed attempts.
- **Ethics/legal:** sniping *your own launch* with bundled wallets to hide insider supply is deceptive and may count as market manipulation (→ 9.6, 12.8). Never do it.

**Expert notes:** Launchpads have added anti-sniper mechanics over time (delays, dynamic fees, first-block taxes ⏳), and snipe-heavy tokens are increasingly avoided by human buyers because bundle and sniper detection tools (GMGN, Axiom, Trench.bot-style bundle checkers ⏳) flag them. For most people, sniping is a negative-EV activity. Understand it mainly so you can **recognise sniper-dominated tokens and avoid being their exit liquidity**.

**Related:** → 8.9 Trading the bonding curve · → 9.7 Sniper & dev-insider dumps · → 10.6 MEV in depth · → 10.7 Bundle detection · → 5.9 Priority fees & tips

---

## 8.9 — Trading the bonding curve

**Level:** 🟠 Advanced

**What it is:** On launchpads like pump.fun, LetsBonk and Four.meme, a new token first trades on a **bonding curve**, a formula that sets the price from how many tokens have been bought. Price rises as people buy and falls as they sell, with no traditional liquidity pool. When enough has been bought, the token **graduates/migrates** to a DEX pool (on pump.fun, to PumpSwap since March 2025 ⏳; see 4.5–4.6). "Pre-bond" means still on the curve. "Post-bond" means migrated.

**What it's used for:** Very early entries at tiny market caps (often a few thousand dollars), betting that a token will gain attention and graduate.

**How to use it:**
1. Use a terminal with launchpad feeds (Axiom "Pulse", GMGN, Photon, BullX "Neo Vision" ⏳) that shows new, near-graduation and graduated columns.
2. Filter hard: dev holdings %, number of bundled/sniper wallets, top-10 holder %, socials, dev's previous launches (→ 6.8).
3. Common plays:
   - **Early curve:** tiny size, hoping for a narrative to catch.
   - **Near-graduation (e.g. 70–90% of the curve):** betting on the graduation pump.
   - **Post-migration dip:** waiting for the usual sell-off after migration, then buying if holders and volume stay strong.
4. Take initials quickly (→ 8.6). Curve tokens can lose most of their value in seconds.

**Worked example:** Curve maths means early buys move the price a lot. If a $50 buy moves a $5k-mcap token by ~10%, the same $50 at $50k mcap moves it about 1%. So early entries are cheap but extremely sensitive to anyone else's selling, including the dev's.

**Why it's good:** Low entry valuations give large upside on the rare winner. Transparent, standardised contracts on major launchpads remove some classic scam vectors (no hidden mint, no LP pull before migration).

**Why it's bad / risks:** Only a small fraction of curve tokens ever graduate. Dune dashboards have often shown graduation rates around or below ~1–2% on pump.fun ⏳ (verify current figures). Devs and bundlers can hold large hidden supply. Many tokens are "slow rugged" by the dev selling into buys (→ 9.3). Migration moments are often where insiders exit.

**Expert notes:** Graduation thresholds, fees and creator-reward mechanics change often (pump.fun has altered its fee and creator-fee structure several times ⏳), and those changes shift dev incentives. For example, creator-fee schemes can reward devs for generating volume rather than building community. Know the current parameters of whichever launchpad you use. The curve maths itself is covered in 10.3.

**Related:** → 4.5 pump.fun & bonding curves · → 4.6 Graduation/migration · → 10.3 Bonding curve math · → 8.8 Sniping new launches · → 9.6 Bundled launches

---

## 8.10 — Momentum / breakout trading

**Level:** 🟡 Intermediate

**What it is:** **Momentum trading** means buying what is already moving strongly, on the theory that attention and buying pressure keep going for a while. A **breakout** is when price pushes above a level where it was previously rejected (resistance), or above a prior all-time high (ATH), often with a volume surge.

**What it's used for:** Riding the attention waves that drive meme coins (→ 7.1). In memes, momentum usually comes from social virality, KOL posts, trending lists (DexScreener, Birdeye, GMGN trending ⏳) or a news catalyst.

**How to use it:**
1. Watch trending lists and your narrative watchlist for tokens showing rising volume, rising unique buyers and new holders.
2. Identify a clear level: a prior high, a consolidation range or a round mcap.
3. Enter on a **confirmed** breakout: e.g. a 5m or 15m candle closing above the level with volume clearly above recent average. Or wait for the **retest**, where the old resistance holds as support.
4. Set invalidation just back inside the range (e.g. a close back below the breakout level).
5. Take profit into strength using a ladder (→ 8.5). Momentum fades fast.

**Worked example:** A token ranges between $3M and $4M mcap for 6 hours. A 15m candle closes at $4.4M on 3x average volume. You buy $50. Your invalidation is a 15m close below $3.8M (≈ −14%, size accordingly). TP1 is $6M (sell 40%), TP2 is $9M (sell 30%), and you trail the rest.

**Why it's good:** You're trading with the crowd instead of guessing bottoms, and the token has already proven it can attract buyers. Losing trades are often cut quickly.

**Why it's bad / risks:** **Fake breakouts** are common. Insiders can push price over a level specifically to attract breakout buyers and sell into them. Chasing vertical candles means buying where early holders take profit. Trending lists can be gamed with paid boosts and wash volume (→ 6.10, 11.10).

**Expert notes:** Check *who* is driving the breakout: organic new wallets, or a few large wallets and bot-like volume? Tools like GMGN, Bubblemaps and Cielo help (→ 6.7, 6.14). Momentum works best when the broader meme market is hot (→ 7.4). In cold markets, breakouts fail far more often. Combine with time-of-day awareness: US trading hours often bring the most volume ⏳.

**Related:** → 8.4 Entry strategies · → 6.11 Chart reading · → 6.10 Volume authenticity · → 7.12 News & catalyst trading

---

## 8.11 — Dip buying & second-leg plays

**Level:** 🟡 Intermediate

**What it is:** **Dip buying** means buying after a meaningful pullback in a token that previously ran. A **second-leg play** bets that a token which had a big first run (the "first leg"), then corrected, will make another run (the "second leg"), often to new highs.

**What it's used for:** Getting a better entry than the first-wave buyers on tokens that have proven they can attract attention, without chasing green candles.

**How to use it:**
1. Shortlist tokens that ran hard (e.g. 10x+) on a strong narrative and still have active communities.
2. Wait for a pullback, often 50–80% from the high in meme coins.
3. Look for **evidence of a base**: volume stabilising, higher lows forming, holder count steady or rising, top holders not dumping, active socials.
4. Enter in pieces (→ 8.4) with a clear invalidation, e.g. a break below the base low.
5. Take profit at the prior high zone, where trapped buyers who bought the top often sell to break even.

**Worked example:** A token ran from $2M to $30M, then fell to $9M (−70%). It holds $8–10M for 2 days while holders rise from 6,000 to 6,500. You buy $40 at $9M, add $20 at $8.2M if it holds, and invalidate below $7M. TP1 at $15M (sell 40%), TP2 at $25M (sell 40%), moonbag 20%.

**Why it's good:** Better risk/reward than chasing, and the coin has already shown market interest. Second legs on strong narratives can exceed the first move.

**Why it's bad / risks:** **"Catching a falling knife":** most tokens that dump 70% then dump 95%. A dip is only a dip in hindsight. **Dead-cat bounces** (brief rebounds in a dying coin) trap dip buyers. Averaging down repeatedly turns a trade into a bag (→ 14.6). If the first run was driven by insiders, the dump is them leaving and there's no second leg.

**Expert notes:** Fibonacci retracement levels (e.g. 0.618, 0.786) are widely watched and can work as self-fulfilling areas of interest, but treat them loosely in meme coins. The most important question is **why** it should bounce: a new catalyst, a CEX listing (→ 7.10), a narrative revival, or still-strong community. "It's down a lot" is not a reason.

**Related:** → 8.4 Entry strategies · → 7.13 Why most meme coins die · → 14.6 Sunk-cost & bag-holding · → 6.11 Chart reading

---

## 8.12 — Copy trading & wallet tracking

**Level:** 🟡 Intermediate

**What it is:** **Wallet tracking** means following specific on-chain wallets (successful traders, KOLs, known insiders) and getting alerts when they buy or sell. **Copy trading** goes a step further by automatically mirroring their trades. Because blockchains are public, anyone's trades can be watched.

**What it's used for:** Finding tokens early and borrowing other traders' research, timing and information.

**How to use it:**
1. Find wallets using GMGN (smart-money and KOL labels), Cielo, Kolscan-style KOL leaderboards, Arkham or Nansen (→ 6.14) ⏳.
2. Vet each wallet over at least several weeks: realised PnL (not just unrealised), win rate, average hold time, typical size, and whether it trades tokens it deployed or was bundled into.
3. Set alerts (Cielo, GMGN or Telegram bots) rather than auto-copying at first. Treat a buy as a *lead* to research, not a signal to ape.
4. If you auto-copy (many Telegram bots and terminals offer copy-trade features ⏳), cap the size per copied trade, set max slippage, and copy sells as well as buys.
5. Review copied results monthly and drop wallets whose edge has faded.

**Why it's good:** It shows you what experienced or well-informed traders are doing in real time, and it's a great learning tool for studying entries and exits.

**Why it's bad / risks:**
- **Latency:** by the time you copy, the price may already have moved because of their buy and other copiers' buys. You enter worse and exit later.
- **Exit liquidity:** well-known wallets *know* they're tracked. Some buy specifically to attract copiers and then sell into them.
- **Bait wallets:** fake "smart money" wallets with curated PnL exist to lure followers.
- **Hidden context:** a whale's $5k "test buy" might be 0.1% of their bankroll. For you it might be 20%.
- **KOL wallets** may be paid to buy, or may have received allocations for free (→ 7.8, 9.9).

**Expert notes:** Track **clusters** rather than single wallets. When 3–5 independent, historically good wallets buy the same token within an hour, that's a stronger signal than any single wallet. Watch for wallets that are funded from the same source (Bubblemaps, Arkham), because one entity may control many "independent" wallets. The best use of tracking is often defensive: seeing that insiders or KOLs are **selling** before you'd otherwise notice.

**Related:** → 6.14 Smart-money & wallet-tracking tools · → 7.8 KOLs & influencers · → 7.9 Whales & insiders · → 6.7 Bubblemaps & cluster analysis

---

## 8.13 — Narrative / meta rotation

**Level:** 🟠 Advanced

**What it is:** Meme coin attention moves in waves called **narratives** or **metas**: themes like dog coins, cat coins, AI agents, PolitiFi, celebrity tokens or animal news coins (→ 7.2–7.3). **Rotation** means money moving from one theme to the next, or from large caps to small caps within a theme. Rotation trading tries to position in the *next* theme, or in the strongest coins of the current one.

**What it's used for:** Riding sector-wide moves instead of picking isolated tokens. When a meta is hot, even weak coins in it can pump. When it cools, even strong ones fall.

**How to use it:**
1. Keep a narrative watchlist grouped by theme, with the leader (biggest, most liquid coin) and 2–4 followers for each.
2. Track signals: trending pages, X/Telegram chatter, new launches per theme on pump.fun and similar sites, and volume share by narrative (Dune dashboards, GMGN/Birdeye categories ⏳).
3. **Leader-first rule:** when a new meta starts, the leader often moves first. Followers ("betas") tend to move later and harder but are much riskier.
4. Enter early in the rotation with small sizes, and scale into what shows real strength.
5. Exit when signals of exhaustion appear: dozens of low-effort copycat launches per hour, the leader failing to make new highs, and the timeline already talking about a new theme.

**Why it's good:** Catching a new meta early can produce outsized returns across several coins. It also forces you to think about *why* money is flowing somewhere.

**Why it's bad / risks:** Metas can last weeks or only hours. "Beta" coins are often low-effort copies with insider-heavy supply. By the time a narrative is obvious on your timeline, the early money is often leaving. Over-concentration in one theme means correlated losses (→ 8.3).

**Expert notes:** Watch **liquidity rotation** at the macro level too (→ 7.6). Meme seasons usually follow strength in SOL/ETH/BTC, and money tends to flow from majors → large memes → small memes, then back out in reverse when risk appetite drops. Narratives that tap genuine cultural moments (real-world news, mainstream virality) tend to outlast artificially pushed ones. Being early is good; being *too* early to a theme that never catches is the most common rotation failure.

**Related:** → 7.2 Narratives & metas · → 7.3 History of metas · → 7.6 Liquidity rotation · → 6.13 Narrative & meme strength analysis

---

## 8.14 — Holding "blue-chip" memes long-term

**Level:** 🔵 Beginner

**What it is:** Buying and holding the largest, most established meme coins, such as DOGE, SHIB, PEPE, BONK and WIF (the list changes over time ⏳), for months or years instead of actively trading. "Blue-chip" is borrowed from stock-market language for the biggest, most established names. In meme coins it means "relatively" established, not safe.

**What it's used for:** Getting exposure to the meme sector with less time commitment and lower rug risk than trading new launches.

**How to use it:**
1. Choose coins with long histories, deep liquidity, many holders and listings on major CEXs (→ 7.10, 7.14).
2. Decide a fixed allocation, e.g. no more than a small single-digit % of your investable assets (→ 14.9).
3. Consider **DCA (dollar-cost averaging)**: buying a fixed amount at regular intervals (e.g. $50/month) to avoid one badly timed entry (→ 5.12).
4. Store holdings securely, e.g. on a hardware wallet or a reputable exchange with 2FA (→ 2.7, 2.14).
5. Set a rebalancing or profit-taking rule, e.g. take profit when the position doubles as a % of your portfolio.

**Why it's good:** Lower time cost and much lower stress. These coins have lower risk of a hard rug than new micro-caps because their supply is usually widely distributed and their liquidity is deep. They often lead meme rallies in bull markets, and CEX listings make buying and cashing out easier.

**Why it's bad / risks:** Meme coins have no cash flows or fundamentals to anchor their value. Price rests entirely on attention and belief. Drawdowns are extreme: for example, DOGE fell over 90% from its May 2021 peak to its 2022 low, and many later memes have fallen 80–90%+ from their highs. Many former "blue chips" from past cycles are now nearly forgotten. Holding through a cycle top without taking profit can mean years underwater.

**Expert notes:** Even long-term holders benefit from a profit-taking plan tied to market cycles (→ 7.4). Signs of a cycle top include euphoria, mainstream coverage and new retail flooding in. Watch for supply risks such as large exchange or team wallets, unlocks, or whale concentration (→ 6.6). Spot holding beats leveraged holding. Perps on meme coins (→ 10.15) can liquidate you in a normal drawdown.

**Related:** → 7.14 What separates long-lasting meme coins · → 13.1 Dogecoin · → 13.2 Shiba Inu · → 5.12 Limit orders, DCA & automated orders · → 14.9 Bankroll management

---

## 8.15 — Expected value & win-rate math

**Level:** 🟠 Advanced

**What it is:** **Expected value (EV)** is the average result per trade you'd expect over many repetitions: EV = (win rate × average win) − (loss rate × average loss) − costs. **Win rate** is the % of trades that profit. In meme coins, a low win rate can still be profitable if winners are much bigger than losers, and a high win rate can still lose money.

**What it's used for:** Telling whether a strategy is worth running, which matters far more than how any single trade felt.

**How to use it:**
1. From your journal (→ 8.16), calculate win rate (p), average win % (W) and average loss % (L).
2. **EV per trade** = p × W − (1 − p) × L − fees.
   - Example: p = 25%, W = +200%, L = −50%, round-trip costs 3%.
   - Per $100: 0.25 × $200 − 0.75 × $50 − $3 = $50 − $37.50 − $3 = **+$9.50 per trade**.
3. **Breakeven win rate** = L ÷ (W + L) (ignoring fees). With W = 200%, L = 50%: 50 ÷ 250 = **20%**. Below that, you lose money.
4. Check how fragile the edge is. If your average win falls to +120%, then EV = 0.25 × 120 − 0.75 × 50 − 3 = 30 − 37.5 − 3 = **−$10.50**. Small changes in exit discipline flip the sign.
5. Prepare for **variance**. At a 25% win rate, the chance of 10 losses in a row is 0.75¹⁰ ≈ **5.6%**. Over a few hundred trades, a streak like that is likely to happen at some point. Size so you survive it (→ 8.2).

**Why it's good:** It replaces emotion with numbers, explains why taking profit matters, and shows clearly whether fees are eating your edge.

**Why it's bad / risks:** EV estimates from small samples are unreliable. A single 50x trade can dominate a sample of 40, so your "edge" may just be one lucky outlier. Market conditions change, so past EV doesn't guarantee future EV. People also compute EV from *unrealised* gains, which flatters results.

**Expert notes:** Meme coin returns are **heavily skewed** (fat right tail): most trades lose a little or a lot, while a few win enormously. In that world, the **median** outcome can be negative even when the **mean** is positive. Bankroll must survive long dry spells to collect the rare tail win. Try calculating EV *excluding your single best trade*: if it turns negative, your strategy depends on outliers. Use **risk of ruin** thinking too. Positive EV plus oversizing can still end in zero. Simple spreadsheet Monte Carlo simulations (randomly reshuffling your historical trades thousands of times) show realistic drawdown ranges.

**Related:** → 8.1 Defining your edge · → 8.2 Position sizing (Kelly) · → 8.16 Trade journaling · → 1.12 Realistic expectations

---

## 8.16 — Trade journaling & review

**Level:** 🔵 Beginner

**What it is:** A **trade journal** is a record of every trade: what, when, why, how much, and the result, plus how you felt. **Review** means regularly analysing that record to find what works and what doesn't.

**What it's used for:** Measuring your edge (→ 8.1), calculating EV (→ 8.15), spotting emotional patterns (→ Section 14) and keeping records for tax (→ 12.5).

**How to use it:**
1. Choose a tool: a spreadsheet (Google Sheets/Excel), Notion, or a template like 16.5. Terminal PnL pages (GMGN, Axiom, Photon ⏳) and portfolio trackers help, but they don't record your *reasons*.
2. Log for every trade: date/time, chain, token + contract address, entry mcap, size, setup type (e.g. "breakout", "curve near-grad", "copy wallet X"), reason, planned TP/invalidation, exit mcap(s), PnL in $ and %, fees, emotional state (1–5), and whether you followed your plan (Y/N).
3. Screenshot the chart at entry and exit.
4. **Weekly review:** win rate, average win/loss and EV by setup type; biggest mistakes; rule breaks.
5. **Monthly review:** cut the worst-performing setup, scale the best one slightly, and update your rules (→ 14.10).

**Worked example:** After 80 trades, your journal shows breakouts at 35% win rate with +8% EV per trade, while "copied KOL buys" sit at 15% win rate with −22% EV. The fix is obvious, but it's invisible without the data.

**Why it's good:** It's the main difference between gambling and deliberate practice. It exposes costly habits such as late-night trading, revenge trades and fee bleed. It also makes tax time far less painful.

**Why it's bad / risks:** It takes time, and people stop when they're losing, which is exactly when it's most useful. Journals filled in after the fact get rewritten by memory ("I always planned to sell there").

**Expert notes:** Tag every trade with a **"followed plan?"** field. Many traders find that their unplanned trades account for most of their losses. Track **fees as a % of PnL**. Separate **process quality** from **outcome**: a good-process trade can lose, and a bad-process trade can win. Tax software (Koinly, CoinTracker, Recap etc. ⏳) can import wallet histories, but always keep your own record of cost basis for DEX trades, because imports are often messy (→ 12.6).

**Related:** → 8.15 EV & win-rate math · → 16.5 Trade journal template · → 12.5 Record-keeping · → 14.10 Rules & routines

---

## Section summary — key takeaways

- **Edge first:** without a measured, positive-EV reason to trade (after fees), you're gambling. For most retail traders the realistic edge is discipline, rug avoidance and good sizing, not speed.
- **Size assuming zero:** on low caps, risk 1–2% of a dedicated bankroll per trade and treat the full position as at risk. Fractional Kelly is the ceiling, not the target.
- **Rules before trades:** daily/weekly loss limits, max positions, narrative exposure caps and a fee budget. Fees alone can be a 10%+ monthly hurdle.
- **Exits make the money:** use TP ladders, take initials around 2x, and keep only small moonbags. Round-tripping is the most common way winners become losers.
- **Stops don't stop rugs:** use them on liquid coins. On micro-caps, position size is your real stop.
- **Sniping and curve trading** are hyper-competitive and mostly negative EV for retail traders. Understand them so you avoid being exit liquidity.
- **Momentum, dips and second legs** work only with confirmation and a reason. "It's down a lot" isn't one.
- **Copy trading** suffers from latency and bait wallets. Use tracking as research, especially to spot insider selling.
- **Narratives rotate:** favour leaders, cap theme exposure, and exit when copycats flood in.
- **Blue-chip memes** cut rug risk, not volatility. 80–90%+ drawdowns are normal.
- **Do the maths:** EV = p×W − (1−p)×L − costs. Check breakeven win rate, test EV without your best trade, and plan for long losing streaks.
- **Journal everything** and review weekly. It's the only way to know whether any of this works for *you*.

> **Not financial advice.** Strategies, platform features and fees marked ⏳ change frequently. Verify before relying on them.
