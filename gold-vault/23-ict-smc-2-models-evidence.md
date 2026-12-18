# 23 — ICT & Smart Money Concepts (Part 2: setups, models, testing & evidence)

> Part 2 turns the ICT/SMC vocabulary from Part 1 (→ 23.1–23.43, file `23-ict-smc-1-concepts.md`) into exact rulebooks: every named ICT model (Silver Bullet, 2022 model, Unicorn, OTE, London raid, NY reversal, Judas swing, Turtle Soup, breaker, FVG continuation, MSS + FVG, Power of Three, weekly profiles, SMT reversals) plus the classic intraday gold setups they're usually compared with (London and Asian-range breakouts, ORB, VWAP reversion, PDH/PDL sweep-and-reverse). It then applies them to XAU/USD session by session, covers costs, news, instruments, risk and trade management, journaling and a trade-plan template, shows how to code and backtest every concept without look-ahead, and ends with an honest review of the evidence, prop-firm culture, common mistakes and a checklist for judging any ICT/SMC claim.
> **Not financial advice.** None of these models has published, independently verified evidence of profitability on gold after costs; the informal independent tests found so far are negative (→ 23.77). Intraday gold trading with tight stops is highly cost-sensitive, and most retail CFD and spread-bet accounts lose money (→ 13.2, 22.22).

**Contents**
23.44 How to read the model rulebooks · 23.45 The Silver Bullet (all three windows) · 23.46 The Silver Bullet on gold: window by window · 23.47 The 2022 Mentorship model · 23.48 The Unicorn model · 23.49 The OTE model · 23.50 London raid / Asian-range sweep · 23.51 New York reversal · 23.52 Judas swing model · 23.53 Turtle Soup: the original rules & the ICT version · 23.54 Breaker model · 23.55 FVG continuation · 23.56 MSS + FVG entry (the core trigger) · 23.57 Power of Three day model · 23.58 Weekly profile trades · 23.59 SMT-confirmed reversals · 23.60 London breakout (first-hour range) · 23.61 Asian-range breakout vs Asian-range raid · 23.62 Opening-range breakout on gold · 23.63 VWAP reversion · 23.64 Previous-day high/low sweep-and-reverse · 23.65 Gold through an ICT lens: session behaviour & typical ranges · 23.66 Spreads & costs at each killzone · 23.67 News: CPI, NFP & FOMC vs the killzones · 23.68 Instruments: CFD, spread bet, MGC/GC futures · 23.69 Stop placement for ICT entries · 23.70 R multiples, partials, break-even & targets · 23.71 Trade management & when to abandon a trade · 23.72 Journaling ICT trades · 23.73 A full ICT trade-plan template · 23.74 Coding the concepts: pseudocode · 23.75 Look-ahead bias & repainting in ICT tools · 23.76 Backtesting the models properly · 23.77 Evidence I: what is actually known · 23.78 Evidence II: unfalsifiability & hindsight · 23.79 Evidence III: the older research underneath ICT · 23.80 Prop-firm & funded-account culture · 23.81 ICT courses, signal groups & indicator sellers · 23.82 Common beginner mistakes · 23.83 Checklist for evaluating any ICT/SMC claim · 23.84 A 12-week plan to learn and test ICT honestly

---

> **Our own test result (December 2026):** all ICT models we could code exactly (Silver Bullet, London raid, Judas swing, Turtle Soup, FVG+bias, London breakout — 29 variants) were run on gold one-minute bid/ask data 2023–2026 with real spreads. **0 passed**; FVG+bias (t=−3.6) and Silver Bullet (t=−3.5) were reliably negative. Details: `gold-research/FINDINGS_GOLD.md` §6 and §13.

## 23.44 — How to read the model rulebooks

**Level:** 🔵 Beginner

**What it is:** Each model in 23.45–23.64 is written as a rulebook with the same parts: **Context** (bias, location), **Time window**, **Setup**, **Entry**, **Stop**, **Target(s)**, **Invalidation/cancel**, **Management**, plus a worked example and a **scorecard** (Evidence A–D, Cost sensitivity, Suits; the same scale as 10.3). Conventions used throughout:
- **Prices:** spot XAU/USD, bid chart, in US dollars per ounce; examples are illustrative but at realistic late-2026 levels (~$3,500–3,650, → 15.23 ⏳).
- **Times:** given in New York time *and* UK time. UK = NY + 5 hours except in the DST mismatch weeks (NY + 4) (→ 23.33, 8.3).
- **Definitions:** as in Part 1 (swings → 23.5, MSS → 23.10, FVG → 23.18, OB → 23.23 …). Where ICT left a choice open, the rulebook names a default and marks it "parameter".
- **Sizing example account:** £10,000, risk 0.5% per trade = **£50**; at GBP/USD 1.33 that's **$66.50** of risk. Ounces = $66.50 ÷ stop distance (round down). On MGC futures, $1 of gold movement = $10 per contract (→ 12.9).

**What it's used for:** Making ICT models testable and comparable. If a rule is not in the rulebook, it is not part of the model you're testing.

**How to use it:**
1. Pick **one** model and **one** window to start (e.g. the AM Silver Bullet).
2. Copy the rulebook into your plan (→ 23.73) and fill in every "parameter".
3. Backtest mechanically (→ 23.76) before any live use; then paper-trade; then trade tiny size (→ 20.24).

**Why it's good:** A written rulebook is the only defence against hindsight, the main weakness of ICT analysis (→ 23.78).

**Why it's bad / risks:** Mechanical versions may differ from how a skilled discretionary ICT trader applies the ideas. That's a real limitation — but discretionary claims can't be evaluated at all without records, so start mechanical.

**Expert notes:** Every model here is rated **Evidence C or lower**: no peer-reviewed support for gold, and the independent informal tests found are negative (→ 23.77). Treat each as a research hypothesis.

**Related:** → 10.3 How to read the ratings · → 23.73 Trade-plan template · → 23.76 Backtesting properly · → 20.24 Strategy research SOP

---

## 23.45 — The Silver Bullet (all three windows)

**Level:** 🟡 Intermediate

**What it is:** ICT's best-known time-based model: within a specific one-hour window, trade the **first fair value gap** that forms as price moves toward a liquidity target. Three windows (New York time; UK normal / UK mismatch):
- **London Silver Bullet:** 03:00–04:00 NY = **08:00–09:00 UK** (07:00–08:00 mismatch).
- **AM Silver Bullet:** 10:00–11:00 NY = **15:00–16:00 UK** (14:00–15:00).
- **PM Silver Bullet:** 14:00–15:00 NY = **19:00–20:00 UK** (18:00–19:00).

**Rulebook:**
1. **Context (before the window):** set bias and mark the **draw on liquidity (DOL)** in that direction: nearest untaken session high/low, PDH/PDL, or equal highs/lows (→ 23.12–23.14).
2. **Setup (inside the window):** price takes a nearby *opposing* liquidity level (sweep, → 23.16) — required in the stricter version, optional in the looser one (parameter) — and then **displaces toward the DOL**, creating an FVG on 1m–5m (parameter: timeframe).
3. **Entry:** limit order at the **first FVG** formed in the window in the DOL direction: at its near edge (default) or CE (parameter). The order must fill inside the window.
4. **Stop:** beyond FVG candle 1's extreme, or beyond the sweep extreme (default: sweep extreme + buffer, → 23.69).
5. **Target:** the DOL (minus a small amount so it fills: for shorts, above the target low; for longs, below the target high). ICT quoted minimum room for index futures and FX; there is **no ICT figure for gold**, so set your own (e.g. "skip if DOL < 2R away" — parameter).
6. **Cancel/invalidation:** cancel if the DOL is reached before fill, if a candle closes beyond the FVG's far side before fill, or at the end of the window.
7. **Management:** no new entries after the window; manage the open trade to target/stop or a time stop (e.g. end of the killzone, → 23.71). One trade per window.

**What it's used for:** A fixed daily routine with defined risk; popular with prop-challenge traders because entries are rare and stops tight.

**How to use it (AM window example):**
1. Bias bearish; DOL = London low $3,588.40.
2. 15:07 UK: price takes the 14:30 high ($3,603.10) to $3,603.90, then displaces down; the 1m bearish FVG $3,600.20–$3,601.40 forms at 15:12.
3. Limit sell $3,600.20 (near edge); stop $3,604.30 (sweep high + $0.40); risk $4.10. Target $3,588.80 (just above the DOL) → reward $11.40 ≈ **2.8R**.
4. Size: $66.50 ÷ $4.10 = 16.2 → **16 oz**. If target hit: 16 × $11.40 = **$182.40** before costs; spread at $0.30 costs about 16 × $0.30 = $4.80 per round trip.

**Why it's good:** Narrow time window, clear trigger, precise stop: one of the easiest ICT models to code (→ 23.74).

**Why it's bad / risks:** "First FVG toward the DOL" on a 1m gold chart forms in most windows; on many days the FVG fills and price keeps going through your stop. The AM window often contains 10:00 NY data releases and the LBMA PM auction (→ 23.46).

**Expert notes:** The ForexTester study (→ 23.77) found gap-edge limit entries performed close to a random-entry baseline across instruments including gold. That doesn't test the Silver Bullet's time and DOL conditions specifically; you can (→ 23.76).

**Scorecard:** Evidence **C** (untested publicly on gold; related tests negative). Cost sensitivity **High**. Suits: UK traders available 08:00–09:00, 15:00–16:00 or 19:00–20:00.

**Related:** → 23.46 Silver Bullet on gold · → 23.18 FVGs · → 23.33 Killzones · → 23.56 MSS + FVG entry

---

## 23.46 — The Silver Bullet on gold: window by window

**Level:** 🟡 Intermediate

**What it is:** The Silver Bullet was taught mainly on US index futures and FX. The three windows land on very different moments in gold's day:
- **London SB (08:00–09:00 UK):** the first full hour after London desks arrive; Asian-range raids are common (→ 23.50); spreads tighten after the first minutes of 07:00–08:00. No scheduled US data. UK data at 07:00 UK affects GBP more than gold, but moves XAU/GBP.
- **AM SB (15:00–16:00 UK):** after 13:30 US data and the 14:30 equity open; contains the **15:00 LBMA PM auction** (→ 8.8) and **10:00 NY data releases at 15:00 UK** (e.g. ISM services/manufacturing, JOLTS, University of Michigan sentiment, new home sales — check the calendar, → 06). Often the highest-volatility window of the three.
- **PM SB (19:00–20:00 UK):** after the 18:30 COMEX settlement; liquidity fading on normal days. On **FOMC days the statement lands at 19:00 UK and the press conference at 19:30** (→ 6.17–6.19), turning this window into a news event.

**What it's used for:** Choosing which window suits gold and your schedule, and which days to skip.

