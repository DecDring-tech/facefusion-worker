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
## 21.19 — Signals of the version that wins (first mover vs first to traction, liquidity, holders, CA consensus)

**Level:** 🟠 Advanced

**What it is**
- A set of observable signals that, *historically*, tended to separate the version that became canonical from its copies. None is decisive alone; what mattered was several pointing the same way.
- The core distinction is **first mover vs first to traction**. The first token deployed with a name is often a bot or a low-effort launch that dies on the curve. The version that wins is usually the first one to *gather real buyers, liquidity and social backing* — which can be minutes or hours later.
- The main signal families are: **liquidity lead**, **holder lead**, **age / first-to-traction**, **source acknowledgement**, **KOL / community CA consensus**, **clean distribution**, **chain mindshare**, **ticker quality**, and **external stamps** (CEX listings, aggregator pages).
- These signals describe *the market's choice in progress*. They tell you who is winning the coordination game, not whether the meme itself is strong enough to matter (→ 21.15).

**What it's used for**
- Running a fast, repeatable **copycat triage**: turning 200 same-named tokens into a shortlist of one or two, or into "skip".
- Avoiding the most common losing trades in a viral moment: buying the first search result, buying the "cheap" copy, or buying a manufactured leader.
- Giving you specific, written reasons for an entry, so you can review afterwards what worked (→ 18.30).
- Knowing when *not* to play: if no version shows a lead after a reasonable window, the moment may not support a big token at all.

