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
- *Re-score at $1M two hours later:* two independent proven wallets have entered (F5 → 4), holders are at 2,100 (F3 stays 4), but asymmetry falls (F9 → 2). The net change is zero, so the score stays 65 → B and there is no add. The plan stays as written.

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

## 18.29 — Liquidity reality: can you actually sell at that market cap?

**Level:** 🔴 Expert

**What it is**
- **Market cap is a paper number**: last traded price × supply. What you can actually *withdraw* is limited by the quote-side reserve of the pool (the SOL/ETH/USDC sitting in it) plus whatever new buyers bring in while you sell.
- On a constant-product AMM (x·y=k, → 10.2), selling tokens worth **V** at spot into a pool with quote reserve **Q** returns **Q·V ÷ (Q + V)**, minus fees. The fraction you lose to price impact is **V ÷ (Q + V)**.
- Screener "liquidity" (DexScreener, Birdeye ⏳) usually shows **both sides** of the pool in USD. For a standard 50/50 pool the quote side is roughly **half** the displayed figure. That half is what your sell draws on.
- **Price impact** (your own trade moving the price) is different from **slippage** (price moving between quote and fill because of other trades). On exits during a panic you suffer both (→ 5.8, 5.11, 10.4).
- This topic turns those formulas into exit planning: *at this size and this depth, what do I actually receive?*

**Exit cost table: impact + 0.25% pool fee when selling all at once into a static constant-product pool**

| Displayed liquidity (quote reserve ≈ half) | Sell $500 | Sell $2,000 | Sell $10,000 | Sell $50,000 |
|---|---|---|---|---|
| $20k | −5.0% (get ~$475) | −16.9% (~$1,663) | −50.1% (~$4,988) | −83.4% (~$8,313) |
| $50k | −2.2% (~$489) | −7.6% (~$1,847) | −28.7% (~$7,125) | −66.8% (~$16,625) |
| $100k | −1.2% (~$494) | −4.1% (~$1,918) | −16.9% (~$8,313) | −50.1% (~$24,938) |
| $250k | −0.6% (~$497) | −1.8% (~$1,964) | −7.6% (~$9,236) | −28.7% (~$35,625) |
| $1M | −0.3% (~$498) | −0.6% (~$1,987) | −2.2% (~$9,779) | −9.3% (~$45,341) |

**Largest single sell for a target impact (V = Q·p ÷ (1 − p), fees excluded)**

| Target impact | $20k liq | $50k liq | $100k liq | $250k liq | $1M liq |
|---|---|---|---|---|---|
| 1% | ~$100 | ~$250 | ~$505 | ~$1,260 | ~$5,050 |
| 2% | ~$205 | ~$510 | ~$1,020 | ~$2,550 | ~$10,200 |
| 5% | ~$525 | ~$1,315 | ~$2,630 | ~$6,580 | ~$26,300 |
| 10% | ~$1,110 | ~$2,780 | ~$5,560 | ~$13,900 | ~$55,600 |

**What it's used for**
- Sizing entries so that the exit is possible: the G9 gate in 18.25 and the liquidity cap in 18.27.
- Turning "my bag is worth $40k" into "my bag would realistically fetch $X today", the only figure worth planning around.
- Designing exit ladders (→ 18.28): how big each rung can be, and whether you need to sell over hours rather than minutes.
- Spotting fragile coins: a high **mcap ÷ liquidity** ratio means holders' paper wealth far exceeds what can be withdrawn.
- Judging whether a "$10M coin" is really a $10M opportunity for *your* size, or a $200k pool wearing a costume.

**How to use it**
1. Open the main pool and read the **quote-side reserve** (on Solscan/Etherscan, or ≈ half of screener liquidity). Check whether liquidity is spread across several pools (DexScreener lists all pairs).
2. Compute your position's spot value V and the impact V ÷ (Q + V). Add pool fee (often 0.25–1% ⏳), any token tax, bot/terminal fee and priority fee.
3. Cross-check with a **live aggregator quote** (Jupiter on Solana, 1inch/Uniswap routing on EVM ⏳), which routes across pools and handles concentrated-liquidity shapes better than the simple formula.
4. If impact on a full exit exceeds your limit (e.g. 3–5%), plan to **split the exit into buyer flow**: sell in clips of ~1–2% of Q, spaced so new buys refill the pool between them.
5. Account for **buy-side impact too**. A round trip costs entry impact + exit impact + fees twice. On thin pools that alone can be 5–10%.
6. Re-check at every milestone. Liquidity usually grows as mcap grows on healthy coins, but not always and not proportionally, and it can vanish instantly in a rug or panic.
7. For pre-graduation bonding-curve coins, use the curve's own maths (→ 10.3). The sell price is set by the curve's virtual reserves, and early curves are extremely thin.