**How to use it:**
1. Add day filters per window: skip the AM SB on days with a 10:00 NY tier-1 release at 15:00 UK, or require entry only after 15:05 (parameter); skip the PM SB on FOMC days (or treat as a separate event model).
2. Measure, for each window over several years: average 1m–5m range, average spread, number of FVGs formed, and model expectancy after costs. Example of what to record (fill in from *your* data, don't assume): "London SB: trades 212, win rate __%, avg R __, net R/trade __".
3. Adjust stop buffers by window: the same $0.40 buffer is generous at 19:30 on a quiet day and tiny at 15:00 on ISM day.

**Why it's good:** Matching windows to gold's actual calendar removes many avoidable losses.

**Why it's bad / risks:** Filtering days after seeing results is data snooping; set filters before testing or test them on separate data (→ 11.15).

**Expert notes:** Expect results to differ sharply by window. If one window looks great and the others poor, check whether a few news days drive it (remove the top 5 trades and re-check, → 11.25).

**Related:** → 23.45 Silver Bullet · → 23.67 News vs the killzones · → 8.8 LBMA auctions · → 6.5 Time zones

---

## 23.47 — The 2022 Mentorship model

**Level:** 🟡 Intermediate

**What it is:** The intraday model ICT taught in his free 2022 YouTube mentorship. In one line: **higher-timeframe draw on liquidity → killzone liquidity raid against it → displacement + MSS → enter in the FVG → target the liquidity.**

**Rulebook:**
1. **Context:** daily/4H bias and DOL (→ 23.37). Price ideally in the opposite half of the dealing range (discount for longs).
2. **Time:** London (07:00–10:00 UK) or NY AM (12:00–15:00 or 13:30–16:00 UK) killzone (parameter).
3. **Setup:** price takes a **short-term** liquidity level *against* the bias (longs: sweep of an STL/session low/EQL; shorts: an STH/session high/EQH) during the killzone.
4. **Trigger:** displacement in the bias direction that closes beyond the most recent short-term swing (MSS, → 23.10) and leaves an FVG.
5. **Entry:** limit at the FVG (near edge default; CE optional).
6. **Stop:** beyond the sweep extreme (default) or beyond FVG candle 1 (tighter; parameter).
7. **Targets:** T1 = the nearest opposing short-term liquidity (e.g. the swing high that preceded the sweep); T2 = the HTF DOL. ICT also used standard-deviation projections of the displacement leg (→ 23.32).
8. **Cancel:** no fill before T1 is reached; or a close beyond the FVG's far side; or killzone ends.
9. **Management:** partial at T1 (default 50%); stop to break-even after T1 (parameter, → 23.70).

**What it's used for:** The general-purpose ICT day-trade template; most other models are variants of it.

**How to use it (London example):**
1. Bias bullish, DOL = PDH $3,621.30.
2. 07:40–08:10 UK: price takes the Asian low $3,592.10, printing $3,590.80.
3. 08:35: a 5m displacement closes above the STH $3,596.00 (MSS) leaving FVG $3,595.20–$3,597.10.
4. Limit buy $3,597.10; stop $3,590.30 (sweep low − $0.50); risk **$6.80**. Size: $66.50 ÷ $6.80 = 9.8 → **9 oz**.
5. T1 Asian high $3,604.60 (+$7.50 ≈ 1.1R) for half; T2 PDH-ish $3,621.30 (+$24.20 ≈ 3.56R) for half. If both hit: 0.5 × 1.10 + 0.5 × 3.56 ≈ **2.33R** before costs.

**Why it's good:** Combines the more defensible ICT pieces (stop clustering, time-of-day volatility, trend context) into one codeable chain.

**Why it's bad / risks:** Each condition is common on low timeframes; together they still occur most days, and the independent tests found that adding sweep/MSS/OB conditions did not improve on a plain gap entry (→ 23.77).

**Expert notes:** Test the chain with ablations: (a) full model, (b) without the sweep, (c) without the bias, (d) random entry in the same killzone with the same stop/target. Only conditions that improve out-of-sample expectancy after costs earn their place.

**Scorecard:** Evidence **C** (related tests negative). Cost sensitivity **High**. Suits: UK traders available in London or NY AM.

**Related:** → 23.10 MSS · → 23.56 MSS + FVG entry · → 23.37 Daily bias · → 23.76 Backtesting properly

---

## 23.48 — The Unicorn model

**Level:** 🟠 Advanced

**What it is:** A **breaker block** (→ 23.25) that **overlaps a fair value gap** in the same direction. The overlap is the "Unicorn" entry zone. It was popularised in ICT's 2023–24 content.

**Rulebook (bearish):**
1. **Setup:** bearish breaker forms: swing high H1 → swing low L1 → higher high H2 (sweep) → displacement down that closes below L1. The breaker = last down-close candle(s) at L1.
2. **Overlap:** the displacement leg contains a bearish FVG whose zone overlaps the breaker zone. Unicorn zone = intersection.
3. **Time:** killzone (parameter).
4. **Entry:** limit sell at the bottom of the overlap (first touch) or its CE (parameter).
5. **Stop:** above the breaker high (tight) or above H2 (wide) + buffer (parameter).
6. **Target:** nearest sell-side liquidity, then HTF DOL.
7. **Cancel:** target reached before fill; close above the breaker high before fill; killzone ends.

**What it's used for:** High-confluence reversal entries with tight stops.

**How to use it:**
1. Example (5m gold, NY AM): breaker $3,608.50–$3,611.00; FVG in the down-leg $3,607.80–$3,610.20 → Unicorn zone **$3,608.50–$3,610.20**.
2. Limit sell $3,608.50; stop $3,611.50 (breaker high + $0.50); risk $3.00 → $66.50 ÷ 3.00 = 22.2 → **22 oz**.
3. Target SSL at $3,595.00 (buy back at $3,595.40 to allow for the spread) → reward $13.10 ≈ **4.4R**.

**Why it's good:** Rare, specific, codeable.

**Why it's bad / risks:** Rarity = small samples; tight stops inside a zone that price has crossed several times; spread ($0.30) is 10% of a $3 risk.

**Expert notes:** Because the Unicorn is a breaker *and* an FVG, it should beat each of them alone if the concepts carry information. Test all three and compare.

**Scorecard:** Evidence **C/unknown**. Cost sensitivity **High**. Suits: patient intraday traders.

**Related:** → 23.25 Breakers · → 23.18 FVGs · → 23.54 Breaker model

---

## 23.49 — The OTE model

**Level:** 🟡 Intermediate

**What it is:** Enter a trend pullback in the **62–79% retracement** zone (70.5% sweet spot) of the leg that broke structure (→ 23.31).

**Rulebook (long):**
1. **Context:** bullish bias; a displacement leg A→B (swing low A to swing high B) has produced a BOS or MSS.
2. **Time:** entry in a killzone (parameter); the leg may be from earlier.
3. **Entry:** limit buy at 70.5% (default) or 62% (parameter) of A→B, ideally where an FVG/OB overlaps the zone (confluence parameter).
4. **Stop:** below A (100%) + buffer.
5. **Targets:** B + 0.27 × (B − A) (T1), B + 0.62 × (B − A) (T2), or the next BSL if closer.
6. **Cancel:** a new high above B before fill (redefine the leg); the killzone ends; a close below A.

**What it's used for:** A Fibonacci-based version of "buy the pullback in an uptrend".

**How to use it:** Using 23.31's numbers: A $3,560, B $3,620 → limit buy $3,577.70; stop $3,559.00 (risk $18.70 → $66.50 ÷ 18.70 = 3.6 → **3 oz**); T1 $3,636.20 (≈ 3.1R), T2 $3,657.20 (≈ 4.3R). On a 15m chart this is a swing-day trade, not a scalp. On MGC, a $18.70 stop = $187 per contract — more than the £50 budget, so the trade would be skipped or done with 1OZ contracts (→ 2.13).

**Why it's good:** Deep entries give large R multiples; stop is logical (below the leg's origin).

**Why it's bad / risks:** Many legs don't retrace that deep (missed trades), and those that do often keep going (losses). Fib ratios have no special evidence (→ 7.21).

**Expert notes:** Run the test with 50%, 62%, 70.5% and 79% entries; plot expectancy by depth. A smooth curve with no special bump at 62–79% means "OTE" is just a depth choice.

**Scorecard:** Evidence **C**. Cost sensitivity **Medium** (wider stops). Suits: traders who can leave limit orders and not chase.

**Related:** → 23.31 OTE · → 7.21 Fibonacci · → 23.30 Premium/discount

---

## 23.50 — London raid / Asian-range sweep

**Level:** 🟡 Intermediate

**What it is:** In the London killzone, price runs **one side of the Asian range**, fails, and reverses toward (or through) the other side. It is the ICT mirror image of the Asian-range breakout (→ 10.15, 23.61).

**Rulebook:**
1. **Asian range:** high/low 20:00–00:00 NY = **01:00–05:00 UK** (ICT definition; parameter — some use 23:00–07:00 UK). Skip if the range is > X × daily ATR (e.g. 0.4, parameter) — much of the day's move has already happened.
2. **Time:** 07:00–10:00 UK (London killzone).
3. **Setup:** a sweep of one side (→ 23.16): trade beyond the Asian high/low by ≥ $0.20 (parameter) and close back inside on 5m. Optional: bias filter (only fade the side *against* your daily bias).
4. **Trigger:** MSS on 1m–5m with an FVG (→ 23.56).
5. **Entry:** limit at the FVG.
6. **Stop:** beyond the sweep extreme + buffer.
7. **Targets:** T1 Asian range midpoint; T2 opposite side of the Asian range; T3 PDH/PDL.
8. **Cancel/time stop:** no fill by 10:00 UK; close any open trade by 12:00 UK (parameter).

**What it's used for:** A structured London-open routine that suits UK mornings.

**How to use it:**
1. Asian range $3,601.10–$3,609.80 (midpoint $3,605.45). At 07:52 UK price spikes to $3,611.00 and the 5m candle closes $3,608.90 (sweep of the high).
2. 08:06: bearish MSS below $3,606.40 leaves FVG $3,606.90–$3,607.90. Limit sell $3,606.90; stop $3,611.50 (risk $4.60 → 14 oz).
3. T1 $3,605.45 is only 0.3R away — under a "T1 ≥ 1R" rule (parameter), skip T1 and use T2 $3,601.50 (just above the low) → reward $5.40 ≈ 1.2R; T3 PDL $3,589.70 → ≈ 3.7R.

**Why it's good:** Clear levels and times; based on the real phenomenon of false breaks at the London open (→ 8.5, 7.27).

**Why it's bad / risks:** On trend days, London breaks the Asian range and keeps going; the raid trader is stopped out while the breakout trader wins. Which happens more often after costs is the whole question.

**Expert notes:** Test the raid and the breakout on the *same* levels and days (→ 23.61). They are opposite bets; at most one should have positive expectancy in a given regime. If both lose after costs, the level carries no tradable information for you.

**Scorecard:** Evidence **C**. Cost sensitivity **High**. Suits: UK early risers.

**Related:** → 10.15 Asian range breakout · → 23.61 Breakout vs raid · → 23.36 Asian range · → 8.5 London session

---

## 23.51 — New York reversal

**Level:** 🟡 Intermediate

**What it is:** In the New York AM killzone, price takes out the **London session's high or low** (or the day's high/low so far), then reverses — often retracing part of London's move. ICT teaches that when London made the day's main move, New York often either continues it or reverses it after raiding London's extreme.

**Rulebook:**
1. **London range:** high/low 07:00–12:00 UK (parameter; ICT's London session is roughly 02:00–05:00 or 02:00–07:00 NY).
2. **Time:** 13:30–16:00 UK (NY AM; parameter 12:00–15:00).
3. **Setup:** price sweeps the London high (bearish reversal) or low (bullish), with the 5m candle closing back inside (→ 23.16). Optional SMT with silver (→ 23.59).
4. **Trigger & entry:** MSS + FVG (→ 23.56).
5. **Stop:** beyond the sweep extreme + buffer.
6. **Targets:** T1 London range midpoint (50%); T2 the opposite London extreme.
7. **Filters:** no entry 13:25–13:40 UK on tier-1 data days (parameter); skip FOMC days.
8. **Time stop:** close by 17:00 UK (London close).

**What it's used for:** A US-session reversal plan for traders who watch London build the range.

**How to use it:**
1. London range $3,596.40–$3,618.20 (midpoint $3,607.30). At 14:41 UK price sweeps to $3,619.50, 5m close $3,617.60.
2. 14:55: MSS down leaves FVG $3,614.20–$3,615.60. Sell $3,614.20; stop $3,620.00; risk $5.80 → 11 oz.
3. T1 $3,607.30 (+$6.90 ≈ 1.2R); T2 $3,597.00 (+$17.20 ≈ 3.0R).

**Why it's good:** Uses the most liquid hours (tight spreads outside news seconds).

**Why it's bad / risks:** NY AM is gold's most news-driven window: a strong data surprise can turn a "sweep" into a $30–50 trend move.

**Expert notes:** Separate test runs for data days and non-data days; pooled results hide the difference.

**Scorecard:** Evidence **C**. Cost sensitivity **High**. Suits: traders free 13:30–17:00 UK.

**Related:** → 8.6 New York session · → 23.67 News vs killzones · → 23.59 SMT reversals

---

## 23.52 — Judas swing model

**Level:** 🟡 Intermediate

**What it is:** Trade the reversal of the early-day false move (→ 23.38): after the **midnight NY open** (05:00 UK), price runs against the daily bias, takes liquidity, then reverses in London.

**Rulebook (bullish day):**
1. **Context:** bullish daily bias (→ 23.37). Mark the midnight open (00:00 NY = 05:00 UK) and the Asian range.
2. **Time:** 05:00–10:00 UK (00:00–05:00 NY) for the Judas move; entry by 10:00 UK.
3. **Setup:** price trades **below the midnight open** and sweeps an SSL (Asian low, or an STL).
4. **Trigger:** bullish MSS + FVG below or near the midnight open (→ 23.56).
5. **Entry:** limit at the FVG, *only if the entry price is below the midnight open* (discount for the day).
6. **Stop:** below the Judas low + buffer.
7. **Targets:** T1 Asian high; T2 PDH or +2 SD of the Asian range (→ 23.32).
8. **Time stop:** close at 16:00 UK if neither target nor stop is hit (parameter).

**What it's used for:** A London-session model aligned with a pre-decided daily bias.

**How to use it:** Using 23.38's example: midnight open $3,598.40; Judas low $3,590.80 (Asian low $3,592.10 swept); MSS above $3,596.00 with FVG $3,595.20–$3,597.10 (below the midnight open ✔). Buy $3,597.10, stop $3,590.30 (risk $6.80, 9 oz); T1 Asian high $3,604.60; T2 PDH $3,621.30. (It's the 2022 model plus the midnight-open filter.)

