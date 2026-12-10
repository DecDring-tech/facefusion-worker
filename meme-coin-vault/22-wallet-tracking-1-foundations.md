# 22 — Wallet Tracking & Copy-Trading Smart Money · Part 1: 🟢🔵 Foundations

> This part starts from absolute zero: what "smart money" actually means, why every wallet's history is public, which kinds of wallets you will meet, how *tracking* differs from *copying*, which tools exist, how to read a wallet-profile page without being fooled by its numbers, how to build a first watchlist safely, and — most importantly — why copying so often loses money even when the wallet you copy wins.
>
> **After this part you can:** explain the difference between skill, luck, speed and privileged access; read any wallet's history on an explorer or tracker; sort wallets into types and say which are worth watching; interpret (and distrust) PnL, win rate, ROI and hold-time figures; set up watch-only alerts without risking funds; and set realistic expectations before Parts 2–4 teach vetting, execution and expert systems.
>
> **Not financial advice.** Copy trading has structural disadvantages that no tool removes. Treat wallet tracking as a *research input and a risk-managed tactic*, never a money machine. UK reader: every disposal is a CGT event, and following other people's wallets does not change that (→ 12.2). Tool features change fast — anything marked ⏳ should be checked before you rely on it.

**Contents**
22.1 What "smart money" is — and isn't · 22.2 Why wallets are public: pseudonymity & what you can see · 22.3 The wallet zoo: insiders, snipers, whales, KOLs, bots, funds, market makers & genuine traders · 22.4 Wallet tracking vs copy trading — the difference · 22.5 Tool overview: GMGN, Cielo, Birdeye, Arkham, Nansen, DeBank & explorer labels ⏳ · 22.6 Reading a wallet profile: PnL, win rate, holdings & history · 22.7 Your first watchlist & alerts · 22.8 Realistic expectations: why copying rarely works the way people think · Part summary · Quick-reference card

---

## 22.1 — What "smart money" is — and isn't

**Level:** 🟢 Zero

**What it is**
- "Smart money" is a label for money controlled by people who are, on average, better informed, faster or more skilled than the typical market participant. The phrase comes from traditional finance, where it contrasted institutions and professionals with "dumb money" — the late-arriving retail crowd.
- In meme coins, "smart money" almost always means a specific **wallet address** whose public trade history shows profits that look hard to explain by luck alone. It is a description of a wallet's *past*, not a promise about its *next* trade.
- The phrase is used in three different senses that people constantly mix up: a **statistical** sense ("this wallet's record beats what chance would produce"), a **tool tag** sense ("an algorithm on a tracker labelled it 'smart money'" ⏳) and a **social** sense ("someone on X posted 'smart wallet just aped'"). Only the first is evidence; the other two are claims.
- Wallet profits come from at least six different sources of **edge**: **information** (knowing something before others), **speed** (bots, fast infrastructure, better transaction landing), **access** (presale or launch allocations, insider supply), **capital** (enough size to absorb losses or move thin markets), **network** (group chats, coordinated buying) and **skill** (reading narratives, charts and order flow better than others).
- A useful working definition for this track: **smart money is informed or skilled capital whose on-chain behaviour leaks information you can use** — and the follower's whole job is working out which part of that behaviour is actually usable.
- Only **skill** and some **research-based information** are even partly transferable to a follower. Speed, access and private information belong to the wallet owner; you cannot inherit them by watching.
- "Smart" is **relative and temporary**. A wallet can be genuinely skilled during a hot meme season and lose steadily in a cold, low-volume market, because its strategy depended on a regime that ended (→ 7.4).
- **What it isn't (1) — big money.** A wallet holding $5M is a *whale*, not automatically smart; size tells you about capital, not judgement. Many large wallets are late, emotional or simply rich from something unrelated to trading.
- **What it isn't (2) — famous money.** A KOL's wallet is better described as *influential money*: its buys move price because followers react, which is not the same as being right (→ 7.8, 22.3).
- **What it isn't (3) — infallible.** Even very good meme traders commonly lose on more trades than they win and rely on a few large winners to pay for many small losses (→ 8.15). Seeing a "smart" wallet buy a coin that then dies is normal, not a contradiction.
- **What it isn't (4) — on your side.** Many skilled wallets make money precisely by *selling to later buyers*. A follower is, by definition, a later buyer.
- **What it isn't (5) — necessarily fair or legal.** Some of the most "profitable" wallets on any leaderboard are insiders, bundlers or coordinated groups whose returns came from rigged launches, not trading talent (→ 9.6, 17.10, 17.11).
- **What it isn't (6) — a single thing.** A sniper, a bonding-curve flipper and a multi-week holder can all be "smart" while doing completely different things; the same buy means something different from each (→ 22.3).

**What it's used for**
- **Discovery:** narrowing thousands of daily launches down to the handful that some historically good wallets have chosen to touch (→ 18.17).
- **Context on a coin you already hold:** are informed wallets accumulating, holding or quietly leaving?
- **Defence:** seeing insiders, developers or early wallets distribute before the chart makes it obvious is often worth more than any buy signal (→ 6.14).
- **Education:** studying how a consistently profitable wallet sizes, enters, takes profit and cuts losses is one of the best free trading lessons available.
- **Benchmarking:** comparing your own entries and exits with a wallet that traded the same coin shows where you are slow or emotional (→ 22.24).
- **Sanity checking hype:** if a coin is trending hard but no wallet you trust has touched it, that absence is itself information (→ 18.17 expert notes).

**How to use it**
1. Whenever you hear "smart money bought X", ask **which sense** is meant: statistical evidence, a tool tag or a social claim. Downgrade your trust accordingly.
2. Ask **what edge explains the wallet's profits**: information, speed, access, capital, network or skill. Write down your best guess.
3. Ask **whether that edge is transferable** to you as a slower follower. If the profits came from speed or access, the answer is no.
4. Look at the **whole record over many trades and weeks**, not one screenshot or one coin (→ 22.6, 22.11).
5. Check **when** the wallet bought relative to now. A brilliant entry that is already 5× up is their trade, not yours.
6. Treat every smart-money buy as a **hypothesis to research**, never as a conclusion; your own safety checks still apply (→ 16.2, 17.32).

**Why it's good**
- On-chain trades are **costly signals**: committing real money is harder to fake than tweeting an opinion, so behaviour often tells you more than words.
- It gives retail traders a window into the activity of people with better tools, information and experience — something traditional markets largely hide.
- It reframes the market as a set of participants with motives, which is the foundation of reading order flow and avoiding being exit liquidity.
- The defensive use (spotting informed selling) works even if you never copy a single buy.

**Why it's bad / risks / limitations**
- **Luck masquerades as skill.** With huge numbers of active wallets, some will look brilliant by pure chance. If 100,000 wallets each made ten 50/50 bets, roughly 98 would win all ten (100,000 ÷ 2¹⁰ ≈ 98) — and every one of them would look like a genius on a leaderboard.
- **Survivorship bias:** leaderboards show wallets that *have* done well; the thousands that used the same approach and blew up are invisible (→ 18.1).
- **Privilege masquerades as skill.** Insider and bundle wallets have genuine profits, but the edge was access you will never have (→ 18.18).
- **The label changes the behaviour.** Once a wallet is publicly tagged "smart", its owner knows people are watching and may start trading *for* the audience — including selling to it (→ 22.22).
- You see **what** a wallet did, never **why** — or what else it did in other wallets, on centralised exchanges or off-chain.
- "Smart money" content is a marketing genre. Paid groups and influencers use the phrase to make ordinary calls sound authoritative.

**Expert notes**
- Think in terms of **base rates**: before judging a wallet, ask how many wallets the tool scanned to find it. The bigger the haystack, the more impressive a record must be before it means anything.
- The most visible "smart money" is the **already-captured subset**. Many genuinely skilled traders rotate wallets precisely to avoid being labelled, so by the time a wallet is tagged and widely followed, some of its edge has usually gone (→ 22.29).
- Aggregate flows ("smart money net buying this sector") are often more robust than individual wallets, because one wallet's quirks average out — but aggregates inherit every labelling error the tool makes.
- In practice, **smart-money selling is more informative than smart-money buying**: buys are cheap to fake and easy to make as small tests; a full exit followed by a transfer to an exchange costs real money and opportunity.
- Separate **edge** (an advantage that repeats) from **outcome** (what happened this time). A good wallet can lose on a good decision; a bad wallet can win on a terrible one.
- Smart money is **reflexive** in meme coins: when enough followers copy a wallet, its buys start causing the very pumps that make it look smart, until the followers become the liquidity it sells into.
- Use the phrase carefully in your own notes. Writing "insider wallet", "sniper bot" or "skilled swing trader" instead of "smart money" forces you to state *which* edge you think you are following.

