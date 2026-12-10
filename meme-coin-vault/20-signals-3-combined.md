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

## 20.20 — Signal combinations most predictive of rugs

**Level:** 🟡 Intermediate → 🟠 Advanced

**What it is**
- A catalogue of named *clusters* of rug signals that tend to appear together, because each cluster is the visible footprint of one underlying scam mechanism.
- The idea: single rug signals are often false alarms, but when three or four signals that one mechanism would produce show up together, the false-alarm explanations stop fitting all of them at once.
- Each combination is named (e.g. "The bundled pump", "The KOL exit ramp") so you can recognise it as a whole pattern in seconds, the way a doctor recognises a syndrome rather than ticking off symptoms.
- Combinations are labelled **RC-1, RC-2…** (rug combination) to keep them separate from the individual signal IDs used across the library.
- These are descriptions of how rugs *look from the outside*, written for defence; they are not and must not be read as instructions.

**What it's used for**
- Fast pattern recognition: two signals from a known combination should send you looking for the third and fourth immediately.
- Upgrading weak or moderate individual signals: three ⚪/🟡 signals that belong to the same combination are, together, roughly a 🟠 Strong or 🔴 Deal-breaker read.
- Exit decisions on open positions: seeing the second stage of a combination (e.g. dispersal after bundling) is your cue to leave (→ 17.28).
- Post-mortems: naming which combination caught you tells you which check to add to your routine (→ 17.29).
- Explaining risk to others in plain language — "this looks like a KOL exit ramp" is clearer than a list of on-chain facts.

**How to use it**
1. Run your normal checks (→ 16.2, 16.1) and write down every rug-side observation, including weak ones you'd normally ignore.
2. Scan the table below for any combination where you already have two or more of the listed signals.
3. For each match, actively look for the remaining signals in that combination — you now know exactly what to check next.
4. Treat a combination as **confirmed** when you have most of its signals and they are linked by the same wallets, accounts or timing.
5. Treat any confirmed combination as overriding moon signals: do not buy, and if holding, follow your exit protocol.
6. If you only have a partial match, count it as one 🟠 Strong rug signal in the score (→ 20.23), not as several separate small ones.
7. Record which combination it was and what the outcome was; over time you learn which ones are most reliable in the current market.

**Why it's good**
- Patterns are far harder to explain away than single signals, so they cut through the "every coin has some red flags" rationalisation.
- They make your checking efficient: the combination tells you which next check is most likely to be decisive.
- They map directly to known scam mechanisms in Section 9 and Section 17, so each combination has a ready-made explanation and defence.
- They make the scoring more honest by grouping correlated signals that come from one mechanism.

**Why it's bad / risks / limitations**
- Scammers adapt: once a pattern is widely known, they change the visible parts (e.g. funding sybils via CEX withdrawals so Bubblemaps shows no links).
- Partial matches are common in legitimate coins too — a fast curve plus a KOL post can happen with no insider at all.
- Naming a pattern can create false certainty; a named label is still a probability statement, not a verdict.
- Combinations are mostly retrospective knowledge — written from rugs already seen — so a novel scam may match none of them.
- Data latency (indexers lagging by seconds to minutes ⏳) means that stage two of a combination may already be happening before your tools show stage one.

**Expert notes**
- The strongest combinations involve **the same wallets** doing several things (bundling, then dispersing, then selling); link-by-wallet beats link-by-timing beats link-by-coincidence.
- Watch the **sequence**, not just the set: most rug combinations unfold in a predictable order (accumulate → manufacture attention → distribute → exit), so the stage you're seeing tells you how much time remains.
- "Hard" combinations (code-level: modifiable tax, active mint, Token-2022 trapdoors) are binary — one signal is enough. "Soft" combinations (market-level: bundles, KOL timing) need several signals together.
- Several of these combinations can stack in one token; a celebrity launch can also be a bundled pump and a KOL exit ramp at the same time.
- The most common rug combination on launchpad tokens is market-level, not code-level, because standardised launchpad contracts remove many code tricks (→ 9.1, 17.17).
- A combination doesn't need a "rug pull" in the narrow sense to cost you everything — a coordinated insider dump with liquidity left in place still takes the price to near zero (→ 9.3, 9.7).
- Expect *cosmetic* moon signals to be bolted onto rug combinations: paid profile, boosted trending, renounced contract — the cheap, visible bits are exactly what a scammer pays for.
- Speed is a tell: genuine communities rarely achieve thousands of holders, multiple KOL posts and a paid profile in the first few minutes; manufactured launches often do.

