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

## 17.19 — Solana-specific risks: Token-2022 extensions (transfer hooks, permanent delegate, transfer fees)

**Level:** 🟠 Advanced

**What it is**
- Solana has two shared token programs. Classic **SPL Token** (`TokenkegQfeZyiNwAJbNbGKPFXCWuBvf9Ss623VQ5DA`) and **Token-2022**, also called **Token Extensions** (`TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb`). A token is a mint account owned by one of them, and nobody can add custom code to either program.
- Token-2022 adds optional **extensions**. Some live on the mint and apply to everyone. Others live on each holder's token account. They were built for legitimate uses (stablecoins, compliance, royalties, loyalty points), and several of them give the issuer powers that classic SPL never had.
- Mint extensions are chosen when the mint is created, so the *set* of extensions is essentially fixed from then on. What can change later is each extension's **settings**, if its **authority** is still live ⏳. The question is always "which extensions, and who still controls them?"
- Being on Token-2022 is **not** a red flag by itself. Some projects and launchpads use it mainly for its built-in metadata ⏳. The red flags are specific extensions plus live authorities.
- The base mint fields still exist in Token-2022: **mint authority** and **freeze authority** work exactly as in classic SPL (→ 17.6).
- **Transfer fee (TransferFeeConfig):** a built-in tax in basis points (max 10,000 = 100%) with a per-transfer **maximum fee** cap in token units. The fee is withheld in the *recipient's* token account and later collected by the **withdraw-withheld authority**.
- **Transfer-fee changes are delayed:** the **transfer-fee-config authority** can set a new rate, but it only takes effect two epochs later. An epoch is currently about two days (it varies with slot times), so that is roughly four to five days ⏳. That delay is your built-in exit window.
- **Transfer hook:** the mint names a **hook program** that Token-2022 calls on every transfer. If the hook returns an error, the transfer fails. The **hook authority** can point the mint at a different program, and the hook program may itself be upgradeable.
- **Permanent delegate:** one address with unlimited delegate rights over **every token account of this mint**. It can transfer or burn anyone's tokens at any time, with no approval from the holder. It's meant for regulated clawbacks. In a meme coin it is a kill switch on your balance.
- **Default account state:** new token accounts can start **frozen**, so the issuer (via the freeze authority) must thaw each one before it can move. With a live freeze authority this makes trading whitelist-only, which is a honeypot by design.
- **Pausable** ⏳ (a newer extension): a pause authority can halt transfers, minting and burning for everyone at once.
- **Non-transferable:** the token can't move at all ("soulbound"). Such a token can't be traded, so a "meme coin" with this extension is either broken or a display trick.
- **Interest-bearing and scaled-UI-amount** ⏳: these change the *displayed* amount in wallets without changing raw balances. They can make balances, "yield" and even market cap look different from reality.
- **Confidential transfers:** amounts are encrypted. That's legitimate for privacy, but in a meme coin it blinds holder and volume analysis. Rare in practice ⏳.
- **Metadata pointer / token metadata:** name, symbol and image stored on the mint. A live **update authority** can rename or re-image the token (bait-and-switch, impersonation).
- **Mint close authority:** lets the mint account be closed once supply is zero. Low direct risk for a trading meme coin.
- Account-level extensions such as **immutable owner**, **CPI guard** and **required memo** mostly *protect* holders, so they aren't rug signals.

**What it's used for**
- Catching Solana tokens that pass the classic "mint revoked, freeze revoked" check but still let the issuer tax, block, freeze or confiscate.
- Judging whether a Token-2022 extension is a harmless technical choice or a hidden rug lever.
- Monitoring held Token-2022 positions for pending fee changes, hook upgrades or delegate activity.

**How to spot & avoid it**
1. **Check the owner program** on the token's Solscan page (or another explorer): "Token Program" (classic) or "Token-2022 / Token Extensions" ⏳ (labels vary by explorer).
2. **If Token-2022, list every extension** shown on the explorer's extensions panel. Cross-check with RugCheck, which flags permanent delegate, transfer fee and transfer hook ⏳.
3. **For a precise, read-only view,** run the Solana CLI: `spl-token display <MINT>` prints the mint's extensions and their authorities.
4. **For every extension, write down its authority:** "none/disabled" or an address. An extension with a live authority is a power someone still holds.
5. **Transfer fee:** note the current basis points, the maximum fee and any **pending "newer" fee** with its effective epoch. Price the *maximum* possible fee into your decision, not the current one.
6. **Transfer hook:** note the hook program ID. Check on the explorer whether that program is verified, whether it is **upgradeable** (and by whom), and whether the hook authority is live.
7. **Permanent delegate:** note the delegate address, then search its history for transfers or burns from holders. Any meme coin with an active permanent delegate is a pass for most traders.
8. **Default account state:** if new accounts start frozen, confirm whether ordinary buyers have actually been able to sell. Look for successful sells from many unrelated wallets.
9. **Check metadata update authority.** Live is common and usually harmless, but it lets the token be renamed or re-imaged later.
10. **Test routing:** does Jupiter quote both a buy *and* a sell ⏳? A buy quote with no sell route, or many failed sell transactions on the explorer, points to a hook or freeze problem.
11. **Check real sells, not just quotes:** recent successful sells from several unrelated wallets are better evidence than any scanner.
12. **Apply a hard rule set,** such as: permanent delegate live = no; transfer hook with a live authority or upgradeable program = no unless independently verified; transfer fee with a live config authority = treat as up to 100% after the delay.

**Why it's good**
- Extensions are declared on-chain in a standard format, so unlike EVM code there is nothing to "read between the lines". Either the extension and its authority exist or they don't.
- The extension set is fixed at mint creation, so a clean Token-2022 mint can't later grow a permanent delegate.
- The two-epoch delay on transfer-fee changes gives holders who monitor the mint a real exit window.

**Why it's bad / risks / limitations**
- Wallets, terminals and scanners display extensions unevenly ⏳. A token can look normal in a trading UI while carrying a permanent delegate.
- Transfer hooks run arbitrary program logic. Reviewing a hook means reviewing a Solana program, which is far harder than reading a list of authorities.
- Newer extensions (pausable, scaled UI amount) may not be flagged by every scanner yet ⏳.
- DEX and aggregator support for Token-2022 varies by extension ⏳. You may be able to buy through one route and find no working route to sell.
- Withheld fees and UI-amount extensions make balances and P&L confusing, which helps scammers hide what's happening.