**Why it's good:** The midnight-open filter is objective and stops you buying high in the day's range.

**Why it's bad / risks:** Its success depends almost entirely on the daily bias being right; the "Judas" label can only be confirmed afterwards.

**Expert notes:** Compare the model with and without the midnight-open condition, and separately score the bias rule. If the bias rule is ~50% accurate, no entry technique will rescue the model.

**Scorecard:** Evidence **C**. Cost sensitivity **High**. Suits: UK traders available 07:00–10:00.

**Related:** → 23.38 Power of Three & Judas swing · → 23.35 Key opens · → 23.47 2022 model

---

## 23.53 — Turtle Soup: the original rules & the ICT version

**Level:** 🟡 Intermediate

**What it is:** **Turtle Soup** was published by **Linda Bradford Raschke and Laurence Connors** in *Street Smarts* (1995). It fades failed **20-day breakouts**, the entry signal used by the famous "Turtle" traders (→ 10.11). ICT borrowed the name for any sweep-and-reverse of an old high/low.

**Original rules (buy side, daily bars; as described in secondary sources — check the book for exact wording):**
1. Today makes a **new 20-day low**.
2. The **previous 20-day low** was made **at least four trading days earlier**.
3. After price trades below the prior 20-day low, place a **buy-stop 5–10 ticks above the prior 20-day low**, good for today only.
4. If filled, place an initial protective sell-stop **one tick below today's low**.
5. Exit: trail the stop / take profits within a few days (sources describe a 2–6 day horizon).
- **Turtle Soup Plus One:** prior 20-day low at least **three** days earlier; today **closes at or below** the prior 20-day low; tomorrow place the buy-stop at the prior 20-day low.
- Sell side mirrors (new 20-day high).

**ICT intraday version:** an old high/low (PDH/PDL, session high/low, EQH/EQL) is swept and price closes back inside on the execution timeframe → enter on the close back inside or on the MSS + FVG; stop beyond the sweep; target the opposite liquidity.

**What it's used for:** Fading false breakouts at well-known levels.

**How to use it (daily gold example):**
1. Prior 20-day low $3,532.00, set 7 trading days ago. Today gold trades down to $3,524.60.
2. Buy-stop $3,532.80 (prior low + $0.80 — scaling "5–10 ticks" from the original futures to a gold-relevant amount is a judgement; at $3,500+ gold, a 0.5–1 × 15m-ATR offset is more sensible than a fixed $0.50–$1.00 — parameter).
3. If filled: stop $3,524.50 (one $0.10 tick below today's low); risk $8.30 → $66.50 ÷ 8.30 = **8 oz**.

**Why it's good:** Old, published, fully specified — easy to test without interpretation.

**Why it's bad / risks:** In strong trends (e.g. gold's 2025 rally or the 2026 decline → 15.23), 20-day breakouts tended to keep going, which is what trend-followers rely on (→ 10.8). Fading them repeatedly in a trend is costly.

**Expert notes:** Its existence alongside the Turtle breakout rules is a good lesson: **breakout and fade-the-breakout are both "classic"**; which pays depends on regime and costs. Test the original daily rules on gold over 20+ years first (enough trades), then the ICT intraday variant.

**Scorecard:** Evidence **C** (published as a practitioner setup; no robust peer-reviewed support). Cost sensitivity **Medium** (daily) / **High** (intraday). Suits: swing traders (daily version).

**Related:** → 10.11 Donchian & Turtle rules · → 23.16 Sweeps · → 23.41 IPDA ranges · → 7.27 False breakouts

---

## 23.54 — Breaker model

**Level:** 🟠 Advanced

**What it is:** Trade the first retest of a **breaker block** (→ 23.25) after a sweep-and-MSS reversal: the failed order block flips into a support (bullish) or resistance (bearish) zone.

**Rulebook (bullish):**
1. **Setup:** swing low L1 → swing high H1 → lower low L2 that sweeps L1 → displacement up that closes above H1 (MSS). Breaker = last up-close candle(s) at H1.
2. **Context:** bullish bias; breaker in discount of the day's range or at/below the midnight open (parameter).
3. **Time:** killzone (parameter).
4. **Entry:** limit buy at the top of the breaker (body top default; wick top or MT optional — parameter).
5. **Stop:** below the breaker low + buffer (tight) or below L2 (wide) (parameter).
6. **Targets:** next BSL; then HTF DOL.
7. **Cancel:** target hit before fill; a body close below the breaker low; killzone ends.

**What it's used for:** A reversal entry that waits for the reversal to be "proven" by the MSS before entering on a pullback.

**How to use it:** From 23.25: breaker $3,593.60–$3,597.40 (body top $3,597.00); L2 $3,581.80. Buy $3,597.00; tight stop $3,593.00 → risk $4.00 → $66.50 ÷ 4.00 = 16.6 → **16 oz**; target BSL $3,610.00 → **3.25R**. With the wide stop ($3,581.30) risk is $15.70 → 4 oz and the same target is only 0.83R — the model's R:R depends heavily on the stop choice.

**Why it's good:** Requires a sweep *and* a structure break before entry: fewer, more specific trades.

**Why it's bad / risks:** The tight version gets stopped by normal retests; the wide version has poor R. Rare setups → long test periods needed.

**Expert notes:** Compare the breaker model with a plain "MSS then buy the first pullback to the broken swing level (H1)" rule. If they perform the same, the block definition adds nothing.

**Scorecard:** Evidence **C/unknown**. Cost sensitivity **High** (tight version). Suits: intraday traders comfortable with limit orders.

**Related:** → 23.25 Breakers · → 23.48 Unicorn · → 23.26 Mitigation blocks

---

## 23.55 — FVG continuation

**Level:** 🔵 Beginner

**What it is:** In an established trend, buy (sell) the **first retracement into the FVG** created by the leg that broke structure, expecting continuation to the next liquidity.

