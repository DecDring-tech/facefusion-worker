# 21 — Hype, Social Media & Virality · Part 3: 🟠 The "1,000 Versions" Problem — Picking the Winner

> **Level:** 🟠 Advanced. Assumes you know DexScreener and terminals (→ 6.2, 6.14), holder and cluster analysis (→ 6.6, 6.7), liquidity (→ 6.9), the news-to-coin pipeline (→ 21.6) and ticker quality (→ 21.16).
>
> **Overview:** Every viral moment now produces dozens to thousands of tokens with the same name within hours. Usually one (sometimes two) gets most of the money and attention, and almost all the others go to zero. This part is about the question people ask most: **"which of the 1,000 versions will blow?"** You get a step-by-step **copycat triage workflow**, the signals that have historically separated the winner from the copies, how source endorsements, chain choice and timing work, and the traps (fake "official" tokens, swapped contract addresses, fake endorsements) built to catch people asking exactly this question.
>
> **Honest framing:** nobody can reliably tell in advance which version wins. The market crowns a token through a messy social process, and the leader sometimes flips. **The first deployed token often does not win.** What you *can* do is quickly throw out the 95%+ that are clearly dead, scams or late copies, and then size small bets on the one or two that the market is actually converging on. Examples below are documented events, with figures labelled approximate. Not financial advice. UK reader: gains and losses are taxable events (→ 12).

**Contents**
- 21.17 — Why every viral moment spawns hundreds of copycat tokens
- 21.18 — The canonical-token problem: how the market crowns "the one"
- 21.19 — Signals of the version that wins (first mover vs first to traction, liquidity, holders, CA consensus) — **includes the full copycat triage workflow and signal table**
- 21.20 — Source acknowledgement: when the meme's creator/subject endorses a token
- 21.21 — Liquidity gravity & Schelling points: why the leader keeps winning
- 21.22 — Ticker wars: same name, different contracts & chains
- 21.23 — Which chain the winner lives on: following mindshare
- 21.24 — Time to dominance: when to wait and when to act
- 21.25 — Copycat traps: fake "official" tokens, swapped CAs & fake endorsements
- 21.26 — Beta plays & derivatives ("the wife", "the son") — and why most die
- Part summary · Quick-reference card

---

## 21.17 — Why every viral moment spawns hundreds of copycat tokens

**Level:** 🟠 Advanced

**What it is**
- A "copycat" is any token that reuses the name, ticker, image or story of something already getting attention: a viral animal, a celebrity post, a news event or an existing meme coin that is pumping.
- On launchpads such as pump.fun, LetsBonk and Four.meme ⏳, creating a token costs very little and takes under a minute, so the cost of "taking a shot" at a trending name is close to zero (→ 4.5).
- Because the token name and ticker are free text, nothing stops hundreds of people deploying `$MOODENG`, `$PNUT` or `$TRUMP` on the same day. Only the **contract address (CA)** is unique (→ 17.4).
- The result is a burst: within minutes of a big viral moment, search results on DexScreener, GMGN or the launchpad fill with same-named tokens across several chains.
- Security firm Blockaid reported that on the official TRUMP token's launch day (January 2025) the number of malicious tokens with "Trump" in the name jumped from a daily average of roughly 3,300 to roughly 6,800. That gives a sense of the scale for a top-tier event (figures as reported).
- Copycats come in several kinds: **honest duplicates** (someone else also thought of it), **late copies** (deployed after one version is already running), **cross-chain copies** (same name on another chain), **"official" impersonators**, **beta/derivative plays** (→ 21.26) and **outright scams** (honeypots, bundled rugs).

**What it's used for**
- Understanding *why* you see 300 versions helps you stop treating each one as a separate opportunity. They are mostly lottery tickets printed by other people hoping you will buy them.
- It explains the shape of the opportunity: attention is shared out across many tokens at first, then concentrates into one (→ 21.18, 21.21).
- It tells you where the danger is: copies are where serial ruggers, bundlers and honeypot deployers hide, because buyers are rushing and searching by name (→ 9.6, 9.4).
- It frames your job: not "find a coin about X" but "find the one coin about X the market is converging on, or skip".

**How to use it**
1. When a viral moment breaks, assume copycats exist *before* you look. Never buy the first search result for a name.
2. Count the field: search the ticker and the full name on DexScreener and on a terminal such as GMGN ⏳, across all chains. Note roughly how many versions exist and how many have any meaningful liquidity.
3. Separate the field into three buckets: tokens with real liquidity and holders, tokens with a little activity, and dead or near-empty tokens (the large majority).
4. Note the deploy times. Tokens deployed *after* one version already has a clear lead are, by default, late copies that rarely overtake.
5. Check whether any deployer wallets are repeat launchers of copies (many terminals show "dev launched X tokens") (→ 6.8, 17.12).
6. Move only the top two or three candidates to full triage (→ 21.19). Ignore the rest completely.

