# 07 — Technical Analysis for Gold

> Technical analysis (TA) is the study of price, volume and time on charts to make trading decisions. This section takes you from reading your first candlestick to the expert tools gold traders argue about: market structure, levels, indicators, volume and VWAP, profile, Fibonacci, patterns, Ichimoku, Elliott wave, Wyckoff and "smart money concepts". For every tool it says honestly what the evidence supports, what is widely believed but weak, and what is myth. It ends with what academic research says and how to test any TA idea yourself.
> **Not financial advice.** Most TA rules have no proven edge after costs once you test them honestly, and many retail gold traders lose money trading chart patterns with too much leverage. Use TA as a way to structure risk (where you're wrong, where to exit), not as a crystal ball.

**Contents**
7.1 What TA is (and isn't) · 7.2 Which gold chart to use: spot, futures, CFD · 7.3 Chart types · 7.4 Reading a candlestick · 7.5 Timeframes & multi-timeframe analysis · 7.6 Trend & market structure · 7.7 Support & resistance · 7.8 Round numbers · 7.9 Previous day/week/month highs & lows · 7.10 Moving averages · 7.11 MACD · 7.12 RSI · 7.13 Stochastics · 7.14 ATR & volatility · 7.15 Bollinger Bands · 7.16 Keltner Channels & the squeeze · 7.17 VWAP & anchored VWAP · 7.18 Volume: why spot/CFD volume isn't real · 7.19 Volume profile · 7.20 Market profile (TPO) · 7.21 Fibonacci · 7.22 Pivot points · 7.23 Trendlines & channels · 7.24 Chart patterns · 7.25 Candlestick patterns · 7.26 Divergences · 7.27 Breakouts vs false breakouts · 7.28 Donchian channels & trend-following · 7.29 Ichimoku · 7.30 Elliott wave, Gann & other subjective methods · 7.31 Wyckoff · 7.32 Smart money concepts / ICT · 7.33 Gold-specific chart quirks · 7.34 What the academic evidence says · 7.35 How to test any TA idea objectively · 7.36 Building a simple, honest TA process

---

## 7.1 — What technical analysis is (and isn't)

**Level:** 🟢 Zero

**What it is:** Technical analysis is making trading decisions from the price history itself: charts, levels, indicators calculated from price and volume, and patterns. It contrasts with *fundamental analysis*, which looks at the reasons gold moves: real interest rates, the US dollar, central bank buying, inflation, fear (→ 05). The core belief of TA is that past price behaviour contains information about likely future behaviour, because people (and algorithms) react to price in repeatable ways.

**What it's used for:** Timing entries and exits, deciding where your idea is proven wrong (your *invalidation* or stop level), sizing positions from volatility, and spotting when a market is trending versus ranging.

**How to use it:**
1. Treat TA as a **risk-structuring tool**: it tells you where to put a stop and a target, not whether gold "must" go up.
2. Pick a small toolkit (e.g. market structure + key levels + ATR) and learn it deeply, rather than stacking ten indicators.
3. Write rules down precisely enough that someone else could follow them (→ 7.35).
4. Test the rules on historical gold data before risking money (→ 11).

**Why it's good:** It gives you objective reference points (yesterday's high, the 200-day average) that many other traders also watch. It forces a plan: entry, stop, target. Some TA families (trend-following/time-series momentum) have decent long-run evidence in commodities (→ 7.34).

**Why it's bad / risks:** Most patterns are seen with hindsight. Many indicators are just repackaged price and say the same thing. Beginners "see" patterns that aren't there and trade them with leverage. Gurus sell complexity (→ 16) because it sounds like expertise.

**Expert notes:** Separate three categories in your head: (a) **evidence-backed**: trend-following/momentum over weeks to months, volatility clustering (big moves follow big moves, which makes ATR-based sizing sensible), order clustering at round numbers; (b) **widely believed but weak**: most chart and candlestick patterns, Fibonacci ratios, divergences; (c) **myth or unfalsifiable**: Gann angles, "the market makers are hunting *your* stop", most Elliott wave counts. Professionals mostly use TA for execution and risk, and rely on systematic, tested rules if they use it for signals.

**Related:** → 7.34 Academic evidence · → 7.35 Testing TA objectively · → 05 What moves gold · → 11 Backtesting · → 12 Risk management

---

## 7.2 — Which gold chart to use: spot, futures, CFD

**Level:** 🔵 Beginner

**What it is:** "Gold" on a chart can mean several different price series:
- **Spot XAU/USD**: the over-the-counter (OTC, i.e. bank-to-bank, not on an exchange) price for immediate delivery of gold in London, quoted in US dollars per troy ounce (31.1035 g).
- **COMEX gold futures (GC)**: an exchange-traded contract for 100 troy oz delivered in a future month, on CME Group's COMEX in New York. Futures trade at a small premium to spot that reflects interest rates and storage (*contango*).
- **CFD / spread-bet price**: your UK broker's own quote, usually derived from spot or from the futures contract. Different brokers show slightly different candles.
- **Continuous futures charts**: futures expire, so charting software splices contracts together. A *back-adjusted* chart removes the jump at each roll; an *unadjusted* chart shows real traded prices but with artificial gaps.

**What it's used for:** Choosing the right data matters for levels, gaps, volume and backtests.

**How to use it:**
1. Analyse on the same instrument you trade, or at least know the offset. Example: spot at $3,750.00 and the active futures contract at $3,772.00 means a ~$22 basis (premium); a futures "resistance" at $3,800 is around $3,778 in spot.
2. For **volume and VWAP**, use futures data (→ 7.18). Spot/CFD "volume" is tick count.
3. For backtests over years, use back-adjusted continuous futures or a clean spot series, and check roll dates (→ 8.10).
4. Watch the **weekend gap**: CFD charts may show a gap that the futures chart shows differently, depending on session definitions (→ 8.13).

**Why it's good:** Matching the chart to your instrument avoids "my level didn't work" errors that are really data mismatches.

**Why it's bad / risks:** Broker candles differ: a wick to $3,700.10 on one platform might stop you out while another shows a low of $3,700.60. Different daily-close times (22:00 UK vs midnight) produce different daily candles and so different signals.

**Expert notes:** Many professionals chart the **active COMEX contract** for intraday levels and volume, and LBMA/spot for the macro picture. The futures–spot spread (EFP, → 8.32) can blow out in stress, as it did in early 2025 on US tariff fears, so don't assume a constant offset. For UK traders, also look at **gold in GBP** (XAU/GBP): your returns are in pounds, and a dollar move can hide or exaggerate gold's move in sterling.

**Related:** → 7.18 Volume · → 8.10 Futures roll · → 8.32 EFP · → 03 Instruments · → 18 Tools & data

---

## 7.3 — Chart types

**Level:** 🟢 Zero

**What it is:** Ways to draw price:
- **Line chart**: joins closing prices. Cleanest view of the big trend.
- **Bar (OHLC) chart**: each bar shows Open, High, Low, Close.
- **Candlestick chart**: same information as a bar, with a coloured "body" between open and close (→ 7.4). The most popular.
- **Heikin-Ashi**: averaged candles that smooth noise. The prices shown are **not real traded prices**.
- **Renko / range / point-and-figure**: bricks that only print when price moves a fixed amount, ignoring time.
- **Tick / volume charts**: a new bar every N trades or N contracts (futures only, for meaningful volume).

**What it's used for:** Different views highlight trend (line, Heikin-Ashi, Renko) or detail (candles, bars).

**How to use it:**
1. Start with **candlesticks** for trading and a **line chart of daily closes** to see the big picture.
2. If you use Heikin-Ashi or Renko to read trend, **never** use their prices for entries, stops or backtests.
3. Example: a Heikin-Ashi candle may show a close of $3,742 while the real last price is $3,751, a $9 difference that would ruin a tight-stop backtest.

**Why it's good:** Line charts cut noise and stop you over-reacting to wicks. Candles show intrabar battles.

**Why it's bad / risks:** Backtests on Heikin-Ashi or Renko charts are notorious for showing fake profits because they use synthetic prices and repaint (redraw past bars). This is a common sales trick for "99% win rate" indicators (→ 16).

**Expert notes:** Range bars and tick charts can help scalpers in futures, but the edge comes from the trading rules, not the chart type. If an indicator only "works" on one chart type, be suspicious.

**Related:** → 7.4 Reading a candlestick · → 7.35 Testing TA · → 16 Scams

---

## 7.4 — Reading a candlestick

**Level:** 🟢 Zero

**What it is:** A candle summarises price over one period (1 minute, 1 hour, 1 day…). The **body** spans open to close: usually green/white if close > open (bullish), red/black if close < open (bearish). The thin lines above and below are **wicks** (or shadows) showing the high and low.

**What it's used for:** Seeing who won the period and how hard the fight was.

**How to use it:**
1. Read four numbers: Open, High, Low, Close. Example 1-hour candle: O $3,740, H $3,768, L $3,735, C $3,762. Body = $22 bullish; upper wick $6; lower wick $5; range $33.
2. Ask: where did it close **within its range**? Close location = (C − L) ÷ (H − L) = (3,762 − 3,735) ÷ 33 = 0.82, so it closed in the top 18% of its range: buyers in control.
3. Long upper wick = price was rejected from higher levels; long lower wick = rejection of lower prices.
4. Compare the candle's range with recent average range (ATR, → 7.14). A candle 3× the normal range tells you something happened (often news, → 06).

**Why it's good:** Fast, visual, universal. Close location is a simple, testable number.

**Why it's bad / risks:** One candle is very little information, and its look depends on the timeframe and your broker's session times. A "rejection wick" on the 1-hour chart might be a meaningless blip on the daily.

**Expert notes:** The **close** of higher-timeframe candles (daily, weekly) is watched more than intraday closes. For gold, the "daily close" depends on convention: many CFD platforms close the day at 17:00 New York (22:00 UK in winter); COMEX's official settlement is around 13:30 New York (→ 8.9). Know which one your chart uses.

**Related:** → 7.25 Candlestick patterns · → 7.14 ATR · → 8.9 COMEX settlement

---

## 7.5 — Timeframes & multi-timeframe analysis

**Level:** 🔵 Beginner

**What it is:** The same gold market looks different on a monthly, daily, 4-hour, 1-hour or 5-minute chart. **Multi-timeframe analysis (MTF)** means using a higher timeframe for direction and context, and a lower one for timing.

**What it's used for:** Avoiding the classic mistake of shorting a 5-minute "top" in the middle of a powerful daily uptrend.

**How to use it:**
1. Choose a ratio of roughly 4–6× between timeframes. Common gold stacks: Weekly → Daily → 4H (swing trading); 4H → 1H → 15m (day trading); 1H → 15m → 3m (scalping).
2. **Higher timeframe:** define trend (→ 7.6) and key levels (→ 7.7–7.9).
3. **Middle timeframe:** find the setup (pullback to a level, range break).
4. **Lower timeframe:** trigger the entry and place a tight, logical stop.
5. Example: daily chart in an uptrend, price pulling back to prior resistance at $3,700 (now support). On the 1H chart you wait for a higher low to form at $3,705 and enter on the break of the last 1H swing high at $3,728, stop below $3,698. Risk $30 per oz.

**Why it's good:** Aligns trades with the bigger flow, gives tighter stops and better reward-to-risk.

**Why it's bad / risks:** Lower timeframes are noisier, costs are a bigger share of each trade (a $0.40 spread is 1% of a $40 target but 0.1% of a $400 target), and you can find a "reason" on some timeframe to justify any trade.

**Expert notes:** Evidence for momentum in commodities is strongest at **weekly-to-monthly horizons** (→ 7.34). Intraday gold is dominated by news, flows and noise; the edge there, if any, usually comes from execution and level reactions, and costs dominate. Beginners do better starting on 4H/daily charts.

**Related:** → 7.6 Trend & structure · → 8.7 Volatility by hour · → 10 Strategies

---

## 7.6 — Trend & market structure

**Level:** 🔵 Beginner

**What it is:** *Market structure* describes trend using swing points. A **swing high** is a peak with lower highs either side; a **swing low** is the opposite.
- **Uptrend:** higher highs (HH) and higher lows (HL).
- **Downtrend:** lower highs (LH) and lower lows (LL).
- **Range:** highs and lows roughly flat.
- **Break of structure (BOS):** price breaks the last swing in the trend direction (continuation).
- **Change of character (CHoCH) / market structure shift:** price breaks the last swing *against* the trend: a first warning, not proof, of reversal.

**What it's used for:** Defining trend objectively, placing stops behind swing points, and spotting when a trend is failing.

**How to use it:**
1. Define a swing mechanically (e.g. a high with 2 lower highs on each side, a "fractal") so you're consistent.
2. Uptrend example on the daily: lows $3,520 → $3,610 → $3,680; highs $3,700 → $3,790 → $3,860. HH/HL intact.
3. Long bias while the last higher low ($3,680) holds. A daily close below $3,680 = structure break: stop taking longs, consider the trend over.
4. Place stops just beyond the swing that invalidates the idea, adding a buffer (e.g. 0.25–0.5× ATR) because obvious swing points attract stops (→ 8.22).

**Why it's good:** Simple, visual, works on any timeframe, and directly links to trend-following logic, which has the best evidence of any TA family.

**Why it's bad / risks:** Swing definitions are subjective unless coded. Ranges produce many false "breaks of structure". In fast gold markets (e.g. the 30 January 2026 fall of roughly 9–10% from near-record highs), structure can break by hundreds of dollars before your stop fills.

**Expert notes:** Professionals often define trend with a moving average slope or a lookback return (e.g. "price above its level 12 months ago") because it's easier to test than swing labels. Structure is best used as an **invalidation tool**: "if this low breaks, I'm wrong." The SMC/ICT vocabulary (BOS, CHoCH) is just relabelled classic Dow-theory swing analysis (→ 7.32).

**Related:** → 7.10 Moving averages · → 7.28 Donchian & trend-following · → 7.32 SMC/ICT · → 8.22 Stop runs

---

## 7.7 — Support & resistance

**Level:** 🔵 Beginner

**What it is:** **Support** is a price area where falling prices have repeatedly stopped; **resistance** is where rising prices have stalled. They exist because orders and memories cluster there: traders who bought at $3,700 and saw it fall may sell when it comes back "to get out at break-even"; those who missed the bounce may buy there next time. When resistance breaks, it often becomes support (**role reversal / polarity**).

**What it's used for:** Placing entries, stops and targets; judging how far price can run.

**How to use it:**
1. Draw **zones, not lines**: e.g. $3,695–$3,705, not $3,700.00 exactly. Gold often overshoots by a few dollars.
2. Start on the higher timeframe (weekly/daily). Mark levels with multiple clear touches, sharp reactions, or big volume (→ 7.19).
3. Prioritise: recent > old; levels with strong rejection > levels price drifted through; round numbers (→ 7.8) and prior day/week highs-lows (→ 7.9).
4. Example: gold tested $3,860–$3,870 three times and fell $80+ each time. It finally closes the week at $3,905. Plan: buy a pullback into $3,860–$3,875 with a stop below $3,840, targeting the next resistance.
5. Keep only 3–6 levels on the chart. If everything is a level, nothing is.

**Why it's good:** There is real evidence (from FX research such as Osler, 2000) that published support and resistance levels predict intraday trend interruptions better than chance, likely because orders cluster there.

**Why it's bad / risks:** Easy to draw after the fact; levels drawn in hindsight look perfect. Obvious levels attract stop clusters, so price frequently spikes through before reversing (→ 7.27, 8.22). A level "holding" is less predictive than it looks once you count all the times you'd have been stopped out.

**Expert notes:** Treat a level as a **place where something should happen**, then let price action decide which way. Strong levels in gold often line up with options strikes, round numbers and prior auction/value areas. Count failures too: keep a log of every level you draw and whether it held, so your confidence is based on your data.

**Related:** → 7.8 Round numbers · → 7.9 Previous highs/lows · → 7.19 Volume profile · → 8.22 Stop runs

---

## 7.8 — Round numbers & psychological levels

**Level:** 🔵 Beginner

**What it is:** Prices ending in 00 or 50 (e.g. $3,700, $3,750, $4,000) and especially "big figures" like $4,000 or $5,000 attract attention, orders and media headlines.

**What it's used for:** Anticipating where reactions, stops and take-profits cluster.

**How to use it:**
1. Mark the nearest $50 and $100 levels on your intraday chart, and $500/$1,000 milestones on the weekly.
2. Expect **take-profit orders at** the round number (price stalls just before it) and **stop orders just beyond** it (price can accelerate once it's breached).
3. Don't put your own stop exactly at a round number. Example: long from $3,762, instead of a stop at $3,750.00, use $3,743 (beyond the cluster plus a buffer).
4. For targets, aim slightly before the round number: sell at $3,797 rather than $3,800.

**Why it's good:** This is one of the better-evidenced TA ideas. Research on FX order books (Osler, 2003, using a bank's actual orders) found take-profit orders cluster at round numbers and stop-loss orders cluster just beyond them, which explains why trends tend to reverse at round numbers and accelerate after crossing them. Gold, traded heavily by the same banks and algos, plausibly behaves similarly, though gold-specific studies are scarce.

**Why it's bad / risks:** Everyone knows about round numbers, so the effect is small and noisy. Big-figure breaks ($4,000, $5,000) are often headline-driven, with fast whipsaws either side.

**Expert notes:** In 2025–26 gold crossed several "historic" figures ($3,000, $4,000, $5,000) in quick succession, and media coverage around each pulled in late retail buyers. ⏳ Options open interest also tends to concentrate at round strikes, which can add to "pinning" near expiry (→ 8.11).

**Related:** → 7.7 Support & resistance · → 8.22 Stop runs · → 8.11 Options expiry

---

## 7.9 — Previous day/week/month highs & lows, and session levels

**Level:** 🔵 Beginner

**What it is:** Objective reference levels everyone can see: **PDH/PDL** (previous day high/low), **PWH/PWL** (week), **PMH/PML** (month), the **Asian session range**, the **opening range** (first 15–60 minutes of London or New York), and the prior day's **settlement/close**.

**What it's used for:** Intraday traders use them as targets, breakout triggers and stop locations, because they're where many stops sit (above highs for shorts, below lows for longs).

**How to use it:**
1. Each morning, plot PDH, PDL, prior close, PWH, PWL and the Asia range (roughly 23:00–07:00 UK).
2. Example: PDH $3,788, PDL $3,741, Asia range $3,752–$3,771. London opens and pushes above $3,771.
3. Scenario A (**acceptance**): price holds above $3,771 for several 15-minute closes → target PDH $3,788.
4. Scenario B (**sweep and fail**): price spikes to $3,790 (above PDH), triggers buy stops, then closes back below $3,788 → possible short back to the Asia high $3,771 or the range middle.
5. Decide in advance which behaviour you'll trade. Don't flip-flop in real time.

**Why it's good:** Unambiguous, quick to plot, widely watched. Easy to test historically (→ 7.35) because there's no drawing judgement.

**Why it's bad / risks:** Being widely watched means the first move through these levels often fails (→ 7.27). On news days, levels are blown through with no reaction.

**Expert notes:** Define "day" consistently: for gold, the futures trading day runs 18:00–17:00 New York time, so "previous day high" on a CFD chart closing at midnight UK may differ from the futures one. Opening-range and previous-range breakouts are classic day-trading tests: run them yourself on several years of data before trusting them.

**Related:** → 7.27 Breakouts vs false breakouts · → 8.2 The 24-hour cycle · → 8.22 Stop runs

---

## 7.10 — Moving averages

**Level:** 🔵 Beginner

**What it is:** A moving average (MA) is the average closing price over the last N bars, recalculated each bar.
- **SMA (simple):** equal weight. 20-day SMA = sum of last 20 closes ÷ 20.
- **EMA (exponential):** more weight on recent prices; reacts faster. Weight α = 2 ÷ (N + 1), so a 20-EMA uses α = 0.095.
- Popular gold settings: 20, 50, 100 and 200 periods on the daily chart; 20/50 EMAs intraday.

**What it's used for:** Trend direction (slope, price above/below), dynamic support/resistance, and crossover signals.

**How to use it:**
1. **Trend filter:** only take longs when price is above a rising 200-day MA; only shorts below a falling one.
2. **Crossovers:** "golden cross" = 50-day crosses above 200-day; "death cross" = below. These are slow, lagging signals.
3. **Pullbacks:** in strong trends, gold often pulls back to the 20- or 50-day MA.
4. EMA update example: yesterday's 20-EMA $3,700, today's close $3,760. New EMA = 3,700 + 0.095 × (3,760 − 3,700) = 3,700 + 5.7 = $3,705.70.

**Why it's good:** Simple, objective, easy to test. A moving-average or lookback-return trend filter is the backbone of trend-following, which has the strongest long-run evidence among TA methods (→ 7.34).

**Why it's bad / risks:** MAs lag. In ranges, crossovers whipsaw repeatedly, with each false signal costing spread and slippage. "Optimising" the length (finding that a 37-day MA worked best in the past) is classic overfitting.

**Expert notes:** Pros rarely use a single MA crossover; they use several lookbacks (e.g. 1, 3, 6, 12 months) and volatility-scaled position sizes. The 200-day MA is a self-fulfilling reference for many funds and media, so reactions near it are common but not reliable. Test robustness: if 50/200 works but 45/190 and 55/210 don't, the "edge" is noise.

**Related:** → 7.11 MACD · → 7.28 Trend-following · → 7.35 Testing · → 11 Backtesting

---

## 7.11 — MACD

**Level:** 🟡 Intermediate

**What it is:** MACD (Moving Average Convergence Divergence, Gerald Appel, late 1970s) measures momentum as the gap between two EMAs:
- **MACD line** = 12-EMA − 26-EMA.
- **Signal line** = 9-EMA of the MACD line.
- **Histogram** = MACD − Signal.

**What it's used for:** Identifying momentum direction and shifts, crossovers, and divergences (→ 7.26).

**How to use it:**
1. Example: 12-EMA $3,752, 26-EMA $3,735 → MACD = +17. Signal = 12 → histogram = +5 (momentum positive and rising).
2. **Zero-line:** MACD above zero = short-term average above long-term = up-trend bias.
3. **Signal-line cross:** MACD crossing above signal = momentum turning up. Use it only in the direction of the higher-timeframe trend.
4. **Histogram shrinking** while price makes new highs = momentum fading (a warning, not a sell signal).

**Why it's good:** Combines trend and momentum in one visual; widely used, so it's a common language.

**Why it's bad / risks:** It's just a difference of moving averages: it lags and whipsaws in ranges like any MA system. Default 12/26/9 settings come from tradition (originally daily stock charts), not proof of optimality for gold.

**Expert notes:** MACD is a *band-pass filter* of price: it adds no information that price doesn't already contain. Normalise it (divide by price or ATR) if comparing across years, because $17 of MACD meant much more at gold $1,200 than at $3,700. If you use MACD crossovers as a system, test them with costs; they typically perform like a plain MA crossover.

**Related:** → 7.10 Moving averages · → 7.26 Divergences · → 7.12 RSI

---

## 7.12 — RSI (Relative Strength Index)

**Level:** 🔵 Beginner

**What it is:** RSI (J. Welles Wilder, 1978) is a 0–100 momentum oscillator comparing average gains with average losses over N periods (usually 14). RSI = 100 − 100 ÷ (1 + RS), where RS = average gain ÷ average loss (Wilder's smoothing).

**What it's used for:** Gauging momentum; flagging "overbought" (traditionally >70) and "oversold" (<30); spotting divergences.

**How to use it:**
1. Worked example: average gain over 14 days $12, average loss $8 → RS = 1.5 → RSI = 100 − 100 ÷ 2.5 = **60**.
2. **Don't short just because RSI > 70.** In strong gold uptrends (e.g. 2024–early 2026), daily RSI stayed above 70 for long stretches while price kept rising.
3. Use regime ranges instead: in uptrends RSI tends to hold 40–50 on pullbacks and reach 70–80+; in downtrends it caps around 50–60.
4. A short-horizon "mean reversion" use: in a confirmed uptrend, buy when 2-period RSI drops below 10 and exit on a bounce. This is testable; test it on gold with costs before believing it.

**Why it's good:** Bounded scale makes it easy to compare; useful to spot exhaustion and momentum regimes.

**Why it's bad / risks:** "Overbought" is the most expensive word in beginner trading: fading a strong gold trend because RSI is high has wiped out many accounts. RSI signals are highly sensitive to the period and thresholds.

**Expert notes:** Extreme RSI readings in gold have historically more often signalled **strong momentum** than imminent reversal; momentum tends to persist at multi-week horizons. Use RSI mainly as a momentum-regime and pullback-depth tool. Short-term mean-reversion edges, where they exist, are small and get eaten by spreads on CFDs.

**Related:** → 7.13 Stochastics · → 7.26 Divergences · → 7.34 Evidence

---

## 7.13 — Stochastics

**Level:** 🟡 Intermediate

**What it is:** The Stochastic oscillator (popularised by George Lane) shows where the close sits within the recent high–low range: **%K = (Close − Lowest Low N) ÷ (Highest High N − Lowest Low N) × 100**, usually N = 14, with **%D** = 3-period average of %K. "Slow" stochastics smooth it further.

**What it's used for:** Timing pullback entries in trends; flagging overbought (>80) / oversold (<20) in ranges.

**How to use it:**
1. Example: close $3,760, 14-period low $3,680, high $3,800 → %K = (3,760 − 3,680) ÷ (3,800 − 3,680) × 100 = 80 ÷ 120 × 100 = **66.7**.
2. **In a range** (flat MAs, clear horizontal support/resistance), %K crossing up from below 20 near support can time a long.
3. **In a trend**, use only signals in the trend direction: in an uptrend, buy when stochastics turn up from below 20–30 on a pullback; ignore "overbought" sells.

**Why it's good:** Very responsive, good for timing within a known context.

**Why it's bad / risks:** Extremely noisy on lower timeframes, many false signals, and it pins at extremes in trends. Redundant with RSI: don't use both and call it "confirmation".

**Expert notes:** Stochastics and RSI are near-duplicates (both momentum normalised to a range). Use one. Indicator "confluence" between correlated indicators is false confidence.

**Related:** → 7.12 RSI · → 7.36 Building a process

---

## 7.14 — ATR & volatility

**Level:** 🔵 Beginner

**What it is:** **True Range** for a bar = the largest of: High − Low; |High − previous Close|; |Low − previous Close| (this captures gaps). **ATR (Average True Range, Wilder)** = average of True Range over N bars (usually 14). It measures how far gold typically moves per bar, in dollars.

**What it's used for:** Setting stops and targets relative to current volatility, sizing positions, and recognising regime changes (quiet vs wild).

**How to use it:**
1. Read today's daily ATR(14). Example (illustrative): $60.
2. **Stop:** place stops at a multiple of ATR beyond your level, e.g. 1.5 × $60 = $90. Long at $3,750 → stop $3,660.
3. **Size:** risk a fixed amount per trade. Account £10,000, risking 1% ≈ £100 ≈ $130 (at an illustrative GBP/USD of 1.30). Position = $130 ÷ $90 per oz ≈ **1.4 oz** (on a 1-oz-per-unit CFD).
4. **Regime:** when ATR doubles, halve your size so your £ risk stays constant.
5. **Targets:** a 4-hour bar rarely covers several daily ATRs; set intraday targets accordingly.

**Why it's good:** Volatility clustering is one of the most robust facts in finance: high-volatility periods tend to follow high-volatility periods. Volatility-scaled sizing is used by most professional trend followers and reduces the chance that one wild day wipes you out.

**Why it's bad / risks:** ATR is backward-looking. Scheduled news (US CPI, payrolls, FOMC → 06) and shocks can produce moves many times ATR in minutes. ATR in dollars grows as price rises, so compare it as a % of price over long periods.

**Expert notes:** Gold's volatility regime changed markedly in 2025–26: daily moves of several percent became common around the January 2026 peak and sell-off. ⏳ Professionals often use implied volatility from options (e.g. the Cboe Gold ETF Volatility Index, GVZ, based on GLD options) alongside ATR, because implied vol looks forward and spikes before known events. Use ATR as the default stop/sizing engine; it's one of the least controversial TA tools.

**Related:** → 12 Position sizing · → 7.15 Bollinger Bands · → 06 Event trading · → 8.21 Slippage

---

## 7.15 — Bollinger Bands

**Level:** 🟡 Intermediate

**What it is:** Bollinger Bands (John Bollinger, 1980s) are a 20-period SMA with bands 2 standard deviations above and below. **Bandwidth** = (Upper − Lower) ÷ Middle; **%B** = where price sits within the bands.

**What it's used for:** Measuring relative high/low and volatility; spotting "squeezes" (low volatility) that often precede bigger moves.

**How to use it:**
1. Example: 20-SMA $3,740, standard deviation $30 → upper $3,800, lower $3,680. Bandwidth = 120 ÷ 3,740 ≈ **3.2%**.
2. **Range regime:** touches of the outer bands near support/resistance can be fade opportunities, with stops beyond the level.
3. **Trend regime:** "walking the band": price hugging the upper band is a sign of strength, not a sell signal.
4. **Squeeze:** bandwidth at a 6-month low suggests volatility will expand; prepare a breakout plan both ways (→ 7.16, 7.27).

**Why it's good:** Adapts to volatility automatically; a clear visual of "stretched" vs "normal".

**Why it's bad / risks:** Price returns are fat-tailed, so "2 standard deviations should contain 95%" is untrue for gold: closes outside the bands are far more frequent than normal-distribution maths suggests. Fading band touches in a trend is a common way to lose.

**Expert notes:** The squeeze idea rests on volatility mean-reversion (low volatility tends to be followed by higher volatility), which is well documented, but direction is not predicted. Treat squeezes as "something will happen soon", then let a breakout rule choose the side.

**Related:** → 7.16 Keltner & squeeze · → 7.14 ATR · → 7.27 Breakouts

---

## 7.16 — Keltner Channels & the squeeze

**Level:** 🟡 Intermediate

**What it is:** Keltner Channels (modern version popularised by Linda Raschke) are an EMA (often 20) with bands at a multiple of ATR (often 1.5–2 × ATR). Because ATR is smoother than standard deviation, the channels are steadier than Bollinger Bands. The **"squeeze"** (popularised by John Carter) is when Bollinger Bands contract *inside* the Keltner Channels, a sign of compressed volatility.

**What it's used for:** Trend-following pullbacks and breakouts, and volatility-compression setups.

**How to use it:**
1. Example: 20-EMA $3,740, ATR(10) $45, multiplier 2 → bands $3,650 / $3,830.
2. **Trend use:** in an uptrend, buy pullbacks to the middle EMA; closes above the upper band show strong momentum.
3. **Squeeze use:** when the Bollinger Bands (e.g. ±$55 from the mean) sit inside the Keltner bands (±$90), wait. When Bollinger expands back outside Keltner, take the breakout in the direction of the close, with a stop on the other side of the range.

**Why it's good:** Steadier channels, fewer false "outside the band" signals than Bollinger; a clear rule for volatility compression.

**Why it's bad / risks:** The squeeze fires often; many breakouts fail (→ 7.27). Gold squeezes before scheduled data (e.g. US CPI) often resolve with a spike in both directions.

**Expert notes:** Squeeze breakouts are a volatility-timing tool. On gold, check whether the squeeze sits just before a known event (→ 06): pre-event compression is not "accumulation", just traders waiting.

**Related:** → 7.15 Bollinger Bands · → 7.14 ATR · → 06 Event trading

---

## 7.17 — VWAP & anchored VWAP

**Level:** 🟡 Intermediate

**What it is:** **VWAP (Volume-Weighted Average Price)** = Σ(price × volume) ÷ Σ(volume) from a starting point, usually the start of the trading session. It's the average price paid per contract. **Anchored VWAP (AVWAP)**, popularised by Brian Shannon, starts the calculation from a chosen event: a major high or low, a news release, the start of the week or month.

**What it's used for:** Institutions use VWAP as an execution benchmark ("did we buy better than average?"). Traders use it as a fair-value line: above VWAP, buyers since the anchor are in profit on average; below, they're losing.

**How to use it:**
1. Example: 100 contracts trade at $3,750, 300 at $3,760, 100 at $3,770. VWAP = (375,000 + 1,128,000 + 377,000) ÷ 500 = 1,880,000 ÷ 500 = **$3,760**.
2. **Use futures volume** (→ 7.18). A VWAP built from CFD tick counts is an approximation.
3. Intraday: in a trend day, price stays on one side of session VWAP; pullbacks to it can be entries. In range days, price oscillates around it.
4. Anchor AVWAPs from: the last major swing low/high, the CPI or FOMC candle, the start of the year. Example: AVWAP from the 30 January 2026 crash low shows the average cost of everyone who bought since; reclaiming it showed buyers back in control.
5. Standard-deviation bands around VWAP can define stretched intraday moves.

**Why it's good:** It's tied to real money: VWAP is actually used by execution desks, so it's a meaningful reference, not just a formula.

**Why it's bad / risks:** Session VWAP depends on where the "session" starts (Globex 18:00 New York vs London open), so different traders see different values. Anchor choice is subjective and can be cherry-picked in hindsight.

**Expert notes:** Big orders executed via VWAP algorithms spread their buying over the day (→ 8.31). That's why VWAP can act as a magnet on quieter days. Little academic work tests VWAP as a *signal*; treat its value as context and execution benchmarking.

**Related:** → 7.18 Volume · → 7.19 Volume profile · → 8.31 How big players execute

---

## 7.18 — Volume: why spot/CFD volume isn't real volume

**Level:** 🟡 Intermediate

**What it is:** Volume is the number of units traded. Spot gold trades **OTC** (bank to bank and through electronic platforms), so there is **no central tape**: nobody sees total spot volume in real time. What your CFD platform (e.g. MT4/MT5) shows as "volume" is usually **tick volume**: the number of price changes from that broker's feed, not ounces traded. **COMEX futures** report real contract volume and **open interest** (contracts outstanding).

**What it's used for:** Confirming breakouts, volume profile, VWAP, and judging participation.

**How to use it:**
1. Use **COMEX GC volume** (each contract = 100 oz) for volume-based analysis. Many charting platforms supply it; real-time CME data may need a paid subscription. ⏳
2. Treat CFD tick volume as a rough activity proxy only. It correlates with real activity in broad strokes (busy hours have more ticks) but has no absolute meaning and differs by broker.
3. Read **open interest (OI)**: rising price + rising OI = new longs entering (trend fuel); rising price + falling OI = short covering (can fade). Check it daily, not intraday.
4. Watch for **roll volume**: around roll periods (→ 8.10), volume shifts from one contract month to the next, which can make a single-month chart's volume look like a collapse.
5. Weekly **Commitments of Traders** data shows who holds the OI (→ 09).

**Why it's good:** Real futures volume and OI give genuine information about participation that spot charts can't.

**Why it's bad / risks:** Traders apply stock-market volume rules ("breakout on high volume") to CFD tick volume and think they're analysing real flows. Even futures volume is only part of the market: London OTC (cleared through LBMA members) is much larger in notional terms than COMEX.

**Expert notes:** LBMA publishes daily clearing statistics and periodic trade-reporting data, which show London's scale but not intraday flow. Total market volume is also split across Shanghai (SGE/SHFE), ETFs and other exchanges. For practical intraday work, COMEX GC volume is the best widely available proxy.

**Related:** → 7.19 Volume profile · → 7.17 VWAP · → 09 Positioning data · → 02 Market structure

---

## 7.19 — Volume profile

**Level:** 🟠 Advanced

**What it is:** A volume profile is a sideways histogram showing **how much volume traded at each price** over a period (a day, a week, a range, or from an anchor). Key terms:
- **POC (Point of Control):** the price with the most volume.
- **Value Area (VA):** the price band containing ~70% of the volume, bounded by **VAH** (value area high) and **VAL** (value area low).
- **HVN / LVN:** high-volume nodes (prices where the market spent time and "agreed") and low-volume nodes (prices it rejected or moved through fast).

**What it's used for:** Finding levels based on where business actually got done, instead of where lines look nice.

**How to use it:**
1. Use COMEX futures volume (→ 7.18).
2. Plot yesterday's profile: e.g. POC $3,748, VAH $3,766, VAL $3,731.
3. **Opening outside value**: if gold opens above $3,766 and holds, the market is "accepting" higher prices → look for continuation. If it opens above and falls back inside value, there's a well-known tendency (the "80% rule" in Market Profile lore) to rotate to the other side of value. Treat that percentage as folklore until you test it.
4. **LVNs** act as fast "air pockets": price tends to move quickly through them; **HVNs** act as magnets/stalling zones.
5. Composite profiles over weeks show bigger structure (e.g. a multi-week balance area between $3,650 and $3,800).

**Why it's good:** Based on real transactions. Gives logical stop locations (beyond LVNs or outside value) and targets (POCs).

**Why it's bad / risks:** Requires good futures data. Many retail tools build profiles from CFD tick volume, which is a rough approximation. Profiles shift constantly; much of the "proof" shown online is hindsight.

**Expert notes:** Volume profile describes the past auction; it's context, not prediction. The best use is combining "where did the market agree on value?" with the current day's behaviour (accepting or rejecting a new price area). Few academic studies test profile-based rules; the evidence base is mostly practitioner experience.

**Related:** → 7.20 Market profile · → 7.17 VWAP · → 7.7 Support & resistance

---

## 7.20 — Market profile (TPO)

**Level:** 🟠 Advanced

**What it is:** Market Profile, developed by J. Peter Steidlmayer at the Chicago Board of Trade in the 1980s, organises price by **time** rather than volume. Each 30-minute period gets a letter (a **TPO**, time price opportunity) at every price it traded. The result is a distribution showing where the market spent time. Concepts: **initial balance** (first hour's range), **value area**, **single prints** (prices touched in only one period = fast moves), **poor highs/lows** (flat tops/bottoms suggesting unfinished business), and day types (trend day, normal day, neutral day…).

**What it's used for:** Reading the market as a two-sided **auction**: price moves to find buyers and sellers; when it finds both, it balances; when one side dominates, it trends.

**How to use it:**
1. Decide your session (e.g. the traditional COMEX "day session" 08:20–13:30 New York, or the full Globex day).
2. Note the initial balance. Example: first hour $3,740–$3,760. A break and hold above $3,760 with range extension suggests a trend day; repeated failures to extend suggest a range day.
3. Mark single prints and poor highs/lows from prior days as potential targets.
4. Combine with the volume profile (→ 7.19): TPO tells you time, volume tells you size.

**Why it's good:** A coherent theory of *why* prices move (auction logic) rather than an arbitrary pattern. Encourages thinking in scenarios.

**Why it's bad / risks:** Steep learning curve, lots of jargon, and designed for pit/day-session markets. Gold now trades nearly 24 hours, so the "day" definition is fuzzy. Many profile "rules" lack rigorous testing.

**Expert notes:** Practitioners who use profile well use it for **context and trade location** (where to enter, where you're wrong), not as a standalone signal. If you can't define a rule precisely enough to test it, use it only as context.

**Related:** → 7.19 Volume profile · → 8.9 COMEX hours · → 7.31 Wyckoff

---

## 7.21 — Fibonacci retracements & extensions

**Level:** 🔵 Beginner

**What it is:** Tools that draw levels at ratios derived from the Fibonacci sequence: **retracements** at 23.6%, 38.2%, 50% (not a Fibonacci ratio, added by tradition), 61.8% and 78.6% of a prior move; **extensions** at 127.2%, 161.8%, 261.8%.

**What it's used for:** Guessing how far a pullback might go before the trend resumes, and where a move might end.

**How to use it:**
1. Example: swing low $3,500 to swing high $3,900 (a $400 move).
2. Retracements: 38.2% → 3,900 − 152.8 = **$3,747.20**; 50% → **$3,700**; 61.8% → 3,900 − 247.2 = **$3,652.80**.
3. Extensions from the low: 127.2% → 3,500 + 508.8 = **$4,008.80**; 161.8% → 3,500 + 647.2 = **$4,147.20**.
4. Use Fib levels only where they **coincide** with something objective (prior resistance-turned-support, a round number, a value area). In the example, the 50% retrace at $3,700 being a round number and prior resistance is more meaningful than the ratio.

**Why it's good:** Gives a structured way to think about pullback depth: shallow (~38%) in strong trends, deep (~62%) in weak ones. Widely watched, so small self-fulfilling reactions are possible.

**Why it's bad / risks:** There's no robust peer-reviewed evidence that Fibonacci ratios are special in markets. With five or six levels per swing, and many possible swings, price is *always* near some Fib level, so it always seems to "work" in hindsight. Swing choice is subjective.

**Expert notes:** Category (b): widely believed, weak evidence. Pullbacks in trends do commonly retrace "about a third to two-thirds", but you can say that without the golden ratio. If you use Fibs, fix the rules (which swing, which level, what confirmation) and test them against random levels: if random levels at similar spacing perform the same, the Fib ratio adds nothing.

**Related:** → 7.7 Support & resistance · → 7.30 Elliott wave · → 7.35 Testing TA

---

## 7.22 — Pivot points

**Level:** 🔵 Beginner

**What it is:** Floor-trader pivots are levels calculated from the previous period's High (H), Low (L) and Close (C):
- **Pivot (P)** = (H + L + C) ÷ 3
- **R1** = 2P − L; **S1** = 2P − H
- **R2** = P + (H − L); **S2** = P − (H − L)
Variants: Camarilla, Woodie, Fibonacci pivots; weekly and monthly pivots.

**What it's used for:** Quick, objective intraday reference levels, especially popular in FX and gold CFD trading.

**How to use it:**
1. Example: yesterday H $3,780, L $3,700, C $3,760.
2. P = (3,780 + 3,700 + 3,760) ÷ 3 = 11,240 ÷ 3 = **$3,746.67**.
3. R1 = 2 × 3,746.67 − 3,700 = **$3,793.33**; S1 = 7,493.33 − 3,780 = **$3,713.33**.
4. R2 = 3,746.67 + 80 = **$3,826.67**; S2 = 3,746.67 − 80 = **$3,666.67**.
5. Bias: trading above P = mildly bullish; R1/S1 are first targets or fade zones.

**Why it's good:** Fully objective, everyone with the same H/L/C gets the same levels, easy to backtest.

**Why it's bad / risks:** Depends on the daily candle definition: a broker closing at 22:00 UK and one closing at midnight produce different pivots. Pivots ignore market structure; on trend days they're simply run over.

**Expert notes:** Pivots were born in the pits, where the "day" was well defined. For gold, use the session your peers use (many use the New York 17:00 close). Evidence for pivots as standalone signals is thin; their main value is providing objective levels for a tested rule set.

**Related:** → 7.9 Previous day levels · → 7.7 Support & resistance · → 8.3 UK time & DST

---

## 7.23 — Trendlines & channels

**Level:** 🔵 Beginner

**What it is:** A **trendline** connects two or more swing lows (uptrend) or swing highs (downtrend). A **channel** adds a parallel line on the other side. Breaks of trendlines are taken as warnings of trend change.

**What it's used for:** Visualising trend slope, finding pullback entries, and spotting acceleration or exhaustion.

**How to use it:**
1. Draw from clear swing points, using wicks or bodies consistently. Two points make a line; a third touch "validates" it.
2. Example: an uptrend line from $3,520 (day 1) to $3,610 (day 21) rises $4.50/day; projected at day 41 ≈ $3,700. A pullback to ~$3,700 that holds is a potential long.
3. A **break** means the trend has slowed, not necessarily reversed: often price moves sideways instead.
4. Steep lines break often; lines at 30–45° on a log chart tend to last longer.

**Why it's good:** Intuitive and gives a dynamic level that adapts to trend speed.

**Why it's bad / risks:** Highly subjective: two traders will draw different lines on the same chart. Lines are redrawn after each break ("the trendline was really this one"), which destroys their value. Logarithmic vs linear scale changes the line on long-term gold charts.

**Expert notes:** Use a **log scale** for multi-year gold charts (moves from $1,000 to $2,000 and $2,000 to $4,000 are both +100%). Trendline breaks are hard to test because the lines are subjective; if you want to systematise, replace them with regression channels or MA slopes.

**Related:** → 7.6 Market structure · → 7.24 Chart patterns · → 7.10 Moving averages

---

## 7.24 — Chart patterns

**Level:** 🟡 Intermediate

**What it is:** Recurring price shapes believed to predict continuation or reversal:
- **Reversal:** head-and-shoulders (and inverse), double/triple top or bottom, rounding tops/bottoms.
- **Continuation:** flags, pennants, rectangles, ascending/descending triangles, cup-and-handle.
- **Either:** symmetrical triangles, rising/falling wedges.
Each has a "measured move" target, typically the pattern height projected from the breakout.

**What it's used for:** Framing trades with a clear trigger (the breakout of the neckline or boundary), stop (other side of the pattern) and target.

**How to use it:**
1. Example (head-and-shoulders top): left shoulder $3,880, head $3,950, right shoulder $3,885, neckline $3,800. Height = 3,950 − 3,800 = $150. Breakdown target = 3,800 − 150 = **$3,650**.
2. Trigger: a daily close below the neckline (not just a wick).
3. Stop: above the right shoulder ($3,890) or, more tightly, back above the neckline with a buffer.
4. Check reward-to-risk: entry $3,795, stop $3,890 (risk $95), target $3,650 (reward $145) → about 1.5:1.
5. Expect failure often; plan what you'll do if price returns inside the pattern.

**Why it's good:** Packages entry, stop and target into one picture. Flags and pullback-continuation patterns align with trend-following, which has better evidence.

**Why it's bad / risks:** Pattern recognition is subjective and heavily biased by hindsight; you remember the textbook successes. Many "patterns" are noise. Measured-move targets are rules of thumb, not laws.

**Expert notes:** Academic evidence is mixed. Lo, Mamaysky & Wang (2000) used automated pattern recognition on US stocks and found some patterns carried a little incremental information, but that doesn't equal profit after costs. Widely-quoted pattern success rates (e.g. from Thomas Bulkowski's encyclopaedias) are based mostly on US stocks and aren't peer-reviewed. For gold specifically, rigorous pattern studies are scarce. Code your pattern definitions and test them (→ 7.35, 11).

**Related:** → 7.27 Breakouts vs false breakouts · → 7.23 Trendlines · → 7.34 Evidence

---

## 7.25 — Candlestick patterns

**Level:** 🔵 Beginner

**What it is:** Named one- to three-candle formations from Japanese rice trading traditions (popularised in the West by Steve Nison): **doji** (open ≈ close, indecision), **hammer / shooting star / pin bar** (long wick rejection), **bullish/bearish engulfing** (body engulfs the prior body), **inside bar** (range inside the prior bar), **morning/evening star**, **three soldiers/crows**.

**What it's used for:** Short-term reversal or continuation triggers at levels.

**How to use it:**
1. Only consider a pattern **at a pre-marked level** (support/resistance, prior day high/low). Context beats shape.
2. Example: gold drops to support at $3,700, prints a 4-hour hammer: low $3,692, close $3,718 (close location (3,718 − 3,692) ÷ range near the top). Entry above the hammer high $3,722, stop below $3,690, risk $32.
3. **Inside bar** breakouts: buy a break above the mother bar's high, sell a break below its low, stop on the other side.
4. Prefer higher timeframes (4H, daily): intraday candles in gold are dominated by noise and news spikes.

**Why it's good:** Simple, visual triggers that define risk tightly.

**Why it's bad / risks:** Evidence that candlestick patterns predict returns on their own is weak. Marshall, Young & Rose (2006), testing candlestick strategies on Dow Jones stocks, found no value; similar studies on other markets mostly agree. Patterns look different on different brokers' feeds and session times.

**Expert notes:** Category (b). Their real value is as **risk-defining triggers within a tested context**, e.g. "at the prior week's low, buy the first 1H bullish engulfing, stop under its low", then measure that whole rule. A pattern alone, anywhere on the chart, is close to a coin flip before costs.

**Related:** → 7.4 Reading a candlestick · → 7.7 Support & resistance · → 7.34 Evidence

---

## 7.26 — Divergences

**Level:** 🟡 Intermediate

**What it is:** A **divergence** is when price and an oscillator (RSI, MACD, stochastics) disagree.
- **Regular bearish:** price makes a higher high, oscillator makes a lower high → momentum fading.
- **Regular bullish:** price lower low, oscillator higher low.
- **Hidden bullish (continuation):** price higher low, oscillator lower low (in an uptrend).
- **Hidden bearish:** price lower high, oscillator higher high (in a downtrend).

**What it's used for:** Warning of trend exhaustion or confirming continuation.

**How to use it:**
1. Example: gold hits $3,900 with daily RSI 78, pulls back, then makes $3,940 with RSI 68 → regular bearish divergence.
2. Don't sell on divergence alone. Wait for a **structural trigger**: a break of the last higher low (→ 7.6).
3. Expect divergences to "fail" in strong trends: gold can show three or four successive bearish divergences while rising hundreds of dollars.

**Why it's good:** Highlights slowing momentum, which can help you tighten stops or take partial profits rather than reverse.

**Why it's bad / risks:** Divergences appear constantly; you only notice the ones that worked. Many traders lost heavily shorting gold's 2024–26 rally on "massive divergence".

**Expert notes:** Treat divergence as a **trade-management** signal (tighten stops, scale out) rather than an entry. There's little rigorous evidence it predicts reversals reliably. Hidden divergences are effectively "a pullback in an uptrend", which you can identify more simply with structure.

**Related:** → 7.12 RSI · → 7.11 MACD · → 7.6 Market structure

---

## 7.27 — Breakouts vs false breakouts

**Level:** 🟡 Intermediate

**What it is:** A **breakout** is price leaving a defined range or level and continuing. A **false breakout** (fakeout, "trap", "sweep", → 8.22) is price poking through, triggering stops and breakout entries, then reversing back inside.

**What it's used for:** Breakouts are the entry for trend-following; false breakouts are the entry for fade/reversal traders. You need a rule for telling them apart, or at least for managing both.

**How to use it:**
1. Define the level clearly (e.g. range $3,700–$3,760 over 5 days).
2. **Breakout confirmation options:** (a) close beyond the level on your timeframe; (b) hold beyond it for N bars; (c) retest of the broken level holding as support; (d) expanding futures volume.
3. **False-breakout setup:** price trades above $3,760 to $3,768, then a 1H candle closes back inside below $3,758 → short with a stop above $3,770, target the range middle $3,730 (risk $12, reward $28).
4. Context clues: breakouts in the direction of the higher-timeframe trend, after a volatility squeeze, at active hours (London/NY) and with news support are more likely to follow through. Breakouts in thin hours (late NY, holidays) or against the trend fail more often.
5. Always size so that a failed breakout costs a planned amount.

**Why it's good:** Trend-following systems are, at heart, breakout systems that accept many small false breakouts in exchange for catching big trends; this is the logic with the best long-run evidence (→ 7.28).

**Why it's bad / risks:** Most breakouts on short timeframes fail; waiting for confirmation gives a worse entry; fading breakouts means occasionally standing in front of a big trend move. Slippage on stop entries is worst exactly at breakouts (→ 8.21).

**Expert notes:** Expect a low win rate (often 30–45%) for breakout systems, with profits coming from a few large winners. Fade systems are the reverse: high win rate, occasional large losers. Neither is "better"; what matters is expectancy after costs (→ 7.35). Track your own breakout statistics by session.

**Related:** → 7.28 Trend-following · → 8.22 Stop runs · → 8.21 Slippage · → 10 Strategies

---

## 7.28 — Donchian channels & trend-following breakouts

**Level:** 🟡 Intermediate

**What it is:** A **Donchian channel** (Richard Donchian) plots the highest high and lowest low of the last N bars. Breakout rule: buy a new N-day high, sell a new N-day low. The famous **Turtle Traders** (Richard Dennis and William Eckhardt, 1980s) used 20- and 55-day breakouts with ATR-based sizing and stops.

**What it's used for:** Systematic trend-following on daily charts, one of the most researched TA families.

**How to use it:**
1. Example rule: enter long on a close above the 55-day high; exit on a close below the 20-day low; initial stop 2 × ATR(20).
2. Gold 55-day high $3,860, ATR $55 → enter at ~$3,862, stop $3,862 − 110 = **$3,752**.
3. Size from the stop (→ 7.14, 12): risk 0.5–1% of capital per trade.
4. Accept lots of small losses; let winners run with a trailing exit.
5. Diversify across markets if possible; trend-following on gold alone has long flat or losing periods.

**Why it's good:** Simple, objective, testable, and backed by the broadest long-run evidence of any TA family: time-series momentum and trend-following have historically been profitable across many futures markets, including commodities, over long samples (→ 7.34).

**Why it's bad / risks:** Low win rate and painful drawdowns; long periods (sometimes years) of underperformance; reversal days like 30 January 2026 can give back large open profits overnight. Trend-following returns were notably weaker in the 2010s than in earlier decades.

**Expert notes:** The edge (if it persists) is believed to come from behavioural under-reaction and over-reaction and from hedgers paying a premium. It's a portfolio strategy that works on gold as one market among many; on a single market it's much less reliable. Avoid over-tuning N: robust systems work across a wide band of lookbacks.

**Related:** → 7.34 Academic evidence · → 10 Strategies · → 11 Backtesting · → 12 Position sizing

---

## 7.29 — Ichimoku Kinko Hyo

**Level:** 🟡 Intermediate

**What it is:** A Japanese all-in-one indicator (Goichi Hosoda, published 1960s). Components with default settings 9/26/52:
- **Tenkan-sen** (conversion line): (9-period high + low) ÷ 2.
- **Kijun-sen** (base line): (26-period high + low) ÷ 2.
- **Senkou Span A:** (Tenkan + Kijun) ÷ 2, plotted 26 periods ahead.
- **Senkou Span B:** (52-period high + low) ÷ 2, plotted 26 periods ahead. Spans A and B form the **cloud (kumo)**.
- **Chikou span:** today's close plotted 26 periods back.

**What it's used for:** Trend direction (price above/below cloud), support/resistance (cloud, Kijun), momentum (Tenkan/Kijun cross).

**How to use it:**
1. Example: 26-period high $3,860, low $3,640 → Kijun = (3,860 + 3,640) ÷ 2 = **$3,750**.
2. Bullish bias: price above the cloud, Tenkan above Kijun, Chikou above past price.
3. Pullbacks to Kijun in an uptrend can be entries; a daily close back inside the cloud = trend weakening.

**Why it's good:** Packs trend, momentum and levels into one framework; it's mid-range-based, so it adapts to ranges.

**Why it's bad / risks:** Visually cluttered; the 9/26/52 settings come from a six-day Japanese trading week and are arbitrary for modern 24-hour gold. Essentially a set of Donchian midlines, so it adds little beyond simpler trend tools.

**Expert notes:** Evidence is limited and mostly from practitioner backtests. Think of it as a trend-following system with built-in channel midpoints. If you test it, test the simple version (price vs cloud as a trend filter) rather than every signal.

**Related:** → 7.28 Donchian · → 7.10 Moving averages

---

## 7.30 — Elliott wave, Gann & other subjective methods (honest evaluation)

**Level:** 🟠 Advanced

**What it is:**
- **Elliott Wave Theory** (Ralph Nelson Elliott, 1930s): markets move in a 5-wave impulse with the trend (1-2-3-4-5) and 3-wave correction (A-B-C), nested fractally across timeframes, with Fibonacci ratios between waves.
- **Gann methods** (W.D. Gann): angles (1×1, 2×1…), "squares of nine", time cycles, astrology-adjacent ideas.
- Also: harmonic patterns (Gartley, Bat, Butterfly), astro-trading, "secret" cycles.

**What it's used for:** Practitioners use Elliott to forecast where a trend will end and how a correction will unfold.

**How to use it (if at all):**
1. If you use Elliott, use it as a **scenario map**: "If this is wave 4, it should hold above wave 1's top at $3,700; if it breaks, my count is wrong." That gives you a clean invalidation level.
2. Never add to losing positions because "it's just a wave 2".
3. Test any harmonic or Gann rule exactly as you would any other (→ 7.35); most can't be specified precisely enough to test.

**Why it's good:** Elliott can impose discipline through explicit invalidation rules, and it encourages thinking in scenarios.

**Why it's bad / risks:** **Unfalsifiable in practice**: counts are revised after the fact ("it was an extended fifth", "a running flat"), so the theory can't be wrong, which also means it can't reliably predict. Gann material is largely unverifiable and often sold as expensive courses. Harmonics rely on Fibonacci ratios with wide tolerances.

**Expert notes:** Category (c) for Gann/astro, (b)–(c) for Elliott and harmonics. There's no robust peer-reviewed evidence of predictive power. If someone's track record is based on Elliott calls, ask for a time-stamped record of all calls (including failures). Spending hundreds of hours here has a high opportunity cost compared with learning position sizing and testing.

**Related:** → 7.21 Fibonacci · → 7.35 Testing · → 16 Scams (course sellers)

---

## 7.31 — Wyckoff method

**Level:** 🟠 Advanced

**What it is:** Richard Wyckoff's early-20th-century framework views markets as driven by a large "composite operator" (big, informed money) moving through cycles: **accumulation → markup → distribution → markdown**. Accumulation/distribution ranges have named phases and events: *preliminary support, selling climax, automatic rally, secondary test, spring* (a false break below the range that traps sellers), *sign of strength, last point of support*; mirrored for distribution (*upthrust after distribution*). Wyckoff's laws: supply and demand, cause and effect (bigger ranges → bigger moves), effort vs result (volume vs price movement).

**What it's used for:** Reading ranges: is the market quietly absorbing supply (accumulation) or demand (distribution)?

**How to use it:**
1. Identify a well-defined range after a trend, e.g. $3,550–$3,700 over six weeks after a fall.
2. Watch for a **spring**: a break below $3,550 to $3,528 on high futures volume that quickly reverses back inside.
3. Entry on the test of the spring low holding (e.g. a higher low at $3,545), stop below $3,525, first target the top of the range $3,700.
4. **Effort vs result**: big volume but little price movement at range lows suggests absorption.

**Why it's good:** Coherent logic about supply/demand and why false breaks happen. Encourages patience and context. The "spring" concept is essentially the false-breakout trade (→ 7.27).

**Why it's bad / risks:** Phases are labelled with hindsight; in real time, a "spring" is indistinguishable from the start of a breakdown. Needs real volume (futures). The "composite operator" is a story, not an observable entity.

**Expert notes:** Wyckoff is the intellectual ancestor of much of SMC/ICT (→ 7.32) and of volume-spread analysis. Its useful core (false breaks at range edges, effort vs result) can be coded and tested; the full phase-labelling is subjective.

**Related:** → 7.27 False breakouts · → 7.32 SMC/ICT · → 7.19 Volume profile

---

## 7.32 — Smart money concepts (SMC) / ICT ideas (honest evaluation)

**Level:** 🟠 Advanced

**What it is:** A popular retail framework, much of it spread online by "ICT" (The Inner Circle Trader) and others, using its own vocabulary:
- **Liquidity:** clusters of stops above highs ("buy-side liquidity") and below lows ("sell-side liquidity"); **liquidity sweep / stop hunt** = price runs those stops then reverses.
- **Order block (OB):** the last opposite-coloured candle before a strong move, treated as a zone where "institutions" placed orders.
- **Fair value gap (FVG) / imbalance:** a three-candle gap where candle 1's high and candle 3's low don't overlap (in an up move); price is said to "rebalance" back into it.
- **BOS / CHoCH:** break of structure / change of character (→ 7.6).
- **Premium/discount:** above/below the 50% of a range. **Kill zones:** specific London/New York time windows.

**What it's used for:** Building trade plans around stop runs at obvious highs/lows, then entering on a return to an FVG or OB.

**How to use it (if you do):**
1. Translate every term into a precise rule. Example: "FVG = 15m candle 3 low > candle 1 high; enter long at the gap's midpoint; stop below candle 1 low; target the prior high."
2. Example numbers: candle 1 high $3,742, candle 3 low $3,750 → FVG $3,742–$3,750, entry $3,746, stop below candle 1 low $3,731 (risk $15), target the prior swing high $3,791 (reward $45).
3. Test it on several years of gold data with realistic spreads and slippage (→ 7.35).
4. Recognise what it really is: trading **false breakouts and pullbacks in trend**, ideas with long histories (Wyckoff, Dow theory, Osler's stop-clustering research).

**Why it's good:** It correctly emphasises that obvious highs/lows hold stop orders (→ 8.22) and that price often overshoots levels. It encourages specific entries with tight stops and time-of-day awareness (gold is most active in London/NY hours).

**Why it's bad / risks:** The narrative ("institutions/algorithms deliberately engineer moves to hunt retail stops") is unproven and mostly unfalsifiable. The terms are loosely defined, so almost any chart can be explained after the fact. Tight stops on gold's fast intraday swings plus spread costs produce many small losses. Heavily marketed via expensive courses, signal groups and "funded challenges" (→ 16).

**Expert notes:** Category (b)–(c). There's no peer-reviewed evidence for order blocks or FVGs as defined by SMC. Stop clustering and false breaks are real, but the "smart money" framing gives a sense of secret knowledge that isn't justified. Real institutional flow in gold (central banks, ETFs, bullion banks, CTAs) is mostly driven by macro, hedging and index rules, not by targeting retail stops on a CFD chart. Keep what's testable, drop the mythology.

**Related:** → 8.22 Stop runs & liquidity sweeps · → 7.31 Wyckoff · → 7.27 False breakouts · → 16 Scams · → 09 Positioning & flows

---

## 7.33 — Gold-specific chart quirks

**Level:** 🟡 Intermediate

**What it is:** Features of gold charts that general TA books don't mention.

**What it's used for:** Avoiding errors that come from treating gold like a stock.

**How to use it:**
1. **News-driven candles:** US data at 13:30 UK (CPI, payrolls, → 06) and FOMC at 19:00 UK create spikes that blow through levels. Mark these times on your chart; most indicators are distorted for a few bars after.
2. **Thin hours:** 21:00–23:00 UK and Asian holidays produce wicks that aren't "real" reactions (→ 8.14). Don't draw levels from a lone spike in illiquid hours unless it's revisited.
3. **The USD and real yields:** check the dollar index (DXY) and US 10-year real yield (TIPS) on the same screen; a gold "breakout" against a strong dollar move is suspect (→ 05).
4. **Currency of the chart:** XAU/GBP and XAU/EUR can trend differently from XAU/USD. UK traders paying in pounds should see both (→ 14).
5. **Futures rolls and contango:** continuous futures charts have roll effects; spot doesn't (→ 7.2, 8.10).
6. **Log scale for long-term charts:** gold rose from under $300 in 2001 to over $5,000 in early 2026, so linear charts distort old moves.
7. **Price magnitude changes:** a $20 move meant ~1.5% at $1,300 but ~0.5% at $3,700. Express stops, ATR and targets in % or ATR multiples when comparing periods.

**Why it's good:** These adjustments remove many "the level didn't work" surprises.

**Why it's bad / risks:** Ignoring them leads to stops placed in thin hours and levels drawn on news noise.

**Expert notes:** Gold behaves partly like a currency (it moves against the dollar) and partly like a commodity with flows from central banks and ETFs. Many professional gold traders treat TA as secondary to rates, dollar and flow analysis (→ 05, 09), using charts mainly for timing and risk.

**Related:** → 05 Drivers · → 06 Event trading · → 8.14 Holidays · → 14 Related markets

---

## 7.34 — What the academic evidence says about TA on gold & commodities

**Level:** 🔴 Expert

**What it is:** A summary of peer-reviewed research on whether technical rules make money, especially in commodity futures.

**What it's used for:** Calibrating your expectations before you spend years on chart reading.

**How to use it (key findings):**
1. **Surveys:** Park & Irwin (2007, *Journal of Economic Surveys*) reviewed the literature: early studies found TA profitable in FX and futures but not stocks; of 95 "modern" studies, 56 reported positive results, 20 negative, 19 mixed. But they flagged serious problems: data snooping, rules chosen after the fact, and poor handling of risk and transaction costs.
2. **Data snooping kills many results:** Marshall, Cahan & Cahan (2008, *Journal of Banking & Finance*) tested 7,846 rules (filters, MAs, support/resistance, channel breakouts, on-balance volume) across 15 commodity futures and, after correcting for data snooping, found they weren't reliably profitable on their own. Sullivan, Timmermann & White (1999) showed similar data-snooping effects in stock-index rules.
3. **Trend-following / time-series momentum is the strongest case:** Moskowitz, Ooi & Pedersen (2012, *Journal of Financial Economics*) found that a market's own past 12-month return predicted its next-month return across dozens of futures (including commodities). Hurst, Ooi & Pedersen's "A Century of Evidence on Trend-Following Investing" reported positive trend-following returns over very long samples. Szakmary, Shen & Sharma (2010) found trend rules profitable across many commodity futures over several decades. Returns were weaker in the 2010s.
4. **Order clustering:** Osler's FX studies (2000, 2003) found support/resistance and round-number effects linked to actual order clustering, a mechanism rather than a pattern.
5. **Candlesticks:** Marshall, Young & Rose (2006) found no value in candlestick strategies on US stocks.
6. **Chart patterns:** Lo, Mamaysky & Wang (2000) found some patterns carried small incremental information in stocks, not proven profits.
7. **Gold-specific research** is smaller and mixed: some studies report short-lived profitability of simple rules in particular periods; few survive costs and out-of-sample testing. I couldn't find a robust, widely-cited consensus that any specific TA rule beats buy-and-hold gold after costs.

**Why it's good:** Tells you where to focus: slow trend-following, volatility-based risk, level/order-clustering logic.

**Why it's bad / risks:** Studies test simple rules; they don't capture discretionary skill (in either direction). Published results suffer from publication bias: failed rules rarely get published.

**Expert notes:** Practical takeaways: (1) expect any short-term TA edge to be small relative to costs; (2) the most defensible TA use in gold is medium-term trend-following with volatility sizing, ideally as part of a diversified portfolio; (3) everything else needs your own rigorous out-of-sample testing. Harvey & Liu argued that, given how many strategies get tested, new findings should clear a higher bar (t-statistic of about 3, not 2).

**Related:** → 7.35 Testing TA · → 11 Backtesting · → 22 Edges & realistic expectations · → 7.28 Trend-following

---

## 7.35 — How to test any TA idea objectively

**Level:** 🔴 Expert

**What it is:** A process to find out whether a technical idea has an edge, instead of trusting screenshots, gurus or memory.

**What it's used for:** Filtering out the 90%+ of ideas that don't survive honest testing, before they cost you money.

**How to use it:**
1. **Write the rule precisely.** "Buy when 1H close crosses above the Asia high between 07:00 and 10:00 UK, stop 1× ATR(14,1H) below entry, target 2× ATR, exit at 16:00 if neither hit." If you can't code it, you can't test it.
2. **Get clean data** (→ 18): futures or spot with realistic session times; know roll dates.
3. **Split the data:** develop on e.g. 2015–2021 (in-sample), test once on 2022–2026 (out-of-sample). Don't touch the out-of-sample set while tweaking.
4. **Include realistic costs:** spread, commission, slippage (bigger at news and breakouts, → 8.21), overnight financing for CFDs.
5. **Measure:** number of trades, win rate, average win/loss, **expectancy per trade in R** (R = initial risk), max drawdown, and how results vary by year and session.
6. **Check statistical significance.** Example: 200 trades, win rate 45%, average win 1.6R, average loss 1R, costs 0.1R. Expectancy = 0.45 × 1.6 − 0.55 × 1 − 0.1 = 0.72 − 0.55 − 0.10 = **+0.07R**. The standard deviation of outcomes is ~1.3R, so the standard error = 1.3 ÷ √200 ≈ 0.09R, and t ≈ 0.07 ÷ 0.09 ≈ **0.8**: indistinguishable from zero. You'd need far more trades or a bigger edge.
7. **Robustness:** vary parameters ±20%; results should degrade gently, not collapse. Test on related markets (silver, gold in GBP). Compare with a **random-entry benchmark** using the same stops and targets.
8. **Count your trials:** if you tried 50 variants, the best one will look good by chance. Adjust expectations (e.g. the deflated Sharpe ratio of Bailey & López de Prado).
9. **Paper/forward test** for months with tiny size, then compare live results with the backtest.

**Why it's good:** Replaces opinion with evidence; prevents expensive overconfidence.

**Why it's bad / risks:** Easy to fool yourself: look-ahead bias (using data not yet available, like the day's close in an intraday rule), survivorship, repainting indicators, ignoring costs. Backtests overstate future performance even when done honestly.

**Expert notes:** Professional quants assume most backtests are overfit and require out-of-sample evidence, economic logic (why should this work, and who's on the other side?) and capacity/cost analysis. If you can't explain who pays you, you probably don't have an edge.

**Related:** → 11 Backtesting & quant research · → 7.34 Evidence · → 12 Risk management · → 19 Automation

---

## 7.36 — Building a simple, honest TA process

**Level:** 🟡 Intermediate

**What it is:** A practical way to use TA in your gold trading without drowning in indicators: a short, repeatable routine with tested rules.

**What it's used for:** Turning everything in this section into a daily workflow.

**How to use it:**
1. **Context (weekly/daily, 10 minutes):** trend via structure or 50/200-day MAs; ATR regime; key levels (PWH/PWL, big round numbers, major volume-profile nodes). Check the macro calendar (→ 06) and the dollar/real yields (→ 05).
2. **Plan (before London open):** write 1–3 scenarios with entry trigger, stop (beyond structure + ATR buffer), target (next level), and position size from your risk (→ 12).
3. **Execution:** only take setups from your tested playbook (e.g. "trend pullback to prior resistance" and "false break of Asia range"). Avoid entries in the minutes around major data unless that's your tested strategy.
4. **Limit indicators:** one trend tool (MA or structure), one volatility tool (ATR), levels. Optionally one momentum tool (RSI). Avoid stacking correlated indicators for "confirmation".
5. **Journal and review:** screenshot every trade, tag setup, session and outcome; review monthly to see which setups actually make money (→ 13, 20).
6. **Kill rules:** if a setup's live expectancy over 50+ trades is negative after costs, stop trading it.

**Why it's good:** Simplicity reduces errors and makes testing possible. A playbook of 2–3 setups is easier to master and measure.

**Why it's bad / risks:** Even a good process has losing months. Simplicity can feel "too easy", which tempts traders back into indicator-shopping.

**Expert notes:** Most experienced discretionary gold traders end up with very clean charts: levels, maybe a VWAP and a moving average, and a macro view. Their edge, where it exists, comes from position sizing, patience and execution (→ 08), not from rare indicators.

**Related:** → 20 Routines & checklists · → 12 Risk management · → 13 Psychology · → 10 Strategies

---