**Rulebook (long):**
1. **Context:** bullish BOS with displacement on the setup timeframe (15m default) (→ 23.8, 23.11); HTF bias bullish.
2. **FVG:** the bullish FVG inside the breaking leg (if several, the lowest or the one nearest the leg's 50% — parameter).
3. **Entry:** limit at the FVG top (default) or CE.
4. **Stop:** below FVG candle 1's low + buffer.
5. **Target:** the leg's high (retest, T1) and the next BSL above or a −0.27 extension of the leg (T2).
6. **Cancel:** price makes a new high before fill (move on to the next FVG/leg); a body close below the FVG bottom; end of session.

**What it's used for:** The simplest trend-pullback entry in ICT/SMC; good first model to code.

**How to use it:**
1. 15m leg from $3,584.00 to $3,612.00 breaks the prior high $3,604.50; it leaves a bullish FVG $3,595.60–$3,598.90 (candle 1 low $3,592.70).
2. Buy $3,598.90; stop $3,592.20 (candle 1 low − $0.50) → risk $6.70 → **9 oz**.
3. T1 $3,611.60 (just under the high) → $12.70 ≈ 1.9R; T2 = 3,612 + 0.27 × 28 = $3,619.56 → ≈ 3.1R.

**Why it's good:** Codeable with only two concepts (BOS and FVG); aligns with trend, which has the strongest evidence among technical ideas at longer horizons (→ 10.8).

**Why it's bad / risks:** Trend evidence is mainly weekly-to-monthly, not intraday. FVG retests in trends are common and so are the ones that fail.

**Expert notes:** This is your best baseline for every other ICT model: if adding sweeps, OBs, killzones, SMT, etc. doesn't beat plain FVG continuation after costs, those extras are cosmetic.

**Scorecard:** Evidence **C** (gap-edge entries tested near random in the ForexTester study, → 23.77). Cost sensitivity **High**. Suits: beginners learning to code and test.

**Related:** → 23.18 FVGs · → 23.8 BOS · → 23.76 Backtesting properly

---

## 23.56 — MSS + FVG entry (the core trigger)

**Level:** 🟡 Intermediate

**What it is:** The low-timeframe trigger used inside most ICT models (2022, Silver Bullet, London raid, NY reversal, Judas swing): **after a liquidity sweep, wait for a market structure shift with displacement, then enter in the FVG the displacement left.**

**Rulebook (bearish):**
1. **Sweep:** price takes a defined BSL level (→ 23.16).
2. **MSS:** within K candles (parameter, e.g. 10 on 1m–5m) a candle closes below the most recent confirmed swing low (→ 23.10).
3. **FVG selection:** the bearish FVG formed within the leg from the sweep high to the MSS candle (default: the one nearest the broken swing; alternatives: the first one, the largest — parameter).
4. **Entry:** limit sell at the FVG's near edge (bottom for a bearish FVG) or CE.
5. **Stop:** above the sweep high + buffer (default) or above FVG candle 1's high.
6. **Target:** from the model using it (session low, PDL, DOL).
7. **Cancel:** target reached before fill; a close above the FVG top before fill; X candles pass without fill (parameter, e.g. 20).

**What it's used for:** Precise timing once a context (sweep at a level, in a killzone) is present.

**How to use it:** From 23.10: sweep high $3,605.10; MSS candle closes $3,598.80 below $3,599.60; bearish FVG $3,600.10–$3,601.70. Sell limit $3,600.10; stop $3,605.50 → risk $5.40 → **12 oz**. Target PDL $3,589.70 (buy back $3,590.10) → $10.00 ≈ 1.85R.

**Why it's good:** Turns a vague "reversal" into a sequence of checkable events.

**Why it's bad / risks:** The FVG often sits close to the broken swing, so the stop above the sweep high can be far from entry (poor R), while a tighter stop above the FVG gets hit by noise.

**Expert notes:** Record the time between sweep, MSS and fill; long delays usually mean the context has changed. In tests, check how many fills happen *after* the target has been approached (missed trades can bias results if you only count fills).

**Scorecard:** Evidence **C**. Cost sensitivity **High**. Suits: screen-based intraday traders.

**Related:** → 23.10 MSS · → 23.18 FVGs · → 23.16 Sweeps · → 23.69 Stop placement

---

## 23.57 — Power of Three day model

**Level:** 🟠 Advanced

**What it is:** A whole-day version of Power of Three (→ 23.38): set the daily bias, let the manipulation leg form against it around the midnight open, enter after it fails, and **hold for the distribution leg into the New York session**, rather than taking a quick session target.

**Rulebook (bullish day):**
1. **Bias** (→ 23.37) and **DOL** (PDH, PWH, or +2 to +4 SD of the Asian range/CBDR).
2. **Manipulation:** between 05:00 and 10:00 UK, price trades below the midnight open and sweeps an SSL.
3. **Entry:** bullish MSS + FVG on 5m/15m (→ 23.56), entry price below the midnight open.
4. **Stop:** below the manipulation low + buffer; after the NY AM session opens, trail under each new 15m swing low (parameter).
5. **Target:** DOL; if not reached, exit at a time stop (e.g. 20:00 UK, before late-US thin liquidity — parameter).
6. **Abort:** close below the manipulation low; or a 1H close back below the midnight open after 13:30 UK.

**What it's used for:** Capturing the "big" day move rather than a session scalp; fewer trades, larger R.

**How to use it:** Midnight open $3,598.40; manipulation low $3,590.80; entry $3,597.10; stop $3,590.30 (risk $6.80, 9 oz). DOL = PDH $3,621.30 (3.6R); stretch = Asian range +2 SD: Asian $3,592.10–$3,604.60 (R = $12.50) → $3,604.60 + 25.00 = $3,629.60 (≈ 4.8R). Exit 20:00 UK if neither hit.

**Why it's good:** Large R per trade reduces the share of costs; one decision per day.

**Why it's bad / risks:** Exposure through 13:30 data and 14:30 equity open; a single data surprise can override the bias. Holding all day means bigger adverse swings than intraday stop-outs suggest.

**Expert notes:** Decide in advance whether to hold through scheduled news; test both versions. This model is essentially "trend-day capture with an opening-reversal entry", similar in spirit to Crabel's and Williams' open-based day-trade work.

**Scorecard:** Evidence **C**. Cost sensitivity **Medium**. Suits: traders who can monitor London and NY.

**Related:** → 23.38 Power of Three · → 23.52 Judas swing model · → 23.67 News vs killzones

---

## 23.58 — Weekly profile trades

**Level:** 🟠 Advanced

**What it is:** Swing trades (1–4 days) built on ICT's weekly templates (→ 23.39). The most traded one is the **"Classic Tuesday low (high) of the week"**: with a bullish weekly bias, look for Monday/Tuesday to sweep a nearby low, then buy for a move to the weekly DOL by Thursday/Friday.

**Rulebook (Classic Tuesday low):**
1. **Weekly bias & DOL:** from weekly/daily structure (e.g. PWH or an untaken weekly high).
2. **Setup:** on Monday or Tuesday (Tuesday London default), price sweeps Monday's low or a nearby daily SSL.
3. **Trigger:** 1H (or 15m) MSS + FVG in the bullish direction.
4. **Entry:** limit at the FVG.
5. **Stop:** below the sweep low + buffer.
6. **Target:** weekly DOL; partial at Monday's high/PDH (parameter).
7. **Time stop:** exit Friday by 16:00 UK; no holding over the weekend (→ 8.13).
8. **No-trade:** weeks with FOMC on Wednesday or NFP on Friday may follow other profiles; decide in advance whether to trade them.

**What it's used for:** A slower ICT style for people who can't watch every killzone.

**How to use it:** Weekly DOL: PWH $3,672.00. Monday range $3,588.00–$3,606.00. Tuesday 08:40 UK: sweep to $3,583.20; 1H MSS above $3,598.00 leaves FVG $3,593.80–$3,596.40. Buy $3,596.40; stop $3,582.40 → risk $14.00 → **4 oz**; target $3,671.50 → $75.10 ≈ **5.4R**; partial at Monday's high $3,606.00 (≈ 0.7R — too small; use PDH if further — parameter).

**Why it's good:** Large R, few trades, overnight holding costs small for a few days (→ 4.14).

**Why it's bad / risks:** Real-time profile identification is the problem: on Tuesday you don't know whether it's a Tuesday-low week or a Wednesday-low or a seek-and-destroy week. Overnight and gap risk apply.

**Expert notes:** Before trading any profile, measure the weekday-of-weekly-low distribution against the random-walk baseline (U-shaped, → 23.39). If gold shows no excess over baseline, the profiles are labels, not predictions.

**Scorecard:** Evidence **C/unknown**. Cost sensitivity **Low–Medium**. Suits: part-time swing traders.

**Related:** → 23.39 Weekly profiles · → 12.16 Gap & weekend risk · → 23.37 Daily bias

---

## 23.59 — SMT-confirmed reversals

**Level:** 🟠 Advanced

**What it is:** Any reversal model (London raid, NY reversal, 2022 model) with an **added SMT divergence condition** (→ 23.40): at the sweep, a correlated market fails to confirm.

**Rulebook (bullish, gold vs silver):**
1. **Level:** a session low/PDL/EQL in gold.
2. **Sweep:** gold trades below it (lower low).
3. **SMT:** silver's matching swing low (within ±2 candles on the same timeframe and clock) is **higher** than its previous corresponding low.
4. **Trigger & entry:** gold bullish MSS + FVG (→ 23.56).
5. **Stop, target, time:** as in the underlying model.
6. **Correlation filter (parameter):** only use SMT when the rolling 20-day correlation of 5m returns between gold and silver is above a threshold (e.g. 0.6).

**What it's used for:** Filtering reversal trades to those where the "breadth" doesn't confirm the breakout.

**How to use it:** Gold sweeps the London low $3,596.40 to $3,595.10; silver's prior low was $41.80, and its new low at the same time is $41.86 (higher low) → bullish SMT. Gold MSS above $3,599.30 leaves FVG $3,597.90–$3,598.80 → buy $3,598.80, stop $3,594.60 (risk $4.20 → 15 oz), target the NY session high $3,612.00 (≈ 3.1R).

**Why it's good:** Adds information from another market rather than re-reading the same chart.

**Why it's bad / risks:** Silver's noise and its own drivers (industrial demand → 14.3) produce many meaningless divergences; spot silver feeds can lag gold's by seconds.

**Expert notes:** The proper test is paired: run the underlying model, then the same model with the SMT filter, on identical days. A filter that improves win rate but removes the best trades can lower total expectancy.

**Scorecard:** Evidence **C/unknown**. Cost sensitivity **High**. Suits: traders able to watch two charts.

**Related:** → 23.40 SMT divergence · → 14.28 Measuring correlation · → 23.51 NY reversal

---

## 23.60 — London breakout (first-hour range)

**Level:** 🔵 Beginner

**What it is:** A classic, non-ICT intraday setup: mark the **first hour of London** (07:00–08:00 UK) and trade a break of that range after 08:00, betting that the London session's early direction continues.

**Rulebook:**
1. **Range:** high/low of 07:00–08:00 UK (parameter: 07:00–07:30, or the 00:00–07:00 pre-London range → 10.15).
2. **Orders:** at 08:00, buy-stop at high + buffer and sell-stop at low − buffer (OCO, → 8.19); buffer = 0.1 × range or $0.30 (parameter).
3. **Stop:** range midpoint (default) or the opposite side.
4. **Target:** 2R (default) or 1.5–2 × range; or time exit 12:00 UK.
5. **Filters:** skip if the range is > 1.5 × its 20-day median (already expanded) or < 0.5 × (dead day) — parameters set in advance; skip UK/US holidays (→ 8.14).
6. **Cancel:** unfilled orders at 10:30 UK (LBMA AM auction, → 8.8).

**What it's used for:** A simple benchmark for London-session trading, and the natural opposite of the ICT London raid (→ 23.50).

**How to use it:** Range $3,598.20–$3,606.60 ($8.40, midpoint $3,602.40). Buy-stop $3,607.00 fills at 08:22; stop $3,602.40 → risk $4.60 → 14 oz; target 2R = $3,616.20. Exit at 12:00 UK if neither hit.

**Why it's good:** Unambiguous, quick to backtest, suits UK mornings.

**Why it's bad / risks:** False breaks at the London open are common (the very thing ICT trades against); stop entries suffer slippage when volatility jumps.

**Expert notes:** Run this and the London raid on the same days and levels. Their results are informative together: if the breakout loses, the raid isn't automatically a winner, because both pay costs.

**Scorecard:** Evidence **C**. Cost sensitivity **High**. Suits: UK morning traders; good for automation (→ 19).

**Related:** → 10.15 Asian range breakout · → 10.16 London open · → 23.50 London raid · → 7.27 False breakouts

---

## 23.61 — Asian-range breakout vs Asian-range raid

**Level:** 🟡 Intermediate

**What it is:** The same level, two opposite bets:
- **Breakout (→ 10.15):** price leaves the Asian range in London and keeps going; buy-stop above / sell-stop below.
- **Raid (ICT, → 23.50):** price pokes out of the range, fails, and reverses; fade after the sweep.

**Rulebook for a fair head-to-head test:**
1. **Same range definition** for both (choose one: ICT's 01:00–05:00 UK, or 00:00–07:00 UK).
2. **Same window** (07:00–10:00 UK for the event; exits by 12:00 UK).
3. **Same risk unit** (stop = 0.5 × range, or the sweep extreme ± buffer), same costs (spread by hour + slippage on stop orders, → 23.66).
4. **Classify every day:** no break; break-and-hold (close outside on 15m and no return within 60 minutes); break-and-fail (return inside within 60 minutes).
5. Measure both strategies' expectancy, and the frequency of each day type, by year.

**What it's used for:** Deciding with data whether gold's London session (in your era) has been more "breakout" or more "fake-out" — and whether either is tradable after costs.

**How to use it:** Example decision table to fill from your test: "2019–2022: break-and-hold __%, fail __%; breakout net __R/trade; raid net __R/trade. 2023–2026: …" If neither is positive after costs out of sample, drop both.

**Why it's good:** Forces you to test the opposite of your favourite idea, which is the fastest way to find out whether you have an edge or a story.

**Why it's bad / risks:** Classification depends on the 60-minute and close rules (parameters); keep them fixed.

**Expert notes:** Regime matters: high-volatility trend years (2025–26 → 15.23) may favour breakouts; quiet range years may favour fades. A strategy that only works in one regime needs a regime filter that is itself tested (→ 11.26).

**Scorecard:** Evidence **C** for both. Cost sensitivity **High**.

**Related:** → 10.15 Asian range breakout · → 23.50 London raid · → 11.26 Regime analysis

---

## 23.62 — Opening-range breakout on gold

**Level:** 🔵 Beginner

**What it is:** Trade a break of the first N minutes after a session open (→ 10.18). For gold the candidate opens are 08:00 UK (London), 13:20 UK (COMEX day session), 13:30 UK (US data) and 14:30 UK (US equities). ICT traders would instead look for a raid of the opening range and an MSS; ORB is the classic alternative.

**Rulebook (14:30 version):**
1. **Range:** 14:30–14:45 UK high/low (parameter: 5, 15, 30 minutes).
2. **Orders:** OCO stop orders beyond the range + $0.30 (parameter), valid until 16:00 UK.
3. **Stop:** range midpoint.
4. **Exit:** 20:00 UK close, or a trail under/over 15m swings, or 2R (parameters — choose one).
5. **Filters:** skip FOMC days; skip when the 13:30 data candle exceeded 2 × the 20-day average 13:30 range (news already priced; parameter).

**What it's used for:** A benchmark US-session model.

**How to use it:** Range $3,601.00–$3,612.00 ($11; midpoint $3,606.50). Sell-stop $3,600.70 fills at 15:02; stop $3,606.50 → risk $5.80 → 11 oz. If gold trends to $3,584 by 20:00: profit 11 × $16.70 = **$183.70** ≈ 2.9R, less costs ≈ 11 × $0.40 = $4.40.

**Why it's good:** Simple, objective, easy to automate; practitioner papers report positive ORB results on US equity index products (not gold).

**Why it's bad / risks:** Low win rate, dependent on occasional trend days; the 13:30 news makes the 13:30 ORB a different beast (gaps, slippage).

**Expert notes:** Don't optimise the range length and exit time together on the same data; with four opens × three lengths × three exits you have 36 variants — correct for multiple testing (→ 11.11).

**Scorecard:** Evidence **C** for gold. Cost sensitivity **High**. Suits: automation.

**Related:** → 10.18 ORB · → 10.17 New York open · → 11.11 Multiple testing

---

## 23.63 — VWAP reversion

**Level:** 🟡 Intermediate

**What it is:** **VWAP** (volume-weighted average price, → 7.17) anchored to a session open is a common intraday "fair value" reference. A reversion setup fades large deviations from VWAP on non-trend days, targeting a return to VWAP. ICT doesn't use VWAP; it's included as the standard mean-reversion comparison.

**Rulebook:**
1. **VWAP:** anchored at 13:30 UK (or 07:00 UK — parameter); bands at ±2 standard deviations of price around VWAP. Use **futures volume** (GC/MGC) if possible; spot CFD "volume" is tick count (→ 7.18), which makes a tick-weighted proxy.
2. **Day filter:** trade only when price is inside yesterday's range and no tier-1 news is due in the next 60 minutes (parameters); skip days where the first hour range > 1.5 × its 20-day median (trend-day risk).
3. **Entry:** after a 5m candle closes back inside the band, having closed outside it; enter at that close.
4. **Stop:** beyond the extreme of the excursion + buffer.
5. **Target:** VWAP (re-computed live); time stop 2 hours.

**What it's used for:** A range-day counterpart to breakout and ICT reversal models.

**How to use it:** VWAP $3,604.00; upper band $3,615.50. Price spikes to $3,618.30, then a 5m candle closes $3,614.80 (back inside). Sell $3,614.80; stop $3,619.00 → risk $4.20 → 15 oz; target VWAP area $3,604.40 → $10.40 ≈ 2.5R (VWAP will drift while you're in the trade).

**Why it's good:** Intraday mean reversion around a central value is a plausible effect in range-bound conditions; well-defined.

**Why it's bad / risks:** On trend days (often data days) price walks the band and reversion traders get run over. Tick-volume VWAP on CFDs differs from the futures VWAP institutions watch.

**Expert notes:** Mean-reversion and trend-following intraday rules tend to win in different regimes; a day-type filter is critical and must be decided with information available at entry time (→ 11.8).

**Scorecard:** Evidence **C** for gold. Cost sensitivity **High**. Suits: patient range traders.

**Related:** → 7.17 VWAP · → 10.13 Mean reversion · → 10.14 Range trading

---

## 23.64 — Previous-day high/low sweep-and-reverse

**Level:** 🟡 Intermediate

**What it is:** Price trades through **yesterday's high (PDH) or low (PDL)**, fails to hold, and reverses back into yesterday's range. It's ICT's "turtle soup" at the daily level and close to **Larry Williams' "Oops!"** pattern (an open beyond the prior day's range followed by a trade back through the prior high/low).

**Rulebook (bearish at PDH):**
1. **Level:** PDH (day defined 17:00–17:00 NY = 22:00–22:00 UK, → 23.14).
2. **Time:** London or NY AM killzone (parameter).
3. **Sweep:** high > PDH + $0.30 (parameter) and a 15m close back below PDH (→ 23.16).
4. **Entry (choose one):** (a) sell at the 15m close back inside; or (b) MSS + FVG on 5m (→ 23.56).
5. **Stop:** above the sweep high + buffer.
6. **Targets:** T1 yesterday's midpoint; T2 PDL.
7. **Cancel/time:** no entry after the killzone; close by 20:00 UK.
8. **Filter (parameter):** only when the daily bias isn't strongly bullish (e.g. yesterday didn't close above the day-before's high).

**What it's used for:** A daily-level false-break fade with an obvious, widely watched level.

**How to use it:** PDH $3,621.30, PDL $3,589.70 (midpoint $3,605.50). NY AM: price trades to $3,623.90; 15m closes $3,619.80. Sell $3,619.80; stop $3,624.60 → risk $4.80 → 13 oz. T1 $3,605.50 → $14.30 ≈ 3.0R; T2 $3,590.10 → ≈ 6.2R.

**Why it's good:** One of the most objective ICT-style setups; directly testable against its breakout opposite.

**Why it's bad / risks:** On trend days, PDH breaks hold and the fade is stopped; news days create "sweeps" that are just spikes.

**Expert notes:** Classic false-breakout research has mixed results (→ 7.27). Measure the base rate: in what share of days does gold trade above PDH and then close below it? Then whether *entering* on the close back inside makes money after costs — the base rate alone isn't an edge.

**Scorecard:** Evidence **C**. Cost sensitivity **Medium–High**. Suits: intraday traders with London or NY availability.

**Related:** → 7.9 Previous day highs & lows · → 23.53 Turtle Soup · → 23.16 Sweeps · → 7.27 False breakouts

---

## 23.65 — Gold through an ICT lens: session behaviour & typical ranges

**Level:** 🟡 Intermediate

**What it is:** How each ICT time block typically maps onto XAU/USD's real day (UK time, normal weeks; → 8.2–8.7 for the microstructure detail):
- **Asian (01:00–05:00 UK, ICT definition):** usually the smallest ranges of the trading day outside the 22:00–23:00 break; Chinese and other Asian demand can still drive trends (SGE/SHFE sessions, → 8.4). ICT treats it as range-building (accumulation).
- **London (07:00–10:00 UK):** volatility steps up; Asian-range raids and London breakouts both happen; LBMA AM auction at 10:30.
- **NY AM (12:00–16:00 UK incl. data at 13:30 and equities at 14:30):** typically the largest moves of the day, with US data, real yields and the dollar dominating (→ 05). Most of gold's daily range is often set in London and NY AM.
- **London close (15:00–17:00 UK):** LBMA PM auction at 15:00; European desks closing; ICT expects retracements of the day's move.
- **NY PM (18:30–21:00 UK):** COMEX settlement 18:30; FOMC 19:00 on meeting days; otherwise fading liquidity.
- **Rollover (22:00–23:00 UK):** CME break, CFD rollover, widest spreads; avoid.

**What it's used for:** Choosing which models to run when, and setting realistic stop and target sizes per window.

**How to use it:**
1. **Measure your own ranges** (don't rely on anyone's numbers, including these): with a year or more of 1m/5m data, compute the median and 90th-percentile high–low range of each killzone and each hour (→ 8.7, 23.74).
2. Express stops and targets in units of that window's median range: e.g. "stop = 0.4 × London killzone median range".
3. Order of magnitude (illustrative ⏳): at ~$3,500–3,650 gold in late 2026, a quiet killzone may span only $5–10 while a data-driven NY AM window can span $30–60 or far more; around the January 2026 crash, single days moved hundreds of dollars (→ 15.23). Re-measure after every volatility regime change.

**Why it's good:** Volatility-by-time is one of the most reliable patterns in markets (→ 8.7), so scaling your stops to it is sound.

**Why it's bad / risks:** Averages hide news days; a "typical" NY AM range is a poor guide on CPI day.

**Expert notes:** The ICT story attributes these session patterns to an algorithm; the mainstream explanation is simply who is trading when and when news is released. Both "predict" the same volatility pattern; neither tells you direction.

**Related:** → 8.2 The 24-hour cycle · → 8.7 Volatility by hour · → 23.33 Killzones · → 23.66 Spreads by killzone

---

## 23.66 — Spreads & costs at each killzone

**Level:** 🔵 Beginner

**What it is:** Your cost per trade changes through the day. ICT models use tight stops ($2–7 on gold is common), so the spread can be a large fraction of risk. Illustrative retail CFD spreads (they vary by broker and day; record your own ⏳; see 8.15 and 4.12):

| Window (UK) | Typical conditions | Illustrative XAU/USD spread |
|---|---|---|
| Asian killzone 01:00–05:00 | thinner liquidity | ~$0.30–0.50 |
| London open 07:00–07:10 | widening in first minutes | ~$0.40–0.80 briefly |
| London killzone after ~07:10 | deep liquidity | ~$0.20–0.35 |
| NY AM, 13:29–13:32 on data days | spikes, gaps | ~$1–3+ for seconds |
| NY AM/London close otherwise | tightest of the day | ~$0.20–0.30 |
| NY PM 18:30–21:00 | fading | ~$0.25–0.45 |
| 22:00–23:00 rollover | CME break, rollover | ~$1–3+ |

**What it's used for:** Knowing what each setup really costs and which windows are uneconomic for your stop size.

**How to use it:**
1. **Cost in R:** cost per round trip ÷ stop distance. Example: spread $0.30 + slippage $0.10 = $0.40; on a $4.00 stop that's **0.10R** per trade.
2. **Break-even win rate with costs:** for a target of T R and cost c R, break-even p solves p × (T − c) = (1 − p) × (1 + c). With T = 2, c = 0.1: p × 1.9 = (1 − p) × 1.1, so 3.0p = 1.1 and **p ≈ 36.7%** (versus 33.3% with no costs).
3. Measure your **actual** fills: compare the intended price with the fill on every trade (→ 4.19).
4. Prefer limit entries (no slippage on entry; you may still pay the spread) but remember limit-order fills in backtests are optimistic (→ 23.76).

**Why it's good:** Turns "spreads are small" into numbers that change decisions, e.g. not trading a $2 stop at 07:02.

**Why it's bad / risks:** Advertised "from" spreads understate real costs; stops slip more than entries.

**Expert notes:** A model that averages +0.1R gross per trade is wiped out by 0.1R costs. Many ICT backtests on YouTube ignore spread entirely; the MQL5 gold test (→ 23.77) included real spread, slippage and swap and found no edge.

**Related:** → 8.15 Spreads by time · → 4.12 Spreads by session & news · → 4.32 How costs kill short-term strategies · → 10.28 Scalping

---

## 23.67 — News: CPI, NFP & FOMC vs the killzones

**Level:** 🔵 Beginner

**What it is:** Gold's scheduled news falls inside ICT windows (UK time, normal weeks; one hour earlier in mismatch weeks, → 6.6):
- **13:30 UK (08:30 NY):** CPI, PPI, NFP/jobs report, retail sales, GDP, jobless claims, PCE (→ 6.7–6.14) — inside the **NY AM killzone**.
- **15:00 UK (10:00 NY):** ISM, JOLTS, consumer sentiment, new home sales — inside the **AM Silver Bullet window** and the same minute as the **LBMA PM auction**.
- **19:00 UK (14:00 NY) FOMC statement, 19:30 press conference** (→ 6.17–6.19) — inside the **PM Silver Bullet** window and the CBDR.
- **Fed speakers, Treasury auctions** (18:00 UK typical for US auctions, → 6.26), and unscheduled geopolitical headlines (→ 6.28).

**What it's used for:** Deciding when a model is "off", and avoiding trades whose stops sit inside the news spike range.

**How to use it (example rules; write your own and test them):**
1. **No new entries 13:25–13:40 UK on tier-1 data days**; flat or stop at break-even before 13:30 if already in a trade (parameter).
2. On tier-1 days, the NY AM models start after the first 15m candle post-release has closed (13:45).
3. **FOMC days:** no PM Silver Bullet; reduce size or stand aside from 18:45 to 20:00 UK.
4. **NFP Fridays:** treat the week's Friday as a separate category in your stats.
5. Many prop firms ban trading within a few minutes of red-folder news (→ 23.80); follow their exact rule.

**Why it's good:** News spikes create the largest slippage and the most "sweeps" that aren't sweeps.

**Why it's bad / risks:** Excluding news days after seeing they lost is hindsight; decide in advance.

**Expert notes:** ICT's own teaching often suggests letting the 08:30 NY release create the liquidity and then trading the 10:00 NY Silver Bullet; that's consistent with the volatility-after-news pattern, but it doesn't make direction predictable. Evidence on fading or following gold's data spikes is covered in 6.33–6.34.

**Related:** → 06 Economic calendar · → 6.6 DST mismatch weeks · → 20.20 Event-day SOP · → 23.46 Silver Bullet on gold

---

## 23.68 — Instruments: CFD, spread bet, MGC/GC futures

**Level:** 🔵 Beginner

**What it is:** Ways a UK trader can execute ICT intraday gold trades (full detail → 03, 04):
- **Spot gold CFD (XAU/USD):** what most ICT/prop traders use. Sized in ounces/lots (1 lot usually 100 oz; check). Retail leverage capped at 20:1 for gold (→ 4.8). Profits generally within CGT (→ 17.9).
- **Spread bet:** £ per point; the "point" definition varies by broker (check, → 12.8). Profits usually free of UK tax for non-professional traders (→ 17.7). Same broker-quoted price as CFDs.
- **COMEX futures:** **GC** 100 oz ($0.10 tick = $10), **MGC** 10 oz ($0.10 tick = $1, i.e. $10 per $1 move), **1OZ** 1 oz ($0.25 tick) (→ 2.12–2.13). Central order book, real traded volume, exchange fees/data fees, and US-style futures prop firms.

**What it's used for:** Choosing a venue that fits your stop size and account size, and making sure your chart matches your execution.

**How to use it:**
1. **Chart what you trade.** Futures prices include a carry premium over spot (several dollars or more, varying with rates and time to expiry, → 3.19); an FVG on GC is at a different price from the same FVG on spot.
2. **Size granularity:** with a $66.50 risk and a $4.10 stop, CFDs allow 16 oz; MGC allows 1 contract (= $41 risk) or 2 ($82 — too much). Small accounts need CFDs, spread bets or 1OZ for fine sizing.
3. **Session differences:** futures stop 17:00–18:00 NY daily; CFD feeds stop about then too, but opening quotes differ — NDOG/NWOG levels differ by venue (→ 23.29).
4. **Costs:** compare spread + commission per oz at your trading times (→ 4.31).

**Why it's good:** Futures give transparent prices and real volume; spread bets give tax efficiency; CFDs give fine sizing.

**Why it's bad / risks:** CFD/spread bet prices are the broker's quotes (with B-book conflicts, → 8.24); futures have roll dates and gaps in continuous data (→ 11.5).

**Expert notes:** If you backtest on futures and trade CFDs (or vice versa), re-check the model on the execution feed; FVG and sweep events can differ between feeds, especially on 1m charts.

**Related:** → 3.27 CFD vs spread bet vs futures · → 2.13 MGC & 1OZ · → 12.7–12.9 Sizing CFDs, spread bets & futures · → 17.7 Spread betting tax

---

## 23.69 — Stop placement for ICT entries

**Level:** 🟡 Intermediate

**What it is:** Where to put the protective stop in ICT models, and how to make it robust to spread and noise. Standard choices (most to least conservative):
1. **Beyond the sweep extreme** (the Judas/raid high or low).
2. **Beyond the PD array** (below an OB's low, below FVG candle 1's low).
3. **Beyond the mean threshold/CE** (tightest; treats a close beyond 50% as failure).

**Rules that apply to all:**
- **Buffer:** add at least the typical spread + a noise allowance, e.g. buffer = spread + 0.1 × ATR(14) of the entry timeframe (parameter).
- **Which side fills:** long stops (sell orders) trigger on the **bid**; short stops (buy orders) trigger on the **ask**, so for shorts add the spread to the level you see on a bid chart (→ 8.15).
- **Avoid obvious levels:** don't place the stop exactly at a round number or just beyond an equal high/low where everyone else's stop sits (→ 8.22).
- **Minimum stop:** reject setups where the stop < k × spread (e.g. k = 10 → at $0.30 spread, minimum stop $3.00; parameter), because costs dominate.
- **Maximum stop:** reject setups where the stop > m × the window's median range (e.g. 0.6), because the target becomes unrealistic.

**What it's used for:** Making losses small *and* real; avoiding being stopped by spread.

**How to use it:** Short from an FVG at $3,600.20; sweep high $3,603.90 (bid chart); spread $0.30; 1m ATR $0.80 → buffer = 0.30 + 0.08 = $0.38 → stop at $3,603.90 + 0.38 ≈ **$3,604.30** (as used in 23.45). Risk $4.10; spread is 0.07R.

**Why it's good:** Systematic buffers avoid the classic "stopped by a few cents, then price went to target" outcome.

**Why it's bad / risks:** Wider stops mean smaller positions and lower R multiples; no stop survives news gaps or weekend gaps (→ 12.15–12.16).

**Expert notes:** Test stop placement as a parameter (sweep, PD array, CE) and judge by **expectancy per trade after costs**, not win rate. Tighter stops nearly always lower win rate; whether they raise expectancy is empirical.

**Related:** → 12.10 Where to put the stop · → 12.11 ATR stops · → 8.22 Stop runs · → 23.70 R multiples

---

## 23.70 — R multiples, partials, break-even & targets

**Level:** 🟡 Intermediate

**What it is:**
- **R** = the money you lose if the stop is hit (→ 12.3). A trade that makes 3 × that amount is +3R.
- **Partials:** closing part of the position at an earlier target (e.g. 50% at 1R or at the first liquidity level).
- **Break-even (BE):** moving the stop to the entry price after a trigger (e.g. +1R or T1 hit).
- **Targets in ICT:** opposing liquidity (session high/low, PDH/PDL, EQH/EQL), unfilled FVGs, standard-deviation projections, or fixed R.

**What it's used for:** ICT models produce low-to-moderate win rates with large winners, so expectancy depends on how winners are managed.

**How to use it:**
1. **Expectancy (illustrative numbers, not a claim about ICT):** win rate 35%, average winner +3.0R, average loser −1.0R → E = 0.35 × 3.0 − 0.65 × 1.0 = 1.05 − 0.65 = **+0.40R** gross; with 0.12R costs per trade → **+0.28R**. At 30% win rate: 0.90 − 0.70 = +0.20R gross → +0.08R net — the margin is thin.
2. **Partials change the distribution:** 50% at 1R and 50% at 3R gives +2R when both hit, +0.5R if T1 hits then BE stop, and −1R if neither. Your test must simulate the exact rule.
3. **Break-even rules turn some winners into scratches.** Whether that helps is purely empirical; it often lowers expectancy on volatile instruments like gold, because normal retracements hit BE before target.
4. **Set targets slightly before the level** (e.g. $0.30–0.50 before a liquidity pool) so the order fills when price only just reaches it.

**Why it's good:** R thinking makes trades comparable across stop sizes and windows.

**Why it's bad / risks:** Showcasing "1:10 RR" trades hides the win rate; a 10R target that's hit 5% of the time is −0.45R per trade before costs (0.05 × 10 − 0.95 × 1).

**Expert notes:** Always report expectancy **and** its uncertainty (t-stat, → 11.24). ICT trade screenshots typically show high R multiples without the full sequence of trades.

**Related:** → 12.3 R · → 12.24 Reward-to-risk & expectancy · → 12.26 Scaling in & out · → 11.23 Trade metrics

---

## 23.71 — Trade management & when to abandon a trade

**Level:** 🟡 Intermediate

**What it is:** Rules for what to do between entry and exit, decided in advance:
- **Invalidation exit:** close if a body closes beyond the PD array's far side (or beyond CE/MT, if that's your rule) before +1R.
- **Time stop:** close at the end of the killzone/session if neither target nor stop is hit (e.g. London trades by 12:00 UK, NY AM trades by 17:00 UK).
- **News exit:** flat (or stop at BE) before a tier-1 release you weren't planning to hold through (→ 23.67).
- **Opposite signal:** close if an opposite MSS forms on the entry timeframe (parameter; test it).
- **Daily limits:** stop for the day after 2 losses or −2R (parameter, → 12.20); one re-entry per setup maximum.

**What it's used for:** Removing in-trade improvisation, the main source of inconsistency in discretionary ICT trading.

**How to use it:**
1. Write the management block for each model (→ 23.73) before the session.
2. Example: London raid short at $3,606.90 (risk $4.60). 09:55 UK: price is at $3,605.20 (+0.37R), neither target nor stop hit. Time stop 10:00 UK → close for +0.37R minus costs. No re-entry after 10:00.
3. Journal any deviation from the rules separately (→ 23.72).

**Why it's good:** Time stops cut exposure to unplanned news and late-session drift; daily limits prevent tilt (→ 13.15).

**Why it's bad / risks:** Every management rule is another parameter; too many make the system fragile.

**Expert notes:** Test management rules on the **same entries** (paired comparison) so differences come from management, not entry selection.

**Related:** → 12.29 Time stops · → 12.20 Loss limits · → 13.14 Revenge trading · → 20.13 In-trade checklist

---

## 23.72 — Journaling ICT trades

**Level:** 🔵 Beginner

**What it is:** A journal that records **the rules, not the story**, so you can later measure which ICT conditions matter. Use a spreadsheet or journal tool (→ 18.27, 20.14).

**Fields to record for every setup (taken or skipped):**
- Date, weekday, model, window (UK and NY time), DST-mismatch week (Y/N), news within ±60 min (Y/N, which).
- Bias and the rule that produced it; DOL level; dealing range; premium/discount position.
- Liquidity level swept (type: Asian/London/PDH/EQH…), sweep size ($), timeframe.
- MSS time; displacement measure (body/ATR); FVG/OB zone, size, entry depth (edge/CE/MT).
- Optional conditions present: SMT (Y/N), OTE overlap (Y/N), inside macro (Y/N), Unicorn (Y/N).
- Entry, stop, target(s), size, risk £/$, spread at entry, slippage.
- Outcome: exit price/reason, R result, **MAE** (maximum adverse excursion) and **MFE** (maximum favourable excursion) in R, time in trade.
- "Mechanical?": would the written rules have taken this trade exactly as taken? (Y/N + note)
- Screenshot **at entry** (before outcome) and at exit.

**What it's used for:** Answering questions like "does SMT improve my results?" or "are my London trades better than NY?" with data.

**How to use it:**
1. Log skipped valid setups too — otherwise you can't tell whether skipping helps.
2. Review weekly: R by model, window, condition (→ 20.15).
3. After 100+ trades, compute expectancy and its t-stat per subgroup (→ 11.24), but beware many subgroups = multiple testing (→ 11.11).

**Why it's good:** It's the only way to discover whether *your* ICT application has an edge, and it exposes hindsight (screenshots taken after the fact always look cleaner).

**Why it's bad / risks:** Time-consuming; tempting to fill fields from memory later (don't).