**Worked example (hypothetical)**
- A Telegram post says: "🚨 Smart money just bought $FROGZ — 3 smart wallets in!" No addresses are given.
- You ask which sense applies: it is a **social claim** quoting a **tool tag**. You find the three wallets on a tracker. Wallet A bought in the token's creation slot alongside nine identical buys (bundle → access, not skill). Wallet B is a KOL wallet (influence, not necessarily skill). Wallet C has a 4-month record of mid-cap entries with many small wins and controlled losses (plausibly skill).
- Wallet C bought at $250k market cap; the coin is now $900k. Even if C is genuinely skilled, you would be entering 3.6× behind it.
- Verdict: one of three "smart" wallets is worth noting, its entry is not available to you, and the post's framing was marketing. You add Wallet C to a *watch* list (→ 22.7) and skip the coin.

**Related:** → 6.14 Smart-money & wallet-tracking tools · → 8.12 Copy trading & wallet tracking · → 18.17 Smart-money tracking for discovery · → 22.3 The wallet zoo · → 22.8 Realistic expectations · → 22.11 Vetting a wallet

---

## 22.2 — Why wallets are public: pseudonymity & what you can see

**Level:** 🟢 Zero

**What it is**
- A public blockchain such as Solana, Ethereum, Base or BNB Chain is a **shared ledger that anyone can read**. Every transaction ever confirmed is stored by thousands of nodes and can be looked up by anyone with an internet connection (→ 1.2).
- A **wallet address** is derived from a public key; the matching private key (or seed phrase) is what lets its owner sign transactions (→ 2.2, 19.2). The address is meant to be shared — it is how others send you funds.
- Solana addresses are base58 strings, typically 32–44 characters (e.g. a placeholder like `7xKX…AbCd`); EVM addresses (Ethereum, Base, BNB Chain) are `0x` followed by 40 hexadecimal characters (e.g. `0x3fA…9bE1`) (→ 19.2).
- Blockchains are **pseudonymous, not anonymous**: an address is not tied to a name by the protocol, but everything it does is permanently visible, and the address becomes a persistent identity that can be linked to a real person through other evidence.
- Because of this, wallet tracking is not hacking or spying in the technical sense — it is reading public records. What you then *do* with that information can still raise ethical and legal issues (see risks below and → 22.31).
- **What you can see for any wallet:** its native-coin balance (SOL, ETH, BNB), every token it holds, every transfer in and out, every swap with its timestamp, size and price, the programs/contracts it interacted with, and the fees or tips it paid.
- **You can also see relationships:** who funded the wallet's first SOL/ETH, which wallets it sends to, which wallets it receives from, and whether it repeatedly transacts with the same counterparties (→ 6.7, 22.15).
- **You can see timing patterns:** the hours it is active, how fast it reacts to new launches, whether it buys in the same slot or block as token creation, and how long it holds.
- On Solana, tokens sit in separate **token accounts** owned by the wallet (often associated token accounts, ATAs); explorers group these under the wallet, but raw data shows them as distinct accounts — one reason different tools sometimes disagree (→ 19.6).
- **What you cannot see:** the owner's identity (unless linked), their reasons, their total net worth, their other wallets (unless linked), their positions on centralised exchanges, their off-chain agreements (e.g. a paid promotion) or whether a trade was a test, a hedge or a mistake.
- **What you often cannot see in time:** private orderflow and bundles are only visible once included on-chain; by the time a trade appears, it has already happened (→ 10.6).
- Identity can **leak** through many routes: withdrawals from or deposits to a KYC exchange (the exchange knows the customer; analytics firms can often recognise exchange deposit addresses), naming services (.sol, .eth), NFTs used as profile pictures, posting the address publicly, sharing PnL screenshots, receiving payments from known entities, and distinctive timing or sizing habits.
- Data shown on trackers is **derived**, not raw: an indexer reads transactions, decodes swaps, prices tokens, and calculates PnL — every step can introduce errors or choices you can't see (→ 19.12, 22.6).
- Some activity looks like a wallet's but isn't: a trading bot or Telegram bot often creates and controls a wallet on the user's behalf, so a "user" wallet may really be a bot-managed account (→ 23.3).

**What it's used for**
- Verifying claims: anyone saying "I bought early" or "the dev didn't sell" can be checked against the chain.
- Researching tokens: holder lists, dev wallets, insider clusters and liquidity movements are all wallet-level data (→ 6.6, 6.8).
- Tracking specific wallets you have chosen to follow, with alerts when they act (→ 22.7).
- Investigating scams and rugs after the fact, including tracing where stolen or rugged funds went (→ 17.29).
- Understanding your own exposure: your wallet is just as visible to everyone else (→ 22.30).

**How to use it**
1. Copy an address from a token's holder list or a transaction you are curious about. Always copy the **full** address — never trust the first and last few characters alone (address poisoning → 2.12).
2. Paste it into a block explorer for its chain: Solscan or Solana Explorer for Solana; Etherscan, Basescan or BscScan for EVM chains (→ 6.4, 3.13).
3. Look at the **balance and token holdings** first, then the **transaction history** (newest first), then filter to swaps or token transfers.
4. Scroll to the **earliest** transactions to find the **funding source**: who sent the first SOL/ETH? An exchange hot wallet, a bridge, another personal wallet, a deployer?
5. Open the same address in a wallet tracker (→ 22.5) to see decoded PnL and trade summaries, and compare with the explorer when numbers look odd.
6. Note anything you learn in your own notes, describing **behaviour**, not identity ("buys within 30s of Raydium migration; funded from exchange"), and keep it private.

**Why it's good**
- Transparency is a real advantage over traditional markets, where you can rarely see individual traders' positions or timing.
- It lets small traders audit claims made by developers, KOLs and "alpha" groups for free.
- Funding trails and timing patterns can expose insiders and coordinated groups that would be invisible elsewhere.
- Data is permanent: a wallet cannot delete its embarrassing history.

**Why it's bad / risks / limitations**
- **Linking is guesswork.** Two wallets funded from the same exchange are not necessarily the same person — exchange hot wallets fund millions of users. Over-confident linking produces false accusations.
- **Wallet ≠ person.** One person can run hundreds of wallets; one wallet can be shared by a group or controlled by a bot.
- **Tools can mislabel.** A "dev" or "insider" tag is an inference, sometimes wrong (→ 22.5).
- **Privacy cuts both ways:** your own trading wallet, if ever linked to you (for example by posting a PnL screenshot), exposes your whole history and current holdings to anyone, including scammers and people who may target you (→ 22.30).
- **Legal limits on what you do with the data:** in the UK, information that can be linked to an identifiable person may be personal data under UK GDPR even if it started out pseudonymous; and repeatedly contacting, exposing or targeting someone can amount to harassment. This is general information, not legal advice ⏳ (→ 22.31).
- Public data invites **manipulation designed to be seen**: because everyone can watch wallets, some actors make trades *intended* to be watched (→ 22.12).

**Expert notes**
- The single most useful field for beginners is the **first funding transaction**; it often tells you more than the PnL page (→ 17.12, 22.15).
- Exchange **deposit addresses** are usually unique per customer, so two wallets that both send to the *same* deposit address are much more strongly linked than two wallets that merely *received* from the same exchange hot wallet.
- Learn the difference between a **swap** (bought on a market, with SOL/ETH going out) and a **transfer in** (tokens received for free or from another wallet). Many misleading PnL figures come from confusing the two (→ 22.6).
- Explorer timestamps are in UTC; when comparing a wallet's buys with a tweet or a news headline, convert time zones carefully — a one-hour mistake can turn a "pre-news insider buy" into a normal reaction.
- On Solana, check **"token balance changes"** views (available on some explorers ⏳) to see exactly what moved in a complex transaction; summary pages can hide multi-step swaps and bundles.
- Privacy tools (fresh wallets, bridges, exchanges as intermediaries) are widely used by both honest traders and scammers; seeing them proves nothing on its own. Mixers carry additional legal and sanctions risk in some jurisdictions ⏳.
- Treat on-chain research like a journalist with an ethics code: describe what a wallet *did*, avoid asserting who someone *is* unless they have publicly linked themselves, and never publish personal details.

**Worked example (hypothetical)**
- You notice wallet `9pQr…Zz12` holds 4% of a new coin. On Solscan its first transaction, eight months ago, is a 12 SOL deposit from a large exchange hot wallet.
- Its history shows ~300 swaps across ~90 tokens, mostly buys between $200k and $2M market cap, with holds of a few hours. No tokens arrived by "transfer in"; every position was bought on-market.
- It has never sent funds to the coin's deployer, and the deployer never funded it.
- Conclusion: it looks like an independent active trader rather than an insider. That is a *behavioural* description; you have no idea who owns it, and you don't need to.

**Related:** → 1.2 What a blockchain is · → 2.12 Address poisoning · → 6.4 Block explorers · → 19.2 Addresses, accounts & keys · → 19.12 Where the numbers come from · → 22.15 Wallet clustering · → 22.30 Privacy & opsec · → 22.31 Ethics & law

---

## 22.3 — The wallet zoo: insiders, snipers, whales, KOLs, bots, funds, market makers & genuine traders

**Level:** 🔵 Beginner

