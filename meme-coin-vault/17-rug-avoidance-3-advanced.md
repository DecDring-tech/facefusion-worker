# 17 — Rug Avoidance Mastery · Part 3: 🟠 Advanced Patterns

> Parts 1–2 taught the core checks (authorities, liquidity, honeypots, holders, bundles, dev wallets, socials). This part covers the **patterns that pass those checks**: platform-specific tricks, hostile contract code on EVM, Token-2022 extensions on Solana, slow and "legal-looking" rugs, fake CTOs, KOL dumps, insider-heavy celebrity launches, the order flow that comes before a rug, and fake renounces and locks.
> After this part you should be able to read a token's code and authorities for hidden powers, tell a slow rug from normal selling, look at a celebrity or KOL-driven launch through its supply and wallet behaviour rather than its hype, and catch fake "safety" signals.
> This section is **defensive**. Every pattern is explained so you can recognise and avoid it, never so you can run it. Code snippets are short, simplified fragments to help you *recognise* red flags in verified source; they are not complete contracts.
> **Not financial advice.** Items marked ⏳ are time-sensitive (platform mechanics, tools, fees, thresholds) and should be checked against current sources. The reader is assumed to be UK-based.

**Contents**
- 17.17 Launchpad-specific rug patterns (pump.fun, LetsBonk, Four.meme, Base launchers)
- 17.18 EVM contract red flags: hidden mint, blacklists, tax modifiers, upgradeable proxies
- 17.19 Solana-specific risks: Token-2022 extensions (transfer hooks, permanent delegate, transfer fees)
- 17.20 Slow rugs, soft rugs & the dev who keeps selling
- 17.21 CTO traps & fake community takeovers
- 17.22 KOL-coordinated dumps & paid call groups
- 17.23 Celebrity & political launches: insider allocation analysis
- 17.24 Chart & order-flow patterns that precede rugs
- 17.25 Fake renounces, fake locks & lock-expiry tricks
- Part summary — key takeaways
- Quick-reference card

---

## 17.17 — Launchpad-specific rug patterns (pump.fun, LetsBonk, Four.meme, Base launchers)

**Level:** 🟠 Advanced

**What it is**
- Launchpads use a standard token template, so the classic code-level rugs (hidden mint, pulling the pool) are mostly designed out on the big platforms. The rugs that remain move into **distribution, timing and provenance** tricks that exploit each platform's own mechanics.
- On pump.fun-style bonding curves, no individual owns the curve liquidity. A "rug" there means insiders buying cheaply in the first slots (dev buy, bundles, sniper alts) and selling into the curve or the post-graduation pool.
- Each platform has its own fingerprint ⏳: pump.fun (Solana; 1B supply; mint and freeze authority revoked; graduates to PumpSwap), LetsBonk (Solana; built on Raydium LaunchLab; graduates to Raydium), Four.meme (BNB Chain; factory-deployed tokens; graduates to PancakeSwap), and Base launchers such as Clanker and Zora (Uniswap pools, increasingly Uniswap v4 with hooks).
- "Launchpad-specific" also covers **fake provenance**: a token made to look as if it came from a trusted factory (vanity address suffix, copied name and image, "pump.fun" in the description) that was actually deployed with custom code somewhere else.
- It also covers **platform risk**: the launchpad program or factory has its own admin keys, upgrade powers and bugs, and has been exploited before (→ 9.14).

**What it's used for**
- Knowing which rug vectors are *impossible*, *possible* or *likely* on a given platform, so your limited checking time goes where the real risk is.
- Getting rid of the false comfort of "it's a pump.fun coin, so it's safe". The template removes contract risk. It does not remove insider risk.
- Recognising each platform's moments of maximum danger: the creation slot, the last stretch of the curve, graduation, creator-fee mechanics and migration.

