# 23 — Trading Bots & Terminals · Part 3: 🟠 Advanced Features & Execution

> **Level:** 🟠 Advanced. Assumes you already run a bot or terminal from a dedicated trading wallet (→ 23.6), understand slippage, priority fees and MEV at the level of 5.8–5.10, and know the basic custody risks (→ 23.4).
>
> **Overview:** Parts 1 and 2 covered what the tools are and which ones exist. This part is about *using the advanced features well* and *knowing when they will fail you*: sniping and auto-buy filters, automated exits (TP/SL, trailing stops, DCA), copy-trading and wallet tracking, the fee-and-tip machinery that decides whether your transaction lands, multi-wallet management, how to measure whether you are actually getting good fills, a full troubleshooting table, and every bot-related scam we know of, with detection steps.
>
> **Honest framing:** advanced features mostly let you do things *faster and more automatically*. They do not create an edge. Automation applied to a losing approach just loses money faster, and the fastest automated features (auto-sniping in particular) are where retail traders are most outgunned by insiders and professionals. Every tool-specific fact here is marked ⏳ and changes often: check the tool's current docs, reached only through a link you have verified yourself. Not financial advice. UK reader: every swap is potentially a taxable disposal (→ 12).

**Contents**
- 23.17 — Sniping features: new-pair & migration snipes, auto-buy filters
- 23.18 — Limit orders, TP/SL, trailing stops & DCA in bots
- 23.19 — Copy-trade & wallet-tracking features
- 23.20 — Priority fees, Jito tips, MEV protection & landing rates
- 23.21 — Multi-wallet management & position tracking
- 23.22 — Speed: latency, RPC quality & measuring fill quality
- 23.23 — Failure modes: failed transactions, stuck sells, outages & rate limits (**includes the full troubleshooting table**)
- 23.24 — Bot scams: fake bots, cloned Telegram bots, phishing terminals & malicious extensions
- Part summary · Quick-reference card

---

## 23.17 — Sniping features: new-pair & migration snipes, auto-buy filters

**Level:** 🟠 Advanced

**What it is**
- **Sniping** means buying a token in the first seconds or blocks after it becomes tradable: at creation on a launchpad, when a pool is created on a DEX, when trading is enabled on an EVM contract, or when a bonding-curve token **migrates** (graduates) to a DEX pool (→ 8.8, 19.17).
- A **manual snipe** is you watching a feed (new pairs, "about to graduate", "migrated") and clicking a preset buy as fast as possible; the tool only supplies speed and presets.
- An **auto-snipe** (sometimes called an auto-buy or sniper task) is a rule you leave running: "if a new token appears that matches these filters, buy X SOL immediately, with these fees and this slippage". The bot buys without you looking at the chart.
- A **targeted snipe** watches one specific thing: a contract address you were given in advance, a known deployer wallet, a ticker, or a Twitter/X account that might post a CA. When it appears, the bot buys.
- **Migration snipes** target the moment a launchpad token completes its bonding curve and liquidity moves to a DEX pool (on pump.fun, migration has been to PumpSwap since 2025 ⏳). Some tools let you pre-set a buy that fires on migration.
- **EVM launch snipes** usually target the transaction that adds liquidity or calls an `enableTrading`-style function; EVM bots often offer "first block" or "dead-block" settings and can send through private builders ⏳ (→ 23.15).
- **Auto-buy filters** are the conditions a token must pass before the bot spends your money: dev holdings %, top-10 holder %, bundle %, sniper count, mint/freeze authority status, socials present, liquidity, market cap range, deployer history and so on.
- Most terminals implement filters by reading the same heuristic data they show on screen (bundle %, "insider" %, dev balance). These are estimates from the tool's indexer, not ground truth (→ 17.10, 17.11).
- Snipe settings normally include: buy amount, slippage, priority fee, tip/MEV mode, max market cap at entry, max number of buys per period, and an attached auto-sell (TP/SL) (→ 23.18).
- On launchpads, the very first buyers often include the developer's own bundled wallets, which buy in the same block as creation. You are competing with *them*, not just with other snipers (→ 9.6, 10.7).

