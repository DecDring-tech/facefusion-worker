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

## 23.19 — Copy-trade & wallet-tracking features

**Level:** 🟠 Advanced

**What it is**
- **Wallet tracking** means following specific wallets and getting alerts when they buy, sell or receive tokens. Terminals and dedicated tools (GMGN, Cielo, Birdeye and others ⏳) show tracked-wallet activity in a feed, on charts and in Telegram alerts (→ 22.5).
- **Copy-trading** goes a step further: the bot automatically places a trade in *your* wallet when a tracked wallet trades. You set rules for how much, when and under what conditions.
- Common copy settings ⏳: **fixed amount** (always buy 0.2 SOL), **proportional/ratio** (buy X% of what they buy), **max per trade**, **max total exposure per token**, **copy buys only / copy sells too**, **minimum and maximum market cap**, **minimum liquidity**, **token blacklist**, **delay or confirmation**, and **attached TP/SL** (→ 22.18).
- **Sell mirroring** options: sell the same percentage they sell, sell everything when they sell anything, or ignore their sells and use your own exits (→ 22.20).
- **Multi-wallet confluence** features: only buy when two or more tracked wallets buy the same token within a window (→ 22.21).
- Tracking data comes from the tool's indexer reading on-chain transactions. Labels such as "smart money", "KOL" or "sniper" are the tool's classifications, not verified facts (→ 22.12).
- The tracked wallet's transaction must land on-chain, be indexed, trigger the rule, and then *your* transaction must be built, sent and landed. Every step adds delay (→ 22.19).

**What it's used for**
- Learning: watching how consistently profitable wallets enter, size and exit teaches more than any thread.
- Alerting: getting a heads-up that a wallet you trust has bought, so you can research and decide yourself.
- Partial automation: copying a small, capped amount of a carefully vetted wallet's buys while managing your own exits.
- Defence: tracking known dev wallets, rugger clusters and insider wallets on tokens you hold, so you get an alert the moment they sell (→ 17.27).

**How to use it**
1. Prefer **tracking with alerts** over automatic copying until you have vetted a wallet over weeks, not days (→ 22.11).
2. Vet each wallet: realised (not unrealised) PnL, number of trades, consistency across market conditions, average hold time, and whether its "wins" are mostly early insider entries you could never replicate (→ 22.11, 22.12).
3. Exclude wallets that are clearly bots: hundreds of trades a day, sub-second holds, arbitrage patterns. Copying them adds your latency to a strategy whose edge *is* latency (→ 22.14).
4. Use a **dedicated copy wallet** with a capped balance, separate from manual trading, so you can measure copy results cleanly (→ 23.21).
5. Set **fixed small amounts** rather than proportional size. Proportional copying of a whale can produce a trade far larger than you intended.
6. Set **max market cap at entry** and **max price move since their buy** if available ⏳, so you do not buy after the move has already happened.
7. Set **minimum liquidity** so you are not copying into pools you cannot exit.
8. Decide on exits: many experienced users copy entries but use their own TP ladder, because mirroring a wallet's sells means selling after them, into their selling (→ 22.20).
9. Turn on a **per-token cap** so repeated buys by the same wallet (or a wallet splitting buys) do not stack your exposure.
10. Review weekly: your fill vs their fill on each copied trade, your PnL vs theirs, and how many of their trades you even managed to copy (→ 23.22).
11. Remove wallets quickly when behaviour changes. Good wallets go cold, get sold, or start farming followers.

**Why it's good**
- Wallet tracking is one of the few information sources that is not pure marketing: on-chain actions cost real money.
- Alerts on dev and insider wallets of your own positions are a genuinely useful defensive tool.
- Copying with strict caps and your own exits can be a structured way to gain exposure to tokens you would otherwise miss.
- Seeing your fill vs the leader's fill quantifies latency costs clearly, which is a useful lesson in itself.

