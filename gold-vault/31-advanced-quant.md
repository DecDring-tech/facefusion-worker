# 31 — Advanced quant & algorithmic trading

> The maths, statistics and engineering that professional systematic traders use, from the basics of returns to machine learning, portfolio construction, execution and honest strategy evaluation. Section 11 covers backtesting basics (data, biases, costs, walk-forward, Sharpe/Sortino, Monte Carlo). This section goes further: how gold returns actually behave (fat tails, volatility clustering, unit roots), mean-reversion and cointegration tests, stat-arb, Kalman filters, regime models, GARCH, momentum and factor maths, López de Prado's machine-learning toolkit, Kelly, risk parity and HRP, cost and impact models, execution algorithms, market making, HFT and the statistics that separate skill from luck. Every concept is explained generally first, then applied to gold (XAU/USD and COMEX GC). Each topic ends with an **evidence rating**: **(A)** strong independent evidence · **(B)** some evidence or mixed · **(C)** widely used, little evidence · **(D)** myth or unfalsifiable.
> **Data note:** worked examples labelled *gold data* were computed for this vault in Python (numpy, pandas, statsmodels, arch) from Yahoo Finance **GC=F** daily closes (continuous front-month COMEX gold futures, *not* adjusted for rolls) from 30 Aug 2000 to 11 Dec 2026 (6,596 daily returns), plus Yahoo adjusted closes for SPY, TLT, GLD and GDX and **SI=F** for silver. They are illustrations, not trading recommendations. Your numbers will differ slightly with another data source or end date ⏳.
> **Not financial advice.** Sophisticated maths makes it *easier*, not harder, to fool yourself: most quant and ML strategies that look brilliant in research lose money live, and a retail trader competes against firms with far better data, infrastructure and costs.

**Contents**
31.1 How this section fits: from backtester to quant researcher · 31.2 Simple vs log returns · 31.3 Compounding, geometric returns & volatility drag · 31.4 Measuring volatility: close-to-close, range-based & realised · 31.5 Return distributions & gold's fat tails · 31.6 Tail-risk maths: Student-t, EVT, VaR & expected shortfall · 31.7 Autocorrelation, Ljung–Box & variance-ratio tests · 31.8 Volatility clustering · 31.9 Stationarity & unit roots (ADF, KPSS, PP) · 31.10 Fractional differentiation · 31.11 The Hurst exponent · 31.12 Ornstein–Uhlenbeck processes & half-life · 31.13 Correlation vs cointegration · 31.14 Cointegration tests: Engle–Granger & Johansen · 31.15 Stat-arb worked example: gold vs silver · 31.16 Gold vs miners & other gold spreads · 31.17 Kalman filters & dynamic hedge ratios · 31.18 Regime-switching & hidden Markov models · 31.19 Structural breaks & change-point detection · 31.20 ARCH & GARCH models · 31.21 Volatility forecasting in practice · 31.22 Volatility-targeting maths · 31.23 Time-series momentum maths · 31.24 Cross-sectional commodity factors: momentum, carry, value & more · 31.25 Regression & factor models done properly · 31.26 Forecast scaling, signal combination & ensembles · 31.27 The fundamental law of active management · 31.28 Machine learning for trading: the honest overview · 31.29 Financial data structures: time, tick, volume & dollar bars · 31.30 Feature engineering & leakage · 31.31 Labelling: fixed horizon vs triple barrier · 31.32 Meta-labelling & bet sizing from probabilities · 31.33 Overlapping labels: uniqueness & sample weights · 31.34 Purged & embargoed cross-validation (and CPCV) · 31.35 Model families: what actually gets used · 31.36 Feature importance: MDI, MDA, SFI & SHAP · 31.37 Overfitting traps: why most ML trading fails · 31.38 NLP, news sentiment & LLMs · 31.39 Alternative data for gold · 31.40 Mean-variance optimisation & its problems · 31.41 Risk parity & equal risk contribution · 31.42 Hierarchical risk parity (HRP) · 31.43 Sizing maths: Kelly, fractional Kelly & optimal f · 31.44 Transaction-cost & market-impact models · 31.45 Cost-aware trading: turnover, buffers & no-trade zones · 31.46 Execution algorithms: TWAP, VWAP, POV & implementation shortfall · 31.47 Market making basics · 31.48 HFT, latency & co-location: the honest retail view · 31.49 Research workflow & code architecture · 31.50 The statistics of a Sharpe ratio · 31.51 Time-series bootstrap, synthetic data & a multiple-testing workflow · 31.52 Live vs backtest decay · 31.53 The López de Prado toolkit: a map · 31.54 Recommended books & papers

---

## 31.1 — How this section fits: from backtester to quant researcher

**Level:** 🟡 Intermediate

**What it is:** *Quantitative trading* ("quant") means making trading decisions from explicit, testable rules built with maths and data. *Algorithmic trading* means a computer carries out those decisions (sometimes only the execution, sometimes everything). A *quant researcher* finds and tests ideas; a *quant developer* builds the systems; an *execution trader* or algorithm gets the fills.

**What it's used for:** Section 11 teaches you to test one idea honestly. This section teaches you the toolkit for the next step: understanding the statistical nature of the market you trade, building many weak signals into one robust system, sizing and combining positions as a portfolio, and judging whether results are skill or luck.

**How to use it:**
1. Learn the "physics" of gold returns first (31.2–31.12): how they compound, how fat the tails are, whether there is any memory.
2. Then the modelling tools: cointegration and stat-arb (31.13–31.17), regimes (31.18–31.19), volatility (31.20–31.22), signals and factors (31.23–31.27).
3. Only then machine learning (31.28–31.39), because ML amplifies every mistake you make in the earlier steps.
4. Portfolio, sizing and execution (31.40–31.48) turn forecasts into positions.
5. Finally, workflow and evaluation (31.49–31.53) keep you honest.
6. Mechanical rule for using this section: never adopt a method here without (a) a falsifiable hypothesis (→ 11.2), (b) an untouched out-of-sample period (→ 11.13), and (c) a cost model (→ 31.44).

**Why it's good:** Quant methods force precision. They turn "gold looks overstretched" into "the 1-year z-score of the gold/silver log ratio is +2.25, and here is the historical distribution of what happened next".

**Why it's bad / risks:** Maths creates false confidence. A t-statistic of 3 found after 500 tries means little (→ 11.11). Many methods (GARCH, HMMs, ML) have dozens of settings, and each setting is another chance to overfit.

**Expert notes:** Professional quant shops win mainly through **data quality, breadth (hundreds of markets), cost control and risk management**, not secret formulas. A UK retail trader focused on gold has low breadth (one market), so the realistic quant edges are: disciplined trend/volatility rules, careful sizing, cost minimisation and not blowing up. Treat everything here as a way to *understand and avoid mistakes* first, and as a way to find edge second.

**Evidence rating:** (A) that systematic, cost-aware, risk-controlled methods beat undisciplined discretionary trading on average for retail; (C) for any specific "secret" quant formula.

**Related:** → 11.1 What a backtest can and can't tell you · → 22.13 Sources of edge · → 19.18 Architecture of a safe bot · → 31.49 Research workflow

---

## 31.2 — Simple vs log returns

**Level:** 🔵 Beginner

**What it is:** Two ways to measure a price change.
- **Simple (arithmetic) return:** R = P₁ ÷ P₀ − 1.
- **Log (continuously compounded) return:** r = ln(P₁ ÷ P₀), where ln is the natural logarithm.
They convert into each other: r = ln(1 + R) and R = eʳ − 1. For small moves they're almost equal; for big moves they differ.

**What it's used for:**
- **Log returns add up over time:** the log return over a week is the sum of the daily log returns. That makes them convenient for statistics, volatility, and time-series models.
- **Simple returns add up across assets:** a portfolio's simple return is the weighted sum of its holdings' simple returns. Log returns don't work that way. Use simple returns for portfolio maths and P&L.

**How to use it (gold data):**
1. Gold moves from $3,600 to $3,744. Simple return = 3,744 ÷ 3,600 − 1 = **4.00%**. Log return = ln(1.04) = **3.92%**.
2. The asymmetry trap: gold goes £3,000 → £3,300 → £3,000. Simple returns are +10.00% then −9.09%; their average is +0.45%, even though you made nothing. Log returns are +9.53% and −9.53%, which sum to exactly zero.
3. On GC=F from Aug 2000 to Dec 2026, the mean daily log return was **0.0396%**. × 252 trading days ≈ **9.99%** a year, which matches ln(1 + CAGR) = ln(1.1046) ≈ 9.95%. The mean *simple* daily return annualises to a higher **11.6%**. The gap is volatility drag (→ 31.3).
4. Rule: compute volatility, autocorrelation, GARCH and regression on **log returns**; compute portfolio weights, P&L and leverage on **simple returns**; convert explicitly when switching.

**Why it's good:** Choosing the right return type avoids silent errors, such as summing simple returns over time (which overstates growth) or averaging log returns across assets (which mis-states portfolio returns).

**Why it's bad / risks:** Log returns make a −100% loss look like −∞, so they hide ruin. Short positions: the P&L on a short is −R on the starting notional, not −r. Many libraries quietly use one or the other, so check before comparing numbers.

**Expert notes:** For futures and CFDs, returns are usually computed on **notional** (contract value), not on margin, otherwise leverage makes the numbers meaningless. For an unadjusted continuous futures series (like GC=F), each roll creates a fake jump; use back-adjusted or ratio-adjusted series for return statistics (→ 11.5, 18.13). For GBP-based traders, the GBP return on XAU/USD = (1 + R_gold) × (1 + R_USD/GBP) − 1, not the sum (→ 14.22).

**Evidence rating:** (A): this is arithmetic, not opinion.

**Related:** → 11.20 Return metrics · → 31.3 Compounding & volatility drag · → 11.5 Continuous futures · → 14.22 Gold in GBP

---

## 31.3 — Compounding, geometric returns & volatility drag

**Level:** 🟡 Intermediate

**What it is:** The **arithmetic mean** return is the simple average of period returns. The **geometric mean** (CAGR) is the rate you actually compound at. They differ by about half the variance: geometric ≈ arithmetic − ½σ² (σ = volatility). That gap is **volatility drag**. Section 11.20 introduced it; here we use it to find the leverage that maximises growth.

**What it's used for:** Understanding why leverage, high volatility and oversized positions destroy long-run growth even when your direction is right, and deriving the growth-optimal (Kelly) leverage.

**How to use it (gold data, hindsight numbers):**
1. Long-run growth of a position with leverage L (continuous approximation): g(L) ≈ r + L(μ − r) − ½L²σ², where μ = arithmetic return of gold, r = cash rate, σ = gold volatility.
2. Gold Aug 2000–Dec 2026: μ ≈ **11.6%**, σ ≈ **18.0%**, so drag at L = 1 is ½ × 0.18² = **1.62%**, predicting ≈ 10.0% compound, close to the realised CAGR of **10.5%** (the formula is an approximation).
3. Assume cash r = 2% (illustrative). Growth-optimal leverage L* = (μ − r) ÷ σ² = 0.096 ÷ 0.0324 ≈ **2.96**.
4. Growth at L = 1: 0.02 + 0.096 − 0.0162 = **10.0%**. At L* ≈ 2.96: 0.02 + 0.096² ÷ (2 × 0.0324) ≈ **16.2%**. At L ≈ 5.9 (twice L*): ≈ **1.9%**, roughly the cash rate, despite almost 6× the risk. Beyond that, growth turns negative.
5. Lesson: the growth curve is an upside-down parabola. Over-leveraging by 2× wipes out *all* the benefit; under-leveraging by 2× keeps 75% of it.

**Why it's good:** It gives a precise, mechanical reason to keep leverage moderate, and it is the bridge to Kelly sizing (→ 31.43).

**Why it's bad / risks:** The 2.96 figure uses *hindsight*: gold's 2000–2026 return was exceptional and you could not have known μ in 2000. Plug in a more modest forward-looking excess return (say 3%) and L* drops to 0.03 ÷ 0.04 = 0.75 with 20% volatility. The formula also assumes normal returns and continuous rebalancing; fat tails and gaps (→ 31.5) make real-world optimal leverage lower.

**Expert notes:** Volatility drag also explains why **leveraged ETPs** (e.g. 2× or 3× daily gold products) decay in choppy markets: they rebalance daily, so they compound the daily path, not the period return. A 3× daily product in a flat but volatile gold market loses about (9 − 3) ÷ 2 × σ² = 3σ² a year relative to 3× the index return (for 20% vol, about 12%). Professionals size so that portfolio volatility sits well below the Kelly level (typically quarter- to half-Kelly).

**Evidence rating:** (A): the maths is exact for log-normal returns and a good approximation otherwise.

**Related:** → 11.20 Return metrics · → 12.25 Kelly & fractional Kelly · → 31.43 Sizing maths · → 3.16 Leveraged & inverse gold ETPs

---

## 31.4 — Measuring volatility: close-to-close, range-based & realised

**Level:** 🟡 Intermediate

**What it is:** **Volatility** is the standard deviation of returns, usually annualised (× √252 for daily data). There are several ways to estimate it:
- **Close-to-close:** standard deviation of daily log returns. Simple, but uses only one price per day.
- **Parkinson (1980):** uses the daily high and low: σ² = mean[(ln H/L)²] ÷ (4 ln 2). About five times more efficient than close-to-close under ideal assumptions.
- **Garman–Klass (1980):** adds open and close: σ² = mean[½(ln H/L)² − (2 ln 2 − 1)(ln C/O)²].
- **Rogers–Satchell (1991):** handles markets with a drift.
- **Yang–Zhang (2000):** combines overnight gaps, open-to-close and Rogers–Satchell; it handles gaps best.
- **Realised volatility:** the sum of squared *intraday* returns (e.g. 5-minute bars). The most accurate measure if you have clean intraday data.

**What it's used for:** Position sizing (→ 12.11, 31.22), stop distances, option pricing (→ 29), risk limits, and as a feature in models.

**How to use it (gold data):**
1. Single-day Parkinson example, 9 Dec 2026: H = 3,881.2, L = 3,740.0. ln(3,881.2 ÷ 3,740.0) = 0.0371; squared = 0.001373; ÷ (4 × 0.693) = 0.000495; square root = 2.23% daily → × √252 ≈ **35%** annualised (one very noisy day).
2. 60 days to 11 Dec 2026: close-to-close **25.4%**, Parkinson **24.7%**, Garman–Klass **25.0%**. When they agree, your estimate is probably sound.
3. Rule: for daily systems use a 20–60 day close-to-close or Yang–Zhang estimate; for intraday systems use realised volatility from 5-minute bars; always annualise consistently.
4. Sanity check: gold's annual close-to-close volatility ranged from **10.4% (2017)** to **30.5% (2008)** over 2000–2026, and was **29.6%** in 2026.

**Why it's good:** Range-based estimators give a better estimate from the same number of days, so your sizing reacts faster and more accurately.

**Why it's bad / risks:** Range estimators are distorted by **24-hour markets with thin periods** (a single stop-run spike at 22:00 UK inflates the high), by bad ticks, and by broker-specific CFD highs and lows that differ from COMEX. Realised volatility from very short bars (< 1–5 minutes) is biased upwards by **microstructure noise** (bid-ask bounce). None of these predicts a sudden shock.

**Expert notes:** ATR (→ 26 Indicator encyclopedia) is a range-based volatility measure in price units; ATR ÷ price × √252 approximates annualised volatility up to a constant. For futures, compute high/low statistics on the *same contract*, not across a roll. Academic volatility forecasting increasingly uses realised measures (→ 31.21 HAR model).

**Evidence rating:** (A) that range-based and realised estimators are statistically more efficient than close-to-close under their assumptions; (B) for how much that improves trading results.

**Related:** → 12.11 ATR stops & sizing · → 31.21 Volatility forecasting · → 31.22 Volatility targeting · → 8.7 Typical volatility by hour

---

## 31.5 — Return distributions & gold's fat tails

**Level:** 🟡 Intermediate

**What it is:** A **distribution** describes how often returns of each size happen. Many textbook models assume the **normal (bell-curve) distribution**. Real returns have:
- **Skewness:** asymmetry. Negative skew = bigger moves down than up.
- **Kurtosis:** "tailedness". The normal distribution has kurtosis 3 (excess kurtosis 0). Higher means more extreme days *and* more quiet days than normal: **fat tails**.
These are two of the **stylised facts** of asset returns documented across markets (Mandelbrot 1963 on cotton prices; Cont, "Empirical properties of asset returns: stylized facts and statistical issues", *Quantitative Finance*, 2001).

**What it's used for:** Risk management, stop placement, option pricing, and avoiding models that assume a big move "can't happen".

**How to use it (gold data, 6,596 daily log returns):**
1. Daily standard deviation 1.137% (18.0% annualised); skew **−0.43**; excess kurtosis **6.1**.
2. Count the days beyond k standard deviations versus what a normal distribution predicts:
   | Threshold | Observed | Normal predicts |
   |---|---|---|
   | > 3σ | 89 | ≈ 18 |
   | > 4σ | 33 | ≈ 0.4 |
   | > 5σ | 14 | ≈ 0.004 |
3. The worst day was **−11.4%** (log) on **30 Jan 2026**, about a **10σ** move on full-sample volatility, an event a normal model says should essentially never occur (→ 15.23). The best day was +8.6% on 17 Sep 2008.
4. Monthly returns are much closer to normal (skew −0.13, excess kurtosis 0.5). This "aggregational Gaussianity" is also a stylised fact: tails are fattest at short horizons.
5. Rule: never size a gold position on the assumption that a 5σ day is impossible. Stress-test every strategy against at least a −10% daily gap and a −35% peak-to-trough decline (the 2026 drawdown, → 15.23).

**Why it's good:** Knowing the real shape of returns helps you avoid strategies that win small and often but blow up (negative skew: grids, martingale, short options; → 10.29, 10.30).

**Why it's bad / risks:** Skew and kurtosis estimates are dominated by a few days. Add or remove one crash and they change a lot. Part of gold's "fat tail" is **volatility clustering** (→ 31.8): returns are closer to normal once divided by current volatility.

**Expert notes:** Unadjusted continuous futures include roll jumps that slightly distort these statistics (→ 11.5). Use a **Jarque–Bera** test to formally reject normality (it will reject for gold at any sensible level). Strategies with **positive skew** (trend following, long options) tend to have lower win rates but survive tails; strategies with **negative skew** have high win rates and hidden tail risk. The deflated Sharpe ratio penalises negative skew and high kurtosis (→ 11.12).

**Evidence rating:** (A): fat tails and negative skew at the daily horizon are robust across markets and periods.

**Related:** → 31.6 Tail-risk maths · → 31.8 Volatility clustering · → 12.33 Tail-risk events in gold · → 15.23 2026 crash

---

## 31.6 — Tail-risk maths: Student-t, EVT, VaR & expected shortfall

**Level:** 🟠 Advanced

