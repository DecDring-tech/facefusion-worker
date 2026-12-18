# 08 — Sessions, Liquidity & Market Microstructure

> Market microstructure is the plumbing of trading: when gold trades, who provides prices, how orders become fills, why spreads widen and stops slip, and how prices can be distorted by thin liquidity, errors or manipulation. This section walks through the 24-hour gold day in UK time (Asia/Shanghai, London, New York), the LBMA auctions and COMEX settlement, futures rolls, weekends and holidays, every common order type, how your broker actually prices you, flash crashes and spoofing cases, how the big players execute, and a practical set of execution rules for UK retail traders.
> **Not financial advice.** Execution costs and bad timing (trading thin hours, holding through gaps, using stops that slip) quietly destroy many retail gold accounts that had a reasonable idea. Know exactly how your orders are filled before you risk real money.

**Contents**
8.1 Why microstructure matters · 8.2 The 24-hour gold cycle · 8.3 UK times & daylight-saving mismatches · 8.4 The Asian session & Shanghai · 8.5 The London session · 8.6 The New York session · 8.7 Typical volatility by hour · 8.8 The LBMA Gold Price auctions · 8.9 COMEX hours, the daily break & settlement · 8.10 Futures months, roll periods & first notice day · 8.11 Options expiry & strike effects · 8.12 Month-end, quarter-end & rebalancing flows · 8.13 Weekend gaps & the Sunday open · 8.14 Holidays & thin liquidity · 8.15 Spreads by time of day · 8.16 Bid, ask, spread & depth basics · 8.17 Market & limit orders · 8.18 Stop & stop-limit orders · 8.19 OCO, brackets, trailing stops & time-in-force · 8.20 How orders actually fill · 8.21 Slippage · 8.22 Stop runs & liquidity sweeps · 8.23 Order book depth, market makers & HFT · 8.24 CFD broker pricing: B-book, A-book, hybrid · 8.25 Last look, requotes & best execution · 8.26 Latency, platforms & VPS · 8.27 Flash crashes & fat fingers · 8.28 Circuit breakers & price limits · 8.29 Spoofing & layering (with enforcement cases) · 8.30 Other manipulation & market abuse · 8.31 How big players execute · 8.32 EFP & the London–New York spread · 8.33 Practical execution rules for retail

---

## 8.1 — Why microstructure matters

**Level:** 🟢 Zero

**What it is:** *Microstructure* means the mechanics of how trades happen: trading hours, who quotes prices, the **spread** (gap between buy and sell prices), order types, how orders are matched, and what happens when liquidity disappears. *Liquidity* means how easily you can trade a size without moving the price much.

**What it's used for:** Reducing the hidden costs of trading and avoiding avoidable disasters (stops filled far away, trades opened at 22:00 with a huge spread, positions caught by a weekend gap).

**How to use it:**
1. Know your all-in cost per round trip: spread + commission + slippage + overnight financing.
2. Example: a CFD with a $0.35 spread, 10 oz position, one round trip = $3.50. If you make 200 such trades a year, that's $700 in spread alone, before slippage or financing. On a $5,000 account that's 14% a year you must earn just to break even.
3. Trade when liquidity is best for your style (→ 8.7, 8.15) and avoid known danger windows (→ 8.13, 8.14).
4. Choose order types deliberately (→ 8.17–8.19).

**Why it's good:** Execution improvements are among the few "edges" fully under your control.

**Why it's bad / risks:** Ignored, these costs turn a breakeven strategy into a steady loser, especially for short-term traders.

**Expert notes:** For high-frequency and intraday strategies, execution quality often matters more than the signal. Professional desks measure **implementation shortfall** (the difference between the price when they decided to trade and their average fill) on every order. Retail traders can do the same in a journal: record intended price vs fill.

**Related:** → 04 Brokers & costs · → 8.33 Execution rules · → 12 Risk management

---

## 8.2 — The 24-hour gold cycle

**Level:** 🟢 Zero

**What it is:** Gold trades around the clock on weekdays because it's traded in many centres:
- **Asia:** Sydney, Tokyo, Singapore, Hong Kong, and mainland China via the **Shanghai Gold Exchange (SGE)** and **Shanghai Futures Exchange (SHFE)**; Indian demand via MCX.
- **London:** the centre of the OTC (over-the-counter) spot market, where the LBMA Gold Price auctions happen.
- **New York:** COMEX futures (CME Group), the most-traded gold futures contract, plus US ETFs like GLD and IAU.
CME Globex electronic trading for COMEX gold runs nearly 24 hours, Sunday evening to Friday afternoon (New York time), with a daily one-hour break.

**What it's used for:** Knowing who's active at any moment explains why gold is quiet at some hours and wild at others.

**How to use it (UK time, typical winter/GMT schedule; see 8.3 for summer):**
1. **~23:00 Sun–Thu:** CME Globex reopens after its daily break; early Asia (Sydney, then Tokyo from ~00:00).
2. **~01:00:** SGE day session opens (09:00 Beijing). Chinese demand and the yuan can move gold.
3. **~07:00–08:00:** European/London traders arrive; liquidity jumps.
4. **10:30:** LBMA Gold Price AM auction.
5. **13:30:** major US data releases (08:30 New York).
6. **13:20–18:30:** the core COMEX hours; 14:30 US stock market opens.
7. **15:00:** LBMA Gold Price PM auction.
8. **18:30:** COMEX settlement window (13:30 New York).
9. **19:00:** FOMC decisions (14:00 New York) on meeting days.
10. **22:00–23:00:** CME daily break; thinnest liquidity; CFD rollover and wide spreads.

**Why it's good:** Lets you plan when to trade and when to stay away.

**Why it's bad / risks:** 24-hour access tempts traders to trade tired, at night, in thin markets.

**Expert notes:** The **London–New York overlap** (roughly 13:00–17:00 UK) is generally the deepest, most volatile window. The SGE **night session** (20:00–02:30 Beijing = 12:00–18:30 UK in winter) means Chinese traders are also active during London afternoon and New York morning, which matters more since Chinese demand became a bigger price driver in 2024–26. ⏳

**Related:** → 8.3 UK times & DST · → 8.7 Volatility by hour · → 02 Market structure

---

## 8.3 — UK times & daylight-saving mismatches

**Level:** 🔵 Beginner

**What it is:** The UK, US and China change clocks on different schedules:
- **UK:** BST (GMT+1) from the **last Sunday of March** to the **last Sunday of October**.
- **US:** EDT from the **second Sunday of March** to the **first Sunday of November**.
- **China:** no daylight saving (always UTC+8).
So for about **2–3 weeks in March** and **about 1 week in late October/early November**, the UK–New York gap is **4 hours instead of 5**, and UK–Beijing shifts between 8 hours (winter) and 7 hours (summer).

**What it's used for:** Avoiding being an hour early or late for US data, COMEX settlement, the Globex break or China's open.

**How to use it (UK clock):**

| Event | NY / Beijing time | UK normal (both winter or both summer) | UK during mismatch weeks |
|---|---|---|---|
| US data (CPI, payrolls) | 08:30 NY | 13:30 | 12:30 |
| COMEX settlement | 13:30 NY | 18:30 | 17:30 |
| FOMC statement | 14:00 NY | 19:00 | 18:00 |
| Globex daily break | 17:00–18:00 NY | 22:00–23:00 | 21:00–22:00 |
| Sunday open | 18:00 NY | 23:00 | 22:00 |
| SGE day open | 09:00 Beijing | 01:00 (winter) / 02:00 (summer) | — |
| LBMA auctions | 10:30 & 15:00 London | 10:30 & 15:00 | 10:30 & 15:00 |

1. Put the mismatch weeks in your calendar each year (→ 20).
2. Use a world-clock widget showing London, New York and Beijing.
3. Check your broker's server time: many CFD platforms use a server clock of GMT+2/GMT+3 so the daily candle closes at 17:00 New York. Their "midnight" is your 22:00 or 21:00.

**Why it's good:** Prevents classic mistakes like holding a position into CPI because you thought it was an hour later.

**Why it's bad / risks:** Every year, traders get caught by US data released an hour "early" in March.

**Expert notes:** LBMA auctions are fixed to **London** time, so they move relative to New York during mismatch weeks. Economic calendars that show "your local time" usually handle DST correctly, but check after each clock change.

**Related:** → 8.2 24-hour cycle · → 06 Economic calendar · → 20 Routines

