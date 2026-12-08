# 03 — Blockchains & Ecosystems

> Meme coins live on specific blockchains, and the chain shapes everything: fees, speed, launchpads, wallets,
> bots, scams and who your fellow traders are. This section tours the major meme chains (Solana, Ethereum,
> Base, BNB Chain, Tron, TON and others), then covers fees, bridging, on-ramps, choosing a chain and the
> infrastructure (RPCs, explorers) underneath. ⏳ Chain rankings and "where the action is" shift month to month — check live data.

**Contents**
3.1 Why the chain matters · 3.2 Solana · 3.3 Ethereum mainnet · 3.4 Base · 3.5 BNB Chain · 3.6 Tron · 3.7 TON ·
3.8 Other chains (Sui, Avalanche, Arbitrum, Hyperliquid, etc.) · 3.9 Gas & transaction fees ·
3.10 Bridging between chains · 3.11 Getting funds on-chain (on-ramps) · 3.12 Choosing a chain for your goals ·
3.13 RPCs & block explorers

---

## 3.1 — Why the chain matters

**Level:** 🟢 Zero

**What it is:** Every meme coin is a token on a particular blockchain. The chain determines:
- **Cost per trade** — fractions of a cent on Solana vs potentially dollars on Ethereum mainnet.
- **Speed** — sub-second (Solana) to ~12 seconds (Ethereum).
- **Tools** — wallets, launchpads, DEXs, terminals and safety checkers differ per chain.
- **Token mechanics** — e.g. EVM tokens can have transfer taxes and blacklist code (→ 4.12); Solana tokens have mint/freeze authorities (→ 4.11).
- **Trader population & culture** — Solana is retail/launchpad-heavy and very fast; Ethereum memes skew toward bigger, older wallets; BNB Chain has a large Asian, especially Chinese-speaking, community.
- **Capital pool** — how much money is "parked" on the chain ready to rotate into memes.

**What it's used for:** Picking where to trade, which wallet to use, and which risks to check.

**How to use it:**
1. On DexScreener/GeckoTerminal, note the chain icon of any token before anything else.
2. Make sure you hold that chain's native coin for fees.
3. Use chain-appropriate research tools (RugCheck for Solana; Token Sniffer/GoPlus/Honeypot.is for EVM).

**Why it's good:** Choosing the right chain lowers costs and matches your strategy (e.g. small accounts can't afford mainnet gas).

**Why it's bad / risks:** Sending assets on the wrong network can lose them; tools and scams differ per chain; "copycat" tokens of the same name exist on several chains.

**Expert notes:** Meme liquidity rotates between chains with market conditions — Ethereum dominated 2021–2023, Solana dominated 2024–2025, while Base and BNB Chain had notable bursts in 2025 ⏳. Following where *new* capital and attention flow (bridging volumes, DEX volume by chain on DefiLlama) is a meta-skill (→ 7.6).

| Chain | Typical fee per swap ⏳ | Block/slot time | Main meme launchpads ⏳ | Main wallets |
|---|---|---|---|---|
| Solana | < $0.01 base + priority fees/tips | ~0.4 s | pump.fun, LetsBonk, others | Phantom, Solflare, Backpack |
| Ethereum | cents to several $ (varies with gas) | 12 s | mostly direct deploys | MetaMask, Rabby |
| Base | usually cents or less | ~2 s | Zora, Clanker, others | Base App/Coinbase Wallet, Rabby, MetaMask |
| BNB Chain | cents | sub-second–~1 s (after 2025 upgrades) | Four.meme | Trust, MetaMask, Binance Wallet |
| Tron | varies with energy; can be $ for token transfers | 3 s | SunPump | TronLink |
| TON | cents | ~5 s | various TON launchpads | Tonkeeper, Telegram Wallet |

**Related:** → 3.12 Choosing a chain · → [7.6 Liquidity rotation](07-market-dynamics.md) · → [4.4 Launchpads overview](04-creation-launch.md)

---

## 3.2 — Solana

**Level:** 🔵 Beginner

**What it is:** Solana is a high-throughput layer-1 blockchain (mainnet beta since 2020) using Proof of Stake plus "Proof of History", a clock that orders transactions. Slots are ~400 ms and fees are tiny. Native coin: **SOL**. Tokens use the **SPL** standard (and newer Token-2022).

