# 28 — Named strategies & famous trading methods

> Every well-known named trading method in one place: Dow, Livermore, Wyckoff, Elliott, Gann, Darvas, Donchian, the Turtles, Wilder, Weinstein, O'Neil, Minervini, Raschke, Connors, Larry Williams, Crabel, Fisher, Brooks, Carter, Hosoda, Bollinger, the alternative chart systems, the money-management "systems" (grid, martingale, Kelly), the portfolio methods (All Weather, risk parity, DCA, dual momentum) and the famous gold-specific approaches. For each one you get who invented it, the exact rules as published or as commonly coded, what it is supposed to exploit, how it applies to gold (XAU/USD), and an honest evidence rating. Many of these methods were built for US stocks or exchange futures with real volume, so the gold notes explain what changes on a 24-hour OTC market quoted by CFD brokers.
> **Not financial advice.** A famous name is not evidence: most of these methods were published with the author's own, unaudited results, most were never tested out of sample, and several (martingale, grid) mathematically guarantee eventual ruin when leverage is involved. Test any rule on your own data with realistic costs before risking money (→ 11 Backtesting).

**Contents**
28.1 How to use this section: named methods, origins & the evidence scale · 28.2 Dow Theory · 28.3 Livermore I: the line of least resistance, probing & pyramiding · 28.4 Livermore II: pivotal points & the Market Key · 28.5 Wyckoff I: the three laws, the Composite Man & the five-step method · 28.6 Wyckoff II: accumulation schematics, phases & events · 28.7 Wyckoff III: distribution schematics, phases & events · 28.8 Wyckoff IV: the nine tests, P&F cause counts, re-accumulation & Wyckoff on gold · 28.9 Elliott Wave I: the impulse, the three rules & wave degrees · 28.10 Elliott Wave II: zigzags, flats, triangles, combinations & diagonals · 28.11 Elliott Wave III: guidelines & wave personality · 28.12 Elliott Wave IV: Fibonacci relationships, making counts testable & the evidence · 28.13 Gann I: the man, the claims & Gann angles · 28.14 Gann II: the Square of Nine, time cycles & an honest verdict · 28.15 The Darvas box · 28.16 Donchian systems: the 4-week rule & channel breakouts · 28.17 Turtle Trading I: N, units & portfolio limits · 28.18 Turtle Trading II: Systems 1 & 2, stops, pyramiding & exits on gold · 28.19 Wilder's systems: Parabolic SAR, the Volatility System & DMI · 28.20 ATR channel systems: Keltner's original rule & the Chandelier exit · 28.21 Moving-average crossover systems: golden cross, death cross, triple MA & the 10-month rule · 28.22 Weinstein stage analysis · 28.23 CAN SLIM (William O'Neil) · 28.24 Minervini SEPA & the Trend Template · 28.25 Minervini's Volatility Contraction Pattern (VCP) · 28.26 Street Smarts (Raschke & Connors): the book & its philosophy · 28.27 Raschke's Holy Grail · 28.28 Turtle Soup & Turtle Soup Plus One · 28.29 80-20s · 28.30 The Anti · 28.31 Momentum Pinball & the 2-period ROC · 28.32 Other Street Smarts setups: ADX Gapper, Whiplash, gap reversals, ID/NR4 & Wolfe Waves · 28.33 Larry Williams I: volatility breakout · 28.34 Larry Williams II: %R, Oops!, smash days & other patterns · 28.35 Toby Crabel I: opening-range breakout & the stretch · 28.36 Toby Crabel II: NR4, NR7, inside days & range contraction · 28.37 Connors RSI(2) · 28.38 Connors II: TPS, Double 7s, R3, cumulative RSI & ConnorsRSI · 28.39 Mark Fisher's ACD I: opening range, A and C · 28.40 Mark Fisher's ACD II: pivot range, the number line & gold · 28.41 Al Brooks' price-action setups (summary) · 28.42 The TTM Squeeze (John Carter) · 28.43 Ichimoku trading systems · 28.44 Heikin Ashi strategies · 28.45 Renko & range-bar strategies · 28.46 Kagi & three-line break · 28.47 Point & Figure methods · 28.48 Bollinger I: the Squeeze (Method I) · 28.49 Bollinger II: walking the bands, W-bottoms & M-tops (Methods II & III) · 28.50 Grid trading · 28.51 Martingale & anti-martingale · 28.52 Pairs trading: distance & cointegration methods · 28.53 Carry strategies · 28.54 CTA-style trend following · 28.55 Mean-reversion families · 28.56 Breakout families · 28.57 News straddles & event brackets · 28.58 Seasonal methods · 28.59 Sentiment & contrarian methods · 28.60 The Kelly criterion & Ed Thorp · 28.61 All Weather, risk parity & the Permanent Portfolio · 28.62 DCA, value averaging & the 4% rule · 28.63 Dual momentum & tactical asset allocation · 28.64 Famous gold-specific approaches I: ratio & valuation methods · 28.65 Famous gold-specific approaches II: macro, flow & sentiment rules

---

## 28.1 — How to use this section: named methods, origins & the evidence scale

**Level:** 🟢 Zero

**What it is:** A *named strategy* is a trading method that carries its inventor's or a book's name ("the Turtle rules", "Wyckoff", "the Holy Grail"). Some are fully mechanical *systems* (every entry, exit and size is a rule a computer can follow). Others are *methods* or *frameworks* (a way of reading charts that needs judgement). A few are *money-management schemes* (martingale, Kelly), and some are *portfolio recipes* (All Weather, DCA).

**What it's used for:** Named methods are the shared vocabulary of trading. You will meet them in books, forums, YouTube and job interviews. Knowing the exact original rules lets you (a) spot when a guru has changed or misquoted them, (b) code and test them yourself, and (c) borrow the good parts (often the risk rules) without the folklore.

**How to use it:**
1. Read the **original rules** given in each topic. Where the original is vague, the topic gives the version "as commonly coded" and says so.
2. Note the **evidence rating** used throughout this vault:
   - **(A)** strong independent evidence (many studies, many markets, out of sample).
   - **(B)** some evidence or mixed evidence.
   - **(C)** widely used but little independent evidence.
   - **(D)** myth or unfalsifiable (cannot be proven wrong, so cannot be tested).
3. Read the **gold notes**: gold trades almost 24 hours, five days a week; spot and CFD charts have no central volume (only broker *tick volume*, the count of price changes; → 7.18); daily bars differ by broker time zone (→ 11.6); and gold's typical daily range in late 2026 was tens of dollars (→ 7.14) ⏳.
4. Convert every fixed-point rule from the 1930s–1990s (e.g. "6 points", "5 ticks") into a **volatility-scaled** rule (a multiple of ATR, the average true range) before using it on gold at $3,000–$5,000.
5. Test the rule on gold before trading it (→ 11.35 Worked example: a full honest test).

**Why it's good:** You learn from a century of trader experience, and many of these methods contain sound risk ideas (cut losses, let winners run, size by volatility).

**Why it's bad / risks:** Most famous results are the author's own unaudited claims, published after the fact. Survivorship bias is huge: we remember Livermore and the Turtles, not the thousands who used similar methods and failed. Many methods were built for US stocks in eras with higher trading costs and less competition.

**Expert notes:** The pattern across this section: methods based on **trend/momentum** and **volatility-scaled risk** have the best independent support (→ 10.8); short-term **mean reversion** has support in stock indices but less in commodities; **pattern-and-cycle schools** (Elliott, Gann) are largely untestable; and **martingale/grid** schemes are mathematically doomed with leverage. Where this section overlaps with Section 10 (gold strategies), Section 10 has the gold-specific evidence and this section has the full original rulebooks.

**Related:** → 10.3 How to read the ratings · → 11.2 Hypothesis first · → 22.21 Evidence: other gold "patterns" · → 25 Chart & candlestick pattern encyclopedia · → 26 Indicator encyclopedia

---

## 28.2 — Dow Theory

**Level:** 🔵 Beginner

**What it is:** The oldest framework of technical analysis, built from the *Wall Street Journal* editorials of **Charles H. Dow** (co-founder of Dow Jones & Co., died 1902), developed by **William Peter Hamilton** (*The Stock Market Barometer*, 1922) and codified by **Robert Rhea** (*The Dow Theory*, 1932). Its commonly listed tenets:
1. **The averages discount everything** (all known information is in the price).
2. **The market has three trends:** *primary* (months to years), *secondary* (corrections lasting weeks to months that typically retrace about one-third to two-thirds of the primary move) and *minor* (days).
3. **Primary trends have three phases:** accumulation (informed buyers), public participation (the big trend), and excess/distribution.
4. **The averages must confirm each other** (originally the Industrials and the Rails, now the Transports). A signal in one average is not valid until the other confirms.
5. **Volume must confirm the trend** (rising on moves with the trend).
6. **A trend is assumed to continue until there is a definite signal that it has reversed.**

**What it's used for:** Identifying the primary trend and its reversal. It is also the origin of "higher highs and higher lows" (→ 24 Price action & market structure).

**How to use it (mechanical version, as commonly coded):**
1. Mark swing highs and lows on daily closes. A *secondary reaction* is a pullback of at least ~3 weeks or one-third of the prior move (Rhea's guidelines; exact thresholds vary by author).
2. **Bull signal:** after a secondary reaction makes a higher low, the average closes above the high of the previous rally, **and** the confirming average does the same.
3. **Bear signal:** after a rally fails at a lower high, the average closes below the previous reaction low, and the confirming average agrees.
4. **Gold adaptation:** gold has no "Rails". Common substitutes are confirmation by **silver** (→ 14.2), by **gold miners** (GDX; → 14.16), or by **gold in other currencies** (gold in GBP/EUR confirming a USD breakout means it is not just dollar weakness; → 14.21).
5. **Worked example (illustrative):** XAU/USD rallies to $3,800, falls to $3,620 (a reaction of $180 on a $600 prior advance = 30%, roughly one-third), then rallies through $3,800. Silver must also close above its own prior rally high. If silver fails to confirm, the Dow trader waits.

**Why it's good:** Simple, logical and robust: "trend continues until proven otherwise" is the core of all trend following. The confirmation idea reduces false signals.

**Why it's bad / risks:** Very late: signals come after a large part of the move. Thresholds ("one-third", "three weeks") are fuzzy, so two Dow theorists can disagree. Volume confirmation is unavailable on spot gold (use COMEX futures volume; → 7.18).

**Expert notes:** Alfred Cowles (1934) tested Hamilton's calls and concluded they underperformed. **Brown, Goetzmann & Kumar (*Journal of Finance*, 1998)** re-examined Hamilton's 1902–1929 editorials and found his timing calls produced positive risk-adjusted returns. That is one practitioner, one market, one era. Evidence rating: **(B)** for the trend-persistence idea (it is a form of time-series momentum; → 10.8), **(C)** for the inter-average confirmation rule applied to gold.

**Related:** → 7.6 Trend & market structure · → 10.8 Trend following & time-series momentum · → 14.27 Inter-market analysis · → 24 Price action & market structure

---

## 28.3 — Livermore I: the line of least resistance, probing & pyramiding

**Level:** 🔵 Beginner

**What it is:** **Jesse Livermore** (1877–1940), the most famous speculator of the early 20th century, known for shorting the 1907 and 1929 crashes and for going bankrupt several times. His ideas come from Edwin Lefèvre's thinly fictionalised biography *Reminiscences of a Stock Operator* (1923) and his own short book *How to Trade in Stocks* (1940). Core ideas:
- **The line of least resistance:** prices move in the direction where they meet the least opposing supply or demand. Your job is not to predict but to wait until price shows which way that is, usually by breaking out of a range, and then go with it.
- **Probing (test positions):** enter with a small part of the intended size; add only if the market proves you right.
- **Pyramiding:** add to winners, never to losers. "Never average losses" is the most quoted Livermore rule.
- **Sitting tight:** "It was never my thinking that made the big money for me. It was my sitting" (from *Reminiscences*). The money is made by holding through the big move, not by trading often.
- **Timing and patience:** wait for the right moment (the pivotal point; → 28.4), and trade leaders in leading groups.

**What it's used for:** A philosophy of trend trading and position building that influenced Darvas, O'Neil, Minervini, the Turtles and almost every breakout trader.

**How to use it (the probing plan, as described by biographer Richard Smitten; exact splits vary by source):**
1. Decide the full position size first, using a fixed risk budget (→ 12.5).
2. Enter **20%** on the breakout. Add another **20%** only if price moves in your favour, another **20%** on further confirmation, and the final **40%** once the trend is clearly established.
3. If the first probe shows a loss, close it. Do not add.
4. **Worked example on gold:** full plan = 10 oz CFD. Buy 2 oz at a range breakout of $3,700. Add 2 oz at $3,740, 2 oz at $3,780 and 4 oz at $3,830. Average price = (2×3,700 + 2×3,740 + 2×3,780 + 4×3,830) ÷ 10 = (7,400 + 7,480 + 7,560 + 15,320) ÷ 10 = 37,760 ÷ 10 = **$3,776**. A single stop under the most recent swing low then protects the whole position. Note the trade-off: the average price is higher, so a pullback to $3,776 erases all profit.

**Why it's good:** Losses stay small (only a small probe is at risk when you are wrong) and size builds when you are right. It forces patience and discipline.

**Why it's bad / risks:** Livermore himself broke his own rules and died broke (by suicide, in 1940). The heavy final add (40%) makes the position fragile to a normal pullback. Much of *Reminiscences* is storytelling, not a tested system.

**Expert notes:** The modern formal version of "probe and pyramid" is the Turtle add-every-½N rule (→ 28.18) and percent-risk anti-martingale sizing (→ 28.51). Evidence rating: **(B)** for the underlying trend-following and loss-cutting principles, **(C)** for the specific split percentages.

**Related:** → 12.26 Scaling in & scaling out · → 12.27 Pyramiding · → 28.4 Livermore II · → 32 Market theory, behaviour & trading wisdom

---

## 28.4 — Livermore II: pivotal points & the Market Key

**Level:** 🟡 Intermediate

**What it is:**
- **Pivotal points:** price levels where, in Livermore's words in *How to Trade in Stocks*, the real trend is decided. A **reversal pivotal point** marks a change of the basic trend; a **continuation pivotal point** confirms that an existing trend is resuming after a pause. Livermore acted only after price penetrated the pivotal point, never in anticipation, and treated a failure to follow through after the break as a danger signal to exit.
- **The Market Key:** a hand-recorded system in the same book. Each day's price is written in one of **six columns**: *Secondary Rally, Natural Rally, Upward Trend, Downward Trend, Natural Reaction, Secondary Reaction*. A price moves from one column to another only when it reverses by a set threshold, which Livermore set at roughly **6 points** for the leading stocks of his day, with about **3 points** beyond a pivotal point taken as confirmation. Key prior extremes (the last price in a column before a switch) were underlined and became pivotal points.

**What it's used for:** Filtering noise: you only record and act on moves big enough to matter, and you define objective trend changes.

**How to use it (simplified, volatility-scaled version for gold; the scaling is a modern adaptation, not Livermore's):**
1. Choose a reversal threshold R (Livermore's 6 points) and confirmation C (his 3 points). For gold, one common adaptation uses percentages (e.g. R = 6%, C = 3%), as some modern indicator versions do; another uses ATR multiples (e.g. R = 3 × daily ATR, C = 1.5 × ATR).
2. Record daily closes in the Upward Trend column while price keeps making new highs.
3. When price falls R from the last recorded high, start recording in Natural Reaction. The last Upward Trend price becomes a pivotal point.
4. If price then rises C above that pivotal point, the uptrend resumes (continuation buy). If instead price falls C below the previous Natural Reaction low, the trend has turned down.
5. **Worked example:** daily ATR = $60, so R = $180, C = $90. Gold's last Upward Trend price is $3,800. It falls to $3,620 ($180 drop) → Natural Reaction; $3,800 is the pivotal point. It rallies to $3,890 ($3,800 + $90) → uptrend confirmed; buy.

**Why it's good:** It is one of the first fully specified trend-filter systems, close in spirit to Point & Figure (→ 28.47) and to the swing-structure rules used in modern price action (→ 24).

**Why it's bad / risks:** Livermore's original rules contain ambiguous cases (how secondary columns interact), so coded versions differ. Fixed-point thresholds do not translate to gold at $3,000+; the scaling choice changes results a lot (test it; → 11.27).

**Expert notes:** Livermore's "pivotal point" (a decision level) is not the same as the floor-trader "pivot point" formula (H+L+C)/3 (→ 7.22). There is no published independent test of the Market Key on gold; treat it as **(C)**. Its value today is as a lesson in filtering noise and only trading confirmed breaks.

**Related:** → 7.22 Pivot points · → 28.3 Livermore I · → 28.47 Point & Figure · → 24 Price action & market structure

---

## 28.5 — Wyckoff I: the three laws, the Composite Man & the five-step method

**Level:** 🟡 Intermediate

**What it is:** **Richard D. Wyckoff** (1873–1934) was a broker, publisher (*The Magazine of Wall Street*; *The Ticker*) and teacher who studied how large operators of his era accumulated and distributed stock. He founded what became the Stock Market Institute. His method has three building blocks:
- **The three fundamental laws:**
  1. **Supply and demand:** price rises when demand exceeds supply and falls when supply exceeds demand. You judge which is winning by comparing price bars and volume.
  2. **Cause and effect:** a trading range (the *cause*, a period of accumulation or distribution) produces a later trend (the *effect*) whose size is proportional to the size of the cause. Wyckoff measured the cause with Point & Figure counts (→ 28.8).
  3. **Effort vs result:** volume (effort) should be matched by price movement (result). Big volume with little progress warns that the move is being absorbed by the other side.
- **The Composite Man (Composite Operator):** a teaching device. Imagine one big operator behind all the large money: he accumulates quietly at low prices, marks prices up, distributes to the public at high prices, then marks them down. Study the market as if you were trying to read his intent.
- **The five-step approach:**
  1. Determine the present position and probable future trend of the overall market.
  2. Select assets in harmony with that trend (stronger than the market in an uptrend).
  3. Select assets with a "cause" at least equal to your minimum price objective.
  4. Decide whether the asset is ready to move (the nine buying/selling tests; → 28.8).
  5. Time your commitment with a turn in the overall index.

**What it's used for:** Reading trading ranges: is this range accumulation (a base before a rally) or distribution (a top before a fall)?

**How to use it on gold:**
1. Use a chart with real volume: **COMEX GC futures** (→ 2.12). On spot/CFD you only have tick volume, a rough proxy (→ 7.18).
2. Step 1 for gold = the macro trend (real yields, dollar; → 5). Step 2 = is gold stronger than silver/miners or the reverse?
3. Apply effort vs result on each test of a range edge: e.g. a day with 2× average volume that only moves $10 on a $60-ATR market is absorption.

**Why it's good:** Teaches you to think about who is on the other side, to see ranges as campaigns, and to wait for tests rather than chase. Much of ICT/SMC is repackaged Wyckoff (→ 23.2).

**Why it's bad / risks:** The Composite Man is a metaphor; there is no single operator in a market as large as gold. Labelling is subjective and easy to do with hindsight.

**Expert notes:** Key modern teachers: Hank Pruden (*The Three Skills of Top Trading*, 2007), David Weis (*Trades About to Happen*, 2013; Weis Wave volume), and Wyckoff Analytics (Roman Bogomazov, Bruce Fraser). Evidence: **(C)**. Its ideas (volume-price relationship, ranges preceding trends) are reasonable, but there is very little independent testing because the method is hard to specify mechanically.

**Related:** → 7.31 Wyckoff method · → 23.2 Origins: ICT, SMC & the Wyckoff roots · → 27 Order flow, volume & auction market theory · → 28.6 Wyckoff II

---

## 28.6 — Wyckoff II: accumulation schematics, phases & events

**Level:** 🟠 Advanced

**What it is:** The **accumulation schematic** is Wyckoff's model of a base. It is divided into **phases A–E** and named **events**:
- **Phase A — stopping the downtrend:**
  - **PS (Preliminary Support):** first substantial buying after a long fall; volume and spread widen.
  - **SC (Selling Climax):** panic selling on very wide range and very high volume, often closing well off the low.
  - **AR (Automatic Rally):** a reflex bounce as selling dries up; its high marks the top of the range.
  - **ST (Secondary Test):** price revisits the SC area on lower volume and narrower range, confirming that supply has eased.
- **Phase B — building the cause:** the longest phase. Several STs and rallies inside the range; large interests absorb supply. Sometimes an *upthrust action* (UA) pokes above the AR or an "ST as a sign of weakness" dips below the SC.
- **Phase C — the test:**
  - **Spring** (or **shakeout**): a break below the range support that quickly reverses back inside, trapping late sellers and triggering stops. A *terminal shakeout* is a deeper, violent version. Pruden classified springs by volume (a low-volume #3 spring is the strongest buy signal).
  - **Test of the spring:** a later dip on low volume that holds above the spring low.
- **Phase D — markup within the range:**
  - **SOS (Sign of Strength):** a wide-spread rally on rising volume to the top of the range or beyond.
  - **LPS (Last Point of Support):** a shallow, low-volume pullback after the SOS.
  - **JAC (Jump Across the Creek)** and **BU/BUEC (Back-Up to the Edge of the Creek):** the "creek" is the wavy resistance line along the range top; price jumps over it, then backs up to test it as support.
- **Phase E — markup:** price leaves the range and trends up, with pullbacks that are now higher lows.

**What it's used for:** Finding low-risk long entries: after a spring/test (Phase C) or at an LPS/BU (Phase D).

**How to use it (mechanical approximation for testing):**
1. **Range:** define SC as a bar with range > 2 × ATR(20) and volume > 2 × 20-day average after a 20%+ decline (thresholds are a modern coding choice). AR high = highest high in the 10 bars after SC.
2. **Spring:** a close back inside the range within 1–3 bars of a break below the SC low.
3. **Entry:** buy stop above the spring bar's high; stop below the spring low. Or buy at an LPS after an SOS closes above the AR.
4. **Worked example (illustrative):** range $3,500–$3,700; spring to $3,470, closes at $3,520. Buy stop $3,535, stop $3,460 → risk $75/oz. Wyckoff target from the cause (→ 28.8) or at least the range height ($200) above the breakout: $3,900.

**Why it's good:** The spring entry gives a tight, logical stop and a large target when it works; it also explains why "obvious" support breaks so often fail.

**Why it's bad / risks:** Most breaks of support are *not* springs: they are the start of the next leg down. You only know which after the fact, which is why hindsight Wyckoff charts look perfect. Phases often get re-labelled as the range evolves.

**Expert notes:** The schematics are ideal types; real ranges are messier (no SC, multiple springs, no spring at all — the "LPS without spring" variant). The spring is the ancestor of ICT's "liquidity sweep" and Raschke's Turtle Soup (→ 28.28). Evidence **(C)**; test the spring rule mechanically before trusting it.

**Related:** → 28.7 Wyckoff III · → 28.28 Turtle Soup · → 23.16 Liquidity sweeps · → 7.27 Breakouts vs false breakouts

---

## 28.7 — Wyckoff III: distribution schematics, phases & events

**Level:** 🟠 Advanced

**What it is:** The mirror of accumulation: a top where large interests sell to the public.
- **Phase A — stopping the uptrend:** **PSY (Preliminary Supply)**, the first heavy selling; **BC (Buying Climax)**, a wide-range, high-volume surge often on euphoric news; **AR (Automatic Reaction)**, the sharp drop that sets the range bottom; **ST (Secondary Test)** of the BC on lower volume.
- **Phase B — building the cause:** repeated tests; **UT (Upthrust)**, a brief move above resistance that fails; **mSOW (minor Sign of Weakness)**.
- **Phase C — the test:** **UTAD (Upthrust After Distribution)**, a decisive break above the range that fails, trapping breakout buyers. (Not every distribution has a UTAD.)
- **Phase D:** **SOW (Sign of Weakness)**, a wide-spread drop to or through the range bottom ("the ice"); **LPSY (Last Point of Supply)**, a weak, low-volume rally that fails below resistance.
- **Phase E — markdown:** price leaves the range downward. A rally back to the broken support that fails is the classic short entry.

**What it's used for:** Spotting tops and finding low-risk short entries (at a UTAD failure or an LPSY).

**How to use it:**
1. Look for a climactic up-move after a long advance: wide range, record volume, often a news-driven "blow-off".
2. Mark the AR low and the BC high as the range.
3. Short a UTAD: price breaks above the BC high, then closes back inside. Sell stop below the UTAD bar's low; stop above the UTAD high.
4. Or short an LPSY: after a SOW breaks the range low, a rally on falling volume that stalls below the old support.
5. **Gold case study (hindsight, illustrative):** gold's parabolic run to **$5,589 on 28 January 2026** and the 30 January crash (→ 15.23) is the kind of event Wyckoffians label a buying climax followed by an automatic reaction. Whether the following months were a distribution range or simply a fast markdown is a labelling choice made after the fact.

**Why it's good:** Distribution analysis warns you not to buy euphoric breakouts and shows where trapped buyers will sell.

**Why it's bad / risks:** In strong bull markets, what looks like distribution often turns out to be **re-accumulation** (a pause before more upside; → 28.8). Shorting gold tops early is a classic way to lose money in bull phases.

**Expert notes:** Wyckoffians check *effort vs result* at the highs: rising volume with stalling price warns of supply. On gold, ETF outflows and COT managed-money liquidation (→ 9.5) are modern "supply" evidence that a price-volume-only Wyckoffian of the 1930s did not have. Evidence **(C)**.

**Related:** → 28.6 Wyckoff II · → 15.23 2026 record & crash · → 9.5 Managed money in gold · → 25 Chart & candlestick pattern encyclopedia

---

## 28.8 — Wyckoff IV: the nine tests, P&F cause counts, re-accumulation & Wyckoff on gold

**Level:** 🔴 Expert

**What it is:**
- **The nine buying tests** (Wyckoff course; summarised): (1) downside objective accomplished; (2) activity bullish (volume rises on rallies, falls on reactions); (3) preliminary support and selling climax visible; (4) relative strength: the asset is stronger than the market; (5) downward trendline (supply line) broken; (6) higher lows; (7) higher highs; (8) the asset is out of its downtrend and in a base; (9) the potential profit is at least three times the risk to the stop. The **nine selling tests** are the mirror image.
- **Point & Figure (P&F) cause count:** on a P&F chart (→ 28.47), count the number of columns across the base along a chosen line (usually from the LPS back to the PS or SC). Target = count × box size × reversal, added to the low (or the LPS) to give a range of objectives.
- **Re-accumulation / re-distribution:** a range inside an existing trend that pauses the move. It looks like distribution in real time; Phase C often features a spring or shakeout below the range.
- **Modern additions:** David Weis's **Weis Wave** (cumulative volume per price swing, showing which waves have the effort) and the **Wyckoff Wave** index.

**What it's used for:** Turning Wyckoff from chart reading into a checklist (nine tests) and estimating targets (P&F counts).

**How to use it (P&F count worked example on gold):**
1. Build a P&F chart: box size $10, 3-box reversal.
2. Along the LPS line at $3,560, count 14 columns across the base.
3. Count = 14 × $10 × 3 = **$420**. From the LPS: $3,560 + $420 = **$3,980**. From the base low of $3,480: $3,900. The two numbers give a target zone of **$3,900–$3,980**.
4. Combine with test 9: entry $3,580, stop $3,470 (risk $110). The nearer target ($3,900) offers $320, i.e. 2.9× risk; the farther ($3,980) offers $400, i.e. 3.6× risk. Test 9 (≥ 3:1) is met only for the farther target, so a strict Wyckoffian might wait for a better entry.

**Why it's good:** The nine tests impose discipline (trend, relative strength, structure and reward:risk all checked). P&F counts give an objective (if rough) target method.

**Why it's bad / risks:** The count line, box size and reversal are choices that move the target a lot. Counts are "potential", not forecasts; many bases never reach them.

**Expert notes:** For gold, volume work is far more reliable on COMEX GC futures (day session or full Globex) than on CFD tick volume; continuous contract rolls distort volume around expiry (→ 8.10). Weis Wave on tick volume can still show *relative* effort within one broker's feed. No independent evidence supports P&F count accuracy; evidence **(C)**.

**Related:** → 28.47 Point & Figure methods · → 7.19 Volume profile · → 27 Order flow, volume & auction market theory · → 12.24 Reward-to-risk & expectancy

---

## 28.9 — Elliott Wave I: the impulse, the three rules & wave degrees

**Level:** 🟡 Intermediate

**What it is:** **Ralph Nelson Elliott** (1871–1948), an accountant, proposed in *The Wave Principle* (1938) and *Nature's Law* (1946) that crowd psychology makes markets move in repeating, fractal wave patterns. It was revived by Hamilton Bolton (*Bank Credit Analyst*) in the 1950s–60s and popularised by **A.J. Frost and Robert Prechter**'s *Elliott Wave Principle* (1978).
- **The basic cycle:** a **5-wave impulse** in the direction of the larger trend (waves 1, 2, 3, 4, 5; waves 1, 3, 5 move with the trend, 2 and 4 against it), followed by a **3-wave correction** (A, B, C).
- **The three inviolable rules of an impulse:**
  1. **Wave 2 never retraces more than 100% of wave 1.**
  2. **Wave 3 is never the shortest** of waves 1, 3 and 5 (it is often the longest).
  3. **Wave 4 never enters the price territory of wave 1** (no overlap), except in diagonal triangles (→ 28.10).
- **Sub-division:** waves 1, 3, 5 subdivide into 5 waves; waves 2 and 4 into 3 (zigzags, flats, triangles).
- **Degrees** (largest to smallest, Frost & Prechter naming): Grand Supercycle, Supercycle, Cycle, Primary, Intermediate, Minor, Minute, Minuette, Subminuette (and smaller).
- **Extensions:** usually one of waves 1, 3 or 5 is "extended" (elongated with clear subdivisions); in stocks this is most often wave 3, while commodities are often said to extend wave 5.

**What it's used for:** Placing current price in a larger pattern, generating scenarios ("if this is wave 3, expect a strong move; if it overlaps wave 1's top, the count is wrong") and setting targets.

**How to use it:**
1. Start on a higher timeframe (weekly gold) and label the clearest completed pattern.
2. Apply the three rules strictly. If any rule is broken, the count is invalid. This gives you a hard **invalidation level** — the most useful part of Elliott.
3. **Worked example:** gold rallies from $3,400 to $3,600 (possible wave 1), pulls back to $3,500 (wave 2, a 50% retracement). Rule 1 says the count is invalid below $3,400. A long at $3,520 with a stop at $3,395 risks $125; a wave-3 target of 1.618 × wave 1 = 1.618 × $200 = $323.60 from the wave-2 low gives ≈ **$3,824**.

**Why it's good:** Forces scenario thinking with explicit invalidation; gives a vocabulary for trend vs correction.

**Why it's bad / risks:** There are almost always several valid counts. Labels get revised after the fact, so the theory rarely "fails". Beginners use it to justify holding losers ("it's only wave 2").

**Expert notes:** The three rules are the only hard part; everything else is a guideline (→ 28.11). Evidence: **(D)** as a forecasting theory (no robust independent evidence; practitioner track records are rarely published in full), **(C)** as a disciplined way to set invalidation levels.

**Related:** → 7.30 Elliott wave, Gann & subjective methods · → 28.10 Elliott II · → 28.12 Elliott IV · → 7.21 Fibonacci retracements & extensions

---

## 28.10 — Elliott Wave II: zigzags, flats, triangles, combinations & diagonals

**Level:** 🟠 Advanced

**What it is:** The corrective and special patterns (as defined by Frost & Prechter):
- **Zigzag (5-3-5):** a sharp correction. A is 5 waves, B is 3 waves (retracing less than all of A), C is 5 waves and moves beyond the end of A. *Double/triple zigzags* link two or three zigzags with an X wave.
- **Flat (3-3-5):** a sideways correction.
  - *Regular flat:* B ends near the start of A; C ends slightly beyond the end of A.
  - *Expanded (irregular) flat:* B goes beyond the start of A; C goes well beyond the end of A. The most common type of flat.
  - *Running flat:* B goes beyond the start of A but C fails to reach the end of A (rare; signals a strong underlying trend).
- **Triangle (3-3-3-3-3, waves A-B-C-D-E):** *contracting* (most common), *barrier* (one flat side), *expanding*, and *running* triangles. Triangles appear in wave 4, wave B, or as the final pattern of a combination, and lead to a sharp "thrust" out of the triangle.
- **Combinations ("double three" W-X-Y and "triple three" W-X-Y-X-Z):** sideways corrections built from linked zigzags, flats and triangles.
- **Diagonals:**
  - *Ending diagonal:* in wave 5 or C; all sub-waves are 3s (3-3-3-3-3); wedge-shaped; wave 4 overlaps wave 1. Often followed by a sharp reversal.
  - *Leading diagonal:* in wave 1 or A; usually 5-3-5-3-5; also overlaps.

**What it's used for:** Telling corrections from new trends: a 3-wave move against the trend suggests the trend will resume; a 5-wave move against it suggests the trend may have changed.

**How to use it:**
1. When gold pulls back, ask: does the decline subdivide into 3 (correction) or 5 (possible new impulse down)?
2. A sharp 5-3-5 decline after a 5-wave rally = likely zigzag correction; target C ≈ A in length (→ 28.12).
3. A sideways, overlapping decline after a strong rally = flat or triangle; expect breakout in the trend direction.
4. **Worked example:** A falls $3,800 → $3,650 ($150). B rallies to $3,740. If C = A, C targets $3,740 − $150 = **$3,590**. A long trader waits for C to complete (5 sub-waves) near $3,590 with a stop below the next Fibonacci level.

**Why it's good:** The corrective vocabulary describes real behaviour: corrections often are choppy and overlapping, while trends are cleaner.

**Why it's bad / risks:** Corrections are where Elliott counts become most ambiguous. Combinations (W-X-Y-X-Z) can describe almost any sideways mess after the fact, which is why critics call the theory unfalsifiable.

**Expert notes:** The ending diagonal is often compared with the rising wedge (→ 25), and the triangle with the classic symmetrical triangle. Neo-Wave (Glenn Neely, *Mastering Elliott Wave*, 1990) adds stricter rules to reduce ambiguity, at the cost of complexity. Evidence **(D)**.

**Related:** → 28.9 Elliott I · → 28.11 Elliott III · → 25 Chart & candlestick pattern encyclopedia · → 24 Price action & market structure

---

## 28.11 — Elliott Wave III: guidelines & wave personality

**Level:** 🟠 Advanced

**What it is:** The *guidelines* are tendencies, not rules (Frost & Prechter):
- **Alternation:** if wave 2 is sharp (zigzag), wave 4 is usually sideways (flat/triangle), and vice versa. Also alternation in time and complexity.
- **Equality:** when one of waves 1, 3, 5 extends, the other two tend toward equality in price and time (or a 0.618 relationship).
- **Depth of corrections:** corrections, especially fourth waves, tend to end in the territory of the previous fourth wave of one lesser degree, often near its end.
- **Channelling:** draw a line from the end of wave 2 to the end of wave 4; a parallel line through the end of wave 3 projects the end of wave 5. "Throw-overs" beyond the channel happen in wave 5 with high volume.
- **Volume:** in stocks, volume tends to be highest in wave 3, lower in wave 5 (a divergence).
- **Wave personality** (the psychological profile of each wave):
  - **Wave 1:** often looks like a bounce in a downtrend; much doubt; news still negative.
  - **Wave 2:** deep retracement; fear returns; often retraces most of wave 1.
  - **Wave 3:** strongest and broadest; fundamentals catch up; gaps and breakouts; "wonders to behold".
  - **Wave 4:** complex, frustrating, sideways; profit-taking.
  - **Wave 5:** less broad participation; momentum divergence; euphoria and confident forecasts.
  - **Wave A:** seen as a pullback in the bull market.
  - **Wave B:** a "sucker rally" — weak, often on poor internals.
  - **Wave C:** destructive, broad, persistent; panics often happen in C or 3 down.

**What it's used for:** Choosing between competing counts: if the move "feels" like a wave 3 (broad, strong, gapping), the count that labels it 3 is preferred.

**How to use it:**
1. Use alternation to set expectations for wave 4: if gold's wave 2 was a sharp $150 zigzag, expect wave 4 to be a sideways range rather than a sharp drop.
2. Use the previous-fourth-wave guideline to set a target zone for corrections.
3. Use momentum divergence (RSI/MACD; → 7.26) as a wave-5 clue.

**Why it's good:** The personality descriptions are good behavioural observations about trend life cycles, and they match Dow's three phases (→ 28.2).

**Why it's bad / risks:** Guidelines add flexibility, so every outcome can be explained. Personality is judged subjectively.

**Expert notes:** Many professional users treat Elliott as a narrative overlay and rely on separate mechanical rules for entries and risk. Evidence **(D)** for prediction; the behavioural descriptions overlap with better-tested momentum and sentiment research (→ 32).

**Related:** → 28.12 Elliott IV · → 7.26 Divergences · → 13.9 Hindsight bias & the narrative fallacy · → 32 Market theory, behaviour & trading wisdom

---

## 28.12 — Elliott Wave IV: Fibonacci relationships, making counts testable & the evidence

**Level:** 🔴 Expert

**What it is:** Elliott linked wave sizes to **Fibonacci ratios** (0.382, 0.5, 0.618, 1.0, 1.618, 2.618). The commonly used relationships (Frost & Prechter and later practitioners):
- **Wave 2:** often retraces 50% or 61.8% of wave 1.
- **Wave 3:** often 1.618 × wave 1 (sometimes 2.618 ×), measured from the end of wave 2.
- **Wave 4:** often retraces 38.2% of wave 3.
- **Wave 5:** if wave 3 is extended, wave 5 often equals wave 1, or is 0.618 × wave 1; alternatively wave 5 ≈ 0.618 × the distance from the start of 1 to the end of 3, measured from the end of 4.
- **Zigzag:** C often = A (sometimes 1.618 × or 0.618 × A).
- **Expanded flat:** B often 1.236–1.382 × A; C often 1.618 × A.
- **Triangles:** each leg often ≈ 0.618 × the previous leg.

**What it's used for:** Price targets and "clusters" (zones where several ratios coincide).

**How to use it (making Elliott testable):**
1. **Mechanical proxy:** the **Elliott Wave Oscillator** (EWO = 5-period SMA − 35-period SMA, computed on the median price (H+L)/2 or on the close depending on the platform) is a common indicator stand-in: the highest EWO peak is often labelled wave 3, a lower peak with new price highs wave 5. It is just a moving-average difference, so test it as you would MACD (→ 7.11).
2. **Rule-only test:** code a zigzag swing detector (e.g. swings of ≥ 2 × ATR), label any 5-swing sequence that satisfies the three rules, and test whether a 38.2% wave-4 pullback entry with a stop below wave 1's top has positive expectancy after costs (→ 11).
3. **Worked example (targets):** gold wave 1 = $3,400 → $3,600 ($200). Wave 2 ends at $3,476 (62% retracement: 200 × 0.618 = 123.6 → $3,476.40). Wave 3 target = $3,476 + 1.618 × 200 = $3,476 + $323.60 = **$3,799.60**. If wave 3 ends at $3,800 (length $324), a 38.2% wave-4 retracement = $123.77 → **≈ $3,676**, which must stay above wave 1's top ($3,600) by rule 3.

**Why it's good:** Fibonacci targets give definite numbers to plan exits around.

**Why it's bad / risks:** With 6+ ratios measured from several possible starting points, some ratio will almost always "work" — a textbook case of data-snooping (→ 11.10). There is no accepted mechanism for why markets should respect Fibonacci ratios.

**Expert notes:** Practitioner track records (newsletter calls) are mostly not published in full and time-stamped. Prechter's famous early-1980s bull-market call was followed by his long-running bearish stance on US stocks through the 1990s, which illustrates the problem with judging the method by its famous calls. Academic tests of Fibonacci retracement levels have generally found weak or no special significance. Evidence: **(D)** for the wave theory, **(C)** for Fibonacci levels as self-fulfilling reference levels (→ 7.21). If you use it, demand a time-stamped record of *every* call.

**Related:** → 7.21 Fibonacci retracements & extensions · → 11.10 Data snooping & overfitting · → 28.9 Elliott I · → 26 Indicator encyclopedia

---

## 28.13 — Gann I: the man, the claims & Gann angles

**Level:** 🟠 Advanced

**What it is:** **William Delbert Gann** (1878–1955), a US stock and commodity trader, author and course seller. Books include *Truth of the Stock Tape* (1923), the novel *The Tunnel Thru the Air* (1927), *How to Make Profits in Commodities* (1942) and *45 Years in Wall Street* (1949). His methods mix geometry, numerology, time cycles and (in his private material, according to later researchers) astrology.
- **The famous claim:** in December 1909, Richard Wyckoff's magazine *The Ticker and Investment Digest* reported that during 25 market days in October 1909, watched by a representative of the magazine, Gann made **286 trades, of which 264 were profitable**. This single contemporary account is repeated everywhere; it was never independently audited, and no audited long-run record of Gann's trading exists.
- **Gann angles (Gann fan):** lines drawn from a significant high or low at fixed rates of price per unit of time. The **1×1** rises one unit of price per one unit of time ("45°" only if the chart is scaled so that one price unit equals one time unit). The others are steeper (2, 3, 4 or 8 price units per time unit) or shallower (1 price unit per 2, 3, 4 or 8 time units). Sources disagree on whether "2×1" names the steeper or the shallower line, so always check which convention a chart uses.
- **Gann's rules for angles (as commonly taught):** price above the 1×1 from a major low = strong market; a break below the 1×1 suggests price will drop back to the next, shallower angle; angles act as support and resistance.

**What it's used for:** Gann followers use angles to judge trend strength and find support/resistance that "moves with time".

**How to use it (and the scaling problem):**
1. Choose a significant low, e.g. gold at $3,500.
2. Choose the price unit per bar. There is no objective choice; Gann adjusted it by market. Suppose $5 per day.
3. After 20 trading days: 1×1 at $3,500 + 20 × $5 = **$3,600**; the steeper 2-units-per-day line at $3,500 + 20 × $10 = **$3,700**; the shallower 1-unit-per-2-days line at $3,500 + 20 × $2.50 = **$3,550**.
4. If you had chosen $8 per day instead, the 1×1 would be at $3,660. The "angle" depends entirely on an arbitrary scale choice.

**Why it's good:** The underlying idea — that a trend's *rate* of advance matters, and that a break in the slope of a trend signals weakening — is reasonable and is captured better by moving-average slope or linear-regression channels (→ 26).

**Why it's bad / risks:** Scale dependence makes angles arbitrary; the same chart gives different "support" in different software. Gann courses and software are often expensive and marketed with unverifiable claims.

**Expert notes:** Some of Gann's practical trading rules (published lists of rules in his books, e.g. use stop-losses, never overtrade, never let a profit turn into a loss, never average a loss, trade only active markets) are sound money-management advice that has nothing to do with angles. Evidence: **(D)** for angles as predictive tools.

**Related:** → 7.30 Elliott wave, Gann & subjective methods · → 28.14 Gann II · → 16.27 Courses, gurus & mentorships · → 7.23 Trendlines & channels

---

## 28.14 — Gann II: the Square of Nine, time cycles & an honest verdict

**Level:** 🔴 Expert

**What it is:**
- **The Square of Nine:** numbers written in a spiral starting from 1 at the centre. Numbers on the same "angle" through the spiral (the cardinal cross and diagonal cross) are said to be harmonically related. The usual calculation shortcut: one full 360° rotation of the spiral adds **2** to the square root of a number. So 180° adds 1, 90° adds 0.5 and 45° adds 0.25 to the square root.
- **Time cycles:** Gann watched anniversaries of major highs and lows, and counts of calendar days such as 30, 45, 60, 90, 120, 144, 180 and 360, plus longer cycles (e.g. 20- and 30-year cycles). He also emphasised seasonal "cardinal" dates around the solstices and equinoxes.
- **"Squaring price and time":** the idea that a turn is due when the number of time units since a pivot equals the price move (in chosen units).
- **Range divisions:** Gann treated the 50% retracement of a range as the most important level, with the eighths and thirds next.

**What it's used for:** Forecasting turning dates and price levels.

**How to use it (worked example, to show how it works and why it is dangerous):**
1. **Square of Nine from $3,600:** √3,600 = 60.
   - +45°: 60.25² = **$3,630.06**; +90°: 60.5² = **$3,660.25**; +180°: 61² = **$3,721**; +360°: 62² = **$3,844**.
   - −45°: 59.75² = **$3,570.06**; −90°: 59.5² = **$3,540.25**; −180°: 59² = **$3,481**; −360°: 58² = **$3,364**.
2. Notice: −90° gives $3,540.25, within about $1 of gold's reported 20 November 2026 low near $3,539 (→ 15.23). A Gann seller would show you this. But with eight levels per rotation, several rotations and many possible starting prices, some level will always be near any turning point. That is the core problem.
3. **Time count from the 28 January 2026 record:** +90 calendar days = **28 April 2026**; +180 = **27 July 2026**; +360 = **23 January 2027**.
4. **The honest test:** pick your starting rules *in advance*, generate the levels/dates, and measure whether turns cluster near them more often than near random levels/dates (→ 11.10).

**Why it's good:** Little, as a predictive tool: nothing in it has been shown to work. The 50% retracement idea overlaps with ordinary support/resistance, and anniversary/seasonal thinking overlaps with documented seasonal flows (→ 28.58).

**Why it's bad / risks:** It is the classic unfalsifiable system: endless choices (start point, angle, unit, cycle length) guarantee that hindsight "hits" exist. It is a major segment of the expensive course and software market.

**Expert notes:** Gann's life story has been embellished by later promoters; even the 1909 record is a single, unaudited magazine account (→ 28.13). There is no peer-reviewed evidence that Square of Nine or Gann time cycles predict gold or any other market. Evidence **(D)**. If someone sells Gann for gold, ask for a time-stamped list of every forecast made in advance.

**Related:** → 28.13 Gann I · → 11.10 Data snooping & overfitting · → 16.27 Courses, gurus & mentorships · → 32 Market theory, behaviour & trading wisdom

---

## 28.15 — The Darvas box

**Level:** 🔵 Beginner

**What it is:** **Nicolas Darvas** (1920–1977) was a professional dancer who, by his own account in *How I Made $2,000,000 in the Stock Market* (1960), turned a small stake into about $2 million in the late 1950s, much of it trading by telegram while touring. His **box theory** treats a rising stock as moving up in a stack of "boxes" (consolidation ranges), and he only bought when price broke out of the top of a box. He combined it with a preference for companies with rising earnings, calling himself a "techno-fundamentalist".

**What it's used for:** Defining consolidation ranges objectively and buying breakouts to new highs with a tight stop.

**How to use it (rules as commonly coded):**
1. Only consider instruments making **new highs** (e.g. a new 52-week high).
2. **Box top:** after a new high, if price fails to exceed that high on the next **3 consecutive days**, the high becomes the box top.
3. **Box bottom:** after the top is set, the lowest low becomes the bottom once price fails to break it on the next **3 consecutive days**.
4. **Entry:** buy stop just above the box top. **Stop:** just below the box bottom. As new boxes form, raise the stop to just below each new box bottom.
5. **Worked example on gold:** gold makes a new high of $3,750; the next three daily highs are $3,742, $3,738, $3,745 → box top **$3,750**. Lows then set $3,690, and the next three lows are $3,700, $3,695, $3,705 → box bottom **$3,690**. Buy stop **$3,752**, stop-loss **$3,688**: risk **$64/oz**. With £10,000 and 1% risk (£100), a spread bet of £100 ÷ 64 = £1.56 → **£1.50 per point** (→ 12.8).

**Why it's good:** Very simple, mechanical, and it buys strength rather than weakness. The stop is logical and usually tight relative to the potential trend.

**Why it's bad / risks:** Many breakouts from boxes fail, especially in gold, which often makes false breaks of obvious highs (→ 7.27). Box definitions depend on bar time zone (broker daily close; → 11.6). Darvas's claimed results are self-reported.

**Expert notes:** The Darvas box is essentially a short-term channel breakout (→ 28.16) with a stop at the channel bottom. It works in trends and bleeds in ranges like every breakout system. Evidence **(B)** as part of the breakout/momentum family, **(C)** for the specific 3-day rule.

**Related:** → 28.16 Donchian systems · → 28.56 Breakout families · → 7.27 Breakouts vs false breakouts · → 12.8 Sizing spread bets

---

## 28.16 — Donchian systems: the 4-week rule & channel breakouts

**Level:** 🔵 Beginner

**What it is:** **Richard Donchian** (1905–1993) is often called the father of trend following. He launched one of the first public managed-futures funds (Futures Inc., 1949) and published mechanical rules for commodity trading. His name is attached to:
- **The Donchian channel:** the highest high and lowest low of the last N bars.
- **The 4-week rule:** go long when price exceeds the highest high of the previous 4 weeks (20 trading days); go short (or exit longs) when price falls below the lowest low of the previous 4 weeks. Always in the market (stop-and-reverse).
- **Moving-average systems** (e.g. a 5- and 20-day MA crossover), and trading rules on cutting losses and letting profits run.

**What it's used for:** The simplest possible trend-following system. It is the ancestor of the Turtle rules (→ 28.17).

**How to use it:**
1. Plot a 20-day Donchian channel on daily gold.
2. **Long** when price trades above the upper band (prior 20-day high); **short** when it trades below the lower band.
3. **Variant with separate exit:** enter on a 20-day breakout, exit on a 10-day opposite breakout (this is the Turtle System 1 skeleton).
4. **Size by volatility:** risk a fixed % of equity using ATR (→ 12.11).
5. **Worked example:** the prior 20-day high is $3,720, low $3,560. Gold trades $3,721 → long. Stop-and-reverse level = $3,560 (a $161 move away). With a 10-day exit, the exit might be much closer, e.g. $3,640.

**Why it's good:** Fully mechanical, no parameters except N, captures every large trend, and has decades of use. The middle line of the channel also gives a simple trend filter.

**Why it's bad / risks:** Stop-and-reverse with a 20-day channel can give back a lot of open profit; whipsaws in ranges produce long strings of small losses (gold spent much of 2013–2018 in ranges; → 15.17).

**Expert notes:** Breakout and moving-average systems are statistically close cousins: both measure time-series momentum (→ 10.8). Faster N gives more trades and more cost drag; slower N gives bigger drawdowns before exits. Evidence **(B)** (trend-following family with long independent history; → 28.54).

**Related:** → 7.28 Donchian channels · → 10.11 Breakout systems: Donchian & Turtle · → 28.17 Turtle Trading I · → 28.54 CTA-style trend following

---

## 28.17 — Turtle Trading I: N, units & portfolio limits

**Level:** 🟡 Intermediate

**What it is:** In 1983, commodity traders **Richard Dennis** and **William Eckhardt** argued over whether trading could be taught. Dennis recruited trainees ("Turtles") in 1983 and 1984, taught them a complete mechanical system, and gave them money to trade. The rules were later published by former Turtle **Curtis Faith** (*The Original Turtle Trading Rules*, freely circulated; *Way of the Turtle*, 2007). The Turtles traded a diversified futures portfolio that included COMEX gold and silver. The **risk** half of the rules:
- **N (volatility):** a 20-day exponential moving average of the true range: **N = (19 × previous N + today's TR) ÷ 20**. TR = max(high − low, high − previous close, previous close − low).
- **Dollar volatility** = N × dollars per point of one contract.
- **Unit** = (1% of account) ÷ dollar volatility. One unit is the position whose 1-N move equals 1% of equity.
- **Position limits (units):** single market **4**; closely correlated markets **6**; loosely correlated markets **10**; single direction (all long or all short) **12**.
- **Drawdown rule:** for every 10% drawdown in the account, reduce the notional account size used for unit sizing by 20% (so you trade smaller while losing).

**What it's used for:** Volatility-normalised sizing: each position carries about the same risk regardless of how volatile the market is.

**How to use it on gold:**
1. **N update:** previous N = $58, today's TR = $78 → N = (19 × 58 + 78) ÷ 20 = (1,102 + 78) ÷ 20 = 1,180 ÷ 20 = **$59**.
2. **Futures:** COMEX GC is 100 oz ($100 per $1 move); dollar volatility = 59 × 100 = $5,900. With a $100,000 account, 1% = $1,000 → 1,000 ÷ 5,900 = 0.17 contract → too big; use **MGC** (10 oz, $10 per $1): 59 × 10 = $590 → 1,000 ÷ 590 = 1.69 → **1 MGC** (always round down).
3. **UK spread bet:** £30,000 account → 1% = £300 → £300 ÷ 59 points = £5.08 → **£5 per point**.

**Why it's good:** This sizing method is the most valuable and durable part of the Turtle rules. It keeps a volatile market like gold in 2026 from dominating your risk, and it scales down automatically after losses.

**Why it's bad / risks:** Small accounts cannot get fine enough position sizes in GC; MGC, 1OZ (→ 2.13) or spread bets fix this. Correlation limits are crude (gold and silver count as "closely correlated", so their units are capped together).

**Expert notes:** The Turtles' later, published-era results are much weaker than their 1980s results; Dennis's own later public funds suffered heavy drawdowns. The sizing logic, however, is now standard across CTAs (→ 28.54) and appears in most risk textbooks. Evidence for volatility-scaled sizing improving risk-adjusted returns of trend portfolios: **(A/B)** (→ 12.12).

**Related:** → 12.11 ATR-based stops & sizing · → 12.12 Volatility targeting · → 28.18 Turtle Trading II · → 2.13 MGC & 1OZ contracts

---

## 28.18 — Turtle Trading II: Systems 1 & 2, stops, pyramiding & exits on gold

**Level:** 🟡 Intermediate

**What it is:** The **entry and exit** half of the Turtle rules (as published by Curtis Faith):
- **System 1 (shorter-term):** enter on a **20-day breakout** (price exceeds the 20-day high by one tick for longs). **Filter:** skip the signal if the *previous* 20-day breakout (in either direction) would have been a winning trade. If a skipped signal turns into a big trend, enter on the **55-day breakout** as a "failsafe". **Exit:** a **10-day** low for longs (10-day high for shorts).
- **System 2 (longer-term):** enter on a **55-day breakout**, all signals taken. **Exit:** a **20-day** low for longs.
- **Stops:** **2N** from entry (so a unit risks 2% of equity). When units are added, the stops for all earlier units are raised by ½N, so all stops sit at 2N below the most recent unit. A variant ("Whipsaw") used ½N stops with re-entry.
- **Pyramiding:** add one unit at each **½N** favourable move from the previous entry, up to 4 units.
- Entries were made intraday when the breakout traded (stop orders), not on the close.

**What it's used for:** A complete trend-following system: entry, size, stop, add and exit all defined.

**How to use it (worked gold example, spread bet, £30,000 account, N = $59, 1 unit = £5/point):**
1. 20-day high = $3,700 → enter unit 1 at **$3,700**; stop 2N = $118 → **$3,582**.
2. ½N = $29.50. Add unit 2 at **$3,729.50**, unit 3 at **$3,759**, unit 4 at **$3,788.50**.
3. After unit 4, all stops = $3,788.50 − $118 = **$3,670.50**.
4. **Worst case if stopped then:** unit 1 −$29.50, unit 2 −$59, unit 3 −$88.50, unit 4 −$118 → total −295 points × £5 = **−£1,475 (4.9% of equity)**. The full pyramid risks far more than the first unit's 2%.
5. **Exit:** the trade ends when price touches the 10-day low (System 1) or the stop, whichever is higher.

**Why it's good:** Complete, objective and testable. Captures large gold trends (e.g. 2019–2020, 2024–early 2026) with a limited loss on each failed breakout.

**Why it's bad / risks:** Win rates are low (typically well under half); long losing streaks are normal (→ 12.22). The pyramid concentrates risk just as trends exhaust. The System 1 filter is path-dependent and easy to code incorrectly. Gold's frequent false breaks of 20-day highs (→ 7.27) hurt System 1 most.

**Expert notes:** The Turtles' 1980s success came in an era of strong commodity trends and less competition. Public tests of the original rules on later data show much weaker results, consistent with general trend-following returns (→ 22.20). The rules have no special parameters: 20/55 days are typical breakout lengths, and the edge (if any) is the broad trend premium. Evidence **(B)**.

**Related:** → 10.11 Breakout systems: Donchian & Turtle · → 12.27 Pyramiding · → 22.20 Evidence: trend following in gold · → 28.17 Turtle Trading I

---

## 28.19 — Wilder's systems: Parabolic SAR, the Volatility System & DMI

**Level:** 🟡 Intermediate

**What it is:** **J. Welles Wilder Jr.** introduced, in one book (*New Concepts in Technical Trading Systems*, 1978), the RSI, ATR, ADX/DMI, Parabolic SAR, the Volatility System and others. The *systems*:
- **Parabolic SAR (Stop And Reverse):** always in the market. Tomorrow's SAR = today's SAR + AF × (EP − today's SAR), where **EP** (extreme point) is the highest high of the current long trade (lowest low for shorts) and **AF** (acceleration factor) starts at **0.02**, increases by **0.02** each time a new EP is made, up to a maximum of **0.20**. When price touches the SAR, reverse. (The SAR may not be placed inside the prior two bars' range.)
- **Volatility System:** an always-in-the-market system using ATR(7). **ARC = ATR × C**, with C between 2.8 and 3.1 (3.0 typical). Long SAR = highest close since entry − ARC; short SAR = lowest close + ARC. Reverse on a close beyond the SAR.
- **Directional Movement (DMI) system:** go long when +DI crosses above −DI, short when −DI crosses above +DI, with Wilder's "extreme point rule": on the crossover day, use that day's high (for a long) as the entry trigger. ADX (trend strength) was used to select markets that trend.

**What it's used for:** Trailing stops (Parabolic, Volatility System) and trend identification (DMI/ADX).

**How to use it on gold:**
1. **Parabolic example:** SAR $3,600, EP $3,680, AF 0.02 → next SAR = 3,600 + 0.02 × 80 = **$3,601.60**. After three more new highs, AF = 0.08, so the stop accelerates towards price.
2. **Volatility System example:** ATR(7) = $55, C = 3 → ARC = **$165**. Highest close since entry $3,800 → long stop/reversal = **$3,635**.
3. Use DMI/ADX as a filter (e.g. only trade breakouts when ADX(14) > 20–25), not as a standalone system.

**Why it's good:** Parabolic SAR is a ready-made, time-accelerating trailing stop. The Volatility System is one of the first ATR-based stop-and-reverse rules (the ancestor of SuperTrend; → 26).

**Why it's bad / risks:** As standalone always-in systems they whipsaw badly in ranges. Parabolic's acceleration exits early in slow trends. ADX lags.

**Expert notes:** Independent tests of Parabolic SAR as a standalone system generally show poor results net of costs; its value is as an exit. ATR, RSI and ADX became standard tools, but Wilder's own systems are rarely traded as published. Evidence **(C)** for the systems; ATR-based stops are standard practice (→ 12.11).

**Related:** → 26 Indicator encyclopedia · → 12.28 Trailing stops · → 7.14 ATR & volatility · → 28.20 ATR channel systems

---

## 28.20 — ATR channel systems: Keltner's original rule & the Chandelier exit

**Level:** 🟡 Intermediate

**What it is:**
- **Keltner's original "10-day moving average rule":** Chester Keltner (*How to Make Money in Commodities*, 1960) plotted a 10-day simple moving average of the typical price (H+L+C)/3, with bands above and below at a distance equal to the 10-day average of the daily range (H − L). Buy when price crosses above the upper band; sell when it crosses below the lower band.
- **Modern Keltner channels:** a 20-period EMA ± 1.5–2 × ATR (popularised by Linda Raschke and others). Used for both breakout and pullback trading and in the TTM Squeeze (→ 28.42).
- **Chandelier exit** (Chuck LeBeau): a trailing stop hung from the highest high: **long stop = highest high of the last 22 bars (or since entry) − 3 × ATR(22)**; short stop = lowest low + 3 × ATR(22).
- **SuperTrend** (a later indicator): ATR bands around the median price that flip on closes; a coded relative of Wilder's Volatility System (→ 28.19).

**What it's used for:** Volatility-adjusted breakout entries and trailing exits.

**How to use it on gold:**
1. **Keltner original:** typical-price MA $3,650, average daily range $60 → bands **$3,590 / $3,710**. Buy on a move above $3,710; sell/short below $3,590.
2. **Chandelier exit:** 22-day highest high $3,820, ATR(22) $58 → long stop = 3,820 − 174 = **$3,646**. The stop rises only when a new high is made or ATR shrinks.
3. Combine: enter on a Donchian or Keltner breakout; exit with the Chandelier.

**Why it's good:** Stops adapt to gold's changing volatility automatically; the Chandelier lets trends breathe while locking in gains.

**Why it's bad / risks:** In a volatility spike (e.g. January 2026), ATR rises and the Chandelier stop can *drop* away from price on the ATR increase alone, if coded without the "never lower a long stop" rule. Choose a ratchet version.

**Expert notes:** Exits matter more than entries for most trend systems; LeBeau popularised this view. The 3 × ATR multiple is a convention, not an optimum; check robustness across 2–4 × ATR (→ 11.27). Evidence **(B)** as part of trend following; **(C)** for any specific parameter.

**Related:** → 7.16 Keltner channels & the squeeze · → 12.28 Trailing stops · → 28.19 Wilder's systems · → 28.42 TTM Squeeze

---

## 28.21 — Moving-average crossover systems: golden cross, death cross, triple MA & the 10-month rule

**Level:** 🔵 Beginner

**What it is:**
- **Golden cross:** the 50-day simple moving average (SMA) crosses above the 200-day SMA (bullish). **Death cross:** the 50-day crosses below the 200-day (bearish). Widely reported by financial media for stocks and gold.
- **Dual-MA systems:** long when fast MA > slow MA, short or flat when below (e.g. 10/30, 20/50, 50/200, Donchian's 5/20).
- **Triple-MA systems:** e.g. the "4-9-18" day system (attributed to R.C. Allen, 1970s): long when 4 > 9 > 18, exit when the order breaks.
- **Price vs MA systems:** long when price closes above a single MA. The best known is **Mebane Faber's 10-month rule** (*A Quantitative Approach to Tactical Asset Allocation*, 2007): at each month-end, hold the asset if its monthly close is above its 10-month SMA; otherwise hold cash.

**What it's used for:** Slow, simple trend filters for investors and trend followers.

**How to use it on gold:**
1. **Golden cross (daily):** buy at the close on the day the 50-day SMA crosses above the 200-day; sell on the death cross. Expect only a handful of signals per year or fewer.
2. **Faber rule (monthly):** at month-end, compare gold's close with its 10-month SMA. Example: 10-month SMA $4,300, November 2026 close ≈ $3,600 → **out** (cash/T-bills). Re-enter only when a month closes above the SMA.
3. Size with volatility (→ 12.12) and include costs and GBP conversion if you are a UK investor (→ 10.26).

**Why it's good:** The simplest, most widely tested trend rules. The Faber rule historically reduced drawdowns for many asset classes in the author's own tests, at the cost of some return in strong bull markets.

**Why it's bad / risks:** Lag: by the time a 50/200 crossover happens, much of the move has gone, and fast reversals (like 30 January 2026) hit before the slow MA reacts. Whipsaws in sideways years are costly. "Golden cross" headlines are often treated as a forecast; they are not.

**Expert notes:** Most of the evidence for MA rules comes through the broader time-series momentum literature (→ 10.8): Hurst, Ooi & Pedersen (2017) and Moskowitz, Ooi & Pedersen (2012). Specific MA lengths have no magic; results are broadly similar across reasonable lengths, which is a sign of robustness rather than of a precise edge. Evidence **(B)**.

**Related:** → 10.10 Moving-average crossover systems · → 7.10 Moving averages · → 28.63 Dual momentum & tactical asset allocation · → 11.27 Parameter robustness

---

## 28.22 — Weinstein stage analysis

**Level:** 🔵 Beginner

**What it is:** **Stan Weinstein**, a US newsletter writer (*The Professional Tape Reader*), set out in *Secrets for Profiting in Bull and Bear Markets* (1988) a four-stage life cycle using a **weekly chart and the 30-week moving average**:
- **Stage 1 — Basing:** after a decline, the 30-week MA flattens and price chops around it.
- **Stage 2 — Advancing:** price breaks above the base's resistance and the MA; the MA turns up. *The only stage to buy.*
- **Stage 3 — Topping:** the MA flattens; price swings above and below it; volatility rises.
- **Stage 4 — Declining:** price breaks below support and the MA; the MA turns down. *The only stage to short (or avoid).*
- **Confirmations:** a breakout with volume well above average (commonly quoted as at least about **twice** recent average weekly volume), and positive **relative strength** versus the market (his "Mansfield"-style RS line, which oscillates around zero).

**What it's used for:** Keeping you out of Stage 4 falls and in Stage 2 rises, using a once-a-week routine.

**How to use it (rules as commonly coded):**
1. Weekly chart; 30-week SMA (≈ 150-day on daily charts).
2. **Buy:** weekly close above the Stage 1 range high, 30-week MA flat-to-rising, breakout-week volume ≥ 2 × the average of the prior weeks (use COMEX GC volume for gold), RS positive.
3. **Continuation buy:** the first pullback towards the breakout level / MA after a Stage 2 breakout.
4. **Stop:** initially below the base's low; later trail below the latest correction low (and treat a weekly close below a *falling* 30-week MA as an exit).
5. **Gold reading (hindsight, illustrative):** gold's 2023–January 2026 run looks like a textbook Stage 2; the volatile early-2026 top resembles Stage 3; the slide to ~$3,539 by November 2026 resembles Stage 4 (→ 15.23). The real-time call is always harder than the labels suggest.

**Why it's good:** Simple, slow, low-maintenance, and the "never buy in Stage 4" rule alone prevents a classic beginner error (buying falling markets because they look cheap).

**Why it's bad / risks:** Stage 3 and Stage 1 look alike in real time. A 30-week MA is slow: you will give back a large part of a move before exiting. Relative strength for gold is unusual (vs what? Equities, commodities or cash).

**Expert notes:** Stage analysis is essentially a 30-week trend filter plus a breakout entry, so its evidence base is the time-series momentum literature. Minervini's "Stage 2" language (→ 28.24) comes from Weinstein. Evidence **(B)** for the trend filter; **(C)** for the volume rule on gold.

**Related:** → 28.24 Minervini SEPA · → 7.10 Moving averages · → 7.18 Volume (why spot volume isn't real) · → 10.8 Trend following & time-series momentum

---

## 28.23 — CAN SLIM (William O'Neil)

**Level:** 🟡 Intermediate

**What it is:** **William J. O'Neil** (1933–2023), founder of *Investor's Business Daily* and William O'Neil + Co., described in *How to Make Money in Stocks* (first edition 1988) a stock-selection method from his study of the biggest US stock winners. **CAN SLIM**:
- **C — Current quarterly earnings:** EPS up sharply (O'Neil: at least ~25%) versus the same quarter a year earlier, ideally accelerating.
- **A — Annual earnings growth:** strong growth (~25%+) over the past 3 years, with good return on equity (≈17%+).
- **N — New:** a new product, management or industry condition, and a price breaking out to **new highs** from a sound base (e.g. cup-with-handle).
- **S — Supply and demand:** volume surge on the breakout; a reasonable share count.
- **L — Leader or laggard:** buy leaders; high relative-strength rating (IBD RS rating of ~80+).
- **I — Institutional sponsorship:** increasing ownership by quality funds.
- **M — Market direction:** only buy when the general market is in a confirmed uptrend (IBD's "follow-through day" signal after a correction; "distribution days" warn of tops).
- **Sell rules:** cut every loss at **7–8%** below the buy price, no exceptions; take most gains at around 20–25% (with exceptions for very fast movers).

**What it's used for:** Finding growth-stock leaders early in big advances.

**How to use it with gold:**
1. CAN SLIM cannot apply to gold bullion (no earnings). It applies to **gold miners and royalty companies** (→ 14.12, 14.17).
2. Screen miners: rising quarterly EPS (miners' earnings swing with the gold price — operating leverage; → 14.14), new highs from a base, high RS versus the stock market and versus GDX.
3. Use "M" for gold miners as: the gold price is in an uptrend (→ 28.22) **and** the stock market is not in a confirmed correction.
4. **Worked example (stop rule):** buy a miner at 1,250p on a breakout from a cup-with-handle; 8% stop = 1,250 × 0.92 = **1,150p**.

**Why it's good:** Combines earnings momentum (post-earnings-announcement drift is a well-documented anomaly) with price momentum, and has a strict loss-cutting rule.

**Why it's bad / risks:** Many criteria are discretionary (what is a "sound base"?). Miner earnings are driven by the gold price, so "C" and "A" are partly just lagging gold momentum. Breakout buying in small miners suffers wide spreads and gaps.

**Expert notes:** The components have academic support: price momentum (Jegadeesh & Titman, 1993) and earnings momentum / post-earnings drift (Ball & Brown, 1968; Bernard & Thomas, 1989). AAII has tracked CAN SLIM-style screens for many years and reports strong long-run results for its own version, but these are paper screens without full trading costs. Evidence **(B)** for the components, **(C)** for the full discretionary package.

**Related:** → 14.12 Gold miners: how they make money · → 14.15 Why miners often underperform gold · → 25 Chart & candlestick pattern encyclopedia · → 28.24 Minervini SEPA

---

## 28.24 — Minervini SEPA & the Trend Template

**Level:** 🟡 Intermediate

**What it is:** **Mark Minervini**, a US stock trader who won the US Investing Championship in 1997 (reported return of about 155%), describes his **SEPA** (Specific Entry Point Analysis) method in *Trade Like a Stock Market Wizard* (2013) and later books. SEPA combines Weinstein-style Stage 2 trends (→ 28.22), earnings strength, a tight base (the VCP; → 28.25) and strict risk control. His **Trend Template** (the criteria are commonly coded as):
1. Price above both the **150-day and 200-day** moving averages.
2. **150-day MA above the 200-day MA.**
3. **200-day MA trending up** for at least 1 month (preferably 4–5 months).
4. **50-day MA above** both the 150-day and 200-day MAs.
5. Price **above the 50-day MA**.
6. Price at least **30% above its 52-week low** (some sources quote 25%).
7. Price **within 25% of its 52-week high** (closer is better).
8. **Relative strength rating ≥ 70** (IBD-style ranking versus all stocks), preferably higher.

**What it's used for:** A strict filter that only allows buying instruments already in strong, established uptrends.

**How to use it on gold:**
1. The template works mechanically on XAU/USD, GLD or miners (rule 8 needs a peer group; for gold use RS versus a commodity index or versus the stock market).
2. **Worked example (screen check):** gold $3,700; 50-day MA $3,620; 150-day $3,560; 200-day $3,500, rising for 6 weeks; 52-week low $3,000; 52-week high $4,200.
   - Rules 1–5: 3,700 > 3,620 > 3,560 > 3,500 ✔, 200-day rising ✔.
   - Rule 6: 3,700 ÷ 3,000 = 1.233 → only **23%** above the low ✘ (fails the 30% version, and also the 25% version).
   - Rule 7: 3,700 ÷ 4,200 = 0.881 → 11.9% below the high ✔.
   - Result: **fails**; wait.
3. When it passes, look for a VCP entry (→ 28.25) with a stop of no more than ~7–10%.

**Why it's good:** Keeps you away from falling markets and cheap-looking traps; based on momentum, which has strong independent evidence (→ 10.8).

**Why it's bad / risks:** Designed for growth stocks that can double; gold moves less in percentage terms, so 30%/25% thresholds behave differently (they effectively demand a big prior trend). Late entries in mature trends.

**Expert notes:** The template is a codified version of "trade in Stage 2 only". Minervini's own results are from contests and his own reports; the method is not independently audited. Evidence **(B)** for the momentum filter, **(C)** for the specific thresholds on gold.

**Related:** → 28.22 Weinstein stage analysis · → 28.25 Minervini's VCP · → 7.10 Moving averages · → 10.8 Trend following & time-series momentum

---

## 28.25 — Minervini's Volatility Contraction Pattern (VCP)

**Level:** 🟠 Advanced

**What it is:** The **VCP** is Minervini's preferred base. Within a Stage 2 uptrend, price forms a consolidation of **2–6 successive pullbacks ("contractions")**, each smaller than the last (e.g. 25% → 15% → 8% → 4%), with **volume drying up** as the base tightens. The supply of sellers is being exhausted. The **pivot** is the high of the final, tightest contraction; the buy is a breakout through the pivot on rising volume. Minervini describes a base by its "T count" (number of contractions). A related pattern, the **power play**, follows an explosive rise (roughly doubling in about 8 weeks) with a tight, shallow sideways consolidation.

**What it's used for:** Low-risk breakout entries: the final contraction is tight, so the stop is close.

**How to use it (as commonly coded):**
1. Trend Template passes (→ 28.24).
2. Identify swing highs/lows within the base; measure each pullback in % (or in ATR for gold).
3. Require each contraction to be **smaller** than the previous one (e.g. ≤ 60–70% of it), and the final contraction's volume to be below the 50-day average.
4. **Buy stop** just above the pivot; **stop** just below the final contraction's low; maximum loss ~7–10% for stocks.
5. **Gold adaptation and worked example:** gold's pullbacks in a base: $300 (8%), $160 (4.3%), $70 (1.9%). Pivot $3,720 (the high of the final contraction), final low $3,650. Buy stop **$3,722**, stop **$3,645** → risk **$77**. With $20,000 and 1% risk ($200): $200 ÷ 77 = 2.6 → **2 oz** (CFD, round down).

**Why it's good:** Gives a precise pivot and tight stop with a large potential move, so reward:risk can be high. The "contracting volatility before expansion" idea is a well-known regularity (→ 28.36).

**Why it's bad / risks:** Contraction counting is subjective; coded versions differ a lot. Gold's percentage moves are smaller than growth stocks', so stock thresholds (25%/15%/…) do not apply. Tight stops get hit by normal gold noise around news (→ 6.30).

**Expert notes:** The VCP is closely related to Crabel's range contraction (NR7), Bollinger's squeeze and Livermore's "line of least resistance" breakout. There is no independent study of VCP specifically. Evidence **(C)**; the volatility-contraction→expansion component **(B)**.

**Related:** → 28.24 Minervini SEPA · → 28.36 Crabel II: NR4/NR7 · → 28.48 Bollinger squeeze · → 25 Chart & candlestick pattern encyclopedia

---

## 28.26 — Street Smarts (Raschke & Connors): the book & its philosophy

**Level:** 🟡 Intermediate

**What it is:** *Street Smarts: High Probability Short-Term Trading Strategies* (M. Gordon Publishing, mid-1990s) by **Linda Bradford Raschke** (a professional futures trader profiled in Jack Schwager's *The New Market Wizards*, 1992) and **Laurence Connors** (later founder of Connors Research). It is a manual of **short-term swing setups** (holding periods of hours to a few days), grouped by the behaviour they exploit:
- **Tests:** a market retests or slightly exceeds a prior high/low and fails (Turtle Soup, Turtle Soup Plus One, 80-20s, Momentum Pinball, 2-period ROC).
- **Retracements:** entering a strong trend on a pullback (The Anti, the Holy Grail, ADX Gapper).
- **Climax patterns:** exhaustion moves that reverse (Whiplash, gap reversals, Wolfe Waves).
- **Breakout mode:** volatility contraction before expansion (ID/NR4 and related range-contraction setups).
- **Professional tools:** money management, trade management, using news.

**What it's used for:** A library of precisely defined short-term patterns that can be coded and tested; many later "named setups" on trading forums trace back here.

**How to use it:**
1. Treat each setup as a *hypothesis*, not a guaranteed edge. The book's examples are mostly 1990s US futures and stocks.
2. Convert tick-based rules (e.g. "5–10 ticks") to gold-appropriate units: COMEX GC's minimum tick is $0.10, so 10 ticks = $1, which is tiny relative to a late-2026 daily ATR of tens of dollars. A fraction of ATR (e.g. 0.05–0.1 × ATR) is a more sensible translation.
3. Use the authors' management principles: initial protective stop on every trade, move to breakeven quickly, trail with the market, take partial profits on spikes.
4. Test each setup on gold (→ 11.35) including realistic CFD spread or futures commission and slippage (→ 11.16).

**Why it's good:** Clear, mechanical, short-term, and built around a realistic idea: short-term failure of obvious breakouts and pullbacks within strong trends are common market behaviours.

**Why it's bad / risks:** Short holding periods mean costs matter a lot. Patterns that were profitable in 1990s futures have been widely published and coded since; edge decay is likely (→ 22.28). The book's stated win rates are the authors' own observations, not independent tests.

**Expert notes:** Raschke has said in interviews that she adapts and drops setups as markets change — the opposite of treating them as fixed laws. Evidence across the setups: mostly **(C)**; the failed-breakout (Turtle Soup) and trend-pullback (Holy Grail) *concepts* have broader support as forms of short-term reversal and trend-following (**B**).

**Related:** → 28.27 Holy Grail · → 28.28 Turtle Soup · → 28.29 80-20s · → 22.28 Edge decay

---

## 28.27 — Raschke's Holy Grail

**Level:** 🟡 Intermediate

**What it is:** A **trend-pullback** setup from *Street Smarts*. The idea: when a trend is strong (high ADX), the first pullback to the 20-period exponential moving average (EMA) is usually bought (or sold) by trend traders, so the trend resumes.

**What it's used for:** Joining a strong trend at a better price, with a defined stop.

**How to use it (rules as published and commonly coded, long side):**
1. **Trend strength:** 14-period ADX above **30** and rising (indicates a strong trend; → 26).
2. **Pullback:** wait for price to retrace to (touch) the **20-period EMA**. ADX may turn down during the pullback.
3. **Entry:** place a buy stop above the high of the bar that touched the EMA (some versions: above the previous bar's high).
4. **Stop:** below the swing low formed by the pullback.
5. **Target:** first target the recent swing high; trail the rest.
6. Mirror for shorts (ADX > 30 in a downtrend, rally to the 20-EMA, sell stop below the low).
7. **Worked example (4-hour gold):** ADX(14) = 34 and rising; 20-EMA $3,660. A bar trades down to $3,661 with a high of $3,690. Buy stop **$3,691**; pullback low $3,640 → stop **$3,638** (risk $53). Recent swing high $3,760 → first target, reward $69 (1.3R).

**Why it's good:** It combines two well-supported ideas: trade with strong trends, and enter on pullbacks rather than breakouts. The rules are simple to code on any timeframe.

**Why it's bad / risks:** High ADX often occurs late in a trend; the first pullback after a climactic move can turn into a reversal. On gold, a 20-EMA "touch" is a loose condition on volatile days. Reward:risk to the first target is often modest.

**Expert notes:** It is named "Holy Grail" tongue-in-cheek. Public backtests on various markets show mixed results that depend heavily on the exit used. Evidence **(C)** for the exact rule; **(B)** for the broader idea of trend-filtered pullback entries.

**Related:** → 28.30 The Anti · → 7.10 Moving averages · → 24 Price action & market structure · → 26 Indicator encyclopedia

---

## 28.28 — Turtle Soup & Turtle Soup Plus One

**Level:** 🟡 Intermediate

**What it is:** A **failed-breakout** (false-breakout) setup from *Street Smarts*, named because it fades the 20-day breakouts the Turtles (→ 28.18) would buy or sell. When a market makes a new 20-day low and immediately reverses back above the old low, breakout sellers are trapped.

**What it's used for:** Trading false breakouts and stop runs. It is the mechanical cousin of Wyckoff's spring (→ 28.6) and ICT's liquidity sweep (→ 23.16).

**How to use it (rules as published, long side; shorts mirror):**
- **Turtle Soup:**
  1. Today makes a **new 20-day low** (the lower the better).
  2. The **previous 20-day low** must have been made at least **4 trading days earlier**.
  3. After price trades below the previous 20-day low, place a **buy stop 5–10 ticks above the previous 20-day low** (good for today only).
  4. If filled, **initial stop 1 tick below today's low**. Trail the stop; positions are held from a few hours to a few days.
- **Turtle Soup Plus One:**
  1. Day one **closes** at a new 20-day low (previous 20-day low at least 3 days earlier).
  2. On day two, place a buy stop at the **previous 20-day low**. If filled, stop below the lower of day one's and day two's lows.
- **Worked example on gold (with the tick rule adapted):** the previous 20-day low was $3,520, nine sessions ago. Today gold trades to $3,505. Instead of 5–10 ticks ($0.50–$1.00, too tight for gold), use 0.1 × ATR(20) = 0.1 × $60 = $6 → buy stop **$3,526**. Stop 1 tick below today's low (then widened for spread): **$3,503** → risk **$23**. If the market reclaims the range, the first target is the midpoint of the 20-day range.

**Why it's good:** Tight stop, clear logic, and it exploits a common behaviour in gold, which frequently pokes through obvious highs/lows (where stops cluster) and reverses (→ 7.27, 8.22).

**Why it's bad / risks:** In a genuine breakdown (e.g. a macro-driven trend like gold in 2026), Turtle Soup buys repeatedly into a falling market. A strict 1-tick stop is often clipped by spread widening.

**Expert notes:** Turtle Soup and Turtle (breakout) systems are opposite bets on the same event; both can be profitable in different regimes because breakouts fail often (small losses for breakout traders, small wins for faders) but the rare big trend pays the breakout trader. A trend filter (e.g. only buy Turtle Soup when price is above the 200-day MA) is a common improvement. Evidence **(B/C)**: short-term failed-breakout reversal is a real tendency in many markets, but edges are small after costs.

**Related:** → 28.6 Wyckoff II (spring) · → 23.16 Liquidity sweeps · → 7.27 Breakouts vs false breakouts · → 28.55 Mean-reversion families

---

## 28.29 — 80-20s

**Level:** 🟡 Intermediate

**What it is:** A one-day reversal setup from *Street Smarts*, building on Toby Crabel's research into bars that open at one extreme and close at the other. A day that **opens in the top 20% of its range and closes in the bottom 20%** shows strong selling, but if the next day breaks lower and quickly reverses, the selling has been exhausted.

**What it's used for:** Short-term reversal trades after a strong one-directional day.

**How to use it (rules as published, long side):**
1. **Yesterday:** opened in the top 20% of its range and closed in the bottom 20% of its range.
2. **Today:** price must trade at least 5–15 ticks below yesterday's low.
3. **Entry:** place a buy stop at yesterday's low. If price recovers to it, you are long.
4. **Stop:** near today's low (the low made before the entry). Trail a profitable trade; the authors note the trade is often short-term (intraday to a couple of days).
5. **Worked example:** yesterday O $3,690, H $3,700, L $3,600, C $3,610 (range $100: open ≥ $3,680 ✔, close ≤ $3,620 ✔). Today gold trades down to $3,592 (more than the adapted threshold of, say, $3 below the low). Buy stop **$3,600**; stop below today's low at **$3,590** → risk **$10** (plus spread).

**Why it's good:** Precise definitions and tight risk. It catches short-covering reversals after liquidation days.

**Why it's bad / risks:** In news-driven trends, a strong close at the low often leads to *continuation*, not reversal. Tight stops in gold are vulnerable to spread and noise.

**Expert notes:** Crabel's work found that strong closes near an extreme carry information about the next day; the 80-20 setup trades the specific case where that follow-through fails. The book's percentages are the authors' own, from old data. Evidence **(C)**.

**Related:** → 28.36 Crabel II · → 28.28 Turtle Soup · → 25 Chart & candlestick pattern encyclopedia · → 28.55 Mean-reversion families

---

## 28.30 — The Anti

**Level:** 🟡 Intermediate

**What it is:** A retracement setup from *Street Smarts* that uses the **stochastic oscillator** (→ 7.13) to time entries in the direction of the short-term trend. Unusually, it does not fade overbought/oversold readings; it uses the slow line as the trend and the fast line as the pullback. Book settings, as widely reported: **%K 7, smoothing 4, %D 10** (Raschke's later material reportedly uses a %D of 12; unverified).

**What it's used for:** Entering after a brief counter-trend pause ("hook") within a short-term trend — a "1-2-3" style continuation.

**How to use it (long side, as commonly described):**
1. The slow %D line is **rising** (short-term uptrend).
2. %K pulls back (hooks down) against %D, often without crossing far below it, then turns back up — the "hook".
3. **Entry:** buy stop above the high of the bar where %K turns back up.
4. **Stop:** below the most recent swing low.
5. **Exit:** the trade is meant to be short — often 2–4 bars — so take profits into the next thrust, or trail.
6. **Worked example (1-hour gold):** %D rising from 40 to 65 over 8 bars; %K dips from 80 to 55 and turns up on a bar with high $3,684. Buy stop **$3,685**; swing low $3,668 → stop **$3,666** (risk $19). Target the prior swing high $3,710 (≈ 1.3R).

**Why it's good:** Gives frequent, small-risk entries in the direction of momentum; the stochastic is used in a way that respects the trend.

**Why it's bad / risks:** Very sensitive to the timeframe and to noise; stochastic hooks occur constantly. Many signals in ranging conditions.

**Expert notes:** The Anti is one of several Raschke "momentum pullback" ideas; she has also popularised a 3/10 MACD oscillator (the difference of 3- and 10-period moving averages, with a 16-period signal line) for similar purposes. Evidence **(C)**.

**Related:** → 7.13 Stochastics · → 28.27 Holy Grail · → 26 Indicator encyclopedia · → 24 Price action & market structure

---

## 28.31 — Momentum Pinball & the 2-period ROC

**Level:** 🟠 Advanced

**What it is:** Two "test" setups from *Street Smarts* based on Taylor's idea that markets alternate short-term buying and selling days (George Douglas Taylor, *The Taylor Trading Technique*, 1950).
- **Momentum Pinball:** compute the 1-day rate of change (ROC = today's close − yesterday's close), then a **3-period RSI of that ROC** (the "LBR/RSI"). Readings below **30** set up a buy for the next day; above **70** a sell.
- **2-period ROC:** uses the two-day rate of change (today's close − the close two days ago) to anticipate Taylor's buy/sell days and fade short-term extremes (described in the book; exact rules vary between summaries, so read the original before coding).

**What it's used for:** Timing short-term reversals after a few days of one-way momentum.

**How to use it (Momentum Pinball, long side, as published):**
1. At today's close, LBR/RSI < 30.
2. **Tomorrow:** mark the high of the **first hour** of trading. Place a buy stop one tick above it.
3. **Stop:** one tick below the first hour's low.
4. If the trade is profitable at the close, hold overnight and exit the next day (often on the open or into strength).
5. **Gold adaptation:** gold has no single "open". Use a fixed reference session, e.g. the first hour after the COMEX day session reference (8:20 New York) or the London open (08:00 UK), and keep it consistent in testing (→ 8.2).
6. **Worked example:** LBR/RSI closes at 22. Next day's first hour (London) range: $3,612–$3,628. Buy stop **$3,628.10**, stop **$3,611.90** (risk ≈ $16).

**Why it's good:** Fully mechanical, short holding period, and the first-hour range defines risk precisely.

**Why it's bad / risks:** RSI of an ROC is a very noisy series; results depend heavily on the session definition in a 24-hour market. Edge, if any, is small relative to gold's intraday spread and slippage.

**Expert notes:** These setups are early examples of "short-term momentum exhaustion" signals later explored systematically by Connors (→ 28.37). Evidence **(C)**.

**Related:** → 28.37 Connors RSI(2) · → 8.2 The 24-hour gold cycle · → 7.12 RSI · → 28.55 Mean-reversion families

---

## 28.32 — Other Street Smarts setups: ADX Gapper, Whiplash, gap reversals, ID/NR4 & Wolfe Waves

**Level:** 🟠 Advanced

**What it is:** The remaining named setups, summarised (check the book before coding; summaries online differ):
- **ADX Gapper (retracement):** in a strongly trending market (ADX above 30, with the directional indicators confirming the trend), a **gap open against the trend** beyond the prior day's extreme is bought (in an uptrend) with a buy stop at the prior day's low, betting that the gap is a pullback that will be filled.
- **Whiplash (climax):** a **gap and reversal**: the market gaps beyond the prior day's range, then reverses to close back in the opposite part of its range; the next day the reversal direction is traded on a stop.
- **Gap reversals (climax):** gaps to new short-term extremes that are quickly filled are treated as failed breakouts and traded in the direction of the fill.
- **Wolfe Waves (climax):** a five-point reversal pattern popularised by Bill Wolfe: points 1–3–5 and 2–4 form a channel; point 5 slightly overshoots the 1–3 line, the entry is taken there, and the target is the line from point 1 through point 4.
- **ID/NR4 (breakout mode):** today is an **inside day** (high below yesterday's high, low above yesterday's low) **and** the narrowest range of the last 4 days (NR4; → 28.36). Next day, place a buy stop one tick above today's high and a sell stop one tick below today's low; if stopped out, reverse once; exit within a few days if no follow-through.

**What it's used for:** Short-term gap, climax and volatility-expansion trades.

**How to use it on gold:**
1. **Gaps** in spot gold mainly appear at the **Sunday/Monday open** (→ 8.13) and after the daily break of futures; mid-week "gaps" on CFD charts are often artefacts of broker time zones. Gap setups translate poorly to 24-hour gold.
2. **ID/NR4 example:** today's range $3,642–$3,670 is inside yesterday's and the narrowest of 4 days. Buy stop **$3,670.10**, sell stop **$3,641.90**; initial stop at the opposite side ($28 risk).
3. Wolfe Waves are subjective (point selection); treat as **(D)** unless you can code point selection objectively.

**Why it's good:** ID/NR4 encodes a robust idea (contraction → expansion). Gap fades exploit overreaction at opens in exchange-traded markets.

**Why it's bad / risks:** Gap-based rules were designed for markets with a clear daily close and open; gold CFDs trade almost continuously, so true gaps are rare and mostly weekend events, when slippage is worst.

**Expert notes:** Of this group, range-contraction breakouts (ID/NR4) are the most transferable to gold. Evidence: ID/NR4 **(B/C)**; ADX Gapper, Whiplash, gap reversals **(C)**; Wolfe Waves **(D)**.

**Related:** → 28.36 Crabel II · → 8.13 Weekend gaps & the Sunday open · → 25 Chart & candlestick pattern encyclopedia · → 28.26 Street Smarts overview

---

## 28.33 — Larry Williams I: volatility breakout

**Level:** 🟡 Intermediate

**What it is:** **Larry Williams**, a US futures trader and author, won the 1987 Robbins World Cup Championship of Futures Trading, reportedly turning $10,000 into over $1.1 million in a year (about 11,000%; a real-money contest, with very large drawdowns along the way). His books include *How I Made One Million Dollars Last Year Trading Commodities* (1973) and *Long-Term Secrets to Short-Term Trading* (1999). His best-known system type is the **volatility breakout**: price moving a significant fraction of recent range away from the open signals the start of a directional day.

**What it's used for:** Day-trading or short swing trading of range expansion days.

**How to use it (rules as commonly coded):**
1. **Range:** yesterday's range R = high − low (Williams also used the largest of recent ranges or a multi-day range).
2. **Entry:** buy stop at **today's open + k × R**; sell stop at **today's open − k × R**, with k typically **0.5–1.0** (tested values vary).
3. **Stop:** a fixed dollar stop or a fraction of R.
4. **Exit:** at the close, or Williams's "**bailout**" exit at the **first profitable opening** (exit on the first open that shows a profit).
5. **Filters Williams used:** day-of-week and day-of-month tendencies, trend filters (e.g. close vs close N days ago) and intermarket filters (e.g. bonds for stock indices).
6. **Worked example on gold:** today's reference open $3,600 (choose a fixed session open, e.g. 00:00 broker time or the London open); yesterday's range $70; k = 0.6 → buy stop **$3,642**, sell stop **$3,558**. Stop 0.5 × R = $35. Exit on the close.

**Why it's good:** Captures range-expansion days (often news-driven trend days in gold, → 6.29) without predicting direction. Simple, mechanical, with few parameters.

**Why it's bad / risks:** On gold, the "open" is arbitrary (24-hour market), and results change with the session choice. Many signals trigger on false moves that reverse intraday. Costs and slippage on stop entries hurt.

**Expert notes:** Volatility-breakout rules from open ± k × range are among the most widely tested day-trading rules; they performed well in some futures markets in older data, with mixed results more recently. Williams's own published backtests are his; his contest result is real but shows huge volatility, not a repeatable return. Evidence **(B/C)**.

**Related:** → 10.18 Opening-range breakout · → 28.35 Crabel I · → 28.56 Breakout families · → 6.29 How gold reacts: the time frames

---

## 28.34 — Larry Williams II: %R, Oops!, smash days & other patterns

**Level:** 🟡 Intermediate

**What it is:** Williams's other named tools:
- **Williams %R:** %R = (highest high of N − close) ÷ (highest high − lowest low) × −100, usually N = 14 (Williams also used 10 and 28). Ranges 0 to −100; above −20 = "overbought", below −80 = "oversold". It is the stochastic %K flipped upside down.
- **Oops!:** the market **opens below yesterday's low** (a gap down). Place a **buy stop at (or just above) yesterday's low**. If price rallies back to it, the gap has failed and early sellers are trapped. Mirror for gap-ups above yesterday's high.
- **Smash day reversal:** a "naked" smash day closes **below the prior day's low** (strong down day); if the next day trades **above the smash day's high**, buy. A "hidden" smash day closes higher but near the bottom of its range, then is reversed the next day.
- **Specialist trap:** a breakout from a consolidation that reverses within a few days back through the box; trade the reversal.
- **Other tools:** the **Ultimate Oscillator** (a weighted average of buying pressure over 7, 14 and 28 periods), the **COT index** (positioning as a percentile of its range; → 28.59) and trading-day-of-week/month tendencies.

**What it's used for:** Short-term reversal and timing signals.

**How to use it on gold:**
1. **%R example:** 14-day high $3,760, low $3,560, close $3,580 → %R = (3,760 − 3,580) ÷ 200 × −100 = **−90** (oversold). Williams advised against fading oversold readings blindly in trends; use a trend filter.
2. **Oops! on gold:** true daily gaps are mostly the Sunday open (→ 8.13). Example: Friday low $3,620; Sunday opens $3,605. Buy stop **$3,621**; stop below the post-open low.
3. **Smash day:** Monday closes $3,595, below Friday's low of $3,602 with Monday's high $3,640. Tuesday buy stop **$3,641**; stop below Monday's low.

**Why it's good:** Simple, precise patterns built around failure of obvious moves — the same logic as Turtle Soup.

**Why it's bad / risks:** Williams himself has said the classic Oops! pattern lost effectiveness after it became widely known. Gap patterns are rare in 24-hour gold. %R alone is just an oscillator.

**Expert notes:** Williams's COT work (with Stephen Briese, *The Commitments of Traders Bible*, 2008) is one of the more lasting contributions (→ 9.8). Evidence: Oops! and smash days **(C)**; %R **(C)** as a standalone signal.

**Related:** → 7.13 Stochastics · → 9.8 COT extremes: building a COT index · → 28.28 Turtle Soup · → 26 Indicator encyclopedia

---

## 28.35 — Toby Crabel I: opening-range breakout & the stretch

**Level:** 🟠 Advanced

**What it is:** **Toby Crabel** published *Day Trading with Short Term Price Patterns and Opening Range Breakout* (1990), a rare and much-copied statistical study of short-term patterns in US futures, and later founded Crabel Capital Management, a systematic investment firm. His **opening-range breakout (ORB)** enters when price moves a predetermined amount (the **stretch**) away from the open, on the theory that early decisive movement shows the day's direction.
- **Stretch** = the 10-day average of the *smaller* of (high − open) and (open − low) for each day. It measures how far price typically moves against the day's eventual direction before going the other way.
- **Entry:** buy stop at **open + stretch**; sell stop at **open − stretch**.
- Crabel found ORB worked best after **range contraction** (NR4/NR7, inside days; → 28.36) and studied which days of the week and pattern contexts mattered.

**What it's used for:** Day trading the first decisive move after the open.

**How to use it on gold:**
1. Choose a fixed reference open (e.g. the London 08:00 UK open, or the 8:20 New York COMEX day-session reference; → 10.18).
2. For each of the last 10 days, compute min(high − open, open − low); average them. Example: average = **$14**.
3. Open $3,600 → buy stop **$3,614**, sell stop **$3,586** (OCO).
4. Stop: the opposite stretch level or a fixed fraction of ATR; exit at the session close.
5. Filter: take trades only on days after an NR7 or inside day.

**Why it's good:** Volatility-scaled, objective and quick to test. It formalises a real tendency: trend days tend to move away from the open early and not come back.

**Why it's bad / risks:** In gold, the "open" is a convention; the overnight Asian session already moved price. Many days trigger both sides (whipsaw). Spreads widen at opens (→ 8.15).

**Expert notes:** Most modern ORB variants (fixed-minute opening ranges, ACD; → 28.39) owe something to Crabel. His original findings were from 1980s futures; treat them as starting hypotheses. Evidence **(B/C)**: ORB-style rules have some support in index futures studies; gold-specific evidence is thin (→ 10.18).

**Related:** → 10.18 Opening-range breakout · → 28.36 Crabel II · → 28.39 ACD I · → 8.5 The London session

---

## 28.36 — Toby Crabel II: NR4, NR7, inside days & range contraction

**Level:** 🟡 Intermediate

**What it is:** Crabel's **range contraction** patterns, built on the principle that **periods of low volatility tend to be followed by high volatility** (and vice versa):
- **NR4:** today's range (high − low) is the **narrowest of the last 4 days**.
- **NR7:** today's range is the **narrowest of the last 7 days**.
- **Inside day (ID):** today's high is below yesterday's high and today's low above yesterday's low.
- **ID/NR4:** both at once (→ 28.32).
- **Other Crabel patterns:** "2-bar NR" (the two-day range is the narrowest of recent two-day ranges), "bull/bear hooks" (an open beyond the prior day's extreme followed by a narrow-range close back inside) and early-entry rules.

**What it's used for:** Anticipating range expansion: the next day after an NR7 is more likely than average to be a wide-range day, though the direction is unknown.

**How to use it on gold:**
1. At the daily close, test: is today's range the smallest of the last 7? (NR7.)
2. Next day, place an OCO bracket: buy stop above today's high, sell stop below today's low.
3. Stop for the filled side: the opposite side of the NR7 bar, or the midpoint (tighter).
4. Exit: at the close of the breakout day, or trail for 1–3 days.
5. **Worked example:** gold's daily ATR is $55; today's range is $3,628–$3,656 = **$28**, the narrowest of 7 days. Buy stop **$3,657**, sell stop **$3,627**. If long fills, stop at $3,627 (risk $30) or at the midpoint $3,642 (risk $15).

**Why it's good:** Range contraction → expansion is one of the most consistent statistical features of markets (volatility clustering), and it gives small risk on the entry bar.

**Why it's bad / risks:** Expansion does not tell you direction; both sides may trigger. The day after a quiet day is often a news day (e.g. pre-NFP Thursday, then NFP Friday; → 6.9), when slippage is worst.

**Expert notes:** Volatility clustering is among the best-documented regularities in finance (the basis of GARCH models; → 31), so the "expansion follows contraction" part is **(A)** as a volatility statement. Whether NR7 breakouts make money after costs is a separate question: **(B/C)**, and it must be tested on gold with realistic fills.

**Related:** → 28.32 ID/NR4 · → 28.48 Bollinger Squeeze · → 28.42 TTM Squeeze · → 7.14 ATR & volatility

---

## 28.37 — Connors RSI(2)

**Level:** 🟡 Intermediate

**What it is:** A short-term **mean-reversion** strategy popularised by **Larry Connors** and **Cesar Alvarez** in *Short Term Trading Strategies That Work* (2008) and earlier Connors publications. It uses Wilder's RSI with a very short **2-period** look-back, which swings to extremes after just one or two strong days. The logic: in a long-term uptrend, sharp short-term pullbacks tend to bounce.

**What it's used for:** Buying short-term dips in uptrends (or shorting short-term spikes in downtrends) for holding periods of a few days.

**How to use it (rules as commonly coded):**
1. **Trend filter:** close above the **200-day SMA** (longs only).
2. **Entry:** **RSI(2) below 10** (more aggressive: below 5) → buy on the close.
3. **Exit:** close above the **5-day SMA** (some versions: RSI(2) above 70).
4. **Shorts (mirror):** below the 200-day SMA, RSI(2) above 90 (or 95) → short; cover on a close below the 5-day SMA.
5. **Stops:** Connors argued that stops reduced the performance of these mean-reversion rules in his tests; most traders still add a disaster stop (e.g. 3 × ATR) for leveraged products.
6. **Worked example:** gold's 200-day SMA $3,450; after three down days gold closes $3,640 with RSI(2) = 4 → buy at **$3,640**. Two days later it closes $3,675, above the 5-day SMA of $3,668 → exit, +$35/oz. Disaster stop: 3 × $55 ATR = $165 → $3,475.

**Why it's good:** Simple, high win rate, short exposure. The trend filter avoids buying dips in bear markets.

**Why it's bad / risks:** Typical profile: many small wins, occasional large losses (negatively skewed). Without a stop, one crash-type move (e.g. 30 January 2026) can wipe out months of gains. High win rates are psychologically seductive.

**Expert notes:** RSI(2)-type rules have been widely replicated on US stock indices (where short-term reversal has a long history), with weaker results in recent years and in many commodity markets. Gold's short-horizon return autocorrelation is weak in most samples, so test it rather than assume the equity results transfer (→ 22.21). Evidence **(B)** on equity indices, **(C)** on gold.

**Related:** → 7.12 RSI · → 10.13 Mean reversion · → 28.38 Connors II · → 28.55 Mean-reversion families

---

## 28.38 — Connors II: TPS, Double 7s, R3, cumulative RSI & ConnorsRSI

**Level:** 🟠 Advanced

**What it is:** Other Connors/Alvarez mean-reversion rules (mostly from *Short Term Trading Strategies That Work*, 2008, and *High Probability ETF Trading*, 2009), as commonly described:
- **TPS (Time, Price, Scale-in):** price above the 200-day MA; **RSI(2) below 25 for two days in a row** → buy **10%** of the full position on the close. If the close the next day is lower than the previous entry, buy **20%** more; then **30%**; then **40%**. **Exit** all when RSI(2) closes above **70**.
- **Double 7s:** price above the 200-day MA; **close at a 7-day low** → buy on the close; **exit on a close at a 7-day high**.
- **R3:** price above the 200-day MA; RSI(2) falls for **three days in a row**, the first drop starting from below about 60 and the third day's reading below 10 → buy on the close; exit when RSI(2) closes above 70.
- **Cumulative RSI:** sum the RSI(2) of the last two days; if below a threshold (commonly quoted as 35) with price above the 200-day MA → buy; exit when RSI(2) rises above about 65.
- **ConnorsRSI (2012):** **CRSI = [RSI(3) of close + RSI(2) of the up/down streak length + percent rank of today's 1-day return over the past 100 days] ÷ 3**. Low values (e.g. below 10–15) mark deeper short-term oversold conditions.

**What it's used for:** More refined short-term pullback entries, with scaling-in (TPS) to improve average entry price.

**How to use it (TPS worked example on gold, full position = 10 oz):**
1. RSI(2) is 18 then 21 (two days < 25), close $3,620 → buy **1 oz** at $3,620.
2. Next close $3,600 (lower) → buy **2 oz**. Next close $3,585 → **3 oz**. Next close $3,570 → **4 oz**.
3. Average price = (3,620 + 2 × 3,600 + 3 × 3,585 + 4 × 3,570) ÷ 10 = (3,620 + 7,200 + 10,755 + 14,280) ÷ 10 = 35,855 ÷ 10 = **$3,585.50**.
4. Exit all when RSI(2) closes above 70, e.g. at $3,630 → profit (3,630 − 3,585.50) × 10 = **$445**.

**Why it's good:** Precisely defined, testable, and the scale-in improves the entry price when the bounce comes.

**Why it's bad / risks:** TPS is **averaging down**: 90% of the position is added as the trade goes against you. It works only because size is capped (at 100%) and gated by the 200-day trend filter — it is not martingale, but it shares its tail risk when a trend breaks (→ 28.51). A sustained decline turns the full position into a large loss.

**Expert notes:** These rules were designed and tested mainly on US equity ETFs, where short-term mean reversion was historically strong. Many share the same core signal, so testing all of them on the same data is a multiple-testing problem (→ 11.11). Evidence **(B)** on equity indices historically, **(C)** on gold.

**Related:** → 28.37 Connors RSI(2) · → 10.30 Martingale & averaging down · → 11.11 Multiple testing · → 12.26 Scaling in & scaling out

---

## 28.39 — Mark Fisher's ACD I: opening range, A and C

**Level:** 🟠 Advanced

**What it is:** **Mark B. Fisher**, a NYMEX energy trader and founder of MBF Clearing Corp, described the **ACD method** in *The Logical Trader* (2002). It is an opening-range system with reference levels:
- **Opening range (OR):** the high and low of a fixed period after the open (Fisher sized it by market, e.g. minutes to tens of minutes; sources mention 5–30 minutes, longer for crude oil in some descriptions).
- **A value:** a fixed offset per instrument (sources differ on whether it is a fixed amount or a fraction of average daily range; Fisher calibrated it per market).
- **A up** = OR high + A; **A down** = OR low − A.
- **A "good A":** price trades through the A level and **holds beyond it for a set time** (commonly described as about half the opening-range length). That is the signal to go with the move.
- **Failed A:** price reaches A but falls back through the opening range.
- **C up / C down:** a second set of levels beyond the opposite side of the OR. A **C in the opposite direction after a failed A** is a reversal signal.
- **B and D:** stop reference levels for A and C trades respectively (inside or at the edge of the opening range).

**What it's used for:** Day trading (and multi-day position building) with a framework that reacts to whether the early move is accepted or rejected.

**How to use it on gold:**
1. Pick a reference open (e.g. 8:20 New York COMEX day session, or 08:00 UK London open; keep it fixed in testing; DST mismatch weeks shift UK times — → 6.6).
2. OR = first 15 minutes: $3,610–$3,622. A = $6 (calibrated, e.g. ≈ 10% of daily ATR).
3. **A up** = **$3,628**; **A down** = **$3,604**.
4. Price trades $3,629 and stays above $3,628 for 8 minutes (≈ half the OR length) → **good A up**, buy $3,629, stop at the B level (e.g. the OR midpoint $3,616 or OR low).
5. If instead price touches $3,628, falls back below $3,610 and reaches a C down level (say $3,600), that is a **failed A + C down** → sell, stop above the OR high.

**Why it's good:** It forces you to wait for confirmation (time + price) rather than react to the first tick; failed-A reversals capture trapped traders.

**Why it's bad / risks:** Calibration (OR length, A, C) is market-specific and was originally done for exchange-traded futures. In 24-hour gold the open is a convention. Choppy, rotational days produce failed signals on both sides.

**Expert notes:** Fisher's firm was well known for training traders in this method; there is no independent published test of ACD on gold. Evidence **(C)**.

**Related:** → 28.35 Crabel ORB · → 28.40 ACD II · → 10.18 Opening-range breakout · → 8.6 The New York session

---

## 28.40 — Mark Fisher's ACD II: pivot range, the number line & gold

**Level:** 🟠 Advanced

**What it is:**
- **Pivot range:** from the prior day's high (H), low (L) and close (C): pivot = (H + L + C) ÷ 3 and midpoint = (H + L) ÷ 2. The band between them is the **pivot range** (the same arithmetic later popularised as the "central pivot range", CPR). Price above it = bullish bias, below = bearish; a trade against the pivot range needs more confirmation.
- **Multi-day pivot ranges:** the same calculation over 3-, 5- or more-day windows ("macro" pivot ranges) to frame swing trades.
- **The number line:** Fisher scores each day by its ACD outcome (e.g. a good A up that closes above the pivot range scores positive; the mirror negative) and keeps a **rolling 30-day sum**. A strongly positive number line indicates a bull trend; negative a bear trend; near zero a range. (The exact score values are in the book; online summaries differ.)
- **Fisher's trading principles:** know where you are wrong before you enter; size up only when multiple timeframes agree; failed signals are signals too.

**What it's used for:** Combining intraday signals with a daily bias filter and a trend scoreboard.

**How to use it on gold:**
1. **Worked pivot range:** yesterday H $3,660, L $3,580, C $3,640 → pivot = (3,660 + 3,580 + 3,640) ÷ 3 = 10,880 ÷ 3 = **$3,626.67**; midpoint = (3,660 + 3,580) ÷ 2 = **$3,620**. Pivot range = **$3,620–$3,626.67**.
2. If today's A up triggers and price is above the pivot range → full-size long. If A up triggers but price is below the pivot range → reduced size or pass.
3. A **narrow** pivot range (here $6.67 against a $55 ATR) is often read as a hint of a trending day; a wide one as a range day.
4. Track your own 30-day number line in a spreadsheet; only take with-trend A signals when it is strongly positive or negative.

**Why it's good:** The pivot range is objective and widely watched; the number line is a simple regime filter.

**Why it's bad / risks:** Pivot levels on spot gold depend on the broker's daily close time (→ 11.6), so different traders see different pivots. Narrow-pivot "trend day" lore is anecdotal.

**Expert notes:** Floor-trader pivots (→ 7.22) and the pivot range are self-referential tools: they matter, if at all, because many traders watch them. Evidence **(C)**.

**Related:** → 7.22 Pivot points · → 28.39 ACD I · → 11.6 Timezones, daily bars, sessions & gaps · → 24 Price action & market structure

---

## 28.41 — Al Brooks' price-action setups (summary)

**Level:** 🟠 Advanced

**What it is:** **Al Brooks**, a former ophthalmologist turned E-mini trader, wrote *Reading Price Charts Bar by Bar* (2009) and the trilogy *Trading Price Action: Trends / Trading Ranges / Reversals* (2012). He reads every bar on (usually) a 5-minute chart with a 20-bar EMA and no other indicators. His named concepts include:
- **Always-in direction:** at any moment, if you had to be long or short, which would it be?
- **Bar counting: H1/H2 and L1/L2:** in a bull trend, each pullback's first bar that goes above the prior bar's high is High 1 (H1); the second attempt is High 2 (H2), the classic with-trend entry. L1/L2 mirror in bear trends.
- **Wedges and three pushes**, **double tops/bottoms**, **micro double tops/bottoms**, **final flags**, **breakout pullbacks**, **failed breakouts**, **second entries** (the second signal in the same direction is more reliable than the first), **micro channels**, **barb wire** (tight overlapping bars to avoid), **20-gap-bar rule** (after 20+ bars without touching the EMA, the first EMA touch is usually bought/sold).
- **The trader's equation:** probability × reward must exceed (1 − probability) × risk.

**What it's used for:** Discretionary day and swing trading from pure price action.

**How to use it on gold:**
1. Use a liquid session (London/New York overlap) and a 5-minute chart with a 20-EMA.
2. In a clear bull trend, wait for a two-legged pullback and buy an H2 above the signal bar's high, stop below the pullback low.
3. Apply the trader's equation: an H2 with an estimated 60% chance, risk $8, reward $8 has expectancy 0.6 × 8 − 0.4 × 8 = **+$1.60/oz** before costs; a $0.30–$0.50 spread consumes a large part of it (→ 4.11).

**Why it's good:** Teaches very detailed reading of trend vs range behaviour and of trapped traders.

**Why it's bad / risks:** Enormous, discretionary rule set; probabilities are the author's estimates, not measured statistics. Very cost-sensitive at the scalping end.

**Expert notes:** Full coverage of swing structure, bar counting and Brooks's setups is in Section 24. Evidence **(C)**: some components can be coded (H2 counts, EMA-gap rules) and tested; most cannot.

**Related:** → 24 Price action & market structure · → 25 Chart & candlestick pattern encyclopedia · → 10.28 Scalping, and why costs kill it · → 12.24 Reward-to-risk & expectancy

---

## 28.42 — The TTM Squeeze (John Carter)

**Level:** 🟡 Intermediate

**What it is:** A volatility-breakout indicator and method from **John Carter**'s *Mastering the Trade* (2005; later editions), building on Bollinger's squeeze idea (→ 28.48). It has two parts:
- **Squeeze dots:** the squeeze is **"on"** when the **Bollinger Bands (20, 2 standard deviations)** are entirely **inside the Keltner Channels (20, 1.5 × ATR)**, i.e. volatility is unusually compressed (shown as red/black dots). It **"fires"** when the Bollinger Bands expand back outside the Keltner Channels (green/grey dots).
- **Momentum histogram:** a smoothed momentum measure (commonly coded as a 20-period linear regression of price minus the average of the 20-period Donchian midline and the 20-period SMA) that shows direction and acceleration.

**What it's used for:** Entering at the start of a volatility expansion in the direction of momentum.

**How to use it (rules as commonly described):**
1. Wait for the squeeze to be on for several bars (a meaningful compression).
2. **Entry:** on the first bar the squeeze fires, go **long if the histogram is above zero (and rising)**, short if below zero.
3. **Exit:** when the histogram shows **two consecutive bars of declining momentum** (it changes shade), or on a trailing stop.
4. **Stop:** below the recent swing low or a multiple of ATR.
5. **Worked example (1-hour gold):** squeeze on for 9 bars during the Asian session, BB width $22 vs KC width $30. At the London open the BB expands outside the KC; histogram positive and rising; gold $3,648. Buy **$3,648**, stop below the squeeze-period low at **$3,633** (risk $15). Exit after two declining histogram bars at $3,671 (+$23, ≈ 1.5R).

**Why it's good:** Visual, objective compression definition and a simple directional filter. It packages a real phenomenon (volatility clustering; → 28.36).

**Why it's bad / risks:** The histogram direction at the moment of firing is often a coin flip in quiet markets; many squeezes fire into nothing. In gold, compressions before scheduled news (CPI, NFP, FOMC) end with spikes that slip stop entries (→ 6.30).

**Expert notes:** The squeeze is a special case of "Bollinger BandWidth at a low", expressed relative to ATR. Parameter changes (BB 2.0 vs KC 1.5/2.0) materially change signal counts. Evidence **(C)** for the specific method; **(B)** for contraction → expansion.

**Related:** → 7.16 Keltner channels & the squeeze · → 28.48 Bollinger I: the Squeeze · → 28.36 Crabel II · → 8.4 The Asian session & Shanghai

---

## 28.43 — Ichimoku trading systems

**Level:** 🟡 Intermediate

**What it is:** **Ichimoku Kinko Hyo** ("one-glance equilibrium chart") was developed over decades by Japanese journalist **Goichi Hosoda** (pen name Ichimoku Sanjin) and published in 1969. Components (standard settings 9, 26, 52):
- **Tenkan-sen** (conversion line) = (9-period high + 9-period low) ÷ 2.
- **Kijun-sen** (base line) = (26-period high + low) ÷ 2.
- **Senkou Span A** = (Tenkan + Kijun) ÷ 2, plotted **26 periods ahead**.
- **Senkou Span B** = (52-period high + low) ÷ 2, plotted **26 periods ahead**.
- **The cloud (kumo)** = the area between Spans A and B.
- **Chikou Span** (lagging line) = today's close plotted **26 periods back**.
- Hosoda also wrote on **time theory** (basic numbers 9, 17, 26 and others), **wave theory** and **price targets** (the V, N, E and NT calculations).

**What it's used for:** A complete trend-following framework: trend direction (price vs cloud), momentum (Tenkan/Kijun), support/resistance (cloud, Kijun) and confirmation (Chikou).

**How to use it (common systems):**
1. **Kumo breakout (trend system):** long when price **closes above the cloud**, the **future cloud is bullish** (Span A > Span B), and the **Chikou is above the price of 26 periods ago**. Exit on a close below the Kijun (or back into the cloud).
2. **TK cross:** long when Tenkan crosses above Kijun. Graded **strong** if it happens above the cloud, **neutral** inside it, **weak** below it.
3. **Kijun bounce:** in an established trend, buy pullbacks that hold the Kijun.
4. **Worked calculation (daily gold):** 9-day high/low $3,700/$3,600 → Tenkan **$3,650**. 26-day $3,760/$3,520 → Kijun **$3,640**. Span A = (3,650 + 3,640) ÷ 2 = **$3,645** (plotted 26 days ahead). 52-day $3,900/$3,500 → Span B **$3,700** (plotted ahead). Future cloud: A ($3,645) < B ($3,700) → **bearish** future cloud. Even if price at $3,680 is above Tenkan and Kijun, the kumo-breakout long is **not** valid.

**Why it's good:** Everything is computed from highs/lows, so it is fully codeable. The cloud-filter-plus-Kijun-exit system is a reasonable medium-term trend follower.

**Why it's bad / risks:** Settings were designed for the Japanese six-day trading week of the time; on 24-hour, five-day gold (and with weekend Sunday bars on some brokers), "26 periods" means different calendar spans across feeds. Many signals overlap; it is easy to cherry-pick.

**Expert notes:** Underneath, Ichimoku is a set of Donchian midpoints (→ 28.16), so it behaves like other trend-following systems. Some traders change settings (e.g. 10/30/60 or 20/60/120 for 24/7 crypto); there is no evidence any setting is special. Evidence **(B/C)**: trend component inherits trend-following evidence; the specific signals have little independent testing.

**Related:** → 7.29 Ichimoku Kinko Hyo · → 28.16 Donchian systems · → 28.54 CTA-style trend following · → 26 Indicator encyclopedia

---

## 28.44 — Heikin Ashi strategies

**Level:** 🔵 Beginner

**What it is:** **Heikin Ashi** ("average bar" in Japanese) candles smooth price to show trends more clearly:
- **HA close** = (open + high + low + close) ÷ 4.
- **HA open** = (previous HA open + previous HA close) ÷ 2.
- **HA high** = max(high, HA open, HA close); **HA low** = min(low, HA open, HA close).
- In a strong uptrend, HA candles are green with **no lower shadow** ("flat-bottomed"); in a strong downtrend, red with no upper shadow. Small bodies with shadows on both sides signal indecision.

**What it's used for:** Visual trend riding: stay in while the candles stay one colour and flat-bottomed (for longs).

**How to use it (rules as commonly coded):**
1. **Entry:** after a colour change from red to green, enter long when **two (or three) consecutive green HA candles with no lower shadow** print. Optional filter: price above a 50-period MA.
2. **Exit:** on the first red HA candle, or the first green candle with a lower shadow.
3. **Worked calculation (4-hour gold):** previous HA open $3,600, HA close $3,620 → HA open = **$3,610**. The current bar has O $3,618, H $3,650, L $3,612, C $3,640 → HA close = (3,618 + 3,650 + 3,612 + 3,640) ÷ 4 = 14,520 ÷ 4 = **$3,630**; HA high = max(3,650, 3,610, 3,630) = **$3,650**; HA low = min(3,612, 3,610, 3,630) = **$3,610**. HA low = HA open → **no lower shadow** (bullish).
4. **Crucially:** your orders fill at **real** prices, not HA prices. The HA close ($3,630) is not where you could trade; the real close was $3,640.

**Why it's good:** Reduces noise and helps beginners sit with a trend instead of reacting to every red candle.

**Why it's bad / risks:** It lags (each HA open uses the prior bar). The biggest danger is **fake backtests**: testing on an HA chart with fills at HA prices produces impossible results. TradingView offers an option to fill strategy orders using standard OHLC prices on non-standard charts; use it, or compute HA signals on a standard chart.

**Expert notes:** HA trend rules are essentially smoothed momentum; any edge comes from the underlying trend-following component. Many "90% win rate" HA strategies sold online are artefacts of HA-price fills. Evidence **(C)**.

**Related:** → 7.3 Chart types · → 11.19 Fill assumptions · → 16.19 EA/bot sellers & fake backtests · → 28.45 Renko & range bars

---

## 28.45 — Renko & range-bar strategies

**Level:** 🟡 Intermediate

**What it is:**
- **Renko** (from the Japanese *renga*, brick): a chart that ignores time and plots a new **brick** only when price moves by a fixed **brick size** (e.g. $10) or an ATR-based size. Traditionally, an up brick forms when price closes a full brick above the previous brick's top; a **reversal requires a move of two bricks** in the opposite direction.
- **Range bars** (developed by Vicente Nicolellis in the 1990s): every bar has the **same high-to-low range**; a new bar starts when the range is exceeded. Fast markets produce many bars; quiet markets few.

**What it's used for:** Filtering noise and time; seeing clean trends and breakouts.

**How to use it (common Renko strategy):**
1. Brick size: fixed ($10 on gold) or ATR(14) of daily data (e.g. $55 for swing trading).
2. **Entry:** long after **two consecutive up bricks** following a down sequence; short on the mirror.
3. **Stop:** the reversal point (two bricks against).
4. **Worked example ($10 bricks):** the last up brick runs $3,590–$3,600. A new up brick prints when price reaches **$3,610**. A down reversal brick ($3,580–$3,590) needs price at **$3,580** (two bricks below the top). A long entered at $3,610 therefore has a stop at $3,580 (risk $30).
5. **Range bars:** e.g. $5 range bars on gold during London/NY; trade breakouts of the previous bar's high/low in the direction of a 20-bar MA.

**Why it's good:** Clean trend visuals; ATR bricks adapt to volatility; range bars expand detail when the market is active.

**Why it's bad / risks:** **Backtests on Renko and range bars are often wrong**: the chart builds bricks from closes or ticks in ways that imply fills at prices that never traded, or look ahead within a bar. Gaps (Sunday opens) create several bricks at once at prices you could never have traded. Platforms such as TradingView warn that strategies on non-standard chart types can give unrealistic results.

**Expert notes:** Renko with a two-brick reversal is essentially Point & Figure (→ 28.47) drawn differently. If you use it, generate signals from Renko but simulate fills on tick or 1-minute data with spread and slippage (→ 11.19). Evidence **(C)**.

**Related:** → 28.47 Point & Figure · → 28.44 Heikin Ashi · → 11.19 Fill assumptions · → 7.3 Chart types

---

## 28.46 — Kagi & three-line break

**Level:** 🟡 Intermediate

**What it is:** Two Japanese time-independent charts introduced to Western traders mainly by **Steve Nison** (*Beyond Candlesticks*, 1994):
- **Kagi chart:** a continuous vertical line that keeps extending in the current direction until price reverses by a **reversal amount** (a fixed amount or a %, e.g. 4%), at which point a short horizontal line is drawn and a new vertical line starts. Former highs are **shoulders**, former lows are **waists**. The line becomes **thick (yang)** when price rises above a previous shoulder and **thin (yin)** when it falls below a previous waist.
- **Three-line break:** a new white line is drawn when the close exceeds the high of the previous line; a black line when it closes below the low. A **reversal** requires the close to break the extreme of the last **three** lines in the current direction.

**What it's used for:** Filtering minor moves to show the dominant trend; generating simple trend signals.

**How to use it (common rules):**
1. **Kagi:** buy when the line turns from yin to yang (price exceeds the previous shoulder); sell when it turns yang to yin (breaks the previous waist).
2. **Kagi example (reversal $40):** gold rises from $3,500 to $3,640 (shoulder). A reversal needs a fall to $3,600 ($40). It falls to $3,580 (waist), then rallies; when it exceeds $3,640 the line turns yang → **buy**. A fall below $3,580 would turn it yin → sell.
3. **Three-line break example:** three white lines with lows $3,600, $3,620, $3,640 and current high $3,680. A black reversal line needs a **close below $3,600** (the low of the three lines). Until then, the trend is up.

**Why it's good:** Both reduce whipsaws compared with every close crossing a level; both are mechanical and simple.

**Why it's bad / risks:** Reversals come late by design; a large reversal amount means large give-backs. Like Renko, backtests need care with fills.

**Expert notes:** Kagi with a fixed reversal is a swing filter similar to Livermore's Market Key (→ 28.4) and P&F (→ 28.47). There is no meaningful independent evidence specific to Kagi or three-line break. Evidence **(C)**.

**Related:** → 28.47 Point & Figure · → 28.4 Livermore II · → 7.3 Chart types · → 28.45 Renko & range bars

---

## 28.47 — Point & Figure methods

**Level:** 🟡 Intermediate

**What it is:** **Point & Figure (P&F)** charting dates back to the late 19th century ("figure charts"), was described by Victor de Villiers (*The Point and Figure Method of Anticipating Stock Price Movements*, 1933), formalised in its **3-box reversal** form by **A.W. Cohen** (Chartcraft, 1940s), and is taught today by **Thomas Dorsey** (*Point and Figure Charting*) and **Jeremy du Plessis** (*The Definitive Guide to Point and Figure*). Columns of **X** (rising) and **O** (falling) are drawn; a new X is added each time price rises by one **box size**; a switch to an O column needs a fall of **reversal × box size** (typically 3 boxes). Time is ignored.
- **Signals:** **double-top buy** (an X column exceeds the previous X column's top), **double-bottom sell**, **triple-top buy/triple-bottom sell**, **bullish/bearish catapult**, **bullish/bearish triangle**, **spread triple top**, **bull trap / bear trap**, **high/low poles**.
- **Trendlines:** the **45° bullish support line** and **bearish resistance line**, drawn diagonally through boxes.
- **Price objectives:** **vertical count** = boxes in the thrust column × box size × reversal, added to the column's low; **horizontal count** = columns across a base × box size × reversal (→ 28.8).
- **Bullish Percent Index:** % of stocks in a group on P&F buy signals (e.g. the gold miners BPI; → 28.65).

**What it's used for:** Objective breakout signals, trend lines and targets with noise filtered out.

**How to use it on gold:**
1. Box $10, 3-box reversal ($30), using closes or high/low (choose one and keep it).
2. **Double-top buy:** the previous X column topped at $3,680; buy when the current X column prints $3,690.
3. **Vertical count:** a rising X column from $3,500 to $3,620 = 12 boxes → 12 × $10 × 3 = $360 → objective **$3,860**.
4. **Stop:** below the last O column's low, or when a double-bottom sell triggers.
5. For long histories, use **percentage (log) boxes** (e.g. 1%) so the chart scales from $1,000 to $5,000 consistently.

**Why it's good:** Very clear rules; widely used for long-term trend and relative-strength work (Dorsey's methodology); filters time-based noise.

**Why it's bad / risks:** Box and reversal choices change everything. Late entries after big X columns. Counts are rough.

**Expert notes:** P&F double-top buys are a form of swing breakout; their evidence is that of breakout/momentum families. Du Plessis provides detailed P&F statistics in his own work; treat any quoted success rates as the author's data. Evidence **(C)**; relative-strength P&F applications inherit momentum evidence **(B)**.

**Related:** → 28.8 Wyckoff IV (P&F counts) · → 28.45 Renko & range bars · → 28.65 Gold-specific approaches II · → 25 Chart & candlestick pattern encyclopedia

---

## 28.48 — Bollinger I: the Squeeze (Method I)

**Level:** 🟡 Intermediate

**What it is:** **John Bollinger** created Bollinger Bands in the early 1980s: a 20-period SMA ± 2 standard deviations (→ 7.15). In *Bollinger on Bollinger Bands* (2001) he described three methods. **Method I, the Squeeze**, is a volatility-breakout method:
- **BandWidth** = (upper band − lower band) ÷ middle band.
- A **Squeeze** occurs when BandWidth falls to its **lowest level in about six months** (≈ 125 daily bars).
- Bollinger warned of the **head fake**: the first move out of a squeeze often goes the wrong way before the real move.

**What it's used for:** Anticipating a volatility expansion and trading the breakout.

**How to use it (rules as described / commonly coded):**
1. Compute BandWidth daily. A Squeeze = BandWidth ≤ its 125-day minimum.
2. Wait for price to **close outside a band**. Confirm direction with a volume-based indicator (Bollinger suggested indicators such as Accumulation/Distribution or Money Flow Index; on spot gold use futures volume or skip).
3. Enter in the breakout direction; use a **parabolic SAR** or the opposite band as a trailing stop (Bollinger suggested Parabolic for squeeze breakouts).
4. Beware the head fake: one approach is to wait for a pullback inside the band and re-break.
5. **Worked example:** gold 20-SMA $3,600, standard deviation $25 → bands $3,550/$3,650; BandWidth = 100 ÷ 3,600 = **2.78%**, the lowest in six months. Gold closes **$3,656** (above the upper band) → long; initial stop at the middle band **$3,600** (risk $56).

**Why it's good:** Objective volatility-contraction rule with a long practitioner history; it complements trend systems by catching new trends from quiet bases.

**Why it's bad / risks:** Squeezes can last a long time; head fakes are common; many squeeze breaks in gold occur on news.

**Expert notes:** The Squeeze, TTM Squeeze (→ 28.42) and NR7 (→ 28.36) are three versions of the same idea. Evidence **(B/C)**.

**Related:** → 7.15 Bollinger Bands · → 28.49 Bollinger II · → 28.42 TTM Squeeze · → 28.36 Crabel II

---

## 28.49 — Bollinger II: walking the bands, W-bottoms & M-tops (Methods II & III)

**Level:** 🟠 Advanced

**What it is:**
- **%b** = (price − lower band) ÷ (upper band − lower band): 1.0 = at the upper band, 0 = at the lower band.
- **Walking the bands:** in strong trends, price repeatedly tags or closes outside the band ("walks" along it). Bollinger's rule: **tags of the bands are just that — tags, not signals**. A close outside the band can be *continuation*, not a sell signal.
- **Method II (trend following):** buy when %b is high (e.g. > 0.8) **and** a volume indicator such as MFI is strong (e.g. MFI(10) > 80); sell on the mirror (%b < 0.2 and MFI < 20).
- **Method III (reversals):** look for divergences between %b (or price) and a volume indicator. The classic patterns:
  - **W-bottom:** a first low at or below the lower band; a rally (often to the middle band); a second low that may be *lower in price* but is **inside** the band (higher %b). Buy on a break above the rally high between the lows.
  - **M-top:** the mirror: a high at/above the upper band, a pullback, a second high that fails to reach the upper band (lower %b). Sell on a break below the intervening low.

**What it's used for:** Distinguishing strong trends (walking) from exhausted moves (W/M).

**How to use it on gold:**
1. **Walking:** if gold closes above the upper band three times in five days with the middle band rising, treat it as trend strength; trail a stop under the middle band rather than shorting.
2. **W-bottom example:** first low $3,520 (band at $3,530 → %b < 0); rally to $3,600 (middle band); second low $3,515 with the lower band now at $3,490 (%b ≈ 0.2). Buy stop **$3,601**; stop below $3,515.
3. **M-top mirror** for short setups after extended rallies.

**Why it's good:** Teaches the most common band mistake (fading strong trends) and gives a structured reversal pattern with defined risk.

**Why it's bad / risks:** Method II and III rely on volume indicators, weak on spot gold (→ 7.18). W/M patterns are partly subjective (what counts as the "rally"?).

**Expert notes:** Bollinger's own guidance emphasises combining bands with independent indicators (not just more price-based oscillators). Evidence **(C)** for the specific methods; band-based mean reversion on gold should be tested with a trend filter (→ 10.13).

**Related:** → 28.48 Bollinger I · → 7.15 Bollinger Bands · → 25 Chart & candlestick pattern encyclopedia · → 10.13 Mean reversion

---

## 28.50 — Grid trading

**Level:** 🟡 Intermediate

**What it is:** A **grid** places buy orders at fixed intervals below the price and sell (take-profit) orders at fixed intervals above, profiting from oscillation without predicting direction. Variants: **long-only grid** (buy every $X down, sell each lot $X higher), **two-sided/hedged grids** (long and short orders both ways) and **martingale grids** (bigger lots at each lower level; → 28.51). Grid EAs (expert advisors) for gold are heavily marketed on MT4/MT5.

**What it's used for:** Harvesting range-bound noise. It "works" (produces smooth equity curves) as long as price stays in a range.

**How to use it (and the maths of failure):**
1. Example grid: buy 1 oz every **$50** down from **$5,500**, each with a take-profit $50 higher.
2. In a range ($5,400–$5,550), it books $50 per completed round trip — smooth profits.
3. Now replay gold's 2026 decline (→ 15.23): from $5,500 down to $3,550 is (5,500 − 3,550) ÷ 50 + 1 = **40 levels** → **40 oz** long.
4. Average entry = (5,500 + 3,550) ÷ 2 = **$4,525**. Unrealised loss at $3,550 = 40 × (4,525 − 3,550) = 40 × 975 = **−$39,000**.
5. Required margin at 20:1 (5% of notional): 40 × 3,550 × 5% = **$7,100** — so an account of, say, $20,000 that started this grid would have been close to margin close-out long before the bottom.

**Why it's good:** Profitable in sideways markets; no forecasting needed; easy to automate.

**Why it's bad / risks:** A long grid is effectively **short a put option**: small steady gains, catastrophic loss in a trend. Gold trends hard (2013, 2026). Overnight financing on a growing position adds up (→ 4.14). Most "gold grid EA" track records end in a blow-up (→ 16.20).

**Expert notes:** Grids are a form of mean-reversion with unlimited averaging down. A grid only survives with a hard **maximum exposure** and a **stop on the whole basket**, which converts it into an ordinary range strategy with defined risk. Evidence: **(D)** as a standalone "money machine"; the maths of ruin is certain if exposure is uncapped and leveraged.

**Related:** → 10.29 Grid trading: why it blows up · → 16.20 Martingale & grid robots · → 28.51 Martingale & anti-martingale · → 12.23 Risk of ruin

---

## 28.51 — Martingale & anti-martingale

**Level:** 🔵 Beginner

**What it is:**
- **Martingale:** a betting system from 18th-century France: **double the stake after each loss**, so the first win recovers all previous losses plus one unit. Variants: **d'Alembert** (add one unit after a loss), **Labouchère** (cancellation lines), **averaging down** in trading.
- **Anti-martingale (reverse martingale):** **increase size after wins and decrease after losses**. In trading, any **percent-of-equity sizing** is anti-martingale (positions grow with the account and shrink in drawdowns), as are pyramiding (→ 12.27) and the Turtle drawdown rule (→ 28.17). Formal variants include **fixed fractional**, **optimal f** (Ralph Vince) and **fixed ratio** (Ryan Jones).

**What it's used for:** Martingale: attempting to make losses "impossible". Anti-martingale: compounding winners while limiting drawdowns.

**How to use it (the maths):**
1. **Martingale loss sequence:** stakes 1, 2, 4, 8, 16, 32, 64 → after 7 straight losses the total lost = 1 + 2 + 4 + 8 + 16 + 32 + 64 = **127 units**, and the next bet must be **128 units** to win back 1 unit.
2. On gold: a $10/point initial stake becomes **$1,280/point** after 7 losses. With a $25 stop, that eighth trade risks $32,000 to make $250 net.
3. Seven losses in a row is normal for a 50% strategy over a few hundred trades (probability of a given 7-loss run starting = 0.5⁷ = 1/128).
4. **Anti-martingale (fixed fractional):** risk 1% of current equity: at £20,000 risk £200; after a 10% drawdown (£18,000) risk £180; after growth to £25,000 risk £250.

**Why it's good:** Anti-martingale sizing keeps you alive in losing streaks and compounds in winning streaks — it is the standard professional approach.

**Why it's bad / risks:** Martingale requires infinite capital and no position limits; with leverage and finite accounts, ruin is mathematically certain over time. It produces beautiful equity curves until the day it doesn't (the "picking up pennies in front of a steamroller" profile).

**Expert notes:** Martingale does not change expectancy: a negative-expectancy trade stays negative however it is sized. It only reshapes the distribution into many small wins and rare total losses. Optimal f and full Kelly (→ 28.60) are aggressive anti-martingale methods that produce very large drawdowns. Evidence: martingale **(D)** (mathematically doomed); fixed-fractional anti-martingale is standard practice **(A)** as a survival method.

**Related:** → 10.30 Martingale & averaging down · → 12.23 Risk of ruin · → 12.22 Losing streaks · → 28.60 Kelly & Thorp

---

## 28.52 — Pairs trading: distance & cointegration methods

**Level:** 🟠 Advanced

**What it is:** **Pairs trading** buys one asset and shorts a related one when their relationship stretches unusually far, betting it will revert. It was developed systematically by **Nunzio Tartaglia**'s quant group at Morgan Stanley in the mid-1980s. Two main approaches:
- **Distance method** (studied by **Gatev, Goetzmann & Rouwenhorst**, *Review of Financial Studies*, 2006): normalise two price series, pick pairs with the smallest historical distance over a formation period (12 months), then trade (over 6 months) when the spread diverges by **2 standard deviations**, closing when prices cross.
- **Cointegration method** (Engle–Granger, popularised for traders by Vidyamurthy, 2004): regress log(A) on log(B) to get a hedge ratio β; test the residual (spread) for stationarity (ADF test); trade the **z-score** of the spread: enter at ±2, exit at 0, stop at ±3 to ±4. Estimate the **half-life** of mean reversion with an Ornstein–Uhlenbeck regression: Δspread = a + b × spread(t−1); half-life = −ln(2) ÷ b.

**What it's used for:** Market-neutral (or dollar-neutral) relative-value trading.

**How to use it with gold:**
1. Candidate pairs: **gold vs silver** (the gold/silver ratio; → 14.6), **gold vs miners** (GLD vs GDX; → 14.15), **gold vs platinum** (→ 14.10), gold in USD vs gold in EUR (which is really EUR/USD), COMEX futures vs spot (basis; → 9.18).
2. **Worked example (ratio z-score):** gold/silver ratio 60-day mean 72, standard deviation 3; today 79 → z = (79 − 72) ÷ 3 = **2.33** → short gold, long silver, equal dollar amounts (e.g. $10,000 each: 10,000 ÷ 3,600 = **2.78 oz gold** short). Exit at z = 0 (ratio 72); stop at z = 4 (ratio 84).
3. **Half-life:** if the regression gives b = −0.05, half-life = 0.693 ÷ 0.05 ≈ **13.9 days** — the expected time for half the divergence to close. Use it to set a time stop (e.g. 3 × half-life).
4. Re-estimate β and the mean on a rolling window; test the out-of-sample stability of the cointegration.

**Why it's good:** Hedges out the common factor (e.g. the dollar), so returns depend on the relative move. Clear statistical framework.

**Why it's bad / risks:** Relationships break (structural change): gold and silver can diverge for years (the ratio ranged from below 20 to above 120 historically; → 14.5). Silver is far more volatile than gold, so "dollar-neutral" is not "risk-neutral" (consider volatility-weighting). Two spreads and two financing charges double costs.

**Expert notes:** Gatev et al. found the distance method profitable in US stocks over 1962–2002, with profits declining in later years; Do & Faff (2010) confirmed the decline. Commodity pairs are fewer and less stable than stock pairs. Evidence **(B)** for the general method historically; **(C)** for gold pairs specifically (→ 14.30).

**Related:** → 14.29 Pairs & spread trades: mechanics · → 14.30 Pairs & spread trades: honest evidence · → 10.24 Pairs & ratio trades · → 31 Advanced quant & algorithmic trading

---

## 28.53 — Carry strategies

**Level:** 🟠 Advanced

**What it is:** **Carry** is the return you earn from holding an asset if its price does not change. **Carry strategies** go long high-carry assets and short low-carry assets.
- **FX carry:** borrow in a low-interest currency, invest in a high-interest one (e.g. the famous yen carry trade). Historically profitable on average, with sudden crashes (Brunnermeier, Nagel & Pedersen, 2008, "Carry Trades and Currency Crashes").
- **Commodity carry:** go long commodities in **backwardation** (futures below spot; positive roll yield) and short those in **contango**.
- **Cross-asset evidence:** Koijen, Moskowitz, Pedersen & Vrugt ("Carry", *Journal of Financial Economics*, 2018) find carry predicts returns across asset classes.

**What it's used for:** Collecting a risk premium paid for providing financing, storage or insurance, usually as one factor in a diversified portfolio.

**How to use it with gold:**
1. **Gold's carry is normally negative for a long holder.** Gold futures trade in contango: forward ≈ spot × (1 + (dollar interest rate − gold lease rate) × time). Example: spot $3,600, USD rate 4.25%, lease rate 0.5% → one-year forward ≈ 3,600 × 1.0375 = **$3,735**. A long futures position "pays" about 3.75% a year through the roll (offset by interest earned on unused cash; → 10.21).
2. **CFD/spread bet longs pay financing** (benchmark rate plus a broker markup; → 4.14), so gold's carry for leveraged retail longs is clearly negative.
3. In a **cross-commodity carry portfolio**, gold usually ranks low (deep contango relative to backwardated energy/agricultural markets), so a carry strategy tends to be **underweight or short gold**.
4. **History:** in the 1990s, central banks lent gold at low lease rates; bullion banks and miners borrowed it, sold it and invested the proceeds — the "**gold carry trade**" — which added supply and later had to be unwound (→ 2.32, 15.11).

**Why it's good:** Carry is one of the best-documented return factors across asset classes and combines well with trend following.

**Why it's bad / risks:** Carry returns are negatively skewed: steady gains, sudden crashes in crises. For gold specifically, carry is a cost, not a source of return, for most traders.

**Expert notes:** Watch for rare **backwardation** in gold (e.g. spikes in lease rates during physical squeezes; → 9.19) — it signals physical tightness. The LBMA's GOFO (gold forward offered rate) series was discontinued in 2015, so gold carry is now inferred from futures spreads and lease-rate estimates. Evidence **(A/B)** for carry as a cross-asset factor; for gold the carry signal mostly says "don't expect to be paid to hold it".

**Related:** → 10.21 Carry & roll yield in gold · → 9.17 The futures curve · → 9.19 Lease rates · → 34 Macro & intermarket trading

---

## 28.54 — CTA-style trend following

**Level:** 🟠 Advanced

**What it is:** **CTAs** (Commodity Trading Advisors, i.e. managed-futures funds) such as those descended from Donchian, Dennis and the 1980s trend followers run **diversified, systematic, volatility-scaled trend-following** across dozens to hundreds of futures markets (equity indices, bonds, currencies, commodities including gold). The academic version is **time-series momentum (TSMOM)**: Moskowitz, Ooi & Pedersen (*Journal of Financial Economics*, 2012) found that an asset's own past 12-month return predicted its next month's return across 58 futures markets; Hurst, Ooi & Pedersen ("A Century of Evidence on Trend-Following Investing", 2017) extended the evidence back to 1880.

**What it's used for:** A diversifying return stream that historically performed well in prolonged crises ("crisis alpha", e.g. 2008, 2022) and poorly in choppy, trendless years.

**How to use it (a typical coded template):**
1. **Universe:** many uncorrelated markets (for a retail version: gold, silver, oil, a stock index, a bond future, a few currencies).
2. **Signal:** combine several look-backs, e.g. the sign of the 1-, 3- and 12-month returns (or MA crossovers / breakouts at several speeds) → a score from −1 to +1.
3. **Volatility scaling:** position = signal × (target volatility ÷ forecast volatility). Forecast volatility = e.g. an exponentially weighted standard deviation of daily returns (about 60-day centre of mass), annualised.
4. **Portfolio risk:** target total portfolio volatility (e.g. 10–15% a year); cap leverage; rebalance weekly or when positions drift beyond a buffer (to save costs).
5. **Worked gold sizing:** target 10% annual volatility for the gold sleeve; gold's realised volatility = 20% → hold 10 ÷ 20 = **0.5 × the sleeve's capital** in gold notional. A $100,000 sleeve → $50,000 notional → 50,000 ÷ 3,600 = **13.9 oz** long (if the signal is fully long). If gold's volatility jumps to 30% (as in early 2026), the position falls to 0.33 × → **9.3 oz**.

**Why it's good:** The most extensively evidenced active strategy family in futures. Diversification across markets matters more than any single-market rule; volatility scaling stabilises risk.

**Why it's bad / risks:** Long flat or losing stretches (e.g. much of 2011–2019 was difficult for many trend followers). Single-market trend following (e.g. gold only) is much noisier than the diversified version that the evidence describes. Fast reversals (30 January 2026) hurt.

**Expert notes:** Trend-following returns have positive skew (many small losses, occasional large gains) — the opposite of carry and mean reversion. Most CTA performance is explained by a few simple trend factors, so retail traders can approximate it cheaply; the hard part is staying with it through drawdowns. Benchmarks: SG CTA Index and SG Trend Index. Evidence **(A)** for diversified TSMOM historically; **(B)** for gold alone (→ 22.20).

**Related:** → 10.8 Trend following & time-series momentum · → 10.9 How CTAs behave in gold · → 22.8 CTAs & trend followers · → 12.12 Volatility targeting

---

## 28.55 — Mean-reversion families

**Level:** 🟡 Intermediate

**What it is:** **Mean reversion** bets that price will return towards some "normal" level after an unusual move. The main families, with a typical mechanical rule for each:
1. **Oscillator extremes:** RSI(2) < 10, %R < −90, stochastic < 20 → buy (→ 28.37, 28.34).
2. **Band/envelope reversion:** close below the lower Bollinger Band or Keltner channel → buy; exit at the middle band (→ 28.49).
3. **Z-score of price vs MA:** z = (close − SMA20) ÷ stdev20; buy at z < −2, exit at z > 0.
4. **Failed breakouts:** Turtle Soup, Oops!, springs (→ 28.28, 28.34, 28.6).
5. **Intraday VWAP reversion:** fade extensions of k standard deviations from VWAP (→ 7.17).
6. **Gap fades:** fade opening gaps towards the prior close (rarely applicable to 24-hour gold).
7. **Statistical arbitrage/pairs:** trade spreads that are stationary (→ 28.52).
8. **Long-horizon reversal:** buy assets that fell most over 3–5 years (De Bondt & Thaler, 1985, for US stocks; valuation-based gold versions in → 28.64).
9. **Range trading:** buy support, sell resistance in identified ranges (→ 10.14).

**What it's used for:** Profiting from overreaction and liquidity provision (you buy from forced or impatient sellers).

**How to use it:**
1. **Always add a regime filter** (e.g. trade long-only reversion when price is above the 200-day MA; avoid it when ADX is high).
2. **Define the exit before entry:** mean-reversion exits are usually at the mean, not on a trailing stop.
3. **Use a disaster stop** sized to survive normal noise (e.g. 2–3 × ATR) and a **time stop** (e.g. exit after 5 bars).
4. **Worked z-score example:** gold close $3,560, SMA20 $3,640, stdev20 $35 → z = (3,560 − 3,640) ÷ 35 = **−2.29** → buy. Exit when the close is above the SMA20 (z > 0); disaster stop $3,560 − 2 × $55 ATR = **$3,450**; time stop 5 days.

**Why it's good:** High win rates; steady returns in range-bound markets; provides liquidity when others are forced to sell.

**Why it's bad / risks:** Negatively skewed: small frequent gains, occasional large losses when a "deviation" turns into a trend (gold in 2013 and 2026). Highly sensitive to costs because targets are small.

**Expert notes:** Short-term reversal is well documented in individual stocks and stock indices historically (e.g. Jegadeesh 1990; Lehmann 1990), much weaker in commodity futures, where time-series momentum dominates at 1–12-month horizons. For gold, short-term mean reversion and trend following often both fail to beat costs on intraday horizons (→ 22.21). Evidence **(B)** for equities, **(C)** for gold.

**Related:** → 10.13 Mean reversion · → 10.14 Range trading · → 28.56 Breakout families · → 31 Advanced quant & algorithmic trading

---

## 28.56 — Breakout families

**Level:** 🟡 Intermediate

**What it is:** A **breakout** strategy enters when price leaves a defined area, betting the move will continue. The main families:
1. **Price-channel breakouts:** Donchian/Turtle N-day highs/lows (→ 28.16–28.18).
2. **Volatility breakouts:** open ± k × range (Williams; → 28.33), Keltner/ATR bands (→ 28.20), Bollinger closes outside bands (→ 28.48).
3. **Time-of-day breakouts:** opening-range breakouts (Crabel, ACD; → 28.35, 28.39), Asian-range breakout at the London open (→ 10.15).
4. **Range-contraction breakouts:** NR4/NR7, inside days, squeezes, VCP (→ 28.36, 28.42, 28.25).
5. **Pattern breakouts:** triangles, flags, rectangles, cup-with-handle, head-and-shoulders necklines (→ 25).
6. **Level breakouts:** previous day/week/month highs and lows, round numbers (→ 7.9, 7.8).
7. **Event breakouts:** brackets around scheduled news (→ 28.57).
8. **Box/stage breakouts:** Darvas, Weinstein (→ 28.15, 28.22).

**What it's used for:** Catching the start of trends and expansion moves.

**How to use it (design checklist):**
1. **Define the range objectively** (N bars, a time window, or a volatility threshold).
2. **Entry:** stop order at the level ± a buffer (e.g. 0.1 × ATR) or a close beyond the level (fewer false signals, worse price).
3. **Stop:** inside the range (midpoint) or the opposite side.
4. **Filter:** prior contraction, trend direction, time of day (breakouts during London/NY are more meaningful than in the Asian lull), and no imminent tier-1 news unless that is the strategy.
5. **Worked example:** gold's Asian range 00:00–07:00 UK = $3,618–$3,636. Buy stop **$3,638**, sell stop **$3,616** (buffer $2), stop at the range midpoint **$3,627** (risk $11), target 2R = **$3,660** for a long.

**Why it's good:** Never misses a big move; risk is defined by the range; trend-following evidence supports the slower versions.

**Why it's bad / risks:** Most breakouts fail; gold is notorious for stop runs beyond obvious highs and lows (→ 8.22). Fills on stop orders are worse than the level, especially at opens and on news (→ 11.19).

**Expert notes:** Breakout and failed-breakout (mean-reversion) strategies are mirror images; which one wins depends on regime, timeframe and costs. Slow breakouts (weeks–months) have the best evidence; fast intraday breakouts are cost-sensitive and evidence is weak. Evidence **(B)** for slow channel breakouts, **(C)** for most intraday variants.

**Related:** → 7.27 Breakouts vs false breakouts · → 10.11 Breakout systems · → 28.55 Mean-reversion families · → 30 Trading styles & every market

---

## 28.57 — News straddles & event brackets

**Level:** 🟡 Intermediate

**What it is:** A **news straddle** (in the spot/CFD sense; not the options straddle in → 29) places a **buy stop above** and a **sell stop below** the current price shortly before a scheduled release (US CPI, NFP, FOMC; → 6.7–6.19), usually linked as **OCO** (one-cancels-the-other), betting that the release will produce a big move in one direction.

**What it's used for:** Trading the volatility of scheduled events without forecasting the number.

**How to use it (and the realities):**
1. A few minutes before the release, note price and typical event-move size (from your own data; → 6.29).
2. Place OCO orders at ± X (e.g. ± $10) with a stop for the filled side (e.g. back at the original price) and a target (e.g. 2–3 × X) or a trailing stop.
3. **Worked example (NFP, normally 13:30 UK; → 6.5):** gold $3,600. Buy stop $3,610, sell stop $3,590.
   - Data hits; spread widens from $0.30 to $2–$3; gold jumps. Your buy stop fills at **$3,615** ($5 slippage).
   - Gold then reverses sharply ("whipsaw"); your stop at $3,600 fills at **$3,594**. Loss = $21/oz instead of the planned $10.
   - If OCO is not linked, the sell stop also fills — now you are short at a bad price too.
4. **Alternatives:** (a) **wait** for the first 1–5-minute candle to close and trade its direction (→ 6.33); (b) **fade** the first spike back to the pre-release level (→ 6.34); (c) use **options** to buy volatility, which is priced in advance (→ 29); (d) **stay flat** (→ 6.32).

**Why it's good:** Captures large moves without a directional view; fully mechanical.

**Why it's bad / risks:** Spread widening, slippage, broker execution delays and whipsaws turn a theoretically good idea into a cost drain. Some retail brokers restrict trading or widen spreads heavily around news, and some prop firms ban news trading (→ 33).

**Expert notes:** Professional event traders compete on speed (machine-readable data feeds, co-location); retail orders arrive after the first move. The edge, if any, is in the **post-release** drift (if surprise-follow-through exists; → 6.33), not in the first second. Evidence **(C)** for retail straddles; slippage is the dominant factor.

**Related:** → 6.35 Strategy: straddles & breakout brackets · → 6.30 Volatility & spread widening around releases · → 12.15 Slippage, news spikes & execution risk · → 29 Options trading A–Z

---

## 28.58 — Seasonal methods

**Level:** 🟡 Intermediate

**What it is:** **Seasonal** strategies trade calendar patterns: months of the year, holidays, days of the week, turn of the month, or times of day. Sources include Jeffrey/Yale Hirsch's *Stock Trader's Almanac*, Moore Research Center (commodity seasonal trades), Larry Williams (trading day of the month; → 28.33) and academic calendar-anomaly studies.
- **Gold-specific seasonal ideas:**
  - **Autumn effect:** Dirk Baur ("The autumn effect of gold", *Research in International Business and Finance*, 2013) found September and November were the only months with significantly positive gold returns in his 1980s–2010 monthly data. He suggested links to Indian festival and wedding demand and to hedging ahead of autumn stock-market weakness. A later replication (Potrykus & Augustynowicz, 2024, on 1998–2015 data) could not confirm calendar effects for gold.
  - **Demand calendar:** Indian festivals (Akshaya Tritiya, Dhanteras/Diwali) and wedding season; Chinese New Year buying in January–February (→ 5.24).
  - **Flow calendar:** month-end and quarter-end rebalancing, futures roll periods and options expiry (→ 8.10–8.12).

**What it's used for:** Timing entries or tilting exposure using recurring demand/flow patterns.

**How to use it (honestly):**
1. **Write the hypothesis first** with a reason (e.g. "Indian pre-Diwali buying supports prices in October"), then test it (→ 11.2).
2. **Count your tests:** if you test 12 months, one will look "significant" at 5–10% by chance. Adjust (e.g. Bonferroni: require p < 0.05 ÷ 12 ≈ 0.004) (→ 11.11).
3. **Check stability:** split the sample (e.g. 1975–2000 vs 2001–2025); a real effect should appear in both.
4. **Mechanical example:** "Long gold from the first trading day of September to the last trading day of November; flat otherwise." Measure returns vs buy-and-hold and vs random 3-month windows.
5. Use seasonals as a **tilt** (slightly larger size, or a filter), not a standalone system.

**Why it's good:** Some seasonal flows (festival demand, month-end rebalancing, futures rolls) have clear physical or institutional causes.

**Why it's bad / risks:** Calendar effects are the classic data-mining trap; sample sizes are tiny (one observation per year); macro shocks swamp them.

**Expert notes:** The Baur result plus the failed replication is a perfect example of why seasonal claims need out-of-sample confirmation. Evidence **(C)** for monthly gold seasonals; **(B)** for some intraday/flow-related timing patterns (→ 8.7, 8.12).

**Related:** → 10.20 Seasonality: what the evidence really says · → 5.24 Seasonality: festivals, weddings & the calendar · → 11.11 Multiple testing · → 8.12 Month-end, quarter-end & rebalancing flows

---

## 28.59 — Sentiment & contrarian methods

**Level:** 🟡 Intermediate

**What it is:** **Contrarian** methods bet against the crowd at extremes, on the idea that when nearly everyone is bullish, there are few buyers left (Humphrey B. Neill, *The Art of Contrary Thinking*, 1954). Main gauges:
- **Positioning data:** the CFTC **Commitments of Traders** (managed money vs commercials; → 9.2), often turned into a **COT index** (Larry Williams, Stephen Briese).
- **Surveys:** Market Vane Bullish Consensus; the **Daily Sentiment Index** (Jake Bernstein); the **Hulbert Gold Newsletter Sentiment Index** (Mark Hulbert, average recommended gold exposure of gold-timing newsletters); fund-manager surveys (→ 9.28).
- **Retail broker positioning:** e.g. the share of a broker's clients long vs short (IG Client Sentiment and similar; → 9.27).
- **Options:** put/call ratios and skew (→ 9.20, 9.21).
- **Media and attention:** magazine covers, search trends, social-media volume.
- **Flows:** ETF inflows/outflows at extremes (→ 9.11).

**What it's used for:** Identifying crowded trades that are vulnerable to reversal, and avoiding being the last buyer.

**How to use it (mechanical COT index example):**
1. COT index = (current managed-money net position − 3-year minimum) ÷ (3-year maximum − 3-year minimum) × 100.
2. **Worked example:** net long 180,000 contracts; 3-year range 40,000–200,000 → index = (180,000 − 40,000) ÷ 160,000 × 100 = **87.5**.
3. Rule (common): index > 90 = crowded long → no new longs, tighten stops, look for a price-based sell trigger; < 10 = crowded short → look for a buy trigger.
4. **Retail sentiment:** if 75% of a broker's clients are long gold, contrarians lean bearish — but only with a price trigger.
5. Never trade sentiment alone: **extremes can persist for months in strong trends**.

**Why it's good:** Sentiment is independent of price indicators, so it adds information; it helps avoid buying blow-off tops.

**Why it's bad / risks:** "Crowded" can get more crowded; in strong trends, sentiment stays extreme. Survey data are often paid or delayed; COT data are released with a lag (now twice weekly from 16 December 2026; → 9.7 ⏳).

**Expert notes:** Academic evidence on COT signals is mixed (some predictive power at extremes in some markets and periods, little in others; → 9.9). Retail-positioning contrarian signals are popular with brokers, which publish them; independent evidence is limited. Evidence **(B/C)**.

**Related:** → 9.8 COT extremes: building a COT index · → 9.9 What the evidence says about COT signals · → 9.27 Retail sentiment · → 32 Market theory, behaviour & trading wisdom

---

## 28.60 — The Kelly criterion & Ed Thorp

**Level:** 🟠 Advanced

**What it is:** **John L. Kelly Jr.**, a Bell Labs scientist, published "A New Interpretation of Information Rate" (1956), deriving the bet size that **maximises the long-run growth rate** of capital. **Edward O. Thorp**, a mathematician, used it to beat blackjack (*Beat the Dealer*, 1962), then markets (*Beat the Market*, 1967, with Sheen Kassouf, on warrant hedging), ran the hedge fund Princeton Newport Partners, and wrote *A Man for All Markets* (2017).
- **Discrete Kelly (win/lose bets):** f\* = p − (1 − p) ÷ b, where p = win probability and b = win/loss payoff ratio. f\* is the fraction of capital to risk.
- **Continuous Kelly (investments):** optimal leverage ≈ (μ − r) ÷ σ², where μ is the expected return, r the risk-free rate and σ the volatility.
- **Fractional Kelly:** betting a fraction (e.g. ½ or ¼) of f\* gives most of the growth with far less drawdown. Full Kelly produces very large drawdowns (a 50% drawdown is quite likely at some point).

**What it's used for:** Setting the *upper limit* of sensible risk per trade or leverage, given an edge.

**How to use it:**
1. **Discrete example:** a gold system wins 45% of the time with average win 2× average loss: f\* = 0.45 − 0.55 ÷ 2 = 0.45 − 0.275 = **0.175 (17.5% of capital per trade)**. Half-Kelly = 8.75%; quarter-Kelly ≈ 4.4%. Even quarter-Kelly is far above the 0.5–1% many traders use, because the inputs are uncertain.
2. **Continuous example:** if you believed gold's excess return were 3% a year with 16% volatility: leverage = 0.03 ÷ 0.16² = 0.03 ÷ 0.0256 ≈ **1.17×**. If the true excess return were 1%, Kelly falls to 0.39×; if negative, Kelly is short. Small errors in μ cause big errors in size.
3. **Practical rule:** estimate p and b from a large, out-of-sample trade record; shrink them; then use ≤ ¼ Kelly as a ceiling, not a target (→ 12.25).

**Why it's good:** The mathematically correct answer to "how much should I bet with a known edge?"; it shows why over-betting is worse than under-betting (growth falls off sharply above f\*, and betting 2 × f\* gives roughly zero growth).

**Why it's bad / risks:** Real edges are unknown and unstable; using backtest-inflated estimates leads to massive over-betting. Full Kelly's drawdowns are psychologically and practically unbearable for most traders.

**Expert notes:** Thorp used Kelly-type sizing with conservative inputs and heavy hedging; he is a rare figure with an independently documented, long track record. Kelly is the theoretical foundation of anti-martingale sizing (→ 28.51). Evidence **(A)** for the mathematics; applying it depends entirely on knowing your edge.

**Related:** → 12.25 Kelly & fractional Kelly · → 12.23 Risk of ruin · → 28.51 Martingale & anti-martingale · → 31 Advanced quant & algorithmic trading

---

## 28.61 — All Weather, risk parity & the Permanent Portfolio

**Level:** 🟡 Intermediate

**What it is:** Portfolio methods (not trading systems) in which gold often plays a role:
- **All Weather** (Ray Dalio's Bridgewater Associates, launched 1996): balance risk across four economic environments (rising/falling growth × rising/falling inflation) so the portfolio does not depend on any one. A simplified public version, popularised in Tony Robbins's *Money: Master the Game* (2014), is **30% stocks, 40% long-term bonds, 15% intermediate bonds, 7.5% gold, 7.5% commodities** (Bridgewater's actual fund uses leverage and different instruments).
- **Risk parity** (term coined by Edward Qian, PanAgora, 2005): weight assets so each contributes **equal risk**, not equal capital; low-volatility assets (bonds) get more capital, often with leverage.
- **Permanent Portfolio** (Harry Browne, 1980s; *Fail-Safe Investing*, 1999): **25% stocks, 25% long-term government bonds, 25% cash, 25% gold**, rebalanced when any asset drifts outside a band (e.g. 15–35%).
- **Golden Butterfly** (a variant popularised by the Portfolio Charts website): 20% each in total stock market, small-cap value, long-term bonds, short-term bonds and gold.

**What it's used for:** Building a robust long-term portfolio with gold as a crisis/inflation diversifier, then rebalancing.

**How to use it (UK investor example, Permanent Portfolio, £40,000):**
1. £10,000 each into a global (or UK) equity fund, long-dated gilts, cash/short gilts or a money-market fund, and a physically backed gold ETC (→ 3.14), ideally inside an ISA or SIPP (→ 17.14, 17.15).
2. Rebalance once a year, or when any asset leaves the 15–35% band.
3. **Worked rebalance:** gold rises 40% to £14,000 while the others stay at £10,000 → total £44,000; gold = 14,000 ÷ 44,000 = 31.8% (inside the band, no action). If gold instead rises 70% to £17,000 → total £47,000; gold = 36.2% (outside the band) → rebalance to £47,000 ÷ 4 = £11,750 each: sell £5,250 of gold and add £1,750 to each of the other three.
4. **Risk parity sketch:** gold volatility 16%, bonds 8% → for equal risk, bonds get twice gold's capital weight (ignoring correlations).

**Why it's good:** Diversification across economic regimes is the most robust idea in portfolio construction; rebalancing systematically sells high and buys low (→ 10.7).

**Why it's bad / risks:** Lower returns than equity-heavy portfolios in long bull markets. Risk parity relies on bonds diversifying stocks; in **2022**, stocks and bonds fell together and risk-parity strategies had a very bad year. Leverage adds financing risk.

**Expert notes:** Gold's diversification role in multi-asset portfolios is well supported historically (→ 1.22), though its correlations shift by regime and currency (GBP vs USD; → 1.18). Evidence: diversification/rebalancing **(A)** as principles; the specific weights **(B)**; claims that any of these portfolios is "all weather" **(C)**.

**Related:** → 10.7 Portfolio gold allocation & the rebalancing premium · → 1.22 Gold's role in a portfolio · → 17.14 ISAs and gold · → 34 Macro & intermarket trading

---

## 28.62 — DCA, value averaging & the 4% rule

**Level:** 🔵 Beginner

**What it is:**
- **Dollar/pound-cost averaging (DCA/PCA):** invest a fixed amount at regular intervals regardless of price. You automatically buy more units when prices are low; your average cost is the **harmonic mean** of the prices, which is below their simple average.
- **Value averaging** (Michael Edleson, *Value Averaging*, 1991): instead of investing a fixed amount, make the *value* of the holding grow by a fixed amount each period; invest more after falls, less (or sell) after rises.
- **The 4% rule** (William Bengen, *Journal of Financial Planning*, 1994; reinforced by the 1998 "Trinity study"): from US historical data, a retiree withdrawing **4% of the starting portfolio** in year one, then increasing the amount with inflation, would not have run out of money over any 30-year period with a balanced stock/bond portfolio. In his 2025 book *A Richer Retirement*, Bengen raised his historical "SAFEMAX" to about **4.7%** for a more diversified portfolio ⏳.

**What it's used for:** Building (DCA, value averaging) and drawing down (4% rule) long-term holdings, including gold, without timing.

**How to use it (gold in GBP):**
1. **PCA example:** £300 a month into a gold ETC at £2,500, £3,000, £2,000 per oz → 0.12 + 0.10 + 0.15 = **0.37 oz** for £900 → average **£2,432.43/oz** (vs a simple average price of £2,500).
2. **Value averaging example:** target value +£300 a month. Month 1: invest £300 at £2,500 → 0.12 oz. Month 2 (price £3,000): holding worth £360, target £600 → invest **£240** → +0.08 oz (0.20 total). Month 3 (price £2,000): holding worth £400, target £900 → invest **£500** → +0.25 oz (0.45 total). Total £1,040 ÷ 0.45 = **£2,311.11/oz**, lower than PCA but with variable (and potentially large) contributions.
3. **4% rule example:** £200,000 portfolio → year-1 withdrawal **£8,000**; with 3% inflation, year 2 = **£8,240**, regardless of market moves.

**Why it's good:** Removes timing decisions and emotion; PCA suits monthly salaries; value averaging adds a disciplined contrarian tilt.

**Why it's bad / risks:** With a lump sum available, investing it all at once has historically beaten DCA most of the time because markets rise on average (Vanguard's own 2012 research found lump sum ahead in about two-thirds of historical periods); DCA reduces regret rather than raising expected return. Value averaging can demand large contributions after big falls. The 4% rule is based mostly on US history; studies of other countries (e.g. Wade Pfau, 2010) found lower safe rates in many of them, and it ignores fees and taxes.

**Expert notes:** Gold has no yield, so a gold-only portfolio cannot fund withdrawals from income; it relies on price gains. In retirement portfolios, a modest gold allocation is sometimes argued to help in 1970s-style inflation, but evidence is mixed. Evidence: PCA's lower average cost **(A)** (arithmetic fact); DCA beating lump sum **(D)** as a general claim; 4% rule **(B)** as a US-history guideline.

**Related:** → 10.5 Pound-cost averaging (DCA in GBP) · → 10.4 Buy-and-hold gold · → 17.15 SIPPs, pensions & gold · → 28.61 All Weather & the Permanent Portfolio

---

## 28.63 — Dual momentum & tactical asset allocation

**Level:** 🟡 Intermediate

**What it is:** Rules that switch between asset classes using momentum:
- **Dual momentum** (Gary Antonacci, *Dual Momentum Investing*, 2014): combines **relative momentum** (pick the asset with the best recent return) with **absolute momentum** (only hold it if its return beats cash; otherwise hold bonds/cash). His **Global Equities Momentum (GEM)** model: each month, compare the 12-month total returns of US stocks and non-US stocks; choose the stronger; if its 12-month return is below that of T-bills, hold aggregate bonds instead.
- **Faber's GTAA / Ivy Portfolio** (Mebane Faber, 2007; *The Ivy Portfolio*, 2009, with Eric Richardson): equal-weight several asset classes (US stocks, foreign stocks, bonds, REITs, commodities) and hold each only when above its 10-month SMA (→ 28.21).
- **Variants** add gold as a candidate asset, rank by blended 1-, 3-, 6-, 12-month momentum, or hold the top 2–3 assets.

**What it's used for:** Reducing drawdowns in long bear markets while capturing most of bull markets; deciding monthly whether to hold gold.

**How to use it (a gold-inclusive dual-momentum example):**
1. Candidates: global equities, gold (in GBP for a UK investor), long gilts; safe asset: cash/short gilts.
2. At month-end, compute 12-month total returns: equities +6%, gold −18%, gilts +2%, cash +4.5%.
3. **Relative momentum:** the best is equities (+6%). **Absolute momentum:** +6% > cash +4.5% → hold equities.
4. If all risky assets returned less than cash, hold cash.
5. In this example, gold's −18% (consistent with its 2026 slide) keeps it out; during 2024–2025 the same rule would have held gold for long stretches.

**Why it's good:** Simple, monthly, low-cost; momentum across asset classes has broad evidence (→ 10.12); absolute momentum avoids holding assets in deep bear markets.

**Why it's bad / risks:** Monthly checks react slowly to crashes; whipsaws in sideways markets; results after publication have been weaker than in the authors' backtests, and parameter choice (12 vs 10 months) matters more than advertised.

**Expert notes:** These are applied versions of time-series and cross-sectional momentum (→ 28.54). Test in GBP terms and include taxes and platform costs if trading outside an ISA/SIPP (→ 17.14). Evidence **(B)**.

**Related:** → 28.21 MA crossover systems (10-month rule) · → 10.12 Cross-sectional momentum across commodities · → 28.54 CTA-style trend following · → 10.26 Trading gold in pounds

---

## 28.64 — Famous gold-specific approaches I: ratio & valuation methods

**Level:** 🟡 Intermediate

**What it is:** Long-horizon methods that judge whether gold is cheap or expensive relative to something else:
- **Gold/silver ratio switching:** hold silver when the ratio (gold price ÷ silver price) is high (silver "cheap", e.g. above 80) and switch into gold when it is low (e.g. below 50), aiming to grow the number of ounces held (→ 14.6).
- **Dow/gold ratio:** the Dow Jones Industrial Average ÷ the gold price, i.e. how many ounces "buy the Dow". It was about **1** at the January 1980 gold peak and above **40** around 1999. Low values have coincided with gold's big tops; high values with gold's big bottoms.
- **Gold/oil ratio** (barrels of oil per ounce of gold; → 14.26) and **gold vs S&P 500** ratios.
- **"The Golden Constant"** (Roy Jastram, *The Golden Constant*, 1977): over centuries of English and US data, gold roughly kept its purchasing power in the very long run, while wandering far from it for decades at a time.
- **Real (inflation-adjusted) gold price:** Erb & Harvey ("The Golden Dilemma", *Financial Analysts Journal*, 2013) found that when the real price of gold was high, subsequent 10-year real returns tended to be low — the "golden dilemma" for buyers at high real prices.
- **Monetary coverage ratios ("shadow gold price"):** e.g. the gold price at which the US's reported official gold (about 261.5 million troy ounces) would cover the monetary base; used by some long-term bulls as a "fair value" ceiling.

**What it's used for:** Strategic tilts (how much gold to hold) and long-term relative-value trades, not short-term timing.

**How to use it:**
1. **Dow/gold example (illustrative):** Dow 45,000, gold $3,600 → ratio **12.5**. Some long-term investors scale gold exposure up as the ratio rises (gold cheaper vs stocks) and down as it falls towards single digits.
2. **Real price example:** deflate gold by CPI; compare with its long-run average; a reading far above average suggests lower expected 10-year real returns, not a short-term sell signal.
3. **Ratio switching example:** with a ratio of 90, swap 1 oz gold for 90 oz silver; if the ratio falls to 60 and you swap back, 90 oz silver → 1.5 oz gold (50% more ounces, ignoring costs). If the ratio rises to 120 instead, you are 25% down in gold terms (90 ÷ 120 = 0.75 oz).

**Why it's good:** Grounded in long histories; useful for deciding the size of a strategic gold position and avoiding buying at extreme valuations.

**Why it's bad / risks:** Ratios can stay extreme for a decade or more; thresholds are chosen with hindsight from a handful of cycles; costs and taxes of switching (VAT on silver for physical buyers in the UK; → 17.6) can eat the gains.

**Expert notes:** These are valuation tools with very few independent observations (two or three big gold cycles in the modern floating era since 1971). Erb & Harvey's work is the most rigorous and is cautious, not bullish. Evidence **(B/C)** for long-horizon valuation signals; **(C)** for specific switching thresholds.

**Related:** → 14.5 The gold/silver ratio: history · → 14.6 Trading the gold/silver ratio · → 14.26 Oil & the gold/oil ratio · → 15.8 The 1970s bull market & 1980 peak

---

## 28.65 — Famous gold-specific approaches II: macro, flow & sentiment rules

**Level:** 🟠 Advanced

**What it is:** The most widely followed gold-specific rules of thumb used by macro traders and analysts:
1. **Real-yield model:** gold moves inversely to US real interest rates (10-year TIPS yield; → 5.4). Rule: be long gold when real yields are falling (or below a threshold), cautious when they are rising. The relationship was strong for roughly 2006–2021 and **broke down from 2022**, when gold rose despite high real yields, largely due to central-bank buying (→ 5.5). In 2026, rising rate expectations again coincided with gold's slide (→ 15.23).
2. **Dollar rule:** weaker dollar (DXY) = stronger gold (→ 5.7); a gold rally confirmed in GBP, EUR and JPY is more convincing than one in USD alone (→ 14.21).
3. **Fed-cycle rules:** gold tends to do well around the end of hiking cycles and early in easing cycles; regime-dependent and based on few cycles (→ 5.10).
4. **Central-bank and ETF flow momentum:** rising official purchases (→ 9.13) and persistent ETF inflows (→ 9.11) as a trend confirmation; ETF outflows as warning.
5. **COT managed-money extremes:** crowded speculative length as a contrarian warning (→ 28.59, 9.8).
6. **Miners as a leading indicator:** the gold miners/gold ratio (e.g. GDX ÷ GLD or the HUI ÷ gold) is often watched for leadership: miners outperforming gold is read as healthy risk appetite for the sector; underperformance as a warning (→ 14.15).
7. **Gold Miners Bullish Percent Index** (the share of gold-mining stocks on P&F buy signals; → 28.47): very high readings as overbought, very low as oversold.
8. **Physical premiums:** a rising Shanghai premium or Indian premium (vs a discount) as a sign of strong physical demand (→ 9.24, 9.25).

**What it's used for:** Building a directional *bias* for gold from its known drivers, then using technical rules (→ 28.16–28.21) for entries and exits.

**How to use it (a simple, testable bias model):**
1. Score each driver weekly: real yields falling (+1) / rising (−1); DXY below/above its 13-week MA (+1/−1); ETF holdings rising/falling over 4 weeks (+1/−1); COT index < 20 (+1), > 80 (−1), otherwise 0.
2. Total score from −4 to +4. Trade gold long only when the score ≥ +2 **and** price is above its 50-day MA; short (or flat) when ≤ −2 and price below the 50-day MA.
3. **Worked example:** real yields rising (−1), DXY above its MA (−1), ETF holdings falling (−1), COT index 45 (0) → score **−3**; gold below its 50-day MA → short bias or flat, consistent with the late-2026 regime.
4. Test the model honestly: one rule set, fixed in advance, with out-of-sample evaluation (→ 11.13).

**Why it's good:** Grounds trades in the reasons gold moves; combining independent signals reduces reliance on any single broken relationship.

**Why it's bad / risks:** Driver relationships change across regimes (the 2022 real-yield break is the textbook case). Many inputs are released with lags. Combining many signals invites overfitting.

**Expert notes:** Professional macro traders treat these as **conditional** relationships ("in this regime, X matters most") and rebuild their view as regimes shift (→ 5.32). The real-yield link has been the best-documented historically, but its breakdown shows that no gold "law" is permanent. Evidence: real-yield and dollar links **(B)** historically with regime breaks; flow and miners-leadership rules **(C)**; physical premiums **(C)** as timing tools.

**Related:** → 5.5 The post-2022 breakdown of the real-rate model · → 5.33 Building a simple driver dashboard · → 9.29 Combining flow data into a dashboard · → 34 Macro & intermarket trading

---
