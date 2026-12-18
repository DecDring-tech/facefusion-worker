# 10 — Trading Strategies

> The main ways people try to make money from gold, from simply owning it to systematic trend following, intraday session plays, options, ratio trades and the "strategies" that reliably blow accounts up. Every strategy gets the same treatment: the exact rules, an **evidence rating** (how strong the proof is that it works), how **sensitive it is to costs**, and **who it suits**. The aim is to help you pick one or two approaches that fit your time, capital and temperament, then test them properly (→ Section 11) before risking real money.
> **Not financial advice.** Most retail traders who use leveraged gold products (CFDs and spread bets) lose money. UK brokers must publish the percentage of their retail accounts that lose, and it is usually well over half. Your strategy is worth nothing without position sizing (→ Section 12) and the discipline to follow it (→ Section 13).

**Contents**
10.1 Defining an edge · 10.2 Strategy vs setup vs system · 10.3 How to read the ratings in this section · 10.4 Buy-and-hold gold · 10.5 Pound-cost averaging (DCA in GBP) · 10.6 Core-satellite: combining a holding with trading · 10.7 Portfolio gold allocation & the rebalancing premium · 10.8 Trend following & time-series momentum: the evidence · 10.9 How trend followers (CTAs) behave in gold · 10.10 Moving-average crossover systems · 10.11 Breakout systems: Donchian channels & the Turtle rules · 10.12 Cross-sectional momentum across commodities · 10.13 Mean reversion · 10.14 Range trading · 10.15 Intraday sessions: Asian range breakout · 10.16 Intraday sessions: London open & the LBMA auctions · 10.17 Intraday sessions: New York open & US data window · 10.18 Opening-range breakout (ORB) · 10.19 Event & news trading · 10.20 Seasonality: what the evidence really says · 10.21 Carry & roll yield in gold · 10.22 Volatility strategies I: covered calls & selling puts · 10.23 Volatility strategies II: straddles, strangles & selling volatility · 10.24 Pairs & ratio trades (gold/silver and others) · 10.25 Miners vs metal · 10.26 Trading gold in pounds: the currency layer · 10.27 Macro / discretionary swing trading on drivers · 10.28 Scalping, and why costs kill it · 10.29 Grid trading: why it blows up · 10.30 Martingale & averaging down: why they blow up · 10.31 Copy trading & signal services (the honest version) · 10.32 Combining strategies · 10.33 Choosing your first strategy & writing the rulebook

---

## 10.1 — Defining an edge

**Level:** 🔵 Beginner

**What it is:** An **edge** is a repeatable reason your trades should make money *on average, after all costs, over many trades*. Gold trading is close to a zero-sum game before costs (your profit on a CFD is someone else's loss or the broker's hedge cost) and a negative-sum game after costs (spreads, commissions, overnight financing, slippage). Without an edge you are paying a toll to gamble.

**What it's used for:** Deciding whether to trade at all, which style to use, and when to stop. Every strategy in this section is a *candidate* edge until your own testing (→ Section 11) says otherwise.

**How to use it:**
1. Write the edge in one sentence: "Gold trends for months after big moves in real yields; I follow the trend with a 50/200-day rule and accept many small losses."
2. Name the **edge type**. The realistic ones in gold are: **risk premium** (you are paid for holding a risk others avoid, e.g. trend-following crash risk, selling options), **behavioural** (others under- or over-react), **structural/flow** (predictable flows such as index rebalancing or ETF creations), **cost** (you trade more cheaply, e.g. futures instead of CFDs), and **patience/time horizon** (you can hold through noise that forces others out). "Information" and "speed" edges belong to banks and high-frequency firms.
3. Write down its **expectancy**: E = (win rate × average win) − (loss rate × average loss) − costs per trade.
4. **Worked example:** you trade 10 oz CFDs (≈ $37,500 of gold at $3,750/oz, needing ≈ $1,875 margin at the UK retail limit of 20:1). Over 100 logged trades: win rate 40%, average win $15/oz ($150), average loss $8/oz ($80). Gross E = 0.40 × 150 − 0.60 × 80 = 60 − 48 = **$12 per trade**. Costs: spread $0.35/oz + slippage $0.15/oz = $0.50/oz × 10 oz = $5. Net E = **$7 per trade**. That is an edge, but a thin one: if your costs doubled or the win rate dropped to 36%, it would vanish (0.36 × 150 − 0.64 × 80 − 5 = 54 − 51.2 − 5 = −$2.20).
5. Re-check the edge every quarter. If the live numbers drift well below the test numbers, cut size or stop.

**Why it's good:** It turns "I think I'm good at this" into a number you can test. It also tells you which costs matter most.

**Why it's bad / risks:** Small samples lie. Twenty good trades in a trending year can be luck. Edges also decay once they are popular. Many retail "edges" are really a hidden short-volatility bet (grid, martingale, tight-target scalping) that looks great until one big move (→ 10.29, 10.30).

**Expert notes:** Professionals think of returns as **beta** (the return from just owning gold), **risk premia** (returns from bearing known risks, like trend or carry), and **alpha** (true skill, rare). Most retail profits in strong gold years are beta: they were long a rising market with leverage. Separate these honestly by comparing your results with simply holding gold (→ 11.28). See also Section 22 on who actually makes money in gold.

**Related:** → 10.2 Strategy vs setup vs system · → 11.23 Expectancy, profit factor & win rate · → 12 Risk management & position sizing · → 22 Edges & realistic expectations

---

## 10.2 — Strategy vs setup vs system

**Level:** 🔵 Beginner

**What it is:** Three words people mix up:
- A **strategy** is the overall idea and the market behaviour you are betting on ("gold trends, so follow medium-term trends").
- A **setup** is one specific chart or data pattern that triggers a trade ("price closes above the 55-day high").
- A **system** is the *complete* written rulebook: market, timeframe, entry, exit, stop, position size, costs, when you don't trade, and what you do when things go wrong. Only a system can be tested.

**What it's used for:** Moving from vague ideas ("buy the dip on gold") to rules a computer, or a disciplined human, could follow identically every time.

**How to use it:**
1. Start from a strategy (the "why").
2. Define the setup with no ambiguity. "Gold looks strong" is not testable. "Daily close above the highest close of the previous 55 days" is.
3. Add every other rule a system needs: instrument (spot CFD, spread bet, micro futures), session, entry order type, initial stop, exit, position size, maximum open risk, news filter, and the costs you assume.
4. **Example system (one line per rule):** Market: XAU/USD daily. Entry: buy at next open after a close above the 55-day high. Stop: 2 × ATR(20) below entry (ATR = average true range, the average daily price range). Exit: close below the 20-day low. Size: risk 1% of equity per trade. Costs: $0.40/oz spread + overnight financing at the broker's published rate. No trades opened within 30 minutes of US CPI, NFP or FOMC.
5. Test the system (→ Section 11), not the setup.

**Why it's good:** A system removes in-the-moment decisions, which is where most retail damage happens (→ Section 13). It makes your results measurable and repeatable.

**Why it's bad / risks:** A system written *after* looking at a chart is usually curve-fitted to that chart. Rules that are too detailed (ten filters, five indicators) almost always mean overfitting (→ 11.10).

**Expert notes:** Discretionary professionals still have systems: written rules for *when* they are allowed to use judgement and how much they can risk. "Discretionary" means judgement inside a risk framework, not trading on mood.

**Related:** → 10.33 Writing the rulebook · → 11.2 Hypothesis first · → 07 Technical analysis for gold · → 20 Routines, checklists & SOPs

---

## 10.3 — How to read the ratings in this section

**Level:** 🟢 Zero

**What it is:** Each strategy below ends with a short **scorecard**:

