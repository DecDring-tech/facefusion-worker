# 21 — Hype, Social Media & Virality · Part 4: 🔴 Expert Hype Systems

> Parts 1–3 explained how hype works, how to measure it, and how the market crowns one winner out of a thousand copies. Part 4 turns that into **systems you can run under pressure**: a radar that catches events early, a timed five-minute decision workflow, a weighted virality scorecard gated by rug risk, a manipulation-detection playbook for bots, AI hype and deepfakes, the UK/US law on promotion and disclosure, and finally **21.32, the master SOP** from "something just went viral" to "position closed and journaled".
> Honesty first: no system predicts which meme goes viral or which copy wins. These tools raise your odds, cut your worst mistakes and make your process repeatable; most high-scoring candidates will still fail. Survivorship bias is everywhere in hype trading: you hear about PNUT, not the hundreds of squirrel tokens that went to zero.
> This part is **defensive about manipulation**: it explains bot networks, paid raids and deepfakes so you can *detect* them, never how to run them (several are illegal). **Not financial advice. Not legal advice.** Items marked ⏳ are time-sensitive (tools, APIs, platform features, laws). The reader is assumed to be UK-based.

**Contents**
- 21.27 Building a viral-event radar: news feeds, trends & alerts
- 21.28 The speed workflow: from news break to decision in five minutes
- 21.29 A virality scoring model
- 21.30 Manipulation, sybil networks, deepfakes & AI-generated hype ⏳
- 21.31 Ethics & law: promotion, disclosure & UK finfluencer rules ⏳
- 21.32 The master hype-trading protocol (full SOP)
- Part summary — key takeaways
- Quick-reference card

---

## 21.27 — Building a viral-event radar: news feeds, trends & alerts

**Level:** 🔴 Expert

**What it is**
- A **viral-event radar** is an always-on set of sources, filters and alerts that tells you, within seconds to minutes, that something in the world *might* turn into a meme coin narrative: a celebrity post, a bizarre news story, an animal going viral, a politician's name change, an AI-agent stunt.
- It starts from **events**, not tokens. Discovery pipelines (→ 18.26) start from new tokens and filter down; a radar starts from the world and asks "will people want to buy a token about this?". You want both, because some coins launch *before* the mainstream notices the event and some events spawn coins only hours later.
- It has four layers: **(1) world/news layer** (wires, breaking-news apps, RSS, Google Trends), **(2) social layer** (X lists and notifications, TikTok/Reddit/Telegram), **(3) on-chain layer** (new pairs and new mints matching your keywords), **(4) market layer** (price/volume spikes on tokens that already exist for that keyword).
- Its only job is **detection and routing**. It never decides to buy; it hands a candidate event to the speed workflow (→ 21.28), which hands a candidate token to the gates and scorecard (→ 21.29, 17.26).
- A good radar is judged by three numbers: **latency** (how quickly you hear), **coverage** (what fraction of the events that later mattered you heard about at all) and **noise** (alerts per hour that led to nothing). Improving one usually worsens another.

**What it's used for**
- Hearing about a coin-able event **in the first minutes**, when the first wave of tokens is being deployed and before the narrative is on every CT timeline (→ 21.6 News-to-coin pipeline).
- Catching **slow-burn events** (a story that builds over 24–72 hours in mainstream news) whose coin often peaks on the *second* or *third* wave of attention, not the first.
- Seeing **where an event is spreading** (only CT? Already on TikTok and the BBC?), which is a key input to crossover potential (→ 21.14) and your virality score.
- Spotting **fake or hacked "events"** early because your radar includes primary sources you can check against (→ 21.30).
- Building a **logged history** of events, alert times and outcomes so you can measure which sources actually earned their place.