**Worked example (hypothetical)**
- $DRIP launches on a Solana launchpad and graduates within about a minute; GMGN flags a large bundle share and the top 20 holders are mostly fresh wallets — two signals from "The bundled pump" (RC-1).
- You look for the rest: three KOLs post the CA within the same five minutes, and two of the KOL-linked wallets you know of bought in the first block — this adds "The KOL exit ramp" (RC-3).
- Holder count jumps from 300 to 1,400, but most new holders received tokens by transfer from three of the bundle wallets — "Dispersal before the dump" (RC-13).
- Three overlapping combinations from one cluster of wallets: verdict is a firm no trade, regardless of the clean, standard contract and burned LP.

### Rug combination table

| Combo | Name | Signals that appear together | Why together it's damning | Defensive response |
|---|---|---|---|---|
| RC-1 | **The bundled pump** | Launch-block buys from linked wallets · very fast curve fill/graduation · huge early volume · top holders are fresh wallets | One group owns much of the supply at near-zero cost and needs exit liquidity; every bullish-looking metric is them | Skip; check bundle %, launch-block buyers and funding (→ 9.6, 17.10) |
| RC-2 | **The fresh-wallet army** | Holder surge · near-equal balances · same funding source · Bubblemaps cluster | Holder count and "distribution" are manufactured; real concentration is hidden | Sample holders' funding; count the cluster as one wallet (→ 17.13) |
| RC-3 | **The KOL exit ramp** | KOL-linked wallets buy before posts · several KOLs post within minutes · insiders sell into the post spike | The posts exist to create buyers for wallets that already hold (→ 17.22) | Check KOL wallets vs post time; never buy the post candle |
| RC-4 | **The fake-renounce shuffle** | "Renounced" claimed · ownership moved to another wallet or proxy admin retained · tax/blacklist still adjustable | Code risk remains while marketing says it's gone (→ 17.25) | Verify owner and proxy admin yourself; simulate sells |
| RC-5 | **The lock-expiry cliff** | LP locked not burned · lock expiry near · dev quiet or shifting LP · team holding unlocked supply | Liquidity can legally be withdrawn on expiry; quiet devs before expiry are a classic precursor | Check locker expiry; exit before it if any other signal present |
| RC-6 | **The ghost chart** | High volume, low makers · flat holders · robotic candles · paid trending/boosts | Activity is simulated to attract real buyers into a coin nobody holds (→ 10.13, 17.14) | Treat volume as zero; judge holders and makers only |
| RC-7 | **The dev drip (slow rug)** | Dev wallet funds new wallets · each sells small amounts regularly · upbeat socials and "updates" | Distribution is disguised as normal selling; price bleeds while hope is maintained (→ 17.20) | Track dev outflows weekly; leave once confirmed |
| RC-8 | **The serial relauncher** | Deployer funded by a wallet linked to many dead tokens · copy-paste site and art · same TG admins | Past behaviour of the same operator is the best predictor (→ 17.12) | Check deployer funding and past launches; skip on any match |
| RC-9 | **The honeypot lure (EVM)** | Only buys in the tx list · unverified or proxy contract · high or undisclosed tax · trending | Buyers can't sell; volume is one-way by design (→ 9.4) | Simulate sell; look for successful sells from non-owner wallets |
| RC-10 | **The CTO trap** | "Dev abandoned it" story · original insiders still hold big bags · CTO leaders linked to launch wallets | A takeover is staged to restart hype and sell remaining supply (→ 17.21) | Bubblemap CTO leaders vs launch wallets |
| RC-11 | **The celebrity insider** | Famous name · rushed launch · large team allocation · thin/one-sided liquidity · early extraction | Insiders capture the attention wave and extract liquidity (→ 13.11, 17.23) | Check allocation, vesting and LP structure before anything else |
| RC-12 | **The Token-2022 trapdoor** | Permanent delegate, transfer hook or active freeze authority · new token · aggressive promotion | The code can seize, block or tax your tokens whatever the chart says (→ 17.19) | RugCheck extensions; any unexplained one is a no |
| RC-13 | **Dispersal before the dump** | Big wallet splits to many wallets · holder count up via transfers · top-10 % falls · then those wallets sell | Concentration is hidden to pass holder checks before selling | Check how new holders received tokens (transfer vs swap) |
| RC-14 | **The copycat ticker** | Same name as a trending coin · created after it · CA in replies/DMs · small liquidity | You're buying the imitation; the original keeps the attention | Get the CA from the original's official source (→ 16.2) |
| RC-15 | **The migration phish** | "V2 / migration / claim" announcement · new site · request to connect wallet or send tokens | It's a drainer or a supply swap, not a migration (→ 2.10) | Verify on multiple long-standing official channels; use a burner |
| RC-16 | **The paid-attention mirage** | Profile, boosts, ads and KOL posts all within minutes of launch · holders and makers lag far behind spend | Marketing budget is outrunning organic demand — spend is recouped from buyers | Compare makers/holders growth with visible spend |

