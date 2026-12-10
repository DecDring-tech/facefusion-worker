# 18 — Finding Early Winners · Part 4: 🔴 Expert Systems

> Parts 1–3 taught you what early winners looked like, which signals matter and where an edge can come from. Part 4 turns
> that into a **system**: a scorecard with a hard rug gate, an automated discovery pipeline, portfolio maths for
> power-law outcomes, exit and liquidity maths, a journal you can backtest, a catalogue of traps that pose as gems, and a
> single end-to-end SOP. After this part you should be able to run discovery as a repeatable, measurable process,
> and size it so that the usual outcome (most picks go to zero) doesn't knock you out.
> **Honesty first:** nobody can reliably find 100x coins. A good system improves your odds slightly and keeps you alive long
> enough for rare outliers to matter. All numbers below are illustrative unless stated. **Not financial advice.** UK reader: every
> disposal, including token-to-token swaps, is a CGT event (→ 12.2).

**Contents**
- 18.25 Building a scoring system for early candidates
- 18.26 Screeners, alerts & automated discovery pipelines
- 18.27 Sizing a gem portfolio: many small bets & power-law returns
- 18.28 Exit planning for winners: scaling out & holding through volatility
- 18.29 Liquidity reality: can you actually sell at that market cap?
- 18.30 Journaling & backtesting your discovery process
- 18.31 Traps disguised as gems
- 18.32 The master early-discovery protocol (full SOP)
- Part summary · Quick-reference card

---

## 18.25 — Building a scoring system for early candidates

**Level:** 🔴 Expert

**What it is**
- A written, weighted **candidate scorecard** that turns "this one feels good" into a number you calculate the same way every time, whatever your mood.
- It has two layers. **Layer 1 is a rug-risk gate**: pass/fail checks where any single fail means reject. **Layer 2 is a weighted opportunity score** from 0 to 100.
- The gate is deliberately *not* a weighted factor. Rug risk must never be "outweighed" by a great meme. A purely additive model will happily pass a 92/100 meme whose mint authority is still live.
- The score maps to an **action band** (full unit, half unit, watchlist or reject). It is not a price prediction and says nothing about *how far* a coin will run.
- It is a model of *your* edge. Start with sensible prior weights (below), then let your own journal re-weight them over time (→ 18.30).

**The rug-risk gate (Layer 1: every item must pass)**