---

## 8.4 — The Asian session & Shanghai

**Level:** 🟡 Intermediate

**What it is:** Roughly 23:00–07:00 UK. Liquidity comes from Australian, Japanese, Singaporean, Hong Kong and Chinese participants, plus US/European algos. Key venues:
- **SGE**: the world's largest physical gold exchange; day session 09:00–15:30 Beijing and night session 20:00–02:30 (per SGE's published schedule ⏳). It runs the yuan-denominated **Shanghai Gold Benchmark Price** auctions twice daily (the PM one around 14:15 Beijing).
- **SHFE** gold futures (yuan-denominated), also with a night session.
- **Indian** demand mainly via physical imports and MCX futures (Indian hours ≈ 03:30–18:00 UK).

**What it's used for:** Understanding the overnight moves you wake up to, and the Shanghai premium (Chinese local price vs London), which signals Chinese demand.

**How to use it:**
1. Note the **Asia range** (high/low 23:00–07:00 UK); London often tests one side (→ 7.9).
2. Check the **Shanghai premium** (SGE price converted to USD/oz minus London spot). A high positive premium means strong local demand; a discount, weak demand. Example: SGE Au9999 at ¥860/gram with USD/CNY 7.10: ¥860 ÷ 7.10 = $121.13/g × 31.1035 ≈ $3,767.5/oz. If London is $3,750, the premium is ≈ $17.5.
3. Expect **lower liquidity and bigger gaps** in Asia, especially around Chinese holidays and on Monday mornings.

**Why it's good:** Asian flows have become a major driver of gold (Chinese investors, central bank purchases reported by the PBoC ⏳). Watching them explains moves that Western news misses.

**Why it's bad / risks:** Thin early-Asia liquidity has produced several flash crashes (2015, 2021, → 8.27). Stops placed overnight are vulnerable to spikes.

**Expert notes:** The SGE price is in yuan and influenced by Chinese import quotas and capital controls, so the premium can stay wide for weeks. Chinese markets close for **Chinese New Year** (late Jan/Feb) and **Golden Week** (early October), noticeably thinning Asian gold trade. SGE has no night session before public holidays.

**Related:** → 8.27 Flash crashes · → 8.14 Holidays · → 02 Market structure · → 05 Drivers (China demand)

---

## 8.5 — The London session

**Level:** 🔵 Beginner

**What it is:** Roughly 07:00–16:00 UK. London is the hub of the global OTC gold market: bullion banks, LBMA members, central banks (many hold gold at the Bank of England), refiners, and the clearing of loco London gold (gold held in London vaults). Most spot trades settle "loco London".

**What it's used for:** London brings the first big wave of liquidity of the day, a frequent change of direction from Asia, and the LBMA Gold Price auctions.

**How to use it:**
1. **07:00–08:00 (pre-open to open):** volatility picks up as European desks start. Watch how price treats the Asia range: break and hold, or sweep and reverse (→ 7.9, 7.27).
2. **08:00–10:00:** often a strong directional move or a reversal of the Asian move. Many intraday traders' main window.
3. **10:30:** LBMA AM auction (→ 8.8). Flows around this can move price briefly.
4. **Midday lull** (~11:30–13:00): quieter before the US.
5. **15:00:** LBMA PM auction, during the New York session.

**Why it's good:** Deeper liquidity than Asia, tighter spreads, clean reactions to levels.

**Why it's bad / risks:** The London open can whipsaw both ways as overnight stops are taken out. UK and European data (CPI, BoE decisions) move GBP and EUR more than gold, but affect XAU/GBP.

**Expert notes:** London OTC volumes dwarf COMEX in notional terms (LBMA clearing statistics run into tens of billions of dollars a day ⏳), but they're not visible in real time. Bullion banks quote spot, forwards, swaps and lease rates; stress in London (e.g. early 2025, when gold was shipped from London to New York on US tariff fears, and Bank of England vault withdrawals faced queues) can show up as spikes in lease rates and the EFP spread (→ 8.32).

**Related:** → 8.8 LBMA auctions · → 8.32 EFP · → 02 Market structure

---

## 8.6 — The New York session

**Level:** 🔵 Beginner

**What it is:** Roughly 13:00–22:00 UK. COMEX futures volume peaks; US data releases at 13:30 UK; US stock market opens at 14:30 UK; COMEX settlement at 18:30 UK; FOMC at 19:00 UK on meeting days. US ETF flows (GLD, IAU) happen during US stock hours.

**What it's used for:** This is where most of gold's big daily moves happen, because US data, Fed expectations, real yields and the dollar dominate gold pricing (→ 05).

**How to use it:**
1. Know the day's US releases (→ 06). Example: CPI at 13:30; spreads widen from about 13:29, the first 1–5 minutes can whip $20–40 either way, and direction often becomes clearer after 15–30 minutes.
2. **14:30 equity open** often brings a second burst of volatility.
3. **15:00 LBMA PM auction** sits in this session.
4. **18:30 settlement** can bring flows from funds marking positions.
5. **After ~19:00 (non-FOMC days)** liquidity fades into the 22:00 break.

**Why it's good:** Deepest liquidity, clearest macro reactions, best fills for larger sizes.

**Why it's bad / risks:** Biggest slippage risk around data. Gold often makes a sharp first move on data and reverses it (sometimes called a "fake-out"), which catches breakout traders.

**Expert notes:** Many professional gold traders focus on the 13:00–17:00 UK window and ignore the rest. FOMC days are special: the 19:00 statement and the 19:30 press conference can produce two separate moves. On US payrolls Fridays, weekly position-squaring adds to volatility.

**Related:** → 06 Economic calendar & event trading · → 8.7 Volatility by hour · → 8.21 Slippage

---

## 8.7 — Typical volatility by hour

**Level:** 🟡 Intermediate

**What it is:** Gold's average absolute move per hour follows a fairly stable daily pattern ("intraday seasonality"), driven by which centres are open and when scheduled news arrives.

**What it's used for:** Choosing when to trade, sizing stops for the time of day, and knowing when a quiet market is normal.

**How to use it:**
1. **Typical shape (qualitative, UK time):** lowest 21:00–00:00; modest in Asia with a bump at the Tokyo/Shanghai openings; a step up at 07:00–08:00 (London); quieter late morning; largest at 13:30 (US data) and 14:30 (US equities) through ~17:00; a smaller bump around 18:30 settlement and 19:00 FOMC days; fading afterward.
2. **Measure it yourself** rather than trusting anyone's chart: download a year of 1-minute or 5-minute data (→ 18), compute the average high–low range for each hour of the day (UK time, adjusting for DST), and plot it.
3. Example of using it: if the average 08:00–09:00 range is $12 and the average 02:00–03:00 range is $5 (illustrative), a $15 stop that's sensible at 02:00 is tight at 08:00.
4. Size positions to time of day if you trade around the clock.

**Why it's good:** Avoids trading strategies in hours where they don't fit, e.g. breakout strategies at 22:00.

**Why it's bad / risks:** Averages hide extremes: a "quiet" Asian hour can produce a flash crash. Patterns shift with regimes (2025–26 had much bigger absolute ranges than 2019).

**Expert notes:** Intraday volatility seasonality is a well-documented feature of FX and futures markets; it's one of the most reliable patterns in finance because it's driven by the clock and the calendar. It predicts **how much** price moves, not **which way**.

**Related:** → 8.2 The 24-hour cycle · → 8.15 Spreads by time · → 7.14 ATR · → 11 Backtesting

---

## 8.8 — The LBMA Gold Price auctions (AM & PM)

**Level:** 🟡 Intermediate

**What it is:** The **LBMA Gold Price** is the global benchmark price for gold, set twice each London business day in electronic auctions starting at **10:30 (AM)** and **15:00 (PM)** London time. It replaced the old "London Gold Fix" (run by a handful of banks by phone from 1919) in March 2015. **ICE Benchmark Administration (IBA)** runs the auction; the LBMA owns the benchmark. Accredited participants (bullion banks) submit buy/sell interest at an announced price; the price is adjusted in rounds until buying and selling are within a tolerance; the final round's price becomes the benchmark. The silver price is set separately at 12:00.

**What it's used for:** Pricing contracts worldwide: central banks, miners, refiners, jewellers, ETFs and many structured products use it. Some ETFs and funds value holdings at the PM price.