**What it is**
- Every meme coin's holder list and trade feed is a mix of very different **wallet types**, each with its own motive, edge and behaviour. Recognising the type is the first step to deciding whether a wallet's actions mean anything to you (→ 1.14).
- **Deployer / dev wallet:** created the token (or the launchpad account that created it). Its sells are the most direct rug signal; its buys may be self-funded hype (→ 6.8, 17.12).
- **Insider / team wallets:** wallets connected to the dev, launch organisers, paid promoters or anyone with advance knowledge. Often funded from the deployer or a shared source shortly before launch (→ 7.9, 17.11).
- **Bundle wallets:** a set of wallets that buy in the same transaction bundle or slot as creation, usually with similar sizes and a common funder, to secretly hold supply (→ 9.6, 10.7).
- **Snipers:** bots (or people using bots) that buy in the first block/seconds of a launch or migration, aiming to sell to the next wave within seconds or minutes (→ 8.8).
- **MEV bots:** automated wallets that profit from transaction ordering — for example sandwiching other people's swaps by buying just before and selling just after (→ 5.10, 10.6).
- **Arbitrage bots:** wallets that buy on one pool and sell on another (or across launchpad and DEX) to capture price differences, often many times a minute.
- **Volume / wash bots:** wallets that repeatedly buy and sell the same token to fake activity, sometimes run by the dev or a paid "market-making" service (→ 6.10, 10.13).
- **Market makers:** professional liquidity providers on larger tokens, often under agreements with projects; their flows can look like whale buying or selling but reflect inventory management, not opinion (→ 10.13).
- **Whales:** wallets with large balances relative to a token's liquidity. They can move price simply by trading, whether or not they are skilled.
- **Funds / VCs / treasuries:** organisations' wallets, often labelled by analytics tools; rarely active in micro-cap memes but visible in larger tokens and in token unlocks.
- **Exchange wallets:** hot and cold wallets of centralised exchanges, plus per-user deposit addresses. Large inflows to an exchange can precede selling; outflows can mean accumulation or simply users withdrawing (→ 7.10).
- **Protocol & system accounts:** liquidity-pool accounts, bonding-curve accounts, burn/dead addresses, bridges and lockers. They appear in holder lists but are not "people" (→ 19.10, 6.6).
- **KOL / influencer wallets:** wallets belonging (or attributed) to public figures and callers. Their buys move price through attention; they may also receive free allocations or payment in tokens (→ 7.8, 22.13).
- **Caller / group wallets:** wallets of Telegram call channels or private groups, sometimes buying before announcing to their members.
- **Copy-trade follower wallets:** wallets — often bot-managed — that automatically mirror others. Clusters of them buying seconds after a known wallet are a sign that wallet is widely copied (→ 22.19).
- **Genuine discretionary traders:** humans trading their own research and judgement, holding minutes to days. They are the *main* type worth following, and the rarest to verify.
- **Conviction holders:** wallets that accumulate and hold for weeks or months, often through big drawdowns. Their exits matter more than their entries.
- **Airdrop and points farmers:** wallets doing many small, repetitive actions to qualify for rewards, which can pollute "active wallet" counts.
- **Ordinary retail:** everyone else — late, small, emotional on average, and the group whose buying ultimately pays the earlier wallets.
- Real wallets often **mix types**: a skilled trader can also be an insider on one launch; a KOL can run a sniper bot; a dev can trade other people's coins with the same wallet.

**What it's used for**
- Interpreting a holder list or trade feed: "who is buying, who is selling, and why?" (→ 6.6).
- Deciding which wallets are worth tracking at all, and which are noise or danger (→ 22.9).
- Spotting rug set-ups: deployer + insider + bundle wallets together holding a large share is one of the strongest warning signs (→ 20.4, 20.5).
- Reading the attention ladder: snipers → curve traders → swing traders → KOLs → retail tells you roughly what stage a coin is in (→ 18.17).

**How to use it**
1. For any wallet, check **when** it first bought relative to token creation: same slot/first seconds suggests sniper, bundle or insider.
2. Check its **funding source**: deployer-linked, shared with other early buyers, exchange, or a long-standing personal wallet (→ 22.15).
3. Check its **trade frequency and hold times**: hundreds of trades a day and holds of seconds suggest a bot; a few trades a day with holds of hours suggest a human (→ 22.14).
4. Check **how tokens arrived**: bought via swap, or received by transfer (allocations, payments, airdrops)?
5. Look for **labels** on explorers and trackers, but treat them as hints to verify, not facts (→ 22.5).
6. Write the type next to the wallet in your notes, with your confidence level (e.g. "probable sniper — 70%").
7. Ask the **copyability question**: could a human following this wallet realistically get a similar entry and exit? If not, the wallet is for *information*, not for copying.

| Type | Typical tell | Worth copying? | Useful as information? |
|---|---|---|---|
| Deployer / insider | Funded from deployer, pre-launch timing | No | Yes — their sells are warnings |
| Bundle wallets | Same-slot buys, identical sizes, common funder | No | Yes — hidden supply |
| Sniper bot | First-block buys, seconds-long holds | No | Limited |
| MEV / arbitrage bot | Many tiny trades, sandwich patterns | No | Rarely |
| Volume / wash bot | Constant buy-sell in one token | No | Yes — fake activity flag |
| Whale | Large size vs liquidity | Rarely | Yes — price impact, exits |
| KOL / caller | Public figure, buys before posts | Rarely | Yes — compare words vs actions |
| Genuine trader | Hours-to-days holds, on-market buys, varied tokens | Sometimes, carefully | Yes |
| Conviction holder | Long holds through drawdowns | Rarely (slow) | Yes — exits matter |

**Why it's good**
- Classifying wallets turns an overwhelming list of addresses into a story about motives, which is how experienced traders read a coin.
- Most rugs and dumps are carried out by identifiable wallet types (deployer, insiders, bundles); recognising them early is among the best protections available (→ Section 17).
- It stops you from wasting effort trying to copy wallets whose profits come from speed or access.
- It makes alerts meaningful: "a known sniper bought" and "a vetted swing trader bought" are very different events.

**Why it's bad / risks / limitations**
- **Classification is probabilistic.** Bots can be throttled to look human; humans can trade like bots; insiders deliberately fund wallets via exchanges to look independent.
- **Labels age.** A wallet that was a genuine trader last year may now be selling access, running a group or baiting followers (→ 22.29).
- **Tool tags differ.** One tracker may call a wallet "smart money" while another calls it "sniper"; each uses its own undisclosed rules ⏳.
- It is easy to slide into **conspiracy thinking**: not every early buyer is an insider, and not every coincidence is coordination. Demand several independent tells before concluding.
- Attributing a wallet to a named person is a serious claim; get it wrong publicly and you may harm an innocent person or face legal consequences (→ 22.31).

**Expert notes**
- The most important distinction in this whole track is **genuine discretionary trader vs everything else**. Most "smart" leaderboard wallets turn out to be snipers, insiders, bundlers or bots when you look closely (→ 22.12, 22.14).
- **Copy-follower clusters** are a measurable side effect: if a wallet's buys are consistently followed within seconds by many small fresh wallets, it is heavily copied, and its future entries will be crowded (→ 22.19).
- A **KOL wallet** is best treated as a *catalyst* wallet: its buys predict attention, not quality. The question is when it will sell relative to its post, not whether the coin is good (→ 22.13).
- **Market-maker and exchange flows** can fool beginners in larger tokens: a big transfer from an exchange is often a withdrawal by many users or an internal reshuffle, not one whale buying.
- Deployers on launchpads often use **fresh wallets** for every token; their history is in the funding wallet, not the deployer address itself (→ 17.12).
- Watch for **role switching** within one launch: a wallet that bought in the creation slot (insider) and then publicly posts the coin (KOL) is doing both, and its sells are especially dangerous.
- Keep a **blacklist** as carefully as a watchlist. A known serial bundler appearing in a new coin's early buyers is one of the fastest high-confidence rejections you can make (→ 18.18).

**Worked example (hypothetical)**
- A new coin at $600k market cap has these top early buyers: (1) the deployer, holding 3%; (2) six wallets that bought in the creation slot with identical 1.2 SOL buys, all funded by `4hGt…Qw88` four minutes before launch; (3) a wallet with 2,000 trades this week and a median hold of 25 seconds; (4) a wallet tagged "KOL" that received tokens by transfer, not swap; (5) a wallet with a 5-month record of on-market entries between $300k and $3M, holds of 2–20 hours.
- Classification: (1) dev, (2) bundle, (3) sniper/bot, (4) KOL with a free allocation, (5) probable genuine trader.
- Combined reading: bundle plus dev plus free KOL allocation is a high-risk set-up (→ 20.20); the one genuine trader is outnumbered by wallets whose likely plan is to sell to retail.
- Decision: no trade. Add the bundle funder and the KOL wallet to your blacklist notes, and note wallet (5) as a candidate for later vetting.

**Related:** → 1.14 Who's who · → 6.6 Holder distribution · → 7.8 KOLs & influencers · → 7.9 Whales & insiders · → 9.6 Bundled launches · → 10.6 MEV · → 17.11 Sniper & insider supply · → 22.12 Fake smart money · → 22.14 Bots vs humans

---

## 22.4 — Wallet tracking vs copy trading — the difference

**Level:** 🔵 Beginner

