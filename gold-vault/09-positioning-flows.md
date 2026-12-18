# 09 — Positioning & Flow Data

> Who is long, who is short, and where the physical metal is moving. This section explains every major positioning and flow dataset a gold trader meets: the CFTC Commitments of Traders report, ETF holdings, central bank buying, COMEX vaults, the futures curve, EFP and lease rates, options data and implied volatility, the Shanghai and Indian premiums, Swiss trade data, retail sentiment and fund surveys. It ends with how to combine them and a release calendar.
> **Not financial advice.** Positioning data is slow, revised, and easy to over-read. Most "extreme positioning" signals fail on their own, and traders lose money fading trends because "everyone is already long". Use this data as context and risk information, not as a trigger.

**Contents**
9.1 What positioning & flow data is · 9.2 The CFTC Commitments of Traders (COT) report · 9.3 Reading the Legacy COT · 9.4 The Disaggregated COT · 9.5 Managed money in gold · 9.6 Producers, swap dealers & the Bank Participation Report · 9.7 COT release timing & the December 2026 schedule change ⏳ · 9.8 COT extremes: building a COT index · 9.9 What the evidence says about COT signals · 9.10 Futures open interest & volume · 9.11 Gold ETF holdings · 9.12 WGC monthly ETF flow reports · 9.13 Central bank purchases data · 9.14 PBoC monthly reserve reports · 9.15 COMEX inventories: registered vs eligible · 9.16 COMEX deliveries & first notice day · 9.17 The futures curve: contango, backwardation & cost of carry · 9.18 The EFP spread (COMEX vs London) · 9.19 Lease rates & gold borrowing costs · 9.20 Options open interest & put/call ratios · 9.21 Skew & risk reversals · 9.22 Gamma exposure & pinning · 9.23 Implied volatility & the GVZ · 9.24 The Shanghai premium · 9.25 India premium/discount & imports · 9.26 Swiss export data & other trade flows · 9.27 Retail sentiment (broker client positioning) · 9.28 Fund manager & analyst surveys · 9.29 Combining flow data into a dashboard · 9.30 Common mistakes with flow data · 9.31 Data release calendar ⏳

---

## 9.1 — What positioning & flow data is

**Level:** 🟢 Zero

**What it is:** *Price* tells you where gold trades. *Positioning* tells you who holds the bets that got it there (speculators, hedgers, funds, retail). *Flows* tell you where real money and real metal are moving: into or out of ETFs, central bank vaults, COMEX warehouses, China, India or Switzerland. Together they are the "plumbing" view of the gold market.

**What it's used for:**
- **Crowding risk:** if speculators are already very long, there are fewer new buyers left and more people who could be forced to sell. That makes sharp drops more likely when bad news arrives.
- **Confirming a move:** a rally backed by ETF inflows, central bank buying and a firm Shanghai premium is sturdier than one driven only by short-covering in futures.
- **Spotting stress:** blow-outs in the EFP spread or lease rates (→ 9.18, 9.19) show physical shortages that can cause violent moves.

**How to use it:**
1. Learn the handful of datasets in this section and how often each one is released (→ 9.31).
2. Each week, note: managed money net position (→ 9.5), weekly ETF flows (→ 9.11), and any unusual curve, EFP or premium readings.
3. Write one line: "Positioning is light / neutral / crowded; physical flows are supportive / neutral / weak."
4. Let that line change your **position size and stop placement**, not your direction on its own.

**Why it's good:** It explains moves that fundamentals alone can't, such as a $150 fall on no news because crowded longs were liquidated. It also helps you avoid buying at the moment everyone else already has.

**Why it's bad / risks:** Most of it is **lagged** (days to months old) and some is **revised** or estimated. Positioning can stay "extreme" for months while price keeps trending. Beginners often see "speculators are record long" and short a bull market. That is a classic way to lose money.

**Expert notes:** Professionals treat flow data as a **map of who is vulnerable**, not a forecast. The useful questions are "who is offside if price moves $200 against them, and do they have to act?" and "is the marginal buyer still buying?" In 2022–2025, central bank buying (→ 9.13) kept gold rising even while Western ETF investors were selling. That broke many older models that looked only at Western flows.

**Related:** → 9.29 Combining flow data · → 9.31 Data release calendar · → 02 How the gold market works · → 05 What moves the gold price

---

## 9.2 — The CFTC Commitments of Traders (COT) report

**Level:** 🔵 Beginner

**What it is:** The **Commitments of Traders (COT)** report is published by the US **Commodity Futures Trading Commission (CFTC)**, the US futures regulator. It breaks down the **open interest** (the total number of futures and/or options contracts still open, → 9.10) in US futures markets by type of trader. For gold, the main market is **COMEX gold futures** (contract code GC, 100 troy ounces per contract), run by CME Group. The CFTC market code commonly used for COMEX gold is 088691 (check this on the CFTC site before automating anything).

The CFTC publishes several versions:
- **Legacy report**: commercials vs non-commercials vs non-reportables (→ 9.3).
- **Disaggregated report** (since 2009, with history back to 2006): producers/merchants, swap dealers, managed money, other reportables (→ 9.4).
- **Supplemental** (index traders, agricultural markets only), and **Traders in Financial Futures** (financial contracts, not gold).
- Each comes as **futures-only** or **futures-and-options combined** (options converted to futures-equivalents using delta).

**What it's used for:** It is the only free, official, regular breakdown of who holds gold futures. It is the standard way to judge whether speculators are "crowded long" or "washed out".

**How to use it:**
1. Go to cftc.gov → Market Reports → Commitments of Traders, or use a free charting site that plots COT history.
2. Pick the **Disaggregated, futures-only** report for COMEX gold. It is the cleanest view of fund positioning.
3. Read **managed money long, short and net** (long minus short), and the change from the previous report.
4. Convert to tonnes to get a sense of scale: 1 contract = 100 oz, so 200,000 contracts = 20,000,000 oz ÷ 32,150.75 oz per tonne ≈ **622 tonnes**.

**Why it's good:** Free, official, long history, consistent categories. Large traders must report, so coverage is high.

**Why it's bad / risks:** It covers **US futures only**. It misses the London OTC market (much larger by value traded), Shanghai, ETFs and physical holdings. Data is several days old when published. Trader classification is done by the CFTC from self-reported business type, so some firms sit in surprising categories.

**Expert notes:** The **futures-and-options combined** report can move a lot around options expiries because of delta changes. Many analysts therefore prefer futures-only for trend work. The report also shows **concentration ratios** (share of open interest held by the largest 4 and 8 traders). These are useful for spotting a dominant player.

**Related:** → 9.3 Legacy COT · → 9.4 Disaggregated COT · → 9.7 Release timing · → 03 Ways to own & trade gold

---

## 9.3 — Reading the Legacy COT

**Level:** 🔵 Beginner

**What it is:** The original COT format, which splits open interest into three groups:
- **Commercials:** traders who register as using futures to **hedge** a business (miners, refiners, bullion banks, dealers). In gold these are usually **net short**.
- **Non-commercials:** large **speculators** (hedge funds, CTAs, other big traders) above the reporting threshold. Usually **net long** gold.
- **Non-reportables:** everyone below the reporting threshold, worked out as the remainder. A rough proxy for small traders.

Because every futures contract has a buyer and a seller, longs and shorts across all three groups always add up to the same total. So the commercial net position is roughly the mirror image of the speculator net position.

**What it's used for:** Long-history positioning analysis. Legacy data goes back much further than the disaggregated report, so it is used for multi-decade comparisons.

**How to use it:**
1. Find "Gold — Commodity Exchange Inc." in the legacy futures-only report.
2. Note non-commercial long, short and net, plus the change on the week.
3. Example: non-commercial long 310,000, short 75,000 → net long **235,000** contracts (≈ 731 t). Commercials might be net short about 260,000, with non-reportables making up the difference.
4. Compare the net figure with its range over the last 1–3 years (→ 9.8).

**Why it's good:** Simple and long history. The "commercials are smart money" story makes it easy to remember.

**Why it's bad / risks:** "Commercial" is a broad bucket. In gold it is dominated by **bullion banks and swap dealers** who are often market-making or hedging OTC client trades, not making a directional call. The popular idea that "commercials are always right" is **widely believed but weak** for gold. Their short position mostly grows *because* speculators buy and dealers take the other side.

**Expert notes:** Use the legacy report for history and the disaggregated report for interpretation. When commercials are "least short" in years, it usually means speculators have already sold heavily. That is the same information seen from the other side, not an independent signal.

**Related:** → 9.4 Disaggregated COT · → 9.6 Producers & swap dealers · → 9.9 Evidence on COT signals

---

