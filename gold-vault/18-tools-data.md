# 18 — Tools, Data & APIs

> The practical toolkit for a gold trader: charting platforms, where to get free and paid gold price data, the macro data that moves gold (real yields, the dollar), positioning and ETF data, news and calendars, the Python and spreadsheet stack for research, journaling, alerts, hosting, and the data-quality traps that quietly ruin backtests. The aim is to help you build a cheap, reliable stack and to understand exactly *which* "gold price" every number refers to.
> **Not financial advice.** Better tools do not create an edge. Many traders spend money on data and software to avoid the harder work of testing ideas honestly, and bad or mismatched data can make a losing strategy look like a winner.

**Contents**
18.1 Tools don't make an edge (the tool trap) · 18.2 TradingView · 18.3 MetaTrader 4 & MetaTrader 5 · 18.4 Broker platforms & other charting software · 18.5 Which "gold price" am I looking at? · 18.6 Yahoo Finance & yfinance (GC=F) · 18.7 Stooq · 18.8 LBMA Gold Price data & licensing · 18.9 Nasdaq Data Link & other free aggregators · 18.10 Dukascopy tick & intraday data · 18.11 Broker data & broker APIs as data sources · 18.12 Paid & professional data vendors · 18.13 Continuous futures & roll adjustment · 18.14 FRED: real yields (DFII10) & rates · 18.15 The dollar: DXY vs the Fed's broad dollar index · 18.16 Gold in GBP & currency conversion · 18.17 COT data sources · 18.18 ETF holdings data sources · 18.19 World Gold Council Goldhub · 18.20 Exchange & physical-market data (CME, SGE, India, vaults) · 18.21 News sources · 18.22 How to treat headlines · 18.23 Economic calendars · 18.24 Python core stack (pandas, numpy, yfinance) · 18.25 Backtesting libraries (vectorbt & friends) · 18.26 Spreadsheets · 18.27 Journaling tools · 18.28 Alerts · 18.29 Screeners & dashboards · 18.30 VPS hosting · 18.31 Storing data: formats, timestamps & time zones · 18.32 Data-quality pitfalls · 18.33 Licensing & terms of use · 18.34 A minimum viable stack (by budget)

---

## 18.1 — Tools don't make an edge (the tool trap)

**Level:** 🟢 Zero

**What it is:** The "tool trap" is the belief that the next indicator pack, paid data feed, signal service or faster platform will finally make you profitable. Tools only *measure* and *execute*; the edge (→ 22.1) has to come from your rules.

**What it's used for:** Deciding what to spend time and money on. A beginner needs: one charting platform, one free daily data source, a spreadsheet or Python, a journal, and an economic calendar. Almost everything else is optional until you have tested an idea.

**How to use it:**
1. Write down the *question* you want to answer before choosing a tool (e.g. "Does buying gold when it closes above its 200-day average beat buy-and-hold after costs?").
2. Pick the cheapest tool that answers it. That question needs daily closes (free, → 18.6) and a spreadsheet (→ 18.26).
3. Only pay for something when a free tool is provably the bottleneck (e.g. you genuinely need tick data to test a scalping idea).
4. Budget example: £0 to start; a TradingView paid plan (roughly £10–£50/month ⏳) is the first sensible upgrade; £500+/year on data only makes sense once you have a tested strategy that needs it.

**Why it's good:** Keeps costs low and focus on research and discipline, which is where retail traders actually lose or win.

**Why it's bad / risks:** Going too cheap can mean unreliable data (→ 18.32). Some traders also mistake "free" for "accurate".

**Expert notes:** Professionals obsess over data *quality and provenance* (where did this number come from, when was it known?) far more than over indicators. A cheap, well-understood dataset beats an expensive one you don't understand.

**Related:** → 22.1 What an edge is · → 11 Backtesting · → 18.34 A minimum viable stack

---

## 18.2 — TradingView

**Level:** 🟢 Zero

**What it is:** A browser- and app-based charting platform with data on gold spot (e.g. `OANDA:XAUUSD`, `FX:XAUUSD`, `TVC:GOLD`), COMEX futures (`COMEX:GC1!`), ETFs, the dollar index (`TVC:DXY`) and bond yields. It has its own scripting language, **Pine Script**, for indicators and simple strategy backtests, plus alerts and a large social/idea feed.

**What it's used for:** Charting, drawing levels, quick visual checks, alerts (→ 18.28), and sending webhooks to automation (→ 19.16). Several brokers can be connected so you can trade from the chart ⏳.

**How to use it:**
1. Start on the free plan; set up a gold layout with XAUUSD (daily, 4h, 1h), DXY and US 10-year yield.
2. Note *whose* gold feed you are viewing. `OANDA:XAUUSD` and `FX:XAUUSD` are broker/aggregator spot quotes; `COMEX:GC1!` is the front futures contract, which trades above spot (→ 18.5). Levels can differ by several dollars.
3. Use the strategy tester only as a first sketch. Check the "properties" tab: commission, slippage, and whether orders fill on bar close.
4. Upgrade only if you need more alerts, more indicators per chart, intraday history, second-based charts or webhooks. Webhooks need a **paid plan and two-factor authentication** ⏳ (as of late 2026 the cheapest paid tier, Essential, appears to include them; check the pricing page).

**Why it's good:** Fast, intuitive, huge instrument coverage, good for sharing analysis and setting alerts away from your broker.

**Why it's bad / risks:** Pine backtests are easy to fool: repainting indicators (values that change after the bar closes), unrealistic fills, no spread modelling by default, and `security()` look-ahead bugs. The social "ideas" feed is mostly noise and occasionally paid promotion.

**Expert notes:** Treat TradingView as a visual and alerting layer, not your research engine. For a real test, export or download the data and rebuild the strategy independently in Python (→ 18.24–18.25); if the two disagree, find out why before trusting either.

**Related:** → 7 Technical analysis · → 19.16 TradingView alerts → webhooks · → 11 Backtesting (look-ahead bias)

---

## 18.3 — MetaTrader 4 & MetaTrader 5

**Level:** 🔵 Beginner

**What it is:** Desktop/mobile trading terminals made by MetaQuotes and licensed to brokers. **MT4** (2005) is the older forex/CFD workhorse; **MT5** (2010) adds more timeframes, a depth-of-market window, a multi-threaded strategy tester with real-tick testing, netting *and* hedging account modes, and the MQL5 language (→ 19.5–19.7).

**What it's used for:** Trading gold CFDs (usually symbol `XAUUSD` or `GOLD`, often with suffixes like `.r` or `.pro`) with many UK and offshore brokers, running Expert Advisors (bots), and exporting broker price history.

**How to use it:**
1. Open a demo with an FCA-authorised broker (check the FCA Register, → 16).
2. In *Market Watch → Specification*, read the gold contract: contract size (commonly 100 oz per 1.00 lot, so 0.01 lot = 1 oz), digits (usually 2), minimum lot, swap (overnight financing) long/short, trading hours.
3. Worked example: at an illustrative price of $4,000.00, 0.10 lot = 10 oz = $40,000 notional. A $1 move = $10 profit/loss. Under the FCA's 20:1 retail limit for gold (5% margin, → 12, → 4), margin ≈ $2,000.
4. Use *File → Open Data Folder* and the *History Center/Symbols → Bars* export to save the broker's own data as CSV.

**Why it's good:** Free, widely supported, huge EA ecosystem, broker-specific data (the prices you actually trade on).

