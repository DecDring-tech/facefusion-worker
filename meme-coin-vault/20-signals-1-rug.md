# 20 — Rug Signals vs Moon Signals · Part 1: 🚩 Rug Signals

> A numbered library of **rug signals (R-01 onward)**: observable facts that make it more likely a coin will be rugged, drained, dumped on you, or is already being exited.
> Each signal says **what you see and where to check it**, how **strong** it is, and when it is a **false alarm**. Part 2 (M-xx) covers moon signals, Part 3 (D-xx) double-edged ones.
> This goes deeper than the red-flag lists in 9.15 and 16.2: it is the lookup table you reach for when something looks off. Defensive only: it describes how rugs look so you can avoid them.
> **No signal is proof.** Rug signals are evidence that shifts the odds. **Not financial advice.** Items marked ⏳ are time-sensitive (tools, platform mechanics, thresholds); rule-of-thumb numbers are heuristics, not laws.

**Contents**
- 20.1 How to use the signal library (strength scale, combining signals)
- 20.2 Contract & authority rug signals (R-01 → R-16)
- 20.3 Liquidity rug signals (R-17 → R-30)
- 20.4 Holder & supply rug signals (R-31 → R-44)
- 20.5 Dev & insider-wallet rug signals (R-45 → R-58)
- 20.6 Trading, chart & order-flow rug signals (R-59 → R-72)
- 20.7 Volume & data-manipulation rug signals (R-73 → R-86)
- 20.8 Social, marketing & community rug signals (R-87 → R-100)
- 20.9 Launch-context & timing rug signals (R-101 → R-114)
- Part summary — key takeaways
- Quick-reference card

---

## 20.1 — How to use the signal library (strength scale, combining signals)

**Level:** 🔵 Beginner → 🟠 Advanced

**What it is**
- A signal is a single, checkable observation (e.g. "freeze authority is still active") paired with a judgement of how much it should worry you; it is not an opinion about the coin as a whole.
- Every rug signal in this file has an ID (R-01, R-02…), a short name, the place you check it (explorer, safety checker, terminal, socials), a strength rating, and the situations where it misleads you.
- The library is organised by *where the evidence lives*: the contract (20.2), the pool (20.3), the holder list (20.4), the dev's wallets (20.5), the chart and trade feed (20.6), the volume and data layer (20.7), the social layer (20.8), and the launch context (20.9).
- It complements, rather than replaces, the step-by-step procedures in Section 17 (→ 17.5, 17.10, 17.26) and the fast checklists in Section 16 (→ 16.1, 16.2).

**The strength scale (rug signals)**
- ⚪ **Weak** — common in honest coins too; on its own it should change nothing, but it is worth noting because weak signals stack.
- 🟡 **Moderate** — meaningfully more common in rugs than in honest coins; one or two should make you size smaller and check harder.
- 🟠 **Strong** — a real, specific mechanism for taking your money exists or is visibly being used; needs a convincing innocent explanation before you buy.
- 🔴 **Deal-breaker** — the mechanism for a rug is live and uncontrolled, or a rug is visibly in progress; the default action is "do not buy / exit", whatever the upside looks like.
- The rating describes the signal *in isolation for a typical small-cap meme coin*; context can move it up or down a notch, and each table's "False alarm when…" column tells you when to move it down.

**What it's used for**
- Pre-buy screening: running down the relevant tables before you commit money, so nothing obvious is missed under FOMO.
- Position monitoring: re-checking the dynamic signals (holders, dev wallet, liquidity, socials) on coins you already hold, because many signals only appear after launch.
- Post-mortems: matching a rug you experienced against the IDs so you learn which signals you ignored (→ 17.29).
- Building your own scoring model, where each signal becomes an input with a weight (→ 17.26).

**How to use it**
1. Start with the deal-breakers: scan every 🔴 signal relevant to the chain (Solana vs EVM) first; if any is present and unexplained, stop there.
2. Then check the 🟠 signals in 20.2–20.5, because contract, liquidity, holder and dev evidence is the hardest to fake and the most predictive.
3. Only after that look at chart, volume, social and timing signals (20.6–20.9), which are noisier and easier to misread.
4. For each signal you find, read its "False alarm when…" column honestly and write down whether the innocent explanation actually applies.
5. Group signals that describe the same underlying fact (e.g. bundled buys, top-10 concentration and shared funding are often one insider cluster) and count the group once, at the strength of its strongest member.
6. Add up what is left using a simple heuristic tally, for example ⚪ = 1, 🟡 = 2, 🟠 = 4, and treat any unexplained 🔴 as an automatic "no" rather than a number.
7. Set your own action thresholds in advance (e.g. tally ≥ 6 → skip; 3–5 → only a small, pre-sized "lottery" position; < 3 → proceed with normal sizing) and do not renegotiate them mid-trade (→ 14.10).
8. Re-run the dynamic signals on a schedule while you hold, and immediately when price or liquidity moves sharply (→ 17.27).

**Why it's good**
- It turns vague unease ("something feels off") into named, checkable items that you can verify in minutes.
- The false-alarm column protects you from the opposite mistake: rejecting every coin because one scanner flag looked scary.
- Shared IDs make it easy to keep a journal, compare coins, and talk precisely with other traders ("it hits R-18 and R-34").
- Separating static signals (contract) from dynamic ones (wallets, flows) reminds you that a coin that was clean at entry can turn dirty later.

**Why it's bad / risks / limitations**
- No list is complete: scammers adapt to whatever checkers and lists look for, so a coin with zero signals can still rug (→ 17.31).
- The tally weights are heuristics invented for usability, not measured probabilities; treat them as a discipline tool, not a calculator.
- Signals are correlated, so naive adding double-counts: one insider cluster can light up a dozen rows across 20.4, 20.5 and 20.7.
- Data sources disagree and lag: terminals mislabel wallets, safety checkers miss new token-extension tricks, and holder counts can be gamed (20.7).
- Using the library slowly can mean missing fast moves; that is an acceptable cost, because the catastrophic loss is the one you cannot recover from.

**Expert notes**
- Think in likelihood ratios rather than verdicts: a good signal is one that is far more common in rugs than in honest coins, which is why "anonymous dev" (very common in both) is weak and "LP in an EOA" is strong.
- The base rate matters: most newly launched meme coins fail or are abandoned (→ 7.13, 18.1), so the starting assumption for a fresh launch is already "probably goes to zero"; signals tell you whether it is likely to go to zero *by theft*.
- Deal-breakers are asymmetric: no number of moon signals (Part 2) offsets a live mint authority, a permanent delegate or a dev holding unlocked LP, because the downside is total and instant.
- Static signals (code, authorities) can usually be verified with near-certainty; behavioural signals (wallet links, social bots) are inferences and deserve more humility.
- Timing changes meaning: the same dev sell is routine at day 30 after a 50x and alarming in minute 3 at a $20k market cap.
- On launchpads that enforce rules in the program (fixed supply, revoked authorities, protocol-handled liquidity ⏳), most contract and liquidity signals are pre-cleared and the risk shifts almost entirely to holders, insiders and dumping (→ 17.17).
- When signals conflict, trust on-chain facts over social claims, and recent behaviour over old reputation.
- Keep a personal "false alarm" log; if a signal you rate 🟠 keeps turning out innocent in your niche, downgrade it for yourself, and vice versa.

**Worked example (hypothetical)**
- A Solana token you are considering shows: freeze authority revoked, mint revoked, LP burned (contract and liquidity look clean).
- The holder list shows 22 wallets that bought in the same slot as creation and together hold ~35% (R-33, 🔴 bundle), funded from one wallet (R-35) and showing up as one cluster on Bubblemaps.
- Those are one fact, so they count once, as a deal-breaker; the clean contract does not rescue it, because the rug path here is simply "the cluster dumps" (→ 9.6).
- A second token shows only an anonymous dev (⚪), a template website (⚪) and a paid DexScreener profile (⚪): tally 3, so by the example thresholds it is tradable with small size, while still unproven.

**Related**
→ 9.15 Master red-flag checklist · → 16.2 60-second rug check · → 17.5 Reading safety-checker reports · → 17.26 Rug-risk scoring model · → 17.30 Probabilistic thinking · → 20.10 Moon-signal scale (Part 2)

---

## 20.2 — Contract & authority rug signals

**Level:** 🔵 Beginner → 🔴 Expert

**What it is**
- The signals that live in the token's code (EVM) or in its mint account and extensions (Solana): who can create more tokens, freeze wallets, move balances, change taxes, or replace the code.
- These are *capability* signals: they show that a mechanism for theft exists, not that it has been used yet.
- On Solana the key fields are the mint account's `mint_authority` and `freeze_authority`, the metadata `update_authority`, and any Token-2022 extensions (→ 19.3, 19.14).
- On EVM chains (Ethereum, Base, BNB Chain) the key questions are whether source code is verified, who the owner/admin is, what privileged functions exist, and whether the contract sits behind an upgradeable proxy (→ 19.15, 19.21).

**What it's used for**
- The fastest hard filter: most contract signals can be checked in under a minute with a safety checker plus the explorer.
- Catching honeypots and hidden-tax traps that no amount of chart or social analysis would reveal (→ 9.4, 9.13).
- Re-checking after launch, because "owner can change fees" is harmless on day one and fatal on day three.

