# 27 — Order flow, volume & auction market theory

> Order flow is the study of the orders and trades themselves: who is hitting the bid, who is lifting the offer, where size is resting, and how the market auctions between buyers and sellers to find value. This section starts at "what is an order and how does an exchange match it", then works through the order book, the DOM ladder, time & sales, bid/ask volume, delta, footprint charts, absorption and exhaustion, icebergs and spoofing (for defence), auction market theory, Market Profile/TPO, volume profile and VWAP, then mechanical order-flow setups, the tools, the data feeds, what it all costs a UK trader, and what the evidence really says. It is written for a gold trader throughout: spot XAU/USD and gold CFDs have **no real volume**, so everything here is applied to **COMEX gold futures (GC, MGC)**, with a method for mapping futures levels onto your spot chart.
> **Not financial advice.** Order-flow tools are sold as "seeing what the institutions are doing", but the strongest academic evidence for order flow applies to horizons of seconds that professional high-frequency firms already exploit, and the large majority of retail futures day traders lose money. Learn this for context and trade location, test every rule, and keep size tiny until you have evidence.

**Contents**
27.1 What order flow is · 27.2 The life of an order: from your click to the exchange · 27.3 Matching engines: price-time (FIFO), pro-rata & others · 27.4 The limit order book & data levels (L1, L2, MBP, MBO) · 27.5 Aggressive vs passive orders (takers & makers) · 27.6 Bid/ask volume & how trades are classified · 27.7 Time & sales (the tape) · 27.8 Tape reading · 27.9 DOM / price-ladder trading · 27.10 Order book imbalance & queue dynamics · 27.11 Liquidity, market impact & sweeps · 27.12 Stop cascades & liquidity pools · 27.13 Iceberg orders & hidden liquidity · 27.14 Spoofing, layering, flipping & pulling (for defence) · 27.15 Liquidity heatmaps · 27.16 Why spot gold & CFDs have no real volume · 27.17 Using COMEX GC/MGC data to trade XAU/USD · 27.18 Delta (bar delta) · 27.19 Cumulative delta (CVD) · 27.20 Delta divergence · 27.21 Footprint charts I: anatomy · 27.22 Footprint charts II: diagonal & stacked imbalances · 27.23 Finished vs unfinished auctions (footprint) · 27.24 Absorption · 27.25 Exhaustion · 27.26 Trapped traders & failed initiative · 27.27 Large lots, block trades & "whale" prints · 27.28 Auction market theory: the core principles · 27.29 Balance & imbalance · 27.30 Initiative vs responsive activity & timeframes · 27.31 Market Profile (TPO) construction & the value-area algorithm · 27.32 Initial balance & range extension · 27.33 Day types (Dalton) · 27.34 Opening types & the open vs prior value · 27.35 Single prints, tails/excess, poor highs & lows · 27.36 Rotation factor & other profile statistics · 27.37 Volume profile: POC, value area, HVN & LVN · 27.38 Naked POCs, composite profiles & profile shapes · 27.39 VWAP deep dive · 27.40 Anchored VWAP · 27.41 Setup: absorption reversal · 27.42 Setup: delta divergence & exhaustion at extremes · 27.43 Setup: failed auction & the "80% rule" · 27.44 Setup: initial-balance breakout · 27.45 Setup: open outside value & VWAP trend continuation · 27.46 Order-flow platforms: Sierra Chart, ATAS, Bookmap, Quantower, NinjaTrader & others ⏳ · 27.47 Data feeds: Rithmic, CQG, Denali, dxFeed, IBKR & MBO ⏳ · 27.48 What order-flow data costs a UK trader ⏳ · 27.49 Honest evidence: what is proven, what is lore · 27.50 Putting it together: an order-flow routine for gold

---

## 27.1 — What order flow is

**Level:** 🟢 Zero

**What it is:** Every price change happens because someone traded. **Order flow** is the analysis of those trades and of the orders waiting to trade: how many contracts bought at the offer, how many sold at the bid, where large orders are resting, and how the price responds. Price-only technical analysis (→ 24, 25, 26) looks at the *result* (candles); order flow looks at the *process* that made the candle.

Three families of tools sit under the "order flow" umbrella:
1. **Order book / DOM tools**: the queue of waiting limit orders (→ 27.4, 27.9, 27.15).
2. **Executed-trade tools**: time & sales, bid/ask volume, delta, footprints (→ 27.6–27.27).
3. **Auction / profile tools**: where the market spent time and volume over a session: Market Profile, volume profile, VWAP (→ 27.28–27.40).

**What it's used for:** Finding where a move is being supported or rejected, timing entries at levels you already chose, and judging whether a breakout has real participation.

**How to use it:**
1. Decide your levels first from higher-timeframe context (prior day value area, VWAP, prior highs/lows).
2. Watch order flow only *at* those levels: is aggressive selling being absorbed? Is buying drying up?
3. Use what you see to enter with a tight, logical stop, or to stand aside.
4. Example: gold futures fall to yesterday's value-area low at $3,553.0. Sellers hit the bid heavily (bar delta −600 contracts) but price will not print below $3,552.5. That is evidence of a passive buyer (absorption, → 27.24). A long with a stop below $3,551.5 risks about $1.00–1.50/oz.

**Why it's good:** It is tied to real transactions, not to formulas of past prices. It gives precise, small-risk entry points and clear "I'm wrong" signals.

**Why it's bad / risks:** It is fast, noisy and addictive to watch. Visible orders can be fake (→ 27.14). Spot gold has no central volume, so you need futures data (→ 27.16). Tools and data cost money every month (→ 27.48). Most of the patterns sold by educators have little independent testing (→ 27.49).

**Expert notes:** Professionals split order flow into *microstructure* (seconds, queue position, HFT territory) and *auction context* (session value, where the other-timeframe trader is active). Retail traders cannot compete on the first; the second is where discretionary traders can plausibly add value. Evidence rating overall: (A) that order flow moves prices at very short horizons; (C) for most retail footprint patterns.

**Related:** → 27.28 Auction market theory · → 8.16 Bid, ask, spread & depth · → 7.18 Volume · → 24 Price action & market structure

---

## 27.2 — The life of an order: from your click to the exchange

**Level:** 🔵 Beginner

