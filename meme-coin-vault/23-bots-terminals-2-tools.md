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
- Ownership: Axiom is reported to be **Y Combinator-backed** (a pre-seed round reported in 2025) with a US-linked founding team ⏳ — more corporate visibility than most terminals.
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
- Mobile app/PWA support ⏳.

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