**How to use it**
1. Copy the contract address from an official source and confirm it on the explorer (→ 17.4).
2. Run at least two checkers suited to the chain: RugCheck on Solana; Honeypot.is, GoPlus or Token Sniffer on EVM (⏳ line-ups change).
3. On Solana, open the mint on Solscan/Solana Explorer and read the authorities yourself; note whether the program is the classic SPL Token program or Token-2022, and list any extensions.
4. On EVM, open the Contract tab: confirm "verified", check whether it is a proxy ("Read as Proxy" on Etherscan-style explorers), and read the owner/admin address.
5. Search the verified code for privileged functions (`onlyOwner`, role checks) that change fees, limits, blacklists, balances, trading status or supply.
6. For every setter, look for a hard cap in code (e.g. `require(newFee <= 10)`); an uncapped setter is a loaded gun regardless of the current value.
7. Simulate a sell (Honeypot.is or the terminal's simulator) and compare quoted buy vs sell tax.
8. Re-check owner actions on the explorer's transaction list for the contract (calls to setters, upgrades, role grants) while you hold.

**Why it's good**
- Contract facts are binary and verifiable: either the authority is `null` or it is not, which removes guesswork.
- Many of the most brutal losses (honeypots, infinite mint, permanent-delegate drains) are visible here before you buy.
- Launchpad tokens with program-enforced settings let you skip most of these checks quickly, saving time for holder analysis.

**Why it's bad / risks / limitations**
- A clean contract only removes the *technical* rug; insiders can still dump supply they hold, which is the most common rug today (→ 20.4, 20.5).
- Checkers rely on pattern matching; novel obfuscation, external fee-logic contracts and new Token-2022 extensions can slip past them (→ 17.19).
- "Renounced" can be fake: ownership can be renounced while a second role, a hidden owner variable or a proxy admin keeps control (→ 17.25).
- Unverified EVM code means you cannot know what it does at all; decompiled bytecode is hard to read and easy to misjudge.
- Honeypot simulations test one wallet at one moment; whitelists, time-delayed taxes or per-wallet limits can make a simulation pass while real holders cannot sell.

**Expert notes**
- On Solana, an active mint authority does not need malicious code: the holder of that key can simply mint and sell into the pool, which is why it is a deal-breaker for meme coins.
- Freeze authority lets the holder freeze individual token accounts, which in practice stops you from selling; legitimate uses exist (regulated stablecoins) but almost never for a meme coin.
- Token-2022 `PermanentDelegate` gives one address unlimited transfer/burn rights over every holder's balance; for a meme coin there is essentially no innocent reason for it.
- Token-2022 `DefaultAccountState` set to *Frozen* means new holder accounts start frozen until someone thaws them, an elegant way to build a honeypot.
- Transfer hooks call an external program on every transfer; whoever controls or can upgrade that program controls whether transfers succeed.
- Newer extensions (e.g. pausable or scaled-UI-amount style extensions ⏳) can change transferability or displayed balances; if a checker shows an extension you do not recognise, look it up before buying.
- On EVM, the most common honeypot pattern is not a missing `sell` function but a condition inside `_transfer` (a blacklist, a max-sell, a tax that only applies when sending to the pair) that the owner can toggle.
- A contract that reads fees or permissions from an external, changeable contract is effectively upgradeable even if it is not a proxy.
- Proxy contracts are normal in serious DeFi; in a meme coin they mainly mean "the code you just read can be replaced", so check who holds the admin key and whether there is a timelock.

**Worked example (hypothetical)**
- A Base token's code is verified and ownership is renounced, which looks clean at first glance.
- Reading the code shows a `marketingWallet` role with its own modifier that can call `setSellFee(uint256)` with no upper bound (R-09), and the role is held by an EOA (R-13, fake renounce).
- The sell simulation currently shows 4% tax, so the checker scores it as fine.
- The right reading is 🔴: the mechanism to make it a honeypot exists, is uncapped, and is in the hands of an anonymous wallet; the current 4% is irrelevant.

**Signal table**

| ID | Signal | What you see & where to check | Strength | False alarm when… |
|---|---|---|---|---|
| R-01 | Mint authority active (Solana) | `mint_authority` not null on the mint account (Solscan/Explorer, RugCheck "Mint authority enabled") | 🔴 | A documented, non-meme project mints on a published schedule, or the token is still inside a launchpad flow that revokes it automatically ⏳ (verify after launch) |
| R-02 | Freeze authority active (Solana) | `freeze_authority` not null (RugCheck, Solscan mint page) | 🔴 | Regulated/stablecoin-style assets with a disclosed compliance reason; essentially never valid for a meme coin |
| R-03 | Token-2022 permanent delegate | `PermanentDelegate` extension present (Solscan token extensions, RugCheck) | 🔴 | Almost never for memes; some compliance/RWA tokens use it openly |
| R-04 | Default account state = Frozen | Token-2022 `DefaultAccountState` extension set to Frozen | 🔴 | Permissioned/KYC tokens that explain the thaw process publicly |
| R-05 | Unknown or upgradeable transfer hook | `TransferHook` extension pointing to a program that is unverified or has an upgrade authority | 🟠 | Hook program is immutable, verified and its logic is public and harmless (e.g. royalty-style accounting) |
| R-06 | Transfer-fee extension with live authority | `TransferFeeConfig` with high fee or a fee-config / withdraw-withheld authority still set | 🟠 | Fee is small, disclosed, and the config authority is revoked |
| R-07 | Mutable metadata | Metadata `update_authority` retained / "mutable metadata" flag (RugCheck) | ⚪ | Very common on honest coins; matters more if combined with other signals (used to rebrand after a rug or impersonate) |
| R-08 | Unverified EVM source code | Explorer shows bytecode only, no "Contract Source Code Verified" | 🔴 | Brand-new deploy where verification is minutes away; re-check before buying, never buy blind |
| R-09 | Uncapped tax/fee setter | `setFee`/`setTaxes`-style function with no `require(fee <= cap)` (read code; GoPlus "tax modifiable") | 🔴 | Owner is truly renounced/timelocked and no other role can call it (verify, see R-13) |
| R-10 | Blacklist / bot-list function | Owner can add arbitrary addresses to a blocklist that blocks transfers (GoPlus "blacklist", code search) | 🟠 | Anti-bot list that is time-limited in code (auto-disables after N blocks) and can no longer be called |
| R-11 | Hidden mint / balance-edit function | Function that writes to balances or `totalSupply` outside normal transfer/mint (code review, Token Sniffer) | 🔴 | Disclosed, capped emission schedule in a non-meme project; rare for memes |
| R-12 | Trading switch or pause | `enableTrading`/`pause` controlled by owner (GoPlus "trading cooldown"/"can pause") | 🟡 | Switch is one-way (can only turn on, never off) and has already been flipped |
| R-13 | Fake or partial renounce | `owner()` = zero address but another role, hidden owner variable or `tx.origin` check retains power (GoPlus "hidden owner", code) | 🔴 | Remaining role is a published multisig/timelock with only harmless powers |
| R-14 | Upgradeable proxy with EOA admin | Contract is a proxy (EIP-1967 slots, "Read as Proxy") and admin is a single wallet with no timelock | 🟠 | Admin is a known team multisig plus timelock, with upgrades announced in advance |
| R-15 | Sell simulation fails or sell tax ≫ buy tax | Honeypot.is / terminal simulator shows revert, or sell tax far above buy tax | 🔴 | Simulator temporarily failing on a new chain/pool; retry with a second tool and a tiny real test sell |
| R-16 | Adjustable max-tx / max-wallet | Owner can set max transaction or wallet size to tiny values (code, GoPlus "anti-whale modifiable") | 🟡 | Limits are fixed in code or only removable (can be raised but never lowered) |

**Related**
→ 4.11 Mint & freeze authority · → 4.12 Taxes & contract features · → 9.4 Honeypots · → 9.13 Malicious contracts · → 10.8 Smart contract red flags · → 17.6 Verifying authorities · → 17.18 EVM contract red flags · → 17.19 Token-2022 risks · → 19.14 SPL Token & Token-2022 · → 19.21 Proxies

---

## 20.3 — Liquidity rug signals

**Level:** 🔵 Beginner → 🟠 Advanced

**What it is**
- Signals about the pool you trade against: who owns the liquidity, whether it can be withdrawn, how deep it is relative to market cap, and whether it is moving.
- The classic "hard rug" is a liquidity pull: whoever controls the LP position removes it, taking the paired SOL/ETH/BNB and leaving holders with tokens nobody can buy (→ 9.2).
- Liquidity ownership is represented differently per pool type: fungible LP tokens on constant-product pools (Uniswap V2-style, Raydium AMM, PumpSwap ⏳), position NFTs on concentrated-liquidity pools (Uniswap V3/V4), and position accounts on Solana CLMM/DLMM pools (→ 19.10, 19.18).
- "Burned" means the LP tokens were destroyed or sent to an unspendable address; "locked" means a locker contract holds them until a date; "unlocked" means a normal wallet can withdraw at will (→ 4.10, 17.7).

**What it's used for**
- Deciding whether a hard rug is mechanically possible right now, and if not, when it becomes possible (lock expiry).
- Estimating how badly you can be hurt by a large sell even without a rug, through price impact on thin liquidity (→ 5.11, 10.4).
- Spotting a rug in progress: liquidity falling faster than price explains is often the first visible sign.

**How to use it**
1. On DexScreener/Birdeye/GeckoTerminal, list *all* pools for the token, not just the top one; note pool type and DEX for each (⏳ UI details change).
2. For the main pool, check the safety checker's LP status (burned %, locked %, unlocked %) and then verify on the explorer which address holds the LP tokens or position.
3. If locked, open the locker record and note the unlock date, the amount locked versus total, and who can withdraw at unlock.
4. If it is a concentrated-liquidity or DLMM pool, find who owns the position(s) and whether those positions are locked or permanently held; "LP burned" labels from V2-style logic may not apply.
5. Compute liquidity / market cap as a rough depth check and compare against similar coins at the same stage (heuristic, see table).
6. Read the pool's recent events for remove-liquidity transactions and their sender.
7. While holding, set an alert on liquidity drops (many terminals and bots support this ⏳) and on lock-expiry dates (→ 17.27).

**Why it's good**
- LP ownership is fully on-chain and verifiable, so the most obvious rug path can be ruled in or out with certainty.
- Liquidity depth tells you in advance how much you can sell without crashing your own exit, which matters even for honest coins.
- Lock dates convert vague risk into a calendar: you know exactly when the next danger window opens.

**Why it's bad / risks / limitations**
- Burned or locked liquidity removes only one rug path; the team can still dump tokens into that liquidity, draining the SOL/ETH side just as effectively (→ 9.3).
- Lockers are contracts too: some have had owner functions, migration functions or bugs, and an obscure locker deserves the same scrutiny as the token (→ 17.25).
- Concentrated-liquidity positions can be placed so that a single price move converts them almost entirely to the meme token, leaving very little real exit liquidity even without a withdrawal.
- Liquidity figures on aggregators can include stale pools, incorrectly priced quote assets or the bonding curve itself, so the headline number may not be what you can actually sell into.
- A small "partial pull" is easy to miss; scammers sometimes remove liquidity gradually to avoid alerts.

**Expert notes**
- On launchpads where the protocol migrates liquidity and handles the LP (e.g. pump.fun graduation to PumpSwap ⏳), the dev typically never holds LP, so R-17–R-21 are usually pre-cleared; check that the pool you are looking at is actually the official migrated pool.
- Pre-graduation launchpad tokens have no LP at all; the bonding-curve program holds the reserves, so the liquidity risk is not a pull but dumping into the curve (→ 10.3, 18.9).
- A "burn" on Uniswap V3/V4 means sending the position NFT to an unspendable address; check it went to a real burn address and not to an EOA with a burn-like vanity name.
- Fees earned by burned or locked positions may still be claimable by someone; that is not a rug by itself, but it tells you who profits from volume, which matters when judging wash trading (20.7).
- A second pool with unlocked LP, paired against an obscure token, lets a dev drain value through arbitrage even while the main pool looks safe.
- If the quote asset is a token the team controls (instead of SOL, WETH, WBNB, USDC), the "liquidity" can be worthless: they can mint or dump the quote asset.
- A sudden liquidity *increase* from an unknown wallet just before a marketing push can be set-up for a later withdrawal; watch who added it and whether it is locked.
- Liquidity-to-market-cap ratios differ by venue and stage; compare like with like (a fresh launchpad graduate vs a months-old coin vs a CEX-listed coin).

**Worked example (hypothetical)**
- An ETH-paired token shows "LP locked 100%" in a checker; the locker page shows only 40% of LP tokens locked, for 7 days, with the rest in the deployer wallet (R-17, R-19, R-18).
- Liquidity is $35k against a $2M market cap (~1.75%, R-22), so even honest selling would crush the price.
- The checker headline was misleading because it read one lock transaction rather than the full LP balance list.
- Verdict: 🔴 — a pull is possible today with 60% of LP, and the remainder unlocks within a week.

**Signal table**

| ID | Signal | What you see & where to check | Strength | False alarm when… |
|---|---|---|---|---|
| R-17 | LP held by a normal wallet | LP tokens / position NFT in an EOA (explorer holders of LP token, RugCheck "LP unlocked") | 🔴 | LP is in a published team multisig with a public commitment, or the pool is a tiny test pool not used for trading |
| R-18 | Only part of LP locked or burned | Checker shows e.g. "LP 40% locked"; explorer shows remainder in a wallet | 🟠 | Unlocked remainder is negligible (dust) or belongs to independent community LPs |
| R-19 | Short or soon-expiring lock | Locker record unlock date within days/weeks | 🟠 | Team has a public history of extending locks before expiry (still verify each time) |
| R-20 | Obscure or unverifiable locker | Lock claimed via an unknown contract, unverified code, or only a screenshot | 🟠 | Locker is newer but verified, audited and widely used ⏳ (check reputation) |
| R-21 | Liquidity removal transactions | Remove-liquidity / decrease-position events by deployer or linked wallet (pool tx list, DexScreener liquidity history) | 🔴 | Removal is by an unrelated third-party LP, or a disclosed migration to a new official pool |
| R-22 | Very thin liquidity vs market cap | Liquidity a low single-digit % of market cap (heuristic; compare peers) | 🟡 | Early launchpad graduates and some large established memes run lower ratios; judge vs stage |
| R-23 | Liquidity falls faster than price | Liquidity chart drops while candles stay small (DexScreener/Birdeye liquidity view) | 🔴 | Data glitch or pool re-indexing; confirm with on-chain events before acting |
| R-24 | Quote asset controlled by team | Pool paired with a newly created or team-held token instead of SOL/WETH/WBNB/USDC | 🟠 | Pair is a well-known ecosystem token with deep independent liquidity |
| R-25 | Side pool with unlocked LP | Secondary pool (other DEX/pair) where LP sits in a wallet; arbitrage links prices | 🟡 | Side pool is tiny relative to main pool and owned by unrelated arbitrageurs |
| R-26 | Concentrated position owned by dev | CLMM/DLMM/V3 position owned by deployer-linked wallet and not locked | 🟠 | Position is locked/burned via a recognised mechanism (e.g. a DEX's own lock feature ⏳) |
| R-27 | Fake "burn" destination | LP "burned" to an address that is actually an EOA or a vanity look-alike | 🔴 | Destination verified as zero/dead/incinerator-type address on the explorer |
| R-28 | "Migration" / "V2 pool" request | Team asks holders to move to a new token, pool or contract via a link | 🔴 | Rare genuine migrations announced on long-standing official channels, with code and old contract snapshots verifiable |
| R-29 | Liquidity added by an unknown wallet right before a push | Large add-liquidity from fresh wallet, not locked, shortly before marketing | 🟡 | Wallet is the known treasury and the add is locked immediately |
| R-30 | High fee tier where the LP owner collects fees | Pool fee set unusually high with fees flowing to an insider position (pool settings on DEX page ⏳) | 🟡 | Fee level is standard for that pool type on that DEX, or fees go to a burned/locked position or community |

**Related**
→ 1.9 Liquidity explained · → 4.9 Liquidity pools · → 4.10 LP burning & locking · → 6.9 Liquidity analysis · → 9.2 Hard rug pulls · → 10.5 Concentrated liquidity & DLMM · → 17.7 Burned vs locked vs unlocked · → 17.25 Fake locks & lock-expiry tricks · → 19.18 AMM pools technically

---

## 20.4 — Holder & supply rug signals

**Level:** 🔵 Beginner → 🟠 Advanced

**What it is**
- Signals about *who* holds the supply and how it is spread: concentration, linked wallets, fresh wallets, team allocations and changes in supply itself.
- Today the most common rug on launchpad tokens is not a code trick but a supply dump: insiders acquire a large share cheaply, then sell into retail buying (→ 9.6, 9.7).
- Holder lists must be read after excluding addresses that are not "people": the pool, the bonding curve, burn addresses, lockers, and labelled exchange wallets.
- These signals are dynamic: the holder list at minute 2 and at hour 6 can tell completely different stories.

**What it's used for**
- Estimating how much supply can hit the market at once if a few wallets decide to sell.
- Detecting disguised concentration, where one entity spreads tokens over many wallets so the top-10 percentage looks harmless.
- Monitoring an open position for distribution (insiders quietly leaving) before the chart shows it.

**How to use it**
1. Open the holder list on the explorer or terminal (Solscan, Etherscan-style "Holders" tab, GMGN/Birdeye/Axiom holder views ⏳) and label pool, curve, burn, locker and CEX addresses.
2. Calculate top-10 and top-20 concentration *excluding* those addresses.
3. Check the terminal's insider, sniper, bundle and dev-holding indicators, and then verify a sample of wallets yourself (→ 17.10, 17.11).
4. Run a cluster view (Bubblemaps or similar) to see wallets connected by transfers or shared funding (→ 6.7, 17.13).
5. Click into the top 5–10 non-contract wallets: age, funding source, first transaction, other tokens held, and whether they bought or received by transfer.
6. Compare holder count trend with price trend over the last hours/days.
7. Confirm total supply has not changed since launch (supply history on explorer; mint events).

**Why it's good**
- Holder data catches the rugs that clean contracts and burned LP do not: dumps by bundles, snipers and insiders.
- Clusters are hard to hide completely, because tokens and gas money have to come from somewhere on-chain.
- Watching distribution over time gives an early warning that often precedes the chart breaking down.

**Why it's bad / risks / limitations**
- Labels are imperfect: terminals mislabel wallets as "insider" or "sniper" based on timing heuristics, and some miss well-hidden bundles completely.
- Sophisticated actors fund wallets through CEX withdrawals, bridges or many hops, breaking the obvious funding links (→ 17.12).
- Concentration thresholds are heuristics; what is alarming at $50k market cap may be normal at $500M with exchange custody wallets in the list.
- Holder counts are easy to inflate (dust airdrops, cheap wallet creation on Solana), so "number of holders" is weak evidence on its own (20.7).
- An honest early buyer with a big bag looks identical, on the holder list, to an insider; you need behaviour and links, not just size.

**Expert notes**
- Same-slot or same-block buys right at creation are the strongest bundle fingerprint on Solana, because ordinary snipers rarely land many independent wallets in the exact creation slot (→ 10.7).
- Look at the *cost basis* of large holders: wallets that acquired at a tiny fraction of the current price have enormous incentive to sell into any pump.
- Wallets that received tokens by transfer rather than buying are often the dev or team splitting a bag; check who sent them.
- Identical balances across many wallets (e.g. 1.2% each in ten wallets) is a classic disguise pattern; organic buyers rarely land on identical amounts.
- Exchange deposit addresses are a late-stage signal for larger coins: tokens moving from team or early wallets to a CEX deposit often precedes selling.
- A "burn wallet" that is just an ordinary address the team controls (sometimes with a vanity prefix) is a disguised reserve, not a burn.
- Holder count rising while unique buyers on the trade feed are not increasing is evidence of airdropped or transferred dust.
- Supply is a contract/mint signal too: any increase in total supply on a meme coin after launch is a near-certain rug signal (links to R-01, R-11).

**Worked example (hypothetical)**
- A pump.fun graduate shows top-10 at 18% after excluding the pool, which looks healthy.
- Bubblemaps shows 40 small wallets, each 0.4–0.6%, all funded from two wallets within ten minutes before launch, together ~20% (R-35, R-37).
- None of these wallets has ever traded another token (R-38), and several bought in the creation slot (R-33).
- Verdict: the real concentration is ~38% in one cluster; the safe-looking top-10 figure was a disguise.

**Signal table**

| ID | Signal | What you see & where to check | Strength | False alarm when… |
|---|---|---|---|---|
| R-31 | High top-10 concentration (ex-contracts) | Top-10 non-contract wallets hold more than ~30% (heuristic; terminal holder %, explorer) | 🟠 | Large, older coin where top wallets are labelled CEX custody, treasury multisig or locked vesting |
| R-32 | One wallet with an outsized bag | Single non-contract wallet above ~5–10% (heuristic) | 🟡 | Wallet is a known exchange, a verified lock/vesting contract, or an early public buyer with no insider links |
| R-33 | Bundled creation buys | Many wallets buying in the creation slot/block; terminal "bundle" % high (GMGN/Trench-style bundle tools ⏳) | 🔴 | Bundle wallets have already sold out completely and the remaining supply is dispersed (risk passed, still note the dev's character) |
| R-34 | Snipers still holding a large share | Terminal "sniper" holdings % high and not decreasing | 🟠 | Snipers are well-known independent bots with no link to the deployer; they sell, but it is market risk, not a coordinated rug |
| R-35 | Shared funding source | Many holders funded from one wallet shortly before launch (Bubblemaps, explorer funding trace) | 🔴 | Common funding is a CEX hot wallet used by thousands of unrelated users (check timing and amounts) |
| R-36 | Supply split via transfers | Large holders received tokens by transfer (not swaps) from deployer or a linked wallet | 🟠 | Disclosed airdrop to a community, with recipients that look organic and varied |
| R-37 | Identical balances across many wallets | Dozens of wallets with near-identical holdings or identical buy amounts | 🟠 | Fixed-amount airdrop or a capped fair-launch mechanic where every buyer got the same allocation |
| R-38 | Fresh, single-purpose top holders | Top holders created hours ago, no history, only this token | 🟡 | Genuine new users happen; matters when many top wallets share this pattern together |
| R-39 | Unvested team / marketing allocation | Wallets labelled team/marketing/CEX-listing holding significant unlocked supply | 🟠 | Tokens sit in a verified vesting contract with on-chain release schedule |
| R-40 | Large holder → CEX deposit | Team or early wallet sends tokens to an exchange deposit address (Arkham/explorer labels ⏳) | 🟠 | Moving to a market maker or exchange under a disclosed listing agreement (still means future supply) |
| R-41 | Holders falling while price holds | Holder count declining over hours/days as price stays flat or rises | 🟡 | Consolidation of dust wallets, or holder data source re-indexing |
| R-42 | Total supply increased after launch | Supply history shows mint events after launch | 🔴 | Never valid for a meme coin; only disclosed emissions in non-meme projects |
| R-43 | Fake burn / disguised reserve | "Burn" or "locked" wallet is an EOA, not a real burn address or lock contract | 🟠 | Address verified as zero/dead/incinerator-type or audited lock contract |
| R-44 | Circulating supply hidden off-chart | Large balances on another chain/bridge or unlisted wallet not counted in displayed supply (→ 19.24) | 🟡 | Bridged supply is officially documented and backed 1:1 with a verifiable lock on the origin chain |

**Related**
→ 6.6 Holder distribution · → 6.7 Bubblemaps & cluster analysis · → 9.6 Bundled launches · → 9.7 Sniper & dev-insider dumps · → 10.7 Bundle detection forensics · → 17.9 Holder distribution red flags · → 17.10 Bundle detection · → 17.11 Sniper & insider supply · → 17.13 Cluster analysis

---

## 20.5 — Dev & insider-wallet rug signals

**Level:** 🟡 Intermediate → 🔴 Expert

**What it is**
- Signals from the deployer ("dev") wallet and any wallet that can be linked to it: its funding, its history, what it does with its tokens, and where its money goes.
- "Insider" here means anyone with privileged early access: the dev, friends who were tipped off, paid callers given an allocation, or the dev's own sock-puppet wallets.
- Unlike contract signals, these are behavioural: they tell you about intent and habit, inferred from on-chain actions (→ 6.8, 17.12).
- Many serial ruggers re-use infrastructure (funding wallets, exit wallets, CEX deposit addresses), which is what makes history-based signals so useful.

**What it's used for**
- Judging whether the person who launched the coin has rugged before, and how.
- Detecting the slow rug (dev or insiders selling steadily into every bounce) before it has done most of its damage (→ 9.3, 17.20).
- Predicting the next move: devs who are preparing a new launch or moving funds to exits tend to show it on-chain first.

**How to use it**
1. Identify the deployer/creator address from the explorer or launchpad page (not from the team's own claims).
2. Open its full history: previous tokens created, how long they lived, and what the dev did with each (sold at launch, sold slowly, held, abandoned). Terminals often show "dev created N tokens" ⏳.
3. Trace the funding: where did the gas/SOL/ETH for deployment come from, and does that funder link to other deployers or to known rug wallets?
4. Check the dev's current token balance against launch, and whether any decrease came from sells or transfers.
5. Follow transfers from the dev to other wallets; those wallets are part of the dev's footprint until shown otherwise.
6. Follow the money out: where the dev's SOL/ETH goes after sells (CEX deposits, bridges, mixers, fresh wallets, a new deploy).
7. Set a wallet alert on the dev and its main linked wallets while you hold (→ 17.27).

**Why it's good**
- Past behaviour is the best single predictor of future behaviour, and on-chain history cannot be deleted.
- Dev-wallet monitoring gives you minutes-to-hours of warning in slow rugs, often enough to exit with most of your capital.
- It catches insider schemes that contract checks are blind to, such as a dev who sells through twenty wallets instead of one.

**Why it's bad / risks / limitations**
- Careful scammers use a fresh deployer for every launch, funded through exchanges or bridges, so a clean history proves little.
- Wallet-linking is probabilistic: shared funding through a popular CEX or bridge can create false links between strangers.
- Some honest devs sell part of their allocation to cover costs or take profit; a sale alone is not a rug.
- Terminal labels like "dev sold" can be wrong if the dev moved tokens to another of their own wallets first (looks like holding) or if the label tracks the wrong wallet.
- Investigating takes time; in the first minutes of a launch you may only be able to check the most basic history.

**Expert notes**
- On launchpads, a dev who sells their whole initial buy within minutes is extremely common; it signals a "launch and leave" mindset, not necessarily a scam, but it removes any reason for the dev to keep promoting.
- The more worrying pattern is the reverse: the dev appears to hold, while linked wallets (funded by the dev or from the same source) sell steadily.
- A serial deployer creating many tokens per day is usually farming launches; the coin you are looking at is statistically one of many intended to be dumped.
- Funding through instant-swap services or mixers is not proof of a scam (privacy is legitimate), but in combination with other signals it fits the profile of someone trying to break links.
- Creator-fee mechanics on some launchpads ⏳ give the dev ongoing income from volume; a dev who collects those fees while doing nothing for the coin has an incentive for volume (including fake volume), not for price.
- A dev wallet funding a new deployer mid-pump is one of the clearest "attention is moving elsewhere" signals.
- Multisigs reduce key-person risk only if the signers are genuinely independent; a 2-of-3 multisig whose signers were all funded by the same wallet is one person.
- Insider allocations given to callers/KOLs show up as wallets that received tokens before or at launch and then appear in those callers' public PnL screenshots (→ 17.22).
- Keep a personal list of deployer, funder and exit addresses from rugs you investigate; overlaps across launches are powerful evidence (→ 17.29).

**Worked example (hypothetical)**
- A Solana meme shows "dev holds 0%" and the dev wallet sold only a small amount, which looks benign.
- Tracing transfers shows the dev sent supply to eight fresh wallets before launch, and those wallets have sold a little on every pump for two days (R-48, R-49).
- The dev's SOL from earlier sales was sent to a wallet that has just funded a new token deploy (R-53).
- Verdict: a slow rug by a dev who is already working on the next launch; 🟠 to 🔴 depending on how much the linked wallets still hold.

**Signal table**

| ID | Signal | What you see & where to check | Strength | False alarm when… |
|---|---|---|---|---|
| R-45 | Serial deployer with dead/rugged tokens | Dev address created many tokens that died fast or had dev dumps (explorer "created tokens", RugCheck creator history, terminal dev stats ⏳) | 🔴 | Experienced creator with a mix of real survivors and openly experimental launches; still treat with caution |
| R-46 | Funding linked to known rug wallets | Deployer funded by a wallet that also funded past rug deployers (trace funder; your own blacklist) | 🔴 | Shared source is a large CEX hot wallet or popular bridge used by many unrelated users |
| R-47 | Dev sells early and heavily | Dev sold most/all of initial buy within minutes (terminal "dev sold" tag; trade feed filtered by dev) | 🟡 | Dev publicly gave the coin to the community (CTO) and holders know; or sold a small, disclosed amount for costs |
| R-48 | Dev pre-splits supply to fresh wallets | Transfers from dev to new wallets before/at launch (explorer token transfers) | 🟠 | Documented airdrop to known community wallets or partners, announced beforehand |
| R-49 | Linked wallets sell on every pump | Wallets funded by or receiving from dev sell into each green candle (cluster view + trade feed) | 🔴 | Wallets are actually unrelated arbitrage bots that only share a common CEX funding hop |
| R-50 | Dev self-buys through many wallets | Dev-funded wallets buy at launch to fake demand (same funder, same slot) | 🟠 | Rare; a disclosed "dev buy" from one wallet is normal and visible |
| R-51 | Dev "burn" or "lock" from the wrong wallet | Dev burns/locks a small amount from one wallet while main bag sits elsewhere | 🟡 | Burned amount is genuinely the full dev bag and no linked wallets hold supply |
| R-52 | Proceeds moving to exits | Dev SOL/ETH sent to CEX deposits, bridges or mixers after sells (explorer, Arkham-style labels ⏳) | 🟡 | Normal profit-taking by a dev who keeps building; look at whether the dev is still active |
| R-53 | Dev funding a new deploy while coin is live | Dev or linked wallet funds a new token creation during the current pump | 🟠 | Openly announced sister project with same team and transparent wallets |
| R-54 | Insider wallets received tokens pre-launch | Wallets holding tokens with zero buy transactions, appearing at/before pool creation | 🟠 | Documented team/advisor allocations in a verified vesting contract |
| R-55 | Pseudo-multisig | Multisig whose signers were funded by the same wallet or never act independently | 🟡 | Signers are publicly known independent parties with their own on-chain histories |
| R-56 | Creator fees drained, nothing delivered | Dev claims creator/launchpad fees regularly but no activity, comms or buybacks (launchpad fee claims ⏳) | ⚪ | Normal and disclosed income for a dev who is visibly building and communicating |
| R-57 | Dev wallet goes dormant after cash-out | Dev stops all activity right after selling, socials quiet (cross-check 20.8) | 🟡 | Coin was always meant as a one-off community meme; dev openly stepped away |
| R-58 | Team wallets approve a new spender on the token | Approvals or delegate grants from team wallets to unknown contracts just before large moves (explorer approvals) | 🟡 | Approval to a known DEX router, locker or vesting contract |

**Related**
→ 4.13 Dev allocations & vesting · → 6.8 Dev wallet & deployer history · → 9.3 Soft rugs & slow rugs · → 9.7 Sniper & dev-insider dumps · → 17.12 Dev wallet forensics · → 17.20 The dev who keeps selling · → 17.22 KOL-coordinated dumps · → 18.15 Dev & team behaviour signals

---

## 20.6 — Trading, chart & order-flow rug signals

**Level:** 🟡 Intermediate → 🟠 Advanced

**What it is**
- Signals read from the price chart and the live trade feed: who is buying, who is selling, in what sizes, and how price reacts.
- Order flow means the actual sequence of swaps, which on a DEX is public in real time; you can see which wallets sell into which buys.
- These signals are usually *late* compared with contract and holder signals, but they are often the first thing that shows a rug is actively happening (→ 17.24).
- On DEXs there is no traditional order book; "walls" and "absorption" show up as repeated sells from the same wallets or as liquidity changes rather than visible resting orders (except where on-chain limit orders exist ⏳).

**What it's used for**
- Spotting a honeypot from the outside (lots of buys, no successful sells).
- Detecting distribution: insiders selling into retail buying while the chart still looks fine.
- Deciding when to exit an open position because the trade feed shows the people with the cheapest bags are leaving.

**How to use it**
1. Open the trade feed (DexScreener/Birdeye/terminal "Trades") and filter by large trades and by the top holders, dev and tagged insiders.
2. Check that ordinary wallets have sold successfully, not just bought; on EVM, compare sells against Honeypot.is results.
3. Look at the sequence around each pump: who bought first, who sold into it, and whether the sellers are linked (cluster view).
4. Compare candle size with volume and number of unique traders; big moves on few wallets are fragile.
5. Watch average trade size per side: growing sell sizes from early wallets and shrinking buy sizes from new wallets signal a demand shift.
6. Compare quoted price impact for a small buy vs a small sell in your terminal before trading.
7. If a sudden large red candle appears, check liquidity events (20.3) and the dev's wallet (20.5) immediately rather than waiting for the next candle.

**Why it's good**
- Live, unfakeable-in-hindsight evidence: swaps are on-chain, so you see what wallets actually did, not what they said.
- Catches slow rugs and coordinated dumps that pass every static check.
- Gives you something actionable even mid-trade, when there is no time for a full investigation.

**Why it's bad / risks / limitations**
- Chart patterns are noisy; meme coins routinely retrace 50–80% even when nothing malicious is happening (→ 6.11).
- By the time a rug is visible on the chart, a hard rug is often already over; order-flow reading helps more with slow rugs than with instant pulls.
- Trade-feed labels and wallet tags can be wrong, and bots can split one seller into many wallets to look like organic profit-taking.
- Reading order flow well takes practice; beginners over-interpret every red candle as a rug and panic-sell bottoms.
- Fake volume (20.7) contaminates the feed, so "lots of buyers" may be one bot.

**Expert notes**
- A chart with only green candles and no sells is not strength; it is a classic honeypot shape, because nobody can (or is allowed to) sell (→ 9.4).
- "Selling into strength" by linked wallets is the signature of a managed distribution: every time retail pushes price up, the same cluster sells just enough to cap it.
- Bonding-curve tokens often show a run toward graduation followed by an immediate dump from bundles once liquidity migrates; the migration itself creates the exit liquidity for insiders.
- A staircase down where each small bounce is met by sells from the same wallets is the visual fingerprint of a slow rug (→ 17.20).
- Perfectly smooth, wick-less, evenly spaced green candles on low unique-trader counts usually mean a bot is painting the chart.
- Sells only appearing from a small set of wallets while many wallets have bought can indicate a whitelist (only privileged wallets can sell).
- Large token transfers to fresh wallets right before sells are a way to dodge "top holder sold" alerts; follow transfers, not just swaps.
- Sudden drops at round market caps or around graduation, lock expiry and listing announcements should send you straight to the wallet evidence rather than to chart patterns.

**Worked example (hypothetical)**
- An EVM token shows 600 buys and 4 sells over two hours with a steadily rising chart (R-59).
- Telegram has questions about failed sells that admins delete (R-72, cross-check R-90).
- The four sells all came from wallets that received tokens from the deployer (R-60).
- Verdict: 🔴 — behaviourally a whitelist honeypot, regardless of what the scanner said at launch.

**Signal table**

| ID | Signal | What you see & where to check | Strength | False alarm when… |
|---|---|---|---|---|
| R-59 | Buys but (almost) no sells | Trade feed shows many buys, very few or zero sells over a long period | 🔴 | Very first minutes after launch on a launchpad, when almost everyone is buying; check again after 15–30 min |
| R-60 | Only privileged wallets can sell | Successful sells only from dev-linked or early wallets; others report failures | 🔴 | Coincidence on low activity; test with simulation and a tiny real sell |
| R-61 | Sell impact far above buy impact | Terminal quote shows small buy impact but large sell impact/received amount (hidden tax) | 🔴 | Concentrated-liquidity range effects on very thin pools; check tax separately |
| R-62 | Linked wallets selling into every pump | Same cluster sells on each green candle (trade feed + cluster view) | 🟠 | Unrelated profit-takers at round numbers; check for funding links first |
| R-63 | Staircase down with repeated sellers | Lower highs where each bounce is sold by the same wallets | 🟠 | Normal post-hype cool-down with varied sellers and no insider links |
| R-64 | Post-graduation bundle dump | Large sells from bundle/sniper wallets immediately after migration to DEX | 🟠 | Snipers are independent bots taking profit; dump absorbed and holders broaden |
| R-65 | Vertical candles on few wallets | Big % moves driven by a handful of wallets (unique traders low) | 🟡 | Very early stage with genuine small community; matters with other signals |
| R-66 | Painted, wick-less chart | Evenly sized green candles with no wicks or pullbacks on bot-like trade sizes | 🟡 | Low-liquidity charting artefacts on some aggregators' timeframes |
| R-67 | Pre-sell transfers to fresh wallets | Top holder sends tokens to a new wallet, which sells shortly after (explorer transfers) | 🟡 | Holder moving funds to a trading wallet for security, with no sell follow-up |
| R-68 | Sell sizes growing, buy sizes shrinking | Average sell size from early wallets rising while new buys get smaller | 🟡 | Natural profit-taking phase on a coin that already did a big multiple |
| R-69 | Huge red candle + liquidity drop | One candle wipes most of the price at the same time liquidity falls | 🔴 | Large honest holder market-selling into thin liquidity with liquidity unchanged (check pool events) |
| R-70 | Dumps timed with lock/vesting/listing events | Sharp sells clustered around unlock dates or announcement times | 🟠 | Market-wide selloff hitting all coins at the same time (check BTC/SOL/ETH) |
| R-71 | Buy pressure only from fresh wallets | Nearly all new buys from wallets created in the last hours | 🟡 | Genuine viral inflow from new users (e.g. a mainstream moment); check funding diversity |
| R-72 | Users reporting failed sells | Complaints of reverted sells or "insufficient output" in chats/replies | 🔴 | User error: slippage too low, wrong route, congestion, priority fee too low (→ 5.14) |

**Related**
→ 6.11 Chart reading · → 9.4 Honeypots · → 9.5 Pump & dumps · → 5.14 Failed transactions · → 8.9 Trading the bonding curve · → 17.8 Honeypot detection · → 17.24 Chart & order-flow patterns that precede rugs · → 17.28 Exit protocols

---

## 20.7 — Volume & data-manipulation rug signals

**Level:** 🟡 Intermediate → 🔴 Expert

**What it is**
- Signals that the numbers you are looking at (volume, transactions, makers, holders, trending rank, market cap) have been manufactured or are being misreported.
- Fake activity is cheap: volume bots, wash trading between linked wallets, dust airdrops and paid trending slots can make a dead coin look alive (→ 9.8, 10.13).
- Manipulated data is not always a rug by itself, but it is a lie told to attract buyers, and the people telling it usually plan to sell to those buyers.
- Data sites compute what they show from on-chain events and their own assumptions (→ 19.12); errors and gaming both creep in at that layer.

**What it's used for**
- Avoiding coins whose apparent popularity is fake, which is how many dumps recruit their exit liquidity.
- Correctly sizing what is real: true unique buyers, true volume and true market cap.
- Interpreting trending lists and "smart money" feeds with the right level of scepticism.

**How to use it**
1. Compare 24h volume with liquidity and with price change; enormous turnover with a flat price is suspicious.
2. Compare transaction count and "makers" with holder count and with the number of unique wallets in the trade feed.
3. Sort the trade feed by wallet: if a handful of wallets account for most of the volume, it is not organic.
4. Look for repeated identical trade sizes, round-trip patterns (buy then sell same size within seconds), and regular intervals.
5. Check how holder count grew: by swaps (buyers) or by transfers (airdrops of dust).
6. Treat trending position, boosts and "enhanced info" badges as paid placement unless proven otherwise (→ 11.10).
7. Recompute market cap yourself from on-chain supply and the pool price for anything that looks off (→ 19.11).

**Why it's good**
- Distinguishing real from fake activity removes a large class of traps where you buy into a chart nobody but the dev is trading.
- Volume-quality checks also improve your read on genuine winners (→ 18.12), so the skill pays twice.
- Most wash-trading patterns are visible to anyone patient enough to read the raw trade feed.

**Why it's bad / risks / limitations**
- Some volume bots are now randomised (varying sizes, timing and wallets), so simple pattern checks miss them.
- Legitimate market makers and arbitrage bots also create repetitive trades; not all bot activity is fake demand.
- Fixating on fake volume can make you miss that a coin is both bot-assisted *and* genuinely popular; the question is how much is real.
- Data providers differ in how they count makers, holders and volume, so cross-site comparisons can mislead.
- You cannot see off-chain deals (paid trending, paid calls) directly; you infer them.

**Expert notes**
- Volume that generates fees for an LP position controlled by an insider is effectively a way to convert fake trades into fee revenue; who earns the pool fees tells you who benefits from wash volume (link R-30).
- On some launchpads, creator fees or rewards scale with volume ⏳, which gives devs a direct incentive to fake it.
- Micro-buys of a fixed tiny size repeated thousands of times are a classic cheap way to inflate transaction counts and "makers" on Solana, where fees are low.
- Wallets that buy and sell within the same slot/block are almost never human demand.
- Bought trending slots (on DexScreener boosts, Telegram trending bots, terminal ads ⏳) are not inherently scams, but a coin whose only visibility is paid has no organic pull yet.
- "Smart money bought" alerts can be gamed: wallets are farmed to look profitable (small wins on many coins) and then used to buy a target coin to trigger copy-traders (→ 18.18).
- Market cap on a dashboard is price × supply as the site understands it; wrong decimals, uncounted supply or a thin side pool setting the price can all produce a fake market cap.
- Clone tokens with the same name and ticker routinely post inflated volume to appear above the real coin in search; always search by contract address.

**Worked example (hypothetical)**
- A token shows $4M 24h volume, $90k liquidity, 9,000 transactions, and price up 2% (R-73).
- Sorting by wallet, 12 wallets account for ~80% of volume, trading 0.1 SOL buys and sells every few seconds (R-74, R-75).
- Holder count jumped by 3,000 in an hour, but the feed shows only ~150 distinct buyers; the rest received dust via transfers (R-79).
- Verdict: 🟠 — activity is overwhelmingly manufactured; real demand is a fraction of what the dashboard implies.

**Signal table**

| ID | Signal | What you see & where to check | Strength | False alarm when… |
|---|---|---|---|---|
| R-73 | Volume ≫ liquidity with flat price | 24h volume many multiples of liquidity, price barely moving (DexScreener/Birdeye) | 🟡 | Highly liquid, actively arbitraged coin during genuine high-interest period; check wallet diversity |
| R-74 | Repeated identical trade sizes | Same amount bought/sold over and over at regular intervals (trade feed) | 🟠 | Users' DCA/limit orders or a known market-making bot on a listed coin |
| R-75 | Volume concentrated in few wallets | Top few wallets account for most of the volume (terminal "top traders", feed sort) | 🟠 | Early hours of a launch where a few large genuine traders dominate |
| R-76 | Same-slot round trips | Wallets buying and selling within the same slot/block repeatedly | 🟠 | MEV/arbitrage bots (sandwiching, back-running), which are not fake demand but also not buyers |
| R-77 | Makers ≫ holders | High "makers"/transaction counts but few lasting holders | 🟡 | High-churn scalping phase on a genuinely hyped coin |
| R-78 | Micro-buy spam | Thousands of tiny fixed-size buys inflating tx counts and makers | 🟡 | Genuine retail micro-buys are possible but rarely uniform in size and timing |
| R-79 | Holder count up via transfers, not buys | Holder count jumps with matching mass transfers (dust airdrops) rather than swaps | 🟡 | Disclosed community airdrop with real recipients |
| R-80 | Wallets pre-funded with identical amounts | Many new wallets funded with the same SOL/ETH amount from one source just before trading | 🟠 | Common funding via a CEX batch withdrawal (check timing and destinations) |
| R-81 | Visibility only from paid placements | Trending rank, boosts, ads, but little organic search/social mention (→ 11.10) | ⚪ | Normal marketing for a new coin; becomes a signal only alongside fake activity |
| R-82 | Farmed "smart money" buys | Wallets tagged smart/profitable buy, but their history is many small staged wins (→ 18.18) | 🟡 | Genuinely skilled wallet with a long, varied, independent history |
| R-83 | Displayed market cap wrong | Market cap inconsistent with on-chain supply × pool price; wrong decimals or missing supply | 🟡 | Aggregator lag or a known display bug; recompute before deciding |
| R-84 | Price set by a thin side pool | Aggregator price driven by a tiny pool far from main pool price | 🟡 | Brief arbitrage gap that closes within minutes |
| R-85 | Screenshot claims ≠ on-chain data | Posted holder counts, volumes, PnLs or "locked" proofs that do not match explorer data | 🟠 | Honest mistake from a different data source; ask for the on-chain link |
| R-86 | Clone ticker with inflated volume | Several tokens with same name/ticker; the one shown first has odd volume and a different CA | 🟠 | Legitimate multi-chain deployments documented on the official site |

**Related**
→ 1.10 Volume explained · → 6.10 Volume authenticity & wash trading · → 9.8 Fake volume & fake holders · → 10.13 Market making & volume bots · → 11.10 DexScreener boosts · → 17.14 Fake volume & bot-made charts · → 18.12 Volume quality · → 19.12 Where the numbers come from

---

## 20.8 — Social, marketing & community rug signals

**Level:** 🔵 Beginner → 🟠 Advanced

**What it is**
- Signals from X (Twitter), Telegram, Discord, websites and promoters: who is talking about the coin, how, and how the team handles questions.
- Social signals are the easiest to fake and the easiest to misread, so most are weak or moderate on their own, with a few exceptions (impersonation, drainer links, socials deleted) that are deal-breakers.
- They often reveal *intent* that on-chain data cannot: pressure selling, censorship of awkward questions, and false claims of partnerships or listings.
- This topic overlaps with personal-security threats: many "rug" communities are also hunting grounds for wallet drainers (→ 9.11, 9.12).

**What it's used for**
- Spotting manufactured hype that is being used to recruit exit liquidity (→ 9.5, 9.9).
- Catching impersonation and fake "official" tokens tied to celebrities, brands or news events (→ 9.10).
- Early warning when a team is preparing to leave: silence, locked chats, deleted accounts.

**How to use it**
1. Find the socials from the token's on-chain metadata or the launchpad page, not from random replies; confirm they link back to the same contract address.
2. Check X account age, handle-change history (third-party tools can show previous names ⏳), follower quality and engagement ratios (→ 17.15).
3. Read Telegram/Discord: ask a neutral, specific question (e.g. "who holds the LP?") and watch how admins respond.
4. Check website domain age and content: template, placeholders, copied text, broken links (→ 17.16).
5. Map the promotion: which accounts posted, when, and whether they disclosed payment; simultaneous posts suggest a paid campaign.
6. Verify every claim of a partnership, listing or celebrity backing on the partner's own official channel.
7. Never click "claim", "migrate", "verify" or "sync wallet" links from a coin's community; treat them as drainer attempts until proven otherwise.

**Why it's good**
- It catches impersonation and outright fraud that on-chain checks can miss, especially fake "official" tokens.
- Team behaviour under pressure (how they answer hard questions) is very informative and costs nothing to test.
- Social decay (chat dying, team silence) often shows up before the final dump.

**Why it's bad / risks / limitations**
- Almost every meme coin has bots, anonymous devs, hype language and paid promotion; you must look for patterns, not single items.
- Sophisticated campaigns use aged accounts and real paid influencers, making fake hype hard to tell from real hype.
- Moderators deleting spam can look like censorship; context matters.
- Social signals move fast; a check done an hour ago may already be out of date.
- Your own echo chamber biases you: the accounts you follow shape which signals you notice (→ 14.7).

**Expert notes**
- Handle history is high-value: an X account that was a different project's account last month (or a bought, renamed account with irrelevant old followers) is a recycled shell.
- Coordinated KOL posts in the same minute, with near-identical wording and no disclosure, are the fingerprint of a paid call; paid callers commonly sell to their own audience (→ 17.22). In the UK, undisclosed promotion also raises legal issues for promoters (→ 12.11).
- "Guaranteed" returns, fixed price targets and "next 1000x" language are not proof of a scam, but legitimate communities rarely make specific promises.
- A team that bans users for asking about LP, dev wallets or bundles is protecting something; honest teams usually answer or link the on-chain proof.
- Claims of an upcoming tier-1 CEX listing are almost always unverifiable and a common pump catalyst; real listings are announced by the exchange.
- Impersonation tokens tied to celebrities, politicians and brands are frequent; unless the person's own verified account posts the exact contract address, assume it is unofficial, and even then check for hacks (→ 9.10, 13.11).
- Deleting the website, X account or Telegram, or making them private, is one of the most reliable "rug is happening/done" signals, though by then it is usually too late to exit.
- A sudden pivot to "utility", staking with high APY, or a new token "V2" is frequently an attempt to extend a dying coin or set up a second extraction.

**Worked example (hypothetical)**
- A token claims to be "the official coin" of a viral news personality; the X account posting it is 9 days old and previously named after a different coin (R-89, R-87).
- Twenty accounts posted the contract within two minutes, none disclosing payment (R-92).
- In Telegram, a question about who holds 25% of supply is deleted and the user banned (R-90).
- Verdict: 🔴 — impersonation plus censorship plus a coordinated paid push; the on-chain picture does not need to be checked further to say no.

**Signal table**

| ID | Signal | What you see & where to check | Strength | False alarm when… |
|---|---|---|---|---|
| R-87 | Recycled / renamed social account | X handle or Telegram previously used for another project (handle history, old posts, follower mismatch) | 🟠 | Same team openly rebranding a long-running project with a public announcement |
| R-88 | Brand-new socials with big follower counts | Account weeks old with thousands of followers but tiny, bot-like engagement (→ 17.15) | 🟡 | A genuinely viral moment that gathered followers fast; check engagement quality |
| R-89 | Celebrity/brand impersonation | Token presents as "official" for a person/brand that has not posted the CA on its verified account | 🔴 | The person/brand's verified account (not hacked) links the exact contract address |
| R-90 | Censorship of risk questions | Admins delete or ban for questions about LP, dev wallet, bundles or failed sells | 🟠 | Moderation of genuine spam or repeated FUD trolling; ask once politely yourself to test |
| R-91 | Drainer links: "claim", "migrate", "verify" | Links asking to connect a wallet or sign for airdrops/migrations (→ 2.10 Wallet drainers, 9.11) | 🔴 | Essentially none in community DMs; only trust actions announced on long-standing official channels and verified contract addresses |
| R-92 | Simultaneous undisclosed KOL posts | Many accounts post the CA within minutes, similar wording, no ad disclosure | 🟡 | Organic pile-on after a genuine viral moment; varied wording and timing |
| R-93 | Guaranteed returns / price targets | "Can't lose", "guaranteed 100x", fixed price targets by the team | 🟡 | Community memes and jokes by holders, not claims by the team |
| R-94 | Pressure tactics | Countdowns, "last chance before CEX", "whitelist closing" urgency | 🟡 | Real, verifiable time-limited events (e.g. an announced, exchange-confirmed listing) |
| R-95 | Unverifiable partnership/listing claims | Claims of CEX listing, brand deal or audit with no confirmation from the other party | 🟠 | Partner confirms on its own official channels |
| R-96 | Template or copied website, very new domain | Domain registered days ago, placeholder text, copied whitepaper, broken links (WHOIS, archive tools) | ⚪ | Normal for brand-new honest memes; matters only with other signals |
| R-97 | Fake "doxxed" team | Team photos are stock/AI images, LinkedIn profiles new or fake | 🟠 | Anonymous team that simply does not claim to be doxxed (anonymity itself is ⚪) |
| R-98 | Team silence during bleed | Dev/mods stop posting while price drops and insiders sell; chat muted | 🟡 | Time-zone gaps or a short break; check the on-chain dev activity too |
| R-99 | Socials deleted or made private | Website down, X deleted, Telegram closed or set to admin-only | 🔴 | Platform suspension due to a false report, announced quickly via another official channel |
| R-100 | Late pivot to "utility" / "V2" / staking | Sudden new token, high-APY staking or migration announced on a fading coin | 🟠 | Long-standing team with a public roadmap and a contract you can verify, with no request to move funds through links |

**Related**
→ 6.12 Social analysis · → 9.9 Fake socials & paid shills · → 9.10 Celebrity & impersonation scams · → 9.11 Telegram & Discord scams · → 11.7 KOL marketing · → 11.13 Ethics & disclosure · → 12.11 Legal risk for promoters · → 17.15 Social due diligence · → 17.16 Website & community red flags · → 17.21 CTO traps

---

## 20.9 — Launch-context & timing rug signals

**Level:** 🟡 Intermediate → 🟠 Advanced

**What it is**
- Signals about *how, when and why* the coin was launched, rather than what is inside it: the launch format, its relationship to news, the calendar of unlocks, and the market mood around it.
- Some contexts make rugs structurally more likely (presales without vesting, private early-access groups, news-jacked clones); others concentrate risk into specific time windows (lock expiry, vesting cliffs, graduation).
- Timing signals answer "is now a dangerous moment to hold?", which matters even for coins whose other signals look clean.
- This topic draws on launch mechanics (→ 4.4–4.8), celebrity and political launches (→ 7.11, 17.23) and lifecycle patterns (→ 1.13).

**What it's used for**
- Avoiding coin types where insiders get tokens far cheaper than you, with no restriction on when they can sell.
- Choosing *which* of several same-name tokens (if any) is the real one in a news-driven launch rush.
- Planning around known danger dates on coins you hold, instead of being surprised by them.

**How to use it**
1. Establish the launch format: launchpad (which one and its rules ⏳), presale, stealth deploy, or fair launch, and what each implies for insider access (→ 4.8).
2. For news- or celebrity-linked coins, list all tokens with the same name/ticker, compare creation times and deployers, and verify which (if any) the subject officially endorses.
3. Record every scheduled supply event: LP lock expiry, team or presale vesting cliffs, airdrop claim dates, and expected listing dates.
4. Check how fast the coin moved from launch to its current market cap, and how many unique wallets drove that move.
5. If it is a CTO or a relaunch, check what the original dev and early bundles still hold (→ 4.14, 17.21).
6. Note the broader market mood: launch volume across launchpads, whether everything is pumping, and whether majors (SOL/ETH/BTC) are rising or falling (→ 7.4, 7.5).
7. Put the danger dates in your calendar and decide in advance whether you will be out before each one (→ 16.4).

**Why it's good**
- Context signals are quick to check and catch structurally unfair launches before you spend time on deep forensics.
- They convert time-based risk into concrete dates, which supports disciplined exits.
- They help you avoid the most common news-cycle trap: buying a fake "official" token among dozens of clones.

**Why it's bad / risks / limitations**
- Context only shifts odds: many honest coins launch on news, and many rugs launch with impeccable-looking "fair launch" framing.
- Launchpad rules change over time ⏳, so assumptions about what a launch format guarantees go stale quickly.
- Vesting and allocation details for celebrity/political coins are often disclosed only partially, and the disclosure itself may be inaccurate.
- Market-mood signals are about all coins at once; they tell you about risk level, not about this coin's honesty.
- Being too strict on context rules out the early-stage coins that, rarely, become big winners (→ 18.1); the aim is sizing, not paralysis.

**Expert notes**
- News-jacking is a business: within minutes of a viral event, many tokens with the relevant name appear, frequently from serial deployers; the first one up is not necessarily the one that gets attention, and most die quickly (→ 13.15).
- Celebrity and political launches have repeatedly shown large insider allocations, insider wallets buying before public announcement, or one-sided liquidity setups; treat "official" as a statement about branding, not fairness (→ 13.10, 13.11, 17.23).
- Presales and private "early access" rounds give insiders a lower cost basis; without on-chain vesting, launch day is their exit (→ 13.7).
- A bonding curve filled to graduation in seconds by a few wallets is not demand, it is a pre-arranged migration that gives those wallets a DEX market to sell into.
- Lock expiry and vesting cliffs are visible in advance to everyone, including insiders, who often sell *ahead* of the date; danger starts before the calendar day.
- "Relaunch" or "V2" coins by the same deployer after a rug use the first coin's community as a pre-built audience; the track record already tells you how it tends to end.
- CTOs can be genuine community rescues, but a CTO where the original dev or bundle wallets still hold a large share gives them a fresh pump to sell into (→ 17.21).
- Late-cycle euphoria raises rug *frequency* and lowers everyone's guard at the same time; that is when deal-breaker discipline matters most (→ 7.4, 14.2).

**Worked example (hypothetical)**
- A viral animal video trends; within 30 minutes there are dozens of tokens with the animal's name on one launchpad.
- The one you see trending was created 12 minutes after the first clone, its deployer has created 40 tokens this month (R-101, R-103, links R-45), and its curve filled in under a minute from 15 wallets (R-110).
- An "official" claim cites the video creator, but the creator's verified account has posted no contract address (R-89).
- Verdict: 🟠 to 🔴 — structurally an insider-set-up clone; if you trade it at all, it is a tiny, pre-sized gamble with a planned exit.

**Signal table**

| ID | Signal | What you see & where to check | Strength | False alarm when… |
|---|---|---|---|---|
| R-101 | News-jacked launch by a serial deployer | Token created minutes after a viral event by a wallet with many prior launches (launchpad feed, dev history) | 🟡 | Deployer is the subject of the news or a known community builder; check endorsement |
| R-102 | Opaque insider allocation (celebrity/political) | Large share in team/affiliate wallets with unclear or fast unlock schedule (project docs + on-chain holders) | 🟠 | Allocation is fully disclosed, held in verified vesting contracts with long cliffs |
| R-103 | Not the original among clones | Same ticker, later creation time, different deployer from the coin the community actually uses | 🟠 | Community deliberately migrated to a later deploy (rare; verify widely) |
| R-104 | Presale without vesting | Presale buyers received tokens at a discount, fully unlocked at launch (presale platform, on-chain claims) | 🟠 | Presale tokens are in an on-chain vesting contract with gradual release |
| R-105 | Private "early access" before public launch | Invites to buy before announcement; wallets holding before the public pool exists | 🟠 | Openly documented, small allocation for builders with on-chain lockup |
| R-106 | Lock expiry or vesting cliff ahead | Unlock dates within your intended holding period (locker/vesting contract) | 🟠 | Unlocked amount is small relative to circulating supply and holders are known long-termers |
| R-107 | Relaunch / "V2" by the same deployer after a rug | New token by a deployer whose previous coin rugged or slow-rugged | 🟠 | Genuine technical migration with a snapshot and 1:1 swap verified on-chain (no link-based claims) |
| R-108 | CTO with old insiders still holding | Community takeover while original dev or bundle wallets hold a large share | 🟡 | Old insiders have fully exited, or burned/sent their bag to the community |
| R-109 | Shotgun launches | Same deployer or funder launched several near-identical tickers at once | 🟡 | Rare; an artist or community testing names openly |
| R-110 | Bonding curve filled in seconds by few wallets | Graduation reached almost instantly, driven by a small, linked set of wallets | 🟠 | High-profile genuine launch with broad, independent wallet participation |
| R-111 | Huge market cap minutes after launch | Coin less than an hour old already at a market cap far above peers, on few unique buyers | 🟡 | Genuine viral catalyst with many distinct buyers and real social pickup |
| R-112 | Unconfirmed listing rumour pump | Pump on "CEX listing soon" with no exchange announcement | 🟠 | The exchange itself has announced the listing on its official channels |
| R-113 | Launch-flood euphoria | Record launch counts, everything pumping, "can't lose" mood (launchpad stats ⏳, social tone) | ⚪ | Not a coin-specific signal; it raises overall risk rather than flagging this coin |
| R-114 | Manual EVM deploy with owner-controlled trading switch | Stealth deploy outside a launchpad; owner enables trading after loading wallets | 🟡 | Switch is one-way, already flipped, ownership properly renounced and no early-loaded linked wallets |

**Related**
→ 1.13 The meme coin lifecycle · → 4.4 Launchpads overview · → 4.8 Fair launch vs presale vs stealth · → 4.14 Community takeovers · → 7.11 Celebrity & political tokens · → 7.12 News & catalyst trading · → 13.10 TRUMP & MELANIA · → 13.11 LIBRA scandal · → 17.17 Launchpad-specific rug patterns · → 17.21 CTO traps · → 17.23 Celebrity & political launches

---

## Part summary — key takeaways

- Rug signals are evidence, not proof; they shift the odds on a coin whose base rate of failure is already high.
- Use the four-step scale consistently: ⚪ Weak, 🟡 Moderate, 🟠 Strong, 🔴 Deal-breaker; any unexplained 🔴 means "no", regardless of upside.
- Check in order of reliability: contract (20.2) → liquidity (20.3) → holders (20.4) → dev/insiders (20.5) → chart, volume, social, context (20.6–20.9).
- Group correlated signals (one insider cluster can light up many rows) and count each underlying fact once.
- A clean contract and burned LP remove only the technical rug; supply dumps by bundles, snipers and insiders are the dominant rug path on launchpad coins.
- On Solana, active mint or freeze authority, a permanent delegate, or a frozen default account state are deal-breakers for a meme coin.
- On EVM, unverified code, uncapped tax setters, hidden owners and failed sell simulations are deal-breakers; proxies with single-wallet admins are strong signals.
- LP in a normal wallet, LP removal events, fake burns and "migrate to V2" requests are deal-breakers.
- Disguised concentration (many small, identically funded or identically sized wallets) matters more than the headline top-10 percentage.
- Dev history and funding links are the best predictors of behaviour; linked wallets selling on every pump is a slow rug in action.
- "Only buys, no sells" and "sells only from privileged wallets" are honeypot signatures, whatever the scanner said.
- Fake volume, dust-inflated holder counts and farmed "smart money" are lies used to recruit exit liquidity.
- Impersonation, drainer links and deleted socials are deal-breakers; most other social signals are weak or moderate alone.
- Context sets danger windows: presales without vesting, news-jacked clones, instant graduations, unlock dates and listing rumours.
- Every signal has a false-alarm case; reading that column honestly prevents both FOMO buys and paranoid exits.
- Static signals can change: re-check owners, authorities, LP and dev wallets while you hold.
- Pair this library with Part 2 (moon signals) but never let moon signals argue you out of a deal-breaker.

---

## Quick-reference card

**🔴 Deal-breakers — stop unless the false-alarm case clearly applies**

| Area | IDs |
|---|---|
| Solana authorities & extensions | R-01 mint authority · R-02 freeze authority · R-03 permanent delegate · R-04 default-frozen accounts |
| EVM contract | R-08 unverified · R-09 uncapped tax setter · R-11 hidden mint · R-13 fake renounce · R-15 sell sim fails |
| Liquidity | R-17 LP in wallet · R-21 LP removals · R-23 liquidity falling faster than price · R-27 fake burn · R-28 "migrate" requests |
| Holders & supply | R-33 bundled creation buys · R-35 shared funding · R-42 supply increased |
| Dev & insiders | R-45 serial rugger · R-46 funding linked to rugs · R-49 linked wallets sell every pump |
| Trading | R-59 no sells · R-60 privileged sellers only · R-61 hidden sell tax · R-69 crash + liquidity drop · R-72 failed sells reported |
| Social | R-89 impersonation · R-91 drainer links · R-99 socials deleted |

**Order of checks (≈5 minutes)**
1. Contract address from an official source → explorer (→ 17.4).
2. Safety checker ×2 → authorities, extensions, tax, sell simulation (R-01–R-16).
3. LP owner, lock %, unlock date, all pools (R-17–R-30).
4. Holders ex-contracts + bundle/sniper/insider % + cluster map (R-31–R-44).
5. Dev history, funding, transfers out (R-45–R-58).
6. Trade feed: sells succeeding? who is selling? (R-59–R-72).
7. Volume vs liquidity vs unique wallets (R-73–R-86).
8. Socials: account history, claims, how hard questions are handled (R-87–R-100).
9. Launch format, clones, danger dates (R-101–R-114).

**Heuristic tally (personal discipline tool, not a measured probability)**
- ⚪ = 1 · 🟡 = 2 · 🟠 = 4 · 🔴 = automatic no. Group correlated signals first.
- Example thresholds: ≥ 6 → skip · 3–5 → tiny pre-sized position with a written exit · < 3 → normal sizing. Set your own, in advance (→ 8.2, 17.26).

**Mid-trade emergency triggers → act first, investigate after (→ 17.28)**
- Liquidity falling (R-21, R-23) · dev/linked wallets dumping (R-49) · sells failing (R-72) · socials deleted (R-99) · supply increased (R-42).

> Not financial advice. If you have already been rugged or drained, go to → 16.8 "I've been scammed" emergency checklist.
