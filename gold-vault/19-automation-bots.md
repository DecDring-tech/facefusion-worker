# 19 — Automation & Trading Bots

> How to automate gold trading safely: what automation is good and bad for, MetaTrader 5 Expert Advisors, the broker APIs available to UK traders (IG, Interactive Brokers, OANDA, Capital.com), TradingView webhooks, paper trading, the architecture of a bot that cannot blow up your account, and the operational details (disconnects, slippage, monitoring, key security, testing, regulation) that decide whether a bot survives contact with the live market.
> **Not financial advice.** A bot executes your rules faster and more consistently — including bad rules and bugs. Automation does not create an edge (→ 22), and a single coding mistake with leverage can lose more in minutes than a human would in months.

**Contents**
19.1 What automation is (and isn't) · 19.2 What automation is good for · 19.3 What automation is bad for · 19.4 Levels of automation · 19.5 MT5 Expert Advisors: overview · 19.6 MQL5 basics · 19.7 The MT5 Strategy Tester · 19.8 EA pitfalls specific to gold CFDs · 19.9 Why most bought EAs and "AI bots" fail · 19.10 Broker APIs for UK traders: overview · 19.11 IG REST & streaming API · 19.12 Interactive Brokers: TWS API & Web API · 19.13 OANDA v20 API · 19.14 Capital.com API · 19.15 Other routes: cTrader, FIX, futures platforms · 19.16 TradingView alerts → webhooks · 19.17 Paper trading & demo accounts · 19.18 Architecture of a safe bot · 19.19 The data layer · 19.20 The signal layer · 19.21 The risk layer · 19.22 The execution layer · 19.23 Logging & the audit trail · 19.24 Kill switches & circuit breakers · 19.25 Disconnects, restarts & state reconciliation · 19.26 Slippage, partial fills & rejections · 19.27 Weekends, gaps, rollovers & holidays · 19.28 Monitoring & alerting · 19.29 API key & credential security · 19.30 The testing pipeline · 19.31 Hosting & operations · 19.32 Using AI/LLMs in bots · 19.33 Regulation: your money vs other people's · 19.34 Go-live checklist

---

## 19.1 — What automation is (and isn't)

**Level:** 🟢 Zero

**What it is:** Automation means a computer program carries out part or all of your trading process: collecting data, generating signals, sizing positions, placing and managing orders, and recording results. A **trading bot** (or **Expert Advisor**, EA, in MetaTrader) is a program that does this without you clicking.

**What it's used for:** Executing a *fully defined* strategy consistently, 24 hours a day, without emotion or fatigue.

**How to use it:**
1. Write your strategy as exact rules first: entry, exit, stop, size, which instrument, which timeframe, what to do on errors. If you can't write it down unambiguously, you can't automate it.
2. Test the rules (→ 11, → 19.30).
3. Automate the boring parts first (alerts, position sizing, journaling) before automating order placement (→ 19.4).

**Why it's good:** Consistency, speed, ability to test the exact same logic historically, less emotional interference.

**Why it's bad / risks:** A bot is a *multiplier*: it multiplies a real edge, and multiplies losses from a bad strategy or a bug. It also creates new risks: software crashes, duplicated orders, broken connections, leaked API keys.

**Expert notes:** Automation is not a strategy. "I want a bot that makes money" is the wrong starting point; "I have a tested rule set with positive expectancy after costs and want to execute it reliably" is the right one. Anyone selling the first version is selling hope (→ 19.9, → 16).

**Related:** → 22.1 What an edge is · → 11 Backtesting · → 19.18 Architecture of a safe bot

---

## 19.2 — What automation is good for

**Level:** 🔵 Beginner

**What it is:** The tasks where computers are reliably better than humans.

**What it's used for:**
- **Rule-based systematic strategies** (e.g. trend following on daily gold, → 10, → 22.30) where the rules are precise.
- **Discipline enforcement:** always placing the stop, never exceeding the size limit, never trading during blackout windows.
- **Monitoring:** watching gold, DXY and yields 24/5 and alerting you.
- **Consistency between backtest and live:** the same code produces both.
- **Record-keeping:** automatic, complete logs for review and tax (→ 17).
- **Risk controls:** daily loss limits that *always* trigger.

**How to use it:**
1. List your process steps and mark each "mechanical" or "judgement".
2. Automate mechanical steps first. Example: a script calculates position size from your £ risk, stop distance and GBP/USD, so you never miscalculate.
3. Measure: compare your manual execution with what the rules said; if you deviate often, automation of execution may help.

**Why it's good:** Removes the most common retail failure — not following your own plan (→ 13).

**Why it's bad / risks:** Disciplined execution of a negative-expectancy strategy just loses money more efficiently.

**Expert notes:** Most professional systematic gold exposure (CTAs, risk-parity funds) is automated precisely because it is rule-based and diversified across many markets. The automation is the easy part; the research and risk management are the hard parts.

**Related:** → 19.3 What automation is bad for · → 13 Discipline · → 12 Risk management

---

## 19.3 — What automation is bad for

**Level:** 🔵 Beginner

**What it is:** Situations where bots fail or are dangerous.

**What it's used for:** Deciding what *not* to automate.

**How to use it:** Be cautious automating:
1. **Discretionary judgement** — reading geopolitics, central-bank tone, or "this time is different" (→ 5).
2. **Speed races** — trading headlines or data releases against professional low-latency firms (→ 22.18).
3. **Regime changes** — rules fitted to one market regime (e.g. 2013–2018 range) break when the regime changes.
4. **Rare events** — flash crashes, weekend gaps, broker outages, sudden margin changes (→ 19.27).
5. **Thin conditions** — late Friday, holidays, the daily rollover hour when spreads widen sharply.
6. **Strategies with tiny edges per trade** — scalping where costs and slippage decide everything.

**Why it's good:** Knowing these limits prevents the classic disaster: a bot that ran fine for months, then lost a year's profits in one news spike.

**Why it's bad / risks:** Over-caution can mean you never automate useful steps; partial automation with human oversight is often best.

**Expert notes:** A useful rule: *the bot may only do what a human has approved in advance; anything unexpected = stop and alert.* Bots should be conservative by default (fail-closed), not creative.

**Related:** → 19.24 Kill switches · → 6 Event trading · → 8 Microstructure

---

## 19.4 — Levels of automation

**Level:** 🔵 Beginner

**What it is:** A ladder from "computer helps" to "computer trades":
- **Level 0 — Manual:** you do everything.
- **Level 1 — Alerts:** the computer watches and notifies (→ 18.28).
- **Level 2 — Calculators/assistants:** it computes size, stops, risk, and pre-fills order tickets.
- **Level 3 — Semi-automatic:** it proposes trades; you approve each with one click.
- **Level 4 — Automatic with supervision:** it trades by itself within hard limits; you monitor daily.
- **Level 5 — Fully unattended:** runs for long periods without checks (not recommended for retail).

**What it's used for:** Choosing the right level for your experience and strategy.

**How to use it:**
1. Start at Level 1–2 for at least a few months.
2. Move to Level 3 to check that the bot's proposals match what you would do.
3. Move to Level 4 only after the testing pipeline (→ 19.30) and with a kill switch (→ 19.24).
4. Example: a daily trend bot at Level 3 sends you a message at 22:05 UK: "Signal: go long 0.05 lot XAUUSD, stop 3,880, risk £98. Approve?"

**Why it's good:** Builds trust gradually and catches logic errors before they cost money.

**Why it's bad / risks:** At Level 3 you may start overriding the system emotionally, recreating the problems automation was meant to solve. Log overrides and review them.

**Expert notes:** Many professional desks run Level 3–4 for anything unusual and require human sign-off for parameter changes, new instruments or increases in risk limits. Copy that governance on a small scale.

**Related:** → 19.18 Architecture · → 19.30 Testing pipeline · → 13 Discipline

---

## 19.5 — MT5 Expert Advisors: overview

**Level:** 🟡 Intermediate

**What it is:** An **Expert Advisor (EA)** is a program written in **MQL5** (a C++-like language) that runs inside the MetaTrader 5 terminal, reacts to new prices (ticks) or timers, and can open, modify and close trades. Indicators and scripts are related program types.

**What it's used for:** Automating gold CFD strategies with brokers that offer MT5 — the most common retail automation route in the UK and offshore.

**How to use it:**
1. In MT5, open MetaEditor (F4) → New → Expert Advisor.
2. Write or load the code, compile (F7), then drag the EA onto an XAUUSD chart.
3. Enable **Algo Trading** in the toolbar and in the EA's settings.
4. Run first on a **demo** account and in the Strategy Tester (→ 19.7).
5. For 24/5 running, host the terminal on a VPS (→ 18.30, → 19.31).

**Why it's good:** Integrated data, charting, testing and execution in one free platform; huge documentation and community (mql5.com).

**Why it's bad / risks:** Tied to one broker's MT5 server; the terminal must stay running; error handling is your responsibility. Code quality in the public marketplace varies wildly (→ 19.9).

**Expert notes:** MT5 accounts can be **netting** (one position per symbol; new trades add/reduce) or **hedging** (multiple independent positions per symbol). Code written for one may misbehave on the other — check `ACCOUNT_MARGIN_MODE` at start-up. UK retail CFD brokers vary in which mode they offer ⏳.

**Related:** → 18.3 MetaTrader · → 19.6 MQL5 basics · → 19.7 Strategy Tester

---

## 19.6 — MQL5 basics

**Level:** 🟠 Advanced

**What it is:** The core structure of an EA:
- `OnInit()` — runs once at start (create indicator handles, check settings).
- `OnTick()` — runs on every new price tick.
- `OnTimer()` — runs on a schedule (optional).
- `OnTradeTransaction()` — called when orders/deals/positions change (useful for tracking fills).
- `OnDeinit()` — clean-up.
The standard library class `CTrade` (in `Trade/Trade.mqh`) simplifies order sending.

**What it's used for:** Building a minimal, readable EA you fully understand.

**How to use it:** A simplified daily trend example (educational, *not* a recommended strategy):
```mql5
#include <Trade/Trade.mqh>
CTrade trade;
input double Lots = 0.01;           // 0.01 lot is often 1 oz - check symbol spec
int fastH, slowH;

int OnInit() {
   fastH = iMA(_Symbol, PERIOD_D1, 50, 0, MODE_SMA, PRICE_CLOSE);
   slowH = iMA(_Symbol, PERIOD_D1, 200, 0, MODE_SMA, PRICE_CLOSE);
   if(fastH == INVALID_HANDLE || slowH == INVALID_HANDLE) return INIT_FAILED;
   return INIT_SUCCEEDED;
}

void OnTick() {
   static datetime lastBar = 0;
   datetime barTime = iTime(_Symbol, PERIOD_D1, 0);
   if(barTime == lastBar) return;      // act once per new daily bar
   double f[1], s[1];
   if(CopyBuffer(fastH, 0, 1, 1, f) != 1 || CopyBuffer(slowH, 0, 1, 1, s) != 1) return;
   lastBar = barTime;                  // mark bar done only after data was read
   bool inPos = PositionSelect(_Symbol);
   bool sent = false, ok = true;
   if(f[0] > s[0] && !inPos)      { sent = true; ok = trade.Buy(Lots, _Symbol); }
   else if(f[0] < s[0] && inPos)  { sent = true; ok = trade.PositionClose(_Symbol); }
   if(sent && (!ok || trade.ResultRetcode() != TRADE_RETCODE_DONE))
      Print("Trade problem: ", trade.ResultRetcode(), " ", trade.ResultRetcodeDescription());
}
```
Key points: it reads the **previous completed bar** (index 1) to avoid acting on an unfinished bar; it acts once per bar; it logs errors. A real EA needs a stop-loss, risk-based sizing, spread checks, trading-hours checks and a kill switch (→ 19.21, → 19.24).

**Why it's good:** Small, auditable code is far safer than a black box.

**Why it's bad / risks:** `PositionSelect(_Symbol)` on a *hedging* account only selects one of possibly several positions; magic numbers are needed to separate your EA's trades from manual ones.

**Expert notes:** Always set a unique **magic number** (`trade.SetExpertMagicNumber()`), a maximum deviation/slippage (`SetDeviationInPoints`), and check `SymbolInfoInteger(_Symbol, SYMBOL_TRADE_MODE)` before trading. Normalise prices to the symbol's digits and volumes to its volume step.

**Related:** → 19.5 EA overview · → 19.8 EA pitfalls · → 19.21 Risk layer

---

## 19.7 — The MT5 Strategy Tester

**Level:** 🟠 Advanced

**What it is:** MT5's built-in backtester and optimiser. Modelling modes include **Every tick based on real ticks** (uses the broker's stored tick history), **Every tick** (ticks generated from M1 bars), **1 minute OHLC**, **Open prices only**, and math calculations. It supports multi-threaded optimisation, genetic algorithms, a **forward** period, and visual mode.