**Why it's bad / risks / limitations**
- **You always buy higher.** By the time your copy lands, the tracked wallet's own buy (and other copiers' buys) has moved price; on thin tokens the difference can be large (→ 22.19).
- **Follower farming:** some wallets are run specifically to be copied. They buy, wait for copiers and alert-followers to push price, then sell into them. Your copy buy *is* their profit (→ 22.22).
- **Hidden alt wallets:** a public "smart" wallet can buy a small amount while linked wallets hold much more, so the visible trade is bait (→ 22.15).
- **Cooked PnL:** wallets can show impressive numbers from a few lucky trades, from tokens received free, or from insider allocations you cannot replicate (→ 22.12).
- **Sell mirroring is structurally late.** Their sell lands, then yours; on a dump, you sell after them and possibly after every other copier.
- **Copying bots and snipers** inherits their risk without their speed. Their strategy may rely on landing in the first block; yours lands several slots later.
- **Data errors:** misread transfers, airdrops or internal moves can be classified as buys or sells and trigger copies that make no sense.
- **Volume of trades:** an active wallet can trigger dozens of copies a day; fees alone can sink the strategy even if the leader is profitable.
- **Sold wallet lists** and "alpha groups" sharing wallets are often recycled, already-crowded, or deliberately seeded with bait wallets.

**Expert notes**
- Measure **copy slippage**: your average entry price divided by the leader's entry price, minus one. If it is consistently above the leader's typical profit per trade, the copy cannot work no matter how good the leader is.
- The best use of copy features is often **inverse**: tracking wallets you have identified as serial ruggers, bundlers or dumpers and avoiding or exiting tokens they touch.
- Confluence of several *independent* wallets is more informative than one wallet's buy, but check they are actually independent (shared funding sources mean one actor) (→ 22.15, 22.21).
- A wallet that publicly appears on leaderboards and in KOL posts is more likely to be crowded or farming; the most useful wallets are often obscure and found by reverse-engineering early buyers of past winners (→ 22.10).
- Copy delays of a few seconds are not always bad: a short delay lets you skip trades the leader exits almost immediately, which can filter out some bait.
- Track the **fee split**: some tools charge the same per-trade fee on every copy, so a high-frequency leader turns into a high-fee strategy for you ⏳.
- Copy-trading another person's trades is legal, but paying or being paid to promote tokens to copiers without disclosure is a financial-promotion and ethics problem (→ 12, 23.31).

**Worked example (hypothetical)**
- A trader copies a vetted wallet with fixed 0.2 SOL buys, max entry market cap $300k, own exits (50% at 2×, trailing stop on the rest).
- Over a month, the leader's average entry on copied tokens was at about $80k market cap; the trader's copies landed at about $110k on average, because of indexing delay plus other copiers. That is about 37% worse entry.
- The leader's median win was about 2×; at 37% worse entry, the trader's median win shrank to about 1.45× before fees, and many leader trades that were small wins became small losses for the copier.
- The trader switches the wallet to alert-only, uses alerts as a research prompt, and keeps automatic copying only for a second wallet whose typical holds are hours, not minutes, where latency matters less.

**Related:** → 8.12 Copy trading · 22.11 Vetting a wallet · 22.12 Fake smart money · 22.18 Copy settings · 22.19 Latency · 22.22 Copy-trade traps · 23.21 Multi-wallet management · 23.22 Fill quality

---

## 23.20 — Priority fees, Jito tips, MEV protection & landing rates

**Level:** 🟠 Advanced

