# 25 — Chart & Candlestick Pattern Encyclopedia

> Every chart pattern, candlestick pattern and harmonic pattern a trader is likely to meet, written as a reference you can code. Each entry gives a precise identification rule, the usual entry, stop and target conventions, the measured-move target, the signs that it is failing, and an honest evidence rating. The section ends with how to detect patterns with an algorithm, how to test them without fooling yourself, what the research says, and how patterns behave on gold (XAU/USD). All gold prices are **illustrative** (mostly $3,500–$4,100 with a daily ATR of about $70, in line with late-2026 trading ⏳). They are not forecasts.
> **Not financial advice.** Most patterns have weak or no proven edge after costs once they are defined precisely and tested out of sample, and leveraged gold traders lose money every day trading "textbook" shapes. Use patterns to define where you are wrong and how much you risk, never as a promise of where price will go.

**Contents**
**Part A — Foundations:** 25.1 How to use this encyclopedia: pattern grammar & evidence ratings · 25.2 Mechanical building blocks: swings, tolerance, breakouts, throwbacks
**Part B — Chart patterns (reversal):** 25.3 Head & shoulders top · 25.4 Inverse head & shoulders · 25.5 Complex & failed (busted) head & shoulders · 25.6 Double top (incl. Adam & Eve) · 25.7 Double bottom · 25.8 Triple tops & bottoms, three rising valleys / falling peaks · 25.9 Rounding tops & bottoms (saucers) · 25.10 V-reversals, spikes, key reversal & outside reversal bars · 25.11 Island reversals · 25.12 Bump-and-run reversal · 25.13 Horn & pipe tops and bottoms · 25.14 Quasimodo (over-and-under) · 25.15 Three drives · 25.16 Diamond tops & bottoms · 25.17 Broadening formations (megaphones, broadening wedges)
**Part B — Chart patterns (continuation & bilateral):** 25.18 Flags & the high-and-tight flag · 25.19 Pennants · 25.20 Rectangles · 25.21 Ascending triangle · 25.22 Descending triangle · 25.23 Symmetrical triangle · 25.24 Rising wedge · 25.25 Falling wedge · 25.26 Channels · 25.27 Cup & handle · 25.28 Volatility contraction pattern (VCP) · 25.29 Measured move up/down · 25.30 Gaps: common, breakaway, runaway, exhaustion · 25.31 Dead-cat bounce · 25.32 Other chart patterns: quick reference (Wolfe waves, scallops, 2B, springs & more)
**Part C — Candlestick patterns:** 25.33 Candle anatomy & mechanical definitions · 25.34 Doji family & spinning top · 25.35 Hammer, hanging man & pin bar · 25.36 Inverted hammer & shooting star · 25.37 Marubozu & belt hold · 25.38 Engulfing & outside bar · 25.39 Harami, harami cross & inside bar · 25.40 Piercing line, dark cloud cover & the on-neck family · 25.41 Tweezer tops & bottoms · 25.42 Morning star & evening star · 25.43 Abandoned baby · 25.44 Three white soldiers & three black crows · 25.45 Three inside & three outside up/down · 25.46 Kicker, separating lines & counterattack lines · 25.47 Rising & falling three methods, mat hold · 25.48 Tasuki gaps & other gap candles · 25.49 Other candlestick patterns: quick reference
**Part D — Harmonic patterns:** 25.50 Harmonic basics & the AB=CD · 25.51 Gartley · 25.52 Bat & alternate bat · 25.53 Butterfly · 25.54 Crab & deep crab · 25.55 Shark & 5-0 · 25.56 Cypher
**Part E — Detection, testing, evidence & gold:** 25.57 Detecting patterns algorithmically · 25.58 Testing patterns honestly · 25.59 What the evidence says: ratings table · 25.60 How patterns behave on XAU/USD (and a pattern-trading SOP)

---

## 25.1 — How to use this encyclopedia: pattern grammar & evidence ratings

**Level:** 🟢 Zero

**What it is:** A **pattern** is a recurring shape in price that traders believe tells them something about what comes next. There are three families:
- **Chart patterns:** shapes built from many bars, such as head and shoulders, triangles and flags (Part B).
- **Candlestick patterns:** one to five candles, mostly from the Japanese rice-trading tradition popularised in the West by Steve Nison (Part C).
- **Harmonic patterns:** zig-zag shapes whose legs must match Fibonacci ratios (Part D).

Every entry in this section follows the same "grammar", so you can compare patterns and code them:
1. **Context:** what must come before (e.g. "a prior uptrend").
2. **Identification rule:** the exact conditions, with tolerances.
3. **Trigger:** the event that turns the shape into a trade, usually a **breakout**: a close beyond a boundary line.
4. **Entry:** at the trigger close, on a stop order beyond the boundary, or on a **retest** of the boundary.
5. **Stop:** the price that proves the idea wrong (the *invalidation*).
6. **Target:** usually a **measured move**: the pattern's height added to (or subtracted from) the breakout price.
7. **Failure signs:** what tells you early that it is not working.
8. **Evidence rating** (vault standard): **(A)** strong independent evidence · **(B)** some evidence / mixed · **(C)** widely used but little evidence · **(D)** myth or unfalsifiable.

**What it's used for:** Turning a vague "that looks like a top" into a written plan with an entry, a stop and a target, and into rules a computer can test.

**How to use it:**
1. Mark the context first (trend, key levels, session, news time; → 07, → 24).
2. Check the identification rule strictly. If it fails a rule, it is not the pattern, however much you want it to be.
3. Wait for the trigger. An untriggered pattern is just a guess.
4. Compute reward-to-risk before entering. Worked example (illustrative rectangle on XAU/USD daily): range $3,700–$3,800, breakout close $3,812, stop below the range midpoint at $3,748, target $3,800 + $100 = $3,900. Risk = 3,812 − 3,748 = $64; reward = 3,900 − 3,812 = $88; reward-to-risk ≈ **1.4**.
5. Size from the stop distance (→ 12), not from how good the pattern looks.
6. Log every pattern you trade *and* every one you skip, so you can measure it later (→ 25.58).

**Why it's good:** Patterns package a full trade plan into one picture. A common grammar stops you mixing up ideas and makes testing possible.

**Why it's bad / risks:** Pattern names give a false sense of science. Shapes are spotted with hindsight, and the same chart can be labelled three different ways. Measured-move targets are conventions, not laws.