**What it's used for:** Testing EAs on the broker's own data, including spreads and swaps, before running them.

**How to use it:**
1. Select the EA, symbol XAUUSD, period, dates, deposit currency (GBP) and leverage (UK retail gold CFDs: 20:1).
2. Use **Every tick based on real ticks** for anything intraday; "Open prices only" is acceptable only for EAs that act strictly once per bar.
3. Set a realistic **delay** (latency) and check the spread used (real-tick mode uses recorded spreads; others may use a fixed spread).
4. Use the **forward** option (e.g. last 25% of the period held out) when optimising.
5. Read the report: net profit, maximum drawdown, profit factor, number of trades, and the equity curve. Check the journal tab for errors.
6. Example sanity check: if an intraday EA shows 400 trades and $8,000 profit, but changing the spread from real to +$0.20 per trade cuts profit by 400 × 0.20 × (oz per trade) — at 10 oz per trade that's $800 — and turns the curve flat, the edge is cost-fragile.

**Why it's good:** Free, integrated, uses the broker's real swap and contract specifications.

**Why it's bad / risks:** Tick history depth and quality vary by broker; the genetic optimiser is a powerful **overfitting machine**; "99% modelling quality" claims (an MT4-era metric) say nothing about future profitability.

**Expert notes:** Optimise over few parameters, prefer flat "plateaus" of good results over sharp peaks, and confirm on an out-of-sample period and a second data source (→ 11, → 22.27). Never trust an equity curve without seeing the number of parameter combinations tried.

**Related:** → 11 Backtesting · → 19.30 Testing pipeline · → 22.27 Luck vs skill