**How to use it:**
1. Know the times (10:30 and 15:00 London) and avoid placing tight stops just before them if you trade short-term.
2. Look at the published auction results (volume and number of rounds) on IBA/LBMA data feeds; large auction imbalances indicate one-sided physical demand. ⏳ Real-time detail may require a subscription.
3. Use LBMA Gold Price PM as your "official daily close" if you track long-term performance in GBP or USD (the LBMA price is also published in GBP and EUR).

**Why it's good:** A transparent, regulated benchmark (since 2015 under UK benchmark regulation), widely used in contracts.

**Why it's bad / risks:** Auction moments can show short bursts of volatility. Historic fixes were vulnerable to manipulation.

**Expert notes:** In **May 2014**, the FCA fined **Barclays £26 million** for failings around the gold fixing: on **28 June 2012** trader Daniel Plunkett placed orders to push the fix below a level that let Barclays avoid a **$3.9 million** payout on a client's digital option. He was fined **£95,600** and banned. This case, plus US class actions about fix manipulation, helped drive the move to an IBA-run electronic auction. Academic studies of the old fix (e.g. by Caminschi & Heaney, 2014) reported unusual price behaviour around fix times; treat specific claims of systematic manipulation as contested.

**Related:** → 8.30 Other manipulation · → 02 Market structure · → 15 History & case studies

---

## 8.9 — COMEX hours, the daily break & settlement

**Level:** 🟡 Intermediate

**What it is:** COMEX gold futures (GC, 100 troy oz; tick $0.10 = $10 per contract) trade on CME Globex **Sunday–Friday 18:00–17:00 New York time**, with a **daily 60-minute break 17:00–18:00 NY** (22:00–23:00 UK normally). Micro gold (MGC, 10 oz; tick $0.10 = $1) and 1-ounce gold (1OZ) trade on the same schedule. ⏳ The **daily settlement price** for the active month is based on the volume-weighted average price (VWAP) of trades between **13:29:00 and 13:30:00 NY** (18:29–18:30 UK normally); other months settle from spreads to the active month.

**What it's used for:** Settlement prices determine daily margin calls (mark-to-market) for every futures position, so many funds and hedgers trade around it. Many published "gold closed at…" figures are the settlement.

**How to use it:**
1. Mark **18:29–18:30 UK** (17:29–17:30 during mismatch weeks) on your intraday chart; expect a volume spike.
2. Use the settlement price as the official futures daily close when testing daily strategies on futures data.
3. Know that **margins** are recalculated from settlements: a large adverse settlement means a margin call before the next day.
4. During the **22:00–23:00 UK break**, futures don't trade; CFD brokers that hedge in futures often widen spreads hugely or stop quoting.

**Why it's good:** Clear, rule-based reference price; settlement liquidity can be good for exiting larger futures positions.

**Why it's bad / risks:** Volatility around settlement can trigger stops. Gaps after the daily break are usually small but can be big after news.

**Expert notes:** Since 12 January 2026, CME's gold settlement procedure also treats **October** as an active (lead) month alongside Feb/Apr/Jun/Aug/Dec, reflecting heavier October trading. ⏳ Check CME's current "Daily Settlement Procedure" document, as these procedures do change. Traders sometimes use "TAS" (trade at settlement) orders to get the settlement price exactly.

**Related:** → 8.10 Futures months & roll · → 03 Instruments · → 8.3 UK times

---

## 8.10 — Futures months, roll periods & first notice day

**Level:** 🟡 Intermediate