**Why it's good**
- It replaces the most dangerous illusion in meme trading, "I'm up $40k", with a number you can actually bank.
- It forces the right sizing discipline at entry, when you still have options.
- Knowing your exit capacity lets you plan exits calmly instead of discovering the problem mid-panic.
- The mcap ÷ liquidity ratio is a fast, objective fragility screen that also flags many soft-rug setups (→ 17.20).

**Why it's bad / risks / limitations**
- The formula describes a **static** pool. In a real crash, everyone sells into the same pool at the same time, so your estimate is the **best case**.
- Liquidity can be withdrawn (unlocked LP, → 17.7) or migrated, leaving your calculation stale within seconds.
- **Concentrated liquidity** (Uniswap v3/v4, Meteora DLMM, Raydium CLMM ⏳) does not follow x·y=k: depth can be thick near the price and vanish a few percent away (→ 10.5). Use real quotes.
- MEV and sandwich bots (→ 5.10, 10.6) can worsen your fill beyond the computed impact if your slippage tolerance is loose.
- Screener liquidity figures can be wrong (mispriced quote tokens, fake pools, liquidity in a paired meme token rather than SOL/ETH).
- Splitting a sell only helps if **new buyers arrive between clips**. On a static pool, splitting gives the same total (→ 10.4).

**Expert notes**
- **The extraction ceiling:** with no new buyers, *all holders combined* can never pull out more than the quote reserve Q, however many tokens they dump. A $10M-mcap coin with $400k liquidity has at most ~$200k of immediately extractable value.
- Illustration (hypothetical, $10M mcap, $400k liquidity, Q = $200k, static pool): selling tokens worth 1% of mcap ($100k at spot) returns ~$66.7k (−33%); 5% ($500k) returns ~$143k (−71%); 20% ($2M) returns ~$182k (−91%). Large holders on high-mcap/low-liquidity coins hold **paper**.
- **Spot drop from your own sell:** selling $10k into a pool with $50k displayed liquidity (Q = $25k) moves the spot price down about **49%**. The chart shows *you* as the rug to everyone watching.
- **Flow-based exits:** the same $10k sold as five $2k clips, each after buyers refill the pool to its starting depth, loses ~7.4% to impact instead of ~28.7% in one go. Buyer flow is the real liquidity of a live coin.
- A practical rule: **position ≤ 1–2% of Q** at entry means you can usually exit in a single transaction with low single-digit impact. Anything bigger needs a flow plan written before entry.
- Track **liquidity ÷ mcap over time**. Healthy runners usually add liquidity as they grow (LP fees, new LPs, CEX books). If mcap rises 10x while liquidity is flat, the coin gets more fragile with every leg up.
- **FDV vs circulating:** where large locked or vesting supply exists, mcap understates future sell pressure. Unlocks add sellers to the same thin pool (→ 7.7).
- **CEX order books** can add real depth after listings (→ 7.10), but they can also be thin, and spoofed with orders placed and pulled to look deep. Check depth at ±2% rather than headline volume.
- Factor **gas and priority fees during congestion**. On a crowded exit, priority fees can spike and failed transactions cost money and time (→ 5.9, 5.14).
- If your size is a meaningful share of a pool, your exit is market-moving information. Avoid publicly announcing exits or "TP'd" posts before you've finished selling.

**Worked example (hypothetical)**
- You bought **$1,000** of a coin at $400k mcap with $60k liquidity (Q ≈ $30k), about 3.3% of Q, which is already above the 1–2% guideline (a mistake noted in the journal).
- The coin hits **$4M mcap** (10x), so your bag shows $10,000 on the screener. Liquidity has grown, but only to **$180k** (Q ≈ $90k), and mcap ÷ liquidity has gone from ~6.7 to ~22. The coin is more fragile now than when you bought.
- Selling all $10k at once: impact = 10,000 ÷ (90,000 + 10,000) = **10%**, plus a 0.25% fee → you receive ~$8,975, not $10,000.
- Alternative: four clips of $2,500 over two hours while buy flow is strong. Impact per clip ≈ 2,500 ÷ 92,500 ≈ 2.7%, so if buyers refill between clips, the total loss is ~3% (~$300) instead of ~$1,025.
- Bad-day scenario: a large holder dumps first, and Q falls from $90k to $50k before you act. On a constant-product pool the spot price scales with Q², so your bag is now worth ~$3,090 at spot (−69%) before you've clicked anything, and exiting still costs another ~5.8% in impact. Being second out of a thin pool is the real cost, and it's why "paper 10x" and "realised 10x" are different things.
- Lesson recorded: next time, cap the entry at ~$500 (≈1.7% of Q) or accept a flow-based exit plan before buying.

**Related**
→ 5.8 Slippage · → 5.11 Price impact & thin liquidity · → 6.9 Liquidity analysis · → 10.2 AMM maths · → 10.3 Bonding-curve maths · → 10.4 Price impact calculations · → 10.5 Concentrated liquidity · → 18.2 Maths of a 100x · → 18.28 Exit planning

---

## 18.30 — Journaling & backtesting your discovery process