**What it's used for**
- Getting an entry before a token is discovered by the wider market, on the theory that early entry gives the best risk-to-reward if the token runs.
- Catching migrations, where some traders expect a short burst of new buyers as the token appears on DEX screens.
- Executing a planned entry on a launch you have researched in advance (a known team, an announced CA, a scheduled fair launch) without fumbling the click.
- For defence: understanding sniper behaviour helps you read charts, because "snipers holding 25% of supply" is a key rug and dump signal on tokens you might buy later (→ 17.11, 20.4).

**How to use it (legitimate, defensive set-up)**
1. Decide whether you should snipe at all. If you have no specific reason to believe you can beat insiders on a launch, the honest default is *don't auto-snipe*; watch the first minutes and buy only what survives your checks.
2. Use a **separate, small snipe wallet** with a hard cap on its balance (→ 23.21). The balance is your maximum loss if every snipe goes to zero, which is a realistic outcome.
3. Set a **small fixed buy size**, sized as a lottery ticket. Many experienced traders size snipes so that ten consecutive zeros would be uncomfortable but not damaging (→ 8.2).
4. Turn on hard safety filters first: mint authority revoked, freeze authority revoked (Solana); no blacklist/tax-change/owner-mint functions or a passing honeypot simulation (EVM) (→ 17.6, 17.8).
5. Add concentration filters: maximum dev holding, maximum top-10 holder %, maximum bundle/insider %, maximum sniper count. Tight filters reject most tokens, which is the point.
6. Add deployer-history filters if your tool has them: reject deployers who have launched many tokens recently or whose previous tokens died quickly (→ 17.12).
7. Set a **maximum entry market cap** so the bot does not buy a token that has already been pumped by bundles by the time your transaction lands.
8. Cap frequency: maximum buys per hour/day and a daily loss limit. Without these, a burst of launches can drain the wallet in minutes.
9. Attach an exit automatically: a take-profit ladder and a stop or time-stop (→ 23.18). An auto-snipe without an auto-exit means you own dozens of dead tokens you never chose.
10. Use moderate slippage and MEV protection. Extreme slippage on a snipe is an invitation to be sandwiched or to buy the top of the first candle (→ 5.8, 23.20).
11. **Test-run in watch-only mode** if the tool offers alerts without buying: log what the filter *would* have bought for a week, then check how those tokens did (→ 23.29).
12. Review every snipe weekly: entry market cap, exit, fees, and whether the filter let through a rug it should have caught.

**Why it's good**
- Filters enforce discipline: a properly configured filter refuses tokens with obvious structural red flags that a rushed human might ignore.
- When a launch is genuinely known in advance (announced time, verified CA), a pre-set buy removes copy-paste errors and wrong-CA mistakes, which are a common source of loss (→ 17.4).
- Watch-only snipe filters are a cheap, safe way to study what launches look like and how quickly most of them die.
- Attached auto-exits mean the occasional early winner actually gets partially sold instead of round-tripping.

**Why it's bad / risks / limitations — the realistic odds**
- **Most launches go to zero.** On pump.fun, the share of tokens that ever complete the bonding curve has typically been reported around 1% or below (⏳ varies over time). An unfiltered auto-sniper is buying mostly from the other 99%.
- **Insiders are faster by construction.** A developer who bundles buys in the creation transaction or same block is always ahead of you; your "snipe" frequently buys *from* them or just before they sell (→ 9.6, 17.10).
- **Bundles defeat filters.** Developers split supply across many fresh wallets so the "top-10 %" and "dev holds" numbers look clean at the moment your filter checks them. Filters read the surface, and bundlers design the surface.
- **Honeypots and traps on EVM:** a token can pass a static check and still have owner-controlled tax or blacklist logic that switches on after you buy. Auto-snipers on EVM have historically been a favourite target of honeypot deployers (→ 9.4, 17.18).
- **Sniper-bait tokens:** some deployers launch tokens specifically designed to attract auto-snipers (perfect-looking metadata, fake socials, a "known" name), let the snipers buy, then dump supply into them within seconds. Repeated patterns like this are why filters must include deployer history.
- **Professional competition:** dedicated sniping operations run co-located infrastructure, staked connections and custom code. A retail terminal sharing infrastructure with thousands of other users rarely wins a pure speed race (→ 10.12, 23.22).
- **Fee drag:** each snipe pays the bot fee (commonly around 1% per side ⏳), priority fee, tip and rent. On small snipe sizes, fixed costs can be several percent of the trade before price moves at all (→ 23.20).
- **You buy the top of the first candle.** When many snipers fire at once, the later ones in the slot fill at much higher prices; your "early entry" can be the worst price of the first minute.
- **Data lag:** filters depend on the terminal's indexer. If the indexer is a few seconds behind, the bot can approve a token whose dev already sold or whose bundle wallets already moved.
- **Social filters are trivially faked:** a "has Twitter / has Telegram / has website" filter passes tokens with a brand-new account, a stolen image and a template site (→ 17.15, 17.16).
- **Legal and ethical boundary:** sniping your *own* launch with bundled wallets while presenting it as a fair launch is insider manipulation, and promoting tokens to UK users carries financial-promotion obligations ⏳ (→ 12, 23.31). Using sniping to buy other people's launches early is legal market activity; using it to disguise your own supply is not acceptable.

