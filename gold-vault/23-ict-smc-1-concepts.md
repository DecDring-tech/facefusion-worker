# 23 — ICT & Smart Money Concepts (Part 1: concepts)

> A complete, mechanical reference to the vocabulary of ICT (the "Inner Circle Trader") and Smart Money Concepts (SMC) as used by intraday gold traders: market structure, liquidity, PD arrays (fair value gaps, order blocks, breakers and the rest), premium/discount, OTE, killzones and other time rules, daily bias, Power of Three, SMT divergence and IPDA ranges. Every concept is given an exact rule a computer could follow, the ICT reading of it, the UK-time version for XAU/USD, and an honest note on what is and isn't evidenced. Part 2 (→ 23.44 onward, file `23-ict-smc-2-models-evidence.md`) turns these into named trade models, risk rules, backtest code and the evidence.
> **Not financial advice.** ICT/SMC is a set of chart-reading conventions, not a proven edge: there is no peer-reviewed evidence that its patterns predict gold prices after costs, the informal independent tests found so far are negative (→ 23.77), and the tight-stop, high-leverage style it encourages is one of the fastest ways retail traders lose money (→ 12, 13.2).

**Contents**
23.1 What ICT and SMC are · 23.2 Origins: ICT, the SMC spin-offs & the Wyckoff roots · 23.3 The core idea: liquidity, "smart money" & IPDA · 23.4 Chart set-up for ICT on gold: feed, time zone & candle rules · 23.5 Swing points (fractals): the mechanical definition · 23.6 Short-, intermediate- & long-term highs and lows · 23.7 Internal vs external structure · 23.8 Break of structure (BOS) · 23.9 Change of character (CHoCH) · 23.10 Market structure shift (MSS) · 23.11 Displacement · 23.12 Buy-side & sell-side liquidity; internal vs external range liquidity · 23.13 Equal highs & equal lows · 23.14 Old highs & lows: PDH/PDL, PWH/PWL, session & monthly levels · 23.15 Trendline liquidity & inducement · 23.16 Liquidity sweeps, raids, stop hunts & runs · 23.17 PD arrays & the PD array matrix · 23.18 Fair value gaps (BISI & SIBI) · 23.19 Consequent encroachment & FVG states · 23.20 Inversion fair value gaps · 23.21 Balanced price range · 23.22 Volume imbalance, liquidity void & vacuum block · 23.23 Order blocks: definition & validity rules · 23.24 Mean threshold · 23.25 Breaker blocks · 23.26 Mitigation blocks · 23.27 Rejection blocks · 23.28 Propulsion blocks · 23.29 Opening gaps: NWOG & NDOG · 23.30 Dealing ranges, premium, discount & equilibrium · 23.31 Optimal trade entry (OTE) · 23.32 Standard-deviation projections · 23.33 Killzones in UK time (with DST mismatch weeks) · 23.34 ICT "macros" · 23.35 Key opening prices: midnight open, true day open, 08:30 & others · 23.36 CBDR, the Asian range & the Flout · 23.37 Daily bias & the higher-timeframe narrative · 23.38 Power of Three (AMD) & the Judas swing · 23.39 Weekly profiles · 23.40 SMT divergence: gold vs silver, gold vs DXY · 23.41 IPDA data ranges (20/40/60 days) & quarterly shifts · 23.42 Quarterly theory (SMC-adjacent) · 23.43 ICT vs YouTube SMC: differences & a vocabulary map

---

## 23.1 — What ICT and SMC are

**Level:** 🟢 Zero

**What it is:** **ICT** is the teaching brand of Michael J. Huddleston, a US trading educator who calls himself "The Inner Circle Trader". **SMC (Smart Money Concepts)** is the wider family of retail courses, YouTube channels and indicators that repackage ICT's ideas (often with Wyckoff and supply/demand trading mixed in) under simpler labels. Both describe price as moving from one pool of **liquidity** (clusters of resting orders, mainly stop-losses, above highs and below lows) to another, and both use a shared vocabulary: liquidity sweeps, fair value gaps, order blocks, breakers, premium/discount, killzones and so on. Section 7.32 gave a one-page summary; this section is the full reference.

**What it's used for:** Intraday and swing trading of FX, index futures and, very commonly, **XAU/USD** (spot gold), especially by prop-firm challenge takers (→ 16.18). Traders use it to decide (1) a directional bias, (2) a price zone to enter, (3) a time window to trade and (4) a liquidity target.

**How to use it (how to read this section):**
1. Learn the vocabulary in order: structure (23.5–23.11) → liquidity (23.12–23.16) → PD arrays (23.17–23.29) → premium/discount and OTE (23.30–23.32) → time (23.33–23.36) → bias and narrative (23.37–23.42).
2. For each term, use the **mechanical definition** given here, not a vague "you'll see it with screen time" version. If you can't code it, you can't test it (→ 23.74).
3. Then read the model rulebooks in Part 2 (→ 23.44–23.64) and test them (→ 23.76).

**Why it's good:** It forces you to think about *where other traders' stops are*, *what time it is* and *where price is in its range*, three things many beginners ignore. Several building blocks overlap with ideas that do have support: stop-order clustering beyond obvious levels (→ 8.22, 23.79) and strong intraday volatility seasonality (→ 8.7).

**Why it's bad / risks:** The vocabulary is large, loosely defined in the original teaching, and easy to fit to any chart after the fact (→ 23.78). It is marketed alongside expensive mentorships, signal groups and prop challenges. The informal independent backtests found so far report no edge after costs (→ 23.77).

**Expert notes:** Treat ICT/SMC as a *language for describing price action around liquidity and time*, not as a theory of how gold is priced. Real gold flows (central banks, ETFs, bullion banks, CTAs, Chinese demand → 02, 05, 09) dominate the bigger picture. Evidence rating for the concepts as trading signals: **C (weak/folklore)** until you prove otherwise on your own data.

**Related:** → 7.32 SMC/ICT summary · → 23.2 Origins · → 23.43 ICT vs SMC · → 23.77 Evidence · → 16.27 Courses & gurus

---

## 23.2 — Origins: ICT, the SMC spin-offs & the Wyckoff roots

**Level:** 🔵 Beginner