**Level:** 🔴 Expert

**What it is**
- A **discovery journal** records every candidate your process touched, including the ones you rejected and the ones you watched but didn't buy, with a snapshot of the facts *at decision time* and outcome labels filled in later.
- **Backtesting** means replaying your rules over that logged history to ask: would these rules, applied mechanically, have made money after realistic costs and exits?
- **Forward-testing** (paper or tiny-size live trading on new data) is the honest second step. A rule only counts once it works on data it was *not* designed on.
- It goes beyond the trade journal in → 8.16: that logs your trades, while this logs your whole **funnel** (seen → gated → scored → bought → exited), so you can tell which stage creates or destroys value.

**What it's used for**
- Finding out whether you have an edge at all, or whether results so far are luck plus survivorship.
- Re-weighting the scorecard (→ 18.25) based on which factors actually separated winners from losers *in your data*.
- Measuring **false negatives** (winners your gate rejected) and **false positives** (gate-passers that rugged), and tuning the trade-off deliberately.
- Comparing discovery sources (pipeline vs KOL calls vs wallet alerts) by hit rate and realised EV.
- Building the outcome distribution that powers your sizing maths (→ 18.27).

**How to use it**
1. **Log at decision time, not afterwards.** Fields: timestamp, chain, launchpad, CA, source, mcap, liquidity, holders, top-10 %, cluster %, gate results with reason codes, factor ratings with evidence, total score, band, action (buy/watch/reject), size, screenshot.
2. **Schedule outcome snapshots** at fixed horizons (+1h, +24h, +7d, +30d): price, mcap, liquidity, holders, and whether it was rugged or unsellable.
3. Label each candidate with **two outcomes**: *peak multiple* (the fantasy) and *realisable multiple* under your actual exit rules and liquidity (→ 18.28, 18.29). Backtest on the second.
4. Compute funnel metrics weekly: gate pass rate, share of rugs among passes, hit rate (≥3x and ≥10x *realisable*) by band, average realised multiple by band, and costs.
5. **Write a hypothesis before testing it**, e.g. "candidates with ≥3 independent proven wallets beat those without". Then test only that. Don't trawl 50 variables for the one that looks good.
6. **Split your data in time:** design and tune on months 1–2, then test untouched on month 3. If performance collapses out-of-sample, the rule was curve-fitted.
7. Forward-test changes at **reduced size** for at least 50–100 decisions before promoting them to full rules.
8. Monthly review: change at most one or two things, document the change and the reason, and keep a version history of your rules.

**Why it's good**
- It is the only reliable way to tell skill from luck in a game dominated by variance and survivorship.
- Logging rejects shows you whether your gate is too tight (killing winners) or too loose (letting rugs through). That is invisible from trades alone.
- It produces *your* outcome distribution, so sizing stops depending on internet anecdotes.
- Writing evidence at decision time makes hindsight rewriting ("I knew it would rug") impossible.
- Over months, it builds genuine pattern recognition grounded in data rather than memorable screenshots.

**Why it's bad / risks / limitations**
- **Small samples.** Big winners are rare, so dozens of trades say almost nothing about the tail. Confidence intervals are enormous (see worked example).
- **Survivorship in data sources:** dead pairs and rugged tokens often drop out of screeners and APIs. A backtest on "tokens that still have data" is biased towards survivors, so log everything yourself, at the time.
- **Look-ahead bias:** using any number you couldn't have known at decision time, such as a holder count fetched an hour later, final Bubblemaps clusters or "it later got a CEX listing", inflates results.
- **Unrealistic fills:** assuming you bought at the first price seen ignores latency, priority-fee wars and slippage. Add a realistic entry delay and cost.
- **Regime change:** a rule that worked in a hot meme season can fail in a cold one, and launchpad mechanics change ⏳ (→ 18.21).
- It takes discipline and time, and most people stop logging during losing streaks, which is exactly when the data is most valuable.

**Expert notes**
- **Base rates first.** Compute the ≥10x realisable rate of *all gate-passers* before crediting your scoring. Your edge is the improvement over that base rate, not the raw hit rate.
- **Use confidence intervals** (e.g. Wilson intervals for proportions). "2 of 15 hit 10x" sounds like 13%, but the 95% interval is roughly 4–38%. Don't re-weight a scorecard on that.
- **How much data you need:** at a ~3% base rate for a ≥10x, ~1,000 logged candidates yields ~30 events, enough for a rough interval (~2–4%). Comparing bands needs even more. That's why automated logging (→ 18.26) matters.
- **Multiple-testing trap:** test 40 filters and about 2 will look "significant" at 5% by pure chance. Pre-register hypotheses, and confirm on fresh data.
- **Process-quality score:** add a field for "followed the protocol? Y/N". Many traders find their off-protocol trades account for a disproportionate share of losses, which is the cheapest edge to recover.
- **Counterfactual tracking:** for every rejected or watch-only coin, log what a standard unit would have made under your exit rules. Regret is data, not a reason to loosen gates.
- **Attribution by stage:** if your gate-passers do well but your *bought* subset does worse, your discretionary picking is subtracting value. That happens more often than traders like to admit.
- Keep raw snapshots (JSON) as well as summary fields. Later you'll want to test factors you didn't think of at the time, and you can only test them if the raw data exists.
- **Tax overlap:** the same log, with timestamps, amounts, prices and fees, is the backbone of UK CGT records (→ 12.5). One system serves both.
- Review **reason codes for rejects** monthly. Shifts there are an early warning that scam tactics or launchpad defaults have changed (→ 17.31).

