# 05 — Buying, Selling & Execution

> **Overview:** Picking a coin is half the game; *executing* — getting in and out at a fair price without being front-run,
> overcharged or scammed — is the other half. This section covers where meme coins trade (CEXs vs DEXs), the tools traders use
> (aggregators, terminals, Telegram bots), the mechanics that silently cost money (slippage, fees, MEV, price impact), and how to
> sell and cash out properly.
>
> **Not financial advice.** ⏳ = time-sensitive (fees, features, which tools are popular) — verify before relying on it.

**Contents**
5.1 CEX vs DEX · 5.2 Buying meme coins on a CEX · 5.3 How a DEX swap works · 5.4 DEX aggregators · 5.5 Major DEXs ·
5.6 Trading terminals · 5.7 Telegram trading bots · 5.8 Slippage · 5.9 Priority fees & tips ·
5.10 MEV, sandwich attacks & protection · 5.11 Price impact & thin liquidity · 5.12 Limit orders, DCA & automated orders ·
5.13 How to sell properly · 5.14 Failed transactions & troubleshooting · 5.15 Cashing out to fiat

---

## 5.1 — CEX vs DEX

**Level:** 🟢 Zero

**What it is:**
- **CEX (centralised exchange)** — a company (Coinbase, Kraken, Binance, OKX, Bybit) that holds your funds and matches buy and sell orders on an **order book**. You log in with an account and usually must pass **KYC** (identity checks).
- **DEX (decentralised exchange)** — smart contracts on a blockchain (Raydium, PumpSwap, Uniswap) where you trade directly from your own wallet against a **liquidity pool**. No account, no KYC, no one holds your funds.

**What it's used for:** CEXs are for large, established memes (DOGE, SHIB, PEPE, BONK, WIF etc.) and for moving between crypto and fiat. DEXs are where almost every new meme coin is born and trades — usually for days, weeks, or forever, before (if ever) a CEX lists it.

**How to use it:**
1. Beginners: start on a reputable, regulated CEX in your country to buy majors and learn the basics.
2. To trade new tokens: get a self-custody wallet (→ 2.4), fund it, and use a DEX/aggregator.
3. Use a CEX as your fiat on/off-ramp (→ 3.11, 5.15).

**Why it's good:** CEX — familiar UI, deep order books, customer support, fiat rails. DEX — access to everything immediately, you keep custody, open 24/7.

**Why it's bad / risks:** CEX — counterparty risk (FTX collapsed in 2022 with customer funds), account freezes, limited token selection, and listings often come *after* the big move. DEX — no safety net: wrong clicks, scams, honeypots and MEV are your problem; no one can reverse a transaction.

**Expert notes:** The "CEX listing pump" (→ 7.10) is often a sell-the-news event. Several CEXs now embed on-chain DEX trading inside their apps or wallets (e.g. Coinbase, Binance Wallet, OKX Wallet), blurring the line ⏳ — check whether you're actually custodial in each mode.

**Related:** → 2.1 Custodial vs self-custodial · → 5.2 Buying on a CEX · → 5.3 DEX swaps · → 7.10 CEX listings · → 9.14 Platform risk

---

## 5.2 — Buying meme coins on a CEX

**Level:** 🟢 Zero

**What it is:** Purchasing a listed meme coin through an exchange account using fiat or crypto, via a simple "Buy" button or the exchange's spot order book.

**What it's used for:** The easiest, lowest-scam-risk way to get exposure to established memes, and the usual route for people who don't want to manage wallets.

**How to use it:**
1. Choose an exchange that is **legally available in your country** (e.g. in the UK, FCA-registered firms; in the US, availability differs by state) ⏳.
2. Create an account, complete KYC, enable **app-based 2FA** (not SMS — → 2.14).
3. Deposit fiat (bank transfer is usually cheapest; card is fastest but pricier).
4. Prefer the **advanced/spot trading** screen over "simple buy" — simple buy often has a wide spread and higher fees ⏳.
5. Place a **limit order** at your chosen price, or a market order for small sizes.
6. Decide whether to keep coins on the exchange or withdraw to your own wallet (check the correct network!).