**Expert notes:** MAE/MFE tell you whether stops are too tight (many winners with MAE near −1R) or targets too greedy (many losers with MFE above +1R).

**Related:** → 20.14 Post-trade journal template · → 13.22 Journaling for psychology · → 18.27 Journaling tools

---

## 23.73 — A full ICT trade-plan template

**Level:** 🟡 Intermediate

**What it is:** A one-page plan you fill in before trading a model. Copy it into your notes (fields in brackets are yours to set).

```
MODEL: [e.g. AM Silver Bullet]            VERSION: [v1.0, date]
INSTRUMENT / FEED: [XAU/USD spread bet, broker X, bid chart]
CLOCK: chart in [NY / UK] time; DST mismatch dates this year: [..]
TIMEFRAMES: bias [D/4H]  structure [15m]  entry [1m]

1. CONTEXT
   Bias rule: [exact rule, e.g. 23.37 rule 1]
   DOL rule: [nearest untaken session high/low/PDH/PDL in bias direction]
   Location filter: [entry must be in discount/premium of (range def.)]
   Day filters: [skip FOMC days, skip if tier-1 news inside window, holidays]

2. TIME
   Setup window: [15:00–16:00 UK]   Entry must fill by: [16:00 UK]
   Time stop: [17:00 UK]

3. SETUP & TRIGGER
   Sweep: [level types; min penetration $; close-back rule; timeframe]
   MSS: [swing N; close rule; K candles]
   Displacement: [body >= x*ATR(14); body/range >= y]
   Array: [first FVG toward DOL; min size $ / x*ATR]

4. ORDERS
   Entry: [limit at near edge / CE]
   Stop: [sweep extreme + (spread + 0.1*ATR)]
   Min/max stop: [>= 10x spread; <= 0.6x window median range]
   Targets: [T1 .. (x%), T2 ..]; target offset [$0.30 before level]
   Cancel if: [DOL hit before fill; close beyond far side; window ends]

5. SIZE & RISK
   Risk per trade: [0.25–0.5% = £..]  Size = risk$ / stop$ (round down)
   Daily stop: [2 losses or -2R]  Weekly stop: [-5R]
   Max trades per window/day: [1 / 2]

6. MANAGEMENT
   Partial: [50% at T1]  BE rule: [none / after T1]
   Invalidation exit: [body close beyond CE before +1R?]
   News rule: [flat before tier-1 release]

7. RECORD
   Journal fields (23.72); screenshot at entry; "mechanical? Y/N"

8. REVIEW / KILL RULES
   Evaluate after [100] trades; stop the model if [net expectancy < 0 after
   100 trades, or drawdown > 10R]; no rule changes mid-sample.
```

