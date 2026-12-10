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