**Why it's good:** No contract-level scam risk (the exchange vets listings), deep liquidity on big pairs, easy cash-out and tax reports.

**Why it's bad / risks:** Only larger, older coins are listed — you'll miss early stages (which is also where most losses happen). "Not your keys, not your coins": exchange hacks, insolvencies and freezes happen. Some memes on offshore exchanges have thin books and can be manipulated. Perpetual futures ("perps") on memes are offered on many CEXs — leverage magnifies losses and liquidations are brutal (→ 10.15).

**Expert notes:** The same token can have different liquidity on different exchanges; check order book depth before large orders. Withdrawal network matters (e.g. PEPE as ERC-20 on Ethereum vs a bridged version elsewhere) — sending on an unsupported network can lose funds. Fee tiers, spreads and listings change constantly ⏳.

**Related:** → 5.1 CEX vs DEX · → 3.11 On-ramps · → 2.14 2FA · → 5.15 Cashing out · → 12.9 KYC/AML

---

## 5.3 — How a DEX swap works

**Level:** 🔵 Beginner

**What it is:** A **swap** is a single blockchain transaction that sends one token into a liquidity pool and takes another out, at a price set by the pool's formula. You sign it with your wallet; the network executes it atomically (all or nothing).

**What it's used for:** Buying and selling any on-chain token — the core action of meme coin trading.

**How to use it (example: buying a Solana meme):**
1. Copy the token's **contract/mint address** from a trusted source (DexScreener link from the official X, not a random reply). Tickers are not unique — many fakes share the same ticker.
2. Open a DEX/aggregator (e.g. Jupiter) and connect your wallet.
3. Choose SOL → paste the mint address as the output token. Verify name, address and liquidity.
4. Enter amount. Review **expected output, minimum received, price impact, slippage and fees**.
5. Click Swap → wallet shows a confirmation/simulation → approve.
6. Check the transaction on Solscan; the token appears in your wallet.

On EVM chains, selling a token typically needs an **approval** transaction first (allowing the router to spend your token) — or a signed "permit" (→ 2.9).

**Why it's good:** Instant, permissionless, transparent: you can see the pool, the route and the result on-chain.

**Why it's bad / risks:** Mistyped/fake contract addresses, malicious approvals, slippage abuse, sandwich attacks (→ 5.10), and honeypots you can buy but not sell (→ 9.4). Transactions are irreversible.

**Expert notes:** Your quote is an *estimate*; the actual fill depends on the pool state when your transaction lands. The "minimum received" (derived from slippage) is the real guarantee. On Solana you also pay a one-off refundable **rent** deposit (~0.002 SOL) the first time you hold a given token, recoverable by closing the empty token account later ⏳.

**Related:** → 4.9 Liquidity pools · → 5.4 Aggregators · → 5.8 Slippage · → 2.9 Approvals · → 10.1 Reading raw transactions

---

## 5.4 — DEX aggregators (Jupiter, 1inch, etc.)

**Level:** 🔵 Beginner

