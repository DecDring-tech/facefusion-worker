# 18 — Finding Early Winners · Part 3: Advanced Edge

> **Level:** 🟠 Advanced. This part assumes you already know the basics of wallet tracking (→ 6.14, 8.12), KOLs (→ 7.8), market-cap tiers (→ 7.7) and dip buying (→ 8.11), plus Parts 1–2 of this section (→ 18.1–18.16).
>
> **Overview:** Parts 1–2 taught you to find new coins and read their early signals. Part 3 is about the *information edges* advanced traders try to build: who is buying (smart money), who is promoting (KOLs), where attention starts (other platforms, other languages, other chains), how coins behave at each size, and how to re-enter coins that have already proven themselves. Every edge here decays as it gets popular, and every one of them can be faked by people who want you to be their exit liquidity. **Read it as a guide to improving odds on small, asymmetric bets, never as a method that reliably finds 100× coins.** Most early coins still go to zero. Not financial advice.
>
> **After this part you can:** build and maintain a vetted wallet watchlist; recognise fabricated "smart money"; understand the KOL call chain and where you sit in it; scan non-crypto and non-English platforms for early attention; spot chain/launchpad rotations; set expectations by market-cap stage; plan second-wave entries; and judge whether a CTO revival is real.

**Contents**
- 18.17 — Smart-money & wallet tracking for early discovery
- 18.18 — Building a wallet watchlist (and spotting fake "smart" wallets)
- 18.19 — KOL dynamics: being early vs being exit liquidity
- 18.20 — Cross-platform signals: TikTok, Reddit, 4chan /biz/, non-English CT
- 18.21 — Chain & launchpad rotation: following where attention moves
- 18.22 — Market-cap milestones ($10k, $100k, $1M, $10M, $100M): what changes at each
- 18.23 — Second-wave & dip entries on proven runners
- 18.24 — CTO revivals: dead coins that come back
- Part summary · Quick-reference card

---

## 18.17 — Smart-money & wallet tracking for early discovery

**Level:** 🟠 Advanced