**What it is:**
- **Value at Risk (VaR):** a loss level you expect to exceed only rarely, e.g. "99% 1-day VaR = £890" means about 1 day in 100 should lose more.
- **Expected shortfall (ES)**, also called conditional VaR: the *average* loss on the days beyond VaR. It tells you how bad the bad days are. Bank regulation moved from 99% VaR to **97.5% ES** for market risk under the Basel "FRTB" rules.
- **Student-t distribution:** a fat-tailed alternative to the normal, with a "degrees of freedom" parameter ν; lower ν = fatter tails.
- **Extreme value theory (EVT):** models only the tail, e.g. fitting a **generalised Pareto distribution** to losses above a threshold ("peaks over threshold"), or estimating the **tail index** α with the **Hill estimator**.

**What it's used for:** Setting realistic worst-case losses, leverage caps and margin buffers.

**How to use it (gold data):** £20,000 gold position; current daily volatility 1.7% (≈ 27% annualised).
1. **Normal VaR 99%:** 2.326 × 1.7% = 3.95% → **£791**.
2. **Student-t VaR 99%** with ν = 4.65 (the value a GARCH-t model estimated on gold, → 31.20), rescaled to unit variance: quantile ≈ 2.62 → 4.46% → **£892**.
3. **Historical:** gold's empirical 1% daily quantile was **2.80** standard deviations → ≈ 4.8% → **£953**.
4. **ES 97.5%:** normal 2.34σ; Student-t 2.76σ; historical **2.99σ** → ≈ 5.1% → **£1,016**.
5. **Hill tail index** on gold's largest 1–2.5% of daily losses: **α ≈ 3.4–3.7**. A power-law tail with α below 4 means kurtosis is theoretically unstable: sample kurtosis will keep jumping as new crashes arrive.
6. Rule: size so that your **historical ES 97.5% plus a 10% gap scenario** stays within your daily and total loss limits (→ 12.20).

**Why it's good:** ES and fat-tailed models give materially larger (more honest) loss estimates than a normal VaR: in the example above, historical ES is about 28% bigger than the normal 99% VaR.

**Why it's bad / risks:** VaR says nothing about the size of losses beyond it. All of these use the past; the 30 Jan 2026 crash was larger than any day in the previous 25 years. EVT needs many tail observations, which by definition are rare; estimates have wide error bars.

**Expert notes:** Combine **filtered historical simulation**: divide past returns by their GARCH volatility at the time, then multiply by today's forecast volatility. This captures both fat tails and the current regime. For a portfolio of gold, silver and miners, correlations rise in crashes (→ 12.19), so portfolio VaR from normal-times correlations understates risk.

**Evidence rating:** (A) that normal VaR understates tail risk in gold; (B) for how well any single tail model predicts the next crash.

**Related:** → 31.5 Fat tails · → 31.20 GARCH · → 12.23 Risk of ruin · → 12.33 Tail-risk events in gold

---

## 31.7 — Autocorrelation, Ljung–Box & variance-ratio tests

**Level:** 🟠 Advanced

**What it is:** **Autocorrelation** measures whether today's return is related to earlier returns. The **autocorrelation function (ACF)** gives the correlation at each lag (1 day, 2 days…); the **partial ACF** strips out the effect of shorter lags. Positive autocorrelation = momentum; negative = mean reversion.
- **Ljung–Box test (1978):** tests whether a group of autocorrelations are jointly zero.
- **Variance-ratio test (Lo & MacKinlay, *Review of Financial Studies*, 1988):** if prices follow a random walk, the variance of q-day returns is q times the variance of 1-day returns, so VR(q) = 1. VR > 1 suggests trending; VR < 1 suggests mean reversion. The "robust" version allows for changing volatility.

**What it's used for:** Checking whether a market has the kind of memory your strategy assumes (trend or reversion), before building rules on it.

**How to use it (gold data, daily log returns 2000–2026):**
1. Lag-1 autocorrelation = **−0.017**. The approximate 95% "no correlation" band is ±1.96 ÷ √6,596 = ±0.024, so it is not significant.
2. Ljung–Box over 10 lags: p = 0.013. Formally significant, but the classic test assumes constant volatility, which gold doesn't have (→ 31.8), so treat it as weak.
3. Robust variance ratios on log prices: VR(5) = **0.97** (p = 0.44), VR(20) = **0.87** (p = 0.12), VR(60) = **0.75** (p = 0.07). A *hint* of mean reversion over 1–3 months, but not significant at 5%.
4. Rule: treat a market as having exploitable linear memory only if a heteroskedasticity-robust test is significant at **p < 0.01** on in-sample data *and* the sign holds out of sample.

**Why it's good:** Ten minutes of testing tells you whether "gold always bounces back" or "gold trends" claims hold up at your timeframe.

**Why it's bad / risks:** Linear autocorrelation tests miss non-linear patterns (e.g. reversion only after extreme moves). Very weak autocorrelation can still be profitable across many markets, but rarely after retail costs in one market. Results change across regimes.

**Expert notes:** Gold shows the classic pattern for liquid markets: almost no daily linear autocorrelation, weak and unstable effects at weekly to quarterly horizons, and slow trend effects at 3–12 months (→ 31.23). Note the apparent contradiction: a VR below 1 at 60 days and positive 12-month time-series momentum can coexist, because they measure different horizons and momentum works partly through volatility scaling. Intraday, bid-ask bounce creates spurious negative lag-1 autocorrelation in tick data.

**Evidence rating:** (A) that daily gold returns have near-zero linear autocorrelation; (B) for medium-horizon effects.

**Related:** → 31.8 Volatility clustering · → 31.11 Hurst exponent · → 31.23 Time-series momentum maths · → 10.13 Mean reversion

---

## 31.8 — Volatility clustering

**Level:** 🟡 Intermediate

**What it is:** "Large changes tend to be followed by large changes, of either sign, and small changes by small changes" (Mandelbrot, 1963). Returns themselves have almost no memory, but their *size* does: the autocorrelation of absolute or squared returns is positive and decays slowly. This is the most reliable statistical regularity in markets and is the reason GARCH models exist (→ 31.20).

**What it's used for:** Forecasting risk (not direction): position sizing, stop widths, option pricing, deciding when to sit out.

**How to use it (gold data):**
1. Autocorrelation of daily **absolute** returns: **0.10** at lag 1, **0.12** at lag 20, still **0.08** at lag 60. Compare with ≈ 0 for signed returns (→ 31.7).
2. Ljung–Box on squared returns over 10 lags: statistic ≈ **627** (p ≈ 0), overwhelming evidence of clustering.
3. Yearly volatility swings from about 10% (2017–2018) to 30% (2008, 2026).
4. Mechanical rule: re-estimate volatility at least weekly and resize positions so that £ risk per trade stays constant (→ 12.11). If 20-day volatility exceeds 1.5× its 1-year median, cut gross exposure by a third and widen stops in price terms while keeping £ risk fixed.

**Why it's good:** Unlike direction, volatility is genuinely forecastable. Using it is one of the few free lunches retail traders can access: it improves risk control without needing a return edge.

**Why it's bad / risks:** Volatility forecasts react *after* the first shock, so the first big move still hits full size. Cutting size after a spike can mean missing the rebound.

**Expert notes:** Gold's volatility rises with *up* moves at least as much as with down moves (an "inverted asymmetry" compared with equities; Baur, "Asymmetric Volatility in the Gold Market", *Journal of Alternative Investments*, 2012). Our GJR-GARCH estimate agrees (→ 31.20). Practically: a vertical gold rally is itself a warning that volatility, and margin requirements, are about to rise (→ 15.23 2026).

**Evidence rating:** (A).

**Related:** → 31.20 GARCH · → 31.21 Volatility forecasting · → 12.12 Volatility targeting · → 31.4 Measuring volatility

---

## 31.9 — Stationarity & unit roots (ADF, KPSS, PP)

**Level:** 🟠 Advanced

**What it is:** A series is **stationary** if its statistical properties (mean, variance, autocorrelation) don't change over time. Prices are usually **non-stationary**: they wander with no fixed mean. Such a series is said to have a **unit root** (or be "integrated of order 1", I(1)): its *changes* are stationary, but its *level* isn't.
- **Augmented Dickey–Fuller (ADF) test:** null hypothesis = unit root (non-stationary). A strongly negative statistic rejects it. Critical values with a constant: about −3.43 (1%), −2.86 (5%), −2.57 (10%).
- **Phillips–Perron (PP):** a similar test robust to autocorrelation and changing volatility.
- **KPSS (Kwiatkowski, Phillips, Schmidt & Shin, 1992):** the reverse: null = stationary.
Using both ADF and KPSS gives a cross-check.

**What it's used for:** Mean-reversion strategies need a stationary series (a spread, ratio or indicator), otherwise "it will revert to the mean" has no meaning. Regressions on non-stationary levels produce **spurious regression**: high R² and big t-statistics between unrelated trending series (Granger & Newbold, 1974).

**How to use it (gold data):**
1. ADF on log gold price: statistic **−0.92**, p = 0.78 → cannot reject a unit root.
2. KPSS on log gold price: statistic **10.6**, p < 0.01 → reject stationarity. Both agree: gold's price is non-stationary.
3. ADF on daily log returns: **−32.6**, p ≈ 0 → returns are stationary.
4. Rule: model **returns or spreads**, never raw price levels. Before trading any mean-reversion rule, require ADF p < 0.05 *and* KPSS not rejecting at 5% on the in-sample spread, then re-check out of sample.

**Why it's good:** It stops the most common error in amateur quant work: "gold reverts to its 200-day average" or regressions of gold *price* on M2 money supply or debt levels that look amazing and mean nothing.

**Why it's bad / risks:** Unit-root tests have **low power**: they often fail to detect slow mean reversion in samples of a few years. Structural breaks (→ 31.19) can make a stationary series look non-stationary and vice versa. Passing a test in-sample doesn't guarantee the relationship continues.

**Expert notes:** Use the ADF variant that matches your belief (constant only for spreads; constant + trend for trending series). Choose lags by information criteria (AIC/BIC). Indicators such as RSI or a z-score are stationary by construction, so "they mean-revert" is trivially true and not an edge.

**Evidence rating:** (A) as statistical method; (A) that gold's price level is non-stationary.

**Related:** → 31.10 Fractional differentiation · → 31.13 Correlation vs cointegration · → 31.14 Cointegration tests · → 11.10 Overfitting

---

## 31.10 — Fractional differentiation

**Level:** 🔴 Expert

**What it is:** Taking returns (first differences) makes prices stationary but throws away almost all "memory" of the price level. **Fractional differentiation** (Hosking, 1981; popularised for trading by López de Prado, *Advances in Financial Machine Learning*, 2018, ch. 5) differences by a fraction d between 0 and 1. The transformed series is a weighted sum of past prices with weights w₀ = 1 and wₖ = −wₖ₋₁ × (d − k + 1) ÷ k. d = 0 is the price; d = 1 is the ordinary return.

**What it's used for:** Creating ML features that are stationary (so models can learn from them) yet still remember where the price is relative to its history.

**How to use it (gold data):**
1. Weights for d = 0.4: 1, −0.400, −0.120, −0.064, −0.042… (slowly decaying).
2. Use the **fixed-width window** version: drop weights below a threshold (e.g. 10⁻⁴) so every point uses the same number of past observations and no look-ahead occurs.
3. Find the smallest d at which the ADF test rejects a unit root. On log gold (2000–2026, threshold 10⁻⁴):
   | d | ADF statistic | Correlation with log price |
   |---|---|---|
   | 0.2 | −2.70 (p = 0.07) | 0.99 |
   | **0.3** | **−4.53 (p < 0.01)** | **0.97** |
   | 0.5 | −12.3 | 0.88 |
   | 1.0 (returns) | −58.5 | 0.004 |
4. So d ≈ 0.3 gives a stationary series that still correlates 0.97 with the price level, against ≈ 0 for plain returns.

**Why it's good:** A neat solution to the stationarity-versus-memory dilemma for ML features.

**Why it's bad / risks:** The minimum d depends on the sample, the threshold and the test; choosing d on the full sample leaks information. There is little independent evidence that fractionally differentiated features improve *trading* results, as opposed to statistical properties.

**Expert notes:** Choose d on the training fold only (→ 31.34). The windows are long (hundreds of days for d = 0.3), so you lose a lot of history at the start. Simpler alternatives that also keep memory: price relative to a long moving average divided by volatility, or z-scores over several windows.

**Evidence rating:** (B) as a statistical tool; (C) for trading benefit.

**Related:** → 31.9 Stationarity · → 31.30 Feature engineering · → 31.53 López de Prado toolkit

---

## 31.11 — The Hurst exponent

**Level:** 🟠 Advanced