**How to use it — building the radar**
1. **Write a coverage map first.** List the event types that have historically spawned meme coin narratives (→ 7.3 History of metas): very large accounts posting (Musk, Trump and family, major celebrities), animal stories (MOODENG, PNUT), viral internet characters (CHILLGUY, HAWK TUAH), AI agents (GOAT/Truth Terminal), political moments (TRUMP, LIBRA), crypto-native events (listings, launchpad metas). Each type needs at least one fast source.
2. **Build tiered X lists** (private lists so the members aren't alerted) ⏳: **L1 Primary sources** (the 20–40 accounts whose own posts move coins); **L2 Meme & news aggregators** (accounts that repost viral clips, breaking-news accounts); **L3 Fast CT** (traders and sleuths known for being early *and* for flagging scams); **L4 Skeptics** (on-chain investigators who call out rugs and fake endorsements). Keep L1 small so you can turn on post notifications for every member.
3. **Run the lists as columns** in a multi-column client such as X Pro (formerly TweetDeck) ⏳ — availability and pricing have changed repeatedly, so check current access. Add saved-search columns for keywords like `"just launched" CA`, your target names, and `filter:media min_faves:500` style queries (→ 21.10 for operators ⏳).
4. **Add a news layer**: breaking-news push alerts from two or three major outlets (e.g. BBC, Reuters, AP apps), Google News or Google Alerts for watched names, and an RSS reader (e.g. Feedly or Inoreader ⏳) holding wire feeds and niche feeds (zoo/animal news, tech/AI news, celebrity news).
5. **Add a trends layer**: Google Trends "Trending now" for the US and UK, checked on a schedule, plus Trends Explore to confirm a spike is real (→ 21.10). Google announced an official Trends API in alpha in July 2025 with access by application ⏳; until you have it, treat the website as a manual check.
6. **Add a culture layer**: Reddit (r/all "rising", r/OutOfTheLoop for "why is everyone talking about X"), Know Your Meme's recent entries, and TikTok's trend tools (e.g. TikTok Creative Center trends ⏳) for sounds and hashtags rising outside crypto (→ 18.20 Cross-platform signals).
7. **Add an on-chain layer**: keyword filters on new pairs in your terminal or DexScreener (→ 5.6, 6.2), the launchpad "new" feed for your chain, and a script or webhook that alerts when a new token's *name or symbol* matches a watched keyword (sketch below).
8. **Add a market layer**: price/volume alerts on existing tokens tied to watched people or themes (e.g. older DOGE-adjacent or Musk-adjacent tokens) — these often move first when a primary source posts, because no new token is needed.
9. **Route everything to two channels**: 🔴 **Act-now** (L1 primary-source posts, keyword-matched mint *plus* news spike) as loud phone notifications; 🔵 **Review** (everything else) into a quiet Telegram/Discord channel you scan on a schedule.
10. **Measure latency**: for the next ten events you catch, note when the event happened, when your radar fired and when the first token was deployed. If your median alert arrives after the first token has 5x'd, your radar is too slow for the first wave and you should plan for second-wave entries instead (→ 18.23).
11. **Prune weekly**: drop any source that produced only noise for two weeks; add sources that beat you to an event you caught late.
12. **Keep a "watched names" file**: people, animals, characters and phrases currently in the news, refreshed daily. Keyword alerts are only as good as this list.

**Radar source map** (latencies are typical, not guaranteed ⏳)

| Layer | Example sources | Typical latency | What it's best at | Main noise |
|---|---|---|---|---|
| Primary social | Post notifications on L1 accounts | Seconds | Celebrity/political posts, name changes | Every post fires, most irrelevant |
| Aggregators | Breaking-news and viral-clip accounts on X | 1–10 min | Clips and stories going viral | Reposts of old/fake content |
| News | Wire/broadcaster apps, Google Alerts, RSS | 5 min–hours | Slow-burn stories, verification | Mostly non-coinable news |
| Trends | Google Trends "Trending now", Reddit rising | 30 min–hours | Mainstream crossover, second waves | Lag; regional skew |
| Culture | TikTok trends, Know Your Meme | Hours–days | Memes before CT notices them | Very noisy, hard to time |
| On-chain | New-pair keyword filters, launchpad feed | Seconds | "Coins are being made about this" | Hundreds of junk deploys |
| Market | Price/volume alerts on existing tokens | Seconds–minutes | Older tokens reacting to news | Bot-driven spikes |

**Illustrative sketch — a read-only keyword radar** ⏳

The sketch below polls two public, keyless APIs: the **GDELT DOC 2.0 API** (global news article search) and the **DexScreener search API** (DEX pairs). Endpoints, parameters, rate limits and response fields change; treat it as a learning example, check each provider's current documentation and terms, and never give a radar script a private key (→ 10.10, 10.11).

```python
# radar_sketch.py — illustrative only; endpoints/fields may change ⏳
import time, requests

WATCH = ["hippo", "squirrel", "kekius"]          # your daily "watched names" file
GDELT = "https://api.gdeltproject.org/api/v2/doc/doc"
DEXS  = "https://api.dexscreener.com/latest/dex/search"
POLL_S, NEWS_SPIKE = 120, 15                       # poll every 2 min; >15 articles/15 min = spike
seen_pairs = set()

def news_count(term):
    r = requests.get(GDELT, params={"query": term, "mode": "artlist", "format": "json",
                                    "timespan": "15min", "maxrecords": 75}, timeout=10)
    return len(r.json().get("articles", [])) if r.ok and r.text.strip() else 0

def new_pairs(term, max_age_min=30):
    r = requests.get(DEXS, params={"q": term}, timeout=10)
    now_ms = time.time() * 1000
    for p in (r.json().get("pairs") or []) if r.ok else []:
        created = p.get("pairCreatedAt") or 0
        if created and now_ms - created < max_age_min * 60_000 and p["pairAddress"] not in seen_pairs:
            seen_pairs.add(p["pairAddress"])
            yield p

while True:
    for term in WATCH:
        try:
            n = news_count(term)
            fresh = list(new_pairs(term))
            if n >= NEWS_SPIKE or fresh:
                tag = "ACT-NOW" if (n >= NEWS_SPIKE and fresh) else "REVIEW"
                print(f"[{tag}] {term}: {n} articles/15m, {len(fresh)} new pairs")
                for p in fresh[:5]:   # print, never auto-open links from token metadata
                    print("   ", p["chainId"], p["baseToken"]["symbol"], p["pairAddress"],
                          "liq$", (p.get("liquidity") or {}).get("usd"))
        except Exception as e:        # 429s, timeouts, schema changes
            print("radar error:", term, e)
        time.sleep(3)                  # be polite between terms
    time.sleep(POLL_S)
```

- **What the sketch shows:** the "news spike **and** fresh tokens" combination is the act-now signal; either alone is a review item. That single rule removes a large share of noise.
- **What it leaves out:** X data (official API access is paid and tiers change ⏳), Telegram, TikTok and launchpad-native feeds. In practice most people combine a script like this with a terminal's built-in new-pair filters.
- **Pair-search limits:** search APIs return a capped set of results and favour pairs that already have liquidity; brand-new launchpad tokens may appear late or not at all, so don't treat "no pairs" as "no tokens".

**Why it's good**
- Turns luck ("I happened to be scrolling") into a repeatable process that works while you're doing other things.
- Gives you **minutes of head start**, which in news-driven memes is often the difference between being early liquidity and being exit liquidity (→ 18.19).
- The news and trends layers double as **verification tools**: if a "breaking" story appears only on one anonymous account and nowhere in your news layer, that's a warning (→ 21.30).
- A logged radar lets you replace gut feeling ("I always hear about things late") with data about which sources earn their place.
- Watching the culture layer trains your sense for what *kind* of meme spreads (→ 21.3), which improves the scorecard inputs later.

**Why it's bad / risks / limitations**
- **You will not beat bots to the first block.** Automated deployers and snipers react to keywords in seconds; a human radar is for choosing *which* candidate to back, not for being the first buyer (→ 8.8).
- **Alert fatigue** is the main failure mode: a radar that pings 200 times a day trains you to ignore it, including the one ping that mattered.
- **Speed bias:** a fast radar tempts you to act on everything. Most events that trigger coins produce nothing tradeable; most tokens launched on them go to zero within hours (→ 7.13, 21.17).
- **Platform dependency:** X API pricing, list behaviour, notification reliability and third-party clients have all changed in recent years and can change again ⏳.
- **Poisoned inputs:** token names, metadata and even "news" posts are attacker-controlled; a radar that auto-opens links is a phishing and drainer vector (→ 2.11).
- **Regional blind spots:** a radar built on English-language US/UK sources misses events that start in other languages and markets (→ 18.20).
- **Time cost:** maintaining lists, keywords and scripts is ongoing work; a neglected radar decays quickly as accounts go quiet and memes move platforms.

**Expert notes**
- **Two-source rule for act-now alerts:** fire the loud alert only when two independent layers agree (e.g. primary post + keyword mint; news spike + keyword mint). Single-layer hits go to review.
- **Name-change and profile-change monitoring** is underrated. Musk's switch of his X display name to "Kekius Maximus" (around 31 Dec 2024) moved tokens without any normal post; a radar that watches L1 profile changes (display name, avatar, bio) catches this class of event.
- **Second-wave detection** usually matters more than first-wave speed: set a Trends/news alert on any event you saw spawn coins, and watch for the moment it reaches mainstream outlets and TV. Several animal and celebrity coins had their biggest move on the mainstream wave, not the first CT wave (→ 21.14).
- **Keep a "dead names" list** too: names that already had a big coin and a collapse (e.g. after HAWK's December 2024 crash) tend to produce weaker follow-ups and more scams; downgrade them.
- **Timezone matters:** a US evening event lands in the UK small hours. Decide in advance whether your radar wakes you, and for which event classes only (→ 17.27 sleep policy).
- **Use the market layer as a sanity check on yourself:** if an existing related token is already up hundreds of percent by the time you hear, you're late; switch to second-wave rules rather than chasing.
- **Store alert timestamps automatically.** Your post-mortems (→ 17.29, 18.30) need to know exactly when you heard versus when the first token deployed and when it peaked.
- **Paid squawks and news terminals** exist and can be faster than free sources ⏳; only pay once your free radar's logged latency shows that speed is the bottleneck, not judgement.
- **Don't automate buys off the radar.** Keyword-matched auto-buys are how people buy the first honeypot named after the event; the radar's output must pass through human verification and gates.

**Real examples**
- **Kekius Maximus (Dec 2024–Jan 2025):** Musk changed his X display name and avatar (a Pepe-style character); tokens using the name were reported to surge sharply within hours, then fell when he changed his name back in January 2025. The trigger was a *profile change*, not a post, which only profile-watching radars catch quickly.
- **TRUMP (17 January 2025):** the official token was announced via Donald Trump's own Truth Social and X accounts. People with L1 notifications on those accounts saw the announcement and CA from the primary source; many who heard second-hand were exposed to the many fake TRUMP tokens circulating before and after (→ 13.10, 21.25).
- **MOODENG (September 2024):** the baby pygmy hippo at Thailand's Khao Kheow Open Zoo spread through zoo posts, TikTok and mainstream news over days; the coin narrative built alongside, a slow-burn event where the culture and news layers mattered more than seconds (→ 13.15).
- **PNUT (late October–November 2024):** the story of Peanut the squirrel, seized and euthanised by New York authorities, spread from social media into national news and politics; the token's largest gains reportedly came in mid-November, around its Binance listing — weeks after the event, a reminder that second waves are radar targets too.
- **SEC X account compromise (9 January 2024):** a false post announcing spot Bitcoin ETF approval briefly moved the market before the SEC said its account had been compromised. A radar without a verification step would have treated it as a real primary-source event (→ 21.30).

**Related**
→ 7.12 News & catalyst trading · → 10.10 APIs for data · → 10.11 Building alerts & bots · → 17.27 Real-time monitoring · → 18.20 Cross-platform signals · → 18.26 Discovery pipelines · → 21.6 News-to-coin pipeline · → 21.10 Social tools · → 21.28 Speed workflow

---

## 21.28 — The speed workflow: from news break to decision in five minutes

**Level:** 🔴 Expert

**What it is**
- A **timed, pre-written checklist** that takes you from "the radar fired" to one of three outputs — **BUY (with size and exit plan written)**, **WATCH (re-check at a set time)** or **PASS** — in no more than five minutes.
- It exists because news-driven memes move fastest in their first minutes, and unstructured speed produces the classic losses: fake CAs, honeypots, buying the wrong copy, and oversizing on adrenaline.
- The five minutes are **not** for being first. They're for being *fast enough to matter while still running the checks that prevent ruin*. Bots will be earlier; your edge is choosing better.
- The default output is **PASS**. The workflow is designed so that anything unclear at a checkpoint falls through to PASS or WATCH, never to BUY.

**What it's used for**
- First-wave decisions on fresh events (celebrity posts, breaking stories, viral clips).
- Re-entry decisions when a known narrative gets a new catalyst (e.g. the subject acknowledges a token, a major listing, a mainstream TV segment).
- Training: running the workflow on paper for events you don't trade builds the speed you need for ones you do.
- Keeping you honest: the written timestamps let you see later whether you skipped steps under pressure.

**How to use it — before any event (readiness, done daily)**
1. **Fund a dedicated trading wallet** (→ 2.8) with your maximum per-event risk plus fees; never trade hype from your vault wallet.
2. **Pre-set sizes**: decide today what a full, half and quarter position are in pounds/SOL. Size decisions made mid-hype are reliably too big (→ 14.2).
3. **Have tools open and logged in**: terminal, DexScreener, a holder/bundle checker, Bubblemaps or equivalent, your radar channel, and your scorecard template (→ 21.29).
4. **Set slippage and priority-fee presets** for fast markets in advance (→ 5.8, 5.9), with a hard maximum slippage you will not exceed.
5. **Know your daily stop**: if you've hit your daily loss limit, the workflow ends at minute zero with PASS (→ 14.10).

**How to use it — the five minutes**

| Clock | Step | Question | Fall-through |
|---|---|---|---|
| 0:00–0:45 | **Verify the event** | Is it real, from the primary source, current (not an old clip), not a hack or parody? | Can't verify → PASS |
| 0:45–1:30 | **Classify & pre-score** | What type of event? How big, how emotional, how simple? Has this subject spawned coins before? | Pre-score low → WATCH or PASS |
| 1:30–2:30 | **Find candidates** | Which tokens exist? Which has traction and CA consensus from credible sources? | No clear leader → WATCH |
| 2:30–3:30 | **Rug gates** | Mint/freeze, sellability, top holders, bundles/snipers, dev, liquidity | Any gate fails → PASS on that token |
| 3:30–4:15 | **Compare & confirm** | Is this the canonical candidate vs other copies and chains? Is the flow organic? | Leader unclear or flow looks botted → WATCH |
| 4:15–5:00 | **Decide & write** | Size from scorecard × rug multiplier; entry; exit ladder; invalidation; time stop | Anything unwritten → no trade |

**Minute by minute in detail**
1. **0:00–0:45 — Verify.** Open the primary source directly (the account page, not a screenshot or quote post). Check the handle (not just the display name), post time, whether the account is verified and its usual tone. For news, confirm in at least one established outlet or your news layer. Treat screenshots, "leaks" and clips without source as unverified (→ 21.30).
2. **0:45–1:30 — Classify and pre-score.** Name the event type (animal, celebrity, political, AI-agent, internet character, crypto-native). Ask three quick questions: *Will normal people talk about this tomorrow? Can it be summarised in one word or image? Does it make people feel something strong (cute, funny, outraged)?* Two "no"s → WATCH or PASS.
3. **1:30–2:30 — Find candidates.** Search the name and likely tickers in your terminal and DexScreener across the chains with current mindshare (→ 21.23). Sort by volume and holders, not by "oldest" alone. Note the top three candidates with their age, mcap, liquidity, holders and who is posting their CA. **Never take a CA from a DM, a reply or an unverified "official" account** (→ 21.25).
4. **2:30–3:30 — Rug gates on the leading candidate.** Run your 60-second rug check (→ 16.2) and the hard gates from the rug model (→ 17.26 Table A): authorities, sell simulation/honeypot check, top-10 ex-pool, bundle/sniper supply still held, dev holdings, liquidity. Any fail = that token is out; move to the next candidate only if time allows, otherwise PASS.
5. **3:30–4:15 — Compare and confirm.** Is the candidate winning the canonical contest: highest volume and unique buyers, CA shared by credible accounts, liquidity gravity building (→ 21.18, 21.19, 21.21)? Glance at the replies and posters for bot patterns (→ 21.11, 21.30). If two candidates are close, the honest answer is usually WATCH, not "buy both".
6. **4:15–5:00 — Decide and write.** Write in your journal (→ 16.5): event, token, CA, entry reason, score, size, first take-profit, invalidation price or condition, and a time stop (e.g. "if no new high within 45 min, cut half"). Then place the order with preset slippage. If you can't write it in 45 seconds, you don't understand the trade.

**After the five minutes**
1. **Set alerts immediately** on the position: price, dev/top-holder sells, liquidity (→ 17.27).
2. **Schedule a 15-minute review**: re-check canonical status, flow quality and whether the event is still spreading.
3. **For WATCH outcomes, set a specific re-check trigger** (e.g. "subject responds", "leader holds above X for 30 min", "mainstream outlet covers it") rather than staring at the chart.

**Why it's good**
- Converts panic speed into structured speed; each step has a clear output and a fall-through.
- Catches the three most expensive fast-market errors: fake events, fake/wrong CAs and honeypots.
- Makes **PASS** a normal, frequent, unemotional outcome rather than a missed opportunity.
- Produces timestamps and reasons you can review, so your speed and judgement both improve.
- Pre-set sizes and slippage remove the two decisions most damaged by adrenaline.

**Why it's bad / risks / limitations**
- **Five minutes is often too slow for the first wave.** Many news tokens peak in the first minutes or hours; by the time you've verified, the easy move may be done. Accept that; the workflow is optimised for survival and selection, not for catching every first candle.
- **Checks can't see everything in five minutes.** Funding traces, deep cluster analysis and slow-rug setups may only show later; that's why size stays small and monitoring is mandatory.
- **Checklist theatre:** under pressure people tick boxes without really looking. Write evidence, not ticks ("top10 ex-pool 18%", not "✔ holders").
- **Correlated failure:** if the event itself turns out fake or the subject disowns the token, every candidate falls together; diversification across copies doesn't help.
- **Data lag:** holder counts, bundle flags and DexScreener data can trail real on-chain state by seconds to minutes in fast markets ⏳.
- **Fatigue:** running the workflow many times a day degrades its quality; cap the number of first-wave decisions per session.

**Expert notes**
- **Rehearse on paper.** Run the workflow on 20 events without trading, recording what you would have done and what happened. You'll learn your real speed and which step you skip.
- **Front-load the cheap kill checks.** Verification and CA source take seconds and kill most bad trades; do them before any chart-reading.
- **Use the clock literally.** A visible timer prevents the 20-minute "just one more look" drift that ends in buying the top.
- **Pre-mapped tickers:** for recurring subjects (Musk, Trump family, famous animals, AI agents) keep a note of existing tokens and their CAs. When the subject posts, your "find candidates" step takes seconds, and you can tell new copies from established tokens.
- **The "established token reacts" path** is often better than a fresh launch: an existing liquid token tied to the subject may move on the news with less rug risk than a 3-minute-old copy.
- **WATCH is a position too.** Many of the best entries in news memes come after the first frenzy shakes out and one candidate has clearly won (→ 21.24 Time to dominance, 18.23 Second-wave entries).
- **Hard rule on DMs during events:** in the first hour of a big event, ignore all DMs and "official CA" replies. Impersonators specifically target this window (→ 9.10).
- **Size by uncertainty, not excitement:** the stronger your urge to go big in minute four, the more likely your judgement is compromised (→ 14.2 FOMO).
- **Log PASSes too.** Tracking passes that later ran (and passes that rugged) tells you whether your fall-through rules are too tight or too loose (→ 18.30).
- **Don't extend the workflow to justify a buy.** If you hit 5:00 without a clean BUY, the output is WATCH; a new five-minute cycle starts only on a new trigger.

**Real examples**
- **TRUMP (January 2025):** fake TRUMP tokens circulated before and after the official launch. The verification and CA-source steps — take the CA only from the official account itself — were exactly what separated the official token from impostors (→ 13.10, 21.25).
- **GRIMACE via hacked McDonald's Instagram (21 August 2024):** a post on a genuine brand account promoted a token as a "McDonald's experiment on Solana"; it reportedly rose to roughly $20–25M market cap and then collapsed, with the attackers claiming about $700k. A verification step asking "would this brand really launch a token by Instagram post?" was the defence (→ 21.30).
- **LIBRA (14 February 2025):** a head of state's post gave the token apparent legitimacy, and it collapsed within hours amid reports of heavy insider extraction (→ 13.11). The rug gates (concentrated supply and liquidity structure) mattered more than the prestige of the source.
- **HAWK (4 December 2024):** the token linked to the "Hawk Tuah" internet personality launched to heavy attention and fell by roughly 90% within hours; concentrated early supply was widely reported. The workflow's gates and small, pre-set sizing are what make this kind of event survivable (→ 13.14).
- **Musk-adjacent tokens:** after Musk posts involving dogs, frogs or names, older related tokens and fresh copies have repeatedly spiked and faded within hours; checking whether a liquid established token exists ("pre-mapped tickers") is often faster and safer than racing new launches. Moves are not reliable or repeatable (→ 21.5).

**Related**
→ 5.8 Slippage · → 8.4 Entry strategies · → 14.2 FOMO · → 16.2 60-second rug check · → 16.5 Trade journal · → 17.26 Rug-risk scoring · → 21.18 Canonical-token problem · → 21.24 Time to dominance · → 21.27 Radar · → 21.29 Scoring model

---
## 21.29 — A virality scoring model

**Level:** 🔴 Expert

**What it is**
- A **virality scoring model** is a written scorecard that turns the qualitative judgements from Parts 1–3 (meme quality, emotion, crossover, social velocity, canonical status) into one comparable **opportunity score** from 0 to 100.
- It is the **opportunity** axis. Rug risk is the **separate risk** axis, scored with the rug model (→ 17.26). The two are never blended into one number: a brilliant meme on a rigged token is still a no.
- It has three layers: **hard gates** (any fail = no score, no trade), **weighted factors** (scored 0–3 with written bands) and **penalty modifiers** (specific known negatives that subtract points).
- The output maps to an **action band** and a **size multiplier**, which is then multiplied by the rug model's multiplier to give the final position size.
- It is a **probability-raising tool, not a predictor.** Even a high score means "better odds than my average candidate", not "this will go viral". Calibrate it on your own logged outcomes.

**What it's used for**
- **Ranking candidates** when several events or several copies compete for your attention and capital.
- **Consistency under pressure:** the same event gets roughly the same score at 3am as at 3pm.
- **Sizing:** "this feels huge" becomes "70 → half-size opportunity × moderate rug risk → eighth of a unit".
- **Learning:** storing all ten factor scores per trade lets you later test which factors actually predicted runs *in your data*, and drop the ones that didn't.
- **Re-scoring:** the same card, re-run at triggers (subject acknowledges token, mainstream coverage, KOL wave, leader change), tells you whether to add, hold or cut.

**How to use it**
1. **Run the gates (Table A).** Any fail = stop; do not score, do not "take a tiny one".
2. **Score each factor 0–3 (Table B)** using the written bands, with one line of evidence per factor (e.g. "BBC + Sky coverage, Trends spike UK & US, 14:10").
3. **Unknown = 1.** On the opportunity side, missing evidence should *lower* the score; you don't get credit for what you can't see.
4. **Compute points** per factor: `weight × score ÷ 3`. Sum to a total out of 100.
5. **Apply penalties (Table C)** and floor the total at 0.
6. **Map to a band (Table D).** If you're within 2 points of a band edge, use the lower band.
7. **Combine with rug risk:** final size = normal unit × virality multiplier × rug multiplier (→ 17.26 Table C).
8. **Log the card** before you buy (→ 16.5) and **re-score** at each trigger or every 30–60 minutes while the narrative is live.

**Table A — Hard gates (any fail = NO TRADE)**

| # | Gate | Fail condition |
|---|---|---|
| VG1 | Event verified | Not confirmed from the primary source or an established outlet; possible hack, parody or deepfake (→ 21.30) |
| VG2 | CA source | CA came from a DM, a reply, or an account you can't tie to credible consensus (→ 21.25) |
| VG3 | Rug gates | Any hard gate in the rug model fails (→ 17.26 Table A) |
| VG4 | Rug band | Rug score in the 🔴 Extreme band |
| VG5 | Manufactured hype | Evidence the visible hype is *mostly* manufactured (bot replies dominate, synchronised paid wave with promoter wallets that pre-bought) (→ 21.30) |
| VG6 | Ethical/legal line | Token exploits a tragedy, a death of a private person, a minor, or uses a real person's identity in a way you consider wrong; or the subject has already taken legal action |
| VG7 | Personal limits | Daily loss limit hit, or you're tired/tilted (→ 14.5) |

**Table B — Weighted factors (score 0–3; points = weight × score ÷ 3)**

| # | Factor (weight) | 0 | 1 | 2 | 3 |
|---|---|---|---|---|---|
| V1 | Event reach & magnitude (12) | Niche CT-only moment | One community or platform | National news in one major market, or trending on one big platform | Global/multi-platform, mainstream TV, top trend in several countries |
| V2 | Emotional charge (10) | Neutral | Mildly funny/interesting | Strong single emotion (cute, absurd, outrage, awe) | Intense *and* shared: people feel compelled to repost and take sides (→ 21.3) |
| V3 | Simplicity & remixability (10) | Needs explaining | Understandable with context | One image/phrase, easily edited | Instantly iconic; already being remixed into formats/stickers/sounds |
| V4 | Name & ticker (6) | Long, ambiguous, many spellings | Usable but clunky | Short, matches the meme | One obvious word everyone already uses (→ 21.16) |
| V5 | Identity & community fit (6) | No group adopts it | Weak fit | Fits an active meta/community (animal, AI, political, culture) | Becomes an identity badge ("I'm a ___ holder") (→ 7.2) |
| V6 | Source proximity (10) | Subject hostile or legally active | Subject unaware/unlikely to engage | Subject or creator engages playfully, or near-subject accounts share it | Subject/creator explicitly acknowledges *this* CA (verify!) (→ 21.20) |
| V7 | Crossover potential (8) | Crypto-only | Some non-crypto chatter | Mainstream outlets covering the event | Mainstream coverage of the *coin itself*, new buyers onboarding (→ 21.14) |
| V8 | Organic social velocity (15) | Flat or falling | Rising but mostly bots/paid | Rising across varied, aged accounts | Accelerating, organic, multi-platform, replies full of real people (→ 21.9, 21.11) |
| V9 | Canonical status & liquidity gravity (13) | One of many equal copies | Leading on one metric only | Clear leader on volume/holders, CA consensus forming | Undisputed canonical: CA consensus, deepest liquidity, copies fading (→ 21.18, 21.21) |
| V10 | Market context & meta fit (10) | Memes cold, liquidity leaving | Mixed | Chain/meta active | Hot meme season on this chain and meta (→ 7.4, 7.6, 21.23) |

**Table C — Penalties (subtract from total)**

| Penalty | Points |
|---|---|
| Subject or creator has publicly disowned the token or objected to its use (→ 21.20) | −15 |
| IP/copyright or legal dispute publicly threatened | −10 |
| Token is a beta/derivative ("the wife", "the son") rather than the main narrative (→ 21.26) | −10 |
| Lives on a chain without current mindshare for this narrative (→ 21.23) | −5 |
| More than 6 hours since the event with no clear leader | −5 |
| Name previously used for a big coin that collapsed ("burned" name) | −5 |

**Table D — Bands → action** (illustrative; calibrate on your own data)

| Total | Band | Virality multiplier | Action |
|---|---|---|---|
| 0–39 | ⚪ Weak | 0× | PASS |
| 40–54 | 🔵 Interesting | 0× now | WATCH: set a re-score trigger |
| 55–69 | 🟡 Good | 0.25× | Small, fast-exit trade |
| 70–84 | 🟠 Strong | 0.5× | Normal hype trade with ladder |
| 85–100 | 🔴 Exceptional | 1.0× | Full unit — still capped by bankroll rules (→ 8.2) |

**Worked example (hypothetical — the event, tokens and numbers are invented)**
- **Event:** a zoo's penguin chick, nicknamed "Biscuit", escapes and is filmed waddling through a supermarket. The clip trends in the UK and US within three hours; two national outlets cover it.
- **Candidates (Solana and Base):** **$BISCUIT (Solana)**: 40 min old, $2.1M mcap, ~3,400 holders, volume ~5× the next copy, CA shared by several credible accounts. **$BISC (Solana)**: $300k, mostly one KOL's followers. **$BISCUIT (Base)**: $600k, launched 10 minutes after the Solana token.
- **Gates for $BISCUIT (Solana):** event verified on the zoo's own account and by news outlets ✅; CA from consensus, not DMs ✅; rug gates pass ✅; rug score 28 (🟡 Moderate, 0.5×) ✅; replies mixed but mostly real ✅; no ethical/legal red line ✅; within daily limits ✅.

| Factor | Evidence | Score | Points |
|---|---|---|---|
| V1 Reach (12) | National news UK, trending US | 2 | 8.0 |
| V2 Emotion (10) | Very cute and funny; widely shared | 3 | 10.0 |
| V3 Simplicity (10) | One clip, one name, already remixed into stickers | 3 | 10.0 |
| V4 Name/ticker (6) | $BISCUIT matches nickname; one spelling | 2 | 4.0 |
| V5 Identity (6) | Fits active animal meta | 2 | 4.0 |
| V6 Source (10) | Zoo hasn't engaged; unlikely to endorse | 1 | 3.3 |
| V7 Crossover (8) | Mainstream covering the event, not the coin | 2 | 5.3 |
| V8 Velocity (15) | Mentions rising across aged accounts; some bot replies | 2 | 10.0 |
| V9 Canonical (13) | Clear volume/holder leader; CA consensus forming | 2 | 8.7 |
| V10 Context (10) | Solana memes active, animal meta warm | 2 | 6.7 |
| **Total** | No penalties apply | | **70.0** |

- **Band:** 70.0 is within 2 points of the 70 edge, so the rule says use the lower band: 🟡 Good, 0.25×.
- **Final size:** unit × 0.25 (virality) × 0.5 (rug Moderate) = **0.125 unit**. If your unit is £200, that's £25 — deliberately small for a 40-minute-old token.
- **Re-score triggers written in advance:** zoo or keeper acknowledges a token (V6 → 2–3, or → penalty if they object); mainstream coverage of the coin (V7 → 3); a rival copy overtakes on volume (V9 → 1); velocity stalls while price rises (V8 → 1, warning).
- **The copies:** $BISC scores V9 = 1 and takes the beta penalty (−10) → mid-40s, WATCH at most. $BISCUIT (Base) gets the mindshare penalty (−5) and V9 = 1 → low 50s, WATCH.
- **Honest outcome range:** in a case like this, plausible paths include a run of several times as the mainstream wave arrives, a fade to near zero within a day as attention moves on, or the zoo objecting and the coin collapsing. The score improves your odds of being in the right copy; it does not tell you which path happens.

**Why it's good**
- Forces you to separate **"is this a good meme?"** from **"is this a safe token?"** and **"is this the right copy?"** — the three questions people most often blur together.
- Makes the most-cited drivers of past winners — emotion, simplicity, crossover, canonical status (→ 21.3, 21.18, 21.19) — explicit and weighted.
- Penalties encode lessons from documented failures (subjects objecting, derivative plays, burned names) so you don't relearn them with money.
- Gives you a structure for **re-scoring as the narrative evolves**, which is where most hype P&L is made or lost.
- Logging factor scores creates data for calibration instead of anecdotes.

**Why it's bad / risks / limitations**
- **Subjectivity:** V2, V3 and V5 are judgement calls; two traders can score the same meme differently. Written bands and one-line evidence reduce, but don't remove, this.
- **Survivorship bias in the weights:** the factors come from studying winners. Many losers had the same features (cute animal, mainstream coverage) and still went to zero. Without your own data on losers, weights are educated guesses.
- **Reflexivity:** V8 and V9 partly measure price action itself; a pumping chart raises the score, which can push you to buy tops. That's why gates and penalties exist and why canonical status is weighted below velocity plus emotion combined.
- **Manipulation targets the inputs:** bots inflate velocity, paid KOLs fake consensus, deepfakes fake source proximity (→ 21.30). A score built on gamed inputs is worse than none because it feels rigorous.
- **False precision:** 68 vs 72 is noise. Use bands, and treat band edges conservatively.
- **Time decay:** a score is valid for minutes to hours in a live narrative; a stale score is a trap.

**Expert notes**
- **Opportunity × risk matrix:** only 🟠/🔴 virality *and* 🟢/🟡 rug risk deserve meaningful size. High virality + 🟠 rug risk = tiny scalp at most; anything in 🔴 rug = no trade, however viral.
- **Calibrate after 50–100 scored candidates** (including PASSes): for each band, record how many did ≥3× from your hypothetical entry within 7 days and how many lost ≥70%. If 🟠 and 🟡 perform the same, your factors aren't discriminating.
- **Track factor-level hit rates.** You may find V9 (canonical) and V8 (organic velocity) carry most of the signal in your data while V4 (ticker) carries little; reweight accordingly, with recent months weighted more heavily.
- **Score velocity's direction, not just level.** Decelerating mentions while price still rises is a classic late-stage divergence (→ 21.8, 21.9); score V8 down when acceleration turns negative.
- **Keep V6 honest:** "the subject liked a post" is not an endorsement; only a clear, verifiable acknowledgement of *this contract* earns a 3, and fake endorsements are a common scam (→ 21.20, 21.25).
- **Separate first-wave and second-wave cards.** First-wave scoring leans on V1–V3 (the event); second-wave scoring leans on V7–V9 (crossover and canonical status). Using one card for both muddles both.
- **Base rates beat stories.** Most events that spawn coins produce no durable winner; even strong animal or celebrity events often produced a winner that later fell a long way from its peak (→ 7.13, 13.17). Keep "full unit" genuinely rare.
- **Pair with exit rules:** a score that justifies entry should also define what drop in score triggers exit (e.g. total falls 15+ points or any factor falls two levels).
- **Don't let one factor rescue a weak card.** If the total is under 55, a single 3 in V1 ("it's on every news channel") is not a reason to override; mainstream reach without a canonical token is a common trap.
- **Version your card.** Note the date and version on each logged score so you can tell whether performance changed because the market changed or because you changed the model.

**Real examples**
- **CHILLGUY (November 2024):** strong on emotion, simplicity and identity, but the artist behind the character publicly objected to its use for a token; the price fell sharply after. In this model that's the −15 "subject disowns" penalty plus a likely IP penalty (→ 21.20).
- **MOODENG (September 2024):** scored highly on emotion, simplicity and mainstream crossover (zoo, TikTok, international news). Many copycats launched on several chains; the Solana token that won canonical status captured most of the value, illustrating V9 (→ 13.15, 21.18).
- **PNUT (November 2024):** the event had unusual reach because it became a political talking point in the US; crossover (V7) and canonical status (V9) grew over days, and a major exchange listing reinforced the leader. Many squirrel copies and derivatives failed (→ 13.15).
- **GOAT / Truth Terminal (October 2024):** the AI agent's engagement with the token functioned as "source proximity" for a novel meta (V5 identity fit with AI-agent culture); this kind of endorsement is unusual and hard to verify in general (→ 13.8).
- **HAWK (December 2024):** high reach and source proximity (the personality herself promoted it) did not protect buyers from concentrated supply and a fast collapse; the rug axis, not the virality axis, was decisive (→ 13.14).

**Related**
→ 17.26 Rug-risk scoring model · → 18.25 Scoring early candidates · → 20.23 Decision matrix & combined score · → 21.3 Anatomy of a viral meme · → 21.9 Social velocity · → 21.15 Meme-quality scoring · → 21.18 Canonical-token problem · → 21.20 Source acknowledgement · → 21.32 Master SOP

---

## 21.30 — Manipulation, sybil networks, deepfakes & AI-generated hype ⏳

**Level:** 🔴 Expert

**What it is**
- **Manufactured hype** is attention that looks organic but is produced or paid for to make buyers believe demand is real. It's the main way people turn your virality signals against you (→ 21.11 for the intermediate view).
- **Sybil / bot networks:** many accounts controlled by one operator (or a few), used to fake mentions, replies, likes, follower counts and "community". Increasingly they are run with large language models (LLMs), so posts are varied and fluent rather than copy-pasted.
- **Engagement farms and raid groups:** humans or bots paid (in cash, tokens or "points") to flood a target's replies, trend a hashtag or reply to big accounts with a ticker.
- **Undisclosed paid promotion:** KOLs, callers and channels paid to post without saying so, often having been given or allowed to pre-buy tokens they sell into the post (→ 11.7, 18.19).
- **AI-generated hype:** LLM-written threads, fake "analysis", AI-generated images/videos of celebrities with a token, and AI "agents" whose output may be partly or wholly steered by humans.
- **Deepfakes and impersonation:** synthetic video or voice of real people (most commonly Elon Musk in crypto scams), fabricated screenshots of posts or headlines, look-alike accounts, and genuinely **hacked** accounts of real people and brands.
- This topic teaches **detection**. Running these operations is deceptive and can be unlawful (e.g. the US FTC rule against buying or selling fake social-media indicators, UK consumer law on fake reviews, fraud law and the UK financial-promotion regime — → 21.31).

**What it's used for**
- Protecting your **virality score inputs** (velocity, canonical consensus, source proximity) from being gamed (→ 21.29 gate VG5).
- Spotting **coordinated exits**: bot and paid waves are often timed to give insiders buyers to sell into (→ 9.5, 17.22).
- Avoiding **fake-endorsement and hacked-account traps**, which can create minutes of extreme, real buying before collapsing.
- Discounting "community" that will vanish when the payments stop (→ 11.1).

**How to use it — a detection workflow (run on any candidate you're about to score)**
1. **Account-level check on the 20 most visible posters and repliers.** Look at account age, join-date clustering (many created the same week), handle patterns (name + long digit strings), default or AI-looking avatars, follower/following ratios, bios with copy-paste phrases, and recent handle or display-name changes. X's "About this account" panel (rolled out November 2025) shows a country/region and other account history ⏳ — X has said location may be inaccurate (e.g. VPNs), so treat it as one clue, not proof.
2. **Content-level check.** Read 50 replies. Look for templated structure, the same emojis in the same order, CA + "🚀 next 100x" with no reference to the actual post, replies that don't match the post's content, and LLM tells (generic enthusiasm, "Absolutely! This is…", refusals like "as an AI language model" left in by sloppy operators).
3. **Timing check.** Sort posts mentioning the ticker by time. Organic spread is lumpy and grows; manufactured waves arrive in tight bursts (dozens of posts in one or two minutes), often at round times or right after a liquidity event.
4. **Network check.** Do the same accounts like and repost each other? Do they all follow the same small set of accounts? Tools that map interactions (and simple manual sampling of "who liked this") reveal follow-rings and co-repost clusters.
5. **Engagement-vs-economy check.** Compare social numbers with on-chain numbers: 20,000 likes but 400 holders, or 2 million views but flat unique buyers, means the attention isn't converting — or isn't real (→ 6.10, 6.12).
6. **Promoter-wallet check.** For KOLs who posted, check (where wallets are known or labelled in your terminal) whether they bought before posting and sold into the post (→ 18.18, 18.19). Synchronised posts within minutes by "unrelated" accounts suggest a paid campaign.
7. **Media authenticity check.** For any video, image or screenshot of a real person "endorsing" a token: find the original on the person's own verified account; reverse-image-search frames; check lip-sync, hands, text and audio artefacts; look for Content Credentials (C2PA) metadata where platforms show it ⏳ — absence proves nothing, presence can help.
8. **Hacked-account check.** If a real, verified brand or celebrity posts a token: does it fit their history and tone? Is it posted at an odd hour, with replies disabled, or deleted quickly? Has the person, brand or their staff posted elsewhere (another platform, official site) to confirm? Until confirmed, treat it as compromised.
9. **Decide.** If manufactured activity looks like the *majority* of visible hype, the candidate fails gate VG5. If it's a minority on top of real interest, score V8 (velocity) down a level and expect volatility when the paid wave ends.

**Detection cheat-sheet**

| Signal | Organic tendency | Manufactured tendency |
|---|---|---|
| Account ages | Mixed; many years old | Clustered creation dates; many under a few months |
| Reply content | References the post, jokes, disagreement | Generic praise + CA, off-topic, templated |
| Timing | Builds and decays gradually | Bursts of dozens in a minute; repeated at intervals |
| Sentiment spread | Some sceptics and FUD | Near-uniform positivity; critics swarmed |
| Network | Diverse follow graphs | Dense mutual follows; same few accounts followed |
| Social vs on-chain | Views/likes roughly track holders/buyers | Huge views, few buyers; or holders inflated by dust wallets |
| KOL posts | Staggered, varied wording | Same hour, similar wording, promoters pre-bought |
| "Endorsements" | On the person's own account, consistent history | Screenshots, clips, look-alike handles, new account |

**Why it's good**
- Most of these checks are free, take a few minutes and can be done by hand.
- They protect the inputs your whole scoring system depends on; a clean V8 and V9 are worth far more than a high but faked one.
- They help you **time exits**: when a known paid wave ends, organic demand is what's left, and that's usually far less (→ 21.8).
- Recognising AI-generated content is a durable skill as LLM-written spam keeps growing across platforms.
- Hacked-account and deepfake awareness prevents the single biggest *fast* loss in hype trading: buying a token the "celebrity" never had anything to do with.

**Why it's bad / risks / limitations**
- **AI text detectors are unreliable.** The 2023 fox8 study (below) found state-of-the-art classifiers failed to tell the botnet's LLM posts from human ones. Don't trust "AI-detector says human"; use behaviour and network signals instead.
- **Real communities look botted sometimes:** raids by genuine holders, emoji culture and copy-paste memes are normal in crypto. Over-flagging makes you miss organic runners.
- **Platform signals change** ⏳: verification badges can be bought, location panels can be wrong, API access for researchers has been restricted, and third-party bot-detection tools come and go.
- **Sophisticated operations use aged, purchased or hijacked accounts** with real histories, defeating age-based checks.
- **You can't see private payments.** Undisclosed promotion is, by design, hidden; you infer it from patterns and wallet behaviour, which can be wrong.
- **Defamation risk:** publicly accusing a named person of running bots or taking undisclosed payment on weak evidence can have legal consequences. Act on your conclusion privately; report to platforms.

**Expert notes**
- **Bot hype isn't automatically bearish short term.** Manufactured waves can push price up for minutes to hours, and some organic runners also had bots on them. The question is whether **organic demand exists underneath**; size and exits should assume the paid part disappears.
- **Watch reply-sniping of big accounts:** when a large account posts anything, ticker-spam replies appear within seconds. A token whose "virality" is mostly replies under other people's posts has little real narrative.
- **Measure unique-human proxies:** distinct accounts older than a year, with normal posting histories, mentioning the ticker per hour is a better velocity measure than raw mentions (→ 21.9).
- **"Points" and shill-to-earn schemes** (raid bots that reward posting) create real humans posting for pay; they look organic account-by-account but fail the timing and content checks.
- **AI-agent tokens need extra scepticism.** An "autonomous" agent's posts may be edited, prompted or fully written by its operator; agents have also been manipulated by prompt injection in replies. Treat agent "endorsements" as statements by whoever controls the agent (→ 13.8).
- **Deepfake livestreams** often reuse real interview footage with a synthetic voice and a QR code or "send X, receive 2X" overlay. Any giveaway asking you to send crypto first is a scam, regardless of how real the video looks (→ 9.10).
- **Fake screenshots are cheap.** Tweet and headline generators make perfect-looking images. If you can't click through to the original post, it didn't happen for trading purposes.
- **After a hacked-account post, the token often belongs to the hacker.** On-chain, look for the deployer or a linked wallet holding a large share of supply bought at launch — the GRIMACE pattern below.
- **Sybil holders, not just sybil posters:** holder counts can be inflated with thousands of dust wallets; check the holder-size distribution, not the count (→ 9.8, 17.13).
- **Keep a personal blocklist** of accounts and wallet clusters you've seen in manufactured campaigns; repeat operators reuse infrastructure (→ 17.29).

**Real examples**
- **fox8 botnet (study published 2023):** Indiana University researchers documented a network of roughly 1,140 X accounts that used ChatGPT to generate posts, largely promoting crypto-related content and suspicious "news" sites. It was exposed partly because operators left in self-revealing phrases like "as an AI language model"; the researchers noted AI-text classifiers failed to flag the posts and called it likely "the tip of the iceberg".
- **McDonald's Instagram / GRIMACE (21 August 2024):** McDonald's Instagram account was compromised and used to promote a Solana token as a "McDonald's experiment". The token reportedly spiked to roughly $20–25M market cap before collapsing; analysts reported the attacker had acquired a large share of supply at launch, and the hackers claimed about $700k in proceeds. McDonald's called it an isolated incident.
- **Twitter hack (July 2020):** attackers took over high-profile accounts (including those of Barack Obama, Joe Biden, Elon Musk and Apple) and posted a "send Bitcoin, get double back" scam. It's the template for verified-account crypto scams: real accounts, fake offers.
- **SEC X account (9 January 2024):** the SEC's X account was compromised (the SEC later attributed it to a SIM-swap of the associated phone number) and posted a false spot Bitcoin ETF approval, briefly moving the market. Even a regulator's own account can carry false information.
- **Musk deepfake "giveaways":** fraudulent YouTube livestreams using synthetic or edited Musk footage to promote crypto "doubling" schemes have been widely reported in recent years, often timed around real SpaceX or Tesla events.
- **X "About this account" (November 2025)** ⏳: when X began showing where accounts are based, users quickly noticed prominent accounts posting about one country's politics were based elsewhere — a reminder that "who's really talking" is often not what profiles suggest. X also acknowledged accuracy issues.

**Related**
→ 6.10 Volume authenticity · → 6.12 Social analysis · → 9.8 Fake volume & holders · → 9.9 Fake socials, bots & paid shills · → 9.10 Celebrity & impersonation scams · → 11.6 Raids & engagement farming · → 18.13 Social velocity: organic vs paid · → 21.11 Organic vs manufactured hype · → 21.25 Copycat traps · → 21.31 Ethics & law

---
## 21.31 — Ethics & law: promotion, disclosure & UK finfluencer rules ⏳

**Level:** 🔴 Expert

**What it is**
- The legal and ethical rules that apply when anyone **talks publicly about a token in a way that encourages others to buy it** — posts, threads, Spaces, livestreams, Telegram calls, TikToks, memes, raids — especially when paid or holding the token.
- In the **UK**, the core rule is the **financial promotion restriction** in section 21 of the Financial Services and Markets Act 2000 (FSMA). Since **8 October 2023**, "qualifying cryptoassets" — a broad category that, in general, covers fungible, transferable tokens such as meme coins — have been inside that regime.
- In the **US**, the main tools are **disclosure rules** (FTC endorsement rules for any product; SEC anti-touting rules where a token is a security), plus fraud and manipulation law.
- **Ethics** goes further than law: even where a post is lawful, undisclosed conflicts, selling into your own call and fake engagement harm the people who trust you.
- This builds on → 12.2 J (FCA rules), 12.7, 12.8, 12.11 and 11.13; here the focus is the practical line for a UK-based trader who posts about hype coins. **This is general information, not legal advice**; laws and guidance here change often ⏳.

**What it's used for**
- Knowing when your public posting becomes a **regulated activity** (and potentially a criminal offence in the UK).
- Recognising **unlawful promotion by others** — a strong signal about who you're dealing with (→ 21.30).
- Setting a **personal code** if you share calls, run a channel or are approached for paid promotion.
- Understanding the **enforcement trend** against finfluencers in the UK and elsewhere.

**How to use it — UK essentials**
1. **Know the test.** A financial promotion is, broadly, a communication made *in the course of business* that *invites or induces* someone to engage in investment activity (e.g. buy a qualifying cryptoasset). It applies to communications capable of having an effect in the UK, including those made from overseas ⏳.
2. **Know the lawful routes.** Since October 2023, a cryptoasset promotion to UK consumers must, in general, be (a) communicated by an FCA-authorised firm, (b) approved by an authorised firm that has permission to approve promotions, (c) communicated by a cryptoasset business registered with the FCA under the Money Laundering Regulations, or (d) fall within a narrow exemption. An ordinary person posting a ticker with "buy now" fits none of these.
3. **Know the firm-side rules** that lawful promotions must meet (they show you what a compliant crypto ad looks like): the prescribed risk warning, a risk summary, no incentives to invest (e.g. refer-a-friend bonuses), a 24-hour cooling-off period for first-time investors with a firm, client categorisation and an appropriateness assessment (→ 12.2 J).
4. **Assume payment makes it "business".** The FCA's finfluencer guidance (**FG24/1**, March 2024) explains that people who are paid or otherwise rewarded (money, free tokens, affiliate commissions) to promote are likely to be acting in the course of business. Promoting your own bags to grow a following you monetise can also raise the question.
5. **Memes and short formats count.** FCA guidance on crypto promotions (FG23/3) and FG24/1 make clear that social-media content, including memes, short videos and stories, can be financial promotions and must be fair, clear and not misleading ⏳.
6. **Disclaimers don't cure it.** "Not financial advice" or "DYOR" does not turn an unlawful promotion into a lawful one; the FCA looks at the substance.
7. **Penalties:** communicating an unlawful financial promotion can be a criminal offence (up to two years' imprisonment and/or a fine), and the FCA can issue public alerts and ask platforms to remove content.
8. **Advertising and consumer law also apply.** The ASA/CAP Code requires ads to be obviously identifiable (e.g. "#ad" up front). Under the **Digital Markets, Competition and Consumers Act 2024**, from **6 April 2025** commissioning or publishing fake consumer reviews and concealed incentivised reviews are banned practices, with the CMA able to impose fines directly ⏳.
9. **Fraud law sits behind everything.** False claims ("LP locked", "team doxxed", "listing confirmed") made to get people to buy can be fraud by false representation under the Fraud Act 2006, regardless of the crypto rules (→ 12.8).
10. **Watch the coming regime.** The UK's full authorisation regime for cryptoasset activities, including admissions/disclosures and a crypto market-abuse regime, is scheduled to start on **25 October 2027** ⏳ (→ 12.7). Expect promotion, manipulation and disclosure expectations to tighten further.

**How to use it — US and EU essentials**
1. **FTC (any product, including tokens):** the Endorsement Guides (revised June 2023) require clear and conspicuous disclosure of any **material connection** — payment, free tokens, an allocation, employment, family ties — in the post itself, not buried in a bio.
2. **FTC fake-indicator ban:** the Trade Regulation Rule on the Use of Consumer Reviews and Testimonials, **effective 21 October 2024**, prohibits selling or buying fake indicators of social-media influence (e.g. bot followers or views) for commercial purposes where the buyer knew or should have known they were fake; civil penalties apply per violation ⏳.
3. **SEC anti-touting (Securities Act s17(b)):** promoters of a *security* must disclose what they were paid. The SEC staff's February 2025 statement says typical meme coins as it described them aren't securities, so s17(b) may not apply to them — but tokens sold with profit promises, roadmaps or revenue features can still be securities (→ 12.7) ⏳.
4. **Fraud and manipulation:** CFTC anti-fraud powers, DOJ wire-fraud charges, state laws and private class actions all reach paid pump-and-dumps and misleading promotion regardless of securities status (→ 12.8, 12.11).
5. **EU:** MiCA's market-abuse rules for crypto-assets admitted to trading include disseminating false or misleading information (including online) and, broadly, voicing an opinion on a token you've positioned in without disclosing the conflict. The EU AI Act's transparency obligations, including labelling deepfakes, are scheduled to apply from **2 August 2026**, subject to any changes to the timetable ⏳.

**A personal code for traders who post publicly** (practical, not a legal safe harbour)
1. If anyone pays or rewards you to mention a token, **don't**, unless you're working within a compliant route and disclose it clearly. In the UK, a paid crypto shill to UK followers is very likely unlawful even with "#ad".
2. If you hold what you discuss, **say so** in the post: what, roughly when, and that you may sell at any time.
3. **Never sell into your own call** within a window you set (e.g. 24 hours), and never buy just before posting to sell to followers. That is the pattern regulators describe as scalping/manipulation.
4. **No price targets, "next 100x", or guarantees.** Prefer analysis, risks and process over calls.
5. **No fake engagement, ever**: no bought followers, bot replies, raid farms or alt accounts (→ 21.30).
6. **Don't promote tokens about tragedies, private individuals or minors**, or that use real people's identities or artists' work without permission (→ 21.29 gate VG6).
7. **Keep records** of what you posted, when you traded and any payments received.

**Why it's good**
- Knowing the rules keeps you out of the FCA's increasingly active enforcement against finfluencers.
- Unlawful or undisclosed promotion is a **strong red flag** about a token: teams paying for illegal promotion to UK audiences are rarely careful elsewhere.
- Disclosure norms protect your audience and, over time, your credibility; people who disclose and don't dump tend to keep followings longer.
- Clear personal rules remove the temptation when a paid offer arrives in your DMs.

**Why it's bad / risks / limitations**
- **Grey areas are real.** Where neutral commentary ends and "inducement" begins is not always obvious; neither is when a hobbyist becomes "in the course of business". Take legal advice if you monetise any crypto content.
- **Enforcement is uneven.** Offshore promoters and anonymous channels reach UK users daily with little consequence, which can make the rules feel optional. They aren't, for you.
- **Compliance makes you slower and less "viral"** than people breaking the rules; disclosed posts perform worse.
- **Jurisdiction stacking:** a post can be seen in the UK, US and EU at once; different rules apply simultaneously.
- **Laws are moving fast** ⏳: the UK 2027 regime, US market-structure legislation and EU AI Act implementation can all change what's required.

**Expert notes**
- **The UK regime targets the communicator, not just the token.** That's why the FCA's tools are alerts, platform takedown requests, interviews under caution and prosecutions of individuals.
- **"For UK eyes" is wide.** An X post visible in the UK, a Telegram channel with UK members or a livestream watched in the UK can be "capable of having an effect" here. Geoblocking and clear non-UK targeting are what serious operators use; tweets can't easily do either.
- **Payment in tokens is still payment.** A free allocation, a "presale whitelist" or a share of creator fees in return for posting is a material connection (FTC) and points towards "in the course of business" (FCA).
- **The precedent cases so far are not about meme coins specifically,** but the legal mechanics are the same; the FCA has explicitly included crypto in its finfluencer work ⏳.
- **Platform rules add another layer:** X, YouTube, TikTok and Meta have their own paid-partnership labels and financial-product ad policies ⏳; ignoring them risks bans even where law is unclear.
- **For defence, treat clear rule-breaking as a signal:** a KOL posting UK-visible paid calls without disclosure has shown you how they treat their followers. Assume they will sell into you (→ 18.19).
- **Regulators coordinate internationally:** the FCA's 2025 and 2026 weeks of action against finfluencers involved multiple overseas regulators.
- **Record-keeping protects you too:** if a token you mentioned later rugs, a timestamped record showing you disclosed holdings and didn't trade around the post is valuable.
- **Tax interacts:** payments for promotion (cash or tokens) are generally taxable income for UK taxpayers, separate from any capital gains on trading (→ 12.2).

**Real examples**
- **FCA crypto promotions regime launch (October 2023):** the FCA said it issued **146 alerts** about potentially illegal cryptoasset promotions in the first 24 hours; a law-firm analysis later reported roughly 1,700 alerts in the first year, with only about half resulting in takedowns (secondary figure).
- **First UK finfluencer prosecution (May 2024):** the FCA charged nine people, including several reality-TV personalities, over Instagram promotion of an unauthorised trading scheme (contracts for difference, not crypto). It's the leading example of s21 being used against influencers; defendants reportedly denied the charges and a trial date was later set ⏳.
- **FCA-led international week of action (June 2025):** the FCA reported over 650 takedown requests to social-media platforms, action against more than 50 finfluencer websites, three arrests with City of London Police and criminal proceedings authorised against three more individuals. A further week of action in **April 2026** reported 120 account takedown requests covering over 1,200 illegal adverts ⏳.
- **Kim Kardashian (October 2022):** settled SEC charges for $1.26M over an undisclosed paid Instagram promotion of EthereumMax (EMAX). **Floyd Mayweather Jr. and DJ Khaled (2018)** settled SEC charges over undisclosed payments for promoting ICOs.
- **John McAfee:** the SEC charged him in 2020 over undisclosed paid promotion of ICOs, and US prosecutors in 2021 charged him with fraud involving a scheme to tout tokens on Twitter he had bought and then sell into the resulting price rise; he died in 2021 before trial.
- **HAWK and LIBRA (December 2024, February 2025):** both led to lawsuits and investigations naming launch teams and promoters (→ 13.11, 13.14), showing that civil and regulatory risk follows promoters, not only token creators.

**Related**
→ 11.7 KOL marketing · → 11.13 Ethics & disclosure · → 12.2 UK tax & FCA rules (J) · → 12.7 Regulators' view · → 12.8 Market manipulation law · → 12.11 Legal risk for promoters/KOLs · → 21.30 Manipulation detection

---

## 21.32 — The master hype-trading protocol (full SOP)

**Level:** 🔴 Expert

**What it is**
- The **standard operating procedure (SOP)** that ties Section 21 together: from the radar firing on a viral event, through verification, candidate selection, gates, scoring and sizing, to managing the trade through the hype lifecycle and exiting by rule — then learning from it.
- It runs **alongside** the rug-avoidance SOP (→ 17.32) and the early-winners process (→ 18.25–18.30). Where they overlap, the stricter rule wins.
- It's built around one honest premise: **you can't predict virality; you can only choose better candidates, size so you survive being wrong, and exit before attention leaves.**
- Every phase has an **output** (go / watch / pass / exit) and a **log entry**. If a phase's output is unclear, the default is the safer option.

**What it's used for**
- Running hype trades the same way every time, especially when tired, excited or on a losing streak.
- Making exits as systematic as entries — in hype trading most money is lost by **holding through the decay**, not by bad entries (→ 21.8, 14.4).
- Creating a complete record for post-mortems and model calibration (→ 17.29, 18.30).
- Teaching yourself where your process breaks: the log shows which phase you skip.

**How to use it — the protocol**

*Phase 0 — Readiness (daily, before you trade)*
1. Check your bankroll, unit size and daily loss limit; if the limit is hit or you're tilted, the protocol ends here (→ 14.9, 14.5).
2. Fund the trading wallet only; set slippage/priority presets; open terminal, radar, scorecards and journal (→ 21.28 readiness).
3. Refresh the "watched names" and "pre-mapped tickers" lists; prune noisy radar sources (→ 21.27).
4. Check market context: are meme volumes on your chains rising or falling this week? Note it for V10 (→ 7.4, 7.6).

*Phase 1 — Detect*
5. Radar fires. Act-now alerts require two independent layers; single-layer alerts go to review (→ 21.27).
6. Start the five-minute clock and open a journal entry with the alert time.

*Phase 2 — Verify the event (0:00–0:45)*
7. Confirm from the primary source's own account or an established outlet; check handle, time, tone and whether it's old content.
8. Run the hacked-account and deepfake checks for any celebrity/brand "token" post (→ 21.30). Unverified = PASS.

*Phase 3 — Classify & pre-score (0:45–1:30)*
9. Name the event type and run the three quick questions (talk tomorrow? one word/image? strong feeling?).
10. Check whether this subject or name has a past coin (burned name? existing liquid token that may react?).

*Phase 4 — Find candidates & the canonical (1:30–2:30, then 3:30–4:15)*
11. Search tickers/names across chains with mindshare; list the top three candidates by volume and unique holders (→ 21.19, 21.23).
12. Take CAs only from credible consensus or the subject's own accounts; never from DMs or replies (→ 21.25).
13. Judge canonical status: volume share, CA consensus, liquidity gravity, whether copies are fading (→ 21.18, 21.21). No clear leader → WATCH.

*Phase 5 — Gates (2:30–3:30)*
14. Run the 60-second rug check and the rug model's hard gates on the leader (→ 16.2, 17.26). Any fail = that token is out.
15. Run the virality gates VG1–VG7, including the manufactured-hype check (→ 21.29, 21.30).

*Phase 6 — Score & size (4:15–5:00)*
16. Score virality (→ 21.29) and rug risk (→ 17.26). Final size = unit × virality multiplier × rug multiplier; at band edges use the lower band.
17. Write the trade plan: entry, size, take-profit ladder, invalidation, time stop and the re-score triggers.

*Phase 7 — Enter*
18. Enter with preset slippage; if the fill would exceed your max slippage, don't chase — re-evaluate as a WATCH (→ 5.8, 5.11).
19. Consider splitting entries (e.g. half now, half only if the canonical status firms up) rather than one all-in click.
20. Immediately set alerts: price, liquidity, dev/top-holder/bundle sells and known promoter wallets (→ 17.27).

*Phase 8 — Manage (while the narrative is live)*
21. Re-score virality every 30–60 minutes and at each trigger (subject response, mainstream coverage, KOL wave, listing rumour, rival copy surge).
22. Track the hype lifecycle stage — spark, ignition, mania, peak, decay — using social velocity versus price (→ 21.8, 21.9).
23. Take initial profits on schedule (e.g. recover the stake at 2–3×), then ladder the rest (→ 8.5, 8.6, 18.28).
24. Never add size because the price went up without a *new* positive trigger; adding on excitement is how winners become round-trips.

*Phase 9 — Exit (by rule, not feeling)*
25. Exit fully on any **hard exit** trigger (table below). Cut partially on **soft exit** triggers.
26. Respect the time stop: hype trades that don't make progress in the planned window are closed — attention rarely comes back on schedule.
27. Check liquidity before you need it: size your sells to the pool so you can actually get out (→ 18.29, 5.13).

*Phase 10 — Review*
28. Close the journal entry within 24 hours: event, scores, alerts, fills, what triggered the exit, P&L, and which phase (if any) you skipped.
29. Do a post-mortem on big losses, big wins and near misses; update blocklists, watched names and model weights (→ 17.29, 18.30).
30. Every 50 trades, recalibrate both scorecards on your logged outcomes and review whether hype trading is actually profitable for *you* after fees and tax (→ 8.15, 12.2).

**Hype-specific exit triggers**

| Type | Trigger | Action |
|---|---|---|
| 🔴 Hard | Any rug signal from monitoring (dev/insider dump, liquidity pull, authority change) | Exit all (→ 17.28) |
| 🔴 Hard | Subject or creator publicly disowns the token, or legal action announced | Exit all |
| 🔴 Hard | Event revealed as fake, hacked account, or deepfake | Exit all |
| 🔴 Hard | A rival copy clearly takes canonical status (volume and CA consensus move) | Exit all or rotate only after full re-run of gates |
| 🟠 Soft | Social velocity decelerating while price still rising (divergence) | Take a large partial |
| 🟠 Soft | Mainstream peak: TV/front-page coverage of the coin itself, family-and-friends buying | Take a large partial; tighten stops |
| 🟠 Soft | Paid KOL wave ends; promoter wallets selling | Take partial; re-score V8 |
| 🟠 Soft | Replies shift from memes to "when moon / dev do something" | Take partial |
| 🔵 Time | No new high within the planned window | Cut half or all as planned |

**The flow at a glance**
```
READY? ──no──► stop
  │yes
RADAR (2-layer) ──► VERIFY event ──fail──► PASS
                       │ok
                  CLASSIFY / pre-score ──weak──► WATCH/PASS
                       │
                  FIND candidates ──no leader──► WATCH (trigger set)
                       │
                  GATES (rug + VG1–7) ──fail──► PASS
                       │
                  SCORE (virality × rug) ──► SIZE ──► WRITE PLAN ──► ENTER
                                                              │
                                  MANAGE (re-score, lifecycle, ladder)
                                                              │
                                  EXIT (hard / soft / time) ──► REVIEW & RECALIBRATE
```

**Why it's good**
- Every known cause of hype-trading losses — fake events, fake CAs, rugs, wrong copy, oversizing, holding the decay — has a specific phase and rule against it.
- It's fast enough to use live (five minutes to entry) but strict enough to make PASS the common outcome.
- Exits are defined at entry, which counters the greed and sunk-cost biases that turn winners into round-trips (→ 14.4, 14.6).
- The review phase turns each trade into data, so the system improves instead of staying a set of opinions.
- It integrates the rest of the vault rather than duplicating it: rug model, canonical-token signals, lifecycle and law all slot in.

**Why it's bad / risks / limitations**
- **It can't create an edge that doesn't exist.** If, after fees, slippage and tax, your logged hype trades lose money, the correct output of the SOP is to stop hype trading or trade smaller and less often (→ 8.1).
- **It's slower than bots** by design; you'll miss many first candles.
- **Discipline decay:** after a few wins, people start skipping phases. The log is the only defence — check it.
- **Correlated risk:** many hype trades fail together when the overall meme market turns; the SOP's per-trade sizing must sit under a total-exposure cap (→ 8.3).
- **Parameter sensitivity:** thresholds (2–3× initials, 30–60 minute re-scores, time stops) are starting points that need tuning to your chains and the current market ⏳.
- **Mental load:** running this repeatedly is tiring; tired operators make the mistakes the SOP was built to prevent. Cap sessions.

**Expert notes**
- **Your edge, if any, is mostly in selection and exits**, not entry speed. Track separately: how often you picked the eventual canonical token, and how much of the peak-to-exit move you kept.
- **Two-position rule per narrative:** at most one main position and one optional established-token play (e.g. an older liquid token reacting to the same news). Buying five copies "to be sure" is paying five sets of fees for the same correlated bet.
- **Rotation needs a full re-run.** If a rival copy wins, moving to it is a *new trade* requiring all gates and scoring, not a reflex swap (→ 21.22).
- **Pre-commit to "house money" rules:** once initials are out, the remainder can ride the ladder, but never re-risk the initial stake on the same narrative.
- **Second-wave trades get their own card** (→ 21.29 expert notes): weight crossover and canonical status, demand a pullback-and-hold structure, and use smaller size because the easy multiple is gone (→ 18.23).
- **Night and weekend policy:** hype on US time hits the UK at night. Either size for "I'll be asleep" or set alerts that wake you (→ 17.27).
- **Never let a hype trade become an investment.** If you find yourself writing "long-term hold" on a news coin after it fell, that's sunk-cost talking (→ 14.6). The rare long-lasting memes earned that status over months (→ 7.14), not by your decision to stop selling.
- **Your public persona is part of risk.** If you post about trades, the 21.31 code applies; it also removes the conflict of trading against your own followers.
- **Audit sampling:** monthly, pick five random journal entries and check that every phase has evidence. If phases are routinely blank, your real process is not the SOP.
- **Tax-aware exits:** UK CGT, same-day and 30-day matching rules can make rapid re-entries into the same token complicated to track; keep transaction-level records (→ 12.2, 12.5).

**Real examples (how the SOP's rules map to documented events)**
- **TRUMP (January 2025):** Phase 2/4 (primary-source CA only) separated the official token from many fakes. The token was widely reported to have fallen a long way from its peak in the weeks and months after launch; a pre-written ladder and mainstream-peak trigger would have forced profit-taking rather than holding (→ 13.10).
- **CHILLGUY (November 2024):** the "subject disowns" hard-exit trigger fits the artist's public objection, after which the price fell sharply.
- **HAWK (December 2024) and LIBRA (February 2025):** fast collapses tied to concentrated, insider-linked supply. Phase 5 gates and Phase 7 monitoring are the defences; the virality score alone would not have saved you (→ 13.11, 13.14).
- **GRIMACE via hacked McDonald's account (August 2024):** the Phase 2 hacked-account check — "would this brand really do this, and is it confirmed elsewhere?" — is precisely the rule that avoids this class of loss (→ 21.30).
- **PNUT (late 2024):** a slow-burn event where patient WATCH outcomes and second-wave rules mattered; much of the reported move came weeks after the event, around mainstream crossover and a major listing (→ 13.15).
- **pump.fun livestream controversy (November 2024):** some creators staged harmful or dangerous stunts on livestreams to pump tokens, and pump.fun disabled livestreaming; it's a reminder that some "viral" content is manufactured precisely to move a chart, and that VG6 (ethical gate) is part of the SOP for a reason (→ 13.16).

**Related**
→ 14.10 Rules & routines · → 16.1 Pre-buy checklist · → 16.4 Exit plan template · → 17.32 Master rug-avoidance protocol · → 18.28 Exit planning for winners · → 21.8 Hype lifecycle · → 21.27–21.31 (this part)

---

## Part summary — key takeaways
- **Radar starts from events, discovery starts from tokens;** run both, and use the "two independent layers" rule to keep alerts meaningful (21.27).
- Profile and name changes of primary sources can matter as much as posts (Kekius Maximus); second waves on mainstream coverage often matter more than first-minute speed (PNUT).
- **You won't beat bots to the first block.** Your edge is verification, selection and exits.
- The **five-minute workflow** has a fall-through at every step; PASS is the default and the most common correct answer (21.28).
- **Verify first:** hacked brand accounts, false headlines and fake screenshots have all moved markets (GRIMACE, the SEC account hack).
- **Opportunity and risk are separate axes.** Score virality (21.29) and rug risk (17.26) separately and multiply their size multipliers; never let a great meme rescue a dangerous token.
- **Gates before scores:** an unverified event, a DM'd CA, a failed rug gate or mostly manufactured hype means no trade, however high the score.
- Penalties encode lessons: subjects disowning tokens (CHILLGUY), derivatives, burned names and the wrong chain.
- **Bots now write fluently.** Detect manipulation by behaviour, timing, networks and social-vs-on-chain mismatches, not by AI-text detectors (fox8).
- Treat any celebrity "token" post as possibly hacked or deepfaked until confirmed elsewhere.
- **In the UK, paid or business-like crypto promotion is regulated** under s21 FSMA since October 2023; disclaimers don't fix an unlawful promotion, and the FCA is actively pursuing finfluencers ⏳.
- In the US, disclosure of material connections (FTC) applies to any token; the FTC rule against buying fake followers/views has applied since October 2024 ⏳.
- **Personal code:** disclose holdings and payments, never sell into your own call, no fake engagement, no targets or guarantees.
- The **master SOP** runs Ready → Detect → Verify → Classify → Candidates → Gates → Score & size → Enter → Manage → Exit → Review.
- **Most hype losses come from holding the decay.** Define hard, soft and time exits before entry.
- Re-score as the narrative evolves; velocity decelerating while price rises is a key warning.
- Calibrate both scorecards on your own logged outcomes, including PASSes; if your hype trades don't make money after costs, the system's answer is to stop or shrink.
- **Not financial or legal advice.** Tools, platform features and laws marked ⏳ change fast — re-check before relying on them.

## Quick-reference card

**Radar (21.27)**
- Layers: primary social · aggregators · news · trends · culture · on-chain · market.
- Act-now only when two layers agree (e.g. news spike + keyword mint). Log every alert time.

**Five minutes (21.28)**
- 0:00 Verify → 0:45 Classify → 1:30 Candidates → 2:30 Rug gates → 3:30 Canonical check → 4:15 Decide & write → 5:00 else WATCH/PASS.
- No DM'd CAs. No unwritten trades. No size decisions made mid-hype.

**Scoring (21.29)**
- Gates VG1–VG7 → V1–V10 (weights 12/10/10/6/6/10/8/15/13/10) → penalties → bands.
- Bands: <40 PASS · 40–54 WATCH · 55–69 0.25× · 70–84 0.5× · 85+ 1.0×. Band edge → lower band.
- Size = unit × virality multiplier × rug multiplier (17.26).

**Manipulation checks (21.30)**
- Account ages & creation clusters · templated/off-topic replies · burst timing · follow-rings · views vs holders · KOLs pre-buying · original source for every "endorsement" · hacked-account sanity check.

**Law & ethics (21.31)** ⏳
- UK: s21 FSMA covers crypto promotions since 8 Oct 2023; paid = likely "business"; memes count; disclaimers don't cure; criminal offence risk.
- US: FTC material-connection disclosure; fake-indicator ban (from 21 Oct 2024); SEC s17(b) if a security.
- Code: disclose holdings/payments · don't sell into your call · no fake engagement · no targets.

**Exits (21.32)**
- 🔴 Hard: rug signal · subject disowns · event fake/hacked · rival takes canonical.
- 🟠 Soft: velocity/price divergence · mainstream peak · paid wave ends · replies turn to "when moon".
- 🔵 Time: no new high in planned window.
- Initials out at 2–3×, ladder the rest, never re-risk the stake on the same narrative.
