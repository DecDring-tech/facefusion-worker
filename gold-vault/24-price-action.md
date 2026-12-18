# 24 — Price action & market structure

> Everything in "price action" (PA) trading, reading the chart from the raw bars alone: bar anatomy, Al Brooks-style bar-by-bar reading (trend bars, dojis, signal and entry bars, H1/H2 and L1/L2 counts, two-legged pullbacks, wedges, micro channels, measured moves, always-in direction, trading ranges vs trends, breakout mode, failed breakouts, final flags), swing structure, trend lines and channels, support/resistance and role reversal, Sam Seiden-style supply & demand zones, the classic one- and two-bar patterns (pin bars, inside bars, outside bars, engulfing, fakeys, key reversal days), momentum vs exhaustion, volatility contraction and expansion, gaps, round numbers, entries, stops and targets from structure, multi-timeframe and top-down analysis, and how each idea applies to **XAU/USD**. Every concept gets a mechanical definition you can code, and an evidence rating: **(A)** strong independent evidence, **(B)** some or mixed evidence, **(C)** widely used but little evidence, **(D)** myth or unfalsifiable. The section ends with how to test PA ideas and a complete PA trading plan.
> **Not financial advice.** Price action is a way of *describing* the chart, not a proven edge: most PA patterns have never been shown to beat chance after costs, the author statistics quoted in PA books are the authors' own unaudited data, and the tight-stop, leveraged intraday style PA encourages is how most retail gold CFD traders lose money (→ 13.2, 22.22).

**Contents**
24.1 What price action trading is (and what the evidence says) · 24.2 Setting up a clean gold chart for price action · 24.3 Anatomy of a bar: OHLC, body, tails & close location · 24.4 Trend bars, dojis & bar strength · 24.5 Signal bars, entry bars & stop-entry orders · 24.6 Swing points & swing structure (HH/HL/LH/LL) · 24.7 Dow theory roots & the phases of a trend · 24.8 Trend lines & trend channel lines · 24.9 Channels: tight, broad & spike-and-channel · 24.10 Support & resistance: types and how to draw them mechanically · 24.11 Role reversal (polarity) & the breakout retest · 24.12 Round numbers & psychological levels · 24.13 Supply & demand zones (Seiden style): RBR, DBD, RBD, DBR · 24.14 Zone quality: fresh vs tested & "odds enhancers" · 24.15 Bar counting: H1/H2, L1/L2 (and H3/H4) · 24.16 Pullbacks & two-legged corrections · 24.17 Always-in direction · 24.18 Micro channels & signs of a strong trend · 24.19 Wedges, three pushes & parabolic wedges · 24.20 Measured moves · 24.21 Trends vs trading ranges & the market cycle · 24.22 Trading the edges of a trading range · 24.23 Tight trading ranges & barbwire · 24.24 Breakout mode, breakouts & follow-through · 24.25 Failed breakouts, false breaks & traps · 24.26 Final flags · 24.27 Reversals: major trend reversals, double tops/bottoms & second entries · 24.28 Pin bars · 24.29 Inside bars (and ii / iii) · 24.30 Outside bars · 24.31 Engulfing patterns · 24.32 The fakey (inside-bar false break) · 24.33 Key reversal days & outside reversals · 24.34 Momentum vs exhaustion: climaxes & shrinking bars · 24.35 Volatility contraction & expansion: NR4, NR7, inside days, VCP · 24.36 Gaps: classic types, "Brooks gaps" & gold's weekend gaps · 24.37 Pullback entries: a complete rule set · 24.38 Breakout entries & retest entries: a complete rule set · 24.39 Stop placement from structure · 24.40 Targets, the trader's equation & trade management · 24.41 Multi-timeframe alignment & top-down analysis · 24.42 Naked trading (no indicators) · 24.43 Price action on XAU/USD specifically · 24.44 Making price action mechanical: a definitions library · 24.45 Testing price-action ideas honestly · 24.46 The evidence, concept by concept · 24.47 A complete price-action trading plan

---

## 24.1 — What price action trading is (and what the evidence says)

**Level:** 🟢 Zero

**What it is:** **Price action** means making trading decisions from the price bars themselves: their size, where they close, how they overlap, where swings form, and how price behaves at earlier levels. A PA trader typically uses few or no indicators (→ 24.42). The main schools are:
- **Classical chart reading** (Dow theory, Edwards & Magee's *Technical Analysis of Stock Trends*, 1948): trends, support/resistance, patterns (→ 25).
- **Bar-by-bar reading** (Al Brooks: *Reading Price Charts Bar by Bar*, 2009, and the *Trading Price Action* trilogy on trends, trading ranges and reversals, 2012): every bar is judged as a vote for bulls or bears.
- **Supply & demand zones** (Sam Seiden and Online Trading Academy): price leaves "bases" where orders were unfilled and may react on return (→ 24.13).
- **Retail FX "naked" PA** (pin bars, inside bars, fakeys; popularised by educators such as Nial Fuller, and the book *Naked Forex* by Alex Nekritin and Walter Peters, 2012) (→ 24.28–24.32, 24.42).
- **ICT/SMC**, which relabels much of the above with a liquidity story (→ 23).

**What it's used for:** Deciding trend vs range, where to enter, where you are wrong (stop) and where to take profit. Even systematic traders use PA ideas for stops and targets.

**How to use it:**
1. Learn the vocabulary in order: bars (24.3–24.5) → structure (24.6–24.9) → levels (24.10–24.14) → Brooks concepts (24.15–24.27) → bar patterns (24.28–24.36) → entries, stops, targets (24.37–24.41).
2. Write every idea as a mechanical rule (→ 24.44). "A strong bull bar" is not a rule; "body ≥ 60% of range, close in top 20%, range ≥ 1× ATR(20)" is.
3. Test before trusting (→ 24.45). Rate each idea using the A–D scale in 24.46.

**Why it's good:** It works on any market and timeframe, it is cheap (no paid indicators), it forces you to think about where your idea is wrong, and some building blocks have real support: order clustering at support/resistance and round numbers (Osler 2000, 2003; gold: Aggarwal & Lucey 2007 → 24.12), volatility clustering (→ 24.35) and medium-term trend persistence (→ 10.8).

**Why it's bad / risks:** Most PA patterns are loosely defined, so they are easy to see in hindsight and hard to trade in real time. Published evidence on bar patterns is thin and mixed (→ 24.46). Many PA courses quote win rates that are the teacher's own unaudited numbers.

**Expert notes:** Evidence rating for PA *as a whole*: **(C)**. Individual parts range from (A) (volatility clusters) to (D) (any claim that a single pin bar "shows what the banks are doing"). The user's own gold tests (`gold-research/FINDINGS_GOLD.md`) found no simple daily or time-of-day rule that beat buy-and-hold gold after costs; PA rules deserve the same strict test. Brooks himself frames trading as a probability game (the **trader's equation**, → 24.40), not certainty.

**Related:** → 7.1 What TA is · → 7.6 Trend & market structure · → 23.1 ICT & SMC · → 24.46 Evidence · → 25 Pattern encyclopedia

---

## 24.2 — Setting up a clean gold chart for price action

**Level:** 🔵 Beginner

**What it is:** The chart settings that change what bars you see. Two traders looking at "the daily gold chart" can see different bars because of the feed, the time zone of the daily close and Sunday bars.

**What it's used for:** Making your patterns consistent and testable, so that "inside day" means the same thing every day.

**How to use it:**
1. **Feed:** spot XAU/USD from your broker (bid prices on MetaTrader), spot from a data vendor, or COMEX futures (GC/MGC). Spot CFD charts are usually **bid-only**: a buy stop fills at the **ask**, so add the spread (often about $0.20–$0.50 on gold at quiet times ⏳ as of December 2026, wider at news and the daily break → 8.15).
2. **Daily close:** use a **New York 17:00 ET close** (22:00 UK most of the year). Most FX/CFD brokers do this by running server time at GMT+2/GMT+3. This gives five daily bars a week and puts the Sunday evening session into Monday's bar. A midnight-UK close creates a small Sunday bar that distorts inside-day, NR7 and engulfing counts.
3. **Session gaps:** gold spot and COMEX stop for about an hour each day (17:00–18:00 ET; roughly 22:00–23:00 UK, shifting during the US/UK daylight-saving mismatch weeks → 8.3, 8.9). Small gaps can appear at the reopen (→ 24.36).
4. **Timeframes:** pick three, about 4–6× apart (→ 24.41): e.g. daily / 4H / 1H for swings, or 1H / 15m / 5m (or 3m) intraday.
5. **Clean chart:** candles or OHLC bars; optionally one 20-bar EMA (Brooks uses one as a reference for pullbacks and "gap bars"), previous day high/low/close (→ 7.9), and round numbers (→ 24.12).
6. **Scale:** log scale on long-term charts (gold has moved from under $300 to over $5,000 → 7.33).

**Why it's good:** Consistent bars make your rules and journal comparable, and stop you "finding" patterns that only exist on one broker's feed.

**Why it's bad / risks:** Different feeds produce different highs and lows by tens of cents, so a "false break by $0.40" can exist on one platform and not another. Back-testing on a futures feed and trading on a bid-only CFD feed can quietly change your results.

**Expert notes:** Record which feed and close you used in your rulebook (→ 24.47). For intraday bar patterns, a 5-minute bar on gold contains far fewer ticks in the 21:00–01:00 UK lull than at 13:30 UK; bar-size filters based on ATR (→ 24.4) partly handle this. Evidence rating: not applicable (hygiene), but skipping it causes hidden **look-ahead and mismatch errors** in tests (→ 11.6, 11.8).

**Related:** → 7.2 Which gold chart · → 8.3 UK times & DST · → 8.9 COMEX hours · → 11.6 Timezones & daily bars

---

## 24.3 — Anatomy of a bar: OHLC, body, tails & close location

**Level:** 🟢 Zero

**What it is:** Every bar (or candle) has four prices: **open (O), high (H), low (L), close (C)**. From them:
- **Range** = H − L.
- **Body** = |C − O|. A **bull bar** closes above its open; a **bear bar** closes below.
- **Upper tail (wick, shadow)** = H − max(O, C). **Lower tail** = min(O, C) − L.
- **Body %** = body ÷ range.
- **Close location value (CLV)** = (C − L) ÷ (H − L), from 0 (closed on the low) to 1 (closed on the high).

**What it's used for:** Every PA pattern is built from these numbers. The **close** matters most: it is where buyers and sellers agreed at the end of the bar's time.

**How to use it:**
1. Worked example (1H gold bar): O 3,652.40, H 3,661.80, L 3,649.10, C 3,660.30.
   - Range = 3,661.80 − 3,649.10 = **$12.70**.
   - Body = 3,660.30 − 3,652.40 = **$7.90** (bull bar); body % = 7.90 ÷ 12.70 = **62%**.
   - Upper tail = 3,661.80 − 3,660.30 = **$1.50**; lower tail = 3,652.40 − 3,649.10 = **$3.30**. Check: 1.50 + 7.90 + 3.30 = 12.70 ✓.
   - CLV = (3,660.30 − 3,649.10) ÷ 12.70 = 11.20 ÷ 12.70 = **0.88** (closed near the high).
2. Compare the range with ATR (average true range → 7.14). If 1H ATR(20) is $11, this bar is 1.15× normal size: a strong bull bar.
3. Read the tails: a long lower tail means price was pushed down and bought back during the bar; a long upper tail means selling.

**Why it's good:** These five numbers turn vague words ("strong", "rejection", "indecision") into values you can code and test.

**Why it's bad / risks:** A bar is an arbitrary time slice. The same hour split into two 30-minute bars can show a "rejection" pin bar and then a trend bar, or the reverse. Tails on thin-hour gold bars can come from one wide quote.

**Expert notes:** Professionals often think in terms of **where the close is relative to the prior bar** (did it close above the prior high?) rather than the candle's colour. CLV is also the core of the accumulation/distribution line (→ 26). Heikin-Ashi candles change the O and C values and must not be used for PA rules or backtests without care (→ 7.3). Evidence: bar anatomy is a measurement, not a claim; the claims built on it are rated in 24.46.

**Related:** → 7.4 Reading a candlestick · → 7.14 ATR · → 24.4 Trend bars & dojis · → 25 Candlestick encyclopedia

---

## 24.4 — Trend bars, dojis & bar strength

**Level:** 🔵 Beginner

**What it is:** Brooks divides bars into two kinds:
- **Trend bars:** a meaningful body, so one side won that bar. A **bull trend bar** closes well above its open; a **bear trend bar** well below.
- **Dojis / trading-range bars:** small or no body, so neither side won. (In Japanese candlesticks a doji has open ≈ close; Brooks uses the word more loosely for any small-bodied bar.)
A **strong** trend bar has a big body, a close near its extreme, small tails, and an above-average range. Several strong trend bars in a row with little overlap show momentum (→ 24.18); a sudden very large trend bar late in a trend can show exhaustion (→ 24.34).

**What it's used for:** Judging who is in control bar by bar, grading signal bars (→ 24.5) and judging breakout follow-through (→ 24.24).

**How to use it (mechanical definitions; tune and test the numbers):**
1. **Bull trend bar:** C > O and body % ≥ 0.5 and CLV ≥ 0.6. **Bear trend bar:** mirror (C < O, body % ≥ 0.5, CLV ≤ 0.4).
2. **Strong bull trend bar:** bull trend bar **and** body % ≥ 0.6 **and** CLV ≥ 0.8 **and** range ≥ 1.0× ATR(20).
3. **Doji:** body % ≤ 0.25 (strict doji ≤ 0.10).
4. **Overlap:** two bars overlap a lot if the shared price span is ≥ 50% of the smaller bar's range. Heavy overlap = two-sided trading, typical of ranges.
5. **Example:** on 15m gold, ATR(20) = $5.40. Bar O 3,640.10 H 3,647.30 L 3,639.80 C 3,646.90: range 7.50, body 6.80 (91%), CLV = 7.10 ÷ 7.50 = 0.95, range = 1.39× ATR → **strong bull trend bar**.

**Why it's good:** It is the simplest consistent way to read momentum, and it maps directly onto code.

**Why it's bad / risks:** One strong bar means little on its own; in a trading range big bars often reverse (→ 24.22). Big bars at 13:30 UK on US data are news reactions that frequently retrace (→ 24.43).

**Expert notes:** Brooks's rule of thumb is that context beats the bar: a strong bull bar at the top of a trading range is more often a trap than a breakout (→ 24.25). In tests, measure "strength" relative to ATR, because a $10 bar meant far more at $1,300 gold than at $3,600 (→ 7.33). Evidence: the idea that **runs of strong bars carry short-term momentum** is consistent with time-series momentum research on longer horizons (A for monthly horizons → 10.8) but intraday bar-level evidence in gold is unproven: **(C)**.

**Related:** → 24.3 Bar anatomy · → 24.18 Micro channels · → 24.34 Momentum vs exhaustion · → 7.25 Candlestick patterns

---

## 24.5 — Signal bars, entry bars & stop-entry orders

**Level:** 🔵 Beginner

**What it is:**
- **Signal bar:** the bar that sets up a trade (e.g. a bull reversal bar at support). It defines the entry level and usually the stop.
- **Entry bar:** the next bar (or a later one) that trades through the signal bar's extreme and fills your order.
- **Stop-entry order:** a buy stop placed just above the signal bar's high (or a sell stop just below its low), so you only enter if price moves your way (→ 8.18).
Brooks's **good bull reversal signal bar**: a bull body, close in the upper part of the bar, a lower tail about one-third to one-half of the range, little or no upper tail, and not much overlap with the prior bars. (Mirror for bears.)

