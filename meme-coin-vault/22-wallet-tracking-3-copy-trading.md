# 22 — Wallet Tracking & Copy-Trading Smart Money · Part 3: 🟠 Copy-Trading Execution

> Parts 1 and 2 covered what "smart money" is, where to find wallets and how to vet them. This part is about the hard bit: **actually copying**
> a wallet's trades — the tools, the settings, the maths of why you always enter higher, how to exit, how to read several wallets buying
> at once, how to spot wallets that farm their own followers, and how to measure whether copying is making or losing you money.
> The honest headline: **copying is structurally disadvantaged** (you are later, you pay more, you exit after them). Treat it as a research
> input with tight risk controls, never a money machine. *Not financial advice.* ⏳ = time-sensitive (tool features, fees, law change fast).

**Contents**
- 22.17 Copy-trading tools: terminals & Telegram bots with copy features ⏳
- 22.18 Copy settings: fixed vs proportional size, caps, slippage, fees & filters (incl. a conservative example settings table)
- 22.19 Latency: why copiers always buy higher (worked bonding-curve maths)
- 22.20 Mirroring exits vs managing your own
- 22.21 Confluence: when several good wallets buy the same coin (worked scoring example)
- 22.22 Copy-trade traps: wallets that farm their followers (detection guide)
- 22.23 Risk controls for copy trading
- 22.24 Measuring your results against the wallet you copy
- Part summary — key takeaways
- Quick-reference card

> 🔐 **Custody warning that applies to this whole part:** automatic copy trading means *something* signs transactions for you while you are
> not looking. With most Telegram bots and many terminals, that means the service holds (or can use) your private key. Fund copy-trading
> wallets with money you can afford to lose to a hack, an insider, or a bug — not just to a bad trade. (→ 2.1, 2.8, 5.6, 5.7, 9.14)

---

## 22.17 — Copy-trading tools: terminals & Telegram bots with copy features ⏳

**Level:** 🟡 Intermediate → 🟠 Advanced

**What it is**
- A copy-trading tool watches one or more wallet addresses you nominate and, when one of them swaps into or out of a token, automatically sends a matching swap from *your* wallet according to settings you chose.
- There are three broad families: **web trading terminals** with a copy or "wallet follow" feature, **Telegram trading bots** with a copy-trade menu, and **self-built bots** that you run on your own server using RPC/indexer data (→ 10.11, 22.26).
- As of late 2026, copy features have been advertised by tools such as **GMGN** (terminal and Telegram bot) and **Trojan** (Telegram, Solana), and **Maestro** has offered copy trading on EVM chains; other names in this space change constantly ⏳ — check each tool's current documentation rather than trusting a list.
- Popular terminals such as **Axiom**, **Photon** and **BullX** are widely used for wallet *tracking* and fast manual execution; whether any of them offers fully automatic copy trading at a given moment is something to verify yourself ⏳ — do not assume.
- Pure trackers such as **Cielo**, **Arkham** and **Nansen** are mainly alerting/analytics tools; they tell you a wallet traded, and you (or another tool) execute ⏳.
- There is also a "semi-automatic" middle ground: an alert arrives in Telegram with a one-tap buy button, so a human makes the final call but execution is fast.
- Every automatic copy tool has the same core loop: **detect** the target's transaction → **decide** whether your filters allow a copy → **build** your own transaction → **send** it with fees/tips → **land** it on chain. Each step adds delay (→ 22.19).
- Detection quality varies: some tools watch for confirmed transactions via RPC/websocket or streaming services, others poll; the faster the detection path, the smaller (but never zero) your lag ⏳.
- Copy tools generally copy **swaps** they can parse; they may miss trades routed through unusual programs, multi-hop routes, bundles, or plain token *transfers* to another wallet followed by a sell elsewhere (→ 22.20).
- They charge per-trade fees (commonly quoted around ~1% per trade for Telegram bots ⏳ → 5.7), on top of launchpad/DEX fees, priority fees and tips.

**What it's used for**
- Mirroring a vetted wallet's entries while you are asleep, at work, or simply slower than a bot.
- Turning a watchlist (→ 22.16) into a set of rules: which wallets, how much, which tokens to skip, when to sell.
- Paper-testing a wallet: many tools let you run alerts first, so you can see what *would* have happened before risking money.
- Reducing emotional, impulsive buying — a pre-set size and filter is harder to override in the heat of a pump.
- Studying entries: watching a copied wallet's trade timing in real time teaches you how good traders actually behave.

**How to use it**
1. **Pick the chain first, the tool second.** Copy behaviour on Solana bonding curves is very different from copying on Base or BNB Chain; choose a tool that natively supports the chain your wallets trade on.
2. **Get the tool from its official site only.** Telegram is full of impersonator bots with near-identical @usernames, and search ads for "copy trading bot" have led to drainers (→ 9.11, 2.11).
3. **Create a dedicated copy wallet** inside the tool; never import your main or vault wallet's seed phrase (→ 2.8).
4. **Export and safely store the private key** the tool generates, so that if the tool goes offline you can still reach your funds.
5. **Turn on every security option offered**: withdrawal PIN/password, 2FA, Telegram two-step verification, withdrawal whitelists ⏳.
6. **Start in alert-only mode** for one to two weeks: add your target wallets as "track" not "copy", and log what each alert would have done (→ 22.24).
7. **Configure settings** (size, caps, slippage, filters, sell behaviour) before you switch any wallet to auto-copy (→ 22.18).
8. **Fund with a small, fixed float**, e.g. an amount you would shrug off losing entirely, and sweep profits out regularly to a wallet the bot cannot touch.
9. **Switch on one wallet at a time**, so you can attribute results and spot a bad setting quickly.
10. **Check fills against the target's fills** daily for the first weeks: your average entry vs theirs tells you your real latency cost (→ 22.19, 22.24).

**Why it's good**
- Removes the human-reaction delay of reading an alert, opening a chart and clicking buy (often tens of seconds), which on fast coins is the whole move.
- Enforces consistency — the same size and rules every time — which makes results measurable.
- Lets a part-time trader participate in a market that runs 24/7.
- Most tools bundle useful filters (liquidity, market cap, token age, dev/top-10 holdings) that screen out some obvious junk before a buy.

**Why it's bad / risks / limitations**
- **Custody risk is the big one:** to copy automatically, the tool must sign for you without asking, so with most bots the operator effectively holds your keys. Exploits and key-management failures have happened — e.g. Unibot (2023), Banana Gun (2024, users reimbursed) and the DEXX terminal (reported Nov 2024) ⏳ — and an insider or compromised server can drain every connected wallet at once.
- **Telegram account takeover = wallet takeover** for many bots: SIM swaps, session hijacks or a malicious "verification" link can hand an attacker your bot (→ 2.14).
- Some services advertise "non-custodial" embedded wallets using third-party key management or secure enclaves; this can reduce risk but you are still trusting their software and infrastructure ⏳ — read exactly how keys are held.
- Copy tools faithfully copy *bad* trades too: test buys, bait buys, rugs, and tokens the wallet bought for reasons you can't see (an insider allocation, a hedge, a market-making job).
- You are always **later** than the target and often later than other copiers using faster tools (→ 22.19).
- Fee stacking: bot fee + launchpad/DEX fee + priority fee + tip on both sides can easily eat 4–8% of a small trade before price moves at all (→ 22.18).
- Parsing gaps mean the tool may buy and then **never see the exit** if the target transfers tokens out and sells from another wallet.
- Referral programmes mean many "best copy bot" recommendations online are paid placements (→ 5.6 expert notes).
- Regulatory status of bot operators is often unclear; many are offshore and not authorised by the FCA, so UK consumer protections (FOS, FSCS) are very unlikely to apply ⏳ (→ 12.7).

**Expert notes**
- Your copy tool's **detection-to-landing time** matters more than its feature list; test it by copying a wallet you control (a second wallet of your own) with tiny sizes and measuring the slot gap between its buy and yours.
- On Solana, two tools copying the same wallet will often land in different slots; whoever lands first gets a better price and the slower copier partly *buys from* the faster one's price impact.
- Prefer tools that let you **separate buy and sell settings** (slippage, fees) and that copy **sells**, not just buys.
- A tool that supports **filters on the target's buy size** lets you skip dust "test buys" and bait buys — a cheap defence against 22.22 traps.
- If you have the skills, a self-hosted bot keeps keys on infrastructure you control, but you inherit all the security work (server hardening, key storage, RPC reliability) and the bugs are yours (→ 10.11, 10.12).
- Copy features are a commodity; the edge (if any) lives in **which wallets** you copy and **what you filter out**, not in the bot brand.