**Related:** → 9.15 Master red-flag checklist · → 17.24 Chart patterns that precede rugs · → 17.26 Rug-risk scoring · → 17.28 Exit protocols · → 20.22 Side-by-side table · → 20.23 Decision matrix

---

## 20.21 — Signal combinations seen behind past runners

**Level:** 🟡 Intermediate → 🟠 Advanced

**What it is**
- The moon-side mirror of 20.20: named clusters of moon signals that tend to appear together in coins that went on to large multiples, labelled **MC-1, MC-2…**.
- Each combination reflects a real mechanism of sustained demand — spreading culture, widening ownership, independent conviction, structural upgrades — rather than a single loud number.
- These are drawn from patterns discussed across the vault's case studies (→ Section 13) and the early-winner track (→ Section 18), described generically rather than as claims about any one coin.
- **Survivorship bias warning:** these combinations are visible in winners partly because we only study winners; many coins showed the same combination and still died.
- A matching combination raises the *odds* of a run from very poor to merely poor-to-fair; it never makes a coin "safe" or "certain".

**What it's used for**
- Distinguishing a coin with a mechanism for demand from a coin with merely a loud chart.
- Deciding position size and holding period: combinations built on culture and widening distribution justify more patience than ones built on a single catalyst.
- Knowing what *breaks* a runner — each combination has a typical failure mode you can watch for.
- Building a watchlist: partial combinations are reasons to monitor, not reasons to buy.
- Balancing the rug-side analysis: after a token passes the gates, these combinations tell you whether there's any upside worth the remaining risk.

**How to use it**
1. Only start here after the token has passed the hard gates (code, liquidity, no confirmed rug combination — → 20.20, 16.2).
2. Write down every moon-side observation and check which have actually been resolved (→ 20.19) rather than assumed.
3. Match them against the table and note any combination where you have most of the signals.
4. Check the combination's **typical failure mode** and look for early signs of it right now.
5. Count a confirmed combination as one strong moon input (🟢, occasionally 💎 for the rarest) in the score, not as several separate signals.
6. Decide size and exit plan based on the combination's typical shape — a catalyst spark fades faster than a staircase grind.
7. Re-check the combination at each market-cap milestone (→ 18.22); combinations dissolve, and when they do your thesis is gone.

**Why it's good**
- Combinations describe *why* demand might persist, which is what separates a run from a spike.
- They are harder to fake end-to-end than single signals: faking organic holder growth, cross-platform spread *and* independent smart money at once is expensive.
- Naming the failure mode in advance protects you from holding through the moment the thesis breaks.
- They push you to wait for confirmation that most impulsive buyers skip, at the cost of a higher entry.

**Why it's bad / risks / limitations**
- Survivorship bias is built in — we saw these combinations because those coins became famous.
- By the time a combination is fully confirmed, much of the move may have happened; early entries necessarily rely on partial combinations.
- Insiders can and do imitate parts of these combinations (e.g. staggered, varied-size buys to fake an organic breakout).
- Market regime dominates: in a falling market or after a meta has peaked, even perfect combinations fail at high rates (→ 7.4, 7.6).
- A good combination says nothing about *your* exit — many people correctly identified runners and still round-tripped (→ 14.4).

**Expert notes**
- The most durable combinations mix **different kinds** of evidence: cultural (meme spreading off-chain), structural (distribution widening on-chain) and behavioural (holders retaining through dips).
- Watch for the **top-10 share falling while market cap rises** without dispersal transfers — it means new money is buying from early holders and ownership is genuinely widening.
- Organic runners usually have **ugly moments**: dev sells, a sharp shakeout, FUD threads. A perfectly smooth story is more often a manufactured one (→ 18.31).
- Independent conviction is the scarce ingredient — many unrelated wallets and accounts making the same bet for their own reasons.
- Catalyst-only runs (one news event, no culture) tend to be short; culture-plus-distribution runs tend to have second and third legs (→ 18.23).
- On launchpads, the graduation itself is not the signal; what happens in the hour after migration is (→ 18.10).
- Cross-platform spread (TikTok, Reddit, non-English communities — → 18.20) is valuable because it brings buyers who aren't already holding other memes, i.e. new money rather than rotation.
- Each confirmed moon combination still sits on top of residual rug risk; size as if the rug-side analysis could be wrong.

