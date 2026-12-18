# 12 — Risk management & position sizing

> How to decide how much to risk, how big each gold position should be, and how to make sure no single trade, bad day, gap or broker failure can knock you out of the game. Covers risk per trade, sizing formulas for spot, ETFs, CFDs, spread bets (£ per point) and futures, ATR stops, volatility targeting, leverage and margin maths, gap and weekend risk, correlation, loss limits, drawdown and ruin maths, Kelly, scaling, pyramiding, trailing stops, hedging, GBP currency risk, counterparty risk, tail events, and a complete fill-in risk plan.
> **Not financial advice.** Leveraged gold products (CFDs, spread bets, futures) can lose you money far faster than the underlying price moves, and most retail CFD accounts lose money. Good risk management cannot create an edge (→ 22), it only keeps you alive long enough to find out whether you have one.

**Contents**
12.1 Why risk management comes first · 12.2 Risk capital: money you can afford to lose · 12.3 "R": defining risk per trade · 12.4 Choosing your risk-per-trade % · 12.5 The core position-size formula · 12.6 Sizing unleveraged positions (physical, ETFs/ETCs) · 12.7 Sizing CFDs (ounces and lots) · 12.8 Sizing spread bets (£ per point) · 12.9 Sizing futures (GC, MGC, 1OZ) · 12.10 Where to put the stop · 12.11 ATR-based stops and sizing · 12.12 Volatility targeting · 12.13 Leverage and effective leverage · 12.14 Margin, margin calls and close-out maths · 12.15 Slippage, news spikes and execution risk · 12.16 Gap and weekend risk · 12.17 Guaranteed stops · 12.18 Holding costs as a risk · 12.19 Correlation and portfolio heat · 12.20 Daily, weekly and monthly loss limits · 12.21 Drawdown and recovery maths · 12.22 Losing streaks: what to expect · 12.23 Risk of ruin · 12.24 Reward-to-risk and expectancy · 12.25 Kelly and fractional Kelly · 12.26 Scaling in and scaling out · 12.27 Pyramiding · 12.28 Trailing stops · 12.29 Time stops · 12.30 Hedging · 12.31 Currency risk for GBP traders · 12.32 Broker and counterparty risk · 12.33 Tail-risk events in gold · 12.34 Operational and technology risk · 12.35 A complete risk plan template

---

## 12.1 — Why risk management comes first

**Level:** 🟢 Zero

**What it is:** Risk management is the set of rules that control *how much you can lose*: per trade, per day, per week, and in total. Position sizing (how big each trade is) is its main tool.

**What it's used for:** Survival. A trader with a small genuine edge and tight risk control can compound over years. A trader with a good strategy and no risk control usually blows up in the first bad streak, because one oversized loss wipes out months of gains.

**How to use it:**
1. Accept the maths first: losses hurt more than gains help. A 50% loss needs a 100% gain to recover (→ 12.21).
2. Decide your limits *before* you trade and write them down (template in → 12.35).
3. Size every trade from the stop, not from how confident you feel (→ 12.5).
4. Cap total open risk (→ 12.19) and daily/weekly losses (→ 12.20).
5. Review limits monthly, not mid-trade.

Worked example: two traders each start with £10,000 and hit the same 10-trade losing streak. Trader A risks 1% per trade: 0.99¹⁰ ≈ 0.904, so they're down about 9.6% (balance ≈ £9,044). Trader B risks 10%: 0.9¹⁰ ≈ 0.349, so they're down about 65% (≈ £3,487) and now need a +187% gain to get back.

**Why it's good:** It's the only part of trading you fully control. You can't control whether gold goes up after CPI. You *can* control how much you lose if it doesn't.

**Why it's bad / risks:** Rules feel restrictive when you're on a hot streak, and people abandon them exactly when the next loss arrives. Risk rules also can't rescue a strategy with negative expectancy: small losses are still losses.

**Expert notes:** Professional prop and fund risk managers think in terms of *drawdown budgets*: "This book may lose X% before it's cut." Retail traders should do the same. The evidence on retail outcomes (→ 13.2) suggests most losses come from over-leverage and over-trading, not from picking the wrong direction once.

**Related:** → 12.5 The core position-size formula · → 12.21 Drawdown maths · → 13.21 Rules-based trading · → 22 Edges & realistic expectations

---

## 12.2 — Risk capital: money you can afford to lose

**Level:** 🟢 Zero

**What it is:** *Risk capital* is money you could lose completely without it affecting your rent, bills, debts, emergency fund or pension. It's the only money that should go into leveraged gold trading.

**What it's used for:** It sets the size of your trading account, which sets everything else (risk per trade, position size, loss limits).

**How to use it:**
1. List essentials: 3–6 months' living costs as an emergency fund in cash, high-interest debt paid off, pension contributions on track.
2. What's left over and genuinely spare is your maximum risk capital.
3. Split it: e.g. keep 50% in a separate savings account and fund the broker with the other 50%. If you blow the first half, you must stop and review before touching the second (→ 13.28).
4. Never borrow, use credit cards, or "top up" after losses to trade.

Example: a UK trader earns £2,400/month net, has a £9,000 emergency fund and £6,000 spare. They put £3,000 into a spread-betting account and hold £3,000 back. At 1% risk, each trade risks £30.

**Why it's good:** Losing money you can afford to lose is a lesson. Losing money you can't afford is a crisis, and crisis thinking produces revenge trading (→ 13.14).

**Why it's bad / risks:** Small accounts tempt people into oversized leverage to make "meaningful" money. £30 risk per trade feels pointless, so they risk £300. That's how small accounts die. Accept that early on your goal is *learning cheaply*, not income.

**Expert notes:** If you'd be upset losing the whole account, it's too big. The FCA's retail CFD rules include negative balance protection (→ 12.14), so for retail CFD and spread-bet accounts you can't lose more than the account balance, but futures accounts can go negative and you owe the difference. Physical gold or an unleveraged ETC (→ 3) is the right home for long-term "savings gold". Keep it in a separate account from trading money.

**Related:** → 12.35 Risk plan template · → 13.29 Gambling harm warning signs · → 3 Ways to own & trade gold

---

## 12.3 — "R": defining risk per trade

**Level:** 🔵 Beginner

**What it is:** **R** is the amount of money you lose if your stop is hit on a trade. If you risk £50, then 1R = £50. A trade that makes £150 is +3R; one stopped out is −1R. Results in R-multiples let you compare trades of different sizes.

**What it's used for:** Sizing, journaling and measuring performance. "I made £400 this month" tells you little. "I made +6.2R over 31 trades" tells you your system's edge regardless of account size.

**How to use it:**
1. Before entering, set the stop (→ 12.10).
2. R = (entry − stop) × position size, in account currency, plus expected costs (spread, commission).
3. Log every result as an R-multiple: result ÷ planned R.
4. Track average R per trade (expectancy, → 12.24).

Example: Long spot gold at $3,700 with a stop at $3,670 via a spread bet at £3/point (1 point = $1, check your broker). R = 30 × £3 = £90. Exit at $3,760: +60 points × £3 = £180 = +2R. If slippage stops you out at $3,664, the loss is 36 × £3 = £108 = −1.2R. That extra −0.2R is real and should be logged.

**Why it's good:** It strips out account size and emotion, makes systems comparable, and exposes hidden problems (e.g. average loss −1.4R means your stops slip or you move them).

**Why it's bad / risks:** R only means something if the stop is real. Trades without stops have undefined R. "Mental stops" usually turn into −3R or worse. R also ignores open risk on trades whose stop is far away.

**Expert notes:** Van K. Tharp popularised R-multiples and "system quality" thinking in *Trade Your Way to Financial Freedom*. Professionals often track realised R per trade *and* MAE/MFE (maximum adverse/favourable excursion: how far a trade went against/for you before closing) to tune stops and targets (→ 11).

**Related:** → 12.5 Position-size formula · → 12.24 Expectancy · → 20.14 Post-trade journal template · → 11 Backtesting

---

## 12.4 — Choosing your risk-per-trade %

**Level:** 🔵 Beginner

**What it is:** The percentage of your current account you're willing to lose on one trade if the stop is hit.

**What it's used for:** It's the main dial controlling how fast your account can grow *and* how fast it can shrink.

**How to use it:**
1. Beginners and anyone without 100+ logged trades: **0.25–0.5%**.
2. Proven, consistent system with stable stats: **0.5–1%**.
3. Experienced, multi-year profitable traders: rarely above **1–2%**.
4. Recalculate from *current* equity (fixed-fractional sizing). After losses, R shrinks automatically. After wins, it grows.
5. Reduce risk (e.g. halve it) during drawdowns beyond 10% (→ 12.20) and around high-impact events if you hold through them (→ 20.20).

Example: £8,000 account. At 0.5%, R = £40. After a drawdown to £7,000, R = £35. After growing to £10,000, R = £50.

Table — balance after N consecutive full losses:
| Risk/trade | 5 losses | 10 losses | 20 losses |
|---|---|---|---|
| 0.5% | 97.5% | 95.1% | 90.5% |
| 1% | 95.1% | 90.4% | 81.8% |
| 2% | 90.4% | 81.7% | 66.8% |
| 5% | 77.4% | 59.9% | 35.8% |