---

## 19.8 — EA pitfalls specific to gold CFDs

**Level:** 🟠 Advanced

**What it is:** Practical traps when running bots on gold CFDs.

**What it's used for:** A checklist when writing or reviewing an EA.

**How to use it:** Check for:
1. **Symbol names** vary (`XAUUSD`, `GOLD`, `XAUUSD.r`) — never hard-code.
2. **Contract size** varies (commonly 100 oz per lot; some brokers use 1 oz or 10 oz). Read `SYMBOL_TRADE_CONTRACT_SIZE` and `SYMBOL_TRADE_TICK_VALUE`.
3. **Spread spikes** at the daily rollover (around 22:00–23:00 UK depending on daylight saving), at weekend opens and during news. Add a "max spread" filter, e.g. skip trading if spread > 3× median.
4. **Server time** differs from UK time (often GMT+2/+3). Convert carefully for session rules.
5. **Stops level / freeze level:** brokers may forbid stops too close to price.
6. **Swap (overnight financing)** for longs is usually negative and can be significant over weeks (→ 4, → 22.25).
7. **Margin changes:** brokers can raise margin before major events.
8. **Weekend gaps:** stops can be filled far beyond the stop price (→ 19.27).
9. **Netting vs hedging** modes (→ 19.5).
10. **Price precision:** normalise to `SYMBOL_DIGITS`.

**Why it's good:** Each item has caused real account blow-ups or silent bugs for many traders.

**Why it's bad / risks:** Pitfalls change with the broker; a bot that worked at Broker A can misbehave at Broker B without any code change.

**Expert notes:** Print every symbol property at start-up into the log and stop the EA if any is outside expected ranges ("expected contract size 100, got 1 → halt"). This simple assertion prevents 100× sizing errors.

**Related:** → 19.6 MQL5 basics · → 04 Costs · → 8 Sessions & liquidity

---

## 19.9 — Why most bought EAs and "AI bots" fail

**Level:** 🔵 Beginner

**What it is:** Commercial EAs, "gold scalper bots", "AI trading robots" and signal services sold to retail traders, often via YouTube, Telegram, Instagram or the MQL5 Market.

**What it's used for:** Recognising products that are very unlikely to make you money.

**How to use it:** Red flags:
1. **Backtest-only evidence**, often over-optimised, with no long, verified live track record on a real account.
2. **Martingale or grid** logic (doubling or adding to losers): smooth rising equity curves for months, then a total wipe-out in one strong trend. Gold trends strongly, so grids on gold are especially dangerous.
3. **No stop-loss** or "recovery" modes.
4. **Live results on tiny accounts or for a few weeks**, or screenshots instead of third-party verified statements (and even verified statements can be cherry-picked from many accounts).
5. **"Guaranteed" or very high monthly returns** (e.g. "10% a month"). 10% a month compounds to about 214% a year (1.1¹² ≈ 3.14) — no legitimate strategy sustains that.
6. **Pressure, referral links to specific (often offshore) brokers**, or a requirement to give someone your account login.
7. **Prop-firm "pass guaranteed" EAs** (→ 22.12).

**Why it's good:** Knowing these saves money and accounts.

**Why it's bad / risks:** Some sellers are outright scammers; others honestly believe in overfitted systems. Either way, the buyer usually loses. A few legitimate tools exist, but they are rarely sold as money machines.

**Expert notes:** Ask the economic question: if a bot reliably made 5% a month, the seller could raise capital or license it to funds for far more than £299 a copy. Selling to retail suggests the edge is either fake or fragile. The FCA warns about unauthorised firms and "trading software" scams (→ 16).

**Related:** → 16 Scams & fraud · → 22.12 Signal & course sellers · → 22.27 Luck vs skill

---

## 19.10 — Broker APIs for UK traders: overview

**Level:** 🟡 Intermediate

**What it is:** An **API** (Application Programming Interface) lets your own program connect to a broker to get prices, account information and place orders. Common types: **REST** (request/response over HTTPS), **streaming** (WebSocket or similar for live prices), **socket APIs** via a desktop gateway (IBKR), and **FIX** (institutional standard).

**What it's used for:** Running Python (or other language) bots independent of MetaTrader, and getting data (→ 18.11).

**How to use it:** Main options for gold as of late 2026 ⏳ (always confirm with the broker that *your* account type and entity support the API):
| Broker | Gold products (UK) | API |
|---|---|---|
| IG | Spread bets & CFDs on spot/futures gold | REST + Lightstreamer streaming (→ 19.11) |
| Interactive Brokers | COMEX futures (GC, MGC), spot metals/CFDs where eligible, ETFs | TWS API, Web API (→ 19.12) |
| OANDA | Gold CFDs (v20 accounts) | v20 REST + streaming (→ 19.13) |
| Capital.com | Gold CFDs | REST + WebSocket (→ 19.14) |
| Many MT5 brokers | Gold CFDs | MetaTrader 5 (and MT5 Python package for Windows) |
| cTrader brokers | Gold CFDs | cTrader Open API (→ 19.15) |

1. Open a **demo** with API access first.
2. Read rate limits, authentication method, and which order types are supported.
3. Use the broker's sandbox/demo endpoints until your whole pipeline is tested.

**Why it's good:** Full control over logic, data and logging; Python ecosystem; portable across brokers if you abstract the execution layer (→ 19.22).

**Why it's bad / risks:** APIs change, have limits and outages; behaviour can differ between demo and live; you are responsible for every error.

**Expert notes:** Write a thin "broker adapter" interface (get_price, get_positions, place_order, cancel_order) so the strategy code doesn't depend on one broker. Spread betting via API keeps the UK tax treatment of spread bets (→ 17), but check whether your broker's API supports your account type.

**Related:** → 04 Brokers · → 19.22 Execution layer · → 18.11 Broker data

---

## 19.11 — IG REST & streaming API

**Level:** 🟠 Advanced

**What it is:** IG (a large FCA-authorised UK broker) provides a **REST trading API** and a **streaming API** built on Lightstreamer, documented on IG Labs (labs.ig.com). It works with spread-betting and CFD accounts, with separate demo and live environments.

**What it's used for:** Automating spread bets/CFDs on gold (IG offers spot gold and futures-based gold markets, identified by "epics", IG's market codes).

**How to use it:**
1. Create an API key in IG's web platform (My Account → Settings → API keys); use a **demo** key first.
2. Log in via the `/session` endpoint to receive security tokens (`CST`, `X-SECURITY-TOKEN`) and the Lightstreamer endpoint.
3. Find the gold market's epic via the markets search endpoint; read its dealing rules (minimum size, minimum stop distance).
4. Subscribe to prices on the streaming API; place orders via `/positions/otc` (market) or working orders.
5. ⏳ Default limits listed on IG Labs FAQ include about **60 non-trading requests per minute per app**, **10,000 historical price data points per week**, and **40 concurrent streaming subscriptions**; trade requests are also rate-limited. Demo limits can be lower. Query your key's actual limits after logging in.
6. Community Python libraries (e.g. `trading-ig`) exist; read their code before trusting them.

**Why it's good:** Mature, well-known UK broker; spread betting support; guaranteed stops available on many markets.

**Why it's bad / risks:** Tight historical-data allowance (you need another research data source, → 18); session tokens expire; IG prices are IG's own quotes with its spread; API terms forbid some uses.