**Worked example (hypothetical, 8 weeks of logging)**
- **400 candidates logged:** 290 rejected at the gate, 110 passed and were scored (A 15, B 40, C 55). Of the 290 rejects, 37 were confirmed rugs or unsellable within 24h, and 4 reached a ≥10x *peak* anyway (1.4%; 95% CI ~0.5–3.5%). Those four are the gate's false negatives.
- **Realisable ≥10x by band:** A 2/15 (13%, CI ~4–38%) · B 3/40 (7.5%, CI ~3–20%) · C 2/55 (3.6%, CI ~1–12%). The ordering looks right (A > B > C > rejects), but the intervals overlap heavily, so **it's not yet evidence of an edge**.
- **Peak vs realisable:** the two A-band "10x" coins peaked at 14x and 22x. Under the written ladder and liquidity constraints they realised ~6x and ~9x. A backtest on peaks would have overstated EV by more than 2x.
- **False-negative review:** 3 of the 4 rejected 10x coins failed G7 (bundled supply). In two of them the bundle later distributed into the run; one was luck. Decision: keep the gate unchanged. Loosening G7 to catch rare winners would have let in many of the 37 rugs.
- **Process check:** 9 trades were off-protocol (bought C-band or skipped the test sell). Together they lost ~2.5x as much as the on-protocol trades per unit. Action: hard rule, no C-band buys.
- **Next step:** keep logging to ~1,000 candidates before changing any weights, and forward-test one pre-written hypothesis ("F5 ≥ 4 improves realisable ≥3x rate") over the next 100 gate-passers.

**Related**
→ 8.15 EV & win-rate maths · → 8.16 Trade journaling · → 12.5 Record-keeping · → 16.5 Trade journal template · → 17.29 Forensic post-mortems · → 18.1 Survivorship bias · → 18.25 Scorecard · → 18.26 Pipelines · → 18.27 Sizing

---

## 18.31 — Traps disguised as gems

**Level:** 🔴 Expert

**What it is**
- Coins **engineered to show the exact signals early-winner hunters look for**: healthy distribution, smart-money buys, organic-looking hype, locked liquidity. The aim is to attract discovery-driven buyers as exit liquidity.
- They are the mirror image of Parts 1–3. Every positive signal in 18.9–18.24 has a counterfeit version, and the better your scorecard gets known (public checkers, popular screeners), the more precisely it gets gamed.
- This topic covers the *discovery-side* view: how good-looking signals are faked and how to tell. The rug mechanics themselves are covered defensively in Section 17 (→ 17.10–17.25).
- Coordinated pump-and-dumps, undisclosed paid promotion and wash trading are **harmful and, in many jurisdictions including the UK, potentially illegal** market abuse (→ 12.8). This topic explains them only so you can avoid being the victim.

**Trap gallery: what's faked, and the tell**

| Trap | What it looks like | The tell | Where to check |
|---|---|---|---|
| Disguised bundle | "Perfect" distribution: hundreds of holders, top 10 low | Many wallets first funded in the same few minutes, near-identical amounts, no history, same funding source a hop or two back | Bubblemaps, Solscan funding trace (→ 17.10, 17.13) |
| Fake smart money | Tagged "smart"/high-win-rate wallets buying early | The wallet's PnL comes mostly from coins deployed by the same cluster; it buys at launch and sells into followers | GMGN/Cielo wallet history (→ 18.18) |
| KOL preload | Big account calls a fresh gem | Linked wallets bought minutes before the post, and sell within minutes after | Wallet timing vs post timestamp (→ 18.19, 17.22) |
| Bot-made chart | Smooth staircase, constant activity, "strong volume" | Uniform trade sizes, low unique makers vs transactions, vol/liq extreme, price barely moves on big volume | DexScreener makers count, trade tape (→ 17.14) |
| Bought attention | Trending lists, boosts, "organic" threads | Paid boost/trending badge, coordinated identical posts, new or renamed accounts | Screener boost labels, account age (→ 17.15) |
| Copycat ticker | Same name as a live runner, "the real one", "v2" | Different CA, recent deploy, liquidity tiny vs claims | Verify CA from the original's own channels (→ 17.4) |
| Fake revival/CTO | "Community took over a dead gem" | Old insider wallets re-accumulating, new "community" Telegram run by unknowns | Holder overlap with original insiders (→ 17.21, 18.24) |
| Delayed switch | Clean at launch | EVM: tax/blacklist modifiable, upgradeable proxy; Solana: Token-2022 authorities (e.g. transfer-fee or delegate) retained | Contract code and authorities, not just checker score (→ 17.18, 17.19) |
| Lock theatre | "LP locked 🔒" | Only part of LP locked, very short lock, or lock on a different pool | Lock contract, amount, expiry (→ 17.25) |
| Holder inflation | Holder count rocketing | Thousands of dust airdrops, or tiny wallets that never traded | Distribution by balance size; buys vs transfers |
| News-race cabal | Instant coin on a viral news story | Dozens of same-name coins in minutes, and the "winner" picked by insider buying and paid promotion | Compare all same-name launches and their funding (→ 18.16) |

