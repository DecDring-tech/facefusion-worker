# 20 — Rug Signals vs Moon Signals · Part 3: ⚖️ Double-Edged Signals & Reading Them Together

> Parts 1 and 2 split the signal library into **rug signals** and **moon signals**. Real tokens never arrive that tidy: the loudest
> things you see on a chart (a volume spike, a holder surge, a big KOL post) appear in the backstory of famous runners *and* famous rugs.
> This part catalogues those **double-edged signals (D-01…)**, names the **signal combinations** that have historically preceded rugs and
> runners, lays every category side by side, and gives you a **decision matrix and combined score** — then drills it on hypothetical tokens.
> **No signal is a guarantee.** Signals shift probabilities; most coins fail even with good ones. *Not financial advice.* ⏳ = time-sensitive.

**Contents**
- 20.19 Double-edged signals (look like both)
- 20.20 Signal combinations most predictive of rugs
- 20.21 Signal combinations seen behind past runners
- 20.22 Side-by-side table: rug vs moon, category by category
- 20.23 Decision matrix & combined score
- 20.24 Case drills: reading tokens signal by signal
- Part summary — key takeaways
- Quick-reference card

---

## 20.19 — Double-edged signals (look like both)

**Level:** 🟡 Intermediate → 🟠 Advanced

**What it is**
- A double-edged signal is an observation that shows up regularly in both rug histories and runner histories, so on its own it carries little or no directional information.
- Typical examples are a huge early volume spike, a fast-rising holder count, a concentrated top-10, a big KOL post, a dev who sold, or a "renounced" contract — each sits in the story of coins that went to zero and coins that did 100x.
- They are dangerous precisely because they are the *loudest* things on DexScreener or a trading terminal, visible in seconds, and people tend to read them in whatever direction they already hoped for (confirmation bias → 14.7).
- What decides the meaning is almost never the size of the signal but its **provenance** (which wallets or accounts produced it), its **timing** (relative to launch, KOL posts, migration, lock expiry) and its **follow-through** (what happens in the next minutes to days).
- This topic catalogues them as **D-01, D-02…** and gives, for each, the specific test that "resolves" it towards a rug-leaning or moon-leaning read.
- **Resolution scale used in this part** (double-edged signals have no direction until tested, so they get a resolution state instead of a strength):
  - ❓ **Unresolved** — you have seen it but not tested it; it is *uncertainty*, not evidence, and it must not be counted in either direction.
  - ↘️ **Resolved rug-side** — the test points to manipulation; now rate it on the Part 1 rug scale (⚪ Weak · 🟡 Moderate · 🟠 Strong · 🔴 Deal-breaker).
  - ↗️ **Resolved moon-side** — the test points to organic demand; now rate it on the Part 2 moon scale (⚪ Weak · 🟡 Moderate · 🟢 Strong · 💎 Rare/strongest).
  - ⇄ **Irreducible** — the tests disagree, the data is unavailable, or it is genuinely both (insiders *and* real buyers); it feeds the uncertainty penalty in 20.23.
- Each signal in the table also carries a **swing rating** (Low / Medium / High): how much your overall verdict can change once that signal is resolved, which tells you where to spend your next five minutes.

**What it's used for**
- Stopping double counting: a KOL post, the volume spike it causes and the trending rank that follows are one event, not three bullish signals.
- Prioritising research under time pressure — resolve the high-swing unresolved signals first and ignore low-swing ones until later.
- Feeding the uncertainty term of the combined score (→ 20.23), so a token you don't understand gets a smaller position even if it "looks great".
- Explaining post-mortems honestly: "it had huge volume and 5,000 holders" is not a reason it should have worked, and this table shows why.
- Training the habit that matters most in this section: separating the *observation* ("volume is $4M in an hour") from the *interpretation* ("people want this coin").

**How to use it**
1. Write the loud observation down exactly — the number, the time, and where you saw it — before you interpret it.
2. Find the matching D-signal in the table below and read both columns, deliberately reading the column you *don't* want to be true first.
3. Run the "How to tell which" test with the tool named (DexScreener, Solscan/Etherscan, GMGN, Bubblemaps, RugCheck, Honeypot.is — ⏳ tool features change).
4. Apply the **who / when / what next** triad: who produced it (wallet or account provenance), when relative to other events, and what happened in the following window.
5. Mark the result ❓, ↘️, ↗️ or ⇄, and only then give it a strength on the Part 1 or Part 2 scale.
6. If it stays ❓ or ⇄ after the test, treat it as a size-reducer, not a reason to buy or a reason to panic.
7. Set a re-check time: many double-edged signals resolve themselves within 30–120 minutes of order flow (heuristic), and a signal resolved at launch can flip later.
8. Log the signal and its resolution in your journal (→ 16.5) so you can later measure which tests actually predicted outcomes for you.