**Expert notes:** Handle the "confirmation" step: after placing a deal, query the deal reference to confirm acceptance or rejection — a successful HTTP response does not mean a filled trade. Log every deal reference.

**Related:** → 19.10 API overview · → 19.22 Execution layer · → 17 UK tax (spread bets)

---

## 19.12 — Interactive Brokers: TWS API & Web API

**Level:** 🟠 Advanced

**What it is:** Interactive Brokers (IBKR, with an FCA-authorised UK entity) offers:
- **TWS API** — connects through a running Trader Workstation or the lighter **IB Gateway** on your machine; official clients in Python, Java, C++, C#; community wrapper `ib_async` (the maintained successor of the popular `ib_insync`) ⏳.
- **Web API** (formerly known as the Client Portal API) — REST plus WebSockets; retail users typically authenticate via a local gateway, institutions via OAuth ⏳.
- **FIX** and an Excel API for specialist use.

**What it's used for:** Trading **COMEX gold futures** (GC 100 oz, MGC micro 10 oz; a 1-oz contract also exists ⏳), gold ETFs/ETCs, and spot metal/CFDs where offered, with exchange-quality data.

**How to use it:**
1. Use a **paper trading account** (IBKR provides one linked to your live account).
2. Install IB Gateway, enable API connections (socket port, "read-only" mode until ready).
3. Subscribe to the market data you need (exchange data has fees; non-professional status matters, → 18.33).
4. Define the contract precisely (symbol `MGC`, exchange `COMEX`, expiry) and handle **rolls** before expiry (→ 18.13, → 19.27).
5. Example sizing: MGC = 10 oz; at $4,000, notional = $40,000; a $10 move = $100 per contract.

**Why it's good:** Real exchange-traded futures (transparent prices, central clearing), low commissions, wide product range, strong API.

**Why it's bad / risks:** Steeper learning curve; IB Gateway requires periodic re-authentication (daily restarts, weekly login ⏳); pacing limits on historical data; futures carry margin calls and physical-delivery rules (you must roll or close before first notice day).

**Expert notes:** Futures avoid CFD financing mark-ups (the carry is in the futures price instead) and give genuine volume/open-interest data. For larger accounts, micro gold futures via IBKR are often the most cost-efficient leveraged gold exposure — but check UK tax treatment versus spread bets (→ 17).

**Related:** → 3 Instruments (futures) · → 18.13 Continuous futures · → 19.27 Rollovers

---

## 19.13 — OANDA v20 API

**Level:** 🟠 Advanced

**What it is:** OANDA's **v20 REST API** (with streaming endpoints for prices and transactions) is a widely used, well-documented retail FX/CFD API. ⏳ OANDA's developer documentation (checked December 2026) says v20 API access is available to v20 accounts at all OANDA divisions **except** OANDA Global Markets and OANDA TMS Brokers. UK clients are served by OANDA Europe Ltd; UK retail v20 accounts are listed as **netting-only**. Access uses a personal token generated in OANDA's account portal.

**What it's used for:** Automated trading of gold CFDs (`XAU_USD` instrument) and other metals and FX.

**How to use it:**
1. Open a v20 demo ("fxTrade Practice") account and generate a token.
2. Use the practice endpoint (`api-fxpractice.oanda.com`) before the live one (`api-fxtrade.oanda.com`).
3. Fetch candles (`/v3/instruments/XAU_USD/candles`), stream prices, and place orders with attached stop-loss/take-profit.
4. Use **client extensions/IDs** (your own order tags) to make orders traceable and avoid duplicates on retry (→ 19.22).
5. Read OANDA's best-practice guidance for request rates and connection reuse.

**Why it's good:** Clean, modern REST design, good docs, convenient candle history for research.

**Why it's bad / risks:** Availability, products and terms differ by OANDA entity and change over time ⏳; netting-only means you can't hold independent long and short positions; CFD financing applies.

**Expert notes:** OANDA's instruments use units, not lots: for `XAU_USD`, 1 unit = 1 oz. A 5 oz position = units 5. Always confirm units with the instrument endpoint before sizing.

**Related:** → 19.10 API overview · → 04 Brokers · → 19.22 Execution layer

---

## 19.14 — Capital.com API

**Level:** 🟠 Advanced

**What it is:** Capital.com (FCA-authorised UK entity ⏳) publishes a public API at open-api.capital.com: a **REST API** (session, accounts, markets, positions, working orders, history) and a **WebSocket** streaming API, with demo and live environments. First released in February 2022 ⏳.

**What it's used for:** Automating gold CFD (and in the UK, spread bet ⏳) trading on Capital.com.

**How to use it:**
1. Generate an API key in the platform settings (two-factor authentication is typically required ⏳).
2. Create a session (`POST /session`) to receive `CST` and `X-SECURITY-TOKEN` headers.
3. Use the demo base URL first; find the gold market's epic.
4. Subscribe to prices via WebSocket — ⏳ documented limits include up to **40 instruments per connection** and a ping at least every **10 minutes** to keep it alive.
5. Place positions with attached stop/limit levels; confirm via the deal confirmation endpoint.

**Why it's good:** Free API with demo, straightforward REST design, similar concepts to IG's.

**Why it's bad / risks:** Smaller developer community; rate limits and features change; prices are the broker's own CFD quotes.

**Expert notes:** As with any CFD API, the broker is your counterparty or routes your risk (→ 22.11). Log quotes and fills to measure your true execution quality over time.

**Related:** → 19.10 API overview · → 19.11 IG API (similar model) · → 22.11 Brokers' edge

---

## 19.15 — Other routes: cTrader, FIX, futures platforms

**Level:** 🟠 Advanced

**What it is:** Other automation options:
- **cTrader** (Spotware) — platform offered by some CFD brokers; **cTrader Automate** bots in C#, and the **Open API** for external apps ⏳.
- **MetaTrader 5 Python package** (`MetaTrader5`) — lets Python control a running MT5 terminal on Windows.
- **FIX API** — institutional protocol some brokers offer to larger clients.
- **Futures platforms** — NinjaTrader, Sierra Chart, Rithmic/CQG-based setups for CME futures.
- **Bot platforms/bridges** — third-party services connecting TradingView to brokers (→ 19.16).

**What it's used for:** Matching your skills (C#, Python) and instrument (CFD vs futures) with an automation route.

**How to use it:**
1. Choose the instrument first (→ 3), then broker (→ 4), then the automation route the broker supports.
2. Prefer routes with a demo/paper environment and good documentation.
3. Avoid stacking many third-party layers (TradingView → bridge → MT5 → broker): each adds failure points and possibly access to your account.

**Why it's good:** Flexibility to use your preferred tools.

**Why it's bad / risks:** Third-party bridges often need your credentials; some have weak security or disappear.

**Expert notes:** The fewer hops between signal and broker, the fewer things can break. For a daily gold strategy, a single Python process talking directly to a broker API, or a single MT5 EA, is usually the most robust design.

**Related:** → 19.10 API overview · → 19.16 Webhooks · → 19.29 Credential security

---

## 19.16 — TradingView alerts → webhooks

**Level:** 🟡 Intermediate

**What it is:** TradingView alerts can send an HTTP POST (a **webhook**) with a custom message (e.g. JSON) to a URL you control when a condition triggers. Your server receives it and places the trade via a broker API. ⏳ Webhooks require a paid plan and **two-factor authentication** on your TradingView account.

