# 11 — Backtesting & Quantitative Research

> How to find out, honestly, whether a gold trading idea has ever worked and is likely to keep working, before you risk real money. This section covers the whole research pipeline: starting from a hypothesis, getting and cleaning gold data (spot, futures, CFD feeds), the biases that make almost every amateur backtest too optimistic, out-of-sample and walk-forward testing, realistic costs and fills, the metrics that matter, statistical significance, Monte Carlo, regime analysis, the main tools and their traps, and a full worked example.
> **Not financial advice.** A good backtest is a necessary but not sufficient condition for a profitable strategy; most strategies that look good in testing make less, or lose, when traded live. The most dangerous backtest is the one you *want* to believe.

**Contents**
11.1 What a backtest can and can't tell you · 11.2 Hypothesis first · 11.3 Gold data: spot vs futures vs broker CFD feeds · 11.4 Data sources for gold · 11.5 Continuous futures & back-adjustment · 11.6 Timezones, daily bars, sessions & gaps · 11.7 Data cleaning & quality checks · 11.8 Look-ahead bias · 11.9 Survivorship & selection bias · 11.10 Data snooping & overfitting · 11.11 Multiple testing: Bonferroni, t > 3, White's reality check · 11.12 The deflated Sharpe ratio & probability of backtest overfitting · 11.13 In-sample / out-of-sample splits · 11.14 Walk-forward analysis · 11.15 The three-period gate method (train / check / final) · 11.16 Realistic costs: spread & commission · 11.17 Slippage · 11.18 Financing & holding costs · 11.19 Fill assumptions · 11.20 Return metrics: CAGR, volatility & volatility drag · 11.21 Risk-adjusted metrics: Sharpe, Sortino, Calmar · 11.22 Drawdown metrics · 11.23 Trade metrics: expectancy, profit factor, win rate vs payoff · 11.24 Sample size & statistical significance · 11.25 Monte Carlo & bootstrap · 11.26 Regime analysis · 11.27 Parameter robustness & heatmaps · 11.28 Benchmarking against buy-and-hold gold · 11.29 Tools: Python & pandas (DIY) · 11.30 Tools: vectorbt, backtrader, backtesting.py & others · 11.31 Tools: TradingView strategy tester · 11.32 Tools: MetaTrader 5 strategy tester · 11.33 Paper trading · 11.34 Live small-size validation · 11.35 Worked example: a full honest test · 11.36 Red flags & the final checklist

---

## 11.1 — What a backtest can and can't tell you

**Level:** 🟢 Zero

**What it is:** A **backtest** applies a strategy's exact rules to historical price data to see how it *would have* performed. **Quantitative research** ("quant") is the wider discipline of using data and statistics to form, test and reject trading ideas.

**What it's used for:** Killing bad ideas cheaply. A backtest is mainly a *filter*: if a strategy didn't work in the past with realistic costs, it almost certainly won't work in the future. If it did work, that's only the start of the evidence.

**How to use it:**
1. Treat every backtest as an attempt to *disprove* your idea, not to confirm it.
2. Ask four questions of any result: Were the rules fixed *before* seeing the data? Were costs and fills realistic? Was it tested on data not used to design it? Is the sample big enough to rule out luck?
3. **Example:** a 50/200-day moving-average rule on gold shows +12% a year from 2019 to early 2026. Before celebrating, compare with simply holding gold over the same period (which also rose strongly), add costs, check other periods (e.g. 2011–2015 and the second half of 2026), and test neighbouring parameter values.

**Why it's good:** It is far cheaper to lose money in a simulation than in a live account. It forces you to write precise rules.

**Why it's bad / risks:** A backtest can't capture your emotions, broker outages, future regime changes, or the fact that you tested 50 versions and kept the best. A beautiful equity curve is the easiest thing in trading to manufacture.

**Expert notes:** Professional quant researchers expect live performance well below backtested performance; part of this is overfitting and part is real-world friction. Marcos López de Prado (a well-known quant researcher) argues that a backtest is not a research tool for *finding* strategies; you should find them through economic reasoning and use the backtest only to check them.

**Related:** → 11.2 Hypothesis first · → 11.10 Overfitting · → 10.1 Defining an edge · → 22 Edges & realistic expectations

---

## 11.2 — Hypothesis first

**Level:** 🔵 Beginner

**What it is:** Writing down *why* a strategy should work, and what you expect to see, *before* running any test. A **hypothesis** is a testable claim with an economic or behavioural reason behind it.

**What it's used for:** Protecting you from data mining, the process of trying random rules until one happens to fit past data.

**How to use it:**
1. **State the mechanism:** "Gold trends over 1–12 months because investors and central banks adjust holdings slowly to macro shocks (see 10.8)."
2. **State the prediction:** "A long/short 12-month time-series momentum rule on gold should have a positive excess return and a Sharpe ratio above 0.3 after costs, across most decades."
3. **State what would falsify it:** "If the net Sharpe is below 0.2 or negative in two of the three test periods, I reject it."
4. **Fix the rules and parameters** before testing, or limit yourself to a small, pre-declared grid (e.g. 3–5 look-backs).
5. **Log every test you run**, including failures, in a research journal. This number of trials matters later (→ 11.12).

**Why it's good:** Strategies with a sound reason are far more likely to keep working. It also limits how many trials you run.

**Why it's bad / risks:** A story can be invented for anything after the fact ("gold rises on Tuesdays because of Asian settlement flows"). The hypothesis must come *first*.

**Expert notes:** Some academic journals now encourage **pre-registration** of tests, as in medicine. You can do the same: email yourself the hypothesis and test plan with a timestamp before you touch the data.

**Related:** → 11.1 What a backtest can tell you · → 11.15 Three-period gate method · → 10.2 Strategy vs setup vs system

---

## 11.3 — Gold data: spot vs futures vs broker CFD feeds

**Level:** 🟡 Intermediate

**What it is:** There is no single "gold price". The main series are:
- **Spot (XAU/USD):** the over-the-counter (OTC, bank-to-bank) price for gold delivered in London, quoted 24 hours a day on weekdays. There's **no central volume figure**, since it's not exchange-traded.
- **Benchmarks:** the **LBMA Gold Price** set twice daily (10:30 and 15:00 London). Clean, official, long history, but only two prints a day.
- **COMEX gold futures (GC, 100 oz; MGC, 10 oz; 1OZ, 1 oz):** exchange-traded with real volume and open interest, but each contract expires, so you need a continuous series (→ 11.5).
- **Broker CFD/spread-bet feeds:** your broker's own bid/ask quotes, derived from the above plus their spread and adjustments.

**What it's used for:** Choosing the right data for the strategy and instrument you will actually trade.

**How to use it:**
1. **Test on what you'll trade, cross-check on something independent.** Trading a spot CFD intraday? Use spot or broker tick data. Trading futures? Use back-adjusted futures.
2. Know which side of the quote the data shows. MetaTrader charts are usually **bid** prices; buys fill at the **ask**. Mid-price data understates costs by half a spread per side.
3. Know the daily close definition: spot/FX convention is 17:00 New York; COMEX settlement is around 13:30 New York; the LBMA PM price is 15:00 London. A "daily close" strategy can differ materially depending on which you use.
4. **Example:** in March 2020, COMEX futures traded at times tens of dollars above London spot (the "EFP" spread, the price for exchanging futures for physical, blew out to roughly $50–70 at points) because of logistical and liquidity stress. A strategy tested on futures would have seen different prices from one tested on spot during that week.

**Why it's good:** Matching data to instrument avoids nasty surprises when backtest and live results diverge.

**Why it's bad / risks:** Broker feeds differ from each other (different spreads, weekend handling, Sunday candles), and their history is often short and occasionally contains bad ticks.

**Expert notes:** Futures returns ≈ spot returns minus carry (interest rate minus lease rate, → 10.21). A back-adjusted futures backtest therefore shows an *excess* return over cash; a spot backtest includes the full price move but you must add financing costs separately if you use CFDs.

**Related:** → 11.4 Data sources · → 11.5 Continuous futures · → 03 Ways to own & trade gold · → 02 How the gold market works

---

## 11.4 — Data sources for gold

**Level:** 🔵 Beginner

**What it is:** Where to get historical gold prices, from free to professional. ⏳ Availability, licensing and pricing change often; check each source as of when you use it (this list reflects December 2026).

**What it's used for:** Picking data good enough for the question you're asking. Free data is fine for daily long-term studies; intraday strategies need tick or 1-minute data with spreads.