**What it is**
- On Solana, every transaction pays a **base fee** (5,000 lamports, i.e. 0.000005 SOL, per signature ⏳). This is tiny and does not change with congestion.
- The **priority fee** is optional: you set a **compute-unit (CU) price** in micro-lamports and a **CU limit**; the fee = CU price × CU limit. Under current rules the priority fee goes to the block-producing validator and is charged on the CU limit you *request*, not what you use ⏳ (→ 5.9).
- A **Jito tip** is a separate SOL transfer to one of Jito's tip accounts, included in a transaction or bundle sent through Jito's block engine. Jito documents a minimum tip (1,000 lamports at the time of writing ⏳); competitive tips are usually far higher and change with demand.
- **Bundles** are up to 5 transactions executed in order and all-or-nothing through Jito ⏳. If any transaction in the bundle fails, the bundle is not included.
- **Third-party "fast send" or landing services** also exist: they forward your transaction through staked connections or multiple paths, and many require their own tip transfer ⏳. Terminals often send one trade through several paths at once.
- **MEV protection** on Solana generally means sending your transaction privately (bundles or protected senders) rather than through paths where it can be seen and sandwiched before landing. It reduces, but does not eliminate, sandwich risk (→ 10.6).
- On EVM chains, the equivalent levers are the **EIP-1559 priority fee**, **builder payments/bribes** via private routes, and **private RPCs** such as Flashbots Protect or MEV Blocker ⏳ (→ 23.27).
- **Landing rate** is the fraction of your sent transactions that are included in a block within your time window. **Success rate** is the fraction that land *and* execute without error. Both matter and are different.

**What it's used for**
- Getting buys and sells included quickly during congestion: launches, migrations, crashes.
- Protecting larger trades from sandwiching.
- Making automated orders (TP/SL, snipes) reliable enough to trust.

**How to use it**
1. Start from your tool's presets ("Fast", "Turbo", "Anti-MEV") and look at what each actually sets: CU price, CU limit, tip amount and send route ⏳.
2. Express all fees **in SOL and as a percentage of trade size**. A fee that is invisible on a 5 SOL trade can be the main cost of a 0.05 SOL trade.
3. Set fees per action type: modest for routine buys, higher for exits in a crash, highest only for genuinely time-critical trades. Many tools allow separate buy and sell fee presets ⏳.
4. Turn on MEV protection for any trade where your slippage tolerance times your trade size is meaningful money (→ 5.10).
5. Watch landing: count how often trades fail to land or land late with your current settings (→ 23.22). Raise fees only if landing, not slippage, is the problem.
6. Check failed transactions on the explorer to separate causes: slippage exceeded, blockhash expired, insufficient SOL, compute budget exceeded (→ 23.23).
7. Revisit settings when network conditions change; a preset that was fine in a quiet week can be useless during a mania.

**Why it's good**
- Correctly tuned fees materially improve fill reliability in hype periods.
- MEV-protected routes can save more than they cost on larger trades by avoiding sandwiches.
- Because the Solana priority fee is CU price × CU limit, tools that set tight CU limits can pay the same CU price for less total SOL.
- Bundles give atomicity: either the whole sequence executes or nothing does.

**Why it's bad / risks / limitations — the trade-offs**
- **Fees are a guaranteed cost; the benefit is probabilistic.** You pay the priority fee whenever the transaction lands, even if it then fails on slippage.
- **Failed-but-landed transactions still cost base + priority fees.** Spamming retries with rising fees during a crash is a fast way to lose money without selling anything.
- **Tips depend on route behaviour.** Because a Jito tip is an instruction inside the transaction or bundle, it is generally only paid when that transaction or bundle executes successfully; a bundle that fails is not included at all. Behaviour of third-party senders varies, so check your tool's documentation ⏳.
- **Fee wars favour professionals.** Bots optimised for latency pay whatever it takes on the trades that matter to them; a retail user bidding up fees is mostly competing with other retail users.
- **Private routes can land more slowly.** Sending only through Jito means only Jito-client leaders can include your bundle; most stake runs it today ⏳, but not all slots, so there can be short gaps.
- **MEV protection is not absolute.** Sandwiching moved into private arrangements after Jito closed its public mempool in 2024, and some validators were reported to sandwich directly ⏳ (→ 10.6).
- **Over-tipping hides losses.** A trader who never looks at fees can lose a large fraction of a small account to tips and priority fees alone.
- **CU limit misconfiguration:** too low and the transaction fails with "compute budget exceeded"; too high and you overpay for the priority fee.