**What it's used for:** Using Pine Script signals to trigger automated orders.

**How to use it:**
1. Write the signal in Pine (indicator `alertcondition()` or strategy alerts).
2. Alert message, e.g.:
`{"secret":"<random-token>","symbol":"XAUUSD","action":"{{strategy.order.action}}","contracts":"{{strategy.order.contracts}}","price":"{{close}}","time":"{{timenow}}"}`
3. Run a small web service (HTTPS) that: checks the shared secret, validates fields, checks the alert isn't a duplicate or stale (compare `time` to now), then passes it to your **risk layer** (→ 19.21) before the broker.
4. Respond quickly: TradingView only delivers to standard web ports (80/443) and expects a fast response (a few seconds ⏳) — do slow work asynchronously.
5. Log every alert received and every action taken.

**Why it's good:** Easy signal building and visual verification; no need to run MT5.

**Why it's bad / risks:** Webhooks can fail, arrive late, or be duplicated; TradingView doesn't know your actual position (if an order failed, its strategy state and your account diverge); repainting scripts generate signals that later "disappear"; anyone who learns your URL and secret can send orders.

**Expert notes:** Treat webhooks as *requests*, not commands. The bot should compute the desired target position itself ("should be long 5 oz") and reconcile with the broker's actual position, rather than blindly executing "buy 5" each time (→ 19.25).

**Related:** → 18.2 TradingView · → 19.25 State reconciliation · → 19.29 Credential security

---

## 19.17 — Paper trading & demo accounts

**Level:** 🔵 Beginner

**What it is:** **Paper trading** means running your strategy with simulated money. Brokers provide **demo accounts** (simulated fills on live or near-live prices); IBKR offers a paper account mirroring the live setup.

**What it's used for:** Testing the full live pipeline — data, signals, orders, logging, monitoring — without risking money.

**How to use it:**
1. Run the bot on demo for a defined period (e.g. at least 4–8 weeks, or a minimum number of trades/signals), *including* news days and at least one weekend restart.
2. Compare every demo trade with what the backtest would have done on the same days. Differences mean bugs or modelling errors.
3. Track simulated slippage vs your assumptions.
4. Then move to **micro-live** (smallest real size, → 19.30), because demo fills are not real.

**Why it's good:** Catches most software bugs and operational issues for free.

**Why it's bad / risks:** Demo fills are often better than live (no real liquidity, no requotes, different spreads); demo API limits and behaviour differ; it doesn't test your psychology with real money. Some brokers' demos expire after 30 days ⏳.

**Expert notes:** Paper results are a *software test*, not evidence of edge — the time period is too short (→ 22.26). The goal of demo is "the bot does exactly what I intended", not "the bot made money".

**Related:** → 19.30 Testing pipeline · → 22.26 Proving an edge · → 13 Psychology

---

## 19.18 — Architecture of a safe bot

**Level:** 🟠 Advanced

**What it is:** A design that separates a bot into independent layers, each with a single job and its own checks:
1. **Data** — fetch and validate prices (→ 19.19).
2. **Signal** — decide the *desired* position (→ 19.20).
3. **Risk** — check limits and approve/resize/reject (→ 19.21).
4. **Execution** — turn approved targets into orders and confirm fills (→ 19.22).
5. **State & reconciliation** — compare what the bot thinks with what the broker says (→ 19.25).
6. **Logging & monitoring** — record everything and alert humans (→ 19.23, → 19.28).
7. **Kill switch** — stop everything safely (→ 19.24).

**What it's used for:** Making bugs survivable: an error in one layer is caught by another.

**How to use it:** Example flow for a daily gold trend bot:
1. 22:05 UK: data layer fetches the daily close; validates it (not stale, not zero, within 10% of yesterday).
2. Signal layer: "close > 200-day average → target long".
3. Risk layer: account £10,000, risk 1% (£100), stop 2× ATR = $80, GBP/USD 1.33 → £ risk per oz = 80 ÷ 1.33 = £60.15 → target ≈ 1.66 oz → round down to 1 oz (if 1-oz granularity). Check: margin used < 20% of equity, daily loss limit not hit, no event blackout.
4. Execution: current position 0 → place buy 1 oz with stop; confirm fill; store order ID.
5. Reconciliation: broker position = 1 oz long ✓.
6. Log and send summary message.

**Why it's good:** Each layer is small enough to test; failures are contained.

**Why it's bad / risks:** More code than a "quick script"; over-engineering for very simple strategies. But the layers can be simple functions in one file.

**Expert notes:** Design the bot around a **target position** model ("I should hold X") rather than an **event** model ("on signal, buy"). Target models self-heal after missed messages or restarts; event models accumulate errors.

**Related:** → 19.19–19.24 (each layer) · → 12 Risk management · → 19.30 Testing pipeline

---

## 19.19 — The data layer

**Level:** 🟠 Advanced

**What it is:** The part of the bot that gets market data (prices, spreads, account info, calendars) and checks it before anything else uses it.

**What it's used for:** Preventing "garbage in, orders out".

**How to use it:**
1. Validate every input: timestamp fresh (e.g. last tick < 60 seconds old during market hours), price > 0, bid < ask, spread within normal range, move since last value within sanity bounds.
2. Use the **same data definitions** as in the backtest (same close time, same instrument).
3. Handle missing data explicitly: no data → no new trades (fail closed).
4. Cache data locally so a restart doesn't need a full re-download (and to respect rate limits).
5. Example rule: if XAUUSD mid changes > 5% between two consecutive ticks, mark the tick suspicious and pause trading until confirmed by a second source or subsequent ticks.

**Why it's good:** Stops bots acting on bad ticks, stale feeds or wrong instruments.

**Why it's bad / risks:** Overly tight filters can block trading during genuine big moves (gold has had real >5% days, e.g. late January 2026 ⏳). Decide in advance what the bot does in genuine extremes — usually reduce or stop, then alert.

**Expert notes:** Record the raw data the bot saw at each decision, so you can replay any day exactly. "Replay" tests are the best way to debug live incidents.

**Related:** → 18.32 Data-quality pitfalls · → 19.18 Architecture · → 19.23 Logging

---

## 19.20 — The signal layer

**Level:** 🟠 Advanced

**What it is:** The pure strategy logic: given validated data, output the desired position (e.g. +1.0 = full long, 0 = flat, −0.5 = half short). It should not place orders or know about the broker.

**What it's used for:** Keeping the strategy testable and identical between backtest and live.

**How to use it:**
1. Write the signal as a pure function: `target = signal(history_up_to_now)`.
2. Use the *same* function in the backtester and the live bot (no copy-paste versions).
3. Unit test: feed known data, check the output; check it never uses future rows.
4. Version every change (git tag), and log the version with every decision.

**Why it's good:** Most dangerous live bugs come from differences between backtest code and live code; one shared function removes them.

**Why it's bad / risks:** Some logic (intrabar stops, partial fills) depends on execution realities; keep those in execution/risk layers, but test their interaction.

**Expert notes:** Separate *alpha* (direction and strength) from *sizing* (risk layer). This lets you change risk without touching the strategy and makes the research cleaner (→ 11, → 12).

**Related:** → 10 Strategies · → 11 Backtesting · → 19.21 Risk layer

