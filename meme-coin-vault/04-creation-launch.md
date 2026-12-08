# 04 — How Meme Coins Are Created & Launched

> **Overview:** Every meme coin starts as a few lines of code (or a few clicks on a launchpad) plus a pool of liquidity.
> Understanding *how* a token is born tells you who controls it, who got in first, and what can go wrong. This section walks
> from token standards and deployment, through launchpads like pump.fun, to the "safety switches" (mint authority, LP burns,
> taxes, vesting) that separate a fair launch from a trap. Read it as a buyer (to spot risk) and as a would-be creator (to launch honestly).
>
> **Not financial advice.** ⏳ = time-sensitive (fees, features, which platforms are popular) — verify before relying on it.

**Contents**
4.1 Token standards (ERC-20, SPL, Token-2022) · 4.2 Deploying a token · 4.3 Supply & tokenomics design ·
4.4 Launchpads overview · 4.5 pump.fun & bonding curves · 4.6 Graduation/migration to a DEX ·
4.7 Other launchpads · 4.8 Fair launch vs presale vs stealth launch · 4.9 Liquidity pools & how they're seeded ·
4.10 LP burning & locking · 4.11 Mint authority, freeze authority & renouncing · 4.12 Buy/sell taxes & contract features ·
4.13 Dev allocations, team wallets & vesting · 4.14 Community takeovers (CTO) · 4.15 Creator fees & revenue models

---

## 4.1 — Token standards (ERC-20, SPL, Token-2022)

**Level:** 🔵 Beginner