**Expert notes**
- **A permanent delegate reaches every token account of the mint**, including ones owned by AMM pools, lockers and vesting escrows. "Locked" or "pooled" tokens aren't safe from it either.
- **Transfer hooks can tell buys from sells.** The hook sees the source and destination accounts, so it can allow pool → wallet (buys) and reject wallet → pool (sells), or allow only whitelisted wallets.
- **The hook can't take your tokens directly.** Token-2022 passes the transfer's accounts to the hook as read-only and without signer rights. A hook's power is to *block*, not to steal; theft needs a permanent delegate or freeze tricks.
- Hooks need an extra-accounts list (a PDA tied to the mint). A misconfigured hook can make **every** transfer fail by accident. For your money the outcome is the same as a malicious one.
- The transfer fee's **maximum fee** cap means large trades may pay a lower effective percentage than small ones, until the authority raises the cap (also on the delay).
- Watch the epoch boundary: if a "newer transfer fee" appears on the mint, you have until it activates to leave. Alerts on mint-account changes are worth setting for Token-2022 holdings (→ 10.11, 17.27).
- Some AMM programs reject mints with certain extensions, so a token trading on a mainstream pool is *weak* evidence that its extensions are benign ⏳. Check the mint itself.
- A Token-2022 meme coin with only metadata extensions and all authorities revoked is, contract-wise, about as safe as a classic SPL meme coin.
- Classic Solana risks don't go away on Token-2022: mint and freeze authority, mutable metadata, LP structure (especially single-sided DLMM liquidity, → 17.23) and holder concentration still dominate real-world losses.
- Interest-bearing or scaled-UI-amount tokens can show a market cap computed from UI amounts rather than raw supply on some sites ⏳. If the maths doesn't reconcile, trust raw supply.

**Worked example** (hypothetical)
- A Solana token "MOONFROG" shows mint revoked ✅ and freeze revoked ✅ on a quick-glance badge. The owner program is Token-2022.
- `spl-token display` shows a transfer fee of 200 bps (2%) with the config authority live, a transfer hook pointing to an unverified program whose upgrade authority is the deployer, and a permanent delegate set to a wallet funded by the deployer.
- Recent sells exist, so the hook currently allows them, but the deployer can upgrade the hook to block sells or use the delegate to move anyone's tokens at will.
- A separate case: you hold a Token-2022 coin where the fee authority sets a "newer" fee of 9,900 bps effective two epochs out. Your mint-change alert fires, and you have several days to exit before every transfer loses 99%.
- Decision: skip MOONFROG outright. In the second case, exit immediately rather than waiting for the deadline, because liquidity thins fast once others notice.

**Related:** → 4.1 Token standards · → 4.11 Mint/freeze authority · → 9.13 Malicious contracts · → 10.8 Contract red flags (Solana checklist) · → 17.6 Authorities · → 17.25 Fake renounces · → 17.27 Monitoring & alerts

---

## 17.20 — Slow rugs, soft rugs & the dev who keeps selling

**Level:** 🟠 Advanced

**What it is**
- A **soft rug** is an exit by *selling tokens*, with no contract trick and no LP pull: the team simply dumps its supply into buyers. A **slow rug** stretches that over days, weeks or months while promotion continues (→ 9.3).
- "The dev who keeps selling" is the most common form: a steady drip of sells from the dev and linked wallets, often routed through fresh wallets so dashboards still show "dev holds X%".
- Variants include **treasury or marketing-wallet drains**, **LP drip** (partial removal from unlocked or concentrated-liquidity positions), **vesting-unlock dumps**, and **"V2 migration" exits** where holders are asked to swap into a new token.
- What separates normal selling from a slow rug is **proportion, transparency and concealment**. A disclosed, modest sale is profit-taking. A concealed, continuous sale timed to announcements is extraction.
- Slow rugs are dangerous because every check from Parts 1–2 can pass: authorities revoked, LP burned, no honeypot. The rug is behavioural, not technical.

**What it's used for**
- Telling ordinary insider profit-taking from systematic extraction, so you neither panic-sell on noise nor hold through a drain.
- Working out the **true float**: how much of the supply is likely to hit the market over your holding period.
- Setting objective exit triggers based on insider behaviour rather than price alone.

**How to spot & avoid it**
1. **Build an "insider set" at entry:** deployer, its funders, every wallet the deployer sent tokens to, bundle and sniper wallets linked by funding (→ 17.10–17.13), and any declared team, treasury or marketing wallets.
2. **Track net flow from the set,** not individual sells: tokens out per day as a percentage of supply, and native token (SOL/ETH/BNB) out to exchanges.
3. **Flag "transfer then sell" chains.** Tokens moved to a brand-new wallet that sells within minutes or hours is a laundered dev sell.
4. **Line up sell timestamps with announcements.** Sells clustered in the minutes after news, KOL posts, listings or trending placements are deliberate use of buy-side liquidity.
5. **Look at sell size discipline.** Many sells of similar size, each a small fraction of pool liquidity and spaced at regular intervals, is algorithmic distribution designed to limit price impact.
6. **Track the liquidity pool itself,** not just its USD value. Check whether LP tokens or concentrated-liquidity positions owned by team wallets are being withdrawn (→ 17.24).
7. **Follow the proceeds.** Repeated transfers from insider wallets to CEX deposit addresses (labelled on Arkham or explorers ⏳) usually mean cashing out.
8. **Compare vesting promises with reality.** If team tokens are "vested", find the vesting contract (Streamflow, Jupiter Lock, Sablier, UNCX and similar ⏳), read the schedule, and watch what happens at each unlock.
9. **Separate creator-fee claims from token sells.** On fee-sharing launchpads a dev may live on fees and hold tokens. That's a different (better) profile from one who sells the bag.
10. **Watch the community layer.** Slipping deadlines, fewer dev appearances, deleted roadmap items and bans for people asking about wallets often coincide with the drip.
11. **Set alerts on the insider set** (Cielo, GMGN, Arkham or your own bot ⏳) so you see sells in real time rather than in hindsight (→ 10.11).
12. **Pre-commit an exit rule,** for example: "If the insider set net-sells more than a fixed share of its holdings in 24 hours, or sells into two consecutive announcements, I cut the position."

**Why it's good**
- Slow rugs are slow. Unlike a hard rug, they leave days or weeks of visible signals for anyone tracking wallets.
- Insider net flow is measurable from public data, which turns a vague feeling ("the dev seems shady") into a number.
- Building the insider set once at entry makes ongoing monitoring cheap.

**Why it's bad / risks / limitations**
- Plausible deniability: "we sold to fund marketing" or "that's not our wallet" is hard to disprove, and legal recourse is rare.
- Insiders can hide supply across dozens of wallets, CEX accounts and OTC deals, so your insider set is always incomplete.
- False positives are real: early whales and snipers who aren't the team also sell, and misattributing them leads to bad exits.
- Loyal communities attack anyone who posts wallet evidence ("FUD"), which delays the exit for holders who listen to the chat rather than the chain.
- Sells routed through a CEX deposit show only the deposit on-chain. The actual sale is invisible.