**What it is**
- **Wallet tracking** means *watching* chosen wallets and being told when they act — through a tracker page, a dashboard or alerts — while every decision to trade remains yours.
- **Copy trading** means *mirroring* another wallet's trades, either manually (you see the alert and place the same trade) or automatically (a bot or terminal places a trade for you whenever the target wallet trades) ⏳.
- The two sit on a **spectrum of automation**, not a simple either/or:
  - **Level 0 — study:** you look at wallets after the fact to learn, with no alerts.
  - **Level 1 — watch:** you check a list of wallets on a tracker when you choose.
  - **Level 2 — alerts:** you get a notification on each trade, then research before deciding anything.
  - **Level 3 — manual follow:** you have a rule such as "if a Tier 1 wallet buys and my checklist passes, I buy a small fixed size".
  - **Level 4 — semi-automatic copy:** a bot copies buys automatically, but within strict filters and caps, and you manage exits yourself.
  - **Level 5 — full auto copy:** a bot copies buys and sells with no human in the loop.
- Tracking needs **only public addresses**. Copy trading needs a wallet funded with money and some software allowed to **sign transactions** with it — usually a Telegram bot or web terminal that holds or controls the key (→ 23.3, 23.4).
- The key difference is therefore not just speed but **who decides and who holds the keys**: tracking keeps both with you; automated copying hands decisions to a rule and keys to a third-party tool.
- Copying also inherits the target wallet's *style*: its hold times, risk appetite, position count and loss tolerance — whether or not they suit you.
- On-chain "copy trading" through bots is **not** the same as copy-trading products offered by regulated brokers for traditional assets; in the UK, crypto bot copy features generally come with no FCA authorisation, no FSCS protection and no Financial Ombudsman route if things go wrong ⏳ (→ 9.14, 12.7).

**What it's used for**
- **Tracking:** discovery leads, defensive sell alerts on coins you hold, learning, and building evidence about which wallets are worth anything.
- **Manual copying:** acting quickly on leads from wallets you have already vetted, while keeping a human veto.
- **Automated copying:** capturing very short-lived opportunities where human reaction time is too slow — at the cost of control and with the highest risk of being farmed (→ 22.22).
- **A staged path:** most sensible traders spend weeks at Levels 1–2 before ever risking money at Levels 3–4, and many never go further.

**How to use it**
1. Start at **Level 1–2 for at least two to four weeks**: track a small list and record every alert and what happened afterwards, without trading it (a "paper" log).
2. From the log, measure how often a tracked buy would have been profitable **at the price you could realistically have got** — not the wallet's price (→ 22.8).
3. Only if that paper record is positive, move to **Level 3** with very small fixed sizes and a written checklist (→ 16.1, 16.2).
4. Consider **Level 4** only for a few wallets with long, vetted records, using a **dedicated burner wallet** holding only what you are prepared to lose (→ 2.8, 23.6).
5. Set hard caps before enabling any copy feature: maximum per trade, maximum open copied positions, maximum daily spend, maximum slippage and a minimum liquidity filter (→ 22.18, 22.23).
6. Decide in advance whether you will **mirror exits** or **manage your own**; mixing the two ad hoc is how most copy trades turn into bag-holding (→ 22.20).
7. Keep **tracking** wallets you copy: the moment their behaviour changes, your copy settings should change too (→ 22.29).
8. Keep **records of every copied trade** for HMRC — automated copying can generate dozens of disposals a week, each a CGT event (→ 12.2, 12.5).

**Why it's good**
- **Tracking** is low-cost, low-risk and educational; it gives you information without forcing action.
- Tracking keeps your own judgement in the loop, which is your main defence against bait wallets and rugs that "smart" wallets can exit faster than you.
- **Manual copying** of carefully vetted wallets can be a reasonable research-driven tactic when combined with your own checks and small sizes.
- **Automated copying** can react in seconds rather than minutes, which matters in a market where many moves last minutes.
- Thinking in levels helps you match automation to evidence: more automation should require more proof.

**Why it's bad / risks / limitations**
- **Automated copying is structurally late:** your transaction is created after the target's appears, so you pay a higher price, and other copiers compete for the same block (→ 22.19).
- **Exits are the hard part.** A wallet may sell in one transaction you see too late, or sell in pieces your bot misreads, or move tokens to another wallet (which a bot may not treat as a sell) and sell there — leaving you holding.
- **Custody risk:** bots that hold your key can be hacked, can go offline, or can be fake clones designed to steal funds (→ 23.4, 23.24).
- **Target manipulation:** a wallet that knows it is copied can deliberately make trades designed to be copied, then sell into its followers (→ 22.22).
- **Sizing mismatch:** a 0.5 SOL trade may be a test for a whale and a large position for you; proportional copying can also blow up your exposure when the target suddenly trades large (→ 22.18).
- **Fees compound:** per-trade bot fees (commonly around 1% on many bots and terminals ⏳), priority fees, tips and slippage are paid on every copied trade, including the many losers (→ 23.5).
- **Tax admin:** frequent automated disposals create heavy record-keeping and can produce a tax bill on gains even when the overall year feels like a loss in practice if records are poor (→ 12.2).

**Expert notes**
- The most common sensible setup among careful traders is **"track widely, copy narrowly, exit independently"**: many wallets on alerts, a few on manual follow, almost none on full auto.
- **Tracking sells is underrated.** Even if you never copy a buy, an alert when a tracked wallet dumps a coin *you* hold is one of the cleanest uses of the whole toolset (→ 17.27).
- Full-auto copiers are themselves **visible on-chain** as wallets that buy seconds after a known target; sophisticated operators study those follower clusters to estimate how much "copy demand" a buy will create (→ 22.22).
- A paper log of alerts (Level 2) is the cheapest **backtest** you will ever run; it tells you more about a wallet's *copyable* value than its PnL page does (→ 22.24).
- Copy features can sometimes be filtered by market cap, liquidity, token age, buy size or platform ⏳; filters are where most of the risk management lives, and default settings are rarely conservative.
- Treat moving up a level as a **promotion that must be earned** by evidence, and moving down as automatic when results or wallet behaviour deteriorate.

**Worked example (hypothetical)**
- You track 12 wallets at Level 2 for three weeks and log 41 buy alerts. For each, you note the wallet's entry, the price two minutes later (your realistic manual entry) and the price at the wallet's exit.
- At the wallet's own prices, 15 of 41 trades were profitable; at your realistic prices and assuming you mirrored exits a minute late, only 9 of 41 were — and total result after a 1% fee each way was slightly negative.
- But three wallets accounted for 7 of your 9 hypothetical wins, with entries at $500k–$3M where a two-minute delay cost little.
- Decision: move those three to Level 3 (manual follow, small fixed size, own exits); keep the rest at Level 2 for information; enable no auto-copy.

**Related:** → 8.12 Copy trading & wallet tracking · → 22.7 Your first watchlist · → 22.17 Copy-trading tools · → 22.18 Copy settings · → 22.20 Mirroring exits · → 23.4 Custody & security risk · → 23.19 Copy-trade features

---

## 22.5 — Tool overview: GMGN, Cielo, Birdeye, Arkham, Nansen, DeBank & explorer labels ⏳

**Level:** 🔵 Beginner

**What it is**
- Wallet-tracking tools are services that **read the blockchain for you**, decode swaps and transfers, attach prices, compute statistics such as PnL, and let you follow wallets and receive alerts. They differ in which chains they cover, how they label wallets, and whether they are built for traders or for investigators ⏳.
- **Block explorers** (Solscan and Solana Explorer for Solana; Etherscan, Basescan and BscScan for EVM chains) are the raw foundation. They show every transaction and some address labels — such as exchange wallets, known protocols, and addresses flagged for phishing — but little trading analysis (→ 6.4).
- **GMGN** (gmgn.ai) is a trading terminal with heavy wallet analytics, mainly used on Solana and several EVM chains ⏳. It shows wallet profile pages with PnL, win rate and trade history, tags such as smart money, KOL, sniper and fresh wallet, lets you follow wallets, and offers copy-trade features ⏳ (→ 23.11).
- **Cielo** (cielo.finance) is primarily a multi-chain **wallet tracker and alert service**, covering Solana and many EVM chains ⏳. Its core use is real-time notifications (app and Telegram) when tracked wallets trade, plus wallet PnL views; free tiers have historically limited how many wallets you can track ⏳.
- **Birdeye** (birdeye.so) is mainly a **token analytics** site (→ 6.3), but token pages show top traders and holders, and wallet/portfolio views show holdings and trade history ⏳. It is useful for going from "this coin" to "who traded it well".
- **Arkham** (arkm.com) is an **intelligence platform** focused on entity labels — exchanges, funds, market makers, governments and some publicly known individuals — with a visual transaction tracer and alerts ⏳. It also runs a bounty marketplace for de-anonymisation ("Intel Exchange") ⏳, which raises its own ethical questions (→ 22.31).
- **Nansen** (nansen.ai) is an analytics platform known for large-scale wallet labelling and "Smart Money" dashboards, token-holder breakdowns and wallet profilers, with mostly paid tiers; its pricing and features have changed several times ⏳ (→ 10.9).
- **DeBank** (debank.com) is an **EVM portfolio tracker**: it shows a wallet's tokens and DeFi positions across many EVM chains, plus social/profile features ⏳. It is valuable for understanding an EVM wallet's broader footprint, but as far as this vault knows it does not cover Solana ⏳.
- **Other tools you will meet:** KOL leaderboard sites (Kolscan-style) ⏳, wallet trackers built into terminals such as Axiom, Photon and BullX ⏳, Telegram tracking bots, Bubblemaps for holder clusters (→ 6.7), Dune dashboards for custom queries (→ 10.9) and data APIs such as Helius or Birdeye's for building your own (→ 10.10, 22.26).
- Tools fall roughly into four jobs: **raw verification** (explorers), **trader analytics** (GMGN, Birdeye, terminal trackers), **alerting** (Cielo, terminal and Telegram trackers) and **entity intelligence** (Arkham, Nansen, DeBank for EVM portfolios).
- Every tool's numbers are **derived** from its own indexing, pricing and labelling rules, which are rarely fully documented. Two tools can show different PnL for the same wallet, and both can be "right" by their own method (→ 22.6).

