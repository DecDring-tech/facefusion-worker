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
