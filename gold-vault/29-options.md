# 29 — Options Trading A–Z

> Everything a trader can meet in options, from "what is a call?" to volatility surfaces, second-order greeks, dealer gamma and running a premium-selling book. Each concept is explained in general first and then applied to gold: COMEX gold options (OG), options on gold ETFs (GLD and others), and the spread-bet and CFD options that UK brokers offer. Every strategy gets mechanical rules, worked gold P&L, and an **evidence rating**: **(A)** strong independent evidence, **(B)** some or mixed evidence, **(C)** widely used but little evidence, **(D)** myth or unfalsifiable. **Unless stated otherwise, worked examples assume** a gold futures price of **$3,700/oz** (gold traded around $3,620–3,700 in mid-December 2026 ⏳), a **flat implied volatility of 28%** (GVZ was about 29–30 in mid-December 2026 ⏳), a **4.1%** interest rate, **Black-76** pricing, and **1 OG contract = 100 oz**. Prices were calculated with these inputs. Real quotes will differ because of skew, bid/ask spreads and changing rates.
> **Not financial advice.** Options let you risk a little to make a lot, or make a little while risking a lot. Most retail option buyers lose their premium, and option sellers who skip strict sizing can lose years of gains in a day (gold fell about 8% close-to-close and as much as 12% intraday on 30 January 2026). Learn on paper first (→ 11.33).

**Contents**
29.1 What an option is · 29.2 Calls & puts: the four basic positions · 29.3 Contract specs & reading an option chain · 29.4 Moneyness: ITM, ATM, OTM · 29.5 Intrinsic & extrinsic value · 29.6 The six price inputs · 29.7 Put-call parity · 29.8 Black-Scholes-Merton · 29.9 Black-76: pricing gold futures options · 29.10 Binomial trees & American exercise · 29.11 Beyond Black-Scholes: other models · 29.12 Implied volatility, IV rank & IV percentile · 29.13 Realised (historical) volatility & its estimators · 29.14 Implied vs realised: the variance risk premium · 29.15 Expected move, probabilities & fat tails · 29.16 Delta · 29.17 Gamma · 29.18 Theta · 29.19 Vega · 29.20 Rho & carry · 29.21 Second-order greeks: vanna, charm, vomma & friends · 29.22 Gamma vs theta, delta hedging & gamma scalping · 29.23 Position greeks, scenario grids & stress tests · 29.24 Smile & skew: risk reversals and butterflies · 29.25 Term structure, event vol & forward vol · 29.26 GVZ, CVOL & gold volatility data · 29.27 Long call · 29.28 Long put · 29.29 Naked short calls & puts · 29.30 Covered call (buy-write) · 29.31 Cash-secured put & the wheel · 29.32 Protective put & collars · 29.33 Vertical spreads: debit & credit · 29.34 Ratio spreads & backspreads · 29.35 Straddles & strangles · 29.36 Butterflies, iron butterflies & broken wings · 29.37 Iron condors · 29.38 Calendars, diagonals & the poor man's covered call · 29.39 Synthetics, risk reversals, conversions & box spreads · 29.40 Jade lizard, seagull & other named structures · 29.41 Exotic & OTC options · 29.42 The strategy selection matrix · 29.43 Choosing strikes & expiries · 29.44 Managing, rolling & adjusting · 29.45 Early exercise, assignment, pin risk & expiry day · 29.46 Selling premium systematically · 29.47 Event trades & IV crush · 29.48 Dealer gamma, positioning & pinning · 29.49 Gold options I: COMEX OG, weeklies & Micro Gold ⏳ · 29.50 Gold options II: GLD, IAU & miner options from the UK ⏳ · 29.51 Gold options III: UK spread-bet & CFD options ⏳ · 29.52 Option margin · 29.53 UK tax on options · 29.54 Worked P&L examples on gold · 29.55 Common blow-ups & how to avoid them

---

## 29.1 — What an option is

**Level:** 🟢 Zero

**What it is:** An **option** is a contract that gives its buyer the **right, but not the obligation**, to buy or sell something at a fixed price, on or before a fixed date. The key words:
- **Underlying**: what the option is on (gold futures, a gold ETF, spot gold at a spread-bet firm).
- **Call**: the right to **buy**. **Put**: the right to **sell**.
- **Strike (exercise price)**: the fixed price in the contract.
- **Expiry (expiration)**: the last day the right exists.
- **Premium**: the price of the option, paid by the buyer (the **holder**, or **long**) to the seller (the **writer**, or **short**).
- **Exercise**: the holder uses the right. **Assignment**: the writer is told they must fulfil it.
- **Multiplier (contract size)**: how much underlying one contract covers. One COMEX gold option (OG) covers one 100-oz gold futures contract.
- **Open interest (OI)**: the number of contracts still open.

The buyer has rights and a loss capped at the premium. The seller has obligations and is paid the premium for taking them on.

**What it's used for:** Betting on direction with a known maximum loss, insuring a holding, earning income by selling insurance, and trading **volatility** (how much the price moves) separately from direction.

**How to use it:**
1. Choose the underlying and whether you want the right to buy (call) or sell (put).
2. Pick a strike and expiry (→ 29.43).
3. Read the premium as **$ per ounce**, then multiply by the contract size.
4. Worked example: with gold futures at $3,700, a 45-day $3,800 call costs about **$101.88/oz**. One OG contract = 100 oz, so you pay **$10,188**. That is your maximum loss. If gold is $4,000 at expiry, the call is worth $200/oz = $20,000, a profit of **$9,812**.

**Why it's good:** Defined risk for buyers. Huge flexibility: options can be combined to profit from up, down, flat, fast or slow markets.

**Why it's bad / risks:** Options **decay** (lose value as time passes). You can be right on direction and still lose if the move is too small, too late, or if volatility falls. Writers can lose many times the premium they collect.

**Expert notes:** Options are about **distributions**, not single price targets. A professional asks "what is the market charging for this range of outcomes, and do I disagree?" rather than "will gold go up?" Options are **zero-sum before costs** between buyer and writer. Section 29.14 explains why, on average, sellers have been paid a premium for bearing risk.

**Related:** → 3.21 Options from zero · → 29.2 Calls & puts · → 29.5 Intrinsic & extrinsic value · → 29.49 COMEX gold options

---

## 29.2 — Calls & puts: the four basic positions

**Level:** 🟢 Zero

**What it is:** Every option strategy is built from four building blocks:

| Position | You… | Profit if gold… | Max profit | Max loss |
|---|---|---|---|---|
| **Long call** | pay premium for right to buy | rises above strike + premium | unlimited | premium |
| **Short call** | receive premium, may have to sell | stays below strike + premium | premium | unlimited |
| **Long put** | pay premium for right to sell | falls below strike − premium | strike − premium | premium |
| **Short put** | receive premium, may have to buy | stays above strike − premium | premium | strike − premium (large) |

Payoff at expiry (per oz): call = **max(F − K, 0)**, put = **max(K − F, 0)**, where F is the underlying price and K the strike. **P&L = payoff − premium paid** (or premium received − payoff for a writer).

**What it's used for:** Drawing a **payoff diagram** (P&L at expiry against the price) for any position, which is the first thing to do before any trade.

**How to use it:**
1. Write down strike, premium and direction.
2. Compute the **break-even**: call = K + premium; put = K − premium.
3. Worked example (30-day $3,700 options, both cost **$118.06**):

| Gold at expiry | Long call P&L | Long put P&L |
|---|---|---|
| $3,500 | −$118.06 | +$81.94 |
| $3,700 | −$118.06 | −$118.06 |
| $3,900 | +$81.94 | −$118.06 |

Per OG contract multiply by 100: e.g. +$8,194 or −$11,806. The short positions are exact mirror images.
4. Mechanical rule for code: `pnl_call = max(F-K,0) - prem`; `pnl_put = max(K-F,0) - prem`; multiply by contracts × multiplier.

**Why it's good:** Four simple shapes explain every strategy in this section (→ 29.27–29.41).

**Why it's bad / risks:** Expiry diagrams hide what happens **before** expiry, when volatility and time change the value (→ 29.16–29.21). Beginners also forget the multiplier: a "$5 loss" on an OG option is $500.

**Expert notes:** At the money, a call and a put on futures with the same strike and expiry cost the same (here $118.06 each). That is put-call parity (→ 29.7). Any combination of calls, puts and the underlying can be described by its expiry payoff plus its greeks today.

**Related:** → 29.1 What an option is · → 29.7 Put-call parity · → 29.27 Long call · → 29.28 Long put

---

## 29.3 — Contract specs & reading an option chain

**Level:** 🔵 Beginner

**What it is:** Before trading any option, know its **specifications**:
- **Exercise style:** **American** (exercise any day up to expiry: COMEX gold options, GLD options), **European** (only at expiry: most index options such as SPX, many OTC options), **Bermudan** (on set dates).
- **Settlement:** **physical** (you receive or deliver the underlying: GLD options deliver 100 shares), **into futures** (an exercised OG call becomes a long gold futures position), or **cash** (spread-bet and CFD options, cash-settled index options).
- **Multiplier and tick:** OG = 100 oz; GLD option = 100 shares (about 9.2 oz of gold ⏳, → 29.50).
- **Expiry cycle:** monthly, weekly, even daily. COMEX gold now has weekly expiries on every weekday (→ 29.49).

An **option chain** is the table of all strikes and expiries, usually calls on the left, puts on the right, with **bid** (best price to sell), **ask** (best price to buy), **last**, **volume**, **open interest**, **implied volatility** and **greeks**.

**What it's used for:** Picking a contract you can actually trade at a fair price, and avoiding surprises at expiry.

**How to use it:**
1. Read the exchange spec page for exercise style, settlement, expiry time and last trading day.
2. Check liquidity with mechanical filters. Example rules: bid/ask spread ≤ 5% of the mid-price; open interest ≥ 100 contracts; at least one trade today.
3. Worked example: a 30-day $3,700 call quoted **117.50 / 118.60**. Mid = 118.05. Spread = 1.10 = 0.93% of mid, which passes. A far $4,300 call quoted 2.00 / 3.00 has a spread equal to 40% of the mid. Buying and selling it would cost a third of its value. Avoid.
4. Always use **limit orders** at or near the mid, and improve slowly.

**Why it's good:** Ten minutes on the spec sheet prevents the most common expensive mistakes (wrong multiplier, unexpected assignment, missing the last trading day).

**Why it's bad / risks:** Displayed "last" prices on illiquid strikes can be hours old. Greeks on broker screens use the broker's model and inputs, which may differ from yours.

**Expert notes:** Liquidity in gold options clusters in the front months, near-the-money strikes and round numbers. Market makers quote wider before big data releases and in the Asian session. Compare bid/ask in **volatility points**, not dollars: a $1 spread on an option with vega $4 is a 0.25-vol-point spread.

**Related:** → 29.49 COMEX gold options · → 29.50 GLD options · → 29.45 Early exercise & assignment · → 8 Sessions, liquidity & microstructure

---

## 29.4 — Moneyness: ITM, ATM, OTM

**Level:** 🔵 Beginner

**What it is:** **Moneyness** describes where the strike sits relative to the underlying price F:
- **In the money (ITM):** exercising now would be worth something. Call: F > K. Put: F < K.
- **At the money (ATM):** K ≈ F.
- **Out of the money (OTM):** exercising now would be worth nothing. Call: F < K. Put: F > K.

Professionals measure moneyness more precisely:
- **Log-moneyness:** ln(K/F).
- **Standardised moneyness:** ln(K/F) ÷ (σ√T), i.e. how many standard deviations away the strike is, where σ is implied volatility and T is time in years.
- **Delta-moneyness:** quoting strikes by delta, e.g. a "25-delta call" (→ 29.16). Gold OTC and FX desks quote this way.

**What it's used for:** Comparing strikes across expiries and volatility regimes. A $200 OTM strike is "far" for a 7-day option and "near" for a 1-year option.

**How to use it:**
1. Compute σ√T for the expiry: 30 days at 28% → 0.28 × √(30/365) = 0.28 × 0.2867 = **0.0803**.
2. Compute ln(K/F) for a $3,900 call with F = $3,700: ln(1.05405) = **0.0526**.
3. Standardised moneyness = 0.0526 ÷ 0.0803 = **0.66 standard deviations** OTM.
4. The same $3,900 strike on a 7-day option: σ√T = 0.28 × √(7/365) = 0.0388 → 1.36 SD OTM. Much less likely to pay out.

**Why it's good:** Standardised moneyness and delta make strikes comparable and are the inputs for systematic rules (e.g. "sell the 20-delta put").

**Why it's bad / risks:** "OTM" options are cheaper per contract, which lures beginners, but each has a lower chance of paying. Cheap is not the same as good value.

**Expert notes:** Deep ITM options behave almost like the underlying (delta near 1) but tie up more capital. Deep OTM options are lottery tickets whose price is mostly volatility and skew. In gold, upside OTM calls often carry a **skew premium** in rallies (→ 29.24).

**Related:** → 29.5 Intrinsic & extrinsic · → 29.16 Delta · → 29.24 Smile & skew · → 29.43 Choosing strikes & expiries

---

## 29.5 — Intrinsic & extrinsic value

**Level:** 🔵 Beginner

**What it is:** An option's premium has two parts:
- **Intrinsic value:** what it would be worth if exercised now. Call = max(F − K, 0); put = max(K − F, 0).
- **Extrinsic (time) value:** everything above intrinsic. It pays for the **chance** the option becomes more valuable before expiry, and depends on time left, volatility and rates.

Premium = intrinsic + extrinsic. OTM and ATM options are **100% extrinsic**. At expiry extrinsic value is zero.

**What it's used for:** Understanding what you are paying for, why options decay (→ 29.18), and when early exercise makes sense (→ 29.45).

**How to use it:**
1. Worked example (30 days, F = $3,700):
   - $3,500 call at **$240.99**: intrinsic $200, extrinsic **$40.99**.
   - $3,700 call at **$118.06**: intrinsic $0, extrinsic $118.06.
   - $3,900 call at **$46.74**: intrinsic $0, extrinsic $46.74.
2. Notice extrinsic value is **largest at the money** and shrinks for deep ITM and deep OTM strikes.
3. If you want pure directional exposure with little decay, ITM options have less extrinsic value to lose. If you are selling time value, ATM options carry the most.

**Why it's good:** It separates the part of the price that is "real" today from the part that is a bet on future movement.

**Why it's bad / risks:** Beginners think a cheap OTM option "only needs a small move". In fact all of its value is extrinsic, which decays to zero if the move does not come quickly enough.

**Expert notes:** A European option on futures can trade slightly **below** intrinsic when deep ITM, because its payoff is discounted (paid at expiry). An American option cannot, because you could exercise at once. For selling strategies, the extrinsic value is your maximum profit. Track it as a % of the strike or of the underlying to compare trades.

**Related:** → 29.4 Moneyness · → 29.18 Theta · → 29.45 Early exercise · → 29.30 Covered call

---

## 29.6 — The six price inputs

**Level:** 🔵 Beginner

**What it is:** An option's price depends on six inputs. All but one are observable:

| Input | Call value if input rises | Put value if input rises |
|---|---|---|
| Underlying price (F or S) | ↑ | ↓ |
| Strike (K) | ↓ | ↑ |
| Time to expiry (T) | ↑ (usually) | ↑ (usually) |
| **Volatility (σ)**, the unobservable one | ↑ | ↑ |
| Interest rate (r) | ↑ on spot/ETF options; slightly ↓ on futures options | ↓ on spot/ETF options; slightly ↓ on futures options |
| Carry / yield (dividends, lease rate, ETF fees) | ↓ | ↑ |

**What it's used for:** Knowing why a premium changed. The greeks (→ 29.16–29.21) measure each sensitivity.

**How to use it:**
1. When a position's P&L surprises you, split it into: price move (delta/gamma), time (theta), volatility (vega), rates (rho).
2. Worked example, 30-day $3,700 call ($118.06, delta 0.51, vega $4.21, theta −$1.95/day): over one day gold rises $20 and IV falls 2 points. Estimated change ≈ 0.51 × 20 − 4.21 × 2 − 1.95 = 10.2 − 8.42 − 1.95 = **−$0.17** (gamma adds about ½ × 0.00134 × 20² ≈ +$0.27, so roughly +$0.10 in total). The call barely moved despite gold rising $20, because the volatility drop and decay offset the gain.
3. For gold specifically, **carry** sits inside the futures price: futures ≈ spot × e^((r − lease rate) × T) (→ 9.17, 9.19). Using futures options with the futures price as input handles carry automatically.