**What it's used for:** Turning a chart read into an order with a defined risk.

**How to use it:**
1. Wait for the bar to **close**. Never treat a forming bar as a signal (the close can change everything).
2. Example (15m gold at a support zone): signal bar H 3,628.60, L 3,621.20, C 3,627.90, O 3,623.00. Body % = 4.90 ÷ 7.40 = 66%, CLV = 6.70 ÷ 7.40 = 0.91, lower tail 1.80 → a decent bull signal bar.
3. Buy stop 1 tick above the high **plus the spread** on a bid chart: 3,628.60 + 0.10 + 0.30 = **3,629.00**.
4. Protective stop below the signal bar low with a small buffer: 3,621.20 − 0.30 = **3,620.90**. Risk = 3,629.00 − 3,620.90 = **$8.10**.
5. Size: £10,000 account, 1% risk = £100 → spread bet stake = 100 ÷ 8.10 = **£12.35 per $1** (check your broker's point size → 12.8).
6. If the next bar does not trigger, cancel or re-evaluate. If it triggers and immediately reverses below the signal low, that failure is information (→ 24.25).

**Why it's good:** A stop entry adds a small confirmation (price had to move your way), gives a precise stop, and avoids catching falling knives.

**Why it's bad / risks:** You pay a worse price than a limit entry, and in ranges many stop entries trigger at the top of the bar and reverse. Big signal bars mean big stops. Gold's spread widens at the daily break and around data, which triggers stop entries on bid charts that never "looked" triggered.

**Expert notes:** Brooks notes that experienced traders also enter with **limit orders** (fading weak bars in ranges), and that a weak signal bar in a strong trend can still be a good trade, while a perfect-looking reversal bar against a strong trend often fails. Evidence: the stop-entry/limit-entry choice changes win rate and payoff, and only testing on your own rule shows which wins: **(C)**.

**Related:** → 8.17 Market & limit orders · → 8.18 Stop orders · → 12.5 Position size formula · → 24.37 Pullback entries

---

## 24.6 — Swing points & swing structure (HH/HL/LH/LL)

**Level:** 🔵 Beginner

**What it is:** A **swing high** is a bar whose high is above the highs of the bars around it; a **swing low** is the mirror. Comparing successive swings gives **market structure**:
- **Uptrend:** higher highs (HH) and higher lows (HL).
- **Downtrend:** lower highs (LH) and lower lows (LL).
- **Range:** mixed or roughly equal highs and lows.
- **Break of structure (BOS):** a close beyond the last swing in the trend direction. **Change of character (CHoCH):** the first close beyond the last swing *against* the trend (ICT/SMC words for old Dow-theory ideas → 23.8, 23.9).

**What it's used for:** Defining trend objectively, placing stops behind the swing that proves you wrong, and choosing targets at the next swing.

**How to use it (two mechanical swing definitions):**
1. **Fractal swing (N bars):** bar *i* is a swing high if H(i) > H of the N bars before and the N bars after (N = 2 is the Bill Williams fractal; N = 3–5 is less noisy). It is only **confirmed N bars later**: in a backtest you may use it only from bar *i + N* onward, or you create look-ahead bias (→ 11.8).
2. **ATR zigzag:** a swing high is confirmed when price falls k × ATR from the highest high since the last swing low (k = 1.5–3). Fewer, more meaningful swings.
3. **Label structure:** compare each confirmed swing with the previous swing of the same type.
4. **Example (daily gold, illustrative):** swing lows 3,512 → 3,566 → 3,603 and swing highs 3,640 → 3,688 → 3,731: HH/HL, uptrend. A daily **close** below 3,603 = first lower low → CHoCH; stop taking longs until a new HL forms.
5. **Stops:** longs below the last HL, shorts above the last LH, plus a buffer (→ 24.39).

**Why it's good:** Simple, works on any timeframe, and gives a clear invalidation point.

**Why it's bad / risks:** Swing labels depend entirely on N or k. With N = 2 on 5m gold you get dozens of "breaks of structure" a day, most of them noise. Waiting for confirmation means swings are known late.

**Expert notes:** Treat structure as a **risk tool** more than a signal. Professionals more often define trend by lookback return or moving-average slope, which are easier to test (→ 10.8, 10.10). Evidence: medium-term trend persistence is **(A)** across futures including gold (→ 10.8); that a single short-term "BOS" predicts the next move is **(C)** and untested in public studies.

**Related:** → 7.6 Trend & market structure · → 23.5 Swing points · → 23.8 BOS · → 24.7 Dow theory · → 24.44 Definitions library

---

## 24.7 — Dow theory roots & the phases of a trend

**Level:** 🔵 Beginner

**What it is:** **Dow theory** comes from Charles Dow's *Wall Street Journal* editorials (around 1900), later organised by William Hamilton and Robert Rhea (*The Dow Theory*, 1932). Its main ideas, still the base of all structure-based PA:
1. Markets have three trends: **primary** (months to years), **secondary** (corrections lasting weeks to months, often retracing one-third to two-thirds) and **minor** (days).
2. Primary trends have three phases: **accumulation** (informed buying after a fall, little public interest), **public participation** (trend followers join, the fastest part) and **excess/distribution** (public euphoria; informed selling).
3. A trend is assumed to continue **until a definite reversal signal**: in an uptrend, a failure to make a new high followed by a break below the prior low.
4. Averages must confirm each other (originally industrials and rails) and volume should confirm the trend.

**What it's used for:** It is the logic behind HH/HL analysis (→ 24.6), Wyckoff phases (→ 7.31), the Brooks market cycle (→ 24.21) and much of ICT/SMC (→ 23.2).

**How to use it on gold:**
1. Decide the primary trend on weekly/monthly bars (e.g. gold's 2024–January 2026 rise to a ~$5,589 record, then the fall to ~$3,600 by December 2026 ⏳ → 15).
2. Treat daily counter-moves as secondary trends; look for entries when a secondary move ends in the primary direction.
3. "Confirmation" for gold: compare with silver and gold miners, or gold in GBP/EUR, instead of the rails (→ 14). A gold high not confirmed by silver is a weak warning, not a signal (→ 23.40 SMT).
4. Use the "trend continues until reversal" rule as an exit: stay long until a lower high *and* a lower low appear on your chosen timeframe.

**Why it's good:** Simple, logical, and it gave rise to trend following, which has the best evidence in TA.

**Why it's bad / risks:** Signals come late (you give back a lot at turns), the phases are only clear afterwards, and "confirmation" between markets is subjective.

**Expert notes:** Evidence: the core "trends persist" idea is **(A)** for medium-term horizons (→ 10.8); the specific Dow rules have mixed academic tests (e.g. Brown, Goetzmann & Kumar, 1998, *Journal of Finance*, found Hamilton's editorial calls had some value in 1902–1929; treat as historical) **(B)**; the three named phases are descriptive **(C)**.

**Related:** → 7.6 Market structure · → 7.31 Wyckoff · → 10.8 Trend following evidence · → 24.21 Market cycle

---

## 24.8 — Trend lines & trend channel lines

**Level:** 🔵 Beginner

**What it is:** A **trend line** joins two or more swing lows in an uptrend (or swing highs in a downtrend). A **trend channel line** is a parallel line drawn on the other side (through the swing highs in an uptrend). Brooks distinguishes:
- **Trend line break:** the first sign a trend is weakening, not a reversal by itself; it usually leads to a sideways or two-legged move, and often a test of the trend extreme (→ 24.27).
- **Trend channel line overshoot:** price shoots beyond the channel line, then reverses back inside. It often marks a climax and at least a two-legged pullback.
- **Micro trend line:** a line across 2–10 consecutive bars; its breaks give small pullback entries (→ 24.18).

**What it's used for:** Seeing the slope and rhythm of a trend, finding pullback entries at the line, and early warning when the trend loses momentum.

**How to use it (mechanical version):**
1. Take the last two confirmed swing lows L1 (older) and L2 (newer) with L2 > L1 (uptrend). Line value at bar t: P(t) = L1 + (L2 − L1) × (t − t1) ÷ (t2 − t1).
2. The line is **valid** only while no close is below it. A **third touch** (a low within 0.25× ATR of the line that holds) makes it more watched, not necessarily more reliable.
3. **Break:** a close below P(t) by more than 0.25× ATR.
4. **Channel line:** through the highest high between L1 and L2, parallel to the trend line.
5. **Example (4H gold):** lows 3,580 at bar 0 and 3,610 at bar 20 → slope $1.50 per bar. At bar 36 the line is at 3,610 + 16 × 1.50 = **3,634**. A pullback low of 3,636 that holds is a "touch"; a 4H close at 3,628 (6 below, ATR $20 → 0.3× ATR) is a break.

**Why it's good:** Quick to draw, visible to many traders, and a break forces you to reassess.

**Why it's bad / risks:** Very subjective: wicks vs closes, which two points, log vs linear scale all change the line. Lines drawn after the fact always look good. Many breaks fail and the trend resumes.

**Expert notes:** Steep lines break sooner; Brooks suggests redrawing as the trend flattens (fan lines). On long gold charts use a log scale. Evidence: no strong independent evidence that trend-line breaks predict reversals; Marshall, Cahan & Cahan (2008) found that classic rule families on commodity futures did not survive data-snooping correction → **(C)**.

**Related:** → 7.23 Trendlines & channels · → 24.9 Channels · → 24.27 Reversals · → 23.15 Trendline liquidity

---

## 24.9 — Channels: tight, broad & spike-and-channel

**Level:** 🟡 Intermediate

**What it is:** A **channel** is a trend that moves between a trend line and a channel line. Brooks grades them:
- **Tight channel:** small pullbacks, bars mostly in one direction, little overlap. Behaves like a strong trend: trade only with it.
- **Broad channel:** deep pullbacks with lots of overlap; behaves partly like a trading range: you can buy low and sell high inside it.
- **Spike and channel:** a strong burst (the **spike**: several big trend bars) followed by a slower, overlapping channel in the same direction. Brooks's view: the channel usually ends up being retraced back to around its **start** (where the channel began after the spike), and the market often becomes a trading range there.

**What it's used for:** Choosing tactics: tight channel = only with-trend entries; broad channel = both ways; late spike-and-channel = expect a range and a test of the channel's start.

**How to use it:**
1. **Measure channel quality:** over the last 20 bars, count the share of bars that overlap the previous bar by more than 50%, and measure the average pullback depth as a share of the prior leg. Tight: pullbacks < 30% of the prior leg and few overlapping bars. Broad: pullbacks > 50%.
2. **Spike detection:** ≥ 3 consecutive trend bars in one direction, total move ≥ 2× ATR(20), little overlap (→ 24.18).
3. **Example (1H gold after US CPI at 13:30 UK):** spike from 3,602 to 3,641 in three 1H bars (ATR $12 → 3.25× ATR). Then a slow channel up to 3,668 over 14 hours with frequent overlapping bars. Spike-and-channel view: the channel start is around 3,641–3,645, so a reversal from the top targets that zone: a potential $23–27 move.
4. Take only with-trend trades in tight channels; in broad channels fade the edges with smaller targets.

**Why it's good:** It gives a frame for what kind of trend you are in, which changes how you trade far more than any single bar.

**Why it's bad / risks:** Channels are clear only in hindsight; a tight channel can become broad without warning, and the "return to the channel start" is Brooks's observation, not a measured statistic.

**Expert notes:** Channels on gold often follow a macro shock (rate surprise, geopolitical event) as positions are rebuilt. Evidence: Brooks's probabilities for channels are his own estimates from experience, not published data → **(C)**. The spike-and-channel behaviour can be event-studied on your data (→ 24.45).

**Related:** → 24.8 Trend lines · → 24.18 Micro channels · → 24.21 Market cycle · → 24.34 Climaxes

---

## 24.10 — Support & resistance: types and how to draw them mechanically

**Level:** 🔵 Beginner

**What it is:** **Support** is a price area where falls have stopped before; **resistance** is where rises have stalled. Common types:
- **Horizontal swing levels:** prior swing highs/lows, especially ones with several touches or sharp reactions.
- **Reference levels:** previous day/week/month high, low and close; session highs/lows (Asia, London) (→ 7.9).
- **Round numbers** (→ 24.12).
- **Dynamic levels:** moving averages, trend lines, VWAP (→ 7.17).
- **Volume-based levels:** high-volume nodes, value-area edges (→ 7.19, 27).
- **Zones** from supply & demand bases (→ 24.13).
Why levels can work: orders really do cluster at visible levels (take-profits and limit orders at them, stop orders just beyond them), and traders anchor on prices they remember.

**What it's used for:** Entries, stops and targets, and deciding whether a breakout has room to run.

**How to use it (mechanical version):**
1. Find confirmed swing highs/lows on the timeframe (→ 24.6).
2. **Cluster** them: sort the swing prices; group any within a tolerance of 0.25× daily ATR. With daily ATR $55, tolerance ≈ **$14**.
3. Score each cluster: touches (+1 each), sharpness of reaction (move away ≥ 1× ATR within 5 bars: +1), recency (touched in the last 60 days: +1), round number inside the zone (+1).
4. Keep the top 3–6 zones above and below price. Zone = from the lowest to the highest price in the cluster, padded by 0.1× ATR.
5. **Example:** daily swing highs at 3,702, 3,709 and 3,698 over two months → zone **3,693–3,714** (cluster 3,698–3,709 padded by ~$5.50), score 3 touches + round number 3,700 + recent = 5.

**Why it's good:** There is real evidence behind the order-clustering mechanism. Osler (2000, *FRBNY Economic Policy Review*) found that support/resistance levels published by FX firms predicted intraday trend interruptions better than chance; Osler (2003, *Journal of Finance*) found take-profit orders cluster at round numbers and stop-loss orders just beyond them in a bank's FX order book.

**Why it's bad / risks:** In hindsight every level looks perfect. Obvious levels attract stops, so price often spikes through before reversing (→ 24.25, 8.22). A "level held" story ignores all the levels that broke.

**Expert notes:** Treat a level as where something is **likely to happen**, then let the bars decide which way. Log every level you draw and whether it held, broke, or false-broke (→ 24.45). Evidence rating: **(B)** for "price reacts more than chance at well-known levels" (Osler's FX evidence; gold round numbers → 24.12); **(C)** for any specific drawing method.

**Related:** → 7.7 Support & resistance · → 7.9 Previous highs/lows · → 24.11 Role reversal · → 24.13 Supply & demand · → 27 Volume profile

---

## 24.11 — Role reversal (polarity) & the breakout retest

**Level:** 🔵 Beginner

**What it is:** **Role reversal** (or **polarity**): once resistance is broken, it often acts as support on the way back, and broken support often acts as resistance. The return to the broken level is a **retest** ("break and retest", "SR flip"). The usual explanation: traders who sold at resistance and were wrong want to buy back near their entry; traders who missed the breakout place buy orders there.

**What it's used for:** Entering a breakout at a better price with a tighter stop (→ 24.38), and judging whether a breakout is real (a retest that holds supports it; a close back inside the old range suggests a failed breakout → 24.25).

**How to use it (mechanical version):**
1. **Breakout:** a close above resistance zone top Z_top by ≥ 0.25× ATR.
2. **Retest window:** within the next M bars (e.g. 20), price trades back to within 0.25× ATR of Z_top.
3. **Hold:** no close below the zone bottom Z_bot during the retest.
4. **Entry:** buy stop above the high of the first bull signal bar (→ 24.5) in the retest area; stop below the retest low or below Z_bot, whichever is further, plus a buffer.
5. **Example (1H gold):** resistance zone 3,646–3,652. Breakout close 3,661 (1H ATR $11; 3,661 − 3,652 = 9 ≥ 2.75 ✓). Six bars later price dips to 3,653.80 and forms a bull bar with H 3,658.40. Buy stop 3,658.80 (spread included); stop 3,645.00 (below Z_bot 3,646 with a $1 buffer); risk **$13.80**. Target: the next resistance at 3,688 → reward 29.20 = **2.1R**.
6. If price closes back below 3,646, the breakout has failed: no long; consider the failed-breakout short (→ 24.25).

**Why it's good:** Better price than chasing, a logical stop, and a built-in test of the breakout's strength.

**Why it's bad / risks:** The strongest breakouts often **never retest**; waiting means missing them (a selection problem: you get filled mainly on weaker breakouts). Deep retests that undercut the level are common on gold around news.

**Expert notes:** Brooks: in strong breakouts the first pullback is often shallow and may not reach the level ("breakout gap" → 24.36); in weak ones the retest is deep. Compare both rules on your data: "buy the breakout close" vs "buy the retest". Evidence: polarity is consistent with Osler's order-clustering work (**B** for the mechanism); retest entries as a profitable rule on gold are untested publicly → **(C)**.

**Related:** → 24.10 Support & resistance · → 24.24 Breakouts · → 24.25 Failed breakouts · → 24.38 Breakout & retest entries · → 23.25 Breaker blocks

---

## 24.12 — Round numbers & psychological levels

**Level:** 🔵 Beginner

**What it is:** Prices ending in 00 or 50 (e.g. $3,600, $3,650) and especially "big figures" ($3,500, $4,000, $5,000) attract attention, media headlines, option strikes and resting orders. In gold, the $10 and $25 marks matter for intraday traders; the $50 and $100 marks for swing traders.

**What it's used for:** Setting targets just *before* round numbers, placing stops *beyond* them (not on them), and expecting reactions or accelerations around them.

**How to use it:**
1. Mark the nearest $50 and $100 levels above and below price; intraday, add $10 marks.
2. **Targets:** exit longs a little below a round number (e.g. $3,698 rather than $3,700), because take-profit orders cluster *at* the number.
3. **Stops:** put stops beyond the number plus a buffer (e.g. below $3,595 rather than $3,599 for a long above $3,600), because stop orders cluster just beyond it and get swept.
4. **Breaks:** a clean close through a big figure can accelerate as stop orders trigger (Osler's finding in FX). Combine with the breakout and retest rules (→ 24.24, 24.38).
5. **Example:** long from 3,628 with a structure stop at 3,601 → move it to **3,594** (below the $3,600 cluster). Target 3,697 instead of 3,700. Risk 34, reward 69 ≈ **2.0R**.

**Why it's good:** This is one of the best-supported PA ideas. **Osler (2003, *Journal of Finance*)** found that in a large bank's FX order book, take-profit orders clustered at round numbers and stop-loss orders just beyond them, which helps explain why trends tend to reverse at round numbers and speed up after crossing them. **For gold, Aggarwal & Lucey (2007, *Review of Financial Economics*)** found that round-number levels acted as barriers affecting the conditional mean and variance of gold prices; later work by Lucey & O'Connor reported barrier effects for gold but not significant ones for silver.

**Why it's bad / risks:** Everybody knows about round numbers, so the effect is a tendency, not a wall; gold blows through big figures on macro news (e.g. the rally through $4,000 and $5,000 in 2025–26 ⏳). Academic barrier effects are statistical and small relative to retail CFD costs.

**Expert notes:** Use round numbers mainly to **adjust** stops and targets, not as stand-alone entries. Combine with option-strike information where available (large COMEX open interest at a strike → 8.11). Evidence rating: **(B)**: real, documented, modest.

**Related:** → 7.8 Round numbers · → 8.11 Options expiry & strikes · → 8.22 Stop runs · → 24.39 Stop placement

---

## 24.13 — Supply & demand zones (Seiden style): RBR, DBD, RBD, DBR

**Level:** 🟡 Intermediate

**What it is:** **Supply & demand (S/D) zone trading** was popularised by Sam Seiden and Online Trading Academy (OTA). The idea: where price left an area fast, buyers and sellers were badly out of balance, and unfilled orders may still sit there. The area is drawn from the **base** (a small cluster of small, overlapping bars just before the fast move). Four shapes, named by the move into the base, the base, and the move out:
- **Rally–Base–Rally (RBR):** demand zone in an uptrend (continuation).
- **Drop–Base–Rally (DBR):** demand zone at a turn (reversal).
- **Drop–Base–Drop (DBD):** supply zone in a downtrend (continuation).
- **Rally–Base–Drop (RBD):** supply zone at a turn (reversal).
The **demand zone** is drawn from the lowest low of the base (the "distal" line) to the highest body (or high) of the base (the "proximal" line); supply mirrors it.

**What it's used for:** Placing limit entries where price may turn, with stops just beyond the distal line. It is close to ICT's order block (→ 23.23) and Wyckoff's areas of accumulation/distribution (→ 7.31).

**How to use it (mechanical version):**
1. **Leg-out:** find a strong move: ≥ 2 consecutive trend bars (→ 24.4) totalling ≥ 2× ATR(20), or one bar ≥ 1.5× ATR with body % ≥ 0.6.
2. **Base:** the 1–6 bars immediately before the leg-out, each with range ≤ 0.6× ATR (small, "boring" bars). If more than 6 bars, it is a range, not a base.
3. **Leg-in:** the move before the base decides the label (rally or drop of ≥ 1× ATR).
4. **Zone (demand):** distal = lowest low of the base; proximal = highest of the base candle bodies.
5. **Entry:** limit buy at the proximal line on the **first** return; stop = distal − buffer (0.1–0.25× ATR); target ≥ 2R or the next opposing zone.
6. **Example (1H gold, DBR):** price drops from 3,640 to 3,612, then four small bars (ranges $3–5, ATR $11) between 3,610.20 and 3,616.40 (highest body top 3,615.30), then three bull bars to 3,641. Demand zone **3,610.20–3,615.30**. Limit buy 3,615.30; stop 3,610.20 − 1.50 = 3,608.70; risk **$6.60**. Next supply zone at 3,639 → reward 23.70 = **3.6R**.

**Why it's good:** Clear, rules-friendly zones, tight stops and large reward-to-risk on paper. The logic (fast departure = imbalance) is sensible.

**Why it's bad / risks:** High R:R comes with a low hit rate: limit orders fill most reliably when the zone is about to fail (adverse selection: the strongest moves never come back to fill you). Zones are everywhere on lower timeframes. The "unfilled institutional orders" story is not provable on a spot CFD chart.

**Expert notes:** The RBR/DBD/RBD/DBR names come from OTA-style teaching (exact authorship among OTA instructors is not documented in sources I found). Evidence: no peer-reviewed tests of S/D zones that I could find; the concept overlaps with support/resistance, so its **mechanism** is partly (B), but S/D zones as a trading rule are **(C)**. Test first-touch limit entries vs stop entries after a reaction bar (→ 24.45).

**Related:** → 24.14 Zone quality · → 23.23 Order blocks · → 7.31 Wyckoff · → 24.10 Support & resistance

---

## 24.14 — Zone quality: fresh vs tested & "odds enhancers"

**Level:** 🟡 Intermediate

**What it is:** Seiden and OTA grade zones with a checklist they call **odds enhancers**. OTA's full list is for members, but Seiden's public articles describe these core factors:
- **Strength of departure:** how fast and far price left the zone. A fast move away implies a bigger imbalance.
- **Time at the level:** the fewer bars in the base, the better (where supply and demand are most out of balance, little trading happens).
- **Freshness:** a zone that has never been revisited is "fresh". Each revisit is assumed to use up orders and weaken it; first touch is best.
- **Profit margin / reward-to-risk:** room to the opposing zone.
- **Bigger picture:** the zone lines up with the higher-timeframe trend and location (buying demand low in a higher-timeframe range, not high).

**What it's used for:** Filtering the many zones a chart produces down to a few worth trading.

**How to use it (a scoring version you can code; points are your own choice and must be tested):**
1. Departure: leg-out ≥ 3× ATR within 5 bars = 2 points, ≥ 2× ATR = 1.
2. Time: base of 1–2 bars = 2, 3–4 bars = 1, 5–6 = 0.
3. Freshness: untouched = 2, touched once = 1, more = 0 (drop it).
4. Reward-to-risk to the next opposing zone ≥ 3R = 2, ≥ 2R = 1.
5. Higher-timeframe trend aligned (→ 24.41) = 2, neutral = 1, against = 0.
6. Trade only zones scoring ≥ 7 of 10.
7. **Example:** the 3,610–3,615 demand zone in 24.13: departure 3,612 → 3,641 = $29 ≈ 2.6× ATR (1 point), 4-bar base (1), fresh (2), 3.6R (2), daily trend down (0) → **6/10: skip** or take at half size.

**Why it's good:** Forces you to say *why* one zone is better than another, and creates fields you can record and test one by one.

**Why it's bad / risks:** Hand-picked point systems are easy to overfit; each extra criterion reduces the sample size. "Freshness" conflicts with role reversal (→ 24.11), where a tested level is supposed to be stronger. Both cannot be generally true; data decides.

**Expert notes:** Note the contradiction in PA folklore: S/R traders say "the more touches, the stronger"; S/D traders say "the more touches, the weaker" (orders used up); breakout traders say "the more touches, the more likely to break". Your own touch-count statistics (→ 24.45) resolve this for gold. Evidence: **(C)**; no independent tests found.

**Related:** → 24.13 Supply & demand zones · → 24.10 Support & resistance · → 24.41 Multi-timeframe · → 11.10 Overfitting

---

## 24.15 — Bar counting: H1/H2, L1/L2 (and H3/H4)

**Level:** 🟡 Intermediate

**What it is:** Brooks's method for counting attempts to end a pullback:
- In a **bull** trend or range, during a pullback (bars making lower highs), the first bar whose **high goes above the prior bar's high** is a **High 1 (H1)**. If the pullback then continues lower and later another bar goes above its prior bar's high, that is a **High 2 (H2)**, and so on (H3, H4).
- In a **bear** trend, mirror it: the first bar whose **low goes below the prior bar's low** during a bounce is a **Low 1 (L1)**, then **L2**, etc.
- An **H2** is the end of a **two-legged pullback** (→ 24.16), the most common pullback shape. **H3** often forms a **wedge bull flag**; **H4** suggests the bull trend may have become a trading range.
Brooks's general view: H1s are good buys in strong trends; H2s are the standard pullback buys in normal trends; in trading ranges, H2s near the bottom are buys and H2s near the top are traps.

**What it's used for:** Timing with-trend entries, and recognising when "buy the dip" has stopped working.

**How to use it (mechanical counter):**
1. Context first: only count highs in a bull trend (e.g. HH/HL on the trading timeframe, price above a rising 20-EMA), lows in a bear trend.
2. Pullback starts when a bar makes a high below the prior bar's high after a swing high.
3. Count +1 each time a bar's high > prior bar's high **after** at least one bar made a lower low than the previous count's bar. Reset the count when price makes a new trend high.
4. **Entry:** buy stop 1 tick above the H2 signal bar (the bar *before* the bar that triggers), stop below the pullback low.
5. **Example (5m gold, bull trend):** high 3,678.00; pullback. Bar A's high 3,671.20 exceeds its prior bar's high = **H1** (fails; price makes a lower low at 3,666.40). Bar B (signal bar: H 3,669.80, L 3,666.40, bull close) → buy stop at **3,670.10** incl. spread = **H2**. Stop 3,666.10 (low minus $0.30); risk **$4.00**. First target the prior high 3,678 = $7.90 = **2.0R**.

**Why it's good:** Turns "wait for a pullback" into a countable, codeable sequence; recognises that most pullbacks have two legs.

**Why it's bad / risks:** In tight ranges and late trends, H2s fail repeatedly. Counting conventions differ (whether inside bars count, how to reset), so two traders' "H2" can differ.

**Expert notes:** Brooks gives probabilities for these setups as estimates from his experience (often around 60% for good with-trend H2s in his writing); they are not backtested statistics. Bar counts are fully mechanical, so they are easy to test across sessions and timeframes on gold. Evidence: **(C)** until tested.

**Related:** → 24.16 Pullbacks · → 24.19 Wedges · → 24.37 Pullback entries · → 24.44 Definitions library

---

## 24.16 — Pullbacks & two-legged corrections

**Level:** 🟡 Intermediate

**What it is:** A **pullback** is a temporary move against the trend. Key ideas:
- **Two-legged pullbacks (ABC):** leg A against the trend, a small with-trend bounce B, and a second leg C, often roughly equal to A. Ends with an H2 or L2 (→ 24.15). Elliott wave calls this a zigzag (→ 7.30).
- **Depth:** shallow pullbacks (< 38% of the prior leg) show strength; deep ones (> 62%) suggest a weakening trend or a range. Fibonacci ratios are a convention, not a law (→ 7.21).
- **The 20-EMA test:** in strong trends, pullbacks often stall near the 20-bar EMA. Brooks's **20 moving average gap bar**: after a long time with every bar's low above the EMA (in a bull trend), the first bar entirely below the EMA usually gets bought, but it often signals the end of the strongest phase.
- **Time pullback:** price goes sideways instead of retracing; a sign of a very strong trend.

**What it's used for:** Entering with the trend at a better price, with a stop beyond the pullback.

**How to use it:**
1. Measure the prior leg: from the pullback's start swing low to the swing high.
2. Track depth: retracement % = (swing high − current low) ÷ (swing high − swing low).
3. Prefer entries when depth is 30–62%, the second leg has formed (H2/L2), and the signal bar closes back in the trend direction.
4. **Example (1H gold, bull leg 3,590 → 3,650 = $60):** leg A down to 3,628 (37%), bounce to 3,638, leg C down to 3,621 (48% retracement; C = 17 vs A = 22). H2 bull signal bar at 3,621–3,629. Buy stop 3,629.40; stop 3,619.50; risk **$9.90**; target retest 3,650 (2.1R) then a measured move (→ 24.20): 3,621 + 60 = **3,681**.
5. Abandon the idea if the pullback breaks below the start of the leg (3,590) or makes a third leg (→ 24.19, possible wedge or range).

**Why it's good:** Pullback entries in an established trend combine the best-supported TA idea (trend persistence) with a tight, logical stop.

**Why it's bad / risks:** You cannot know in advance which pullback becomes a reversal. Deep pullbacks with strong bear bars are often the start of a new trend, not a dip.

**Expert notes:** Professional trend followers often do the opposite of PA traders: they buy breakouts, not pullbacks, because pullback rules miss the strongest trends. A useful test is to compare "buy H2 pullbacks only when the daily trend is up" against "buy breakouts of 20-day highs" on the same gold data, with the same risk. Evidence: the trend part is **(A)** at medium horizons; the specific pullback shape and Fibonacci depths are **(C)**.

**Related:** → 24.15 Bar counting · → 24.37 Pullback entries · → 7.21 Fibonacci · → 10.8 Trend following

---

## 24.17 — Always-in direction

**Level:** 🟡 Intermediate

**What it is:** Brooks's **always-in** concept: if you had to be in the market all the time, either long or short, which would you be? The market is **always-in long (AIL)** or **always-in short (AIS)**. It flips when there is a clear, strong move in the other direction, typically a strong breakout with follow-through (two or more consecutive strong trend bars, or one big trend bar that closes beyond an important level) or a clear reversal pattern. If you cannot tell, the market is in a trading range, and Brooks advises mainly fading extremes there.

**What it's used for:** A simple top-level bias for each chart: take with-trend setups in the always-in direction and be very selective against it.

**How to use it (mechanical approximation):**
1. Start AIL if the last swing structure is HH/HL, AIS if LH/LL.
2. Flip to AIS when **two consecutive strong bear trend bars** (→ 24.4) close below the last swing low, or when one bear bar with range ≥ 2× ATR closes below it.
3. Flip back to AIL by the mirror rule.
4. Mark "unclear" if there were ≥ 2 flips in the last 20 bars: treat as a trading range (→ 24.22).
5. **Example (15m gold, ATR $5):** AIL from 08:00 UK. At 13:30 UK on US data, two bear bars close at 3,634.20 and 3,628.90, both below the last swing low 3,636.50, both body % > 0.6 and CLV < 0.2 → **flip to AIS**. Now look only for L1/L2 shorts until a mirror flip.

**Why it's good:** It removes a lot of second-guessing and stops you buying every "cheap" price in a downtrend.

**Why it's bad / risks:** Flips happen late (after the strong move), whipsaw in ranges, and on gold news bars a two-bar flip can reverse within the hour.

**Expert notes:** The always-in rule is essentially a **trend-following state machine**, which is why it is worth testing: compare it to a simple Donchian or moving-average state (→ 10.10, 10.11). Brooks's own definition includes judgement (e.g. "a reasonable trader would see"), so any mechanical version is an approximation. Evidence: **(C)** for the PA version; the underlying trend-following idea is **(A)** at slower horizons, unproven intraday on gold.

**Related:** → 24.21 Market cycle · → 24.24 Breakouts · → 10.10 MA crossovers · → 10.11 Donchian & Turtle

---

## 24.18 — Micro channels & signs of a strong trend

**Level:** 🟡 Intermediate

**What it is:** A **micro channel** (Brooks) is a run of bars where a trend line across them is touched or nearly touched by almost every bar and no pullback breaks it. A **bull micro channel**: each bar's low is at or above the prior bar's low (no bar trades below the previous low); a **bear micro channel**: each bar's high is at or below the prior high. The first break of a micro channel usually gets bought (in a bull) because the trend is strong.
Other **signs of a strong trend** in Brooks's description: gaps between bars or between swing points; consecutive trend bars with small tails; small, sideways pullbacks; failed reversal attempts; trend bars closing beyond the prior bar's extreme; few or no bars against the trend.

**What it's used for:** Recognising when **not** to fade, and when H1 (first pullback) entries are reasonable (→ 24.15).

**How to use it (mechanical):**
1. Bull micro channel length = number of consecutive bars with L(i) ≥ L(i−1) (allow a tolerance of 0.05× ATR).
2. Strong if length ≥ 5 and the net move ≥ 2× ATR.
3. **Trend strength score** over the last 20 bars: (% of bars closing above the prior close) + (% of bull trend bars) − (% of bars overlapping the prior bar > 50%). Higher = stronger. Calibrate thresholds on your data.
4. **Rule:** while a bull micro channel is intact, do not short. After its first break, buy the H1 if the trend score is high.
5. **Example (5m gold, ATR $2.80):** seven bars in a row with rising lows from 3,612.40 to 3,629.10 (a $16.70 move ≈ 6× ATR). First bar to trade below the prior low dips to 3,627.30 and closes as a bull bar at 3,628.80 (H 3,629.60). Buy stop 3,629.90; stop 3,626.90; risk $3.00.

**Why it's good:** It keeps you on the right side of strong momentum, where many PA traders lose by trying to pick tops.

**Why it's bad / risks:** Micro channels also end in climaxes (→ 24.34); the first pullback after a long micro channel can become a sharp reversal. On gold, micro channels often happen during a news push and stop abruptly when the flow finishes.

**Expert notes:** A micro channel is a bar-level version of momentum: autocorrelated, one-directional order flow, for example a large buyer working an order or a stop cascade. Evidence: very short-horizon momentum vs reversal in gold intraday is not established in public research that I found → **(C)**.

**Related:** → 24.4 Trend bars · → 24.9 Channels · → 24.34 Momentum vs exhaustion · → 27 Order flow

---

## 24.19 — Wedges, three pushes & parabolic wedges

**Level:** 🟡 Intermediate

**What it is:** A **wedge** in Brooks's sense is **three pushes** in the same direction, each usually a little weaker, often inside converging lines. A **wedge top** (three pushes up) suggests a reversal or at least a two-legged pullback; a **wedge bottom** mirrors it. A **wedge pullback** (three small pushes against the trend, i.e. H3/L3) often ends a pullback in a trend. A **parabolic wedge** is three pushes with accelerating slope: a climax that often leads to a sharp, deep correction. The harmonic "three drives" pattern is the same idea with Fibonacci ratios added (→ 25).

**What it's used for:** Spotting exhaustion and fading it with a defined stop beyond the third push.

**How to use it (mechanical):**
1. Find three consecutive confirmed swing highs P1 < P2 < P3 (bull wedge top) with swing lows between them.
2. Optional "loss of momentum" filter: the leg into P3 is shorter than the leg into P2, or bars in the third push are smaller (average body % lower).
3. **Entry:** sell stop below the low of a bear signal bar at or after P3; or sell on the break of the line through the two intervening swing lows.
4. **Stop:** above P3 plus a buffer. **Targets:** first the start of the third push (the low between P2 and P3), then the start of the wedge.
5. **Example (1H gold):** P1 3,684, P2 3,697, P3 3,703 (legs: 3,668 → 3,697 = 29; 3,681 → 3,703 = 22: weaker). Bear signal bar low 3,696.80 → sell stop 3,696.70; stop 3,705.50; risk **$8.80**. Target 1 = 3,681 (15.70 = 1.8R); target 2 = 3,668.

**Why it's good:** Gives a structured, testable way to fade a tired trend, with a small stop at the extreme.

**Why it's bad / risks:** Many "wedges" become a fourth or fifth push in a strong trend (gold's 2025–26 rally made repeated new highs). Fading strength is where PA traders lose most often when the trend is strong.

**Expert notes:** Brooks stresses that a wedge **reversal** needs context: a strong opposite signal bar, an overshoot of the channel line (→ 24.8), and ideally a trading-range environment. In a strong trend, he expects a wedge top to lead only to a pullback. Evidence: no independent test I know of → **(C)**. Bulkowski publishes statistics for rising/falling wedges (classical, converging-line version) in his *Encyclopedia of Chart Patterns*; those are his own data on US stocks, not gold.

**Related:** → 24.8 Trend channel lines · → 24.34 Climaxes · → 24.27 Reversals · → 25 Pattern encyclopedia

---

## 24.20 — Measured moves

**Level:** 🟡 Intermediate

**What it is:** A **measured move (MM)** projects a target from a previous move:
- **Leg 1 = leg 2 (AB = CD):** after a pullback, the second leg is projected to equal the first. Target = pullback end + leg 1 length.
- **Range height:** a breakout from a trading range is projected by the range height. Target = breakout level + height.
- **Measuring gap (Brooks):** the midpoint of a gap between a breakout point and the first pullback is often roughly the middle of the move, so the move is projected by mirroring (→ 24.36).
- **Classical pattern targets:** head-and-shoulders, flags and triangles use height-based projections (→ 25).

**What it's used for:** Setting profit targets and judging whether a trade has enough reward for its risk (→ 24.40).

**How to use it:**
1. **Leg 1 = leg 2:** leg 1 3,580 → 3,660 ($80). Pullback ends at 3,620. MM target = 3,620 + 80 = **3,700**.
2. **Range height:** range 3,600–3,640 ($40). Close above 3,640 → target 3,640 + 40 = **3,680**; downside break target 3,560.
3. Use the MM as a place to take some or all profit, and as a filter: if the stop is $20 away and the MM gives only $25, the trade is only 1.25R before costs.
4. Adjust for obstacles: if a big figure or resistance sits before the MM, target just before it (→ 24.12).

**Why it's good:** Objective, quick, and better than arbitrary targets. It ties targets to the market's own recent volatility.

**Why it's bad / risks:** Price often falls short or overshoots; trends can run several MMs. A fixed MM target can cut off your biggest winners (which pay for all the losers in trend trading).

**Expert notes:** A neutral way to see MMs: recent leg size is a proxy for current volatility, so an MM target is similar to an ATR-multiple target. Test MM exits against ATR targets and trailing stops on the same entries (→ 12.28). Evidence: **(C)**; Bulkowski's pattern-target hit rates are his own data on stocks.

**Related:** → 24.40 Targets & management · → 7.21 Fibonacci extensions · → 25 Pattern targets · → 12.24 Reward-to-risk

---

## 24.21 — Trends vs trading ranges & the market cycle

**Level:** 🟡 Intermediate

**What it is:** Brooks describes a repeating **market cycle**:
1. **Breakout (spike):** strong trend bars, little overlap; the market is clearly always-in one way.
2. **Channel:** the trend continues more slowly, with pullbacks and overlap.
3. **Trading range:** two-sided trading; bulls buy low, bears sell high. Ranges eventually break out, and the cycle repeats.
He also notes that most of the time most charts are in some form of trading range (broad channels behave like ranges), which is why he expects most breakout attempts to fail (→ 24.25).

**What it's used for:** Choosing the right playbook. In trends: buy pullbacks / sell rallies, hold for bigger moves. In ranges: buy low, sell high, take quick profits, expect breakouts to fail.

**How to use it (a mechanical regime filter; choose one and test):**
1. **Overlap ratio:** share of the last 20 bars that overlap the prior bar by > 50%. High (> 60%) = range-like.
2. **Efficiency ratio (Kaufman):** |close(t) − close(t−20)| ÷ sum of |close(i) − close(i−1)| over 20 bars. Near 1 = trend, near 0 = range.
3. **ADX** (→ 26): above ~25 often used for trend, below ~20 for range (conventions, not laws).
4. **Price vs range:** inside the high-low of the last N bars with no new extreme in M bars = range.
5. **Example:** over 20 1H gold bars the net move is $14 and the sum of absolute bar-to-bar moves is $112 → efficiency ratio = 14 ÷ 112 = **0.125**: range mode → use range tactics (→ 24.22).

**Why it's good:** Matching tactics to regime is one of the few broad rules most experienced traders agree on.

**Why it's bad / risks:** Regimes are known clearly only afterwards; any filter lags and flips at the worst moments. Tuning a regime filter to past data is an easy way to overfit.

**Expert notes:** Volatility regimes are strongly persistent (**A**, volatility clustering → 24.35), so "quiet stays quiet, wild stays wild" is a reasonable short-run assumption; *direction* regimes are far less predictable. Evidence for Brooks's cycle as a predictive tool: **(C)**.

**Related:** → 24.9 Channels · → 24.22 Range edges · → 11.26 Regime analysis · → 26 ADX

---

## 24.22 — Trading the edges of a trading range

**Level:** 🟡 Intermediate

**What it is:** A **trading range (TR)** is a sideways area where price swings between a top and a bottom. Brooks's guidance for ranges: **buy low, sell high, and scalp**; look for buys in the bottom third and sells in the top third; avoid the middle; expect breakouts to fail more often than not; big trend bars near the edges are often traps (bull bar at the top = possible sell; bear bar at the bottom = possible buy). Range traders often use limit orders.

**What it's used for:** Making money (or at least not losing) when there is no trend, which is a lot of the time.

**How to use it (mechanical):**
1. **Define the range:** the highest high and lowest low over N bars (e.g. 40 1H bars), with at least 2 touches of each edge (within 0.25× ATR) and range height between 2× and 6× ATR.
2. **Zones:** bottom third, middle third, top third.
3. **Buy** in the bottom third on a bull signal bar (or limit at the edge); stop below the range low by 0.25× ATR; target the middle or the opposite third.
4. **Sell** the mirror at the top.
5. **No trades** in the middle third.
6. **Example (1H gold):** range 3,598–3,642 (height $44, ATR $11 → 4× ATR ✓). Bottom third: 3,598–3,612.67; top third: 3,627.33–3,642. Bull reversal bar at 3,603–3,610 → buy stop 3,610.40; stop 3,598 − 2.75 = 3,595.25; risk **$15.15**; target 3,632 (mid-upper) = 21.60 = **1.4R**.
7. Exit at once if a strong breakout bar closes beyond the edge with follow-through (→ 24.24).

**Why it's good:** Range trading uses the most common market state, and failed breakouts give good fades.

**Why it's bad / risks:** Reward-to-risk is modest, so you need a high win rate, and costs eat a large share. The trade that breaks the range can be large and fast (gold's news breakouts).

**Expert notes:** Range fades are mean-reversion; mean reversion at short horizons in gold intraday has mixed and cost-sensitive evidence (→ 10.13, 10.14). The user's own hold-window tests found no robust time-of-day drift in gold (`FINDINGS_GOLD.md`), which is at least consistent with gold spending much of the day in two-sided trade. Evidence: **(C)**; test with honest costs.

**Related:** → 10.14 Range trading · → 24.21 Market cycle · → 24.23 Tight trading ranges · → 24.25 Failed breakouts

---

## 24.23 — Tight trading ranges & barbwire

**Level:** 🟡 Intermediate

**What it is:** A **tight trading range (TTR)** is a range only a few bars high (e.g. 1–2× ATR) lasting many bars, with heavy overlap. **Barbwire** (Brooks's term) is a TTR made of three or more large overlapping bars, often dojis, frequently near the moving average. Brooks treats both as places to **avoid** trading with stop orders: breakouts from them fail often, and moves in either direction reverse. The usual outcome is eventually a breakout, often in the direction of the prior trend, sometimes with a false break first.

**What it's used for:** Knowing when to sit on your hands. TTRs are where many intraday gold traders lose money between sessions.

**How to use it (mechanical detection):**
1. Over the last M bars (M = 10–20), range height ≤ 2× ATR(20) and overlap ratio > 70% → TTR.
2. Barbwire: ≥ 3 consecutive bars each with range ≥ 1× ATR and body % ≤ 0.35, all overlapping by > 50%.
3. Rules: no stop entries inside a TTR; only consider (a) limit fades at the TTR extremes with tiny size, or (b) a breakout **with follow-through** (a second strong bar beyond the TTR → 24.24).
4. **Example (5m gold, Asian session):** 3:00–5:30 UK, 30 bars inside 3,641.20–3,645.00 ($3.80 range; ATR $1.90 → 2× ATR; overlap 80%) → TTR. Do nothing until London (08:00 UK) produces a breakout with follow-through (→ 10.15 Asian-range breakout).

**Why it's good:** Avoiding low-quality conditions is one of the simplest ways to cut costs and losses.

**Why it's bad / risks:** You will miss some breakouts that start from TTRs. Detection is after the fact by a few bars.

**Expert notes:** TTRs are a form of volatility contraction (→ 24.35); volatility expansion after contraction is well supported in general (**A** for volatility clustering and mean reversion of volatility), but the *direction* of the breakout is not. Barbwire avoidance is a sensible cost rule rather than an edge: **(C)** for any claimed predictive value.

**Related:** → 24.22 Range edges · → 24.35 Volatility contraction · → 10.15 Asian range breakout · → 13.16 Overtrading

---

## 24.24 — Breakout mode, breakouts & follow-through

**Level:** 🟡 Intermediate

**What it is:**
- **Breakout (BO):** price moves beyond a range, level or pattern edge.
- **Breakout mode (Brooks):** a setup where a breakout in **either** direction is about equally likely, e.g. an inside bar after a trend (→ 24.29), ii/iii patterns, triangles, a TTR, or a pause at a key level. Traders may place a buy stop above and a sell stop below (an OCO bracket → 8.19).
- **Follow-through:** what the bar(s) after the breakout bar do. A strong breakout bar followed by another bar closing further beyond the level makes the breakout far more believable; a weak next bar (doji, opposite bar) raises the odds of failure.

**What it's used for:** Entering new trends early, and grading breakouts so you do not chase weak ones.

**How to use it (mechanical):**
1. **Level:** a range edge, pattern edge or prior day/week high/low (→ 7.9).
2. **Breakout bar:** closes beyond the level by ≥ 0.25× ATR, is a trend bar (body % ≥ 0.6), range ≥ 1× ATR.
3. **Follow-through:** next bar closes beyond the breakout bar's close (strong), or at least beyond the level (acceptable).
4. **Entries:** (a) at the close of the follow-through bar; (b) on a pullback/retest (→ 24.11, 24.38); (c) breakout-mode OCO bracket.
5. **Stop:** below the breakout bar's low or the middle of the range; a stop below the whole range is safer but larger.
6. **Example (1H gold, prior-day high 3,662):** breakout bar O 3,657 H 3,671 L 3,656 C 3,669.50 (range 15 vs ATR 12; body 12.50 = 83%; close 7.50 beyond = 0.6× ATR ✓). Next bar closes 3,674 (follow-through ✓). Long 3,674; stop below breakout-bar low 3,655.70; risk **$18.30**; range-height MM target (yesterday's range 3,622–3,662 = $40) → 3,702 = $28 = **1.5R**.

**Why it's good:** Breakouts are how trends start; systematic breakout rules (Donchian/Turtle) are the best-evidenced price-only strategies at slower horizons (→ 10.11).

**Why it's bad / risks:** Intraday breakouts on gold fail often, especially in thin hours and just before news. Breakout entries have worse fills (slippage → 8.21).

**Expert notes:** Brooks's own estimate: most breakout *attempts* from ranges fail (his "80% rule", repeated in his writing and Q&A, where he calls the number subjective), while a genuine first breakout with follow-through succeeds much more often. These are his estimates, not data. Evidence: **(A/B)** for slow trend-following breakouts across futures; **(C)** for intraday PA breakout rules on gold.

**Related:** → 7.27 Breakouts vs false breakouts · → 10.11 Donchian & Turtle · → 10.18 ORB · → 24.25 Failed breakouts · → 24.38 Breakout entries

---

## 24.25 — Failed breakouts, false breaks & traps

**Level:** 🟡 Intermediate

**What it is:** A **failed breakout** (false break, fakeout, "trap") happens when price breaks a level, fails to follow through, and comes back inside. Traders who bought the breakout are **trapped** and their stops (below the level) add fuel to the reversal. Related names: **Turtle Soup** (Raschke & Connors, *Street Smarts*, 1995: fade a new 20-day high/low that fails), **spring/upthrust** (Wyckoff → 7.31), **liquidity sweep / stop hunt** (ICT → 23.16), **fakey** (→ 24.32), pin bars through levels (→ 24.28). Brooks calls the reversal after a failed breakout a **breakout pullback** in the opposite direction and treats failed breakouts as among the most reliable range setups.

**What it's used for:** Fading weak breakouts at range edges with a small stop beyond the failed extreme.

**How to use it (mechanical):**
1. Level L (e.g. range high, prior-day high, 20-day high).
2. **Break:** a bar's high exceeds L by ≥ 0.1× ATR.
3. **Failure:** within K bars (K = 1–3), a bar **closes back below L**. Stronger version: the failure bar is a bear trend bar with CLV ≤ 0.3.
4. **Entry:** sell stop below the failure bar's low (or at its close).
5. **Stop:** above the extreme of the false break + buffer (0.1–0.25× ATR).
6. **Target:** the middle of the range, then the opposite edge.
7. **Example (15m gold, prior-day high 3,662.00, ATR $5):** a bar opens 3,661.50, spikes to 3,666.40 at 08:05 UK, and closes 3,659.80 with a low of 3,658.10 (bear bar; CLV = 1.70 ÷ 8.30 = 0.20). Sell stop 3,658.00 (below its low); stop 3,666.40 + 1.00 = 3,667.40; risk **$9.40**. Target the London-open area 3,645 = $13.00 = **1.4R**.

**Why it's good:** It follows Osler's evidence that stop orders cluster just beyond obvious levels (→ 24.12, 8.22), gives a small, logical stop, and often catches sharp moves as trapped traders exit.

**Why it's bad / risks:** The real breakout that briefly pulls back looks the same at first; when you are wrong, you are on the wrong side of a new trend. False breaks are easy to label afterwards and hard to separate in real time.

**Expert notes:** The failed-breakout fade is the mirror of the breakout trade: across *all* breaks of a level, one of the two must be the better bet after costs, and that can differ by timeframe and session. Test both on the same set of level breaks (→ 24.45). Evidence: the stop-clustering mechanism is **(B)**; Turtle Soup and similar fades are **(C)** in public evidence (author examples, few independent tests).

**Related:** → 7.27 Breakouts vs false breakouts · → 8.22 Stop runs · → 23.16 Liquidity sweeps · → 23.53 Turtle Soup · → 24.32 Fakey

---

## 24.26 — Final flags

**Level:** 🟠 Advanced

**What it is:** A **final flag** (Brooks) is a small sideways or pullback pattern late in a trend whose breakout **fails**: price breaks out of the flag in the trend direction, goes a little further (often only a bar or two), then reverses back through the flag. It marks the last push of the trend and often leads to a two-legged correction or a reversal. Typical clues: the trend is already extended (several legs, channel overshoot), the flag is a tight range, and the breakout from it is weak.

**What it's used for:** A specific reversal setup with clear structure: the flag gives both a stop and a target.

**How to use it (mechanical approximation):**
1. **Late trend:** ≥ 3 legs (pushes) on the timeframe, or price ≥ 3× ATR beyond the 20-EMA.
2. **Flag:** a TTR or small pullback of ≥ 5 bars with height ≤ 1.5× ATR (→ 24.23).
3. **Breakout:** a close beyond the flag in the trend direction.
4. **Failure:** within 1–5 bars, a close back through the **opposite** side of the flag.
5. **Entry:** at the failure close or a stop beyond the failure bar; **stop** beyond the breakout extreme; **target** at least the start of the last trend leg (often a two-legged move).
6. **Example (1H gold, bull trend late in the US session):** four pushes up since London; flag 3,688–3,694 for 7 bars (ATR $10). Breakout to 3,699.50, then a bear bar closes 3,686.80 (below the flag low 3,688). Short 3,686.80; stop 3,700.50; risk **$13.70**. Target the start of the last leg, 3,661 = $25.80 = **1.9R**.

**Why it's good:** Combines exhaustion, a failed breakout and a compact pattern into one defined trade.

**Why it's bad / risks:** Only some flags are final; you know which flag was final only afterwards. Many "final flag" shorts in a strong trend get run over by the next leg.

**Expert notes:** The final flag is a special case of the failed breakout (→ 24.25) plus climax context (→ 24.34); test it as such rather than as a separate magic pattern. Evidence: **(C)**.

**Related:** → 24.25 Failed breakouts · → 24.27 Reversals · → 24.34 Climaxes · → 24.19 Wedges

---

## 24.27 — Reversals: major trend reversals, double tops/bottoms & second entries

**Level:** 🟠 Advanced

**What it is:** Brooks's **major trend reversal (MTR)** has three parts:
1. **Trend-line break:** a strong move against the trend breaks the trend line (→ 24.8), the first sign the other side is getting stronger.
2. **Test of the extreme:** price returns toward the trend's high (bull trend) and makes a **lower high**, a **higher high that fails**, or a **double top** (two highs within a small tolerance).
3. **Reversal signal:** a strong signal bar and follow-through in the new direction.
Related ideas: **double bottom / double top**, **higher low / lower high after a climax**, **head and shoulders** (→ 25), and the **second entry**: Brooks prefers the second attempt to reverse, because the first attempt often fails and traps early reversal traders. He also repeats that most reversal attempts fail (his "80% rule" for trends → 24.24) and that a reversal often only turns the trend into a range.

**What it's used for:** Trading turns with structure rather than guessing tops.

**How to use it (mechanical MTR, bear version for a bull top):**
1. A close below the bull trend line by ≥ 0.5× ATR, with at least one bear trend bar.
2. Within the next 30 bars, a rally to within 0.5× ATR of the trend high (double top) or a lower high.
3. A bear signal bar (CLV ≤ 0.3, body % ≥ 0.5) at that test → sell stop below it.
4. Stop above the test high; target the trend-line-break low, then a measured move.
5. **Example (4H gold):** high 3,731; trend line broken by a bear bar to 3,684. Rally to 3,726 (lower high, 5 below; ATR 24 → within 0.5× ATR ✓). Bear signal bar L 3,716.50 → sell stop 3,716.40; stop 3,728.50; risk **$12.10**. Target 1 = 3,684 (32.40 = **2.7R**).

**Why it's good:** Requiring a break *and* a test avoids shorting into strong trends, the classic beginner mistake.

**Why it's bad / risks:** By the time all three steps occur, much of the move may be over; tests can turn into new highs. Reversal patterns are among the most hindsight-biased in TA.

**Expert notes:** Gold's 2026 topping process (a record near $5,589 in late January 2026, then a ~9–10% fall on 30 January ⏳ → 7.6, 15) shows how fast a top can be; structure-based reversals usually catch the second half of such moves, not the first. Evidence: Lo, Mamaysky & Wang (2000, *Journal of Finance*) found some classical patterns (including double tops/bottoms and head-and-shoulders) carried modest incremental information in US stock returns, not proven profits; for gold, **(C)**.

**Related:** → 24.8 Trend lines · → 24.19 Wedges · → 24.26 Final flags · → 25 Chart patterns · → 23.10 MSS

---

## 24.28 — Pin bars

**Level:** 🔵 Beginner

**What it is:** A **pin bar** is a bar with a long tail (the "nose") on one side, and a small body near the other end. A **bullish pin bar** has a long lower tail: price was pushed down and rejected. A **bearish pin bar** has a long upper tail. Candlestick equivalents: hammer and hanging man (long lower tail), shooting star and inverted hammer (long upper tail) (→ 7.25). The name is usually traced to Martin Pring's "Pinocchio bar" (the long nose "lies" about direction); sources differ on which Pring book introduced it, so treat the attribution as unconfirmed.

**What it's used for:** Rejection signals at levels: a bullish pin at support, a bearish pin at resistance, ideally with the tail poking through the level and the body closing back inside (a false break → 24.25).

**How to use it (mechanical):**
1. **Bullish pin:** lower tail ≥ 2× body **and** lower tail ≥ 60% of range **and** CLV ≥ 0.6 (closes in the upper part) **and** range ≥ 1× ATR(20).
2. **Location filter:** the low is at or below a support zone (→ 24.10) or round number, and the close is back above it.
3. **Context filter:** higher-timeframe trend up or neutral (→ 24.41).
4. **Entry:** buy stop above the pin's high (conservative) or limit at the 50% retracement of the pin (aggressive, better R:R, misses some trades).
5. **Stop:** below the pin's low + buffer.
6. **Example (4H gold at 3,600 support):** O 3,611.20 H 3,615.80 L 3,591.40 C 3,613.90 (range 24.40; body 2.70; lower tail 19.80 = 81% of range; CLV = 22.50 ÷ 24.40 = 0.92; 4H ATR 22). Buy stop 3,616.20; stop 3,589.90; risk **$26.30**. Target the next resistance 3,668 = $51.80 = **2.0R**. Aggressive limit at 50%: (3,615.80 + 3,591.40) ÷ 2 = 3,603.60 → risk 13.70, same target = **4.7R**, but fills less often.

**Why it's good:** Easy to see, easy to code, and it encodes a false break at a level, which has some mechanism behind it (→ 24.25).

**Why it's bad / risks:** Pin bars are everywhere; without the location filter they are close to random. On gold, many pins are 13:30 UK news spikes. The stop is often large relative to the target.

**Expert notes:** Evidence on single-bar candlestick signals is weak: Marshall, Young & Rose (2006, *Journal of Banking & Finance*) found no value in candlestick strategies on US large-cap stocks; Caginalp & Laurent (1998, *Applied Mathematical Finance*) reported predictive power for some three-day reversal patterns in S&P 500 stocks (1992–96), with later replications mixed. No independent test for gold pins I could find → **(C)**. Test pin-at-level vs pin-anywhere vs a random bar at the same level.

**Related:** → 7.25 Candlestick patterns · → 24.25 Failed breakouts · → 24.32 Fakey · → 25 Candlestick encyclopedia

---

## 24.29 — Inside bars (and ii / iii)

**Level:** 🔵 Beginner

**What it is:** An **inside bar (IB)** has a high at or below the prior bar's high and a low at or above its low: it sits inside the prior bar (the **mother bar**). It shows a pause and volatility contraction. **ii** = two inside bars in a row (each inside the one before); **iii** = three. Brooks treats them as **breakout-mode** setups (→ 24.24); in a trend, an inside bar is often a small with-trend flag. The Japanese **harami** is an inside bar defined on bodies (→ 25).

**What it's used for:** Breakout entries in the trend direction, or OCO brackets either way; and as a filter for volatility expansion (→ 24.35).

**How to use it (mechanical):**
1. IB: H(t) ≤ H(t−1) and L(t) ≥ L(t−1). (Decide whether equal highs/lows count; be consistent.)
2. Optional filter: mother bar is a trend bar in the trend direction; IB range ≤ 50% of the mother bar.
3. **With-trend entry:** buy stop above the IB high (or the mother bar's high for a more conservative version); stop below the IB low (tight) or mother bar low (wide).
4. **Breakout-mode bracket:** buy stop above and sell stop below, OCO.
5. **Example (daily gold, uptrend):** mother bar H 3,668 L 3,621; inside bar H 3,655 L 3,632. Buy stop 3,655.40; stop below IB low 3,631.50 → risk **$23.90**. Alternative stop below the mother bar low 3,620.50 → risk $34.90. Daily ATR $55, target 2R from the tight stop = 3,655.40 + 47.80 = **3,703.20**.

**Why it's good:** Small, well-defined risk; volatility contraction tends to be followed by expansion (→ 24.35).

**Why it's bad / risks:** Direction is roughly a coin flip in many tests people post; bracket orders get whipsawed (both sides triggered). On a midnight-UK daily chart with Sunday bars, inside days are miscounted (→ 24.2).

**Expert notes:** Toby Crabel's 1990 book *Day Trading with Short-Term Price Patterns and Opening Range Breakout* studied inside days and narrow-range days as precursors to trending days in futures; his work is widely cited but is his own research, and the book is long out of print. Evidence: expansion after contraction **(A/B)**; directional edge of inside-bar breakouts on gold **(C)**.

**Related:** → 24.24 Breakout mode · → 24.32 Fakey · → 24.35 Volatility contraction · → 10.18 ORB

---

## 24.30 — Outside bars

**Level:** 🔵 Beginner

**What it is:** An **outside bar (OB)** has a higher high **and** a lower low than the prior bar: it engulfs the prior bar's whole range. It shows a volatility expansion where both sides were active. A **bullish outside bar** closes near its high (often above the prior high); a **bearish outside bar** closes near its low. Brooks notes that outside bars inside trading ranges are often just range noise, while an outside bar that closes strongly at a key level can be a reversal or breakout bar.

**What it's used for:** Reversal signals at levels (outside reversal → 24.33), and as warning that a quiet market has woken up.

**How to use it (mechanical):**
1. OB: H(t) > H(t−1) and L(t) < L(t−1).
2. Bullish OB: OB and CLV ≥ 0.7 and C(t) > H(t−1) (strong version).
3. **Entry:** buy stop above the OB high, or buy the close; stop below the OB low (often large).
4. Because OBs are big, consider a smaller size or a stop at the OB's midpoint with a time stop (→ 12.29).
5. **Example (1H gold):** prior bar 3,641–3,648. Outside bar O 3,645 H 3,656.50 L 3,637.20 C 3,655.10 (CLV = 17.90 ÷ 19.30 = 0.93; closes above the prior high 3,648 ✓). Long 3,655.10 at the close; stop 3,636.70; risk **$18.40**. With £100 risk: £5.43 per $1.

**Why it's good:** A strong-closing outside bar at a level shows real two-sided activity resolved one way.

**Why it's bad / risks:** Large bar = large stop = small position or poor R:R. Many outside bars are just news spikes; the next bar often retraces a big part.

**Expert notes:** Larry Williams and others have published outside-bar day patterns for futures; such results are authors' own tests. Evidence: **(C)**.

**Related:** → 24.31 Engulfing · → 24.33 Key reversal days · → 24.34 Momentum vs exhaustion · → 7.25 Candlesticks

---

## 24.31 — Engulfing patterns

**Level:** 🔵 Beginner

**What it is:** A two-candle pattern from Japanese candlestick analysis (brought to Western readers by Steve Nison, *Japanese Candlestick Charting Techniques*, 1991). A **bullish engulfing**: a bear candle followed by a bull candle whose **body** engulfs the prior body (opens at or below the prior close, closes at or above the prior open). **Bearish engulfing** mirrors it. Different from an outside bar, which uses highs/lows not bodies. On 24-hour gold, the next bar usually opens at (or very near) the prior close, so a strict "open below the prior close" rarely happens; most traders relax it to "body covers the prior body".

**What it's used for:** Reversal signals after a move, ideally at a level and after a pullback in the higher-timeframe trend.

**How to use it (mechanical):**
1. Bar t−1 bearish (C < O); bar t bullish; C(t) ≥ O(t−1) and O(t) ≤ C(t−1) + tolerance (e.g. 0.05× ATR for continuous markets).
2. Filters (test each): body(t) ≥ 1.5× body(t−1); bar t range ≥ 1× ATR; prior 3–5 bars down (pattern at the end of a pullback); location at support.
3. **Entry:** buy at the close or a stop above bar t's high; stop below the lower of the two lows.
4. **Example (4H gold):** bar t−1 O 3,622 C 3,611 L 3,606.50; bar t O 3,611 C 3,626.40 H 3,627.20 (body 15.40 vs 11 = 1.4×; fails the 1.5× filter → skip in the strict version, take in the loose version). Loose: buy stop 3,627.60; stop 3,606.00; risk **$21.60**.

**Why it's good:** Popular and simple; when it appears at a well-chosen level it is a reasonable trigger.

**Why it's bad / risks:** Very common on intraday gold, so most occurrences are noise; the stop below two bars is often wide.

**Expert notes:** Evidence: Marshall, Young & Rose (2006) found candlestick strategies, including engulfing patterns, had no value on Dow Jones stocks; some studies on other markets report small effects that seldom survive costs. Bulkowski's *Encyclopedia of Candlestick Charts* gives performance statistics from his own US stock data. For gold, **(C)**.

**Related:** → 7.25 Candlestick patterns · → 24.30 Outside bars · → 25 Candlestick encyclopedia · → 24.45 Testing

---

## 24.32 — The fakey (inside-bar false break)

**Level:** 🟡 Intermediate

**What it is:** The **fakey** (a name popularised by FX educator Nial Fuller) is an inside-bar setup that fails: a mother bar, then an inside bar, then a bar that breaks out of the inside bar **one way** and closes back inside the mother bar (often with a pin-bar shape), trapping the breakout traders. The trade is in the **opposite** direction to the false break. It is a specific failed breakout (→ 24.25).

**What it's used for:** Catching traps at levels, especially at range edges or in the higher-timeframe trend direction after a pullback.

**How to use it (mechanical, bullish fakey):**
1. Bar 1 (mother) and bar 2 (inside bar inside bar 1).
2. Bar 3 trades **below** bar 2's low (false break down) and then **closes back inside bar 1's range** and above bar 2's low; strong version: closes above the midpoint of bar 1.
3. **Entry:** buy stop above bar 3's high (or bar 2's high); **stop** below bar 3's low; target 2R or the next level.
4. **Example (daily gold, uptrend):** mother bar 3,598–3,644; inside bar 3,612–3,636; next day falls to 3,603 (below 3,612) and closes 3,631 (back inside; above the mother midpoint 3,621 ✓). Buy stop 3,636.40 (above bar 2 high); stop 3,602.00; risk **$34.40**; target 2R = **3,705.20**.

**Why it's good:** Combines contraction, a trap and a level in one rule; clear stop.

**Why it's bad / risks:** Rare on higher timeframes (small samples), and on lower timeframes they are frequent and noisy. Stops on daily gold fakeys are wide.

**Expert notes:** Treat it as a subset of "false break of an inside bar" and test it as one family together with the plain inside-bar breakout (→ 24.29), which is its exact opposite trade. Evidence: **(C)**; educator win rates are not independently verified.

**Related:** → 24.25 Failed breakouts · → 24.29 Inside bars · → 24.28 Pin bars · → 23.53 Turtle Soup

---

## 24.33 — Key reversal days & outside reversals

**Level:** 🟡 Intermediate

**What it is:** A **key reversal day** is a classic futures pattern. Definitions vary; the common one (bearish version): in an uptrend, the day makes a **new high** above the prior day's high (often a new swing high), then **closes below the prior day's close** (stricter: below the prior day's low). An **outside reversal** adds that the day is an outside bar (→ 24.30). The bullish version mirrors it. Weekly key reversals are the same idea on weekly bars and are watched more closely by swing traders.

**What it's used for:** Spotting possible turning points after extended moves, especially on daily and weekly gold charts.

**How to use it (mechanical, bearish):**
1. Context: close ≥ 2× ATR above the 20-day average, or the day makes a 20-day high.
2. Day t: H(t) > H(t−1) and C(t) < C(t−1). Strict: C(t) < L(t−1). Outside-reversal version: also L(t) < L(t−1).
3. **Entry:** sell stop below day t's low (confirmation), or at day t's close.
4. **Stop:** above day t's high + 0.1–0.25× ATR. **Target:** the 20-day average or a measured move.
5. **Example (daily gold, NY close):** prior day H 3,712 L 3,684 C 3,705. Day t: H 3,724 (new high), L 3,679, C 3,682 (below the prior low 3,684 → strict key reversal and an outside reversal). Sell stop 3,678.50; stop 3,724 + 10 = 3,734; risk **$55.50** (≈ 1× ATR of $55). Target the 20-day average at 3,630: $48.50 = **0.9R**. That is a poor reward-to-risk, a common problem with key reversals after the move has already happened. Better: wait for a bounce and sell an L2 (→ 24.15) with a smaller stop.

**Why it's good:** Easy to code, widely watched, and it flags a day where sentiment flipped within one session.

**Why it's bad / risks:** Wide stops, many false signals in strong trends, and definitions vary between sources, which allows cherry-picked examples.

**Expert notes:** The daily close you use (→ 24.2) changes which days qualify. Evidence: **(C)**; published statistics are mostly authors' own tests on futures/stocks.

**Related:** → 24.30 Outside bars · → 24.27 Reversals · → 24.34 Exhaustion · → 15 History (gold tops)

---

## 24.34 — Momentum vs exhaustion: climaxes & shrinking bars

**Level:** 🟠 Advanced

**What it is:** The same picture, big bars in one direction, can mean two opposite things:
- **Momentum:** strong trend bars early in a move, after a breakout, with follow-through and shallow pullbacks. Likely continuation.
- **Exhaustion (a climax):** an unusually large bar or a series of large bars **late** in an extended move, often beyond a trend channel line, sometimes with record volume. Brooks: a **buy climax** often leads to at least a two-legged sideways-to-down correction (often lasting about 10 bars or more), and **consecutive buy climaxes** (two or three climactic legs) make a larger correction more likely.
- **Shrinking bars / loss of momentum:** pushes getting smaller, more overlap, bigger tails against the trend. A sign of a trend tiring, not proof of reversal.

**What it's used for:** Deciding whether to join a move or to take profit / stand aside.

**How to use it (mechanical distinctions):**
1. **Extension:** distance from the 20-EMA in ATRs. Early momentum: breakout from a range with extension < 2× ATR. Late climax: extension ≥ 3× ATR after ≥ 3 legs.
2. **Climax bar:** range ≥ 2.5× ATR(20) **and** extension ≥ 3× ATR **and** move ≥ 20 bars old.
3. **Momentum decay:** average body % of the last 3 with-trend bars falls by ≥ 30% vs the prior 3; or each new push is shorter than the last (→ 24.19).
4. **Rules:** do not enter new with-trend positions after a climax bar; tighten trailing stops; wait for a two-legged correction before re-entering.
5. **Example (1H gold):** 20-EMA 3,640, ATR $11. After four pushes, a bull bar of $31 range (2.8× ATR) closes at 3,682 (extension 42 ÷ 11 = 3.8× ATR) → climax: take profits on longs; no new longs until a two-legged pullback (perhaps toward 3,655–3,660).

**Why it's good:** Separating early from late momentum stops two classic errors: chasing tops and fading young trends.

**Why it's bad / risks:** Strong trends produce many "climaxes" that are followed by more upside (gold's 2025–26 rally ⏳). Thresholds are arbitrary and need testing.

**Expert notes:** Academic evidence supports **momentum at weekly–monthly horizons** and **short-term reversal** in some markets at very short horizons; for gold intraday the evidence is unclear. "Extension from a moving average" is a mean-reversion measure (like Bollinger %B → 7.15). Evidence: **(B)** for general momentum vs short-term reversal effects in research; **(C)** for Brooks-style climax rules on gold.

**Related:** → 24.18 Micro channels · → 24.19 Wedges · → 7.26 Divergences · → 10.8 Trend following · → 10.13 Mean reversion

---

## 24.35 — Volatility contraction & expansion: NR4, NR7, inside days, VCP

**Level:** 🟡 Intermediate

**What it is:** Volatility (how much price moves) **clusters**: quiet periods follow quiet periods, wild follows wild, and both eventually revert toward normal. This is among the best-documented facts in finance (Mandelbrot 1963; ARCH/GARCH models of Engle 1982 and Bollerslev 1986). PA versions:
- **NR4 / NR7** (Toby Crabel, 1990): today's range is the narrowest of the last 4 / 7 days.
- **Inside day** (→ 24.29), **ii/iii**, **NR7 + inside day (NR7-ID)**.
- **Squeeze:** Bollinger Bands inside Keltner Channels (→ 7.16).
- **VCP (volatility contraction pattern):** Mark Minervini's stock pattern of successively smaller pullbacks before a breakout (*Trade Like a Stock Market Wizard*, 2013).
- **TTR** (→ 24.23).
Contraction is followed by expansion, but **which way** is not predicted by contraction alone.

**What it's used for:** Timing breakout trades (bracket orders), sizing (expect larger moves after quiet ones), and avoiding selling options too cheaply into contraction.

**How to use it (NR7 bracket, mechanical):**
1. At the NY close, compute the last 7 daily ranges. If today's is the smallest, it is NR7.
2. Next day: buy stop above the NR7 high and sell stop below the NR7 low (OCO), or only in the higher-timeframe trend direction.
3. Stop: the opposite side of the NR7 bar (or its midpoint); exit at the close of day 1–3 or trail.
4. **Example (daily gold):** ranges for the last 7 days: 62, 48, 71, 55, 44, 58, **31** → today is NR7. Today H 3,648, L 3,617. Next day: buy stop 3,648.50, sell stop 3,616.50; stop for each = opposite side → risk ≈ **$32**; exit at the close of the second day.
5. **Measure** your own gold data: average next-day range after NR7 vs after any day (volatility expansion should show) and next-day **direction** (likely near 50/50).

**Why it's good:** Expansion after contraction is real in general (A for volatility clustering), so NR setups give a reasonable chance of a decent move from a small risk.

**Why it's bad / risks:** Direction is the hard part; brackets get both sides triggered on whipsaw days; news can cause the expansion as a gap through your stop.

**Expert notes:** Gold's volatility is strongly event-driven (FOMC, CPI, payrolls → 06), so an NR7 the day before a big release is not the same as a random NR7. Condition tests on the calendar. Evidence: **(A)** that contraction predicts later expansion on average; **(C)** for directional NR/IB breakout profits on gold.

**Related:** → 7.14 ATR · → 7.16 Squeeze · → 24.29 Inside bars · → 24.23 TTRs · → 26 Volatility indicators

---

## 24.36 — Gaps: classic types, "Brooks gaps" & gold's weekend gaps

**Level:** 🟡 Intermediate

**What it is:** A **price gap** is a space on the chart where no trading took place: the open is above the prior bar's high (gap up) or below its low (gap down). Classic types (Edwards & Magee):
- **Common gap:** inside a range; usually filled soon.
- **Breakaway gap:** out of a range at the start of a move.
- **Runaway / measuring gap:** in the middle of a strong trend; often about halfway.
- **Exhaustion gap:** late in a move, soon filled; signals the end.
Brooks also uses "gap" loosely for **any space that does not overlap**: e.g. a breakout bar's low above the breakout level (a **breakout gap**), space between a pullback low and a prior swing high (a sign of strength), and the **moving-average gap bar** (→ 24.16).
**ICT's fair value gap** is a three-bar version of the same "space" idea (→ 23.18).

**What it's used for:** Reading strength (unfilled gaps in a trend = strong), targets (gap fills, measuring gaps) and weekend risk.

**How to use it on gold:**
1. Spot gold and COMEX trade nearly 24 hours, five days a week, so true gaps appear mainly at the **Sunday reopen** (23:00 UK, or 22:00 during some DST weeks → 8.3, 8.13) and occasionally at the daily reopen after the one-hour break.
2. **Weekend gap rule (to test, not a known edge):** gap = Sunday open − Friday close. Example: Friday close 3,655, Sunday open 3,678 → **+$23** (≈ 0.4× daily ATR of $55). Hypothesis: small gaps (< 0.5× ATR) fill within the first session more often than large ones. Test on years of data; the outcome is unknown.
3. **Measuring gap:** bull breakout above a range high of 3,620; the first pullback low, 3,632, stays above the breakout point (a 12-dollar "gap"). Gap midpoint = 3,626; distance from the trend start (say 3,560) = 66 → MM target 3,626 + 66 = **3,692**.
4. **Risk:** size weekend holds for gaps of 1–2× daily ATR; stops do not protect against gaps (→ 12.16).

**Why it's good:** Gaps show strong, one-sided order flow and help set targets and risk.

**Why it's bad / risks:** "Gaps always get filled" is a myth: many never fill, and fades of breakaway gaps can lose heavily. Gap statistics from stock markets (with an overnight close) do not transfer to gold.

**Expert notes:** Evidence: no robust evidence I found for gold weekend gap-fill strategies; stock-market gap studies are mixed. "All gaps fill" is **(D)**; gap-type classification is **(C)**; weekend gap *risk* is real and measurable (→ 12.16).

**Related:** → 8.13 Weekend gaps · → 12.16 Gap risk · → 23.18 FVG · → 23.29 NWOG/NDOG · → 24.20 Measured moves

---

## 24.37 — Pullback entries: a complete rule set

**Level:** 🟠 Advanced

**What it is:** A full, codeable pullback strategy built from the pieces above: trend filter, pullback definition, trigger, stop, target, and filters. It is a template to test, not a recommended system.

**What it's used for:** The most common PA trade: joining an existing trend after a pause.

**How to use it (example rulebook, 1H gold, long side; mirror for shorts):**
1. **Higher-timeframe filter:** daily structure HH/HL (→ 24.6) **or** daily close above the 50-day SMA and the SMA rising over 10 days.
2. **Trading-timeframe trend:** 1H always-in long (→ 24.17) and price above the 20-EMA at the pullback start.
3. **Pullback:** at least two legs down (H2 setup → 24.15), depth 30–70% of the prior up-leg (→ 24.16), no close below the prior HL.
4. **Location bonus (optional, test separately):** the pullback low is within 0.5× ATR of a support zone, round number, the 20-EMA or the prior day's high.
5. **Trigger:** bull signal bar (body % ≥ 0.4, CLV ≥ 0.6); buy stop 1 tick + spread above its high; valid for 3 bars.
6. **Stop:** below the pullback low minus 0.25× ATR (→ 24.39).
7. **Size:** risk 0.5–1% of equity (→ 12.4).
8. **Exit:** 50% at 1.5R, move stop to break-even, trail the rest below each new 1H HL; time stop after 24 bars (→ 12.29).
9. **No-trade filters:** 30 minutes either side of tier-1 US data (13:30 UK) and FOMC (19:00 UK) (→ 06); spread > 2× normal; TTR (→ 24.23).
10. **Example:** prior leg 3,602 → 3,652; H2 low 3,628.60 (47% retracement; near the 20-EMA 3,630). Signal bar H 3,636.20 → buy stop 3,636.50; ATR $11 → stop 3,628.60 − 2.75 = 3,625.85; risk **$10.65**. 1.5R target = 3,636.50 + 15.98 = **3,652.48** (just above the prior high, so consider 3,651.50 before the swing high).

**Why it's good:** Each rule is explicit, so you can test which parts add value (drop one filter at a time).

**Why it's bad / risks:** Many parameters = overfitting risk (→ 11.10). Pullback systems miss runaway trends and get chopped up in ranges.

**Expert notes:** Run ablation tests: the full rule vs without the location filter vs without the HTF filter vs a random entry inside pullbacks with the same stop and exit (→ 24.45). If the full rule does not beat the random-entry version, the "price action" part adds nothing beyond the trend filter. Evidence: **(C)** until tested on your data.

**Related:** → 24.15 Bar counting · → 24.16 Pullbacks · → 24.39 Stops · → 10.8 Trend following · → 12.26 Scaling out

---

## 24.38 — Breakout entries & retest entries: a complete rule set

**Level:** 🟠 Advanced

**What it is:** A full breakout rulebook with three entry variants, so you can compare them on the same signals: (A) **close entry** on the breakout bar, (B) **follow-through entry** after the second bar, (C) **retest entry** at the broken level (→ 24.11).

**What it's used for:** Trading range breaks, prior-day/week high-low breaks, pattern breaks and opening-range breaks (→ 10.18).

**How to use it (example, 1H gold, long side):**
1. **Level:** the prior-day high (NY close day), the Asian range high (→ 10.15) or a range top with ≥ 2 touches.
2. **Pre-condition:** contraction before the break (last 10 bars' range ≤ 3× ATR, or NR7 day → 24.35); not within 15 minutes before tier-1 data.
3. **Breakout bar:** closes ≥ 0.25× ATR above the level; body % ≥ 0.6; range ≥ 1× ATR.
4. **Variant A:** buy at the breakout bar close; stop below the breakout bar's low.
5. **Variant B:** buy at the close of the next bar only if it closes above the breakout bar's close; same stop.
6. **Variant C:** limit buy at the level + 0.1× ATR within 12 bars; stop below the level − 0.5× ATR; cancel if a close below the level occurs first.
7. **Exits (same for all):** 1R partial, trail below 1H swing lows; time stop at the NY close.
8. **Example:** Asian high 3,641.00; ATR $10. Breakout bar O 3,639 H 3,650.20 L 3,638.40 C 3,648.90 (closes 7.90 = 0.79× ATR above the level; body 9.90 of 11.80 = 84%). Variant A: long 3,648.90; stop 3,638.10; risk **$10.80**. Variant C: limit 3,642.00; stop 3,636.00; risk **$6.00**, but it fills only if price returns.
9. Record, for every signal, which variants filled and their R results; compare after ≥ 100 signals per variant.

**Why it's good:** Separates the question "is the breakout real?" from "what is the best way to enter it?", a split most traders never make.

**Why it's bad / risks:** Breakout fills suffer slippage on gold news; retest entries have adverse selection (→ 24.11). Most intraday breakout attempts fail if Brooks's estimate is near right (→ 24.24).

**Expert notes:** Over the longer term, breakout-based trend following has the strongest evidence of any price-only method (Donchian/Turtle-type systems in diversified futures → 10.11, 22.20), but it works through few big winners and many small losers, which intraday PA traders often cannot tolerate. Evidence: **(A/B)** at slow horizons; **(C)** intraday.

**Related:** → 24.24 Breakouts · → 24.11 Retests · → 10.11 Donchian & Turtle · → 10.15 Asian range · → 10.18 ORB

---

## 24.39 — Stop placement from structure

**Level:** 🟡 Intermediate

**What it is:** A **structural stop** is placed where the trade idea is proved wrong: beyond the swing, signal bar, zone or range edge that your setup depends on. Rules of thumb: stops go **beyond** the structure, never exactly at it; add a buffer for spread, noise and stop runs; size the position from the stop distance, never the other way round.

**What it's used for:** Making the stop logical (not a random dollar amount), and keeping risk fixed in money terms.

**How to use it:**
1. **Choose the invalidation:** pullback low (pullback longs), signal-bar low (reversal longs), zone distal line (S/D → 24.13), range low (range longs), breakout-bar low or the middle of the range (breakouts).
2. **Add a buffer:** 0.1–0.5× ATR of the entry timeframe, plus the spread (on bid charts the *sell* stop of a long fills at the bid, so only noise needs the buffer; a short's buy stop fills at the ask, so add the spread).
3. **Avoid round-number clusters:** move a long's stop below a $10/$50 level (→ 24.12).
4. **Check the R:R:** if the structural stop is so wide that the target is < 1.5R, skip the trade or wait for a better entry; do not tighten the stop arbitrarily.
5. **Size:** position = risk money ÷ stop distance (→ 12.5).
6. **Example:** long at 3,640; swing low 3,628.50; 1H ATR $12 → buffer 0.25× = $3 → stop 3,625.50; risk **$14.50**. £10,000 account, 1% = £100 → **£6.90 per $1** spread bet. If 3,625.50 sits just above $3,625 (a minor quarter level), consider 3,623.50 (risk 16.50 → £6.06 per $1).

**Why it's good:** Keeps losses defined, avoids being stopped by ordinary noise, and links risk to what the chart says.

**Why it's bad / risks:** Obvious structural stops cluster together and get swept (→ 8.22); wide stops mean small size and large slippage at news; weekend gaps jump stops (→ 12.16).

**Expert notes:** Compare structural stops with pure ATR stops (→ 12.11) on the same entries; studies of stop rules in general find they mainly change the *distribution* of outcomes (fewer large losses, more small ones), not necessarily the average. Evidence: **(B)** that stops reduce tail losses; **(C)** that structural placement beats ATR placement for gold.

**Related:** → 12.10 Where to put the stop · → 12.11 ATR stops · → 8.22 Stop runs · → 24.12 Round numbers

---

## 24.40 — Targets, the trader's equation & trade management

**Level:** 🟠 Advanced

**What it is:** Brooks's **trader's equation**: a trade is worth taking only if **probability of success × reward > probability of failure × risk**. With costs: P × reward − (1 − P) × risk − costs > 0. Targets from structure: the next opposing level, a measured move (→ 24.20), the prior swing, a round number, or a trailing exit. Brooks distinguishes **scalps** (small target, high win rate, often ≈ 1R or less) from **swings** (≥ 2R, lower win rate).

**What it's used for:** Making sure each setup has positive expected value **before** you take it, and choosing how to exit.

**How to use it:**
1. Estimate P from your **own** logged results for that setup (not from a book). New setups start with a conservative guess.
2. **Example A (swing):** P = 0.40, reward 2R, risk 1R → 0.40 × 2 − 0.60 × 1 = **+0.20R** before costs. Gold CFD costs on a $10 stop with $0.30 spread + $0.20 average slippage ≈ 0.05R → **+0.15R**.
3. **Example B (scalp):** P = 0.60, reward 0.8R → 0.60 × 0.8 − 0.40 × 1 = **+0.08R**; minus 0.05R costs = **+0.03R**: almost nothing. Break-even P solves P × 0.8 − (1 − P) × 1 − 0.05 = 0 → 1.8P = 1.05 → P = **0.583**, so a fall in win rate from 60% to 58% wipes out the edge.
4. **Management choices to test:** fixed target; partial at 1R + trail; break-even stop after 1R; trail below swing lows (→ 12.28); time stop.
5. Log MFE/MAE (maximum favourable/adverse excursion) for every trade to see whether your targets and stops are well placed.

**Why it's good:** Forces honest arithmetic and stops "high win rate" setups with tiny targets from silently losing money.

**Why it's bad / risks:** P is an estimate with large error bars: with 50 trades a 40% win rate has a 95% range of roughly 27%–53% (±1.96 × √(0.4 × 0.6 ÷ 50) ≈ ±13.6 points). Moving stops to break-even early often cuts winners.

**Expert notes:** Small costs matter most to scalps: in Example B, costs take about 60% of the gross edge. Evidence: the trader's equation is arithmetic (**A** as maths); the P values in PA books are authors' estimates **(C)**.

**Related:** → 12.24 Reward-to-risk & expectancy · → 11.23 Trade metrics · → 12.26 Scaling · → 12.28 Trailing stops · → 24.20 Measured moves

---

## 24.41 — Multi-timeframe alignment & top-down analysis

**Level:** 🟡 Intermediate

**What it is:** **Top-down analysis** reads the chart from the highest relevant timeframe down: monthly/weekly for the big trend and major levels, daily for the swing structure, 4H/1H for setups, 15m/5m for triggers. **Alignment** means trading the lower-timeframe setup only in the direction of the higher-timeframe trend, or at a higher-timeframe level. A widely taught version is Alexander Elder's **Triple Screen** (*Trading for a Living*, 1993): three timeframes about **five times** apart; trend on the long one, a counter-move on the middle one, entry on the short one.

**What it's used for:** Avoiding low-timeframe trades straight into a big level or against a strong higher-timeframe trend; finding where low-timeframe setups have the most room.

**How to use it (mechanical):**
1. Choose a ratio of 4–6×: e.g. daily → 4H → 1H (6×, 4×) or 4H → 1H → 15m (4×, 4×).
2. **HTF bias:** daily HH/HL or close above the rising 50-day SMA = long-only; mirror = short-only; mixed = range tactics or no trade.
3. **HTF location:** buy only in the lower half of the daily range or at a daily support zone; sell only in the upper half or at resistance.
4. **MTF setup:** 4H pullback (two legs) into the daily level.
5. **LTF trigger:** 1H H2 signal bar or a 1H failed breakdown (→ 24.25).
6. **Example:** daily: uptrend, last HL 3,566, support zone 3,600–3,612. 4H: two-legged pullback into 3,605. 1H: false break to 3,598.40 that closes back at 3,606 (fakey-style) → buy stop 3,608.60; stop 3,596.00 (below the false-break low and $3,600 cluster); risk **$12.60**; target the daily swing high 3,688 = $79.40 = **6.3R** (take partial at 2R = 3,633.80).

**Why it's good:** It is a simple way to raise the reward-to-risk (small LTF stops, HTF targets) and to avoid trading against big trends.

**Why it's bad / risks:** More filters = fewer trades and more ways to cherry-pick. Higher-timeframe "bias" is often decided after looking at the lower timeframe (confirmation bias → 13.8).

**Expert notes:** Higher-timeframe trend filtering is the most defensible part: it links the trade to medium-term momentum, which has the best evidence (**A** at monthly horizons → 10.8). The user's gold tests found a 200-day trend filter mainly reduced drawdowns rather than adding return (`FINDINGS_GOLD.md`). Evidence for the full multi-timeframe PA stack: **(C)**; test whether each layer adds value.

**Related:** → 7.5 Timeframes · → 23.37 Daily bias · → 24.37 Pullback entries · → 20 Routines

---

## 24.42 — Naked trading (no indicators)

**Level:** 🔵 Beginner

**What it is:** **Naked trading** means trading from a chart with no indicators (or almost none), using only bars, levels and structure. The term was popularised in retail FX, e.g. *Naked Forex* (Alex Nekritin & Walter Peters, Wiley, 2012), and by educators such as Nial Fuller. Brooks is close to naked, usually with just a 20-bar EMA.

**What it's used for:** Reducing clutter and the tendency to keep adding indicators that all repeat the same price information (most indicators are transformations of OHLC → 26).

**How to use it:**
1. Keep only: price bars, 3–6 key levels (→ 24.10), prior day/week high-low-close, round numbers, and optionally one moving average.
2. Write down what you would need to see to enter (e.g. "H2 at the daily support zone in a daily uptrend") before the session.
3. Use an economic calendar alongside (news is not on the chart → 06).
4. Journal screenshots before entry with the reason written on them, to prevent hindsight editing (→ 13.9).

**Why it's good:** Clear chart, faster decisions, and less false confidence from indicators that agree only because they use the same data.

**Why it's bad / risks:** "Naked" does not mean "objective": without definitions it becomes pure discretion, which is hard to test and easy to rationalise. Some useful information is not visible on a naked price chart: volatility regime, the calendar, positioning (→ 09), and volume on futures (→ 27).

**Expert notes:** Indicators vs naked is a false choice: what matters is whether rules are precise and tested. An indicator such as ATR is valuable for sizing even for naked traders (→ 12.11). Evidence: no study shows naked trading beats indicator-based trading or vice versa → **(C)**; claims that removing indicators "reveals what the banks are doing" are **(D)**.

**Related:** → 24.1 What PA is · → 24.44 Definitions library · → 26 Indicator encyclopedia · → 13.25 Information overload

---

## 24.43 — Price action on XAU/USD specifically

**Level:** 🟠 Advanced

**What it is:** How gold's market structure changes the way PA concepts behave. Gold is a 23-hour, macro-driven market with a few very active windows and a lot of quiet time.

**What it's used for:** Adapting generic PA rules (written mostly for stocks, S&P futures or FX) to gold.

**How to use it (UK times; check DST weeks → 8.3):**
1. **Sessions:** Asia (23:00–07:00 UK) is often a tight range (→ 24.23); London (08:00 onward) often breaks or sweeps the Asian range (→ 10.15, 24.25); New York (13:30 data, COMEX floor-era open 13:20) brings the biggest bars; the LBMA PM auction is at 15:00 UK (→ 8.8). The 21:00–23:00 UK window is thin, with wider spreads and the daily break (→ 8.15).
2. **News bars:** US CPI, payrolls, PCE, retail sales at 13:30 UK; FOMC at 19:00 UK (18:00 in the late-October/March mismatch weeks). Pin bars, outside bars and "breakouts" in these minutes are news reactions; treat them separately in tests (→ 06).
3. **Size of moves:** daily ATR around $50–60 at a ~$3,600–3,700 price (≈1.5%) ⏳ as of December 2026 → express all thresholds in ATR, not dollars, because gold's dollar volatility changed a lot through 2024–26 (→ 7.33).
4. **Spread:** bid-only CFD charts; add the spread to buy stops and to short stops (→ 24.2, 24.39).
5. **Round numbers:** $50/$100 levels matter (Aggarwal & Lucey 2007 → 24.12); also COMEX option strikes near expiry (→ 8.11).
6. **Key reference levels:** prior-day high/low (NY close), Asian range, London open price, weekly open, month-end (→ 7.9, 8.12).
7. **Correlations:** a gold breakout against a sharp USD rally or real-yield rise is more suspect (→ 05); check DXY and US 10-year yields on the same screen.
8. **Weekend gaps:** small most weeks, large after geopolitical weekends (→ 24.36).

**Why it's good:** These adjustments remove many systematic losers (thin-hour signals, news-bar patterns, spread-triggered stops).

**Why it's bad / risks:** Gold's behaviour changes with regimes (e.g. 2025–26 central-bank buying and high volatility vs quieter 2010s); rules tuned to one regime may fail in the next.

**Expert notes:** Most of gold's big moves are driven by macro and flows (real yields, USD, central banks, ETFs → 05, 09), not by chart patterns; PA is best used for **timing and risk** within a view, not as the source of the view. Evidence: the session and volatility patterns are measurable facts (**A** for intraday volatility seasonality → 8.7); the user's tests found **no** tradable directional time-of-day effect after costs (`FINDINGS_GOLD.md`).

**Related:** → 7.33 Gold chart quirks · → 8.2 24-hour cycle · → 8.7 Volatility by hour · → 10.15–10.17 Session strategies · → 06 Event trading

---

## 24.44 — Making price action mechanical: a definitions library

**Level:** 🟠 Advanced

**What it is:** A single set of precise definitions (with default parameters) for the concepts in this section, so you can code, scan and test them consistently. All parameters are starting points to vary in robustness tests (→ 11.27), not tuned values.

**What it's used for:** Converting discretionary PA into rules for backtests, scanners and alerts (→ 19).

**How to use it (pseudocode-style definitions; ATR = ATR(20) on the same timeframe):**
1. **Bar fields:** range = H − L; body = |C − O|; body% = body ÷ range; CLV = (C − L) ÷ range.
2. **Bull trend bar:** C > O, body% ≥ 0.5, CLV ≥ 0.6. **Strong:** body% ≥ 0.6, CLV ≥ 0.8, range ≥ 1.0 ATR. **Doji:** body% ≤ 0.25.
3. **Swing high (fractal N=3):** H(i) > max(H[i−3..i−1]) and H(i) > max(H[i+1..i+3]); usable from bar i+3.
4. **Structure:** uptrend if last two confirmed swing highs and lows are both higher.
5. **Inside bar:** H ≤ H[−1] and L ≥ L[−1]. **Outside bar:** H > H[−1] and L < L[−1].
6. **Pin (bull):** lower tail ≥ 2 × body, lower tail ≥ 0.6 range, CLV ≥ 0.6, range ≥ 1 ATR.
7. **Engulfing (bull):** C[−1] < O[−1], C > O, C ≥ O[−1], O ≤ C[−1] + 0.05 ATR.
8. **NR7:** range = min(range[−6..0]). **NR4:** min of 4.
9. **H-count:** in uptrend state, count bars with H > H[−1] that follow a lower-low bar since the last trend high.
10. **Micro channel (bull):** consecutive bars with L ≥ L[−1] − 0.05 ATR; strong if ≥ 5 bars and move ≥ 2 ATR.
11. **Level break:** close beyond level by ≥ 0.25 ATR. **Failed break:** high beyond level by ≥ 0.1 ATR and a close back inside within 3 bars.
12. **TTR:** 15-bar height ≤ 2 ATR and overlap ratio > 0.7.
13. **Climax:** range ≥ 2.5 ATR, close ≥ 3 ATR beyond 20-EMA, trend ≥ 20 bars old.
14. **S/D zone:** base of 1–6 bars each ≤ 0.6 ATR range, followed by a leg ≥ 2 ATR within 3 bars.

**Why it's good:** Once written down, any idea can be tested quickly; and arguments about "is this really a pin bar?" disappear.

**Why it's bad / risks:** A mechanical definition never matches a discretionary trader's eye exactly, so PA teachers can always say "that's not how I'd read it". Too many definitions invite data mining (→ 11.11).

**Expert notes:** Fix the definitions **before** looking at results and record every variant you try, so you can correct for multiple testing (→ 11.11, 11.12). Avoid look-ahead: swings, zones and "failed" breakouts are only known after their confirmation bars. Evidence: N/A (method).

**Related:** → 23.5 Swing points · → 11.8 Look-ahead bias · → 19 Automation · → 24.45 Testing

---

## 24.45 — Testing price-action ideas honestly

**Level:** 🔴 Expert

**What it is:** A method to find out whether a PA pattern has any edge on gold, using the definitions in 24.44. Two kinds of test: an **event study** (what happens after the pattern, on average) and a **trading test** (a full rulebook with costs).

**What it's used for:** Separating real effects from the many patterns that look good in screenshots.

**How to use it:**
1. **Hypothesis first:** e.g. "A bullish pin bar at a daily support zone in a daily uptrend is followed by a higher 1H close 6 bars later more often than a random bar at the same zones."
2. **Data:** at least several years of 1H (or finer) gold data, with the feed and daily close used live (→ 11.3, 24.2).
3. **Event study:** for every occurrence, record forward returns over 1, 3, 6, 12, 24 bars in ATR units; MFE and MAE. Compare with a **control group**: (a) all bars, (b) random bars matched on time of day and location (same zone, same trend state). The pattern must beat the *matched* control, not just zero.
4. **Trading test:** full entry/stop/exit rules with spread, slippage and financing (→ 11.16–11.18).
5. **Split time** into train/check/final periods (the user's three-period gate → 11.15); a rule counts only if it passes all three.
6. **Count variants:** every threshold and filter you try is a trial; apply multiple-testing corrections (→ 11.11) or require t > 3.
7. **Sample size:** 100+ trades per variant minimum; with a standard deviation of about 1.2R per trade, an edge of +0.1R needs roughly (2 × 1.2 ÷ 0.1)² ≈ **576** trades for t ≈ 2.
8. **Robustness:** vary each parameter ±20–30%, test silver and XAU/GBP, split by session and year (→ 11.27).
9. **Forward test** small before scaling (→ 11.33, 11.34).

**Why it's good:** It is the only way to know whether a PA idea works on **your** market, timeframe and costs.

**Why it's bad / risks:** Hard work, and most ideas fail, which is uncomfortable after years of believing in them. Poor tests (look-ahead, no costs, no control group) create false confidence.

**Expert notes:** The **matched control group** is the key step most retail tests skip: many "pattern edges" disappear once you compare with random entries at the same levels in the same trend, because the edge came from the trend or the level, not the bar shape. The user's existing scripts in `gold-research/` (e.g. `daily_edge_test.py`, `session_test.py`) already implement the three-period gate and costs and can be extended for PA events. Evidence: method **(A)** as statistical practice.

**Related:** → 7.35 Testing TA ideas · → 11 Backtesting · → 11.15 Three-period gate · → 24.44 Definitions · → 22.27 Luck vs skill

---

## 24.46 — The evidence, concept by concept

**Level:** 🔴 Expert

**What it is:** A summary rating of the concepts in this section on the vault's scale: **(A)** strong independent evidence, **(B)** some or mixed evidence, **(C)** widely used but little evidence, **(D)** myth or unfalsifiable. Ratings refer to evidence that the idea helps **predict prices or improve trading results**, not whether it is a useful description.

**What it's used for:** Deciding where to spend testing time, and how much confidence to place in an idea before your own tests.

**How to use it (the table):**

| Concept | Rating | Basis |
|---|---|---|
| Volatility clusters; contraction → later expansion (24.35) | **A** | Decades of volatility research (ARCH/GARCH); direction not implied |
| Medium-term trend persistence (24.6, 24.7, 24.41 HTF filter) | **A** | Time-series momentum across futures incl. gold (→ 10.8) |
| Intraday volatility by session (24.43) | **A** | Measurable seasonality (→ 8.7) |
| Round numbers as barriers/order clusters (24.12) | **B** | Osler 2003 (FX); Aggarwal & Lucey 2007 (gold) |
| Support/resistance reactions (24.10, 24.11) | **B** | Osler 2000 (FX firms' levels); mechanism = order clustering |
| Stop clustering beyond levels → false breaks (24.25) | **B** (mechanism) / **C** (as a rule) | Osler 2003; few independent tests of fade rules |
| Dow theory rules (24.7) | **B** | Brown, Goetzmann & Kumar 1998 (historical, stocks) |
| Classical reversal patterns (24.27) | **B/C** | Lo, Mamaysky & Wang 2000: modest information in stocks |
| Candlestick patterns (24.28, 24.31) | **C** | Mixed: Caginalp & Laurent 1998 positive (S&P 500 stocks); Marshall, Young & Rose 2006 negative |
| Brooks concepts: H2/L2, always-in, micro channels, wedges, final flags, MTR, spike & channel (24.15–24.27) | **C** | Author's experience-based probabilities; no independent tests found |
| S/D zones, freshness, odds enhancers (24.13, 24.14) | **C** | Educator material; no independent tests found |
| Inside/outside bars, fakeys, key reversals, NR4/NR7 direction (24.29–24.35) | **C** | Author/educator tests only |
| Measured moves, gap types (24.20, 24.36) | **C** | Descriptive; author statistics on stocks |
| "All gaps get filled"; "a pin bar shows the banks' orders"; "naked charts reveal institutions" | **D** | Unfalsifiable or contradicted by data |

**Why it's good:** Puts all ideas on one honest scale, so you prioritise testing the plausible ones.

**Why it's bad / risks:** Absence of published evidence is not proof of no edge: some discretionary traders may profit from skills that simple rules miss. Ratings will change as new evidence appears ⏳.

**Expert notes:** The pattern across the literature: effects tied to a **mechanism** (order clustering, volatility persistence, slow-moving trends) hold up better than effects tied to a **shape**. Use that as a guide for gold: favour PA ideas that rely on levels, volatility and trend, and treat pure bar shapes as triggers whose value must be proven against random entries (→ 24.45).

**Related:** → 7.34 Academic evidence on TA · → 22.21 Evidence: other gold patterns · → 23.77 ICT evidence · → 11.11 Multiple testing

---

## 24.47 — A complete price-action trading plan

**Level:** 🔴 Expert

**What it is:** A written plan that turns this section into daily practice: what you trade, when, which setups, exact rules, risk, review. It should fit on two pages, and every rule must be checkable afterwards.

**What it's used for:** Pre-commitment (→ 13.21), consistent journaling, and honest testing of whether PA works for you.

**How to use it (template; fill in your own numbers):**
1. **Market & feed:** XAU/USD spot CFD/spread bet at [broker], bid chart, NY-close daily bars (→ 24.2). Also watch DXY and US 10-year yield.
2. **Timeframes:** daily (bias) → 1H (setup) → 15m (trigger) (→ 24.41).
3. **Trading hours:** 07:45–11:30 and 13:15–16:30 UK; no new trades 10 minutes before to 20 minutes after tier-1 US data; no trades in the 21:00–23:00 thin window (→ 24.43).
4. **Pre-session (15 min):** mark daily/weekly levels, round numbers, Asian range, prior-day high/low; write the bias (long-only / short-only / range) and the reason (→ 20).
5. **Setups allowed (max 2–3, each with its rulebook):** (a) H2 pullback in the daily trend (→ 24.37); (b) failed breakout of the Asian range or prior-day extreme (→ 24.25); (c) breakout with follow-through from a TTR after London opens (→ 24.38).
6. **Risk:** 0.5% of equity per trade while testing; max 2 trades a day; daily loss limit −1.5%; weekly −3%; stop after 3 consecutive losses in a day (→ 12.20).
7. **Stops & targets:** structural stop + 0.25× ATR buffer (→ 24.39); partial at 1.5R, trail the rest; time stop at 16:30 UK.
8. **Journal fields:** setup ID, timeframe, session, HTF bias, level type, signal-bar metrics (body%, CLV, range/ATR), entry, stop, target, R result, MFE/MAE, rule breaks, screenshot before and after (→ 13.22).
9. **Review:** weekly (rule breaks, costs); monthly (expectancy per setup in R, with confidence intervals → 24.40); kill a setup if after 100 trades its expectancy is ≤ 0 after costs.
10. **Validation path:** backtest/event study (→ 24.45) → 3 months demo → 3 months live at minimum size → scale only if live results are within the backtest range (→ 11.34).
11. **Worked sizing check:** £8,000 account × 0.5% = **£40 risk**; a 15m setup with a $7.20 stop → £40 ÷ 7.20 = **£5.56 per $1**; a 1H setup with $14.50 stop → **£2.76 per $1**.

**Why it's good:** A plan makes PA testable and stops the slide into "reading the chart" emotionally, which is where discretionary traders lose most.

**Why it's bad / risks:** A plan cannot create an edge; it only reveals whether you have one. Over-detailed plans get abandoned; too-vague plans cannot be checked.

**Expert notes:** Expect most PA setups to show little or no edge after costs when tested strictly (→ 24.46, `FINDINGS_GOLD.md`). Keep the low-cost long-term gold holding separate from your trading account (→ 10.6, 22.29) so trading results are judged on their own. Review whether the trading account would have done better simply holding gold over the same period (→ 11.28).

**Related:** → 10.33 Writing the rulebook · → 12.35 Risk plan template · → 13.21 Rules-based trading · → 20 Routines & SOPs · → 22.33 Final checklist