**Expert notes**
- **Cost basis drives behaviour.** Insiders who got supply near zero are in profit at almost any price. Their rational strategy is to sell steadily for as long as buyers exist, whatever the roadmap says.
- **Absorption, not selling, moves price.** A drip is invisible while organic buying exceeds it. When organic demand fades, the same drip produces a steady bleed, so falling organic buy volume is the early warning.
- **"Buyback theatre":** a small, loudly announced dev buy or burn, while alt wallets sell many times more. Measure the net, never the announcement.
- **Burn theatre:** burning a small percentage of supply looks committed but costs little when the cluster holds far more elsewhere.
- **CEX deposits count as sells** for analysis. Treat any insider transfer to an exchange deposit address as supply leaving for the market.
- **OTC exits:** insiders may sell a block off-market to a buyer who then dumps. On-chain you see a transfer, not a sale, so watch where large transfers go next.
- **"V2" or migration announcements** are classic exit points: snapshots can be gamed, swap sites can be phishing, and the old LP can be pulled once holders move (→ 13.13 SafeMoon).
- **Creator-fee incentives** reward *volume*, not price. A dev earning a share of volume may encourage volatility and new narratives without caring where the price ends up.
- **The price fingerprint** of a slow rug is a series of lower highs on each news pump, with volume spikes that fade faster each time.
- **Consider the timescale:** a team that sells 0.2% of supply a day sells about 6% a month, without a single dramatic candle.

**Worked example** (hypothetical)
- A Solana coin sits at an $8M market cap with $600k of pool liquidity. At entry you map an insider set of nine wallets holding 12% of supply.
- Over 21 days the set's balance falls from 12% to 5.7%: about 0.3% of supply a day, in 40–80 sells of $150–$400 each, mostly in the hour after each "partnership" post.
- Over the same period, six insider wallets send a combined ~1,900 SOL to two exchange deposit addresses.
- Price is down 45%, while the Telegram calls it "an accumulation phase" and bans a member who posts the wallet list.
- Decision: this is a slow rug in progress. Your pre-committed rule ("insider set net-sells >25% of its holdings in a fortnight → exit") triggered in week two, so you exited then rather than at −45%.

**Related:** → 4.13 Dev allocations & vesting · → 6.8 Dev wallet history · → 9.3 Soft & slow rugs · → 13.13 SafeMoon · → 17.12 Dev wallet forensics · → 17.13 Cluster analysis · → 17.27 Monitoring · → 17.28 Exit protocols

---

## 17.21 — CTO traps & fake community takeovers

**Level:** 🟠 Advanced

**What it is**
- A genuine **CTO (community takeover)** is when holders take over a coin after the original dev abandons or rugs it (→ 4.14, 11.8). A **CTO trap** uses the CTO label as marketing to restart buying so that insiders or opportunists can sell.
- **Self-CTO:** the original dev visibly "abandons" (sells from the creator address), then returns as "the community" with alt wallets that still hold supply. Dashboards show "dev sold" while the same people still control a large bag.
- **Graveyard CTO:** a group quietly accumulates a dead coin near its lows, announces a "CTO", pays for listing updates and raids, then sells into the revival. You are the exit liquidity.
- **Donation or treasury CTO:** leaders ask holders to send funds to a personal wallet "for listings, boosts and marketing". Often the funds simply vanish.
- **Relaunch or migration CTO:** a new token claims to be "the real CTO" or "V2" of a coin and asks holders to swap or migrate. This is often a phishing or second-token rug.
- **Hijacked CTO:** genuine community channels get taken over (compromised admin accounts, rival groups), and the new admins push their own wallet, token or links.

**What it's used for**
- Telling a genuine revival (which can work: several well-known memes survived dev exits) from a re-packaged exit.
- Recognising when "dev sold, CTO incoming" is a sales pitch rather than an event.
- Protecting yourself from donation scams and migration phishing during takeovers.

**How to spot & avoid it**
1. **Verify the dev really exited:** check balances for the creator *and* its whole funding cluster (→ 17.12, 17.13), not just the creator address.
2. **Identify the CTO leaders' wallets.** If they post one, check it. If they won't, that's information.
3. **Check how leaders got their tokens.** Market buys (swap transactions) at various prices are healthy. Transfers from other wallets (especially the dev cluster), or accumulation shortly before the CTO announcement, are not.
4. **Measure the leaders' combined share of supply** and look for funding links to the original dev (Bubblemaps, funding-source tracing).
5. **Look for pre-announcement accumulation:** a dead coin whose volume and buys pick up days before the "CTO" announcement was probably loaded by the announcers.
6. **Treat a DexScreener "Community Takeover" update as a paid profile change, not an endorsement** ⏳. It shows someone went through the process; it doesn't prove they are honest or representative.
7. **Check any treasury:** is it a public multisig (Squads on Solana, Safe on EVM) with named or long-standing signers and visible spending? A personal wallet is not a treasury.
8. **Refuse donation requests to personal wallets,** however friendly the leader. Genuine CTOs that need money usually fundraise transparently into a multisig with public accounting.
9. **Never "migrate" or "swap to V2" through a link from chat.** Verify any new contract through several independent sources, and assume it's a scam until proven otherwise.
10. **Check account and channel history:** renamed X accounts (handle history), new Telegram admins, wiped message history, and whether the same people ran earlier CTOs (and how those ended).
11. **Judge the content:** organic memes and genuine holder enthusiasm vs paid raids, bot replies and copy-pasted shill threads (→ 17.15).

**Why it's good**
- Genuine CTOs exist and can work: with the dev's supply gone, a viral meme no longer has a dumping overhang.
- CTO claims are checkable on-chain: who holds what, how they got it, and where community money goes.
- Spotting fake CTOs early saves you from the most predictable exit-liquidity setups on revived coins.

**Why it's bad / risks / limitations**
- Nobody is accountable in a CTO. There is no company, no contract and often no real names, so promises are unenforceable.
- Leaders can be genuinely well-meaning and still unable to compete with a cluster that holds more supply than they do.
- Rival CTO factions split communities and liquidity, and each may accuse the others of being the scam.
- Wallet-linking evidence is probabilistic, so a CTO leader may be wrongly accused, or a guilty one may look clean.

