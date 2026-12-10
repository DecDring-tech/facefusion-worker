# 17 — Rug Avoidance Mastery · Part 1: 🟢🔵 Foundations

> Part 1 of the Rug Avoidance mastery track starts from absolute zero. It assumes you have never opened a safety checker or a block explorer.
> It covers what a rug is, why rugs keep happening, how a typical rug unfolds, and the four code-and-liquidity checks that stop most "hard" rugs: contract address, authorities, liquidity and honeypot tests.
> When you finish, you should be able to classify any rug risk, check a token's identity, read RugCheck / Token Sniffer / GoPlus / Honeypot.is output line by line, and confirm mint, freeze, ownership and LP status **yourself on-chain** instead of trusting a badge.
> This part goes deeper than 9.2–9.4, 6.5, 6.9 and 16.2, and refers back to them rather than repeating them. Parts 2–4 cover holder forensics, advanced patterns and expert systems.
> **Defensive only, and not financial advice.** Items marked ⏳ are time-sensitive (tools, fees and platform mechanics change), so check them against current sources.

**Contents**
- 17.1 What a rug actually is — the full map of rug types
- 17.2 Why rugs happen: scammer incentives & economics
- 17.3 Anatomy of a rug: the timeline from deploy to exit
- 17.4 The first habit: verify the contract address every time
- 17.5 Reading safety-checker reports line by line (RugCheck, Token Sniffer, GoPlus, Honeypot.is)
- 17.6 Mint authority, freeze authority & ownership — verifying it yourself
- 17.7 Liquidity: burned vs locked vs unlocked — verifying on-chain
- 17.8 Honeypot detection: test sells & tax simulation
- Part summary · Quick-reference card

---

## 17.1 — What a rug actually is — the full map of rug types

**Level:** 🟢 Zero