**Why it's good:** It turns "the option did something weird" into a clear breakdown you can learn from.

**Why it's bad / risks:** Volatility is the only input you must estimate, and it is what you are really trading. Small changes in it dominate short-term P&L.

**Expert notes:** For gold, rates and carry matter more than many think on long-dated options. In 2026 the Fed hiked rates (→ 5 What moves the gold price), which widened the futures-over-spot gap. Spread-bet firms may price their options off spot or futures, so check which (→ 29.51).

**Related:** → 29.9 Black-76 · → 29.12 Implied volatility · → 29.20 Rho & carry · → 9.17 The futures curve

---

## 29.7 — Put-call parity

**Level:** 🟡 Intermediate

**What it is:** A no-arbitrage relationship linking European calls and puts with the same strike and expiry:
- **On futures (gold OG, Black-76 world):** C − P = e^(−rT) × (F − K).
- **On a spot asset or ETF:** C − P = S × e^(−qT) − K × e^(−rT), where q is the yield (dividends; for GLD, the 0.40% sponsor fee acts like a small negative carry ⏳).

It means **long call + short put = a synthetic long forward**, and any one of call, put or underlying can be built from the other two.

**What it's used for:** Checking quotes, building synthetics (→ 29.39), spotting mispricing, and understanding why a covered call is the same risk as a short put (→ 29.30).

**How to use it:**
1. Worked example (45 days, F = $3,700): the $3,600 put costs **$98.12**. e^(−0.041 × 45/365) = 0.99496. Parity call = 98.12 + 0.99496 × (3,700 − 3,600) = 98.12 + 99.50 = **$197.62**.
2. If the market offers the $3,600 call at $205, you could (in theory) sell the call, buy the put and buy futures (a **reversal**, → 29.39) to lock in about $7.38 minus costs.
3. ATM on futures: F = K, so C = P (both $144.33 at 45 days).

**Why it's good:** A free sanity check on any chain and the foundation of all synthetic positions.

**Why it's bad / risks:** It holds exactly only for European options. With American options (OG, GLD) it becomes an inequality because of early exercise. "Arbitrage" gaps on a retail screen are usually stale quotes, wide spreads or financing costs, not free money.

**Expert notes:** Market makers quote calls and puts off one volatility surface and hedge with futures, so parity holds tightly in liquid strikes. Persistent deviations in ETF options can reflect **hard-to-borrow** shares or creation/redemption frictions. For GLD during stress, check the ETF's premium/discount to NAV before trading parity.

**Related:** → 29.39 Synthetics & box spreads · → 29.30 Covered call · → 29.9 Black-76 · → 29.45 Early exercise

---

## 29.8 — Black-Scholes-Merton

**Level:** 🟡 Intermediate

**What it is:** The **Black-Scholes-Merton (BSM)** model (Black & Scholes, 1973; Merton, 1973; Scholes and Merton received the 1997 economics Nobel prize, Black having died in 1995) prices a European option on a stock or similar asset by assuming:
- prices follow geometric Brownian motion (log returns are normal) with **constant volatility**;
- you can trade continuously with no costs and borrow/lend at a constant rate;
- no jumps.

Formulas (with yield q):
- d1 = [ln(S/K) + (r − q + σ²/2)T] ÷ (σ√T); d2 = d1 − σ√T
- Call = S e^(−qT) N(d1) − K e^(−rT) N(d2)
- Put = K e^(−rT) N(−d2) − S e^(−qT) N(−d1)

N(·) is the standard normal cumulative distribution.

**What it's used for:** Pricing ETF and stock options (e.g. GLD), computing greeks, and converting prices to **implied volatility** (→ 29.12), the common language of options markets.

**How to use it:**
1. Worked example, GLD (about 0.0917 oz of gold per share, so ≈ $336 with gold at ≈ $3,670 ⏳): S = 336, K = 340, T = 30/365, r = 4.1%, q = 0.4%, σ = 28%.
2. d1 = [ln(336/340) + (0.041 − 0.004 + 0.0392) × 0.0822] ÷ (0.28 × 0.2867) = (−0.01183 + 0.00626) ÷ 0.0803 ≈ **−0.069**; d2 ≈ **−0.150**.
3. Call ≈ **$9.38**, put ≈ **$12.35** per share; × 100 shares = $938 and $1,235 per contract. Delta ≈ 0.47.
4. Check with parity: C − P = 336 e^(−0.00033) − 340 e^(−0.00337) = 335.89 − 338.86 = −2.97 ✓ (9.38 − 12.35 = −2.97).
5. In code, use `scipy.stats.norm.cdf` or a library such as `py_vollib` or QuantLib.

**Why it's good:** Simple, closed-form, and universal. Everyone quotes in BSM implied volatility even when they do not believe the model.

**Why it's bad / risks:** Real returns have **fat tails** and **jumps** (gold fell as much as 12% intraday on 30 January 2026), and volatility changes over time. That is why implied volatility differs by strike (the smile, → 29.24). Using one flat volatility across strikes misprices the wings.

**Expert notes:** Think of BSM as a **translation device** (price ↔ implied vol), not a forecast. Its biggest practical lesson is that an option can be replicated by dynamic delta hedging, so its fair value depends on **future realised volatility**, not on expected direction (→ 29.22).

**Related:** → 29.9 Black-76 · → 29.10 Binomial trees · → 29.11 Other models · → 29.12 Implied volatility

---

## 29.9 — Black-76: pricing gold futures options

**Level:** 🟡 Intermediate

**What it is:** **Black-76** (Fischer Black, "The pricing of commodity contracts", 1976) adapts BSM to options on **futures and forwards**. The futures price already contains carry (interest, storage, lease rates), so there is no separate yield term:
- d1 = [ln(F/K) + σ²T/2] ÷ (σ√T); d2 = d1 − σ√T
- Call = e^(−rT) [F N(d1) − K N(d2)]
- Put = e^(−rT) [K N(−d2) − F N(−d1)]

It is the market-standard model for COMEX gold options (OG) and for OTC gold options quoted against forwards.

**What it's used for:** Pricing OG options, computing their greeks and implied volatility, and checking broker quotes.

**How to use it:**
1. Use the price of the **underlying futures month** the option exercises into (→ 29.49), not spot.
2. Worked example, 30-day ATM: F = K = 3,700, σ = 28%, T = 0.0822. σ√T = 0.0803; d1 = +0.040, d2 = −0.040; N(d1) = 0.516, N(d2) = 0.484.
3. Call = e^(−0.00337) × 3,700 × (0.516 − 0.484) ≈ **$118**/oz (exactly $118.06 with full precision) → **$11,806 per OG contract**. The put is the same price at the money.
4. Quick check with the ATM rule of thumb: premium ≈ 0.4 × F × σ × √T = 0.4 × 3,700 × 0.28 × 0.2867 = **$118.8**. Close.
5. Code: `price = exp(-r*T)*(F*N(d1)-K*N(d2))`. Then invert to get IV (→ 29.12).

**Why it's good:** Simple, handles commodity carry neatly, and matches how the market quotes gold options.

**Why it's bad / risks:** Same assumptions as BSM (lognormal, constant vol, no jumps). It is a European model, while OG options are American, so it slightly underprices deep ITM options (→ 29.10). The early-exercise value is usually small.

**Expert notes:** For futures options with American exercise, desks use **Barone-Adesi & Whaley (1987)** approximations or binomial trees. The ATM rule (0.4 × F × σ√T) comes from 1/√(2π) ≈ 0.399 and is worth memorising for quick mental pricing.

**Related:** → 29.8 Black-Scholes-Merton · → 29.10 Binomial trees · → 29.49 COMEX gold options · → 3.23 Greeks, IV & GVZ

---

## 29.10 — Binomial trees & American exercise

**Level:** 🟠 Advanced

**What it is:** A **binomial tree** (Cox, Ross & Rubinstein, 1979) splits time into steps. At each step the price moves up by a factor u or down by d. You work **backwards** from expiry, valuing the option at each node as the discounted risk-neutral average of the next two nodes. At every node of an **American** option you also check whether exercising now is worth more.

For futures: u = e^(σ√Δt), d = 1/u, risk-neutral up-probability p = (1 − d) ÷ (u − d). For a stock: p = (e^((r−q)Δt) − d) ÷ (u − d).

**What it's used for:** Pricing American options (OG, GLD), seeing exactly when early exercise is optimal, and teaching the logic of risk-neutral pricing.

**How to use it:** Worked example: 3-month ATM $3,700 put on futures, σ = 28%, r = 4.1%, **2 steps** (Δt = 0.125).
1. u = e^(0.28 × √0.125) = **1.10406**, d = **0.90575**, p = (1 − 0.90575) ÷ (1.10406 − 0.90575) = **0.4753**.
2. Futures tree: step 1 = 4,085.02 / 3,351.26; step 2 = 4,510.12 / 3,700.00 / 3,035.40.
3. Put payoffs at expiry: 0 / 0 / **664.60**.
4. Down node at step 1: continue = e^(−0.041 × 0.125) × (0.4753 × 0 + 0.5247 × 664.60) = 0.99489 × 348.72 = **346.94**; exercise now = 3,700 − 3,351.26 = **348.74**. Exercise is better, so the node is worth 348.74.
5. Today: 0.99489 × 0.5247 × 348.74 ≈ **$182.06**.
6. Two steps is crude. With 1,000 steps the American put is **$204.68** vs the European **$204.33** (Black-76: $204.38). The early-exercise premium is small ATM, but for a deep ITM 1-year put (F = 3,000, K = 3,700) it is about **$12** ($801.13 vs $788.86).

**Why it's good:** Handles American exercise and is easy to code (≈ 15 lines of Python). It converges to Black-76 for European options as steps increase.

**Why it's bad / risks:** Slow for real-time use on big books; needs many steps for accuracy; still assumes constant volatility.

**Expert notes:** For options on futures, early exercise of **both deep ITM calls and puts** can be rational because exercising releases the intrinsic value as cash that earns interest. For GLD calls (no dividends) early exercise is almost never optimal. Trinomial trees and finite-difference methods are the professional refinements.

**Related:** → 29.9 Black-76 · → 29.45 Early exercise & assignment · → 29.11 Other models · → 11 Backtesting & quantitative research

---

## 29.11 — Beyond Black-Scholes: other models

**Level:** 🔴 Expert

**What it is:** Models built to fix Black-Scholes' flaws:
- **Bachelier (normal) model** (1900): price changes, not returns, are normal. Used when prices can go negative (oil futures in April 2020) and for interest-rate options.
- **Merton jump-diffusion** (1976): adds random jumps, producing fat tails and steeper short-dated smiles.
- **Local volatility** (Dupire, 1994; Derman & Kani): volatility is a function of price and time, fitted exactly to today's smile.
- **Stochastic volatility**, e.g. **Heston** (1993): volatility follows its own random process, correlated with price (in gold, often positive in rallies, → 29.24).
- **SABR** (Hagan et al., 2002): a stochastic-vol model used to interpolate smiles, popular in rates and FX.
- **Vanna-volga**: an FX-market method that prices options off ATM, 25-delta risk reversal and butterfly quotes. Gold OTC desks quote and often price like FX.
- **Barone-Adesi & Whaley (1987)**: a fast approximation for American options.
- **Monte Carlo simulation**: simulate thousands of price paths; needed for path-dependent exotics (→ 29.41).

**What it's used for:** Pricing the smile consistently, hedging exotic options, and understanding why BSM greeks can mislead.