**What it's used for:** Pre-commitment (→ 13.21), consistent execution, and a direct bridge to coding a backtest (each line becomes a parameter).

**How to use it:** One plan per model; version it; change rules only between evaluation blocks, never mid-sample.

**Why it's good:** If it's not on the plan, you don't trade it — which is the cure for "seeing" setups everywhere.

**Why it's bad / risks:** A plan doesn't create an edge; it only lets you measure whether you have one.

**Expert notes:** Prop-firm rules (daily loss %, news bans, minimum days) belong in section 5 and 6 if you trade a challenge (→ 23.80).

**Related:** → 20.10 Trade plan template · → 12.35 Risk plan template · → 23.44 How to read the rulebooks

---

## 23.74 — Coding the concepts: pseudocode

**Level:** 🟠 Advanced

**What it is:** Language-neutral pseudocode for the core ICT building blocks, written so that **every signal uses only information available at the time** (→ 23.75). Bars are indexed 0…n−1 in time order; "at bar t" means after bar t has closed.

```
# ---- Time handling ----
ts_utc -> ts_ny = convert(ts_utc, "America/New_York")   # handles DST
in_window(ts_ny, "10:00", "11:00")                      # Silver Bullet AM

# ---- Swing points (fractal order N), confirmed at t = i + N ----
for t in range(2N, n):
    i = t - N
    if high[i] > max(high[i-N:i]) and high[i] > max(high[i+1:t+1]):
        swing_highs.append(price=high[i], bar=i, confirmed_at=t)
    (mirror for lows)

# ---- Structure state machine (close rule) ----
state = None; last_sh = None; last_sl = None; protected_low = None
at bar t:
    update last_sh / last_sl with swings confirmed_at <= t
    if last_sh and close[t] > last_sh.price and not last_sh.broken:
        last_sh.broken = True
        event = "BOS_up" if state == "up" else "CHoCH_up"
        state = "up"; protected_low = lowest swing low between last_sh.bar and t
    (mirror for down)

# ---- FVG (exists at close of bar t, candle 3 = t) ----
if low[t] > high[t-2] and (low[t] - high[t-2]) >= min_gap:
    fvg.append(type="bull", bottom=high[t-2], top=low[t],
               ce=(high[t-2]+low[t])/2, created_at=t, state="open")
(mirror: high[t] < low[t-2] -> bear)

# ---- FVG state updates (from bar created_at+1 onward) ----
for each bull fvg: if low[t] <= top: state="tapped"; if low[t] <= ce: "ce";
                   if close[t] < bottom: state="invalidated"  # -> IFVG candidate

# ---- Sweep of level L (bearish) on this timeframe ----
sweep_bear(t, L) = high[t] > L + min_pen and close[t] < L

# ---- MSS (bearish) after a sweep at bar s ----
L_ref = most recent swing low confirmed_at <= s
for t in s..s+K: if close[t] < L_ref.price: mss_at = t; break
require displacement(leg s..t) and a bear FVG created in s..t

# ---- Displacement ----
displacement(t) = abs(close[t]-open[t]) >= k*ATR14[t-1]
                  and abs(close[t]-open[t]) >= 0.6*(high[t]-low[t])

# ---- Order block (bullish) at BOS/MSS bar t ----
leg_start = protected/origin swing low bar
ob = last bar j in [leg_start, t] with close[j] < open[j] before the up-move
valid only from t onward (not from j!)

# ---- Limit-order fill rule (conservative) ----
long limit at P fills at bar u if low[u] <= P - spread_buffer
if stop and target both inside bar u: assume STOP first (or use 1m/tick data)
```

**What it's used for:** Building backtests (→ 23.76), alerts, or chart indicators you trust because you wrote them.

**How to use it:**
1. Implement in Python/pandas (→ 11.29), MQL5 (→ 19.6) or Pine Script (→ 11.31).
2. Unit-test each function on hand-made bar sequences (e.g. the examples in Part 1) before running on history.
3. Store every detected event (swing, FVG, sweep, MSS) with `created_at` / `confirmed_at` timestamps; build models by joining events, never by reading future bars.