**What it is**
- A **rug pull** ("rug") is any setup where insiders take buyers' money through an advantage the buyers didn't know about or couldn't defend against. The name comes from "pulling the rug out from under" someone.
- A rug is defined by its **outcome and its unfair lever**, not by one particular trick. The same result can come from code, from liquidity, from concentrated supply or from social deception.
- Most rugs can be sorted along two axes: **mechanism** (what lever is used) and **speed** (instant, over hours, or over weeks).
- **Family 1 — Code rugs.** The token contract itself holds the trap: *mint-and-dump* (print new supply and sell it), *freeze rug* (Solana freeze authority locks holders out), *honeypot* (buy works, sell doesn't), *tax rug* (sell tax raised to 50–100% after launch), *proxy swap* (an upgradeable EVM contract is replaced with a malicious version), and *Token-2022 clawback* (a permanent delegate moves tokens out of your wallet).
- **Family 2 — Liquidity rugs.** The pool is the target: a *classic LP pull* (dev withdraws the pool), a *partial pull* (only the unlocked share is withdrawn), a *lock-expiry pull* (LP "locked" for days, pulled the moment it unlocks), and *structured liquidity tricks*, where the liquidity is set up so insiders can take buyers' SOL/USDC out of the pool as the price rises (LIBRA is the well-documented case; → 13.11).
- **Family 3 — Supply/market rugs.** The code and pool are fine, but insiders hold enough tokens to drain the pool by selling: *dev dump*, *bundle dump* (supply bought in the first block by linked wallets), *sniper/insider dump*, *KOL dump* (promoters sell into their own followers) and the *slow rug* (steady selling over weeks).
- **Family 4 — Social/process rugs.** The money is taken outside the token mechanics: *presale rug* (raise funds, then vanish or launch with the team dumping), *fake migration/"V2"* (holders are told to swap or send old tokens to a new contract or site), *fake airdrop or "claim" site* (really a wallet drainer; → 2.10), and *fake CTO* (the same insiders relaunch the "community" version to extract a second time).
- **Family 5 — Abandonment.** The dev simply stops. Sometimes it is planned (they already sold), sometimes it is honest (the meme died). From your wallet's point of view the result can look the same, but the warning signs and the moral picture differ.
- **Hard rug** = sudden and built into the setup (LP pull, mint, freeze). **Soft rug** = insiders sell holdings and leave, with no code trick. **Slow rug** = a soft rug stretched over weeks with ongoing "updates" (→ 9.2, 9.3).
- **What is *not* a rug:** the price falling because attention moved on; an unconnected whale taking profit; a dev selling a small, disclosed amount in proportion. Calling everything a rug makes the word useless and hides the real fingerprints.

**What it's used for**
- **Choosing the right defence.** Each family has its own check: code rugs → contract checks (17.5, 17.6, 17.8); liquidity rugs → LP verification (17.7); supply rugs → holder forensics (17.9–17.13); social rugs → source verification (17.4, 17.15–17.16).
- **Reading warnings correctly.** When someone on X shouts "rug!", the map lets you ask *which* kind and whether it is even true.
- **Post-mortems.** Labelling each loss by family shows which of your checks failed or were skipped (→ 17.29).
- **Sizing.** A token where two or more families are still "open" deserves a smaller position, or none at all (→ 17.30).
- **Launchpad awareness.** Standardised launchpads close most of Families 1 and 2, so you know to spend your time on Families 3 and 4 instead.

**How to spot & avoid it**
1. For every token, ask the **five-door question**: could I lose everything through *code*, *liquidity*, *supply*, *social deception* or *abandonment*?
2. **Code door:** check mint, freeze, ownership, taxes and Token-2022 extensions (→ 17.5, 17.6). Any of these still open is an instant no for a meme coin.
3. **Liquidity door:** find who controls the pool's LP tokens or position (→ 17.7). An unlocked or soon-unlocking LP is an instant no.
4. **Honeypot door:** confirm that ordinary, unrelated wallets can sell and that sell tax is fixed and low (→ 17.8).
5. **Supply door:** check the top holders, dev share, bundles and snipers (→ 9.6, 9.7, Part 2). This door is never fully closed. You only estimate how wide it is.
6. **Social door:** get the contract address (CA) from a primary source and never from a DM or reply (→ 17.4). Never connect your wallet to "claim" or "migrate" sites.
7. Write down which doors are open in your journal before you buy (→ 16.5). If you can't name the doors, you haven't done the check.

**Why it's good**
- It turns a vague fear ("might be a scam") into a short, repeatable set of yes/no questions.
- Nearly every rug family leaves on-chain fingerprints, so most of the map can be checked for free with public tools.
- It stops you over-reacting. A dev selling 0.5% of supply is information, not automatically a rug.
- It tells you where launchpad standardisation actually protects you and where it doesn't.

**Why it's bad / risks / limitations**
- Real rugs are often **hybrids**: a bundled launch (Family 3) whose dev also kept freeze authority (Family 1) "just in case".
- Closing the code and liquidity doors only removes the *easy* rugs. On launchpads, most losses come through the supply door, which no single checker closes.
- The word "rug" is used loosely on crypto social media. Many "rug!" calls are just ordinary price drops, and some are deliberate FUD from people trying to buy cheaper.
- New mechanisms keep appearing, so the map needs updating (→ 17.31).
- "Not a rug" is a minimum standard, not a buy signal. Most coins that never rug still go to near zero (→ 7.13).

**Expert notes**
- Think in **levers**. Every rug needs a privileged lever: an authority, LP control, concentrated supply, private information, or trust. List who holds each lever and you have mapped the rug risk.
- **The extraction ceiling differs by family.** An LP pull takes the whole pool in one transaction. A supply dump can extract at most the quote asset in the pool plus whatever new buyers bring in while the dump happens. So insiders in a supply rug *need* fresh buyers, which is why supply rugs come with heavy promotion.
- On **bonding-curve launchpads** (pump.fun, LetsBonk, Four.meme ⏳), the SOL/BNB sits in the curve, not in a dev-controlled pool. Before graduation a rug can only show up as **selling into the curve**, so watch sell flow and holder concentration, not LP status.
- **Chain shapes the risk mix.** On EVM chains every token is custom code, so code rugs dominate manual launches. On Solana the standard SPL token program has no custom logic, so market rugs dominate. Token-2022 extensions reopen the code door on Solana (→ 17.19).
- **Multiple pools are multiple doors.** A token can have a burned main pool and a second, small pool with unlocked LP. Checkers often summarise only the biggest pool.
- **Abandonment can be economically rational.** Where creators earn fees from volume (→ 4.15), a dev may profit without ever "rugging" in the classic sense, and then stop caring once volume dies.
- Count **how many independent safeguards** must fail for you to lose 100%. A good setup has several (authorities revoked, LP burned, spread-out holders, an older organic community). A rug usually needs just one.
- Experienced traders treat a fully clean code/LP report as **neutral**. It just means the scammer, if there is one, has to use the market route.

**Worked example (hypothetical)**
- $FROGX is a Solana token deployed manually with a Raydium pool rather than through a launchpad. You find it trending at a $400k market cap.
- Code door: mint authority revoked, freeze authority revoked, standard SPL token program with no Token-2022 extensions. **Closed.**
- Liquidity door: the LP tokens were burned in the same block as the pool was created, and the explorer shows the LP supply destroyed. **Closed.**
- Supply door: eight wallets created within the same hour, each funded with 2 SOL from one source wallet, together hold 38% of supply. **Wide open.**
- Social door: the X account is three days old and was renamed from an earlier coin's account. **Half open.**
- RugCheck shows a mostly "Good" result because its headline checks focus on code and LP. That is correct as far as it goes, and misleading if read as "safe".
- Two days later the eight wallets sell over 20 minutes, the price drops about 85%, and the X account goes silent. This is a supply/market rug with a social component, which the five-door question would have flagged before entry.

**Related**
→ 9.1 How people lose money · → 9.2 Hard rugs · → 9.3 Soft & slow rugs · → 9.6 Bundles · → 17.9 Holder distribution red flags · → 17.20 Slow rugs · → 17.29 Post-mortems

---

## 17.2 — Why rugs happen: scammer incentives & economics

**Level:** 🟢 Zero → 🔵 Beginner

**What it is**
- Rugs are not random bad luck. They are a **business model**. Rugs keep happening because, for the people running them, expected revenue is far higher than expected cost and expected punishment.
- **Cost side:** creating a token on a launchpad costs very little, often just network fees plus an optional dev buy ⏳. Deploying a custom EVM token costs gas, which is cheap on Base or BNB Chain and more on Ethereum mainnet ⏳. The real costs are the initial buys, marketing, bots and paid promoters.
- **Revenue side:** selling insider supply, pulling or draining liquidity, keeping presale funds, creator/trading fees where the platform pays them ⏳, and sniping one's own launch through hidden wallets.
- **Portfolio logic:** serial deployers launch many tokens. Most die immediately, but a few catch attention and pay for all the failures, much like a venture portfolio turned against its buyers.
- **Low perceived punishment:** pseudonymous wallets, cross-border actors, many small victims each below the level where police usually act, and slow legal processes. Enforcement does happen, though. Regulators and prosecutors have brought cases against token promoters and executives (SafeMoon's executives were prosecuted in the US; → 13.13), and on-chain trails are permanent.
- **Information asymmetry:** insiders know the true supply distribution, the timing of promotions and the exit plan. Buyers see only the chart and the hype.
- **Demand that rewards risk:** buyers actively look for "early" tokens with tiny market caps, so they arrive at exactly the place where rug risk is highest. The "PvP" culture of meme trading also normalises extraction.
- **Commoditised tooling:** off-the-shelf bundling tools, volume bots, follower sellers and paid-call marketplaces exist. That lowers the skill needed to run a rug, and it is why the patterns repeat so consistently (→ 10.13). This section names them only so you can recognise their fingerprints.

**What it's used for**
- **Asking "is this worth rugging?"** If insiders could extract much more by dumping now than by keeping the token alive, assume they will eventually do it.
- **Spotting the rug trigger:** the moment when extractable value peaks, such as maximum liquidity, a big KOL post, graduation or a listing rumour.
- **Treating "too cheap to be a scam" as a myth.** Cheap launches make *more* scams viable, not fewer.
- **Understanding that you are the exit liquidity.** Every insider sale needs a buyer. When promotion is aimed at you, ask whose tokens you would be buying.

**How to spot & avoid it**
1. **Estimate the insider bag.** Add up the dev, bundle, sniper and linked-cluster share of supply (→ Part 2). Multiply by the current price to see what insiders are "sitting on".
2. **Compare it to the pool.** If that bag is worth far more than the liquidity, they cannot all exit at the current price. The *first* to sell wins, so expect a race to sell.
3. **Look for promotion spend.** Paid DexScreener profiles and boosts, trending purchases, KOL posts and raid bots all cost money ⏳. Someone expects to earn it back, so ask how.
4. **Check the deployer's history.** Many launches with short lives is the clearest sign of portfolio-style rugging (→ 6.8, 17.12).
5. **Ask what the dev earns by staying.** Fees, a disclosed vested allocation or a real product can align incentives. No visible reason to stay means a strong reason to leave.
6. **Watch for trigger events** (graduation, the first big KOL wave, the first spike in liquidity) and tighten stops or take profit around them (→ 16.4).

**Why it's good**
- Incentive thinking works even when you can't read code. It needs only a calculator and the holder list.
- It explains *why* "safe" signals get faked: if a badge (renounced, LP burned, audited) raises buyer trust, scammers have a reason to fake or game it.
- It changes your question from "is this dev nice?" to "what do the numbers reward this dev for doing?", which is much harder to manipulate.

**Why it's bad / risks / limitations**
- You rarely know the full insider bag. Hidden wallets, CEX-funded wallets and later transfers can hide much of it.
- Honest devs face the same incentives. A legitimate creator holding 5% after a 50x has a real temptation to sell, and incentive maths can't read intentions.
- Some actors are not purely profit-driven (trolls, people testing tools, hacked accounts), so their behaviour is harder to model.
- Creator-fee models cut both ways. They reward keeping volume alive, which can mean genuine community-building or artificial volume (→ 6.10).

**Expert notes**
- **Rug trigger condition:** extractable value now > (expected future extraction × probability the token survives) − expected legal and reputational cost. Insiders don't calculate this formally, but their behaviour follows it. Most rugs happen at **local liquidity peaks**.
- **Prisoner's dilemma among insiders.** When supply is split across several insiders (dev, bundle buyers, paid KOLs, early snipers), each knows the others can sell first, so the "coordinated" exit often turns into a disorderly rush. That is why some dumps arrive suddenly, in a cluster of sells within seconds.
- **Reputation capital matters.** A dev with an established public identity and a multi-year history has more to lose than a 3-day-old account. Reputation is a real, if imperfect, cost of rugging.
- **Fixed cost per launch vs. variable promotion cost.** Cheap launches mean most scam tokens get *no* promotion and die quietly. The dangerous ones are those where someone has spent money promoting them, because that spend needs to be recovered from buyers.
- **Laundering leaves fingerprints.** Proceeds usually move through swaps, bridges and CEX deposits. Analysts can often link a "new" deployer to old rugs through the same funding or cash-out paths, which is why deployer funding analysis is so powerful (→ 17.12).
- **The "bag-to-liquidity ratio"** is a useful mental number. When insiders hold, say, 10× the pool's quote value, any sale by them moves price hard, and they know the earliest seller gets the best price.
- **Market regime matters.** In euphoric markets, scammers can extract more through slow distribution. In cold markets, quick hard rugs and honeypots become relatively more common because there is less patient money to farm ⏳ (this is a pattern observed by traders, not a measured law).
- **UK angle:** fraud and misleading promotion are offences in the UK, and the FCA's financial promotions regime applies to cryptoasset promotions aimed at UK consumers ⏳ (→ 12). If you are rugged, report it (Action Fraud / Report Fraud ⏳; → 16.8), but expect recovery to be unlikely.

**Worked example (hypothetical, illustrative maths)**
- A serial deployer launches 40 launchpad tokens in a month. Each costs them roughly a few dollars in fees plus about $150 in coordinated "early buys" across their own wallets, which they recover in part when they sell.
- 35 tokens die within an hour. The deployer loses maybe $50–100 net on each after selling their buys into the few real buyers: about $3,000 in total losses.
- 4 tokens reach a $60–100k market cap. Their wallets hold about 25% of supply and sell into buyers for roughly $8–15k each: about $45,000.
- 1 token catches a narrative and reaches $1.5M. Insiders sell their remaining supply over an hour for about $120,000.
- Net: about $160,000 for a month of low-skill work, with risk spread thinly across thousands of buyers. The **economics favour the scammer**, which is why the same deployer will launch again next month.
- The defence follows from the maths. The deployer's wallet history (40 launches, almost all dead within an hour) is visible on-chain to anyone who checks (→ 17.12).

**Related**
→ 4.15 Creator fees · → 7.11 Celebrity tokens · → 9.5 Pump & dumps · → 10.13 Volume bots · → 12 Tax & legal · → 17.12 Dev wallet forensics · → 17.22 KOL dumps

---

## 17.3 — Anatomy of a rug: the timeline from deploy to exit

**Level:** 🔵 Beginner

**What it is**
- Most rugs follow a recognisable **sequence of phases**. Each phase leaves different evidence, so knowing the sequence tells you what to look for at the point where you meet a token.
- **Phase 0 — Preparation.** Wallets are funded (often fresh wallets funded through a CEX withdrawal or a chain of hops). Socials are set up or recycled, a narrative is copied from whatever is trending, and sometimes followers are bought.
- **Phase 1 — Deploy.** The token is created (launchpad or custom contract) with a name, ticker, image and metadata. On EVM this is also when hidden functions, taxes or proxies get built in.
- **Phase 2 — Seed & secure supply.** Liquidity is added (or the bonding curve opens), and insiders take supply cheaply, often in the same block through bundled buys from many wallets (→ 9.6, 10.7).
- **Phase 3 — Stage credibility.** "Safety" signals get displayed: renounce ownership, burn or lock LP (sometimes only partly, or for a short time), buy a paid DexScreener profile or boosts ⏳, post a fake "audit", start a website and Telegram.
- **Phase 4 — Promotion.** Paid KOL posts, call groups, raid bots, trending purchases and volume bots create the impression of a fast-growing community (→ 9.9, 17.22).
- **Phase 5 — Distribution.** Insiders spread supply across many wallets so the holder list looks decentralised, and they keep the chart rising with controlled buys while real buyers arrive.
- **Phase 6 — Exit.** The lever is pulled: LP withdrawn, tax flipped, freeze triggered, mint-and-dump, or (most commonly) coordinated selling of insider supply.
- **Phase 7 — Cleanup & recycle.** Socials are deleted or renamed, Telegram is locked, funds are consolidated and moved, and the same infrastructure is reused for the next token.

**What it's used for**
- **Locating yourself.** If you meet a token at Phase 4 with all the Phase 2 warning signs, you are probably the intended buyer.
- **Choosing the right check for the moment.** Phase 2 evidence (first-block buyers) never goes away, so you can always look it up later, even on a token that is weeks old.
- **Timing exits.** Phase 5→6 transitions often line up with promotion peaks, so heightened promotion is a reason to tighten risk, not to add.
- **Post-mortems.** Reconstructing the phases from on-chain data teaches you which signals you missed (→ 17.29).

**How to spot & avoid it**
1. **Find the creation transaction** (explorer, or the launchpad's page). Note the deploy time and the deployer wallet.
2. **Look at the first blocks after launch.** Many buys in the creation block or the next block or two, from wallets with similar funding, are a Phase 2 insider grab (→ 17.10).
3. **Check when "safety" actions happened.** Was the LP lock or renounce done *before* insiders bought, or after? Was the lock for 30 days or 3 years? (→ 17.6, 17.7)
4. **Date the socials.** Was the X account created this week, or renamed? Does the website domain look freshly registered? (→ 17.15, 17.16)
5. **Measure promotion vs. organic interest.** Many paid posts at once, identical wording across accounts and sudden trending with few real conversations point to Phase 4 being bought.
6. **Watch distribution.** Rising holder count while top-holder % barely falls can mean insiders splitting wallets rather than real buyers arriving (→ 17.9).
7. **Set exit triggers** for Phase 6 signals: dev/linked-wallet sells, LP changes, tax changes or socials going quiet (→ 17.27, 17.28).

**Why it's good**
- The timeline is consistent across chains and launchpads, so one mental model covers most rugs.
- Phase 2 and Phase 3 evidence is permanent on-chain and is hard for scammers to erase later.
- It shows that "safety" signals are often staged *props* on a timeline, not independent facts.

**Why it's bad / risks / limitations**
- Timelines can be compressed into minutes (fast launchpad rugs) or stretched over months (slow rugs). The phases still exist, but you may have no time to react.
- Some phases can be skipped or reordered. For example, an honest launch can be taken over by insiders later, or a "CTO" can restart the cycle (→ 17.21).
- Legitimate launches go through similar-looking phases (deploy, liquidity, marketing). What separates them is concentration, concealment and the exit, not the existence of marketing.
- Spotting a phase does not tell you its *timing*. Insiders can sit in Phase 5 for longer than you expect.

**Expert notes**
- **Speed tiers (rough, ⏳ patterns vary):** launchpad micro-rugs often play out in minutes to an hour. Custom EVM token rugs often run for hours to a few days. Slow rugs and "project" rugs run for weeks to months.
- **Phase 3 often comes *after* Phase 2** on purpose. Renouncing or burning LP after the insiders have their supply costs the scammer nothing, because the extraction will happen through selling (Family 3), not through the lever they just gave up.
- **The handover between phases is visible in token flows.** Large transfers from bundle wallets to many fresh wallets (wallet splitting) are a Phase 5 signature that holder-count charts hide.
- **Promotion timing:** paid posts often land shortly before insider selling starts, because the purpose of the post is to provide exit liquidity. A sell-off within minutes of a big post is a signal, not a coincidence.
- **Phase 7 leaves leads.** Consolidation wallets and cash-out routes are often reused. Labelling them in a tracker (Arkham, GMGN, your own notes) helps you spot the same operator's next launch (→ 17.12).
- **"Rug autopsy" order:** creation tx → first 3 blocks of buyers → funding sources of those buyers → LP actions → authority changes → largest sellers → where proceeds went. The same order works pre-buy as a fast forensic check.
- **A long-lived token can re-enter the cycle.** A dormant coin can be revived through new marketing, with old insiders or new buyers of their supply running Phases 4–6 again.

**Worked example (hypothetical timeline)**
- **Day 0, 13:58** — A wallet funded the previous day from a CEX withdrawal deploys $LAMBO on a launchpad.
- **13:58, same block** — 14 wallets buy, together about 31% of supply. Each was funded with between 1.4 and 1.6 SOL from two hop wallets.
- **14:10** — The X account (created three weeks earlier under another name) posts the CA, and a DexScreener paid profile appears soon after ⏳.
- **14:40** — Three mid-sized KOL accounts post near-identical "early gem" tweets. The token graduates at about 15:05.
- **15:05–15:30** — The 14 wallets send tokens to about 60 fresh wallets. The holder count jumps from 300 to 900, while the top-holder % barely changes.
- **15:42** — The 60 wallets start selling in small slices. The price falls 70% in 12 minutes, and the X account deletes its posts that evening.
- The Phase 2 bundle (14:00) and Phase 5 split (15:10) were both visible on-chain *before* the 15:42 exit. A buyer at 15:30 had all the information needed to stay out.

**Related**
→ 4.5 pump.fun & bonding curves · → 4.6 Graduation · → 9.6 Bundles · → 10.7 Bundle forensics · → 17.10 Bundle detection · → 17.24 Pre-rug chart patterns · → 17.27 Monitoring & alerts

---

## 17.4 — The first habit: verify the contract address every time

**Level:** 🟢 Zero

**What it is**
- A token's **ticker and name are not unique**. Anyone can create another "$PEPE" in seconds. The only real identity is the **contract address (CA)**, called the *mint address* on Solana.
- Within minutes of any token getting attention, **copycat tokens** with the same name, ticker and image appear. Some exist just to catch people searching by ticker.
- **Verifying the CA** means confirming, from a trustworthy primary source, that the address you're about to trade is the one the real project or community uses, and that you copied it correctly.
- Attack routes this habit defends against: fake CAs in X replies and Telegram, impersonation accounts, hacked official accounts posting a scam CA, search results on DEX sites, sponsored or phishing search links, address-poisoning lookalikes and clipboard-hijacking malware (→ 2.11, 2.12).
- It is the cheapest rug defence there is. It takes about 30 seconds, and it is also the one people skip most often in a hurry.

**What it's used for**
- Making sure every later check (RugCheck, holders, LP) is run on the **right token**. A perfect report on the wrong address is worthless.
- Avoiding **impersonation scams** around celebrity, news and trending tokens (→ 9.10).
- Avoiding **cross-chain confusion**: the same ticker on Solana, Base and BNB Chain will be different, unrelated tokens.
- Avoiding fake "V2", "migration" and "claim" tokens sent to you or promoted in community channels.

**How to use it**
1. **Find the primary source.** That is the official X account (pinned post or bio), the launchpad page the team links, or, for established coins, CoinGecko/CoinMarketCap listings ⏳. For community/CTO tokens, use the community's own pinned links.
2. **Confirm the source is the real account.** Check the handle spelling, account age, follower history and whether well-known accounts follow it. Lookalike handles (`_` vs `.`, the letter "l" vs the number "1") are common.
3. **Cross-check with at least one independent source**, such as DexScreener's token page (with linked socials), a reputable aggregator, or a trusted tracker. All sources should agree on the *full* address.
4. **Copy, don't type.** Paste the CA into the search bar of your tool, then compare the **whole string** with the source. At minimum compare the first 6 and last 6 characters, and ideally use a text-compare tool or search the page for the pasted string.
5. **Sanity-check the token page.** The real token usually has the oldest creation time, the most holders, the deepest liquidity and links back to the official socials. A copycat usually has a recent creation time and thin liquidity.
6. **Check the chain.** Make sure your wallet, the DEX and the explorer all show the same network.
7. **Save it.** Keep verified CAs in a personal watchlist or notes file so you don't need to search again.
8. **Never use a CA from a DM, a reply, a "support" agent or an unsolicited bot.** If someone sends you a CA, treat it as hostile until you've verified it from a primary source yourself.

**Why it's good**
- It is free, fast and works on every chain.
- It defeats a whole class of scams (copycat tokens and impersonation) that no contract checker would flag, because copycat contracts are often perfectly "clean".
- Building it as a reflex means you'll still do it when you're rushed or excited, which is exactly when scammers strike.

**Why it's bad / risks / limitations**
- **Official accounts get hacked.** Hacked celebrity and brand accounts posting scam token CAs is a recurring pattern on X. The "primary source" can itself be compromised, especially if the post is out of character or deleted soon after.
- **Search results lie.** DEX search, trending lists and aggregator rankings show tokens by activity, not legitimacy. A copycat with bought volume can rank above the real one for a while.
- **Being the "real" token doesn't make it safe.** The CA can be correct and the token can still be a rug (that's what 17.5–17.8 are for).
- Fast-moving news launches often have **no official source at all**. Several tokens compete to be "the" one, and the community picks a winner later. Verification there means "which one has the market", not "which one is official".

**Expert notes**
- **Vanity addresses can be ground.** On both Solana and EVM, generating an address whose first and last few characters match a target is cheap for 3–5 characters and gets harder with each extra one. Matching the first 4 + last 4 is **not** enough against a determined attacker, so compare far more of the string.
- **Launchpad suffixes are hints, not proof.** pump.fun mint addresses typically end in `pump` and LetsBonk ones in `bonk` ⏳. That tells you where a token was *probably* created, but anyone can grind a similar suffix, and many legitimate tokens don't have one.
- **Metadata is not identity.** On Solana, a token's name and image can be changed if the metadata is mutable. A wallet may display "USDC" or a famous logo for a worthless token. Trust the mint address, never the label.
- **Bridged and wrapped versions** (e.g. through Wormhole or other bridges) have different addresses on each chain. Only buy a bridged version if you understand which bridge issued it and that it has real liquidity.
- **Clipboard hijackers** swap a pasted address with the attacker's. If the pasted string doesn't match the source when you compare, assume malware and stop using that device for trading (→ 2.15).
- **Post-hack heuristics:** a celebrity account suddenly posting a CA with no lead-up, replies turned off, a post that is quickly deleted, or a token created minutes earlier are strong compromise signals. Wait for confirmation through a second channel.
- **CTO and "relaunch" tokens** create legitimate ambiguity. When a community relaunches, the old CA and the new CA are both "real". Check which one the active community points to and why (→ 17.21).
- **Telegram "CA bots" and "official links" in chats** are a common phishing route. Verify that the group itself is the one linked from the official X account, not a lookalike.

**Worked example (hypothetical)**
- A news story about a viral zoo animal breaks, and "$WOBBLE" starts trending on Solana. Searching the ticker on DexScreener shows **five** tokens named WOBBLE.
- Token A: created 6 hours ago, $1.8M market cap, 4,200 holders, links to an X account that the zoo's fan community follows.
- Tokens B–E: created within the last 40 minutes, between $8k and $60k market cap, under 150 holders each, and two of them show bought volume of many identical small trades.
- In the X replies under a popular post, a reply with 300 likes says "real CA here 👇", giving token D. Its address starts and ends with the same four characters as token A.
- You compare the full address in a text tool, see that D is a different string, and confirm A through the community's pinned post and DexScreener's linked socials. You save A's CA in your notes.
- Token D's chart goes to zero an hour later after its deployer sells. Its contract report was "clean", so only CA verification would have caught it.

**Related**
→ 2.11 Phishing & fake sites · → 2.12 Address poisoning · → 2.15 Device hygiene · → 9.10 Celebrity & impersonation scams · → 16.2 60-second rug check · → 17.15 Social due diligence · → 17.21 CTO traps

---

## 17.5 — Reading safety-checker reports line by line (RugCheck, Token Sniffer, GoPlus, Honeypot.is)

**Level:** 🔵 Beginner

**What it is**
- Safety checkers are free websites and APIs that read a token's contract and on-chain state and turn it into a list of flags and a score. 6.5 introduces them. This topic is about **reading every line** and knowing what each line does and doesn't prove.
- **RugCheck** (rugcheck.xyz, Solana ⏳): a risk score or level plus a list of named risks. Typical flags include mint authority enabled, freeze authority enabled, mutable metadata, low or unlocked LP, a single holder or the top 10 holding a large share, low liquidity, few LP providers, Token-2022 extensions, insider or creator-network warnings and creator history (exact wording and scoring change ⏳).
- **Token Sniffer** (EVM ⏳): a 0–100 score built from sections such as *swap analysis* (honeypot test, buy/sell fee), *contract analysis* (source verified, ownership renounced, no mint, no proxy, no hidden or modifiable fees), *holder analysis* (creator and other holders below a threshold), *liquidity analysis* (adequate liquidity, share locked or burned) and *similar contracts* (code matching known scams).
- **GoPlus** (multi-chain API and website ⏳): returns named fields rather than prose. Common EVM fields include `is_open_source`, `is_proxy`, `is_mintable`, `owner_address`, `can_take_back_ownership`, `hidden_owner`, `owner_change_balance`, `selfdestruct`, `external_call`, `buy_tax`, `sell_tax`, `cannot_sell_all`, `is_honeypot`, `transfer_pausable`, `is_blacklisted`, `is_whitelisted`, `slippage_modifiable`, `personal_slippage_modifiable`, `trading_cooldown`, `is_anti_whale`, `anti_whale_modifiable`, `lp_holders`, `creator_percent` and `holder_count`. Its Solana checks cover authorities and Token-2022 features ⏳.
- **Honeypot.is** (EVM: Ethereum, BNB Chain, Base and some others ⏳): actually *simulates* a buy and a sell and reports buy tax, sell tax, transfer tax, gas used and any max-transaction or max-wallet limits. Its *holder analysis* also simulates sells from a sample of real holders to see how many can actually sell.
- Many trading terminals (GMGN, Axiom, Photon, BullX ⏳) show a compressed version of these same checks. Learning to read the full reports helps you trust or doubt those mini-badges.

**What it's used for**
- A **first-pass rejection filter** that catches most code and liquidity rugs in under a minute.
- **Cross-checking.** Two tools disagreeing is itself a signal to dig deeper.
- **Knowing what to verify by hand** (17.6–17.8). Every red flag on a checker is a pointer to a specific on-chain fact you can confirm.
- **Re-checking an open position.** Taxes, ownership and LP status can change after you buy.

**How to use it**
1. **Paste the verified CA** (→ 17.4), not the ticker, into at least two tools suited to the chain: RugCheck + a terminal's checks on Solana; Honeypot.is + GoPlus or Token Sniffer on EVM.
2. **Ignore the headline score at first.** Read the flags top to bottom and write down every warning, unknown and danger.
3. **Authorities and ownership lines.** On Solana, mint and freeze must be disabled. On EVM, `owner_address` should be the zero address or a known timelock, and `can_take_back_ownership`, `hidden_owner` and `owner_change_balance` must all be false/0. Any "yes" is a no-buy (→ 17.6).
4. **Tax and honeypot lines.** `is_honeypot` false, `cannot_sell_all` false, sell tax low (most careful traders want 0–5% on a meme), and `slippage_modifiable` (owner can change taxes) false. A low tax that the owner *can change* is worth little (→ 17.8).
5. **Contract-shape lines.** `is_open_source` must be true (unverified code can hide anything). `is_proxy` true means the code can be swapped. `external_call` true means fee or transfer logic depends on another contract you haven't checked. Treat all three as serious flags on a meme coin.
6. **Control-list lines.** `is_blacklisted`, `is_whitelisted`, `transfer_pausable`, `trading_cooldown` and `anti_whale_modifiable` are tools for blocking sellers. A meme coin rarely has a legitimate reason for any of them after launch.
7. **Liquidity lines.** Read the LP-holder breakdown: the percentage burned, locked (where and until when) and held by wallets. "LP locked 100%" with no unlock date shown, or an unlock within days, is a fail (→ 17.7).
8. **Holder lines.** Exclude the pool, bonding curve, burn addresses and known lockers or exchanges from "top holder" readings, then look at the real largest wallets (→ 17.9).
9. **"Unknown" or "not available" lines** are not passes. Missing data often means an unusual contract or a new standard the tool can't parse, which is extra risk.
10. **Compare the tools.** If one tool shows a 25% sell tax and another shows 0%, assume the worse one until you've tested it (→ 17.8).
11. **Re-run later.** A pass at launch says nothing about tomorrow if any setting is still owner-changeable.

**Why it's good**
- It turns contract reading, which most people can't do, into a checklist anyone can follow.
- The field-level outputs (especially GoPlus) are precise and consistent, so you can build personal hard rules around them.
- Honeypot.is's holder simulation tests *real wallets*, which catches some whitelist/blacklist tricks that a single simulated buyer would miss.
- It is fast enough to run on every token, every time, which matters more than depth on the occasional one.

**Why it's bad / risks / limitations**
- **Scores mix unrelated things.** A high score can hide one fatal flag (an active freeze authority) behind many minor passes. Always read the flags.
- **Checkers mainly see code and LP**, so they say little about bundles, hidden insider wallets or coordinated promotion. Some now flag "insiders" or clusters, but coverage is partial ⏳.
- **Simulation can be evaded or outdated.** A contract can behave differently for simulated or whitelisted addresses, or change behaviour after a block number or a time (→ 17.8).
- **Mislabelled holders.** Tools sometimes count the pool, curve or a locker as a "holder", or miss that a "burn" address is actually controllable. Interpreting holder lines needs care.
- **New standards lag.** Token-2022 extensions, new launchpads, new chains and new pool types (DLMM, v4 hooks) may not be fully understood by every tool ⏳.
- **Copycat scanners exist.** Fake "checker" sites or Telegram bots can be phishing tools. Bookmark the real ones.

**Expert notes**
- Use checkers to **reject, never to approve**. One red flag is a no. All greens only mean "proceed to the next layer of checks".
- **Know each tool's blind spot.** RugCheck is strong on Solana authorities and LP but cannot judge intent. Token Sniffer's "similar contracts" check is valuable for spotting recycled scam code. GoPlus is the most granular for EVM permissions. Honeypot.is is the strongest *behavioural* test because it actually runs sells.
- **Watch the gas line on Honeypot.is.** A sell that uses far more gas than a normal ERC-20 transfer suggests heavy hidden logic in `_transfer`, such as loops over lists, external calls or obfuscated checks.
- **Holder-simulation ratio:** if Honeypot.is reports that some sampled holders *can't* sell or pay a much higher tax than others, you are looking at per-address treatment (blacklist or whitelist), even if the headline says "not a honeypot".
- **`owner_change_balance` and `selfdestruct` are rare but catastrophic.** The first means the owner can edit balances directly. The second can brick the token. Either is an absolute no.
- **`is_anti_whale` on its own** can be a legitimate launch protection. `anti_whale_modifiable` (the owner can set the limit to almost zero) turns it into a potential sell-block.
- **A clean RugCheck on a pre-graduation launchpad token** mainly confirms the launchpad's standard settings. It tells you almost nothing about who bought the curve, so go straight to holder and bundle checks.
- **Time-stamp your checks.** Screenshot or note the report and the time you ran it. If something changes later, the comparison is evidence for your exit decision and your post-mortem (→ 17.29).
- **API vs website.** Bots and terminals often call the GoPlus or RugCheck APIs and show a simplified badge. When the badge and the full report disagree, the full report is usually more current, but both can lag the chain by seconds or minutes ⏳.

**Worked example (hypothetical)**
- $TURBOFROG on Base. Honeypot.is shows: "Not a honeypot", buy tax 0%, sell tax 4%, sell gas about three times a plain transfer, and holder analysis 37 of 50 sampled holders can sell, 13 fail.
- GoPlus shows `is_open_source` 1, `is_proxy` 0, `owner_address` is a normal wallet (not renounced), `slippage_modifiable` 1, `is_blacklisted` 1 and `trading_cooldown` 0.
- Token Sniffer gives 70/100 because the code is verified, there is no mint and liquidity is adequate, but it flags "owner can modify fees" and "contract can blacklist addresses".
- Reading line by line: an owner who still holds the keys + modifiable fees + a blacklist + 26% of sampled holders unable to sell = a **selective honeypot already in progress**. The "Not a honeypot" headline and the 70 score are both misleading in isolation.
- Decision: reject. Three days later the sell tax is raised to 35%. Holders who bought on the strength of the score are stuck paying it or holding.

**Related**
→ 6.5 Safety checkers · → 9.4 Honeypots · → 9.13 Malicious contracts · → 10.8 Smart contract red flags · → 16.2 60-second rug check · → 17.18 EVM contract red flags · → 17.19 Token-2022 risks

---

## 17.6 — Mint authority, freeze authority & ownership — verifying it yourself

**Level:** 🔵 Beginner

**What it is**
- These are the **"god powers"** a token creator can keep. 4.11 explains the concepts. This topic shows how to **confirm them yourself on-chain** without trusting a badge.
- **Mint authority (Solana SPL):** an address allowed to create new tokens. If it is `null`/disabled, supply is fixed forever, because the token program itself enforces this.
- **Freeze authority (Solana SPL):** an address allowed to freeze any holder's token account so it can't transfer or sell. If it is `null`, no one can freeze you.
- **Token-2022 extension authorities (Solana):** extra powers such as a transfer-fee config authority, permanent delegate, transfer-hook program and default account state. Each can recreate rug mechanics (→ 17.19).
- **Metadata update authority (Solana, Metaplex):** the power to change name, symbol and image. It is usually low-risk for funds, but it can be used for impersonation or bait-and-switch.
- **Ownership (EVM):** in contracts using the common `Ownable` pattern, `owner()` controls `onlyOwner` functions such as minting, taxes and blacklists. "Renounced" means ownership was transferred to the zero address, but other roles can survive (→ 9.4, 10.8).
- **Upgradeability (EVM):** a proxy contract forwards calls to an implementation contract that an admin can replace, so whoever controls the upgrade effectively controls everything.

**What it's used for**
- **Closing the code door (17.1)** with first-hand evidence rather than a third-party summary.
- **Catching checker errors and edge cases**, such as Token-2022 authorities a tool didn't list, or a second admin role on EVM.
- **Seeing *when* powers were given up.** A renounce done *after* insiders loaded up means something different from one done at deployment.

**How to use it**
1. **Solana, explorer route:** open the mint address on Solscan or Solana Explorer ⏳. On the token page, find the *Mint Authority* and *Freeze Authority* fields, which should read as none or disabled. Also check which **program** owns the mint: the classic Token Program, or Token-2022 (Token Extensions).
2. **Solana, if it's Token-2022:** the explorer lists active extensions. Look for permanent delegate, transfer hook, transfer fee, default account state (frozen) and confidential transfer. Each extension's authority should be `null` or explicitly harmless.
3. **Solana, metadata:** check the Metaplex metadata's *update authority* and *is mutable* flag. Mutable metadata on an established token is common and lower risk. On a brand-new token it adds bait-and-switch risk.
4. **Solana, raw check (optional):** call the RPC method `getAccountInfo` on the mint with `jsonParsed` encoding (or run `spl-token display <MINT>` with the Solana CLI). The parsed mint shows `mintAuthority` and `freezeAuthority`, which should both be `null`, plus `supply` and `decimals`.
5. **Solana, history:** in the mint's transaction history, look for `SetAuthority` instructions (when authorities were revoked) and any `MintTo` after launch (new supply created). For a meme coin, any later `MintTo` is a major red flag.
6. **EVM, verified source:** on Etherscan/Basescan/BscScan, open the token's *Contract* tab. A verified source (green tick) is required. If it isn't verified, stop.
7. **EVM, owner:** under *Read Contract*, call `owner()`. The zero address (`0x000…000`) means renounced. Then check the *Events* tab or the explorer's transaction list for the `OwnershipTransferred` event that did it, and note when it happened.
8. **EVM, other roles:** search the source for `onlyRole`, `AccessControl`, `operator`, `admin`, `_isExcluded`, `authorized` or custom modifiers. A renounced owner means little if `onlyOperator` functions can still change fees or blacklists.
9. **EVM, proxy check:** if the explorer shows *Read as Proxy* / *Write as Proxy*, the token is upgradeable. Find the implementation and admin (EIP-1967 storage slots, which explorers display) and see who can upgrade. Upgradeable by a single wallet = no-buy for a meme.
10. **EVM, the Write Contract list:** without connecting a wallet, scan the *Write Contract* function names. It is a quick map of the powers that exist: `mint`, `setFee`, `setTax`, `blacklist`, `setMaxTx`, `pause`, `setRouter`, `excludeFromFee` and so on. Then check who can call each one.
11. **Never connect your wallet** to read contract data. Reading needs no signature. A site asking you to connect or sign "to verify" is a red flag (→ 2.10).

**Why it's good**
- On Solana, a `null` mint or freeze authority is a **protocol-level guarantee**. The token program will refuse any attempt to mint or freeze, whatever the dev says or does.
- Doing it yourself removes reliance on any single checker's parsing, and it teaches you what the checkers are actually reading.
- The history view adds a time dimension (when powers were given up, and whether supply ever changed) that summary badges don't show.
- It takes 1–3 minutes once you know where to click.

**Why it's bad / risks / limitations**
- **EVM "renounced" is only as strong as the code.** Ownership can be cosmetic if other roles, hidden owner variables, external fee contracts or proxies keep control. Reading Solidity well enough to be sure takes practice (→ 10.8, 17.18).
- **Verified source can still mislead.** Code can be verified yet obfuscated with confusing names, or rely on an external contract that is *not* verified.
- **Token-2022 adds complexity.** Some explorers and wallets display extensions inconsistently ⏳, and a harmless-looking extension can matter in combination with others.
- **Revoked authorities don't stop market rugs.** A token with perfect authorities can still be dumped by insiders (→ 17.1).
- Explorer UIs and field names change over time ⏳, so learn the concept rather than the button position.

**Expert notes**
- **Solana is asymmetric in your favour here.** Once mint or freeze authority is set to `null`, it cannot be restored. On EVM, "renounce" semantics depend entirely on the contract's code. Some contracts include functions to reclaim ownership (GoPlus `can_take_back_ownership`).
- **Launchpad defaults:** pump.fun-style launchpads create standard SPL tokens with mint and freeze already disabled ⏳. Verifying is still worth doing because copycat "launchpad-looking" tokens can be deployed elsewhere with authorities intact.
- **Freeze authority is not always malicious elsewhere.** Regulated stablecoins such as USDC keep it for compliance. For a meme coin there is no legitimate reason, so treat it as a hard no.
- **Watch for authority *transfers* rather than revocations.** A `SetAuthority` that moves mint authority to a new wallet (rather than to `null`) can be dressed up as "revoked" in social posts. Check that the new value is actually `null`.
- **Multisig or program-owned authorities** (e.g. a Squads multisig) are better than a single key for real projects. They're still not "revoked", though, and on a meme coin they mean someone can still act.
- **EVM `Ownable2Step` contracts** have a `pendingOwner`. Check that ownership isn't pending transfer to a new address right after a "renounce" announcement.
- **Supply forensics:** compare `supply` now with the supply at creation. Any increase means minting happened. Any decrease without a public burn event deserves a look (some Token-2022 setups allow burning from holders through a permanent delegate).
- **Metadata bait-and-switch:** a token can launch with a neutral name and later update its name and image to impersonate a trending coin, or the reverse after a rug. Checking `is mutable` + update authority helps explain how this works.
- **"Timelocked ownership"** on EVM (owner = a timelock contract) gives holders warning before changes. Check the delay length. A 0–1 hour timelock offers little real protection for a meme coin.

**Worked example (hypothetical)**
- A Solana token, $GLIMMER, is promoted as "fully renounced". RugCheck's summary looks mostly green.
- On Solscan you see that the mint is owned by the **Token-2022** program, not the classic Token Program. Mint authority: none. Freeze authority: none.
- The extensions list shows a **permanent delegate** set to a normal wallet, which belongs to the deployer's funding source.
- An RPC `getAccountInfo` call confirms it. The parsed data shows `mintAuthority: null` and `freezeAuthority: null`, but the extension data includes a permanent delegate address that is not null.
- Meaning: the delegate can transfer or burn tokens out of *any* holder's account at any time. "Renounced" was technically true for mint and freeze, and irrelevant to the real danger.
- Decision: hard no. If you'd verified only the two classic authorities, you would have missed it. This is why step 2 exists.

**Related**
→ 4.1 Token standards · → 4.11 Mint/freeze & renouncing · → 9.13 Malicious contracts · → 10.1 Reading raw transactions · → 10.8 Smart contract red flags · → 17.18 EVM red flags · → 17.19 Token-2022 risks · → 17.25 Fake renounces

---

## 17.7 — Liquidity: burned vs locked vs unlocked — verifying on-chain

**Level:** 🔵 Beginner

**What it is**
- A DEX pool's liquidity belongs to whoever holds the **LP tokens** (or, in concentrated-liquidity pools, the **LP position**). The holder can withdraw their share of the pool at any time unless the LP is burned or locked. 4.10 and 6.9 cover the basics. This topic is about checking it yourself.
- **Unlocked:** LP tokens or positions sit in a normal wallet (often the deployer). They can be withdrawn in one transaction = **hard-rug risk** (→ 9.2).
- **Locked:** LP tokens are deposited in a time-lock contract (EVM: UNCX, Team Finance, PinkLock; Solana: Streamflow and Raydium's "Burn & Earn" ⏳) until an unlock date. They are safe only until that date, and only if the locker is genuine and has no early-release route.
- **Burned:** LP tokens are destroyed or sent to an address nobody controls, such as the EVM dead address (`0x000…dEaD`) or zero address, or Solana's incinerator address (begins `1nc1nerator…`), or burned through the token program so the LP supply drops. The liquidity is stuck in the pool forever.
- **Platform-controlled:** launchpad graduations (pump.fun → PumpSwap, LetsBonk → Raydium, Four.meme → PancakeSwap, etc. ⏳) create pools whose LP is handled by the platform (historically burned or locked) rather than the dev. Verify per platform ⏳.
- **Bonding curve (pre-graduation):** there is no LP yet. The SOL/BNB sits in the curve program's account and can't be "pulled" by the dev. Risk shows up as selling into the curve instead.
- **Concentrated liquidity / DLMM** (Uniswap v3/v4, Raydium CLMM, Meteora DLMM ⏳): liquidity is held as positions (often NFTs on EVM) with price ranges. Whoever owns the position can remove it, and one-sided ranges can be set up to absorb buyers' money as the price rises.

**What it's used for**
- **Closing the liquidity door (17.1).** If you confirm the LP is burned or properly locked for a long time, a classic LP pull is off the table.
- **Measuring exit capacity.** Liquidity depth vs. your position size tells you whether you can actually sell (→ 5.11, 10.4).
- **Spotting fake depth**, where the "liquidity" is paired against a worthless token or sits in a one-sided position.

**How to use it**
1. **List every pool.** On DexScreener or GeckoTerminal, open the token and view all pairs ⏳. Note each pool's address, DEX, pool type (standard AMM vs. concentrated/DLMM) and quote asset (SOL/WETH/BNB/USDC vs. something obscure).
2. **EVM standard AMM (Uniswap v2-style):** open the **pair contract** on the explorer. It is itself an ERC-20 (the LP token), so check its *Holders* tab: dead/zero address = burned, a locker contract = locked, an ordinary wallet (EOA) = unlocked.
3. **EVM, lock verification:** click the locker address and confirm it is the *real* locker contract (explorer label, address linked from the locker's official site). Then open the lock record to see amount, unlock date and the wallet that can withdraw. Note any "extend", "transfer lock" or "early withdraw" options.
4. **EVM concentrated liquidity (v3/v4):** positions are NFTs. Find the position NFT(s) for the pool and check who owns them: a burn address, a locker that accepts NFTs, or a wallet. A wallet = removable.
5. **Solana AMM pools (e.g. Raydium standard/CPMM):** find the pool's **LP mint** on Solscan. Check its holders and supply history. A burn shows as LP supply dropping (burn instruction) or LP sitting in an incinerator-type address. Large LP in a normal wallet = unlocked.
6. **Solana DLMM/CLMM positions (Meteora, Raydium CLMM):** check who owns the positions. These usually don't have a fungible LP token to "burn", so the question is whether positions are owned by the dev, locked or platform-controlled ⏳.
7. **Launchpad tokens:** confirm the token actually graduated (the pool exists on the expected DEX) and that the pool came from the platform's migration transaction, not from a separate dev-created pool.
8. **Compute the percentage.** Burned% + locked% + unlocked% should add up to 100% of LP supply. "LP locked" claims often refer to only part of it.
9. **Liquidity-to-market-cap and sellable depth:** use a DEX quote to see what your full position would return when sold. Compare pool depth with market cap (→ 6.9).
10. **Re-check after events.** Liquidity added *later* (new LP tokens) is not covered by an old burn or lock, so check again when liquidity jumps.

**Why it's good**
- LP status is objective, public and fast to verify. It is one of the few rug vectors you can completely close.
- Burned LP is permanent: no expiry, no locker bug risk.
- Verifying it yourself protects you from fake "LP burned" screenshots and lookalike locker contracts.

**Why it's bad / risks / limitations**
- **Burned or locked LP ≠ safe coin.** Insiders can still dump tokens into the pool and drain its SOL/ETH (a soft rug; → 9.3). The pool cannot be *withdrawn*, but it can still be *emptied by selling*.
- **Locks expire.** A 7-day or 30-day lock is a countdown, not protection. Lock expiry is a known rug trigger (→ 17.25).
- **Lockers are contracts too.** Fake lockers, buggy lockers or lockers with admin or early-unlock functions exist. A "lock" in an unverified contract is not a lock.
- **Concentrated and DLMM liquidity is harder to read.** Depth near the current price can disappear when one position is removed, and one-sided positions can look like liquidity while being designed to take buyers' quote asset.
- **Fake depth:** a pool paired with a token the dev controls (rather than SOL/ETH/USDC) can show large "liquidity" that is worthless.

**Expert notes**
- **Uniswap v2's built-in mini-burn:** when a v2 pair is first created, a tiny fixed amount of LP (`MINIMUM_LIQUIDITY`, 1000 wei) is minted to the zero address. Naive tools or screenshots can show this as "LP burned" while 99.99% sits in the dev's wallet, so always look at percentages.
- **Burned LP gives up fee income**, which is why "burn & earn"-style designs lock the principal while letting fees be claimed. Check that fee-claim rights don't include any route to the principal ⏳.
- **Constant-product floor:** with burned liquidity in an `x·y=k` pool, the price can't reach exactly zero, but heavy selling can push it arbitrarily close. A "permanent" pool doesn't mean a permanent price (→ 10.2).
- **Lock *ownership* matters.** If the lock's withdraw rights belong to a contract (e.g. a multisig or a vesting contract), check *that* contract's controls too.
- **Multiple-pool trap:** a token can have a burned main pool and a second pool, unlocked, on another DEX or quote asset. Arbitrage links prices across pools, so pulling the secondary pool can still hurt the main price. Check every pool with meaningful liquidity.
- **One-sided liquidity pattern (as reported in LIBRA; → 13.11):** liquidity deposited as only the token, across a range above the current price, means buyers' SOL/USDC accumulates in a position the depositor can withdraw. On concentrated/DLMM pools, always ask "who owns the positions and can they remove them?"
- **Watch for "liquidity add + lock" theatre.** A dev adds a little liquidity, locks it publicly, then adds a much larger unlocked tranche later. The "locked" announcement stays pinned while most of the pool is now unlocked.
- **Sellable depth beats headline liquidity.** "$200k liquidity" means about $100k on each side in a balanced AMM. Selling 10% of that pool's token reserve moves price roughly 17% (→ 6.9, 10.2). Size positions to what you can exit.

**Worked example (hypothetical)**
- $BASEDOG on Base, Uniswap v2-style pool, about $90k liquidity, $1.1M market cap (liquidity ≈ 8% of market cap). The Telegram says "LP locked ✅".
- The pair contract's *Holders* tab shows LP supply split as: zero address 0.0001% (the automatic `MINIMUM_LIQUIDITY`), a UNCX locker contract 70%, and the deployer wallet 29.9999%.
- The UNCX lock record shows the unlock date is **9 days from now**, and the withdrawer is the deployer.
- Summary: 30% of LP can be pulled **today** and the remaining 70% in 9 days. Pulling 30% removes about $27k of liquidity immediately and leaves a thinner pool that insider selling can push down harder.
- The "LP locked ✅" message was technically true and practically misleading. Decision: reject, or treat it as a short, small, tightly managed trade with an exit set well before day 9 (→ 17.28).

**Related**
→ 4.9 Liquidity pools · → 4.10 LP burning & locking · → 6.9 Liquidity analysis · → 10.2 AMM math · → 10.5 Concentrated liquidity & DLMM · → 13.11 LIBRA · → 17.25 Fake locks & lock-expiry tricks

---

## 17.8 — Honeypot detection: test sells & tax simulation

**Level:** 🔵 Beginner

**What it is**
- A **honeypot** lets you buy but blocks or heavily taxes your sell (→ 9.4). This topic is the practical side: **how to prove you can sell, and measure what selling actually costs**, before real money is at risk.
- **Simulation:** tools like Honeypot.is, GoPlus (`is_honeypot`, `cannot_sell_all`), Token Sniffer's swap analysis and terminal checks simulate a buy and a sell against the current chain state, without broadcasting a real transaction ⏳.
- **On-chain sell evidence:** real successful sells from many unrelated wallets are strong evidence that selling works *for ordinary wallets right now*.
- **Test sell:** you buy a tiny amount and immediately sell it to measure behaviour for **your** wallet.
- **Effective tax:** the share of value you lose to the token's own fees on a trade, separate from price impact, slippage and network fees. It can be measured from a quote and the actual result.
- **Honeypot mechanisms to keep in mind:** sell tax set to 90–100%; blacklist; whitelist-only selling; `maxSell`/`maxTx` set near zero; sells to the pool reverting; cooldowns; "can't sell all" rules; on Solana, freeze authority or Token-2022 transfer hooks, transfer fees and permanent delegates.

**What it's used for**
- **Closing the honeypot door (17.1)** with behavioural evidence, not just code flags.
- **Knowing the true cost of a round trip** (buy tax + sell tax + price impact + fees) so you can judge whether a trade can be profitable at all.
- **Catching "soft honeypots"**, where selling is technically possible but so expensive or limited that you are effectively trapped.

**How to use it**
1. **Simulate first.** Run Honeypot.is (EVM) and GoPlus/Token Sniffer. On Solana, check RugCheck plus the authorities and extensions (→ 17.6). Note buy tax, sell tax, transfer tax, gas and any max-tx/max-wallet limits.
2. **Read the holder simulation** where available. If some sampled holders can't sell, or pay much higher tax, per-address rules are active, so reject.
3. **Check real sells on-chain.** On DexScreener's trades list or the explorer, look for successful sells from **many different wallets that aren't linked** to the deployer, of varied sizes, over the last few minutes. Only a few "sells", all from linked wallets, prove nothing.
4. **Look at the chart shape.** A long run of green candles with almost no red, on a token with active buying, is a classic honeypot appearance.
5. **If you still want to proceed, test-sell:** buy a very small amount (an amount you can lose entirely), then sell the **full** amount. Selling everything tests "can't sell all" rules.
6. **Measure the effective tax.** Before selling, note the DEX/aggregator quote for the sell. Then compare with what you actually received. Effective tax ≈ 1 − (received ÷ quoted), where the quote already includes price impact but not the token's tax (some interfaces include known taxes in the quote, so check which kind yours shows ⏳).
7. **Test a transfer** on EVM (optional): send a small amount to a second wallet you own and check whether a transfer tax applies or the transfer is blocked. Some honeypots block only wallet-to-wallet or wallet-to-pool moves.
8. **Set slippage sensibly for taxed tokens.** If a token has a 5% sell tax, a 1% slippage setting will make sells *fail*. That's a false "honeypot" alarm caused by your settings (→ 5.8).
9. **Re-test after changes.** If the contract still has an owner with fee or blacklist powers, a pass today means nothing tomorrow. Combine with monitoring (→ 17.27).

**Why it's good**
- A real test sell is the most **direct evidence** available. It tests your actual wallet, route and token state rather than a model of them.
- Tax measurement exposes hidden or misreported fees that checkers and Telegram posts get wrong.
- On-chain sell evidence is free, needs no tools beyond an explorer or DEX page, and is hard to fake broadly (faking many unrelated sellers costs money).

**Why it's bad / risks / limitations**
- **Test sells cost money**: network fees, the token's own taxes and price impact on both sides. On Ethereum mainnet the gas alone can exceed a tiny test amount ⏳.
- **Delayed honeypots pass every test at first.** The owner flips taxes, blacklists or limits *after* enough buyers have entered. A passed test is a snapshot, not a guarantee.
- **Simulation evasion:** contracts can treat addresses, gas prices, block numbers or call patterns differently, so simulations or small tests pass while larger or later sells fail.
- **Size-dependent traps:** a `maxSell` limit can allow your tiny test but block your real position. Some contracts tax large sells more ("anti-whale" tiers).
- **Your test wallet may be treated differently** from your main wallet if the contract keys on addresses or behaviour, such as first-buy timing or bot detection.
- **Not every failed sell is a honeypot.** Failures can come from too-low slippage, an empty or tiny pool, a stale route or an RPC problem (→ 5.14). Diagnose before panicking.

**Expert notes**
- **Separate the four costs:** price impact (pool maths), slippage (price moving while your tx waits), the token's tax (contract logic) and network/priority fees. Only the third is "tax". Mixing them up leads to false alarms or missed honeypots.
- **Effective tax maths example:** an aggregator quotes 0.500 BNB for your sell (impact included, no tax). You receive 0.430 BNB. Effective tax ≈ 1 − 0.430/0.500 = 14%. If the checker said "5% sell tax", something is different for you or has changed.
- **Gas is a tell.** Honeypot.is's sell-gas figure, or your own sell transaction's gas, far above a normal swap suggests heavy hidden logic in transfers. That is a reason to read the contract or walk away (→ 10.8).
- **Solana nuance:** a classic SPL token cannot have a tax or a blacklist in its own code, so Solana honeypots usually need freeze authority or Token-2022 extensions. If both are clean on a classic SPL mint, the token-level honeypot risk is very low, and your risk moves to liquidity and supply.
- **Token-2022 transfer fees** are visible as an extension with a maximum fee setting. Fee *changes* take effect only after a delay measured in epochs (days, not seconds) ⏳, which gives some warning. Transfer hooks run a custom program on every transfer, and that program can be changed if its upgrade authority isn't revoked.
- **"Can't sell all" pattern:** some contracts revert if you try to sell 100% of your balance (sometimes described as anti-bot logic). Selling 99.9% works, but it shows the contract has unusual transfer conditions you should take seriously.
- **Whitelisted exits leave traces.** In a honeypot, the only successful sells come from a small set of addresses, often linked to the deployer. Check *who* is selling, not just *whether* anyone sells.
- **Real-trade evidence beats simulation in quality, but it lags.** If the last organic sell was 20 minutes ago and taxes are owner-changeable, assume things may have changed since.
- **Round-trip budget:** buy tax + sell tax + roughly 2× price impact + fees is the immediate loss from a round trip. A token with 5%/5% taxes on a thin pool can cost 12–15%+ before price moves at all, which most short-term trades can't overcome.

**Worked example (hypothetical)**
- $MOONCAT on BNB Chain. Honeypot.is: not a honeypot, buy tax 3%, sell tax 5%, normal gas. GoPlus: owner not renounced, `slippage_modifiable` 1, `is_blacklisted` 0.
- DexScreener trades: in the last 30 minutes there were 140 buys and only 6 sells, and all 6 sells came from 2 wallets funded by the deployer. Few independent sells is a warning.
- You test with $5: the buy succeeds, with 3% tax as expected. You set 12% slippage and try to sell everything. The quote is 0.0080 BNB, and you receive 0.0044 BNB.
- Effective tax ≈ 1 − 0.0044/0.0080 = **45%**. The owner raised the sell tax between the simulation and your test (both shown on the explorer: a `setFees` transaction 4 minutes earlier).
- Lesson: the simulation was correct *when run*. The owner powers flagged in GoPlus, plus the absence of independent sellers, were the real warning. You lost $3, not your position.

**Related**
→ 5.8 Slippage · → 5.14 Failed transactions · → 6.5 Safety checkers · → 9.4 Honeypots · → 10.8 Smart contract red flags · → 13.12 Squid Game token · → 17.18 EVM contract red flags · → 17.19 Token-2022 risks · → 17.27 Monitoring & alerts

---

## Part summary — key takeaways

- A rug is any setup where insiders extract buyers' money through a lever buyers didn't know about or couldn't counter. The lever can be code, liquidity, supply, social deception or abandonment (17.1).
- Ask the **five-door question** on every token. Code and liquidity doors must be fully closed. The supply door is never fully closed, only measured.
- Rugs are a **business model** with low costs, portfolio-style launches and buyers who actively hunt tiny caps. Promotion spend is a clue that someone needs exit liquidity (17.2).
- Most rugs follow the same phases: prepare → deploy → seed/secure supply → stage credibility → promote → distribute → exit → clean up and recycle. Phase 2 evidence (first-block buyers) is permanent and checkable at any time (17.3).
- "Safety" signals like renounces, LP burns and paid profiles are often **staged after insiders already hold supply**, so they cost the scammer nothing (17.3).
- **Verify the CA every time**, from a primary source, comparing the full string. Tickers aren't unique, vanity addresses can be ground, metadata can lie and official accounts can be hacked (17.4).
- Read checker reports **flag by flag**. Scores hide fatal single flags, "unknown" is not a pass, and two tools disagreeing is a signal (17.5).
- Use checkers to **reject, never to approve**. A clean report on a launchpad token mostly confirms launchpad defaults (17.5).
- On Solana, `null` mint and freeze authorities are protocol-enforced and irreversible. Also check **Token-2022 extensions** (permanent delegate, transfer hooks, fees), because "renounced" can be true and irrelevant (17.6).
- On EVM, "renounced" only means `owner()` is zero. Other roles, hidden owners, external fee contracts and proxies can keep control (17.6).
- LP is **unlocked, locked, burned, platform-controlled or not yet existing** (bonding curve). Verify percentages, lock expiry, locker authenticity and *every* pool (17.7).
- Burned or locked LP stops withdrawal, **not dumping**. Insiders can still drain the pool by selling (17.7).
- Honeypot defence combines simulation, evidence of **independent** sellers, and, if needed, a tiny full-balance test sell with measured effective tax (17.8).
- Any remaining owner power over fees, blacklists or limits means today's pass can flip tomorrow, so monitor or avoid (17.8).
- Passing everything in Part 1 closes the *easy* rugs only. Supply, bundle, sniper and social forensics come next (Part 2).
- None of this makes a coin "safe" or a good investment. It removes avoidable, total losses so that your remaining risk is the risk you chose. Not financial advice.

## Quick-reference card

| # | Check | Where (⏳ tools change) | Pass | Instant no |
|---|---|---|---|---|
| 1 | CA identity | Official X pin/bio, launchpad page, DexScreener linked socials | Full string matches 2+ primary sources; oldest/deepest token | CA from DM/reply; only first/last chars match; new copy of a trending ticker |
| 2 | Code doors (Solana) | Solscan / Solana Explorer / RugCheck; `getAccountInfo` | Mint `null`, freeze `null`, classic Token Program or harmless extensions | Mint or freeze active; permanent delegate; unknown transfer hook; later `MintTo` |
| 3 | Code doors (EVM) | Explorer Contract / Read Contract; GoPlus | Verified source; `owner()` = zero or long timelock; no proxy; no hidden roles | Unverified; proxy upgradable by one wallet; `can_take_back_ownership`, `hidden_owner`, `owner_change_balance` |
| 4 | Fees & lists | GoPlus, Token Sniffer, Honeypot.is | Low fixed tax; no blacklist/whitelist/pause/cooldown powers | `slippage_modifiable`; blacklist/whitelist; sell tax > ~10% |
| 5 | Honeypot behaviour | Honeypot.is holder sim; DexScreener trades; tiny test sell | Many unrelated wallets selling; test sell OK; effective tax ≈ stated | Few/linked sellers only; sampled holders failing; effective tax ≫ stated |
| 6 | LP status | Pair holders (EVM); LP mint/positions (Solana); locker record | 100% burned or platform-controlled; or long lock in a genuine locker | LP in a wallet; lock expiring in days; fake/unknown locker; unlocked second pool |
| 7 | Depth | DEX quote for full position; liquidity vs market cap | You can exit your size at an acceptable impact | Can't exit size; pool paired with an illiquid/dev token |
| 8 | Phase check | Creation tx, first blocks, social account age | Organic early buyers; safety actions at launch | Same-block multi-wallet buys; staged safety actions after the insider grab |

**Five-door summary:** Code ☐ closed · Liquidity ☐ closed · Honeypot ☐ cleared · Supply ☐ measured (→ Part 2) · Social ☐ verified. Any of the first three open → **don't buy**.