**Expert notes**
- Think in **fee per unit of urgency**: an exit from a rugging token is worth paying for; a routine entry into a token you could buy in five minutes usually is not.
- The landing problem is often the **send path**, not the fee size: stale blockhashes, an overloaded RPC, or not using staked connections. Doubling the fee does not fix a bad path (→ 10.12, 23.22).
- Many tools send the same signed transaction via several routes at once; it can only land once because the signature is unique. This improves landing at the cost of paying tips to whichever route wins ⏳.
- Some aggregators and terminals offer **dynamic priority fees** based on recent fee levels for the accounts your transaction touches ⏳. These usually beat static guesses, but check the caps so a spike does not cost you a large fee on a small trade.
- On EVM, a too-low priority fee causes a *stuck* transaction (pending), which blocks later transactions with higher nonces; on Solana, a too-low fee usually means the transaction simply expires (→ 23.23).
- Keep fees in your trade journal as a separate column; across hundreds of trades, total fees are often the single largest controllable cost (→ 8.16).
- Tip and priority-fee levels that "work" change with demand; treat any number you read in a guide, including this one, as an example, not a recommendation ⏳.

**Worked example — what a round trip really costs (hypothetical numbers ⏳)**
- Assumptions: per-trade bot fee 1% each side; priority fee 0.001 SOL per transaction (e.g. CU limit 200,000 × CU price 5,000,000 micro-lamports = 10¹² micro-lamports = 1,000,000 lamports); Jito tip 0.001 SOL per transaction; base fee 0.000005 SOL. Token-account rent of roughly 0.002 SOL is paid on first buy and mostly recoverable by closing the account later, so it is left out.
- **0.5 SOL trade:** buy side = 0.005 (bot fee) + 0.001 + 0.001 + ~0 = ~0.007 SOL; sell side about the same. Round trip ≈ 0.014 SOL ≈ **2.8%** of the position, before price impact, slippage or MEV.
- **0.05 SOL trade:** buy = 0.0005 + 0.001 + 0.001 = ~0.0025 SOL; sell about the same. Round trip ≈ 0.005 SOL ≈ **10%** of the position. The token must rise about 10% just for you to break even.
- **Failed attempts:** if two sell attempts land but fail on slippage before the third succeeds, you pay roughly 2 × 0.001 SOL in extra priority fees (tips generally not, if the route only pays on success ⏳). On the 0.05 SOL position that adds another ~4%.
- **Tighter CU limit:** the same CU price with a 100,000 CU limit halves the priority fee to 0.0005 SOL. If your swap only needs about 80,000 CU, that is free savings; if it needs 150,000, the transaction fails.
- **Lesson:** fixed per-transaction costs dominate small trades. Either trade larger (within your risk limits) or lower fees and accept slower landing on non-urgent trades.

**Related:** → 3.9 Gas & fees · 5.9 Priority fees & tips · 5.10 MEV & sandwiches · 10.6 MEV in depth · 10.12 RPC infrastructure · 19.25 Transaction ordering & MEV · 23.22 Measuring fill quality · 23.26 Solana execution technically

---

## 23.21 — Multi-wallet management & position tracking

**Level:** 🟠 Advanced

**What it is**
- Most terminals and Telegram bots let you create or import **several wallets** under one account and choose which wallet(s) each trade uses ⏳.
- **Multi-wallet buy** sends the same buy from several wallets at once, often with randomised amounts; **multi-wallet sell** sells a token from all selected wallets ⏳.
- **Position tracking** is the tool's view of what you hold: token, size, average entry, unrealised and realised PnL, fees paid, and sometimes a trade history export.
- Wallet roles commonly used by organised traders: **vault** (cold, never connected to bots), **funding/hub** wallet, **manual trading** wallet, **snipe** wallet, **copy-trade** wallet, and **burner** wallets for risky interactions (→ 2.8).
- Position data comes from the tool's own records plus on-chain reads. It often excludes trades made outside the tool, transfers in, airdrops, and fees paid elsewhere.

