# 23 — Trading Bots & Terminals · Part 2: 🟡 Terminals & Bots In Depth

> **Level:** 🟡 Intermediate. Assumes you have read Part 1 (→ 23.1–23.8): what bots and terminals are, how generated wallets and transaction sending work, custody risk, fees and safe setup. Builds on the short overviews in → 5.6 (terminals) and → 5.7 (Telegram bots).
>
> **Overview:** This part goes tool by tool through the platforms meme traders actually use: Photon, BullX, GMGN, Axiom, the "other" terminals (Padre/Terminal, Fomo, Nova, Bloom, Phantom Terminal and the DexScreener/Birdeye/Jupiter interfaces), the main Telegram bots (Trojan, BONKbot, Maestro, Banana Gun, Sigma and others), and the EVM/Base/BNB/Robinhood Chain tools. For each one: what it is, who runs it (where publicly known), chains, features, custody model, fee model, strengths, weaknesses, reported incidents, and a step-by-step "how to use it". It ends with a comparison matrix and a "which tool for which trader" guide.
>
> **⏳ Read this first:** every tool fact in this file (fees, chains, owners, features, status) is time-sensitive and marked ⏳. Status was checked against public reporting in **December 2026**, but this market changes monthly: tools get acquired, rebrand, pause trading or get exploited. Before trusting any detail, check the tool's own docs and announcements, reached **only via links you have verified from more than one source** — phishing clones of every tool here exist (→ 23.24, 2.11). Not financial advice. UK reader: none of these tools are FCA-authorised investment firms, there is no FSCS protection, and every swap is a disposal for HMRC purposes (→ 12).

**Contents**
- 23.9 — Photon
- 23.10 — BullX (and BullX NEO) — *trading suspended since June 2026*
- 23.11 — GMGN
- 23.12 — Axiom
- 23.13 — Other terminals & built-in trading (Padre/Terminal, Fomo, Nova, Bloom, Phantom Terminal, DexScreener, Birdeye, Jupiter)
- 23.14 — Telegram bots in depth: Trojan, BONKbot, Maestro, Banana Gun, Sigma & others
- 23.15 — EVM, Base, BNB (and Robinhood Chain) bots and terminals
- 23.16 — Choosing a tool: comparison matrix & "which tool for which trader"
- Part summary · Quick-reference card

**How to read the tool topics:** each one uses the same fields — *What it is* · *Who runs it, chains, custody & fees* · *Key features* · *What it's used for* · *How to use it* · *Why it's good* · *Why it's bad / risks* · *Reported incidents & status* · *Expert notes* · *Worked example* · *Related*. "Reported" means the claim comes from press or on-chain analysts, not from us testing it.

---

## 23.9 — Photon

**Level:** 🟡 Intermediate

**What it is**
- Photon ⏳ is a browser-based trading terminal, best known as one of the first "fast web apps" for Solana meme coins, launched in the 2023–24 cycle and still widely used in 2026 ⏳.
- It is a website, not a Telegram bot: you sign in, get a trading wallet, and trade from live token lists and charts with one-click buy/sell buttons.
- Its signature screen is a launchpad feed (often called "Memescope" ⏳) split into lanes such as newly created, about to graduate from the bonding curve, and graduated/migrated (→ 4.5, 19.x).
- It sits in the same category as Axiom, GMGN and (formerly) BullX: a data-dense screen plus an execution engine that signs and sends your trades for you (→ 23.3).
- Photon pages typically show the token's chart, liquidity, market cap, holder count, top-holder share, dev wallet info and recent trades, so you can screen and buy without leaving the page ⏳.

**Who runs it, chains, custody & fees ⏳**
- Ownership: third-party project databases attribute Photon to a team called **Tiny Astro** ⏳; the individuals are not prominently public, which is normal in this sector but means limited legal accountability.
- Chains: Solana is the core product ⏳. Photon has also run separate EVM versions (Ethereum and Base have been offered at various times) ⏳, and one project database reports a **BNB Chain version launched in June 2026** — we could not confirm this from a second source, so verify before relying on it ⏳.
- Custody: Photon generates a trading wallet for you and describes its model as non-custodial ⏳. In practice the platform's backend can sign trades on your behalf the moment you click, which is exactly what makes it fast — treat it as a **hot wallet you share trust with the operator on** (→ 23.4).
- You can usually export the private key of the generated wallet ⏳; do it on day one and store it offline (→ 2.2).
- Fees: third-party guides consistently report a **percentage fee on every successful buy and every successful sell** (commonly cited at about 1%, taken in SOL) ⏳ — check the current rate in the app before trading.
- On top of Photon's fee you pay network fees, priority fees and any Jito tip / MEV-protection tip you set (→ 5.9, 23.20).
- Referral programmes give a fee discount to referred users and a fee share to referrers ⏳ — the reason so many influencers post Photon links (→ 23.5).

**Key features ⏳**
- Launchpad lanes (new → near-graduation → migrated) with filters for dev holding, top-10 share, social links present, bundles/snipers where shown.
- One-click "quick buy" presets (e.g. fixed SOL amounts) and percentage sell buttons (25/50/100%).
- Per-preset slippage, priority fee and MEV-protection settings (→ 23.7).
- Limit orders, take-profit / stop-loss and auto-sell rules (→ 23.18).
- Wallet tracking and a watchlist; multi-wallet support for splitting positions (→ 23.21).
- Trending and "recently migrated" boards for tokens that just moved to a DEX pool.

**What it's used for**
- Watching the pump.fun-style pipeline in real time and buying tokens at the moment you decide, without pasting contract addresses into a swap site.
- Fast exits: percentage sell buttons and TP/SL let you manage a position in seconds during a spike.
- First-pass screening: the token page gives enough data to throw out obvious rugs before deeper research (→ 6.15, 17.x).

**How to use it (step by step)**
1. Find the real Photon site by cross-checking its official X account, a reputable aggregator and an existing user — never via a search ad or a DM (→ 2.11, 23.24).
2. Create a **fresh, dedicated trading wallet** in your browser wallet (or use the one Photon generates) — never connect your vault wallet (→ 2.8).
3. Sign in and let Photon create its trading wallet; immediately export and back up the private key offline.
4. Turn on every account-security option offered (2FA, withdrawal confirmations) ⏳ (→ 2.14).
5. Fund the trading wallet with a small amount you can lose entirely — e.g. a few days' worth of planned trade sizes, not your whole bankroll (→ 14.x).
6. Open settings and create presets: buy size, slippage, priority fee, MEV protection on/off, and auto-sell rules if you use them.
7. Test with a tiny buy and an immediate sell of a liquid token to see the fee, the fill price and how long it takes to land.
8. Use the launchpad lanes only as a shortlist: open each candidate, check holders, dev wallet and bundle data, then do your normal checks (→ 17, 20).
9. Buy with a preset; set a TP/SL or note your exit plan before the price moves.
10. Sweep profits back to your vault wallet regularly and keep the trading balance small.

**Why it's good**
- Mature and battle-tested relative to newer tools; many traders learned on it, so guides and troubleshooting threads are plentiful ⏳.
- Fast execution from a normal browser with no Telegram dependence.
- The launchpad lanes compress a lot of information into one screen, saving minutes per token.
- Sell buttons and TP/SL are quick to reach, which matters more than buy speed for most retail traders.

**Why it's bad / risks / limitations**
- A ~1% per-side fee (if that is the current rate ⏳) compounds brutally for active traders: 50 round trips can cost the equivalent of your whole position (→ 23.5).
- Platform-signed trades mean you trust Photon's key handling, backend and staff; "non-custodial" does not mean "nothing can go wrong".
- Its data (bundle %, sniper %) are heuristics — sophisticated deployers spread supply across fresh wallets to look clean (→ 10.7, 17.x).
- Several newer terminals have overtaken it on share of Solana terminal volume in 2025–26 (Axiom, then Fomo, per reported analytics) ⏳ — fewer users can mean slower feature development.
- Phishing clones of Photon have been a recurring problem; one wrong URL can drain the wallet you connect.

