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