| Tool ⏳ | Main job | Chains (approx., check) | Notable for | Watch out for |
|---|---|---|---|---|
| Solscan / Etherscan etc. | Raw verification | One chain each | Ground truth, funding, labels | Little analysis; labels partial |
| GMGN | Trader analytics + terminal | Solana + several EVM | Wallet PnL, tags, follow, copy | Tags are algorithmic; trading features = custody risk |
| Cielo | Alerts & tracking | Solana + many EVM | Fast multi-wallet alerts | Free-tier limits; PnL method differs |
| Birdeye | Token analytics | Many | Top traders per token | Wallet views less deep than specialists |
| Arkham | Entity intelligence | Many | Entity labels, tracer, alerts | Labels can be wrong; doxxing bounties |
| Nansen | Labels & smart-money flows | Many | Smart Money dashboards | Mostly paid; label rules opaque |
| DeBank | EVM portfolio | EVM only (as far as known) | Cross-chain EVM holdings & DeFi | No Solana coverage (check) |

**What it's used for**
- Looking up any wallet quickly and seeing a readable summary of what it did.
- Following wallets and receiving alerts on their trades (→ 22.7).
- Finding candidate wallets from token "top traders" or smart-money lists (→ 22.9).
- Checking who a wallet *is* in organisational terms (exchange, fund, market maker) before reading too much into a big transfer.
- Cross-checking a suspicious number on one tool against another tool and the explorer.

**How to use it**
1. Choose **one explorer per chain** you trade and learn it well; it is your court of appeal whenever tools disagree.
2. Choose **one trader-analytics tool** (for example GMGN or Birdeye ⏳) for wallet profiles, and **one alert tool** (for example Cielo or a terminal tracker ⏳). More tools add noise before they add value.
3. Use **entity tools** (Arkham, Nansen ⏳) when a large transfer or holder needs identifying — exchange, fund, market maker or unknown.
4. **Never connect your wallet** or sign anything just to view or track addresses; looking up public data needs no signature. If a "tracker" asks you to sign, stop (→ 2.10, 2.11).
5. Access tools by **typing the URL yourself or using bookmarks**; search ads and Telegram links to "GMGN" or "Cielo" clones are a common phishing route (→ 2.11, 23.24).
6. Use a **separate email** (and ideally a separate Telegram account) for tracking tools, so your trading identity is not tied to your personal accounts (→ 22.30).
7. Check each tool's **chain coverage, free-tier limits and alert latency** yourself before relying on it ⏳; these change frequently.
8. When two tools disagree on a wallet's PnL, open the explorer and check a few specific trades by hand rather than picking the number you like.

**Why it's good**
- Tools compress hours of explorer work into a page: decoded swaps, cost basis, profit per token and trade timing.
- Alerts make continuous tracking possible for a part-time trader.
- Entity labels prevent classic misreadings, such as mistaking an exchange's internal reshuffle for a whale dumping.
- Many core features are free or cheap, putting serious on-chain analysis within reach of small traders ⏳.

**Why it's bad / risks / limitations**
- **Labels are opinions.** "Smart money", "insider", "KOL" and "sniper" tags come from undisclosed rules and can be wrong or gamed ⏳ (→ 22.12).
- **Popular tools create crowds:** wallets on a major tool's smart-money list are watched by thousands, so their signals are the most crowded and the most likely to be farmed (→ 22.22).
- **Trading features inside analytics tools mean custody risk:** if you trade through a terminal, you are trusting it with keys or signing permissions (→ 23.4).
- **Pricing errors** on illiquid or dead tokens can create absurd PnL or portfolio values (→ 22.6).
- **Outages and lag** happen, often during the busiest moments, exactly when you most need alerts ⏳.
- **Features, pricing and chain support change** quickly; a tutorial from six months ago may describe a tool that no longer works that way ⏳.
- **Ethical/legal grey zones:** platforms that reward identifying wallet owners can facilitate doxxing; using them to target individuals may breach UK data-protection or harassment law (→ 22.31).

**Expert notes**
- Learn each tool's **PnL methodology** as far as it is documented: how it treats transfers in, airdrops, partial sells, fees and dead tokens. That knowledge is what separates reading a number from being fooled by it (→ 22.6, 22.11).
- **Explorer labels are among the most conservative:** major explorers tend to label exchanges, protocols and flagged scam addresses rather than guessing "smart money", which makes them good for ground truth and weak for discovery.
- Analytics tools often **index from their own start date or per chain**; a wallet's "all-time" stats may really be "since the tool started tracking" ⏳.
- **Alert latency** varies by tool, plan and chain; measure it yourself by comparing alert time with the on-chain timestamp for a dozen alerts (→ 22.19).
- For EVM wallets, combining **DeBank (portfolio)** with an explorer (history) and Arkham (entity labels) often gives a fuller picture than any single trader tool ⏳.
- Serious trackers often end up **building their own** lightweight pipeline with APIs and webhooks because commercial tools are crowded and opaque (→ 22.26).
- Treat any tool's **leaderboard as a starting list for vetting**, never as a finished watchlist (→ 22.9, 22.11).

**Worked example (hypothetical)**
- A large holder of a coin you own sends 6% of supply to a new address. Panic in the Telegram chat: "whale dumping!"
- You check the explorer: the receiving address is labelled as a known exchange hot wallet. You check Arkham ⏳: the sending wallet is labelled as that exchange's cold storage.
- Interpretation: an internal exchange transfer (moving funds between its own wallets), not a whale sale. Your alert tool fired because it flagged "large transfer", which is technically true.
- Lesson: alert tools tell you *something happened*; explorers and entity labels tell you *what it was*.

**Related:** → 5.6 Trading terminals · → 6.3 Birdeye, DEXTools, GeckoTerminal · → 6.4 Block explorers · → 6.14 Smart-money tools · → 10.9 On-chain analytics · → 10.10 APIs for data · → 22.17 Copy-trading tools · → 23.8 Landscape map · → 23.11 GMGN

---

## 22.6 — Reading a wallet profile: PnL, win rate, holdings & history

**Level:** 🔵 Beginner

**What it is**
- A **wallet profile page** is a tracker's summary of one address: headline statistics (PnL, win rate, ROI), a holdings table, a per-token trade table and an activity feed. Layout and exact definitions vary by tool ⏳, but most pages show some version of the metrics below.
- **Realised PnL** is profit or loss that has been *locked in by selling*: sale proceeds minus the cost of the tokens sold. It is the closest thing to "money actually made", but it depends entirely on how the tool calculates cost.
  - *How it misleads:* tokens received by **transfer, airdrop or allocation** often get a cost of zero, so selling them looks like pure profit (→ 18.18). A KOL's paid allocation can create a huge "realised PnL" with no trading skill at all.
  - *How it misleads:* if a wallet **moves tokens to another wallet** and sells there, the original wallet may show no realised loss or gain, and the second shows zero-cost profit.
  - *How it misleads:* fees, priority tips and bot charges are sometimes excluded or only partly included, so a high-turnover wallet's real result can be much worse than its realised PnL ⏳.
  - *How it misleads:* PnL may be shown in **USD** while the trader thinks in SOL/ETH (or vice versa); a rising SOL price can make a SOL-denominated loser look like a USD winner.
- **Unrealised PnL** is the *paper* gain or loss on tokens still held, valued at the latest price the tool has.
  - *How it misleads:* in illiquid coins, the "latest price" cannot be achieved for a large bag; selling would crash it, so the paper profit may be largely fictional (→ 18.29, 5.11).
  - *How it misleads:* dead or rugged tokens may keep a stale last price, and honeypots or scam airdrops can be valued at absurd prices, inflating "holdings" (→ 2.13).
  - *How it misleads:* a wallet can look hugely profitable "overall" while its realised history is poor — the classic signature of a lucky bag that has not been (and may never be) sold.
