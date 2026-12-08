# 01 — Foundations: Crypto & Meme Coins from Zero

> Start here if you have never bought crypto. This section explains money, blockchains, coins and tokens,
> what a meme coin actually is, where they came from, the numbers you will see on every chart, and the
> people you are trading against. By the end you should understand *why* most meme coins go to zero and
> what a realistic expectation looks like. **Not financial advice.**

**Contents**
1.1 What money is & why crypto exists · 1.2 What a blockchain is · 1.3 Coins vs tokens · 1.4 What a meme coin is ·
1.5 Meme coins vs "utility" coins · 1.6 The history of meme coins (2013 → today) · 1.7 Why meme coins exist ·
1.8 Core numbers: price, supply, market cap, FDV · 1.9 Liquidity explained · 1.10 Volume explained ·
1.11 What makes a meme coin go up or down · 1.12 Realistic expectations: odds, returns, losses ·
1.13 The meme coin lifecycle · 1.14 Who's who: devs, snipers, whales, KOLs, retail

---

## 1.1 — What money is & why crypto exists

**Level:** 🟢 Zero

**What it is:** Money is anything a group of people agree to accept in exchange for goods and services. Economists describe three jobs it does: a **medium of exchange** (you can buy things with it), a **unit of account** (prices are written in it) and a **store of value** (it still buys roughly the same tomorrow). Modern money — pounds, dollars, euros — is **fiat money**: it has value because governments declare it legal tender and people trust the system. It lives mostly as numbers in bank databases, and banks, card networks and central banks act as trusted middlemen who keep the ledger honest.

Cryptocurrency is digital money whose ledger is kept by a network of computers instead of a bank. Bitcoin, described in Satoshi Nakamoto's whitepaper (October 2008) and launched in January 2009, was the first to solve the "double-spend" problem — stopping someone copying a digital coin and spending it twice — without a central authority.

**What it's used for:** Sending value across the internet without permission from a bank; holding an asset with a fixed or predictable supply; and — since Ethereum (2015) — running programs ("smart contracts") that create new tokens, exchanges and games. Meme coins are one product of that programmability.

**How to use it:**
1. Understand that crypto = a shared ledger + cryptographic keys that prove ownership.
2. Recognise that you, not a bank, become responsible for security (→ Section 02).
3. Treat crypto as volatile: prices are set by open markets 24/7 with no circuit breakers.

**Why it's good:** Open to anyone with internet access; borderless; transparent (anyone can audit the ledger); programmable; settlement in seconds to minutes rather than days.

**Why it's bad / risks:** No chargebacks or "fraud department" — mistakes and thefts are usually permanent. Prices are highly volatile. Much of the industry is unregulated or lightly regulated, so scams are common. Tax rules still apply (→ Section 12).

**Expert notes:** The "why crypto exists" story matters for meme coins because it explains why *anyone can create a token in seconds with no gatekeeper*. That permissionlessness is both the innovation and the reason 99% of new tokens are junk. Decentralisation also exists on a spectrum — many chains and tokens have significant central points of control (foundations, multisig admin keys, centralised sequencers).

**Related:** → 1.2 What a blockchain is · → [2.1 Custodial vs self-custodial](02-wallets-security.md) · → [12.1 Why tax matters](12-tax-legal.md)

---

## 1.2 — What a blockchain is

**Level:** 🟢 Zero

**What it is:** A blockchain is a shared, append-only record of transactions, copied across thousands of computers ("nodes"). Transactions are grouped into **blocks**; each block contains a cryptographic fingerprint ("hash") of the previous block, forming a **chain**. Changing an old transaction would change its hash and break every block after it, so history is effectively tamper-proof.

Who gets to add the next block is decided by a **consensus mechanism**:
- **Proof of Work (PoW)** — miners spend electricity solving puzzles (Bitcoin, Dogecoin).
- **Proof of Stake (PoS)** — validators lock up ("stake") coins as collateral and can lose them for cheating (Ethereum since the September 2022 "Merge", Solana, BNB Chain, etc.).