---

## 19.21 — The risk layer

**Level:** 🟠 Advanced

**What it is:** A gatekeeper between the signal and the broker that enforces hard limits *regardless* of what the signal says.

**What it's used for:** Preventing catastrophic losses from bugs, extreme markets or over-sizing (→ 12).

**How to use it:** Typical pre-trade checks:
1. **Max position size** (e.g. never more than 10 oz or 1.5× normal target).
2. **Max notional / leverage** (e.g. notional ≤ 2× equity even though 20:1 is allowed).
3. **Risk per trade** (e.g. ≤ 1% of equity to the stop).
4. **Daily loss limit** (e.g. −3% of start-of-day equity → no new trades until tomorrow).
5. **Max drawdown limit** (e.g. −15% from peak → stop bot, human review).
6. **Order sanity:** price within X% of last price; order size within bounds; no more than N orders per minute.
7. **Blackout windows** (e.g. 15 minutes either side of FOMC or US CPI, if the strategy isn't designed for events; → 6).
8. **Spread filter** (skip if spread > 3× median).
Example: equity £10,000, leverage cap 2× → max notional £20,000 ≈ $26,600 at GBP/USD 1.33 → at $4,000/oz, max ≈ 6.65 oz → cap 6 oz.

**Why it's good:** Converts "unlimited downside from a bug" into "bounded, known downside".

**Why it's bad / risks:** Limits that are too tight block legitimate trades; limits nobody tests may not work when needed.

**Expert notes:** Professional firms put risk checks in a separate process or system from the strategy so a strategy bug cannot bypass them. Regulated investment firms have to run pre-trade controls on algorithmic trading; retail traders should copy the idea voluntarily.

**Related:** → 12 Risk management · → 19.24 Kill switches · → 19.22 Execution layer

---

## 19.22 — The execution layer

**Level:** 🟠 Advanced

**What it is:** Code that turns an approved target position into broker orders, then confirms what actually happened.

**What it's used for:** Getting fills reliably without duplicates, and knowing your true position at all times.

**How to use it:**
1. Compute the difference: target 3 oz − current 1 oz = buy 2 oz.
2. Choose order type: **market** (certain fill, uncertain price), **limit** (certain price, uncertain fill), **stop** (entry/exit when price crosses a level). For daily strategies, market orders at liquid times (London/New York overlap) are often simplest.
3. Attach or immediately place the **protective stop** (broker-side, not only in your code, so it survives disconnects).
4. Use a **client order ID / idempotency key** so that retrying after a timeout doesn't create a second order.
5. **Confirm**: query order/deal status until filled, rejected or expired; never assume.
6. Re-read positions from the broker and reconcile (→ 19.25).

**Why it's good:** Clean separation lets you swap brokers and handle failures consistently.

**Why it's bad / risks:** Timeouts are the classic trap: the request reached the broker and filled, but your program didn't get the response and sends it again → double position.

**Expert notes:** Prefer *broker-side* stops (and guaranteed stops if the cost is acceptable, → 12) for protection; client-side "virtual stops" fail when your bot or connection fails. Execute away from the daily rollover and illiquid hours.

**Related:** → 19.26 Slippage & partial fills · → 19.25 Reconciliation · → 8 Liquidity

---

## 19.23 — Logging & the audit trail

**Level:** 🟡 Intermediate

**What it is:** A permanent, timestamped record of everything the bot saw, decided and did: data snapshots, signals, risk decisions, orders sent, broker responses, fills, errors, and configuration/version.

**What it's used for:** Debugging, performance analysis, tax records (→ 17), and proving what happened in any dispute with a broker.

**How to use it:**
1. Log in a structured format (JSON lines), with UTC timestamps.
2. Minimum fields per decision: time, code version, inputs (price, spread, equity), target, risk check results, order ID, response, fill price, slippage.
3. Keep logs off the trading machine as well (cloud storage or emailed daily summary).
4. **Never log secrets** (API keys, passwords, tokens) (→ 19.29).
5. Review weekly: compare intended vs actual fills, count errors.

**Why it's good:** Without logs, live incidents are unexplainable and repeat.

**Why it's bad / risks:** Logs can grow large; logging sensitive account data on shared servers is a privacy risk.

**Expert notes:** Regulated firms must keep order records for years; as a private trader, keep at least the full trade history and HMRC-relevant records (generally keep records for several years after the tax year ⏳, → 17).

**Related:** → 18.27 Journaling · → 19.28 Monitoring · → 17 UK tax records

---

## 19.24 — Kill switches & circuit breakers

**Level:** 🟠 Advanced

**What it is:** A **kill switch** stops the bot and (optionally) flattens or freezes positions immediately. **Circuit breakers** are automatic triggers that activate it.

**What it's used for:** Limiting damage when something goes wrong — bug, runaway orders, crazy market, compromised account.

**How to use it:**
1. **Manual kill switch:** one command/button (and a phone-accessible method) that: stops new orders, cancels working orders, and either closes positions or leaves protective stops in place (decide in advance).
2. **Automatic triggers:** daily loss > limit; more than N orders in M minutes; position > max; repeated errors/rejections; data feed stale; reconciliation mismatch; equity drops by X% in Y minutes.
3. **Broker-side backstop:** keep broker stops on all positions; consider a separate small "risk-only" script that watches the account and can flatten it independently.
4. Test the kill switch monthly on demo.
5. Example: bot submits 7 orders within 60 seconds when it should never send more than 2 per day → trigger halt, cancel orders, alert by phone.

**Why it's good:** Turns potentially unlimited losses into bounded ones. Famous professional disasters (e.g. Knight Capital's 2012 runaway algorithm losing about $440m in 45 minutes) are textbook cases of missing or slow kill switches.

**Why it's bad / risks:** Flattening into a crashing or illiquid market can crystallise a loss at the worst price; false triggers cost opportunities. Decide per trigger whether to flatten or freeze.

**Expert notes:** The kill switch should not depend on the component that failed: if the bot process crashed, a separate watcher (or broker stop) must still protect you.

**Related:** → 19.21 Risk layer · → 12 Risk management · → 19.28 Monitoring

---

## 19.25 — Disconnects, restarts & state reconciliation

**Level:** 🟠 Advanced

**What it is:** Handling the fact that connections drop, servers restart, sessions expire and bots crash — and making sure the bot's internal view always matches the broker's actual account.

**What it's used for:** Avoiding orphaned positions, duplicate orders and "the bot thinks it's flat but I'm long 10 oz".

**How to use it:**
1. On every start (and periodically, e.g. every minute), **read the truth from the broker**: positions, working orders, equity.
2. Compare with the bot's expected state; on mismatch, **stop trading and alert** rather than "fixing" automatically (unless the fix is simple and tested).
3. Reconnect with **exponential backoff** (1s, 2s, 4s… up to a cap) to avoid hammering the API and hitting rate limits.
4. Persist state (last processed bar, order IDs) to disk so restarts don't re-trigger old signals.
5. Example: bot restarts at 22:07 after a crash at 22:04; state file shows "bar 2026-12-17 processed, buy order ID 123 sent"; broker shows the fill → bot marks it done and does not buy again.

**Why it's good:** Most live bot failures are operational, not strategic; reconciliation fixes most of them.