**What it is:** An **aggregator** searches many DEXs and pools at once and routes your trade through the best path — sometimes splitting it across several pools — to get the most output.
- **Solana:** Jupiter (dominant; also offers limit orders, DCA, perps, and its "Ultra" mode), plus routers built into terminals and wallets (e.g. Phantom's swapper) ⏳.
- **EVM:** 1inch, Matcha (0x), ParaSwap/Velora, CoW Swap, KyberSwap, Uniswap's own routing, OKX DEX aggregator ⏳.

**What it's used for:** Getting better prices than any single DEX, especially for tokens with liquidity spread across multiple pools.

**How to use it:**
1. Go to the official URL (bookmark it — fake aggregator sites are common phishing → 2.11).
2. Paste the contract address, enter amount, review the **route** shown.
3. Compare the quote with the native DEX for large trades.
4. Turn on MEV protection where offered (→ 5.10).
5. Confirm in wallet; check the wallet's simulation matches the expected result.

**Why it's good:** Better execution, fewer failed trades, one interface for all pools, extra features (limit orders, DCA, gasless/intent-based swaps on some EVM aggregators).

**Why it's bad / risks:** Aggregators may add a platform fee ⏳; multi-hop routes cost more compute/gas and can fail more often on volatile tokens. Very new tokens (still on a bonding curve, or minutes after migration) may not be indexed yet. Phishing clones are a major drainer vector.

**Expert notes:** Intent-based systems (CoW Swap, 1inch Fusion, UniswapX) let professional "solvers" fill your order, which can protect against MEV and offer gasless trades. On Solana, Jupiter's routing quality depends on its indexer recognising the pool — for brand-new launches, terminals hitting pump.fun/PumpSwap directly are often faster.

**Related:** → 5.3 DEX swaps · → 5.5 Major DEXs · → 5.10 MEV · → 5.12 Limit orders & DCA

---

## 5.5 — Major DEXs (Raydium, Orca, Meteora, PumpSwap, Uniswap, Aerodrome, PancakeSwap)

**Level:** 🔵 Beginner

**What it is:** The main venues where meme-coin liquidity sits ⏳:
- **Solana**
  - **PumpSwap** — pump.fun's AMM (launched March 2025); default home for graduated pump.fun coins; constant-product pools with creator-fee sharing.
  - **Raydium** — long-time main Solana AMM; AMM v4/CPMM (constant product) and CLMM (concentrated); LaunchLab powers LetsBonk and others.
  - **Meteora** — DLMM (dynamic liquidity "bins" with dynamic fees), DAMM pools, and the Dynamic Bonding Curve used by launchpads such as Believe.
  - **Orca** — Whirlpools (concentrated liquidity); more used for majors than memes.
- **Ethereum / Base / BNB**
  - **Uniswap** (v2/v3/v4) — the dominant Ethereum DEX; v4 "hooks" power Zora and others.
  - **Aerodrome** — Base's largest native DEX (ve(3,3) model).
  - **PancakeSwap** — BNB Chain's main DEX; Four.meme graduates here.

**What it's used for:** Knowing the venue tells you fee levels, pool type and which tools/MEV protections apply.

**How to use it:**
1. On DexScreener, note the DEX label on each pair and pick the pool with the most liquidity.
2. You rarely need to use these sites directly — aggregators and terminals route through them.
3. For providing liquidity (advanced), read the specific pool docs carefully.

**Why it's good:** Deep, battle-tested contracts; competitive fees; open data.

**Why it's bad / risks:** Fake pools with copycat tokens; low-liquidity duplicate pools giving terrible fills; concentrated pools where depth vanishes outside the active range.

**Expert notes:** Fee tiers differ by pool (e.g. Uniswap v3 0.05%/0.3%/1%; Meteora DLMM dynamic fees that can spike in volatility) ⏳ — on memes, high-fee pools can quietly cost several % per round trip. Providing liquidity to memes earns fees but suffers **impermanent loss** — as price collapses, LPs end up holding the dumped token.

**Related:** → 4.6 Graduation · → 4.9 Pools · → 5.4 Aggregators · → 10.2 AMM math · → 10.5 Concentrated liquidity & DLMM

---

## 5.6 — Trading terminals (Photon, BullX, GMGN, Axiom, etc.)

**Level:** 🟡 Intermediate

**What it is:** Web apps built for fast meme trading: live feeds of new launches, about-to-graduate and graduated coins; charts; holder/dev/sniper/bundle stats; one-click buy/sell presets; wallet tracking; limit orders and auto-sell. Common names ⏳: **Axiom**, **GMGN**, **Photon**, **BullX (NEO)**, **Padre** (acquired by pump.fun), **Nova**, plus EVM-focused tools. They usually create a trading wallet for you (or connect your own) and charge a fee per trade (commonly around 0.5–1%) ⏳.

**What it's used for:** Speed and information density: spotting launches early, filtering by safety metrics, and executing in a single click with tuned fees.

**How to use it:**
1. Use the official URL only; many fake terminal sites/ads are drainers.
2. Sign in; you'll often get an embedded/managed wallet — understand who holds the key and export it to a safe place.
3. Fund with only a **trading wallet** amount you can afford to lose (→ 2.8).
4. Set presets: buy size, slippage, priority fee, MEV protection.
5. Use filters (dev holdings, top-10 %, bundles, snipers, socials present) as a first screen, then do real research (→ 6.15).

**Why it's good:** Huge time savings, integrated data, fast landing of transactions.

**Why it's bad / risks:** Fees add up fast (a 1% fee on each side × many trades). Embedded wallets mean trusting the provider's key management — terminal-related losses and compromised-account incidents have occurred ⏳. Speed encourages impulsive overtrading. Data like "bundle %" are heuristics, not truth.

**Expert notes:** Referral/rebate programmes and points can offset fees, but also make influencers promote a terminal for kickbacks — weigh endorsements accordingly. Compare a terminal's fill prices against an aggregator occasionally. Never install browser extensions or "desktop versions" sent by strangers claiming to be a terminal.

**Related:** → 5.7 Telegram bots · → 2.8 Wallet architecture · → 6.14 Smart-money tools · → 8.8 Sniping · → 14.5 Tilt

---

## 5.7 — Telegram trading bots

**Level:** 🟡 Intermediate

**What it is:** Bots inside Telegram that create a wallet for you and let you trade by pasting a contract address and pressing buttons. Well-known names ⏳: Trojan, BONKbot, Maestro, Banana Gun, Sigma, GMGN's bot. They typically charge ~1% per trade ⏳ and offer sniping, copy-trading, limit orders and auto-sell.

**What it's used for:** Mobile-friendly, fast trading without a browser wallet; early sniping; copy-trading wallets.

**How to use it:**
1. Find the bot via its *official website* (search results and Telegram are full of impersonator bots — check the exact @username).
2. Start the bot; it generates a wallet. **Export and securely store the private key.**
3. Fund it with a small trading balance only.
4. Configure slippage, priority/MEV settings and default buy sizes.
5. Paste a contract address → choose amount → buy. Use sell buttons or set take-profit/stop-loss.
6. Withdraw profits regularly to your vault wallet.

**Why it's good:** Very fast, simple, works on phone, rich automation.

**Why it's bad / risks:** **The bot (company) has your private key** — effectively custodial. Bot exploits have happened (e.g. Unibot's router exploit in 2023; Banana Gun had an exploit in 2024 and reimbursed users). Fake bots and fake "support" DMs drain wallets (→ 9.11). Telegram account takeover = wallet takeover if no extra protection. Auto-sniping often buys bundled scams.