## 9.4 — The Disaggregated COT

**Level:** 🟡 Intermediate

**What it is:** Since 2009 the CFTC has published a more detailed split with four reportable categories:
- **Producer/Merchant/Processor/User:** miners, refiners, fabricators and physical dealers hedging real metal. In gold this group is usually **net short** (miners hedging, refiners hedging inventory).
- **Swap Dealers:** banks that sell OTC swaps to clients and hedge the result in futures. Usually **net short** in gold, because their clients (investors, other funds) buy gold exposure OTC.
- **Managed Money:** CTAs (trend-following funds), commodity pool operators and hedge funds registered as such. The main **speculative** group. Net position swings widely.
- **Other Reportables:** large traders that fit none of the above, for example proprietary trading firms, family offices and some asset managers.

Plus **non-reportables** as before. **Spreading** (holding both long and short in different months) is reported separately for some categories.

**What it's used for:** Separating real hedgers from dealers and from fast-money speculators. Managed money is the number most gold commentators quote.

**How to use it:**
1. Use the futures-only disaggregated report for COMEX gold.
2. Track three series: **managed money net**, **managed money gross shorts** (short sellers who may have to buy back), and **swap dealer net**.
3. Example reading: managed money long 190,000, short 40,000 → net **+150,000** (≈ 467 t). Week before: net +185,000. Change: −35,000 contracts ≈ 109 t of selling.
4. Ask: was the change driven by **longs liquidating** (long count falling) or **new shorts** (short count rising)? New shorts are the more bearish sign. Long liquidation after a big run is often just profit-taking.

**Why it's good:** Better separation of motives than the legacy report. Managed money is the group whose forced buying and selling most often drives short-term swings.

**Why it's bad / risks:** Classification is imperfect. Some macro funds sit in "other reportables". Some physical players also speculate. Managed money is often **trend-following**, so its positioning mostly reflects past price moves (→ 9.9).

**Expert notes:** Watch the **gross short** count. Big managed money short positions in a strong physical-demand backdrop are the raw fuel for short squeezes. Also look at the **number of traders** in each category (the report gives it). A net long held by many traders is less fragile than the same net long held by a few huge accounts.

**Related:** → 9.5 Managed money · → 9.6 Swap dealers · → 9.8 COT index · → 10 Trading strategies

---

## 9.5 — Managed money in gold: who they are and how they behave

**Level:** 🟡 Intermediate

**What it is:** "Managed money" is mainly two types of fund:
- **CTAs / trend-followers:** systematic funds that buy when price trends up and sell when it trends down, often using moving averages or breakouts, sized by volatility.
- **Discretionary macro and commodity hedge funds:** traders betting on rates, the dollar, inflation or geopolitics.

**What it's used for:** Managed money is the most **elastic** buyer and seller in COMEX gold. Its net length can swing by hundreds of tonnes within weeks. Physical buyers like central banks or jewellers change much more slowly.

**How to use it:**
1. Plot managed money net position against the gold price. You will usually see them move together. Funds add as price rises.
2. Note where trend signals would flip. If gold is far above its 100- and 200-day moving averages, trend-followers are probably near maximum long. A break below those averages can trigger systematic selling.
3. Judge **fuel**: a low net position plus a large gross short means there is buying power if price rallies. A record-high net position means the buying is mostly done.
4. Size down when managed money is crowded **and** price is stretched far from its averages. That is when air pockets happen.

**Why it's good:** It explains a lot of short-term volatility and "no-news" moves. It helps you understand why breakouts accelerate (CTAs chase) and why breakdowns cascade (CTAs exit).

**Why it's bad / risks:** It's backward-looking. Funds can stay heavily long through a long bull trend. In 2024–2025, gold rose while managed money positioning was below earlier peaks, because other buyers (central banks, Asian investors) were doing the lifting. Shorting "crowded" funds in that environment lost money.

**Expert notes:** Professionals estimate CTA positioning directly with simple trend models instead of waiting for the COT report. Several banks publish such estimates to clients. A useful habit: when gold drops sharply on no news, check whether price just crossed a widely watched moving average, and look at the next COT for confirmation of managed money selling. Large Chinese and Asian speculative flows on the Shanghai Futures Exchange (SHFE) are **not** in the COT and have become a bigger driver since 2024. ⏳

**Related:** → 9.4 Disaggregated COT · → 9.8 COT extremes · → 07 Technical analysis · → 08 Sessions & microstructure

---

## 9.6 — Producers, swap dealers & the Bank Participation Report

**Level:** 🟡 Intermediate

**What it is:** The "other side" of speculative positioning.
- **Producers/merchants** hedge physical exposure. Gold miners hedge much less than in the 1990s. The big "de-hedging" of the 2000s, when miners bought back hedges, was itself a source of demand.
- **Swap dealers** are banks that sell OTC gold exposure to clients (for example a pension fund buying a gold swap) and offset part of the risk on COMEX.
- The CFTC's monthly **Bank Participation Report (BPR)** shows how many US and non-US banks hold positions in each futures market and their aggregate long and short.

**What it's used for:** Understanding that commercial "shorts" are mostly **hedges against client longs or physical inventory**, not bearish bets. Also spotting when banks concentrate unusually large positions.

**How to use it:**
1. When the swap dealer net short grows, ask: are speculators buying futures, or are OTC clients buying swaps that dealers then hedge? Both make dealers shorter.
2. When producers increase shorts sharply, it can mean miners are locking in high prices (forward selling). That is a mild sign that the industry sees prices as rich, but it's slow-moving.
3. Check the monthly BPR for a sudden jump in bank concentration. It is mainly useful for understanding squeezes and disputes, not for timing trades.

**Why it's good:** Prevents the common error of reading commercial shorts as "the banks are betting against gold".

**Why it's bad / risks:** These categories are mostly **reactive**. They rarely give tradable signals on their own. Conspiracy narratives about "bank manipulation" often misuse this data. Note that real manipulation (spoofing) has been prosecuted: JPMorgan paid about $920m in 2020 to settle precious metals spoofing charges. That was order-book manipulation, not the hedging positions visible in the COT.

**Expert notes:** A useful read is **swap dealer + producer net short vs managed money net long**. When both sides shrink together, open interest falls and the market is "cleaner", with less forced flow either way. When both expand, leverage is building on both sides. That raises the chance of sharp moves when something gives.

**Related:** → 9.3 Legacy COT · → 9.4 Disaggregated COT · → 16 Scams, fraud & risks · → 02 How the gold market works

---

## 9.7 — COT release timing & the December 2026 schedule change ⏳

**Level:** 🔵 Beginner

**What it is:** For decades the COT was published **once a week, on Friday at 3:30 pm Eastern Time**, using positions as of the **Tuesday** of that week. Holidays push it later (often to Monday). In UK time that is usually **20:30**, or 19:30 in the few weeks each spring and autumn when US and UK clock changes don't line up.

**Big change (as of December 2026):** The CFTC announced on 14 December 2026 that from **16 December 2026** the COT is published **twice a week, on Wednesdays and Fridays at 3:30 pm ET**. **Monday** positions come out on Wednesday, and **Wednesday** positions come out on Friday, cutting the lag from three days to two. The first new-style report (16 December) reflected data as of 14 December. The change applies to all existing COT reports, including metals. ⏳ Check the CFTC release schedule page for holiday dates and any further changes.

**What it's used for:** Knowing exactly how stale the data is before you act on it.

**How to use it:**
1. Put both weekly releases in your calendar (→ 9.31).
2. Always note the **as-of date**, not the publication date. A Friday report under the new schedule shows Wednesday positions.
3. If a big price move happened between the as-of date and today, assume positioning has already shifted in that direction.
4. Rebuild any spreadsheet or script that assumed "one row per Tuesday". Historical series before mid-December 2026 are weekly Tuesday data. Newer data is twice-weekly on different weekdays. Don't mix them carelessly in statistics.

**Why it's good:** Fresher data, twice as often. Less guessing after big moves.

**Why it's bad / risks:** More frequent data means more noise. A twice-weekly change can look dramatic but mean nothing. Signal rules built on weekly Tuesday data may behave differently on the new series.

**Expert notes:** Releases can stop. During the record 43-day US government shutdown in October–November 2025, the CFTC published **no** COT reports. The last pre-shutdown data was as of 23 September 2025, and the backlog was released in catch-up batches afterwards. Gold made big moves during that blind spot. Lesson: don't build a process that breaks when one data source goes dark.

**Related:** → 9.2 The COT report · → 9.31 Data release calendar · → 06 Economic calendar & event trading · → 18 Tools, data & APIs

---

## 9.8 — COT extremes: building a COT index

**Level:** 🟡 Intermediate