**Why it's good:** Small fixed percentages make ruin very unlikely and keep losing streaks emotionally tolerable.

**Why it's bad / risks:** Very small risk on a very small account can make costs (spread, minimum stake) a big share of R. If minimum size forces you above your % limit, *skip the trade or widen the account*, don't break the rule.

**Expert notes:** The "1–2% rule" is a rule of thumb, not a law. The right number depends on win rate, payoff and correlation (→ 12.25 Kelly gives a mathematical ceiling). Many professional discretionary traders risk well under 1% per idea. Prop-firm "challenges" often cap daily loss around 4–5% and total drawdown around 8–10% ⏳, which forces sub-1% risk in practice.

**Related:** → 12.20 Loss limits · → 12.25 Kelly · → 12.22 Losing streaks

---

## 12.5 — The core position-size formula

**Level:** 🔵 Beginner

**What it is:** One formula works for every instrument:

**Position size = Risk amount ÷ (Stop distance × Value per unit of price move)**

where *risk amount* = account × risk %, *stop distance* = |entry − stop| in price units, and *value per unit* is how much one unit of your position gains or loses per $1 move in gold (or per point).

**What it's used for:** Turning "I'll risk 1%" into an exact stake, lot size or contract count.

**How to use it:**
1. Account equity: £10,000. Risk: 1% → £100.
2. Entry $3,700, stop $3,670 → stop distance $30.
3. Find value per unit for your product (→ 12.6–12.9), convert to GBP if needed.
4. Divide. Round **down**, never up.
5. Subtract costs: if the spread is 0.4 points, your real risk is (30 + 0.4) × size. For tight stops, include it in the stop distance.
6. Check the margin required and effective leverage (→ 12.13) as a sanity check.

Quick reference, same £100 risk, $30 stop, assuming GBP/USD = 1.30 (illustrative):
| Product | Value per $1 move | Size | Actual risk |
|---|---|---|---|
| Spread bet | £x per point | £3.33 → **£3.30/pt** | £99 |
| CFD (oz) | $1 per oz | $130 ÷ 30 = 4.33 → **4 oz** | $120 ≈ £92 |
| Micro gold future (MGC) | $10 per contract | $130 ÷ $300 = 0.43 → **0 contracts** | too big |

**Why it's good:** Risk stays constant whether the stop is $8 or $80 away. Wide stops get smaller positions, tight stops get bigger ones.

**Why it's bad / risks:** It assumes the stop gets filled at the stop price. Gaps, news spikes and weekend opens break that assumption (→ 12.15, 12.16). Tight stops produce large positions, so a small slip costs many R.

**Expert notes:** Build this into a spreadsheet or your platform's position-size calculator, and never size "by feel". Pros also cap *notional* (e.g. no single gold position above 3× account equity), so a gap can't do catastrophic damage even when the formula says "go big" because the stop is tight.

**Related:** → 12.7 CFDs · → 12.8 Spread bets · → 12.9 Futures · → 12.13 Effective leverage

---

## 12.6 — Sizing unleveraged positions (physical gold, ETFs/ETCs)

**Level:** 🔵 Beginner

**What it is:** With physical bars or coins, or an unleveraged exchange-traded commodity (ETC) or ETF holding gold, you pay the full value up front. There's no margin call, but you can still lose a lot if gold falls.

**What it's used for:** Long-term holdings, ISA/SIPP gold exposure, and swing trades without leverage.

**How to use it:**
*For long-term allocation (no stop):*
1. Treat the whole position as at risk to a historically severe drawdown. Gold fell about 45% from its September 2011 high (~$1,920) to its December 2015 low (~$1,050), and roughly two-thirds from the 1980 peak to the 1999 low in nominal terms.
2. Size so that a 40–50% fall is survivable. Example: if a £20,000 portfolio can tolerate a £3,000 loss from gold, position ≤ £3,000 ÷ 0.45 ≈ £6,667.

*For an ETC trade with a stop:*
1. Account £10,000, risk 1% = £100.
2. Illustrative ETC price £48.00, stop £46.56 (−3%), risk per share £1.44.
3. Shares = 100 ÷ 1.44 = 69.4 → **69 shares**, cost 69 × £48 = £3,312.
4. Loss at stop = 69 × £1.44 = £99.36, plus dealing fees and spread.

**Why it's good:** No margin call, no overnight funding, no negative balance. You can hold through volatility. Physical gold has no counterparty risk if you hold it yourself (though storage/theft risk replaces it).

**Why it's bad / risks:** Physical has wide buy/sell spreads (often several % on small coins and bars), so tight stops make no sense. ETC sizes are limited by cash, so you can't over-leverage, but you can still over-allocate. Most UK gold ETCs trade in GBP and USD lines, and your GBP return includes the GBP/USD move (→ 12.31).

**Expert notes:** For allocations, many institutional frameworks size by *volatility contribution* rather than £ amount (→ 12.12). Gold's long-run annualised volatility has typically been in the mid-teens %, which is lower than many single stocks but far from "safe" over 1–3 years. UK-legal-tender coins (Sovereigns, Britannias) are CGT-exempt (→ 17), which affects after-tax risk/return.

**Related:** → 3 Ways to own & trade gold · → 12.31 Currency risk · → 17 UK tax & law

---

## 12.7 — Sizing CFDs (ounces and lots)

**Level:** 🟡 Intermediate

**What it is:** A gold CFD (contract for difference) pays the difference between your entry and exit price, multiplied by your size in ounces. On MT4/MT5-style platforms, gold (XAUUSD) is usually quoted per ounce and **1 standard lot = 100 oz**, so 0.01 lot = 1 oz. Check your broker's contract spec, because some use 10 oz or other lot sizes. P&L is in USD and gets converted to GBP.

**What it's used for:** Short-term leveraged trading on platforms like MT4/MT5, cTrader or broker web platforms (→ 4).

**How to use it:**
1. Account £10,000, risk 1% = £100. GBP/USD 1.30 (illustrative) → risk = $130.
2. Entry $3,700, stop $3,670 → $30 per oz.
3. Ounces = 130 ÷ 30 = 4.33 → round down to **4 oz = 0.04 lots**.
4. Actual risk = 4 × $30 = $120 ≈ £92.31.
5. Notional = 4 × $3,700 = $14,800 ≈ £11,385. At the FCA retail 5% margin for gold (20:1) ⏳, margin = $740 ≈ £569.
6. Effective leverage = £11,385 ÷ £10,000 ≈ 1.14× (→ 12.13).

**Why it's good:** Granular sizing (down to 1 oz at many brokers), short selling as easy as buying, and retail negative balance protection (→ 12.14).

**Why it's bad / risks:**
- Overnight funding is charged every night you hold (→ 12.18).
- If your account is in GBP, USD P&L is converted, often with a fee (→ 12.31).
- Retail CFD providers must publish the % of their retail accounts that lose money. These figures are usually well above 50% (→ 13.2) ⏳.
- "Lots" hide notional size. 1 lot of gold at $3,700 is $370,000 of exposure, and many beginners don't realise this.

**Expert notes:** CFD gains are generally subject to Capital Gains Tax in the UK, and losses can usually be offset (→ 17). Brokers may impose stricter margin than the FCA minimum and can change margin during volatile periods ⏳. Always check: contract size, min/max trade size, margin %, swap rates, trading hours and stop-out level in the product's spec sheet.

**Related:** → 12.5 Formula · → 12.14 Margin maths · → 4 Brokers & costs · → 3 Instruments

---

## 12.8 — Sizing spread bets (£ per point)

**Level:** 🟡 Intermediate

**What it is:** A UK spread bet is a leveraged bet on price movement, staked in **£ per point**. If you bet £2/point and gold moves 25 points your way, you make £50. For most UK individuals, spread-bet profits are currently free of Capital Gains Tax and stamp duty, because HMRC treats them as betting (→ 17) ⏳.

**What it's used for:** The most common way UK retail traders take leveraged gold exposure.

**How to use it:**
1. **Find out what a "point" is on your broker.** Many quote spot gold so that 1 point = $1.00 move in the gold price, but some use $0.10 or $0.01. Getting this wrong makes you 10× or 100× too big.
2. Account £10,000, risk 1% = £100.
3. Entry 3,700, stop 3,670 → 30 points.
4. Stake = £100 ÷ 30 = £3.33 → round down to **£3.30/point**.
5. Max loss at stop = 30 × £3.30 = £99.
6. Notional exposure = stake × price = £3.30 × 3,700 = **£12,210**. At 5% margin ⏳, margin ≈ £610.50. Effective leverage ≈ 1.22×.
7. P&L is in GBP per point, so there's no FX conversion on P&L, even though gold is priced in USD.

Second example, ATR stop of 75 points: £100 ÷ 75 = £1.33 → £1.30/pt, max loss £97.50.

**Why it's good:** Simple GBP maths, small minimum stakes at many providers, tax treatment favourable for most individuals, and negative balance protection for retail clients.

**Why it's bad / risks:**
- Losses aren't tax-deductible (the flip side of tax-free gains).
- Funding charges on rolling daily bets, or wider spreads on dated/quarterly bets (→ 12.18).
- Spread bets are FCA-regulated financial products, so they aren't covered by GAMSTOP self-exclusion (→ 13.30).
- It's dangerously easy to type "£30" when you meant "£3".