Since 2024 it has been the centre of meme coin trading, driven by **pump.fun** (launched January 2024), and a dense stack of tools ⏳:
- **Launchpads:** pump.fun, LetsBonk.fun (Raydium LaunchLab-based), Moonshot, Believe, others.
- **DEXs/AMMs:** PumpSwap, Raydium, Meteora, Orca; **aggregator:** Jupiter.
- **Terminals/bots:** Axiom, Photon, BullX, GMGN, Trojan, BonkBot.
- **Research:** DexScreener, Birdeye, RugCheck, Bubblemaps, Solscan.
- **Major memes:** BONK, WIF, POPCAT, Fartcoin, TRUMP, and many more.

**What it's used for:** Fast, cheap meme trading — especially launchpad tokens and sniping.

**How to use it:**
1. Install Phantom or Solflare (→ 2.4, 2.6).
2. Buy SOL on an exchange and withdraw on the **Solana network**.
3. Keep ~0.05 SOL spare for fees and token-account rent (each new token account locks ~0.002 SOL, refundable when the account is closed).
4. Trade via Jupiter, a launchpad UI or a terminal; set priority fees appropriately (→ 5.9).

**Why it's good:** Near-instant, very cheap transactions; huge meme liquidity and attention; mature tooling; tokens from launchpads have standardised supply and (usually) renounced mint authority, which removes some scam types.

**Why it's bad / risks:** The *most* saturated meme environment — thousands of new tokens daily, heavy bot/sniper/bundler activity, MEV sandwiching (→ 5.10). Congestion can cause failed transactions in hot moments. The network had several outages in 2021–2022 and one in February 2024 (none of comparable scale since, as of writing ⏳).