**What it is:** Raw net positions aren't comparable across years, because open interest grows and shrinks. Traders therefore **normalise** positioning. Common methods:
- **COT index (stochastic-style):** where the current net sits in its range over a lookback, from 0 (lowest) to 100 (highest).
- **Z-score:** how many standard deviations the current net is from its average.
- **Net as % of open interest:** managed money net ÷ total open interest.

**What it's used for:** Labelling positioning as "extreme long", "extreme short" or "neutral", as an input to contrarian or crowding analysis.

**How to use it:**
1. Choose a lookback, commonly 156 weeks (3 years) or 52 weeks.
2. COT index = (current net − lowest net in lookback) ÷ (highest − lowest) × 100.
3. Example: managed money net now +180,000. 3-year low +20,000, high +260,000. COT index = (180,000 − 20,000) ÷ (260,000 − 20,000) × 100 = 160,000 ÷ 240,000 × 100 ≈ **67**. That's "elevated but not extreme".
4. Typical labels: above 90 = crowded long, below 10 = washed out. Treat these as **risk flags**, not entry signals.
5. Combine with price: a washed-out reading **plus** price turning up through a short-term moving average is a better setup than the reading alone.

**Why it's good:** Puts different eras on the same scale. Simple to calculate in a spreadsheet.

**Why it's bad / risks:** The result depends heavily on the lookback you choose. A new regime (for example a structural bull market) can keep the index pinned near 100 for months. "Extreme" readings cluster near trend tops **and** in the middle of strong trends. You can't tell which in real time.

**Expert notes:** Professionals prefer **z-scores of net as % of open interest**, and they look at the **rate of change** (a fast drop from 95 to 50 often means the forced selling is done). Watch out for overfitting. If you test 20 lookbacks and 20 thresholds, one will look brilliant by chance (→ 11 Backtesting). Since mid-December 2026 the series is twice-weekly (→ 9.7), so a "156-week" lookback must be redefined in observations.

**Related:** → 9.9 Evidence on COT signals · → 11 Backtesting & quantitative research · → 9.29 Dashboard

---

## 9.9 — What the evidence says about COT signals

**Level:** 🟠 Advanced

**What it is:** An honest review of whether COT positioning predicts gold returns.

**What it's used for:** Setting realistic expectations before you build a strategy on COT extremes.

**The evidence, sorted:**
- **(a) Evidence-backed:** Speculator positions **follow** price. Large speculators, especially trend-following managed money, add on rallies and cut on falls. Positioning changes are strongly correlated with *same-week* returns. Academic work on US futures broadly finds that large-trader positions have **little reliable power to forecast future returns**. For example, Sanders, Irwin & Merrin (2009, agricultural futures) found little evidence that large traders' positions predicted returns. Wang (2003) found speculator sentiment tended to **continue** and hedger sentiment to **reverse**, but those results came from other markets and aren't guaranteed to hold for gold today.
- **(b) Widely believed but weak:** "Extreme managed money length marks tops." It sometimes coincides with corrections, but many extremes simply occur mid-trend. The forward returns after extremes vary a lot and depend on the sample.
- **(c) Myth:** "Commercials are smart money; follow them." In gold, commercial positioning is mostly the mirror image of speculator flows (→ 9.3, 9.6).

**How to use it:**
1. If you test a COT rule, use out-of-sample data and include costs (→ 11).
2. Use COT for **risk sizing**: crowded long → smaller size, wider stops, more caution on breakouts. Washed out → be readier for squeezes.
3. Pair it with something that reflects *current* flows (ETF flows, curve, premiums) rather than using it alone.

**Why it's good:** Knowing the evidence saves you from a popular but weak trading idea.

**Why it's bad / risks:** Published "COT strategies" are often cherry-picked. One famous chart of a top does not prove an edge.

**Expert notes:** The gold market's marginal buyer has shifted toward central banks and Asian investors, who don't appear in the COT. That makes US futures positioning **less** representative than it was 15 years ago. Where it still helps most is **short-term fragility**: crowded longs plus a negative catalyst (a hot US inflation print, a hawkish Fed) has preceded sharp, fast liquidation. This is what happened in late January 2026, when gold fell sharply from its record after a crowded run-up. ⏳

**Related:** → 9.8 COT index · → 11 Backtesting · → 22 Edges: who makes money in gold · → 15 History & case studies

---

## 9.10 — Futures open interest & volume

**Level:** 🟡 Intermediate

**What it is:**
- **Open interest (OI):** the number of futures contracts that are open (not yet closed or delivered). It rises when new longs **and** new shorts open, and falls when positions close.
- **Volume:** the number of contracts traded in a session.
CME publishes preliminary volume and OI each evening and final figures the next day, by contract month.

**What it's used for:** Telling whether a price move is driven by **new money** or **position closing**.

**How to use it:** The classic four-box reading:
1. **Price up, OI up:** new longs entering. Trend has fresh participation.
2. **Price up, OI down:** **short covering**. Can be sharp but may fade once shorts are gone.
3. **Price down, OI up:** new shorts entering. Bearish conviction.
4. **Price down, OI down:** **long liquidation**. Often a washout that ends when OI stops falling.

Example: gold +$80 on the day, total COMEX OI −9,000 contracts (≈ 28 t). Mostly short covering. Don't assume a new uptrend from one day.

**Why it's good:** Daily, free and timely, unlike the COT. Helps you read the *quality* of a move.

**Why it's bad / risks:** OI moves around **contract rolls** (positions moving from the expiring month to the next) and around first notice day (→ 9.16). Look at total OI across all months, not just the front month. It's also US-only.

**Expert notes:** Watch **OI relative to registered inventory** (→ 9.15) near delivery periods. Very high open interest in the delivery month against thin registered stocks is a precondition for squeezes. Also compare COMEX OI with **SHFE** gold OI, as Chinese speculative activity has become a significant price driver. ⏳

**Related:** → 9.2 COT report · → 9.16 Deliveries & first notice day · → 08 Sessions & microstructure

---

## 9.11 — Gold ETF holdings (GLD, IAU and UK-listed ETCs)

**Level:** 🔵 Beginner

**What it is:** Physically backed gold **ETFs** (exchange-traded funds) and **ETCs** (exchange-traded commodities, the usual European structure) hold allocated gold bars in vaults, mostly in London. When investors buy more shares than are sold, authorised participants deliver new gold into the fund (creation). When investors sell, gold leaves (redemption). So the **tonnes held** is a direct, near-daily measure of Western investment demand.

Key funds:
- **SPDR Gold Shares (GLD):** the largest, launched November 2004. It publishes holdings in tonnes and ounces daily on its website. Each share represented 0.1 oz at launch and slowly shrinks as the fee is deducted from the gold.
- **iShares Gold Trust (IAU)** and the low-cost **GLDM**, also US-listed.
- **UK/European-listed ETCs**, for example iShares Physical Gold, Invesco Physical Gold, WisdomTree physical gold products. These are the products UK retail investors normally use. US-domiciled ETFs like GLD have usually been unavailable to UK retail investors because of the key information document (KID) rules. The UK is replacing PRIIPs with its new Consumer Composite Investments regime, so check your platform. ⏳

**What it's used for:** Tracking investor demand in real time, and seeing whether a rally has "real money" support.

**How to use it:**
1. Note GLD's tonnes each day, or weekly at minimum. Many data sites chart it.
2. Convert changes into money: 10 t ≈ 321,500 oz. At $3,700/oz that is ≈ **$1.19bn**.
3. Read the pattern. Rising price + rising holdings = broad support. Rising price + **falling** holdings = the rally is driven by someone else (futures, central banks, Asia). Falling price + rising holdings = dip-buying.
4. Use the WGC monthly report (→ 9.12) for the global total across all funds.

**Why it's good:** Holdings are hard data on real metal, published daily, with almost no lag.

**Why it's bad / risks:** GLD is only one fund. Flows can rotate between funds (for example from GLD to cheaper IAU/GLDM) without changing total demand. Holdings react to price as much as they predict it.

**Expert notes:** In 2022–2024 Western ETF holdings fell while gold rose. That was a key sign that the marginal buyer had shifted to central banks and Asia (→ 9.13). GLD's holdings peaked at about 1,350 t in December 2012, which shows that record-high holdings can coincide with a major top. Asian ETFs (China, India, Japan) have grown fast and are now a meaningful share of flows. ⏳

**Related:** → 9.12 WGC ETF flows · → 03 Ways to own & trade gold · → 04 Brokers, platforms & trading costs

---

## 9.12 — WGC monthly ETF flow reports

**Level:** 🟡 Intermediate

