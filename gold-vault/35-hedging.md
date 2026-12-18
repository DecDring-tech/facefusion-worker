# 35 — Hedging (complete)

> Everything about hedging, from "what does hedging even mean?" to minimum-variance hedge ratios, delta hedging and how bullion banks and miners hedge billions of dollars of gold. Each idea is explained in general and then applied to a UK trader holding or trading gold: hedging a physical or ISA holding, hedging a trade through an event or a weekend, hedging the pound, and the broker mechanics (hedging vs netting accounts, margin, financing, spread) that decide what a hedge really costs. It also takes apart the retail "hedging strategies" sold online (hedge-and-recover, zone recovery, grid + hedge, martingale hedging) with worked ruin maths. Topic 12.30 is the one-page summary; this section is the full version. **Evidence ratings:** (A) strong independent evidence, (B) some or mixed evidence, (C) widely used but little evidence, (D) myth or unfalsifiable.
> **Not financial advice.** A hedge always costs something (spread, financing, premium, lost upside or basis risk), and most retail "hedging" of a losing trade is a disguised refusal to take the loss that ends up costing more than the stop would have.

**Worked-example assumptions (unless stated otherwise):** gold at **$3,700/oz** (gold traded around $3,620–3,700 in mid-December 2026 ⏳), GBP/USD **1.33**, implied volatility **28%**, interest rate **4.1%**, option prices from **Black-76** (→ 29.9) with these inputs. Real quotes differ because of skew, bid/ask spreads and changing rates. Broker financing and spread figures are **illustrative**: check your own broker's (→ 4.11, 4.14).

**Contents**
35.1 What hedging is (and isn't) · 35.2 Hedging vs speculating vs simply closing · 35.3 The hedge ratio · 35.4 Basis and basis risk · 35.5 The full cost of a hedge · 35.6 Perfect vs imperfect hedges, and when not to hedge · 35.7 Hedging accounts vs netting accounts (MT4/MT5) · 35.8 UK brokers: netting, "force open" and what the FCA does and doesn't say ⏳ · 35.9 US FIFO and anti-hedging rules ⏳ · 35.10 Margin on hedged positions · 35.11 Spread twice, financing on both legs · 35.12 "Locking" a loss: why it is the same as closing (worked maths) · 35.13 Stop orders and guaranteed stops as hedges · 35.14 Protective puts on gold · 35.15 Collars · 35.16 Futures hedges: short MGC/GC against physical or ETC gold · 35.17 Cash-and-carry: what a fully hedged gold holding earns · 35.18 Spread-bet hedges against an ISA or physical holding · 35.19 UK tax asymmetries in hedging (worked examples) ⏳ · 35.20 Cross-hedging: silver, miners, AUD and the dollar · 35.21 Correlation instability: when cross-hedges lose on both legs · 35.22 Minimum-variance hedge ratio & hedge effectiveness · 35.23 Rolling beta, dynamic ratios & rebalancing a hedge · 35.24 Options delta hedging · 35.25 Dynamic hedging, portfolio insurance & CPPI · 35.26 Tail-risk hedging · 35.27 Gold as the hedge: protecting an equity portfolio · 35.28 Currency hedging for GBP investors (GBP-hedged ETCs) ⏳ · 35.29 Hedging event risk: CPI, NFP, FOMC · 35.30 Hedging over weekends and holidays · 35.31 Producer hedging: how miners hedge (and why most stopped) · 35.32 Consumer hedging: jewellers, fabricators & refiners · 35.33 How bullion banks hedge their flows · 35.34 Central banks: holders of the hedge, not hedgers · 35.35 Famous hedging disasters and their lessons · 35.36 Hedge-and-recover & zone recovery: mechanics and ruin maths · 35.37 Martingale hedging: a worked blow-up · 35.38 Grid + hedge systems and "sure-fire" hedge EAs · 35.39 Pairs and spread trades as hedged positions · 35.40 Hedging, prop firms and multiple accounts · 35.41 Common hedging mistakes · 35.42 Your hedging policy & checklist

---

## 35.1 — What hedging is (and isn't)

**Level:** 🟢 Zero

**What it is:** **Hedging** means taking a second position whose gains are expected to offset losses on a first position you want to keep. The first position is the **exposure** (what you are worried about). The second is the **hedge**. A hedge is insurance: you give up something (money, upside, simplicity) to make bad outcomes smaller.

Three things hedging is **not**:
- **Not a way to make money.** A hedge reduces risk; on average it costs money. If a "hedge" is expected to make money on its own, it is a second trade.
- **Not a way to avoid a loss that already happened.** Once a position is down £500, no hedge brings the £500 back. It can only stop the loss growing (→ 35.12).
- **Not "having both a buy and a sell open" by default.** Holding long and short of the same thing is only a hedge if you have a real reason to keep the original position (→ 35.2).

**What it's used for:** Keeping an asset you want for the long run (a physical gold holding, an ISA ETC, a business's stock of gold) while protecting it from a specific risk over a specific period: a fall in price, a fall in the dollar, an event, a weekend.

**How to use it:**
1. Name the exposure: "20 oz of Britannias, worth about £55,600."
2. Name the risk: "a gold fall over the next FOMC week."
3. Name the horizon: "7 days."
4. Choose the tool: stop, put option, short future, short spread bet, or simply sell some (→ 35.5).
5. Decide the hedge ratio (→ 35.3) and the exit rule for the hedge before you open it.

**Why it's good:** Lets you separate "do I want to own gold long-term?" from "am I worried about the next fortnight?". Lets businesses (miners, jewellers, banks) operate without betting the company on the gold price.

**Why it's bad / risks:** Costs money; can be mis-sized; can turn into a second speculation; the hedge and the exposure can stop moving together (basis risk, → 35.4).

**Expert notes:** Academics distinguish hedging to **minimise variance** (Johnson 1960; Ederington 1979) from hedging as **selective speculation on the basis** (Holbrook Working, 1953): professional hedgers often hedge only when they think the price risk is not worth carrying. Evidence rating for "hedging reduces variance of a position" when the hedge is the same underlying: **(A)**. That it improves returns: **no** (it usually lowers them by its cost).

**Related:** → 12.30 Hedging (summary) · → 35.2 Hedging vs speculating · → 35.5 Cost of a hedge · → 3.1 Map of gold exposure

---

## 35.2 — Hedging vs speculating vs simply closing

**Level:** 🔵 Beginner

**What it is:** Three different actions that people mix up:
- **Speculating:** taking risk on purpose because you expect a profit.
- **Hedging:** reducing risk on something you want to keep, for a defined reason and time.
- **Closing (or reducing):** getting rid of the exposure.

The test: **if there were no cost to selling and rebuying, would you still hedge rather than close?** If the honest answer is "no, I'd just close", you should close (or reduce size). A hedge only makes sense when closing is costly or impossible.

**What it's used for:** Deciding the right action when you're worried about a position.

**How to use it:** Good reasons to hedge instead of closing:
1. **Closing is expensive.** Selling physical coins costs a dealer spread (often several %, → 3.5). A short spread bet against them costs a fraction of a point.
2. **Closing triggers tax.** Selling an ETC held outside an ISA could realise a CGT gain this tax year (→ 17.2); a hedge may defer the disposal (but see 35.19).
3. **You can't close.** A miner can't "sell" gold still in the ground; a jeweller must hold stock.
4. **You want to keep the long-term position but fear a short window** (an event, a weekend) and the round trip of closing and reopening costs more than the hedge.
5. **Asymmetric protection:** a put lets you keep the upside, which closing doesn't (→ 35.14).

Bad reasons (these are speculation or avoidance dressed up as hedging):
- "My trade is losing, so I'll open the opposite trade until it comes back." (→ 35.12, 35.36)
- "I'll hedge so I don't have to admit the loss." (→ 13.12 Sunk cost)
- "I'm long gold and short silver so I can't lose." (You can lose on both, → 35.21.)

**Why it's good:** This one test removes most retail hedging mistakes.

**Why it's bad / risks:** None. The risk is skipping the test.

**Expert notes:** For a short-term trader with a CFD or spread bet, closing costs one spread and has no tax effect (spread bets) or an immediate CGT event (CFDs). So closing is almost always cheaper and cleaner than a same-instrument hedge. Real hedging is mostly for **holdings** and **businesses**, not for day trades.

**Related:** → 35.12 Locking a loss · → 13.6 Disposition effect · → 13.12 Sunk cost · → 3.5 Dealer spreads

---

## 35.3 — The hedge ratio

**Level:** 🔵 Beginner

**What it is:** The **hedge ratio** (HR) is the size of the hedge divided by the size of the exposure, measured in the same units (ounces, or money per $1 move):

HR = hedge exposure ÷ position exposure

- HR = 1 (100%): full hedge. Price risk roughly gone (if the hedge tracks well).
- HR = 0.5: half hedge. Half the risk remains.
- HR > 1: over-hedged. You are now net short: a speculation in the other direction.

**What it's used for:** Choosing how much protection to buy. Partial hedges are common: you keep some upside and pay less.

**How to use it (worked example):**
1. Exposure: 50 oz of gold (coins or ETC equivalent).
2. Hedge: short 4 MGC futures (10 oz each = 40 oz) → HR = 40 ÷ 50 = **0.8**.
3. Gold falls $200: holding −$10,000; hedge +$8,000 (ignoring basis) → net **−$2,000**.
4. Gold rises $200: holding +$10,000; hedge −$8,000 → net **+$2,000**.
5. For a spread bet in £ per $1 point against a GBP-valued holding: stake = ounces ÷ GBP/USD. 50 oz at GBP/USD 1.33 → £37.59/pt for a full hedge; £30/pt ≈ 0.8.

**Why it's good:** Turns "hedge or not?" into a dial, not a switch.

**Why it's bad / risks:**
- Measuring in **different units** is the classic error (ounces vs lots vs £/pt vs contracts). Always convert to "money per $1 move in gold".
- A ratio set once drifts when prices move (for options and cross-hedges especially, → 35.23).

**Expert notes:** For the same underlying, the variance-minimising ratio is close to 1. For a different but related instrument, the best ratio is the **minimum-variance hedge ratio** h* = ρ × σ_exposure ÷ σ_hedge (→ 35.22). For options, the hedge ratio is the **delta** (→ 35.24). Big holders often run hedge ratios between 0.25 and 0.75 because a full hedge removes the reason for owning the asset (→ 35.17).

**Related:** → 35.22 Minimum-variance ratio · → 12.5 Position-size formula · → 1.28 Point & dollar-per-move maths · → 12.8 Sizing spread bets

---

## 35.4 — Basis and basis risk

**Level:** 🟡 Intermediate

**What it is:** **Basis** is the difference between the price of what you own and the price of what you hedge with. In futures markets it is usually written **basis = spot − futures**. **Basis risk** is the risk that this difference changes while you are hedged, so the hedge doesn't exactly offset the exposure.

Sources of basis in gold:
- **Futures vs spot:** futures trade above spot by roughly the interest rate minus the gold lease rate (contango, → 3.19). This gap shrinks to zero at expiry.
- **Product premium:** coins and small bars carry a premium over spot that changes with demand (→ 3.5). Your hedge tracks spot, not the premium.
- **Currency:** a GBP-valued holding hedged with a USD instrument (→ 35.18).
- **Location:** London vs New York (the EFP, which blew out in 2020 and 2025, → 2.31, 15.19, 15.22).
- **Cross-hedges:** silver, miners or the dollar instead of gold (→ 35.20).

**What it's used for:** Knowing what risk is left after you hedge. A hedged position swaps **price risk** for **basis risk**.

**How to use it (worked example):**
1. Day 1: spot 3,700; MGC (2 months out) 3,722 → basis = −22.
2. You own 20 oz and short 2 MGC.
3. A month later: spot 3,500; MGC 3,510 → basis = −10.
4. Holding: (3,500 − 3,700) × 20 = −$4,000. Futures: (3,722 − 3,510) × 20 = +$4,240. Net **+$240** = 20 oz × change in basis (+12).
5. The hedge "over-delivered" because the basis converged. In a 2020-style EFP blowout, it can move against you by much more.

**Why it's good:** Understanding basis tells you whether your hedge is cheap, expensive, or risky.

**Why it's bad / risks:** In stress, bases jump: coin premiums spiked in 2020; the London–New York EFP blew out in March 2020 and in early 2025 (→ 15.19, 15.22). A "perfect" hedge can lose money if you have to close it mid-dislocation.

**Expert notes:** Long-spot / short-futures is called being **long the basis**. Holbrook Working's point was that commercial hedgers are really trading the basis, which is usually more predictable than the price. For gold the futures basis is mostly arithmetic (rates, lease rates, storage), so the big basis risks for a retail hedger are **premium**, **currency** and **cross-hedge** basis, not futures basis.

**Related:** → 3.19 Contango & EFP · → 2.31 EFP & London–New York spread · → 35.17 Cash-and-carry · → 35.18 Spread-bet hedges

---

## 35.5 — The full cost of a hedge

**Level:** 🔵 Beginner

**What it is:** Every hedge has a bill. List all of it before you hedge:

| Cost | Where it shows up |
|---|---|
| **Spread / commission** | Opening and closing the hedge (and re-hedging) |
| **Financing / swap** | Every night on rolling CFDs and undated spread bets (→ 4.14) |
| **Roll cost** | Rolling futures or dated bets each expiry (→ 3.19) |
| **Option premium** | Paid up front; time decay (theta) eats it (→ 29.18) |
| **Lost upside** | Short hedges and collars give up gains |
| **Basis risk** | The hedge doesn't track exactly (→ 35.4) |
| **Margin & cash** | Cash tied up; variation margin calls on futures (→ 35.10) |
| **Tax mismatch** | Gains and losses on the two legs taxed differently (→ 35.19) |
| **Complexity** | More positions, more mistakes, more monitoring |

**What it's used for:** Comparing hedging with the simple alternatives: **close**, **reduce size**, **do nothing**.

**How to use it (worked comparison):** Protecting 20 oz of Britannias (≈ £55,640) for one month:
1. **Sell and rebuy:** dealer spread of, say, 5% round trip ≈ **£2,780** (→ 3.5). Plus the risk of missing a rally.
2. **Short spread bet** at £15/pt: spread of 0.4 pts ≈ **£6** plus a month of funding (illustrative; could be a small cost or credit depending on the broker's gold financing ⏳). Gives up the upside for the month.
3. **Put option:** a 30-day 5%-OTM put (3,515) costs about **$45.63/oz** → 20 oz ≈ $913 ≈ **£686** (→ 35.14). Keeps the upside.
4. **Do nothing:** free, but full exposure.

**Why it's good:** Most bad hedges look bad as soon as the bill is written down.

**Why it's bad / risks:** People count the spread and forget financing, the lost upside and tax. Overnight financing on a hedge held for months can exceed the loss it protected against.

**Expert notes:** An insurance hedge (puts) has a cost even when nothing happens, because option sellers earn a **variance risk premium** on average (→ 29.14) (evidence (B) for gold specifically, (A) for equity indices). A short hedge (futures, bets) has little expected cost apart from friction and financing, but it gives up upside one-for-one.

**Related:** → 4.31 Round-trip cost calculator · → 4.14 Financing · → 29.14 Variance risk premium · → 12.18 Holding costs

---

## 35.6 — Perfect vs imperfect hedges, and when not to hedge

**Level:** 🟡 Intermediate

**What it is:**
- A **perfect hedge** uses the same underlying, same size, same horizon: e.g. long 100 oz XAU/USD CFD and short 100 oz XAU/USD CFD at the same broker. Price risk is zero. So is the point of holding the position (→ 35.12).
- An **imperfect hedge** uses something related (futures vs coins, silver vs gold, a put with a lower strike). Some risk remains.

**What it's used for:** Choosing whether a hedge is worth it at all.

**How to use it:** Do **not** hedge when:
1. The position is a short-term trade. Close or reduce instead (→ 35.2).
2. The hedge costs more than the risk it removes (e.g. paying 13% a year in put premium to protect a holding you'd hold through a 20% drawdown anyway).
3. The hedge is a cross-hedge with low R² (→ 35.22). You may only add noise.
4. You can't monitor or roll it.
5. You'd only be hedging because you're scared after a loss (→ 13.14 Revenge trading, 13.15 Tilt).

**Do** consider hedging when:
1. Closing costs a lot (physical premiums, tax, a business that must hold stock).
2. The risk window is short and known (an event, a weekend).
3. You want to keep upside (puts) or a cheap partial hedge improves your sleep at low cost.

**Why it's good:** Most traders hedge far too often. Knowing when not to is the skill.

**Why it's bad / risks:** Under-hedging a genuinely concentrated holding (e.g. most of your net worth in gold) is also a mistake. Gold has had −45% and −70% drawdowns (→ 15.10, 15.17).

**Expert notes:** For most individuals the cheapest hedge is **position size**: hold an amount of gold whose worst plausible drawdown you can tolerate without any hedge. Hedging is then reserved for special windows. Corporate-finance theory (Modigliani–Miller logic) says shareholders can hedge themselves, so firm-level hedging adds value mainly when it avoids financial distress costs, which is why miners with debt hedge and debt-free miners usually don't.

**Related:** → 12.4 Risk per trade · → 12.21 Drawdown maths · → 35.22 Hedge effectiveness · → 35.31 Producer hedging

---

## 35.7 — Hedging accounts vs netting accounts (MT4/MT5)

**Level:** 🔵 Beginner

**What it is:** Platforms record positions in one of two ways:
- **Netting account:** one position per instrument. A sell of 1 lot against an existing buy of 1 lot **closes** it. A sell of 2 lots against a buy of 1 leaves a net short of 1. Futures accounts and most UK spread-bet/CFD platforms work like this by default.
- **Hedging account:** each order opens a **separate ticket**. You can hold a 1-lot buy and a 1-lot sell on XAU/USD at the same time, each with its own stop and target.

**MT4** is hedging-style (multiple tickets per symbol) by design. **MT5** supports both modes; the broker sets the mode per account and code can read it (`ACCOUNT_MARGIN_MODE`, → 19.5).

**What it's used for:** Knowing what will happen when you click "sell" while you're long, and how EAs behave.

**How to use it:**
1. Check your account's mode in the platform or with the broker before trading.
2. On a netting account, "hedging" the same symbol is impossible: an opposite order reduces or reverses your position.
3. On a hedging account, close the specific ticket you intend to close. MT4/MT5 also have **Close By** (close one ticket against an opposite one), which can save one spread compared with closing both separately.
4. If you run an EA, test it on the same account mode as live: netting vs hedging changes how stops, partial closes and position counts behave.

**Why it's good:** Netting is simpler and stops accidental "locked" positions. Hedging accounts let a strategy manage separate entries with separate stops (useful for scaling systems).

**Why it's bad / risks:** Hedging accounts make it easy to hold large gross positions with small net exposure, paying spread and financing on everything (→ 35.11). Most hedge-recovery and grid EAs need a hedging account (→ 35.36–35.38).

**Expert notes:** Economically, a hedging account holding long 1 and short 1 lot is the same as a netting account holding zero, except you are still paying costs and using margin. In MT5's hedging mode the broker chooses how hedged margin is calculated (→ 35.10). Futures exchanges and clearing houses do not recognise "both sides open" in the same account in the normal course: positions are netted.

**Related:** → 4.23 MT4 / MT5 · → 19.5 MT5 EAs · → 35.10 Margin on hedged positions · → 35.12 Locking a loss

---

## 35.8 — UK brokers: netting, "force open" and what the FCA does and doesn't say ⏳

**Level:** 🟡 Intermediate

**What it is:** In the UK, whether you can hold long and short on the same market at once is mainly a **broker and platform choice**, not something the FCA's retail CFD rules ban. Checked December 2026 ⏳:
- **IG** (spread bets and CFDs): positions net off by default; the deal ticket has a **"force open"** option that opens a new position in the opposite direction instead of closing the existing one. IG says you still pay spread and overnight funding on the force-opened position.
- **OANDA (UK, OANDA Europe Ltd):** UK retail v20 accounts are listed as **netting-only** (→ 19.13).
- **MT4/MT5 brokers:** many offer hedging-mode accounts; some offer both.
- **Spreadex** says margin on opposite ("forced open") positions is based on the position with the higher margin requirement, not the total. Other brokers differ (→ 35.10).

We found no FCA rule that prohibits a retail client from holding opposite positions in the same market (the FCA's retail CFD measures cover leverage limits, 50% margin close-out, negative balance protection and risk warnings, → 4.8, 17.25). This contradicts the wording in 12.30, which implies an FCA rule; the netting comes from broker policy. ⏳ Treat this as "not found", not "confirmed absent".

**What it's used for:** Choosing a broker if you genuinely need separate tickets (e.g. a scaling system), and knowing what your platform does when you click the opposite side.

**How to use it:**
1. Read the broker's help pages for "force open", "hedging mode" or "netting".
2. Ask how margin is calculated on opposite positions (gross, net, or larger leg).
3. Ask how overnight funding applies (normally to **each** position separately).
4. On spread-bet platforms, remember: a "force open" opposite bet is still two bets, both with funding.

**Why it's good:** Netting-by-default protects beginners from "locking" positions accidentally.

**Why it's bad / risks:** Rules and products change; a broker's UK entity can differ from its offshore entities (→ 16.3). Don't assume what you read on a forum applies to your account.

**Expert notes:** If a strategy *requires* simultaneous opposite positions on the same instrument at the same broker, it is almost always a cost-generating structure, not a risk-reducing one (→ 35.12). Genuine needs (independent sub-strategies on one account) can usually be met with separate accounts or sub-accounts.

**Related:** → 4.8 Retail protections · → 17.25 FCA regulation of CFDs & spread betting · → 19.13 OANDA v20 API · → 35.10 Margin on hedged positions

---

## 35.9 — US FIFO and anti-hedging rules ⏳

**Level:** 🟡 Intermediate

**What it is:** In the US, retail forex is regulated by the CFTC and the NFA (National Futures Association). **NFA Compliance Rule 2-43(b)**, introduced around 2009, bars forex dealer members from carrying **offsetting positions** in the same currency pair in a customer account and requires offsets to be applied **first-in, first-out (FIFO)**: if you hold several longs and sell, the oldest long closes first. This is often called the "no hedging rule". Secondary sources mention a later amendment (2017) whose details we could not confirm ⏳.

Other US context ⏳:
- US retail clients generally cannot trade CFDs, and leveraged off-exchange spot metals for US retail are heavily restricted, so most US retail gold trading is through futures, options and ETFs.
- Futures brokers generally **net** opposite positions in the same contract in the same account; CFTC rules govern how offsets are applied (we did not verify the details of any "hold open" exceptions ⏳).

**What it's used for:** Understanding why US-written EA manuals talk about "FIFO-compliant" code, and why some offshore brokers market "hedging allowed" as a feature.

**How to use it:**
1. As a UK resident you are not under NFA rules; your broker's own policy applies (→ 35.8).
2. If you trade through a US-regulated futures broker (e.g. for MGC), expect netting.
3. Treat "hedging allowed!" in offshore broker marketing as a warning sign, not a benefit (→ 16.3).

**Why it's good:** The NFA's reasoning was that same-pair hedging has no economic benefit for the customer and only doubles costs. That reasoning is correct (→ 35.12).

**Why it's bad / risks:** FIFO can interfere with legitimate multi-entry systems (closing the "wrong" ticket). Code needs to handle it.

**Expert notes:** The fact that a regulator banned same-instrument hedging for retail and the world didn't miss it is good evidence of how little value it has. Evidence that same-instrument hedging improves retail outcomes: **(D)**.

**Related:** → 35.8 UK broker rules · → 27.3 Matching engines & FIFO · → 16.3 Offshore brokers · → 19.5 MT5 EAs

---

## 35.10 — Margin on hedged positions

**Level:** 🟡 Intermediate

**What it is:** When you hold opposite positions on a hedging account, brokers calculate margin in one of several ways:
- **Gross:** margin on both legs (long 1 lot + short 1 lot = 2 lots of margin).
- **Larger leg / net:** margin only on the bigger side (MT5 offers a "calculate hedged margin using larger leg" setting; Spreadex describes this approach for opposite positions).
- **Reduced hedged margin:** a set "hedged margin" rate per lot for the covered part (MT4/MT5 field set by the broker), plus full margin on the uncovered part.
- **Futures exchanges:** inter-commodity and calendar spreads get **spread credits** (e.g. long one gold month, short another), set by the clearing house (→ 2.16).

**What it's used for:** Knowing how much free margin you really have, and why grid/hedge EAs can survive longer at some brokers than others.

**How to use it (worked example):**
1. Long 1 lot (100 oz) XAU/USD at 3,700 and short 1 lot at 3,660. Retail margin at 20:1 = 5%.
2. **Gross:** 5% × (100 × 3,700 + 100 × 3,660) ≈ $18,500 + $18,300 = **$36,800**.
3. **Larger leg:** ≈ **$18,500** (one leg).
4. Either way, the account is still carrying the frozen loss of (3,660 − 3,700) × 100 = **−$4,000** in equity.
5. Check what your broker does: it changes how close you are to the 50% margin close-out (→ 12.14).

**Why it's good:** Reduced hedged margin reflects that net price risk is small.

**Why it's bad / risks:** Reduced margin on hedged positions is what lets martingale and zone-recovery EAs build enormous gross positions (→ 35.36). If the broker changes margin rules, or you close one leg, margin can jump instantly. Spreads widen at rollover and news; a hedged account near its margin limit can be stopped out by spread widening alone (→ 6.30).

**Expert notes:** Margin is not risk. A long-and-short pair has almost no price risk but still has **cost risk** (financing, spreads), **gap and execution risk** when one leg is closed, and **broker risk**. Professionals use spread margin credits on futures for real calendar/inter-commodity spreads, which have genuine basis exposure (→ 30.24).

**Related:** → 12.14 Margin & close-out maths · → 4.21 Margin calls & stop-outs · → 2.16 Exchange margins · → 35.36 Zone recovery

---

## 35.11 — Spread twice, financing on both legs

**Level:** 🔵 Beginner

**What it is:** A same-instrument hedge on a CFD or spread-bet account means you pay:
- the **spread** on the hedge when you open it, and again when you close each leg;
- **overnight financing on each leg separately.** The long pays benchmark + markup; the short receives benchmark − markup (or pays, if that is negative). The broker's markup is charged on **both** sides, so the pair always costs roughly **2 × markup** a year on the notional.

**What it's used for:** Seeing the true running cost of a "locked" position.

**How to use it (worked example, illustrative rates ⏳):**
1. Long 100 oz and short 100 oz XAU/USD CFD, both around 3,660 (notional ≈ $366,000 each).
2. Benchmark 4.1%, broker markup 2.5%: long pays 6.6% a year; short receives 1.6% a year.
3. Long pays $366,000 × 6.6% ÷ 365 ≈ **$66.18 per night**. Short receives $366,000 × 1.6% ÷ 365 ≈ **$16.04**.
4. Net cost ≈ **$50 per night**. Held for 14 nights ≈ **$700**, for a position with **zero** price exposure.
5. Add spread: at $0.30, closing two legs instead of one costs about one extra round trip ≈ **$30**.

**Why it's good:** Knowing this kills the "hedge and wait" habit.

**Why it's bad / risks:** Some brokers finance gold differently from currencies (e.g. charging both directions in some rate environments). Funding on Wednesdays is typically tripled for the weekend (→ 4.14). Over months, the cost of a locked pair can exceed the original loss.

**Expert notes:** For futures, the equivalent is that a long and short in the **same month** simply cancel (netted), while a long and short in **different months** is a calendar spread whose value moves with interest and lease rates. Dated spread bets avoid daily funding but have wider spreads (→ 4.15).

**Related:** → 4.14 Financing & swaps · → 4.15 Dated vs undated · → 35.12 Locking a loss · → 12.18 Holding costs

---

## 35.12 — "Locking" a loss: why it is the same as closing (worked maths)

**Level:** 🟡 Intermediate

**What it is:** **Locking** (also "lock", "freezing", "hedging the loss") means opening an opposite position of the same size on the same instrument when a trade is losing, instead of closing it. Popular in some retail forex communities, especially where hedging accounts are common.

**What it's used for:** Usually to avoid the feeling of realising a loss. It does nothing else.

**How to use it (the maths that proves it):**
1. Buy 100 oz at **3,700**. Gold falls to **3,660**: open loss = (3,660 − 3,700) × 100 = **−$4,000**.
2. **Option A, close:** sell at 3,660. Realised P&L = **−$4,000**. Done.
3. **Option B, lock:** sell 100 oz at 3,660 as a separate ticket. Later, at **any** price X, close both:
   - Long: (X − 3,700) × 100
   - Short: (3,660 − X) × 100
   - Sum: (X − 3,700 + 3,660 − X) × 100 = (3,660 − 3,700) × 100 = **−$4,000**. X cancels out.
4. So Option B = Option A **minus** extra costs: one more round trip of spread (~$30 at $0.30) and financing on both legs (~$50 a night in 35.11's example).
5. "Unlocking" (closing one leg and keeping the other) is just **opening a new trade** at that moment. Close the short at 3,620: it banks (3,660 − 3,620) × 100 = **+$4,000**; the long is now (3,620 − 3,700) × 100 = **−$8,000** open. Net −$4,000 **plus a fresh, unhedged long from 3,620**. That is exactly the same as closing at 3,660 for −$4,000 and buying again at 3,620, only with more costs.

**Why it's good:** Nothing, economically. Psychologically, it delays the pain, which is exactly the problem.

**Why it's bad / risks:**
- Costs more than closing (spread, financing, margin).
- Encourages "unlocking" decisions made with an anchored, emotional view.
- Disguises the loss in the account (equity shows it, but the trader feels "it's not real yet": the disposition effect, → 13.6).
- Ties up margin, reducing ability to take good trades.

**Expert notes:** A same-instrument lock is the purest example of a non-hedge. Any decision you could make by "unlocking" later you could make by closing now and re-entering later, with fewer costs and a clearer head. Evidence that locking helps: **(D)**. Tax note: on CFDs, both legs are taxed when closed; the loss is still the same loss (→ 17.9).

**Related:** → 35.2 Hedging vs closing · → 13.12 Sunk cost · → 13.6 Disposition effect · → 35.36 Hedge-and-recover

---

## 35.13 — Stop orders and guaranteed stops as hedges

**Level:** 🔵 Beginner

**What it is:** A **stop-loss order** is the simplest hedge: a pre-arranged sale that triggers if price falls to a level. It's like a free put option that only works when markets are continuous. A **guaranteed stop-loss order (GSLO)** is a stop that the broker guarantees to fill at your level even through gaps, for a premium paid only if triggered (→ 12.17, 4.20).

**What it's used for:** Capping the loss on a trading position cheaply.

**How to use it (worked comparison):**
1. Long 10 oz CFD at 3,700. Stop at 3,640 (60 points): planned max loss **$600**.
2. **Normal market:** price trades through 3,640, you're filled at, say, 3,639.70 → loss $603.
3. **Gap:** Monday opens at 3,590 after weekend news. Normal stop fills near 3,590 → loss **$1,100** (almost double).
4. **GSLO:** filled at 3,640 regardless → loss $600 + GSLO premium (broker-specific ⏳).
5. **Put option** (35.14): protects through gaps and keeps upside, but costs premium even if not needed.

**Why it's good:** Free (normal stops) or cheap (GSLOs); mechanical; no extra position to manage.

**Why it's bad / risks:**
- Normal stops do **not** protect against gaps (weekends, flash moves, → 12.16).
- A stop **sells you out**; if gold rebounds, you're not in it. A put keeps you in.
- Stop placement at obvious levels gets run (→ 27.12).

**Expert notes:** A stop is equivalent to a **dynamic hedge** that sells everything at one price. Option theory says a put can be replicated by trading continuously, and a stop is the crudest version of that replication: it works in smooth markets and fails in gaps, which is exactly when you need it. For a long-term holder, a stop is usually the wrong hedge (it forces a costly sale of physical, a tax event, or both).

**Related:** → 12.10 Where to put the stop · → 12.17 Guaranteed stops · → 4.20 GSLOs · → 35.25 Dynamic hedging

---

## 35.14 — Protective puts on gold

**Level:** 🟡 Intermediate

**What it is:** A **protective put** (or "married put") is owning gold plus a **put option** (the right to sell at a set **strike** by a set **expiry**). If gold falls below the strike, the put gains roughly $1 for every $1 fall, so your loss is capped. If gold rises, you keep the upside minus the premium.

**What it's used for:** Insurance on a holding you don't want to sell: an ISA ETC, physical coins, a long-term futures position.

**How to use it (worked example, Black-76 at 28% IV, 4.1% rate):**
1. Exposure: 100 oz (one COMEX OG option covers 100 oz, → 29.49; GLD options and UK broker options are alternatives, → 29.50, 29.51 ⏳).
2. Buy a **90-day 3,515 put** (5% out of the money): about **$119.65/oz** → **$11,965**.
3. At expiry, gold at 3,200: put worth 315/oz → holding −$50,000, put +$31,500 − $11,965 premium. Net ≈ **−$30,465** (= (3,515 − 3,700 − 119.65) × 100).
4. Worst case at any lower price is also −$30,465: **max loss 8.2%** of 3,700.
5. Gold at 4,000: holding +$30,000, put expires worthless, net **+$18,035**.
6. Cheaper: **90-day 3,330 put** (10% OTM) ≈ **$62.44/oz** (1.7% of price), max loss ≈ (3,330 − 3,700 − 62.44) = −$432.44/oz (11.7%).

**Why it's good:** Keeps upside; protects through gaps; no stop-outs; known maximum cost.

**Why it's bad / risks:**
- **Expensive if rolled continuously:** four 90-day 5%-OTM puts a year cost roughly 4 × 3.2% ≈ 13% a year at 28% vol. That can exceed gold's long-run return.
- Theta: the put loses value every day nothing happens.
- Implied vol spikes after shocks, so insurance is dearest when you most want it.
- Contract size: OG is 100 oz; smaller holdings need GLD options, micro products or broker options (with wider spreads ⏳).

**Expert notes:** Buy protection when implied vol is low relative to realised (→ 29.14), and prefer partial or OTM protection. A **put spread** (buy 3,515, sell 3,330) cuts the cost but stops protecting below 3,330. Evidence that systematic put protection improves long-run risk-adjusted returns: **(B)/(C)**: it lowers drawdowns but costs return because of the variance risk premium.

**Related:** → 29.28 Long put · → 29.32 Protective put & collars · → 35.15 Collars · → 35.26 Tail-risk hedging

---

## 35.15 — Collars

**Level:** 🟡 Intermediate

**What it is:** A **collar** is owning gold, buying a put below the price and **selling a call** above it. The call premium pays for (some or all of) the put. Result: a floor and a ceiling on your outcome. A **zero-cost collar** sets the strikes so premiums cancel.

**What it's used for:** Protecting a holding cheaply when you're willing to cap upside; common among producers and fabricators, and among investors after big rallies.

**How to use it (worked example, 90 days, 28% IV):**
1. Own 100 oz at 3,700.
2. Buy the **3,515 put** ≈ $119.65; sell the **3,900 call** ≈ $124.24. Net **credit ≈ $4.59/oz** (≈ zero-cost).
3. Outcomes at expiry, per oz, including the credit:
   - Gold ≤ 3,515: value locked at 3,515 + 4.59 → P&L **−$180.41** (−4.9%).
   - Gold between 3,515 and 3,900: you move with gold (+$4.59).
   - Gold ≥ 3,900: capped at 3,900 + 4.59 → P&L **+$204.59** (+5.5%).
4. Per 100 oz: worst −$18,041, best +$20,459.
5. If you sold the **3,800 call** instead (≈ $160.02), the net credit is ≈ $40.37/oz: the floor improves to −$144.63 but gains are capped at +$100 + $40.37 = **+$140.37**.

**Why it's good:** Cheap or free protection; defined range; popular with businesses that need budget certainty.

**Why it's bad / risks:**
- **Caps upside**, which in gold's big rallies is costly (miners with collars in 2005–2011 regretted it; → 35.31).
- Short call means **assignment risk** and, if uncovered by the holding, unlimited risk.
- Skew matters: gold often shows **call skew** in rallies (calls pricier than puts), which can make collars cheaper; in liquidations skew can flip (→ 29.24). Our flat-vol prices ignore this.

**Expert notes:** Variants: **put spread collar** (buy put spread, sell call) and the **seagull** (→ 29.40), common in producer hedging. A collar is economically close to a **short risk reversal** overlaid on the holding. If you'd sell the call strike happily anyway, the collar is efficient; if a big upside move is your reason for owning gold, it isn't.

**Related:** → 29.32 Protective put & collars · → 29.40 Seagull & named structures · → 29.24 Smile & skew · → 35.31 Producer hedging

---

## 35.16 — Futures hedges: short MGC/GC against physical or ETC gold

**Level:** 🟠 Advanced

**What it is:** Selling gold futures to offset a holding. COMEX contract sizes: **GC 100 oz, MGC 10 oz, 1OZ 1 oz** (→ 2.12, 2.13). A UK resident can trade them through a futures broker such as IBKR (→ 4.29).

**What it's used for:** A low-friction, exchange-cleared hedge for physical, vaulted or ETC gold; widely used by dealers, refiners and funds.

**How to use it (worked example):**
1. Own 20 oz of Britannias. Spot 3,700; 2-month MGC 3,722.
2. Short **2 MGC** (20 oz) → HR = 1.0 (in ounces).
3. Gold falls to 3,500 (MGC 3,510): coins −$4,000 (before premium and FX effects); futures **+$4,240** (35.4).
4. Gold rises to 3,950 (MGC ≈ 3,962): coins +$5,000 (unrealised, still in your safe), futures **−$4,800** → paid in **cash daily** as variation margin.
5. Before expiry, **roll**: buy back the near contract and sell the next (→ 3.19). Each roll costs commissions and spread and resets the basis.
6. Watch first notice day: short futures held into the delivery period can be assigned delivery obligations. Most retail brokers force you out before then ⏳.

**Why it's good:** Tight spreads, transparent, small contracts (MGC/1OZ), no broker counterparty in the CFD sense, centrally cleared.

**Why it's bad / risks:**
- **Liquidity mismatch:** losses on the hedge are paid in cash today; gains on coins are unrealised. A strong rally can force you to find cash or close the hedge at the worst time (the Ashanti and Metallgesellschaft lesson, → 35.35).
- Currency: futures P&L is in **USD**; your coins are valued in **GBP**.
- Premium basis: coin premiums move independently.
- Tax: futures gains/losses are within CGT; coins may be exempt (→ 35.19).
- Exchange margin can rise sharply in volatile markets (→ 2.16).

**Expert notes:** Professionals hedge physical inventory with futures and manage the cash need with credit lines. A retail hedger should keep spare cash outside the hedge's margin requirement big enough to cover a sharp rally, e.g. a 10–15% move against the hedge's notional (a rule of thumb, not a tested figure), so a rally doesn't force the hedge closed. Over many months, a fully hedged holding earns approximately the futures basis (→ 35.17).

**Related:** → 3.17 Futures basics · → 3.19 Rolling & contango · → 2.13 MGC & 1OZ · → 35.17 Cash-and-carry

---

## 35.17 — Cash-and-carry: what a fully hedged gold holding earns

**Level:** 🟠 Advanced

**What it is:** **Cash-and-carry** is buying gold spot and selling it forward (or in futures) at the same time. Because the futures price is roughly spot × (1 + (interest rate − gold lease rate) × time), the pair locks in a return close to the **interest rate minus the lease rate**, minus storage and costs. It is a **synthetic cash deposit**.

**What it's used for:**
1. Understanding why a 100%-hedged gold holding is pointless as a long-term position: you've turned gold into a low-yield T-bill with storage costs.
2. Understanding why the futures curve is in contango, and how arbitrageurs (bullion banks) keep it in line (→ 2.32, 35.33).

**How to use it (worked example):**
1. Spot 3,700; rate 4.1%; lease rate assumed 0.5% (illustrative ⏳; lease rates change, → 2.32). Carry ≈ 3.6% a year.
2. Two-month future ≈ 3,700 × (1 + 0.036 × 2/12) ≈ **3,722**.
3. Buy 20 oz spot and short 2 MGC at 3,722. At expiry, spot and futures converge: you earn **$22/oz** whatever gold does = $440 on $74,000 ≈ 0.6% in two months ≈ 3.6% a year.
4. Subtract storage, insurance, commissions, roll costs: the net is usually **below** a simple cash deposit for a retail investor.

**Why it's good:** Explains the "price" of hedging with futures: you give up gold's return and receive cash-like carry.

**Why it's bad / risks:** In rare dislocations (EFP blowouts, → 15.19), the basis can move a lot before converging; you may face margin calls on the futures while your gold is in London or a safe.

**Expert notes:** The spot-futures relationship is the gold version of **covered interest parity**. When gold lease rates spiked (e.g. periods of tight London liquidity), futures could trade **below** the carry level, and sometimes in backwardation, signalling a physical shortage. Retail lesson: if you'd keep a full hedge for many months, **sell the gold instead** unless the sale is very costly or taxable.

**Related:** → 2.32 Forwards & lease rates · → 3.19 Contango & EFP · → 10.21 Carry & roll yield · → 35.4 Basis risk

---

## 35.18 — Spread-bet hedges against an ISA or physical holding

**Level:** 🟠 Advanced

**What it is:** A UK holder of gold coins, bars, vaulted gold or an ISA/SIPP gold ETC opens a **short spread bet** on gold (£ per point) to protect the holding for a period, without selling it.

**What it's used for:** Avoiding the dealer spread on physical, avoiding selling inside an ISA (you can't put the money back beyond your allowance), and protecting through an event or a bad period.

**How to use it (worked example):**
1. Holding: 20 oz of Britannias. Value = 20 × 3,700 ÷ 1.33 ≈ **£55,639**.
2. Sensitivity: £ change per $1 gold move = 20 ÷ 1.33 ≈ **£15.04**. So a **£15/pt** short (where 1 point = $1) is a full price hedge. Check your broker's point definition (→ 12.8).
3. Gold falls $300 to 3,400 (GBP/USD unchanged): coins −20 × 300 ÷ 1.33 ≈ **−£4,511**; bet +300 × £15 = **+£4,500**. Net ≈ **−£11**.
4. **The currency gap:** if at the same time GBP/USD rises to 1.40, the coins are worth 20 × 3,400 ÷ 1.40 ≈ £48,571 (−£7,068). The bet still gains only £4,500 → net **−£2,568**. A £/pt bet hedges the dollar gold price, not your sterling value. To hedge both, add a GBP/USD position (→ 35.28) or bet on XAU/GBP if your broker offers it ⏳.
5. **Costs:** spread ≈ 0.4 pt × £15 ≈ £6 (illustrative); funding on an undated short bet: the broker's benchmark minus markup, which may be a small credit or a cost depending on rates and the broker's gold policy ⏳. Dated (quarterly) bets have no daily funding but wider spreads (→ 4.15).
6. **Margin:** at 5%, £15/pt × 3,700 ≈ £55,500 notional → ≈ **£2,775** margin. If gold rallies, the bet loses and you need cash in the spread-bet account; your coin gain doesn't help margin.

**Why it's good:** Very cheap compared with selling physical (≈ £6 vs several % dealer spread); flexible; tax-free gains on the bet for most individuals (→ 17.7).

**Why it's bad / risks:**
- **Margin calls on a rally** while the holding's gain is locked in a safe or ISA. The broker can close your bet at the 50% close-out level (→ 12.14).
- FX residual (step 4).
- Funding over long periods.
- The asymmetric tax treatment if the holding is taxable (→ 35.19).
- **Business caveat:** HMRC may treat spread bets used to hedge a **business's** stock or exposures as part of that trade (taxable profits, deductible losses) (→ 17.8).

**Expert notes:** A spread bet in £ per $1 is a **quanto**-style product: the payout currency (GBP) differs from the price currency (USD) at a fixed rate. That's convenient for traders but leaves holders with GBP/USD risk. For an ISA holding, the hedge sits **outside** the ISA. If the hedge loses, that loss comes from non-ISA money.

**Related:** → 3.26 Gold spread betting · → 12.8 Sizing spread bets · → 17.7 Spread betting tax · → 17.14 ISAs & gold

---

## 35.19 — UK tax asymmetries in hedging (worked examples) ⏳

**Level:** 🟠 Advanced

**What it is:** A hedge is meant to make the two legs cancel. But UK tax treats different instruments differently (→ 17.1), so the **after-tax** legs may not cancel. Main treatments for individuals (not trading as a business) ⏳ as of the 2026/27 tax year:
- UK legal-tender gold coins (Britannias, Sovereigns): **CGT-exempt** (→ 17.4).
- Anything inside an **ISA/SIPP**: no CGT (→ 17.14, 17.15).
- Spread bets: gains **tax-free**, losses **not allowable** (→ 17.7).
- CFDs, futures, options, ETCs held outside wrappers: **within CGT**; gains taxed, losses allowable (→ 17.9–17.11).

**What it's used for:** Choosing a hedge instrument that doesn't create a nasty tax surprise.

**How to use it (four cases, higher-rate taxpayer, CGT 24%, £3,000 annual exempt amount, no other gains):**
1. **Exempt holding + spread-bet hedge** (Britannias or ISA ETC, short bet): both legs untaxed. **Symmetric. Clean.**
2. **Taxable holding + spread-bet hedge** (ETC in a general account, short bet), gold +20%: ETC gain **£10,000** (taxable); bet loss **−£10,000** (not deductible). Economic result ≈ 0, but CGT = (£10,000 − £3,000) × 24% = **£1,680** when you sell the ETC. If gold falls 20% instead: ETC loss £10,000 (allowable against other gains), bet gain £10,000 (tax-free). **Asymmetric: you pay tax when gold rises and get a usable loss when it falls.**
3. **Exempt holding + futures/CFD hedge** (Britannias, short MGC): gold rises → futures **loss** is allowable (can offset other gains); gold falls → futures **gain** is taxable while the coins' loss isn't allowable. **Asymmetric the other way.**
4. **Taxable holding + CFD/futures hedge:** both legs in CGT. Roughly symmetric, but timing differs (the hedge may close in one tax year and the holding be sold years later), and FX conversion of USD futures P&L adds noise (→ 17.19).

**Why it's good:** Thinking this through lets you pick the hedge whose tax treatment matches the holding (case 1 or 4).

**Why it's bad / risks:** Tax rules change and case-specific facts matter. **Business hedging** with spread bets can make them taxable (→ 17.8). We are not aware of a general UK rule equivalent to the US **constructive sale** rule (IRC §1259), which taxes certain fully hedged appreciated positions as if sold, or the US **straddle** loss-deferral rules (§1092); this is unverified ⏳. Get advice before using a hedge to defer a gain.

**Expert notes:** Don't let tax wag the dog. A hedge chosen for tax that leaves large basis or FX risk is a bad hedge. Keep a record of each hedge, its purpose and the holding it relates to (→ 17.20).

**Related:** → 17.1 UK tax map · → 17.7 Spread betting · → 17.8 When betting is taxed · → 17.10 Futures & options

---

## 35.20 — Cross-hedging: silver, miners, AUD and the dollar

**Level:** 🟡 Intermediate

**What it is:** A **cross-hedge** uses a different but related instrument because the exact one is unavailable, illiquid, costly or not allowed in your account. Common candidates for gold:

| Hedge instrument | Why it's linked to gold | Main problem |
|---|---|---|
| **Silver** (XAG/USD, SI/SIL futures) | Precious-metal cousin; often strongly correlated | Much higher volatility; industrial demand; squeezes (→ 14.3) |
| **Gold miners** (GDX, single stocks) | Earnings move with gold, with operating leverage | Equity-market beta, costs, company risk; miners often lag (→ 14.15) |
| **AUD/USD** | Australia is a major gold producer | Driven mainly by rates, China and risk appetite |
| **US dollar / DXY** | Gold is priced in USD; often negatively correlated | Correlation varies a lot and has broken for long spells (→ 5.5) |
| **Platinum / palladium** | Precious metals | Mostly industrial (autos); weak link to gold (→ 14.8, 14.9) |
| **Gold ETF/ETC options** (GLD) | Same underlying, different product | Contract size, US hours, FX (→ 29.50) |

**What it's used for:** Hedging when direct hedges aren't available, and building relative-value trades (→ 35.39).

**How to use it:**
1. Estimate the relationship on **returns**, not price levels (→ 35.22).
2. Size by beta or minimum-variance ratio, not 1:1 by money. Example from 14.28: GDX beta to gold ≈ 1.78 (illustrative) → hedge £10,000 of GDX with ≈ £17,800 short gold, or hedge £10,000 of gold with ≈ £5,600 short GDX.
3. Check the **R²** (share of variance explained). Low R² = poor hedge.
4. Re-estimate regularly (→ 35.23).
5. Prefer a direct hedge whenever one exists.

**Why it's good:** Sometimes the only option (e.g. a miner hedging an unlisted cost, or an account without gold). Can hedge a specific driver (e.g. the dollar) instead of all of gold.

**Why it's bad / risks:** Adds new risks you didn't have. Cross-hedges can lose on **both legs** (→ 35.21).

**Expert notes:** In the commodity-hedging literature the classic examples are jet fuel hedged with heating oil or crude. Effectiveness is measured by R² (Ederington, 1979). In gold, only silver and miners usually have enough correlation to be worth considering, and even then the residual risk is large.

**Related:** → 14.28 Measuring correlation · → 14.29 Pairs & spread trades · → 35.21 Correlation instability · → 35.22 Minimum-variance hedge ratio

---

## 35.21 — Correlation instability: when cross-hedges lose on both legs

**Level:** 🟠 Advanced

**What it is:** Correlations between gold and its cross-hedges are **not constants**. They change with regimes (rates, crises, squeezes), and often weaken or flip in exactly the stress periods you're hedging for (→ 34.41).

Examples (directions from this vault's history sections; no new statistics):
- **2008:** gold fell about 30% from March to October while the dollar surged (→ 15.14). Silver and miners fell more. A "long gold, short miners" hedge worked; "long gold, short dollar as hedge" did not.
- **March 2020:** gold fell about 15% in the dash for cash; silver fell harder, pushing the gold/silver ratio to a record near 125 (→ 14.3, 15.18).
- **2022–2025:** the long-standing negative link between gold and real yields weakened markedly, and gold at times rose alongside a strong dollar (→ 5.5).
- **2025–2026:** silver's physical squeeze and then its brutal reversal (→ 14.3) would have wrecked a silver cross-hedge sized on older correlations.

**What it's used for:** Stress-testing cross-hedges before you rely on them.

**How to use it (worked example of losing on both legs):**
1. Long £10,000 gold; hedge with short GDX sized at £10,000 ÷ 1.78 ≈ **£5,620**.
2. A strong equity rally lifts miners +2% while gold drifts −3%.
3. Gold leg: −£300. Short GDX: −£112. **Total −£412.** The "hedge" added to the loss.
4. Test: compute correlations in rolling windows (e.g. 60 days) and in the worst 5% of gold days. If the hedge's correlation in bad days is far below its average, it won't protect you.

**Why it's good:** Knowing this stops you trusting a single correlation number.

**Why it's bad / risks:** Correlations estimated on a calm period overstate hedge quality. Using levels rather than returns produces fake "correlations" (spurious regression, → 31.13).

**Expert notes:** Measure **conditional** correlation (on down days, in high-vol regimes), use **DCC-GARCH** or regime models if you're quantitative (→ 31.18, 31.20), and treat any cross-hedge as partial. Evidence rating that gold's correlations with the dollar, real yields and silver are unstable across regimes: **(A)** (well documented); that they reliably "break" in a particular direction in crises: **(B)**.

**Related:** → 34.41 Correlations & how they break · → 14.28 Measuring correlation · → 15.14 Gold in 2008 · → 31.18 Regime-switching models

---

## 35.22 — Minimum-variance hedge ratio & hedge effectiveness

**Level:** 🟠 Advanced

**What it is:** The **minimum-variance hedge ratio** (MVHR) is the hedge size that minimises the variance of the hedged position:

**h\* = ρ × σ_S ÷ σ_F**

where σ_S is the volatility of the exposure's returns, σ_F of the hedge's returns, and ρ their correlation. It is also the **slope (beta)** from regressing exposure returns on hedge returns. **Hedge effectiveness** (Ederington's measure) = 1 − Var(hedged) ÷ Var(unhedged) = **ρ²** (the regression R²). Residual volatility = σ_S × √(1 − ρ²).

**What it's used for:** Sizing cross-hedges and judging whether a hedge is worth it.

**How to use it (worked examples with illustrative inputs, not measured values):**
1. **Gold hedged with silver:** ρ = 0.75, σ_gold = 18%, σ_silver = 32%. h\* = 0.75 × 18 ÷ 32 ≈ **0.42**: short about **$0.42 of silver per $1 of gold**. Effectiveness = 0.75² ≈ **56%**. Residual vol = 18% × √0.4375 ≈ **11.9%**. You removed about a third of the volatility, not all of it.
2. **Gold hedged with the dollar index:** ρ = −0.4, σ_DXY = 8%. h\* = −0.4 × 18 ÷ 8 = **−0.9** (negative: the hedge is a **long** dollar position of $0.90 per $1 of gold). Effectiveness = 0.16 → residual vol ≈ 18% × √0.84 ≈ **16.5%**. Barely worth it.
3. **Gold spot hedged with gold futures:** ρ close to 1 and similar vols → h\* ≈ 1 and effectiveness close to 100%.
4. Procedure: collect returns at your hedge horizon (daily if you rebalance daily, weekly if weekly), regress, check R², check stability (→ 35.23).

**Why it's good:** Turns "silver kind of follows gold" into a number. Tells you to skip hedges with low ρ.

**Why it's bad / risks:** Estimates are noisy and backward-looking. The ratio that minimises variance isn't necessarily best once you include costs, fat tails and your goals. Fitting on price **levels** instead of returns gives nonsense.

**Expert notes:** Classic references: Johnson (1960), Stein (1961), Ederington (1979, *Journal of Finance*). Refinements: hedge ratios from **cointegration / error-correction** models, **GARCH**-based time-varying ratios, and **Kalman filters** (→ 31.17). Empirical studies across commodities often find that sophisticated time-varying ratios beat the simple OLS ratio by only small margins out of sample, after costs (B). Corporate hedge accounting used to require effectiveness between **80% and 125%** under IAS 39; **IFRS 9** dropped that bright line for a principles-based "economic relationship" test.

**Related:** → 35.3 Hedge ratio · → 35.23 Rolling beta · → 31.17 Kalman filters · → 14.28 Measuring correlation

---

## 35.23 — Rolling beta, dynamic ratios & rebalancing a hedge

**Level:** 🟠 Advanced

**What it is:** Hedge ratios drift because correlations, volatilities and (for options) deltas change. **Rebalancing** means adjusting the hedge back to the target. Ways to estimate a changing ratio:
- **Rolling OLS beta** over a fixed window (e.g. 60 or 120 days).
- **EWMA beta** (exponentially weighted, recent data counts more).
- **Kalman filter** beta (→ 31.17).
- For options: **delta**, recomputed as price, time and vol change (→ 35.24).

**What it's used for:** Keeping a cross-hedge or options hedge doing its job without overtrading.

**How to use it (mechanical rules you can code):**
1. Target ratio h_t from your estimator each day (or week).
2. Define a **no-trade band**: rebalance only when |actual − target| ÷ target > 15% (choose 10–25% after testing; → 31.45).
3. Also rebalance on a **calendar** (e.g. monthly) and **after big moves** (e.g. gold moves > 2 ATR).
4. Log every rebalance with its cost; compare hedged-portfolio variance with and without rebalancing.
5. Example: GDX hedge sized at beta 1.78; the 60-day beta drifts to 2.10 (+18%) → rebalance: for £10,000 GDX, gold short should rise from £17,800 to £21,000.

**Why it's good:** Prevents a hedge from quietly decaying into a speculation.

**Why it's bad / risks:** Rebalancing costs money (spread, commissions) and can whipsaw; short windows chase noise; long windows react late. Rolling betas jump when big days enter or drop out of the window.

**Expert notes:** The trade-off between tracking error and turnover is the same one option market makers face with discrete delta hedging; academic work on hedging with transaction costs (Leland, 1985; later Whalley–Wilmott bands) supports **band** rebalancing over fixed-time rebalancing (A for the theory, B for practical gains). Always test a hedge rule on out-of-sample data like any strategy (→ 11.14).

**Related:** → 35.22 Minimum-variance ratio · → 31.17 Kalman filters · → 31.45 No-trade zones · → 11.14 Walk-forward analysis

---

## 35.24 — Options delta hedging

**Level:** 🔴 Expert

**What it is:** **Delta** is how much an option's price changes for a $1 move in the underlying (→ 29.16). **Delta hedging** means holding an opposite position in the underlying so the combined delta is zero. Because delta changes as price moves (**gamma**, → 29.17), the hedge must be adjusted repeatedly. Market makers do this all day; it's how they sell options without betting on direction.

**What it's used for:** Isolating volatility exposure (you profit or lose based on realised vs implied vol), managing a short-options book, or neutralising an options position's direction before an event.

**How to use it (worked example, 28% IV, 4.1%):**
1. Sell 1 **30-day 3,700 call** on gold futures at ≈ **$118.06/oz** → $11,806 for 100 oz. Delta ≈ **0.514**.
2. Hedge: buy ≈ 51 oz (5 MGC + 1 1OZ).
3. Next day gold +$50 to 3,750: the call is now ≈ $143.48 → short call **−$2,542**; hedge +51 × 50 = **+$2,550**. Net ≈ **+$8** (one day's time decay roughly offsets the gamma loss here).
4. New delta ≈ **0.581** → need ≈ 58 oz → buy ≈ 7 more oz (7 × 1OZ).
5. If instead gold had fallen $50 to 3,650: call ≈ $92.10 → **+$2,596**; hedge **−$2,550** → net **+$46**; delta ≈ 0.446 → sell ≈ 6–7 oz.
6. Over the life of the trade, a short-option delta hedger **buys high and sells low** when adjusting (short gamma). They profit if realised vol is **below** the 28% implied they sold, and lose if above.

**Why it's good:** Converts an option position into a clean bet on volatility; the standard professional tool.

**Why it's bad / risks:**
- **Gap risk:** short-gamma hedgers can't adjust through jumps (weekend, CPI, FOMC). A $150 gap can cost far more than a month of theta.
- Transaction costs of frequent re-hedging.
- Model risk: delta depends on the vol you assume (→ 29.21 vanna, charm).

**Expert notes:** Long-option holders do the reverse (**gamma scalping**, → 29.22): they sell rallies and buy dips to monetise realised vol. Dealer delta hedging of large open interest at strikes can make gold "pin" or accelerate (→ 29.48). For retail, delta hedging is mainly useful to understand **what the person on the other side of your option trade is doing**.

**Related:** → 29.16 Delta · → 29.17 Gamma · → 29.22 Delta hedging & gamma scalping · → 29.48 Dealer gamma

---

## 35.25 — Dynamic hedging, portfolio insurance & CPPI

**Level:** 🔴 Expert

**What it is:** **Dynamic hedging** means changing the size of an exposure as prices move to mimic an option-like payoff, instead of buying the option. Two classic versions:
- **Synthetic put / portfolio insurance:** sell more of the asset as it falls and buy back as it rises, following the delta of a put. Sold by LOR (Leland O'Brien Rubinstein) and others in the 1980s.
- **CPPI (constant proportion portfolio insurance):** exposure = **m × (portfolio value − floor)**, where m is a multiplier (e.g. 3–5) and the floor is the minimum value you want to keep.

**What it's used for:** Protecting a gold allocation without buying options (e.g. where options are unavailable or too costly), and understanding stop-loss and trend-following behaviour as cousins of option replication.

**How to use it (CPPI worked example):**
1. Portfolio £100,000; floor £85,000; cushion £15,000; multiplier 3 → gold exposure = 3 × £15,000 = **£45,000**, rest in cash.
2. Gold falls 10%: exposure loses £4,500 → portfolio £95,500, cushion £10,500 → new exposure **£31,500** (sell £9,000 of gold).
3. Gold rises 10% from the start instead: +£4,500 → cushion £19,500 → exposure **£58,500** (buy more).
4. The strategy guarantees the floor **only if** gold never drops more than 1/m (33% here) between rebalances.

**Why it's good:** No option premium; transparent rules; can be coded.

**Why it's bad / risks:**
- **Gap risk:** in a jump, you can't sell in time. In the **October 1987** crash, portfolio-insurance selling was identified (Brady Commission report) as a contributor to the fall, and many insured portfolios breached their floors.
- **Whipsaw cost:** in choppy markets you repeatedly sell low and buy high. This is the hidden "premium" you pay.
- **Cash lock:** after a big fall, exposure can shrink to near zero and never recover ("cash-lock").

**Expert notes:** Dynamic replication is cheap when realised vol is low and expensive when it is high, the mirror of buying options at a fixed implied vol. Trend-following (→ 10.8) behaves like a long-option strategy in a similar way (B). Evidence that dynamic insurance fails in gaps: **(A)** (1987 is the textbook case).

**Related:** → 35.13 Stops as hedges · → 35.24 Delta hedging · → 12.12 Volatility targeting · → 10.8 Trend following

---

## 35.26 — Tail-risk hedging

**Level:** 🟠 Advanced

**What it is:** **Tail-risk hedging** protects against rare, extreme losses (the "tails" of the return distribution, → 31.5, 31.6), accepting a small steady cost in normal times. Tools:
- Deep out-of-the-money **puts** or put spreads.
- **Long volatility** positions (options strangles; volatility products).
- **Trend-following** allocations, which have historically tended to do well in prolonged sell-offs (sometimes called "crisis alpha", B).
- **Gold itself** as a tail hedge for equity portfolios (mixed evidence, → 35.27).

**What it's used for:** For a gold holder: protecting against a 2013-style crash (→ 15.16) or the 30 January 2026 crash (→ 15.23). For an equity investor: using gold or options as crash protection.

**How to use it (worked example):**
1. Hold 100 oz at 3,700. Buy a **90-day 3,330 put** (10% OTM) ≈ **$62.44/oz** → $6,244 a quarter.
2. Rolled every quarter at similar vol: ≈ 4 × 1.7% ≈ **6.8% a year** of the holding's value.
3. Pays off only if gold falls more than about 11.7% (10% + the premium) by expiry.
4. Cheaper version: buy the 3,330 put and sell a further-out put (e.g. 3,000) as a put spread: lower cost, protection only between 3,330 and 3,000.
5. Budget it: decide in advance the yearly cost you'll pay (e.g. 1–2% of the holding) and buy what that budget gets you.

**Why it's good:** Lets you hold through crashes; defined cost; protection improves when realised moves are big.

**Why it's bad / risks:**
- **Negative expected return** in most periods: option sellers earn a premium on average (→ 29.14).
- Timing the hedge is nearly impossible, and vol is dear after shocks.
- Many investors abandon tail hedges after several years of steady cost, just before they would have paid.

**Expert notes:** Tail-hedge funds publish strong crisis results, but these are **self-reported** and not easy to verify. Independent research is mixed: AQR's Roni Israelov ("Pathetic Protection: The Elusive Benefits of Protective Puts", 2019) argued equity protective puts were an inefficient way to reduce drawdowns compared with simply holding less equity (B). For most individuals, **smaller size** is the cheapest tail hedge.

**Related:** → 31.6 Tail-risk maths · → 12.33 Tail-risk events in gold · → 35.14 Protective puts · → 35.27 Gold as the hedge

---

## 35.27 — Gold as the hedge: protecting an equity portfolio

**Level:** 🟡 Intermediate

**What it is:** Many investors hold gold **as** a hedge for shares and bonds rather than hedging gold. Academic definitions (Baur & Lucey, 2010):
- **Hedge:** uncorrelated or negatively correlated with another asset **on average**.
- **Safe haven:** uncorrelated or negatively correlated **in extreme market stress**.
- **Diversifier:** positively but not perfectly correlated on average.

**What it's used for:** Deciding whether to hold gold in a portfolio and how much.

**How to use it:**
1. Know the evidence:
   - **Baur & Lucey (2010, *The Financial Review*)**, using US, UK and German data: gold was a hedge against stocks on average and a safe haven in extreme stock-market conditions, but only for about **15 trading days** after an extreme shock; they found no safe-haven role for bonds.
   - **Baur & McDermott (2010, *Journal of Banking & Finance*)**: gold acted as a safe haven for major European and US markets, but not for all countries studied.
   - **Erb & Harvey (2013, "The Golden Dilemma", *Financial Analysts Journal*)**: gold is an unreliable inflation hedge over short and medium horizons.
   - **Exceptions in liquidity crises:** gold fell about 30% (March–October 2008) and about 15% (March 2020) in USD before recovering (→ 15.14, 15.18).
2. **Illustrative maths** (inputs assumed, not measured): equities σ = 16%, gold σ = 16%, correlation 0. A 90/10 equity/gold mix has volatility √(0.9² × 0.16² + 0.1² × 0.16²) ≈ **14.5%** vs 16% all-equity. The benefit depends heavily on the correlation, which changes.
3. **GBP angle:** in UK-specific shocks (2008, the 2016 referendum), sterling fell, so gold in GBP did better than in USD (→ 15.14, 14.22).
4. Rebalance the allocation on a rule (→ 10.7).

**Why it's good:** Gold has historically had low average correlation with equities and often rose in equity bear markets (evidence B to A depending on period and market).

**Why it's bad / risks:** Gold can fall with equities in forced-selling episodes; it pays no income; long flat spells (1980–2001, → 15.10).

**Expert notes:** Treat gold as a **diversifier with some safe-haven tendency**, not insurance. Insurance pays reliably when the insured event happens; gold doesn't. Combining gold with a trend-following sleeve or cash is a common professional approach to crash resilience (B).

**Related:** → 10.7 Portfolio allocation & rebalancing · → 14.25 Equities, VIX & gold in crises · → 5.18 Recessions & crashes · → 34.39 Inflation regimes

---

## 35.28 — Currency hedging for GBP investors (GBP-hedged ETCs) ⏳

**Level:** 🟡 Intermediate

**What it is:** Gold is priced in dollars. A UK investor's gold return in pounds = gold's USD return **plus** the USD/GBP move (→ 1.8 XAU/GBP, 1.18, 14.22). **Currency hedging** removes the dollar-vs-pound part.

**Ways to do it:**
- **GBP-hedged gold ETCs** ⏳ (checked December 2026; confirm tickers and fees before buying): iShares Physical Gold GBP Hedged ETC (**IGLG**, ISIN IE000Q2P3ZQ3); Xtrackers Physical Gold GBP Hedged ETC (**XGLS**, ISIN GB00B68FL050); WisdomTree Physical Gold – GBP Daily Hedged (ISIN JE00B7VG2M16; ticker listed as GBSP by justETF, exchange not confirmed); Invesco Physical Gold GBP Hedged ETC (ISIN XS2183935605). They use rolling FX forwards.
- **Spread bets in £ per $1 point** already remove the FX effect on P&L (→ 3.26).
- **DIY:** hold a USD gold ETC and add a **long GBP/USD** position (selling dollars) of similar dollar value.

**What it's used for:** Isolating the gold view from the currency view.

**How to use it (worked example):**
1. Gold +10% in USD over a year; GBP/USD rises from 1.30 to 1.40 (pound +7.7%).
2. **Unhedged** GBP return ≈ 1.10 × 1.30 ÷ 1.40 − 1 ≈ **+2.1%**.
3. **Hedged** ≈ **+10%** minus fees, plus or minus the **hedging carry**.
4. **Hedging carry** ≈ UK interest rate − US interest rate per year (selling USD forward earns the rate gap). With Bank Rate at 4.00% and the Fed funds range at 4.00–4.25% (December 2026 ⏳), carry is roughly **0 to −0.2% a year**: small at the moment. When US rates were far above UK rates, hedging cost more.
5. If the pound **falls** instead, unhedged beats hedged.

**Why it's good:** Removes a big source of noise for UK investors; useful if you have a view on gold but not on sterling.

**Why it's bad / risks:** Higher fees than plain USD lines (check each TER ⏳); tracking error from monthly forwards; hedging removes the cushion gold in GBP usually gets in UK-specific crises (sterling tends to fall then, → 35.27).

**Expert notes:** Historically sterling fell against the dollar over the long run, which flattered unhedged gold returns in GBP (→ 1.18). That's history, not a forecast. Many professionals **half-hedge** currency when they have no view. A DIY hedge with spread bets or CFDs on GBP/USD carries its own financing and margin calls.

**Related:** → 12.31 Currency risk for GBP traders · → 14.22 Gold in GBP · → 3.14 Choosing a gold ETP · → 17.11 ETC tax

---

## 35.29 — Hedging event risk: CPI, NFP, FOMC

**Level:** 🟡 Intermediate

**What it is:** Scheduled data and central-bank decisions can move gold 1–3% in minutes, with spreads widening and stops slipping (→ 6.29–6.31). Hedging event risk means deciding in advance how to handle a known window.

**Choices (cheapest first):**
1. **Reduce size** before the event.
2. **Go flat** (→ 6.32).
3. **Guaranteed stop** (→ 12.17).
4. **Buy a short-dated put** (or call, if short) expiring after the event.
5. **Hedge with a correlated instrument** (rarely sensible for events).

**What it's used for:** Keeping a swing or position trade through an event without an uncapped gap loss.

**How to use it (worked comparison):** Long 100 oz at 3,700 into FOMC, seven days out.
1. **Put:** buy a 7-day 3,600 put ≈ **$19.98/oz** → $1,998. (Flat 28% vol understates real pre-event pricing: event vol is usually bid, and implied vol often drops after the release, "IV crush", → 29.47.)
2. **Halve size:** sell 50 oz. Cost: one spread on 50 oz.
3. If gold drops by D dollars after the event (D ≥ 100):
   - Put strategy: −100D + 100(D − 100) − 1,998 = **−$11,998** (floor).
   - Half-size: **−50D**.
   - Break-even: 50D = 11,998 → **D ≈ $240** (≈ 6.5%). For falls smaller than $240, halving loses less; for bigger crashes, the put wins.
4. If gold rises: the put keeps full upside minus $1,998; half-size gives half the upside.
5. Pick based on what you fear: an ordinary bad print (halve) or a true shock (put).

**Why it's good:** Turns event risk into a known, chosen cost.

**Why it's bad / risks:** Options before events are expensive; spreads on CFDs/bets widen at the release, so "hedging at the last minute" is costly; slippage on stops (→ 6.31).

**Expert notes:** Professionals often hedge **vega** too: buying options before an event and holding through IV crush loses money even if direction is right. If you buy protection, buy it **days** before, not minutes before, and compare its cost with the historical move on that event type (→ 6.29). Evidence that reducing size before major releases lowers drawdowns for discretionary traders: **(B)**, it follows from gap maths.

**Related:** → 6.36 Risk rules around events · → 20.20 Event-day SOP: data · → 20.21 Event-day SOP: FOMC · → 29.47 IV crush

---

## 35.30 — Hedging over weekends and holidays

**Level:** 🟡 Intermediate

**What it is:** Main gold markets close from Friday evening to Sunday evening UK time (COMEX/Globex closes around 22:00 UK on Friday and reopens around 23:00 UK on Sunday ⏳; times shift in daylight-saving mismatch weeks, → 6.6). News during the closure produces a **gap** at the open that normal stops can't protect against (→ 12.16, 4.22).

**What it's used for:** Deciding what to do with open positions every Friday and before long holidays.

**How to use it:**
1. **Measure** your instrument's historical weekend gaps (→ 11.6). Decide the largest gap you will accept.
2. **Reduce or close** before the Friday close if the position would breach your loss limit on a plausible gap.
3. **GSLO** for the weekend (premium only paid if triggered, ⏳ broker-specific).
4. **Options:** COMEX lists weekly gold options for each weekday (→ 29.49 ⏳). A Monday-expiry put bought on Friday covers the gap. Flat-vol Black-76 gives about **$37.46/oz** for an at-the-money 3-calendar-day option at 28%, but markets usually price less variance over weekend days, so real quotes may be lower; check the chain.
5. **Weekend markets:** some brokers quote a weekend gold price (IG does ⏳, → 4.22) where you can adjust or hedge at a wide spread. Gold-backed tokens trade 24/7 (→ 3.31), but with issuer risk and their own pricing gaps.
6. Write the rule into your weekend SOP (→ 20.23).

**Why it's good:** Weekend gaps are among the few risks you can see coming every week.

**Why it's bad / risks:** Weekend hedges are expensive relative to the average gap; most weekends are quiet, so you pay for protection that's usually unused. Weekend-market prices are made by the broker with wide spreads.

**Expert notes:** Futures traders sometimes hedge weekend risk on **related markets that are open** (e.g. crypto-based gold tokens or a broker's weekend market), but these are thin and can gap themselves on Sunday. For a swing trader, the most reliable weekend hedge is a position small enough that the worst historical weekend gap is survivable.

**Related:** → 12.16 Gap & weekend risk · → 4.22 Weekend gaps & markets · → 20.23 Weekend SOP · → 19.27 Weekends in bots

---

## 35.31 — Producer hedging: how miners hedge (and why most stopped)

**Level:** 🟠 Advanced

**What it is:** A gold miner is naturally **long** gold it hasn't dug up yet. **Producer hedging** sells some future output in advance. Tools:
- **Forward sales:** agree today to deliver X oz at a fixed price on a future date. The forward price is above spot by the carry (interest rate − lease rate, → 35.17), so in the 1990s high-rate, low-lease world, miners earned "contango" on top of spot.
- **Spot-deferred contracts:** forwards whose delivery date the miner could push back (an innovation associated with Barrick in the 1990s), giving flexibility but building up a large book.
- **Puts and collars:** a price floor, often funded by selling calls (→ 35.15).
- **Gold loans:** borrow gold, sell it to fund a mine, repay in gold from production.

**What it's used for:** Securing project finance (lenders often require a hedged minimum price), protecting cash flow for a high-cost or indebted miner, and locking in margins after a rally.

**How to use it (how a bank makes the forward work):**
1. Miner sells 100,000 oz forward 2 years at ≈ 3,700 × (1 + 0.036 × 2) ≈ **$3,966** (simple carry at 4.1% − 0.5% lease, illustrative).
2. The bank **borrows** 100,000 oz (historically often from central banks) at the lease rate, **sells it spot** at 3,700, and invests the cash at the interest rate.
3. In two years the miner delivers 100,000 oz to the bank at $3,966; the bank returns the borrowed gold to the lender. The bank's book is flat; the miner has locked in its price.
4. Side effect: the borrowed gold sold spot **added supply** to the market today. That's why big producer hedging in the late 1990s (the global hedge book peaked around 3,000 t) weighed on prices, and **de-hedging** in the 2000s added demand (→ 2.25, 5.27).

**Why it's good:** Certainty for lenders and budgets; protects marginal mines from bankruptcy in price slumps.

**Why it's bad / risks:**
- Caps upside: in the 2001–2011 bull market, hedged miners missed much of the gain. **Barrick** closed its gold hedge book in **2009**, raising billions in new equity to do so.
- **Margin calls:** hedge books marked to market can trigger collateral calls in a sharp rally (Ashanti, 1999, → 35.35).
- Investors who buy miners for gold exposure punish hedgers.

**Expert notes:** Since around 2010 most large miners run little or no hedging, and the WGC reports net producer hedging as a small supply item that can be negative (→ 2.25). Hedging still appears around project finance and among smaller producers, often as short-dated puts or collars. When you analyse a mining share, check its **hedge book** and **streaming/royalty** commitments: they change its gold beta (→ 14.12, 14.17).

**Related:** → 2.25 Miners & producer hedging · → 5.27 Producer hedging & de-hedging · → 14.12 Gold miners · → 35.33 Bullion banks

---

## 35.32 — Consumer hedging: jewellers, fabricators & refiners

**Level:** 🟠 Advanced

**What it is:** Businesses that **use** or **process** gold face the opposite risk to miners: they hold inventory whose value can fall, or must buy metal whose price can rise.
- **Jewellers and fabricators** hold stock; if gold falls, their stock loses value before they can sell. If they've agreed fixed prices with customers, a rise hurts.
- **Refiners** buy unrefined gold (doré, scrap) at a price fixed at intake and sell refined bars later; the metal "in process" is exposed in between.
- **Industrial users** (electronics, dental) need predictable input costs.

**What it's used for:** Running a margin business (making, refining, retailing) without betting the company on the gold price.

**How to use it (common methods):**
1. **Gold loans / consignment:** borrow the metal from a bank and pay a lease fee; the business only "fixes" (buys) the price when it sells the finished item. Inventory price risk stays with the lender, who hedges it (→ 35.33). Widely used by jewellers in India and the Middle East ⏳.
2. **Futures/forward hedges:** short futures against inventory (COMEX, India's MCX, China's SGE/SHFE, → 2.17, 2.19); long futures/forwards to lock in future purchases.
3. **Back-to-back pricing:** buy metal at the same time as you agree the sale price with your customer.
4. **Refiner example:** refiner receives 1,000 oz of doré, pays the miner at 3,700, and shorts 1,000 oz of futures/forwards. Ten days later it sells refined bars at 3,650 and buys back the hedge at 3,650: metal −$50,000, hedge +$50,000; the refiner keeps its refining fee.

**Why it's good:** Turns a commodity bet into a fee business; lenders and insurers prefer hedged inventories.

**Why it's bad / risks:** Lease rates can spike (making consignment expensive); exchange margin calls on short hedges in rallies; basis between local and international prices (import duties, local premiums/discounts in India and China, → 2.18, 2.19).

**Expert notes:** Jewellery demand is very price-sensitive, so jewellers' **un-hedged** buying behaves like a contrarian flow (they buy dips, pause after spikes), visible in Indian and Chinese local premiums/discounts (→ 5.22, 5.23). For a retail trader, local premiums are a useful sentiment read; the hedging itself is mostly invisible.

**Related:** → 2.26 Demand categories · → 2.21 Refiners · → 2.32 Lease rates · → 5.23 Indian demand

---

## 35.33 — How bullion banks hedge their flows

**Level:** 🔴 Expert

**What it is:** Bullion banks (the large dealers in London and New York, → 2.22) quote prices to clients (miners, central banks, funds, jewellers, ETFs) and end up with positions they didn't choose. They **hedge** most of that risk and earn the spread, lending fees and arbitrage margins.

Main hedging channels:
- **Spot/forward delta:** net client buying or selling is offset in the London OTC spot market or COMEX futures, whichever is cheaper at the moment.
- **EFP (exchange for physical):** banks commonly hold London physical/unallocated positions hedged with COMEX futures; the London–New York price gap is the EFP (→ 2.31). When it blew out in March 2020 and early 2025, the hedge itself became the risk (→ 15.19, 15.22).
- **Lease/forward market:** forwards to miners and fabricators are hedged by borrowing or lending gold (→ 35.31, 2.32). The LBMA's old GOFO forward-rate benchmark is no longer published (discontinued around 2015 ⏳).
- **Options books:** dealers sell options to clients and **delta hedge** (→ 35.24); their gamma position can dampen or amplify moves (→ 29.48).
- **Unallocated accounts:** client unallocated gold is a claim on the bank; the bank manages the metal backing it as part of its balance sheet (→ 2.5).

**What it's used for:** For a trader: understanding flows you can see indirectly, such as the **swap dealer** category in the COT report (largely banks hedging OTC business, → 9), COMEX stock movements, and EFP spikes.

**How to use it:**
1. Watch the EFP and COMEX stock changes in stress (→ 2.15, 2.31).
2. Read the COT "swap dealers" net position as mostly hedging, not a directional view (→ 9).
3. Note large option open interest near the price: dealer hedging can cause pinning or acceleration (→ 29.48).

**Why it's good:** Explains why "banks are massively short gold futures" is usually a hedge against long physical/OTC positions, not a conspiracy.

**Why it's bad / risks:** Banks have been fined for spoofing and benchmark manipulation (→ 2.36, 15.27, 15.28). Hedging and manipulation are different things, and the cases were about the latter.

**Expert notes:** Basel III's Net Stable Funding Ratio (implemented in the UK in 2022 ⏳) raised the funding cost of some unallocated gold business; LBMA lobbying around its treatment was widely reported. Exact effects on liquidity are debated (B/C).

**Related:** → 2.22 Bullion banks · → 2.31 EFP · → 9 Positioning & flow data · → 22.3 Bullion banks: market-making

---

## 35.34 — Central banks: holders of the hedge, not hedgers

**Level:** 🟡 Intermediate

**What it is:** Central banks hold around a fifth of all gold ever mined (→ 2.23). Most hold it **unhedged** by design: the gold is itself the hedge for the rest of their reserves (dollar, euro and bond holdings), against inflation, currency debasement and sanctions risk (→ 5.15).

What central banks do with gold besides holding it:
- **Lending (leasing):** in the 1990s many central banks lent gold to bullion banks, which supplied the borrowed metal used for producer hedges (→ 35.31). The **Washington Agreement** (1999) capped sales and lending by signatories (→ 15.11).
- **Gold swaps / pledges:** exchanging gold for cash temporarily, for liquidity. Examples: India pledged gold in its 1991 balance-of-payments crisis; the BIS reported large gold swaps in 2010; Venezuela's gold swaps with banks and its frozen gold at the Bank of England (→ 15.25) ⏳.
- **Buying and selling:** strategic, slow, mostly unhedged (→ 2.24, 5.14).

**What it's used for:** Understanding a structural, non-price-sensitive buyer (central banks bought over 1,000 t a year in 2022–24, 863 t in 2025 ⏳, → 1.27), and why central-bank lending once added supply.

**How to use it:**
1. Follow WGC central-bank data monthly (→ 2.28).
2. Treat central-bank demand as a slow driver for trend/position trades, not a timing tool.
3. Note that central banks rarely use futures or options to hedge the gold price; you won't see them "hedging" in COT.

**Why it's good:** A large holder with no need to hedge supports long-term demand.

**Why it's bad / risks:** Policies change (the 1999–2008 sales era, → 15.11, 15.24). Gold swaps and leasing can move metal around without changing reported holdings, which complicates the data.

**Expert notes:** From a reserve manager's point of view, gold's main hedge value since 2022 has been **sanctions risk**: gold held at home can't be frozen (→ 15.26). That's a political hedge, not a price hedge, and it explains why buying has been relatively insensitive to price.

**Related:** → 2.23 Central banks · → 2.24 Central-bank buying history · → 5.14 Central-bank buying · → 22.7 Central banks

---

## 35.35 — Famous hedging disasters and their lessons

**Level:** 🟠 Advanced

**What it is:** Cases where hedges caused the damage. They share a pattern: **the hedge was sound on paper, but its cash-flow timing, size or rules killed the holder before the offsetting gain arrived.**

1. **Ashanti Goldfields (1999).** The Ghanaian miner had a large, complex hedge book (including sold calls). After the Washington Agreement in September 1999, gold spiked; the hedge book's negative value was reported at roughly $450–570 million, and counterparties made margin calls reported at about $270–280 million. Banks agreed a standstill, then margin relief in return for warrants over around 15% of the company. A planned merger with Lonmin collapsed. **Lesson:** a hedge with collateral calls can bankrupt you during a rally even though your gold in the ground has risen in value.
2. **Cambior** and other 1999 hedgers faced similar, smaller strains (contemporary mining press). **Lesson:** sold calls inside a "hedge" book are speculation on volatility.
3. **Metallgesellschaft (1993, oil, not gold).** Its US unit sold long-term fixed-price oil to customers and hedged with rolling short-dated futures ("stack and roll"). When oil fell and the curve shifted, it faced huge margin calls; reported losses were around $1.3 billion when the parent unwound. Economists still debate whether the hedge was flawed or the unwinding was. **Lesson:** funding liquidity and roll (basis) risk matter as much as the hedge ratio.
4. **Portfolio insurance (October 1987).** Dynamic hedging sold into a falling market and couldn't execute at planned prices (→ 35.25). **Lesson:** replicated options fail in gaps.
5. **The anti-hedging era (2000s gold miners).** Barrick and others spent billions closing hedges as gold rose (→ 35.31). **Lesson:** hedging a long-run exposure you actually want can be costlier than the risk.
6. **Retail hedge EAs** (→ 35.36–35.38): the same pattern at small scale. Smooth gains, then a sudden, total loss.

**What it's used for:** Stress-testing your own hedge: "what if the hedge loses cash for three months before the other leg pays?"

**How to use it:**
1. For each hedge, calculate the worst plausible **cash** drain before maturity (e.g. a 15% rally against a short hedge).
2. Make sure you hold that cash outside the margin account or can post it.
3. Avoid hedges with features you can't explain (sold options inside a hedge, knock-outs, auto-rolls).

**Why it's good:** Cheap lessons from expensive mistakes.

**Why it's bad / risks:** Hindsight bias: these looked prudent at the time (→ 13.9).

**Expert notes:** Academic debate on Metallgesellschaft (Culp & Miller vs Edwards & Canter and others, mid-1990s) is a good example of how the same hedge can be described as "sound but prematurely closed" or "a speculation on the basis". Hedges should be judged on the whole package (hedge + exposure + funding), not one leg.

**Related:** → 15.11 Washington Agreement · → 2.25 Producer hedging · → 35.16 Futures hedges · → 15.32 Meta-lessons

---

## 35.36 — Hedge-and-recover & zone recovery: mechanics and ruin maths

**Level:** 🟠 Advanced

**What it is:** A family of retail strategies (often sold as EAs) that, when a trade goes against you, **open a bigger opposite trade** instead of taking the loss, and keep alternating until one direction hits a target that clears all open positions at a net profit. Names: **zone recovery**, **hedge-and-recover**, "recovery zone", "smart hedge". It needs a hedging account (→ 35.7).

**Mechanics (a typical version):**
- Entry long at the **zone top**; a **zone bottom** a fixed distance below; profit targets beyond each side.
- If price hits the bottom, open a **larger short**. If it returns to the top, open a **larger long**. Each new size is chosen so that hitting the next target closes everything at a fixed net profit.

**What it's used for:** Sold to retail traders as a way to "never take a loss". Understanding it lets you recognise it inside any EA or signal service and see why it fails.

**How to use it (worked example, so you can see it fail):** Zone 3,690–3,700 ($10). Targets 3,720 (for longs) and 3,670 (for shorts). Target profit per cycle **$100**. Start 0.1 lot (10 oz). 1 lot = 100 oz. Margin 5% (UK retail 20:1). Ignore costs in the sizing (as these EAs do).

| Hedge # | Side | New lots | Gross lots | Net lots | Open P&L at opposite edge | Margin, larger leg | Margin, gross | Chance of reaching this step* |
|---|---|---|---|---|---|---|---|---|
| 0 | Long | 0.10 | 0.10 | +0.10 | – | $1,850 | $1,850 | 100% |
| 1 | Short | 0.20 | 0.30 | −0.10 | −$200 | $3,700 | $5,550 | 66.7% |
| 2 | Long | 0.25 | 0.55 | +0.15 | −$350 | $6,475 | $10,175 | 44.4% |
| 3 | Short | 0.375 | 0.925 | −0.225 | −$575 | $10,638 | $17,112 | 29.6% |
| 4 | Long | 0.5625 | 1.4875 | +0.3375 | −$913 | $16,881 | $27,519 | 19.8% |
| 5 | Short | 0.84 | 2.33 | −0.51 | −$1,419 | $26,247 | $43,128 | 13.2% |
| 6 | Long | 1.27 | 3.60 | +0.76 | −$2,178 | $40,295 | $66,542 | 8.8% |
| 7 | Short | 1.90 | 5.50 | −1.14 | −$3,317 | $61,368 | $101,663 | 5.9% |
| 8 | Long | 2.85 | 8.34 | +1.71 | −$5,026 | $92,977 | $154,345 | 3.9% |

\*If price moves like a driftless random walk, from the zone edge the chance of hitting the near edge ($10 away) before the target ($20 away) is 20 ÷ 30 = 2/3, so the chance of needing at least k hedges is (2/3)^k. Real gold intraday chop around a $10 zone is common: a typical daily range is several times $10 (→ 1.27).

What the table shows:
1. Sizes grow about **1.5× per step**; gross exposure explodes while each cycle still targets **$100**.
2. With a **$10,000** account at 20:1, you cannot open hedge #3 (margin ≈ $10,638 even on larger-leg). The EA is then **stuck**: net exposed, carrying an open loss, with no plan. That happens in about **30%** of cycles.
3. Offshore brokers at 1:500 let you continue (margin at step 8 ≈ $3,700 on the larger leg), so the EA survives longer, then meets a chop of 8+ swings (≈ 4% of cycles under the random-walk model) with a **−$5,000 open loss** against a $100 target, plus about **$250 of spread** (at $0.30) on 8.34 lots that the sizing ignored.
4. Under a random walk with no costs, expected profit is **zero** (you can't beat a fair game by changing bet sizes: the optional stopping theorem). Spreads, financing on both legs and slippage at the zone edges make it **negative**.

**Why it's good:** Nothing as a profit strategy. It's useful as a lesson in how high win rates hide ruin.

**Why it's bad / risks:** Wins most cycles, then loses many cycles' profits at once; needs huge leverage; gaps jump past zone edges so hedges fill late; broker margin changes or spread widening trigger stop-outs.

**Expert notes:** Every "recovery" system is a **martingale** in disguise (→ 35.37): it increases exposure after losses to recover them. Evidence rating that zone recovery has a positive edge: **(D)**.

**Related:** → 35.37 Martingale hedging · → 10.30 Martingale & averaging down · → 16.20 Martingale & grid robots · → 12.23 Risk of ruin

---

## 35.37 — Martingale hedging: a worked blow-up

**Level:** 🟡 Intermediate

**What it is:** A **martingale** doubles the stake after each loss so the first win recovers all previous losses plus the original target. "Martingale hedging" EAs do this by opening a doubled opposite (or same-side) position after each stop.

**What it's used for:** Selling high win-rate equity curves (→ 35.38).

**How to use it (worked example):**
1. Account **$12,700**. Base trade 10 oz, stop and target both $10 away (risk $100, reward $100). Win probability 50% (fair coin).
2. After each loss, double: 10, 20, 40, 80, 160, 320, 640 oz.
3. Cumulative losses after n losses: $100 × (2^n − 1). After 7 losses: $100 × 127 = **$12,700**: the whole account.
4. Each completed cycle wins **$100**. Probability a cycle fails (7 losses in a row) = 1/128 ≈ **0.78%**.
5. **Expected value per cycle** = (127/128) × $100 − (1/128) × $12,700 = $99.22 − $99.22 = **$0** before costs. Spreads make it negative.
6. **Chance of ruin:** within 100 cycles = 1 − (127/128)^100 ≈ **54%**; within 200 ≈ **79%**; within 500 ≈ **98%**.
7. **UK 20:1 reality:** the 640-oz trade needs ≈ $118,000 margin (640 × 3,700 × 5%). Even the 80-oz trade (≈ $14,800 margin) is impossible. The chain breaks after **3** losses (probability 1/8 per cycle), with a $700 loss against $100 wins: EV = (7/8)(100) − (1/8)(700) = **$0** again. That's why martingale EAs are marketed with offshore 1:500 accounts.

**Why it's good:** Nothing. It's a lesson that **bet sizing cannot create an edge**.

**Why it's bad / risks:** Certain ruin over enough time; fat tails and volatility clustering make long losing streaks more common than a coin-flip model suggests (→ 12.22, 31.8).

**Expert notes:** Mathematically, with a fair game and finite capital, no betting system changes expected value (optional stopping theorem). With an edge, Kelly sizing (→ 12.25) is the growth-optimal approach, and it **reduces** size after losses, the opposite of martingale. Evidence: **(A)** that martingale has no edge; **(D)** for any claim otherwise.

**Related:** → 10.30 Martingale & averaging down · → 12.22 Losing streaks · → 12.25 Kelly · → 16.20 Martingale & grid robots

---

## 35.38 — Grid + hedge systems and "sure-fire" hedge EAs

**Level:** 🟡 Intermediate

**What it is:** **Grid** systems place orders at fixed price intervals (e.g. every $5) and take small profits as price oscillates. **Grid + hedge** versions also open opposite positions when the grid gets stretched, then try to "unlock" later (a combination of 35.12 and 35.36). Sold as "no stop-loss, never loses" EAs.

**What it's used for:** Marketed as automated income for small accounts. You need to understand it to spot it in EA marketplaces and copy-trading feeds, and to avoid it.

**How to use it (worked example of the averaging grid):**
1. Buy 10 oz at 3,700 and another 10 oz every $5 lower, each with a $5 take-profit, no stop.
2. In a range, each bounce closes trades for +$50 each: lots of small wins.
3. If gold falls N levels without bouncing, the open loss is 10 × 5 × (1 + 2 + … + N) = **$25 × N × (N + 1)**:
   - N = 10 ($50 fall): **−$2,750**
   - N = 20 ($100 fall, about 2.7%, roughly two or three normal daily ranges): **−$10,500**
4. Losses grow with the **square** of the distance; wins grow linearly with time.
5. On a $10,000 account at UK 20:1, margin runs out after about 4–5 levels (at N = 5 the grid holds 60 oz, needing 60 × 3,700 × 5% = $11,100 of margin against equity of $10,000 − $750 = $9,250); at offshore leverage the grid keeps adding, and a $100 trend wipes the account out.
6. The "hedge" add-on locks the stack with an opposite position at some point: that freezes the loss (35.12) and adds financing on both legs, then any "unlock" is a new directional bet with a large position.

**Why sellers market them:**
- **Smooth equity curves:** high win rates and small, steady gains look like skill until the tail event.
- **Short or cherry-picked backtests** that avoid trends; low-quality tick data; ignored spreads, swaps and slippage (→ 11.16–11.19, 16.19).
- **Survivorship:** sellers run many accounts and promote the survivors (→ 11.9).
- **Volume rebates:** many EA vendors and signal providers are also introducing brokers paid per lot traded; grid and hedge systems generate a lot of volume whatever the outcome.
- **Subscriptions:** revenue arrives monthly, blow-ups come later.

**Why it's good:** Nothing as an edge. Some grid logic (scaling into a **planned** position with a hard total stop) can be legitimate if the total risk is capped (→ 12.26).

**Why it's bad / risks:** Unlimited loss without a stop; trending gold (e.g. the 2025–26 moves, → 15.23) is exactly what kills it; the FCA warns about trading robots and copy-trading products ⏳.

**Expert notes:** A useful test: write down the strategy's **worst-case loss if price trends 10% without a bounce**. If it's more than your account or has no answer, it's a ruin strategy. A 99% win rate with +$100 wins and −$10,000 losses has EV = 0.99 × 100 − 0.01 × 10,000 = **−$1** per trade before costs. Evidence rating for "grid + hedge never loses": **(D)**.

**Related:** → 10.29 Grid trading · → 16.19 EA/bot sellers & fake backtests · → 19.9 Why bought EAs fail · → 12.23 Risk of ruin

---

## 35.39 — Pairs and spread trades as hedged positions

**Level:** 🟠 Advanced

**What it is:** A **pairs** or **spread** trade is long one asset and short a related one. It's a hedged position: the shared risk (e.g. "precious metals up or down") is largely cancelled, leaving the **relative** move as the bet. Gold examples:
- **Gold/silver** (the ratio, → 14.6).
- **Gold vs miners** (GDX vs gold, → 10.25, 14.29).
- **Gold in GBP vs gold in USD**.
- **Calendar spreads** in futures (→ 30.24).

**What it's used for:** Trading a relative view with less exposure to the overall gold direction.

**How to use it (three sizing methods, illustrative gold/silver ratio 80: gold 3,700, silver 46.25):**
1. **Ratio (ounce) neutral:** short 1 oz gold, long 80 oz silver ($3,700 each side). If silver +10% (50.875) and gold +2% (3,774), the ratio falls to ≈ 74.2: gold leg −$74, silver leg +$370 → **+$296**.
2. **Volatility/beta neutral:** silver vol ≈ 1.78× gold's (32% vs 18%, assumed), so long ≈ $3,700 ÷ 1.78 ≈ **$2,080** of silver against $3,700 of gold. This makes each leg contribute similar risk; a dollar-neutral pair is effectively a leveraged silver bet.
3. **Regression (MV) hedge:** size by the beta from 35.22; best when the pair is cointegrated (→ 31.13, 31.14).
4. **Gold in GBP vs USD:** long N oz XAU/GBP and short N oz XAU/USD. Since XAU/GBP = XAU/USD ÷ GBP/USD, the gold price cancels and you're left with a **currency** position (effectively short GBP/USD, scaled by the gold price). Know that you're trading FX, not gold.
5. Set rules: entry z-score, exit z-score, a **stop** on the spread, and a time stop (→ 14.29).

**Why it's good:** Lower directional risk; can profit in flat gold markets; teaches risk decomposition.

**Why it's bad / risks:** Two sets of costs and financing; spreads can trend for years (gold/silver ratio regimes, → 14.5); "hedged" pairs often carry hidden net beta; correlation breaks (→ 35.21).

**Expert notes:** Evidence: equity pairs trading earned profits historically that declined over time (Gatev, Goetzmann & Rouwenhorst, 2006) (B). For gold/silver ratio mean reversion, see 14.7 (B/C, regime-dependent). Professionals size pairs by **risk**, not money, and stop out when the cointegration relationship itself breaks (→ 31.19).

**Related:** → 14.29 Pairs mechanics · → 14.30 Pairs evidence · → 31.15 Stat-arb: gold vs silver · → 31.16 Gold vs miners

---

## 35.40 — Hedging, prop firms and multiple accounts

**Level:** 🟡 Intermediate

**What it is:** Hedging rules in **funded/prop challenges** and across **multiple broker accounts**:
- Many retail prop firms **prohibit** opposite positions on the same instrument within an account, and almost all prohibit **cross-account hedging** (long on one challenge, short on another, at the same or different firms, so one is guaranteed to pass) ⏳ (→ 33.9, 33.28).
- Some brokers' terms ban hedging between accounts or with other brokers when combined with bonuses or latency-arbitrage behaviour.

**What it's used for:** Avoiding breaches that void payouts or close accounts.

**How to use it:**
1. Read the firm's prohibited-strategies list before trading (→ 33.26).
2. Assume "hedging", "grid", "martingale", "group trading" and "copying between accounts" are banned unless explicitly allowed.
3. Never run the same EA in opposite directions across accounts.

**Why it's good:** Firms ban these because they are **not risk reduction**: cross-account hedging just splits a coin flip between accounts and transfers losses to the firm or broker.

**Why it's bad / risks:** Payout denial and account termination (→ 33.22). The economics: two challenge fees and double costs for one outcome.

**Expert notes:** Cross-account "hedging" is a bet on the **rules** (one account passes, the other fails), not on the market. Firms detect it by correlating trade timestamps and IP/device data. Evidence that it's a sustainable edge: **(D)**.

**Related:** → 33.9 Prohibited strategies · → 33.28 Multiple accounts & cross-firm hedging · → 16.18 Prop-firm challenges · → 33.22 Payout denials

---

## 35.41 — Common hedging mistakes

**Level:** 🔵 Beginner

**What it is:** The errors that turn hedges into losses, in rough order of how often retail traders make them.

**What it's used for:** A self-check before and during any hedge.

**How to use it:** Check yourself against each:
1. **Hedging a trade instead of closing it** (→ 35.2, 35.12).
2. **Locking a loss** and paying financing on both legs (→ 35.11).
3. **Mismatched units:** ounces vs lots vs £/pt vs contracts (→ 35.3).
4. **Forgetting the currency leg** of a GBP holding (→ 35.18).
5. **Over-hedging** (HR > 1): you're now short gold.
6. **Cross-hedges with low R²** (→ 35.22).
7. **Trusting a correlation from calm periods** (→ 35.21).
8. **No cash for margin calls** on the hedge while the other leg's gain is unrealised (→ 35.16, 35.35).
9. **Forgetting to remove the hedge** after the event or window; it quietly becomes a short position.
10. **Paying for insurance after the shock**, when implied vol is highest (→ 35.14).
11. **Ignoring tax asymmetry** (→ 35.19).
12. **Buying a "hedging" EA** (→ 35.36–35.38).
13. **Selling options inside a hedge** without understanding the extra risk (Ashanti, → 35.35).
14. **Rolling futures hedges late** into delivery periods (→ 35.16).
15. **Hedging out of fear** right after a loss (→ 13.15 Tilt).

**Why it's good:** Most hedging losses come from these 15 items, not from markets.

**Why it's bad / risks:** A checklist only works if you use it before opening the hedge.

**Expert notes:** Professional risk desks require a written **hedge designation**: what is hedged, the instrument, the ratio, the horizon, the effectiveness test and the exit. Copy that habit (→ 35.42).

**Related:** → 35.42 Hedging policy · → 20.11 Pre-trade checklist · → 13.21 Rules & pre-commitment · → 12.35 Risk plan template

---

## 35.42 — Your hedging policy & checklist

**Level:** 🟡 Intermediate

**What it is:** A short written policy that decides **in advance** when and how you hedge, so you don't improvise under stress.

**What it's used for:** Consistency, fewer emotional hedges, and a record for tax and review.

**How to use it (template):**

**A. Decide whether to hedge**
1. What exactly is the exposure (instrument, size in oz, value in £)?
2. What risk, and over what window?
3. Is closing or reducing cheaper and simpler? If yes, **do that** (→ 35.2).
4. Is the position small enough to ride the worst plausible move unhedged? If yes, don't hedge.

**B. Design the hedge**
5. Instrument: stop/GSLO, put, collar, short future, short spread bet, GBP hedge, or none.
6. Hedge ratio in **money per $1 move**, and in **£** for GBP holdings (→ 35.3, 35.18).
7. Full cost: spread, financing, premium, roll, lost upside (→ 35.5).
8. Cash reserve for margin calls: at least the loss from a plausible adverse move (e.g. 10–15% for a long-dated hedge).
9. Tax treatment of both legs (→ 35.19).
10. Basis risks: premium, currency, futures basis, cross-hedge R² (→ 35.4, 35.22).

**C. Run it**
11. Write the exit rule for the **hedge** (date, event passed, price level).
12. Set calendar reminders for expiries, rolls and first notice days.
13. Rebalance rule (bands, → 35.23).

**D. Review**
14. Log: purpose, cost, outcome of hedged vs unhedged path.
15. Quarterly: did hedges reduce drawdowns enough to justify their cost (→ 20.17)?

**Simple default policy for a UK retail trader:**
- **Trades** (CFD/spread bet): no hedging; use size and stops; close instead.
- **Events/weekends:** reduce size or go flat; use GSLOs or a short-dated option only when the position must stay on.
- **Long-term holding** (coins/ISA): hold a size you can live with; consider a temporary short spread bet (exempt holdings) or a put/collar for specific windows; consider GBP-hedged ETCs if currency risk bothers you.
- **Never:** locking, zone recovery, martingale, grid + hedge, cross-account hedging.

**Why it's good:** Turns hedging into a planned, measurable decision.

**Why it's bad / risks:** A policy can become an excuse for complexity. Keep it to one page.

**Expert notes:** Companies call this a **hedging policy**, approved by the board, with limits on instruments, maximum hedge ratios and tenors. A miner's policy might allow hedging up to a fixed share of the next two years' output; yours might allow a full hedge of your coin holding for at most 30 days a year. The principle is the same: decide calmly, execute mechanically, review honestly.

**Related:** → 12.35 Risk plan template · → 20.10 Trade plan template · → 20.23 Weekend SOP · → 35.41 Common mistakes