**Worked example (hypothetical)**
- You track wallet `7xKX…AbCd` in alert-only mode for 14 days on a Solana terminal ⏳.
- It makes 22 buys; 6 were under 0.2 SOL (test-sized), 16 were 2–8 SOL.
- You log that copying *all* 22 would have produced 6 tiny buys of tokens that later went to zero within an hour — evidence that you need a minimum-target-size filter.
- You then switch to auto-copy with a 1 SOL minimum target-buy filter, a fixed 0.1 SOL size, and a hard cap of five copies per day, funding the bot wallet with 2 SOL only.

**Related**
→ 5.6 Trading terminals · → 5.7 Telegram trading bots · → 2.8 Wallet architecture · → 2.14 Account security · → 9.14 Platform & counterparty risk · → 10.11 Building your own alerts & bots · → 22.5 Tool overview · → 22.26 Building your own tracker

---

## 22.18 — Copy settings: fixed vs proportional size, caps, slippage, fees & filters

**Level:** 🟠 Advanced

**What it is**
- Copy settings are the rules that turn "wallet X bought token Y" into "I bought Z amount of Y at worst price P, or skipped it".
- **Fixed size** copies every qualifying buy with the same amount (e.g. always 0.1 SOL), regardless of how big the target's trade was.
- **Proportional (ratio) size** copies a percentage of the target's trade (e.g. 2% of whatever they spend), so a 5 SOL buy becomes 0.1 SOL and a 50 SOL buy becomes 1 SOL.
- **Bankroll-proportional** sizing tries to match the target's trade as a percentage of *their* wallet, but you rarely know a wallet's true bankroll because traders spread funds across many wallets.
- **Caps** limit damage: max per trade, max per token, max open positions, max copies per day, max daily loss.
- **Slippage tolerance** sets the worst fill you will accept; on copy trades it also determines how much a sandwich bot or a crowd of faster copiers can move the price against you before your trade fails (→ 5.8, 5.10).
- **Fees** include the tool's fee, the venue's fee (launchpad or DEX), the network priority fee and any Jito/MEV tip — on both entry and exit.
- **Filters** decide what *not* to copy: minimum liquidity, market-cap range, token age, holder concentration, dev/bundle/sniper share, honeypot/tax checks, target-buy-size minimum, and "price already moved" limits ⏳ (availability varies by tool).
- **Sell settings** choose between mirroring the target's sells, following your own take-profit/stop-loss, or a mixture (→ 22.20).

**What it's used for**
- Converting a wallet's behaviour into position sizes that fit *your* bankroll and risk limits.
- Filtering out the trades that are most likely to be test buys, bait, or tokens that have already run.
- Keeping fees from silently consuming your edge.
- Making the system boring and repeatable, so you can measure it (→ 22.24).

**How to use it**
1. **Start with fixed size.** It is easiest to measure and immune to a target suddenly making a huge buy; proportional sizing is only useful once you know a wallet's size patterns well.
2. **Size from your bankroll, not from theirs:** a common conservative approach is 0.5–1% of the copy-wallet float per copied trade, because copy trades fail often and correlate with each other (→ 8.2, 14.9).
3. **If you use proportional size, always pair it with a hard max per trade**, or one 100 SOL buy by the target can become a position you never intended.
4. **Set a minimum target-buy size** so dust and test buys are skipped (e.g. ignore buys under 0.5–1 SOL for a wallet whose median buy is 5 SOL).
5. **Set a "max price drift" or market-cap filter** where supported: skip the copy if the token is already well above the target's entry by the time your bot acts.
6. **Set one copy per token**: do not let the bot add every time the target adds — targets often scale in at prices you can't get.
7. **Set buy slippage just high enough to fill** on the venue type: bonding curves and fresh pools need more than deep, graduated pools (→ 5.8); then check your failed-transaction rate and adjust slowly.
8. **Set sell slippage separately and higher**, because exits often happen into falling, thin markets.
9. **Fix priority fee and tip as a small percentage of trade size**, e.g. keep total network cost under ~1% of the trade; on a 0.1 SOL copy, a 0.005 SOL tip each way is already 10% round trip.
10. **Turn on MEV protection / private sending** where offered, especially with wider slippage (→ 5.10, 10.6) ⏳.
11. **Add token-safety filters** your tool supports (mint/freeze authority, honeypot simulation, max dev %, max top-10 %, bundle %), knowing they are heuristics, not guarantees (→ 16.2).
12. **Add a daily max-loss and max-copies rule**, then a pause-on-drawdown for each wallet (→ 22.23).
13. **Write your settings down** in your journal with a date, so changes can be linked to results (→ 8.16).

**Conservative example starting settings** — *an illustration of a cautious starting point for learning, not advice and not a recommendation for any tool; adjust to your own circumstances and verify what your tool actually supports ⏳*

| Setting | Conservative example | Why |
|---|---|---|
| Mode | Alert-only for 1–2 weeks, then auto-copy one wallet | Prove the wallet and the tool before risking money |
| Copy-wallet float | A fixed amount you could lose entirely (e.g. 1–5% of total crypto bankroll) | Covers both trading losses and custody/hack risk |
| Size mode | Fixed size | Easy to measure; immune to target size spikes |
| Size per copy | 0.5–1% of copy-wallet float | Many copies lose; small size survives a losing streak |
| Max per token | 1 copy, no auto-adding | Targets scale in at prices you can't get |
| Max open copied positions | 5 | Limits correlated drawdowns |
| Max copies per day | 5–10 | Stops a bot spraying into a meta frenzy |
| Daily loss limit | 5% of float → pause bot | Hard stop on bad days |
| Min target buy size | ~20–30% of that wallet's median buy | Skips test buys and bait dust |
| Max price drift | Skip if price > ~1.5–2× target's entry (where supported) | Avoids buying their exit |
| Min liquidity / market cap | Set a floor suited to the chain/venue | Avoids pools you can't exit |
| Buy slippage | Bonding curve: ~10–15%; graduated pool with decent liquidity: ~3–8% | Fill vs fair price trade-off |
| Sell slippage | Higher than buy (e.g. 15–25%) | Exits happen into thin, falling books |
| Priority fee + tip | Keep total ≤ ~1% of trade size each way | Fees are real P&L |
| MEV protection | On, where available | Reduces sandwich risk at wider slippage |
| Safety filters | Mint/freeze revoked, honeypot sim, dev % and top-10 % caps, no transfer-tax tokens | Removes obvious traps (heuristic only) |
| Sells | Hybrid: sell initial at ~2×, mirror target's sells on the rest, hard stop ~−35 to −50%, time stop | Doesn't rely solely on seeing their exit |
| Review | Weekly per-wallet scorecard; pause any wallet with capture ratio < 0.5 after 30 trades | Measure, don't hope (→ 22.24) |

**Why it's good**
- Good settings turn copying from "ape everything" into a controlled experiment with a known worst case.
- Filters on target buy size and price drift directly attack the two biggest copy-trade leaks: bait buys and late entries.
- Fixed small sizes make it possible to survive the long losing streaks that are normal in meme coins.
- Writing settings down makes every change testable.

**Why it's bad / risks / limitations**
- No setting removes latency — you can only decide how much lateness you are willing to pay for (→ 22.19).
- Tight slippage means many failed transactions, which still cost fees on Solana and EVM chains; loose slippage invites sandwiches and terrible fills.
- Proportional sizing copies the target's mistakes at scale and can turn one fat-finger or bait buy into your biggest loss.
- Safety filters read the token *now*; they cannot see a dev who will sell in five minutes, or a cluster that bought earlier through unlinked wallets.
- Small fixed sizes make fees proportionally huge: a 0.05 SOL trade paying ~1% bot fee, ~1% venue fee and a 0.002 SOL tip each way loses roughly 12% round trip before price moves.
- Over-tuning settings to the last two weeks of results is curve-fitting; the next two weeks will be different (→ 22.29).