**How to use it (by type):**
1. **Benchmark prices (daily):** the LBMA website publishes LBMA Gold Price history (with licensing terms for commercial use); the **World Gold Council's Goldhub** offers daily gold prices in many currencies, including GBP (free registration). The St. Louis Fed's FRED database has carried LBMA-based series in the past, but some have been withdrawn or restricted for licensing reasons ⏳; check before relying on them.
2. **Free futures/spot daily data:** Yahoo Finance (e.g. the GC=F front-month continuous series; *not* back-adjusted, occasional errors), Stooq, and chart platforms like TradingView. Fine for exploration; always cross-check.
3. **Free intraday/tick spot data:** Dukascopy (a Swiss bank/broker) publishes historical tick data with bid/ask for XAU/USD; your broker's MetaTrader history (often limited depth; varies by broker).
4. **Paid futures data:** CME DataMine (official exchange data), Databento, Norgate, CSI Data, Barchart, Portara and similar vendors offer clean, continuous and back-adjusted futures series. Older free community continuous-futures datasets (e.g. Quandl's "CHRIS") have been discontinued ⏳.
5. **Context data:** CFTC Commitments of Traders (weekly positioning, → Section 09), FRED for interest rates, real yields and the dollar index, World Gold Council for central-bank and ETF flows (→ Section 18).
6. **Always save the raw file and note the source, download date and any adjustments** so you can reproduce the test.

**Why it's good:** Free daily data is enough for most medium-term gold research.

**Why it's bad / risks:** Free data has gaps, spikes and silent changes (vendors revise history). Different sources give different "closes". Intraday data without spreads makes short-term strategies look far better than they are.

**Expert notes:** Before trusting any dataset, compare it with a second source day by day and investigate differences above a threshold (say 0.5%). Professionals pay for data mostly for *reliability and documentation*, not secret information.

**Related:** → 11.3 Spot vs futures vs CFD feeds · → 11.7 Data cleaning · → 18 Tools, data & APIs

---

## 11.5 — Continuous futures & back-adjustment

**Level:** 🟠 Advanced

**What it is:** Gold futures expire. COMEX gold's most active contract months are February, April, June, August, October and December. To test over years you must **stitch** contracts into one **continuous series**. Because the next contract usually trades higher than the expiring one (contango, → 10.21), stitching creates artificial **jumps** at each roll. **Back-adjustment** removes those jumps by shifting the older history.

**What it's used for:** Producing a price series whose day-to-day changes equal the profit and loss of actually holding and rolling the futures.

**How to use it:**
1. **Choose a roll rule:** roll on a fixed number of days before first notice day, or when the next contract's volume/open interest overtakes the current one. Use the same rule you'd use live.
2. **Choose the adjustment method:**
   - **Difference (additive, "Panama") adjustment:** add the roll gap to all earlier prices. Preserves dollar moves; distorts percentage returns and can even produce negative prices far back in some commodities.
   - **Ratio (multiplicative) adjustment:** multiply earlier prices by the ratio of the two contracts. Preserves percentage returns; distorts dollar levels.
   - **Unadjusted:** keeps real historical price levels but contains fake jumps. Use only for level-based work (e.g. "round-number" studies), never for P&L.
3. **Worked example:** you roll from December at $3,750 to February at $3,775. An unadjusted series jumps +$25 (+0.67%) overnight, a profit you never earned. Six rolls a year at a similar gap would add about 4% a year of fictitious return to a long strategy.
4. For percentage-based indicators and P&L, prefer **ratio adjustment**; for ATR-in-dollars stops, difference adjustment keeps recent dollar values accurate.
5. Add interest earned on cash collateral separately if you want a *total* return comparison with spot gold.

**Why it's good:** Correct stitching is essential for any futures backtest; mistakes here create or destroy returns out of nothing.

**Why it's bad / risks:** Back-adjusted price *levels* are fictional in the past (old prices no longer match what traded), so strategies using absolute levels (e.g. "buy above $2,000") break.

**Expert notes:** Some vendors let you choose roll and adjustment methods; free "front-month continuous" series typically roll on expiry and are unadjusted. Compare a back-adjusted futures series with spot over the same period; the gap should roughly equal cumulative carry. If it doesn't, something is wrong.

**Related:** → 11.3 Spot vs futures · → 10.21 Carry & roll yield · → 03 Ways to own & trade gold

---

## 11.6 — Timezones, daily bars, sessions & gaps

**Level:** 🟡 Intermediate

**What it is:** Gold trades nearly 24 hours across Asia, London and New York, so how you define "a day" and which timezone your data uses change your results.

**What it's used for:** Making daily and intraday backtests match how the market and your broker actually work.

**How to use it:**
1. **Pick one timezone** for the whole project and convert everything (UTC is safest). Store timezone-aware timestamps.
2. **Know your daily bar.** Most CFD/FX feeds close the day at 17:00 New York (22:00 UK most of the year). Some feeds use midnight UTC or broker server time (often GMT+2/+3), which can create a small **Sunday bar** each week, giving 6 bars per week and distorting indicators such as a 20-day average or ATR.
3. **Handle daylight saving.** The US and UK change clocks on different dates in March and October/November, so for a few weeks the gap between London and New York is 4 hours instead of 5. Session strategies (Asian range, London open, US data at 13:30 UK) must use exchange-local times, not fixed UTC.
4. **Mark gaps.** Gold gaps at the Sunday evening open and around the daily maintenance break (CME Globex has a daily pause of about an hour). Weekend news (e.g. geopolitical events) can gap gold by 1–3%.
5. **Align external data with release times.** US CPI arrives at 08:30 New York; the CFTC Commitments of Traders report reflects Tuesday positions but is released on Friday afternoon (US time). Your backtest must only "see" data after its release.
6. **Example:** a "buy if Monday's open is above Friday's close" rule tested on a feed with Sunday bars will compare Sunday's short session instead, a different strategy from the one you think you're testing.

**Why it's good:** Prevents subtle errors that can make intraday or daily strategies look profitable when they aren't.

**Why it's bad / risks:** These issues are invisible on charts and easy to miss; small definition changes can flip a marginal strategy from profit to loss.

**Expert notes:** For session-based strategies, build bars yourself from tick or 1-minute data using explicit session definitions. Always test whether results survive shifting the session boundaries by 30–60 minutes; if they don't, the "edge" is probably an artefact.

**Related:** → 08 Sessions, liquidity & market microstructure · → 10.15 Asian range breakout · → 11.8 Look-ahead bias

---

## 11.7 — Data cleaning & quality checks

**Level:** 🟡 Intermediate

**What it is:** Finding and fixing errors in price data before testing: bad ticks (spikes), missing bars, duplicates, stale prices, wrong timezones and mis-stitched rolls.

**What it's used for:** A single bad tick can trigger a fake stop or a fake breakout and create or destroy a large chunk of backtested profit.

**How to use it:**
1. **Basic checks:** high ≥ open/close ≥ low on every bar; no duplicate timestamps; no zero or negative prices; expected number of bars per day/week.
2. **Spike check:** flag bars whose return is more than, say, 6 standard deviations from normal or whose range is more than 5× the average range. Then verify against a second source rather than deleting automatically.
3. **Real extreme moves to keep, not clean:** gold fell roughly 13% in two sessions in April 2013, and swung violently in March 2020 and early 2026 ⏳. Real events must stay in the data. Removing them is a severe form of bias.
4. **Gap check:** list missing days and compare with exchange holiday calendars.
5. **Roll check (futures):** plot the continuous series around every roll date; any jump suggests an adjustment error.
6. **Cross-source check:** compare daily closes with another vendor; investigate differences above ~0.5%.
7. **Document every change** in a log so the test is reproducible.

**Why it's good:** Cheap insurance against embarrassing and expensive errors.

**Why it's bad / risks:** Over-cleaning (removing "inconvenient" extremes) is as dangerous as no cleaning: it hides tail risk, which is exactly what kills leveraged strategies.

**Expert notes:** Data issues are especially dangerous for stop-based and intraday strategies on broker feeds. Some quants deliberately add a little random noise to prices or costs and check that results barely change; strategies that depend on precise prices are fragile.

**Related:** → 11.4 Data sources · → 11.5 Continuous futures · → 11.25 Monte Carlo & bootstrap

---

## 11.8 — Look-ahead bias

**Level:** 🔵 Beginner

**What it is:** **Look-ahead bias** means your backtest uses information that would not have been available at the moment of the trading decision. It is the most common and most destructive coding error in backtesting: it makes almost any strategy look brilliant.

**What it's used for:** Knowing the traps so you can avoid them.

**How to use it (common gold examples and fixes):**
1. **Trading at the same close used to compute the signal.** "If today's close > 50-day MA, buy at today's close" assumes you knew the close before it happened. Fix: trade at the *next* bar's open, or slightly before the close using a price available then.
2. **Using the day's high/low in the signal and entering inside that same bar.** Fix: only use completed bars.
3. **Data released later:** COT positions were dated Tuesday and published Friday (from 16 Dec 2026 the CFTC publishes twice a week: Monday data on Wednesday, Wednesday data on Friday — see 9.7 ⏳); World Gold Council demand data is quarterly with a lag; US economic data is **revised** after release. Fix: lag the data to its release time and, for macro data, use "as first released" values (ALFRED, the archival version of FRED, stores past vintages).
4. **Full-sample statistics:** normalising an indicator with the mean and standard deviation of the *whole* dataset, or choosing a threshold after seeing the full history. Fix: compute with rolling or expanding windows only.
5. **Higher-timeframe data on lower-timeframe charts:** e.g. using the daily close on an hourly strategy before the day ends (a known TradingView trap, → 11.31).
6. **Worked example:** a test that buys gold at the close on days when the close is above the open will show a positive return *on that day* by construction, which is pure look-ahead.

**Why it's good:** Removing look-ahead bias is the single biggest step towards realistic results.

**Why it's bad / risks:** It is often subtle: one wrong index shift in a 500-line script can do it.

**Expert notes:** A sanity test: shift all signals one bar later. If performance collapses (e.g. from Sharpe 2.0 to 0.2), look hard for look-ahead. Another: if a daily-bar strategy shows a Sharpe ratio above about 2–3 with few trades and low costs, suspect a bug before celebrating.

**Related:** → 11.29 Python & pandas pitfalls · → 11.31 TradingView strategy tester · → 11.6 Timezones & release times

---

## 11.9 — Survivorship & selection bias

**Level:** 🔵 Beginner

**What it is:** **Survivorship bias** means only testing on, or only seeing, things that survived, while forgetting those that failed. **Selection bias** is the broader problem of choosing what to test *because* it did well.

**What it's used for:** Understanding why a lot of published or marketed gold results are too good.

**How to use it (where it hides in gold research):**
1. **Mining stocks:** a test on today's members of a miners index ignores miners that went bust, were acquired, or were removed. Fix: use point-in-time index membership and include delisted shares.
2. **Funds, EAs and signal providers:** the gold funds, trading robots and signal sellers you can see today are the survivors; failures closed and disappeared (→ 10.31).
3. **Choosing gold because it rallied:** testing a trend strategy only on gold *because* gold had a huge 2024–2025 run is selection bias. Fix: test the same rules on a fixed list of markets chosen in advance (silver, platinum, copper, oil, currencies).
4. **Choosing the period:** starting a test at a convenient low (e.g. late 2015) flatters any long strategy. Fix: use all available data and report sub-periods.
5. **Worked example:** 100 gold EAs are launched; after two years 30 remain on sale, all showing strong records. If the 70 that disappeared lost money, the average real performance is far below what you see.

**Why it's good:** Spotting it protects you from vendors and from yourself.

**Why it's bad / risks:** It's hard to correct fully, because failure data is often unavailable.

**Expert notes:** Gold itself is a "survivor" asset: it hasn't disappeared, so single-asset tests on gold have less survivorship bias than equity stock-picking tests. The bigger danger for gold traders is selection of period, parameters and instruments, which is a form of data snooping (→ 11.10).

**Related:** → 11.10 Data snooping · → 10.31 Copy trading & signals · → 16 Scams, fraud & risks

---

## 11.10 — Data snooping & overfitting

**Level:** 🟡 Intermediate

**What it is:** **Overfitting** (curve-fitting) means adjusting rules and parameters until they fit the *noise* in past data rather than a real, repeatable pattern. **Data snooping** means testing many ideas on the same data and keeping the best. Both produce strategies that look great historically and fail live.

**What it's used for:** Understanding the main reason backtests disappoint.

**How to use it:**
1. **Count your degrees of freedom:** every parameter, filter, time window and rule choice you made after seeing data. More than a handful on a single market is a warning sign.
2. **Count your trials:** every variation you tested, including ones you discarded.
3. **Know how good luck can look.** **Worked example:** suppose a strategy family has *no* real edge, and you test 200 variations on 10 years of daily gold data. The standard error of an annualised Sharpe ratio estimate over 10 years is about √(1/10) ≈ 0.32. The expected best of 200 independent random results is about 2.77 standard errors, so the best variation would show a Sharpe of roughly **0.87 from pure luck**. (Real variations are correlated, which lowers this somewhat, but the lesson stands.)
4. **Prefer simple rules** with an economic reason (→ 11.2), parameters from round, widely used values, and results that hold across a range of parameters (→ 11.27) and markets.
5. **Keep untouched data** for the final test (→ 11.15).

**Why it's good:** Once you understand this, you'll stop trusting perfect equity curves, yours included.

**Why it's bad / risks:** Overfitting is invisible inside the sample: the overfitted strategy always looks *better* than the honest one there.

**Expert notes:** Sullivan, Timmermann & White (*Journal of Finance*, 1999) tested around 8,000 technical trading rules on a century of US stock index data; once they corrected for the number of rules tried, the best rules' apparent edge did not hold up in the later period they examined. Bailey, Borwein, López de Prado & Zhu ("Pseudo-Mathematics and Financial Charlatanism", *Notices of the AMS*, 2014) show how few years of data are needed to find an impressive-looking but meaningless strategy when many trials are run.

**Related:** → 11.11 Multiple testing · → 11.12 Deflated Sharpe & PBO · → 11.27 Parameter robustness · → 11.15 Three-period gate method

---

## 11.11 — Multiple testing: Bonferroni, t > 3, White's reality check

**Level:** 🟠 Advanced

**What it is:** Statistical methods that adjust significance tests for the fact that you tried many strategies. A **p-value** is the probability of a result at least this good if there were no real effect; the usual threshold is 5%. Test 20 useless strategies and, on average, one will pass at 5% by chance.

**What it's used for:** Deciding whether your best strategy's result is better than you'd expect from the best of many lucky draws.

**How to use it:**
1. **Bonferroni correction:** divide the threshold by the number of tests. 20 tests at 5% → each must pass at 0.25%. Simple but very strict when tests are correlated (as parameter variations usually are). **Holm's method** is a slightly less strict step-by-step version.
2. **False discovery rate (Benjamini–Hochberg):** controls the *proportion* of false positives among your "discoveries"; better when screening many ideas.
3. **Higher t-statistic hurdle:** Harvey, Liu & Zhu ("…and the Cross-Section of Expected Returns", *Review of Financial Studies*, 2016) argue that given the amount of data mining in finance, a new factor should need a **t-statistic above about 3.0**, not the usual 2.0. A practical rule for traders: demand t > 3 for anything found by searching.
4. **White's Reality Check** (*Econometrica*, 2000) uses bootstrapping (→ 11.25) to test whether the *best* of many strategies truly beats a benchmark, accounting for the whole set tried. **Hansen's Superior Predictive Ability (SPA) test** (2005) is a more powerful refinement; **Romano–Wolf** methods identify which of several strategies are genuinely significant.
5. **Worked example:** your best gold rule out of 50 tested has a t-statistic of 2.4 (p ≈ 1.6%). Bonferroni threshold = 5% ÷ 50 = 0.1% (t ≈ 3.3). It **fails**: the result is quite consistent with luck.

**Why it's good:** Gives you a principled way to say "probably luck" instead of trusting your eyes.

**Why it's bad / risks:** These tests need the honest count of trials, which people under-report even to themselves. Too strict a correction can reject real but modest effects.

**Expert notes:** Open-source implementations of reality-check and SPA tests exist in Python (e.g. in the `arch` package's bootstrap tools ⏳). For retail researchers the simplest discipline is: log every trial, use a t > 3 hurdle for anything discovered by searching, and rely mainly on untouched out-of-sample data.

**Related:** → 11.10 Overfitting · → 11.12 Deflated Sharpe & PBO · → 11.24 Sample size & significance · → 11.25 Monte Carlo & bootstrap

---

## 11.12 — The deflated Sharpe ratio & probability of backtest overfitting

**Level:** 🔴 Expert

**What it is:** Two tools from David Bailey and Marcos López de Prado for judging backtests honestly:
- The **Probabilistic Sharpe Ratio (PSR)** estimates the probability that a strategy's true Sharpe ratio is above a threshold, allowing for track-record length and for **skew** (lopsided returns) and **kurtosis** (fat tails).
- The **Deflated Sharpe Ratio (DSR)** ("The Deflated Sharpe Ratio", *Journal of Portfolio Management*, 2014) is the PSR with the threshold raised to the Sharpe you'd expect from the *best of N trials* with no skill.
- The **Probability of Backtest Overfitting (PBO)** (Bailey, Borwein, López de Prado & Zhu, *Journal of Computational Finance*, 2017) uses combinatorially symmetric cross-validation (CSCV: splitting data into many blocks and testing every combination of in-sample/out-of-sample halves) to estimate how often the best in-sample configuration underperforms out of sample.

**What it's used for:** Turning "I tried 50 things and this one has a Sharpe of 0.7" into a probability that it's real.

**How to use it (DSR worked example, monthly data):**
1. 120 months of returns; monthly Sharpe = 0.20 (≈ 0.69 annualised, since 0.20 × √12 ≈ 0.69); skew −0.5; kurtosis 5.
2. **PSR vs zero:** z = SR × √(T − 1) ÷ √(1 − skew × SR + (kurtosis − 1) ÷ 4 × SR²) = 0.20 × √119 ÷ √(1 + 0.10 + 0.04) = 2.182 ÷ 1.068 ≈ **2.04** → PSR ≈ **98%**. It looks convincing.
3. **Now account for 50 trials** whose monthly Sharpe ratios had a standard deviation of 0.10. Expected best-of-50 by luck ≈ 0.10 × [(1 − 0.5772) × 2.054 + 0.5772 × 2.439] ≈ **0.228** monthly (0.5772 is the Euler–Mascheroni constant; 2.054 and 2.439 are normal quantiles for 1 − 1/50 and 1 − 1/(50e)).
4. **DSR:** z = (0.20 − 0.228) × √119 ÷ 1.068 ≈ −0.28 → DSR ≈ **39%**. After honest accounting for the search, it's more likely luck than skill.
5. For PBO, split your history into, e.g., 16 blocks, evaluate every configuration on all 12,870 ways of choosing 8 blocks as in-sample, and count how often the in-sample winner ranks below the median out of sample. A PBO above ~50% means your selection process is no better than chance.

**Why it's good:** Puts numbers on overfitting risk, and penalises negative skew (common in grid and option-selling strategies).

**Why it's bad / risks:** Requires an honest trial count and an estimate of the variance across trials; easy to game. Assumes returns behave reasonably (no extreme dependence).

**Expert notes:** Open-source implementations exist (e.g. in R's quantstrat and in several Python libraries and course notebooks ⏳); check formulas against the original paper. López de Prado's *Advances in Financial Machine Learning* (2018) covers these and related methods (purged and embargoed cross-validation) in depth.

**Related:** → 11.11 Multiple testing · → 11.21 Sharpe ratio · → 11.10 Overfitting · → 11.13 In-sample / out-of-sample

---

## 11.13 — In-sample / out-of-sample splits

**Level:** 🔵 Beginner

**What it is:** Splitting history into an **in-sample (IS)** period, used to design and tune the strategy, and an **out-of-sample (OOS)** period, kept hidden and used only to test the finished strategy.

**What it's used for:** Getting at least one honest estimate of how the strategy performs on data it hasn't "seen".

**How to use it:**
1. **Split by time, never at random.** Price data is ordered; random splits leak future information (e.g. a trend's later days in the training set help predict its earlier days in the test set).
2. **Typical split:** about 70% IS / 30% OOS. **Example:** daily gold 2000–2026: IS 2000–2017, OOS 2018–2026.
3. Design and tune only on IS. Run OOS **once**.
4. **Judge OOS against expectations set in advance:** e.g. OOS net Sharpe at least half the IS Sharpe and positive; max drawdown no worse than 1.5× IS.
5. If OOS fails and you go back to tweak, the OOS data is now **contaminated**: it has become part of in-sample. Be honest about this (→ 11.15).

**Why it's good:** Simple and powerful; it catches a large share of overfitted strategies.

**Why it's bad / risks:** One OOS period is a single sample and can pass or fail by luck, especially for slow strategies with few trades. Gold regimes differ a lot (e.g. the 2011–2015 bear market vs the 2019–2026 period), so the split choice matters.

**Expert notes:** Ensure the OOS period contains a range of conditions (rising, falling, sideways gold) if possible. For a slow strategy with only a handful of OOS trades, OOS mostly tells you if something is badly broken, not whether it's good.

**Related:** → 11.14 Walk-forward analysis · → 11.15 Three-period gate method · → 11.26 Regime analysis

---

## 11.14 — Walk-forward analysis

**Level:** 🟡 Intermediate

**What it is:** **Walk-forward analysis** repeats the in-sample/out-of-sample process many times along the timeline: optimise on a window, test on the following period, move forward, and repeat. Joining all the OOS pieces gives a single, more realistic equity curve that simulates periodically re-tuning a strategy.

**What it's used for:** Testing whether your *process* for choosing parameters works, not just one parameter set.

**How to use it:**
1. Choose window lengths, e.g. optimise on 5 years, test on the next 1 year.
2. **Rolling** windows drop old data each step; **anchored** windows keep the start date fixed and grow.
3. **Worked example (gold, daily):** optimise MA look-backs on 2005–2009 → trade 2010; optimise on 2006–2010 → trade 2011; … up to optimising on 2021–2025 → trade 2026. Join the 17 one-year OOS segments.
4. Compute **walk-forward efficiency (WFE)** = annualised OOS return ÷ annualised IS return. Values well below ~50% suggest the optimisation is mostly fitting noise.
5. Check parameter stability: if the "best" look-back jumps from 20 to 180 to 45 between windows, the strategy has no stable optimum.

**Why it's good:** More OOS data than a single split; mimics real-life re-optimisation; reveals unstable parameters.

**Why it's bad / risks:** Window lengths are themselves parameters, and choosing them after looking is more snooping. Many re-optimisations increase the number of trials. It's still all one historical path.

**Expert notes:** MetaTrader 5 and some Python libraries have built-in forward-testing options (→ 11.32). Many professionals skip frequent re-optimisation for slow strategies like trend following, using fixed, broad parameter blends instead, because re-optimising adds noise.

**Related:** → 11.13 In-sample / out-of-sample · → 11.27 Parameter robustness · → 11.15 Three-period gate method

---

## 11.15 — The three-period gate method (train / check / final)

**Level:** 🟡 Intermediate

**What it is:** A disciplined way to use your data in three blocks, each a **gate** a strategy must pass:
1. **Train** (development): explore, design and tune freely.
2. **Check** (validation): test candidates here a *limited* number of times to choose between them.
3. **Final** (holdout): one single run, with pass/fail criteria written down beforehand. No tuning afterwards.

**What it's used for:** Preventing the slow contamination that happens when you keep "peeking" at out-of-sample data and tweaking.

**How to use it:**
1. **Split gold history in time order**, e.g. Train 2000–2015, Check 2016–2021, Final 2022–2026. Here the final block contains the post-2022 regime of heavy central-bank buying, the 2024–January 2026 surge and the sharp 2026 decline ⏳, so it's a demanding test.
2. **Write the gates before you start**, for example:
   - Check: net Sharpe > 0.3; max drawdown < 25%; at least 30 trades; profitable in both rising and falling gold years.
   - Final: net Sharpe ≥ 50% of the Train Sharpe and > 0; max drawdown ≤ 1.5× the Train max drawdown; profit factor > 1.1.
3. **Limit Check peeks:** e.g. a maximum of 5 candidate strategies evaluated on Check; log each one.
4. **Run Final once.** Pass → move to paper and small live trading (→ 11.33–11.34). Fail → **discard** the strategy. If you go back and change it, you need *new* untouched data (which for gold means waiting for live data to accumulate).
5. Record the full process in your research journal.

**Why it's good:** It's how good machine-learning practice handles data, and it's the closest an individual can get to an honest scientific test.

**Why it's bad / risks:** It costs data: the Final block is "used up" once. The temptation to rerun Final "just once more with a small fix" is strong; giving in quietly destroys the method.

**Expert notes:** For slow gold strategies the Final block may contain only a few dozen trades, so passing is weak evidence and failing can be bad luck. Combine the gates with significance checks (→ 11.24) and regime analysis (→ 11.26), and treat live small-size trading as a fourth gate.

**Related:** → 11.13 In-sample / out-of-sample · → 11.14 Walk-forward · → 11.34 Live small-size validation · → 11.35 Worked example

---

## 11.16 — Realistic costs: spread & commission

**Level:** 🔵 Beginner

**What it is:** Every trade costs money. **Spread** is the gap between the buy (ask) and sell (bid) price, which you pay on every round trip. **Commission** is a fee per trade, charged by futures brokers and some CFD accounts.

**What it's used for:** Turning a gross backtest into a net one. For short-term gold strategies, costs are often the difference between profit and loss (→ 10.28).

**How to use it:**
1. **Find real costs** for your instrument and the hours you trade ⏳ (as of December 2026, check your broker's published spreads):
   - Spot gold CFDs/spread bets at major UK brokers often quote spreads of roughly $0.20–0.50/oz in liquid hours, much wider around the daily rollover, at weekends' open and during news.
   - COMEX futures: tick size $0.10/oz, so one tick = $10 on GC (100 oz) and $1 on MGC (10 oz); typical spread in liquid hours is one tick, plus commission and exchange fees per contract.
2. **Model costs per round trip in $/oz** and, better, as a function of time of day.
3. **Worked example:** a strategy averages $6/oz profit per trade gross over 300 trades. Cost = $0.35 spread + $0.10 commission-equivalent = $0.45/oz → net $5.55/oz. Fine. But an intraday version averaging $1.20/oz gross with the same costs nets $0.75, and at a $0.80 average spread during the London open it nets only $0.30.
4. **Stress test:** rerun with costs doubled. If the strategy dies, it was never robust.
5. Always buy at the ask and sell at the bid in the simulation (or use mid prices and add half the spread each side).

**Why it's good:** Including realistic costs is the quickest way to kill fantasy strategies.

**Why it's bad / risks:** Average spreads understate costs exactly when your strategy trades if it trades at the open, on breakouts, or on news.

**Expert notes:** Express costs relative to volatility: round-trip cost ÷ average trade size in ATR terms. If costs are more than ~10–20% of the average trade's gross profit, the strategy is cost-sensitive and needs live cost tracking (→ 11.34). See Section 04 for UK broker cost comparisons.

**Related:** → 11.17 Slippage · → 11.18 Financing costs · → 04 Brokers, platforms & trading costs (UK) · → 10.28 Scalping

---

## 11.17 — Slippage

**Level:** 🔵 Beginner

**What it is:** **Slippage** is the difference between the price you expected (the signal or order price) and the price you actually got. It comes from market movement between decision and execution, from thin liquidity, and from stop orders becoming market orders once triggered.

**What it's used for:** Adding the hidden cost that most retail backtests leave out.

**How to use it:**
1. **Market orders** in liquid hours: assume a small slippage (e.g. $0.05–0.10/oz) on top of the spread.
2. **Stop orders** (stop-losses and breakout entries): assume worse fills, because they trigger when price is moving fast through your level. A reasonable starting assumption is a fraction of the bar's range or ATR, e.g. 5% of the 1-minute ATR in normal conditions.
3. **News and opens:** assume much larger slippage, or exclude the strategy from trading these windows.
4. **Limit orders:** no slippage, but they don't always fill (→ 11.19).
5. **Worked example:** a breakout strategy has 400 stop-entry trades a year in 5 oz size. Assumed slippage $0.15/oz per entry and $0.15/oz per stop-loss exit (on 60% of trades): 400 × 5 × 0.15 + 240 × 5 × 0.15 = $300 + $180 = **$480 a year**, which may be more than the strategy's whole profit on a small account.
6. Once live, measure your real slippage on every trade and feed it back into the backtest.

**Why it's good:** Keeps breakout and stop-heavy strategies honest.

**Why it's bad / risks:** Real slippage is lumpy: most trades have little, a few have a lot (gaps, news), and those few can dominate.

**Expert notes:** For retail sizes in gold, *market impact* (your own order moving the price) is negligible in liquid hours; slippage is mostly about timing and volatility. Brokers differ: some fill stops at the next available price, some offer guaranteed stops for a premium. Model the type you'll use.

**Related:** → 11.16 Spread & commission · → 11.19 Fill assumptions · → 10.19 Event & news trading

---

## 11.18 — Financing & holding costs

**Level:** 🟡 Intermediate

**What it is:** Costs of *holding* a position over time:
- **CFDs and rolling spread bets:** overnight financing (often called "swap" or "rollover"), charged daily on the full notional value, typically a benchmark interest rate plus the broker's markup.
- **Dated (forward) spread bets:** no daily charge, but the financing is built into a wider spread and the forward price.
- **Futures:** no overnight charge, but roll costs and commission each time you roll (→ 11.5); you can often earn interest on idle cash.
- **ETCs/funds:** an annual management fee (expense ratio).

**What it's used for:** Making multi-day and long-term backtests on leveraged products realistic.

**How to use it:**
1. Get the broker's financing formula. **Worked example:** long 10 oz at $3,750 ($37,500 notional) at an all-in rate of 7% a year: $37,500 × 0.07 ÷ 365 ≈ **$7.19 per night**. Held 40 nights: about **$288**, which is $28.80/oz, a big chunk of a typical swing trade's profit.
2. Short positions may receive a small credit or also pay, depending on rates and markups.
3. Many brokers charge three nights' financing on one weekday (often Wednesday, sometimes Friday ⏳) to cover the weekend; model the exact day.
4. Apply the charge in your backtest daily, on the *current* notional, using historical interest rates (financing was near zero in 2010–2021 and much higher from 2023; using today's rate for all of history is wrong in both directions).
5. Compare instruments over your typical holding period: for long holds, a physically backed ETC (roughly 0.1–0.4%/yr ⏳) is usually far cheaper than a CFD.

**Why it's good:** Prevents the common mistake of running a long-term strategy through a CFD account and losing several percent a year to financing.

**Why it's bad / risks:** Financing rates change with central-bank rates and broker policy; a backtest using one fixed number can be badly off.

**Expert notes:** For trend-following tests on futures data, remember the back-adjusted series already includes carry; don't subtract financing again. For CFD-based tests on *spot* data, you must subtract it.

**Related:** → 10.21 Carry & roll yield · → 04 Brokers, platforms & trading costs (UK) · → 11.5 Continuous futures

---

## 11.19 — Fill assumptions

**Level:** 🟡 Intermediate

**What it is:** The rules your backtest uses to decide *at what price* and *whether* an order gets filled. Bar data (open, high, low, close) doesn't tell you the order in which prices happened inside a bar, so the simulator has to assume.

**What it's used for:** Avoiding the quiet optimism built into default settings, which can turn a losing strategy into an apparently winning one.

**How to use it (sensible defaults):**
1. **Signals on the close → fill at the next bar's open**, plus spread and slippage. Don't fill at the close used to make the decision (→ 11.8).
2. **Intrabar ambiguity:** if a bar's range touches both your stop and your target, you don't know which came first. Assume the **worst case** (the stop), or use lower-timeframe data to resolve it.
3. **Stops gap through:** if the market opens beyond your stop (e.g. a Sunday-evening gap or a news gap), fill at the **open price**, not at the stop level. **Worked example:** long gold with a stop at $3,700; Friday close $3,720; gold opens Sunday evening at $3,668 after weekend news. Realistic fill **$3,668** (a $52 loss per oz rather than $20).
4. **Limit orders:** assume a fill only if price trades *through* your limit by at least one tick, not merely touches it (at a touch you may not be at the front of the queue).
5. **Bid/ask triggers:** in MetaTrader, long stops are triggered by the bid and short stops by the ask. Around the daily broker rollover (about 22:00 UK, 17:00 New York) spreads can widen sharply and trigger stops that bid-only data never shows.
6. **Position sizing feasibility:** round sizes to what your broker allows (minimum stake, lot steps) and check margin at the time of each trade.

**Why it's good:** Realistic fills are what make backtest and live results comparable.

**Why it's bad / risks:** Conservative assumptions make some strategies (tight-stop scalping, limit-order mean reversion) look poor, which is usually the truth.

**Expert notes:** The more trades per day and the tighter the stops relative to bar size, the more fill assumptions dominate the result. For anything intraday, test on tick data with real bid/ask (→ 11.32's real-ticks mode or Dukascopy-style tick data) and compare with the bar-based result; a large difference is a warning.

**Related:** → 11.8 Look-ahead bias · → 11.17 Slippage · → 11.31 TradingView strategy tester · → 11.32 MetaTrader 5 strategy tester

---

## 11.20 — Return metrics: CAGR, volatility & volatility drag

**Level:** 🔵 Beginner

**What it is:**
- **Total return:** final value ÷ starting value − 1.
- **CAGR** (compound annual growth rate): the steady yearly rate that would turn the start value into the end value. CAGR = (end ÷ start)^(1 ÷ years) − 1.
- **Annualised volatility:** the standard deviation of returns scaled to a year: daily standard deviation × √252 (about 252 trading days a year).
- **Volatility drag:** the gap between the average (arithmetic) return and the compound (geometric) return, approximately ½ × volatility².

**What it's used for:** Describing a strategy's growth and its bumpiness in standard, comparable units.

**How to use it:**
1. **CAGR example:** £10,000 grows to £16,000 in 5 years. CAGR = 1.6^(1/5) − 1 = **9.86%**.
2. **Volatility example:** daily standard deviation 1.0% → annualised ≈ 1.0% × √252 ≈ **15.9%**.
3. **Volatility drag example:** arithmetic average annual return 10%, volatility 20%. Compound return ≈ 10% − ½ × 0.20² = 10% − 2% = **8%**. Leverage raises volatility and therefore drag: at 3× leverage (60% volatility), drag ≈ ½ × 0.36 = 18%, so the compound return ≈ 30% − 18% = 12%, much less than 3 × 8%, before financing costs.
4. Report CAGR, volatility and the number of years together. A 40% CAGR over 9 months means very little.

**Why it's good:** Standard measures let you compare strategies with each other and with buy-and-hold gold.

**Why it's bad / risks:** CAGR hides the path: two strategies with the same CAGR can have very different drawdowns. Volatility treats upside and downside moves the same.

**Expert notes:** Volatility drag explains why highly leveraged gold positions often underperform even when the direction is right. Kelly-style sizing (→ Section 12) is the formal way of balancing growth against drag.

**Related:** → 11.21 Sharpe, Sortino, Calmar · → 11.22 Drawdown metrics · → 12 Risk management & position sizing

---

## 11.21 — Risk-adjusted metrics: Sharpe, Sortino, Calmar

**Level:** 🟡 Intermediate

**What it is:**
- **Sharpe ratio:** (strategy return − risk-free rate) ÷ volatility, annualised. Return earned per unit of total risk.
- **Sortino ratio:** like Sharpe but divides by **downside deviation** (volatility of negative returns only), so upside swings aren't penalised.
- **Calmar ratio:** CAGR ÷ maximum drawdown (usually over the last 3 years or the full test). Return per unit of worst pain.

**What it's used for:** Comparing strategies with different risk levels; deciding how much to allocate.

**How to use it:**
1. **Worked example:** annualised average return 9%, risk-free rate (e.g. UK or US cash rate) 4%, volatility 14%, downside deviation 9%, CAGR 8.5%, maximum drawdown 22%.
   - Sharpe = (9 − 4) ÷ 14 ≈ **0.36**
   - Sortino = (9 − 4) ÷ 9 ≈ **0.56**
   - Calmar = 8.5 ÷ 22 ≈ **0.39**
2. **Annualise correctly:** with daily returns, Sharpe_annual ≈ Sharpe_daily × √252. With monthly, × √12.
3. **For futures backtests,** returns are already in excess of cash (the margin earns interest separately), so don't subtract the risk-free rate a second time.
4. **Rough scale (daily-rebalanced, after costs, long history):** below 0.3 is weak; 0.3–0.7 is typical of good single-asset or simple systematic strategies; above 1.0 sustained is very good; above 2 on daily data for a simple strategy usually means a bug, overfitting or hidden tail risk.

**Why it's good:** Simple, universal, and comparable across strategies and with published research.

**Why it's bad / risks:** Sharpe assumes risk is symmetric and normally distributed. Strategies that sell options, grid or martingale show high Sharpe ratios until they blow up (negative skew, fat tails). Short track records give very noisy estimates (→ 11.24).

**Expert notes:** Always pair Sharpe with skew, kurtosis and maximum drawdown, or use the Probabilistic/Deflated Sharpe Ratio (→ 11.12). Report the Sharpe of buy-and-hold gold over the same period and instrument next to your strategy's.

**Related:** → 11.12 Deflated Sharpe · → 11.22 Drawdown metrics · → 11.28 Benchmarking · → 10.32 Combining strategies

---

## 11.22 — Drawdown metrics

**Level:** 🔵 Beginner

**What it is:** A **drawdown** is the fall in your account from its highest point (peak) to a subsequent low (trough). Key measures: **maximum drawdown** (the largest peak-to-trough fall), **drawdown duration** (how long until a new high), **time to recovery**, and the **Ulcer Index** (the square root of the average squared drawdown, which captures both depth and length).

**What it's used for:** Measuring the pain you must sit through, which determines whether you'll actually stick with a strategy.

**How to use it:**
1. Calculate the drawdown series: equity ÷ running maximum equity − 1.
2. Report max drawdown, the longest drawdown duration and the top five drawdowns with dates (they often cluster in specific gold regimes).
3. **Recovery maths:** a −20% drawdown needs +25% to recover; −50% needs **+100%**. Big drawdowns are disproportionately hard to recover.
4. **Plan for worse than the backtest:** your backtest's maximum drawdown is one sample from history. Use Monte Carlo (→ 11.25) to estimate a plausible worse case and size so you could survive it. **Example:** backtest max drawdown 15% at 1% risk per trade; Monte Carlo 95th percentile 24%. If you can tolerate at most a 20% drawdown, cut risk to about 0.8% per trade (since 20 ÷ 24 × 1% ≈ 0.83%).
5. Set a **stop-trading rule**: e.g. pause and review if the live drawdown exceeds 1.5× the backtest maximum.

**Why it's good:** Drawdown is what makes people abandon strategies at the worst moment; planning for it in advance is crucial.

**Why it's bad / risks:** Max drawdown depends heavily on the test period and a single event. Longer tests almost always show larger max drawdowns.

**Expert notes:** Professionals often think the *live* maximum drawdown will eventually be 1.5–2× the backtested one. Trend-following drawdowns tend to be long (many months), while mean-reversion and option-selling drawdowns tend to be sudden and deep.

**Related:** → 11.25 Monte Carlo · → 12 Risk management & position sizing · → 13 Trading psychology & discipline

---

## 11.23 — Trade metrics: expectancy, profit factor, win rate vs payoff

**Level:** 🔵 Beginner

**What it is:**
- **Win rate:** the percentage of trades that make money.
- **Payoff ratio:** average win ÷ average loss.
- **Expectancy:** average profit per trade = (win rate × average win) − (loss rate × average loss). Often expressed in **R** (multiples of the initial risk per trade).
- **Profit factor:** gross profits ÷ gross losses.

**What it's used for:** Understanding *how* a strategy makes money, and spotting strategies whose high win rate hides big losses.

**How to use it:**
1. **Worked example (100 trades, after costs):** 40 wins averaging $150 = $6,000 gross profit; 60 losses averaging $80 = $4,800 gross loss.
   - Win rate 40%; payoff ratio = 150 ÷ 80 = **1.875**.
   - Expectancy = 0.40 × 150 − 0.60 × 80 = **$12 per trade**; with 1R = $80, that's **0.15R**.
   - Profit factor = 6,000 ÷ 4,800 = **1.25**.
2. **Break-even win rate** = 1 ÷ (1 + payoff ratio) = 1 ÷ 2.875 ≈ **34.8%**. You only need to win more than about 35% of the time at this payoff.
3. Compare styles: trend following typically has low win rates and high payoffs; mean reversion the opposite. Neither is "better"; expectancy and risk decide.
4. Check the **distribution**: is expectancy driven by a handful of huge winners? Remove the best 5 trades; if the strategy turns negative, it depends on rare events (fine for trend following, but know it).

**Why it's good:** Directly tied to how you experience trading, and easy to track live.

**Why it's bad / risks:** Win rate alone is meaningless and is heavily abused in marketing ("90% win rate!"). Profit factor ignores the order of trades and drawdowns.

**Expert notes:** Profit factors above about 1.3–1.5 after costs on a large sample are respectable for systematic strategies; numbers above 3 on hundreds of trades are rare and deserve suspicion. Express everything in R so results are comparable across position sizes and price levels.

**Related:** → 10.1 Defining an edge · → 11.24 Sample size · → 10.29 Grid trading · → 12 Risk management & position sizing

---

## 11.24 — Sample size & statistical significance

**Level:** 🟡 Intermediate

**What it is:** Checking whether your results are large enough, relative to their randomness, to be unlikely to come from luck. The key measure is the **t-statistic**: the average result divided by its standard error (its uncertainty). t ≈ 2 corresponds roughly to 5% significance; for anything found by searching, aim for t > 3 (→ 11.11).

**What it's used for:** Avoiding conclusions based on 20 trades or a single good year.

**How to use it:**
1. **Per-trade test:** t = average trade ÷ (standard deviation of trades ÷ √n).
   - **Worked example:** expectancy $12, standard deviation of trade P&L $110, n = 100 trades → t = 12 ÷ (110 ÷ 10) ≈ **1.09**. Not significant.
   - Trades needed for t = 2: n = (2 × 110 ÷ 12)² ≈ **336**; for t = 3: (3 × 110 ÷ 12)² ≈ **756**.
2. **Sharpe-ratio test:** t ≈ annual Sharpe × √years. A true Sharpe of 0.5 needs about (2 ÷ 0.5)² = **16 years** to reach t = 2, and **36 years** to reach t = 3.
3. That is why slow gold strategies need decades of data (or many markets) to show significance, and why a 2-year live record proves very little either way.
4. Account for **autocorrelation** (trades or returns that depend on each other, common in trend following with overlapping positions) by using fewer "effective" observations or block bootstrapping (→ 11.25).

**Why it's good:** Puts a number on "could this be luck?" and stops premature conclusions.

**Why it's bad / risks:** Significance doesn't prove the effect will continue; markets change. With enough searching, something is always "significant" (→ 11.10).

**Expert notes:** This maths is why professionals test the same idea across many markets: 30 markets × 20 years provides far more evidence than gold alone. For a gold-only trader, the practical answer is: prefer strategies with strong evidence elsewhere (→ 10.3) and use your own test mainly to check costs, implementation and that gold isn't an exception.

**Related:** → 11.11 Multiple testing · → 11.25 Monte Carlo & bootstrap · → 10.3 How to read the ratings

---

## 11.25 — Monte Carlo & bootstrap

**Level:** 🟡 Intermediate

**What it is:** Simulation methods that generate thousands of alternative versions of your results to show the *range* of outcomes you might have seen:
- **Trade reshuffling:** randomly reorder your backtest trades to see how different the drawdowns could have been.
- **Bootstrap:** resample trades or returns *with replacement* to build new histories. A **block bootstrap** resamples chunks (e.g. 20-day blocks) to preserve streaks and volatility clustering.
- **Parameter / cost / data perturbation:** add noise to parameters, costs or prices and rerun.

**What it's used for:** Estimating realistic worst-case drawdowns and losing streaks, setting position sizes and stop-trading rules, and testing how fragile a strategy is.

**How to use it:**
1. Export the trade list (returns in R or %).
2. Run 10,000 reshuffles or bootstrap samples; for each, compute max drawdown, longest losing streak and final return.
3. Read the percentiles. **Illustrative example:** backtest max drawdown 18%; simulated median 17%, 95th percentile 31%. Plan your risk around 31%, not 18%.
4. **Random-entry test:** replace your entry signal with random entries (same number of trades, same exits and sizing) many times. If your real strategy doesn't beat most random versions, the entry adds nothing.
5. **Robustness:** randomly skip 10% of trades, add 50% to costs, shift entry times by one bar. A robust strategy degrades gracefully.

**Why it's good:** Turns one historical path into a distribution, which is far more honest for sizing and expectations.

**Why it's bad / risks:** Simple reshuffling assumes trades are independent; it destroys real clustering (losses often come in bunches in certain regimes), which can *understate* risk. Garbage in, garbage out: Monte Carlo of an overfitted backtest is still overfitted.

**Expert notes:** Use block or stationary bootstrap methods (Politis & Romano, 1994) for return series with volatility clustering, which gold has. Bootstrap is also the engine behind White's Reality Check and the SPA test (→ 11.11).

**Related:** → 11.22 Drawdown metrics · → 11.24 Sample size · → 11.11 Multiple testing · → 12 Risk management & position sizing

---

## 11.26 — Regime analysis

**Level:** 🟠 Advanced

**What it is:** Splitting your backtest by market **regime** (distinct environments with different behaviour) to see *when* a strategy makes and loses money.

**What it's used for:** Understanding a strategy's dependencies, avoiding false confidence from one favourable era, and setting expectations for the current environment.

**How to use it:**
1. **Define regimes in advance**, not after looking at results. Useful gold splits:
   - **Price trend:** e.g. the long bear market 1980–2001; the bull market 2001–2011; the 2011–2015 decline; the 2016–2019 range; the 2019–2020 rally; the 2020–2023 sideways period; the 2024–January 2026 surge; the sharp 2026 decline ⏳.
   - **Volatility:** high vs low (e.g. above/below the median of 60-day realised volatility).
   - **Macro:** Fed hiking vs cutting; real yields rising vs falling; US dollar rising vs falling.
   - **Structure:** before vs after the LBMA Gold Price auction (2015), before vs after heavy central-bank buying (2022 onwards).
2. Report return, Sharpe, drawdown and number of trades per regime.
3. **Worked reading:** a trend strategy makes all its money in 2001–2011 and 2019–2026 and loses slowly elsewhere. That's normal for trend following, but it means you need the patience to get through long sideways periods.
4. Be cautious with conclusions from regimes containing few trades.

**Why it's good:** Reveals hidden dependencies (e.g. a "great" long-only strategy that only works in bull markets is really just leveraged beta).

**Why it's bad / risks:** Cutting data many ways is itself data snooping. Regimes are obvious in hindsight but hard to identify in real time; don't build a strategy that requires knowing the regime in advance unless you can show the regime signal works out of sample.

**Expert notes:** Gold's correlations with real yields, the dollar and equities have shifted across regimes (notably after 2022, → 10.27). A strategy built on a driver relationship must be tested across regimes where that relationship differed.

**Related:** → 11.13 In-sample / out-of-sample · → 05 What moves the gold price · → 15 History & case studies · → 10.27 Macro swing trading

---

## 11.27 — Parameter robustness & heatmaps

**Level:** 🟡 Intermediate

**What it is:** Testing a strategy across a grid of parameter values and visualising results (e.g. Sharpe ratio) as a **heatmap**, to see whether good performance is a broad **plateau** (robust) or a narrow **peak** (overfitted).

**What it's used for:** Choosing parameters that are likely to keep working and avoiding the "magic number" trap.

**How to use it:**
1. Choose a *coarse*, pre-declared grid. For an MA crossover: fast ∈ {10, 20, 30, 50, 75}, slow ∈ {100, 150, 200, 250, 300}.
2. Run every combination on the training data only, with full costs.
3. Plot net Sharpe (or CAGR/max drawdown) as a heatmap.
4. **Read it:**
   - **Plateau:** most cells in a region are similar (e.g. Sharpe 0.35–0.45 everywhere slow ≥ 150). Choose the *centre* of the plateau, not the single best cell.
   - **Peak/spike:** one bright cell surrounded by poor ones. Overfitted; reject.
   - **Checkerboard:** good and bad cells alternating. Noise; reject.
5. Optionally use the average of neighbouring cells as each cell's score ("smoothed" selection).
6. Remember that every cell counts as a trial (→ 11.12).

**Why it's good:** Easy to understand, visually convincing, and strongly protective against overfitting.

**Why it's bad / risks:** Heatmaps only show two parameters at once; strategies with many parameters hide fragility in the other dimensions. Fine grids (e.g. every value from 10 to 300) inflate the trial count and tempt cherry-picking.

**Expert notes:** A robust edge should also survive across *related markets* (silver, platinum) and timeframes. Many trend-following professionals avoid choosing a single parameter at all, blending several look-backs (e.g. 1, 3 and 12 months as in Hurst, Ooi & Pedersen) so that results don't depend on one choice.

**Related:** → 11.10 Overfitting · → 11.14 Walk-forward · → 10.10 MA crossovers · → 11.30 vectorbt (fast grids)

---

## 11.28 — Benchmarking against buy-and-hold gold

**Level:** 🔵 Beginner

**What it is:** Comparing your strategy with the simplest alternative: just holding gold, on the same instrument, over the same period, with the same costs, ideally at the same level of risk.

**What it's used for:** Finding out whether your strategy adds anything beyond gold's own return. Many gold strategies that "made 15% a year" in 2019–2025 simply rode gold's rise less efficiently than holding it.

**How to use it:**
1. Calculate buy-and-hold gold metrics for the identical period and instrument (including ETC fees, or CFD financing if that's how you'd hold it).
2. Do it in **your currency**. For UK traders, compare in GBP (→ 10.26).
3. **Match the risk.** A strategy that's in the market only half the time should be compared with half gold, half cash. **Worked example:** strategy CAGR 8%, volatility 10%. Gold buy-and-hold CAGR 9%, volatility 16%. A volatility-matched benchmark holds 10 ÷ 16 = 62.5% gold and 37.5% cash at 4%: ≈ 0.625 × 9% + 0.375 × 4% ≈ **7.1%** (a rough approximation). The strategy adds about **0.9% a year** at equal risk, which is a modest but real improvement, if it's statistically robust.
4. Report **correlation** with gold and the **information ratio** (excess return over the benchmark ÷ the volatility of that excess return).
5. Check the strategy's value in a portfolio: does it reduce drawdowns of a gold + equities portfolio (→ 10.7)?

**Why it's good:** It's the most humbling and useful single comparison in gold trading.

**Why it's bad / risks:** In strong gold bull markets nearly every active strategy trails buy-and-hold on raw return; judge on risk-adjusted terms and across full cycles.

**Expert notes:** Professionals separate a strategy's return into the part explained by gold exposure (beta) and the remainder (alpha) with a simple regression of strategy returns on gold returns. A trend strategy with low average beta but positive returns in both bull and bear phases is genuinely adding something.

**Related:** → 10.4 Buy-and-hold gold · → 11.21 Sharpe, Sortino, Calmar · → 10.1 Defining an edge · → 22 Edges & realistic expectations

---

## 11.29 — Tools: Python & pandas (DIY)

**Level:** 🟠 Advanced

**What it is:** Writing your own backtest in Python with **pandas** (the standard library for tables and time series) and **NumPy**. Most serious retail quants start here because they control every assumption.

**What it's used for:** Fast research on daily and weekly gold strategies, custom metrics, and full transparency.

**How to use it:**
1. Load clean, timezone-aware data with open, high, low and close.
2. Compute signals using only past data, then **shift** them so trades happen on the next bar.
3. Apply returns, costs and financing explicitly.
4. **Minimal, honest skeleton (daily MA crossover, long/flat, fill at next open):**
```python
import pandas as pd

df = pd.read_csv("gold_daily.csv", parse_dates=["date"], index_col="date")
fast = df["close"].rolling(50).mean()
slow = df["close"].rolling(200).mean()
signal = (fast > slow).astype(int)        # known only at today's close
pos = signal.shift(1).fillna(0)           # trade at the NEXT open
oo_ret = df["open"].shift(-1) / df["open"] - 1   # open-to-next-open return
cost = pos.diff().abs().fillna(0) * 0.0002       # ~0.02% per position change (spread + slippage)
strat = (pos * oo_ret - cost).dropna()
equity = (1 + strat).cumprod()
sharpe = strat.mean() / strat.std() * 252 ** 0.5
```
5. Add financing for CFD-style holds (daily rate × position), and compare with buy-and-hold (→ 11.28).

**Why it's good:** Free, flexible, transparent; huge ecosystem (statsmodels, scipy, matplotlib; `arch` for bootstraps).

**Why it's bad / risks (common pandas pitfalls):**
- Forgetting `.shift(1)`: instant look-ahead bias (→ 11.8).
- `rolling()` windows that include the current bar when you meant only past bars.
- `resample()` default bin labels and edges (left vs right) creating bars that "know" the future, especially when building daily bars from intraday data.
- Mixing timezone-naive and timezone-aware timestamps; daylight-saving shifts.
- `fillna(method="ffill")` carrying stale prices across gaps, or `dropna()` silently misaligning series.
- Using percentage returns on back-adjusted series built with the difference method (→ 11.5).

**Expert notes:** Write unit tests for your engine with tiny hand-calculated examples (e.g. 5 bars where you know the right answer). Rerun the whole pipeline from raw data with one command so every result is reproducible.

**Related:** → 11.8 Look-ahead bias · → 11.30 Backtesting libraries · → 18 Tools, data & APIs · → 19 Automation & trading bots

---

## 11.30 — Tools: vectorbt, backtrader, backtesting.py & others

**Level:** 🟠 Advanced

**What it is:** Python backtesting libraries that save you writing an engine from scratch. ⏳ Maintenance status and licences change; check as of when you use them (this reflects December 2026).
- **vectorbt:** **vectorised** (processes whole arrays at once), extremely fast, great for large parameter grids. The open-source version is in maintenance mode; active development moved to the paid **vectorbt PRO**.
- **backtrader:** **event-driven** (processes bar by bar like a live system), flexible, supports futures commissions and multiple data feeds. Mature, but development has been largely inactive for years ⏳.
- **backtesting.py:** simple, lightweight, good for single-instrument strategies like gold CFDs, with built-in optimisation and interactive charts.
- **Others:** QuantConnect's LEAN engine (open-source, supports futures and CFDs with hosted data), NautilusTrader (high-performance, event-driven), zipline-reloaded (equity-focused).

**What it's used for:** Faster development, built-in statistics and plotting, and fewer engine bugs (but new kinds of configuration bugs).

**How to use it (pitfalls to check in each):**
1. **vectorbt:** `Portfolio.from_signals` fills at the price series you pass (by default the close). If your signal uses the same bar's close, that's look-ahead; shift signals or pass next-bar open prices. Its speed makes it easy to test millions of combinations, which is a direct route to overfitting (→ 11.12).
2. **backtrader:** market orders fill at the next bar's open by default (good); "cheat-on-close" and "cheat-on-open" options change this, so know which you've enabled. Futures need the correct multiplier (100 for GC, 10 for MGC) and margin in the commission settings, or P&L is wrong by a large factor.
3. **backtesting.py:** fills at the next bar's open by default (`trade_on_close=False`). Watch sizing: with gold near $3,750 and a small cash balance, whole-unit sizing may only allow 1–2 units; use the fractional-unit options in recent versions ⏳ or rescale prices. `commission` is a fraction of trade value, so translate spreads into that.
4. **All:** set costs explicitly (defaults are often zero), check the trade list by hand for a few trades, and confirm results match a simple pandas version (→ 11.29) on a test case.

**Why it's good:** Speed and convenience; good visualisation; communities and examples.

**Why it's bad / risks:** Defaults that are unrealistic for gold (zero costs, close fills, no financing); black-box behaviour; abandoned projects may break with new Python versions.

**Expert notes:** A common professional workflow: use a vectorised tool for broad, coarse exploration, then re-implement the final candidate in an event-driven engine with realistic fills, costs and financing, and compare.

**Related:** → 11.29 Python & pandas · → 11.27 Parameter robustness · → 19 Automation & trading bots · → 18 Tools, data & APIs

---

## 11.31 — Tools: TradingView strategy tester

**Level:** 🔵 Beginner

**What it is:** TradingView lets you write strategies in its **Pine Script** language and see results instantly on the chart in the **Strategy Tester** panel. It's the most common first backtesting tool for retail gold traders.

**What it's used for:** Quick visual prototyping on any gold feed (e.g. OANDA:XAUUSD, a broker's spot feed, or COMEX:GC1! continuous futures).

**How to use it (and avoid its traps):**
1. **Set costs:** commission and slippage default to zero. Enter realistic values in the strategy's Properties (e.g. slippage in ticks and commission per order).
2. **Know the fill model:** by default, scripts calculate at each bar's close and **orders fill at the next bar's open**. `process_orders_on_close=true` fills at the close instead; only use it if you could genuinely trade at the close.
3. **Intrabar assumptions:** without extra data, the broker emulator guesses the path inside each bar from its OHLC. The **Bar Magnifier** option (paid plans ⏳) uses lower-timeframe data to make stop/target fills more realistic.
4. **Repainting and look-ahead:** `request.security()` calls that pull higher-timeframe data can leak future values (e.g. using `lookahead=barmerge.lookahead_on` without offsetting, or using unconfirmed higher-timeframe bars). TradingView's own help pages warn about strategies "peeking into the future". Test by watching the strategy in real time on a replay or live chart.
5. **Data depth:** the number of historical bars depends on your plan and timeframe ⏳; intraday tests may cover only a short, unrepresentative period.
6. **Feed choice:** spot CFD feeds and COMEX futures give different results (→ 11.3). Test on the one you'll trade.
7. **Export** the trade list and recompute key metrics yourself.

**Why it's good:** Very fast idea-checking, good charts, huge community library.

**Why it's bad / risks:** Easy to fool yourself: zero-cost defaults, repainting indicators, limited history and visually seductive equity curves. Many published "TradingView strategies" with spectacular results suffer from these issues.

**Expert notes:** Treat TradingView as a sketchpad. Once an idea looks promising, re-test it on longer, independent data with your own cost model (→ 11.29), and check that "Recalculate on every tick" / "after order is filled" settings aren't changing historical behaviour.

**Related:** → 11.8 Look-ahead bias · → 11.19 Fill assumptions · → 07 Technical analysis for gold · → 18 Tools, data & APIs

---

## 11.32 — Tools: MetaTrader 5 strategy tester

**Level:** 🟡 Intermediate

**What it is:** **MetaTrader 5 (MT5)**, the trading platform offered by many CFD brokers, includes a Strategy Tester for automated strategies ("Expert Advisors", EAs) written in MQL5. Its **modelling modes** are:
- **Every tick based on real ticks:** uses the broker's recorded tick history. The most accurate and slowest.
- **Every tick:** generates synthetic ticks from 1-minute bars.
- **1 minute OHLC:** only the open, high, low and close of each 1-minute bar.
- **Open prices only:** runs once per bar at its open. Fast but rough.

**What it's used for:** Testing strategies on the exact broker feed and contract specifications you'll trade, including spreads and swap (financing) charges.

**How to use it:**
1. Use rough modes for first screening; **confirm every result in "Every tick based on real ticks"**. MetaTrader's own documentation warns that if results in rough modes look too good, you should test in tick mode. Strategies with tight stops often go from profit to loss when you switch modes.
2. **Spread setting:** use the real/variable spread from tick history where available, not a fixed "current" spread taken during quiet hours.
3. **Check swaps and contract specs:** contract size (often 100 oz per lot for XAU/USD, but brokers differ ⏳), minimum lot, swap rates and triple-swap day.
4. **Use the Forward option** (MT5 can reserve a fraction of the period, e.g. the last third, as forward/out-of-sample) and the **execution delay** setting to simulate latency.
5. **Be careful with the optimiser:** the genetic algorithm can test thousands of combinations quickly, a fast route to overfitting (→ 11.10–11.12). Limit parameters and ranges.
6. **Check history depth:** broker tick history may only cover a few years; download more where possible and check for gaps.

**Why it's good:** Matches your broker's environment closely; includes costs and financing; supports tick-level testing.

**Why it's bad / risks:** Broker tick data varies in quality and length; results differ between brokers. The MQL5 Market is full of EAs with impressive tester reports that are overfitted, use grid/martingale logic, or were tested in rough modes (→ 10.29, 10.30, Section 16).

**Expert notes:** For an EA you're considering buying, ask for a live, verified track record of at least a year and the tester report in real-tick mode with variable spreads; then run it yourself on different brokers' data and on periods the seller didn't show.

**Related:** → 11.19 Fill assumptions · → 19 Automation & trading bots · → 16 Scams, fraud & risks · → 04 Brokers, platforms & trading costs (UK)

---

## 11.33 — Paper trading

**Level:** 🟢 Zero

**What it is:** **Paper trading** (or demo trading) means running a strategy in real time with simulated money, typically on a broker's demo account or a platform's paper-trading mode.

**What it's used for:** Checking that you (or your code) can actually follow the rules in real time, that signals match the backtest, and that the routine fits your life, before risking money.

**How to use it:**
1. Run the *exact* rulebook: same instrument, times, order types and sizing.
2. Log every signal, order, fill, cost and reason, as if live.
3. **Duration:** long enough to see a reasonable number of trades. For an intraday strategy, 1–3 months; for a slow trend strategy, paper trading can't give a statistical answer in any reasonable time; use it mostly to test operations.
4. Compare each paper trade with what the backtest would have done on the same days. Differences point to bugs, ambiguous rules or data issues.
5. Move to small live size (→ 11.34) once operations are smooth.

**Why it's good:** Free; catches rule ambiguities, coding errors and practical problems (time zones, alerts, platform quirks).

**Why it's bad / risks:** Demo fills are often better than live (no real queue, instant fills, sometimes tighter spreads). It doesn't test emotions: losing fake money doesn't feel like losing real money. Some people stay on demo forever; others treat demo results as proof.

**Expert notes:** Paper trading is an operational test, not a statistical one. Professionals typically go from backtest to a short paper or "shadow" period, then to a small live allocation, because only live trading reveals real costs and real behaviour.

**Related:** → 11.34 Live small-size validation · → 13 Trading psychology & discipline · → 20 Routines, checklists & SOPs

---

## 11.34 — Live small-size validation

**Level:** 🟡 Intermediate

**What it is:** Trading the strategy with real money at a deliberately small size, and measuring how live results compare with what the backtest predicted for the same period.

**What it's used for:** The final and most honest gate: real fills, real costs, real emotions.

**How to use it:**
1. **Start small:** e.g. 0.25% risk per trade instead of the planned 1%. Gold's smaller products help (micro and 1-oz futures, small spread-bet stakes, small CFD lots).
2. **Track implementation shortfall:** for every trade, backtest price vs actual fill, assumed cost vs actual cost, and any signals missed. Average these over time.
3. **Set acceptance bands from your backtest/Monte Carlo**, e.g. "live expectancy within the 5th–95th percentile range of simulated 40-trade samples".
4. **Worked example:** backtest expectancy 0.30R per trade with a standard deviation of 1.2R. After 40 live trades, average 0.05R. Standard error = 1.2 ÷ √40 ≈ 0.19R; difference = 0.25R → z ≈ **1.3**. Disappointing, but not yet statistically conclusive. Continue at small size, investigate costs and execution, and predefine the point at which you'd stop (e.g. live drawdown > 1.5× the backtest maximum, or z < −2).
5. **Scale up in steps** (e.g. 0.25% → 0.5% → 1%) only while live results stay within the bands.

**Why it's good:** It's the only test that includes everything. Small size makes mistakes cheap.

**Why it's bad / risks:** Small samples take a long time to be informative; the temptation to scale up after a lucky start (or abandon after an unlucky one) is strong. Very small sizes can have proportionally higher costs (minimum commissions).

**Expert notes:** Professionals monitor **live vs backtest tracking** continuously and investigate any persistent gap; the cause is usually costs, data differences or rule ambiguity rather than "the market changed". Keep running the backtest on new data alongside live trading so you compare like with like.

**Related:** → 11.33 Paper trading · → 11.25 Monte Carlo · → 12 Risk management & position sizing · → 10.33 Choosing your first strategy

---

## 11.35 — Worked example: a full honest test

**Level:** 🟠 Advanced

**What it is:** A complete walk-through of a disciplined test of one gold strategy, from hypothesis to decision. **The result numbers below are illustrative, invented to show how to read and judge a report. They are not real results for gold; run the test yourself on real data.**

**What it's used for:** A template you can copy for your own research journal.

**How to use it:**
1. **Hypothesis (written first):** "Gold exhibits time-series momentum (10.8). A long/flat blend of 1-, 3- and 12-month return signals, volatility-targeted to 10% a year, should beat buy-and-hold gold on a risk-adjusted basis after costs." Falsification: fails if the Final-period net Sharpe is < 50% of Train or ≤ 0, or if it doesn't beat a volatility-matched buy-and-hold benchmark.
2. **Data:** COMEX gold futures, ratio back-adjusted, rolled 5 trading days before first notice, daily, 1980–2026; cross-checked against the LBMA PM price (differences > 0.5% investigated). Interest on cash added using historical US T-bill rates.
3. **Rules:** signal computed at month-end close; trade at the next day's open; position = average of the three signals (each 0 or 1) × (10% ÷ 60-day realised volatility), capped at 2× leverage.
4. **Costs and fills:** micro futures (MGC): 1 tick spread + 1 tick slippage per side + $2.50 commission and fees per contract per side ⏳; gaps filled at the open.
5. **Trials declared:** 5 variants (look-back blends and volatility windows), all logged. Trial count = 5.
6. **Periods (three-gate method, 11.15):** Train 1980–2005 · Check 2006–2015 · Final 2016–2026.
7. **Illustrative results (not real):**

| Period | Strategy net Sharpe | Strategy max DD | Vol-matched buy-and-hold Sharpe | Trades |
|---|---|---|---|---|
| Train 1980–2005 | 0.45 | −19% | 0.05 | 140 |
| Check 2006–2015 | 0.35 | −17% | 0.30 | 60 |
| Final 2016–2026 | 0.22 | −21% | 0.55 | 70 |

   **Real results from this repository:** a real run of this kind of test is in `gold-research/FINDINGS_GOLD.md`. On GLD 2004–2026 (three periods, next-open fills, 0.05% a side), 0 of 30 trend and dip-buying rules beat buy-and-hold on Sharpe in all three periods. Trend filters mainly cut drawdowns rather than adding return. Time of day (276 windows), calendar effects, the gold/silver ratio and real-yield/dollar filters also produced 0 passes.
8. **Judging it:**
   - Final Sharpe 0.22 < 50% of Train (0.225) → **fails gate**, narrowly.
   - Final Sharpe below the volatility-matched buy-and-hold → **fails benchmark**.
   - Significance: t ≈ 0.22 × √11 ≈ 0.73 → indistinguishable from zero over the Final period.
   - Regime check: strategy lost money in the sharp 2026 reversal (late to exit), which explains part of the shortfall.
   - Deflated Sharpe on the Train result with 5 trials: still positive but much less impressive.
9. **Decision:** reject as a standalone *gold-only* strategy. Record it in the journal. Do **not** tweak and rerun Final. Possible next research (new hypothesis, new data): test the same rules on a diversified basket of futures, where the published evidence is stronger (10.8), keeping gold as one component.

**Why it's good:** It shows the discipline that separates research from wishful thinking: pre-declared gates, honest trial count, a real benchmark and a willingness to reject.

**Why it's bad / risks:** It takes time and often ends in "no". That's the point: most ideas should fail.

**Expert notes:** Professionals report failed tests internally because they prevent re-testing the same idea and inflating the trial count later. A strategy that narrowly fails can still be useful as a *component* of a diversified portfolio, but that is a new hypothesis requiring its own test.

**Related:** → 11.15 Three-period gate method · → 10.8 Trend following · → 11.28 Benchmarking · → 11.12 Deflated Sharpe

---

## 11.36 — Red flags & the final checklist

**Level:** 🔵 Beginner

**What it is:** A checklist for judging any backtest, whether yours or one being sold to you.

**What it's used for:** Fast screening of strategy vendors, EA sellers, signal groups and your own work.

**How to use it:**

**Red flags in someone else's backtest:**
1. Smooth equity curve with almost no drawdowns and a very high win rate (often grid/martingale → 10.29–10.30).
2. No mention of spreads, slippage, commissions or financing.
3. Short test period, or a start date at a convenient low.
4. Sharpe above ~2 on a simple daily gold strategy; profit factor above 3 on hundreds of trades.
5. Tested only in rough modes (MT5 "Open prices only"), or a TradingView strategy that repaints.
6. No out-of-sample or live record; "results available on request".
7. Parameters with suspicious precision (e.g. a 37-period MA with a 1.83 × ATR stop).
8. Results shown in % only, with no account size, position size or leverage stated.

**Your own final checklist before going live:**
- [ ] Hypothesis written before testing (11.2)
- [ ] Data source documented, cleaned and cross-checked (11.4–11.7)
- [ ] No look-ahead: signals shifted, release times respected (11.8)
- [ ] Every trial logged; multiple-testing / deflated Sharpe considered (11.10–11.12)
- [ ] Out-of-sample / walk-forward / three-gate method passed (11.13–11.15)
- [ ] Realistic spread, slippage, commission and financing; survives 2× costs (11.16–11.18)
- [ ] Conservative fill assumptions (11.19)
- [ ] Full metrics: CAGR, volatility, Sharpe, max drawdown, expectancy, profit factor, number of trades (11.20–11.23)
- [ ] Significance checked; sample size adequate (11.24)
- [ ] Monte Carlo drawdown range used for sizing (11.25)
- [ ] Results by regime (11.26); parameter plateau, not peak (11.27)
- [ ] Beats a risk-matched buy-and-hold gold benchmark in GBP (11.28)
- [ ] Paper traded, then live at small size with tracking (11.33–11.34)

**Why it's good:** Takes five minutes and filters out most bad strategies and most scams.

**Why it's bad / risks:** Passing every check still doesn't guarantee future profits; markets change.

**Expert notes:** Keep this checklist in your research journal and tick it for every strategy. A strategy that has been honestly tested and *rejected* is a success of the process, not a failure.

**Related:** → 16 Scams, fraud & risks · → 20 Routines, checklists & SOPs · → 10.33 Choosing your first strategy · → 19 Automation & trading bots