**Why it's bad / risks:** Each broker's server has its own prices, time zone (often GMT+2/+3 so that daily bars close at New York 17:00) and history depth. ⏳ MetaQuotes no longer sells new MT4 licences to brokers and MT5 now handles the majority of MetaTrader CFD volume; some brokers have announced MT4 retirements. Learn MT5 rather than MT4 if starting today. The EA marketplace is full of overfitted and outright fraudulent products (→ 19.9).

**Expert notes:** Don't compare raw MT5 levels between brokers to the cent: spreads, mark-ups and server times differ. When backtesting EAs, use the broker you will trade with, and record the spread history, not just a fixed spread.

**Related:** → 04 Brokers, platforms & costs · → 19.5 MT5 Expert Advisors · → 18.31 Time zones

---

## 18.4 — Broker platforms & other charting software

**Level:** 🔵 Beginner

**What it is:** Many UK brokers have their own platforms (e.g. IG's web platform and ProRealTime integration, Saxo's SaxoTraderGO/PRO, Interactive Brokers' Trader Workstation (TWS), cTrader at some brokers, CMC Markets' Next Generation ⏳). Stand-alone tools include ProRealTime, NinjaTrader and Sierra Chart (mostly futures-focused), and Excel add-ins.

**What it's used for:** Placing orders with features that third-party charts lack: guaranteed stops (a stop that is filled exactly at your level for a premium, → 12), spread-betting accounts (UK tax treatment differs, → 17), futures and options chains, and account reports.

**How to use it:**
1. Use the broker platform for *execution and account records*, even if you chart elsewhere.
2. Check that the platform shows the same product you analyse (spot CFD vs futures-based CFD vs actual futures; → 18.5).
3. Learn its order ticket thoroughly on demo: stop vs limit vs stop-limit, good-till-cancelled, trailing stops, and what happens to orders over the weekend.
4. Download statements monthly for your journal and tax records (→ 17, → 18.27).

**Why it's good:** Direct access to features and exact costs; fewer moving parts than bridging third-party software.

**Why it's bad / risks:** Proprietary platforms make it harder to move your research or bots elsewhere. Some show "indicative" charts built from the broker's own quotes, which can differ from the market at news times.

**Expert notes:** Futures traders who need depth of market and accurate volume tend to use exchange-data platforms (IBKR TWS, Sierra Chart, NinjaTrader, ⏳). For CFD traders, "volume" on a CFD chart is usually **tick volume** (the number of price updates), not traded ounces; it is a rough activity proxy only (→ 8).

**Related:** → 04 Brokers & costs · → 03 Instruments · → 8 Microstructure

---

## 18.5 — Which "gold price" am I looking at?

**Level:** 🔵 Beginner

**What it is:** There is no single gold price. The main ones are:
- **Spot XAU/USD** — the over-the-counter (OTC) London/global price for delivery in two business days; what most CFDs and charts show.
- **COMEX futures (GC)** — 100 oz contracts for future delivery; trade *above* spot by the "carry" (interest minus gold lease rate).
- **LBMA Gold Price** — a twice-daily benchmark auction in London (10:30 and 15:00 UK time) run by ICE Benchmark Administration (IBA).
- **Shanghai (SGE) and Indian prices** — local-currency prices including local premiums/discounts, taxes and duties.
- **ETF prices** (e.g. GLD, SGLN) — track gold minus fees, priced in their own currency and only during exchange hours.
- **Retail coin/bar prices** — spot plus dealer premiums.

**What it's used for:** Making sure your data, your chart and your trading instrument match. Mismatches create fake signals and fake backtest profits.

**How to use it:** Illustrative snapshot (not real prices):
1. Spot XAU/USD: $4,000.00.
2. Front COMEX future with ~3 months to expiry: ≈ $4,000 × (4% interest − 0% lease) × 0.25 years ≈ $40 premium → ~$4,040.
3. Your CFD broker quote: 3,999.70 / 4,000.10 (bid/ask; 0.40 spread).
4. LBMA PM price earlier that day: $3,995.50.
5. Before using any data, write down: instrument, venue, currency, time of each "close", and whether it's bid, ask, mid or last trade.

**Why it's good:** Understanding this saves you from the most common data mistakes (→ 18.32).

**Why it's bad / risks:** Mixing sources: e.g. testing on futures closes (US 17:00 ET settlement) but trading a CFD with a different daily close, or comparing an ETF to spot without accounting for fees and FX.

**Expert notes:** Spot-futures basis (the gap between them) can blow out in stress: in early 2020 and again during the 2024–25 tariff fears ⏳, COMEX futures traded unusually far above London spot and metal flowed to New York. Spikes in the basis are information in themselves (→ 2, → 9).

**Related:** → 2 Market structure · → 3 Instruments · → 18.13 Continuous futures · → 18.8 LBMA data

---

## 18.6 — Yahoo Finance & yfinance (GC=F)

**Level:** 🔵 Beginner

**What it is:** Yahoo Finance offers free delayed quotes and daily history. Gold symbols include **`GC=F`** (continuous front-month COMEX gold futures), **`MGC=F`** (micro gold), **`GLD`**/**`IAU`** (US ETFs), **`SGLN.L`**/**`IGLN.L`** (London-listed ETCs), **`GBPUSD=X`** and **`DX-Y.NYB`** (ICE dollar index). **yfinance** is an unofficial, open-source Python library that downloads this data.

**What it's used for:** Free daily data for learning, prototyping and long-horizon tests.

**How to use it:**
1. `pip install yfinance pandas`
2. Example:
```python
import yfinance as yf
px = yf.download("GC=F", start="2005-01-01", auto_adjust=False, progress=False)
close = px["Close"].squeeze()   # recent versions return multi-level columns
print(close.tail())
```
3. Save to disk immediately (→ 18.31) rather than re-downloading every run.
4. Sanity check: plot it, look for gaps, zero values and big jumps on roll dates.

**Why it's good:** Free, quick, decades of daily history, easy to combine with ETFs and FX.

**Why it's bad / risks:** It is **unofficial**: Yahoo can change or block access without notice. ⏳ During 2025 many users hit `YFRateLimitError` ("Too Many Requests") blocks, some lasting over a day, fixed only partly by library updates. `GC=F` is a *spliced* series that jumps when the front contract rolls (→ 18.13), so returns calculated across roll dates are partly fake. Intraday history is short. Yahoo's terms restrict commercial use.

**Expert notes:** Fine for research on daily trend or macro ideas. For anything you will trade, cross-check against a second source (e.g. broker history, → 18.11) and use the instrument you actually trade. Cache everything locally and record the download date, because Yahoo occasionally revises history.

**Related:** → 18.13 Continuous futures · → 18.24 Python stack · → 18.32 Data-quality pitfalls

---

## 18.7 — Stooq

**Level:** 🔵 Beginner

**What it is:** A Polish financial data site with long daily (and some intraday) histories for indices, FX, commodities and stocks, including `XAUUSD` and `XAUGBP` spot series and futures continuations.

**What it's used for:** A free second source to cross-check Yahoo, and long spot gold histories in USD and GBP.

**How to use it:**
1. Search the symbol on stooq.com (e.g. `xauusd`) and use the download link at the bottom of the history page.
2. ⏳ As of 2026 Stooq requires an **API key** for CSV downloads (obtained on the site via a CAPTCHA page) and enforces a daily request quota; older code such as `pandas_datareader`'s Stooq reader fails with a parsing error without it. Expect this to change again.
3. Compare its closes with Yahoo/broker data: daily spot closes will differ slightly because of different cut-off times.

**Why it's good:** Long histories, spot gold in several currencies, simple CSV format.