**What it's used for:** Recording who owns what — coins, tokens, NFTs — and running smart contracts (self-executing programs) such as decentralised exchanges (DEXs) and token launchpads.

**How to use it:**
1. Every wallet has a public **address** (like an account number) — e.g. a Solana address looks like `7xKX…` and an Ethereum address starts `0x…`.
2. When you send or swap, your wallet signs a transaction with your private key and broadcasts it.
3. Validators include it in a block; you can look it up on a **block explorer** (Solscan, Etherscan) using the transaction ID ("hash" or "signature").
4. Once enough blocks are built on top, the transaction is **final** and cannot be reversed.

**Why it's good:** Transparent — you can check any wallet's holdings and any token's holder list, which is the foundation of meme coin research (→ Section 06). No single party can quietly edit balances.

**Why it's bad / risks:** Transparency cuts both ways — your wallet history is public, and anyone who links your name to your address can see everything. Finality means no undo button. Blockchains can congest, causing failed transactions or high fees.

**Expert notes:** Blockchains differ hugely in speed and cost: Bitcoin ~10-minute blocks, Ethereum 12-second slots, Solana ~400-millisecond slots. "Finality" also differs — Ethereum reaches economic finality after roughly two epochs (~13 minutes), while Solana confirms in under a second but full finalisation takes longer. Layer-2s (Base, Arbitrum) post their data back to Ethereum. These differences shape where meme coin trading happens (→ Section 03).

**Related:** → 1.3 Coins vs tokens · → [3.1 Why the chain matters](03-blockchains-ecosystems.md) · → [3.13 RPCs & block explorers](03-blockchains-ecosystems.md)

---

## 1.3 — Coins vs tokens

**Level:** 🟢 Zero

**What it is:**
- A **coin** is the *native* asset of a blockchain — BTC on Bitcoin, ETH on Ethereum, SOL on Solana, BNB on BNB Chain. It is used to pay transaction fees ("gas") and usually to secure the network via staking or mining.
- A **token** is an asset *created on top of* an existing chain by a smart contract or token program. On Ethereum-style chains these follow the **ERC-20** standard; on Solana they are **SPL tokens** (or the newer Token-2022 standard).

In everyday speech people say "meme coin" for both, but technically almost every modern meme coin is a *token*. Dogecoin is the famous exception: it is a coin with its own blockchain.

**What it's used for:** Knowing the difference tells you (a) what you need to pay fees — you always need some of the native coin (e.g. SOL) to move a token, and (b) where the token lives and which wallet/exchange supports it.

**How to use it:**
1. Identify the chain the token lives on (DexScreener and CoinGecko show this).
2. Hold a small amount of that chain's native coin for fees (e.g. 0.02–0.05 SOL on Solana, or a few dollars of ETH on Base).
3. Always identify a token by its **contract address (CA)** / **mint address**, never by its ticker — anyone can create a token called "PEPE".

**Why it's good:** Tokens are cheap and fast to create, which enables experimentation and community projects.

**Why it's bad / risks:** Because tokens are trivial to create, there are endless copies, fakes and impersonators. Ticker symbols are *not unique*. Sending a token to an address on the wrong chain can lose it.

**Expert notes:** The same "brand" can exist on several chains as separate tokens or bridged/wrapped versions (e.g. a wrapped token on another chain is an IOU backed by a bridge — with bridge risk). Token contracts can include extra powers — mint authority, freeze authority, transfer taxes, blacklists — that coins do not have (→ 4.11, 4.12). Always ask "who controls this contract?"

**Related:** → [4.1 Token standards](04-creation-launch.md) · → [4.11 Mint & freeze authority](04-creation-launch.md) · → [3.10 Bridging](03-blockchains-ecosystems.md)

---

## 1.4 — What a meme coin is

**Level:** 🟢 Zero

**What it is:** A meme coin is a cryptocurrency whose value comes almost entirely from **attention, culture and community** rather than from cash flows, a product or a protocol. It is usually named after a joke, an animal, an internet meme, a celebrity, a news event or a phrase — Dogecoin (Shiba Inu dog meme), PEPE (Pepe the Frog), dogwifhat (a dog in a knitted hat), Fartcoin, BONK.