**What it's used for**
- Adding a **"counterfeit check"** to every positive signal before it earns points on your scorecard (→ 18.25).
- Explaining why the *most* convincing early setups sometimes deserve *more* suspicion, not less.
- Updating your gates and pipeline as manipulators adapt (→ 17.31, 18.26).
- Protecting your wallet watchlist from being poisoned by farmed "smart" wallets (→ 18.18).

**How to spot & avoid it**
1. **Treat every positive signal as a claim to verify.** Ask: "How would someone fake this, and what would the fake look like?"
2. **Trace funding two hops back** on the earliest 20–50 buyers. Shared sources, same-minute funding and near-identical amounts point to one operator. A shared *CEX* hot wallet alone is weak evidence, because thousands of real users withdraw from it, so look for timing and amount patterns too.
3. **Audit any "smart" wallet before trusting its buy:** where did its profits come from? Did it buy *other* teams' coins early and hold, or only this cluster's coins at launch?
4. **Line up timestamps:** KOL post time vs linked-wallet buys vs first big sells. Buys just before a post and sells into it is the classic preload pattern.
5. **Check the tape, not just the totals:** unique makers vs transaction count, trade-size variety, and whether big "volume" actually moves price.
6. **Ignore paid placement as a signal.** Boosts, trending slots and paid profiles only tell you someone spent money, and that someone is often the dev.
7. **Read the contract/authorities yourself** for anything a checker marks as "fine but…". Delayed switches live in the "warnings" section.
8. **Compare against same-name competitors** on news-driven launches, and ask why *this* one is the winner.
9. If two or more counterfeit tells appear, **reject outright**. Don't try to trade the manipulation "early". You are not faster than the operator.

**Why it's good**
- Learning the counterfeits makes every real signal more valuable, because you stop paying for fake ones.
- It saves your biggest losses, which usually come from high-conviction entries into convincing traps rather than random small punts.
- It keeps your scorecard honest as tactics evolve, so you don't end up optimising for exactly what scammers optimise against.
- It protects your watchlist, alerts and copy-trading inputs from contamination.

**Why it's bad / risks / limitations**
- Some tells are **ambiguous**. Real communities also coordinate raids, and real early buyers also cluster on CEX withdrawals, so false positives will make you skip some genuine winners.
- Thorough tracing takes time, and on fast coins the opportunity (or the trap) is gone before you finish.
- Operators adapt: once a tell becomes well known (e.g. same-block bundles), they spread across blocks, hops and CEXs. Your checks age.
- Tools disagree. Bubblemaps, GMGN tags and RugCheck can give conflicting pictures ⏳, and none sees off-chain coordination.
- A coin can be a trap **and** still pump hard for a while. Being right about the manipulation doesn't stop the chart going up first, which tempts people to "play it anyway".

**Expert notes**
- **The convincingness paradox:** organic launches are usually messy, with uneven early distribution, scrappy art and bursty volume. A launch that looks textbook-perfect in its first 30 minutes may have been built to look that way.
- **Smart-money decay:** wallets that were genuinely sharp get copied, so they sometimes start *selling into* their followers. A wallet's edge can turn into an exit strategy against you (→ 18.17).
- Insider clusters often rotate across many coins. If you map one cluster, add it to a **blocklist** that your pipeline checks automatically against early buyers (→ 18.26).
- **Social-signal laundering:** paid posts are routed through mid-size accounts and "alpha" group screenshots so they look grassroots. Undisclosed paid promotion is a consumer-protection and market-abuse issue in the UK (FCA financial-promotion rules ⏳, → 12.11).
- **Timing tell:** genuine attention usually grows in waves with pauses. Manufactured attention often arrives as a single synchronised burst across many accounts within minutes.
- **Second-order trap:** "anti-rug" branding (renounced, locked, "fair launch", "no team tokens") is cheap to claim. Verify each claim; the branding itself carries zero points.
- On news-race coins, the first coin with real organic traction often isn't the first deployed, and the insider-picked one can look the most polished.
- Keep a personal **trap archive**: CA, screenshots, what fooled you, the tell you missed. Revisit it monthly. It's the fastest-improving part of most experts' process (→ 17.29).