**Expert notes**
- **Fee break-even maths:** if all-in costs are `f` per side, the token must rise by `1/(1−f)² − 1` just to break even; at 2% per side that is ~4.1%, at 4% per side ~8.5%, at 6% per side ~13.2%.
- Many targets' median *win* is modest; if their typical winning trade is +30% and your latency and fee cost is 20–25%, there is almost nothing left for you (→ 22.19, 22.24).
- A useful price-drift rule on constant-product pools: price scales roughly with the **square** of the quote-side reserve, so if 20% more SOL has entered the pool since their buy, you're paying about 44% more (1.2² ≈ 1.44) (→ 10.2, 10.4).
- Treat "min target buy size" as wallet-specific; a 0.5 SOL buy is a test for one wallet and full conviction for another.
- Separate settings by venue: one profile for bonding-curve copies and another for graduated pools, because slippage and filters that suit one are wrong for the other.
- Check the bot's real behaviour: some tools quote slippage against the price when the *target* traded, others against the price when *your* transaction is built — very different outcomes ⏳.

**Worked example (hypothetical)**
- Copy-wallet float: 5 SOL. Fixed size 0.05 SOL (1%). Target `3pQm…Zt7K` has a median buy of 4 SOL; min target-buy filter set at 1 SOL.
- The target buys 0.3 SOL of a fresh token → skipped (below filter). Twenty minutes later the token is dead — the filter saved a copy.
- The target buys 6 SOL of a graduated token → copied at 0.05 SOL with 6% buy slippage and a 0.0005 SOL tip (1% of size).
- Round-trip cost estimate: ~1% bot + ~0.25–1% pool fee ⏳ + ~1% tip each way ≈ 2.5–3% per side → the token must rise ~5–6% before you are even.

**Related**
→ 5.8 Slippage · → 5.9 Priority fees & tips · → 5.10 MEV & sandwiches · → 8.2 Position sizing · → 8.7 Stop losses · → 14.9 Bankroll management · → 16.2 60-second rug check · → 22.19 Latency · → 22.20 Exits · → 22.23 Risk controls

---
## 22.19 — Latency: why copiers always buy higher

**Level:** 🟠 Advanced

**What it is**
- **Latency** is the time between the target wallet's trade landing on chain and *your* copy trade landing on chain — and in meme coins, time is price.
- A copy can never land *before* the trade it copies (unless someone is front-running, which is not copying), so in a rising market the copier structurally buys after the target's own price impact.
- The lag is a chain of delays: target's transaction confirms → your tool **detects** it (RPC/websocket/stream/poll) → tool **decides** (filters, safety checks, honeypot simulation) → tool **builds and signs** your transaction → **sends** it (RPC, Jito, "fast sender" services) → it **lands** in a block, possibly after other transactions ⏳.
- On Solana, blocks (slots) are produced roughly every 400 ms, so even a "fast" copy that lands a few slots later is already a second or more behind; a human reacting to a Telegram alert is typically tens of seconds behind.
- You are not the only follower: a popular wallet may have dozens or hundreds of copiers and alert-watchers, and **their** buys land between the target's buy and yours, each pushing the price up.
- Searchers and sniper bots also watch well-known wallets; some try to land immediately after a target's buy to capture the copier inflow that is about to follow.
- On constant-product pools and bonding curves, spot price grows with the **square** of the quote-side reserve (`price = X²/k`), so a few extra SOL of inflow moves price a lot when the pool is small (→ 10.2, 10.3).
- That is why latency hurts most on **thin bonding curves and fresh pools** and least on deep, established pools where copier inflow barely moves the price.
- Latency also bites on the way **out**: you see the target's sell only after it has hit the pool, so you sell into a lower price and thinner liquidity (→ 22.20).

**What it's used for**
- Deciding *whether* a wallet is copyable at all: a wallet that wins with small, fast scalps on bonding curves may be uncopyable for anyone not running elite infrastructure.
- Setting a realistic "price drift" filter (→ 22.18) — the maximum premium over the target's entry you will tolerate.
- Calculating your real break-even and comparing it to the target's typical win size.
- Choosing which venues to copy on (graduated pools with depth vs. early curves).

**How to use it**
1. **Measure your lag**: for each copied trade, record the target's slot/time and yours; compute the median gap in slots and seconds (→ 22.24).
2. **Measure your entry premium**: `your average price ÷ target's average price − 1`; this is the single most important copy-trade statistic.
3. **Estimate the copier inflow** for a wallet: look at total buy volume in the 5–30 seconds after the target's past buys; heavy, same-sized small buys suggest a crowd of copy bots.
4. **Translate pool size into sensitivity**: on a constant-product pool, extra inflow `ΔX` after the target's buy raises spot by about `((X+ΔX)/X)² − 1`.
5. **Compute break-even including fees**: `your BE price ≈ your avg entry ÷ (1 − f)²` where `f` is all-in fees per side.
6. **Compare with the target's typical win**: if your entry premium plus fees is a large slice of the wallet's median winning trade, the wallet is not worth copying for you.
7. **Prefer copying wallets whose edge plays out over hours or days** (swing entries on graduated tokens) rather than seconds — your lag is a smaller share of their move.
8. **Use your price-drift filter** to skip copies when the premium is already too high, accepting that you will miss some winners.

**Worked example — the latency tax on a thin bonding curve (hypothetical, maths only)**
*Uses the historical pump.fun-style constant-product curve from 10.3 (virtual reserves: 30 SOL / 1,073,000,000 tokens, k = 32.19 billion). Real launchpads' current parameters and fees differ ⏳. Market caps below are in SOL (price × 1B supply). Curve fees are ignored in the curve maths, then a 2% per side all-in fee is applied for break-even.*
- **Starting state:** the curve's virtual SOL reserve `X = 40` (≈10 real SOL in), spot ≈ 4.97 × 10⁻⁸ SOL/token, market cap ≈ **49.7 SOL**.
- **Target wallet `5tGh…Wq2M` buys 2 SOL:** receives ≈ 38.32M tokens at an average ≈ **5.219 × 10⁻⁸**; spot after its buy ≈ 54.8 SOL market cap.
- **Case 0 — you land immediately after (no other buyers in between), 0.5 SOL:** you get ≈ 9.02M tokens at average ≈ 5.545 × 10⁻⁸ → **+6.2% vs the target's entry** — the minimum tax, from the target's own price impact.
- **Case A — ~2 seconds late (≈5 slots); 3 SOL of other copiers land first (X = 45):** market cap before you ≈ 62.9 SOL; your 0.5 SOL buys ≈ 7.86M tokens at ≈ 6.361 × 10⁻⁸ → **+21.9% vs the target**.
- **Case B — ~10 seconds late; 10 SOL of copiers and momentum buyers land first (X = 52):** market cap before you ≈ 84.0 SOL; your 0.5 SOL buys ≈ 5.90M tokens at ≈ 8.481 × 10⁻⁸ → **+62.5% vs the target**, and 35% fewer tokens than in Case 0 for the same SOL.
- **Your break-even with 2% all-in fees per side** (`entry ÷ 0.98²`): Case 0 ≈ 57.7 SOL mcap, Case A ≈ 66.2 SOL mcap, Case B ≈ 88.3 SOL mcap.
- **What the target is up when you merely break even:** Case 0 ≈ +10.6%, Case A ≈ **+26.9%**, Case B ≈ **+69.2%** (before the target's own fees) — the target can take a healthy profit before you have made anything.
- **Now the target dumps its whole 38.32M-token bag right after your buy:** in Case A the target receives ≈ 2.34 SOL (≈ **+16.9%** on 2 SOL); in Case B ≈ 3.09 SOL (≈ **+54.4%**). In both cases spot drops ~10–11% instantly.
- **You sell straight after the target:** Case A returns ≈ 0.450 SOL (≈ −10.0%, ≈ **−13.5% after fees**); Case B ≈ 0.443 SOL (≈ −11.4%, ≈ **−14.9% after fees**). Same trade, same token, same minute: the target wins, the copier loses.
- **Slippage check on Case A:** with 15% buy slippage, your minimum received is ≈ 6.68M tokens; the curve could absorb ≈ **3.8 SOL** of extra buys (from copiers or a sandwich bot) ahead of you and your trade would *still* fill — your slippage setting is effectively the size of the gap others can exploit (→ 5.10).
- **Rule of thumb from these numbers:** on a curve this thin, every extra ~1 SOL of buying between the target and you raises your entry price by very roughly 4–5% at this curve size; on a pool with 1,000 SOL of quote reserve the same 10 SOL of inflow would move price only ≈ 2% (1.01² − 1).

**Why it's good** *(why understanding latency helps you)*
- It explains, with numbers, why so many copiers lose while the leaderboard wallet wins — and stops you blaming bad luck.
- It gives you an objective filter: copy only where expected lag cost is small relative to the wallet's typical move.
- It pushes you towards deeper pools and longer-horizon wallets, where copying is least disadvantaged.
- It helps you set slippage deliberately instead of "high enough to make it go through".

**Why it's bad / risks / limitations** *(why latency can't be engineered away)*
- Even perfect infrastructure leaves you behind the target's own price impact (Case 0); you can shrink the latency tax, never eliminate it.
- Faster infrastructure is an arms race: dedicated RPCs, streaming feeds and paid "fast senders" cost money and the leaders are professional bots ⏳ (→ 10.12).
- Higher priority fees to win the race eat directly into small trades — paying 0.01 SOL to land a 0.1 SOL copy is a 10% cost.
- Popular wallets get *more* copiers over time, so the latency tax on a given wallet tends to rise as it becomes famous (→ 22.29).
- Some wallets know their copier flow and deliberately sell into it within seconds (→ 22.22); latency is then not just a cost but the mechanism of the trap.
- Network congestion around big launches and graduations increases lag and failure rates exactly when stakes are highest.