**Reported incidents & status ⏳**
- Status (Dec 2026): operating; still listed among the main Solana terminals in 2026 comparison guides ⏳.
- We found no reported platform-wide exploit of Photon in 2025–26 searches; absence of reports is not proof of safety.
- Lookalike Photon sites and fake "Photon" ads have been widely reported as a phishing vector — the main documented risk for users.

**Expert notes**
- Measure Photon against an aggregator: buy the same small size of a liquid token on Photon and via Jupiter and compare the effective price after fees (→ 23.22).
- If you use Photon on more than one chain, each chain has its own wallet and balance — keep a written list of every generated address so nothing is forgotten (→ 23.21).
- The "about to graduate" lane is the most dangerous place to buy: bundlers often dump into migration (→ 17.x, 23.17).
- Fee rebates/referral cashback can make Photon cheaper than the headline rate — compare *net* fees, not sticker fees.

**Worked example (hypothetical)**
- You fund a fresh Photon wallet with 2 SOL. Preset A = 0.1 SOL buy, 15% slippage, moderate priority fee, MEV protection on. You buy a migrated token, set TP at +100% for half and SL at −40%. With a ~1% fee each side, a round trip on 0.1 SOL costs about 0.002 SOL in Photon fees plus network costs — small per trade, but 100 trades a week is ~0.2 SOL (10% of the wallet) before any losses.

**Related:** → 5.6 Terminals · 23.3 Under the hood · 23.4 Custody · 23.5 Fees · 23.17 Sniping · 23.18 TP/SL · 23.24 Phishing terminals

---

## 23.10 — BullX (and BullX NEO)

**Level:** 🟡 Intermediate

**What it is**
- BullX ⏳ was a multi-chain web trading terminal with a companion Telegram bot; its later version, **BullX NEO**, was one of the most-used Solana terminals of 2024–25 ⏳.
- It offered the classic terminal set: new-pair feed ("Pump Vision"-style launchpad lanes ⏳), token pages with holder/dev data, one-click trading, limit orders, auto-sell and wallet tracking.
- **Status: trading suspended.** BullX announced that trading in the current version of its app would be suspended from **00:00 UTC on 1 June 2026** ⏳ (reported by crypto.news, quoting a Discord announcement of 31 May 2026).
- Wallet functions (balances, withdrawals, wallet management) were reported to remain available after the pause ⏳.
- BullX said the pause was to focus on a "next version", but gave no date; independent status checks in September and early November 2026 still showed trading disabled on all chains and no new version ⏳.
- We include it in depth because many traders still hold funds or old wallets there, because "BullX v2" relaunch scams are an obvious risk, and because it is a textbook case of **tool lifecycle risk**.

**Who runs it, chains, custody & fees ⏳**
- Ownership: the team behind BullX is not prominently documented in public sources; treat it as a pseudonymous operator ⏳.
- Chains (before the pause): Solana, Ethereum, Base, BNB Chain, TRON and others at various times ⏳ — each chain with a separate generated wallet.
- Custody: BullX generated trading wallets and signed trades for you, so in practice it held signing power over those wallets — the same trust model as Photon or a Telegram bot ⏳.
- Fees (before the pause): a percentage fee per trade, commonly cited around 1% in guides ⏳, plus network/priority fees.
- Official domains have been cited by trackers as bullx.io and neo.bullx.io ⏳ — but verify any link from multiple sources; lookalike sites exist.

**Key features (as it operated) ⏳**
- Multi-chain switching from one interface — its main selling point vs Solana-only rivals.
- Launchpad lanes for pump.fun-style tokens and graduated pools.
- Limit orders, auto-sell, TP/SL and DCA-style orders (→ 23.18).
- Wallet tracking, copy-style alerts and multi-wallet management.
- Telegram bot integration so alerts and trades could be done on mobile.

**What it's used for (now)**
- **Withdrawing** any remaining funds and exporting keys from old BullX wallets.
- Learning what to do when a tool you depend on stops trading without warning.

**How to use it now (step by step, if you still have a BullX wallet)**
1. Do **not** search for "BullX login" and click the first result; find the official link via BullX's long-standing official X/Discord and at least one independent tracker.
2. Log in and check every chain's wallet balance — people forget the BNB, Base or TRON wallets they funded once.
3. Withdraw everything to a wallet **you** control (your own trading or vault wallet) (→ 2.8).
4. Export each generated wallet's private key and store it offline, then import it into your own wallet app to confirm you can see the funds independently ⏳.
5. Check for open limit orders or leftover token balances; if trading is disabled, import the exported key into your own wallet (e.g. Phantom/Rabby) and sell from there via an aggregator (→ 5.4).
6. Revoke any token approvals the BullX EVM wallets gave, if you will keep using those addresses (→ 2.9).
7. Ignore any DM, ad or "airdrop" claiming to be BullX NEO 2 / a migration / a claim portal unless it is confirmed on official channels — this is classic relaunch bait (→ 23.24).
8. Record your final trades and withdrawals for HMRC records before you lose access to the history (→ 12).
9. Move to another tool only after reading its own topic here — don't just pick whatever ad appears next.

**Why it was good**
- One interface for several chains, at a time when most terminals were Solana-only.
- Clean, fast UI with a strong launchpad feed; popular with traders who rotated between Solana and BNB/Base metas.
- A Telegram bot companion made it usable on mobile.

**Why it's bad / risks / limitations**
- The pause shows that a terminal can **stop trading overnight** — leaving people with open positions in illiquid tokens unable to sell from the interface they knew.
- Because keys were platform-generated, users who never exported them depended entirely on BullX keeping the wallet functions online.
- Dormant accounts are a security liability: the Bloom incident in October 2026 (→ 23.13) included wallets inactive since early 2025, showing old bot wallets can be drained long after you stop using them.
- Reviews and "best terminal" lists from early 2026 still recommend BullX — outdated content can send new users to a tool that no longer trades, or to a clone.
- A paused product with a famous name is a magnet for fake "relaunch" sites and fake token airdrops.

**Reported incidents & status ⏳**
- 31 May 2026: Discord announcement that trading in the current version would be suspended from 1 June 2026 ⏳.
- 1 June 2026: trading pause took effect; wallet access and withdrawals reported to remain open; BullX did not describe it as a shutdown ⏳.
- September–November 2026: independent status pages reported "wallet-only" mode and no new version; one tracker noted no posts on the official X account for several months ⏳.
- We found no reported large platform exploit of BullX; the main risks are stranded funds and impersonation.

**Expert notes**
- Build an **exit plan for every tool**: exported keys, a list of every generated address, and a fallback way to sell (your own wallet + aggregator). Test the fallback once while things are calm.
- Never keep more on a terminal than you'd accept being "frozen" for weeks.
- When a terminal pauses, check whether its *wallets* are standard (importable into Phantom/MetaMask) — if they are, the pause is an inconvenience, not a loss.
- Tool churn is constant: in 2025–26 alone, Padre was bought and rebranded, Vyper was bought and sunset, Solsniper was bought by Phantom, and BullX paused ⏳. Diversify across at least two tools you know how to use.

**Worked example (hypothetical)**
- You had 0.8 SOL and an old BNB wallet on BullX holding a dead meme token. You log in via a verified link, withdraw the SOL, export both keys, import the BNB key into Rabby, see the token is worth ~$2, decide it's not worth gas to sell, revoke approvals, and record a negligible-value disposal note for your tax records (→ 12).

**Related:** → 23.4 Custody · 23.23 Failure modes & outages · 23.24 Fake bots & relaunch scams · 2.9 Revoking approvals · 2.16 If you're hacked

---

## 23.11 — GMGN

**Level:** 🟡 Intermediate

**What it is**
- GMGN (also written GMGN.AI) ⏳ began as a meme-coin **data and smart-money tracking site** and grew into a full multi-chain trading terminal with a Telegram bot.
- Its core identity is analytics: wallet labels (smart money, KOL, sniper, insider, fresh wallet ⏳), wallet PnL pages, token holder breakdowns and "trenches"-style new-launch feeds (→ 6.14, 22.x).
- You can use it purely for research (no wallet connected) or trade from it with a generated or connected wallet ⏳.
- In 2026 it expanded aggressively across chains and added AI-agent tooling ⏳.