**How to use it:**
1. Retail traders rarely need these. Use BSM/Black-76 implied volatility per strike (the market's own smile) and you are already using market-implied information.
2. If you build tools, use **QuantLib** (open source) for American, Heston and SABR models rather than coding from scratch.
3. Use Monte Carlo to stress test strategies (→ 11.25): simulate gold with fat-tailed returns (e.g. a Student-t distribution) and see how a short-premium strategy behaves.

**Why it's good:** Better hedges for professionals and more realistic tail risk.

**Why it's bad / risks:** More parameters means more room to overfit. A model that fits today's smile perfectly may hedge badly tomorrow. **Model risk** is a real cause of losses.

**Expert notes:** Each model implies a different **smile dynamic** (how the smile moves when the price moves): "sticky strike" vs "sticky delta" behaviour. That changes your hedge ratio. For gold, practitioners note that vol often rises with price in rallies, which is closer to a positive spot-vol correlation in stochastic-vol terms, unlike equity indexes. Evidence for any one model being "right" is weak (C); each is a tool.

**Related:** → 29.8 Black-Scholes-Merton · → 29.24 Smile & skew · → 29.41 Exotic & OTC options · → 31 Advanced quant & algorithmic trading

---

## 29.12 — Implied volatility, IV rank & IV percentile

**Level:** 🟡 Intermediate

**What it is:** **Implied volatility (IV)** is the volatility number that, put into a pricing model, reproduces an option's market price. It is the market's price for future movement, quoted as an annualised standard deviation in %. Options traders say "IV is 28" instead of quoting dollars, because IV makes options with different strikes, expiries and underlyings comparable.
- **IV rank (IVR)** = (current IV − 52-week low) ÷ (52-week high − 52-week low).
- **IV percentile** = % of days in the past year when IV was **below** today's level.

**What it's used for:** Judging whether options are cheap or expensive versus their own history, choosing between buying and selling structures (→ 29.42), and sizing.

**How to use it:**
1. Solve for IV with Newton's method: σ_new = σ_old − (model price − market price) ÷ vega. Start at 30% and repeat 5–10 times.
2. Worked example: the 30-day ATM call trades at **$125** instead of the $118.06 a 28% vol gives. One step: 28 + (125 − 118.06) ÷ 4.21 = **29.65%**. Full solve: **29.65%** ✓.
3. Always use the **mid-price**, and solve each strike separately (that gives you the smile, → 29.24).
4. IV rank vs percentile, worked on real GVZ data (FRED series GVZCLS ⏳): on 16 December 2026 GVZ was **29.34**. Over the previous 252 trading days its low was 20.18 (16 Dec 2025) and its high 46.02 (29 Jan 2026). IVR = (29.34 − 20.18) ÷ (46.02 − 20.18) = **35%**. But IV was lower than 29.34 on **71%** of those days. One spike makes IVR look "low" while the percentile says "high". Check both.

**Why it's good:** IV is forward-looking and priced with real money. It is the single most important number in options.

**Why it's bad / risks:** "High IV" is not a sell signal by itself. IV is often high **because** big moves are coming (central-bank meetings, crises). IV rank depends on the look-back window and on one-off spikes.

**Expert notes:** Compare IV with **realised** volatility (→ 29.13–29.14), not just with its own past. Most broker platforms show IVR/IV percentile, but definitions differ: check which IV (ATM, 30-day constant-maturity, or a VIX-style index) they use. For gold, GVZ is a convenient public proxy for 30-day ATM-ish IV (→ 29.26). Evidence that "sell when IVR > 50" beats a simple "always sell, small size" rule is thin (C).

**Related:** → 29.13 Realised volatility · → 29.14 Variance risk premium · → 29.26 GVZ & CVOL · → 9.23 Implied volatility & the GVZ

---

## 29.13 — Realised (historical) volatility & its estimators

**Level:** 🟡 Intermediate

**What it is:** **Realised volatility (RV)**, or historical volatility, is how much the price actually moved, measured as the annualised standard deviation of returns. Common estimators:
- **Close-to-close:** σ = stdev(ln(Cₜ/Cₜ₋₁)) × √252.
- **Parkinson (1980):** uses the daily high and low: σ² = mean[(ln(H/L))²] ÷ (4 ln 2). More efficient than closes.
- **Garman-Klass (1980):** uses open, high, low, close: σ² = mean[0.5 (ln H/L)² − (2 ln 2 − 1)(ln C/O)²].
- **Rogers-Satchell** and **Yang-Zhang (2000):** handle drift and overnight gaps; Yang-Zhang is the usual choice for markets with gaps.
- **EWMA:** σ²ₜ = λσ²ₜ₋₁ + (1 − λ) r²ₜ₋₁, with λ = 0.94 (the RiskMetrics daily choice). Recent days count more.
- **GARCH(1,1)** (Bollerslev, 1986): a statistical model in which volatility mean-reverts to a long-run level.

**What it's used for:** Comparing what options charge (IV) with what the market delivers (RV), position sizing (→ 12.12), and forecasting.

**How to use it:**
1. Download daily OHLC for gold futures (→ 18.6). Compute log returns.
2. Close-to-close example: daily standard deviation 1.6% → 1.6% × √252 = **25.4%** annualised.
3. Parkinson example: one day with high $3,760 and low $3,680: ln(3,760/3,680) = 0.02151; squared = 0.000463; ÷ 2.7726 = 0.000167; daily σ = 1.29% → annualised ≈ **20.5%** (average many days, not one).
4. Use several windows (10, 20, 60 days). Compare each with IV of a similar horizon.

**Why it's good:** Objective and easy to compute. Range-based estimators need fewer days for the same accuracy.

**Why it's bad / risks:** Backward-looking. Window choice changes the answer a lot. Gold trades almost 24 hours and gaps over weekends, so close-to-close on "daily" bars depends on which close you use (→ 11.6).

**Expert notes:** Use **252** trading days for annualising returns from trading days, and **365** with calendar-day option time. Mixing them causes errors of about 20% (√(365/252) ≈ 1.20). Volatility **clusters** (big days follow big days) and **mean-reverts**, which is one of the best-documented facts in finance (A). That is why GARCH and EWMA forecast better than a long simple average.

**Related:** → 29.12 Implied volatility · → 29.14 Variance risk premium · → 12.11 ATR-based stops and sizing · → 12.12 Volatility targeting

---

## 29.14 — Implied vs realised: the variance risk premium

**Level:** 🟠 Advanced

**What it is:** The **variance risk premium (VRP)** is the average gap between implied volatility (what options charge) and the realised volatility that follows. If IV is usually above later RV, option **sellers** are paid, on average, for bearing the risk of sudden moves, and option **buyers** pay for insurance.

**What it's used for:** It is the main economic reason premium-selling strategies (→ 29.46) can have positive expected returns, and the main reason buying options as a habit tends to lose.

**How to use it:**
1. Measure it yourself: each day record 30-day IV (e.g. GVZ) and, 30 days later, the realised volatility over those 30 days. VRP = IV − later RV.
2. Use an **ex-ante proxy** for trading: IV today − RV over the last 20–30 days. A big positive gap suggests options are rich.
3. Remember that the average hides the tail: most months the seller wins a little; occasionally the buyer wins a lot.

**Why it's good:** It is one of the better-documented "risk premia" in markets.

**Why it's bad / risks:** It is compensation for **crash risk**, not free money. Selling volatility has strongly negative skew: many small wins, rare huge losses (→ 29.55).

**Expert notes — the evidence:**
- **Equity indexes (A):** Carr & Wu (2009, *Review of Financial Studies*) found variance risk premia strongly negative for buyers in major US stock indexes. Coval & Shumway (2001, *Journal of Finance*) found zero-beta ATM S&P 500 straddles lost about **3% per week** on average in their sample (the authors' own data).
- **Commodities (B):** Prokopczuk, Symeonidis & Wese Simen (2017, *Journal of Banking & Finance*) built synthetic variance swaps for 21 commodity markets, including gold. They found realised variance below implied variance in 18 of 21 markets, negative and mostly significant payoffs for variance buyers, and an annualised Sharpe ratio of about 0.4 for an equal-weighted portfolio of short commodity variance swaps (the authors' own data). In their tables gold's implied variance exceeded realised on average, with a smaller gap than in energy markets. I have not checked whether gold's result alone was statistically significant.
- **Gold specifically (B−):** gold has historically shown spikes in IV during rallies as well as crashes. The 2026 cycle (GVZ from about 20 to 46 in six weeks) shows how quickly a "rich" premium can be overwhelmed by realised moves.
- **Retail option buying (B):** de Silva, Smith & So ("Losing is Optional", published in *Review of Finance*) found that US retail traders concentrated option buying before high-volatility earnings announcements and lost money on average because they overpaid relative to realised volatility.

**Related:** → 29.46 Selling premium systematically · → 29.22 Gamma scalping · → 29.55 Common blow-ups · → 22 Edges: who makes money

---

## 29.15 — Expected move, probabilities & fat tails

**Level:** 🟡 Intermediate

**What it is:** Option prices imply a **distribution** of future prices. Quick tools:
- **1-standard-deviation expected move** ≈ F × IV × √T.
- **ATM straddle price** ≈ 0.8 × expected move (because √(2/π) ≈ 0.798). Traders often read the straddle as "the market's priced move".
- **Probability of finishing ITM** (risk-neutral) = N(d2) for a call, N(−d2) for a put. **Delta** is a rough proxy.
- **Probability of touching** a strike before expiry ≈ **2 × probability of finishing beyond it** (for a driftless random walk).

**What it's used for:** Placing strikes, setting realistic targets, sizing, and judging whether a trade idea needs a move bigger than the market expects.

**How to use it:**
1. Worked example, 30 days: expected move = 3,700 × 0.28 × √(30/365) = 3,700 × 0.28 × 0.2867 = **±$297**. The ATM straddle costs 2 × 118.06 = **$236** ≈ 0.795 × 297 ✓.
2. Probability the 30-day $3,900 call finishes ITM = N(d2) = **24%** (its delta is 0.27). Probability gold **touches** $3,900 at some point in 30 days ≈ 2 × 24% ≈ **48%**.
3. Daily move: 3,700 × 0.28 ÷ √252 = **$65** per trading day (or $54 per calendar day, using √365).
4. If your idea needs gold at $4,100 in 30 days, that is (ln(4,100/3,700)) ÷ 0.0803 = 1.28 standard deviations. The market prices that at roughly a 1-in-10 chance. Ask why you know better.

**Why it's good:** It turns option prices into plain-English odds.

**Why it's bad / risks:** These are **risk-neutral** probabilities, not real-world forecasts: they include risk premia. Real returns have fat tails. On 30 January 2026 gold fell about 8% close-to-close. Against the GVZ of 46 the day before, that was about 2.8 daily standard deviations. Against the GVZ of about 33 three days earlier, it was nearly 4. Under a normal distribution a 4-sigma day should happen about once in 60 years.

**Expert notes:** The smile (→ 29.24) corrects much of the fat-tail problem: using each strike's own IV gives a better implied distribution than a flat IV. You can recover the full risk-neutral density from a strip of option prices (Breeden & Litzenberger, 1978) by taking the second derivative of call prices with respect to strike.

**Related:** → 29.12 Implied volatility · → 29.16 Delta · → 29.24 Smile & skew · → 12.33 Tail-risk events in gold

---

## 29.16 — Delta

**Level:** 🔵 Beginner

**What it is:** **Delta (Δ)** is how much the option's price changes for a $1 move in the underlying.
- Calls: 0 to +1. Puts: 0 to −1. ATM ≈ ±0.5.
- **Hedge ratio:** how much underlying offsets the option's directional risk.
- **Equivalent exposure:** delta × contracts × multiplier = "ounces of gold" you are effectively long or short.
- **Rough probability** of finishing ITM (more precisely N(d2) for calls; delta is slightly higher).

**What it's used for:** Knowing your real directional exposure, sizing options against futures or spot positions, and choosing strikes by delta.

**How to use it:**
1. Worked example: long **2 OG 45-day $3,900 calls**, delta 0.312 each. Exposure = 2 × 100 × 0.312 = **62.4 oz** long. If gold rises $10, the position gains ≈ 62.4 × 10 = **$624**.
2. To be **delta-neutral**, sell 62.4 oz of gold. With 10-oz Micro Gold futures (MGC), short 6 contracts (60 oz) leaves 2.4 oz long.
3. Delta changes as price moves (gamma, → 29.17), as time passes (charm) and as IV changes (vanna, → 29.21). Re-check it daily.
4. Futures-option deltas in Black-76 include a small discount factor: an ATM 30-day call has delta 0.514, not exactly 0.5.

**Why it's good:** One number tells you how much gold you really hold. It lets you compare an options position with a spot, CFD or futures position.

**Why it's bad / risks:** Delta is a **local** measure: it is only accurate for small moves. A short OTM option with delta 0.15 can become delta 0.9 after a gap.

**Expert notes:** Professionals choose strikes by delta (e.g. "the 25-delta put") because it standardises across expiries and vol regimes. **Dollar delta** = delta × multiplier × price (62.4 oz × $3,700 = $230,880 of gold exposure here) lets you add options to a portfolio's notional exposure and risk limits (→ 12.13).

**Related:** → 29.17 Gamma · → 29.21 Second-order greeks · → 29.22 Delta hedging · → 29.43 Choosing strikes

---

## 29.17 — Gamma

**Level:** 🟡 Intermediate

**What it is:** **Gamma (Γ)** is how much delta changes for a $1 move in the underlying. Long options (calls or puts) have **positive gamma**: your delta grows in the direction the market moves, which helps you. Short options have **negative gamma**: the market moving against you makes your exposure larger, which hurts you.

Gamma is highest **at the money** and **close to expiry**.

**What it's used for:** Measuring how unstable your delta is, the cost of hedging, and the risk of a short options position in a fast market.

**How to use it:**
1. 30-day ATM option: Γ = **0.00134** per $1. A $100 move changes delta by 0.134 (from 0.51 to about 0.65 for the call).
2. Per OG contract: 100 × 0.00134 = 0.134 oz of delta per $1 move.
3. P&L from gamma ≈ ½ × Γ × (ΔF)². A $100 move: ½ × 0.00134 × 100² = **$6.70/oz** extra profit for a long option (an extra loss for a short one), on top of the delta P&L.
4. How gamma rises toward expiry (ATM): 90 days 0.00077 → 30 days 0.00134 → 7 days 0.00278 → 1 day **0.00736**.

**Why it's good:** Long gamma gives convexity: gains accelerate and losses slow down.

**Why it's bad / risks:** You pay for gamma with theta (→ 29.22). Short gamma near expiry (selling weeklies or 0DTE) means a $30–50 gold move can swing a position from max profit to a large loss within minutes.

**Expert notes:** Dealer gamma positioning can dampen or amplify moves (→ 29.48). In risk reports, **dollar gamma** is usually shown as the gamma P&L from a 1% move: ½ × Γ × (1% × F)². For the 30-day ATM option a 1% move is $37, so ½ × 0.00134 × 37² ≈ **$0.92/oz** (≈ $92 per OG contract). Short-dated gold options bought before high-impact data are expensive precisely because their gamma is large.

**Related:** → 29.16 Delta · → 29.18 Theta · → 29.22 Gamma scalping · → 29.48 Dealer gamma

---

## 29.18 — Theta

**Level:** 🔵 Beginner

**What it is:** **Theta (Θ)** is how much an option's value falls per day as time passes, with everything else unchanged. Long options have negative theta (time costs you). Short options have positive theta (time pays you). Extrinsic value decays roughly with the **square root of time**, so decay speeds up near expiry for ATM options.

**What it's used for:** Knowing the daily cost of holding an option, and the daily income from selling one.

**How to use it:**
1. ATM theta per oz (F = 3,700, IV 28%): 90 days **−$1.10/day**; 30 days **−$1.95**; 7 days **−$4.08**; 1 day **−$10.81**. Per OG contract multiply by 100: the 30-day ATM call costs **$195 a day**.
2. √T rule: the 30-day ATM option is worth $118; with 7 days left (same IV and price) it is worth ≈ 118 × √(7/30) = **$57** (model: $57.19).
3. Buyers: plan for theta. If your thesis needs three weeks, a 30-day option loses about half its value even if gold doesn't move.
4. Sellers: theta is the "rent" you collect for carrying gamma risk.

**Why it's good:** Predictable. Sellers can see their expected daily income.

**Why it's bad / risks:** "Theta gang" thinking ignores that theta is just the price of gamma. A short option earns $1.95/day but can lose $100+ in an hour.

**Expert notes:** Models using **calendar days** decay options over weekends, but market makers lower IV on Fridays to anticipate this. Selling on Friday to "collect weekend theta" is mostly already priced (C/D). Gold trades nearly 24 hours, five days a week, and has weekend gap risk (→ 4.22). Event days carry extra variance that decays all at once after the event (→ 29.25, 29.47).

**Related:** → 29.5 Intrinsic & extrinsic · → 29.17 Gamma · → 29.22 Gamma vs theta · → 29.46 Selling premium

---

## 29.19 — Vega

**Level:** 🟡 Intermediate

**What it is:** **Vega** is how much an option's price changes for a 1-percentage-point change in implied volatility. Long options have positive vega; short options negative. Vega is largest ATM and grows with time to expiry (roughly ∝ √T).

**What it's used for:** Measuring your exposure to IV changes, which often dominate P&L around events and crises.

**How to use it:**
1. ATM vega per oz: 30 days **$4.21**; 45 days $5.15; 90 days $7.24; 180 days **$10.11** per vol point.
2. **IV crush** example: you hold one 30-day ATM OG call. IV falls from 28% to 24% after a data release: −4 × 4.21 = **−$16.84/oz = −$1,684** per contract, even if gold doesn't move.
3. **Vol spike** example: you are short one 180-day ATM straddle (vega 2 × 10.11 = 20.22/oz). IV jumps 10 points (GVZ rose about 13 points between 27 and 29 January 2026): loss ≈ 20.22 × 10 × 100 = **$20,220**.
4. Add vega across positions to see your net volatility bet. Long-dated options are the main vega instruments; short-dated ones are gamma instruments.

**Why it's good:** It isolates the volatility bet from the direction bet.

**Why it's bad / risks:** Vega is not additive across expiries in practice: short-dated IV moves much more than long-dated IV. A "vega-neutral" calendar can still lose when the front month spikes (→ 29.38).

**Expert notes:** Professionals use **weighted vega** (scaling each expiry's vega by how much its IV usually moves, often ∝ 1/√T). Gold's **spot-vol behaviour** differs from equities: IV often rises in sharp rallies as well as sell-offs. On 28–29 January 2026, GVZ jumped to its 2026 high of 46.02 around the record price, before the crash (FRED data ⏳).

**Related:** → 29.12 Implied volatility · → 29.21 Vomma · → 29.25 Term structure · → 29.47 Event trades & IV crush

---

## 29.20 — Rho & carry

**Level:** 🟠 Advanced

**What it is:** **Rho** is the change in option value for a 1-percentage-point change in interest rates.
- **Options on futures (Black-76):** rates only affect discounting, so rho ≈ −T × option price for both calls and puts (small and negative).
- **Options on spot or an ETF (BSM):** higher rates raise the forward price, so call rho is positive and put rho negative.

**Carry** is the broader idea: the cost or benefit of holding the underlying (interest, storage, lease rates, ETF fees, dividends). For gold, carry sits inside the futures price: F ≈ spot × e^((r − lease rate) × T) (→ 9.17, 9.19).

**What it's used for:** Long-dated options, LEAPS (long-term equity anticipation securities, i.e. options a year or more out), interest-rate regime changes, and understanding why futures options and spot-based options react differently to a Fed move.

**How to use it:**
1. Futures example: 90-day ATM OG call $203: rho ≈ −0.2466 × 203 ÷ 100 = **−$0.50 per 1-point rate rise**. Tiny.
2. GLD example (BSM, 30-day $340 call): rho = K × T × e^(−rT) × N(d2) ÷ 100 ≈ 340 × 0.0822 × 0.997 × 0.440 ÷ 100 ≈ **$0.12 per share per point**.
3. The bigger rate effect on gold options is **indirect**: rate changes move the gold price (→ 5.4) and the futures curve.

**Why it's good:** Mostly ignorable for short-dated retail trades, which simplifies life.

**Why it's bad / risks:** On long-dated positions and box spreads (→ 29.39) rates matter. Comparing a futures option with a spread-bet option priced off spot can show a different "fair" price purely from carry.

**Expert notes:** In 2026, Fed hikes to 4.00–4.25% (→ 5 What moves the gold price) raised the cost of carrying gold, widening futures contango. A long call on gold futures already prices that carry. A spread-bet "undated" option based on spot must embed it somehow. Ask your provider how.

**Related:** → 29.6 The six price inputs · → 29.9 Black-76 · → 9.17 The futures curve · → 9.19 Lease rates

---

## 29.21 — Second-order greeks: vanna, charm, vomma & friends

**Level:** 🔴 Expert

**What it is:** Greeks of the greeks:
- **Vanna** = ∂delta/∂vol (equivalently ∂vega/∂price). How your delta changes when IV moves.
- **Charm** (delta decay) = ∂delta/∂time. How delta drifts as days pass.
- **Vomma (volga)** = ∂vega/∂vol. How vega changes when IV moves; it makes OTM options gain more than vega predicts in a vol spike.
- Others: **speed** (∂gamma/∂price), **colour** (∂gamma/∂time), **zomma** (∂gamma/∂vol), **veta** (∂vega/∂time), **ultima** (∂vomma/∂vol).

**What it's used for:** Hedging books precisely, understanding dealer flows into expiry (charm and vanna flows), and pricing smile risk (vanna-volga, → 29.11).

**How to use it:** Worked example: 45-day $3,900 call (F = 3,700, IV 28%), delta 0.312, vega $4.58.
1. **Vanna** ≈ +0.0074 per vol point. If IV rises from 28% to 35%, delta rises to about **0.355** with no price move. An OTM call becomes more "long gold" in a vol spike.
2. **Charm** ≈ −0.0023 per day. After 15 days with no change, delta drifts to **0.268**. A hedge set today will be too big in two weeks.
3. **Vomma** ≈ +0.047 per vol point. At 35% IV, vega rises from 4.58 to about **4.82**. The option gains more from a big vol spike than plain vega says.
4. For a book: if dealers are short OTM puts and IV falls, vanna makes those puts' deltas shrink, so dealers buy back hedges. This is one proposed mechanism for "vanna rallies" in equity indexes (C).

**Why it's good:** Explains P&L that first-order greeks miss, especially in big moves and near expiry.

**Why it's bad / risks:** Model-dependent: values change with the smile model. Overkill for small retail positions.

**Expert notes:** Charm and vanna flows are widely discussed for US equity indexes around monthly expiry. Rigorous evidence is mixed and mostly from practitioners (C). For gold, public data on who holds which options is too incomplete to estimate these flows reliably (→ 29.48). For your own positions, a scenario grid (→ 29.23) captures all higher-order effects without naming them.

**Related:** → 29.16 Delta · → 29.19 Vega · → 29.23 Scenario grids · → 29.48 Dealer gamma

---

## 29.22 — Gamma vs theta, delta hedging & gamma scalping

**Level:** 🔴 Expert

**What it is:** For a **delta-hedged** option, the daily P&L is approximately:

P&L ≈ ½ × Γ × (ΔF)² + Θ × Δt ≈ ½ × Γ × F² × (σ²_realised − σ²_implied) × Δt

In words: a hedged long option makes money if the market moves more than the implied volatility charged, and loses if it moves less. **Gamma scalping** means holding long options and repeatedly re-hedging delta: you sell into rallies and buy dips, locking in gains from movement to pay for theta. Short-option holders do the reverse.

**What it's used for:** Trading volatility without a directional view; understanding why IV versus future RV is what matters (→ 29.14).

**How to use it:**
1. Long one 30-day ATM straddle: Γ = 2 × 0.00134 = 0.00268; Θ = 2 × −1.95 = −$3.90/oz/day.
2. Break-even daily move: ½ × 0.00268 × ΔF² = 3.90 → ΔF = √(2 × 3.90 ÷ 0.00268) = **$53.9**. That matches F × IV ÷ √365 = **$54.2**. The market charges you for $54 calendar-day moves.
3. If realised vol turns out to be 35% vs 28% implied: daily P&L ≈ ½ × 0.00268 × 3,700² × (0.35² − 0.28²) ÷ 365 ≈ **$2.22/oz/day ≈ $222 per OG straddle per day** (while gamma stays about the same).
4. Mechanical hedging rules (pick one and test): (a) re-hedge at fixed times (e.g. London close daily); (b) re-hedge when net delta exceeds a band (e.g. ±10 oz); (c) re-hedge when price moves a set amount (e.g. ±0.5 × daily expected move).

**Why it's good:** It is how professionals trade options: separate the vol bet from direction.

**Why it's bad / risks:** Transaction costs and spreads on every hedge. **Path dependency**: the same realised vol can give different P&L depending on where moves happen relative to the strike. Retail costs (CFD spreads) can eat the edge.

**Expert notes:** Using Micro Gold futures (MGC, 10 oz) or 1-ounce futures (1OZ) as the hedge tool gives fine granularity (→ 3.17). Hedging more often reduces variance of P&L but raises costs. There is a long academic literature on optimal hedging bands with costs (e.g. Whalley & Wilmott, 1997). Evidence: the P&L identity is mathematics (A). Whether you can profit depends on forecasting RV better than IV, which is hard (B/C).

**Related:** → 29.14 Variance risk premium · → 29.17 Gamma · → 29.18 Theta · → 29.46 Selling premium systematically

---

## 29.23 — Position greeks, scenario grids & stress tests

**Level:** 🟠 Advanced

**What it is:** **Position greeks** are each leg's greek × quantity × multiplier, added up. A **scenario grid** (or risk matrix) revalues the whole position under combinations of price and volatility changes instead of relying on greeks. **Stress tests** apply historical or hypothetical shocks.

**What it's used for:** Seeing the true risk of multi-leg positions, setting limits, and avoiding "my greeks looked fine" blow-ups.

**How to use it:**
1. Sum greeks: e.g. long 2 × $3,900 calls (Δ 0.312) + short 1 × $3,500 put (Δ −0.268 → +0.268 for a short) = (0.624 + 0.268) × 100 = **+89.2 oz** delta.
2. Build a grid: price −12%, −5%, 0, +5%, +12% × IV +0, +10, +20 points. Reprice every leg (Black-76) for each cell.
3. Worked grid: **short 1 OG 45-day strangle** (sell $3,450 put + $3,950 call, credit $105.56 = **$10,556**), revalued one day later:

| IV change | −12% | −5% | 0% | +5% | +12% |
|---|---|---|---|---|---|
| +0 pts | −$14,560 | −$1,911 | +$252 | −$3,442 | −$16,987 |
| +10 pts | −$19,797 | −$9,668 | −$8,267 | −$11,695 | −$23,519 |
| +20 pts | −$26,189 | −$18,177 | −$17,429 | −$20,701 | −$31,231 |

4. Set limits from the grid, e.g. "worst cell must not exceed 5% of account equity". This position would need an account of over $600,000 under that rule.
5. Add historical stresses: 30 January 2026 (gold −8% close-to-close, about −12% intraday), April 2013 (→ 15.16), March 2020 (→ 15.18).

**Why it's good:** Captures gamma, vanna and vomma effects automatically. It answers the only question that matters: "what do I lose if…".

**Why it's bad / risks:** Grids only test what you put in them. Skew changes and liquidity gaps (you can't close at model prices) are often left out.

**Expert notes:** Exchanges' SPAN margin (→ 29.52) is itself a scenario grid (price and vol moves). For GLD options, convert to gold ounces (1 contract ≈ 9.2 oz ⏳) before adding to futures positions. Professional desks add skew shifts, term-structure twists and "sticky delta" vs "sticky strike" assumptions.

**Related:** → 29.52 Option margin · → 12.33 Tail-risk events in gold · → 12.35 A complete risk plan template · → 29.55 Common blow-ups

---

## 29.24 — Smile & skew: risk reversals and butterflies

**Level:** 🟠 Advanced

**What it is:** Under Black-Scholes every strike would have the same IV. In reality IV plotted against strike forms a **smile** (both wings higher) or **skew** (one side higher). Standard quotes (FX and gold OTC style):
- **ATM vol:** IV at the money (often the delta-neutral straddle strike).
- **25-delta risk reversal (RR)** = IV(25Δ call) − IV(25Δ put). Positive = **call skew**; negative = **put skew**.
- **25-delta butterfly (BF)** = ½ × [IV(25Δ call) + IV(25Δ put)] − ATM IV. It measures how curved the smile is (tail pricing).

**What it's used for:** Seeing which side the market fears or wants, choosing which options to buy or sell, and pricing structures correctly instead of with one flat IV.

**How to use it:**
1. Example quote: ATM 28.0, 25Δ call 30.0, 25Δ put 27.0 → RR = **+3.0** (call skew), BF = ½ × (30 + 27) − 28 = **+0.5**.
2. Implication: OTM gold calls are relatively expensive. If bullish, a call **spread** (buy the nearer call, sell the pricier upside call) recovers some of that skew premium (→ 29.33).
3. Watch how RR changes: rising call skew while price rises = aggressive upside buying (crowding risk); falling call skew in a rally = tiring demand (→ 9.21).
4. In your own pricing, use each strike's IV (the market smile), not one number.

**Why it's good:** Skew is priced with real money and reveals directional fear or greed (→ 9.21).

**Why it's bad / risks:** Retail traders rarely see clean skew data. Skew can stay extreme for weeks. A "cheap" wing can be cheap for a reason.

**Expert notes:** Equity indexes almost always have put skew (crash fear). **Gold is different**: it is a crisis hedge, so skew often flips to call skew in strong rallies and in geopolitical scares, and back to put skew in liquidations. Smile dynamics matter for hedging: under **sticky strike** each strike keeps its IV as price moves; under **sticky delta** the smile moves with the price. Evidence that skew alone predicts gold returns is thin (C).

**Related:** → 9.21 Skew & risk reversals · → 29.11 Other models · → 29.33 Vertical spreads · → 29.39 Risk reversals

---

## 29.25 — Term structure, event vol & forward vol

**Level:** 🟠 Advanced

**What it is:**
- **Term structure:** ATM IV across expiries. **Contango** (upward slope) is normal in calm markets; **inversion** (front IV above back IV) signals stress or a near-term event.
- **Event vol:** extra variance the market prices for a specific day (FOMC, CPI, payrolls).
- **Forward vol:** the IV implied between two expiries: σ²_fwd = (σ₂²T₂ − σ₁²T₁) ÷ (T₂ − T₁). It works because **variance adds over time**.

**What it's used for:** Choosing which expiry to buy or sell, pricing calendars (→ 29.38), and extracting the market's expected move for an event (→ 29.47).

**How to use it:**
1. Forward vol example: 30-day IV 28%, 60-day IV 26%. σ²_fwd = (0.26² × 60 − 0.28² × 30) ÷ 30 = (4.056 − 2.352) ÷ 30 = 0.0568 → **23.8%** for days 30–60. The market expects calmer conditions after the first month.
2. Event vol example: a 5-day weekly option spanning FOMC trades at 25% IV; normal days are priced at 22%. Event-day variance = (0.25² × 5 − 0.22² × 4) ÷ 365 = (0.3125 − 0.1936) ÷ 365 = 0.000326 → event-day σ = **1.8% ≈ $67** at $3,700, vs about $43 for a normal day (22% ÷ √365 × 3,700).
3. Compare the implied event move with gold's actual moves on past FOMC days (keep your own table, → 6.29). Sell event vol only if past moves were consistently smaller, buy only if larger.

**Why it's good:** Separates "the market expects a big day" from "the market expects a volatile month".

**Why it's bad / risks:** Event vol estimates depend on your choice of "normal" vol. Unscheduled shocks (→ 6.28) aren't in any calendar.

**Expert notes:** GVZ (a 30-day measure) spiked into the 40s in late January and late March 2026 (FRED data ⏳). Spikes like that usually come with an inverted term structure; check CME's data for the actual curve on those dates. Inversions usually normalise, which is why calendars bought during inversions can profit, but they can also deepen. Weekly gold options on every weekday (→ 29.49) let you isolate single events precisely.

**Related:** → 29.38 Calendars & diagonals · → 29.47 Event trades & IV crush · → 6.29 How gold reacts: the time frames · → 29.26 GVZ & CVOL

---

## 29.26 — GVZ, CVOL & gold volatility data

**Level:** 🟡 Intermediate

**What it is:**
- **GVZ** (Cboe Gold ETF Volatility Index): a 30-day implied volatility index calculated with the VIX method from **GLD options**. Free daily history on Cboe and on **FRED (series GVZCLS)** from June 2008.
- **CME CVOL** indices: CME Group's 30-day implied volatility indices for its futures options, including gold, along with skew and up/down variance measures ⏳.
- **CME QuikStrike**: free (with registration) tools for COMEX options OI, volume and vol surfaces ⏳.
- Broker platforms (IBKR, etc.) show IV per strike, IV rank and term structure.

**What it's used for:** Regime detection, sizing (→ 12.12), deciding whether to be a net buyer or seller of options, and research.

**How to use it:**
1. GVZ history (calculated from FRED data, as of 16 December 2026 ⏳): median since 2008 **17.5**; all-time low **8.88** (29 May 2019); all-time high **64.53** (10 October 2008). Yearly averages: about 12 in 2017–2019; 21.5 in 2020; 15–19 in 2021–2025; **28.2 in 2026**, with a 2026 high of **46.02** on 29 January and readings of about 45 in late March. In mid-December 2026 it was about **29–30**.
2. Convert to a daily move: GVZ 29.34 ÷ √252 = 1.85% → about **$68/day** at $3,670.
3. Build a simple regime rule: GVZ < 15 "quiet", 15–25 "normal", > 25 "stressed". Many traders halve position size in the stressed regime (→ 12.12).
4. Compare GVZ with 20-day realised vol of gold (→ 29.13) to track the VRP.

**Why it's good:** Free, long history, objective.

**Why it's bad / risks:** GVZ reflects GLD options in US hours, not COMEX options or London OTC. It is a 30-day measure, so it underweights 1–2-day event risk. A GVZ "regime" says nothing about direction.

**Expert notes:** Gold vol regimes have shifted structurally: 2017–2019 was historically quiet, while 2025–2026 behaved like a high-volatility risk asset (→ 15.23). Strategies tested only on calm years will mislead (→ 11.26 Regime analysis).

**Related:** → 9.23 Implied volatility & the GVZ · → 3.23 Greeks, IV & GVZ · → 18 Tools, data & APIs · → 29.12 Implied volatility

---

## 29.27 — Long call

**Level:** 🔵 Beginner

**What it is:** Buying a call: you pay a premium for the right to buy gold at the strike. Profit if gold rises above strike + premium before or at expiry. Maximum loss = premium. Greeks: +delta, +gamma, −theta, +vega.

**What it's used for:** A bullish bet with capped risk, or replacing a futures or CFD long so a gap down can't cost more than the premium.

**How to use it:**
1. Mechanical rules (example, to test): buy only when (a) your trend or driver signal is bullish (→ 10.8, 5); (b) expiry ≥ 2× your expected holding period; (c) delta 0.40–0.70 (avoid lottery tickets); (d) IV percentile < 50; (e) premium ≤ 1% of account per trade. Exit at +100% of premium, at −50% of premium, or when the thesis breaks.
2. Worked example: buy one 45-day **$3,900 OG call at $69.47** = **$6,947**. Break-even at expiry **$3,969.47**.
   - Gold $4,100 at expiry: value $200 → profit **$13,053**.
   - Gold ≤ $3,900: lose **$6,947**.
   - Gold flat for a week: theta ≈ −$1.42/day → about −$1,000 per contract.
3. Greeks at entry: delta 0.31 (≈ 31 oz of gold), vega $4.58/oz per vol point.

**Why it's good:** Limited, known risk; no margin calls; big upside if gold moves fast. Useful around events and when you can't watch stops.

**Why it's bad / risks:** You need direction **and** timing **and** size of move. Theta and falling IV work against you. Gold calls often carry **call skew** in rallies, so you may be paying up for upside exactly when everyone wants it (→ 29.24).

**Expert notes:** Evidence (B): across equity index studies, long OTM options have had strongly negative average returns, consistent with a VRP (→ 29.14). Long calls make sense when you have a reason to expect a **bigger** move than the market is pricing, or when capped risk is worth paying for (e.g. holding through FOMC). An ITM call (delta 0.7+) is a lower-decay substitute for a futures position. Consider a call spread when skew is steep (→ 29.33).

**Related:** → 29.33 Vertical spreads · → 29.43 Choosing strikes & expiries · → 29.14 Variance risk premium · → 10 Trading strategies (gold)

---

## 29.28 — Long put

**Level:** 🔵 Beginner

**What it is:** Buying a put: the right to sell at the strike. Profit if gold falls below strike − premium. Maximum loss = premium. Greeks: −delta, +gamma, −theta, +vega.

**What it's used for:** A bearish bet with capped risk, or **insurance** on a gold holding (→ 29.32).

**How to use it:**
1. Worked example: buy one 30-day **$3,500 put at $41.66** = **$4,166**. Break-even **$3,458.34**.
   - Gold $3,300 at expiry: value $200 → profit **$15,834**.
   - Gold ≥ $3,500: lose **$4,166**.
2. Mechanical bearish rule (example, to test): buy puts only when price is below its 200-day average **and** real yields/dollar drivers are bearish (→ 5), expiry 45–90 days, delta −0.30 to −0.50, exit at +100% / −50%.
3. Sizing: total premium at risk ≤ 1–2% of account (→ 12.4).

**Why it's good:** Profits from crashes, which in gold can be very fast (April 2013, 30 January 2026). No unlimited loss as with a short CFD.

**Why it's bad / risks:** Gold has had a long-term upward drift and strong central-bank buying in 2022–2025 (→ 5), so persistent put buying has been a losing habit. Puts lose value if gold drifts sideways.

**Expert notes:** Unlike equity indexes, gold puts are **not always** the expensive side. In strong rallies, call skew can make puts relatively cheap (→ 29.24), which makes rally-phase put protection better value than in equities. After a crash, put skew can become very steep. Then a put spread or put backspread (→ 29.34) is better than an outright put. Evidence (B): insurance has negative average returns, but it can raise long-run growth if it lets you hold a position you'd otherwise be shaken out of.

**Related:** → 29.32 Protective put & collars · → 29.34 Backspreads · → 15.16 The April 2013 crash · → 15.23 2026 crash

---

## 29.29 — Naked short calls & puts

**Level:** 🟠 Advanced

**What it is:** Selling an option without owning an offsetting position ("naked" or "uncovered"). You collect the premium and hope it expires worthless.
- **Short put:** max profit = premium; max loss = strike − premium (large).
- **Short call:** max profit = premium; max loss **unlimited**.
Greeks: short gamma, positive theta, short vega.

**What it's used for:** Harvesting the variance risk premium (→ 29.14); being paid to buy gold lower (short put) or to cap a view (short call).

**How to use it:**
1. Worked example: sell one 45-day **$3,500 put at $62.76** → collect **$6,276**. Break-even **$3,437.24**.
   - Gold ≥ $3,500 at expiry: keep $6,276.
   - Gold $3,200: loss = (300 − 62.76) × 100 = **−$23,724** (3.8× the premium).
2. Short call: sell a 45-day **$3,900 call at $69.47**. If gold reaches $4,300 (it rose by more than $1,000 in January 2026, → 15.23): loss = (400 − 69.47) × 100 = **−$33,053**.
3. Mandatory rules if you do this at all: size by the stress grid (→ 29.23), not by margin; stop-loss at 2–3× premium received or when the short strike's delta passes 0.50; never sell into known events without pricing them (→ 29.47).

**Why it's good:** High win rate, positive expected value in many markets (B), and time works for you.

**Why it's bad / risks:** Negative skew: small steady wins, rare huge losses. Gaps jump through stops. Margin can rise when you are already losing (→ 29.52). Many brokers only allow naked selling at the highest permission level, and many UK retail clients won't be approved.

**Expert notes:** Professional sellers usually prefer **defined-risk** structures (credit spreads, iron condors, → 29.33, 29.37) or hedge tails with cheap far-OTM options. Most famous options blow-ups were naked or near-naked short premium (→ 29.55). Gold's both-sided tail risk (spikes up and crashes down) makes naked short **calls** particularly dangerous in crisis rallies.

**Related:** → 29.46 Selling premium systematically · → 29.23 Scenario grids · → 29.52 Option margin · → 29.55 Common blow-ups

---

## 29.30 — Covered call (buy-write)

**Level:** 🔵 Beginner

**What it is:** Owning the underlying and selling a call against it. You trade away upside above the strike for premium income now. By put-call parity, a covered call has the **same payoff as a short put** at the same strike (→ 29.7).

**What it's used for:** Generating income on a gold holding (GLD shares, a futures long, or via a spread bet), or selling at a target price you'd be happy with anyway.

**How to use it:**
1. Worked example: long 1 GC future at $3,700, sell one 30-day **$3,900 call at $46.74** (+$4,674).
   - Max profit (gold ≥ $3,900): (200 + 46.74) × 100 = **$24,674**.
   - Break-even: **$3,653.26**. Below that you lose almost like holding gold, cushioned by only $46.74.
   - Gold $4,300 at expiry: you still make only $24,674, versus $60,000 for an unhedged future.
2. Mechanical rule (example): each month sell the 30-day call with delta 0.20–0.30; if it goes ITM, either let it be exercised or roll up and out for a net credit (→ 29.44).
3. ETF version: own 100 GLD shares and sell one GLD call (UK retail access to GLD itself is restricted, → 29.50).

**Why it's good:** Simple, income-generating, lower volatility than holding outright.

**Why it's bad / risks:** Caps upside in exactly the explosive rallies that gold is famous for (gold rose about 65% in 2025). You keep almost all of the downside. Taxable events every time options are written or closed (→ 29.53).

**Expert notes:** Evidence (B): Whaley (2002) found the Cboe S&P 500 BuyWrite Index (BXM) delivered returns similar to the S&P 500 with about two-thirds of the volatility over 1988–2001 (the author's own data). Israelov & Nielsen ("Covered Calls Uncovered", *Financial Analysts Journal*, 2015) showed a covered call is really **long equity + short volatility + a hidden short-momentum timing bet**, and that the short-vol part is what earns the premium. In gold, call skew in rallies means the calls you sell are rich, which helps, but rallies are where you give up the most.

**Related:** → 29.31 Cash-secured put & the wheel · → 29.7 Put-call parity · → 10.22 Covered calls & selling puts · → 29.44 Rolling

---

## 29.31 — Cash-secured put & the wheel

**Level:** 🔵 Beginner

**What it is:** Selling a put while holding enough cash to buy the underlying if assigned. It is a way to be **paid to place a limit buy order**. **The wheel** is a cycle: sell cash-secured puts → if assigned, own the underlying → sell covered calls → if called away, start again.

**What it's used for:** Building a long gold position at a lower effective price, with income while waiting.

**How to use it:**
1. Worked example (futures): sell one 30-day **$3,500 put at $41.66**. Effective purchase price if assigned = 3,500 − 41.66 = **$3,458.34**, about 6.5% below today's $3,700. "Cash-secured" for a 100-oz futures assignment means holding about **$350,000** so the resulting position is unleveraged.
2. Smaller ETF version: sell one GLD put and hold cash for 100 shares (about $32,000–34,000 at late-2026 prices ⏳). UK access to GLD is restricted (→ 29.50).
3. If gold stays above $3,500: keep $4,166, repeat. If assigned: switch to covered calls (→ 29.30) above your cost basis.
4. Mechanical rule (example): sell the 30–45-day put with delta 0.20–0.30 when your long-term view is bullish; never sell puts at strikes where you would not actually want to own gold.

**Why it's good:** Turns patience into income. Risk is no worse than buying gold outright at the strike (and slightly better, by the premium).

**Why it's bad / risks:** You miss the rally if gold rips higher without you. In a crash you are assigned at a price far above market. The wheel can leave you holding a falling asset and selling calls below your cost.

**Expert notes:** Evidence (B): the Cboe S&P 500 PutWrite Index (PUT) has a long history of returns similar to the index with lower volatility in studies commissioned or published by Cboe (the authors' own data). The edge is the VRP, not a magic system. The wheel's results depend mostly on the underlying's direction. Using futures options, an assignment gives you a **leveraged** futures position unless you hold the cash, so be honest about the real exposure.

**Related:** → 29.30 Covered call · → 29.29 Naked short puts · → 29.46 Selling premium · → 10.5 Pound-cost averaging

---

## 29.32 — Protective put & collars

**Level:** 🔵 Beginner

**What it is:**
- **Protective (married) put:** own the underlying + buy a put. It sets a floor, like insurance.
- **Collar:** own the underlying + buy a put + sell a call. The call premium pays for the put, so you get a floor and a cap.
- **Zero-cost collar:** strikes chosen so the call premium equals the put premium.

**What it's used for:** Protecting gold holdings through risky periods (elections, FOMC cycles, after a parabolic run) without selling, and corporate hedging (miners and jewellers use collars).

**How to use it:**
1. Protective put: hold 100 oz (long GC at $3,700, $370,000 notional), buy a 90-day **$3,500 put at $114.06** ($11,406 = 3.1% of value). Max loss = (200 + 114.06) × 100 = **$31,406**, however far gold falls.
2. Collar (45 days): buy the **$3,500 put ($62.76)**, sell the **$3,900 call ($69.47)** → net credit **$6.71/oz** ($671). Range: floor $3,500, cap $3,900. Max loss (200 − 6.71) × 100 = **$19,329**; max gain (200 + 6.71) × 100 = **$20,671**.
3. Zero-cost: with the $3,500 put at $62.76, the call strike with the same premium is about **$3,925** (between the $3,900 at $69.47 and the $3,950 at $56.63).
4. Mechanical rule (example): collar a core holding when price is > 25% above its 200-day average (a parabolic phase, → 15.32), remove when back within 10%.

**Why it's good:** Lets long-term holders survive crashes like January 2026 without selling. Collars can be nearly free.

**Why it's bad / risks:** Puts cost money every period, which drags long-run returns. Collars cap the upside: in a 2025-style rally you'd be called away repeatedly. Rolling hedges adds costs and taxable events.

**Expert notes:** Evidence (B): constant put protection has historically cost more than it saved in equity indexes (negative VRP for buyers). Hedging **selectively** (after big run-ups or before known risks) is more defensible but harder to test fairly. In gold, check skew before choosing: in call-skew regimes collars are cheaper (you sell the rich call).

**Related:** → 29.28 Long put · → 12.30 Hedging · → 29.40 Seagulls · → 15.23 2026 crash

---

## 29.33 — Vertical spreads: debit & credit

**Level:** 🟡 Intermediate

**What it is:** Buying one option and selling another of the **same type and expiry** at a different strike. Four kinds:
- **Bull call spread** (debit): buy lower call, sell higher call.
- **Bear put spread** (debit): buy higher put, sell lower put.
- **Bull put spread** (credit): sell higher put, buy lower put.
- **Bear call spread** (credit): sell lower call, buy higher call.
Max profit and loss are both capped. A debit spread and the matching credit spread on the other option type have the same payoff (parity).

**What it's used for:** Directional trades that cost less than outright options, reduce vega and theta exposure, and exploit skew (sell the expensive strike).

**How to use it (45-day examples):**
1. **Bull call $3,700/$3,900:** 144.33 − 69.47 = **$74.86 debit** ($7,486). Max profit 200 − 74.86 = **$125.14** ($12,514) at ≥ $3,900. Break-even **$3,774.86**.
2. **Bear put $3,700/$3,500:** 144.33 − 62.76 = **$81.57 debit**. Max profit **$118.43**. Break-even **$3,618.43**.
3. **Bull put $3,500/$3,400:** 62.76 − 37.44 = **$25.32 credit**. Max loss 100 − 25.32 = **$74.68**. Break-even **$3,474.68**.
4. **Bear call $3,900/$4,000:** 69.47 − 45.77 = **$23.70 credit**. Max loss **$76.30**. Break-even **$3,923.70**.
5. Mechanical rule (example): debit spreads when IV percentile < 50, buy ~0.50 delta and sell ~0.25 delta; credit spreads when IV percentile > 50, sell ~0.25–0.30 delta, width 2–3% of price; close at 50–75% of max profit.

**Why it's good:** Defined risk, cheaper, less sensitive to IV and time than single options. Well suited to gold's call skew (selling the rich upside call in a bull call spread).

**Why it's bad / risks:** Capped upside. Two bid/ask spreads to pay. Credit spreads risk more than they make (e.g. $74.68 to make $25.32), so win rate must stay high. Early assignment of the short leg is possible with American options (→ 29.45).

**Expert notes:** Evidence (C) for any specific spread rule. The underlying economics are the same as for the single legs: debit spreads are net long vol (mildly), credit spreads net short vol. A spread's value only approaches its maximum close to expiry, so "taking profit at 50%" often means waiting.

**Related:** → 29.24 Smile & skew · → 29.37 Iron condors · → 29.44 Managing & rolling · → 29.42 Strategy matrix

---

## 29.34 — Ratio spreads & backspreads

**Level:** 🟠 Advanced

**What it is:** Unequal numbers of long and short options of the same type and expiry.
- **Ratio spread (front spread):** buy 1 nearer strike, sell 2 (or more) further strikes. Cheap or a credit; best profit at the short strike; **unlimited risk** beyond it.
- **Backspread:** sell 1 nearer strike, buy 2 further strikes. Small debit or credit; profits from a **big** move; worst result at the long strike.

**What it's used for:** Ratio spreads: a moderate move expected, with high IV to sell. Backspreads: cheap tail bets (crash or spike) that cost little if wrong.

**How to use it (45 days):**
1. **1×2 call ratio $3,700/$3,900:** buy 1 $3,700 call (144.33), sell 2 $3,900 calls (2 × 69.47 = 138.94) → **$5.39 debit**. Max profit at $3,900: 200 − 5.39 = **$194.61** ($19,461). Above $3,900 the extra short call loses: upside break-even **$4,094.61**; beyond that losses are unlimited.
2. **1×2 call backspread** (the reverse): **$5.39 credit**. Worst case at $3,900: −**$194.61**. Profits above $4,094.61, and keeps $5.39 if gold falls below $3,700.
3. **Put ratio $3,700/$3,500:** buy 1 $3,700 put (144.33), sell 2 $3,500 puts (125.52) → $18.81 debit; max profit $181.19 at $3,500; lower break-even **$3,318.81**.
4. **Put backspread** (reverse): $18.81 credit; worst −$181.19 at $3,500; profits below $3,318.81. A cheap crash hedge.

**Why it's good:** Lets you express "moderate move, then stop" or "small chance of a huge move" very cheaply.

**Why it's bad / risks:** Ratio spreads carry naked short options: a gap through the short strikes is dangerous. Backspreads lose most in the "dead zone" around the long strike, which is where markets often end up.

**Expert notes:** Gold's two-sided tails make **call backspreads** (crisis spike) and **put backspreads** (liquidation crash) natural tail structures, especially when skew makes the far strikes relatively cheap. Evidence (C): no robust evidence that any ratio structure has an edge by itself. Their value is in shaping risk.

**Related:** → 29.33 Vertical spreads · → 29.24 Smile & skew · → 29.46 Selling premium · → 12.33 Tail-risk events in gold

---

## 29.35 — Straddles & strangles

**Level:** 🟡 Intermediate

**What it is:**
- **Long straddle:** buy a call and a put at the **same** strike (usually ATM). Profits from a big move either way.
- **Long strangle:** buy an OTM call and an OTM put. Cheaper, but needs a bigger move.
- **Short straddle / short strangle:** sell them. Profits if gold stays in a range. Unlimited or large risk.
Greeks: long versions are long gamma, long vega, short theta; short versions the opposite.

**What it's used for:** Trading **volatility** rather than direction: before events, breakouts from tight ranges, or selling vol when it is rich.

**How to use it (30 days):**
1. **Long ATM straddle:** 2 × 118.06 = **$236.12** ($23,612). Break-evens **$3,463.88** and **$3,936.12** (±6.4%).
2. **Long $3,500/$3,900 strangle:** 41.66 + 46.74 = **$88.40** ($8,840). Break-evens **$3,411.60** and **$3,988.40** (about ±7.8%).
3. Before buying, compare the straddle price with **realised** moves (→ 29.15): if gold's typical 30-day move has been ±$250 and the straddle costs $236, there is little edge.
4. Short strangles: see the stress grid in 29.23 before even considering one.
5. Mechanical rule (example): long straddles only when IV percentile < 20 and 20-day RV is rising; short strangles only with defined-risk wings (iron condor, → 29.37).

**Why it's good:** Direction-free. Long straddles profit from shocks; short ones profit from calm.

**Why it's bad / risks:** Long straddles lose steadily in quiet markets and after events (IV crush, → 29.47). Short straddles can lose many months of income in a day.

**Expert notes:** Evidence (A for equity index options): Coval & Shumway (2001) found long ATM S&P 500 straddles lost about 3% per week on average (the authors' sample). The mirror image is that short straddles earned that premium along with severe crash exposure. For gold, VRP evidence is weaker (B, → 29.14), and gold's vol spikes in both directions. Delta-hedged straddles are the cleanest way to trade realised vs implied (→ 29.22).

**Related:** → 29.22 Gamma scalping · → 29.47 Event trades & IV crush · → 10.23 Straddles, strangles & selling volatility · → 6.35 Straddles & breakout brackets

---

## 29.36 — Butterflies, iron butterflies & broken wings

**Level:** 🟠 Advanced

**What it is:**
- **Long call butterfly:** buy 1 lower call, sell 2 middle calls, buy 1 higher call (equal spacing). Cheap; max profit if gold finishes at the middle strike.
- **Iron butterfly:** sell an ATM straddle and buy an OTM put and an OTM call as wings. A credit; same shape.
- **Broken-wing butterfly (BWB):** unequal wings, so one side carries no risk (often entered for a credit) and the other carries a capped loss.

**What it's used for:** Pinpoint targets ("gold will be near $3,700 at expiry"), cheap low-vol bets, and expiry pinning plays (→ 29.48).

**How to use it (45 days):**
1. **Long call fly $3,600/$3,700/$3,800:** 197.62 − 2 × 144.33 + 101.88 = **$10.84 debit** ($1,084). Max profit at $3,700: 100 − 10.84 = **$89.16** ($8,916). Break-evens **$3,610.84** and **$3,789.16**.
2. **Iron fly:** sell the $3,700 straddle (288.66), buy the $3,500 put (62.76) and $3,900 call (69.47) → **$156.43 credit**. Max loss 200 − 156.43 = **$43.57**. Break-evens **$3,543.57** / **$3,856.43**.
3. **Broken-wing call fly $3,600/$3,700/$3,850:** 197.62 − 288.66 + 84.49 = **$6.55 credit**. Below $3,600: keep $6.55. At $3,700: **$106.55** profit. Above $3,850: payoff −$50, so loss **−$43.45**. Upper break-even $3,806.55.
4. Mechanical rule (example): butterflies centred on the largest open-interest strike 5–10 days before a monthly expiry when IV percentile > 50; exit at 25–50% of max profit.

**Why it's good:** Excellent reward-to-risk if your target is right; small capital at risk.

**Why it's bad / risks:** Low probability of max profit. Value builds only in the last days before expiry. Four legs = more bid/ask cost. Fills are often poor on wide gold strikes.

**Expert notes:** A long butterfly is **short volatility** in the middle and approximates a bet on the risk-neutral density at the centre strike (→ 29.15, Breeden-Litzenberger). Evidence (C). In gold, BWBs are often skewed to the side where skew is richer: the "broken" wing sells the expensive side.

**Related:** → 29.37 Iron condors · → 29.48 Dealer gamma & pinning · → 29.15 Expected move & probabilities · → 29.40 Named structures

---

## 29.37 — Iron condors

**Level:** 🟡 Intermediate

**What it is:** A **bull put spread + bear call spread** at the same expiry: sell an OTM put and an OTM call, buy further-OTM wings. You profit if gold stays between the short strikes. Max loss = wing width − credit.

**What it's used for:** The classic defined-risk "range" or short-vol trade.

**How to use it (45 days):**
1. Sell $3,450 put (48.93), buy $3,350 put (28.09) → 20.84. Sell $3,950 call (56.63), buy $4,050 call (36.67) → 19.96. **Total credit $40.80** ($4,080).
2. Max loss = 100 − 40.80 = **$59.20** ($5,920). Break-evens **$3,409.20** and **$3,990.80**.
3. Risk-neutral chance both short strikes expire OTM ≈ 1 − 25.4% − 23.8% ≈ **51%** (flat-vol model, before management).
4. Common practitioner rules (C): sell the ~16–25-delta strikes at 30–60 days; take profit at 50% of credit; close or roll the tested side if its short strike's delta exceeds 0.30–0.35 or the loss reaches 1–2× the credit; close by 21 days to expiry to avoid gamma risk.
5. Size so that max loss per condor ≤ 2% of account, and total open condors ≤ 10% (→ 12.19).

**Why it's good:** Defined risk; profits from time and calm; no need to forecast direction.

**Why it's bad / risks:** You risk more than you make ($59.20 vs $40.80), so it only works if the win rate is high and losers are managed. Trending markets (gold 2025, the 2026 bear) repeatedly test one side. Four legs of bid/ask costs.

**Expert notes:** The popular management rules come mostly from broker and practitioner research (e.g. tastytrade studies), not peer-reviewed work (C). The economic edge, if any, is the VRP (→ 29.14). In gold, skew means the two sides are not symmetric in price: if call skew is high, the call side pays more but rallies can be violent. Consider placing strikes by **expected move** (→ 29.15) rather than fixed dollar distances.

**Related:** → 29.33 Vertical spreads · → 29.44 Managing & adjusting · → 29.46 Selling premium systematically · → 29.23 Scenario grids

---

## 29.38 — Calendars, diagonals & the poor man's covered call

**Level:** 🟠 Advanced

**What it is:**
- **Calendar (time/horizontal) spread:** sell a near-dated option, buy a later-dated option at the **same** strike. Profits from the faster decay of the near option and/or a rise in back-month IV.
- **Diagonal:** same idea with **different** strikes.
- **Poor man's covered call (PMCC):** buy a long-dated deep ITM call (a cheaper stock/ETF substitute) and sell short-dated OTM calls against it.

**What it's used for:** Neutral-to-directional trades that profit from time and term structure (→ 29.25); income with less capital than owning the underlying.

**How to use it:**
1. **Call calendar at $3,700:** sell 30-day call (118.06), buy 90-day call (203.00) → **$84.94 debit** ($8,494). At the front expiry, same IV:
   - Gold $3,700: long call now 60-day, worth 166.36 → profit **$81.42** ($8,142).
   - Gold $3,300: long worth 32.31 → loss **−$52.63**.
   - Gold $4,100: long worth 441.04, short owes 400 → loss **−$43.90**.
   - Gold $3,700 but back-month IV falls to 24%: long worth 142.61 → profit only **$57.67**.
2. **PMCC:** buy 180-day $3,300 call (508.65, delta 0.74), sell 30-day $3,900 call (46.74) → **$461.91 debit**. After 30 days: gold $3,300 −$229.86; $3,700 +$29.03; $3,900 +$188.01; $4,100 +$160.36 per oz. A long future would make −$400 / $0 / +$200 / +$400.
3. Mechanical rule (example): calendars when front IV < back IV by less than usual or before an event you expect to be priced in the front month only; close at 25% profit or if price leaves ±1 expected move.

**Why it's good:** Lower capital than covered calls; positive theta; benefits from term-structure normalisation.

**Why it's bad / risks:** **Vega is not as neutral as it looks**: front-month IV spikes hurt short legs much more (→ 29.19). Big moves either way lose. For futures options, the two expiries may exercise into **different futures months**, adding spread risk between the months (→ 29.49).

**Expert notes:** Evidence (C). Calendars are a term-structure bet: buy them when the front is inverted (stress) only if you expect normalisation. For OG options, check which futures month each option exercises into. A "calendar" across two underlying months is really also a futures calendar spread.

**Related:** → 29.25 Term structure · → 29.30 Covered call · → 29.49 COMEX gold options · → 29.19 Vega

---

## 29.39 — Synthetics, risk reversals, conversions & box spreads

**Level:** 🟠 Advanced

**What it is:** Positions built from put-call parity (→ 29.7):
- **Synthetic long future** = long call + short put (same strike, expiry). **Synthetic short** = short call + long put.
- **Synthetic call** = long put + long underlying. **Synthetic put** = long call + short underlying.
- **Risk reversal (RR):** buy an OTM call and sell an OTM put (bullish), or the reverse. Also the name of the skew measure (→ 29.24).
- **Conversion:** long underlying + long put + short call (same strike) = locked value. **Reversal:** the opposite. Market makers use these to arbitrage mispricing.
- **Box spread:** bull call spread + bear put spread on the same two strikes. Pays exactly the strike difference at expiry, so it is a **loan or deposit** at an implied interest rate.

**What it's used for:** Replicating exposure more cheaply, financing, exploiting skew, and checking prices.

**How to use it (45 days):**
1. Synthetic long at $3,700: buy call 144.33, sell put 144.33 → **zero cost**, behaves like a long future (but with option margin and early-assignment risk).
2. **Bullish RR:** buy $3,900 call (69.47), sell $3,500 put (62.76) → **$6.71 debit**. Long gold above $3,900, short below $3,500, flat in between. In a call-skew regime the call is pricier; in put-skew it is cheaper.
3. **Box $3,500/$3,900:** theoretical value = 400 × e^(−0.041 × 45/365) = **$397.98**. Buying it for $397.98 earns 4.1% annualised on $400 at expiry.

**Why it's good:** Lets you build exposure from whichever leg is mispriced. Boxes on **European** cash-settled index options (e.g. SPX) are used as low-cost financing.

**Why it's bad / risks:** On **American** options (OG, GLD) the short legs of synthetics and boxes can be **assigned early**, breaking the structure. A widely reported 2019 case saw a retail trader turn a small Robinhood account into a loss of tens of thousands of dollars after a "risk-free" box on American-style options was assigned early. Spread-bet options don't fit parity neatly because the provider sets prices.

**Expert notes:** Retail traders should treat apparent conversion/box "arbitrage" as a pricing error on their screen until proven otherwise. Commodity producers and consumers often use risk reversals (zero-cost collars) to hedge (→ 29.32). Evidence: parity relationships are mathematics (A); profitable retail arbitrage is myth (D).

**Related:** → 29.7 Put-call parity · → 29.32 Protective put & collars · → 29.45 Early exercise & assignment · → 29.24 Smile & skew

---

## 29.40 — Jade lizard, seagull & other named structures

**Level:** 🟠 Advanced

**What it is:** Named combinations you'll meet in forums and bank term sheets:
- **Jade lizard:** short put + short call spread, with total credit ≥ call-spread width, so there is **no upside risk**.
- **Big lizard:** short straddle + long OTM call, same idea.
- **Twisted sister (reverse jade lizard):** short call + short put spread.
- **Seagull:** a collar plus a third leg. Producer seagull: long put, short lower put, short call (cheap downside protection to a limit). Consumer seagull: long call, short higher call, short put.
- **Condor (call or put condor):** like a butterfly with a flat top (four strikes).
- **Strap / strip:** 2 calls + 1 put / 1 call + 2 puts (biased straddles).
- **Guts:** long ITM call + ITM put.
- **Christmas tree (ladder):** buy 1, sell 1, sell 1 at three ascending strikes (call ladder).
- **Double diagonal / double calendar:** two diagonals or calendars, one with puts and one with calls.

**What it's used for:** Fine-tuning risk shape and cost to a view.

**How to use it (45 days):**
1. **Jade lizard:** sell $3,500 put (62.76) + sell $3,900/$3,950 call spread (69.47 − 56.63 = 12.84) → credit **$75.60**, more than the $50 call-spread width. Above $3,950 you still make 75.60 − 50 = **$25.60**. Downside break-even **$3,424.40**; below that, losses like a short put.
2. **Producer seagull** on a 100-oz holding: buy $3,600 put (98.12), sell $3,400 put (37.44), sell $3,900 call (69.47) → **$8.79 credit**. Protected from $3,600 to $3,400; unprotected below $3,400; capped at $3,900.
3. **Consumer seagull** (bullish): buy $3,800 call (101.88), sell $4,000 call (45.77), sell $3,450 put (48.93) → **$7.18 debit**.

**Why it's good:** Cheaper protection or exposure by giving up outcomes you think unlikely.

**Why it's bad / risks:** Each extra short leg adds a tail you've "sold away", often the one that happens in a crisis. Seagulls were a common gold-miner hedge; they leave the hedger exposed below the lower put just when protection is most needed.

**Expert notes:** Names add no edge; judge every structure by its payoff diagram and stress grid (→ 29.23). Evidence (C/D): claims that "the jade lizard has no risk" are false; it carries full short-put risk on the downside.

**Related:** → 29.32 Protective put & collars · → 29.36 Butterflies · → 29.33 Vertical spreads · → 29.42 Strategy matrix

---

## 29.41 — Exotic & OTC options

**Level:** 🔴 Expert

**What it is:** Non-standard options, mostly traded **over the counter (OTC)** between banks and institutions (London is the hub for OTC gold options), or embedded in retail structured products:
- **Barrier options:** knock-out (die if a level trades) or knock-in (come alive at a level); up/down variants. Cheaper than vanillas.
- **Digital (binary) options:** fixed payout if a condition is met. **Binary options are banned for UK retail clients by the FCA (since 2019)** (→ 17.25).
- **Asian (average-rate) options:** payoff on the average price over a period. Used by miners, refiners and jewellers to hedge monthly flows.
- **Lookbacks, choosers, compound options** (options on options).
- **Quanto options:** gold priced in one currency, paid in another at a fixed rate (e.g. gold returns paid in GBP without FX risk).
- **Accumulators / decumulators:** buy (or sell) a fixed amount daily at a discount until a knock-out, with double the amount if the price moves against you. Nicknamed "I kill you later" after losses in 2008.
- **Variance and volatility swaps:** pay realised variance (or vol) against a fixed strike. The purest VRP instrument (→ 29.14).
- **Turbo certificates / knock-outs:** retail barrier products listed in Europe and offered by some UK brokers (→ 3.34).

**What it's used for:** Precise hedges, cheaper structures, and packaging into structured notes.

**How to use it:**
1. Retail: you mostly meet these as knock-outs, turbos or structured notes. Ask for the barrier level, what happens on a gap through it, the issuer's credit risk and the embedded fees.
2. Price check: a down-and-out call is always cheaper than the vanilla call; the discount is what you give up in a dip-then-rally path.
3. For a variance swap: P&L = vega notional × (σ²_realised − K²) ÷ (2K) approximately. Short variance has unlimited loss in a vol explosion.

**Why it's good:** Tailored payoffs at lower cost.

**Why it's bad / risks:** Opaque pricing, high embedded margins, and **discontinuous risk** near barriers (hedgers' flows around large barrier levels can move markets, → 29.48). Accumulators and short variance have produced famous losses.

**Expert notes:** Gold OTC desks quote vanillas like FX (ATM, RR, BF in delta terms) and price exotics with vanna-volga, local-vol or stochastic-vol models (→ 29.11). Large known barrier levels (e.g. round numbers) are discussed by bank strategists as short-term magnets or accelerators. Retail traders can't see them reliably, so treat such chatter as (C).

**Related:** → 29.11 Other models · → 3.34 Structured products, turbos & banned products · → 17.25 FCA regulation of CFDs & spread betting · → 29.48 Dealer gamma

---

## 29.42 — The strategy selection matrix

**Level:** 🟡 Intermediate

**What it is:** A grid that matches strategy to two views: **direction** (bullish, neutral, bearish) and **volatility** (IV cheap, fair, rich vs RV and its own history). Plus a third column for "big move expected, direction unknown".

| View ↓ / IV → | IV cheap (IV pct < 30, IV < RV) | IV fair | IV rich (IV pct > 70, IV > RV) |
|---|---|---|---|
| **Bullish** | Long call, call backspread, PMCC | Bull call spread, risk reversal | Short put / bull put spread, jade lizard, covered call |
| **Neutral** | Long calendar (buy back-month vol) | Long butterfly at target | Iron condor, iron fly, short strangle (hedged) |
| **Bearish** | Long put, put backspread | Bear put spread | Bear call spread, collar on holdings |
| **Big move, either way** | Long straddle / strangle | Long strangle | Skip, or backspreads both sides |

**What it's used for:** A fast first filter so the structure fits the view, before choosing strikes and size.

**How to use it:**
1. State the direction view and confidence (→ 10.27).
2. Classify IV: IV percentile (→ 29.12) **and** IV − 20-day RV (→ 29.14).
3. Pick the cell, then choose strikes/expiries (→ 29.43) and size from max loss (→ 12.5).
4. Worked example: December 2026, gold ~$3,670, GVZ 29.3 (IV percentile ≈ 71%, → 29.12). Mildly bearish after a 34% fall? The matrix points to a **bear call spread**. Mildly bullish (expecting a rebound)? **Bull put spread** or **jade lizard**. Both sell the relatively rich vol.

**Why it's good:** Stops the most common mismatch: buying options when they are expensive and selling them when they are cheap.

**Why it's bad / risks:** IV "rich" can be correct (a real storm coming). The matrix doesn't create an edge; it just avoids obvious mistakes.

**Expert notes:** Evidence (C) for the matrix itself. Its logic rests on the VRP (→ 29.14) and on vol mean-reversion (A, → 29.13). Professionals add skew and term structure as further dimensions (→ 29.24–29.25).

**Related:** → 29.12 IV rank & percentile · → 29.43 Choosing strikes & expiries · → 10.33 Choosing your first strategy · → 29.46 Selling premium

---

## 29.43 — Choosing strikes & expiries

**Level:** 🟡 Intermediate

**What it is:** The two choices that decide most of an option trade's outcome. **Strike** sets how much move you need and how likely the payoff is. **Expiry** sets how much time you buy or sell, and how much gamma, theta and vega the position carries.

**What it's used for:** Matching the option to your thesis: target, timing, and how wrong you can afford to be.

**How to use it:**
1. **Start from the thesis:** "gold to $3,950 within 3–4 weeks because of X". Write target, time window and invalidation level.
2. **Expiry rules (to test, C):**
   - Buyers: expiry ≥ **2×** the expected holding period; avoid holding the last 2–3 weeks when decay is fastest. Swing trades: 45–120 days.
   - Sellers: 30–60 days (balance of theta vs gamma); close or roll by ~21 days.
   - Event trades: the first weekly expiry **after** the event (→ 29.47).
3. **Strike rules:**
   - Directional buyers: delta 0.40–0.70, or a debit spread with the short strike near your target.
   - Sellers: short strikes outside **1 expected move** (→ 29.15), or delta 0.15–0.30.
   - Put strikes beyond obvious technical levels (→ 7) so normal noise doesn't test them.
4. Worked example: the thesis above, 45-day expiry. Choice A: long $3,700 call ($144.33). Choice B: **$3,700/$3,950 bull call spread for $87.70**, max value $250, max profit **$162.30** at $3,950. B costs 39% less, matches the target, and sells the expensive upside if call skew is present.
5. **Liquidity check** before finalising (→ 29.3): prefer round-number strikes and standard monthly or busy weekly expiries.

**Why it's good:** A rule-based choice prevents buying lottery tickets or selling too close to the money.

**Why it's bad / risks:** Rules based on delta assume today's IV; if vol jumps, the "20-delta" strike you sold becomes a 40-delta strike.

**Expert notes:** Professionals choose expiry by which **greek** they want: short-dated for gamma, long-dated for vega. For gold, monthly OG expiries fall several days before month-end (→ 29.49), so a "January" option expires in late December. Check the calendar so you don't buy an option that expires just before the event you're trading.

**Related:** → 29.15 Expected move · → 29.16 Delta · → 29.42 Strategy matrix · → 29.49 COMEX gold options

---

## 29.44 — Managing, rolling & adjusting

**Level:** 🟠 Advanced

**What it is:**
- **Managing:** pre-set exits: profit target, loss limit, time stop.
- **Rolling:** closing an option and opening a similar one further out in time ("out"), at another strike ("up" or "down"), or both.
- **Adjusting:** changing the structure mid-trade (adding the other side, buying a wing, converting to a butterfly or spread).

**What it's used for:** Controlling risk once a trade is on, rather than holding everything to expiry.

**How to use it:**
1. Write the exits before entry. Common practitioner rules (C): sellers take profit at **50% of max credit**; stop at **2× credit** loss or when a short strike's delta exceeds **0.30–0.50**; time stop at **21 days** left. Buyers: take profit at +100%, stop at −50%, exit with ≥ 30% of the original time left.
2. **Iron condor check-in (from 29.37):** 20 days later, gold still $3,700 and IV down to 26%: the condor is worth $23.49, so profit = 40.80 − 23.49 = **$17.31** (42% of credit). Not yet at the 50% target; hold or close by rule.
3. **Rolling a tested short put:** you sold the 45-day $3,500 put for $62.76. Twenty days later gold is $3,520 and IV 32%. The put costs **$107.21** to buy back (loss $44.45/oz = $4,445). Rolling down and out (buy it back, sell a 60-day $3,400 put at $124.47) brings in **$17.26** net credit. Total collected = $80.02; new break-even $3,319.98. But the position is still short a −0.37-delta put in a falling market.
4. Treat every roll as **closing one trade and opening a new one**. Ask: "Would I open this new position today with fresh money?" If not, close instead.

**Why it's good:** Disciplined management improves the distribution of outcomes and prevents small losers becoming account-killers.

**Why it's bad / risks:** Endless "rolling for a credit" hides losses and keeps you short in a trending market, the classic slow blow-up (→ 29.55). Each adjustment pays more bid/ask and commissions.

**Expert notes:** Most popular management rules (50% / 21 days / 2×) come from broker and practitioner backtests, mostly on US equity indexes (C). Evidence on whether adjusting beats simply sizing smaller is thin. Many professionals prefer **smaller size + defined risk + no adjustments** because it is simpler to test (→ 11). In gold's trending phases (2025 up, 2026 down) defensive rolls on one side were repeatedly overrun.

**Related:** → 29.37 Iron condors · → 29.46 Selling premium systematically · → 12.29 Time stops · → 13.12 Sunk cost

---

## 29.45 — Early exercise, assignment, pin risk & expiry day

**Level:** 🟠 Advanced

**What it is:**
- **Early exercise:** an American option exercised before expiry. Usually not optimal, because you throw away extrinsic value. Exceptions: deep ITM options with almost no extrinsic value, e.g. **deep ITM futures options** (exercising releases intrinsic value that can earn interest, → 29.10), deep ITM puts on ETFs, and calls on dividend-paying stocks just before the ex-dividend date (not relevant to gold).
- **Assignment:** if a holder exercises, a writer is chosen to fulfil it (by the clearing house, then the broker by random or similar method). You find out after the fact.
- **Automatic exercise:** at expiry, ITM options are usually exercised automatically unless the holder instructs otherwise ⏳. For OG, exercise gives a **futures position**; for GLD, **100 shares** per contract; for spread-bet options, a **cash** settlement.
- **Pin risk:** at expiry with price right at your short strike, you don't know whether you'll be assigned. You can wake up with an unwanted position, then face an overnight gap.

**What it's used for:** Avoiding surprise positions, margin calls and broken spreads.

**How to use it:**
1. Check the expiry rules: last trading time (OG monthly: the 4th-last business day of the month before the contract month, ⏳ → 29.49), auto-exercise threshold, and how weekly options settle.
2. Close or roll short options that are near the money **before** the final hour of expiry day.
3. Spreads: if the short leg is ITM and the long leg is OTM at expiry, you'll end up with a naked position. Close both legs.
4. Watch extrinsic value of short ITM options: when it falls below the interest you'd earn on the intrinsic value (or near zero), expect early assignment.
5. Worked example: you are short a $3,700/$3,900 call spread (credit) on OG. At expiry gold futures settle at $3,705. The $3,700 call is ITM by $5 and gets auto-exercised against you; you're assigned a **short 100-oz futures position** overnight. A $40 rally before the next session costs $4,000 on top of the expected loss.

**Why it's good:** Knowing these rules removes most expiry-day accidents.

**Why it's bad / risks:** Assignment on GLD options could leave a UK retail account holding US ETF shares it can't normally buy (→ 29.50); brokers may force-close at bad prices. Futures assignment requires futures margin you may not have.

**Expert notes:** The early-exercise premium for ATM gold futures options is small (about $0.35 on a 3-month ATM put in 29.10), but for deep ITM options it can matter. CME weekly gold options expire at 1:30 pm New York time on their expiry day ⏳. Spread-bet and CFD options are cash-settled by the provider, so there is no assignment, but check their exact expiry price source.

**Related:** → 29.10 Binomial trees · → 29.49 COMEX gold options · → 29.50 GLD options · → 29.39 Box spreads

---

## 29.46 — Selling premium systematically

**Level:** 🔴 Expert

**What it is:** Running a rules-based book of short options to harvest the variance risk premium (→ 29.14), with explicit tail controls. The aim is a modest, steady return without exposure to ruin.

**What it's used for:** The main professional and semi-professional use of options for income. It is also the strategy most likely to blow up an account if done carelessly (→ 29.55).

**How to use it (a template to test, not a recommendation):**
1. **Instrument size first.** One OG iron condor risks about $5,920 (→ 29.37). On a $100,000 account that is 5.9% in one trade, too big. Smaller accounts must use GLD option spreads (≈ 9.2 oz each ⏳) or spread-bet options (£ per point, → 29.51). Micro Gold options are being delisted (→ 29.49 ⏳).
2. **Structure:** defined risk only (credit spreads, iron condors), 30–60 days, short strikes outside 1 expected move.
3. **Per-trade limit:** max loss ≤ 1–2% of equity.
4. **Book limits:** total max loss of open trades ≤ 10% of equity; total short vega ≤ a set % of equity per vol point (e.g. 0.5%); stress test (−12% gold, +20 vol points, → 29.23) ≤ 15% of equity.
5. **Entry filter (C):** IV percentile > 50 and IV > 20-day RV. Skip the week of FOMC/CPI unless the event is deliberately priced (→ 29.47).
6. **Exits:** 50% profit, 2× credit loss, 21 days (→ 29.44). No adding to losers.
7. **Tail hedge:** spend a fixed share of income (e.g. 10–20%) on far OTM options or backspreads (→ 29.34).
8. **Track:** P&L vs credit, realised vs implied at entry, max drawdown, and returns versus simply holding gold (→ 11.28).

**Why it's good:** Positive expected value in many markets (A for equity indexes, B for commodities). Time works for you; there's no need for direction forecasts.

**Why it's bad / risks:** Negative skew: long winning streaks followed by large losses. Correlated losses arrive together, because every short option in the book loses in the same vol spike. The returns can look like skill for years.

**Expert notes:** Evidence: the VRP is well documented (→ 29.14). But published short-vol strategies have suffered drawdowns large enough to end funds (Feb 2018, March 2020, → 29.55). The professional difference is **sizing to the stress test, not to margin or recent results**. For gold, include both an up-spike and a crash scenario, because both have happened (rallies of more than $1,000 in a month and an 8–12% one-day fall in January 2026).

**Related:** → 29.14 Variance risk premium · → 29.37 Iron condors · → 29.23 Scenario grids · → 12.23 Risk of ruin

---

## 29.47 — Event trades & IV crush

**Level:** 🟠 Advanced

**What it is:** Trading options around scheduled events (FOMC, CPI, payrolls, → 6). Before the event, IV for expiries spanning it rises (event premium). After it, that premium disappears instantly: **IV crush**. Long options can lose even when the price moves, if the move is smaller than priced.

**What it's used for:** Expressing a view on whether the **move** will be bigger or smaller than the market expects, not just its direction.

**How to use it:**
1. Find the implied event move: price of the ATM straddle on the first expiry after the event, or the event-vol extraction in 29.25.
2. Worked example (2 days to expiry, CPI tomorrow): ATM straddle at IV 35% = **$76.46** ($7,646 per OG). After CPI, gold rises **$40** to $3,740 and IV drops to 22% with 1 day left. The straddle is now worth **$48.08**. Long straddle: **−$28.38/oz (−$2,838)** despite a $40 move. Short straddle: +$2,838.
3. Build your own history (→ 6.29): for each past event, record the implied move and the actual move (e.g. at the 30- and 120-minute marks and the close). Mechanical rule: buy event straddles only if actual moves have exceeded implied in a clear majority of recent events; sell (defined-risk, e.g. iron fly) only if they've consistently fallen short.
4. For direction views on an event, use a **debit spread**: IV crush hurts it less because you are also short an option.

**Why it's good:** Turns event trading into a measurable comparison of implied vs actual moves.

**Why it's bad / risks:** Rare huge surprises dominate the history. Liquidity thins and spreads widen right before releases (→ 6.30). Short event vol has unlimited gap risk if not defined.

**Expert notes:** Evidence (B): research on US single-stock options around earnings (de Silva, Smith & So) found retail buyers overpaid for event volatility and lost money on average. For gold, I know of no comparable published study; build your own sample (C). COMEX gold weekly options on every weekday (→ 29.49) let you choose an expiry that captures only the event day. Spread-bet daily options do the same for small size (→ 29.51).

**Related:** → 29.25 Term structure & event vol · → 6.35 Straddles & breakout brackets · → 6.29 How gold reacts · → 29.19 Vega

---

## 29.48 — Dealer gamma, positioning & pinning

**Level:** 🔴 Expert

**What it is:** Option market makers ("dealers") usually hedge their delta with futures. If they are **long gamma**, hedging means selling rallies and buying dips, which **dampens** moves and can **pin** price near big strikes into expiry. If they are **short gamma**, they buy rallies and sell dips, which **amplifies** moves. **Gamma exposure (GEX)** models estimate this from open interest, using an assumption about who is long and who is short (→ 9.22).

**What it's used for:** Anticipating sticky or explosive behaviour around large strikes and expiries.

**How to use it:**
1. Formula for one strike (sign set by your assumption): hedge flow per 1% move (oz) = OI × multiplier × Γ × (1% × F).
2. Worked example: 5,000 OG contracts open at the $3,700 strike, 30 days, Γ = 0.00134. Per 1% move ($37): 5,000 × 100 × 0.00134 × 37 ≈ **24,800 oz** of delta change, about **248 GC contracts** of hedging (≈ $92m notional). Compare that with typical daily GC volume on CME's site: it matters most when concentrated near expiry, when gamma is highest.
3. In the last 2–5 days before a big expiry, note if price keeps returning to a heavy strike (pinning). A decisive break away can accelerate once hedges flip.
4. Use it as context, never as a stand-alone signal.

**Why it's good:** Explains some strange behaviour near expiry and around round numbers.

**Why it's bad / risks:** For gold the inputs are incomplete: a large share of gold options trade **OTC in London** and are invisible. GEX models **guess** dealer positioning. Many paid "GEX levels" are unverifiable.

**Expert notes:** Evidence: stock prices cluster at strikes on expiry dates in US equity options (Ni, Pearson & Poteshman, 2005) (B for equities). For gold, rigorous public evidence is thin (C). Charm and vanna (→ 29.21) shift dealer hedges as time passes and IV changes, which is the basis of "expiry-week flows" folklore (C). Barrier levels on large OTC exotics (→ 29.41) can matter more than listed OI in gold, but retail traders can't see them.

**Related:** → 9.22 Gamma exposure & pinning · → 9.20 Options OI & put/call ratios · → 29.17 Gamma · → 29.21 Second-order greeks

---

## 29.49 — Gold options I: COMEX OG, weeklies & Micro Gold ⏳

**Level:** 🟠 Advanced

**What it is:** The main exchange-listed gold options are on CME Group's **COMEX**. Key specs, as of December 2026 ⏳ (always confirm on cmegroup.com):
- **Gold options (OG):** one option = one **100-oz gold futures (GC)** contract. **American** style; exercise gives a long (call) or short (put) futures position. Monthly options are listed for about 20 consecutive months, plus June and December further out (CME materials say up to 72 months).
- **Monthly expiry:** trading ends on the **4th-last business day of the month before the option's named month** (moved a day earlier if that falls on a Friday or before a holiday, per CME spec pages). So a "February" option expires in late January. Serial months exercise into the next listed futures month.
- **Weekly options:** COMEX lists gold weeklies expiring on **every weekday**: Friday (codes OG1–OG5), Tuesday (G1T–G5T), Thursday (G1R–G5R), plus Monday and Wednesday series. Weeklies expire at 1:30 pm New York time on their day, per CME FAQs.
- **Micro Gold options (10 oz, code OMG; weeklies 1MG–5MG, 1WG–5WG, 1FG–5FG) are being withdrawn.** COMEX filings to the CFTC say: the Micro Gold **weekly** options stop listing new expiries and are **permanently delisted on 23 December 2026** (Submission 26-520). The **monthly** Micro Gold option stopped listing new months from 3 September 2026; remaining months are October 2026–January 2027 and October 2027, with **permanent delisting on 27 September 2027** (Submission 26-383).
- **1-Ounce Gold futures (1OZ):** I found no listed options on them as of December 2026.
- **Elsewhere:** the Shanghai Futures Exchange (SHFE) and India's MCX list gold options, generally not accessible to UK retail traders ⏳. Banks trade large **OTC gold options in London**.

**What it's used for:** The deepest, most transparent gold options market for hedging, speculation and volatility trading.

**How to use it:**
1. Open a futures-and-options account (IBKR is the common UK route; others exist, → 4.29) and apply for options permissions.
2. Before each trade, confirm: underlying futures month, expiry date and time, contract size (100 oz), and exercise rules.
3. Size in dollars per oz × 100. Worked example: one 30-day ATM OG call at $118.06 = **$11,806**. A $50 rise in gold (delta 0.51) adds roughly **$2,550**, before theta and vega effects.
4. Use weeklies to target single events (→ 29.47); use monthlies for swing trades.

**Why it's good:** Central clearing, public prices and OI, every-weekday expiries, and direct pricing off the benchmark futures.

**Why it's bad / risks:** The 100-oz size (~$370,000 notional at $3,700) is large for most retail accounts. With Micro Gold options disappearing, small-size COMEX option trading becomes harder. Data fees and commissions apply.

**Expert notes:** For small accounts, the realistic substitutes are GLD options (≈ 9.2 oz, → 29.50) or spread-bet options (→ 29.51). CME's withdrawal of Micro Gold options suggests that retail demand for the micro contract was too thin to sustain it. Check open interest before relying on any listed contract.

**Related:** → 3.22 Options on gold futures & ETFs · → 3.17 Gold futures basics · → 29.45 Early exercise & assignment · → 4.29 Routes for futures & options

---

## 29.50 — Gold options II: GLD, IAU & miner options from the UK ⏳

**Level:** 🟠 Advanced

**What it is:** Options listed on US exchanges on gold ETFs and gold miners:
- **GLD (SPDR Gold Shares) options:** 100 shares per contract, **American**, **physically settled** (exercise delivers shares). Monthly and weekly expiries; very liquid. One GLD share represented about **0.0917 oz** of gold in 2026 (my calculation from State Street's published basket NAV and LBMA prices, August 2026 ⏳), so **one option ≈ 9.2 oz**. With gold at ≈ $3,670, GLD ≈ $336.
- **IAU, GLDM** (other gold trusts) have options too, usually less liquid.
- **Miner options:** GDX, GDXJ (miner ETFs) and large miners (e.g. Newmont). These add equity-market and company risk on top of gold (→ 14).
- **GVZ** is calculated from GLD options (→ 29.26).

**What it's used for:** Gold option exposure in sizes small enough for retail accounts, plus miner-based leverage plays.

**How to use it:**
1. Convert to ounces: 1 GLD contract ≈ 9.2 oz ⏳. Ten GLD contracts ≈ 92 oz ≈ 0.9 OG.
2. Pricing uses BSM with the ETF price and a small negative carry for the 0.40% fee (→ 29.8).
3. Trading hours: US equity hours, roughly **14:30–21:00 UK time** (shifts during daylight-saving mismatch weeks, → 6.6). Gold moves in London hours can gap GLD options at the US open.
4. UK access: some UK brokers (e.g. IBKR, → 4.29) offer US-listed options with options permissions. **But** US ETFs themselves are generally blocked for UK retail clients because they lack a UK-compliant key information document (→ 3.15; the UK's CCI regime is in transition ⏳). Whether a UK retail client may trade options on GLD, and what happens if an option is exercised or assigned into GLD shares, depends on the broker. I could not verify current broker policy, so check before trading.
5. Complete the US **W-8BEN** form with your broker for US-listed products.

**Why it's good:** Small contract size, deep liquidity, weekly expiries, tight spreads in near-the-money strikes.

**Why it's bad / risks:** US hours only; ETF tracking and fee drag; physical settlement into shares you may not be allowed to hold; USD exposure for a GBP account (→ 12.31).

**Expert notes:** GLD options trade in a different time zone from London and Shanghai demand, so their IV can react to overnight gold moves with a lag at the US open. Professionals sometimes trade GLD vs OG implied-vol differences, but retail costs usually swamp them.

**Related:** → 29.49 COMEX gold options · → 3.14 Choosing a gold ETP · → 3.15 The KID/PRIIPs/CCI problem · → 29.53 UK tax on options

---

## 29.51 — Gold options III: UK spread-bet & CFD options ⏳

**Level:** 🟠 Advanced

**What it is:** Some UK providers, IG being the best known, offer **options as spread bets or CFDs** on gold: you trade £ per point (spread bet) or a contract size (CFD) on an option **priced by the provider**, usually tracking exchange-style options. IG's UK website describes **daily, weekly and monthly gold options**, cash-settled at expiry ⏳ (check current hours and markets on the platform).
- **Buying:** your margin is the premium, which is also your maximum loss.
- **Selling:** you post margin and face potentially large losses (FCA negative balance protection caps losses at your account balance for retail clients, → 4.8).
- FCA retail rules for CFDs and spread bets apply to these options: leverage limits based on the underlying, margin close-out at 50%, negative balance protection, standard risk warnings ⏳ (→ 17.25). **Binary options are banned** for UK retail.

**What it's used for:** Small-size gold options for UK traders, with spread-bet tax treatment (→ 17.7) and no assignment.

**How to use it:**
1. Check what the option is priced off (spot gold or a futures month), the expiry time and price source, what one "point" means for that market (it varies), and the bid/ask spread.
2. Convert the provider's price to implied volatility (→ 29.12) and compare with GVZ or COMEX IV. If it is consistently higher, the spread is your cost.
3. Worked example: buy a weekly $3,800 gold call at **25 points** for **£10 per point** → max loss **£250**. At expiry the option settles at 60 points: profit (60 − 25) × £10 = **£350**, generally free of CGT as a spread bet.
4. For sellers: use defined-risk spreads where the platform allows, and size by stress test (→ 29.23).

**Why it's good:** Small sizes, GBP accounts, no assignment, and generally tax-free gains for spread bets.

**Why it's bad / risks:** The provider makes the price and is your counterparty. Spreads are typically wider than exchange options. Losses on spread bets are not tax-deductible. Daily options are effectively very short-dated gamma bets: fast to lose.

**Expert notes:** Treat provider options as **OTC options with one dealer**. The FCA's Consumer Duty (→ 17.27) requires fair value, but you should still compare. For directional, event-sized bets in small size, a spread-bet option can be a sensible way to cap risk. For premium-selling strategies, wider spreads make it harder to earn the VRP.

**Related:** → 3.26 Gold spread betting · → 4.8 Retail CFD/spread-bet protections · → 17.7 Spread betting: why it's usually tax-free · → 29.41 Exotic & OTC options

---

## 29.52 — Option margin

**Level:** 🟠 Advanced

**What it is:** Collateral required to hold option positions:
- **Buyers** generally pay the full premium and post no further margin (true for CME options on futures, which are premium-paid up front ⏳, US equity options, and spread-bet options).
- **Sellers** post margin that changes daily with price and volatility.
  - **CME/COMEX:** **SPAN**, a scenario method that revalues the portfolio over a set of price and volatility moves and charges the worst loss (CME is migrating products to SPAN 2 ⏳). Brokers add a "house" margin on top.
  - **US equity options (GLD), Reg T rules:** a common naked short-option requirement is premium + 20% of the underlying − any OTM amount, with a minimum of premium + 10% of the strike (puts) or underlying price (calls) ⏳. Spreads: margin = max loss.
  - **Portfolio margin:** risk-based, lower for hedged books; usually needs a large account and may not be available to UK retail ⏳.
  - **Spread-bet/CFD options:** set by the provider within FCA retail rules.

**What it's used for:** Knowing how much capital a trade ties up and when you could be forced out.

**How to use it:**
1. Reg T example: GLD at $336, sell one $320 put at $4.00. Requirement = 4.00 + (0.20 × 336 − 16) = 4.00 + 51.20 = **$55.20** per share → **$5,520**. Minimum check: 4.00 + 0.10 × 320 = $36.00 → the higher figure applies.
2. Defined-risk: a $10-wide GLD put spread for $2.50 credit needs (10 − 2.50) × 100 = **$750**.
3. For OG sellers, ask your broker for the SPAN requirement before trading. It **rises after** volatility rises, which is when you're likely losing.
4. Keep **at least 2–3× margin** in free cash, sized to the stress test (→ 29.23), not to the margin figure.

**Why it's good:** Scenario-based margin (SPAN) reflects actual portfolio risk better than fixed percentages.

**Why it's bad / risks:** Margin is not risk. A position using little margin can still lose multiples of it. Exchanges raise margins in volatile markets: CME raised gold margins repeatedly in 2011, 2020, 2025 and 2026 (→ 15.9). Forced liquidations happen at the worst prices.

**Expert notes:** SPAN-style scenarios typically include extreme moves covering only a portion of the loss, so tail scenarios beyond them can blow through. Professionals run their own stress margin that is stricter than the exchange's.

**Related:** → 12.14 Margin, margin calls & close-out maths · → 29.23 Scenario grids · → 29.29 Naked short options · → 4.21 Margin calls & stop-outs

---

## 29.53 — UK tax on options

**Level:** 🟠 Advanced

**What it is:** How a UK-resident individual (not trading as a business) is usually taxed on options, as of December 2026 ⏳. This summary is not tax advice (→ 17 for the full picture):
- **Exchange-traded options (OG, GLD options) and CFD options:** within **Capital Gains Tax (CGT)** (→ 17.9, 17.10). HMRC's Capital Gains Manual covers traded and financial options from CG55400.
- **Bought options:** selling one is a normal disposal. Traded and financial options are **not wasting assets** (TCGA 1992 s.146; HMRC CG55416), and abandoning (letting lapse) a traded option counts as a disposal, so the full premium paid is generally an **allowable loss**.
- **Written (sold) options:** granting an option is a disposal of a new asset (the option) for the premium received, with no cost (TCGA 1992 s.144). If it is later **exercised**, the grant and exercise are treated as one transaction, so the premium adjusts the sale proceeds (written call) or purchase cost (written put). Closing a written traded option by buying it back: the cost of closing is generally deductible (s.148) ⏳.
- **Cash-settled options:** specific rules (s.144A) ⏳.
- **Spread-bet options:** generally outside CGT as betting, so gains are tax-free and losses are not allowable (→ 17.7, 17.8).
- **ISAs:** listed options generally can't be held in a stocks and shares ISA ⏳. **SIPPs:** some providers allow limited options use; most don't ⏳ (→ 17.15).

**What it's used for:** Planning wrappers and record-keeping before you trade, not after.

**How to use it:**
1. Record every leg: date, premium, commissions, contract size, and the USD/GBP rate on each date (→ 17.19, 17.20).
2. Worked example (bought OG call, held to expiry and closed at intrinsic): cost $6,947 when GBP/USD = 1.34 → **£5,184.33**; proceeds $20,000 when GBP/USD = 1.32 → **£15,151.52**; gain **£9,967.19**. If the £3,000 annual exemption is already used and you're a higher-rate taxpayer: 24% → **£2,392.13** (→ 17.3).
3. Written put that expires worthless: premium $4,166 received at GBP/USD 1.33 → **£3,132.33** gain at grant.
4. Multi-leg strategies: each leg is its own asset for CGT. Keep the legs separate in records.
5. US brokers may issue US tax forms; they don't map onto UK rules. Complete a W-8BEN so the broker treats you as a non-US person ⏳.

**Why it's good:** Losses on exchange-traded and CFD options are usable against other gains (→ 17.18). Spread-bet options avoid CGT.

**Why it's bad / risks:** Option CGT rules are complex, and timing differs between grant and exercise. FX conversion can create a GBP gain on a USD loss (or vice versa). Frequent trading raises a small risk that HMRC sees a trade (→ 17.16).

**Expert notes:** For active option sellers, the record-keeping burden is real. A specialist accountant is worth it once you write options regularly (→ 17.32). Confirm current HMRC guidance before filing; the section numbers here are for orientation.

**Related:** → 17.10 Futures & options · → 17.7 Spread betting: why it's usually tax-free · → 17.19 Computing gains: costs, FX & matching rules · → 17.32 Working with an accountant

---

## 29.54 — Worked P&L examples on gold

**Level:** 🟡 Intermediate

**What it is:** Side-by-side P&L of the main structures on the same view, using the section's standard inputs (F = $3,700, 45 days, IV 28%, 1 OG = 100 oz), held to expiry, before commissions.

**What it's used for:** Seeing how each structure trades off cost, risk and reward, so you pick on purpose.

**How to use it:**
1. **Same view, different structures** (P&L per contract at expiry):

| Structure (entry) | Gold $3,300 | $3,700 | $3,900 | $4,100 |
|---|---|---|---|---|
| Long 1 GC future at $3,700 | −$40,000 | $0 | +$20,000 | +$40,000 |
| Long $3,700 call ($144.33) | −$14,433 | −$14,433 | +$5,567 | +$25,567 |
| Bull call $3,700/$3,900 ($74.86) | −$7,486 | −$7,486 | +$12,514 | +$12,514 |
| Short $3,500 put (+$62.76) | −$13,724 | +$6,276 | +$6,276 | +$6,276 |
| Long GC + collar $3,500P/$3,900C (+$6.71) | −$19,329 | +$671 | +$20,671 | +$20,671 |
| Iron condor 3,350/3,450/3,950/4,050 (+$40.80) | −$5,920 | +$4,080 | +$4,080 | −$5,920 |
| Long $3,700 straddle ($288.66) | +$11,134 | −$28,866 | −$8,866 | +$11,134 |

2. **Crash case (illustrative, using approximate levels from January 2026, → 15.23):** on 28 January gold futures are near $5,500 and IV 40%. You sell a 7-day **$5,200 put for $24.07** (**$2,407**). Two days later futures are at $4,950 and IV 55%. The put is worth **$291.53**: a loss of **$26,746**, about **11× the premium**. A $5,100 put sold for $11.65 would have gone to $217.53, about **18×**.
3. **Event case:** see 29.47 (a $40 move still lost money on a long straddle after IV crush).
4. **GBP view:** if your account is in pounds, convert each P&L at the GBP/USD rate on closing. A +$12,514 spread gain is £9,480 at 1.32 but £9,339 at 1.34 (→ 12.31).

**Why it's good:** Concrete numbers show why there is no "best" strategy, only trade-offs.

**Why it's bad / risks:** Expiry-only tables hide path risk: margin calls, early assignment and mid-life drawdowns (→ 29.23).

**Expert notes:** Notice the asymmetries: the short put and iron condor win in three of four scenarios but lose more when they lose; the straddle loses in the "likely" scenarios and wins in the tails. Your choice should follow your **view on volatility** as much as direction (→ 29.42).

**Related:** → 29.42 Strategy matrix · → 29.23 Scenario grids · → 29.55 Common blow-ups · → 15.23 2026 crash & bear market

---

## 29.55 — Common blow-ups & how to avoid them

**Level:** 🟠 Advanced

**What it is:** How options traders actually lose large amounts, with well-known cases (widely reported; details from press coverage):
- **Victor Niederhoffer (1997):** his fund was wiped out after selling naked S&P 500 puts into the October 1997 sell-off. A later fund suffered heavy losses in 2007.
- **LJM Partners (February 2018):** a fund selling S&P options reportedly lost around 80% in days during "Volmageddon", when the VIX more than doubled.
- **XIV (February 2018):** an inverse-VIX product (short volatility, not options, but the same risk) lost over 90% in a day and was terminated.
- **OptionSellers.com (November 2018):** naked short natural-gas calls; a price spike wiped out client accounts and left some owing their broker.
- **Gold, 30 January 2026:** short-dated put sellers saw losses of 10–20× premium in two days (→ 29.54).
- **Retail patterns:** buying weekly OTM "lottery tickets" every week; rolling losers forever; selling naked wings with the whole account; ignoring the multiplier; holding short options into expiry (pin and assignment risk, → 29.45); trading illiquid strikes at the ask; American-style box spreads assigned early (→ 29.39).

**What it's used for:** Learning from other people's ruin instead of your own.

**How to use it — the mechanical defences:**
1. **Define max loss** on every trade; prefer spreads to naked options.
2. **Size by stress test** (gold ±12% in a day, IV +20 points), never by margin or recent win rate (→ 29.23).
3. **Cap total short-vol exposure** across the book, because all short options lose together in a vol spike (→ 29.46).
4. **No rolling to avoid a loss** unless the new trade passes your entry rules (→ 29.44).
5. **Close short options before expiry day** if near the money.
6. **Liquidity rule:** bid/ask ≤ 5% of mid, use limit orders (→ 29.3).
7. **Event rule:** know which events your expiry spans (→ 6).
8. **Keep a journal** of implied vs realised for every trade (→ 13.22).

**Why it's good:** These rules remove the paths to ruin while leaving room for an edge.

**Why it's bad / risks:** Following them lowers headline returns in calm years, and the temptation to drop them grows exactly when they're about to matter.

**Expert notes:** The common thread is **negative skew plus leverage plus a long calm period**. A strategy that has "never lost" is often one that hasn't yet met its tail. Gold's history of violent moves both ways (→ 15) means two-sided tail scenarios are a must. Evidence: the cases above are documented events. The lesson that sizing, not strategy choice, separates survivors is consistent with risk-of-ruin maths (→ 12.23) (A).

**Related:** → 29.46 Selling premium systematically · → 12.23 Risk of ruin · → 13.12 Sunk cost and "getting back to breakeven" · → 16 Scams, fraud & risks