**Expert notes:** Treat every pattern as a **hypothesis about order flow** (where stops and breakout orders sit, → 08, → 23.12), not as a magic shape. The best-supported "pattern" ideas are the ones that line up with known effects: trend-following and momentum (→ 7.28, → 7.34), volatility clustering (quiet periods are followed by expansion) and order clustering at round numbers and obvious levels (Osler's FX research, → 7.34). The ratings in this section are judgements from the research summarised in 25.59. Where a rating rests mostly on a single author's own data (Bulkowski), it is never higher than (C).

**Related:** → 25.2 Building blocks · → 25.59 Evidence table · → 7.24 Chart patterns overview · → 7.25 Candlestick overview · → 12 Risk management

---

## 25.2 — Mechanical building blocks: swings, tolerance, breakouts, throwbacks

**Level:** 🔵 Beginner

**What it is:** The handful of definitions every pattern below reuses. If you fix these once, every pattern becomes codeable.
- **Swing high / swing low (pivot, fractal):** a bar whose high is higher than the N bars either side (N = 2 is the classic "Williams fractal"; → 23.5). Alternative: a **zig-zag** that records a swing only after price reverses by k × ATR (k = 2–3 is common). ATR is the Average True Range, a measure of typical bar size (→ 7.14).
- **Tolerance ("about equal"):** two peaks are "equal" if they are within a set distance. Use volatility units, e.g. within 0.5 × ATR(14). Lo, Mamaysky & Wang (2000) used "within 1.5% of their average" for stocks.
- **Pattern height:** the vertical distance from the most extreme point to the boundary line (e.g. head to neckline).
- **Breakout:** a **close** beyond the boundary, optionally by a filter (e.g. 0.25 × ATR) to avoid tiny pokes.
- **Throwback / pullback:** after an *upward* breakout, price returning to the broken line is a **throwback**; after a *downward* breakout it is a **pullback** (Bulkowski's terms; many traders just say "retest").
- **Confirmation lag:** a swing point is only known N bars (fractal) or k × ATR (zig-zag) *after* it happens. Any test that "knows" the pivot on the bar it forms has look-ahead bias (→ 11.8).
- **Trend context:** e.g. "uptrend" = close above the 50-bar simple moving average and the 50-bar SMA rising over the last 10 bars. Candlestick studies often use a short-term rule such as "close below the 10-bar SMA" for "downtrend".

**What it's used for:** Making patterns objective and comparable, and avoiding hindsight.

**How to use it:**
1. Pick a timeframe and an ATR length (14 is standard).
2. Example (XAU/USD daily, ATR(14) = $70): tolerance for "equal highs" = 0.5 × 70 = **$35**. Peaks at $4,020 and $4,012 differ by $8 → equal. Peaks at $4,020 and $3,960 differ by $60 → not equal.
3. Breakout filter = 0.25 × 70 = **$17.50**. A neckline at $3,900 is "broken" only on a daily close below $3,882.50.
4. Minimum pattern size: require height ≥ 2 × ATR (here $140) so the target clears costs and noise.
5. Time limit: if no breakout within, say, 2 × the pattern's width in bars, delete the pattern.

**Why it's good:** Removes the main source of self-deception: redrawing lines after the fact. Volatility units make rules work across price levels (gold at $1,300 and $4,000 need different dollar tolerances).

**Why it's bad / risks:** Every parameter choice (N, k, tolerance, filter) changes which patterns "exist", and trying many settings is data mining (→ 11.10). Close-based breakouts give worse entries than intrabar ones; intrabar ones give more false breakouts. There is no free choice.

**Expert notes:** Decide parameters **before** looking at results and keep them few. Professionals often run the same rule with two or three nearby parameter sets and only trust results that hold across all of them (→ 11.27). On gold CFDs, "close" depends on your broker's server time (most use 17:00 New York, which is 22:00 UK in winter), so daily patterns can differ between brokers (→ 25.60). Evidence rating for the building blocks themselves: not applicable. They are measurement tools.

**Related:** → 23.5 Swing points · → 7.14 ATR · → 7.27 Breakouts vs false breakouts · → 25.57 Algorithmic detection · → 11.8 Look-ahead bias

---

## 25.3 — Head & shoulders top

**Level:** 🔵 Beginner

**What it is:** The most famous reversal pattern. After an uptrend, price makes three peaks: a **left shoulder**, a higher **head**, and a lower **right shoulder** roughly level with the left. The two troughs between them define the **neckline**. A close below the neckline completes the pattern and is read as the uptrend ending.

**Identification rule (mechanical):** five consecutive confirmed swings P1 (high), T1 (low), P2 (high), T2 (low), P3 (high), where:
1. Prior uptrend (e.g. P1 is above the 50-bar SMA and the SMA is rising).
2. Head P2 > P1 and P2 > P3, by at least 0.5 × ATR.
3. Shoulders "equal": |P1 − P3| ≤ 1 × ATR (Lo, Mamaysky & Wang used within 1.5% of their average).
4. Troughs similar: |T1 − T2| ≤ 1 × ATR (the neckline may slope a little).
5. Height (P2 minus neckline at the head) ≥ 2 × ATR.
6. Trigger: a close below the neckline (extended to the current bar) minus the breakout filter, within 2 × pattern width.

**What it's used for:** Shorting the end of an uptrend, or taking profit on longs.

**How to use it (illustrative XAU/USD daily, ATR $70):**
1. LS $3,980, T1 $3,900, head $4,060, T2 $3,900, RS $3,975. Neckline flat at $3,900.
2. Height = 4,060 − 3,900 = **$160**. Measured target = 3,900 − 160 = **$3,740**.
3. **Aggressive entry:** daily close $3,885. Stop above RS + buffer = $3,985. Risk $100, reward 3,885 − 3,740 = $145 → **1.45R**.
4. **Retest entry:** sell a pullback to the neckline at $3,900, stop $3,935 (neckline + 0.5 ATR). Risk $35, reward $160 → **4.6R**, but you miss trades that never pull back.
5. Time stop: exit if the target is not reached within about the pattern's width in bars.

**Failure signs:** a close back above the neckline within a few bars; a close above the right shoulder (the pattern is "busted", → 25.5); a breakout on a news spike (e.g. a 13:30 UK data candle) that is fully retraced in the next session.

**Why it's good:** Clear invalidation, easy to define mechanically, and it marks the first lower high, which is also what trend-structure traders look for (→ 24).

**Why it's bad / risks:** Traders "see" heads and shoulders in every top; the right shoulder is often sold before the neckline breaks, and many of those trades fail. Stops above the right shoulder are wide.

**Expert notes:** Evidence rating **(B−/C)**: it is the most-studied chart pattern and results are mixed.
- **Bulkowski's own data** (US stocks, bull markets, as summarised on his website): a "break-even failure rate" (price fails to move 5% after breakout) of about 19%, an average decline of about 16%, a pullback to the neckline in about 68% of cases, and about 51% reaching the measured target. These are one author's unreviewed figures on stocks, and they do not transfer to leveraged gold CFDs.
- **Lo, Mamaysky & Wang (2000, *Journal of Finance*)** found that the return distribution after automatically detected patterns differed from normal days in US stocks (1962–1996), i.e. there was some information, but did not show profits after costs.
- **Osler (1998, NY Fed)** found H&S trading on US stocks was not profitable. **Chang & Osler (1999, *Economic Journal*)** tested H&S on daily dollar exchange rates (1973–1994) with a computer algorithm and found that simpler momentum and moving-average rules did better.
- **Savin, Weller & Zvingelis (2007, *Journal of Financial Econometrics*)**, S&P 500 and Russell 2000 stocks 1990–1999: little support as a stand-alone strategy, but evidence the pattern predicted lower excess returns over 1–3 months.

**Related:** → 25.4 Inverse H&S · → 25.5 Busted H&S · → 25.14 Quasimodo · → 7.24 Chart patterns · → 25.59 Evidence

---

## 25.4 — Inverse head & shoulders

**Level:** 🔵 Beginner

**What it is:** The mirror image of 25.3 at the bottom of a downtrend: three troughs (left shoulder, lower head, right shoulder) with a **neckline** across the two intervening highs. A close above the neckline completes it.

**Identification rule:** swings T1 (low), P1 (high), T2 (low), P2 (high), T3 (low) after a downtrend, with T2 < T1 and T2 < T3 by ≥ 0.5 × ATR; |T1 − T3| ≤ 1 × ATR; |P1 − P2| ≤ 1 × ATR; height ≥ 2 × ATR; trigger = close above the neckline plus filter.

**What it's used for:** Buying the end of a decline with a defined stop. On gold it is often watched after sharp sell-offs, when traders look for a base.

**How to use it (illustrative XAU/USD daily):**
1. LS $3,560, P1 $3,680, head $3,500, P2 $3,680, RS $3,565. Neckline $3,680.
2. Height = 3,680 − 3,500 = **$180**. Target = 3,680 + 180 = **$3,860**.
3. Breakout entry: close $3,695, stop below RS at $3,555 → risk $140, reward $165 → **1.2R**. Poor.
4. Retest entry: buy $3,690 on the throwback, stop $3,640 (neckline − ~0.7 ATR) → risk $50, reward $170 → **3.4R**.
5. Many traders split: half at breakout, half on the retest.

**Failure signs:** close back below the neckline; close below the right shoulder; breakout in thin hours (late New York / Asian holiday) with no follow-through in London.

**Why it's good:** Gives a structured way to "catch a bottom" only *after* price has proved it can make a higher low and break a level.

**Why it's bad / risks:** Bottoms in gold are often V-shaped after news (→ 25.10), so waiting for a full inverse H&S means missing many turns, and the pattern is often seen inside ongoing downtrends where it fails.

**Expert notes:** Evidence **(C)**: less academic work than H&S tops (Lo, Mamaysky & Wang included it in their 10 patterns; Savin et al. 2007 covered tops only). Classic texts (Edwards & Magee) stress that bottoms need rising volume on the breakout; on spot gold and CFDs "volume" is only tick count, so use COMEX gold futures volume if you want that filter (→ 7.18). A useful refinement: only take the long if the higher timeframe is not in a clear downtrend (e.g. weekly close above the 20-week SMA).

**Related:** → 25.3 H&S top · → 25.7 Double bottom · → 25.27 Cup & handle · → 7.18 Volume on gold

---

## 25.5 — Complex & failed (busted) head & shoulders

**Level:** 🟡 Intermediate

**What it is:**
- **Complex H&S:** more than one left or right shoulder, or a double head. Rule: allow 2+ shoulders on each side, as long as shoulder peaks sit within tolerance of each other and below the head.
- **Failed / busted H&S:** the pattern triggers (neckline broken) but price reverses and closes beyond the far side of the pattern (above the right shoulder for a top). Bulkowski describes a "bust" as price moving less than 10% in the breakout direction before reversing and closing beyond the other side of the pattern (his definition, made for stocks).

**What it's used for:** Complex versions widen what counts as the pattern. Busted versions are a **trade in the opposite direction**: everyone who shorted the neckline break now has stops above the right shoulder, and their buy-backs fuel a rally (→ 8.22 stop runs, → 23.16 liquidity sweeps).

**How to use it (busted top, illustrative):**
1. H&S top as in 25.3: neckline $3,900, RS $3,975, head $4,060.
2. Price closes at $3,885 (trigger), falls to $3,860, then rallies.
3. Busted when price closes above the right shoulder: daily close $3,990.
4. Long $3,990, stop back below the neckline at $3,890 → risk $100. First target: the head $4,060 (+$70, 0.7R); second: head + one pattern height = $4,060 + $160 = $4,220 (+$230, **2.3R**).
5. Alternatively trade the "failure" sooner: if price closes back above the neckline within 3 bars of the trigger, exit the short (don't reverse yet).

**Failure signs (of the bust trade):** price stalls at the head and closes back below the right shoulder.

**Why it's good:** Turns the most common failure mode into a signal; trapped traders are a real, explainable source of order flow.

**Why it's bad / risks:** Double whipsaw: you can lose on the short and then on the reversal. Busts happen in strong trends, which gold often is, but also in chop.

**Expert notes:** Evidence **(C)**. "From failed patterns come fast moves" is an old floor-trader saying, consistent with stop-cluster research (Osler 2003, → 7.34) but not specifically tested on gold. Test bust rules separately from the original pattern: they have different win rates and different cost sensitivity. ICT/SMC traders call a similar idea a "failed swing" or "liquidity grab" (→ 23).

**Related:** → 25.3 H&S top · → 25.14 Quasimodo · → 23.16 Liquidity sweeps · → 7.27 False breakouts

---

## 25.6 — Double top (incl. Adam & Eve)

**Level:** 🔵 Beginner

**What it is:** Two peaks at about the same price, separated by a trough. The **confirmation point** is the trough low: a close below it completes the pattern (the "M" shape). Without that close, it is just two highs.

**Identification rule:** swings P1 (high), T (low), P2 (high), with:
1. Prior uptrend into P1.
2. |P1 − P2| ≤ 0.5 × ATR.
3. Depth: min(P1, P2) − T ≥ 2 × ATR (Bulkowski uses a percentage drop, roughly 10% or more for stocks; for gold, ATR units are more sensible).
4. Separation: at least ~10 bars between peaks (so it is not one choppy top).
5. Trigger: close below T minus filter.

**Adam & Eve variants** (Bulkowski's naming): **Adam** = narrow, spiky peak (one or two bars); **Eve** = wide, rounded peak. Four combinations: Adam-Adam, Adam-Eve, Eve-Adam, Eve-Eve. Bulkowski reports that the variants perform differently in his stock data; check before using the distinction.

**What it's used for:** Selling a failed attempt to make new highs.

**How to use it (illustrative XAU/USD 4-hour, ATR(14, 4H) = $25):**
1. P1 $4,020, T $3,940, P2 $4,012. Equal within $12.50? |4,020 − 4,012| = $8 ✓. Depth 4,012 − 3,940 = $72 ≥ $50 ✓.
2. Height = average peak (4,016) − 3,940 = **$76**. Target = 3,940 − 76 = **$3,864**.
3. Entry on 4H close $3,935; stop above P2 + buffer, $4,025 → risk $90, reward $71 → **0.8R**. Not worth it.
4. Better: wait for a pullback to $3,945 and stop at $3,972 (half-way back into the pattern) → risk $27, reward $81 → **3R**, accepting fewer fills.

**Failure signs:** close above the higher peak (buy-side liquidity taken and accepted, → 23.13); quick reclaim of the trough.

**Why it's good:** Simple, very common, clean invalidation.

**Why it's bad / risks:** Selling the second peak *before* the trough breaks is the classic beginner error: most "double tops" in an uptrend resolve higher. Equal highs are also obvious stop targets, so price often spikes above P2 first (making it a triple top attempt or a sweep).

**Expert notes:** Evidence **(C)**. Lo, Mamaysky & Wang included double tops and bottoms in their automated set; results were mixed across patterns and markets. A common refinement is the "**ugly double top**" (second peak lower than the first) which some practitioners treat as stronger; there is no independent evidence either way. In ICT terms, the second peak slightly above the first followed by a trough break is a sweep + market structure shift (→ 23.10, 23.16).

**Related:** → 25.7 Double bottom · → 25.8 Triple tops · → 23.13 Equal highs & lows · → 25.14 Quasimodo

---

## 25.7 — Double bottom

**Level:** 🔵 Beginner

**What it is:** Two lows at about the same price with a peak between ("W"). A close above the intervening peak completes it.

**Identification rule:** T1 (low), P (high), T2 (low) after a downtrend; |T1 − T2| ≤ 0.5 × ATR; P − max(T1, T2) ≥ 2 × ATR; ≥ 10 bars apart; trigger = close above P plus filter. Variant: **undercut double bottom** where T2 dips below T1 then closes back above it (a "spring" in Wyckoff language, a "2B" in Victor Sperandeo's, → 25.32).

**What it's used for:** Buying after a decline has failed twice at the same level.

**How to use it (illustrative XAU/USD daily, ATR $70):**
1. T1 $3,520, P $3,650, T2 $3,528. |8| ≤ $35 ✓. Depth 3,650 − 3,528 = $122 (≥ $140? ✗). This fails the 2 × ATR rule, so under strict rules **it is not a valid daily double bottom**. Either skip it or drop to a lower timeframe where it qualifies.
2. Suppose instead P = $3,680: depth $152 ✓. Height = 3,680 − 3,524 (average low) = **$156**. Target = 3,680 + 156 = **$3,836**.
3. Entry on close $3,695, stop $3,620 (half-way into the pattern) → risk $75, reward $141 → **1.9R**.

**Failure signs:** close back below P after the breakout; a new low below both bottoms (then watch for a bearish continuation).

**Why it's good:** Intuitive "support held twice" logic, easy to code. Undercut versions build in the stop-run behaviour that genuinely happens around equal lows.

**Why it's bad / risks:** Buying the second low without the peak breakout is catching a falling knife. In strong downtrends, "double bottoms" become stepping stones lower.

**Expert notes:** Evidence **(C)**. Step 1 above is deliberate: strict rules throw away many patterns you would "see" by eye, which is exactly why discretionary pattern traders' memories overstate success. On gold, equal lows at round numbers ($3,500, $3,600) often coincide with option strikes and resting orders (→ 7.8), which is a more defensible reason for the level to matter than the "W" shape itself.

**Related:** → 25.6 Double top · → 25.8 Triple bottoms · → 7.8 Round numbers · → 25.32 2B & springs

---

## 25.8 — Triple tops & bottoms, three rising valleys / three falling peaks

**Level:** 🟡 Intermediate

**What it is:**
- **Triple top:** three peaks within tolerance, with two troughs between; a close below the *lowest* trough completes it. **Triple bottom** is the mirror.
- **Three falling peaks** (bearish) and **three rising valleys** (bullish) are Bulkowski's names for three successively lower highs (or higher lows) followed by a break of the relevant low (high). They are really "trend change in progress" patterns.

**Identification rule (triple top):** P1, T1, P2, T2, P3 with max(P) − min(P) ≤ 0.75 × ATR; min(P) − max(T1, T2) ≥ 2 × ATR; trigger = close below min(T1, T2) − filter.

**What it's used for:** Same as double tops, with one more failed test of the high, which many traders see as stronger evidence of supply.

**How to use it (illustrative XAU/USD daily):**
1. Peaks $4,000, $4,010, $3,995 (spread $15 ✓); troughs $3,860 and $3,870. Confirmation level = $3,860.
2. Height = average peak (~$4,002) − 3,860 = **$142**; target = 3,860 − 142 = **$3,718**.
3. Entry close $3,850, stop $3,935 (mid-pattern) → risk $85, reward $132 → **1.6R**.

**Failure signs:** a fourth push that closes above all three peaks. Many "triple tops" become ascending triangles or rectangles that break *up* (→ 25.20, 25.21).

**Why it's good:** Three tests of a level make it very obvious, which makes the break more meaningful to more participants.

**Why it's bad / risks:** Rare in clean form; long formation time; and an obvious level is also an obvious stop pool that gets run.

**Expert notes:** Evidence **(C)**. The distinction between a triple top and a rectangle is purely whether price breaks down or up, which is a reminder that pattern names are often assigned after the outcome. Code both as "range with ≥ 3 touches" and test the breakout direction instead (→ 25.20).

**Related:** → 25.6 Double top · → 25.20 Rectangles · → 25.21 Ascending triangle · → 7.7 Support & resistance

---

## 25.9 — Rounding tops & bottoms (saucers)

**Level:** 🟡 Intermediate

**What it is:** A slow, curved turn: price decelerates, goes sideways, then accelerates the other way, tracing a bowl (bottom, "saucer") or dome (top). Classic texts note volume often follows the same U-shape for bottoms (high, drying up, rising again).

**Identification rule (mechanical proxy):** over a window of W bars (e.g. 40–120 daily bars), fit a quadratic regression close = a + b·t + c·t² . Rounding bottom if c > 0, the fitted minimum lies in the middle third of the window, R² ≥ 0.7, and the left rim and right rim are within 1 × ATR of each other. Trigger: close above the left rim high (for bottoms). Rounding top: c < 0, mirror rules.

**What it's used for:** Spotting slow accumulation or distribution in longer-term charts (daily, weekly).

**How to use it (illustrative XAU/USD weekly):**
1. Left rim $3,950, bowl low $3,450, right side rises back towards $3,950 over ~30 weeks.
2. Trigger: weekly close above $3,950. Height = 3,950 − 3,450 = **$500**; full measured target $4,450 (many traders use only half the height, $4,200, because saucers rarely deliver the full move quickly).
3. Stop: below the most recent weekly swing low inside the right side, e.g. $3,780 → risk from $3,970 entry = $190; reward to $4,200 = $230 → **1.2R**; to $4,450 = $480 → **2.5R**.

**Failure signs:** price stalls at the rim and forms a handle that breaks down (→ 25.27); the curve flattens into a long range.

**Why it's good:** Captures slow regime changes that indicators miss; low-noise on weekly charts.

**Why it's bad / risks:** Very subjective by eye; takes months; the "pattern" can only be confirmed late, and the right side may simply roll over.

**Expert notes:** Evidence **(C)**. Lo, Mamaysky & Wang included "rounding tops/bottoms" in their 10 kernel-detected patterns. Zapranis & Tsinaslanidis (2012) proposed a rule-based detector for saucers on US stocks; results are author-specific. Gold's multi-year 2013–2019 base below roughly $1,350–1,375, which broke in mid-2019, is often described as a large base (some call it a saucer, others an inverse H&S or cup), a good reminder that labels for big bases are interchangeable.

**Related:** → 25.27 Cup & handle · → 25.4 Inverse H&S · → 15 History · → 25.57 Algorithmic detection

---

## 25.10 — V-reversals, spikes, key reversal & outside reversal bars

**Level:** 🟡 Intermediate

**What it is:** Sharp turns with no base.
- **V-reversal / spike:** a steep move that reverses with similar speed. Mechanical: a swing high/low where both the leg in and the leg out exceed 3 × ATR within ≤ 5 bars each.
- **Key reversal day (bearish):** in an uptrend, the bar makes a new N-bar high (e.g. 20-day) but **closes below the previous close**. Bullish: new N-bar low, close above the prior close.
- **Outside reversal bar:** the bar's range engulfs the prior bar's range (higher high *and* lower low) and it closes beyond the prior bar's low (bearish) or high (bullish).
- **Two-bar reversal:** a large bar in the trend direction followed by an equally large bar in the opposite direction closing near the first bar's open.

**What it's used for:** Fading exhausted moves, especially after news spikes and blow-off tops.

**How to use it (illustrative XAU/USD daily):**
1. Gold rallies from $3,800 to a new 20-day high of $4,050 on a CPI day, then closes at $3,960, below yesterday's close of $3,985 → bearish key reversal.
2. Short next day below the reversal bar's low ($3,945), stop above its high ($4,055) → risk $110. That is 1.6 × ATR, so size smaller.
3. Target: the prior swing low or 2R ($3,725).

**Failure signs:** the next bar closes above the reversal bar's midpoint; the high is taken out within 3 bars.

**Why it's good:** Catches turns early; a key reversal shows rejection of new highs in one bar.

**Why it's bad / risks:** Stops are wide (the bar's full range). In strong trends, key reversals appear repeatedly and fail. On gold, many "reversal days" are just the second half of a news whipsaw (→ 06).

**Expert notes:** Evidence **(C)**. Studies of single-bar reversal rules in futures are old and mixed, and I am not aware of robust out-of-sample evidence on gold. V-reversals are only identifiable after the fact; as an entry rule you are really trading the bar patterns above. Blow-off tops (parabolic rise, then a V) are discussed in → 15 (e.g. the January 2026 record, → 15.23) and → 32. A V-bottom on gold after a forced-liquidation sell-off (margin calls, → 08) is common; waiting for a base can mean missing the whole move.

**Related:** → 25.38 Engulfing & outside bar · → 25.11 Island reversals · → 06 Event trading · → 15.23 2026 record & crash

---

## 25.11 — Island reversals

**Level:** 🟡 Intermediate

**What it is:** A group of bars isolated by a **gap** on each side. In an uptrend: price gaps up, trades for one or more bars, then gaps down, leaving the "island" stranded above both gaps. The bottom version is the mirror. It shows that buyers who bought the gap-up are now trapped.

**Identification rule (bearish):** bar g1 with Low[g1] > High[g1 − 1] (gap up); island bars g1…g2 − 1; bar g2 with High[g2] < min(Low[g1…g2 − 1]) (gap down); the two gaps overlap in price (the island sits fully above the overlapping gap zone). Island length 1–20 bars. Trigger: the close of bar g2.

**What it's used for:** Spotting abrupt sentiment reversals, often around news.

**How to use it (illustrative COMEX gold futures daily):**
1. Monday gaps up from a Friday high of $3,905 to open at $3,925; the island trades $3,925–$3,990 for three days; Thursday gaps down and opens at $3,895, below the island low of $3,925.
2. Short at Thursday's close of $3,880, stop above the island high ($3,995) → risk $115. Or a tighter stop above the gap zone ($3,930) → risk $50.
3. Target: no standard measured move; use the prior swing low or 2R ($3,780 with the tight stop).

**Failure signs:** the second gap is filled (price trades back into the island) within 1–3 bars.

**Why it's good:** Very clear "trapped traders" logic; objective to code.

**Why it's bad / risks:** On **spot gold and CFDs, true gaps are rare** because the market trades about 23 hours a day; you mainly see them on Sunday opens, after the daily break, and on futures charts with session gaps. Islands on intraday spot charts are mostly artefacts of broker feeds.

**Expert notes:** Evidence **(C)**. Bulkowski catalogues island reversals in his encyclopedia; I know of no independent test on gold. If you want to study gaps on gold, use COMEX GC futures (regular trading hours charts produce more gaps) or weekly bars, and be explicit about which session you used (→ 25.30, → 11.6).

**Related:** → 25.30 Gaps · → 25.43 Abandoned baby · → 11.6 Sessions & gaps in data · → 08 Microstructure

---

## 25.12 — Bump-and-run reversal

**Level:** 🟠 Advanced

**What it is:** A pattern introduced by Thomas Bulkowski (first published in *Technical Analysis of Stocks & Commodities*, 1997, then in his *Encyclopedia of Chart Patterns*). It describes a speculative blow-off: a steady trend (**lead-in**), then a much steeper surge (**bump**) as speculation takes over, then a collapse back through the lead-in trendline (**run**).

**Identification rule (as commonly paraphrased from Bulkowski, plus a codeable proxy):**
1. **Lead-in:** an orderly trend with a trendline touched ≥ 2–3 times. Bulkowski's guide is a slope of roughly 30–45° on a normally scaled chart. Code proxy: regression slope of closes s₁ over the lead-in window.
2. **Bump:** a steeper rise. Bulkowski's guideline is a bump height of at least about **twice** the lead-in height, both measured vertically from the trendline. Code proxy: slope over the bump window ≥ 1.5 × s₁ and maximum distance above the trendline ≥ 2 × the maximum distance during the lead-in.
3. **Trigger:** a close below the lead-in trendline (extended).
4. **Target:** commonly the price where the bump began ("bump start"), or a return to the lead-in base.

**What it's used for:** Exiting or shorting parabolic advances once they break.

**How to use it (illustrative XAU/USD daily):**
1. Lead-in trendline rising from $3,600 to $3,800 over 60 days; maximum distance above it $40.
2. Bump: price surges to $4,100 while the trendline is at $3,820 → $280 above it (≥ 2 × $40 ✓).
3. Price collapses and closes at $3,830 when the trendline is at $3,850 → trigger.
4. Short $3,830, stop $3,925 (back above the trendline plus 1 ATR) → risk $95. Target: bump start ≈ $3,780 (+$50, 0.5R) then the lead-in base $3,650 (+$180, **1.9R**).

**Failure signs:** price reclaims the trendline and makes a new bump high.

**Why it's good:** Addresses a real phenomenon: trend acceleration followed by reversal (blow-off tops). It forces you to wait for a break instead of shorting the parabola.

**Why it's bad / risks:** Angles depend on chart scaling (degrees mean nothing without fixed axes, which is why slopes in ATR per bar are better). By the time the trendline breaks, much of the drop has happened.

**Expert notes:** Evidence **(C)**. All performance data comes from Bulkowski's own stock samples. A cleaner way to study the same idea on gold is to measure the distance of price from a moving average in ATR units, or the slope of a regression channel, and test what happens after extremes (→ 26 indicators, → 25.58).

**Related:** → 25.10 V-reversals · → 25.26 Channels · → 7.23 Trendlines · → 15.23 2026 record & crash

---

## 25.13 — Horn & pipe tops and bottoms

**Level:** 🟠 Advanced

**What it is:** Two Bulkowski patterns, defined on **weekly** charts:
- **Pipe bottom:** two adjacent, unusually long downward spike bars with lows at about the same price. **Pipe top:** two adjacent tall bars with matching highs.
- **Horn bottom/top:** the same, but with **one shorter bar between** the two spikes.

**Identification rule (pipe bottom):** weekly bars w and w + 1 each have range ≥ 1.5 × the average range of the prior 26 weeks; |Low[w] − Low[w + 1]| ≤ 0.25 × that average range; both lows are the lowest of at least the prior ~13 weeks; prior decline into the pattern. Trigger: a weekly close above the highest high of the two bars. Horn: insert one bar of smaller range between w and w + 2 whose low is above both spike lows.

**What it's used for:** Spotting capitulation-style washouts that are rejected two weeks running.

**How to use it (illustrative XAU/USD weekly):**
1. Week 1: range $3,700–$3,480; week 2: range $3,690–$3,485. Lows match ($5 apart).
2. Trigger: weekly close above $3,700 (e.g. $3,715).
3. Stop: below the pipe lows ($3,470) → risk $245. That is large; scale down position size accordingly (→ 12).
4. Measured target: height $3,700 − $3,480 = $220 → $3,920 (+$205, 0.84R). The reward-to-risk is poor unless you trail the position for a bigger trend.

**Failure signs:** a weekly close below the pipe lows.

**Why it's good:** Rare, objective, and based on a real behaviour (two failed sell-offs at the same price).

**Why it's bad / risks:** Weekly stops are big; rare patterns give tiny samples on one market.

**Expert notes:** Evidence **(C)**. **Bulkowski's own data** for pipe bottoms (weekly US stocks, bull markets), as summarised from his website, shows a low break-even failure rate (about 8%) and about 77% meeting the price target. Those are one author's figures on stocks with the target measured his way. On gold you might find only a handful of weekly pipes per decade, so you cannot validate it yourself statistically; treat it as context, not a system.

**Related:** → 25.10 Spikes & reversal bars · → 25.41 Tweezers (the one-bar-apart candle cousin) · → 25.35 Pin bars

---

## 25.14 — Quasimodo (over-and-under)

**Level:** 🟡 Intermediate

**What it is:** A retail-forex reversal pattern (also called "over and under"; the entry level is the "QML", Quasimodo level). It is a head-and-shoulders where the right side breaks *structure* first. Bearish version: high (H1), low (L1), **higher high** (H2), then a **lower low** (L2 below L1), then price rallies back to the level of H1 and is sold.

**Identification rule (bearish):** swings H1, L1, H2, L2 with H2 > H1 + 0.5 × ATR (the "head") and L2 < L1 − filter (structure broken). Entry zone: a limit sell at H1 (the QML), valid while price has not closed above H2. Stop: above H2 (or above H1 + 1 ATR in tight variants). Target: L2, then beyond.

**What it's used for:** Entering a new downtrend on the first pullback after a break of structure, at a pre-defined level.

**How to use it (illustrative XAU/USD 1-hour, ATR(1H) $12):**
1. H1 $3,840, L1 $3,812, H2 $3,860, L2 $3,795 (breaks L1 ✓).
2. Sell limit at the QML $3,840. Stop above H2 + buffer: $3,866 → risk $26.
3. Target 1: L2 $3,795 (+$45, **1.7R**). Target 2: L2 minus (H2 − L2) = 3,795 − 65 = $3,730 (+$110, **4.2R**).

**Failure signs:** price closes above the QML on your trigger timeframe and holds; the pullback is slow and overlapping (absorption) rather than sharp.

**Why it's good:** Precise, limit-order entry with a structural stop; combines "sweep of highs" with "break of structure", the same ingredients as ICT's market structure shift (→ 23.10).

**Why it's bad / risks:** Limit orders at the QML get filled on the trades that keep going against you (adverse selection), and are missed on the best trades. Heavily promoted on social media with cherry-picked charts.

**Expert notes:** Evidence **(C/D)**. I know of no peer-reviewed test. It is mechanically almost identical to an H&S where the right shoulder is a retest of the left shoulder after a break, or to an SMC "order block" entry (→ 23). Test it on gold with a fixed definition and a random-entry benchmark (→ 25.58) before trusting it.

**Related:** → 25.3 H&S · → 23.10 Market structure shift · → 23.16 Liquidity sweeps · → 25.5 Busted patterns

---

## 25.15 — Three drives

**Level:** 🟠 Advanced

**What it is:** Three successive pushes in the same direction, each slightly further, with two corrections between. It is both a classic chart pattern (Larry Pesavento and others) and a harmonic pattern with Fibonacci rules. It is read as trend exhaustion: each push is weaker, often with momentum divergence (→ 7.26).

**Identification rule (bearish three drives at a top, common harmonic version):**
1. Drive 1: an up-leg.
2. Correction A: retraces 0.618–0.786 of drive 1.
3. Drive 2: ends at a 1.272–1.618 extension of correction A (i.e. beyond the drive-1 high).
4. Correction B: retraces 0.618–0.786 of drive 2's leg.
5. Drive 3: ends at a 1.272–1.618 extension of correction B.
6. Ideal: similar time per drive (time symmetry), with a ±5% tolerance on ratios. Bullish version is the mirror.

**What it's used for:** Fading the end of a trend leg at a pre-computed zone.

**How to use it (illustrative XAU/USD 4-hour):**
1. Drive 1: $3,700 → $3,900 (leg $200).
2. Correction A: 0.618 × 200 = 123.6 → low **$3,776.4**.
3. Drive 2: 1.272 × 123.6 = 157.2 above the A low → **$3,933.6**.
4. Correction B: 0.618 × 157.2 = 97.2 → **$3,836.4**.
5. Drive 3 zone: 1.272 × 97.2 = 123.6 → **$3,960.0**; 1.618 × 97.2 = 157.3 → **$3,993.7**.
6. Short $3,960, stop $3,995 (beyond the 1.618 level) → risk $35. Target 1: correction B low $3,836 (+$124, **3.5R**). Target 2: correction A low $3,776 (+$184, 5.2R).

**Failure signs:** drive 3 accelerates through the 1.618 level on expanding ranges; a close beyond the stop level.

**Why it's good:** Pre-defines a tight zone, so reward-to-risk can be high; it encodes the useful idea that extended trends lose momentum.

**Why it's bad / risks:** Counter-trend in what may be a strong trend (gold trends a lot). Ratio tolerances make it easy to "find" three drives after the fact.

**Expert notes:** Evidence **(C/D)**. No independent evidence that the Fibonacci ratios matter; the exhaustion idea is more defensible than the exact numbers. If you test it, also test the same rule with non-Fibonacci ratios (e.g. 1.2 and 1.5): if results are similar, the Fibonacci part adds nothing (→ 25.58). Related: Wolfe waves (→ 25.32) and Elliott wave fifth-wave ideas (→ 7.30).

**Related:** → 25.50 Harmonic basics · → 7.26 Divergences · → 7.21 Fibonacci · → 7.30 Elliott wave

---

## 25.16 — Diamond tops & bottoms

**Level:** 🟠 Advanced

**What it is:** A pattern that first **broadens** (higher highs and lower lows, a megaphone) and then **narrows** (lower highs and higher lows, a symmetrical triangle), so the outline looks like a diamond. Diamond tops form after uptrends, bottoms after downtrends.

**Identification rule:** a sequence of swings where, in the first half, highs rise and lows fall (at least 2 of each), and in the second half highs fall and lows rise (at least 2 of each); the widest point is near the middle. Draw four lines: two diverging, two converging. Trigger: a close outside one of the right-hand (converging) lines. Height = the widest vertical distance.

**What it's used for:** Identifying a volatile topping process that resolves into a trend change.

**How to use it (illustrative XAU/USD daily, top):**
1. Widest point: high $4,080, low $3,880 → height **$200**.
2. Converging lines meet price; close below the lower right line at $3,940.
3. Target = 3,940 − 200 = **$3,740**. Stop: above the last swing high inside the right side, $4,010 → risk $70, reward $200 → **2.9R**.

**Failure signs:** a breakout the other way (diamonds can break in either direction); a quick re-entry into the diamond.

**Why it's good:** Captures the "volatility expands, then contracts" sequence typical of contested tops; the contraction gives a tight stop.

**Why it's bad / risks:** Rare and very subjective: many diamonds are just a megaphone followed by a triangle that someone chose to join up.

**Expert notes:** Evidence **(C)**. Only practitioner data (Bulkowski catalogues diamond tops and bottoms). The breakout-from-contraction part is the testable bit: code it as "symmetrical triangle after a broadening phase" and compare it with ordinary triangles (→ 25.23).

**Related:** → 25.17 Broadening formations · → 25.23 Symmetrical triangle · → 25.28 VCP

---

## 25.17 — Broadening formations (megaphones, broadening wedges)

**Level:** 🟠 Advanced

**What it is:** Patterns where swings get **wider**: each high higher and each low lower, outlined by two **diverging** lines (a "megaphone" or **broadening top/bottom**). Variants:
- **Right-angled broadening (ascending):** flat bottom, rising tops. **Descending:** flat top, falling bottoms.
- **Broadening wedge (ascending/descending):** both lines slope the same way but diverge.

**Identification rule (symmetrical broadening):** at least 3 swing highs with each higher than the previous and 2 swing lows each lower (or vice versa), all touching two diverging lines within 0.5 × ATR. Trigger: a close beyond a line by the filter, or (more commonly traded) a reversal from a line back towards the other one.

**What it's used for:** Recognising unstable, emotional markets. Traders either **fade the edges** (sell the upper line, buy the lower line) or trade the eventual breakout.

**How to use it (illustrative XAU/USD 4-hour, fading):**
1. Upper line now at $3,980, lower line at $3,820 (and widening).
2. Price reaches $3,978 and prints a bearish engulfing candle (→ 25.38). Short $3,965, stop $3,995 → risk $30.
3. Target: the midline $3,900 (+$65, **2.2R**); stretch: lower line $3,820.

**Failure signs:** a close well beyond a line (the expansion turns into a trend); swings stop touching the lines.

**Why it's good:** Describes a real regime: rising volatility and two-way uncertainty, often around major macro turns.

**Why it's bad / risks:** Fading widening swings means your stop must widen too; breakouts are sudden. In practice, the lines are re-drawn after each new extreme, so the "pattern" stays valid by definition.

**Expert notes:** Evidence **(C/D)**. Volatility expansion itself is real and measurable (ATR rising, → 7.14); the geometric lines add little. Gold's early-2026 period around the record, with very wide daily ranges, is the kind of environment where megaphones appear (→ 15.23). Trade the regime with smaller size rather than trusting the lines.

**Related:** → 25.16 Diamonds · → 25.24 Rising wedge · → 7.14 ATR · → 12 Risk management

---

## 25.18 — Flags & the high-and-tight flag

**Level:** 🔵 Beginner

**What it is:** A short pause in a strong trend. A **flagpole** (a fast, near-vertical move) is followed by a small rectangle-like consolidation that slopes **against** the trend (a **bull flag** drifts down, a **bear flag** drifts up). A breakout in the trend direction continues the move.

**Identification rule (bull flag):**
1. Pole: a rise of ≥ 3 × ATR within ≤ 10 bars, ending at a swing high.
2. Flag: 5–20 bars; two roughly parallel lines (fitted to highs and lows) sloping flat-to-down; the flag retraces ≤ 50% of the pole (≤ 38% is "tighter").
3. Flag range smaller than the pole and contracting volatility (e.g. ATR(5) < ATR(20)).
4. Trigger: close above the upper flag line plus filter.

**High-and-tight flag** (Bulkowski): price rises roughly **90% or more in under two months**, then consolidates tightly. This applies to stocks; gold never moves 90% in two months, so on gold the "pole" has to be defined in ATR units instead.

**What it's used for:** Joining a trend after a pause, with a tight stop.

**How to use it (illustrative XAU/USD 1-hour, ATR(1H) $12):**
1. Pole: $3,800 → $3,860 in 6 bars ($60 = 5 × ATR ✓).
2. Flag: drifts down to $3,840 over 9 bars (retrace 20/60 = 33% ✓).
3. Trigger: 1H close $3,852 above the flag's upper line.
4. Stop: below the flag low, $3,837 → risk $15.
5. Target (pole method): flag breakout point + pole length = 3,850 + 60 = **$3,910** (+$58, **3.9R**). Conservative: the pole high $3,860 (+$8, 0.5R), then trail.

**Failure signs:** the flag retraces more than 50% of the pole; the breakout bar closes back inside; the pullback lasts longer than the pole took to form.

**Why it's good:** Trades **with** momentum, the family of ideas with the best evidence (→ 7.34). Tight stop, large target.

**Why it's bad / risks:** Most flags on short timeframes are noise; the measured "pole" target is generous and often missed. Late flags after an extended trend fail more often (by many practitioners' accounts).

**Expert notes:** Evidence **(B−/C)**. The continuation logic overlaps with time-series momentum, which is evidence-backed, but the shape itself has little independent support. Template-matching studies (e.g. Leigh et al. 2002 on the NYSE Composite) reported positive results for "bull flag" templates, but these are small and not widely replicated. On gold, flags after a London-open or US-data impulse are a common intraday set-up: test "pole within the first hour after 13:30 UK data, flag ≤ 12 bars" as a specific rule (→ 06).

**Related:** → 25.19 Pennants · → 25.29 Measured move · → 7.28 Trend-following · → 06 Event trading

---

## 25.19 — Pennants

**Level:** 🔵 Beginner

**What it is:** Like a flag, but the consolidation is a small **symmetrical triangle** (converging lines) instead of a parallel channel. It follows a flagpole and is read as a continuation.

**Identification rule (bull pennant):** pole as in 25.18; then 5–20 bars where swing highs are falling and swing lows are rising (at least 2 touches per line); the pennant's height at its start ≤ 50% of the pole; trigger = close above the upper line.

**What it's used for:** The same as flags: re-entering a strong trend after a brief pause.

**How to use it (illustrative XAU/USD 15-minute, after US data, ATR(15m) $5):**
1. Pole: $3,850 → $3,880 in 4 bars ($30 = 6 × ATR).
2. Pennant: highs $3,878, $3,874; lows $3,866, $3,869; lines converge around $3,872.
3. Trigger: close $3,876 above the upper line. Stop: below the last pennant low, $3,868 → risk $8.
4. Target = breakout + pole = 3,875 + 30 = **$3,905** (+$29, **3.6R**).

**Failure signs:** the pennant lasts longer than ~3 × the pole duration (it is becoming a triangle, not a pause); a break of the lower line.

**Why it's good:** Very tight risk, defined trigger, trend-aligned.

**Why it's bad / risks:** Post-news pennants in gold frequently fail because the second wave of the news reaction (e.g. bond-market repricing) reverses the first. Spreads widen after data, so an $8 stop can be half eaten by costs (→ 04, → 8.21).

**Expert notes:** Evidence **(C)**. Treat flags and pennants as the same idea with slightly different consolidation geometry; a test that merges them gives a bigger sample. Bulkowski (his own data) notes pennants are often shorter-lived than flags.

**Related:** → 25.18 Flags · → 25.23 Symmetrical triangle · → 8.21 Slippage · → 06 Event trading

---

## 25.20 — Rectangles

**Level:** 🔵 Beginner

**What it is:** A horizontal trading range: price bounces between a flat **resistance** (top) and a flat **support** (bottom) at least twice each. It can break either way. Also called a box, range or consolidation.

**Identification rule:** ≥ 2 swing highs within 0.5 × ATR of each other and ≥ 2 swing lows within 0.5 × ATR; height ≥ 2 × ATR; touches alternate; duration ≥ 10 bars. Trigger (breakout version): close beyond either boundary plus filter. Range version: fade touches of the boundaries.

**What it's used for:** Both **range trading** (buy support, sell resistance) and **breakout trading**; the rectangle is also the shape most chart patterns reduce to.

**How to use it (illustrative XAU/USD daily):**
1. Rectangle $3,700–$3,800 over 25 days; height **$100**.
2. Breakout: close $3,812; target $3,900; stop below the midpoint $3,748 → risk $64, reward $88 → **1.4R** (same as 25.1).
3. Range alternative: buy $3,710 with a stop at $3,680 (risk $30), target $3,790 (+$80, **2.7R**).

**Failure signs:** for breakouts, a re-entry close inside the box within 2–3 bars (→ 7.27); for range trades, increasing closes near a boundary (pressure building).

**Why it's good:** The most objective pattern; easy to code; has two ways to trade it.

**Why it's bad / risks:** Most box boundaries are poked several times before the real breakout; stop-hunts at the edges are routine (→ 23.16).

**Expert notes:** Evidence **(B−/C)** for the breakout version, because channel/range breakouts are the core of Donchian-style trend-following, which has long-run evidence in commodity futures (→ 7.28). The evidence is for *systematic* breakouts held for weeks, not for intraday box breakouts. Marshall, Cahan & Cahan (2008) found channel breakout rules on commodity futures did not survive data-snooping corrections on their own (→ 7.34), so treat any specific parameter set sceptically.

**Related:** → 7.27 Breakouts vs false breakouts · → 7.28 Donchian · → 25.8 Triple tops · → 28 Named strategies

---

## 25.21 — Ascending triangle

**Level:** 🔵 Beginner

**What it is:** A flat **resistance** line across at least two similar highs, with a rising **support** line through at least two higher lows. Buyers keep stepping in higher while sellers defend one price; the classic reading is a bullish breakout, though it can break down.

**Identification rule:** ≥ 2 swing highs within 0.5 × ATR (flat top); ≥ 2 swing lows each higher than the last (rising line, slope > 0); the lines converge; height at the widest point (first low to top) ≥ 2 × ATR. Trigger: close above the top plus filter (or below the rising line for a downside break). Many texts (Edwards & Magee) say breakouts are better when they occur before the last quarter of the triangle; treat that as folklore unless you test it.

**What it's used for:** Buying a breakout from a level that has been pressed repeatedly; the rising lows give a natural stop.

**How to use it (illustrative XAU/USD daily):**
1. Top $3,800 (touched 3 times); lows $3,680 → $3,730 → $3,765.
2. Height = 3,800 − 3,680 = **$120**. Target = 3,800 + 120 = **$3,920**.
3. Entry: close $3,815. Stop: below the last higher low, $3,765 → risk $50, reward $105 → **2.1R**.

**Failure signs:** a close back below $3,800 after the breakout; a close below the rising support line (then the downside version, target 3,765 − 120 ≈ $3,645, is in play).

**Why it's good:** Clear stop at the last higher low; trend structure (higher lows) supports the long.

**Why it's bad / risks:** Flat tops are obvious stop pools: a quick spike above $3,800 and reversal (a "sweep") is common. Late breakouts near the apex have small heights left and often fizzle.

**Expert notes:** Evidence **(C)**. Bulkowski's own stock data lists ascending triangles among the more reliable patterns, but there is no strong independent evidence. On gold, horizontal tops often line up with round numbers ($3,800) where option strikes and resting orders sit (→ 7.8). Test "close above a flat level with ≥ 3 touches and rising lows" vs "close above any 20-day high" to see whether the triangle shape adds anything over a plain breakout.

**Related:** → 25.22 Descending triangle · → 25.23 Symmetrical triangle · → 7.27 Breakouts vs false breakouts · → 7.8 Round numbers

---

## 25.22 — Descending triangle

**Level:** 🔵 Beginner

**What it is:** The mirror of 25.21: a flat **support** line across at least two similar lows, with a falling resistance line through lower highs. Classic reading: bearish breakdown.

**Identification rule:** ≥ 2 swing lows within 0.5 × ATR; ≥ 2 falling swing highs; converging lines; height ≥ 2 × ATR. Trigger: close below support minus filter.

**What it's used for:** Selling the failure of a support level that buyers defended with decreasing conviction (each bounce smaller).

**How to use it (illustrative XAU/USD daily):**
1. Support $3,600; highs $3,720 → $3,675 → $3,640.
2. Height = 3,720 − 3,600 = **$120**. Target = 3,600 − 120 = **$3,480**.
3. Entry: close $3,588. Stop: above the last lower high, $3,640 → risk $52, reward $108 → **2.1R**.

**Failure signs:** close back above $3,600; break of the falling resistance line (upside version).

**Why it's good:** Same strengths as ascending triangles; the falling highs give a tight, logical stop.

**Why it's bad / risks:** Round-number supports on gold ($3,600, $3,500) attract dip buyers and stop runs; many breakdowns snap back above the level within a session.

**Expert notes:** Evidence **(C)**. Some practitioners (including Bulkowski's own data) report that descending triangles break *upward* surprisingly often; whatever the true rate on gold, it argues for waiting for the actual close rather than anticipating. Remember the "bear market rally" problem on gold in 2026: supports in strong downtrends break, but in uptrends they mostly hold, so trend context matters more than the shape.

**Related:** → 25.21 Ascending triangle · → 25.20 Rectangles · → 23.16 Liquidity sweeps

---

## 25.23 — Symmetrical triangle

**Level:** 🔵 Beginner

**What it is:** Lower highs and higher lows along two converging lines of roughly equal slope. Volatility contracts towards an apex. It is **bilateral**: it can break either way, although textbooks call it a continuation pattern more often than not.

**Identification rule:** ≥ 2 falling swing highs and ≥ 2 rising swing lows (at least 4–5 alternating touches), lines converge with slopes of opposite sign; triangle length 10–60 bars; height at the start ≥ 2 × ATR. Trigger: close beyond either line plus filter. Optional rule: no trade if the breakout occurs in the last 10–20% of the distance to the apex.

**What it's used for:** Trading the volatility expansion that tends to follow contraction, in whichever direction it comes.

**How to use it (illustrative XAU/USD 4-hour):**
1. First high $3,900, first low $3,700 → height **$200**.
2. Upside break: close $3,815 through the falling line.
3. Target (classic): breakout + height = **$4,015**; conservative: half the height = **$3,915**.
4. Stop: below the last swing low inside the triangle, $3,780 → risk $35. Reward to the conservative target $100 → **2.9R**; to the classic target $200 → 5.7R.
5. Alternative target: draw a line parallel to the falling line from the first low and see where price meets it.

**Failure signs:** a re-entry into the triangle within 2 bars; a breakout on a news spike that is retraced.

**Why it's good:** Volatility contraction followed by expansion is a real statistical feature of markets (volatility clustering and mean reversion of volatility). The triangle gives a tight stop.

**Why it's bad / risks:** Direction is a coin toss without context; false breakouts are frequent; the classic target is often far too ambitious.

**Expert notes:** Evidence **(C)** for the shape, **(B)** for the underlying idea that low volatility is followed by higher volatility. The more objective version of the same idea is a volatility "squeeze" (Bollinger Bands inside Keltner Channels, → 7.16) or an NR7 bar (→ 25.32). On gold, triangles often form in the quiet days before FOMC or payrolls and break on the release, so the "breakout" is really the news (→ 06).

**Related:** → 25.19 Pennants · → 7.16 Squeeze · → 25.28 VCP · → 06 Event trading

---

## 25.24 — Rising wedge

**Level:** 🟡 Intermediate

**What it is:** Two **rising, converging** lines, with the lower line steeper than the upper: price keeps making higher highs and higher lows, but each push is smaller. Usually read as **bearish** (momentum fading), whether it appears after an uptrend (reversal) or as a bounce within a downtrend (continuation).

**Identification rule:** ≥ 3 swing highs and ≥ 3 swing lows, each higher than the last; slope(lower line) > slope(upper line) > 0; ≥ 15 bars; lines touch within 0.3 × ATR. Trigger: close below the lower line minus filter.

**What it's used for:** Shorting a tiring rally once support breaks.

**How to use it (illustrative XAU/USD daily):**
1. Wedge starts at $3,700 and grinds up to $3,900 over 30 days.
2. Close $3,860 below the lower line.
3. Stop: above the last high, $3,905 → risk $45.
4. Targets: last swing low inside the wedge, $3,810 (+$50, **1.1R**); the wedge start, $3,700 (+$160, **3.6R**). The common convention is "back to where the wedge began".

**Failure signs:** a close back above the lower line; a breakout above the upper line (a "throw-over", which can mark a blow-off, → 25.12).

**Why it's good:** Captures fading momentum with an objective trigger; often comes with divergence (→ 7.26).

**Why it's bad / risks:** Rising wedges can keep rising for a long time in a strong trend; many simply turn into channels. "Wedge" vs "channel" vs "pennant" is often decided after the fact.

**Expert notes:** Evidence **(C)**. The defensible component is the *break of rising support after decelerating momentum*. That can be coded without geometry (e.g. close below a rising 20-bar regression line when its slope has halved over 20 bars) and tested.

**Related:** → 25.25 Falling wedge · → 25.26 Channels · → 7.26 Divergences · → 25.12 Bump-and-run

---

## 25.25 — Falling wedge

**Level:** 🟡 Intermediate

**What it is:** The mirror of 25.24: two **falling, converging** lines, upper line steeper than the lower; each sell-off makes less progress. Usually read as **bullish**.

**Identification rule:** ≥ 3 falling swing highs and ≥ 3 falling swing lows; slope(upper) < slope(lower) < 0; converging; trigger = close above the upper line plus filter.

**What it's used for:** Buying the end of a correction in an uptrend, or the end of a decline.

**How to use it (illustrative XAU/USD daily):**
1. Wedge from $3,900 down to $3,650 over 25 days, narrowing.
2. Trigger: close $3,700 above the upper line.
3. Stop: below the last low inside the wedge, $3,640 → risk $60.
4. Target: the wedge start, $3,900 (+$200, **3.3R**); first target: last swing high inside the wedge, e.g. $3,760 (+$60, 1R).

**Failure signs:** close back inside the wedge; a new low beneath the lower line.

**Why it's good:** Aligns with "buy the pullback in an uptrend" logic when the higher-timeframe trend is up.

**Why it's bad / risks:** In a genuine bear market (gold in 2026 after the January peak, → 15.23), falling wedges break up, rally briefly and fail; context is everything.

**Expert notes:** Evidence **(C)**. Combine with higher-timeframe trend: test falling wedges only when the weekly trend is up versus all falling wedges; if the filtered version does no better, the wedge is adding nothing.

**Related:** → 25.24 Rising wedge · → 25.18 Flags · → 7.5 Multi-timeframe analysis

---

## 25.26 — Channels

**Level:** 🔵 Beginner

**What it is:** Price moving between two **parallel** lines: a rising channel (uptrend), falling channel (downtrend) or horizontal channel (= rectangle, 25.20). Variants:
- **Trendline channel:** a trendline through swing lows plus a parallel line through the swing high between them.
- **Linear regression channel:** a least-squares line through closes with bands ±2 standard deviations (objective, no hand-drawing).
- **Andrews' pitchfork:** a median line from a pivot through the midpoint of the next two pivots, with parallel lines through those pivots (Alan Andrews).

**Identification rule (regression version):** fit a regression line to the last N closes (e.g. N = 50); slope significantly different from zero (|t| > 2) for a trending channel; R² ≥ 0.6 shows price is respecting a line; bands = ±2 × standard deviation of residuals.

**What it's used for:** Buying near the lower line in an up-channel (selling near the upper line in a down-channel), taking profits at the opposite line, and spotting **channel breaks** as trend changes.

**How to use it (illustrative XAU/USD 4-hour, up-channel):**
1. Lower line now $3,760, upper line $3,860.
2. Buy $3,765 near the lower line after a bullish rejection candle. Stop $3,735 (below the line by ~1 4H ATR) → risk $30.
3. Target: the upper line, ~$3,850 (+$85, **2.8R**).
4. Exit and stop trading the channel after a 4H close below the lower line by the filter.

**Failure signs:** price stops reaching the upper line (momentum fading, often turning into a rising wedge); a close outside the channel.

**Why it's good:** Simple; gives both entries and targets; regression channels are fully objective.

**Why it's bad / risks:** Hand-drawn channels get redrawn to fit. Channels in gold break suddenly on data releases.

**Expert notes:** Evidence **(C)** for channel touches; trend-following (buying channel breakouts upward over long horizons) has stronger evidence (→ 7.28). Fixing N in advance and using regression bands avoids "I'll redraw it" bias. Andrews' pitchfork has a following but no independent evidence **(C/D)**.

**Related:** → 7.23 Trendlines & channels · → 25.20 Rectangles · → 25.24 Rising wedge · → 26 Indicators

---

## 25.27 — Cup & handle

**Level:** 🔵 Beginner

**What it is:** A rounded "U" shaped base (the **cup**) followed by a small pullback near the right rim (the **handle**), then a breakout above the rim. It was popularised by William O'Neil (founder of *Investor's Business Daily*, CAN SLIM method) for growth stocks. An **inverted cup & handle** is the bearish mirror.

**Identification rule:** O'Neil's guidelines are for stocks and roughly: a prior uptrend; a cup lasting from several weeks to over a year with a depth of very roughly 12–33%; a handle forming in the **upper half** of the cup and drifting down modestly on light volume. Codeable gold version (daily): left rim = swing high; cup low ≥ 3 × ATR below the rim and U-shaped (quadratic fit c > 0, R² ≥ 0.6, cup ≥ 20 bars); right rim within 1 × ATR of the left; handle 5–20 bars, retracing ≤ 1/3 of the cup depth; trigger = close above the handle high/rim plus filter.

**What it's used for:** Buying a breakout from a long base after shakeouts have cleared weak holders.

**How to use it (illustrative XAU/USD daily):**
1. Left rim $4,000; cup low $3,700 (depth **$300**); right rim $3,990; handle pulls back to $3,930.
2. Trigger: close $4,005 above the rim.
3. Stop: below the handle low, $3,925 → risk $80.
4. Measured target: rim + depth = 4,000 + 300 = **$4,300** (+$295, **3.7R**).

**Failure signs:** the handle drops into the lower half of the cup; the breakout fails back below the handle high.

**Why it's good:** Long bases often precede strong trends; the handle gives a tighter stop than the cup low.

**Why it's bad / risks:** Very popular, so the rim is an obvious level; the stock-market rules (percentage depths, earnings context) do not translate to gold.

**Expert notes:** Evidence **(C)**. Support comes from O'Neil's and Bulkowski's own studies of winning stocks, which suffer from selection bias (they studied big winners and looked at what they had in common). The underlying momentum and 52-week-high effects in stocks have academic support (e.g. George & Hwang 2004 on 52-week highs), but those are not cup-and-handle tests.

**Related:** → 25.9 Rounding bottoms · → 25.28 VCP · → 28 Named strategies (CAN SLIM)

---

## 25.28 — Volatility contraction pattern (VCP)

**Level:** 🟡 Intermediate

**What it is:** Mark Minervini's name (popularised in *Trade Like a Stock Market Wizard*, 2013) for a base in which each pullback is **smaller** than the last (for example a 20% dip, then 10%, then 5% in a stock), with volume drying up, before a breakout through the **pivot** (the high of the final, tightest contraction). His shorthand "3T" means three contractions. He requires the stock to be in an established uptrend ("stage 2") first.

**Identification rule (gold version, daily):**
1. Uptrend: close > rising 50-day SMA > rising 200-day SMA.
2. 2–5 contractions: successive swing high-to-low pullbacks P1 > P2 > P3…, each ≤ ~0.6 × the previous, all lows higher than or near the first.
3. Final contraction depth ≤ 1 × ATR(14); ATR(5) below ATR(50).
4. Pivot = high of the final contraction. Trigger: close above the pivot plus filter (volume rising on futures data if available).

**What it's used for:** Buying breakouts from tight, low-volatility bases inside uptrends, where the stop can be very small.

**How to use it (illustrative XAU/USD daily, ATR $70):**
1. Pullbacks: $240, then $120, then $55 (each about half the last ✓). Final contraction: $3,960 high, $3,905 low.
2. Entry: close $3,965 above the pivot. Stop: below the final contraction low, $3,900 → risk $65.
3. No measured move: take partial profit at 3R ($4,160) and trail the rest (e.g. under the 10-day low).

**Failure signs:** breakout closes back under the pivot within 1–2 days; contractions widen instead of narrowing.

**Why it's good:** Very tight risk relative to potential trend moves; combines trend filter + volatility contraction, two ideas with some evidence behind them.

**Why it's bad / risks:** Many tight breakouts fail; small stops get hit by gold's news spikes; the method is built for stocks with earnings catalysts.

**Expert notes:** Evidence **(C)**. Minervini's performance claims are his own; there is no independent test of the VCP. Its parts are testable separately: momentum (evidence-backed), volatility contraction before expansion (real), and the specific "halving" rule (untested).

**Related:** → 25.23 Symmetrical triangle · → 25.27 Cup & handle · → 7.16 Squeeze · → 28 Named strategies

---

## 25.29 — Measured move up/down

**Level:** 🔵 Beginner

**What it is:** A three-leg zig-zag: an impulse (leg AB), a correction (BC, typically retracing 30–60% of AB), then a second impulse (CD) assumed to be about **equal in length to AB**. It is the chart-pattern ancestor of the harmonic AB=CD (→ 25.50) and the reason flags use a "pole" target.

**Identification rule (measured move up):** swings A (low), B (high), C (low) with AB ≥ 3 × ATR and 0.3 ≤ (B − C)/(B − A) ≤ 0.6; trigger: price turns up from C (e.g. close above the last lower high inside the correction). Target D = C + (B − A).

**What it's used for:** Setting a target for trend continuations; managing exits on swing trades.

**How to use it (illustrative XAU/USD daily):**
1. A $3,600, B $3,800 (AB $200), C $3,700 (50% retrace ✓).
2. Target D = 3,700 + 200 = **$3,900**.
3. Entry: close $3,725 above the correction's last lower high; stop below C, $3,690 → risk $35, reward $175 → **5R** on paper.
4. Realistic management: take half at B ($3,800, +$75, 2.1R), let the rest run to D.

**Failure signs:** the correction exceeds 62–79% of AB (the trend may be over); C breaks.

**Why it's good:** Simple, symmetric target logic; trend-aligned.

**Why it's bad / risks:** The "equal legs" assumption is a rule of thumb; second legs are often shorter, so full targets are missed and winners turn into scratches if you refuse to scale out.

**Expert notes:** Evidence **(C)**. In Bulkowski's own stock data, measured moves frequently fall short of the full projection (I do not have his exact figure). Test the target as a variable: compare exits at 0.6, 0.8, 1.0 × AB and a trailing stop on the same entries.

**Related:** → 25.18 Flags · → 25.50 Harmonic AB=CD · → 7.21 Fibonacci · → 24 Price action & market structure

---

## 25.30 — Gaps: common, breakaway, runaway, exhaustion

**Level:** 🔵 Beginner

**What it is:** A **gap** is a price area where no trading happened between two bars. Two definitions, which you must not mix up:
- **Full (true) gap up:** Low[t] > High[t − 1]. **Gap down:** High[t] < Low[t − 1].
- **Opening gap:** Open[t] ≠ Close[t − 1] by more than a threshold (e.g. 0.3 × ATR), even if the bars later overlap.

The four classic types (Edwards & Magee):
1. **Common gap:** inside a range, small, usually filled soon. Rule: gap inside the last 20-bar range, size < 0.5 × ATR.
2. **Breakaway gap:** leaves a range or pattern, starting a new move. Rule: gap that also closes beyond a 20-bar high/low or pattern boundary.
3. **Runaway (measuring) gap:** in the middle of a strong trend; folklore says it often marks the halfway point (so the move after ≈ the move before).
4. **Exhaustion gap:** late in a long trend, followed by reversal and a fill within a few bars. Only fully identifiable after the fill.

**What it's used for:** Reading urgency (breakaway, runaway), or fading over-extension (exhaustion, common gaps). Gap fills are a popular intraday strategy in stocks and index futures.

**How to use it (illustrative XAU/USD weekend gap):**
1. Friday close $3,850; Sunday (23:00 UK) open $3,880 after weekend geopolitical news → opening gap $30 (0.43 × ATR).
2. Gap-fill fade: short $3,878 once spreads normalise, stop $3,900, target the Friday close $3,850 → risk $22, reward $28 → **1.3R**.
3. Breakaway alternative: if the gap also takes gold above a multi-week range high and holds through the London session, treat it as breakaway and do **not** fade it.

**Failure signs (gap fade):** price holds above the gap through the first liquid session; new highs beyond the opening.

**Why it's good:** Gaps show sudden imbalances; where they are real (futures sessions, stocks) they are objective, codeable events.

**Why it's bad / risks:** Spot gold trades about 23 hours a day, so intraday true gaps are rare; most come at the **Sunday open** or after the **daily one-hour break** (typically 22:00–23:00 UK, shifting with US daylight saving; check your broker). Spreads are widest exactly then (→ 8.14, → 04). "Gaps always fill" is a **myth (D)**: many fill eventually, but "eventually" may be months later and far beyond your stop.

**Expert notes:** Evidence **(C)**, with "all gaps fill" rated **(D)**. Classifying a gap as runaway vs exhaustion is mostly hindsight. On gold, compare COMEX GC futures charts (which show session gaps) with your CFD chart: the "gap" a book describes may not exist on your feed (→ 11.6). Weekend gap behaviour is testable precisely: log every Sunday open gap > 0.25 × ATR and measure the probability of a fill before Monday's London close.

**Related:** → 25.11 Island reversals · → 25.48 Gap candles · → 8.14 Holidays & thin hours · → 11.6 Sessions & gaps in data

---

## 25.31 — Dead-cat bounce

**Level:** 🔵 Beginner

**What it is:** A short-lived rebound after a sharp fall, which fails and is followed by new lows ("even a dead cat bounces if it falls far enough"). Bulkowski lists it as an "event pattern" for stocks after bad news.

**Identification rule (codeable):**
1. Crash leg: decline ≥ 5 × ATR(14) within ≤ 10 bars.
2. Bounce: retraces 23.6–50% of the crash leg, lasting ≤ the crash duration, with smaller ranges than the crash bars.
3. Trigger: close below the bounce's most recent swing low (a lower high is now in place).
4. It is only *confirmed* as a dead-cat bounce when the crash low breaks.

**What it's used for:** Not buying the first bounce after a crash, or shorting the failure of that bounce.

**How to use it (illustrative XAU/USD daily):**
1. Gold drops $4,000 → $3,600 ($400 ≈ 5.7 × ATR) in 5 days.
2. Bounce to $3,760 (40% retracement ✓), then rolls over.
3. Trigger: close $3,695 below the bounce's swing low of $3,700.
4. Short $3,695, stop above the bounce high + buffer, $3,770 → risk $75. Target: the crash low $3,600 (+$95, **1.3R**), then $3,600 − 0.5 × crash leg = $3,400 (2nd target, 3.9R).

**Failure signs:** the bounce exceeds 61.8% of the crash (it may be a V-reversal); the crash low holds as a double bottom (→ 25.7).

**Why it's good:** Protects you from the most common beginner error after crashes: buying the first green day.

**Why it's bad / risks:** The name is assigned after the fact; many sharp falls in gold have been followed by V-shaped recoveries, especially when the fall was a forced-liquidation event rather than a change in fundamentals (→ 08, → 05).

**Expert notes:** Evidence **(C)**. Volatility after crashes is high and returns are noisy; there is no reliable evidence that bounces systematically fail in gold. The 30 January 2026 crash after the record high (→ 15.23) is a good case to study both outcomes: map which bounces failed and which held, using strict rules, rather than relying on memory.

**Related:** → 25.10 V-reversals · → 15.23 2026 record & crash · → 13 Psychology · → 25.29 Measured move

---

## 25.32 — Other chart patterns: quick reference (Wolfe waves, scallops, 2B, springs & more)

**Level:** 🟡 Intermediate

**What it is:** Named patterns you will meet that don't need a full entry, with a mechanical rule and an evidence rating for each.

| Pattern | Rule (bullish version unless stated) | Trade convention | Evidence |
|---|---|---|---|
| **Wolfe waves** (Bill Wolfe) | Five swings; point 5 overshoots the line through points 1 and 3; 1–3 and 2–4 lines converge | Enter at 5; target the line through points 1 and 4 | (D) |
| **Ascending / descending scallop** (Bulkowski) | "J"-shaped rounded pullback then a rise to a new high | Buy the breakout above the scallop's right lip | (C) |
| **2B top/bottom** (Victor Sperandeo) | Price breaks a prior swing high, then within 1–3 bars closes back below it (top) | Short on the close back inside; stop above the new high | (C) |
| **1-2-3 reversal** (Sperandeo) | (1) trendline broken; (2) a retest fails to make a new extreme; (3) the intervening swing breaks | Enter on (3); stop beyond (2) | (C) |
| **Ross hook** (Joe Ross) | After a breakout from a 1-2-3, the first bar that fails to make a new high | Enter on a break of the hook high | (C) |
| **Spring / upthrust** (Wyckoff) | False break below range support (spring) or above resistance (upthrust) that closes back inside | Enter back into the range; stop beyond the false break (→ 7.31, 24) | (C) |
| **Turtle soup** (Connors & Raschke, *Street Smarts*, 1995) | Price makes a new 20-day low; the previous 20-day low was at least 4 sessions earlier; then trades back above that earlier low | Buy-stop at the earlier low; tight stop under the new low | (C) |
| **NR4 / NR7** (Toby Crabel) | Today's range is the narrowest of the last 4 (or 7) bars | Trade the breakout of that bar next session | (B−/C) volatility expansion is real; profitability mixed |
| **Inside-bar breakout** | Bar's high < prior high and low > prior low | Stop orders above/below the "mother bar" | (C) |
| **Flat base / base-on-base** (O'Neil) | Tight sideways base (≈ ≤ 15% deep in stocks) above a prior base | Buy the breakout | (C) |
| **Bull/bear trap** | Any breakout that reverses inside the pattern within 1–3 bars | Trade the reversal (→ 25.5) | (C) |
| **Staircase / stair-step** | Sequence of higher highs and higher lows with similar leg sizes | Buy pullbacks to the prior step | (C) |
| **Head & shoulders continuation** | H&S shape *within* a trend, pointing in the trend direction | Trade the neckline break with the trend | (C) |

**What it's used for:** Recognising names in books, forums and courses, and translating them into rules.

**How to use it:** Example 2B top on XAU/USD 1H: prior swing high $3,880; price spikes to $3,889, and two bars later a 1H candle closes at $3,874 → short $3,874, stop $3,892 (risk $18), target the last swing low $3,838 (+$36, **2R**).

**Why it's good:** Most of these encode one of three ideas: failed breakouts (2B, spring, turtle soup), volatility contraction (NR7, inside bars) and trend continuation (Ross hook, staircase). Knowing that collapses dozens of names into three testable hypotheses.

**Why it's bad / risks:** New names are invented constantly to sell courses; a new label rarely means a new edge.

**Expert notes:** Failed-breakout patterns map onto the stop-cluster mechanism described by Osler (2003): stop orders sit just beyond obvious levels, so a run through them can produce a brief overshoot and reversal. That gives them a better *rationale* than most shapes, but rationale is not proof. Test them (→ 25.58).

**Related:** → 25.5 Busted patterns · → 7.31 Wyckoff · → 23.16 Liquidity sweeps · → 25.39 Inside bar · → 28 Named strategies

---

## 25.33 — Candle anatomy & mechanical definitions

**Level:** 🟢 Zero

**What it is:** A **candlestick** shows four prices for a period: **open (O), high (H), low (L), close (C)**. The thick part between open and close is the **body** (filled/red/black if C < O, hollow/green/white if C > O). The thin lines are **shadows** (wicks): the **upper shadow** from the body to the high, the **lower shadow** from the body to the low. Every candlestick pattern in Part C is a rule about these four numbers, so they can all be coded:
- body = |C − O| · range = H − L · upper shadow = H − max(O, C) · lower shadow = min(O, C) − L
- **Long body:** body ≥ 0.6 × range and range ≥ 1 × ATR(14) (or body ≥ 1.3 × the average body of the last 10 bars, the style used by the open-source TA-Lib library).
- **Small body:** body ≤ 0.3 × range. **Doji:** body ≤ 0.1 × range.
- **Close location value (CLV):** (C − L) ÷ range: 1 = closed at the high, 0 = at the low.
- **Trend context:** e.g. "downtrend" = close < SMA(10) and SMA(10) lower than 5 bars ago. Most candle patterns are *defined* by the trend before them (a hammer and a hanging man are the same shape in different contexts).
- **Gap between candles:** a classic Japanese requirement for stars, abandoned babies, kickers and tasuki gaps. On a 24-hour market the next open usually equals the last close, so gap rules must be relaxed (see below).

**What it's used for:** Turning names into code, and spotting when a "pattern" on your chart only exists because of your broker's session times.

**How to use it (illustrative 4-hour XAU/USD candle):** O $3,712, H $3,722, L $3,680, C $3,718. Range = $42; body = $6 (14% of range, a small body, not a doji); upper shadow = 3,722 − 3,718 = $4; lower shadow = 3,712 − 3,680 = $32; CLV = (3,718 − 3,680) ÷ 42 = **0.90**. This is a hammer shape (→ 25.35).

**Why it's good:** Precise definitions end arguments ("is that a doji?") and make testing possible. Libraries exist: TA-Lib ships about 60 candlestick-pattern functions (CDLENGULFING, CDLHAMMER, CDLMORNINGSTAR…), usable from Python.

**Why it's bad / risks:** Different libraries and books use different thresholds, so "the hammer" in one backtest is not the same as in another. Always record the exact definition you used.

**Expert notes (gold-specific):**
1. **Daily candles depend on the broker's server clock.** Most CFD brokers close the day at 17:00 New York (22:00 UK in winter, 21:00 in summer), giving five daily candles a week. Brokers on a GMT clock produce a small **Sunday candle** that corrupts two-day patterns (engulfing, harami, inside bars) at the start of each week.
2. **Gaps are rare** on spot gold except at the Sunday open and after the daily break, so star, abandoned-baby, kicker and tasuki rules either almost never fire or must be rewritten as **body gaps** (the bodies don't overlap) rather than full gaps.
3. **COMEX futures** day-session charts show more gaps and real volume; patterns there can differ from your CFD chart (→ 7.2).
Evidence for candlesticks overall: **(C)**, with some patterns closer to **(D)**; see 25.59.

**Related:** → 7.4 Reading a candlestick · → 7.25 Candlestick overview · → 25.57 Algorithmic detection · → 25.60 Patterns on XAU/USD

---

## 25.34 — Doji family & spinning top

**Level:** 🔵 Beginner

**What it is:** A **doji** is a candle whose open and close are (almost) equal: buyers and sellers ended the period level. Types:
- **Standard doji:** body ≤ 0.1 × range, shadows on both sides.
- **Long-legged doji:** doji with long shadows both sides (each ≥ 0.3 × range, range ≥ 1 × ATR); a version with the body in the exact middle is a **rickshaw man**.
- **Dragonfly doji:** open ≈ close ≈ high (upper shadow ≤ 0.05 × range), long lower shadow. Bullish-leaning after a decline.
- **Gravestone doji:** open ≈ close ≈ low, long upper shadow. Bearish-leaning after a rally.
- **Four-price doji:** O = H = L = C (only in illiquid markets or data errors; on gold it usually means a missing-data bar).
- **Spinning top:** small body (≤ 0.3 × range) with upper and lower shadows each larger than the body. **High-wave candle:** a spinning top with very long shadows.

**What it's used for:** Flagging **indecision** after a trend move, which may precede a pause or reversal; as the middle candle of star patterns (→ 25.42).

**How to use it (illustrative XAU/USD daily):**
1. After a 6-day rally from $3,700 to $3,900, a gravestone doji prints: O $3,898, H $3,940, L $3,896, C $3,897.
2. Do not short on the doji alone. Wait for confirmation: the next day closes below the doji's low ($3,896), e.g. $3,880.
3. Short $3,880, stop above the doji high + buffer, $3,945 → risk $65. Target: 2R = $3,750.

**Failure signs:** next candle closes above the doji's high.

**Why it's good:** A cheap warning light: a long-legged doji after a big run shows that the easy one-way flow has stopped.

**Why it's bad / risks:** Dojis are extremely common in ranges and quiet sessions (Asian hours, holidays) and mean nothing there. Gravestones in strong uptrends often mark only a one-day pause.

**Expert notes:** Evidence **(C/D)** as a stand-alone signal. Nison himself stresses that a doji matters mainly after an extended move or at an important level. On gold, the US-data day often produces long-legged dojis (spike both ways, close unchanged): treat them as "the market absorbed the news", not as a reversal signal by themselves.

**Related:** → 25.42 Morning/evening star · → 25.35 Hammer · → 25.36 Shooting star · → 06 Event trading

---

## 25.35 — Hammer, hanging man & pin bar

**Level:** 🔵 Beginner

**What it is:** A small body near the **top** of the range with a long **lower** shadow.
- **Hammer:** this shape after a decline. Sellers pushed price down, buyers drove it back up: bullish.
- **Hanging man:** the identical shape after a rally: a warning that sellers appeared intrabar. Needs bearish confirmation (next close below the hanging man's body).
- **Pin bar** (Pinocchio bar, popularised by Martin Pring and price-action educators): a broader version: a long "tail" ≥ 2/3 of the range poking beyond the surrounding bars, with open and close in the opposite third.

**Identification rule (hammer):** lower shadow ≥ 2 × body; upper shadow ≤ 0.1 × range (or ≤ body); body > 0 and ≤ 0.3 × range; range ≥ 0.8 × ATR; prior downtrend (25.33); low is the lowest of the last 5 bars. Colour does not matter (a white body is often said to be slightly stronger).

**What it's used for:** Entries at support after a sell-off, with a stop just beyond the tail.

**How to use it (illustrative XAU/USD 4-hour, support at $3,700):**
1. Candle: O $3,712, H $3,722, L $3,680, C $3,718 (from 25.33). Lower shadow $32 ≥ 2 × $6 ✓; upper shadow $4 ≤ $4.20 ✓.
2. Entry: buy-stop above the high, $3,723. Stop: below the low, $3,678 → risk $45.
3. Target: 2R = $3,813, or the next resistance.

**Failure signs:** next candle closes below the hammer's low; for a hanging man, a strong close above its high.

**Why it's good:** Clear, tight-ish risk; a visible "rejection" of lower prices at a level you already marked.

**Why it's bad / risks:** Tails on gold often come from news spikes that later get revisited; a hammer in the middle of nowhere is noise.

**Expert notes:** Evidence **(C)**. Academic tests of single candles on stocks (Marshall, Young & Rose 2006 on Dow Jones stocks; Duvinage, Mazza & Petitjean 2013 on intraday Dow stocks) found no reliable value after costs. Bulkowski's own candlestick data (stocks) reports that many single-candle "reversal" patterns perform close to chance. The useful version is contextual: a pin bar that sweeps a prior low and closes back above it is a failed-breakout pattern (→ 25.32, → 23.16), which has a more plausible mechanism.

**Related:** → 25.36 Inverted hammer & shooting star · → 25.32 2B & springs · → 7.7 Support & resistance

---

## 25.36 — Inverted hammer & shooting star

**Level:** 🔵 Beginner

**What it is:** A small body near the **bottom** of the range with a long **upper** shadow.
- **Shooting star:** after a rally: buyers pushed up, sellers slammed it back. Bearish.
- **Inverted hammer:** the same shape after a decline: buyers tried; it needs bullish confirmation (next candle closes above the inverted hammer's body).

**Identification rule (shooting star):** upper shadow ≥ 2 × body; lower shadow ≤ 0.1 × range; body ≤ 0.3 × range; range ≥ 0.8 × ATR; prior uptrend; high is the highest of the last 5 bars. Classic Japanese texts also want a gap up from the prior body; ignore that on spot gold.

**What it's used for:** Short entries (or long exits) at resistance after a rally.

**How to use it (illustrative XAU/USD 4-hour):**
1. Candle: O $3,905, H $3,945, L $3,900, C $3,902. Upper shadow 3,945 − 3,905 = $40 ≥ 2 × $3 ✓; lower shadow $2 ≤ $4.50 ✓.
2. Short below the low, $3,899; stop above the high, $3,947 → risk $48.
3. Target: 2R = 3,899 − 96 = **$3,803**.

**Failure signs:** close above the shooting star's high (the rejection was rejected).

**Why it's good:** Tight definition; marks a failed push higher at a known level.

**Why it's bad / risks:** In strong uptrends shooting stars are bought; many appear around 13:30 UK news spikes and mean nothing beyond volatility.

**Expert notes:** Evidence **(C)**. As with hammers, the defensible version is "failed breakout above a known high, closing back below it", which is the 2B / upthrust idea (→ 25.32). Inverted hammers are among the patterns practitioners disagree on most; some treat them as weak or even continuation signals. Measure it on your own data before relying on it.

**Related:** → 25.35 Hammer · → 25.34 Gravestone doji · → 25.32 2B top

---

## 25.37 — Marubozu & belt hold

**Level:** 🔵 Beginner

**What it is:**
- **Marubozu** ("shaved head" in Japanese): a long body with no (or almost no) shadows: open at one extreme, close at the other. A white marubozu shows one-way buying all period; a black marubozu one-way selling. Variants: **opening marubozu** (no shadow at the open end) and **closing marubozu** (no shadow at the close end).
- **Belt hold:** a long candle that opens at its extreme against the trend: a **bullish belt hold** opens at its low (no lower shadow) after a decline and closes near its high; a **bearish belt hold** opens at its high after a rally and closes near its low.

**Identification rule:** marubozu: body ≥ 0.9 × range, each shadow ≤ 0.05 × range, range ≥ 1.2 × ATR. Bullish belt hold: prior downtrend; lower shadow ≤ 0.05 × range; body ≥ 0.6 × range; CLV ≥ 0.8.

**What it's used for:** Marubozus show momentum and are often used as continuation signals or as the "displacement" candle that confirms a break (→ 23.11). Belt holds are reversal warnings.

**How to use it (illustrative XAU/USD daily):**
1. After a pullback, a white marubozu: O $3,700, H $3,782, L $3,698, C $3,780 (body $80 = 95% of the $84 range; range 1.2 × ATR ✓).
2. Continuation entry: buy a dip to the candle's midpoint, $3,740, stop below its low $3,695 → risk $45. Target: 2R = $3,830.

**Failure signs:** the next candle closes below the marubozu's midpoint (momentum not followed through).

**Why it's good:** Objective, and consistent with momentum: big one-directional days carry information about order flow.

**Why it's bad / risks:** On gold, marubozus are frequently news candles; buying the close of one often means buying the high of the day.

**Expert notes:** Evidence **(C)**. Short-term reversal effects in many markets mean that the day after a very large move is not reliably in the same direction; trend continuation is stronger over weeks than days (→ 7.34). Belt holds have little independent testing.

**Related:** → 23.11 Displacement · → 25.44 Three white soldiers · → 25.46 Kicker

---

## 25.38 — Engulfing & outside bar

**Level:** 🔵 Beginner

**What it is:** A two-candle reversal: the second candle's **body** completely covers (engulfs) the first candle's body, in the opposite colour.
- **Bullish engulfing:** after a decline, a small black candle then a larger white candle whose body engulfs it.
- **Bearish engulfing:** after a rally, a small white candle then a larger black one.
- **Outside bar:** the second bar's whole **range** (high and low) engulfs the first bar's range; colour optional. It is the Western cousin and a stricter test.
- **Last engulfing top/bottom:** an engulfing pattern *against* the expected direction (e.g. bullish engulfing at the top of a rally), which some Japanese texts read as a reversal warning.

**Identification rule (bullish engulfing):** C₁ < O₁ (black); C₂ > O₂ (white); O₂ ≤ C₁ and C₂ ≥ O₁, with at least one inequality strict; body₂ ≥ 1.2 × body₁; prior downtrend. (On a 24-hour market O₂ usually equals C₁, so "≤" is essential.)

**What it's used for:** Reversal entries at levels; one of the most-used candle triggers.

**How to use it (illustrative XAU/USD daily at support $3,720):**
1. Day 1: O $3,760, C $3,722 (black). Day 2: O $3,721, C $3,775 (white). Day 2's body ($3,721–$3,775) engulfs day 1's ($3,722–$3,760) ✓.
2. Entry: buy above day 2's high ($3,780) or at the close ($3,775). Stop: below the two-day low, $3,705 → risk from $3,775 = $70.
3. Target: prior swing high, e.g. $3,880 (+$105, **1.5R**).

**Failure signs:** next day closes below the engulfing candle's midpoint ($3,748).

**Why it's good:** Clear and very common; shows a decisive shift within two periods.

**Why it's bad / risks:** Common means noisy. In ranges, engulfing candles alternate constantly. The stop (below both candles) is often wide.

**Expert notes:** Evidence **(C)**. Marshall, Young & Rose (2006) found no value in candlestick strategies including engulfing patterns on Dow Jones stocks (1992–2002); similar studies on Japanese stocks (Marshall, Young & Cahan 2008) agreed. Some studies on other markets report positive results for particular two-day patterns (e.g. Lu, Shiu & Liu 2012, Taiwan stocks), so evidence is mixed and market-specific. On gold, engulfing candles that coincide with a sweep of the prior day's low/high are the variant worth testing.

**Related:** → 25.45 Three outside up/down · → 25.10 Outside reversal bars · → 25.39 Harami

---

## 25.39 — Harami, harami cross & inside bar

**Level:** 🔵 Beginner

**What it is:** The opposite of engulfing: a large candle followed by a **small** candle whose body sits **inside** the first candle's body ("harami" = pregnant in Japanese).
- **Bullish harami:** after a decline, a long black candle then a small white (or any colour) body inside it.
- **Bearish harami:** after a rally, a long white candle then a small body inside it.
- **Harami cross:** the second candle is a doji (stronger warning, according to Nison).
- **Inside bar:** the second bar's whole **range** is inside the first bar's range (the first is the "mother bar"). It is a volatility-contraction pattern rather than a reversal pattern.

**Identification rule (bullish harami):** candle 1 long black (25.33); max(O₂, C₂) ≤ O₁ and min(O₂, C₂) ≥ C₁; body₂ ≤ 0.5 × body₁; prior downtrend. Inside bar: H₂ < H₁ and L₂ > L₁.

**What it's used for:** Signalling that momentum has stalled; inside bars are used for breakout entries with tight stops.

**How to use it (inside bar breakout, illustrative XAU/USD daily):**
1. Mother bar: H $3,860, L $3,790. Inside bar: H $3,845, L $3,805.
2. Place a buy-stop at $3,861 and a sell-stop at $3,789 (one-cancels-other). Stop for the long: below the inside bar's low, $3,804 → risk $57.
3. Target: 1.5R → $3,946.

**Failure signs:** the breakout reverses through the other side of the mother bar within 1–3 bars. That failure is itself a named pattern, the **hikkake** (→ 25.49).

**Why it's good:** Contraction often precedes expansion; inside bars give objective breakout levels.

**Why it's bad / risks:** Two-sided stop orders get whipsawed in chop; on Sunday-candle broker feeds, false inside bars appear weekly.

**Expert notes:** Evidence **(C)**. Haramis as reversal signals have weak support; the "three inside up/down" confirmation (→ 25.45) was among the patterns Caginalp & Laurent (1998) tested on S&P 500 stocks, with positive results that later replications on other markets did not consistently find.

**Related:** → 25.38 Engulfing · → 25.45 Three inside · → 25.32 NR7 · → 25.49 Hikkake

---

## 25.40 — Piercing line, dark cloud cover & the on-neck family

**Level:** 🔵 Beginner

**What it is:** Two-candle patterns where the second candle opens beyond the first and closes **back into** its body.
- **Piercing line (bullish):** after a decline, a long black candle; then a white candle that opens below the black candle's close (classically below its low) and closes **above the midpoint** of the black body but below its open.
- **Dark cloud cover (bearish):** after a rally, a long white candle; then a black candle that opens above the white close (classically above its high) and closes **below the midpoint** of the white body.
- Weaker relatives (bearish continuation in a downtrend, per Nison): **on-neck** (white candle closes at the black candle's low), **in-neck** (closes just inside the black body), **thrusting** (closes well into the body but below the midpoint).

**Identification rule (dark cloud, gold-adapted):** candle 1 long white; O₂ ≥ C₁ (a classic gap above H₁ is rarely possible on spot gold, so many coders accept O₂ ≥ C₁, a weaker pattern); C₂ < (O₁ + C₁)/2 and C₂ > O₁; prior uptrend.

**What it's used for:** Reversal warnings at resistance (dark cloud) or support (piercing).

**How to use it (illustrative XAU/USD daily, dark cloud at $3,900 resistance):**
1. Day 1: O $3,820, C $3,895 (midpoint $3,857.50). Day 2: O $3,898, H $3,912, C $3,850 (below the midpoint ✓, above $3,820 ✓).
2. Short at $3,850; stop above day 2's high + buffer, $3,915 → risk $65. Target: $3,720 (+$130, **2R**).

**Failure signs:** next day closes above day 2's open.

**Why it's good:** Shows a failed continuation inside a single session pair.

**Why it's bad / risks:** Without the classic gap, the pattern is much weaker and very common. The difference between piercing (reversal) and thrusting (continuation) is a few dollars around the midpoint, which is exactly the kind of fragile boundary that produces noise.

**Expert notes:** Evidence **(C/D)**. The on-neck/in-neck/thrusting distinctions are traditional and essentially untested on gold. If you test these, note how sensitive the results are to the midpoint rule: if moving the threshold from 50% to 40% or 60% changes results a lot, the pattern is noise.

**Related:** → 25.38 Engulfing · → 25.33 Gap adaptation · → 25.42 Morning/evening star

---

## 25.41 — Tweezer tops & bottoms

**Level:** 🔵 Beginner

**What it is:** Two (or more) consecutive or near-consecutive candles with **matching highs** (tweezer top) or **matching lows** (tweezer bottom) after a move: the market tested the same price twice and was rejected. **Matching low** (two black candles with equal closes after a decline) is a related Japanese pattern.

**Identification rule (tweezer bottom):** |L₁ − L₂| ≤ 0.1 × ATR; candles within 1–3 bars of each other; prior downtrend; ideally candle 1 black and candle 2 white (making it also a harami or engulfing).

**What it's used for:** Short-term support/resistance from a double test, often combined with other candle patterns. It is the candle version of a double top/bottom (→ 25.6, → 25.7).

**How to use it (illustrative XAU/USD 1-hour, ATR $12):**
1. Lows $3,780.20 and $3,780.90 two bars apart (difference $0.70 ≤ $1.20 ✓).
2. Buy above the second candle's high, $3,790; stop $3,776 → risk $14. Target: $3,818 (**2R**).

**Failure signs:** a third test that breaks the matched low (equal lows are a liquidity target, → 23.13).

**Why it's good:** Simple to see and to code; clear stop.

**Why it's bad / risks:** Equal lows invite stop runs; matching to the cent is luck of the feed (different brokers show different lows).

**Expert notes:** Evidence **(C/D)**. Because exact matches depend on the data feed, tweezers are fragile in backtests: results can change by broker. In ICT language, tweezer highs/lows are "equal highs/lows" that the market is expected to raid rather than respect (→ 23.13), which shows how the same shape is read in opposite ways by different schools.

**Related:** → 25.6 Double top · → 25.7 Double bottom · → 23.13 Equal highs & lows

---

## 25.42 — Morning star & evening star

**Level:** 🔵 Beginner

**What it is:** Three-candle reversal patterns.
- **Morning star (bullish):** (1) a long black candle in a decline; (2) a small-bodied candle (the "star") whose body gaps **below** candle 1's body; (3) a white candle that closes **above the midpoint** of candle 1's body.
- **Evening star (bearish):** the mirror at a top.
- **Morning/evening doji star:** the middle candle is a doji (considered stronger).

**Identification rule (evening star, gold-adapted):** candle 1 long white; candle 2 body ≤ 0.3 × its range and min(O₂, C₂) ≥ C₁ (body at or above candle 1's close; a strict gap is optional on spot gold); candle 3 black with C₃ < (O₁ + C₁)/2; prior uptrend.

**What it's used for:** Reversal entries after a pause at a key level.

**How to use it (illustrative XAU/USD daily, evening star):**
1. Day 1: O $3,840, C $3,910 (midpoint $3,875). Day 2: O $3,912, H $3,935, L $3,900, C $3,915 (small body above day 1 close ✓). Day 3: O $3,905, C $3,860 (below $3,875 ✓).
2. Short at $3,860, stop above the star's high + buffer, $3,940 → risk $80. Target: $3,700 (+$160, **2R**).

**Failure signs:** a close above the star's high.

**Why it's good:** The three-step story (strength, indecision, reversal) is intuitive and the pattern is rarer than two-bar patterns, so it is less noisy.

**Why it's bad / risks:** By the third candle much of the move has happened, so stops are wide. Without real gaps, the "star" is just a small candle.

**Expert notes:** Evidence **(C)**. Morning/evening stars were among the three-day patterns tested by Caginalp & Laurent (1998), who reported out-of-sample predictive power on S&P 500 stocks (1992–1996); later tests on other markets were mixed. On gold, a cleaner rule for testing is "day 3 closes below day 1's midpoint after a 5-day rally of ≥ 3 × ATR".

**Related:** → 25.43 Abandoned baby · → 25.34 Doji · → 25.59 Evidence

---

## 25.43 — Abandoned baby

**Level:** 🟡 Intermediate

**What it is:** The rarest, "purest" form of the star: the middle candle is a **doji whose whole range gaps away** from both neighbours (its shadows don't overlap candle 1 or candle 3). It is a one-bar island reversal (→ 25.11).

**Identification rule (bearish):** candle 1 long white in an uptrend; candle 2 doji with L₂ > H₁; candle 3 black with H₃ < L₂ and C₃ well into candle 1's body.

**What it's used for:** Rare, high-conviction reversal signal in markets with real gaps (stocks, futures day sessions).

**How to use it (illustrative COMEX gold futures daily):**
1. Day 1: white, H $3,905. Day 2: doji, range $3,915–$3,925 (gap above $3,905 ✓). Day 3: opens $3,898, H $3,902 (< $3,915 ✓), closes $3,860.
2. Short $3,860, stop above the doji high $3,930 → risk $70; target 2R = $3,720.

**Failure signs:** price trades back into the doji's range.

**Why it's good:** Very clear trapped-buyer logic.

**Why it's bad / risks:** On spot gold CFDs it **almost never occurs** (no gaps), so it is irrelevant to most UK retail gold traders unless they watch futures day-session charts. Tiny sample sizes make any statistics meaningless.

**Expert notes:** Evidence **(C/D)**: rarity makes it untestable on gold. Some software "finds" abandoned babies on CFD data by relaxing the gap rule, which turns it into an ordinary doji star. Know which definition your scanner uses.

**Related:** → 25.11 Island reversals · → 25.42 Morning/evening star · → 25.30 Gaps

---

## 25.44 — Three white soldiers & three black crows

**Level:** 🔵 Beginner

**What it is:**
- **Three white soldiers:** three consecutive long white candles, each opening within (or near) the previous body and closing near its high, with progressively higher closes. Reversal from a low or strong continuation.
- **Three black crows:** the bearish mirror. **Identical three crows:** each opens at the previous close.
- Warning variants of the soldiers: **advance block** (bodies shrink, upper shadows grow: the advance is tiring) and **deliberation / stalled pattern** (the third candle is small, often gapping up: the advance pauses).

**Identification rule (soldiers):** three white candles; each body ≥ 0.6 × range and ≥ 0.7 × ATR; each upper shadow ≤ 0.2 × range; O₂ within body₁, O₃ within body₂; C₁ < C₂ < C₃; prior decline or range.

**What it's used for:** Confirming that buying has taken control (or selling, for crows).

**How to use it (illustrative XAU/USD daily):**
1. Closes $3,640 → $3,700 → $3,760 from a low near $3,590, each closing near the high.
2. Don't chase the third close at $3,760: the stop below the pattern low ($3,585) would be $175 away. Instead buy a pullback to the third candle's midpoint, about $3,735, stop $3,690 (below candle 2's midpoint) → risk $45. Target $3,850 (+$115, **2.6R**).

**Failure signs:** the fourth candle engulfs the third (a **three-line strike** shape, → 25.49) or the advance-block signs appear.

**Why it's good:** Shows sustained one-way pressure over three periods, a momentum signal.

**Why it's bad / risks:** It completes after a big move, so entries are late and stops wide; short-term overbought conditions often follow.

**Expert notes:** Evidence **(C)**. Three-day patterns including these were in the Caginalp & Laurent (1998) S&P 500 study; independent support is limited. The momentum interpretation (strength begets strength over weeks) has better backing than the reversal interpretation.

**Related:** → 25.37 Marubozu · → 25.45 Three inside/outside · → 25.49 Three-line strike

---

## 25.45 — Three inside & three outside up/down

**Level:** 🔵 Beginner

**What it is:** Confirmed versions of the harami and engulfing patterns.
- **Three inside up:** a bullish harami (→ 25.39) followed by a third candle that closes **above candle 1's open**. **Three inside down:** the bearish mirror.
- **Three outside up:** a bullish engulfing (→ 25.38) followed by a third candle that closes **higher than candle 2**. **Three outside down:** mirror.

**Identification rule (three outside up):** bullish engulfing on candles 1–2 (25.38 rule); C₃ > C₂; prior downtrend.

**What it's used for:** Waiting one more bar for confirmation instead of acting on the two-bar pattern.

**How to use it (illustrative XAU/USD daily, three outside up):**
1. Day 1 black O $3,760 C $3,722; day 2 white O $3,721 C $3,775 (engulfing); day 3 closes $3,790 ✓.
2. Buy $3,790, stop below the pattern low $3,705 → risk $85. Target: $3,960 (+$170, **2R**).

**Failure signs:** day 4 closes back below day 2's midpoint.

**Why it's good:** The confirmation filter removes some failures of the base pattern.

**Why it's bad / risks:** The confirmation costs you price; on gold the third day often gives back the move.

**Expert notes:** Evidence **(C)**, and this pair is one of the better-studied: Caginalp & Laurent (1998) tested three-day reversal patterns of this kind on S&P 500 stocks and reported significant predictive power out of sample; a later study on South African stocks using their method found predictive ability only for three outside down; a study on small-cap US stocks found no significant evidence for three outside up/down. Mixed and market-specific; nothing gold-specific.

**Related:** → 25.38 Engulfing · → 25.39 Harami · → 25.59 Evidence

---

## 25.46 — Kicker, separating lines & counterattack lines

**Level:** 🟡 Intermediate

**What it is:** Patterns built on the **open** of the second candle relative to the first.
- **Kicker (bullish):** a black candle, then a white candle that opens **at or above candle 1's open** (a gap in the opposite direction) and runs higher. **Bearish kicker:** mirror. Often triggered by news. Many practitioners rate kickers as the strongest candle signal.
- **Separating lines (continuation):** in an uptrend, a black candle, then a white candle that opens at the **same open** as the black candle and closes higher (the trend resumes as if the black candle never happened).
- **Counterattack lines (meeting lines, reversal):** in a decline, a long black candle; then a candle that gaps down but rallies to close at **the same close** as candle 1.

**Identification rule (bullish kicker):** C₁ < O₁ (body ≥ 0.6 × range); O₂ ≥ O₁; C₂ > O₂ with body₂ ≥ 0.6 × range; L₂ ≥ O₁ for a strict "no overlap" version.

**What it's used for:** Spotting violent sentiment shifts, usually news-driven.

**How to use it (illustrative XAU/USD, Sunday open after weekend news):**
1. Friday: O $3,760, C $3,700 (black). Sunday/Monday: opens $3,765 (above Friday's open ✓) and closes $3,830.
2. Buy a pullback to $3,800, stop $3,755 (below the kicker's open) → risk $45. Target: $3,890 (**2R**).

**Failure signs:** price trades back into candle 1's body.

**Why it's good:** Represents a genuine information shock, not just noise.

**Why it's bad / risks:** On spot gold these mostly occur at the weekly open; the spread at the Sunday open can be several dollars wider than normal (→ 04, → 8.14). Separating and counterattack lines are rare and fragile (exact-price matches depend on the feed).

**Expert notes:** Evidence **(C)**. The kicker's strength is plausible because it reflects news, but on gold the cleaner approach is to trade the news reaction directly (→ 06).

**Related:** → 25.30 Gaps · → 06 Event trading · → 25.37 Marubozu

---

## 25.47 — Rising & falling three methods, mat hold

**Level:** 🟡 Intermediate

**What it is:** Five-candle continuation patterns: a pause inside a trend that stays within the first candle's range.
- **Rising three methods:** (1) long white candle; (2–4) two to four small candles, usually black, drifting down but staying **within candle 1's range**; (5) long white candle closing **above candle 1's close**.
- **Falling three methods:** the bearish mirror.
- **Mat hold:** a stronger bullish version where the second candle gaps above candle 1 and the small pullback candles stay in candle 1's upper part before a final white candle makes a new high.

**Identification rule (rising three):** candle 1 long white; candles 2–4 each with body ≤ 0.5 × body₁, all highs ≤ H₁ and lows ≥ L₁; candle 5 white with C₅ > C₁; prior uptrend.

**What it's used for:** Adding to or entering a trend after a brief, shallow pause. It is the candle version of a bull flag (→ 25.18).

**How to use it (illustrative XAU/USD 4-hour):**
1. Candle 1: O $3,800, H $3,842, L $3,798, C $3,840. Candles 2–4 drift to $3,815, staying inside $3,798–$3,842. Candle 5 closes $3,850.
2. Buy $3,850, stop below the pause low $3,812 → risk $38. Target: candle-1 length added to the breakout: 3,850 + 40 = $3,890 (+$40, ~**1R**), then trail.

**Failure signs:** a pause candle closes below candle 1's low.

**Why it's good:** Trend-aligned, with a well-defined pause range.

**Why it's bad / risks:** Rare in its strict form; a looser "flag" definition captures the same idea with more samples.

**Expert notes:** Evidence **(C)**. Test it as part of the flag family rather than separately.

**Related:** → 25.18 Flags · → 25.19 Pennants · → 25.48 Tasuki gaps

---

## 25.48 — Tasuki gaps & other gap candles

**Level:** 🟠 Advanced

**What it is:** Japanese gap-based continuation and reversal patterns. They require real gaps, so they apply mainly to futures day-session or stock charts.
- **Upside tasuki gap (continuation):** in an uptrend, a white candle gaps up over the previous white candle; then a black candle opens inside the second white body and closes **inside the gap without closing it**. **Downside tasuki gap:** mirror.
- **Side-by-side white lines:** after a gap in the trend direction, two white candles with similar opens and sizes sit side by side (continuation).
- **Upside gap two crows (bearish):** long white candle; a small black candle gaps up; a larger black candle engulfs the first black but still closes above the white candle's close.
- **Two crows:** long white; a black candle gaps up; a second black opens inside the first black body and closes inside the white body.
- **Upside/downside gap three methods:** two candles in the trend direction with a gap between them; the third, opposite-coloured candle closes the gap (TA-Lib's CDLXSIDEGAP3METHODS).

**Identification rule (upside tasuki):** C₁ > O₁; L₂ > H₁ (gap) and C₂ > O₂; O₃ within body₂; C₃ < O₂ and C₃ > H₁ (gap partly filled, not closed).

**What it's used for:** Judging whether a gap is being defended (continuation) or rejected (reversal).

**How to use it (illustrative COMEX gold day-session):** gap between $3,905 (H₁) and $3,915 (L₂); third candle closes $3,910, inside the gap ✓. Buy $3,910, stop below $3,900 (gap fully closed and more) → risk $10; target the second candle's high, e.g. $3,945 (**3.5R**).

**Failure signs:** the gap closes fully (close below H₁).

**Why it's good:** Specific, codeable, and the "gap defended" logic is plausible.

**Why it's bad / risks:** Almost never appears on spot gold; very small samples; tiny stops get hit by the bid-ask spread.

**Expert notes:** Evidence **(D/C)** for gold traders: effectively untestable on CFD data. Included so you recognise the names; spend your testing time elsewhere.

**Related:** → 25.30 Gaps · → 25.33 Gap adaptation · → 25.47 Three methods

---

## 25.49 — Other candlestick patterns: quick reference

**Level:** 🟡 Intermediate

**What it is:** The remaining named patterns (most appear in Nison's and Morris's books and in TA-Lib), with a one-line rule and evidence rating. Bullish versions unless stated.

| Pattern | Rule | Read | Evidence |
|---|---|---|---|
| **Hikkake** (Dan Chesler) | Inside bar; next bar breaks one side; within 3 bars price reverses through the other side | Trade the reversal (a failed inside-bar breakout; Nial Fuller's "fakey" is similar) | (C) |
| **Three-line strike** | Three soldiers then a long black candle opening above and closing below all three | Traditionally bullish continuation; some practitioners read it the other way, so test both | (C/D) |
| **Stick sandwich** | Black, white, black, where the two black closes match | Bullish reversal (support at the matched close) | (D) |
| **Homing pigeon** | Two black candles, the second's body inside the first, in a decline | Bullish reversal (a black-black harami) | (D) |
| **Ladder bottom** | Four lower black candles (the fourth with an upper shadow) then a white candle opening above the fourth's body | Bullish reversal | (D) |
| **Concealing baby swallow** | Two black marubozus, a black candle gapping down with a long upper shadow into the prior body, then a black candle engulfing it | Bullish reversal (rare) | (D) |
| **Unique three river bottom** | Long black; black harami-like candle with a new low; small white below the second's close | Bullish reversal (rare) | (D) |
| **Three stars in the south** | Three black candles with shrinking bodies and shrinking lower shadows, the last a small marubozu inside the prior range | Bullish reversal (rare) | (D) |
| **Tri-star** | Three dojis, the middle one gapping beyond the other two | Reversal (rare) | (D) |
| **Breakaway** | Five candles: long candle, gap, three small candles continuing, then a long opposite candle closing inside the gap | Reversal | (D) |
| **Doji star** | Doji gapping beyond a long candle | Reversal warning (first two candles of a star) | (C/D) |
| **Meeting lines** | Opposite colours closing at the same price | Reversal (see 25.46) | (D) |
| **Matching low / high** | Two same-colour candles with equal closes | Support/resistance | (D) |
| **High-wave** | Very small body with very long shadows both sides | Indecision | (C/D) |
| **Takuri line** | A hammer whose lower shadow is ≥ 3 × the body | Bullish (strong hammer) | (C) |
| **Heikin-Ashi** | Not a pattern: a smoothed candle *chart type* that hides true open/close prices; never backtest fills on Heikin-Ashi prices | Trend display | n/a |

**What it's used for:** Reference. If a course or scanner quotes a name, look it up here and convert it to a rule.

**How to use it:** Example hikkake on XAU/USD 1H: mother bar $3,820–$3,850; inside bar $3,828–$3,842; next bar breaks to $3,825 (below the inside bar) then, two bars later, a close at $3,845 above the inside bar's high → buy $3,845, stop $3,823 (risk $22), first target entry + 1 × risk = $3,867 (**1R**, beyond the mother-bar high of $3,850), then trail.

**Why it's good:** Completeness: you will recognise every name you meet.

**Why it's bad / risks:** Most of these are rare, so you will never have enough samples on one market to know if they work. Rare + memorable = dangerous: you remember the one time it worked.

**Expert notes:** Evidence mostly **(D)** for the rare patterns, simply because they are untestable on a single market's history. Bulkowski's *Encyclopedia of Candlestick Charts* (2008) is the largest practitioner study of these (stocks, his own data); it is worth reading for its method (count every occurrence, measure what follows) more than for its numbers.

**Related:** → 25.39 Inside bar · → 25.44 Three soldiers · → 25.59 Evidence

---

## 25.50 — Harmonic basics & the AB=CD

**Level:** 🟡 Intermediate

**What it is:** **Harmonic patterns** are zig-zag price structures whose legs must match specific **Fibonacci ratios** (0.382, 0.5, 0.618, 0.786, 0.886, 1.13, 1.272, 1.414, 1.618, 2.0, 2.24, 2.618, 3.14, 3.618). The family traces back to H. M. Gartley's 1935 book *Profits in the Stock Market* (the "222" pattern, after its page number); Larry Pesavento added Fibonacci ratios in the 1990s; Scott Carney coined "harmonic trading" and defined most named patterns (Bat, Crab, Shark, 5-0) and their exact ratios; the Butterfly is usually credited to Bryce Gilmore and the Cypher to Darren Oglesbee.

Vocabulary:
- Points **X, A, B, C, D** (five-point patterns) or **A, B, C, D** (four-point AB=CD). Legs are XA, AB, BC, CD.
- **Retracement:** how far a leg pulls back the previous leg (e.g. B at 0.618 of XA).
- **Extension / projection:** how far a leg goes beyond its start, as a multiple of another leg (e.g. CD = 1.618 × BC).
- **PRZ (potential reversal zone):** the price area where several ratio projections for D cluster. You trade at the PRZ, not at one exact number.
- **Tolerance:** practitioners allow roughly ±3–5% on each ratio (IG and others cite about 3 percentage points); state yours in advance.
- **Standard targets (Carney's convention):** 0.382 and 0.618 retracements of the AD leg.

**The AB=CD (bullish), mechanical rules:**
1. A (high) → B (low) → C (high, below A) → D (low, below B).
2. BC retraces 0.382–0.886 of AB.
3. CD = 1.13–2.618 × BC, with the **reciprocal** pairing: BC 0.382 ↔ CD 2.24–2.618; 0.5 ↔ 2.0; 0.618 ↔ 1.618; 0.707 ↔ 1.414; 0.786 ↔ 1.272; 0.886 ↔ 1.13.
4. CD ≈ AB in price (±5%); ideally in time as well. Variants: CD = 1.272 × AB or 1.618 × AB ("AB=CD extensions").

**How to use it (illustrative XAU/USD 4-hour, bullish AB=CD):**
1. A $3,800, B $3,700 (AB $100), C $3,761.80 (0.618 × 100 = 61.8 ✓).
2. D = C − AB = 3,761.8 − 100 = **$3,661.80**; check CD/BC = 100 ÷ 61.8 = 1.618 ✓ (matches the 0.618 reciprocal).
3. Buy $3,662, stop $3,630 (beyond the 1.272 × AB extension at 3,761.8 − 127.2 = $3,634.60) → risk $32.
4. Targets: AD = 3,800 − 3,662 = $138. T1 = 0.382 × 138 = $52.7 → **$3,714.70** (1.6R); T2 = 0.618 × 138 = $85.3 → **$3,747.30** (2.7R).

**Why it's good:** Pre-defined entries, stops and targets; forces patience and a written plan; the AB=CD is just a "measured move" (→ 25.29) with tolerance bands.

**Why it's bad / risks:** With 14 ratios and ±5% tolerance, almost any zig-zag fits *some* pattern after the fact. Entering at D is counter-trend: you buy into falling prices without confirmation.

**Expert notes:** Evidence **(C/D)**. I am not aware of rigorous, independent, peer-reviewed evidence that prices reverse at Fibonacci ratios more often than at nearby non-Fibonacci ratios, and the precision claims are close to unfalsifiable when tolerances are loose. The test that matters: run the same pattern rules with "fake" ratios (e.g. 0.6 instead of 0.618, 0.75 instead of 0.786) and compare (→ 25.58). Professional use, where it exists, is as an entry *location* combined with confirmation (e.g. a reversal candle or a lower-timeframe break of structure at the PRZ).

**Related:** → 25.29 Measured move · → 7.21 Fibonacci · → 25.15 Three drives · → 25.51 Gartley

---

## 25.51 — Gartley

**Level:** 🟠 Advanced

**What it is:** The original harmonic pattern (Gartley 1935; ratios formalised by Pesavento and Carney). A retracement pattern: D completes **inside** the XA leg, at the 0.786 retracement.

**Ratio rules (bullish; "M" shape):**
- B = **0.618** retracement of XA.
- C = 0.382–0.886 retracement of AB.
- D = **0.786** retracement of XA (the defining ratio); CD = 1.13–1.618 × BC (sources quote 1.272–1.618); AB=CD often present.
- B must not exceed 0.618 by much (a deeper B suggests a Bat or Butterfly); D must not go beyond X.
Bearish ("W" shape) is the mirror.

**How to use it (illustrative XAU/USD 4-hour, bullish):**
1. X $3,500, A $3,800 (XA $300).
2. B = 3,800 − 0.618 × 300 = **$3,614.60**.
3. C = 0.618 × AB (185.4) = 114.6 above B → **$3,729.20** ✓ (inside 0.382–0.886).
4. D = 3,800 − 0.786 × 300 = **$3,564.20**. Check CD/BC = (3,729.2 − 3,564.2) ÷ 114.6 = 165 ÷ 114.6 = **1.44** ✓.
5. Buy $3,565; stop below X, $3,490 → risk $75.
6. Targets: AD = 235.8. T1 (0.382) = $3,654.30 (+$89, **1.2R**); T2 (0.618) = $3,709.90 (+$145, **1.9R**).

**Failure signs:** a close below the 0.886 retracement ($3,534) on your trigger timeframe; no reaction within a few bars of reaching the PRZ.

**Why it's good:** The best-known, most standardised harmonic; D inside XA keeps it a "buy the pullback" in a larger up-move.

**Why it's bad / risks:** Stops beyond X are wide relative to T1, so the pattern needs a high hit rate to pay; when tightened, stops get swept.

**Expert notes:** Evidence **(C/D)**: practitioner claims only. Gartley's original description did not specify all of today's Fibonacci ratios; the modern pattern is largely Carney's and Pesavento's construction.

**Related:** → 25.50 Harmonic basics · → 25.52 Bat · → 7.21 Fibonacci

---

## 25.52 — Bat & alternate bat

**Level:** 🟠 Advanced

**What it is:** Scott Carney's pattern (named 2001). A retracement pattern with a shallower B and a deeper D than the Gartley: D at the **0.886** retracement of XA.

**Ratio rules (Bat, as commonly given by Carney's followers):**
- B = **0.382–0.50** of XA.
- C = 0.382–0.886 of AB.
- D = **0.886** of XA (must not exceed X); CD = **1.618–2.618** × BC; AB=CD often 1.272 extended.

**Alternate Bat:** B ≤ 0.382 of XA; D = **1.13** of XA (just beyond X); CD = 2.0–3.618 × BC.

**How to use it (illustrative XAU/USD 4-hour, bearish Bat):**
1. X $4,100, A $3,800 (XA $300).
2. B = 3,800 + 0.45 × 300 = **$3,935** (AB $135).
3. C = 3,935 − 0.618 × 135 = **$3,851.60** (BC $83.4).
4. D = 3,800 + 0.886 × 300 = **$4,065.80**. Check CD/BC = (4,065.8 − 3,851.6) ÷ 83.4 = 214.2 ÷ 83.4 = **2.57** ✓.
5. Short $4,065, stop above X, $4,110 → risk $45.
6. Targets: AD = 265.8. T1 (0.382) = $3,964.30 (+$101, **2.2R**); T2 (0.618) = $3,901.50 (+$164, **3.6R**).

**Failure signs:** a sustained close above X (then the alternate bat or a crab may be "in play", which shows how flexible the framework is).

**Why it's good:** Tight stop just beyond X relative to targets; Carney regards it as one of the most accurate patterns (his own claim).

**Why it's bad / risks:** Selling into strength just under a prior high (X) puts you exactly where breakout buyers and stop runs act.

**Expert notes:** Evidence **(C/D)**. "If it breaks X, it becomes a different pattern" is a warning sign of an unfalsifiable system: write down in advance which pattern you are trading and accept the loss when it fails.

**Related:** → 25.51 Gartley · → 25.54 Crab · → 25.50 Harmonic basics

---

## 25.53 — Butterfly

**Level:** 🟠 Advanced

**What it is:** An **extension** pattern (usually credited to Bryce Gilmore, ratios per Carney): D completes **beyond X**, at the 1.27 extension of XA. B is deep (0.786).

**Ratio rules (bullish):**
- B = **0.786** of XA.
- C = 0.382–0.886 of AB.
- D = **1.27** of XA (some allow up to 1.618); CD = **1.618–2.24** × BC (some sources extend to 2.618); AB=CD often 1.27 extended.

**How to use it (illustrative XAU/USD 4-hour, bullish):**
1. X $3,700, A $3,900 (XA $200).
2. B = 3,900 − 0.786 × 200 = **$3,742.80** (AB $157.2).
3. C = 3,742.8 + 0.618 × 157.2 = **$3,839.90** (BC $97.1).
4. D = 3,900 − 1.27 × 200 = **$3,646**. Check CD/BC = (3,839.9 − 3,646) ÷ 97.1 = 193.9 ÷ 97.1 = **2.0** ✓.
5. Buy $3,646, stop below the 1.414 extension (3,900 − 282.8 = $3,617.20), at $3,615 → risk $31.
6. Targets: AD = 254. T1 (0.382) = $3,743 (+$97, **3.1R**); T2 (0.618) = $3,803 (+$157, **5.1R**).

**Failure signs:** acceleration through the 1.414–1.618 extensions with large-range candles.

**Why it's good:** Buys a stop-run below X (the low everyone watched), which matches real liquidity behaviour (→ 23.16).

**Why it's bad / risks:** Buying new lows in a downtrend; the "next" extension is always available as an excuse not to stop out.

**Expert notes:** Evidence **(C/D)**. The structure "deep retracement, then a new extreme that fails" is a failed-breakout idea (→ 25.32) wrapped in Fibonacci numbers. Test whether the generic "new low below X then reclaim" rule does as well without the ratios.

**Related:** → 25.54 Crab · → 25.32 Springs & 2B · → 23.16 Liquidity sweeps

---

## 25.54 — Crab & deep crab

**Level:** 🔴 Expert

**What it is:** Carney's most extreme extension patterns (Crab named 2000): D at the **1.618** extension of XA, far beyond X.

**Ratio rules:**
- **Crab:** B = 0.382–0.618 of XA; C = 0.382–0.886 of AB; D = **1.618** of XA; CD = **2.24–3.618** × BC (some sources 2.618–3.618).
- **Deep crab:** B = **0.886** of XA; C = 0.382–0.886 of AB; D = **1.618** of XA; CD = 2.24–3.618 × BC (some 2.618–3.618).

**How to use it (illustrative XAU/USD 4-hour, bearish Crab):**
1. X $3,900, A $3,700 (XA $200).
2. B = 3,700 + 0.618 × 200 = **$3,823.60** (AB $123.6).
3. C = 3,823.6 − 0.786 × 123.6 = **$3,726.50** (BC $97.1).
4. D = 3,700 + 1.618 × 200 = **$4,023.60**. Check CD/BC = (4,023.6 − 3,726.5) ÷ 97.1 = 297.1 ÷ 97.1 = **3.06** ✓.
5. Short $4,023, stop $4,060 (about 0.5 × daily ATR above D; some use the 2.0 extension, $4,100) → risk $37.
6. Target T1 (0.382 of AD = 0.382 × 323.6 = $123.6) = **$3,900** (+$123, **3.3R**).

**Failure signs:** a close above the 2.0 extension; momentum still expanding into D.

**Why it's good:** Very high reward-to-risk on paper; it targets exhaustion after an over-extended leg.

**Why it's bad / risks:** It is a counter-trend short after a 1.6 × XA rally: precisely the type of move that occurs in strong trends (gold in 2024–early 2026). Many crabs become "failed crabs" and keep going.

**Expert notes:** Evidence **(D/C)**. Rare at strict tolerances, so sample sizes on one market are tiny. Trade only with confirmation at D (a lower-timeframe break of structure), and size as if the stop will be hit.

**Related:** → 25.53 Butterfly · → 25.52 Bat · → 25.12 Bump-and-run

---

## 25.55 — Shark & 5-0

**Level:** 🔴 Expert

**What it is:** Two Carney patterns that are linked: the **Shark** (2011) often completes where a **5-0** begins.

**Shark rules (points 0, X, A, B, C; bullish completes at a low C):**
- 0 → X: initial leg (0X). X → A: reaction.
- **B extends beyond X**: AB = **1.13–1.618** × XA.
- **C** = **0.886–1.13** of the 0X leg (retracement/extension), commonly confluent with a **1.618–2.24** extension of AB.
- Common management: target the **50% retracement of BC** (which is where a 5-0 would complete); treat sustained trade beyond the 1.13 of 0X as invalidation.

**5-0 rules (Carney, *Harmonic Trading Volume Two*; bullish):**
- AB = **1.13–1.618** extension of XA (B beyond X; > 1.618 voids it).
- BC = **1.618–2.24** × AB (the longest leg; outside this range it is not a 5-0).
- **D = 50% retracement of BC** (the defining number), with a **reciprocal AB=CD** (CD ≈ AB) as the second confluence.

**How to use it (illustrative XAU/USD 4-hour, bullish Shark):**
1. 0 $3,500, X $3,700 (0X $200), A $3,600 (XA $100).
2. B = 3,600 + 1.27 × 100 = **$3,727** (beyond X ✓; AB $127).
3. C zone: 0.886 of 0X = 3,700 − 177.2 = $3,522.80; 1.13 = 3,700 − 226 = $3,474. AB extensions: 1.618 → 3,727 − 205.5 = $3,521.50; 2.24 → $3,442.50. Overlap ≈ **$3,474–$3,522**.
4. Buy $3,515, stop $3,464 (below the 1.13) → risk $51. Target: 50% of BC = 3,515 + 0.5 × (3,727 − 3,515) = **$3,621** (+$106, **2.1R**).

**5-0 example (bullish):** X $3,600, A $3,700, B $3,573 (1.27 × XA ✓), C = 3,573 + 1.8 × 127 = $3,801.60 ✓. D: 50% of BC = **$3,687.30**; reciprocal AB=CD = 3,801.6 − 127 = **$3,674.60**; PRZ $3,675–$3,687. Buy $3,685, stop $3,660 → risk $25. Targets 0.382 and 0.618 of CD (116.6): $3,729.50 (**1.8R**) and $3,757 (**2.9R**).

**Why it's good:** The 5-0 is unusually specific (one key number: 50% of BC), which makes it easier to test than looser harmonics.

**Why it's bad / risks:** The Shark's completion band is wide (0.886–1.13 of 0X), giving loose location; both are counter-trend entries.

**Expert notes:** Evidence **(D/C)**. Sources disagree on how to label Shark legs (some tables quote B as a 0.382–0.618 retracement instead of an extension), which is itself a red flag: if experts can't agree on the definition, published "win rates" are not comparable. Use Carney's primary material for definitions.

**Related:** → 25.50 Harmonic basics · → 25.29 Measured move · → 25.54 Crab

---

## 25.56 — Cypher

**Level:** 🔴 Expert

**What it is:** A harmonic pattern credited to Darren Oglesbee. Its distinguishing feature is that **C goes beyond A**, and D is measured from the **XC** leg, not XA.

**Ratio rules (bullish):**
- B = **0.382–0.618** of XA.
- C = **1.272–1.414** extension of XA (some sources 1.13–1.414), i.e. above A.
- D = **0.786** retracement of **XC**.
- Stop commonly beyond X or below the 0.886 of XC; targets 0.382 and 0.618 of CD.

**How to use it (illustrative XAU/USD 1-hour, bullish):**
1. X $3,500, A $3,700 (XA $200), B $3,600 (0.5 ✓).
2. C = 3,500 + 1.3 × 200 = **$3,760** ✓ (inside 1.272–1.414: $3,754.40–$3,782.80).
3. D = 3,760 − 0.786 × 260 = **$3,555.60**.
4. Buy $3,556, stop $3,525 (below 0.886 of XC = $3,529.60) → risk $31.
5. Targets: CD = 204.4. T1 (0.382) = $3,634 (+$78, **2.5R**); T2 (0.618) = $3,682 (+$126, **4.1R**).

**Failure signs:** close below the 0.886 of XC; no reaction within a few bars.

**Why it's good:** Popular with intraday FX and gold traders because it appears often and gives tight stops.

**Why it's bad / risks:** Appears often *because* the rules are loose; "C beyond A" is just a higher high followed by a deep pullback, which is common in any trend.

**Expert notes:** Evidence **(D)**: no independent evidence; not even part of Carney's canon. If you use it, treat D as a location for a "buy the 78.6% pullback after a higher high" trade and test that simpler rule.

**Related:** → 25.50 Harmonic basics · → 7.21 Fibonacci · → 24 Price action & market structure

---

## 25.57 — Detecting patterns algorithmically

**Level:** 🔴 Expert

**What it is:** Writing code that finds patterns in price data without a human drawing lines. This is the only way to measure a pattern honestly, because humans remember the textbook examples and forget the failures. Main approaches:
1. **Rule-based on swing points:** find pivots (fractals or a zig-zag, → 25.2), then check the pattern's inequalities on the last few pivots. Simple, transparent, and what most of this section's rules assume.
2. **Kernel-regression smoothing (Lo, Mamaysky & Wang 2000):** smooth prices with a Nadaraya–Watson kernel regression, take the local maxima and minima of the smoothed curve, and define patterns as conditions on five consecutive extrema (e.g. head-and-shoulders: E1 a maximum, E3 > E1 and E3 > E5, E1 and E5 within 1.5% of their average, E2 and E4 within 1.5% of their average). Less sensitive to single-bar noise.
3. **Perceptually important points (PIP):** iteratively pick the points that best preserve the visual shape of a series, then match them to templates (from the data-mining literature, e.g. Chung, Fu and colleagues around 2001).
4. **Template matching / dynamic time warping (DTW):** compare a window of normalised prices with a reference shape (e.g. a bull-flag grid as in Leigh et al. 2002) and score the similarity.
5. **Machine learning on charts:** e.g. convolutional neural networks trained on images of price charts. Jiang, Kelly & Xiu (2023, *Journal of Finance*, "(Re-)Imag(in)ing Price Trends") found CNNs trained on stock chart images predicted future returns, but the shapes the network learned were not textbook patterns.
6. **Candlestick libraries:** TA-Lib's CDL functions (about 60) return +100/−100/0 per bar. Read their thresholds before trusting them.

**What it's used for:** Building scanners, alerts and, above all, unbiased samples for testing (→ 25.58).

**How to use it (Python sketch, rule-based):**
```python
import numpy as np
import pandas as pd

def atr(df, n=14):
    prev_close = df["close"].shift()
    tr = pd.concat([df["high"] - df["low"],
                    (df["high"] - prev_close).abs(),
                    (df["low"] - prev_close).abs()], axis=1).max(axis=1)
    return tr.rolling(n).mean()

def zigzag(high, low, atr_arr, k=2.0):
    """Pivots confirmed only after a k*ATR reversal.
    Returns (confirm_bar, pivot_bar, price, kind). Only act from confirm_bar onward."""
    a = np.where(np.isnan(atr_arr), np.inf, atr_arr)   # no pivots until ATR exists
    piv, want_high, ext = [], True, 0
    for i in range(1, len(high)):
        if want_high:
            if high[i] > high[ext]:
                ext = i
            elif high[ext] - low[i] > k * a[i]:
                piv.append((i, ext, high[ext], "H"))
                want_high, ext = False, i
        else:
            if low[i] < low[ext]:
                ext = i
            elif high[i] - low[ext] > k * a[i]:
                piv.append((i, ext, low[ext], "L"))
                want_high, ext = True, i
    return piv

def double_tops(piv, close, atr_arr, tol=0.5, min_depth=2.0, max_wait=20):
    """Signal = first close below the trough after the 2nd peak is CONFIRMED."""
    out = []
    for j in range(2, len(piv)):
        (_, _, p1, k1), (_, _, t, k2), (c3, b3, p2, k3) = piv[j-2], piv[j-1], piv[j]
        if (k1, k2, k3) != ("H", "L", "H"):
            continue
        a = atr_arr[b3]
        if abs(p1 - p2) <= tol * a and min(p1, p2) - t >= min_depth * a:
            for s in range(c3, min(c3 + max_wait, len(close))):
                if close[s] < t:
                    top = max(p1, p2)
                    out.append(dict(bar=s, entry=close[s], stop=top,
                                    target=t - (top - t)))
                    break
    return out

def hammer(df, trend_len=10):
    o, h, l, c = (df[x] for x in ("open", "high", "low", "close"))
    body, rng = (c - o).abs(), h - l
    upper, lower = h - np.maximum(o, c), np.minimum(o, c) - l
    down = (c < c.rolling(trend_len).mean()) & (c.rolling(trend_len).mean().diff(5) < 0)
    return (rng > 0) & (body > 0) & (body <= 0.3 * rng) & (lower >= 2 * body) \
           & (upper <= 0.1 * rng) & down.shift(1, fill_value=False)
```
Steps: (1) load clean bars (→ 18); (2) compute ATR; (3) find pivots; (4) run pattern functions; (5) store every signal with its exact bar, entry, stop and target; (6) pass them to the tester (→ 25.58).

**Why it's good:** Removes hindsight and cherry-picking; finds *every* occurrence, including the ugly ones; lets you vary parameters systematically.

**Why it's bad / risks:**
- **Look-ahead bias:** a fractal pivot needs N future bars; a zig-zag pivot needs a k × ATR reversal. Signals must be timestamped at the *confirmation* bar (the code above does this). Many TradingView "pattern indicators" **repaint**: they draw the pattern at the pivot bar, which looks brilliant on history and is impossible live (→ 11.8).
- **Duplicate detections:** overlapping windows find the same pattern many times; deduplicate by pivot IDs.
- **Parameter fragility:** k, tolerance and depth change which patterns exist; pick them before testing.

**Expert notes:** Kernel smoothing (method 2) also has a look-ahead trap: smoothing uses bars on both sides of each point, so only use extrema whose window has fully passed. Lo, Mamaysky & Wang handled this by measuring returns only *after* a lag following pattern completion. Machine-learning detectors are powerful but even easier to overfit; use strict out-of-sample periods and compare with simple benchmarks (→ 31).

**Related:** → 25.2 Building blocks · → 25.58 Testing · → 11.8 Look-ahead bias · → 19 Automation & bots · → 31 Advanced quant

---

## 25.58 — Testing patterns honestly

**Level:** 🔴 Expert

**What it is:** A procedure for finding out whether a pattern predicts anything **after costs** on **your** market, instead of relying on screenshots, books or Bulkowski's stock statistics.

**What it's used for:** Deciding which (if any) patterns deserve real money, and calibrating expectations for those you keep.

**How to use it:**
1. **Freeze the definition** (25.2 parameters, trigger, entry, stop, target, time stop) before you look at results. Write it in your journal with the date.
2. **Event study first:** for every signal, record forward returns over fixed horizons (e.g. 1, 5, 10, 20 bars) in **ATR units** (so 2016 and 2026 gold are comparable), plus MFE/MAE (maximum favourable/adverse excursion).
3. **Benchmark:** compare with (a) the unconditional average forward return over all bars (gold has had a long-run upward drift, so "bullish patterns work" may just be drift) and (b) **random entries** with the same direction, stop and target logic, repeated ~1,000 times. If your pattern's mean is not well outside the random distribution, it adds nothing.
4. **Trade simulation:** apply realistic costs: spread, commission, slippage at breakouts and news, overnight financing on CFDs (→ 11.16–11.19, → 04).
5. **Significance:** Example: mean outcome +0.10 ATR per signal with a standard deviation of 1.5 ATR. For a t-statistic of 3 (the higher bar suggested by Harvey & Liu for heavily-tested ideas, → 7.34): t = 0.10 ÷ (1.5 ÷ √n) ≥ 3 → √n ≥ 45 → **n ≥ 2,025 signals**. Most single-market, single-timeframe patterns never reach that many occurrences.
6. **Multiple testing:** testing 60 patterns × 3 timeframes × 2 directions = 360 tests; at a 5% significance level, about **18** will look "significant" by pure chance. Correct for this (→ 11.11) or demand much stronger results.
7. **Dependence:** overlapping signals and trending periods make outcomes correlated; use a **block bootstrap** (resample chunks of time, not single trades) for confidence intervals (→ 11.25).
8. **Out-of-sample and walk-forward:** develop on one period, test once on another (→ 11.13, 11.14). Check stability by year, by session (Asia/London/New York) and by regime (trend vs range, high vs low volatility; → 11.26).
9. **Robustness:** vary parameters ±20%; for harmonics, swap Fibonacci ratios for nearby non-Fibonacci ones; results should not collapse.
10. **Forward test** with small size, then compare live statistics with the backtest (→ 11.33, 11.34).

**Why it's good:** It is the only reliable antidote to the hindsight and selection bias that dominate pattern trading. It also tells you *how* a pattern pays (win rate vs payoff), which you need for sizing (→ 12).

**Why it's bad / risks:** It takes work; small samples are inconclusive (which is itself the answer for most rare patterns); data feeds differ between brokers, so a CFD-based test may not transfer to another broker.

**Expert notes:** Bulkowski's useful metrics, which you can replicate: **break-even failure rate** (share of patterns that fail to move at least 5% in the breakout direction; for gold use 1 × ATR instead), **throwback/pullback rate**, **% reaching target**, and **busted-pattern rate**. Report all of them, not just the win rate. A pattern with a 60% "success" rate can still lose money if failures are larger than successes. And remember **publication bias**: the patterns that "worked" in someone's sample are the ones that got written about.

**Related:** → 7.35 Testing any TA idea · → 11 Backtesting & quant · → 25.57 Detection · → 22 Edges & realistic expectations

---

## 25.59 — What the evidence says: ratings table

**Level:** 🔴 Expert

**What it is:** A summary of the research on chart, candlestick and harmonic patterns, and the vault's evidence ratings for each family.

**Key studies (what they found, in one line each):**
- **Lo, Mamaysky & Wang (2000, *Journal of Finance*):** kernel-detected patterns (H&S, double/triple tops and bottoms, broadening, rectangles, triangles) on US stocks 1962–1996. Conditional return distributions after patterns differed from unconditional ones, more so on Nasdaq stocks: "some incremental information", not demonstrated trading profits.
- **Osler (1998, NY Fed staff report):** H&S trading on US stocks was unprofitable; she framed pattern traders as "noise traders".
- **Chang & Osler (1999, *Economic Journal*):** H&S on six daily dollar exchange rates 1973–1994, detected by algorithm; any profits were dominated by simpler momentum/moving-average rules.
- **Savin, Weller & Zvingelis (2007, *Journal of Financial Econometrics*):** H&S tops in S&P 500 / Russell 2000 stocks 1990–1999: little use as a stand-alone strategy, but predictive of lower excess returns over 1–3 months.
- **Dawson & Steeley (2003):** replicated the Lo et al. approach on UK stocks; found distributional differences but not useful returns.
- **Osler (2000, 2003):** support/resistance and round-number effects in FX are linked to real order clustering (take-profits at round numbers, stops just beyond them): the strongest *mechanism* behind level-based patterns.
- **Caginalp & Laurent (1998, *Applied Mathematical Finance*):** three-day candlestick reversal patterns on S&P 500 stocks 1992–1996 showed out-of-sample predictive power (their claim of strong significance); later replications on other markets were mostly weaker or negative.
- **Marshall, Young & Rose (2006, *Journal of Banking & Finance*):** candlestick strategies on Dow Jones stocks 1992–2002 had no value. **Marshall, Young & Cahan (2008):** same conclusion for Japanese stocks. **Duvinage, Mazza & Petitjean (2013, *Quantitative Finance*):** intraday candlesticks on Dow stocks did not beat simple benchmarks after costs.
- **Lu, Shiu & Liu (2012):** some two-day patterns profitable on Taiwanese stocks: evidence is market-specific.
- **Jiang, Kelly & Xiu (2023, *Journal of Finance*):** CNNs found predictive *image* features in stock charts, but not the textbook patterns.
- **Bulkowski (*Encyclopedia of Chart Patterns*, 3rd ed. 2021; *Encyclopedia of Candlestick Charts*, 2008):** the largest practitioner catalogue, built on his own US stock data; not peer-reviewed; useful for method and for relative comparisons, not as proof.
- **Harmonics:** I found no rigorous, independent, peer-reviewed evidence for Fibonacci-ratio harmonic patterns.
- **Gold specifically:** I am not aware of a robust, widely cited study showing any named chart or candlestick pattern beats simple benchmarks on gold after costs (as of December 2026). ⏳

**Ratings table (vault scale A–D):**

| Family | Rating | Why |
|---|---|---|
| Breakouts from ranges/channels held for weeks (trend-following) | (B) | Long-run evidence for trend-following in futures (→ 7.34); specific rules fragile |
| Flags, pennants, measured moves (trend continuation) | (B−/C) | Ride momentum, but the shape itself is little-tested |
| Head & shoulders tops | (B−/C) | Most-studied; some information, weak trading value |
| Failed-breakout patterns (2B, springs, busted patterns, turtle soup) | (C) | Plausible stop-cluster mechanism (Osler); little direct testing |
| Other reversal chart patterns (double/triple tops, wedges, diamonds, rounding, island, bump-and-run, horns/pipes) | (C) | Practitioner data only |
| Volatility-contraction patterns (triangles, NR7, inside bars, VCP) | (C), idea (B) | Volatility clustering is real; direction is not predicted |
| Gap fill "always" | (D) | False as a rule |
| Common candlestick patterns (engulfing, hammer, stars, three soldiers) | (C) | Mixed; mostly negative in large US/Japan studies |
| Rare candlestick patterns | (D) | Untestable on one market |
| Harmonic patterns | (C/D) | No independent evidence; loose tolerances |
| Wolfe waves, cypher, quasimodo | (D/C) | Promoted, untested |

**What it's used for:** Setting realistic expectations and choosing what to test first.

**How to use it:** Start with the (B) families, test on gold with the 25.58 procedure, and treat everything rated (C)/(D) as a *location or risk-management tool* until your own out-of-sample data says otherwise.

**Why it's good:** Prevents years of chasing shapes with no edge.

**Why it's bad / risks:** Absence of evidence is not proof of no edge, especially for discretionary traders combining context. But the burden of proof is on the pattern.

**Expert notes:** The research shows a consistent picture: patterns contain a little information, mostly already captured by simpler signals (momentum, volatility, levels), and rarely enough to survive costs alone. Patterns add the most value as a **language for entries, stops and targets** inside a tested framework.

**Related:** → 7.34 Academic evidence · → 22 Edges · → 25.58 Testing · → 32 Market theory & behaviour

---

## 25.60 — How patterns behave on XAU/USD (and a pattern-trading SOP)

**Level:** 🟠 Advanced

**What it is:** The practical differences between textbook patterns (mostly built on US stocks) and patterns on spot gold / gold CFDs, plus a step-by-step routine. No robust published study covers patterns on gold specifically, so the points below are structural facts about the market plus hypotheses to test, not proven statistics.

**What it's used for:** Adapting the rules in this section to the market you actually trade.

**How to use it: ten gold-specific adjustments:**
1. **Scale with ATR or %, not dollars.** Gold at ~$1,300 (2019) and ~$3,600–$4,100 (late 2026 ⏳) needs different dollar tolerances; daily ranges of $60–$100+ were common in 2026's high-volatility phase. Use the ATR-based rules in 25.2.
2. **Mark the news clock.** US data at 13:30 UK and FOMC decisions at 19:00 UK (winter) create spikes that complete or "break" patterns in seconds (→ 06). Hypothesis worth testing: breakouts in the 30 minutes after a release fail more often than those in normal London hours. Many traders simply don't take pattern signals that fire on news candles.
3. **Session matters.** Patterns formed in the Asian session (thin liquidity) and broken at the London open (07:00–08:00 UK) behave differently from patterns that complete in New York; split your test results by session (→ 08).
4. **Round numbers and options.** $50/$100 levels ($3,600, $3,650…) often form the flat side of triangles, rectangles and double tops; Osler's order-clustering work (FX) gives a mechanism (→ 7.8). Expect stop-runs a few dollars beyond them.
5. **Gaps are rare.** Gap-based patterns (islands, abandoned babies, kickers, tasuki) barely exist on spot CFDs except at the Sunday open and after the daily break (typically 22:00–23:00 UK; check your broker). Use COMEX futures charts if you want to study them.
6. **Daily candles depend on the broker clock.** 17:00 New York closes (five candles a week) are the market standard; GMT-clock brokers add a Sunday candle that corrupts two-candle patterns (→ 25.33). Test on the same feed you trade.
7. **Volume.** CFD "volume" is tick count. Patterns that rely on volume confirmation (H&S, cup & handle, VCP) need COMEX GC futures volume or should drop the volume rule (→ 7.18).
8. **Macro overrides shapes.** Gold reacts to real yields and the US dollar (→ 05). A bullish pattern breaking out while US real yields jump and the dollar rallies is suspect; consider a filter such as "no long breakouts on days the DXY rises more than X%" and test it.
9. **Trend regimes.** Gold had long trending phases (2001–2011, 2024–January 2026 up; a sharp bear phase after January 2026 ⏳). In such regimes, counter-trend patterns (harmonics, H&S against the trend, crabs) get run over. Hypothesis: continuation patterns in the direction of the 50-day trend perform better than reversal patterns; test before believing.
10. **XAU/GBP differs.** A UK trader can see a pattern on XAU/USD that is absent on XAU/GBP because GBP/USD moved (→ 14). Check the chart in the currency your P&L is in.

**A pattern-trading SOP (each trade):**
1. Pre-market: mark the higher-timeframe trend, key levels (PDH/PDL, weekly levels, round numbers) and today's news times (→ 20).
2. Only consider patterns from your **tested** list, on your tested timeframe.
3. Check the exact identification rule (tolerances, minimum height ≥ 2 × ATR).
4. Wait for the trigger close; skip triggers inside ±15 minutes of tier-1 news unless your tests include them.
5. Compute entry, stop and target; require ≥ 1.5R to the first target after estimated spread/slippage.
6. Size so that the stop = your fixed risk (e.g. 0.5–1% of account; → 12). Example: £10,000 account, 1% risk = £100; stop distance $35 on XAU/USD; with GBP/USD at 1.33, £100 ≈ $133 → position ≈ 133 ÷ 35 ≈ **3.8 oz** (e.g. 0.038 lots on a 100-oz lot CFD). Check your broker's contract size and conversion.
7. Manage: partial at 1R or the first target, move stop to breakeven only by a rule you tested, time-stop if nothing happens within ~the pattern's width.
8. Journal: pattern, definition version, session, news proximity, outcome in R, screenshots at entry and exit (→ 13, → 20).
9. Monthly: recompute statistics per pattern; drop any pattern whose live results drift far below its test results.

**Why it's good:** Turns the encyclopedia into a controlled process adapted to gold's real structure.

**Why it's bad / risks:** Even a well-run pattern process may have no edge after costs; gold's news sensitivity means slippage on stops can exceed the planned risk (→ 8.21). Leverage magnifies all of this (→ 12, → 16).

**Expert notes:** The most robust ways gold traders actually use patterns are (1) as the *trigger* inside a trend-following or level-based framework that has been tested as a whole, and (2) as a way to place stops at the point where the pattern is proven wrong. Professional gold desks rarely trade named patterns as stand-alone signals; macro, flows and positioning (→ 05, → 09) drive their views, and charts drive timing and risk.

**Related:** → 7.33 Gold-specific chart quirks · → 08 Sessions & microstructure · → 06 Event trading · → 12 Risk management · → 20 Routines & SOPs