**Who runs it, chains, custody & fees ⏳**
- Ownership: GMGN's team is reported to be Asia-based and is not prominently public ⏳.
- Chains: a mid-2026 article listed ten networks — Solana, BNB Chain, Base, Ethereum, TRON, Monad, HyperEVM, MegaETH, X Layer and Robinhood Chain ⏳; check the app for the current list.
- Volume mix: a September 2026 analysis reported that Robinhood Chain and BNB Chain made up most of GMGN's tracked monthly volume, with BSC overtaking Solana ⏳ — it is no longer a "Solana tool" first.
- GMGN reportedly added Robinhood Chain trading support within days of that chain's 1 July 2026 mainnet launch and became a leading terminal there ⏳ (→ 23.15).
- Custody: GMGN generates trading wallets it can sign with (bot-style trust), and also lets you connect an external wallet for some functions ⏳ — understand which mode you are in.
- Fees: guides describe a flat percentage per trade (commonly cited ~1%) across chains ⏳, plus network/priority fees; referral discounts exist ⏳.

**Key features ⏳**
- Smart-money and KOL wallet tags, wallet PnL/win-rate pages and wallet follow/alerts (→ 22.x).
- Copy trading and wallet-triggered auto-buys (→ 23.19, 22.17).
- Token pages with dev history, holder distribution, sniper/insider/bundle percentages and "rug probability"-style warnings — heuristics, not guarantees.
- New-pair / "trenches" feeds per launchpad, including pump.fun, LetsBonk and Four.meme ⏳.
- Limit orders, TP/SL, auto-sell, anti-MEV options (→ 23.18, 23.20).
- 2026 additions reported: "AI Skills" for AI agents to use GMGN data and trading (September 2026), a Callout Dashboard (October 2026), Clans and Trading Recap (November 2026) ⏳.
- Telegram bot companion for mobile alerts and trading ⏳.

**What it's used for**
- Wallet research: finding which wallets bought early, what they hold and how they have performed (→ 22.5–22.8).
- Cross-chain meme trading from one account, especially BNB and newer EVM chains where Solana-only terminals are absent.
- Copy trading — with all the caveats in → 22.17–22.23.
- A free first-pass "is this token obviously rigged?" screen even if you trade elsewhere.

**How to use it (step by step)**
1. Start in **research-only mode**: browse token and wallet pages without connecting anything.
2. When ready to trade, verify the official site/bot handle via multiple sources; impersonator GMGN bots and sites exist (→ 23.24).
3. Log in and create (or connect) a dedicated trading wallet per chain; export every generated private key and store them offline.
4. Enable any 2FA/withdrawal security offered ⏳ and protect the Telegram account linked to the bot (→ 2.14).
5. Fund only the chain you plan to trade, with a small balance.
6. Set presets per chain: buy size, slippage, gas/priority fee, anti-MEV, auto-sell.
7. Research: open a token page, check dev wallet history, top holders, sniper/insider %, and click into the biggest holders' wallet pages.
8. If copy trading, start with **tiny fixed sizes** and strict caps on per-trade and daily spend (→ 22.18, 22.23).
9. Trade, set exits, and log each trade (GMGN PnL pages help, but keep your own records for HMRC → 12).
10. Sweep profits back to your vault wallet weekly.

**Why it's good**
- Among the richest free wallet-analytics layers in the meme space; strong for learning how "smart money" actually behaves.
- Very broad chain coverage — often first to support new meme chains ⏳.
- Research and execution in one place, plus mobile via Telegram.
- Useful even if you never trade on it.

**Why it's bad / risks / limitations**
- "Smart money" labels are algorithmic; farmers deliberately make wallets look smart so followers buy their bags (→ 22.22).
- Copy trading always fills after the copied wallet — you buy higher and sell lower (→ 22.19).
- Many chains = many generated wallets = more keys to manage and more places for forgotten balances.
- Bot-style signing means the operator's security is your security; an offshore, pseudonymous team offers little recourse.
- Contests, leaderboards and recaps gamify trading and can encourage overtrading (→ 14.5).
- Some features or the whole service may be geo-restricted or change terms for UK users ⏳ — check terms; using a VPN to evade restrictions may breach them.

**Reported incidents & status ⏳**
- Status (Dec 2026): operating and expanding; reported as a top terminal by volume on Robinhood Chain and large on BNB Chain ⏳.
- GMGN ran a "Global Championship" trading contest in 2026, with a live final in London around Solana Breakpoint in November 2026 ⏳ (reported).
- We found no reported platform-wide exploit of GMGN in 2025–26 searches; impersonation and fake bots remain the main documented user risk.

**Expert notes**
- Use GMGN's wallet pages to **audit a KOL** before trusting their calls: did they buy before posting, and sell into their followers? (→ 21.11, 22.22).
- Cross-check GMGN holder data against a second source (Bubblemaps, Solscan/BscScan) before acting on a "clean" reading (→ 6.7).
- Treat any per-token "safety score" as one input; scores are tuned to catch yesterday's scam patterns.
- If you only use GMGN for research, you never need to fund a GMGN wallet at all — the safest way to get its main value.

**Worked example (hypothetical)**
- A new BNB token is trending. On GMGN you see the dev wallet launched 14 tokens in 30 days, all dead within hours, and three "smart money" wallets bought in the first block — all funded from the same exchange withdrawal minutes earlier. That's a serial-deployer + coordinated-wallet pattern (→ 17.x, 10.7). You skip it, having spent nothing but two minutes.

**Related:** → 6.14 Smart-money tools · 22.17 Copy-trading tools · 22.22 Follower farming · 23.19 Copy-trade features · 23.15 EVM/BNB tools

---

## 23.12 — Axiom

**Level:** 🟡 Intermediate

**What it is**
- Axiom (Axiom Exchange / "Axiom Trade") ⏳ is a web trading platform that became the dominant Solana meme terminal through 2025 and the first half of 2026 ⏳.
- It combines a launchpad feed ("Pulse" ⏳: new pairs, final stretch before graduation, migrated), token pages, one-click trading, wallet and X (Twitter) tracking, and perpetual futures via Hyperliquid ⏳.
- It has added non-meme products: perps, yield and prediction-market integration (it is reported as a Polymarket "builder") ⏳ — positioning itself as an all-in-one trading app.

**Who runs it, chains, custody & fees ⏳**
- Ownership: Axiom is reported to be **Y Combinator-backed** (a pre-seed round reported in 2025) ⏳ — more corporate visibility (named backers, press coverage, public statements) than most terminals.
- Chains: Solana is the main chain; a 2026 directory listing also cites BNB Chain, Ethereum, Base, Robinhood Chain and others for spot, with perps on Hyperliquid ⏳. Tools are reported to be thinner off Solana, and each chain has its own balance ⏳.
- Custody: Axiom uses embedded wallets that it describes as non-custodial, reportedly built on third-party key-management infrastructure ⏳ — the platform still signs instantly on your instruction, so operator and infrastructure security matter (→ 23.4).
- Fees: a percentage fee per spot trade (tiered/discounted via referrals and rewards programmes ⏳ — check the current schedule), plus network/priority fees and tips.
- Perps: reported as a small platform (builder) fee on top of Hyperliquid's own fees ⏳ — trading directly on Hyperliquid avoids that markup.
- Execution: Axiom says it routes through Jito bundle infrastructure to land transactions quickly ⏳ (→ 23.20).

**Key features ⏳**
- Pulse launchpad lanes with filters (dev holdings, top-10, snipers, bundles, socials, KOL buys).
- Wallet tracker and X/Twitter account monitor that flag when tracked wallets trade or tracked accounts post contract addresses.
- Migration and limit orders, TP/SL, auto-sell, multi-wallet buying (→ 23.17, 23.18, 23.21).
- Perps on Hyperliquid inside the same account (→ 10.15).
- Rewards/points and cashback programmes tied to volume ⏳.