**Worked example (hypothetical)**
- **$NOVA**, 30 minutes old: 1,800 holders, top 10 at 12%, three GMGN-tagged "smart" wallets in, a 400k-follower account posting "early gem 👀", #3 on a screener trending list, "LP locked". On a naive scorecard it scores ~85, band A.
- **Funding trace:** ~1,100 of the 1,800 holders were funded within a 4-minute window with 0.11–0.13 SOL each, routed through a handful of intermediate wallets back to two sources. That is a disguised bundle holding ~38% of supply.
- **Smart wallets:** all three earned most of their 90-day PnL on five earlier coins whose deployers were funded from the same two sources. They are farmed wallets, not independent smart money.
- **KOL timing:** the three wallets bought 6 minutes *before* the post. The trending slot was a paid boost. The lock covered ~20% of LP for 7 days.
- **Outcome (illustrative):** the cluster distributed into the post-driven buying, and the price fell ~85% within 40 minutes. A gate check on G7 (insider supply) would have rejected it in under five minutes.
- **Lesson:** each signal looked positive on its own. Only verifying the *source* of each signal exposed the trap.

**Related**
→ 9.5 Pump & dumps · → 9.8 Fake volume & holders · → 9.9 Fake socials · → 12.8 Market-manipulation law · → 17.10 Bundle detection · → 17.13 Cluster analysis · → 17.21 CTO traps · → 17.22 KOL-coordinated dumps · → 18.18 Fake smart wallets · → 18.19 KOL dynamics

---

## 18.32 — The master early-discovery protocol (full SOP)

**Level:** 🔴 Expert

**What it is**
- A single **standard operating procedure** that chains everything in Section 18 (and the defensive core of Section 17) into one repeatable loop: **Prepare → Discover → Reject fast → Gate → Score → Size → Enter → Monitor → Exit → Journal → Review.**
- It's designed to be followed the same way every session, so results reflect the *process*, which can be measured and improved, rather than mood or luck.
- It assumes nothing about outcomes. Even run perfectly, most entries lose. Its goals are to keep each loss small, give rare winners room, and produce honest data on whether you have any edge.

**What it's used for**
- Running discovery as a disciplined routine instead of doom-scrolling feeds.
- Making sure no step that prevents catastrophe (CA check, gate, sizing cap, exit plan) is ever skipped under FOMO.
- Producing consistent journal data for backtesting (→ 18.30).
- Handing your process to a future you who is tired, excited or on tilt.

**How to use it: the protocol**
1. **[Prepare] Bankroll check:** confirm the bankroll is money you can lose entirely (→ 14.9). Note current bankroll, unit size (0.25–0.5%, → 18.27), open positions and today's maximum new entries (e.g. 3–5).
2. **[Prepare] State check:** sober, rested, not chasing a loss (→ 14.5). If any answer is "no", run discovery in watch-only mode.
3. **[Prepare] Wallet hygiene:** trade from a dedicated hot wallet holding only the day's working capital. Vault funds stay separate. Approvals are clean (→ 2.8, Revoke.cash on EVM).
4. **[Prepare] Market regime:** is meme season hot or cold, which chain and launchpad hold attention, and what's the meta (→ 7.4, 18.21)? Adjust factor weights if your rules allow it.
5. **[Discover] Pull candidates** from your pipeline alerts (→ 18.26), wallet-watchlist alerts (→ 18.18), launchpad and new-pair feeds (→ 18.6) and catalyst scans (→ 18.16). Note the source of each.
6. **[Reject fast] First-five-minutes filter (→ 18.8):** copycat ticker, no meme, dead socials, absurd mcap ÷ liquidity, obvious dev dump. Most candidates die here, so log the reason code and move on.
7. **[Gate] Verify the CA** from two independent sources (G1).
8. **[Gate] Authorities and contract:** mint/freeze revoked, no dangerous Token-2022 extensions, no EVM tax/blacklist/proxy switches (G2–G3).
9. **[Gate] Liquidity:** on curve, or LP burned/locked with expiry checked (G4).
10. **[Gate] Sellability:** honeypot simulation plus a tiny test buy and sell if warranted (G5).
11. **[Gate] Holders and insiders:** top-10 excluding pools, bundle/sniper share, cluster map, dev funding and history (G6–G8). Use the counterfeit checks from 18.31 on every positive-looking signal.
12. **[Gate] Exit feasibility:** planned size ≤ ~1–2% of the quote reserve (G9, → 18.29). Any gate fail means reject and log, no exceptions.
13. **[Score] Rate F1–F9 with written evidence**, apply penalties, compute the band (→ 18.25). Write a one-line bear case.
14. **[Size] Band to size:** A = 1 unit, B = ½ unit, C = watchlist plus milestone alerts. Then apply the caps: max open gems, max % of bankroll in unrealised early positions.
15. **[Plan] Write the exit plan before buying:** ladder rungs, moonbag rule, thesis-invalidation triggers, time stop (→ 18.28, 16.4).
16. **[Enter] Execute carefully:** correct CA, sensible slippage, MEV protection where available, a priority fee appropriate to congestion (→ 5.8–5.10). Don't chase more than your pre-set entry range.
17. **[Enter] Log immediately:** entry price/mcap, size, fees, score, band, screenshots (→ 18.30).
18. **[Monitor] Set alerts:** price at each rung, liquidity drop (e.g. −20%), dev or cluster wallet sells, authority or LP changes (→ 17.27).
19. **[Monitor] Check on a schedule** (e.g. at rungs and at fixed times), not by staring. Re-score only at milestones.
20. **[Exit] Execute rungs as written.** Get initials out at rung 1. Size each sell to liquidity, and switch to flow-based selling if the position is large relative to the pool (→ 18.29).
21. **[Exit] Thesis or gate break = full exit now,** whatever the price (→ 17.28). Volatility alone is not a thesis break.
22. **[Exit] Time stop:** if nothing has happened within the window you wrote down (e.g. 24–72h for early gems), exit and free the capital.
23. **[Journal] Close the record:** realised multiple, costs, followed protocol Y/N, what you'd change. Schedule outcome snapshots for watched and rejected coins.
24. **[Bank] Move profits out on schedule:** a fixed share of realised gains to the vault, stables or fiat (→ 5.15), with CGT set aside (→ 12.2).
25. **[Review] Weekly:** funnel metrics, band hit rates, off-protocol trades, the trap archive. **Monthly:** at most one or two rule changes, version-logged, and forward-tested at reduced size.
26. **[Circuit breakers]:** bankroll −25% from peak → halve the unit; −40% → stop for two weeks and audit; three off-protocol trades in a week → watch-only mode for a week.

