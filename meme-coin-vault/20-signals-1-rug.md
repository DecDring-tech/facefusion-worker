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