**Expert notes:** The £/pt stake *is* your exposure per $1 move. A useful sanity check: stake × gold price = notional. If notional exceeds ~3× your account for a single position, ask why. Some brokers quote dated futures-based gold bets alongside "spot" (rolling daily) ones. They have different spreads and points, so size each separately.

**Related:** → 12.5 Formula · → 3 Instruments · → 17 UK tax & law · → 4 Brokers & costs

---

## 12.9 — Sizing futures (GC, MGC, 1OZ)

**Level:** 🟠 Advanced

**What it is:** Exchange-traded gold futures on CME's COMEX:
- **GC (Gold):** 100 troy oz. Tick $0.10 = $10. **$1 move = $100 per contract.**
- **MGC (Micro Gold):** 10 oz. Tick $0.10 = $1. **$1 move = $10 per contract.**
- **1OZ (1-Ounce Gold):** 1 oz. **$1 move ≈ $1 per contract** (check current spec).
Margin is set by CME and your broker, and changes often. As of mid-2026, CME listed GC initial margin around $20,000 and MGC around $2,000 per contract ⏳.

**What it's used for:** Professional-grade, centrally cleared, transparent gold exposure with near-24-hour trading.

**How to use it:**
1. Account £10,000 (≈ $13,000 at 1.30), risk 1% = $130.
2. Stop $30. Per-contract risk: GC $3,000, MGC $300, 1OZ $30.
3. GC: 130 ÷ 3,000 = 0.04 → **can't trade**. MGC: 0.43 → **can't trade**. 1OZ: 130 ÷ 30 = 4.3 → **4 contracts** (risk $120).
4. For one MGC at a $30 stop and 1% risk, you'd need $30,000 equity (≈ £23,077). For one GC, about $300,000.
5. Or tighten the stop: one MGC with $130 risk allows a $13 stop. Only do this if $13 is a *sensible* stop for your setup (→ 12.10), not just to fit the size.

**Why it's good:** Exchange-cleared, deep liquidity, transparent pricing, no dealer marking its own book.

**Why it's bad / risks:**
- **No negative balance protection.** A gap through your stop can leave you owing the broker.
- Contracts expire. You must roll or exit before first notice/delivery (→ 3, 8).
- Lumpy sizing: one GC is a huge position for a retail account.
- In the UK, futures gains are generally CGT-taxable (→ 17).

**Expert notes:** CME raises margins in volatile periods. Big hikes in 2011 (silver especially) forced leveraged longs out and accelerated falls. Professionals hold extra cash well above initial margin. A common rule is keeping margin used ≤ 20–30% of equity. Micro and 1-oz contracts have made futures accessible, but liquidity is thinner than GC outside main hours.

**Related:** → 3 Instruments · → 8 Sessions & microstructure · → 12.14 Margin maths · → 2 Market structure

---

## 12.10 — Where to put the stop

**Level:** 🔵 Beginner

**What it is:** A **stop-loss** is a pre-placed order that closes your trade at a set price if the market moves against you. The key idea: the stop marks the price where your *trade idea is proven wrong* (the invalidation point), not the amount you're "comfortable" losing.

**What it's used for:** Defining R (→ 12.3) and making sizing possible.

**How to use it:**
1. Identify the structure your idea depends on: a swing low for a long, a broken range, a moving average, a level (→ 7).
2. Put the stop *beyond* it, with a buffer for noise: e.g. 0.3–0.5× ATR (→ 12.11) below the swing low.
3. Avoid obvious round numbers ($3,700.00). Many stops cluster there and get "run". Use $3,693 rather than $3,700.
4. Then size the position from that distance (→ 12.5). If the size comes out too small to be worthwhile, skip the trade. Don't move the stop closer.
5. Never widen a stop once in the trade (you can tighten it).

Example: Gold pulls back to support at $3,705 with a swing low at $3,688. ATR(14, H1) = $9. Stop = 3,688 − 0.5 × 9 = **$3,683.5**. Entry $3,710 → stop distance $26.5.

**Why it's good:** Structure-based stops are logical, so when they're hit the idea really was wrong. That makes losses easier to accept.

**Why it's bad / risks:** Gold is famous for spiking through obvious levels before reversing (liquidity sweeps, → 8). Too tight and you'll be stopped by noise. Too wide and positions get tiny. Stops can't protect you from gaps (→ 12.16).

**Expert notes:** Fixed-£ stops ("I always risk £50 = 10 points") ignore volatility and are among the weakest choices. Evidence from backtests generally favours volatility-scaled stops for trend systems (→ 11), but the "best" multiple is strategy-specific and easy to overfit. Test stop placement with MAE data from your own journal.

**Related:** → 12.11 ATR stops · → 7 Technical analysis · → 8 Liquidity & microstructure

---

## 12.11 — ATR-based stops and sizing

**Level:** 🟡 Intermediate

**What it is:** **ATR (Average True Range)**, by J. Welles Wilder (1978), is the average size of a bar's full range, including gaps, over N bars (usually 14). It measures how much gold typically moves per bar on your timeframe.

**What it's used for:** Setting stops that adapt to current volatility, and sizing so that risk stays constant whether gold is calm or wild.

**How to use it:**
1. Read ATR(14) on your trading timeframe. Say daily ATR = $55 (about 1.5% of a $3,700 price).
2. Choose a multiple, e.g. 1.5× ATR for swing trades: stop distance = 1.5 × 55 = **$82.50**.
3. Risk £100 on a spread bet: £100 ÷ 82.5 = £1.21 → **£1.20/pt** (max loss £99).
4. CFD at GBP/USD 1.30: $130 ÷ 82.5 = 1.58 oz → **1 oz** if the broker only allows whole ounces (risk $82.50 ≈ £63). Some brokers allow 0.1 oz steps. Check.
5. When volatility doubles (ATR $110), the stop widens to $165 and size halves automatically.

Typical multiples (rules of thumb, test them): intraday 1–2× ATR of the entry timeframe; swing 1.5–3× daily ATR; trend-following trailing stops 3× ATR (→ 12.28).

**Why it's good:** Your stop isn't inside normal noise, and position size shrinks when gold gets dangerous (e.g. around FOMC, wars, crashes).

**Why it's bad / risks:** ATR is backward-looking. It lags sudden regime changes, so the first big spike day is already past when ATR catches up. Event days inflate ATR temporarily. ATR on very low timeframes in thin hours (late US/early Asia) can be tiny and give unrealistically tight stops.

**Expert notes:** Combine ATR with structure: put the stop beyond the swing level *and* at least ~1× ATR away. The Turtle Traders (1980s) famously sized positions so that one ATR ("N") move equalled 1% of equity, which is effectively volatility-normalised sizing. Many systematic CTAs still use variants of this.

**Related:** → 12.10 Stop placement · → 12.12 Volatility targeting · → 12.28 Trailing stops · → 7 Technical analysis

---

## 12.12 — Volatility targeting

**Level:** 🟠 Advanced

**What it is:** Sizing positions so that the *expected volatility* of each position (or the whole portfolio) is roughly constant, e.g. "my gold position should contribute 10% annualised volatility to my account."

**What it's used for:** Portfolio-level control, especially for longer-term or systematic traders who hold gold alongside other markets.

**How to use it:**
1. Estimate gold's current annualised volatility, e.g. the standard deviation of daily returns over 20–60 days × √252. Suppose that comes to **18%**.
2. Choose a target volatility for the gold position: say **10%** of account.
3. Notional = account × (target vol ÷ gold vol) = £10,000 × (0.10 ÷ 0.18) = **£5,556**.
4. As a spread bet: £5,556 ÷ 3,700 ≈ £1.50/pt.
5. Rebalance when volatility changes materially (e.g. ±20%), not daily, to save costs.
6. Daily vol of the position ≈ 10% ÷ √252 ≈ 0.63% of account ≈ £63 per typical day.

**Why it's good:** Research on equities and multi-asset portfolios has found that volatility-managed portfolios can improve risk-adjusted returns in some periods. Moreira & Muir (2017) is a well-known study, though later papers dispute how robust and implementable this is. It also naturally cuts exposure in crises, when volatility spikes.

**Why it's bad / risks:** Volatility spikes *after* the first shock, so you're still hit by the opening move. Vol targeting can force selling into lows and buying into calm tops. Estimates from short windows are noisy.

**Expert notes:** Many CTAs and risk-parity funds use vol targeting. Their collective de-risking can *amplify* moves in gold during liquidity crises, e.g. March 2020, when gold fell sharply alongside stocks before recovering (→ 15). For discretionary traders, a simpler version is "risk per trade fixed in R, stops in ATR" (→ 12.11), which achieves much the same thing.

**Related:** → 12.11 ATR stops · → 12.19 Portfolio heat · → 11 Quant research

---

## 12.13 — Leverage and effective leverage

**Level:** 🔵 Beginner

**What it is:**
- **Leverage** means controlling a bigger position than the cash you put up. Under FCA rules for retail clients, gold CFDs/spread bets are capped at **20:1** (5% margin) ⏳.
- **Maximum leverage** is what the broker allows. **Effective leverage** is what you're actually using: total notional exposure ÷ account equity.