**What it is:** The **World Gold Council (WGC)**, the gold mining industry's market development body, publishes a monthly "Gold ETF Flows" report on its Goldhub site, usually in the first week or so of the following month. It covers global physically backed gold ETFs by region (North America, Europe, Asia, Other) and by country, in tonnes and US dollars. It also publishes weekly flow updates and fund-level data downloads.

**What it's used for:** The authoritative global picture of ETF demand, including the regional split that tells you *who* is buying.

**How to use it:**
1. Read the headline: global net flows in $ and tonnes, total holdings, and assets under management (AUM).
2. Look at the **regional split**. Example from the November 2026 report: global gold ETFs had about **US$1.6bn of net outflows**, ending a four-month inflow streak. Holdings fell **21 t to 4,254 t**, with North America losing about US$1.1bn and Europe about 9.8 t. Asia was roughly flat, as Indian buying offset Chinese redemptions. Year-to-date inflows were still about US$40bn (≈ 225 t). ⏳
3. Read the WGC's commentary on drivers. In November 2026 it linked the selling to equity turmoil, with some investors raising cash from gold as tech stocks fell.
4. Compare with price. Outflows during a falling price confirm weakness. Outflows during a rising price mean another buyer is in charge.

**Why it's good:** Global, consistent methodology, regional detail and free (registration may be needed for downloads).

**Why it's bad / risks:** Monthly data is slow for trading. $ flows and tonnage changes don't always match neatly, because $ flows are valued at the prices on the days flows happened. Be careful comparing $ figures across months with very different gold prices.

**Expert notes:** Professionals watch **Chinese and Indian ETF flows** closely since 2024. They have been large relative to Western flows at times. The WGC also publishes a **Gold Return Attribution Model (GRAM)** and monthly market commentary that estimate how much of each month's return came from ETF flows, futures positioning, rates and the dollar. These are useful for building your own mental model, but they are model estimates, not facts.

**Related:** → 9.11 ETF holdings · → 9.13 Central bank data · → 18 Tools, data & APIs

---

## 9.13 — Central bank purchases data

**Level:** 🟡 Intermediate

**What it is:** Central banks hold gold as a reserve asset. Since 2022 they have been one of the largest sources of gold demand. Three main data sources:
- **IMF data** (formerly the International Financial Statistics, IFS, database): central banks report official reserve holdings to the IMF monthly. It is published with a lag of roughly two months, and some banks report late or irregularly.
- **WGC:** compiles monthly central bank statistics from IMF and national data, and in its quarterly **Gold Demand Trends** report adds an **estimate of unreported buying** based on its own trade-flow and market intelligence.
- **National releases:** some central banks publish their own reserves monthly, for example the PBoC (→ 9.14), the National Bank of Poland, the Reserve Bank of India and the Central Bank of Turkey.

**What it's used for:** Tracking the most important structural buyer of 2022–2026. Central bank demand is price-insensitive compared with jewellery demand, and it has been widely credited with breaking gold's old relationship with real yields (→ 14.24).

**How to use it:**
1. Read the WGC's quarterly Gold Demand Trends central bank section. Example (Q3 2026): central bank demand **321 t**, up 42% year on year, and **675 t** year to date. Only about 120 t of the Q3 figure was publicly reported, so roughly 200 t was estimated unreported buying. The People's Bank of China (63 t) and National Bank of Poland (40 t) led the disclosed purchases. ⏳
2. Note the **reported vs unreported** gap. Large unreported buying is often attributed by analysts to China, Russia or Gulf states, but that is speculation.
3. Track the monthly WGC central bank statistics for who is buying and selling.
4. Use the WGC's annual **Central Bank Gold Reserves Survey** (usually mid-year) to see stated intentions.

**Why it's good:** It explains the structural bid under gold and tells you whether it's intact.

**Why it's bad / risks:** Lagged, revised and incomplete. The unreported estimate is a WGC/Metals Focus model, not hard data. Central banks don't time short-term moves, so this is a **months-to-years** factor, not a day-trading one.

