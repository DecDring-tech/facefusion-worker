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