- **Evidence rating:**
  - **A — Strong:** published, peer-reviewed research across many markets and decades, holding up out of sample (after publication or in data the authors didn't use).
  - **B — Moderate / mixed:** some academic support, but weak, inconsistent, period-dependent, or not tested on gold specifically.
  - **C — Weak / folklore:** widely used by traders, little or no rigorous evidence; may work for some, but you must prove it yourself.
  - **D — Negative:** the maths or the evidence says it loses on average or carries a high risk of ruin.
- **Cost sensitivity:** Low (few trades a year, costs barely matter), Medium, High (many trades with small targets; costs can turn a winning system into a losing one).
- **Suits:** the type of person and schedule it fits.

**What it's used for:** Comparing strategies fairly and avoiding the trap of picking whatever had the best last six months.

**How to use it:** Prefer A and B strategies for most of your risk. Treat C strategies as research projects to test with tiny size. Avoid D strategies entirely, except to understand them.

**Why it's good:** It separates "evidence-backed" from "widely believed" from "myth", which most trading content does not.

**Why it's bad / risks:** Ratings are a judgement made from the research available as of December 2026 ⏳. Even an "A" strategy can lose money for years (trend following had a weak decade in the 2010s). Evidence for a market *basket* doesn't guarantee it works on gold alone.

**Expert notes:** "It works on average across 60 futures markets" and "it works on gold" are very different claims. Single-market results are noisy: one market's history gives you far fewer independent trades than a diversified portfolio.

**Related:** → 11.24 Sample size & significance · → 22 Edges & realistic expectations

---

## 10.4 — Buy-and-hold gold

**Level:** 🟢 Zero

**What it is:** Buy gold, or a fund that holds it, and keep it for years without trying to time the market. In the UK the common ways are physical bullion or coins, a physically backed **ETC** (exchange-traded commodity, a listed security backed by gold in a vault, e.g. on the London Stock Exchange), or a digital-gold account (→ Section 03).

**What it's used for:** Diversification (gold has often risen in equity crashes and currency crises), a hedge against long-run currency debasement, and a benchmark every active gold strategy must beat (→ 11.28).

**How to use it:**
1. Decide the role: insurance/diversifier (usually 5–15% of a portfolio in many published model allocations) or a high-conviction bet (larger, and more risk).
2. Choose the wrapper by cost and tax: an LSE-listed physically backed ETC in an ISA or SIPP shelters gains from UK tax; UK legal-tender coins such as Britannias and Sovereigns are exempt from Capital Gains Tax (→ Section 17). Compare total annual fees (often roughly 0.1–0.4%/yr for ETCs ⏳) and dealing spreads (higher for coins and small bars).
3. Buy, store safely, review once a year, rebalance if it is part of a portfolio (→ 10.7).

**Why it's good:** Very low cost, very low time commitment, and no leverage, so no margin calls. It avoids the behavioural traps of trading.

**Why it's bad / risks:** Gold pays no income and can fall a long way and stay down for years. In US dollars it peaked around $850 in January 1980 and did not regain that level until early 2008; it fell roughly 45% from its 2011 high to late 2015. In 2026 it hit records above $5,000 in late January and then fell back to around $3,700 by mid-December ⏳ (as of December 2026, per news reports), a drop of roughly a third. Over very long periods its *real* (after-inflation) return has been modest. Erb & Harvey ("The Golden Dilemma", *Financial Analysts Journal*, 2013) show the real gold price swings widely around its long-run average and can stay far from it for decades.

**Expert notes:** For a UK investor, the *GBP* price of gold matters, not the USD price: a falling pound lifts sterling gold (→ 10.26). Most active gold traders would have done better simply holding gold in strong years (2005–2011, 2019–2020, 2024–early 2026). That is why buy-and-hold is the benchmark, not an afterthought.

**Scorecard:** Evidence **A** for its *diversification* role (returns over any given decade can be poor). Cost sensitivity **Low**. Suits: everyone, especially beginners and people with little time.

**Related:** → 10.5 Pound-cost averaging · → 10.7 Rebalancing premium · → 03 Ways to own & trade gold · → 17 UK tax & law

---

## 10.5 — Pound-cost averaging (DCA in GBP)

**Level:** 🟢 Zero

**What it is:** **Dollar-cost averaging** (DCA), called **pound-cost averaging** in the UK, means investing a fixed amount of money at regular intervals (say £200 a month) regardless of price. You automatically buy more ounces when gold is cheap and fewer when it is expensive.

**What it's used for:** Building a long-term gold position without needing to time entries, and avoiding the regret of putting everything in at a top.

**How to use it:**
1. Pick an amount you can sustain, a date (e.g. the day after payday), and a low-cost vehicle (an ETC in an ISA with a regular-investing option is typical; buying tiny amounts of physical coins is expensive because of the dealer's markup).
2. Automate it and don't stop because of headlines.
3. **Worked example (illustrative GBP prices per oz):** £200/month for 6 months at £2,900, £2,750, £2,800, £2,650, £2,700, £2,950.
   - Ounces bought: 0.0690 + 0.0727 + 0.0714 + 0.0755 + 0.0741 + 0.0678 = **0.4305 oz** for £1,200.
   - Average cost = £1,200 ÷ 0.4305 = **£2,787.69/oz**, a little below the simple average price of £2,791.67. This is because a fixed amount buys more ounces at low prices (mathematically, your average cost is the *harmonic* mean of the prices, which is always ≤ the ordinary average).
   - Value at the final price of £2,950: 0.4305 × 2,950 ≈ **£1,269.87** (+5.8%).
4. Include costs: a £1.50 dealing fee on each £200 purchase is 0.75%, which is large. Use platforms with free regular investing where possible ⏳.

**Why it's good:** It removes timing decisions and emotion, and suits monthly income.

**Why it's bad / risks:** If you already have a lump sum, investing it all at once has *on average* beaten spreading it out for assets with positive expected returns, simply because the money is invested for longer (Vanguard's 2012 study on stock/bond portfolios found lump sum won about two-thirds of the time). DCA mainly reduces regret, not expected loss. It also does nothing to protect you from a multi-year gold bear market.

**Expert notes:** The "buys more when cheap" effect is real but small; don't oversell it. DCA plus annual rebalancing (→ 10.7) is a sound, boring core. "Value averaging" (investing more when the position is below a target path) is a variant with mixed evidence.

**Scorecard:** Evidence **A** as a discipline tool; **B** versus lump sum (it usually loses slightly on average). Cost sensitivity **Medium** (fixed fees on small purchases). Suits: beginners, salaried savers, long-term holders.

**Related:** → 10.4 Buy-and-hold · → 10.7 Portfolio allocation & rebalancing · → 04 Brokers, platforms & trading costs (UK)

---

## 10.6 — Core-satellite: combining a holding with trading

**Level:** 🔵 Beginner

**What it is:** Splitting your gold money into a **core** (a long-term, low-cost holding you rarely touch) and a smaller **satellite** (money for active trading strategies).

**What it's used for:** Letting you learn and trade without risking the long-term position, and making sure a trading drawdown cannot wipe out your gold savings.

**How to use it:**
1. Decide the split, e.g. 80% core / 20% satellite. A beginner might use 90/10.
2. **Worked example:** £20,000 allocated to gold. Core: £16,000 in a physically backed ETC in an ISA. Satellite: £4,000 in a spread-bet or CFD account (keep it separate; never top it up from the core).
3. Set a **satellite kill switch**: if the satellite loses 30% (£1,200), stop trading for a month and review your journal (→ Section 13).
4. Set a **profit sweep**: once a year, move satellite profits above £4,000 into the core.
5. Measure the satellite against what the same £4,000 would have done in the core (→ 11.28). If it trails buy-and-hold over two or more years, that's your answer.

**Why it's good:** It caps the damage from learning mistakes, gives you an honest benchmark, and stops you selling your long-term holding to fund trades.

**Why it's bad / risks:** People raid the core after satellite losses to "win it back", which defeats the purpose. A leveraged satellite can still lose more than its balance in extreme gaps, although UK retail CFD/spread-bet accounts have **negative balance protection** under FCA rules.

**Expert notes:** Professional allocators use the same structure: cheap beta in the core, expensive active managers in satellites, and they fire the satellites that don't beat a simple benchmark after fees.

**Scorecard:** Evidence **B** (sound structure; no direct study of the split itself). Cost sensitivity: Low (core) / depends on strategy (satellite). Suits: anyone who wants to trade gold while also owning it.

**Related:** → 10.4 Buy-and-hold · → 10.32 Combining strategies · → 12 Risk management & position sizing

---

## 10.7 — Portfolio gold allocation & the rebalancing premium

**Level:** 🟡 Intermediate

**What it is:** Holding gold as a fixed share of a wider portfolio (shares, bonds, cash) and **rebalancing**, which means trading back to the target weights at set intervals. Because you sell what has risen and buy what has fallen, a regularly rebalanced portfolio of volatile, imperfectly correlated assets can grow faster than its components' weighted average growth. This extra growth is called the **rebalancing premium** or **diversification return**.

**What it's used for:** Using gold's low or negative correlation with equities in crises to reduce portfolio drawdowns, and capturing a modest, mechanical return boost.

**How to use it:**
1. Pick a target, e.g. 10% gold, 90% global equities.
2. Pick a rule: rebalance yearly, or when the weight drifts outside a band such as 7–13%.
3. **Worked example:** Start £9,000 equities / £1,000 gold. Over the year equities +20% → £10,800; gold −10% → £900. Total £11,700; gold weight 7.7%. Target gold = 10% × £11,700 = £1,170 → buy **£270** gold and sell £270 of equities.
4. **The size of the premium:** a common approximation is diversification return ≈ ½ × (weighted average of the assets' variances − portfolio variance). Two assets each with 20% volatility, zero correlation, held 50/50: average variance = 0.20² = 0.04; portfolio variance = 0.5² × 0.04 + 0.5² × 0.04 = 0.02; premium ≈ ½ × (0.04 − 0.02) = **0.01, about 1% a year**. With a 10% gold weight the effect is much smaller.
5. Do it inside an ISA or SIPP if you can, so rebalancing sales don't trigger Capital Gains Tax (→ Section 17).

**Why it's good:** It's mechanical, enforces buy-low/sell-high discipline, and research supports the mathematical effect (Erb & Harvey 2006; Willenbrock, *Financial Analysts Journal*, 2011, who argue much of the historical "commodity return" came from rebalancing).

**Why it's bad / risks:** The premium is not free money: it depends on assets mean-reverting relative to each other. If one asset trends strongly for years, rebalancing keeps selling the winner. Frequent rebalancing adds costs and, outside tax wrappers, tax.

**Expert notes:** Larger premiums need high volatility and low correlation, which gold provides relative to equities for much of its history. Many published studies of 5–15% gold allocations show lower drawdowns for a balanced portfolio, but results depend heavily on the period. Gold's equity correlation is not stable; in liquidity crunches (March 2020, late 2008) gold initially fell *with* equities as people sold what they could.

**Scorecard:** Evidence **A** for the mechanism; the size of the premium is modest and period-dependent. Cost sensitivity **Low**. Suits: long-term investors and anyone running a core (→ 10.6).

**Related:** → 10.4 Buy-and-hold · → 10.32 Combining strategies · → 05 What moves the gold price · → 11.26 Regime analysis

---

## 10.8 — Trend following & time-series momentum: the evidence

**Level:** 🟡 Intermediate

**What it is:** **Trend following** means buying a market that has been rising and selling (or shorting) one that has been falling, then holding until the trend reverses. The academic name is **time-series momentum** (TSMOM): a market's *own* past return predicts its future return. (This differs from *cross-sectional* momentum, which compares markets with each other → 10.12.)

**What it's used for:** It is the core strategy of **CTAs** (commodity trading advisors, the trend-following funds) and one of the best-documented strategies in finance. Gold is in almost every CTA's portfolio.

**How to use it (classic academic version):**
1. At each month-end, look at gold's return over the past 12 months (excess return, i.e. above the cash rate).
2. If positive, be long for the next month; if negative, be short (or flat, for a long-only version).
3. Scale the position to a target volatility. **Example:** you target 10% annual volatility on a £20,000 account. Gold's recent annualised volatility is 20%. Position size = 10% ÷ 20% = 0.5 × equity = **£10,000 of gold exposure**. If gold's volatility rises to 30%, you cut exposure to about £6,667.
4. Rebalance monthly. Costs are low because you trade rarely.

**What the evidence says:**
- **Moskowitz, Ooi & Pedersen, "Time Series Momentum"** (*Journal of Financial Economics*, 2012) found significant time-series momentum in each of the **58 liquid futures** markets they studied (equity indices, currencies, commodities, bonds), using mainly a 12-month look-back and 1-month holding period. The effect persisted for about a year and then partly reversed.
- **Hurst, Ooi & Pedersen, "A Century of Evidence on Trend-Following Investing"** (*Journal of Portfolio Management*, 2017) tested 67 markets from 1880 to 2016 using a blend of 1-, 3- and 12-month signals, and found positive average returns in every decade, low correlation with stocks and bonds, and strong performance in most of the biggest equity crises.
- These are *diversified portfolio* results. A single market like gold gives a much noisier record.

**Why it's good:** Strong, long-run, multi-market evidence. Few trades, so costs are low. It tends to make money in big, sustained moves, including crises, which complements a stock-heavy portfolio.

**Why it's bad / risks:** Low win rate (often 35–45% of trades) and long, painful flat or losing periods; trend following had a poor stretch in the 2010s. It gets **whipsawed** (repeatedly stopped in and out) in choppy, range-bound gold markets. It's always late at turning points: you give back part of every trend.

**Expert notes:** The edge appears to come from slow-moving investor behaviour (initial under-reaction, later over-reaction) and from hedgers' and central banks' flows. Professionals blend several look-backs, size by volatility, and run 50+ markets so gold is one bet among many. A gold-only trend system will often have a lower Sharpe ratio than the published diversified results.

**Scorecard:** Evidence **A** (diversified); **B** for gold alone. Cost sensitivity **Low**. Suits: patient, rules-based people who can tolerate many small losses and long dry spells; works with a weekly check-in.

**Related:** → 10.9 How CTAs behave · → 10.10 MA crossovers · → 10.11 Donchian & Turtles · → 09 Positioning & flow data · → 11.26 Regime analysis

---

## 10.9 — How trend followers (CTAs) behave in gold

**Level:** 🟠 Advanced

**What it is:** CTAs and other systematic trend funds manage large sums using rules like those in 10.8. Because many use similar signals, their combined buying and selling can be a big source of **flow** in gold futures, especially at trend changes.

**What it's used for:** Understanding sudden accelerations and reversals that have no news behind them, and anticipating when systematic money is likely to add to or cut gold positions.

**How to use it:**
1. Know their typical rules: moving-average crossovers, breakouts and return-sign signals over roughly 1–12 months, with positions scaled down when volatility rises (**volatility targeting**).
2. Watch the conditions that force them to act: a sharp volatility spike makes them cut size in *both* directions; a break of widely watched levels (e.g. the 50-, 100- and 200-day averages, multi-month highs/lows) can trigger entries or exits together.
3. Use positioning data as a cross-check: the CFTC's weekly **Commitments of Traders** "managed money" category is a rough proxy for speculative funds, including CTAs (→ Section 09).
4. **Example reasoning:** gold has rallied for six months, managed-money longs are near multi-year highs, and volatility doubles after a surprise rate hike. Vol-targeting funds must cut exposure roughly in half even if their trend signal is still "long". That forced selling can deepen a sharp drop, as some commentators argued happened in parts of gold's 2026 decline ⏳ (attribution of any single move to CTAs is always an estimate).

**Why it's good:** Helps explain "air pockets" and momentum bursts, and why moves often accelerate through obvious levels.

**Why it's bad / risks:** Nobody outside the funds sees their real positions; bank "CTA positioning models" are estimates and can be wrong. Trading against CTA flow is front-running a guess.

**Expert notes:** CTAs as a group are typically a small share of total gold open interest compared with physical, central-bank and ETF flows over long horizons, but their effect is concentrated in short windows. Volatility targeting means they *sell into* volatility spikes, which can add to crash-like moves, and slowly re-buy as volatility falls.

**Scorecard:** This is market knowledge rather than a standalone strategy. Evidence for CTA flow effects is **B** (practitioner research, hard to measure). Suits: intermediate to advanced swing traders.

**Related:** → 10.8 Trend following evidence · → 09 Positioning & flow data · → 08 Sessions, liquidity & market microstructure

---

## 10.10 — Moving-average crossover systems

**Level:** 🔵 Beginner

**What it is:** A **moving average (MA)** is the average closing price over the last N bars (a 50-day simple MA averages the last 50 daily closes). A **crossover system** goes long when a fast MA crosses above a slow MA and exits (or goes short) when it crosses back below. The famous **50/200-day** version is called the "golden cross" (50 crosses above 200) and "death cross" (50 crosses below 200).

**What it's used for:** The simplest mechanical form of trend following (→ 10.8), often the first system people test.

**How to use it:**
1. Choose the averages: 50/200 days (slow, few trades), 20/100, or 10/50 (faster, more trades, more whipsaws).
2. Rules: when the 50-day MA closes above the 200-day MA, buy at the next day's open; when it closes below, sell at the next open. Long-only or long/short.
3. Add volatility-based sizing: risk a fixed % of equity with a stop at, say, 3 × ATR.
4. **Worked example (UK spread bet):** £10,000 account, risk 1% = £100. Gold's daily ATR ≈ $60, so a 3 × ATR stop = $180 below entry. If your broker's gold spread bet is staked in £ per $1 move (brokers define a "point" differently, sometimes $0.10, so check), stake = £100 ÷ 180 = **£0.55 per point**. If gold falls $180 to your stop, you lose 180 × £0.55 = £99.
5. Test it on decades of data with costs (→ Section 11), and compare with buy-and-hold.

**Why it's good:** Simple, objective, hard to overfit with only two parameters, and low turnover. A long-only 50/200 rule on gold historically sat out large parts of some bear markets (such as much of 2013–2015), which a holder could not.

**Why it's bad / risks:** Late in, late out: a 50/200 cross can come months after the turn and give back a big chunk of the move. In sideways years it whipsaws. Results swing a lot depending on which pair of averages you pick, which tempts you to optimise (→ 11.27).

**Expert notes:** Academic tests of MA rules (e.g. Brock, Lakonishok & LeBaron, 1992, on US stocks) found predictive power in older data. Later work that adjusted for data snooping (Sullivan, Timmermann & White, *Journal of Finance*, 1999) found much of the apparent edge faded in later periods. Treat the exact parameters as unimportant; a robust system works across a *range* of parameters. Exponential MAs (EMAs), which weight recent prices more, behave similarly.

**Scorecard:** Evidence **B**. Cost sensitivity **Low** (slow versions) to **Medium** (fast versions). Suits: beginners who want a first mechanical system and can check charts once a day or week.

**Related:** → 10.8 Trend following · → 10.11 Donchian breakouts · → 07 Technical analysis for gold · → 11.27 Parameter robustness

---

## 10.11 — Breakout systems: Donchian channels & the Turtle rules

**Level:** 🟡 Intermediate

**What it is:** A **Donchian channel** (named after Richard Donchian, an early trend-following fund manager) plots the highest high and lowest low of the last N days. A **breakout system** buys when price exceeds the N-day high and sells when it falls below the N-day low. The most famous version is the **Turtle Trading** rules, taught by Richard Dennis and William Eckhardt to a group of trainees in 1983.

**What it's used for:** Catching big trends early in their life, with clear, objective entries and exits.

**How to use it (Turtle-style, as publicly described):**
1. **N** = the 20-day average true range (ATR), i.e. gold's typical daily move in dollars.
2. **Entry:** System 1 buys a break of the 20-day high (exit on a 10-day low); System 2 buys a break of the 55-day high (exit on a 20-day low). Mirror rules for shorts.
3. **Unit size:** 1 unit = the position where a move of 1 N equals 1% of equity.
4. **Stop:** 2 N from entry (so each unit risks about 2% of equity).
5. **Pyramiding:** add a unit every ½ N in your favour, up to 4 units, moving stops up.
6. **Worked example:** equity $50,000 → 1% = $500. Gold N = $60. Unit = $500 ÷ $60 = 8.33 → **8 oz**. Breakout entry at $3,800; stop 2 N = $120 lower at **$3,680**. Risk = 8 × $120 = $960 (1.9% of equity). Add another 8 oz at $3,830, $3,860 and $3,890 if the trend continues, raising stops each time.

**Why it's good:** Breakouts guarantee you're in every big trend. Clear rules, easy to automate, and well suited to volatile trending periods like 2024–early 2026 in gold.

**Why it's bad / risks:** Most breakouts fail; win rates of 30–40% are typical, and gold often makes **false breakouts** (it pokes above a high, triggers stops and entries, then reverses). Pyramiding concentrates risk at trend tops. The Turtles' famous returns came in a strong period for trend following in the 1980s; the publicly released rules have done far less well since.

**Expert notes:** Breakout and MA systems are close cousins: both are noisy measures of the same time-series momentum (→ 10.8), and they tend to perform similarly over long periods. Breakouts react faster to sudden trends; MAs are smoother. Fills matter: breakout orders often fill worse than the level (slippage), especially at the London or New York open, so model it (→ 11.19).

**Scorecard:** Evidence **B** (part of the trend-following family; the specific Turtle parameters have no special magic). Cost sensitivity **Low–Medium**. Suits: rules-based traders who can sit through many small losses.

**Related:** → 10.8 Trend following · → 10.10 MA crossovers · → 12 Risk management & position sizing · → 11.19 Fill assumptions

---

## 10.12 — Cross-sectional momentum across commodities

**Level:** 🟠 Advanced

**What it is:** **Cross-sectional momentum** ranks a group of markets by their recent returns and buys the strongest while selling (or avoiding) the weakest. In commodities you might rank 20–30 futures (gold, silver, copper, oil, grains, etc.) by their past 12-month return and go long the top fifth and short the bottom fifth. Gold is just one member of the basket.

**What it's used for:** A research-backed way to decide *whether gold, or silver, platinum, copper, etc.* deserves to be in your long book right now, and a diversified strategy in its own right.

**How to use it:**
1. Universe: a fixed list of liquid commodity futures (avoid adding markets *because* they did well; that's survivorship bias → 11.9).
2. Signal: the return over the past 12 months, skipping the most recent month (a common "12-1" convention, to avoid short-term reversal).
3. Portfolio: long the top 20%, short the bottom 20%, equal risk-weighted; rebalance monthly.
4. **Simple metals-only version:** each month, rank gold, silver, platinum and palladium by 6-month return; hold the top one or two. This is far less robust because four markets are too few.

**What the evidence says:** Miffre & Rallis ("Momentum strategies in commodity futures markets", *Journal of Banking & Finance*, 2007) and Asness, Moskowitz & Pedersen ("Value and Momentum Everywhere", *Journal of Finance*, 2013) found momentum returns across commodity futures, among other asset classes. Like all momentum, it suffers occasional sharp **momentum crashes** at market turning points.

**Why it's good:** Diversified, research-supported, and it gives you a disciplined way to rotate between precious metals instead of falling in love with gold.

**Why it's bad / risks:** It needs futures access to many markets (or a fund that does it); retail spread-bet costs on less liquid commodities are high. With only a few metals, results are mostly noise. Short positions in commodities can be hit by squeezes.

**Expert notes:** Most of the long-run return in these studies comes from the *combination* of many markets; gold alone contributes little. For retail traders the practical use is as a filter: avoid being long gold in a month when it ranks near the bottom of its peers, and vice versa.

**Scorecard:** Evidence **A** (diversified commodity baskets); **C** for small metals-only versions. Cost sensitivity **Medium**. Suits: advanced traders with futures access or those using it as a filter.

**Related:** → 10.8 Time-series momentum · → 10.21 Carry & roll yield · → 14 Related markets (silver, PGMs, miners, ratios, FX)

---

## 10.13 — Mean reversion

**Level:** 🟡 Intermediate

**What it is:** **Mean reversion** assumes that prices that move unusually far from a "normal" level (an average, a band) tend to snap back. Typical tools: **Bollinger Bands** (a moving average ± 2 standard deviations), **RSI** (the relative strength index, an oscillator from 0–100 measuring recent up-moves vs down-moves), or a **z-score** (how many standard deviations price is from its average).

**What it's used for:** Buying short-term dips and selling short-term spikes, usually holding for hours to a few days. It's the opposite bet to trend following.

**How to use it (example short-term rules):**
1. Only trade in the direction of the longer trend (e.g. longs only when price is above the 200-day MA). This filter matters a lot.
2. Entry: the 2-period RSI closes below 10 (a sharp, short pullback). Buy at the next open.
3. Exit: close above the 5-day MA, or after 5 days, whichever is first.
4. Stop: fixed at 2.5 × ATR, or a time stop only (many mean-reversion systems perform worse with tight stops; you must test this).
5. **Z-score version example:** 20-day average $3,750, 20-day standard deviation $40, price $3,660. z = (3,660 − 3,750) ÷ 40 = **−2.25**. Rule: buy when z < −2, exit when z > 0.

**Why it's good:** High win rates (often 60–70% in backtests), which feels good, and it complements trend following because the two often make money at different times.

**Why it's bad / risks:** Gold is a *trending* market on medium horizons (→ 10.8); buying a "too low" gold price in a real downtrend (as in 2013 or the second half of 2026) gives you a string of losses. Mean-reversion returns are typically many small wins and occasional big losses, a negatively skewed profile that can hide risk. Small average gains make it cost-sensitive.

**Expert notes:** Published evidence for short-term mean reversion is stronger in equity indices and individual stocks than in gold. On daily gold data, simple rules like RSI(2) tend to show weak and unstable results once realistic CFD costs are included, in our assessment; there is little peer-reviewed work specific to gold. If you trade it, the trend filter and strict sizing are what keep you alive.

**Scorecard:** Evidence **C** for gold (B for some equity index versions). Cost sensitivity **High**. Suits: active traders who prefer high win rates and can accept occasional sharp losses; needs daily attention.

**Related:** → 10.14 Range trading · → 10.8 Trend following · → 07 Technical analysis for gold · → 11.23 Win rate vs payoff

---

## 10.14 — Range trading

**Level:** 🔵 Beginner

**What it is:** Buying near the bottom (**support**) and selling near the top (**resistance**) of a sideways price range, on the assumption the range will hold.

**What it's used for:** Gold spends long periods going nowhere between big moves. Range trading tries to profit in those quiet periods.

**How to use it:**
1. Identify a clear range with at least two touches of each boundary, on the timeframe you trade.
2. **Example:** in early-to-mid December 2026 gold traded roughly between **$3,650** and **$3,820** ⏳ (based on news reports of that period; illustrative).
3. Buy near support only on a sign of rejection (e.g. a daily close back inside the range after a dip below). Stop beyond the range: e.g. buy $3,665, stop $3,625 (−$40).
4. Target just below resistance: $3,800 (+$135). Reward-to-risk = 135 ÷ 40 ≈ **3.4 : 1**.
5. If the range breaks on a daily close, stop range trading and consider switching to a breakout or trend approach (→ 10.11).

**Why it's good:** Clear levels make stops and targets easy to define, and good reward-to-risk is possible.

**Why it's bad / risks:** Ranges are only obvious *in hindsight*. The trade that finally breaks the range is often a big loser, especially if a news event gaps price through your stop. Everyone sees the same levels, so stops cluster just beyond them and get "run" (triggered by a quick spike).

**Expert notes:** There is little rigorous evidence that support and resistance levels have predictive power in gold beyond what chance would produce; some studies of currency markets found that round numbers and widely published levels do attract order clustering. Use options-market information (large open interest at strikes) and volatility regime (low and falling volatility favours ranges) as context.

**Scorecard:** Evidence **C**. Cost sensitivity **Medium**. Suits: patient swing traders who are happy to do nothing for long stretches.

**Related:** → 10.13 Mean reversion · → 10.11 Breakout systems · → 07 Technical analysis for gold · → 08 Sessions, liquidity & market microstructure

---

## 10.15 — Intraday sessions: Asian range breakout

**Level:** 🟡 Intermediate

**What it is:** Gold trades almost 24 hours a day, but activity varies by **session**: Asia (Tokyo, Shanghai, Singapore, Hong Kong; roughly 00:00–07:00 UK time), London (from about 07:00–08:00 UK), and New York (from about 13:00 UK). The **Asian range breakout** marks the high and low of the quieter Asian session and trades a break of that range once London liquidity arrives.

**What it's used for:** An intraday system with clear levels and a defined trading window, popular with UK traders because it fits a morning routine.

**How to use it:**
1. Define the Asian range: high and low from 00:00 to 07:00 UK time (use one fixed definition and keep it; summer/winter clock changes matter → 11.6).
2. Place a buy-stop a small buffer above the high and a sell-stop below the low (one-cancels-other).
3. Stop: the opposite side of the range, or the range midpoint for a tighter version.
4. Target: 1–2 × the range size, or exit at a fixed time (e.g. 12:00 UK) if not hit.
5. **Worked example:** Asian range $3,712–$3,731 ($19). Buy-stop at $3,733, stop at $3,710 (risk $23/oz). Target 1.5R = $3,733 + $34.50 = **$3,767.50**. Position: risking £150 with GBP/USD at 1.33 → $199.50 ÷ $23 ≈ **8.7 oz**, round down to 8 oz.
6. Skip days with major scheduled news inside the window, or days where the Asian range is unusually wide (much of the day's move has already happened).

**Why it's good:** Objective, time-bounded, and you know your risk before the session starts.

**Why it's bad / risks:** Many breakouts at the London open are **false**: price breaks one side, triggers orders, then reverses through the other. Spreads are wider just before and at the open, so fills are worse than backtests on mid prices suggest. Daily trading means costs pile up.

**Expert notes:** Gold's volatility does rise when London and then New York open, which is the real basis for session strategies (→ Section 08). Whether a *simple* Asian-range breakout has an edge after costs is unproven; there are no strong peer-reviewed studies on it for gold, and most online backtests ignore spread widening and slippage. Test it on tick or 1-minute data with realistic spreads (→ 11.16, 11.19).

**Scorecard:** Evidence **C**. Cost sensitivity **High**. Suits: UK-based day traders with free mornings.

**Related:** → 10.16 London open · → 10.18 Opening-range breakout · → 08 Sessions, liquidity & market microstructure · → 11.6 Timezones & daily bars

---

## 10.16 — Intraday sessions: London open & the LBMA auctions

**Level:** 🟡 Intermediate

**What it is:** London is the centre of the global over-the-counter (OTC, traded directly between banks rather than on an exchange) physical gold market. Liquidity jumps from about 07:00–08:00 UK time. Twice a day, at **10:30 and 15:00 London time**, the **LBMA Gold Price** (the benchmark auction run by ICE Benchmark Administration; formerly the "London fix") sets reference prices used by producers, refiners, central banks and funds.

**What it's used for:** Timing intraday trades around the predictable rise in volume at the London open and around the two auctions.

**How to use it (common approaches, all unproven for retail):**
1. **London open momentum:** trade in the direction of the first strong move after 08:00 if it breaks the Asian range (→ 10.15).
2. **London open fade:** if gold rallied sharply in Asia, look for London to reverse part of the move. Requires a rejection signal; otherwise it's guessing.
3. **Auction awareness:** avoid placing tight stops right before 10:30 and 15:00 because volume and short spikes cluster around the auctions.
4. **Worked example of the cost of bad timing:** you buy 5 oz at 07:59 when your broker's spread has widened to $0.80 instead of the usual $0.30. Extra cost = 5 × $0.50 = **$2.50** per trade. At 200 trades a year that's $500 of avoidable cost on a small account.

**Why it's good:** Predictable liquidity and volatility windows give structure to an intraday routine.

**Why it's bad / risks:** The open is when spreads, slippage and false moves are worst. "Smart money traps" talk is mostly unfalsifiable storytelling.

**Expert notes:** Academic work has documented unusual price behaviour around the old London PM fix (e.g. Caminschi & Heaney, *Journal of Futures Markets*, 2014). In 2014 the FCA fined Barclays £26 million after a trader manipulated the gold fix in 2012 to avoid paying out on a client option. The fix was replaced in 2015 by the electronic, independently administered LBMA Gold Price auction. Patterns found in pre-2015 data may not survive this change, which is a classic **regime change** problem (→ 11.26).

**Scorecard:** Evidence **C** for retail strategies. Cost sensitivity **High**. Suits: UK-based intraday traders.

**Related:** → 10.15 Asian range breakout · → 10.17 New York open · → 02 How the gold market works · → 08 Sessions, liquidity & market microstructure · → 15 History & case studies

---

## 10.17 — Intraday sessions: New York open & the US data window

**Level:** 🟡 Intermediate

**What it is:** The busiest hours for gold are usually the **London/New York overlap**, roughly 13:00–17:00 UK time. Key moments (UK times, for most of the year):
- **13:20** — the traditional start of COMEX gold's main trading day (08:20 New York). Electronic CME Globex trading itself runs nearly 24 hours, Sunday evening to Friday.
- **13:30** — major US data releases at 08:30 New York (CPI inflation, NFP jobs report, retail sales, PCE, GDP).
- **14:30** — the US stock market opens (09:30 New York).
- **15:00** — the LBMA Gold Price PM auction.
- **18:30** — around the COMEX gold daily settlement (13:30 New York).
For a few weeks each March and late October/early November, the US and UK change clocks on different dates, so these times shift by one hour. Always check.

**What it's used for:** Intraday traders focus on this window because volume, volatility and news all peak here.

**How to use it:**
1. Know the calendar: which releases are due today and at what time (→ Section 06).
2. Don't hold tight-stop intraday positions into 13:30 on big data days unless that *is* your strategy (→ 10.19).
3. Common setups: trade the direction of the first 15–30 minutes after 13:30 or 14:30 (→ 10.18), or fade an extreme spike once spreads normalise.
4. **Worked example of volatility scaling:** if gold's average 1-hour range at 03:00 UK is $8 and at 13:30–14:30 it's $25, a $10 stop is wide in Asia but tight in New York. Size each session by its own typical range: risking $200 with a stop of 1 × hourly range → 25 oz in Asia ($200 ÷ $8) versus 8 oz in New York ($200 ÷ $25).

**Why it's good:** The most liquid window, with the tightest spreads outside the news seconds, and plenty of movement.

**Why it's bad / risks:** In the seconds around releases, spreads blow out and prices gap; stop orders fill far from their level. Retail traders compete with algorithms reacting in microseconds.

**Expert notes:** COMEX futures dominate intraday price discovery during US hours, and spot/CFD prices follow them. If you trade spot CFDs, the price you see is your broker's quote derived from these markets, plus their spread. Strategies built on old pit-session data may not match today's nearly 24-hour electronic market.

**Scorecard:** Evidence **C** for retail strategies. Cost sensitivity **High**. Suits: UK traders free in the afternoon; those who can stay disciplined around news.

**Related:** → 10.18 Opening-range breakout · → 10.19 Event & news trading · → 06 Economic calendar & event trading · → 08 Sessions, liquidity & market microstructure

---

## 10.18 — Opening-range breakout (ORB)

**Level:** 🟡 Intermediate

**What it is:** The **opening range** is the high and low of the first N minutes (commonly 5, 15 or 30) after a session opens. An **ORB** strategy buys a break above that range or sells a break below it, betting that the early move sets the day's direction.

**What it's used for:** A classic, simple day-trading system for markets with a clear open. For gold, traders usually pick 08:00 UK (London), 13:20 UK (COMEX) or 14:30 UK (US stocks).

**How to use it:**
1. Choose one open and one range length; don't switch between them depending on which looked best last week.
2. Mark the high/low of the opening range, e.g. 14:30–14:45 UK.
3. Enter on a break (stop order a few cents beyond the range); stop at the opposite side or the midpoint.
4. Exit at the end of the US session, at a multiple of the range, or with a trailing stop.
5. **Worked example:** the 14:30–14:45 range is $3,744–$3,758 ($14). Buy-stop $3,759, stop $3,751 (midpoint), risk $8/oz. Risking $160 → **20 oz**. Close at 20:00 UK. If gold trends to $3,790, profit = 20 × $31 = **$620** before costs; costs at $0.50/oz round trip = $10.
6. Add a filter: only trade when the opening range is smaller than average (a "compressed" open), or when the daily trend agrees.

**Why it's good:** Simple, objective, easy to backtest and automate, defined risk.

**Why it's bad / risks:** Many breakouts reverse (false breaks), especially on quiet days. Win rates are often low; the strategy relies on occasional big trend days. Costs and slippage on stop entries hurt.

**Expert notes:** Some recent practitioner papers report positive ORB results on US equity index ETFs and futures, but there is little rigorous public evidence for ORB on gold specifically, and results are sensitive to range length, time filters and cost assumptions. Treat any parameters you find online as hypotheses, and run them through the three-period method (→ 11.15).

**Scorecard:** Evidence **C** for gold. Cost sensitivity **High**. Suits: day traders, particularly anyone automating a strategy (→ Section 19).

**Related:** → 10.15 Asian range breakout · → 10.17 New York open · → 11.15 Three-period gate method · → 19 Automation & trading bots

---

## 10.19 — Event & news trading

**Level:** 🟠 Advanced

**What it is:** Trading around scheduled events (US CPI, NFP, FOMC rate decisions and press conferences, PCE, Bank of England decisions) or unscheduled shocks (wars, sanctions, central-bank purchase announcements, tariff news). Gold reacts mainly to anything that changes expected US interest rates, the dollar, or fear.

**What it's used for:** Capturing large, fast moves, or deliberately staying out of the way of them.

**How to use it (three honest approaches):**
1. **Stand aside:** flatten or widen stops before tier-1 releases. For most retail traders this is the best "strategy".
2. **Trade the second move:** wait 5–15 minutes after the release for spreads to normalise, then trade the direction that holds (e.g. a break of the first 5-minute range in the direction of the surprise).
3. **Trade the surprise systematically:** compare the actual figure with the consensus forecast. Hotter-than-expected US inflation tends to push yields and the dollar up and gold down, and vice versa, but the *rates-market reaction* matters more than the headline.
4. **Worked example of event slippage:** you're long 10 oz with a stop at $3,740 before a hot CPI print. Gold gaps from $3,752 to $3,724 in two seconds, and your stop fills at **$3,725**. Planned loss: 10 × ($3,752 − $3,740) = $120. Actual loss: 10 × $27 = **$270**, more than double. A **guaranteed stop** (offered by some UK brokers for a fee) would cap it at $3,740.
5. Read Section 06 for the calendar, consensus sources and typical gold reactions.

**Why it's good:** Events create the biggest, most predictable *volatility* windows. Standing aside around them is one of the easiest ways to cut losses.

**Why it's bad / risks:** Retail traders are the slowest participants; algorithms read and trade the release within milliseconds. Spreads can widen many times their normal level, and fills are unpredictable. The "obvious" direction is often wrong because the market already priced the expected outcome ("buy the rumour, sell the fact").

**Expert notes:** Professionals focus on positioning and pricing before the event (what's priced into rate futures, options-implied moves) rather than the headline. The options market's implied move (→ 10.23) tells you how big a move is expected; trading only when you believe it is mispriced is a more defensible edge than guessing direction.

**Scorecard:** Evidence **C** for retail directional event trading (standing aside: sound risk practice). Cost sensitivity **High**. Suits: experienced traders with fast execution and strict risk rules.

**Related:** → 06 Economic calendar & event trading · → 05 What moves the gold price · → 10.23 Straddles & implied moves · → 12 Risk management & position sizing

---

## 10.20 — Seasonality: what the evidence really says

**Level:** 🟡 Intermediate

**What it is:** **Seasonality** means price patterns that repeat at the same time of year. Gold commentary often cites strength from late summer into autumn and around January, linked to physical demand: Indian festival and wedding season (Diwali, Akshaya Tritiya), Chinese New Year buying, and jewellery restocking.

**What it's used for:** As a mild tilt or timing filter, never as a standalone reason to trade.

**How to use it:**
1. Check the evidence first (below), then test any seasonal rule over decades, split into separate periods (→ 11.13).
2. A simple test: buy gold at the start of September, sell at the end of November; compare with holding all year.
3. If you use seasonality, use it as a *filter* (e.g. a bit more size on long trend signals in a favourable season), not as a trigger.

**What the evidence says:**
- **Baur, "The autumn effect of gold"** (*Research in International Business and Finance*, 2013) studied 1980–2010 and found **September and November** were the only months with positive, statistically significant gold returns. He suggested explanations including Indian wedding-season demand and investor hedging.
- Later work (e.g. a 2024 study in the *International Journal of Management and Economics*) found the autumn effect had weakened or shifted in other sample periods.
- Seasonal studies test 12 months, so some months *will* look significant by chance (multiple testing → 11.11). An effect discovered in one period and then weakening after publication is a classic pattern.

**Why it's good:** Physical demand cycles are real and explainable, and seasonality is cheap to check.

**Why it's bad / risks:** Seasonal effects are small compared with gold's normal monthly swings and easily swamped by macro news. A "September effect" would not have saved you in a big macro-driven decline. Chart sellers love seasonal charts because they look convincing and are hard to disprove in the short run.

**Expert notes:** Treat seasonality as **weak (category b: widely believed, weak evidence)**. Changes in market structure (central-bank buying, ETF flows, Chinese investment demand) now drive gold far more than jewellery seasons did in the 1980s–2000s.

**Scorecard:** Evidence **C** (some older, significant results that have not held up reliably). Cost sensitivity **Low**. Suits: anyone, as a minor filter only.

**Related:** → 05 What moves the gold price · → 11.11 Multiple testing · → 02 How the gold market works

---

## 10.21 — Carry & roll yield in gold

**Level:** 🟠 Advanced

**What it is:** **Carry** is the return you earn (or pay) just for holding a position if prices don't change. In futures, it shows up as **roll yield**: the gain or loss from selling an expiring contract and buying the next one. Gold futures are almost always in **contango** (later contracts priced higher than nearer ones), because the forward price ≈ spot × (1 + dollar interest rate − **gold lease rate**). The lease rate is what banks pay to borrow physical gold; it's usually low.

**What it's used for:** Understanding what holding gold through futures, CFDs or spread bets *really* costs, and why commodity "carry" strategies rarely favour gold.

**How to use it:**
1. **Estimate the forward:** spot $3,750, US rate ~4.0% (the Fed's target range was 4.00–4.25% after its December 2026 hike ⏳), lease rate ~0.5%. One-year forward ≈ 3,750 × (1 + 0.04 − 0.005) = **$3,881.25**.
2. **Interpret it correctly:** a long futures position "rolls down" towards spot, losing about 3.5% a year relative to spot. But a futures buyer keeps their cash and earns interest on it. So futures ≈ spot holding minus storage/lease effects; the contango is mostly the cost of money, not a hidden fee.
3. **CFD/spread-bet reality check:** brokers charge overnight financing, usually a benchmark rate plus a markup (often around 2.5–3% a year ⏳; it varies a lot by broker). **Example:** long 10 oz at $3,750 ($37,500) at an all-in 7% a year = $37,500 × 0.07 ÷ 365 ≈ **$7.19 per night**, about **$2,625 a year**. Holding a leveraged gold CFD for a year can cost far more than an ETC's 0.1–0.4% fee.
4. **Carry as a strategy:** across many commodities, rank markets by their futures curve slope; buy those in **backwardation** (near contracts above far ones, signalling scarcity) and sell those in steep contango. Gold usually sits near the "low carry" end.

**What the evidence says:** Koijen, Moskowitz, Pedersen & Vrugt ("Carry", *Journal of Financial Economics*, 2018) found carry predicts returns across many asset classes, including commodities. Gorton & Rouwenhorst (2006) and later work link commodity curve shape to inventories. These are diversified-basket results; there is no meaningful standalone carry strategy in gold alone because its curve is so stable.

**Why it's good:** Understanding carry prevents a very common mistake: holding leveraged CFDs for months as a "long-term investment".

**Why it's bad / risks:** Lease rates can spike during physical squeezes (as in the London precious-metals market in October 2025, most dramatically in silver), briefly flattening or inverting the curve and hurting spread trades.

**Expert notes:** A gold curve flattening or inverting is a signal of physical tightness worth watching. For long holding periods, compare total cost: ETC fee vs CFD financing vs futures roll plus commission (→ Section 04).

**Scorecard:** Evidence **A** for diversified commodity carry; **N/A** for gold alone (use it as cost knowledge and a tightness indicator). Cost sensitivity **Medium**. Suits: intermediate to advanced traders; essential knowledge for anyone holding leveraged gold overnight.

**Related:** → 03 Ways to own & trade gold · → 04 Brokers, platforms & trading costs (UK) · → 10.12 Cross-sectional momentum · → 11.18 Financing costs

---

## 10.22 — Volatility strategies I: covered calls & selling puts

**Level:** 🟠 Advanced

**What it is:** An **option** gives the right, not the obligation, to buy (**call**) or sell (**put**) at a fixed price (**strike**) before a date (**expiry**). The buyer pays a **premium** to the seller. A **covered call** means owning gold exposure and selling a call against it: you collect premium but give up gains above the strike. A **cash-secured put** means selling a put while holding cash to buy if the price falls to the strike.

**What it's used for:** Generating income from an existing gold holding, or getting paid to wait to buy gold at a lower price.

**How to use it:**
1. **Access:** options on COMEX gold futures (the standard contract covers 100 oz), some UK spread-bet/CFD providers' options on spot gold ⏳, or options on US-listed gold ETFs. UK retail investors are often blocked from buying US-listed ETFs themselves because of UK product-disclosure rules ⏳ (check with your broker).
2. **Covered call worked example (illustrative):** you hold 100 shares of a gold ETF at $340 ($34,000). You sell one 1-month $355 call for $4.50 = **$450**.
   - If the ETF ends at $370: you're called away at $355. Gain = ($355 − $340 + $4.50) × 100 = **$1,950**, versus $3,000 for simply holding.
   - If it ends at $320: loss = ($320 − $340 + $4.50) × 100 = **−$1,550**, versus −$2,000 holding.
   - Breakeven = $340 − $4.50 = $335.50.
3. **Cash-secured put example:** sell a 1-month $325 put for $4.00. If the ETF falls below $325 you buy at an effective **$321**; otherwise you keep $400.
4. Choose strikes using **delta** (the option's sensitivity to the price; roughly the probability of finishing in the money). Many income sellers use 0.20–0.30 delta calls.

**Why it's good:** Smoother returns and some income in flat or slowly rising markets.

**Why it's bad / risks:** You cap the upside in exactly the big rallies that make gold worth owning (2024–early 2026 would have been painful for covered-call writers), while keeping almost all the downside. Option spreads and commissions are significant for small accounts. Tax treatment of options in the UK needs care (→ Section 17).

**Expert notes:** Research on equity index buy-write strategies (e.g. the Cboe S&P 500 BuyWrite index) shows lower volatility than the index with broadly similar or lower long-run returns; gold-specific evidence is thinner. The profit, when there is one, comes from the **volatility risk premium**: implied volatility (what options price in) tending to exceed the volatility that actually happens (→ 10.23).

**Scorecard:** Evidence **B** (well-studied in equities, thin for gold). Cost sensitivity **Medium**. Suits: holders of gold who are willing to cap upside for income; needs options knowledge.

**Related:** → 10.23 Straddles & selling volatility · → 03 Ways to own & trade gold · → 17 UK tax & law · → 12 Risk management & position sizing

---

## 10.23 — Volatility strategies II: straddles, strangles & selling volatility

**Level:** 🔴 Expert

**What it is:** Strategies that bet on *how much* gold moves rather than which direction:
- **Long straddle:** buy a call and a put at the same strike; profits from a big move either way.
- **Long strangle:** the same with out-of-the-money strikes (cheaper, needs a bigger move).
- **Short straddle/strangle (selling volatility):** the reverse; you collect premium and profit if gold stays calmer than the options priced in.
**Implied volatility (IV)** is the volatility level built into option prices; **realised volatility** is what actually happens. The Cboe Gold ETF Volatility Index (GVZ) tracks implied volatility on a major US gold ETF's options.

**What it's used for:** Trading around events, expressing views on calm or turbulence, or harvesting the volatility risk premium.

**How to use it:**
1. **Read the implied move:** before an FOMC meeting, gold at $3,750, the at-the-money call costs $45 and the put $45. Straddle cost = **$90**, so the market prices roughly a ±$90 (±2.4%) move to expiry. Breakevens: **$3,660 and $3,840**.
2. **Long straddle logic:** buy only if you believe the move will be *bigger* than implied. On average, buyers overpay.
3. **Short strangle example:** sell a $3,600 put and a $3,900 call for $20 each = $40 credit on one 100-oz futures option pair ($4,000). If gold stays between the strikes, you keep $4,000. If gold falls $400 in a week to $3,350, the put is worth $250: loss = ($250 − $40) × 100 = **−$21,000**. Moves of that size did happen in 2026's sharp decline.
4. Size short-volatility positions by the worst plausible move (a stress test), not by margin.

**Why it's good:** The volatility risk premium is one of the better-documented premia in finance, at least in equity indices (Carr & Wu, "Variance Risk Premiums", *Review of Financial Studies*, 2009). Options let you make precise, limited-risk bets (long options) around events.

**Why it's bad / risks:** Selling volatility earns small, steady profits and occasionally loses years of gains in days: the textbook "picking up pennies in front of a steamroller". Long options lose value daily through **time decay (theta)** and usually lose on average. Option markets on gold are less liquid than equity index options, especially for smaller contracts and longer dates.

**Expert notes:** For gold, the size and consistency of the volatility risk premium is less well established in published research than for equity indices; treat it as plausible but unproven. Gold volatility often *rises* when gold rallies (unlike stocks, where volatility rises in sell-offs), so short calls can be especially dangerous in panic rallies. Professionals delta-hedge (neutralise direction) and manage **vega** (exposure to IV changes) and **gamma** (how fast delta changes).

**Scorecard:** Evidence **B** for selling volatility (with severe tail risk); **D** on average for buying straddles without a specific edge. Cost sensitivity **Medium–High**. Suits: experienced traders who understand option Greeks and can survive a tail event.

**Related:** → 10.22 Covered calls & puts · → 10.19 Event & news trading · → 12 Risk management & position sizing · → 21 Glossary

---

## 10.24 — Pairs & ratio trades (gold/silver and others)

**Level:** 🟠 Advanced

**What it is:** A **pairs** or **ratio trade** buys one market and sells a related one, betting on the *relationship* between them rather than the direction of either. The most popular in metals is the **gold/silver ratio** (gold price ÷ silver price: how many ounces of silver buy one ounce of gold). Others: gold/platinum, gold vs gold miners (→ 10.25), gold vs equities (e.g. the Dow/gold ratio), and gold in different currencies.

**What it's used for:** Taking views on relative value, for example "silver is cheap against gold", while reducing exposure to the general direction of precious metals.

**How to use it:**
1. Calculate the ratio. Gold $3,750 ÷ silver $44.12 = **85.0**.
2. Look at history: the ratio has ranged from the mid-teens (around 1980) to above 120 (March 2020), and fell to around 50 or below in early 2026 during silver's spike ⏳ (per news reports). It has **no fixed "normal" level**; long-run averages depend on the period you pick.
3. **Size the legs** so they are equal in value (dollar-neutral) or equal in risk (volatility-weighted; silver is typically more volatile, so you'd hold less of it by value).
4. **Worked example (dollar-neutral):** short 1 oz gold at $3,750, long 85 oz silver at $44.12 (≈ $3,750).
   - Silver rises to $50, gold unchanged → ratio 75. Profit = 85 × ($50 − $44.12) = **+$499.80**.
   - Gold rises to $4,125 and silver falls to $41 → ratio ≈ 100.6. Loss = −$375 (gold) + 85 × (−$3.12) = −$375 − $265.20 = **−$640.20**.
5. Statistically test the relationship before trading it: **cointegration** (a stable long-run relationship between two prices) using an Engle–Granger or Johansen test, then the **half-life** of deviations (how fast the spread tends to close).

**Why it's good:** Lower exposure to broad metal moves; it forces you to think about relative value.

**Why it's bad / risks:** The gold/silver ratio is **not reliably mean-reverting** over trading horizons: it can trend for years. "It's at an extreme so it must come back" has bankrupted many ratio traders. Two legs mean two sets of costs and financing. Silver is more volatile and can squeeze sharply (as in 1980, 2011 and 2025–26).

**Expert notes:** Formal cointegration between gold and silver is unstable: it appears in some samples and disappears in others. Professionals size pair legs by volatility, set a maximum loss on the spread, and use a time stop. For retail, ratio *levels* are better used as context for which metal to favour in a long-only allocation than as a standalone trade.

**Scorecard:** Evidence **C** (the ratio's mean reversion is weak and unstable). Cost sensitivity **Medium**. Suits: advanced traders comfortable with two-legged positions and statistics.

**Related:** → 14 Related markets (silver, PGMs, miners, ratios, FX) · → 10.25 Miners vs metal · → 11.26 Regime analysis

---

## 10.25 — Miners vs metal

**Level:** 🟡 Intermediate

**What it is:** Gold mining shares (individually or through funds such as the VanEck Gold Miners ETF, GDX, and UCITS versions listed in London ⏳) are a **leveraged, equity-flavoured** bet on gold. A miner's profit is roughly (gold price − cost to produce) × ounces, so profits move more than the gold price. **AISC** (all-in sustaining cost) is the industry's standard measure of the full cost of producing an ounce.

**What it's used for:** Getting more upside from a gold rally, trading the miners/gold ratio, or hedging (long gold, short miners, or vice versa).

**How to use it:**
1. **Understand operating leverage:** AISC $1,600/oz, gold $3,750 → margin $2,150/oz.
   - Gold +10% to $4,125 → margin $2,525: **+17.4%**.
   - Gold −10% to $3,375 → margin $1,775: **−17.4%**. Leverage cuts both ways.
2. Watch costs: energy, labour and royalties often rise with gold, eroding the leverage over time.
3. Track the **miners/gold ratio** (e.g. GDX ÷ gold price). A rising ratio in a gold rally is a sign of broad confidence; miners lagging a rally can be a warning.
4. For a "miners vs metal" pair trade, size by volatility: miners are typically roughly 1.5–2.5 times as volatile as gold ⏳ (estimate; varies by period).

**Why it's good:** More upside in strong gold bull runs, possible dividends, and listed shares that fit inside an ISA.

**Why it's bad / risks:** Miners carry **company risk** (mine accidents, cost overruns, bad acquisitions, dilution), **country risk** (nationalisation, tax changes), and **equity market risk**: in March 2020 and 2008 they fell much more than gold. Over much of the period since the mid-2000s, the main miners ETF lagged gold despite being more volatile, a sobering fact for "miners are leveraged gold" believers.

**Expert notes:** Miners' returns can be split into a gold beta, an equity-market beta and a company-specific part. Professionals hedge one or two of these when trading the third. Royalty and streaming companies (which finance miners in exchange for a share of output) offer gold exposure with lower cost risk.

**Scorecard:** Evidence **C** for miners-vs-metal timing trades. Cost sensitivity **Medium**. Suits: equity-savvy investors and swing traders.

**Related:** → 14 Related markets (silver, PGMs, miners, ratios, FX) · → 10.24 Pairs & ratio trades · → 03 Ways to own & trade gold

---

## 10.26 — Trading gold in pounds: the currency layer

**Level:** 🔵 Beginner

**What it is:** Gold is priced globally in US dollars (XAU/USD). A UK trader's profits and losses usually end up in pounds, so the GBP/USD exchange rate adds a second layer of risk and opportunity. The **sterling gold price** (XAU/GBP) = XAU/USD ÷ GBP/USD.

**What it's used for:** Understanding why your gold position can rise or fall even when the dollar gold price hasn't moved, and choosing whether to hedge the currency.

**How to use it:**
1. **Worked example:** gold $3,750, GBP/USD 1.33 → **£2,819.55/oz**. If GBP/USD falls to 1.25 and the dollar price is unchanged → **£3,000/oz**, a **6.4%** gain in sterling with no change in USD gold.
2. Decide what you are betting on. A USD-denominated CFD on XAU/USD gives gold exposure plus GBP/USD exposure on your profits. Some brokers offer XAU/GBP directly, and some ETCs offer GBP-hedged share classes ⏳.
3. In UK-specific crises (sterling falling sharply, e.g. after the 2016 Brexit vote or the September 2022 "mini-budget"), sterling gold tends to jump more than dollar gold, which is part of gold's insurance value for UK investors.
4. Track both charts. Trend signals can differ between XAU/USD and XAU/GBP.

**Why it's good:** Unhedged gold gives UK investors a double hedge against both global stress and sterling weakness.

**Why it's bad / risks:** A strengthening pound can erase dollar gold gains. Converting currencies has costs (FX conversion fees can be 0.5% or more at some brokers ⏳).

**Expert notes:** Gold priced in other currencies (euros, yen, rupees, yuan) behaves differently, and local demand responds to local prices. For example, Indian demand weakens when rupee gold prices spike. Some traders trade gold against weak currencies (XAU/JPY, XAU/TRY) as a "debasement trade".

**Scorecard:** Evidence **A** (this is arithmetic, not a forecast). Cost sensitivity **Low**. Suits: every UK gold trader and investor.

**Related:** → 10.4 Buy-and-hold · → 14 Related markets (silver, PGMs, miners, ratios, FX) · → 05 What moves the gold price · → 04 Brokers, platforms & trading costs (UK)

---

## 10.27 — Macro / discretionary swing trading on drivers

**Level:** 🟠 Advanced

**What it is:** Taking positions lasting days to months based on a view of gold's fundamental **drivers** (→ Section 05): US real interest rates (yields after inflation, e.g. 10-year TIPS yields), the US dollar, central-bank buying, ETF flows, geopolitical risk, inflation expectations and speculative positioning. **Discretionary** means a human judges the evidence within fixed risk rules.

**What it's used for:** The style used by macro hedge funds and bank traders. It suits people who enjoy economics and news and can think in scenarios.

**How to use it:**
1. Keep a **driver dashboard**: real yields, the dollar index, Fed rate expectations, central-bank purchases (World Gold Council data), ETF holdings, COT positioning, and the volatility index.
2. Form a thesis with a catalyst and a level where you're wrong: "The Fed has hiked to 4.00–4.25% and signals more; real yields are rising; speculative longs are still large; I'm short gold on rallies towards $3,820 with a stop above $3,860 and a target of $3,550, reviewing after the next CPI."
3. Use technicals (→ Section 07) only for timing and stops.
4. Size by the distance to the invalidation point (→ Section 12). Example: $10,000 account, risk 1.5% = $150, entry $3,815, stop $3,860 → $45/oz → **3.3 oz**, so round down to 3 oz.
5. Journal the thesis and review whether you were right for the right reasons.

**Why it's good:** Grounded in what actually moves gold; can catch big, multi-month moves; flexible.

**Why it's bad / risks:** Driver relationships change. The classic negative link between gold and real yields broke down from 2022, when gold rose despite sharply higher real yields, as central-bank buying (above 1,000 tonnes a year in 2022–2024, per the World Gold Council) became dominant. "Story" trading invites confirmation bias. Results are hard to test because the decisions are partly subjective.

**Expert notes:** Good discretionary traders still quantify: they score drivers, track the hit rate of their theses, and pre-commit to exits. The evidence on discretionary macro as a group is mixed; skill exists but is hard to identify in advance and hard to tell from luck over short records.

**Scorecard:** Evidence **C** (skill-dependent; no general proof). Cost sensitivity **Low–Medium**. Suits: experienced traders with a strong economics interest and time to read daily.

**Related:** → 05 What moves the gold price · → 09 Positioning & flow data · → 06 Economic calendar & event trading · → 13 Trading psychology & discipline

---

## 10.28 — Scalping, and why costs kill it

**Level:** 🟡 Intermediate

**What it is:** **Scalping** means taking many very short trades (seconds to minutes), aiming for small gains of a few dollars per ounce each, often dozens of times a day.

**What it's used for:** Heavily marketed to beginners as "fast profits". In reality it is dominated by market makers and high-frequency firms with near-zero costs.

**How to use it (the cost maths you must do first):**
1. Total your **round-trip cost per ounce**: spread + commission + typical slippage. Example: $0.30 + $0.05 + $0.10 = **$0.45/oz**.
2. Compare it with your **average target**. If you aim for $1.50/oz, costs eat 30% of every winner and add to every loser.
3. **Worked example:** win rate 55%, average win $1.50, average loss $1.50 (gross). Gross E = 0.55 × 1.50 − 0.45 × 1.50 = 0.825 − 0.675 = **+$0.15/oz**. Net E = 0.15 − 0.45 = **−$0.30/oz**. At 10 oz and 20 trades a day, that's −$60/day, or about **−$15,000** over 250 trading days. A *winning* gross strategy becomes a heavy loser.
4. To break even you'd need gross E ≥ $0.45/oz; with $1.50 wins and losses, that needs a win rate of 65% (0.65 × 1.50 − 0.35 × 1.50 = 0.975 − 0.525 = 0.45).

**Why it's good:** Teaches execution and order-book skills; useful for professionals with exchange-level costs and rebates.

**Why it's bad / risks:** Costs as a share of the target are enormous. Tick-level noise makes outcomes close to random for most retail traders. Overtrading and revenge trading are built into the style. Broker platforms may also delay or requote orders in fast markets. Backtests of scalping systems on bar data are almost always wildly optimistic (→ 11.19).

**Expert notes:** Who makes money from gold scalping: market makers (earning the spread), HFT firms, and brokers. Retail scalpers effectively *pay* these participants. If you insist, use futures (lower costs), trade only the most liquid hours, and log every trade with its real cost.

**Scorecard:** Evidence **D** for retail after costs. Cost sensitivity **Extreme**. Suits: almost no retail traders.

**Related:** → 04 Brokers, platforms & trading costs (UK) · → 08 Sessions, liquidity & market microstructure · → 11.16 Realistic costs · → 22 Edges & realistic expectations

---

## 10.29 — Grid trading: why it blows up

**Level:** 🟡 Intermediate

**What it is:** A **grid** places buy orders at fixed intervals below the price (and often sells at intervals above), each with a small take-profit. In a range, the grid repeatedly "harvests" small profits. Grid bots and "expert advisors" (automated MT4/MT5 programs) are widely sold for gold.

**What it's used for:** Marketed as a "market-neutral", "no-stop-loss", "95% win rate" strategy. It is actually a disguised bet that gold won't trend far.

**How to use it (to understand the danger):**
1. **Worked example:** grid starts at $3,750, buy 1 oz every $20 lower, each with a $20 take-profit, maximum 20 levels (down to $3,370).
2. In a range, it books lots of small $20 wins. It looks brilliant for months.
3. Then gold trends down $400 without bouncing. All 20 levels fill → **20 oz** with an average entry of ($3,750 + $3,370) ÷ 2 = **$3,560**.
4. At $3,350: open loss = 20 × ($3,560 − $3,350) = **−$4,200**. On a $5,000 account, equity is $800, but the margin needed for 20 oz at 5% is 20 × $3,350 × 0.05 = **$3,350**. You're stopped out by the broker near the low.
5. Moves of this size are routine: gold fell from above $5,000 in January 2026 to around $3,700 by December 2026 ⏳, a fall of well over $1,000.

**Why it's good:** Nothing as a standalone strategy. The underlying idea (scaling into a position) can be fine *inside* a properly sized, stop-protected plan.

**Why it's bad / risks:** A high win rate hides an unlimited loss tail. Profits are capped per trade; losses grow quadratically as the grid fills. Backtests on short, range-bound periods look amazing, which is why vendors show them.

**Expert notes:** A grid without a hard stop is mathematically a short-volatility position: it sells "insurance" to the market for small premiums. Its long-run expectancy depends entirely on whether the rare large trend happens before you stop running it. Over a long enough time, it does. If you see a gold EA with a smooth, steep equity curve and no losing months, assume grid or martingale until proven otherwise (→ Section 16).

**Scorecard:** Evidence **D**. Cost sensitivity Medium. Suits: nobody, as a standalone strategy.

**Related:** → 10.30 Martingale · → 16 Scams, fraud & risks · → 19 Automation & trading bots · → 12 Risk management & position sizing

---

## 10.30 — Martingale & averaging down: why they blow up

**Level:** 🔵 Beginner

**What it is:** **Martingale** means doubling your position after every loss so that the first win recovers all previous losses plus a profit. **Averaging down** (adding to a losing position to lower the average price) is a milder version.

**What it's used for:** Often sold as a "can't lose" system, because a win always comes *eventually*. The flaw is that your money or your broker's margin runs out first.

**How to use it (the maths of ruin):**
1. **Worked example:** each trade risks $10 per oz (stop $10 away, target $10 away). Start at 1 oz and double after each loss: 1, 2, 4, 8, 16, 32, 64, 128 oz.
2. After 7 losses in a row you have lost $10 × (1 + 2 + 4 + 8 + 16 + 32 + 64) = **$1,270**. The next bet is 128 oz: notional 128 × $3,750 = **$480,000**, needing about **$24,000** margin at 20:1, to win back $1,270 plus $10.
3. The chance of 7 losses in a row at a 50% win rate is 0.5⁷ = **0.78%** per sequence. Over 500 sequences, the chance of hitting at least one such streak is 1 − (1 − 0.0078)⁵⁰⁰ ≈ **98%**.
4. Real win rates after costs are below 50%, making it worse.

**Why it's good:** Nothing. Understanding it protects you.

**Why it's bad / risks:** Guaranteed ruin over time for any finite account. Leverage limits and margin calls stop the sequence before the "inevitable" win. Averaging down without a plan has the same structure and is one of the commonest ways retail traders turn a small loss into an account-ending one.

**Expert notes:** Professionals sometimes "scale in", but with a pre-defined total size and a hard stop for the whole position. The opposite approach, adding to *winners* (pyramiding, → 10.11), is the trend follower's version. "Anti-martingale" (sizing up after wins, down after losses) is what fixed-fractional position sizing does naturally (→ Section 12).

**Scorecard:** Evidence **D**. Suits: nobody.

**Related:** → 10.29 Grid trading · → 12 Risk management & position sizing · → 13 Trading psychology & discipline · → 16 Scams, fraud & risks

---

## 10.31 — Copy trading & signal services (the honest version)

**Level:** 🔵 Beginner

**What it is:** **Copy trading** automatically mirrors another trader's positions in your account (platforms like eToro's CopyTrader, MT5 Signals, and many broker "social" features). **Signal services** send trade ideas (often via Telegram, Discord or WhatsApp) for you to place yourself, usually for a monthly fee.

**What it's used for:** Promising beginners a shortcut: "let a pro trade for you".

**How to use it (if you insist):**
1. Check regulation: the platform must be FCA-authorised (check the FCA Register, not a logo on a website). Most Telegram "gold signal" groups are unregulated, and many are scams or paid by brokers for referrals (→ Section 16).
2. Demand a **long, verified, live record**: 2+ years, independently verified (by the platform, not screenshots), with the maximum drawdown shown, not just the return.
3. Check the style: a very smooth equity curve with a high win rate often means grid or martingale (→ 10.29–10.30).
4. Allocate only satellite money (→ 10.6), and set your own loss limit on the copy.
5. **Worked example of survivorship:** 1,000 signal providers trade randomly for a year; by chance about half are up, and the top 50 may look spectacular. You see the top of the leaderboard, not the hundreds who quietly blew up and deleted their channels.

**Why it's good:** On regulated platforms you can see real trade histories, and following a disciplined trader can be educational.

**Why it's bad / risks:** Leaderboards are dominated by luck and high-risk strategies; providers are rewarded for attracting followers, not for long-term returns, and some are paid commission on the volume their followers trade. Copiers get worse fills and enter later. Many signal sellers make their money from subscriptions and broker referral rebates, not trading. The FCA has warned about "finfluencers" promoting financial products without authorisation, and promoting regulated products without approval can be a criminal offence in the UK.

**Expert notes:** Past performance of individual traders shows little persistence beyond what luck would explain once you account for how many traders there are, although academic evidence on social trading platforms specifically is limited. If someone had a reliable gold edge, selling it for £49 a month to thousands of people would destroy it.

**Scorecard:** Evidence **C/D**. Cost sensitivity **High** (fees plus worse fills). Suits: very few; at best a small, monitored experiment.

**Related:** → 16 Scams, fraud & risks · → 10.1 Defining an edge · → 11.9 Survivorship bias · → 22 Edges & realistic expectations

---

## 10.32 — Combining strategies

**Level:** 🟠 Advanced

**What it is:** Running two or more strategies with *different* sources of return at the same time, sized so that no single one dominates the risk. Professional funds do this as standard: e.g. trend following + mean reversion + carry + a buy-and-hold core.

**What it's used for:** Smoothing your equity curve and raising risk-adjusted returns, because uncorrelated strategies rarely lose at the same time.

**How to use it:**
1. Pick strategies with different logic (e.g. a slow trend system and a short-term mean-reversion system). Check the **correlation** of their daily or weekly returns in your backtests (→ Section 11).
2. Allocate by **risk**, not money: give each a similar volatility contribution.
3. **The maths:** for N strategies with the same Sharpe ratio SR (return per unit of risk), equal risk and pairwise correlation ρ, the combined Sharpe ≈ SR × √(N ÷ (1 + (N − 1)ρ)).
   - **Worked example:** two strategies, each Sharpe 0.5, correlation 0.2 → 0.5 × √(2 ÷ 1.2) = 0.5 × 1.291 ≈ **0.65**.
   - At correlation 0.8: 0.5 × √(2 ÷ 1.8) ≈ **0.53**, almost no benefit.
4. Rebalance risk allocations monthly or quarterly.
5. Set a portfolio-level limit too: e.g. maximum 3% total open risk across all gold positions, since several strategies may all be long gold at once.

**Why it's good:** Diversification across strategies is one of the few genuinely "free" improvements in finance; trend following plus mean reversion is a classic, complementary pair.

**Why it's bad / risks:** Correlations rise in crises. Combining several weak or overfitted strategies just combines noise. More strategies mean more complexity, costs and execution mistakes.

**Expert notes:** The formula assumes stable correlations and honest, non-overfitted Sharpe ratios. Combining strategies *after* seeing which combinations did best is itself data-snooping (→ 11.10). Decide the mix by logic first.

**Scorecard:** Evidence **A** (portfolio mathematics). Cost sensitivity: depends on components. Suits: intermediate-advanced traders with at least two tested strategies.

**Related:** → 10.6 Core-satellite · → 10.7 Rebalancing premium · → 11.21 Sharpe & risk-adjusted metrics · → 12 Risk management & position sizing

---

## 10.33 — Choosing your first strategy & writing the rulebook

**Level:** 🔵 Beginner

**What it is:** A practical way to choose one strategy that fits *you*, then turn it into a written rulebook you can test and follow.

**What it's used for:** Avoiding the beginner cycle of trying a new strategy every week, which makes it impossible to learn anything.

**How to use it:**
1. **Match strategy to your life:**
   - Little time, long horizon → buy-and-hold / pound-cost averaging + annual rebalancing (10.4, 10.5, 10.7).
   - A few hours a week, rules-based → slow trend following on daily/weekly charts (10.8, 10.10, 10.11).
   - Mornings free in the UK → test session strategies on tiny size (10.15–10.18), knowing they are evidence C.
   - Options knowledge and risk tolerance → covered calls / selling volatility with strict stress tests (10.22–10.23).
   - Avoid: scalping, grids, martingale, unverified signal groups (10.28–10.31).
2. **Write the rulebook** (one page): strategy idea and expected edge; market and instrument; timeframe and trading hours; entry rule; initial stop; exit rule; position-size formula; maximum risk per trade, per day and in total; news rule; costs assumed; what makes you stop trading the system (e.g. drawdown 1.5× the worst in testing).
3. **Test it** properly: backtest → out-of-sample → paper trade → small live size (→ 11.15, 11.33, 11.34).
4. **Example scale-up path:** 3 months paper, then 3 months live at 0.25% risk per trade, then 0.5%, then the full 1%, only if live results stay within the backtest's expected range.
5. Review monthly; change rules only at scheduled reviews, never mid-trade.

**Why it's good:** A written, tested rulebook is the single biggest difference between people who improve and people who just churn.

**Why it's bad / risks:** Even a well-chosen, properly tested strategy can lose for long periods. The temptation to tweak rules after every loss is constant.

**Expert notes:** Most of the long-term difference between traders comes from risk control, costs and consistency, not from finding a cleverer entry. Expect your live results to be noticeably worse than your backtest; a common professional rule of thumb is to expect substantially less than the backtested Sharpe ratio live.

**Scorecard:** Process, not a strategy. Suits: everyone.

**Related:** → 10.2 Strategy vs setup vs system · → 11.35 Worked example: a full honest test · → 20 Routines, checklists & SOPs · → 13 Trading psychology & discipline
