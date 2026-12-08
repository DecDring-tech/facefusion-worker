# 10 — Advanced & Expert On-Chain Knowledge

> The machinery under the charts: raw transactions, the maths of AMMs and bonding curves, MEV, bundle forensics, contract
> review, data APIs and infrastructure. This is the Expert path. Read Sections 04–06 first.
> Everything here helps you *verify* what's happening instead of trusting dashboards. Code snippets are illustrative and
> read-only; check current docs before relying on any API (⏳). **Not financial advice.**

**Contents**
- 10.1 Reading raw transactions
- 10.2 AMM math (x·y=k)
- 10.3 Bonding curve math
- 10.4 Price impact calculations
- 10.5 Concentrated liquidity & DLMM
- 10.6 MEV in depth (Jito, Flashbots)
- 10.7 Bundle detection forensics
- 10.8 Smart contract red flags (code review basics)
- 10.9 On-chain analytics (Dune, Arkham, Nansen, Flipside)
- 10.10 APIs for data (DexScreener, Birdeye, Helius, etc.)
- 10.11 Building your own alerts & bots
- 10.12 RPC nodes & infrastructure
- 10.13 Market making & volume bots (and why they're problematic)
- 10.14 Launching a token responsibly
- 10.15 Cross-chain & perps on meme coins

---

## 10.1 — Reading raw transactions

**Level:** 🟠 Advanced

**What it is**
Every swap, transfer and launch is a **transaction**: a signed instruction bundle recorded on-chain. Screeners summarise transactions; reading them raw lets you check *exactly* what happened.

**Solana transaction anatomy**
- **Signatures:** the first signature is the transaction ID. The first signer is the **fee payer**.
- **Account keys:** every account the transaction touches (wallets, token accounts, pools, programs).
- **Instructions:** each one calls a **program** (Solana's word for a smart contract) with accounts and encoded data. Examples: System Program (SOL transfer), Token Program (`transfer`, `mintTo`), the Compute Budget program (priority fee settings), and DEX/launchpad programs (Raydium, PumpSwap, Meteora, pump.fun).
- **Inner instructions:** calls one program makes to another (CPIs, cross-program invocations). A swap through an aggregator like Jupiter shows up mostly here.
- **Pre/post balances & pre/post token balances:** the before/after SOL and token balances of each account. *This is the most reliable way to see who gained what.*
- **Log messages:** text the programs emit, e.g. `Program log: Instruction: Buy`.
- **Fee & compute units:** base fee + priority fee. A transfer to a Jito tip account signals a Jito bundle (→ 10.6).

**EVM (Ethereum/Base/BNB) transaction anatomy**
- `from`, `to`, `value` (native ETH/BNB sent), `gas`, `maxFeePerGas`/`maxPriorityFeePerGas`, and `input` data.
- **Input data** starts with a 4-byte **function selector**, e.g. `0xa9059cbb` = `transfer(address,uint256)`, `0x095ea7b3` = `approve(address,uint256)`.
- **Logs/events:** ERC-20 `Transfer` events have topic0 `0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef`. Swaps emit pool-specific `Swap` events.
- **Internal transactions:** ETH moved by contract code, invisible in the top-level `value`.

**What it's used for**
Verifying dev sells, finding a transaction's real recipient, spotting approvals, confirming bundles, debugging failed transactions (→ 5.14), and checking what a suspicious transaction would do *before* signing it.

**How to use it**
1. Paste the signature/hash into Solscan, SolanaFM, Etherscan or Basescan (→ 6.4).
2. Read the **summary** first, then go to **balance changes** (Solana) or **token transfers + logs** (EVM).
3. Identify the fee payer/`from`. Is it the wallet you think it is?
4. Check **instructions/programs called**. Unknown programs are worth investigating.
5. For a raw look, use the RPC directly:

```python
# Read-only: fetch a Solana transaction via JSON-RPC (public endpoint is rate-limited ⏳)
import requests
RPC = "https://api.mainnet-beta.solana.com"
sig = "PASTE_SIGNATURE"
body = {"jsonrpc": "2.0", "id": 1, "method": "getTransaction",
        "params": [sig, {"encoding": "jsonParsed", "maxSupportedTransactionVersion": 0}]}
tx = requests.post(RPC, json=body, timeout=15).json()["result"]
meta = tx["meta"]
print("fee (lamports):", meta["fee"])
for pre, post in zip(meta["preTokenBalances"], meta["postTokenBalances"]):
    print(post["owner"], post["mint"], pre["uiTokenAmount"]["uiAmountString"], "->",
          post["uiTokenAmount"]["uiAmountString"])
```
(Simplified: pre/post token balance lists aren't guaranteed to line up one-to-one. Match them on `accountIndex` in real code.)

**Why it's good**
Ground truth. Labels on screeners can be wrong; balances on-chain can't.

**Why it's bad / risks**
Time-consuming, and the encoding differs per program. Without an IDL (interface definition) or verified ABI, instruction data is opaque bytes.

**Expert notes**
- Versioned Solana transactions use **address lookup tables**, so some accounts appear only after resolution. Always pass `maxSupportedTransactionVersion: 0`.
- Wallet **transaction simulation** (Phantom, Rabby, etc.) previews these balance changes before you sign. Read them.
- On EVM, `approve`/`permit`/`setApprovalForAll` signatures are the drainer's favourite tools (→ 2.9, 2.10).

**Related**
→ 3.13 RPCs & explorers · → 5.14 Failed transactions · → 6.4 Block explorers · → 10.7 Bundle forensics · → 10.12 RPC infrastructure

---

## 10.2 — AMM math (x·y=k)

**Level:** 🟠 Advanced

**What it is**
An **AMM (automated market maker)** is a smart contract that holds two token reserves and prices trades with a formula instead of an order book. The classic **constant product** AMM (Uniswap v2, Raydium AMM v4, PumpSwap-style pools) keeps:

```
x · y = k
```
- `x` = reserve of the quote asset (e.g. SOL), `y` = reserve of the meme token, `k` = constant (ignoring fees).
- **Spot price** of the token (in SOL) = `x / y`.
- When you buy, you add `Δx` SOL and remove `Δy` tokens so that `(x + Δx)(y − Δy) = k`:

```
Δy = y · Δx / (x + Δx)          (tokens out, before fees)
Δy = y · Δx(1−f) / (x + Δx(1−f)) (with fee rate f taken from the input)
```

**Worked example**
Pool: `x = 100 SOL`, `y = 10,000,000 TOKEN`, so `k = 1,000,000,000`. Spot price = 100 / 10,000,000 = **0.00001 SOL/token**.

You buy with **10 SOL** (ignore fees first):
- New `x = 110`; new `y = k / 110 = 9,090,909.09`
- Tokens out = 10,000,000 − 9,090,909.09 = **909,090.91**
- Average execution price = 10 / 909,090.91 = **0.000011 SOL** → you paid **10% above** the pre-trade spot price.
- New spot price = 110 / 9,090,909.09 = **0.0000121** → the price moved **+21%**.

With a **0.25% fee** (`f = 0.0025`): effective input 9.975 SOL → tokens out ≈ **907,024**, average price ≈ 0.00001103 (≈ +10.25% versus spot).

**What it's used for**
Predicting fills, slippage and price impact. Understanding why thin pools move violently, and why liquidity depth matters more than market cap.

**How to use it**
1. Get reserves from the pool account or an API (→ 10.10).
2. Plug your trade size into the formula to get tokens out and average price.
3. Compare with the quote your wallet/aggregator shows. A big gap means another route, stale data, or a token tax.
4. Set slippage tolerance just above the expected impact (→ 5.8).

**Why it's good**
It's simple, predictable and transparent. Anyone can compute their fill, and liquidity is always available (at some price).

**Why it's bad / risks**
- Large trades relative to reserves are expensive (price impact grows quickly).
- Liquidity providers suffer **impermanent loss**: when price moves, the pool rebalances against them. For a meme coin that goes to zero, LPs end up holding the worthless token.
- Predictable pricing is what makes sandwich attacks possible (→ 10.6).

**Expert notes**
- Price moves as the *square* of the reserve change: spot after/before = `((x+Δx)/x)²` (no fees). A buy of 10% of the SOL reserve moves spot ~21%.
- Fee levels vary by venue and pool type (e.g. Uniswap v2 used 0.3%; Raydium's standard AMM has used 0.25%; launchpad pools and newer designs often use different or dynamic fees ⏳).
- "Liquidity $200k" on a screener usually counts *both sides* in USD, so the SOL side is only about half.

**Related**
→ 1.9 Liquidity · → 5.3 How a DEX swap works · → 5.11 Price impact · → 10.3 Bonding curves · → 10.4 Price impact calculations

---

## 10.3 — Bonding curve math

**Level:** 🔴 Expert

**What it is**
A **bonding curve** is a formula-defined market where a contract sells (and buys back) tokens at a price set by how many have been sold. pump.fun popularised a version on Solana that is **a constant-product curve with virtual reserves**: the same `x·y=k` as 10.2, except part of the reserves are imaginary numbers used only to set the starting price.

**Virtual reserves explained**
If a pool starts with 0 SOL, `x·y=k` gives a price of zero and breaks. So the curve *pretends* to hold some SOL from the start:
- **Virtual SOL reserve** (`X`): starts at a set number (historically documented as **30 SOL** for pump.fun), none of it real.
- **Virtual token reserve** (`Y`): starts larger than the tokens actually for sale (historically ~**1,073,000,000**). Of the 1B total supply, ~**793,100,000** are sellable on the curve and ~206,900,000 are held back to seed the DEX pool at graduation.
- Trades follow `X · Y = k` on the virtual numbers. Real SOL collected = `X − X₀`.

⏳ *These parameters are from widely-cited documentation of pump.fun's original curve. Launchpads (including pump.fun) have changed fees and mechanics over time, and other launchpads (LetsBonk, Meteora's Dynamic Bonding Curve, Four.meme, etc.) use their own parameters. Read the current program state rather than assuming.*

**Worked example (using the historical parameters)**
- `k = 30 × 1,073,000,000 = 32,190,000,000`
- Starting price = 30 / 1,073,000,000 ≈ **2.796 × 10⁻⁸ SOL/token** → starting market cap (× 1B supply) ≈ **27.96 SOL**.
- **First buyer, 1 SOL:** `X = 31`, `Y = k/31 ≈ 1,038,387,097` → tokens out ≈ **34.6M** (~3.46% of supply for 1 SOL, before fees).
- **Later buyer, 1 SOL when X = 60:** `Y = 536.5M` → after buying `Y = k/61 ≈ 527.7M` → tokens out ≈ **8.8M** (~0.88%). Same SOL, about 4× fewer tokens. That's the curve rewarding early entry.
- **Graduation:** when all ~793.1M sellable tokens are sold, `Y = 279.9M`, `X = k / 279.9M ≈ 115.0` → real SOL collected ≈ **85 SOL**, and the price implies a market cap of ≈ **411 SOL**. That matches the "~85 SOL to graduate" figure often quoted for the original design.

**What it's used for**
Fair-ish, permissionless launches without anyone seeding liquidity (→ 4.5), plus automatic migration to a DEX at a threshold (→ 4.6).

**How to use it**
1. Read the curve account's current virtual reserves (explorers, launchpad APIs, or terminals show "bonding curve progress %").
2. Compute tokens out for your size with the 10.2 formula on the virtual reserves, then subtract the platform fee.
3. Progress % ≈ tokens sold / sellable tokens. Remaining SOL to graduation ≈ `X_grad − X_now`.
4. Remember that sells move you *down* the same curve.

**Why it's good**
Deterministic pricing, no rug-able LP during the curve phase, fixed supply, and an automatic DEX listing.

**Why it's bad / risks**
- The steep early curve heavily rewards whoever buys in the first slots: snipers and bundlers (→ 9.6, 9.7).
- Most tokens never graduate. Many sources have reported graduation rates around or below ~1–2% at various times ⏳ (the figure varies by period and platform).
- Graduation is a liquidity event that insiders often sell into.

**Expert notes**
- Because the curve is constant product, all of 10.2's maths (price impact, square-law moves) applies directly.
- Market cap on the curve is computed from the virtual price × total supply, not from real money invested. 85 real SOL can "support" a ~411 SOL market cap.
- Watch for **curve-phase concentration**: a few wallets holding 30%+ before graduation means the DEX phase starts with a large overhang.

**Related**
→ 4.5 pump.fun & bonding curves · → 4.6 Graduation · → 8.9 Trading the bonding curve · → 10.2 AMM math · → 13.16 pump.fun's rise

---

## 10.4 — Price impact calculations

**Level:** 🟠 Advanced

**What it is**
**Price impact** is how much *your own trade* moves the price. It differs from **slippage**, which is the gap between the quoted and executed price caused by *other* trades landing first (and which you bound with a slippage tolerance). On a constant-product pool, impact can be calculated exactly.

**Key formulas (constant product, ignoring fees)**
- **Execution impact on a buy** (average price vs pre-trade spot): `impact = Δx / x`. Equivalently, the fraction of spot value you lose is `Δx / (x + Δx)`.
- **Max buy for a target impact `p`:** `Δx = x · p` (e.g. for ≤2% average-price premium on a 100 SOL pool → ~2 SOL).
- **Spot move after a buy:** `((x+Δx)/x)² − 1`.
- **Sell proceeds:** `SOL out = x · Δy / (y + Δy)`. Fraction lost versus spot value = `Δy / (y + Δy)`.

**Worked example: the exit problem**
Pool: 100 SOL / 10,000,000 tokens (spot 0.00001 SOL). You hold **1,000,000 tokens** (worth "10 SOL" at spot).
- Sell all at once: `100 × 1,000,000 / 11,000,000 =` **9.09 SOL** → ~9.1% lost to impact (plus fees).
- Sell in two halves with no other trading: first 500k → 4.76 SOL; pool now 95.24 / 10.5M; second 500k → 95.24 × 0.5M / 11M ≈ 4.33 SOL → total ≈ **9.09 SOL**. *Splitting alone doesn't help on a static pool.* It only helps if new buyers refill the pool between your sells (or if routing spreads the trade across several pools).

**What it's used for**
Position sizing (→ 8.2), deciding whether an exit is realistic, comparing pools, and checking whether a "$5M market cap" coin can absorb your sell.

**How to use it**
1. Find the SOL-side (or quote-side) reserve of the main pool. Screener liquidity ≈ 2× this in USD.
2. Rule of thumb: keep position size ≤ ~1–2% of the quote reserve if you want low single-digit impact on exit.
3. For anything larger, compute it, or use an aggregator quote (Jupiter, 1inch) which routes across pools.
4. Add fees and any token tax on top.

**Why it's good**
It takes the guesswork out of "can I get out?" before you get in.

**Why it's bad / risks**
- Real liquidity can vanish (LP withdrawals, other sellers), so your calculation reflects *now*, not the moment you need to sell.
- Concentrated-liquidity pools (→ 10.5) don't follow the simple formula: depth depends on where liquidity sits.

**Expert notes**
- Fees compound with impact: a 1% pool fee plus 9% impact is ~10% gone.
- During crashes, everyone sells at once. Your impact estimate is the *best* case.
- Market cap ÷ quote-side liquidity is a useful fragility ratio: the higher it is, the further holders' paper value is from what can actually be withdrawn.

**Related**
→ 5.8 Slippage · → 5.11 Price impact & thin liquidity · → 5.13 How to sell properly · → 8.2 Position sizing · → 10.2 AMM math

---

## 10.5 — Concentrated liquidity & DLMM

**Level:** 🔴 Expert

**What it is**
**Concentrated liquidity** lets LPs provide liquidity only within a chosen price range instead of across all prices (0 → ∞). Used by Uniswap v3/v4, Orca Whirlpools, Raydium CLMM, PancakeSwap v3 and others.
- Prices are split into **ticks**. In Uniswap v3, price = `1.0001^tick`, so each tick is a 0.01% step.
- Within an active range, the position behaves like an `x·y=k` pool with **virtual reserves** `x_v = L/√P`, `y_v = L·√P` (where `L` is liquidity).
- **Capital efficiency:** a symmetric range `[P/r, P·r]` gives roughly `1 / (1 − 1/√r)` times the depth of full-range liquidity with the same capital. For `r = 1.1` (±~10%), that's ≈ **21×**.

**DLMM (Dynamic Liquidity Market Maker)** is Meteora's design on Solana:
- Liquidity sits in discrete **bins**. Each bin has a fixed price: `price_i = base × (1 + binStep/10,000)^i`. A bin step of 25 means each bin is 0.25% apart.
- *Inside* one bin, trades happen at a **constant price** (constant-sum), so there is zero price impact until the bin is used up. Then the price jumps to the next bin.
- **Dynamic fees:** a base fee plus a variable fee that rises with volatility ⏳.
- LPs choose **strategy shapes** (e.g. Spot, Curve, Bid-Ask) to distribute liquidity across bins.

**What it's used for**
Deeper liquidity near the current price with less capital. LPs earn fees from meme coin volatility. Single-sided positions can act like limit orders or DCA (dollar-cost averaging) sells.

**How to use it** (as a reader/trader)
1. On DexScreener, check the **pool type** (e.g. "Meteora DLMM", "Orca", "Raydium CLMM").
2. Don't assume liquidity is evenly spread. Look at the pool's liquidity distribution on the DEX's own UI.
3. For big trades, rely on aggregator quotes rather than the simple formula.
4. As an LP (advanced, high risk), choose range/bin step in line with expected volatility, and monitor positions. Out-of-range positions earn nothing.

**Why it's good**
Tighter spreads and lower impact for normal-sized trades. Fee income for active LPs. Flexible strategies.

**Why it's bad / risks**
- **Liquidity cliffs:** if most liquidity sits in a narrow band, a big move pushes price into thin territory where impact explodes.
- **Impermanent loss is amplified** in concentrated positions. With meme coins dumping 90%, an LP's quote asset gets converted into the falling token.
- Liquidity that looks big can be pulled or shifted quickly.
- More complex = more room for misunderstanding (and for exploits in less battle-tested programs).

**Expert notes**
- Single-sided DLMM positions in the token above the current price are sometimes used by teams or holders to "sell into strength". They can act as a hidden sell wall. Inspect the bins.
- Launchpads and projects have used Meteora pools (DLMM, dynamic AMM, and dynamic bonding curve products) for launches ⏳. Each has different fee and liquidity behaviour.
- Screener "liquidity" for CL pools is a valuation of deposited assets, not a promise of depth at the current price.

**Related**
→ 5.5 Major DEXs · → 10.2 AMM math · → 10.4 Price impact · → 4.9 Liquidity pools

---

## 10.6 — MEV in depth (Jito, Flashbots)

**Level:** 🔴 Expert

**What it is**
**MEV (maximal extractable value)** is profit made by choosing which transactions go into a block and in what order. Block producers, or the searchers and builders who pay them, can insert, reorder or exclude transactions.

**Main MEV types relevant to meme coins**
- **Arbitrage:** evening out prices between pools (mostly harmless, even useful).
- **Back-running:** trading right after a big trade (e.g. arbitraging the price move it caused).
- **Sandwich attack:** buy right *before* a victim's buy, let the victim buy at a worse price, sell right *after*. The victim's slippage tolerance is the attacker's profit ceiling.
- **Sniping/launch MEV:** landing in the very first block of a new pool or token.

**Sandwich illustration (defensive, so you see why slippage settings matter)**
Pool 100 SOL / 10M tokens; victim buys with 10 SOL at **5% slippage** (minimum ~863,636 tokens instead of the ~909,091 expected).
- An attacker who front-runs with ~2.72 SOL pushes the price so the victim receives *exactly* the minimum. After the victim's buy, the attacker sells their ~265k tokens for ~3.27 SOL, a gross profit of ~0.55 SOL before fees/tips. The victim effectively lost ~5% of their trade.
- With **1% slippage**, the attacker's room shrinks dramatically, and sandwiching may not be worth it.

**Solana: Jito**
- **Jito-Solana** is a widely used validator client ⏳. It accepts **bundles**: up to 5 transactions executed in order, all-or-nothing, via Jito's **block engine**, with a **tip** paid in SOL to Jito tip accounts ⏳.
- Jito shut down its public mempool stream in March 2024, citing sandwiching. Sandwiching on Solana didn't disappear: it moved to private arrangements, and the Solana Foundation has removed some validators from its delegation program over sandwich participation ⏳.
- Bundles are used for legitimate purposes (atomic multi-step trades, fast landing) *and* for bundled launches (→ 9.6, 10.7).

**Ethereum: Flashbots**
- **MEV-Boost** (built by Flashbots) separates block *building* from *proposing* (proposer-builder separation, PBS). Validators get blocks from builders through **relays**.
- **Flashbots Protect** and similar private RPCs (e.g. MEV Blocker) send your transaction privately to builders instead of the public mempool, which reduces sandwich risk ⏳.
- L2s like Base use a sequencer with no public mempool in the Ethereum sense. Ordering is mostly by priority fee, so MEV there looks different (more back-running and spam, less classic sandwiching) ⏳.

**What it's used for**
Understanding MEV explains bad fills, why "MEV protection" toggles exist, and how bundled launches work technically.

**How to use it** (defence)
1. Use the **lowest slippage that still fills** (→ 5.8). High slippage hands value to sandwichers.
2. Turn on **MEV protection** in your terminal/bot or wallet (often routes through Jito bundles or private RPCs) ⏳.
3. On Ethereum, use a private RPC (Flashbots Protect, MEV Blocker) for large swaps.
4. Avoid huge single market buys in thin pools: they're the most profitable sandwich targets.
5. Check your fills: if a buy before and a sell after your transaction from the same wallet land in the same block or slot, you were sandwiched.

**Why it's good**
Arbitrage keeps prices consistent across pools. Bundles allow atomic, reliable execution.

**Why it's bad / risks**
Sandwiching is a hidden tax on retail. Priority-fee and tip wars raise costs for everyone during hype.

**Expert notes**
- "MEV protection" on Solana is mostly about *how* and *to whom* your transaction is sent. It reduces but doesn't eliminate exposure, because it depends on which validators and relayers handle it.
- Jito tips and priority fees are different things: the priority fee goes to the validator through the protocol; the Jito tip is a separate SOL transfer inside the bundle.
- Sandwich detection: look for the same signer (or linked signers) immediately before and after you in the same slot, trading the same pool.

**Related**
→ 5.9 Priority fees & tips · → 5.10 MEV & sandwich protection · → 9.6 Bundled launches · → 10.7 Bundle detection

---

## 10.7 — Bundle detection forensics

**Level:** 🔴 Expert

**What it is**
The investigation work of finding out whether a token's early buyers are secretly one entity (→ 9.6). The goal is to estimate **true insider supply**.

**What it's used for**
Pre-buy due diligence, explaining sudden dumps, and spotting serial launchers.

**How to use it** (a forensic workflow)
1. **Find the creation transaction.** On Solscan, open the token mint → first transactions. Note the creation slot and the creator/fee payer.
2. **List buys in the creation slot and the next few slots.** Terminals and explorers show this. Record wallet, amount, slot, position in block.
3. **Check for atomic bundling.** Were the create + buys in the *same transaction* or a single Jito bundle? Look for a Jito tip transfer and consecutive transactions with linked signers.
4. **Trace funding.** For each early wallet, open its *first* incoming SOL transfer. Shared funders, the same CEX hot wallet in a tight time window, or chains (A→B→C→D) are strong links.
5. **Look for fingerprints:**
   - Identical or patterned buy sizes (e.g. 1.0, 1.0, 1.0, or 0.9871, 0.9872…)
   - Wallets created minutes before launch, with no other history
   - Same priority fee/compute unit settings, same program route
   - Rent and leftover SOL swept back to one wallet later
6. **Follow token movements.** Early wallets often **transfer** tokens to fresh wallets (not sell) to hide the link. Track transfers, not just swaps.
7. **Visualise.** Bubblemaps-style cluster maps (→ 6.7) and wallet-graph tools (Arkham, → 10.9) make links obvious.
8. **Sum the cluster** and compare it with what screeners report as "dev holdings".
9. **Check the deployer's history.** The same funding wallet behind many launches = serial launcher.

A rough, read-only starting point for step 2 (the token's earliest signatures):

```python
import requests
RPC = "https://api.mainnet-beta.solana.com"  # use your own provider key for volume ⏳
mint = "PASTE_MINT"
def rpc(method, params):
    return requests.post(RPC, json={"jsonrpc":"2.0","id":1,"method":method,"params":params}, timeout=15).json()["result"]
sigs = rpc("getSignaturesForAddress", [mint, {"limit": 1000}])  # newest first; page with "before" for older
earliest = sorted(sigs, key=lambda s: s["slot"])[:30]
for s in earliest:
    print(s["slot"], s["signature"])
```
(For older or busy tokens you must paginate back to creation. Indexed APIs (→ 10.10) or Dune (→ 10.9) are usually easier.)

**Why it's good**
It shows the real holder structure that surface metrics hide, and protects you from the commonest launchpad-era trap.

**Why it's bad / risks**
- Time-consuming. Sophisticated actors use multi-hop funding, CEX withdrawals and varied sizes to defeat detection.
- **False positives:** independent snipers also land in slot 0, and popular CEX hot wallets fund thousands of unrelated users.

**Expert notes**
- One link proves little; several independent links (funding + timing + size + later transfers) build a case.
- Automated "bundle %" metrics in terminals are heuristics. Learn to verify a few by hand so you know how far to trust them ⏳.
- After graduation, look for the same cluster adding to or exiting positions around liquidity events.

**Related**
→ 6.6 Holder distribution · → 6.7 Bubblemaps · → 6.8 Deployer history · → 9.6 Bundled launches · → 10.6 MEV & Jito

---

## 10.8 — Smart contract red flags (code review basics)

**Level:** 🔴 Expert

**What it is**
Reading a token contract's source code to find privileged or malicious functions. For EVM tokens (Solidity) this means reading the verified code on Etherscan/Basescan/BscScan. On Solana, launchpad tokens usually use the standard SPL Token program, so review there focuses on **authorities and Token-2022 extensions** rather than custom code.

**What it's used for**
Catching honeypots, hidden mints and adjustable taxes that scanners might miss (→ 9.4, 9.13).

**How to use it**
1. **Confirm the code is verified** and the compiler/version is sane.
2. **Identify the base.** Is it a standard OpenZeppelin ERC-20 import? Most risk sits in what's *added*.
3. **Search the code** for keywords: `onlyOwner`, `mint`, `_mint`, `blacklist`, `isBot`, `setFee`, `setTax`, `maxTx`, `pause`, `upgrade`, `delegatecall`, `tx.origin`, `assembly`, `excludeFromFee`.
4. **Read `_transfer` / `_update`** line by line. This is where honeypot logic hides.
5. **Check owner status.** Has `renounceOwnership()` actually been called? Are there other roles?
6. **Check for a proxy.** If it's upgradeable, who controls the upgrade?

**Patterns that should worry you (illustrative, simplified)**

```solidity
// 🚩 Uncapped fee the owner can raise to 100% → honeypot
function setSellFee(uint256 fee) external onlyOwner { sellFee = fee; }   // no require(fee <= X)

// 🚩 Blacklist: owner can stop chosen wallets from selling
mapping(address => bool) public isBot;
function setBots(address[] calldata a, bool v) external onlyOwner { for (...) isBot[a[i]] = v; }
// ...inside _transfer: require(!isBot[from], "blocked");

// 🚩 Sells revert unless sender is whitelisted
if (to == pair && !isExcluded[from]) { require(tradingOpenForSells, "no"); }

// 🚩 Hidden mint behind an innocent name
function syncRewards(uint256 amt) external onlyOwner { _mint(owner(), amt); }

// 🚩 Privileged role that survives renounceOwnership()
modifier onlyOperator() { require(msg.sender == _operator); _; }
```

**Solana checklist**
- Mint authority: should be `null` (revoked).
- Freeze authority: should be `null`.
- Token program: SPL Token or Token-2022? If Token-2022, check for **permanent delegate**, **transfer hook**, **transfer fee config**, **default account state = frozen**, **pausable** ⏳.
- Metadata: mutable or immutable? Who is the update authority?

**Why it's good**
Contract-level risk is the one risk you can rule out completely with enough skill.

**Why it's bad / risks**
- Obfuscation (assembly, misleading names, external calls to unverified contracts) can defeat casual review.
- Reviewing takes time, and meme coins move fast.

**Expert notes**
- A contract that's an exact copy of a known-bad template often has the same bytecode. Scanners compare against known scam signatures.
- Watch for **external calls inside `_transfer`** to an address the owner can change. The logic may live in a separate, unverified contract.
- If you're not confident reading code, the honest answer is to treat unverified or customised contracts as uninvestable.

**Related**
→ 4.1 Token standards · → 4.11 Authorities · → 4.12 Taxes & features · → 6.5 Safety checkers · → 9.4 Honeypots · → 9.13 Malicious contracts

---

## 10.9 — On-chain analytics (Dune, Arkham, Nansen, Flipside)

**Level:** 🟠 Advanced

**What it is**
Platforms that index blockchain data and make it queryable or visual:
- **Dune:** SQL over decoded on-chain data, with community dashboards. Has curated tables such as `dex.trades` (EVM) and `dex_solana.trades` ⏳.
- **Arkham:** entity labelling and wallet-graph visualisation ("who is this wallet?"), plus alerts.
- **Nansen:** labelled wallets ("smart money", funds, exchanges), token god mode, flows. Mostly paid ⏳.
- **Flipside:** SQL analytics and data. Its product and free-tier offering has changed over time ⏳; check what it currently offers.
- Others: Allium, Artemis, Bitquery, Solscan/Etherscan analytics, GMGN and Cielo for trader-focused tracking (→ 6.14).

**What it's used for**
Custom research: early-buyer lists, insider P&L, cross-token wallet overlap, launchpad statistics, and checking claims made by projects or influencers.

**How to use it**
1. Start with existing community dashboards on Dune (search the token or launchpad name).
2. Learn the core tables, then write simple queries. Example (verify table/column names in Dune's current schema ⏳):

```sql
-- Top buyers of a Solana token in its first 24h
SELECT trader_id,
       SUM(amount_usd)  AS usd_bought,
       MIN(block_time)  AS first_buy,
       COUNT(*)         AS buys
FROM dex_solana.trades
WHERE token_bought_mint_address = 'PASTE_MINT'
  AND block_time BETWEEN TIMESTAMP '2026-11-01 00:00' AND TIMESTAMP '2026-11-02 00:00'
GROUP BY 1
ORDER BY usd_bought DESC
LIMIT 50;
```
3. Paste interesting wallets into Arkham/Nansen to see labels and connections.
4. Save queries and dashboards for reuse; set alerts on key wallets.

**Why it's good**
You can check almost any on-chain claim yourself. Labelled data saves hours of manual tracing.

**Why it's bad / risks**
- Labels can be wrong or stale. A "smart money" tag is just someone's heuristic.
- Indexing lags (minutes to hours), so it suits research more than fast trading.
- Costs: advanced features and API access are often paid ⏳.

**Expert notes**
- Decoded tables can miss newer launchpads or DEX programs until someone adds them. Cross-check totals against an explorer.
- Wallet overlap between your target token and past rugs is one of the most powerful queries you can write.
- Arkham's intel exchange and public labelling raise privacy questions. Assume your own wallets can be labelled too (→ 2.8).

**Related**
→ 6.7 Bubblemaps · → 6.14 Smart-money tools · → 10.7 Bundle forensics · → 10.10 APIs

---

## 10.10 — APIs for data (DexScreener, Birdeye, Helius, etc.)

**Level:** 🟠 Advanced

**What it is**
Programmatic access to market and chain data, so you can build screeners, alerts and research tools.

| Provider | What you get | Access ⏳ |
|---|---|---|
| **DexScreener** | Pairs, prices, liquidity, volume, txn counts, token profiles/boosts | Public, no key; rate-limited |
| **GeckoTerminal** (CoinGecko) | DEX pools, OHLCV, trending pools | Public API with limits; paid tiers via CoinGecko |
| **Birdeye** | Token prices, OHLCV, trades, holders, wallet data (Solana + EVM) | API key (`X-API-KEY` header); tiers |
| **Helius** | Solana RPC, DAS (digital asset) API, parsed/enhanced transactions, webhooks | API key; free & paid tiers |
| **Others** | Moralis, Bitquery (GraphQL), QuickNode add-ons, Shyft, SolanaTracker, Jupiter price/quote APIs, Etherscan-family APIs | Mostly key-based |

**DexScreener public endpoints** (as documented at the time of writing; check docs.dexscreener.com ⏳):
- `GET https://api.dexscreener.com/latest/dex/tokens/{tokenAddresses}`: pairs for up to ~30 comma-separated token addresses
- `GET https://api.dexscreener.com/latest/dex/pairs/{chainId}/{pairAddresses}`
- `GET https://api.dexscreener.com/latest/dex/search?q={query}`
- `GET https://api.dexscreener.com/token-pairs/v1/{chainId}/{tokenAddress}`
- `GET https://api.dexscreener.com/token-profiles/latest/v1` and `.../token-boosts/latest/v1`
- Documented rate limits have been roughly 300 req/min for pair/search endpoints and 60 req/min for profile/boost endpoints ⏳. Don't hammer it.

**How to use it** (example)

```python
# Read-only DexScreener lookup. No API key needed. Endpoint/fields may change ⏳
import requests

def pairs_for_token(token: str):
    url = f"https://api.dexscreener.com/latest/dex/tokens/{token}"
    r = requests.get(url, timeout=10)
    r.raise_for_status()
    return r.json().get("pairs") or []

def summary(token: str):
    pairs = pairs_for_token(token)
    if not pairs:
        return "No pairs found"
    # Pick the deepest pool
    p = max(pairs, key=lambda p: (p.get("liquidity") or {}).get("usd", 0))
    liq = (p.get("liquidity") or {}).get("usd", 0)
    vol = (p.get("volume") or {}).get("h24", 0)
    tx = (p.get("txns") or {}).get("h24", {})
    return {
        "symbol": p["baseToken"]["symbol"],
        "chain/dex": f'{p["chainId"]}/{p["dexId"]}',
        "price_usd": p.get("priceUsd"),
        "liquidity_usd": liq,
        "volume_24h": vol,
        "vol_to_liq": round(vol / liq, 1) if liq else None,  # very high + flat price = wash-trading flag (→ 9.8)
        "buys_sells_24h": (tx.get("buys"), tx.get("sells")),
        "fdv": p.get("fdv"),
        "pair_created_ms": p.get("pairCreatedAt"),
    }

print(summary("PASTE_TOKEN_ADDRESS"))
```

**Why it's good**
Automation: screen hundreds of tokens against your own rules, and save time while removing emotion.

**Why it's bad / risks**
- Rate limits, outages and silent schema changes break scripts.
- Data can lag or be wrong (mislabelled pools, fake-volume tokens).
- **Never put private keys or paid API keys in code you share** or commit to public repos. Use environment variables.

**Expert notes**
- Combine sources: DexScreener for market data, Helius/RPC for raw truth, a safety API (e.g. GoPlus, RugCheck's API ⏳) for contract flags.
- Cache responses and back off on HTTP 429 (too many requests).
- If a project's numbers matter, check them against on-chain state. APIs are convenience layers, not oracles.

**Related**
→ 6.2 DexScreener · → 6.3 Birdeye/GeckoTerminal · → 10.11 Alerts & bots · → 10.12 RPC infrastructure

---

## 10.11 — Building your own alerts & bots

**Level:** 🔴 Expert

**What it is**
Custom programs that watch data (new pairs, wallet activity, price/liquidity thresholds, authority changes) and notify you, or, in the case of trading bots, act automatically.

**What it's used for**
- **Alerts:** "tell me when wallet X sells", "when liquidity drops 30%", "when a token meeting my filters appears".
- **Research bots:** logging new launches and their outcomes for your own statistics.
- **Trading bots:** automated execution. Highest risk; most people should use alerts and execute manually.

**How to use it** (an alert pipeline)
1. **Choose a data source:** polling an API (→ 10.10), RPC websocket subscriptions (`accountSubscribe`, `logsSubscribe`), webhook services (e.g. Helius webhooks ⏳), or a streaming feed (Geyser/gRPC streams via providers ⏳) for low latency.
2. **Define rules** clearly, e.g. `liquidity_usd > 50k AND vol_to_liq < 20 AND mint_revoked AND top10 < 25%`.
3. **Deduplicate & rate-limit** so you don't get spammed or banned.
4. **Deliver notifications** through Telegram, Discord webhooks, email or push.
5. **Log everything** for later review (→ 8.16).

Minimal Telegram alert (bot created via @BotFather; token kept in an environment variable):

```python
import os, requests
TG_TOKEN = os.environ["TG_BOT_TOKEN"]      # never hard-code secrets
CHAT_ID  = os.environ["TG_CHAT_ID"]

def alert(text: str):
    requests.post(f"https://api.telegram.org/bot{TG_TOKEN}/sendMessage",
                  json={"chat_id": CHAT_ID, "text": text}, timeout=10)

# e.g. in a polling loop using summary() from 10.10:
# s = summary(token)
# if s["liquidity_usd"] < last_liq * 0.7: alert(f"⚠️ {s['symbol']} liquidity down 30%+")
```

**Why it's good**
Alerts free you from watching charts all day, enforce discipline (your rules, not your mood), and catch dev sells faster.

**Why it's bad / risks**
- **Trading bots holding private keys are a big security risk.** A compromised server or dependency can drain the wallet. Use a dedicated wallet holding only what the bot needs.
- **Malicious "free bot" repos** on GitHub and Telegram are a common way to steal keys (→ 9.11). Read every line of code you run, and check dependencies.
- Bugs can trade in loops and burn funds. Always add spending caps and kill switches.
- Automated trading that manipulates prices or volume is illegal in many places (→ 10.13).

**Expert notes**
- Latency hierarchy (roughly): streaming gRPC < websockets < webhooks < polling. For *alerts*, polling every 10–30s is usually enough.
- Treat external data as untrusted input. Token names and metadata can contain malicious strings or links.
- Paper-trade (simulate) any strategy bot for weeks before giving it real funds.

**Related**
→ 2.8 Wallet architecture · → 5.7 Telegram bots · → 6.14 Wallet tracking · → 8.12 Copy trading · → 10.10 APIs · → 10.12 RPC

---

## 10.12 — RPC nodes & infrastructure

**Level:** 🟠 Advanced

**What it is**
An **RPC (remote procedure call) node** is a server that lets wallets, bots and apps read chain data and submit transactions. Every wallet and terminal uses one behind the scenes.
- **Public RPCs** (e.g. `api.mainnet-beta.solana.com`): free, heavily rate-limited, not meant for production ⏳.
- **Provider RPCs:** Helius, QuickNode, Triton, Alchemy, Chainstack, Infura, Ankr, etc. ⏳. Paid tiers bring higher limits and extra features (enhanced APIs, streaming, staked connections).
- **Your own node:** full control, but expensive. Solana nodes need high-end hardware and bandwidth; Ethereum full nodes are cheaper but still substantial, and archive nodes need far more storage.

**Key concepts**
- **Commitment levels (Solana):** `processed` (fastest, could be rolled back) → `confirmed` (voted by a supermajority) → `finalized` (rooted, safest).
- **Transaction landing:** on Solana, delivery quality matters. Providers may offer **staked connections / SWQoS** (stake-weighted quality of service), Jito bundle submission, or transaction-sending services ⏳.
- **Rate limits and credits:** providers meter calls. Heavy methods (`getProgramAccounts`) cost more.
- **Archive vs full:** historical state queries need archive data.

**What it's used for**
Reliable reads for bots and research, faster transaction landing, websockets/streaming for alerts.

**How to use it**
1. Start with a provider's free tier, then upgrade only if you hit limits.
2. Set a custom RPC in your wallet if the default is congested (many wallets allow this ⏳).
3. Keep at least one **backup RPC** for failover.
4. Use the right commitment: `confirmed` for most reads; `finalized` for anything involving money accounting.
5. Store provider keys as environment variables, not in code.

**Why it's good**
Better reliability during hype periods, when public endpoints fail. Access to richer data. Lower latency.

**Why it's bad / risks**
- **Malicious or compromised RPCs** can return false data or log your activity and IP. Use reputable providers.
- RPC providers see which addresses you query, which is a privacy consideration.
- Costs can grow quickly with heavy polling.

**Expert notes**
- Faster RPCs help, but in competitive sniping, infrastructure arms races (co-location, stake-weighted paths, bundles) usually favour professionals. Retail rarely wins pure speed contests.
- "My transaction failed" during congestion is often about priority fees or blockhash expiry, not the RPC (→ 5.9, 5.14).
- Monitor provider status pages; outages often coincide with the biggest launches.

**Related**
→ 3.13 RPCs & explorers · → 5.9 Priority fees · → 5.14 Failed transactions · → 10.6 MEV · → 10.11 Bots

---

## 10.13 — Market making & volume bots (and why they're problematic)

**Level:** 🟠 Advanced

**What it is**
- **Legitimate market making:** a firm or person quotes both buy and sell prices to provide liquidity and narrow spreads, earning the spread while taking inventory risk. On CEXs this is a normal, often contracted service. In AMMs, LPs play a similar role.
- **Volume bots / wash trading:** software or services that buy and sell a token between controlled wallets to *create the appearance* of trading activity. No real change of ownership happens. The purpose is to manipulate perception: trending ranks, volume filters, "makers" counts.
- **Grey-zone deals:** "market making" agreements where a token team lends tokens to a firm whose real job is to pump price or volume, sometimes with options structures that pay off from retail buyers.

**What it's used for**
Legitimate MM: tighter spreads, more stable markets, exchange listing requirements. Volume bots: deceiving traders and ranking algorithms into thinking a token is popular.

**How to detect it** (no instructions for running them here)
1. **Volume/liquidity ratio** very high (e.g. 50×+) with little price movement.
2. **Matched buys and sells:** similar sizes, seconds apart, often from rotating wallets funded by one source.
3. **Uniform patterns:** regular intervals, round or repeated amounts, constant trade counts per minute.
4. **Maker inflation:** huge unique-maker counts, but almost no wallets holding meaningful balances afterwards.
5. **Net flow ≈ zero:** buy volume ≈ sell volume over long periods with flat holder growth.
6. **Wallet graph:** cluster analysis shows a hub feeding and sweeping SOL from many trading wallets (→ 6.7, 10.7).
7. **Sudden drop-off:** activity stops abruptly when the bot's budget runs out.

**Legal & ethical problems**
- **Wash trading and manipulative trading are prohibited** in many jurisdictions under market-abuse, commodities, securities or fraud laws (e.g. US anti-manipulation provisions, the EU's MiCA market-abuse rules, UK rules) ⏳. Meme coins aren't exempt just because they're "for fun".
- In October 2024, US authorities announced charges in a case (often reported as "Operation Token Mirrors") in which the FBI created its own token to expose market makers offering wash-trading services; several firms and individuals were charged, and some later pleaded guilty ⏳ (see → 12.8 for details and current status).
- Ethically, fake volume is deception. It deliberately induces people to buy based on false signals, transferring their money to the manipulators.
- Buying a "volume bot package" can expose a token team to legal liability and destroys credibility once discovered.

**Why it's good**
*Legitimate* market making improves liquidity and price discovery. Wash trading has no upside for the market.

**Why it's bad / risks**
For traders: false signals, thin real liquidity, losses. For teams and operators: legal exposure, platform bans, reputational destruction.

**Expert notes**
- Some screeners and data providers try to filter wash volume, and their methods are imperfect ⏳. Build your own volume sanity checks (→ 10.10 `vol_to_liq`).
- "Volume" in your mental model should be **net, unique, organic demand**, not transaction count.
- If a project openly boasts about its "volume bot partner", treat that as an admission of manipulation.

**Related**
→ 6.10 Volume authenticity · → 9.8 Fake volume · → 11.13 Ethics & disclosure · → 12.8 Market manipulation law

---

## 10.14 — Launching a token responsibly

**Level:** 🔴 Expert

**What it is**
Guidance for creators who want to launch a meme coin *without* harming buyers or exposing themselves to avoidable legal risk. "Responsible" doesn't mean "safe investment". Meme coins remain speculative. It means honest, transparent and free of hidden advantages.

**What it's used for**
Building trust and credibility, reducing legal risk, and not contributing to the scam patterns in Section 09.

**How to use it**
1. **Get legal advice first** for your jurisdiction (→ 12.10). Rules on securities, consumer protection, financial promotions (e.g. the UK's cryptoasset promotions regime) and MiCA in the EU may apply ⏳. A US SEC staff statement in February 2025 said meme coins as described there generally aren't securities. It isn't law, and fraud and manipulation remain illegal regardless ⏳.
2. **Use a standard, audited contract or reputable launchpad**, with no custom tax, blacklist or mint functions.
3. **Revoke mint and freeze authority** (Solana) or renounce properly (EVM). Make metadata immutable if appropriate.
4. **Burn or lock LP** transparently, with a long, verifiable lock (→ 4.10).
5. **No bundling, no hidden wallets.** If you buy, buy from one disclosed wallet, publicly.
6. **Disclose all allocations:** team, marketing, KOLs, with wallet addresses. Vest them on-chain where possible.
7. **No undisclosed paid promotion.** Require promoters to label paid posts (→ 11.13).
8. **No fake volume, holders or followers** (→ 10.13).
9. **Make no promises** of returns, utility you can't deliver, or "price support".
10. **Publish a plain-language risk statement** ("this is a meme coin with no intrinsic value; it may go to zero").
11. **Keep records** for tax and legal purposes (→ 12.5).
12. Prepare a communication plan for if/when you sell. Pre-announced, rules-based selling beats surprise dumps.

**Why it's good**
It builds trust, which is the only durable asset a meme coin has. It lowers legal risk and helps the ecosystem's reputation.

**Why it's bad / risks**
- Honesty doesn't guarantee success. Most tokens still fail, and buyers may still lose money and blame you.
- Creator legal risk is real and evolving: lawsuits have targeted creators *and* promoters of failed tokens.
- Tax obligations can arise on creator fees and token sales (→ Section 12).

**Expert notes**
- The most trusted launches publish wallet addresses and a simple, verifiable rule set *before* launch, then stick to it.
- Creator-fee models (→ 4.15) can align creators with long-term volume rather than dumping. Disclose them.
- Use the launch checklist (→ 16.7) and ask a trusted, sceptical friend to red-team your plan against the 9.15 checklist.

**Related**
→ 4.8 Fair launch vs presale · → 4.10 LP burning · → 4.11 Authorities · → 11.13 Ethics · → 12.10 Legal risk for creators · → 16.7 Launch checklist

---

## 10.15 — Cross-chain & perps on meme coins

**Level:** 🔴 Expert

**What it is**
**Cross-chain meme coins:** tokens that exist on several blockchains, through bridges (wrapped versions, e.g. via Wormhole) or native multi-chain standards (e.g. Wormhole NTT, LayerZero OFT) ⏳.
**Perps (perpetual futures):** derivative contracts that track a token's price with no expiry, letting traders go **long or short with leverage**. Larger meme coins have perps on CEXs (often quoted in "1000×" units for low-priced tokens, e.g. `1000PEPE`, `1000BONK`) and on on-chain perp DEXs like Hyperliquid (which uses a `k` prefix, e.g. `kPEPE`, `kBONK`) ⏳. Some venues list **pre-launch** perps on tokens before their spot trading begins ⏳.

**Key mechanics**
- **Funding rate:** periodic payments between longs and shorts that keep the perp price near spot. Positive funding = longs pay shorts (crowded longs).
- **Leverage & liquidation:** with 10× leverage, a ~10% adverse move (less after fees/maintenance margin) wipes out your margin.
- **Open interest (OI):** total outstanding perp positions. Rising OI with price = new leverage entering.
- **Mark/oracle price:** what liquidations are based on. Usually built from spot prices across venues.

**What it's used for**
Hedging spot bags, shorting overextended memes, capital-efficient exposure, and reading market sentiment (funding/OI) for spot decisions.

**How to use it**
1. **Cross-chain:** always get the official contract address *for each chain* from the project's official channels. Bridged copies and fakes are common. Check liquidity on each chain separately; it's often fragmented.
2. **Perps as information:** watch funding, OI and liquidation data (exchange dashboards, aggregators like Coinglass ⏳) to gauge crowding.
3. **If trading perps** (high risk): use low leverage, isolated margin, a defined stop, and size so that liquidation is far beyond your invalidation point.
4. **Hedging:** shorting a perp against a spot bag locks in value without selling, but you pay funding and take on venue risk.

**Why it's good**
Shorts make price discovery more two-sided. Hedging tools exist. Perp listings often signal that a meme has "graduated" into a larger, more liquid asset tier.

**Why it's bad / risks**
- **Leverage + meme volatility = frequent liquidations.** Cascading liquidations cause wicks of tens of percent in minutes.
- **Manipulation of thin markets:** low-liquidity perps can be targeted by squeezing the spot price that the oracle tracks. Hyperliquid's JELLY incident in March 2025 is a frequently cited example of the risks around thin-market listings ⏳.
- **Bridge and wrapped-token risk:** bridges are major hack targets; a wrapped token is only as good as the bridge backing it (→ 3.10, 9.14).
- **Venue risk:** CEX and perp DEX failures, auto-deleveraging (ADL), and rule changes mid-event.

**Expert notes**
- Extremely positive funding plus rising OI and parabolic price often comes before a long squeeze. The reverse comes before short squeezes. These are tendencies, not certainties.
- A perp listing on a major venue can increase spot volatility in both directions as arbitrageurs link the markets.
- Cross-chain "expansion" announcements are sometimes used as a hype catalyst. Check whether real liquidity follows or it's just a token deployment.
- Perps are regulated differently from spot in many countries, and some venues aren't available to residents of certain jurisdictions (e.g. US, UK retail restrictions) ⏳. Check before using them.

**Related**
→ 3.8 Other chains (Hyperliquid) · → 3.10 Bridging · → 7.10 CEX listings · → 8.3 Risk management · → 9.14 Platform risk · → 12.7 Regulators

---

## Section summary — key takeaways

- **Read raw transactions**: pre/post balances (Solana) and transfer logs/selectors (EVM) are ground truth; screener labels aren't.
- **Constant product** `x·y=k`: tokens out = `y·Δx/(x+Δx)`. A buy of 10% of the quote reserve costs ~10% over spot and moves spot ~21%.
- **Bonding curves** (pump.fun-style) are constant product on **virtual reserves**. The historical parameters (30 SOL / ~1.073B tokens) imply ~85 real SOL to graduate, and parameters change over time ⏳.
- **Price impact** decides whether you can exit. On a static pool, splitting a sell doesn't reduce impact; only fresh liquidity does.
- **Concentrated liquidity/DLMM** gives deeper markets near the price but creates liquidity cliffs and amplified LP losses.
- **MEV** is real. Low slippage and MEV-protected routing are your defences. Jito bundles power both legitimate execution and bundled launches.
- **Bundle forensics**: same-slot buys + shared funding + patterned sizes + later transfers = one entity. Sum the cluster.
- **Contract review** focuses on owner powers: uncapped fees, blacklists, hidden mints, proxies, surviving roles, and Token-2022 extensions on Solana.
- **Analytics & APIs** (Dune, Arkham, DexScreener, Birdeye, Helius) let you verify claims and build alerts. Protect keys and respect rate limits ⏳.
- **Volume bots/wash trading** are detectable and widely illegal. Responsible launches are transparent, disclosed and free of hidden supply.
- **Perps and cross-chain** add leverage, liquidation, bridge and venue risk on top of meme volatility. Not financial advice.