**What it's used for**
- Fast Solana meme trading with heavy filtering and social monitoring in one window.
- Watching specific wallets and X accounts and reacting within seconds.
- Hedging or speculating with perps without moving funds to another venue.

**How to use it (step by step)**
1. Verify the official site via Axiom's official X account and an independent source; Axiom phishing domains are common because it is popular.
2. Sign up and let it create the embedded wallet; **export and back up the private key** straight away (→ 2.2).
3. Turn on 2FA / passkeys and any withdrawal protections offered ⏳ (→ 2.14).
4. Deposit a small trading balance from a wallet that holds nothing else important.
5. Configure presets (P1/P2/P3-style buy presets ⏳): amount, slippage, priority fee/tip, MEV mode.
6. Set up Pulse filters to cut noise, e.g. hide tokens with high dev holdings or bundles (→ 20.x).
7. Add wallets and X accounts to trackers only after you have researched them (→ 22.5).
8. Trade with presets; set TP/SL or migration-sell rules immediately.
9. If you touch perps, read → 10.15 first; leverage on meme assets can liquidate in minutes.
10. Withdraw profits to your vault wallet and export trade history for tax records (→ 12).

**Why it's good**
- Very polished, fast interface; set the 2025 standard for terminal UX ⏳.
- More corporate visibility (named backers, press coverage, public responses to incidents) than many pseudonymous tools.
- Integrated X monitoring and wallet tracking reduce the number of tabs you need.
- Perps and spot in one account can be convenient for experienced traders.

**Why it's bad / risks / limitations**
- **Privacy risk from insiders:** a February 2026 ZachXBT investigation alleged that an Axiom employee misused internal support tools to look up users' wallet information and track private wallets for trading advantage ⏳ (see incidents). Any terminal staff with access can potentially link your account, email and every wallet you've used.
- The more features (perps, prediction markets, yield), the more it pulls you into overtrading and leverage (→ 14.5).
- Market share fell sharply in 2026: Fomo was reported to have overtaken Axiom in daily Solana terminal volume on 6 August 2026 ⏳ — leadership in this space is temporary.
- Off-Solana coverage is reported to be shallower; don't assume its filters work equally well on other chains.
- Embedded-wallet model: if the provider, Axiom's backend or your login is compromised, funds can move without your browser wallet ever being asked.

**Reported incidents & status ⏳**
- **26 February 2026:** ZachXBT published an investigation alleging that a business-development employee used internal customer-support tools to look up user details and track wallets since early 2025, with associates involved ⏳ (reported by The Block, Decrypt, DL News and others).
- Axiom said it was "shocked and disappointed", removed access to the tools in question and was investigating ⏳; reporting said ZachXBT had been retained by Axiom to look into the misconduct, and that confirming specific trades would need Axiom's internal logs ⏳.
- Separately, Lookonchain flagged suspected insiders betting on a Polymarket market about ZachXBT's next target before the report — not shown to be linked to Axiom staff ⏳.
- Status (Dec 2026): operating; still one of the largest Solana terminals, though behind Fomo on daily volume in later 2026 reports ⏳.

**Expert notes**
- Assume **any centralised terminal can see your wallets**. If you don't want your trading linked to your identity, don't log in with personal email/phone, and rotate wallets (→ 22.30).
- Compare Axiom's effective fee (after cashback/rewards) with rivals monthly; tier programmes make sticker prices misleading.
- Use X monitoring for *alerts*, not auto-buys: compromised or fake accounts posting CAs are a known rug pattern (→ 21.25).
- Migration-sell and TP/SL rules are only as good as the transaction landing at that moment; in congestion they can slip badly (→ 23.23).

**Worked example (hypothetical)**
- You track five researched wallets and two X accounts. Axiom alerts that three tracked wallets bought the same migrated token within ten minutes. You open the token, see dev holding 0%, top-10 at 22%, no obvious bundle, and liquidity of ~$60k. You buy 0.2 SOL with MEV protection on, set TP +80% (sell half) and SL −35%, and write the trade in your log (→ 22.21 confluence).

**Related:** → 5.6 Terminals · 10.15 Perps on memes · 22.30 Privacy & being tracked · 23.4 Custody · 23.20 Jito & MEV

---

## 23.13 — Other terminals & built-in trading (Padre/Terminal, Fomo, Nova, Bloom, Phantom Terminal, DexScreener, Birdeye, Jupiter)

**Level:** 🟡 Intermediate