**Expert notes:** Treat bot wallets as hot burners: small balances, frequent sweeps. Enable any extra security (withdrawal PIN/2FA) the bot offers. A real bot will never DM you first. Fee-sharing referral codes are why so many influencers post bot links.

**Related:** → 2.8 Burner wallets · → 2.14 Account security · → 5.6 Terminals · → 8.12 Copy trading · → 9.11 Telegram scams

---

## 5.8 — Slippage

**Level:** 🔵 Beginner

**What it is:** **Slippage** is the difference between the price you expect and the price you actually get. **Slippage tolerance** is the maximum worse-than-quoted fill you'll accept; if the price moves beyond it before your transaction lands, the transaction fails instead of filling.

Example: quote = 1,000,000 tokens for 1 SOL; slippage 10% → minimum received = 900,000. If price moves and you'd get only 850,000, the swap reverts.

**What it's used for:** Balancing *getting filled* against *getting a fair price* in fast markets.

**How to use it:**
1. Liquid, calm tokens: 0.5–2%.
2. Volatile memes: commonly 5–15%; new launches sometimes higher — understand the trade-off.
3. Tax tokens: slippage must exceed the tax (5% tax → at least ~6–7%).
4. Use "auto/dynamic slippage" where available (Jupiter, many terminals) ⏳.
5. Always read the **minimum received** before confirming.