**What it is:** COMEX gold futures have contract months; most volume sits in the **active month**, traditionally the next of **February, April, June, August, December** (plus October per CME's 2026 settlement procedure ⏳). Key dates for each contract:
- **First notice day (FND):** the first day the exchange can assign delivery notices to holders of long positions. For GC this is the last business day of the month before the contract month (e.g. late November for December).
- **First position day:** two business days before FND, when shorts may declare intent to deliver.
- **Last trading day:** the third-last business day of the contract month.
Speculators who don't want delivery **roll** (sell the expiring month, buy the next) before FND.

**What it's used for:** Understanding why volume shifts between contracts, why continuous charts jump, and why CFD prices may change.

**How to use it:**
1. Note roll periods: most volume shifts in the week or so before FND. CME doesn't publish an official roll date for metals; watch when volume/open interest in the next month overtakes the front.
2. The **roll gap**: Dec futures $3,780, Feb futures $3,800. A continuous unadjusted chart "jumps" $20 when it switches. Use back-adjusted data for backtests (→ 7.2).
3. **Futures-based CFDs** (some brokers offer "gold futures CFDs" with expiry) roll or close at expiry; check your broker's rollover policy and any spread charged.
4. **Spot CFDs** don't roll but charge **overnight financing** daily (roughly benchmark interest ± broker markup, applied at 22:00 UK, usually tripled on Wednesday or Friday to cover the weekend ⏳).
5. **Never hold a physically-deliverable futures contract into FND** unless you intend and are set up to take delivery; your broker will usually force-close you.

**Why it's good:** Knowing the calendar prevents surprise forced liquidations and fake chart gaps.

**Why it's bad / risks:** Roll periods can have temporary liquidity dislocations; the spread between months reflects interest rates and can widen in stress (e.g. early 2025 tariff fears).

**Expert notes:** The futures term structure (contango vs backwardation) tells you about funding costs and physical tightness: gold normally trades in contango (later months higher, reflecting interest rates). Backwardation in gold is rare and signals acute physical shortage or lease-rate spikes. Large funds' rolling (e.g. commodity index funds) is predictable and front-runnable in theory, but gold's deep market makes the effect small.

**Related:** → 8.9 COMEX settlement · → 8.32 EFP · → 03 Instruments · → 7.2 Which chart

---

## 8.11 — Options expiry & strike effects

**Level:** 🟠 Advanced

**What it is:** Options on gold futures (CME "OG") expire monthly, around **four business days before the end of the month preceding the futures contract month** (with holiday/Friday adjustments ⏳); there are also weekly options and options on ETFs like GLD. Large **open interest** at particular strikes (often round numbers) can affect price near expiry because option dealers **delta-hedge** (buy or sell futures to stay neutral as price moves).

**What it's used for:** Explaining "pinning" (price sticking near a big strike into expiry) or sudden acceleration when price moves through strikes where dealers are short options.

**How to use it:**
1. Check the OG expiry date for the current month on CME's calendar.
2. Look at open interest by strike (CME publishes daily volume and OI by strike). Example: big call OI at $4,000 and put OI at $3,700.
3. If dealers are **long** options (they bought them from clients), their hedging tends to dampen moves (they sell rallies, buy dips) → pinning.
4. If dealers are **short** options, their hedging amplifies moves (they buy rallies, sell dips) → acceleration.
5. Without data on who's long or short, treat this as context only.

**Why it's good:** Helps explain some otherwise strange price behaviour into expiry.

**Why it's bad / risks:** Retail traders rarely know dealer positioning; "gamma" stories are popular on social media but usually unverifiable. The effect is much better documented in equity index options than in gold.

**Expert notes:** Gold option implied volatility (e.g. the Cboe's GVZ for GLD options) tends to spike before major events and after big down moves. Professional option traders watch skew: in gold, call skew (calls more expensive than puts) has sometimes appeared during strong rallies, unlike equities. ⏳ Evidence for systematic pinning in gold is limited; treat it as a hypothesis.

**Related:** → 7.8 Round numbers · → 03 Instruments (options) · → 09 Positioning & flow

---

## 8.12 — Month-end, quarter-end & rebalancing flows

**Level:** 🟠 Advanced

**What it is:** Predictable flows from portfolio rebalancing and reporting:
- **Month-end / quarter-end:** funds rebalance multi-asset portfolios back to target weights; if gold rose a lot during the month, rebalancers may sell some.
- **Commodity index rebalancing:** e.g. the Bloomberg Commodity Index (BCOM) annual reweighting, typically in the second week of January, can force index-tracking funds to buy or sell gold futures. ⏳
- **Fixing flows:** FX-style month-end fixes (WM/Reuters 16:00 London fix for currencies) can move the dollar and hence gold.
- **Year-end:** banks reduce balance sheets; liquidity thins in the last two weeks of December.

**What it's used for:** Avoiding surprise moves around these dates and understanding why prices sometimes move against the news.

**How to use it:**
1. Mark month-ends, quarter-ends and the January index rebalancing window in your calendar.
2. After a big monthly rally, expect possible selling into the last days of the month from rebalancers, and be cautious with new longs into the 16:00 London fix.
3. Analysts publish estimates of index rebalancing flows each December/January; use them as context, not signals.

**Why it's good:** Calendar flows are known in advance and grounded in real mechanical behaviour.

**Why it's bad / risks:** Estimated flows are often wrong or already priced in; many "month-end effect" stories don't hold up statistically for gold.

**Expert notes:** Mechanical flows matter most when markets are thin (year-end, holidays). Index rebalancing is one of the better-documented mechanical flows in commodities, but in deep markets like gold the price impact is usually small and quickly reversed.

**Related:** → 09 Positioning & flow data · → 8.14 Holidays · → 06 Calendar

---

## 8.13 — Weekend gaps & the Sunday open

**Level:** 🔵 Beginner

**What it is:** Gold stops trading on Friday at 22:00 UK (17:00 NY) and reopens on Sunday at 23:00 UK (18:00 NY) (times shift during DST mismatch weeks, → 8.3). News over the weekend (wars, elections, central bank statements, tariff announcements) can make the first Sunday price **gap** away from Friday's close. Your stop-loss **won't** fill at its level if price opens beyond it; it fills at the first available price.

**What it's used for:** Managing the risk of holding positions over the weekend.

**How to use it:**
1. Before Friday's close, decide: hold, reduce, or close. Ask: "Could weekend news move gold 2–3%?"
2. Example: long 5 oz at $3,750 with a stop at $3,720 (planned risk $150). Weekend escalation in a conflict… or a ceasefire. Gold opens Sunday at $3,690. Your stop fills around $3,690 or worse: loss $300, double what you planned.
3. Size weekend positions assuming a gap of at least 1–2× daily ATR.
4. Don't trade the first minutes after the Sunday open: spreads are often very wide, and prices can be erratic until Asian liquidity builds.
5. Note: **guaranteed stop-loss orders** (GSLOs), offered by some UK CFD/spread-bet brokers for a premium, do protect you from gaps (→ 8.18).

**Why it's good:** Planning for gaps turns a nasty surprise into a known, sized risk.

**Why it's bad / risks:** Weekend gaps are a classic way traders lose more than their stop. Spot CFDs also charge extra financing for the weekend.

**Expert notes:** Gold has gapped on several geopolitical weekends (e.g. Middle East escalation episodes) and on US policy news. Many gaps partially "fill" (price returns to Friday's close), but "gaps always fill" is a myth: some never fill.

**Related:** → 8.18 Stop orders & GSLOs · → 8.21 Slippage · → 12 Risk management

---

## 8.14 — Holidays & thin liquidity

**Level:** 🔵 Beginner

**What it is:** On public holidays in major centres, fewer participants trade, so order books thin out, spreads widen and small orders move prices more. Key holiday effects:
- **US holidays** (e.g. Thanksgiving, Independence Day, Memorial Day): CME often has an early close; afternoon liquidity collapses.
- **UK bank holidays:** no LBMA auctions; London OTC thin.
- **China:** Chinese New Year and Golden Week (SGE/SHFE closed for about a week each).
- **Japan/Singapore holidays:** thinner Asia (a factor in the August 2021 flash crash, → 8.27).
- **Christmas–New Year:** the thinnest period of the year.

**What it's used for:** Reducing size or standing aside when liquidity is unreliable.

**How to use it:**
1. Check CME's holiday calendar and IBA's LBMA holiday calendar each year. ⏳
2. On holiday days, widen stops or reduce size; or simply don't trade.
3. Don't trust levels made in holiday trading (a spike on Christmas Eve may be meaningless).
4. Check whether your broker changes trading hours or margins around holidays; many publish holiday schedules and raise margins before long weekends.

**Why it's good:** Simple risk reduction with almost no opportunity cost.

**Why it's bad / risks:** Holiday thin markets are when flash crashes and stop cascades happen.

**Expert notes:** Professional desks often run reduced books over major holidays. If you must hold through, hold smaller and accept wider risk rather than tight stops that can be triggered by noise.

**Related:** → 8.27 Flash crashes · → 8.15 Spreads by time · → 8.4 Asia & Shanghai

---

## 8.15 — Spreads by time of day

**Level:** 🔵 Beginner

**What it is:** The spread you pay changes throughout the day. Typical retail CFD gold spreads are tightest in London and New York overlap hours and widest around the **22:00–23:00 UK** CME break and daily CFD **rollover**, at the **Sunday open**, around major **news**, and on **holidays**.

**What it's used for:** Minimising costs by trading when spreads are tight and avoiding entries when they're wide.

**How to use it:**
1. Record your broker's live spread at several times for a week (some platforms show a spread history). Example observations (illustrative): $0.25 at 14:00, $0.40 at 03:00, $1.50+ at 22:05, $2+ for a few seconds after CPI.
2. Cost example: 10 oz trade at a $0.25 spread costs $2.50; at $1.50 it costs $15. Six times more for the same trade.
3. **Stops near the rollover**: a short with a stop $1 above price can be hit purely by spread widening, because sell positions close at the **ask**. This is a common "I was stopped out but price never got there" complaint (on a bid chart, the ask isn't shown).
4. Turn on **ask-line display** in MT4/MT5 (charts usually plot the bid only).

**Why it's good:** One of the easiest cost savings available.

**Why it's bad / risks:** Advertised "spreads from $0.20" are typical minimums in liquid hours, not averages. Spread widening at rollover can trigger stops even without any real price move.

**Expert notes:** FCA-regulated CFD firms must publish execution quality information under their best execution obligations, but detailed spread statistics vary by firm. ⏳ Compare brokers on **average** spreads during your trading hours, not headline minimums (→ 04).

**Related:** → 8.16 Bid, ask & spread · → 04 Brokers & costs · → 8.33 Execution rules

---

## 8.16 — Bid, ask, spread & depth basics

**Level:** 🟢 Zero

**What it is:**
- **Bid:** the highest price someone is willing to pay (you **sell** at the bid).
- **Ask (offer):** the lowest price someone is willing to sell at (you **buy** at the ask).
- **Spread:** ask − bid. **Mid:** the average of the two.
- **Depth:** how much size is available at each price level beyond the best bid/ask.

**What it's used for:** Every trade you make crosses the spread (if you use market orders) and interacts with depth.

**How to use it:**
1. Example quote: bid $3,750.10, ask $3,750.40 → spread $0.30, mid $3,750.25.
2. Buy 10 oz at market → fill at $3,750.40. Sell immediately → $3,750.10. Instant loss: 10 × $0.30 = **$3.00**.
3. Long positions are closed at the bid; short positions at the ask. Your stop on a long triggers when the **bid** hits it; on a short, when the **ask** hits it.
4. On futures, look at the depth-of-market (DOM) ladder: e.g. 8 contracts at the best bid, 15 at the next tick, 20 at the next. A 30-contract market sell would walk through several levels.

**Why it's good:** Understanding these mechanics helps you place stops and limits sensibly.

**Why it's bad / risks:** Traders who don't realise their short stop triggers on the ask get surprised by "invisible" stop-outs during spread widening.

**Expert notes:** The **effective spread** (what you actually paid relative to the mid at the time) is the real cost measure, including slippage. In futures, GC's minimum tick is $0.10, and in normal conditions the best bid and ask are typically one tick apart; in stress, they widen. ⏳

**Related:** → 8.15 Spreads by time · → 8.20 How orders fill · → 8.23 Depth & market makers

---

## 8.17 — Market & limit orders

**Level:** 🟢 Zero

**What it is:**
- **Market order:** buy or sell immediately at the best available price. Guarantees a fill (if there's any liquidity), not a price.
- **Limit order:** buy at or below / sell at or above a price you set. Guarantees the price (or better), not a fill.

**What it's used for:** Market orders when getting in or out matters more than price (e.g. cutting a loss in a fast market). Limit orders for entries at chosen levels and for profit targets.

**How to use it:**
1. **Buy limit** below the current price (e.g. gold $3,760, buy limit $3,742 at support). **Sell limit** above the current price (take profit at $3,795).
2. Example cost comparison: market buy fills at the ask $3,760.40; a limit at $3,760.10 (the bid) might fill if a seller comes to you, saving $0.30/oz, or might not fill at all if price runs away.
3. Use **market orders** to exit when your plan says exit. Don't "hope" with a limit while price runs against you.
4. In fast markets, a "marketable limit" (a buy limit a few ticks above the ask) caps the worst price you'll accept while still filling quickly.

**Why it's good:** Limits control price and can earn the spread instead of paying it; markets give certainty of execution.

**Why it's bad / risks:** Market orders in thin conditions can fill far from the last price. Limits get missed: price touches $3,742.10 and reverses without filling your $3,742 order, and you watch the move without you ("adverse selection": limits fill most often when price is about to go through them).

**Expert notes:** Limit orders that fill are disproportionately the ones you didn't want (price continues through), while the best trades often don't fill. Professionals measure **fill rate** and **post-fill drift** to decide when to be passive vs aggressive. On CFDs, your "limit" is filled by the broker's pricing engine, not an exchange queue (→ 8.24).

**Related:** → 8.18 Stop orders · → 8.20 How orders fill · → 8.21 Slippage

---

## 8.18 — Stop & stop-limit orders (and guaranteed stops)

**Level:** 🔵 Beginner

**What it is:**
- **Stop (stop-market) order:** becomes a market order once price reaches the stop price. Used for stop-losses and breakout entries ("buy stop" above the market, "sell stop" below).
- **Stop-limit order:** becomes a **limit** order at the stop price; protects against bad fills but may never fill if price gaps past.
- **Guaranteed stop-loss order (GSLO):** offered by some UK CFD/spread-bet firms; guarantees the exact stop price even through gaps, for a premium charged if triggered. ⏳

**What it's used for:** Limiting losses and entering breakouts automatically.

**How to use it:**
1. **Stop-loss example:** long at $3,750, sell stop at $3,720 → if the bid hits $3,720, your position closes at the next available price, often $3,719.80 in normal markets, $3,712 in a fast one.
2. **Stop-limit example:** sell stop $3,720, limit $3,715. If price gaps from $3,725 to $3,705, the order sits unfilled at $3,715 and you're still long, losing more. Stop-limits are **dangerous** as protective stops.
3. **GSLO example:** stop at $3,720 guaranteed; premium (illustrative) $0.50/oz charged if triggered. If gold gaps to $3,690 over a weekend, you still exit at $3,720.
4. Place stops beyond obvious levels plus an ATR buffer (→ 7.14, 8.22).

**Why it's good:** Automated discipline; protects against catastrophic loss (mostly).

**Why it's bad / risks:** Ordinary stops don't protect against gaps or flash crashes; they can fill far away. Stops at obvious levels get "run" (→ 8.22). Stop-limits can leave you with no protection at the worst moment.

**Expert notes:** In COMEX futures, CME Globex applies **protection** to stop orders (stop orders are converted to limit orders with a protection range set by the exchange) to prevent extreme fills; if the protection limit is exceeded, part of the order can remain unfilled. ⏳ Know your venue's rules. For UK retail CFD traders, GSLOs on weekend or event-risk positions are a reasonable insurance purchase.

**Related:** → 8.13 Weekend gaps · → 8.21 Slippage · → 8.22 Stop runs · → 12 Risk management

---

## 8.19 — OCO, brackets, trailing stops & time-in-force

**Level:** 🔵 Beginner

**What it is:**
- **OCO (one-cancels-the-other):** two linked orders; when one fills, the other cancels. E.g. a buy stop above a range and a sell stop below it.
- **Bracket order:** entry + attached stop-loss + take-profit (the stop and target form an OCO pair).
- **Trailing stop:** a stop that follows price by a fixed distance (or ATR multiple) and never moves back.
- **Time-in-force:** **Day** (expires end of session), **GTC** (good-till-cancelled), **GTD** (good-till-date), **IOC** (immediate-or-cancel: fill what you can now, cancel the rest), **FOK** (fill-or-kill: all now or nothing).

**What it's used for:** Automating trade management so you're not glued to the screen.

**How to use it:**
1. **Range breakout OCO:** range $3,700–$3,760. Buy stop $3,763, sell stop $3,697; whichever fills cancels the other; each has its own stop-loss.
2. **Bracket:** buy limit $3,742, stop $3,725, target $3,790 (risk $17, reward $48).
3. **Trailing stop:** long from $3,750 with a $30 trail. Price rises to $3,830 → stop at $3,800. Price falls back → stop holds at $3,800, locking in $50/oz.
4. **Check GTC behaviour**: some CFD platforms' trailing stops only work while your terminal is running (MT4 trailing stops are client-side). Server-side orders are safer.
5. Delete stale GTC orders after your plan changes; forgotten orders cause surprise positions.

**Why it's good:** Enforces plans, reduces emotional interference, and catches moves while you're away.

**Why it's bad / risks:** Fixed-distance trailing stops get hit by normal noise in volatile regimes; OCO breakouts get filled on false breakouts in both directions on whipsaw days.

**Expert notes:** Trail by structure (below each new higher low) or by ATR multiples rather than fixed dollars, since gold's volatility changes over time. Professionals often scale out (partial target, trail the rest) rather than all-or-nothing exits; test which works for your strategy (→ 11).

**Related:** → 8.17 Market & limit orders · → 8.18 Stop orders · → 7.14 ATR · → 10 Strategies

---

## 8.20 — How orders actually fill

**Level:** 🟡 Intermediate

**What it is:** Two very different worlds:
- **Exchange (COMEX futures):** orders go to CME's **central limit order book**. Matching uses **price-time priority** (best price first; at the same price, first come first served — CME uses FIFO for most futures). A market order "walks the book", taking liquidity level by level. Every trade is reported publicly.
- **OTC/CFD:** your order goes to your broker. The broker is the **counterparty** (you trade with them, not the market) and fills you from its own price stream, possibly hedging elsewhere (→ 8.24).

**What it's used for:** Understanding why fills differ from what you saw on screen.

**How to use it:**
1. **Futures walk-the-book example:** you sell 30 GC at market. Book bids: 8 @ $3,750.0, 12 @ $3,749.9, 15 @ $3,749.8. Fills: 8 @ 3,750.0, 12 @ 3,749.9, 10 @ 3,749.8. Average = (8 × 3,750.0 + 12 × 3,749.9 + 10 × 3,749.8) ÷ 30 = (30,000 + 44,998.8 + 37,498) ÷ 30 = 112,496.8 ÷ 30 = **$3,749.89**.
2. **Limit order queue:** a buy limit at $3,749.9 joins the back of the queue at that price. It only fills after orders ahead of it, so price may trade at $3,749.9 without filling you.
3. **Partial fills:** large limits can fill in pieces; manage the remainder.
4. **CFD fills:** the broker fills at its quote, often instantly. Check its execution policy for how it handles fast markets and price changes during order transmission.

**Why it's good:** Lets you estimate real costs for your size and explains "why didn't my limit fill?"

**Why it's bad / risks:** Retail traders often assume they can trade any size at the screen price; in thin conditions that's untrue.

**Expert notes:** Retail-sized gold orders (a few ounces to a few futures contracts) rarely move the market in normal hours. The real issues for retail are spreads, slippage at news and gaps, and broker execution practices, not market impact.

**Related:** → 8.23 Depth & market makers · → 8.24 CFD pricing · → 8.21 Slippage

---

## 8.21 — Slippage

**Level:** 🔵 Beginner

**What it is:** **Slippage** is the difference between the price you expected (e.g. your stop level, or the screen price when you clicked) and the price you got. **Negative slippage** costs you; **positive slippage** helps. It's largest during news, gaps, thin hours and fast markets.

**What it's used for:** Realistic cost and risk estimates, both live and in backtests.

**How to use it:**
1. **Example:** short 5 oz with a buy stop at $3,780. US CPI surprises; gold jumps from $3,770 to $3,800 in seconds. Your stop fills at $3,792: slippage $12/oz × 5 = **$60** extra loss.
2. **Log slippage** on every trade: intended price, actual fill, time, session, news? After 50 trades, you'll know your real cost.
3. **Reduce it:** avoid market orders and tight stops in the minutes around high-impact data (→ 06); trade liquid hours; use limit orders for entries; for weekend/event risk consider GSLOs.
4. **Backtests:** add slippage by session (e.g. 0.5–2 ticks normally, much more at data releases) and for stop orders more than limit orders.

**Why it's good:** Measuring slippage reveals which strategies only work on paper.

**Why it's bad / risks:** Scalping and tight-stop strategies are killed by slippage that backtests ignore. Breakout entries (stop orders) systematically suffer worse fills than limit entries.

**Expert notes:** Under FCA best execution rules, brokers shouldn't apply slippage asymmetrically (passing on negative but not positive slippage) without justification; FCA reviews in the 2010s criticised firms that did. ⏳ Check your broker's execution policy and your own fill records for asymmetric patterns (→ 8.25).

**Related:** → 8.25 Last look & best execution · → 06 Event trading · → 11 Backtesting

---

## 8.22 — Stop runs & liquidity sweeps

**Level:** 🟡 Intermediate

**What it is:** Stop-loss orders cluster just beyond obvious levels: above recent highs (shorts' buy stops, plus breakout buy stops) and below recent lows. When price reaches these clusters, the stops become market orders, briefly pushing price further. If there's no real follow-through, price snaps back. This is called a **stop run**, **liquidity sweep** or **stop hunt**.

**What it's used for:** Understanding why price often spikes through a level then reverses, and avoiding putting your stop where everyone else's is.

**How to use it:**
1. Identify clusters: PDH/PDL, Asia range edges, swing highs/lows, round numbers (→ 7.8, 7.9).
2. Don't put your stop exactly there; add a buffer (e.g. 0.25–0.5× ATR) or use a structure further away with smaller size.
3. Example: PDL $3,741. Most longs' stops sit at $3,739–$3,740. Price drops to $3,736, triggers them, then closes the hour at $3,748. Your stop at $3,728 (beyond the cluster plus $8 buffer) survives.
4. Reversal setup (for tested strategies only): a sweep below a key low that closes back above it can be a long trigger, with a stop below the sweep low (→ 7.27, 7.32).

**Why it's good:** Evidence supports the mechanism: Osler's (2003) analysis of a bank's FX order book found stop-loss orders clustered just beyond round numbers and helped explain fast price moves once those levels were crossed.

**Why it's bad / risks:** The idea that someone is "hunting **your** stop" is mostly paranoia: your few ounces are invisible in the futures market. With a B-book CFD broker, however, the broker is your counterparty (→ 8.24), which is why regulated execution rules and broker reputation matter.

**Expert notes:** Stop runs are a natural result of how orders cluster, not necessarily a conspiracy. Large traders do sometimes trade to trigger stops (sometimes legal, sometimes manipulation if done deceptively, → 8.29). The practical lesson is the same: place stops where your idea is invalidated, not where they're convenient, and size accordingly.

**Related:** → 7.32 SMC/ICT · → 7.27 False breakouts · → 8.18 Stop orders · → 8.29 Spoofing

---

## 8.23 — Order book depth, market makers & HFT

**Level:** 🟠 Advanced

**What it is:**
- **Order book depth:** resting limit orders at each price. COMEX shows depth through market data (CME's MBP, market-by-price; MBO, market-by-order, shows individual orders).
- **Market makers / liquidity providers:** firms (banks, proprietary trading firms) that continuously quote bids and offers, earning the spread and exchange rebates/incentives while managing inventory risk.
- **HFT (high-frequency trading):** automated firms trading in micro- to milliseconds; much of the visible futures book is HFT liquidity.
- **Iceberg orders:** large orders showing only a small visible portion; refilled as they execute.

**What it's used for:** Reading short-term supply/demand (scalpers) and understanding why liquidity can vanish suddenly.

**How to use it:**
1. Watch a GC depth ladder during quiet and busy hours to see how depth changes.
2. Be sceptical of big visible orders: they can be pulled in milliseconds (and, if placed with intent to cancel, that's spoofing, → 8.29).
3. Detect icebergs: repeated fills at one price without the displayed size shrinking.
4. Expect depth to **evaporate** right before scheduled news; market makers pull quotes to avoid being picked off.

**Why it's good:** Depth reading helps futures scalpers time entries and avoid trading into thin books.

**Why it's bad / risks:** Visible depth is unreliable; "order flow" trading is a full-time skill with expensive data and tools, and the competition is professional and fast.

**Expert notes:** Market makers provide most of the liquidity, but their liquidity is **conditional**: they step back exactly when volatility spikes, which is why flash crashes happen in thin hours. Research on electronic futures markets broadly finds HFT narrows spreads in normal times but can withdraw in stress. For CFD traders, the order book isn't visible at all; your counterparty is your broker.

**Related:** → 8.20 How orders fill · → 8.27 Flash crashes · → 8.29 Spoofing · → 19 Automation

---

## 8.24 — CFD broker pricing: B-book, A-book, hybrid

**Level:** 🟡 Intermediate

**What it is:** When you trade a gold CFD or spread bet in the UK, you trade **with your broker**, not on an exchange. The broker decides how to manage your trade:
- **B-book (market maker / dealing desk):** broker keeps your trade on its own books, profiting when clients lose (and losing when they win), netting client flows internally.
- **A-book (STP/"straight-through processing", ECN):** broker passes your trade to external liquidity providers (banks, non-bank market makers) and earns a markup or commission.
- **Hybrid:** most large brokers B-book small/unprofitable clients and A-book or hedge large/profitable ones, often by algorithmic client profiling.

**What it's used for:** Understanding conflicts of interest and why execution quality differs between brokers.

**How to use it:**
1. Read the broker's **order execution policy** and **conflicts of interest policy** (FCA-regulated firms must publish these). Look for whether it acts as principal (counterparty) and how it hedges.
2. Check FCA authorisation on the FCA register (→ 16); avoid unregulated offshore "brokers".
3. Test execution: compare fills with the independent price at the time (e.g. COMEX or another broker) for a few weeks of small trades.
4. Note FCA retail CFD protections: maximum leverage **20:1 on gold** (5% margin), margin close-out at 50% of required margin, negative balance protection, standardised risk warnings stating what percentage of retail accounts lose money. ⏳

**Why it's good:** B-booking lets brokers offer small sizes, fixed spreads and no commissions. FCA rules limit abuse.

**Why it's bad / risks:** A B-book broker profits from client losses, a structural conflict; poorly run or unregulated firms have manipulated prices, delayed fills or refused withdrawals. FCA-required risk warnings show that most retail CFD accounts lose money (typically around 60–80% at many firms ⏳).

**Expert notes:** B-booking isn't automatically bad: most retail clients lose, so internalising is profitable for brokers without any manipulation, and regulated firms must still give best execution. The risk is concentrated in unregulated firms, which is why FCA authorisation matters. If you become consistently profitable at size, expect to be A-booked, possibly with wider spreads or less favourable terms.

**Related:** → 04 Brokers & costs · → 8.25 Last look & best execution · → 16 Scams & fraud · → 17 UK law

---

## 8.25 — Last look, requotes & best execution

**Level:** 🟠 Advanced

**What it is:**
- **Last look:** a practice in OTC FX/precious-metals markets where a liquidity provider, after receiving your order at its quoted price, gets a short window to accept or reject it (typically if price moved). It protects the provider from stale quotes but can disadvantage the client.
- **Requote:** the broker rejects your order at the requested price and offers a new one.
- **Best execution:** FCA rules (COBS 11.2A, from MiFID II) require firms to take all sufficient steps to obtain the best possible result for clients, considering price, costs, speed, likelihood of execution and other factors.

**What it's used for:** Judging whether you're getting fair fills, and knowing your rights.

**How to use it:**
1. Track **rejected orders and requotes** in fast markets; frequent requotes only when price moves in your favour are a red flag.
2. Compare positive vs negative slippage counts in your log (→ 8.21). Rough symmetry is normal; one-way slippage suggests poor practice.
3. Ask the broker for its execution quality data. If unhappy, complain formally; FCA-regulated firms must handle complaints, and you can escalate to the **Financial Ombudsman Service** (→ 17).

**Why it's good:** Knowing these practices lets you choose brokers with fair execution and hold them to account.

**Why it's bad / risks:** Last-look practices and asymmetric slippage quietly cost retail traders; offshore brokers may have no such obligations.

**Expert notes:** The **FX Global Code** (which also covers precious metals spot) has a principle on last look that requires transparency about its use and says it shouldn't be used to trade on the information in the client's order during the window. ⏳ Institutional clients receive "reject rate" and "hold time" analytics from providers; retail clients rarely do, so your own logs are your best tool.

**Related:** → 8.24 CFD pricing · → 8.21 Slippage · → 17 UK law & regulation

---

## 8.26 — Latency, platforms & VPS

**Level:** 🟡 Intermediate

**What it is:** **Latency** is the delay between your decision (or your algorithm's signal) and your order reaching the market. Sources: your internet connection, distance to the broker's server, platform processing, and the broker's own handling. Home retail latency is typically tens to hundreds of milliseconds; professional HFT works in microseconds with servers co-located next to the exchange matching engine (CME's is in Aurora, Illinois).

**What it's used for:** Deciding whether your strategy is sensitive to speed, and setting up infrastructure accordingly.

**How to use it:**
1. Measure: most platforms show ping to the trade server. Compare at different times.
2. For automated strategies (e.g. MT5 Expert Advisors), run them on a **VPS** (virtual private server) in the same data centre region as your broker's server (often London LD4 or New York NY4 Equinix data centres) so they run 24/5 with low latency. ⏳
3. Avoid strategies that depend on reacting faster than others to news or tiny price differences: you'll lose that race.
4. Check platform features: are stops server-side? Does the mobile app support the same orders?

**Why it's good:** A VPS improves reliability (no home internet outages or laptop sleep) more than it improves speed for most retail strategies.

**Why it's bad / risks:** "Latency arbitrage" between a slow broker feed and a fast one is typically against broker terms and gets accounts closed. Speed is not a retail edge.

**Expert notes:** For swing and day traders on gold, latency of 100 ms vs 10 ms is irrelevant compared with spread and slippage. Reliability (server-side stops, stable connection, platform redundancy, a phone number to call the dealing desk) matters far more.

**Related:** → 19 Automation & bots · → 18 Tools · → 8.33 Execution rules

---

## 8.27 — Flash crashes & fat fingers (with examples)

**Level:** 🟡 Intermediate

**What it is:** A **flash crash** is an extremely fast, large price move (often partly reversed) caused by a big order or a cascade of stops hitting a thin market. A **fat finger** is a trading error (wrong size or price) that moves the market.

**What it's used for:** Understanding tail risk, which ordinary stops don't protect against.

**How to use it (learn from examples):**
1. **12–15 April 2013:** gold fell from about $1,560 on Friday 12 April to the $1,300s on Monday 15 April; the Monday drop (≈ $140, ≈ 9%) was gold's biggest one-day fall in about 30 years at the time, and the two-day decline was roughly 14–15% depending on the price series. Heavy futures selling in thin conditions triggered stops.
2. **20 July 2015:** shortly after the Shanghai Gold Exchange opened, about **5 tonnes** were sold in roughly a minute or two (versus a normal day's volume of around 25 tonnes), alongside heavy COMEX selling; spot gold fell about **$45** to roughly **$1,088**, a five-year low, before bouncing.
3. **9 August 2021:** in thin early-Asian trading (with Japan and Singapore on holiday), following strong US jobs data the previous Friday, gold fell about **4%** within minutes to around **$1,673–1,678** before recovering much of the drop the same day; stop-loss cascades were widely blamed.
4. **30 January 2026:** after a record near **$5,595** on 29 January, gold fell roughly **9–10%** in a day (the steepest one-day fall in decades) after the US Fed chair nomination news strengthened the dollar; silver fell about 26%. Not a "flash" error but a positioning crash that blew through stops. ⏳
5. **Fat-finger example (outside gold):** on 2 May 2022 a Citigroup trader's input error sent a huge erroneous basket of European equity orders, briefly crashing Nordic markets; UK regulators (FCA and PRA) fined Citigroup a combined ~£62 million in 2024 for trading-control failures. Confirmed fat fingers in gold are rarely made public; "fat finger" is often a rumour after a spike.

**Why it's good (to study):** Shows that tail events are regular, not freak; they recur in thin hours.

**Why it's bad / risks:** Stops fill at the bottom of the spike; leveraged positions get margin-closed; CFD brokers may widen spreads hugely. Some traders lose more in minutes than in months.

**Expert notes:** Defences: smaller size, less leverage, GSLOs for event and weekend risk, avoiding tight stops during thin hours, and not pre-placing large market stops in obvious locations overnight. Ask your broker how it handles erroneous prices ("manifest error" clauses can cancel trades at off-market prices, in either direction).

**Related:** → 8.14 Holidays · → 8.28 Circuit breakers · → 15 History & case studies · → 12 Risk management

---

## 8.28 — Circuit breakers & price limits

**Level:** 🟠 Advanced

**What it is:** Exchanges use mechanisms to slow down disorderly moves:
- **CME dynamic price fluctuation limits:** since 2021, COMEX/NYMEX metals futures use dynamic limits: if price moves a set percentage from a reference price within a time window, trading briefly pauses and the limits widen, up to a maximum number of triggers per day. ⏳
- **Velocity logic and stop logic:** Globex features that pause the market when price moves too far too fast, or when triggered stop orders would cause an extreme move.
- **Stop protection:** stop orders carry protection limits so they don't fill at absurd prices (→ 8.18).
OTC spot and CFD markets have **no exchange circuit breakers**; brokers may suspend trading or widen spreads.

**What it's used for:** Knowing that futures may briefly halt in a crash, while your CFD may keep pricing (or stop pricing).

**How to use it:**
1. Read CME's current rules (Rulebook Chapter 5 and the special price fluctuation limits table) if you trade futures.
2. If a futures market pauses, your stop may fill after the pause at a worse price, or partially.
3. For CFDs, read the broker's "market disruption" and "manifest error" clauses.

**Why it's good:** Pauses give liquidity time to return, reducing the most extreme spikes.

**Why it's bad / risks:** They don't prevent large losses; they just change the path. Pauses in one venue can push activity to another.

**Expert notes:** Gold has no traditional daily "limit-up/limit-down" lock like some agricultural futures; the dynamic system is designed to pause and resume. Check current parameters, as CME adjusts them. ⏳

**Related:** → 8.27 Flash crashes · → 8.18 Stop orders · → 8.9 COMEX hours

---

## 8.29 — Spoofing & layering (with enforcement cases)

**Level:** 🟠 Advanced

**What it is:** **Spoofing** is placing orders you intend to cancel before execution, to trick others about supply or demand. **Layering** is placing multiple such orders at different price levels. Typical pattern: a trader places a small genuine sell order, then large fake buy orders below the market to create an impression of demand; when others bid up and fill the genuine sell, the fake buys are cancelled. Spoofing is illegal in the US (the 2010 Dodd-Frank Act explicitly prohibits it) and is market manipulation under **UK MAR** (Market Abuse Regulation).

**What it's used for:** For you: understanding why visible order book size is unreliable, and recognising that big players have been caught manipulating gold futures.

**How to use it (key cases):**
1. **Deutsche Bank, UBS and HSBC (January 2018):** the CFTC fined them **$30 million, $15 million and $1.6 million** respectively for spoofing, including in precious-metals futures.
2. **Bank of Nova Scotia (August 2020):** about **$127.4 million** in combined CFTC and DOJ resolutions, including a record **$42 million** CFTC penalty for spoofing and attempted manipulation in gold, silver, platinum and palladium futures (2008–2016), plus a penalty for misleading the CFTC.
3. **JPMorgan (September 2020):** about **$920 million** paid to US authorities over spoofing in precious metals and US Treasury futures spanning roughly 2008–2016, at the time the largest spoofing resolution ever.
4. **JPMorgan traders:** **Gregg Smith** and **Michael Nowak** (head of the precious metals desk) were convicted in August 2022 of fraud, attempted manipulation and spoofing; in August 2023 Smith was sentenced to **two years** in prison and Nowak to **one year and a day**. Earlier, JPMorgan traders John Edmonds and Christian Trunz pleaded guilty.
5. **Merrill Lynch (2019):** about **$25 million** resolution over precious-metals spoofing by its traders. ⏳

**Why it's good (to know):** Shows that regulators do pursue gold manipulation, and that visible depth can be fake.

**Why it's bad / risks:** Retail traders sometimes think they're "reading the order book" when they're reading spoof orders. Conspiracy theories ("gold is permanently suppressed by banks") overreach: spoofing distorts short-term prices; it didn't stop gold rising from ~$1,200 in 2018 to over $5,000 in 2026.

**Expert notes:** Spoofing is detected through order-to-trade ratios, cancellation patterns and trader chats. **Never try it**, even on a small scale: algorithmic traders and individuals have been prosecuted. If you code bots (→ 19), avoid placing orders you don't intend to execute, and don't layer orders to influence price.

**Related:** → 8.30 Other manipulation · → 8.23 Depth & HFT · → 16 Scams & fraud · → 17 UK law

---

## 8.30 — Other manipulation & market abuse

**Level:** 🟠 Advanced

**What it is:** Other practices regulators treat as abuse:
- **Benchmark manipulation:** trading to move a fix or auction price for gain (e.g. the Barclays 2012 gold fix case, → 8.8).
- **Banging the close / marking the close:** heavy trading around settlement to move the settlement price.
- **Front-running:** trading ahead of a client's order using knowledge of it.
- **Wash trades:** trading with yourself to create fake volume.
- **Pump-and-dump / false information:** spreading rumours (e.g. fake "central bank selling" headlines) to move price.
- **Insider dealing** related to commodity derivatives can fall under UK MAR in some cases.

**What it's used for:** Recognising abuse, protecting yourself, and staying on the right side of the law.

**How to use it:**
1. Treat sudden headlines from unverified social accounts with caution; check reputable newswires before trading.
2. Never participate in coordinated "let's all buy at X" groups or share misleading information about gold; under UK MAR, disseminating false or misleading information is market manipulation.
3. If you suspect your broker is front-running or manipulating prices, document it and complain; escalate to the FCA or Financial Ombudsman (→ 17).

**Why it's good:** Knowing the forms of abuse protects your money and your legal position.

**Why it's bad / risks:** Retail traders in Telegram/Discord signal groups can unknowingly join manipulation schemes or be exploited by them (→ 16).

**Expert notes:** Manipulation cases in gold have mostly involved bank traders and benchmarks, not retail traders. Remember the difference between **legal** behaviour that hurts you (big orders triggering stops, market makers widening spreads in news) and **illegal** deception (spoofing, false information, benchmark rigging).

**Related:** → 8.29 Spoofing · → 8.8 LBMA auctions · → 16 Scams · → 17 UK tax & law

---

## 8.31 — How big players execute

**Level:** 🟠 Advanced

**What it is:** Large participants (central banks, ETFs, bullion banks, hedge funds, CTAs, miners, refiners) need to trade size without moving price against themselves. Tools:
- **Algorithms:** TWAP (time-weighted, evenly over a period), VWAP (in line with market volume), POV (a fixed percentage of volume), implementation-shortfall algos.
- **Iceberg orders** on Globex.
- **Block trades and EFPs:** privately negotiated large trades reported to the exchange.
- **OTC London:** direct dealing with bullion banks in spot, forwards and swaps; physical allocated/unallocated gold.
- **LBMA auctions:** central banks and miners often deal at the benchmark price to avoid execution risk.
- **ETF creation/redemption:** authorised participants buy/sell physical gold in London to create or redeem ETF shares.
- **Central banks** often execute via the BIS or bullion banks, discreetly and over long periods.

**What it's used for:** Understanding that most big flows are spread out and hidden, and why some times (auctions, settlement, the London–NY overlap) attract them.

**How to use it:**
1. Don't expect to "see" central bank or ETF buying in real time. Use lagged data: ETF holdings daily, central bank data monthly/quarterly (IMF, World Gold Council), COT weekly (→ 09).
2. Recognise algo footprints: steady one-directional pressure around VWAP during London/NY hours; large volume at settlement and auction times.
3. Example: a fund buys 2,000 GC contracts (200,000 oz, ≈ $750 million at $3,750) via VWAP over a day. If the day trades 250,000 contracts, that's 0.8% of volume, barely visible.

**Why it's good:** Puts your trading in perspective: you're a small fish in an ocean of institutional flow.

**Why it's bad / risks:** Retail narratives about "smart money" overestimate how visible and intentional institutional flows are.

**Expert notes:** CTA (trend-following fund) flows are somewhat predictable from public trend signals and are a known amplifier of gold moves, including the run-up to and crash in January 2026 (as commonly reported). Bank research desks publish CTA positioning estimates. ⏳

**Related:** → 09 Positioning & flow data · → 7.17 VWAP · → 02 Market structure · → 8.32 EFP

---

## 8.32 — EFP & the London–New York spread

**Level:** 🔴 Expert

**What it is:** **EFP (Exchange for Physical)** is a transaction swapping a COMEX futures position for an equivalent spot (loco London) position. The **EFP price** is effectively the futures price minus the London spot price. Normally it reflects interest rates (cost of carry) until the futures delivery date and is a few dollars. When it widens far beyond carry, it signals stress in moving physical gold between London and New York.

**What it's used for:** Arbitrage between London and New York; for chartists, it explains why futures and spot charts diverge.

**How to use it:**
1. Watch the spread between the active COMEX contract and spot. Example: spot $3,750, Feb futures $3,780 two months out. Carry at ~4% annual interest ≈ 3,750 × 0.04 × (2/12) = **$25**. A $30 spread is only $5 above carry; a $100 spread is a dislocation.
2. In dislocations, futures and spot CFDs can move differently; levels drawn on one won't match the other (→ 7.2).
3. Historical episodes: during **early 2025**, fears of US tariffs on bullion pushed the COMEX premium over London to around **$40–60/oz** at times, triggering large shipments of gold to New York and queues for Bank of England vault withdrawals. In **August 2025**, a report that US customs would treat 1 kg and 100 oz bars as tariffable pushed the premium above **$100/oz** briefly, before the White House said gold would not be tariffed and the spread eased. ⏳
4. Also in **March 2020** (COVID), the EFP blew out as flights grounded and refineries closed, making it hard to ship gold to New York.

**Why it's good:** A clean read on physical market stress, often before it shows in headlines.

**Why it's bad / risks:** Arbitrage requires physical logistics, credit lines and bar-size conversions (London's 400 oz bars vs COMEX's 100 oz/kilo bars), so retail traders can't exploit it, and it can stay dislocated longer than expected.

**Expert notes:** Bullion banks that are short futures (hedging London long positions) can suffer heavy losses when the EFP blows out; their forced buying of futures adds to spikes. Watch lease rates (the cost of borrowing physical gold) alongside the EFP.

**Related:** → 7.2 Which chart · → 8.10 Futures months · → 02 Market structure · → 15 History

---

## 8.33 — Practical execution rules for retail

**Level:** 🔵 Beginner

**What it is:** A checklist that turns this section into habits.

**What it's used for:** Cutting execution costs and avoiding avoidable losses.

**How to use it:**
1. **Use an FCA-regulated broker**; read its execution and conflicts policies (→ 04, 8.24).
2. **Trade liquid hours:** prefer 07:00–17:00 UK; avoid 21:00–23:30 (break, rollover, wide spreads) and the first minutes after the Sunday open.
3. **Respect news:** no new market orders from 2 minutes before to ~2–5 minutes after high-impact US data or FOMC unless you have a tested news strategy. Flatten or reduce before events if your stop is tight.
4. **Know your clock:** check DST mismatch weeks and holidays (→ 8.3, 8.14).
5. **Stops:** always use one, server-side; place it beyond obvious levels plus an ATR buffer; avoid stop-limit orders for protection; consider GSLOs for weekend and event risk.
6. **Size for gaps:** assume a stop can slip by 1–2× ATR on weekends and events.
7. **Entries:** prefer limit orders where possible; use market orders to exit when your plan says exit.
8. **Display the ask line** on charts so you know where short stops really trigger.
9. **Log every fill:** intended price, actual price, spread, time, slippage. Review monthly; switch brokers or hours if costs are high.
10. **Check financing:** for spot CFDs held for weeks, overnight funding can exceed spread costs. Compare with futures, ETFs or spread bets for longer holds (→ 03, 04).
11. **Don't overtrade:** fewer, better-timed trades = lower costs.
12. **No manipulation, no signal-group pumping** (→ 8.29, 8.30).

**Why it's good:** Each rule is simple and reduces cost or tail risk with little downside.

**Why it's bad / risks:** None, beyond occasionally missing a move during an excluded window. That's a cheap price for avoiding the worst fills.

**Expert notes:** Professional traders consider execution an essential skill, not an afterthought. A strategy that's barely profitable in backtests usually becomes a loser once real-world execution is added; one with a robust edge survives it.

**Related:** → 20 Routines & checklists · → 12 Risk management · → 04 Brokers & costs · → 06 Event trading

---