**Expert notes**
- The most useful single filter in practice is usually **deployer history**, because serial ruggers reuse funding sources and patterns. Pair it with funding-source checks where available (→ 17.12, 22.15).
- Treat "bundle %" and "insider %" as lower bounds. Fresh-wallet bundles funded through an exchange or a mixer often escape detection; manual Bubblemaps-style checks catch more (→ 17.13).
- Migration snipes have a different risk profile from creation snipes: the token has survived the curve, but early holders and the dev often sell into the migration bump. Watch for supply held by wallets that bought on the curve and are sitting on large unrealised gains.
- Many experienced traders who use sniping tools mostly use them as **fast alerting plus manual entry**, not true auto-buy. The bot does the watching; the human does the judging.
- An auto-sniper's expected value is dominated by the rare large winner. If your filter is tight enough to avoid most rugs, it may also be tight enough to miss most winners; check this honestly in the watch-only log (→ 8.15).
- Copy-sniping a "known sniper" wallet means you land after that wallet by definition, so you become its exit liquidity if it sells into the first wave (→ 22.19).
- On EVM, settings like "anti-rug" (front-run a liquidity removal with a sell) or "anti-blacklist" rely on the bot seeing the malicious transaction in a mempool and outbidding it. They are best-effort, fail against private transactions, and should never be the reason you take a trade ⏳.
- Keep a **kill switch**: one button or command that pauses all snipe tasks. When a launchpad has an incident or a wave of copycat scams appears, you want auto-buying off immediately (→ 23.30).

**Worked example (hypothetical)**
- A trader sets up a watch-only snipe filter on a Solana launchpad feed: mint and freeze revoked, dev holds under 5%, top-10 under 30%, bundle under 10%, deployer has launched fewer than 3 tokens in 30 days, entry market cap under a set level, buy size 0.1 SOL.
- Over a week, the log shows the filter would have bought 60 tokens. The trader checks each one an hour later: most are down heavily, several show the dev selling within minutes despite passing the filter, and a handful are up.
- Adding fees (bot fee, priority fee, tip, rent) and realistic fills (entry later in the slot than the first sniper) to the log turns the result negative, because the few winners did not pay for the many small losses plus costs.
- The trader tightens deployer and funding-source checks, re-runs the log for a second week, and decides to use the filter only as an alert feed, buying manually after watching the first few minutes of trading.

**Related:** → 8.8 Sniping new launches · 9.6 Bundled launches · 17.10 Bundle detection · 17.11 Sniper & insider supply · 17.12 Dev wallet forensics · 23.18 TP/SL · 23.20 Priority fees & tips · 23.29 Backtesting & paper trading

---

## 23.18 — Limit orders, TP/SL, trailing stops & DCA in bots

**Level:** 🟠 Advanced

**What it is**
- A **limit buy** waits until price (or market cap) falls to your level, then sends a market swap. A **limit sell** waits for price to rise to your level, then sends a market swap. In most bots and terminals these are *off-chain triggers*: the platform watches price and fires a swap when the condition is met ⏳.
- **Take-profit (TP)** is a limit sell expressed relative to entry (e.g. sell 50% at +100%). A **TP ladder** is several of these at different levels.
- **Stop-loss (SL)** sells when price falls to a level (e.g. −40% from entry). It is a *trigger for a market sell*, not a guaranteed exit price.
- **Trailing stop** follows price upward and sells if price falls a set percentage from the highest level seen since it was armed (e.g. sell if price drops 30% from peak).
- **Time stop** sells if the position has not reached a target within a time window (e.g. exit after 2 hours if not up). Some tools offer this; otherwise you set an alarm.
- **DCA (dollar-cost averaging)** splits one buy or sell into equal chunks over time. On Solana, Jupiter's recurring orders are an on-chain-style keeper service; terminal DCA is usually off-chain scheduling ⏳.
- **Conditional auto-sells** found in some tools: sell if the dev sells, sell on migration, sell if liquidity drops, sell if a tracked wallet sells ⏳.
- Triggers can be based on **price**, **market cap**, or **percentage from entry**. Market cap and price are the same thing scaled by supply; percentage-from-entry depends on the tool knowing your true average entry.
- The trigger is checked against the tool's price feed. That feed can differ from the chart you are looking at, especially across multiple pools or right after migration.

