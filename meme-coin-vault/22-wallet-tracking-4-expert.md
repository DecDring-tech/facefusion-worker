# 22 — Wallet Tracking & Copy-Trading Smart Money · Part 4: 🔴 Expert Systems

> Parts 1–3 covered what smart money is, how to find and vet wallets, and how to copy them without getting farmed. Part 4 turns that into a
> **system**: a weighted wallet scorecard, your own tracker built on APIs and webhooks, cohort analysis to see which "independent" wallets
> are really one crowd, reading intent from flows, spotting when a good wallet goes bad, protecting yourself from being tracked, the
> ethics and UK law, and one end-to-end SOP from finding a wallet to reviewing a closed copied trade.
> **Honesty first:** a better system does not remove the structural handicaps of copying (latency, worse fills, being someone's exit
> liquidity, survivorship-biased leaderboards). It helps you lose less to them and use wallets as a *research input*. All numbers are
> illustrative unless stated. **Not financial advice.** ⏳ = time-sensitive (tool features, APIs, law). UK reader: every swap is a CGT disposal (→ 12.2).

**Contents**
- 22.25 Building a wallet-scoring model (full weighted scorecard + worked scoring)
- 22.26 Building your own tracker with APIs & webhooks ⏳ (illustrative Python sketch)
- 22.27 Cohort analysis: wallet groups that move together (method + lift sketch)
- 22.28 Reading intent: accumulation, distribution & rotation
- 22.29 Wallet decay: when a good wallet stops being good
- 22.30 Privacy & opsec: being tracked yourself
- 22.31 Ethics & law: public data, insider dealing & doxxing ⏳
- 22.32 The master wallet-tracking & copy-trading protocol (full SOP)
- Part summary — key takeaways
- Quick-reference card

---

## 22.25 — Building a wallet-scoring model

**Level:** 🔴 Expert

**What it is**
- A written, repeatable **wallet scorecard**: a hard disqualification gate plus a weighted 0–100 score that turns a wallet's on-chain history into a tier (copy-eligible, alert-only, observe, or drop).
- It scores the wallet **as a signal source for you**, not the wallet's raw skill. A brilliant wallet can score low because you can't copy it: bot speed, first-block entries, or sizes in pools you could never exit.
- It has two layers, mirroring the token scorecard (→ 18.25) and the rug model (→ 17.26). **Layer 1 is a gate** (any fail = drop, and no score can outweigh it). **Layer 2 is a weighted score.**
- The inputs are the Part 2 vetting work (→ 22.11 realised vs unrealised PnL, → 22.12 fake smart money, → 22.14 bots, → 22.15 clustering) plus your own Part 3 execution data (→ 22.19 latency, → 22.24 capture ratio).
- The output feeds four things: watchlist tiers (→ 22.16), alert routing in your tracker (→ 22.26), how much a wallet counts towards confluence (→ 22.21), and decay monitoring (→ 22.29).
- The weights below are **starting priors, not research findings**. There is no published, validated wallet-scoring model for meme coins that you should trust blindly; your own journal re-weights these over time.

**Layer 1 — the wallet gate (every item must pass)**

| # | Disqualifier | Fail condition (starting thresholds, illustrative) | Detail |
|---|---|---|---|
| W1 | Insider / dev linkage | Received tokens before public trading, funds or is funded by deployers, or sits in launch bundles on ≥2 of its last ~20 tokens | → 22.12, 17.10, 17.12 |
| W2 | Cooked or unverifiable PnL | Realised PnL negative or unclear; most "profit" is unrealised on illiquid bags, or comes from tokens transferred in rather than bought | → 22.11, 22.12 |
| W3 | Uncopyable bot | Median hold under ~1–2 minutes, entries in the launch slot, hundreds of trades a day, arbitrage or MEV patterns | → 22.14, 10.6 |
| W4 | Sample too small | Fewer than ~30 closed trades, or fewer than ~45–60 days of activity | → 22.11 |
| W5 | Follower farming | Repeated pattern of a visible buy followed by selling into the copy wave within minutes; or public calls made after its own buy and sold into | → 22.13, 22.22 |
| W6 | Liquidity mismatch | Typical entries in pools so thin that your copy would exceed ~2% of the quote reserve, or its own buys move price more than ~10% | → 18.29, 22.19 |
| W7 | Bad cluster | Part of a funding cluster that includes wallets failing W1 or W5 | → 22.15, 22.27 |

**Layer 2 — weighted factors (rate 0–5; points = weight × rating ÷ 5)**