**What it is**
- Using the public trade history of specific wallets as a *discovery feed*: instead of scanning thousands of new tokens yourself, you let a curated set of historically skilled wallets surface candidates for you to research.
- "Smart money" in meme coins is a loose label for wallets whose realised profits, across many tokens and many weeks, are hard to explain by luck alone. It is a statistical claim about a wallet, not a guarantee about its next trade.
- It differs from copy trading (→ 8.12): copy trading mirrors the trade; discovery tracking treats a buy as a *lead* that still has to pass your own filters (→ 18.8, 16.2).
- There are several distinct "smart" archetypes, and they mean different things when they buy: **snipers** (block-zero or first-minute entries), **curve traders** (buy on the bonding curve, sell around graduation), **momentum/swing traders** (buy at $300k–$5M on breakouts), **conviction holders** (accumulate and hold for weeks) and **insiders** (who know something you don't).
- Tools that make this possible include GMGN (smart-money/KOL tags, wallet PnL), Cielo (multi-chain alerts), Arkham and Nansen (entity labels), plus wallet trackers built into terminals such as Axiom, Photon and BullX ⏳ (features and chain coverage change often).

**What it's used for**
- Shrinking the search space: on busy days launchpads produce far more tokens than any human can check, and a good wallet list acts as a pre-filter (→ 18.6).
- Detecting **convergence**: several independent good wallets buying the same token in a short window is one of the few early signals that is visible on-chain and hard for a single actor to fake cheaply.
- **Lead–lag reading:** knowing which archetype usually moves first (snipers → curve traders → swing traders → KOLs → retail) tells you roughly where in the cycle a token is when a given wallet type appears.
- Defensive use: seeing tracked wallets *sell* tells you the informed money is leaving, often before the chart shows it (→ 6.14).
- Learning: studying how consistently profitable wallets size, enter and exit is one of the best free educations in this market.

**How to use it**
1. **Start from winners, not from leaderboards.** Pick 10–20 tokens that reached $5M+ in the last 1–3 months and list the wallets that bought *early but not in the first block* (e.g. under $300k market cap). Wallets that appear across several winners are candidates.
2. **Exclude the obvious non-copyable wallets:** the deployer, bundle wallets funded together, MEV/sandwich bots and arbitrage bots (→ 10.6, 10.7). Their profits come from privileged position or speed you cannot replicate.
3. **Vet each candidate over 30–90 days** using realised (not unrealised) PnL, number of tokens traded, median entry market cap, median hold time and worst losses (full rubric → 18.18).
4. **Tag each wallet by archetype** so a buy alert carries meaning: a sniper buying is noise for a manual trader; a swing trader known for $1M entries buying at $400k is more informative.
5. **Set tiered alerts** (Cielo, GMGN or a Telegram bot ⏳): Tier 1 wallets alert on any buy; Tier 2 only above a size threshold; all tiers alert on large sells of tokens you hold.
6. **Define a convergence rule**, e.g. "3+ independent Tier 1–2 wallets buy within 60 minutes, and none were funded from a common source" (→ 6.7 Bubblemaps).
7. **On an alert, check the entry gap:** where did they buy versus the current market cap? If they are already up 3–5×, your risk/reward is much worse than theirs.
8. **Run your full rejection filter anyway** (→ 18.8, 16.2): smart wallets buy rugs too, they just exit faster than you will.
9. **Size as a follower, not as a peer:** use smaller positions than you would on your own high-conviction finds, because you have less information and later entry.
10. **Track the outcome of every alert you act on** and every one you skip, so you can measure whether the list actually adds value (→ 18.30).

**Why it's good**
- On-chain behaviour is harder to fake than social posts: a wallet that commits real capital is giving a costlier signal than one that tweets.
- It is one of the few retail-accessible ways to borrow research, timing and network access from people with better information.
- Convergence across *independent* wallets can catch a token in the window between "insiders know" and "the timeline knows".
- Sell alerts are a strong risk-management layer even if you never use the buy side.
- It scales: once built, a list does the scanning 24/7 through alerts.

**Why it's bad / risks / limitations**
- **Latency:** you see their buy after it lands, then you research, then you buy, by which time their buy, other copiers' buys and bots front-running copiers have moved the price.
- **Information asymmetry:** you see *what* they bought, not *why*, how much of their bankroll it is, or whether it is a hedge, a test or a favour to a friend.
- **Tracked wallets know they are tracked.** Popular smart wallets may deliberately buy small to attract followers and sell into them (→ 18.18).
- **Edge decay:** a wallet's edge fades as more people copy it, as markets change, or as the owner moves to fresh wallets.
- PnL tools mis-measure cost basis (transfers in, airdrops, multi-wallet setups), so "smart" rankings are noisier than they look.
- Convergence can be manufactured: one entity running 10 wallets looks like 10 independent signals unless you check funding.

**Expert notes**
- The most informative buys are often **mid-cap entries by swing traders** (roughly $300k–$3M), because those wallets usually need the token to keep running to profit; a sniper's block-zero buy only needs a few seconds of buying.
- Weight wallets by **copyability**: a wallet whose median hold is 40 seconds is not a lead for a human, however profitable it is.
- **Funding-flow tracking** can be more valuable than trade tracking: skilled traders often fund fresh wallets from a known main wallet or a CEX; following the SOL/ETH movement can reveal new wallets before they are labelled anywhere.
- Watch **what smart wallets ignore**: if a token is trending hard and none of your vetted wallets touch it, that absence is information (often a sign of bundled or insider supply they spotted).
- Distinguish **"bought" from "received"**: tokens transferred into a wallet (allocations, KOL payments) are not a market buy, and many dashboards show them confusingly.
- Treat **partial sells** carefully: a smart wallet selling 50% at 3× is "initials out" (→ 8.6), not necessarily bearish; a full exit plus a transfer to a CEX is more meaningful.
- The best wallet lists are **private and small** (often 20–60 wallets). Public "top smart money" lists are, by construction, the most crowded and most baited.
- Smart-money signals are **regime-dependent**: in hot markets almost every follow works for a while; in cold markets the same wallets lose more often and the list looks worse than it is.

**Worked example (hypothetical)**
- You maintain 40 wallets. At 14:02 a Tier 1 swing trader (median entry $600k, median hold 9 hours, realised profit over 90 days across 140 tokens) buys a cat-themed token at $420k market cap.
- At 14:19 and 14:41 two more Tier 1–2 wallets buy at $510k and $650k. Bubblemaps shows no shared funding; one was funded from a CEX 8 months ago, the other from a long-standing main wallet.
- Your 60-second check (→ 16.2) passes: top 10 holders 19% ex-LP, dev sold early, no bundle cluster above 3%.
- You buy a quarter-size position at $700k. Entry gap: you are 1.7× behind the first wallet, which is acceptable under your rule (max 3×).
- At $1.6M the first wallet sells half. You take your initials out (→ 8.6). The token later tops at $2.4M and fades to $500k; your remaining bag is a small loss but the trade overall is profitable.
- Lesson: the value came from convergence plus an exit signal, not from blindly holding what "smart money" bought.

**Related:** → 6.14 Smart-money tools · → 8.12 Copy trading · → 6.7 Bubblemaps · → 18.18 Watchlists & fake wallets · → 18.26 Automated pipelines · → 10.7 Bundle detection

---

## 18.18 — Building a wallet watchlist (and spotting fake "smart" wallets)

**Level:** 🟠 Advanced

**What it is**
- A **wallet watchlist** is your private, vetted, categorised list of addresses whose trades you monitor, with notes on why each is there, what archetype it is and when it was last reviewed.
- A **fake smart wallet** is any address whose impressive record comes from something other than repeatable trading skill: insider access, launch bundles, self-dealing, curated presentation, or deliberate baiting of copy-traders.
- The core problem: wallet PnL is public, so anyone who wants followers (or exit liquidity) has an incentive to **manufacture a record that looks like skill**.
- Fakes fall into recognisable families: insider wallets, bundle wallets, cherry-picked/farmed PnL, wash/self-traded PnL, cost-basis artefacts, uncopyable bots and **bait wallets**.

**What it's used for**
- Producing a discovery feed you can trust more than public leaderboards (→ 18.17).
- Avoiding the most common copy-trading trap: following a wallet whose "wins" were never available to you, or which exists to sell to you.
- Defensive mapping: knowing which wallets are insiders, deployers and serial bundlers lets you spot them early in *new* tokens and walk away.

**How to use it (build, vet, maintain)**
1. **Source candidates from several places:** early buyers of past winners (→ 18.17 step 1), GMGN/Cielo smart tags, KOL tracking sites ⏳, wallets that repeatedly appear in your own winners' early holder lists. Never source only from one leaderboard.
2. **Pull 60–90 days of history** per wallet, at least 30–50 distinct tokens. A record built on 5 tokens is an anecdote.
3. **Score realised PnL only**, and check its distribution: how much of total profit came from the top 1 and top 3 trades? A wallet where 90% of profit is one trade is lucky or connected, not proven.
4. **Check entry timing per token:** what share of its wins were bought in the creation block or the first few seconds? A high share means sniper/insider, not a discretionary trader.
5. **Check funding:** where did the wallet's first SOL/ETH come from? Shared funding with deployers or with other "smart" wallets is a red flag (→ 6.7, 6.8).
6. **Check whether it trades tokens it (or its cluster) deployed** or received for free before launch. Those wins are self-dealing.
7. **Check how it exits:** does it sell into spikes of buying from many small wallets right after its own buy becomes visible? That is the signature of a wallet monetising followers.
8. **Assign archetype, tier and a review date.** Remove or demote wallets whose last 30 days diverge sharply from their history, that go quiet (owner may have migrated) or that become heavily followed.
9. **Keep notes on known bad actors too** (serial deployers, bundlers, KOL dump wallets) as a blacklist; their presence in a new token is a fast reject (→ 18.8).
10. **Re-vet quarterly at minimum**; meme markets change fast enough that a list unchanged for six months is mostly stale.

**How fake "smart" wallets are made — and how to spot each**
- **Insider wallets:** belong to people who knew about a launch, a listing, a KOL campaign or a celebrity token in advance. Their PnL is genuine but the edge is information you will never have. *Tell:* entries minutes before public catalysts, tight clustering with deployer funding, wins concentrated in tokens with the same team or launch operator (→ 7.9, 13.11).
- **Bundle wallets:** wallets that bought in the same transaction bundle or slot as token creation, typically funded from one source (→ 9.6, 10.7). Near-zero cost basis makes every sale look like a 50–500× trade. *Tell:* buys in the creation slot, identical buy sizes, funding from the same wallet minutes before launch, Bubblemaps clusters.
- **Cherry-picked PnL:** someone runs dozens or hundreds of wallets and only promotes the few that happened to win; the losers are never shown. It is survivorship bias manufactured on purpose. *Tell:* the "star" wallet is young, has few tokens, and sibling wallets funded from the same source have poor records.
- **Screenshot PnL:** PnL cards from terminals showing one trade or one wallet, posted on X/Telegram. They can be cropped, selected or edited. *Tell:* no full address provided, or the full address shows a very different overall record.
- **Wash / self-traded PnL:** a wallet "sells" to another wallet the same person controls, or round-trips through thin pools it dominates, to create realised profit on paper. *Tell:* counterparties are linked, trades occur in illiquid tokens with few other participants.
- **Cost-basis artefacts:** tokens received by transfer, airdrop or allocation often show as zero-cost in PnL tools, so selling them looks like infinite profit. KOL payment allocations commonly look like this. *Tell:* "transfer in" rather than "swap" as the acquisition, and no SOL/ETH outflow at entry.
- **Unrealised PnL inflation:** a wallet holding a large bag of an illiquid token whose price spiked looks hugely profitable but could never sell at that price (→ 18.29). *Tell:* most "profit" is unrealised and in tokens with tiny liquidity relative to the bag.
- **Uncopyable bots:** MEV sandwich bots, arbitrage bots and ultra-fast sniper bots show excellent PnL but rely on block position, private order flow or microseconds. *Tell:* hundreds of trades per day, holds measured in seconds, profits from many tiny trades.
- **Bait wallets:** the most dangerous family. A wallet builds a genuine-looking record (sometimes with real skill, sometimes with farmed wins), gets onto public smart-money lists, and then makes visible small buys in tokens where the same owner holds a larger, cheaper position in other wallets. Copiers buy, and the hidden wallets sell into them. *Tell:* the tracked wallet's buy is small relative to its usual size, a cluster of other wallets bought earlier and cheaper, and those wallets sell within minutes of the copy-wave.
- **Purchased or "aged" wallets:** wallets with history can change hands or be repurposed; a long, clean history then sudden behaviour change is a warning. *Tell:* a long dormant gap followed by a new trading style or new funding source.
- **Volume-bot wallets:** wallets that trade constantly in one token to create fake activity (→ 10.13) sometimes show up on "top traders" lists. *Tell:* constant small buys and sells in a single token, near break-even, from wallets funded together.

**Why it's good**
- A carefully vetted list is a genuine, if small and decaying, informational edge that most retail traders never build.
- The vetting process itself teaches you forensic skills (funding traces, cluster analysis, cost-basis reading) that also protect you from rugs (→ Section 17).
- A blacklist of known bad actors is often worth more than the whitelist: it gives fast, high-confidence rejections.
- Keeping archetype and tier labels turns raw alerts into contextual signals.

**Why it's bad / risks / limitations**
- It is time-consuming, and lists decay; a stale list can be worse than none because it gives false confidence.
- You can never fully prove independence between wallets: sophisticated operators fund through CEXs, bridges and mixers precisely to defeat cluster analysis.
- Even genuinely skilled wallets lose often; copying a 40% win-rate trader without their sizing and exits can turn a profitable strategy into a losing one for you.
- Commercial "smart money" labels are opaque, can be wrong, and are themselves targets for gaming ⏳.
- Some de-anonymisation techniques (doxxing real people behind wallets) raise ethical and legal issues; stick to on-chain behaviour, not identities.

**Expert notes**
- The single best fake-detector is **"could I have got this trade?"** If the entry was in the creation slot, before a public catalyst, or via a transfer, the answer is no, so the trade does not count towards skill.
- Look at **profit concentration**: genuine discretionary traders usually show many small-to-medium wins and controlled losses; fakes often show a few spectacular wins and either hidden or missing losses.
- **Median beats mean.** Median entry market cap, median hold time and median trade result describe the wallet you would actually be copying; averages are dominated by outliers.
- A wallet that is **profitable while its followers lose** is the defining pattern of a bait or KOL-dump wallet. You can approximate this by looking at what price new small buyers paid in the 10 minutes after the tracked wallet's buy versus where the tracked cluster sold.
- **Popularity is a cost.** Once a wallet appears on public "smart money" feeds, assume part of its activity is now aimed at its audience. Some pros deliberately drop wallets once they become widely tracked.
- Skilled traders rotate wallets; following **funding trails** from a vetted main wallet or a known CEX withdrawal pattern sometimes lets you keep tracking them after they move.
- Keep **separate lists by chain** (Solana, Base, BNB Chain, Ethereum ⏳): skill does not always transfer between ecosystems with different bots, launchpads and fee structures.
- Record **why** each wallet is on the list. When you review, you are testing that hypothesis, not just the PnL number.

**Worked example (hypothetical)**
- A Telegram channel promotes "the smartest wallet on Solana": +$1.9M realised in 30 days, 82% win rate.
- You pull the full address. It traded only 22 tokens; 71% of its profit came from two tokens, both bought in the creation slot with identical 1.5 SOL buys, alongside 11 other wallets funded from the same source 4 minutes earlier. That is a bundle, not skill.
- Three other wins show "transfer in" acquisitions with zero cost basis: allocations, not trades.
- Over the last week it made small, visible 0.5 SOL buys in four new tokens. In each case a cluster of fresher wallets had bought earlier and sold within 8–15 minutes as copy-buyers piled in.
- Verdict: blacklist it, and add the funding wallet and the earlier-buying cluster to your bad-actor list. Its next appearance in a new token is a fast reject.

**Related:** → 18.17 Smart-money tracking · → 6.7 Bubblemaps & clusters · → 9.6 Bundled launches · → 10.7 Bundle detection forensics · → 10.13 Volume bots · → 17.10 Bundle detection · → 18.31 Traps disguised as gems

---

## 18.19 — KOL dynamics: being early vs being exit liquidity

**Level:** 🟠 Advanced

**What it is**
- The study of **how KOL calls move money**, who profits at each stage of a call, and where an ordinary follower sits in that chain (→ 7.8 for KOL basics, 11.7 for paid promotion).
- A KOL call is not a single event but a **sequence**: sourcing (the KOL finds or is handed the token), positioning (the KOL and sometimes their inner circle buy), publication (the post or channel message), reaction (followers and their bots buy), and distribution (early holders sell into that reaction).
- **Exit liquidity** means the buyers whose purchases let earlier holders sell at a profit. In a KOL call, the later tiers of followers are structurally the exit liquidity of the earlier tiers.
- Being "early" relative to a KOL means owning a token *before* the call is published, ideally before the KOL themselves; being late means buying because of the call.

**What it's used for**
- Understanding why so many retail traders lose on coins that "were called" by famous accounts, even when the call briefly pumps.
- Using KOL activity as an **attention forecast** (which coins are likely to receive promotion) rather than as a buy signal.
- Spotting coordinated campaigns, paid promotion and KOL dump patterns before they cost you money.

**How followers become exit liquidity (mechanics)**
1. **Pre-positioning:** the KOL (or a project paying them) buys first at a low market cap. Paid KOLs are sometimes given token allocations for free or at a discount, so their cost basis is near zero.
2. **Tiered publication:** many KOLs run paid groups. The CA reaches the paid/VIP tier first, then a semi-public Telegram channel, then X. Each tier buys from the previous tier.
3. **Bot front-running:** traders and bots watch the KOL's known wallet and buy as soon as it moves, before the post. Others run bots that parse KOL posts and buy within seconds of publication. A human follower is behind both.
4. **The post spike:** followers' buys push price up quickly on thin liquidity; each buy has worse slippage than the last (→ 10.4).
5. **Distribution into the spike:** the KOL, the inner circle, the bots and the project insiders sell into that flow. Their sells are absorbed by followers still buying.
6. **The fade:** once follower buying slows, there is no new buyer; price retraces, often below the pre-call level. Late followers hold the bag.
7. **The narrative patch:** the KOL may post "still bullish, shaking out weak hands" or simply move on to the next call; a coordinated wave of KOLs can extend the fade over hours.

**How to use it (be early or stand aside)**
1. **Never treat a post as the entry.** Treat it as information that a wave of buying has just happened and a wave of selling is coming.
2. **Check the KOL's wallet before acting** (Kolscan-style trackers, GMGN KOL tags, Arkham labels ⏳): when did they buy, at what market cap, and have they sold?
3. **Measure the gap:** if price is already 3×+ from the KOL's entry when you see the post, you are in the exit-liquidity tier by definition.
4. **Look for coordination:** several KOLs posting the same CA within an hour, similar wording, or the same "alpha" phrasing usually indicates a paid campaign (→ 9.9, 11.7).
5. **Score KOLs by follower outcomes, not by their own PnL:** what was the price 1 hour, 24 hours and 7 days after each call compared with the price at the post? A KOL whose calls are mostly lower 24h later is a distribution channel, not a source.
6. **Front-run the attention, not the KOL:** coins that fit the current meta, have clean holders and are gaining organic traction (→ 18.13, 18.14) are the kind KOLs pick up next. Owning those before any call is the legitimate version of being early.
7. **Use post-call dumps as a later entry zone** on coins that pass your filters: after the KOL wave has distributed, supply is often more spread out (→ 18.23).
8. **Report and avoid** clearly undisclosed paid promotion; do not join "pump groups" whose purpose is coordinated buying and dumping. That is market manipulation, not a strategy.

**Why it's good (understanding it)**
- It explains the single biggest structural loss pattern for retail meme traders and lets you opt out of it.
- KOL activity is a usable **attention map**: knowing which accounts move which communities helps forecast where flows may go next.
- Some KOLs do share genuine research and hold their calls; scoring by follower outcomes separates them from distribution channels.
- Wallet transparency means you can test KOL honesty yourself instead of relying on reputation.

**Why it's bad / risks / limitations**
- Even honest KOLs create exit-liquidity dynamics just by having a large audience: their followers' buys are bots' exits.
- KOLs and projects increasingly use fresh or unlabelled wallets, so a "KOL didn't sell" reading can be false.
- Engagement can be bought (→ 9.9); follower counts and likes are weak evidence of influence or honesty.
- Paid groups promising "earlier" calls are themselves often a layer of the same pyramid: you pay to become exit liquidity for the tier above.
- **Legal risk:** undisclosed paid promotion may be illegal. In the UK, communicating a cryptoasset financial promotion without the required approval can be a criminal offence under s21 FSMA, the FCA has published finfluencer guidance (FG24/1) and brought criminal charges against finfluencers in 2024 (→ 12.11). Joining or running coordinated pump schemes can also amount to fraud (→ 12.8).

**Expert notes**
- Think of every call as having a **"call cost basis ladder"**: project/insiders → KOL → paid tier → bot front-runners → public tier → late retail. Ask honestly which rung you are on.
- The cleanest signal from a KOL is **what they keep holding through drawdowns**. A KOL who buys with size and holds for weeks carries information; one who exits within the hour is selling attention.
- **"Bundled KOL rounds"** (a project giving many KOLs small allocations before launch) create a hidden overhang: each KOL is a seller-in-waiting. Clusters of KOL-labelled wallets receiving tokens by transfer pre-launch are a major warning.
- **Fade the obvious, respect the novel:** a post from a huge generalist KOL on a coin already at $20M often marks a local top; an unusual, unpaid-looking endorsement from an account outside crypto (a mainstream creator) can be the start of real new demand.
- **Delete-and-deny patterns** matter: KOLs who delete posts after a coin dumps are telling you how to weigh their future posts.
- The more **fragmented the KOL landscape** (many mid-size callers rather than a few giants), the shorter each call's spike tends to be, because attention is split and bots are faster ⏳.
- "Not financial advice" disclaimers do not change whether a promotion is lawful; disclosure of payment and UK financial-promotion rules are separate questions (→ 12.11).
- Changes in platform rules (e.g. X restricting reward-for-posting apps in early 2026 ⏳, per → 7.8) change the economics of shilling, so re-check how KOL incentives work periodically.

**Worked example (hypothetical)**
- A frog-themed token sits at $180k. At 19:58 a KOL-labelled wallet buys 4 SOL. At 20:00 the KOL's paid group receives the CA; by 20:04 market cap is $420k.
- At 20:06 the KOL posts to 300k followers on X. Post-parsing bots buy within seconds; market cap spikes to $1.1M by 20:09.
- Between 20:07 and 20:15 the KOL wallet sells in five pieces, and so do 14 wallets that bought between 19:58 and 20:03.
- A follower who saw the post at 20:10 and bought at $1.05M watches it fall to $380k by 21:00 (−64%). The KOL posts "accumulating the dip" at 21:30; their wallet holds nothing.
- Defensive takeaway: the wallet check (bought at $180k, already selling) would have taken 30 seconds and placed the follower clearly in the exit-liquidity tier.
- Constructive takeaway: if the coin passes filters and holds $350–400k for a day with holders still rising, *that* post-distribution base is a far better entry than the post itself (→ 18.23).

**Related:** → 7.8 KOLs & influencers · → 11.7 KOL marketing · → 9.5 Pump & dumps · → 9.9 Fake socials & paid shills · → 12.8 Market manipulation law · → 12.11 Legal risk for promoters · → 18.13 Social velocity

---

## 18.20 — Cross-platform signals: TikTok, Reddit, 4chan /biz/, non-English CT

**Level:** 🟠 Advanced

**What it is**
- Watching attention on platforms *outside* English-language Crypto Twitter (CT) to spot memes, tickers or narratives before they reach the crypto mainstream, or to judge whether a coin's audience is broadening.
- The core platforms: **TikTok** (mass-market virality, often where non-crypto memes are born or peak), **Reddit** (crypto subreddits plus huge non-crypto communities), **4chan /biz/** (anonymous, fast, chaotic crypto board with a long meme-culture history) and **non-English CT** (Chinese, Korean, Japanese, Turkish, Vietnamese, Spanish/Portuguese, Russian-speaking Telegram and others).
- Also relevant: YouTube Shorts, Instagram Reels, Discord servers, Farcaster/Zora (Base-native social), Binance Square, and Telegram call channels ⏳.
- The underlying idea is **attention arbitrage**: the same meme or ticker can be "early" in one community and "late" in another, and attention tends to flow from one to the next.

**What it's used for**
- Spotting a meme's cultural momentum *before* a coin exists or before the crypto crowd notices (→ 18.4, 18.16).
- Judging whether a coin's attention is broadening (new audiences discovering it) or narrowing (the same CT accounts reposting each other).
- Catching region-specific runs, for example tokens driven by Chinese-language or Korean communities that English CT often notices late.
- Detecting when a coin has reached its final, least-informed audience, which is often a late-cycle warning.

**How to use it**
1. **Separate "meme signals" from "coin signals."** A meme trending on TikTok is a meme signal; a TikTok video shilling a contract address is a coin signal, and usually a late one.
2. **TikTok:** track view counts and creator diversity on a meme's hashtag or sound. Rising use by many unrelated creators is organic; a cluster of new accounts posting the same template is likely paid or botted.
3. **Reddit:** watch non-crypto subreddits (animals, gaming, internet culture) for viral characters, and crypto subreddits such as r/CryptoMoonShots, r/SatoshiStreetBets and r/memecoins ⏳ for coin mentions. Treat crypto-subreddit shills as late, noisy and frequently paid.
4. **4chan /biz/:** skim thread titles for recurring tickers or memes across several days. A ticker that survives multiple threads and generates *original* memes is more interesting than a one-thread CA spam.
5. **Non-English CT:** follow a handful of reputable accounts and channels per language, use translation tools, and learn the local-language names or tickers for current memes (e.g. Chinese-character tickers on BNB Chain ⏳).
6. **Correlate with on-chain data:** a cross-platform signal is only actionable if you can find the canonical contract address and it passes your filters (→ 18.8). Many platforms spawn several copycat tokens for one meme.
7. **Use simple trackers:** Google Trends, platform search for the term over 7 days, Know Your Meme-style entries for meme origin, and keyword alerts on X ⏳.
8. **Log the sequence:** note on which platform you first saw each winner and each loser; over months this tells you which sources lead for *your* niche (→ 18.30).

**Why it's good**
- Mainstream attention is the fuel for the biggest meme runs; tokens that reached hundreds of millions usually tapped audiences beyond on-chain traders (→ 7.14, 13.15).
- Off-CT signals are less crowded: far fewer traders systematically monitor TikTok sounds or Korean Telegram than watch X.
- Non-English communities sometimes run their own metas (e.g. the BNB Chain and Four.meme surge with Chinese-language memes in October 2025, → 7.3 ⏳), which can be early from an English-speaking viewpoint.
- Platform breadth is a good **durability check**: memes that exist across many platforms and languages tend to outlast CT-only memes.

**Why it's bad / risks / limitations**
- **Noise and fakery:** all these platforms have bots, paid engagement and coordinated shilling; view counts and upvotes can be bought (→ 9.9).
- **The ticker problem:** a viral meme can have dozens of tokens; picking the wrong one is common, and the "real" one is decided by where liquidity and big accounts settle (→ 13.15).
- **Language barrier scams:** fake "Chinese whale" or "Korean exchange listing" narratives are used to pump coins to English audiences who cannot verify them.
- 4chan and some Telegram communities contain offensive content, malware links and phishing; use a separate browser profile and never connect wallets from links found there (→ 2.11 Phishing, 2.15 Device hygiene).
- When TikTok or Reddit *crypto* creators push a specific coin, it is usually the final, least-informed wave of buyers.
- Regional regulation varies; some local exchanges or launchpads geoblock UK users, and bypassing geoblocks can breach terms of service.

**Expert notes**
- **Meme first, coin second:** the cleanest cross-platform edge is noticing a meme accelerating in mainstream culture and then checking whether a credible coin already exists, rather than starting from coin shills.
- **Breadth beats intensity:** 50 unrelated small creators using a meme is a stronger signal than one huge account posting it 10 times.
- **Lead platforms rotate:** /biz/ was historically early on some memes, X dominated the Solana era, and Base-native social (Farcaster/Zora) and Chinese-language CT have each led specific waves ⏳. Do not hard-code a single "alpha source".
- **Korean demand often appears via exchange listings:** listings on Korean exchanges such as Upbit and Bithumb have historically caused sharp moves for some tokens; treat rumours of such listings with high suspicion until officially announced (→ 7.10) ⏳.
- **Translation tells you sentiment, not context:** jokes, sarcasm and local slang translate badly. Weight on-chain evidence more than translated enthusiasm.
- **Count independent origins:** if every mention traces back to the same few accounts or the same Telegram group, it is a campaign, not a cross-platform signal.
- **Late-stage tell:** when your non-crypto friends ask you about a meme coin they saw on TikTok, the marginal buyer pool may be close to exhausted.
- Respect **ethics around real people and animals**: tokens built on a private person's viral moment can face backlash, takedowns or legal disputes that kill momentum (→ 11.13, 13.15).

**Worked example (hypothetical)**
- Monday: a clip of a dancing capybara in a raincoat starts trending on TikTok; 300+ unrelated creators use the sound within 48 hours. No crypto content yet.
- Tuesday: three capybara tokens launch on pump.fun; you note them but buy nothing.
- Wednesday: one token gains a meme-heavy /biz/ thread and an X community with original art; holders rise from 400 to 2,100 while the other two stall. Your filters pass on that one.
- You buy a small position at $600k. The meme reaches Reddit's front page Thursday; the token runs to $7M.
- Friday: TikTok crypto creators start posting "the next 100× capybara" videos with the CA. You treat that as a late-stage tell and sell most of your position at $9M; it later fades to $2M.
- Note: this is a best-case illustration. In most cases, none of the three tokens would have survived the week.

**Related:** → 18.4 What makes a meme spread · → 18.13 Social velocity · → 18.16 Catalyst hunting · → 6.13 Narrative & meme strength · → 7.12 News & catalyst trading · → 13.15 Animal news tokens · → 9.9 Fake socials

---

## 18.21 — Chain & launchpad rotation: following where attention moves

**Level:** 🟠 Advanced

**What it is**
- The tendency for meme attention and liquidity to migrate between **chains** (e.g. Ethereum → Solana → Base → BNB Chain and back) and between **launchpads** (e.g. pump.fun vs LetsBonk, Four.meme, Zora, Clanker ⏳), not just between metas (→ 7.6, 8.13).
- A rotation usually starts with a change in incentives or novelty (lower fees, creator rewards, a new format, a big ecosystem backer) and moves as the core group of active on-chain traders shifts its bankroll.
- Historical examples in this vault: PEPE's 2023 Ethereum run, Solana's 2024 dominance via pump.fun, the Base AI-agent and content/creator-coin wave, LetsBonk briefly overtaking pump.fun's launch share in mid-2025, and the BNB Chain/Four.meme surge in October 2025 (→ 7.3, 13.16) ⏳.

**What it's used for**
- Being in the right venue when a new wave starts, when competition is lowest and fresh liquidity is arriving.
- Avoiding the "last stop" of a rotation, where liquidity is leaving and exits are crowded.
- Choosing which tooling, wallets and bridges you need ready *before* a rotation, so you are not setting up while the opportunity passes.

**How to use it**
1. **Track launch counts and graduation rates by launchpad** (Dune dashboards, launchpad stats pages ⏳). A rising share of launches is a weak signal; a rising share of *graduations* and post-graduation volume is stronger.
2. **Track DEX volume and active traders by chain** (DefiLlama, Dune, terminal stats ⏳). Look for week-on-week shifts, not single days.
3. **Watch the infrastructure:** when major terminals (GMGN, Axiom, Photon, BullX ⏳) and safety tools add support for a new chain or launchpad, they are responding to user demand.
4. **Watch where your vetted wallets go:** if several Tier 1 wallets start bridging to a new chain, that is a rotation signal from people with skin in the game (→ 18.18).
5. **Identify incentives and their end dates:** fee rebates, creator-fee programmes, platform-token buybacks or ecosystem grants pull activity in; when incentives end, activity often leaves.
6. **Prepare before you need it:** set up a separate wallet on the new chain, learn its explorer and safety tools, and test a small bridge (→ 3.10). First trades on unfamiliar infrastructure are where costly mistakes happen.
7. **Enter rotations with the leader first:** the first token to break out on a new chain or pad often becomes its flagship; later copies are usually weaker (→ 8.13).
8. **Set exit triggers for the rotation itself:** falling graduation rates, more launches with less volume each, leaders failing to make new highs, and your wallets bridging back out.

**Why it's good**
- Early in a rotation, bot competition and sniper sophistication on the new venue are often lower and liquidity is fresh, which improves odds for prepared manual traders.
- The first meme leaders on a newly hot chain or pad can attract outsized attention because they are the obvious "flagship" for newcomers.
- Rotation awareness explains sudden drops in your current venue's activity that have nothing to do with your specific coin.

**Why it's bad / risks / limitations**
- **New venues have immature safety tooling:** checkers built for Solana (e.g. RugCheck) may not cover a new chain, and EVM checkers (GoPlus, Honeypot.is, Token Sniffer ⏳) may lag new token standards or launchpad contracts (→ 6.5).
- **Contract and platform risk:** new launchpads may have bugs, admin keys or unclear fee mechanics (→ 9.14). pump.fun itself had a ~$1.9M exploit in May 2024 (→ 13.16).
- **Bridging risk and cost:** bridges can be exploited, delayed or misused; moving funds across chains adds fees and time (→ 3.10).
- **Incentive-driven rotations are fragile:** activity bought with rewards often disappears when rewards stop.
- **Geoblocking:** pump.fun blocked UK users in December 2024 after an FCA warning (→ 13.16); other platforms may restrict UK users too ⏳. Circumventing geoblocks may breach terms of service and remove any recourse.
- Chasing every rotation fragments your capital, attention and tooling, and adds tax-record complexity across chains (→ 12.5).

**Expert notes**
- **Rotations are people, not chains.** A few thousand highly active traders account for much of meme volume; their migration is the rotation. Track them, not headlines.
- The **lifecycle of a launchpad meta** tends to rhyme: novelty → incentives → influx of traders → bots and bundlers arrive → extraction rises → returns fall → traders leave. The early part of that curve is where odds are best.
- **Ecosystem backing matters:** a chain whose founders, foundation or affiliated exchange actively amplify memes can sustain a rotation longer; the October 2025 BNB Chain wave was widely linked to such amplification ⏳.
- **Native-asset strength is a tailwind:** memes on a chain whose base asset (SOL, ETH, BNB) is rising enjoy a wealth effect; a falling base asset drains meme liquidity on that chain (→ 7.5).
- **Format rotations count too:** bonding-curve launches, presales, "content coins", creator coins and AI-agent launchpads each had their windows. A new *format* can be a bigger rotation than a new chain.
- **Being early to a rotation that never catches** is the commonest failure; cap your "new venue" allocation until you see graduations and repeat volume.
- **Dominance usually reverts partially:** challengers to an incumbent launchpad often take share briefly before the incumbent responds with fee or feature changes, as pump.fun did after LetsBonk's mid-2025 surge (→ 13.16) ⏳.
- Keep a **per-chain readiness checklist** (wallet, explorer, safety checker, terminal, bridge route, gas balance) so you can act within minutes rather than hours.

**Worked example (hypothetical)**
- Over two weeks, a launchpad on a mid-size EVM chain goes from 2% to 11% of tracked daily meme launches and, more importantly, its graduated tokens' daily volume triples.
- Two major terminals announce support. Four of your Tier 1 wallets bridge funds there in the same week.
- You set up a fresh wallet, test a $20 bridge, and learn the chain's explorer and checker. You allocate 15% of your meme bankroll to the new venue, in small positions.
- The venue's first breakout token goes from $400k to $30M in five days; you catch part of it from $1.5M. Most of your other positions there go to zero.
- In week four, launches keep rising but volume per token falls and leaders stop making highs; your wallets bridge back. You exit the venue with a net profit driven by one winner.
- Lesson: the rotation paid because you prepared early, sized small, and left on objective signals, not because every coin there worked.

**Related:** → 7.6 Liquidity rotation · → 8.13 Narrative/meta rotation · → 3.12 Choosing a chain · → 3.10 Bridging · → 4.7 Other launchpads · → 13.16 pump.fun's rise · → 9.14 Platform risk

---

## 18.22 — Market-cap milestones ($10k, $100k, $1M, $10M, $100M): what changes at each

**Level:** 🟠 Advanced

**What it is**
- A stage-by-stage map of how a meme coin's **holders, liquidity, participants and volatility** typically change as it crosses round-number market caps. It builds on the tier table in 7.7 by focusing on *transitions* and what each one demands.
- Each milestone is a filter: the overwhelming majority of tokens never reach $100k, and each further 10× step removes most of the survivors (→ 18.1). The descriptions below describe the minority that get there.
- Numbers are rough conventions for Solana-style launches in active markets; they shift with base-asset prices, launchpad parameters and market regime ⏳.

| Milestone | Holders (typical) | Liquidity | Main participants | Volatility & behaviour |
|---|---|---|---|---|
| ~$10k | Tens; dev + snipers dominate | Bonding curve only (no LP) ⏳ | Snipers, bots, dev, curve gamblers | Extreme; one wallet can double or halve it |
| ~$100k | Hundreds | Around graduation/migration to a DEX pool ⏳ | Curve traders, early momentum wallets, first scanners | Very high; dev/sniper exits decide survival |
| ~$1M | ~1,000–3,000 | Tens to low hundreds of $k | Swing traders, smaller KOLs, trend scanners | High; 50%+ pullbacks routine |
| ~$10M | ~5,000–15,000+ | Hundreds of $k to low $M | Bigger KOLs, whales, aggregator trending, some funds | Still high; real community or slow bleed |
| ~$100M | Tens of thousands | Several $M+, multiple venues | Large whales, funds, CEX scouts, mainstream retail, perps | Lower % swings but larger $ flows; CEX news dominates |

*(Holder and liquidity ranges are illustrative orders of magnitude, not rules; bot-inflated holder counts are common, → 9.8.)*

**What it's used for**
- Setting realistic expectations for each position: what multiple is plausible from here, and what has to change for the next milestone to happen.
- Picking the right checks for the stage you are buying into (e.g. dev/sniper analysis matters most below $100k; liquidity depth and unlock/CEX dynamics matter most above $10M).
- Planning exits around milestones, where profit-taking and new-buyer arrival collide (→ 18.28).

**How to use it — what typically changes at each milestone**
1. **~$10k (fresh launch / early bonding curve):** holders are a handful of wallets, often including the dev, snipers and bundle wallets; there is no independent liquidity beyond the curve itself; price is set almost entirely by a few buys. *Check:* dev buy size, bundle %, sniper count (→ 18.8, 18.9). *Reality:* most tokens die here within minutes to hours.
2. **~$10k → $100k (the curve climb):** holder count rises into the low hundreds if real interest appears; snipers decide whether to dump or hold; launchpad "king of the hill"/trending placements start bringing scanners ⏳. *Check:* is buying from many small independent wallets or a few large ones? (→ 18.9).
3. **~$100k (graduation zone):** on bonding-curve launchpads the token typically migrates to a DEX pool around here ⏳ (→ 4.6, 18.10). It becomes visible on DexScreener/Birdeye and to terminal screeners; a wave of curve buyers takes profit at or just after migration.
4. **$100k → $1M (proof of demand):** holders grow from hundreds into the low thousands; first small KOLs and Telegram callers appear; the first big pullbacks (often 40–70%) test whether anyone buys dips. *Check:* holder growth during pullbacks, top-10 concentration falling, organic social (→ 18.11, 18.14).
5. **~$1M:** the token is now on many traders' radar and swing-trader wallets become the marginal buyers; rugs and slow rugs remain common because insiders can still exit meaningful sums. *Check:* insider/bundle supply remaining, liquidity versus your intended size.
6. **$1M → $10M (community or bust):** requires a genuine community, a meme that spreads beyond the initial cohort, and usually mid-to-large KOL attention or a catalyst; DexScreener/aggregator trending and paid boosts become part of the battle (→ 11.10). Holder count typically reaches the thousands to low tens of thousands.
7. **~$10M:** liquidity becomes meaningful (often hundreds of thousands to low millions), so larger wallets can enter and exit; whales and some funds start to participate; pullbacks of 30–60% remain normal. *Check:* who are the new top holders, and did early insiders distribute? (→ 7.9).
8. **$10M → $100M (crossing into the mainstream crypto audience):** usually needs a market-wide meme season, being the leader of a meta, or a strong external catalyst; CEX listing speculation begins; perps may be listed on some venues ⏳ (→ 7.10, 10.15).
9. **~$100M:** holders in the tens of thousands, multiple liquidity venues (DEX pools plus some CEXs), professional market participants and on-chain whales dominate flows. Percentage volatility drops somewhat but dollar sell pressure is large; tops often coincide with big listings or mainstream media coverage.
10. **Beyond $100M:** the next buyers are mainstream retail and large exchanges; very few memes cross into $1B+, and those that do were typically the leader of their era (→ 7.3, 13.17).

**Why it's good**
- It forces the key question at every stage: **who is the next buyer, and why would they come?** (→ 7.7).
- Stage awareness tells you which risks dominate: insider and rug risk early, liquidity and attention exhaustion later.
- It helps you size: smallest positions at the earliest stages, where failure rates are highest (→ 18.27).
- Milestones are psychologically important to the market (round numbers attract orders, headlines and screenshots), so knowing them helps you anticipate behaviour.

**Why it's bad / risks / limitations**
- Market cap is price × supply; on thin liquidity it overstates what the coin is "worth" and what anyone can sell for (→ 6.9, 18.29).
- Milestones are conventions; bot-driven holder counts, wash volume and boosted trending can make a token *look* like a later stage than it is (→ 9.8).
- Market regime shifts everything: in a hot season tokens race through milestones in hours; in a cold one even good tokens stall at $1–5M.
- Survivorship bias: describing what $100M coins looked like at $1M ignores the far larger number of $1M coins that looked the same and died.

**Expert notes**
- **Liquidity grows slower than market cap in a basic AMM pool.** In a constant-product pool (x·y=k, → 10.2) with no extra liquidity added, the quote-asset (SOL/ETH) side grows roughly with the *square root* of the price multiple. So a 100× in price grows that side only about 10×, and the liquidity-to-market-cap ratio falls about 10×. Tokens that keep healthy depth as they grow usually have extra liquidity added (by teams, market makers or CEX listings).
- **Each 10× step swaps the holder base.** Many of the holders who bought at $100k sell between $1M and $5M; the coin only survives if new holders absorb that supply. Watch for *turnover* (new holders replacing old), not just holder count.
- **Milestone magnetism:** round numbers ($1M, $10M, $100M) attract limit sells from early holders and "breakout" buys from momentum traders. Clean breaks with rising volume, followed by holding above the level, are more meaningful than first touches.
- **Dev and insider leverage shrinks with size:** a dev holding 5% at $100k controls $5k; at $50M the same 5% is $2.5M of sell pressure, so the *dollar* overhang grows even as percentage risk metrics look stable.
- **Volatility compresses in percentage terms but not in danger:** a 40% drop at $100M wipes out more money than a 90% drop at $100k, and leveraged perps can turn these into liquidation cascades (→ 10.15).
- **Typical death points:** right after migration (curve profit-taking), the first major pullback below $1M (no dip buyers), $5–20M (insider distribution plus KOL fatigue) and post-CEX-listing tops (→ 7.10).
- **Use relative caps:** compare with the current meta leader. A new token at $8M in a meta whose leader is $400M has different room than one whose leader is $15M (→ 18.5).
- **The bonding-curve stage numbers depend on the launchpad** and on the base asset's price; re-check current graduation thresholds before relying on them ⏳ (→ 4.5, 10.3).

**Worked example (hypothetical)**
- A token launches at roughly $5k market cap on a bonding curve. Within 20 minutes it reaches $40k with 120 holders; you see only two sniper wallets above 2% each.
- It graduates around ~$90k ⏳; migration brings a 35% pullback as curve buyers sell. Holders keep rising (380 → 600) during the dip, which you log as a positive sign.
- It reaches $1M on day 1 with 1,900 holders. Liquidity is roughly $120k, so you cap your size at an amount you could sell with modest slippage (→ 10.4).
- Day 3: it breaks $10M after a mid-size KOL wave and DexScreener trending; liquidity is about $700k and top holders now include several whale wallets with no shared funding.
- Week 2: it stalls at $35M; holder count flattens and early holders distribute. You have already sold most of your position across milestones ($1M, $5M, $15M, $30M), keeping a small moonbag.
- Reality check: you would need many such tickets to find one like this; the dozens of similar tokens you passed on or lost money on are the real base rate.

**Related:** → 7.7 Market-cap tiers · → 18.2 The maths of a 100× · → 18.29 Liquidity reality · → 6.9 Liquidity analysis · → 10.2 AMM math · → 4.6 Graduation/migration · → 7.10 CEX listings

---

## 18.23 — Second-wave & dip entries on proven runners

**Level:** 🟠 Advanced

**What it is**
- Entering a token **after** it has already made a large first run, corrected, and shown signs it may run again; the advanced version of dip buying and second-leg plays (→ 8.11).
- A **proven runner** is a token that has already demonstrated real demand: for example a large multiple from launch, thousands of holders, meaningful liquidity and attention beyond its first cohort. "Proven" means proven interest, not proven future returns.
- The thesis is that the first run often ends with insider, sniper and KOL distribution; after that, supply can be **more evenly spread** and the token can re-rate on a new catalyst or a continuing meta.
- The trade-off: you give up the earliest, largest multiples in exchange for more information, deeper liquidity and a lower chance of an outright rug.

**What it's used for**
- Participating in winners you missed without chasing the top of the first leg.
- Using the first run as *evidence* (that the meme spreads and a community exists) rather than guessing on unproven launches.
- Building a lower-variance part of a meme portfolio alongside small, high-variance early bets (→ 18.27).

**How to use it**
1. **Build a "proven runners" list:** tokens that ran at least 10× and reached a level where liquidity can handle your size, with an active community. Note their all-time high (ATH), the date and the catalyst.
2. **Classify the drawdown.** Shallow (−30 to −50%) pullbacks during strong metas behave differently from deep (−70 to −90%) collapses; the deeper the drop, the more evidence of a base you need.
3. **Check who sold.** Using holder lists, GMGN labels and Bubblemaps (→ 6.6, 6.7), confirm that dev, bundle and sniper supply has largely exited ("insiders out"). If insiders still hold large cheap bags, the dump may not be over.
4. **Check who is holding.** Holder count stable or rising during the drawdown is a key positive; falling holders plus falling price is a dying coin.
5. **Look for a base:** price holding a range for days, selling volume drying up, and then volume expanding on up-moves rather than down-moves.
6. **Identify the catalyst for leg two:** meta revival, a CEX listing, a viral moment, a major community event, or simply market-wide meme strength. "It's down a lot" is not a catalyst (→ 8.11).
7. **Map trapped supply:** price zones where many holders bought (often near the ATH and the breakdown level) will see break-even selling. Use them as take-profit zones, not as targets to hold through blindly.
8. **Choose an entry style:** *range buy* (scaled entries inside the base, invalidation below it), *reclaim buy* (after price reclaims a broken level and holds), or *breakout buy* (on a clean break of the range high with volume).
9. **Set invalidation before buying:** a daily close below the base low, a break below a key level, or a clear insider-selling signal.
10. **Size by distance to invalidation**, not by conviction: wider stops mean smaller positions (→ 8.2, 8.7).

**Why it's good**
- More information: the meme, community and liquidity have been tested by a real cycle of hype and fear.
- Lower rug risk than unproven launches, because insiders who wanted to extract quickly usually did so in the first leg.
- Better liquidity often allows larger, cleaner entries and exits than micro-caps.
- Strong memes do sometimes produce second (and third) legs that exceed the first, especially when they are the leader of their meta (→ 7.14, 13.9 Fartcoin's recovery is an example of a meme coming back after a heavy drawdown ⏳).

**Why it's bad / risks / limitations**
- **Most first runs are the only run.** The majority of tokens that drop 70% go on to drop 95%+ (→ 7.13); "dip" is a label applied in hindsight.
- **Dead-cat bounces** look exactly like the start of a second wave for hours or days.
- **Slow rugs:** a dev or insider group may keep distributing into every bounce, capping each rally (→ 9.3, 17.20).
- **Narrative decay:** news-driven memes lose attention within days; a second wave needs a new reason to care (→ 13.15).
- **Anchoring:** buying "because it was $50M last week" ignores that the market has repriced the coin; past ATH is not fair value.
- Averaging down repeatedly turns a planned trade into an unplanned bag (→ 14.6).

**Expert notes**
- **Holder count is the best single base signal.** Price can be painted with small volume; thousands of distinct holders staying (or growing) through a −70% drawdown is harder to fake.
- **Time matters as much as depth:** bases that form over a week or more after a crash tend to be more reliable than V-shaped bounces within hours, which are usually traders flipping the bounce.
- **Track cost basis bands:** some terminals show the average cost of current holders or of top holders ⏳. When most remaining holders are underwater, rallies meet break-even selling; when most bought low (after a long base), they meet less resistance.
- **Leaders get second waves; followers rarely do.** In a returning meta, the original leader typically recovers first and furthest; its "beta" copies often fail to reclaim even half their highs (→ 8.13).
- **Watch the post-CEX-listing pattern:** listings often mark first-leg tops, but the improved liquidity and new audience can support a later base and second leg (→ 7.10).
- **Anchored VWAP** (volume-weighted average price) from launch or from the ATH is a common reference for where the "average" holder is; reclaims of that line are widely watched, though not magic.
- **Second waves in memes are often faster than the first:** the community and attention infrastructure already exist, so when buying returns it can retrace to the prior high quickly. Have exits planned in advance.
- **Distinguish redistribution from distribution:** in redistribution, early whales sell to many new small holders (holder count up, concentration down); in distribution, a few insiders sell into a shrinking crowd (holder count flat/down). Only the former tends to support a second leg.

**Worked example (hypothetical)**
- A dog-in-a-costume token ran from $300k to $48M in nine days, then fell to $11M (−77%) over the next two weeks.
- Bubblemaps and GMGN show the bundle cluster (originally 14%) is now under 1%, and the dev wallet is empty. Holders went from 18,000 at the top to 19,400 at the low.
- For eight days price ranges between $10M and $14M; volume falls 60% then starts expanding on green days. A large meme-themed event in the meta's niche is a week away.
- You buy in three pieces at $12M, $11.2M and $10.6M, with invalidation on a daily close below $9.5M (about −15% from average entry). Position size is set so that invalidation costs 1% of bankroll.
- The token reclaims $14M with volume, runs to $31M, stalls just below the old $35–40M breakdown zone. You sell 40% at $22M, 40% at $30M, and keep 20%.
- Counter-scenario: in the more common case, the base breaks below $9.5M on rising sell volume, you exit at −15%, and the token later trades at $2M. The stop is what makes the strategy survivable.

**Related:** → 8.11 Dip buying & second-leg plays · → 8.4 Entry strategies · → 7.13 Why most meme coins die · → 7.14 What separates long-lasting meme coins · → 6.11 Chart reading · → 18.28 Exit planning · → 14.6 Sunk-cost

---

## 18.24 — CTO revivals: dead coins that come back

**Level:** 🟠 Advanced

**What it is**
- A **CTO (community takeover)** revival is when a token that was abandoned or dumped by its original dev, and that crashed to a fraction of its peak, is picked up by a new group of holders who rebuild its socials, branding and momentum (→ 4.14 basics, 11.8 how CTOs are run).
- "Dead" here means: volume near zero, price down 80–99% from peak, dev gone, official channels silent, holders drifting away. The contract and liquidity pool usually still exist, so the token can trade again if attention returns.
- The trading idea is that a strong meme with a *bad dev* can be worth more once the dev's supply overhang is gone and committed holders take over.
- Many "CTOs" are not revivals at all but insiders relabelling a second extraction; distinguishing the two is the whole skill (→ 17.21 CTO traps).

**What it's used for**
- Finding asymmetric opportunities at very low market caps in tokens whose meme has already proven some appeal.
- Re-entering memes you liked but whose launch was ruined by a dev dump, bundles or bad timing.
- Spotting "necro" plays: old memes from previous cycles that become relevant again because of a new catalyst or meta (→ 18.16).

**How to use it (judging a revival)**
1. **Confirm why it died.** Dev dump, bundle extraction, failed migration, bad timing, or simply no demand? A meme that died because of a bad dev is a candidate; one that died because nobody cared is usually not.
2. **Confirm the dev overhang is gone.** Check the deployer and linked wallets (→ 6.8): ideally they hold nothing and have no route to re-enter cheaply.
3. **Map who holds now.** After a crash, supply often concentrates into a few wallets that bought the bottom. Are they the CTO leaders, and did they *buy* (not receive) their supply? Heavy cheap accumulation by the people organising the CTO is a conflict of interest (→ 17.21).
4. **Check the CTO's public footprint:** new X account or community, Telegram, website, a DexScreener profile update through its community-takeover process ⏳ (→ 11.10), and original art and memes rather than recycled shill templates.
5. **Check transparency:** any community wallet should be a multisig with public signers; requests for donations to a personal wallet "for listings" or "for marketing" are a red flag (→ 4.14).
6. **Measure real revival signals:** holder count rising from the low, volume returning from many small wallets, new buyers who are not linked to the organisers (→ 6.7), and organic mentions outside the CTO's own channels.
7. **Check for rival CTOs.** Multiple groups claiming the same token split the community and often signal opportunistic extraction.
8. **Enter small and early in the revival**, with invalidation if holder growth stalls or if the organisers start selling. Treat it as a lottery-ticket position (→ 18.27).
9. **Watch the organisers' wallets after entry.** CTO leaders quietly selling into the first revival pump is the most common failure.

**Why it's good**
- **Removed overhang:** once the dev and bundlers have sold, the biggest source of sell pressure in early memes is gone.
- **Proven meme, discounted price:** the meme already attracted buyers once; entering near the post-crash low can offer large upside relative to the remaining downside in dollar terms.
- **Committed holders:** people who hold through a −95% collapse and then volunteer time to rebuild are, on average, stronger hands than launch-day flippers.
- Some memes that became well known did so after a CTO, which is why "the meme matters more than the dev" is a recurring theme in meme culture (→ 4.14).

**Why it's bad / risks / limitations**
- **Most CTOs fail.** Enthusiasm from a small group rarely brings back mass attention; many revivals produce one bounce and then fade back to zero.
- **"CTO" is a common scam label:** insiders who accumulated cheaply announce a "community takeover", raise donations and sell into the new buyers (→ 9.3, 17.21).
- **No accountability:** CTO leaders are usually anonymous, uncontracted and free to leave at any time.
- **Thin liquidity:** dead tokens often have small pools, so a modest sell can crash price again and your own exit may be costly (→ 18.29).
- **Contract risks remain:** a CTO cannot change the contract, so any original mint/freeze authority, tax or ownership risks still apply (→ 4.11, 9.13).
- **Legal/ethical grey areas** can arise if a CTO uses the original creator's IP, a real person's likeness or misleading claims of being "official" (→ 11.13).

**Expert notes**
- **The best CTO signal is unpaid labour:** a steady stream of original memes, videos and lore from many different contributors is hard to fake and is what actually rebuilds attention.
- **Who bought the bottom matters most.** A healthy revival shows the bottom bought by *many* wallets; an unhealthy one shows a few linked wallets accumulating, followed by a loud CTO announcement.
- **Timing the revival:** the first CTO pump often retraces heavily as dead-bag holders sell to break even; the second base after that first pump can be a more informative entry than the first announcement.
- **Necro plays need a catalyst:** old memes revived purely by nostalgia tend to bounce briefly; those tied to a new external event (a viral repost, a celebrity reference, a meta that fits) have better odds (→ 18.16).
- **DexScreener CTO approval is not a safety check:** it confirms that someone met the listing-update process ⏳, not that the group is honest or that the token is safe.
- **Look at the old holder base:** if thousands of original holders still hold dust and are re-engaging (posting, buying more), the community is real; if the holder list is mostly abandoned wallets, the revival has to build demand from scratch.
- **Avoid organisers' tokens-for-work deals:** CTOs that pay contributors in large token transfers create many small sellers-in-waiting.
- **Size for zero.** Even well-run CTOs often fail because attention never returns; position size should assume a total loss is the base case.

**Worked example (hypothetical)**
- A hamster meme token launched three months ago peaked at $6M, then the dev sold his 8% and a bundle cluster dumped 20%. It fell to $90k and volume dried up.
- Two weeks later, a new X community appears with daily original art. Checks show: deployer and bundle wallets are empty; the top 10 holders own 22% combined, spread across wallets with unrelated funding histories; the organisers' wallets bought (not received) about 3% in total at $80–120k.
- A multisig community wallet with five public signers is created; there are no donation requests to personal wallets. A DexScreener profile update goes through ⏳.
- Holder count rises from 1,100 to 1,600 in ten days. You buy a small "lottery" position at $160k with invalidation if holder growth stalls for a week.
- The first CTO pump reaches $900k and retraces to $350k as old holders sell; the community keeps posting and holders keep rising. You hold, then add a little on the second base.
- A viral repost by a large mainstream account later takes it to $4M; you scale out. In the more common outcome, it would have drifted back below $100k and your small position would have gone to near zero, which is why it was sized that way.

**Related:** → 4.14 Community takeovers · → 11.8 Running a CTO · → 17.21 CTO traps & fake community takeovers · → 6.8 Dev wallet history · → 9.3 Soft & slow rugs · → 11.10 DexScreener profiles · → 18.27 Sizing a gem portfolio

---

## Part summary — key takeaways

- Every edge in this part **decays as it becomes popular** and can be **faked by people who want followers**; treat all of them as odds improvers, not methods that reliably find 100× coins.
- Use smart-money tracking as a **lead generator plus sell-side alarm**, not as automatic buy signals; convergence of *independent* wallets matters more than any single wallet (→ 18.17).
- Build your own small, vetted watchlist from early buyers of past winners, and re-vet it regularly; public "top smart wallet" lists are the most crowded and most baited (→ 18.18).
- The key test for any wallet's record: **"could I have got this trade?"** Creation-slot buys, pre-catalyst entries and transferred allocations do not count as skill.
- Know the fake-wallet families: insider, bundle, cherry-picked, screenshot, wash, cost-basis artefact, unrealised-PnL inflation, uncopyable bots and **bait wallets**.
- A KOL call is a sequence, and **later tiers are structurally exit liquidity for earlier ones**; never treat a post as an entry (→ 18.19).
- Score KOLs by **what happens to followers** 1h/24h/7d after calls, not by the KOL's own PnL; undisclosed paid promotion can be illegal in the UK (s21 FSMA, → 12.11).
- Cross-platform edge comes from **meme first, coin second**: notice cultural momentum on TikTok, Reddit, /biz/ or non-English communities, then check for a credible token (→ 18.20).
- When TikTok and Reddit *crypto* creators push a coin, assume you are seeing the late wave.
- Chain and launchpad rotations are **people moving bankrolls**; follow graduations, volume and your vetted wallets, prepare tooling in advance, and leave on objective signals (→ 18.21).
- Each market-cap milestone swaps the holder base and changes which risks dominate; always ask **who the next buyer is** (→ 18.22).
- In a basic AMM pool, **liquidity grows roughly with the square root of price**, so depth relative to market cap thins as a coin runs unless liquidity is added.
- Second-wave entries trade the biggest multiples for **more information and lower rug risk**, but most first runs are the only run; demand insiders-out, stable/rising holders, a base and a catalyst (→ 18.23).
- CTO revivals can work when a strong meme loses a bad dev, but **"CTO" is also a common relabel for a second extraction**; check who bought the bottom and how organisers behave (→ 18.24).
- Size advanced-edge trades for the possibility of total loss, journal every signal you act on or skip, and let the data, not anecdotes, tell you which edges actually work for you (→ 18.27, 18.30).
- UK reader note: several platforms geoblock UK users (pump.fun since December 2024, → 13.16); bypassing restrictions may breach terms and remove recourse. Not financial advice.

## Quick-reference card

| Topic | Do | Don't | Fast red flag |
|---|---|---|---|
| 18.17 Smart money | Use as leads; require convergence of independent wallets; respect sell alerts | Copy blindly; chase when they're 3×+ up | "Independent" wallets share funding |
| 18.18 Watchlist | Source from early buyers of winners; check realised PnL, entry timing, funding; re-vet quarterly | Trust leaderboards or PnL screenshots | Wins bought in creation slot or received by transfer |
| 18.19 KOLs | Check KOL wallet before acting; score by follower outcomes; own coins *before* attention | Buy the post; pay for "earlier" call tiers | KOL bought low and is selling as you see the post |
| 18.20 Cross-platform | Meme first, coin second; count independent origins; log first-seen platform | Trust translated hype or bought views | Every mention traces to one group |
| 18.21 Rotation | Track graduations, volume, terminals, your wallets; prepare tooling; start small | Chase every new chain; bypass geoblocks | Launches rising while volume per token falls |
| 18.22 Milestones | Ask "who's the next buyer?"; match checks and size to the stage | Treat market cap as sellable value | Holder count flat while price climbs |
| 18.23 Second waves | Require insiders-out, stable holders, a base, a catalyst; set invalidation | Buy "because it was higher"; average down endlessly | Holders falling with price; insiders still loaded |
| 18.24 CTO revivals | Check dev overhang gone, who bought the bottom, multisig, organic content; size for zero | Donate to personal wallets; trust a CTO badge | Organisers accumulated cheaply, then announced CTO |

**Universal pre-entry checklist for advanced signals:**
- [ ] Is this signal independent, or could one actor have produced it?
- [ ] Where am I in the chain (insider → KOL → bots → public → late retail)?
- [ ] What did the signal's source pay, and how far is price from there?
- [ ] Does the token still pass my rejection filter (→ 18.8, 16.2)?
- [ ] Who is the next buyer at the next milestone?
- [ ] Is my size small enough that a total loss is acceptable?
- [ ] Is the trade logged with the signal source, so I can measure it later (→ 18.30)?