**Why it's good**
- Every known way to lose catastrophically (wrong CA, honeypot, unlocked LP, oversizing, no exit plan, tilt) has a dedicated step, so it can only happen if you skip a step, and the journal will show it.
- The order is cost-efficient: cheap rejections first, expensive analysis only on survivors, and money only after everything else.
- It produces clean, comparable data, which is the only route to knowing whether your edge is real.
- Pre-commitment (written exits, circuit breakers) protects you from your own worst moments.
- It scales: the same protocol works with manual discovery or a full pipeline. Only the Discover step changes.

**Why it's bad / risks / limitations**
- It's slow compared with pure sniping. You will miss some explosive curve-stage runners, deliberately.
- No protocol removes the base rate. Most entries still lose, and long losing streaks remain normal (→ 18.27).
- Protocols decay: launchpad mechanics, scam tactics and tools change ⏳, so an unreviewed SOP slowly turns into theatre.
- Following it rigidly in edge cases (a coin with genuinely unusual mechanics, say) can be wrong. Deviations should be rare, written and reviewed, never improvised.
- The biggest risk is human: the protocol only works if you follow it when you're excited, which is exactly when you won't want to.

**Expert notes**
- **Measure protocol adherence as a key metric.** Many experienced traders find that following their own rules matters more to PnL than any single signal.
- **Make skipping expensive:** a physical or digital checklist that must be ticked before the buy button, and pre-filled journal entries.
- **Watch-only days are productive:** gating and scoring without buying still builds data, and keeps you sharp without risk.
- The protocol is **chain-agnostic, but the thresholds aren't**. Keep a small per-chain/per-launchpad config (liquidity floors, default authorities, typical fees ⏳) and review it monthly.
- Split roles mentally: "researcher you" fills the scorecard, "risk-manager you" sizes and gates, "trader you" only executes. When they disagree, risk-manager you wins.
- Expect the protocol to feel boring when it's working. Excitement usually means a step is being skipped.
- **UK practicalities:** keep the journal CGT-ready (dates, GBP values, fees), remember token-to-token swaps are disposals, and don't rely on offshore platforms that may not be accessible or permitted for UK users ⏳ (→ 12.2, 12.7).
- Re-read Section 17 Part 4 (→ 17.32) alongside this SOP. Defence and discovery are two halves of one process.

**Worked example (hypothetical session)**
- **Prepare:** bankroll $10,000, unit $50 (0.5%), 7 open gems, max 3 new entries today. Rested and not tilted. Market regime: warm, with Solana launchpads leading ⏳.
- **Discover → Reject:** 140 pipeline alerts and watchlist pings over three hours; 118 rejected by the five-minute filter (reason codes logged).
- **Gate:** of 22 survivors, 17 fail: 6 on insider/cluster supply, 4 on authorities or Token-2022 extensions, 3 on LP, 2 on dev history, 2 on exit feasibility. That leaves 5 gate-passers.
- **Score:** one A (82), one B (67), three C (51–60). The A gets $50, the B gets $25, and the Cs go to the watchlist with milestone alerts. Exit plans are written for both buys before clicking.
- **Monitor/exit (over the following days):** the B coin hits its time stop flat and is sold for ~−4% after costs. The A coin runs to 4x, initials come out at 2.5x, a rung sells at 4x, then it falls back. The moonbag trails out at 2.2x, so the position realises ~2.6x overall. One C coin later goes 8x without you, and the counterfactual is logged, not chased.
- **Review:** session net ≈ +$79 on $75 deployed. That is a tiny number, which is exactly the point: the result is a data point, the bankroll is intact, and the protocol was followed 100%.