| # | Factor | Weight | How to measure | Weak (0–1) | Middling (2–3) | Strong (4–5) |
|---|---|---|---|---|---|---|
| F1 | Realised profitability, risk-adjusted | 15 | Realised PnL ÷ capital deployed; profit factor (gross wins ÷ gross losses), in SOL/ETH terms | Profit factor < ~1.2 | ~1.2–2 | > ~2 with clearly positive realised PnL in native-coin terms |
| F2 | Consistency & concentration | 15 | Share of weeks profitable; realised PnL **excluding its top 3 trades** | Ex-top-3 PnL negative (one lottery ticket) | Ex-top-3 roughly flat; ~50% of weeks green | Ex-top-3 still clearly positive; ≥ ~60% of weeks green |
| F3 | Sample & tenure | 10 | Closed trades, active days, market regimes covered | 30–60 trades, one regime | 60–200 trades over 2–4 months | 200+ trades across both hot and cold conditions |
| F4 | Copyability | 15 | Entry delay after pool creation, liquidity at entry, median hold, **your latency-adjusted replay** (→ 22.19) | Replay at your latency is negative | Latency eats about half the edge | Replay at your latency stays clearly positive |
| F5 | Risk control | 10 | Average loser vs average winner; largest loss as % of wallet; drawdown | Rides losers to zero; single losses > ~25% of wallet | Some cutting | Cuts fast; no single loss > ~5–10% of wallet |
| F6 | Exit behaviour | 10 | Scales out vs full dumps; time from buy to first sell; exits via transfers you can't see | Full dumps within minutes, or exits hidden | Mixed | Laddered exits over hours that you can see and react to |
| F7 | Independence | 10 | Funding source; co-movement lift with other watchlist wallets (→ 22.27); KOL or call-group ties | Same cohort as 3+ watchlist wallets | Some overlap | Distinct funding, low lift with everyone else |
| F8 | Recency & regime fit | 10 | Last 30–60 days vs lifetime; active on chains/launchpads you trade | Recent period negative or dormant | Recent period flat | Recent period at or above lifetime metrics |
| F9 | Size fit | 5 | Its typical size vs your size and pool depth | 100x+ your size in pools you can't exit, or dust | Partial fit | A few to tens of times your size, in pools with room for both |
| | **Total** | **100** | | | | |

**Soft penalties (subtract after scoring):** top of a public leaderboard, so crowded with copiers −5 · public KOL persona or paid caller −5 · frequent unexplained transfers to fresh wallets −3 · trades mostly on a chain you don't monitor −2.

**Tiers:** **80–100 = Tier 1** (copy-eligible with capped size, priority alerts) · **65–79 = Tier 2** (alert-only research lead) · **50–64 = Tier 3** (shadow-track, no money) · **< 50 or any gate fail = Drop** (log the reason code).

**What it's used for**
- Deciding, the same way every time, which wallets earn a place on your watchlist and which tier they sit in.
- Routing alerts: Tier 1 pings your phone, Tier 2 goes to a quieter channel, Tier 3 is only logged for later analysis (→ 22.26).
- Weighting confluence: two Tier 1 wallets from different cohorts mean more than five Tier 3 wallets from one cohort (→ 22.21, 22.27).
- Setting copy caps mechanically: tier decides the maximum size, and enthusiasm doesn't.
- Creating a labelled dataset (score at onboarding vs your later capture ratio) that lets you test whether the scorecard predicts anything.
- Forcing the dull checks (gate items W1–W7) that leaderboard browsing skips.

**How to use it**
1. **Pull the raw history.** Export or scrape at least 60–90 days of trades: every buy, sell, transfer in and transfer out, with timestamps, amounts and the pool used. Tool PnL summaries are a starting point only (→ 22.6).
2. **Run the gate in order (W1 → W7).** Stop at the first fail, log the reason code ("W2: 70% of PnL from transferred-in tokens"), and move on. Most leaderboard wallets should die here.
3. **Rebuild realised PnL yourself** for gate-passers: match buys to sells per token, count transfers in at zero cost and flag them, and express results in SOL/ETH as well as USD.
4. **Compute the metrics behind each factor:** profit factor, expectancy per trade (win rate × average win − loss rate × average loss), PnL excluding the top 3 trades, share of green weeks, median hold, average entry delay after pool creation.
5. **Run a latency replay for F4.** For each historical entry, look up the price 10, 30 and 60 seconds later and recompute the trade as if you had bought then, minus your realistic fees and slippage (→ 22.19).
6. **Rate each factor 0–5 with the evidence written beside it** ("PF 2.3 on 236 trades"), not adjectives. Multiply, sum, then apply penalties.
7. **Assign the tier** and set the tracker config (alert route, copy cap) from it. Never promote a wallet a tier on a hunch; demoting on a hunch is allowed.
8. **Put new wallets on probation:** even a Tier 1 score shadow-trades on paper for 2–4 weeks before any real copying, so you gather capture-ratio data (→ 22.24).
9. **Re-score monthly**, and immediately on a decay trigger (→ 22.29). Keep every past scorecard, as the history is the dataset.

**Why it's good**
- It separates "is this wallet good?" from "can *I* profit from following it?", which is the question that actually matters to a copier.
- A hard gate stops a spectacular-looking insider or bait wallet from scoring its way onto your list.
- Written evidence makes mistakes auditable: you can tell whether the model was wrong or you overrode it.
- It shrinks the watchlist to a few wallets worth attention, which fights alert fatigue.
- Re-scoring on a schedule builds in decay detection rather than leaving it to gut feel.