**Expert notes:**
- Fees = a base fee (5,000 lamports, i.e. 0.000005 SOL, per signature) + optional **priority fee** (priced per compute unit) + optional **Jito tip** for block-engine bundles. In hot launches, landing transactions is a competitive auction.
- Validator client diversity is improving (Jump's **Firedancer/Frankendancer**), and a new consensus protocol, **Alpenglow**, aimed at much faster finality, was approved by validators in 2025 ⏳ (check rollout status).
- Solana's account model means a single transaction can touch many accounts — powerful, but also why drainers can bundle hidden instructions (→ 2.10).

**Related:** → [4.5 pump.fun & bonding curves](04-creation-launch.md) · → [5.5 Major DEXs](05-buying-selling.md) · → [5.6 Trading terminals](05-buying-selling.md) · → [10.6 MEV in depth (Jito)](10-advanced-onchain.md)

---

## 3.3 — Ethereum mainnet

**Level:** 🔵 Beginner

**What it is:** Ethereum is the largest smart-contract blockchain, Proof of Stake since the Merge (September 2022), with 12-second slots. Native coin: **ETH**. Tokens are **ERC-20**. It hosts the largest older meme coins: **SHIB, PEPE**, and others such as **MOG, SPX6900, Neiro** ⏳. Trading happens mainly on **Uniswap** (v2/v3/v4) via wallets, aggregators (1inch, CoW Swap, Matcha) or bots (Maestro, Banana Gun, Sigma ⏳).

**What it's used for:** Larger-cap meme trading with deep liquidity; the "home" of DeFi; the settlement layer for L2s like Base and Arbitrum.

**How to use it:**
1. Use MetaMask or Rabby (→ 2.5).
2. Buy ETH on an exchange and withdraw on the **Ethereum (ERC-20) network**.
3. Check current gas prices (Etherscan Gas Tracker) before trading.
4. Use MEV-protected RPCs (e.g. Flashbots Protect, MEV Blocker) or aggregators with protection to avoid sandwich attacks.
5. Revoke unneeded approvals periodically (→ 2.9).

**Why it's good:** Deepest liquidity and longest track record; strongest security and decentralisation; meme coins here have historically reached the biggest valuations among ERC-20s.

**Why it's bad / risks:** Fees can spike during congestion, making small trades uneconomic. EVM contracts can hide malicious logic (taxes, blacklists, honeypots — → 9.4, 9.13). Approvals/Permit signatures add drainer risk. Public mempool exposes trades to MEV bots.

**Expert notes:** Base-layer fees fell sharply after the Dencun upgrade (March 2024) moved L2 data to cheaper "blobs", and gas prices on mainnet stayed low for much of 2025 as activity moved to L2s and the gas limit was raised ⏳. The Pectra upgrade (May 2025) added EIP-7702 smart-account features; the Fusaka upgrade (December 2025) expanded data capacity ⏳. For meme contracts, read the verified source on Etherscan: look for owner-only functions, adjustable fees, `blacklist`, `maxTx`, and whether ownership is renounced.

**Related:** → 3.9 Gas · → [5.10 MEV & sandwich attacks](05-buying-selling.md) · → [6.5 Contract safety checkers](06-research-analysis.md) · → [13.2 Shiba Inu](13-case-studies.md) · → [13.3 PEPE](13-case-studies.md)

---

## 3.4 — Base

**Level:** 🔵 Beginner

**What it is:** Base is an Ethereum **layer-2 (L2)** — a "rollup" that batches transactions and posts data to Ethereum — built by Coinbase on Optimism's OP Stack and opened to the public in August 2023. It uses **ETH** for gas. Fees are usually cents or less. Meme and social ecosystem ⏳:
- **Memes:** BRETT, TOSHI, DEGEN and many others.
- **Social/creator coins:** **Zora** (every post can become a "content coin"), **Clanker** (token deployment via Farcaster bot), and the Coinbase **Base App** integrating social and trading.
- **AI agents:** Virtuals Protocol (VIRTUAL) and agent tokens.
- **DEXs:** Aerodrome, Uniswap; aggregators and bots.

**What it's used for:** Cheap EVM meme trading with direct Coinbase on-ramping; social/creator coin experiments.

**How to use it:**
1. Use Coinbase Wallet/Base App, Rabby or MetaMask (add Base network).
2. Withdraw ETH or USDC from Coinbase directly on **Base** (often cheap/fast), or bridge from Ethereum via the official bridge or a third-party bridge (→ 3.10).
3. Trade via Uniswap/Aerodrome, an aggregator or a Base-supporting terminal.
4. Run EVM safety checks (honeypot, tax, owner functions).

**Why it's good:** Very low fees with Ethereum security inheritance; seamless Coinbase fiat access for US and other users; strong brand and developer activity.

**Why it's bad / risks:** Base's **sequencer** (the node ordering transactions) is run by Coinbase — a centralisation point; outages or censorship are possible in principle. Withdrawals via the official bridge back to Ethereum take ~7 days (fault-proof window); third-party bridges are faster but add risk. EVM token scams (taxes, honeypots) apply. Creator-coin platforms produce enormous numbers of low-quality tokens.

**Expert notes:** Coinbase's exchange listings and "Base" branding can be a catalyst for Base tokens, which creates insider-speculation dynamics around rumoured listings. Coinbase publicly discussed exploring a Base network token in 2025 ⏳ — treat any "official Base token" claims as phishing until verified on base.org/Coinbase's official channels.

**Related:** → 3.3 Ethereum · → 3.10 Bridging · → [4.7 Other launchpads (Zora, Clanker)](04-creation-launch.md) · → [5.5 Major DEXs (Aerodrome)](05-buying-selling.md)

---

## 3.5 — BNB Chain

**Level:** 🔵 Beginner

**What it is:** BNB Chain (formerly Binance Smart Chain, BSC) is an EVM-compatible chain closely associated with Binance. Native coin: **BNB**. Tokens are **BEP-20** (functionally ERC-20). It uses a small validator set (Proof of Staked Authority), which enables fast, cheap transactions; block times were shortened substantially by upgrades in 2025 ⏳.

Meme ecosystem ⏳:
- **Launchpad:** **Four.meme** (bonding-curve launches similar to pump.fun).
- **DEX:** PancakeSwap.
- **Wallets:** Trust Wallet, Binance Wallet (inside the Binance app), MetaMask.
- Binance's **Alpha** listing section and posts by Binance-linked figures (including CZ) have repeatedly moved BNB memes. In October 2025 a wave of Chinese-language meme tokens briefly made BNB Chain a leading meme chain.

**What it's used for:** Cheap EVM meme trading; tapping Binance's huge user base and Asian communities.

**How to use it:**
1. Use Trust Wallet, Binance Wallet or MetaMask with BNB Chain added.
2. Withdraw BNB from an exchange on the **BNB Smart Chain (BEP-20)** network.
3. Trade on PancakeSwap or Four.meme; check contracts with GoPlus/Token Sniffer/Honeypot.is.

**Why it's good:** Low fees, fast blocks, large liquidity and user base, direct ties to the largest exchange by volume.

**Why it's bad / risks:** Historically home to many tax tokens, honeypots and rugs (SafeMoon era, → 13.13). Validator set is relatively centralised. Heavy dependence on Binance-related signals creates insider and front-running dynamics. Language barrier: much of the narrative happens in Chinese-language communities, so Western traders often arrive late.

**Expert notes:** Watch for contract features common on BSC-era tokens: adjustable buy/sell taxes, anti-bot limits that the owner can tighten into a honeypot, and proxy (upgradeable) contracts. "Binance listing" rumours are a classic pump-and-dump catalyst — verify on Binance's official announcements page.

**Related:** → [4.7 Other launchpads (Four.meme)](04-creation-launch.md) · → [9.4 Honeypots](09-scams-risks.md) · → [7.10 CEX listings & their effect](07-market-dynamics.md)

---

## 3.6 — Tron

**Level:** 🟡 Intermediate

**What it is:** Tron is a layer-1 founded by Justin Sun, using Delegated Proof of Stake with 27 elected "Super Representatives" and 3-second blocks. Native coin: **TRX**; tokens are **TRC-20**. Tron is best known as the dominant network for **USDT (Tether)** transfers, especially in emerging markets. Its meme scene centres on **SunPump** (a pump.fun-style launchpad launched in August 2024) and **SunSwap**, with tokens like SUNDOG ⏳.

**What it's used for:** Cheap stablecoin transfers and occasional meme cycles, often amplified by Justin Sun's own promotion.

**How to use it:**
1. Install **TronLink** (or a multichain wallet supporting Tron).
2. Acquire TRX for fees.
3. Understand **Energy and Bandwidth**: Tron charges in resources. You can stake (freeze) TRX to obtain Energy/Bandwidth, or rent energy; otherwise TRX is burned to pay. Token transfers and swaps consume Energy and can cost noticeably more TRX than expected if you have none ⏳.
4. Trade via SunPump/SunSwap; verify contracts on Tronscan.

**Why it's good:** Ubiquitous USDT liquidity; low fees when resources are managed; occasional strong meme rallies.

**Why it's bad / risks:** Ecosystem is heavily centralised around one figure and a small set of platforms; meme activity has been bursty rather than sustained; fewer independent research tools than Solana/EVM. Tron USDT is widely used in scams (including address poisoning, → 2.12), and Tether has frozen many Tron addresses tied to crime.

**Expert notes:** If you only need to move USDT, Tron can be cheap — but check energy rental costs vs alternatives (Solana, Base, TON USDT). For memes, treat Tron metas as short, promoter-driven bursts; liquidity can disappear quickly once attention moves.

**Related:** → 3.9 Gas & fees · → [2.12 Address poisoning](02-wallets-security.md) · → [7.2 Narratives & metas](07-market-dynamics.md)

---

## 3.7 — TON

**Level:** 🟡 Intermediate

**What it is:** **The Open Network (TON)** is a layer-1 originally designed by Telegram's founders; Telegram abandoned it in 2020 after an SEC lawsuit, and an independent community continued it. It's deeply integrated with **Telegram**: TON is the blockchain for Telegram **Mini Apps**, and Telegram announced in early 2025 that TON would be the exclusive blockchain for its Mini App ecosystem ⏳. Native coin: **TON (Toncoin)**; tokens are **Jettons**.

The 2024 "tap-to-earn" wave (**Notcoin**, **Hamster Kombat**, **DOGS**) brought millions of Telegram users on-chain; TON meme trading uses DEXs such as **STON.fi** and **DeDust** and various Telegram-native launchpads and bots ⏳.

**What it's used for:** Telegram-native memes and mini-app tokens; reaching Telegram's very large user base.

**How to use it:**
1. Use **Tonkeeper**, **MyTonWallet**, or Telegram's built-in **Wallet** (note: the in-Telegram Wallet has a custodial part and a self-custodial "TON Space" — know which you're using ⏳).
2. Buy TON on an exchange and withdraw on the **TON network** — exchange deposits often need a **memo/comment**; forgetting it can lose funds.
3. Trade on STON.fi/DeDust or via a Telegram bot; check token holders on Tonviewer/Tonscan.

