# 26 — Indicator encyclopedia

> Every widely used technical indicator in one place, from the simple moving average to Ehlers filters and DeMark counts. For each one you get what it measures, the exact formula, default and common gold settings, the usual signals, strengths, failure modes, an honest evidence rating, and how to code it without look-ahead bias, so you can test it yourself instead of trusting a YouTube thumbnail. Everything is explained in general first, then applied to gold (XAU/USD). The section ends with which indicators are redundant, why most indicator signals die after costs, and a testing checklist.
> **Not financial advice.** No indicator predicts the future. Most indicator signals that look good on a chart lose money once spread, slippage, financing and overfitting are accounted for. Use this section to understand and test tools, not as a list of buy and sell buttons.

**Contents**
*Foundations:* 26.1 How to read this encyclopedia: anatomy, evidence ratings & no-look-ahead rules · 26.2 Building blocks: price sources, SMA/EMA/RMA smoothing, true range & gold data quirks
*Trend:* 26.3 Simple moving average (SMA) · 26.4 Exponential moving average (EMA) · 26.5 Weighted moving average (WMA) · 26.6 Hull moving average (HMA) · 26.7 DEMA, TEMA & other lag-reduced averages · 26.8 Kaufman adaptive moving average (KAMA) & the efficiency ratio · 26.9 Arnaud Legoux moving average (ALMA) · 26.10 Volume-weighted moving average (VWMA) · 26.11 MA crossovers, ribbons (GMMA) & envelopes · 26.12 MACD · 26.13 PPO & APO · 26.14 ADX / DMI · 26.15 Aroon · 26.16 Vortex indicator · 26.17 Parabolic SAR · 26.18 Supertrend, Chandelier exit & ATR trailing stops · 26.19 Ichimoku Kinko Hyo: every line · 26.20 Linear regression line, slope, R² & regression channel · 26.21 Heikin Ashi
*Momentum & oscillators:* 26.22 RSI · 26.23 RSI(2) & Connors RSI · 26.24 Stochastic RSI · 26.25 Stochastic oscillator · 26.26 Williams %R · 26.27 CCI · 26.28 Rate of change & momentum · 26.29 TRIX · 26.30 Ultimate Oscillator · 26.31 Awesome & Accelerator oscillators · 26.32 Other oscillators: CMO, DPO, KST, Coppock, RVI, Balance of Power · 26.33 Divergence: a mechanical definition
*Volatility:* 26.34 ATR & NATR · 26.35 Bollinger Bands, %B & BandWidth · 26.36 Keltner Channels · 26.37 Donchian Channels · 26.38 Standard deviation & historical volatility · 26.39 Chaikin volatility & the Mass Index · 26.40 Choppiness Index · 26.41 Implied volatility for gold: GVZ
*Volume:* 26.42 Volume on gold: which volume can you trust? · 26.43 OBV, PVT & NVI/PVI · 26.44 Accumulation/Distribution line & Chaikin Oscillator · 26.45 Chaikin Money Flow · 26.46 Money Flow Index · 26.47 VWAP, anchored VWAP & VWAP bands · 26.48 Volume Oscillator · 26.49 Force Index · 26.50 Elder Ray & the Elder Impulse system · 26.51 Ease of Movement · 26.52 Klinger Volume Oscillator
*Levels:* 26.53 Pivot points: classic, Fibonacci, Camarilla, Woodie, DeMark · 26.54 Fibonacci tools · 26.55 Williams fractals, the Alligator & Gator
*Statistical, cycle & composite:* 26.56 Z-score · 26.57 Hurst exponent & variance ratio · 26.58 TTM Squeeze · 26.59 Schaff Trend Cycle · 26.60 Fisher transform & inverse Fisher · 26.61 Ehlers indicators · 26.62 DeMark Sequential, Combo & TDST · 26.63 Market regime filters
*Breadth & sentiment:* 26.64 Breadth indicators & gold-miner breadth · 26.65 Sentiment & positioning indicators
*Synthesis:* 26.66 Redundant combinations · 26.67 Why most indicator signals fail after costs · 26.68 The indicator testing checklist

---

## 26.1 — How to read this encyclopedia: anatomy, evidence ratings & no-look-ahead rules

**Level:** 🔵 Beginner

**What it is:** A *technical indicator* is a formula that turns past prices (and sometimes volume) into a new number or line. It holds no new information: everything it shows is already in the price history, re-expressed. Each entry in this section follows the vault template, with four extra labelled parts:
- **Formula / defaults**, under *What it is*: the exact maths, the inventor's default settings, and settings commonly used on gold.
- **Signals**, under *How to use it*: crossovers, level thresholds and divergences, written as mechanical rules where possible.
- **Evidence**, under *Expert notes*: (A) strong independent evidence, (B) some evidence or mixed, (C) widely used but little evidence, (D) myth or unfalsifiable. The rating is for the indicator's usual trading signals, not for its maths. ATR measures volatility correctly, but "buy when ATR rises" is not an edge.
- **Code it without look-ahead**, under *Expert notes*: how to compute it so a backtest only uses data that existed at the time.

**What it's used for:** Knowing what a tool really measures stops you stacking five copies of the same information (→ 26.66). It also stops you believing in a signal that only worked because the backtest peeked at the future (→ 11.8).

**How to use it — the universal no-look-ahead rules:**
1. **Decide on bar close, act on the next bar.** If a signal is computed from bar *t*'s close, the earliest honest fill is bar *t+1*'s open (or a later, realistic price). In pandas: `position = signal.shift(1)`.
2. **Windows must end at the bar you're on, never after it.** Do not use centred windows (centred moving averages, the Detrended Price Oscillator in its textbook form, zigzag, Williams fractals) unless you delay the signal until the right-hand bars exist.
3. **Breakout levels exclude the current bar.** "Close above the 20-bar high" must compare with the high of bars *t−20…t−1*, otherwise the condition can never fire (the current bar is always ≤ its own high).
4. **Higher-timeframe data must be completed bars.** On a 15-minute chart, "today's daily RSI" is not known until the daily close. In Pine Script use `request.security(sym, "D", close[1], lookahead = barmerge.lookahead_on)`. The `[1]` plus `lookahead_on` together give the last completed daily value with no future leak.
5. **No full-sample statistics.** A z-score that uses the whole dataset's mean and standard deviation knows the future. Use rolling or expanding windows only.
6. **Warm up recursive indicators.** EMA, RMA (Wilder), ADX, KAMA and similar depend on their seed value. Discard at least 3–5× the period length of bars before trusting values, or your backtest results will change with the start date.
7. **Intrabar vs close.** A stop "hit" by the high or low of a bar is fine for stops placed in advance. A signal based on the close cannot be filled at that bar's low.

**Why it's good:** These rules turn indicators from chart decoration into testable hypotheses.

**Why it's bad / risks:** Following the rules makes most indicator backtests look worse. That is the point: the worse-looking number is the honest one.

**Expert notes:** Repainting is the most common look-ahead bug in retail tools. A repainting indicator shows a different value on a historical bar than the one it showed live, for example a fractal that appears two bars late, or a higher-timeframe value requested with lookahead and no `[1]`. Test any script by watching it live on a 1-minute chart for an hour and comparing what you saw with the historical bars. The evidence ratings here summarise published academic work where it exists, mainly Brock, Lakonishok & LeBaron (1992), Sullivan, Timmermann & White (1999), Park & Irwin (2007), Bajgrowicz & Scaillet (2012) and the trend-following literature (Moskowitz, Ooi & Pedersen 2012; Hurst, Ooi & Pedersen 2017). Where no independent evidence exists, the rating says so.

