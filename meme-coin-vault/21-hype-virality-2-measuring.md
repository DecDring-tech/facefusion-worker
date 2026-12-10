# 21 — Hype, Social Media & Virality · Part 2: 🟡 Reading & Measuring Hype

> Part 1 (21.1–21.8) explained *how* hype works. This part covers how to **measure it, check it and grade it**:
> how fast the conversation is growing, which tools to use (and their limits), how to tell real attention from bought
> attention, how to read a reply section by hand, what influencers actually do to price, how to spot the moment
> "normies" arrive, and how to score a meme and its ticker before you put a penny in.
> Everything here raises or lowers the odds. None of it predicts winners. **Not financial advice.** Run rug checks first (→ 6.15, 20.1–20.9).

### Contents
| Topic | Key output |
|---|---|
| [21.9 Measuring social velocity](#219--measuring-social-velocity-mentions-engagement-follower-growth) | Velocity log & divergence table |
| [21.10 Social tools ⏳](#2110--social-tools-x-search-operators-x-pro-kaito-lunarcrush-google-trends--tg-trackers-) | X search operator cookbook |
| [21.11 Organic vs manufactured hype](#2111--organic-vs-manufactured-hype-bots-engagement-farms--paid-raids) | Bot-vs-organic checklist |
| [21.12 Reading the replies](#2112--reading-the-replies-hand-sentiment-analysis) | 50-reply tally sheet |
| [21.13 Influencer & KOL tiers](#2113--influencer--kol-tiers-and-their-real-effect) | KOL tier table |
| [21.14 Mainstream crossover](#2114--mainstream-crossover-when-normies-arrive) | Normie-arrival dashboard |
| [21.15 Meme-quality scoring](#2115--meme-quality-scoring-art-name-lore--remixability) | Meme scoring rubric |
| [21.16 Tickers & names](#2116--tickers--names-what-makes-a-ticker-stick) | Ticker scoring rubric |
| [Part summary](#part-summary--key-takeaways) · [Quick-reference card](#quick-reference-card) | |

---

## 21.9 — Measuring social velocity: mentions, engagement, follower growth

**Level:** 🟡 Intermediate

**What it is:**
- **Social velocity** is how fast attention on a token or meme is *changing*, not how much attention it has. A coin with 200 posts an hour that had 20 an hour this morning has more velocity than one that has sat at 2,000 an hour all week.
- It has three layers. **Volume** is the raw count of mentions. **Velocity** is the rate of change of that count. **Acceleration** is whether the rate of change is itself speeding up or slowing down. Price tends to react most to the last two.
- The core inputs are **mentions** (posts containing the ticker, name or contract address), **unique authors** (how many *different* accounts are posting), **engagement** (likes, reposts, replies, quotes, bookmarks, views), and **follower growth** (of the token's own X account and Telegram group).
- **Unique authors** matters more than mentions. Fifty accounts posting four times each looks the same as 200 people posting once in a mention count, but only the second is a crowd.
- Velocity is always relative to something: the coin's own baseline, other coins in the same meta, and its market cap. Raw numbers without a baseline mean nothing.
- It overlaps with "social velocity" as an early-winner signal (→ 18.13) and the social moon signals in 20.15. This topic covers the *measurement method*, so you can produce those signals yourself rather than trusting a dashboard.

**What it's used for:**
- Spotting coins whose attention is **growing faster than their price**, which is the classic "under-priced attention" setup traders look for.
- Spotting coins whose price is rising **without** attention growing, which often means insiders, a whale or bots are pushing price and the crowd hasn't arrived (or never will).
- Timing exits. Velocity tends to peak *before* price on the way up and roll over *before* price on the way down, though not reliably enough to trade on alone.
- Comparing copycats of the same meme (→ 21.17–21.19). The version gaining unique authors fastest is often the one the market is choosing.
- Sizing. A coin with high, broad, organic velocity can justify a normal speculative size. A coin with narrow, spiky velocity justifies a tiny one or none (→ 8.2).

**How to use it:**
1. **Pick your search strings.** Use the cashtag (`$TICKER`), the plain name, and the full contract address (CA). Different crowds use different forms. Degens paste CAs, normies use the name.
2. **Take a baseline.** Before you judge anything, record the current numbers: posts in the last hour, unique authors in a sample of 50 posts, the token X account's followers, TG member count and number of people actually chatting.
3. **Re-sample at fixed intervals.** Every 15–30 minutes in a fast launch, every few hours for an older coin. Write the time and the numbers down. Memory of "it felt busier" is useless.
4. **Count unique authors by hand.** Scroll the X "Latest" tab for the search, note the first 50 posts and count how many distinct accounts posted them. Then note how many look like real people (→ 21.11 checklist).
5. **Compute simple ratios.** Mentions per hour now ÷ mentions per hour at baseline gives the velocity multiple. Unique authors ÷ mentions gives "breadth" (closer to 1 is healthier).
6. **Check engagement quality, not just totals.** Median likes per post matters more than the one viral post with 10k likes. One big post is a spark; many medium posts is a fire.
7. **Track follower growth on the token account and TG.** Note the *net* change and whether it came in a smooth curve or a sudden step. Steps of thousands in minutes usually mean bought followers (→ 21.11).
8. **Normalise against market cap.** A rough "attention per dollar" check: if two coins have similar unique-author counts but one is a fifth of the market cap, the cheaper one has more attention per dollar of valuation.
9. **Plot price and velocity together.** Even a hand-drawn sketch or a two-column spreadsheet works. You're looking for divergences (table below).
10. **Re-check after the next big price move.** Velocity that survives a 30–50% dip is far more meaningful than velocity that only exists on green candles.

| Pattern | What it often means | Typical response |
|---|---|---|
| Velocity rising, price flat | Attention building before buyers act | Investigate deeper. Still run rug checks |
| Velocity rising, price rising | Healthy momentum, or a coordinated campaign | Check breadth & bot share (21.11) |
| Velocity flat, price rising | Whale/insider push, wash volume, or thin liquidity | Treat with suspicion (→ 6.10) |
| Velocity falling, price rising | Late stage. Fewer new people, price still drifting up | Tighten risk, consider taking profit |
| Velocity spiking, price spiking, normies posting | Possible mania peak (→ 21.14, 21.8) | Plan exits, don't add |
| Velocity falling, price falling | Decay (→ 21.8) | Don't "buy the dip" on hope |

**Why it's good:**
- Attention is the only real fundamental of a meme coin (→ 7.1), so measuring its rate of change measures the thing that actually drives demand.
- It is mostly free. A browser, X search and a notes app are enough to produce a usable velocity log.
- Doing it by hand forces you to *look* at who is posting, which catches bot farms that automated dashboards count as real mentions.
- It works across metas. Whether the meta is dogs, cats, AI agents or politics, a growing crowd of distinct people is the common ingredient of the runs that have lasted.
- A written log protects you from your own bias. It is much harder to tell yourself "it's still growing" when your own numbers show mentions halving.

**Why it's bad / risks / limitations:**
- Every input can be faked. Mentions, likes, reposts, views, followers and TG members are all cheap to buy (→ 21.11, 9.9).
- X search is not a full count. Search results are filtered and ranked, and some posts (especially from low-quality or new accounts) may not show up at all ⏳. Treat counts as samples, not census data.
- Velocity is noisy at small numbers. Going from 3 posts an hour to 12 is "4x velocity" but may be one group chat waking up.
- Cross-platform blind spots. A coin can be exploding in a Chinese-language community, a TikTok niche or a private Telegram you can't see.
- It measures attention, not buyers. Plenty of viral memes have huge mention velocity from people who will never buy a token. Those people are watching a hippo, not a chart.
- By the time velocity is obvious to everyone with a dashboard, the early edge is usually gone.
- The same metric behaves differently by market-cap tier. A $50k coin can 10x on velocity that wouldn't move a $500M coin at all (→ 7.7).

**Expert notes:**
- Breadth beats volume. The strongest version of the signal is **rising unique authors from accounts that existed and posted about other things before this coin**. Those are hard to fake at scale.
- Watch the **second derivative**. Experienced traders care less whether mentions are up and more whether the increase is getting bigger each interval (acceleration) or smaller (deceleration). Deceleration while price is still rising is an early warning.
- Separate **"CA posts"** from **"meme posts"**. Posts that are just a contract address and a rocket emoji are trader chatter. Posts that are jokes, edits and art about the meme are culture. Rising culture posts is the better sign (→ 21.15).
- **Velocity relative to peers** helps more than absolute velocity. If every cat coin's mentions doubled because the cat meta is hot, your cat coin doubling is just beta.
- Engagement-to-follower ratio on the token's own account is a good honesty check. Healthy organic accounts commonly get likes in the low single-digit percent of followers on a good post (rule of thumb, varies a lot). 50k followers and 20 likes per post is a red flag.
- Views are the weakest metric. They are counted generously and inflated by bots and repeated impressions ⏳.
- Time-of-day matters. US evening and Asian morning sessions produce different baselines. Compare like-for-like hours, not 3 a.m. UK with 6 p.m. UK.
- Keep a **velocity log template** you reuse for every coin: time, price, market cap, mentions/hr, unique authors/50, % real-looking, TG members, TG active chatters, token X followers, notable posts. After 20 coins you'll have your own base rates.

**Real examples:**
- **MOODENG (Sept 2024):** the pygmy hippo at Thailand's Khao Kheow Open Zoo went viral on TikTok and Instagram well beyond crypto. Mention velocity about the *hippo* came from people with no interest in tokens, which created a wide pool of people who recognised the meme once the token appeared. The Solana token reportedly reached a market cap in the hundreds of millions within weeks (→ 13.15).
- **PNUT (Nov 2024):** after New York officials seized and euthanised Peanut the squirrel at the end of October 2024, outrage posts spread across mainstream and political X. Social velocity around the *story* was enormous before and after the token launched, and PNUT was listed on Binance in November 2024 (reported) (→ 13.15).
- **HAWK TUAH (Dec 2024):** the token had huge mention volume at launch because of the celebrity's existing fame, but the velocity was mostly trading chatter and then complaints. It collapsed by roughly 90%+ within hours of launch (reported) (→ 13.14). Volume without healthy breadth didn't save it.
- **Celebrity token wave (mid-2024):** many celebrity launches had massive initial mention spikes driven by the celebrity's own fan base. Most saw velocity drop sharply within days as fans lost interest, and prices followed (→ 7.11).
- **Hypothetical illustration (not a real coin):** a token shows mentions/hr rising 10 → 40 → 90 → 120 while price is flat. Unique authors per 50 posts stays at 12, and most accounts are under 30 days old. Velocity is real in count but fake in breadth. That is a probable paid raid, not organic growth.

**Related:** → 21.8 Hype lifecycle · → 21.10 Tools · → 21.11 Organic vs manufactured · → 18.13 Social velocity · → 20.15 Social moon signals · → 6.12 Social analysis · → 7.1 Attention economy

---

## 21.10 — Social tools: X search operators, X Pro, Kaito, LunarCrush, Google Trends & TG trackers ⏳

**Level:** 🟡 Intermediate

**What it is:**
- The toolkit for *measuring* hype rather than feeling it. It has a free core (X advanced search, X Lists, Google Trends) and optional paid or freemium layers (X Pro, Kaito, LunarCrush, Santiment, Telegram analytics sites, smart-follower scorers).
- **X advanced search operators** are special words you type into the X search bar to filter results by date, engagement, account, media type and more. They are the single most useful free tool for a meme trader ⏳.
- **X Pro** (formerly TweetDeck) is X's multi-column dashboard. Each column can be a live search, a List or a profile, so you can watch several searches update at once ⏳ (it has required a paid X Premium subscription since 2023).
- **Kaito** is a crypto-focused "mindshare" and search platform that measures how much of crypto X's conversation a project or narrative holds ⏳.
- **LunarCrush** is a social-analytics platform that scores assets on social and market data. Its best-known metrics are **Galaxy Score** (an asset's health compared with its own history), **AltRank** (a ranking combining social and market performance, lower is better) and **Social Dominance** (share of voice within its category, rolling 24 hours) ⏳.
- **Google Trends** shows relative search interest on a 0–100 scale (100 = peak interest in the chosen window), filterable by country, time and Google property (Web, YouTube, News).
- **Telegram trackers** such as TGStat and Telemetr ⏳ show public channel and group growth, post reach and mentions. Bots inside trading groups also post "trending" lists, many of which are paid placements.

**What it's used for:**
- Producing the velocity log from 21.9 quickly and repeatably.
- Finding **who** is talking about a coin first, which helps you judge whether the early crowd is organic, smart money, paid KOLs or bots.
- Checking claims. "Everyone is talking about X" can be tested in 60 seconds with a few searches.
- Building watchlists of accounts whose early posts have historically been worth noticing (→ 21.27 radar).
- Detecting the jump from crypto-native attention to mainstream attention via Google Trends and News (→ 21.14).

**How to use it:**
1. **Learn the core X operators** (cookbook below). Save the five or six searches you use most as saved searches or X Pro columns.
2. **Build X Lists** (private lists are allowed) of: trusted early callers, known paid shillers (so you can see when a campaign starts), meme creators/artists, news-breaking accounts, and on-chain sleuths. Lists are free and turn X into a curated feed.
3. **Set up X Pro columns** if you pay for Premium: one column per live search (`$TICKER`, CA fragment, meme name), one for your callers List, one for news.
4. **Use Kaito or LunarCrush for context, not entry signals.** Check whether a narrative's mindshare or social dominance is rising or fading across days, and compare your coin to peers.
5. **Use Google Trends for crossover.** Compare the meme's name (not the ticker) against a known reference term in the UK and worldwide over 7 days. Rising "Web" and "YouTube" interest suggests mainstream reach.
6. **Use Telegram trackers to sanity-check group size.** Compare member count with views per post and messages per hour. A 40k-member group whose pinned post has 900 views is mostly dead or bought.
7. **Cross-check every tool against your own eyes.** Open 10 of the posts a dashboard counts and look at the accounts (→ 21.11). If they're bots, the dashboard number is inflated.
8. **Log tool readings in the same velocity sheet** so you can see whether tools and hand counts agree over time.

**X advanced search cookbook ⏳** (operators are unofficial in parts and X changes them without notice. Test each one before relying on it):

| Goal | Example query | Notes |
|---|---|---|
| Ticker posts with real traction since a date | `"$TICKER" min_faves:50 since:2026-12-01` | `min_faves` = minimum likes. Raise to 200+ for big coins |
| Original posts only (no replies) | `"$TICKER" -filter:replies` | Cuts reply spam. Good for finding who started a wave |
| Only replies (to study bots/raids) | `"$TICKER" filter:replies` | Pair with 21.12 hand sentiment |
| Exclude reposts | `"$TICKER" -filter:nativeretweets` | Behaviour varies ⏳ |
| Posts with images/video (meme production) | `"$TICKER" filter:media` or `filter:images` / `filter:native_video` | Rising art/video share is a culture signal (21.15) |
| Posts containing links | `"$TICKER" filter:links` | Shill posts often carry links. Scam links too |
| Contract address mentions | paste the **full** CA in quotes | X matches whole words, so a partial CA usually finds nothing ⏳ |
| Posts in a date window | `"moo deng" since:2024-09-01 until:2024-09-15` | Dates are YYYY-MM-DD (UTC) |
| Within last N hours | `"$TICKER" within_time:2h` | Unofficial, may stop working ⏳ |
| Minimum reposts / replies | `min_retweets:20` · `min_replies:10` | High replies + low likes can signal a reply raid |
| From / to / mentioning an account | `from:handle` · `to:handle` · `@handle` | Check what a KOL posted before and after a pump |
| Only accounts you follow | `"$TICKER" filter:follows` | Quick "is my curated crowd talking about it?" check |
| Language | `"$TICKER" lang:ja` | Spot non-English waves |
| Exclude noise words | `"$TICKER" -giveaway -airdrop -presale` | Cuts many scam and farm posts |
| Either term | `("$PNUT" OR "peanut squirrel")` | Use capital OR |
| Premium/blue-tick accounts only | `"$TICKER" filter:blue_verified` | Blue ticks are paid, not trusted ⏳ |
| Posts linking a site | `url:pump.fun "$TICKER"` | Finds launch-page shares |

**Why it's good:**
- The core toolkit (X search, Lists, Google Trends) is free and good enough for most decisions.
- Operators let you go back in time. You can check exactly who posted first and how engagement built, which is how sleuths expose paid campaigns.
- Aggregators like Kaito and LunarCrush give cross-coin context you can't easily build alone, such as which narratives are gaining share this week.
- Google Trends is hard for crypto insiders to fake at scale and reflects real search behaviour from ordinary people.
- Lists and X Pro columns cut the algorithmic "For You" feed out of your research, which is designed for engagement, not accuracy.

**Why it's bad / risks / limitations:**
- ⏳ **Tools change constantly.** In January 2026 X revoked API access for apps that reward users for posting ("InfoFi"), citing AI slop and reply spam. Kaito said it would sunset its "Yaps" posting-rewards product and incentivised leaderboards, and Cookie shut down its "Snaps" creator campaigns (reported). Kaito said its Pro, API and other products were unaffected. Any "mindshare" data from before that date was partly shaped by paid posting incentives.
- Mindshare and social scores are **proprietary formulas**. You don't know exactly what they weight, and they can't tell you whether attention is organic.
- Paid "trending" lists (Telegram bots, DexScreener boosts, some aggregator widgets) are advertising, not measurement (→ 11.10).
- X search silently filters low-quality content, and results can differ between logged-in accounts and over time ⏳. Two people running the same query may see different counts.
- Google Trends is **relative**, not absolute. 100 means "the peak in this window", not "a lot". Small terms are also rounded to 0 and can look dead.
- Telegram member counts can be bought. Views per post are better but can also be botted.
- Tool overload is a real risk. Ten dashboards showing green is not ten independent signals. They mostly read the same underlying X data.

**Expert notes:**
- The highest-value free combination is **`-filter:replies` + `min_faves` + a date range**. It shows the original posts that actually got traction, in order, which tells you who seeded the wave.
- Run the same search with `filter:follows` against your curated account. If none of your trusted accounts mention a coin that "everyone" is talking about, find out who *is* talking.
- Searching the **full CA** rather than the ticker cuts through ticker wars (→ 21.22), because tickers are shared by dozens of tokens and CAs are unique.
- In Google Trends, compare the meme term in **"YouTube Search"** as well as Web. Meme culture often shows up on YouTube and TikTok before Google Web.
- Kaito-style mindshare is most useful as a **narrative-level** signal (is the AI-agent meta growing or shrinking?) and least useful for tiny new coins it barely tracks.
- ⏳ X launched **Smart Cashtags** (in-timeline price data linking a cashtag to a specific asset or contract) on iPhone in the US and Canada around April 2026, with wider rollout planned (reported). Check whether it's available in the UK and whether it resolves the right contract. A cashtag card pointing to the wrong token is a new phishing vector (→ 21.25).
- ⏳ X's **"About this account"** panel (rolled out late 2025, reported) can show when an account joined, how many times it has changed its username and a country/region. Renamed, recently created or region-mismatched accounts are classic bot and impersonator traits.
- Use AI summarisers (including Grok on X) only as a starting point. They summarise whatever is loudest, which includes bot spam, and can confidently describe a coin's "community" that is mostly fake.

**Real examples:**
- **January 2026 InfoFi ban:** after X's API policy change, the KAITO token reportedly fell roughly 15–20% and COOKIE roughly 15% within hours. Users widely welcomed the reduction in AI-generated reply spam (reported by The Block, Decrypt and others). This is a clear case of a measurement tool's data depending on platform policy ⏳.
- **TweetDeck → X Pro (2023):** the free multi-column tool many crypto traders depended on was renamed and moved behind the paid Premium tier, a reminder that free tooling can disappear overnight ⏳.
- **Kekius Maximus (Dec 2024–Jan 2025):** Elon Musk changed his X display name to "Kekius Maximus" around New Year 2024/25, and tokens with that name spiked sharply (reported several hundred percent) before falling when he changed the name back. A `from:elonmusk` search plus a `since:` filter is how traders checked the exact timing of each change against price.
- **MOODENG:** Google Trends interest in "Moo Deng" rose sharply in September 2024 well beyond crypto searches, which was visible evidence of mainstream reach that crypto-only dashboards couldn't show.

**Related:** → 21.9 Velocity · → 21.11 Bots · → 21.27 Viral-event radar · → 6.12 Social analysis · → 11.3 X · → 11.4 Telegram · → 11.10 DexScreener boosts

---

## 21.11 — Organic vs manufactured hype: bots, engagement farms & paid raids

**Level:** 🟡 Intermediate

**What it is:**
- **Organic hype** is attention that people give freely because they find the meme funny, the story moving, or the trade interesting. Nobody paid them, and they would have posted anyway.
- **Manufactured hype** is attention that was bought, scripted or automated to *look* organic. It exists to pull in buyers so the people behind it can sell to them.
- **Bots** are automated or semi-automated accounts that post, reply, like and repost on command. Many now use AI to write varied, plausible text, so the old "identical spam" tell is less reliable ⏳.
- **Engagement farms** are groups or services that sell likes, reposts, replies, views, followers and Telegram members in bulk. Some are bot networks. Others are low-paid humans working through many accounts.
- **Paid raids** are coordinated swarms (often organised in Telegram "raid" groups with raid bots that post a target link and a checklist) that flood a post's replies, quote-posts and likes at the same moment so it looks viral (→ 11.6 explains raids from the community side).
- **Undisclosed paid promotion** is a KOL or influencer posting about a coin they were paid in cash or tokens to promote, without saying so (→ 21.13, 11.7). In the UK, promoting cryptoassets without following the FCA financial-promotion rules can be a criminal offence ⏳. In the US, the SEC and FTC have acted against undisclosed paid crypto promotion (→ 21.31).
- This topic teaches **detection only**. Buying bots, running raids for a token you hold or paying undisclosed promoters is market manipulation in spirit and often illegal in practice. The vault does not help with it (→ 11.13).

**What it's used for:**
- Avoiding being exit liquidity. Manufactured hype is very often timed with insider selling.
- Discounting your velocity numbers (→ 21.9). If 60% of mentions are bots, the real velocity is 40% of what the counter shows.
- Telling a coordinated-but-genuine community (a real fan base raiding together) from a bought campaign. Both look loud, and only one has people who will hold.
- Identifying the shill accounts and KOLs who repeatedly promote rugs, so you can mute them or treat their posts as a warning.
- Building the habit of checking *who* is posting before reacting to *how much* is being posted.

**How to use it:** the **bot-vs-organic detection checklist** below. Sample at least 30–50 posts or replies. Score each account, then look at the whole crowd.

*Account-level checks (per account):*
1. **Account age:** created in the last 30–90 days, especially in a batch of the same month, is a strong bot/farm tell. Check the join date on the profile or ⏳ "About this account".
2. **Handle pattern:** auto-generated handles (name followed by 6–8 digits), random letter strings, or near-copies of a famous account's handle.
3. **Username history:** multiple username changes, or an old account renamed to the token's name. Bought or recycled accounts often keep old followers from an unrelated niche ⏳.
4. **Profile picture:** AI-generated faces (odd earrings, melted backgrounds, perfect symmetry), stolen photos (reverse-image search them), or the same NFT/meme avatar across many accounts.
5. **Bio:** generic crypto phrases ("Web3 enthusiast | 100x hunter | NFA"), lots of rocket emojis, a link to a "signals" Telegram, or nothing at all.
6. **Follower/following ratio:** following thousands, followed by a handful, or a big follower count with near-zero engagement on their own posts.
7. **Post history:** scroll back. Only ever posting about tokens, only replies (no original posts), sudden topic switch from a different language or niche, or a gap of months followed by intense crypto posting.
8. **Cadence:** posting around the clock with no sleep pattern, or dozens of replies within a few minutes on different coins.
9. **Region/language mismatch:** English-language "fans" whose earlier posts are all in another language, or ⏳ an "About this account" region that doesn't fit the claimed identity.
10. **Paid badge used as camouflage:** a blue tick only means a paid subscription. Bot farms buy Premium for reply priority ⏳.

*Content-level checks (per post/reply):*
11. **Copy-paste or template wording:** the same phrases, emoji sequence or hashtag order across many accounts. AI-varied text often still shares the same *structure* ("This is the next 100x 🚀 Dev is based, community strong, chart looks 🔥").
12. **Generic text that could fit any coin:** "LFG", "Huge potential", "Gem alert", "Early" with no reference to the actual meme. Real fans reference the joke, the lore or the art.
13. **Irrelevant GIFs and images:** stock rocket/moon GIFs repeated across replies, rather than original edits of the meme.
14. **Link drops:** replies pushing a "presale", "airdrop claim" or Telegram link. Often scam layers on top of the hype (→ 9.11).
15. **Reply timing:** dozens of replies landing within the first one or two minutes of a post, many from accounts that don't follow the poster.

*Crowd-level checks (the whole sample):*
16. **Ratio of likes to replies to reposts:** organic viral posts usually get many more likes than replies. A post with 300 replies and 150 likes is often a reply raid.
17. **Views versus engagement:** huge view counts with tiny engagement, or tiny views with hundreds of likes, both suggest purchased metrics.
18. **Unique author share:** count distinct accounts in 50 mentions (→ 21.9). Low breadth plus heavy repetition means a small group is pretending to be a crowd.
19. **Synchronised timing:** many KOLs or accounts posting about the same coin within the same 10–60 minutes, especially with similar wording or the same chart screenshot, points to a paid campaign.
20. **Follower spikes:** a step of thousands of new followers on the token account or Telegram within minutes, rather than a curve, usually means a purchase. Telegram trackers show join history for public groups ⏳.
21. **Telegram activity ratio:** members vs people actually chatting. A 20k group with the same 15 accounts talking is mostly ghosts.
22. **Absence of independent creation:** no fan art, no video edits, no jokes from outsiders, only CA posts and shills. Real hype produces culture (→ 21.15).
23. **Cross-check against on-chain:** heavy social plus flat or falling holder count, or a few wallets doing most buying, means the social is decoration (→ 6.6, 6.7, 6.10).

*Scoring:* mark each sampled account 0 (looks real), 1 (unsure) or 2 (looks bot/farm/paid). If more than about a third score 2, treat the hype as mainly manufactured. This is a rule of thumb from experience, not a tested threshold.

**Why it's good:**
- It protects you from the most common trap in meme coins: buying because "everyone is talking about it" when "everyone" is a few hundred bought accounts.
- The checks need no paid tools. A profile visit and five minutes of scrolling catch most cheap campaigns.
- It sharpens your velocity measurement. Discounting bots gives you a more honest picture of real demand.
- Over time you build a personal blacklist of accounts and KOLs who keep showing up in manufactured campaigns, which is a durable edge.
- It also helps you spot the *genuinely* organic coins. A coin that passes these checks is rarer, and the market tends to reward that rarity.

**Why it's bad / risks / limitations:**
- Sophisticated operators use aged accounts, real human farm workers and AI-written varied replies, which pass many of the account-level checks ⏳.
- Real communities also raid. A genuine fan base coordinating in a Telegram group can look like a paid raid, so raids alone aren't proof of fraud.
- New real users look like bots. Plenty of honest newcomers have new accounts, default avatars and only crypto posts.
- Organic hype can sit on top of a rug. A coin can have a real, delighted community and still have a dev who dumps (→ 20.1–20.9).
- Manufactured hype sometimes works for a while. Bought attention can ignite real attention and push a coin higher before the insiders exit, so "it's botted" isn't a short signal.
- Sampling bias. If you only look at the top replies, you see what X's ranking shows you, which may hide bots or hide real users ⏳.

**Expert notes:**
- The best single tell is **pre-existing reputation outside the coin**. Accounts with a history of posts, friends and arguments about other topics are expensive to fake at scale.
- Look at **who replies to the replies**. Organic threads have back-and-forth disagreement. Bot threads are a list of one-way cheerleading with no conversation.
- **Paid KOL waves have a timestamp signature**: posts appear in a tight window, usually shortly after a wallet linked to the promoter (or the dev) bought. On-chain sleuths regularly line up KOL post times with wallet buys (→ 6.14, 21.13).
- **AI reply spam** became so heavy through 2025 that X itself cited "AI slop & reply spam" when cutting off posting-reward apps in January 2026 (reported) ⏳. Expect the tells to keep shifting, and update this checklist.
- **"Engagement pods"** (groups of real accounts who agree to like and reply to each other's posts) produce real-looking engagement that is still not independent interest. The tell is the *same set* of accounts in every thread.
- Check **quote-posts**, not just replies. Organic hype generates quote-posts with original jokes and opinions. Farms rarely bother with quotes because they're slower to fake well.
- Deepfake endorsements (fake video of a celebrity "announcing" a coin) are a manufactured-hype category of their own and are covered in 21.30 ⏳.

**Real examples:**
- **LIBRA (Feb 2025):** Argentina's President Javier Milei posted about the token, and it ran to a multi-billion-dollar market cap within hours before collapsing (reported). The "endorsement" drove real organic panic-buying, but on-chain analysts reported that insider-linked wallets extracted large sums. It is a reminder that real attention and manipulation can coexist (→ 13.11).
- **Celebrity token wave (mid-2024):** several celebrity launches drew accusations of coordinated KOL promotion and insider allocations. Sleuths compared promoter post times with wallet activity (reported, details vary by token) (→ 7.11).
- **Kim Kardashian & EthereumMax (2022):** the SEC charged her with promoting a crypto token on Instagram without disclosing the $250,000 payment, and she agreed to pay roughly $1.26 million (SEC, Oct 2022). It is the best-known example of an undisclosed paid crypto promotion being punished.
- **InfoFi era (2024 to Jan 2026):** posting-reward leaderboards produced huge volumes of AI-written "engagement" on crypto X. Much of the "mindshare" from that period reflected rewards rather than organic interest, which X's January 2026 ban acknowledged (reported) ⏳.
- **Hypothetical illustration:** a new token's launch post gets 400 replies in 3 minutes, 180 likes, mostly from accounts created the same month with digit-suffix handles, all ending in 🚀. It scores high on items 1, 2, 11, 15 and 16, which strongly suggests a paid raid.

**Related:** → 9.9 Fake socials, bots & paid shills · → 11.6 Raids & engagement farming · → 11.7 KOL marketing · → 11.13 Ethics & disclosure · → 21.13 KOL tiers · → 21.30 Manipulation & AI hype · → 21.31 Ethics & law

---

## 21.12 — Reading the replies: hand sentiment analysis

**Level:** 🟡 Intermediate

**What it is:**
- **Hand sentiment analysis** means reading and categorising a sample of replies, quote-posts and Telegram messages yourself, rather than trusting an automated "bullish/bearish" score.
- The reply section is where the crowd's real mood shows. The main post is what someone *wants* you to think. The replies show what people actually think, fear and ask.
- It goes beyond positive vs negative. Useful categories include **excitement**, **memes/creativity**, **questions**, **doubt/FUD**, **complaints/losses**, **scam warnings**, **bot/shill spam** and **off-topic**.
- The *mix* and the *change in mix* over time carry the information. A reply section shifting from "how do I buy?" to "dev sold?" tells you more than any single number.
- It complements automated sentiment tools, which struggle with sarcasm, irony and slang, all of which crypto replies are full of (→ 15 glossary for slang).

**What it's used for:**
- Gauging where a coin sits in the hype lifecycle (→ 21.8): ignition replies sound different from mania replies, and both sound different from decay replies.
- Catching problems early. Complaints about failed sells, tax changes, a dev wallet moving, or a copycat confusion often appear in replies before they show in the chart.
- Measuring how real the community is (→ 21.11). Real communities argue, joke and ask specific questions.
- Judging whether newcomers are arriving (→ 21.14). Beginner questions are a sign of fresh buyers, for better or worse.
- Checking a KOL's audience. If a KOL's replies are full of "you dumped on us last time", that's information about the KOL (→ 21.13).

**How to use it:**
1. **Pick the posts to read.** The token's own latest posts, the top 3 posts about the coin by likes in the last 24 hours (`"$TICKER" min_faves:100 -filter:replies`), and one or two big KOL posts about it.
2. **Switch reply sorting** if X lets you (e.g. to most recent) ⏳ so you're not only seeing the replies X chooses to rank highest.
3. **Sample 50 replies** across those posts. Skip none, including spam. Spam share is part of the data.
4. **Tag each reply** with one category using the tally sheet below.
5. **Note specifics.** Write down any concrete claims ("dev wallet sold 3%", "can't sell", "CEX listing tomorrow") so you can verify them on-chain or via official sources.
6. **Score the mix.** Calculate the share of each category, then compute a rough **real-sentiment ratio**: (excitement + memes + good questions) ÷ (doubt + complaints + scam warnings), using only replies you didn't tag as bots.
7. **Repeat later.** Re-run the same 50-reply sample a few hours or a day later. The *shift* matters more than the level.
8. **Check Telegram the same way.** Read the last 100 messages in the main group. Note how admins handle hard questions: honest answers, silence, or bans.
9. **Cross-check claims on-chain** before acting on any of them (→ 6.4–6.9). Replies are full of rumours, deliberate FUD from competitors and deliberate pumping.

| Category | Example tone (paraphrased) | Generally healthier when… |
|---|---|---|
| Excitement | "This is the one" | Present but not the only thing |
| Memes / creativity | Original edits, jokes about the meme's lore | Rising over time |
| Good questions | "Is the CA the one on the zoo's post?", "Is LP burned?" | Present, answered honestly |
| Newbie questions | "How do I buy this?", "What's Phantom?" | Early-to-mid stage = fresh buyers. Very heavy = late mania (21.14) |
| Doubt / FUD | "Top 10 hold 40%", "Copycat of the real one" | Specific and answered with evidence |
| Complaints / losses | "Down 80%", "Can't sell", "Dev sold" | Rare, and not clustered in time |
| Scam warnings | "Fake CA in this reply", "Impersonator account" | Rare. Many = active phishing around the coin |
| Bot / shill spam | "100x gem 🚀🚀", link drops | Low share (21.11) |
| Off-topic | Unrelated promos | Low share |

**Why it's good:**
- It's free, fast (10–15 minutes) and works for any coin on any platform.
- It catches nuance that tools miss: sarcasm ("great, another 90% candle 🙂"), inside jokes, regional slang and irony.
- Specific complaints are often the earliest warning of a rug, honeypot or dev sell (→ 20.1–20.9).
- Reading replies trains your intuition. After a few dozen coins you'll recognise the "sound" of each lifecycle stage.
- It gives you something to verify. Concrete claims in replies are leads you can check on-chain.

**Why it's bad / risks / limitations:**
- Small samples are noisy. Fifty replies can be dominated by one group chat or one raid.
- Reply ranking is controlled by X's algorithm, which tends to boost paid-subscriber replies and may hide others ⏳. What you see first isn't a random sample.
- Admins delete negative messages in Telegram. A clean, all-positive group is often *censored*, not happy.
- FUD can be deliberate. Holders of a rival copycat may flood replies with "this is the fake one" to steer buyers (→ 21.22).
- Positive sentiment doesn't stop a dump. Peak euphoria in replies has often coincided with local tops, because everyone who wanted to buy already has.
- You bring your own bias. If you hold the coin you'll read doubt as "FUD" and excitement as "community". Have a rule for each category and stick to it.

**Expert notes:**
- The most useful single shift is **from "how/where do I buy" to "why is it dumping/can I sell"**. That flip often marks the turn from ignition/mania to decay.
- **Specific doubt is a good sign** when it's answered well. A community that answers "who holds the supply?" with a Bubblemaps link is healthier than one that answers with "FUD, ser" (→ 6.7).
- Watch the **ratio of "sold" to "bought" bragging**. Lots of "took profits at 5x, riding the rest" posts mean experienced holders are de-risking, which caps upside in the short term.
- **Absence of complaints after a 50% dip** is unusual and suggests either strong conviction or heavy moderation. Telegram moderation logs and ban complaints on X tell you which.
- Look at **quote-post sentiment** separately. Quote-posts are where critics, sleuths and comedians speak. Replies are where fans and bots speak.
- **Language shifts** carry information: a wave of replies in a new language often means a new regional community (or a new regional shill campaign) has arrived.
- When the subject of a meme (a person, a zoo, an artist) replies or is quoted in replies, read *their* tone carefully. Their attitude can make or break the token (→ 21.20).
- Keep your tally sheets. Comparing your own reply-mix notes with what price did next is how you learn which categories actually mattered for your style of trading.

**Real examples:**
- **CHILLGUY (Nov 2024):** replies and quote-posts shifted sharply after the artist behind the "Just a Chill Guy" character, Phillip Banks, publicly objected to the token and said he would act on his copyright (reported). The token's price fell steeply around that time. Reading the creator's own posts and the reply reaction would have flagged the risk (→ 21.20).
- **HAWK TUAH (Dec 2024):** reply sections moved within hours from excitement to complaints about the crash and accusations of insider selling, followed by lawsuits from buyers (reported) (→ 13.14).
- **TRUMP (Jan 2025):** replies around launch included large numbers of beginners asking how to buy on Solana, alongside many people questioning whether the account had been hacked, before the launch was confirmed via other Trump channels (reported). Heavy beginner questions were consistent with the mainstream crossover covered in 21.14.
- **Hypothetical illustration:** Day 1 tally on 50 replies is 14 excitement, 9 memes, 8 newbie questions, 4 doubt, 1 complaint and 14 bot. Day 3 is 6 excitement, 2 memes, 1 newbie question, 9 doubt, 12 complaints and 20 bot. The real-sentiment ratio fell from 31:5 to 9:21. That shift, more than the price, signals decay.

**Related:** → 21.8 Hype lifecycle · → 21.11 Organic vs manufactured · → 21.14 Mainstream crossover · → 6.12 Social analysis · → 14.7 Cognitive biases · → 21.20 Source acknowledgement

---

## 21.13 — Influencer & KOL tiers and their real effect

**Level:** 🟡 Intermediate

**What it is:**
- A **KOL** ("key opinion leader") is any account whose posts can move attention and money. In meme coins this includes crypto traders, Telegram "callers", YouTubers, TikTokers, meme artists, on-chain sleuths and, occasionally, mainstream celebrities and politicians.
- KOLs are usually grouped by reach into **tiers**. Follower count is the rough proxy, but *engagement from real buyers* is what actually matters.
- There are also **types**, which cut across tiers: **traders/callers** (post entries, sometimes with wallets visible), **culture accounts** (memes, art, commentary), **sleuths/researchers** (expose scams), **news accounts** (break stories fast), and **outsiders** (celebrities, founders, politicians whose posts move coins without them being "crypto" people).
- Many KOLs are paid by projects in cash, tokens or cheap early allocations. Disclosure is inconsistent, and undisclosed paid promotion can break UK and US rules (→ 12.11, 21.31) ⏳.
- The **real effect** of a KOL post is the net buying it causes after accounting for front-running (people who knew the post was coming), the KOL's own selling, and followers who buy late.

| Tier (rough) | Typical reach | Typical effect on a small meme | Common pitfalls |
|---|---|---|---|
| Nano | Under ~5k followers | Small, local. Can matter on sub-$100k coins | Often part of paid "bundles" of many small accounts |
| Micro | ~5k–50k | Noticeable on sub-$1M coins, especially callers with active TGs | Frequent undisclosed paid posts, buy-before-post |
| Mid | ~50k–250k | Can start a wave on sub-$10M coins | Paid campaigns often synchronised across several mids |
| Macro | ~250k–1M+ | Can move a mid-cap meme for hours | Followers are crowded. Late buyers often provide exit liquidity |
| Mega / outsider | Millions, often non-crypto | Can create a market in minutes (DOGE, LIBRA, KEKIUS) | Effect fades fast. Fake/hacked accounts and impersonators |

*Follower bands are rough conventions used in influencer marketing, not fixed definitions, and bought followers distort them.*

**What it's used for:**
- Understanding *why* a coin just moved. Often the answer is "a mid-tier caller posted it 10 minutes ago".
- Separating KOL-driven spikes (short-lived unless organic demand follows) from broad organic growth (→ 21.9, 21.11).
- Building a track record list. Over time you learn which accounts' early posts are worth investigating and which are a sign to stay away.
- Spotting coordinated paid campaigns: many KOLs posting the same coin at the same time is a classic sign (→ 6.12).
- Judging an exit. When macro and mega accounts are only *now* talking about a coin you bought early, the crowd they bring is often the last wave (→ 21.14).

**How to use it:**
1. **Note who posted first.** Use `"$TICKER" -filter:replies since:<launch date>` sorted by time. The first credible accounts tell you whether this started organically or as a campaign.
2. **Check the KOL's own timing.** Look up the token's early buyers on a terminal or explorer and see whether wallets publicly linked to the KOL bought before the post (→ 6.14). Many KOLs' wallets are labelled on GMGN-style trackers or Arkham ⏳.
3. **Check their track record.** Use `from:handle "$"` or `from:handle CA` to scroll their past calls. Count how many went to near zero within a month. Be honest about survivorship: they delete losers.
4. **Read their replies** (→ 21.12). Repeated "you dumped on us" complaints are evidence.
5. **Look for disclosure.** "#ad", "paid partnership", "I hold this" or "I was given tokens" is a minimum standard. No disclosure on an obvious campaign is a red flag about both the KOL and the project.
6. **Measure the actual effect.** Note price, volume and holder count at the post time and 15 min, 1 h and 6 h after. Many KOL spikes fully round-trip within hours.
7. **Never buy *because of* a single KOL post.** Treat it as a reason to research, then run your normal checks. If you're reading the post, the KOL's inner circle almost certainly saw it earlier.
8. **Mute or list-sort.** Put repeat rug promoters in a private "warning" List. When they post a coin, that's a data point against it.

**Why it's good:**
- KOL activity is one of the most visible drivers of short-term meme price action, so understanding it explains a lot of chart moves.
- Some KOLs genuinely add value: sleuths expose scams, culture accounts amplify real memes, and a few traders share honest reasoning with visible wallets.
- Track-record lists are a cheap, durable research asset.
- Knowing the tiers helps you size expectations. A nano-caller post shouldn't make you expect a 10x on a $5M coin.
- Outsider posts (mega tier) are rare but powerful, and recognising them quickly is part of the news-to-coin pipeline (→ 21.6).

**Why it's bad / risks / limitations:**
- **Front-running is common.** On-chain investigations have repeatedly shown wallets buying shortly before promotional posts and selling into the followers who arrive afterwards (reported across many tokens).
- **Undisclosed payment is common** and hard to prove from the outside. Projects pay in tokens with vesting or cheap allocations, which give the KOL an incentive to pump and dump.
- **Track records are curated.** Deleted posts, multiple accounts and "I only said it was interesting" make honest evaluation difficult.
- **Followers ≠ buyers.** Some large accounts have audiences of other bots or of people who never trade.
- **Impersonation and hacked accounts.** Fake versions of big KOLs (and hacked real accounts) post scam CAs regularly (→ 9.10, 2.11).
- **Herding.** Mid and macro KOLs often follow each other, so ten KOLs on one coin may be one idea repeated ten times, not ten independent opinions.
- **Legal exposure** for the KOL and sometimes for projects (→ 12.11). Buyers who rely on illegal promotion have little recourse in practice.

**Expert notes:**
- The best KOL signal is often a **culture account or artist** organically engaging with a meme before any token exists, rather than a caller posting a CA.
- **"Bundled" KOL campaigns** use many nano/micro accounts instead of one big one. It's cheaper and harder to spot. The tell is many small accounts posting within the same hour with similar framing.
- **Caller Telegram channels** often move price before the same KOL's X post. If you only watch X you are usually second wave or later.
- A KOL **saying they sold** is rare and valuable information. A KOL going quiet on a coin they used to post daily is a softer version of the same thing.
- **Outsider effects decay fastest.** Mega-tier outsiders aren't trading the coin and don't defend it. The spike depends entirely on whether a real community forms afterwards (→ 21.18–21.21).
- **Sleuths are KOLs too.** A credible investigator posting that a coin is linked to a known rugger can cause a crash. Watch them as part of your exit radar.
- Treat any **"I'm not paid, I just love this project"** post from an account that posts a different coin each day with extra suspicion.
- UK readers: the FCA financial-promotion rules for cryptoassets (in force since October 2023) apply to promotions communicated to UK consumers, including by influencers. The FCA has publicly warned finfluencers that unlawful promotion can be a criminal offence ⏳ (→ 12.7, 12.11, 21.31).

**Real examples:**
- **Elon Musk & DOGE:** Musk's posts about Dogecoin from 2019 to 2023 repeatedly coincided with sharp price moves, including a jump of roughly 20–30% in April 2023 when Twitter's logo was briefly changed to the Doge image (reported). This is the archetype of the mega/outsider effect (→ 13.1).
- **Floki (2021):** Musk's 2021 posts about his Shiba Inu puppy, named Floki, coincided with spikes in tokens named after the dog (reported). Several copycats appeared within days.
- **Kekius Maximus (Dec 2024–Jan 2025):** the "Kekius Maximus" X name change by Musk sent same-name tokens up sharply and they fell back once he changed his name again (reported). Most buyers of those tokens had no relationship with Musk at all.
- **Ansem & WIF (late 2023–2024):** the trader Ansem (blknoiz06) was among the best-known public backers of dogwifhat during its early rise and was widely credited in crypto media with helping its momentum (reported) (→ 13.5).
- **Murad & SPX6900 (2024):** Murad Mahmudov's "memecoin supercycle" talk at Token2049 in September 2024 and his public backing of SPX6900 and other memes were widely covered. He became one of the most-discussed meme KOLs of that cycle (reported).
- **Kim Kardashian & EthereumMax (2022):** the SEC settlement for undisclosed paid promotion, roughly $1.26 million, remains the most-cited example of KOL legal risk (→ 21.11).
- **LIBRA (Feb 2025):** a head of state acting as an "outsider KOL" created one of the most dramatic spikes and collapses of the period (reported) (→ 13.11).

**Related:** → 7.8 KOLs & influencers · → 11.7 KOL marketing · → 12.11 Legal risk for promoters · → 21.5 The tweet effect · → 21.11 Paid raids · → 21.31 Ethics & law · → 6.14 Wallet tracking

---

## 21.14 — Mainstream crossover: when normies arrive

**Level:** 🟡 Intermediate

**What it is:**
- **Mainstream crossover** is the point where a meme coin's attention spreads beyond the crypto-native crowd ("the trenches") to ordinary people who don't normally trade on-chain tokens, often called **normies** in crypto slang (→ 15).
- It usually happens through one of three doors: the **meme itself** is already mainstream (a viral animal, a celebrity, a political figure), **mainstream media** covers the price action ("this joke coin made people millionaires"), or **easy access** arrives (a major exchange or retail app lists it).
- Crossover brings the biggest new pool of buyers a meme coin can get. It also tends to bring the least experienced buyers, at the highest prices.
- In lifecycle terms (→ 21.8), crossover is the fuel for **mania**. It can also be the last fuel before the **peak**.
- The old market folklore of the "shoeshine boy giving stock tips" (a story told about 1929) captures the idea: when people who never discuss markets start giving tips, the pool of new buyers may be nearly exhausted.

**What it's used for:**
- Estimating how much new demand is left. A coin before crossover has a huge untapped buyer pool. A coin at peak crossover may have none left.
- Planning exits. Many experienced traders scale out into crossover attention rather than buying it.
- Understanding the "marginal buyer" question (→ 6.13): who is going to buy after you?
- Recognising mania, including in your own social circle, so you don't mistake mass excitement for a reason to add.

**How to use it:** watch the **normie-arrival dashboard**, a set of signals you check together.
1. **Google Trends** for the meme name and for "how to buy [coin]" in the UK and worldwide (→ 21.10). A steep rise in "how to buy" searches is one of the clearest crossover signals.
2. **App store rankings** for wallets and exchanges (Phantom, Coinbase, Moonshot-style apps, etc.) ⏳. Crypto apps jumping into overall top charts has coincided with retail waves.
3. **Mainstream news coverage**: BBC, national papers, TV and big non-crypto YouTubers covering the *token* (not just the meme). Coverage of the price, the "millionaire" stories and the "how to buy" explainer are late signs.
4. **TikTok/Instagram "how to buy" videos** from creators who don't normally post about crypto.
5. **Beginner questions in replies and TG** ("what's a wallet?", "is Phantom safe?", "why can't I find it on Revolut?") rising as a share of replies (→ 21.12).
6. **Retail-app listings** (large CEXs and broker apps) ⏳. Listings bring new buyers but also let early holders sell into deep liquidity (→ 7.10).
7. **Your own circle**: friends, family or co-workers who never trade asking about a specific coin. Treat it as a data point, not a joke.
8. **Combine the readings.** One signal is noise. Three or four at once, alongside price going vertical, is a strong sign of the crossover stage.
9. **Decide in advance** what you'll do when crossover signals appear: e.g. sell a set fraction, move stops, stop adding (→ 8.5, 8.6).

| Stage | Who is buying | What you typically see | Typical stance |
|---|---|---|---|
| Pre-crossover | Crypto natives, trench traders | CA posts, caller TGs, little outside coverage | Highest risk *and* highest upside |
| Early crossover | Crypto-curious retail | Meme is mainstream, token is not yet | Narrow window. Research hard |
| Full crossover | Mainstream retail | News on the *token*, "how to buy" trending, app charts | Plan exits. Don't size up |
| Post-crossover | Few new buyers | Coverage turns to losses, regret, lawsuits | Decay. Don't buy hope |

**Why it's good:**
- It is the only route to the very largest meme valuations. Coins that never cross over usually stay small.
- Crossover signals are relatively hard to fake. Google Trends, app rankings and mainstream coverage reflect real behaviour across millions of people.
- Recognising crossover gives you a framework for taking profit, which is where many traders fail (→ 14.4).
- Some crossover memes (DOGE is the clearest example) built durable mainstream recognition that outlasted individual pumps (→ 7.14).

**Why it's bad / risks / limitations:**
- Peak crossover has often coincided with local or cycle tops. The people arriving last pay the highest prices.
- Timing is hard. Crossover can last hours (a political token's launch week) or months (DOGE in 2021).
- Mainstream coverage lags. By the time a national paper writes about a coin, much of the move is often done.
- Normie waves bring scams. Fake "official" tokens, phishing sites and impersonator accounts multiply as beginners arrive (→ 21.25, 9.10).
- UK retail access differs. Many meme coins aren't on UK-accessible apps, and FCA rules add friction for first-time crypto investors (including risk warnings and a cooling-off period on some promotions) ⏳ (→ 12.7). US-centric crossover signals may overstate UK demand.
- "Normie interest in the meme" isn't "normie buying of the token". Millions loved the hippo or the squirrel. Far fewer ever bought a token.

**Expert notes:**
- Separate **meme crossover** from **token crossover**. Moo Deng the hippo was mainstream before MOODENG the token was. The gap between them is where the opportunity sits, and it closes fast.
- **"How to buy [coin]" searches** and **wallet-app download spikes** are better crossover gauges than news articles, because they measure intent to act.
- **First-time-buyer friction** is a ceiling. On Solana memes, new users need a wallet, SOL and a DEX or app. Easy on-ramps (exchange listings, one-click apps) remove the ceiling, and that's often when the final leg happens.
- Watch the **tone shift in mainstream coverage**: "fun story" → "people are getting rich" → "should you buy?" → "investors lose millions". The third stage is usually the dangerous one.
- **Political and celebrity tokens** compress the whole crossover cycle into days because the audience is already mainstream on day one (→ 7.11).
- Crossover tends to **lift the whole meta**: when one animal token goes mainstream, other animal tokens often get a sympathy bid (→ 21.26 beta plays), usually short-lived.
- If you're UK-based, check whether UK newspapers and UK Google Trends show the same spike as US sources. A US-only crossover still matters for price, but tells you less about local demand.

**Real examples:**
- **DOGE (2021):** Dogecoin's rise through spring 2021 brought heavy mainstream coverage, retail-app trading and Elon Musk's appearance on *Saturday Night Live* on 8 May 2021. DOGE's all-time high (roughly $0.73) came around that time and the price fell sharply during and after the show (reported) (→ 13.1).
- **Coinbase app ranking (2017):** the Coinbase app reached the top of the US App Store in December 2017, close to the bitcoin peak of that cycle (reported). It's often cited as a classic crossover/top indicator.
- **TRUMP (Jan 2025):** the token launched on 17 January 2025, just before the inauguration, and reportedly reached a fully diluted valuation in the tens of billions within about two days. It drew huge mainstream coverage, and Solana wallet and trading apps reportedly jumped up the app-store charts. The price fell substantially in the following weeks and months (reported) (→ 13.10).
- **MOODENG & PNUT (2024):** both memes were mainstream news stories (a Thai zoo hippo, a seized pet squirrel) before and during the token runs. PNUT's mainstream political angle and its Binance listing in November 2024 widened the buyer pool (reported) (→ 13.15).
- **HAWK TUAH (Dec 2024):** the meme and the celebrity were already mainstream, but the token crashed within hours and attracted mainstream coverage mostly about losses and lawsuits (reported). Crossover attention isn't protection against bad token structure (→ 13.14).

**Related:** → 21.8 Hype lifecycle · → 21.12 Reading replies · → 7.4 Market cycles · → 7.10 CEX listings · → 7.11 Celebrity & political tokens · → 8.5 Exit strategies · → 14.4 Greed & round-tripping

---

## 21.15 — Meme-quality scoring: art, name, lore & remixability

**Level:** 🟡 Intermediate

**What it is:**
- **Meme-quality scoring** is a structured way to grade the *idea* behind a token (its image, name, story and cultural fit) on a fixed rubric, instead of on gut feeling at 2 a.m. with a chart pumping.
- It builds on 6.13 (narrative & meme strength) and 21.3 (anatomy of a viral meme) by turning their ideas into a **number** you can compare across coins and record in a journal.
- The main dimensions are **recognisability**, **simplicity**, **emotional hit**, **visual/art quality**, **name fit**, **lore depth**, **remixability**, **identity/tribe**, **timeliness**, **canonical claim**, and **subject/IP risk**.
- A high meme score means the idea *could* spread well. It says nothing about the contract, the holders or the dev, which is why it comes after rug checks.
- It is deliberately subjective but **consistent**. The aim is to judge every coin the same way, so your scores become comparable over time.

**What it's used for:**
- Ranking several coins that have already passed rug screening (→ 6.15, 20.1–20.9).
- Choosing between copycats of the same meme (alongside the on-chain signals in 21.19). The version with the best art and closest name fit sometimes beats the first one launched.
- Forcing yourself to explain *why* a meme might spread, which exposes weak ideas you'd otherwise buy on momentum.
- Building your own base rates. After scoring 50+ coins and recording outcomes, you'll learn which dimensions actually mattered in your trades.
- Communicating with others. "Score 58, weak lore, great art" is more useful than "looks bullish".

**How to use it:**
1. **Do rug checks first.** Never score a token that failed safety checks. A great meme on a bad contract is bait.
2. **Look at the meme cold.** Show the image and name to yourself (or a non-crypto friend) for three seconds. Note your honest first reaction before seeing the chart.
3. **Score each dimension** in the rubric below from 0 to 3 using the descriptions. Don't skip any.
4. **Apply the weights** and add up the total (maximum 100).
5. **Check for deal-breakers.** A 0 on subject/IP risk or a score of 0 on canonical claim when the real version exists elsewhere should override a high total.
6. **Write one sentence** on the meme's single biggest strength and single biggest weakness.
7. **Record the score with time and market cap** in your journal (→ 8.16), then revisit after 7 and 30 days to see how it played out.
8. **Re-score when the story changes.** New lore (a celebrity post, the subject's endorsement, a mainstream news story) can raise lore and timeliness. An IP dispute or a copycat winning can drop canonical claim and subject risk.
9. **Use bands, not decimals.** The rubric is crude. Treat 72 vs 75 as the same. Treat 45 vs 75 as a real difference.

**Meme-quality scoring rubric** (score each 0–3, multiply by weight. Max 100):

| # | Dimension | Weight | 0 | 1 | 2 | 3 |
|---|---|---|---|---|---|---|
| 1 | Recognisability | ×4 | Nobody knows it | Known in one niche | Known across crypto | Known outside crypto |
| 2 | Simplicity (3-second test) | ×3 | Needs explaining | Gets it after a sentence | Mostly instant | Instant, wordless |
| 3 | Emotional hit | ×3 | Flat | Mild smile | Strong (funny/cute/outrage) | Strong *and* shareable ("you have to see this") |
| 4 | Visual / art quality | ×3 | Low-effort or stolen | Generic | Clean, distinctive | Iconic, works as a tiny avatar |
| 5 | Name fit | ×2 | Unrelated to meme | Loosely related | Clearly the meme | *Is* the meme's own name/phrase |
| 6 | Lore depth | ×2 | None | One joke | A story people retell | Ongoing story, new chapters keep coming |
| 7 | Remixability | ×4 | Can't be edited/reused | Few variants | Easy edits, some fan content | Endless templates, fans already remixing |
| 8 | Identity / tribe | ×3 | No one would wear it | Mild affinity | People adopt it as PFP | Strong "we are X" identity |
| 9 | Timeliness | ×3 | Faded or off-meta | Stable | Rising | Peak cultural moment, still rising |
| 10 | Canonical claim | ×3 | Clear copycat | Contested, behind | Contested, leading | Accepted as "the one" (21.18) |
| 11 | Subject / IP risk (inverted) | ×3 | Active legal/creator objection | Creator unknown, likely objection | Unknown, low risk | Public domain, creator supportive or endorsing |
| | **Total** | | | | | **out of 99 → round to 100** |

*Bands (rule of thumb, not tested thresholds):* **0–39** weak meme, pass unless you have another strong reason · **40–59** average, the market decides on liquidity and timing · **60–79** strong, worth deeper research · **80+** rare, top-tier meme. Still often fails on distribution, timing or a rival version.

**Why it's good:**
- It slows you down at exactly the moment FOMO wants you to rush (→ 14.2).
- It makes your judgement comparable over time and across coins, which is the only way to learn from it.
- It highlights *which* part of a meme is weak. "Great art, no lore" suggests a short-lived pump. "Great lore, ugly art" suggests a community that may improve its own branding.
- It captures factors on-chain tools can't see: humour, cuteness, cultural fit and remix potential.
- The IP/subject row protects you from a specific, repeated failure: tokens collapsing when the meme's creator or subject objects.

**Why it's bad / risks / limitations:**
- It is subjective. Two people can score the same meme 45 and 75. Your sense of humour isn't the market's.
- Great memes still fail all the time. Distribution, timing, liquidity, insiders and a rival version can all beat meme quality (→ 21.18–21.21).
- Weak memes sometimes win. Some of the most successful tokens looked low-effort or silly at launch, and the market made the meme strong rather than the other way round.
- Survivorship bias: when you study past winners, every one of them looks like it "obviously" had a great meme. Hundreds of equally good memes that failed are forgotten.
- It can become a rationalisation tool. If you score after buying, you'll score generously.
- The rubric ages. What counts as remixable, iconic or timely shifts with platforms and metas (→ 7.3).

**Expert notes:**
- **Remixability and recognisability** are weighted highest because they are what spreads a meme without anyone being paid. Art and lore help it stick once spread.
- **"Works as a tiny avatar"** is a surprisingly strong test. Many enduring memes (the Shiba Inu, Pepe, the hat-wearing dog, the popping cat) remain recognisable as a small profile picture.
- **Lore that keeps producing new chapters** is rare and valuable: a living animal that keeps doing cute things, an AI agent that keeps posting, a public figure who keeps referencing it. Static memes have to be kept alive by the community alone.
- **Absurdity can be an asset.** Memes that are "so dumb it's funny" (Fartcoin is the obvious example) can score low on art and high on emotional hit and identity. The rubric handles this because no single row dominates.
- **Score the meme and the token separately.** A 90/100 meme can carry a 30/100 token version (bad name, ugly art, contested canonical claim), and the market often finds the better version (→ 21.19).
- Compare your score with **unprompted fan production** (→ 21.11 item 22). If you scored remixability 3 but nobody is making edits, lower it. The market is telling you something.
- Re-scoring at **+7 days** is the most informative habit. Memes that hold or gain score after the first week behave very differently from memes whose timeliness drops to 1.

**Real examples:**
- **dogwifhat (WIF):** a simple, instantly readable image (a dog wearing a knitted hat) that worked as an avatar and invited endless "wif hat" edits (adding hats to everything). It scores high on simplicity, remixability and identity (→ 13.5).
- **PEPE:** among the most recognisable internet memes for over a decade, with near-infinite remix templates. Very high recognisability and remixability. Note that Pepe's creator, Matt Furie, has a long history of objecting to some uses of the character (reported), which is a subject/IP consideration for any Pepe token (→ 13.3).
- **MOODENG:** extremely high emotional hit (a tiny, bitey hippo), mainstream recognisability and living lore (new zoo videos kept appearing). It scored highly on almost every dimension at its peak, though timeliness declined as the moment passed (→ 13.15).
- **CHILLGUY (Nov 2024):** a widely shared character with strong identity appeal, but the creator's public objection (reported) would have scored 0 on subject/IP risk, a deal-breaker in this rubric (→ 21.12).
- **GOAT / Truth Terminal (Oct 2024):** the lore was the asset: an AI agent posting about a bizarre "Goatse gospel", with ongoing new chapters as the AI kept posting, plus a fresh "AI agent" meta (reported) (→ 13.8).
- **Fartcoin (late 2024):** low "art" in any conventional sense, but strong absurd humour, strong identity among holders and a joke that remixed well (→ 13.9).
- **Hypothetical illustration:** a copycat "hippo" token with a blurry stolen image (art 0), a name unrelated to any viral animal (name 0), no lore (0) and a real version already leading elsewhere (canonical 0) scores below 30 even though it piggybacks on a famous meme.

**Related:** → 6.13 Narrative & meme strength · → 7.14 Long-lasting memes · → 11.2 Meme culture & lore · → 11.9 Branding & art · → 21.3 Anatomy of a viral meme · → 21.16 Tickers & names · → 21.29 Virality scoring model

---

## 21.16 — Tickers & names: what makes a ticker stick

**Level:** 🟡 Intermediate

**What it is:**
- A **ticker** is the short symbol a token trades under (e.g. WIF, BONK, PEPE). On X it is written as a **cashtag** (`$WIF`), which is how people search, tag and shill it.
- The **name** is the full token name (e.g. "dogwifhat"). Tickers and names are chosen by whoever deploys the contract and are **not unique**: any number of tokens can share the same ticker and name on any chain (→ 21.22).
- A ticker that "sticks" is one people can remember, say, type and search easily, and that instantly evokes the meme. It acts as a brand, a search key and a chant at the same time.
- Ticker quality is a smaller factor than meme quality, liquidity or distribution, but it's the part of a meme coin people repeat most. It matters most in copycat fights where the meme is the same and the tickers differ.
- This topic is about reading tickers as a buyer. It's not advice on launching a token (→ 4 Creation & launch).

**What it's used for:**
- Scoring the token version of a meme separately from the meme itself (→ 21.15 row 5).
- Choosing between copycats. When several versions exist, the one with the obvious, natural ticker often gathers more searches and mentions.
- Avoiding confusion and scams. Popular tickers are cloned constantly. Understanding ticker collisions stops you buying the wrong contract.
- Estimating search friction. A ticker that's hard to spell loses buyers who can't find it.

**How to use it:**
1. **Write the ticker down from memory** a minute after seeing it. If you can't, other people won't either.
2. **Say it out loud.** Pronounceable tickers get repeated in Spaces, livestreams, TikToks and conversation. Unpronounceable strings don't.
3. **Search the cashtag on X** (`"$TICKER" -filter:replies min_faves:20`). Count how many *different* tokens people are using it for. Heavy collision means confusion and scam risk.
4. **Search DexScreener for the ticker** and note how many tokens share it, on which chains, and which has the most liquidity and age (→ 6.2, 21.19).
5. **Check that the ticker matches the meme.** The most natural ticker is usually the meme's own name or phrase, shortened.
6. **Check typo-safety.** Would common misspellings or similar tickers lead people to a different token?
7. **Score it** using the rubric below and record it alongside the meme score.
8. **Always buy by contract address, never by ticker.** Get the CA from a source you've verified (→ 21.25, 2.11).

**Ticker & name scoring rubric** (score each 0–2. Max 16):

| # | Criterion | 0 | 1 | 2 |
|---|---|---|---|---|
| 1 | Length | 8+ characters, or unwieldy | 6–7 characters | 3–5 characters (or a long one that *is* the joke) |
| 2 | Pronounceable / chantable | Can't be said | Awkward | Easy and fun to say |
| 3 | Meme match | Unrelated | Loosely related | Obviously the meme ("the one name everyone would guess") |
| 4 | Memorability | Forgotten in a minute | Remembered with effort | Sticks after one look |
| 5 | Search clarity | Common word, buried in noise | Some collision | Distinct, easy to search |
| 6 | Collision risk (inverted) | Dozens of same-ticker tokens with real liquidity | A few rivals | Clear leader, rivals tiny |
| 7 | Typo safety | Easily confused with another major token | Some risk | Hard to mistype into something else |
| 8 | Cashtag / platform friendliness | Breaks cashtags or apps (odd symbols, emoji) ⏳ | Works but awkward | Works cleanly on X, DEX search and CEX listings |

*Bands (rule of thumb):* **0–6** weak · **7–11** average · **12–16** strong. Ticker score is a tiebreaker, not a thesis.

**Why it's good:**
- Tickers are visible in every post, chart and leaderboard, so a good one reinforces the meme constantly at no cost.
- Short, natural tickers reduce search friction, which matters most to newcomers who are the fuel of crossover (→ 21.14).
- A clear ticker helps a community coordinate. Everyone uses the same cashtag, which concentrates mentions and makes velocity visible (→ 21.9).
- Scoring tickers sharpens your copycat analysis, where small differences can decide where liquidity gathers (→ 21.21).

**Why it's bad / risks / limitations:**
- **Tickers aren't unique.** The best ticker for a meme is usually claimed by dozens of tokens within minutes, and a great ticker on the wrong contract is worthless.
- **Ticker collisions feed scams.** Fake versions of popular tickers are a staple of phishing and impersonation (→ 21.25, 9.10).
- **Good tickers don't save bad tokens.** HAWK TUAH had a memorable, very recognisable name and still collapsed within hours (reported).
- **Odd tickers sometimes win.** Long or strange tickers (FARTCOIN, SPX6900) have succeeded because the oddness was the joke. The rubric allows for this but can underrate it.
- **Platform handling changes** ⏳. How X cashtags, Smart Cashtags, DEX search and exchange listings handle long tickers, numbers or unusual characters can change without notice.
- **Exchanges may rename or suffix tickers** when listing to avoid clashes, which can create confusion between on-chain and CEX trading (→ 7.10).

**Expert notes:**
- The strongest tickers are usually the **meme's own word**: PEPE, BONK, TRUMP, GOAT, MOODENG. Nobody has to learn them.
- **Phrase compression** is a common pattern: "dog wif hat" → WIF, "Peanut" → PNUT, "Book of Meme" → BOME, "Cat in a dogs world" → MEW. The compressed form becomes a mini-meme of its own.
- **Long tickers can work when the length is the joke.** FARTCOIN and SPX6900 (a parody of the S&P 500 index symbol) are memorable precisely because they're absurd.
- **Ticker wars are won by liquidity and consensus, not spelling.** When two versions share a ticker, holders, liquidity and "CA consensus" decide which one people mean (→ 21.19, 21.22).
- **Same ticker, different chain** is a common trap. A Solana token and a Base token can both be `$TICKER`. Always confirm the chain as well as the CA (→ 21.23).
- **Watch for "unicode lookalikes" and near-tickers** (an extra letter, a swapped vowel). They're designed to catch hurried buyers.
- **Name changes are a red flag.** An existing token that renames itself to a trending ticker is often a recycled contract (→ 9.3).
- ⏳ With X's Smart Cashtags (reported live on iPhone in the US and Canada from around April 2026), a cashtag can be linked to a specific contract. Check which contract a cashtag card points to before trusting it.

**Real examples:**
- **WIF:** a three-letter ticker taken from the meme's misspelling "wif". It's short, distinctive and part of the joke, and it became one of the best-known meme tickers of 2024 (→ 13.5).
- **BONK:** a short, punchy, onomatopoeic word already used in meme culture ("go to horny jail, bonk"). Easy to say and chant (→ 13.4).
- **PNUT:** a vowel-dropped version of "Peanut" that kept the name recognisable while being short (→ 13.15).
- **TRUMP (Jan 2025):** the obvious ticker for the meme. Before and after the official launch, many unofficial "TRUMP" tokens existed on several chains, and buyers who searched by ticker rather than CA risked buying the wrong one (reported) (→ 13.10, 21.25).
- **KEKIUS (Dec 2024–Jan 2025):** many tokens with near-identical "Kekius" tickers and names launched within hours of Musk's name change, a textbook ticker war (reported).
- **SPX6900 & FARTCOIN:** both break the "short ticker" rule and both became well-known memes of the 2024–2025 cycle (reported), showing why the rubric treats "the long one that *is* the joke" as an exception.
- **Hypothetical illustration:** two hippo tokens share a viral moment. One trades as `$MOODENGOFFICIAL2`, the other as the plain name. The plain-name version scores 14/16 on the rubric and the other scores 5/16. If liquidity and holders are similar, the better ticker can tip consensus, but liquidity and holders matter more (→ 21.19).

**Related:** → 21.15 Meme-quality scoring · → 21.18 Canonical token · → 21.22 Ticker wars · → 21.25 Copycat traps · → 6.2 DexScreener · → 11.9 Branding · → 9.10 Impersonation scams

---

## Part summary — key takeaways

- **Velocity beats volume.** The rate of change in mentions and, above all, in **unique real authors** matters more than raw counts (21.9).
- **Always baseline and log.** A written velocity log (time, price, market cap, mentions/hr, unique authors, % real, TG members/chatters) beats memory every time (21.9).
- **Divergences are the signal:** attention rising faster than price is interesting; price rising without attention is suspicious (21.9).
- **X advanced search is the best free tool.** Learn `-filter:replies`, `min_faves:`, `since:`/`until:`, `from:`, `filter:media` and `filter:follows`, and expect them to change ⏳ (21.10).
- **Tools read the same data and change constantly.** X's January 2026 InfoFi API ban reshaped "mindshare" tooling overnight ⏳ (21.10).
- **Google Trends and app rankings are hard to fake** and are the best signals of mainstream reach (21.10, 21.14).
- **Assume some hype is bought.** Run the bot-vs-organic checklist on 30–50 accounts before trusting any social number (21.11).
- **Unprompted fan creation** (art, edits, jokes from people with real histories) is one of the strongest organic signals (21.11, 21.15).
- **Replies tell the truth that posts hide.** The shift from "how do I buy?" to "can I sell?" is one of the clearest decay signs (21.12).
- **KOL posts are reasons to research, never reasons to buy.** Front-running and undisclosed payment are common (21.13).
- **Outsider (mega-tier) effects are the biggest and fade fastest** unless a real community forms (21.13).
- **Crossover is fuel and a warning.** Normies bring the biggest buyer pool, usually at the highest prices (21.14).
- **Score the meme with a fixed rubric**, weighting recognisability and remixability highest, and treat creator/IP objections as deal-breakers (21.15).
- **Tickers are tiebreakers, not theses.** Short, natural, meme-matching tickers help, but liquidity and consensus decide ticker wars (21.16).
- **Buy by contract address, never by ticker** (21.16, 21.25).
- **None of this predicts winners.** These frameworks shift odds at the margin. Most coins that score well still fail. Run rug checks first and size small (→ 8.2, 14.9).
- **UK readers:** paid promotion of cryptoassets to UK consumers falls under the FCA financial-promotion rules ⏳. Treat undisclosed shilling as a red flag and a legal risk for the promoter (21.11, 21.13, 21.31).

## Quick-reference card

**Five-minute hype check (after rug checks pass):**
1. `"$TICKER" -filter:replies min_faves:50 since:YYYY-MM-DD` → who started it, and was it organic?
2. Sample 50 recent posts → unique authors / 50 and % that look real (21.11 checklist).
3. Read 50 replies → tally excitement / memes / questions / doubt / complaints / bots (21.12).
4. Note KOLs involved → tier, timing vs. on-chain buys, disclosure (21.13).
5. Google Trends + app charts → pre-, early, full or post-crossover? (21.14)
6. Meme score /100 and ticker score /16 → record in journal (21.15, 21.16).

**Red flags:** follower or member *steps* not curves · replies > likes on launch posts · template wording · accounts < 90 days old dominating · many KOLs posting in the same hour · no fan art after days of "hype" · positive-only TG with banned critics · creator/subject objecting · heavy ticker collisions.

**Green(er) flags:** rising unique authors from aged accounts · unprompted edits and art · specific questions answered with evidence · quote-posts with original jokes · velocity surviving a dip · Google Trends rising for the meme name · subject or creator supportive.

**Velocity log columns:** time · price · market cap · mentions/hr · unique authors/50 · % real · TG members · TG active chatters · token X followers · notable posts/KOLs · reply-mix tally.

**Bands:** meme score 0–39 weak · 40–59 average · 60–79 strong · 80+ rare. Ticker score 0–6 weak · 7–11 average · 12–16 strong. *Rules of thumb only. Not financial advice.*