**Why it's good**
- Knowing that copies are the default stops you from panic-buying the first token you see because it "might be the one".
- The flood is itself a signal: if a moment produces hundreds of copies, it has crossed a level of attention where one version may become large.
- Copies sometimes give a clean read on demand: if traders pile into the *leader* while copies stay flat, the market has already picked.

**Why it's bad / risks / limitations**
- Searching by name is exactly the behaviour scammers prepare for: lookalike tickers, copied images and fake "official" labels (→ 21.25).
- A large field of copies dilutes early liquidity, so even the eventual leader can look weak for the first hour.
- Many copy deployers are bots that clone trending names automatically, so "lots of copies" can come from automation rather than human interest.
- Some copies are deliberately built as honeypots or with hidden mint/freeze authority, especially on chains with fewer launchpad safety defaults (→ 9.4, 17.6).
- Survivorship bias: you remember the one MOODENG or PNUT that ran. You do not remember the hundreds of same-day copies that went to zero, and those are what most buyers actually bought.

**Expert notes**
- Copycat volume roughly tracks how *obvious* the name is. A one-word name everyone will search (a famous animal, a celebrity's name) gets more copies than a niche in-joke.
- On pump.fun-style launchpads, many copies never graduate from the bonding curve (→ 18.10). Graduation alone cuts most of the field.
- Sniper and bundle bots often hit the first few versions of a trending name automatically. Early charts across several copies can look strikingly similar because the same bots traded them.
- Copy waves come in a second burst when a leader pumps hard: people launch "the real one", "X on Base", "X 2.0" and the beta plays (→ 21.26).
- Experienced traders treat copies of a token that is *already* worth hundreds of millions as close to pure scam risk. The window for a different version to win is usually long closed by then.
- Some deployers launch the same name across several chains at once, hoping one catches. Shared deployer funding across chains is a sign of a farm rather than a community.

**Real examples**
- **MOODENG (September 2024):** after the pygmy hippo from Khao Kheow Open Zoo went viral, many Moo Deng tokens appeared. The Solana pump.fun version (launched around 10–11 September 2024) became the leader. A separate Ethereum token, reportedly launched about a week later, spiked roughly 480% in October 2024 after Vitalik Buterin mentioned it and sold tokens sent to him for charity, but it stayed smaller than the Solana leader (→ 13.15).
- **TRUMP (January 2025):** besides the Blockaid count above, Cointelegraph reported dozens of tokens (61 in its sample) presenting themselves as "official" TRUMP or MELANIA through ticker, branding or descriptions (→ 13.10).
- **Kekius Maximus (31 Dec 2024):** when Elon Musk changed his X display name to "Kekius Maximus", tokens with that name existed or were launched on Ethereum, Solana, BNB Chain and Base. An existing Ethereum KEKIUS token took most of the move; reports say numerous Solana copies did not get comparable traction.
- **Pesto (September 2024):** the baby king penguin from a Melbourne aquarium spawned several "Pesto" tokens with different contract addresses, including at least one flagged by a wallet's risk scanner for supply concentration (as reported). It is a typical "second animal of the season" copy wave.

**Related:** → 21.6 News-to-coin pipeline · 21.18 Canonical-token problem · 21.25 Copycat traps · 4.5 pump.fun & bonding curves · 9.6 Bundled launches · 17.4 Verify the contract address

---

## 21.18 — The canonical-token problem: how the market crowns "the one"

**Level:** 🟠 Advanced

**What it is**
- The **canonical token** is the version of a meme that the market collectively treats as "the real one": the one people mean when they say "$PNUT", the one CEXs list, the one KOLs post the CA for.
- There is no authority that decides this. No registry exists for meme names, and in most cases the person, animal or meme behind the token has nothing to do with it (→ 21.20).
- Canonical status is a **coordination outcome**: everyone wants to hold the version everyone else will hold, so they watch each other for clues (→ 21.21).
- The crowning usually happens fast (minutes to hours for news memes) but it is not final. Leaders can be flipped by a CEX listing, an endorsement, a rug or a migration (→ 21.22).
- Once crowned, the canonical token gets nearly all the **follow-on attention**: aggregator listings (CoinGecko/CoinMarketCap), CEX listings, news articles, and the "it's up 1,000%" headlines that bring in normies (→ 21.14).

**What it's used for**
- Framing the question correctly: you are not judging which token is *best*, you are predicting which one *other people* will settle on.
- Spotting when crowning has happened, so you stop doing triage and treat the leader as a normal (riskier, later-stage) trade.
- Recognising contested crowns (two versions with similar liquidity), where risk and volatility are highest.
- Avoiding the "it's cheaper, so it has more upside" trap: a copy at 1% of the leader's market cap is usually cheap because the market has rejected it, not because it is early.

**How to use it**
1. List the candidates and record, for each: liquidity, market cap, holders, 1-hour volume, age, chain (→ 21.19 workflow).
2. Ask: **is there a clear leader?** A common rough heuristic is that if one version has several times (for example 3–5x or more) the liquidity *and* holders of the next one, the market has largely chosen. This is a rule of thumb, not a law.
3. Check where social attention points: search the ticker on X and see which CA the larger accounts and the replies are posting (→ 21.12).
4. Check for **external stamps**: a CEX listing, a source acknowledgement, the meme's own community adopting one CA, or a DexScreener "community takeover" claim by an active group ⏳ (→ 11.8, 11.10).
5. If two versions are close, treat the situation as **contested** and either size very small or wait for one to pull away (→ 21.24).
6. Once a leader is clear, stop buying copies. Your decision becomes "do I want the leader at this market cap?" — a normal trade judgement (→ 18.22).

**Why it's good**
- It converts a hopeless question ("which of 1,000?") into a narrower, observable one ("which one is the market converging on?").
- Canonical tokens tend to have the deepest liquidity, so you can actually exit (→ 18.29).
- The crown attracts listings and coverage that other versions almost never get, which is where most of the outsized moves came from historically.

**Why it's bad / risks / limitations**
- By the time crowning is obvious, much of the easy upside may be gone. Clarity costs entry price.
- Crowning can be **manufactured**: bundled buys can create fake liquidity and holder counts, and paid KOLs can push a CA to make it *look* canonical (→ 9.6, 21.11).
- Canonical status does not protect you from the token falling 80–95% once attention fades; most news memes decay within days (→ 21.8).
- CEXs and aggregators sometimes back a different version than the DEX crowd did, flipping the crown overnight (see Neiro below).
- Cross-chain crowns can split: one chain's leader and another chain's leader can both survive, each with its own community (→ 21.23).

**Expert notes**
- Think of crowning as three stages: **scatter** (many versions, nobody sure), **convergence** (liquidity and CA posts piling onto one or two), **lock-in** (listings, aggregator pages, press call it by name). Most profit for triage players is made in late scatter / early convergence.
- The *replies* under big posts are one of the fastest tells: when people stop asking "which CA?" and start just posting one, convergence is underway.
- A token that gets a CoinGecko/CoinMarketCap page under the plain name, or the first CEX listing, often gets lock-in, because new buyers search there rather than DEX screeners (→ 11.11, 7.10).
- Names carrying "official", "real", "first" or "OG" are claims, not proof. Sometimes they win, often they are copies trying to borrow legitimacy (→ 21.25).
- Watch for "consensus washing": a group of wallets and accounts all pushing the same CA within minutes, from fresh accounts. Real consensus is messy and slower.
- The crown is easier to read on news memes (one obvious name) than on vague memes with several possible tickers, where the ticker itself is part of the fight (→ 21.16, 21.22).

**Real examples**
- **Neiro (September 2024):** Kabosu's owner (the original Doge dog) adopted a new dog, Neiro, in 2024, and several Neiro tokens appeared on Ethereum and Solana. On 16 September 2024 Binance listed "First Neiro On Ethereum" (NEIRO) for spot trading, while a *different* Neiro token was already on its perpetual futures. The spot-listed one reportedly jumped from roughly $15M to roughly $146M market cap in a day, while the rival fell roughly 37%. The CEX decision effectively re-crowned the field, amid public accusations and disputes (→ 7.10).
- **PNUT (November 2024):** among many Peanut the Squirrel tokens, the Solana pump.fun version (first sold on pump.fun on 31 October 2024 per later litigation filings) became canonical. Its Binance spot listing on 11 November 2024 locked that in, and it reached roughly $2B+ market cap in mid-November before falling steeply (→ 13.15).
- **TRUMP (January 2025):** here the crown was set by the source. The token announced on Donald Trump's own accounts and linked from the official site became canonical instantly, and pre-existing "Trump" tokens lost their narrative (→ 21.20, 13.10).

**Related:** → 21.19 Signals of the winner · 21.21 Liquidity gravity · 21.22 Ticker wars · 7.10 CEX listings · 11.8 Running a CTO · 11.11 CoinGecko & CMC listings

---