- **Total PnL** is usually realised plus unrealised over a chosen **time window** (7 days, 30 days, all time). Always check the window: a strong 7-day number can hide a disastrous 90 days, and vice versa.
- **Win rate** is the share of tokens (or trades) that made a profit.
  - *How it misleads:* it ignores **size**. A wallet with 80% wins of +5% and 20% losses of −60% loses money overall; a wallet with 25% wins can be very profitable if its winners are 10×+ (→ 8.15).
  - *How it misleads:* depending on the tool, it may count only **closed** positions, so losers the wallet never sold (bags held to zero) silently disappear from the denominator ⏳.
  - *How it misleads:* bots and arbitrageurs can show 85–95% win rates from thousands of tiny, uncopyable gains (→ 22.14).
  - *How it misleads:* some tools define "win" per token and others per trade; a token bought in five pieces and sold in three may count very differently.
- **ROI** (return on investment) is profit expressed as a percentage of money put in, either per token or overall.
  - *How it misleads:* small bases make huge percentages: turning 0.1 SOL into 5 SOL is a 4,900% ROI and still only 4.9 SOL of profit.
  - *How it misleads:* overall ROI may be calculated on **total buy volume** (turnover), not on the capital the wallet actually had; a trader recycling 10 SOL a hundred times can show a modest ROI on "1,000 SOL invested" — or a flattering one, depending on the formula.
  - *How it misleads:* ROI ignores **time and risk**: a 50% ROI over a year and over an afternoon look identical on the page.
- **Average hold time** is how long positions are held from buy to sell.
  - *How it misleads:* a **mean** is dragged by outliers — a wallet that usually holds 3 minutes but held one bag for 3 months may show "avg hold: 2 days". Look for a median if the tool offers it, or eyeball the trade list.
  - *How it misleads:* partial sells and never-sold dust make "hold time" ambiguous; tools handle them differently ⏳.
  - *Why it matters:* it is the quickest **copyability** check. Holds of seconds mean a bot or sniper you cannot follow manually (→ 22.14).
- **Buy and sell counts** (sometimes "txs" or "trades") show activity.
  - *How it misleads:* bots split orders into many small trades; one human "position" might be ten buys and six sells, inflating counts.
  - *How it misleads:* **transfers out** are not sells, so a wallet that moves tokens elsewhere can look like it is still holding or has a strange buy/sell ratio.
  - *What it reveals:* hundreds of trades per day suggest automation; very few sells relative to buys suggest bag-holding or transfers.
- **Tokens traded / unique tokens** tells you sample size. A record built on 8 tokens is an anecdote; one built on 150 tokens over three months is evidence (→ 22.11).
- **Volume** (total bought and sold) shows scale, but high volume with low profit can simply mean a busy, fee-paying, mediocre trader.
- **PnL distribution buckets** (shown by some tools ⏳, e.g. counts of trades above +500%, between 0% and +200%, below −50%) are often more revealing than the headline: they show whether profit comes from many trades or one jackpot.
- **Holdings table:** current tokens and native balance. A low SOL/ETH balance may mean the trader keeps funds elsewhere, has moved to a new wallet, or is simply between trades.
- **Activity feed / trade history:** the raw timeline. This is where you verify everything above — entries, exits, transfers and timing.
- **Tags and labels** (smart money, KOL, sniper, fresh wallet, insider ⏳) are the tool's opinion and should be the *last* thing you trust, not the first (→ 22.5).

**What it's used for**
- Quickly judging whether a wallet deserves deeper vetting (→ 22.11) or immediate rejection.
- Understanding a wallet's style before following it: how big, how fast, how often, and in what market caps.
- Checking a claim ("I made 400 SOL this month") against what the wallet actually did.
- Studying entries and exits on specific coins to learn from good traders.

**How to use it**
1. **Set the window** to at least 30 days, then also look at 7 days and the longest available, and compare. Consistency across windows matters more than any one number.
2. Read **realised PnL first**, then unrealised. If most "profit" is unrealised, ask whether those bags could actually be sold at that price.
3. Check **tokens traded** (sample size) before believing win rate or ROI.
4. Check **profit concentration**: sort the per-token table by profit. If one or two tokens explain most of the total, the wallet is not yet proven.
5. Open the **top three winning tokens** and look at *how* they were acquired: on-market swap or transfer in? Creation-slot buy or later entry? (→ 22.12).
6. Look at **median-style behaviour** by scanning 20 recent trades: typical entry market cap, typical size, typical hold, typical loss.
7. Check **losses**: does the wallet cut losers, or are there many tokens down 90% still sitting in holdings?
8. Cross-check **two or three trades on the explorer** to confirm the tool decoded them correctly.
9. Note the **tags** only after forming your own view, and record any disagreement.

**Why it's good**
- A profile page turns thousands of raw transactions into something a person can assess in minutes.
- Even flawed metrics are useful as **filters**: tiny sample sizes, seconds-long holds and zero-cost acquisitions can be spotted fast.
- Per-token tables let you study a trader's decisions in detail, which is excellent education.
- Comparing metrics across time windows reveals when a wallet's edge is fading (→ 22.29).

**Why it's bad / risks / limitations**
- Headline metrics are **easy to game**: farmed wins, zero-cost allocations, cherry-picked windows and multi-wallet setups can all make a mediocre or dishonest wallet look elite (→ 22.12).
- Different tools use **different formulas**, and many do not document them fully ⏳; you can't compare a GMGN win rate directly with a Cielo win rate.
- Metrics describe the wallet's **own** results at **its own** prices, never the results a follower would have had (→ 22.8, 22.24).
- Beginners anchor on the biggest number on the page — usually a PnL figure in green — and skip the details that would have warned them.

**Expert notes**
- Your first question for any metric should be **"what is the denominator?"** — tokens or trades, closed or all, capital or turnover, 7 days or all time.
- **Realised PnL ÷ number of tokens traded** gives a crude "profit per decision"; compare it with the wallet's typical position size to see whether profits come from consistent edge or a single hit.
- A **win rate around 30–50% with controlled losses and occasional large winners** is a common shape for genuine discretionary meme traders; very high win rates should make you *more* suspicious, not less (→ 22.11).
- A wallet with **many "transfer in" acquisitions** is not a trader you can copy, however good the PnL — its inventory comes from somewhere you are not.
- **Unrealised PnL that is large relative to the token's pool liquidity** is mostly decoration (→ 10.4).
- If a tool lets you **export trade history**, your own recalculation (realised only, swaps only, fees included, median not mean) will often tell a very different story from the headline (→ 22.25).
- Beware **"cleaned" wallets**: some operators move funds to a fresh address after losses, so only a recent winning stretch is visible. A very young wallet with a perfect record deserves extra scepticism.

**Worked example (hypothetical)**
- Profile for wallet `Bf3e…Lk90`, 30-day view: Total PnL +$182,000 · Realised +$41,000 · Unrealised +$141,000 · Win rate 71% · ROI 310% · Avg hold 3.2 days · Buys 64 / Sells 22 · Tokens traded 19.
- **Unrealised dominates:** $120k of the unrealised figure is one coin whose pool holds about $60k of liquidity — the bag could never be sold anywhere near that value.
- **Realised is concentrated:** $33k of the $41k realised came from one token acquired by "transfer in" two hours before its public launch — zero cost basis, very likely an allocation.
- **Win rate is inflated:** 19 tokens, many sold for +3–10%, while 7 tokens down more than 80% have never been sold and (in this tool) are not counted as closed losses.
- **Hold time is distorted:** most trades lasted 20–90 minutes; two bags held for weeks drag the average to 3.2 days.
- Re-scored by hand (swaps only, realised only, unsold losers marked down): roughly break-even on genuine trades. Verdict: an allocation recipient with one illiquid paper bag — not a wallet to follow.

**Related:** → 8.15 Expected value & win-rate math · → 18.18 Spotting fake smart wallets · → 18.29 Liquidity reality · → 22.11 Vetting a wallet · → 22.12 Detecting fake smart money · → 22.24 Measuring results · → 22.25 Wallet-scoring model

---

## 22.7 — Your first watchlist & alerts

**Level:** 🔵 Beginner

**What it is**
- A **watchlist** is a short, private, written list of wallets you have chosen to monitor, each with a note explaining why it is there, what type it is and when you will review it.
- **Alerts** are notifications (app push, Telegram message, email or webhook ⏳) that fire when a watched wallet does something: buys, sells, transfers, or receives funds.
- Your *first* watchlist is a **learning instrument**, not a money machine. Its job for the first weeks is to teach you what wallets actually do, how fast alerts arrive and how often "smart" buys work out at prices you could have got.
- Tracking requires **only public addresses**: no seed phrase, no private key, no wallet connection and no transaction signing. Any tool or bot that asks for these just to watch wallets is a red flag (→ 2.10, 23.24).
- A good first list is **small**: roughly 5–15 wallets on one chain. Larger lists create alert floods you cannot research properly.
- A watchlist has two halves: a **whitelist** (wallets you learn from or might follow) and a **blacklist** (deployers, bundlers, known dumpers and bait wallets whose presence is a warning) (→ 18.18).
- Alerts can be **filtered** on many tools: minimum trade size, buys only or sells only, specific tokens, or market-cap ranges ⏳. Filters are what make alerts usable.