**Why it's good:** Protects you from filling at absurd prices when the market moves.

**Why it's bad / risks:** High slippage is an open invitation for **sandwich bots** to push the price to your limit and pocket the difference (→ 5.10). Setting 50–100% "to make sure it goes through" is how people get filled at terrible prices or drained by price manipulation. Too low = endless failed transactions (and fees on Solana/EVM failures).

**Expert notes:** Slippage tolerance ≠ price impact (→ 5.11): impact is caused by your own trade size; slippage is movement + impact allowed. With MEV-protected routes you can afford slightly higher tolerance because searchers can't see your transaction in public. Some terminals separate buy and sell slippage — sells into crashes often need more.

**Related:** → 5.10 MEV & sandwiches · → 5.11 Price impact · → 5.14 Failed transactions · → 4.12 Taxes

---

## 5.9 — Priority fees & tips

**Level:** 🟡 Intermediate

**What it is:** Extra payments to get your transaction included faster when the network is busy.
- **Solana priority fee** — set as a price per compute unit (micro-lamports/CU); paid to the validator. Terminals show it in SOL (e.g. 0.001 SOL).
- **Jito tip** — a separate payment to validators running Jito's client, used when sending transactions as **bundles** through Jito's block engine; also provides MEV protection for the bundled transaction.
- **EVM priority fee** — under EIP-1559, the "tip" on top of the base fee; private relays (e.g. Flashbots) may use builder payments.

**What it's used for:** Landing buys/sells quickly during hype — especially launches, graduations and crashes.

**How to use it:**
1. Use your terminal/wallet's presets ("Fast", "Turbo") rather than random big numbers.
2. Scale fees to trade size: paying 0.01 SOL in fees on a 0.05 SOL buy is a 20% cost.
3. In congestion, raise priority fee/tip moderately; if txs still fail, the issue may be RPC or slippage (→ 5.14).
4. Track fees in your journal — they're real P&L (→ 8.16).

**Why it's good:** Higher inclusion probability when seconds matter.

**Why it's bad / risks:** Fee wars mean small traders pay heavily to compete with bots that are optimised for this. Over-tipping is a silent bankroll leak. On Solana, failed transactions still cost the base and priority fee.

**Expert notes:** Priority fee effectiveness depends on compute-unit limit set (bigger CU limit × price = bigger fee); well-built tools set tight CU limits. Landing also depends on the RPC/sender path (staked connections, SWQoS, Jito, third-party "fast senders") — more than raw fee size ⏳. Fee markets change with protocol upgrades; verify current behaviour.

**Related:** → 3.9 Gas & fees · → 5.10 MEV · → 5.14 Troubleshooting · → 10.6 MEV in depth · → 10.12 RPC infrastructure

---

## 5.10 — MEV, sandwich attacks & protection

**Level:** 🟡 Intermediate

**What it is:** **MEV** (maximal extractable value) is profit taken by reordering, inserting or censoring transactions. The most common attack on retail meme traders is the **sandwich**: a bot sees your pending buy, buys just before you (pushing price up), lets your buy fill at the worse price (up to your slippage limit), then sells right after — profiting from your trade.

**What it's used for (understanding it):** Explaining why you sometimes get much worse fills than quoted, and how to defend against it.