**Why it's good**
- It defuses the single most common beginner mistake — buying because the chart is loud — without making you dismiss loud charts that are genuinely organic.
- It converts vague unease into a concrete test you can finish in a few minutes, which beats both blind aping and endless scrolling.
- It makes your process adversarial-aware: anything that is easy to see is easy to fake, and this table assumes that by default.
- It produces cleaner inputs for scoring (→ 20.23) because only *resolved* signals carry weight.

**Why it's bad / risks / limitations**
- The tests themselves can be gamed: insiders age wallets, fund them through CEX withdrawals or bridges, and vary trade sizes specifically to pass these checks (→ 17.10, 17.13).
- Resolving takes time, and in the first minutes of a launch the price can move several-fold while you check — accept that some winners will be missed.
- Some signals are genuinely both at once: insiders can drive a real run and then dump into it, so "is it a rug or a runner?" can have the answer "a runner, until it is a rug".
- Over-analysis is a real failure mode; a twenty-row table used as a reason never to decide is as useless as no table.
- Data sources disagree (holder counts, "smart wallet" labels and bundle percentages differ across terminals ⏳), so a resolution based on one tool is weaker than it looks.

**Expert notes**
- Default unresolved signals to the **base rate**, and the base rate for a random new launch is poor — most tokens fail (→ 18.1, 7.13), so "unknown" leans negative by default.
- The costs are asymmetric: missing a runner costs you an opportunity, while misreading a rug costs you the position. Ties therefore resolve towards the rug side.
- **Provenance beats magnitude.** A $50k buy from a wallet with a two-year history of independent trades says more than $500k of volume from wallets funded ten minutes ago.
- Meaning depends on stage: 30% held by the top-10 on a bonding curve where the curve itself is a "holder" is routine; 30% held by non-pool wallets at a $5M market cap is a serious exposure.
- Meaning depends on regime: in a hot meme season volume spikes and holder surges are common and therefore less informative; in a quiet market the same spike stands out more (→ 7.4).
- Any signal that becomes popular as a "moon tell" gets manufactured — "smart wallets bought", "DEX paid", "renounced" and "CTO" have all been used as marketing by bad actors (→ 18.31).
- The most informative double-edged signals are those whose *follow-through* you can watch cheaply: holder retention after a dip, whether top wallets sell into strength, whether makers keep rising.
- Watch for **dispersal**: insiders splitting a large bag across many wallets raises the holder count and lowers top-10 concentration at the same time, flipping two signals bullish while risk is unchanged.
- Read "who paid for this?" behind every visibility signal (boosts, trending, ads, KOL posts) — on its own it's neutral, but if the payer is the same cluster that holds the supply, it is distribution marketing.
- Resolved signals decay: a clean holder map at launch says little about the same token a week later, so re-resolve on any position you're still holding (→ 17.27).

**Worked example (hypothetical)**
- You see a new Solana token, $FIZZ, at $400k market cap with $2.1M of volume in its first hour and 1,900 holders — two loud double-edged signals (D-01, D-02).
- Test D-01: DexScreener shows ~14,000 transactions but only ~600 makers, and many buys are an identical size repeated every few seconds — that leans ↘️ (bot-made volume).
- Test D-02: sampling 15 new holders on Solscan, 11 were funded with similar SOL amounts by the same intermediate wallet within the same few minutes — ↘️ again.
- Both signals that looked bullish resolve rug-side as a correlated cluster (one bundling operation explains both), so they count once, as a 🟠 Strong rug signal rather than two weak moon signals.
- Verdict: no trade. Had the makers been rising with volume and the holders funded from diverse CEX withdrawals and old wallets, the same numbers would have resolved ↗️.

### Double-edged signal table

> Swing = how much your verdict can change once the signal is resolved. Tool names are examples ⏳.