**What it's used for**
- Building an evidence log: every alert and its outcome becomes data for deciding which wallets are worth more trust (→ 22.24).
- Defensive monitoring: being told immediately when a tracked wallet sells a coin you hold, or when a dev or insider wallet on your blacklist moves (→ 17.27).
- Discovery: a buy alert from a vetted wallet is a **lead** to research, not an instruction (→ 18.17).
- Learning patterns: seeing in real time how different wallet types enter and exit teaches you more than any article.

**How to use it**
1. **Pick one chain** you already trade (for most beginners, Solana or Base ⏳) and one tracker/alert tool (→ 22.5). Use bookmarks and type URLs yourself to avoid clones (→ 2.11).
2. **Use a separate email and, ideally, a separate Telegram account** for tracking, and never link the wallets you actually trade with to your public identity (→ 22.30).
3. **Source 15–25 candidate wallets** from at least two places: early-but-not-first buyers of a few recent runners (→ 22.10), a tool's top-traders list for coins you know, and wallets you noticed in your own research.
4. **Apply a quick filter** to each candidate using the profile page (→ 22.6): reject if fewer than ~20 tokens traded, if most profit came from one token, if holds are measured in seconds, if key winners arrived by transfer, or if it bought in creation slots.
5. **Keep 5–15 wallets** that survive. Give each a **type** (swing trader, curve trader, conviction holder, KOL-for-information, etc.), a **tier** (1 = most trusted, 3 = probation) and a **review date** 30 days out.
6. **Record them in a simple spreadsheet** with columns such as: label, full address, chain, type, tier, source, date added, why added, typical entry market cap, typical hold, notes, review date.
7. **Set alert rules by purpose:** Tier 1 buys above a modest size; Tier 2–3 buys above a higher size only; *all* sells of tokens you hold; blacklist wallets on any buy.
8. **Route alerts to a dedicated channel** (a muted Telegram chat or a separate app category) and set quiet hours. Alerts that wake you up at 3 a.m. invite impulsive trades.
9. **Do not trade from alerts for the first two to four weeks.** Instead, log each alert: time, wallet, token, wallet's entry, the price when you saw it, and the price 1 hour and 24 hours later.
10. **When an alert names a token, never click a link in the alert to trade.** Copy the contract address, verify it independently, and run your normal checks (→ 17.4, 16.2).
11. **At each review date**, promote, demote or remove wallets based on your log, not on their headline PnL. Add a line explaining every change.
12. **Keep the list private.** Sharing it widely crowds the wallets and makes them less useful to you — and more attractive to bait operators (→ 22.22).

**Why it's good**
- It is cheap, safe and reversible: no funds are at risk while you watch.
- A written list with reasons forces you to think about *why* a wallet is worth following, which is the core skill of this track.
- Sell alerts on your own positions can save real money even if you never copy a buy.
- The alert log produces your own evidence about copyability — far more trustworthy than any tool's leaderboard.

**Why it's bad / risks / limitations**
- **Alert fatigue:** too many wallets or loose filters produce a constant stream you will eventually ignore, or worse, act on impulsively.
- **FOMO trigger:** a stream of "smart wallet bought" messages is psychologically similar to a stream of shill calls; it pushes you to buy without research (→ 14.2).
- **Fake bots and cloned tools:** Telegram is full of impersonators of popular trackers and trading bots, some designed to steal keys or funds (→ 9.11, 23.24).
- **Stale lists:** wallets go quiet, migrate to new addresses or change style; an unreviewed list slowly fills with dead or dangerous entries (→ 22.29).
- **Missed alerts:** tools lag or go down during the busiest market moments; never rely on alerts alone to protect a large position ⏳.
- **Over-trusting tiers:** a "Tier 1" label you assigned last month can create false confidence today.

**Expert notes**
- Start with **sell alerts on your own holdings** if you are only going to set up one thing; it is the highest-value, lowest-risk use of tracking.
- Use a **minimum-size filter scaled to each wallet**: an alert for a whale's 0.5 SOL "test buy" is noise; the same size for a small careful trader might be a full position.
- Log **"absence" events** too: when a coin you were researching runs and none of your wallets touched it, or when they all ignored a trending coin that later rugged. Over time, these teach you what your list does and does not see.
- Note the **alert delay** for each alert (on-chain timestamp vs notification time); after a few dozen alerts you will know your real latency, which is vital for Part 3 (→ 22.19).
- Keep a **"probation" tier** for newly added wallets: alerts on, trust low, until they have at least a few weeks of logged behaviour.
- Distinguish **entries from top-ups**: a wallet adding to a position it opened hours earlier at a lower price is a different signal from a fresh entry.
- A watchlist is a **hypothesis list**: every entry is a claim ("this wallet's buys at $300k–$2M are informative") that your log either supports or refutes.

**Worked example (hypothetical)**
- You pull early buyers from four recent Solana runners and get 22 candidates. Quick filters remove 9 (creation-slot buyers, seconds-long holds, one-token wonders) and 4 more whose biggest wins were transfers in.
- You keep 9 wallets: 3 Tier 1 swing traders, 4 Tier 2 curve-to-migration traders, 2 KOL wallets marked "information only". You also blacklist 3 bundle funders you found along the way.
- Alerts: Tier 1 buys ≥1 SOL; Tier 2 buys ≥3 SOL; all sells of tokens you hold; any blacklist buy. All routed to a muted Telegram chat, quiet hours 00:00–07:00.
- After three weeks your log has 37 alerts. Median alert delay: 9 seconds. Two of the Tier 1 wallets' buys were up a median of 40% an hour later from the price you saw; the third was negative. One Tier 2 wallet has gone silent.
- At review you promote nothing yet, demote the weak Tier 1 wallet, remove the silent one, and keep logging for another month before considering manual follows (→ 22.4 Level 3).

**Related:** → 2.8 Wallet architecture · → 16.6 Daily routine · → 17.27 Real-time monitoring · → 18.7 Discovery setup · → 18.18 Building a wallet watchlist · → 22.9 Where to find wallets · → 22.16 Organising a watchlist · → 22.30 Privacy & opsec

---

## 22.8 — Realistic expectations: why copying rarely works the way people think

**Level:** 🔵 Beginner

**What it is**
- The popular pitch is simple: "find wallets that make money, copy them, make money too." This topic explains why that pitch fails for most people — even when the wallet being copied is genuinely skilled.
- The core problem is that **a copier never gets the wallet's trade; it gets a later, worse, more crowded version of it.** A strategy that is profitable at the original prices can be unprofitable at the follower's prices.
- **Latency:** the wallet's transaction must land, be indexed, trigger an alert or bot, and then your transaction must land. Each step takes time — seconds for bots, minutes for humans — and in meme coins prices can move tens of percent in that time (→ 22.19).
- **Price impact from other copiers:** if many followers copy the same wallet, *their* buys push the price up before yours lands; you are buying from them, and they are buying from the wallet.
- **Worse fills:** higher entry, higher slippage and higher priority fees are needed to compete with other copiers, so your cost basis is structurally above the wallet's (→ 5.8, 5.9).
- **Exit asymmetry:** sells are where copying hurts most. When the wallet sells, its sale and every other copier's sale hit the price at once; the later you are, the lower you sell. Some wallets also sell in ways copy tools miss (transfers to other wallets, sells routed elsewhere).
- **Adverse selection:** the trades a copier manages to fill at a reasonable price are disproportionately the ones that *don't* run (no rush to buy), while the explosive winners are the ones that gap away before you get in. You get filled on more losers than the wallet's win rate suggests.
- **Unknown context:** you see a buy, not the reasoning, bankroll, hedges or other wallets behind it. A small test buy for them can be a large position for you (→ 22.4).
- **Survivorship-biased leaderboards:** the wallets on "top trader" lists are the winners of a huge random draw; many will regress towards average right after you find them (→ 22.1).
- **Faked or uncopyable PnL:** a meaningful share of impressive records come from insider access, allocations, bundles or bots — profits you could never have shared (→ 22.12, 22.14).
- **Followers become exit liquidity:** once a wallet knows it is copied, its buys create demand it can sell into, and some wallets deliberately exploit this (→ 22.22).
- **Edge decay:** even honest edges fade as more people copy, as market regimes change, or as the owner moves to new wallets (→ 22.29).
- **The cost stack:** per-trade bot fees (commonly around 1% per trade on many tools ⏳), priority fees and tips, slippage and failed transactions are paid on *every* copied trade, including the majority that lose (→ 23.5).

**What it's used for**
- Setting expectations *before* you risk money, so that a run of losing copies feels normal rather than mysterious.
- Choosing sensible goals for wallet tracking: information, defence and occasional well-researched leads — not passive income.
- Deciding whether copy trading suits you at all; for many beginners, the honest answer is "track, but don't copy".
- Framing the rest of Section 22: Parts 2–4 are largely about reducing these disadvantages, not eliminating them.