Typical features:
- Large supply (often 1 billion or more tokens) so a single token is cheap and "unit bias" makes people feel they own a lot.
- No intrinsic yield, no revenue share (usually), no claim on anything.
- Price driven by social media, narratives ("metas"), influencers and speculation.
- Often launched in minutes on a launchpad such as pump.fun (→ 4.5).

**What it's used for:** Speculation, entertainment, community identity, and — honestly — gambling. Some use them as a social signal ("I'm in the community"), others as a pure trading instrument.

**How to use it:**
1. Treat any meme coin purchase as money you can afford to lose entirely.
2. Learn to verify the contract address and do basic safety checks (→ Section 06 and 09) before buying.
3. Decide your exit plan *before* you buy (→ 8.5).

**Why it's good:** Low barrier to entry, very high volatility (which means large upside on rare winners), genuine fun and community, and fast feedback for learning how markets work.

**Why it's bad / risks:** Most meme coins go to zero, often within hours. The space is full of rug pulls, insider dumping and manipulation. There is no underlying value to anchor the price, so drawdowns of 80–99% are normal even for "successful" coins.

**Expert notes:** A useful mental model: a meme coin is a **coordination game around attention**. Price is the scoreboard of how many people choose to focus on the same symbol at the same time. It's closer to a prediction market on future attention than to a company. "Blue-chip" memes (DOGE, SHIB, PEPE, BONK, WIF) behave more like high-beta proxies for their chain's ecosystem once they get big.

**Related:** → 1.5 Meme vs utility · → 1.7 Why meme coins exist · → [7.1 The attention economy](07-market-dynamics.md)

---

## 1.5 — Meme coins vs "utility" coins

**Level:** 🟢 Zero

**What it is:** "Utility" tokens claim a function: paying fees on a network (ETH, SOL), governance votes (UNI), staking/security, or access to a product. Meme coins openly have little or no utility. In practice the line is blurry:
- Some "utility" tokens trade like memes because their utility is tiny relative to their valuation.
- Some meme coins bolt on utility later — Shiba Inu built a DEX (ShibaSwap) and an L2 (Shibarium); BONK is integrated into many Solana apps.
- Many scams *pretend* to have utility ("AI trading bot coming soon!") to look legitimate.

**What it's used for:** Understanding this helps you value things properly. A utility token can be analysed (loosely) by fees, revenue, users and token emissions. A meme coin is analysed by attention, community strength, holder distribution, liquidity and narrative.

**How to use it:**
1. Ask: "If nobody talked about this on X tomorrow, would anyone still need this token?" If no, it is effectively a meme.
2. Be sceptical of roadmaps promising utility — check if anything has actually shipped and is used.
3. Value memes on attention metrics, not promises.

**Why it's good:** Meme coins are *honest* in a sense — no pretend fundamentals. Some argue they are more transparent than "utility" tokens with large VC unlocks and low float.

**Why it's bad / risks:** Fake utility is a classic scam hook. Equally, real utility doesn't guarantee price support. Regulators may treat tokens with promises of profit from a team's efforts very differently from pure memes (→ 12.7).

**Expert notes:** In 2024 a popular narrative framed memes against "low float, high FDV" VC tokens — tokens launched with only a small percentage circulating and big future unlocks. Memes, often launched with 100% circulating supply, were seen by some as "fairer". That framing is partly true but ignores that meme launches are frequently dominated by insiders and snipers (→ 9.6). In early 2025 the US SEC staff stated that typical meme coins are generally not securities in their view — a staff statement, not law, and it does not cover fraud (⏳ verify current position).