**What it's used for:** Understanding how a % move in gold translates into a % move in your account.

**How to use it:**
1. Effective leverage = (stake × price) ÷ equity for spread bets, or (oz × price, converted to GBP) ÷ equity for CFDs.
2. Account % change ≈ effective leverage × gold % change.
3. Example: £10,000 account, £10/pt spread bet at 3,700 → notional £37,000 → **3.7×**. A 2% gold move ($74) = £740 = 7.4% of the account.
4. Same account at £50/pt → notional £185,000 → **18.5×**. A 2% move = £3,700 = 37% of the account. A 5.4% move against you wipes out the whole account.
5. Rule of thumb: keep *total* effective leverage across all positions under ~3–5× for swing trading, and lower if you hold over weekends.

**Why it's good:** Leverage lets small accounts take meaningful exposure without tying up all their capital, and lets you short easily.

**Why it's bad / risks:** Leverage doesn't change the *odds*, it scales both wins and losses, and costs (funding is charged on full notional, → 12.18). The 20:1 cap is a maximum, not a recommendation. Gold has moved more than 5% in a single day on several occasions (e.g. 15 April 2013, → 12.33), so 20× effective leverage can wipe out an account in one session.

**Expert notes:** Correct sizing from the stop (→ 12.5) usually produces modest effective leverage (1–3×). If your calculation gives 10×+, your stop is probably very tight, which means slippage risk (→ 12.15). Professional clients can access higher leverage but lose FCA retail protections, including negative balance protection. Be very wary of anyone encouraging you to "opt up" to professional status (→ 16).

**Related:** → 12.14 Margin maths · → 12.7 CFDs · → 12.8 Spread bets · → 4 Brokers

---

## 12.14 — Margin, margin calls and close-out maths

**Level:** 🟡 Intermediate

**What it is:**
- **Initial margin:** the deposit needed to open a position (5% of notional for retail gold CFDs/spread bets under FCA rules ⏳; brokers may require more).
- **Equity:** cash + open P&L.
- **Margin close-out rule:** FCA rules require a retail CFD provider to close positions when equity falls to **50% of the initial margin** required for open positions (brokers may act earlier) ⏳.
- **Negative balance protection:** retail CFD/spread-bet losses are capped at the funds in the CFD account (not futures).

**What it's used for:** Knowing exactly where the broker will force you out. That price is often *much* closer than beginners think.

**How to use it:**
1. Margin = notional × 5%. Close-out equity = 50% × margin.
2. Distance to close-out (in points) = (equity − close-out equity) ÷ stake.

*Example A, sensible:* £10,000 equity, £10/pt at 3,700 → notional £37,000, margin £1,850, close-out at equity £925. Loss allowed = £9,075 → 907.5 points → close-out near **2,792.5**. Your stop will act long before that.

*Example B, reckless:* £10,000 equity, £50/pt → notional £185,000, margin £9,250, close-out at £4,625. Loss allowed = £5,375 → **107.5 points**, a ~2.9% move. Gold can do that in an hour on a CPI release.

3. Always check the margin bar/level on your platform. Treat "margin level" alerts as a hard stop, not a prompt to deposit more.

**Why it's good:** Close-out rules and negative balance protection stop retail traders from owing money beyond their deposit (on CFDs/spread bets).

**Why it's bad / risks:** Forced close-outs happen at the worst price, often in a spike. Close-out is per *account*, so one losing gold position can force-close your other trades. Brokers can raise margin rates at short notice in volatile markets, which instantly raises your close-out level.

**Expert notes:** "Meeting a margin call" by depositing more money is usually the wrong decision: it's adding to a losing position with fresh cash. A professional habit: keep used margin under ~20–30% of equity so that margin rate hikes or overlapping positions never force liquidation. For futures, there's no negative balance protection, and the broker may liquidate and then bill you for any deficit.

**Related:** → 12.13 Leverage · → 12.16 Gap risk · → 12.32 Counterparty risk · → 4 Brokers

---

## 12.15 — Slippage, news spikes and execution risk

**Level:** 🟡 Intermediate

**What it is:** **Slippage** is the difference between the price you expected (your stop or entry) and the price you actually got. A normal stop becomes a *market order* once triggered, so it fills at the next available price. In fast markets that can be well beyond your stop.

**What it's used for:** Realistic sizing and deciding when not to have orders in the market.

**How to use it:**
1. Track slippage in your journal: planned stop vs actual fill (→ 20.14).
2. Budget for it. For intraday gold, add a slippage allowance to your stop distance when sizing (e.g. 10–20% of the stop in normal conditions, more around data).
3. Know the danger windows (UK times, → 20.2): US data at 13:30 (12:30 during the DST mismatch weeks in March and Oct/Nov), FOMC at 19:00, the daily close/rollover around 22:00–23:00 when liquidity is thin and spreads widen, and the Sunday open.
4. Around top-tier events, either be flat, reduce size, or accept wider effective risk (→ 20.20).
5. Prefer limit orders for entries. Stops must be market orders (or guaranteed, → 12.17) to ensure an exit.

Example: Short at 3,700, stop 3,715 (15 points), £6/pt = £90 risk. US CPI comes in soft, gold jumps $35 in seconds, and the stop fills at 3,731. Loss = 31 × £6 = £186 = **−2.07R**.

**Why it's good:** Knowing this lets you avoid the most common way "1% risk" becomes 3%.

**Why it's bad / risks:** Tight stops plus big size around news is the classic blow-up recipe. Spreads at rollover can widen many times over and trigger stops even without a real price move.

**Expert notes:** Retail CFD/spread-bet brokers fill from their own price feed, which mirrors the underlying market. Their spread widening in illiquid periods is real cost. Check whether your broker offers "price improvement" and what its order execution policy says (FCA best execution rules apply). Journaled slippage stats are one of the best ways to compare brokers (→ 4).

**Related:** → 12.16 Gap risk · → 12.17 Guaranteed stops · → 6 Economic calendar · → 8 Sessions & liquidity

---

## 12.16 — Gap and weekend risk

**Level:** 🟡 Intermediate

**What it is:** A **gap** is when price opens far from where it closed, with no trading in between. Spot gold CFDs typically shut for about an hour daily and over the weekend (roughly Friday 22:00 to Sunday 23:00 UK, varies by broker) ⏳. Big news over the weekend (wars, elections, central bank surprises) can make Monday open well beyond your stop.

**What it's used for:** Deciding whether to hold positions overnight and over weekends, and how big.

**How to use it:**
1. Assume a normal stop gives *no* protection against gaps. If a Monday gap is $60 and your stop was $20 away, you lose 3R.
2. Before Friday's close, ask: "Is there weekend event risk?" (G7/G20, elections, geopolitical escalation, OPEC, Chinese policy).
3. Options: close or reduce; hold at smaller size; use a guaranteed stop (→ 12.17); hedge with options (→ 12.30).
4. A practical rule: weekend size ≤ 50% of normal unless using guaranteed stops.
5. Holiday-thin sessions (Christmas–New Year, US Thanksgiving, Chinese New Year when Shanghai is shut, UK bank holidays) behave like mini-gap risks: lower liquidity, sudden spikes (→ 20.23).

Example: Long at 3,700, stop 3,680, £5/pt (R = £100). Over the weekend a ceasefire is announced and gold opens Monday at 3,640. The stop fills near 3,640: −60 × £5 = **−£300 = −3R**.

**Why it's good:** Planning for gaps turns a potential disaster into a known, capped cost.

**Why it's bad / risks:** Gaps can also be in your favour, so traders who close every Friday miss some moves. There's no free lunch: guaranteed stops cost premiums, smaller size means smaller wins.

**Expert notes:** Gold usually gaps less than single stocks, because COMEX/Globex trades nearly 24 hours, five days a week. But weekend gaps and thin Asian-session "flash" moves do happen. On 9 August 2021, gold dropped roughly $70–80 within minutes in thin early-Asian trade (→ 15). Notably, gold *rises* on many geopolitical shocks, so shorts are often more exposed to weekend gaps than longs.

**Related:** → 12.17 Guaranteed stops · → 12.33 Tail events · → 20.23 Weekend & holiday SOP · → 8 Sessions

---

## 12.17 — Guaranteed stops

**Level:** 🔵 Beginner

**What it is:** A **guaranteed stop-loss order (GSLO)** closes your trade at *exactly* your stop price, whatever happens: gaps, spikes, weekends. Many UK spread-bet/CFD brokers offer them for a premium, often charged only if the stop is triggered ⏳, and usually with a minimum distance from the current price.

**What it's used for:** Holding through weekends or major events with a truly capped loss, and for beginners learning without nasty surprises.

**How to use it:**
1. Check the broker's GSLO terms: premium (often a few points), minimum stop distance, whether it can be moved, and whether it's available on all gold products.
2. Include the premium in your risk: if the stop is 40 points and the premium is 0.6 points, R = 40.6 × stake.
3. Use it for weekend holds, around FOMC/NFP/CPI, or when trading during geopolitical crises.

Example: Long 3,700, GSLO at 3,660 (40 points), premium 0.6 pts, £2/pt. Max loss = 40.6 × £2 = **£81.20**, even if gold opens Monday at 3,580.