**How to use it**
1. Before copying any wallet, estimate your **realistic entry gap**: how far above the wallet's entry will you typically buy, given your measured alert delay (→ 22.7)?
2. Re-score the wallet's recent trades **at your realistic prices** (e.g. its entry +20–50%, its exit −10–30%) and see whether the strategy is still profitable. If it isn't, copying it is negative expectancy for you.
3. Subtract **fees and slippage** on both sides of every trade, and count failed transactions.
4. Prefer wallets whose typical entries are at **higher market caps and longer holds**, where a delay of minutes costs proportionally less than in first-minute launches.
5. Plan **your own exits** rather than relying on mirroring theirs (→ 22.20, 8.5).
6. Size every copied trade as a **follower**: smaller than your own high-conviction trades, because you have less information and a later entry (→ 8.2).
7. Track **your** results against the wallet's results every month; the gap between the two is your real cost of copying (→ 22.24).
8. Set a **stop rule** for the whole activity: e.g. "if copied trades are net negative after 50 trades or two months, stop copying and return to tracking only."

**Why it's good**
- Realistic expectations protect your bankroll and your psychology; most copy-trading losses come from people expecting the wallet's results.
- Understanding the structural disadvantages points you to the parts of wallet tracking that *do* work: defence, learning, filtering and confluence (→ 22.21).
- The re-scoring exercise (wallet trades at your prices) is a quick, objective test that kills most bad ideas before they cost money.
- Knowing *why* copying fails makes the more advanced techniques in later parts — latency measurement, confluence rules, exit management — make sense.

**Why it's bad / risks / limitations**
- Realistic expectations are **unexciting**, and the market is full of courses, groups and bots selling the opposite story — often with affiliate fees attached ⏳.
- It is possible to **over-correct** into never acting on good information; tracking still has real value as one input among many.
- The numbers in any illustration (including below) are **hypothetical**; your actual disadvantage depends on your tools, chain, wallet choice and market conditions.
- Even with perfect expectations, meme coins remain extremely risky; copying a good wallet does not make a bad market safe (→ 1.12).

**Expert notes**
- **Edge must survive translation.** The only wallet edges worth copying are ones *larger* than your combined latency, fee and slippage costs — which in practice means slower, research-driven strategies, not speed-driven ones.
- Copying works best as a **filter plus your own judgement**: their buy gets your attention; your checklist, sizing and exit plan decide the trade.
- **Crowding is measurable:** if a wallet's buys are reliably followed by bursts of small buys within seconds, assume its signals are already priced in by faster copiers (→ 22.19).
- **Regime matters enormously.** In hot markets, copying almost anything works for a while and creates overconfidence; the same approach often loses steadily when volume dries up (→ 7.4).
- **Copy trading outsources judgement, not responsibility.** When a copied trade rugs, the loss and the tax consequences are yours (→ 12.2), and "the smart wallet bought it" is not a defence against your own rules.
- **Most durable users of wallet tracking describe its value as defensive and educational**, with copy signals as a small, carefully sized part of a wider process — treat claims of passive copy-trading income with heavy scepticism.

**Worked example (hypothetical, illustrative numbers only)**
- **One trade, two outcomes.** A tracked wallet buys at $200k market cap and later sells at $600k (3×). Your alert arrives, you research for three minutes, and other copiers have pushed it to $320k by the time you fill. When the wallet sells, its sale and other copiers' sales hit together; you sell at $480k. Your result: 1.5× before fees, versus their 3×.
- **The losing version.** The wallet buys at $200k and cuts at $120k (−40%). You bought at $260k; by the time you react to its sell, copier selling has pushed the price to $110k. Your result: about −58%, versus their −40%.
- **Across many trades.** Suppose the wallet wins 35% of trades averaging +150% and loses 65% averaging −45%. Its expected result per trade is (0.35 × 1.50) − (0.65 × 0.45) = 0.525 − 0.2925 ≈ **+23%**.
- Now apply copier disadvantages: winners shrink to +70% on average, losers deepen to −55%. Expected result: (0.35 × 0.70) − (0.65 × 0.55) = 0.245 − 0.3575 ≈ **−11%**, and roughly −13% after about 1% fees each way.
- Add **adverse selection** (you miss some of the fastest winners entirely but fill nearly every loser) and the copier's result gets worse still — while the wallet's PnL page keeps looking excellent.
- **Lesson:** a genuinely profitable wallet can be a losing strategy to copy. The only way to know is to measure at *your* prices.

**Related:** → 1.12 Realistic expectations · → 8.15 Expected value & win-rate math · → 14.2 FOMO · → 18.1 Reality check · → 22.19 Latency · → 22.20 Mirroring exits · → 22.22 Copy-trade traps · → 22.24 Measuring your results

---

## Part summary — key takeaways

- "Smart money" means a wallet whose past record looks hard to explain by luck; it is a claim about history, not a forecast. Always ask whether the phrase is evidence, a tool tag or a social claim (22.1).
- Profits come from information, speed, access, capital, network or skill — and only skill and some research-based edge are transferable to a slower follower (22.1).
- With enough wallets, some will look brilliant by chance; demand large samples and consistency before believing any record (22.1, 22.6).
- Blockchains are pseudonymous, not anonymous: every trade, balance and funding link is public, but identity, motive and off-chain context are not (22.2).
- The first funding transaction and the difference between a swap and a transfer-in are two of the most useful things a beginner can learn to read (22.2, 22.6).
- Most wallets you meet are not "smart traders": they are devs, insiders, bundles, snipers, MEV/arbitrage bots, volume bots, KOLs, exchanges or system accounts. Classify before you interpret (22.3).
- Ask the copyability question for every wallet: could a human follower realistically get a similar entry and exit? (22.3, 22.8).
- Tracking (watching, alerts) and copying (mirroring trades) sit on a spectrum; more automation requires more evidence and brings more custody, crowding and farming risk (22.4).
- "Track widely, copy narrowly, exit independently" is the sensible default; sell alerts on your own holdings are the highest-value, lowest-risk use (22.4, 22.7).
- Tools derive their numbers from their own undisclosed methods; explorers are your ground truth, and labels are opinions to verify ⏳ (22.5).
- Never connect a wallet, sign anything or share a seed phrase to track wallets; use bookmarks and a separate email/Telegram to avoid phishing and linking (22.5, 22.7).
- On a wallet profile, read realised PnL before unrealised, check sample size and profit concentration, and remember that win rate ignores size and ROI ignores time and risk (22.6).
- Zero-cost allocations, transfers between wallets, stale prices on illiquid bags, mean-not-median hold times and cherry-picked windows are the most common ways a profile misleads (22.6).
- Your first watchlist should be small (5–15 wallets), written down with reasons, tiered, reviewed every 30 days, kept private — and paper-logged for weeks before you trade from it (22.7).
- Copiers get a later, worse, more crowded version of every trade; latency, other copiers, fees, exit asymmetry and adverse selection can turn a profitable wallet into a losing strategy for you (22.8).
- Measure any wallet at *your* realistic prices before copying it, and set a stop rule for copying as an activity (22.8).
- Not financial advice. UK reader: every copied disposal is a CGT event, and on-chain copy bots generally carry no FCA/FSCS protection ⏳.

## Quick-reference card

```
SMART MONEY — 6 EDGE SOURCES          TRANSFERABLE TO YOU?
  Information / Speed / Access        → No
  Capital / Network                   → Rarely
  Skill (research, reading flow)      → Partly — the only one worth following

WHAT YOU CAN SEE ON-CHAIN             WHAT YOU CAN'T
  balances, tokens, swaps, times        identity (unless linked), motives,
  funding source, counterparties        other wallets, CEX activity, deals

WALLET ZOO — COPY?                     INFO VALUE?
  dev / insider / bundle   No           High (their sells = warnings)
  sniper / MEV / arb bot   No           Low
  volume / wash bot        No           Flags fake activity
  whale / KOL              Rarely       Exits & attention
  genuine trader           Sometimes    High — but verify

PROFILE-PAGE CHECK (in this order)
  1 window ≥30d   2 realised > unrealised   3 tokens traded ≥ ~20–30
  4 profit concentration (top 1–3 tokens)   5 how winners were acquired
  6 typical entry mcap / hold / size        7 unsold losers
  8 verify 2–3 trades on explorer           9 tags LAST

METRIC TRAPS
  Realised PnL  → zero-cost transfers/allocations, fees excluded, USD vs SOL
  Unrealised    → illiquid bags, stale/dead-token prices
  Win rate      → ignores size; may skip unsold losers; bots inflate
  ROI           → tiny bases, turnover denominators, ignores time/risk
  Avg hold      → mean dragged by outliers; partial sells
  Buy/sell cnt  → split orders; transfers out ≠ sells

AUTOMATION LADDER
  0 study → 1 watch → 2 alerts (paper-log 2–4 wks) → 3 manual follow
  → 4 semi-auto (caps, burner wallet) → 5 full auto (rarely justified)

FIRST WATCHLIST
  one chain · 5–15 wallets · type + tier + reason + review date
  sell alerts on your holdings FIRST · blacklist bundlers/devs
  never click CA links in alerts · separate email/Telegram · keep private

THE COPIER'S TAX
  latency + other copiers + slippage + fees + exit lag + adverse selection
  → re-score wallet at YOUR prices; if negative, track only
```

**Related parts:** → [22 Part 2: Finding & Vetting Wallets](22-wallet-tracking-2-vetting.md) · → [22 Part 3: Copy-Trading Execution](22-wallet-tracking-3-copy-trading.md) · → [22 Part 4: Expert Systems](22-wallet-tracking-4-expert.md)