**What it is**
- Beyond the "big four" web terminals there is a long tail of tools, plus trading built into wallets, launchpads and data sites. Many are newer and some are already the volume leaders ⏳.
- They fall into four groups: **launchpad-owned terminals** (pump.fun's Terminal, formerly Padre), **social/mobile trading apps** (Fomo, the pump.fun app), **bot-plus-extension tools** (Nova, Bloom) and **built-in trading** on wallets and data sites (Phantom, DexScreener, Birdeye, Jupiter).
- The same custody question applies to all of them: does the tool sign for you (fast, trust-heavy) or does your own wallet pop up to approve each trade (slower, you keep control)? (→ 23.3, 23.4)

**Who runs them, chains, custody & fees ⏳**
- **Padre → "Terminal" (pump.fun):** Padre was a multi-chain terminal (Solana, BNB Chain, Ethereum, Base) acquired by **pump.fun on 24 October 2025** and later rebranded as Terminal ⏳. Its PADRE token lost utility and crashed ~78–80% on the news; holders were promised compensation in PUMP tokens based on a snapshot ⏳. In **February 2026 pump.fun also bought Vyper**, another terminal, saying it would migrate Vyper into Terminal and sunset the Vyper product ⏳.
- **Fomo:** a mobile-first **social trading app** where you follow traders, see their trades in a feed and buy in a tap ⏳. Accounts use an **embedded wallet created via Privy** (email/Apple sign-in, no seed phrase), described as self-custodial with exportable keys ⏳. Its base spot fee was reported at about **0.5% per trade** with referral discounts ⏳, and Fomo says it covers Solana gas/priority fees and token rent ⏳. Reported to have overtaken Axiom in daily Solana terminal volume on **6 August 2026** and to have held ~46% share by late August ⏳.
- **pump.fun app:** pump.fun's own mobile app, reported in October 2026 to have passed Fomo in daily active traders on Solana (while Fomo still led on volume) ⏳.
- **Nova (Nova Trade, formerly Nova Light ⏳):** a Solana Telegram bot with sniping, copy trading and limit orders, plus a browser-extension/"click" mode that adds buy buttons to other sites ⏳. Reported fee ~1% per trade, no subscription ⏳. Bot-held keys.
- **Bloom:** a Telegram bot plus browser extension, rebuilt in 2025 and now multi-chain (DefiLlama lists Solana, BSC, Base, Ethereum, Robinhood Chain and others) ⏳. Reported fee ~1% ⏳. Bot-held keys. **Suffered a reported ~$950k drain in October 2026** (see incidents).
- **Phantom Terminal:** Phantom (the wallet) acquired the Solsniper terminal in **August 2025** and later released a beta web trading platform, Phantom Terminal, reportedly built with Solsniper's team ⏳. Trades are signed by your Phantom wallet, so you stay in the wallet's own security model; Phantom charges a swap fee on in-app swaps ⏳.
- **DexScreener:** primarily a charting/data site (→ 6.2). It offers ways to trade from token pages (wallet-connect/partner trading and its Moonshot app, which it was reported to have acquired in early 2025) ⏳ — check what is currently offered and who executes the swap.
- **Birdeye:** a data/charting platform that also offers in-site trading via a connected wallet ⏳; your wallet signs each swap.
- **Jupiter:** Solana's main aggregator (→ 5.4) with a "Pro"/advanced interface for token discovery and charts, limit (trigger) orders and recurring (DCA) orders, and a mobile app ⏳. You connect your own wallet and sign each swap; Jupiter's own fees on standard swaps are low or zero on many routes, with fees on some products ⏳.

**Key features ⏳**
- Terminal (pump.fun): launchpad-native data on pump.fun tokens, multi-chain trading inherited from Padre.
- Fomo: social feed, follow/copy, Apple Pay funding, gasless-feeling swaps, mobile-first UX.
- Nova/Bloom: Telegram sniping, copy trading, limit orders, extensions that inject buy buttons into DexScreener/X/other sites.
- Phantom Terminal: advanced charts and perps inside a mainstream wallet brand.
- DexScreener/Birdeye/Jupiter: research-first screens with "connect your own wallet" trading — slower but you approve each transaction.

**What they're used for**
- Fomo / pump.fun app: casual or social trading on a phone.
- Terminal (pump.fun): trading pump.fun tokens with launchpad-native data.
- Nova/Bloom: snipers and copy-traders who want Telegram speed plus browser buttons.
- Phantom / Jupiter / DexScreener / Birdeye: the **safest default for occasional traders** — you trade from a wallet you control without giving a bot signing power.

**How to use them (step by step)**
1. Decide your custody preference first: "I approve every trade" (Phantom, Jupiter, DexScreener/Birdeye connect) or "the tool signs for me" (Fomo, Terminal, Nova, Bloom).
2. For self-signed tools: use a dedicated trading wallet in Phantom/Solflare, connect to the verified site, check the swap preview (route, minimum received, fees) on every trade (→ 5.3).
3. For tool-signed apps: create the account, **export the private key immediately**, enable all security options, and fund a small balance only.
4. For browser extensions (Nova/Bloom click modes): install only from the official store listing linked by the official site; fake extensions are a major drainer vector (→ 23.24, 2.15).
5. Use a separate browser profile for trading extensions so they cannot read your other tabs or wallets (→ 2.15).
6. On social apps, treat the feed as **advertising**: people you follow may be selling to you (→ 22.22).
7. Check each tool's fee, then compare the same trade against Jupiter once a month (→ 23.22).
8. Periodically revoke/disconnect sites and remove extensions you no longer use.
9. Withdraw dormant balances — don't leave funds in a bot you've stopped using (see Bloom below).

**Why they're good**
- More choice: lower-fee options exist (Fomo's reported ~0.5% vs ~1% elsewhere ⏳; Jupiter often lower still).
- Wallet-native trading (Phantom/Jupiter) avoids handing a bot your key entirely.
- Social apps make on-chain trading accessible on a phone without seed phrases.
- Launchpad-owned terminals can integrate launchpad data more deeply than third parties.

**Why they're bad / risks / limitations**
- **Consolidation risk:** acquisitions can kill tokens (PADRE), sunset products (Vyper) or change fees and terms overnight ⏳.
- Social apps gamify trading and lower friction — data reported by Bitquery (via CryptoSlate) on ~830k Fomo Solana wallets found only ~15% in profit before fees and ~10% after, with ~32% of pre-fee winners ending behind after fees ⏳. Fees and frequency matter.
- Email/Apple-login embedded wallets mean your **email account security is now wallet security** (→ 2.14).
- Extensions can be cloned, auto-updated maliciously or overreach their permissions.
- Bot-held keys stay dangerous **after you stop using the bot** (see Bloom).
- Wallet-native trading is slower and may lose races on fresh launches — that's the trade-off for control.

**Reported incidents & status ⏳**
- **Bloom, October 2026:** about **$950k** in SOL was drained from **48 wallets belonging to nine traders** in roughly 94 seconds (Cointelegraph, 27 Oct 2026, citing Bitquery) ⏳. Bitquery said the drains were transfers signed with the victims' private keys; five drained wallets had been inactive on the bot since the first half of 2025 ⏳. Bloom attributed it to a remote-code-execution flaw in a third-party module, said no keys were compromised (which conflicts with Bitquery's reading), and **pledged full reimbursement** ⏳.
- **Padre (Oct 2025):** acquisition by pump.fun; PADRE token crash and promised PUMP compensation ⏳.
- **Vyper (Feb 2026):** acquired by pump.fun, to be sunset after migration ⏳.
- **Solsniper (Aug 2025):** acquired by Phantom; continued as a standalone app at the time ⏳.
- Status (Dec 2026): Terminal, Fomo, Nova, Bloom, Phantom Terminal, DexScreener, Birdeye and Jupiter all reported operating ⏳.

**Expert notes**
- Fomo's rise is a reminder that **distribution beats features**: a simpler app with social proof took volume from the most feature-rich terminal in months ⏳.
- For most people, the best "terminal" is a research screen (GMGN/DexScreener) plus a wallet-native swap (Jupiter/Phantom). Add a signing bot only when speed is genuinely the bottleneck.
- Dormant-wallet hygiene: every few months, list every bot/terminal you have ever funded, withdraw and export, and consider the old wallets burned.
- When a launchpad owns the terminal, ask whose interest the data serves — launchpads earn from volume, not from you avoiding bad tokens.

**Worked example (hypothetical)**
- You trade once or twice a week. You keep 1 SOL in a dedicated Phantom trading wallet, research on DexScreener/GMGN without connecting, and buy via Jupiter at a fair route. You miss the first 30 seconds of launches, but you never give a third party signing power, pay lower fees, and have nothing stranded if a bot is exploited or pauses.

**Related:** → 5.4 Aggregators · 2.4 Phantom · 2.15 Browser hygiene · 22.17 Copy-trading tools · 23.24 Malicious extensions

---

## 23.14 — Telegram bots in depth: Trojan, BONKbot, Maestro, Banana Gun, Sigma & others

**Level:** 🟡 Intermediate

**What it is**
- Telegram trading bots are chat bots that create wallets for you and trade when you paste a contract address or press inline buttons (→ 5.7, 23.2).
- The big names ⏳: **Trojan** (Solana), **BONKbot** (Solana), **Maestro** (multi-chain veteran), **Banana Gun** (ETH-born, multi-chain), **Sigma** (EVM/Base-focused, plus Solana), and others such as Nova, Bloom, GMGN's bot, Unibot, Shuriken and MevX ⏳.
- Almost all of them **hold or can use your private key on their servers** — functionally custodial even when marketed otherwise (→ 23.4).
- Several now also run web terminals, blurring the line between "bot" and "terminal" ⏳.

**Who runs them, chains, custody & fees ⏳**
- **Trojan:** Solana bot launched January 2024 by an anonymous team ⏳; it is reported to have started as Unibot's Solana product before rebranding ⏳. Launched a desktop web terminal in early 2026 (one report dates it 12 January 2026) ⏳. Fee: percentage per trade with referral discounts ⏳. **Note:** sources list different official handles (e.g. @solana_trojanbot vs @odysseus_trojanbot) ⏳ — verify the handle from the official website, never from search or DMs.
- **BONKbot:** Solana bot tied to the BONK ecosystem; reported fee ~1% per trade, part used to buy and burn BONK ⏳. Blockworks reported its revenue at ~$1.5M in Q2 2026, down ~52% from Q1, and it made up ~72% of the BONK group's Q3 2026 revenue ⏳. One project database reports a 2026 rebrand of its analytics/web layer as "Telemetry" with a web terminal — single source, unconfirmed ⏳.
- **Maestro:** one of the oldest bots (Ethereum, 2022), now covering Ethereum, BNB Chain, Base, Arbitrum, Avalanche, Solana, TRON, TON and others ⏳. Reported flat ~1% per buy/sell/snipe ⏳; has offered a premium subscription tier historically ⏳. Has a reported partnership for trading Four.meme tokens ⏳.
- **Banana Gun:** launched 2023 on Ethereum, now Ethereum, Solana, BNB Chain, Base and MegaETH (added at MegaETH mainnet launch, February 2026) ⏳. Has a **BANANA token** and says it shares a portion of platform fees with holders ⏳. Merged its functions into a unified bot in 2026 and runs a web interface ("Banana Pro") ⏳. Company press releases claimed ~$16B cumulative volume by March 2026 — company figures, unverified ⏳.
- **Sigma:** Telegram-first, historically strongest on Base/EVM, with Ethereum, BNB Chain, Avalanche, Unichain, Solana and others listed at various times ⏳. Sources disagree on whether it has a full web terminal ⏳. A September 2026 review reported a 0% platform fee on Solana spot with network costs separate, while EVM fees are a percentage ⏳ — verify in the bot.
- **Others ⏳:** Unibot (ETH-era bot with a token; router exploit 2023), Shuriken, MevX, WagieBot, Nova and Bloom (→ 23.13), and the GMGN bot (→ 23.11). Quality and longevity vary widely.

**Key features (typical across the big bots) ⏳**
- Paste-CA-to-buy, inline buy/sell buttons, presets and multiple wallets.
- Sniping: new pairs, launch blocks, pump.fun-style migrations (→ 23.17).
- Limit orders, TP/SL, trailing stops, DCA (→ 23.18).
- Copy trading of other wallets (→ 23.19).
- MEV protection / private sending, priority fee and tip controls (→ 23.20).
- Referral programmes paying a share of referees' fees — the engine behind "use my link" posts (→ 23.5).
- Security add-ons on some bots: withdrawal PINs, 2FA, transfer confirmations ⏳.

**What they're used for**
- Mobile trading: paste a CA from a group chat and buy in seconds.
- Sniping and copy trading where the bot's servers run 24/7 even when your phone is off.
- Trading on chains or launchpads where web terminals are weak (older EVM chains, TON, TRON).

**How to use one (step by step)**
1. Get the bot's exact @handle from its **official website**, then confirm it against the official X account; check the handle character by character — clones swap one letter (→ 23.24).
2. Secure Telegram first: 2FA password on, login email set, no SIM-only recovery, review active sessions (→ 2.14).
3. Start the bot; it generates a wallet. **Export the private key, store it offline, then delete the key message from the chat.**
4. Enable any extra bot security (PIN, withdrawal confirmation) ⏳.
5. Fund with a small balance from your vault via an intermediate wallet if you want privacy (→ 22.30).
6. Configure: default buy amounts, slippage, priority fee/tip, MEV protection, auto-sell defaults.
7. Do a tiny test buy and sell to confirm fees and speed.
8. For snipes or copy trades, set **hard caps**: max per trade, max per day, max open positions (→ 22.23).
9. Never click "verify", "claim" or "connect wallet" links in groups — the real bot doesn't need you to.
10. Withdraw profits frequently; when you stop using a bot, **empty every wallet** it created on every chain.

**Why they're good**
- Fastest way to trade from a phone; no browser wallet popups.
- Server-side automation (snipes, TP/SL, copy) runs while you sleep.
- Broad chain coverage, especially on EVM chains and newer networks.
- Large communities, so problems are found and discussed quickly.

**Why they're bad / risks / limitations**
- **The operator holds the key.** A backend breach, rogue insider or buggy contract can drain users — and has, repeatedly (see incidents).
- Telegram account takeover = wallet takeover unless the bot adds its own withdrawal protection.
- Impersonator bots and fake "support" are the most common way bot users lose money (→ 9.11).
- Fees (~1% per side is common ⏳) plus priority tips make frequent trading expensive.
- Auto-snipes buy bundled scams and honeypots as readily as real launches (→ 17.x).
- Tokens with fee-sharing (BANANA, BONK burn) can make you more loyal to a bot than its execution deserves.
- UK angle: no FCA authorisation, no complaints ombudsman, offshore pseudonymous operators — compensation depends on goodwill.

**Reported incidents & status ⏳**
- **Maestro & Unibot, October 2023:** router-contract exploits drained users; combined losses reported around **$1.1M** ⏳. Maestro reportedly reimbursed affected users ⏳.
- **Solareum, March 2024:** ~$520k in SOL drained from 300+ users; the bot shut down afterwards ⏳. Some victims had also used BONKbot, which **denied** any breach on its side ⏳ — an example of how hard it is to attribute drains.
- **Banana Gun, September 2024:** ~563 ETH (~$3M) taken from 11 users via a reported vulnerability in a Telegram message oracle; the team **refunded** affected users ⏳.
- **Bloom, October 2026:** ~$950k drained across 48 wallets; reimbursement pledged (→ 23.13) ⏳.
- Status (Dec 2026): Trojan, BONKbot, Maestro, Banana Gun and Sigma all reported operating ⏳; BONKbot's revenue trend was reported declining through 2026 ⏳.

**Expert notes**
- Reimbursement history is a useful signal: teams that refunded after incidents (Banana Gun, Maestro reportedly) at least had the capacity and will to do so — but don't size on that assumption.
- Bots that require a confirmation for withdrawals to new addresses blunt the most common attack (stolen Telegram session → withdraw all).
- Many "top 5 bot" articles are affiliate pages; rankings track referral payouts as much as quality.
- Run two bots at most — every extra bot is another key server that can be breached.

**Worked example (hypothetical)**
- You use Trojan on Solana and Banana Gun on Base. Each holds ≤ 0.5 SOL / 0.05 ETH. Every Sunday you sweep anything above that to your Ledger-backed vault (→ 2.7). When a news headline reports "Telegram bot drained", your worst-case loss is one week's trading float, not your savings.

**Related:** → 5.7 Telegram bots · 9.11 Telegram scams · 2.14 Account security · 23.4 Custody & past hacks · 23.24 Cloned bots

---

## 23.15 — EVM, Base, BNB (and Robinhood Chain) bots and terminals

**Level:** 🟡 Intermediate

**What it is**
- The EVM side of meme trading — Ethereum, Base, BNB Chain (BSC), Arbitrum, and newer chains such as **Robinhood Chain** (mainnet launched 1 July 2026 ⏳) and MegaETH ⏳ — uses partly different tools and has different risks from Solana.
- Main tools ⏳: **Maestro, Banana Gun, Sigma, Unibot** (Telegram), **GMGN** (very large on BNB and Robinhood Chain), **Axiom** and **Terminal (ex-Padre)** for multi-chain web trading, Photon's EVM versions, plus Bloom and others adding EVM chains.
- Launchpads differ: **Four.meme** on BNB Chain, creator-coin and app-based launches on Base, and launchpads on new chains ⏳ (→ 4.x).

**Who runs them, chains, custody & fees ⏳**
- Same custody pattern as Solana: Telegram bots and most terminals generate EVM wallets and sign for you; aggregators (1inch, Uniswap's interface, PancakeSwap) use your own wallet (→ 5.4).
- **BNB Chain:** guides in 2026 point to GMGN, Maestro, Banana Gun, Axiom and (formerly) BullX for BSC trading, plus Four.meme support in several bots ⏳. GMGN was reported in September 2026 to have more volume on BSC than Solana ⏳.
- **Base:** Sigma has long marketed itself as a Base specialist; Maestro, Banana Gun, GMGN, Bloom and Axiom also support Base ⏳. Base's own app and creator-coin meta change what "meme trading on Base" means — check the current meta (→ 3.4 Base · 7.2 Narratives & metas).
- **Robinhood Chain:** within days of launch GMGN and Axiom added support ⏳. Galaxy Research reported weekly on-chain terminal swap volume rising from ~$500M in June 2026 to ~$4B in under three months, linked to Robinhood Chain memes ⏳; Bernstein estimated ~$3.1B cumulative DEX volume in the first week, mostly memes ⏳; The Block reported volume and users fading by late July ⏳.
- Fees: EVM bots typically charge a percentage per trade (~1% common ⏳), plus **gas**, which on Ethereum mainnet can dwarf small trades.

**Key EVM differences you must understand**
- **Approvals:** EVM tokens require an `approve` before selling through a router; a bot does this for you, but approvals persist and can be abused if the router is exploited (the 2023 Maestro/Unibot incidents were router exploits) (→ 2.9).
- **Tax tokens:** many EVM meme tokens charge buy/sell taxes in the contract, sometimes adjustable by the owner up to 99% — a soft honeypot (→ 9.4, 10.8).
- **Honeypots & blacklists:** contracts can block selling or blacklist addresses; bots' "honeypot check" simulations help but are not perfect.
- **MEV:** public mempools on Ethereum invite sandwiching; bots offer private RPC/MEV-protected sending (→ 5.10, 10.6). BNB Chain and L2s have their own sequencing/MEV characteristics ⏳.
- **Nonces & stuck transactions:** an underpriced EVM transaction can block later ones until replaced or cancelled (→ 23.23, 23.27).
- **Gas economics:** on Ethereum L1 a $20 trade can cost more in gas than it can earn; L2s and BNB Chain are far cheaper ⏳.

**What they're used for**
- Trading BNB/Four.meme metas, Base metas and new-chain launches where Solana tools don't reach.
- Sniping new Uniswap/PancakeSwap pairs with honeypot/tax checks.
- Following capital rotations: when attention moves from Solana to BNB or a new chain, traders follow (→ 21.23, 7.x).

**How to use EVM tools (step by step)**
1. Pick one EVM bot or terminal that supports the chain you need; verify its handle/URL from official sources.
2. Create a **dedicated EVM trading wallet** (in the tool or in Rabby) — never trade from the address that holds your long-term ETH/BNB (→ 2.5, 2.8).
3. Export and back up the generated key; enable bot security options.
4. Fund with the chain's gas token (ETH on Base/Ethereum/Robinhood Chain ⏳, BNB on BSC) plus a small trading float; keep a gas buffer so you can always sell.
5. Set presets: buy size, slippage, gas/priority, MEV protection on, and turn on honeypot/tax checks if available.
6. Before buying, read the token's buy/sell tax and owner privileges (renounced? adjustable tax? blacklist?) on a scanner or in the bot (→ 17.x).
7. Test sell a tiny amount immediately after your first buy on any new token to confirm it is sellable at the expected tax.
8. Set TP/SL, then monitor for tax changes — owners can raise taxes after you buy.
9. Revoke approvals on routers you no longer use (→ 2.9).
10. Bridge or withdraw profits to your vault wallet; log every swap including gas for HMRC (→ 12).

**Why it's good**
- Access to metas and launches Solana-only traders miss (BNB, Base, Robinhood Chain).
- EVM bots were first to build honeypot/tax simulations because EVM scams demanded it.
- L2s and BNB Chain make small trades economical; MEV-protected sending is widely available.

**Why it's bad / risks / limitations**
- More scam surface: tax tokens, blacklists, upgradeable contracts and proxy tricks (→ 10.8).
- Router approvals create a standing risk if the bot's contract is ever exploited.
- New chains (Robinhood Chain, MegaETH) have thinner tooling, newer contracts and less-tested bots — highest risk, highest noise ⏳.
- Cross-chain trading means bridging, which adds its own hacks and delays (→ 10.15).
- Gas spikes during hype can make exits costly or slow.

**Reported incidents & status ⏳**
- **Unibot & Maestro (Oct 2023):** router exploits, ~$1.1M combined reported ⏳ — the canonical EVM bot incident.
- **Banana Gun (Sep 2024):** ~563 ETH taken via a reported Telegram message-oracle flaw; refunded ⏳.
- **Robinhood Chain (Jul 2026):** meme frenzy after launch drove record terminal volume, then faded within weeks per The Block ⏳ — a reminder that new-chain metas move fast both ways.
- Status (Dec 2026): Maestro, Banana Gun, Sigma, GMGN, Axiom, Terminal reported operating on EVM chains; BullX EVM trading paused since June 2026 ⏳.

**Expert notes**
- On EVM, **sellability is the first check**, not price: a buy that works means nothing if the contract blocks or taxes your sell (→ 20.x).
- When a new chain launches, the first few weeks are dominated by insiders, airdrop farmers and bots; let the tooling mature unless you size as lottery (→ 14.x).
- Keep one EVM wallet per chain purpose (sniping vs holding) to contain approval risk.
- Check whether your bot's "anti-MEV" means a private RPC (e.g. a Flashbots-style relay on Ethereum) or just higher gas — they're not the same (→ 23.20).

**Worked example (hypothetical)**
- A Four.meme token is trending on BNB. In Maestro you see buy tax 3%, sell tax 3%, owner not renounced. You buy 0.05 BNB worth, immediately sell 5% of it to confirm it's sellable, then set TP/SL. Two hours later the owner raises the sell tax to 25%: your bot shows the change, and you exit the rest at a loss you can live with — the reason for small size on non-renounced contracts.

**Related:** → 3.3 Ethereum · 3.4 Base · 3.5 BNB Chain · 3.12 Choosing a chain · 2.5 MetaMask & Rabby · 2.9 Approvals · 10.8 Contract red flags · 21.23 Which chain wins · 23.27 EVM execution technically

---

## 23.16 — Choosing a tool: comparison matrix & "which tool for which trader"

**Level:** 🟡 Intermediate

**What it is**
- A decision framework for choosing between terminals, Telegram bots and wallet-native trading, based on **custody, chains, speed need, fees, research depth and your trading style**.
- The matrix below is a December 2026 snapshot ⏳; re-check status and fees before acting, and expect at least one entry to be out of date within months.

**Comparison matrix ⏳ (snapshot, December 2026 — verify everything)**

| Tool | Type | Main chains ⏳ | Who signs trades | Fee model ⏳ (check current) | Standout strength | Main weakness / caution | Status ⏳ |
|---|---|---|---|---|---|---|---|
| **Photon** | Web terminal | Solana; EVM versions; BNB reported Jun 2026 (unconfirmed) | Platform-generated wallet (operator can sign) | % per buy and sell, commonly cited ~1% | Mature, fast, clean launchpad lanes | Fees for active traders; phishing clones | Operating |
| **BullX / NEO** | Web terminal + TG | Was Sol, ETH, Base, BNB, TRON | Platform-generated wallet | Was % per trade | Multi-chain in one UI (historically) | **Trading suspended since 1 Jun 2026**; wallet-only | Paused |
| **GMGN** | Data + terminal + TG bot | Sol, BNB, Base, ETH, TRON, Robinhood Chain, Monad, others | Generated wallet (or connected for some features) | % per trade, ~1% cited | Wallet analytics, smart-money tags, broadest chain list | Label gaming, copy-trade lag, many keys | Operating, expanding |
| **Axiom** | Web terminal + perps | Solana main; BNB, ETH, Base, Robinhood Chain; Hyperliquid perps | Embedded "non-custodial" wallet, platform signs on click | Tiered % + rewards; small builder fee on perps | Polished UX, X/wallet monitors, perps | Feb 2026 insider data-misuse allegations; lost volume lead | Operating |
| **Terminal (ex-Padre, pump.fun)** | Launchpad-owned terminal | Sol, BNB, ETH, Base | Platform wallet | % per trade | Deep pump.fun integration | Owned by the launchpad whose tokens you trade | Operating |
| **Fomo** | Social mobile app | Solana + others | Privy embedded wallet (exportable) | ~0.5% reported, gas covered | Easiest UX, social feed, cheapest of the big apps | Gamified; feed can be followers being farmed | Operating; Sol volume leader H2 2026 |
| **Phantom Terminal / Jupiter / DexScreener / Birdeye** | Wallet-native / built-in | Solana (+ others per product) | **You** (your wallet approves) | Low/zero to modest swap fees | Keep control of keys | Slower; may lose launch races | Operating |
| **Trojan** | TG bot + web | Solana | Bot server | % per trade, referral discounts | Popular default Sol bot | Handle confusion; bot custody | Operating |
| **BONKbot** | TG bot | Solana | Bot server | ~1%, part buys/burns BONK | Simple, long-running | Declining revenue/usage reported | Operating |
| **Maestro** | TG bot | ETH, BNB, Base, Arb, Avax, Sol, TRON, TON | Bot server | ~1% flat reported; premium tier | Widest legacy EVM coverage | 2023 router exploit history; mixed Base reviews | Operating |
| **Banana Gun** | TG bot + web (Banana Pro) | ETH, Sol, BNB, Base, MegaETH | Bot server | % per trade; fee share to BANANA holders | Strong EVM sniping; refunded 2024 exploit | Token incentives; bot custody | Operating |
| **Sigma** | TG bot (+ web companion) | Base/EVM focus; Solana | Bot server | % on EVM; 0% Sol spot reported Sep 2026 | Base specialist | Sources conflict on features | Operating |
| **Nova / Bloom** | TG bot + extension | Sol (Bloom multi-chain) | Bot server | ~1% reported | Sniping & copy, browser buttons | **Bloom ~$950k drain Oct 2026**; extension risk | Operating |

**How to use the matrix (step by step)**
1. Write down your **style**: how many trades per week, which chains, phone or desktop, and whether you snipe/copy or buy after research.
2. Decide your **custody line**: "never let a third party sign" → wallet-native tools only; "accept a small hot float" → terminals/bots allowed.
3. Filter by chain: drop tools that don't support the chain you trade *today*.
4. Filter by status: drop anything paused, recently exploited without a clear post-mortem, or newly acquired with an uncertain roadmap.
5. Compare **net fees** at your volume (sticker fee − rebates + priority/tip costs) (→ 23.5).
6. Pick **one primary and one backup** tool; learn the backup before you need it.
7. Run a one-week trial with tiny sizes; record fill prices, failed transactions and fees (→ 23.22).
8. Re-review every quarter, or immediately after any incident/acquisition news.

**Which tool for which trader ⏳**
- **Complete beginner (🟢🔵), a few trades a month:** wallet-native trading — Phantom/Solflare + Jupiter on Solana, Rabby + an aggregator on EVM. Research on DexScreener/GMGN without connecting. No bot yet (→ 23.6).
- **Casual phone trader:** a social app (Fomo) or one Telegram bot (Trojan/BONKbot on Solana), with a strict small float and Telegram 2FA. Be aware social feeds are adverts for other people's bags.
- **Active Solana launchpad trader:** one web terminal (Axiom, Photon or Terminal) + GMGN for wallet research; MEV protection on; TP/SL on every trade.
- **Researcher / wallet tracker:** GMGN (plus Bubblemaps/Arkham for cross-checks) in read-only mode; execute via a wallet-native tool.
- **Copy trader:** GMGN or a bot with copy features, tiny fixed sizes, caps and filters (→ 22.18, 22.23) — expect worse fills than the wallet you copy.
- **EVM/BNB/Base trader:** Maestro, Banana Gun or Sigma for Telegram; GMGN or Axiom on web; honeypot/tax checks on; separate wallet per chain.
- **New-chain hunter (e.g. Robinhood Chain, MegaETH):** whichever established tool adds the chain first (GMGN/Axiom/Banana Gun have been quick ⏳), with lottery-sized positions only.
- **Perps-curious trader:** Axiom's perps or Phantom Terminal *only after* reading → 10.15; consider trading on Hyperliquid directly to avoid builder fees.
- **Privacy-conscious trader:** wallet-native tools; avoid centralised terminals that link email, phone and wallets (Axiom 2026 allegations show the risk) (→ 22.30).
- **Builder:** read Part 4 (→ 23.25–23.32) — self-built execution removes third-party custody but adds your own key-management burden.

**Why this approach is good**
- Starting from custody and style, not hype, avoids choosing whichever tool an influencer's referral link points to.
- A backup tool and exported keys mean a pause (BullX) or exploit (Bloom) costs you inconvenience, not your bankroll.
- Measuring net fees and fills turns a marketing decision into a data decision.

**Why it's bad / risks / limitations**
- Any snapshot ages fast: in 2025–26 alone the volume leader changed (Axiom → Fomo), one major terminal paused (BullX) and two were acquired (Padre, Vyper) ⏳.
- Fee and feature data here come largely from third-party guides, many with affiliate incentives; official docs can differ.
- No tool removes market risk: most meme tokens go to zero whichever button you press (→ 1.x, 14.x).
- Comparing "speed" across tools is hard without your own measurements; vendor speed claims are marketing.

**Expert notes**
- The cheapest trade is the one you don't take: tool choice matters far less than trade selection and frequency.
- Prefer tools whose wallets are standard and exportable, so you can always leave.
- Weight incident *response* (post-mortem, reimbursement, fixes) as heavily as incident *history*.
- If two tools are close, choose the one that lets you approve with your own wallet.
- Keep a simple "tool register": tool, chain, wallet address, key backed up (Y/N), float limit, last sweep date.

**Worked example (hypothetical)**
- Sam trades Solana launchpad tokens ~20 times a week from a laptop and sometimes BNB. Custody line: accepts a ≤ 2 SOL float. Shortlist: Axiom (primary, Solana), GMGN (research + BNB), Jupiter via Phantom (backup/exit route). After a one-week trial, Sam logs net fees, two failed sells during congestion on the terminal, and confirms the Jupiter fallback worked. Sam keeps the setup and books a quarterly review.

**Related:** → 23.5 Fees · 23.6 Safe setup · 23.8 Landscape map · 23.22 Measuring fills · 23.32 Master bot & terminal protocol

---

## Part summary — key takeaways

- Every tool fact here is ⏳: this market changes monthly. Verify status, fees and chains in official channels reached via verified links.
- Most terminals and nearly all Telegram bots can sign trades for you — treat every such wallet as a **hot float you could lose**, export its key on day one and sweep profits often.
- **Photon:** mature Solana terminal with EVM versions; % fee per side commonly cited ~1%; main documented user risk is phishing clones.
- **BullX:** trading suspended since **1 June 2026**; wallet-only. Withdraw, export keys, and ignore "relaunch/airdrop" bait.
- **GMGN:** the strongest free wallet-analytics layer, now multi-chain and big on BNB and Robinhood Chain; use it read-only even if you trade elsewhere.
- **Axiom:** polished YC-backed Solana terminal with perps; **February 2026** ZachXBT allegations of employee misuse of user wallet data show the privacy cost of centralised terminals.
- **Fomo** (social, ~0.5% reported fee) overtook Axiom in Solana terminal volume in **August 2026**; distribution and fees beat features.
- **pump.fun bought Padre (Oct 2025, now "Terminal") and Vyper (Feb 2026); Phantom bought Solsniper (Aug 2025)** — consolidation is constant.
- **Bloom** lost ~**$950k** across 48 wallets in **October 2026**, including dormant wallets — old bot wallets stay dangerous.
- Telegram bot incident history: Maestro & Unibot (2023), Solareum (2024), Banana Gun (2024, refunded), Bloom (2026). Incidents recur; only small floats limit the damage.
- EVM trading adds approvals, tax tokens, honeypots, nonces and gas — **check sellability first**.
- Wallet-native trading (Phantom/Jupiter/aggregators) is the safest default for beginners and occasional traders.
- Choose by custody line → chain → status → net fees → style; keep one primary and one tested backup tool.
- Affiliate "best bot" lists are marketing; weight incident response and exportable keys over hype.
- UK: no FCA authorisation or FSCS cover for these tools; keep your own trade logs for HMRC.

## Quick-reference card

| Question | Answer |
|---|---|
| Safest way to trade memes? | Your own wallet + aggregator (Phantom/Jupiter, Rabby/aggregator). Research on GMGN/DexScreener without connecting. |
| Using a bot/terminal anyway? | Dedicated wallet · export key day one · 2FA/PIN on · small float · weekly sweep · empty it when you stop. |
| Finding the real tool | Official site ↔ official X ↔ independent source must all match. Never ads, DMs or "support" links. |
| Status flags (Dec 2026 ⏳) | BullX **paused** (since 1 Jun 2026) · Bloom **exploited** Oct 2026 · Axiom **insider allegations** Feb 2026 · Padre → **Terminal** (pump.fun) · Vyper **sunset** |
| Typical fees ⏳ | ~1% per side on most bots/terminals · ~0.5% reported on Fomo · plus priority fees/tips/gas |
| Solana picks ⏳ | Terminals: Axiom, Photon, Terminal, Fomo · Bots: Trojan, BONKbot, Nova, Bloom · Research: GMGN |
| EVM/BNB/Base picks ⏳ | Maestro, Banana Gun, Sigma · GMGN, Axiom · always honeypot/tax check + test sell |
| Copy trading | Tiny fixed size, caps, expect worse fills (→ 22.18–22.23) |
| Before switching tools | Withdraw, export keys, revoke approvals, record history for HMRC |
| Review cadence | Quarterly, or immediately after any incident, pause or acquisition headline |