**Expert notes**
- The latency tax is roughly `((X_you / X_target)² − 1)` on a constant-product pool, where `X` is the quote-side (virtual) reserve when each trade executes — memorise the square law.
- Copier inflow is visible on chain: clusters of similar round-number buys (0.1, 0.25, 0.5, 1 SOL) from many wallets in the seconds after a known wallet's buy are a signature of copy bots.
- When a wallet's past trades show the price reaching its **peak within 30–60 seconds** of its buy, the alpha is mostly the copier flow itself — avoid.
- Graduated tokens with hundreds of SOL of liquidity can still be copied reasonably if the wallet's typical hold is hours to days and its winning moves are large multiples.
- Latency also applies to *information*: if a wallet's edge is reacting to news or a KOL post, you are racing not just its copiers but everyone reading the same news (→ 21.28).
- Measure in slots, not just seconds: two copies "1 second" apart may be 2–3 slots apart, and on a busy curve each slot can hold several buys.

**Related**
→ 5.8 Slippage · → 5.9 Priority fees · → 5.10 MEV & sandwiches · → 10.2 AMM math · → 10.3 Bonding curve math · → 10.4 Price impact · → 10.12 RPC infrastructure · → 22.18 Copy settings · → 22.22 Follower-farming traps · → 22.24 Measuring results

---

## 22.20 — Mirroring exits vs managing your own

**Level:** 🟠 Advanced

**What it is**
- Every copy trade needs an exit plan, and there are three basic approaches: **mirror** the target's sells, **manage your own** exits (take-profit ladder, stop-loss, time stop), or a **hybrid** of the two.
- **Full mirror:** when the target sells, you sell; if they sell 40% of their bag, a proportional mirror sells 40% of yours, a full-exit mirror sells 100%.
- **Own management:** you ignore the target's sells and exit by your own rules, as if the copy were your own trade (→ 8.5, 8.6, 8.7).
- **Hybrid:** you take some profit or cut losses by your own rules, and let the remainder follow the target's sells (or a trailing stop).
- The problem every approach faces is **asymmetric information**: the target knows why they bought, how big their real position is (possibly across many wallets), and when they plan to leave; you only see trades after they land.
- The target's exit is visible to you *after* it has moved the price, so mirroring is always a late exit — the latency tax of 22.19 applied a second time.
- Many exits are **invisible to copy tools**: the target transfers tokens to another wallet and sells there, sells via an unusual route, sends to a CEX deposit address, or sells in pieces across several wallets.