**How to spot & avoid it**
1. **Confirm provenance from the creating program or factory, not the address suffix.** On Solscan, open the token's creation transaction and check that it called the official launchpad program. On BscScan or Basescan, check that the official factory contract created the token ⏳ (look up current program/factory addresses in the platform's own docs).
2. **Open the creation transaction and the first 5–10 slots or blocks.** Count how many wallets bought in the same slot as creation, or inside the same Jito bundle (→ 17.10, 10.7).
3. **Compare the visible "dev buy" with the total held by wallets funded from the same source.** Terminal badges like "dev holds 0%" usually track only the creator address.
4. **Separate "dev sold" from "dev transferred".** A creator who sends tokens to fresh wallets and sells from those still shows "dev hasn't sold" on many dashboards.
5. **On curve coins, look at the top 10 holders excluding the bonding-curve account.** A coin at 60–80% curve progress with non-curve top-10 holders above ~30% is fragile (heuristic, not a law).
6. **Before graduation, estimate the overhang:** how much supply sits in wallets that bought in the first ~20–30% of the curve? That is what sells into the new pool (→ 4.6).
7. **For LetsBonk / LaunchLab tokens, read the launch configuration.** LaunchLab-based platforms can offer settings (curve parameters, creator share or vesting options) that differ from pump.fun ⏳, so don't assume pump.fun numbers.
8. **For Four.meme, confirm which template was used.** BNB-chain launchpads have offered variants beyond a plain token (for example, tokens with built-in taxes) ⏳. Run GoPlus and Honeypot.is either way.
9. **For Base launchers, identify the pool type.** If it's a Uniswap v4 pool, note the hook contract and check whether it charges extra fees, restricts swaps or has an admin who can change parameters.
10. **Search the ticker for copies** on DexScreener and on every launchpad. The "real" one is usually the oldest with the most organic holders, but that can be gamed too.
11. **Check the creator wallet's history on that platform** (GMGN or terminal "dev history" ⏳). A wallet with dozens of dead launches is farming, not building (→ 17.12).
12. **Treat any unofficial "launchpad" site as fully custom code.** An unknown curve contract may let its admin withdraw the curve's funds at any time.

**Why it's good**
- Standard templates make the most catastrophic code-level rugs rare on the major launchpads, so your attention can go to supply and behaviour.
- Platform data (curve progress, dev buy, holder lists) is uniform, so you can build repeatable per-platform checks.
- Platforms compete on visible safety features (dev-holding displays, creator-fee models that pay devs for volume rather than for dumping) ⏳.

**Why it's bad / risks / limitations**
- Insider accumulation is the default on curve launches, not the exception. Bots, bundles and the dev's alt wallets usually own a large chunk of early supply.
- Tooling lags new launchpads. A new platform often has no RugCheck or GMGN support for weeks, which is exactly when it's most abused.
- Platform admin powers are a trust assumption. Most Solana programs can be upgraded by their teams, and EVM factories may have owner functions.
- Creator-fee models can reward launching many short-lived coins and farming their volume (including wash volume) rather than building one.
- The same meme on pump.fun, LetsBonk and Four.meme splits liquidity, and buying the wrong copy is a common loss.

