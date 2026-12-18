# 02 — Can we raise money quickly and legally by selling what we built here? (UK)

*Research note, 18 Dec 2026. Not legal, tax or financial advice. Prices and fees change often; each one below is
linked to its source, and anything I could not confirm is marked **[unverified]**. Timelines and audience sizes
marked **[estimate]** are my own reasoning from the cited conversion rates, not measured data.*

---

## 0. The short answer

- **Yes, legally, but not quickly.** Digital products have almost no cost to make, but they only sell to people who
  already follow you. With **no audience**, the usual time to the first £1,000 is months, and many first products sell
  close to nothing. A steady **£5,000 a month** usually means thousands of engaged followers or email subscribers and
  roughly a year or more of publishing **[estimate]**.
- **The bot cannot honestly be sold as a money-maker.** Our own research says *"Verdict: NO EDGE. Do not trade the bot
  with real money"* (`meme coin internals/research/FINDINGS.md`, 12 Dec 2026). Selling it with any suggestion that it
  makes a profit would be a misleading ad and could also break the FCA rules on promoting crypto.
- **The most saleable and defensible asset is the honest testing work:** more than 100 strategies tested,
  **0 reliable trading edges** (`gold-research/FINDINGS_GOLD.md`). There is a real paying market for evidence-based
  trading research (examples in §2). The angle that sells is "here's how to test, and the evidence". "Nothing works"
  on its own is a hard thing to sell.
- **For someone with no audience, selling a service to local trades businesses is likely faster to first money**
  (§5). Digital products are a slower parallel bet that grows over time.