**Why it's good:** It's the only retail tool that truly removes gap risk. It turns tail risk into a fixed, known cost.

**Why it's bad / risks:** Premiums add up if you use them on every trade. Minimum distances may force wider stops (and so smaller size) than your strategy wants. Some brokers widen terms or suspend GSLOs in extreme conditions ⏳. A GSLO is only as good as the broker's ability to pay (→ 12.32).

**Expert notes:** Think of a GSLO as buying an option. For a swing trader holding through several weekends, compare the GSLO premium to the cost of a put option (→ 12.30), and to the simpler "just trade smaller" option. Guaranteed stops are a broker product. Futures exchanges don't offer them.

**Related:** → 12.16 Gap risk · → 12.30 Hedging · → 4 Brokers & costs

---

## 12.18 — Holding costs as a risk

**Level:** 🔵 Beginner

**What it is:** Costs you pay just for *keeping* a position open:
- **Overnight funding** (CFDs, rolling spread bets): a daily charge on notional, typically a benchmark rate (e.g. SOFR/SONIA) plus a broker markup ⏳. Gold also has a lease/forward rate component, so longs and shorts may *both* pay.
- **Futures roll costs**: rolling to the next contract. The futures curve usually prices in carry (interest cost minus lease rate).
- **ETC fees**: annual expense ratio (often ~0.1–0.4% for physical gold ETCs ⏳).
- **Physical storage and insurance** costs.

**What it's used for:** Deciding which instrument to use for which holding period, and including costs in expectancy (→ 12.24).

**How to use it:**
1. Find your broker's funding formula (product details page).
2. Daily cost ≈ notional × annual rate ÷ 365. Example (illustrative rate): £37,000 notional × 6.5% ÷ 365 ≈ **£6.59/day**, about £198/month, £2,400/year.
3. Compare: as R = £100, 30 days of funding costs ≈ 2R, which can wipe out a typical swing trade's profit.
4. Rule of thumb: rolling CFDs/spread bets for days to a couple of weeks; dated/quarterly bets or futures for weeks to months; ETCs or physical for long-term.

**Why it's good:** Knowing costs stops you holding leveraged positions "as investments" and bleeding slowly.

**Why it's bad / risks:** Funding is charged on full notional, not your margin, so it's effectively an interest rate on borrowed money. In higher-rate environments, long-term leveraged gold holds become expensive. Triple-swap days (often Wednesday on MT4/MT5 to cover the weekend) catch people out.

**Expert notes:** For long-term gold views, compare the all-in annual cost of a leveraged product against an ETC plus cash held elsewhere earning interest. The ETC route is usually much cheaper over a year. Read section 4 for UK broker cost comparisons.

**Related:** → 4 Brokers & costs · → 3 Instruments · → 12.24 Expectancy

---

## 12.19 — Correlation and portfolio heat

**Level:** 🟡 Intermediate

**What it is:**
- **Portfolio heat** is the total money you'd lose if *every* open stop were hit at once, as a % of equity.
- **Correlation** measures how much two positions move together (+1 = identical, 0 = unrelated, −1 = opposite). Highly correlated positions are effectively *one* bigger position.

**What it's used for:** Stopping "five different trades" from secretly being one giant bet on the US dollar or real yields.

**How to use it:**
1. Set a max heat, e.g. **3–5%** of equity.
2. Group correlated exposures: long gold, long silver, long gold miners (GDX), short USD/JPY (i.e. long JPY) and short DXY are often all, to a large degree, "short USD / long real-yield-falls" trades (→ 14).
3. Count correlated positions as one: if each risks 1%, three highly correlated trades ≈ up to 3% on one idea. Cap a single theme at, say, 2%.
4. Example: Long XAUUSD (1%), long XAGUSD (1%), long GDX (1%). Heat = 3%. But all three would likely fall together on a hawkish Fed surprise, so treat it as one 3% bet, above a 2% theme cap → cut each to 0.67%.
5. Remember stops moved to breakeven reduce heat to zero for that trade (ignoring gap risk).

**Why it's good:** Prevents the classic "I had five trades on and they all lost on the same day" event.

**Why it's bad / risks:** Correlations change, and they tend to move towards 1 in crises, when everything sells off together (e.g. gold fell alongside stocks in the March 2020 dash for cash, → 15). Historical correlation is only a guide.

**Expert notes:** Gold–silver daily return correlation has historically been high (often 0.7–0.9 over long windows, varies by period); gold–miners correlation is also high but miners carry equity beta and operational leverage. Gold vs US real yields and vs the dollar are often negative, but these relationships broke down for long stretches in 2022–2025 as central bank buying dominated (→ 5). Recompute correlations over rolling 60–120 days instead of relying on rules of thumb.

**Related:** → 14 Related markets · → 5 Drivers · → 12.12 Volatility targeting · → 12.20 Loss limits

---

## 12.20 — Daily, weekly and monthly loss limits

**Level:** 🔵 Beginner

**What it is:** Hard "circuit breakers": if you lose X in a day/week/month, you stop trading for the rest of that period, no exceptions.

**What it's used for:** Cutting off tilt and revenge trading (→ 13.14–13.15) before a bad day becomes a blown account.

**How to use it:** A common template (adjust to your risk per trade):
| Limit | At 0.5% risk/trade | At 1% risk/trade | Action |
|---|---|---|---|
| Daily | −1.5% (3R) | −3% (3R) | Stop for the day, close platform |
| Weekly | −3% | −5% | Stop until next week, do a review |
| Monthly | −6% | −10% | Stop, full review, halve risk next month |
| Peak-to-trough drawdown | −10% | −15% | Pause live trading, return to paper/demo for 2 weeks |

1. Write limits in your risk plan (→ 12.35) and on a sticky note by your screen.
2. Use broker tools where available (some offer daily loss limits or deposit limits) and set alerts on account equity.
3. Also cap *trade count*: e.g. max 3 trades/day for a swing/intraday hybrid.
4. Include a "max consecutive losses" rule: e.g. 3 losses in a row → 1-hour break.

Example: £10,000 account, 1% risk. Two trades lose 1R each; the third loses 1.2R due to slippage. Daily loss = £320 = 3.2% → limit hit → done for the day.

**Why it's good:** It caps the damage of your worst emotional state. Most catastrophic retail losses happen in a single session or a few days of escalating risk.

**Why it's bad / risks:** Rules are useless if you can override them. A daily limit that you "suspend just this once" is not a limit. Too-tight limits can stop you before a strategy's normal variance plays out.

**Expert notes:** Prop firms enforce daily and overall drawdown limits automatically, and they're the main reason funded traders survive. You can mimic this with a separate small trading account that holds only your weekly risk budget, topped up on Monday only.

**Related:** → 20.25 Kill-switch rules · → 13.15 Tilt · → 12.21 Drawdown maths · → 12.35 Risk plan

---

## 12.21 — Drawdown and recovery maths

**Level:** 🔵 Beginner

**What it is:** A **drawdown** is a fall from your account's peak value to a subsequent low. Recovery required = DD ÷ (1 − DD).

**What it's used for:** Understanding why avoiding big losses matters more than making big gains.

**How to use it:**
| Drawdown | Gain needed to recover |
|---|---|
| 10% | 11.1% |
| 20% | 25% |
| 30% | 42.9% |
| 40% | 66.7% |
| 50% | 100% |
| 60% | 150% |
| 75% | 300% |
| 90% | 900% |

1. Track max drawdown (from equity peak) and *current* drawdown in your monthly stats (→ 20.16).
2. Also track drawdown *duration*: how long since the last equity high.
3. Example: £10,000 → peak £12,000 → falls to £9,000. Drawdown = 3,000 ÷ 12,000 = **25%**, needing +33.3% to return to £12,000.
4. Pre-commit actions at drawdown levels: −10% halve risk; −15% pause and review; −25% stop live trading (→ 20.25).

**Why it's good:** This table explains, in one glance, why risking 10% per trade is fatal and 1% isn't.

**Why it's bad / risks:** Traders "chasing back" a drawdown raise size, which raises the chance of a deeper drawdown. That's the mathematically wrong response.

**Expert notes:** Expect drawdowns larger than your backtest's maximum, because the future will include sequences your history didn't (→ 11). A common professional heuristic: plan for a live max drawdown of 1.5–2× the backtested max. Fund allocators often cut managers at fixed drawdown thresholds regardless of explanations.

**Related:** → 12.22 Losing streaks · → 12.23 Risk of ruin · → 20.16 Monthly stats

---

## 12.22 — Losing streaks: what to expect

**Level:** 🟡 Intermediate

**What it is:** Even a profitable system has long runs of losses. The expected longest losing streak in N trades with loss probability q is roughly **ln(N) ÷ ln(1/q)**.

**What it's used for:** Setting realistic expectations, so a normal streak doesn't make you abandon a good system or double your size.

**How to use it:**
1. Find your win rate p from at least 50–100 logged trades (q = 1 − p).
2. Estimate the longest expected streak in a year's trades.

| Win rate | Loss rate | Expected longest losing run in 100 trades | In 250 trades |
|---|---|---|---|
| 60% | 40% | ln(100)/ln(2.5) ≈ **5** | ≈ 6 |
| 50% | 50% | ≈ **6.6** | ≈ 8 |
| 45% | 55% | ≈ **7.7** | ≈ 9 |
| 35% | 65% | ≈ **10.7** | ≈ 12.8 |