**Expert notes**
- **A real platform incident:** in May 2024 a former pump.fun employee used privileged access to drain roughly $1.9M of SOL held in bonding-curve contracts (pump.fun said it redeployed and compensated affected users) ⏳. "Nobody owns the curve" really means "nobody except whoever holds the admin keys".
- Four.meme reported an exploit in early 2025 tied to the migration step, where an attacker interfered with the destination PancakeSwap pool before liquidity was added; the platform paused launches ⏳. Migration is an attack surface, not just a price event.
- Vanity suffixes ("…pump", "…bonk") are cheap to grind. A four-character suffix is within reach of ordinary hardware, so an off-platform token can end in "pump". The suffix is a hint, never proof.
- Bundled buys in the same Jito bundle as the creation look like independent buyers. The giveaways are near-identical SOL amounts, a shared funding source and same-slot timing.
- Creator-fee sharing on pump.fun/PumpSwap changed incentives ⏳: a dev can now earn ongoing fees without selling, so "dev hasn't sold" carries a bit more weight than in 2024. Fee farming also rewards serial launching, though.
- On LaunchLab-based pads, how the post-migration Raydium LP is handled depends on platform config (burned, or locked with fees claimable via Raydium's Burn & Earn) ⏳. Verify it; don't assume.
- On Base, Clanker-style deployments place liquidity in a locker and share LP fees with the creator ⏳. Pulling the LP is unlikely, so the risk shifts to the creator's own token allocation (dev buy or vaulted supply) and to impersonation of whoever "asked" the bot.
- Zora content and creator coins come with a built-in creator allocation and rewards design ⏳. Read Zora's current docs for vesting terms; sales from that allocation are visible on-chain.
- Social-bot launchers (Clanker via Farcaster, X-based launch bots, Believe-style "tweet to launch") let anyone launch a coin that *mentions* a handle ⏳. A coin named after a famous account is not evidence that account launched it.
- Trending and "king of the hill" placements can be bought with volume. Treat them as attention markets, not quality signals.
- **Graduation tell:** a curve that jumps from ~50% to 100% in one or two blocks with few wallets usually means insiders pushed it over the line to sell into the new pool's first buyers.

**Worked example** (hypothetical)
- A cat meme on pump.fun shows "Dev holds 1.2%, dev hasn't sold", 78% curve progress and 420 holders.
- In the creation slot, 14 wallets bought 1.5–2.0 SOL each. All were funded 40 minutes earlier from the same exchange-withdrawal wallet, and together they hold 31% of supply.
- Non-curve top-10 holders hold 38%, and nine of those ten are in that cluster.
- A copy with the same ticker exists on LetsBonk with 90 holders, splitting attention.
- Decision: skip. The template is clean but the supply isn't, and this setup typically dumps into graduation. Anyone trading it anyway should size it as a likely zero and plan to exit before the curve completes (→ 17.28).

**Related:** → 4.5 pump.fun · → 4.6 Graduation · → 4.7 Other launchpads · → 9.6 Bundled launches · → 9.14 Platform risk · → 10.7 Bundle forensics · → 17.10 Bundle detection · → 17.12 Dev wallet forensics

---

## 17.18 — EVM contract red flags: hidden mint, blacklists, tax modifiers, upgradeable proxies

**Level:** 🟠 Advanced

**What it is**
- On EVM chains (Ethereum, Base, BNB Chain, Arbitrum and others) every ERC-20 is its own contract, so the deployer can add **any** logic to transfers, supply and permissions. This topic goes deeper than 9.13 and 10.8 into *how* hostile logic is disguised.
- The five families covered here: **hidden mint** (supply created outside `_mint`), **blacklists** (chosen wallets can't sell), **tax modifiers** (fees that can be raised after you buy), **owner-only transfer gates** (only whitelisted addresses can sell), and **upgradeable proxies** (the code you read can be swapped).
- The danger is usually in the **gap between what the function name says and what it does** ("antiBot", "syncRewards", "manualSwap"), or in **state you didn't check** (a capped function whose current value is already 99%).
- Modern OpenZeppelin (v5) routes every balance change through `_update`; older code uses `_transfer`. Hostile logic almost always lives in an override of one of these, or in `transferFrom`.
- Factory-deployed launchpad tokens on EVM (Four.meme, Clanker, Zora) mostly use fixed templates, so this topic matters most for **custom-deployed** tokens, forks and "stealth launches".

**What it's used for**
- Reading verified source before buying a custom EVM token, so you catch what automated scanners miss.
- Understanding *why* a scanner flagged something, and whether the flag is fatal or benign.
- Monitoring a held token for owner actions (tax changes, blacklisting, upgrades) after you've bought.

**Red-flag patterns to recognise (simplified, illustrative)**

```solidity
// 🚩 Hidden mint 1: innocent name, gated by a non-owner role, ordinary _mint
function syncRewards(address to, uint256 amt) external {
    require(msg.sender == _rewardsOperator, "!op");   // set by deployer, survives renounceOwnership()
    _mint(to, amt);
}

// 🚩 Hidden mint 2: writes balances directly. No Transfer event, totalSupply unchanged,
// so holder lists and supply readouts look normal until the tokens are sold
function _distribute(address to, uint256 amt) internal { _balances[to] += amt; }
```

```solidity
// 🚩 Blacklist dressed up as anti-bot protection
mapping(address => bool) private _isSniper;
function markSnipers(address[] calldata a) external onlyOwner {
    for (uint256 i; i < a.length; i++) _isSniper[a[i]] = true;   // can include ANY buyer, not just bots
}
function _update(address from, address to, uint256 v) internal override {
    require(!_isSniper[from], "anti-bot");                        // blocked wallets can never sell
    super._update(from, to, v);
}
```

```solidity
// 🚩 Adjustable tax with no ceiling
uint256 public buyTax = 3; uint256 public sellTax = 3;
function setTaxes(uint256 b, uint256 s) external onlyOwner { buyTax = b; sellTax = s; }   // no require(s <= 10)
// in _update: if (to == pair) fee = v * sellTax / 100;   // sellTax = 100 → every sell goes to the fee wallet

// 🚩 "Capped" tax whose cap is itself adjustable
function setMaxTax(uint256 m) external onlyOwner { maxTax = m; }
```

```solidity
// 🚩 Owner-only transfer gate: sells only work for excluded/whitelisted addresses
mapping(address => bool) public isExcluded;   // owner, team wallets
bool public sellsOpen;
function _update(address from, address to, uint256 v) internal override {
    if (to == pair && !isExcluded[from]) require(sellsOpen, "trading not open");
    super._update(from, to, v);
}

// 🚩 Limits that can be set to zero: nobody can sell more than maxTx
function setMaxTx(uint256 amt) external onlyOwner { maxTx = amt; }   // 0 or 1 wei = de facto honeypot
```

```solidity
// 🚩 External "guard" contract the owner can swap; tx.origin checks
IGuard public guard;
function setGuard(address g) external onlyOwner { guard = IGuard(g); }   // new logic, maybe unverified
function _update(address from, address to, uint256 v) internal override {
    guard.check(from, to, v, tx.origin);   // can revert any sell it chooses
    super._update(from, to, v);
}

// 🚩 Allowance bypass: a privileged address can move anyone's tokens
function transferFrom(address from, address to, uint256 v) public override returns (bool) {
    if (msg.sender != _ops) _spendAllowance(from, msg.sender, v);
    _transfer(from, to, v);
    return true;
}
```

```solidity
// 🚩 Upgradeable proxy: the logic you audited can be replaced
// UUPS style: upgrade authority stays with an owner EOA
function _authorizeUpgrade(address newImpl) internal override onlyOwner {}
// Transparent style: a separate ProxyAdmin contract (with its OWN owner) calls upgradeToAndCall(newImpl, data)
// EIP-1967 implementation slot: 0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc
```

**How to spot & avoid it**
1. **Is the source verified, and is it an exact match?** Unverified code is uninvestable for almost everyone. "Similar match" verification means you're reading a sibling contract, not necessarily this one.
2. **Is it a proxy?** On Etherscan-family explorers, look for "Read as Proxy / Write as Proxy" or a "this contract may be a proxy" banner. Find the implementation and the admin. A read-only tool such as Foundry's `cast storage <token> <slot>` can read the EIP-1967 slot directly.
3. **List every privileged function** from the Write Contract tab, and every modifier, not just `onlyOwner`: `onlyOperator`, `onlyDev`, `authorized[msg.sender]`, `msg.sender == marketingWallet`.
4. **Search the source** for: `_balances[`, `_update`, `_transfer`, `transferFrom`, `tx.origin`, `delegatecall`, `.call(`, `assembly`, `fee`, `tax`, `maxTx`, `maxWallet`, `bot`, `sniper`, `blacklist`, `whitelist`, `exclude`, `cooldown`, `tradingOpen`, `enableTrading`, `lock(`, `unlock(`, `_previousOwner`, `upgrade`, `initialize`.
5. **Read the sell path line by line.** Follow every branch where `to == pair` (or `to == uniswapV2Pair`). That branch is where honeypots live.
6. **Check fee caps and whether the cap can move.** A `require(fee <= 10)` is only meaningful if nothing can change `10`.
7. **Read current state, not just code.** In Read Contract, check `sellTax`, `maxTx`, `maxWallet`, `tradingOpen` and any blacklist mapping for your address. A capped setter is irrelevant if the current value is already hostile.
8. **Check whether `pair` can be changed** (`setPair`, `setAutomatedMarketMakerPair`). Re-pointing the pair variable can switch fee or gate logic on and off.
9. **Read the owner's (and operators') transaction history.** Calls to `setTaxes`, `markSnipers`, `setGuard` or `upgradeTo` after launch are live red flags.
10. **Run scanners and compare them to your own reading:** GoPlus, Token Sniffer, De.Fi scanner and Honeypot.is (which simulates a buy and sell) ⏳. Where your reading and a scanner disagree, investigate before trusting either.
11. **Look at whether real wallets have sold,** not just the simulator. Several different, unrelated sellers in recent blocks is evidence that sells currently work.
12. **If you can't explain a function, pass.** Uncertainty about code is itself a risk signal.

**Why it's good**
- EVM contract risk is *objectively checkable*: verified code and on-chain state don't lie, even when the marketing does.
- Learning about ten recurring patterns covers the large majority of hostile ERC-20s, because scam kits are reused heavily.
- Reading the owner's transaction history turns static review into live monitoring, so you see powers being *used*, not just present.

**Why it's bad / risks / limitations**
- Obfuscation works: misleading names, assembly, inherited contracts across many files and external calls to unverified code can defeat a casual read.
- Honeypot simulators can be fooled by logic that treats the simulator differently from real users, or that changes behaviour after a set time or block.
- Proxies make any audit temporary. The implementation can be upgraded minutes after you read it.
- Some legitimate tokens have small fixed taxes, anti-bot windows or pausability for real reasons, so a flag needs context, not panic.
- Reviewing takes time, and the fastest-moving coins give you the least of it.

**Expert notes**
- **Time bombs:** logic like `if (block.timestamp > launchTime + 2 hours) { ... }` or a block-number check lets a token pass every scan in the first hour and turn hostile later. Search for `block.timestamp` and `block.number` inside the sell path.
- **Simulator dodges:** conditions on `tx.origin`, `gasleft()`, `tx.gasprice`, `block.coinbase` or specific caller addresses can let sells succeed in a simulation and fail for real users. A transfer function that cares about gas price has no innocent explanation in a meme coin.
- **Direct `_balances` writes** don't emit `Transfer` events. Explorers build holder lists from events, so the minted balance stays invisible until it's moved. A wallet that sells tokens it never visibly received is the after-the-fact tell.
- **Reflection forks** (SafeMoon-style) have complex `_getValues` / `_rTotal` maths and "excluded from reward" lists. Hidden fees and owner-favouring exclusions hide in that complexity (→ 13.13).
- **Uniswap v4 hooks** move risk from the token to the pool. A perfectly clean ERC-20 traded in a v4 pool whose hook charges dynamic fees or reverts swaps can behave like a honeypot. In v4, a hook's permissions are encoded in its address, and the hook is fixed per pool, but the hook contract itself can have admin settings or be upgradeable ⏳.
- **Transparent proxies have two owners to check:** the token's `owner()` and the ProxyAdmin's owner. "Ownership renounced" on the token says nothing about who can upgrade it (→ 17.25).
- **Metamorphic contracts** (redeploying different code at the same address via CREATE2 plus `selfdestruct`) were largely killed on Ethereum by EIP-6780 in the March 2024 Dencun upgrade. Most major EVM chains adopted the same rule, but check the specific chain ⏳.
- Function *names* appear in bytecode only as 4-byte selectors, and variable names not at all. Two contracts with different-looking source can compile to near-identical bytecode, which is why scanners match against known scam bytecode.
- `delegatecall` into an address stored in a variable means "run whatever code the owner points this at, with this contract's storage". In a meme coin that is effectively unlimited power.
- Front-running bots with "anti-rug" features that try to sell before an owner's malicious transaction lands exist ⏳. They fail against private mempools (e.g. owners sending via Flashbots-style relays) and against logic already deployed, so they're a seatbelt, not a guarantee.

**Worked example** (hypothetical)
- A Base token launched via a custom deployment shows "Ownership renounced ✅", sell tax 5%, and passes Honeypot.is.
- The source shows `setTaxes` gated by `onlyOwner` (now dead), but a second function `updateFees` is gated by `msg.sender == marketingWallet`, with no ceiling.
- `marketingWallet` is a normal EOA funded by the deployer, and Read Contract shows it is still set.
- The sell branch also checks `!_isSniper[from]`, and `markSnipers` is callable by the same marketing wallet.
- Decision: skip. The renounce is cosmetic. One wallet can raise the sell tax to 100% or blacklist any buyer, and the "pass" from the simulator only describes the current state.

**Related:** → 4.12 Taxes & contract features · → 9.4 Honeypots · → 9.13 Malicious contracts · → 10.8 Smart contract red flags · → 13.12 Squid Game · → 13.13 SafeMoon · → 17.8 Honeypot detection · → 17.25 Fake renounces

---