**What it is:** The route an order takes on a regulated futures exchange such as COMEX (part of CME Group):
1. **Your platform** (e.g. Sierra Chart, NinjaTrader, TWS) creates the order.
2. **Order routing / gateway** (e.g. Rithmic, CQG, TT, or your broker's own system) runs pre-trade risk checks (margin, max size) and sends it on.
3. **Your broker / FCM** (Futures Commission Merchant, the firm that holds your futures account and guarantees your trades to the clearing house).
4. **CME Globex**, the electronic trading system, where the **matching engine** (→ 27.3) puts your order in the book or fills it.
5. **CME Clearing** becomes buyer to every seller and seller to every buyer, and marks positions to market daily (→ 3.18).
6. **Market data** about the change (new order, trade, cancel) is broadcast to everyone (via CME's MDP 3.0 feed), which is what you see in the DOM and tape.

A CFD or spread bet on XAU/USD follows a different route: the order goes to your **broker**, who is the counterparty and may hedge (A-book) or keep the risk (B-book) (→ 8.24). There is no exchange book you can see.

**What it's used for:** Understanding why futures order flow is "real" (every trade is on one central book) and CFD order flow is not.

**How to use it:**
1. Know which route you are on. If your gold trading is a CFD, what you see as "order flow" is your broker's data, not the market's.
2. If you trade futures, know your gateway: latency and data quality differ (→ 27.47).
3. Expect a few milliseconds to hundreds of milliseconds between click and fill for retail routes. That is irrelevant for swing trades, and decisive for scalping at the queue.

**Why it's good:** Exchange matching is rule-based, public and supervised. You can see every trade and every best bid/offer change.

**Why it's bad / risks:** Each link adds a fee (routing, platform, data, exchange, clearing) (→ 27.48). Retail traders are always slower than co-located firms.

**Expert notes:** CME publishes its matching rules and message specifications. Exchange data includes an **aggressor side** for each trade, so bid/ask classification on CME futures is exact rather than estimated (→ 27.6). That one fact is the core reason serious order-flow work on gold is done on COMEX data.

**Related:** → 8.20 How orders actually fill · → 8.24 CFD broker pricing · → 3.17 Gold futures basics · → 27.47 Data feeds

---

## 27.3 — Matching engines: price-time (FIFO), pro-rata & others

**Level:** 🟡 Intermediate

**What it is:** A **matching engine** is the exchange software that pairs buy and sell orders. Its **allocation algorithm** decides who gets filled when several resting orders sit at the same price:
- **Price-time priority (FIFO, first in, first out):** best price first; at the same price, the earliest order fills first.
- **Pro-rata:** at the same price, fills are shared in proportion to order size (common in some short-term interest-rate futures).
- **Hybrids:** e.g. a top-order allocation, then pro-rata, then FIFO.

COMEX gold futures (GC) outright orders use **FIFO**, according to CME notices and filings (some calendar-spread "trade at settlement" orders have used a configurable algorithm since 2023) ⏳. The 1-ounce contract (1OZ) is also documented as FIFO.

**What it's used for:** Knowing whether queue position matters. Under FIFO, getting your limit order in early at a level matters a lot; that is why HFTs race to join new price levels.

**How to use it:**
1. On GC/MGC, assume FIFO: your resting bid at $3,550.0 fills only after everyone who joined before you at that price.
2. If you place a limit order at a level where 40 contracts are already resting, about 40 contracts must trade there (or be cancelled) before you fill.
3. Implication: when your limit order fills instantly at a busy level, it is often because the level is *breaking* (adverse selection, → 27.5).

**Why it's good:** FIFO is simple and transparent, and it rewards committing early.

**Why it's bad / risks:** Retail is usually at the back of the queue. Being filled last at a level often means being filled just before price goes through it.

**Expert notes:** Under FIFO, queue position has measurable value and market-making firms model it. Iceberg refills and modifications (increasing size) generally lose time priority on CME, while reducing size usually keeps it ⏳ (check CME Globex rules for the current behaviour). Matching rules also include **price banding** and **velocity logic** (brief pauses after very fast moves) (→ 8.28).

**Related:** → 27.4 Limit order book · → 27.10 Queue dynamics · → 8.28 Circuit breakers & price limits

---

## 27.4 — The limit order book & data levels (L1, L2, MBP, MBO)

**Level:** 🔵 Beginner

**What it is:** The **limit order book (LOB)** is the list of all resting buy orders (**bids**) and sell orders (**offers/asks**) at each price. The **best bid** and **best offer** form the **inside market**; the gap between them is the **spread**. Data comes in levels:
- **Level 1 (top of book):** best bid, best offer, their sizes, last trade.
- **Level 2 / depth / MBP (market by price):** total size at each of several price levels (CME publishes 10 levels for most outrights in the standard feed ⏳).
- **Level 3 / MBO (market by order):** every individual order, with its own ID and queue position. CME offers MBO data. It lets software track single orders (iceberg refills, a specific large order being moved).

**What it's used for:** Seeing supply and demand waiting near the price, estimating how far a market order would move price, and spotting large resting orders.

**How to use it:**
1. Example GC book (illustrative):
   - Offers: 3,560.4 × 9 · 3,560.3 × 14 · 3,560.2 × 6
   - Bids: 3,560.1 × 8 · 3,560.0 × 31 · 3,559.9 × 12
   - Spread = 1 tick ($0.10 = $10 per GC contract).
2. A market buy of 20 GC would take 6 at 3,560.2 and 14 at 3,560.3: average fill = (6 × 3,560.2 + 14 × 3,560.3) ÷ 20 = 71,205.4 ÷ 20 = 3,560.27, about $0.12 above the best bid-offer midpoint of 3,560.15 (≈ $12 per contract, $240 on 20 GC).
3. Note the round-number bid (31 at $3,560.0): round numbers attract resting orders (→ 7.8). Large size may be genuine or bait (→ 27.14).

**Why it's good:** Depth shows short-term liquidity and the cost of urgency. MBO data allows serious analysis (order tracking, iceberg detection).

**Why it's bad / risks:** The book changes many times a second. Most visible size is cancelled before it trades. Depth beyond the first few levels is often placed by algorithms that move it as price approaches.

**Expert notes:** Gold futures depth is thinner than equity-index futures such as ES, so a single large order can move GC several ticks, especially in Asian hours (→ 8.4). Book data is far larger than trade data; research-quality MBO history is sold by CME DataMine and vendors such as Databento ⏳.

**Related:** → 8.16 Bid, ask, spread & depth · → 8.23 Order book depth, market makers & HFT · → 27.9 DOM trading · → 27.47 Data feeds

---

## 27.5 — Aggressive vs passive orders (takers & makers)

**Level:** 🔵 Beginner

**What it is:**
- A **passive** order (a **maker**) is a limit order that rests in the book and waits: a bid below the market or an offer above it. It *provides* liquidity.
- An **aggressive** order (a **taker**) executes immediately against a resting order: a market order, or a limit order priced through the spread ("marketable limit"). It *consumes* liquidity.

Every trade has exactly one passive side and one aggressive side. **Price only moves when aggressive orders exhaust the liquidity at a price** or when passive orders are cancelled/moved.

**What it's used for:** Reading who is in a hurry. Aggressive buyers lifting offers show urgency; passive buyers absorbing sellers show patience and often larger, slower money.

**How to use it:**
1. Label trades: a trade at the offer = aggressive buy; at the bid = aggressive sell (→ 27.6).
2. Compare aggression with result: 800 GC aggressively bought but price up only 1 tick = passive sellers absorbing (→ 27.24). 150 GC bought and price up 8 ticks = thin offers, little resistance.
3. For your own entries: a limit order saves the spread but risks no fill, or a fill only when the level breaks. A market order guarantees the fill and pays the spread plus slippage.

**Why it's good:** The aggressive/passive split is the foundation of delta, footprints, absorption and exhaustion.

**Why it's bad / risks:** "Aggressive = informed" is not reliable. Stop orders turn into market orders, so a burst of aggressive selling may be forced stop-losses, not smart sellers. Large institutions often trade passively through algorithms.

**Expert notes:** Academic models (Glosten & Milgrom 1985; Kyle 1985) explain the spread as compensation for trading against better-informed takers: **adverse selection**. A passive fill is more likely just before the price moves against you, because informed takers choose when to trade. That is why naive "always use limit orders" backtests overstate results (→ 11.19).

**Related:** → 27.6 Trade classification · → 27.24 Absorption · → 8.17 Market & limit orders · → 11.19 Fill assumptions

---

## 27.6 — Bid/ask volume & how trades are classified

**Level:** 🟡 Intermediate

**What it is:** **Ask volume** (buy volume) is the number of contracts traded by aggressive buyers (at the offer). **Bid volume** (sell volume) is contracts traded by aggressive sellers (at the bid). How a trade is labelled depends on the data:
1. **Exchange aggressor flag (best):** CME's feed marks each trade as buyer- or seller-initiated. Exact.
2. **Bid/ask comparison:** trade at or above the prevailing offer = buy; at or below the bid = sell. Can mislabel when quotes change in the same millisecond.
3. **Tick rule:** uptick = buy, downtick = sell, unchanged = same as the previous trade. Used when no quotes exist.
4. **Lee–Ready (1991):** quote rule first, tick rule for trades at the midpoint.
5. **Bulk volume classification** (Easley, López de Prado & O'Hara, 2012): splits each bar's volume statistically by the size of the price change. Approximate.

**What it's used for:** Every delta, footprint and cumulative-delta tool depends on this split.

**How to use it:**
1. Use a feed that passes the CME aggressor flag tick-by-tick, unfiltered (→ 27.47).
2. Check your platform's setting: some platforms let you choose "bid/ask" or "uptick/downtick" calculation; use bid/ask with aggressor data where available.
3. Example: a 1-minute GC bar with 1,240 contracts at the ask and 980 at the bid has total volume 2,220 and delta +260.
4. Never build delta from CFD tick volume: there is no aggressor information, so any "delta" there is the tick rule applied to broker quote changes (→ 27.16).

**Why it's good:** On CME data the classification is exact, so delta is a genuine measure of initiative.

**Why it's bad / risks:** Feeds that aggregate or sample (some retail broker feeds) lose individual trades and corrupt delta. Different platforms can show different delta for the same bar.

**Expert notes:** Research on equities found tick-rule and Lee–Ready classifications wrong a meaningful share of the time in fast markets; exact figures vary by study and market, so don't quote a single error rate. CME's aggressor flag removes this problem for futures, but **implied** (spread-generated) trades and trades in calendar spreads can complicate per-contract counts.

**Related:** → 27.18 Delta · → 27.21 Footprints · → 27.47 Data feeds · → 27.16 No real volume in spot

---

## 27.7 — Time & sales (the tape)

**Level:** 🔵 Beginner

**What it is:** **Time & sales (T&S)**, or "the tape", is the live list of every executed trade: time, price, size and (with good data) whether it traded at the bid or the offer. The name comes from the ticker tape of the 1800s–1900s.

Example GC tape (illustrative, UK time):
| Time | Price | Size | Side |
|---|---|---|---|
| 13:30:00.112 | 3,561.2 | 3 | Ask |
| 13:30:00.113 | 3,561.3 | 27 | Ask |
| 13:30:00.113 | 3,561.4 | 15 | Ask |
| 13:30:00.240 | 3,561.3 | 2 | Bid |

**What it's used for:** Seeing the pace and size of trading at a level in real time, spotting large prints, and confirming whether a breakout has real buying behind it.

**How to use it:**
1. Filter: hide 1–2 lot trades, highlight trades of e.g. 20+ GC (or the MGC equivalent) in colour.
2. Watch **speed**: the number of prints per second rising sharply at a level means a fight; slowing to a trickle after a push means interest is drying up (→ 27.25).
3. Watch **where size trades relative to the level**: big prints at the offer that fail to lift price = absorption by sellers.
4. Know that one aggressive order sweeping several prices appears as several prints with the same timestamp (rows 2 and 3 above). Some platforms re-assemble these (→ 27.27).

**Why it's good:** It's the rawest view of the market, with no aggregation or indicator lag.

**Why it's bad / risks:** It is hard to process at speed, especially around data releases (→ 06), when it scrolls too fast to read. Most large prints are not "institutions taking positions": they can be spread legs, stop cascades or hedges.

**Expert notes:** Modern platforms turn T&S into visual forms (footprints, bubbles on Bookmap, volume ladders) because humans read pictures faster than scrolling numbers. Keep a T&S window for context, but expect to rely on the visual tools.

**Related:** → 27.8 Tape reading · → 27.27 Large lots & block trades · → 27.21 Footprints

---

## 27.8 — Tape reading

**Level:** 🟡 Intermediate

**What it is:** **Tape reading** is the skill of inferring short-term supply and demand from the tape and book. Classic sources: Richard Wyckoff's *Studies in Tape Reading* (1910, as "Rollo Tape") and Jesse Livermore's accounts in Edwin Lefèvre's *Reminiscences of a Stock Operator* (1923). The modern version combines T&S, the DOM and footprints.

**What it's used for:** Timing entries to the tick at levels you have pre-selected, and exiting quickly when the tape contradicts your idea.

**How to use it:** Mechanical observations you can write down and later test:
1. **Pace:** trades per second over the last 10 seconds vs the session median. A pace spike at a level = contest.
2. **Size:** share of volume in prints above a threshold (e.g. ≥ 20 GC).
3. **Side:** ask volume minus bid volume over the last N seconds (rolling delta).
4. **Response:** ticks moved per 100 contracts traded. Low response with heavy aggression = absorption; high response with light aggression = thin book.
5. **Refills:** does a bid level keep reappearing after being hit (→ 27.13)?
Example: gold rallies into $3,580.0 (round number and prior day high). Over 20 seconds, 600 GC trade at the offer at 3,579.9–3,580.0, but price does not print 3,580.1, and the offer at 3,580.0 keeps showing 30–40 lots. Response = 0 ticks per 600 lots: a seller is absorbing. A tape reader might short at 3,579.8 with a stop at 3,580.4 (6 ticks, $60 per GC, $6 per MGC).

**Why it's good:** It gives very precise trade location with small stops, and it forces you to react to what is happening rather than to your opinion.

**Why it's bad / risks:** It is the most screen-intensive, most fatigue-prone and most cost-sensitive style there is: a 6-tick stop on gold is easily hit by noise, and commissions plus slippage take a large share of small wins (→ 4.32). The skill is hard to verify; many people believe they read the tape well because they remember the times it worked (→ 13).

**Expert notes:** Wyckoff and Livermore read a slow tape of stock prints with no algorithms or spoofing. Today the fastest "tape reading" is done by machines in microseconds. Human tape reading survives mainly as a way to time entries at higher-timeframe levels, not as a standalone edge. Evidence rating (C).

**Related:** → 27.7 Time & sales · → 27.9 DOM trading · → 7.31 Wyckoff method · → 28 Named strategies

---

## 27.9 — DOM / price-ladder trading

**Level:** 🟡 Intermediate

**What it is:** The **DOM (depth of market)**, or **price ladder**, is a vertical display of prices with resting bid size on one side, offer size on the other, and usually columns for traded volume, last size and your own orders. Platforms such as Sierra Chart, NinjaTrader SuperDOM, Jigsaw, ATAS, Quantower and CQG/TT let you click on the ladder to place, move and cancel orders.

**What it's used for:** Fast order entry and management (scalping), watching how resting liquidity behaves as price approaches it, and placing exits at exact prices.

**How to use it:**
1. Set the ladder to GC or MGC front month; centre it on price; show 10+ levels each side; show "volume at price" for the session.
2. Pre-set an ATM/bracket: e.g. for 1 MGC, stop 20 ticks ($2.00 = $20) and target 40 ticks ($4.00 = $40).
3. Watch three behaviours at your level: **pulling** (size disappears as price nears: weak or fake), **stacking** (size grows: someone defending or baiting), **refilling** (size reloads after trading: iceberg, → 27.13).
4. Enter only on a pre-defined trigger (e.g. 300+ GC sold into a bid that refills at least twice without price ticking lower), never just because "the bid looks big".
5. Use the ladder for exits even if you enter from a chart.

**Why it's good:** Precise and fast. Shows things charts cannot: cancellations, refills, and the effect of your own order size.

**Why it's bad / risks:** Fat-finger and click errors (clicking the wrong side, wrong quantity) are a real risk. Visible size is easily spoofed. Pure DOM scalping on gold competes with HFTs and carries heavy relative costs. It encourages overtrading.

**Expert notes:** Most experienced DOM traders treat the ladder as an **execution tool** and take ideas from auction context (value areas, VWAP, prior extremes). Use "confirm order" settings while learning; practise on simulation with replay data first (→ 4.30). Evidence rating for DOM-pattern edges: (C).

**Related:** → 27.4 Limit order book · → 27.15 Heatmaps · → 27.14 Spoofing · → 8.26 Latency, platforms & VPS

---

## 27.10 — Order book imbalance & queue dynamics

**Level:** 🟠 Advanced

**What it is:** **Order book imbalance (OBI)** compares resting size on each side. At the top of the book: OBI = (bid size − offer size) ÷ (bid size + offer size), ranging from −1 to +1. **Order flow imbalance (OFI)** (Cont, Kukanov & Stoikov, 2014) counts *changes* in the best bid and offer queues (adds, cancels and trades) over a short interval. **Queue dynamics** describe how the best bid or offer queue shrinks to zero (price ticks) or gets refilled.

**What it's used for:** Predicting the very next price tick. This is a core input for market makers and HFTs.

**How to use it:**
1. Example: best bid 3,560.1 × 30, best offer 3,560.2 × 6. OBI = (30 − 6) ÷ 36 = +0.67. The offer queue is much smaller, so the next tick is more likely up than down.
2. OFI over a 1-second window: bid size grew by 12, offer size shrank by 8 → OFI positive → short-term upward pressure.
3. For retail, the practical use is **execution**: when you must buy, waiting for an OBI shift can save a tick; when the queue you are in is about to be eaten, move.
4. To test it yourself you need MBO or MBP history (→ 27.47) and a tick-level backtester (→ 31).

**Why it's good:** This is one of the few order-flow ideas with **strong academic evidence**: Cont, Kukanov & Stoikov (2014) found OFI explains a large part of short-horizon price changes in US stocks, roughly linearly; Gould & Bonart (2016) found queue imbalance predicts the direction of the next mid-price move in a large-tick limit order book. Evidence rating (A) at horizons of seconds.

**Why it's bad / risks:** The predictive horizon is seconds or less, the move predicted is one tick, and your costs (spread, commission, latency) exceed the edge for a retail trader. Imbalance is easily manipulated by spoofing (→ 27.14).

**Expert notes:** Don't confuse this proven, tiny, fast effect with the retail claim that "a big bid wall means price will go up this afternoon". The evidence does not support the long-horizon version. Big walls are often pulled (→ 27.14) and often attract price to them rather than repel it.

**Related:** → 27.4 Limit order book · → 27.49 Honest evidence · → 31 Advanced quant & algorithmic trading · → 8.23 Market makers & HFT

---

## 27.11 — Liquidity, market impact & sweeps

**Level:** 🟡 Intermediate

**What it is:**
- **Liquidity**: how much you can trade quickly without moving the price much. Measured by spread, depth and how fast depth refills (**resiliency**).
- **Market impact**: how far your own order pushes price. Research on many markets finds impact grows roughly with the **square root** of order size relative to daily volume (the "square-root law"; e.g. Tóth et al. 2011; Bouchaud et al., *Trades, Quotes and Prices*, 2018): impact ≈ Y × daily volatility × √(order size ÷ daily volume), with Y of order 1.
- A **sweep** is one aggressive order (or a quick burst of them) that takes out several price levels at once, leaving prints at multiple prices within milliseconds.

**What it's used for:** Understanding why big players split orders (→ 8.31), why sweeps signal urgency, and why price often "jumps" through thin areas (low-volume nodes, → 27.37).

**How to use it:**
1. Impact sketch: gold daily volatility 1.5% at $3,560 = $53.40. A fund buys 2,000 GC on a day with 200,000 GC traded: √(2,000 ÷ 200,000) = √0.01 = 0.1 → impact ≈ 1 × $53.40 × 0.1 ≈ **$5.34**. Illustrative only.
2. Identify a sweep on the tape: several prints, same timestamp, rising prices (e.g. 3,561.2 → 3,561.6 in one millisecond, 60 lots total).
3. Treat sweeps **at the start** of a breakout from balance as initiative (→ 27.30); sweeps **late** in an extended move, into a prior high, can be stops or exhaustion (→ 27.25).
4. Don't trade in the 1–2 seconds after a sweep without a plan: spreads widen and the book refills unpredictably.

**Why it's good:** Thinking in liquidity explains a lot of price behaviour: fast moves through LVNs, stalls at HVNs, spikes at news (→ 06).

**Why it's bad / risks:** "Liquidity" has become a vague buzzword (especially in ICT/SMC, → 23). Not every move is "a hunt for liquidity". Impact estimates are rough averages, not predictions for a single order.

**Expert notes:** GC liquidity varies hugely by hour: deepest in the London–New York overlap and around the 13:30 New York settlement window, thinnest in late US afternoon and around holidays (→ 8.7, 8.14). A sweep in thin Asian hours means less than the same sweep at 13:30 UK.

**Related:** → 8.31 How big players execute · → 27.12 Stop cascades · → 23.16 Liquidity sweeps (ICT) · → 27.37 HVN & LVN

---

## 27.12 — Stop cascades & liquidity pools

**Level:** 🟡 Intermediate

**What it is:** A **liquidity pool** is a price area where many orders are likely to sit: stop-losses just beyond obvious highs/lows, round numbers, prior day high/low, and breakout entry orders. When price reaches it, **stop orders** turn into market orders, which add aggressive flow in the same direction, which triggers more stops: a **stop cascade**. In order-flow terms this shows as a sudden burst of one-sided aggression, a sweep through several levels, a spike in volume and delta, and then often a fast slowdown when the stops are used up.

**What it's used for:** Anticipating where moves speed up, avoiding placing your stop in the obvious place, and recognising when a spike is "forced" flow rather than new conviction.

**How to use it:** Mechanical definition of a **stop-run event** you can code:
1. A reference level L (e.g. prior day low at $3,540.0).
2. Price trades ≥ 3 ticks beyond L ($3,539.7 or lower).
3. Volume in the 30 seconds after the break ≥ 3× the 30-second median for that hour of day, and delta in that window is strongly in the breakout direction.
4. **Reversal variant:** price closes back above L within N bars (e.g. two 1-minute bars) → "sweep and reclaim" (fade candidate).
5. **Continuation variant:** price holds beyond L for N bars and builds volume there (acceptance) → trend candidate.
Test both variants on GC data (→ 11); don't assume the reversal is the default.

**Why it's good:** Explains a real and common pattern: obvious stops do get hit, and cascades are why gold can drop $20–$40 in minutes around data or thin liquidity.

**Why it's bad / risks:** Calling every spike a "stop hunt" is unfalsifiable after the fact. Many sweeps keep going: the stops were triggered because real sellers arrived.

**Expert notes:** You cannot see stop orders in the book (exchanges hold them unseen until triggered), so "where stops are" is always inference. The 30 January 2026 gold crash (→ 15.23) showed cascades at scale: margin calls and stops fed each other. Keep stops beyond levels plus a volatility buffer (e.g. 0.25–0.5 × ATR) rather than 1 tick beyond (→ 12.10).

**Related:** → 8.22 Stop runs & liquidity sweeps · → 23.16 Liquidity sweeps, raids & runs · → 27.43 Failed auction · → 12.10 Where to put the stop

---

## 27.13 — Iceberg orders & hidden liquidity

**Level:** 🟠 Advanced

**What it is:** An **iceberg order** shows only a small part of its size (the "display" or "tip"); when that fills, another slice appears. Types:
- **Native (exchange) icebergs:** the exchange handles the refills. CME Globex supports a display-quantity feature for futures ⏳.
- **Synthetic icebergs:** your platform or algorithm sends a new small order each time the previous one fills. The exchange sees separate orders.
Large traders use icebergs to avoid showing their size and attracting front-running.

**What it's used for:** Spotting hidden support or resistance. If 400 contracts trade at $3,550.0 while the bid there never shows more than 10, a hidden buyer is there.

**How to use it:** Detection rules:
1. **Volume vs display:** traded volume at a price ≫ maximum displayed size at that price (e.g. traded 400, max displayed 15).
2. **Refill pattern:** after the displayed size goes to 0, the same quantity reappears at the same price within milliseconds, repeatedly.
3. **MBO confirmation:** with market-by-order data, new orders of identical size keep appearing at the back of the queue at that price. Tools such as Bookmap and ATAS have iceberg/MBO indicators ⏳.
4. Trade idea: an iceberg bid at a reference level (e.g. VAL $3,553.0) that keeps refilling while sellers pound it = absorption (→ 27.24). Long only after price lifts off (e.g. trades 2 ticks above the level), stop beyond the iceberg price.

**Why it's good:** Icebergs are one of the more genuine signals in the book: someone is willing to trade real size there.

**Why it's bad / risks:** Iceberg owners can cancel the rest at any time. You don't know the total size or the intention: an iceberg buyer may be a hedger closing a short who is happy for price to fall after they finish. Synthetic icebergs are hard to distinguish from many separate small orders.

**Expert notes:** Since CME refills generally join the back of the queue ⏳, detection algorithms look for repeated same-size orders appearing right after a fill. Academic work on iceberg detection exists for other markets; treat claims of high accuracy by vendors as marketing unless they publish methods. Evidence rating (B/C).

**Related:** → 27.24 Absorption · → 27.4 Limit order book (MBO) · → 27.15 Heatmaps · → 8.31 How big players execute

---

## 27.14 — Spoofing, layering, flipping & pulling (for defence)

**Level:** 🟠 Advanced

**What it is:**
- **Spoofing**: placing orders you intend to cancel before they execute, to create a false impression of supply or demand.
- **Layering**: spoofing with several orders stacked at different prices.
- **Flipping**: showing a large bid to attract sellers, then cancelling and selling aggressively (or the reverse).
- **Pulling**: legitimate cancellation as price nears (traders change their minds). Pulling becomes manipulation only when the order was never intended to trade.
Spoofing is illegal in the US under the Dodd-Frank Act (2010) and is market manipulation under **UK MAR** (Market Abuse Regulation). Gold futures have seen major cases: JPMorgan (~$920m, 2020), Bank of Nova Scotia (~$127.4m, 2020), Deutsche Bank, UBS, HSBC and Merrill Lynch (→ 8.29, 15.28). Other landmark cases: Michael Coscia (2015, first US criminal spoofing conviction, CME futures) and Navinder Sarao (UK-based, E-mini S&P futures, pleaded guilty in the US in 2016). In the UK, the FCA won a High Court case against Da Vinci Invest (2015) for layering in shares.

**What it's used for:** Defence. Understanding that visible book size is not a promise, so you don't build trades on it.

**How to use it (defensive rules):**
1. Never treat resting size as support/resistance on its own. Require **traded** volume at the level (absorption) before believing it.
2. Watch the **distance**: large orders that sit 3–10 ticks away and step back as price approaches are classic bait.
3. Watch **cancel-to-trade behaviour**: a 200-lot GC offer that has existed for 2 minutes but never traded a contract, and disappears when price comes within 1 tick, carries no information about real supply.
4. If you write bots (→ 19), never place orders you don't intend to fill, never layer to move price, and keep order-to-trade ratios reasonable. Exchanges monitor these.

**Why it's good (to know):** Removes the most common retail DOM mistake: "huge wall = price will bounce".

**Why it's bad / risks:** Paranoia is also costly: not every large order is fake. Calling every pulled order "spoofing" is not evidence of manipulation; it's normal liquidity provision behaviour.

**Expert notes:** Since the enforcement wave of 2015–2020, blatant spoofing in metals is rarer, but algorithmic quote flickering and liquidity that moves with price are permanent features. Trades are evidence; quotes are opinions. Legal note: even a small private trader can be prosecuted for spoofing; "I was testing my bot" is not a defence.

**Related:** → 8.29 Spoofing & layering (enforcement cases) · → 15.28 Spoofing cases in gold · → 16 Scams, fraud & risks · → 17 UK tax & law

---

## 27.15 — Liquidity heatmaps

**Level:** 🟡 Intermediate

**What it is:** A **heatmap** plots the order book over time: the x-axis is time, the y-axis is price, and colour shows how much size was resting at each price at each moment (brighter = more). Traded volume is overlaid as bubbles sized by volume and coloured by aggressor side. Bookmap made the format popular; ATAS (DOM Levels/heatmap), Quantower (DOM Surface), Sierra Chart and others offer versions ⏳.

**What it's used for:** Seeing the *history* of the book, which a normal DOM forgets: where big resting orders appeared, how long they stayed, whether they were pulled or traded, and how price reacted.

**How to use it:**
1. Load GC or MGC with full-depth data (MBP, ideally MBO) (→ 27.47).
2. Set colour scaling so only levels with, e.g., ≥ 3× the median displayed size stand out.
3. Classify each bright band when price reaches it: **traded through** (orders consumed; real), **pulled** (vanished before touch; likely fake or a change of mind), **held** (traded against and stayed; absorption → 27.24).
4. Combine with context: a band that holds at the prior day's VAL during London means more than a random band in the middle of a range.
5. Example: at 14:05 UK a bright band of ~60 GC on the offer at $3,575.0 has lasted 40 minutes. Price rallies to $3,574.8 and the band vanishes in one update without trading; price then lifts through $3,575 with little volume. The "resistance" was never real.

**Why it's good:** It is a much clearer way to see pulling, stacking and icebergs than a scrolling DOM, and it makes spoofing patterns visible.

**Why it's bad / risks:** It is visually seductive, and it is easy to see patterns that are not there. Most of the bright bands you see are cancelled, so a "wall" alone is weak information. Needs paid depth data and a decent computer.

**Expert notes:** Heatmaps are best for **trade management and defence** (spotting fake walls, seeing a level hold) rather than generating trades. No independent study I know of shows heatmap-based discretionary trading is profitable after costs. Evidence rating (C).

**Related:** → 27.4 Limit order book · → 27.13 Icebergs · → 27.14 Spoofing · → 27.46 Platforms

---

## 27.16 — Why spot gold & CFDs have no real volume

**Level:** 🔵 Beginner

**What it is:** Spot gold (XAU/USD) trades **over the counter (OTC)**: between banks, dealers and electronic platforms, with London as the main centre (cleared through LBMA-member arrangements) (→ 02). There is **no single central order book and no consolidated real-time tape**. So:
- The "volume" on an MT4/MT5 or most CFD charts is **tick volume**: the count of price updates from that broker's own feed in each bar, not ounces traded.
- A CFD broker's "order book" or "sentiment" widget shows only its own clients (→ 9.27).
- Delta, footprint or volume profile built on a spot/CFD feed is built on tick counts or on one venue's trades, and is at best a proxy.

**What it's used for:** Knowing that order-flow analysis on gold should be done on **COMEX futures** (GC, MGC), which report every trade, size and aggressor side.

**How to use it:**
1. Check your chart's symbol: XAUUSD (spot/CFD) vs GC1!/GCG2027 (futures). On TradingView, futures symbols are under COMEX (real-time data may need a paid add-on ⏳).
2. If you trade a CFD, use COMEX data for volume, profile and VWAP, and map levels across (→ 27.17).
3. Tick volume is acceptable as a crude "how active is this hour" measure, and it broadly rises and falls with real activity across the day. It cannot tell you who was aggressive or how big trades were.
4. Example: a spot "volume profile" on a CFD platform shows a POC at $3,548.20; the COMEX February contract's profile, converted with a $25.00 basis, puts the POC at $3,543.0 spot-equivalent. The two can differ by several dollars, so trust the futures one.

**Why it's good:** Knowing this saves you from a common, invisible error: applying volume rules to data that isn't volume.

**Why it's bad / risks:** COMEX is only part of total gold trading. London OTC turnover is far larger in notional terms, and Shanghai (SGE/SHFE) has its own flows (→ 02). So even GC volume is a sample, though it is the best real-time, trade-level sample freely available to retail.

**Expert notes:** Some ECN brokers (e.g. Dukascopy) publish their own venue's volume, which is real but tiny relative to the market. LBMA trade-reporting data shows the scale of London but not intraday flow (→ 18.8). Some vendors sell "spot gold volume" built from contributing banks: useful, but still not a full tape. Evidence-wise, it is simply a data fact: there is no central spot tape (A).

**Related:** → 7.18 Volume: why spot/CFD volume isn't real volume · → 27.17 Using COMEX data for XAU/USD · → 18.5 Which gold price am I looking at? · → 02 How the gold market works

---

## 27.17 — Using COMEX GC/MGC data to trade XAU/USD

**Level:** 🟡 Intermediate

**What it is:** A method for taking order-flow and profile levels from gold futures and applying them to a spot or CFD chart. The futures price = spot + **basis** (the cost of carry: interest minus the gold lease rate, for the days to expiry, plus any local supply-demand premium; → 9.17). The basis changes slowly day to day, so futures levels can be converted.

**What it's used for:** Getting real volume, delta, VWAP and profile levels while executing on an XAU/USD CFD or spread bet.

**How to use it:**
1. **Pick the right contract:** the most active GC month (Feb, Apr, Jun, Aug, Oct, Dec). Volume moves to the next month around the roll (→ 8.10); use the contract that holds most volume that day.
2. **Measure the basis** at a quiet moment: e.g. GC Feb 2027 = $3,585.0, spot XAU/USD mid = $3,560.0 → basis = **$25.0**.
   - Sanity check with carry: $3,560 × (4.0% net carry, an assumed rate) × 64 days ÷ 365 = 3,560 × 0.0070 ≈ $25. Matches.
3. **Convert levels:** spot level = futures level − basis. GC VAH $3,592.5 → spot ≈ $3,567.5; GC POC $3,581.0 → spot ≈ $3,556.0.
4. **Re-measure daily** (the basis shrinks as expiry approaches) and after big moves in rates. Around rolls, switch to the new contract's profile and re-measure.
5. **Align sessions:** COMEX Globex runs 18:00–17:00 New York time (23:00–22:00 UK most of the year); the traditional "day session" is 08:20–13:30 New York (13:20–18:30 UK). Check the US/UK daylight-saving gap weeks (→ 8.3).
6. **Execute with a buffer:** your CFD spread and the basis can move a few cents; place CFD orders 1–3 ticks ($0.10–0.30) inside your futures-derived level.

**Why it's good:** You get the best widely available gold volume data while keeping your preferred UK account.

**Why it's bad / risks:** Basis can jump during squeezes (2020 and 2025 EFP blowouts saw futures–spot gaps of tens of dollars, → 15.19, 15.22). Your broker's spot price can differ from interbank prices. Cross-instrument conversion adds error.

**Expert notes:** Many professional gold traders watch GC even when executing in London spot, because COMEX is where US-hours price discovery is visible. An alternative to a fixed basis is to chart **spot-equivalent futures** (futures × spot ÷ futures, a scaling that updates each bar); some platforms support spread/ratio symbols. For order flow itself (delta, footprints), keep reading the futures chart; only convert *levels*.

**Related:** → 27.16 No real volume in spot · → 9.17 Futures curve & carry · → 9.18 EFP spread · → 8.9 COMEX hours

---

## 27.18 — Delta (bar delta)

**Level:** 🟡 Intermediate

**What it is:** **Delta** = ask (aggressive buy) volume − bid (aggressive sell) volume, for a bar, a price level, or any period. Positive delta = buyers were more aggressive; negative = sellers. Related measures:
- **Delta %** = delta ÷ total volume (normalises for busy vs quiet bars).
- **Max/min delta**: the highest and lowest running delta reached *inside* the bar.
- **Delta at price**: delta for each price level inside the bar (shown on footprints).

(Don't confuse with **option delta**, a Greek → 29.)

**What it's used for:** Measuring initiative and spotting when price and aggression disagree (→ 27.20).

**How to use it:**
1. Example 5-minute GC bar: ask volume 1,240, bid volume 980 → delta **+260**; total 2,220; delta % = 260 ÷ 2,220 ≈ **+11.7%**.
2. Read with the price result:
   - Up bar, strong positive delta: normal, aggressive buying moved price.
   - Up bar, negative delta: price rose despite net selling → passive buyers lifting their bids, or sellers trapped (→ 27.26).
   - Down bar, large positive delta, closes near low: buyers aggressive but failing → absorption by sellers (→ 27.24).
3. Watch **max/min delta vs close**: a bar whose delta reached +700 but closed at +50 saw buyers overwhelmed late in the bar.
4. Normalise: compare a bar's delta with the median absolute delta of the last 50 bars in that session. A "big" delta on GC at 14:30 UK is different from one at 03:00 UK.

**Why it's good:** Simple, exact on CME data, and it adds information that candles alone don't show.

**Why it's bad / risks:** Delta is noisy and often uninformative: in a two-sided market it bounces around zero. Large positive delta at a top is common (late buyers), so "positive delta = bullish" is wrong as a rule. Spread trades, rolls and stop cascades distort it.

**Expert notes:** Delta measures *aggression*, not *intent* or *size of positions*. The biggest participants often trade passively, so their footprints show as absorption, not delta. Evidence rating: delta as a contemporaneous measure (A); delta as a predictive signal at minutes-to-hours horizons (C, little independent testing).

**Related:** → 27.6 Trade classification · → 27.19 Cumulative delta · → 27.20 Delta divergence · → 27.21 Footprints

---

## 27.19 — Cumulative delta (CVD)

**Level:** 🟡 Intermediate

**What it is:** **Cumulative volume delta (CVD)** is the running total of delta from a start point: CVD(t) = CVD(t−1) + delta(t). Usually reset each session (e.g. at the Globex open 23:00 UK, or the 13:20 UK day-session open), or anchored to an event. Plotted as a line or as candles under the price chart.

**What it's used for:** Seeing whether aggressive buyers or sellers have dominated a session, and comparing that with price trend.

**How to use it:**
1. Example: four bars with deltas +260, −90, +150, −400 → CVD = 260, 170, 320, **−80**.
2. **Agreement:** price trending up with CVD rising = aggressive buyers driving a healthy move.
3. **Disagreement:** price rising while CVD falls = rally driven by passive buyers lifting bids or by short covering; or aggressive sellers being absorbed. Treat as a warning, not a signal on its own (→ 27.20).
4. **Choose the reset deliberately:** a CVD reset at the Asian open will look very different from one reset at the New York open. Write the rule down and keep it.
5. For gold specifically: watch CVD around 13:30 UK US data and the 13:20–18:30 UK day session, when GC volume is concentrated (→ 8.7).

**Why it's good:** Smooths bar-by-bar noise into a session story. Useful for spotting divergences and the "character" of a day (one-sided vs two-sided).

**Why it's bad / risks:** CVD drifts. Over long periods it can trend for reasons unrelated to price (e.g. persistent passive selling by producers' hedging programmes), so multi-day CVD comparisons are unreliable. Values depend on the start point and the data feed.

**Expert notes:** In markets where large traders hedge passively, CVD can trend opposite to price for days. That is why multi-day CVD "divergences" fail often. Use session or event-anchored CVD and compare *shapes* near levels, not absolute numbers. Evidence rating (C).

**Related:** → 27.18 Delta · → 27.20 Delta divergence · → 27.42 Setup: delta divergence & exhaustion

---

## 27.20 — Delta divergence

**Level:** 🟠 Advanced

**What it is:** A **delta divergence** is a disagreement between price and delta/CVD:
- **Bearish:** price makes a higher high but CVD makes a lower high (or the bar making the new high has negative delta).
- **Bullish:** price makes a lower low but CVD makes a higher low (or the new-low bar has positive delta).
The idea: the push to the new extreme was not backed by aggressive participation, or the aggressors were absorbed.

**What it's used for:** Flagging possible reversals at extremes and at higher-timeframe reference levels.

**How to use it (mechanical definition):**
1. Swing highs via a fractal rule (e.g. a high with 3 lower highs either side, → 24, 23.5) on a 5-minute GC chart.
2. Bearish divergence if: current swing high > prior swing high by ≥ 2 ticks, **and** session CVD at the current high < CVD at the prior high, **and** the two highs are within 30 bars.
3. Only take it at a pre-defined level: prior day high, VAH, weekly high, upper VWAP band (→ 27.39).
4. Trigger: the first 5-minute bar after the divergence that closes below the low of the bar that made the high.
5. Stop: 2 ticks above the high. Target 1: VWAP or POC; target 2: opposite side of value.
Example: GC highs at $3,588.0 (CVD +2,100) and later $3,590.5 (CVD +1,650), at the prior day high of $3,590.0. Trigger bar closes at $3,587.2. Stop $3,590.7 → risk $3.50 ($35 per MGC). Target VWAP $3,579.0 → reward $8.20 → 2.3R.

**Why it's good:** Turns a subjective "it looks weak" into a testable rule, and puts trades at levels with defined risk.

**Why it's bad / risks:** Divergences can persist for many swings in a strong trend; each new high can "diverge" again. Selection bias is strong: screenshots show the ones that worked. CVD reset choice changes the signal.

**Expert notes:** The concept mirrors RSI/MACD divergence (→ 26), which has weak evidence as a standalone signal. No robust independent study I know of shows delta divergence is profitable on gold after costs. Evidence rating (C). Test it with the rule above on at least 2–3 years of GC tick data before trusting it (→ 27.49).

**Related:** → 27.19 Cumulative delta · → 27.42 Setup: delta divergence & exhaustion · → 7.26 Divergences · → 26 Indicator encyclopedia

---

## 27.21 — Footprint charts I: anatomy

**Level:** 🟡 Intermediate

**What it is:** A **footprint chart** (the name was popularised by MarketDelta; also called cluster, numbers bars or volume-at-price candles) shows, inside each bar, the traded volume at every price. Common layouts:
- **Bid × Ask:** each row shows `bid volume × ask volume`, e.g. `120 × 85`.
- **Delta footprint:** each row shows ask − bid at that price.
- **Volume footprint:** total volume per price, with the bar's **POC** (busiest price) highlighted.
- **Profile footprint:** a mini-histogram inside each bar.
Bars can be time-based (5-min), tick-based, volume-based or range-based.

**What it's used for:** Seeing *where inside a bar* the business happened, where aggression appeared or disappeared, and finding imbalances, absorption and exhaustion.

**How to use it:**
1. Set the **row size** sensibly for gold: GC ticks are $0.10, so a 5-minute GC bar may span 30–80 ticks. Use rows of 5 ticks ($0.50) or 10 ticks ($1.00) so the chart is readable.
2. Read each bar from the extremes inward: Is there volume at the very high on both sides (→ 27.23)? Where is the bar POC: near the top (buying at highs, or absorption) or bottom?
3. Example bar (rows $0.50, Bid × Ask):
   - 3,571.0: 0 × 14
   - 3,570.5: 85 × 210
   - 3,570.0: 160 × 330 ← bar POC
   - 3,569.5: 140 × 120
   - 3,569.0: 60 × 0
   Total bid 445, ask 674 → delta +229. Zero bid at the high and zero ask at the low: both extremes "finished".
4. Combine with context: footprints matter most at your pre-marked levels.

**Why it's good:** The richest single view of executed trades; makes absorption, exhaustion and initiative visible.

**Why it's bad / risks:** Information overload; easy to find "a signal" in every bar. Needs exact tick data with aggressor flags (→ 27.47). Many footprint "rules" were never tested.

**Expert notes:** Most experienced users simplify: highlight only imbalances, bar POCs, and unusual volume at extremes. A volume-based or range-based bar reduces the quiet-hour vs busy-hour problem of time bars. Footprints are context and timing tools. Evidence rating (C).

**Related:** → 27.22 Imbalances · → 27.23 Finished vs unfinished auctions · → 27.24 Absorption · → 27.46 Platforms

---

## 27.22 — Footprint charts II: diagonal & stacked imbalances

**Level:** 🟠 Advanced

**What it is:** An **imbalance** in a footprint is a price where one side's aggression greatly exceeds the other's. Because aggressive buyers lift the *offer* (one tick above the bid), most platforms compare **diagonally**:
- **Buy imbalance** at price P: ask volume at P ÷ bid volume at P − 1 row ≥ threshold (commonly 300%, i.e. 3:1).
- **Sell imbalance** at price P: bid volume at P ÷ ask volume at P + 1 row ≥ threshold.
**Stacked imbalances** = 3 or more consecutive rows with imbalances on the same side. They are often treated as an initiative zone that may act as support (buy stack) or resistance (sell stack) when revisited.

**What it's used for:** Marking where one side clearly overwhelmed the other, which can become a reference zone.

**How to use it (mechanical):**
1. Settings: ratio ≥ 3.0, minimum volume on the dominant side ≥ e.g. 20 GC per row (filters tiny-number noise), rows $0.50.
2. Example: ask at 3,561.0 = 420; bid at 3,560.5 = 120 → 420 ÷ 120 = **3.5** → buy imbalance at 3,561.0. If 3,561.5 (ask 380 vs bid 100 at 3,561.0 → 3.8) and 3,562.0 (ask 300 vs bid 90 → 3.3) also qualify → **stacked buy imbalance** 3,561.0–3,562.0.
3. Rule: mark the stack as a zone. On the first return to the zone within the session, look for a long if price holds (no 30-second close below the zone's low) and delta turns positive; stop 2 ticks below the zone.
4. Track the outcome statistic yourself: % of first revisits that hold, by session.
5. Divide-by-zero handling: when the opposite side is 0, platforms treat the ratio as infinite; require the dominant side to meet the minimum volume.

**Why it's good:** Clear, codeable, and it highlights moments of genuine one-sided urgency.

**Why it's bad / risks:** Thresholds (3:1, 3 rows) are arbitrary conventions, not research findings. Stacks at the end of moves often mark climax buying (late trend chasers), not new support. Results change with row size.

**Expert notes:** Imbalances at the *start* of a break from balance (→ 27.29) mean more than imbalances in the middle of a trend or at a climax. Also look for **imbalance reversal**: a stacked buy imbalance that is broken and then holds as resistance. Evidence rating (C): practitioner lore, testable but rarely tested publicly.

**Related:** → 27.21 Footprint anatomy · → 23.22 Volume imbalance (ICT) · → 27.30 Initiative vs responsive

---

## 27.23 — Finished vs unfinished auctions (footprint)

**Level:** 🟠 Advanced

**What it is:** At the extreme of a bar (or a swing), footprint traders check whether trading stopped *naturally*:
- **Finished auction** at a high: ask volume at the high price is **0** (or tiny), with only bid volume. No aggressive buyer was willing to pay that price. Same logic inverted at a low (bid volume 0 at the low).
- **Unfinished auction** at a high: there is volume on **both** sides at the high (e.g. `25 × 18`), suggesting buyers were still active and the auction may need to "come back" to finish.
Related: **poor highs/lows** in Market Profile (→ 27.35) are the session-level version.

**What it's used for:** Marking extremes likely to be revisited (unfinished) vs extremes more likely to hold (finished).

**How to use it:**
1. Rule: an unfinished high = both bid and ask volume at the bar's high ≥ a minimum (e.g. ≥ 5 GC each). Finished = ask volume at the high ≤ 1.
2. Apply only to **swing extremes** (session high/low, or fractal swing highs), not every bar.
3. Example: GC session high $3,596.0 with `31 × 22` at the high = unfinished. Next day, treat $3,596.0 as a magnet target for longs, not as resistance to short against.
4. Record: what % of unfinished session extremes were revisited within 1, 3 and 5 sessions on your data. Compare with a baseline (how often are *any* session highs revisited within 5 sessions?). Without the baseline the statistic is meaningless, because most nearby highs get revisited anyway.

**Why it's good:** Concrete and easy to code. It encourages you to treat some highs as unfinished business rather than resistance.

**Why it's bad / risks:** The baseline problem: price returns to most recent extremes in a ranging market, so "unfinished auctions get revisited" may be true but not special. Row-size choice changes the classification.

**Expert notes:** This is an auction-theory idea (an auction ends when one side stops participating) translated to the footprint. It's widely taught and plausible, but I know of no independent test on gold. Evidence rating (C).

**Related:** → 27.35 Poor highs & lows · → 27.28 Auction theory principles · → 27.21 Footprint anatomy

---

## 27.24 — Absorption

**Level:** 🟠 Advanced

**What it is:** **Absorption** is when heavy aggressive orders hit a level but price fails to move through it, because passive orders (visible, iceberg or replenished) soak them up. Selling absorbed at a low = possible support; buying absorbed at a high = possible resistance.

**What it's used for:** Finding where a larger passive participant is defending a price: one of the more meaningful things order flow can show.

**How to use it (mechanical definition you can code):** Bullish absorption at level L:
1. In a window of N seconds (e.g. 60), **bid volume** (aggressive selling) within 2 ticks of L ≥ 3× the median 60-second volume for that hour of day.
2. Price makes **no new low more than 1 tick below L** during the window.
3. Window delta ≤ −(20% of window volume) (heavily negative).
4. Optional: the bid at L refills repeatedly (→ 27.13).
5. **Confirmation:** the next 1-minute bar closes above L + 2 ticks with delta > 0.
Example: GC falls to the prior day VAL at $3,553.0 during the 14:30 UK session. In 60 seconds, 900 GC trade at the bid at 3,553.0–3,553.2 (hour-of-day median: 250), window delta −520, low 3,552.9. Next minute closes at 3,553.6, delta +140. Long at 3,553.6, stop 3,552.4 ($1.20 = $12 per MGC), first target VWAP at 3,558.0 (+$4.40 = 3.7R).

**Why it's good:** It is grounded in a real mechanism (passive size limiting price movement), it puts you in at a level with a tight stop, and it's one of the few footprint concepts that a large participant would actually leave behind.

**Why it's bad / risks:** Absorption often precedes a *break*: the passive buyer finishes or pulls, and the trapped longs add fuel. Without confirmation you are catching a knife. Tight stops on gold get hit by noise; costs bite (→ 4.32).

**Expert notes:** Absorption is the order-flow version of Wyckoff's "effort vs result" (→ 7.31): big effort (volume), small result (price movement). Professionals prefer absorption at **higher-timeframe reference points** (prior value edges, weekly levels, VWAP bands) during **liquid hours**. Evidence rating (B/C): the mechanism is sound, but published tests of absorption rules on gold are scarce.

**Related:** → 27.41 Setup: absorption reversal · → 27.13 Icebergs · → 27.25 Exhaustion · → 7.31 Wyckoff method

---

## 27.25 — Exhaustion

**Level:** 🟠 Advanced

**What it is:** **Exhaustion** is the opposite of absorption: aggression *dries up* at an extreme. Price pushes to a new high, but fewer and fewer buyers are willing to lift offers, so the move stalls for lack of fuel rather than because a seller blocked it. Signs: volume at the last few prices of the extreme falls towards zero, delta shrinks, the tape slows.

A different, louder version is a **climax** (buying or selling climax): a huge spike in volume and one-sided delta at the end of a move, often stop-driven (→ 27.12), after which there is nobody left to buy (or sell).

**What it's used for:** Spotting the end of a push, especially in a range, and avoiding buying the last tick of a rally.

**How to use it (mechanical):**
1. **Quiet exhaustion** at a high: the bar makes a new swing high; volume at the top 3 rows ≤ 10% of the bar's average volume per row; the next bar fails to exceed that high.
2. **Climax exhaustion**: bar volume ≥ 3× the 20-bar median and delta % ≥ +40% at a new high, followed within 2 bars by a close below the climax bar's midpoint.
3. Only at levels (prior high, VAH, upper VWAP band, round number).
4. Example: in a quiet afternoon GC range, price pokes to $3,584.5 (range high $3,584.0). The top three $0.50 rows show 6, 3 and 1 contracts; the bar average per row is 95. Next bar high $3,584.3. Short below $3,583.8, stop $3,584.8 ($1.00), target range midpoint $3,578.0 ($5.80 = 5.8R).

**Why it's good:** Gives entries against a stalled move with a very close invalidation point.

**Why it's bad / risks:** In trend days (→ 27.33) apparent exhaustion keeps appearing as price grinds higher. Climax bars sometimes mark the *start* of a breakout (news), not the end. Thin hours produce fake "exhaustion" because nobody is trading anything.

**Expert notes:** Normalise by time of day: a thin top in Asian hours is normal, not exhaustion. Exhaustion and absorption together at the same level (aggression dried up *and* passive size held) is a stronger combination than either alone. Evidence rating (C).

**Related:** → 27.24 Absorption · → 27.42 Setup: delta divergence & exhaustion · → 27.33 Day types

---

## 27.26 — Trapped traders & failed initiative

**Level:** 🟠 Advanced

**What it is:** **Trapped traders** are aggressive participants who entered at a price that the market then quickly rejected, leaving them in losing positions. Their stop-losses or panic exits become fuel in the opposite direction. Classic footprint signs:
- Heavy aggressive buying (positive delta, buy imbalances) at the **top** of a bar that then closes near its low.
- A breakout bar with large volume beyond a level, followed by a fast return inside the level (→ 27.43).
- A bar POC at the extreme (lots of business done at the worst price).

**What it's used for:** Fading failed breakouts and recognising when the crowd is wrong-footed.

**How to use it (mechanical):**
1. Identify a **trap bar**: the bar's top 25% of range holds ≥ 40% of its ask volume, delta > 0, but the close is in the bottom 33% of the range.
2. Confirm: the next bar trades below the trap bar's low.
3. Short below that low; stop above the trap bar's high; target the nearest value reference (VWAP, POC).
4. Example: GC breaks above the IB high at $3,575.0. A 5-minute bar trades $3,574.6–$3,579.4 with 1,100 of its 1,800 ask contracts in the top-quarter zone $3,578.2–3,579.4, delta +350, close $3,575.3. Next bar breaks $3,574.6. Short at $3,574.5, stop $3,579.6 ($5.10), target VWAP $3,566.0 ($8.50 ≈ 1.7R).

**Why it's good:** Pairs a clear story (late buyers now under water) with a clear invalidation (back above the trap high).

**Why it's bad / risks:** Stops above trap bars are wide on gold in active hours. "Trapped" buyers may be hedgers or passive accumulators who are fine with the price. The pattern is easy to see in hindsight.

**Expert notes:** This overlaps with failed breakouts (→ 7.27), ICT "turtle soup" (→ 23) and auction failure (→ 27.43). They describe the same event at different zooms. Evidence: false-breakout behaviour is well documented in market lore, and some studies find short-term reversal after extreme moves in certain markets, but there is no robust published test of footprint trap rules on gold. Rating (C).

**Related:** → 27.43 Failed auction · → 7.27 Breakouts vs false breakouts · → 27.12 Stop cascades · → 13 Trading psychology

---

## 27.27 — Large lots, block trades & "whale" prints

**Level:** 🟡 Intermediate

**What it is:**
- **Large lot (big print)**: a single trade above a size threshold on the tape (e.g. ≥ 25 GC).
- **Trade aggregation**: one aggressive order that fills against many resting orders creates many prints. Platforms can re-assemble them into the original order size using identical timestamps/sequence (CME feeds make this possible) ⏳.
- **Block trades**: privately negotiated large trades that CME allows to be reported off the central book, above a minimum size, and published afterwards. They are not matched on the screen.
- **EFPs/EFRPs**: exchange-for-physical (or related position) trades swapping futures for London spot (→ 9.18). They print as separate trade types.

**What it's used for:** Highlighting unusual activity, and reading where large participants traded.

**How to use it:**
1. Turn on trade aggregation in your platform's T&S/bubble settings, else a 100-lot sweep looks like 20 small trades.
2. Set a "big trade" filter relative to the contract: e.g. ≥ 30 GC or ≥ 100 MGC (and calibrate to your data: the top 1% of aggregated order sizes).
3. Plot big trades as bubbles on the chart; note whether they occur at your levels and whether price then **holds** in their direction.
4. Treat a big *aggressive* order that makes no progress (absorbed) as more informative than one that "moves" price.
5. Ignore block and EFP prints for intraday direction; they are hedges and inter-market swaps negotiated elsewhere.

**Why it's good:** Large aggregated orders are real money and highlight important moments.

**Why it's bad / risks:** Direction is ambiguous: a big buy may be a short covering, a hedge, a spread leg, or an algorithm's single child order. Tracking "whales" encourages following others without an edge.

**Expert notes:** Large institutions mostly hide their size (algorithms, icebergs, blocks), so the biggest visible prints are often **stops or urgent liquidations**, not clever accumulation. Watch for cluster patterns (repeated same-size aggressive orders at intervals) that suggest an algorithm working an order. Evidence rating (C).

**Related:** → 27.7 Time & sales · → 8.31 How big players execute · → 9.18 EFP spread · → 27.13 Icebergs

---

## 27.28 — Auction market theory: the core principles

**Level:** 🟡 Intermediate

**What it is:** **Auction market theory (AMT)** describes a market as a continuous two-way auction whose job is to **facilitate trade**. It grew out of J. Peter Steidlmayer's work at the Chicago Board of Trade in the 1980s and was developed for traders by James Dalton (*Mind Over Markets*, with Eric Jones and Robert Dalton, 1990; *Markets in Profile*, 2007). Core principles:
1. **Price advertises opportunity.** Price moves to attract the other side: up to find sellers, down to find buyers.
2. **Time regulates opportunity.** Prices the market spends time at are accepted; prices it leaves quickly are rejected.
3. **Volume measures success.** If trade happens at a new price (volume grows), the new price is accepted as value. If volume dries up, the auction failed and price tends to return.
4. **The market overshoots.** An auction ends when price goes far enough that one side stops participating, leaving an extreme (excess) (→ 27.35).
5. **Balance and imbalance alternate** (→ 27.29).
6. **Different timeframes** (day traders vs longer-term "other timeframe" participants) drive different behaviour (→ 27.30).

**What it's used for:** A framework that explains *why* levels matter (where the market agreed or refused to trade) and gives scenario-based plans instead of predictions.

**How to use it:**
1. Each day, ask: is gold **in balance** (rotating inside yesterday's value) or **out of balance** (trading and building value elsewhere)?
2. When price moves to a new area, ask: is it being **accepted** (time and volume build there) or **rejected** (fast return)?
3. Write if-then plans: "If gold opens inside yesterday's value ($3,553–$3,563 in GC), expect rotation and fade the edges. If it trades above $3,563 and holds for two 30-minute periods, value is migrating higher: trade from the long side."

**Why it's good:** It's a coherent theory rather than a pattern list. It ties together profile, VWAP, volume and order flow, and maps neatly to how markets clear.

**Why it's bad / risks:** It is descriptive and partly unfalsifiable: almost any move can be narrated as "auction" behaviour after the fact. The language (acceptance, OTF, excess) can create false confidence.

**Expert notes:** Use AMT to frame scenarios and *locations*, then demand mechanical definitions ("acceptance = two consecutive 30-minute closes beyond the level") so you can test it (→ 27.49). AMT and Wyckoff (→ 7.31) are close cousins. Evidence: the auction framing is consistent with microstructure theory; specific AMT trading rules are (C).

**Related:** → 27.29 Balance & imbalance · → 27.31 Market Profile construction · → 7.20 Market profile (TPO) · → 32 Market theory, behaviour & trading wisdom

---

## 27.29 — Balance & imbalance

**Level:** 🟡 Intermediate

**What it is:**
- **Balance (bracket, range):** buyers and sellers broadly agree on value; price rotates around a centre (POC) inside a range, and value areas overlap day after day. Profiles look like a "D" or bell curve.
- **Imbalance (trend, initiative move):** one side takes control; price moves directionally to find new participants; value areas move (higher or lower) and do not overlap much. Profiles look elongated or show several separated distributions.
Markets cycle: balance → breakout (imbalance) → new balance at a different level.

**What it's used for:** Choosing a playbook: **fade the edges in balance; go with the breakout in imbalance**. Most losses come from using the wrong playbook for the current state.

**How to use it (mechanical state rules, one possible coding):**
1. Compute daily value areas (→ 27.31) on GC.
2. **Balance** if today's VA overlaps yesterday's VA by ≥ 50% of today's VA width, for at least 3 consecutive days. Define the bracket as the high and low of those days.
3. **Breakout** if price trades outside the bracket and closes a 30-minute period beyond it, **and** volume in that period ≥ 1.5× the 20-day median for that half-hour.
4. **Acceptance** (imbalance confirmed) if price stays outside for 2 more 30-minute periods, or tomorrow's value builds outside the bracket.
5. **Failure** (back to balance) if it returns inside the bracket within those periods → expect a rotation to the opposite side of the bracket (→ 27.43).
Example: GC balances between $3,540 and $3,575 for four days (POC ≈ $3,558). It breaks to $3,577.5 at 13:45 UK on strong volume and holds above $3,575 through 15:00 UK → imbalance; target = bracket height projected ($35) → about $3,610 as a rough guide, managed with a trailing stop.

**Why it's good:** A simple state model prevents the classic error of fading a trend day or chasing breakouts in a range.

**Why it's bad / risks:** Thresholds are arbitrary, and the state is only obvious in hindsight in real time. Many breakouts from balance fail (→ 7.27). Measured-move targets are rules of thumb, not evidence.

**Expert notes:** Volatility clusters (→ 26 ATR, → 31), so balance periods of compressed volatility tend to be followed by expansion. That part has good evidence (volatility clustering is one of the best-established facts in finance). The *direction* of the breakout is the hard part.

**Related:** → 27.28 AMT principles · → 27.44 Setup: IB breakout · → 7.27 Breakouts vs false breakouts · → 10.14 Range trading

---

## 27.30 — Initiative vs responsive activity & timeframes

**Level:** 🟠 Advanced

**What it is:** Dalton classifies activity by where it happens relative to **value** (usually the prior session's value area):
- **Responsive** activity: buying below value or selling above value. Traders *respond* to price moving away from value by bringing it back. Typical of balance.
- **Initiative** activity: buying above value or selling below value. Traders *initiate* a move to new prices. Typical of imbalance and trends.
He also distinguishes the **day timeframe** trader (flat by the close) from the **other timeframe (OTF)** trader: longer-term funds, hedgers and central banks whose decisions move value over days or weeks. OTF activity shows as range extension, single prints, and value migrating.

**What it's used for:** Judging who is in control and whether a move is likely to carry.

**How to use it:**
1. Mark yesterday's GC value area, e.g. VAL $3,553, VAH $3,563.
2. Classify today's activity:
   - Buying (positive delta, buy imbalances, range extension up) **below** $3,553 = responsive buying (expect rotation back up into value).
   - Selling **above** $3,563 = responsive selling.
   - Buying **above** $3,563 with range extension and value building there = initiative buying (OTF buyer present; don't short it just because it is "overbought").
   - Selling **below** $3,553 with range extension = initiative selling.
3. A strong day has initiative activity on one side and little responsive activity against it.
4. Look for OTF fingerprints: range extension beyond the initial balance (→ 27.32), single prints (→ 27.35), a close near the extreme.

**Why it's good:** Gives meaning to order flow: positive delta above value means something different from positive delta below value.

**Why it's bad / risks:** Labels depend on which value area you use (day session vs Globex; GC vs spot). OTF identity is always inferred, never seen. Easy to narrate after the fact.

**Expert notes:** For gold, OTF participants include CTAs/trend followers (→ 10.9), macro funds reacting to real yields and the dollar (→ 05), ETF creations (→ 9.11) and producer/central-bank flows. Macro news (→ 06) is often where OTF activity begins, which is why initiative activity frequently starts at 13:30 UK US data releases. Evidence rating (C).

**Related:** → 27.28 AMT principles · → 27.32 Initial balance · → 9.5 Managed money in gold · → 06 Economic calendar & event trading

---

## 27.31 — Market Profile (TPO) construction & the value-area algorithm

**Level:** 🟠 Advanced

**What it is:** **Market Profile** organises a session by **time at price**. Each 30-minute period gets a letter (A, B, C…). Every price row traded in that period gets that letter: one **TPO** (time price opportunity). Stacking the letters sideways produces a distribution. Key outputs:
- **POC (point of control):** the price with the most TPOs (the longest row). Tie-break: the one nearest the middle of the range.
- **Value area (VA):** the range around the POC containing ~70% of TPOs (about one standard deviation of a normal distribution, Steidlmayer's original rationale). Edges: **VAH** and **VAL**.
- **Initial balance, range extension, single prints, tails** (→ 27.32, 27.35).

**What it's used for:** Defining "value" for a session in a repeatable way, then trading relative to it.

**How to use it (the standard value-area algorithm, CBOT style):**
1. Count TPOs per row. Example GC day, $1 rows: 3,566:1 · 3,565:2 · 3,564:4 · 3,563:6 · 3,562:7 · **3,561:8 (POC)** · 3,560:6 · 3,559:5 · 3,558:3 · 3,557:2 · 3,556:1. Total = 45. Target = 70% × 45 = 31.5 → need ≥ 32.
2. Start at the POC (8).
3. Compare the sum of the **two rows above** (3,562 + 3,563 = 7 + 6 = 13) with the **two rows below** (3,560 + 3,559 = 6 + 5 = 11). Add the larger pair: running total 8 + 13 = 21.
4. Repeat: next two above (3,564 + 3,565 = 4 + 2 = 6) vs the same two below (11). Add below: 21 + 11 = 32 ≥ 31.5 → stop.
5. Value area = **$3,559–$3,563** (32 of 45 TPOs ≈ 71%).
6. Choose the session definition and stick to it: Globex day (23:00–22:00 UK) or day session (13:20–18:30 UK). The two give different profiles for gold.

**Why it's good:** A precise, codeable definition of value that thousands of traders use, which makes it a shared reference.

**Why it's bad / risks:** Variants exist (one row at a time vs two; TPO-based vs volume-based; row size; session times), so platforms disagree. 30-minute periods were designed for the pit era.

**Expert notes:** For nearly-24-hour gold, many traders keep two profiles: the overnight (Globex/London) and the US day session, and treat the overnight high/low (ONH/ONL) as separate references. Row size matters: $0.50–$1.00 rows suit GC at current prices. Always document your settings so your backtests match your live charts (→ 11.7).

**Related:** → 7.20 Market profile (TPO) · → 27.37 Volume profile · → 27.32 Initial balance · → 8.9 COMEX hours

---

## 27.32 — Initial balance & range extension

**Level:** 🟡 Intermediate

**What it is:** The **initial balance (IB)** is the range of the first hour of the session (the A and B periods in Market Profile). Dalton's idea: the early market is dominated by day-timeframe traders; **range extension (RE)** beyond the IB later in the day shows the other timeframe (OTF) participating. RE up = initiative buying; RE down = initiative selling; both sides = neutral day (→ 27.33).

**What it's used for:** Classifying the day early, setting breakout levels, and gauging likely range.

**How to use it:**
1. Choose a session open. For GC, the common choice is the US day session 08:20 New York (13:20 UK, so IB = 13:20–14:20 UK). Some gold traders use the London open (08:00 UK) or the Globex open instead; decide and be consistent.
2. Example: A period $3,552–$3,562, B period $3,555–$3,565 → IB = **$3,552–$3,565**, width **$13**.
3. Compare the IB width with its 20-day average (say $20): a **narrow IB** (< ~0.7× average; here $13 ÷ $20 = 0.65×) is widely believed to raise the chance of range extension and a trend day; a **wide IB** (> ~1.3×) suggests a range day. Treat those as hypotheses to test.
4. Common extension references: IB high + 0.5 × IB = $3,571.5; IB high + 1.0 × IB = $3,578.0 (and the mirror image below).
5. Watch *how* RE happens: with volume, positive delta and acceptance (→ 27.44), or a poke and fail (→ 27.43).

**Why it's good:** Simple, mechanical, and it sets a daily structure for decisions.

**Why it's bad / risks:** The IB definition is arbitrary for 24-hour gold; US data at 08:30 New York (13:30 UK) lands inside the IB and can distort it. The "narrow IB → trend day" tendency is practitioner lore unless you test it on your own data.

**Expert notes:** Some traders compute IB statistics (frequency of RE, IB width percentiles, probability of reaching 1× IB extension) by weekday and by session. Do that on 2–3+ years of GC data with your exact session definition; vendors' published statistics rarely state their methods. Evidence rating (C).

**Related:** → 27.33 Day types · → 27.44 Setup: IB breakout · → 10.18 Opening-range breakout (ORB) · → 8.6 New York session

---

## 27.33 — Day types (Dalton)

**Level:** 🟠 Advanced

**What it is:** Market Profile classifies completed sessions by shape and by how range extended from the initial balance. The main types (from Dalton's *Mind Over Markets*):
1. **Non-trend day:** narrow IB, little or no range extension, small range. Common before major news and on holidays.
2. **Normal day:** wide IB set early by a large OTF participant; range stays mostly within it (RE small).
3. **Normal variation of a normal day:** moderate IB; RE on one side, up to roughly double the IB.
4. **Trend day:** narrow IB, persistent RE in one direction, closes near the extreme, elongated thin profile, often single prints.
5. **Double-distribution trend day:** quiet first part (one distribution), then a sharp move to a second distribution separated by single prints.
6. **Neutral day:** RE on **both** sides of the IB. **Neutral-centre** closes in the middle; **neutral-extreme** closes at one extreme (stronger).

**What it's used for:** Choosing behaviour during the day: fade edges on normal/neutral-centre days, hold with trailing stops on trend days, stay small on non-trend days.

**How to use it (one possible mechanical coding; thresholds are my illustration):**
1. Let IBw = IB width, Range = session range, REup/REdn = extension beyond IB high/low.
2. Non-trend: Range < 0.6 × 20-day average range.
3. Normal: REup + REdn < 0.25 × IBw.
4. Normal variation: RE on one side between 0.25 and 1.0 × IBw.
5. Trend: RE on one side > 1.0 × IBw and close within the extreme 15% of the range, no RE on the other side.
6. Neutral: REup > 0 and REdn > 0; extreme if close within the extreme 20% of range, else centre.
7. Use the classification in **real time** probabilistically: e.g. after a narrow IB and RE up by 13:00 New York with a close-to-high pattern, a trend day is becoming likely → stop fading highs.

**Why it's good:** A shared vocabulary for how sessions behave, and a reminder that the most expensive mistake is fading a trend day.

**Why it's bad / risks:** Classification is easy after the close and hard during the day. Different authors draw the boundaries differently. Gold's 24-hour trading means some "trend days" happen overnight.

**Expert notes:** Keep a log of day types for GC for a few months, with your session definition, to learn their frequency and what early clues preceded each. I know of no independent academic study of Dalton day-type frequencies in gold. Evidence rating (C).

**Related:** → 27.32 Initial balance · → 27.36 Rotation factor · → 7.20 Market profile · → 20 Routines, checklists & SOPs

---

## 27.34 — Opening types & the open vs prior value

**Level:** 🟠 Advanced

**What it is:** Dalton describes four ways a session opens, which reveal early conviction:
1. **Open-Drive (OD):** price moves strongly in one direction from the open and never returns to the opening price. Highest conviction.
2. **Open-Test-Drive (OTD):** price first tests one direction (often a reference level), fails, then drives the other way.
3. **Open-Rejection-Reverse (ORR):** price moves one way, meets strong opposite activity, and reverses through the open, often trading back and forth.
4. **Open-Auction (OA):** price rotates around the open with no clear direction; can be *in range* (inside yesterday's range) or *out of range*.

He also ranks the **open relative to the prior day**: open within prior value (balance; expect rotation), outside value but inside the range (moderate imbalance), outside the prior range (strong imbalance, gap).

**What it's used for:** Choosing the opening playbook within the first 15–30 minutes.

**How to use it:**
1. Note the open price and its location: e.g. GC day-session open at $3,567.0 vs prior VA $3,553–$3,563 and prior high $3,571 → **outside value, inside range**.
2. Watch the first 15–30 minutes:
   - Drives up from $3,567 without revisiting it → OD up → bias long, initiative buying above value (→ 27.30).
   - Dips to $3,563 (VAH), holds with absorption (→ 27.24), then drives up → OTD up.
   - Rallies to $3,571, rejected, falls back through $3,567 and into value → ORR → watch for the "80% rule" rotation (→ 27.43).
3. Mechanical OD rule (for testing): price does not trade back to the opening price ± 2 ticks within the first 30 minutes, and the 30-minute range ≥ 0.5 × 20-day average IB.

**Why it's good:** Early-session behaviour is genuinely informative for the day's tone, and it frames the first decision clearly.

**Why it's bad / risks:** Which "open" counts for gold is ambiguous (Globex 23:00 UK, London 08:00 UK, day session 13:20 UK). US data at 13:30 UK lands 10 minutes after the day-session open and can flip the type.

**Expert notes:** For gold, many profile traders treat 13:20 UK as the open but keep the overnight high/low as references; others build the opening logic around the London open. Test which works for your data instead of picking by authority. Evidence rating (C).

**Related:** → 27.32 Initial balance · → 27.45 Setup: open outside value · → 10.18 Opening-range breakout · → 8.5 London session

---

## 27.35 — Single prints, tails/excess, poor highs & lows

**Level:** 🟠 Advanced

**What it is:**
- **Single prints:** price rows touched by only one TPO letter *inside* the profile, showing a fast, one-directional move (an area the market passed through quickly). Inside the profile they mark a **gap in value** that often acts as support/resistance or gets "filled".
- **Tail / excess:** single prints at the **extreme** of a profile (Dalton requires at least two rows) showing that price went far enough to cut off activity and was rejected strongly. Buying tail at a low; selling tail at a high. Excess suggests the auction there is **finished**.
- **Poor high / poor low:** a flat extreme where two or more periods traded the same high (or low) with no tail. Suggests weak, unfinished auction: the high was not "rejected", so it is more likely to be revisited.
- **Weak high/low** (related): an extreme with minimal excess (one single print).

**What it's used for:** Marking which extremes are solid (excess) and which are vulnerable (poor), and which gaps in value may act as levels.

**How to use it:**
1. Example: yesterday's GC profile has a buying tail from $3,541.0 to $3,543.0 (single prints, period C), then value above. Treat $3,543 as solid support; a move back through the tail would signal a big shift.
2. Yesterday's high $3,571.0 was touched in periods F, G and H with no tail → **poor high**. Expect it to be retested; don't place your long stop just above it or a short entry at it.
3. Single prints between $3,555 and $3,558 from a fast period-E rally: first test from above often finds support at the top of the singles ($3,558); a move through them may travel to the bottom ($3,555) quickly.
4. Mechanical: poor high = ≥ 2 periods with highs within 1 row of the session high and no single-print tail ≥ 2 rows at that high.

**Why it's good:** Clean, rule-based labels that put structure on old highs and lows (similar in spirit to ICT liquidity ideas, → 23.13, but derived from time at price).

**Why it's bad / risks:** Row size and session definition change everything. "Poor highs get revisited" needs a baseline: most nearby highs in a range get revisited anyway (→ 27.23).

**Expert notes:** Overnight trading in gold "fills" many single prints before the day session starts; check the Globex profile. Evidence rating (C): widely used, rarely tested independently.

**Related:** → 27.23 Finished vs unfinished auctions · → 27.31 TPO construction · → 23.13 Equal highs & equal lows · → 23.22 Liquidity void

---

## 27.36 — Rotation factor & other profile statistics

**Level:** 🔴 Expert

**What it is:** Measures from Market Profile that summarise the day's direction and balance:
- **Rotation factor (RF):** for each 30-minute period after the first, +1 if its high is higher than the previous period's high, −1 if lower, 0 if equal; the same again for lows. Sum through the day. Positive = buyers controlling the rotations; negative = sellers.
- **TPO count:** TPOs above vs below the POC (excluding the POC row and single-print tails). More TPOs below the POC than above in an up-trending day can signal selling pressure to come (lore).
- **Value-area relationship to the prior day:** higher, lower, overlapping-higher, overlapping-lower, unchanged, inside, outside. A series of higher (non-overlapping) value areas = trend.
- **Value-area width** and **range ÷ IB** ratio (how much RE).
- **Developing POC/VA:** the live, intraday value levels.

**What it's used for:** Quantifying the day's character in a way you can log and test.

**How to use it (RF example):**
| Period | High | Low | High score | Low score | Period RF |
|---|---|---|---|---|---|
| A | 3,562 | 3,552 | — | — | — |
| B | 3,565 | 3,555 | +1 | +1 | +2 |
| C | 3,564 | 3,553 | −1 | −1 | −2 |
| D | 3,568 | 3,556 | +1 | +1 | +2 |
| E | 3,570 | 3,560 | +1 | +1 | +2 |
| F | 3,569 | 3,561 | −1 | +1 | 0 |
Running RF = **+4** → buyers have controlled more rotations.
Steps: (1) compute RF live; (2) combine with value-area migration (developing VA above yesterday's VA); (3) only lean long on pullbacks when RF > 0 and value is migrating higher.

**Why it's good:** Turns "it feels bullish" into numbers you can record every day and later analyse.

**Why it's bad / risks:** RF is just a crude count of higher highs/higher lows, essentially a trend measure, and is highly correlated with the price change itself. It adds little beyond price unless you prove otherwise.

**Expert notes:** These statistics are best used as **features** in a systematic study (→ 31): log daily RF, VA relationship, IB width and day type for GC for 2+ years and test whether any predicts the next session's range or direction better than a naive benchmark. Expect most to be weak. Evidence rating (C/D for predictive claims).

**Related:** → 27.33 Day types · → 27.31 TPO construction · → 11 Backtesting & quantitative research · → 31 Advanced quant & algorithmic trading

---

## 27.37 — Volume profile: POC, value area, HVN & LVN

**Level:** 🟡 Intermediate

**What it is:** **Volume profile (volume at price, VAP, or volume by price, VbP)** is a horizontal histogram of contracts traded at each price over a period. Same vocabulary as Market Profile but weighted by **volume** rather than time:
- **VPOC:** the price with most volume.
- **Value area:** ~70% of volume around the VPOC (VAH/VAL), same algorithm as → 27.31 but on volume.
- **HVN (high-volume node):** a peak; prices where much business was done, acting as magnets or stalling zones.
- **LVN (low-volume node):** a trough; prices the market moved through quickly, acting as rejection areas or "air pockets" that price crosses fast.
Profiles can be **session**, **fixed range** (any range you pick), **visible range**, or **anchored** from an event.

**What it's used for:** Building levels from where trading actually happened, finding stop locations (beyond LVNs) and targets (HVNs, POCs).

**How to use it (value-area example on volume):**
1. GC volume by $1 row: 3,560: 200 · 3,559: 400 · 3,558: 700 · 3,557: 1,100 · 3,556: 1,600 · **3,555: 2,000 (VPOC)** · 3,554: 1,500 · 3,553: 1,000 · 3,552: 800 · 3,551: 450 · 3,550: 250. Total = 10,000 → target 7,000.
2. Start 2,000. Above pair 3,556 + 3,557 = 2,700 vs below pair 3,554 + 3,553 = 2,500 → add above → 4,700.
3. Next above pair 3,558 + 3,559 = 1,100 vs below 2,500 → add below → 7,200 ≥ 7,000. Stop.
4. VA = **$3,553–$3,559**; VPOC $3,555.
5. Trading logic: price falls from $3,570 through an LVN at $3,564–$3,566 quickly, slows at the HVN $3,555–$3,557. Plan: fade inside the HVN only with order-flow confirmation (→ 27.24); place stops beyond the next LVN, not inside the HVN.

**Why it's good:** Based on real transactions (with futures data), with objective levels.

**Why it's bad / risks:** Must use COMEX volume, not CFD ticks (→ 27.16). Profiles of different lengths give different levels and it is easy to cherry-pick the one that "worked".

**Expert notes:** Time (TPO) and volume profiles usually agree; when they don't (e.g. a big volume spike in a short time at one price, like a 13:30 UK data release), the volume POC shows where size traded, the TPO POC where the market spent time. Evidence rating (C) for profile levels as predictive; (A) that they describe where volume traded.

**Related:** → 7.19 Volume profile · → 27.38 Naked POCs & composites · → 27.31 TPO construction · → 27.11 Liquidity & sweeps

---

## 27.38 — Naked POCs, composite profiles & profile shapes

**Level:** 🟠 Advanced

**What it is:**
- **Naked (virgin) POC (nPOC/VPOC):** a prior session's POC that price has not traded at since. Lore says naked POCs act as magnets and get revisited.
- **Composite profile:** one profile built over many sessions (a week, a month, a whole balance area), showing the bigger picture of value: multi-day HVNs and LVNs.
- **Profile shapes:**
  - **D-shape / normal:** balanced, POC in the middle.
  - **P-shape:** volume concentrated at the top with a thin tail below: often short covering or buying after a rally.
  - **b-shape:** volume at the bottom with a thin tail above: often long liquidation.
  - **B / double distribution:** two separate value areas in one session (→ 27.33).
  - **Thin / elongated:** trend.

**What it's used for:** Targets (nPOCs), bigger-picture levels (composites) and reading the day's story (shapes).

**How to use it:**
1. Mark nPOCs from the last 10 sessions on GC; delete them once traded.
2. Use the nearest nPOC in the trade direction as a *target*, never as an entry signal on its own.
3. Build a composite of the current balance area (e.g. the last 4 weeks): note the composite VAH/VAL and LVNs. A break through a composite LVN tends to travel to the next HVN (lore; test it).
4. Example: composite of 20 days shows HVN $3,550–$3,560, LVN $3,575–$3,580, HVN $3,590–$3,598. Gold breaks above $3,575 on initiative buying → target the upper HVN at $3,590+; stop back inside the lower HVN.
5. Read the shape at the close: a P-shape after a downtrend may be short covering rather than new buying (be careful assuming a new uptrend).

**Why it's good:** Gives objective targets and a structural map that works across timeframes.

**Why it's bad / risks:** "nPOCs get filled" suffers from the baseline problem (nearby prices are revisited often anyway). Composite length is a free parameter that invites cherry-picking. Shape interpretations (P = short covering) are narratives.

**Expert notes:** To test nPOC magnetism, compare the revisit rate of nPOCs with that of random prices at the same distance from the current price. If they are similar, there is no special effect. I know of no published independent test for gold. Evidence rating (C).

**Related:** → 27.37 Volume profile · → 27.29 Balance & imbalance · → 7.19 Volume profile

---

## 27.39 — VWAP deep dive

**Level:** 🟡 Intermediate

**What it is:** **VWAP (volume-weighted average price)** = Σ(price × volume) ÷ Σ(volume), from a start time (usually the session open). It is the average price per contract paid by everyone since the start. **VWAP bands** are typically ±1, 2, 3 volume-weighted standard deviations around VWAP. Bar-based platforms often approximate price with the bar's typical price (H + L + C) ÷ 3; tick-based VWAP is exact.

**What it's used for:**
1. **Execution benchmark:** institutions measure their fills against VWAP; VWAP algorithms spread an order across the day in proportion to expected volume (→ 8.31).
2. **Fair-value line:** above VWAP, session buyers are on average in profit; below, sellers are.
3. **Trend filter and mean-reversion reference** intraday.

**How to use it (calculation with bands):**
1. Trades: 200 at $3,550, 500 at $3,555, 300 at $3,560. Σ(PV) = 710,000 + 1,777,500 + 1,068,000 = 3,555,500. Σ(V) = 1,000 → **VWAP = $3,555.50**.
2. Variance = Σ[V × (P − VWAP)²] ÷ ΣV = [200 × 30.25 + 500 × 0.25 + 300 × 20.25] ÷ 1,000 = (6,050 + 125 + 6,075) ÷ 1,000 = 12.25 → **σ = $3.50**.
3. Bands: ±1σ = $3,552.00 / $3,559.00; ±2σ = $3,548.50 / $3,562.50.
4. Rules of thumb (test them):
   - **Trend day:** price stays on one side; pullbacks to VWAP or the 1σ band are entries in the trend direction.
   - **Balance day:** price crosses VWAP many times; the ±2σ bands are fade zones.
   - **VWAP slope:** a flat VWAP + many crosses = balance; a steep VWAP = imbalance.
5. Choose the session start deliberately for gold: Globex 23:00 UK, London 08:00 UK or US day session 13:20 UK. Each gives a different VWAP; many gold traders watch the Globex and the US-session VWAPs together.

**Why it's good:** Grounded in how large orders are actually executed and judged, so it is a widely watched, meaningful reference.

**Why it's bad / risks:** VWAP itself predicts nothing; it is an average. Band rules assume a stable distribution, but intraday volatility shifts (news). On CFD charts, VWAP uses tick counts (→ 27.16).

**Expert notes:** VWAP as an execution benchmark has a long academic and industry history (e.g. Berkowitz, Logue & Noser, 1988), and VWAP algorithms are standard (A for "widely used benchmark"). Evidence that VWAP crossings or band touches give a trading edge after costs is thin (C). VWAP tends to act as a "magnet" on quiet days partly because execution algorithms trade near it.

**Related:** → 7.17 VWAP & anchored VWAP · → 27.40 Anchored VWAP · → 8.31 How big players execute · → 26 Indicator encyclopedia

---

## 27.40 — Anchored VWAP

**Level:** 🟠 Advanced

**What it is:** **Anchored VWAP (AVWAP)** starts the VWAP calculation at a chosen bar instead of the session open. Brian Shannon popularised it for traders (see his book *Maximum Trading Gains with Anchored VWAP*, 2023). The anchor should be an event that changed participants' behaviour, so the AVWAP shows the average price of everyone who has traded since that event.

**What it's used for:** Seeing whether buyers or sellers since a key event are in profit, and finding dynamic support/resistance that reflects real cost bases.

**How to use it:**
1. Gold anchors that make sense: the record high (28 January 2026), the 30 January 2026 crash bar, major lows of the 2026 decline (→ 15.23), FOMC decisions, CPI and NFP releases (→ 06), the first bar of the year/quarter/month, and the start of a new front-month contract.
2. Read it:
   - Price above an AVWAP from a major low: the average buyer since that low is in profit → pullbacks to it often attract buying (lore; test).
   - Price below an AVWAP from a major high: everyone who bought since the high is, on average, losing → rallies to it may meet selling from relieved holders.
   - **Pinch:** AVWAPs from a high and a low converging → compression and a likely expansion.
3. Example (illustrative numbers): after a CPI-driven sell-off low at $3,520, the AVWAP from that low sits at $3,541 three days later; price pulls back from $3,566 to $3,542 and shows absorption (→ 27.24) → long, stop $3,535, first target $3,566.
4. Data: use GC volume. For multi-month anchors on futures, use a **back-adjusted continuous** contract or spot-equivalent pricing, otherwise roll gaps corrupt the calculation (→ 18.13).

**Why it's good:** Ties levels to real events and real average costs; flexible across timeframes.

**Why it's bad / risks:** Anchor choice is subjective, and hindsight makes the "right" anchor obvious. Many AVWAPs on one chart turn into "there's always a line nearby".

**Expert notes:** Decide anchors by a written rule (e.g. "every FOMC day and every 20-day swing high/low") and test those, rather than picking anchors after the fact. Little academic research tests AVWAP as a signal. Evidence rating (C).

**Related:** → 27.39 VWAP deep dive · → 7.17 VWAP & anchored VWAP · → 15.23 2026 record & bear market · → 18.13 Continuous futures & roll adjustment

---

## 27.41 — Setup: absorption reversal

**Level:** 🟠 Advanced

**What it is:** A fully mechanical version of "heavy selling into a key level fails to push price lower, so go long" (and the mirror image for shorts). It combines a pre-defined level (auction context) with absorption (order flow) and a confirmation bar.

**What it's used for:** Entering reversals at levels with small, clearly defined risk. Evidence rating (C): it is codeable and testable, but there are no independent published results for gold.

**How to use it (long version; invert for shorts):**
1. **Level list (made before the session):** prior day VAL/VAH/POC, prior day high/low, overnight high/low, weekly high/low, nPOCs, session VWAP ±2σ. Only trade within 2 ticks of one of these.
2. **Time filter:** 08:00–11:00 UK or 13:20–17:00 UK; no new entries from 2 minutes before to 5 minutes after tier-1 US data (→ 06).
3. **Regime filter:** skip longs if the day is already a confirmed down trend day (→ 27.33: range extension down > 1 × IB and price below VWAP −1σ for the last hour).
4. **Absorption trigger** (→ 27.24): in 60 seconds, bid volume within 2 ticks of the level ≥ 3× the hour-of-day median, low no more than 1 tick below the level, window delta ≤ −20% of window volume.
5. **Confirmation:** a 1-minute bar closes ≥ 2 ticks above the level with positive delta. Entry: buy stop 1 tick above that bar's high.
6. **Stop:** absorption low − max(2 ticks, 0.3 × ATR(14) on 5-minute bars).
7. **Targets:** T1 = session VWAP or POC (take 50%, move the stop to breakeven); T2 = the opposite value-area edge. **Time stop:** exit if T1 isn't reached in 30 minutes. Skip the trade if the distance to T1 < 1.5R.
8. **Sizing** (→ 12.5): risk 0.5% of the account.

**Worked example:** Weekly low $3,520.0. At 14:40 UK, 1,100 GC hit the bid at $3,519.9–3,520.1 in 60 seconds (hour median 300); low $3,519.9. The next 1-minute bar closes at $3,521.2 (high $3,521.4) with delta +180. Entry $3,521.5. ATR(14, 5-min) = $3.00 → 0.3 × 3.00 = $0.90 → stop $3,519.9 − 0.90 = **$3,519.0**. Risk = $2.50/oz. T1 = VWAP $3,527.5 (+$6.00 = 2.4R); T2 = prior VAH $3,534.0 (+$12.50 = 5R). Account £10,000, risk 0.5% = £50 ≈ $65 (assuming $1.30/£). Risk per MGC = $2.50 × 10 = $25 → **2 MGC** ($50 at risk).

**Why it's good:** Every element is defined, so you can backtest it on tick data, then forward-test it on replay and live in small size.

**Why it's bad / risks:** Absorption often precedes a break of the level, and the confirmation step costs entry price. Win rate may be low. Costs on MGC (≈ $1 per tick plus commission) matter for 2.5-point risks (→ 4.16).

**Expert notes:** Test the effect of each filter separately and record the baseline: how does "buy at the level with the same stop/target but without absorption" perform? If the absorption filter doesn't beat that baseline out of sample, it's decoration (→ 11.10).

**Related:** → 27.24 Absorption · → 27.37 Volume profile · → 12.5 Position-size formula · → 11 Backtesting & quantitative research

---

## 27.42 — Setup: delta divergence & exhaustion at extremes

**Level:** 🟠 Advanced

**What it is:** A fade of a push into a reference level when the push shows **weak aggression** (delta divergence, → 27.20) or **dried-up aggression** (exhaustion, → 27.25). Best suited to balance days.

**What it's used for:** Shorting the top (or buying the bottom) of a range with a stop just beyond the extreme.

**How to use it (short version):**
1. **Context:** balance conditions (→ 27.29): today's developing VA overlaps yesterday's; IB not narrow; no trend-day signs.
2. **Level:** prior VAH, prior high, upper VWAP 2σ band, or a composite LVN/HVN edge.
3. **Signal A (divergence):** new swing high ≥ 2 ticks above the prior swing high, with session CVD lower than at the prior swing high.
4. **Signal B (exhaustion):** top 3 footprint rows of the high bar have ≤ 10% of the bar's average volume per row.
5. Require A **or** B at the level, then a 5-minute close below the low of the bar that made the high. Enter on that close.
6. Stop: 2 ticks above the high. Target: session VWAP or the developing POC. Time stop: 45 minutes.

**Worked example:** Prior VAH $3,563.0; VWAP +2σ $3,564.0. GC pokes to $3,564.6 (prior swing high $3,563.9 with CVD +1,400; now CVD +1,050 → divergence). The high bar's low is $3,563.4; the next 5-minute bar closes at $3,563.3 → short $3,563.3. Stop $3,564.6 + $0.20 = $3,564.8 → risk $1.50. Target developing POC $3,558.0 → reward $5.30 ≈ **3.5R**. On 1 MGC: risk $15, target $53.

**Why it's good:** Clear invalidation, good reward:risk when the context really is balance.

**Why it's bad / risks:** Fails badly on trend days and on news-driven initiative moves; you are standing in front of the breakout. Delta divergences can repeat several times as price grinds higher.

**Expert notes:** The most important filter is the day type, not the footprint detail. Log every signal, including the ones you skip, so you can measure the effect of the context filter. Evidence rating (C).

**Related:** → 27.20 Delta divergence · → 27.25 Exhaustion · → 27.29 Balance & imbalance · → 10.13 Mean reversion

---

## 27.43 — Setup: failed auction & the "80% rule"

**Level:** 🟠 Advanced

**What it is:** A **failed auction** is when price moves beyond a reference (prior high/low, value-area edge, balance bracket, IB extreme) looking for new business, finds no acceptance, and returns. AMT says the failed probe tends to send price to the **other side** of the area it came from. The best-known version is Dalton's **"80% rule"**: if the market opens outside the prior day's value area and then trades back into it and is accepted (commonly defined as two consecutive 30-minute TPO periods inside value), there is a high probability of it traversing to the other side of value. The "80%" is practitioner lore; practitioner tests reported online vary with the definition used, and I found no independent figure for gold.

**What it's used for:** Fading failed breakouts with a target at the opposite value edge.

**How to use it (mechanical):**
1. **Probe:** price trades ≥ 5 ticks beyond the reference (e.g. below prior VAL).
2. **Failure:** within the next two 30-minute periods, two consecutive 30-minute closes back inside the value area.
3. **Entry:** at the close of the second period, or on the first pullback to the value edge.
4. **Stop:** beyond the probe's extreme + 2 ticks.
5. **Target:** opposite value edge (here VAH); partial at POC.

**Worked example:** Prior GC value area $3,553–$3,563 (POC $3,558). The day session opens at $3,548.0 (below value), probes to a low of $3,546.8, then the A period closes at $3,554.0 and B at $3,554.6 (both inside value).
- Entry at the B close $3,554.5, stop $3,546.6 → risk **$7.90**; target VAH $3,563.0 → reward $8.50 → only **1.1R**.
- Pullback entry at VAL $3,553.5 → risk $6.90, reward $9.50 → **1.4R**, but it may not fill.
Lesson: the 80% rule often has poor reward:risk because the stop sits beyond a probe that was already far away. Profitability depends on the true hit rate, which you must measure.

**Why it's good:** Clean logic (failed search for business → return to value) and a clear target.

**Why it's bad / risks:** The headline 80% is unverified folklore; the hit rate depends heavily on the exact definitions. Stops are often wide in dollars on gold. News can turn a failed auction into a successful one in seconds.

**Expert notes:** Test variants: one-period vs two-period acceptance; Globex vs day-session value; GC only in liquid hours. Compare the hit rate with the baseline chance of reaching the opposite VA edge from the same entry price on any day. This is the same event the ICT world calls a liquidity sweep and the price-action world a false breakout (→ 23.16, → 7.27). Evidence rating (C).

**Related:** → 27.28 AMT principles · → 27.26 Trapped traders · → 7.19 Volume profile · → 23.16 Liquidity sweeps

---

## 27.44 — Setup: initial-balance breakout

**Level:** 🟠 Advanced

**What it is:** Trade range extension beyond the initial balance (→ 27.32) in the direction of the break, aiming to catch trend or normal-variation days. It is a profile-based relative of the **opening-range breakout (ORB)** (→ 10.18).

**What it's used for:** Joining initiative activity early, when a narrow IB suggests the day's range is not yet set.

**How to use it (long version):**
1. **IB:** 13:20–14:20 UK on GC (or your chosen session; be consistent).
2. **Filter:** IB width < 0.8 × its 20-day average (narrow IB); open not deep inside yesterday's value (avoid obvious balance days).
3. **Entry:** buy stop at IB high + 2 ticks, valid until 16:30 UK.
4. **Confirmation option (test both):** (a) enter on the touch; (b) enter only after a 15-minute close above the IB high with positive bar delta and a buy imbalance stack (→ 27.22).
5. **Stop:** IB midpoint.
6. **Target:** IB high + 1 × IB width; or trail behind session VWAP −1σ; flat by 18:30 UK (end of day session).

**Worked example:** IB $3,552.0–$3,565.0 (width $13; 20-day average $20 → 0.65×, passes). Entry $3,565.2. Stop at IB midpoint $3,558.5 → risk $6.70. Target $3,565.0 + $13.0 = $3,578.0 → reward $12.80 → **1.9R**. On 1 MGC: risk $67, target $128.

**Why it's good:** Simple, mechanical, and aligned with the evidence that intraday volatility clusters; when range extension happens, it can run.

**Why it's bad / risks:** Many breakouts fail and reverse (→ 27.43), especially in balance regimes and in thin afternoon hours. Data releases at 13:30 UK fall inside the IB and distort it. Stops at the IB midpoint are wide.

**Expert notes:** Breakout systems in general tend to have low win rates and rely on occasional large winners, so judge them on expectancy and drawdown, not win rate (→ 11.23). For ORBs, a 2023 SSRN working paper by Zarattini and Aziz reported positive results for a 5-minute ORB on US "stocks in play". That is not peer-reviewed and not evidence for gold. Rating (B/C): plausible, needs your own GC test.

**Related:** → 27.32 Initial balance · → 10.18 Opening-range breakout · → 27.29 Balance & imbalance · → 11.23 Trade metrics

---

## 27.45 — Setup: open outside value & VWAP trend continuation

**Level:** 🟠 Advanced

**What it is:** When gold opens outside the prior day's value area and that new price area is **accepted**, AMT says value is migrating: trade **with** it, using VWAP as the dynamic reference for pullback entries.

**What it's used for:** Catching trend and normal-variation days from the right side, instead of fading them.

**How to use it (long version):**
1. **Open location:** day-session open above the prior VAH.
2. **Acceptance:** the first two 30-minute periods both close above the prior VAH, and no 30-minute close inside value.
3. **VWAP filter:** price above session VWAP and VWAP rising (VWAP now > VWAP 30 minutes ago).
4. **Entry:** first pullback to whichever is higher, session VWAP or the prior VAH, with a 1-minute close back up and delta turning positive (or absorption, → 27.24).
5. **Stop:** below the prior VAH by max(5 ticks, 0.3 × ATR(14, 5-min)), or below the pullback low if lower.
6. **Exits:** 50% at prior VAH + 1.5 × prior VA width; trail the rest below VWAP −1σ (on a 5-minute close); flat by 18:30 UK.

**Worked example:** Prior VA $3,553–$3,563 (width $10). Open $3,568.0. Periods A and B close at $3,569.5 and $3,571.0. At 14:50 UK, price pulls back to $3,567.6 where VWAP sits at $3,567.5 and rising; the next 1-minute bar closes at $3,568.0 with delta +90 → long $3,568.0. ATR(14, 5-min) $3.00 → buffer $0.90 → stop $3,563.0 − 0.90 = $3,562.1 → risk **$5.90**. First target $3,563.0 + 1.5 × $10 = $3,578.0 → reward $10.00 → **1.7R**; trail the rest.

**Why it's good:** Puts you on the side of the other-timeframe participant (→ 27.30), avoids the costliest error (fading a trend day), and uses widely watched references.

**Why it's bad / risks:** Acceptance is confirmed late, so the entry is worse; on reversal days you'll be stopped out after the best of the move. In thin holiday sessions, "acceptance" means little.

**Expert notes:** This and the 80% rule (→ 27.43) are mirror images: one says "accepted outside value → continue", the other "rejected outside value → return". Testing them together on the same GC data, with the same definitions, tells you which tendency dominates in gold during your sample. Evidence rating (C).

**Related:** → 27.34 Opening types · → 27.39 VWAP deep dive · → 27.30 Initiative vs responsive · → 10.8 Trend following

---

## 27.46 — Order-flow platforms: Sierra Chart, ATAS, Bookmap, Quantower, NinjaTrader & others ⏳

**Level:** 🟡 Intermediate

**What it is:** The software that turns raw futures data into DOMs, footprints, profiles and heatmaps. All prices below are **as of December 2026**, from vendor pages or third-party listings, and several sources disagreed. Always check the vendor's own pricing page. Prices are in USD, before any UK VAT, and **exclude exchange data fees** (→ 27.48).

| Platform | Known for | Pricing (⏳ Dec 2026) |
|---|---|---|
| **Sierra Chart** | Speed, low cost, Numbers Bars (footprint), TPO, volume by price, historical depth, C++ (ACSIL) for custom studies; own Denali data feed and Teton routing | Package 5 ~$36/month (Sierra's own data/trading services only, no Denali); Package 11 ~$46/month (supports Denali); Package 12 ~$56/month |
| **ATAS** | Footprint (cluster) charts, Smart DOM, Smart Tape, big-trade and iceberg-style tools, C# API | Free tier; paid tiers reported at roughly $25–$90/month after a 2025 restructure (third-party figures conflict) |
| **Bookmap** | Liquidity heatmap, volume bubbles, MBO add-ons | Digital free (delayed futures, real-time crypto); Global $49/month; Global Plus $99/month; Global Premium $199/month; lifetime options; CME data extra (third-party listing: from ~$34/month per exchange via Bookmap's own data) |
| **Quantower** | Multi-broker platform; footprint, DOM Surface, TPO, volume analysis | Free tier; All-in-One ~$70/month; lifetime reported at $990–$1,690 (sources conflict). Optimus Futures gives a Quantower-based "Optimus Flow" to its clients |
| **NinjaTrader** | Popular retail futures platform and broker; Order Flow+ (volumetric/footprint bars, volume profile, order-flow VWAP, cumulative delta); NinjaScript (C#) | Free / Monthly $99 / Lifetime $1,499; Order Flow+ included with Lifetime. NinjaTrader was acquired by Kraken in 2025. UK client eligibility: check directly |
| **Others** | TradingView (volume footprint and TPO charts on paid plans; real-time COMEX data is a paid add-on), MotiveWave, Jigsaw Trading (DOM/tape tools), Investor/RT, CQG Desktop and TT (professional), IBKR TWS (DOM, no native footprint) | Varies |

**What it's used for:** Choosing a toolset that matches your budget, data feed and style.

**How to use it:**
1. Start with a free tier or trial and **delayed or replay data** to learn the displays.
2. Check that the platform supports your broker/feed (Rithmic, CQG, Denali, dxFeed, IBKR) and COMEX GC/MGC.
3. Check historical **tick** data download: you need months of tick history with aggressor side for testing.
4. Test the replay function; practise there before paying for live data.
5. Pick one platform and learn it deeply; switching often wastes months.

**Why it's good:** Today's retail platforms offer tools that were institution-only 15 years ago, often at modest monthly cost.

**Why it's bad / risks:** Software subscriptions plus data are a fixed cost that small accounts struggle to cover (→ 27.48). Marketing implies the tool gives you an edge; it doesn't (→ 18.1).

**Expert notes:** Sierra Chart is widely regarded as the cost-efficient workhorse; Bookmap is the specialist heatmap; ATAS and Quantower are footprint-centric all-rounders; NinjaTrader is popular because platform and brokerage come together. Your choice matters much less than your process.

**Related:** → 18.1 The tool trap · → 18.4 Broker platforms & other charting software · → 27.47 Data feeds · → 27.48 UK costs

---

## 27.47 — Data feeds: Rithmic, CQG, Denali, dxFeed, IBKR & MBO ⏳

**Level:** 🟡 Intermediate

**What it is:** A **data feed** carries CME market data from the exchange to your platform. Three separate layers, often charged separately: (1) the **exchange licence fee** (CME, → 27.48); (2) the **feed/gateway** (Rithmic, CQG, Denali, dxFeed…), usually billed via your broker; (3) the **platform** (→ 27.46).

| Feed | Notes (⏳ Dec 2026) |
|---|---|
| **Rithmic** | Unfiltered tick-by-tick CME data with aggressor side; widely used by order-flow traders and prop firms; several platforms offer MBO data through it. Example broker fees: ~$25/month connection + ~$0.10/contract routing (AMP, Ironbeam). One prop firm announced a $45/month per-account Rithmic data charge from early 2026, citing CME policy (not confirmed from a CME source) |
| **CQG** | Long-established institutional feed and platform. Example broker fees: ~$10/month connection + ~$0.10/contract routing (Ironbeam); some brokers charge more (e.g. $25/month CQG Desktop plus per-contract fees at StoneX) |
| **Denali** | Sierra Chart's own exchange feed (Package 11+), with Teton order routing |
| **dxFeed** | Data vendor used by several platforms and prop-firm set-ups |
| **IBKR** | Good for execution and general charting, but its standard real-time data is sampled/aggregated rather than every tick, so delta and footprints built on it are approximate. A limited tick-by-tick API exists |
| **Research data** | CME DataMine (official historical data incl. MBO) and vendors such as Databento (usage-based CME MBP/MBO history) |

**What it's used for:** Making sure delta, footprints, icebergs and profiles are built from complete, correctly classified trades.

**How to use it (checklist):**
1. **Unfiltered, tick-by-tick** trades with the exchange **aggressor flag**.
2. **Depth:** 10-level MBP minimum; **MBO** if you want iceberg/queue tools.
3. **Timestamps:** exchange timestamps preserved.
4. **History:** downloadable tick history (months, ideally years) for backtesting.
5. **Cost and status:** non-professional status available to you (→ 27.48)?
6. **Compatibility:** your platform + broker + feed combination supported for UK residents.

**Why it's good:** A clean feed makes CME order-flow analysis exact rather than estimated.

**Why it's bad / risks:** Feed choice is tied to your broker. Fee structures change often. Different feeds can produce slightly different footprints and delta for the same period (aggregation, implied trades, session settings).

**Expert notes:** For research, buy clean historical data once (DataMine, Databento) rather than relying on platform downloads, and keep raw files (→ 18.31). For gold, GC is the main liquidity pool, MGC trades much less, and order flow on MGC is often just arbitrage following GC. Read GC even if you trade MGC or a CFD.

**Related:** → 27.46 Platforms · → 27.48 UK costs · → 18.12 Paid & professional data vendors · → 18.31 Storing data

---

## 27.48 — What order-flow data costs a UK trader ⏳

**Level:** 🔵 Beginner

**What it is:** The full monthly cost of doing order flow on gold futures from the UK. Components:
1. **CME exchange data fees** (non-professional, per month, per user). From CME's published fee lists: June 2026: top of book $1.55 per exchange ($4.65 for the four-exchange bundle), depth $12.10 per exchange ($36.50 bundle). From January 2027: $1.60 ($4.80) and $12.50 ($37.75). Gold needs only **COMEX**. (A December 2026 list snippet showed a different depth figure of $5.90; I could not confirm it, so check CME's current list.) Brokers resell with markups: e.g. AMP lists $5 top-of-book and $17 depth per exchange for non-pros.
2. **Professional fees** are far higher: $139.20 per exchange per month in the 2027 list.
3. **Feed/connection** (→ 27.47): ~$10–$25/month plus routing per contract.
4. **Platform** (→ 27.46): $0–$99/month, or a lifetime licence.
5. **Commissions** per contract (→ 4.16).
6. **UK VAT**: overseas suppliers of digital services to UK consumers are generally required to charge 20% UK VAT.
7. **FX**: GBP card payments in USD may carry conversion fees (→ 4.18).

**Non-professional vs professional:** Non-pro is for individuals trading their own money. Under CME's market-data licence update published 1 December 2026 (new definition effective **1 March 2027**; distributors must report under it by 1 July 2027), funded prop traders on profit splits and accounts held through companies (e.g. a UK Ltd) are treated as **professional**. If you plan to trade via a prop firm or a company, check how your data will be classed (→ 33).

**How to use it (example budgets, assuming $1.30 = £1, excluding commissions):**
1. **Learning:** free tiers, delayed data, replay: **£0**.
2. **Lean real-time:** Sierra Chart Package 11 ($46) + COMEX depth (~$12.50) ≈ $58.50 ≈ **£45/month** (≈ £54 if 20% VAT applies).
3. **Heatmap:** Bookmap Global ($49) + CME data (~$34) ≈ $83 ≈ **£64/month**.
4. **Full footprint stack:** ATAS mid tier (~$70) + Rithmic connection ($25) + COMEX depth via broker (~$17) ≈ $112 ≈ **£86/month ≈ £1,030/year**.
5. **Hurdle check:** £1,030 a year on a £5,000 account = **20.6%** of capital you must earn back before you're in profit. On £50,000 it's 2.1%.

**Why it's good (to know):** Seeing the real cost stops you paying for tools your account size can't support.

**Why it's bad / risks:** Costs creep (add-ons, extra exchanges, professional reclassification). Data fees are charged monthly whether you trade or not.

**Expert notes:** For individuals paying Capital Gains Tax on futures, data and software subscriptions are generally **not** allowable deductions (allowable costs are mainly those of buying and selling the asset); spread-bet profits are usually tax-free anyway (→ 17). Get advice if you think your trading could be a trade for income-tax purposes. Fee lists change at least yearly, usually in January.

**Related:** → 4.16 Futures commissions, exchange & data fees · → 4.32 How costs kill short-term strategies · → 17 UK tax & law · → 33 Prop firms, funded accounts & trading as a business

---

## 27.49 — Honest evidence: what is proven, what is lore

**Level:** 🔴 Expert

**What it is:** A sorting of order-flow and auction ideas by evidence, using the vault's scale: (A) strong independent evidence, (B) some/mixed, (C) widely used but little evidence, (D) myth/unfalsifiable.

**(A) Strong evidence**
- Order flow moves prices at short horizons: OFI explains much of short-interval price change (Cont, Kukanov & Stoikov, 2014); queue imbalance predicts the next mid-price move (Gould & Bonart, 2016). These edges last seconds and belong to fast, low-cost firms.
- Market impact is concave (roughly square-root) in order size (Tóth et al., 2011; Bouchaud et al., 2018).
- Trading volume and absolute price changes are positively related (Karpoff's 1987 survey); volatility clusters.
- VWAP is a standard institutional execution benchmark.
- Most retail day traders lose: in Brazil's mini-index futures, Chague, De-Losso & Giovannetti found that of individuals who day-traded for 300+ days, about 97% lost money and only about 1.1% earned more than the minimum wage. In Taiwan, Barber, Lee, Liu & Odean found fewer than 1% of day traders were predictably profitable net of fees.

**(B) Mixed**
- Flow-toxicity measures such as VPIN (Easley, López de Prado & O'Hara, 2012) were challenged by Andersen & Bondarenko (2014), who disputed their predictive claims around the 2010 flash crash.
- VWAP "magnet" behaviour on quiet days: plausible given execution algorithms, rarely quantified publicly.
- Breakouts after volatility compression: volatility expansion is well documented; direction is not.

**(C) Widely used, little independent evidence**
Footprint imbalances and stacks, absorption and exhaustion rules, delta divergence, unfinished auctions, Dalton day types and IB statistics, the 80% rule, naked POC magnets, heatmap reading, tape-reading patterns.

**(D) Myth / unfalsifiable**
"Order flow shows you what institutions will do next"; "a big bid wall means support"; "order flow never lags, so it can't fail"; any claim checked only with hindsight screenshots.

**How to use it (testing order-flow ideas):**
1. Get tick data with aggressor flags (and MBO if needed) for 2+ years of GC (→ 27.47).
2. Write the rule mechanically (as in 27.41–27.45).
3. Define a **baseline** (same level, same stop and target, without the order-flow filter; or random levels at similar distances).
4. Include costs: commission + at least 1 tick slippage per side on market/stop orders; realistic limit-order fill rules (→ 11.19).
5. Split in-sample/out-of-sample, count trades (aim for hundreds), and check results by year and session (→ 11.13, 11.24).
6. For discretionary skills, use **replay** with a journal; score your decisions blind to the outcome where possible.

**Why it's good:** Keeps you from paying for tools and courses on the strength of anecdotes.

**Why it's bad / risks:** Honest testing is expensive (data, time, coding) and often ends with "no edge", which is emotionally hard but valuable.

**Expert notes:** The most defensible retail use of order flow is **execution quality and risk placement** at levels chosen by a separately tested method. "I entered 3 ticks better and with a stop half as wide" is a real, measurable benefit even when the signal itself has no edge.

**Related:** → 11 Backtesting & quantitative research · → 22 Edges: who makes money & realistic expectations · → 31 Advanced quant & algorithmic trading · → 7.34 Academic evidence on TA

---

## 27.50 — Putting it together: an order-flow routine for gold

**Level:** 🟠 Advanced

**What it is:** A daily routine that combines auction context (where), order flow (when) and risk rules (how much) for a UK gold trader using COMEX data, whether executing in GC/MGC or an XAU/USD CFD/spread bet.

**What it's used for:** Turning the 49 topics above into a repeatable process you can journal and review.

**How to use it:**
1. **Pre-session (07:30 UK and again ~13:00 UK):**
   - Check the calendar for US data, Fed speakers and holidays (→ 06).
   - Mark on GC: prior day VAH/VAL/POC, prior high/low, overnight high/low, nPOCs (last 10 sessions), weekly high/low, composite profile HVN/LVN, Globex and day-session VWAPs, any AVWAP anchors (→ 27.31–27.40).
   - If executing on a CFD: measure today's basis and convert levels (→ 27.17).
   - Classify the regime: balance or imbalance? (→ 27.29). Write two or three if-then scenarios.
2. **Opening (08:00 UK London; 13:20 UK day session):** classify the open type and location versus value (→ 27.34); note IB width at 14:20 UK (→ 27.32).
3. **In session:**
   - Only watch order flow within 2 ticks of a marked level.
   - Allowed setups: absorption reversal, divergence/exhaustion fade (balance days only), failed auction, IB breakout, value-migration continuation (→ 27.41–27.45).
   - Use your written triggers, stops, targets and sizing (0.25–0.5% risk while learning; → 12.4).
   - Stand aside from 2 minutes before to 5 minutes after tier-1 data unless you have a tested news plan.
   - Daily loss limit: e.g. 2R; stop for the day when hit (→ 12.20).
4. **Post-session (after 18:30 UK):** log day type, rotation factor, IB width, value relationship, each setup seen (taken or not), screenshots of the footprint at entry, and the outcome in R (→ 27.36).
5. **Weekly:** review statistics by setup, session and day type. Drop setups that do not beat their baseline after 50–100 instances.

**Why it's good:** Context first, order flow second, risk always: that order of priorities is what separates disciplined order-flow traders from screen-watchers.

**Why it's bad / risks:** It takes time, it is mentally tiring, and it costs money for data. Over-monitoring leads to overtrading (→ 13).

**Expert notes:** Start with **one** setup and **one** session (for most UK gold traders, 13:20–16:30 UK when COMEX is busiest). Add more only once you have data. Expect a learning period of months on replay and in tiny size before you know whether you have any edge (→ 22).

**Related:** → 20 Routines, checklists & SOPs · → 12 Risk management & position sizing · → 13 Trading psychology & discipline · → 22 Edges: who makes money & realistic expectations