**Related:** → 1.4 What a meme coin is · → [12.7 Regulators' view](12-tax-legal.md) · → [9.6 Bundled launches](09-scams-risks.md)

---

## 1.6 — The history of meme coins (2013 → today)

**Level:** 🔵 Beginner

**What it is:** A short timeline of how meme coins evolved:
- **2013 — Dogecoin.** Created in December 2013 by Billy Markus and Jackson Palmer as a joke parody of Bitcoin using the "Doge" Shiba Inu meme. Built a famously friendly, tipping-focused community.
- **2021 — The first mania.** Elon Musk's tweets and his May 2021 Saturday Night Live appearance pushed DOGE to an all-time high of around $0.73. **Shiba Inu (SHIB)**, launched in 2020 on Ethereum by the pseudonymous "Ryoshi", exploded; half its supply had been sent to Vitalik Buterin, who burned most of it and donated the rest (including to India COVID relief). Copycat "dog coins" and scams like the **Squid Game token** honeypot (→ 13.12) and "SafeMoon"-style tax tokens flourished.
- **2022–2023 — Bear market & PEPE.** **BONK** was airdropped to the Solana community on Christmas 2022 after the FTX collapse. **PEPE** launched in April 2023 on Ethereum and reached a multi-billion valuation within weeks.
- **2024 — Solana meme supercycle.** **pump.fun** launched in January 2024 and made token creation one click and a few dollars. **dogwifhat (WIF)**, **BOME**, **POPCAT** and others boomed. Late 2024 brought the **AI-agent meta** (GOAT / Truth Terminal) and animal news tokens (MOODENG, PNUT).
- **2025 — Politics and saturation.** The **TRUMP** token launched in January 2025 just before the US inauguration, followed by **MELANIA**; Argentina's **LIBRA** scandal in February 2025. Competition between launchpads (LetsBonk, Believe, Four.meme on BNB Chain, Zora/Clanker on Base) intensified, and pump.fun launched its own PUMP token and PumpSwap DEX.
- **2026 —** ⏳ The market continues to rotate between chains and metas; verify current trends using live data (→ Section 07).

**What it's used for:** History shows patterns that repeat: celebrity catalysts, copycats, chain rotations, and the fact that blow-off tops are followed by 80–95% drawdowns.

**How to use it:** Read the case studies in Section 13; ask of any new coin "which historical pattern is this?"

**Why it's good:** Knowing history protects you from "this time is different" thinking.

**Why it's bad / risks:** Survivorship bias — we remember DOGE and PEPE, not the hundreds of thousands of tokens that died.

**Expert notes:** Each cycle lowered the cost of launching a token (from forking a codebase → ERC-20 deployments → one-click launchpads), which massively increased supply of tokens while attention stayed finite. That's the structural reason median outcomes got worse even as the top winners got bigger.

**Related:** → [Section 13 Case Studies](13-case-studies.md) · → [7.3 History of metas](07-market-dynamics.md) · → [4.5 pump.fun](04-creation-launch.md)

---

## 1.7 — Why meme coins exist (attention economy, gambling, community)

**Level:** 🔵 Beginner

**What it is:** Meme coins exist because three forces meet:
1. **The attention economy.** Online attention is valuable and measurable. A meme coin lets people *financialise* a meme — turning "this is going viral" into a tradable asset.
2. **Gambling / lottery demand.** Many people want asymmetric bets: small stake, tiny chance of a life-changing return. Meme coins offer 24/7 lottery tickets with a social layer. This is especially attractive to people who feel traditional paths to wealth (housing, salaries) are out of reach — sometimes called "financial nihilism".
3. **Community and identity.** Holding a coin makes you part of a tribe with in-jokes, art and shared goals (getting listed, beating rival coins).

Plus a fourth, structural force: **it's cheap and permissionless to launch a token**, and creators, platforms and early insiders can profit from fees and supply.

**What it's used for:** Understanding motivation helps you understand price: memes pump when new attention and new money arrive, and dump when attention moves elsewhere.

**How to use it:**
1. When evaluating a coin, ask *who* is the next buyer and *why* they'd care.
2. Notice when your own motive shifts from "fun bet" to "I need this to win" — a gambling warning sign (→ 14.8).

**Why it's good:** Memes can fund genuine communities, charity drives and art; they're a cultural phenomenon and an accessible on-ramp to learning on-chain skills.

**Why it's bad / risks:** It's largely a **negative-sum game** after fees, bots and insider extraction: platforms, creators, MEV bots and early insiders take a cut of every trade, so the average participant loses. The gambling mechanics can be addictive.

**Expert notes:** Launch platforms and trading terminals earn fees on volume regardless of whether traders win, so the ecosystem's incentives favour *more tokens and more trading*, not better outcomes for retail. Be clear-eyed: you are a customer of a casino-like system as well as a participant.

**Related:** → [7.1 The attention economy](07-market-dynamics.md) · → [14.8 Gambling addiction warning signs](14-mindset-bankroll.md) · → 1.12 Realistic expectations

---

## 1.8 — Core numbers: price, supply, market cap, FDV

**Level:** 🟢 Zero

**What it is:**
- **Price** — what one token last traded for.
- **Total supply** — how many tokens exist (minus burned ones).
- **Max supply** — the most that can ever exist (some tokens have no max, e.g. DOGE).
- **Circulating supply** — tokens actually tradable now (excludes locked/vesting tokens).
- **Market cap (MC / mcap)** = price × circulating supply.
- **Fully diluted valuation (FDV)** = price × max (or total) supply.

Example: a token with 1,000,000,000 supply trading at $0.0005 has a market cap of $500,000.

**What it's used for:** Market cap is the single most important number for comparing meme coins. Price alone is meaningless — a $0.000001 token isn't "cheap" if there are a quadrillion of them.

**How to use it:**
1. Ignore price; look at market cap.
2. Ask "what market cap would this need to 10x?" If it's at $50M, a 10x means $500M — achievable only for a top-tier meme.
3. Compare FDV with market cap: a big gap means future supply unlocks or minting can dilute you.
4. Check that the "circulating" figure is honest — on many sites it's self-reported.

**Why it's good:** Simple, standard, lets you compare tokens of very different supplies.

**Why it's bad / risks:** **Unit bias** fools beginners into thinking low price = room to grow ("SHIB to $1" would require a market cap far larger than the entire world economy). Market cap is *not* money in the coin — a $10M market cap with $200k of liquidity cannot be sold for anything close to $10M (→ 1.9).

**Expert notes:** On launchpads like pump.fun, every token has 1 billion supply and 100% is "circulating" from the start, so MC = FDV. That makes mcap a direct proxy for price. Experts think in **mcap milestones** (e.g. bonding/graduation level, $1M, $10M, $100M) and know which tier the coin is in (→ 7.7). Also watch "realised" valuation: how much was actually paid for tokens vs the paper mcap.

**Related:** → 1.9 Liquidity · → [7.7 Market-cap tiers](07-market-dynamics.md) · → [4.3 Supply & tokenomics](04-creation-launch.md)

---

## 1.9 — Liquidity explained

**Level:** 🟢 Zero

**What it is:** Liquidity is how easily you can buy or sell without moving the price much. On a decentralised exchange (DEX), liquidity sits in a **liquidity pool** — a smart contract holding two assets, e.g. a meme token and SOL (or USDC). An automated market maker (AMM) sets the price from the ratio of the two. On DexScreener, "Liquidity" shows the dollar value of both sides of the pool.

**What it's used for:** Liquidity determines **price impact** (how much your own trade moves the price) and therefore how much of a coin's paper value you can actually realise.

**How to use it:**
1. Check the pool's liquidity on DexScreener/Birdeye before buying.
2. Rough rule: keep any single trade to a small fraction of pool liquidity — buying with 1% of the quote side moves price roughly 2% in a standard x·y=k pool; 10% moves it much more.
3. Compare liquidity to market cap. A liquidity/mcap ratio of a few percent is common for memes; very low ratios mean the price is fragile.
4. Check whether the LP (liquidity provider) tokens are burned or locked (→ 4.10) — if the dev can withdraw the liquidity, they can "rug pull".

**Why it's good:** Deep liquidity means you can enter and exit at fair prices, and the coin is harder to manipulate.

**Why it's bad / risks:** Thin liquidity = huge slippage, easy manipulation, and the possibility that you literally cannot sell for a meaningful amount. Removable liquidity is the classic rug pull mechanism.

**Expert notes:** "Liquidity" displayed on aggregators can mislead: it may count only one pool, double-count, or include the meme side at an inflated price. Real exit liquidity is the *quote* side (SOL/ETH/USDC). In concentrated-liquidity or DLMM pools (Uniswap v3/v4, Meteora DLMM) liquidity can be placed in narrow ranges, so depth can disappear abruptly once price leaves the range (→ 10.5). Also, in a crash, other sellers are using the same liquidity — your exit competes with theirs.

**Related:** → [5.11 Price impact & thin liquidity](05-buying-selling.md) · → [6.9 Liquidity analysis](06-research-analysis.md) · → [10.2 AMM math](10-advanced-onchain.md) · → [9.2 Hard rug pulls](09-scams-risks.md)

---

## 1.10 — Volume explained

**Level:** 🟢 Zero

**What it is:** Volume is the total dollar value of trades over a period (5 minutes, 1 hour, 24 hours). It counts both buys and sells. DexScreener shows volume, number of transactions ("txns"), buys vs sells and unique makers (distinct wallets trading).

**What it's used for:** Volume is a proxy for **attention and activity**. A meme coin with rising volume and rising unique traders is attracting interest; falling volume usually precedes a slow bleed.

**How to use it:**
1. Compare volume to market cap — high 24h volume relative to mcap shows heavy trading (but see risks).
2. Look at *makers* (unique wallets), not just volume; 5,000 makers is more meaningful than $5M volume from 50 wallets.
3. Look at the buy/sell split and the size distribution of trades.
4. Watch volume trend over multiple timeframes, not a single number.

**Why it's good:** Easy, real-time signal of whether people care right now.

**Why it's bad / risks:** Volume is the **easiest metric to fake**. Volume bots and wash trading (the same party buying and selling to itself) create the illusion of activity to get onto trending lists (→ 6.10, 9.8). Some services openly sell volume. High volume can also mean heavy *selling* — distribution by insiders.

**Expert notes:** Signs of fake volume: many trades of identical or very round sizes, tiny trades at regular intervals, volume far higher than holder growth, and makers concentrated in freshly funded wallets from the same source. Trending algorithms on DexScreener and terminals weigh volume, txns and makers, which is exactly why they get gamed (⏳ algorithms change).

**Related:** → [6.10 Volume authenticity & wash trading](06-research-analysis.md) · → [9.8 Fake volume & fake holders](09-scams-risks.md) · → [10.13 Market making & volume bots](10-advanced-onchain.md)

---

## 1.11 — What makes a meme coin go up or down

**Level:** 🔵 Beginner

**What it is:** In a DEX pool, price goes up when people buy (removing tokens from the pool and adding SOL/ETH) and down when they sell. So the question is *what drives net buying vs net selling*:

**Upward forces**
- New attention: viral posts, influencer (KOL) mentions, news, celebrity interaction.
- Narrative fit: belonging to the current "meta" (AI agents, cats, political tokens…).
- Trending placement on DexScreener, terminals, and CoinGecko.
- CEX listings (→ 7.10) opening the coin to new buyers.
- Strong community "raids", memes and holding behaviour.
- Rising prices of the base chain coin (SOL, ETH) — wealth effects.

**Downward forces**
- Early buyers, snipers and insiders taking profit (they usually hold the most at the lowest cost).
- Dev or team dumping; liquidity removal.
- Attention moving to a newer coin (rotation).
- Broader market falling (BTC/SOL dumps hit memes hardest).
- Scandal, FUD, or discovery of bundled supply.

**What it's used for:** Building a causal model so you trade *reasons*, not just candles.

**How to use it:**
1. For each position, write down the catalyst you're betting on and who sells into it.
2. Track supply overhang: how much is held by wallets with big unrealised profits?
3. Watch the base market — memes are high-beta.

**Why it's good:** Thinking in buy/sell pressure demystifies "random" moves.

**Why it's bad / risks:** Many moves are driven by coordinated insiders you cannot see in real time. Narrative is unpredictable.

**Expert notes:** Meme price is dominated by **reflexivity**: rising price itself attracts attention, which brings buyers, which raises price — until it doesn't. The same loop works in reverse, which is why memes fall faster than they rise. Supply held by profitable early wallets ("overhang") is often the single best predictor of where selling will hit.

**Related:** → [7.2 Narratives & metas](07-market-dynamics.md) · → [7.5 Correlation with BTC/ETH/SOL](07-market-dynamics.md) · → [6.6 Holder distribution](06-research-analysis.md)

---

## 1.12 — Realistic expectations: odds, returns, losses

**Level:** 🔵 Beginner

**What it is:** An honest look at the numbers:
- On pump.fun, only a small fraction of tokens ever complete the bonding curve and "graduate" to a DEX — public Dune dashboards have historically shown roughly **1% or less** on most days (⏳ varies over time).
- Of graduated tokens, most still lose most of their value within days.
- A March 2025 report by blockchain-surveillance firm Solidus Labs claimed that roughly 98% of tokens launched on pump.fun showed rug-pull or pump-and-dump characteristics. Methodologies differ, but every serious analysis points the same way: **the overwhelming majority of meme coins fail**.
- Analyses of trader wallets repeatedly show that a small minority of wallets capture most profits, while most wallets are net losers.

**What it's used for:** Setting expectations so you size bets sensibly and don't treat memes as a plan for income.

**How to use it:**
1. Assume each new-launch meme buy is likely to go to zero.
2. Size positions so that losing many in a row doesn't hurt you (→ 8.2, 14.9).
3. Track *all* results, including fees and failed transactions, in a journal (→ 8.16) — most people overestimate their returns.
4. Set a monthly loss limit you'll stick to.

**Why it's good:** Realism protects your capital and mental health — and paradoxically makes you a better trader, because you stop chasing.

**Why it's bad / risks:** Social media shows only winners ("turned $100 into $1M"). Screenshots can be faked or selected. Those posting PnL cards often profit from you buying after them.

**Expert notes:** Meme trading has a skewed payoff: many small losses, few large wins. Even skilled traders can have win rates below 30–40% and still profit only if winners are much larger than losers (→ 8.15). Costs are significant — platform fees (often ~1% per trade on terminals/bots ⏳), priority fees, MEV and slippage can consume several percent per round trip. Over hundreds of trades, those costs alone can sink an otherwise break-even strategy.

**Related:** → [8.15 Expected value & win-rate math](08-trading-strategies.md) · → [14.9 Bankroll management](14-mindset-bankroll.md) · → [7.13 Why most meme coins die](07-market-dynamics.md)

---

## 1.13 — The meme coin lifecycle

**Level:** 🔵 Beginner

**What it is:** Most meme coins follow a recognisable path:
1. **Creation / launch** — token deployed on a launchpad or DEX. Snipers and bots buy in the first seconds (→ 8.8).
2. **Bonding / early discovery** — on pump.fun-style launchpads, buys move price along a bonding curve until it fills (→ 4.5).
3. **Graduation / migration** — liquidity moves to a DEX pool (e.g. PumpSwap, Raydium, Meteora ⏳) (→ 4.6).
4. **First pump** — trending lists, callers and KOLs bring attention; price runs.
5. **First dump** — snipers, insiders and early holders take profit; often -50% to -90%.
6. **Consolidation / bleed** — volume falls; most coins die here.
7. **Second leg (rare)** — if community, memes and new narratives hold, a second run happens, sometimes far above the first.
8. **Maturity (very rare)** — CEX listings, broad holder base; becomes a "blue chip" meme.
9. **Abandonment / CTO** — if the dev leaves, the community may do a community takeover (→ 4.14, 11.8).

**What it's used for:** Identifying where a coin is in its lifecycle tells you who you are trading against and the risk of each phase.

**How to use it:**
1. Check age, holder count, and price history before buying.
2. Match strategy to phase: sniping (phase 1–2) is bot-dominated; momentum (4) needs fast exits; dip-buying (6–7) needs patience and evidence of real community.
3. Expect phase 5 — plan exits before it arrives.

**Why it's good:** A shared map makes chaos legible.

**Why it's bad / risks:** Phases can compress into minutes; some coins skip straight from 1 to death (rug). Lifecycles are descriptive, not predictive.

**Expert notes:** The timescale has shrunk dramatically: in 2021 a lifecycle might take months; on Solana launchpads in 2024–2026 the whole arc frequently plays out within hours. The coins that survive usually have something beyond the chart — a strong, simple meme, an organic community, and distribution that isn't dominated by a few wallets.

**Related:** → [4.5 pump.fun & bonding curves](04-creation-launch.md) · → [7.13 Why most meme coins die](07-market-dynamics.md) · → [7.14 What separates long-lasting meme coins](07-market-dynamics.md)

---

## 1.14 — Who's who: devs, snipers, whales, KOLs, retail

**Level:** 🔵 Beginner

**What it is:** The cast of characters in every meme coin:
- **Dev / deployer** — whoever created the token. May be genuine, anonymous, or a serial rugger.
- **Insiders / team** — friends or wallets of the dev who got early supply, often via **bundled** buys in the launch transaction (→ 9.6).
- **Snipers** — bots or traders who buy in the first block(s) after launch, aiming to sell to later buyers.
- **Bundlers** — devs who buy with many wallets in the same block to hide how much they control.
- **Whales** — wallets holding a large share of supply or capital; their moves shift price.
- **Smart money** — wallets with a strong track record, tracked by tools like GMGN, Cielo, Nansen and Arkham (→ 6.14).
- **KOLs (key opinion leaders)** — influencers on X, Telegram and YouTube. Some are paid to promote and may sell into their followers' buys (→ 7.8, 11.7).
- **Callers / call groups** — Telegram channels posting "calls" (buy signals).
- **MEV bots** — automated programs that front-run or sandwich trades (→ 5.10).
- **Market makers / volume bots** — supply liquidity or fake activity (→ 10.13).
- **Retail** — ordinary buyers, typically arriving last and providing "exit liquidity".
- **Jeets / paper hands** vs **diamond hands** — slang for quick sellers vs determined holders.
- **CTO leaders** — community members who revive abandoned tokens.

**What it's used for:** Every trade has a counterparty. Knowing who is likely on the other side is the core of meme survival.

**How to use it:**
1. Before buying, check top holders and the dev wallet's history (→ 6.6, 6.8).
2. Ask: "Am I early, or am I the exit liquidity for snipers and KOLs?"
3. Treat any unsolicited "call" as possibly paid.

**Why it's good:** Thinking in players turns chart-watching into strategic reasoning.

**Why it's bad / risks:** Many players are invisible or disguised as retail (fresh wallets). Information asymmetry is extreme — insiders know the plan, you don't.

**Expert notes:** Roles overlap: one entity can be dev, bundler, sniper, "KOL" and fake community at once. Experienced analysts look for **wallet clusters** funded from the same source (Bubblemaps, → 6.7) and timing patterns. "Smart money" labels can be gamed — some wallets deliberately build a track record so they can be copy-traded and then dump on followers.

**Related:** → [6.7 Bubblemaps & cluster analysis](06-research-analysis.md) · → [7.8 KOLs & influencers](07-market-dynamics.md) · → [7.9 Whales & insiders](07-market-dynamics.md) · → [9.7 Sniper & dev-insider dumps](09-scams-risks.md)

---

## Section summary — key takeaways

- Crypto replaces trusted middlemen with a public ledger and private keys — so **you** are responsible for security, and mistakes are usually irreversible.
- Almost every meme coin is a **token** on another chain; always identify it by **contract address**, never by ticker.
- A meme coin's value is attention and community, not cash flow. Think of it as a coordination game on future attention.
- **Market cap, not price**, is what matters. Unit bias ("it's only $0.0001!") is a trap.
- **Liquidity** determines what you can actually sell for; removable liquidity is the classic rug.
- **Volume** is a useful attention signal but the easiest metric to fake.
- The overwhelming majority of meme coins fail; most traders lose after fees. Size every bet as a likely zero.
- Learn the **lifecycle** and the **cast of players** so you know whether you're early or the exit liquidity.
- History repeats: celebrity catalysts, copycats, chain rotations and 80–95% drawdowns after blow-off tops.
- Not financial advice — the goal of this vault is understanding and risk management.