| # | Gate check | Pass condition (thresholds are starting points ⏳) | Detail |
|---|---|---|---|
| G1 | Contract address verified | Same CA from ≥2 independent sources (launchpad page + project's own pinned post) | → 17.4 |
| G2 | No mint power | Solana mint authority revoked; EVM: no hidden/owner mint, ownership renounced or provably harmless | → 17.6, 17.18 |
| G3 | No freeze/seizure power | Freeze authority revoked; no permanent delegate, transfer hook or non-trivial transfer fee (Token-2022); no blacklist or adjustable tax | → 17.18, 17.19 |
| G4 | Liquidity can't be pulled | Still on bonding curve, or LP burned/locked with lock expiry verified on-chain | → 17.7, 17.25 |
| G5 | You can sell | Honeypot simulation clean and a tiny test sell succeeds; tax ≤ stated and immutable | → 17.8 |
| G6 | Concentration | Top 10 (excluding pool, curve and known CEX/lock accounts) ≤ ~25–30%; no single non-pool wallet > ~5% | → 17.9 |
| G7 | Insider supply | Bundled/sniper wallets still holding ≤ ~10–15% combined, and not one funded cluster | → 17.10, 17.11, 17.13 |
| G8 | Dev history | Deployer not linked to previous rugs or to a known rugger funding cluster | → 17.12 |
| G9 | Exit feasibility | Your planned size ≤ ~1–2% of the pool's quote-side reserve | → 18.29 |

**The opportunity score (Layer 2: rate each factor 0–5, score = Σ weight × rating ÷ 5)**

| # | Factor | Weight | Weak (0–1) | Middling (2–3) | Strong (4–5) |
|---|---|---|---|---|---|
| F1 | Meme quality & spreadability | 15 | Copycat ticker, generic art, no story | Recognisable template, decent art | Original, explains itself in one image, easy to remix (→ 18.4) |
| F2 | Narrative/meta fit & timing | 10 | Off-meta or exhausted meta | On-meta but late | Early in an accelerating meta, or has its own live catalyst (→ 18.5, 18.16) |
| F3 | Holder growth & distribution | 15 | Flat or falling holders, top-heavy | Steady growth | Fast organic growth, widening distribution, many small buys (→ 18.11) |
| F4 | Volume quality & order flow | 10 | Wash-like: uniform sizes, vol/liq extreme, one-sided | Mixed | Varied sizes, many unique buyers, dips get bought (→ 18.12) |
| F5 | Wallet quality | 10 | Fresh/farmed wallets, KOL-only | One or two decent wallets | Several independent proven wallets, entered early, still holding (→ 18.17, 18.18) |
| F6 | Organic social velocity | 10 | None, or bot-padded | Some genuine engagement | Accelerating, cross-platform, unprompted user content (→ 18.13, 18.14, 18.20) |
| F7 | Liquidity depth vs mcap | 10 | Liquidity < 5% of mcap | 5–10% | > 10–15% and rising (→ 18.29) |
| F8 | Dev/team behaviour | 10 | Selling, absent, renamed accounts | Neutral, quiet | Transparent, holding or locked, building without paid shilling (→ 18.15) |
| F9 | Asymmetry remaining | 10 | Already 50–100x from launch, large cap | Mid-stage | Early cap (~$50k–$1M) yet past the first survival tests (→ 18.22) |
| | **Total** | **100** | | | |

**Soft-flag penalties (subtract after scoring):** copycat of a live runner −5 · early holder list dominated by known KOL/call-group wallets −5 · a funded cluster below the gate threshold but present −3 · one vertical candle with no consolidation −3 · paid trending/boosts with no organic traction behind them −3.

**Action bands:** **80–100 = A** (full unit) · **65–79 = B** (half unit) · **50–64 = C** (watchlist plus alerts, re-score at next milestone) · **< 50, or any gate fail = Reject** (log the reason).

**What it's used for**
- Making decisions consistent across the hundreds of candidates a week a serious discovery process sees.
- Ranking candidates against each other when you have room for only one or two new positions today.
- Setting position size mechanically: band to unit, with no "I really like this one" upsizing.
- Producing labelled data (score at decision time vs outcome) that you can later backtest and re-weight (→ 18.30).
- Slowing down FOMO. If you have to fill nine fields before buying, impulse buys drop sharply.
- Splitting the work: the objective half (F4, F7, F9, most of the gate) can be automated by the pipeline in 18.26, while you judge the subjective half (F1, F2, F6, F8).

**How to use it**
1. **Run the gate first, in order (G1 → G9).** Stop at the first fail and log it. Most candidates should die here, which is cheap and fast.
2. Score only gate-passers. Rate each factor 0–5 using **observable evidence written next to the rating** ("holders 310 → 640 in 30 min; median buy 0.4 SOL"), not adjectives.
3. Multiply each rating ÷ 5 by its weight, sum, then apply soft-flag penalties.
4. Map to a band and size accordingly (→ 18.27). Never move up a band because of a hunch. Moving *down* on a hunch is allowed.
5. Record the score, every rating, the gate results and a screenshot in your journal *before* you click buy (→ 18.30).
6. **Re-score at milestones** (2x, graduation, $1M, $5M), not continuously. Early scores go stale within minutes to hours.
7. If any gate item changes after entry (LP unlock, authority re-enabled, cluster distributing), the gate fail overrides the score. Run your exit protocol (→ 17.28).
8. Monthly: compare outcomes by band. If A does not beat C, your weights or definitions are noise, so revise them (see Expert notes).

**Why it's good**
- It separates "will this run?" from "will this kill me?" and protects the second question from being traded away for the first.
- Written criteria are auditable. When a trade goes wrong you can see whether the *model* failed or *you* overrode it.
- It makes size a function of evidence rather than excitement, which is the main defence against oversizing a hyped coin.
- Bands give you a clear "watchlist" outcome, so good-but-not-ready coins aren't forced into a buy/no-buy choice.
- Over time it becomes a dataset, and the dataset is where a real edge, if you have one, can be measured.

**Why it's bad / risks / limitations**
- **False precision.** "68 vs 64" looks scientific, but the subjective factors carry ±10 points of noise. Treat bands as coarse buckets.
- **Gameable.** Sophisticated insiders know what checkers and scorecards look at. They spread supply across hundreds of wallets, fake distribution and seed "organic" chatter (→ 18.31).
- Meme quality (F1) and narrative timing (F2), arguably the biggest drivers of big winners, are the hardest to rate objectively.
- Weights built from famous winners (13.x case studies) suffer **survivorship bias**: many dead coins had the same features.
- Scoring takes minutes, and on bonding-curve coins minutes matter. The scorecard trades some speed for fewer catastrophic picks, and that trade is intentional.
- A high score does not mean a coin is likely to win. Even A-band picks will mostly fail. The score only shifts the odds at the margin.

**Expert notes**
- **Calibrate with your own data.** After roughly 100+ scored decisions, compute the share of picks that reached ≥3x (realisable, → 18.29) per band. A working model shows a monotonic gradient (A > B > C > rejects). A flat line means you're scoring noise.
- Do not fit a regression until you have hundreds of labelled outcomes. With 50 samples and 9 factors you will overfit beautifully and learn nothing.
- **Watch for correlated factors.** Social velocity (F6) and holder growth (F3) move together, so scoring both high double-counts one underlying fact, "attention is arriving". Consider capping their combined contribution.
- **Regime-dependent weights:** in a hot meme season, narrative and social factors (F2, F6) explain more. In cold markets, liquidity and distribution (F3, F7) matter more, because only the cleanest coins attract scarce buyers (→ 7.4).
- **Test inter-rater reliability on yourself:** re-score 10 past candidates blind a week later. If your totals differ by more than ~10 points, tighten the band descriptions with concrete thresholds.
- **Gate thresholds are platform-specific.** On a pump.fun-style curve the biggest "holder" is the curve account and must be excluded. Some EVM launchers lock LP by design. Know the defaults of each launchpad ⏳ (→ 17.17).
- If more than ~30% of raw candidates pass your gate, it is probably too loose. On fresh launchpad feeds, the large majority should fail.
- Keep a **"why I'd be wrong"** field. Forcing yourself to write the bear case lowers confirmation bias (→ 14.7).
- A separate **"exit-feasibility" sub-score** (F7 plus G9) is worth tracking on its own. Many "winners" were paper wins nobody could exit at size.
- Don't add factors just because data exists. Every factor you add without evidence dilutes the ones that work.

**Worked example (hypothetical token)**
- *Candidate:* **$GLORP** on Solana, graduated from a pump.fun-style curve to PumpSwap ⏳ 40 minutes ago. Mcap $220k, pool liquidity $38k (~17% of mcap), 640 holders. Bankroll $10,000; standard unit 0.5% = $50.
- *Gate:* G1 ✅ CA matches on the launchpad page and the dev's pinned X post · G2/G3 ✅ mint and freeze revoked, classic SPL token · G4 ✅ migrated LP handled by the launchpad (verified on Solscan) · G5 ✅ $3 test sell filled, no tax · G6 ✅ top 10 excl. pool 21%, largest 3.8% · G7 ✅ but noted: one 6-wallet cluster funded from one address holds 7% · G8 ✅ deployer launched 3 prior tokens, all faded, none rugged · G9 ✅ $50 vs ~$19k quote reserve ≈ 0.26%.
- *Ratings:* F1 4 → 12 · F2 3 → 6 · F3 4 → 12 · F4 3 → 6 · F5 2 → 4 · F6 3 → 6 · F7 4 → 8 · F8 3 → 6 · F9 4 → 8. Raw total **68**.
- *Penalties:* funded cluster present below the gate −3, giving **65 → band B → half unit, $25**.
- *Counterfactual:* the same coin with an unrevoked freeze authority is an automatic reject, even if every factor were 5/5. That is the point of the gate.
- *Re-score at $1M two hours later:* two independent proven wallets have entered (F5 → 4), holders are at 2,100 (F3 stays 4), but asymmetry falls (F9 → 2). The new total of about 68 still says B, so no add. The plan stays as written.

**Related**
→ 6.15 Full research checklist · → 16.1 Pre-buy checklist · → 17.26 Personal rug-risk scoring model · → 18.8 First-five-minutes filter · → 18.26 Pipelines · → 18.27 Sizing · → 18.30 Backtesting

---

## 18.26 — Screeners, alerts & automated discovery pipelines

**Level:** 🔴 Expert

**What it is**
- A **discovery pipeline** is software that does the boring 90% of discovery for you. It pulls new tokens from feeds, enriches them with market and safety data, rejects the obvious junk, scores the rest, logs everything and pings you about the few worth a human look.
- It extends the alert bots in → 10.11 and the API basics in → 10.10. The difference is that its job is *finding candidates*, not watching positions you already hold.
- It has five stages: **Source → Enrich → Gate → Score → Alert/Log.** Each stage can be a different provider, so one outage doesn't blind you.
- At the simple end are hosted screeners: DexScreener/GeckoTerminal filters, GMGN/Axiom/Photon "new pairs" and "trenches" views, and Birdeye "new listings" ⏳. At the complex end is your own code on streaming RPC data.
- It should be **read-only.** Discovery code that also signs trades with a hot key is a much bigger security and bug risk (→ 10.11). Keep execution manual or in a separate, capped wallet.

**What it's used for**
- Covering far more launches than a human can watch. Some launchpads produce thousands of tokens a day ⏳, and nearly all are noise.
- Applying gate rules (→ 18.25) the same way at 4 a.m. as at 4 p.m.
- Building a **complete log including rejects**, which is what makes backtesting possible (→ 18.30). Hand-picked lists only record what you noticed.
- Getting milestone alerts on watchlist coins ("C-band coin just crossed $1M with liquidity > 10%").
- Spotting rotation early: counting where new launches and volume are moving across chains and launchpads (→ 18.21).

**How to use it**
1. **Pick sources.** Public REST feeds (DexScreener token profiles/boosts ⏳, GeckoTerminal `new_pools` ⏳) are easy but delayed by seconds to minutes. Launchpad websockets, Helius webhooks or Geyser/gRPC streams ⏳ are near-real-time but need more engineering.
2. **Enrich** each new mint with price, liquidity, mcap, short-window buys/sells (DexScreener pairs endpoint), plus a safety summary (RugCheck, GoPlus ⏳) and, ideally, your own RPC check of mint/freeze authority.
3. **Gate** with cheap rules first (liquidity floor, mcap/liquidity ratio, checker "danger" flags, zero-sells check), then the expensive ones (holder and cluster analysis) only on survivors.
4. **Score** the automatable factors from 18.25 and leave the subjective ones to you. The alert should say "manual review", never "buy".
5. **Log every token and decision** to a database with a timestamped snapshot, then schedule follow-up snapshots at +1h, +24h and +7d to label outcomes.
6. **Alert** via Telegram or Discord with a link, the score and the key numbers. Add **deduplication** and a **max alerts per hour** cap, or you'll start ignoring them.
7. **Run it for weeks in shadow mode** before trusting it. Compare its alerts with what you would have picked manually.

**Illustrative pipeline sketch (Python, read-only).** Endpoints and response fields were checked in Dec 2026 but **change without notice ⏳**. Check each provider's docs and rate limits. Treat this as a teaching skeleton, not a product.

```python
"""
discovery_pipeline.py: ILLUSTRATIVE, READ-ONLY candidate discovery sketch.
Pulls new Solana pools + new token profiles from public APIs, enriches them,
applies hard rug gates, scores survivors, logs EVERYTHING to SQLite, alerts on the best.
It never trades and never touches a private key. Endpoints/fields change: check docs ⏳
"""
import os, time, json, sqlite3, requests

UA = {"User-Agent": "personal-research-script"}       # generic client name, no personal info
DS = "https://api.dexscreener.com"                     # ⏳ ~60 req/min profiles, ~300 req/min pairs
GT = "https://api.geckoterminal.com/api/v2"            # ⏳ free tier is tightly rate-limited
RC = "https://api.rugcheck.xyz/v1"                     # ⏳ summary endpoint, schema may change

db = sqlite3.connect("discovery.db")
db.execute("""CREATE TABLE IF NOT EXISTS seen(
    mint TEXT PRIMARY KEY, first_seen INTEGER, source TEXT,
    gate TEXT, score REAL, snapshot TEXT)""")

def get(url, params=None, tries=3):
    for i in range(tries):
        r = requests.get(url, params=params, headers=UA, timeout=10)
        if r.status_code == 429:            # rate-limited: back off, don't hammer
            time.sleep(2 ** i * 5); continue
        r.raise_for_status()
        return r.json()
    return None

# ---------- 1. SOURCES ----------
def new_pools_geckoterminal():
    d = get(f"{GT}/networks/solana/new_pools", {"page": 1}) or {}
    for p in d.get("data", []):
        tok = p["relationships"]["base_token"]["data"]["id"].split("_", 1)[1]
        yield tok, "gt_new_pools"

def new_profiles_dexscreener():
    for p in get(f"{DS}/token-profiles/latest/v1") or []:
        if p.get("chainId") == "solana":
            yield p["tokenAddress"], "ds_profiles"   # NB: profiles are PAID listings, not a quality signal

# ---------- 2. ENRICH ----------
def market(mint):
    pairs = (get(f"{DS}/latest/dex/tokens/{mint}") or {}).get("pairs") or []
    if not pairs: return None
    p = max(pairs, key=lambda x: (x.get("liquidity") or {}).get("usd", 0))
    tx = (p.get("txns") or {}).get("h1", {})
    return {
        "symbol": p["baseToken"]["symbol"], "dex": p["dexId"],
        "mcap": p.get("marketCap") or p.get("fdv") or 0,
        "liq": (p.get("liquidity") or {}).get("usd", 0),
        "vol_h1": (p.get("volume") or {}).get("h1", 0),
        "buys_h1": tx.get("buys", 0), "sells_h1": tx.get("sells", 0),
        "age_min": (time.time()*1000 - (p.get("pairCreatedAt") or 0)) / 60000,
        "socials": len((p.get("info") or {}).get("socials", [])),
    }

def rug_summary(mint):
    d = get(f"{RC}/tokens/{mint}/report/summary") or {}
    return {"risks": [r.get("name") for r in d.get("risks", [])],
            "danger": [r.get("name") for r in d.get("risks", []) if r.get("level") == "danger"],
            "lp_locked_pct": d.get("lpLockedPct")}

# ---------- 3. HARD GATES (fail any = reject, no score can override) ----------
def gate(m, r):
    if r["danger"]:                     return "FAIL: checker danger flags " + ",".join(r["danger"])
    if m["liq"] < 15_000:               return "FAIL: liquidity < $15k"
    if m["mcap"] and m["mcap"] / max(m["liq"], 1) > 25: return "FAIL: mcap/liq > 25 (exit fragility)"
    if m["sells_h1"] == 0 and m["buys_h1"] > 30:       return "FAIL: no sells (honeypot?) - test manually"
    return "PASS"
    # NOT covered here, still manual: bundles, dev funding, Bubblemaps clusters, top holders (→ 17.10–17.13)

# ---------- 4. SCORE (crude automatable subset of the 18.25 scorecard) ----------
def auto_score(m):
    s = 0
    s += 10 if 50_000 <= m["mcap"] <= 1_500_000 else 3           # asymmetry left
    s += 10 if m["liq"] / max(m["mcap"], 1) >= 0.10 else 4        # exit depth
    tot = m["buys_h1"] + m["sells_h1"]
    s += 10 if tot >= 150 else 5 if tot >= 50 else 0              # activity
    br = m["buys_h1"] / max(tot, 1)
    s += 10 if 0.52 <= br <= 0.70 else 4                          # healthy, not fake-one-sided
    vl = m["vol_h1"] / max(m["liq"], 1)
    s += 10 if 0.3 <= vl <= 5 else 2                              # very high vol/liq = wash flag
    s += 5 if m["socials"] >= 2 else 0
    return s   # out of 55 here; a human adds meme/narrative/social/dev factors (other 45)

# ---------- 5. ALERT ----------
def alert(text):
    tok, chat = os.environ.get("TG_BOT_TOKEN"), os.environ.get("TG_CHAT_ID")   # secrets from env, never in code
    if not tok: print("ALERT:", text); return
    requests.post(f"https://api.telegram.org/bot{tok}/sendMessage",
                  json={"chat_id": chat, "text": text}, timeout=10)

# ---------- 6. LOOP ----------
def cycle():
    for mint, src in list(new_pools_geckoterminal()) + list(new_profiles_dexscreener()):
        if db.execute("SELECT 1 FROM seen WHERE mint=?", (mint,)).fetchone(): continue
        m = market(mint)
        if not m: continue
        r = rug_summary(mint); time.sleep(1)
        g = gate(m, r)
        sc = auto_score(m) if g == "PASS" else None
        db.execute("INSERT INTO seen VALUES (?,?,?,?,?,?)",
                   (mint, int(time.time()), src, g, sc, json.dumps({**m, **r})))
        db.commit()                                     # log rejects too: needed for backtests (→ 18.30)
        if sc is not None and sc >= 40:
            alert(f"{m['symbol']} score {sc}/55 mcap ${m['mcap']:,.0f} liq ${m['liq']:,.0f} "
                  f"→ MANUAL REVIEW, not a buy signal\nhttps://dexscreener.com/solana/{mint}")

if __name__ == "__main__":
    while True:
        try: cycle()
        except Exception as e: print("cycle error:", e)
        time.sleep(60)
```

**What the sketch deliberately leaves out (your homework, and the hard part):** holder/cluster analysis (needs RPC or Birdeye/Helius-type data ⏳), bundle detection at launch (→ 10.7, 17.10), deployer history (→ 17.12), the follow-up outcome-labelling job, and a check that "new pools" isn't just a fresh pool on an *old* token.

**Why it's good**
- Scale and consistency: it never gets tired, bored or FOMO'd, and it applies exactly the same rules to the 4,000th token as to the first.
- Cheap rejection: crude gates remove most rugs and dead launches before you spend any attention on them.
- The log of rejects is gold. It's the only way to measure **false negatives** (winners your rules threw away), which most traders never see.
- Separating discovery (automated) from execution (manual) keeps the human in the loop exactly where judgement matters.
- Running several sources in parallel builds redundancy: if one API goes down or changes its schema, discovery degrades rather than stops.

**Why it's bad / risks / limitations**
- **Latency.** Public REST feeds lag. By the time a coin appears in `new_pools` and passes a liquidity floor, snipers and bots have been in for minutes. A REST pipeline finds *early-ish*, not *first*. It is better suited to graduation-stage and later entries than to curve sniping.
- **Paid listings pollute feeds.** DexScreener token profiles and boosts are paid products ⏳. Appearing there means someone paid, not that anyone cares.
- **Checker APIs are inputs, not verdicts.** They can be wrong, late or evaded, as Token-2022 tricks, proxies and new launchpad mechanics show (→ 17.18, 17.19). Verify gate-critical facts on-chain.
- Rate limits, outages and silent schema changes break pipelines quietly. Without monitoring you may not notice a week of empty logs.
- **Security:** never put secrets in code, never run "free sniper bot" repos without reading every line, and keep any trading component in a separate, capped wallet (→ 9.11, 10.11).
- Tuning thresholds to past winners overfits fast. The pipeline then finds yesterday's meta perfectly and today's not at all.
- Alert fatigue is real. A pipeline that pings 200 times a day trains you to ignore it, including the one alert that mattered.

**Expert notes**
- **Two-speed architecture:** a fast lane (websocket or stream on launchpad events, with cheap gates in milliseconds) for curve-stage coins, and a slow lane (REST, every 30–60s, with full enrichment) for graduates and milestone crossings. Most humans can only act on the slow lane anyway.
- **Snapshot on a schedule, not just on discovery.** Store the state at T0, +15m, +1h, +6h, +24h and +7d. Outcome labels must come from *future* snapshots, or your backtest leaks look-ahead information (→ 18.30).
- Record **why** each token failed the gate, as a reason code. Aggregated reason codes show how the scam landscape is shifting (e.g. a sudden rise in Token-2022 extension flags) (→ 17.31).
- Normalise across chains. A "$15k liquidity floor" means different things on Solana, Base and BNB Chain at different times. Express floors relative to recent medians where you can.
- **Cluster detection is where the edge is.** Anyone can poll DexScreener. Far fewer people automatically trace first-buyer funding sources a couple of hops back, and that's what catches disguised bundles.
- Watch **velocity, not levels**: holders per minute, unique buyers per 5 minutes and the liquidity growth rate predict better than absolute counts, which bots can inflate in one block.
- Add a **"new pool on old token" filter**. Fresh pools on long-dead or established tokens are common and aren't new launches.
- Use **exponential backoff and caching**, and respect documented limits. Getting your IP rate-banned in the middle of a run is a self-inflicted outage.
- Treat token names, symbols and metadata as hostile input: they can contain links, lookalike Unicode or injection strings, so never auto-open URLs from them.
- Measure the pipeline itself: alerts per day, share of alerts you acted on, and hit rate of acted-on alerts vs ignored ones. Sometimes the ignored ones do better, which tells you something about your discretion.

**Worked example (illustrative run)**
- A shadow-mode test run of the sketch above, on one cycle in December 2026, saw 28 new tokens. 16 failed the $15k liquidity floor and 10 failed on checker "danger" flags (e.g. "single holder ownership", "creator history of rugged tokens"). 1 passed and scored 55/55 on the automatable factors.
- That 55/55 coin had $117k mcap and $22k liquidity. On automatable factors alone it looked perfect. Manual review then has to check clusters, dev funding and the meme itself, and on fresh launchpad coins those checks fail more often than not.
- The lesson: a perfect automated score means "worth five minutes of human time", nothing more. Assume a large share of automated passes will still be rejected by hand.
- Over a hypothetical month, a pipeline like this might log tens of thousands of tokens, alert on a few hundred and lead to a few dozen actual entries. The log of everything else is what lets you test whether those entries beat random gate-passers (→ 18.30).

**Related**
→ 6.2 DexScreener · → 10.10 APIs for data · → 10.11 Alerts & bots · → 10.12 RPC infrastructure · → 18.6 Where new coins appear · → 18.7 Discovery setup · → 18.25 Scorecard · → 18.30 Backtesting

---

## 18.27 — Sizing a gem portfolio: many small bets & power-law returns

**Level:** 🔴 Expert

**What it is**
- Early-stage meme outcomes follow something close to a **power law**: most picks lose most or all of their stake, a few return a modest multiple, and a tiny number return 10–100x+. The average is driven almost entirely by that tiny tail.
- A **gem portfolio** accepts this. Instead of a few big conviction bets, you make **many small, equal-ish bets**, each sized so its expected zero doesn't matter, so the portfolio gets enough "draws" to have a realistic chance of catching a tail outcome.
- The key quantities are the **outcome distribution** (how often each multiple happens *after realistic exits*), **costs**, **bet size as % of bankroll** and the **number of bets**.
- It is venture-capital logic at micro scale, with one crucial difference: VCs have diligence rights, lockups and legal recourse. You have none of those, and your "startups" can be rugs.
- Honest framing: whether *your* distribution has positive expected value at all is unknown until your journal proves it (→ 18.30). The maths below shows how to survive and evaluate, not that profit is likely.

**An illustrative outcome distribution (hypothetical, after realistic exits and stops)**

| Outcome per bet | Realised multiple | Probability | Contribution to EV (× stake) |
|---|---|---|---|
| Rug / dead / unsellable | 0x | 55% | 0.000 |
| Stopped or faded | 0.5x | 25% | 0.125 |
| Scratch | 1x | 10% | 0.100 |
| Decent runner | 3x | 6% | 0.180 |
| Big winner | 10x | 3% | 0.300 |
| Outlier | 40x | 1% | 0.400 |
| **Total** | | 100% | **1.105 gross → ~1.075 after ~3% round-trip costs** |

**What it's used for**
- Deciding the **unit size** (the stake per gem) and the **maximum number of open bets** so that the portfolio, not any single coin, carries the risk.
- Setting expectations: how many zeros in a row are normal, and how long you may go without a big winner.
- Telling apart a strategy that is *profitable but volatile* from one that is *quietly negative*, and doing it before your bankroll does it for you.
- Linking scorecard bands to size (→ 18.25): A = 1 unit, B = ½ unit, nothing else.
- Planning drawdown rules in advance (→ 14.9), so a normal losing streak doesn't trigger tilt (→ 14.5).

**How to use it**
1. Define the bankroll as money you can lose completely (→ 14.9). Example: **$10,000**.
2. Estimate your outcome distribution. Use the illustrative table as a *prior*, then replace it with your journal's realised multiples after 50–100+ trades (→ 18.30). Use **realised** exits, not peak multiples.
3. Compute gross EV = Σ p × multiple, then subtract round-trip costs (fees, priority fees, slippage, failed transactions). If net EV ≤ 1.0, stop: no sizing scheme fixes negative EV.
4. Find the growth-optimal fraction (Kelly) for the distribution, numerically: maximise Σ p × ln(1 + f × (multiple − 1 − cost)). Then use **¼ to ½ of it**, because your probabilities are rough guesses.
5. Fix the unit in money terms (e.g. 0.25–0.5% of bankroll) and recalculate it weekly from the *current* bankroll, not the peak.
6. Cap concurrent exposure, e.g. ≤ 20 open gems and ≤ 10% of bankroll at risk in unrealised early positions, so one correlated market dump (→ 7.5) can't hit everything at once.
7. Pre-commit drawdown rules: e.g. −25% from peak → halve the unit; −40% → stop for two weeks and audit the journal.
8. Evaluate the strategy only over **batches** (50, 100, 200 bets), never per trade.

**Why it's good**
- It turns the brutal base rate (most coins die) from a threat into an expected, budgeted cost.
- Small units remove the emotional weight of each trade, so you can follow the scorecard and the exit plan without flinching.
- Many draws let the right tail show up. With one or two big bets, you almost certainly miss it, or you get one and ruin yourself on the next.
- It makes your edge measurable. A batch of 100 equal bets is a dataset, while 5 varied-size YOLOs are anecdotes.
- Done right, the worst case is a slow, capped bleed of entertainment money, not a life-changing loss.

**Why it's bad / risks / limitations**
- **The median outcome is usually a loss, even when the mean is positive.** In the illustrative model, more than half of 50-bet batches lose money (simulation below).
- The edge is **thin and fragile**. Small changes in tail frequency flip it negative. Halve the 40x frequency (1% → 0.5%) and gross EV drops to ~0.905, about −12.5% per bet after costs.
- Fixed costs eat small bets: a $0.50 priority fee plus 1% bot fee is ~2% of a $50 round trip, plus slippage (→ 5.9, 8.2).
- **Outcomes are correlated, not independent.** In a market-wide flush (→ 7.4, 7.5) many gems die together, so real drawdowns are worse than independent-bet simulations suggest.
- More bets also means more attention, more transactions and more record-keeping. In the UK each disposal is a CGT event (→ 12.2).
- A model built on someone else's distribution (including the one on this page) tells you nothing about *your* results.

**Expert notes**
- **Kelly in fat-tailed land is tiny.** For the illustrative distribution, the growth-optimal fraction is only **~0.47%** of bankroll per bet, despite a positive +7.5% edge, because the payoff variance is huge (σ ≈ 4.3× stake). Half-Kelly is ~0.25%.
- **Over-betting kills a positive edge.** Simulating 500 sequential bets of the illustrative distribution, compounding on the current bankroll, gave roughly these results:

  | Bet size | Median ending bankroll | P(end below start) | P(peak-to-trough drawdown > 50%) |
  |---|---|---|---|
  | 0.5% | ~1.06× | ~45% | ~10% |
  | 1% | ~0.95× | ~52% | ~69% |
  | 2% | ~0.53× | ~66% | ~99.6% |
  | 5% | ~0.01× (ruin) | ~91% | ~100% |

- Even at the "right" size (0.5%), the median peak-to-trough drawdown over 500 bets was **~34%**, and ~64% of runs suffered a drawdown above 30%. Big drawdowns are normal for this strategy, not a sign it is broken.
- **Test outlier dependence.** Recompute your journal's EV with the single best trade removed. If it turns negative, you don't yet have an edge, just a lucky draw.
- Size by **liquidity as well as bankroll**: unit = min(bankroll fraction, ~1–2% of quote reserve). The smaller of the two wins (→ 18.29).
- Don't "average up" winners from the gem bucket into big positions without re-gating. A coin at $20M is a different trade with a different distribution (→ 18.22, 18.23).
- Separate buckets: a **gem bucket** (tiny units, many bets) and a **momentum/blue-chip bucket** (fewer, larger, more liquid positions) with different rules. Mixing them hides which one makes money.
- The number of bets you need is set by the tail probability. With a 1-in-25 chance of a ≥10x, P(zero ≥10x in 25 bets) ≈ 36%, in 50 bets ≈ 13% and in 100 bets ≈ 1.7%. Too few bets and the tail never arrives.
- **Withdraw from tail wins.** One 40x can be most of a year's PnL. Bank a fixed share of it out of the bankroll (→ 14.11, 5.15), because the next 200 bets will try to give it back.

**Worked example: 50 bets of 0.5% (hypothetical, using the table above)**
- Bankroll $10,000; unit 0.5% = **$50**; 50 bets = $2,500 deployed over, say, a month. Costs ~3% of stake per round trip.
- **Expected counts:** 27.5 zeros, 12.5 halves, 5 scratches, 3 × 3x, 1.5 × 10x, 0.5 × 40x. In stake units: losses −27.5 − 6.25 = −33.75; gains +6 + 13.5 + 19.5 = +39.0; costs −1.5 → **+3.75 units = +$187 expected (~+1.9% of bankroll).**
- **How few winners must pay for the zeros:** 40 zeros cost about 41 units including costs, and each realised 10x nets ~9 units, so you need **~4.6 ten-baggers** to cover 40 zeros. One 40x nets ~39 units and covers ~38 zeros on its own. The whole batch lives or dies on one or two coins.
- **Concrete batches** (counts sum to 50):

  | Batch | Zeros | 0.5x | 1x | 3x | 10x | 40x | Net (units) | Net ($) | % bankroll |
  |---|---|---|---|---|---|---|---|---|---|
  | A: no big winner | 29 | 13 | 5 | 3 | 0 | 0 | −31.0 | −$1,550 | −15.5% |
  | B: two 10x, no outlier | 27 | 13 | 5 | 3 | 2 | 0 | −11.0 | −$550 | −5.5% |
  | C: one 10x + one 40x | 28 | 12 | 5 | 3 | 1 | 1 | +18.5 | +$925 | +9.3% |
  | D: two 10x + one 40x | 27 | 12 | 5 | 3 | 2 | 1 | +28.5 | +$1,425 | +14.3% |

- **Simulated distribution** (200,000 random 50-bet batches with the same table): mean **+1.8%** of bankroll, **median −2%**, **P(batch loses money) ≈ 54%**, 5th percentile −16%, 95th percentile +31%, 99th percentile +48%.
- **Tail odds:** P(no ≥10x at all in 50 bets) ≈ 13%. **P(no 40x) ≈ 60%**, so in most batches the outcome that carries the most EV never shows up.
- **Ruin check:** at $50 units you could lose every one of the 50 bets and still have $7,500. That is the point of small units. At 5% units ($500), the simulation's median bankroll after 500 bets fell to about 1% of the start. That is ruin, from the *same* positive-EV distribution.
- **Takeaway:** even if you somehow had this edge, expect to lose money in about half of all months, expect 30%+ drawdowns, and size small enough that the strategy survives long enough to show its edge, if it has one.

**Related**
→ 8.2 Position sizing (Kelly) · → 8.15 EV & win-rate maths · → 14.9 Bankroll management · → 14.11 Dealing with big wins · → 17.30 Sizing for rug risk · → 18.1 Reality check · → 18.25 Scorecard bands · → 18.30 Backtesting

---

## 18.28 — Exit planning for winners: scaling out & holding through volatility

**Level:** 🔴 Expert

**What it is**
- A pre-written plan for what to do when a gem actually works: **how much to sell, where, and under what conditions to hold the rest** through the violent swings that every big runner has.
- It balances two opposite failures: **round-tripping** (holding a 20x all the way back to 1x, → 14.4) and **cutting the tail** (selling a future 100x at 3x). The power-law maths in 18.27 says the tail pays for everything, so cutting it too early is expensive too.
- Its main tools are **initials out**, a **take-profit ladder** by market cap, a **moonbag** with a trailing or thesis-based exit, and **liquidity-aware sizing** of each sell (→ 18.29).
- It builds on → 8.5 and 8.6 but adds expert concerns: ladder design for tail capture, volatility tolerance, liquidity at each rung, tax and execution.

**What it's used for**
- Turning paper multiples into realised money, which is the only kind that counts.
- Letting a small residual position ride a potential outlier *without* risking the realised gains.
- Removing in-the-moment decisions at the worst time: during a +300% candle or a −50% wick, when your judgement is weakest.
- Making sure each sell fits the liquidity available at that stage.

**How to use it**
1. **Write the plan before entry**, in the journal: rungs (mcap targets), % sold at each, moonbag size, the moonbag exit rule, and **thesis invalidation** (what would make you sell everything regardless of price).
2. **Rung 1 – initials out:** at roughly 2–3x, sell enough to recover your stake plus costs. From then on the position is "house money" emotionally, and you can sit through volatility.
3. **Middle rungs at market-cap milestones** where profit-taking and attention change (→ 18.22): e.g. $1M, $5M, $10M, $25M. Sell a fixed share of the *original* position at each.
4. **Moonbag** of 10–25% of the original tokens, with **one** exit rule chosen in advance: a trailing stop (e.g. −40% to −60% from the high, since a tight trail gets shaken out), a time stop, or a thesis break.
5. **Size each sell to liquidity:** keep each clip to ~1–2% of the quote reserve (→ 18.29). If a rung would be bigger, split it over time into buyer flow.
6. **Use limit/TP orders** (terminal TP orders, Jupiter limit orders ⏳) so rungs fill while you sleep, and check they are still live after migrations or pool changes.
7. **Separate price volatility from thesis failure.** A −50% day on a coin whose holders keep growing is volatility. Dev wallets distributing, LP being pulled or a gate item flipping is thesis failure, and the response is to exit now (→ 17.28).
8. **Take profits off-chain or to stables on a schedule** (→ 5.15), and set aside UK CGT on each disposal as you go (→ 12.2).

**Why it's good**
- A ladder guarantees something is banked on every real run, while the moonbag keeps some exposure to the outlier that 18.27 says you need.
- Getting initials out early lets you hold the rest calmly. That psychological effect is the main reason ladders work in practice.
- Mcap-milestone rungs line up with where many other holders take profit, so you sell into demand rather than after it.
- A pre-defined moonbag rule removes the "it'll come back" bag-holding trap (→ 14.6).
- Liquidity-sized clips can save several percent of slippage on each rung, and that compounds across a portfolio.

**Why it's bad / risks / limitations**
- You will never sell the top. A ladder under-earns the perfect trade every time, and you must accept that in advance.
- Selling too early is a real cost under power-law returns. A ladder that sells 90% by 5x structurally gives up most of the EV from outliers.
- **Trailing stops gap through** on meme coins. A −60% candle in one block fills far below your trigger, and on-chain "stops" depend on bots executing them (→ 8.7).
- Big runners routinely draw down 50–70%+ mid-trend before making new highs. Many famous runners (13.x) had deep pullbacks on the way up, so tight trails get shaken out of exactly the coins you want to hold.
- Limit orders can fail, expire or route badly in congested blocks, and pool migrations can strand orders on the old pool.
- Each rung is a taxable disposal in the UK (→ 12.2). An exit plan that ignores tax can leave you owing money you've already round-tripped.

**Expert notes**
- **Ladder geometry:** to keep tail exposure, sell *smaller* fractions at *higher* rungs relative to their value, roughly equal *dollar* amounts per rung rather than equal token percentages. Each rung is then a "win" while the remaining tokens keep convexity.
- Choose the moonbag size from your distribution. If your journal shows most realised EV comes from >20x outliers, a larger moonbag (20–30%) is justified. If you rarely see them, take profits harder.
- **Volatility-scaled trails:** set the trailing distance as a multiple of the coin's recent typical drawdown, not a fixed number. A coin that routinely wicks −35% needs a trail wider than 35%.
- Re-entries are allowed but treated as **new trades** with a fresh gate and score (→ 18.23). Don't call a re-buy "the same position" to escape your own rules.
- **Watch holders and liquidity, not just price**: rising holders and deepening liquidity during a pullback is healthy. Price holding while liquidity drains is a warning (→ 17.24).
- **CEX listings and big catalysts** are classic liquidity events where profit-taking concentrates (→ 7.10). Pre-plan a rung around them rather than hoping for "the listing pump".
- If your position becomes large relative to the pool (> ~2% of quote reserve), switch from mcap-triggered rungs to **flow-based selling**: sell a small fraction of incoming buy volume each hour.
- **Write down what you'll do at 100x** while you're at 1x. Decisions made at 100x, under euphoria, are among the worst traders make (→ 14.11).
- Consider *who* holds the other side. Selling into a surge of retail buys after a big KOL post has lower impact than selling into a quiet book, so time rungs into demand without becoming the manipulation yourself.

**Worked example (hypothetical)**
- Entry: **$50** at **$200k** mcap, i.e. 0.025% of supply. Plan written before entry: Rung 1 at $600k (3x) sells 33%; Rung 2 at $2M sells 20%; Rung 3 at $5M sells 15%; Rung 4 at $10M sells 12%; moonbag 20% with a −40% trail from the high, widened to −55% after the first −45% pullback is bought.
- The coin runs. At $600k: 0.33 × $150 = **$49.50** banked (initials out). At $2M: 0.20 × $500 = **$100**. At $5M: 0.15 × $1,250 = **$187.50**. At $10M: 0.12 × $2,500 = **$300**.
- Mid-run, the coin falls from $6M to $3.4M (−43%). The plan says hold: holders are still rising, liquidity is stable and no gate item has changed. The coin recovers.
- Moonbag peak at $20M (100x): the 20% is worth $2,000. The trail triggers at about $12M: 0.20 × $50 × 60 = **$600**.
- Total realised ≈ **$1,237 on $50, ~24.7x.** The "perfect" seller at the top would have had $5,000 (100x). A diamond-hand holder who rode it back to $1M would have $250 (5x). A paper-hands seller at 3x got $150.
- Liquidity check: the largest clip ($600) against a pool of, say, $500k (quote reserve ~$250k) is ~0.24%, with negligible impact. With a $5,000 entry, every number is 100x larger. Rung 4 becomes a $30,000 sell and the moonbag exit a $60,000 sell, and those need flow-based selling (→ 18.29).
- UK tax note: each of the five sells is a separate disposal for CGT, matched under same-day/30-day/s104 rules (→ 12.2). Total gains far exceed the £3,000 annual exempt amount ⏳, so set aside tax as you go.

**Related**
→ 5.13 How to sell properly · → 8.5 TP ladders · → 8.6 Initials out & moonbags · → 8.7 Stop losses · → 14.4 Greed & round-tripping · → 14.11 Big wins · → 16.4 Exit plan template · → 17.28 Exit protocols on rug signals · → 18.29 Liquidity reality

---