**How to use it — the copycat triage workflow (step by step)**
1. **Confirm the moment is real.** Find the original source (the news article, the viral clip, the celebrity's post). If you cannot find it, stop — the "moment" may itself be fake (→ 21.25, 21.30).
2. **Note the canonical spelling.** Write down how the source spells the name (e.g. "Moo Deng", "Peanut"). Copies often vary the spelling; the winner usually matches the obvious version or the one people actually type (→ 21.16).
3. **List every version fast.** Search the ticker *and* the full name on DexScreener (all chains) and on a terminal such as GMGN, Axiom or Photon ⏳. Also check the launchpad's own search (e.g. pump.fun) for tokens still on the bonding curve.
4. **Sort by liquidity first.** On DexScreener's search results or a terminal's token list, sort or scan by liquidity. Anything with negligible liquidity relative to the leader is out (→ 6.9).
5. **Then sort by holders and by 1h/24h volume.** Keep only versions that rank near the top on liquidity *and* holders *and* volume. A token that ranks high on volume but low on holders is a red flag for wash trading (→ 6.10, 17.14).
6. **Check age and the "first to traction" moment.** For each survivor, note deploy time and when it first passed meaningful milestones (graduation, a few hundred holders, a sharp jump in liquidity). The version that got there first, *organically*, often keeps the lead (→ 21.24).
7. **Run safety checks on the survivors.** RugCheck/Token Sniffer/GoPlus-type checks, mint/freeze authority, LP status, and a quick bundle and sniper readout (→ 6.5, 17.5, 17.10). A leader that is 40% bundled is not a leader you want.
8. **Check distribution.** Top-10 holders (excluding pools/curve/CEX wallets), cluster map (Bubblemaps or the terminal's own tool), dev holdings and dev history (→ 6.6, 6.7, 6.8).
9. **Check CA consensus on X.** Search the name and ticker on X (Latest), look at which CA appears in posts from larger accounts, and *read the replies* for which CA ordinary people are posting (→ 21.10, 21.12).
10. **Check for source acknowledgement.** Has the creator, owner, celebrity or official account mentioned or linked any version? Verify on their own profile, never via a screenshot (→ 21.20).
11. **Check the chain.** Is the leader on the chain where current meme mindshare and liquidity are? A copy on a quieter chain rarely overtakes (→ 21.23).
12. **Check external stamps.** Aggregator pages (CoinGecko/CMC), DexScreener enhanced profile or community-takeover badge ⏳, early CEX interest (→ 11.10, 11.11).
13. **Score the survivors on the signal table below.** If one version leads on most rows, it is your candidate. If two are close, it is contested: size smaller or wait (→ 21.24).
14. **Decide size and exits before buying.** Treat it as a speculative position you can lose entirely, with pre-set take-profits and an invalidation (e.g. leader loses liquidity lead, source denies, dev sells) (→ 8.2, 18.28).
15. **Re-run the check after 30–60 minutes** for news memes. Leaders flip more often in the first hours than later.

**Signal comparison table — what historically separated the winner from the copies**

| Signal | What the winner tended to show | What copies tended to show | How to check fast | Reliability / caveat |
|---|---|---|---|---|
| **Liquidity lead** | Clearly the deepest pool, growing as price rises | Thin pools, flat or shrinking | DexScreener/GMGN search, sort by liquidity | Strong, but can be faked short-term by insiders adding LP |
| **Holder lead** | Most holders, rising steadily | Few holders or holder count stalled | Terminal holder count over time | Strong if holders are real; bundles can inflate it (→ 17.10) |
| **Age / first to traction** | First to graduate / first to a few hundred real holders | Either earlier but stalled, or later copies | Deploy time vs milestone times | "First deployed" is weak; "first to traction" is moderate |
| **Volume quality** | High volume *with* many unique traders | Volume from few wallets, round sizes | Trades tab, unique makers | Volume alone is easily faked (→ 6.10) |
| **Source acknowledgement** | Creator/subject/official account links or mentions it | No acknowledgement, or a denial | Check the source's own verified profile | Very strong when real; frequently faked (→ 21.25) |
| **KOL / community CA consensus** | Many unrelated accounts and repliers post the same CA | CA pushed by a small set of similar accounts | X search, replies, TG groups | Moderate; can be bought (→ 21.11, 18.19) |
| **Clean distribution** | No dominant clusters, low bundle %, dev small or sold out transparently | Bundled, sniped, top wallets linked | Bubblemaps/terminal cluster view | Doesn't create a winner, but avoids rugged "leaders" |
| **Chain mindshare** | On the chain where meme traders currently are | On a quieter chain | Compare chain-level meme volume (→ 21.23) | Moderate; shifts by season ⏳ |
| **Ticker / name quality** | Obvious ticker matching what people type | Odd spellings, "2.0", "real", extra words | Compare to the source's spelling | Moderate; contested when several tickers are plausible (→ 21.22) |
| **External stamps** | CEX listing, aggregator page, mainstream articles name it | None | Exchange announcements, CoinGecko/CMC | Very strong for lock-in; can flip the leader (Neiro) |

**Why it's good**
- It gives you a disciplined, repeatable routine that works in minutes, which matters because news memes move very fast (→ 21.28).
- Most of the work is *elimination*, which is far more reliable than prediction: deciding that 195 of 200 versions are not worth a look is usually easy and correct.
- It forces safety checks before excitement takes over, which on its own avoids the worst outcomes.
- The signals are mostly on-chain or public, so they can be checked rather than trusted.

**Why it's bad / risks / limitations**
- The signals describe the past few minutes. They lag a fast flip caused by a CEX listing or a source acknowledgement.
- Each signal can be gamed: bundled holders, LP added by insiders, paid CA posts, bought DexScreener boosts (→ 9.8, 9.9, 11.10).
- The canonical token can still go to zero, or fall 90% after you buy. Picking the right version is only half the trade; timing and exit matter just as much.
- When every trader runs the same checklist, the obvious leader gets bid up fast, so the "safe" pick is often an expensive one.
- Terminal tools and features change often and differ by chain ⏳, so specific sort options or badges described here may move or disappear.

**Expert notes**
- The strongest combination historically has been **liquidity lead + holder lead + organic CA consensus**, all growing together. Any one of them without the others is weaker.
- Measure the *trend* of the lead, not just its size: a leader whose liquidity share is rising is healthier than a bigger leader whose share is shrinking.
- Look at the **ratio** between number 1 and number 2. A narrow gap means a contested field; a wide and widening gap means lock-in is near.
- "First deployed" is a poor predictor partly because the very first versions are often bot-deployed and sniped, so they carry the worst holder structure.
- A token that held its lead through a sharp drawdown (buyers stepped in, holders did not collapse) usually has real support; a leader that loses 60% and half its holders in one hour is vulnerable to being flipped.
- When several versions have similar liquidity, the next external stamp (source mention, CEX listing, major account) usually decides it. Contested fields are basically bets on who gets the stamp.
- Read the dev's behaviour: devs who disappear are normal on pump.fun; devs who sell into the first rally and then relaunch are a red flag. Community takeovers (CTOs) of the leader after a dev exit are common and not automatically negative (→ 11.8, 18.24).
- Write down your score for each candidate before you buy. Reviewing those notes later is how you learn which signals actually helped you (→ 18.30).

**Real examples**
- **PNUT:** the version that became canonical was a Solana pump.fun token that gathered traction quickly after the squirrel's death on 30 October 2024, and pulled away on liquidity and holders before the Binance listing on 11 November locked it in. The broad lesson is "first credible version to traction plus big-account backing", not "first deploy" (→ 13.15).
- **MOODENG:** the Solana pump.fun version led on liquidity and holders through autumn 2024 and reached roughly $500–600M market cap. The Ethereum version had a spike driven by an external mention (Vitalik Buterin) but stayed the smaller of the two — an example of a stamp moving a copy without flipping the leader.
- **CHILLGUY:** launched on pump.fun on 15 November 2024 and became the clear leader for the "just a chill guy" meme, reaching roughly $500–580M market cap. It held the crown even after the artist publicly objected (→ 21.20), showing that liquidity and community lock-in can outlast a source *denial*.
- **GOAT:** launched by an anonymous user on pump.fun on 10 October 2024; it became the canonical "Goatseus Maximus" token because Truth Terminal (the AI account whose posts inspired it) acknowledged it, and it reached roughly $150M within days and much more later (figures as reported) (→ 13.8).

**Related:** → 21.18 Canonical-token problem · 21.20 Source acknowledgement · 21.21 Liquidity gravity · 6.2 DexScreener · 6.6 Holder distribution · 6.7 Bubblemaps · 6.14 GMGN & wallet tools · 17.10 Bundle detection · 18.11 Holder growth

---

## 21.20 — Source acknowledgement: when the meme's creator/subject endorses a token

**Level:** 🟠 Advanced

**What it is**
- **Source acknowledgement** means the person, account, owner or creator behind a meme publicly mentions, links, accepts or endorses one specific token.
- Forms range from strong to weak: the source *launches* the token itself (TRUMP); the source posts a specific CA; the source accepts tokens or fees from one community; the source mentions the name without a CA; the source "likes" or replies to a post.
- Acknowledgement can also be **negative**: the source denies involvement, objects, or threatens legal action (CHILLGUY).
- It matters because it resolves the coordination problem: the one party everyone agrees is "real" points at one CA, so everyone can converge on it (→ 21.21).
- It is also the **single most faked signal** in this whole area: fake screenshots, hacked accounts, impersonation accounts and lookalike websites all try to imitate it (→ 21.25, 9.10).

**What it's used for**
- Breaking ties in a contested field. When two versions are close, an acknowledgement usually decides it.
- Judging risk: a source-endorsed token has a clearer story and often attracts mainstream buyers, but it may also mean concentrated insider supply (→ 13.10).
- Spotting a flip early: an acknowledgement of a *smaller* version can overturn a leader within hours.
- Avoiding legal and ethical traps: tokens using a real person's name or a copyrighted character without permission carry takedown and reputational risk (→ 12).

**How to use it**
1. Identify the true source: the meme's original creator, the subject (or their owner/keeper/family), or the official account of the person or brand.
2. Check the source's **own verified account or official website directly** — type the address yourself; do not use links from replies or Telegram (→ 17.4).
3. Read the exact wording. "I made this" and a posted CA is very different from "lol" on someone's post, which is very different from an account liking a tweet.
4. Compare the CA in the source's post to the token you are looking at, character by character (at least the first and last 6–8 characters, ideally all) (→ 21.25).
5. Check timing: was the acknowledgement made *before* or *after* the token pumped? Post-pump acknowledgements are sometimes paid or negotiated.
6. Check what the source received: tokens sent to them, creator fees, donations. Many sources accept tokens they were sent without endorsing anything.
7. Check for later reversals: sources sometimes distance themselves after a crash or public backlash.
8. If the source *denies* or objects, decide whether liquidity lock-in is strong enough to outlast it. Sometimes it is (CHILLGUY); often a denial is the end.

**Why it's good**
- It is the clearest possible coordination signal: one party everyone recognises points at one contract.
- It can bring in buyers from outside crypto, because the source's audience follows them, not CT (→ 21.14).
- It reduces (though does not remove) the risk of buying an outright copy.
- Real acknowledgements are checkable if you go directly to the source.

**Why it's bad / risks / limitations**
- Official does not mean safe. A source-launched token can have extreme insider concentration (TRUMP launched with roughly 80% held by affiliated entities on an unlock schedule) (→ 13.10, 4.13).
- Celebrity-launched tokens have repeatedly collapsed soon after launch (HAWK in December 2024, LIBRA in February 2025) (→ 13.11, 13.14).
- Sources can be hacked. Compromised verified accounts have been used to post scam CAs, and fake screenshots of posts circulate constantly (→ 9.10).
- A source accepting tokens or donations from one community is often read as an endorsement when it is not.
- Using someone's name or artwork without permission can draw copyright claims, delistings or account bans; profiting from a real animal's death or a real person's image raises ethical questions (→ 11.13).
- Political and celebrity tokens bring regulatory and reputational risk, and UK promotion rules apply to anyone promoting them to UK users ⏳ (→ 21.31).

**Expert notes**
- Rank acknowledgements: *source-deployed with CA on official channels* > *source posts CA* > *source joins community / accepts fees publicly* > *source mentions name* > *source likes/replies*. Price reactions roughly followed that order.
- Watch for **AI-agent sources**: in the GOAT case the "source" was an AI account whose posts were approved by its human operator. That pattern repeated with other AI-agent tokens in late 2024 (→ 7.3).
- Owners of viral animals and meme creators have been approached by token communities offering a share of supply or donations. A visible, voluntary donation to the source is a modest positive; a vague "we will donate" is marketing.
- An acknowledgement of *one* token by a source who has also mentioned several others is weak. Check their history of mentions.
- Expect fake "official" tokens to appear **within minutes** of a real source launch, using the same name, logo and even a similar CA prefix (→ 21.25).
- When a source launches a second related token (e.g. MELANIA two days after TRUMP), it can damage the first by splitting attention and trust (→ 21.26).
- Denials are not always fatal: if the token's community, liquidity and listings are already locked in, the market may treat the denial as "free publicity" for a while — but legal and delisting risk rises.

**Real examples**
- **TRUMP (17 January 2025):** announced by Donald Trump on Truth Social and X and linked from the official site (gettrumpmemes.com). It instantly became canonical; it rose from under $10 to a reported high of roughly $74–75 around 19–20 January before falling sharply. Over 100 lookalike websites imitating the official site were reported (→ 13.10).
- **GOAT (October 2024):** Truth Terminal did not create the token; an anonymous user launched it on pump.fun and tagged the account, which then endorsed it. That acknowledgement turned one of many possible "Goatse" tokens into the canonical one (→ 13.8).
- **CHILLGUY (November 2024):** artist Phillip Banks posted on 21 November 2024 that the character was copyrighted and he would issue takedowns for for-profit use. The token reportedly dropped by around half, then rebounded — a *negative* acknowledgement that did not end the canonical token's run, though it added legal risk.
- **Moo Deng (December 2024):** Vitalik Buterin donated roughly 10M Thai baht (about $293k) to Khao Kheow Open Zoo to "adopt" the hippo. That was a donation to the zoo, not an endorsement of any token by the zoo — a good example of why you read exactly what was said.
- **Ivanka and Eric Trump:** family members publicly warned about fake tokens using their names or claiming to be official, an example of the source *denying* copies.

**Related:** → 21.19 Signals of the winner · 21.25 Copycat traps · 7.11 Celebrity & political tokens · 9.10 Celebrity & impersonation scams · 13.8 GOAT · 13.10 TRUMP & MELANIA · 13.14 HAWK TUAH

---
## 21.21 — Liquidity gravity & Schelling points: why the leader keeps winning

**Level:** 🟠 Advanced

**What it is**
- A **Schelling point** (from economist Thomas Schelling) is the answer people pick when they need to coordinate without talking — the "obvious" choice everyone expects everyone else to make.
- In a copycat field, traders do not care which token is "best"; they want the one *other* buyers will pile into. So the version that already looks most obvious attracts more buyers, which makes it even more obvious.
- **Liquidity gravity** is the on-chain side of the same thing: deeper liquidity means lower slippage, so bigger buyers, bots and later CEX/aggregator users prefer the leader, adding more liquidity again (→ 6.9).
- Together these create **winner-takes-most** dynamics: the leader's share of total liquidity and volume across all versions tends to grow over time rather than shrink.
- The effect is self-reinforcing but not permanent. It breaks when a stronger external stamp appears (source acknowledgement, CEX listing) or when the leader itself collapses (rug, dev dump) (→ 21.18).

**What it's used for**
- Explaining why "buy the cheaper copy, it has more room to run" usually fails: the copy is fighting gravity.
- Explaining why a clear leader often keeps rising for a while after it is obvious — the lock-in is still happening.
- Knowing which events can actually break gravity, so you watch for those rather than for small swings.
- Setting realistic expectations for copies and cross-chain versions: most will move a little in sympathy and then fade (→ 21.26).

**How to use it**
1. After triage (→ 21.19), compute a rough **liquidity share**: leader liquidity ÷ total liquidity of the top 5 versions. Write it down.
2. Recheck 15, 30 and 60 minutes later. A rising share means gravity is working; a falling share means the field is still open or the leader is weakening.
3. Do the same for holders and 1h volume. When all three shares rise together, treat the leader as locked in for now.
4. Identify the **gravity breakers** that could still happen: an unacknowledged source, a pending CEX decision, a dev with a large bag, a bundle that has not sold yet.
5. If you hold a copy, decide in advance what would make you sell it (e.g. leader's liquidity share above some level you choose, or a source acknowledging the leader).
6. Don't average down on a copy that is losing share; gravity rarely reverses without a new external event.

**Why it's good**
- It is a simple, measurable model that matches how most copycat fields have actually resolved.
- It tells you to favour the liquid leader for both entry *and* exit — deep liquidity is also what lets you sell (→ 18.29).
- It helps you stop chasing every sympathy pump on copies, which is a common way to bleed money.

**Why it's bad / risks / limitations**
- Gravity can be faked briefly: insiders can add liquidity or bundle-buy to make a version look like the leader, then remove it (→ 9.2, 9.6).
- Being on the leader does not protect you from the whole narrative dying. Gravity decides *which* token, not *whether* the meme lasts (→ 21.8).
- The leader is usually the most expensive version, so the upside left may be smaller than it feels.
- Liquidity share is hard to compute cleanly across chains and pool types; numbers from different tools often disagree ⏳.

**Expert notes**
- Schelling points are driven by *salience*: the cleanest ticker, the most-shared CA, the version on the "main" chain, the one in the first viral post. Any of these can seed the focal point (→ 21.16).
- A CEX listing or an aggregator page is a powerful salience boost because it creates a new, larger audience that never sees the copies.
- Gravity is strongest for big, obvious names (one famous animal, one celebrity). Vague memes with several possible tickers can sustain two or three versions for longer (→ 21.22).
- Gravity also works *against* the leader on the way down: when the leader drops, liquidity flees to stablecoins or the next narrative, not usually to the copies.
- Observe the **arbitrage and routing bots**: aggregators route trades through the deepest pools, which quietly adds volume to the leader.
- In contested fields, the community that organises fastest (a CTO group with a clear CA, art and an X account) often wins the Schelling contest even without the earliest deploy (→ 11.8).
- Track gravity at the *chain* level too: in seasons where one chain dominates meme trading, cross-chain copies on other chains face double gravity (→ 21.23).

**Real examples**
- **MOODENG:** despite an Ethereum version and multiple Solana copies, the leading Solana token kept its position through autumn 2024; the Ethereum version's spike after the Vitalik Buterin sale did not pull the main liquidity across (→ 21.17).
- **Kekius Maximus:** after Musk's name change, the existing Ethereum KEKIUS token became the focal point and reportedly reached roughly $380M market cap on 1 January 2025, while copies on other chains did not reach comparable size. When Musk switched his name back, the Ethereum token reportedly fell around 75% — showing gravity decides the version, not the durability.
- **TRUMP:** official status created the strongest possible Schelling point; it pulled liquidity not only from fake TRUMP tokens but from the wider Solana meme market in the following days, as reported at the time (→ 7.6).

**Related:** → 21.18 Canonical-token problem · 21.19 Signals of the winner · 7.6 Liquidity rotation · 6.9 Liquidity analysis · 18.29 Liquidity reality

---

## 21.22 — Ticker wars: same name, different contracts & chains

**Level:** 🟠 Advanced

**What it is**
- A **ticker war** is a contest between several tokens using the same ticker or name, each with a community claiming to be the real one.
- Wars happen *within* a chain (several Solana `$NEIRO`s) and *across* chains (a Solana version vs an Ethereum version vs a Base version).
- They also happen over the **spelling and ticker itself**: `$MOODENG` vs `$MOODENG2`, uppercase vs lowercase names, "First X", "Real X", "X on Base", or a different ticker entirely for the same meme (→ 21.16).
- Wars are usually decided by the signals in 21.19, but external events (a CEX listing, a source post) often settle them abruptly (→ 21.18).
- On-chain, there is no tie-breaker: the contract address (CA) is the only identifier, and two tokens can be identical in name, symbol, image and description.

**What it's used for**
- Recognising that you are in a war (and not in a settled market), which changes how big and how long your position should be.
- Avoiding buying the wrong token by ticker, which is one of the most common and painful beginner mistakes (→ 17.4).
- Reading the arguments on X: ticker wars generate lots of noise, insults and "FUD", much of it from bag holders of each side.

**How to use it**
1. Always identify tokens by **CA**, never by ticker. Save the CA of anything you hold in your notes.
2. When you see a ticker trending, check whether more than one version has significant liquidity. If yes, you are in a war.
3. For each side, list: chain, liquidity, holders, age, CTO/dev status, aggregator listings, any CEX interest, any source acknowledgement.
4. Check *who* is arguing for each side. Real communities post memes and art; paid campaigns post the same CA and the same text over and over (→ 21.11).
5. Check whether any CEX already lists one version (spot or futures). CEX users often outnumber DEX traders and can settle the war on their own (→ 7.10).
6. Size down. Wars produce larger swings and sudden 30–50% moves when news favours one side (heuristic, based on cases like Neiro).
7. Do not hold both sides "to be safe" unless you have thought through that one side will likely go near zero.

**Why it's good**
- Understanding ticker wars stops you from treating ticker matches as identity, which prevents expensive mistakes.
- Occasionally a war creates a mispricing: the side that is about to receive a stamp can be cheap relative to its odds, though predicting that is very hard.
- Wars often leave a clear winner eventually, so patience can turn an unreadable market into a readable one (→ 21.24).

**Why it's bad / risks / limitations**
- Wars are noisy and emotional; most of the information you see is from people talking their own bags.
- A CEX or aggregator can pick a side you did not expect, and your side can lose a large share of its value in a day.
- Wallet apps and some aggregators may show the wrong token's logo or price, or display unverified tokens with the same name, making errors easy ⏳.
- Scammers exploit wars by launching "the real one" again and again, and by posting swapped CAs in the middle of arguments (→ 21.25).

**Expert notes**
- The ticker that is easiest to *type* and *say* has an edge. If people search "moodeng", the token whose ticker is exactly MOODENG benefits (→ 21.16).
- Names like "First", "OG" or "Real" are attempts to borrow legitimacy. Sometimes they win (Neiro shows a "First" token can be the one listed), so judge them on signals, not names.
- Watch exchange behaviour: a CEX listing one version on futures and another on spot (as in the Neiro case) creates prolonged confusion. Know which product you are trading.
- Ticker wars on *different chains* often both survive at smaller sizes, each with its own community. Wars on the *same chain* more often end with one clear winner.
- A ticker war that lasts many days with no resolution usually means neither side has enough real demand; both often bleed together.
- Data aggregators sometimes add a suffix or a different name to distinguish versions (e.g. "Moo Deng (moodengsol.com)" vs "MOO DENG (moodeng.vip)" on CoinMarketCap). Those labels are a quick way to see that a war exists.
- In wars, follow **holder overlap**: if many wallets hold both versions, those holders are hedging; their exits can hit both tokens at once.

**Real examples**
- **Neiro (September 2024):** Binance listed one Neiro token ("First Neiro On Ethereum") on spot while a different Neiro token was already on its perpetual futures. The spot-listed one rose sharply; the rival fell roughly 37% in a day amid heated disputes and public accusations against the exchange, as reported. Other Neiro tokens on Solana and elsewhere continued separately (→ 21.18).
- **Moo Deng:** several tokens named Moo Deng traded on Solana and Ethereum at the same time; aggregator pages labelled them with their website domains to tell them apart, a visible sign of an ongoing ticker war.
- **Kekius Maximus:** tokens with the same name across Ethereum, Solana, BNB Chain and Base — the Ethereum version won the attention, the rest mostly did not (as reported).
- **TRUMP:** before the official token, other tokens had already traded with a "TRUMP" ticker or Trump branding (for example, PolitiFi tokens during 2024). Once the official token launched, the ticker war was over instantly; source status beat every pre-existing claim (→ 13.10).

**Related:** → 21.16 Tickers & names · 21.18 Canonical-token problem · 21.23 Which chain · 21.25 Copycat traps · 17.4 Verify the CA

---

## 21.23 — Which chain the winner lives on: following mindshare

**Level:** 🟠 Advanced

**What it is**
- **Mindshare** here means where meme traders' attention, wallets and liquidity currently sit. A chain with high mindshare is where people look first when a new meme breaks.
- In most recent viral waves, the canonical token for a *new* meme appeared on the chain with the most active meme launchpad at that moment. Through 2024–2025 that was mostly **Solana** (pump.fun and later LetsBonk), with **BNB Chain** (Four.meme) and **Base** (Zora, Clanker) taking bursts of attention at times ⏳ (→ 3, 18.21).
- **Ethereum** tends to host versions of memes tied to the Ethereum world itself (Vitalik, older meme brands, "OG" Ethereum culture), and older or larger narratives with deeper pockets.
- The source can override mindshare: if a celebrity launches on a given chain, that chain wins for that token regardless of current meme seasons (TRUMP on Solana).
- Mindshare rotates. What is true at the time you read this may not be true in six months ⏳.

**What it's used for**
- Deciding which chain to search **first** when a meme breaks, saving precious minutes (→ 21.28).
- Discounting cross-chain copies: a version on a chain with low current meme activity starts with a structural disadvantage.
- Spotting rotation: if a new chain starts hosting the leaders of several viral moments in a row, that is a sign mindshare is moving (→ 7.6).
- Having the right wallet, funds and bridges ready before a moment hits (→ 3, 5).

**How to use it**
1. Keep a simple running note of **where the last 5–10 viral-moment winners launched** (chain and launchpad). That is your mindshare map.
2. Check chain-level meme activity regularly: launchpad volumes, DexScreener trending by chain, the chains your tracked wallets are trading on ⏳ (→ 18.17, 18.21).
3. When a meme breaks, search the top-mindshare chain first, then the others.
4. If two chains both have a strong version, compare each version's liquidity *relative to its chain's typical meme liquidity*, not just in dollars.
5. Check whether the meme is "native" to a chain's culture (e.g. Ethereum-founder references often play best on Ethereum; Binance-ecosystem references often on BNB Chain).
6. Keep funded wallets on your main two chains so you are not bridging in the middle of a fast move (→ 2).
7. For cross-chain versions, check whether the bigger version is liquid and accessible via major wallets and CEXs; accessibility drives late buyers.

**Why it's good**
- It saves time, which is the scarce resource in news-driven memes.
- It aligns your search with where liquidity is, which improves both entry and exit.
- It helps explain past outcomes, e.g. why many cross-chain copies of a big meme stayed small.

**Why it's bad / risks / limitations**
- Mindshare shifts, sometimes quickly, so the map needs regular updating ⏳.
- Chain choice can be decided by a single big event (a source launch, a CEX listing) that no mindshare map predicts.
- Holding funds on several chains increases operational and security risk (bridges, more wallets, more approvals) (→ 2, 9.14).
- Different chains have different safety defaults: launchpad tokens on one chain may have fixed supply and no freeze authority, while a raw-deployed token on another may have hidden functions (→ 9.13, 19).

**Expert notes**
- Launchpad competition matters: when a new launchpad offers better creator incentives or fees, deployers and traders can shift quickly, moving where new memes appear first ⏳ (→ 4).
- A cross-chain version gets a temporary bump when the main version pumps ("sympathy"), then usually fades. Do not mistake that for the field being open.
- Ethereum versions tend to have higher gas and fewer small buyers, so their holder counts look lower; compare like with like.
- Bridged or "wrapped" versions of a canonical token are not copies — they are the same token on another chain via a bridge. Check whether a token is a bridge representation before treating it as a rival (→ 3).
- Chain ecosystems and their foundations sometimes amplify memes on their chain; that can tip a contest but also signals coordinated promotion (→ 21.11).
- Wallet-app support (e.g. a popular mobile wallet showing trending memes on a chain) can give one chain's version a stream of casual buyers ⏳.

**Real examples**
- **MOODENG (2024):** the Solana pump.fun version became the main one; an Ethereum version, launched about a week later by reports, gained a spike when Vitalik Buterin interacted with it, consistent with the "Ethereum-culture hook" pattern, but did not become the leader.
- **Kekius Maximus (late 2024 / early 2025):** here the main version was on Ethereum — an existing token that captured the attention — while Solana copies did not get comparable traction, a counter-example to "Solana always wins".
- **TRUMP (2025):** launched on Solana by the source; every non-Solana "TRUMP" token became irrelevant to the main narrative overnight.
- **Neiro (2024):** both Ethereum and Solana versions existed; the CEX spot listing went to an Ethereum version, showing that CEX choice can trump launchpad mindshare.

**Related:** → 18.21 Chain & launchpad rotation · 7.6 Liquidity rotation · 3 Blockchains & ecosystems · 21.22 Ticker wars · 21.28 Speed workflow

---
## 21.24 — Time to dominance: when to wait and when to act

**Level:** 🟠 Advanced

**What it is**
- **Time to dominance** is how long it takes for one version to become clearly canonical after a viral moment starts.
- It varies a lot: for very obvious names with one clear source moment, a leader can be visible within minutes to an hour; for vague memes or contested fields it can take days, or never happen.
- The core trade-off: **acting early** gives a better price but a higher chance of buying the wrong version; **waiting** gives a clearer picture but a worse price and less upside.
- There is no universally correct time. The right choice depends on how clear the field is, how much you are risking, and how fast you can run the triage (→ 21.19, 21.28).

**What it's used for**
- Choosing a deliberate entry approach rather than reacting to FOMO.
- Splitting a position across time ("starter now, add on confirmation") to manage the wrong-version risk.
- Knowing when a moment has passed and it is better to skip.

**How to use it**
1. When a meme breaks, start a timer. Note the time of the source event and of the first version you can find.
2. In the first minutes, do only elimination: drop dead versions, honeypots, heavily bundled tokens and late copies (→ 21.19 steps 3–8).
3. Ask whether the field is **clear** (one version already ahead on liquidity, holders and CA consensus) or **contested**.
4. If clear and the safety checks pass, a small **starter position** in the leader is a reasonable option *for those who choose to trade this*; plan to add only if the lead widens.
5. If contested, either wait or split a very small amount across the top two, accepting that one will likely go near zero.
6. Set a **re-check schedule** (e.g. 15 min, 1 hour, 4 hours) and look for widening or narrowing of the lead.
7. Define **"too late"** in advance for yourself — for example, after a large multiple from first traction, or after the first big CEX listing pump — and stick to it (→ 18.22).
8. If no version has a clear lead after several hours, consider the moment unplayable for you and move on.

**Why it's good**
- A planned approach replaces panic with process; you know what you will do before the moment hits.
- Staged entries reduce the damage of picking the wrong version.
- Waiting for confirmation avoids most of the scams and failed launches that cluster in the first minutes.

**Why it's bad / risks / limitations**
- Waiting means paying more; many people who "wait for confirmation" end up buying near local tops.
- Early entries in news memes compete with bots and full-time snipers who are faster than any manual process (→ 18.9).
- Leaders sometimes flip late (a CEX listing days later), so "confirmation" is never final.
- The time-to-dominance window is shrinking as tools improve and more people run similar workflows; past timings may not repeat ⏳.

**Expert notes**
- Very clear news moments (a famous animal, a celebrity's own post) usually resolve fast; contested memes (an in-joke with several possible tickers) resolve slowly. Adjust your speed to the type.
- Graduation from a bonding curve is a natural checkpoint: many traders treat "first version to graduate with healthy holders" as the first serious signal (→ 18.10).
- The first major drawdown is a second checkpoint: a leader that holds liquidity and holders through it is more likely to stay the leader.
- A CEX listing is a third checkpoint and often a local peak for the first wave; many news-meme leaders fell substantially after the listing-day spike (→ 7.10).
- Most outsized returns on the canonical token historically came from buying *before* clarity; most consistent avoidance of losses came from buying *after* it. Choose which game you are playing and size accordingly.
- For news memes, attention often decays within days. Time to dominance and time to decay can be close together, so a "late" entry can mean buying the peak (→ 21.8).
- Keep a log of how long each viral moment took to produce a clear leader. Over time it will tell you how fast you need to be for the moments you trade (→ 18.30).

**Real examples**
- **PNUT:** Peanut was euthanised on 30 October 2024; the leading token was trading on pump.fun the next day, and its Binance listing came about 12 days later — a long window in which the leader was already identifiable but still had a very large move ahead. Survivorship bias warning: many other "clear" news leaders never got a listing.
- **CHILLGUY:** launched 15 November 2024 and was reported at roughly $500M+ market cap within about a week, so the field had resolved within days; the artist's objection on 21 November came *after* dominance.
- **Kekius Maximus:** the leading token moved within hours of Musk's name change on 31 December 2024, peaked around 1 January, and reportedly fell about 75% after he changed his name back — dominance and decay inside a few days.
- **TRUMP:** dominance was instant (the source launched it), and the reported peak came within roughly two days of launch, followed by a long decline — the "clarity" was immediate, yet late buyers still lost heavily (→ 13.10).

**Related:** → 21.19 Signals of the winner · 21.28 Speed workflow · 21.8 Hype lifecycle · 18.10 Graduation dynamics · 18.22 Market-cap milestones · 8.2 Position sizing

---

## 21.25 — Copycat traps: fake "official" tokens, swapped CAs & fake endorsements

**Level:** 🟠 Advanced

**What it is**
- Copycat traps are scams designed for people who are trying to find "the right version". They exploit urgency, name searches and trust in screenshots.
- **Fake "official" tokens**: tokens named "Official X", using the real logo and description, sometimes launched minutes after a real source announcement (→ 9.10).
- **Swapped CAs**: a fake contract address posted where people expect the real one — in replies, Telegram groups, fake websites, edited screenshots, or pinned messages in hijacked groups (→ 9.11).
- **Address poisoning / lookalike CAs**: a contract or wallet address that shares the first and last few characters with the real one, so a quick glance passes (→ 2).
- **Fake endorsements**: doctored screenshots of a celebrity or source "posting" a CA, AI-generated videos or voices, impersonation accounts, and hacked real accounts posting scam tokens (→ 21.30).
- **Lookalike websites**: clones of an official site with a slightly different domain, often offering a fake "airdrop" that asks you to connect your wallet and sign a draining transaction (→ 9.13).

**What it's used for**
- Protecting yourself at the exact moment you are most vulnerable — rushing to buy a viral token.
- Recognising that "which version wins" research is itself a target: some of the "consensus" you see may be scam promotion.
- Teaching friends and family who ask "is this the real one?" how to check.

**How to use it**
1. **Get the CA from the source, not from a post about the source.** Type the official site address yourself, or go to the source's verified profile directly (→ 17.4).
2. **Compare the full CA**, not just the start and end. Paste both into a text editor or search box and check they match exactly.
3. **Check token age and deployer**: a token deployed *after* the official announcement by an unrelated wallet is not official, whatever its name says.
4. **Never trust screenshots** of posts; open the post itself on the platform. Check the account handle, join date and verification type.
5. **Check whether the source account looks compromised**: sudden crypto posts from an account that never posts crypto, posts quickly deleted, posts in a different style (→ 9.10).
6. **Never connect a wallet to claim an "airdrop"** linked from social media or DMs. Use a burner wallet with small funds for any new site, and read every signature request (→ 2).
7. **Check aggregator and CEX pages** as a cross-reference: if CoinGecko/CMC or a major CEX lists the official token, its CA should match the one you have.
8. **Run safety checks** even on the "official" token — mint/freeze authority, top holders, honeypot test — because fakes often add hidden functions (→ 17.5, 17.8).
9. **Distrust urgency**: "official CA just dropped, buy before it's too late" in a group you have never seen before is a classic scam frame.
10. If you realise you bought a fake, **stop**: do not "recover" funds through anyone who contacts you offering help — that is a recovery scam (→ 9.12).

**Why it's good**
- These checks take a minute and prevent the most common catastrophic losses in viral moments.
- Verifying from the source directly is robust: it does not depend on any tool being correct.
- The same habits protect you in every other part of crypto (→ 2, 17).

**Why it's bad / risks / limitations**
- Checks slow you down, and in fast moments that can feel costly; skipping them is how most people get caught.
- Real accounts get hacked, so even "from the source" can be wrong if the account is compromised. Look for confirmation from more than one official channel.
- AI-generated images, voices and video make fake endorsements more convincing and cheaper to make ⏳ (→ 21.30).
- Wallet apps' scam warnings and verified badges help but are incomplete and vary by app ⏳.

**Expert notes**
- Scam deployers often create tokens with the *exact same* name, symbol and image as the real one within minutes, then pay for visibility (boosts, trending ads) so they appear above the real one in some lists (→ 11.10).
- Watch for vanity CAs: some fakes are generated so that the address starts with the same characters as the real one, defeating "check the first four characters" habits.
- Fake "migration" or "V2" announcements are a common trap after a real token pumps: "the team is migrating to a new contract, swap here". Real migrations are announced on all official channels and explained in detail (→ 19).
- Hijacked Telegram groups and fake verification bots are a known vector: a "verify you are human" bot that asks you to run a command or connect a wallet is a scam (→ 9.11).
- During large events, malicious-token deployments spike dramatically. Blockaid's TRUMP-day count (roughly 6,800 vs a roughly 3,300 daily average for "Trump"-named malicious tokens) is a good reminder of the volume (as reported).
- A token that claims to be "official" but whose top holders include obvious fresh wallets funded from one source is almost certainly a farm (→ 6.7, 17.13).
- Treat any celebrity "endorsement" first seen in a Telegram group or a reply as false until you see it yourself on the celebrity's own account.
- Using someone's identity to promote a token, or promoting tokens without disclosure, can be illegal; in the UK, cryptoasset promotions are regulated by the FCA ⏳ (→ 12, 21.31).

**Real examples**
- **TRUMP (January 2025):** over 100 lookalike websites imitating gettrumpmemes.com were reported, many using small domain changes and fake "airdrop" pages that asked users to connect wallets. Dozens of tokens claimed to be official TRUMP or MELANIA (→ 13.10).
- **DJT (June 2024):** a "DJT" token on Solana was promoted with claims of Trump-family involvement. The claims were disputed, the token collapsed, and the episode became a standard example of unverified "official" claims (as widely reported).
- **Compromised or fake endorsements:** during the 2025 Trump-token wave, reports described posts and screenshots appearing to show endorsements of other tokens (e.g. tokens called POWER and WIN), with debate over whether accounts had been compromised or images faked. Hacked verified X accounts posting scam CAs have been a recurring pattern more generally (as reported).
- **Fake "Barron" tokens:** after TRUMP and MELANIA, tokens using Barron Trump's name were reported as fake, with no family involvement (→ 21.26).

**Related:** → 9.10 Celebrity & impersonation scams · 9.11 Telegram & Discord scams · 9.12 Recovery scams · 17.4 Verify the CA · 2 Wallets & security · 21.30 Deepfakes & AI hype

---

## 21.26 — Beta plays & derivatives ("the wife", "the son") — and why most die

**Level:** 🟠 Advanced

**What it is**
- A **beta play** is a token that tries to ride the attention of a leading token by being *related* to it rather than a copy: the subject's partner, child, pet, rival, friend or a joke version (→ 15 Glossary).
- Common forms: **family betas** ("the wife", "the son", "the dog's girlfriend"), **companion betas** (another animal from the same zoo or story), **rival betas** (the "other" animal in the news), **format betas** (same joke, different subject), and **ecosystem betas** (tokens on the leader's chain or launchpad).
- Betas often move *after* the leader, especially when the leader has already run and traders look for "the next one" with a lower market cap.
- A tiny number of betas become big in their own right, usually because they have **their own** viral source, not just a link to the leader.

**What it's used for**
- Understanding why your feed fills with "wife of X" and "X's friend" tokens after every big run.
- Deciding whether a beta has independent strength (its own source, its own meme) or is pure derivative.
- Reading market stage: when betas pump hard, the main narrative is often near or past its peak.

**How to use it**
1. Ask: **does this beta have its own viral moment?** If it only exists because of the leader, treat it as a short-lived sympathy trade at best.
2. Check whether the relationship is **real** (a real partner, a real second animal at the same zoo) or invented. Invented links rarely hold attention.
3. Run the full copycat triage on the beta too (→ 21.19): betas have their own copy fields and their own scams.
4. Check the leader's state: betas usually follow the leader's direction. If the leader is breaking down, betas typically fall harder.
5. Size betas *smaller* than the leader, since they inherit the leader's risk plus their own.
6. Have a fast exit plan: many betas spike once, then bleed out within hours or days.

**Why it's good**
- Occasionally a beta has a real story and its own audience and becomes a meaningful token.
- Lower market caps mean larger percentage moves when sympathy attention arrives.
- Watching beta activity gives you a read on how "hot" the main narrative still is.

**Why it's bad / risks / limitations**
- Most betas are pure derivatives with no independent demand and go near zero.
- They are frequently launched by the same farms that launch copies, with bundled supply and dumping devs (→ 9.6).
- Betas tied to real people (children, partners) raise serious ethical issues and often attract denials or legal objections.
- Official "family" tokens can hurt the main token by splitting attention and trust (MELANIA and TRUMP).
- Betas are often the last thing that pumps in a narrative, so buying them is frequently buying the end of the cycle (→ 21.8).

**Expert notes**
- Distinguish **beta to the meme** (a token that benefits when the whole narrative is hot) from **beta to the token** (a token whose only story is "related to X"). The first can survive the leader's dip; the second rarely does.
- Companion animals had their best odds when they had a *separate* viral clip; animals that only appeared in comment-section jokes usually did not.
- Watch the leader's community: when it actively adopts or shares a beta, the beta has better odds than one promoted only by its own deployer.
- When the source of the leader launches a related token, expect a short spike in the beta and pressure on the leader. Market participants read a second launch as possible extraction.
- Ecosystem betas (e.g. "the launchpad's token" or "the chain's other memes") behave differently from family betas and depend more on overall chain flows (→ 7.6).
- Beta-of-beta tokens ("the wife's dog") are almost always pure lottery tickets with farm-like supply; the cost of triage often exceeds the expected value.

**Real examples**
- **MELANIA (19 January 2025):** a source-launched "wife" token two days after TRUMP. It reportedly reached roughly $2B market cap within about a day, then fell roughly 90% within weeks, and its launch was widely reported to have hurt TRUMP's price (→ 13.10).
- **Barron tokens (2025):** tokens using Barron Trump's name appeared after the official launches; they were reported as fakes with no family involvement — the classic "the son" beta that never had a source.
- **Neiro (2024):** Neiro is a successful example of a "new dog of the Doge dog's owner" beta, but it had its own real event (Kabosu's owner adopting Neiro), it still fragmented into a ticker war, and even its winners fell far from their highs (→ 21.22).
- **Pesto (2024):** the baby king penguin rose during the Moo Deng period as part of the "viral baby animal" theme; several Pesto tokens existed and none came close to Moo Deng's size, as far as reported figures show.
- **Fred the raccoon (2024):** Fred was seized alongside Peanut the squirrel and also euthanised; Fred-themed tokens reportedly appeared as PNUT betas and none approached PNUT's size (no reliable figures found — treat as illustrative).

**Related:** → 21.17 Why copies spawn · 21.22 Ticker wars · 7.2 Narratives & metas · 7.11 Celebrity & political tokens · 13.10 TRUMP & MELANIA · 13.15 MOODENG, PNUT

---

## Part summary — key takeaways

- Every viral moment produces many copies; the default assumption for any same-named token is "copy, probably worthless" until proven otherwise (→ 21.17).
- Only the contract address identifies a token. Tickers, names, logos and "official" labels can all be copied (→ 21.22, 21.25).
- The winner is chosen by a coordination process: people buy what they expect others will buy, so the most obvious version tends to keep winning (→ 21.18, 21.21).
- **First deployed often does not win. First to traction usually does** — the version that first gathers real holders, liquidity and CA consensus (→ 21.19).
- The strongest historical combination is liquidity lead + holder lead + organic CA consensus, all growing together, plus clean distribution.
- Source acknowledgement is the strongest tie-breaker and the most faked signal. Verify it on the source's own account or site, never via screenshots or replies (→ 21.20).
- External stamps (CEX listings, aggregator pages) can lock in a leader or flip the crown, as the Neiro listing showed (→ 21.18, 21.22).
- Mindshare decides where to search first; it rotates over time, and source launches override it (→ 21.23).
- Acting early means better prices but more wrong-version risk; waiting means clarity at a higher price. Pick deliberately and size accordingly (→ 21.24).
- Most of the value in triage is *elimination*: dropping 95%+ of versions as dead, late, bundled or fake is quick and usually correct.
- "Official" does not mean safe — official tokens have had extreme insider concentration and large drawdowns (→ 13.10).
- Picking the right version is only half the trade: even canonical news-meme tokens often fall 80–95% once attention fades.
- Beta plays ("the wife", "the son") mostly die; the rare survivors had their own viral source (→ 21.26).
- Leaders flip — through listings, endorsements, rugs or dev exits — so re-check the field, especially in the first hours.
- Survivorship bias is everywhere in this topic: you hear about MOODENG and PNUT, not the hundreds of same-day copies that went to zero.
- Not financial advice. Only risk money you can afford to lose entirely, and keep records for HMRC (→ 12).

## Quick-reference card

**Copycat triage in 10 lines**
1. Find the real source event. No source → stop.
2. Note the source's spelling/name. Expect copies with variations.
3. Search ticker + full name on DexScreener (all chains), GMGN/Axiom/Photon and the launchpad ⏳.
4. Sort by liquidity → then holders → then 1h volume. Keep the top 2–3.
5. Note deploy time vs "first to traction" time (graduation, holders, liquidity jump).
6. Safety: mint/freeze, LP, honeypot test, bundle/sniper %, top-10, clusters, dev history.
7. X search + replies: which CA do unrelated people post?
8. Source acknowledgement? Verify on the source's own profile/site only.
9. Chain mindshare + external stamps (CEX, CoinGecko/CMC, community takeover).
10. Clear leader → small sized entry with pre-set exits. Contested → wait or tiny split. No leader after hours → skip.

**Signal cheat sheet**

| Strong | Moderate | Weak / easily faked |
|---|---|---|
| Real source acknowledgement (verified directly) | Organic CA consensus in replies | First deployed |
| Liquidity + holder lead, both widening | Chain mindshare | Volume alone |
| CEX spot listing / aggregator page | Ticker matches the source's spelling | "Official", "Real", "First", "OG" in the name |
| Lead held through first big drawdown | Fast graduation with clean holders | Screenshots, Telegram claims, paid boosts |

**Red flags — walk away**
- CA only available from replies, DMs or Telegram · "airdrop" asks to connect wallet · deployed after the official launch by an unrelated wallet · heavy bundles or linked top holders · "migration to V2, swap here" · endorsement you cannot find on the source's own account · volume high but holders flat.

**Reminders**
- Always buy by CA, not ticker. Leaders flip. First deployed ≠ winner. Official ≠ safe. Not financial advice.