**Worked example (hypothetical)**
- $NUBB has been live for four days at around $3M market cap; holder count has risen every day and the top-10 (excluding the pool) has fallen from about 28% to about 17% with no dispersal transfers — part of "The holder-floor build" (MC-10).
- Its chart shows higher lows after two 50%+ shakeouts, with holder count retained through both — "The staircase grind" (MC-4).
- Three wallets with long, independent histories added through the dips — part of "The stealth accumulation" (MC-5), though not yet confirmed.
- No catalyst and no major KOL coverage yet: the combination is structural rather than attention-driven, which supports a small starter position with a written exit ladder (→ 16.4) — and an explicit failure trigger if holders start falling while price holds.

### Runner combination table

| Combo | Name | Signals that appear together | Why together it matters | How it still fails |
|---|---|---|---|---|
| MC-1 | **The organic breakout** | Makers, holders and volume rising together · varied trade sizes · low insider/bundle share · clean contract and LP | Demand is broad-based and not manufactured; many independent buyers | Attention moves to a newer coin; early holders take profit into it and no new wave arrives |
| MC-2 | **The culture-catalyst spark** | A real-world viral moment · this coin becomes the canonical CA · spreads beyond crypto Twitter | Attention from outside crypto brings new money (→ 18.16) | Story fades within days; dozens of copies split attention |
| MC-3 | **The CTO phoenix** | Dev dumped early · supply cleaned up · genuine new community · holders grow for days (→ 18.24) | The worst seller has already sold; what remains is conviction | Fake CTOs (→ 20.20 RC-10); community burns out without a meme engine |
| MC-4 | **The staircase grind** | Higher lows over days · holder count rising through dips · steady (not spiky) volume | Sellers are being absorbed by new holders at rising prices | A single large holder exits and breaks structure; volume dries up |
| MC-5 | **The stealth accumulation** | Independent aged, profitable wallets accumulating · before socials get loud · no links to launch cluster | Experienced money is taking risk before the crowd (→ 18.17) | "Smart" wallets were wrong, or were faked (→ 18.18); they exit first |
| MC-6 | **Clean graduation with follow-through** | Steady curve fill by many buyers · holds above migration price · new holders keep arriving post-migration | Demand survived the point where snipers usually dump (→ 18.10) | Post-migration bleed as curve buyers take profit |
| MC-7 | **The meta leader** | First or largest coin of a new meta · copycats launch *around* it · it's the reference ticker | Leaders of a meta tend to capture a disproportionate share of its flows (→ 7.2) | Meta ends abruptly; a later coin steals leadership |
| MC-8 | **The second-leg reclaim** | 50–80% retrace with insiders and LP unchanged · holders retained · reclaim of prior range with volume | The shakeout cleared weak hands without breaking the holder base (→ 18.23) | Reclaim fails and becomes a lower high; distribution resumes |
| MC-9 | **The cross-platform spill** | TikTok/Reddit/4chan/non-English activity before CT notices · rising fresh but diverse wallets | New buyers outside the usual meme pool (→ 18.20) | Off-platform buzz never converts to buyers, or converts to a copycat CA |
| MC-10 | **The holder-floor build** | Holder count up daily · top-10 % falling as market cap rises · no dispersal transfers | Ownership genuinely widening; fewer wallets can crash it | Many small holders all sell together when sentiment turns |
| MC-11 | **The listing ladder** | Growing on-chain liquidity and holders · smaller CEX listings · then larger venues/perps interest ⏳ | Each venue adds new buyers and liquidity (→ 7.10) | "Sell the listing"; insiders use the listing as exit liquidity |
| MC-12 | **The meme-native community** | User-made memes and lore · engagement from aged accounts · no paid raids needed · criticism tolerated | The meme is self-propagating, which is the real engine of a meme coin (→ 18.4) | Culture peaks and goes stale; community moves to the next meme |

**Related:** → 7.14 What separates long-lasting memes · → 13.17 Lessons across case studies · → 18.3 What past winners had in common · → 18.25 Scoring early candidates · → 18.31 Traps disguised as gems · → 20.23 Decision matrix

---