3. Combine with your risk %: a 35% win-rate trend system at 1% risk should *expect* an 11-loss streak (≈ −10.5%) in a year. Size so that's tolerable.
4. Pre-decide what you'll do during a streak (review execution, not the system, unless the stats break: → 13.19).

**Why it's good:** Trend-following gold systems often win only 30–40% of the time but make it back on big winners. Without this table, people quit them in the first normal drawdown.

**Why it's bad / risks:** Streaks can also be a sign the edge has gone. Distinguishing "normal variance" from "broken system" needs enough data and pre-set criteria (→ 20.24).

**Expert notes:** This formula is an approximation for independent trades. Real trades are often *correlated* (the same regime hurts several in a row), so streaks can be longer than independent maths suggests. Monte Carlo resampling of your own trade list (→ 11) gives a better distribution of streaks and drawdowns.

**Related:** → 12.23 Risk of ruin · → 13.19 Handling losing streaks · → 11 Monte Carlo

---

## 12.23 — Risk of ruin

**Level:** 🟠 Advanced

**What it is:** **Risk of ruin (RoR)** is the probability that you lose enough to be "out of the game", either all your capital or a drawdown so deep you must stop (e.g. −50%).

**What it's used for:** Checking whether your risk % and edge combination is survivable over the long run.

**How to use it:**
1. A simple classic formula for equal-sized wins and losses: **RoR ≈ ((1 − E) ÷ (1 + E))ᵁ**, where E = p − q (edge per bet) and U = number of risk units you can lose before "ruin".
2. Example: win rate 55%, 1:1 payoff → E = 0.10. With ruin defined as losing 20 units (e.g. 20% drawdown at 1% risk, approx.): ((0.9) ÷ (1.1))²⁰ = 0.8182²⁰ ≈ **1.8%**.
3. Same system at 2% risk → ruin threshold is only 10 units: 0.8182¹⁰ ≈ **13%**.
4. For uneven payoffs (e.g. win 2R, lose 1R), use Monte Carlo: resample your journal results thousands of times and count how often equity hits your ruin threshold.

**Why it's good:** Shows that halving risk doesn't just halve ruin risk, it can cut it dramatically.

**Why it's bad / risks:** All formulas depend on estimates of win rate and payoff that are noisy and may shift. Overestimating your edge makes RoR look much lower than reality. With zero or negative edge, RoR → 100% over enough trades regardless of sizing.

**Expert notes:** Strictly, fixed-fractional sizing never reaches zero, but it can hit a level where costs, minimum stakes and psychology make continuing impossible, which is practical ruin. Professional risk managers set the ruin threshold as the drawdown at which they'd be fired (often 10–20%), and size so its probability is tiny (well under 5%).

**Related:** → 12.21 Drawdown maths · → 12.25 Kelly · → 11 Backtesting & Monte Carlo

---

## 12.24 — Reward-to-risk and expectancy

**Level:** 🔵 Beginner

**What it is:**
- **Reward-to-risk (R:R)**: planned profit ÷ planned loss. Target $90 above entry with a $30 stop = 3:1.
- **Expectancy**: the average result per trade, in R. **E = (win rate × avg win) − (loss rate × avg loss) − costs.**

**What it's used for:** Telling whether a strategy makes money on average, and how much.

**How to use it:**
1. From your journal, compute win rate (p), average win in R (W) and average loss in R (L).
2. Example: p = 0.40, W = 2.2R, L = 1.0R, costs 0.1R/trade.
   E = 0.40 × 2.2 − 0.60 × 1.0 − 0.1 = 0.88 − 0.60 − 0.10 = **+0.18R per trade**.
3. At £100 R and 15 trades/month: 0.18 × 100 × 15 ≈ **£270/month** expected, with large variance.
4. Breakeven win rate for a given R:R (before costs) = 1 ÷ (1 + R:R). 1:1 needs 50%, 2:1 needs 33.3%, 3:1 needs 25%.
5. Use *realised* averages, not planned targets. Many traders plan 3:1 but realise 1.3:1 because they exit early.

**Why it's good:** It's the single most important number in your stats. Positive expectancy plus sensible sizing equals long-run growth.

**Why it's bad / risks:** "Always trade 3:1 R:R" is a myth if the target is unrealistic. Win rate falls as targets get further away. A high R:R isn't good by itself. What matters is the *combination* with win rate. Small samples (< 50 trades) give unreliable estimates.