**What it's used for**
- Separating strategies so you can measure each one honestly (snipes vs copies vs manual trades).
- Limiting blast radius: a compromised or drained wallet only exposes its own balance.
- Running tighter risk limits per wallet (each wallet's balance is its own hard cap).
- Keeping clean records for tax: one wallet per purpose makes the trail easier to follow (→ 12.5).
- Privacy: not linking every trade to one public address that others can track and copy or front-run (→ 22.2).

**How to use it**
1. Draw your wallet map on paper first: which wallet holds what, which ones bots can sign for, and how money flows between them. Keep the vault *outside* every bot.
2. Fund trading wallets from a single hub, and sweep profits back to the hub or vault on a schedule (e.g. daily or after any trade that more than doubles).
3. Name wallets clearly in the tool ("SNIPE-01", "COPY-A") and record their addresses in a private, offline note.
4. **Export and back up the private key of every wallet** the tool generates, stored like a seed phrase, so you are not dependent on the tool being online (→ 23.6).
5. Set per-wallet balance caps and stick to them; a strategy that needs more money than its cap should be reviewed, not topped up.
6. Use multi-wallet buys only for your own legitimate reasons (spreading entries, separating strategies) and never to fake demand, disguise ownership of a token you are promoting, or simulate many holders.
7. Reconcile weekly: compare the tool's PnL with on-chain reality using a portfolio tracker or explorer, including fees and rent (→ 23.22).
8. Export trade history regularly to your own spreadsheet or tax tool; tools can shut down or change data retention without notice ⏳ (→ 12.5).
9. Close empty token accounts on Solana periodically to recover rent, using a reputable tool or the bot's own function ⏳.
10. Retire wallets that have been exposed: if a key may have leaked or a wallet interacted with something suspicious, sweep and stop using it.

**Why it's good**
- Clean separation lets you see which strategies actually make money; mixed wallets hide losing strategies inside winning ones.
- Smaller balances per wallet reduce the cost of any single compromise, bug or mistake.
- Multiple wallets make you harder to track and copy, which matters if you trade size in thin tokens.
- Regular sweeps make profits real and protect them from the most exposed part of your set-up.

**Why it's bad / risks / limitations**
- **More wallets = more keys to protect.** If they all live inside one bot account, they all share one point of failure: the account and the bot's key management (→ 23.4).
- **Tool PnL is often wrong.** Average entries can be skewed by transfers, partial fills, airdrops and dust; fees and rent may be excluded; realised vs unrealised can be mislabelled.
- **Linkability:** funding all wallets from one hub links them on-chain. Anyone running a clustering tool can see they are related (→ 22.15). Separation is organisational, not anonymity.
- **Multi-wallet buying looks like bundling.** If you buy one token from many linked wallets, analysts and filters may flag you as an insider or bundler, and the same behaviour by a token's own team is a classic manipulation pattern (→ 9.6, 17.10).
- **Ethics and law:** using multiple wallets to inflate holder counts, create fake volume or hide your share of a token you promote is market manipulation (→ 10.13, 23.31).
- **Tax complexity:** transfers between your own wallets are not disposals, but tools may mislabel them as sales or purchases; keep your own records (→ 12).
- **Operational errors:** selling from the wrong wallet, forgetting a wallet holds a position, or leaving funds in a wallet you later lose access to.

**Expert notes**
- Give each wallet a **purpose, a cap, a sweep rule and an end date**. Wallets without an end date accumulate risk and junk.
- Keep one wallet that is *never* used for automated features; use it for manual exits if the bot misbehaves.
- For important positions, check the holdings directly on an explorer, not only in the tool. If the tool shows a position the chain does not, believe the chain.
- When reconciling, compute **net SOL in vs net SOL out per wallet** over the period. It is the simplest PnL that cannot be distorted by token pricing errors.
- Some tools offer "wallet groups" for multi-wallet sells; test with tiny amounts first, because a misconfigured group sell can dump positions you meant to keep ⏳.
- If you ever need to prove ownership of funds (exchange source-of-funds checks are common in the UK), a clean wallet map and exported histories save weeks of back-and-forth (→ 5.15, 12).

**Worked example (hypothetical)**
- Set-up: vault (hardware wallet, never connected), hub (software wallet), and three bot wallets: MANUAL (cap 3 SOL), SNIPE (cap 1 SOL), COPY (cap 1.5 SOL).
- Each Sunday the trader sweeps anything above the cap back to the hub, exports each wallet's history, and records net SOL in/out.
- After a month: MANUAL is +1.2 SOL net, COPY is −0.4 SOL, SNIPE is −0.7 SOL. The tool's PnL screen had shown SNIPE as roughly break-even because it valued dead tokens at stale prices and ignored fees.
- The trader pauses SNIPE, halves COPY's cap, and keeps MANUAL as is. Without separate wallets, the combined result (+0.1 SOL) would have hidden two losing strategies.

**Related:** → 2.8 Wallet architecture · 12.5 Record keeping · 22.15 Wallet clustering · 23.4 Custody risk · 23.6 Setting up safely · 23.28 Key management for self-built bots

---

## 23.22 — Speed: latency, RPC quality & measuring fill quality

**Level:** 🟠 Advanced

**What it is**
- **Latency** is the time between a decision (your click or a bot's trigger) and your transaction being included in a block. It has several parts: data delay (how stale the price you saw was), build time, send time, and the wait for a leader to include it.
- Solana produces a slot roughly every 400 milliseconds ⏳; **slot delta** (landed slot minus the slot when you clicked or when the trigger fired) is a simple, objective latency measure.
- **RPC quality** covers how fresh the RPC's view of the chain is, how fast it forwards transactions, whether it uses staked connections, and how often it rate-limits or drops requests (→ 10.12).
- **Fill quality** is how good your execution was relative to what you expected. Core measures:
  - **Quoted price:** what the tool showed (or the aggregator quote) when you clicked.
  - **Effective price:** SOL actually spent divided by tokens actually received (or the reverse for sells).
  - **Execution slippage:** (effective − quoted) ÷ quoted, in percent or basis points.
  - **All-in cost:** execution slippage plus bot fee, priority fee, tip and rent as a percentage of the trade.
  - **Markout:** how price moved after your fill (e.g. 10 s, 60 s, 5 min). Consistently negative short-term markouts on buys mean you are buying local tops.
- Your **expected** price should already include predictable price impact for your size; the *unexpected* part (movement during latency, sandwiching, competing fills) is what speed and routing can improve.

**What it's used for**
- Checking whether a tool's "fast" claims are true for *your* trades.
- Comparing tools, settings and routes with real data rather than marketing.
- Spotting sandwiching and bad routing.
- Deciding whether paying more fees actually improves results (→ 23.20).

**How to measure it**
1. Record at click time: token, side, size, the quoted output (or the displayed market cap/price), time, and the current slot if your tool shows it (or use the time and check the slot on an explorer).
2. After the trade, open the transaction on an explorer (Solscan, SolanaFM, Etherscan, Basescan ⏳). Record the **slot/block**, **block time**, tokens received or SOL received, and all fees paid.
3. Compute effective price = SOL in ÷ tokens out (buys) or SOL out ÷ tokens in (sells), using raw amounts adjusted for decimals (→ 19.4).
4. Compute execution slippage vs the quote and all-in cost including fees.
5. Compute slot delta: landed slot − click slot. Track the median and the worst 10% over many trades, not individual results.
6. Check the transactions immediately before and after yours in the same slot on that pool. The same signer buying just before and selling just after you indicates a sandwich (→ 5.10, 10.6).
7. Record markouts: note price 60 seconds and 5 minutes after the fill. A tool can have great execution and still have you consistently buying spikes; markouts reveal that.
8. Track **landing and success rates**: sent vs landed vs succeeded, per tool and per fee preset.
9. Compare tools fairly: same token type, similar size, similar time of day; ideally alternate tools trade by trade rather than week by week.
10. Every so often, compare a terminal fill with an aggregator quote (e.g. Jupiter on Solana ⏳) taken at the same moment, to check routing quality.

**Why it's good**
- Turns vague feelings ("this bot feels slow") into numbers you can act on.
- Shows the real cost of fees and latency, which are otherwise invisible in a PnL total.
- Detects sandwiching and bad routing, which can cost more than fees.
- Helps you decide when speed matters to your strategy and when it does not.

**Why it's bad / risks / limitations**
- Small samples lie. A handful of trades says little; you need dozens per setting before differences mean anything.
- Quotes on memecoins move constantly; "quoted price" depends on exactly when the tool snapshotted it, which you may not know.
- Block time on explorers is approximate; slot numbers are more reliable for latency comparisons.
- Tool-reported "execution time" may measure only part of the pipeline (e.g. until the RPC accepted the transaction, not until it landed).
- Optimising for speed can push you into the most competitive, most insider-dominated trades, where being fast still means being last (→ 23.17).
- Running your own RPC or paid infrastructure costs money; for most retail traders it does not pay for itself.

**Expert notes**
- **Where latency comes from, in rough order for retail users:** the price feed you are looking at (often a second or more stale), your own reaction time, the tool's backend, the send path, then the fee.
- Retail traders who measure often find that their *decision* latency (hesitation, double-checking) dwarfs the tool's network latency; presets and pre-written plans fix more than infrastructure does.
- If your slot delta is low but execution slippage is high, the problem is price movement or competition at that moment, not speed. If slot delta is high, look at send path and fees.
- Execution slippage that clusters near your slippage limit is a red flag for sandwiching; organic slippage is spread out (→ 5.10).
- Websocket price streams can silently disconnect; a tool showing a frozen price looks "fast" but is quoting stale data. Watch for prices that stop moving during active trading.
- Commitment level matters: a fill shown at "processed" can, rarely, be rolled back; for accounting, use confirmed or finalized data (→ 10.12).
- Keep a simple fill log permanently; when a tool changes its infrastructure or fees, your log shows the effect within days ⏳.

**Worked example (hypothetical)**
- Click: buy 0.5 SOL; terminal quote 1,000,000 tokens (including predicted impact of about 2%); click slot S.
- Landed: slot S+3 (about 1.2 seconds at ~400 ms per slot). Tokens received: 940,000. Fees: 1% bot fee (0.005 SOL), 0.001 SOL priority fee, 0.001 SOL tip.
- Effective price is 0.5 ÷ 940,000 SOL per token, versus quoted 0.5 ÷ 1,000,000: about 6.4% worse than quote. Adding fees (0.007 SOL ≈ 1.4% of the trade) gives an all-in cost of about 7.8% versus the quote.
- The explorer shows one wallet buying in the same slot just before you and selling just after: a probable sandwich. Next time: lower slippage from 15% to 8% and turn on MEV protection, then compare a further 30 trades.
- After the change, median execution slippage drops and slot delta is unchanged. The cause was MEV exposure, not speed.

**Related:** → 3.13 RPCs & explorers · 5.10 MEV & sandwiches · 8.16 Trade journaling · 10.6 MEV in depth · 10.12 RPC infrastructure · 19.8 Slots & finality · 23.20 Priority fees & tips · 23.30 Monitoring & logging

---