| ID | Signal | Reads as RUG when… | Reads as MOON when… | How to tell which |
|---|---|---|---|---|
| D-01 | **Huge early volume spike** (swing: High) | Few unique makers vs transactions; repeated identical trade sizes; holder count flat while volume explodes; spike lines up with dev/bundle wallets selling | Makers and holders rise in step with volume; trade sizes varied; buys keep arriving over hours, not one burst | DexScreener txns vs makers; holder delta over the same window; GMGN top traders checked for linked wallets (→ 6.10, 17.14) |
| D-02 | **Fast holder-count growth** (swing: High) | New holders are fresh wallets funded by one source minutes earlier, with near-equal balances, or arrive by *transfer* rather than swap | Holders funded from varied sources (different CEXs, old wallets), varied sizes, and they stay through the first dip | Sample 10–20 new holders on Solscan/Etherscan: funding source, wallet age, how tokens arrived; Bubblemaps (→ 6.7) |
| D-03 | **High top-10 concentration** (swing: High) | Top wallets are linked to the deployer or launch-block buyers and have not yet sold | The "concentration" is the pool, bonding curve, burn address, CEX hot wallet, or independent open-market buyers | Label every top-10 wallet; exclude pool/curve/burn/CEX; check each wallet's buy tx and funding (→ 6.6) |
| D-04 | **Dev still holds tokens** (swing: High) | Holding is undisclosed, came from a bundled launch, or has been moved to fresh wallets | Small, bought on the curve like everyone else, disclosed, unchanged through pumps, or locked/vested on-chain | Follow the deployer's token transfers out; check for "split then sell" patterns (→ 6.8, 17.12) |
| D-05 | **Dev sold** (swing: Medium) | Large share sold into the first pump, often through several wallets, then silence; dev still holds authorities or other bags | Routine small creator-buy sold on a launchpad, after which the coin was picked up by a genuine community (→ 4.14) | How much, how fast, through how many wallets, and does the dev still control anything? Is the remaining supply widely held? |
| D-06 | **"Renounced" / authorities revoked** (swing: High) | Renounce came *after* malicious setup (tax set high, blacklist set), or ownership was transferred to another controlled wallet, or a proxy admin still exists | Clean standard contract with owner = zero address, no proxy, fixed or zero tax; on Solana mint & freeze authority null and no risky Token-2022 extensions | Read verified source & owner/proxy admin on Etherscan; RugCheck mint/freeze/extensions on Solana (→ 17.6, 17.18, 17.19, 17.25) |
| D-07 | **Big KOL post** (swing: High) | KOL-linked wallets bought cheap *before* the post and sell into it; several KOLs post within the same minutes; KOL has a call-and-dump history | KOL bought at or after the public price and holds; post is followed by organic sharing from accounts that weren't paid | Known KOL wallets on GMGN/Arkham ⏳, buy time vs post time, KOL's past calls (→ 7.8, 17.22, 18.19) |
| D-08 | **Trending on DexScreener / terminals** (swing: Medium) | Rank driven by paid boosts plus volume bots; drops instantly when boosts expire | Rank held by real transactions and makers; stays trending without new boosts | Boost indicator & count ⏳; makers vs txns; does rank survive over hours? (→ 11.10) |
| D-09 | **Paid DexScreener profile / ads** (swing: Low) | Paid within minutes by the same cluster holding bundled supply — marketing for an exit | Paid by a community or a dev with a clean track record investing in visibility | Payer is rarely visible; give it little weight either way and lean on other signals |
| D-10 | **Very fast bonding-curve fill / graduation** (swing: High) | Curve filled in seconds or a few blocks by bundles/snipers who hold a large share at migration and dump on the new pool | Steady fill over many minutes or hours by many independent buyers; price holds after migration | Time to graduate; % of supply held by early buyers at migration; post-migration flows (→ 4.5, 4.6, 18.10) |
| D-11 | **Sharp 50–80% drawdown** (swing: High) | LP removed or reduced, dev/insider wallets sold, bids don't return, holders fall | Normal meme shakeout: insiders unchanged, LP unchanged, holder count retained, price reclaims levels | Who sold in the dump candle(s); LP before/after; holder count before/after (→ 8.11, 18.23) |
| D-12 | **Flat, tight range after launch** (swing: Medium) | Volume bots pinning price while insiders distribute; holder count falls or stays flat | Accumulation base: rising holders, shrinking sell sizes, top wallets not selling | Holder trend and top-wallet flows during the range |
| D-13 | **Straight-line chart, no pullbacks** (swing: Medium) | One entity or a linked group buying to build exit liquidity; buys concentrated in few wallets | Broad FOMO wave with many independent buyers of varied sizes | Unique buyers per candle, size distribution, wallet linkage |
| D-14 | **Very loud Telegram / X community** (swing: Medium) | Bot replies, raid farms, paid shillers, new or renamed accounts, identical messages | Long-standing accounts, user-made memes and lore, criticism tolerated, engagement continues without raids | Account ages and history, reply quality, admin behaviour (→ 17.15, 18.14) |
| D-15 | **Anonymous dev** (swing: Low) | Fresh deployer wallet with no history, or a history of dead launches | Normal for meme coins; long-standing pseudonymous reputation; or dev irrelevant because coin is community-run | Judge the wallet's history, not the face (→ 6.8) |
| D-16 | **Doxxed or celebrity-linked launch** (swing: High) | Large team/insider allocations, one-sided or thin liquidity, rushed launch, insiders extracting early (→ 13.11) | Genuine cultural attention with transparent allocations, vesting and deep liquidity (→ 13.10, 7.11) | Allocation and vesting on-chain, LP design, who bought first (→ 17.23) |
| D-17 | **LP locked (rather than burned)** (swing: Medium) | Short lock, obscure locker, only part of LP locked, expiry approaching, dev retains other LP | Long lock on a reputable locker covering most LP, expiry far away | Locker contract, amount locked vs total LP, expiry date ⏳ (→ 4.10, 17.25) |
| D-18 | **Single large whale buy** (swing: Medium) | Whale funded by deployer/insider cluster, recycling profits, or buy is part of wash trading | Aged, independently profitable wallet buying on the open market | Wallet funding source, age, past PnL, links to the launch cluster |
| D-19 | **"Smart wallets" buying** (swing: High) | Wallets labelled "smart" are insiders, farmers, or bot-built PnL; they bought before public launch | Several independent wallets with long real track records accumulating at public prices | Check each wallet's history and links yourself (→ 18.17, 18.18) |
| D-20 | **Community takeover (CTO)** (swing: High) | Original insiders still hold large supply and the "CTO" leaders are linked to them (→ 17.21) | Dev gone, supply genuinely spread, new leaders hold modest bags bought on market | Bubblemaps of top holders vs original launch wallets; who funds the CTO marketing |
| D-21 | **Migration / relaunch / ticker change** (swing: High) | Asks holders to send tokens, "claim", or connect wallets on a new site (drainer risk); new contract has different supply | Announced through long-standing verified channels, snapshot-based, contract verified and independently confirmed | Verify on multiple official channels; never connect a main wallet (→ 2.10, 9.11) |
| D-22 | **Buy/sell tax (EVM)** (swing: High) | Tax is modifiable by owner, high, or hidden in transfer logic; simulated sell fails | Low, fixed, disclosed tax with ownership renounced (some tax tokens have run) | Read source; Honeypot.is / GoPlus simulation ⏳ (→ 4.12, 17.8, 19.20) |
| D-23 | **More buys than sells (count)** (swing: Medium) | Many tiny bot buys vs fewer large sells — sell *volume* exceeds buy volume | Buy volume (USD), not just count, exceeds sells across many wallets | Compare buy/sell counts *and* USD volume on DexScreener (→ 18.12) |
| D-24 | **Holder spike right after a dump** (swing: Medium) | Holders arrive via transfers from a big wallet (dispersal to hide concentration before more selling) | Holders arrive via swaps — dip buyers | Check whether new holders' first tx is a transfer or a swap |
| D-25 | **CEX / perps listing** (swing: Medium) | Small paid listing used as exit liquidity; insider wallets deposit to the exchange before the announcement | Major-venue listing that brings new buyers while on-chain holders keep growing | Listing venue tier; deposits from top holders to the CEX before/after (→ 7.10, 10.15) |
| D-26 | **Versions on several chains** (swing: Medium) | Unofficial copies, or "official" bridged versions whose bridge/minter is controlled by an insider | Genuine expansion announced through official channels with verified bridge contracts | Official channels; bridge contract ownership (→ 19.24) |
| D-27 | **Many same-name copycats** (swing: Medium) | *You* are on a copy: launched after the original, small liquidity, CA posted in replies | Copies signal the meme is hot; the original gets the attention | Earliest + largest liquidity + community-acknowledged CA (→ 16.2) |
| D-28 | **News-catalyst coin (viral animal, event)** (swing: High) | Opportunistic bundled launch that dies within hours as a dozen others compete | The one that becomes canonical for the story, with organic holder growth (→ 13.15) | First credible launch, liquidity, which CA the story's community adopts (→ 18.16) |
| D-29 | **Buyback / burn announcements** (swing: Medium) | Promised but not on-chain, or "burns" sent to a wallet that isn't a burn address | Verifiable on-chain buybacks/burns, e.g. creator-fee buybacks, repeatable over time ⏳ | Check the tx and destination address (→ 19.16) |
| D-30 | **Low liquidity relative to market cap** (swing: Medium) | Post-migration LP small and controlled by dev; large exits crush price | Early stage on a bonding curve (the curve is the liquidity); LP burned | LP-to-mcap ratio, who owns the LP, price impact for your size (→ 6.9, 10.4) |
| D-31 | **Lots of fresh wallets buying** (swing: High) | Sybil wallets funded by one source in sequence | Genuine newcomers arriving during a viral moment, funded from many CEXs and on-ramps | Funding source diversity and timing (→ 17.10) |
| D-32 | **No socials / silent launch** (swing: Low) | No commitment at all — launch and dump | Stealth organic start; community builds socials later | Watch whether holders hold and whether socials appear organically |

**Related:** → 6.10 Volume authenticity · → 6.7 Bubblemaps · → 9.6 Bundled launches · → 17.10 Bundle detection · → 17.13 Cluster analysis · → 18.11 Holder growth · → 18.18 Fake smart wallets · → 18.31 Traps disguised as gems

---