**Why it's good:** Coded definitions end arguments about "what counts" and make honest testing possible.

**Why it's bad / risks:** Small coding choices (≥ vs >, wick vs close, which FVG) change results; document them.

**Expert notes:** Open-source "SMC" libraries and TradingView scripts exist; read their code before trusting them — many mark zones at the past bar where they *began*, which is fine for display but leaks the future in a backtest (→ 23.75).

**Related:** → 11.29 Python & pandas · → 19.6 MQL5 basics · → 23.75 Look-ahead & repainting · → 11.19 Fill assumptions

---

## 23.75 — Look-ahead bias & repainting in ICT tools

**Level:** 🟠 Advanced

**What it is:** **Look-ahead bias** = using information not yet available at decision time (→ 11.8). **Repainting** = an indicator that changes or back-dates its past signals as new bars arrive. ICT concepts are especially exposed because several of them are defined by *later* candles.

**Where it creeps in:**
1. **Swings** need N right-hand candles; a swing high at bar i is only known at bar i+N. Back-dating it to bar i is look-ahead.
2. **ITH/LTH** need the *next* short-term swing to form; confirmation can be many bars later.
3. **Order blocks** are only known once the BOS/MSS happens; an OB drawn back at its candle can't be traded before the break.
4. **FVGs** exist only after candle 3 closes; entering "at the FVG" during candle 3 is look-ahead.
5. **Higher-timeframe data:** requesting the 1H or daily bar inside a 1m backtest can return the *completed* bar's high/low (e.g. TradingView `request.security` with lookahead enabled, or pandas resampling with the wrong label/closed side).
6. **Daily levels:** PDH/PDL must come from the *previous* completed day under your day definition.
7. **Same-bar ambiguity:** if a bar touches both your stop and target, bar data can't tell which came first; assume the worst or use finer data.
8. **Limit fills:** a touch is not a fill; queue position and bid/ask matter (→ 11.19).
9. **Hand-picked screenshots:** the human version of look-ahead (→ 23.78).

**What it's used for:** Making sure a backtest or indicator shows what you could actually have traded.

**How to use it:**
1. Store `confirmed_at` for every object and only allow use when `confirmed_at <= decision bar`.
2. Re-run the backtest bar-by-bar ("event-driven") and compare with the vectorised version; differences flag leaks.
3. Forward-test indicators: record their signals live for two weeks and compare with what the chart shows afterwards. Any difference = repainting.

**Why it's good:** Removing look-ahead is the single biggest step from fantasy results to real ones.

**Why it's bad / risks:** Honest results are usually much worse — which is the point.

**Expert notes:** A suspiciously high win rate (e.g. > 70% with ≥ 2R targets) on an ICT backtest almost always means look-ahead, unrealistic fills, or both.

**Related:** → 11.8 Look-ahead bias · → 11.19 Fill assumptions · → 23.5 Swing points · → 23.74 Pseudocode

---

## 23.76 — Backtesting the models properly

**Level:** 🟠 Advanced

**What it is:** A test design that can actually tell you whether an ICT model has an edge on gold after costs.

**How to use it:**
1. **Data:** at least 1-minute bid **and** ask data (e.g. Dukascopy tick/1m, → 18.10) or futures with real volume; 5+ years covering different regimes (quiet 2017–2019, 2020 Covid, 2022 rate hikes, the 2024–Jan 2026 surge, the 2026 decline → 15). UTC timestamps converted to NY time properly (→ 11.6).
2. **Event study first:** before a full strategy, measure the raw effect. E.g. "after a London sweep of the Asian high that closes back inside, what is the distribution of the move over the next 60 minutes, in ATR units?" Compare with a **control**: the same measurement at random times in the same window, or at matched levels that weren't swept.
3. **Ablations:** full model vs model minus each condition (sweep, bias, killzone, SMT, OB). Conditions must earn their place.
4. **Costs:** spread by time of day from your bid/ask data; slippage on stop orders (e.g. +$0.10–0.30 normal, more around news); commission; financing if held past 22:00 UK.
5. **Fills:** limit orders fill only if price trades through by at least the spread; stop-and-target-in-same-bar → stop first.
6. **Sample size:** with trade results in R having a standard deviation σ ≈ 1.5R (typical for 2–3R targets; measure yours), detecting an expectancy of +0.10R needs n = (2 × 1.5 ÷ 0.10)² = **900 trades** for t = 2 and (3 × 1.5 ÷ 0.10)² = **2,025** for t = 3 (→ 11.24). One trade per day per window ≈ 250 a year, so ~3.6 years per window just for t = 2.
7. **Three-period gate (→ 11.15):** e.g. Train 2015–2020, Check 2021–2023, Final 2024–2026 (run once). Write pass/fail rules first, e.g. "Final: net expectancy > 0.05R, profit factor > 1.1, ≥ 150 trades, max drawdown < 15R".
8. **Multiple testing:** count every variant you try (windows × entry depths × stops × filters); with 100 variants, the best will look good by chance — apply t > 3 or a deflated Sharpe (→ 11.11–11.12).
9. **Robustness:** neighbouring parameters should give similar results (→ 11.27); results shouldn't depend on 5 outlier days (→ 11.25).
10. **Then** paper trade and small live (→ 11.33–11.34, 20.24).

**What it's used for:** Separating a real effect from the many ways ICT backtests flatter themselves.

**Why it's good:** It is the only process that can make any of this section's claims credible.

**Why it's bad / risks:** It takes weeks; most ideas fail; that is normal (→ 22.26).

**Expert notes:** Discretionary ICT traders sometimes argue mechanical tests "miss the context". Fair — so the alternative test is a **forward, timestamped journal** of every discretionary call (screenshots at decision time, → 23.72) for several hundred trades. Either way, the evidence must be recorded before the outcome.

**Related:** → 11.15 Three-period gate · → 11.24 Sample size · → 11.11 Multiple testing · → 23.74 Pseudocode · → 23.77 Evidence

---

## 23.77 — Evidence I: what is actually known

**Level:** 🟠 Advanced

**What it is:** A summary of the evidence on ICT/SMC as of **December 2026 ⏳**, sorted by quality.

1. **Peer-reviewed research:** I found **no peer-reviewed study** that tests ICT or SMC concepts (FVGs, order blocks, breakers, killzone models, Silver Bullet, PO3) as defined by their teachers, on gold or any other market. Related academic work on stop clustering, technical analysis and intraday volatility exists (→ 23.79), but it does not test these specific rules.
2. **Independent, informal tests (not peer-reviewed, but methods described):**
   - **ForexTester blog (Andy Beren, November 2026):** Study 1 on 3,703 EURUSD 1-hour gaps; Study 2 on **260,838 gaps** across EURUSD, GBPUSD, USDJPY, **gold** and a US tech index on 5m, 1h and 4h, described as pre-registered with matched control levels. Findings: 94.9% of EURUSD 1h gaps filled within a month, but a matched **control level was touched more often (86.4%) than gaps (81.9%)**; gaps "rejected" price only slightly more often than controls (60.7% vs 58.6%); a limit entry at the gap edge had a win rate of about 24.6–30.9% at a 1:2 target, **below the 33.3% break-even before costs**; the full SMC chain (sweep + order block + break of structure + gap + higher-timeframe alignment) had **lower** win rates than a plain gap (e.g. 1h: 31.5% vs 34.2%; 4h: 23.0% vs 33.5%); order blocks were present in 78% of gaps and BOS in 88% of chains, so they barely filtered anything. The author's conclusion: no tradable edge. Results were mostly gross of spread.
   - **MQL5 blog (independent developer, XAUUSD H1, January 2022–December 2025, real spread, 5 points slippage per side, swaps):** "as taught" rules (sweep, displacement break, fresh OB touch, FVG entry; ATR stop/target): **1,928 trades, 39.6% winners, net loss, every year negative**; a fuller SMC version (H1 OB aligned with H4 trend, premium/discount filter, M15 confirmation, ≥ 1.5R liquidity target): **123 trades, 30% winners, profit factor 0.99**; without the trend/premium-discount filter the same entries lost more; a machine-learning selector of SMC setups did **no better than random selection**. The author notes this doesn't prove discretionary SMC traders can't profit.
3. **Commercial claims:** broker/vendor blog posts (e.g. claims of FVG "mitigation" rates and order-block "bounce" rates on FX) usually don't publish full methods and come from parties selling services. Treat as marketing.
4. **ICT's own record:** no independently audited, long-term live track record is publicly available; reports about his 2024 Robbins World Cup entry are secondary and unverified (→ 23.2).

**What it's used for:** Setting your prior: the default assumption should be "no edge after costs" until your own properly designed test says otherwise.

**How to use it:**
1. Read both independent write-ups yourself; note their definitions differ from yours, so they're evidence, not proof.
2. Replicate at least one of their tests on your gold data (→ 23.76). If you can't reproduce a positive result for the simplest pieces (FVG, sweep), complex models built on them are unlikely to rescue it.

**Why it's good:** Two independent attempts, with different methods, point the same way — that's informative.

**Why it's bad / risks:** Both are blog-level, recent (2026), limited in period and definitions; absence of evidence isn't proof of absence; specific combinations (time windows + bias rules) may not have been tested.

**Expert notes:** Overall rating for ICT/SMC mechanical models on gold: **Evidence C, leaning D** on the tests available. The burden of proof sits with whoever claims the edge, especially if they're selling something.

**Related:** → 23.78 Unfalsifiability · → 23.79 Older research · → 7.34 Academic evidence on TA · → 22.21 Evidence: other gold patterns

---

## 23.78 — Evidence II: unfalsifiability & hindsight

**Level:** 🟠 Advanced

**What it is:** A claim is **falsifiable** if some observable outcome would prove it wrong. Much ICT/SMC content isn't, because of:
1. **Definitional flexibility:** a dozen PD array types × several timeframes × several entry depths means some array is almost always near price; whichever one held is "the one".
2. **Narrative rescue:** if price runs through an order block, "it was taking liquidity first"; if it reverses, "the order block held". Both outcomes confirm the story.
3. **The "you applied it wrong" defence:** losses are blamed on the student's reading, never on the method.
4. **Hindsight recaps:** most ICT/SMC content explains *completed* charts. Live, timestamped calls recorded *before* the outcome and tallied in full are rare.
5. **Survivorship of screenshots:** winning trades are posted; losing ones aren't (→ 16.7).
6. **The IPDA story:** an unobservable algorithm can explain any path (→ 23.3).

**What it's used for:** Recognising when a claim can't be tested, and reformulating it so it can.

**How to use it:**
1. **Quick experiment:** pick 100 random timestamps in London/NY hours on a 5m gold chart. At each, count PD arrays (FVGs, OBs, breakers on 5m, 15m, 1H) within 0.5 × daily ATR of price. If there is nearly always at least one, then "price reacted from a PD array" is close to guaranteed after the fact.
2. **Reformulate:** "In the London killzone, after a sweep of the Asian high with a 5m close back inside, a short at the first 1m bearish FVG with stop above the sweep and target at the Asian low has positive expectancy after $0.40 costs over 2019–2026." That can be wrong — which makes it useful.
3. **Pre-register:** write your prediction (level, entry, stop, target, time) before the session, timestamped (→ 23.72). Count everything.

**Why it's good:** Turns ideology into hypotheses; protects your money and time.

**Why it's bad / risks:** Some community members treat any critique as "not understanding ICT"; that's social pressure, not evidence.

**Expert notes:** The same critique applies to Elliott wave and Gann (→ 7.30). Hindsight bias and the narrative fallacy are well-documented cognitive effects (→ 13.9); chart "recaps" are almost designed to trigger them.

**Related:** → 13.9 Hindsight bias & narrative fallacy · → 7.30 Subjective methods · → 11.10 Data snooping · → 23.83 Checklist

---

## 23.79 — Evidence III: the older research underneath ICT

**Level:** 🔴 Expert