**What it is:** A *token standard* is a shared rulebook that says how a token behaves on a blockchain: how balances are stored, how transfers work, and what information (name, symbol, decimals) it exposes. Because everyone follows the same rules, any wallet, exchange or DEX can support a new token automatically.
- **ERC-20** — the standard on Ethereum and EVM chains (Base, BNB Chain's BEP-20 is essentially the same, Arbitrum, etc.). Each ERC-20 is its *own smart contract*, so the creator can add custom code.
- **SPL Token** — Solana's standard. There is *one shared token program*; each new token is just a "mint" account created under it. Creators cannot add arbitrary code — which is why classic Solana meme coins can't have hidden sell taxes.
- **Token-2022 (Token Extensions)** — a newer Solana token program with optional built-in "extensions": transfer fees, transfer hooks (custom code run on every transfer), permanent delegate, non-transferable tokens, default-frozen accounts, on-mint metadata, and more.

**What it's used for:** Every meme coin is an instance of one of these standards. Knowing which one tells you what tricks are *possible*.

**How to use it:**
1. On a block explorer (Solscan, Etherscan, Basescan), open the token's page.
2. Solana: check the "Owner Program" — `Token Program` (classic SPL) or `Token-2022`.
3. If Token-2022, list which extensions are enabled. Treat *permanent delegate*, *transfer hook* and *transfer fee* as red flags until explained.
4. EVM: check the contract is *verified* (source code visible) and read it or run it through a checker (→ 6.5).

**Why it's good:** Standards make tokens instantly tradable everywhere; classic SPL's lack of custom code makes Solana memes structurally simpler to audit.

**Why it's bad / risks:** ERC-20 contracts can hide anything — taxes, blacklists, honeypot logic. Token-2022 extensions can quietly re-introduce the same powers on Solana (a *permanent delegate* can move or burn tokens from *your* wallet).

**Expert notes:** Some DEXs and aggregators handle Token-2022 transfer fees/hooks imperfectly, causing failed swaps or unexpected amounts. "Fee-on-transfer" ERC-20s need special router functions to sell. Decimals matter for display only (Solana memes usually use 6, EVM usually 18) — never judge "cheapness" by unit price (→ 1.8).

**Related:** → 1.3 Coins vs tokens · → 4.11 Mint/freeze authority · → 4.12 Taxes & contract features · → 9.13 Malicious contracts · → 10.8 Smart-contract red flags

---

## 4.2 — Deploying a token

**Level:** 🔵 Beginner

**What it is:** *Deploying* means creating the token on-chain — publishing the contract (EVM) or creating the mint account (Solana) — and minting the initial supply. Today it can take one click on a launchpad or a few commands for developers.

**What it's used for:** It's step one of any launch. As a buyer, understanding deployment helps you read the *deployer wallet's* history and spot copy-paste scam contracts.

**How to use it (three routes):**
1. **Launchpad (most common for memes):** pump.fun, LetsBonk, Four.meme, Clanker, Zora etc. You upload a name, ticker, image and socials; the platform deploys a standard token and handles liquidity (→ 4.4–4.7). Cost: usually a small network fee ⏳.
2. **No-code token creators:** web tools that mint an SPL/ERC-20 for a fee. Convenient but you must then create liquidity yourself and trust the tool's code.
3. **Developer route:**
   - Solana: `spl-token create-token`, `spl-token create-account`, `spl-token mint`, then attach metadata via Metaplex Token Metadata (or Token-2022's metadata extension), then revoke authorities (→ 4.11).
   - EVM: write a contract using audited OpenZeppelin `ERC20`, deploy with Remix, Hardhat or Foundry, *verify* source on the explorer, then add liquidity on Uniswap/Aerodrome/PancakeSwap.
4. Test everything on a testnet (Solana devnet, Sepolia, Base Sepolia) first.

**Why it's good:** Permissionless — anyone can create a token in minutes for little money, which is why meme culture can move so fast.

**Why it's bad / risks:** The same permissionlessness means tens of thousands of tokens are created daily, the vast majority abandoned or malicious. Unverified EVM contracts, fresh deployer wallets and "forked from a known scam" bytecode are common red flags. Creators face real legal exposure if they mislead buyers (→ 12.10).

**Expert notes:** Deployment cost differs massively by chain: fractions of a dollar on Solana/Base vs potentially tens of dollars or more on Ethereum mainnet depending on gas ⏳. Sophisticated deployers fund fresh wallets through exchanges or mixers to hide links to past rugs — deployer-history tools (→ 6.8) try to trace funding sources. Vanity addresses (e.g. Solana mints ending in `pump`) are cosmetic and prove nothing about safety.

**Related:** → 4.1 Token standards · → 4.11 Authorities · → 6.8 Dev wallet history · → 10.14 Launching responsibly · → 16.7 Launch checklist

---

## 4.3 — Supply & tokenomics design

**Level:** 🔵 Beginner

**What it is:** *Tokenomics* ("token economics") is the design of a token's supply and distribution: how many exist, who gets them, whether more can ever be created, and whether any are locked or burned.

**What it's used for:** It determines how much selling pressure exists and how "fair" the starting position is. For memes, the key questions are: *what share of supply is outside the public's hands, and can it be dumped?*

**How to use it (as a buyer):**
1. Note **total supply** (1 billion is the pump.fun standard; EVM memes often use huge numbers like 420.69 trillion for meme value).
2. Check **circulating vs total** and whether supply is **fixed** (mint authority revoked/no mint function).
3. Look at **allocation**: % in the liquidity pool, % held by dev/team, % in "marketing" or "CEX listing" wallets, % unlocked.
4. Check top-10/top-20 holder concentration (→ 6.6). On a fresh launch, top-10 holders (excluding the pool) above ~20–30% is a common caution threshold — a rule of thumb, not a law.
5. Compare **market cap vs FDV** (→ 1.8): a big gap means future unlocks.

**Why it's good:** Simple, fully circulating, fixed supply (the "fair launch" model) removes most hidden-dilution risk and makes the market cap honest.

**Why it's bad / risks:** Big team/"marketing" allocations are just future sell orders. Projects advertising "deflationary burns", "reflections" or elaborate tax schedules often hide complexity that benefits insiders. Low-float/high-FDV designs let early holders dump into later buyers.

**Expert notes:** Unit price is psychological: a 1-trillion-supply token at $0.0000001 has the same market cap as a 1-million-supply token at $0.10. Experienced traders think only in market cap. "Burned" supply sent to a dead address is genuinely gone; "locked" supply comes back later. On launchpads, the *real* tokenomics question is who bought on the curve in the first seconds — the official distribution is equal for all, but bundles and snipers create a hidden insider allocation (→ 9.6).

**Related:** → 1.8 Core numbers · → 4.13 Dev allocations · → 6.6 Holder distribution · → 9.6 Bundled launches

---

## 4.4 — Launchpads overview

**Level:** 🔵 Beginner

**What it is:** A *launchpad* is a platform that lets anyone create and trade a new token in one place, usually starting on a **bonding curve** (a formula that sets price automatically as people buy) and then **graduating** to a normal DEX pool once enough money has come in.

**What it's used for:** Launchpads replaced the old "deploy contract + add liquidity + hope it isn't a honeypot" process. They standardise tokens (no hidden taxes, fixed supply, no dev-controlled liquidity), which made launching and buying memes far easier — and far more numerous.

**How to use it:**
1. Pick the chain you trade on (Solana: pump.fun, LetsBonk, Believe, Bags etc.; BNB Chain: Four.meme; Base: Zora, Clanker) ⏳.
2. Browse "new", "about to graduate" and "graduated" lists — or, more commonly, use a trading terminal that aggregates them (→ 5.6).
3. Read the coin's page: creator address, holder list, dev holdings, bonding-curve progress %, comments/socials.
4. Buy/sell directly on the curve; after graduation, trade on the DEX.

**Why it's good:** Standard templates remove whole classes of scam (honeypots, mint-more, LP pulls on the pool). Low cost and instant access let genuine grassroots memes appear.

**Why it's bad / risks:** Volume of launches is enormous — pump.fun alone passed roughly 10 million launched tokens during 2026 ⏳ — and graduation rates are typically around or below 1% (reported as low as ~0.3% in mid-2026 ⏳). Most coins die within hours. Standardised contracts don't stop bundling, sniping, dev dumping, fake volume or paid shilling.

**Expert notes:** Launchpads compete on fees, creator rewards and incentive programmes; market share swings quickly (pump.fun vs LetsBonk flipped more than once in 2025) ⏳. Always ask *where* the token migrates (PumpSwap, Raydium, Meteora, PancakeSwap, Uniswap) because that dictates fees, LP handling and which tools index it.

**Related:** → 4.5 pump.fun · → 4.6 Graduation · → 4.7 Other launchpads · → 13.16 pump.fun's rise

---

## 4.5 — pump.fun & bonding curves

**Level:** 🔵 Beginner

**What it is:** **pump.fun** is a Solana launchpad (launched January 2024) that popularised the bonding-curve meme launch. Every coin is created with the same template: 1 billion supply, no presale, no team allocation by default, mint and freeze authority disabled. Trading starts on a **bonding curve** — a smart contract that is the only buyer/seller, quoting a price that rises as tokens are bought and falls as they're sold.

**What it's used for:** Bootstrapping a token from zero without anyone needing to provide starting liquidity. The curve itself *is* the liquidity.

**How to use it:**
1. Connect a Solana wallet (→ 2.4) at pump.fun (or use a terminal).
2. **Creating:** name, ticker, image, description, socials; optionally make a small initial "dev buy". Pay a small fee ⏳.
3. **Buying:** enter SOL amount → receive tokens at the curve price. Watch the **bonding curve progress %** (how close to graduation).
4. **Selling:** sell back into the curve at the current curve price, minus fees.
5. When the curve fills, the coin graduates (→ 4.6).

**Why it's good:** Anyone can buy from the very first second at a transparent, formula-determined price; no rug of the pool is possible while on the curve because nobody owns that liquidity.

**Why it's bad / risks:** The earliest buyers (often bots and the dev's own bundled wallets) get dramatically lower prices. Price is extremely sensitive early on, so a few wallets can 10× it and dump. "Dev sold" is the classic event that kills a coin minutes in. pump.fun has also faced lawsuits and controversy (e.g. its 2024 livestream feature was suspended after abuse) ⏳.

**Expert notes:** The curve is constant-product (x·y=k) on *virtual* reserves — commonly documented as ~30 virtual SOL and ~1.073B virtual tokens at start, with roughly 800M tokens sold through the curve and the remaining ~200M seeded into the DEX pool at graduation (→ 10.3) ⏳. Graduation has historically been around 85 SOL of real buying, which translates to a market cap that moves with SOL's price (historically cited as ~$69k, later reports cite higher USD figures) ⏳. Trading fees started around 1% and moved to a tiered model in 2025 ⏳. pump.fun launched its own token (PUMP) in July 2025 and acquired trading tools (e.g. the Padre terminal) — check current product line-up ⏳.

**Related:** → 4.6 Graduation · → 8.9 Trading the bonding curve · → 9.6 Bundled launches · → 10.3 Bonding curve math · → 13.16 pump.fun's rise

---

## 4.6 — Graduation/migration to a DEX

**Level:** 🟡 Intermediate

**What it is:** *Graduation* (also "migration" or "bonding") is when a launchpad coin's bonding curve completes and the raised SOL/ETH/BNB plus a reserved slice of tokens are moved into a regular DEX liquidity pool. From then on, price is set by that pool and the coin trades like any other token.

**What it's used for:** It's the hand-off from "launchpad toy" to "real market". Graduation makes a token visible on more aggregators, terminals and screeners, and is a common momentum trigger.

**How to use it:**
1. Watch the progress bar — terminals show "about to graduate"/"final stretch" lists.
2. Know the destination: pump.fun → **PumpSwap** (its own AMM, since March 2025; before that Raydium); LetsBonk → Raydium; Believe → Meteora; Four.meme → PancakeSwap; Clanker/Zora → Uniswap on Base ⏳.
3. After migration, confirm on DexScreener that the new pool exists and liquidity is as expected.
4. Check what happened to LP tokens (burned/locked — → 4.10).

**Why it's good:** Graduation pools are seeded by the platform, not the dev, so the dev cannot pull liquidity. On pump.fun, the LP is burned/protocol-controlled. Migration now happens instantly (PumpSwap removed the old wait and migration fee) ⏳.

**Why it's bad / risks:** Graduation is a classic **exit-liquidity moment**: curve buyers and snipers often sell into the excitement right after migration ("graduation dump"). Many coins graduate with heavily bundled supply and fall 50–90% within an hour.

**Expert notes:** Before PumpSwap, bots raced to be the first buy on the new Raydium pool — the "migration snipe". Instant same-venue migration reduced that edge. Graduation rates are low and vary with market conditions and platform incentive schemes (reported at well under 1% for much of 2026, with spikes after incentive changes) ⏳. A coin "bonding" with organic, broad holders behaves very differently from one pushed over the line by a few wallets — check holder count and top-10 % at graduation.

**Related:** → 4.5 pump.fun · → 4.9 Liquidity pools · → 4.10 LP burning · → 5.5 Major DEXs · → 8.9 Trading the curve

---

## 4.7 — Other launchpads (LetsBonk, Moonshot, Believe, Four.meme, Zora, Clanker, etc.)

**Level:** 🔵 Beginner

**What it is:** Competitors and chain-specific alternatives to pump.fun, mostly using the same bonding-curve-then-DEX idea with different fees, audiences and twists. ⏳ This landscape changes month to month.

- **LetsBonk (letsbonk.fun)** — Solana; built with Raydium's LaunchLab, tied to the BONK community; briefly overtook pump.fun in daily launches in mid-2025 before fading. Migrates to Raydium.
- **Moonshot** — launched by the DEX Screener team in 2024 with a consumer app (card/Apple Pay buying); historically migrated to Raydium/Meteora. Its role has shifted over time ⏳.
- **Believe** — Solana; launch a coin by tweeting at a bot account (formerly via "Launchcoin"); uses Meteora's Dynamic Bonding Curve. Pitched at "internet capital markets"/startup tokens.
- **Bags** — Solana; emphasises ongoing creator royalties, often tied to an X account.
- **Four.meme** — BNB Chain's leading meme launchpad; migrates to PancakeSwap. Spiked in late 2025 with BNB-chain meme seasons.
- **Zora** — Base; turns posts into "content coins" and profiles into "creator coins", trading on Uniswap v4 hooks.
- **Clanker** — Base; an AI bot on Farcaster deploys tokens when asked in a cast; liquidity is placed in Uniswap and locked; creators earn a share of LP fees. Reported acquired by Farcaster in 2025 ⏳.
- **Others** — boop.fun, Heaven, Raydium LaunchLab front-ends, Ape.Store/others on Base, platforms on newer chains ⏳.

**What it's used for:** Reaching different communities, chains or fee models; avoiding pump.fun's crowd; creator-economy experiments.

**How to use it:**
1. Identify which launchpad a token came from (terminals tag it; mint address suffixes like `bonk` or `pump` hint).
2. Read that platform's docs for fees, graduation threshold and LP handling.
3. Check its smart-contract template is the official one (copycat sites exist).

**Why it's good:** Competition pushes fees down and creator rewards up; different chains offer different liquidity and audiences.

**Why it's bad / risks:** Smaller platforms have less liquidity, fewer tools, less audit history and more fake front-ends. "Launchpad hopping" chases incentives that disappear.

**Expert notes:** Market-share charts differ depending on whether they count *launches* or *graduations* — read the methodology. A platform's own token or points programme often drives volume temporarily.

**Related:** → 4.4 Launchpads overview · → 3.4 Base · → 3.5 BNB Chain · → 7.6 Liquidity rotation · → 9.14 Platform risk

---

## 4.8 — Fair launch vs presale vs stealth launch

**Level:** 🔵 Beginner

**What it is:** Three ways a token's first distribution happens:
- **Fair launch** — everyone can buy at the same time on the same terms; no private allocation (the pump.fun model).
- **Presale** — buyers send money *before* trading opens (often to a wallet or a presale platform like PinkSale); they receive tokens at launch. Variants: whitelist sales, "send SOL to this address" presales.
- **Stealth launch** — token goes live with no prior announcement; whoever notices first buys.

**What it's used for:** Choosing how to bootstrap a community and liquidity; as a buyer, identifying who got cheap tokens.

**How to use it:**
1. Check the launch type in the token's history (first transactions on the explorer, launchpad origin).
2. For presales: who controls the raised funds? Is there an on-chain contract (with refund if soft-cap isn't met) or just a personal wallet?
3. For fair/stealth: inspect first-block buyers for bundles/snipers (→ 9.6, 10.7).

**Why it's good:** Fair launches remove privileged allocation on paper. Presales can raise funds for liquidity and marketing; in March 2024 BOME and others showed presale tokens *can* run hard (→ 13.7).

**Why it's bad / risks:** "Send SOL to this wallet" presales are trust-me arrangements — many in the 2024 presale mania never launched or rugged. Presale buyers usually sell at launch, so public buyers are exit liquidity. "Fair" launches are routinely gamed by bundles. Stealth launches favour bots.

**Expert notes:** A presale that raises money and then claims "we'll add liquidity" gives the team total discretion — treat it like an unsecured loan to strangers. Unrealistic "guaranteed listing" promises are a red flag. Legally, selling a token before launch with promises of returns is where securities-law risk is highest (→ 12.7, 12.10).

**Related:** → 9.6 Bundled launches · → 13.7 BOME & presale mania · → 9.2 Hard rugs · → 12.10 Creator legal risk

---

## 4.9 — Liquidity pools & how they're seeded

**Level:** 🟡 Intermediate

**What it is:** A **liquidity pool (LP)** is a smart contract holding two assets — e.g. MEME + SOL, or MEME + WETH — that anyone can trade against. An **AMM** (automated market maker) formula (classic: x·y = k) sets the price from the ratio of the two. Whoever deposits those assets ("seeds" the pool) receives **LP tokens** (or an LP position NFT) representing their share.

**What it's used for:** Pools are how meme coins become tradable on DEXs. The amount of quote asset in the pool (the "liquidity") determines how much you can buy/sell without moving the price (→ 5.11).

**How to use it (understanding a pool):**
1. On DexScreener, open the pair and read **Liquidity** (USD value of both sides).
2. Note the pool type: constant-product (Raydium CPMM/AMM v4, PumpSwap, Uniswap v2), concentrated (Uniswap v3/v4, Orca Whirlpools, Raydium CLMM), or dynamic bins (Meteora DLMM) (→ 10.5).
3. Find who supplied it: launchpad migration, the dev, or many LPs.
4. Check LP token status: burned, locked, or in a wallet (→ 4.10).

**Why it's good:** Anyone can trade 24/7 without an order book or market maker; price discovery is instant.

**Why it's bad / risks:** Whoever holds the LP tokens can withdraw the liquidity — that's a **rug pull** (→ 9.2). Thin pools mean huge price impact. A dev can seed a pool with a tiny amount of SOL and huge token amount to create a fake-looking "cheap" valuation.

**Expert notes:** Liquidity-to-market-cap ratio is a useful health metric: very low ratios mean the market cap is "paper" — you can't actually exit at that valuation. Single-sided or concentrated positions (common on Meteora/Uniswap v3) can make "liquidity" figures misleading because depth is only present at certain prices. Multiple pools for one token fragment liquidity; aggregators route across them (→ 5.4).

**Related:** → 1.9 Liquidity · → 4.10 LP burning & locking · → 5.11 Price impact · → 6.9 Liquidity analysis · → 10.2 AMM math

---

## 4.10 — LP burning & locking

**Level:** 🟡 Intermediate

**What it is:** Two ways to prove the liquidity can't be pulled:
- **LP burn** — the LP tokens are sent to an address no one controls (or destroyed). The liquidity is permanently stuck in the pool.
- **LP lock** — LP tokens are deposited in a time-lock contract (e.g. Team Finance, UNCX, PinkLock on EVM; Streamflow or Raydium's "Burn & Earn" on Solana) until a set date.

**What it's used for:** Removing the most direct rug-pull vector. Buyers look for "LP burned 100%" or "LP locked for 12 months".

**How to use it:**
1. Use a checker: RugCheck (Solana), Token Sniffer / GoPlus / De.Fi (EVM), or DexScreener's audit panel (→ 6.5).
2. Verify on-chain: find the LP token/position, check holders — burn address or locker contract?
3. For locks: note the **unlock date** and **who** can withdraw. Short locks (days) are nearly meaningless.
4. Check what % is burned/locked — "LP burned" might mean 5%.

**Why it's good:** Burned LP removes the single fastest rug. Launchpad-migrated pools (pump.fun → PumpSwap etc.) handle this by default.

**Why it's bad / risks:** Burned LP does **not** make a coin safe: the dev and insiders can still dump their *tokens* into the pool (a "soft rug"), draining the SOL side just as effectively. Lockers can have bugs, admin keys or "early unlock" features. Fake "lock" screenshots circulate.

**Expert notes:** Burning LP also burns the right to the pool's trading fees, which is why platforms invented "burn & earn"-style mechanisms that lock principal but let fees be claimed. With concentrated liquidity, the LP is an NFT position; check the NFT itself. Also remember: in a constant-product pool, burned liquidity means price can never reach zero exactly, but it can get arbitrarily close.

**Related:** → 4.9 Liquidity pools · → 9.2 Hard rugs · → 9.3 Soft & slow rugs · → 6.5 Safety checkers

---

## 4.11 — Mint authority, freeze authority & renouncing

**Level:** 🟡 Intermediate

**What it is:**
- **Mint authority** (Solana) / **mint function** (EVM): the power to create new tokens. If active, the holder can print unlimited supply and dump it.
- **Freeze authority** (Solana): the power to freeze any token account, so the holder of that account can't transfer/sell. A live freeze authority can turn a token into a de-facto honeypot.
- **Renouncing**: permanently giving up these powers — setting the authority to `null` on Solana, or calling `renounceOwnership()` on an EVM `Ownable` contract so the owner becomes the zero address.

**What it's used for:** Proving the creator can no longer change the rules. These are the first two boxes on any Solana rug-check.

**How to use it:**
1. Solana: RugCheck or Solscan token page → "Mint Authority" and "Freeze Authority" should show disabled/none. pump.fun tokens have both disabled by default.
2. EVM: check `owner()` returns `0x000…000` *and* read the contract for functions not gated by ownership.
3. Token-2022: also check extension authorities (transfer-fee authority, permanent delegate, metadata update authority).

**Why it's good:** Revoked mint = fixed supply. Revoked freeze = nobody can lock you out of selling.

**Why it's bad / risks:** "Renounced" on EVM can be cosmetic: malicious contracts route control through a hidden admin role, a separate "tax wallet" with privileges, or a proxy that can be upgraded. Metadata update authority (name/image) is usually harmless but can be abused for impersonation.

**Expert notes:** USDC and other regulated stablecoins *do* keep freeze authority — it's not automatically malicious in non-meme tokens, but for a meme coin there's no legitimate reason to keep it. On EVM, also watch for upgradeable proxies (owner can swap the logic) and `onlyOwner` functions that remain callable by an alternate "operator" address.

**Related:** → 4.1 Token standards · → 4.12 Taxes & contract features · → 9.4 Honeypots · → 9.13 Malicious contracts · → 16.2 60-second rug check

---

## 4.12 — Buy/sell taxes & contract features

**Level:** 🟡 Intermediate

**What it is:** Custom code in a token contract (almost always EVM, or Solana Token-2022 transfer fees) that changes how transfers work:
- **Buy/sell tax** — a % of each trade taken and sent to a dev/"marketing" wallet, burned, or added to liquidity. E.g. "5/5" = 5% buy, 5% sell.
- **Max transaction / max wallet** — limits how much one trade or wallet can hold (often used at launch "to stop snipers").
- **Trading enable switch** — trading blocked until the owner flips it.
- **Blacklist / whitelist** — owner can block specific addresses from selling.
- **Reflections** — holders automatically receive a share of taxes (SafeMoon-style).
- **Anti-bot / cooldown** — time limits between trades.

**What it's used for:** Legitimately: funding development, discouraging bots. Maliciously: hidden sell taxes up to 99–100% (a honeypot), blacklisting buyers, or changing taxes after people buy.

**How to use it:**
1. Run the token through Honeypot.is, Token Sniffer, GoPlus or DEXTools audit (→ 6.5) — they simulate a buy and sell.
2. Read whether taxes are **modifiable** and what the max is (good contracts hard-cap taxes, e.g. ≤5%).
3. Check for blacklist functions and whether ownership is renounced.
4. Account for tax in slippage when trading (→ 5.8).

**Why it's good:** Transparent, capped, low taxes can fund marketing; launch limits can genuinely reduce sniper dominance.

**Why it's bad / risks:** Modifiable taxes are the #1 EVM honeypot mechanism (→ 9.4). Taxes eat returns on every round trip. Reflection tokens have a long history of collapse (→ 13.13 SafeMoon).

**Expert notes:** Some honeypots whitelist the simulator addresses checkers use, or only activate after a block count — a "passed" check is not proof. Low-tax launch, then owner raises sell tax to 99% is a common pattern; watch owner transactions. Tax tokens break many aggregator routes and require "supporting fee-on-transfer" swap functions.

**Related:** → 4.11 Authorities · → 9.4 Honeypots · → 9.13 Malicious contracts · → 10.8 Code red flags · → 13.13 SafeMoon

---

## 4.13 — Dev allocations, team wallets & vesting

**Level:** 🟡 Intermediate

**What it is:** The share of supply held by the creator ("dev") and team. A **dev allocation** may be openly reserved (EVM launches, "5% team") or acquired by buying early on a launchpad (the "dev buy"). **Vesting** releases those tokens gradually (e.g. 12-month linear unlock after a 3-month "cliff") via a smart contract such as Streamflow or Jupiter Lock (Solana) or Sablier/Team Finance/UNCX (EVM).

**What it's used for:** Paying creators, funding marketing/listings, aligning the team with long-term price. For buyers, the dev's holdings are the single most watched number on a new launch.

**How to use it:**
1. On launchpads: look at "dev holds X%" and whether the dev has sold (terminals flag "dev sold").
2. Find team wallets: check deployer's transfers out, wallets funded by the deployer, and clusters (→ 6.7 Bubblemaps).
3. For vested tokens: verify the vesting contract, schedule, and recipient; diarise unlock dates.
4. Weigh it: a dev openly holding 2–5% with vesting is very different from 30% spread over 20 fresh wallets.

**Why it's good:** Transparent, vested allocations can fund legitimate work and signal commitment. Some devs publicly lock or burn their allocation to build trust.

**Why it's bad / risks:** Hidden team wallets (bundles) are the biggest source of dumps. Unlocks create predictable selling. "Marketing wallet" tokens often go straight to market.

**Expert notes:** On pump.fun-style launches, "dev sold" is not always bearish — some devs sell immediately by habit and the coin is effectively a CTO (→ 4.14). Conversely, a dev with a small visible bag plus large bundled holdings is the worst case. Track the deployer's *SOL* flows too: profits moving to a CEX while the dev claims to be building is telling.

**Related:** → 4.3 Tokenomics · → 6.7 Bubblemaps · → 6.8 Dev wallet history · → 9.6 Bundled launches · → 9.7 Sniper & dev dumps

---

## 4.14 — Community takeovers (CTO)

**Level:** 🔵 Beginner

**What it is:** A **community takeover (CTO)** happens when a token's original dev abandons it (or rugs/sells out) and holders organise to run it themselves: new Telegram/X accounts, new website, raids, art, and often updating listing info on DexScreener and other sites.

**What it's used for:** Reviving coins with strong memes but bad devs. Several notable memes became CTOs after the creator walked away (communities often cite examples from the 2024 Solana cycle) — the meme mattered more than the dev.

**How to use it:**
1. Confirm the original dev has exited (sold all/most, socials dead).
2. Check who is leading: are they known, doxxed or long-standing community members? What % of supply do they hold?
3. Look for a CTO-verified listing update on DexScreener (submitted via their paid "Community Takeover" process ⏳).
4. Judge the meme and community on its own merits (→ 6.13).

**Why it's good:** Removes the "dev dump" overhang once the dev is gone; rewards genuinely viral memes; distributed leadership can be resilient.

**Why it's bad / risks:** "CTO" is also a scam label: insiders who already hold big bags announce a CTO to attract buyers and sell into them. Multiple rival "CTO" groups can fragment a community. No one is accountable.

**Expert notes:** A healthy CTO usually shows: broad holder base, leaders who *bought* (not received) supply, transparent multisig for any community wallet, and organic content rather than paid shills. Watch for CTO leaders who quickly ask for donations to a personal wallet "for listings".

**Related:** → 11.8 Running a CTO · → 4.13 Dev allocations · → 9.9 Paid shills · → 11.10 DexScreener profiles

---

## 4.15 — Creator fees & revenue models

**Level:** 🟡 Intermediate

**What it is:** How token creators (and platforms) make money besides holding the token:
- **Creator trading fees / royalties** — launchpads pay the creator a share of trading fees on their coin. pump.fun introduced creator revenue sharing on PumpSwap in May 2025, then a tiered fee schedule by market cap in late 2025 ("Project Ascend") ⏳. Bags, Believe, Clanker and Zora all offer variants ⏳.
- **LP fees** — if the creator provides/locks liquidity, they can claim the swap fees it earns.
- **Token taxes** (EVM) — see 4.12.
- **Holding/selling allocation** — the traditional (and conflict-laden) model.
- **Platform revenue** — launchpads earn fees on every curve trade and migration; pump.fun reported hundreds of millions of dollars in lifetime revenue by 2025 ⏳.

**What it's used for:** Giving creators an incentive *other than dumping* — earning from ongoing volume aligns them with the coin staying alive.

**How to use it (as a creator):**
1. Read the platform's current fee docs ⏳ (they change often).
2. Claim rewards from the platform dashboard; record each claim for tax (→ 12.5).
3. Disclose how you earn — buyers increasingly ask.

**Why it's good:** Volume-based income reduces the need to dump; it has enabled streamers, artists and projects to monetise communities more transparently.

**Why it's bad / risks:** It also rewards *volume*, not quality — encouraging wash trading, volume bots and spamming launches. Creator-fee farming (launching many coins to farm fees) floods the market. Fees taken from traders raise their costs.

**Expert notes:** When evaluating a coin, model the creator's incentives: high fee share + big bag + no vesting = conflicting motives. Fee claims are on-chain and visible — a creator who claims fees and immediately dumps them is signalling short-termism. Tax treatment of creator fees is usually income, not capital gains, in most jurisdictions (→ 12.2–12.4).

**Related:** → 4.12 Taxes · → 10.13 Volume bots · → 11.13 Ethics & disclosure · → 12.10 Creator legal risk

---

## Section summary — key takeaways

- **Know the standard:** classic SPL tokens can't hide sell taxes; ERC-20s and Token-2022 tokens *can* carry custom powers — always check.
- **Launchpads standardise safety basics** (fixed supply, no dev-held LP) but do **not** prevent bundling, sniping, dev dumps or fake volume.
- **pump.fun's bonding curve** prices tokens by formula; graduation moves liquidity to a DEX (PumpSwap) and is frequently an exit-liquidity moment ⏳.
- **The three switches:** mint authority revoked, freeze authority revoked, LP burned/locked — necessary but nowhere near sufficient.
- **Burned LP ≠ safe:** insiders can still dump tokens into the pool (soft rug).
- **Taxes and "renounced" claims on EVM** must be verified by simulation *and* by reading who still has privileges.
- **Follow the supply:** dev allocation, bundled wallets, vesting unlocks and presale buyers are the future sellers.
- **CTOs and creator fees** can align incentives — or be marketing for the next dump. Judge people by on-chain behaviour.
- **Everything about platforms, fees and thresholds changes quickly** ⏳ — read current docs before acting.