**How to use it (protection):**
1. Keep slippage as low as practical (→ 5.8) — it caps what a sandwich can take.
2. **Solana:** use tools offering MEV protection (Jito bundles, "anti-MEV" toggles in terminals, Jupiter's protected modes) ⏳.
3. **Ethereum/Base:** use private transaction routes — Flashbots Protect, MEV Blocker RPCs, or intent-based swaps (CoW Swap, UniswapX, 1inch Fusion) ⏳.
4. Split large orders; avoid trading huge size into thin pools.
5. Check your fills on the explorer: transactions immediately before and after yours from the same bot address = sandwich.

**Why it's good (protection):** Can save several % per trade on volatile tokens.

**Why it's bad / risks:** MEV protection isn't perfect; private routes can be slower or fail to land. On Solana, sandwiching has been fought by Jito (which removed its public mempool in 2024) and validator blacklisting, but private sandwiching by some validators has been reported ⏳.

**Expert notes:** Not all MEV harms you — arbitrage keeps prices aligned across pools; back-running and liquidations are neutral to traders. Launch-related MEV includes bundled dev buys and sniper bundles that land in the creation block (→ 9.6). Searchers monitor terminal-associated wallets and patterns; predictable large market orders are the easiest prey.

**Related:** → 5.8 Slippage · → 5.9 Priority fees & tips · → 10.6 MEV in depth · → 10.7 Bundle forensics

---

## 5.11 — Price impact & thin liquidity

**Level:** 🔵 Beginner

**What it is:** **Price impact** is how much *your own trade* moves the price, because you're taking tokens out of (or putting them into) a limited pool. In a constant-product pool, buying with an amount equal to ~1% of the pool's quote-side reserve moves price by roughly 2% (impact grows faster than linearly) (→ 10.4).

**What it's used for:** Sizing positions realistically. The market cap you see is meaningless if you can't sell into the pool without crashing it.

**How to use it:**
1. Look at pool liquidity on DexScreener before buying.
2. Check the quoted price impact for your size — and for the **exit** at your target market cap.
3. Rule of thumb: many traders keep entry impact under ~1–2% and avoid positions they couldn't sell for <5–10% impact.
4. For large exits, sell in chunks over time (→ 5.13).

**Why it's good:** Understanding impact prevents "paper profit" illusions and over-sizing.

**Why it's bad / risks:** Thin liquidity means: big fills move price heavily, whales can crash it, and your 10× on screen might be 3× realised. Low-liquidity tokens with high market caps are a classic trap (fake valuations, soft rugs).

**Expert notes:** Price impact (deterministic, from pool math) ≠ slippage (impact plus market movement before your tx lands). Concentrated-liquidity pools can have deep liquidity near the current price but cliff-edge thinness further away — so a sell into a crash can suffer far more impact than the headline liquidity suggests. Aggregators reduce impact by splitting across pools.

**Related:** → 1.9 Liquidity · → 4.9 Pools · → 5.8 Slippage · → 6.9 Liquidity analysis · → 10.4 Price impact calculations · → 8.2 Position sizing

---

## 5.12 — Limit orders, DCA & automated orders

**Level:** 🟡 Intermediate

**What it is:**
- **Limit order** — buy/sell only at a specific price or better. On DEXs these are off-chain orders executed by a keeper when price hits (e.g. Jupiter Trigger, terminal limit orders, CoW Swap/1inch on EVM).
- **Take-profit (TP) / stop-loss (SL)** — automatic sells at chosen gains/losses, offered by terminals and bots.
- **DCA (dollar-cost averaging)** — splitting a buy or sell into equal pieces over time (e.g. Jupiter Recurring) ⏳.
- **Trailing stops, auto-sell on dev sell, migration triggers** — terminal-specific automation.

**What it's used for:** Executing a plan without staring at charts; removing emotion; selling into strength automatically.

**How to use it:**
1. Write your exit plan first (→ 8.5): e.g. sell 50% at 2×, 25% at 5×, keep 25%.
2. Set TP orders immediately after buying.
3. Set SL thoughtfully — memes wick hard, so too-tight stops get hit constantly (→ 8.7).
4. For big positions, DCA out over hours/days to reduce price impact.
5. Check orders are still active (some expire or cancel if the pool migrates).

**Why it's good:** Discipline, less screen time, better average prices for large orders.

**Why it's bad / risks:** Orders execute as market swaps when triggered — in a crash, a stop-loss may fill far below its trigger (or fail). Keeper-based orders depend on the platform being online and your funds/permissions being in its custody or approved. Rugs happen in one block: no stop-loss saves you from a pulled pool.

**Expert notes:** Limit orders on bonding-curve coins may not work until the token is indexed. Visible on-chain/known order levels can be gamed. DCA selling can be beaten by a fast collapse — combine with a hard "get my initial out" rule (→ 8.6).

**Related:** → 8.5 Exit strategies · → 8.6 Initials out · → 8.7 Stop losses · → 5.13 How to sell

---

## 5.13 — How to sell properly

**Level:** 🔵 Beginner

**What it is:** Selling is a skill: deciding *when*, *how much*, and *how* to exit so you actually lock in gains (or limit losses) rather than "round-tripping" back to zero.

**What it's used for:** Turning paper profits into real ones. In meme coins most people lose not because they never had gains but because they didn't sell.

**How to use it:**
1. **Plan before you buy:** targets in market-cap terms, max loss, time stop.
2. **Take initials:** at 2×, sell half to recover your stake; the rest is "house money" (→ 8.6).
3. **Ladder out** in chunks into strength — green candles and hype spikes have the most buyers.
4. **Check impact** per sell; split if over a few %.
5. **Sell to a stable asset or SOL/ETH**, then move profits from the trading wallet to your vault wallet.
6. **Record** every sale for tax (→ 12.5).
7. **Hard exit triggers:** dev/insiders dumping, LP removed, socials deleted, honeypot signs — sell immediately, don't hope.

**Why it's good:** Systematic selling turns rare wins into lasting bankroll; it's the single biggest lever for long-term survival.

**Why it's bad / risks:** Selling too early on a runner hurts emotionally (keep a moonbag — → 8.6). Selling into a crash with too-low slippage fails repeatedly; too-high slippage gets sandwiched. Panicked "sell all" in thin liquidity can crater your own exit.

**Expert notes:** Liquidity is highest during attention peaks (trending on DexScreener, CEX listing announcements, viral tweets) — those are your exits. On EVM, check you can sell *before* the top (honeypots, approval needed, tax changes). Dust leftovers can be cleared and Solana token accounts closed to reclaim rent. Taxable events occur on each sale — and in many jurisdictions on swaps between tokens too (→ 12.1).

**Related:** → 8.5 Exit strategies · → 8.6 Initials & moonbags · → 14.4 Greed & round-tripping · → 5.15 Cashing out · → 16.4 Exit plan template

---

## 5.14 — Failed transactions & troubleshooting

**Level:** 🟡 Intermediate

**What it is:** Transactions that don't execute (or stay pending) — common during hype or congestion. Typical errors:
- **Slippage exceeded** (`SlippageToleranceExceeded`, "TooLittleReceived", `INSUFFICIENT_OUTPUT_AMOUNT`).
- **Blockhash expired / transaction dropped** (Solana) — didn't land in time.
- **Insufficient SOL** — not enough for fees + token-account rent.
- **Compute budget exceeded** (Solana) — CU limit set too low.
- **Stuck/pending tx, nonce issues** (EVM) — later txs wait behind a low-fee one.
- **Transfer/execution reverted** (EVM) — missing approval, fee-on-transfer token, honeypot, trading not enabled.

**What it's used for:** Diagnosing and fixing problems without panicking or falling for "support" scammers.

**How to use it:**
1. Find the tx on the explorer (Solscan, Etherscan, Basescan) and read the error/log.
2. Slippage error → raise slightly, or wait for volatility to calm.
3. Dropped/expired → raise priority fee/tip, try another RPC or the terminal's alternative sender.
4. Insufficient funds → keep a SOL/ETH buffer (e.g. 0.02–0.05 SOL on Solana) ⏳.
5. EVM stuck → "speed up" or "cancel" in wallet (same nonce, higher fee).
6. Can buy but every sell reverts → likely honeypot (→ 9.4); check on Honeypot.is.
7. Token not showing in wallet → import it by contract address; check it's not hidden as spam.

**Why it's good:** Understanding errors saves money and stops repeated failed attempts.

**Why it's bad / risks:** Fake "support" accounts in replies and DMs target people posting about failed transactions — **no real support will ask for your seed phrase or to "validate/sync" your wallet** (→ 9.12). Spamming retries with rising fees burns money.

**Expert notes:** On Solana, a failed tx still charges fees, while a *dropped* one (never landed) doesn't. Simulation failures shown by the wallet *before* signing are free warnings — read them. Wallet "this transaction may be malicious" warnings (Phantom/Blowfish-style, Rabby) should be taken seriously.

**Related:** → 5.8 Slippage · → 5.9 Priority fees · → 3.13 RPCs & explorers · → 9.4 Honeypots · → 9.12 Fake support scams

---

## 5.15 — Cashing out to fiat

**Level:** 🔵 Beginner

**What it is:** Converting crypto profits back to regular money (GBP, USD, EUR) in your bank account, usually via a CEX or a regulated off-ramp service.

**What it's used for:** Realising gains, paying taxes and living expenses — and taking risk off the table.

**How to use it:**
1. On-chain, swap the meme coin to a liquid asset: SOL, ETH or a stablecoin (USDC is widely supported).
2. On your **KYC'd exchange account**, go to Deposit → choose the asset → choose the **correct network** (e.g. USDC on Solana vs Ethereum vs Base). Copy the deposit address (check memo/tag requirements).
3. Send a **small test** first; confirm arrival; then send the rest.
4. Sell to fiat on the exchange; withdraw to your bank (Faster Payments/SEPA/ACH).
5. Alternatively, use off-ramp services integrated into wallets (e.g. MoonPay, Phantom/Coinbase off-ramp options) — usually costlier ⏳.
6. Save records: tx hashes, amounts, fiat values, dates (→ 12.5).

**Why it's good:** Locks in profits outside crypto volatility; regulated off-ramps give a clean audit trail for tax.

**Why it's bad / risks:** Wrong network or missing memo = possible permanent loss. Exchanges may freeze deposits from tokens/addresses flagged for mixers or scams and request source-of-funds documents — large meme-coin profits commonly trigger checks. Banks sometimes block crypto-related transfers ⏳. P2P sales to strangers carry fraud and chargeback risk.

**Expert notes:** Keep documentation of how you made the money (on-chain history, CSV exports) before you need it. Large withdrawals can trigger enhanced due diligence — plan ahead. Tax is generally due when you dispose of crypto (including swaps) in many jurisdictions, not only when cash hits your bank (→ 12.1–12.4). Never use "OTC desks" or "recovery/cash-out agents" reached through DMs.

**Related:** → 3.11 On-ramps · → 12.5 Record-keeping · → 12.9 KYC/AML · → 2.12 Address poisoning · → 14.11 Big wins

---

## Section summary — key takeaways

- **CEXs** are simplest and safest for established memes and fiat; **DEXs** are where new memes live, with no safety net.
- **Always verify the contract address** from an official source — tickers are not unique.
- **Aggregators** (Jupiter, 1inch, CoW Swap) usually give better prices; **terminals and Telegram bots** add speed but cost fees and often hold your keys ⏳.
- **Slippage** decides whether you fill; too high invites **sandwich attacks**, too low causes failures. Use MEV protection.
- **Price impact** reveals what you can really exit — market cap on a thin pool is mostly paper.
- **Priority fees/tips** are a real cost; scale them to trade size.
- **Selling is a skill:** plan exits before entry, take initials, ladder into strength, move profits to a vault wallet.
- **Troubleshoot via the explorer**, never via "support" DMs.
- **Cash out** via a KYC'd exchange on the correct network, test first, and keep records for tax.