### What exists in the repo (skimmed)
| Asset | Size | Honest selling point | Problem |
|---|---|---|---|
| `gold-vault/` | 35 sections, ~1,455 `##` topics | Encyclopaedic gold and trading reference, UK tax/law, scams, ICT/SMC evidence review | Reference material isn't a transformation. People pay for outcomes, not encyclopaedias |
| `meme-coin-vault/` | ~38 files, ~563 `##` topics | Rug detection, wallet safety, scams, UK tax | Crypto promotion rules (§3.6). Defence and safety content is fine; "how to find 100x coins" is risky |
| `gold-research/FINDINGS_GOLD.md` + scripts | 11 test batteries | Strict out-of-sample method; 0 of 30, 0 of 276, 0 of 24 and so on; exposes ICT and zone-recovery myths | The finding "investing beats trading" is valuable but competes with free content |
| `meme coin internals/app` | Working pump.fun bot with paper mode | Good engineering, honest README | **No edge** on our own data; competes with Trojan/BONKbot/Photon at about 0.25–1% per trade ([comparison](https://solanatools-io.pages.dev/blog/solana-trading-bot-fees-compared), [madeonsol](https://madeonsol.com/blog/bonkbot-vs-trojan)) |

Together the two vaults hold about 1 million words. That's a lot of raw material for content marketing, which is
probably their best use.

---

## 1. Product options

Fees are the platform's cut. Card processing (about 2.9% + 30c on Stripe-type processors) usually comes on top
unless stated otherwise.

### 1a. Paid ebook / course (Gumroad, Payhip, Teachable, Podia)
| Platform | Fees (as reported) | Notes |
|---|---|---|
| Gumroad | 10% + $0.50 per direct sale; 30% on sales through its Discover marketplace. Merchant of record since 1 Jan 2025, so it handles VAT/sales tax | Sources disagree on whether card processing is included **[check gumroad.com/pricing]** ([checkoutpage](https://checkoutpage.com/blog/gumroad-fees), [dodopayments](https://dodopayments.com/blogs/gumroad-fees-explained)) |
| Payhip | Free plan 5%; Plus $29/mo at 2%; Pro $99/mo at 0%; plus PayPal/Stripe fees | Collects and remits **EU and UK digital VAT** for you ([Payhip help](https://help.payhip.com/article/102-what-are-the-fees), [Payhip VAT](https://payhip.com/eu-vat)) |
| Teachable | Starter about $39/mo at 7.5%; Builder about $89 and Growth about $189 at 0%; free tier status disputed | ([schoolmaker](https://schoolmaker.com/blog/teachable-pricing), [ecommerce-platforms](https://ecommerce-platforms.com/compare/teachable-pricing-plans)) **[unverified exact 2026 prices]** |
| Podia | Mover at 5%; Shaker and Earthquaker at 0%; prices about $33–49 / $84–99 / $150–179 a month depending on source | ([sellfy](https://sellfy.com/blog/podia-pricing/), [dupple](https://dupple.com/learn/podia-pricing)) **[unverified]** |

- **Realistic prices:** a £15–£49 ebook or report; a £99–£299 course. One dataset puts the median course price at
  $110 and the mean at $416 ([aggregator, unverified](https://course-creator-earnings.pages.dev/)).
- **What comparable products charge:** Robot Wealth "Trade Like a Quant" bootcamp **$447 one-off**
  ([robotwealth](https://robotwealth.com/bootcamp)). Rob Carver's *Systematic Trading* is a normal-priced book from
  Harriman House and is used as a university text ([Harriman House](https://harriman-house.com/authors/robert-carver/the-art-and-science-of-trading/9781804094792)).
- **Effort:** we already have the raw material. Turning it into a tight, outcome-focused product is about 1–3 weeks
  **[estimate]**.
- **Time to first sale:** days if there is an audience. With none, it may never happen without marketing.
- **How sales happen:** an email list or social following, then a launch. Gumroad's Discover marketplace adds little
  and takes 30%.
- **Refunds:** creator and platform blogs (biased sources) put mid-price course refunds at about 5–10%, under-$100
  products at about 8–15%, and "make money" niches higher ([learningrevolution](https://www.learningrevolution.net/creator-tools/refund-rate-cost-calculator/)).
  Card schemes may act if chargebacks go above roughly 0.65–1% **[commonly cited, unverified]**
  ([fungies](https://fungies.io/digital-product-refunds-2026-guide)).

### 1b. Paid community (Skool, Discord, Whop)
| Platform | Fees |
|---|---|
| Skool | Hobby $9/mo + **10% + 30c**; Pro $99/mo + 2.9% + 30c (3.9% on single charges of $900 or more). Pro is cheaper once revenue passes about $1,200–1,500/mo ([learningrevolution](https://www.learningrevolution.net/skool-pricing/), [uscreen](https://www.uscreen.tv/blog/skool-pricing/)) **[check skool.com/pricing]** |
| Discord server subscriptions | Creator keeps **90%**, and Discord's 10% includes processing. Launch was US-only; **UK availability unverified** ([Discord](https://discord.com/blog/server-and-creator-subscriptions), [Shacknews](https://shacknews.com/article/133327/discord-server-subscription-revenue)) |
| Whop | 2.7% + 30c processing. A 3% fee on Discord/Telegram/TradingView-gated sales was charged in 2025 and reportedly removed in 2026. 30% Discover fee removed May 2025 ([checkoutpage](https://checkoutpage.com/blog/whop-fees), [dodopayments](https://dodopayments.com/blogs/whop-fees-explained)) **[unverified current]** |

- **Comparable prices:** Quantified Strategies runs a Skool group at **$99/year** promising "a new backtested trading
  strategy every trading day" ([search summary](https://www.skool.com/rulebasedtrading)). Most trading communities
  charge £20–£100 a month.
- **Effort:** high and never-ending. A community needs daily presence, or members leave.
- **Risks:** a "trading community" easily slides into **signals**, which is regulated territory (§3.3). Whop is full of
  signal groups. Refunds and complaints are frequent in this niche.

### 1c. Subscription research newsletter (Substack / Beehiiv)
- **Fees:** Substack takes 10% of paid revenue plus Stripe (about 2.9% + 30c) plus a 0.7% recurring-billing fee.
  Beehiiv takes 0% but you need a paid plan to sell subscriptions (Scale/Lite from about $49–59/mo at 1,000 subscribers)
  ([Substack](https://substack.com/substack-vs-beehiiv), [beehiiv](https://www.beehiiv.com/blog/how-much-does-substack-cost),
  [emailsoftwareinsights](https://www.emailsoftwareinsights.com/compare/beehiiv-vs-substack/)). Substack has a built-in
  discovery network; Beehiiv doesn't.
- **Comparable prices:** Quantified Strategies Substack **$149/month or $290–$390/year**
  ([their post](https://quantifiedstrategies.substack.com/p/lock-in-your-current-rate-before)); Quantpedia
  Premium **$599/year** ([quantpedia](https://quantpedia.com/pricing)).
- **The sobering data point:** Quantitativo ("Quant Trading Rules", started May 2024) shows about **11k free
  subscribers but only "10+ / tens" of paid ones** ([stockmarketwatch](https://stockmarketwatch.com/finance-newsletters/quantitativo),
  [reletter](https://reletter.com/publications/quantitativo)). Good quant content gets readers much more easily than
  it gets payers.
- **Free-to-paid conversion:** commonly quoted at about 2–4% on Substack (same source as above; not audited).
- **Effort:** weekly writing indefinitely. Our research scripts can produce a genuinely new test every week, which
  is a real advantage.
- **Refunds:** low, because people cancel instead of asking for refunds. Churn is the real problem.

### 1d. Backtesting / strategy-testing tool (SaaS)
- **Comparable products:** Quantpedia Pro, Build Alpha, StrategyQuant X, and TradingView's built-in tester
  (prices for Build Alpha and StrategyQuant **not confirmed** in this research).
- **Reality:** our scripts are research code, not a product. A usable SaaS needs data licensing (redistributing
  market data usually needs a licence), a user interface, hosting and support. That's **months of build** and
  **data costs before the first sale** **[estimate]**. It's the slowest route to money, but has the best long-term
  margins if it ever reaches product–market fit.
- **Regulation:** tools are usually "too remote" from investing to count as financial promotions, *unless* they're
  sold as near-certain to make money (PERG 8.4, §3.2).

### 1e. TradingView invite-only scripts
- **Rules:** only **Premium** (or higher) TradingView accounts can publish invite-only scripts; vendors grant access
  per user; public invite-only scripts are the only scripts you may charge for. There are strict vendor rules
  against misleading claims ([TradingView Vendor Requirements](https://www.tradingview.com/support/solutions/43000549951-vendor-requirements/)).
  A 2026 change reportedly introduced **seat limits** (100 seats per Premium plan) **[unverified]**
  ([Finance Magnates](https://www.financemagnates.com/forex/tradingview-reverses-marketplace-exclusivity-for-paid-indicators-introduces-seat-pricing/)).
- **Comparable prices:** LuxAlgo Premium about $40–68/month, with a 30-day money-back guarantee
  ([LuxAlgo](https://luxalgo.com/pricing), [pineify](https://pineify.app/is-luxalgo-worth-it)) **[exact price unverified]**.
- **The honesty problem:** our tests found no indicator-based edge. An honest "risk/regime filter" or "backtest
  helper" indicator could be sold, but the market rewards signal-style indicators. The ASA upheld complaints
  against **ChartPrime** (14 Oct 2026) over ads for buy/sell signals and "AI-powered backtesting" because they had no
  risk warning and said "who said trading was hard?" (CAP 3.1, 14.1, 14.4)
  ([ASA ruling](https://www.asa.org.uk/rulings/chart-prime-trading-llc-a26-1345625-chart-prime-trading-llc.html)).

### 1f. Selling the meme-coin bot
- **Our own verdict is no edge.** Buying fresh graduates lost about 50–75% per trade, and a first-minute entry lost
  −17.4% per trade with a 15% win rate (FINDINGS.md).
- **Competition:** free-to-use Telegram/web bots (Trojan, BONKbot, Photon) earn about 0.25–1% per trade and are
  faster ([comparison](https://solanatools-io.pages.dev/blog/solana-trading-bot-comparison-2026)).
- **Legal:** selling it as a profit tool is a misleading claim (ASA), and possibly an inducement to deal in
  cryptoassets (§3.6). Running it for customers, or letting them copy its trades, edges into managing investments
  (§3.4).
- **What would be honest:** an open-source "paper-trading research kit" or a "rug-filter" educational tool, priced as
  software (£20–£50 one-off) and sold to developers. This is a small, niche market **[estimate]**.
  **Recommendation: don't make this a revenue line.** At most, use it as content ("we built a sniper bot and
  here's the data on why it loses").

---

## 2. The honest-trading-education angle ("we tested 100+ strategies; here's what doesn't work")

**Is there demand? Yes, but it's a smaller, more sceptical, higher-value audience.**
- Evidence that people pay for evidence-based trading research: Quantified Strategies (Substack $290–390/yr,
  $1,990 "Platinum" tier reported, $99/yr Skool), Quantpedia ($449–$1,199 terms), Robot Wealth ($447 bootcamp plus a
  pro membership), and Rob Carver / Andreas Clenow books, which reviewers praise specifically for separating
  "internet hype from the brutal reality" ([Harriman House](https://harriman-house.com/authors/robert-carver/the-art-and-science-of-trading/9781804094792)).
- **What these winners sell is process plus continuous new research**, not a negative verdict. "Nothing works, buy
  an index fund" is true but free elsewhere (Ben Felix, Monevator and similar sources; not searched in detail here).
- **How to make it saleable:**
  1. *"Myth-busting with receipts"*: ICT, Silver Bullet, zone recovery and London breakout tested with real costs and
     out-of-sample data. This is content that spreads, because the ICT crowd is huge and argumentative. Use it as the
     **free top of funnel**.
  2. *Paid product = the method*, not the verdict: "How to test any strategy before you risk money", with our scripts,
     a checklist (closed bars, next-bar fills, costs, three periods, fresh data, small-setting changes) and worked
     examples.
  3. *Paid subscription = a new honest test each week*: subscribers vote on a strategy and we publish the full result.
     This is exactly what our research pipeline already does.
- **Downside:** the biggest market wants hope and shortcuts, and honest content converts worse to sales than hype.
  Free-to-paid conversion for quant content can be well below 1% (the Quantitativo example).

---

## 3. UK law and FCA rules (the parts that can actually hurt)

### 3.1 Financial promotions (s21 FSMA)
- It's an offence for an unauthorised person, **in the course of business**, to communicate an invitation or
  inducement to engage in investment activity unless it's approved by an authorised firm or exempt. The penalty is up
  to **2 years in prison and/or a fine** ([FCA press release](https://www.fca.org.uk/news/press-releases/first-court-appearance-three-finfluencers-charged-fca-led-global-crackdown-illegal-promotions)).
- **This is enforced:** seven influencers were sentenced at Southwark Crown Court over an unauthorised FX scheme; a
  Geordie Shore star was sentenced; there were also cautions and an international "week of action" in April 2026 that
  found 1,267 illegal ads ([FCA](https://www.fca.org.uk/news/press-releases/influencers-fined-issuing-unauthorised-financial-promotions),
  [FCA](https://www.fca.org.uk/news/press-releases/geordie-shore-star-illegal-finfluencer-sentenced-promoting-high-risk-investments-social-media),
  [Lewis Silkin](https://www.lewissilkin.com/insights/2026/05/01/fca-participates-in-global-action-to-stop-illegal-finfluencers-102mrj7)).
- **Rule of thumb for us:** education about *how* markets work is fine. Telling people to buy a **specific**
  product (a named ETF/ETC, broker, prop firm, exchange, token or bot), especially with an affiliate link, is where it
  becomes a promotion. **Have no affiliate links to brokers, prop firms, crypto exchanges or bots.**

### 3.2 When does a trading course count as a promotion? (PERG 8.4)
- FCA guidance: trading methods, training courses and software tools "will in many cases be **too remote** from any
  eventual investment dealing" to be inducements, **but** if they're "sold on the basis that they are almost certain
  to produce profits" from the buyer's trading, the promotions **are capable of being inducements**
  ([PERG 8 text via search](https://api-handbook.fca.org.uk/files/sourcebook/PERG.pdf); the numbering was 8.4.23–24 in
  older versions, **[check the live Handbook]**).
- **So honest education is protected. Profit claims take that protection away.**

### 3.3 Education vs regulated advice vs signals
- **Advising on investments (RAO art 53)** means advice about a **particular** investment given to someone as an
  investor. Generic advice ("diversified portfolios have historically…") is outside art 53, though it may still be a
  promotion ([PERG 8.26](https://handbook.fca.org.uk/handbook/PERG/8/26.html)).
- **The periodical exclusion (art 54)** covers newspapers, journals and regularly updated news services, but it's
  lost if the publication's **principal purpose** is to give advice or lead people into transactions
  ([PERG 7.4](https://www.Handbook.fca.org.uk/handbook/PERG/7/4.html)). A paid "signals" channel ("buy XAUUSD now,
  SL/TP…") almost certainly doesn't qualify. **Don't sell signals.**
- **Applied to our Golden Butterfly finding:** publishing the research result (a diversified mix historically did
  X) is fine. Telling paying readers to buy specific named funds is where advice and promotion risk sits. Keep it
  generic, or get an FCA-authorised firm to approve it **[compliance cost not researched]**.

### 3.4 Copy trading = portfolio management
- The FCA treats copy or mirror trading **with no manual input from the client** as **portfolio management**, which
  needs authorisation, suitability checks and reporting. It is not portfolio management if the client must confirm
  each trade, but it may then be advice or receiving and transmitting orders instead
  ([FCA copy trading page, updated 27 Jul 2026](https://www.fca.org.uk/firms/copy-trading)).
- So: **no "copy my bot" or "auto-trade our strategy" service.** Selling software that the customer runs on their own
  account with their own settings is a different and much lower-risk thing.

### 3.5 Finfluencer guidance FG24/1 (March 2024)
- The rules apply to every channel, including memes. An unauthorised person's promotions break s21 unless approved.
  Influencers should consider whether they're the right person to promote a product, and firms are responsible for
  their affiliates ([FG24/1](https://www.fca.org.uk/publications/finalised-guidance/fg24-1-finalised-guidance-financial-promotions-social-media),
  [CMS](https://cms.law/en/int/legal-updates/fca-publishes-finalised-guidance-on-financial-promotions-on-social-media)).

### 3.6 Crypto-specific (matters for the meme-coin vault and the bot)
- Since **8 Oct 2023**, qualifying cryptoasset promotions to UK consumers must come through an authorised firm, an
  FCA-registered crypto business, or be approved by an authorised firm, and they carry risk warnings and a cooling-off
  period ([PS23/6](https://www.fca.org.uk/publications/policy-statements/ps23-6-financial-promotion-rules-cryptoassets),
  [FG23/3](https://www.fca.org.uk/publications/fg23-3-finalised-non-handbook-guidance-cryptoasset-financial-promotions)).
- **Safe:** "how to spot a rug", wallet safety, UK crypto tax. **Risky:** "how to find the next 100x", coin calls,
  referral links to exchanges or bots.

### 3.7 ASA / CAP Code (applies to all our ads and sales pages)
- **CAP News, 9 Apr 2026, "Money making courses – stick to the facts":** income and profit claims need robust
  evidence that results are **typical**; testimonials mustn't suggest exceptional results are normal; **disclaimers
  don't fix misleading headlines**; no fake deadlines; nothing called "free" that isn't
  ([ASA](https://www.asa.org.uk/news/money-making-courses-stick-to-the-facts.html)).
- **Recent rulings upheld against trading-education ads:** ChartPrime and Finelo/"Brianna Trades" (both 14 Oct 2026:
  no risk warning, "anyone can profit", AI does the hard part, and Finelo implied real investing when it only offered
  education and simulation) ([ChartPrime](https://www.asa.org.uk/rulings/chart-prime-trading-llc-a26-1345625-chart-prime-trading-llc.html),
  [Finelo](https://www.asa.org.uk/rulings/finelo-ltd-a26-1345627-finelo-ltd.html)). Older cases: Learn to Trade (a
  "£3.5m over 15 years" claim) and Trendsignal ("£3,198 profit in first 2 weeks")
  ([ASA](https://www.asa.org.uk/rulings/learn-to-trade-ltd-a16-365680.html),
  [ASA](https://www.asa.org.uk/rulings/trendsignal-ltd-a18-455260.html)).

### 3.8 Ad platforms and payment processors
- **Meta (UK):** advertisers promoting investment products, **including educational content**, must be
  FCA-authorised and verified ([Meta policy](https://transparency.meta.com/policies/ad-standards/restricted-goods-services/financial-services/),
  [Instagram help](https://help.instagram.com/1277459436206293)). Google has a similar UK verification
  ([Google](https://support.google.com/adspolicy/answer/10770884)). **In practice, paid ads for a trading course are
  likely to be blocked for us. Growth has to come from organic content.**
- **Stripe** prohibits "get rich quick" schemes and restricts many financial services
  ([Stripe](https://stripe.com/legal/restricted-businesses)). Hype-style marketing can get a seller's account frozen.

### 3.9 Consumer rights for digital content
- Consumer Contracts Regulations: there's a 14-day cancellation right, **lost for digital content only if the buyer
  expressly consents to immediate supply and acknowledges losing the right**, so put a tick-box at checkout. Without
  it, the buyer can cancel within 14 days even after downloading ([Which?](https://www.which.co.uk/consumer-rights/regulation/consumer-contracts-regulations-ajWHC8m21cAk)).
- Consumer Rights Act 2015: digital content must be of satisfactory quality, fit for purpose and **as described**,
  with repair, replacement or refund remedies (s42–45) ([legislation.gov.uk](https://www.legislation.gov.uk/ukpga/2015/15/section/45)).
  A course that doesn't deliver what the sales page promised can be refunded by law, whatever "no refunds" policy you
  write. (Quantified Strategies' "no refunds under any circumstances" wording would not override UK statutory rights
  for UK consumers.)

### 3.10 VAT and income tax
- **UK VAT:** registration threshold **£90,000** taxable turnover ([Stripe guide](https://stripe.com/resources/more/uk-vat-on-digital-products)).
- **EU consumers:** UK sellers get **no €10,000 threshold**, so EU VAT is due from the first B2C digital sale, via
  non-Union OSS or registration in each country ([Stripe](https://stripe.com/resources/more/uk-vat-on-digital-products),
  [gov.uk](https://www.gov.uk/government/publications/vat-changes-to-the-supply-of-digital-services-2019/vat-changes-to-the-supply-of-digital-services-2019)).
  **Fix: sell through a merchant of record** (Gumroad, Lemon Squeezy, Paddle) or Payhip (EU and UK VAT handled).
- **Income tax:** the first £1,000 of trading income is covered by the trading allowance; above that, register as
  self-employed for Self Assessment **[standard HMRC rule, not re-checked here]**.

### 3.11 Never claim, never do
1. Any income or profit figure ("make £X/month", "73% win rate", "turn £500 into…"), including bought testimonials.
2. "Proven", "guaranteed", "risk-free", "easy", "anyone can", "AI does it for you".
3. Backtest results shown as live results, or without costs, out-of-sample results and a "past performance" warning.
4. Specific buy/sell calls, signals, coin calls, or "what I'm buying".
5. Copy trading, managing other people's accounts or wallets, or holding customer money or keys.
6. Affiliate links to brokers, prop firms, crypto exchanges or trading bots.
7. Fake scarcity ("only 3 spots left") or fake countdown timers.
8. Selling the bot, or any indicator, as profitable.

---

## 4. Fastest realistic path to £1,000, then £5,000 a month

**Maths (all [estimate], from cited conversion rates):**
- Warm email list to paid launch: **3–10%** in creator case studies (5.1% of 2,300; 3.2% of 9,500; 6.4% of 750);
  cold ads convert at 0.5–2% ([earnifyhub, vendor blog](https://www.earnifyhub.com/blog/newsletter-courses-that-sell)).
  These are probably optimistic, so plan on 1–3%.
- **£1,000** = about 20 sales of a £49 product, which needs about **700–2,000 engaged followers or subscribers** at
  1–3%. Alternatively, about 10 sales at £99.
- **£5,000/month recurring** = about 250 members at £20/month, which needs **6,000–12,500 free subscribers** at 2–4%
  free-to-paid. That's after churn, so it needs constant new sign-ups.

**Fastest legitimate sequence (no audience, no paid ads available):**
1. **Week 1:** cut the research into 10–20 short, sourced myth-busting posts (ICT Silver Bullet: 0 of 21 pass; zone
   recovery's +41% that turns into −37% when you move the zone by $2; and so on) for X, Reddit (r/Daytrading,
   r/algotrading, r/UKPersonalFinance, following each subreddit's self-promotion rules), YouTube Shorts and TikTok.
   Each post links to a **free** lead magnet ("The 7-step backtest checklist") that collects emails.
2. **Weeks 1–2:** publish a **£29–£49 "Honest Backtest Report"** (the full gold findings plus method plus scripts) on
   Payhip or Gumroad. Being on sale from day 1 lets us see whether anyone will pay.
3. **Months 1–3:** keep posting at least daily. Add a weekly free newsletter ("one strategy tested honestly per
   week"). Open a paid tier only once there are about 1,000 free subscribers.
4. **Months 3–12+:** build the £99–£199 "test any strategy" course from what readers actually ask about.

**Typical timelines [estimate]:** first sale in 2–8 weeks if posts get traction; **first £1,000 cumulative in about
1–6 months**; **£5,000/month in about 12–24+ months**, and most never get there. For context, surveys find most
creators earn little: 67% earn under $10k a year ([TheWrap/CreatorIQ 2026](https://thewrap.com/media-platforms/tv/creators-annual-salary-2026-study)),
and only 11% earn six figures ([CreatorIQ](https://www.creatoriq.com/blog/creator-compensation-report-hbbip)).

**Why most of these products fail:**
1. No audience, so no sales. Building the product is the easy 10%.
2. Paid ads are blocked or uneconomic for financial education in the UK (Meta/Google verification).
3. The niche is flooded with free content and hype sellers. Honest content converts worse to sales.
4. It sells information, not a transformation. Reference vaults don't sell; outcomes do.
5. Churn: members leave once the novelty wears off or when they lose money trading.
6. Regulatory and ASA traps lead to frozen payment accounts and takedowns.
7. The creator stops posting after 4–8 weeks of no traction.

---

## 5. Compared with selling services to trades businesses (no audience)

| | Digital trading products | Services to trades (plumbers, electricians and so on) |
|---|---|---|
| Audience needed | Yes: hundreds to thousands before reliable sales | **No.** Cold calls, walk-ins, Google Maps lists, Facebook groups |
| Sales per £1,000 | About 10–35 small purchases from strangers | **1–3 clients** **[estimate; see the other researcher's file for prices]** |
| Time to first money | Weeks to months, uncertain | **Days to a few weeks** is plausible with direct outreach **[estimate]** |
| Regulatory risk | **High** (FSMA s21, crypto regime, ASA, Meta/Stripe) | Low (ordinary consumer and business law) |
| Scales without your time | Yes, once there's an audience | Less so (service delivery), unless productised |
| Fits what's already built | Yes (1M words of content) | No (starting from scratch) |

**Verdict: for someone with no audience who needs money now, selling services directly to local trades
businesses is very likely faster to the first £1,000.** You need one "yes" rather than hundreds of strangers, and
there are no FCA or ASA traps. The trading material is better used as a **slow-building parallel asset**: an hour or
so a day of posting the honest research, a cheap report on sale from week 1, and a newsletter, which may become
meaningful in 6–18 months. **Don't sell the bot, signals, copy trading, or anything with profit claims.**

---

## Sources (main)
FCA: [FG24/1](https://www.fca.org.uk/publications/finalised-guidance/fg24-1-finalised-guidance-financial-promotions-social-media) ·
[copy trading](https://www.fca.org.uk/firms/copy-trading) · [PS23/6 crypto](https://www.fca.org.uk/publications/policy-statements/ps23-6-financial-promotion-rules-cryptoassets) ·
[PERG 8.26](https://handbook.fca.org.uk/handbook/PERG/8/26.html) · [PERG 7.4](https://www.Handbook.fca.org.uk/handbook/PERG/7/4.html) ·
[PERG full PDF](https://api-handbook.fca.org.uk/files/sourcebook/PERG.pdf) ·
[finfluencer sentencing](https://www.fca.org.uk/news/press-releases/influencers-fined-issuing-unauthorised-financial-promotions) ·
[finfluencers charged](https://www.fca.org.uk/news/press-releases/first-court-appearance-three-finfluencers-charged-fca-led-global-crackdown-illegal-promotions).
ASA: [money-making courses guidance](https://www.asa.org.uk/news/money-making-courses-stick-to-the-facts.html) ·
[ChartPrime](https://www.asa.org.uk/rulings/chart-prime-trading-llc-a26-1345625-chart-prime-trading-llc.html) ·
[Finelo](https://www.asa.org.uk/rulings/finelo-ltd-a26-1345627-finelo-ltd.html) ·
[Learn to Trade](https://www.asa.org.uk/rulings/learn-to-trade-ltd-a16-365680.html) ·
[Trendsignal](https://www.asa.org.uk/rulings/trendsignal-ltd-a18-455260.html).
Consumer/VAT: [CRA s45](https://www.legislation.gov.uk/ukpga/2015/15/section/45) ·
[Which? CCRs](https://www.which.co.uk/consumer-rights/regulation/consumer-contracts-regulations-ajWHC8m21cAk) ·
[Stripe UK VAT digital](https://stripe.com/resources/more/uk-vat-on-digital-products) ·
[gov.uk digital services VAT](https://www.gov.uk/government/publications/vat-changes-to-the-supply-of-digital-services-2019/vat-changes-to-the-supply-of-digital-services-2019).
Platforms: see the links in §1. Many fee sources are third-party or competitor blogs, so **check each platform's own
pricing page before choosing.**
