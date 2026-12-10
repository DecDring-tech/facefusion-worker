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