**Expert notes**
- **Signals of a healthy CTO:** a broad holder base at the time of takeover, leaders who are long-term holders with modest bags *bought on market*, transparent multisig spending, and output that's mostly organic content rather than paid placement.
- **"Dev sold" can be staged.** Selling from the creator address while holding through alts lets a dev reset sentiment and come back as "the community".
- **The graveyard play follows a pattern:** accumulate cheaply, announce the CTO, refresh the listing and branding, raid, and sell into the first wave of returning buyers. It isn't always illegal, but buyers in that first wave usually lose.
- **Real CTOs rarely beg.** Most of the work is unpaid community effort. Repeated urgent requests for "listing money" or "CEX fees" are a strong warning, and paid CEX listings are themselves a separate red flag (→ 11.12).
- **Watch who controls the brand assets:** the X handle, Telegram ownership, website domain and DexScreener profile. Whoever controls those controls where buyers are sent next.
- **Migration requests are a top phishing vector.** "Swap your old tokens for V2 at this site" often leads to a drainer (→ 2.10) or to a new token the leaders hold most of.
- **A CTO doesn't fix tokenomics.** If 40% of supply sits with dormant snipers from the original launch, a CTO just gives them a second exit.
- Soliciting money with false claims about how it will be used can be **fraud**. In the UK, victims can report to Action Fraud or its replacement Report Fraud service ⏳ (→ 16.8), even though recovery is unlikely.

**Worked example** (hypothetical)
- A dog coin rugged by its dev three months ago trades at a $90k market cap. Over five days, volume rises from almost nothing to $40k a day before any public news.
- Then an X account (renamed from an old crypto-giveaway account) announces "CTO LIVE 🚀", a DexScreener profile update appears and raids begin.
- On-chain, eight wallets bought 22% of supply in the five days before the announcement, all funded from one wallet. Two of them were also early buyers in the original launch.
- The "CTO lead" asks for 30 SOL to a personal wallet for "CEX listing fees".
- Decision: avoid. This is a graveyard CTO with concentrated, pre-loaded supply and a donation ask. If you had bought, the funding links and the donation request are both exit triggers.

**Related:** → 4.14 Community takeovers · → 11.8 Running a CTO · → 11.10 DexScreener profiles · → 2.10 Wallet drainers · → 9.9 Paid shills · → 17.12 Dev wallet forensics · → 17.13 Cluster analysis · → 17.15 Social due diligence

---

## 17.22 — KOL-coordinated dumps & paid call groups

**Level:** 🟠 Advanced

**What it is**
- A **KOL-coordinated dump** is when influencers ("KOLs") hold a token they got cheaply or for free (a pre-launch allocation, tokens transferred by the team, or a buy placed before posting) and sell into the wave of followers their posts create.
- A **paid call group** is a Telegram, Discord or X community where "callers" post contract addresses. Groups may charge members subscriptions, take payment from projects, or both. Callers and inner-circle members routinely buy before the call reaches the wider audience.
- **Tiered calls** are the core mechanic: the team and insiders, then a "VIP" tier, then the public channel, then the reposting crowd. Each tier buys at a higher price and acts as exit liquidity for the tier above.
- **Undisclosed paid promotion** is unlawful in many jurisdictions, and buying before a call and selling into followers can be fraud or market manipulation (→ 12.8, 12.11). In the UK, promoting crypto without meeting the financial promotions rules can be a criminal offence (FSMA s21) ⏳.
- This topic explains these schemes so you can **recognise and avoid** them. Joining or running a coordinated pump is harmful, and can expose participants to legal liability as well as losses.

**What it's used for**
- Working out whether a call is information or an exit-liquidity request.
- Judging a KOL by what their wallets do, not by what they post.
- Avoiding the worst possible entry: the public tier of a coordinated call.

**How to spot & avoid it**
1. **Check the token's timeline before acting on any call.** If price and volume already rose sharply in the hour before the post, someone was earlier than you.
2. **Find the KOL's wallets** using KOL-tracking leaderboards (Kolscan-style sites), GMGN KOL tags and Arkham labels ⏳. Treat a self-published wallet as possibly a decoy.
3. **Check how the KOL acquired the token.** A *transfer in* (especially from the deployer or team cluster) means a free allocation. A *buy* tells you the price and timing.
4. **Compare buy time with post time.** A buy minutes or hours before posting, followed by sells within minutes of the post, is the classic front-run.
5. **Look for a pre-call cluster:** several fresh wallets buying minutes before the call often shows a VIP tier or a leak.
6. **Spot coordinated waves:** several accounts posting the same CA within a short window, with similar wording ("aped a small bag, NFA"), or accounts that post many different coins every day.
7. **Audit the track record:** take 10–20 past calls and check price 1 hour, 24 hours and 7 days later. Many KOLs show a sharp first-hour spike followed by near-total decline on most calls.
8. **Check for disclosure** ("#ad", "paid partnership", "I was paid in tokens"). If a post is plainly promotional and undisclosed, assume it was paid.
9. **Watch the KOL's wallet after the call.** Sells into the spike while the KOL posts "still holding" are decisive.
10. **Follow the money to the group:** a call group charging subscriptions *and* taking project payments is paid twice, by members and by projects that need exit liquidity.
11. **Set a personal rule,** such as never buying a public call after it has already risen by more than a fixed percentage, or never buying in the first minutes of a multi-KOL wave.

**Why it's good**
- KOL behaviour is unusually measurable: posts are timestamped and many wallets are labelled, so you can test claims against the chain.
- Track-record audits quickly separate the rare KOL with real research from the many who are paid distribution.
- Knowing the tier structure stops you from paying the highest price in someone else's distribution scheme.

**Why it's bad / risks / limitations**
- KOLs use many wallets, decoy wallets and CEX accounts, so sells can be hidden.
- Payment is usually off-chain (stablecoins to another wallet, cash, tokens via intermediaries), so proving a promotion was paid is hard.
- Community labels are sometimes wrong. Mislabelled wallets can lead to unfair accusations or false comfort.
- Enforcement is patchy and cross-border, and many callers are anonymous or offshore.
- Even honest KOL calls create a crowd of copy-trading bots, so a human acting on a call is structurally late.

**Expert notes**
- **The tier maths:** if insiders bought at a $200k market cap, the VIP tier at $500k and the public channel at $1.5M, then each public buyer pays 7.5× the insiders' entry. Insiders only need the public tier to stay a short while to exit.
- **Copy-trading and Telegram bots** auto-buy calls from tracked channels and wallets within seconds ⏳. The first candle after a big call is mostly bots, and the first sellers are often those same bots and the caller.
- **Free allocations change incentives completely.** A KOL with a zero cost basis profits from a 90% crash after their post. A disclosed, vesting allocation is less bad than undisclosed free tokens, but it's still a conflict.
- **"Rug checks" and "alpha threads" can themselves be paid.** A thread that dissects a coin's safety may be marketing.
- **Group pressure language** ("we hold together", "diamond hands", "VIP gets in first") is designed to keep followers buying and holding while callers sell.
- **On-chain sleuths** (ZachXBT and others) have published investigations into undisclosed paid promotions and caller front-running, typically by linking KOL wallets to team allocations ⏳. Searching a KOL's name together with "wallet" or "exposed" is a cheap due-diligence step.
- **Regulation is tightening:** the FCA has issued finfluencer guidance and brought criminal cases over unauthorised promotions, and US regulators have fined celebrities over undisclosed touting (→ 12.11) ⏳. That is a risk to *promoters*, not protection for buyers.
- **Participants are not safe either.** Members of coordinated pump groups can face manipulation liability, and organisers routinely front-run their own members.
- A KOL who buys meaningful size, holds through drawdowns and discloses every paid relationship is rare but does exist. The test is wallet behaviour over months, not followers.