**What it is:** Several ICT ideas overlap with older, citable work. Knowing it helps you keep the defensible core and test it directly.
- **Stop-loss clustering & cascades (FX):** Carol Osler analysed a bank's FX order book: **Osler (2000, FRBNY *Economic Policy Review*)** found support/resistance levels published by firms had some ability to predict intraday trend interruptions; **Osler (2003, *Journal of Finance*)** found take-profit orders cluster *at* round numbers (where trends tend to stall) and stop-loss orders cluster *just beyond* them (where trends tend to accelerate once crossed); **Osler (2005, *Journal of International Money and Finance*)** linked stop-loss orders to self-reinforcing price cascades. This supports "liquidity sits beyond obvious levels" — but note it predicts **acceleration through** stop zones, not automatically a reversal after a "sweep".
- **Order flow drives short-term prices:** Evans & Lyons (2002, *Journal of Political Economy*) showed signed interdealer order flow explains much of daily FX moves — real "flow" research, using data retail traders don't have.
- **Intraday volatility periodicity:** Andersen & Bollerslev (1997, *Journal of Empirical Finance*) documented strong, regular intraday volatility patterns in FX and equity index markets — the respectable basis for session/"killzone" effects on *volatility* (→ 8.7).
- **False-breakout setups:** Raschke & Connors' Turtle Soup (1995, → 23.53); Larry Williams' "Oops!"; Wyckoff's springs and upthrusts (→ 7.31); Toby Crabel's opening-range work (1990, → 10.18).
- **Technical analysis in general:** Park & Irwin (2007) survey — many positive results in FX and futures, but heavy data-snooping and cost problems; Lo, Mamaysky & Wang (2000) — some chart patterns carry small incremental information in US stocks, not proof of profit (→ 7.34).

**What it's used for:** Replacing "institutions are hunting stops" with testable, published hypotheses.

**How to use it:**
1. Test Osler-style predictions on gold: do moves accelerate after crossing round numbers ($3,600, $3,650) and PDH/PDL, versus random levels?
2. Test the false-breakout alternative on the same levels (→ 23.61, 23.64).
3. Use intraday seasonality to *size* (→ 23.65), not to predict direction.

**Why it's good:** Grounds the useful bits of ICT in evidence and gives you better hypotheses.

**Why it's bad / risks:** The research is mostly FX/equity; gold-specific microstructure studies are scarce. Older findings may have decayed as markets became more electronic (→ 22.28).

**Expert notes:** The honest summary: "liquidity at obvious levels" and "time-of-day volatility" are real; "order blocks", "FVG rebalancing", "IPDA" and "macros" as directional signals are unproven; independent tests to date are negative.

**Related:** → 8.22 Stop runs · → 7.34 Academic evidence on TA · → 7.27 False breakouts · → 22.28 Edge decay

---

## 23.80 — Prop-firm & funded-account culture

**Level:** 🟡 Intermediate

**What it is:** ICT/SMC is the dominant style in the prop-firm "challenge" world, and XAU/USD is one of the most traded instruments there (→ 16.18). Firms sell evaluations with a profit target (often 8–10%), daily loss limits (e.g. 4–5%) and maximum drawdown limits (e.g. 8–10%); passing leads to a usually **simulated** "funded" account with a profit split. Many ICT/SMC YouTubers and Telegram groups earn affiliate commission from these firms ⏳ — check each one's disclosures.

**What it's used for:** Understanding the incentives around the ICT content you consume, and the maths if you take a challenge.

**How to use it:**
1. **Know the base rates:** no major firm publishes audited pass rates; a vendor dataset cited in 16.18 found about 14% passed and only about 7% of buyers ever received a payout ⏳.
2. **Do the challenge maths:** with 1% risk per trade and a 5% daily limit, five consecutive losses ends the day (or the account, if it's a hard breach). With a 35% win-rate model, five losses in a row is common: the chance of any specific run of 5 losses is 0.65⁵ ≈ 11.6%, and over hundreds of trades such runs are near-certain (→ 12.22).
3. **Read the rules:** news-trading bans (often minutes around red-folder releases — 13:30 and 19:00 UK for gold → 23.67), weekend holding, consistency rules (no single day > X% of profit), maximum lot size, minimum trading days, and payout refusal grounds.
4. **Use the challenge as data, not a lottery ticket:** only buy one after your model shows positive expectancy on a small live account (→ 22.33).

**Why it's good:** Capped downside (the fee); daily loss limits enforce discipline.

**Why it's bad / risks:** The business model relies on fees from the majority who fail; resets add up. The high-R, tight-stop ICT style plus gold's spikes makes daily limits easy to breach. Some firms have collapsed or refused payouts (→ 16.18).

**Expert notes:** The structure rewards **low risk per trade (≤ 0.5%)**, few trades and avoiding news, which is the opposite of how challenge-takers often trade under time pressure. "Funded" screenshots are marketing; ask for payout proof and the full trade history.

**Related:** → 16.18 Prop-firm challenges · → 22.12 Signal sellers, course sellers & prop challenges · → 12.20 Loss limits · → 12.22 Losing streaks

---

## 23.81 — ICT courses, signal groups & indicator sellers

**Level:** 🔵 Beginner

**What it is:** The commercial ecosystem around ICT/SMC: paid "mentorships", Discord/Telegram signal groups, "ICT indicators" and bots, and "funded trader" coaching. Much of ICT's own core material is available **free** on his YouTube channel ⏳; paid products are often repackaged versions by third parties, some falsely implying a link to him.

**What it's used for:** Deciding what (if anything) to pay for, and spotting scams.

**How to use it (checks before paying):**
1. **Track record:** ask for a broker-verified, long-term live record (statements, or a third-party verified tracker with full history), not screenshots (→ 16.7, 16.29).
2. **Full trade list:** every call, timestamped before the outcome, including losers. Calculate expectancy yourself.
3. **Costs included?** Signal results quoted in "pips" without spread/slippage are inflated (→ 23.66).
4. **Who profits?** Affiliate links to brokers/prop firms; upsells; "VIP" tiers.
5. **UK rules:** promoting CFDs or trading schemes on social media without FCA-approved financial promotions can be a criminal offence, and the FCA has prosecuted finfluencers (→ 16.6, 16.7). Check the FCA Register and Warning List (→ 16.5).
6. **Indicators/bots:** read the code or test them for repainting (→ 23.75) before trusting any "95% win-rate SMC indicator" (→ 16.19).

**Why it's good:** A few educators teach precise, testable rules for free; that's genuinely useful.

**Why it's bad / risks:** Expensive courses rarely add information beyond free content; signal groups can be pump-style or front-run; lifestyle marketing targets beginners (→ 13.18).

**Expert notes:** A course that encourages you to backtest its rules on your own data, with costs, and accepts the result is rare and worth more than one promising "the edge".

**Related:** → 16.6 Gold signals groups · → 16.7 Fake P&L & finfluencers · → 16.19 EA/bot sellers · → 16.27 Courses, gurus & mentorships

---

## 23.82 — Common beginner mistakes

**Level:** 🔵 Beginner

**What it is:** The errors that most often turn ICT/SMC learning into losses:
1. **Learning vocabulary instead of rules** — knowing 40 terms, but not one testable model.
2. **Hindsight marking** — drawing OBs/FVGs on finished charts and "seeing" how well they worked.
3. **Timeframe hopping** — switching to whichever timeframe shows a valid setup.
4. **Wrong clock** — killzones/midnight open off by an hour during DST mismatch weeks (→ 23.33).
5. **Ignoring spread** — $2 stops on gold at 07:01 or 22:05 UK (→ 23.66).
6. **Tiny stops, huge size** — "1:10 RR" with stops inside normal noise and oversized positions; FCA leverage caps don't stop you risking too much of your account per trade (→ 12.13).
7. **Trading every killzone** — overtrading across Asia, London and NY with no rest (→ 13.16).
8. **Trading through news** — taking a Silver Bullet at 15:00 UK on ISM day or 19:00 on FOMC day (→ 23.67).
9. **Fighting the higher timeframe** — counter-trend CHoCH trades in strong gold trends (→ 23.9).
10. **Moving stops "because the liquidity hasn't been taken yet".**
11. **Mixing teachers' definitions** in one plan (→ 23.43).
12. **Believing the IPDA/manipulation narrative** — blaming the "algorithm" or the broker instead of reviewing rules.
13. **No journal / no skipped-setup log** (→ 23.72).
14. **Small samples** — judging a model after 20 trades (→ 11.24).
15. **Buying challenges or courses before having an edge** (→ 23.80, 23.81).
16. **Backtesting with repainting indicators** (→ 23.75).

**What it's used for:** A pre-flight checklist for anyone starting with ICT.

**How to use it:** Before each week, pick the two you're most prone to and write a rule against them in your plan (→ 23.73).

**Why it's good:** Most losses come from these, not from the "wrong" PD array.

**Why it's bad / risks:** Avoiding mistakes doesn't create an edge; it only stops you losing faster while you look for one.

**Expert notes:** Mistakes 2, 3, 11 and 14 are all forms of data snooping (→ 11.10): they make *any* method look better than it is.

**Related:** → 13.4 Overconfidence · → 13.16 Overtrading · → 23.83 Checklist · → 1.30 Common beginner myths

---

## 23.83 — Checklist for evaluating any ICT/SMC claim

**Level:** 🟡 Intermediate

**What it is:** Questions to ask about any ICT/SMC model, video, course, indicator or signal — including your own ideas.

**The checklist:**
1. **Definition:** is every term defined precisely enough to code (candles, wick vs close, N, thresholds)?
2. **Timeframe & clock:** which timeframe(s), which time zone, which daily close?
3. **Feed:** spot CFD, futures, which broker? Bid or mid?
4. **Entry/stop/target/cancel:** all stated *before* the trade?
5. **Sample:** how many trades, over what period, including which regimes (2020, 2022, 2025–26)?
6. **Full record:** all trades, including losers and skipped setups, timestamped before outcome?
7. **Costs:** spread by time of day, slippage, commission, financing included?
8. **Control:** compared with random entries or with the model minus the "special" condition?
9. **Out-of-sample:** tested on data not used to design it (→ 11.13–11.15)?
10. **Multiple testing:** how many variants were tried before this one was shown?
11. **Robustness:** do nearby parameters work too?
12. **Expectancy & uncertainty:** net R per trade, t-stat, max drawdown, longest losing streak?
13. **Falsifiability:** what result would show it doesn't work? Would the source accept that?
14. **Incentives:** is the source selling a course, signals, a challenge, an indicator, or using affiliate links?
15. **Gold-specific:** tested on gold, or transferred from index futures/FX without checking?
16. **Live verification:** independent, broker-verified live results?

**What it's used for:** Fast triage: most claims fail items 6–10 immediately.

**How to use it:** Score each item Yes/No/Unknown. Any "No" on 1, 4, 6, 7 or 9 → treat as an untested idea. Then test it yourself (→ 23.76).

**Why it's good:** Same standards for every claim, including the ones you like.

**Why it's bad / risks:** Few public claims pass; that can feel discouraging, but it's accurate.

**Expert notes:** Apply the same checklist to *anti*-ICT claims: a negative backtest with bad definitions or no costs model isn't strong evidence either (→ 23.77).

**Related:** → 16.29 How to verify anything · → 11.36 Red flags in backtests · → 22.33 Final checklist before risking money · → 23.78 Unfalsifiability

---

## 23.84 — A 12-week plan to learn and test ICT honestly

**Level:** 🔵 Beginner

**What it is:** A structured path from zero to a tested (or rejected) ICT model, with **no real money at risk until the end** (→ 20.29 for the general learning plan).

**How to use it:**
1. **Weeks 1–2 — Vocabulary & clock:** read Part 1; set up a chart in NY time with UK conversions (→ 23.4, 23.33); mark swings, PDH/PDL, Asian range, midnight open each day by hand using the mechanical rules.
2. **Weeks 3–4 — One model:** choose one (FVG continuation 23.55, London raid 23.50 or AM Silver Bullet 23.45). Write the full plan (→ 23.73). Mark 50 historical examples bar-by-bar *without looking ahead* (hide future candles with the replay function).
3. **Weeks 5–6 — Code it:** implement the building blocks (→ 23.74) and the model; check against your hand-marked examples; remove look-ahead (→ 23.75).
4. **Weeks 7–8 — Test it:** event study with controls; full backtest with costs; ablations; three-period gate (→ 23.76). Record the result whatever it is.
5. **Weeks 9–10 — Forward paper trade:** if it passed, paper trade it live with the plan and journal (→ 23.72); compare paper results with backtest expectations.
6. **Weeks 11–12 — Decide:** if still positive, start live with minimal risk (e.g. 0.1–0.25% per trade, or 1OZ/MGC minimum size) for at least 100 trades before scaling (→ 11.34, 20.24). If it failed at any gate, **discard it** and either test the next model or move to an approach with better evidence (→ 22.29–22.31).

**What it's used for:** Converting interest in ICT into knowledge about whether it works for you on gold, at low cost.

**Why it's good:** Most people spend months learning terms and trading live; this spends weeks learning to *test*, which is the transferable skill.

**Why it's bad / risks:** The most likely outcome, based on current evidence, is that the model fails a gate. That is a success of the process, not a failure of you.

**Expert notes:** Keep a research log of every model and variant tested, including failures; it protects you from re-testing the same idea under a new name — the most common way ICT/SMC traders fool themselves.

**Related:** → 20.24 Strategy research SOP · → 20.29 30/60/90-day plan · → 11.15 Three-period gate · → 22.26 How long to prove an edge