**Expert notes:** Also track **profit factor** (gross wins ÷ gross losses; > 1.3 after costs is decent for retail) and **SQN** (Tharp's System Quality Number ≈ √N × mean R ÷ stdev R). Separate expectancy by setup type, session and market regime; often one setup carries the account while another bleeds (→ 20.16).

**Related:** → 12.3 R-multiples · → 12.25 Kelly · → 20.16 Monthly stats · → 22 Edges

---

## 12.25 — Kelly and fractional Kelly

**Level:** 🟠 Advanced

**What it is:** The **Kelly criterion** (John Kelly, 1956) gives the bet fraction that maximises long-run compounded growth if you know your true win rate and payoff: **f\* = p − q ÷ b**, where p = win probability, q = 1 − p, b = average win ÷ average loss.

**What it's used for:** As a *ceiling*: the most you could rationally risk. Real traders use a fraction of it.

**How to use it:**
1. Example: p = 0.45, b = 2 (wins 2R, loses 1R). f\* = 0.45 − 0.55 ÷ 2 = 0.45 − 0.275 = **0.175 (17.5%)**.
2. That's dangerously large. Real traders use **half Kelly** (8.75%) or **quarter Kelly** (4.4%), and most retail traders still cap far lower (1% or less) because p and b are uncertain.
3. If Kelly comes out ≤ 0, you have no edge: don't trade the system.
4. Recalculate from at least 100+ trades and use conservative (lower-bound) estimates for p and b.

**Why it's good:** It proves mathematically that *over-betting* is harmful: betting 2× Kelly gives roughly zero long-run growth with huge drawdowns, while under-betting only slightly reduces growth. Half Kelly gets ~75% of the growth with far smaller swings.

**Why it's bad / risks:** Full Kelly produces brutal drawdowns (a 50% drawdown is quite likely). Your estimates of p and b are almost certainly too optimistic, and a small overestimate pushes you past Kelly. It assumes independent bets and stable odds, which markets don't provide.

**Expert notes:** Ed Thorp used Kelly in blackjack and investing, and he and many quants recommend fractional Kelly. In practice, the "1% rule" is far below Kelly for most decent systems, which is *intentional* because it buys robustness to estimation error, correlation and psychology. For a trader, Kelly's main lesson is: *the edge sets the ceiling, and ego shouldn't.*

**Related:** → 12.23 Risk of ruin · → 12.24 Expectancy · → 12.4 Risk %

---

## 12.26 — Scaling in and scaling out

**Level:** 🟡 Intermediate

**What it is:**
- **Scaling in:** entering a position in parts (e.g. half now, half on confirmation or a better price).
- **Scaling out:** closing in parts (e.g. one-third at 1R, one-third at 2R, rest trailed).

**What it's used for:** Managing uncertainty about entries and balancing "take some profit" against "let winners run".

**How to use it:**
*Scaling in (total risk must stay ≤ 1R):*
1. Plan total size from the final stop: £100 risk, stop 30 pts → £3.30/pt total.
2. Enter £1.65/pt at 3,700. Add £1.65/pt at 3,690 if support holds. Same stop 3,670.
3. Risk = 30 × 1.65 + 20 × 1.65 = £49.50 + £33 = £82.50 ≤ £100. ✔

*Scaling out:*
1. Long £3/pt from 3,700, stop 3,670 (R = £90).
2. Close £1/pt at 3,730 (+1R on that third = +£30). Move stop to breakeven.
3. Close £1/pt at 3,760 (+£60). Trail the last £1/pt with 2× ATR (→ 12.28).
4. If the last third trails out at 3,745: +£45. Total = £30 + £60 + £45 = **£135 = +1.5R**.

**Why it's good:** Psychologically easier, which reduces regret either way. Scaling in at better prices can improve average entry.

**Why it's bad / risks:** Scaling out early mathematically *reduces* expectancy if your system relies on big winners. Many traders cut the tail that pays for everything. Scaling in can become "averaging down" on a losing trade if you don't keep the original stop. More orders means more spread costs.

**Expert notes:** Test it: compare all-out-at-target, all-trailed and scaled exits on your own journal or backtest (→ 11). Evidence is mixed and strategy-dependent; for trend systems, full trailing tends to win on expectancy, while scaled exits often smooth the equity curve. Never add to a losing position beyond the original planned total (→ 12.27).

**Related:** → 12.27 Pyramiding · → 12.28 Trailing stops · → 10 Strategies

---

## 12.27 — Pyramiding

**Level:** 🟠 Advanced

**What it is:** Adding to a *winning* position as it moves in your favour, while moving stops up so total risk never exceeds your initial R. Opposite of averaging down (adding to losers).

**What it's used for:** Making the most of strong trends, which gold has had several times (e.g. 2019–2020, 2023–2025 ⏳).

**How to use it:**
1. Initial: long £2/pt at 3,600, stop 3,550 (R = £100).
2. Gold reaches 3,700 (+2R). Move stop on the first unit to 3,650 (locks +£100). Add £1/pt at 3,700 with stop 3,650 (risk £50). Total open risk = £0 on unit 1 + £50 on unit 2 = £50 ≤ £100 ✔.
3. Gold reaches 3,800. Move all stops to 3,740. Unit 1 locks +£280, unit 2 locks +£40. Add £0.50/pt at 3,800, stop 3,740 (risk £30).
4. Each add is **smaller** than the last (a "pyramid") so a reversal doesn't erase earlier gains.
5. Never add if the add would push total open risk above 1R or your heat cap (→ 12.19).

**Why it's good:** Trend-following returns come from a few huge winners. Pyramiding concentrates size where the market is proving you right.

**Why it's bad / risks:** Average entry price rises, so a sharp reversal (common in gold after parabolic runs) can turn a big open profit into a small one. Funding costs rise with size (→ 12.18). Adding equal or bigger units ("inverted pyramid") is very dangerous.

**Expert notes:** The Turtle system added units every 0.5 N (ATR) up to 4 units per market, with stops adjusted, which is a disciplined, rules-based pyramid. Jesse Livermore's writings famously describe pyramiding, but anecdotes aren't evidence. Backtest your add rules (→ 11).

**Related:** → 12.26 Scaling · → 12.28 Trailing stops · → 10 Trend strategies

---

## 12.28 — Trailing stops

**Level:** 🟡 Intermediate

**What it is:** A stop that moves in your favour as price moves, but never back. Types:
- **Fixed-distance trailing** (e.g. 40 points behind price).
- **ATR/Chandelier trailing:** highest high since entry − k × ATR (Chuck LeBeau's Chandelier Exit, typically k ≈ 3).
- **Structure trailing:** below each new higher swing low.
- **Moving-average trailing:** exit on a close below, e.g., the 20-day EMA.

**What it's used for:** Letting winners run while locking in profit.

**How to use it (Chandelier example):**
1. Long gold at 3,600, daily ATR $50, k = 3 → initial stop = 3,600 − 150 = 3,450.
2. Gold makes a new high at 3,780. Stop = 3,780 − 150 = **3,630** (now in profit).
3. New high 3,900, ATR now $60 → stop = 3,900 − 180 = **3,720**.
4. Price falls to 3,720 → exit. Profit = $120/oz on a $150 initial risk = **+0.8R**. Not huge, but the stop captured part of the run.
5. Update trailing stops at a fixed time (e.g. after the daily close), not tick by tick, to avoid over-managing.

**Why it's good:** Rules-based, removes "should I take profit now?" agonising, and captures big trends.

**Why it's bad / risks:** Trails give back a chunk of profit by design. Too tight and you're shaken out of good trends by normal pullbacks. Gold often has violent shakeouts during uptrends, so tight trails underperform. Broker-side automatic trailing stops may only update while the platform is running (MT4/MT5 client-side trails do), so check.

**Expert notes:** Test trailing method and multiple on your own data. Common finding: wider trails (2.5–4× daily ATR) suit gold trend-following; tighter ones suit intraday mean-reversion exits. Combine with a time stop (→ 12.29) for trades going nowhere.

**Related:** → 12.11 ATR stops · → 12.27 Pyramiding · → 7 Technical analysis

---

## 12.29 — Time stops

**Level:** 🟡 Intermediate

**What it is:** Exiting a trade because *it hasn't worked within an expected time*, even if neither the stop nor the target is hit.

**What it's used for:** Freeing capital and attention from dead trades, cutting funding costs, and reducing exposure to random events.

**How to use it:**
1. From your journal, measure how long winners typically take to reach +1R (e.g. 80% of eventual winners hit +1R within 3 days).
2. Set a time stop: "If not at +0.5R after 3 daily closes, exit at market."
3. For intraday breakout trades: "If price hasn't moved away from the breakout level within 30–60 minutes, exit."
4. For event trades: "Exit before the next major event if the post-event move has stalled."

Example: long from 3,700 (stop 3,670). After 4 days gold is at 3,705 and funding has cost £20. Time stop triggers: exit at +5 × £3 = +£15 − £20 funding ≈ −£5 = **−0.06R**, rather than waiting and risking a full −1R.

**Why it's good:** Captures a well-known pattern: good trades often work quickly. It reduces average loss size.

**Why it's bad / risks:** Some trades take time to develop and you'll occasionally exit just before a winner runs. Must be tested, not guessed.

**Expert notes:** Time stops are common in systematic short-term strategies. For discretionary traders they combat the "hope" phase of a stalled trade, which often ends in a full loss. MFE/MAE-by-time analysis (→ 11) is the right way to set them.

**Related:** → 12.28 Trailing stops · → 12.18 Holding costs · → 20.13 In-trade checklist

---

## 12.30 — Hedging

**Level:** 🟠 Advanced

**What it is:** Taking an offsetting position to reduce risk on an existing one. In gold, common hedges are:
- **Put options** on gold futures/ETFs (insurance against falls).
- **Short futures/CFDs** against physical or ETC holdings.
- **Cross-hedges** with related assets (silver, miners, USD), which are imperfect.
- **Collars:** buy a put, sell a call to fund it.

**What it's used for:** Protecting long-term holdings through events, locking in gains without selling (e.g. to defer a taxable disposal, → 17), or reducing gap risk.

**How to use it:**
1. Define what you're hedging and for how long: e.g. £15,000 of physical gold over an FOMC week.
2. Hedge ratio: notional of hedge ÷ notional of holding. At 3,700 and GBP/USD 1.30, £15,000 ≈ $19,500 ≈ 5.3 oz. A short spread bet of £4/pt ≈ £14,800 notional ≈ 99% hedge.
3. Account for costs: funding on the short, option premiums, spreads.
4. Remove the hedge on a plan, not on emotion.

**Why it's good:** Lets long-term holders ride out short-term risk without selling physical metal (with wide dealing spreads).

**Why it's bad / risks:**
- Hedges cost money and cap upside.
- "Hedging" a losing trade with an opposite trade on the same account just freezes the loss and doubles costs. It's usually indecision dressed up as strategy.
- Cross-hedges (e.g. short miners against long gold) can lose on *both* legs.
- Many UK retail CFD brokers net opposite positions in the same market or don't allow both directions at once. This is broker policy; no FCA rule banning opposite positions was found (→ 35.8) ⏳.

**Expert notes:** Central banks, miners and jewellers hedge for business reasons (→ 2). Mining-company hedge books famously hurt them in the 1990s–2000s bull market (e.g. Barrick dismantled its hedge book around 2009). For individuals, the cleanest "hedge" for a trading account is usually just *smaller size*. Options pricing (implied volatility, → 3) determines whether insurance is cheap or dear.

**Related:** → 12.17 Guaranteed stops · → 3 Instruments (options) · → 14 Related markets

---

## 12.31 — Currency risk for GBP traders

**Level:** 🟡 Intermediate

**What it is:** Gold is priced globally in **US dollars**. A UK trader's real return is in **pounds**. So your GBP return ≈ gold's USD return − GBP/USD's change (roughly).

**What it's used for:** Understanding why "gold made new highs" doesn't always mean you made money, and choosing products.

**How to use it:**
1. Example (exact): you buy 1 oz at $3,700 when GBP/USD = 1.30 → cost **£2,846.15**. Gold rises 5% to $3,885, but GBP/USD also rises 5% to 1.365 → value = 3,885 ÷ 1.365 = **£2,846.15**. In GBP you made **0%**.
2. Reverse: gold flat at $3,700, GBP/USD falls from 1.30 to 1.20 → value = £3,083.33, **+8.3%** in GBP from currency alone.
3. Product effects:
   - **USD CFDs** on a GBP account: P&L converted to GBP, often with a conversion fee ⏳.
   - **£/pt spread bets:** P&L in GBP per point. No FX conversion of P&L, but your underlying exposure is still to USD gold prices.
   - **GBP-line ETCs:** the price in pence moves with both gold and GBP/USD.
   - **GBP-priced gold** (XAUGBP) is quoted by some brokers. Charting it shows your true GBP experience.
4. If you want to remove FX: some providers offer GBP-hedged gold ETCs ⏳ (hedging costs/benefits depend on interest-rate differentials).

**Why it's good:** Knowing this avoids confusion and lets you use GBP weakness as a tailwind. Gold priced in GBP often rises during UK-specific crises (e.g. sterling's collapse after the 2016 Brexit vote and the 2022 mini-budget).

**Why it's bad / risks:** FX adds a second source of volatility to long-term gold holdings and to USD-denominated CFD P&L.

**Expert notes:** Over long periods, GBP has weakened against USD, which has boosted GBP gold returns for UK holders. That's history, not a guarantee. Gold has often acted as a hedge *against* sterling weakness. For short-term trading, FX effects are usually small relative to gold's own volatility, but they matter for monthly P&L reconciliation and tax calculations (→ 20.27).

**Related:** → 14 Related markets (FX) · → 3 Instruments · → 17 UK tax · → 5 Drivers (USD)

---

## 12.32 — Broker and counterparty risk

**Level:** 🟡 Intermediate

**What it is:** The risk that the firm holding your money or on the other side of your trade fails, freezes, misbehaves or mishandles your money. With CFDs and spread bets, your broker is usually your counterparty: they're the "market maker" or they hedge your trade elsewhere.

**What it's used for:** Choosing brokers, deciding how much to keep with each, and knowing what protection you have.

**How to use it:**
1. **Check the FCA Register** (register.fca.org.uk) for the exact firm name, firm reference number and permissions. Beware "clone firms" copying real firms' details (→ 16).
2. **Client money:** FCA-regulated firms must segregate retail client money under the CASS rules. If the firm fails, segregated money should be returned, though possibly after delays and costs.
3. **FSCS:** if an FCA-authorised investment firm fails and can't return your money, the FSCS can cover up to **£85,000 per person per firm** for investment claims (as of Dec 2026 ⏳). The separate deposit limit for banks rose to £120,000 from 1 December 2025.
4. Don't keep more in a trading account than you need for margin plus a buffer. Withdraw profits regularly.
5. Avoid offshore/unregulated brokers offering 500:1 leverage and bonuses. You lose FCA protections and Financial Ombudsman access.

**Why it's good:** UK regulation gives retail traders comparatively strong protection: segregation, negative balance protection, FOS complaints and FSCS.

**Why it's bad / risks:** History shows failures happen. MF Global (2011) had a client-money shortfall; Alpari UK went into administration in January 2015 after the Swiss franc shock, leaving clients waiting during the insolvency. Physical-gold dealers and vaulting firms vary widely in quality. Unallocated gold is a claim on the dealer, not your own metal (→ 3).

**Expert notes:** Spread risk across two brokers if your account is large. Check the broker's financial strength (published accounts, parent company, capital ratios) and execution model. For physical holdings, prefer **allocated** storage with independent audits. For ETCs, read the prospectus on custody (e.g. a major LBMA vault, bar lists published) (→ 3, 4).

**Related:** → 4 Brokers & costs · → 16 Scams, fraud & risks · → 3 Instruments · → 20.18 Account security SOP

---

## 12.33 — Tail-risk events in gold

**Level:** 🟠 Advanced

**What it is:** **Tail risk** means rare, extreme moves far outside "normal" volatility. Gold's daily returns have "fat tails": extreme days happen more often than a normal distribution predicts.

**What it's used for:** Stress-testing your positions and plan against real history.

**How to use it:** Ask "What happens to my account if *this* happens tomorrow?" Examples from history (approximate, see → 15 for detail):
1. **January 1980:** gold peaked at $850 then halved within months, and took 28 years to regain that level in nominal terms.
2. **2008:** gold fell roughly 30% from its March high to its October low during the financial-crisis liquidation, before rallying.
3. **12–15 April 2013:** gold fell around 13–14% over two sessions, including roughly 9% on 15 April, one of its largest one-day falls in decades.
4. **March 2020:** gold dropped more than 10% in about a week during the Covid "dash for cash", then hit record highs months later.
5. **9 August 2021:** "flash crash" of roughly $70–80 within minutes in thin Asian trade.
6. Sharp spikes up: e.g. geopolitical shocks, emergency rate cuts.

Stress test: £10,000 account, £10/pt long at 3,700 (3.7× effective). A 10% overnight gap ($370) = **−£3,700 (−37%)**. At £3/pt: −£1,110 (−11%), painful but survivable.

**Why it's good:** Stress-testing forces sensible effective leverage and limits on weekend holdings.

**Why it's bad / risks:** Tails are, by definition, hard to predict. The next one may be bigger or a type not seen before (e.g. exchange margin hikes, trading halts, or broker outages during the move).

**Expert notes:** Rules that survive tails: keep effective leverage low (≤ 3–5× total), hold fewer positions over weekends, use guaranteed stops or options for big event risk, and never let one theme exceed your heat cap. Remember that gold has fallen in *liquidity* crises even though it's a "safe haven". Safe-haven status is a tendency, not a guarantee (→ 5).

**Related:** → 15 History & case studies · → 12.16 Gap risk · → 12.13 Leverage · → 5 Drivers

---

## 12.34 — Operational and technology risk

**Level:** 🔵 Beginner

**What it is:** Losses from things going wrong *around* the trade: fat-finger stake errors, wrong direction, platform outages, internet failure, an EA/bot running wild, a stop accidentally removed, a phone trade while distracted.

**What it's used for:** Preventing silly, avoidable losses, which can be larger than market losses.

**How to use it:**
1. **Order-entry checklist** (→ 20.12): instrument, direction, size, stop, target, check notional before clicking.
2. Set **default trade sizes** small on the platform, so a mistaken click is minor.
3. Place stops **server-side** (attached to the order at the broker), not "mental" or local-only.
4. Have a **backup**: broker phone dealing desk number saved, mobile app installed and logged in, tethering option for internet failure (→ 20.26).
5. For automated systems (→ 19): max position limits, daily loss kill-switch, heartbeat alerts, and start on demo.
6. Avoid trading when tired, drinking or distracted (→ 13.24).

Example: a trader meant to enter £2/pt but typed £20/pt. With a 30-point stop, the "1% risk" trade became a 6% risk. A notional check (20 × 3,700 = £74,000 on a £10,000 account = 7.4×) would have caught it.

**Why it's good:** Cheap, simple habits remove a whole category of losses.

**Why it's bad / risks:** Complacency: after hundreds of correct orders, people skip checks. Outages often happen in exactly the volatile moments you most need access.

**Expert notes:** Institutional desks have pre-trade risk controls (max order size, price collars) and "four eyes" checks. Retail traders can mimic some: many platforms allow max order size settings. Keep a log of operational errors in your journal and review them monthly; they are usually more fixable than market losses.

**Related:** → 20.12 Order entry SOP · → 20.26 Tech failure SOP · → 19 Automation & bots

---

## 12.35 — A complete risk plan template

**Level:** 🟡 Intermediate

**What it is:** A one-page written document with all your risk rules, signed and dated, reviewed monthly. Copy and fill in.

**What it's used for:** Making every risk decision *once*, calmly, instead of in the heat of a trade.

**How to use it:** Fill in the brackets.

```
GOLD TRADING RISK PLAN — version [1.0], dated [__/__/____]

1. CAPITAL
   Total risk capital: £[____]   Funded at broker: £[____]   Held back: £[____]
   This is money I can lose without affecting bills, debts, savings or pension. [Y/N]
   Broker(s) + FCA FRN checked: [____]   Account type: [spread bet / CFD / futures / ETC]

2. PER-TRADE RISK
   Risk per trade: [0.5]% of current equity = £[__] (recalc every [Monday])
   Stop placed at invalidation + [0.5×ATR] buffer; server-side stop ALWAYS.
   Size = risk ÷ (stop distance × value per point). Round DOWN.
   Max effective leverage per position: [3]×   Max total: [5]×
   Slippage allowance: [15]% of stop distance (more on event days)

3. PORTFOLIO
   Max open heat: [3]%   Max per theme (USD/real yields/precious metals): [2]%
   Max open positions: [3]

4. LOSS LIMITS (hard stops on me)
   Daily: −[1.5]%  → stop for the day
   Weekly: −[3]%   → stop until next week + review
   Monthly: −[6]%  → stop, full review, halve risk next month
   Drawdown from peak: −[10]% halve risk; −[15]% demo only for 2 weeks; −[25]% stop live trading
   Consecutive losses: [3] → 1-hour break; [6] → stop for the week

5. EVENTS & GAPS
   Top-tier events (CPI/NFP/FOMC): [flat / half size / GSLO]
   Weekend: max [50]% normal size or GSLO
   Holidays/thin markets: [no new trades]

6. EXITS
   Targets: [structure / R multiple]   Trailing: [3×ATR chandelier, updated daily close]
   Time stop: [3 daily closes without +0.5R]
   Never widen a stop. Never add to a loser.

7. ADDING / PYRAMIDING
   Only add to winners; total open risk on the trade ≤ 1R after add; each add ≤ previous.

8. COSTS
   Max hold for rolling products: [10] days unless reviewed. Funding logged weekly.

9. OPERATIONAL
   Pre-trade checklist completed before every order (→ 20.11). Notional check before clicking.
   Backup: broker phone [_____], mobile app installed, hotspot ready.

10. REVIEW
   Weekly review on [Sunday]; monthly stats on [1st]; this plan reviewed [monthly].
   Changes only on review days, never mid-trade.

Signed: ____________
```

**Why it's good:** Turns good intentions into a contract with yourself, and gives you a benchmark to audit your behaviour against (did I follow the plan?).

**Why it's bad / risks:** A plan you don't read is decoration. If rules are broken repeatedly, the problem is discipline (→ 13) or the plan is unrealistic, and both need fixing honestly.

**Expert notes:** Professional traders operate under mandates with written risk limits enforced by someone else. As a retail trader you are your own risk manager, so build in external enforcement where possible: platform limits, separate accounts, an accountability partner who sees your monthly stats.

**Related:** → 20.10 Trade plan template · → 20.25 Kill-switch rules · → 13.21 Rules-based trading · → 20.16 Monthly stats