**Why it's good:** Unique distribution via Telegram; low fees; strong mobile/mainstream reach.

**Why it's bad / risks:** Telegram is the epicentre of crypto scams — fake bots, fake mini-apps, fake "airdrop" channels (→ 9.11). Tap-to-earn tokens often saw heavy selling after airdrops. TON's architecture (asynchronous, sharded; bounceable vs non-bounceable addresses) confuses newcomers. Price has been sensitive to Telegram-related news (e.g. CEO Pavel Durov's detention in France in August 2024).

**Expert notes:** TON transactions are **asynchronous** — a swap is a chain of messages across contracts that completes over several blocks, so "sent" isn't the same as "done"; check the full trace on Tonviewer. Jetton wallets are separate contracts per holder, which affects how you read holder data.

**Related:** → [2.6 Other wallets](02-wallets-security.md) · → [9.11 Telegram & Discord scams](09-scams-risks.md) · → [11.4 Telegram](11-community-marketing.md)

---

## 3.8 — Other chains (Sui, Avalanche, Arbitrum, Hyperliquid, etc.)

**Level:** 🟡 Intermediate

**What it is:** Meme activity exists on many other networks — usually smaller and more cyclical ⏳:
- **Sui** — Move-language L1 with fast finality; meme tokens trade on DEXs like Cetus and Turbos. In May 2025 the Cetus DEX was exploited for roughly $200M+, and Sui validators froze part of the stolen funds — a reminder that "decentralised" chains can coordinate interventions.
- **Avalanche (C-Chain)** — EVM L1; memes like COQ had runs in 2023–2024; DEXs include Trader Joe/LFJ.
- **Arbitrum** — the largest Ethereum L2 by DeFi activity; fewer major memes, more DeFi.
- **Hyperliquid** — an L1 built around a high-performance order-book perps exchange (HyperCore) plus an EVM layer (HyperEVM). Spot tokens (e.g. PURR) and **perpetual futures on meme coins** trade there. In March 2025 the JELLY incident (a manipulation attempt on a thin meme perp, after which validators delisted it and settled positions) raised governance and centralisation questions.
- **Bitcoin** — Ordinals/BRC-20 (ORDI) and **Runes** (e.g. DOG•GO•TO•THE•MOON) brought memes to Bitcoin in 2023–2024; slower and fee-heavy.
- **Others:** Polygon, Cardano (SNEK), Abstract, Monad, Blast, XRP Ledger — check current activity on DefiLlama/DexScreener.

**What it's used for:** Finding less crowded markets, chain-specific narratives ("this chain's flagship meme"), or perps exposure to memes.

**How to use it:**
1. Use the chain's recommended wallet and explorer.
2. Check DEX liquidity and daily volume — many smaller chains have shallow pools.
3. Bridge only the amount you need (→ 3.10).
4. Expect fewer safety tools; do more manual contract/holder checks.

**Why it's good:** Less competition from bots; "chain flagship meme" narratives when a chain grows; perps allow shorting or hedging.

**Why it's bad / risks:** Thin liquidity, fewer tools, bridge risk, and memes whose fate depends on the chain's own hype cycle. Perps add leverage and liquidation risk.

**Expert notes:** New chain launches often trigger a predictable "first meme on X" race — early, insider-heavy and short-lived. Meme perps on Hyperliquid, Binance and others now let large players short memes, changing dynamics: a meme can be dumped via perps without on-chain selling (→ 10.15).

**Related:** → [10.15 Cross-chain & perps on meme coins](10-advanced-onchain.md) · → 3.10 Bridging · → [7.6 Liquidity rotation](07-market-dynamics.md)

---

## 3.9 — Gas & transaction fees

**Level:** 🔵 Beginner

**What it is:** Every on-chain action pays a fee in the native coin to validators. The fees you'll meet trading memes:
- **Network fee / gas** — the chain's base cost.
- **Priority fee / tip** — extra paid to get included faster (Solana priority fees, Jito tips; Ethereum priority fee).
- **DEX/LP fee** — a % of each swap paid to liquidity providers (often 0.25–1%, varies by pool) ⏳.
- **Platform fee** — launchpads, terminals, Telegram bots and wallet in-app swaps typically charge roughly 0.5–1%+ per trade ⏳.
- **Rent/storage deposits** — e.g. Solana token-account rent (~0.002 SOL, refundable).

**On Ethereum-style chains:** fee = gas used × (base fee + priority fee). The base fee (EIP-1559) is burned; a simple ETH transfer uses 21,000 gas, a token swap often 100,000–300,000+. L2 fees (Base, Arbitrum) include a share of the cost of posting data to Ethereum.
**On Solana:** 0.000005 SOL base per signature + priority fee (micro-lamports per compute unit) + optional Jito tip.
**On Tron:** Energy/Bandwidth resources or burned TRX (→ 3.6).

**What it's used for:** Fees determine your break-even. A strategy that makes 3% per trade but pays 4% in combined fees loses money.

**How to use it:**
1. Before trading, estimate *round-trip* costs: buy + sell network fees, priority fees, DEX fee and platform fees.
2. On Ethereum, check gas (Etherscan Gas Tracker) and avoid trading small sizes when gas is high.
3. On Solana, set sensible priority fees — high during launches, low otherwise. Many terminals have presets.
4. Track fees in your journal (→ 8.16).

**Why it's good:** Understanding fees stops you bleeding money invisibly; priority fees let you land trades when it matters.

**Why it's bad / risks:** Overpaying priority fees/tips can cost more than the trade's profit; failed transactions on Solana still pay the base fee (and possibly priority fee); on EVM, failed transactions still consume gas.

**Expert notes:** For small accounts, platform fees usually dominate network fees. A 1% bot fee on both buy and sell is 2% per round trip before slippage — over 200 trades that's a massive drag. Experienced traders compare total execution cost across terminals and use direct DEX/aggregator routes for larger or slower trades.

**Related:** → [5.9 Priority fees & tips](05-buying-selling.md) · → [5.14 Failed transactions](05-buying-selling.md) · → [8.15 Expected value math](08-trading-strategies.md)

---

## 3.10 — Bridging between chains

**Level:** 🟡 Intermediate

**What it is:** A **bridge** moves value between blockchains. Main designs:
- **Lock-and-mint** — lock assets on chain A, mint a **wrapped** IOU on chain B (e.g. Wormhole's Portal). The wrapped token is only as good as the bridge.
- **Burn-and-mint (native)** — the issuer burns on A and mints on B (e.g. Circle's CCTP for USDC).
- **Liquidity networks / intents** — a solver or relayer gives you funds on chain B from their own inventory and is repaid on chain A (Across, Relay, Mayan, deBridge).
- **Aggregators** — compare routes across bridges (Jumper/LI.FI, Bungee, Rango).
- **CEX as a bridge** — deposit on one chain, withdraw on another. Often simplest for beginners.

**What it's used for:** Moving capital to where meme activity is (e.g. ETH → Solana or Base), or taking profits back to a chain with a good off-ramp.

**How to use it:**
1. Prefer bridging **native assets or USDC** rather than exotic wrapped tokens.
2. Use a reputable bridge or aggregator from a bookmarked URL.
3. Send a small test first; confirm arrival on the destination explorer.
4. Make sure you have destination-chain gas (some bridges offer a "gas refuel" option).
5. Double-check the destination address format (Solana vs EVM addresses differ).

**Why it's good:** Lets you follow liquidity rotations quickly; intent-based bridges can settle in seconds.

**Why it's bad / risks:** Bridges have suffered some of crypto's largest hacks: **Ronin** (~$625M, March 2022), **Wormhole** (~$320M, February 2022), **Nomad** (~$190M, August 2022), and the **Multichain** collapse (2023). Fake bridge sites are common phishing targets. Wrapped tokens can depeg if the bridge fails. Funds can get "stuck" with unfamiliar routes.

**Expert notes:** When a meme is "on multiple chains", check whether the other-chain versions are official bridged tokens or unrelated copies — the price and liquidity can differ massively. Bridging large sums is a public signal analysts watch; whales moving size onto a chain can foreshadow a meme rotation. For big amounts, split transfers and prefer issuer-native routes (CCTP for USDC).

**Related:** → 3.11 On-ramps · → [7.6 Liquidity rotation](07-market-dynamics.md) · → [2.11 Phishing & fake sites](02-wallets-security.md) · → [10.15 Cross-chain & perps](10-advanced-onchain.md)

---

## 3.11 — Getting funds on-chain (on-ramps)

**Level:** 🟢 Zero

**What it is:** An **on-ramp** converts fiat money (GBP, USD, EUR) into crypto. Options:
- **Centralised exchanges (CEXs)** — Coinbase, Kraken, Binance, Bybit, OKX, Bitstamp, etc. ⏳ availability varies by country. Bank transfer deposits are usually cheapest.
- **In-wallet card purchases** — Phantom, MetaMask and others integrate providers like MoonPay, Transak, Ramp, Coinbase Onramp ⏳. Convenient but usually more expensive (often a few % in fees and spreads).
- **Peer-to-peer (P2P)** marketplaces — higher fraud risk.
- **Crypto ATMs** — high fees and a known hotspot for scam victims being coached to deposit cash.

**What it's used for:** Getting SOL, ETH, BNB or USDC into your self-custodial wallet so you can trade on-chain.

**How to use it:**
1. Open an account at a reputable, locally regulated exchange; complete identity verification (KYC).
2. Enable strong 2FA and withdrawal whitelisting (→ 2.14).
3. Deposit fiat by bank transfer.
4. Buy the native coin of your target chain (e.g. SOL).
5. Withdraw to your wallet, selecting the **correct network** (e.g. "Solana", not "BEP-20"). Send a small test first.
6. Record the purchase for tax (→ 12.5).

**Why it's good:** Regulated exchanges give consumer protections, fiat rails and a route back out (off-ramp, → 5.15).

**Why it's bad / risks:** Exchange counterparty risk; banks sometimes block or flag crypto transfers; card purchases are expensive; withdrawals may be delayed for compliance checks. Wrong-network withdrawals can lose funds.

**Expert notes ⏳:**
- **UK:** crypto firms must be FCA-registered for AML; the FCA's financial-promotion rules (since October 2023) require things like a 24-hour cooling-off period and appropriateness checks for first-time customers. A full UK crypto regulatory regime was being finalised in 2025–2026.
- **EU:** under **MiCA**, crypto-asset service providers need authorisation; transitional periods in some member states run to mid-2026.
- **US:** state-level licensing means some exchanges/features aren't available in every state.
- The **Travel Rule** means exchanges may ask who owns the wallet you're withdrawing to.

**Related:** → [5.2 Buying meme coins on a CEX](05-buying-selling.md) · → [5.15 Cashing out to fiat](05-buying-selling.md) · → [12.9 KYC/AML](12-tax-legal.md) · → 3.10 Bridging

---

## 3.12 — Choosing a chain for your goals

**Level:** 🔵 Beginner

**What it is:** A decision framework matching your goals, budget and skills to a chain.

| Your goal | Likely best fit ⏳ | Why |
|---|---|---|
| Learn with small amounts | Solana or Base | Fees are tiny, tooling is beginner-friendly |
| Trade new launches / high activity | Solana (and whichever chain is currently hot) | Most launchpads, volume and tools |
| Hold larger established memes | Ethereum (PEPE, SHIB) or CEX-listed memes | Deep liquidity, longer track record |
| Social/creator coins | Base (Zora, Clanker) | Integrated with social apps |
| Binance-ecosystem plays | BNB Chain | Four.meme, Binance user base |
| Telegram-native communities | TON | Mini Apps, Telegram distribution |
| Shorting/hedging memes | Perp venues (Hyperliquid, CEX perps) | Derivatives — advanced, leveraged |

**What it's used for:** Avoiding the beginner mistake of spreading across five chains with five wallets and learning none properly.

**How to use it:**
1. Start with **one** chain. For most beginners in 2024–2026 that has been Solana ⏳.
2. Master its wallet, explorer, DEX/aggregator and safety checker.
3. Only expand when you have a reason (a specific opportunity, a strategy needing another chain).
4. Re-evaluate quarterly using DEX volume by chain (DefiLlama, DexScreener).

**Why it's good:** Focus builds expertise faster and reduces operational mistakes.

**Why it's bad / risks:** Being chain-maxi can make you miss rotations; chasing every hot chain means bridging costs, new scams to learn and fragmented records.

**Expert notes:** Each chain has a different "edge profile": Solana rewards speed and tooling; Ethereum rewards capital and patience (fewer but larger plays); BNB Chain rewards language and community access; Base rewards social-graph insight. Pick the one where *your* skills give an edge, not just where volume is highest.

**Related:** → 3.1 Why the chain matters · → [8.1 Defining your edge](08-trading-strategies.md) · → [7.6 Liquidity rotation](07-market-dynamics.md)

---

## 3.13 — RPCs & block explorers

**Level:** 🟡 Intermediate

**What it is:**
- An **RPC (Remote Procedure Call) endpoint** is the server your wallet or app talks to in order to read the blockchain and submit transactions. Wallets come with default RPCs; public endpoints are rate-limited. Providers include **Helius, Triton, QuickNode, Alchemy, Infura, Chainstack, Ankr** ⏳. MEV-protecting RPCs on Ethereum include **Flashbots Protect** and **MEV Blocker**.
- A **block explorer** is a website showing every transaction, wallet and token on a chain:
  - Solana: **Solscan**, Solana Explorer (explorer.solana.com), SolanaFM ⏳
  - Ethereum/EVM: **Etherscan**, **Basescan**, **BscScan**, Arbiscan, Snowtrace/Avascan
  - Tron: **Tronscan** · TON: **Tonviewer**, Tonscan · Sui: Suiscan, SuiVision · Hyperliquid: Hypurrscan ⏳

**What it's used for:** Explorers let you verify transactions, check a token's contract, holders, deployer history and liquidity — the backbone of research (→ Section 06). Better RPCs help transactions land faster and give more reliable data, which matters for terminals and bots.

**How to use it:**
1. Paste a transaction hash/signature into the explorer to confirm success or see why it failed.
2. Paste a token's contract address to view supply, holders, mint/freeze authority (Solana) or verified source code (EVM).
3. Check a dev's wallet: funding source, previous tokens created, sells.
4. On EVM, use the explorer's "Read/Write Contract" tabs to inspect owner and fee settings (read only — don't "write" unless you know exactly what you're doing).
5. If your wallet shows stale balances or transactions fail repeatedly, try a reputable custom RPC.

**Why it's good:** Explorers are the source of truth — screenshots, PnL cards and Telegram claims can be faked; the chain can't.

**Why it's bad / risks:** Explorers display spam tokens, fake transfers and poisoned addresses (→ 2.12). Token "names" and logos on explorers can be misleading. Malicious or compromised RPCs can feed false data or log your IP/wallet activity. Fake explorer sites exist.

**Expert notes:** Professional bots run **dedicated or staked RPC connections** (on Solana, stake-weighted QoS gives priority to connections from staked validators) and send via Jito bundles to land in contested blocks. Explorers' "labels" (e.g. "Binance Hot Wallet") come from the explorer team and community — useful but not infallible. For large-scale analysis, move from explorers to Dune, Flipside or provider APIs (→ 10.9, 10.10).

**Related:** → [6.4 Block explorers](06-research-analysis.md) · → [10.1 Reading raw transactions](10-advanced-onchain.md) · → [10.12 RPC nodes & infrastructure](10-advanced-onchain.md) · → [5.14 Failed transactions](05-buying-selling.md)

---

## Section summary — key takeaways

- The chain determines fees, speed, tools, token risks and who you're trading against — check it first for every token.
- **Solana** has been the meme capital since 2024 (pump.fun, terminals, ultra-low fees) but is the most saturated and bot-heavy.
- **Ethereum** hosts the largest older memes with deep liquidity, but higher fees, MEV and EVM contract risks.
- **Base** offers cheap EVM trading with Coinbase on-ramps and social/creator coins; its sequencer is centralised.
- **BNB Chain** is driven by Binance's ecosystem and Asian communities; watch for tax/honeypot contracts.
- **Tron** and **TON** have bursty, promoter- or Telegram-driven meme cycles; learn their resource/memo quirks.
- Count **all** fees (network, priority, DEX, platform) — for small accounts, platform fees usually dominate.
- Bridges are a top hack target: bridge only what you need, prefer native/USDC routes, and test first.
- Use regulated on-ramps, withdraw on the **correct network**, and keep records for tax.
- Master one chain before adding others; explorers are your source of truth.
- ⏳ Everything about "which chain is hot" changes — verify with live data.