**Expert notes:** According to the WGC, central bank purchases were above 1,000 t a year in 2022, 2023 and 2024, roughly double the 2010s average. That was a regime change. Watch for **sellers** too. Some central banks sell gold to defend currencies or fund budgets (for example Turkey at times, and Russia's National Wealth Fund). A slowdown in buying would remove a key support, but quarterly data reveals it only after the fact.

**Related:** → 9.14 PBoC reports · → 05 What moves the gold price · → 14.24 Real yields & TIPS

---

## 9.14 — PBoC monthly reserve reports

**Level:** 🟡 Intermediate

**What it is:** The **People's Bank of China (PBoC)** publishes its official reserve assets, including gold in ounces (and value), around the **7th of each month**, for the previous month-end. China is the most closely watched official buyer.

**What it's used for:** A timely monthly read on the largest disclosed central bank buyer, and on Chinese official sentiment toward gold.

**How to use it:**
1. Check the release around the 7th (data sites and news wires report it within minutes).
2. Convert the change: the PBoC reports in ounces, and 1 t = 32,150.75 oz. So a 0.81 million oz rise ≈ 25.2 t.
3. Track the streak. The PBoC resumed reported buying in November 2024 after a six-month pause, and by its November 2026 release had reported **24 consecutive months** of additions through October 2026. Recent months were unusually large: about 20 t in August, 21 t in September (bringing reserves to about 2,196 t) and about 26 t in October 2026. ⏳
4. Treat a **pause** as notable news. The pause reported in June 2024 (for May) coincided with a one-day drop of around 3%, though strong US jobs data came out the same day, so the pause wasn't the only cause.

**Why it's good:** Monthly, timely and market-moving on release day.

**Why it's bad / risks:** Many analysts believe China's true official buying is larger than reported, for example via other state entities. So the official number may understate demand. The reported monthly additions are small relative to total global demand, so the *signal* (continued buying) matters more than the tonnes.

**Expert notes:** The PBoC also manages **gold import quotas** for Chinese commercial banks, which affect the Shanghai premium (→ 9.24). When the domestic premium is very high, quotas may be eased. When it's at a discount, imports dry up. Its reported buying in 2026 continued even as prices fell from January's record, which suggests price-insensitive accumulation. But past behaviour (the 2024 pause at high prices) shows that can change.

**Related:** → 9.13 Central bank data · → 9.24 Shanghai premium · → 02 How the gold market works

---

## 9.15 — COMEX inventories: registered vs eligible

**Level:** 🟡 Intermediate

**What it is:** CME publishes a **daily warehouse stocks report** for COMEX-approved depositories (vaults in the New York area). Gold in these vaults is classed as:
- **Registered:** has a **warrant** (a title document) and can be delivered against a futures contract.
- **Eligible:** meets exchange specifications but has no warrant. It's just stored. It can be converted to registered with paperwork and no physical movement.
The report shows total ounces by vault and category, plus daily deposits, withdrawals and transfers between categories.

**What it's used for:** Gauging **deliverable supply** in the US futures market and spotting physical flows into or out of the US.

**How to use it:**
1. Track total COMEX gold stocks and registered stocks over weeks, not days.
2. Big **inflows** usually mean metal is being shipped to New York because US futures trade at a premium (→ 9.18).
3. Compare registered ounces with **open interest in the delivery month**. If delivery-month OI (in oz) approaches or exceeds registered stocks, a squeeze is possible.
4. Remember that a fall in *registered* alone may just be a reclassification to eligible. Check whether *total* stocks fell.

**Why it's good:** Daily, free and physical. It helped explain the 2025 tariff-driven dislocation, when COMEX stocks surged to record levels as gold was flown from London and Switzerland to New York.

**Why it's bad / risks:** Inventory figures are widely misread by "COMEX is running out of gold" commentators. Eligible gold, the much larger London market, and refinery capacity can all supply delivery. Large stocks don't mean bearish and small stocks don't mean bullish on their own. Different data sites show different totals because of as-of dates. Check the CME source file.

**Expert notes:** After the early-2025 tariff scare, metal flowed back out of New York once the EFP normalised (→ 9.18). Inventory changes are best read **together with the EFP and lease rates**. A falling EFP plus falling inventories means normalisation. A rising EFP plus falling registered stocks means genuine tightness.

**Related:** → 9.16 Deliveries · → 9.18 EFP spread · → 03 Ways to own & trade gold · → 15 History & case studies

---

## 9.16 — COMEX deliveries & first notice day

**Level:** 🟠 Advanced

**What it is:** COMEX gold futures can be settled by **physical delivery**. The active delivery months are Feb, Apr, Jun, Aug, Oct and Dec. **First notice day (FND)** is the first day a short can give notice of intention to deliver. Most speculators **roll** or close before FND to avoid delivery. CME publishes daily **delivery notices** (issues and stops by clearing firm), month-to-date totals, and the "house" vs "customer" split.

**What it's used for:** Spotting unusually large **standing for delivery**, where longs take physical gold instead of rolling. Also understanding the predictable roll-related flows around FND.

**How to use it:**
1. Note FND for each active month in your calendar. It falls near the end of the month before the delivery month. Check CME's calendar. ⏳
2. In the week before FND, expect **roll activity**: front-month OI falls, next active month OI rises. Don't read this as "money leaving gold".
3. After FND, watch daily delivery notices. Large stops by banks' house accounts can mean banks sourcing metal for clients or positioning for EFP arbitrage.
4. Compare deliveries with registered stocks (→ 9.15).

**Why it's good:** It shows real physical demand at the exchange and explains some month-end volatility.

**Why it's bad / risks:** Most deliveries are routine moves between banks. Deliveries are not a reliable price signal. Retail traders holding CFDs or spread bets don't face delivery but **do** pay the roll cost embedded in their product (→ 04).

**Expert notes:** Delivery spikes have coincided with stressed EFP periods (late 2024–early 2025). Professionals watch the **spread between front and next month** near FND. Unusual tightness (the front trading rich to the next month, or "backwardation", → 9.17) is a real physical-shortage signal.

**Related:** → 9.15 COMEX inventories · → 9.17 Futures curve · → 03 Ways to own & trade gold

---

## 9.17 — The futures curve: contango, backwardation & cost of carry

**Level:** 🟡 Intermediate

**What it is:** The **futures curve** is the set of prices for gold for delivery at different future dates.
- **Contango:** future prices are **above** spot. This is gold's normal state, because holding gold has a **cost of carry**: the interest you could have earned on the cash, minus anything you could earn by lending the gold.
- **Backwardation:** future prices **below** spot. Rare in gold. It signals that people urgently want metal *now*.

Rule of thumb: forward ≈ spot × (1 + (interest rate − gold lease rate) × time). The difference between the USD rate and the gold lease rate is the **gold forward rate** (in the past published as GOFO, which the LBMA discontinued in 2015).

**What it's used for:** Detecting physical tightness, pricing rolls, and understanding the cost of holding long positions in futures, CFDs and spread bets.

**How to use it:**
1. Note spot and the next few futures months.
2. Worked example: spot $3,700, USD interest rate 4.1%, gold lease rate 0.5%, 3 months. Forward ≈ 3,700 × (1 + 0.036 × 0.25) = 3,700 × 1.009 = **$3,733.30**. Contango of ≈ $33.
3. If the actual 3-month future is much **higher** than this, US futures are rich (check the EFP, → 9.18). If much **lower** or below spot, lease rates are elevated and metal is scarce (→ 9.19).
4. Know that a **long** CFD or rolling spread bet pays roughly this carry, plus the broker's markup, as overnight financing.

**Why it's good:** The curve is a real-time price of scarcity, set by arbitrageurs with real money at stake.

**Why it's bad / risks:** Small deviations are noise. When interest rates are high, contango is steep and long holding costs mount up. A position held for a year at a 4%+ carry has to rise 4%+ just to break even.

**Expert notes:** Gold backwardation has been rare and short-lived (for example briefly in 2008 and parts of 2013 in some tenors). That makes it a meaningful stress signal when it appears. Desks track the **implied lease rate** from the curve continuously, as published lease rates are scarce.

**Related:** → 9.18 EFP spread · → 9.19 Lease rates · → 04 Brokers & trading costs · → 12 Risk management

---

## 9.18 — The EFP spread (COMEX vs London)

**Level:** 🟠 Advanced

**What it is:** **EFP (Exchange for Physical)** is a trade that swaps a COMEX futures position for a position in the London spot (loco London) market. The **EFP spread** is the price difference between COMEX futures (usually the active month) and London spot. Normally it is small and stable, a few dollars reflecting carry and the cost of moving and recasting bars (COMEX trades 100 oz and 1 kg bars, London 400 oz bars).

**What it's used for:** Spotting **dislocations between New York and London**. A wide EFP means US futures are expensive relative to London. That pulls metal into New York and can disrupt both markets.

**How to use it:**
1. Find the EFP spread from your broker, Bloomberg/Reuters, or by subtracting London spot from the COMEX active month (adjusted for carry to that month).
2. Example: COMEX Feb at $3,745, London spot $3,705, fair carry to Feb ≈ $15. Raw EFP = $40, **excess** ≈ $25.
3. Read it. A small, steady excess is normal. A sudden widening means fear of a squeeze, tariffs or a logistics problem.
4. Note that **spot-based CFDs** (priced from London) and **futures-based products** can diverge sharply in these episodes. Know which your broker uses (→ 04).

**Why it's good:** It's a fast, market-priced stress gauge.

**Why it's bad / risks:** Arbitrage normally closes it quickly. When it doesn't, the cause is usually policy or logistics. Trading the EFP is a professional game needing vault access, financing and futures accounts.

**Expert notes (history ⏳):**
- **March 2020:** COVID flight cancellations and refinery closures blew the EFP out to tens of dollars and briefly much more. It forced CME to accept 400 oz bars for delivery via a new contract.
- **Dec 2024–Mar 2025:** fears of US tariffs on bullion pushed the EFP to roughly $40–60 at times. Hundreds of tonnes moved from London and Switzerland to New York. London lease rates spiked and the Bank of England's vault had weeks-long withdrawal queues.
- **August 2025:** a US customs ruling suggested 1 kg and 100 oz bars could face tariffs. COMEX futures jumped to a premium of roughly $100 over spot before the White House said gold would not be tariffed, and the spread collapsed.
These episodes show the EFP is mostly a **policy and logistics** indicator, not a fundamental gold-price indicator.

**Related:** → 9.15 COMEX inventories · → 9.19 Lease rates · → 9.26 Swiss exports · → 15 History & case studies

---

## 9.19 — Lease rates & gold borrowing costs

**Level:** 🟠 Advanced

**What it is:** The **gold lease rate** is the interest rate for **borrowing physical gold**, quoted annualised. Central banks and bullion banks lend gold to refiners, jewellers, miners and short-sellers. Normally the rate is low (often well under 1%), because there is plenty of metal in London vaults. Since the LBMA stopped publishing GOFO in 2015, there is no free official daily lease benchmark. Rates are inferred from forward prices (USD rate − gold forward rate) or quoted by dealers.

**What it's used for:** A direct measure of **physical scarcity in London**. Rising lease rates mean metal is hard to borrow, often because it has been shipped elsewhere (New York, Asia) or locked in ETFs and central bank vaults.

**How to use it:**
1. Get the implied rate: lease rate ≈ USD interest rate − gold forward rate. Example: SOFR-based USD rate 4.1%, gold forward rate implied from the curve 3.4% → implied lease rate ≈ **0.7%**.
2. Compare with recent history. A jump from ~0.1% to 3%+ in weeks is a stress signal.
3. Combine with the EFP and inventories. High lease rates plus a wide EFP plus falling London stocks = genuine physical squeeze.
4. Expect higher volatility and possible sharp spot spikes while this lasts. Size accordingly.

**Why it's good:** It's the most direct "is metal scarce?" number. It also affects the cost of carry and therefore your roll and overnight financing costs.

**Why it's bad / risks:** Hard to get reliably for free. The rates quoted by blogs and dealers vary. Short-lived spikes can reverse quickly once metal is shipped back.

**Expert notes (⏳):** In January 2025 the one-month London gold lease rate reportedly jumped from about 0.08% to over 3% as metal left for New York. In October 2025, London **silver** lease rates spiked to an extraordinary level (reported around 39% at the peak) during a squeeze. Silver lease rates later fell back to low single digits in early 2026 as metal returned. Gold lease rates in early 2026 were reported in the 1–2% range. Lease spikes are short-term events: they don't by themselves set the long-term price.

**Related:** → 9.17 Futures curve · → 9.18 EFP spread · → 14.2 Silver · → 02 How the gold market works

---

## 9.20 — Options open interest & put/call ratios

**Level:** 🟠 Advanced

**What it is:** Gold options trade on COMEX (options on GC futures, including weekly and short-dated expiries), on gold ETFs like GLD, and over the counter in London.
- **Open interest by strike** shows where large option positions sit.
- The **put/call ratio** is put OI (or volume) divided by call OI (or volume). Higher means more protection buying or bearish bets. Lower means more upside betting.

**What it's used for:** Reading sentiment and hedging demand, and finding price levels where big option positions could influence trading near expiry (→ 9.22).

**How to use it:**
1. Pull OI by strike for the nearest monthly expiry (CME QuikStrike is free with registration; ETF options data is on most broker platforms).
2. Calculate put/call OI: e.g. 180,000 puts ÷ 300,000 calls = **0.60**.
3. Compare with its own history, not with equity markets. Gold options are naturally call-heavy because investors use calls to get upside exposure.
4. Note the strikes with the largest OI. Round numbers (e.g. $3,700, $3,750, $4,000) often carry large positions.

**Why it's good:** Shows where professionals are hedging or betting, and reveals "magnet" or "wall" levels.

**Why it's bad / risks:** OI doesn't tell you who is long or short the options. A big call OI could be bought calls (bullish) or sold covered calls (neutral to bearish). Put/call ratios as standalone contrarian signals have weak evidence in gold.

**Expert notes:** Professionals look at **changes in OI combined with price and implied volatility**. Rising call OI with rising call implied vol and rising skew (→ 9.21) suggests aggressive upside buying, which was seen during several 2025–early 2026 rally phases. Rising call OI with falling vol suggests call **selling**. Large GLD options activity can affect US-hours trading more than COMEX options suggest.

**Related:** → 9.21 Skew · → 9.22 Gamma & pinning · → 9.23 Implied vol & GVZ · → 03 Ways to own & trade gold

---

## 9.21 — Skew & risk reversals

**Level:** 🟠 Advanced

**What it is:** **Implied volatility (IV)** is the volatility level that makes an option's market price fit a pricing model. **Skew** describes how IV differs between strikes. The standard measure is the **25-delta risk reversal (RR)**: IV of a 25-delta call minus IV of a 25-delta put, with the same expiry. A 25-delta option is moderately out of the money, with roughly a 25% chance of finishing in the money under the model.
- **Positive RR (call skew):** upside calls are more expensive than downside puts. The market pays up for exposure to a rally.
- **Negative RR (put skew):** puts are dearer. The market pays for crash protection.

Unlike equities, where puts are almost always dearer, gold skew often flips to **call skew** in rallies and crises, because gold is a hedge asset that people buy in panics.

**What it's used for:** Measuring **directional fear or greed** in a way that's priced with real money. Also for choosing option structures: sell the expensive side, buy the cheap side.

**How to use it:**
1. Get 1-month 25-delta RR for gold from your broker or a data provider. CME publishes some vol data via QuikStrike.
2. Example: 1M 25d call IV 24.0%, 25d put IV 22.0% → RR = **+2.0** vol points (call skew).
3. Compare with its own history. A move to record call skew during a vertical rally suggests chasing (a crowding risk). Deep put skew after a crash suggests fear may be peaking.
4. When you want upside exposure and call skew is extreme, consider call **spreads** (buy one call, sell a higher one) to reduce the cost of the expensive upside.

**Why it's good:** Forward-looking, priced in real time, and harder to fake than surveys.

**Why it's bad / risks:** Retail access to clean skew data is limited. Skew can stay extreme while trends continue. Options trading needs extra knowledge. Many retail traders lose money buying overpriced options.

**Expert notes:** Professional gold desks track the **whole surface** (skew across expiries) and the relationship between spot and vol ("spot-up, vol-up" is typical in strong gold rallies, the opposite of equities). A rally where spot rises but call skew **falls** can be a sign of a tiring move. Evidence on skew as a stand-alone timing tool in gold is thin. Treat it as context.

**Related:** → 9.20 Options OI · → 9.23 Implied vol & GVZ · → 10 Trading strategies

---

## 9.22 — Gamma exposure & pinning

**Level:** 🔴 Expert

**What it is:** **Gamma** is how fast an option's delta (its price sensitivity) changes as the underlying moves. Option **dealers** hedge their delta by trading futures. If dealers are **long gamma** (they bought options from clients), they hedge by selling rallies and buying dips. That dampens moves and can **pin** price near big strikes into expiry. If dealers are **short gamma** (they sold options), they must buy rallies and sell dips, which **amplifies** moves. **Gamma exposure (GEX)** estimates are attempts to calculate this aggregate dealer position from public OI.

**What it's used for:** Anticipating whether price may stick to a strike (pinning) or accelerate through it, especially around monthly COMEX options expiry and big GLD expiries.

**How to use it:**
1. Identify the strikes with the largest OI for the coming expiry (→ 9.20).
2. In the last few days before expiry, notice if price keeps returning to a large strike (e.g. $3,700). That's possible pinning.
3. If price breaks decisively away from a big strike cluster, expect momentum. Dealers may be chasing.
4. Don't pay for GEX data until you've checked how it's calculated. Most public estimates **assume** dealers are short calls and long puts (or similar), which may be wrong.

**Why it's good:** It explains some otherwise strange price behaviour near expiry, and helps time entries around known dates.

**Why it's bad / risks:** For gold the inputs are incomplete. A large share of gold options trade **OTC in London**, invisible to public data. GEX models also guess who is long and short. Evidence: stock-price clustering near strikes on expiry dates is documented in equity research (e.g. Ni, Pearson & Poteshman, 2005). For gold, rigorous public evidence is thin. Treat gold GEX as **weak to unproven**.

**Expert notes:** Professionals with flow information (bank desks) do use gamma positioning in gold, especially around large expiries and barrier options ("knock-out" levels where big hedges change abruptly). Retail traders don't see this flow. The useful retail lesson is simpler: **expect choppier, stickier trading around big strikes into expiry, and faster moves after expiry when hedges roll off.**

**Related:** → 9.20 Options OI · → 9.21 Skew · → 08 Sessions, liquidity & microstructure

---

## 9.23 — Implied volatility & the GVZ

**Level:** 🟡 Intermediate

**What it is:** **Implied volatility** is the market's options-priced estimate of how much gold will move, quoted as an annualised standard deviation in %. The **Cboe Gold ETF Volatility Index (GVZ)** applies the VIX method to GLD options. It gives a 30-day implied vol for gold, published since 2008. It's free on Cboe's site and on FRED (series GVZCLS).

**What it's used for:**
- **Position sizing:** higher IV = bigger expected daily ranges = smaller positions for the same risk.
- **Regime spotting:** rising IV during a rally is common in gold (unlike stocks).
- **Options pricing:** high IV makes options expensive to buy and attractive to sell (with matching risk).

**How to use it:**
1. Convert annual IV to an expected daily move: daily % ≈ IV ÷ √252.
2. Example: GVZ 25 → 25 ÷ 15.87 ≈ **1.58%** per day. At $3,700 gold that's about **$58** for a one-standard-deviation day. Roughly two days in three should be smaller than that, and about one day in 20 should exceed twice that ($117) **if** returns were normal. Gold's real returns have fatter tails.
3. Size stops and positions from this (→ 12).
4. Note levels ⏳: FRED data shows GVZ around 25 in mid-January 2026, about 33 in late January as the rally peaked, near 37–39 in late March to early April 2026, and about 27 in early July 2026. For comparison, readings in the low-to-mid teens were common in quiet years like 2017–2019.

**Why it's good:** Free, daily, objective and forward-looking. One of the most useful numbers for risk sizing.

**Why it's bad / risks:** GVZ is based on GLD options during US hours. It's a 30-day measure, so it misses very short-term event risk. High IV doesn't tell you the direction.

**Expert notes:** Compare **implied vs realised** volatility (calculated from recent daily returns). When implied is far above realised, options are rich (sellers have an edge on average, but face tail risk). When implied is below realised, options are cheap. The 2025–2026 period saw gold behave more like a high-volatility risk asset than its old "boring" reputation. Volatility regimes change, so your size rules must adapt.

**Related:** → 9.21 Skew · → 12 Risk management & position sizing · → 14.4 Silver volatility · → 07 Technical analysis

---

## 9.24 — The Shanghai premium

**Level:** 🟠 Advanced

**What it is:** China is the world's largest gold consumer and has capital controls, so gold can't flow freely in and out. The **Shanghai Gold Exchange (SGE)** benchmark (Au99.99, priced in yuan per gram) often trades at a **premium or discount** to the London price converted into yuan. The **Shanghai premium** = SGE price − (London price × USD/CNY ÷ 31.1035 grams per ounce).

**What it's used for:** A real-time gauge of **Chinese physical demand**. A high premium means Chinese buyers will pay more than the world price, so imports are profitable and demand is strong. A discount means Chinese demand is weak relative to supply.

**How to use it:**
1. Get SGE Au99.99 (or the Shanghai Gold Benchmark) and London spot at the same time, plus USD/CNY.
2. Worked example: London $3,700/oz → $3,700 ÷ 31.1035 = $118.96/g × 7.10 = **¥844.6/g**. SGE price ¥860/g. Premium = ¥15.4/g → ¥15.4 × 31.1035 ÷ 7.10 ≈ **$67.5/oz**, about 1.8%.
3. Track it daily or weekly. Normal range is roughly single-digit to low-double-digit dollars. Sustained readings of $30–100+ show strong demand or restricted import quotas. Discounts show weak demand.
4. Combine with **SGE withdrawals** (a proxy for wholesale demand), Chinese ETF flows and Hong Kong export data (→ 9.26).

**Why it's good:** Shows the world's biggest physical market in near real time. Free sites publish it (WGC Goldhub, some bullion data sites).

**Why it's bad / risks:** The premium also reflects **import quota policy** (→ 9.14), the CNY exchange rate and taxes, not just demand. A high premium can mean "restricted supply", not "booming demand".

**Expert notes:** China changed gold VAT rules from **1 November 2025**: retailers sourcing gold through the SGE lost most of their ability to offset VAT, while SGE/SHFE members keep full deductions. The policy runs through the end of 2027. The WGC reported SGE withdrawals in November 2025 were the weakest November since 2009, and the Shanghai-London spread was negative for about half that month. Some data sites show the premium recovering to small positive readings in 2026. ⏳ Since 2024, speculative trading on the **SHFE** has also become a significant short-term driver, adding noise to the premium.

**Related:** → 9.14 PBoC reports · → 9.26 Swiss & HK trade data · → 02 How the gold market works · → 14.21 Gold in other currencies

---

## 9.25 — India premium/discount & imports

**Level:** 🟠 Advanced

**What it is:** India is the second-largest consumer of gold, almost all of it imported. Domestic dealers quote a **premium or discount** to the **official domestic price**, which already includes import duty and taxes. **Discounts** mean dealers are struggling to sell. **Premiums** mean demand exceeds supply. India also publishes monthly **import data** (Ministry of Commerce, usually mid-month).

**What it's used for:** Reading Indian retail and jewellery demand, which is highly **price-sensitive**. Indians tend to buy dips and cut purchases sharply after price spikes. Policy changes (duty rates) move demand and smuggling.

**How to use it:**
1. Follow weekly dealer premium/discount reports (Reuters and the WGC's India updates cover them).
2. Read seasonality: demand usually rises around **Akshaya Tritiya** (April/May), **Dhanteras and Diwali** (October/November) and the wedding season.
3. Track monthly import values and tonnes. Large month-on-month swings follow price and duty changes.
4. Example (2026 ⏳): India raised gold and silver import duty from **6% to 15%** in mid-May 2026, with 3% GST on top. Per the WGC, the domestic discount widened from about $14/oz to nearly **$150/oz**, with dealer quotes of up to $207/oz reported. The WGC projected 2026 jewellery and bar/coin demand down by roughly 50–60 t because of the hike. Earlier (January 2026), premiums had reached about $112/oz, the highest since 2014, as buyers rushed ahead of expected budget changes.

**Why it's good:** A direct read on the biggest price-sensitive buyer. Deep discounts after rallies often signal that price has outrun physical demand.

**Why it's bad / risks:** Duty changes and **smuggling** distort official data. History shows duty hikes are usually followed by more unofficial imports. The data is weekly at best and reported by a small number of sources.

**Expert notes:** Indian discounts are a useful **"price too high for physical buyers"** flag. They rarely stop a rally driven by Western or central bank investment, though. Indian **gold ETF** inflows have become meaningful since 2024–2025 and can partly offset weak jewellery demand. The WGC's November 2026 report noted Indian ETF buying offset Chinese redemptions. ⏳

**Related:** → 9.24 Shanghai premium · → 9.26 Swiss exports · → 05 What moves the gold price · → 14.21 Gold in other currencies

---

## 9.26 — Swiss export data & other trade flows

**Level:** 🟠 Advanced

**What it is:** Switzerland hosts several of the world's largest gold refineries. They recast London 400 oz bars into kilobars for Asia, and into 1 kg or 100 oz bars for COMEX. The Swiss customs office (FOCBS/BAZG) publishes **monthly gold exports and imports by country**, usually around the third week of the following month. Similar data comes from **Hong Kong** (exports to mainland China, via the HK Census and Statistics Department), the **UK** (HMRC trade statistics, which include large non-monetary gold flows that famously distort UK trade figures), India and the US Census Bureau.

**What it's used for:** Seeing **where physical gold is going**, in tonnes, by destination. It confirms what premiums (→ 9.24, 9.25) and the EFP (→ 9.18) suggest.

**How to use it:**
1. Each month, check Swiss exports to China, Hong Kong, India, the US, the UK and Turkey (news wires summarise them, and the WGC publishes analysis).
2. Read the direction. Big flows to China, HK and India = strong Asian demand. Big flows to the US = the EFP and tariff trade. Big flows **to the UK** = metal returning to London vaults, often for ETF creation.
3. Cross-check with that month's Shanghai premium and India discount.

**Why it's good:** Hard tonnage data that shows the physical market's direction, not opinions.

**Why it's bad / risks:** About 3 weeks' lag. One month of data is noisy. Refining and shipping lags mean flows respond to conditions from weeks earlier. Not tradable short-term.

**Expert notes (⏳):** Swiss exports to the US surged in December 2024 and early 2025, when the EFP was wide (→ 9.18). Then in **August 2025**, after a US customs ruling suggested bars could face tariffs, Swiss exports to the US collapsed (Kitco reported a 99% drop that month) while exports to China rose sharply. In February 2026, Swiss exports fell to their lowest level since that August 2025 shock. These swings tell you about **arbitrage and policy**, so don't read them as global demand.

**Related:** → 9.18 EFP spread · → 9.24 Shanghai premium · → 9.25 India · → 02 How the gold market works

---

## 9.27 — Retail sentiment (broker client positioning)

**Level:** 🔵 Beginner

**What it is:** Many CFD and spread-betting brokers publish the share of their clients who are **long vs short** gold. IG's "client sentiment" is the best-known example. Others include some forex brokers and Myfxbook's community outlook. These are usually presented as **contrarian** indicators: if most retail clients are long, the broker's own research suggests price is more likely to fall, and vice versa.

**What it's used for:** Avoiding being on the same side as the typical (losing) retail trader, and spotting when retail is fighting a trend.

**How to use it:**
1. Check the % long and the change over the last day and week. Example: 78% of clients long, up from 65% a week ago, while gold has fallen $150. Retail is **buying the dip** into a downtrend.
2. Contrarian reading: heavy retail length during a falling market means there's no "capitulation" yet. Heavy retail shorts into a rising market can fuel a squeeze.
3. Treat it as a **filter**. Avoid adding to a trade if you're on the same side as an extreme crowd. Don't open a trade just because the crowd is on the other side.

**Why it's good:** Free, near real-time, and the reasoning is sound. FCA-required broker risk warnings show that most retail CFD accounts lose money (typically 60–80%+ depending on the firm), so their aggregate positioning is not a good guide. ⏳

**Why it's bad / risks:** Each broker's clients are a small, unrepresentative slice of the market. Retail traders are often **contrarian themselves** (they buy dips and short rallies), so "fade retail" can mean "follow the trend", which may be the real effect. Independent published evidence specific to gold is thin. Much of the supporting material comes from the brokers themselves.

**Expert notes:** The more robust version is **retail positioning vs trend**. Retail heavily short in a strong uptrend has historically been a common feature of squeezes. Retail heavily long in a downtrend is a sign the bottom may not be in. Compare across two or three brokers if you can, and always note the date and time of the reading.

**Related:** → 9.28 Surveys · → 13 Trading psychology & discipline · → 04 Brokers, platforms & trading costs · → 22 Edges: who makes money in gold

---

## 9.28 — Fund manager & analyst surveys

**Level:** 🔵 Beginner

**What it is:** Regular surveys of professional sentiment:
- **BofA Global Fund Manager Survey (FMS):** a monthly poll of large institutional investors. It includes the "**most crowded trade**" question and whether gold is over- or undervalued.
- **LBMA annual precious metals forecast survey:** analysts' price forecasts for the year ahead, published in January.
- **Reuters quarterly precious metals poll** and **Kitco's weekly Wall Street / Main Street survey.**
- Bank research forecasts (e.g. year-end price targets).

**What it's used for:** Gauging how consensus and crowded a view is. Extreme consensus is a classic risk flag.

**How to use it:**
1. Note the BofA "most crowded trade" each month. Example ⏳: "long gold" was named the most crowded trade in October 2025 (43% of respondents) and stayed top in January 2026 (51%) and February 2026 (50%). Those readings came near and just after gold's late-January 2026 record and the sharp fall that followed. By April 2026 it had dropped to 15%. In December 2026 the US dollar took the top spot, and a record net share of managers said gold was **undervalued**.
2. Read forecast surveys as a **consensus snapshot**, not a prediction. Annual LBMA average forecasts have often missed big trending years by a wide margin.
3. Compare survey sentiment with actual positioning (COT, ETFs). When both are extreme in the same direction, crowding risk is highest.

**Why it's good:** Captures views of large, slow-moving money that the COT misses. Easy to follow.

**Why it's bad / risks:** Surveys measure **opinions, not positions**. "Most crowded" can stay crowded for months while the trend continues, as gold did from October 2025 to late January 2026. Treating every survey extreme as a top signal would have meant shorting too early.

**Expert notes:** The famous "contrarian survey" evidence comes mostly from equities (e.g. investor sentiment surveys), and even there the effect is noisy. For gold, use surveys as **context**: a sharp swing from "crowded long" to "undervalued" alongside washed-out futures positioning describes a market where selling pressure may be largely spent. That's not a guarantee of a bottom.

**Related:** → 9.27 Retail sentiment · → 9.8 COT extremes · → 13 Trading psychology · → 15 History & case studies

---

## 9.29 — Combining flow data into a dashboard

**Level:** 🔴 Expert

**What it is:** A structured way to combine positioning and flow data into one view, so no single noisy series drives your decisions.

**What it's used for:** Weekly market preparation and risk sizing.

**How to use it:** Build a simple scorecard (spreadsheet or notebook). Score each item −1 (bearish/fragile), 0 (neutral) or +1 (supportive):

| Pillar | Data | Supportive (+1) | Fragile (−1) |
|---|---|---|---|
| Spec positioning | Managed money COT index (→ 9.8) | Below 20 and rising | Above 85 and price stretched |
| Western investment | Weekly/monthly ETF flows (→ 9.11–9.12) | Steady inflows | Persistent outflows |
| Official sector | Central bank data, PBoC (→ 9.13–9.14) | Buying continues | Pauses or net selling |
| Asian physical | Shanghai premium, India discount (→ 9.24–9.25) | Premiums | Deep discounts |
| Plumbing | EFP, lease rates, curve (→ 9.17–9.19) | Calm | Stress (high vol risk, either way) |
| Options | Skew, GVZ (→ 9.21–9.23) | Normal | Extreme call skew + spiking IV |
| Sentiment | Retail %, FMS (→ 9.27–9.28) | Crowd bearish | Crowd euphoric |

1. Add up the score. Example: +1 (positioning light), 0 (ETF flat), +1 (central banks buying), −1 (India deep discount), 0 (plumbing calm), 0 (options normal), +1 (crowd bearish) = **+2**.
2. Map score to **size and patience**, not direction. Your entry still comes from your strategy (→ 10). E.g. score ≥ +3: normal size for longs. −2 to +2: reduced size. ≤ −3: minimal size for longs, be alert for sharp drops.
3. Log the score weekly with the price. After 6–12 months, check whether it actually helped (→ 11).

**Why it's good:** Forces discipline. Stops one shiny chart from dominating. Gives a record you can test.

**Why it's bad / risks:** The weights are arbitrary guesses. A scorecard can feel scientific while being untested. Data lags differ (daily to quarterly), so the "current" reading mixes old and new information.

**Expert notes:** Professionals separate **slow structural flows** (central banks, Asian demand), which set the medium-term trend, from **fast flows** (CTAs, options hedging), which set short-term volatility. A good dashboard displays these on different time horizons. Re-test the weights every year. Regime shifts like 2022's central bank surge can invert old relationships.

**Related:** → 9.1 What flow data is · → 9.31 Release calendar · → 20 Routines, checklists & SOPs · → 11 Backtesting

---

## 9.30 — Common mistakes with flow data

**Level:** 🟡 Intermediate

**What it is:** The recurring errors traders make with positioning and flow data, and how to avoid them.

**What it's used for:** A checklist before you act on any flow-based idea.

**How to use it:** Avoid these:
1. **Shorting "record spec longs" in a bull trend.** Positioning extremes can last months. Wait for price confirmation.
2. **Ignoring the as-of date.** COT data is days old. Central bank data is months old. A big move since then has already changed it.
3. **Reading registered stock drops as "COMEX is out of gold".** Check total stocks and eligible metal (→ 9.15).
4. **Treating commercial shorts as bank manipulation.** They're mostly hedges (→ 9.6).
5. **Using one fund as "ETF demand".** Check the WGC global total (→ 9.12).
6. **Confusing policy-driven flows with demand.** Swiss-to-US exports in 2025 were tariff arbitrage, not new US investment demand (→ 9.26).
7. **Overfitting.** Testing many thresholds until one works (→ 11).
8. **Mixing data frequencies.** The COT became twice-weekly in December 2026 (→ 9.7).
9. **Trusting secondary sites blindly.** Data sites disagree on inventories, premiums and lease rates. Use the primary source (CFTC, CME, WGC, PBoC, FOCBS) for anything important.

**Why it's good:** Most flow-data losses come from these few mistakes.

**Why it's bad / risks:** Even avoiding all of them, flow data rarely gives a standalone edge.

**Expert notes:** A useful test for any flow-data claim: "**Who has to buy or sell, how much, and by when?**" If you can't answer that, the data point is probably narrative, not information. Be especially wary of social media threads that combine COMEX inventories, lease rates and "bank short positions" into dramatic squeeze predictions. These have mostly been wrong. Real squeezes (e.g. silver in October 2025) are rare and hard to time.

**Related:** → 9.9 Evidence on COT · → 16 Scams, fraud & risks · → 13 Trading psychology

---

## 9.31 — Data release calendar ⏳

**Level:** 🔵 Beginner

**What it is:** When each positioning and flow dataset is released. Times are UK time unless stated (as of December 2026; check each source for holiday changes).

| Data | Frequency | Typical release | Source |
|---|---|---|---|
| CFTC COT (all formats) | **Twice weekly from 16 Dec 2026** | Wed & Fri 3:30 pm ET (≈ 20:30 UK; 19:30 in DST-mismatch weeks); Monday & Wednesday data | cftc.gov (→ 9.7) |
| COMEX volume & OI | Daily | Evening (prelim), next day (final) | cmegroup.com |
| COMEX warehouse stocks | Daily | US evening | cmegroup.com |
| COMEX delivery notices | Daily in delivery months | US evening | cmegroup.com |
| GLD holdings | Daily | After US close | spdrgoldshares.com |
| WGC ETF flows | Weekly & monthly | Monthly report early in following month | gold.org/goldhub |
| PBoC reserves | Monthly | ~7th of month | pbc.gov.cn |
| IMF reserves data | Monthly | ~2-month lag | data.imf.org |
| WGC central bank stats | Monthly | Early month, with lag | gold.org/goldhub |
| WGC Gold Demand Trends | Quarterly | ~4–5 weeks after quarter-end (Q3 2026 came out 3 Nov 2026) | gold.org |
| WGC Central Bank Survey | Annual | Usually June | gold.org |
| Swiss trade data | Monthly | ~3rd week of following month | bazg.admin.ch |
| Hong Kong exports to China | Monthly | ~4th week of following month | censtatd.gov.hk |
| India trade data | Monthly | ~mid-month | commerce.gov.in |
| Shanghai premium / SGE prices | Daily | Asian session | sge.com.cn, WGC, data sites |
| GVZ | Daily | US close | cboe.com, FRED |
| CFTC Bank Participation Report | Monthly | Early month | cftc.gov |
| BofA Fund Manager Survey | Monthly | ~mid-month (via press) | BofA (press coverage) |
| LBMA forecast survey | Annual | January | lbma.org.uk |

**What it's used for:** Planning your week and knowing exactly how fresh each number is.

**How to use it:**
1. Put the recurring items into your calendar app with reminders.
2. Add them to your weekly routine (→ 20): Wednesday and Friday evening COT, weekend ETF and dashboard review, monthly central bank and trade-data check.
3. Before each release, note your expectation. Afterwards, note the surprise. This builds judgement over time.

**Why it's good:** Prevents surprises and stale-data mistakes.

**Why it's bad / risks:** Schedules change (the COT moved to twice-weekly; shutdowns can halt releases entirely, as in October–November 2025). Website addresses and formats change too. Verify the timetable every few months. ⏳

**Expert notes:** Professionals automate this with APIs (CFTC data via its public reporting environment, FRED for GVZ, scraping CME reports). See → 18 Tools, data & APIs and → 19 Automation. Keep raw downloads with timestamps so you can backtest honestly with data **as it was known at the time** (avoiding look-ahead bias from revised series).

**Related:** → 9.7 COT timing · → 06 Economic calendar & event trading · → 18 Tools, data & APIs · → 20 Routines, checklists & SOPs