**What it is:** The **Hurst exponent H** (from Harold Hurst's 1951 study of Nile floods) measures long-term memory. For a price series, the typical size of moves over τ days grows like τ^H.
- H = 0.5: random walk.
- H < 0.5: mean-reverting (moves tend to reverse).
- H > 0.5: trending (moves tend to persist).

**What it's used for:** A quick, popular diagnostic for whether a market or spread trends or reverts, and as a regime filter.

**How to use it (gold data):**
1. Simple estimator: for lags τ = 2…100 days, compute the standard deviation of (log price at t + τ − log price at t). Regress log(std) on log(τ). The slope is H.
2. Gold 2000–2026: **H ≈ 0.45**; last 3 years ≈ **0.49**. Both close to 0.5 → essentially a random walk at these horizons.
3. Mechanical regime filter (if you test it): run mean-reversion rules only when the 1-year rolling H on the *spread* is below 0.4, and trend rules only when H on the price is above 0.55, then check out of sample that this improves results.

**Why it's good:** Intuitive single number; useful for screening spreads before more formal tests (→ 31.12, 31.14).

**Why it's bad / risks:** Hurst estimates are **biased and noisy** in samples of the size traders use. Classic rescaled-range (R/S) analysis tends to overstate H in short samples and confuses short-term autocorrelation with long memory; Lo ("Long-term memory in stock market prices", *Econometrica*, 1991) proposed a modified R/S test and found little evidence of long memory in US stock returns. Different estimators (R/S, DFA, variance-of-differences, wavelets) give different answers on the same data. A rolling H used as a filter is another parameter to overfit.

**Expert notes:** Always compare your H to the distribution of H on simulated random walks of the same length; a value of 0.45 in 6,600 observations may be within noise for some estimators. Retail "Hurst indicators" on trading platforms rarely say which estimator they use. Volatility (absolute returns) typically has H well above 0.5, consistent with volatility clustering (→ 31.8).

**Evidence rating:** (B) as a diagnostic; (C) as a trading filter.

**Related:** → 31.7 Variance-ratio tests · → 31.12 Half-life · → 31.18 Regime models

---

## 31.12 — Ornstein–Uhlenbeck processes & half-life

**Level:** 🟠 Advanced

**What it is:** The **Ornstein–Uhlenbeck (OU) process** is the standard model of a mean-reverting series: dX = θ(μ − X)dt + σdW. X is pulled towards its mean μ at speed θ, plus random noise. The **half-life** (the expected time for a deviation to halve) is ln 2 ÷ θ.

**What it's used for:** Deciding whether a spread reverts fast enough to trade, choosing look-back windows, and setting time stops for mean-reversion trades.

**How to use it (gold data: the gold/silver log ratio):**
1. Regress the daily change of the series on its previous level: ΔXₜ = a + b × Xₜ₋₁ + error.
2. Half-life = −ln 2 ÷ b (b should be negative).
3. Gold/silver log ratio, 2000–2026: b = −0.00263 → half-life = 0.693 ÷ 0.00263 ≈ **263 trading days** (about a year).
4. Since 2015: b = −0.00796 → half-life ≈ **87 trading days** (about 4 months).
5. Mechanical rules: z-score look-back ≈ 1–2 × half-life; time stop at 2–3 × half-life (if the trade hasn't reverted, the relationship may have broken); reject any spread with a half-life longer than the holding period you can tolerate, or shorter than a few days (likely noise or bid-ask bounce).

**Why it's good:** Converts a vague "it reverts" into a speed, which drives every parameter of a stat-arb system.

**Why it's bad / risks:** The regression is biased towards finding reversion in short samples. The half-life itself drifts: in our example it went from about a year to about four months depending on the start date, which tells you the "mean" is unstable. A long half-life means long holding periods, high financing costs on CFDs (→ 11.18) and many years to collect enough trades to know whether it works.

**Expert notes:** The OU model assumes a *fixed* mean. Gold/silver's ratio mean has shifted over decades (→ 14.5), so professionals estimate the mean on a rolling window or with a Kalman filter (→ 31.17). Chan's *Algorithmic Trading* (2013) popularised the half-life approach for retail quants.

**Evidence rating:** (A) as a model; (B) for the stability of half-lives in commodities.

**Related:** → 31.9 Stationarity · → 31.15 Gold vs silver stat-arb · → 14.6 Trading the gold/silver ratio · → 12.29 Time stops

---

## 31.13 — Correlation vs cointegration

**Level:** 🟡 Intermediate

**What it is:**
- **Correlation** measures whether two assets' *returns* move together day to day. It says nothing about whether their *prices* stay together over time.
- **Cointegration** (Engle & Granger, *Econometrica*, 1987; Nobel Prize 2003) means two non-stationary prices are tied by a long-run equilibrium: some combination of them (the **spread**, e.g. log gold − β × log silver) is stationary. A drunk walking a dog: both wander, but the lead keeps them together.

**What it's used for:** Pairs trading and stat-arb only make sense with cointegration (or at least a stationary spread). High correlation alone is not enough: two highly correlated assets can drift apart permanently.

**How to use it (gold data):**
1. Gold and silver daily returns 2000–2026: correlation **0.78**, which is high.
2. Yet the gold/silver ratio ranged from **32 (Apr 2011)** to **126 (Mar 2020)** and was **86.5** on 11 Dec 2026 (futures prices). Prices that are 0.78-correlated day to day drifted apart by a factor of four over a decade.
3. The Engle–Granger test (→ 31.14) does *not* find cointegration at 5% over the full period (p = 0.14).
4. Rule: before trading any pair, require (a) a cointegration or ADF test on the spread with p < 0.05 in-sample, (b) an economic reason for the link, and (c) a stop for when the link breaks.

**Why it's good:** It explains why many "gold vs X" pair trades fail: they were built on correlation, not on a stationary spread.

**Why it's bad / risks:** Cointegration can appear and disappear (structural breaks, → 31.19). Tests on short samples have low power. And spreads that are cointegrated may revert too slowly to be worth trading after costs (→ 31.12).

**Expert notes:** The reverse also holds: two cointegrated series can have *low* daily correlation (e.g. spot and futures with noise). For gold, the strongest genuine cointegrations are between **different forms of the same metal**: London spot, COMEX futures, GLD/IGLN share prices, XAU/GBP × GBP/USD. These are kept together by arbitrage, so the deviations are small and belong to professionals with low costs (→ 31.16, 8.32).

**Evidence rating:** (A) as a concept; (A) that gold/silver are highly correlated but not reliably cointegrated over 2000–2026.

**Related:** → 14.28 Measuring correlation properly · → 31.14 Cointegration tests · → 31.15 Gold vs silver stat-arb · → 14.29 Pairs & spread trades

---

## 31.14 — Cointegration tests: Engle–Granger & Johansen

**Level:** 🟠 Advanced

**What it is:**
- **Engle–Granger (two-step):** (1) regress one log price on the other with ordinary least squares (OLS) to get the hedge ratio β; (2) run an ADF test on the residual spread. The critical values are *stricter* than for a normal ADF test (about −3.34 at 5% for two series with a constant, from MacKinnon's tables) because β was fitted to make the spread look stationary.
- **Johansen test (1988/1991):** tests several series at once (e.g. gold, silver, platinum) and tells you how many independent cointegrating relationships exist. It uses "trace" and "maximum eigenvalue" statistics.

**What it's used for:** Formally deciding whether a spread is tradable, and estimating hedge ratios.

**How to use it (gold data, log gold vs log silver):**
| Sample | Engle–Granger p-value | ADF on log ratio (β = 1) p-value |
|---|---|---|
| 2000–2026 | 0.14 | 0.054 |
| 2010–2026 | 0.74 | 0.20 |
| 2015–2026 | 0.09 | **0.012** |
| 2020–2026 | 0.31 | 0.08 |
| 2023–2026 | 0.48 | 0.35 |
1. Interpretation: no sample passes Engle–Granger at 5%. The *ratio* passed an ADF test only for 2015–2026, and that result disappears when you start in 2020 or 2023.
2. That is classic **start-date sensitivity**: a "cointegrated" result found by trying several windows is a multiple-testing result (→ 11.11).
3. Rules: test both orderings (gold on silver, and silver on gold), since Engle–Granger results depend on which is the dependent variable; fix the test window *before* looking; prefer Johansen for three or more series; re-test on a rolling basis and stop trading when p rises above 0.10.

**Why it's good:** Converts "these move together" into a yes/no with a known error rate.

**Why it's bad / risks:** Low power in short samples; sensitivity to breaks; and the hedge ratio from OLS is itself noisy. Testing hundreds of pairs and trading the ones that pass guarantees false positives.

**Expert notes:** Professional stat-arb (mainly in equities) relies on large universes, where a few spurious pairs are diluted. Gatev, Goetzmann & Rouwenhorst ("Pairs Trading: Performance of a Relative-Value Arbitrage Rule", *Review of Financial Studies*, 2006) found profitable distance-based US equity pairs over 1962–2002, while later studies (e.g. Do & Faff, *Financial Analysts Journal*, 2010) found profits declining. In Python: `statsmodels.tsa.stattools.coint` (Engle–Granger) and `statsmodels.tsa.vector_ar.vecm.coint_johansen`.

**Evidence rating:** (A) as tests; (B) for commodity pairs as tradable strategies.

**Related:** → 31.13 Correlation vs cointegration · → 31.15 Gold vs silver stat-arb · → 14.30 Pairs evidence · → 11.11 Multiple testing

---

## 31.15 — Stat-arb worked example: gold vs silver

**Level:** 🟠 Advanced

**What it is:** **Statistical arbitrage ("stat-arb")** trades temporary deviations of a spread from its expected value, betting on reversion. It isn't true arbitrage: nothing forces the spread back. This topic builds a complete, mechanical gold/silver system to show every decision. (Section 14.6–14.7 covers the ratio's history and evidence.)

**What it's used for:** Taking a view on *relative* value while reducing exposure to the overall direction of precious metals.

**How to use it (mechanical rules, gold data where shown):**
1. **Spread:** s = ln(gold) − β × ln(silver). Simplest version β = 1 (the log ratio). On 2024–2026 data, an OLS hedge ratio is β ≈ **0.65** (R² = 0.92), but the spread with that β was *not* stationary (ADF p = 0.35).
2. **Signal:** z = (s − rolling mean) ÷ rolling standard deviation, window ≈ 1–2 × half-life (→ 31.12). On 11 Dec 2026, the 1-year z-score of the log ratio was **+2.25** (ratio 86.5): gold was "rich" relative to its last year.
3. **Entry:** z > +2: short gold, long silver. z < −2: the reverse.
4. **Exit:** z crosses 0.5 towards zero. **Stop:** z beyond ±4, *or* a time stop at 2–3 × half-life, *or* rolling cointegration p > 0.10.
5. **Leg sizing,** three choices: (a) **dollar-neutral**: $50,000 each side = 13.4 oz gold (at $3,743.7) vs 1,155 oz silver (at $43.29); (b) **beta-neutral**: silver leg = β × gold leg ($32,500 with β = 0.65); (c) **volatility-neutral**: equal £ volatility per leg (silver's volatility was about 1.9× gold's on monthly data, so the silver leg ≈ $26,500). Each gives a different P&L profile; pick one before testing.
6. **Futures implementation:** 1 Micro Gold (MGC, 10 oz ≈ $37,400) vs 1 Micro Silver (SIL, 1,000 oz ≈ $43,300) is roughly dollar-neutral ⏳ (check current CME specs, → 3.17).
7. **Costs:** two spreads, two commissions, two financing charges on CFDs (→ 11.18). On a 4-month half-life, overnight financing on CFD shorts and longs can consume much of the expected gain.

**Why it's good:** A clear, testable framework; reduces exposure to a precious-metals crash (both legs fall together).

**Why it's bad / risks:** The spread is not reliably stationary (→ 31.14), so "reversion" can take years or never come. The ratio went from the mid-80s to about 126 in early 2020 before reverting. Silver is far more volatile and prone to squeezes (→ 15.9). Correlation between the legs breaks in crises, so the "hedge" can fail when you need it.

**Expert notes:** Professionals use a dynamic hedge ratio (→ 31.17), combine the ratio signal with fundamental context (industrial demand for silver, → 14.3), and keep the position small. The honest summary for gold/silver: interesting as a *relative-value overlay* with a wide stop and small size, weak as a standalone "arbitrage".

**Evidence rating:** (C) for gold/silver ratio mean reversion as a standalone strategy; (B) for diversified pairs portfolios.

**Related:** → 14.6 Trading the gold/silver ratio · → 14.7 Gold/silver ratio evidence · → 31.12 Half-life · → 31.17 Kalman filters · → 10.24 Pairs & ratio trades

---

## 31.16 — Gold vs miners & other gold spreads

**Level:** 🟠 Advanced

**What it is:** Other relative-value relationships involving gold:
- **Gold vs gold miners (GDX):** miners are leveraged to the gold price through their profit margins (→ 14.14), but also carry equity-market, cost and management risk.
- **Calendar spreads / basis:** futures prices for different months, tied to spot by **cash-and-carry**: F ≈ S × (1 + (r − lease rate) × t), where r is the dollar interest rate and the lease rate is what you earn lending physical gold.
- **Location spreads:** London spot vs COMEX futures (the **EFP**, → 8.32); Shanghai premium (→ 2.18, 9.24).
- **Wrapper spreads:** GLD or IGLN price vs net asset value; XAU/GBP vs XAU/USD × GBP/USD.

**What it's used for:** Hedging miner exposure, understanding futures pricing, and spotting dislocations in stress.

**How to use it (gold data):**
1. **GDX beta to gold** (daily log returns, 2006–2026): against GLD (same closing time as GDX) the beta is **1.73** with R² = **0.59**; against COMEX futures settlements it is only 1.49 with R² 0.45, because the closing times differ (→ 31.25). Either way, miners move well over 1% per 1% gold move, and 40% or more of their daily variance is *not* explained by gold. Measured against futures, the beta ranged from 1.37 (2011–2015) to 1.81 (2016–2020).
2. **Long-run divergence:** from May 2006 to Dec 2026, GDX (with dividends) multiplied by about **2.5×**, while front-month gold futures multiplied by about **5.7×**. Engle–Granger: no cointegration (p = 0.45). "Miners are cheap vs gold" has been a long-running losing mean-reversion bet (→ 14.15).
3. **Cash-and-carry (illustrative numbers):** spot $3,744, dollar rate 4%, lease rate 0.5%, 6 months → fair futures ≈ 3,744 × (1 + 0.035 × 0.5) ≈ **$3,809.5**. If the market traded at $3,830, an arbitrageur would buy spot, sell futures and finance the gold. In practice only banks with cheap funding and storage can do this.
4. **Mechanical miner hedge:** to hedge £10,000 of GDX-like exposure against gold, short £10,000 × 1.73 ≈ £17,300 of gold notional (using the time-aligned GLD beta); re-estimate beta monthly on a 1-year window. Expect a large residual (company and equity risk) to remain.

**Why it's good:** Knowing these relationships stops you mistaking structural drift (miners lagging) for a reversion opportunity, and helps you read futures curves.

**Why it's bad / risks:** Wrapper and location arbitrage is dominated by authorised participants, bullion banks and HFTs (→ 22.3, 22.10); retail costs exceed the deviations. The EFP blew out in 2020 and 2025 (→ 15.19, 15.22) and stayed dislocated for days: arbitrage isn't riskless when logistics fail.

**Expert notes:** Miner stocks carry equity beta: in equity sell-offs they can fall while gold rises. A two-factor regression (gold + equity index) explains more of GDX's moves than gold alone (→ 31.25). For futures-based gold strategies, the roll cost implied by the carry formula is a real, predictable drag on long positions (→ 10.21).

**Evidence rating:** (A) that miners have beta above 1 to gold and large idiosyncratic risk; (A) for cash-and-carry pricing; (C) for "miners will catch up" trades.

**Related:** → 14.12–14.17 Miners · → 10.25 Miners vs metal · → 10.21 Carry & roll yield · → 8.32 EFP

---

## 31.17 — Kalman filters & dynamic hedge ratios

**Level:** 🔴 Expert

**What it is:** A **Kalman filter** (Kalman, 1960) estimates a hidden quantity that changes over time from noisy observations, updating its estimate with each new data point. In trading it is used to estimate a **time-varying hedge ratio** (the hidden "state") between two assets, or a smoothed "true" price.

Model: log gold = β_t × log silver + α_t + noise. The state (β_t, α_t) follows a random walk. Each day:
1. **Predict:** keep yesterday's β, α; increase their uncertainty by V_w.
2. **Observe:** forecast error e = actual log gold − (β × log silver + α); its variance Q.
3. **Update:** move β, α towards reducing e by the **Kalman gain** K (large when the state is uncertain, small when observations are noisy).

**What it's used for:** Pairs trading without picking a fixed regression window; the standardised forecast error e ÷ √Q is the trading signal.

**How to use it (gold data, 2015–2026):**
1. Settings: δ = 10⁻⁵ (how fast β may drift; V_w = δ/(1 − δ) × identity), observation noise V_e = 10⁻³.
2. The filtered hedge ratio of log gold on log silver drifted from **0.65 (Mar 2016)** to **0.55 (Dec 2018)**, **0.44 (Dec 2020)**, **0.42 (Dec 2022)**, **0.50 (Dec 2025)** and **0.47 (Dec 2026)**. A fixed β from any one window would have been wrong most of the time.
3. Mechanical rule (from Chan, *Algorithmic Trading*, 2013): enter short the spread when e > +√Q, long when e < −√Q; exit when e crosses zero. Size each leg using the current β.
4. Choose δ and V_e on a training period only, then freeze them for the test period.

**Why it's good:** Adapts automatically to slow changes in a relationship, with no hard look-back window; no look-ahead if you use the *filtered* (not smoothed) estimates.

**Why it's bad / risks:** δ and V_e are free parameters that control everything: a large δ makes β chase prices and the spread looks perfectly mean-reverting in-sample (overfitting). The filter assumes Gaussian noise and linear dynamics. A filter that adapts to everything also adapts to a *broken* relationship, so it never tells you to stop.

**Expert notes:** Kalman "smoothers" (which use future data to revise past estimates) are common in libraries; using them in a backtest is look-ahead bias (→ 11.8). Other uses: local-level models for trend extraction, combining noisy signals, and estimating time-varying betas of gold to real yields or the dollar (→ 31.25). Python: `pykalman`, or the state-space models in `statsmodels`.

**Evidence rating:** (A) as an estimation method; (C) for retail pairs-trading profitability.

**Related:** → 31.15 Gold vs silver stat-arb · → 31.18 Regime models · → 11.8 Look-ahead bias

---

## 31.18 — Regime-switching & hidden Markov models

**Level:** 🔴 Expert

**What it is:** A **regime-switching model** assumes the market moves between a few hidden states (e.g. "calm uptrend" and "stressed"), each with its own mean and volatility, and that the switches follow fixed probabilities (a **Markov chain**). A **hidden Markov model (HMM)** infers the probability of being in each state from the returns. James Hamilton's paper ("A New Approach to the Economic Analysis of Nonstationary Time Series and the Business Cycle", *Econometrica*, 1989) made these standard in economics.

**What it's used for:** Regime filters (trade trend rules only in trending regimes, cut size in stressed regimes), risk forecasting, and describing how gold's behaviour changes.

**How to use it (gold data, 2-state model on daily returns, 2010–2026):**
| | Calm regime | Stressed regime |
|---|---|---|
| Mean daily return | +0.051% | −0.057% |
| Volatility (annualised) | 12.7% | 29.3% |
| Expected duration | ≈ 45 days | ≈ 11 days |
| Share of days | ≈ 82% | ≈ 18% |
1. Fit with `statsmodels` `MarkovRegression` (switching mean and variance).
2. On 11 Dec 2026 the model put **86%** probability on the calm regime, even though recent realised volatility was high by historical standards (≈ 25–32%); a 2-state model trained since 2010 judges "high" relative to its own stressed state.
3. Mechanical rule (to be tested): if filtered P(stressed) > 0.5, halve position size; if > 0.8, go flat for trend-following entries.
4. Refit only on past data (expanding window), and use **filtered** probabilities (based only on data up to today), never smoothed ones.

**Why it's good:** Captures the reality that markets have different "moods"; outputs probabilities rather than hard labels; better risk forecasts than one fixed volatility.

**Why it's bad / risks:** Regimes are usually identified *late*: by the time the model is confident you're in a stressed regime, much of the damage is done. Results depend heavily on the number of states, the data window and initial values. **Smoothed probabilities in a backtest are look-ahead bias**, and this is the most common HMM error in retail research and online tutorials. More than 2–3 states almost always overfit.

**Expert notes:** Regime models are best used for **risk scaling**, not direction calls; the mean returns per regime are statistically weak while the volatility difference is strong. Alternatives: simple volatility percentile filters (often nearly as good and far simpler), Markov-switching GARCH, and clustering of features. Python: `statsmodels`, `hmmlearn`.

**Evidence rating:** (A) that volatility regimes exist; (B) that HMM filters improve risk-adjusted returns out of sample; (C) for direction prediction.

**Related:** → 11.26 Regime analysis · → 31.19 Structural breaks · → 31.20 GARCH · → 5.32 How drivers change across regimes

---

## 31.19 — Structural breaks & change-point detection

**Level:** 🔴 Expert

**What it is:** A **structural break** is a permanent change in a relationship or in a series' behaviour, for example the gold–real-yield link after 2022 (→ 5.5). **Change-point detection** finds when the break happened, either afterwards (offline) or as it happens (online). Main tools:
- **Chow test (1960):** tests a break at a date you specify.
- **CUSUM tests** (Brown, Durbin & Evans, 1975): cumulative sums of regression residuals drifting outside bands.
- **Bai–Perron (1998, 2003):** finds multiple unknown break dates.
- **Page's CUSUM (1954):** an online detector: S⁺ₜ = max(0, S⁺ₜ₋₁ + xₜ − k), alarm when S⁺ > h.
- **Supremum ADF (SADF):** detects explosive, bubble-like price behaviour (Phillips, Shi & Yu, 2015).
- **Bayesian online change-point detection** (Adams & MacKay, 2007).

**What it's used for:** Detecting when a model or strategy stops working, when a regression should be refitted, and when a market enters a bubble.

**How to use it (gold):**
1. **Model monitoring:** run Page's CUSUM on your strategy's daily P&L minus its expected daily P&L. Example: expected +0.03% a day, k = 0.5 × daily standard deviation, h = 5 × daily standard deviation. If the "losing" CUSUM breaches h, cut size by half and investigate (→ 31.52).
2. **Relationship breaks:** fit gold returns on changes in 10-year real yields over rolling 2-year windows; test a break at Jan 2022 with a Chow test; if the coefficient changed sign or shrank by more than half, stop using real yields as a trading input until a new relationship is established.
3. **Bubble detection:** a SADF test on log gold in late January 2026 would be the formal version of "parabolic" (→ 15.23), but it flags explosiveness, not timing of the top.

**Why it's good:** Turns "it feels like the market changed" into a disciplined rule for model retirement.

**Why it's bad / risks:** Every change-point test has a trade-off between false alarms and slow detection. Break dates found after the fact look obvious; online detection is much harder. Testing many dates is a multiple-testing problem.

**Expert notes:** Professional quants monitor live strategies with control charts like these and retire or reweight signals when performance falls outside expected ranges. López de Prado (*AFML*, ch. 17) covers CUSUM and explosiveness tests as ML features. Gold's macro relationships have broken repeatedly (→ 5.32), so model refits and monitoring are essential.

**Evidence rating:** (A) as statistical tools; (B) for SADF as a timing tool.

**Related:** → 31.18 Regime models · → 31.52 Live vs backtest decay · → 5.5 Real-rate model breakdown · → 15.23 2026

---

## 31.20 — ARCH & GARCH models

**Level:** 🔴 Expert

**What it is:** Models for time-varying volatility.
- **ARCH** (Engle, *Econometrica*, 1982): today's variance depends on recent squared shocks.
- **GARCH(1,1)** (Bollerslev, 1986): σ²ₜ = ω + α × ε²ₜ₋₁ + β × σ²ₜ₋₁. Tomorrow's variance = a constant + a reaction to yesterday's surprise (α) + persistence of yesterday's variance (β).
- **Long-run variance** = ω ÷ (1 − α − β); **persistence** = α + β; **half-life** of a volatility shock = ln 0.5 ÷ ln(α + β).
- **Asymmetric versions:** **GJR-GARCH** (Glosten, Jagannathan & Runkle, 1993) adds a term γ for negative shocks; **EGARCH** (Nelson, 1991) models log variance.
- Errors can be normal or **Student-t** (fat-tailed).

**What it's used for:** Volatility forecasts for sizing, VaR, option pricing and regime context.

**How to use it (gold data, GARCH(1,1) with Student-t errors on daily % log returns, 2000–2026, Python `arch` package):**
1. Estimates: ω = 0.0083, α = **0.037**, β = **0.958**, degrees of freedom ν = **4.65**.
2. Persistence = 0.995 → half-life of a volatility shock ≈ ln 0.5 ÷ ln 0.9952 ≈ **144 trading days**: gold's volatility shocks fade slowly.
3. Long-run variance = 0.0083 ÷ 0.0048 ≈ 1.73 (%²) → daily 1.32% → **≈ 20.9% annualised**.
4. Forecast made on 11 Dec 2026 for the next day: variance 2.81 → daily 1.68% → **≈ 26.6% annualised**. Twenty-one days ahead it decays towards the long-run level: 1.73 + 0.995²⁰ × (2.81 − 1.73) ≈ 2.71 → ≈ 26.1% annualised.
5. **GJR term γ = −0.026** (negative): in gold, *positive* shocks raised future volatility slightly more than negative ones, the reverse of equities (→ 31.8).
6. Use: plug the forecast into the volatility-targeting formula (→ 31.22) and the VaR formulas (→ 31.6).

**Why it's good:** Captures volatility clustering in three parameters; well understood; generally beats a plain rolling standard deviation for short-horizon forecasts in academic comparisons; Student-t errors handle fat tails.

**Why it's bad / risks:** Parameters are estimated from the whole sample unless you refit on a rolling basis (in-sample GARCH in a backtest is mild look-ahead). Persistence close to 1 can indicate structural breaks rather than true persistence. GARCH reacts to shocks after they happen and cannot forecast a jump.

**Expert notes:** For trading, the difference between GARCH and a well-chosen exponentially weighted estimate (→ 31.21) is often small; robustness matters more than model sophistication. Engle's NYU **V-Lab** publishes GARCH-family volatility estimates for many assets including the gold volatility index ⏳. Multivariate versions (DCC-GARCH, Engle 2002) model time-varying *correlations*, useful for gold/silver/miner portfolios.

**Evidence rating:** (A) for volatility forecasting; (C) as a source of directional edge.

**Related:** → 31.8 Volatility clustering · → 31.21 Volatility forecasting in practice · → 31.6 Tail-risk maths · → 29 Options trading A–Z

---

## 31.21 — Volatility forecasting in practice

**Level:** 🟠 Advanced

**What it is:** Practical ways to forecast volatility, from simplest to more advanced:
- **Rolling standard deviation** over N days.
- **EWMA** (exponentially weighted moving average): σ²ₜ = λσ²ₜ₋₁ + (1 − λ)r²ₜ₋₁. J.P. Morgan's **RiskMetrics** (1996) used λ = 0.94 for daily data.
- **GARCH** (→ 31.20).
- **HAR-RV** (Corsi, *Journal of Financial Econometrics*, 2009): tomorrow's realised volatility regressed on daily, weekly and monthly averages of past realised volatility. Simple and hard to beat when you have intraday data.
- **Implied volatility** from options: for gold, the **Cboe Gold ETF Volatility Index (GVZ)**, based on GLD options, is the "VIX of gold".
- **Blends:** e.g. a weighted mix of a recent estimate and a long-run average.

**What it's used for:** All volatility-based sizing and risk limits.

**How to use it (gold data, as of 11 Dec 2026):**
| Estimator | Annualised volatility |
|---|---|
| 20-day standard deviation | 31.9% |
| 60-day standard deviation | 25.4% |
| 1-year standard deviation | 29.4% |
| EWMA λ = 0.94 | 27.4% |
| GARCH(1,1)-t next day | 26.6% |
| GARCH long-run | 20.9% |
| GVZ (implied) | last value I could confirm on FRED: 27.1 on 1 Jul 2026 ⏳ |
1. Mechanical default: forecast = 0.7 × EWMA(λ = 0.94) + 0.3 × 10-year average volatility. Robert Carver's books describe blending a recent estimate with a long-run average in this spirit; check his exact weights before copying.
2. Evaluate forecasts with a **QLIKE** loss or a **Mincer–Zarnowitz** regression (actual on forecast) on out-of-sample data.
3. Compare implied with realised: implied volatility is usually *higher* than later realised volatility on average (the **variance risk premium**), which is the systematic source of profit for option sellers and their main tail risk (→ 29).

**Why it's good:** A few lines of code give a forecast that is much better than guessing and good enough for sizing.

**Why it's bad / risks:** All forecasts underreact to jumps. Short windows are noisy (20-day vs 60-day differed by 6.5 points above). Implied volatility data for gold is limited and broker CFD traders can't trade it directly.

**Expert notes:** Forecast the volatility you'll *hold* through: for a 1-month trade, use a 1-month forecast, not tomorrow's. Event days (CPI, FOMC, NFP; → 06) have predictably higher volatility; adding an event-day uplift is a simple improvement. Data: GVZ via FRED series **GVZCLS** ⏳ (→ 9.23).

**Evidence rating:** (A) that volatility is forecastable and that simple estimators capture most of the gain; (A) that implied tends to exceed realised on average (across markets).

**Related:** → 31.20 GARCH · → 31.22 Volatility targeting · → 12.11 ATR stops & sizing · → 18.14 FRED

---

## 31.22 — Volatility-targeting maths

**Level:** 🟠 Advanced

**What it is:** Section 12.12 introduced volatility targeting: sizing so the position contributes a constant expected volatility. Here are the full maths and design choices.
- **Position notional** = capital × target volatility ÷ forecast volatility.
- **Leverage cap:** maximum notional ÷ capital (e.g. 2×), because forecasts can be wrong when volatility is unusually low.
- **Buffer:** only trade when the target position differs from the current one by more than X% (→ 31.45).
- **Portfolio version:** target the portfolio's volatility using the covariance matrix: scale all positions by target ÷ √(wᵀΣw).

**What it's used for:** Keeping risk stable through calm and wild markets; making strategies comparable; standard practice at CTAs and risk-parity funds.

**How to use it (gold data):**
1. Capital £25,000, target 12% a year, gold volatility forecast 26.6% (GARCH, → 31.20).
2. Notional = £25,000 × 0.12 ÷ 0.266 ≈ **£11,278**.
3. As a UK spread bet on XAU/USD quoted in points: £11,278 ÷ 3,744 ≈ **£3.01 per point**.
4. As a CFD or futures position: at an illustrative GBP/USD of 1.33 (check the live rate), £11,278 ≈ $15,000 ≈ **4.0 oz**.
5. In 2017, when gold's volatility was about 10%, the same rule would have held 12 ÷ 10 = 1.2× capital; the cap (say 2×) stops it going much higher.
6. Expected daily £ volatility ≈ £25,000 × 12% ÷ √252 ≈ **£189**.

**Why it's good:** Evidence suggests vol targeting reduces the left tail and extreme drawdowns for risk assets. Moreira & Muir ("Volatility-Managed Portfolios", *Journal of Finance*, 2017) found improved Sharpe ratios for equity factors; Harvey, Hoyle, Korgaonkar, Rattray, Sargaison & Van Hemert ("The Impact of Volatility Targeting", *Journal of Portfolio Management*, 2018) found Sharpe gains mainly for risk assets like equities and credit, little gain for bonds, currencies and commodities, but reduced tail events across asset classes.

**Why it's bad / risks:** It sells after volatility spikes (often near lows) and buys when markets are calm (sometimes near tops). Costs from frequent resizing. Later papers question how robust Moreira & Muir's results are after costs and out of sample. Low-volatility regimes can lure you into high leverage just before a jump.

**Expert notes:** For gold, the main benefit is risk control rather than higher returns: gold doesn't have the strong "volatility up, return down" link that equities do. Use a cap, a buffer and a blended forecast (→ 31.21). Many CTAs follow similar volatility rules, so their combined de-risking can add to selling in spikes (→ 10.9, 5.21).

**Evidence rating:** (A) for drawdown and tail reduction; (B) for Sharpe improvement, (C) for commodities specifically.

**Related:** → 12.12 Volatility targeting · → 31.21 Volatility forecasting · → 31.23 TSMOM maths · → 31.45 Buffers

---

## 31.23 — Time-series momentum maths

**Level:** 🔴 Expert

**What it is:** The mathematical construction of trend-following signals (→ 10.8 for the evidence base). Common forms:
- **Sign of past return:** position = sign(return over last N months) × (target vol ÷ forecast vol). The Moskowitz, Ooi & Pedersen (2012) design.
- **EWMAC** (exponentially weighted moving-average crossover): forecast = (EMA_fast − EMA_slow) ÷ (daily price volatility in $), then multiplied by a scalar so the average absolute forecast is 10 and capped at ±20 (Carver, *Systematic Trading*, 2015).
- **Breakout:** position in the N-day high–low range, scaled to −1…+1 (→ 10.11).
- **Continuous vs binary:** a continuous forecast (strength of trend) usually has lower turnover and smoother returns than a binary long/short switch.

**What it's used for:** Building, testing and combining trend signals in a way that can be compared and blended (→ 31.26).

**How to use it (gold data, monthly, 2002–Nov 2026, no costs, no cash adjustment):**
1. Rule: at each month-end, sign of the 12-month return; size = 10% ÷ 60-day volatility, capped at 3×.
2. Result: Sharpe **0.63**, return 6.5% a year at 10.3% volatility, 299 months, t-statistic ≈ 3.1. Stationary-bootstrap 95% interval for the Sharpe: **0.21–1.07** (→ 31.51).
3. **Honest comparison:** the signal was long in **75%** of months. A *long-only* version with the same volatility scaling had a Sharpe of **0.77**, and long-or-flat **0.78**. In gold's 2002–2026 bull market, the short side of trend following *cost* money; on gold alone, "trend" mostly captured "being long gold".
4. **EWMAC example (illustrative numbers):** EMA16 = 3,790, EMA64 = 3,950, daily price volatility = 1.7% × 3,744 ≈ $63.6. Raw = (3,790 − 3,950) ÷ 63.6 ≈ −2.5. With Carver's published scalar for 16/64 of about 3.75 (verify in his book), the forecast ≈ −9.4: a short of about average size.
5. Rules for honest testing: use several look-backs (e.g. 1, 3, 12 months or EWMAC 8/32, 16/64, 32/128, 64/256) averaged, not the best one; include costs and financing (→ 11.18); compare against volatility-scaled long-only gold.

**Why it's good:** Trend is one of the best-documented effects in markets across 100+ years and dozens of markets (Hurst, Ooi & Pedersen, 2017). Trend portfolios have positive skew and tend to do well in prolonged crises.

**Why it's bad / risks:** On a single market the evidence is far noisier (as our gold example shows). Part of the measured TSMOM premium comes from volatility scaling: Kim, Tse & Wald ("Time series momentum and volatility scaling", *Journal of Financial Markets*, 2016) argued that much of the outperformance disappears without it. Whipsaws in ranges; giving back profits at turns (the 2026 reversal from $5,589).

**Expert notes:** Trend-following returns resemble a **long straddle** on the underlying (Fung & Hsieh, *Review of Financial Studies*, 2001): they profit from large moves in either direction. That is why they diversify equity portfolios. The edge per market is small; professionals rely on **breadth** (→ 31.27) across 50–100+ futures.

**Evidence rating:** (A) for diversified TSMOM; (B) for gold alone; long-only gold dominated over 2002–2026 in our test.

**Related:** → 10.8 TSMOM evidence · → 10.10 MA crossovers · → 31.26 Signal combination · → 22.20 Evidence: trend following in gold · → 28 Named strategies

---

## 31.24 — Cross-sectional commodity factors: momentum, carry, value & more

**Level:** 🔴 Expert

**What it is:** **Factors** are systematic characteristics that have historically predicted which commodities outperform others. Main ones in commodity futures:
- **Momentum:** rank by past 12-month return (often skipping the last month) (→ 10.12).
- **Carry (roll yield):** (F_near − F_far) ÷ F_far, annualised. Backwardation (near above far) = positive carry. Koijen, Moskowitz, Pedersen & Vrugt ("Carry", *Journal of Financial Economics*, 2018) documented carry returns across asset classes including commodities.
- **Value:** for commodities, a long-term reversal measure such as the log of the average price 4.5–5.5 years ago divided by today's price (Asness, Moskowitz & Pedersen, "Value and Momentum Everywhere", *Journal of Finance*, 2013).
- **Basis-momentum:** momentum in the difference between near and far contract returns (Boons & Porras Prado, *Journal of Finance*, 2019).
- **Hedging pressure:** speculators' and hedgers' net positions from COT data (Basu & Miffre, *Journal of Banking & Finance*, 2013) (→ 09).
- **Skewness:** commodities with very positive past skew tend to underperform (Fernandez-Perez, Frijns, Fuertes & Miffre, *Journal of Banking & Finance*, 2018).

**What it's used for:** Long/short commodity portfolios, and as filters for whether gold is attractive relative to peers.

**How to use it:**
1. Universe: a fixed list of 20+ liquid commodity futures.
2. Monthly, compute each factor, rank, go long the top fifth and short the bottom fifth, equal-risk weighted.
3. Combine factors with equal weights (→ 31.26).
4. **Gold's carry (illustrative numbers):** Feb future 3,760, Apr future 3,785 → (3,760 − 3,785) ÷ 3,785 = −0.66% over 2 months → × 6 ≈ **−4.0% a year**. Gold is almost always in **contango** (far above near) by roughly the interest rate minus the lease rate (→ 31.16), so its carry mostly reflects dollar interest rates, not gold-specific supply tightness. That puts gold mid-to-low in carry rankings when rates are high.
5. Gold as a "value" asset: after the 2026 decline, gold's 5-year value score would still be negative (prices remained far above 2021 levels), so a value model would not favour it ⏳.

**Why it's good:** Multi-factor, multi-commodity portfolios have decades of published evidence and low correlation with stocks.

**Why it's bad / risks:** Needs many markets and futures access; retail spread-bet costs on illiquid commodities are high. Factor returns are cyclical with long losing streaks. Published factor returns decay after publication (→ 31.52). Gold-only use is weak.

**Expert notes:** Szymanowska, de Roon, Nijman & van den Goorbergh ("An Anatomy of Commodity Futures Risk Premia", *Journal of Finance*, 2014) separate spot and term premia. For UK retail, the practical takeaway: use factor rankings as a **filter** on gold (e.g. avoid new longs when gold is bottom-quartile on both momentum and carry among metals) and test that filter honestly.

**Evidence rating:** (A) for diversified momentum and carry; (B) for value, basis-momentum and hedging pressure; (C) for any gold-only application.

**Related:** → 10.12 Cross-sectional momentum · → 10.21 Carry & roll yield · → 09 Positioning & flow data · → 34 Macro & intermarket trading

---

## 31.25 — Regression & factor models done properly

**Level:** 🟠 Advanced

**What it is:** **Linear regression (OLS)** fits y = a + b₁x₁ + b₂x₂ + … + error. In trading it is used to measure **exposures** (betas), test **predictors**, build **hedges** and run **factor models** (explaining returns by a few common drivers such as the dollar, real yields, equities). Key extras:
- **t-statistic:** coefficient ÷ its standard error; |t| > 2 is "significant" in a single test, |t| > 3 after searching (→ 11.11).
- **Newey–West (HAC) standard errors:** correct for autocorrelation and changing volatility. Essential with **overlapping** returns.
- **Rolling regressions:** re-estimate on a moving window to see how relationships change.
- **R²:** share of variance explained. In return forecasting, an out-of-sample R² of even 1% can be economically useful; in-sample R² is almost meaningless.

**What it's used for:** Hedging (→ 31.16), driver dashboards (→ 5.33), testing forecasting signals, and attribution (what earned your P&L).

**How to use it (gold data):**
1. **Two-factor miner model**, daily log returns 2006–2026: GDX = 1.73 × GLD return (R² = 0.59). Adding the S&P 500 ETF: GDX = **1.69 × GLD + 0.49 × SPY**, R² rises to **0.64**, both strongly significant, with a negative intercept (t ≈ −2.6), i.e. miners underperformed what their gold and equity exposure implied.
2. **Timing trap:** the same regression against GC=F futures closes gives beta 1.49 and R² 0.45, much weaker, because Yahoo's futures "close" is the COMEX settlement (≈ 13:30 New York) while GDX closes at 16:00. Misaligned timestamps silently weaken (or, worse, create) relationships (→ 31.30).
3. **Overlapping-returns trap:** regress gold's next-12-month return on its past-12-month return using monthly data (293 overlapping observations): coefficient 0.26, ordinary t = **4.3**, Newey–West t (12 lags) = **1.9**, R² = 6%. The "highly significant" result is not significant once overlap is handled: 293 overlapping yearly returns contain only about 24 independent years.
4. Rules: always regress **returns on returns or changes**, not price levels (→ 31.9); use HAC errors whenever horizons overlap; check stability with rolling windows; report out-of-sample R² for any predictive claim.

**Why it's good:** Simple, transparent and fast; good for hedging and understanding exposures.

**Why it's bad / risks:** Outliers dominate OLS (gold's 30 Jan 2026 day can move a beta). Relationships change (gold–real yields after 2022, → 5.5). Many predictors tried = data mining. In-sample fits flatter.

**Expert notes:** Robust alternatives: regression on ranks, Huber or quantile regression, and **ridge/lasso** regularisation (→ 31.35) when you have many correlated predictors. Welch & Goyal ("A Comprehensive Look at the Empirical Performance of Equity Premium Prediction", *Review of Financial Studies*, 2008) showed that most published equity-premium predictors fail out of sample, which is a strong warning for anyone forecasting gold with macro variables.

**Evidence rating:** (A) for regression as a tool and for the overlap/HAC issue; (B) for macro forecasting of gold returns.

**Related:** → 5.33 Driver dashboard · → 14.28 Measuring correlation · → 31.16 Gold vs miners · → 31.30 Feature engineering & leakage

---

## 31.26 — Forecast scaling, signal combination & ensembles

**Level:** 🔴 Expert

**What it is:** Professionals rarely trade one signal. They combine many weak, partly independent signals into one forecast. Steps:
- **Forecast scaling:** convert each signal to a common scale, e.g. average absolute value 10 and a cap of ±20 (Carver's convention), or to a z-score.
- **Weighting:** equal weights, risk-parity weights or optimised weights. In forecasting research, simple equal-weight averages are famously hard to beat (the **"forecast combination puzzle"**; see Bates & Granger, 1969; Timmermann, "Forecast Combinations", *Handbook of Economic Forecasting*, 2006).
- **Diversification multiplier:** averaging correlated forecasts shrinks their size, so rescale by 1 ÷ √(wᵀρw), where ρ is the correlation matrix of forecasts.
- **Ensembles** (in ML): bagging (averaging models trained on resampled data), boosting, and stacking (a model that learns how to combine other models).

**What it's used for:** Getting a more stable, higher risk-adjusted return than any single rule, with less dependence on one parameter choice.

**How to use it (mechanical example for gold):**
1. Signals: EWMAC 16/64 (trend), EWMAC 64/256 (slow trend), a carry signal (→ 31.24) and a 1-year gold/silver z-score (→ 31.15). Scale each to average |forecast| = 10, cap ±20.
2. Weights: 0.25 each (decide before testing).
3. Diversification multiplier: if all six pairwise correlations were 0.5, wᵀρw = 4 × (0.25²) + 12 × (0.25²) × 0.5 = 0.25 + 0.375 = 0.625 → multiplier = 1 ÷ √0.625 ≈ **1.26**. Two signals with correlation 0.7 and equal weights: wᵀρw = 0.5 + 0.35 = 0.85 → multiplier ≈ **1.08**.
4. Combined forecast = multiplier × Σ(weight × forecast), capped at ±20. Position = forecast ÷ 10 × volatility-targeted average position (→ 31.22).
5. Estimate correlations on the training period only; cap the multiplier (e.g. at 2.5).

**Why it's good:** Diversifying across signals raises the Sharpe ratio when signals aren't perfectly correlated, and reduces the damage from any one signal failing. Averaging also reduces overfitting compared with selecting the single best rule.

**Why it's bad / risks:** Optimised weights overfit badly with short histories; adding many signals that are really the same (ten trend look-backs) adds little diversification. A "kitchen sink" of 50 signals invites data mining.

**Expert notes:** Rapach, Strauss & Zhou ("Out-of-Sample Equity Premium Prediction: Combination Forecasts and Links to the Real Economy", *Review of Financial Studies*, 2010) found that combining many individually weak predictors gave consistent out-of-sample gains where individual predictors failed. In practice: group signals by type (trend, carry, value, relative value), equal-weight within and across groups, and only deviate when you have long out-of-sample evidence.

**Evidence rating:** (A) that simple combinations beat most single forecasts; (B) for optimised weighting.

**Related:** → 10.32 Combining strategies · → 31.23 TSMOM maths · → 31.27 Fundamental law · → 31.35 Model families

---

## 31.27 — The fundamental law of active management

**Level:** 🟠 Advanced

**What it is:** Grinold's **fundamental law** ("The Fundamental Law of Active Management", *Journal of Portfolio Management*, 1989; Grinold & Kahn, *Active Portfolio Management*) approximates: **IR ≈ IC × √breadth**.
- **IR (information ratio):** risk-adjusted excess return, similar to a Sharpe ratio.
- **IC (information coefficient):** the correlation between your forecasts and what actually happens. An IC of 0.05 is already good in practice.
- **Breadth:** the number of *independent* bets per year.
A later extension adds a **transfer coefficient** (Clarke, de Silva & Thorley, 2002): how fully constraints let you act on your forecasts.

**What it's used for:** Understanding why skill alone isn't enough, and why single-market traders struggle to reach high Sharpe ratios.

**How to use it (gold):**
1. Monthly gold forecasts with IC = 0.05: breadth = 12 → IR ≈ 0.05 × √12 ≈ **0.17**. That is weak; it would take decades to tell apart from luck (→ 31.50).
2. Same skill applied to 50 independent markets monthly: breadth = 600 → IR ≈ 0.05 × 24.5 ≈ **1.22**.
3. Daily gold forecasts: breadth up to about 252, so IR ≈ 0.05 × 15.9 ≈ 0.79, but daily forecasts carry much higher costs and lower IC in practice.
4. Rule: to raise IR, increase **independent** breadth (more uncorrelated markets or signals) before trying to increase IC.

**Why it's good:** A simple, sobering framework for planning: it shows why professional quants trade many markets, and why a gold-only trader must keep costs very low.

**Why it's bad / risks:** It's an approximation. Bets are rarely independent (gold, silver and miners count as far less than three), ICs vary over time, and costs aren't included.

**Expert notes:** For a UK retail gold trader, realistic paths to more breadth are: trading related markets with different drivers (→ 14), combining signals with low correlation (→ 31.26) and trading more than one timeframe. Daily forecasting of gold direction at IC 0.05 would be exceptional; most published directional signals have far lower out-of-sample IC.

**Evidence rating:** (A) as an accounting identity/approximation; the IC figures here are illustrative, not measured.

**Related:** → 22.1 What an edge is · → 31.26 Signal combination · → 31.50 Sharpe statistics · → 22.26 How long to prove an edge

---

## 31.28 — Machine learning for trading: the honest overview

**Level:** 🟠 Advanced

**What it is:** **Machine learning (ML)** is a set of methods that learn patterns from data rather than following hand-written rules: regressions with penalties, decision trees, random forests, gradient boosting, neural networks and so on. **Supervised learning** predicts a label (e.g. "will gold be up in 5 days?") from **features** (inputs). **Unsupervised learning** finds structure (clusters, regimes). **Reinforcement learning** learns actions by trial and reward.

**What it's used for:** In professional finance ML genuinely helps with: large cross-sections (thousands of stocks), high-frequency data, volatility and risk forecasting, execution, text/NLP (→ 31.38), fraud detection, and as a **meta-model** that sizes or filters trades from simpler signals (→ 31.32).

**How to use it (a sensible order):**
1. Start with a hypothesis and a simple baseline (e.g. trend rule or logistic regression).
2. Prepare data carefully: bars (→ 31.29), features (→ 31.30), labels (→ 31.31), weights (→ 31.33).
3. Validate with purged, embargoed cross-validation (→ 31.34).
4. Compare the ML model with the baseline **after costs**. If ML doesn't clearly beat the baseline out of sample, keep the baseline.
5. Count every model, feature set and hyperparameter you tried (→ 31.51).

**Why it's good:** Can capture non-linear relationships and interactions; handles many inputs; good tooling (scikit-learn, LightGBM, XGBoost, PyTorch).

**Why it's bad / risks:** Financial data has a very **low signal-to-noise ratio**, is **non-stationary** (patterns change), and is **small**: 26 years of daily gold data is about 6,600 rows, and the monthly series only about 300, tiny for ML. Markets are **adversarial**: if a pattern is found, others trade it away. ML will find patterns in noise with total confidence.

**Expert notes:** Gu, Kelly & Xiu ("Empirical Asset Pricing via Machine Learning", *Review of Financial Studies*, 2020) found trees and neural networks improved return predictions for US stocks over linear models, but with monthly out-of-sample R² well below 1%, across tens of thousands of stocks; that breadth is what made it valuable. For a single market like gold, ML's main realistic uses are volatility forecasting, regime classification, meta-labelling and NLP features, not "predict tomorrow's direction". See → 19.9 for why bought "AI bots" fail.

**Evidence rating:** (A) for ML in large cross-sections and volatility forecasting; (C) for ML direction prediction on a single market like gold.

**Related:** → 31.37 Overfitting traps · → 31.53 López de Prado toolkit · → 19.9 Why bought EAs & "AI bots" fail · → 19.32 Using AI/LLMs in bots

---

## 31.29 — Financial data structures: time, tick, volume & dollar bars

**Level:** 🔴 Expert

**What it is:** How you **sample** prices before modelling.
- **Time bars:** one bar every fixed interval (1 minute, 1 day). The default, but markets don't process information at a constant rate: 03:00 UK and 13:30 UK (US data) look identical in time bars but are very different.
- **Tick bars:** a new bar every N trades.
- **Volume bars:** a new bar every N contracts traded.
- **Dollar bars:** a new bar every $N of value traded (adjusts for price level).
- **Information-driven bars** (imbalance and run bars): new bar when buy/sell imbalance exceeds expectations (López de Prado, *AFML*, ch. 2).
- **Event-based sampling:** e.g. the **symmetric CUSUM filter**: take a sample only when cumulative moves since the last sample exceed a threshold h.

**What it's used for:** Activity-based bars tend to have returns closer to normal and less volatility clustering than time bars, which suits statistical models. Event sampling focuses your dataset on moments when something actually happened.

**How to use it (gold):**
1. **Dollar bars for GC futures:** if a typical day trades around $70–80bn notional (e.g. roughly 200,000 front-month contracts × 100 oz × $3,744 ≈ $75bn, from Yahoo's front-month volume in early Dec 2026 ⏳), set bar size to $1.5bn for about 50 bars a day; busy US-data hours produce many bars, the Asian lunch very few.
2. **CUSUM filter on daily closes:** S⁺ = max(0, S⁺ + rₜ), S⁻ = min(0, S⁻ + rₜ); when S⁺ > h or S⁻ < −h, record an event and reset. With h = one daily standard deviation (≈ 1.7% in late 2026), you sample after meaningful moves only.
3. Retail reality: CFD broker "volume" is tick count, not real traded volume (→ 27). Use COMEX futures data for volume and dollar bars.

**Why it's good:** Better statistical properties; naturally adapts to busy and quiet periods; reduces redundant, uninformative samples.

**Why it's bad / risks:** Needs tick data (costly; → 18.10, 18.12). Bars become irregular in time, which complicates execution, funding and combination with daily macro data. Evidence that alternative bars improve *trading profits* (not just statistical properties) is limited.

**Expert notes:** Volume clocks have a long history in microstructure (e.g. Easley, López de Prado & O'Hara's work on "volume time"). For a daily swing trader in gold, time bars plus a CUSUM event filter is a sensible compromise.

**Evidence rating:** (B) for improved statistical properties; (C) for improved retail trading results.

**Related:** → 27 Order flow, volume & auction market theory · → 18.10 Dukascopy tick data · → 31.31 Labelling · → 31.53 López de Prado toolkit

---

## 31.30 — Feature engineering & leakage

**Level:** 🟠 Advanced

**What it is:** **Features** are the inputs to a model. **Feature engineering** is designing them. **Leakage** is when information that wouldn't have been available at decision time sneaks into the features or the training process, producing results that can't be repeated live. It is the most common reason ML backtests look too good.

**What it's used for:** Good features matter more than the choice of model.

**How to use it (gold feature menu, all computed only from data available at the decision time):**
1. **Price/trend:** returns over 1, 5, 20, 60, 250 days divided by volatility; distance from moving averages in volatility units; fractionally differentiated price (→ 31.10).
2. **Volatility:** realised volatility at several horizons, ratio of short to long volatility, GARCH forecast, GVZ (→ 31.21).
3. **Cross-asset:** returns of the dollar index, 10-year real yield changes, silver, miners, S&P 500, oil (→ 05, 14).
4. **Positioning/flows:** COT managed-money net positions (published Fridays for the previous Tuesday, → 9.2), ETF tonnage changes (→ 9.11).
5. **Calendar/event:** day of week, days to FOMC/CPI/NFP (→ 06), session (→ 08).
6. **Leakage checklist:**
   - **Timestamp alignment:** COMEX settlement (≈ 13:30 New York), London PM price (15:00 London), US ETF closes (16:00 New York) are different times (→ 31.25 for a worked example).
   - **Publication lags:** COT data for Tuesday is released on Friday; macro data gets revised. Use "as first published" (point-in-time) data, e.g. ALFRED vintages for FRED series.
   - **Normalisation:** z-scores using the full-sample mean leak the future; use rolling or training-fold statistics only.
   - **Feature selection** on the full dataset before cross-validation leaks too.
   - **Trading on the close that generated the signal** (→ 11.8, 11.19).

**Why it's good:** Thoughtful, economically motivated features make even simple models work better and are easier to trust.

**Why it's bad / risks:** Every new feature is another chance to fit noise; hundreds of technical indicators are mostly transformations of the same few price facts. Leakage can be subtle enough that experienced researchers miss it.

**Expert notes:** Write features as functions that take data **up to time t only** and unit-test them by checking that adding future data doesn't change past values. Keep a "feature registry" with the economic reason for each feature. Prefer 10 well-motivated features over 300 indicators.

**Evidence rating:** (A) that leakage inflates backtests; (B) for the value of any particular gold feature.

**Related:** → 11.8 Look-ahead bias · → 31.25 Regression timing trap · → 9.2 COT timing · → 11.6 Timezones & daily bars

---

## 31.31 — Labelling: fixed horizon vs triple barrier

**Level:** 🔴 Expert

**What it is:** A **label** is what the model is trained to predict.
- **Fixed-horizon labelling:** +1 if the return over the next h bars exceeds a threshold, −1 if below −threshold, else 0. Common but flawed: it ignores the path (a trade that hits your stop on day 2 and recovers by day 10 is labelled a "win") and uses a fixed threshold regardless of volatility.
- **Triple-barrier method** (López de Prado, *AFML*, ch. 3): for each event, set an **upper barrier** (profit-take), a **lower barrier** (stop-loss), both scaled by current volatility, and a **vertical barrier** (time limit). The label is whichever barrier is touched first: +1 (upper), −1 (lower), or 0 / sign of return (time).

**What it's used for:** Labels that match how you actually trade: with stops, targets and time limits.

**How to use it (gold data, daily closes 2010–2026):**
1. Every 5th day (to limit overlap), set barriers at ± (20-day daily volatility × √10) and a 10-day vertical barrier.
2. Results over 847 events: **upper barrier first 26.6%**, **lower barrier first 20.8%**, **time barrier 52.7%**.
3. Read it: with symmetric volatility-scaled barriers, gold hit the profit barrier more often than the stop, consistent with its long-run uptrend in this period, while over half of trades simply timed out. A model must beat this **base rate** (26.6 vs 20.8), not 50/50.
4. Rules: scale barriers by volatility; set barrier widths and horizon from your real trading plan, before seeing results; check intrabar order using highs and lows (or finer data), since on daily bars you can't know whether the stop or target was hit first if both were touched on the same day (→ 11.19).

**Why it's good:** Path-aware, risk-aware labels; aligns the ML target with real P&L; volatility scaling keeps labels comparable across calm and wild periods.

**Why it's bad / risks:** Labels overlap in time (→ 31.33), which breaks standard ML assumptions. Barrier widths and horizons are extra parameters to overfit. Daily-bar approximations mislabel some trades.

**Expert notes:** Class imbalance (e.g. many timeouts) needs care: use balanced class weights or meta-labelling (→ 31.32). Always report the base rates of each label; a model that "predicts" the majority class is useless.

**Evidence rating:** (B) as a better-founded labelling method; (C) for evidence that it improves live profits.

**Related:** → 31.32 Meta-labelling · → 31.33 Sample weights · → 12.29 Time stops · → 11.19 Fill assumptions

---

## 31.32 — Meta-labelling & bet sizing from probabilities

**Level:** 🔴 Expert

**What it is:** **Meta-labelling** (López de Prado, *AFML*, ch. 3) separates two decisions:
1. A **primary model** decides the *side* (long or short), e.g. a trend rule or your discretionary setups.
2. A **secondary ML model** predicts the probability that the primary signal will be profitable (hit the upper barrier), and that probability decides **whether to take the trade and how big**.

**What it's used for:** Improving precision (fewer bad trades) and sizing, while keeping a transparent, economically motivated primary rule. It also works on top of discretionary trading: label your past trades and learn when you are at your best.

**How to use it (gold):**
1. Primary: long gold when the 20-day EMA is above the 100-day EMA (long-only trend).
2. Label each primary signal with the triple-barrier outcome (→ 31.31): 1 if the upper barrier was hit first, else 0.
3. Secondary features: volatility regime, distance from the 200-day average, COT positioning, days to FOMC, dollar trend (→ 31.30).
4. Fit a classifier (e.g. gradient boosting) with purged cross-validation (→ 31.34) to get probability p.
5. **Bet size from probability** (*AFML*, ch. 10, two-outcome case): z = (p − 0.5) ÷ √(p(1 − p)); size = 2Φ(z) − 1, where Φ is the standard normal cumulative distribution.
   - p = 0.60 → z = 0.10 ÷ 0.490 = 0.204 → size = 2 × 0.581 − 1 ≈ **0.16** of maximum.
   - p = 0.70 → z = 0.20 ÷ 0.458 = 0.436 → size = 2 × 0.669 − 1 ≈ **0.34** of maximum.
   - p ≤ 0.5 → no trade.
6. Discretise sizes (e.g. steps of 0.1) to avoid overtrading on small probability changes.

**Why it's good:** Keeps the "why" (primary rule) interpretable; ML is only asked a narrower, easier question; turns probabilities into consistent position sizes.

**Why it's bad / risks:** Needs many primary signals to train on (a slow gold trend rule produces only dozens a year). Probabilities from ML classifiers are often poorly **calibrated**; check with a reliability plot and calibrate (Platt/isotonic) on training folds. More moving parts, more overfitting risk.

**Expert notes:** Meta-labelling works best when the primary model has high recall (catches most opportunities) and the secondary model filters false positives. For discretionary gold traders, a simple version is a journal-based logistic regression on your own trade features (→ 13, 18.27): it often reveals that certain sessions or setups lose money.

**Evidence rating:** (B) for the concept (widely used, some published support); (C) for retail gold applications.

**Related:** → 31.31 Triple barrier · → 31.43 Sizing maths · → 18.27 Journaling tools · → 31.53 López de Prado toolkit

---

## 31.33 — Overlapping labels: uniqueness & sample weights

**Level:** 🔴 Expert

**What it is:** When labels span several bars (a 10-day triple barrier), labels from nearby start dates **overlap** and share the same price moves. Standard ML assumes independent samples; overlapping samples are partly duplicates, so models overfit and cross-validation scores are inflated. López de Prado's fixes (*AFML*, ch. 4):
- **Concurrency cₜ:** the number of labels active on bar t.
- **Average uniqueness** of a label: the average of 1 ÷ cₜ over the bars it spans (1 = fully unique).
- **Sample weights:** weight each label by its uniqueness (optionally by its absolute return, and with time decay for older data).
- **Sequential bootstrap:** resampling that favours less-overlapping samples, used in bagging.

**What it's used for:** Training ML models on overlapping financial labels without fooling yourself.

**How to use it (worked example):**
1. Label A spans days 1–10; label B spans days 6–15; nothing else.
2. Days 1–5: c = 1; days 6–10: c = 2; days 11–15: c = 1.
3. Uniqueness of A = (5 × 1 + 5 × 0.5) ÷ 10 = **0.75**; B is also **0.75**.
4. Effective number of independent samples ≈ the sum of uniqueness = 1.5, not 2.
5. In practice: compute uniqueness for all labels; pass it as `sample_weight` to scikit-learn/LightGBM; set the random forest's `max_samples` to roughly the average uniqueness so each tree sees a near-independent subsample.

**Why it's good:** Corrects a silent but serious flaw in most ML trading tutorials, which treat daily-rolling 10-day labels as independent.

**Why it's bad / risks:** Adds complexity; the effective sample becomes visibly small (sobering for gold daily data). Weighting choices are more parameters.

**Expert notes:** The same issue drives the overlapping-returns regression trap (→ 31.25): 293 overlapping monthly 12-month returns ≈ 24 independent observations. Simply sampling non-overlapping events (as in our triple-barrier example, every 5 days with 10-day labels, which still overlaps by half) is a cruder but transparent alternative.

**Evidence rating:** (A) that overlap inflates apparent sample size and validation scores; (B) for the specific weighting schemes.

**Related:** → 31.31 Labelling · → 31.34 Purged CV · → 31.25 Overlapping regressions

---

## 31.34 — Purged & embargoed cross-validation (and CPCV)

**Level:** 🔴 Expert

**What it is:** **Cross-validation (CV)** splits data into k folds, trains on k − 1, tests on the remaining one, and rotates. Standard k-fold CV leaks information in finance because (a) training labels that overlap the test period contain test-period prices, and (b) serial correlation means data just after the test period "knows" about it. Fixes (López de Prado, *AFML*, ch. 7 and 12):
- **Purging:** remove from training any sample whose label period overlaps the test period.
- **Embargo:** also remove a small block of training samples immediately *after* each test fold (e.g. 1% of the data, or at least the label horizon).
- **Combinatorial purged CV (CPCV):** split data into N groups, test on every combination of k groups, and stitch results into many alternative backtest paths. With N groups and k test groups there are C(N, k) splits and k ÷ N × C(N, k) backtest paths.

**What it's used for:** Honest model selection and hyperparameter tuning; producing a *distribution* of backtest outcomes instead of a single path.

**How to use it (gold):**
1. Daily gold events with 10-day triple-barrier labels, 5 folds by time.
2. For each test fold, drop training events whose 10-day label window touches the fold (purge), and drop the 10+ trading days after the fold (embargo).
3. **CPCV example:** N = 6 groups, k = 2 test groups → C(6, 2) = **15** train/test splits and 2 ÷ 6 × 15 = **5** full backtest paths. Report the distribution of Sharpe ratios across paths, not the best one.
4. Keep a final, untouched hold-out period (e.g. the most recent 2–3 years) outside all CV (→ 11.15).
5. Python: `sklearn` `TimeSeriesSplit` has a `gap` parameter (a simple embargo); purging and CPCV need custom code or specialised libraries.

**Why it's good:** Removes the most common leakage in ML validation; CPCV gives a sense of how much the result depends on the particular historical path.

**Why it's bad / risks:** Shrinks effective training data further. Non-walk-forward CV still trains on data from the *future* of some test folds, which is fine for detecting overfitting but not a simulation of live trading; always confirm with a walk-forward test (→ 11.14). Repeatedly tuning on CV results is still multiple testing.

**Expert notes:** Walk-forward testing gives one realistic path; CPCV gives many plausible paths. Use both: CPCV for research and model selection, walk-forward and a final hold-out for the go/no-go decision. CPCV outputs plug directly into the probability of backtest overfitting (→ 11.12).

**Evidence rating:** (A) that standard k-fold leaks in financial time series; (B) for CPCV's practical benefit.

**Related:** → 11.13 In-sample/out-of-sample · → 11.14 Walk-forward analysis · → 11.12 PBO · → 31.33 Sample weights

---

## 31.35 — Model families: what actually gets used

**Level:** 🟠 Advanced

**What it is:** An overview of model types and their realistic place in trading:
- **Linear/logistic regression with regularisation:** **ridge** (L2, shrinks coefficients), **lasso** (L1, sets some to zero), **elastic net** (both). Strong baselines.
- **Decision trees:** if-then splits; interpretable but unstable.
- **Random forests** (Breiman, 2001): many trees on resampled data, averaged; robust, few settings.
- **Gradient boosting** (XGBoost, LightGBM, CatBoost): trees built sequentially to fix earlier errors; usually the strongest for tabular data, and the easiest to overfit.
- **Support vector machines, k-nearest neighbours:** less common now.
- **Neural networks:** multilayer perceptrons; **LSTMs** and **transformers** for sequences; useful with very large datasets (tick data, text).
- **Reinforcement learning:** an agent learns a trading policy by reward; impressive in games, very hard in noisy, non-stationary markets.
- **Unsupervised:** clustering (regimes, asset groups for HRP, → 31.42), PCA (principal components of yield curves or commodity baskets).

**What it's used for:** Matching the model to the data size and problem.

**How to use it (gold rule of thumb):**
1. Daily gold, thousands of rows, a dozen features → regularised logistic regression and a small random forest or LightGBM with strong limits (shallow trees, few leaves, early stopping).
2. Tick or order-book data, millions of rows → gradient boosting or neural networks become reasonable.
3. Text → pre-trained language models (→ 31.38).
4. Always benchmark against: buy-and-hold gold, a simple trend rule and a "predict the base rate" model.

**Why it's good:** Modern libraries make all of these accessible in a few lines of Python.

**Why it's bad / risks:** Complexity without data = overfitting. Deep learning on 6,600 daily gold bars is almost always a mistake. Reinforcement learning backtests are especially easy to overfit because the agent can exploit simulator flaws (e.g. unrealistic fills).

**Expert notes:** In the Gu, Kelly & Xiu study (→ 31.28), shallow networks and trees beat linear models on a huge US equity panel; on small datasets the ordering often reverses. Professionals value **stability** (similar results across seeds, folds and nearby hyperparameters) over the best single score.

**Evidence rating:** (A) that model complexity must match data size; (B) for boosting/forests on tabular financial data; (C) for deep learning and RL on single-market daily data.

**Related:** → 31.28 ML overview · → 31.36 Feature importance · → 31.37 Overfitting traps

---

## 31.36 — Feature importance: MDI, MDA, SFI & SHAP

**Level:** 🔴 Expert

**What it is:** Ways to find out which features a model relies on:
- **MDI (mean decrease impurity):** how much each feature reduces impurity in tree splits, in-sample. Fast but biased towards features with many possible values and can't detect overfitting.
- **MDA (mean decrease accuracy) / permutation importance:** shuffle one feature in the *test* set and measure the drop in performance. Out-of-sample, but correlated features "share" importance (substitution effects).
- **SFI (single-feature importance):** train a model on each feature alone and score it out of sample. No substitution effects, but misses interactions.
- **Clustered feature importance:** group correlated features and measure importance per cluster (López de Prado, *Machine Learning for Asset Managers*, 2020).
- **SHAP values** (Lundberg & Lee, 2017): game-theory-based contribution of each feature to each prediction.

**What it's used for:** Understanding a model, checking it uses economically sensible inputs, and pruning features. López de Prado's maxim (*AFML*, ch. 8): "Backtesting is not a research tool. Feature importance is." In other words: find out *why* something might work before testing *whether* it made money.

**How to use it (gold):**
1. Train with purged CV (→ 31.34).
2. Compute MDA (or permutation importance) on each test fold using log-loss, then average.
3. Cluster features by correlation (e.g. all trend features together; all volatility features together) and compute clustered MDA.
4. Keep feature groups with positive importance on most folds and an economic story; drop the rest; re-test on the hold-out.
5. Red flag: if "day of month" or a random-noise feature you added as a control ranks highly, the model is overfitting.

**Why it's good:** Shifts research from "find the best backtest" to "understand the drivers", which is less prone to overfitting.

**Why it's bad / risks:** Importance is not profitability: a feature can be important for predicting small moves that don't pay after costs. Results vary across folds and seeds. Choosing features based on importance computed on all data is itself leakage.

**Expert notes:** Always include one or two **random noise features** as controls; anything less important than noise is noise. Expect gold models to rely mostly on volatility and trend features; if a model says a single COT field explains everything, suspect leakage or timing errors (→ 9.7).

**Evidence rating:** (A) as diagnostics; (B) for their use in selecting profitable features.

**Related:** → 31.30 Feature engineering · → 31.35 Model families · → 31.37 Overfitting traps

---

## 31.37 — Overfitting traps: why most ML trading fails

**Level:** 🟠 Advanced

**What it is:** The specific ways ML trading research goes wrong (Section 11.10 covers overfitting in general).

**What it's used for:** A checklist to run before you believe any ML result, yours or anyone else's.

**How to use it (the traps):**
1. **Too many trials:** models × features × hyperparameters × labels × date ranges. 5 models × 20 feature sets × 50 hyperparameter settings = 5,000 backtests; the best will look superb by chance (→ 11.11, 11.12).
2. **Leakage:** look-ahead in features, labels or normalisation (→ 31.30); overlapping labels and un-purged CV (→ 31.33, 31.34).
3. **Wrong target:** optimising accuracy instead of P&L. A model 55% right on small moves and wrong on big ones loses money.
4. **Ignoring costs and capacity:** daily turnover on CFDs (→ 31.44).
5. **Non-stationarity:** training on 2010–2019 gold behaviour and trading in the 2025–2026 parabolic and crash regime.
6. **Class imbalance and base rates:** "predicting" that gold goes up in a bull market (→ 31.31).
7. **Tuning on the test set:** each look at the hold-out uses it up.
8. **Survivorship in features:** using indicators or markets *because* they worked.
9. **LLM look-ahead:** using a language model trained on data that includes the test period (→ 31.38).
10. **Simulator exploitation:** RL agents and optimisers exploiting unrealistic fills.
11. **Mechanical rule:** do not trade an ML model unless it (a) beats simple baselines after costs in walk-forward *and* a final untouched hold-out, (b) has DSR > 0.95 given an honest trial count (→ 11.12), (c) is stable across seeds and nearby settings, and (d) passes 3–6 months of paper trading with results inside the backtest's expected range (→ 31.52).

**Why it's good:** Most of the money lost in ML trading comes from these errors, not from choosing the wrong algorithm.

**Why it's bad / risks:** Passing every check still doesn't guarantee future profits; it only removes known ways of fooling yourself.

**Expert notes:** Bailey, Borwein, López de Prado & Zhu ("Pseudo-Mathematics and Financial Charlatanism", *Notices of the American Mathematical Society*, 2014) showed how quickly high in-sample Sharpe ratios arise from searching a handful of parameters. Commercial "AI gold bots" usually show none of the checks above (→ 16, 19.9).

**Evidence rating:** (A) that these traps inflate backtests; (A) that most retail ML trading systems fail live (consistent with the general evidence on retail outcomes, → 22.22).

**Related:** → 11.10 Overfitting · → 11.36 Red flags · → 19.9 Why bought bots fail · → 16 Scams, fraud & risks

---

## 31.38 — NLP, news sentiment & LLMs

**Level:** 🟠 Advanced

**What it is:** **Natural language processing (NLP)** turns text (news, central-bank statements, social media, reports) into numbers a strategy can use. Approaches, oldest to newest:
- **Dictionaries:** count positive/negative words. Loughran & McDonald ("When Is a Liability Not a Liability?", *Journal of Finance*, 2011) built finance-specific word lists because general dictionaries misread finance text ("liability", "tax" aren't negative there).
- **Classic ML:** bag-of-words or TF-IDF features into logistic regression.
- **Pre-trained transformers:** e.g. **FinBERT** (a BERT model fine-tuned on financial text; Araci, 2019).
- **Large language models (LLMs):** classify or summarise text via prompts; embeddings for similarity search.
- **Text-based indices:** the **Geopolitical Risk (GPR) index** (Caldara & Iacoviello, *American Economic Review*, 2022) and the **Economic Policy Uncertainty index** (Baker, Bloom & Davis, *Quarterly Journal of Economics*, 2016), both built by counting newspaper articles, both relevant to gold (→ 5.16).

**What it's used for:** Measuring sentiment, surprise and uncertainty; scoring Fed communications as hawkish/dovish; event detection.

**How to use it (gold):**
1. **Fed tone score:** for each FOMC statement and press conference transcript, score hawkishness (dictionary or LLM with a fixed prompt and model version), then compute the *change* versus the previous meeting.
2. Test: does the tone change predict gold's return over the next 1–5 days, beyond the rate decision and market-implied surprise (→ 5.11, 6.4)?
3. **Headline flow:** count gold-relevant geopolitical headlines per day as a feature; compare with the GPR index.
4. Rules: freeze the model version and prompt; store raw outputs; use only text timestamped before the decision; measure latency honestly.

**Why it's good:** Text contains information not yet in prices for slower-moving themes; Tetlock ("Giving Content to Investor Sentiment", *Journal of Finance*, 2007) found that pessimism in a *Wall Street Journal* column predicted short-term US market moves that later reversed.

**Why it's bad / risks:** **Speed:** for headline trading, professional news feeds and algorithms react in milliseconds; a retail trader reading the same headline is last (→ 18.22). **LLM look-ahead:** a model trained on data up to 2025 "knows" what happened in its training period, so backtests over that period are contaminated. LLM outputs vary with prompts and model updates, which makes reproducible backtests hard ⏳. Sentiment is often already priced in.

**Expert notes:** For retail, the realistic edge from NLP is **slow and structured**: regime context (rising geopolitical risk, Fed tone shifts) rather than reacting to headlines. Use LLMs to summarise and tag research faster (→ 19.32), not as a black-box signal generator.

**Evidence rating:** (A) that text-based indices carry economic information; (B) for slow sentiment signals; (C) for retail headline-reaction trading in gold.

**Related:** → 18.21 News sources · → 18.22 How to treat headlines · → 6.4 Surprises & "priced in" · → 19.32 Using AI/LLMs in bots

---

## 31.39 — Alternative data for gold

**Level:** 🟠 Advanced

**What it is:** **Alternative data** is anything beyond prices and standard economic releases. For gold, the useful sources are mostly physical-market and flow data:
- **ETF holdings** (daily tonnage for GLD, IAU and UK ETCs; → 9.11).
- **COT positioning** (→ 9.2–9.9).
- **Central-bank purchases** (IMF and WGC data, PBoC monthly reports; → 9.13, 9.14).
- **Trade flows:** Swiss customs exports by destination, Hong Kong–China flows, Indian imports (→ 9.26, 9.25).
- **Local premiums/discounts:** Shanghai premium, Indian discount (→ 9.24, 9.25).
- **COMEX inventories and deliveries** (→ 9.15, 9.16).
- **Options data:** GVZ, skew, put/call (→ 9.21, 9.23).
- **Search and attention:** Google Trends for "buy gold" (search volume has been linked to retail attention in stocks: Da, Engelberg & Gao, "In Search of Attention", *Journal of Finance*, 2011).
- **Retail sentiment:** broker client positioning (→ 9.27); retail coin sales from mints.
- **Text indices:** GPR, EPU (→ 31.38).

**What it's used for:** Features for models, regime context, and confirming or questioning price moves.

**How to use it:**
1. Build a point-in-time database: for each data point store the *release* timestamp, not just the reference date.
2. Transform into stationary features: changes, z-scores relative to the past year, percentiles.
3. Test each feature's predictive power at the horizon that matches its frequency (monthly data → monthly horizon), with Newey–West errors (→ 31.25).
4. Combine slowly-moving flow features into a regime score rather than trading each one directly (→ 9.29).

**Why it's good:** Gold is driven by physical and official-sector flows as well as macro; these data sources let you see the flows that macro models missed in 2022–2025 (→ 5.5, 5.14).

**Why it's bad / risks:** Many series are monthly, delayed and revised; history is short (Shanghai premium data, ETF data before 2004 doesn't exist). Flows are often *coincident* with price (ETF buying follows price rises) rather than predictive. Satellite and credit-card data, popular in equities, add little for gold.

**Expert notes:** Professionals' edge here is mostly **speed and coverage** of physical-market data (e.g. dealer networks, vault flows), which retail can't match. For retail, alternative data is most useful as context and risk filters. Section 9.30 lists common mistakes.

**Evidence rating:** (B) for positioning and flow data as context (→ 9.9 for the COT evidence); (C) for most alternative data as short-term timing signals.

**Related:** → 09 Positioning & flow data · → 9.29 Flow dashboard · → 18.17–18.20 Data sources · → 31.30 Feature engineering

---

## 31.40 — Mean-variance optimisation & its problems

**Level:** 🟠 Advanced

**What it is:** **Mean-variance optimisation (MVO)** (Markowitz, "Portfolio Selection", *Journal of Finance*, 1952) chooses portfolio weights that give the highest expected return for each level of risk. The set of best portfolios is the **efficient frontier**. The **tangency portfolio** (maximum Sharpe ratio) has weights proportional to Σ⁻¹(μ − r), where Σ is the covariance matrix and μ − r the expected excess returns.

**What it's used for:** Deciding how much gold to hold alongside stocks and bonds (→ 10.7), and how to weight strategies or markets in a systematic book.

**How to use it (gold data, monthly returns Jan 2005–Dec 2026, Yahoo adjusted closes, cash 2% assumed):**
1. Inputs: annual volatility SPY 14.8%, TLT 13.6%, GLD 17.4%; mean returns 11.0%, 3.9%, 10.7%; correlations SPY–TLT −0.08, SPY–GLD 0.09, TLT–GLD 0.22.
2. Full-sample tangency weights: **SPY 56%, TLT 10%, GLD 35%**.
3. **Instability:** using only 2005–2014: **39% / 43% / 18%**; using only 2015–2026: **89% / −61% / 71%** (a large *short* in bonds). Small changes in estimated returns swing weights wildly.
4. Adding silver and miners (2006–2026): the optimiser goes **70% gold, −19% GDX, −11% silver**: it shorts the assets that disappointed in-sample. This is "error maximisation" (Michaud, *Financial Analysts Journal*, 1989): MVO overweights assets whose returns were overestimated.
5. Practical fixes: (a) don't use historical means as expected returns; (b) **shrink** the covariance matrix (Ledoit & Wolf, 2004); (c) use **Black–Litterman** (Black & Litterman, *Financial Analysts Journal*, 1992), which starts from market-implied returns and blends in your views with stated confidence; (d) add constraints (no shorts, max weight); (e) use risk-based methods that ignore expected returns (→ 31.41, 31.42).

**Why it's good:** The right framework: it makes the trade-off between return, risk and correlation explicit, and it shows why a low-correlation asset like gold can improve a portfolio even with modest returns.

**Why it's bad / risks:** Extremely sensitive to expected-return inputs, which are the hardest thing to estimate. DeMiguel, Garlappi & Uppal ("Optimal Versus Naive Diversification", *Review of Financial Studies*, 2009) found that none of 14 optimisation models they tested consistently beat a simple **1/N equal-weight** portfolio out of sample.

**Expert notes:** Professionals rarely use raw MVO. They use risk-based weights, shrinkage, robust optimisation, or Black–Litterman, and they impose turnover penalties (→ 31.45). For a UK investor the inputs should be in **GBP** (→ 14.22), which changes gold's volatility and correlations.

**Evidence rating:** (A) as theory; (A) that naive MVO with historical means performs poorly out of sample.

**Related:** → 10.7 Portfolio gold allocation · → 31.41 Risk parity · → 31.42 HRP · → 12.19 Correlation & portfolio heat

---

## 31.41 — Risk parity & equal risk contribution

**Level:** 🟠 Advanced

**What it is:** **Risk parity** sets weights so that each asset (or strategy) contributes equally to portfolio risk, instead of equal *money*. Two versions:
- **Inverse volatility:** wᵢ ∝ 1 ÷ σᵢ. Ignores correlations.
- **Equal risk contribution (ERC)** (Maillard, Roncalli & Teiletche, *Journal of Portfolio Management*, 2010): each asset's risk contribution RCᵢ = wᵢ × (Σw)ᵢ ÷ σ_p is equal. Uses correlations.
Bridgewater's **All Weather** approach (from 1996) and Qian's work on risk parity (2005) popularised it; leverage is then used to reach a desired return.

**What it's used for:** Building diversified portfolios without forecasting returns; weighting a set of trading strategies.

**How to use it (gold data, same monthly data as 31.40):**
1. Inverse-volatility weights: **SPY 34%, TLT 37%, GLD 29%**.
2. ERC weights (iterative solution): **SPY 36%, TLT 37%, GLD 27%**, each contributing exactly one third of portfolio variance.
3. Compare with the unstable MVO weights in 31.40: risk-based weights barely change between sub-periods because volatilities and correlations are more stable than returns.
4. For a strategy book: weight a gold trend system, a gold/silver relative-value system and a volatility-selling system by ERC on their return streams, then scale the total to a volatility target (→ 31.22).
5. Python: solve with `scipy.optimize` or the `riskfolio-lib` / `PyPortfolioOpt` libraries ⏳.

**Why it's good:** No return forecasts needed; robust; naturally diversified; ensures gold doesn't dominate (or disappear from) a portfolio just because of its volatility.

**Why it's bad / risks:** Bonds get large weights because of low volatility, so the portfolio needs **leverage** to earn equity-like returns, and suffers when bonds and stocks fall together (as in 2022, when rising rates hit both). Correlations jump in crises. Ignoring expected returns means you hold assets with poor prospects.

**Expert notes:** Gold often earns a meaningful risk-parity weight because of its low correlation with equities. In a gold-focused retail book, the most useful application is **across your own strategies**: allocate equal risk to each, rather than equal money, so that one high-volatility system doesn't dominate.

**Evidence rating:** (B): good long-run risk-adjusted results in published backtests, but heavily dependent on the bond bull market of 1980–2020 and on leverage.

**Related:** → 31.40 Mean-variance · → 31.42 HRP · → 31.22 Volatility targeting · → 10.7 Portfolio gold allocation

---

## 31.42 — Hierarchical risk parity (HRP)

**Level:** 🔴 Expert

**What it is:** **HRP** (López de Prado, "Building Diversified Portfolios that Outperform Out of Sample", *Journal of Portfolio Management*, 2016) uses machine-learning clustering to allocate risk. It doesn't invert the covariance matrix, so it avoids MVO's instability. Steps:
1. **Tree clustering:** convert correlations into distances d = √(½(1 − ρ)) and cluster assets hierarchically (similar assets end up close together).
2. **Quasi-diagonalisation:** reorder the covariance matrix so similar assets are adjacent.
3. **Recursive bisection:** split the ordered list in two, allocate between the halves in inverse proportion to each half's variance, and repeat within each half.

**What it's used for:** Robust allocation across many correlated assets or strategies, especially when some are near-duplicates (gold, silver, miners).

**How to use it (gold data, monthly 2006–Nov 2026: SPY, TLT, GLD, GDX, silver):**
1. Correlations: GLD–GDX 0.83, GLD–silver 0.79, GDX–silver 0.72; SPY–TLT −0.08.
2. The tree orders the assets [SPY, TLT | silver, GLD, GDX]: the three metals form one cluster.
3. HRP weights: **SPY 38%, TLT 45%, GLD 10%, silver 5%, GDX 2%**. The precious-metals cluster gets about **17%** in total, because the three are treated as largely one risk.
4. Compare: inverse-volatility weights give the metals about 34% (GLD 23%, silver 6%, GDX 5%), and the MVO tangency went 70% gold with shorts in silver and GDX (→ 31.40).
5. Python: `PyPortfolioOpt` and `riskfolio-lib` include HRP ⏳; the original paper includes code.

**Why it's good:** Stable weights, no matrix inversion, handles near-duplicate assets sensibly, and intuitive (clusters get risk budgets).

**Why it's bad / risks:** Results depend on choices: linkage method (single, average, Ward), distance measure and how the list is bisected. The original paper's out-of-sample advantage was shown on simulated data; independent empirical comparisons give **mixed** results versus simpler inverse-volatility or ERC. With few assets, it adds little over inverse volatility.

**Expert notes:** Extensions include HERC (hierarchical equal risk contribution) and **nested clustered optimisation** (NCO, López de Prado, *Machine Learning for Asset Managers*, 2020). For a gold trader, the main lesson is conceptual: **gold, silver and miners are mostly one bet**; size them as a cluster (→ 12.19).

**Evidence rating:** (B): sound idea, mixed independent out-of-sample evidence.

**Related:** → 31.41 Risk parity · → 31.40 Mean-variance · → 12.19 Correlation & portfolio heat · → 31.53 López de Prado toolkit

---

## 31.43 — Sizing maths: Kelly, fractional Kelly & optimal f

**Level:** 🔴 Expert

**What it is:** Section 12.25 introduced the Kelly criterion for win/loss bets. The deeper versions:
- **Discrete Kelly** (Kelly, *Bell System Technical Journal*, 1956): f* = p − (1 − p) ÷ b, where p = win probability and b = average win ÷ average loss.
- **Continuous Kelly** for a position with excess return μ − r and volatility σ: **f* = (μ − r) ÷ σ²** (fraction of capital as notional exposure). Growth at f* = r + (μ − r)² ÷ (2σ²).
- **Multi-asset Kelly:** f* = Σ⁻¹(μ − r), the same form as the MVO tangency portfolio but at a specific leverage.
- **Fractional Kelly:** bet a fraction (often ¼ to ½) of f*. **Half Kelly gives about 75% of the maximum growth rate with half the volatility.**
- **Optimal f** (Ralph Vince, *Portfolio Management Formulas*, 1990): choose the fraction f of capital, measured relative to your **largest historical loss**, that maximises the terminal wealth relative (TWR) = Π(1 + f × tradeᵢ ÷ |largest loss|) over your trade history.

**What it's used for:** Understanding the upper limit of sensible risk, and why over-betting a positive-expectancy system can still lose money.

**How to use it:**
1. **Gold, continuous Kelly:** with hindsight figures (μ = 11.6%, r = 2%, σ = 18%), f* ≈ 2.96× leverage (→ 31.3). With a more modest forward-looking assumption (excess return 3%, volatility 20%): f* = 0.03 ÷ 0.04 = **0.75**; half Kelly = **0.375×** capital in gold notional.
2. **Optimal f example:** ten trades in units of the largest loss: +2, +3, −1, −1, +1.5, −1, −1, +2.5, −1, −1. Win rate 40%, average win 2.25, average loss 1, expectancy +0.3 per unit.
   - Maximising TWR gives **f ≈ 0.13** (TWR 1.20), which matches discrete Kelly: 0.4 − 0.6 ÷ 2.25 ≈ 0.133.
   - At f = 0.30, TWR = **0.91** (a loss despite positive expectancy); at f = 0.50, TWR = **0.31**.
3. Mechanical rule: compute Kelly from conservative (out-of-sample, cost-adjusted) estimates; cap actual risk at **¼–½ Kelly** and at your risk-per-trade limit (→ 12.4), whichever is smaller.

**Why it's good:** Gives a mathematically grounded ceiling on risk and shows the asymmetry: over-betting is far worse than under-betting.

**Why it's bad / risks:** Kelly assumes you know p, b, μ and σ exactly; estimation error pushes you over the optimum, where growth collapses. Full Kelly produces brutal drawdowns (roughly a 50% chance of halving your capital at some point, for continuous Kelly). Optimal f depends on a single "largest loss" that the future will exceed, and Vince himself warned of the drawdowns it implies.

**Expert notes:** Thorp (in MacLean, Thorp & Ziemba, eds., *The Kelly Capital Growth Investment Criterion*, 2011) gives the practitioner view: fractional Kelly with conservative inputs. For fat-tailed gold returns (→ 31.5), the effective Kelly fraction is lower than the normal-distribution formula suggests. Kelly also implies **reducing size after losses** (as capital falls), which helps survival.

**Evidence rating:** (A) as maths; (A) that full Kelly with estimated inputs is too aggressive for real trading.

**Related:** → 12.25 Kelly & fractional Kelly · → 31.3 Volatility drag · → 12.23 Risk of ruin · → 12.4 Risk per trade

---

## 31.44 — Transaction-cost & market-impact models

**Level:** 🟠 Advanced

**What it is:** A full cost model includes:
- **Explicit costs:** commission, exchange and clearing fees, financing (→ 11.16, 11.18).
- **Half-spread:** buying at the ask and selling at the bid costs half the spread each way.
- **Slippage/delay:** price movement between decision and execution (→ 11.17).
- **Market impact:** your own order pushes the price. The empirical **square-root law** says impact ≈ Y × σ_daily × √(Q ÷ V), where Q = your order size, V = daily volume and Y is a constant of order 1 (see Almgren, Thum, Hauptmann & Li, "Direct Estimation of Equity Market Impact", *Risk*, 2005; Bouchaud et al., *Trades, Quotes and Prices*, 2018).
- **Opportunity cost:** trades you didn't complete.

**What it's used for:** Realistic backtests; deciding trade frequency and size; comparing brokers and instruments (→ 04).

**How to use it:**
1. **Retail scale:** for 1–10 oz of gold, impact is negligible; costs are spread + commission + financing. Measure your *actual* average fill versus mid from your own trade log (→ 19.23) rather than trusting quoted spreads.
2. **Cost in Sharpe units:** cost per round trip ÷ annual volatility of the instrument. Example: round-trip cost 0.05% of notional, gold volatility 18% → 0.05 ÷ 18 ≈ **0.0028 Sharpe per round trip**. A strategy doing 100 round trips a year pays ≈ **0.28 Sharpe** in costs, more than many strategies earn.
3. Carver's **"speed limit"** rule of thumb (*Systematic Trading*): don't spend more than about a third of your expected pre-cost Sharpe on costs.
4. **Institutional scale (illustrative):** buying 500 GC contracts (50,000 oz) when the front month trades about 200,000 contracts a day ⏳, with daily volatility 1.7% and Y = 1: impact ≈ 1.7% × √(500 ÷ 200,000) = 1.7% × 0.05 ≈ **0.085%** ≈ **$3.2/oz** at $3,744, about **$160,000** in total.

**Why it's good:** Costs are the one part of performance you can predict and control. Many "edges" are smaller than realistic costs.

**Why it's bad / risks:** Cost models are averages; costs spike in news and thin markets (→ 8.15, 12.15). Backtests that use quoted spreads from quiet hours understate costs for strategies that trade at the open or on data.

**Expert notes:** Impact is partly **temporary** (reverts after you finish) and partly **permanent** (information you revealed). Large players split orders to manage it (→ 31.46, 8.31). For CFD and spread-bet traders, the broker's spread and **overnight financing** usually dominate everything else (→ 04, 22.25).

**Evidence rating:** (A) for the square-root law as an empirical regularity across markets; (A) that costs destroy most high-turnover retail strategies.

**Related:** → 11.16 Spread & commission · → 11.17 Slippage · → 22.25 Costs: the silent edge-killer · → 04 Brokers, platforms & trading costs (UK)

---

## 31.45 — Cost-aware trading: turnover, buffers & no-trade zones

**Level:** 🟠 Advanced

**What it is:** Techniques that reduce trading without destroying the signal:
- **Buffering / no-trade zone:** only trade when your current position is outside a band around the target position, then trade only to the edge of the band.
- **Partial adjustment:** move a fraction of the way towards the target each period. Gârleanu & Pedersen ("Dynamic Trading with Predictable Returns and Transaction Costs", *Journal of Finance*, 2013) showed that with costs, the optimal policy trades partially towards an "aim" portfolio that weights slow signals more than fast ones.
- **Signal smoothing:** an EMA on the forecast to reduce flip-flopping.
- **Minimum holding periods and rounding:** don't trade fractions that cost more than they gain.

**What it's used for:** Keeping volatility-targeted and multi-signal systems (→ 31.22, 31.26) from churning.

**How to use it (gold):**
1. Target position 4.0 oz; *average* position over time 3.5 oz; buffer = ±10% of the average position = ±0.35 oz (a convention Carver describes).
2. If the current position is between 3.65 and 4.35 oz, do nothing.
3. If the current position is 3.0 oz, buy up to the lower edge, **3.65 oz** (not all the way to 4.0).
4. Compare in the backtest: turnover, costs and net Sharpe with and without the buffer. Typically turnover falls a lot while gross performance drops a little.
5. For discretionary traders: don't adjust a position for small volatility changes; resize only when the risk changes by more than about 20% (→ 12.12).

**Why it's good:** Often the cheapest improvement available: less trading, same exposure, fewer errors.

**Why it's bad / risks:** Buffers delay entries and exits; too wide a buffer means tracking the signal poorly. Another parameter to set (set it once from cost logic, don't optimise it).

**Expert notes:** Professionals optimise net-of-cost performance directly, with turnover penalties in the optimiser. The general principle: **trade fast signals only when they're strong, and let slow signals do most of the work.** For gold CFDs with overnight financing, also compare the cost of holding versus re-entering.

**Evidence rating:** (A) that cost-aware execution improves net results (theory and practice); (B) for any specific buffer size.

**Related:** → 31.44 Cost models · → 31.22 Volatility targeting · → 12.12 Volatility targeting · → 11.16 Spread & commission

---

## 31.46 — Execution algorithms: TWAP, VWAP, POV & implementation shortfall

**Level:** 🟠 Advanced

**What it is:** Algorithms that split a large order into smaller pieces to reduce cost:
- **TWAP (time-weighted average price):** equal slices at regular intervals.
- **VWAP (volume-weighted average price):** slices in proportion to the market's typical volume profile through the day; benchmarked against the day's VWAP.
- **POV (percentage of volume):** trade a fixed share of actual market volume, e.g. 10%.
- **Implementation shortfall (IS) / arrival price:** minimise the difference between the decision price and the final average price, trading off impact (go slow) against price risk (go fast). **Almgren & Chriss** ("Optimal Execution of Portfolio Transactions", *Journal of Risk*, 2000) gave the classic solution: a front-loaded schedule whose urgency depends on risk aversion, volatility and impact.
- **Implementation shortfall measure** (Perold, *Journal of Portfolio Management*, 1988): paper-portfolio return minus actual return.

**What it's used for:** Institutions executing gold futures, ETF or bullion orders; any trader measuring execution quality.

**How to use it (gold):**
1. **TWAP example:** buy 20 GC lots over one hour → 1 lot roughly every 3 minutes, with randomised timing and size so others can't detect the pattern.
2. **VWAP:** gold volume clusters around the London open, the US data releases at 13:30 UK and the London–New York overlap up to the LBMA PM auction at 15:00 UK (→ 8.7, 8.8); a VWAP algorithm trades more in those windows.
3. **Implementation shortfall example:** decision price $3,744.0; you plan to buy 20 lots; 18 fill at an average of $3,745.2 and the price runs to $3,750 before the last 2 can fill, so you cancel them. Shortfall = 18 × 100 oz × $1.2 + 2 × 100 oz × $6.0 (missed move) = $2,160 + $1,200 = **$3,360**, plus commissions.
4. Retail: for 1–5 lots or small CFD trades, use limit orders in liquid hours and avoid market orders into data releases (→ 8.33). Measure your own shortfall in your trade log.

**Why it's good:** For large orders, good execution can save more than many strategies earn. Measuring shortfall reveals hidden costs.

**Why it's bad / risks:** Predictable algorithms are detected and front-run by others. VWAP benchmarks can be "beaten" while still losing to the arrival price. Slicing too slowly increases exposure to adverse moves.

**Expert notes:** Brokers' algo suites (e.g. at Interactive Brokers, → 19.12) offer TWAP/VWAP/arrival-price algorithms for futures and ETFs ⏳. The physical gold market's big trades often happen through the LBMA auctions or bilateral OTC deals (→ 8.31), which serve similar purposes.

**Evidence rating:** (A) that order splitting reduces impact for large orders; (C) that execution algorithms matter for typical retail sizes.

**Related:** → 8.31 How big players execute · → 8.33 Practical execution rules for retail · → 31.44 Cost models · → 19.22 The execution layer

---

## 31.47 — Market making basics

**Level:** 🔴 Expert

**What it is:** A **market maker** continuously quotes a bid and an ask, earning the spread from traders who need immediacy. Main risks:
- **Inventory risk:** holding a position while prices move.
- **Adverse selection:** trading with better-informed traders, who buy before prices rise. Classic models: **Glosten–Milgrom** (1985), where the spread compensates for informed traders, and **Kyle** (1985), where prices move by λ × order flow ("Kyle's lambda").
- **Inventory-based quoting:** **Avellaneda & Stoikov** ("High-frequency trading in a limit order book", *Quantitative Finance*, 2008) set a **reservation price** r = s − q × γ × σ² × (T − t) (s = mid price, q = inventory, γ = risk aversion, σ² = variance per unit time, T − t = time remaining), and quote around it. Long inventory → quotes skew lower to sell.

**What it's used for:** Understanding who is on the other side of your trades and why spreads widen in news (→ 8.16, 8.23).

**How to use it (illustration):**
1. Mid $3,744.00; the market maker quotes $3,743.90 / $3,744.10, earning $0.20/oz on each matched round trip.
2. If it is long q = 5 lots, with γ = 0.01 and σ²(T − t) = 4 ($²), reservation price = 3,744 − 5 × 0.01 × 4 = **$3,743.80**, so it shades both quotes down by 20 cents to attract buyers.
3. When US CPI is about to be released, adverse-selection risk soars, so spreads widen and depth thins (→ 06, 8.15).
4. **Retail reality:** with a CFD or spread-bet broker you are always a price *taker*; the broker (or its liquidity providers) is the market maker (→ 8.24). On exchanges, limit orders let you earn the spread passively, but you're at the back of a queue dominated by firms with microsecond technology, and your fills will be adversely selected: you get filled mostly when the price is about to go against you.

**Why it's good:** Explains spreads, liquidity, stop runs (→ 8.22) and why your limit orders fill when they do.

**Why it's bad / risks:** Retail "market making" (placing many limit orders around price) usually turns into a negative-skew strategy: small spread gains, big losses on trends. Grid bots are a crude version (→ 10.29).

**Expert notes:** Professional gold market making is done by bullion banks (OTC, → 22.3) and electronic market makers on COMEX (→ 22.10). Their edge is technology, inventory netting across many clients, rebates and information from order flow, none of which a retail account has.

**Evidence rating:** (A) as theory and as a description of market structure; (D) for retail traders profiting from "being the market maker" on CFDs.

**Related:** → 8.16 Bid, ask, spread & depth · → 8.24 CFD broker pricing · → 22.3 Bullion banks: market-making · → 27 Order flow, volume & auction market theory

---

## 31.48 — HFT, latency & co-location: the honest retail view

**Level:** 🟠 Advanced

**What it is:** **High-frequency trading (HFT)** uses very fast automated systems holding positions for milliseconds to minutes: market making, latency arbitrage (between related contracts or venues), and short-term order-flow prediction.
- **Latency:** the delay between an event and your reaction. HFTs measure it in microseconds or nanoseconds.
- **Co-location:** placing servers in the exchange's data centre. CME's main matching engine is in **Aurora, Illinois**; CME is moving its Globex platform to a private **Google Cloud** region with a new Aurora co-location facility, which CME said in October 2026 was targeted for client testing in mid-2027 ⏳.
- **Microwave and millimetre-wave links** carry price data between Chicago and New Jersey faster than fibre.
- Budish, Cramton & Shim ("The High-Frequency Trading Arms Race", *Quarterly Journal of Economics*, 2015) argued continuous limit-order books create a costly speed race and proposed frequent batch auctions.

**What it's used for:** Understanding the speed hierarchy in gold markets and what that means for your strategy choice.

**How to use it (honest retail view):**
1. Any strategy whose edge depends on reacting within **less than a second or so** (news spikes, arbitrage between XAU/USD and GC, scalping a few ticks) is HFT territory; you will be last in line.
2. A **VPS** near your broker's servers (many FX/CFD brokers host in Equinix **LD4** in Slough or **NY4** in Secaucus ⏳) reduces latency to about a millisecond and improves *reliability* for automated systems (→ 18.30, 8.26). It does not make you an HFT.
3. CFD brokers may use **last look** and requotes (→ 8.25); some prohibit latency arbitrage against their prices in their terms.
4. Choose holding periods of hours to weeks, where your latency disadvantage hardly matters, and where costs are a small share of expected moves (→ 31.44).

**Why it's good:** Knowing the hierarchy saves you from investing in strategies that can't work at retail speed.

**Why it's bad / risks:** Marketing for "HFT bots" and "low-latency EAs" targets retail traders; most are scams or mislabelled scalpers (→ 16, 19.9). "Latency arbitrage" EAs that exploit slow broker feeds usually get accounts closed and profits cancelled.

**Expert notes:** HFTs provide much of the displayed liquidity in COMEX gold futures and tighten spreads in normal times, but liquidity can vanish in stress (→ 8.27). Their profits come from scale (millions of trades) and tiny margins; this is an industrial business, not a strategy (→ 22.18).

**Evidence rating:** (A) that HFT speed advantages are decisive at sub-second horizons; (D) for retail "HFT" products.

**Related:** → 8.26 Latency, platforms & VPS · → 22.10 HFT & electronic market makers · → 22.18 Speed edges · → 19.31 Hosting & operations

---

## 31.49 — Research workflow & code architecture

**Level:** 🟠 Advanced

**What it is:** How professional quant teams organise research and code so that results are reproducible, honest and deployable. (Section 19.18 covers live-bot architecture; this topic covers research.)

**What it's used for:** Avoiding the "notebook graveyard": dozens of half-finished, untraceable backtests that can't be reproduced or trusted.

**How to use it:**
1. **Workflow stages:** hypothesis (written down with expected sign and economic reason, → 11.2) → data (point-in-time, versioned) → features → signal → position sizing → cost model → evaluation (with trial count) → paper trading → small live → full live.
2. **Pre-registration:** before testing, write the rules, parameters to try, data period, hold-out period and the pass/fail criteria (e.g. DSR > 0.95, net Sharpe > 0.4, max drawdown < 25%).
3. **Trial log:** record every backtest run (date, code version, parameters, result). This is the honest "N" for multiple-testing corrections (→ 31.51).
4. **Code layout (example):**
   - `data/` raw and cleaned data with checksums; never overwrite raw files.
   - `features/` pure functions: input data up to t → features at t.
   - `signals/` forecasts from features.
   - `portfolio/` sizing, volatility targeting, buffers.
   - `costs/` broker- and instrument-specific cost models.
   - `backtest/` an engine that calls the same `signals` and `portfolio` code as live trading.
   - `tests/` unit tests (e.g. features don't change when future data is appended), and regression tests on known results.
   - `config/` parameters in files, not hard-coded.
5. **Vectorised vs event-driven:** vectorised backtests (pandas/numpy, vectorbt) are fast for research; event-driven engines (bar-by-bar, like live trading) are slower but catch timing and fill errors. Prototype vectorised, confirm event-driven (→ 11.29, 11.30).
6. Use version control (git), fixed random seeds, and environment files so results can be reproduced months later.

**Why it's good:** The same code in research and live trading eliminates a major source of live-vs-backtest gaps. A trial log makes your statistics honest.

**Why it's bad / risks:** Takes discipline and time; it feels slower than hacking in a notebook. Over-engineering before you have an idea worth testing is its own trap.

**Expert notes:** Top firms separate researchers from the hold-out data (someone else runs the final test). A solo trader can mimic this by locking the hold-out period in a separate file and only running it once per idea. Keep a research diary: ideas that failed are valuable and stop you re-testing them.

**Evidence rating:** (A) as engineering best practice; it directly reduces documented causes of backtest overfitting.

**Related:** → 19.18 Architecture of a safe bot · → 19.30 The testing pipeline · → 11.29 Python & pandas · → 11.15 Three-period gate method

---

## 31.50 — The statistics of a Sharpe ratio

**Level:** 🔴 Expert

**What it is:** A Sharpe ratio estimated from data has **sampling error**. Key results:
- **Standard error** (Lo, "The Statistics of Sharpe Ratios", *Financial Analysts Journal*, 2002, for independent normal returns): SE(SR) ≈ √((1 + ½SR²) ÷ T), with SR and T in the *same* period units (e.g. monthly SR and number of months).
- **Non-normal returns** (Mertens, 2002): SE ≈ √((1 − γ₃ × SR + (γ₄ − 1) ÷ 4 × SR²) ÷ T), where γ₃ = skew and γ₄ = kurtosis. Negative skew and fat tails *increase* the error.
- **Annualising with autocorrelation:** multiplying by √12 or √252 is only correct for independent returns. Positively autocorrelated returns (smoothed or illiquid strategies) have *lower* true annual Sharpe; Lo gives the correction.
- **Minimum track record length (MinTRL)** (Bailey & López de Prado, "The Sharpe Ratio Efficient Frontier", *Journal of Risk*, 2012): how long a record you need to be confident the true Sharpe exceeds a threshold.

**What it's used for:** Knowing whether your Sharpe ratio means anything, and how long you need to trade before you can tell.

**How to use it (gold data):**
1. Gold TSMOM (→ 31.23): annual SR 0.63 over 299 months → monthly SR = 0.63 ÷ √12 ≈ 0.182.
2. SE (monthly) = √((1 + 0.5 × 0.182²) ÷ 299) ≈ 0.058 → annualised ≈ 0.20.
3. 95% interval ≈ 0.63 ± 1.96 × 0.20 = **0.23 to 1.03**. The bootstrap gave 0.21–1.07 (→ 31.51): consistent.
4. **MinTRL** to show SR > 0 at 95% confidence (one-sided z = 1.645) for a strategy with true annual SR 0.5 and normal returns, in months: n ≈ 1 + (1 + ½ × 0.144²) × (1.645 ÷ 0.144)² ≈ 1 + 1.01 × 130 ≈ **132 months (11 years)**.
5. Rule: until your track record is longer than MinTRL, treat your Sharpe as unproven. With a typical retail track record, only a Sharpe above roughly **1.7 (one year)** or **1.2 (two years)** is distinguishable from zero at this level, and such Sharpes are rare and often a sign of hidden tail risk.

**Why it's good:** A powerful antidote to overconfidence after a good year.

**Why it's bad / risks:** These formulas assume stable returns; regime changes make track records even less informative. Many reported Sharpe ratios are inflated by smoothing, short samples and selection.

**Expert notes:** The **Probabilistic Sharpe Ratio** and **Deflated Sharpe Ratio** (→ 11.12) extend these ideas to account for skew, kurtosis and the number of trials. Harvey & Liu ("Backtesting", *Journal of Portfolio Management*, 2015) propose "haircut" Sharpe ratios that adjust for multiple testing.

**Evidence rating:** (A): standard statistical results.

**Related:** → 11.21 Sharpe, Sortino, Calmar · → 11.12 Deflated Sharpe & PBO · → 22.26 How long to prove an edge · → 31.51 Bootstrap

---

## 31.51 — Time-series bootstrap, synthetic data & a multiple-testing workflow

**Level:** 🔴 Expert

**What it is:** Section 11.25 introduced Monte Carlo and bootstrapping of trades. For time series, the ordinary bootstrap (resampling individual days) destroys volatility clustering and autocorrelation. Better tools:
- **Block bootstrap** (Künsch, 1989): resample blocks of consecutive returns.
- **Stationary bootstrap** (Politis & Romano, *Journal of the American Statistical Association*, 1994): random block lengths, average length chosen by a rule (e.g. Politis & White, 2004).
- **Synthetic data:** simulate thousands of price paths from a fitted model (e.g. GARCH-t, → 31.20, or a regime model, → 31.18) and test your strategy on them; also **permutation tests**: shuffle the signal's timing to see how often random timing does as well.
- **Multiple-testing tools:** False discovery rate (Benjamini & Hochberg, 1995), White's Reality Check (2000), Hansen's SPA test (2005), Romano–Wolf stepdown (→ 11.11), and the DSR and PBO (→ 11.12).

**What it's used for:** Confidence intervals that respect market structure, robustness tests on paths that didn't happen, and an honest verdict after many trials.

**How to use it (gold data and workflow):**
1. **Stationary bootstrap** of gold TSMOM monthly returns (mean block 6 months, 2,000 resamples, Python `arch.bootstrap`): 95% interval for the Sharpe **0.21–1.07**.
2. **Synthetic test:** fit GARCH-t to gold, simulate 1,000 paths of 25 years *with zero drift*, run your strategy on each. If your real Sharpe sits inside the middle of the simulated distribution, your edge may be just volatility patterns plus luck.
3. **Workflow after a search:**
   a. Log all N configurations tried (→ 31.49).
   b. Apply Benjamini–Hochberg at 10% FDR to screen; keep survivors.
   c. Run the SPA or Reality Check on survivors versus buy-and-hold gold.
   d. Compute the DSR for the chosen configuration using N and the variance of Sharpe across trials (→ 11.12 worked example).
   e. Estimate PBO with CSCV or CPCV (→ 31.34).
   f. Only if all pass, run the untouched hold-out once.

**Why it's good:** Gives realistic uncertainty and a structured, defensible go/no-go process.

**Why it's bad / risks:** Block length and simulation model are choices that change results. Synthetic data only contains the features your model puts in: a GARCH simulation has no 2026-style regime shift unless you add one. All these tests depend on an honest trial count.

**Expert notes:** Python: `arch` (bootstrap, SPA), `statsmodels` (multiple-testing corrections) ⏳. When in doubt, the simplest robust check is still: does the strategy work on a different but related market (silver, platinum) and in a period you never looked at?

**Evidence rating:** (A) as statistical methods.

**Related:** → 11.25 Monte Carlo & bootstrap · → 11.11 Multiple testing · → 11.12 DSR & PBO · → 31.50 Sharpe statistics

---

## 31.52 — Live vs backtest decay

**Level:** 🟠 Advanced

**What it is:** The almost universal fall in performance between research results and live trading. Main causes: overfitting and selection; costs, slippage and fills worse than modelled; implementation errors; regime change; and **crowding** (others trading the same idea).

**What it's used for:** Setting realistic expectations, sizing new strategies, and deciding when to stop trading one.

**What the evidence says:**
- **McLean & Pontiff** ("Does Academic Research Destroy Stock Return Predictability?", *Journal of Finance*, 2016) studied 97 published US stock-return predictors. Their abstract reports returns about **26% lower out of sample** and **58% lower after publication**, consistent with both data mining and investors trading on published research.
- **Suhonen, Lennkh & Perez** ("Quantifying Backtest Overfitting in Alternative Beta Strategies", *Journal of Portfolio Management*, 2017) studied about 215 bank-sold "alternative beta" strategies and found a median Sharpe ratio of about **1.2 in backtests vs 0.3 live**, a median deterioration of about **73%**, with bigger falls for more complex strategies (as reported by secondary summaries; check the paper).
- **Wiecki, Campbell, Lent & Stauth** ("All that Glitters Is Not Gold", Quantopian working paper, 2016) found that backtest Sharpe ratios of 888 user algorithms explained only about **1–2.5%** of the variation in out-of-sample Sharpe; more backtesting was associated with a bigger gap.

**How to use it:**
1. **Haircut:** assume a live Sharpe of at most **half** your best honest backtest Sharpe (more for complex or ML strategies).
2. **Expected range:** from your backtest, compute the distribution of 3-, 6- and 12-month returns (via bootstrap, → 31.51). Live results should fall inside the middle 90%.
3. **Kill rules (set in advance):** stop or halve size if live drawdown exceeds 1.5× the backtest's maximum drawdown, if a CUSUM alarm fires (→ 31.19), or if 12-month live performance is below the backtest's 5th percentile.
4. **Reconciliation:** compare each live trade with what the backtest would have done on the same day. Differences reveal fill, timing or code errors (→ 19.25).

**Why it's good:** Prevents both over-sizing new strategies and abandoning good ones after normal bad luck.

**Why it's bad / risks:** Kill rules can stop a strategy at the bottom of a normal drawdown; no rule can perfectly separate bad luck from a broken edge in a short period (→ 31.50).

**Expert notes:** Edge decay is fastest for simple, popular, high-capacity ideas and for anything sold as a product (→ 22.28). Gold trend following has been widely known for decades and still works modestly in diversified portfolios, suggesting risk-premium and behavioural edges decay more slowly than pure "pattern" edges.

**Evidence rating:** (A) that live results are typically much worse than backtests.

**Related:** → 22.28 Edge decay · → 11.34 Live small-size validation · → 31.19 Change-point detection · → 13 Trading psychology & discipline

---

## 31.53 — The López de Prado toolkit: a map

**Level:** 🔴 Expert

**What it is:** Marcos López de Prado's books (*Advances in Financial Machine Learning*, 2018; *Machine Learning for Asset Managers*, 2020; *Causal Factor Investing*, 2023) and papers form the most influential practical framework for ML in finance. This topic maps the toolkit to the topics in this vault.

**What it's used for:** A checklist of tools, what each fixes, and where it's covered.

**How to use it (the map):**
| Problem | Tool | Vault topic |
|---|---|---|
| Time bars sample unevenly | Tick/volume/dollar/imbalance bars; CUSUM event filter | 31.29 |
| Stationarity vs memory | Fractional differentiation | 31.10 |
| Path-blind labels | Triple-barrier labelling | 31.31 |
| Separating side from size | Meta-labelling; bet sizing from probabilities | 31.32 |
| Overlapping labels | Uniqueness weights; sequential bootstrap | 31.33 |
| Leaky cross-validation | Purging, embargo, CPCV | 31.34 |
| Which features matter | MDI, MDA, SFI, clustered importance | 31.36 |
| Unstable portfolio weights | HRP, NCO, covariance denoising (random matrix theory) | 31.42 |
| Bubbles and breaks | CUSUM tests, SADF | 31.19 |
| Order-flow toxicity | VPIN (Easley, López de Prado & O'Hara, 2012) | 27 Order flow |
| Luck vs skill | PSR, DSR, MinTRL, PBO/CSCV | 11.12, 31.50, 31.51 |
| Correlation ≠ causation | Causal graphs for factor research | 31.25 |
1. Read *AFML* chapters 2–8 and 11–14 first; they cover the most practical tools.
2. Implement each tool yourself on gold data before using a library, so you understand its assumptions.
3. Apply the "backtest last" philosophy: features and economic reasoning first, backtest as a final check.

**Why it's good:** Directly attacks the main reasons ML backtests fail; widely adopted vocabulary in the industry.

**Why it's bad / risks:** Some tools are contested or have mixed independent evidence: VPIN's ability to predict the 2010 Flash Crash was challenged (Andersen & Bondarenko, *Journal of Financial Markets*, 2014); HRP's advantage is mixed in independent tests (→ 31.42). The toolkit fixes research *process*; it doesn't supply an edge. Using the vocabulary doesn't make a strategy sound.

**Expert notes:** The commercial `mlfinlab` library (Hudson & Thames) implemented many of these tools; its licensing and availability have changed over time ⏳, and several open-source re-implementations exist. Check any implementation against the book's formulas.

**Evidence rating:** (A) for purging/embargo and the statistics of overfitting; (B) for meta-labelling and HRP; (C) for alternative bars and fractional differentiation as profit drivers.

**Related:** → 11.12 DSR & PBO · → 31.28 ML overview · → 31.37 Overfitting traps · → 31.54 Books & papers

---

## 31.54 — Recommended books & papers

**Level:** 🔵 Beginner (to read) → 🔴 Expert (to master)

**What it is:** A reading path for quant and algorithmic trading, from accessible to advanced. Editions and years as I understand them; check for newer editions ⏳.

**What it's used for:** Self-study after this vault.

**How to use it (suggested order):**
1. **Start (practical, retail-friendly):**
   - Ernest Chan, *Quantitative Trading* (2008; 2nd ed. 2021), then *Algorithmic Trading* (2013) (mean reversion, Kalman filters, half-life) and *Machine Trading* (2017).
   - Robert Carver, *Systematic Trading* (2015), *Leveraged Trading* (2019), *Advanced Futures Trading Strategies* (2023): forecast scaling, volatility targeting, costs, from an ex-AHL portfolio manager.
   - Andreas Clenow, *Following the Trend* (2013): diversified trend following.
   - David Aronson, *Evidence-Based Technical Analysis* (2006): data-mining bias for technical traders.
2. **Core theory:**
   - Grinold & Kahn, *Active Portfolio Management* (2nd ed., 1999).
   - Antti Ilmanen, *Expected Returns* (2011).
   - Ruey Tsay, *Analysis of Financial Time Series* (3rd ed., 2010); James Hamilton, *Time Series Analysis* (1994).
   - Larry Harris, *Trading and Exchanges* (2003): market microstructure.
3. **Advanced:**
   - Marcos López de Prado, *Advances in Financial Machine Learning* (2018), *Machine Learning for Asset Managers* (2020).
   - Bouchaud, Bonart, Donier & Gould, *Trades, Quotes and Prices* (2018): impact and order books.
   - Cartea, Jaimungal & Penalva, *Algorithmic and High-Frequency Trading* (2015): market making and execution maths.
   - Michael Isichenko, *Quantitative Portfolio Management* (2021).
   - Stefan Jansen, *Machine Learning for Algorithmic Trading* (2nd ed., 2020): Python code.
   - MacLean, Thorp & Ziemba (eds.), *The Kelly Capital Growth Investment Criterion* (2011).
4. **Key papers (all cited in this section):** Markowitz (1952); Kelly (1956); Engle (1982); Bollerslev (1986); Engle & Granger (1987); Lo & MacKinlay (1988); Hamilton (1989); Grinold (1989); Black & Litterman (1992); Almgren & Chriss (2000); Lo (2002); Gatev, Goetzmann & Rouwenhorst (2006); Avellaneda & Stoikov (2008); DeMiguel, Garlappi & Uppal (2009); Moskowitz, Ooi & Pedersen (2012); Asness, Moskowitz & Pedersen (2013); Bailey & López de Prado (2014, DSR); Harvey, Liu & Zhu (2016); McLean & Pontiff (2016); López de Prado (2016, HRP); Hurst, Ooi & Pedersen (2017); Moreira & Muir (2017); Bailey, Borwein, López de Prado & Zhu (2017, PBO); Koijen, Moskowitz, Pedersen & Vrugt (2018); Gu, Kelly & Xiu (2020). Gold-specific: Baur & Lucey ("Is Gold a Hedge or a Safe Haven?", *Financial Review*, 2010); Erb & Harvey ("The Golden Dilemma", *Financial Analysts Journal*, 2013); Baur (2012, asymmetric gold volatility).
5. **Free sources:** SSRN and arXiv (q-fin) for papers; the AQR and Man Group research libraries; the NYU V-Lab for volatility models ⏳.

**Why it's good:** These are the sources professionals actually learn from; reading the original papers protects you from distorted summaries on social media.

**Why it's bad / risks:** Reading isn't doing: implement each idea on gold data with honest tests. Some books are dense; academic results are often on equities and may not carry over to a single commodity.

**Expert notes:** A practical plan: Chan → Carver → Section 11 and this section → *AFML* chapters 2–8 → replicate Moskowitz, Ooi & Pedersen on a few futures including gold → build your own research pipeline (→ 31.49). Beware of course sellers who repackage these ideas with invented performance claims (→ 16, 22.12).

**Evidence rating:** N/A (reading list); the cited papers are peer-reviewed unless marked as working papers.

**Related:** → 11 Backtesting & quantitative research · → 31.53 López de Prado toolkit · → 22.12 Signal & course sellers · → 28 Named strategies & famous trading methods
