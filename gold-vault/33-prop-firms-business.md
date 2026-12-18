# 33 — Prop firms, funded accounts & trading as a business

> How retail "prop firm" challenges really work (rules, fees, maths, economics, statistics, failures and regulation), how they differ from real proprietary trading firms and how people get hired by those, and how to run your own trading as a proper UK business: tax set-up, capital planning, expenses, targets, reporting, track records, the law on managing other people's money and selling signals, career paths, and staying mentally healthy. Everything is applied to a gold (XAU/USD, GC/MGC) trader.
> **Not financial advice.** Most people who buy prop-firm challenges never receive a payout, most "funded" accounts are simulated, and managing other people's money or selling trade calls in the UK without the right FCA permission can be a criminal offence. Treat every fee as money you expect to lose until your own verified record says otherwise.

**Contents**
33.1 Two meanings of "prop firm" · 33.2 How a funded challenge works, end to end · 33.3 Phases, profit targets & challenge types · 33.4 Daily loss limits · 33.5 Maximum drawdown: static vs trailing · 33.6 Consistency rules · 33.7 Minimum days, time limits & inactivity · 33.8 News, weekend & overnight rules · 33.9 Prohibited strategies & "gambling" clauses · 33.10 Payout splits, schedules & caps · 33.11 Scaling plans · 33.12 Simulated vs live capital · 33.13 The economics of a retail prop firm · 33.14 Pass & payout statistics, and their sources ⏳ · 33.15 The maths of passing: barrier probabilities · 33.16 Sizing risk per trade against drawdown limits · 33.17 Strategies that fit (and break) prop rules · 33.18 Gold-specific prop pitfalls · 33.19 Behaviour by stage: phase 1, phase 2, funded · 33.20 Futures prop vs CFD prop · 33.21 Futures prop worked example: MGC under a trailing drawdown ⏳ · 33.22 Payout denials, terms & KYC · 33.23 Platform & technology dependence ⏳ · 33.24 Firm failures & enforcement history ⏳ · 33.25 How retail prop firms are (and aren't) regulated ⏳ · 33.26 How to evaluate a prop firm: due-diligence checklist · 33.27 Your challenge budget & stopping rules · 33.28 Multiple accounts, copy-trading & cross-firm hedging · 33.29 Real proprietary trading firms · 33.30 How to get hired by a real trading firm · 33.31 Career paths: bank, bullion desk, fund, prop, quant · 33.32 Trading as a business in the UK: the tax map · 33.33 Sole trader vs limited company · 33.34 Capital planning & runway · 33.35 Expenses, budgets & deductibility · 33.36 Setting targets that make sense · 33.37 Performance reporting like a professional · 33.38 Building a verifiable track record ⏳ · 33.39 Managing other people's money: the FCA rules · 33.40 Selling signals, courses & leading copy-trading: the law · 33.41 Getting outside capital the legal way · 33.42 Mental health, burnout & sustainability · 33.43 The gold trader's business plan & annual review

---

## 33.1 — Two meanings of "prop firm"

**Level:** 🟢 Zero

**What it is:** "Prop" is short for **proprietary trading**: trading a firm's *own* money for the firm's own profit (not clients' money). Today the phrase covers two very different businesses:
1. **Real proprietary trading firms**: companies such as market makers, high-frequency trading houses and bank trading desks that employ traders, give them real capital and risk limits, and pay salaries and bonuses. You get in by being hired (→ 33.29, 33.30).
2. **Retail "prop firms" / funded-trader programmes**: online businesses that sell you an **evaluation** ("challenge") for a fee. Pass the rules and you get a "funded account", which is usually a **simulated** account whose results decide a profit-share payment (→ 33.2, 33.12).

**What it's used for:** Knowing which one someone means. A YouTuber's "I got funded" almost always means the second; "I work at a prop shop in London" may mean either.

**How to use it:**
1. Ask "who pays whom first?" If you pay the firm a fee to try, it is a retail evaluation business. If the firm pays you a salary or puts its own real capital at risk under a contract, it is real prop.
2. Ask "where are the trades executed?" Simulated/demo server, or a real exchange or broker account in the firm's name?
3. Ask "is the firm regulated, and for what?" Real prop firms are often authorised investment firms or exchange members; most retail prop firms are not regulated for the challenge product at all (→ 33.25).

**Why it's good:** Separating the two removes most of the confusion and hype around "getting funded".

**Why it's bad / risks:** Marketing deliberately blurs the line ("trade our capital", "become a funded trader") so that a fee-funded game sounds like a job offer.

**Expert notes:** There is also a middle ground: "arcade" or desk-fee prop shops (you put up risk capital or pay desk fees and trade on a real account with leverage), and capital-allocation programmes such as Darwinex's DarwinIA (→ 33.41). Judge each by the same three questions above.

**Related:** → 33.2 How a funded challenge works · → 33.29 Real proprietary trading firms · → 16.18 Prop-firm challenges · → 22.12 Signal sellers, course sellers & prop-firm challenges

---

## 33.2 — How a funded challenge works, end to end

**Level:** 🔵 Beginner

**What it is:** The standard retail prop-firm product, step by step:
1. **Buy** an evaluation for a stated "account size" (e.g. $100,000). You pay a one-off fee (CFD/forex firms) or a monthly subscription (most futures firms).
2. **Trade a demo account** under rules: a **profit target**, a **daily loss limit**, a **maximum loss / drawdown**, often minimum trading days, sometimes consistency, news and weekend rules (→ 33.3–33.9).
3. **Pass** one, two or three phases (or "instant funding" with no evaluation but tighter rules and higher prices).
4. **KYC and contract**: identity checks and a trader agreement (you are usually an independent contractor, not an employee).
5. **"Funded" stage**: you trade another account, usually still simulated, and request **payouts** (a profit share, e.g. 80–90%) under payout rules (→ 33.10).
6. **Breach** any hard rule and the account is closed; you can usually buy again or pay a discounted "reset".

**What it's used for:** Accessing large notional size for a capped, known cost (the fee).

**How to use it:**
1. Read the full terms, not the landing page. Rules live in the FAQ, the trader agreement and the "prohibited practices" page.
2. Write the rules into your own risk plan as hard numbers (→ 33.16): maximum risk per trade, maximum daily loss you allow yourself (smaller than the firm's), stop-trading triggers.
3. Budget for several attempts and decide your stop point in advance (→ 33.27).

Worked example (illustrative, typical 2-step CFD challenge ⏳): $100,000 account, fee ~$500–600; phase 1 target 10% ($10,000), phase 2 target 5% ($5,000); daily loss 5% ($5,000), max loss 10% ($10,000). If you pass both phases and then make $4,000 on the funded account, an 80% split pays $3,200 (often plus the fee refunded on first payout, if the firm offers that).

**Why it's good:** Downside capped at the fee; teaches strict loss limits; a genuinely skilled, consistent trader can earn more than a small personal account allows.

**Why it's bad / risks:** Most buyers fail (→ 33.14); payouts depend on a private company's solvency and its interpretation of its own rules (→ 33.22); "account size" is notional and simulated (→ 33.12).

**Expert notes:** Think of a challenge as **buying an option on the firm's willingness to pay you**. Its value depends on your edge, the rule geometry (→ 33.15) and the firm's honesty and solvency. Only the first is under your control.

**Related:** → 33.3 Phases & targets · → 33.10 Payouts · → 33.12 Simulated vs live · → 33.27 Challenge budget

---

## 33.3 — Phases, profit targets & challenge types

**Level:** 🔵 Beginner

**What it is:** The **profit target** is the gain (in % or $ of the starting balance) you must reach to pass a phase. Common formats ⏳ (as of December 2026, varies by firm):
- **2-step**: e.g. FTMO's 2-Step uses **10%** in the Challenge and **5%** in the Verification (FTMO's published trading objectives, December 2026 ⏳).
- **1-step**: one phase, usually ~8–10% target, but tighter limits (e.g. FTMO's 1-Step: 10% target, 3% max daily loss, 10% end-of-day trailing max loss and a "best day" consistency rule ⏳).
- **3-step**: lower target per step (e.g. 5–6% each), more time and more chances to fail.
- **Instant / direct funding**: no evaluation; higher fee, smaller account, tighter drawdown, often strict consistency (FTMO's Instant product, for example, uses a 3% daily loss, 10% intraday trailing max loss and a 30% best-day rule ⏳).
- **Futures "combines"**: dollar targets, e.g. Topstep's $50K Trading Combine: **$3,000** target, **$2,000** trailing maximum loss limit (help-centre parameters, December 2026 ⏳).

**What it's used for:** Choosing a format whose geometry suits your strategy.

**How to use it:**
1. Convert every number into **R** (your risk per trade, → 12.3). At 0.5% risk, a 10% target is 20R and a 10% max loss is 20R.
2. Compare the **target-to-drawdown ratio** (T/D). A 10% target with 10% drawdown (T/D = 1) is far easier than an 8% target with a 4% trailing drawdown (T/D = 2) (→ 33.15).
3. Multiply phase probabilities: passing two phases with 50% and 67% chances gives about 33% overall (0.5 × 0.67).

**Why it's good:** Clear, objective pass criteria; no subjective judgement.

**Why it's bad / risks:** Targets push people to **raise size** near deadlines or after losses. Multi-step formats multiply the chances of a breach. "Cheaper" 1-step products usually hide tighter drawdowns or consistency rules.

**Expert notes:** Profit targets are not a feature of real trading: no fund manager is told "make 10% then we'll pay you". The target exists to filter and to generate repeat fees. Compare products only after converting everything into R and simulating with your own trade distribution (→ 33.15, 11.25 Monte Carlo).

**Related:** → 33.5 Drawdown types · → 33.15 Maths of passing · → 12.3 R · → 11.25 Monte Carlo & bootstrap

---

## 33.4 — Daily loss limits

**Level:** 🔵 Beginner

**What it is:** A **daily loss limit (DLL)** is the most you may lose in one trading "day" as defined by the firm. Breach it and the account is closed (CFD firms, usually) or just locked until the next session (some futures firms). The details that matter:
- **Basis**: a % of *initial* balance (FTMO 2-Step: 5% of initial simulated capital ⏳) or of the *day's starting* balance/equity.
- **Balance vs equity**: does the limit include **open (floating) losses**? Most do: if your open trade is down $5,001 on a $5,000 limit, you are out even if it later recovers.
- **Reset time**: e.g. FTMO recalculates at **00:00 CE(S)T** (FTMO trading objectives ⏳); Topstep's trading day runs 5:00 pm CT to 3:10 pm CT next day (Topstep help centre ⏳).
- **Hard breach vs soft lock**: Topstep describes its DLL as optional and a "lock until next session", not a rule violation; on TopstepX it was dropped for new combines from 7 July 2025 (Topstep help centre ⏳).

**What it's used for:** Stopping a single bad day (or one news spike) from ending the account.

**How to use it:**
1. Set your **personal** daily stop at **half or less** of the firm's limit. On a $100k account with a $5,000 DLL, stop yourself at $2,000–2,500.
2. Count **open risk**: (open loss) + (distance to all stops) must stay below your personal daily stop.
3. Know the reset clock in UK time, including daylight-saving mismatch weeks (→ 8.3).

Worked example (XAU/USD, 1 lot = 100 oz ⏳): you are long 2 lots from $4,500.00 with a stop at $4,488.00. Risk = $12 × 100 oz × 2 = **$2,400**. A second identical trade opened before the first is closed adds another $2,400 = $4,800 open risk, within $200 of a $5,000 DLL. A spread widening or slippage of $1 on 4 lots costs $400 and breaches. Don't stack.

**Why it's good:** Forces the habit of a daily stop, one of the most useful rules in trading (→ 12.20).

**Why it's bad / risks:** Equity-based limits punish wide-stop swing trading; spread widening at the daily reset hour (around the New York close, → 8.15) can trigger breaches on open positions.

**Expert notes:** Read whether commissions and swaps count toward the DLL (usually yes). Be careful if the DLL is measured from the day's **higher of balance or equity**: open profit at the reset raises the line you can lose from.

**Related:** → 33.5 Maximum drawdown · → 12.20 Daily, weekly & monthly loss limits · → 8.15 Spreads by time of day

---

## 33.5 — Maximum drawdown: static vs trailing

**Level:** 🟡 Intermediate

**What it is:** The **maximum loss limit** is the account's floor. If equity touches it, the account ends. Three types:
- **Static**: fixed at start balance minus X%. FTMO 2-Step: $100,000 − 10% = floor **$90,000**, never moves (FTMO ⏳).
- **End-of-day (EOD) trailing**: the floor rises with your **highest end-of-day balance**, never falls. FTMO's 1-Step uses a 10% EOD trailing limit; Topstep's combine MLL trails EOD and **locks at the starting balance** once reached (Topstep: $2,000 on $50K ⏳).
- **Intraday (real-time) trailing**: the floor follows your **peak equity, including open profit**, tick by tick. This is the harshest: give back open profit and the floor has already moved up.

**What it's used for:** It is the single most important rule; your whole sizing plan is built around the distance to it (→ 33.16).

**How to use it:**
1. Track a live number: **distance to floor = equity − floor**. Size every trade as a fraction of this distance, not of "account size".
2. With trailing drawdowns, the distance **does not grow** as you profit (until the lock). A $50K account with a $2,000 trailing MLL still has only ~$2,000 of room after making $1,500, until the floor locks at $50,000.
3. With intraday trailing, avoid letting big open profits run then reverse. Take partials or move stops, since unrealised peaks raise the floor.

Worked example (EOD trailing, $50,000 start, $2,000 MLL): Day 1 close $50,800 → floor $48,800. Day 2 close $50,300 → floor stays $48,800 (never falls). Day 3 close $52,100 → floor rises to $50,100, but locks at **$50,000** (starting balance). From then on you have $2,100 of room, and it no longer trails.

**Why it's good:** Static drawdown gives more room as you profit; trailing protects the firm from "giving back" and so lets firms offer cheaper fees.

**Why it's bad / risks:** Trailing limits turn ordinary pullbacks into account deaths; many traders don't realise intraday trailing counts **open** profit.

**Expert notes:** Under trailing rules, your effective risk capital is the trailing amount (e.g. $2,000), **not** the headline $50,000. Size accordingly: a "$50K account" with a $2,000 trailing limit is, for risk purposes, a $2,000 account with leverage.

**Related:** → 33.4 Daily loss limits · → 33.15 Maths of passing · → 12.21 Drawdown & recovery maths

---

## 33.6 — Consistency rules

**Level:** 🟡 Intermediate

**What it is:** A **consistency rule** limits how much of your total profit can come from your single best day (or best trade). Examples ⏳ (as published, December 2026):
- FTMO 1-Step: best day ≤ **50%** of total profit (accounts ordered from 12 Oct 2026); FTMO Instant: ≤ **30%**; FTMO says exceeding it is not treated as a rule breach (it affects eligibility, not closure).
- Topstep combine: best day must stay below **55% of the profit target**; exceeding it raises the target.
- Apex (futures): third-party guides report the payout consistency threshold moved from **30% to 50%** for accounts bought from 1 March 2026 (not confirmed on Apex's own rulebook here ⏳).

**What it's used for:** Firms use it to filter out lucky one-day gambles (e.g. one all-in gold trade on CPI) and to reward steadier behaviour.

**How to use it:**
1. Compute: **required total profit = best day ÷ limit**. With a 50% rule and a best day of $3,000, you need at least $6,000 total profit before you can be paid or pass.
2. Plan a **daily profit cap** below the limit: on a $6,000 target with a 50% rule, stop adding risk once the day is up ~$2,500.
3. Check whether the rule uses **net daily P&L** or **gross**, and whether it is measured per payout cycle or over the account life.

Worked example: Topstep $50K, target $3,000, 55% rule → best day must be under **$1,650** (Topstep's own guidance ⏳). If you make $2,000 on day one, the target effectively becomes $2,000 ÷ 0.55 ≈ **$3,636**.

**Why it's good:** Encourages repeatable sizing, the same discipline you want anyway (→ 12.4).

**Why it's bad / risks:** Penalises legitimate trend days, which in gold are where much of the money is (→ 10.8); forces some traders to keep trading after a big win just to "dilute" it, increasing risk of a loss breach.

**Expert notes:** Consistency rules also make the firm's payout liability more predictable. When you meet one mid-cycle, **reduce** size rather than chase more small days.

**Related:** → 33.10 Payouts · → 33.19 Behaviour by stage · → 10.8 Trend following

---

## 33.7 — Minimum days, time limits & inactivity

**Level:** 🔵 Beginner

**What it is:**
- **Minimum trading days**: you must trade on at least N separate days before passing (FTMO 2-Step: **4** days, a day counting if at least one position is opened; Topstep combine: **2** days ⏳).
- **Time limits**: older challenges had 30/60-day windows; many large firms now advertise **no time limit** (FTMO's tables list "Unlimited"; Topstep lists "None" ⏳), but some firms still use them.
- **Inactivity rules**: accounts with no trade for a set period (often ~30 days) may be closed.
- **Payout minimum days**: funded stages often require a number of "winning" or "trading" days per payout cycle (e.g. Apex's 2026 structure reportedly needs 8 trading days, third-party source ⏳).

**What it's used for:** Stops one lucky trade passing a phase, and limits dormant accounts.

**How to use it:**
1. Hitting the target early isn't a reason to keep trading at size. Satisfy the remaining days with **minimum-size** trades if the rules allow (check that "minimal trades to tick a box" isn't banned).
2. Diary the inactivity deadline for every account you own.

**Why it's good:** No time limit removes the deadline pressure that pushed earlier generations of challenge-takers into over-sizing.

**Why it's bad / risks:** Unlimited time can mean unlimited subscription fees (futures firms charge monthly). Minimum days force you to trade when your setup may not appear.

**Expert notes:** A pass requires both an edge **and** enough setups. A gold strategy with 3 trades a month at 0.5% risk and +0.3R expectancy makes ~0.45% a month; a 10% target would then take ~2 years. Estimate **expected time to pass ≈ target ÷ (expected return per day)** before buying a subscription product.

**Related:** → 33.15 Maths of passing · → 33.27 Challenge budget · → 12.24 Expectancy

---

## 33.8 — News, weekend & overnight rules

**Level:** 🔵 Beginner

**What it is:** Many firms restrict trading around scheduled high-impact news (e.g. no opening/closing trades from 2 minutes before to 2 minutes after a red-flag release on funded accounts), ban or allow **holding over the weekend**, and some (futures) force all positions flat by the session close. Some products (e.g. "swing" accounts) relax these at a higher price or with a tighter daily limit (FTMO's Swing variants use a 3% daily loss for eligible accounts ⏳). Futures firms may cut maximum position size during "Tier 1" news (Topstep ⏳).

**What it's used for:** Gold reacts violently to US CPI, NFP and FOMC (→ 6.29). Firms limit news trading because fills in a real market would be far worse than a demo server's, and because news spikes create big, quick payouts the firm has to fund.

**How to use it:**
1. Build a **restricted-events calendar** in UK time for every account (→ 6.37), copying each firm's own list (they differ).
2. Close or reduce gold positions before Friday close unless the account explicitly allows weekend holding; gold can gap on Sunday (→ 8.13).
3. Know whether a rule bans **opening**, **closing** or **holding** through news, and whether pending orders or stops that trigger in the window count.

**Why it's good:** It prevents the classic prop blow-up: a full-size position into CPI with a $20 gold spike.

**Why it's bad / risks:** A stop loss that executes inside a restricted window can itself be a "violation" at some firms. Rule lists change; old YouTube advice is often wrong.

**Expert notes:** If your gold strategy's edge is concentrated around data releases (→ 10.19), retail prop is probably the wrong vehicle. Futures firms run on real exchange prices with real slippage at news; CFD firms on simulated feeds.

**Related:** → 6.36 Risk rules around events · → 8.13 Weekend gaps · → 33.18 Gold-specific pitfalls

---

## 33.9 — Prohibited strategies & "gambling" clauses

**Level:** 🟡 Intermediate

**What it is:** Every firm lists practices that void an account or a payout. Typical ones:
- **Latency / tick arbitrage**: exploiting a delayed demo feed versus a faster real feed.
- **Hedging across accounts or firms**: long on one account, short on another, so one must pass (→ 33.28).
- **Account sharing, account management, or passing services**: someone else trading your account.
- **Copy trading between accounts you don't own**, or copying a signal group used by thousands (identical trades).
- **High-frequency / ultra-short holding**, "grid", "martingale", **reverse arbitrage**, gap trading around weekends, holding through rollover for swap gains.
- **"Gambling behaviour"** clauses: one or two huge trades, all-in sizing, or "not trading like you would with real capital". These are vague and give the firm discretion.

**What it's used for:** Protecting the firm from strategies that only work on a simulated server or that guarantee it pays out.

**How to use it:**
1. Read the prohibited-practices page **before buying**, and save a dated PDF copy.
2. If you use an Expert Advisor (bot), ask in writing whether it is allowed and whether the firm bans "third-party EAs" used by many accounts (→ 19.5).
3. Keep risk per trade consistent and moderate. Uniform sizing is your best defence against "gambling" accusations.

**Why it's good:** Clear lists let honest traders avoid accidental breaches.

**Why it's bad / risks:** Vague clauses can be used to deny payouts after the fact (→ 33.22). Reports of payout denials citing "gambling policies" were central to The Funded Trader's 2024 problems (Finance Magnates reporting, March 2024 ⏳).

**Expert notes:** A good proxy for "allowed": would this exact behaviour make money on a real, liquid exchange account after real costs? If not, the firm will treat it as exploiting the simulator.

**Related:** → 33.22 Payout denials · → 33.28 Multiple accounts · → 10.29 Grid trading · → 10.30 Martingale

---

## 33.10 — Payout splits, schedules & caps

**Level:** 🔵 Beginner

**What it is:** On the funded stage you can request a **payout**: a share of the (usually simulated) profit. Terms to understand:
- **Split**: e.g. FTMO's base reward is **80%**, rising to **90%** via its scaling plan or premium programme (FTMO site ⏳). Some firms advertise 90–100% on the first payouts.
- **Schedule**: on demand, every 14 days, monthly, or after N qualifying days.
- **Minimums and caps**: minimum withdrawal amount; **maximum per payout** (common with futures firms, often tiered for the first several payouts).
- **Buffer / safety-net**: some firms require you to keep a cushion above the floor that can't be withdrawn.
- **Fee refund**: some firms refund the challenge fee with the first payout.
- **Reset effects**: on many products the floor or drawdown resets after a payout; on others it doesn't (FTMO Instant: trailing max loss "does not reset on Reward withdrawal" ⏳).

**What it's used for:** Turning paper profit into money in your bank account, which is the only number that matters.

**How to use it:**
1. Calculate your **real** take: profit × split − fees − FX conversion. Example: $6,000 profit × 80% = $4,800; converted at an illustrative $1.27/£ with ~1% FX cost ≈ **£3,740** if the $540 fee is refunded with the first payout, or ≈ **£3,320** if it isn't ($4,260 net).
2. **Withdraw early and often** where allowed. Simulated profits left in the account are not yours and can be lost to a rule breach or a firm failure (→ 33.24).
3. Record each payout with date, amount, method and proof for tax (→ 33.32).

**Why it's good:** Profit split on a large notional balance can exceed what a small personal account could earn.

**Why it's bad / risks:** Caps, buffers and consistency rules stretch the time to get paid; payment can be delayed or denied (→ 33.22); some firms pay via crypto or third-party processors.

**Expert notes:** FPFX Tech's 2024 dataset (one vendor, 10 firms, 300,000+ accounts, as reported by Finance Magnates, September 2024) put the **average payout at about 4% of the plan size**. On a $100k account that is ~$4,000 of simulated profit, not the "$10k a month" of the marketing (→ 33.14).

**Related:** → 33.6 Consistency rules · → 33.11 Scaling plans · → 33.22 Payout denials · → 33.32 Tax map

---

## 33.11 — Scaling plans

**Level:** 🟡 Intermediate

**What it is:** A **scaling plan** increases your funded account size (and sometimes your split) after you meet profit and time conditions. Example ⏳: FTMO's scaling plan requires at least **4 months** as an FTMO Trader (or since the last scale-up), adds **25%** of the account balance per scale-up, can raise the split to 90%, and caps accounts at **$2,000,000**; it does not apply to Instant accounts (FTMO pages, December 2026). Futures firms more often scale **contract limits** as your balance grows.

**What it's used for:** Rewarding traders who are profitable over months, not days.

**How to use it:**
1. Write down the exact trigger (e.g. net profit ≥ X% over the period, a number of payouts, no rule breaches).
2. **Keep your risk % the same** after scaling. A 25% larger account at the same % risk means 25% bigger dollar losses, and the floor moves too.
3. Treat scaling as a bonus, not a plan. Base your business model on what you are paid now.

**Why it's good:** A long-term, rule-following trader is rewarded with larger notional capital without paying more fees.

**Why it's bad / risks:** Scaling rarely changes your **real** situation if the account is simulated: the firm still decides whether to pay. Bigger dollar swings can trigger emotional mistakes (→ 13.20).

**Expert notes:** For most traders the binding constraint isn't account size but edge and consistency. A trader who would only be profitable at 2% risk per trade is not helped by a larger simulated account.

**Related:** → 33.10 Payouts · → 33.12 Simulated vs live · → 13.20 Handling winning streaks

---

## 33.12 — Simulated vs live capital

**Level:** 🟡 Intermediate

**What it is:** In most retail prop programmes, both the evaluation **and** the "funded" account trade on a **demo/simulated** server. Your payout is paid out of the firm's own revenue (mostly fees), not from profits made in a real market. Some firms say they **copy** (mirror) selected successful traders' trades to a real account at a broker or liquidity provider, or move top traders to a live account (Topstep's "Live Funded Account"). Topstep's published 2025 figures say **0.71%** of individual participants trading an Express Funded Account were called up to a Live Funded Account (Topstep press page ⏳).

**What it's used for:** Understanding where your money really comes from, and therefore what can go wrong.

**How to use it:**
1. Read the terms: words like "simulated", "demo", "virtual" or "hypothetical" mean no real market exposure.
2. Assume the **firm's** risk management, not the market, decides your future. A firm with weak finances can stop paying even if you trade perfectly.
3. Expect fills on a simulator to be **better** than real ones, especially for gold during news. Strategies that only work on the sim won't work on your own account.

**Why it's good:** Simulation lets firms offer large notional accounts cheaply; you never owe more than the fee.

**Why it's bad / risks:** Payout risk is **counterparty risk** on an often unregulated company. The firm's incentive is effectively that of a B-book broker (→ 4 Brokers; 22.11): it profits when traders fail.

**Expert notes:** A firm that hedges top traders on a real account has *some* alignment with you; a firm that doesn't is relying on the law of large numbers across fee payers. Neither is wrong in itself, but the second is fragile when many traders win at once (e.g. a strong, trending gold market in which many simple long strategies pass).

**Related:** → 33.13 Economics of the firm · → 22.11 Brokers: spreads, financing & B-booking · → 33.24 Firm failures

---

## 33.13 — The economics of a retail prop firm

**Level:** 🟠 Advanced

**What it is:** A retail prop firm's income is mainly **challenge fees** (plus resets, add-ons, subscriptions, sometimes broker/affiliate revenue). Its main cost is **payouts**, then marketing, affiliates, platform licences, data and staff.

**What it's used for:** Judging whether a firm can keep paying, and what behaviour its rules are designed to produce.

**How to use it (a back-of-envelope model, illustrative numbers):**
1. 1,000 people buy a $100k challenge at $540 → fee revenue **$540,000**.
2. Use FPFX Tech's reported rates (one vendor dataset, 2024): ~14% pass → 140 funded traders; ~45% of those get paid → ~63 paid traders.
3. Average payout reported ~4% of plan size → $4,000 × 63 ≈ **$252,000** paid out.
4. Gross margin ≈ $540,000 − $252,000 = **$288,000** before marketing (often a large share), platform fees, affiliates and refunds.
5. Now stress it: if pass and payout rates doubled (a strong trending market, or a widely copied strategy), payouts would be ~$504,000, nearly all the fee revenue. That's why firms change rules, ban strategies and add consistency clauses.

**Why it's good:** Understanding the model tells you what a firm will tolerate (steady, moderate traders) and what it will fight (anything that raises the payout rate quickly).

**Why it's bad / risks:** A model that depends on new fee income is vulnerable to falling sales. If marketing spend rises and sales fall, a firm can run out of cash to honour payouts, which is the pattern behind several 2024 failures (→ 33.24).

**Expert notes:** None of the big firms publish audited accounts showing this split in a standard way. Use clues: years in business, payout transparency, whether it owns a regulated broker (e.g. FTMO completed its acquisition of OANDA from CVC on 1 December 2025, per the companies' press release ⏳), and how often it changes rules. Rule changes that reduce payouts are a warning sign.

**Related:** → 33.14 Statistics · → 33.24 Failures · → 22.12 Signal sellers & prop-firm challenges

---

## 33.14 — Pass & payout statistics, and their sources ⏳

**Level:** 🟡 Intermediate

**What it is:** The best publicly available numbers (as of December 2026). Always check the **denominator**: per attempt, per person, or per funded trader.
- **FPFX Tech (vendor dataset, reported by Finance Magnates, 18 September 2024):** 10 firms, 300,000+ accounts, ~100,000 traders. About **14%** passed an evaluation; about **45%** of those received a payout, i.e. about **7%** of all traders; average payout about **4%** of plan size. Single vendor, period not stated, not audited.
- **Topstep's own disclosure, January–December 2025 (Topstep press page):** **16.8%** of Trading Combines initiated were completed; **51.8%** of individual participants who entered one or more Combines reached the Funded Level at least once; **33.3%** of individuals at the Funded Level received a payout; **0.71%** of individuals in Express Funded Accounts were called up to Live. Topstep notes the figures blend simulated and live trading.
- **Other firms**: some firms publish monthly figures in press releases (e.g. ATFunded reported 6% of traders reached funded status in a June dataset, per Finance Magnates ⏳); most large CFD firms publish **no** audited pass rates.

**What it's used for:** Setting realistic odds before paying.

**How to use it:**
1. Per-attempt pass rates (~14–17%) are lower than per-person rates (Topstep 51.8%) because people buy many attempts. **Your cost is per attempt.**
2. Rough Topstep chain (assuming the denominators line up, which they may not exactly): 51.8% reach funded × 33.3% get paid ≈ **17%** of participants paid at least once in 2025.
3. Even a payout doesn't mean net profit: the FPFX average payout (~4% of plan) must be set against all fees paid.

**Why it's good:** Real numbers kill the fantasy and let you do EV maths (→ 33.27).

**Why it's bad / risks:** Firm-published figures are unaudited marketing disclosures; vendor data covers unnamed firms; blogs recycle the same two sources with invented precision. Be suspicious of any "pass rate" without a named source and date.

**Expert notes:** Neither dataset says how many people are **net profitable after all fees**. That number, the one you care about, is not publicly known.

**Related:** → 33.13 Economics · → 33.15 Maths of passing · → 22.22 Evidence: retail CFD outcomes · → 16.18 Prop-firm challenges

---

## 33.15 — The maths of passing: barrier probabilities

**Level:** 🔴 Expert

**What it is:** A challenge is a **two-barrier problem**: equity wanders until it hits the profit target (+T) or the max loss (−D). Treat your trade results as a random walk with average gain per trade μ (your expectancy in R, → 12.24) and variance σ² (in R²). The classic result for Brownian motion with drift:

**P(pass) = (e^(2μD/σ²) − 1) ÷ (e^(2μD/σ²) − e^(−2μT/σ²))**, with T and D measured in R.

With **zero edge** (μ → 0) this becomes **P = D ÷ (T + D)**. So a 10% target and a 10% max loss gives **50%** for a coin-flipper, and a 5% phase 2 with 10% max loss gives 10 ÷ 15 ≈ **67%**. Two phases: 0.5 × 0.67 ≈ **33%** for zero edge, before costs, daily limits and rule breaches.

**What it's used for:** Choosing **risk per trade** and comparing products scientifically, and understanding why real pass rates (~14%) are far below the zero-edge 33%: costs, over-sizing, daily-limit breaches, and negative-edge trading.

**How to use it (worked example; system: 40% wins at +2R, 60% losses at −1R → μ = 0.4×2 − 0.6×1 = **+0.2R**; E[X²] = 0.4×4 + 0.6×1 = 2.2, so σ² = 2.2 − 0.04 = **2.16**):**
1. Risk 0.5% per trade → T = D = 20R. 2μ/σ² = 0.185. e^(0.185×20) = e^3.70 ≈ 40.6; e^(−3.70) ≈ 0.025. P ≈ (40.6 − 1) ÷ (40.6 − 0.025) ≈ **0.98**. Expected trades ≈ T ÷ μ = 20 ÷ 0.2 = ~100.
2. Risk 2% per trade → T = D = 5R. e^(0.926) ≈ 2.52; e^(−0.926) ≈ 0.40. P ≈ 1.52 ÷ 2.12 ≈ **0.72**, but in ~25 trades.
3. Now a **negative-edge** trader (μ = −0.05R, same σ²): at 0.5% risk P ≈ (0.396 − 1) ÷ (0.396 − 2.524) ≈ **0.28**; at 2% risk P ≈ (0.793 − 1) ÷ (0.793 − 1.261) ≈ **0.44**.

**Why it's good:** It explains the core truth: **with a real edge, smaller risk raises your pass probability; without one, bigger bets raise it** ("bold play"). This is why many challenge-takers go big, and why firms profit anyway: high-risk gamblers who pass tend to fail on the funded account.

**Why it's bad / risks:** The model ignores daily loss limits, trailing floors, fat tails, gaps and serial correlation. Your μ and σ are estimates with big error bars (→ 11.24).

**Expert notes:** Run a **Monte Carlo** with your own trade list, the exact rules (daily limit, trailing floor, consistency, min days) and realistic costs (→ 11.25). Code: resample trades, track equity, daily P&L and floor each step, stop on breach or target, repeat 10,000 times, report P(pass), median days and P(pass both phases).

**Related:** → 33.16 Sizing against limits · → 12.23 Risk of ruin · → 12.24 Expectancy · → 11.25 Monte Carlo & bootstrap

---

## 33.16 — Sizing risk per trade against drawdown limits

**Level:** 🟡 Intermediate

**What it is:** A mechanical sizing framework for prop rules: size from the **distance to the floor** and the **daily limit**, not from "account size".

**What it's used for:** Making a breach statistically unlikely while still being able to reach the target in reasonable time.

**How to use it (mechanical rules):**
1. **Room** = min(equity − max-loss floor, your personal daily stop − today's loss − open risk).
2. **Risk per trade** = min(1/15 of distance-to-floor, 1/3 of personal daily stop). Common practice is 0.25–1% of starting balance; with trailing floors use the trailing amount, not the balance.
3. **Losing-streak check**: probability of k losses in a row at win rate p is (1 − p)^k. At p = 0.4, 10 straight losses has probability 0.6^10 ≈ 0.6% per 10-trade window, but over hundreds of trades a 10-loss streak somewhere becomes fairly likely (→ 12.22). Your floor must survive ~10–15 R of drawdown.
4. **Position size (XAU/USD CFD, 1 lot = 100 oz ⏳)**: lots = risk $ ÷ (stop distance in $ × 100).

Worked example: $100,000 2-step, 10% static floor, 5% DLL, personal daily stop $2,000. Risk = min($10,000 ÷ 15 ≈ $667, $2,000 ÷ 3 ≈ $667) → use **$600**. Gold H1 ATR ~$12 (illustrative); stop = 1.5 × ATR = $18. Lots = 600 ÷ (18 × 100) = **0.33 lots**. Target 10% = $10,000 ≈ 16.7R.
5. **Step down after losses**: e.g. halve risk if drawdown from peak exceeds 4%; return to normal after recovering half of it.
6. **Step down near the target**: in the last 2% of the target, cut risk so one loss can't push you back significantly.

**Why it's good:** Converts vague "be careful" into numbers you can code into an EA or a spreadsheet (→ 19.21).

**Why it's bad / risks:** Too small and you never reach the target (fees per month on futures products); too big and variance kills you.

**Expert notes:** The optimal risk per trade depends on your edge (→ 33.15). Kelly sizing (→ 12.25) is irrelevant here because the payoff isn't long-run growth; it's a barrier game with a fixed fee. Simulate a grid of risk levels (0.25%, 0.5%, 0.75%, 1%) and pick the one that maximises **expected payout minus expected fees**, not P(pass) alone.

**Related:** → 33.15 Maths of passing · → 12.5 Position-size formula · → 12.7 Sizing CFDs · → 12.22 Losing streaks

---

## 33.17 — Strategies that fit (and break) prop rules

**Level:** 🟡 Intermediate

**What it is:** A rule-fit map of common trading styles:
- **Good fit**: intraday or short swing strategies with defined stops, modest win-rate/payoff (e.g. 40–55% at 1.5–2R), trades closed by session end; session strategies on gold (London/NY opening-range breakouts, → 10.18) with fixed risk; trend pullbacks with hard stops.
- **Conditional fit**: swing trend following (→ 10.8) works only on static-drawdown, weekend-allowed products; it fails under intraday trailing limits because big open profits get given back.
- **Poor fit**: grid and martingale (→ 10.29, 10.30): banned or fatal; news straddles (restricted); wide-stop position trading (daily limits); low-win-rate, high-payoff systems (long losing streaks hit the floor); scalping where costs and "HFT" rules bite (→ 10.28).

**What it's used for:** Picking (or adapting) a strategy before paying for a challenge.

**How to use it:**
1. Take your backtested trade list (→ 11.35) and **replay it under the firm's exact rules**, including daily limit timing and trailing floor.
2. Check the **worst rolling 1-day, 5-day and 20-day loss** versus the DLL and max loss.
3. Check **best day ÷ total profit** for consistency rules.
4. If it fails, change sizing or product, not the strategy's logic, unless you re-test from scratch.

**Why it's good:** Most challenge failures are **fit** failures (a plausible strategy under the wrong rules), which can be checked before paying.

**Why it's bad / risks:** Optimising a strategy *to* a firm's rules is curve-fitting by another name (→ 11.10).

**Expert notes:** Evidence rating for "prop-friendly strategy X passes challenges": **(C)**. There is no independent evidence that any named strategy passes at higher rates. What is mathematically certain (A) is that lower variance relative to the limits raises pass probability for any positive-edge strategy (→ 33.15).

**Related:** → 33.15 Maths · → 33.18 Gold pitfalls · → 10.33 Choosing your first strategy · → 11.35 A full honest test

---

## 33.18 — Gold-specific prop pitfalls

**Level:** 🟡 Intermediate

**What it is:** Gold (XAU/USD) is one of the most popular instruments on prop platforms because it moves a lot. That is exactly why it kills accounts. Specific traps:
- **Size per point**: on most MT5 prop servers 1 lot = 100 oz, so each $1 move = $100 per lot ⏳ (check the contract spec; some servers differ). Traders used to forex "pips" over-size.
- **Volatility regime**: gold's daily range expanded sharply in 2025–26 as prices rose (→ 15 History). A fixed "$5 stop" that was sensible at lower prices is noise now. Use ATR-based stops (→ 12.11).
- **News**: US CPI, NFP, FOMC and Fed speakers move gold tens of dollars in seconds (→ 6.29). Many funded accounts restrict trading around them (→ 33.8).
- **Rollover/daily reset**: spreads on gold CFDs widen around the 5 pm New York rollover (≈ 10 pm UK, → 8.15), close to many firms' daily reset times. Open positions with tight stops get hit; equity-based DLLs measure the spread spike.
- **Leverage caps on metals**: firms often cap metals leverage lower than forex ⏳, which limits lots and margin.
- **Swaps**: overnight financing on long gold CFDs counts against P&L.
- **Correlated positions**: gold + silver + "gold miners" + AUD/USD on several accounts is one bet (→ 12.19).

**What it's used for:** Translating the general rules into gold-sized numbers.

**How to use it:**
1. Before each session, note gold's ATR(14) on H1 and D1 and the day's red-flag events (→ 20.11).
2. Set max lots per trade = personal risk ÷ (ATR-based stop × 100).
3. Be flat (or at reduced size with wide protection) before restricted events and before the daily reset if spreads typically spike on your server.
4. Never trade gold on a prop account the way you'd trade a forex major: 1 lot of gold is not 1 lot of EUR/USD in risk.

**Why it's good:** Gold's range lets disciplined traders reach targets in fewer trades.

**Why it's bad / risks:** The same range breaches daily limits in minutes.

**Expert notes:** Futures traders can use **MGC** (10 oz, $1 per $0.10 tick, i.e. $10 per $1 move) to size gold finely under a trailing dollar drawdown (→ 33.21, 3.17).

**Related:** → 12.11 ATR stops · → 6.29 How gold reacts · → 8.15 Spreads by time of day · → 3.17 Gold futures basics

---

## 33.19 — Behaviour by stage: phase 1, phase 2, funded

**Level:** 🟡 Intermediate

**What it is:** The optimal behaviour changes as you move through the stages, because the payoff changes:
- **Phase 1**: you are trying to reach a target with limited room; your loss if you fail is the fee.
- **Phase 2**: you have already "spent" luck and time to get here; failing costs a fee **plus** the value of the phase-1 pass. Smaller target, same floor → the zero-edge pass chance is already higher (→ 33.15), so reduce risk.
- **Funded**: there is no target; the aim is a **stream of payouts**. Losing the account destroys the value of all future payouts, so capital preservation dominates.

**What it's used for:** Avoiding the common pattern: pass with aggressive sizing, then blow the funded account in the first week.

**How to use it (mechanical stage rules, illustrative):**
1. Phase 1: base risk 0.5%; reduce to 0.25% if drawdown > 4%.
2. Phase 2: base risk 0.35–0.5%; stop trading for the day after +1.5% (to respect consistency rules and protect the pass).
3. Funded: risk 0.25–0.5%; request a payout at the first eligible date; build a buffer before raising size; after any payout, restart at base risk.
4. All stages: two consecutive losing days → next day at half size.

**Why it's good:** Matches risk to what you have to lose at each stage.

**Why it's bad / risks:** Over-caution can make the funded stage pointless if payout minimums or inactivity rules apply.

**Expert notes:** Firms see that traders who pass by high-variance betting tend to breach once funded; that's part of why the payout rate among passers is under half in the FPFX data (~45%). Steady sizing through all stages is both safer and more consistent with "trade like it's real money" clauses.

**Related:** → 33.15 Maths · → 33.16 Sizing · → 13.20 Winning streaks · → 13.19 Losing streaks

---

## 33.20 — Futures prop vs CFD prop

**Level:** 🟡 Intermediate

**What it is:** Two families of retail prop firms:
- **CFD/forex prop** (FTMO-style): trade CFDs on XAU/USD, forex and indices on MT4/MT5, cTrader, DXtrade or Match-Trader; one-off fee; limits in % of balance; simulated prices from a broker/liquidity feed.
- **Futures prop** (Topstep/Apex-style ⏳): trade exchange futures (e.g. CME gold **GC** 100 oz, **MGC** 10 oz, → 3.17) on platforms like TopstepX, Tradovate, NinjaTrader or Rithmic-based software; usually a **monthly subscription**, sometimes an activation fee; limits in **dollars**, often an **EOD trailing** maximum loss and **contract-size caps** (Topstep $50K: 5 minis / 50 micros ⏳); positions usually flat by the session close (Topstep's day ends 3:10 pm CT ⏳).

**What it's used for:** Choosing the environment that matches your market, hours and strategy.

**How to use it:**
| Feature | CFD prop | Futures prop |
|---|---|---|
| Gold instrument | XAU/USD CFD (100 oz per lot typical ⏳) | GC (100 oz), MGC (10 oz) |
| Price source | Broker/LP feed, simulated | Real exchange data (sim or live) |
| Costs | Spread + commission + swaps | Commission + exchange fees per contract |
| Drawdown | Often static % (2-step) | Often EOD trailing $ until lock |
| Overnight | Often allowed (rules vary) | Usually flat by session end |
| Fees | One-off, refundable at some firms | Monthly until pass |
| US clients | Often restricted since 2024 ⏳ | Main market |

**Why it's good:** Futures prop uses transparent exchange prices and fees; CFD prop gives more instruments, overnight holding and % limits.

**Why it's bad / risks:** Futures trailing limits are tight in dollar terms (a $2,000 limit is only a $20 gold move against 10 MGC contracts); monthly fees mount up; CFD prop relies on a simulated feed that may not match real liquidity.

**Expert notes:** For a UK gold trader, MGC on a futures prop gives precise sizing and real-market data; XAU/USD on CFD prop gives London-hours flexibility and overnight holds. UK time: CME gold trades nearly 23 hours a day, with a daily break around 10–11 pm UK (→ 8.9).

**Related:** → 33.21 Futures worked example · → 3.17 Gold futures basics · → 3.27 CFD vs spread bet vs futures · → 8.9 COMEX hours

---

## 33.21 — Futures prop worked example: MGC under a trailing drawdown ⏳

**Level:** 🟠 Advanced

**What it is:** A full sizing walk-through on a Topstep-style $50K combine (parameters from Topstep's help centre, December 2026 ⏳): profit target **$3,000**, maximum loss limit **$2,000** trailing on end-of-day balance and locking at the starting balance, optional daily loss limit **$1,000**, max **5 GC or 50 MGC**, consistency target best day < **$1,650**, minimum **2** trading days.

**What it's used for:** Showing why "$50K" means "$2,000 of real risk room".

**How to use it:**
1. Contract values: MGC = 10 oz → **$10 per $1** move; GC = 100 oz → **$100 per $1** move (→ 3.17).
2. Personal limits: risk per trade = 7.5% of MLL = **$150**; personal daily stop = **$450** (3 losses).
3. Stop from volatility: gold 5-minute ATR(14) = $2.50 (illustrative); stop = 3 × ATR = **$7.50**.
4. Size: MGC risk per contract = $7.50 × $10 = $75 → $150 ÷ $75 = **2 MGC**. One GC would risk $750 (37.5% of the whole MLL), far too much.
5. Target maths: $3,000 ÷ $150 = 20R. With +0.2R expectancy per trade that's ~100 trades on average (→ 33.15); at 3 trades a day, ~6–7 weeks plus monthly fees.
6. Consistency: don't let one day exceed $1,650 (11R at this size); stop adding trades after ~+$1,200 on a day.
7. Trailing: after a +$1,000 day, the floor rises $1,000. Your room is still $2,000 below the new EOD high until the floor locks at $50,000 (end-of-day balance ≥ $52,000).

**Why it's good:** Micro contracts let a careful trader size gold exactly under a small dollar drawdown.

**Why it's bad / risks:** Commissions per micro contract matter at this scale (a few dollars round trip per MGC ⏳ adds up over 100+ trades); slippage on real exchange data around news is real.

**Expert notes:** The single most common futures-prop mistake is trading GC (or 5–10 MGC) as if the account were really $50,000. Write "my account is $2,000" on a sticky note.

**Related:** → 33.5 Trailing drawdown · → 33.16 Sizing · → 12.9 Sizing futures · → 33.20 Futures vs CFD prop

---

## 33.22 — Payout denials, terms & KYC

**Level:** 🟡 Intermediate

**What it is:** The ways a firm can refuse or delay paying even when you "made" the profit:
- **Rule-interpretation denials**: "gambling behaviour", "inconsistent lot sizes", "news trading", "exploiting simulated conditions", "copy trading" or "account management" (→ 33.9).
- **KYC failures**: identity mismatch, residence in a restricted country, using someone else's payment card, multiple accounts over the allowed limit.
- **Contract terms**: the agreement usually lets the firm terminate at its discretion, change rules prospectively, and choose governing law outside the UK.
- **Operational**: "internal audits", processor problems, insolvency (→ 33.24).

**What it's used for:** Protecting your payout before you earn it.

**How to use it:**
1. Before buying: read and save (PDF, dated) the terms, FAQ and prohibited-practices pages; note the governing law and dispute process.
2. Trade with **consistent risk**, avoid prohibited windows, and don't use shared EAs or signal-group trades.
3. Complete KYC **early** and in your own name with your own payment method.
4. Keep your own trade records (export statements weekly) and screenshots of the equity and rule dashboards.
5. If denied: ask in writing for the specific rule and trades cited; escalate via the firm's complaints process; if you paid by card, ask your card issuer about a chargeback (time limits apply); report suspected fraud to Report Fraud (which replaced Action Fraud in England, Wales and Northern Ireland, → 13.30, 16.30).

**Why it's good:** Most denials are avoidable if you know the triggers.

**Why it's bad / risks:** Retail prop firms are usually outside the Financial Ombudsman Service and FSCS (→ 33.25), so your remedies are contractual and often abroad.

**Expert notes:** Finance Magnates reported in March 2024 that The Funded Trader denied many payouts citing an internal audit and its "gambling policies", then paused operations; a year later it reported 1,272 clients still awaiting payouts (Finance Magnates, March 2025 ⏳). The lesson is not that one firm was bad but that discretion clauses + weak finances = payout risk.

**Related:** → 33.9 Prohibited strategies · → 33.24 Failures · → 16.30 What to do if you've been scammed

---

## 33.23 — Platform & technology dependence ⏳

**Level:** 🟠 Advanced

**What it is:** Retail prop firms depend on licensed trading platforms (MetaTrader 4/5, cTrader, DXtrade, Match-Trader, NinjaTrader, Tradovate, proprietary platforms like TopstepX) and on data/broker partners. If the platform owner withdraws the licence, the firm can lose its whole business overnight.

**What it's used for:** Understanding a risk outside both your control and the firm's trading.

**How to use it:**
1. Note which platform and which technology/broker partner the firm uses, and whether it has more than one.
2. Prefer firms that have survived at least one platform disruption with payouts intact.
3. Keep your own copy of trade history; a platform switch can wipe dashboards.

Verified events (Finance Magnates and FX News Group reporting ⏳): in **early 2024** MetaQuotes began suspending or terminating MT4/MT5 access for prop firms, notably those serving US clients; **True Forex Funds** halted in February 2024 after its licences were terminated, tried to relaunch on cTrader, and later announced permanent closure citing insolvency; **SurgeTrader** lost MetaQuotes access, then its Match-Trader arrangement, and ceased operations in 2024. Many firms then migrated to DXtrade, cTrader or Match-Trader and some stopped accepting US clients. In futures, Topstep made TopstepX the only platform for new combines from **7 July 2025** (Topstep help centre).

**Why it's good:** Knowing the dependency explains sudden rule or platform changes.

**Why it's bad / risks:** A platform change can change fills, spreads, symbols, contract sizes (1 lot of gold may not mean 100 oz on a new server), and even your account's existence.

**Expert notes:** Re-check every instrument specification after any platform migration before placing a trade. Gold contract sizes and tick values differ between servers.

**Related:** → 33.24 Failures · → 8.26 Latency, platforms & VPS · → 19.34 Go-live checklist

---

## 33.24 — Firm failures & enforcement history ⏳

**Level:** 🟡 Intermediate

**What it is:** A short, verified timeline (sources: CFTC complaint as summarised in court reporting, Finance Magnates, FX News Group, company releases; December 2026):
- **My Forex Funds (Traders Global Group, Canada):** in **2023** the US CFTC sued, alleging fraud and that the firm collected at least **$310 million** in fees since November 2021; assets were frozen and the firm stopped operating. On **13 May 2025** a New Jersey federal judge dismissed the case **with prejudice** and imposed **Rule 11 sanctions on the CFTC** for bad-faith misconduct after a special master's recommendation; the CFTC was ordered to pay defence costs (reported at about $3.1 million). Later reports said the firm was planning a return.
- **True Forex Funds:** halted February 2024 after MT4/MT5 licence termination; later announced permanent closure citing insolvency.
- **The Funded Trader:** payout denials (March 2024), "paused all operations" (late March 2024), slow partial repayments; sister firm Skilled Funded Trader suspended operations.
- **SurgeTrader:** ceased operations in 2024 after losing platform access.
- **FTMO:** completed the acquisition of OANDA (a regulated broker group) from CVC on 1 December 2025, an example of consolidation toward regulated brokerage.

**What it's used for:** Showing that payout risk is real and that "regulatory action" headlines need follow-up: the most famous enforcement case ended in a loss for the regulator.

**How to use it:**
1. Search "[firm name] + Finance Magnates", "+ CFTC", "+ FCA warning", "+ payout delays" before buying (→ 33.26).
2. Treat money owed by a prop firm as an unsecured debt of a private company. Withdraw as soon as allowed.

**Why it's good:** History is the best predictor of how firms behave under stress.

**Why it's bad / risks:** Only the big events get reported; many small firms close quietly. Don't over-read one case either way: the MFF dismissal was about the regulator's conduct, not a ruling that the business model was sound.

**Expert notes:** The 2024 cluster of failures followed a boom in new firms, heavy affiliate marketing and a platform shock. A similar cluster can follow any big change: platform licensing, payment processors, or a regulator taking an interest.

**Related:** → 33.22 Payout denials · → 33.23 Platform dependence · → 33.25 Regulation · → 15 History & case studies

---

## 33.25 — How retail prop firms are (and aren't) regulated ⏳

**Level:** 🟠 Advanced

**What it is:** As of December 2026:
- **UK:** Selling a simulated trading evaluation with a profit share is generally **not** a specific FCA-regulated activity, and most retail prop firms are not FCA-authorised for it. That means **no FSCS** protection and usually **no Financial Ombudsman** access. The FCA's main levers are (a) the **financial promotions** regime (promoting regulated products such as CFDs, or investments, needs an authorised person's approval, → 33.40), and (b) its **Warning List** of unauthorised firms. Several prop-style names appear on it (IOSCO's I-SCAN records an FCA warning against an entity named "Funded Trader" dated 12 August 2025; check the FCA site for the exact entity, which may not be the better-known firm with a similar name).
- **UK consumer law** (e.g. unfair-terms rules in the Consumer Rights Act 2015) can apply to UK consumers, but enforcing it against an offshore company is hard.
- **US:** the CFTC's attempt to treat a prop firm as a fraud on retail customers (My Forex Funds) collapsed in 2025 (→ 33.24). Futures prop firms that put traders on live accounts use their own capital through registered brokers.
- **Other regulators** issue alerts on specific firms (e.g. Norway's Finanstilsynet on FundingFX in 2022).

**What it's used for:** Setting expectations: your protection is mostly the firm's reputation and your contract.

**How to use it:**
1. Check the firm and its group on the FCA Register and Warning List (→ 16.5); "regulated" broker partners don't make the prop firm itself regulated.
2. Assume no compensation scheme. Size your exposure (fees + unpaid profit) accordingly.
3. Be wary of firms that blur the line, e.g. taking **deposits** or "investor" money, offering "managed accounts", or selling signals with the challenge (→ 33.39–33.40).

**Why it's good:** Knowing the gap stops false comfort ("they have an FCA-regulated broker, so I'm protected").

**Why it's bad / risks:** Regulation could change quickly in any jurisdiction; rules may tighten, firms may exit markets (several stopped serving US clients in 2024).

**Expert notes:** Low-quality websites claim "new FCA prop-firm rules" regularly. We could not verify any FCA rulebook specific to retail prop firms as of December 2026; check the FCA's own publications.

**Related:** → 16.2 Regulated vs unregulated · → 16.5 FCA Register, Warning List & ScamSmart · → 17.28 FOS & FSCS · → 33.26 Evaluating a firm

---

## 33.26 — How to evaluate a prop firm: due-diligence checklist

**Level:** 🔵 Beginner

**What it is:** A scored checklist to compare firms before paying. Score each item 0 (bad/unknown), 1 (partial) or 2 (good).

**What it's used for:** Replacing affiliate "top 10 prop firms" lists (often paid placements) with your own evidence.

**How to use it:**
1. **Age & track record**: ≥ 3 years operating, survived 2024's platform shock.
2. **Ownership & transparency**: named owners and company, registered address, published accounts if any, group structure (regulated broker in the group?).
3. **Payout evidence**: independent payout reports, not just firm-posted certificates; recent complaints about delays.
4. **Rules clarity**: complete written rules; how DLL/max loss is computed (balance/equity, reset time); clear list of prohibited practices; no vague "discretion" without definitions.
5. **Rule stability**: few changes that disadvantage existing accounts; changes apply only to new accounts.
6. **Statistics disclosure**: publishes pass/payout data with denominators (Topstep does, → 33.14).
7. **Execution & costs**: platform, gold spread/commission, swaps, contract size per lot, slippage on news.
8. **Payment methods**: bank/card in your name, sensible processing time, fees.
9. **Regulatory searches**: FCA Warning List, IOSCO I-SCAN, CFTC/NFA, local regulators; court cases.
10. **Fit with your strategy** (→ 33.17): Monte Carlo pass probability under its rules.
11. **Terms**: governing law, dispute process, termination, right to change rules.
12. **Marketing behaviour**: constant flash sales, "90% off", heavy affiliate pushing, influencer giveaways — these signal a fee-volume business.

Pass mark: ≥ 18/24 and no zero on items 3, 4 or 9.

**Why it's good:** Turns gut feel into a comparable score; easy to repeat yearly.

**Why it's bad / risks:** Even a high score can't guarantee solvency; information is self-reported.

**Expert notes:** Reviews on Trustpilot and Discord are manipulated in both directions (fake praise, disgruntled breaches). Weight specific, dated, verifiable complaints over star ratings.

**Related:** → 16.29 How to verify anything · → 33.24 Failures · → 33.25 Regulation · → 20.19 Opening a broker account: due-diligence SOP

---

## 33.27 — Your challenge budget & stopping rules

**Level:** 🟡 Intermediate

**What it is:** Treating challenge fees as a **business expense with an expected value (EV)** and fixing in advance how much you'll spend before stopping.

**What it's used for:** Preventing the "one more reset" spiral, which works like a gambling loop (→ 13.29).

**How to use it:**
1. **EV per attempt** = P(eventually paid) × expected total payouts − fee − your time cost.
2. Typical buyer (rough, using FPFX's ~7% paid and ~$4,000 average payout as illustrative inputs): 0.07 × $4,000 − $540 = $280 − $540 = **−$260** per attempt.
3. A trader with a tested edge whose Monte Carlo says P(paid) = 0.35 and expected payouts $5,000: 0.35 × 5,000 − 540 = **+$1,210**, but only if those estimates are true.
4. Budget: maximum **3 attempts** or a fixed £ amount (e.g. £1,500 a year), whichever comes first.
5. **Stop rules**: two consecutive failures for the **same reason** → stop and fix the cause on a demo or small live account (→ 11.34); never buy a new attempt on the same day as a failure.
6. Track fees, resets and payouts in one ledger; review quarterly (→ 20.17).

**Why it's good:** It puts a ceiling on losses and forces you to measure, not hope.

**Why it's bad / risks:** EV inputs are guesses; most people overestimate their P(paid).

**Expert notes:** If you can't produce a positive record on a small **real** account (e.g. £500–£2,000 with 0.5–1% risk) over 100+ trades, the challenge is unlikely to change that. Your own real account also builds a verifiable track record (→ 33.38); a failed challenge doesn't.

**Related:** → 33.14 Statistics · → 33.15 Maths · → 13.29 Gambling harm warning signs · → 12.24 Expectancy

---

## 33.28 — Multiple accounts, copy-trading & cross-firm hedging

**Level:** 🟠 Advanced

**What it is:**
- **Multiple accounts** at one firm (allowed up to a cap at many firms) or across firms, often traded together with a **trade copier**.
- **Cross-firm hedging**: long gold on firm A, short on firm B, so one account passes while the other fails, then "only" losing one fee. Firms prohibit it and share or detect patterns.
- **Copy-trading signal groups** into prop accounts: identical trades across thousands of accounts.

**What it's used for:** People use these to "diversify" or game the barrier maths.

**How to use it (safely):**
1. If you run several accounts, **treat them as one book**: total risk across all accounts must fit your personal daily stop. Five accounts × 0.5% = 2.5% of correlated risk on the same gold trade.
2. Use a copier only between accounts **you** own and only where each firm's rules allow it; disclose if required.
3. **Never** hedge across firms or accounts. Beyond being prohibited (payout denial), it has **negative EV**: you pay two fees plus costs for one expected pass.

Worked example of hedging EV (zero edge, symmetric 10%/10% barriers): two accounts, opposite trades → exactly one hits +10% and the other −10%. You get one pass for two fees, i.e. what you'd get on average from two independent coin-flip attempts, minus double costs, plus a high chance the firm detects it and refuses to pay.

**Why it's good:** Legit multiple accounts can spread firm-specific payout risk (not market risk).

**Why it's bad / risks:** Correlated blow-ups: one gold spike takes out every account at once; detection leads to bans across firms that share data or technology providers.

**Expert notes:** Multiple accounts increase **firm** diversification but not **strategy** diversification. Your edge is the same in all of them.

**Related:** → 33.9 Prohibited strategies · → 12.19 Correlation & portfolio heat · → 16.21 Copy trading, PAMM & MAM risks

---

## 33.29 — Real proprietary trading firms

**Level:** 🔵 Beginner

**What it is:** Companies that trade their **own** capital for profit and employ (or contract) traders to do it. Main types:
- **Electronic market makers & HFT firms** (e.g. Jane Street, Optiver, IMC, Susquehanna/SIG, XTX Markets, Citadel Securities, Hudson River Trading, all with large London or European presences): profit from providing liquidity and from speed/statistical edges (→ 22.10).
- **Bank trading desks**: since post-2008 reforms, banks mainly do client-driven market-making rather than pure prop; precious-metals desks at bullion banks make markets in gold and lend/lease it (→ 22.3, 22.4).
- **Commodity trading houses & physical traders**: trade metals with physical logistics and financing.
- **Point-and-click / "arcade" prop shops**: smaller firms where traders trade the firm's account with real leverage; some require the trader to put up a **risk deposit** or pay **desk fees**, training fees or data fees, so read the economics carefully.
- **Family-office / partner prop**: a wealthy individual's capital traded by a small team.

**What it's used for:** Knowing what a genuine trading job looks like, as opposed to buying challenges.

**How to use it:**
1. Real prop pays **you** (salary + bonus, or a payout from real profits); you should not pay to join (exception: transparent risk-capital deposits at small shops, which are a different deal and need careful reading).
2. Check the firm on the FCA Register and Companies House: many are FCA-authorised investment firms or exchange members.
3. Ask about risk limits, capital, payout formula, who bears losses, desk fees, and whether the account is real.

**Why it's good:** Real capital, real market feedback, mentoring, infrastructure, and a career path.

**Why it's bad / risks:** Very competitive entry; performance-based pay can be volatile; small shops can close; desk-fee models can make money from traders rather than with them.

**Expert notes:** Most modern prop firms are **technology businesses**: discretionary "gut feel" gold trading is a small part of the industry. Their edge is infrastructure, data, risk systems and scale (→ 22.18 Speed edges). A retail trader learns the most by copying their **process** (research → test → small size → scale with limits), not their speed.

**Related:** → 33.1 Two meanings · → 33.30 Getting hired · → 22.10 HFT & electronic market makers · → 22.3 Bullion banks

---

## 33.30 — How to get hired by a real trading firm

**Level:** 🟡 Intermediate

**What it is:** The usual routes into trading jobs in the UK:
- **Graduate programmes & internships** (spring weeks, summer internships, graduate trader schemes) at banks, market makers and trading firms. Typical candidates have degrees in maths, physics, computer science, engineering or economics.
- **Quant/technology routes**: software engineer or quant researcher roles, which often move closer to trading over time.
- **Lateral moves**: from operations, risk, sales or brokerage into trading.
- **Small prop shops** that train junior traders (check the economics, → 33.29).

**What it's used for:** Getting paid to trade with real capital, instead of paying fees for simulated capital.

**How to use it:**
1. **Skills the screens test** (as widely reported by candidates; formats vary by firm): fast mental arithmetic, probability and expected value, estimation ("Fermi") questions, market-making games (quote a bid/ask on an uncertain quantity), logic puzzles, coding (Python/C++) for quant roles, and behaviour under pressure.
2. **Prepare**: daily timed arithmetic practice; a probability textbook or puzzle book; practise explaining EV decisions aloud; build small projects (e.g. a clean gold backtest with honest out-of-sample tests, → 11.35) and put the code on GitHub.
3. **Show judgement, not P&L screenshots.** Firms value a candidate who can say "my strategy failed out of sample and here's why" more than one claiming a 300% month.
4. **Apply early**: many UK graduate cycles open the autumn before the start year ⏳.
5. **Know regulation**: if the role involves regulated activity, the firm will assess you under the FCA's Senior Managers & Certification Regime (fitness and propriety) and may require qualifications (→ 33.31).

**Why it's good:** Paid learning, real feedback, real capital.

**Why it's bad / risks:** Acceptance rates are tiny; recruiting is heavily skewed to top universities and early-career candidates; jobs can be cut when strategies stop working.

**Expert notes:** A personal track record on a small retail account rarely gets you hired on its own. Demonstrable maths, coding, and disciplined research process do. Retail "funded trader" certificates carry little weight with serious employers.

**Related:** → 33.29 Real prop firms · → 33.31 Career paths · → 11 Backtesting & quantitative research

---

## 33.31 — Career paths: bank, bullion desk, fund, prop, quant

**Level:** 🔵 Beginner

**What it is:** The main careers where trading skill is paid, and what each really involves:
| Path | What you do | Typical entry | Gold relevance |
|---|---|---|---|
| Bank sales & trading | Make markets for clients, manage a book, hedge | Graduate scheme | Precious-metals desks at bullion banks (LBMA members) |
| Bullion dealer / refiner / vault | Physical trading, logistics, financing | Commercial roles, graduate or lateral | Directly gold |
| Hedge fund / CTA | Portfolio manager, analyst, quant researcher | Experience or PhD/quant route | Macro funds and CTAs trade gold futures (→ 22.8, 22.9) |
| Asset manager | Fund management, commodities/ETF desks | Graduate, CFA | Gold ETFs and multi-asset allocation |
| Prop / market maker | Trader, quant, developer | Graduate, tests | Metals futures/options market-making |
| Broker / exchange | Dealing desk, risk, product | Graduate or lateral | CFD gold pricing and risk (→ 4) |
| Risk & compliance | Market risk, surveillance | Graduate, lateral | Market-abuse surveillance in metals (→ 8.29) |
| Independent trader | Own capital | None | Your main market |

**What it's used for:** Seeing that "being a trader" has many paid forms besides trading your own savings.

**How to use it:**
1. Pick a path that matches your strengths: numeracy/coding → quant/prop; people & markets → sales & trading; physical/logistics → bullion.
2. Useful UK/international qualifications: **CFA** (Chartered Financial Analyst), **CFA UK's IMC** (Investment Management Certificate), **CISI** qualifications (e.g. for dealing/advice roles); some roles need specific exams for regulated activities; US futures roles may need NFA/FINRA exams (e.g. Series 3) ⏳.
3. Network through university societies, LinkedIn, CFA UK and LBMA/industry events.

**Why it's good:** A salaried role gives capital, data and training no retail trader can buy.

**Why it's bad / risks:** Long hours, high competition, and most roles involve far less "trading on views" than people imagine.

**Expert notes:** Independent trading is the only path where you carry 100% of the downside and no salary. Many successful independent traders first spent years in institutional roles.

**Related:** → 33.30 Getting hired · → 22.8 CTAs · → 22.9 Macro funds · → 2 How the gold market works

---

## 33.32 — Trading as a business in the UK: the tax map

**Level:** 🟠 Advanced

**What it is:** How the main kinds of trading income are usually taxed for a UK individual (2026/27 ⏳; general information, not tax advice):
| Activity | Usual UK treatment |
|---|---|
| Spread betting own money | Generally outside income tax and CGT (gambling), losses not relievable (→ 17.7, 17.8) |
| CFDs, futures, ETCs on own money | Usually **CGT** (18%/24%), unless the activity amounts to a trade (→ 17.9, 17.10, 17.16) |
| Physical gold coins/bars | CGT, with exemptions for UK legal-tender coins (→ 17.4) |
| **Prop-firm payouts** | You don't own an asset; you receive contractual payments. We found **no HMRC guidance specific to prop payouts**. They are most likely taxable **income**: self-employment (trading) income if you're carrying on a business of providing trading services, otherwise miscellaneous income. Not tax-free like spread-bet winnings. Take advice. |
| Signal/course/subscription income | Self-employment income |
| Salary at a trading firm | PAYE employment income |

**What it's used for:** Knowing what you owe before the money arrives.

**How to use it:**
1. If you receive prop payouts or other self-employed income, **register for Self Assessment** (normally by **5 October** after the tax year in which you start) (→ 17.21).
2. Income tax bands (England/Wales/NI, 2026/27 ⏳): personal allowance £12,570; 20% to £50,270; 40% to £125,140; 45% above. **Class 4 NICs**: 6% between £12,570 and £50,270, 2% above ⏳ (Scotland has its own income-tax bands, → 17.24).
3. The **£1,000 trading allowance** covers small gross self-employed income; if you use it you can't also deduct actual expenses.
4. **Making Tax Digital for Income Tax** applies from April 2026 if qualifying self-employment + property income exceeds £50,000, from April 2027 above £30,000 and from April 2028 above £20,000 (GOV.UK ⏳) (→ 17.22).
5. Convert USD payouts to GBP at the rate on receipt (or a consistent HMRC-accepted method) and keep the evidence.

**Why it's good:** Getting this right avoids penalties and interest, and lets you deduct legitimate expenses.

**Why it's bad / risks:** Many prop traders wrongly assume payouts are tax-free "like spread betting". Losses on challenge fees are only relievable if you're actually carrying on a trade.

**Expert notes:** Mixed situations (spread betting own capital + prop payouts + a salary) are common; get a one-off accountant review in your first payout year (→ 17.32).

**Related:** → 17.16 Badges of trade · → 17.21 Self Assessment · → 17.22 Making Tax Digital · → 33.33 Sole trader vs company

---

## 33.33 — Sole trader vs limited company

**Level:** 🔴 Expert

**What it is:** Two ways to run trading-related income:
- **Sole trader**: you and the business are the same; profits taxed as your income (income tax + Class 4 NICs).
- **Limited company**: a separate legal person paying **corporation tax** (19% on profits up to £50,000, 25% above £250,000, marginal relief between ⏳); you extract money as salary (PAYE/NICs) or dividends (2026/27: 10.75% basic, 35.75% higher, 39.35% additional; £500 dividend allowance ⏳).

**What it's used for:** Deciding whether a company is worth the cost and complexity, for prop payouts, signal/education income, or trading own capital (→ 17.17).

**How to use it (illustrative 2026/27 comparison, England, £60,000 profit, no other income ⏳):**
1. **Sole trader**: income tax = (50,270 − 12,570) × 20% + (60,000 − 50,270) × 40% = 7,540 + 3,892 = £11,432. Class 4 = 37,700 × 6% + 9,730 × 2% = 2,262 + 195 = £2,457. Net ≈ **£46,111**.
2. **Company**, salary £12,570: employer NIC ≈ (12,570 − 5,000) × 15% ≈ £1,136 (Employment Allowance usually unavailable to a one-director company where the director is the only employee ⏳). Company profit = 60,000 − 12,570 − 1,136 = 46,294; CT at 19% = £8,796; distributable £37,498. Dividend tax = (37,498 − 500) × 10.75% ≈ £3,977. Net ≈ 12,570 + 37,498 − 3,977 = **£46,091**, before ~£1,000–2,500 a year of extra accountancy and admin.
3. Result: at this level **no saving**; a company helps mainly if you **retain** profits inside it (e.g. to build trading capital), pay pension contributions, or have much higher profits. Model your own numbers with an accountant.

**Why it's good:** Retained profits taxed at 19–25%; limited liability for business debts; can look more professional to counterparties.

**Why it's bad / risks:** Double tax on extraction; company accounts and confirmation statements; spread bets in a company are taxable (→ 17.17); brokers may class companies as professional clients, losing retail protections (→ 17.26); IR35-style and anti-avoidance rules can apply in some setups.

**Expert notes:** Prop firms often pay companies as easily as individuals, but check the firm's contract allows it. Never set up a company just because "everyone online says it saves tax"; run the numbers above with your actual figures.

**Related:** → 17.17 Trading through a limited company · → 17.26 Retail vs professional · → 33.32 Tax map

---

## 33.34 — Capital planning & runway

**Level:** 🟡 Intermediate

**What it is:** Planning three separate pots: **living money**, **trading capital**, and an **emergency fund**, plus a **runway** (how long you can live without trading income).

**What it's used for:** Making sure a normal drawdown never forces you to trade bigger, sell at the bottom, or borrow.

**How to use it:**
1. **Emergency fund**: 6–12 months of essential costs, in cash, never used for trading.
2. **Runway** (if going full-time): months of living costs covered *without* trading income. Many professionals suggest 12–24 months; given how rare consistent profitability is (→ 13.2), more is safer.
3. **Required capital** for a target income: capital = target income ÷ realistic net return. Example: £30,000 a year ÷ 15% = **£200,000**, and some years will be negative (→ 13.26).
4. **Risk capital only**: money you can lose entirely without changing your life (→ 12.2).
5. **Withdrawal policy**: e.g. withdraw 50% of profits above the high-water mark each quarter; never top up after a drawdown without a formal review.
6. **Stress test**: what happens after a −20% year? Is runway still ≥ 12 months?

**Why it's good:** Removes the financial pressure that drives over-sizing and revenge trading (→ 13.14).

**Why it's bad / risks:** Most people's honest numbers show full-time trading isn't viable yet. That's useful information, not failure.

**Expert notes:** Professionals separate the business's capital from personal wealth and rarely risk more than a small fraction of net worth in an active strategy. A sensible path: job + small real account → evidence → part-time → full-time only with a long verified record and capital (→ 33.38).

**Related:** → 12.2 Risk capital · → 13.26 Trading as a business · → 33.36 Setting targets

---

## 33.35 — Expenses, budgets & deductibility

**Level:** 🔵 Beginner

**What it is:** The real cost base of a trading business: data and charting subscriptions (e.g. TradingView), platforms, VPS hosting for bots (→ 19.31), news feeds, challenge fees and resets, education, hardware, accounting software, accountant fees, bank/FX fees.

**What it's used for:** Knowing your break-even. Costs are a guaranteed loss; profits are not.

**How to use it:**
1. List every recurring cost monthly; annualise.
2. **Break-even** = annual costs ÷ (expected return on capital). Example: £1,800/year costs on a £10,000 account means you need **18%** just to break even.
3. Set a cost cap: e.g. total costs ≤ 5% of trading capital per year.
4. **Tax**: if you're carrying on a trade (prop payouts, signal business), expenses "wholly and exclusively" for the business are usually deductible against that income; if your trading is CGT-based or spread betting, most of these costs are **not** deductible (→ 17.19). Keep receipts regardless (→ 17.20).
5. Cancel any tool you haven't used in 30 days.

**Why it's good:** Cost discipline is the easiest edge you control.

**Why it's bad / risks:** Subscription creep: a £50 here and £30 there adds up to more than many retail accounts earn.

**Expert notes:** For small accounts, costs usually matter more than strategy choice. Free tools (→ 18) are enough for most gold traders.

**Related:** → 18 Tools, data & APIs · → 17.20 Record keeping · → 33.34 Capital planning

---

## 33.36 — Setting targets that make sense

**Level:** 🔵 Beginner

**What it is:** Choosing goals that are under your control (**process targets**) and realistic outcome ranges (**outcome expectations**), instead of income targets that encourage over-risking.

**What it's used for:** Running the business without forcing trades to "hit a number".

**How to use it:**
1. **Process targets** (weekly): 100% of trades with pre-defined stop; risk per trade within plan; journal completed; no trades in restricted windows; review done.
2. **Outcome expectations** (yearly), framed as ranges with a benchmark. For context: long-run gold itself has had long multi-year flat or falling periods as well as big rallies (→ 15). Comparing your result to buy-and-hold gold (→ 11.28) keeps you honest.
3. **Risk targets**: max drawdown limit (e.g. stop and review at −10% from peak, → 20.25).
4. **Never set a monthly income target** that your trading must pay. Markets don't pay on schedule.
5. Learn the professional yardsticks: a **Sharpe ratio** sustained above ~1 after costs is considered good for many professional strategies (→ 11.21); claims of very high Sharpe on small samples are usually overfitting or luck.

**Why it's good:** Process targets are achievable every day; outcomes follow (or don't) in their own time.

**Why it's bad / risks:** "Make £100 a day" targets lead to over-trading on slow days and doubling up after losses.

**Expert notes:** Evidence rating for "goal-setting improves trading results": **(C)** for trading specifically; the general psychology literature supports specific, controllable goals, but we know of no rigorous study on retail traders.

**Related:** → 13.23 Process vs outcome · → 11.21 Sharpe, Sortino, Calmar · → 20.16 Monthly review

---

## 33.37 — Performance reporting like a professional

**Level:** 🟡 Intermediate

**What it is:** A standard monthly report on your trading, the way a fund reports to investors: returns, risk, drawdown, costs, and behaviour, compared with a benchmark.

**What it's used for:** Seeing the truth about your business, spotting decay early, and building the record outside capital will ask for (→ 33.38, 33.41).

**How to use it (monthly report template):**
1. **Returns**: monthly and year-to-date **time-weighted return** (TWR: removes the effect of deposits/withdrawals by chaining sub-period returns). Example: +4% before a deposit, −1% after → TWR = 1.04 × 0.99 − 1 = **+2.96%**. Also show money-weighted return (IRR) for your own wealth.
2. **Benchmark**: buy-and-hold gold in GBP and USD over the same period (→ 11.28).
3. **Risk**: annualised volatility, **max drawdown** and current drawdown from the **high-water mark** (the highest equity reached), Sharpe/Sortino/Calmar (→ 11.21, 11.22).
4. **Trade stats**: number of trades, win rate, average win/loss in R, expectancy, profit factor (→ 11.23).
5. **Costs**: spread, commission, swaps, platform/data fees, as % of capital.
6. **Process**: rule breaches, trades outside plan, journal completion (→ 13.22).
7. **Comment**: what worked, what didn't, any changes (with reasons and test evidence).

**Why it's good:** A fixed format stops you cherry-picking good months.

**Why it's bad / risks:** Statistics on small samples are noisy: 20 trades can't confirm an edge (→ 11.24).

**Expert notes:** Professional managers follow standards such as the CFA Institute's **GIPS** (Global Investment Performance Standards) for firm-level reporting: all accounts included, no cherry-picking, consistent methods. Even as an individual, adopting the core principle (report **everything**, including closed and failed accounts) makes your record credible.

**Related:** → 20.16 Monthly review & performance stats · → 11.21 Risk-adjusted metrics · → 33.38 Track record

---

## 33.38 — Building a verifiable track record ⏳

**Level:** 🟡 Intermediate

**What it is:** Evidence of past performance that a sceptical third party can check. Tools and levels of credibility (weakest → strongest):
1. **Screenshots / spreadsheets**: easily faked; worthless to outsiders.
2. **Third-party trackers connected to the broker**: **Myfxbook** (badges: "**Track Record Verified**" = history matches the broker's data via the read-only investor password; "**Trading Privileges Verified**" = the person who added it holds the master password) and **FX Blue** (publishes live statistics from MT4/MT5 accounts). Better, but they show results, not whether the account is real-money or demo, unless that's separately verified, and they can't stop someone showing only their best account.
3. **Broker statements** for a real-money account, complete and continuous.
4. **Accountant-verified or audited** statements, or a regulated platform's record (e.g. a regulated allocation platform's history).
5. **A track record at a regulated firm** (fund or managed account) with independent administration.

**What it's used for:** Getting hired, raising capital (→ 33.41), proving a signal service honestly (→ 33.40), or simply knowing yourself.

**How to use it:**
1. Use **one real-money account per strategy**, never closed and reopened to hide losses.
2. Connect it to Myfxbook/FX Blue from day one; make it public if you'll ever use it.
3. Keep risk per trade consistent so returns reflect skill, not leverage changes.
4. Aim for **at least 12–24 months and 100+ trades** before drawing conclusions (→ 11.24).
5. Record everything: deposits, withdrawals, fees, and the strategy rules at each date.

**Why it's good:** A verifiable record is the only currency that matters to employers, allocators and honest clients.

**Why it's bad / risks:** Selection bias: people publish the account that worked among many. Prop-firm "certificates" show demo results and a single winning period, not a full record.

**Expert notes:** Forum users have reported cases where trackers displayed demo accounts as verified (they may since have been fixed). Always ask: how many accounts did this person run, and where are the others? A track record's credibility depends on **completeness** more than on its returns.

**Related:** → 33.37 Reporting · → 16.7 Fake P&L · → 16.29 How to verify anything · → 11.9 Survivorship & selection bias

---

## 33.39 — Managing other people's money: the FCA rules

**Level:** 🟠 Advanced

**What it is:** In the UK you **cannot simply trade other people's money**, even for friends, if you do it "by way of business". Under the Financial Services and Markets Act 2000 (FSMA), carrying on a **regulated activity** without authorisation or exemption breaches the **general prohibition** (s19); that's a **criminal offence** (s23: up to 2 years' imprisonment and/or a fine), and agreements made in breach may be **unenforceable**, so investors can often reclaim money. Relevant regulated activities include **managing investments**, **advising on investments**, **arranging deals in investments**, **dealing as agent**, and **establishing or operating a collective investment scheme** (pooling money). CFDs, futures, options, shares, and units in funds are "specified investments" (physical gold bullion generally isn't).

**What it's used for:** Staying on the right side of the law when friends say "can you trade my money too?"

**How to use it:**
1. **Pooling** friends' money into your account to trade CFDs or futures and sharing profits looks like an unauthorised collective investment scheme and/or managing investments. Don't.
2. **Logging into someone else's account** and trading for a fee or profit share is likely **managing investments** by way of business.
3. **PAMM/MAM or copy-trading leadership** at a broker: the FCA treats copy trading as **portfolio management** where the follower gives no manual input; it requires authorisation (the platform's permissions don't automatically cover you, → 33.40).
4. **Unpaid help for close family** may fall outside "by way of business", but the line is fact-specific; the FCA's Perimeter Guidance (PERG 2 and PERG 8) is the reference. Get legal advice before doing anything for anyone else.
5. Legal routes: work for an authorised firm; become an **appointed representative** of an authorised principal (the principal takes regulatory responsibility; the FCA tightened oversight of AR arrangements from 2022 ⏳); apply for your own **FCA authorisation** (capital, compliance, systems, approved individuals; expensive and slow); or use a regulated allocation platform (→ 33.41).
6. **US angle** ⏳: advising others on futures for compensation generally requires CFTC registration as a Commodity Trading Advisor (CTA) via the NFA, with exemptions (e.g. having advised no more than 15 persons in the past 12 months and not holding yourself out to the public). Check current rules with a US lawyer.

**Why it's good:** The rules protect investors from losses, conflicts and fraud, which is exactly what goes wrong in informal "my friend trades gold for me" arrangements.

**Why it's bad / risks:** Informal arrangements end friendships and can lead to prosecution and repayment claims even when the trader was honest.

**Expert notes:** "Account management" offers on social media (→ 16.8) are among the most common scam formats. If you are asked to give your login to someone else, it's either illegal, a scam, or both.

**Related:** → 16.8 Account managers & "managed accounts" · → 16.21 Copy trading, PAMM & MAM risks · → 33.40 Signals & copy-trading law · → 33.41 Getting outside capital

---

## 33.40 — Selling signals, courses & leading copy-trading: the law

**Level:** 🟠 Advanced

**What it is:** The UK rules that apply when you monetise trading publicly (as of December 2026 ⏳):
- **Financial promotions (FSMA s21)**: communicating an invitation or inducement to engage in investment activity (e.g. "trade gold CFDs with my broker link", "join my signals and make 20% a month") is restricted unless you're authorised or the promotion is **approved** by an authorised firm or exempt. Breach is a criminal offence (up to 2 years). The FCA's **FG24/1** (March 2024) guidance on social-media promotions makes clear this applies to **finfluencers**, including affiliate posts.
- **Advice**: the FCA has said providing trading signals **can amount to regulated advice** (reported by CISI); whether a given service is "advising on investments" depends on how personalised and specific it is.
- **Copy trading / auto-trading** on your signals: the FCA treats copy trading without manual input by the follower as **portfolio management**, requiring authorisation where MiFID instruments are involved (FCA "Copy trading" page).
- **Enforcement**: in 2024 the FCA charged nine people, including seven social-media influencers, over promoting an unauthorised forex trading scheme; the seven influencers pleaded guilty to issuing unauthorised financial promotions and were sentenced. In June 2025 the FCA led an international crackdown with further finfluencer charges (FCA press releases).
- **Courses/education** that teach general concepts without recommending specific trades or promoting regulated products are generally lower-risk, but consumer-protection and advertising rules (ASA/CAP) still apply to earnings claims.

**What it's used for:** Avoiding a criminal record while building an honest trading business or audience.

**How to use it:**
1. Don't promote brokers, prop firms that sell CFD exposure, or "investment opportunities" for affiliate fees unless the promotion is approved by an authorised firm.
2. Don't publish income claims you can't evidence; never show demo or prop results as real-money profits (→ 16.7).
3. If you want to sell signals or lead copy-trading, take regulatory legal advice first; the realistic routes are via an authorised firm or your own authorisation.
4. Educational content: keep it general, include risk warnings, avoid "buy XAU/USD now at 4,500" calls to paid members unless the regulatory position is clear.

**Why it's good:** Clear rules protect your audience and your reputation.

**Why it's bad / risks:** Many popular gold "signal" businesses operate in breach; following their model is how people get prosecuted.

**Expert notes:** If a strategy really works, selling it to thousands of buyers reduces its edge and exposes you legally (→ 22.12). Most profitable signal businesses earn from subscriptions and affiliate commissions, not trading.

**Related:** → 16.6 "Gold signals" groups · → 22.12 Signal sellers · → 19.33 Regulation · → 33.39 Managing other people's money

---

## 33.41 — Getting outside capital the legal way

**Level:** 🔴 Expert

**What it is:** Ways a skilled trader can trade more capital than their own savings, legally:
1. **Get hired** by a trading firm, bank or fund (→ 33.30).
2. **Retail prop payouts** (contractual, simulated; → 33.2): legal, but you're a contractor paid from the firm's revenue.
3. **Regulated capital-allocation platforms**: e.g. Darwinex's **DarwinIA** monthly allocations to strategies ("DARWINs") rated on their track record; third-party reviews describe a subscription product (Darwinex Zero) with a performance fee on allocated capital. Regulatory status differs between Darwinex entities, so check the current entity and terms on the FCA Register yourself ⏳.
4. **Emerging-manager routes**: join a fund platform as a manager under an authorised host ("fund hosting"), or become an appointed representative (→ 33.39).
5. **Your own authorised business**: FCA authorisation (or US CTA/CPO registration with the NFA) once you have a long verified record and serious capital to fund compliance.

**What it's used for:** Scaling a proven edge without breaking the law.

**How to use it:**
1. Build a complete, verified record first (→ 33.38): allocators look at drawdown control, consistency, capacity and process, not just return.
2. Prepare a one-page **strategy summary**: market (gold futures/CFDs), style, holding period, risk limits, max drawdown, capacity (how much money it can trade before slippage kills it), correlation to gold buy-and-hold.
3. Know what allocators fear: hidden leverage, martingale/grid behaviour (→ 10.30), short records, strategy drift.

**Why it's good:** Proper capital is real, regulated and scalable.

**Why it's bad / risks:** Each route has gatekeepers, costs and long timelines. Allocation platforms can change their rules or pull capital quickly.

**Expert notes:** Capacity matters more than people think: a gold scalping strategy that works on 1 lot may fail at 50 lots because of slippage (→ 8.21). Allocators test this.

**Related:** → 33.38 Track record · → 33.39 FCA rules · → 33.29 Real prop firms

---

## 33.42 — Mental health, burnout & sustainability

**Level:** 🟢 Zero

**What it is:** The human side of trading as a business: long screen hours, isolation (most independent traders work alone), money anxiety, poor sleep around US data at 1:30 pm and FOMC at 7 pm UK, and for prop traders a repeated **buy-challenge → fail → buy-again** loop that can work like a gambling habit.

**What it's used for:** Keeping yourself healthy enough to make good decisions, and spotting when trading has become harmful.

**How to use it:**
1. **Hours cap**: define trading hours (e.g. London open to NY lunch) and stop outside them. Gold trades almost 24 hours; you don't have to.
2. **Sleep and exercise** first; skip sessions when tired or ill (→ 13.24).
3. **Social contact**: a trading peer group, mentor, or accountability partner who sees your real numbers.
4. **Money boundaries**: trading money separate from bills; no borrowing; no challenge purchases on credit.
5. **Warning signs** (→ 13.29): chasing losses with resets, hiding fees or losses from family, trading to escape bad feelings, thinking about trading all the time, borrowing.
6. **Get help early**: National Gambling Helpline (GamCare) **0808 8020 133**, Samaritans **116 123**, your GP / NHS gambling services, StepChange for debt (→ 13.30). Remember GAMSTOP does not cover trading platforms or prop firms; ask firms to close your account and use bank blocks where possible.
7. **Planned breaks**: one week off after every quarter, and immediately after a rule breach or major loss.

**Why it's good:** Health is the foundation of discipline. Tired, anxious traders break rules.

**Why it's bad / risks:** Trading culture often glorifies grind and "never give up", which keeps people stuck in harmful loops.

**Expert notes:** Professional desks use risk managers, enforced limits and colleagues as circuit breakers. As an independent trader you must build these yourself: written kill-switch rules (→ 20.25) and someone you trust who can say "stop".

**Related:** → 13.24 Stress, sleep & physical state · → 13.28 When to stop · → 13.29 Gambling harm warning signs · → 13.30 UK support

---

## 33.43 — The gold trader's business plan & annual review

**Level:** 🟡 Intermediate

**What it is:** A one-to-two-page business plan, reviewed yearly, pulling the whole section together.

**What it's used for:** Running trading as a business with clear rules for continuing, scaling or stopping.

**How to use it (template):**
1. **Mission & route**: own-capital (spread bet/CFD/futures), prop payouts, or career path; why this route.
2. **Edge statement**: one sentence plus evidence level (A–D) and test results (→ 11, 22.1).
3. **Markets & hours**: e.g. XAU/USD and MGC, London–NY overlap, no trades 15 min around tier-1 US data unless the strategy is designed for it.
4. **Risk rules**: risk per trade, daily/weekly/monthly stops, max drawdown kill switch (→ 12.35, 20.25); prop-specific limits (→ 33.16).
5. **Capital plan**: pots, runway, withdrawal policy (→ 33.34).
6. **Budget**: tools, data, challenge fees with an annual cap (→ 33.27, 33.35).
7. **Legal & tax**: structure (→ 33.33), Self Assessment/MTD status, records (→ 33.32, 20.27); no managing others' money or selling signals without permissions (→ 33.39, 33.40).
8. **Reporting**: monthly report (→ 33.37), verified tracker (→ 33.38).
9. **Health rules**: hours cap, breaks, warning signs (→ 33.42).
10. **Annual review decision** (mechanical):
   - **Scale up** (e.g. +25% risk capital) only if: 12 months positive after all costs, max drawdown within plan, ≥ 100 trades, results beat buy-and-hold gold on a risk-adjusted basis.
   - **Continue unchanged** if positive but below those thresholds.
   - **Shrink or pause** if negative after costs for 12 months, or if the drawdown limit was hit.
   - **Stop** (or return to demo/education) if negative for 2 years, or if any health warning sign appears.

**Why it's good:** Decisions made in advance, when calm, beat decisions made in a drawdown.

**Why it's bad / risks:** A plan only works if you follow it; review it with someone else if you can.

**Expert notes:** Most professional trading businesses are judged on **risk-adjusted, after-cost results over years**, with written mandates and limits. Holding yourself to the same standard is the single biggest step from "retail punter" to "professional", whether or not you ever take a challenge.

**Related:** → 13.26 Trading as a business · → 20.17 Quarterly strategy health check · → 12.35 A complete risk plan template · → 22 Edges & realistic expectations