**What it's used for**
- Executing an exit plan written before entry, so emotion and screen time do not decide your sells (→ 8.5).
- Taking initials out automatically at 2× and leaving a moonbag (→ 8.6).
- Limiting damage on slow bleeds and failed breakouts, where a stop does work reasonably well.
- Buying a pullback without watching the chart (limit buy at a support level).
- Exiting large positions in small pieces to reduce price impact (DCA sell).

**How to use it**
1. Write the plan in market-cap terms first: entry cap, TP levels, stop level, time stop. Market cap is easier to reason about than raw price for memes with tiny unit prices.
2. Set the TP ladder immediately after the buy confirms, not "later". Many tools let you attach a ladder to the buy preset itself ⏳.
3. Check the order's **slippage and fee settings separately** from your manual presets; triggered sells often use their own settings, and a too-low sell slippage means the TP fires but fails.
4. Size stops for the token's volatility. Memes routinely wick 30–50% intraday; a −15% stop on a new launch will often trigger on noise (→ 8.7).
5. Before relying on a stop, check pool depth: estimate what your full position would receive if sold at the stop price (→ 5.11, 10.4). If that number is far below the stop value, the stop is cosmetic.
6. For a trailing stop, choose the trail width *and* the activation level. Many traders activate the trail only after a first TP has hit, so the stop never sells the whole position at a loss.
7. For DCA sells, choose chunk size so each chunk's price impact stays small (often under 1–2%), and an interval long enough for arbitrage and new buyers to refill the pool.
8. After a migration or pool change, check that open orders still point at the right pool and token; some tools cancel or orphan orders on migration ⏳.
9. Confirm orders are visible in the tool's order list and, after they fire, check the actual fill on the explorer (→ 23.22).
10. Keep enough SOL/ETH in the wallet for fees and rent. A triggered sell that fails for "insufficient SOL" is one of the most common avoidable failures (→ 23.23).

**Why it's good**
- Automated TPs are the easiest way to turn a lucky spike into realised profit; spikes in memes can last minutes.
- Removes the decision from the moment of maximum emotion, when people most often freeze or chase.
- DCA sells meaningfully reduce impact on large exits in thin pools.
- Trailing stops let you hold runners without needing a top-picking prediction.

**Why it's bad / risks / limitations — why stop-losses slip**
- **A stop is a trigger, not a price.** When the trigger fires, the bot sends a market sell into whatever the pool looks like by the time the transaction lands. In a fast crash, that can be far below the trigger.
- **Gaps happen inside one block.** A dev or whale can dump a large amount in a single transaction; price moves from above your stop to far below it without ever "trading through" the levels in between.
- **Thin liquidity multiplies the slip.** In a constant-product pool, price is proportional to the square of the quote reserve, so as SOL leaves the pool the price falls faster than linearly, and your own sell then adds impact on top (→ 10.2, 10.4).
- **Everyone's stops fire together.** Many traders cluster stops at round numbers; a dip that triggers them creates a cascade of market sells, each landing worse than the last.
- **Congestion during crashes.** Crashes coincide with fee spikes and RPC load. A stop sent with your normal priority fee may not land for several slots, or at all (→ 23.20).
- **Slippage caps can make the stop fail instead of slipping.** If sell slippage is too tight, the stop reverts while price keeps falling; if too loose, it fills at whatever is left and can be sandwiched (→ 5.8).
- **Rugs bypass stops completely.** If liquidity is pulled or a freeze authority is used, there is nothing to sell into (→ 9.2). Stops do not protect against rug risk; position sizing does (→ 17.30).
- **Off-chain triggers depend on the platform.** If the terminal's price feed lags, its servers are down or it is rate-limited, the stop does not fire. Your order lives on their server, not on-chain ⏳.
- **Custody:** for an off-chain trigger to fire while you sleep, the platform must be able to sign for your wallet. That is the same custody risk as the bot itself (→ 23.4).
- **Trailing stops whipsaw.** A 20% trail on a token that wicks 35% regularly will sell you near local lows repeatedly.
- **Percentage-from-entry errors:** if you bought in several pieces or transferred tokens in, the tool may compute the wrong average entry and fire TPs or stops at unintended levels.

