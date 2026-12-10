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