**Why it's bad / risks:** Unofficial, little documentation of methodology or close times; access rules have changed without formal notice. Not licensed for commercial redistribution.

**Expert notes:** Use Stooq as a *validator*, not a sole source. If two free sources disagree by more than a few dollars on many days, find out why (time-zone cut-off, bid vs mid, or a bad print).

**Related:** → 18.6 Yahoo Finance · → 18.16 Gold in GBP · → 18.32 Data-quality pitfalls

---

## 18.8 — LBMA Gold Price data & licensing

**Level:** 🟡 Intermediate

**What it is:** The **LBMA Gold Price** is the main global gold benchmark, set by electronic auctions at 10:30 and 15:00 London time, administered by **ICE Benchmark Administration (IBA)**, in USD with GBP and EUR conversions. It replaced the old "London Gold Fix" in 2015.

**What it's used for:** Valuing ETFs, central-bank reserves, contracts and long historical studies (data go back decades). It is the "official" daily gold price in many contracts and tax/valuation contexts.

**How to use it:**
1. Free display: the LBMA website shows the latest prices with a delay (as of late 2025, the most recent daily price on the next working day, plus chart data). ⏳
2. ⏳ From the week of 24 November 2025, LBMA moved its historic benchmark tables to its Members' Portal. In March 2025 the World Gold Council removed historical LBMA price data from gold.org at IBA's request, and FRED deleted its LBMA gold series back in January 2022 (e.g. `GOLDPMGBD228NLBM`). Old code and tutorials that use those sources now break.
3. Legitimate routes for history: IBA (theice.com publishes some delayed data free), licensed vendors (Bloomberg, LSEG/Refinitiv, FactSet, Fastmarkets, etc.), or a licence from IBA for commercial use.
4. For personal research, a spot XAU/USD daily series (→ 18.7, → 18.10) is usually close enough. Use the LBMA price where your study or contract specifically requires it.

**Why it's good:** Transparent, regulated (UK Benchmarks Regulation), consistent long history.

**Why it's bad / risks:** Only two prints a day, so not suitable for intraday work. Licensing is tight: using it in a product, a fund or a published tool requires an IBA licence.