**Worked example** (hypothetical)
- At 18:00, six KOL accounts post the same Base token within 22 minutes, all calling it "early" with similar wording.
- The token's market cap went from $180k to $640k between 17:20 and 17:55. Eleven wallets bought in that window, and nine were funded from one address the day before.
- Two of the six KOLs' labelled wallets received tokens by **transfer** from the deployer's cluster two days earlier. Neither post mentions payment.
- By 18:30 the market cap peaks at $1.9M. Between 18:05 and 18:40, the eleven early wallets and both KOL wallets sell. At 19:30 the market cap is $350k.
- Outcome: someone who bought at the first post (~$640k) was down about 45% by 19:30, and buyers near the peak lost over 80%. The pre-call cluster and the transfer-in allocations were both visible *before* the 18:00 posts.

**Related:** → 7.8 KOLs & influencers · → 9.5 Pump & dumps · → 9.9 Paid shills · → 11.7 KOL marketing · → 12.8 Market manipulation law · → 12.11 Legal risk for promoters · → 6.14 Wallet tracking · → 17.11 Sniper & insider supply

---

## 17.23 — Celebrity & political launches: insider allocation analysis

**Level:** 🟠 Advanced

**What it is**
- Tokens launched or promoted by celebrities, politicians, public figures or governments (→ 7.11, 9.10). After impersonation, the main risk is **information asymmetry**: insiders know the CA, timing, allocations and liquidity design before you do.
- **Insider allocation analysis** asks four questions: who holds the supply, under what locks; where the liquidity sits and who controls it; who earns the trading fees; and who bought in the first seconds.
- **Real, well-documented cases** show recurring structures ⏳ (details in Section 13):
  - **TRUMP** (January 2025): about 20% circulating at launch, with about 80% held by affiliated entities under multi-year unlocks (→ 13.10).
  - **MELANIA** (January 2025): fell around 90% within weeks, and on-chain analysts publicly alleged that team-linked wallets moved or sold tokens (→ 13.10).
  - **LIBRA** (February 2025): one-sided liquidity, with insider-linked wallets reportedly extracting around $100M (→ 13.11).
  - **HAWK** (December 2024): snipers and insider-linked wallets took much of the early supply (→ 13.14).
- Later 2025 launches repeated the pattern. **YZY**, a Solana token tied to Kanye West (Ye) in August 2025, was reported to allocate around 70% of supply to a Ye-linked entity, and it fell sharply after an early spike ⏳ (verify the details before relying on them).
- **"Official" only removes impersonation risk.** It says nothing about distribution, liquidity design or the promoter's obligations to buyers, which are usually none.
- The public figure is often **not the operator**. Launch agencies, advisers and market makers design the tokenomics, and analysts have linked the same operators across several celebrity and political launches (→ 13.11).

**What it's used for**
- Deciding whether a famous-name token is a fair gamble on attention or a structure built to transfer money from late buyers to insiders.
- Computing the real valuation (fully diluted, with an unlock calendar) behind a headline market cap.
- Spotting single-sided or insider-controlled liquidity before you become the other side of it.