**Why it's bad / risks:** Complex edge cases (partial fills during a disconnect, broker-side position adjustments, corporate actions on ETFs) need careful thought.

**Expert notes:** Make each step **idempotent** (safe to repeat) and the bot **target-based** (→ 19.18). Expect daily disconnections around broker maintenance windows and weekend server restarts.

**Related:** → 19.22 Execution layer · → 19.24 Kill switches · → 19.28 Monitoring

---

## 19.26 — Slippage, partial fills & rejections

**Level:** 🟠 Advanced

**What it is:**
- **Slippage** — the difference between expected price and fill price.
- **Partial fill** — only part of the order executes (more common with limit orders and futures).
- **Rejection/requote** — the broker refuses or offers a different price (e.g. price moved, market closed, insufficient margin, size too big).

**What it's used for:** Making live results match backtests and avoiding positions of unexpected size.

**How to use it:**
1. Measure slippage per trade: (fill − signal price) × direction. Example: signal at 4,000.00 long, fill at 4,000.45 → slippage $0.45/oz; on 10 oz = $4.50.
2. Add measured average slippage + spread to your backtest costs and re-check the edge.
3. For partial fills: decide whether to chase the rest, cancel, or accept; update position size and stops to match the *filled* quantity.
4. Handle every rejection code explicitly (insufficient margin, market closed, invalid stop distance). Never loop blindly on retries.
5. Set maximum allowed slippage/deviation on orders where supported.

**Why it's good:** Turns hidden costs into measured ones.

**Why it's bad / risks:** Slippage is asymmetric in fast markets: stops in a crash fill worse than expected. News spikes can produce slippage of many dollars on gold.

**Expert notes:** Compare your slippage by time of day; it is usually lowest during the London/New York overlap and highest at the daily rollover and Sunday-evening open (→ 8). Persistent slippage only in your disfavour at a CFD broker is worth investigating (→ 22.11).

**Related:** → 8 Microstructure · → 22.25 Costs · → 19.22 Execution layer

---

## 19.27 — Weekends, gaps, rollovers & holidays

**Level:** 🟡 Intermediate

**What it is:** Calendar events that break naive bots:
- **Weekend gaps:** gold CFDs/futures close Friday evening and reopen Sunday evening (UK time); prices can open far from Friday's close.
- **Daily maintenance break:** most gold markets pause for about an hour around the US late afternoon (approximately 22:00–23:00 UK, shifting with daylight saving ⏳), with wide spreads around it.
- **Futures expiry/roll:** positions must be rolled before first notice day.
- **Holidays:** US/UK holidays shorten sessions and thin liquidity.
- **Clock changes:** UK and US switch on different dates.

**What it's used for:** Ensuring bots behave correctly outside normal hours.

**How to use it:**
1. Use an exchange/broker trading-hours calendar; don't trade in the last minutes before close or the first minutes after open unless designed to.
2. Decide a weekend policy: hold with a wider stop and smaller size, or be flat by Friday close.
3. For futures, schedule rolls (e.g. 5 business days before first notice day) and test the roll code.
4. Pause the bot around the daily break; re-sync state afterwards.
5. Example gap: long 5 oz with stop at 3,950; market reopens Monday at 3,900 → stop fills near 3,900 → loss $50/oz more than planned = $250 extra.

**Why it's good:** Prevents surprise losses and bugs that only appear at odd times.

**Why it's bad / risks:** Rare-calendar bugs (e.g. a leap year, a holiday falling on a Friday) can hide for months.

**Expert notes:** Guaranteed stops (where offered) remove gap risk for a premium; futures don't offer that. Weekend geopolitical events have produced some of gold's biggest opening gaps.

**Related:** → 8 Sessions · → 12 Risk (gap risk) · → 18.31 Time zones

---

## 19.28 — Monitoring & alerting

**Level:** 🟡 Intermediate

**What it is:** Systems that tell you, quickly, when the bot is unhealthy or behaving abnormally — not just when it trades.

**What it's used for:** Catching problems before they become losses.

**How to use it:**
1. **Heartbeat:** the bot pings a monitoring service or sends "alive" every N minutes; if pings stop, you get an alert (an external watcher notices *silence*).
2. **Daily summary:** positions, P&L, equity, orders, errors, data freshness.
3. **Immediate alerts:** order rejection, reconciliation mismatch, kill-switch trigger, loss limit hit, data stale, unusual slippage.
4. Use two channels (e.g. Telegram + email/SMS) in case one fails.
5. Review alerts weekly and tune them so you don't start ignoring them.

**Why it's good:** Unmonitored bots are how small bugs turn into large losses.

**Why it's bad / risks:** Alert fatigue; monitoring itself can fail (test it).

**Expert notes:** Monitor *behaviour*, not just uptime: "the bot is running" is useless if it is running with stale data. Compare live signals with a shadow backtest each day; divergence is an early warning.

**Related:** → 18.28 Alerts · → 19.24 Kill switches · → 19.23 Logging

---

## 19.29 — API key & credential security

**Level:** 🟡 Intermediate

**What it is:** Protecting the secrets (API keys, tokens, passwords, account numbers) that allow trading on your account.

**What it's used for:** Preventing theft, unauthorised trading and accidental leaks.

**How to use it:**
1. **Never put keys in code** or commit them to git (public GitHub repos are scanned by bots within minutes). Use environment variables or a secrets manager; add `.env` to `.gitignore`.
2. **Least privilege:** use read-only keys for data/monitoring; separate keys per bot; disable withdrawal permissions where possible.
3. **2FA everywhere:** broker, email, TradingView, VPS provider.
4. **IP allow-listing** where the broker supports it.
5. **Rotate keys** periodically and immediately if exposed.
6. **Never give your login or API key to a signal seller, "account manager" or bot vendor** — that's how many retail scams work (→ 16).
7. Keep the trading account separate from your main savings; a compromised bot should not be able to touch your other money.

**Why it's good:** Most retail "hacks" are credential leaks, not sophisticated attacks.

**Why it's bad / risks:** Security adds friction; people disable it for convenience. Some brokers' APIs have coarse permissions (full trading or nothing).

**Expert notes:** Assume your VPS might be compromised one day: what could an attacker do with the key on it? If the answer is "trade the account into the ground", reduce that (lower account balance, risk limits at the broker, alerts on unusual activity).

**Related:** → 16 Scams & fraud · → 18.30 VPS · → 19.24 Kill switches

---

## 19.30 — The testing pipeline

**Level:** 🟠 Advanced

**What it is:** A staged path from idea to real money, where each stage has pass/fail criteria:
1. **Research backtest** (→ 11) on clean data with realistic costs.
2. **Robustness tests:** parameter ranges, different periods, second data source, cost stress (e.g. 2× costs).
3. **Out-of-sample / walk-forward** test.
4. **Unit tests** for code (signal, sizing, risk checks).
5. **Replay/simulation** of the live bot on historical data (same code path as live).
6. **Demo/paper** for weeks (→ 19.17).
7. **Micro-live** with minimum size (e.g. 1 oz or a micro future).
8. **Scale-up** in steps, only if live behaviour matches expectations.

**What it's used for:** Catching strategy weaknesses and software bugs cheaply and early.