**Why it's bad / risks / limitations**
- **False precision.** A 67 versus a 63 is within the noise of the subjective ratings. Treat tiers as coarse buckets.
- **Survivorship bias.** You only ever score wallets that look good now. The many wallets with identical-looking histories that then blew up never reach your spreadsheet.
- **Gameable.** Anyone who knows what scorecards look for can build a wallet to pass them: steady fake wins on self-funded tokens, laddered exits and a clean CEX funding hop (→ 22.12).
- Data quality is the ceiling. Tool PnL figures can miss transfers, mislabel pools or price illiquid bags at fantasy marks, and your rebuilt PnL inherits whatever data you pulled.
- The latency replay (F4) needs trade-level price data that is fiddly to get and easy to get subtly wrong (wrong pool, wrong decimals).
- Past consistency is no guarantee. A wallet's edge can vanish the week after you onboard it (→ 22.29).
- Scoring takes time. That is intentional, but it means you will miss some wallets' best stretches while you're still vetting.

**Expert notes**
- **Score in native-coin terms.** In a rising SOL or ETH market, USD PnL includes market beta. A wallet that is flat in SOL while SOL doubles had no trading edge.
- **Shrink small samples.** Use a Bayesian-style adjusted win rate such as (wins + 5) ÷ (trades + 10) so that 9/10 doesn't beat 140/220. Small samples look extreme by chance.
- **"Ex-top-N" is the single best anti-lottery test.** If removing the best three trades turns a wallet negative, you're looking at a lottery winner, not a process you can copy.
- **Recency-weight the metrics**, for example with a 30–60 day half-life, so last quarter's meta doesn't dominate today's score.
- **F1 and F2 are correlated.** A few huge wins inflate both. Cap their combined contribution, or score F1 on median trade return rather than the mean.
- **Profit factor beats win rate.** Many good meme traders win under 40% of trades and make it back on a few runners; many farmers show 80%+ win rates from tiny scalps and one large hidden loss.
- **Keep a separate "intel" list for gate fails that are still informative.** A W1 insider or a W3 sniper is useless to copy but valuable to watch *defensively*, because their selling is a warning (→ 22.28).
- **Calibrate against your own capture ratio.** After 50+ copied or shadow trades per tier, check whether Tier 1 actually beat Tier 2. If not, your weights are measuring the wallet's skill, not your ability to follow it.
- **Score per strategy, not per wallet**, where a wallet clearly runs two styles (for example curve snipes plus multi-day holds). Copy only the style that survives your latency.
- **Inter-rater test on yourself:** re-score five wallets blind a fortnight later. If totals differ by more than about 10 points, tighten the band definitions with numbers.

**Worked example (hypothetical wallets)**
- *Wallet A* `7xKX…AbCd` (Solana): active 118 days, 236 closed trades, realised +410 SOL on about 2,950 SOL deployed, profit factor 2.3, funded by a single CEX withdrawal.
- *Gate:* W1 ✅ no pre-launch receipts or bundle appearances · W2 ✅ realised PnL rebuilt and matches within ~5% · W3 ✅ median hold 3.1 h · W4 ✅ · W5 ✅ no sell-into-copier pattern found · W6 ✅ median entry pool ~$60k liquidity · W7 ✅ no shared funding with flagged wallets.
- *Ratings:* F1 4 → 12 · F2 3 → 9 (10 of 17 weeks green; ex-top-3 PnL +95 SOL) · F3 4 → 8 · F4 3 → 9 (a 20-second replay keeps about 60% of the edge) · F5 4 → 8 · F6 3 → 6 (about 30% of exits are full dumps within 10 minutes) · F7 5 → 10 · F8 3 → 6 (last 30 days +6% vs +14% lifetime) · F9 4 → 4. **Raw total 72.**
- *Penalty:* it sits in the top 50 of a public leaderboard ⏳, so it is crowded with copiers: −5 → **67 = Tier 2: alerts only, no auto-copy.**
- *Sensitivity:* if your replay at 60 seconds' latency turns its trades negative (F4 → 1), the total drops to 63 → Tier 3. Copyability, not skill, decided the tier.
- *Wallet B* `9fQm…Zt21` shows +$380k over 30 days and a 78% win rate on a leaderboard ⏳. Gate W1/W2 fail: about two-thirds of its realised profit came from two tokens received by transfer from deployer-linked wallets before trading opened. **Dropped without scoring**, but added to the intel list, because its sells are worth knowing about.

**Related**
→ 6.14 Smart-money tools · → 17.26 Rug-risk scoring model · → 18.25 Candidate scorecard · → 22.11 Vetting · → 22.12 Fake smart money · → 22.16 Watchlist tiers · → 22.24 Measuring results · → 22.29 Wallet decay

---