**Expert notes:** The benchmark has history: the old fix was the subject of manipulation cases (Barclays was fined £26m by the FCA in 2014 over a trader's conduct around the fix). Auction transparency reports (volumes, participants, imbalance) are published by IBA and can be studied. → 15

**Related:** → 2 Market structure (LBMA) · → 18.33 Licensing · → 15 History & case studies

---

## 18.9 — Nasdaq Data Link & other free aggregators

**Level:** 🟡 Intermediate

**What it is:** **Nasdaq Data Link** (formerly Quandl) is a data marketplace with an API. It used to host free LBMA gold datasets (`LBMA/GOLD`) widely used in tutorials. Other aggregators include DBnomics, the World Bank "Pink Sheet" (monthly commodity prices), the IMF's data portal, and the Bank of England's database.

**What it's used for:** Programmatic access to many economic and commodity datasets with one API key.

**How to use it:**
1. Create a free account and API key; check whether a dataset is free or premium before building on it.
2. ⏳ Treat any free LBMA history on aggregators as possibly withdrawn: after IBA tightened licensing in 2025, gold.org removed its history and DBnomics publicly removed its LBMA datasets. Verify the dataset is still live and licensed.
3. For a long, free, low-frequency gold series, the **World Bank Pink Sheet** (monthly averages, decades long) is useful for macro studies.
4. The **Bank of England database** gives GBP/USD and UK rates; the **ONS** gives UK inflation (CPI/CPIH).

**Why it's good:** One API, many datasets, consistent formats.

**Why it's bad / risks:** Datasets get deprecated or go premium; tutorials age badly. Monthly averages hide intramonth moves, so they're unsuitable for trading rules.

**Expert notes:** Keep a "data inventory" file: source, URL/API endpoint, licence, last verified date. When a source disappears (as LBMA history did), you will know exactly what to replace.

**Related:** → 18.8 LBMA data · → 18.14 FRED · → 18.33 Licensing

---

## 18.10 — Dukascopy tick & intraday data

**Level:** 🟡 Intermediate

**What it is:** Dukascopy, a Swiss bank/broker, offers a free **Historical Data Export** tool on its website (CSV from tick-by-tick to monthly bars) and a Historical Data Manager in its JForex platform. It covers XAU/USD and other spot metals. Community tools (e.g. `dukascopy-node`, Python/Elixir downloaders) automate bulk downloads.

**What it's used for:** Free bid/ask tick data and minute bars for testing intraday and session-based gold strategies (→ 8, → 10).

**How to use it:**
1. Use the web export or a downloader for `XAUUSD`, choosing bid *and* ask (so you can model spread) and UTC time.
2. Store as Parquet (→ 18.31); one year of gold ticks can be hundreds of megabytes.
3. Resample ticks to 1-minute or 5-minute bars in pandas; keep the spread column.
4. Example check: if the median London-hours spread in the data is $0.20 but your broker's typical spread is $0.35, add the difference as a cost in your backtest.

**Why it's good:** Rare free source of real bid/ask quotes, good for modelling spread and session behaviour.

**Why it's bad / risks:** It is *one dealer's* quote stream, not the whole market. Spreads, quiet-hour behaviour and spikes may differ from your broker. Gaps and outages exist; volume fields are not exchange volume.

**Expert notes:** For serious intraday research, compare Dukascopy with your broker's own tick export and, ideally, CME futures data. If a strategy only works on one feed, it is probably exploiting a feed quirk, not the market.

**Related:** → 8 Sessions & microstructure · → 11 Backtesting · → 18.32 Data-quality pitfalls

---

## 18.11 — Broker data & broker APIs as data sources

**Level:** 🟡 Intermediate

**What it is:** Your broker's own price history, from platform exports (MT5, cTrader) or APIs (IG, IBKR, OANDA, Capital.com — see → 19.10–19.14). This is the price stream you actually trade on, including the broker's spread and quirks.

**What it's used for:** Final validation of strategies, cost modelling, and live signals for bots.

**How to use it:**
1. Export the longest history available on your broker for XAUUSD (MT5: Symbols → Bars/Ticks → Export).
2. Check limits: e.g. IG's API documentation lists a weekly cap on historical data points per app (10,000 per week by default, as of the Labs FAQ ⏳); IBKR has pacing limits on historical requests.
3. Compare broker daily closes with an independent source (→ 18.6/18.7) and note the close time (many CFD servers close the day at 17:00 New York).
4. Re-run your backtest on broker data; if the edge shrinks a lot, costs and timing are probably the cause.

**Why it's good:** Most realistic data for *your* fills; essential for bots.

**Why it's bad / risks:** Histories are often short and may be rebuilt or revised; demo and live feeds can differ; brokers rarely publish methodology. Terms usually forbid redistribution.

**Expert notes:** Log the live quotes your bot receives and the fills you get. After a few months, that log is the best cost dataset you will ever have (→ 19.23, → 19.26).

**Related:** → 19.10 Broker APIs · → 04 Trading costs · → 18.10 Dukascopy

---

## 18.12 — Paid & professional data vendors

**Level:** 🟠 Advanced

**What it is:** Commercial sources ⏳ (as of late 2026; names and prices change):
- **Terminals:** Bloomberg, LSEG Workspace (ex-Refinitiv Eikon), FactSet — thousands of pounds a year; full LBMA, OTC, options, flows and news.
- **Futures data:** CME DataMine (official CME historical data), Databento, Norgate Data (end-of-day futures with continuous contracts), Barchart.
- **API vendors:** Massive (the new name of **Polygon.io** since 30 October 2025; old `api.polygon.io` endpoints kept working for a transition period), EODHD, Tiingo, Twelve Data, Alpha Vantage, Finnhub.
- **Specialist:** Metals Focus, Heraeus/other refiners' reports, WGC data (mostly free, → 18.19).

**What it's used for:** Clean, licensed, long histories; intraday futures; options volatility; professional news.

**How to use it:**
1. Define needs: instrument (spot, futures, ETF), frequency, history length, redistribution needs.
2. Use free trials to check gaps, roll methods and close times against free data.
3. For a daily systematic gold/futures strategy, an end-of-day futures source with proper continuous contracts (e.g. Norgate-type products) is usually the best value.
4. Only buy tick-level futures data if you are testing intraday strategies that need it.

**Why it's good:** Fewer errors, documentation, support, and legal clarity.

**Why it's bad / risks:** Costs add up and do not improve a weak idea. Retail plans often prohibit sharing or commercial use. Coverage of OTC spot gold in cheaper API products is uneven; many focus on US stocks.

**Expert notes:** Professionals pay mainly for *point-in-time* correctness (what was known at the time), corporate-action and roll handling, and support. For a gold trader, CME futures data plus a decent spot feed covers most needs.

**Related:** → 18.13 Continuous futures · → 18.33 Licensing · → 11 Backtesting

---

## 18.13 — Continuous futures & roll adjustment

**Level:** 🟠 Advanced

**What it is:** Futures expire, so a long history must stitch contracts together into a **continuous series**. Methods:
- **Unadjusted (spliced):** just join front months — creates artificial jumps at each roll (Yahoo's `GC=F` behaves like this).
- **Back-adjusted ("Panama"):** shift past prices by the price gap at each roll so returns are realistic, but old price *levels* become fictional (can even go negative in other markets).
- **Ratio-adjusted:** multiply past prices by the ratio at the roll; preserves percentage returns.

**What it's used for:** Accurate backtests of futures strategies and correct return calculations.

**How to use it:**
1. Example: on the roll date the Dec contract closes at 4,000 and Feb at 4,028 (the gap is mostly interest carry).
2. Unadjusted series jumps +28 (+0.7%) overnight — a fake gain.
3. Back-adjust: add 28 to every earlier Dec price. Ratio-adjust: multiply every earlier price by 4,028/4,000 = 1.007.
4. Use adjusted series for *signals and returns*; use the actual contract prices for *position sizing and stop levels*.
5. Pick a consistent roll rule (e.g. roll when the next contract's open interest exceeds the front's, or a fixed number of days before first notice day).

**Why it's good:** Removes systematic fake returns. In gold the carry is positive, so an unadjusted series overstates long returns at every roll.

**Why it's bad / risks:** Back-adjusted levels can't be used for "round number" or historical-level analysis. Different roll rules give slightly different histories.

**Expert notes:** Gold's active months on COMEX are Feb, Apr, Jun, Aug, Oct, Dec. A spot CFD's overnight financing plays the role of the futures roll cost; a fair comparison between CFD and futures backtests must include both (→ 4 costs).

**Related:** → 3 Instruments (futures) · → 18.6 yfinance · → 18.32 Data-quality pitfalls

---

## 18.14 — FRED: real yields (DFII10) & rates

**Level:** 🟡 Intermediate

**What it is:** **FRED** (Federal Reserve Economic Data, St. Louis Fed) is a free database of US and international economic series with a simple download and an API. Key gold-related series:
- **`DFII10`** — 10-year Treasury Inflation-Indexed (TIPS) yield, the standard "real yield" measure (→ 5).
- **`DGS10`** — 10-year nominal Treasury yield.
- **`T10YIE`** — 10-year breakeven inflation (nominal minus real).
- **`DFF`/`EFFR`**, **`SOFR`** — overnight rates; **`CPIAUCSL`** — US CPI.
- **`DTWEXBGS`** — Fed's nominal broad dollar index (→ 18.15).

**What it's used for:** Studying gold's relationship with real yields, inflation expectations and policy rates.

**How to use it:**
1. Browser: search the code at fred.stlouisfed.org and click Download.
2. Python without an API key:
```python
import pandas as pd
ry = pd.read_csv("https://fred.stlouisfed.org/graph/fredgraph.csv?id=DFII10",
                 index_col=0, parse_dates=True, na_values=".").squeeze()
```
3. Align to gold data on dates, forward-fill only small holiday gaps, and remember FRED dates are US business days.
4. Example reading: if DFII10 rises from 1.80% to 2.30% (+50 basis points) while gold also rises, the classic inverse relationship is not holding — a regime signal worth noting (→ 5).

**Why it's good:** Free, official, well-documented; FRED's ALFRED tool keeps *vintage* (as-first-published) data for revised series.

**Why it's bad / risks:** Daily series are published with a lag of a day or so; using today's value in a backtest at today's close is look-ahead (→ 11). Macro series like CPI are revised — use ALFRED vintages for honest tests.

**Expert notes:** The gold–real-yield link was strong for roughly 2006–2021 and then weakened sharply from 2022 as central-bank buying rose (→ 5, → 22.21). Never hard-code a relationship; measure it on rolling windows.

**Related:** → 5 Fundamental drivers · → 6 Economic calendar · → 18.15 The dollar

---

## 18.15 — The dollar: DXY vs the Fed's broad dollar index

**Level:** 🟡 Intermediate

**What it is:** The **DXY** (ICE US Dollar Index) measures the dollar against six currencies, with the euro about 58% of the weight. The Fed's **Nominal Broad US Dollar Index (`DTWEXBGS`)** covers many more trading partners, weighted by trade.

**What it's used for:** Gold is priced in dollars, so a stronger dollar tends to coincide with weaker dollar-gold (→ 5). Traders watch DXY intraday.

**How to use it:**
1. Intraday/real-time: `TVC:DXY` on TradingView, `DX-Y.NYB` on Yahoo, or ICE dollar index futures (`DX`).
2. Long-run research: FRED `DTWEXBGS` (free, daily, from 2006) — DXY itself is an ICE product and is not distributed on FRED.
3. Compute rolling 60-day correlations of daily returns between gold and the dollar measure; a typical value is negative, but it varies a lot.
4. For a UK trader, also track **GBP/USD**: your sterling P&L depends on it (→ 18.16).

**Why it's good:** Separates "dollar moves" from "gold moves": if DXY falls 1% and gold rises 1%, gold did not really rise in non-dollar terms.

**Why it's bad / risks:** DXY is euro-heavy and ignores China; it can mislead in Asia-driven gold moves. Correlations break, especially in crises when both gold and the dollar can rise together as havens.

**Expert notes:** Check gold in several currencies (EUR, GBP, JPY, CNY). A rally that shows in every currency is a "gold" move; one that only appears in USD is mostly a dollar move. → 14

**Related:** → 5 Fundamental drivers · → 14 Related markets & FX · → 18.16 Gold in GBP

---

## 18.16 — Gold in GBP & currency conversion

**Level:** 🔵 Beginner

**What it is:** **XAU/GBP** = price of one troy ounce in pounds. It equals XAU/USD ÷ GBP/USD. Your account currency, tax records (→ 17) and real wealth are in pounds.

**What it's used for:** Measuring your actual return as a UK investor, sizing positions in GBP, and handling the currency exposure in USD-denominated products.

**How to use it:**
1. Example: XAU/USD = $4,000; GBP/USD = 1.33 → XAU/GBP = 4,000 ÷ 1.33 ≈ £3,007.52.
2. If gold rises 5% to $4,200 but GBP/USD rises to 1.40, XAU/GBP = 4,200 ÷ 1.40 = £3,000 — a small loss in pounds despite the dollar gain.
3. Sources: Stooq `XAUGBP`, TradingView `OANDA:XAUGBP`, or compute from consistent-time XAU/USD and GBP/USD closes (same timestamp!).
4. For CFDs priced in USD on a GBP account, check how and when the broker converts P&L (some convert each trade at a spread, which is a hidden cost).

**Why it's good:** Shows true performance and helps you decide whether to hedge currency (e.g. GBP-hedged gold ETCs exist ⏳).

**Why it's bad / risks:** Dividing closes taken at different times (e.g. a New York gold close by a London FX close) creates noise and fake signals.

**Expert notes:** Historically, sterling gold has often done well in UK-specific stress (e.g. after the 2016 EU referendum, when GBP fell sharply). For tax, HMRC wants gains computed in sterling using the exchange rates at acquisition and disposal (→ 17).

**Related:** → 17 UK tax · → 14 FX · → 18.31 Time zones

---

## 18.17 — COT data sources

**Level:** 🟡 Intermediate

**What it is:** The CFTC's weekly **Commitments of Traders (COT)** report shows positions in US futures by trader category. For COMEX gold (CFTC market code **088691**), the **Disaggregated** report splits traders into producer/merchant, swap dealers, **managed money** (hedge funds/CTAs) and other reportables (→ 9).

**What it's used for:** Gauging speculative positioning: crowded longs or shorts by managed money.

**How to use it:**
1. Release timing: normally **Friday 15:30 US Eastern** (20:30 UK in winter), showing positions as of the **previous Tuesday**. Federal holidays delay it a day or two; ⏳ the 2025 US government shutdown halted publication from 1 October to 12 November 2025 and then the backlog was released.
2. Sources: cftc.gov (current and historical files), the CFTC public reporting API (Socrata), the Python `cot_reports` package, and free chart sites (Barchart, Tradingster ⏳).
3. Compute managed-money net long = longs − shorts, and express it as a percentile of the past 3 years.
4. Example: net long 180,000 contracts × 100 oz = 18 million oz ≈ 560 tonnes (18,000,000 ÷ 32,150.7 oz per tonne ≈ 560).
5. In backtests, the data is only *usable* from Friday evening, not Tuesday.

**Why it's good:** Free, long history, official.

**Why it's bad / risks:** Weekly and 3 days stale; only US futures (much of gold trading is OTC London and Shanghai); categories are imperfect. Extremes can persist for months.

**Expert notes:** Evidence that COT extremes predict gold returns is mixed and weak on its own; it works better as context alongside trend and ETF flows (→ 9, → 22.21).

**Related:** → 9 Positioning & flow data · → 18.18 ETF holdings · → 11 Backtesting (look-ahead bias)

---

## 18.18 — ETF holdings data sources

**Level:** 🟡 Intermediate

**What it is:** Physically backed gold ETFs publish how much metal they hold. Changes in holdings show investor flows (→ 9).

**What it's used for:** Tracking Western investment demand; spotting divergences (price rising while ETF holdings fall suggests other buyers, e.g. central banks or Asia).

**How to use it:**
1. **SPDR Gold Shares (GLD)**: daily tonnes held, downloadable from spdrgoldshares.com ⏳.
2. **iShares (IAU, SGLN/IGLN)**: holdings and **bar lists** on issuer sites.
3. **WGC Goldhub** (→ 18.19): global holdings and flows for 100+ products, updated weekly and monthly, with monthly Excel downloads usually within a week of month-end ⏳.
4. Example: GLD holdings rise from 900 t to 915 t in a month = +15 t ≈ 482,000 oz (15 × 32,150.7); at $4,000 that is ≈ $1.93bn of buying.
5. Chart holdings change vs price change over 1–3 months.

**Why it's good:** Near-real-time, transparent view of an important demand source.

**Why it's bad / risks:** ETFs are only one part of demand; Asian and central-bank buying can dominate. Holdings figures are reported after the fact (end of day), so avoid look-ahead in tests.

**Expert notes:** In 2022–2024 gold rose while Western ETFs saw net outflows for long stretches — a classic example of a once-useful indicator losing explanatory power as the marginal buyer changed (→ 22.28).

**Related:** → 9 Positioning & flow · → 18.19 Goldhub · → 5 Drivers

---

## 18.19 — World Gold Council Goldhub

**Level:** 🔵 Beginner

**What it is:** **Goldhub** (gold.org/goldhub) is the World Gold Council's free data and research portal: quarterly *Gold Demand Trends* (jewellery, technology, investment, central banks, supply), central-bank reserves, ETF flows, gold prices in many currencies (with LBMA history now limited ⏳), mine production, recycling, and research on gold as an asset.

**What it's used for:** Understanding the big supply/demand picture and getting reliable aggregated data.

**How to use it:**
1. Read *Gold Demand Trends* each quarter (released a few weeks after quarter-end ⏳).
2. Download monthly ETF flows and central-bank statistics.
3. Use the WGC "Gold Return Attribution Model" and research notes to understand driver frameworks, while remembering who publishes them.
4. Cross-check big claims with other sources (Metals Focus, central-bank IMF filings).

**Why it's good:** Free, authoritative compilations, good charts, clear methodology notes.

**Why it's bad / risks:** The WGC is funded by gold miners and promotes gold demand; its research is careful but not neutral on "should you own gold". Quarterly data is too slow for trading timing. "OTC and other" demand figures are partly a balancing item.

**Expert notes:** The WGC's estimates of central-bank buying include unreported purchases inferred from trade data; treat precise tonnages as estimates. Use Goldhub for *regime* understanding (→ 5, → 22), not for entries.

**Related:** → 2 Market structure · → 5 Drivers · → 9 Flow data · → 18.18 ETF holdings

---

## 18.20 — Exchange & physical-market data (CME, SGE, India, vaults)

**Level:** 🟠 Advanced

**What it is:** Data from the places gold physically and financially trades:
- **CME/COMEX:** daily volume and open interest by contract, the Daily Bulletin, options data, and **warehouse stocks** (registered and eligible ounces in COMEX vaults).
- **LBMA:** monthly London vault holdings (published with a lag ⏳) and LBMA trade data (via vendors).
- **Shanghai Gold Exchange (SGE):** Shanghai Gold Benchmark price, withdrawals (a proxy for Chinese demand), and the **Shanghai premium** over London.
- **India:** domestic prices vs import parity → **premium/discount** (reported by Reuters and dealers).

**What it's used for:** Reading physical tightness or slack: high Shanghai premiums and big SGE withdrawals suggest strong Chinese demand; collapsing Indian discounts show weak demand; surging COMEX registered stocks suggest arbitrage flows (→ 2, → 9).

**How to use it:**
1. Track a weekly table: COMEX registered oz, Shanghai premium ($/oz), Indian premium/discount, ETF tonnes.
2. Example premium: SGE price ¥960/gram, USD/CNY 7.10, London spot $4,000. Convert SGE: ¥960 × 31.1035 g/oz ÷ 7.10 ≈ $4,205.5/oz. Premium ≈ $205.5 ≈ 5.1%. Remember part of a premium can be VAT/costs, so compare it with its own history.
3. Note release times and lags for each.

**Why it's good:** Gives context that pure price charts miss.

**Why it's bad / risks:** Fragmented, partly paid, partly in Chinese, and easy to over-interpret. Timing value for short-term trades is low.

**Expert notes:** Professionals watch the EFP (exchange for physical: COMEX future vs London spot) and lease rates for stress. Retail access to lease-rate data is limited now that GOFO is no longer published; use vendor data or news reports.

**Related:** → 2 Market structure · → 9 Positioning & flow · → 15 Case studies

---

## 18.21 — News sources

**Level:** 🔵 Beginner

**What it is:** Where gold-moving information appears:
- **Wire services:** Reuters, Bloomberg, Dow Jones — fastest, mostly paywalled; free headlines via apps and sites.
- **Financial press:** Financial Times, Wall Street Journal, The Economist.
- **Gold-specific:** Kitco (prices plus news and a lot of commentary), Mining.com, WGC research, refiners' reports (e.g. Heraeus ⏳).
- **Primary sources:** Federal Reserve statements and minutes, US BLS/BEA releases, Bank of England, ECB, PBoC reserve data, CFTC.
- **Social media:** X/Twitter, Telegram — fast but unreliable.

**What it's used for:** Understanding *why* the market moved, and knowing what is scheduled.

**How to use it:**
1. Use primary sources for data and policy (read the actual Fed statement, not a summary).
2. Use one wire service for speed and one quality paper for analysis.
3. Separate *reporting* (what happened) from *commentary* (someone's view, often by people selling gold or services).
4. Keep a news log next to your trade journal.

**Why it's good:** Informed traders avoid trading blindly into events and understand regime changes.

**Why it's bad / risks:** Retail traders receive news *after* algorithms have priced it (→ 22.18). Commentary sites and YouTubers often have commercial incentives (bullion dealers, newsletters).

**Expert notes:** Machine-readable news feeds and low-latency data releases are professional tools; retail cannot win a speed race on headlines. Your news edge, if any, is *interpretation over days/weeks*, not seconds.

**Related:** → 18.22 How to treat headlines · → 6 Economic calendar · → 16 Scams

---

## 18.22 — How to treat headlines

**Level:** 🔵 Beginner

**What it is:** A set of habits for reading market headlines like "Gold rises as dollar slips on rate-cut bets" without being misled.

**What it's used for:** Avoiding narrative traps and impulsive trades.

**How to use it:**
1. **Most headlines are after-the-fact explanations.** Journalists must attach a reason to every move. The same cause ("safe-haven demand") gets used for up and down days.
2. **Check the size:** a "surge" of 0.4% is noise for gold (daily moves of 1% are routine; → 7 volatility).
3. **Ask "is this new?":** if it was expected (e.g. a fully priced Fed cut), the price reaction is driven by the *surprise* versus expectations, not the event.
4. **Look for primary data:** read the actual number vs consensus on the calendar (→ 18.23).
5. **Beware anonymous "sources say" stories and unverified social posts;** wait for confirmation.
6. **Never trade a headline you saw more than a few seconds after it hit wires** if your plan is to "beat the market" to it.

**Why it's good:** Protects you from chasing and from false confidence in "reasons".

**Why it's bad / risks:** Over-cynicism can make you ignore genuine regime shifts (e.g. sanctions on reserves in 2022 changing central-bank behaviour).

**Expert notes:** Professionals focus on *positioning plus surprise*: a hawkish surprise when everyone is long gold hurts more than when positioning is light (→ 9). Fake headlines and deepfake "official" statements are a growing risk; verify on official sites.

**Related:** → 18.21 News sources · → 13 Psychology · → 6 Event trading

---

## 18.23 — Economic calendars

**Level:** 🟢 Zero

**What it is:** A schedule of upcoming data releases and events (US jobs report, CPI, FOMC decisions, Fed chair speeches, UK data, PMIs), showing time, previous value, consensus forecast and actual result.

**What it's used for:** Avoiding being blindsided by volatility, planning trades and position size around events (→ 6).

**How to use it:**
1. Sources ⏳: Forex Factory, Investing.com, TradingEconomics, Myfxbook, broker calendars; and *official* release calendars (BLS, BEA, Federal Reserve FOMC calendar, ONS, Bank of England).
2. Set the calendar to **UK time** (watch the weeks in March/October/November when US and UK clocks change on different dates and US releases shift by an hour for UK traders).
3. Filter to high-impact USD events plus big global ones (FOMC, US CPI, Non-Farm Payrolls, PCE, US GDP).
4. Example: US CPI at 08:30 ET = 13:30 UK in winter (12:30 when the US has changed clocks but the UK hasn't). Plan: no new trades from 13:15, spreads may widen.

**Why it's good:** The cheapest risk tool there is.

**Why it's bad / risks:** Third-party calendars sometimes have wrong times or stale consensus; consensus numbers vary by source. Unscheduled events (geopolitics, tariffs) are not on calendars.

**Expert notes:** Record the *surprise* (actual − consensus, scaled by its historical standard deviation) for each event and gold's reaction in your journal; over time you learn which releases actually move gold now (→ 6).

**Related:** → 6 Economic calendar & event trading · → 18.21 News · → 8 Sessions

---

## 18.24 — Python core stack (pandas, numpy, yfinance)

**Level:** 🟡 Intermediate

**What it is:** Python is the standard free language for trading research. Core libraries: **pandas** (time-series tables), **numpy** (fast maths), **matplotlib/plotly** (charts), **yfinance** (→ 18.6), **requests** (APIs), **scipy/statsmodels** (statistics), **pyarrow** (Parquet files), **Jupyter** (notebooks).

**What it's used for:** Downloading and cleaning data, testing rules, computing statistics, and building bots (→ 19).

**How to use it:**
1. Install Python 3.11+ and create a virtual environment (`python -m venv .venv`).
2. Minimal trend test (daily data, illustrative only):
```python
import pandas as pd, numpy as np, yfinance as yf
c = yf.download("GC=F", start="2005-01-01", progress=False)["Close"].squeeze()
ret = c.pct_change()
signal = (c > c.rolling(200).mean()).astype(int).shift(1)  # decide at close, hold next day
cost = 0.0002 * signal.diff().abs()                          # ~2bp per change, illustrative
strat = (signal * ret - cost).dropna()
ann = strat.mean() * 252; vol = strat.std() * np.sqrt(252)
print(f"Ann. return {ann:.1%}, vol {vol:.1%}, Sharpe {ann/vol:.2f}")
```
3. Note the `.shift(1)`: without it you trade on information you didn't have yet (look-ahead, → 11).
4. Compare with buy-and-hold over the same dates, and with roll-adjusted data (→ 18.13) — this sketch uses an unadjusted series and is not a valid final test.

**Why it's good:** Free, flexible, reproducible; huge community and libraries.

**Why it's bad / risks:** Easy to write subtle bugs (look-ahead, misaligned dates, survivorship). AI-generated code can contain them too — read every line.

**Expert notes:** Version-control your research (git), pin library versions, and write small tests for your functions (e.g. "signal at day t uses only data up to t"). Reproducibility is what separates research from storytelling.

**Related:** → 11 Backtesting · → 18.25 Backtesting libraries · → 19.30 Testing pipeline

---

## 18.25 — Backtesting libraries (vectorbt & friends)

**Level:** 🟠 Advanced

**What it is:** Frameworks that handle the mechanics of simulating trades:
- **vectorbt** — very fast vectorised testing on pandas/numpy, good for parameter sweeps; the open-source version is maintained more slowly and a paid **vectorbt PRO** exists ⏳.
- **backtesting.py** — simple, readable, event-style for single instruments.
- **backtrader** — older, flexible event-driven framework (limited maintenance ⏳).
- **zipline-reloaded**, **LEAN/QuantConnect** (cloud and local, multi-asset), **NautilusTrader** (event-driven, research-to-live).

**What it's used for:** Faster, more standardised testing, including position sizing, stops and costs.

**How to use it:**
1. Start with your own 20-line pandas test (→ 18.24) so you understand the maths.
2. Recreate it in a library; results should match closely. If not, find the difference (fill timing, costs).
3. Use parameter sweeps sparingly and look at the *whole surface*: a good idea works across a broad range of lookbacks (e.g. 100–250 days), not just at 187.
4. Then do walk-forward / out-of-sample testing (→ 11).

**Why it's good:** Saves time, reduces mechanical bugs, adds metrics and reports.

**Why it's bad / risks:** Fast sweeping makes **overfitting** effortless: test 10,000 combinations and some will look great by luck (→ 22.27). Library defaults (fills on close, zero costs) are often unrealistic.

**Expert notes:** Record every test you run, not just the winners; the number of trials is needed to judge significance (deflated Sharpe ratio, → 22.27). For gold, a daily-bar framework is sufficient for most retail-viable strategies.

**Related:** → 11 Backtesting & quant research · → 22.26 How long to prove an edge · → 18.24 Python

---

## 18.26 — Spreadsheets

**Level:** 🟢 Zero

**What it is:** Excel, Google Sheets or LibreOffice Calc. Google Sheets has `GOOGLEFINANCE()` for some prices (coverage of spot gold is limited/unreliable ⏳; ETFs such as GLD work better), and Excel has data types and Power Query for importing CSVs.

**What it's used for:** Position sizing calculators, trade journals, simple backtests of daily rules, tax records.

**How to use it:**
1. Build a **position-size sheet:** inputs account £10,000, risk 1% = £100, stop distance $30/oz, GBP/USD 1.33 → risk per oz in £ = 30 ÷ 1.33 = £22.56 → size = 100 ÷ 22.56 ≈ 4.4 oz → 0.04 lot on a 100-oz-per-lot CFD (round *down*).
2. Build a **journal** with date, instrument, direction, entry, stop, target, size, fees, financing, exit, R-multiple, notes (→ 18.27).
3. For a simple moving-average test, put dates and closes in columns, add `=AVERAGE()` windows, signals and returns — and check the signal uses the *previous* row.

**Why it's good:** Transparent, everyone can use it, great for learning the arithmetic.

**Why it's bad / risks:** Error-prone at scale (copy-paste mistakes, wrong cell ranges), slow for big data, hard to audit. Famous professional spreadsheet errors have cost billions.

**Expert notes:** Use spreadsheets for calculators and journals; move research to code once you test more than one or two rules. Lock formula cells and keep a "checks" tab that recalculates totals two ways.

**Related:** → 12 Position sizing · → 18.27 Journaling · → 17 Tax records

---

## 18.27 — Journaling tools

**Level:** 🔵 Beginner

**What it is:** A trade journal records every trade, the reason, the plan and the outcome. Tools range from a spreadsheet or Notion to dedicated apps ⏳ (e.g. Edgewonk, TraderSync, Tradervue, TradeZella), many of which import MT4/MT5 or broker statements.

**What it's used for:** Measuring your real performance (win rate, average R, expectancy, costs) and spotting behavioural mistakes (→ 13).

**How to use it:**
1. Log *before* entering: setup, reason, stop, target, size, risk in £, emotional state.
2. Log after exit: result, R-multiple, whether you followed the plan, screenshot.
3. Weekly: compute expectancy = (win% × avg win) − (loss% × avg loss). Example: 40% × 2.0R − 60% × 1.0R = +0.2R per trade.
4. Monthly: break results down by setup, session, and day of week; include financing and spread costs.

**Why it's good:** The journal is your own dataset — the only honest evidence of whether *you* have an edge (→ 22.26).

**Why it's bad / risks:** Paid apps can become a distraction; auto-imports miss the "why" and your emotions. Cherry-picking (not logging bad trades) makes journals useless.

**Expert notes:** Professional desks review trades against a pre-written plan and measure "plan adherence" separately from P&L. A losing trade taken according to plan is a good trade; a winning trade outside the plan is a warning sign.

**Related:** → 13 Psychology · → 20 Routines & SOPs · → 22.26 How long to prove an edge

---

## 18.28 — Alerts

**Level:** 🔵 Beginner

**What it is:** Automated notifications when a condition is met: price crosses a level, an indicator signals, an economic release is due, or a position's loss reaches a threshold.

**What it's used for:** Watching gold without staring at screens, which reduces over-trading and emotional decisions.

**How to use it:**
1. **Platform alerts:** TradingView (price, indicator, strategy; push/email/webhook), MT5 (alerts plus push notifications to the MetaTrader mobile app via MetaQuotes ID), broker apps.
2. **DIY:** a small Python script that polls data and sends a Telegram or email message (keep secrets out of code, → 19.29).
3. Example: an alert when XAUUSD daily closes above the 200-day average; an alert at 13:15 UK on US CPI days; an alert if account equity falls 3% in a day.
4. Write what you will *do* when each alert fires, in advance.

**Why it's good:** Reduces screen time and impulsive trading; foundation for automation (→ 19.4).

**Why it's bad / risks:** Too many alerts become noise; intraday price alerts on spot feeds can trigger on brief spikes; alerts may fail silently (expired, plan limits, phone notifications off).

**Expert notes:** Use *close-based* alerts for strategies defined on closes to avoid wick noise. Test alerts monthly and have a "heartbeat" alert that tells you the system is still alive (→ 19.28).

**Related:** → 18.2 TradingView · → 19.16 Webhooks · → 20 Routines

---

## 18.29 — Screeners & dashboards

**Level:** 🟡 Intermediate

**What it is:** Screeners filter many instruments by conditions; dashboards gather key numbers on one screen. For gold, a "screener" is mostly a cross-asset dashboard: gold in several currencies, silver, miners (GDX/GDXJ), gold/silver ratio, DXY, real yields, COT, ETF flows (→ 14).

**What it's used for:** A quick morning check of context (→ 20 routines) and spotting divergences.

**How to use it:**
1. TradingView watchlists and multi-chart layouts, or a Python/Streamlit/Excel dashboard.
2. Suggested rows: XAUUSD, XAUGBP, XAGUSD, gold/silver ratio, GDX/gold ratio, DXY, US 10-year nominal and real yields, VIX, current COT percentile, 1-month ETF flow.
3. Show each with 1-day, 1-week, 1-month change and a 1-year percentile.
4. Example divergence: gold +4% in a month while miners (GDX) −2% — worth investigating (miners' costs, equity sell-off), not an automatic signal.

**Why it's good:** Context in under five minutes; encourages consistent routines.

**Why it's bad / risks:** Too many numbers encourage storytelling and over-trading; a dashboard is not a strategy.

**Expert notes:** Keep the dashboard tied to your actual rules: every number on it should either feed a rule or a risk decision. Delete the rest.

**Related:** → 14 Related markets · → 20 Routines & checklists · → 9 Positioning

---

## 18.30 — VPS hosting

**Level:** 🟡 Intermediate

**What it is:** A **Virtual Private Server** is a rented computer in a data centre that runs 24/5, used to host MT5 EAs or Python bots so they don't depend on your home PC and broadband.

**What it's used for:** Running automation reliably (→ 19.31), lower latency to broker servers.

**How to use it:**
1. Options ⏳: MetaQuotes' built-in virtual hosting inside MT5 (monthly fee, easiest for EAs); broker-sponsored free VPS (usually with minimum balance/volume); general providers (Windows VPS for MT5; Linux VPS for Python).
2. Choose a location near your broker's servers (many UK/European brokers host in London/Slough data centres such as Equinix LD4/LD5; ask your broker).
3. Harden it: strong passwords, 2FA on the provider account, firewall, automatic updates, no remote desktop on default ports, separate user accounts.
4. Monitor it externally (heartbeat alerts, → 19.28).

**Why it's good:** Uptime, stability, and freedom from home power/internet failures.

**Why it's bad / risks:** Another monthly cost; a compromised VPS can expose broker credentials; latency gains are irrelevant for daily strategies.

**Expert notes:** For daily or 4-hour gold strategies, latency barely matters; reliability and monitoring do. Don't pay for "low-latency" marketing unless your backtests show cost sensitivity at the millisecond level — which retail strategies rarely survive anyway (→ 22.18).

**Related:** → 19.31 Hosting · → 19.29 Credential security · → 19.25 Disconnects

---

## 18.31 — Storing data: formats, timestamps & time zones

**Level:** 🟡 Intermediate

**What it is:** Rules for keeping data so it stays correct and reusable: file formats (CSV vs **Parquet**), timestamp conventions, and time zones (UTC vs London vs New York vs broker server time).

**What it's used for:** Avoiding silent misalignments between gold, FX, yields and events.

**How to use it:**
1. Store raw downloads untouched in a `raw/` folder with source and download date; write cleaned data to `clean/` as Parquet.
2. Store all intraday timestamps in **UTC**, and record what the timestamp means (bar open or bar close).
3. Know the "day" definition: futures settlement (COMEX ~13:30 ET settlement for gold ⏳), the CFD server daily close (often 17:00 New York), the London close, LBMA 15:00 London.
4. Example: a 1-hour bar stamped "13:00 UTC" may cover 13:00–14:00 (bar-open labelling) or 12:00–13:00 (bar-close labelling). A US CPI release at 13:30 UTC (winter) belongs to different bars depending on the convention.
5. Handle daylight saving: UK and US change clocks on different dates in spring and autumn.

**Why it's good:** Prevents subtle look-ahead and alignment bugs; makes research repeatable.

**Why it's bad / risks:** Ignoring this produces backtests that use the future (e.g. "buying at the London close" using a New York close price).

**Expert notes:** Professionals store "as-of" timestamps (when the data became available) separately from "event" timestamps. For COT, the event date was Tuesday and availability Friday 15:30 ET; from 16 Dec 2026 it is Monday data out Wednesday and Wednesday data out Friday, both at 15:30 ET ⏳.

**Related:** → 18.32 Data-quality pitfalls · → 11 Backtesting (look-ahead bias) · → 8 Sessions

---

## 18.32 — Data-quality pitfalls

**Level:** 🟠 Advanced

**What it is:** The ways data quietly lies. Main ones for gold:
1. **Roll jumps** in spliced futures (→ 18.13).
2. **Mixed instruments** (spot vs futures vs ETF vs CFD; → 18.5).
3. **Bad ticks/spikes:** a single erroneous print triggers stops in a backtest that never happened in reality (or did, at your broker only).
4. **Missing days/holidays** and forward-filled stale prices.
5. **Time-zone/close mismatches** (→ 18.31).
6. **Bid vs ask vs mid:** testing on mid prices ignores half the spread on each side.
7. **Revisions:** macro data and some price histories change after first publication.
8. **Look-ahead in joins:** merging a weekly COT value onto the Tuesday it refers to.
9. **Survivorship:** testing only gold miners that still exist today.
10. **Unit errors:** grams vs troy ounces vs tonnes (1 troy oz = 31.1035 g; 1 tonne = 32,150.7 oz), price in cents, lot sizes that differ by broker.

**What it's used for:** A checklist before trusting any backtest.

**How to use it:**
1. Plot every series; eyeball spikes and flat lines.
2. Compute daily returns; investigate any |return| > 5% for gold (they exist — e.g. the >8% fall on 30 January 2026 after the record high near $5,595 the day before ⏳ — but each should be explainable).
3. Count missing days vs an exchange calendar.
4. Compare two sources; investigate differences above a tolerance (e.g. $5).
5. Re-run the backtest after shifting all signals one extra day: if results collapse, your edge may come from timing artefacts.

**Why it's good:** Most "amazing" retail backtests die at this step, which is much cheaper than dying live.

**Why it's bad / risks:** Over-cleaning (removing real extreme days) makes strategies look safer than they are. Real crashes must stay in the data.

**Expert notes:** Keep a data-issues log. Professionals treat data engineering as most of the work; the model is the easy part.

**Related:** → 11 Backtesting · → 18.13 Continuous futures · → 22.27 Luck vs skill

---

## 18.33 — Licensing & terms of use

**Level:** 🟡 Intermediate

**What it is:** Data is usually owned and licensed. Personal, non-commercial use is often allowed; redistribution, publishing, or using data in a product, fund, signal service or app usually is not without a licence.

**What it's used for:** Staying legal if you share charts, sell signals, publish a tool or manage money.

**How to use it:**
1. Read the terms of each source you use; note "personal use only" restrictions.
2. Benchmarks such as the LBMA Gold Price require an IBA licence for use in financial products and valuation (→ 18.8).
3. Exchange real-time data (CME) has separate fees for professional vs non-professional users; declaring yourself correctly on broker data agreements matters ⏳.
4. If you plan to sell anything data-driven, budget for licensed data from day one.

**Why it's good:** Avoids legal letters and account closures; forces you to know your data's provenance.

**Why it's bad / risks:** Free-data tutorials ignore licensing; building a business on scraped data is fragile and may be unlawful.

**Expert notes:** The 2025 withdrawal of free LBMA history across several websites is a reminder that "free" depends on the owner's tolerance. Mark any dataset that could disappear as a risk in your research notes.

**Related:** → 18.8 LBMA data · → 19.33 Regulation · → 17 UK law

---

## 18.34 — A minimum viable stack (by budget)

**Level:** 🔵 Beginner

**What it is:** A suggested set of tools for each stage, so you spend money only when needed. Prices are rough and change ⏳.

**What it's used for:** Getting started without wasting money, and knowing when to upgrade.

**How to use it:**
1. **£0 — learning (months 0–6):** TradingView free; broker demo (MT5 or the broker's platform); FRED; WGC Goldhub; CFTC COT; Forex Factory/Investing.com calendar; Google Sheets journal; Python + pandas + yfinance with local caching.
2. **~£15–£60/month — testing seriously:** paid TradingView (more alerts, webhooks); a second data source (broker exports, Dukascopy for intraday); a journaling app if it helps you stay consistent.
3. **~£50–£150/month — automating a tested strategy:** VPS (→ 18.30); end-of-day futures data with proper roll handling if trading futures; monitoring/alerting (→ 19.28).
4. **£1,000s/year:** only for professionals or funded strategies (terminals, tick futures history).
5. Upgrade rule: write down the specific test or problem the new tool solves and the evidence that the cheaper tool failed.

**Why it's good:** Keeps fixed costs low relative to account size. On a £5,000 account, £50/month is 12% a year — a hurdle almost no strategy clears.

**Why it's bad / risks:** Under-investing in data quality can mislead research; balance cost with correctness.

**Expert notes:** Compute your *total cost of trading* each year: spreads + financing + commissions + data + software + VPS, as a percentage of capital. For small accounts, fixed tool costs often exceed trading costs and make long-term profitability almost impossible (→ 22.25).

**Related:** → 22.25 Costs · → 04 Brokers & costs · → 20 Routines