**Expert notes**
- Model expected stop fill as **trigger price × (1 − gap risk) × (1 − your own impact) − fees**. Gap risk is largest on new, thin, insider-heavy tokens and smallest on deep, older pools.
- For thin tokens, many traders replace hard stops with **time stops plus smaller size**: if it has not worked in N minutes, exit in calm conditions instead of in a crash.
- Put the first TP where you recover your initial stake (→ 8.6). After it fills, the remaining position can tolerate a wide trailing stop because the downside is "house money".
- A **staggered stop** (sell a third at −30%, a third at −45%, the rest at −60%) reduces the damage of a single bad fill, at the cost of complexity.
- Use market-cap triggers rather than percentage triggers when you add to positions; market-cap triggers do not depend on the tool computing your average entry correctly.
- Limit buys at round numbers are crowded; a slightly off-round level fills more often before the crowd.
- Visible limit orders (e.g. on public keeper systems) can be seen and gamed; off-chain terminal triggers are private but custodial. There is no free option ⏳.
- Compare the fill of a triggered sell with a manual sell at the same moment occasionally (→ 23.22). If triggered sells are consistently worse, raise their priority fee or tighten their slippage.

**Worked example 1 — a TP ladder (hypothetical)**
- Buy 1 SOL of a token at $100k market cap. Plan: sell 50% at $200k (recovers roughly the 1 SOL stake before fees), 25% at $500k, 15% at $1M, keep 10% as a moonbag with a 40% trailing stop activated after the first TP.
- If the token reaches $500k and falls back to $150k, the ladder has sold 75% at 2× and 5×, and the trailing stop on the moonbag sells near $300k (40% below the $500k peak). Without the ladder, the same trader holding everything would be up only 1.5× at $150k, if they sell at all.
- After the bot's per-trade fee (assume 1% per side for illustration ⏳), priority fees and impact, realised returns will be a few percent below these headline multiples; account for that in the journal.

**Worked example 2 — why a −25% stop realised about −88% (hypothetical, constant-product pool)**
- Entry: 1 SOL. At the stop trigger (−25%), the position is worth 0.75 SOL at spot price and the pool holds 15 SOL on the quote side.
- *No gap case:* the bot sells 0.75 SOL worth into a 15 SOL reserve. Selling tokens equal to 5% of the token reserve returns about 0.75 / 1.05 ≈ 0.714 SOL, so impact alone takes about 4.8%. After a 1% bot fee the stop realises about 0.707 SOL: roughly −29%, not −25%.
- *Gap case:* before the stop transaction lands, a large holder sells and the pool's SOL reserve drops from 15 to 6 SOL. Because price ∝ (SOL reserve)² when k is constant, price falls to (6/15)² = 16% of the trigger price.
- Your position is now worth 0.75 × 0.16 = 0.12 SOL at spot; selling it into a 6 SOL reserve returns about 0.12 / 1.02 ≈ 0.118 SOL, then the fee takes it to about 0.116 SOL.
- The "−25% stop" realised about −88%. The stop *did* fire; the market simply moved before and during execution. This is what "stops slip on thin liquidity" means in practice.

**Worked example 3 — DCA sell (hypothetical)**
- A position worth 10 SOL at spot sits in a pool with 50 SOL on the quote side. A single sell (tokens equal to 20% of the token reserve) returns about 10 / 1.2 ≈ 8.33 SOL: about 17% impact.
- Selling in ten 1 SOL chunks, each with arbitrage and new buyers partly refilling the pool between chunks, would cost about 2% impact per chunk if the pool fully recovered each time. Reality is in between, and price can also trend against you while you DCA.

**Related:** → 5.12 Limit orders & DCA · 8.5 Exit strategies · 8.6 Initials & moonbags · 8.7 Stop losses · 10.4 Price impact calculations · 17.28 Exit protocols when rug signals appear · 23.20 Priority fees · 23.22 Measuring fill quality

---