**Related:** → 11.8 Look-ahead bias · → 7.1 What TA is (and isn't) · → 7.34 What the academic evidence says · → 26.68 The indicator testing checklist

---

## 26.2 — Building blocks: price sources, SMA/EMA/RMA smoothing, true range & gold data quirks

**Level:** 🔵 Beginner

**What it is:** Almost every indicator is built from the same few parts:
- **Price sources:** `close`, `hl2 = (H+L)/2` (median price), `hlc3 = (H+L+C)/3` (typical price, TP), `ohlc4 = (O+H+L+C)/4`.
- **Smoothers:**
  - SMA(n) = mean of the last n values. Lag ≈ (n−1)/2 bars.
  - EMA(n): `EMA_t = EMA_{t−1} + α(x_t − EMA_{t−1})` with α = 2/(n+1).
  - **RMA / Wilder smoothing / SMMA** (smoothed moving average): the same recursion with α = 1/n. Wilder's RSI, ATR and ADX all use it. RMA(14) is the same as EMA(27), because 2/(27+1) = 1/14. That is why "RSI using EMA" gives different numbers from Wilder's RSI.
- **True range (TR):** `TR = max(H − L, |H − C_prev|, |L − C_prev|)`. It counts overnight or weekend gaps as range.
- **Highest high / lowest low** over n bars (HH_n, LL_n): the basis of Donchian, Stochastics, Williams %R, Aroon and Ichimoku.

**What it's used for:** Once you know these parts you can read any formula, and you can see why two platforms show different values for "the same" indicator.

**How to use it — gold data quirks to fix before computing anything:**
1. **Which daily close?** Spot/CFD gold usually closes its daily bar at 17:00 New York time. That is 22:00 UK most of the year, but 21:00 UK during the few daylight-saving mismatch weeks (→ 8.3). COMEX futures settle at a different time. A daily RSI on a CFD feed and on GC futures will differ slightly.
2. **Sunday bars:** some brokers print a short Sunday daily candle, giving 6 bars a week. A "14-day" indicator then covers under 3 weeks, and the Sunday bar's tiny range distorts ATR. Merge Sunday into Monday, or use a feed without Sunday bars.
3. **Volume:** spot and CFD "volume" is tick count, not ounces traded (→ 26.42). Volume indicators on CFD charts measure quote activity.
4. **Continuous futures:** back-adjusted series change past price levels. Indicators based on percentages (ROC, PPO, HV) survive this. Indicators based on absolute price levels (pivots, round numbers) do not (→ 11.5).
5. **Price level changes scale:** an MACD of 16 meant something very different when gold was $1,200 than at $3,800. Prefer percentage or ATR-normalised versions when comparing across years (→ 26.13, 26.34).

**Why it's good:** Normalising data first removes most of the "my indicator doesn't match TradingView" confusion.

**Why it's bad / risks:** Ignoring these quirks can create fake signals. Sunday bars, for example, produce artificial low-volatility readings every Monday.

**Expert notes:** For recursive smoothers, the seed matters. TradingView seeds RMA with an SMA of the first n values. pandas `ewm(adjust=True)` uses a different weighting at the start than `adjust=False`. Use `ewm(alpha=1/n, adjust=False)` to match Wilder after warm-up. **Evidence:** not applicable; these are measuring tools. **Code it without look-ahead:** every rolling function in pandas (`rolling(n)`) ends at the current row, which is correct. Just shift the final trading signal by one bar.

**Related:** → 7.2 Which gold chart to use · → 8.3 UK times & daylight-saving mismatches · → 11.6 Timezones, daily bars, sessions & gaps · → 18.31 Storing data: formats, timestamps & time zones

---

## 26.3 — Simple moving average (SMA)

**Level:** 🟢 Zero

**What it is:** The average closing price of the last n bars, recalculated each bar so it "moves". It measures the recent average price level and, through its direction, the trend.
**Formula:** `SMA_t(n) = (C_t + C_{t−1} + … + C_{t−n+1}) / n`.
**Defaults:** no single default. Common lengths are 10, 20, 50, 100 and 200. On gold, the 50- and 200-day SMAs are the most-watched daily levels. The 20-period SMA is common intraday, and is also the middle Bollinger Band.

**What it's used for:** Trend direction (slope), trend filter (price above or below), dynamic support/resistance, and the base for many other indicators (Bollinger, CCI, Awesome Oscillator).

**How to use it:**
1. **Filter:** trade only longs when the close is above the 200-day SMA, and only shorts (or flat) below.
2. **Slope:** SMA_t − SMA_{t−k} > 0 means up-trending.
3. **Crossover:** price crossing the SMA, or a fast SMA crossing a slow one (→ 26.11).
4. **Worked example (illustrative numbers):** the last five daily gold closes are 3,800, 3,820, 3,790, 3,810, 3,830. The sum is 19,050, so SMA(5) = 3,810. The close of 3,830 is above it, so the short-term filter is long.

**Why it's good:** Simple, transparent, and impossible to "repaint". The 200-day SMA is watched by many participants, which can make it a focal point.

**Why it's bad / risks:** Lag. A 200-day SMA lags by about 100 days. In ranges, price crosses it back and forth (whipsaw), which costs a spread each time. SMA also has a "drop-off effect": the average jumps when an extreme bar leaves the window, even if today's price did nothing.

**Expert notes:** **Evidence: (B)** for long-horizon trend filters across many markets. Moving-average and time-series momentum rules have positive long-run evidence in futures, including commodities (Moskowitz, Ooi & Pedersen 2012; Hurst, Ooi & Pedersen 2017; Szakmary, Shen & Sharma 2010 on commodity futures), but returns are lumpy, decay after publication, and depend heavily on costs. **(C)** for "the 200-day is magic support". There is no good evidence that the exact level matters more than nearby levels. Brock, Lakonishok & LeBaron (1992) found MA rules worked on the Dow 1897–1986. Sullivan, Timmermann & White (1999) showed the best such rule failed to beat the benchmark out of sample after 1986 once data snooping was accounted for. **Code it without look-ahead:** `sma = close.rolling(n).mean()`, then `long = (close > sma).shift(1)`.

**Related:** → 7.10 Moving averages · → 10.10 Moving-average crossover systems · → 26.4 EMA · → 26.63 Market regime filters

---

## 26.4 — Exponential moving average (EMA)

**Level:** 🔵 Beginner

**What it is:** A moving average that weights recent prices more heavily. Weights decay geometrically, so it reacts faster than an SMA of the same length.
**Formula:** `EMA_t = α·C_t + (1−α)·EMA_{t−1}`, with α = 2/(n+1). The seed is usually SMA(n) of the first n bars. Its "centre of mass" lag is (n−1)/2 bars, the same as an SMA of equal length, but it responds faster to new information because the newest bar has the biggest weight.
**Defaults:** 9, 12, 20, 21, 26, 50, 100, 200. Gold traders often use 20/50 EMA on H1–H4 and 21 EMA on daily. **RMA (Wilder)** uses α = 1/n (→ 26.2).

**What it's used for:** The same jobs as the SMA, plus it is the core of MACD, PPO, TRIX, Keltner Channels, Elder Ray and Force Index.

**How to use it:**
1. Trend filter: close > EMA(50) = long bias.
2. Pullback entry: in an uptrend (EMA20 > EMA50, both rising), buy a touch of EMA20 that closes back above it, with a stop below the swing low.
3. **Worked example:** yesterday's EMA(20) = 3,780; today's gold close = 3,822. α = 2/21 = 0.0952. EMA = 3,780 + 0.0952 × (3,822 − 3,780) = 3,780 + 4.0 = **3,784.0**. A $42 jump in price moves a 20-EMA by only $4.

**Why it's good:** No drop-off effect. Smooth, cheap to compute, and every platform has it.

**Why it's bad / risks:** Still lags. It whipsaws in ranges like any MA. Different seeds and warm-up lengths give different values early in a dataset.

**Expert notes:** **Evidence: (B/C)**, the same as for SMAs. Studies rarely find EMA rules systematically better than SMA rules once you compare equivalent lags. Picking the EMA because it "looked better" on your chart is a form of overfitting. **Code it without look-ahead:** `close.ewm(span=n, adjust=False).mean()`, discard the first ~4n bars, and shift the signal by one bar. Pine: `ta.ema(close, n)`.

**Related:** → 26.3 SMA · → 26.12 MACD · → 26.36 Keltner Channels · → 7.10 Moving averages

---

## 26.5 — Weighted moving average (WMA)

**Level:** 🔵 Beginner

**What it is:** A linearly weighted average. The newest bar gets weight n, the one before n−1, down to 1 for the oldest.
**Formula:** `WMA_t(n) = Σ_{i=0}^{n−1} (n−i)·C_{t−i} / [n(n+1)/2]`. Lag ≈ (n−1)/3 bars, less than an SMA's (n−1)/2.
**Defaults:** 9, 20. Mostly used as a building block, for example inside the Hull MA (→ 26.6).

**What it's used for:** A faster MA with no long exponential tail. Old prices drop out completely after n bars.

**How to use it:**
1. Use it like any MA: slope, filter, crossover.
2. **Worked example:** closes (oldest→newest) 3,790, 3,810, 3,830. WMA(3) = (1×3,790 + 2×3,810 + 3×3,830)/6 = (3,790 + 7,620 + 11,490)/6 = 22,900/6 = **3,816.67**. The SMA(3) would be 3,810, so the WMA sits closer to the latest price.

**Why it's good:** Less lag than an SMA, with a finite window.

**Why it's bad / risks:** Noisier than an SMA. It still lags and still whipsaws. Some people say "weighted MA" and mean volume-weighted (→ 26.10), so check which.

**Expert notes:** **Evidence: (C).** No independent evidence that WMA rules beat SMA or EMA rules. **Code it without look-ahead:** `close.rolling(n).apply(lambda x: np.dot(x, np.arange(1, n+1)) / (n*(n+1)/2), raw=True)`. In that rolling window the last element is the newest, so the weights must rise from 1 to n. Pine: `ta.wma`.

**Related:** → 26.6 Hull moving average · → 26.3 SMA · → 26.4 EMA

---

## 26.6 — Hull moving average (HMA)

**Level:** 🟡 Intermediate

**What it is:** A moving average designed by Alan Hull (2005) to cut lag almost to zero while staying smooth. It measures the same thing as any MA (recent average price) but leans hard towards the latest prices.
**Formula:** `HMA(n) = WMA( 2·WMA(C, n/2) − WMA(C, n), round(√n) )`. The `2·fast − slow` step extrapolates the trend forward. The final short WMA smooths the result.
**Defaults:** 9, 16, 20, 55. On gold, HMA(20–55) on H1–H4 is a common "trend colour" filter (rising = green, falling = red).

**What it's used for:** Fast trend direction, turning points, and trailing reference lines.

**How to use it:**
1. Signal = slope change: long when HMA_t > HMA_{t−1} and HMA_{t−1} ≤ HMA_{t−2} (turns up). Exit or flip when it turns down.
2. Example: HMA(20) uses WMA(10), WMA(20), then WMA(4) of the difference series, because √20 ≈ 4.47 rounds to 4.
3. On gold, add a filter such as ADX > 20 or Choppiness < 50 (→ 26.14, 26.40), because the raw slope flips constantly in ranges.

**Why it's good:** Very low lag, and it hugs price closely.

**Why it's bad / risks:** It overshoots. The extrapolation makes it swing past price at turns, so it gives early but often false turns. Many more signals mean many more spreads paid. Low lag means high noise; you cannot have both.

**Expert notes:** **Evidence: (C).** Popular, but there is no independent evidence of an edge. Every lag-reduced MA trades smoothness for responsiveness. Test it against a plain EMA with the same effective responsiveness before believing it is "better". **Code it without look-ahead:** compose `wma()` functions on rolling windows. Every step only uses past data, and the HMA needs about n + √n bars of warm-up. Pine: `ta.hma(close, n)`.

**Related:** → 26.5 WMA · → 26.7 DEMA, TEMA · → 26.66 Redundant combinations

---

## 26.7 — DEMA, TEMA & other lag-reduced averages (ZLEMA, T3)

**Level:** 🟡 Intermediate

**What it is:** A family of moving averages that subtract some of the EMA's lag.
**Formulas:**
- **DEMA** (Mulloy, 1994): `DEMA = 2·EMA(C,n) − EMA(EMA(C,n),n)`.
- **TEMA** (Mulloy): `TEMA = 3·E1 − 3·E2 + E3`, where E1 = EMA(C,n), E2 = EMA(E1,n) and E3 = EMA(E2,n).
- **ZLEMA** (Ehlers & Way): EMA of `C + (C − C_{t−lag})`, where lag = (n−1)/2.
- **T3** (Tillson): a six-fold EMA chain combined with a "volume factor" v (default 0.7) that trades smoothness against lag.
**Defaults:** DEMA/TEMA 20 or 21; T3 period 5 with v = 0.7. Many traders use TEMA(9–21) intraday on gold.

**What it's used for:** Faster trend lines and crossover systems, and as inputs to other indicators (TRIX uses a triple-smoothed EMA, → 26.29).

**How to use it:**
1. Treat them as drop-in replacements for an EMA in slope or crossover rules.
2. Example of the DEMA logic: if EMA(20) = 3,800 and EMA of EMA = 3,790, then DEMA = 2×3,800 − 3,790 = **3,810**. It is pushed towards where price has been going.
3. Compare any DEMA/TEMA rule against the same rule with a *shorter* plain EMA. Often a shorter EMA does the same job.

**Why it's good:** Less lag. TEMA tracks fast moves well.

**Why it's bad / risks:** Overshoot at reversals, and more whipsaw in ranges. Note that "DEMA" is not "double-smoothed EMA". The second EMA is used to *remove* lag, not to add smoothing, and people confuse the two.

**Expert notes:** **Evidence: (C).** These are engineering variations with no published independent trading edge. Statistically, a lag-reduced MA is just a different linear filter of past prices. Its signals are highly correlated with an EMA of shorter length (→ 26.66). **Code it without look-ahead:** chain `ewm(span=n, adjust=False)` calls. Warm-up must cover the full chain (about 3n for TEMA, plus a buffer).

**Related:** → 26.4 EMA · → 26.6 HMA · → 26.29 TRIX · → 26.61 Ehlers indicators

---

## 26.8 — Kaufman adaptive moving average (KAMA) & the efficiency ratio

**Level:** 🟠 Advanced

**What it is:** Perry Kaufman's adaptive MA. It speeds up when price moves efficiently (trending) and almost stops in noisy, choppy markets. The key input is the **efficiency ratio (ER)**, a useful indicator in its own right.
**Formula:**
- `ER = |C_t − C_{t−n}| / Σ_{i=0}^{n−1} |C_{t−i} − C_{t−i−1}|` (net move ÷ total path). ER is 1 for a straight line and near 0 for pure chop.
- `fast = 2/(2+1)`, `slow = 2/(30+1)`.
- `SC = [ER·(fast − slow) + slow]²`.
- `KAMA_t = KAMA_{t−1} + SC·(C_t − KAMA_{t−1})`.
**Defaults:** (10, 2, 30), i.e. ER period 10, fast 2, slow 30.

**What it's used for:** A trend line that ignores chop, and (through ER) a regime filter: trend vs noise.

**How to use it:**
1. Long when the close is above KAMA and KAMA is rising by more than a small filter, for example a fraction of the standard deviation of KAMA changes (Kaufman's suggestion).
2. Use ER alone as a regime filter: trade trend signals only when ER(20) > 0.3, for example (a threshold to test, not a law).
3. **Worked example:** over 10 bars gold rose a net $40, while the sum of absolute bar-to-bar moves was $100. ER = 0.40. SC = (0.4 × (0.6667 − 0.0645) + 0.0645)² = (0.2409 + 0.0645)² = 0.3054² ≈ **0.0933**. With KAMA_prev = 3,800 and close = 3,830, KAMA = 3,800 + 0.0933×30 ≈ **3,802.80**. If ER were only 0.1, SC ≈ 0.0156 and KAMA would move only about $0.47.

**Why it's good:** It does adapt to regime. ER is one of the cleanest trend-vs-noise measures available.

**Why it's bad / risks:** It still lags at true reversals. The squared SC makes it very slow in ranges, which is a feature until a range breaks sharply. The defaults were designed for daily bars on stocks and futures.

**Expert notes:** **Evidence: (C)** for KAMA signals. **(B−)** for the idea behind ER: trend-strength filters can reduce whipsaw in trend systems, but the improvement is often small after costs and is easy to overfit. ER is closely related to the Choppiness Index and ADX (→ 26.66). **Code it without look-ahead:** compute ER with `close.diff(n).abs() / close.diff().abs().rolling(n).sum()`, then loop the recursion. Every input is from the past, and you need warm-up of at least 3× the slow period.

**Related:** → 26.40 Choppiness Index · → 26.63 Market regime filters · → 26.14 ADX · → 31 Advanced quant & algorithmic trading

---

## 26.9 — Arnaud Legoux moving average (ALMA)

**Level:** 🟡 Intermediate

**What it is:** A moving average weighted by a Gaussian (bell-curve) shape whose peak is shifted towards recent bars. Developed by Arnaud Legoux and Dimitris Kouzis-Loukas (2009).
**Formula:** for window N, offset o and sigma σ: `m = o·(N−1)`, `s = N/σ`, weight for bar position i (i = 0 is the oldest bar in the window, N−1 the newest) is `w_i = exp(−(i − m)² / (2s²))`, and `ALMA = Σ w_i·C_i / Σ w_i`.
**Defaults:** N = 9, offset = 0.85, sigma = 6 (TradingView defaults). With N = 9: m = 6.8 and s = 1.5, so the weight peaks about two bars before the newest bar.

**What it's used for:** A smooth, fairly responsive MA, used for trend colour, crossovers and trailing references.

**How to use it:**
1. Use ALMA(9–21) slope or a crossover with price on H1–H4 gold.
2. Raising the offset towards 1 makes it faster and noisier. Lowering it towards 0.5 centres the bell, giving a smoother line with more lag.
3. Because there are three parameters, fix them *before* testing. Do not optimise all three on gold history.

**Why it's good:** A good smoothness-to-lag trade-off on visual inspection.

**Why it's bad / risks:** Three knobs invite overfitting. Like every linear MA, it cannot escape the lag–noise trade-off.

**Expert notes:** **Evidence: (C).** No independent trading evidence. **Code it without look-ahead:** precompute the weight vector and apply `rolling(N).apply(lambda x: np.dot(x, w)/w.sum(), raw=True)` with w ordered oldest→newest. Watch the ordering: reversing it silently turns the indicator into a slow one.

**Related:** → 26.4 EMA · → 26.6 HMA · → 26.61 Ehlers indicators

---

## 26.10 — Volume-weighted moving average (VWMA)

**Level:** 🔵 Beginner

**What it is:** A moving average where each bar's close is weighted by its volume, so high-volume bars count more.
**Formula:** `VWMA(n) = Σ(C_i·V_i) / Σ V_i` over the last n bars.
**Defaults:** 20. Some traders compare VWMA(20) with SMA(20): VWMA above SMA means more volume on up-closes.

**What it's used for:** A trend line that emphasises "where the volume traded". It is a rolling cousin of VWAP (→ 26.47), which is cumulative from an anchor instead.

**How to use it:**
1. Use it like any MA, or watch the VWMA–SMA gap as a crude volume-confirmation signal.
2. **Worked example:** closes 3,800 (volume 1,000), 3,820 (volume 3,000), 3,810 (volume 1,000). VWMA = (3,800,000 + 11,460,000 + 3,810,000)/5,000 = **3,814**. The SMA is 3,810. The heavy-volume bar at 3,820 pulls the VWMA up.

**Why it's good:** On instruments with real volume (GC/MGC futures, GLD), it adds information the SMA lacks.

**Why it's bad / risks:** On spot/CFD gold, "volume" is tick count from one broker (→ 26.42), so VWMA there is weighted by quote activity, which mostly tracks volatility and time of day. It is not the same tool.

**Expert notes:** **Evidence: (C).** Few independent tests. If you use it, compute it on COMEX futures volume and apply the result to your CFD chart, aligning timestamps carefully. **Code it without look-ahead:** `(close*vol).rolling(n).sum() / vol.rolling(n).sum()`. Make sure the volume of bar t is final, since some live feeds update volume after the bar closes.

**Related:** → 26.42 Volume on gold · → 26.47 VWAP · → 7.18 Volume: why spot/CFD volume isn't real

---

## 26.11 — MA crossovers, ribbons (GMMA) & envelopes

**Level:** 🔵 Beginner

**What it is:** Three ways of using several moving averages, or bands around one:
- **Crossover:** a fast MA crossing a slow MA (e.g. 50/200 "golden cross" / "death cross", 20/50, 9/21).
- **Ribbon:** many MAs plotted together. The **Guppy Multiple Moving Average (GMMA)**, by Daryl Guppy, uses short EMAs (3, 5, 8, 10, 12, 15) and long EMAs (30, 35, 40, 45, 50, 60). Spread, order and compression of the ribbon show trend strength and transitions.
- **Envelope:** bands a fixed percentage above and below an MA, `MA × (1 ± p)`, e.g. SMA(20) ± 2%.

**What it's used for:** Trend signals (crossovers), trend-strength reading (ribbon fanning vs tangling) and overextension (envelopes).

**How to use it:**
1. **Crossover rule:** long when SMA(50) crosses above SMA(200) at a daily close; flat or short on the opposite cross. Execute next bar.
2. **Ribbon rule:** "trend on" when all short EMAs are above all long EMAs and the long group is fanning out (its width rising). "Trend off" when the groups interlace.
3. **Envelope rule (mean reversion):** in a confirmed range, fade closes outside SMA(20) ± k%. For gold, set k from volatility, e.g. 1.5 × the 20-day standard deviation in %, rather than a fixed 2%, because gold's volatility changes over time.
4. Worked example: the golden cross on daily gold happens when the 50-day average (say 3,705) moves above the 200-day (3,700). By then price has usually already rallied a long way. That lag is the cost of the filter.

**Why it's good:** Mechanical and easy to test. Crossovers keep you in big trends. Ribbons give a fast visual read.

**Why it's bad / risks:** Crossovers are late at both ends and whipsaw in ranges. Ribbons are crossovers with more lines, the same information drawn twelve times. Fixed-% envelopes ignore volatility regime changes.

**Expert notes:** **Evidence: (B)** for slow crossover and time-series trend rules across diversified futures portfolios, including commodities, with long-run positive but declining and highly variable returns. **(C)** for any single market such as gold alone, where samples are small and results depend on the parameters chosen. **(C)** for ribbons and envelopes. A crossover of MA(f) and MA(s) is mathematically a sign test on a weighted sum of past returns, which is why most trend rules are highly correlated with each other. **Code it without look-ahead:** `cross_up = (fast > slow) & (fast.shift(1) <= slow.shift(1))`, then trade at `open.shift(-1)` *in the backtest engine*. Never use `shift(-1)` to build the signal itself.

**Related:** → 10.10 Moving-average crossover systems · → 10.8 Trend following & time-series momentum: the evidence · → 26.3 SMA · → 26.66 Redundant combinations

---

## 26.12 — MACD

**Level:** 🔵 Beginner

**What it is:** Moving Average Convergence/Divergence, created by Gerald Appel in the late 1970s. It measures the gap between a fast and a slow EMA, which is a smoothed measure of momentum.
**Formula:**
- `MACD line = EMA(C,12) − EMA(C,26)`
- `Signal line = EMA(MACD,9)`
- `Histogram = MACD − Signal` (the histogram was added later by Thomas Aspray)
**Defaults:** (12, 26, 9) on every platform. Some gold traders use (8, 17, 9) for faster signals or (5, 35, 5). There is no evidence any set is special.

**What it's used for:** Trend direction (MACD above or below zero), momentum shifts (signal-line crosses, histogram turning) and divergences.

**How to use it:**
1. **Zero-line rule:** long while MACD > 0, i.e. EMA12 above EMA26. This is simply an EMA crossover.
2. **Signal-line rule:** long when MACD crosses above the signal line, ideally only while MACD > 0 (with the trend).
3. **Histogram:** a shrinking histogram means momentum is slowing. A histogram turning up from below zero is the earliest (and noisiest) signal.
4. **Divergence:** a lower price low with a higher MACD low (→ 26.33 for the mechanical rule).
5. **Worked example:** EMA12 = 3,842 and EMA26 = 3,826 give MACD = **+16**. Signal = 12, so histogram = **+4**, a bullish but modest reading.

**Why it's good:** Combines trend and momentum in one panel. Universal, so anyone can reproduce it.

**Why it's bad / risks:** Lags twice (EMAs, then an EMA of their difference). Signal-line crosses whipsaw in ranges. Values are in dollars, so they are not comparable across price levels or instruments; use PPO for that (→ 26.13). Divergences can persist for a long time in strong trends.

**Expert notes:** **Evidence: (C)** for signal-line crosses and divergences as standalone signals. **(B)** for the zero-line version, which is just an EMA crossover and inherits the trend-following evidence and its caveats. MACD is very highly correlated with ROC and other momentum measures (→ 26.66). On gold H1 charts, unfiltered MACD crosses generate many trades whose average size can be close to the spread, so cost modelling decides whether anything survives. **Code it without look-ahead:** three `ewm(span=…, adjust=False)` calls, warm up 100+ bars, and shift signals by one bar. Pine: `[m, s, h] = ta.macd(close, 12, 26, 9)`.

**Related:** → 7.11 MACD · → 26.13 PPO & APO · → 26.33 Divergence · → 26.59 Schaff Trend Cycle

---

## 26.13 — PPO & APO

**Level:** 🟡 Intermediate

**What it is:** The Percentage Price Oscillator is MACD expressed as a percentage of the slow EMA. The Absolute Price Oscillator is the raw difference of two MAs (MACD without a signal line, often using SMAs).
**Formula:** `PPO = 100 × (EMA(C,12) − EMA(C,26)) / EMA(C,26)`, with signal = EMA(PPO,9) and histogram = PPO − signal. `APO = MA_fast − MA_slow`.
**Defaults:** (12, 26, 9) for PPO; APO is often (10, 20).

**What it's used for:** Comparing momentum across time and instruments. Essential for gold, whose price has more than tripled in a decade, so dollar-based MACD values from 2015 and 2026 are not comparable.

**How to use it:**
1. Use the same signals as MACD (zero line, signal cross, histogram, divergence).
2. Use thresholds in %, e.g. "trend strong when |PPO| > 1%", tested across the whole history.
3. **Worked example:** EMA12 = 3,842 and EMA26 = 3,826. MACD = 16, PPO = 16/3,826 × 100 = **0.418%**. When gold was $1,800, the same 0.418% gap would have been a MACD of only about 7.5. The PPO puts both on the same scale.

**Why it's good:** Scale-free, so you can rank instruments (gold vs silver vs platinum) or use one threshold across decades.

**Why it's bad / risks:** It inherits every MACD weakness. The sign of signals is identical to MACD's, so it is not a new opinion.

**Expert notes:** **Evidence: (C)**, as for MACD. Use PPO instead of MACD in any backtest that spans different price regimes. **Code it without look-ahead:** compute as above and shift by one bar. Gold has never had negative prices, so division by the slow EMA is safe. On back-adjusted futures it is still fine, because the percentage is computed on the adjusted series consistently.

**Related:** → 26.12 MACD · → 26.28 Rate of change & momentum · → 14.4 Silver volatility & sizing

---

## 26.14 — ADX / DMI

**Level:** 🟡 Intermediate

**What it is:** J. Welles Wilder's Directional Movement System (1978). **+DI** and **−DI** measure upward vs downward movement. **ADX** (Average Directional Index) measures *trend strength*, regardless of direction.
**Formula (Wilder, n = 14):**
- `upMove = H_t − H_{t−1}`, `downMove = L_{t−1} − L_t`.
- `+DM = upMove` if upMove > downMove and upMove > 0, else 0. `−DM = downMove` if downMove > upMove and downMove > 0, else 0.
- `+DI = 100 × RMA(+DM,n) / RMA(TR,n)`, and likewise for −DI (RMA(TR,n) is ATR).
- `DX = 100 × |+DI − −DI| / (+DI + −DI)`; `ADX = RMA(DX, n)`.
**Defaults:** 14 for both the DI and ADX smoothing. Common thresholds are ADX > 20–25 for a trend and < 20 for a range.

**What it's used for:** Deciding *whether* to use trend or mean-reversion tactics, and DI crosses for direction.

**How to use it:**
1. **Filter:** allow trend-following entries only when ADX(14) > 20 *and rising*. Allow range tactics when ADX < 20.
2. **Direction:** +DI > −DI means bullish pressure. Wilder's "extreme point" rule: after a +DI/−DI cross, take the trade only if price breaks the extreme of the crossover bar.
3. **Worked example:** +DI = 28, −DI = 12. DX = 100 × 16/40 = **40**. If ADX has been climbing from 18 to 26, gold is in a strengthening uptrend.
4. Watch for high-ADX exhaustion: ADX above about 40–50 and turning down often means the trend is maturing, not necessarily reversing.

**Why it's good:** One of the few indicators built to measure regime instead of direction. Useful as a filter.

**Why it's bad / risks:** Heavy lag (two layers of RMA). ADX often peaks after the move is mostly done. Spiky news bars (NFP, CPI) inflate DM and TR together, so readings after news can mislead. The thresholds (20, 25) are conventions, not optimised or proven values.

**Expert notes:** **Evidence: (C)** for DI crosses. **(B−/C)** for ADX as a trend filter: it sometimes reduces whipsaw, but results are parameter-sensitive. Test "trend rule with ADX filter" against "trend rule without", out of sample, after costs. ADX, Choppiness, ER and R² are close cousins (→ 26.66). **Code it without look-ahead:** all inputs use the current and previous bar only. Use `ewm(alpha=1/14, adjust=False)` for RMA and warm up 150+ bars, because ADX is RMA-of-RMA. Pine: `[dip, dim, adx] = ta.dmi(14, 14)`.

**Related:** → 26.40 Choppiness Index · → 26.63 Market regime filters · → 26.34 ATR · → 7.6 Trend & market structure

---

## 26.15 — Aroon

**Level:** 🟡 Intermediate

**What it is:** Tushar Chande's indicator (1995) measuring *how recently* the highest high and lowest low occurred. Recent highs mean an uptrend; recent lows mean a downtrend.
**Formula (period n):**
- `Aroon Up = 100 × (n − bars since the n-period high) / n`
- `Aroon Down = 100 × (n − bars since the n-period low) / n`
- `Aroon Oscillator = Up − Down` (−100 to +100)
Implementations differ on whether the window is n or n+1 bars. TradingView uses n+1 so that a value of 100 means "high on the current bar".
**Defaults:** 25 (Chande's original); TradingView defaults to 14.

**What it's used for:** Trend presence and freshness. It spots new trends early because it reacts to new highs or lows straight away.

**How to use it:**
1. **Trend up:** Up > 70 and Down < 30. **Trend down:** the reverse.
2. **Consolidation:** both below 50 and moving in parallel.
3. **Crossovers:** Up crossing above Down.
4. **Worked example (n = 25):** the 25-bar high was 3 bars ago and the low 20 bars ago. Up = 100 × 22/25 = **88**, Down = 100 × 5/25 = **20**, Oscillator = **+68**.

**Why it's good:** Measures timing, which most oscillators ignore. Simple.

**Why it's bad / risks:** Step-like and jumpy: a new extreme resets it to 100 instantly. It is essentially a Donchian-channel breakout measured in time instead of price (→ 26.37), so it adds little if you already use Donchian.

**Expert notes:** **Evidence: (C).** No independent evidence beyond what Donchian breakouts already capture. **Code it without look-ahead:** `bars_since_high = n - high.rolling(n+1).apply(np.argmax, raw=True)` (and the same with `low` and `np.argmin`) uses only past bars. `np.argmax` returns the *oldest* of tied highs; platforms differ on ties, so choose a rule (e.g. most recent tie) and document it.

**Related:** → 26.37 Donchian Channels · → 26.16 Vortex · → 26.66 Redundant combinations

---

## 26.16 — Vortex indicator

**Level:** 🟡 Intermediate

**What it is:** Etienne Botes and Douglas Siepman (2010) built this to measure upward vs downward "vortex movement": how far today's high reaches above yesterday's low, and today's low below yesterday's high.
**Formula (n = 14):**
- `VM+ = |H_t − L_{t−1}|`, `VM− = |L_t − H_{t−1}|`
- `VI+ = Σ_n VM+ / Σ_n TR`, `VI− = Σ_n VM− / Σ_n TR`
**Defaults:** 14 (21 and 28 also suggested by the authors).

**What it's used for:** Trend direction and changes, in a way similar to +DI/−DI.

**How to use it:**
1. Long when VI+ crosses above VI−. Short or flat on the reverse. Some traders require the cross bar's high or low to be broken first (like Wilder's rule).
2. Filter with the spread: |VI+ − VI−| > 0.1–0.2 suggests a real trend.
3. **Worked example:** over 14 bars ΣVM+ = 900, ΣVM− = 600, ΣTR = 800. VI+ = **1.125**, VI− = **0.75**, a clear bullish reading.

**Why it's good:** Simple, uses plain sums (no recursive smoothing), easy to code.

**Why it's bad / risks:** Very similar to DMI, so it is redundant alongside it. Crosses whipsaw in ranges.

**Expert notes:** **Evidence: (C).** The original article presented examples, not independent out-of-sample tests. **Code it without look-ahead:** `vmp = (high - low.shift(1)).abs()`, `vmm = (low - high.shift(1)).abs()`, then rolling sums, then shift the signal. In Pine, a manual script is a few lines (`math.sum`, `ta.tr`).

**Related:** → 26.14 ADX / DMI · → 26.34 ATR · → 26.66 Redundant combinations

---

## 26.17 — Parabolic SAR

**Level:** 🔵 Beginner

**What it is:** Wilder's "Stop And Reverse" (1978). It is a trailing stop that accelerates towards price as a trend extends. When price crosses it, the position flips.
**Formula (in an uptrend):** `SAR_{t+1} = SAR_t + AF × (EP − SAR_t)`.
- EP (extreme point) is the highest high of the current trend.
- AF (acceleration factor) starts at 0.02 and increases by 0.02 each time a new EP is made, up to a maximum of 0.20.
- Rule: the uptrend SAR may not be placed above the lows of the last two bars.
- When the low touches SAR, the trend flips: the new SAR = the old EP, AF resets to 0.02, and EP becomes the new lowest low. Mirror everything for downtrends.
**Defaults:** start 0.02, step 0.02, max 0.20.

**What it's used for:** Trailing stops in trends, and always-in-the-market stop-and-reverse systems.

**How to use it:**
1. Use it as a trailing stop for a trend trade entered by another method. This is the most sensible use.
2. **Worked example:** in an uptrend, SAR = 3,760, EP = 3,840, AF = 0.06. Next SAR = 3,760 + 0.06 × 80 = **3,764.80**, then capped at the lower of the last two bars' lows if those are below it.
3. On gold H1, the defaults sit very close to price, so news spikes will flip it constantly. Many traders lower the step (e.g. 0.01) or apply it on H4/daily only.

**Why it's good:** Fully mechanical, and it tightens automatically as a trend matures.

**Why it's bad / risks:** As a stop-and-reverse system it is always in the market, so in ranges it is whipsawed repeatedly, paying the spread every time. A stop placed exactly at a visible SAR level can be a crowded stop zone.

**Expert notes:** **Evidence: (C)** as a standalone system, and weak in ranging markets in most published retail tests. It is reasonable as an exit tool, but compare it with simpler exits (ATR trail, Chandelier, → 26.18). **Code it without look-ahead:** SAR for bar t+1 is computed at the close of bar t, so the stop level is known in advance. Check for a stop hit using bar t+1's low against that pre-computed SAR. Pine: `ta.sar(0.02, 0.02, 0.2)`.

**Related:** → 26.18 Supertrend & Chandelier exit · → 12.28 Trailing stops · → 26.14 ADX / DMI

---

## 26.18 — Supertrend, Chandelier exit & ATR trailing stops

**Level:** 🟡 Intermediate

**What it is:** Three volatility-based trailing stops that flip trend direction when price closes through them.
**Formulas:**
- **Supertrend (ATR period p, multiplier m):** `basicUpper = hl2 + m·ATR`, `basicLower = hl2 − m·ATR`.
  - Final lower band: `finalLower_t = basicLower_t` if basicLower_t > finalLower_{t−1} or C_{t−1} < finalLower_{t−1}, else finalLower_{t−1}. In plain words, it only ratchets up during an uptrend. The upper band is the mirror image.
  - Trend flips up when the close crosses above the final upper band, and down when it crosses below the final lower band.
  - **Defaults:** ATR 10, multiplier 3 (TradingView).
- **Chandelier exit (Chuck LeBeau):** long stop = `HH(n) − m·ATR(n)`; short stop = `LL(n) + m·ATR(n)`. **Defaults:** n = 22, m = 3.
- **ATR trailing stop:** `stop_t = max(stop_{t−1}, C_t − m·ATR)` for longs, with m commonly 2–4.

**What it's used for:** Exits and trend-state flags that adapt to volatility. Gold's volatility changes a lot between quiet Asian sessions and US data releases, so fixed-dollar stops fit it poorly.

**How to use it:**
1. **Supertrend as a filter:** long-only while the daily Supertrend is "up". Use lower-timeframe entries in that direction.
2. **Worked example (Supertrend):** hl2 = 3,800, ATR(10) = 40, m = 3. Basic lower = 3,680 and basic upper = 3,920. In an uptrend, the stop sits at 3,680 (or higher if the band has ratcheted up).
3. **Worked example (Chandelier):** HH(22) = 3,900, ATR(22) = 45. Long stop = 3,900 − 135 = **3,765**.
4. Size positions from the stop distance: risking $100 with a $135 stop means 100 ÷ 135 ≈ 0.74 oz. Convert your £ risk into $ at the current GBP/USD rate first (→ 12.5, 12.31).

**Why it's good:** Volatility-adjusted, mechanical and simple, and it keeps you in trends.

**Why it's bad / risks:** Wide stops mean small positions. In ranges they flip back and forth. A close-based flip can leave you far beyond the line on a gap. Supertrend's multiplier is easy to overfit.

**Expert notes:** **Evidence: (B−/C).** Volatility-scaled trailing exits are standard practice in systematic trend following, which has the (B) evidence described in 26.3. No independent study shows Supertrend's specific (10, 3) as special. Compare exits on the *same* entries, out of sample. **Code it without look-ahead:** each band for bar t uses ATR and closes up to t. The *stop level for t+1* is known at t's close, which is correct. Common bug: using the current bar's close to set the band and then checking the current bar's low against it, which fills at a price you could not have known. Pine: `ta.supertrend(3, 10)` (factor first).

**Related:** → 12.11 ATR-based stops and sizing · → 12.28 Trailing stops · → 26.34 ATR · → 26.17 Parabolic SAR

---

## 26.19 — Ichimoku Kinko Hyo: every line

**Level:** 🟡 Intermediate

**What it is:** A Japanese system published by Goichi Hosoda (pen name Ichimoku Sanjin) in 1969. It draws five lines built from midpoints of highs and lows, plotting some of them forward and one backward in time.
**Formulas (defaults 9, 26, 52, displacement 26):**
- **Tenkan-sen** (conversion line) = (HH9 + LL9)/2.
- **Kijun-sen** (base line) = (HH26 + LL26)/2.
- **Senkou Span A** (leading span A) = (Tenkan + Kijun)/2, **plotted 26 bars ahead**.
- **Senkou Span B** (leading span B) = (HH52 + LL52)/2, **plotted 26 bars ahead**.
- **Kumo** (cloud) = the area between Span A and Span B.
- **Chikou Span** (lagging span) = the current close, **plotted 26 bars back**.
- Platforms differ by one bar in the displacement (25 vs 26) because of how they count; check yours.
**Gold settings:** most use the defaults. Some crypto and 24-hour traders use (10, 30, 60) or (20, 60, 120). The defaults came from a six-day Japanese trading week, but that origin does not by itself make the alternatives better.

**What it's used for:** An all-in-one trend view: direction, momentum, support/resistance and confirmation.

**How to use it:**
1. **Trend:** price above the cloud = bullish, below = bearish, inside = neutral.
2. **TK cross:** Tenkan crossing above Kijun is bullish. It is "strong" if it happens above the cloud and "weak" below it.
3. **Kumo breakout:** a close above the top of the cloud.
4. **Chikou confirmation:** the current close is above the price of 26 bars ago (the Chikou is "above price").
5. **Future cloud:** Span A above Span B in the forward-plotted area = bullish "twist".
6. **Worked example:** HH9 = 3,850, LL9 = 3,790 gives Tenkan = **3,820**. HH26 = 3,880, LL26 = 3,720 gives Kijun = **3,800**. Span A = **3,810**, plotted 26 bars ahead. HH52 = 3,950, LL52 = 3,600 gives Span B = **3,775**. Price at 3,830, above Tenkan and Kijun, with A > B, is a bullish setup by the book.

**Why it's good:** Many views in one chart, and every line is objectively defined. Kijun works as a reasonable equilibrium or trailing level.

**Why it's bad / risks:** Clutter; it is easy to see whatever you want. The components are redundant with each other: all are Donchian midpoints, i.e. different-length channel centres. Lag is substantial.

**Expert notes:** **Evidence: (C).** Few rigorous independent tests exist, and published retail tests vary widely by market and period. Mechanically, Ichimoku is a set of Donchian-midpoint trend rules, so expect trend-following-like behaviour (→ 26.37). **Code it without look-ahead (critical):** the forward-plotted cloud is *already known*: the cloud value displayed at bar t was computed at bar t−26, so `cloud_at_t = spanA.shift(26)` is correct. The **Chikou is the trap**: plotted 26 bars back, it *looks* like it confirms past signals with future data. As a rule, use `close_t > close_{t−26}`, evaluated at bar t only. Never compare a past bar's price with the Chikou drawn above it, because that uses data from 26 bars in the future.

**Related:** → 7.29 Ichimoku · → 26.37 Donchian Channels · → 26.1 No-look-ahead rules

---

## 26.20 — Linear regression line, slope, R² & regression channel

**Level:** 🟡 Intermediate

**What it is:** An ordinary least-squares straight line fitted through the last n closes. It gives the following outputs:
- **Endpoint** (the "linear regression curve" or least-squares moving average, LSMA): the fitted value at the latest bar.
- **Slope:** the trend's speed in $ per bar.
- **R²:** how well a straight line fits (0 to 1), a trend-quality measure.
- **Channel:** the line ± k × standard deviation (or ± the maximum deviation) of residuals. Also called Raff channels when parallel lines go through the extreme points.
**Formula:** with x = 0…n−1, `slope b = [nΣxy − ΣxΣy] / [nΣx² − (Σx)²]`, `intercept a = (Σy − bΣx)/n`, endpoint = a + b(n−1). Standard error of the slope and a t-statistic `t = b / SE(b)` give a statistically framed trend test (with caveats about autocorrelated residuals).
**Defaults:** n = 100 for channels on TradingView's built-in tool; slope and R² commonly use 20–50 bars.

**What it's used for:** Trend direction and quality (slope, R²), mean-reversion bands (channel), and a low-lag MA (LSMA).

**How to use it:**
1. **Trend filter:** slope(50) > 0 and R²(50) > 0.5 means a clean uptrend.
2. **Channel fade:** in a flat-slope, low-R² regime, fade closes beyond ±2 standard errors.
3. **Worked example:** over 50 daily bars the slope is +$2.50/bar with R² = 0.72. That is roughly +$125 per 50 days along a tidy line. A close $60 below the line when the residual standard deviation is $25 is a −2.4σ deviation.

**Why it's good:** Statistically grounded, and it separates speed (slope) from quality (R²).

**Why it's bad / risks:** Price residuals are autocorrelated, so the textbook t-statistics overstate significance. **Repainting risk:** the drawn channel tool refits the whole line each bar, so the historical line you see is not what existed then.

**Expert notes:** **Evidence: (C)** for channel-fade trading. **(B−)** for slope- or t-stat-based trend measures, which behave like other time-series momentum measures (slope sign ≈ sign of a weighted return). **Code it without look-ahead:** compute a *rolling* regression ending at each bar (`rolling(n).apply(...)`) and store only that bar's endpoint, slope and R². Never use the chart's drawn regression channel in a backtest. Pine: `ta.linreg(close, n, 0)` is non-repainting for the endpoint.

**Related:** → 26.56 Z-score · → 26.40 Choppiness Index · → 7.23 Trendlines & channels · → 31 Advanced quant & algorithmic trading

---

## 26.21 — Heikin Ashi

**Level:** 🔵 Beginner

**What it is:** "Average bar" candles in Japanese. They are a smoothed chart type, not real prices.
**Formula:**
- `HA_close = (O + H + L + C)/4`
- `HA_open = (HA_open_{t−1} + HA_close_{t−1})/2`
- `HA_high = max(H, HA_open, HA_close)`, `HA_low = min(L, HA_open, HA_close)`

**What it's used for:** Seeing trends more clearly. Runs of same-coloured candles without lower wicks indicate a strong up-trend.

**How to use it:**
1. Trend read: green HA candles with no lower shadow = strong uptrend. Small bodies with wicks both sides = indecision.
2. Use HA for *direction* and real candles for *entries, stops and fills*.
3. **Worked example:** real bar O 3,800, H 3,830, L 3,790, C 3,820. HA_close = 15,240/4 = **3,810**. With previous HA_open = 3,780 and HA_close = 3,796, HA_open = **3,788**. HA_high = 3,830, HA_low = min(3,790, 3,788, 3,810) = **3,788**.

**Why it's good:** Cuts visual noise and helps beginners hold trends.

**Why it's bad / risks:** HA prices are not tradable. The HA close (3,810) is not the real close (3,820). **Backtests run on HA charts are a classic fake:** TradingView strategies run on an HA chart fill at HA prices by default, producing wildly optimistic results. HA also lags, so reversals show up late.

**Expert notes:** **Evidence: (C)** as a trend read; there is no independent evidence of edge. **(D)** for the many "HA strategy makes 90% win rate" claims, which are usually the HA-fill artefact. **Code it without look-ahead:** compute HA from real OHLC recursively, generate signals at HA bar close, and fill at the *real* next-bar open. In TradingView, set "Fill orders using standard OHLC" in the strategy properties when testing on HA charts.

**Related:** → 7.3 Chart types · → 11.31 Tools: TradingView strategy tester · → 26.1 No-look-ahead rules

---

## 26.22 — RSI (Relative Strength Index)

**Level:** 🔵 Beginner

**What it is:** Wilder's momentum oscillator (1978). It compares the size of recent up-closes with recent down-closes on a 0–100 scale. It measures the *balance of recent gains vs losses*, not "overbought" in any economic sense.
**Formula (n = 14):**
- `gain_t = max(C_t − C_{t−1}, 0)`, `loss_t = max(C_{t−1} − C_t, 0)`
- `avgGain = RMA(gain, n)`, `avgLoss = RMA(loss, n)` (Wilder smoothing, α = 1/n)
- `RS = avgGain / avgLoss`; `RSI = 100 − 100/(1 + RS)`
**Defaults:** 14, with levels 70/30. Common variants: 80/20 in strong trends, 9 or 7 for faster intraday reads, 2 for mean reversion (→ 26.23). In strong uptrends RSI tends to stay roughly in a 40–80 band and in downtrends roughly 20–60 (Andrew Cardwell's "range shift" idea; a rule of thumb, not a tested law).

**What it's used for:** Overextension, momentum confirmation, divergences, and regime reading via the range shift.

**How to use it:**
1. **Mean-reversion rule (ranges only):** buy when RSI crosses back above 30, sell when it crosses back below 70. Use it only when a regime filter says "range" (→ 26.63).
2. **Momentum rule (trends):** in an uptrend, buy when RSI dips to 40–50 and turns up. Treat RSI > 70 as *strength*, not a sell signal.
3. **Centre-line:** RSI > 50 roughly means gains outweigh losses. It works as a direction filter.
4. **Worked example:** avgGain = 12, avgLoss = 8 gives RS = 1.5 and RSI = 100 − 100/2.5 = **60**. Next bar gold rises $20: avgGain = (12×13 + 20)/14 = 12.571 and avgLoss = (8×13 + 0)/14 = 7.429. RS = 1.692, so RSI = **62.86**.

**Why it's good:** Bounded scale, universal, and good for spotting stretched conditions and momentum shifts.

**Why it's bad / risks:** "Overbought" sells in a trending gold market are a classic way to lose. In 2024–2025-style gold rallies, daily RSI sat above 70 for long stretches while price kept rising ⏳ (check the chart for the period you care about). RSI values differ between platforms if smoothing differs (RMA vs EMA vs SMA, → 26.2).

**Expert notes:** **Evidence: (C)** for 70/30 reversal signals on their own. **(B−)** for very short-term RSI mean reversion on *equity indices* (see 26.23), which is not established for gold. Momentum use (RSI > 50 as a filter) is just a trend filter with trend-following's evidence and caveats. **Code it without look-ahead:** `delta = close.diff(); up = delta.clip(lower=0); dn = -delta.clip(upper=0); rs = up.ewm(alpha=1/14, adjust=False).mean() / dn.ewm(alpha=1/14, adjust=False).mean(); rsi = 100 - 100/(1+rs)`, warm up 100+ bars, and shift signals. Pine: `ta.rsi(close, 14)`.

**Related:** → 7.12 RSI · → 26.23 RSI(2) & Connors RSI · → 26.33 Divergence · → 10.13 Mean reversion

---

## 26.23 — RSI(2) & Connors RSI

**Level:** 🟡 Intermediate

**What it is:** Two short-term mean-reversion tools popularised by Larry Connors.
- **RSI(2):** Wilder's RSI with a 2-period lookback. It is extremely sensitive and measures 1–3-day pullbacks.
- **Connors RSI (CRSI)**, introduced in 2012: `CRSI = [RSI(C, 3) + RSI(Streak, 2) + PercentRank(ROC_1, 100)] / 3`.
  - *Streak* = the number of consecutive up closes (positive), down closes (negative) or 0 if unchanged.
  - *PercentRank* = the % of the previous 100 one-bar returns that are lower than today's return.
**Defaults:** RSI(2) with levels 10/90 (or 5/95). CRSI (3, 2, 100) with levels 10/90 (or 5/95).

**What it's used for:** Buying short-term dips inside a long-term uptrend, and selling short-term rips in downtrends.

**How to use it (Connors & Alvarez-style rule, as published for US stocks/ETFs):**
1. Filter: close > SMA(200).
2. Entry: RSI(2) < 10 (or CRSI < 10–15) at the close. Buy at the close or next open (decide which and stick to it).
3. Exit: close > SMA(5) (their common exit), or RSI(2) > 70. Many versions use no stop loss, which is a serious risk, especially on leveraged gold CFDs.
4. **Worked example (CRSI):** RSI(3) = 15. The streak is −3 days, so RSI(streak, 2) = 10. Today's return ranks at the 5th percentile of the last 100. CRSI = (15 + 10 + 5)/3 = **10**, a deep short-term oversold reading.

**Why it's good:** Clear, mechanical rules, short holding periods, and a high win rate in the authors' published tests.

**Why it's bad / risks:** High win rate with occasional large losses (negatively skewed). Without a stop, one trend break can wipe out months of gains. Gold sometimes trends for weeks through "oversold" readings. Short holding periods mean cost per trade matters a lot.

**Expert notes:** **Evidence: (B−/C).** The headline statistics come from Connors Research's own books and data, mostly on US equities and equity ETFs. Short-term reversal in equity indices has some independent support, but the effect has reportedly weakened in recent years, and there is no strong independent evidence that it transfers to gold. Test it on gold yourself, out of sample, with full costs and a defined worst-case stop. **Code it without look-ahead:** streak needs a simple loop. PercentRank must compare today's return with the *previous* 100 returns only: `roc.rolling(101).apply(lambda x: (x[:-1] < x[-1]).mean()*100, raw=True)`. If you "buy at the close", note that you need the close to compute the signal; in live trading you would act a few minutes before the close on a near-final value, which differs slightly. Be honest about that in the backtest.

**Related:** → 26.22 RSI · → 10.13 Mean reversion · → 28 Named strategies & famous trading methods

---

## 26.24 — Stochastic RSI

**Level:** 🟡 Intermediate

**What it is:** Tushar Chande and Stanley Kroll (1994) applied the Stochastic formula to RSI values instead of price. It shows where RSI sits within its own recent range, making a hypersensitive oscillator.
**Formula:** `StochRSI = (RSI − LL(RSI, n)) / (HH(RSI, n) − LL(RSI, n))` on a 0–1 scale (often ×100).
**Defaults (TradingView):** RSI 14, Stochastic 14, %K smoothing 3, %D smoothing 3. Levels 80/20.

**What it's used for:** Timing entries within a trend: catching pullback lows and highs faster than RSI does.

**How to use it:**
1. In an uptrend (e.g. close > EMA50), buy when %K crosses above %D from below 20.
2. Ignore the overbought readings in an uptrend; they are constant.
3. **Worked example:** RSI = 45, the 14-bar RSI low = 30 and high = 70. StochRSI = (45 − 30)/40 = **0.375** (37.5).

**Why it's good:** Very fast, and it gives many timing signals.

**Why it's bad / risks:** Too fast: it slams between 0 and 100 constantly, so most signals are noise. When RSI's range is tiny (flat market), StochRSI swings full scale on trivial moves. If RSI's high equals its low you divide by zero; guard against that.

**Expert notes:** **Evidence: (C).** An oscillator of an oscillator. It does not add information beyond RSI, just sensitivity. **Code it without look-ahead:** rolling min/max of RSI over n bars ending at t, then SMA smoothing. Return NaN when max = min. Pine: `ta.stoch(rsi, rsi, rsi, 14)` then `ta.sma(…, 3)`.

**Related:** → 26.22 RSI · → 26.25 Stochastic oscillator · → 26.66 Redundant combinations

---

## 26.25 — Stochastic oscillator

**Level:** 🔵 Beginner

**What it is:** George Lane's oscillator (1950s). It measures where the close sits within the recent high–low range: 100 = closing at the top of the range, 0 = at the bottom.
**Formula:**
- `fast %K = 100 × (C − LL_n) / (HH_n − LL_n)`
- `slow %K = SMA(fast %K, 3)`
- `%D = SMA(slow %K, 3)`
**Defaults:** (14, 3, 3) = "slow stochastic". Levels 80/20. Fast stochastic = (14, 1, 3).

**What it's used for:** Overbought/oversold within ranges, %K/%D crosses, and divergences. Lane himself stressed divergence.

**How to use it:**
1. **Range rule:** buy when %K crosses above %D below 20, and sell when it crosses below %D above 80, only in a range regime.
2. **Trend pullback rule:** in an uptrend, buy when slow %K rises back above 20.
3. **Worked example:** HH14 = 3,880, LL14 = 3,760, close = 3,850. Fast %K = 100 × 90/120 = **75**.

**Why it's good:** Intuitive (where did we close in the range?) and quick to react.

**Why it's bad / risks:** Pinned at extremes in trends. Fast %K is exactly the close's position inside a Donchian channel (→ 26.37), so it repeats information you may already have. Lots of crosses mean lots of costs.

**Expert notes:** **Evidence: (C).** Independent tests of stochastic crossover rules have generally found little or no edge after costs. **Code it without look-ahead:** `ll = low.rolling(n).min(); hh = high.rolling(n).max()`. These *include* bar t, which is correct here because the close is compared with a range that includes the current bar, unlike breakouts. Pine: `ta.stoch(close, high, low, 14)`.

**Related:** → 7.13 Stochastics · → 26.26 Williams %R · → 26.37 Donchian Channels · → 26.66 Redundant combinations

---

## 26.26 — Williams %R

**Level:** 🔵 Beginner

**What it is:** Larry Williams' range oscillator (1973). It is the fast stochastic flipped onto a 0 to −100 scale.
**Formula:** `%R = −100 × (HH_n − C) / (HH_n − LL_n)`. Identity: **%R = fast %K − 100**.
**Defaults:** 14. Levels −20 (overbought) and −80 (oversold).

**What it's used for:** The same as the stochastic. Williams used it partly as a *momentum* tool: repeated readings near 0 confirm strength.

**How to use it:**
1. Treat −20 to 0 as "closing near the highs": strength in trends, stretch in ranges.
2. A failure swing (pushes to −20 that fail on later rallies) is a possible exhaustion sign.
3. **Worked example (same data as 26.25):** %R = −100 × (3,880 − 3,850)/120 = **−25**, which is exactly 75 − 100.

**Why it's good:** Simple and unsmoothed, so it reacts instantly.

**Why it's bad / risks:** It is identical to fast %K, so using both is double-counting. It is noisy.

**Expert notes:** **Evidence: (C).** **Code it without look-ahead:** as for the stochastic. Pine: `ta.wpr(14)`.

**Related:** → 26.25 Stochastic oscillator · → 26.66 Redundant combinations

---

## 26.27 — CCI (Commodity Channel Index)

**Level:** 🟡 Intermediate

**What it is:** Donald Lambert's indicator (1980), originally for cyclical commodities. It measures how far the typical price is from its average, in units of mean absolute deviation.
**Formula:** `TP = (H+L+C)/3`; `CCI = (TP − SMA(TP,n)) / (0.015 × MD)`, where `MD = mean(|TP_i − SMA(TP,n)|)` over the n bars. Lambert chose the 0.015 constant so that most readings (he aimed for roughly 70–80%) fall between −100 and +100. The actual share depends on the data.
**Defaults:** 20, with levels ±100 (and ±200 for extremes).

**What it's used for:** Overextension and trend emergence. Lambert's original use was *buy* when CCI rose above +100 (a new trend emerging), not sell.

**How to use it:**
1. **Trend-emergence rule:** long when CCI crosses above +100; exit when it falls back below +100 (or below 0).
2. **Mean-reversion rule:** in a range, fade moves beyond ±200 that turn back inside.
3. "Woodies CCI" (a trader community method) uses CCI(14) with zero-line rejects and trend-line breaks on the CCI itself. It is discretionary (C).
4. **Worked example:** TP = 3,830, SMA(TP,20) = 3,800, MD = 20. CCI = 30/(0.015 × 20) = 30/0.3 = **+100**.

**Why it's good:** It scales by recent variability, so thresholds adapt somewhat to volatility.

**Why it's bad / risks:** Unbounded, so "extreme" is relative. It is highly correlated with a Bollinger z-score and with stochastics (→ 26.66).

**Expert notes:** **Evidence: (C).** **Code it without look-ahead:** mean deviation must use *each window's own* SMA: `tp.rolling(n).apply(lambda x: np.mean(np.abs(x - x.mean())), raw=True)`. Using today's SMA for older bars inside a vectorised shortcut is a common bug, though not a look-ahead one. Pine: `ta.cci(hlc3, 20)`.

**Related:** → 26.56 Z-score · → 26.35 Bollinger Bands · → 26.66 Redundant combinations

---

## 26.28 — Rate of change (ROC) & momentum

**Level:** 🔵 Beginner

**What it is:** The simplest momentum measures: how much price has changed over n bars.
**Formulas:** `Momentum = C_t − C_{t−n}` (in $); `ROC = 100 × (C_t / C_{t−n} − 1)` (in %). Log version: `ln(C_t / C_{t−n})`.
**Defaults:** 10, 12, 14 for oscillator use; 20, 60, 126 and 252 days (1, 3, 6, 12 months) for time-series momentum.

**What it's used for:** Direction and speed of moves. It is the raw ingredient of most trend-following strategies.

**How to use it:**
1. **Time-series momentum (TSMOM):** long gold if the 12-month return > 0, otherwise flat or short. Size by volatility (→ 12.12).
2. **Oscillator use:** ROC(10) crossing zero, or extreme readings relative to its own history.
3. **Worked example:** close = 3,850, close 10 bars ago = 3,700. Momentum = **+150**. ROC = (3,850/3,700 − 1) × 100 = **+4.05%**.

**Why it's good:** Transparent and parameter-light. Time-series momentum is one of the best-documented effects in futures markets.

**Why it's bad / risks:** Raw ROC is noisy. A single extreme bar dropping out of the window ("base effect") changes the reading. Momentum crashes at sharp reversals are real.

**Expert notes:** **Evidence: (B)** for 1–12-month time-series momentum across diversified futures portfolios (Moskowitz, Ooi & Pedersen 2012; Hurst, Ooi & Pedersen 2017), with weaker results in the 2010s and strong performance in some recent trend years. Evidence for gold *alone* is much thinner and period-dependent. **(C)** for short-term ROC oscillator crossovers. Almost every trend indicator (MA crossovers, MACD, breakouts) is a smoothed version of ROC, so they agree most of the time (→ 26.66). **Code it without look-ahead:** `close.pct_change(n)`; for monthly TSMOM, rebalance on the *next* day after month-end.

**Related:** → 10.8 Trend following & time-series momentum · → 22.20 Evidence: trend following in gold · → 26.12 MACD

---

## 26.29 — TRIX

**Level:** 🟡 Intermediate

**What it is:** Jack Hutson's (early 1980s) one-bar rate of change of a triple-smoothed EMA. Heavy smoothing filters out short cycles.
**Formula:** `E3 = EMA(EMA(EMA(C, n), n), n)`; `TRIX = 100 × (E3_t / E3_{t−1} − 1)`; signal = EMA(TRIX, 9).
**Defaults:** n = 15 (18 also common); signal 9.

**What it's used for:** Smooth trend and momentum reading, zero-line crosses and signal crosses.

**How to use it:**
1. Long when TRIX crosses above zero; exit on a cross below.
2. A faster variant: TRIX crossing its signal line.
3. **Worked example:** E3 today = 3,801.9, yesterday = 3,800.0. TRIX = 100 × 1.9/3,800 = **+0.05%**.

**Why it's good:** Very smooth, with few signals and therefore low trading costs.

**Why it's bad / risks:** Large lag. It behaves like a long-period MACD/PPO.

**Expert notes:** **Evidence: (C).** Functionally a trend filter, so compare it against a plain EMA crossover with similar lag. **Code it without look-ahead:** three chained `ewm` calls, warm-up of 5×n or more, and shift signals.

**Related:** → 26.7 DEMA, TEMA · → 26.13 PPO · → 26.28 ROC

---

## 26.30 — Ultimate Oscillator

**Level:** 🟡 Intermediate

**What it is:** Larry Williams' oscillator (1976). It blends buying pressure over three timeframes to reduce the false signals single-period oscillators give.
**Formula:**
- `BP = C − min(L, C_{t−1})` (buying pressure)
- `TR = max(H, C_{t−1}) − min(L, C_{t−1})`
- `Avg7 = ΣBP_7 / ΣTR_7`, `Avg14 = ΣBP_14 / ΣTR_14`, `Avg28 = ΣBP_28 / ΣTR_28`
- `UO = 100 × (4·Avg7 + 2·Avg14 + Avg28) / 7`
**Defaults:** 7, 14, 28; levels 70/30.

**What it's used for:** Williams' specific divergence-based buy and sell signals.

**How to use it (Williams' buy rule):**
1. A bullish divergence: price makes a lower low while UO makes a higher low.
2. The divergence low in UO is below 30.
3. UO then rises above the high between the two lows: buy.
4. Exit when UO > 70, or when it exceeds 50 and then falls below 45 (one variant).
5. **Worked example:** Avg7 = 0.60, Avg14 = 0.55, Avg28 = 0.50. UO = 100 × (2.4 + 1.1 + 0.5)/7 = **57.14**.

**Why it's good:** Multi-timeframe, with a precise published rule set, so it is testable.

**Why it's bad / risks:** Signals are rare. The divergence rules require swing detection, which adds subjectivity unless coded (→ 26.33).

**Expert notes:** **Evidence: (C).** No strong independent evidence. **Code it without look-ahead:** BP and TR use only the previous close. Rolling sums are causal. The divergence part must use confirmed pivots (→ 26.33). In Pine, write it by hand (about ten lines); check your platform's built-in version against this formula.

**Related:** → 26.33 Divergence · → 26.22 RSI · → 26.66 Redundant combinations

---

## 26.31 — Awesome & Accelerator oscillators

**Level:** 🔵 Beginner

**What it is:** Bill Williams' momentum tools from his "Trading Chaos" approach.
**Formulas:**
- **Awesome Oscillator (AO)** = `SMA(hl2, 5) − SMA(hl2, 34)`, drawn as a histogram (green if higher than the previous bar, red if lower).
- **Accelerator Oscillator (AC)** = `AO − SMA(AO, 5)`, the "acceleration" of momentum.
**Defaults:** 5/34 and 5.

**What it's used for:** Williams' momentum signals: zero-line cross, "saucer" (three-bar histogram pattern above zero turning up) and "twin peaks" (two AO troughs below zero, the second higher).

**How to use it:**
1. **Zero cross:** AO crosses above 0, i.e. the 5-SMA of median price crosses above the 34-SMA. This is just an MA crossover.
2. **Saucer (bullish):** AO above zero; two consecutive red bars (falling) then a green bar. Buy above that bar's high.
3. **Worked example:** SMA5(hl2) = 3,820 and SMA34(hl2) = 3,790 give AO = **+30**. If SMA5(AO) = 22, AC = **+8**.

**Why it's good:** Fully defined, with visual patterns that are easy to code.

**Why it's bad / risks:** AO is an MA-crossover oscillator under another name (like MACD with SMAs and median price). The saucer and twin-peak rules have no published independent evidence.

**Expert notes:** **Evidence: (C)**, and **(D)** for the "chaos theory" framing in Williams' books, which borrows scientific vocabulary without testable claims. **Code it without look-ahead:** simple rolling means, then the pattern rules on completed bars. Pine: `ta.sma(hl2,5) - ta.sma(hl2,34)`.

**Related:** → 26.55 Williams fractals & Alligator · → 26.12 MACD · → 26.66 Redundant combinations

---

## 26.32 — Other oscillators: CMO, DPO, KST, Coppock, RVI, Balance of Power

**Level:** 🟡 Intermediate

**What it is:** Six less common oscillators you will meet on platforms.
- **Chande Momentum Oscillator (CMO):** `100 × (Su − Sd)/(Su + Sd)`, where Su and Sd are the *sums* of up and down closes over n (default 9). Range ±100. Identity: CMO = 2 × RSI − 100 when the RSI is computed with simple sums instead of Wilder smoothing.
- **Detrended Price Oscillator (DPO):** `C_{t − (n/2 + 1)} − SMA(C, n)` (StockCharts definition, n = 20). It removes trend to show cycles. Many platforms plot it *shifted back* (centred), which looks prescient.
- **Know Sure Thing (KST)**, by Martin Pring: a weighted sum of four smoothed ROCs. Daily defaults are `ROC10 SMA10 ×1 + ROC15 SMA10 ×2 + ROC20 SMA10 ×3 + ROC30 SMA15 ×4`, with signal SMA9.
- **Coppock curve:** `WMA(ROC(14) + ROC(11), 10)` on **monthly** bars. It was designed (Edwin Coppock, 1962) for buying US stock-index bottoms when it turns up from below zero.
- **Relative Vigor Index (RVI):** `(C − O)/(H − L)` smoothed with symmetric 1-2-2-1 weights and summed over 10 bars. Signal = 1-2-2-1 weighted average of RVI. The idea is that in uptrends closes tend to be above opens.
- **Balance of Power (BOP):** `(C − O)/(H − L)`, usually smoothed by SMA(14). It is the bar-by-bar "who won the bar" measure.

**What it's used for:** Alternative momentum and cycle reads. KST and Coppock are long-horizon; DPO is for cycle measurement.

**How to use it:**
1. CMO: same rules as RSI but with ±50 levels. 
2. DPO: measure the typical distance between DPO peaks to estimate a cycle length, then use it for analysis, not as a signal.
3. KST: signal-line crosses on weekly charts as a slow momentum signal.
4. Coppock on gold: a monthly Coppock turning up from below zero is a slow, rare signal. It was designed for equities, so test before using it on gold.
5. BOP and RVI: confirmation of bar-level pressure. Note that on 24-hour gold CFDs the daily "open" is an arbitrary 17:00 New York (22:00 UK) price, so C − O measures only the period since that time.

**Why it's good:** Each offers a slightly different angle on the same momentum information.

**Why it's bad / risks:** Every one is a rearrangement of past returns. Adding them to RSI or MACD adds parameters, not information.

**Expert notes:** **Evidence: (C)** for all six. **Look-ahead warning for DPO:** the centred plot uses price from n/2+1 bars *after* the SMA's centre. In a backtest, use DPO only as computed at bar t (StockCharts form), never the shifted plot. **Code it without look-ahead:** all are rolling sums or ratios of past bars; shift signals by one bar.

**Related:** → 26.22 RSI · → 26.28 ROC · → 26.61 Ehlers indicators · → 26.66 Redundant combinations

---

## 26.33 — Divergence: a mechanical definition for any oscillator

**Level:** 🟡 Intermediate

**What it is:** A *divergence* happens when price and an oscillator disagree at swing points.
- **Regular bullish:** price makes a lower low, oscillator makes a higher low. It suggests downside momentum is fading.
- **Regular bearish:** price makes a higher high, oscillator makes a lower high.
- **Hidden bullish:** price makes a higher low, oscillator a lower low. It suggests trend continuation.
- **Hidden bearish:** price makes a lower high, oscillator a higher high.

**What it's used for:** Spotting possible exhaustion, or continuation, using RSI, MACD, stochastics, OBV, CCI or the Ultimate Oscillator.

**How to use it — a codeable definition:**
1. **Pivot low:** bar i is a pivot low if its low is the lowest of bars i−k…i+k (k = 3–5). **It is only known at bar i+k.**
2. Find the two most recent pivot lows within L bars (e.g. 5 ≤ gap ≤ 60).
3. Read the oscillator at those same bars (or its minimum within ±2 bars of each pivot).
4. **Regular bullish** if price_low2 < price_low1 and osc2 > osc1, optionally requiring osc1 < 30 (RSI).
5. **Trigger:** require confirmation, e.g. the close breaks the high of the bar after pivot 2, or the oscillator crosses its signal line. Enter at the *next* bar after the trigger.
6. **Worked example:** gold low #1 at 3,700 with RSI 26; low #2 at 3,680 with RSI 34, confirmed 3 bars later. The divergence is valid. The entry is placed only once the bar after the confirmation closes above the pivot-2 swing-high trigger.

**Why it's good:** Once defined this way it becomes testable instead of hindsight art.

**Why it's bad / risks:** In strong trends, divergences repeat many times before (if ever) the turn. "Triple divergence" stories are survivorship: you remember the one that worked. Pivot confirmation delay (k bars) eats much of the move.

**Expert notes:** **Evidence: (C).** There is very little rigorous independent evidence that divergence signals predict reversals after costs. Most published claims are chart examples. **Code it without look-ahead (critical):** the single most common divergence backtest bug is marking the pivot at bar i using bars i+1…i+k. Your signal timestamp must be **i+k or later**. Pine's `ta.pivotlow(k, k)` returns the value at the confirmation bar, which is correct, but the plotted label is offset back k bars, so the chart *looks* earlier than it was.

**Related:** → 7.26 Divergences · → 26.55 Williams fractals · → 23.5 Swing points (fractals): the mechanical definition · → 11.8 Look-ahead bias

---

## 26.34 — ATR & NATR (Average True Range)

**Level:** 🔵 Beginner

**What it is:** Wilder's (1978) measure of average bar size, including gaps. It measures *volatility* in price units and says nothing about direction.
**Formula:** `TR = max(H − L, |H − C_{t−1}|, |L − C_{t−1}|)`; `ATR = RMA(TR, n)`. **NATR** = 100 × ATR / C (ATR as % of price).
**Defaults:** 14. Gold traders also use ATR(5) for "recent" volatility, ATR(20–22) for stop and sizing models (Turtle "N" = 20-day ATR), and daily ATR on intraday charts via the higher-timeframe call.

**What it's used for:** Stop distances, position sizing, profit targets, volatility filters, normalising other indicators, and building bands (Keltner, Supertrend, Chandelier).

**How to use it:**
1. **Stops:** stop = entry − m × ATR (m = 1.5–3 is common).
2. **Sizing:** units = (risk in $) ÷ (m × ATR). Example: risk $200, stop 2 × $50 = $100, so **2 oz**.
3. **Filter:** some traders skip breakouts when ATR is at a 6-month low; others *only* take breakouts from such quiet periods. Test both, because opinions differ and the result is market-specific.
4. **Worked example:** H = 3,840, L = 3,800, previous close = 3,780. TR = max(40, 60, 20) = **60** (a gap up made the true range bigger than the bar). ATR_prev = 50, so new ATR = (50 × 13 + 60)/14 = **50.71**. With close at 3,830, NATR = **1.32%**.

**Why it's good:** The most useful "measuring" indicator: robust, simple, and essential for risk control.

**Why it's bad / risks:** It is backward-looking. It cannot anticipate a CPI release or a central-bank shock, and ATR will be low just before the event that blows it up. Gold's intraday ATR varies strongly by hour (→ 8.7), so a 24-hour ATR understates London/NY moves and overstates Asian ones. Don't treat ATR as a signal; rising ATR is not "bullish" or "bearish".

**Expert notes:** **Evidence: (A)** as a measure of volatility; volatility clustering (today's volatility predicts near-term volatility) is one of the most robust facts in finance. **(C)** for directional signals based on ATR. Volatility-scaled sizing has good support in the volatility-targeting literature (→ 12.12). **Code it without look-ahead:** TR uses only the previous close. RMA smoothing via `ewm(alpha=1/n, adjust=False)`. For intraday stops based on daily ATR, use *yesterday's completed* daily ATR. Pine: `ta.atr(14)`.

**Related:** → 7.14 ATR & volatility · → 12.11 ATR-based stops and sizing · → 26.18 Supertrend & Chandelier exit · → 8.7 Typical volatility by hour

---

## 26.35 — Bollinger Bands, %B & BandWidth

**Level:** 🔵 Beginner

**What it is:** John Bollinger's bands (1980s): a moving average with bands k standard deviations above and below. They measure price relative to recent volatility.
**Formula:** `mid = SMA(C, n)`; `σ = population standard deviation of C over n`; `upper = mid + k·σ`; `lower = mid − k·σ`.
- `%B = (C − lower)/(upper − lower)`: 1 = at the upper band, 0 = at the lower band.
- `BandWidth = (upper − lower)/mid`: a volatility measure.
**Defaults:** (20, 2). Bollinger's own suggestion is to widen k for longer n (about 1.9 for 10 periods, 2.1 for 50).

**What it's used for:** Volatility regimes (squeeze and expansion), mean reversion in ranges, "walking the band" in trends, and relative highs and lows.

**How to use it:**
1. **Squeeze:** BandWidth at a 6-month (≈125-bar) low flags compression. Trade the *direction* of the breakout, not the squeeze itself (Bollinger's "The Squeeze").
2. **Mean reversion (range regime only):** buy a close back inside the lower band after a close below it. Target the middle band.
3. **Trend:** repeated closes at or above the upper band (%B ≥ 1) in an uptrend are strength ("walking the bands"), not a sell signal.
4. Bollinger recommends pairing the bands with a volume or momentum indicator of a *different* kind (e.g. MFI, → 26.46), not another price oscillator.
5. **Worked example:** SMA20 = 3,800 and σ = 30 give bands of **3,860 / 3,740**. A close at 3,845 gives %B = 105/120 = **0.875**. BandWidth = 120/3,800 = **3.16%**.

**Why it's good:** Adapts to volatility automatically, so the same rules work in quiet and wild gold markets.

**Why it's bad / risks:** Price is not normally distributed; gold has fat tails and volatility clusters, so "95% of the time inside the bands" is false in practice and the share varies. Band touches are not signals by themselves. Fading upper-band touches in a trending market is a common way to lose.

**Expert notes:** **Evidence: (C)** for band-touch reversals; independent tests generally find weak or no edge after costs. **(B−)** for BandWidth as a *volatility* measure, since it is a rescaled standard deviation and volatility clusters. %B is an exact rescaling of the z-score: **%B = 0.5 + z/(2k)** (→ 26.56, 26.66). **Code it without look-ahead:** `close.rolling(20).std(ddof=0)` matches Bollinger's population standard deviation (pandas default ddof=1 gives slightly wider bands). Pine: `ta.bb(close, 20, 2)`.

**Related:** → 7.15 Bollinger Bands · → 26.36 Keltner Channels · → 26.58 TTM Squeeze · → 26.56 Z-score

---

## 26.36 — Keltner Channels

**Level:** 🔵 Beginner

**What it is:** An envelope around a moving average whose width comes from average range.
- **Original (Chester Keltner, 1960):** 10-day SMA of typical price ± 10-day SMA of (H − L).
- **Modern version** (popularised in the 1980s; the version on most platforms): `mid = EMA(C, n)`, `bands = mid ± m × ATR(p)`.
**Defaults:** TradingView uses EMA 20, multiplier 2, ATR 10. Multipliers of 1.5–2.5 are common. TTM Squeeze uses 1.5 (→ 26.58).

**What it's used for:** Trend channels, breakout triggers, pullback targets, and squeeze detection when combined with Bollinger Bands.

**How to use it:**
1. **Trend breakout:** a close above the upper band in the direction of the higher-timeframe trend is a momentum entry. Trail the stop at the middle line.
2. **Pullback:** in an uptrend, buy a pullback to the EMA midline.
3. **Squeeze:** Bollinger Bands fully inside Keltner Channels means volatility is compressed (→ 26.58).
4. **Worked example:** EMA20 = 3,800, ATR10 = 45, m = 2 gives **3,890 / 3,710**. With m = 1.5: **3,867.5 / 3,732.5**. The Bollinger Bands from 26.35 (3,860 / 3,740) sit *inside* the 1.5× Keltner, so the squeeze is ON.

**Why it's good:** Smoother than Bollinger (ATR changes more slowly than standard deviation), and widths are in "bar-size" units that traders relate to.

**Why it's bad / risks:** Like all channels: in ranges, breakouts fail; in trends, fades fail. You need a regime view.

**Expert notes:** **Evidence: (C)** for Keltner rules specifically. Channel-breakout trend following as a family is (B) (→ 26.37). **Code it without look-ahead:** EMA + ATR, both causal. Breakout tests compare the close with the band computed on the *same* bar, which is legitimate because the band uses the close as one input, but stating it explicitly avoids confusion. Fill at the next bar. Pine: `ta.kc(close, 20, 2)`.

**Related:** → 7.16 Keltner Channels & the squeeze · → 26.35 Bollinger Bands · → 26.58 TTM Squeeze

---

## 26.37 — Donchian Channels

**Level:** 🔵 Beginner

**What it is:** Richard Donchian's price channel: the highest high and lowest low of the last n bars, with a midline. It measures the recent range.
**Formula:** `upper = HH(H, n)`, `lower = LL(L, n)`, `mid = (upper + lower)/2`.
**Defaults:** 20. The Turtle rules (1980s, published later by former Turtles) used 20-day breakouts with 10-day exits (System 1) and 55-day breakouts with 20-day exits (System 2).

**What it's used for:** Breakout trend following, trailing exits, and range definition. Many other tools are built on it (stochastics, %R, Aroon, Ichimoku).

**How to use it:**
1. **Entry:** buy when the close (or the high, intraday) exceeds the highest high of the *previous* 20 bars.
2. **Exit:** sell when price falls below the lowest low of the previous 10 bars.
3. **Size:** risk a fixed fraction of equity per N (= ATR(20)) unit, as in the Turtle rules (→ 10.11).
4. **Worked example:** HH20 (prior bars) = 3,900, LL20 = 3,700, mid = 3,800. A daily close at 3,905 triggers a long at the next open. The initial stop is 2N below the entry. With N = $55, the stop is $110 away.

**Why it's good:** Simple, robust, few parameters, and part of the best-documented trend-following family. It catches every big trend by construction.

**Why it's bad / risks:** Low win rate (trend systems typically win well under half their trades) and long drawdowns. Many false breakouts in ranges, and gold has long ranging periods. Stops beyond obvious highs and lows can be crowded.

**Expert notes:** **Evidence: (B)** for channel-breakout rules across diversified futures (e.g. Szakmary, Shen & Sharma 2010 found channel and MA rules profitable across many commodity futures over decades), with the usual caveats: returns decay, costs and slippage matter, and single-market results (gold only) are noisy. **Code it without look-ahead (critical):** `upper = high.rolling(20).max().shift(1)`. Without `shift(1)` a "close > upper" condition can never fire, or, if you use the high, it fires on bars where you couldn't know the level. Pine: `ta.highest(high, 20)[1]`.

**Related:** → 10.11 Breakout systems: Donchian channels & the Turtle rules · → 7.28 Donchian channels & trend-following · → 26.15 Aroon · → 26.25 Stochastic oscillator

---

## 26.38 — Standard deviation & historical volatility (incl. range-based estimators)

**Level:** 🟡 Intermediate

**What it is:** Statistical measures of how spread out returns are.
- **Standard deviation of price** (in $): what Bollinger uses.
- **Historical (realised) volatility (HV):** the standard deviation of *log returns*, annualised: `HV = stdev(ln(C_t/C_{t−1}), n) × √A`, where A = bars per year. Use 252 for exchange trading days. For 24×5 CFD data some use ~260 weekdays. Intraday: multiply by bars per day.
- **Range-based estimators**, which use OHLC and are more efficient than close-to-close:
  - **Parkinson:** `σ² = [1/(4·ln2)] × mean[(ln(H/L))²]`
  - **Garman–Klass:** `σ² = mean[0.5·(ln(H/L))² − (2ln2 − 1)·(ln(C/O))²]`
  - **Rogers–Satchell** (handles drift) and **Yang–Zhang** (adds overnight gaps; it suits sessions with closes).
**Defaults:** HV(20) ≈ one month, HV(60), HV(252).

**What it's used for:** Volatility targeting, option pricing comparison (HV vs implied, → 26.41), regime detection and risk limits.

**How to use it:**
1. **Volatility targeting:** position size = target vol ÷ forecast vol. Example: target 10% annual vol, gold HV = 20%, so hold 0.5× notional of equity (→ 12.12).
2. **Regime:** HV(20) / HV(252) > 1.5 marks an unusually volatile period. Some strategies reduce size then.
3. **Worked example:** daily log-return stdev = 1.2%. HV = 1.2% × √252 = 1.2 × 15.87 = **19.0%** a year.

**Why it's good:** Solid statistics. Volatility forecasting works far better than return forecasting.

**Why it's bad / risks:** Close-to-close HV on 24-hour CFD data depends on which close you use. Square-root-of-time scaling assumes independent returns. Price standard deviation (in $) scales with price level, so use returns.

**Expert notes:** **Evidence: (A)** for volatility clustering and the usefulness of realised-volatility forecasts (the GARCH literature, and HAR models using daily, weekly and monthly realised variance). **(B)** for volatility-targeted sizing improving risk-adjusted returns in many assets, though the benefit varies by asset and period. **Code it without look-ahead:** `np.log(close).diff().rolling(n).std() * np.sqrt(252)`. For Garman–Klass on gold CFDs, the "open" is the broker's daily open at their roll time, so be consistent.

**Related:** → 12.12 Volatility targeting · → 26.41 Implied volatility · → 26.56 Z-score · → 11.20 Return metrics: CAGR, volatility & volatility drag

---

## 26.39 — Chaikin volatility & the Mass Index

**Level:** 🟡 Intermediate

**What it is:** Two range-expansion measures.
- **Chaikin Volatility (Marc Chaikin):** the rate of change of an EMA of the high–low range. `EMA_HL = EMA(H − L, 10)`; `CV = 100 × (EMA_HL_t − EMA_HL_{t−10}) / EMA_HL_{t−10}`. Defaults 10/10.
- **Mass Index (Donald Dorsey, 1990s):** `ratio = EMA(H−L, 9) / EMA(EMA(H−L, 9), 9)`; `MI = Σ ratio over 25 bars`. Dorsey's "reversal bulge": MI rises above 27 then falls back below 26.5, which he said warns of a trend reversal (direction is not given by MI itself).

**What it's used for:** Spotting when ranges are expanding or contracting quickly, often around tops and bottoms.

**How to use it:**
1. Chaikin's own interpretation: a sharp rise in CV in a short time is often seen near bottoms (panic); a slow rise is often seen near tops. Treat this as a hypothesis to test.
2. Mass Index bulge: on 27 → below 26.5, take a trade in the direction opposite the prevailing 9-EMA trend, with confirmation.
3. **Worked example:** EMA10(H−L) is 55 today and 40 ten bars ago. CV = (55 − 40)/40 × 100 = **+37.5%**: ranges are widening fast.

**Why it's good:** Captures change in volatility, not just its level.

**Why it's bad / risks:** Ignores gaps (uses H − L, not TR). Gold's range expansion is dominated by scheduled news, so CV largely tracks the calendar (→ 06). Reversal interpretations are author claims.

**Expert notes:** **Evidence: (C)** for both. **Code it without look-ahead:** chained EMAs and `pct_change(10)` on them; causal.

**Related:** → 26.34 ATR · → 26.38 Historical volatility · → 06 Economic calendar & event trading

---

## 26.40 — Choppiness Index

**Level:** 🟡 Intermediate

**What it is:** E. W. Dreiss's index (Australian commodity trader), measuring whether the market is trending or choppy on a 0–100 scale. It is based on fractal-dimension ideas.
**Formula:** `CHOP = 100 × log10( Σ_{i=0}^{n−1} ATR(1)_{t−i} / (HH_n − LL_n) ) / log10(n)`. ATR(1) is just the true range.
**Defaults:** 14. Common levels are 61.8 (choppy) and 38.2 (trending). These are Fibonacci numbers used by convention, not derived.

**What it's used for:** A regime filter: enable trend strategies when CHOP is low, range strategies when it is high.

**How to use it:**
1. Allow trend entries only when CHOP(14) < 38.2–50; allow range fades when CHOP > 61.8.
2. Extended high CHOP (consolidation) often precedes a breakout. Combine with a squeeze measure.
3. **Worked example:** sum of 14 true ranges = 700, 14-bar range = 200. Ratio 3.5; log10 3.5 = 0.544; log10 14 = 1.146. CHOP = **47.5** (neutral). If the range were 400 (trending): ratio 1.75 → CHOP ≈ **21.2**. If the range were 100: ratio 7 → CHOP ≈ **73.7** (choppy).

**Why it's good:** Directly measures "path vs net range", which is what trend and range strategies care about.

**Why it's bad / risks:** It describes the past n bars, so it lags regime shifts. The thresholds are conventions.

**Expert notes:** **Evidence: (C).** It is conceptually close to Kaufman's ER and ADX (→ 26.66). Choose one regime measure, not three. **Code it without look-ahead:** `tr.rolling(n).sum()`, `high.rolling(n).max() - low.rolling(n).min()`, all causal. Guard against a zero range.

**Related:** → 26.8 KAMA & the efficiency ratio · → 26.14 ADX · → 26.63 Market regime filters

---

## 26.41 — Implied volatility for gold: GVZ & option-implied vol

**Level:** 🟠 Advanced

**What it is:** *Implied volatility (IV)* is the volatility that makes an option-pricing model match the market price of options, i.e. the market's forecast of future volatility. For gold:
- **GVZ (Cboe Gold ETF Volatility Index):** a 30-day implied-volatility index computed with VIX-style methodology from options on the SPDR Gold Shares ETF (GLD). It is published by Cboe and republished as FRED series *GVZCLS* ⏳.
- **COMEX gold option IV** (CME's options on GC futures), via platform data or CME's CVOL indices ⏳ (check availability and licensing).

**What it's used for:** Expected move sizing, comparing implied with realised volatility (the "volatility risk premium"), event-risk reading, and option strategy selection (→ 29).

**How to use it:**
1. **Expected daily move ≈ IV ÷ √252.** Example: GVZ = 24 → 24/15.87 ≈ **1.51%** per day ≈ **$57** at $3,800 (a one-standard-deviation move, under simple assumptions).
2. **IV vs HV:** IV well above HV(20) means options price in more movement than recent history shows (often before events). IV below HV is rare and suggests cheap options.
3. **Regime:** rising GVZ often accompanies sharp gold moves *in either direction*. Unlike the equity VIX, gold IV often rises on rallies too.
4. ⏳ For scale only: FRED's GVZCLS showed readings from the mid-20s to the high-30s during the first half of 2026 (checked December 2026). Check the current value.

**Why it's good:** Forward-looking, priced by people with money at risk, and it reacts to known upcoming events.

**Why it's bad / risks:** GLD options are not the whole gold market. GVZ data has gaps and can be stale intraday. IV is a risk-neutral price that includes a risk premium, not a pure forecast.

**Expert notes:** **Evidence: (B)** that implied volatility is an informative (if biased upward) forecast of realised volatility, which is well established for equity indices and documented for commodities. The volatility risk premium (IV > subsequent RV on average) is widely documented, but harvesting it involves tail risk. **(C)** for using GVZ levels as directional gold signals. **Code it without look-ahead:** GVZ's daily value is taken around the US options close (late afternoon New York, roughly 21:00–21:15 UK ⏳), and FRED posts it with a delay. Align it to the bar that *follows* its publication.

**Related:** → 9.23 Implied volatility & the GVZ · → 26.38 Historical volatility · → 29 Options trading A–Z · → 10.23 Volatility strategies II

---

## 26.42 — Volume on gold: which volume can you trust?

**Level:** 🔵 Beginner

**What it is:** Gold has no single "volume". Most trading is OTC (over the counter) in London, where no consolidated volume exists. What you see depends on the feed:
- **COMEX GC/MGC futures:** real exchange volume (contracts traded). This is the best public proxy for activity.
- **Gold ETFs (GLD, IAU, UK-listed ETCs):** real share volume in that product only.
- **Spot/CFD (XAU/USD at a broker):** usually **tick volume**, the number of price updates from that broker's feed, not ounces traded.

**What it's used for:** Deciding which volume indicators (26.43–26.52) mean anything on your chart.

**How to use it:**
1. For volume indicators, use COMEX front-month or a continuous contract, aligned to your CFD timestamps (watch the 17:00–18:00 ET daily break and rolls, → 8.9, 8.10).
2. If you only have tick volume, treat it as an *activity / volatility proxy*. Tick volume is often reported to track real volume reasonably well in FX, but the fit is imperfect and broker-specific.
3. Expect volume spikes at the London open, the LBMA auctions, US data at 13:30 UK and the COMEX open/close (→ 8.7). "Volume divergence" around these times is often just the clock.

**Why it's good:** Choosing the right volume source stops you reading meaning into noise.

**Why it's bad / risks:** Futures volume jumps around roll dates (open interest moves between months), creating false "accumulation" signals on continuous charts.

**Expert notes:** **Evidence:** volume–volatility correlation is (A). Volume-based *directional* indicators are mostly (C). **Code it without look-ahead:** confirm that your data provider's bar volume is final at bar close; some live feeds revise it.

**Related:** → 7.18 Volume: why spot/CFD volume isn't real · → 27 Order flow, volume & auction market theory · → 9.10 Futures open interest & volume

---

## 26.43 — OBV, PVT & NVI/PVI

**Level:** 🔵 Beginner

**What it is:** Cumulative volume lines that try to show whether volume is flowing in on up moves or down moves.
- **On-Balance Volume (OBV)**, by Joe Granville (1963): `OBV_t = OBV_{t−1} + V_t` if C_t > C_{t−1}; `− V_t` if C_t < C_{t−1}; unchanged otherwise.
- **Price-Volume Trend (PVT):** `PVT_t = PVT_{t−1} + V_t × (C_t − C_{t−1})/C_{t−1}`. Volume is weighted by the % move, not just its sign.
- **Negative/Positive Volume Index (NVI/PVI)**, by Paul Dysart, popularised by Norman Fosback: NVI changes only on days when volume *falls*: `NVI_t = NVI_{t−1} × (1 + ROC_1)`. PVI changes only on days when volume rises. The idea is that "smart money" trades on quiet days.
**Defaults:** none for OBV/PVT, though many add a 20-period MA signal line. NVI is often compared with its 255-day EMA (Fosback's convention).

**What it's used for:** Confirmation of trends and spotting divergences between price and volume flow.

**How to use it:**
1. **Confirmation:** a new price high with a new OBV high counts as confirmed. A price high with a lower OBV high counts as a bearish divergence (→ 26.33).
2. **OBV breakout:** OBV breaking its own trendline or prior high *before* price does. Granville's main idea.
3. **Worked example (GC futures volume):** day 1 close up, volume 210,000 → OBV +210,000. Day 2 close down, volume 180,000 → OBV +30,000. Day 3 close up, volume 250,000 → OBV +280,000.

**Why it's good:** Simple and widely followed. PVT is a slightly better-designed version of the same idea.

**Why it's bad / risks:** OBV assigns a whole day's volume to the sign of a tiny close-to-close change. The absolute level is meaningless (it depends on the start date), so only its shape matters. On CFD tick volume, it measures quote activity.

**Expert notes:** **Evidence: (C).** Neely, Rapach, Tu & Zhou (2014) found that OBV-based and other technical signals had some in-sample and modest out-of-sample predictive power for the *US equity premium*, which is weak support at best and not evidence for gold. Fosback's NVI statistics are the author's own data on US stocks. **Code it without look-ahead:** `obv = (np.sign(close.diff()) * vol).fillna(0).cumsum()`; for continuous futures, splice volume carefully across rolls. Pine: `ta.obv`.

**Related:** → 26.42 Volume on gold · → 26.44 A/D line · → 26.33 Divergence

---

## 26.44 — Accumulation/Distribution line & Chaikin Oscillator

**Level:** 🟡 Intermediate

**What it is:** Marc Chaikin's cumulative volume line, which weights each bar's volume by *where the close sits within the bar's range*.
**Formula:**
- `MFM = ((C − L) − (H − C)) / (H − L)` (money flow multiplier, −1 to +1)
- `MFV = MFM × V`; `ADL_t = ADL_{t−1} + MFV_t`
- **Chaikin Oscillator** = `EMA(ADL, 3) − EMA(ADL, 10)`.
**Defaults:** 3/10 for the oscillator.

**What it's used for:** Seeing whether closes are consistently near highs (accumulation) or lows (distribution), and divergences against price.

**How to use it:**
1. Divergence: price makes a new high while the ADL does not.
2. Chaikin Oscillator crossing zero in the direction of the trend as a momentum confirmation.
3. **Worked example:** H 3,840, L 3,800, C 3,830. MFM = (30 − 10)/40 = **0.5**. With volume 200,000 contracts, MFV = **+100,000**.

**Why it's good:** Uses intrabar close location, which is more information than OBV's up/down sign.

**Why it's bad / risks:** Ignores gaps entirely: a big gap up that closes mid-range registers as neutral. A bar with H = L divides by zero. On 24-hour gold, the daily close location depends on the arbitrary 17:00 New York cut.

**Expert notes:** **Evidence: (C).** **Code it without look-ahead:** causal by construction. Set MFM = 0 when H = L. Pine: `ta.accdist`.

**Related:** → 26.45 Chaikin Money Flow · → 26.43 OBV · → 26.66 Redundant combinations

---

## 26.45 — Chaikin Money Flow (CMF)

**Level:** 🟡 Intermediate

**What it is:** Chaikin's bounded version of the A/D idea: money-flow volume summed over a window and divided by total volume.
**Formula:** `CMF = Σ_n MFV / Σ_n V` (range −1 to +1).
**Defaults:** 20 (Chaikin often used 21). Thresholds of ±0.05 (to filter noise) and ±0.25 (strong) are common.

**What it's used for:** Buying vs selling pressure over a window, confirmation and divergence.

**How to use it:**
1. Long bias when CMF > +0.05; short bias when < −0.05.
2. Breakout confirmation: a price breakout with CMF > 0 and rising.
3. **Worked example:** ΣMFV(20) = 300,000 and ΣV(20) = 4,000,000 give CMF = **+0.075**, mild buying pressure.

**Why it's good:** Bounded and window-based (no start-date dependence, unlike ADL).

**Why it's bad / risks:** It has the same close-location and gap blind spots as ADL. On gold CFDs it is tick-volume-weighted close location.

**Expert notes:** **Evidence: (C).** **Code it without look-ahead:** rolling sums; causal. Pine: write it manually from `close`, `high`, `low`, `volume`, or use the built-in CMF indicator.

**Related:** → 26.44 A/D line · → 26.46 MFI · → 26.42 Volume on gold

---

## 26.46 — Money Flow Index (MFI)

**Level:** 🔵 Beginner

**What it is:** Gene Quong and Avrum Soudack's volume-weighted RSI.
**Formula:**
- `TP = (H+L+C)/3`; raw money flow = `TP × V`.
- Positive flow = sum of raw flow over n bars where TP rose vs the previous bar; negative flow = sum where TP fell.
- `MR = positive / negative`; `MFI = 100 − 100/(1 + MR)`.
**Defaults:** 14, levels 80/20 (90/10 for extremes).

**What it's used for:** Overbought/oversold with volume, and divergences. Bollinger recommends it as a volume companion to his bands.

**How to use it:**
1. In ranges, MFI > 80 turning down marks potential exhaustion; < 20 turning up the reverse.
2. Divergence vs price at swing points (→ 26.33).
3. **Worked example:** positive flow (14) = 6.0bn, negative = 4.0bn. MR = 1.5, MFI = **60**.

**Why it's good:** Adds volume weighting to the RSI concept.

**Why it's bad / risks:** It is highly correlated with RSI because the sign comes from price direction. The volume part adds little when the volume is CFD ticks.

**Expert notes:** **Evidence: (C).** Note that MFI uses *simple sums*, not Wilder smoothing, so it reacts more abruptly than RSI. **Code it without look-ahead:** rolling sums of conditional flows; causal. Pine: `ta.mfi(hlc3, 14)`.

**Related:** → 26.22 RSI · → 26.35 Bollinger Bands · → 26.66 Redundant combinations

---

## 26.47 — VWAP, anchored VWAP & VWAP bands

**Level:** 🟡 Intermediate

**What it is:** The Volume-Weighted Average Price since an anchor point. Institutions use it as an execution benchmark ("did we buy better than VWAP?").
**Formula:** `VWAP_t = Σ_{anchor..t}(TP_i × V_i) / Σ_{anchor..t} V_i`. **Bands:** `σ_VWAP = √[ Σ V_i (TP_i − VWAP_t)² / Σ V_i ]`, with bands at VWAP ± 1, 2, 3 σ.
- **Session VWAP:** reset each session. For gold you must choose the reset: the CME Globex day starting 18:00 ET (23:00 UK), 00:00 UTC, or the London open. Different choices give different lines.
- **Anchored VWAP (AVWAP)**, popularised by Brian Shannon: anchored to a meaningful event such as a swing low, a news release, the start of the month or a gap.

**What it's used for:** Fair value for the session, intraday trend bias (above or below VWAP), mean-reversion targets, and execution benchmarking.

**How to use it:**
1. **Bias:** above a rising session VWAP = intraday long bias.
2. **Reversion:** in a non-trending session, fade moves to ±2σ with a target of VWAP.
3. **AVWAP from a major low:** acts as the average cost of everyone who bought since that low. A first retest from above is often watched as support.
4. **Worked example:** three bars with TP 3,800 (vol 100), 3,810 (vol 300), 3,820 (vol 100). VWAP = 1,905,000/500 = **3,810**.

**Why it's good:** A real benchmark used by real execution desks, with an intuitive "average cost" meaning.

**Why it's bad / risks:** On spot/CFD it is tick-weighted, not volume-weighted, and the session reset is arbitrary in a 24-hour market. Late in a session VWAP barely moves, so its "support" is just a static level.

**Expert notes:** **Evidence: (B)** as an *execution benchmark* (standard institutional practice). **(C)** for VWAP as a directional signal; independent tests are scarce. VWAP-based reversion on index futures is popular among intraday traders, but evidence is mostly anecdotal. **Code it without look-ahead:** cumulative sums *within* the session, reset at the anchor timestamp. The band σ uses the VWAP at time t. Don't use the session's final VWAP for earlier bars. Pine: `ta.vwap(hlc3)` (session anchor) or the built-in Anchored VWAP drawing tool. Use `ta.vwap(src, anchor_condition)` in code.

**Related:** → 7.17 VWAP & anchored VWAP · → 26.10 VWMA · → 27 Order flow, volume & auction market theory · → 8.31 How big players execute

---

## 26.48 — Volume Oscillator

**Level:** 🔵 Beginner

**What it is:** The percentage difference between a fast and a slow moving average of volume.
**Formula:** `VO = 100 × (EMA(V, fast) − EMA(V, slow)) / EMA(V, slow)`.
**Defaults:** TradingView uses 5/10 (EMA). Others use 14/28.

**What it's used for:** Telling whether current volume is above or below normal. It is used to confirm breakouts.

**How to use it:**
1. Breakout confirmation: require VO > 0 (or > +10%) on the breakout bar.
2. A falling VO during a trend's pullback is described as healthy.
3. **Worked example:** EMA5(V) = 220,000 and EMA10(V) = 200,000 give VO = **+10%**.

**Why it's good:** Simple, normalised.

**Why it's bad / risks:** On gold, volume has a strong *time-of-day* pattern. A 5-vs-10-bar comparison on H1 mostly detects "London/NY just opened". Normalise by the same hour's average instead, i.e. relative volume (RVOL): volume ÷ average volume at this hour over the last 20 days.

**Expert notes:** **Evidence: (C).** **Code it without look-ahead:** causal EMAs. RVOL by hour uses `groupby(hour)` with a rolling window over prior days only, so shift by one day.

**Related:** → 26.42 Volume on gold · → 8.7 Typical volatility by hour · → 7.27 Breakouts vs false breakouts

---

## 26.49 — Force Index

**Level:** 🔵 Beginner

**What it is:** Alexander Elder's measure (from *Trading for a Living*, 1993) combining price change and volume.
**Formula:** `FI_raw = (C_t − C_{t−1}) × V_t`; FI(2) = EMA(FI_raw, 2) for short-term timing; FI(13) = EMA(FI_raw, 13) for intermediate trend.
**Defaults:** 2 and 13.

**What it's used for:** Elder uses FI(2) dips below zero in an uptrend as buy points, and FI(13) as a trend and divergence gauge.

**How to use it:**
1. Trend: EMA(13) of price rising. Entry: FI(2) goes negative (a pullback), then buy above that bar's high.
2. FI(13) divergence vs price at highs as a warning.
3. **Worked example:** the close is up $15 on 180,000 contracts, so FI_raw = **+2,700,000**, a large positive force bar.

**Why it's good:** A clear, testable pullback-in-trend rule.

**Why it's bad / risks:** Dominated by volume spikes (news, rolls). Unbounded, so levels are not comparable over time unless normalised.

**Expert notes:** **Evidence: (C).** Elder's results are his own examples. **Code it without look-ahead:** causal. Normalise by the rolling standard deviation for cross-period comparison.

**Related:** → 26.50 Elder Ray & Elder Impulse · → 26.42 Volume on gold

---

## 26.50 — Elder Ray & the Elder Impulse system

**Level:** 🟡 Intermediate

**What it is:** Two more of Alexander Elder's tools.
- **Elder Ray:** `Bull Power = H − EMA(C, 13)`; `Bear Power = L − EMA(C, 13)`. They measure how far bulls pushed above (and bears below) the 13-bar average value.
- **Impulse system:** colours each bar by combining the slope of EMA(13) and the slope of the MACD histogram (12, 26, 9). Both rising = green (no shorting allowed), both falling = red (no buying allowed), mixed = blue (either allowed).

**What it's used for:** Trend-pullback entries and a "permission" filter on trade direction.

**How to use it:**
1. **Elder Ray buy:** EMA(13) rising, Bear Power negative but rising (bears weakening). Buy above the prior bar's high.
2. **Impulse:** never buy on a red bar or short on a green bar. Elder intends this as a censorship rule, not an entry trigger.
3. **Worked example:** EMA13 = 3,810, H = 3,835, L = 3,795. Bull Power = **+25**, Bear Power = **−15**.

**Why it's good:** The Impulse system is a sensible example of using indicators to *forbid* trades rather than to generate them.

**Why it's bad / risks:** It is still EMA- and MACD-based, so it inherits their lag. In choppy gold sessions colours flip constantly.

**Expert notes:** **Evidence: (C).** **Code it without look-ahead:** slopes compare bar t with t−1; causal.

**Related:** → 26.49 Force Index · → 26.12 MACD · → 13 Trading psychology & discipline

---

## 26.51 — Ease of Movement (EMV)

**Level:** 🟡 Intermediate

**What it is:** Richard Arms' indicator relating price change to volume: how easily price moves.
**Formula:**
- `DM = (H + L)/2 − (H_{t−1} + L_{t−1})/2` (midpoint move)
- `BR = (V / scale) / (H − L)` (box ratio; scale is a constant such as 10,000 or 100,000,000 to make numbers readable)
- `EMV = DM / BR`, usually smoothed with SMA(14).

**What it's used for:** High positive EMV = price rising easily on light volume. Near-zero = heavy volume needed to move price.

**How to use it:**
1. Long bias when SMA(EMV, 14) crosses above zero.
2. **Worked example (scale 10,000):** midpoints 3,820 today vs 3,800 yesterday, so DM = 20. V = 200,000, so V/scale = 20; H − L = 40, so BR = 0.5. EMV = 20/0.5 = **40**.

**Why it's good:** An unusual angle (efficiency of movement per unit of volume).

**Why it's bad / risks:** The values depend on the arbitrary scale. It is very noisy unsmoothed and meaningless on tick volume. Division by zero when H = L.

**Expert notes:** **Evidence: (C).** **Code it without look-ahead:** causal. Guard H = L.

**Related:** → 26.42 Volume on gold · → 26.8 KAMA & the efficiency ratio

---

## 26.52 — Klinger Volume Oscillator (KVO)

**Level:** 🟠 Advanced

**What it is:** Stephen Klinger's oscillator comparing short- and long-term "volume force". It was designed to catch long-term money-flow trends while staying sensitive to short-term reversals.
**Formula (common published form):**
- `trend = +1` if (H+L+C) > (H+L+C)_{t−1}, else −1
- `dm = H − L`; `cm = cm_{t−1} + dm` if the trend is unchanged, else `dm_{t−1} + dm`
- `VF = V × |2 × (dm/cm) − 1| × trend × 100` (published versions differ in this line)
- `KVO = EMA(VF, 34) − EMA(VF, 55)`; signal = EMA(KVO, 13)
**Defaults:** 34, 55, 13. **Implementations differ.** TradingView's built-in, for example, uses a simplified form (signed volume by hlc3 direction, then EMA 34 − EMA 55). Two platforms can disagree.

**What it's used for:** Signal-line crosses in the direction of the trend, and divergences.

**How to use it:**
1. Trend filter: e.g. the 100-bar EMA of price. Take only KVO/signal crosses in that direction.
2. Divergence at swing points (→ 26.33).
3. Before trusting any result, check which formula your platform uses and reproduce it in your own code.

**Why it's good:** A multi-timescale volume indicator, popular on futures.

**Why it's bad / risks:** Complex and poorly standardised. On tick volume it is a volatility-weighted momentum indicator.

**Expert notes:** **Evidence: (C).** Formula ambiguity is a red flag for any published backtest: you cannot replicate it without the exact code. **Code it without look-ahead:** all terms use bars t and t−1. Warm up 200+ bars for the 55-EMA.

**Related:** → 26.43 OBV · → 26.48 Volume Oscillator · → 26.66 Redundant combinations

---

## 26.53 — Pivot points: classic, Fibonacci, Camarilla, Woodie, DeMark

**Level:** 🔵 Beginner

**What it is:** Support and resistance levels calculated from the *previous* period's high (H), low (L), close (C) and sometimes open (O). Floor traders used them for decades. Daily pivots use the prior day; weekly and monthly pivots use the prior week or month.
**Formulas** (worked with prior day H = 3,860, L = 3,780, C = 3,840, range R = 80, O = 3,800):
- **Classic (floor):** `P = (H+L+C)/3` = **3,826.67**. `R1 = 2P − L` = 3,873.33; `S1 = 2P − H` = 3,793.33; `R2 = P + R` = 3,906.67; `S2 = P − R` = 3,746.67; `R3 = H + 2(P − L)` = 3,953.33; `S3 = L − 2(H − P)` = 3,713.33.
- **Fibonacci:** same P. `R1/R2/R3 = P + 0.382R / 0.618R / 1.000R` = 3,857.23 / 3,876.11 / 3,906.67; `S1/S2/S3 = P − …` = 3,796.11 / 3,777.23 / 3,746.67.
- **Camarilla** (Nick Scott, 1989): `R_k = C + R × 1.1/d`, with d = 12, 6, 4, 2 for R1–R4. Here R1 = 3,847.33, R2 = 3,854.67, R3 = 3,862, R4 = 3,884; S1 = 3,832.67, S2 = 3,825.33, S3 = 3,818, S4 = 3,796. Common rule: fade at R3/S3, breakout beyond R4/S4.
- **Woodie:** `P = (H + L + 2C)/4` = **3,830**; R1 = 2P − L = 3,880; S1 = 2P − H = 3,800; R2 = P + R = 3,910; S2 = P − R = 3,750. Some platforms use today's open instead of yesterday's close.
- **DeMark:** `X = 2H + L + C` if C > O; `H + 2L + C` if C < O; `H + L + 2C` if C = O. `P = X/4`; `R1 = X/2 − L`; `S1 = X/2 − H`. Here C > O, so X = 15,340, P = **3,835**, R1 = **3,890**, S1 = **3,810**.

**What it's used for:** Pre-computed intraday levels for targets, stops and bias (above P = bullish).

**How to use it:**
1. Decide *which* daily candle defines the prior day for gold: the 17:00 New York close (22:00 UK) is the most common for spot/CFD; COMEX settlement for futures (→ 26.2). Pivots differ otherwise.
2. Use them as reference levels for reaction, not as automatic entries.
3. Test, for example: "first touch of R1 in the London session, fade with stop beyond R2", against random levels at the same distance.

**Why it's good:** Objective, known before the session starts, and widely watched (some self-fulfilment is possible).

**Why it's bad / risks:** With 7–9 levels per method and five methods, price is always near *some* pivot, so confirmation bias is guaranteed. The level depends on the arbitrary daily cut in a 24-hour market.

**Expert notes:** **Evidence: (C).** Some academic work on FX (e.g. Osler's research on stop-loss and take-profit order clustering at round numbers) supports the idea that *order clustering* creates reactions at salient levels, but there is little rigorous evidence that pivot formulas specifically add value over round numbers or prior highs and lows. **Code it without look-ahead:** pivots for day D use day D−1's completed OHLC: `daily.shift(1)` then forward-fill onto intraday bars. Using day D's own H/L is a severe and common bug.

**Related:** → 7.22 Pivot points · → 7.8 Round numbers · → 7.9 Previous day/week/month highs & lows · → 26.2 Building blocks

---

## 26.54 — Fibonacci tools

**Level:** 🔵 Beginner

**What it is:** Levels based on ratios derived from the Fibonacci sequence, drawn between a swing low and a swing high (or the reverse).
- **Retracements:** 23.6%, 38.2%, 50% (not a Fibonacci ratio, but always included), 61.8%, 78.6% (√0.618) and sometimes 88.6%.
- **Extensions:** 127.2% (√1.618), 161.8%, 261.8% of the swing, measured from the swing start.
- **Projections:** A-B-C swings, with the target at `C ± k × |B − A|` for k = 0.618, 1.0, 1.618.
- **Fans, arcs, time zones:** lines, arcs and vertical lines spaced by Fibonacci ratios or numbers.

**What it's used for:** Pullback entry zones, profit targets, and confluence with other levels. Harmonic patterns (→ 25) and ICT's OTE (→ 23.31) build on these ratios.

**How to use it:**
1. **Mechanical swing definition** (otherwise it is untestable): use confirmed pivots (k bars each side) or a zigzag with a minimum swing size of, say, 3 × daily ATR, and only the *most recent confirmed* swing.
2. **Worked example:** swing low 3,600 → high 3,900 (range 300). Retracements: 38.2% → **3,785.4**, 50% → **3,750**, 61.8% → **3,714.6**, 78.6% → **3,664.2**. Extensions from the low: 127.2% → **3,981.6**, 161.8% → **4,085.4**.
3. Rule to test: buy the first touch of the 50–61.8% zone in an uptrend with a stop below 78.6%. Compare against the same rule with *random* levels (e.g. 45–58%) as a control.

**Why it's good:** Gives structure to pullback trading, and many people watch these levels.

**Why it's bad / risks:** With five retracement levels spread over a swing, the average gap between levels is small, so price will "respect" one of them almost every time; this is near-unfalsifiable when applied after the fact. Swing choice is subjective. Zigzag tools **repaint** (the last leg changes until confirmed).

**Expert notes:** **Evidence: (D)** for the claim that Fibonacci ratios have special predictive power in markets. Nature's spirals do not make 61.8% special in gold. **(C)** for retracement zones as generic pullback areas, where any "middle third of the swing" rule behaves similarly. **Code it without look-ahead:** the swing high and low must be confirmed (k bars after the pivot) at the time levels are drawn. Never use a zigzag's final legs as of the end of the data. Fibonacci time zones are (D).

**Related:** → 7.21 Fibonacci · → 23.31 Optimal trade entry (OTE) · → 25 Chart & candlestick pattern encyclopedia · → 26.33 Divergence

---

## 26.55 — Williams fractals, the Alligator & Gator

**Level:** 🟡 Intermediate

**What it is:** Bill Williams' tools from *Trading Chaos* (1995).
- **Fractal (up):** a bar whose high is higher than the highs of the 2 bars before and the 2 bars after (a 5-bar pattern). Down fractals are the mirror. It is identical to a k = 2 pivot (→ 23.5).
- **Alligator:** three smoothed MAs (SMMA = RMA) of median price `hl2`, each shifted forward:
  - Jaw = SMMA(13) shifted 8 bars ahead
  - Teeth = SMMA(8) shifted 5 ahead
  - Lips = SMMA(5) shifted 3 ahead
- **Gator Oscillator:** `|Jaw − Teeth|` drawn above zero and `−|Teeth − Lips|` below. It shows the lines converging ("sleeping") or diverging ("eating").

**What it's used for:** Williams' system: wait while the Alligator "sleeps" (lines intertwined), then enter on a fractal breakout outside the Alligator's mouth once the lines fan out in order.

**How to use it:**
1. **Trend state:** Lips > Teeth > Jaw = up-trend ("eating"); intertwined = no trade.
2. **Entry:** buy stop one tick above the most recent *confirmed* up fractal that is above the Teeth.
3. **Exit:** close below the Lips (fast) or Teeth (slower).
4. Example: an up fractal printed at 3,862 is only known 2 bars later. Your buy stop at 3,862.10 is placed from then on.

**Why it's good:** A complete, mechanical rule set, so it is testable.

**Why it's bad / risks:** The Alligator is three moving averages, i.e. an MA-ribbon trend filter with heavy lag. Fractals mark every minor swing, giving many false breakouts.

**Expert notes:** **Evidence: (C)** for the system, and **(D)** for the "chaos theory" framing. **Code it without look-ahead:** (1) Fractals are known only 2 bars after the middle bar, so the signal timestamp is t+2. Platforms draw the arrow on the middle bar, which looks like foresight. (2) The forward shift of the Alligator is *not* look-ahead: the value shown at bar t was computed at t−8. In code, `jaw_at_t = smma13.shift(8)`. Using unshifted values is fine too, but it is then a different, faster indicator.

**Related:** → 23.5 Swing points (fractals): the mechanical definition · → 26.31 Awesome & Accelerator oscillators · → 26.11 MA ribbons · → 26.33 Divergence

---

## 26.56 — Z-score

**Level:** 🟡 Intermediate

**What it is:** The number of standard deviations a value is from its rolling mean: a universal way to say "how unusual is this?".
**Formula:** `z_t = (x_t − mean(x, n)) / stdev(x, n)`, where x can be price, returns, a spread (gold − β × silver), a ratio (gold/silver), volume, or any indicator.
**Defaults:** n = 20 (intraday or short swing), 50, 100 or 252. Common thresholds are ±2 (unusual) and ±3 (extreme), though these only map to normal-distribution probabilities if the data were normal, which market data are not.

**What it's used for:** Mean-reversion entries, normalising indicators so they are comparable across time and markets, outlier detection, and pairs trading (→ 14.29).

**How to use it:**
1. **Price z-score:** fade |z| > 2 only in range regimes, with a target of z = 0.
2. **Returns z-score:** a daily return with z = −4 marks a shock day, useful for event studies and risk alerts.
3. **Spread z-score (pairs):** enter when the gold/silver spread z > 2, exit at 0, stop at z = 4 *and* a time stop.
4. **Worked example:** close 3,880, SMA20 3,800, stdev 32 → z = 80/32 = **+2.5**.

**Why it's good:** Scale-free and simple. It makes thresholds portable.

**Why it's bad / risks:** Fat tails mean z = 3 happens far more often than the normal distribution's roughly 0.3% (two-sided). In trends, the price z-score stays high (prices are non-stationary). A z-score of *price* assumes reversion to a moving mean, which is a strong assumption.

**Expert notes:** **Evidence: (B)** as a normalisation tool. **(C)** for raw price-z mean reversion on gold. Note the identity with Bollinger %B: z = 2k × (%B − 0.5) (→ 26.35). **Code it without look-ahead (critical):** use rolling or expanding windows *ending at t*. A z-score computed with the full-sample mean and standard deviation is a textbook look-ahead bug that makes almost any mean-reversion test look brilliant.

**Related:** → 26.35 Bollinger Bands · → 14.29 Pairs & spread trades: mechanics · → 10.13 Mean reversion · → 11.8 Look-ahead bias

---

## 26.57 — Hurst exponent & variance ratio

**Level:** 🔴 Expert

**What it is:** Statistics that test whether a price series tends to trend, mean-revert or behave like a random walk.
- **Hurst exponent (H):** about 0.5 for a random walk, > 0.5 persistent (trending), < 0.5 anti-persistent (mean-reverting). It is estimated by rescaled range (R/S), detrended fluctuation analysis (DFA), or by how the variance of lagged differences scales: `Var(ln C_{t+τ} − ln C_t) ∝ τ^{2H}`, so H = half the slope of log(variance) against log(τ).
- **Variance ratio (Lo & MacKinlay, 1988):** `VR(q) = Var(q-period returns) / (q × Var(1-period returns))`. VR > 1 means positive autocorrelation (trending), VR < 1 means mean reversion. It comes with a proper statistical test that allows for changing volatility.
**Defaults:** for rolling Hurst, windows of 100–500 bars with lags 2–20 or 2–100. VR with q = 2, 5, 10, 20.

**What it's used for:** Regime classification (trend vs mean-revert), choosing strategy type, and sanity-checking claims that "gold trends" or "gold mean-reverts" on a given timeframe.

**How to use it:**
1. Compute a rolling VR(q) or Hurst on returns for each timeframe you trade (e.g. H1, daily).
2. Only treat a value as meaningful if it is outside the confidence band from the test, or from simulations of random walks with the same length and volatility. That band is wide for short windows.
3. **Worked example:** with 250 daily bars, a rolling Hurst of 0.56 might look "trending". Simulated random walks of 250 bars routinely give estimates from about 0.45 to 0.60 or wider, depending on the estimator. So 0.56 alone proves nothing. Always run the simulation for your own estimator and window length.

**Why it's good:** It asks the right question (is there any serial dependence to exploit?) and is grounded in statistics.

**Why it's bad / risks:** Estimates are noisy and biased in small samples (classic R/S is biased upward). Volatility clustering can masquerade as long memory. Rolling-Hurst "regime switches" are mostly estimation noise.

**Expert notes:** **Evidence: (B)** for the *method* (the variance-ratio test is standard econometrics; Lo's 1991 modified R/S test found little evidence of long memory in US stock returns once short-term dependence was handled). **(C)** for rolling-Hurst trading signals. For gold, published results vary by period, frequency and method, so test your own data rather than relying on a quoted number. **Code it without look-ahead:** rolling windows ending at t. Compute the random-walk null distribution offline once.

**Related:** → 26.63 Market regime filters · → 26.40 Choppiness Index · → 31 Advanced quant & algorithmic trading · → 11.26 Regime analysis

---

## 26.58 — TTM Squeeze

**Level:** 🟡 Intermediate

**What it is:** John Carter's volatility-breakout indicator (from *Mastering the Trade*), based on the earlier Bollinger-inside-Keltner idea.
**Formula (common open-source version):**
- **Squeeze ON:** both Bollinger Bands (20, 2.0) are inside the Keltner Channels (20, 1.5 × ATR). Shown as red/black dots.
- **Squeeze OFF ("fired"):** the Bollinger Bands move back outside the Keltners.
- **Momentum histogram:** `linreg( C − avg( avg(HH20, LL20), SMA20 ), 20, 0 )`, i.e. the linear-regression endpoint of the close minus the average of the Donchian midline and the SMA.
- Later "Squeeze Pro" versions use three Keltner widths (1.0, 1.5, 2.0) for squeeze intensity. Carter's commercial code is proprietary; public versions are reconstructions.

**What it's used for:** Finding volatility compression and trading the expansion in the direction of momentum.

**How to use it:**
1. Wait for at least ~5 consecutive squeeze-ON bars.
2. When it fires, go long if momentum > 0 and rising, short if < 0 and falling.
3. Exit when the histogram makes two consecutive weaker bars (Carter's guideline) or on an ATR trail.
4. **Worked example:** using 26.35/26.36, BB = 3,860/3,740 is inside KC(1.5) = 3,867.5/3,732.5, so the squeeze is ON. Two days later a US CPI surprise widens the BB to 3,905/3,725, which exceeds the KC's upper band. The squeeze fires; momentum is positive, so the signal is long.

**Why it's good:** Captures a real phenomenon (volatility clusters and mean-reverts, so quiet periods are eventually followed by bigger moves), and it is mechanical.

**Why it's bad / risks:** Volatility expansion is predictable; *direction* is not. On gold, many squeezes end with a scheduled event whose direction is a coin flip, and the first move often reverses. Many fires fail.

**Expert notes:** **Evidence: (B)** for volatility mean reversion (low volatility tends to be followed by higher volatility). **(C)** for the directional squeeze signal. Compare against an "enter both ways" straddle-like rule to see whether the momentum filter adds anything. **Code it without look-ahead:** all parts are causal (`ta.linreg(..., 0)` doesn't repaint). Fill at the next bar.

**Related:** → 26.35 Bollinger Bands · → 26.36 Keltner Channels · → 7.16 Keltner Channels & the squeeze · → 06 Economic calendar & event trading

---

## 26.59 — Schaff Trend Cycle (STC)

**Level:** 🟠 Advanced

**What it is:** Doug Schaff's indicator (1990s): a MACD fed through a double stochastic process to make a fast, bounded 0–100 trend oscillator.
**Formula (one common form):**
1. `MACD = EMA(C, 23) − EMA(C, 50)`.
2. Stochastic of MACD over 10 bars: `%K1 = 100 × (MACD − LL(MACD,10)) / (HH(MACD,10) − LL(MACD,10))`; smoothed: `D1_t = D1_{t−1} + 0.5 × (%K1 − D1_{t−1})`.
3. Stochastic of D1 over 10 bars: `%K2`; smoothed again with factor 0.5 → **STC**.
**Defaults:** (23, 50, 10, factor 0.5), with levels 25/75. Sources differ on the exact smoothing step (some use a 3-period EMA), so platforms may show different values.

**What it's used for:** Faster trend-turn signals than MACD, mainly on FX and futures.

**How to use it:**
1. Long when STC rises above 25, short when it falls below 75 (or crosses of 50).
2. Combine with a slow trend filter (e.g. 200 EMA) and trade only in that direction.
3. Expect long flat stretches at 0 or 100. That is normal: the double stochastic saturates.

**Why it's good:** Responsive, bounded, and clear.

**Why it's bad / risks:** Double normalisation amplifies small MACD wiggles into full 0–100 swings. Behaviour depends on the exact implementation.

**Expert notes:** **Evidence: (C).** **Code it without look-ahead:** rolling min/max over past bars and recursive smoothing; causal. Warm up 200+ bars. Guard divide-by-zero when the 10-bar range is zero (carry the previous value).

**Related:** → 26.12 MACD · → 26.25 Stochastic oscillator · → 26.66 Redundant combinations

---

## 26.60 — Fisher transform & inverse Fisher

**Level:** 🟠 Advanced

**What it is:** John Ehlers' application of the Fisher transformation (2002). It turns a bounded input into an approximately Gaussian one, making turning points sharper.
**Formula (Ehlers' version):**
1. `v_t = 0.33 × 2 × ((hl2 − LL_n)/(HH_n − LL_n) − 0.5) + 0.67 × v_{t−1}`, clamped to ±0.999.
2. `F_t = 0.5 × ln((1 + v_t)/(1 − v_t)) + 0.5 × F_{t−1}`; signal = F_{t−1}.
**Inverse Fisher:** `y = (e^{2x} − 1)/(e^{2x} + 1)` (= tanh(x)). It squashes an indicator into −1…+1, typically applied to a rescaled RSI: x = 0.1 × (RSI − 50).
**Defaults:** n = 9 or 10. Levels ±1.5 to ±2 are "extreme" by convention.

**What it's used for:** Sharp, early turning-point signals (Fisher), and decisive on/off versions of oscillators (inverse Fisher).

**How to use it:**
1. Fisher crossing its signal line from an extreme (e.g. below −1.5 then crossing up) is a reversal signal.
2. **Worked example:** v = 0.6 → 0.5 × ln(1.6/0.4) = 0.5 × ln 4 = **0.693**. v = 0.95 → 0.5 × ln 39 = **1.832**. The transform stretches values near the edges, which is why turns look dramatic.

**Why it's good:** Clear crossovers, mathematically motivated.

**Why it's bad / risks:** The sharpness is cosmetic: the transform is monotonic, so it does not change the *order* of values, only how they look. The signals equal those of the underlying stochastic-type normalisation, with different thresholds.

**Expert notes:** **Evidence: (C).** The "Gaussian" claim refers to the indicator's distribution, not to any predictive power. **Code it without look-ahead:** the recursion and rolling HH/LL are causal. Clamp v to avoid log of zero.

**Related:** → 26.61 Ehlers indicators · → 26.25 Stochastic oscillator · → 26.22 RSI

---

## 26.61 — Ehlers indicators

**Level:** 🔴 Expert

**What it is:** John Ehlers, an engineer, brought digital signal processing (DSP) into trading from the late 1990s onwards. His books include *Rocket Science for Traders* (2001), *Cybernetic Analysis for Stocks and Futures* (2004) and *Cycle Analytics for Traders* (2013). His main tools:
- **Super Smoother (2-pole):** `a = exp(−1.414π/P)`, `b = 2a·cos(1.414π/P)`, `c2 = b`, `c3 = −a²`, `c1 = 1 − c2 − c3`; `f_t = c1·(x_t + x_{t−1})/2 + c2·f_{t−1} + c3·f_{t−2}`. A low-lag smoother with strong noise rejection. Ehlers' EasyLanguage code writes the angle in degrees (1.414 × 180/P); this is the radian equivalent.
- **High-pass filter & Roofing filter:** remove trend (high-pass, e.g. 48 bars), then remove noise (Super Smoother, e.g. 10 bars), leaving only the cycle band.
- **Decycler:** price minus its high-pass component, a trend line with very little lag.
- **Instantaneous Trendline** and **MAMA/FAMA** (MESA Adaptive Moving Average, 2001): adaptive averages driven by Hilbert-transform phase rate. Defaults are fast limit 0.5 and slow limit 0.05; MAMA crossing FAMA is the signal.
- **Laguerre RSI:** RSI computed on a four-element Laguerre filter with damping γ (default 0.5). A smooth, fast oscillator with levels 0.2/0.8.
- **Cyber Cycle, Sinewave indicator, dominant-cycle measurement** (Hilbert transform, homodyne discriminator, autocorrelation periodogram): estimate the current cycle length and phase.
- **Fisher transform** (→ 26.60) and others such as the Even Better Sinewave and the Correlation Trend Indicator.

**What it's used for:** Lower-lag trend lines, cycle-tuned oscillators, and adaptive indicator lengths (e.g. setting RSI length to half the measured dominant cycle).

**How to use it:**
1. Replace an EMA trend filter with a Super Smoother of a similar period and compare lag and whipsaw out of sample.
2. Use the Roofing filter before any oscillator to remove both trend and noise.
3. Use the dominant cycle only if it is stable. If the measured cycle jumps around (e.g. 12 → 31 → 18 bars), there is no tradable cycle.

**Why it's good:** Engineering-grade filters with better lag/smoothness trade-offs than SMA and EMA. The code is published, so the tools are reproducible.

**Why it's bad / risks:** Markets are not stationary signal-plus-noise systems. Cycles appear and vanish, so cycle-based signals often fail. The complexity invites overfitting, and the Hilbert-based tools are sensitive to small code differences.

**Expert notes:** **Evidence: (C).** The filter maths is correct; trading performance evidence comes mainly from the author's own articles. **(B−)** that better filters reduce lag for a given smoothness. That is DSP fact, but it does not create an edge by itself. **Code it without look-ahead:** all are causal IIR filters (each value uses past inputs and outputs). Seed them with zeros or the first price and discard ~4× the longest period. Never use zero-phase (forward-backward, e.g. `scipy.signal.filtfilt`) filtering in a backtest. It is the most seductive look-ahead bug in DSP, because the filtered line has no lag precisely because it uses future data.

**Related:** → 26.60 Fisher transform · → 26.7 DEMA, TEMA & lag-reduced averages · → 26.1 No-look-ahead rules · → 31 Advanced quant & algorithmic trading

---

## 26.62 — DeMark Sequential, Combo & TDST

**Level:** 🟠 Advanced

**What it is:** Tom DeMark's exhaustion-counting indicators, widely shown on Bloomberg terminals. They aim to identify where a trend is *exhausted*.
- **TD Setup (buy):** nine consecutive closes each *lower than the close 4 bars earlier*, starting after a "price flip" (the previous bar closed above the close 4 bars before it). A sell setup is the mirror image. **Perfection** (buy): the low of bar 8 or 9 ≤ the lows of bars 6 and 7.
- **TDST (TD Setup Trend):** for a buy setup, the highest high of the setup acts as resistance; for a sell setup, the lowest low acts as support. A close beyond TDST suggests the trend is genuine rather than exhausted.
- **TD Countdown (Sequential):** after a completed setup, count (not necessarily consecutive) bars whose close ≤ the low 2 bars earlier (buy). Thirteen such bars complete the countdown. A commonly quoted qualifier: the low of countdown bar 13 ≤ the close of countdown bar 8. There are cancellation and recycle rules.
- **TD Combo:** a related countdown that begins at bar 1 of the setup and uses stricter conditions. DeMark's full Combo rules are licensed (DeMark Analytics). Free scripts are unofficial reconstructions.
**Defaults:** 9 (setup), 13 (countdown), 4-bar and 2-bar comparisons.

**What it's used for:** Anticipating trend exhaustion ("9s" and "13s"), contrarian entries and profit-taking.

**How to use it:**
1. Treat a perfected 9 as "trend extended, tighten stops or take partial profits" rather than an automatic reversal entry.
2. A 13 in line with higher-timeframe context (e.g. at a weekly level) is the stronger exhaustion signal in DeMark's framework.
3. Use TDST: if price closes beyond TDST in the direction of the trend, ignore countdown signals in the opposite direction.
4. Example: gold makes nine closes in a row, each below the close 4 bars earlier, and the 9th bar's low undercuts bars 6 and 7. That is a perfected buy setup 9, a warning that the selling is stretched, not a buy signal by itself.

**Why it's good:** Precise, objective counts. It is one of the few contrarian tools with a strict definition, and it is widely watched by professionals.

**Why it's bad / risks:** In strong trends, setups complete repeatedly while price keeps going, so fading 9s in a gold rally is a fast way to lose. The full ruleset is complex and partly proprietary, so free versions differ.

**Expert notes:** **Evidence: (C).** Popular with professionals, but I am not aware of strong independent out-of-sample evidence of profitability after costs. Claims are mostly anecdotal or from vendors. **Code it without look-ahead:** setup counts use closes up to t, which is causal. A "9" is only known at bar 9's close. Platforms label earlier bars 1–8 as they happen, but an incomplete setup may later be invalidated. Backtest only *completed* counts, entering after the completing bar.

**Related:** → 26.33 Divergence · → 28 Named strategies & famous trading methods · → 26.66 Redundant combinations

---

## 26.63 — Market regime filters

**Level:** 🟠 Advanced

**What it is:** Rules that classify the market into states (trend vs range, high vs low volatility, risk-on vs risk-off) so that strategies run only in the conditions they suit. A regime filter is a *meta-indicator*.
**Common definitions:**
- **Trend regime:** close > SMA(200) (long-term), or 12-month return > 0 (→ 26.28).
- **Trend strength:** ADX(14) > 20–25, ER(20) > 0.3, CHOP(14) < 38.2, or |slope t-stat| > 2 (→ 26.14, 26.8, 26.40, 26.20).
- **Volatility regime:** percentile of HV(20) within the last 252 days (e.g. top 20% = high-vol), or GVZ level (→ 26.38, 26.41).
- **Macro regime for gold:** real-yield trend, dollar trend, central-bank buying regime (→ 5.32).
- **Statistical:** Markov-switching or hidden Markov models (Hamilton, 1989) that estimate the probability of being in each of 2–3 states.

**What it's used for:** Switching between, or scaling, trend and mean-reversion strategies, and cutting size in hostile conditions.

**How to use it:**
1. Pick **one** measure per dimension (direction, strength, volatility). Don't stack correlated ones (→ 26.66).
2. Fix thresholds *before* testing, e.g. "trend = CHOP < 50".
3. Report strategy results *per regime*. If a strategy only works in one regime, check how often and how *early* you can detect that regime live.
4. **Worked example:** a gold mean-reversion rule (RSI(2) < 10, buy) is run only when CHOP(14) > 50 and HV(20) is below its 80th percentile. Out of sample, compare with the unfiltered rule: if the filter cuts trades by 60% but leaves total return unchanged, the filter adds value through lower costs and exposure.

**Why it's good:** Most strategies are regime-dependent. Admitting it and filtering is more honest than pretending one rule works everywhere.

**Why it's bad / risks:** Regimes are identified with lag; by the time "trend" is confirmed, much of it is gone. Every filter adds parameters and overfitting risk. HMM states can change meaning when re-estimated.

**Expert notes:** **Evidence: (B)** for simple long-term trend filters reducing drawdowns in some asset classes (e.g. 10-month SMA timing studies on equity indices, such as Faber's widely cited paper; results are period-dependent and mostly reduce drawdowns rather than increase returns). **(C)** for complex multi-indicator regime engines. **Code it without look-ahead:** the regime at t uses data up to t only, and HMMs must be *filtered* (forward probabilities), not *smoothed* (forward-backward), because smoothed state probabilities use the future. This is a frequent bug in HMM-based backtests.

**Related:** → 11.26 Regime analysis · → 5.32 How drivers change across regimes · → 26.14 ADX · → 26.57 Hurst exponent

---

## 26.64 — Breadth indicators & gold-miner breadth

**Level:** 🟡 Intermediate

**What it is:** *Breadth* measures how many members of a group are participating in a move. It comes from stock-market analysis (NYSE advancers vs decliners). Gold itself is one asset, so for gold traders breadth means (a) breadth of **gold-mining stocks**, (b) breadth across **gold priced in many currencies**, or (c) breadth across the **precious-metals complex**.
**Classic formulas:**
- **Advance/Decline line** = cumulative (advancers − decliners).
- **McClellan Oscillator** = EMA19(net advances) − EMA39(net advances), often ratio-adjusted: (A − D)/(A + D). The **Summation Index** is its cumulative sum.
- **TRIN / Arms Index** (Richard Arms) = (advancers/decliners) ÷ (advancing volume/declining volume).
- **% above MA:** the share of members above their 50- or 200-day MA.
- **New highs − new lows.**
- **Bullish Percent Index:** % of members on point-and-figure buy signals. StockCharts publishes one for gold miners ($BPGDM) ⏳.

**What it's used for:** Confirming or questioning a trend's health, and spotting extremes (e.g. 90%+ of miners above the 50-day MA).

**How to use it:**
1. **Miner breadth:** compute % of GDX/GDXJ (or a UK-accessible miner fund's) holdings above their 50-day MA. Rising gold with falling miner breadth is a divergence worth noting.
2. **Currency breadth:** count in how many of USD, GBP, EUR, JPY, CHF, CNY, INR, AUD gold is above its 200-day MA. 8/8 is a broad global gold bull; a USD-only rally means mostly a dollar story (→ 14.21).
3. **Complex breadth:** gold, silver, platinum, palladium and miners: how many are in uptrends?
4. Example: gold makes a new USD high, but only 3 of 8 currency-gold series are above their 200-day MAs and miner breadth is falling. The move is narrow, so be cautious about adding risk.

**Why it's good:** Gives context a single price chart cannot. The currency-breadth version is especially useful for a GBP-based trader.

**Why it's bad / risks:** Miners have company-specific and equity-market risk. Breadth divergences can persist for months. Constituent data needs survivorship-free history.

**Expert notes:** **Evidence: (C)** for breadth signals in gold specifically. For US equity breadth there is a long practitioner literature but mixed rigorous evidence. **Code it without look-ahead:** use the index membership *as it was at each date* (historical constituents). Using today's GDX members for 2015 is survivorship bias (→ 11.9).

**Related:** → 14.16 GDX, GDXJ & UK-accessible miner funds · → 14.21 Gold in other currencies · → 14.27 Inter-market analysis · → 11.9 Survivorship & selection bias

---

## 26.65 — Sentiment & positioning indicators (as indicators)

**Level:** 🟡 Intermediate

**What it is:** Indicators built from what traders *hold or say* rather than from price. Most are used in a contrarian way at extremes. Section 09 covers the data sources; this topic covers turning them into indicator series.
- **COT index:** `100 × (net_t − min(net, N)) / (max(net, N) − min(net, N))` for managed money (or non-commercials) net position. N is commonly 26–156 weeks (→ 9.8).
- **Retail sentiment:** % of a broker's clients long (e.g. IG client sentiment ⏳). It is typically read as contrarian.
- **Put/call ratios:** volume or open-interest ratios on GLD or COMEX gold options; extremes are read contrarian. **Risk reversals / skew:** call vs put implied volatility (→ 9.21).
- **Implied volatility:** GVZ (→ 26.41).
- **Surveys:** the Hulbert Gold Newsletter Sentiment Index (HGNSI) ⏳, the Daily Sentiment Index (DSI; paid) ⏳, and analyst surveys.
- **Flows:** ETF holdings changes (→ 9.11) and Google Trends search interest.

**What it's used for:** Identifying crowded positioning that could fuel reversals or squeezes, and confirming trends that are not yet crowded.

**How to use it:**
1. Convert each series into a percentile or z-score over a fixed lookback (→ 26.56).
2. Treat extremes as *conditions*, not triggers. Example: COT index > 90 *and* a price trigger (close below the 20-day low) → reduce longs or try shorts.
3. **Worked example:** managed-money net long = 180k contracts; the 156-week min = 20k and max = 200k. COT index = 100 × 160/180 = **88.9**, near the top of its 3-year range.
4. Mind the release lags. COT positions are as of Tuesday, published the following Friday (subject to the schedule changes noted in 9.7 ⏳).

**Why it's good:** Information that is genuinely different from price, which makes it a non-redundant addition to a price-based system.

**Why it's bad / risks:** "Extreme" can get more extreme for months in strong trends. Data lags. Retail sentiment from one broker is a small sample. Surveys are subjective.

**Expert notes:** **Evidence: (B−/C).** Academic work on COT positioning in commodity futures gives mixed results (some studies find managed-money positions follow price rather than lead it; see 9.9). Retail FX/CFD traders are widely reported to be contrarian and to lose on aggregate, which supports a contrarian read of retail sentiment (see 9.27, 22.22), but turning that into a tradable edge after costs is unproven. **Code it without look-ahead:** timestamp every series by its **publication time**, not its "as of" date. COT for Tuesday is unusable until Friday afternoon US time; ETF holdings are often published the next morning.

**Related:** → 9.8 COT extremes: building a COT index · → 9.27 Retail sentiment · → 9.20 Options open interest & put/call ratios · → 32 Market theory, behaviour & trading wisdom

---

## 26.66 — Redundant combinations: which indicators say the same thing

**Level:** 🟡 Intermediate

**What it is:** Most indicators are rearrangements of the same few quantities: recent returns, recent range, and the position of the close within that range. Putting several of them on a chart and calling agreement "confluence" is like asking the same witness three times. Some redundancies are **exact identities**:
- **Williams %R = fast Stochastic %K − 100** (→ 26.26).
- **Fast %K = the close's position inside the Donchian channel** (→ 26.25, 26.37).
- **Bollinger %B = 0.5 + z/(2k)**, so %B and the price z-score are the same signal (→ 26.35, 26.56).
- **CMO = 2 × RSI − 100** when RSI uses simple sums (→ 26.32).
- **MACD > 0 ⇔ EMA12 > EMA26**, and **PPO has the same sign as MACD** (→ 26.12, 26.13).
- **Awesome Oscillator = an SMA(5)/SMA(34) crossover of median price** (→ 26.31).
- **Ichimoku Tenkan/Kijun/Span B = Donchian midlines** of 9/26/52 bars (→ 26.19).

**Near-redundant families** (typically highly correlated; measure it on your own data):

| Family | Members | What they all measure |
|---|---|---|
| Trend / momentum | SMA, EMA, WMA, HMA, DEMA/TEMA, KAMA, ALMA, MA crossovers, ribbons, MACD, PPO, TRIX, KST, ROC, AO, Aroon, Donchian breakout, Supertrend, Ichimoku, linear-regression slope | weighted sums of past returns |
| Bounded oscillators | RSI, Stochastics, StochRSI, %R, CCI, MFI, Ultimate, CMO, Fisher, STC, Connors RSI | where price sits relative to its recent past |
| Volatility | ATR, NATR, standard deviation, HV, BandWidth, Keltner width, Chaikin volatility, Mass Index | size of recent moves |
| Trend strength | ADX, Choppiness, efficiency ratio, R², Vortex spread, Hurst/variance ratio | net move vs path length |
| Volume-direction | OBV, PVT, A/D, CMF, Chaikin Oscillator, Force Index, Klinger, EMV | price direction weighted by volume |

**What it's used for:** Building a toolkit where each indicator brings *different* information, and avoiding false confidence from fake confluence.

**How to use it:**
1. **Measure it:** compute your candidate indicators (or their trading positions) on the same gold data. Calculate pairwise correlations of the *signals*, not just the values. Above ~0.7, assume they are redundant.
2. **Pick one per family:** e.g. one trend measure (SMA(200) or 12-month ROC), one volatility measure (ATR), one regime measure (CHOP or ADX), and one timing tool if needed.
3. **Add genuinely different information:** positioning (COT), implied volatility, the event calendar, macro drivers (real yields, the dollar) or session/time-of-day. These are less correlated with price indicators.
4. Example: "RSI oversold + Stochastic oversold + Williams %R oversold + price at the lower Bollinger Band" is essentially **one** condition (price fell recently relative to its range), not four.

**Why it's good:** Fewer, better-chosen indicators mean fewer parameters, less overfitting and clearer decisions.

**Why it's bad / risks:** Some redundancy can be useful for robustness. Averaging several trend lengths (e.g. 1-, 3- and 12-month momentum) diversifies *parameter* risk, which is different from believing they are independent confirmations.

**Expert notes:** **Evidence: (A)** for the mathematical identities above, which are algebra. **(B)** for the broader point: academic work shows that most technical trading rules within a family produce highly overlapping positions, which is one reason multiple-testing corrections matter so much (→ 11.11). Principal-component analysis (PCA) of a large indicator set on any market typically shows a handful of components (trend, mean-reversion/position-in-range, volatility) explaining most of the variance. Run it on your own gold data to see this. **Code it:** `signals.corr()` on lagged position series; `sklearn.decomposition.PCA` on standardised indicator values (fitted on training data only).

**Related:** → 11.10 Data snooping & overfitting · → 11.11 Multiple testing · → 26.63 Market regime filters · → 26.68 The indicator testing checklist

---

## 26.67 — Why most indicator signals fail after costs

**Level:** 🟠 Advanced

**What it is:** An explanation of why indicator strategies that look profitable on a chart usually lose money in live trading, especially on short timeframes and leveraged CFDs.

**What it's used for:** Setting realistic expectations before you spend months on an indicator system (→ 22).

**How to use it — the seven killers:**
1. **Costs scale with trade count; edge doesn't.** Annual cost drag ≈ round trips per year × cost per round trip. Illustrative gold CFD example: a $0.40 spread plus $0.20 average slippage is $0.60 per ounce per round trip, about 0.016% of a $3,800 price. Two hundred round trips a year costs about **3.2% of notional**. At 5× leverage on equity, that is about **16% of equity** a year before the strategy earns anything. ⏳ Spreads vary by broker and time of day (→ 4, 8.15).
2. **Short timeframes have a worse cost-to-move ratio.** The spread is fixed, but typical moves shrink with timeframe. Illustratively: a $0.40 spread is under 1% of a $60 daily range, but roughly 10% of a $4 five-minute range. Scalping indicator signals must overcome a much larger hurdle (→ 10.28).
3. **Signal edges are tiny.** Even where academic studies find predictability in technical signals, the gross edge per trade is small, comparable to or smaller than realistic retail costs.
4. **Data snooping.** If you try 20 indicator/parameter combinations at a 5% significance level, the chance that at least one looks "significant" by luck is 1 − 0.95²⁰ ≈ **64%**. Most retail testing tries hundreds. Sullivan, Timmermann & White (1999) and Bajgrowicz & Scaillet (2012) showed that apparent technical-rule profits on US stock indices largely disappear once data snooping, and in the latter case transaction costs, are accounted for. Marshall, Cahan & Cahan (2008) reported a similar result for a large set of rules across major commodity futures.
5. **Decay and crowding.** Published or popular rules get arbitraged. Trend-following returns, for example, were notably weaker in the 2010s than in earlier decades.
6. **Execution reality.** Stops slip on news (NFP, CPI, FOMC), weekend gaps skip stops (→ 12.16), and CFD overnight financing charges every night held (→ 12.18). Backtests that fill at the exact signal price ignore all of this.
7. **Look-ahead and repainting.** Many "amazing" indicator backtests (Heikin Ashi fills, fractals, zigzag, centred DPO, full-sample z-scores, smoothed HMM states, `filtfilt`) are simply using the future (→ 26.1).

**Why it's good:** Knowing this lets you design for survival: fewer trades, longer horizons, lower costs and honest tests.

**Why it's bad / risks:** It is discouraging. But the people who skip this step are the ones who fund their broker's spread revenue. Regulators' required CFD risk warnings show most retail accounts lose money (→ 22.22).

**Expert notes:** **Evidence: (A)** that costs and data snooping erase most apparent technical-rule profits in liquid markets (the studies above, and the Park & Irwin 2007 review noting that many earlier positive results suffered from snooping and cost problems). **(B)** that slow, diversified trend following has historically survived costs, though with long flat periods. The practical design rules: trade less often, on higher timeframes; prefer rules that are robust across a wide neighbourhood of parameters; include costs at 1.5–2× your expected level; and demand out-of-sample confirmation.

**Related:** → 11.16 Realistic costs: spread & commission · → 11.17 Slippage · → 22.25 Costs: the silent edge-killer · → 22.27 Luck vs skill: multiple testing & overfitting

---

## 26.68 — The indicator testing checklist

**Level:** 🟠 Advanced

**What it is:** A step-by-step checklist for testing any indicator idea on gold honestly, from definition to live trading. It combines the rules from this section with Section 11.

**What it's used for:** Deciding, with evidence, whether an indicator rule deserves real money, and catching the bugs that make worthless rules look good.

**How to use it:**
1. **Write the hypothesis in one sentence**, including *why* it should work (who is on the other side?). Example: "Daily Donchian 55 breakouts in gold capture trend persistence driven by slow-moving macro flows." (→ 11.2)
2. **Write fully mechanical rules:** indicator formula and parameters, signal, entry price (next open?), stop, exit, sizing, and trading hours. If you can't code it, you can't test it.
3. **Pick and clean the data:** spot vs futures vs CFD feed, the daily-close time, Sunday bars, rolls, tick vs real volume (→ 26.2, 26.42).
4. **Verify the indicator:** reproduce TradingView/MT5 values to within rounding for a sample of bars, and check the smoothing type and seed (→ 26.2).
5. **Run the look-ahead audit:** signals shifted one bar; breakout levels exclude the current bar; higher-timeframe data uses completed bars; pivots and fractals confirmed; no full-sample statistics; no centred or zero-phase filters; no HA fills; HMMs filtered, not smoothed (→ 26.1).
6. **Model costs realistically:** spread by hour, slippage (more on news), commission, overnight financing, and the GBP conversion if relevant. Then double them as a stress test (→ 11.16–11.18).
7. **Split the data before looking:** training / validation / final out-of-sample, or walk-forward (→ 11.13–11.15). Touch the final set once.
8. **Count every variant you try**, and adjust for multiple testing (deflated Sharpe ratio, White's reality check, or at least a t-stat > 3 hurdle) (→ 11.11, 11.12).
9. **Check parameter robustness:** results should be similar for neighbouring settings (e.g. RSI 12–16, thresholds 25–35). A single sharp peak in the heatmap means overfitting (→ 11.27).
10. **Compare with simple benchmarks:** buy-and-hold gold, a plain 200-day SMA filter, and *random entries with the same exits and holding time*. If random entries do as well, the indicator adds nothing (→ 11.28).
11. **Check redundancy:** is the new rule just a re-skin of one you already have? Correlate the positions (→ 26.66).
12. **Analyse by regime:** trend vs range, high vs low volatility, before and after 2022 (when gold's usual relationship with real yields broke down, → 5.5), and London vs NY vs Asia hours (→ 26.63).
13. **Check sample size and distribution:** at least 100+ trades for a basic read (more for short-term systems), plus win rate, payoff, expectancy, maximum drawdown, longest losing streak, and the share of profit from the top 5 trades (→ 11.23, 11.24).
14. **Run Monte Carlo / bootstrap:** resample trades or returns to see the realistic range of drawdowns (→ 11.25).
15. **Paper trade or forward test** for a fixed period without changing rules, and compare live signals with backtest signals bar by bar. Any difference means a bug or repainting (→ 11.33).
16. **Go live small:** minimum size, for a pre-set number of trades, with a pre-set "kill" rule (e.g. drawdown > 1.5× the backtest maximum) (→ 11.34, 19.24).
17. **Re-review on a schedule:** monthly performance vs expectation, with the decay check written down in advance (→ 22.28).

**Why it's good:** Most bad ideas die cheaply at steps 5–10, before they cost real money.

**Why it's bad / risks:** It takes time, and it will reject most of your favourite indicators. Passing every step is still no guarantee, because markets change.

**Expert notes:** **Evidence: (A)** that look-ahead bias, overfitting and ignoring costs inflate backtests; this is established in the backtesting literature (e.g. Bailey, Borwein, López de Prado & Zhu on backtest overfitting; Harvey, Liu & Zhu 2016 on multiple testing in factor research). Professionals spend most of their research time on steps 3–9, not on inventing indicators. A simple rule that passes this checklist is worth more than a clever one that doesn't.

**Related:** → 11.36 Red flags & the final checklist · → 11.35 Worked example: a full honest test · → 19.30 The testing pipeline · → 22.33 Final checklist before risking real money

---