**How to spot & avoid it**
1. **Verify the token is genuine** through several independent official channels before anything else (→ 9.10, 17.4).
2. **Read the published tokenomics:** allocation percentages, named entities, unlock schedule and any lock contract addresses. No published tokenomics is a red flag in itself.
3. **Reconcile tokenomics with the chain.** Do the top holders match the stated allocations? Are team tokens in a verifiable lock contract (e.g. Jupiter Lock or Streamflow on Solana ⏳), or just in wallets described as "locked"?
4. **For any lock, check whether it can be cancelled,** who the recipient is, and the exact schedule (→ 17.25).
5. **Compute fully diluted value (FDV)** and the monthly unlock overhang. Ask what the unlocks mean for price if demand only stays flat.
6. **Analyse the liquidity structure:** pool type (CPMM, CLMM or DLMM), who owns the LP positions, and whether the liquidity is **single-sided** (bins holding only the token, so buyers' SOL or USDC flows to the position owner) (→ 10.5, 6.9).
7. **Find out who earns the fees.** On concentrated-liquidity pools, the position owner earns trading fees, which can make insiders a lot of money even while the price falls.
8. **Examine the first seconds:** which wallets bought in the launch slot or before the public announcement? Were they funded shortly beforehand from a shared source?
9. **Identify the operators:** launch agency, adviser or market maker, and research their previous launches and outcomes.
10. **Decide on size and timing in advance.** Treat celebrity and political tokens as high-variance attention gambles. Many careful traders either avoid them or wait for the first insider wave to finish.

**Why it's good**
- Genuine celebrity attention can bring huge liquidity, and knowing the structure lets you judge whether there's any fair way to take part.
- Allocations, locks, LP ownership and first-slot buyers are all checkable on-chain within minutes.
- FDV and unlock maths gives you an objective valuation anchor in the most hype-driven corner of the market.

**Why it's bad / risks / limitations**
- The structural edge belongs to insiders: they hold the CA before you do, and the first minutes are theirs.
- Concentrated-liquidity and single-sided structures are hard for beginners to read, and some sites display them poorly ⏳.
- Legal outcomes are slow and uncertain. Lawsuits and investigations have followed several of these launches, but they rarely return money to retail buyers (→ 13.11).
- Political tokens carry extra tail risks: regulatory action, exchange delistings, ethics controversy and sudden shifts in the promoter's circumstances.
- Copycat tokens appear within seconds of any announcement, so the first CA you see may be fake.

**Expert notes**
- **Circulating market cap understates valuation** when most supply is locked. A token with 20% circulating looks five times "cheaper" on its market cap than on FDV.
- **Unlock dates are public,** so markets often weaken *before* them. Put the unlock calendar next to your holding plan.
- **Single-sided liquidity is a distribution mechanism.** If insiders deposit only tokens across a price range, every buy hands them the quote asset at increasing prices, and they can withdraw the position at any time if it isn't locked (→ 13.11).
- **Fee income misaligns incentives:** if the creator's LP positions earn fees on every trade, volatility pays them whether price rises or falls.
- **Pre-announcement buyers are the clearest insider signal.** Wallets that bought before the public post had information you didn't.
- **"Locked" or "vested" in a tweet is not a lock.** Only a lock contract you can read, with cancellation rights and recipient checked, counts.
- Government or state-linked tokens have also appeared. The Central African Republic's "CAR" token in February 2025 drew authenticity and distribution questions ⏳. Verification needs extra care when official channels are themselves the source.
- **Ask who loses if it goes to zero.** If the answer is "only the public buyers", the structure tells you who it was built for.

**Worked example** (real numbers, simplified; plus a hypothetical extension)
- **Real (TRUMP, January 2025, → 13.10):** total supply was 1B, with about 200M (20%) circulating at launch. At roughly $70 per token, circulating market cap was about 200M × $70 ≈ **$14B**.
- At the same price, FDV was 1B × $70 ≈ **$70B**, five times the headline number, with about 800M tokens due to unlock to affiliated entities over the following years.
- A buyer at the peak was effectively paying for a $70B fully diluted asset whose largest holders had zero cost basis. The token fell more than 80% from its high by spring 2025.
- **Hypothetical extension:** a celebrity token launches with 15% circulating and liquidity provided single-sided in a DLMM pool owned by the launch agency. Forty-one wallets bought in the launch slot, before the celebrity's post went live.
- Decision: avoid, or at most a tiny lottery-sized position with a hard exit plan. The structure transfers value from post-announcement buyers to the agency and the pre-post wallets.

**Related:** → 7.11 Celebrity & political tokens · → 9.10 Celebrity & impersonation scams · → 10.5 Concentrated liquidity & DLMM · → 13.10 TRUMP & MELANIA · → 13.11 LIBRA · → 13.14 HAWK TUAH · → 17.11 Insider supply · → 17.25 Fake locks

---

## 17.24 — Chart & order-flow patterns that precede rugs

**Level:** 🟠 Advanced

**What it is**
- The rug itself usually happens in one transaction or block, too fast to react to. What you *can* see are the **pre-rug patterns**: changes in liquidity, trade flow, holder behaviour and owner actions in the minutes, hours or days before.
- **Order flow** means the stream of individual buys and sells: who trades, how big, how often and in what order. It's visible in DexScreener's transactions tab, Birdeye, GMGN and explorers ⏳.
- Pre-rug patterns fall into five families: **liquidity changes**, **tape anomalies** (one-sided or robotic trading), **insider movements**, **owner or authority actions**, and **"final pump" setups**.
- No single pattern proves a rug. The value lies in **combinations**, and in acting on them before the decisive transaction.

**What it's used for**
- Early warning on coins you already hold, so you exit on evidence rather than after the candle.
- Filtering new entries: avoiding charts whose structure suggests manufactured price or pending exit.
- Calibrating alerts (→ 10.11, 17.27) on the metrics that actually move before rugs.

**How to spot & avoid it**
1. **Track pool reserves or LP supply, not USD liquidity.** In a constant-product pool, USD liquidity falls whenever price falls, but the product of reserves (k) and the LP-token supply only change when liquidity is added or removed (plus fee accrual). A drop in either means someone withdrew.
2. **Watch the liquidity-to-market-cap ratio.** A shrinking ratio while price is flat or rising suggests liquidity is being removed or price is being propped up on a thinning base.
3. **On EVM, watch for an LP-token `approve`** from the LP holder to a router. Removing liquidity through a router usually needs that approval first, so it's a short-notice warning ⏳.
4. **Read the tape for one-sidedness:** almost no sells (honeypot or hook blocking, → 17.8, 17.19), or many small buys against a few large sells (distribution into retail).
5. **Compare trade count with unique traders.** Thousands of transactions from a handful of makers is bot churn (→ 17.14).
6. **Watch for robotic price paths:** a perfect staircase with no wicks, or a price pinned flat while sell volume rises. Either suggests a bot is absorbing sells or painting the chart.
7. **Monitor top-holder and insider transfers:** movements to fresh wallets or CEX deposit addresses often happen just before sells.
8. **Watch owner and authority actions** on the explorer: tax changes, blacklist updates, proxy upgrades, Token-2022 fee or hook changes, metadata updates, new pool creation.
9. **Count failed transactions.** A rising share of failed sells on the explorer can mean a hook, blacklist or limit is biting.
10. **Be wary of the "final pump":** a sharp green move after a quiet period, often with a KOL wave or trending placement, that gives insiders the buy volume to exit into.
11. **Check for new or second pools.** A fresh pool at a different price, or liquidity moving between pools, can be the prelude to draining one of them.
12. **Mark structural danger times** on your calendar: lock expiries, vesting unlocks, graduation, and the end of an anti-bot or "trading not open" window.

**Why it's good**
- Pre-rug signals give you minutes to days of warning, which is often the difference between a small loss and a total loss.
- Most signals are public and can be automated with simple alerts on reserves, holder balances and owner transactions.
- Reading order flow also improves ordinary trading, because the same tape skills reveal distribution and absorption in non-rug coins.

**Why it's bad / risks / limitations**
- False positives are frequent: whales take profit, market makers rebalance, and LP providers move positions for ordinary reasons.
- The decisive transaction (LP pull, tax hike, mass dump) is often sent privately and executed in one block, so there may be no final warning.
- On Solana there's no public mempool to watch, and on EVM private relays hide pending transactions ⏳.
- Concentrated-liquidity and DLMM pools make liquidity harder to read, because liquidity sits in price ranges or bins rather than across the whole curve.

**Expert notes**
- **USD liquidity is a trap metric.** A coin down 50% in a constant-product pool shows roughly 30% less USD liquidity with zero withdrawals (the pool's value scales with the square root of price). Always check reserves or LP supply.
- **In DLMM or CLMM pools, liquidity above the current price is an overhead sell wall.** Single-sided token liquidity stacked just above price caps rallies and turns every pump into insider distribution.
- **Price pinned while sells rise** suggests a bot buying to defend a level, often to support an exit elsewhere. When the defence stops, price gaps down.
- **Makers versus volume:** a 24-hour volume of $2M from 150 makers is a different market from $2M from 3,000. Volume without unique participants isn't demand.
- **Insider exits often come in sequence:** the earliest snipers sell first, then bundle wallets, then the dev cluster. Seeing the first two groups leave is your signal before the third.
- **Anti-rug bots** that try to sell when they detect a hostile pending transaction exist on EVM ⏳. They help against some public-mempool rugs and do nothing against private transactions or logic that's already active.
- **Rugs cluster around liquidity events:** right after graduation, after a big KOL post, at lock expiry and after trending placements. These are the moments with the most buy volume to exit into.
- A chart with **no red candles at all** in the first hours is not strength. It's the single most common honeypot signature.
- Your exit should be **pre-planned and executable** (→ 17.28). Order-flow warnings are useless if your position is too large for the pool to absorb.

**Worked example** (hypothetical)
- An EVM token trades at $3.2M market cap. USD liquidity has fallen from $410k to $300k over six hours while price rose 8%.
- Reserves show the LP-token total supply fell 25%: someone removed a quarter of the liquidity. That pairs with a rising price, which an insider bot pinning price would produce.
- An `approve` of LP tokens to the router from the deployer appears on the explorer. Top-holder wallet #3 (linked to the deployer by funding) sends 2% of supply to a fresh wallet.
- A KOL wave starts 20 minutes later and the price jumps 40%, which looks like a "final pump" setup.
- Decision: exit into the KOL-driven buy volume. Four of five pre-rug signals are present, and the next owner transaction could remove the rest of the LP in one block.

**Related:** → 6.9 Liquidity analysis · → 6.10 Volume authenticity · → 6.11 Chart reading · → 10.2 AMM maths · → 10.5 Concentrated liquidity & DLMM · → 10.11 Alerts & bots · → 17.14 Fake volume · → 17.27 Monitoring · → 17.28 Exit protocols

---

## 17.25 — Fake renounces, fake locks & lock-expiry tricks

**Level:** 🟠 Advanced

**What it is**
- **"Renounced", "LP locked" and "LP burned"** are the three most-marketed safety claims, and therefore the three most-faked. This topic covers how each is faked, half-done or timed to expire.
- A **fake renounce** gives up one visible power while keeping another: ownership goes to an address the dev controls, a second role survives, a proxy admin remains, ownership can be reclaimed, or Token-2022 extension authorities stay live.
- A **fake lock** looks like a lock but isn't one: a screenshot, a lock of only part of the LP, a lock of the wrong pair, a custom "locker" with an escape hatch, or a cancellable vesting stream.
- A **lock-expiry trick** uses a real lock that is short, or about to expire, while the marketing talks about "locked liquidity". The dev simply waits for the date and withdraws.
- Even a genuine renounce and lock only remove **some** rug vectors. Dev and insider supply can still be sold into the pool (→ 17.20).

**What it's used for**
- Checking safety claims on-chain instead of trusting badges, screenshots or "SAFU" posts.
- Mapping exactly which powers remain after a renounce, and exactly when a lock ends.
- Planning around lock expiries and vesting unlocks rather than being surprised by them.

**Red-flag patterns to recognise (EVM, simplified, illustrative)**

```solidity
// 🚩 "Lock" that is really a temporary renounce (seen in SafeMoon-era forks)
function lock(uint256 time) public onlyOwner {
    _previousOwner = _owner; _owner = address(0);            // owner() now reads 0x0 — looks renounced
    _lockTime = block.timestamp + time;
}
function unlock() public {
    require(msg.sender == _previousOwner && block.timestamp > _lockTime);
    _owner = _previousOwner;                                  // ownership comes back
}

// 🚩 Shadow owner: owner() is zero, but a second variable keeps the power
address private _dev;                                         // set in constructor
modifier onlyDev() { require(msg.sender == _dev, "!dev"); _; }
function setFees(uint256 s) external onlyDev { sellFee = s; }

// 🚩 Home-made "locker" with an owner escape hatch
function emergencyWithdraw(address lp) external onlyOwner {
    IERC20(lp).transfer(owner(), IERC20(lp).balanceOf(address(this)));
}
```

**How to spot & avoid it**
1. **Verify an EVM renounce on-chain:** `owner()` returns `0x0000000000000000000000000000000000000000`, *and* there's an `OwnershipTransferred` event to that address in the contract's history.
2. **Check the new "owner" if it isn't zero.** Ownership "renounced" to a lookalike or vanity address, or to a contract the dev deployed, isn't renounced. Only accept the zero address or a widely known burn address, and verify every character.
3. **Search the code for surviving powers:** `_previousOwner`, `lock(`, `unlock(`, other roles (`operator`, `dev`, `marketing`, `authorized`), and functions gated by `msg.sender == someAddress` rather than `onlyOwner` (→ 17.18).
4. **Check the proxy admin separately.** If the token is upgradeable, renouncing the token's owner doesn't renounce the ProxyAdmin or UUPS upgrade authority.
5. **Check what state was frozen in by the renounce.** Read taxes, limits, exclusions and blacklist entries at the moment of renounce. A renounced contract with a 25% sell tax keeps that tax forever.
6. **On Solana, verify every authority:** mint, freeze, every Token-2022 extension authority (fee config, withdraw-withheld, hook, permanent delegate, pause) and metadata update authority. Read the mint account rather than a badge (→ 17.6, 17.19).
7. **Verify locks on-chain, from the LP side.** Find every pool for the token, then check who holds each pool's LP tokens or positions. Is it a well-known, verified locker (e.g. UNCX, Team Finance or PinkLock on EVM; Streamflow, Jupiter Lock or Raydium Burn & Earn on Solana ⏳)?
8. **Check the lock details:** the percentage of total LP supply locked, the exact pool locked, the unlock date, who can withdraw, and whether the lock can be extended, split, migrated or unlocked early.
9. **Verify burns:** LP tokens sent to the zero address or a recognised burn address, or burned outright (LP supply reduced). In concentrated-liquidity pools there may be no fungible LP token, so check who owns the position NFT or account instead.
10. **Check for second pools.** A locked main pool means little if an unlocked second pool holds significant liquidity.
11. **For locked or vested team tokens, check cancellation settings.** Vesting services can allow streams that the sender can cancel ⏳, and a cancellable "lock" is a promise, not a lock.
12. **Put every unlock date in your calendar,** and decide in advance whether you'll hold through it. If a team claims to have "extended the lock", find the extension transaction.

**Why it's good**
- Every one of these claims can be checked on-chain in minutes, so verification turns marketing into facts.
- Genuine burns and long locks on recognised lockers do remove the single fastest rug vector (pulling the pool).
- Lock and vesting schedules are public, so you can plan for the dangerous dates instead of reacting to them.

**Why it's bad / risks / limitations**
- Badges on terminals and scanners can lag, misread custom contracts, or show partial locks as "locked" ⏳.
- Lockers are contracts too, and they have had bugs: Team Finance lost roughly $15.8M in an October 2022 exploit of its migration function ⏳.
- Concentrated-liquidity pools, multiple pools and cross-chain deployments make "the LP" ambiguous, which creates room for misleading claims.
- A perfect renounce and permanent burn still leave dev and insider supply free to sell. Many of the biggest losses happen in "fully renounced, LP burned" coins.

**Expert notes**
- **Renounce timing is a tell.** Renouncing immediately after setting high taxes, populating a blacklist or excluding team wallets from limits locks in a hostile configuration permanently.
- **Burn and lock aren't equal.** A burn is permanent but gives up fee income. A lock is temporary but may keep fees. Raydium Burn & Earn-style designs lock the principal while letting the owner claim fees ⏳. Know which one you're looking at.
- **Short locks are marketing.** A 7- or 30-day lock on a coin you plan to hold for months doesn't protect you, and the price often weakens into expiry as holders anticipate a pull.
- **"Locked" can mean "locked in my own contract".** An unverified or custom locker deployed by the dev is equivalent to no lock until you've read its withdrawal functions.
- **Fake lock links:** screenshots and links to locker pages can be forged or point to a different token or pair. Navigate to the locker yourself and search by contract address.
- **Partial locks:** "LP locked ✅" might mean 5% of LP. Always compute locked or burned LP as a share of total LP supply.
- **On Solana, "renounced" is binary and readable for each authority.** The usual fake there is omission: the badge shows mint and freeze revoked and says nothing about Token-2022 extension authorities or LP positions.
- **A permanent delegate defeats token locks:** on Token-2022 mints it can move tokens out of lock escrows too (→ 17.19).
- **Ask what the lock protects.** A locked pool with 35% of supply in the dev cluster protects the pool's token side from removal, not the SOL side from being drained by sells.

**Worked example** (hypothetical)
- A BNB Chain token markets "Renounced ✅ LP locked 100% for 1 year ✅" with a screenshot.
- On-chain, `owner()` is zero, but the code contains the `lock()`/`unlock()` pattern, with `_previousOwner` set to the deployer and `_lockTime` seven days away.
- The main V2 pool's LP is 92% locked on a recognised locker until next year, but a second pool on another DEX holds about 40% of the token's total liquidity, and its LP sits in the deployer's wallet.
- A "community wallet" holding 9% of supply is in a vesting stream marked cancellable by the sender.
- Decision: avoid. Ownership comes back in seven days, a large share of liquidity can be pulled at any time, and the "locked" community tokens can be reclaimed. Every headline safety claim is technically true and practically misleading.

**Related:** → 4.10 LP burning & locking · → 4.11 Renouncing · → 9.13 Malicious contracts · → 13.13 SafeMoon · → 17.6 Authorities · → 17.7 Liquidity verification · → 17.18 EVM contract red flags · → 17.19 Token-2022

---

## Part summary — key takeaways

- On big launchpads the template is usually clean. The risk moves to **distribution, timing and provenance**, so check the creating program or factory, not the address suffix (17.17).
- "Nobody owns the curve" is only as true as the platform's admin keys, and migration steps have been exploited before (17.17).
- On EVM, hostile logic hides in `_update` / `_transfer` / `transferFrom`, in non-owner roles and in **current state**. Read the sell path and the live values, not just function names (17.18).
- Hidden mints can bypass `_mint` and events entirely. Honeypot simulators can be dodged by time bombs and caller checks (17.18).
- Proxies make any audit temporary, and the proxy admin is a separate owner from the token's `owner()` (17.18, 17.25).
- On Solana, **Token-2022 isn't a red flag. Live extension authorities are.** Permanent delegate, transfer hook and transfer-fee authority are the big three (17.19).
- Token-2022 transfer-fee changes take effect after two epochs, which is a built-in exit window if you monitor the mint (17.19).
- Slow rugs pass every technical check. Measure the **insider set's net flow** and pre-commit exit rules (17.20).
- "Dev sold" can be staged. Check the whole funding cluster before believing a CTO story (17.21).
- Real CTOs rarely beg for money to a personal wallet, and "swap to V2" links are a top phishing route (17.21).
- In paid call groups, each tier is exit liquidity for the tier above. Check KOL wallets for **transfer-in allocations** and pre-post buys (17.22).
- Celebrity and political tokens: compute **FDV and unlocks**, inspect **liquidity structure and fee recipients**, and find the pre-announcement buyers (17.23).
- Track **pool reserves or LP supply**, not USD liquidity. USD liquidity falls with price even when nobody withdraws (17.24).
- Pre-rug signals come in combinations: shrinking liquidity, one-sided tape, insider transfers, owner actions and a "final pump" (17.24).
- Renounced, locked and burned claims must be verified on-chain: zero-address owner plus event, no surviving roles, the right pool, the full LP share, a recognised locker, no cancellable streams and a known unlock date (17.25).
- No safety badge removes **supply risk**. Every topic in this part comes back to who holds the tokens and when they can sell.

## Quick-reference card

| Area | Check | Hard "no" signals |
|---|---|---|
| Launchpad provenance (17.17) | Creation tx calls the official program/factory; same-slot buyers; dev cluster % | Off-platform "pump" lookalike; same-slot cluster >~20–30% of supply; unofficial curve site |
| EVM code (17.18) | Verified exact match; proxy?; all privileged roles; sell path; live tax/limit values; owner tx history | Uncapped or movable tax; blacklist or whitelist-only sells; direct `_balances` writes; swappable external guard; EOA-controlled upgrades |
| Token-2022 (17.19) | Owner program; every extension + authority (`spl-token display`); pending fee; hook program upgradeability; sell route exists | Live permanent delegate; hook with live authority or upgradeable unverified program; default-frozen accounts; fee authority live with no plan to exit |
| Slow rug (17.20) | Insider set mapped at entry; net flow per day; CEX deposits; sells vs announcements | Transfer-then-sell chains; sells into every announcement; steady algorithmic drip |
| CTO (17.21) | Dev cluster really exited; leaders bought on market; multisig treasury | Pre-announcement accumulation; leaders funded by dev; donations to personal wallets; "migrate to V2" links |
| KOL/call groups (17.22) | Pre-call price/volume; KOL wallets; transfer-in allocations; track record | Allocations from deployer; buys minutes before posts; sells during the post; same-wording waves |
| Celebrity/political (17.23) | Genuine source; tokenomics vs chain; FDV + unlock calendar; LP ownership; fee recipient; pre-post buyers | Single-sided insider liquidity; unverifiable "locks"; heavy pre-announcement buying |
| Order flow (17.24) | Reserves/LP supply; liq/mcap ratio; makers vs txns; owner actions; failed sells | LP withdrawal + flat/rising price; LP `approve` to router; insider transfers to fresh wallets or CEX; no red candles |
| Renounce/lock (17.25) | Zero-address owner + event; surviving roles; proxy admin; every pool's LP holder; % locked; unlock date; cancellable streams | `lock()/unlock()` pattern; shadow owner; dev-deployed locker; unlocked second pool; short or expiring lock |

> **Rule of thumb:** two or more unexplained hard "no" signals = walk away. One = size as a likely zero with a pre-planned exit (→ 17.28, 17.30). None = you've removed *some* risks, not all of them. **Not financial advice.**