**Related**
→ 6.15 Full research checklist · → 14.10 Rules & routines · → 16.1 Pre-buy checklist · → 16.6 Daily routine · → 16.9 Decision flowchart · → 17.32 Master rug-avoidance protocol · → 18.8 First-five-minutes filter · → 18.25–18.31 (this part)

---

## Part summary — key takeaways

- Nobody reliably finds 100x coins. A system only nudges the odds and keeps you solvent long enough for rare outliers to matter.
- Run a **hard rug gate before any scoring**. No amount of meme quality outweighs a live mint/freeze authority, unlockable LP or a bundled supply.
- Score with written evidence, map the score to coarse bands, and size by band. Never upsize on a hunch.
- Automate the boring 90% (sourcing, cheap gates, logging) but keep judgement and execution manual. "Alert" means "review", never "buy".
- Log **everything, including rejects**, with snapshots at decision time. That's the only way to measure false negatives and backtest honestly.
- Gem portfolios follow power laws: the mean can be positive while the **median batch loses**, and in the illustrative model about 54% of 50-bet batches lost money.
- In fat-tailed distributions the growth-optimal bet is tiny (~0.5% in the illustrative model), and 2–5% bets turned a positive edge into likely ruin.
- A handful of winners must pay for dozens of zeros: ~4–5 realised 10x to cover 40 zeros, or one 40x.
- Exit ladders should bank initials early, sell roughly equal *dollar* amounts at milestones and keep a moonbag with a pre-set rule. Separate volatility from thesis failure.
- **Market cap is paper.** Total extractable value is capped by the quote reserve plus new buyer flow. Keep positions ≤ ~1–2% of the quote reserve.
- Backtest on **realisable** multiples, not peaks. Use confidence intervals, and beware survivorship, look-ahead and multiple-testing bias.
- Every positive signal has a counterfeit. Verify the *source* of distribution, smart money, hype and locks before giving them points.
- The master SOP puts a dedicated step against every known catastrophic loss. Adherence to it is your most important metric.
- UK: every rung and every swap is a CGT disposal. Keep the journal tax-ready and set tax aside as you realise gains.

## Quick-reference card

| Stage | Rule of thumb | Ref |
|---|---|---|
| Bankroll | Only money you can lose entirely; unit 0.25–0.5% of current bankroll | 18.27, 14.9 |
| Fast reject | Copycat, no meme, dead socials, absurd mcap ÷ liq, dev dumping → log and skip | 18.8 |
| Gate (all must pass) | CA ×2 sources · mint/freeze revoked · no Token-2022/EVM switches · LP curve/burned/locked · test sell OK · top-10 ≤ ~25–30% · insiders ≤ ~10–15% · clean dev · size ≤ 1–2% of Q | 18.25, Sec. 17 |
| Score | F1 meme 15 · F2 meta 10 · F3 holders 15 · F4 volume 10 · F5 wallets 10 · F6 social 10 · F7 liq 10 · F8 dev 10 · F9 asymmetry 10, minus penalties | 18.25 |
| Bands | A ≥80 = 1 unit · B 65–79 = ½ unit · C 50–64 = watch · <50 = reject | 18.25 |
| Counterfeit check | Trace funding 2 hops · audit "smart" wallets · KOL timing · tape quality · ignore paid placement | 18.31 |
| Exit plan (pre-written) | Initials out at 2–3x · equal-$ rungs at $1M/$5M/$10M/$25M · 10–25% moonbag with wide trail · thesis break = full exit · time stop | 18.28 |
| Liquidity | Impact ≈ V ÷ (Q + V); Q ≈ ½ displayed liquidity; split large exits into buyer flow | 18.29 |
| Caps | ≤ ~20 open gems · ≤ ~10% of bankroll in unrealised early positions · max 3–5 new entries/day | 18.27, 18.32 |
| Circuit breakers | −25% from peak → halve unit · −40% → 2-week stop + audit · 3 off-protocol trades/week → watch-only | 18.32 |
| Journal | Log every candidate + rejects; snapshots at +1h/+24h/+7d/+30d; label realisable multiple | 18.30 |
| Review | Weekly funnel + band hit rates; monthly ≤ 2 rule changes, forward-tested at reduced size | 18.30, 18.32 |

> **Not financial advice.** Illustrative numbers come from hypothetical models, not predictions. Tools, endpoints, launchpad
> mechanics and UK rules marked ⏳ change. Verify before relying on them.