**How to use it:**
1. Write the pass criteria *before* each stage (e.g. "demo trades match backtest decisions 100%; average slippage ≤ $0.50/oz").
2. Example scale-up: months 1–3 at 0.25× intended risk, months 4–6 at 0.5×, then 1× only if drawdown stays within the backtest's expected range.
3. Any failed stage → go back, fix, and restart from that stage (not from the end).

**Why it's good:** Limits the cost of mistakes to the smallest possible size.

**Why it's bad / risks:** Slow and boring; tempting to skip stages after a few good demo weeks.

**Expert notes:** Expect live performance to be worse than backtest (costs, decay, overfitting). Decide in advance what level of underperformance means "stop" (e.g. live drawdown exceeds 1.5× the worst backtest drawdown, or results fall outside the backtest's 5th–95th percentile band) (→ 22.26).

**Related:** → 11 Backtesting · → 22.32 What to test first · → 22.33 Final checklist

---

## 19.31 — Hosting & operations

**Level:** 🟡 Intermediate

**What it is:** Where and how the bot runs day to day: home PC, VPS, or cloud, plus routine maintenance.

**What it's used for:** Keeping the bot running reliably and safely.

**How to use it:**
1. **Home PC:** fine for alerts and daily semi-automatic bots; risky for unattended trading (power cuts, updates, broadband).
2. **VPS** (→ 18.30): standard for 24/5 EAs and bots.
3. **Cloud functions/containers:** good for daily batch-style bots (run once a day after the close).
4. Operations routine: daily check of summary; weekly review of logs; monthly OS/library updates *on a test copy first*; quarterly kill-switch drill; document how to recover from scratch.
5. Disable automatic restarts of the operating system during trading hours (Windows updates are a classic bot killer).

**Why it's good:** Most bots fail through neglected operations, not bad maths.

**Why it's bad / risks:** Cost and complexity; an unpatched VPS is a security risk.

**Expert notes:** Write a one-page runbook: how to stop the bot, how to check positions, how to close everything manually from your phone, who to call at the broker. Test it while calm.

**Related:** → 18.30 VPS · → 19.28 Monitoring · → 20 Routines & SOPs

---

## 19.32 — Using AI/LLMs in bots

**Level:** 🟠 Advanced

**What it is:** Using machine learning or large language models (LLMs) to generate code, analyse news, or make trading decisions. "AI trading bot" is also a heavy marketing term used by scams (→ 16).

**What it's used for:** Legitimate uses: writing and reviewing code, summarising research, classifying news sentiment as one input among many, and checking logs. Risky uses: letting an LLM decide trades directly.

**How to use it:**
1. Use AI assistance for coding, then **read and test every line** (AI-written code often contains subtle look-ahead or sizing bugs).
2. If testing ML signals, use strict out-of-sample tests and count every model you tried (→ 22.27).
3. Never give an AI agent unrestricted trading credentials; keep the risk layer and kill switch outside its control.
4. Be sceptical of any "AI bot" sold with return claims.

**Why it's good:** Speeds up development and research; helps beginners learn.

**Why it's bad / risks:** ML models overfit noisy financial data easily; LLM outputs can be confidently wrong; backtests of LLM-based strategies can leak future knowledge from training data (the model "knows" what happened later).

**Expert notes:** Evidence that complex ML beats simple rules for a *single* market like gold, after costs, is limited. Professional quant firms use ML with large datasets, careful validation and many markets; retail-scale ML on one gold chart is mostly curve-fitting.

**Related:** → 19.9 Why bought bots fail · → 16 Scams · → 22.27 Luck vs skill

---

## 19.33 — Regulation: your money vs other people's

**Level:** 🟡 Intermediate

**What it is:** The UK legal line between trading your own money (generally unregulated as an activity — you're a client of a regulated broker) and doing things for others, which can be **regulated activities** under the Financial Services and Markets Act 2000 (FSMA) needing FCA authorisation.

**What it's used for:** Avoiding criminal offences and civil liability when you share or sell your bot or signals.

**How to use it:**
1. **Your own account:** you can automate it, subject to your broker's terms and market abuse law.
2. **Managing other people's money** (including running a bot on a friend's account, or trading "for" family/friends for a share of profits) can be the regulated activity of **managing investments**. Doing it without authorisation is a criminal offence under FSMA's "general prohibition".
3. **Copy/mirror trading:** the FCA treats copy trading where the client gives no manual input as portfolio management, with full conduct obligations (FCA copy-trading guidance ⏳).
4. **Signals and advice:** personal recommendations on CFDs/spread bets can be regulated **advice**; selling bots or signals that place orders on clients' accounts may be management or arranging. Some generic, non-personalised publications may fall under exclusions — get legal advice before relying on that.
5. **Promotion:** promoting CFDs/trading services to the public is a regulated financial promotion (s21 FSMA); "finfluencers" have been prosecuted ⏳.
6. **Market abuse:** spoofing (placing orders you intend to cancel to move price), wash trading and spreading false information are illegal for everyone under UK MAR, including retail algorithms.

**Why it's good:** Keeps you on the right side of the law and protects friends/family from informal schemes that end badly.

**Why it's bad / risks:** Grey areas exist; "I'm just helping friends" is not a defence. Unauthorised schemes also lose clients' FSCS/FOS protections.

**Expert notes:** Professional gold traders managing others' money work within authorised firms or as appointed representatives, with compliance oversight. Check the FCA Perimeter Guidance (PERG) and take legal advice before any arrangement involving other people's money. JPMorgan's 2020 settlement (about $920m) over precious-metals and Treasury spoofing shows regulators prosecute algorithmic manipulation (→ 15, → 16).

**Related:** → 17 UK tax & law · → 16 Scams · → 22.12 Signal & course sellers

---

## 19.34 — Go-live checklist

**Level:** 🟡 Intermediate

**What it is:** A final checklist before letting a bot trade real money.

**What it's used for:** Making sure nothing basic is missed.

**How to use it:** All must be "yes":
1. Strategy passed backtest, robustness and out-of-sample tests with realistic costs (→ 11, → 22.32).
2. Same signal code in backtest and live (→ 19.20).
3. Symbol specification checked: contract size, digits, min size, trading hours, swap (→ 19.8).
4. Risk layer limits set and tested: per-trade risk, max position, daily loss, max drawdown, order rate (→ 19.21).
5. Broker-side stops on every position (→ 19.22).
6. Kill switch tested; you can flatten from your phone (→ 19.24).
7. Reconciliation on start-up and periodically (→ 19.25).
8. Logging complete, no secrets in logs (→ 19.23).
9. Monitoring: heartbeat, daily summary, error alerts on two channels (→ 19.28).
10. Keys secured, 2FA on, read-only keys where possible (→ 19.29).
11. Demo/paper run completed with behaviour matching expectations (→ 19.17).
12. Micro-live size first; scale-up plan written (→ 19.30).
13. Stop criteria written ("I switch it off if…") (→ 22.33).
14. Tax and record-keeping understood (spread bet vs CFD vs futures, → 17).
15. Money at risk is money you can afford to lose entirely.

**Why it's good:** Checklists prevent the avoidable errors that cause most bot disasters.

**Why it's bad / risks:** A checklist doesn't make a strategy profitable; it only stops you losing for silly reasons.

**Expert notes:** Re-run the checklist after every code change, broker change or major market regime change.

**Related:** → 20 Routines, checklists & SOPs · → 22.33 Final checklist · → 12 Risk management