**What it's used for**
- Protecting profits when the reason you copied (the target's conviction) has gone.
- Avoiding the "held a copied bag to zero because the target sold through a wallet I wasn't watching" disaster.
- Matching exits to *your* size and risk, which is often very different from the target's.

**How to use it**
1. **Decide the exit plan before enabling the copy**, not after the trade is open; write it in the bot settings and your journal (→ 16.4).
2. **Take initials at a pre-set multiple** (e.g. sell enough at ~2× to recover cost) so that a late or missed target exit can't turn a winner into a loss (→ 8.6).
3. **Mirror target sells on the remainder**, proportionally where your tool supports it, so you keep some exposure if the target is scaling out slowly.
4. **Set a hard stop** (e.g. −35% to −50% on bonding-curve copies, tighter on deep pools) knowing that meme-coin stops can gap through on dumps (→ 8.7).
5. **Set a time stop**: if the copy hasn't moved meaningfully in your chosen window (minutes for scalps, hours for swing copies), exit; capital stuck in dead copies is the commonest silent leak.
6. **Watch token transfers, not just swaps**: set an alert on the target sending the token anywhere; a transfer out is often a hidden exit.
7. **Watch the target's cluster** (→ 22.15): if linked wallets are selling while the "public" wallet holds, treat it as the target selling.
8. **Check holder lists** periodically: if the target's balance has dropped but your tool saw no sell, assume they've left.
9. **Never "average down" because the target is still holding** — they may be holding a free or tiny allocation they don't care about.

**Why it's good**
- Mirroring keeps you aligned with the person whose judgement you chose to follow, which is the logic of copying in the first place.
- Own-management lets you exit *before* the target in some cases — you can beat them out of a crowded trade.
- A hybrid gives you a guaranteed floor (initials out, hard stop) without abandoning upside the target may still see.
- Writing exits in advance reduces greed and panic (→ 14.4, 14.6).

**Why it's bad / risks / limitations**
- Pure mirroring means you always sell after the target's dump has started, often into the liquidity hole they just created.
- Pure mirroring fails completely when the target's exit is invisible (transfers, alt wallets, CEX deposits, OTC deals).
- Targets often hold "moonbags" sized at a trivial share of their bankroll; mirroring them means holding a meaningful bag of yours to zero.
- Targets often scalp in seconds; your copy may land just as they sell, so a mirrored sell turns your buy into an instant loss plus double fees.
- Own-management without the target's context can cut winners early: some good wallets sit through −50% drawdowns because they have information or conviction you don't.
- Hard stops on thin pools can trigger at terrible prices during a single large sell, then the price recovers (a stop-hunt or just a big holder exiting).
- Proportional mirroring of many small partial sells means many transactions and fees on a small position.

**Expert notes**
- The target's **average hold time** (from 22.11 vetting) should set your exit style: copy scalpers' exits tightly or not at all; give swing traders room.
- **Mirror the first sell, not the last:** a common hybrid is to exit a large chunk on the target's *first* meaningful sell, because the first sell is the best signal and subsequent ones arrive at worse prices.
- Watch for **"sell to the copier" timing**: if the target's sells routinely start within seconds of copier buys arriving (→ 22.22), mirroring is pointless — stop copying that wallet.
- A target sending tokens to a **fresh wallet funded at the same time** is a classic hidden-exit or obfuscation pattern; flag it in your notes for that wallet.
- On graduated tokens with real liquidity, own-management often beats mirroring because you can set limit sells into strength ahead of the target ⏳ (→ 5.12).
- Treat a target's CEX deposit of a token as a likely sale, even though it could be a transfer between their own accounts.

**Worked example (hypothetical)**
- You copy wallet `8wRt…Pn4L` into a graduated token at 0.2 SOL; your entry is 18% above theirs.
- Plan: sell 50% at 2×, mirror target sells on the rest, hard stop −40%, time stop 6 hours.
- The token runs to 2.3× your entry; your take-profit sells half (recovering ~1.15× your cost before fees, ~1.1× after).
- Two hours later the target's balance drops 60%, but your tool shows no sell — Solscan shows a transfer to `Gq7z…Hm1D`, which sold minutes later.
- Your transfer alert fires; you sell the rest at 1.6× your entry. A pure mirror would still have been holding, waiting for a sell that never came from the copied address.

**Related**
→ 8.5 Exit strategies & TP ladders · → 8.6 Initials out & moonbags · → 8.7 Stop losses · → 5.13 How to sell properly · → 16.4 Exit plan template · → 22.11 Vetting a wallet · → 22.15 Wallet clustering · → 22.19 Latency · → 22.22 Follower-farming traps

---
## 22.21 — Confluence: when several good wallets buy the same coin

**Level:** 🟠 Advanced

**What it is**
- **Confluence** means several separately vetted wallets buying the same token within a meaningful time window, which can be a stronger signal than any one wallet alone (→ 6.14, 8.12 expert notes).
- The logic is statistical: if wallets with genuinely *independent* research and decent track records converge on the same coin, the chance that all of them are wrong for unrelated reasons is lower.
- The key word is **independent**: five wallets controlled by one entity, or five wallets all following the same KOL post or the same alert channel, are really one signal counted five times.
- Most terminals show a "smart money bought" count or list ⏳; that raw count is not confluence — it ignores wallet quality, linkage, timing, size and whether the price has already run.
- Confluence is also a **double-edged signal** (→ 20.19): coordinated insider groups, bundles and paid KOL rotations look exactly like confluence on a dashboard.
- A good confluence read asks: *Who* bought (tier/type)? *Are they independent* (funding, timing, behaviour)? *How much* (conviction vs test)? *When* (window and order)? *At what price vs now* (drift)? *Is anyone already selling*?

**What it's used for**
- Prioritising which of many daily alerts deserve research time.
- Raising (slightly) the size or confidence of a copy that already passed your safety checks — never replacing them.
- Filtering out single-wallet bait buys, which rarely come with independent confirmation.
- Spotting emerging narratives early: several unrelated good wallets rotating into the same meta (→ 8.13, 22.28).

**How to use it**
1. **Gate first:** run the token through your safety checks (authorities, honeypot, dev/bundle/sniper share, holder concentration → 16.2, 17.x). A failed gate means the confluence score is irrelevant.
2. **List every tracked wallet that bought**, with tier (from 22.16), type (trader, KOL, fund, unknown), time, size and entry market cap.
3. **Collapse linked wallets**: anything sharing funding sources, funded within minutes of each other, or historically trading in lockstep counts as one entity (→ 22.15, 22.27).
4. **Weight by quality**: a Tier-A, long-record trader is worth more than a Tier-C or a public KOL wallet whose buys may be paid or pre-arranged.
5. **Adjust for conviction**: a buy at or above the wallet's normal size is stronger than a dust/test-sized buy.
6. **Adjust for timing**: buys clustered within a window you define (e.g. an hour) are more meaningful than buys spread over days; also check the order — independent wallets rarely buy within the same few slots.
7. **Penalise price drift**: compare the first smart-wallet entry market cap with now; if it has already multiplied, the confluence may be the crowd's exit, not your entry.
8. **Penalise sells**: any scored wallet that has started selling removes its points and adds a negative.
9. **Map the score to an action band** you decided in advance (ignore / watch & research / eligible for a small, pre-sized position).
10. **Log every scored token, including ones you skipped**, so you can later test whether your scoring actually predicts anything (→ 22.24, 22.25).

**Worked example — confluence scoring (hypothetical token, illustrative weights, not advice)**

*Example scoring rules:* Tier A = 3 pts · Tier B = 2 · Tier C = 1 · public KOL wallet = 0.5 · unvetted = 0. Buy ≥ the wallet's median size: +0.5; test-sized (< 25% of median): ×0.5. Bought > 30 min after the first scored buy: ×0.5. Linked wallets count once (keep the highest). Drift penalty (current mcap ÷ first scored entry mcap): ≤ 2× → 0; 2–4× → −2; > 4× → −4. Each scored wallet already selling: loses its points and scores −2 instead. Bands: **< 4 ignore · 4–7.5 watch & research · ≥ 8 eligible for a small pre-sized position after full checks.**

Token `$PONDX` (hypothetical, graduated, Solana). Passed safety gate. First scored buy at $250k market cap; now $400k (1.6×).

| Wallet | Tier / type | Time | Size vs median | Notes | Points |
|---|---|---|---|---|---|
| `9aQ1…Lm3P` | A trader | 10:02 | 8 SOL vs 6 | Above-median size | 3 + 0.5 = **3.5** |
| `4bR7…Xy9T` | A trader | 10:09 | 1 SOL vs 10 | Test-sized | 3 × 0.5 = **1.5** |
| `Fh2K…Qp8W` | B trader | 10:15 | 5 SOL vs 4 | Above-median | 2 + 0.5 = **2.5** |
| `Dz6M…Rt2N` | B trader | 10:16 | 5 SOL vs 5 | Funded from same intermediary as `Fh2K…Qp8W` 3 days ago → linked | **0** (counted once) |
| `Kp3V…Ub5S` | KOL wallet | 10:20 | — | Posted the ticker 2 min later | **0.5** |
| `2cHn…Ef7G` | C trader | 10:58 | 2 SOL vs 2 | 56 min after first buy | 1 × 0.5 = **0.5** |

- **Naive dashboard read:** "6 smart wallets bought!"
- **Scored read:** 3.5 + 1.5 + 2.5 + 0 + 0.5 + 0.5 = **8.5**; drift 1.6× → 0; no sells → 0. **Total 8.5 → "eligible for a small, pre-sized position after full checks".**
- **Really independent entities:** five, of which one is a test buy and one is a KOL — so the genuine high-conviction core is two or three wallets, not six.
- **Forty minutes later:** `9aQ1…Lm3P` sells half (its 3.5 points become −2) and the market cap is $1.1M (4.4× → −4). New score: 1.5 + 2.5 + 0.5 + 0.5 − 2 − 4 = **−1 → ignore**; the same "6 smart wallets" badge is still showing on the dashboard.
- **The lesson:** confluence decays fast; a score is a snapshot, and the most important inputs (linkage, drift, sells) are the ones dashboards hide.

**Why it's good**
- Independent convergence genuinely is more informative than one wallet, and it naturally filters lone bait buys.
- A written score forces you to check linkage, size, timing and drift instead of reacting to a badge.
- Logging scores over time lets you test and refine weights with your own data instead of folklore (→ 22.25).
- It encourages patience: most alerts score low, which keeps you out of most trades — usually a good thing in meme coins.

**Why it's bad / risks / limitations**
- **Fake independence** is common: insider groups, bundlers and coordinated KOL rings spread buys across unlinked-looking wallets precisely to manufacture confluence (→ 9.6, 22.12, 22.22).
- **Shared-information herding**: independent wallets reacting to the same tweet, alpha group or alert channel aren't independent opinions — they're one piece of information.
- Wallets copying *each other* (good traders also run copy bots) create apparent confluence that is really one decision.
- Confluence typically appears *after* the first move; by the time three or four wallets are in, price drift may have consumed the edge.
- Weights are judgement calls; without logged results, a score can give false precision to a guess.
- Clustering tools miss links (CEX withdrawals, bridges, mixers, long-dormant wallets), so "independent" is always a probability, not a fact.

**Expert notes**
- **Order and spacing matter:** genuinely independent traders usually arrive in a ragged sequence over minutes to hours; several "smart" wallets landing within the same few slots is more consistent with coordination or a shared bot trigger.
- **Funding-age check:** wallets created or funded within days of each other that then "discover" the same token are suspect, even if their funding paths look different.
- **Check the counter-flow:** confluence on the buy side means little if dev, snipers or bundles are distributing into it at the same time (→ 17.11, 20.6).
- Weight **previously correct, uncorrelated** wallets more: if two wallets have overlapped on many past tokens, their joint buy adds less than two wallets that rarely overlap (→ 22.27).
- **Sell-side confluence** (several good wallets exiting) is often a more reliable signal than buy-side confluence — insiders find it harder to fake exits.
- Keep the score simple enough to do in two minutes; a complex model you can't run live is useless for meme-coin speed.

**Related**
→ 6.7 Bubblemaps & clusters · → 6.14 Smart-money tools · → 8.12 Copy trading · → 20.14 Smart-money moon signals · → 20.19 Double-edged signals · → 20.23 Decision matrix · → 22.15 Wallet clustering · → 22.25 Wallet-scoring model · → 22.27 Cohort analysis

---

## 22.22 — Copy-trade traps: wallets that farm their followers

**Level:** 🟠 Advanced → 🔴 Expert

> *Explained defensively so you can detect and avoid these patterns. Deliberately engineering any of them to profit from followers can amount to market manipulation or fraud in many jurisdictions — don't.* (→ 12.8)

**What it is**
- **Follower farming** is when a wallet (or the entity behind it) profits not from picking good coins, but from the predictable flow of copy bots and alert-followers that its trades trigger.
- It works because copiers are **mechanical and late**: a known wallet's buy reliably pulls in follow-on buys over the next seconds to minutes, and that inflow is liquidity someone can sell into.
- **Bait buy:** a visible buy (often modest) from a famous wallet triggers copiers; the entity sells a larger, earlier, cheaper position held in *other* wallets into the copier inflow.
- **Pre-loaded alts:** the entity accumulates through unlinked wallets before the public wallet buys; the public wallet may even lose a little, while the cluster profits overall.
- **Instant flip into copiers:** the public wallet buys and sells within seconds, timed to the copier flow it knows will arrive — the "alpha" is the followers themselves.
- **Own-token farming:** the wallet buys tokens deployed by its own dev wallets or launch partners, then followers fund the exit (→ 17.12).
- **Cooked PnL / curated wallets:** a "showcase" wallet keeps only winners (losers are traded on other wallets), is fed tokens by transfer, or wash-trades to manufacture an impressive leaderboard record (→ 22.12).
- **Paid wallet lists & "alpha" groups:** sellers market lists of "smart wallets" that are in fact their own bait wallets, or that they front-run.
- **KOL wallet theatre:** a publicly known wallet buys right before a post, so followers see "on-chain proof" while larger positions exit through alts (→ 22.13, 21.13).
- **Hidden exits:** tokens are transferred out to fresh wallets before selling, so copy bots that only watch swaps never mirror the exit (→ 22.20).

**What it's used for** *(by you, defensively)*
- Removing farming wallets from your watchlist before they cost you money.
- Explaining otherwise-confusing results: "the wallet keeps winning and I keep losing on the same tokens".
- Adding specific checks to your vetting process (→ 22.11, 22.12) and to your copy filters (→ 22.18).
- Recognising when a whole wallet "meta" (a famous leaderboard wallet everyone copies) has become an exit-liquidity machine.

**How to use it — detection checklist**
1. **Measure the copier wave:** for the wallet's past 20–50 buys, total the buy volume from *other* wallets in the 5–60 seconds after its buy; a wave much larger than its own buy, made of many similar round-number buys, means it is heavily copied.
2. **Measure time-to-sell vs. the wave:** if the wallet (or wallets linked to it) consistently sells *during* that wave, typically within seconds to a minute, treat it as farming.
3. **Compare peak timing:** if price usually peaks within ~60 seconds of its buy and then fades, the price move is the copier flow, not the coin.
4. **Look for pre-loaded holders:** pull the token's early holders and check whether wallets that bought *before* the public wallet share funding sources or timing patterns with it (→ 22.15, 17.13).
5. **Check who sells first into the wave:** if the earliest sellers after the public buy are the pre-loaded wallets, the public buy was bait.
6. **Check token transfers out of the wallet**, not only swaps; repeated transfers to fresh wallets that then sell are hidden exits.
7. **Check deployer links:** are many of its winning tokens deployed by wallets funded from the same sources as the wallet itself?
8. **Audit the PnL story:** realised vs unrealised, losers missing, incoming token transfers counted as "buys" at zero cost, and whether wins cluster on tokens with tiny liquidity (→ 22.11).
9. **Look at follower-growth timing:** does the wallet's profitability *improve* after it becomes famous (on leaderboards, in KOL posts)? Genuine traders usually find it harder once copied; farmers find it easier.
10. **Compare the public buy size with the cluster's position:** a 1 SOL public buy alongside 30 SOL accumulated by linked wallets an hour earlier is a bait profile.
11. **Read the holder list for copier fingerprints:** dozens of fresh wallets each holding similar amounts bought in the same minute often means copy bots — check whether those are the wallets ending up as bagholders.
12. **Test with paper copies:** in alert-only mode, record the copier's hypothetical result over 30 trades; if the wallet wins and the hypothetical copier consistently loses, stop.

**Why it's good** *(why learning these patterns pays off)*
- It is the single biggest defence against the "follow the leaderboard" trap that drains many new copy traders.
- Many of these checks are possible with free explorers and a little patience; you don't need paid tools to spot the obvious cases.
- It makes you sceptical of social proof — screenshots, wallet "receipts", and dashboard badges — in a healthy, evidence-based way.
- It improves your general on-chain forensics, which also helps with rug avoidance (→ 17.x, 20.x).

**Why it's bad / risks / limitations** *(of detection)*
- Sophisticated operators break funding links (CEX withdrawals, bridges, long dormancy), so the cluster that profits may be invisible to you.
- Some fast flips are legitimate: a skilled scalper might simply be quick. You can't prove intent from timing alone — treat patterns as reasons to stop copying, not as accusations.
- Copier-wave measurement needs slot-level data; terminals summarise and can hide the sequence ⏳.
- A wallet can be genuine for months and then start farming once it becomes famous; old vetting goes stale (→ 22.29).
- Publicly accusing a named or identifiable person based on your analysis can expose you to defamation or harassment complaints; keep conclusions to your own decisions, and report suspected fraud through proper channels (in the UK, Action Fraud; the FCA for regulated-firm concerns) ⏳ (→ 22.31).

**Expert notes**
- **The core signature** is *profit correlated with follower flow rather than with the coin's later performance*: the farmer's best trades are the ones that attracted the most copiers, regardless of where the coin ended up.
- **Slot sequencing:** public buy in slot N → copier cluster in N+1 to N+20 → linked-wallet sells beginning inside that window is the classic pattern; keep a note of slot gaps for every flagged wallet.
- **Size asymmetry:** compare the public wallet's buy with the entity's total exposure across its cluster; bait buys are usually small relative to cluster holdings.
- **Leaderboard gravity:** wallets at the top of popular leaderboards attract the most copiers and therefore the most incentive to farm; rank is a risk factor as well as a credential.
- **Copy bots are predictable:** many users choose round sizes (0.1/0.25/0.5/1 SOL) and similar slippage; a farmer can estimate the inflow per buy fairly accurately, which is why the pattern repeats.
- **Selling-wallet ≠ copied wallet:** assume the exit can come from anywhere in the cluster; this is why mirrored exits fail against farmers (→ 22.20).
- If you find a farming wallet, it can still be *useful* — as a **contra-indicator** or as a map of a cluster to avoid on other tokens.

**Worked example (hypothetical)**
- Wallet `Lx9P…Tc6R` is #3 on a popular leaderboard with a high win rate. You review its last 30 buys.
- In 24 of 30, between 15 and 60 small buys (mostly 0.1–0.5 SOL) from different wallets land within 20 slots of its buy — a heavy copier wave each time.
- In 19 of those 24, wallets `Vb2E…Kq8A` and `Np5S…Gy3J` — funded from the same intermediary as `Lx9P…Tc6R` two weeks earlier — bought 10–40 minutes *before* the public buy and sold inside the copier wave.
- `Lx9P…Tc6R` itself often makes only a small profit or loss; the cluster's combined profit is large.
- Your paper-copy log shows the hypothetical copier lost money on 21 of 30 trades.
- **Verdict:** follower-farming profile — remove from watchlist, add the three wallets to a "contra / avoid" list, and do not post accusations; it's your trading decision, not a public verdict.

**Related**
→ 9.5 Pump & dumps · → 9.6 Bundled launches · → 12.8 Market manipulation law · → 17.12 Dev wallet forensics · → 17.13 Cluster analysis · → 21.13 KOL tiers · → 22.12 Detecting fake smart money · → 22.13 KOL wallets · → 22.15 Wallet clustering · → 22.20 Exits · → 22.29 Wallet decay

---
## 22.23 — Risk controls for copy trading

**Level:** 🟠 Advanced

**What it is**
- Risk controls are the limits and safeguards that cap how much a copy-trading setup can lose — from bad trades, bad wallets, bad settings, *and* from hacks, bugs and your own impulses.
- Copy trading needs **more** controls than manual trading, because it runs unattended, fires many trades quickly, and inherits the risk choices of someone who doesn't know you exist.
- There are four layers: **custody/security** (where funds sit and who can move them), **position limits** (per trade, per token, per wallet, per day), **system controls** (pauses, kill switches, filters) and **personal controls** (time, mood, gambling-harm checks).
- Copied positions are **correlated**: several wallets you follow may be in the same cluster, the same meta, or reacting to the same post, so five "different" copies can be one bet.
- In meme coins the realistic worst case for any single copied position is −100% (rug, honeypot, liquidity pull), so limits must assume that, not a neat stop-loss.

**What it's used for**
- Making sure a losing streak, a farming wallet, or a compromised bot costs you a known, survivable amount.
- Stopping automated systems from compounding a mistake overnight.
- Keeping copy trading a small, contained experiment within a wider bankroll plan (→ 14.9).

**How to use it**
1. **Ring-fence the bankroll:** decide the maximum you will ever have in copy-trading wallets in total, as a small share of your crypto bankroll, and never top it up after losses within the same month.
2. **Separate wallets by role:** vault (cold, never connected to bots) → trading wallet → bot/copy wallet(s) with a small float (→ 2.8).
3. **Sweep profits out** of bot wallets on a schedule (e.g. weekly) to a wallet the bot cannot access; profits left in a hot bot are still at custody risk.
4. **Keep only the working float in the bot**: if you size 0.05 SOL per copy and allow 5 open positions, the bot does not need 20 SOL sitting in it.
5. **Per-trade cap:** fixed small size (→ 22.18); hard maximum even for proportional modes.
6. **Per-token cap:** one copy per token, no auto-adds, no manual "averaging down" on copied bags.
7. **Per-wallet cap:** maximum open exposure to any one copied wallet, and an automatic pause after N consecutive losses or a set drawdown on that wallet.
8. **Correlation cap:** if two or more copied wallets buy the same token, count it as one position for limits; don't let confluence (→ 22.21) bypass sizing.
9. **Daily and weekly loss limits:** when hit, pause all copying until a scheduled review — not until you "feel better".
10. **Kill switch:** know exactly how to stop every copy rule and withdraw funds within a minute, from your phone; practise it once.
11. **Token filters as a floor:** mint/freeze authority, honeypot simulation, transfer-tax, liquidity and holder-concentration filters where your tool supports them ⏳ (→ 16.2, 17.19).
12. **Security hygiene:** official links only, withdrawal PIN/2FA, Telegram two-step verification, no DMs from "support", separate device or browser profile for trading (→ 2.14, 2.15, 9.12).
13. **Change control:** change one setting at a time, date it in your journal, and leave it for a meaningful number of trades before judging.
14. **Scheduled review:** weekly per-wallet scorecard (→ 22.24); monthly decision to keep, pause or drop each wallet.
15. **Personal limits:** set a maximum time per day watching bots and charts; if you notice chasing losses, hiding losses, or borrowing to fund the bot, stop and read 14.8.

**Why it's good**
- Converts unknown tail risk into a known maximum loss — the most important property for any automated strategy.
- Protects you from the scenario that wipes out most copy traders: one bad week on autopilot.
- Makes it emotionally easier to follow rules, because the worst case was decided calmly in advance.
- Custody limits mean a bot exploit is an annoyance, not a disaster.

**Why it's bad / risks / limitations**
- Stops and filters reduce but don't remove loss: tokens can go to zero between blocks, honeypot checks can be evaded, and liquidity can vanish (→ 9.4, 9.13).
- Tight limits mean you will miss some big winners; that is the price of survival and should be accepted up front.
- Loss limits are easy to override manually; a limit you can switch off in two taps needs a personal rule *about* switching it off.
- Correlation is hard to see in real time — wallet clusters and shared information sources are often only visible in hindsight.
- Tool-side controls may be buggy or behave differently from their description ⏳; test them with tiny sizes before relying on them.
- No control protects against the operator of a custodial bot losing or misusing your funds — only keeping balances small does.

**Expert notes**
- **Custody reminder:** every trading bot or terminal that can trade for you without a prompt can, in principle, move your funds without one too — through compromise, insider abuse or a bug. Size the float to that risk, not just to market risk.
- **Think in "risk of ruin":** with a 1% per-copy size and a realistic win rate, even a long losing streak leaves most of the float intact; at 10% per copy, a normal streak can end the experiment (→ 8.15).
- **Track "uncopied exposure"**: positions where the target has exited invisibly (transfers, alt wallets) are risk you don't know you have — review open positions against the target's current balance daily.
- **Separate experiments:** run new wallets on a "probation" bot wallet with even smaller size, and only promote them after enough measured trades.
- **Plan for tool failure:** keep the exported private key of every bot wallet so you can exit through another wallet app if the bot goes down mid-crash.
- **UK tax reality ⏳:** each swap is generally a disposal for UK Capital Gains Tax purposes — including spending SOL/ETH to buy a token — so a busy copy bot can generate hundreds of disposals a month. Share-pooling plus the same-day and 30-day matching rules apply, records are your responsibility, and crypto tax software becomes essential (→ 12.2, 12.5, 12.6). General information only; check current HMRC guidance or a professional.
- **Regulatory reality ⏳:** many copy-trading bots are offshore and unregulated; UK consumer protections are unlikely to apply if one fails, and the FCA has warned generally that people investing in cryptoassets should be prepared to lose all their money (→ 12.7).

**Worked example (hypothetical)**
- Crypto bankroll: 50 SOL. Copy-trading cap: 3 SOL total (6%), split across a 2 SOL main copy wallet and a 1 SOL probation wallet.
- Main wallet: 0.03 SOL per copy (1.5% of its float), max 5 open, max 8 copies/day, daily loss limit 0.15 SOL, pause any copied wallet after 5 consecutive losses.
- Probation wallet: 0.01 SOL per copy, new wallets only, promoted after 30 measured trades with a capture ratio ≥ 0.5 (→ 22.24).
- Profits swept to the trading wallet every Sunday; the vault is never connected to any bot.
- One Tuesday the bot hits the daily loss limit by 11:00 and pauses — all three losses came from wallets that bought the same token within two minutes, which your correlation cap would have treated as one position. You add a "same token = one position" rule and resume on Wednesday.

**Related**
→ 2.8 Wallet architecture · → 2.14 Account security · → 8.2 Position sizing · → 8.3 Risk management rules · → 8.15 Expected value & win-rate maths · → 9.14 Platform & counterparty risk · → 12.2 UK tax · → 12.5 Record-keeping · → 14.8 Gambling warning signs · → 14.9 Bankroll management · → 16.3 Wallet security checklist · → 22.18 Copy settings

---

## 22.24 — Measuring your results against the wallet you copy

**Level:** 🟠 Advanced

**What it is**
- Copy trading has a built-in benchmark: the wallet you copy. The question is not "did I make money?" but "**how much of the wallet's edge did I actually capture, after latency and fees?**"
- **Entry gap:** `your average entry price ÷ the wallet's average entry price − 1` — your latency tax in one number (→ 22.19).
- **Exit gap:** `the wallet's average exit price ÷ your average exit price − 1` — how much worse you sold (positive = you sold lower).
- **Return gap:** wallet's % return minus your % return on the same trade, in percentage points.
- **Capture ratio:** the sum of your % returns divided by the sum of the wallet's % returns on the same set of trades (equal-weighted); 1.0 means you matched them, 0.5 means you kept half, below 0 means they made money while you lost.
- **Copy rate / miss rate:** of the wallet's qualifying trades, how many your bot actually copied, how many failed, and whether misses were disproportionately winners or losers.
- **Fee drag:** total bot, venue, priority and tip fees as a % of capital deployed — reported separately so you can see whether fees or latency are the bigger leak.
- **Expectancy:** your average SOL profit or loss per copied trade (→ 8.15), which is what ultimately decides whether to continue.

**What it's used for**
- Deciding objectively whether to keep, resize, pause or drop each copied wallet.
- Separating three different failure modes: a bad wallet, a bad copy setup (latency/fees/settings), or bad luck in a small sample.
- Detecting wallet decay and follower farming (→ 22.22, 22.29) — both show up as a widening gap between the wallet's results and yours.
- Keeping honest, complete records that also serve tax purposes (→ 12.5).

**How to use it**
1. **Log every copy, including failures and skips**: date/time, slot, token address, wallet copied, wallet's buy size and average price, your size and average price, fees paid, exit times/prices for both, and the reason for any skip.
2. **Pull the wallet's actual fills from the chain** (explorer or API), not from a terminal's PnL summary, which may count unrealised gains or mishandle transfers (→ 22.11).
3. **Compute per-trade metrics**: entry gap, exit gap, wallet %, your %, return gap, fees in SOL.
4. **Aggregate per wallet** weekly: average entry gap, capture ratio, your win rate vs theirs, expectancy in SOL, max drawdown, copy rate.
5. **Wait for a minimum sample** before big decisions — e.g. 30+ copied trades per wallet — because meme-coin returns are dominated by a few outliers.
6. **Check outlier dependence**: recompute capture ratio without the single best trade; if the result flips from positive to negative, your "edge" is one lucky copy.
7. **Compare with simple benchmarks**: just holding SOL/ETH over the same period, and "do nothing"; if copying underperforms both after fees, stop.
8. **Measure in SOL (or the chain's base asset) and in GBP**: SOL terms show trading skill net of the base asset's moves; GBP terms are what matter for your life and your tax.
9. **Set decision rules in advance**, e.g. pause a wallet if capture ratio < 0.5 or expectancy < 0 after 30 trades; drop it if still below after a further 20 trades at reduced size.
10. **Diagnose before you tweak**: large entry gap → latency/venue problem; large exit gap → exit approach problem (→ 22.20); high fee drag → size too small for fees; fine gaps but negative results → the wallet itself isn't good.

**Worked example — a per-wallet scorecard (hypothetical, 10 trades, 0.1 SOL fixed size, fees included)**

| # | Token (hyp.) | Wallet return | Your return | Entry gap | Note |
|---|---|---|---|---|---|
| 1 | `$AAA` | +120% | +70% | +14% | Mirrored exit landed after its sell |
| 2 | `$BBB` | −40% | −48% | +9% | |
| 3 | `$CCC` | +15% | −5% | +16% | Wallet's small win became your loss |
| 4 | `$DDD` | −60% | −72% | +11% | |
| 5 | `$EEE` | +300% | +160% | +35% | Heavy copier wave |
| 6 | `$FFF` | −25% | −35% | +8% | |
| 7 | `$GGG` | +8% | −12% | +12% | Scalp — uncopyable |
| 8 | `$HHH` | −90% | −95% | +5% | Rug; your sell landed after liquidity drained |
| 9 | `$III` | +45% | +20% | +10% | |
| 10 | `$JJJ` | −10% | −22% | +7% | |

- **Wallet:** sum of returns +263 points → average **+26.3%** per trade; win rate 5/10.
- **You:** sum of returns −39 points → average **−3.9%** per trade; win rate 3/10; at 0.1 SOL per trade that is **−0.039 SOL on 1 SOL deployed**.
- **Average entry gap:** +12.7%. **Capture ratio:** −39 ÷ 263 ≈ **−0.15** — the wallet made money; copying it lost money.
- **Without trade #5 (the outlier):** the wallet still averages ≈ −4.1% (−37 ÷ 9), you ≈ −22.1% (−199 ÷ 9) — even the wallet's edge depended on one trade.
- **Diagnosis:** small wins (#3, #7) turned into losses → latency and fees eat anything under ~+20%; the wallet's results are outlier-driven; sample still small.
- **Decision under the pre-set rules:** keep at probation size for 20 more trades with a stricter price-drift filter, or drop; do not increase size hoping for the next #5.

**Why it's good**
- It answers the real question honestly, using the copied wallet as a ready-made benchmark.
- It separates "the wallet is bad" from "my setup is bad", which tells you whether to change wallets or change settings.
- It catches decay and farming early, often before your bankroll notices.
- The same records double as tax records — a huge saving with high-volume copy bots (→ 12.5, 12.6).

**Why it's bad / risks / limitations**
- It takes real effort; many people skip it and rely on the bot's dashboard, which usually shows *your* PnL but not the comparison.
- Small samples mislead in both directions; a few trades can make a bad wallet look great or a good one look terrible.
- Wallet-side data is messy: transfers, multiple wallets, partial fills and fees in different places make exact "wallet return" hard to compute.
- Equal-weighted capture ratios ignore that the wallet may size trades very differently; supplement with SOL-weighted figures where you can.
- Measuring obsessively in real time can itself become a compulsion; review on a schedule, not every alert (→ 14.10).

**Expert notes**
- **The entry gap is the leading indicator**: if a wallet's typical winning trade is +40% and your median entry gap is +20%, the maths is almost lost before exits are even considered.
- **Bucket by venue and hold time**: capture ratios often differ hugely between bonding-curve copies and graduated-token copies of the *same* wallet — you may keep one and drop the other.
- **Track missed-trade quality**: if your bot's failed copies are disproportionately the wallet's big winners (because those are the trades with the biggest copier rushes), your real capture is worse than the copied-trade sample suggests.
- **Watch the trend, not just the level**: a capture ratio drifting down over months often means the wallet has more followers or changed style (→ 22.29).
- **Compare with a paper "no-latency" copy**: record what you'd have got at the wallet's exact prices with your fees; the difference between that and your actual result is pure latency/exit cost.
- **Store raw data**, not just summaries — a simple spreadsheet or CSV per wallet that later feeds a scoring model (→ 22.25, 22.26).

**Related**
→ 8.15 Expected value & win-rate maths · → 8.16 Trade journaling · → 12.5 Record-keeping · → 12.6 Crypto tax software · → 16.5 Trade journal template · → 22.11 Vetting a wallet · → 22.19 Latency · → 22.25 Wallet-scoring model · → 22.29 Wallet decay

---

## Part summary — key takeaways

- Copy trading is **structurally disadvantaged**: you buy after the wallet's own price impact and after faster copiers, and you sell after its exit has already moved the price.
- Automatic copying means something signs for you unattended; with most bots that means the operator holds or can use your keys — keep floats small and sweep profits out.
- Pick tools by chain support, detection speed, sell-copying and filters, not by brand or influencer recommendation; tool features change constantly ⏳.
- Start in **alert-only/paper mode**, then copy one wallet at a time with fixed, small sizes.
- Fixed size beats proportional sizing for beginners; any proportional mode needs a hard cap.
- Filters on **minimum target buy size** and **maximum price drift** attack the two biggest leaks: bait/test buys and late entries.
- On constant-product pools and curves, price scales with the **square** of the quote reserve, so a few SOL of copier inflow can add 20–60% to your entry on a thin curve.
- Fees compound: the token must rise `1/(1−f)² − 1` just to break even — ~13% at 6% all-in per side.
- Plan exits in advance; a hybrid (initials out at a multiple, mirror the rest, hard and time stops) avoids relying on seeing the target's exit.
- Watch token **transfers** as well as swaps — many exits are invisible to copy bots.
- Confluence only counts when wallets are **independent**; collapse linked wallets, weight by quality and conviction, and penalise drift and sells.
- Follower-farming wallets profit from their copiers; the tell is profit correlated with copier flow, linked wallets pre-loading, and sells inside the copier wave.
- Detect patterns to protect yourself, not to accuse people; deliberately farming followers can be market abuse or fraud.
- Use layered risk controls: ring-fenced bankroll, per-trade/token/wallet/day caps, correlation caps, kill switch, security hygiene.
- Measure every copied wallet with **entry gap, exit gap, capture ratio, fee drag and expectancy**; decide with 30+ trades and pre-set rules.
- Check whether your results depend on one outlier; if removing the best trade flips the result, there is no reliable edge.
- UK: each swap is generally a CGT disposal — high-volume bots create heavy record-keeping; use software and keep raw data ⏳.
- If copy trading starts to feel compulsive, or you are chasing losses, stop and read 14.8.

## Quick-reference card

| Step | Check | Rule of thumb (example, not advice) |
|---|---|---|
| Before copying | Wallet vetted? (22.11–22.15) | Realised PnL, 30+ trades, no farming pattern |
| Tool | Official link, own copy wallet, key exported, 2FA/PIN on | Float = money you could lose to a hack |
| Size | Fixed, small | ~0.5–1% of copy float per trade; 1 copy per token |
| Filters | Min target buy, max drift, safety gates | Skip test buys; skip if price > ~1.5–2× their entry |
| Slippage | Curve vs graduated | ~10–15% curve; ~3–8% deep pool; sells higher |
| Fees | All-in per side `f` | Break-even = `1/(1−f)² − 1`; keep tips ≤ ~1% of size |
| Latency maths | `(X_you / X_target)² − 1` | Thin curve: each extra ~1 SOL ahead of you ≈ +4–5% entry |
| Exit | Hybrid plan set in advance | Initials at ~2×, mirror rest, hard stop, time stop, transfer alerts |
| Confluence | Gate → collapse links → weight → drift → sells | Count entities, not wallets |
| Farming red flags | Copier wave, sells inside wave, pre-loaded linked wallets | Remove wallet; use as contra-indicator |
| Risk caps | Per trade / token / wallet / day / correlation | Daily loss limit → pause; practise the kill switch |
| Measure | Entry gap, exit gap, capture ratio, fee drag, expectancy | Pause if capture < 0.5 or expectancy < 0 after 30 trades |
| Security | Bot = hot, custodial-in-practice | Sweep profits weekly; vault never touches a bot |
| UK tax ⏳ | Each swap generally a disposal | Keep raw logs; use crypto tax software |