**What it is:** A short, sourced history (dates are as reported by secondary sources; ICT's own biography claims are not independently verified ⏳ as of December 2026):
- **Name:** Huddleston has said he took "Inner Circle" from Larry Williams's "Inner Circle" futures seminars.
- **Forums (late 2000s–2010s):** he posted under the ICT name on FX forums such as BabyPips (threads with posts from at least 2012) and FXGears (a 2013 self-introduction mentioning a free website and YouTube channel).
- **YouTube & free tutorials (2010s):** long free video series on FX and index futures built his following, now well over a million subscribers ⏳.
- **Paid mentorship (about 2016–2022):** a private mentorship, then large parts of it released **free on YouTube around 2021–2022**, including the **"2022 ICT Mentorship"** series (about 41 episodes) that introduced the model now called the 2022 model (→ 23.47). The **Silver Bullet** (→ 23.45) and **Unicorn** (→ 23.48) models were popularised in 2022–2024 content.
- **Track record:** there is no independently audited, long-term live track record in the public domain. He announced an entry in the 2024 Robbins World Cup futures contest; secondary sources (some with commercial motives) report a poor result, but I could not find the official record, so treat that as **unverified**.
- **SMC (about 2019 onward):** many Instagram/YouTube/Telegram educators simplified ICT, renamed parts of it ("CHoCH", "inducement", "POI"), and blended in **Wyckoff** (1930s; accumulation, distribution, springs and upthrusts → 7.31) and classic **supply & demand** zone trading.
- **Quarterly theory (2023):** a further offshoot by an ICT student (→ 23.42).

**What it's used for:** Knowing which ideas are ICT's, which are SMC add-ons and which are much older (Dow theory swing structure, Wyckoff springs, Raschke & Connors' 1995 "Turtle Soup" false-breakout setup → 23.53) stops you paying for repackaged material.

**How to use it:**
1. When you meet a term, ask: ICT original, SMC rename, or older idea with a new label? (Map → 23.43.)
2. Go to primary material (ICT's free videos, *Street Smarts* for Turtle Soup, Wyckoff texts) rather than third-hand summaries.
3. Ignore biography claims when evaluating a rule; evaluate the rule on data (→ 23.76).

**Why it's good:** History shows the useful core (stops cluster at obvious levels; false breaks happen) predates ICT and is testable.

**Why it's bad / risks:** The "secret institutional knowledge" framing invites cult-like loyalty and makes criticism feel like ignorance. Paid "ICT" groups often have no link to ICT himself; he has publicly warned about people selling in his name.

**Expert notes:** The ideas spread mainly through video, so definitions drift: two "ICT traders" can label the same candle differently. This is a core reason claims are hard to test (→ 23.78).

**Related:** → 7.31 Wyckoff · → 7.6 Market structure · → 23.43 ICT vs SMC · → 16.27 Courses & gurus

---

## 23.3 — The core idea: liquidity, "smart money" & IPDA

**Level:** 🔵 Beginner

**What it is:** ICT's narrative has three parts:
1. **Liquidity:** to fill a big order you need someone on the other side. Resting **stop-losses** and breakout entry orders sit above swing highs (**buy-side liquidity**, BSL) and below swing lows (**sell-side liquidity**, SSL). When triggered they become market orders a large trader can trade against.
2. **"Smart money":** banks, funds and market makers who (the story says) deliberately push price into those pools ("raids", "stop hunts") before the real move.
3. **IPDA (Interbank Price Delivery Algorithm):** ICT's claim that price is "delivered" by an algorithm that seeks liquidity and rebalances inefficiencies (gaps) on a schedule tied to time of day and to 20/40/60-day lookbacks (→ 23.41).

**What it's used for:** It gives every concept a "why": FVGs are "inefficiencies the algorithm returns to", order blocks are "where institutions placed orders", killzones are "when the algorithm is active".

**How to use it (the honest way):**
1. Keep part 1 (liquidity at obvious levels): it is consistent with evidence on stop-order clustering in FX order books (Osler 2003, 2005 → 23.79) and with how stop orders work (→ 8.18, 8.22).
2. Treat part 2 as a story. Large gold participants (central banks, ETFs, bullion banks, CTAs) mostly trade for macro, hedging, index or risk reasons (→ 02, 22). Some large traders do trade into stop clusters, and deliberately triggering stops with deceptive orders can be market abuse (→ 8.29), but there is no evidence of a coordinated "smart money" hunting retail CFD stops.
3. Treat part 3 (IPDA) as **unfalsifiable** as stated: no such algorithm has been documented, and any price path can be described after the fact as "the algorithm seeking liquidity". Use only its testable *predictions* (e.g. "price tends to revisit the 20-day high/low", → 23.41).

**Why it's good:** Thinking "who is trapped and where are their stops?" is a useful habit and improves stop placement.

**Why it's bad / risks:** Believing in an all-knowing algorithm makes losses feel like "manipulation" rather than a sign your rules don't work, and it makes every chart look explicable in hindsight.

**Expert notes:** A neutral reframe that loses nothing testable: "Price often overshoots obvious levels because stop orders cluster there, then sometimes reverses; fast one-sided moves sometimes partly retrace; volatility is concentrated at certain hours." All three can be measured on gold data.

**Related:** → 8.22 Stop runs & liquidity sweeps · → 23.12 BSL/SSL · → 23.41 IPDA ranges · → 23.78 Unfalsifiability

---

## 23.4 — Chart set-up for ICT on gold: feed, time zone & candle rules

**Level:** 🔵 Beginner

**What it is:** ICT definitions are tied to **New York time** (killzones, midnight open, CBDR) and to specific candles (closes, wicks, bodies). Before any concept can be applied consistently you must fix: which gold price, which clock, which candle close, and bid vs mid.

**What it's used for:** Making your levels match the rules (and your backtest match your live chart).

**How to use it:**
1. **Pick one feed** (→ 7.2, 18.5): spot XAU/USD from your broker (CFD/spread bet), or COMEX futures (GC/MGC). Futures prices sit above spot by the carry (contango), so a futures FVG is at a different number from the spot one; never mix feeds when marking levels.
2. **Set the chart clock to New York** (UTC−5 in winter, UTC−4 in summer) *or* keep UK time and convert using 23.33. Most ICT times convert to **UK = NY + 5 hours**, except in the DST mismatch weeks (→ 8.3) when it is **NY + 4**.
3. **Daily candle:** ICT and most FX platforms use the 17:00 New York close (22:00 UK normally). Many UK broker MT4/MT5 servers run on GMT+2/+3 so that this lines up; TradingView spot charts from some feeds use midnight UTC. Decide which "day" your PDH/PDL use and keep it (→ 23.14).
4. **Bid vs ask:** most platforms plot the bid. A short's stop fills on the ask, so a sweep "by $0.30" on your chart may or may not have hit ask-side stops (→ 8.15).
5. **Volume:** spot/CFD volume is tick count, not traded volume (→ 7.18). ICT methods are price-and-time based, so this matters less, but don't call anything "institutional volume" on a CFD chart.
6. **Timeframes:** a common stack is Daily/4H (bias) → 1H/15m (structure, PD arrays) → 5m/1m (entry). Write yours down.

**Why it's good:** Most "my FVG was different from the YouTuber's" confusion comes from feed, clock and candle-close differences.

**Why it's bad / risks:** A 1-hour clock error during mismatch weeks moves every killzone and the midnight open; a different daily close changes PDH/PDL.

**Expert notes:** For backtests use timestamps in UTC internally and convert to New York with a proper time-zone library (→ 11.6, 18.31). Futures data also has the 17:00–18:00 NY daily break and roll dates (→ 8.9, 8.10), which create artificial gaps if you use a continuous contract.

**Related:** → 7.2 Which gold chart · → 8.3 UK times & DST · → 11.6 Timezones & sessions · → 23.33 Killzones

---

## 23.5 — Swing points (fractals): the mechanical definition

**Level:** 🔵 Beginner

**What it is:** A **swing high** is a candle whose high is higher than the highs of the candles around it; a **swing low** is the mirror. Everything in ICT/SMC (structure, liquidity, dealing ranges) is built on swing points, so the definition must be exact.
- **ICT short-term swing (3-candle):** candle *i* is a swing high if `high[i] > high[i−1]` and `high[i] > high[i+1]`. Swing low: `low[i] < low[i−1]` and `low[i] < low[i+1]`.
- **Fractal of order N (generalised):** `high[i] > max(high[i−N … i−1])` and `high[i] > max(high[i+1 … i+N])`. N = 2 (5 candles) is the Bill Williams fractal; N = 1 is ICT's 3-candle swing.
- **Ties (equal highs):** pick one rule and keep it, e.g. "≥ on the left, > on the right" so a double top gives one swing, the *later* candle being disqualified.
- **Confirmation:** a swing at candle *i* is only **known** when candle *i+N* has closed. Before that it is a candidate.

**What it's used for:** Marking highs and lows (liquidity), defining trend (→ 23.8–23.10) and dealing ranges (→ 23.30), and placing stops.

**How to use it:**
1. Choose N per timeframe (e.g. N = 1 on 1H for ICT-style short-term swings; N = 2–3 for cleaner structure).
2. Mark only confirmed swings. Example (5-minute gold, N = 1): highs $3,612.40, $3,615.80, $3,613.10 at 08:05, 08:10, 08:15 UK → the 08:10 candle is a swing high at $3,615.80, **confirmed at 08:20** when the 08:15 candle closes.
3. Optionally filter tiny swings: ignore a swing unless the move into or out of it is at least k × ATR (e.g. 0.5 × ATR(14) of that timeframe).

**Why it's good:** A coded definition removes the biggest source of hindsight: picking the swings that make the story work.

**Why it's bad / risks:** Small N produces many swings (noisy); large N produces few, late swings. Results can depend heavily on N.

**Expert notes:** The right-hand confirmation candles are the classic look-ahead trap: on a finished chart a swing looks visible "at" candle *i*, but you couldn't have known until *i+N*. Every backtest must act only after confirmation (→ 23.75, 11.8).

**Related:** → 7.6 Trend & market structure · → 23.6 Swing hierarchy · → 23.75 Look-ahead & repainting · → 11.8 Look-ahead bias

---

## 23.6 — Short-, intermediate- & long-term highs and lows

**Level:** 🟡 Intermediate

**What it is:** ICT ranks swings on a single timeframe instead of jumping timeframes:
- **Short-term high (STH):** a 3-candle swing high (→ 23.5).
- **Intermediate-term high (ITH):** an STH that has a **lower STH on each side** (the STH immediately before and the STH immediately after are both lower).
- **Long-term high (LTH):** an ITH with a **lower ITH on each side**.
- Lows mirror this (STL, ITL, LTL).

**What it's used for:** Separating minor swings (where short-term traders' stops sit) from significant ones that define the dealing range and the bigger liquidity targets. ICT also uses it for "protected" highs/lows: the ITL beneath an up-move should hold if the up-move is healthy.

**How to use it:**
1. Mark STHs mechanically. Then for each STH compare it with its neighbouring STHs: if both are lower, label it ITH.
2. Example (1H gold): STHs at $3,598, $3,611, $3,604 → the $3,611 STH is an ITH (neighbours $3,598 and $3,604 are lower). Confirmation comes only when the $3,604 STH is itself confirmed.
3. Use ITHs/ITLs as your dealing-range boundaries (→ 23.30) and as the reference for MSS (→ 23.10).
4. Use LTHs/LTLs (or daily/weekly swings) as higher-timeframe draws on liquidity (→ 23.37).

**Why it's good:** It is a clean, codeable hierarchy, better than "this looks like a major high".

**Why it's bad / risks:** Each level of the hierarchy adds more confirmation delay: an ITH may be confirmed many candles after it printed, so live trading decisions lag the tidy picture.

**Expert notes:** This is essentially the classic swing-of-swings idea (zig-zag levels, Dow's primary/secondary trends) written in ICT terms. When testing, log the confirmation time of every ITH/ITL alongside its price.

**Related:** → 23.5 Swing points · → 23.7 Internal vs external structure · → 23.30 Dealing ranges

---

## 23.7 — Internal vs external structure

**Level:** 🟡 Intermediate

**What it is:** **External structure** is the swing highs and lows that bound the current leg or range (on your chosen timeframe and N). **Internal structure** is the smaller swings *inside* that leg, visible on a lower N or a lower timeframe. SMC courses often run two swing detectors at once: e.g. N = 5 or more for "swing/external" and N = 1–2 for "internal".

**What it's used for:** Telling a pullback inside a trend (internal structure turning down while external is still up) from a real trend change (external structure breaking). It also defines where internal liquidity sits (→ 23.12, 23.15).

**How to use it:**
1. Run two fractal settings, e.g. 15m with N = 5 (external) and N = 1 (internal).
2. External trend up = last external BOS was upward (→ 23.8). An internal break down inside it = pullback, not reversal.
3. Example: 15m external swing low $3,572, external high $3,618. Price pulls back, breaking internal lows at $3,606 and $3,598. External structure is still bullish while $3,572 holds. An SMC trader waits for internal structure to turn back up (an internal CHoCH, → 23.9) near a discount PD array.

**Why it's good:** Reduces the classic error of calling every pullback a reversal.

**Why it's bad / risks:** Two settings double the parameters you can tune and therefore overfit. "Internal vs external" can be relabelled after the fact to fit the outcome.

**Expert notes:** Fix N values *before* testing and keep them for all years. Report results for at least two neighbouring settings (e.g. N = 4, 5, 6) to check robustness (→ 11.27).

**Related:** → 23.5 Swing points · → 23.8 BOS · → 23.9 CHoCH · → 11.27 Parameter robustness

---

## 23.8 — Break of structure (BOS)

**Level:** 🔵 Beginner

**What it is:** A **BOS** happens when price breaks the most recent confirmed swing in the direction of the existing trend: in an uptrend, a break above the last confirmed swing high; in a downtrend, below the last confirmed swing low. It signals **continuation**.

**Mechanical rule (choose one and record it):**
- **Close rule (most common in SMC):** BOS up at the first candle whose **close** > last confirmed swing high.
- **Wick rule:** BOS up at the first candle whose **high** > last confirmed swing high. (Under the close rule, a wick-only break is classed as a sweep, → 23.16.)
- **Displacement rule (closer to ICT):** close beyond the swing *and* the breaking candle or leg qualifies as displacement (→ 23.11).

**What it's used for:** Confirming trend, updating the dealing range (the leg that produced the BOS becomes the new range), and locating order blocks/FVGs left by the breaking leg.

**How to use it:**
1. Track the trend state (up/down) and the last confirmed swing high and low.
2. Example (15m gold, close rule): uptrend; last confirmed swing high $3,624.50. A candle closes at $3,626.10 → BOS up. The leg from the last swing low ($3,601.20) to the new high becomes your range; its 50% ($3,613.65 if the high ends at $3,626.10) splits premium from discount.
3. Look for longs on a pullback into discount PD arrays created by that leg (→ 23.30, 23.55).

**Why it's good:** Simple, codeable, and consistent with trend-following logic, which has the best evidence of any technical family (→ 10.8).

**Why it's bad / risks:** In ranges, BOS signals flip back and forth. Wick vs close choice can change results noticeably. Gold's news spikes create "BOS" candles that fully reverse within minutes.

**Expert notes:** BOS is Dow theory (higher highs and higher lows) with a new name (→ 7.6). Its value is as a filter or as a trigger for *where* you look, not as a stand-alone signal.

**Related:** → 7.6 Trend & market structure · → 23.9 CHoCH · → 23.11 Displacement · → 23.16 Sweeps

---

## 23.9 — Change of character (CHoCH)

**Level:** 🟡 Intermediate

**What it is:** A **CHoCH** (SMC term) is the **first** break of structure *against* the current trend: in an uptrend, the first close below the swing low that produced the most recent BOS up; in a downtrend, the first close above the swing high that produced the most recent BOS down. It warns of a possible reversal; continuation breaks after it are BOSs in the new direction.

**Mechanical rule:**
1. Uptrend state. When a BOS up occurs, store the swing low from which that breaking leg started: the **protected (strong) low**.
2. CHoCH down = first candle that **closes** below the protected low. Switch the trend state to down; the swing high that started the breaking leg becomes the new protected high.
3. Some SMC courses use the *most recent* swing low instead of the protected low ("internal CHoCH"); that version fires earlier and more often. State which one you use.

**What it's used for:** As an early reversal trigger, typically after price has reached a higher-timeframe PD array or swept liquidity.

**How to use it:**
1. Example (5m gold): uptrend; last BOS up came from a swing low at $3,596.80 (protected low) to a high at $3,611.40. Price sweeps above $3,611.40 to $3,612.90 (buy-side liquidity, → 23.16), then falls and closes at $3,595.90 → CHoCH down.
2. A bearish SMC trader now looks to sell a pullback into the FVG/OB left by the drop (→ 23.56).

**Why it's good:** Gives a definite "I'm wrong if…" point for counter-trend ideas.

**Why it's bad / risks:** Many CHoCHs are just deeper pullbacks; trend resumes and the reversal trader is stopped out. In strong gold trends (e.g. the 2025–January 2026 run → 15.23) counter-trend CHoCH trades were repeatedly run over.

**Expert notes:** ICT himself rarely uses "CHoCH"; his equivalent is the MSS, which adds a liquidity-sweep and displacement requirement (→ 23.10). Measure how often a CHoCH on your timeframe is followed by a BOS in the new direction versus a reversal back — that ratio is the whole question.

**Related:** → 23.8 BOS · → 23.10 MSS · → 7.6 Trend & market structure

---

## 23.10 — Market structure shift (MSS)

**Level:** 🟡 Intermediate

**What it is:** ICT's reversal signal. A **bearish MSS** occurs when price (1) takes buy-side liquidity (trades above a prior swing high), then (2) **displaces** lower and (3) closes below the most recent short-term swing low that formed *before* the high, typically (4) leaving a fair value gap in the down-leg. A **bullish MSS** is the mirror.

**Mechanical rule (bearish):**
1. Identify a reference swing high H (confirmed, any of STH/ITH) and the most recent confirmed swing low L that sits between H's formation and now.
2. Sweep: a candle's high > H.
3. Within K candles after the sweep (e.g. K = 10 on 1m–5m), a candle **closes** < L.
4. The leg from the sweep high to the break contains at least one bearish FVG (→ 23.18) and/or meets your displacement rule (→ 23.11).
5. MSS confirmed at the close of the break candle (and only after the swings it relies on were confirmed).

**What it's used for:** The trigger in most ICT entry models: 2022 model, Silver Bullet, Judas swing, NY reversal (→ 23.47–23.52).

**How to use it:**
1. Example (1m gold, London killzone): Asian high H = $3,604.20; swing low L = $3,599.60 (formed at 07:40 UK). At 08:12 price spikes to $3,605.10 (sweep). By 08:19 a large down candle closes at $3,598.80 (< L) and leaves a bearish FVG $3,600.10–$3,601.70 → bearish MSS.
2. Entry ideas follow in Part 2 (→ 23.56).

**Why it's good:** Adding the sweep and displacement makes it far more specific than a plain CHoCH, so it is testable as an event: "after a sweep + MSS, what happens next?"

**Why it's bad / risks:** On 1m charts in active gold sessions, sweeps of *some* swing followed by a break of *some* swing happen constantly; without fixed parameters, you can find an MSS almost anywhere.

**Expert notes:** The independent ForexTester study (→ 23.77) found sweep and break-of-structure conditions present in the large majority of gap chains, meaning they barely filter anything. If you test MSS, compare with a **control**: the same entry logic without the sweep condition.

**Related:** → 23.9 CHoCH · → 23.11 Displacement · → 23.16 Sweeps · → 23.56 MSS + FVG entry

---

## 23.11 — Displacement

**Level:** 🟡 Intermediate

**What it is:** In ICT, **displacement** is an energetic, one-directional move made of large-bodied candles with small wicks, usually leaving one or more fair value gaps. It is taken as evidence that "smart money" has committed to a direction. ICT describes it visually; you must turn it into numbers.

**Mechanical options (pick one, record it):**
- **Single candle:** body = |close − open| ≥ 1.0 × ATR(14) of that timeframe **and** body ÷ (high − low) ≥ 0.6.
- **Multi-candle leg:** 2–4 consecutive candles in the same direction whose total body ≥ 1.5 × ATR(14), with at least one FVG inside the leg.
- **Range-expansion:** candle range ≥ 2 × the median range of the previous 20 candles.

**What it's used for:** Qualifying BOS/MSS (a break without displacement is treated as weak) and qualifying order blocks (an OB "counts" only if the move away from it displaced, → 23.23).

**How to use it:**
1. Compute ATR(14) on your entry timeframe. Example: 5m gold ATR(14) = $3.20.
2. A 5m candle opens $3,602.00, closes $3,607.10, high $3,607.60, low $3,601.80. Body $5.10 ≥ 1.0 × $3.20 ✔; body/range = 5.10 ÷ 5.80 ≈ 0.88 ≥ 0.6 ✔ → displacement candle.
3. Check it isn't simply the 13:30 UK data release (→ 6): many "displacement" candles in gold are news prints. Decide whether your model trades news displacement or excludes it.

**Why it's good:** Requiring momentum filters out drifting, low-conviction breaks.

**Why it's bad / risks:** Displacement candles often occur at the end of a move (climax); entering on the retrace after a climax can mean buying the top of a spike. Thresholds are arbitrary and tunable.

**Expert notes:** Displacement is a volatility-expansion event; volatility clustering is well documented (big moves tend to follow big moves) but it doesn't predict direction (→ 8.7, 7.14). The FXNX broker test (→ 23.77) claimed order blocks only "worked" with strong displacement; that's unverified and from a commercial source, but it is exactly the kind of conditional claim you can test yourself.

**Related:** → 7.14 ATR · → 23.10 MSS · → 23.18 FVGs · → 23.23 Order blocks

---

## 23.12 — Buy-side & sell-side liquidity; internal vs external range liquidity

**Level:** 🔵 Beginner

**What it is:**
- **Buy-side liquidity (BSL):** resting **buy** orders above a high: short-sellers' stop-losses (a short is closed by buying) and breakout traders' buy-stop entries. Marked as the swing high price.
- **Sell-side liquidity (SSL):** resting **sell** orders below a low: long holders' stop-losses and breakout sell-stops.
- **External range liquidity (ERL):** the BSL/SSL at the boundaries of the current dealing range (its swing high and low, → 23.30).
- **Internal range liquidity (IRL):** the PD arrays inside the range, mainly unfilled FVGs (→ 23.18).
- ICT's rhythm: price moves **from IRL to ERL and from ERL to IRL**: after taking an external high it often retraces into an internal FVG, and after rebalancing an internal FVG it heads for an external high/low.

**What it's used for:** Choosing **targets** ("draw on liquidity": the nearest significant BSL above in a bullish bias) and spotting **traps** (a fresh SSL just swept may be the low of the move).

**How to use it:**
1. Mark the confirmed swing highs/lows that are still **untaken** (price hasn't traded beyond them since they formed). Those are the live liquidity pools.
2. Example (1H gold): untaken highs at $3,618.40 (yesterday's high) and $3,631.00 (last week's high); untaken lows at $3,588.20 (Asian low) and $3,571.50 (PDL). With a bullish bias, the first target is $3,618.40 BSL, then $3,631.00.
3. Rank pools by obviousness: equal highs (→ 23.13), PDH/PDL and weekly levels (→ 23.14) and round numbers (→ 7.8) are where stop clustering is most plausible.

**Why it's good:** Stop clustering beyond obvious levels is documented in FX order-book research (→ 23.79), and it is a sound guide to where *not* to put your own stop.

**Why it's bad / risks:** "Every high is liquidity" means you can always name a target after the fact. You never see actual stop orders in gold (the OTC market has no public book; CME depth shows limit orders, not stops).

**Expert notes:** Testable version: "Given an untaken PDH/PDL within X × ATR, what fraction of days trade through it, versus a random level the same distance away?" That control comparison is the minimum honest test (→ 23.76).

**Related:** → 8.22 Stop runs · → 23.13 Equal highs/lows · → 23.14 Old highs/lows · → 23.37 Daily bias

---

## 23.13 — Equal highs & equal lows

**Level:** 🔵 Beginner

**What it is:** Two or more swing highs at (almost) the same price are **equal highs (EQH)**; the same for lows (**EQL**). ICT calls slightly mismatched ones **relative equal highs/lows** and teaches that they are "engineered liquidity": a "clean" double top invites stops just above it, so price is expected to run through it eventually.

**Mechanical rule:** two confirmed swing highs H1 and H2 (H2 later) are equal if |H2 − H1| ≤ tolerance, with no candle between them having traded above max(H1, H2). Tolerance options: a fixed amount (e.g. $0.50 on 5m gold, $1.50 on 1H), or a volatility-scaled one (e.g. ≤ 0.1 × ATR(14) of that timeframe). Lows mirror this.

**What it's used for:** As preferred targets (draw on liquidity) and as sweep-reversal locations (→ 23.16, 23.64).

**How to use it:**
1. Example (15m gold, ATR(14) = $6.00 → tolerance $0.60): swing lows $3,583.40 (10:15 UK) and $3,583.85 (11:45 UK); difference $0.45 ≤ $0.60 → EQL at ~$3,583.40.
2. Bullish bias: avoid putting your long's stop just under $3,583.40; either place it beyond the expected sweep (e.g. $3,579.50, using a buffer → 23.69) or wait for the sweep and enter after it.
3. Bearish bias: EQL becomes the target; take profit a little *above* $3,583.40 because your buy-to-close fills on the ask.

**Why it's good:** Equal lows/highs are where classic double-top/double-bottom traders and breakout traders all put orders, so plausible stop clusters.

**Why it's bad / risks:** Tolerance is arbitrary; with a wide enough tolerance almost every pair of swings is "equal".

**Expert notes:** The old chart-pattern literature on double tops/bottoms (e.g. Bulkowski's pattern statistics, → 7.24) is descriptive, not peer-reviewed, and shows frequent failures; ICT's twist is to bet on the *break* of the pattern level. Test both directions with costs.

**Related:** → 7.24 Chart patterns · → 23.12 Liquidity · → 23.16 Sweeps · → 23.64 PDH/PDL sweep-and-reverse

---

## 23.14 — Old highs & lows: PDH/PDL, PWH/PWL, session & monthly levels

**Level:** 🔵 Beginner

**What it is:** Fixed, calendar-based highs and lows that ICT treats as major liquidity:
- **PDH/PDL:** previous day's high/low. ICT/FX convention: day = 17:00–17:00 New York (22:00–22:00 UK normally). Alternative: midnight-to-midnight New York. Choose one (→ 23.4).
- **PWH/PWL:** previous week's high/low (Sunday open to Friday close).
- **PMH/PML:** previous month's high/low; also quarterly and yearly highs/lows.
- **Session highs/lows:** Asian range (ICT: 20:00–00:00 NY = 01:00–05:00 UK; note 10.15 uses 00:00–07:00 UK, a different definition), London session (ICT: roughly 02:00–05:00 NY = 07:00–10:00 UK, or the whole 02:00–08:00 NY), New York AM session.
- **"Untaken" vs "taken":** a level is live until price trades beyond it.

**What it's used for:** Targets and reversal points in nearly every ICT model, e.g. London sweeping the Asian high (→ 23.50), New York sweeping the London high (→ 23.51), the day sweeping PDH then reversing (→ 23.64).

**How to use it:**
1. Each morning, mark PDH, PDL, PWH, PWL, Asian high/low, and the midnight open (→ 23.35).
2. Example: PDH $3,621.30, PDL $3,589.70, Asian range $3,601.10–$3,609.80, PWH $3,642.00. Price at 07:30 UK: $3,606. Nearest BSL above: Asian high $3,609.80, then PDH $3,621.30.
3. Note which are already "taken" this week; ICT treats untaken old highs/lows as stronger magnets.

**Why it's good:** Calendar levels are objective and widely watched, which is exactly why they plausibly hold orders (→ 7.9).

**Why it's bad / risks:** Different day definitions give different PDH/PDL; a level 1 hour away on another trader's chart is a different level.

**Expert notes:** "Price revisits PDH or PDL most days" is partly arithmetic: with a typical daily range similar to yesterday's, today's range often overlaps one of yesterday's extremes. Measure the base rate for gold before giving any credit to "liquidity" (→ 23.76).

**Related:** → 7.9 Previous day/week/month highs & lows · → 23.33 Killzones · → 23.36 Asian range · → 23.64 PDH/PDL sweep-and-reverse

---

## 23.15 — Trendline liquidity & inducement

**Level:** 🟡 Intermediate

**What it is:**
- **Trendline liquidity (ICT):** a rising trendline touched three or more times attracts longs who place stops just below it; ICT teaches that price will eventually run *through* the trendline to take those stops, often into a PD array below. Mirror for falling trendlines.
- **Inducement (SMC term, not core ICT):** the first minor (internal) swing that forms **after** a BOS and **before** price reaches the point of interest (POI, the OB/FVG you want to trade). SMC teaches that early traders enter at this minor swing, their stops sit just beyond it, and price "takes the inducement" before reaching the real POI.

**Mechanical rules:**
- Trendline: connect ≥3 confirmed swing lows whose prices lie within a tolerance (e.g. 0.1 × ATR) of a straight line; "trendline liquidity" = the zone just below the line.
- Inducement: after a BOS up, the first confirmed internal swing low (N = 1) in the pullback leg = IDM. A POI below it is "valid" only after a candle trades below IDM.

**What it's used for:** Filtering entries: SMC traders avoid entering at the first pullback and wait until the inducement has been swept and price is at the POI.

**How to use it:**
1. Example (15m gold): BOS up to $3,624; pullback makes a minor low at $3,614.20 (IDM), bounces to $3,618, then drops to $3,611.50 (IDM swept) into a bullish OB at $3,609–$3,612. The SMC entry is in the OB, stop below its low.
2. If price never sweeps the IDM and turns up from $3,614.20, the SMC trader misses the move by rule.

**Why it's good:** Encourages patience and entries beyond obvious minor stops.

**Why it's bad / risks:** Inducement can be found after the fact for any pullback ("that was the inducement"). Trendlines are among the most subjective tools (→ 7.23).

**Expert notes:** As with all filters, test the base model with and without the IDM condition. If the filter only removes trades without improving expectancy per trade after costs, it is decoration.

**Related:** → 7.23 Trendlines · → 23.7 Internal vs external structure · → 23.16 Sweeps · → 23.23 Order blocks

---

## 23.16 — Liquidity sweeps, raids, stop hunts & runs

**Level:** 🔵 Beginner

**What it is:**
- **Sweep / raid / stop hunt / "liquidity grab":** price trades beyond a liquidity level (a high or low) and then **closes back inside** it, suggesting stops were triggered but there was no follow-through.
- **Run / break:** price trades beyond the level and **closes beyond it** (and keeps going): the liquidity was the *target* and the move continues.
- **Turtle soup (ICT usage):** a sweep of an old high/low traded as a reversal; named after Raschke & Connors' setup that faded failed 20-day breakouts (original rules → 23.53).

**Mechanical rule (bearish sweep of a high H, on timeframe T):** a candle with `high > H + min_penetration` and `close < H`. Variant: allow up to K candles: high > H at candle j, and a close < H by candle j+K, with no close > H + X in between. Choose min_penetration (e.g. $0.10–$0.30 on gold, or 0.05 × ATR) so a single tick doesn't count.

**What it's used for:** The first condition of most ICT reversal models (2022 model, Silver Bullet reversal, Judas swing, NY reversal → Part 2).

**How to use it:**
1. Example (5m gold): Asian high H = $3,609.80. At 08:05 UK a candle prints high $3,611.20, close $3,607.40 → bearish sweep (penetration $1.40, close back inside).
2. A sweep alone is not an entry in ICT; wait for MSS + FVG (→ 23.10, 23.56).
3. Check the timeframe: a 1m "sweep" may be part of a 15m candle that *closed above* H (a run on 15m). State the timeframe in your rules.

**Why it's good:** Captures a real phenomenon: price overshooting obvious levels where stops cluster, then reversing (→ 8.22).

**Why it's bad / risks:** In trends, many sweeps are followed by a run anyway (the "sweep" was just a pause). The same event is a "sweep" on one timeframe and a "breakout" on another.

**Expert notes:** False-breakout reversal is an old setup with a mixed record: Raschke & Connors (1995) published it as Turtle Soup; it is the same idea as Wyckoff's spring/upthrust (→ 7.31) and the "false break" (→ 7.27). Measure, for your gold data, P(reversal of ≥ X within Y minutes | sweep) versus the same for a matched random level.

**Related:** → 7.27 Breakouts vs false breakouts · → 8.22 Stop runs · → 23.53 Turtle soup · → 23.64 PDH/PDL sweep-and-reverse

---

## 23.17 — PD arrays & the PD array matrix

**Level:** 🟡 Intermediate

**What it is:** **PD array** = "premium/discount array": ICT's umbrella term for every price zone that might act as support or resistance. The main ones:
- **Gaps/imbalances:** fair value gap (→ 23.18), inversion FVG (→ 23.20), balanced price range (→ 23.21), volume imbalance, liquidity void, vacuum block (→ 23.22), opening gaps NWOG/NDOG (→ 23.29).
- **Blocks:** order block (→ 23.23), breaker (→ 23.25), mitigation block (→ 23.26), rejection block (→ 23.27), propulsion block (→ 23.28).
- **Levels:** old highs/lows (→ 23.14), equilibrium of a range (→ 23.30), key opens (→ 23.35).

ICT also published a **PD array matrix**: a ranked list of these arrays from the premium side to the discount side of a dealing range, used to decide which zone to expect price to react from. Versions of the list differ between his lectures and student notes, so don't treat any one ordering as canonical.

**What it's used for:** In a bullish bias, you look for *discount* PD arrays (below equilibrium) to buy from; in a bearish bias, *premium* arrays to sell from. The higher-timeframe array sets the zone, a lower-timeframe one the exact entry.

**How to use it:**
1. Define the dealing range and equilibrium first (→ 23.30).
2. List all PD arrays in the relevant half (discount for longs).
3. Prefer arrays that overlap ("confluence"), e.g. an FVG inside an OB inside the OTE zone (→ 23.31). Write the confluence rule down before testing.

**Why it's good:** A checklist of zone types keeps marking consistent.

**Why it's bad / risks:** With a dozen array types on several timeframes, there is almost always *some* array near any price, which makes the method unfalsifiable unless you specify exactly which array and which timeframe you trade.

**Expert notes:** For testing, start with one array type (FVG is the easiest to define) on one timeframe, then add others one at a time and keep only what improves out-of-sample results (→ 11.15).

**Related:** → 23.18 FVGs · → 23.23 Order blocks · → 23.30 Premium/discount · → 23.78 Unfalsifiability

---

## 23.18 — Fair value gaps (BISI & SIBI)

**Level:** 🔵 Beginner

**What it is:** A **fair value gap (FVG)**, also "imbalance" or "inefficiency", is a three-candle pattern where the middle candle moves so fast that candle 1's and candle 3's ranges don't overlap.
- **Bullish FVG (ICT: BISI, "buy-side imbalance, sell-side inefficiency"):** `low[3] > high[1]`. Zone = from `high[1]` (bottom) to `low[3]` (top).
- **Bearish FVG (ICT: SIBI, "sell-side imbalance, buy-side inefficiency"):** `high[3] < low[1]`. Zone = from `high[3]` (bottom) to `low[1]` (top).
- Candle 2 is the displacement candle. The FVG exists only once candle 3 **closes**.
- Size filter: ignore gaps smaller than a threshold (e.g. < 0.1 × ATR(14), or below 2 × your typical spread).

**What it's used for:** ICT's favourite entry zone: in a bullish bias, buy when price retraces into a bullish FVG; in bearish, sell into a bearish FVG. Also used as targets (unfilled FVGs as "internal range liquidity", → 23.12).

**How to use it:**
1. Example (5m gold): candle 1 high $3,602.40; candle 2 opens $3,602.10, closes $3,607.30; candle 3 low $3,606.10. Since $3,606.10 > $3,602.40 → bullish FVG $3,602.40–$3,606.10 (size $3.70); midpoint (consequent encroachment, → 23.19) = $3,604.25.
2. Common entries: limit buy at the top of the gap ($3,606.10), at CE ($3,604.25), or at the bottom ($3,602.40); stop below candle 1's low or below the swing low; target the next BSL.
3. Only trade FVGs aligned with your bias and in discount (longs) or premium (shorts) — otherwise the count of FVGs becomes enormous.

**Why it's good:** Unambiguous, easy to code, and a reasonable proxy for "fast move that may partly retrace".

**Why it's bad / risks:** FVGs are extremely common on low timeframes; "price returns to the gap" is mostly a consequence of normal price wandering. A large independent study (→ 23.77) found gaps were touched *less* often than a matched control level, and that entries at gap edges tracked a random-entry baseline.

**Expert notes:** Pre-ICT traders called similar patterns "gaps", "single prints" (market profile, → 7.20) or "breakaway bars". On a CFD chart, an FVG means your broker's quotes moved quickly, not that the global gold market "skipped" prices. Evidence rating: **C**, leaning negative on the tests available.

**Related:** → 23.19 CE & FVG states · → 23.20 Inversion FVG · → 23.55 FVG continuation · → 23.77 Evidence

---

## 23.19 — Consequent encroachment & FVG states

**Level:** 🟡 Intermediate

**What it is:** **Consequent encroachment (CE)** = the 50% level of a gap: `(top + bottom) ÷ 2`. ICT also uses CE for the midpoint of a long wick. ICT teaches that in a *strong* FVG, candle **bodies** should not close beyond CE on the retest.

FVG life-cycle (mechanical states for a bullish FVG; mirror for bearish):
1. **Open/unmitigated:** price has not traded back to the top edge since candle 3.
2. **Tapped (mitigated):** a later low ≤ top edge.
3. **CE reached:** a later low ≤ CE.
4. **Filled:** a later low ≤ bottom edge.
5. **Invalidated:** a later candle **closes** < bottom edge (candidate for an inversion FVG, → 23.20).
6. **Respected:** tapped, then price moved up by at least X (e.g. 1R or 1 × ATR) before a close below the bottom.

**What it's used for:** Choosing entry depth (top, CE or bottom) and deciding when an FVG is "used up".

**How to use it:**
1. Example: bullish FVG $3,602.40–$3,606.10 → CE $3,604.25. Rule: "limit buy at CE, stop $0.80 below the FVG bottom ($3,601.60), cancel if no fill within 12 candles, invalidate if a 5m body closes below $3,604.25 before fill."
2. Record each FVG's state transitions with timestamps so you can measure fill and respect rates later (→ 23.74).

**Why it's good:** Turns a vague zone into precise orders and states you can measure.

**Why it's bad / risks:** Deeper entries (CE, bottom) get better prices but fill less often and catch the trades that fail; shallow entries fill more but with wider stops. This trade-off often decides the result, not the "concept".

**Expert notes:** Test all three entry depths and report each; if only one works, suspect overfitting. The ForexTester study (→ 23.77) found that once you account for which gaps fill, the limit-at-edge win rate sat *below* the break-even rate for a 1:2 target before costs.

**Related:** → 23.18 FVGs · → 23.24 Mean threshold · → 23.70 R multiples & partials

---

## 23.20 — Inversion fair value gaps

**Level:** 🟡 Intermediate

**What it is:** An **inversion FVG (IFVG)** is an FVG that price has decisively closed through; ICT/SMC traders then expect it to act in the *opposite* role, like support turning into resistance.
- **Bearish IFVG:** a bullish FVG is invalidated by a candle **closing below** its bottom; the zone now acts as resistance.
- **Bullish IFVG:** a bearish FVG is invalidated by a candle **closing above** its top; the zone now acts as support.

**Mechanical rule (bearish IFVG):** bullish FVG [B, T] exists; a later candle closes < B (optionally with displacement, → 23.11) → IFVG = [B, T] flipped to bearish. Entry: limit sell at B (or at CE) on the first retest from below; stop above T plus buffer (or above the swing high); invalidate if a candle closes > T.

**What it's used for:** Fast reversal entries after an MSS, especially in the Silver Bullet and other 1m–5m models where the FVG that "failed" is the first sign of a shift.

**How to use it:**
1. Example (1m gold): bullish FVG $3,598.60–$3,599.90 formed at 14:02 UK. At 14:09 a candle closes at $3,597.80 → bearish IFVG.
2. Price bounces to $3,598.70 at 14:14 (into the zone): short at $3,598.60, stop $3,600.40 (above top + $0.50), risk $1.80; target the session low $3,592.90 → reward $5.70 ≈ 3.2R before spread.
3. Check the spread: a $0.30 round-trip spread is 0.17R of a $1.80 risk, a big cost per trade (→ 23.66).

**Why it's good:** Precise, codeable flip rule.

**Why it's bad / risks:** Tiny 1m zones mean stops of $1–3 on gold, where normal noise and spread can stop you out; many IFVGs are re-inverted immediately.

**Expert notes:** IFVGs are a modern addition to ICT vocabulary (prominent in 2023–24 content). They are the gap equivalent of the "polarity" principle (old support becomes resistance → 7.7), which itself has limited rigorous support beyond order-clustering at round numbers.

**Related:** → 23.18 FVGs · → 23.25 Breakers · → 7.7 Support & resistance

---

## 23.21 — Balanced price range

**Level:** 🟠 Advanced

**What it is:** A **balanced price range (BPR)** forms when a bearish FVG is followed by a bullish FVG (or vice versa) and the two zones **overlap**. The BPR is the overlap (intersection). ICT treats it as a zone where price "has been delivered efficiently in both directions" and expects strong support/resistance there.

**Mechanical rule (bullish BPR):**
1. Bearish FVG A = [Ab, At] forms (down move).
2. Later, a bullish FVG B = [Bb, Bt] forms (up move), with B's candle 1 after A's candle 3, within M candles (e.g. M ≤ 30).
3. Overlap exists if max(Ab, Bb) < min(At, Bt). BPR = [max(Ab, Bb), min(At, Bt)].
4. Bullish BPR = the later FVG is bullish; buy on a retest into it.

**What it's used for:** As a high-confluence entry in V-shaped reversals after a sweep.

**How to use it:**
1. Example (5m gold): bearish FVG $3,594.20–$3,597.00 at 08:15 UK; price sweeps the Asian low and reverses; bullish FVG $3,595.10–$3,598.40 at 08:40. Overlap = [max(3,594.20, 3,595.10), min(3,597.00, 3,598.40)] = **$3,595.10–$3,597.00**.
2. Limit buy at $3,597.00 (top) or CE $3,596.05; stop below the sweep low.

**Why it's good:** Very specific definition — rare events are easier to evaluate honestly.

**Why it's bad / risks:** Rarity means small samples; you need years of intraday data to get even 100 clean examples per window and timeframe (→ 23.76).

**Expert notes:** A BPR is two FVGs plus a reversal; any edge should first show up in the simpler "sweep + reversal" event. Test the simpler event first.

**Related:** → 23.18 FVGs · → 23.20 Inversion FVG · → 23.16 Sweeps

---

## 23.22 — Volume imbalance, liquidity void & vacuum block

**Level:** 🟠 Advanced

**What it is:** Three further "gap" types in ICT:
- **Volume imbalance:** two consecutive candles whose **bodies don't overlap** but whose **wicks do**. Bullish: `min(open[2], close[2]) > max(open[1], close[1])` and `low[2] ≤ high[1]`. Zone = between the top of candle 1's body and the bottom of candle 2's body. (If even the wicks don't overlap, it's a true price gap.)
- **Liquidity void:** a long, one-directional run where price moved through a range with little or no two-way trade: operationally, ≥3 consecutive same-direction candles each forming an FVG with the next (a chain of overlapping FVGs), or a leg whose length ≥ 3 × ATR with ≤ 20% candle overlap. ICT expects it to be revisited ("filled").
- **Vacuum block:** a gap created by a scheduled event or session break where no trading occurred: weekend gaps, the daily futures break, or a news print that jumps.

**What it's used for:** Additional targets/entries; ICT says price tends to "rebalance" these.

**How to use it:**
1. Example (volume imbalance, 15m gold): candle 1 open $3,600.20, close $3,603.80, high $3,604.60; candle 2 open $3,604.30, close $3,609.10, low $3,603.50. Bodies: top of 1 = $3,603.80, bottom of 2 = $3,604.30 → body gap $0.50; wicks overlap ($3,603.50 ≤ $3,604.60) → volume imbalance $3,603.80–$3,604.30.
2. On CFD charts, many "volume imbalances" are simply one quote update between candle close and next open; small ones (≤ spread) are noise. Filter by size.

**Why it's good:** Precise definitions are possible.

**Why it's bad / risks:** On a 24-hour CFD feed, the next candle's open almost always equals the previous close ± one tick, so meaningful volume imbalances are mostly session opens, news or weekend events — and those are better described as gaps (→ 23.29).

**Expert notes:** "Gaps get filled" has some support in the sense that many partial gaps are revisited, but "always" is false (→ 8.13). Measure fill rates versus control levels at the same distance.

**Related:** → 23.18 FVGs · → 23.29 NWOG & NDOG · → 8.13 Weekend gaps

---

## 23.23 — Order blocks: definition & validity rules

**Level:** 🟡 Intermediate

**What it is:** An **order block (OB)** is the last opposite-coloured candle (or run of candles) before a displacement move that breaks structure. ICT's story: it is where large orders were placed, and price returns there so those orders can be "mitigated" (closed at breakeven) or added to.
- **Bullish OB:** the last **down-close** candle (close < open) before an up-move that displaces and closes above a prior swing high. If several down-close candles are consecutive, the OB can be the whole series (zone from the series' highest high to lowest low).
- **Bearish OB:** the last **up-close** candle before a down-move that displaces and closes below a prior swing low.
- **Key levels (bullish):** the OB **open** (ICT's preferred entry: "the opening price of the down-close candle"), the **mean threshold** (50% of the body, → 23.24), and the OB **low** (stop beyond it). SMC courses often use the full high–low range as the zone.

**Validity rules (a synthesis of ICT and common SMC teaching; choose and fix your set):**
1. **Displacement:** the move away from the OB meets your displacement rule (→ 23.11) and ideally leaves an FVG.
2. **Structure:** the move closes beyond a confirmed swing (BOS or MSS).
3. **Liquidity:** the OB itself swept a prior low (bullish) before the move — optional but common.
4. **Unmitigated:** first return only; once price has traded into the zone, it's "used".
5. **Location:** bullish OBs only in discount, bearish only in premium (→ 23.30).
6. **Bias:** aligned with the higher-timeframe draw on liquidity (→ 23.37).
7. **Invalidation:** a candle **body closes** beyond the far side (bullish: below the OB low; strict version: below the mean threshold).

**What it's used for:** Entry zones on retracements; also reference levels for breakers and mitigation blocks when they fail (→ 23.25–23.26).

**How to use it:**
1. Example (15m gold): last down-close candle before the rally: open $3,592.80, close $3,589.60, high $3,593.40, low $3,588.70. The next three candles rally and close above the swing high at $3,598.50, leaving an FVG → valid bullish OB.
2. Limit buy at the OB open $3,592.80; stop $0.60 below the low = $3,588.10 (risk $4.70); target BSL $3,612.00 (reward $19.20 ≈ 4.1R).

**Why it's good:** Rules 1–7 are codeable; the idea that price often retests the origin of a breakout is a testable "pullback" hypothesis.

**Why it's bad / risks:** Before displacement is defined, nearly every swing has a "last opposite candle". In the independent tests found (→ 23.77), order-block conditions were present in most gap setups and did not improve results; the gold H1 test of "first touch of a fresh order block" lost in every year 2022–2025 after costs.

**Expert notes:** The OB is the SMC version of a classic **supply/demand zone** or **breakout pullback**. The claim that it marks "institutional orders" is unverifiable on a CFD chart. Evidence rating **C** (tests found: negative).

**Related:** → 23.24 Mean threshold · → 23.25 Breakers · → 23.11 Displacement · → 23.77 Evidence

---

## 23.24 — Mean threshold

**Level:** 🟡 Intermediate

**What it is:** **Mean threshold (MT)** = 50% of an order block's **body**: `(open + close) ÷ 2` for a single-candle OB; for a multi-candle OB, the midpoint between the series' first open and last close (or, in some teaching, of the whole high–low range — specify which). ICT's rule: in a valid OB, price should not **close** beyond the MT on the retest; if it does, the OB is considered weak or failed. (Consequent encroachment is the same 50% idea applied to FVGs and wicks, → 23.19.)

**What it's used for:** A tighter invalidation level and an alternative, deeper entry inside the OB.

**How to use it:**
1. Example: bullish OB open $3,592.80, close $3,589.60 → MT = (3,592.80 + 3,589.60) ÷ 2 = **$3,591.20**.
2. Rule set A ("open entry"): limit buy $3,592.80, stop below OB low; exit early if a 5m body closes below $3,591.20 before price moves +1R.
3. Rule set B ("MT entry"): limit buy $3,591.20; stop below OB low ($3,588.10) → risk $3.10 vs $4.70 for A, but fewer fills.

**Why it's good:** Gives a measurable "this zone isn't holding" signal before the full stop.

**Why it's bad / risks:** An early-exit rule changes the payoff profile; it may cut losers short but also exits many trades that would have worked. Only a test tells you which effect dominates.

**Expert notes:** Treat MT as a parameter (entry depth/early exit) in your test grid and check robustness, rather than as a law.

**Related:** → 23.23 Order blocks · → 23.19 CE · → 23.71 Trade management

---

## 23.25 — Breaker blocks

**Level:** 🟠 Advanced

**What it is:** A **breaker** is an order block that **failed** after a liquidity sweep and now acts in the opposite direction.
- **Bullish breaker (sequence):** swing low L1 → swing high H1 → price falls to a **lower low** L2 (sweeping sell-side liquidity below L1) → price rallies and **closes above H1** (MSS). The breaker is the **last up-close candle(s) at H1** before the fall to L2 (i.e. the bearish OB that failed). On a return down into it, look for longs.
- **Bearish breaker:** swing high H1 → swing low L1 → **higher high** H2 (sweeping buy-side liquidity above H1) → price falls and **closes below L1**. The breaker is the **last down-close candle(s) at L1** before the rally to H2. On a return up into it, look for shorts.

**Mechanical rule (bullish):** confirmed swings L1 < H1 in that order; L2 < L1 after H1; then a close > H1. Zone = high–low (or body) of the last up-close candle before the H1→L2 leg. Entry on first retest; stop below the breaker low (tight) or below L2 (wide); invalidation = close below the breaker low.

**What it's used for:** The "breaker model" (→ 23.54) and the Unicorn model (breaker + FVG, → 23.48).

**How to use it:**
1. Example (5m gold): L1 $3,585.00; H1 $3,597.40, where the last up-close candle has open $3,594.10, close $3,597.00, high $3,597.40, low $3,593.60; drop to L2 $3,581.80 (sweep of L1); rally closes $3,599.20 (> H1) → bullish breaker $3,593.60–$3,597.40.
2. Long on retest at $3,597.00 (top of body), stop $3,593.00 (below breaker low − $0.60), risk $4.00; target next BSL $3,610.00 → 3.25R.

**Why it's good:** The required sequence (sweep, then break) is specific, so it can be tested as an event study.

**Why it's bad / risks:** The tight stop sits inside a zone price has just traded through twice; the wide stop (below L2) often makes the R-multiple poor.

**Expert notes:** A breaker is a structural version of "failed breakdown → reversal" (Wyckoff spring plus sign of strength, → 7.31). It needs both a sweep and an MSS, so it's rarer than an OB.

**Related:** → 23.23 Order blocks · → 23.26 Mitigation blocks · → 23.48 Unicorn · → 23.54 Breaker model

---

## 23.26 — Mitigation blocks

**Level:** 🟠 Advanced

**What it is:** A **mitigation block** is like a breaker but **without the liquidity sweep**: price makes a **failure swing** instead.
- **Bearish mitigation block:** swing high H1 → swing low L1 → **lower high** H2 (fails to exceed H1) → close below L1. The block is the last **down-close** candle(s) at L1 before the rally to H2 (a bullish OB that failed). Sell its retest.
- **Bullish mitigation block:** swing low L1 → swing high H1 → **higher low** L2 (fails to go below L1) → close above H1. The block is the last **up-close** candle(s) at H1. Buy its retest.

ICT's story: traders who bought at L1 are trapped; when price returns to L1 they "mitigate" (exit near breakeven), adding selling pressure.

**What it's used for:** Continuation entries after a trend change confirmed by a failure swing, as opposed to a sweep.

**How to use it:**
1. Example (15m gold): H1 $3,624.00, L1 $3,608.50 (last down-close candle there: high $3,610.90, low $3,608.50), lower high H2 $3,619.80, then a close at $3,605.70 (< L1) → bearish mitigation block $3,608.50–$3,610.90.
2. Short at $3,608.50 on the retest, stop $3,611.50, risk $3.00; target PDL $3,592.00 → 5.5R.

**Why it's good:** Distinguishes two reversal shapes (sweep vs failure swing) that you can test separately.

**Why it's bad / risks:** Same issues as breakers; plus the failure-swing reversal is the textbook Dow-theory signal (→ 7.6), so any edge isn't specific to ICT.

**Expert notes:** If you test both breakers and mitigation blocks, compare results: ICT's narrative implies breakers (with a sweep) should be stronger. If they aren't, the "liquidity" component adds nothing.

**Related:** → 23.25 Breakers · → 23.9 CHoCH · → 7.6 Market structure

---

## 23.27 — Rejection blocks

**Level:** 🟠 Advanced

**What it is:** A **rejection block** forms at a swing high or low marked by **long wicks**. For a **bearish rejection block** at a swing high: the zone from the **highest candle body** (max of open/close among the candles at the high) up to the **highest wick**. ICT teaches selling when price returns into the wick zone, with a stop just above the wick high. **Bullish** mirror at a swing low: zone from the lowest body down to the lowest wick.

**Mechanical rule (bearish):** confirmed swing high at candle *i*; wick_top = high[i]; body_top = max(open, close) over candles i−1, i, i+1; require (wick_top − body_top) ≥ 0.5 × ATR(14) (a "long wick"). Entry: limit sell at body_top (or the wick CE); stop wick_top + buffer; invalidation = a body close above body_top before entry, or any trade above wick_top.

**What it's used for:** Entries at equal highs/lows or old highs where price previously wicked through and rejected.

**How to use it:**
1. Example (1H gold): swing high wick to $3,631.40; highest body close $3,626.20 (wick $5.20; ATR $8.00, so ≥ $4.00 ✔). Rejection block $3,626.20–$3,631.40, CE $3,628.80.
2. Two days later price rallies back: sell at $3,626.20, stop $3,632.20 (risk $6.00); target $3,602.00 (reward $24.20 ≈ 4.0R).

**Why it's good:** Clear stop location: if price trades above the wick high, the rejection failed.

**Why it's bad / risks:** Old wicks are exactly the buy-side liquidity ICT expects to be run; the same level is a "rejection block" if you sell and "BSL" if you buy. You must decide in advance which applies, or it becomes hindsight.

**Expert notes:** The wick-rejection idea overlaps with pin-bar trading (→ 7.25), which has weak evidence on its own.

**Related:** → 7.25 Candlestick patterns · → 23.12 Liquidity · → 23.19 CE

---

## 23.28 — Propulsion blocks

**Level:** 🔴 Expert

**What it is:** A **propulsion block** is an order block that forms **after price has traded into an earlier order block** in the same direction: the candle that tapped the old OB becomes a new, higher (bullish) or lower (bearish) springboard. ICT teaches it's a sign of strong momentum and that price should only return to its **mean threshold**, not deeper.

**Mechanical rule (bullish):** existing bullish OB₁ (→ 23.23). A later down-close candle C trades into OB₁ (low[C] ≤ top of OB₁) and is followed by a displacement up that closes above the most recent swing high. C is the propulsion block. Entry on retest at C's MT; stop below C's low (or below OB₁'s MT); invalidation = close below C's MT.

**What it's used for:** Adding to or re-entering trends after a successful OB retest.

**How to use it:**
1. Example (15m gold): OB₁ $3,588.70–$3,593.40. Hours later a down-close candle C (open $3,596.20, close $3,592.90, low $3,591.80) dips into OB₁, then a rally breaks $3,604.00. C's MT = (3,596.20 + 3,592.90) ÷ 2 = $3,594.55. Limit buy $3,594.55, stop $3,591.20, risk $3.35.

**Why it's good:** Fully codeable once OBs are coded.

**Why it's bad / risks:** It is a third-order construct (OB of an OB, with MT rules) — rare, parameter-heavy and prone to overfitting.

**Expert notes:** Skip it until simpler pieces show an edge in your tests. Complexity is not evidence.

**Related:** → 23.23 Order blocks · → 23.24 Mean threshold · → 11.10 Overfitting

---

## 23.29 — Opening gaps: NWOG & NDOG

**Level:** 🟡 Intermediate

**What it is:**
- **NWOG (New Week Opening Gap):** the price range between Friday's close (17:00 New York) and the Sunday reopen (18:00 New York). In UK time that's normally **Friday 22:00** and **Sunday 23:00** (21:00 and 22:00 in DST mismatch weeks, → 8.3).
- **NDOG (New Day Opening Gap):** the range between the 17:00 NY close and the 18:00 NY reopen each weekday (the CME daily break; spot CFD feeds also pause about then, → 8.9). Usually tiny.
- ICT references the **CE** of each NWOG and keeps the last several (e.g. five) NWOGs on the chart as magnets/support-resistance.

**Mechanical rule:** NWOG = [min(Fri close, Sun open), max(Fri close, Sun open)]; ignore if width < threshold (e.g. $0.50). CE = midpoint. Track touches and full fills.

**What it's used for:** As weekly reference levels and targets; ICT teaches price often trades back to the NWOG or its CE during the week.

**How to use it:**
1. Example: Friday close $3,604.30; Sunday open $3,611.90 → NWOG $3,604.30–$3,611.90 (width $7.60), CE $3,608.10.
2. Monday: price holds above $3,611.90 and later returns to $3,608.10 during London → ICT traders look for longs at CE if their weekly bias is bullish.
3. Don't trade the first minutes after the Sunday open: spreads are wide and the open price itself may be unreliable on CFD feeds (→ 8.13).

**Why it's good:** Objective, calendar-defined levels.

**Why it's bad / risks:** Your CFD broker's Sunday "open" can differ from futures by several dollars (first quote vs first trade), so the gap itself depends on the feed. Futures NWOGs also reflect the futures–spot basis.

**Expert notes:** "Gaps fill" is partly true and partly an artefact (most gold gaps are small relative to the weekly range, so price trades back through them by chance). Compare NWOG fill rates with the probability of touching a random level at the same distance from the open (→ 8.13, 23.76).

**Related:** → 8.13 Weekend gaps · → 23.22 Vacuum block · → 23.35 Key opens

---

## 23.30 — Dealing ranges, premium, discount & equilibrium

**Level:** 🔵 Beginner

**What it is:** A **dealing range** is the range between a significant swing low and swing high that currently contains price. Its 50% level is **equilibrium (EQ)**. Above EQ is **premium** (expensive), below EQ is **discount** (cheap). ICT rule: **buy in discount, sell in premium**, in the direction of the bias.

**Mechanical definition options:**
1. The most recent confirmed **ITL and ITH** (→ 23.6) that bracket current price.
2. The leg that produced the last BOS (→ 23.8): from its origin swing to its extreme.
3. A calendar range: previous day, previous week, or the IPDA 20-day high/low (→ 23.41).
Pick one per timeframe.

**What it's used for:** Filtering entries: only take longs in discount PD arrays, shorts in premium ones.

**How to use it:**
1. Example (1H gold): dealing range ITL $3,548.00 to ITH $3,628.00 → EQ = (3,548 + 3,628) ÷ 2 = **$3,588.00**. Premium above $3,588, discount below.
2. Bullish bias: ignore bullish FVGs/OBs above $3,588; look for longs in discount arrays (e.g. an FVG at $3,571–$3,575). Bearish bias: look for shorts in premium arrays only.
3. Some traders add quarter levels (25%/75%) — "deep discount" below $3,568 here.

**Why it's good:** A simple, codeable "don't chase" filter; it is essentially "buy pullbacks in uptrends".

**Why it's bad / risks:** Strong trends often don't retrace to discount; the filter then keeps you out of the best moves. Dealing-range choice drives the result.

**Expert notes:** Buying pullbacks within trends is a reasonable idea in principle (trend + short-term mean reversion), but its gold-specific intraday evidence is thin. The gold H1 SMC test (→ 23.77) found the trend + premium/discount filter cut losses versus no filter but still did not produce a profit after costs (profit factor ≈ 0.99).

**Related:** → 23.31 OTE · → 23.17 PD arrays · → 7.21 Fibonacci · → 10.13 Mean reversion

---

## 23.31 — Optimal trade entry (OTE)

**Level:** 🟡 Intermediate

**What it is:** **OTE** is ICT's preferred retracement zone: between the **62% and 79%** retracement of a swing (the impulse leg), with **70.5%** as the "sweet spot". ICT's Fibonacci tool settings typically include 0, 0.5 (EQ), 0.62, 0.705, 0.79, 1, and extensions shown as negative numbers (e.g. −0.27, −0.62, −1, −2) for targets.

**Mechanical rule (long):** impulse leg from swing low A to swing high B (confirmed, ideally one that produced a BOS/MSS). OTE zone = [B − 0.79 × (B − A), B − 0.62 × (B − A)]. Entry: limit at 0.705 (or 0.62); stop below A (100%); targets at extensions above B: B + 0.27 × (B − A), B + 0.62 × (B − A), or opposing liquidity.

**What it's used for:** Entry depth in trend pullbacks; often combined with an FVG or OB inside the zone.

**How to use it:**
1. Example (15m gold): A = $3,560.00, B = $3,620.00, leg = $60.
   - 62%: 3,620 − 37.20 = **$3,582.80**; 70.5%: 3,620 − 42.30 = **$3,577.70**; 79%: 3,620 − 47.40 = **$3,572.60**.
   - Long limit at $3,577.70; stop $3,559.00 (below A, −$1 buffer) → risk $18.70.
   - Targets: −0.27 = 3,620 + 16.20 = **$3,636.20** (reward $58.50 ≈ 3.1R); −0.62 = 3,620 + 37.20 = **$3,657.20** (≈ 4.3R).
2. Only take the OTE if the zone lies in discount (it always does for 62–79% of a leg) and your bias is bullish.

**Why it's good:** Precise, easy to code; deep entries give good R multiples.

**Why it's bad / risks:** Deep retracements fill less often, and a 79% retracement in a weak move often continues to 100% (stop). There is no evidence that 62/70.5/79 are special numbers rather than arbitrary choices.

**Expert notes:** Fibonacci ratios have no rigorous support as special levels (→ 7.21). If OTE works in your data, check whether 55–75% or 65–85% works equally well; if it does, the "OTE" label adds nothing beyond "buy a deep pullback".

**Related:** → 7.21 Fibonacci · → 23.30 Premium/discount · → 23.49 OTE model · → 23.32 Std-dev projections

---

## 23.32 — Standard-deviation projections

**Level:** 🟠 Advanced

**What it is:** ICT's target method: take a **reference range** and project multiples of it beyond the range, calling them "standard deviations" (they are not statistical standard deviations, just multiples of a range). Common reference ranges:
- the **manipulation/displacement leg** of a setup (e.g. from the sweep extreme to the MSS break),
- the **CBDR**, **Asian range** or **Flout** (→ 23.36),
- an opening range.
Commonly cited multiples: **−1, −2, −2.5, −4** (and −4.5 in some content), measured beyond the range extreme in the trade direction. Treat the exact set as variable between sources.

**Mechanical rule:** range R = high − low. For a short projection: level_k = low − k × R; for long: level_k = high + k × R.

**What it's used for:** Setting profit targets and anticipating where a session's high/low might form.

**How to use it:**
1. Example: Asian range $3,590.00–$3,602.00 (R = $12).
   - Below: −1 = $3,578.00; −2 = $3,566.00; −2.5 = $3,560.00; −4 = $3,542.00.
   - Above: +1 = $3,614.00; +2 = $3,626.00.
2. Bearish day bias: first target $3,578, second $3,566; ICT students often look for the day's low between the −2 and −2.5 levels.
3. Record which projection actually contained the daily extreme over many days; that frequency, not a teacher's claim, tells you whether it's useful.

**Why it's good:** Scales targets to recent volatility (like ATR-based targets → 7.14).

**Why it's bad / risks:** With several multiples and several reference ranges, *some* projection will always be near the day's high/low after the fact.

**Expert notes:** Honest test: compare hit rates of "Asian range × k" targets with "ATR × k" targets of equal average distance. If they're the same, you've learned that ranges scale with volatility, which is already known (→ 8.7).

**Related:** → 23.36 CBDR & Asian range · → 7.14 ATR · → 23.70 Targets & partials

---

## 23.33 — Killzones in UK time (with DST mismatch weeks)

**Level:** 🔵 Beginner

**What it is:** **Killzones** are ICT's preferred trading windows, defined in **New York time**. Lists vary between ICT lectures and third-party indicators; this is the most commonly cited set ⏳ (check against the source you follow):

| Killzone | New York time | UK time (normal: NY + 5) | UK in mismatch weeks (NY + 4) | What else happens in gold |
|---|---|---|---|---|
| Asian | 20:00–00:00 | 01:00–05:00 | 00:00–04:00 | SGE day session from 01:00/02:00 UK (→ 8.4) |
| London | 02:00–05:00 | 07:00–10:00 | 06:00–09:00 | European desks arrive; LBMA AM auction just after, at 10:30 UK |
| New York AM | 07:00–10:00 (index traders often use 08:30–11:00) | 12:00–15:00 (13:30–16:00) | 11:00–14:00 | 13:20 COMEX day open, 13:30 US data, 14:30 US equities |
| London close | 10:00–12:00 | 15:00–17:00 | 14:00–16:00 | 15:00 LBMA PM auction |
| New York PM | 13:30–16:00 | 18:30–21:00 | 17:30–20:00 | 18:30 COMEX settlement; 19:00 FOMC on meeting days |

The mismatch weeks are the ~2–3 weeks in March (US on summer time, UK not yet) and ~1 week around late October/early November (UK back on GMT, US not yet) (→ 8.3). In those weeks everything shifts **one hour earlier** in UK time. LBMA auctions are fixed to London time and do *not* shift.

**What it's used for:** Restricting entries to high-activity windows, avoiding the dead hours (late NY, early Asia) and setting time-based trade cut-offs.

**How to use it:**
1. Put the UK column in your trading plan, plus a calendar reminder for each clock change (→ 20.2).
2. Example: a UK trader working 09:00–17:00 can realistically use only the London killzone before work (07:00–09:00 of it) or the NY PM killzone in the evening.
3. Decide how a killzone applies: "entry signal must occur inside", or "setup can start before, entry inside". Code exactly that.

**Why it's good:** Time-of-day filters have a real basis: gold's volatility and liquidity follow a stable intraday pattern (→ 8.7), and spreads are tightest in London/NY hours (→ 8.15).

**Why it's bad / risks:** Killzones are where *volatility* is, not where *direction* is predictable. They also contain the news spikes where stops slip.

**Expert notes:** You don't need ICT to justify trading London/NY hours; any intraday strategy should be tested by hour (→ 8.7). The useful test: does a given model's expectancy differ by killzone after costs? Often it does — but check whether the difference survives out of sample.

**Related:** → 8.2 The 24-hour cycle · → 8.3 UK times & DST · → 8.7 Volatility by hour · → 23.34 Macros · → 23.66 Spreads at each killzone

---

## 23.34 — ICT "macros"

**Level:** 🟠 Advanced

**What it is:** ICT teaches that within each session there are short **"algorithmic macro"** windows (20–30 minutes) when the price algorithm "seeks liquidity or rebalances an FVG". He hasn't published a single fixed list; community indicators converge on roughly these New York-time windows ⏳ (end times vary between sources):

| Macro | New York | UK normal | UK mismatch |
|---|---|---|---|
| London 1 | 02:33–03:00 | 07:33–08:00 | 06:33–07:00 |
| London 2 | 04:03–04:30 | 09:03–09:30 | 08:03–08:30 |
| NY pre-market | 08:50–09:10 | 13:50–14:10 | 12:50–13:10 |
| NY AM 1 | 09:50–10:10 | 14:50–15:10 | 13:50–14:10 |
| NY AM 2 | 10:50–11:10 | 15:50–16:10 | 14:50–15:10 |
| NY lunch | 11:50–12:10 | 16:50–17:10 | 15:50–16:10 |
| NY PM | 13:10–13:40 (some: 13:50) | 18:10–18:40 | 17:10–17:40 |
| Last hour | 15:15–15:45 | 20:15–20:45 | 19:15–19:45 |

**What it's used for:** Fine-tuning entries ("take the setup only if the sweep or entry happens inside a macro") and expecting short bursts of directional movement.

**How to use it:**
1. Treat macros as a hypothesis to test: for each window, compute gold's average absolute 5-minute move and the frequency of new session highs/lows, versus the 20 minutes before and after.
2. Example of interpretation: if 14:50–15:10 UK shows larger moves, check whether that's explained by the 15:00 LBMA PM auction and the 10:00 NY data releases (e.g. ISM, JOLTS), which fall in that window, rather than by an "algorithm".

**Why it's good:** Precise time windows are easy to test.

**Why it's bad / risks:** Most macro windows straddle known events (10:00 NY data, the equity open at 09:30, the 15:00 London auction, lunchtime); the "algorithm" story adds no testable prediction beyond "volatility clusters at known times".

**Expert notes:** The macros were described mainly for US index futures. Their relevance to gold specifically is untested in any public study I could find. Evidence rating **C/unknown**.

**Related:** → 23.33 Killzones · → 8.7 Volatility by hour · → 8.8 LBMA auctions · → 6.5 Time zones

---

## 23.35 — Key opening prices: midnight open, true day open, 08:30 & others

**Level:** 🟡 Intermediate

**What it is:** ICT uses opening prices as daily reference levels that split the day into premium (above) and discount (below):
- **New York midnight open (00:00 NY = 05:00 UK; 04:00 in mismatch weeks):** ICT's main daily reference, often called the **"true day open"** in ICT content. (Quarterly theory uses "true open" to mean the start of the second quarter of any cycle, which for the day is also 00:00 NY, → 23.42.)
- **08:30 NY open (13:30 UK):** the price at the US data release time; reference for the New York session.
- **09:30 NY (14:30 UK):** US equity open (more relevant to indices, but a volatility point for gold too).
- **COMEX open (08:20 NY = 13:20 UK):** the traditional gold/silver futures day-session start; some gold traders substitute it for 08:30 (this is an adaptation, not core ICT).
- **Daily open (18:00 NY = 23:00 UK), weekly open (Sunday 18:00 NY), monthly and quarterly opens.**

**What it's used for:** Power of Three (→ 23.38): on a bullish day, ICT expects price to trade *below* the midnight open (manipulation) before rallying, and to buy only below it. Bearish days: sell only above it.

**How to use it:**
1. Mark the 00:00 NY price on the chart each day. Example: midnight open $3,598.40.
2. Bullish bias: only take long entries below $3,598.40 during London/NY AM; bearish bias: only shorts above it.
3. Test it: over a few years, how often does gold's day close above the midnight open after trading below it in London? Compare with the base rate for any day.

**Why it's good:** A single objective level per day; easy filter.

**Why it's bad / risks:** Using an opening price as a premium/discount line is equivalent to "buy below today's open in an up-day", which can only be known to be an up-day afterwards.

**Expert notes:** Day-open levels are widely watched and have some intraday reference value; claims that the midnight NY price is special for gold (which trades heaviest in London and New York day hours) are untested in any published research. Rating **C**.

**Related:** → 23.38 Power of Three · → 23.29 NWOG/NDOG · → 23.33 Killzones

---

## 23.36 — CBDR, the Asian range & the Flout

**Level:** 🟠 Advanced

**What it is:** Three quiet-period ranges ICT uses to project the next day's high/low:
- **CBDR (Central Bank Dealers Range):** **14:00–20:00 NY** (= **19:00–01:00 UK**; 18:00–00:00 in mismatch weeks). Often measured using candle bodies rather than wicks. In FX, ICT treats a CBDR of **≤ 40 pips** as "ideal"; there's no ICT figure specific to gold.
- **Asian range:** **20:00–00:00 NY** (= **01:00–05:00 UK**). (Many non-ICT traders, and 10.15 in this vault, use 00:00–07:00 UK instead.)
- **Flout:** a combined range used when the CBDR is too wide or contains news: from the CBDR period through to midnight NY (commonly ~15:00–00:00 NY; boundaries vary between write-ups ⏳).

**What it's used for:** Standard-deviation projections (→ 23.32): ICT teaches that in a bullish day the low often forms 1–2 "SDs" below the CBDR/Asian range, and the high 2–4 SDs above. These are claims, not documented statistics.

**How to use it:**
1. Compute the CBDR on bodies. Example: highest body $3,603.50, lowest body $3,597.50 → CBDR = $6.00.
2. Bullish bias: watch for the London low between −1 SD ($3,591.50) and −2 SD ($3,585.50); targets +2 to +4 SD above ($3,615.50–$3,627.50).
3. If the CBDR contains an FOMC statement (19:00 UK) or is unusually wide, use the Asian range or Flout instead.
4. Log the realised day high/low in SD units for a few hundred days to see the real distribution.

**Why it's good:** Converts a quiet range into volatility-scaled reference levels.

**Why it's bad / risks:** Gold's CBDR includes the 18:30 UK COMEX settlement and late-US trading, and the FOMC window on meeting days, so it is not "quiet" in the same way as an FX pair's. Several projection levels give many chances to be "right".

**Expert notes:** A quiet-range-to-next-session expansion is a real volatility pattern (→ 8.7). Whether CBDR-based projections beat simple ATR multiples is untested publicly; do the comparison in 23.32.

**Related:** → 23.32 Std-dev projections · → 23.33 Killzones · → 10.15 Asian range breakout · → 8.4 Asian session

---

## 23.37 — Daily bias & the higher-timeframe narrative

**Level:** 🟡 Intermediate

**What it is:** **Daily bias** is your expectation, before the session, of whether today is more likely to trade up to buy-side liquidity or down to sell-side liquidity. ICT builds it top-down: monthly/weekly/daily **draw on liquidity** (the next obvious target), where price sits in the higher-timeframe dealing range, and recent daily candle behaviour. The **narrative** is the written story: "Daily is bullish, last week's high is untaken, we're in discount after taking last Thursday's low; today I want longs below the midnight open targeting PDH."

**Mechanical bias rules (common ICT-student versions; test before trusting):**
1. **Previous-day close rule:** if yesterday closed above the day-before's high → bullish (target yesterday's high/next BSL); closed below the day-before's low → bearish; closed inside → look for which side was swept: swept the high and closed back inside → bearish; swept the low and closed back inside → bullish; otherwise neutral/no trade.
2. **Draw-on-liquidity rule:** target = the nearest untaken daily-timeframe old high/low or unfilled daily FVG; bias = direction to it, provided price is not in the wrong half of the daily dealing range (e.g. bullish only if in discount or just broke structure up).
3. **Higher-timeframe filter:** daily bias must agree with the weekly structure (last weekly BOS direction).

**What it's used for:** Deciding which side to trade; all ICT entry models assume a bias.

**How to use it:**
1. Example: Tuesday high $3,621.30, low $3,589.70. Wednesday trades to $3,587.40 (below Tuesday's low) and closes $3,604.80 (back inside) → bullish under rule 1; target Wednesday's high $3,618.90, then $3,621.30.
2. Write the narrative in your journal before 07:00 UK; don't change it intraday unless a predefined invalidation occurs (e.g. a 1H close below Wednesday's low).

**Why it's good:** Pre-commitment prevents flip-flopping and revenge trades (→ 13.21).

**Why it's bad / risks:** Bias is where most discretion hides; with flexible rules every losing day becomes "bias was wrong", and every winning day "bias was right", and nothing is learned.

**Expert notes:** Bias rules are the easiest part to test: score each day's bias against the actual close-to-close direction or "which side was hit first". A bias rule that is right only ~50% of the time isn't a bias. Daily directional predictability in gold is low in academic tests; time-series momentum works on weekly-to-monthly horizons, not reliably day to day (→ 10.8, 22.21).

**Related:** → 23.12 Liquidity · → 23.30 Dealing ranges · → 23.38 Power of Three · → 10.27 Macro swing trading

---

## 23.38 — Power of Three (AMD) & the Judas swing

**Level:** 🟡 Intermediate

**What it is:**
- **Power of Three (PO3):** ICT's description of a candle (daily, weekly, or session) as three phases: **Accumulation** (quiet range near the open), **Manipulation** (a false move *against* the eventual direction, taking liquidity), **Distribution** (the real move). Often called **AMD**. For a **bullish daily candle**: open → trade below the open (forming the low) → rally → close near the high. The open-to-low part is the manipulation.
- **Judas swing:** the specific false move early in the day — typically from the **midnight NY open** through the London session (about **00:00–05:00 NY = 05:00–10:00 UK**) — that goes opposite to the daily bias, sweeps a nearby level (often the Asian high or low), then reverses.

**Mechanical version (bullish day):**
1. Bias bullish (→ 23.37). Reference open O = midnight NY open.
2. Between 00:00 and 05:00 NY, price trades below O and sweeps the Asian low (or another SSL).
3. A bullish MSS on 5m/15m follows (→ 23.10).
4. Expect distribution: the day high forms later (NY AM/PM), ideally near a BSL target or +2 to +4 SD projections.

**What it's used for:** Timing: don't buy the first move up in London if your bias is bearish; wait for it to fail (and vice versa).

**How to use it:**
1. Example: bias bullish; midnight open $3,598.40; Asian low $3,592.10. At 08:20 UK price drops to $3,590.80 (Judas swing, sweep of Asian low), then a 5m MSS above $3,596.00 at 08:45 leaves an FVG. Entry in that FVG, stop below $3,590.80, target PDH $3,621.30 (→ 23.52).
2. Measure: on bullish days (close > open), in what share did the low occur between 05:00 and 10:00 UK? Then ask the harder question: could you *tell in advance* that it was a bullish day?

**Why it's good:** It describes a real shape: on up-days, the low often comes early, because a low that comes late leaves little time to close much higher.

**Why it's bad / risks:** That shape is partly a tautology: almost any day that closes near its high had its low earlier. The hard part is knowing the day's direction in advance, which PO3 assumes.

**Expert notes:** Classic predecessors: Wyckoff's spring/upthrust (→ 7.31), Larry Williams' and Toby Crabel's work on daily open behaviour and opening-range patterns. Test PO3 *forward*: at 05:00 NY, with only information available then, does your rule predict the close's side of the open better than chance?

**Related:** → 23.35 Key opens · → 23.52 Judas swing model · → 23.57 PO3 day model · → 7.31 Wyckoff

---

## 23.39 — Weekly profiles

**Level:** 🟠 Advanced

**What it is:** ICT's templates for how a week unfolds, defined by the day on which the week's high or low forms. Commonly cited profiles (names vary slightly):
- **Classic Tuesday low (high) of the week:** Monday consolidates/manipulates, Tuesday sweeps and forms the week's low (bullish) or high (bearish), then expansion Wednesday–Thursday.
- **Wednesday low (high) of the week:** the manipulation extends to Wednesday (often with mid-week news) before the weekly expansion.
- **Consolidation Thursday reversal:** Monday–Wednesday consolidate or trend; Thursday (often with news) reverses the week.
- **Consolidation mid-week rally/decline:** quiet start, mid-week expansion.
- **Seek & destroy:** choppy week, both sides raided, no clean expansion (often around holidays or major events) — ICT advises standing aside.
- **Wednesday weekly reversal:** a trend in the first half reverses mid-week.

**What it's used for:** Expecting *when* in the week to look for the weekly extreme, and avoiding trading Monday's ranges or Friday's late moves.

**How to use it:**
1. Label your gold history: for each week (Sunday open to Friday close, NY), record the weekday of the high and of the low (→ 23.74 for code).
2. Compute frequencies (e.g. "in what % of up-weeks did the low form on Monday or Tuesday?"). Compare with a base rate: with five trading days, a naive guess is ~20% per day, but highs/lows are mechanically more likely near the start and end of any period (because an extreme set early in a trending week isn't revisited).
3. Only trade a profile if your data shows a usable, stable difference — and if you can identify which profile is playing out *before* the move, not after.

**Why it's good:** Organises the week; discourages over-trading on Mondays.

**Why it's bad / risks:** Six profiles cover almost every possible week, so the labels can only be applied afterwards; real-time identification is the whole problem.

**Expert notes:** The distribution of the weekday of weekly highs/lows has a known U-shape even for random walks (extremes cluster at the start and end of the window — the arcsine law for random walks). Any "Tuesday low" statistic must beat that baseline, not 20%.

**Related:** → 23.38 Power of Three · → 23.58 Weekly profile trades · → 11.10 Data snooping

---

## 23.40 — SMT divergence: gold vs silver, gold vs DXY

**Level:** 🟠 Advanced

**What it is:** **SMT divergence** (ICT calls it "Smart Money Technique"/"Smart Money Tool") is a **failure to confirm** between two correlated markets at the same time: one makes a new high (or low) while the other does not. ICT reads the failure as a sign the sweep is a trap and a reversal is likely.
- **Positively correlated pair (gold vs silver, XAU vs XAG; or spot gold vs GC futures; or gold vs gold miners):** bearish SMT = gold makes a higher high while silver makes a lower high (or vice versa) at the same swing; bullish SMT = one makes a lower low, the other a higher low.
- **Inversely correlated pair (gold vs DXY, the dollar index):** invert one series. Bearish SMT for gold = gold makes a higher high while DXY makes a **higher low** (it fails to make the matching lower low).

**Mechanical rule (bearish, gold vs silver):** using the same timeframe and clock, find gold swing highs G1 < G2 and the silver swing highs S1, S2 formed within ±k candles of G1 and G2 (e.g. k = 2). Bearish SMT if G2 > G1 and S2 ≤ S1. Signal confirmed when G2 is confirmed (N candles later).

**What it's used for:** Extra confirmation for reversal models (→ 23.59), usually at killzone sweeps of Asian/London highs/lows.

**How to use it:**
1. Example (5m, London killzone): gold sweeps the Asian high: G1 $3,609.80 → G2 $3,611.20 (higher high). Silver at the same times: S1 $42.36 → S2 $42.29 (lower high) → bearish SMT. A bearish MSS in gold then becomes the entry trigger.
2. Check the correlation regime first: gold/silver and gold/DXY correlations vary a lot (→ 14.28); SMT on weakly correlated pairs is noise.

**Why it's good:** Uses a second, independent-ish data stream; the idea of "breadth" confirmation is old (Dow theory's Industrials/Transports confirmation).

**Why it's bad / risks:** Silver is noisier and moves on its own industrial story (→ 14.3); divergences happen constantly on 1–5m charts. Matching swings "at the same time" requires a precise window, otherwise you can find an SMT anywhere.

**Expert notes:** No public study I found tests SMT on gold. Inter-market confirmation is reasonable in principle, but as with everything here, compare the model's results with and without the SMT condition.

**Related:** → 14.2 Silver · → 14.23 The dollar & DXY · → 14.28 Measuring correlation · → 23.59 SMT-confirmed reversals · → 7.26 Divergences

---

## 23.41 — IPDA data ranges (20/40/60 days) & quarterly shifts

**Level:** 🔴 Expert

**What it is:** ICT claims the "Interbank Price Delivery Algorithm" references the highs and lows of the last **20, 40 and 60 trading days** when deciding where to deliver price next, and looks **forward** a similar horizon. He also describes **quarterly shifts**: roughly every 3–4 months the market makes a major turn as the 60-day reference window rolls.

**Mechanical version:** for each day *t*, compute the highest high and lowest low over the previous 20, 40 and 60 trading days (excluding today). These six levels (plus any unfilled daily FVGs inside them) are the candidate higher-timeframe draws on liquidity.

**What it's used for:** Choosing swing targets and the higher-timeframe dealing range (→ 23.30, 23.37).

**How to use it:**
1. Example: on a given day, the 20-day range is $3,532–$3,648, the 40-day $3,498–$3,701, the 60-day $3,470–$3,792 (illustrative). If price is at $3,560 with a bullish daily structure, the 20-day high $3,648 is the first IPDA draw.
2. Check whether the 20/40/60-day high or low was taken within the next 20 days in your data, versus random levels of equal distance.

**Why it's good:** Rolling N-day highs/lows are perfectly objective, and they *are* meaningful in a different literature: **Donchian channels / Turtle breakout rules** (20- and 55-day breakouts) underpin trend-following, which does have evidence (→ 7.28, 10.11).

**Why it's bad / risks:** The "algorithm" is unfalsifiable; "quarterly shifts" are vague enough that some turn can always be found near a quarter boundary.

**Expert notes:** Note the irony: ICT treats 20-day extremes mainly as *reversal* liquidity (Turtle Soup), while the Turtle traders bought 20-day *breakouts*. Both cannot be generally right on the same horizon; your gold data can tell you which (if either) has worked recently, after costs.

**Related:** → 7.28 Donchian & trend-following · → 10.11 Turtle rules · → 23.53 Turtle soup · → 23.3 IPDA

---

## 23.42 — Quarterly theory (SMC-adjacent)

**Level:** 🔴 Expert

**What it is:** **Quarterly theory** is an ICT-derived framework popularised in **2023** by an independent educator known as **"Trader Daye"** (Jevaunie Daye) ⏳. It says every time cycle divides into **four quarters**, which follow **A–M–D–X**: **A**ccumulation, **M**anipulation, **D**istribution and **X** (reversal or continuation), sometimes starting at X (XAMD).
- Cycles: year (four calendar quarters), month (weeks), week (days), day (four 6-hour sessions), session (four 90-minute blocks), and smaller "micro" quarters.
- Daily cycle in New York time (common version): 18:00–00:00 (Asia), 00:00–06:00 (London), 06:00–12:00 (NY AM), 12:00–18:00 (NY PM). In UK time (normal): 23:00–05:00, 05:00–11:00, 11:00–17:00, 17:00–23:00.
- Each 6-hour session splits into four 90-minute blocks (e.g. Asia: 18:00–19:30, 19:30–21:00, 21:00–22:30, 22:30–00:00 NY).
- **True open:** the opening price of the **second quarter** of any cycle (for the day: 00:00 NY, matching ICT's midnight open). Price above the true open = premium for that cycle.

**What it's used for:** Timing within a session: e.g. expect manipulation in Q2 and the real move in Q3 of the London or NY session; use the true open as a premium/discount line.

**How to use it:**
1. Mark the true open for the session/day.
2. Example: NY AM session 06:00–12:00 NY (11:00–17:00 UK); its Q2 starts 07:30 NY (12:30 UK); true open = price at 12:30 UK, say $3,601.20. Bullish bias: look for a manipulation below $3,601.20 in 12:30–14:00 UK, then longs.
3. Test the claim directly: do Q3 blocks show more directional movement than Q1 blocks after adjusting for known volatility peaks (13:30 data, 14:30 equity open)?

**Why it's good:** Very precise time boundaries → straightforward to test.

**Why it's bad / risks:** With fractal cycles at every scale, some cycle will always appear to fit. Details (session boundaries, weekly mapping) differ between sources.

**Expert notes:** Not part of ICT's own core teaching. No independent evidence found. Rating **C/unknown**.

**Related:** → 23.38 Power of Three · → 23.35 Key opens · → 23.33 Killzones

---

## 23.43 — ICT vs YouTube SMC: differences & a vocabulary map

**Level:** 🟡 Intermediate

**What it is:** "SMC" as taught by many YouTube/Instagram/Telegram educators is a simplified, partly renamed version of ICT, often mixed with Wyckoff and supply-and-demand trading. Key differences:
- **Structure:** SMC uses **BOS/CHoCH** with internal/external swings; ICT uses **MSS** (sweep + displacement), STH/ITH/LTH.
- **Entry zones:** SMC centres on **order blocks** and "POIs" (points of interest) with **inducement**; ICT leans more on **FVGs**, breakers, OTE and time.
- **Time:** ICT is time-heavy (killzones, macros, midnight open, PO3); much SMC content ignores time apart from sessions.
- **Bias:** ICT builds bias from higher-timeframe liquidity and IPDA ranges; SMC often uses "HTF structure + POI".

**Vocabulary map:**

| Term you'll hear | Where it comes from | Plain-English / older equivalent |
|---|---|---|
| BOS | SMC (ICT also uses "break in market structure") | Dow theory higher high/lower low |
| CHoCH | SMC | First counter-trend structure break |
| MSS | ICT | Failed breakout + structure break |
| Liquidity sweep / stop hunt / turtle soup | ICT; Raschke & Connors 1995 | False breakout, Wyckoff spring/upthrust |
| Order block / POI | ICT / SMC | Supply/demand zone, breakout origin |
| FVG / imbalance | ICT | 3-bar gap, single prints (market profile) |
| Breaker / mitigation block | ICT | Polarity (old support → resistance) after failure |
| Inducement (IDM) | SMC | Minor swing likely to be stopped out |
| Premium/discount | ICT | Upper/lower half of range; buy pullbacks |
| OTE | ICT | 62–79% Fibonacci retracement |
| Killzone | ICT | Session time filter |
| Judas swing / PO3 / AMD | ICT | Opening fake-out; Wyckoff phases |
| SMT divergence | ICT | Inter-market non-confirmation |
| IPDA 20/40/60 | ICT | Rolling N-day high/low (Donchian) |

**What it's used for:** Translating between teachers so you don't buy the same idea twice, and finding older literature on each idea.

**How to use it:** When a course "reveals" a concept, find its row above and search for the older term's evidence (→ 7.24–7.31, 23.79).

**Why it's good:** Strips the mystique; shows most pieces are testable classic ideas.

**Why it's bad / risks:** Mixing definitions from different teachers within one backtest produces an unclear, untestable hybrid.

**Expert notes:** Choose **one** definition set (e.g. this section's), write it into your rulebook, and keep it for the whole test. Changing definitions after seeing results is data snooping (→ 11.10).

**Related:** → 7.32 SMC/ICT summary · → 7.31 Wyckoff · → 23.2 Origins · → 23.44 How to read the model rulebooks
