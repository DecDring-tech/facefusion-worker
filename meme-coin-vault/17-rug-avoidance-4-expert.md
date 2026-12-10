# 17 — Rug Avoidance Mastery · Part 4: 🔴 Expert Systems

> Parts 1–3 taught you to *see* rugs. Part 4 turns that knowledge into **systems**: a weighted scoring model, live monitoring of open positions, pre-decided exit protocols, forensic post-mortems that feed back into your model, probability-based sizing, and a habit of tracking how scams evolve.
> It ends with **17.32, the master SOP** that ties all of Section 17 together, from "I found a CA" to "position closed".
> After this part you should be able to: score any token's rug risk consistently, size positions so a rug is survivable, get alerted when risk changes mid-trade, exit by protocol rather than emotion, and learn something measurable from every loss.
> This section is **defensive**. Nothing here explains how to run a rug, bundle a launch or manipulate a market. **Not financial advice.** Items marked ⏳ are time-sensitive: tools, thresholds and platform mechanics change fast. The reader is assumed to be UK-based.

**Contents**
- 17.26 Building a personal rug-risk scoring model
- 17.27 Real-time monitoring & alerts on open positions
- 17.28 Exit protocols when rug signals appear mid-trade
- 17.29 Forensic post-mortems: learning from every rug
- 17.30 Probabilistic thinking: no coin is "safe" — sizing for rug risk
- 17.31 Evolving scam tactics & staying current ⏳
- 17.32 The master rug-avoidance protocol (full SOP)
- Part summary — key takeaways
- Quick-reference card

---

## 17.26 — Building a personal rug-risk scoring model

**Level:** 🔴 Expert

**What it is**
- A **rug-risk scoring model** is a fixed, written scorecard that turns the checks from Parts 1–3 into one comparable number (0–100, higher = riskier) plus a set of **hard gates** that reject a token outright regardless of score.
- It has two layers: **non-compensatory gates** (any single failure = NO, nothing can "make up" for active mint authority) and **compensatory weighted factors** (several moderate concerns add up).
- Each factor is scored on a small ordinal scale (0 = low risk, 1, 2, 3 = high risk) using **pre-defined bands**, then multiplied by its weight; weights sum to 100.
- It is a *risk* score, not a *quality* score. A token can score 10 (low rug risk) and still be a terrible trade because nobody cares about the meme; opportunity is scored separately (→ 18.25).
- "Personal" matters: the weights below are a starting template. Your version should be calibrated on your own journal of outcomes (→ 17.29), your chains and your time horizon.

**What it's used for**
- **Consistency:** the same token should get the same verdict whether you're calm at 10am or tilted at 2am after a loss.
- **Speed:** once the bands are memorised, a full score takes 3–6 minutes with a terminal plus Bubblemaps/explorer open.
- **Sizing input:** the score maps directly to a position-size multiplier (→ 17.30), so "a bit sketchy" becomes "quarter size" instead of a vague feeling.
- **Learning loop:** storing the factor scores for every trade lets you later test which factors actually predicted rugs in *your* data.
- **Re-scoring mid-trade:** the same card, re-run when an alert fires (→ 17.27), tells you whether risk has materially changed.

**How to use it**
1. **Run the hard gates first** (table A). Any "fail" = stop. Do not score; do not "just take a small one".
2. **Score each weighted factor 0–3** using the bands in table B. Write down the evidence for each score in one line (e.g. "top10 ex-pool 24% — Solscan holders, 14:05").
3. **Unknown = 2 by default.** If you cannot verify a factor (tool down, chain unsupported, data hidden), score it 2, not 0. Missing data is itself risk.
4. **Compute points** for each factor: `weight × score ÷ 3`. Sum to a total out of 100.
5. **Map the total to a band** (table C) and apply the size multiplier and monitoring level.
6. **Apply the "two-3s rule":** if any two factors score 3, treat the token as Extreme regardless of total. Concentrated danger in two places is worse than mild danger everywhere.
7. **Log the card** (all 11 factor scores, total, decision, size) in your journal before you buy (→ 16.5).
8. **Re-score on triggers:** graduation/migration, any monitoring alert, a 3x move either way, or every 24h held.

**Table A — Hard gates (any fail = NO TRADE)** ⏳ thresholds are starting points, consistent with → 16.2

| # | Gate | Fail condition |
|---|---|---|
| G1 | Source of CA | CA came from a DM, reply, or unofficial link; doesn't match official socials (→ 17.4) |
| G2 | Mint authority / hidden mint | Active on Solana; owner-callable mint on EVM (→ 17.6, 17.18) |
| G3 | Freeze authority / blacklist | Freeze active (SOL); owner blacklist/whitelist on EVM |
| G4 | Dangerous Token-2022 extensions | Permanent delegate, unknown transfer hook, changeable transfer fee (→ 17.19) |
| G5 | Sellability | Honeypot / sell simulation fails / sell tax > 10% or modifiable (→ 17.8) |
| G6 | Liquidity control | Post-graduation/manual LP unlocked, or lock expires within days, or fake locker (→ 17.7, 17.25) |
| G7 | Upgradeability | Upgradeable proxy controlled by an EOA with no timelock (EVM) (→ 17.18) |
| G8 | Single-wallet concentration | Any non-pool, non-burn, non-CEX wallet > 10% |
| G9 | Top-10 concentration | Top 10 (ex-pool/burn/CEX) > 30% |
| G10 | Bundle/sniper supply still held | > 15% of supply still held by bundle/sniper-flagged wallets (→ 17.10, 17.11) |
| G11 | Dev holding | Dev/deployer-linked wallets hold > 5% |
| G12 | Known bad actor | Deployer or funder linked to a confirmed prior rug (→ 17.12) |

**Table B — Weighted factors (score 0–3; points = weight × score ÷ 3)**

| # | Factor (weight) | 0 — low risk | 1 | 2 | 3 — high risk |
|---|---|---|---|---|---|
| F1 | Contract & privilege residuals (10) | Standard launchpad/SPL or verified EVM code; all authorities revoked; immutable metadata; no tax | Mutable metadata, or fixed tax ≤ 2%, or benign extension (e.g. metadata pointer) | Owner not renounced but no dangerous functions found; tax 3–5%; unusual but unexploited code paths | Owner-adjustable parameters (limits, fees within capped range), unverified code, obfuscated logic |
| F2 | Liquidity structure & depth (12) | LP burned / platform-controlled; liquidity ≥ 10% of mcap; one main pool | Liquidity 5–10% of mcap, or reputable lock > 6 months | Liquidity 2–5% of mcap; lock < 30 days; extra pools seeded by deployer | Liquidity < 2% of mcap; one-sided or team-controlled concentrated liquidity (→ 13.11, 10.5) |
| F3 | Top-10 holders ex-pool/burn/CEX (12) | < 12% | 12–20% | 20–25% | 25–30% (> 30% = gate G9) |
| F4 | Bundle/sniper/insider supply still held (15) | < 3% | 3–6% | 6–10% | 10–15% (> 15% = gate G10) |
| F5 | Dev wallet forensics (12) | Funded from an aged, traceable wallet; no prior launches or prior launches still alive; dev < 1% | Fresh wallet, clean funding, no history | Serial deployer with mostly dead launches; fresh CEX-funded wallet; dev dumped whole bag in first minutes | Bridge/mixer-hop funding, ties to suspicious deployers, dev holds 3–5% (> 5% = G11) |
| F6 | Linked clusters (Bubblemaps/funding) (10) | No meaningful clusters in top 50 | Small clusters < 3% combined | Linked clusters 3–10% | Linked clusters > 10% |
| F7 | Volume authenticity (8) | Many unique makers; natural size distribution; sane vol/liquidity | Some bot patterns, mostly organic | High vol/liquidity with flat price; repeated identical sizes; few makers | Volume mostly wash (→ 17.14) |
| F8 | Social authenticity (7) | Aged accounts, real engagement, organic replies | New but organic | New account with bought followers; renamed account; bot replies | Impersonation, fake partnerships, deleted/locked chats (→ 17.15, 17.16) |
| F9 | Promotion pattern (6) | Organic spread, no paid calls | Disclosed boosts/ads only | Synchronised KOL posts, call-group pushes | Known dumper KOL wallets in holders; celebrity with undisclosed allocation (→ 17.22, 17.23) |
| F10 | Order flow & chart (5) | Healthy two-way trade, dips bought by varied wallets | Slightly odd | Staircase with almost no sells; large sells absorbed by linked wallets | Pre-rug patterns: liquidity drip, insiders consolidating, dev transfers to new wallets (→ 17.24) |
| F11 | Age & context (3) | > 7 days, survived real drawdowns | > 24h | < 24h | < 1h, or a launchpad/chain with a current rug wave ⏳ |

**Table C — Score bands → action** (illustrative starting point; calibrate on your own data)

| Total | Band | Size multiplier (of your normal unit, → 8.2) | Monitoring (→ 17.27) |
|---|---|---|---|
| 0–20 | 🟢 Low (still not "safe") | 1.0× | Standard alerts |
| 21–35 | 🟡 Moderate | 0.5× | Standard + dev/top-holder sell alerts |
| 36–50 | 🟠 High | 0.25×, scalp-only, pre-set exits | Tight: all alerts, stay at screen |
| > 50, or two factors at 3, or any gate fail | 🔴 Extreme | 0× — no trade | — |

**Why it's good**
- Turns a pile of 30+ checks into one decision you can execute in minutes, which matters when launches move in seconds.
- Separates "instant kill" problems from "adds up" problems, which is how real risk behaves: one mint authority is fatal, one new X account isn't.
- Forces you to write evidence down, which exposes lazy checks ("I didn't actually look at the funding wallets").
- Makes your process auditable: after 100 trades you can see whether Moderate-band tokens really rugged less than High-band ones.
- Reduces the influence of hype, since a KOL post can only move F9 (6 points), not override 94 other points.

**Why it's bad / risks / limitations**
- **False precision:** a score of 31 vs 34 means nothing. The bands are what matter; don't argue over single points.
- **Goodhart's law:** once a metric becomes widely used, scammers optimise against it. Public tools' thresholds (top-10 %, bundle %) are already gamed by spreading supply across many fresh wallets (→ 17.31).
- **Garbage in, garbage out:** terminal "bundle" and "insider" flags are heuristics that miss some wallets and mislabel others ⏳.
- **Correlated factors:** F4, F5 and F6 often measure the same insider group from three angles; adding them can double-count. That's acceptable for a defensive model (it errs towards caution) but be aware of it.
- **Static weights in a changing market:** a model calibrated during one launchpad meta can be wrong after platform mechanics change ⏳.
- **It cannot see intent.** A clean-looking team can still decide to dump next week (→ 17.20); a score is a snapshot, not a promise.

**Expert notes**
- **Use separate cards per context.** A bonding-curve token (pre-graduation), a freshly migrated token, a manual EVM deploy and a week-old runner have different risk drivers. For bonding-curve tokens, F2 is mostly irrelevant and F4/F5 dominate; for manual EVM deploys, F1 and the gates dominate.
- **Calibrate with outcomes.** After ~100 logged tokens, tabulate "rugged / soft-rugged within 7 days" (yes/no) per band. If your 🟢 band rugs nearly as often as 🟠, your factors are not discriminating and need rework.
- **Graduate to a simple statistical model only if you have data.** With a few hundred labelled examples, a logistic regression on the 11 factor scores gives data-driven weights; with fewer, hand weights plus judgement are more robust than an overfit model.
- **Measure calibration, not just accuracy.** If you assign probabilities (→ 17.30), track a Brier score (mean squared error of your probability vs outcome) over time; lower is better.
- **Asymmetric error costs:** a false negative (buying a rug) costs ~100% of the position; a false positive (skipping a fine token) costs only opportunity. Weight your model so it errs towards false positives.
- **Recency weighting:** when updating weights, give the last 1–3 months more influence than older trades, because tactics evolve (→ 17.31).
- **Score the delta, not just the level.** A token going from 22 to 38 in an hour is more alarming than one sitting at 38 since launch; rising risk often means insiders are preparing to exit.
- **Keep a "veto" slot.** Allow yourself one free-text veto ("something feels off: dev replies are scripted") that can reject but never approve. Intuition may veto; it may not override gates.
- **Opportunity and risk are separate axes.** A 2×2 (low/high risk × low/high opportunity) works better than blending them; only low-risk/high-opportunity gets full size.
- **Exclude the right addresses** before computing concentration: the AMM pool vault, burn addresses, bonding-curve account, and labelled CEX hot wallets. Including them makes everything look concentrated; wrongly excluding an insider wallet labelled as "pool" makes things look clean.

**Worked example (hypothetical)**
- Token **$GLORP** (hypothetical), Solana, graduated from a launchpad to its AMM 3 hours ago; mcap $1.2M, liquidity $180k.
- **Gates:** CA matches the project's X bio ✅; mint & freeze revoked ✅; standard SPL token ✅; sell simulation fine ✅; LP platform-controlled ✅ ⏳; largest wallet 4.1% ✅; top-10 24% ✅; bundle-held 9% ✅; dev 0% ✅; no confirmed rug links ✅. All gates pass.

| Factor | Evidence (one line) | Score | Points |
|---|---|---|---|
| F1 Contract (10) | Standard token, but metadata mutable | 1 | 3.3 |
| F2 Liquidity (12) | Liquidity 15% of mcap, single pool | 0 | 0.0 |
| F3 Top-10 (12) | 24% ex-pool | 2 | 8.0 |
| F4 Bundles (15) | 9% still held by bundle-flagged wallets | 2 | 10.0 |
| F5 Dev (12) | Fresh CEX-funded wallet; 6 prior launches all dead < $100k; sold whole bag at graduation | 2 | 8.0 |
| F6 Clusters (10) | Two clusters (5% + 4%) share one funder | 2 | 6.7 |
| F7 Volume (8) | Mostly organic, some repeated micro-buys | 1 | 2.7 |
| F8 Social (7) | X account 3 days old, 4k followers, ~20 likes/post | 2 | 4.7 |
| F9 Promotion (6) | Two KOLs posted within 5 minutes of each other | 2 | 4.0 |
| F10 Order flow (5) | Mostly healthy, minor staircase | 1 | 1.7 |
| F11 Context (3) | < 24h old | 2 | 2.0 |
| **Total** | | | **51.1 → 🔴 Extreme: no trade** |

- **Lesson:** every gate passed and the chart looked strong, yet the *combination* of linked clusters, a serial-deployer dev and synchronised KOL posts pushes it over 50. That pattern is typical of an insider-distribution setup.
- **Sensitivity check:** if the two clusters turned out to be unrelated (F6 → 0) and the dev had one prior launch still alive (F5 → 1), the total would fall to ~40 (🟠 High): a quarter-size scalp at most, with tight alerts.

**Related**
→ 6.15 Full research checklist · → 16.1 Pre-buy checklist · → 16.2 60-second rug check · → 17.5 Reading safety-checker reports · → 17.9–17.13 Holder, bundle, dev & cluster forensics · → 17.30 Sizing for rug risk · → 18.25 Scoring early candidates

---

## 17.27 — Real-time monitoring & alerts on open positions

**Level:** 🔴 Expert

**What it is**
- **Position monitoring** is watching the specific on-chain and off-chain signals that tell you a token you *already hold* is becoming more dangerous, and getting notified fast enough to act.
- It is different from discovery alerts (→ 18.26): discovery asks "what's new and interesting?", monitoring asks "has anything changed about the thing I'm exposed to?"
- It runs on three layers: **built-in tool alerts** (terminal dev-sell alerts, wallet trackers), **third-party webhook/alert services**, and **your own scripts** reading APIs and RPC directly.
- The goal is not to beat a one-transaction hard rug (usually impossible) but to catch **slow rugs, staged insider exits, authority changes and liquidity erosion** while there is still liquidity to sell into.

**What it's used for**
- Catching the **dev or insider cluster starting to sell** in tranches (→ 17.20).
- Detecting **liquidity drops** (LP withdrawals, a pool being drained by sells) before the price fully reflects them.
- Spotting **privilege changes**: mint/freeze authority re-assigned (rare after revocation, but possible on non-standard tokens), owner changes, proxy upgrades, tax changes on EVM.
- Watching **top-holder consolidation**: many small insider wallets transferring to one wallet, often a prelude to a large sell.
- Tracking **KOL/caller wallets** that bought before promoting, so you know when they exit (→ 17.22).
- Noticing **social collapse**: X account renamed/deleted, Telegram locked, website down.

**How to use it**
1. **At entry, build a watchlist for the position:** token mint/contract, main pool address, deployer wallet, dev-linked wallets, top 10–20 non-pool holders, identified bundle/sniper clusters, and any KOL wallets that hold it.
2. **Set terminal alerts** (e.g. dev-sell or top-holder-sell notifications in tools such as GMGN, Photon, BullX or Axiom ⏳ — feature sets change).
3. **Set wallet-tracking alerts** for dev and cluster wallets in a tracker such as Cielo or the tracking tab of your terminal ⏳, delivered to Telegram/push.
4. **Set price/liquidity alerts**: DexScreener or your terminal for price; for liquidity you may need a script (below), as many UIs alert on price only ⏳.
5. **For important positions, run a small script** polling liquidity, top holders and authorities every 15–60 seconds, or use a webhook service (e.g. Helius webhooks on Solana ⏳) for event-driven alerts on specific accounts.
6. **Tier your alerts:** 🔴 Critical (act now), 🟠 Warning (re-score now), 🔵 Info (review later). Route Critical to a loud phone notification, the rest to a quiet channel.
7. **Pre-define the action for each alert** in your exit protocol (→ 17.28) *before* any alert fires.
8. **Test the alert path** with a harmless trigger (e.g. a threshold you know will fire) so you know notifications actually arrive.
9. **Tear down** monitors when the position closes, to prevent alert fatigue and stale noise.

**Suggested alert thresholds** (starting points ⏳; tune to the token's size and volatility)

| Signal | 🟠 Warning | 🔴 Critical |
|---|---|---|
| Pool liquidity (USD or quote-asset side) | −20% in 10 min not explained by price | −35% in 10 min, or any LP-removal tx |
| Dev / dev-linked wallets | Any sell or transfer out | Sells > 25% of their remaining bag |
| Bundle/insider cluster | Combined sells > 2% of supply in 30 min | > 5% of supply in 30 min |
| Top-holder consolidation | 3+ top wallets transfer to one new wallet | Consolidated wallet starts selling |
| Authorities / owner / tax (EVM) | Any ownership transfer | Tax, limits or blacklist changed; proxy upgraded |
| KOL/caller wallet | Partial sell | Full exit |
| Socials | X handle renamed, website slow | X deleted, TG locked/deleted, site down |
| Price | −30% from local high on rising sell count | −50% in < 5 min |

**Illustrative Python sketch (read-only, Solana)** — endpoints, fields and rate limits may change ⏳; public RPC is heavily rate-limited, so use your own provider key via an environment variable for anything serious.

```python
# Read-only position monitor sketch. No private keys. Endpoints/fields may change ⏳
import os, time, requests

RPC = os.environ.get("SOLANA_RPC", "https://api.mainnet-beta.solana.com")  # public = rate-limited
MINT = "PASTE_MINT"                      # token you hold
WATCH = {"dev": "PASTE_DEV_WALLET"}      # add cluster/KOL wallets here
POLL_S = 30

def rpc(method, params):
    r = requests.post(RPC, json={"jsonrpc": "2.0", "id": 1, "method": method, "params": params}, timeout=10)
    r.raise_for_status()
    return r.json()["result"]

def liquidity_usd():
    pairs = requests.get(f"https://api.dexscreener.com/latest/dex/tokens/{MINT}", timeout=10).json().get("pairs") or []
    return max(((p.get("liquidity") or {}).get("usd", 0) for p in pairs), default=0)

def authorities():
    info = rpc("getAccountInfo", [MINT, {"encoding": "jsonParsed"}])["value"]["data"]["parsed"]["info"]
    return info.get("mintAuthority"), info.get("freezeAuthority")

def wallet_balance(owner):
    res = rpc("getTokenAccountsByOwner", [owner, {"mint": MINT}, {"encoding": "jsonParsed"}])["value"]
    return sum(float(a["account"]["data"]["parsed"]["info"]["tokenAmount"]["uiAmount"] or 0) for a in res)

def alert(level, msg):            # swap for the Telegram alert() from 10.11
    print(f"[{level}] {time.strftime('%H:%M:%S')} {msg}")

base_liq = liquidity_usd()
base_auth = authorities()
start_bal = {k: wallet_balance(v) for k, v in WATCH.items()}   # cumulative baseline (catches slow drips)
last_bal = dict(start_bal)                                     # per-poll baseline (catches any movement)

while True:
    try:
        liq = liquidity_usd()
        if base_liq and liq < base_liq * 0.65:
            alert("CRITICAL", f"liquidity {liq:,.0f} vs {base_liq:,.0f} (-35%+)")
        elif base_liq and liq < base_liq * 0.80:
            alert("WARN", f"liquidity down 20%+: {liq:,.0f}")
        if authorities() != base_auth:
            alert("CRITICAL", "mint/freeze authority changed")
        for name, addr in WATCH.items():
            bal = wallet_balance(addr)
            if bal < start_bal[name] * 0.75:
                alert("CRITICAL", f"{name} down 25%+ since entry ({bal:,.0f})")
            elif bal < last_bal[name]:
                alert("WARN", f"{name} moved tokens ({bal:,.0f})")
            last_bal[name] = bal                # only new movements re-trigger WARN
    except Exception as e:                      # network errors, 429s, schema changes
        alert("INFO", f"monitor error: {e}")
    time.sleep(POLL_S)
```

- **What the sketch deliberately leaves out:** auto-selling. A script that holds a private key and sells on its own is a much bigger security and bug risk (→ 10.11); for most people, alert-then-manual-sell is the right trade-off.
- **Known blind spots of this sketch:** a dev who moves tokens to a *new* wallet before selling shows only as a "WARN" transfer, not a sell; follow the destination wallet manually or add it to `WATCH`.
- **Liquidity in USD moves with price**, so a falling price alone lowers "liquidity USD". Better: track the *quote-asset* side (SOL/WETH in the pool) from the pool's vault accounts, which only drops when quote asset actually leaves.

**Why it's good**
- Converts "I'll keep an eye on it" (which fails the moment you sleep or get distracted) into a system that watches every second.
- Catches the **most common modern rug shapes**, which are staged and take minutes to hours, not one block.
- Makes your exit protocol executable: an alert with a pre-decided action removes the hesitation that costs most of the remaining value.
- Logs create a timeline you can reuse in post-mortems (→ 17.29).

**Why it's bad / risks / limitations**
- **You cannot out-run a single-transaction LP pull or a huge market sell.** On Solana, slots are roughly 400ms ⏳; by the time an alert reaches your phone, the damage from one big transaction is done. Monitoring reduces losses from *slow* rugs, not instant ones.
- **Alert fatigue** is real: too many Info/Warning pings and you start ignoring Critical ones. Prune ruthlessly.
- **Third-party tools fail exactly when you need them**: rate limits (HTTP 429), outages during market-wide volatility, delayed indexing.
- **Labels are imperfect:** a "dev sold" alert may be a harmless transfer to a fee wallet, and a real insider may be unlabelled.
- **Security:** scripts and bots downloaded from Telegram/GitHub are a classic key-stealing vector (→ 9.11, 10.11). Read-only monitoring needs no private key; never give it one.
- **Data poisoning:** token names/metadata are attacker-controlled text; don't let a script click or open links from them.

**Expert notes**
- **Latency ladder** (fastest to slowest, roughly): streaming gRPC/Geyser feeds < websocket subscriptions (`accountSubscribe`, `logsSubscribe`) < provider webhooks < API polling ⏳. For *slow-rug* monitoring, 15–30s polling is usually adequate; for insider-cluster sells on a hot token, websockets on the specific token accounts are worth the effort.
- **Watch token accounts, not just wallets.** On Solana, balances live in token accounts owned by wallets; subscribing directly to the relevant token accounts (dev, top holders, pool vaults) is the most precise trigger.
- **Watch the funder too.** Insiders often re-fund fresh wallets from the same source before a coordinated exit; activity at the original funder can be an early warning.
- **EVM mempool watching**: historically, some defensive bots watched the public mempool for `removeLiquidity` or owner calls and tried to sell first. Many rugs now go through private transaction routes, so don't rely on it ⏳.
- **Correlate alerts:** one dev transfer is noise; dev transfer + top-holder consolidation + falling quote-side liquidity within 15 minutes is a coordinated exit. Build rules that fire on combinations.
- **Re-baseline smartly:** after an alert fires, reset the baseline to avoid repeat pings, but keep a session log of cumulative change so slow drips (5% every hour) still accumulate into a Critical.
- **Off-chain monitors are cheap and underused:** a simple check that the X handle still resolves, the Telegram is still public and the website returns 200 often catches abandonment early.
- **Sleep policy:** if you cannot monitor (sleeping, travelling, working), either reduce to a size you'd accept losing entirely overnight or set alerts loud enough to wake you. "I'll check in the morning" is how slow rugs finish.
- **Monitor the exit route as well as the token:** check that your terminal/aggregator still routes sells, and keep enough native token (SOL/ETH) for priority fees at all times (→ 5.9).

**Worked example (hypothetical)**
- You hold $1,000 of **$BLIP** (hypothetical) at $2M mcap; the pool holds ~1,500 SOL on the quote side. Your watchlist: dev, a 7-wallet bundle cluster (8% of supply), two KOL wallets.
- 21:02 — 🟠 three cluster wallets transfer tokens to one fresh wallet (consolidation). You re-score: F10 moves 1 → 3, total rises from 30 to 36 (🟠). Protocol says: cut to half.
- 21:06 — you sell 50%, filling at −4% vs your entry.
- 21:19 — 🔴 the consolidated wallet sells 4% of supply in three transactions; quote-side liquidity drops ~22% and price −38%.
- 21:20 — protocol says exit all; you sell the rest, filling at −41% vs your entry.
- Outcome: blended loss on the position about −23% instead of the roughly −85% the token reached by 23:00. Monitoring did not prevent a loss; it **capped** it.

**Related**
→ 6.14 Wallet-tracking tools · → 10.10 APIs for data · → 10.11 Building alerts & bots · → 10.12 RPC infrastructure · → 17.20 Slow rugs · → 17.24 Pre-rug order-flow patterns · → 17.28 Exit protocols · → 18.26 Discovery pipelines

---

## 17.28 — Exit protocols when rug signals appear mid-trade

**Level:** 🔴 Expert

**What it is**
- An **exit protocol** is a pre-written mapping from *rug signal* → *action* → *execution settings*, decided before you enter, so that when a signal appears you execute rather than deliberate.
- It complements your normal exit plan (take-profit ladder, stop, time stop → 16.4). The normal plan handles *price*; the rug protocol handles *changes in who can hurt you*.
- It is organised by **severity tiers**: Tier 1 (fatal: exit everything now), Tier 2 (serious: cut most now, re-score), Tier 3 (deteriorating: trim and tighten).
- It includes **execution mechanics** for selling in a collapsing market: slippage, priority fees, MEV protection, routing, and what to do when sells fail.

**What it's used for**
- Removing the two deadliest hesitations in a rug: **"maybe it'll bounce"** (hope) and **"I'll sell after this candle"** (anchoring to a higher price).
- Getting **maximum remaining value** out while some liquidity still exists, since in staged exits every minute of delay costs a slice of what's left.
- Avoiding **panic mistakes**: selling into a sandwich with 50% slippage on a false alarm, or signing a "fix your tokens" transaction from a drainer site.
- Keeping exits **consistent** so post-mortems (→ 17.29) can tell whether the protocol or its execution failed.

**How to use it**

**Tier table** (adapt; starting point only)

| Tier | Example signals | Action | Execution |
|---|---|---|---|
| 🔴 1 — Fatal | LP removal started; mint/freeze/owner privilege used; tax or blacklist changed; dev or insider cluster selling > 25% of their bag; a test sell fails | **Sell 100% now** | Max-speed settings: high priority fee, wide slippage, single transaction if impact allows |
| 🟠 2 — Serious | Dev/insider partial sells; top holders consolidating; KOL wallets fully exiting; socials deleted/locked; re-score jumps a band | **Sell 50–100%**, then re-score the rest within 10 minutes | Normal-to-fast settings; split if price impact > 3–5% |
| 🔵 3 — Deteriorating | Volume decaying, holder count falling, slow liquidity erosion, community going quiet, narrative cooling | **Trim 25–50%** and tighten the stop / time stop | Normal settings; sell into green candles if possible |

1. **Before entry**, write the tier table for this specific position (which wallets count as "insider", what % moves trigger what) in your exit plan (→ 16.4).
2. **Pre-arm your sell**: in your terminal or bot, configure a "sell 100%" preset with your Tier 1 slippage and priority-fee settings, so the panic action is one click.
3. **Keep gas money**: always hold enough SOL/ETH in the trading wallet for several high-priority sells; a rug while you have 0.001 SOL is a trapped position.
4. **When an alert fires, classify first** (10 seconds): which tier is it? Don't open the chart first; charts trigger hope and anchoring.
5. **Execute the tier action immediately.** For Tier 1 do not wait for confirmation from Telegram, the dev or anyone else; "dev says it's a fee wallet" is what every rugging dev says.
6. **If the sell fails**: check the error, re-send with higher priority fee, then try an alternative route (aggregator vs direct pool vs a different terminal) (→ 5.14).
7. **If the sell still fails, suspect a honeypot/freeze**: check whether *anyone* is selling successfully on the explorer. If nobody can sell, stop spending fees; document and move on.
8. **After exiting**, re-check the remaining risk to your wallet: on EVM, revoke the token's and router's approvals you no longer need (Revoke.cash) (→ 2.9); on Solana, close empty token accounts if you want the rent back ⏳.
9. **Log the exit** (time, signal, tier, fills, slippage) and schedule a post-mortem (→ 17.29).
10. **No re-entry for 24h** after a Tier 1 or Tier 2 exit unless a full fresh checklist and score is run — and never as a "revenge" trade (→ 14.5).

**Execution settings for Tier 1 sells** ⏳ (platform specifics change; principles don't)
- **Slippage:** wide enough to fill in a fast-falling market (often 20–50% for micro-caps). The real loss from an unfilled sell in a rug is usually larger than the loss from wide slippage.
- **Priority fee/tip:** raise it so the transaction lands in the next few blocks; in a rug, thousands of holders compete for the same exit.
- **MEV protection:** on Solana, terminals offer MEV-protected/"anti-sandwich" sends (often via Jito bundles ⏳); on EVM, private RPCs (e.g. Flashbots Protect ⏳). Wide slippage without protection invites sandwiching (→ 5.10).
- **One transaction vs split:** in a Tier 1 event, speed beats price; one sell, unless your size is so large relative to the pool that impact alone would exceed ~10–15%, in which case send 2–3 chunks back-to-back, not minutes apart.
- **Route choice:** aggregators (e.g. Jupiter) can split across pools; if the main pool is being drained, other pools may briefly hold better prices.

**Why it's good**
- Decisions made calmly before entry are better than decisions made during a −40% candle with your heart racing.
- Staged rugs reward the fastest exiters: earlier holders get out at higher prices because they sell before most others react.
- A clear tier system prevents both errors: panicking on Tier 3 noise and freezing on Tier 1 danger.
- Pre-armed settings cut execution time from a minute of fiddling to seconds.

**Why it's bad / risks / limitations**
- **False alarms cost money:** dev wallets sometimes move tokens for legitimate reasons (e.g. to a multisig), and you'll occasionally sell a token that later runs. Accept this as the insurance premium.
- **Wide slippage + no MEV protection = sandwich bait**, turning a −30% exit into −50%.
- **Thin liquidity makes "exit" relative:** if the pool has $8k of quote asset and you hold $5k of tokens, there is no good exit, only a less bad one. That's a sizing problem (→ 17.30), not an exit problem.
- **Protocols can be over-fitted:** a tier table tuned to one launchpad's dynamics may misfire elsewhere.
- **Recovery-scam risk:** after a rug, "support" DMs and "token migration/unlock" sites appear; they're drainers (→ 9.12, 2.10). An exit protocol must include "sign nothing new".

**Expert notes**
- **Pre-mortem at entry:** ask "if this rugs, which signal will I most likely see first?" and make that your Tier 1 trigger. For a bundle-heavy token it's cluster sells; for a manual EVM deploy it's owner calls; for a celebrity token it's team-wallet transfers to exchanges.
- **Price-based stops are weak rug protection.** In thin pools, stops fill far below trigger or not at all (→ 8.7). Signal-based exits fire *before* the price move fully lands.
- **The first −20% is the cheapest exit.** In staged exits, the first insider tranche usually costs 15–30%, the second 30–50%, the last takes it to near zero; waiting for "confirmation" typically means selling after the second tranche.
- **Distinguish "seller exhaustion" from "insider exit".** A sharp dump followed by many *different* small wallets buying is often organic; a dump followed by quiet, then another dump from linked wallets is staged.
- **Partial exits are a hedge against your own uncertainty.** If you can't classify a signal within a minute, default to selling 50% — you're never fully wrong.
- **Don't negotiate with the chart after exiting.** If it bounces 30% after your Tier 1 exit, that's often a dead-cat bounce feeding exit liquidity to remaining insiders.
- **Check your own sell transaction landed**: terminals sometimes show "sold" optimistically; confirm on the explorer before assuming you're out.
- **EVM specifics:** if a tax was raised to near 100%, selling is effectively impossible; spending gas on repeated attempts just adds loss. If a blacklist was added, your sells will revert; check the revert reason.
- **Solana specifics:** if freeze authority was used on your token account, the tokens cannot move at all; if a permanent delegate exists, tokens can be moved out of your account (→ 17.19). Both mean "position lost"; switch to documentation and reporting.
- **UK note:** losses realised by actually selling (even for dust) are disposals for CGT; tokens that become worthless may support a negligible value claim — keep records either way (→ 12.2).

**Worked example (hypothetical)**
- You hold $600 of **$ZONK** (hypothetical) on Base, bought at $800k mcap. Pre-written Tier 1 trigger: any owner call to fee or limit functions; Tier 2: deployer-linked wallets selling > 1% of supply.
- 15:40 — 🟠 alert: two deployer-linked wallets sell 1.4% of supply. Protocol: sell 60%. You sell $330 worth (60% of a position now worth ~$550) at 12% slippage with a private RPC; fill −3% vs quote.
- 15:52 — 🔴 alert: owner calls a function that raises sell tax from 3% to 25%. Protocol: exit all immediately. Your sell of the remaining ~$180 nets ~$125 after the new tax and impact.
- 16:05 — the owner raises tax to 99%; remaining holders are trapped.
- Result: about $445 recovered from $600 (−26%) vs near −100% for holders who waited. Post-exit: approval for the router revoked on Revoke.cash, journal updated, the deployer added to your blacklist.

**Related**
→ 5.10 MEV & sandwich attacks · → 5.13 How to sell properly · → 5.14 Failed transactions · → 8.7 Stop losses · → 16.4 Exit plan template · → 16.8 "I've been scammed" checklist · → 17.20 Slow rugs · → 17.27 Monitoring · → 17.29 Post-mortems

---

## 17.29 — Forensic post-mortems: learning from every rug

**Level:** 🔴 Expert

**What it is**
- A **forensic post-mortem** is a structured reconstruction of what happened in a rug (or near miss), using on-chain evidence, to answer three questions: *what happened, was it detectable before I entered, and what do I change?*
- It covers **rugs you were caught in**, **rugs you avoided** (to confirm which checks worked) and **tokens you rejected that ran anyway** (to measure your false-positive cost).
- Its output is concrete: an updated scorecard (→ 17.26), new blacklist entries (deployers, funders, KOLs, call groups), and changes to monitoring/exit rules.
- It is *not* an attempt to recover funds or name-and-shame individuals; reporting is a separate, careful step.

**What it's used for**
- Closing the **learning loop**: without post-mortems, you repeat the same mistake under different tickers.
- Building a **private intelligence base** of bad actors: deployers, funding wallets, CEX deposit addresses used repeatedly, KOL wallets that consistently dump on followers.
- **Calibrating your model**: which factor scores were high on tokens that rugged and low on tokens that survived?
- Producing **evidence** for reports to authorities, platforms or address-reporting databases when appropriate.
- Distinguishing **bad luck from bad process**: a token that rugged despite a 15 score with all checks done is a different lesson from one where you skipped the cluster check.

**How to use it**
1. **Freeze the evidence quickly** (within hours): token CA, pool address, deployer, your transaction hashes, screenshots of socials/website before they vanish, the relevant terminal views, and the chat/post where you found it.
2. **Build the timeline** from the explorer: deploy → liquidity add / bonding curve → first buys (bundles, snipers) → promotion → peak → insider sells → liquidity collapse → socials deleted. Use UTC timestamps.
3. **Classify the rug type** (→ 17.1): hard (LP pull, mint, freeze, honeypot/tax switch), soft (insider dump into liquidity), slow (staged dev/team selling), or "not a rug" (organic death; → 7.13).
4. **Map the wallets**: deployer, funders (trace 2–4 hops back), bundle wallets, consolidation wallets, final destination (CEX deposit addresses, bridges). Tools: Solscan/Etherscan/Basescan, Bubblemaps, Arkham, GMGN dev history, Dune queries ⏳.
5. **Quantify**: how much supply did insiders hold at your entry? How much quote asset did they extract? How long from first insider sell to collapse?
6. **Re-run your scorecard as of your entry time** using only information available then. What would each factor have scored? Did you score it correctly at the time?
7. **Assign the failure category**:
   - **(a) Skipped check** — the signal was visible and you didn't look.
   - **(b) Misread check** — you looked but scored it wrong.
   - **(c) Model gap** — your scorecard has no factor for it.
   - **(d) Execution failure** — signals fired but you exited late or badly.
   - **(e) Undetectable / bad luck** — no available signal at entry; risk was priced by sizing.
8. **Write one change** per category hit: a new gate, a re-weighted factor, a new alert, a tighter tier rule, or "nothing — sizing worked as designed".
9. **Update your blacklists** (deployer, funders, CEX deposit addresses reused across launches, KOL/caller wallets, Telegram groups).
10. **Report where useful**: address-reporting databases such as Chainabuse; for UK fraud losses, Action Fraud (⏳ being replaced by Report Fraud — use whichever is live) (→ 16.8). Keep your tax records for CGT/negligible value claims (→ 12.2).
11. **Review monthly**: aggregate post-mortems; if category (a) dominates, your problem is discipline, not knowledge.

**Post-mortem template**

```
TOKEN / CA / CHAIN:                  POOL:                DEPLOYER:
MY ENTRY: time ____ mcap ____ size ____ score ____ (band ____)
MY EXIT:  time ____ mcap ____ result ____ (tier triggered: __ / none)
RUG TYPE: hard / soft / slow / not-a-rug        EXTRACTED (est.): ____ SOL/ETH
TIMELINE (UTC):  deploy → first buys → promo → peak → first insider sell → collapse → socials gone
INSIDER SUPPLY AT MY ENTRY: ____%   (bundles __ / snipers __ / dev __ / clusters __)
FUNDING TRACE: deployer ← ____ ← ____ (CEX? bridge? prior launches?)
SCORECARD RE-RUN AT ENTRY TIME: F1__ F2__ F3__ F4__ F5__ F6__ F7__ F8__ F9__ F10__ F11__ = ____
FAILURE CATEGORY: a / b / c / d / e
ONE CHANGE I'M MAKING:
BLACKLIST ADDITIONS:
REPORTED TO: ____ (ref ____)          TAX NOTE: ____
```

**Why it's good**
- Every rug becomes paid-for education rather than pure loss.
- Your blacklist compounds: serial ruggers reuse funders, deployer patterns and promotion networks, so each post-mortem makes the next rug by the same group easier to spot.
- It separates emotion from analysis: writing "category (a): skipped funding trace because I was rushing" is more useful than "crypto is rigged".
- It gives you labelled data to calibrate your scoring model (→ 17.26) and sizing (→ 17.30).

**Why it's bad / risks / limitations**
- **Time cost:** a thorough post-mortem takes 30–90 minutes. Do full ones for significant losses and near misses; do a 5-minute short form for small ones.
- **Hindsight bias:** after a rug, every signal looks obvious. Strictly limit yourself to what was visible *at your entry time*.
- **Attribution errors:** shared funders (e.g. a CEX hot wallet or a popular bot's fee wallet) link unrelated people; don't conclude "same scammer" from one shared hop.
- **Doxxing and defamation risk:** publicly naming a person based on your own wallet analysis can be wrong and can have legal consequences. Report evidence to platforms/authorities; leave public attribution to established investigators.
- **Recovery-scam magnet:** posting "I got rugged" publicly invites "fund recovery" scammers (→ 9.12).

**Expert notes**
- **The biggest value is in near misses and false positives**, not just losses: if you skip ten tokens that later did 5x and none of them rugged, your model may be too strict for your goals; if your skips mostly rugged, it's working.
- **Look for operational fingerprints**: deployers often reuse token-name styles, metadata hosting, website templates, launch times of day, initial buy sizes or priority-fee settings. These persist even when wallets are fresh.
- **Trace the money out, not only in**: the final hop (a specific CEX deposit address, a bridge) often links many launches. Reused deposit addresses are among the strongest cluster evidence because they belong to one exchange account.
- **Measure "time from first insider sell to −80%"** across your post-mortems. If it's typically 20 minutes on your chain/launchpad, your monitoring must alert within a few minutes to be useful.
- **Check what the checkers said at the time.** If RugCheck/GoPlus/terminal flags were clean on a token that rugged, note which evasion was used; that's a model-gap (c) and a 17.31 trend.
- **Use Dune or your own logged data** for aggregate questions (e.g. how often do tokens from deployers with 5+ prior launches die within 48h?) ⏳ — queries and tables change, so treat community dashboards as leads, not truth.
- **Learn from public investigations** by credible on-chain sleuths and analytics firms; compare their method with yours. Notable public cases include LIBRA (→ 13.11) and the Squid Game honeypot (→ 13.12).
- **Keep evidence immutable**: save transaction hashes and explorer links, not just screenshots; screenshots can be disputed, hashes can't.
- **Do the post-mortem within 48 hours** while memory of your reasoning is fresh; your journal entry at entry time (→ 16.5) is what keeps you honest.

**Worked example (hypothetical)**
- **$MOONPUP** (hypothetical), Solana launchpad token. You bought $300 at $450k mcap; it fell to $20k over 3 hours. You exited at Tier 2, recovering $105 (−65%).
- **Timeline (UTC):** 13:00 deploy; 13:00 same-slot buys by 14 wallets (bundle); 13:20 graduation; 13:45 three KOL posts within 4 minutes; 14:10 peak $1.1M; 14:12 first sells by 5 bundle wallets; 14:40 consolidation of 9 more into two wallets; 15:05–15:50 staged sells; 16:00 X account renamed.
- **Insider supply at your entry (13:50):** bundles 13% (terminal showed 6% because 7 wallets had already transferred to fresh addresses), dev 0%, snipers 3%.
- **Funding trace:** all 14 bundle wallets funded within 10 minutes before launch from two wallets that were themselves funded by one CEX withdrawal address used in two previous launches you can find with the same pattern.
- **Scorecard re-run at entry:** you scored F4 = 2 (from the terminal's 6%) and F6 = 1; correctly scored with transfers followed, F4 = 3 and F6 = 3 → two 3s → Extreme → no trade.
- **Failure category:** (b) misread check — trusted the terminal's bundle % without following outgoing transfers; plus (d) — exited at the second tranche rather than the first.
- **Changes:** (1) new rule: for F4, follow outgoing transfers from flagged wallets before scoring; (2) Tier 1 trigger now includes "bundle wallets transferring to fresh wallets after a KOL wave".
- **Blacklist:** the two funding wallets and the CEX deposit pattern; the three KOL accounts noted as "posted simultaneously; wallets sold into the post".

**Related**
→ 8.16 Trade journaling & review · → 13.17 Lessons across case studies · → 16.5 Trade journal template · → 16.8 "I've been scammed" checklist · → 17.12 Dev wallet forensics · → 17.13 Cluster analysis · → 17.26 Scoring model · → 18.30 Journaling & backtesting

---

## 17.30 — Probabilistic thinking: no coin is "safe" — sizing for rug risk

**Level:** 🔴 Expert

**What it is**
- **Probabilistic thinking** means treating every token as carrying a *probability* of rugging (or soft-rugging, or simply dying), never a yes/no "safe/unsafe" label.
- Your checks don't make a token safe; they **shift the probability**. Passing every gate might move a token from "very likely to fail" to "likely to fail", which is still not safe.
- **Sizing for rug risk** means choosing a position size such that if the rug happens (loss ≈ 100%), the damage fits inside your risk budget, and such that a *string* of rugs can't ruin you.
- It connects your scorecard (→ 17.26) to your bankroll rules (→ 8.2, 14.9): score → estimated rug probability → size multiplier.

**What it's used for**
- Replacing "is it a rug?" (unanswerable) with "what's my maximum loss, and is the potential payoff worth that risk?" (answerable).
- Preventing the most common expert-level blow-up: correct analysis, oversized position, one undetectable rug wipes out a month of gains.
- Handling **correlated risk**: several positions from the same deployer network, launchpad meta or KOL wave can rug together.
- Comparing trades: a 20% rug-probability token with 5x potential vs a 5% rug-probability token with 1.5x potential.

**How to use it**
1. **Start from the base rate.** Most new meme tokens fail; on launchpads, only a small minority even graduate, and many that do are later dumped on (→ 18.1) ⏳. Your prior for a random new token should be "probably fails", before any checks.
2. **Adjust with evidence.** Gates and scorecard factors move the estimate up or down. Odds form helps: *posterior odds = prior odds × likelihood ratio* of each signal (see expert notes on independence).
3. **Translate score bands into rough probabilities** from your own journal over time. Until you have data, use a conservative placeholder such as 🟢 ~10–20%, 🟡 ~20–35%, 🟠 ~35–50% chance of a rug/soft-rug within your holding period — these are *illustrative placeholders*, not measured statistics.
4. **Set loss-given-rug to 100%** for sizing purposes. Partial recovery via a good exit (→ 17.28) is a bonus, not a planning assumption.
5. **Size = risk budget ÷ loss-given-rug × band multiplier.** With a 2% per-trade risk budget and 100% loss-given-rug, the base position is 2% of bankroll; a 🟠 token at 0.25× is 0.5%.
6. **Cap portfolio "rug heat"**: sum of (position size × estimated rug probability) across open positions, e.g. ≤ 3–5% of bankroll. Treat positions sharing a deployer network, funder, KOL wave or launchpad cohort as **one** combined position.
7. **Check expected value before entry** (worked example below): if EV is marginal after fees and realistic rug probability, skip.
8. **Re-estimate mid-trade**: when a monitoring alert moves the score up a band, the position's *current* size should be cut to what you'd size it at *now* (→ 17.27, 17.28).
9. **Track realised outcomes** by band to replace the placeholders with your own numbers (→ 17.29).

**Why it's good**
- Makes rugs **survivable by design**: if each one costs ≤ 2% of bankroll, even a bad week of five rugs is −10%, not game over.
- Removes the emotional trap of "I checked everything, so it's safe" — a belief that causes oversizing.
- Gives you a rational reason to trade higher-risk tokens *small* instead of either avoiding them entirely or going all-in.
- Reveals when a trade has negative expected value even though it "feels" promising.

**Why it's bad / risks / limitations**
- **The probabilities are estimates, often poor ones.** Rug rates vary by chain, launchpad, market phase and month; numbers from one period don't transfer cleanly ⏳.
- **Small sizes can feel pointless**, tempting you to "just this once" size up on a token you're excited about, which is exactly the token where your judgement is weakest (→ 14.2).
- **Fat tails cut both ways:** sizing small for rug risk also means small winners; that's the cost of survival, and why power-law outcomes (→ 18.27) matter.
- **Execution costs are part of the maths:** priority fees, platform/terminal fees and slippage can take several % round-trip on small micro-cap trades ⏳; at tiny sizes, fees dominate.
- **Correlation is easy to underestimate:** in a market-wide meme sell-off, "independent" positions fall together.

**Expert notes**
- **Probability of at least one rug compounds fast.** With a 1-in-3 rug chance per token, the probability of at least one rug in 10 trades is 1 − (2/3)¹⁰ ≈ 98%; even at 20% per token it's 1 − 0.8¹⁰ ≈ 89%. Plan for rugs as a certainty over a series, not a possibility.
- **Naive Bayes overcounts.** Many red flags are correlated (bundles, clusters and a serial dev often describe the same insider group). Multiplying their likelihood ratios as if independent overstates your confidence; dampen combined evidence or treat correlated flags as one.
- **Kelly-style sizing is dangerous here.** The Kelly criterion needs accurate probabilities and payoffs, which you don't have; misestimated Kelly oversizes. If used at all, a small fraction (e.g. ¼ Kelly or less) of a conservative estimate is the professional norm.
- **Variance drag:** losing 50% requires +100% to recover. Avoiding large drawdowns matters more than finding the next winner (→ 8.15).
- **"Safe" tokens are where sizing errors hurt most.** Traders accept 0.5% on obvious gambles but put 20% on a "clean" token. Cap every single meme position (e.g. ≤ 5–10% of the meme bankroll) regardless of score.
- **Time is a risk factor.** Rug probability accumulates with holding period; a token with a moderate daily rug hazard becomes very likely to have rugged after weeks. Long holds need lower rug-risk scores, not just conviction.
- **Separate rug risk from "fade" risk.** Even a perfectly honest token usually fades (→ 7.13). EV models need both: P(rug), P(fade), P(modest win), P(big win).
- **Use loss-given-rug < 100% only with evidence.** If your post-mortems show you typically recover 30% through monitoring and protocol exits, you *may* size slightly up, but only for slow-rug-prone setups, never for hard-rug-capable contracts.
- **Pre-commit the bankroll consequence.** Write: "a rug on this costs me £X = Y% of bankroll; I'm fine with that." If you can't write that sentence comfortably, the position is too big.
- **UK framing:** money you can lose entirely without consequence is the only appropriate bankroll (→ 14.9); the FCA warns that people investing in cryptoassets should be prepared to lose all their money ⏳.

**Worked example (illustrative probabilities, not measured data)**
- Bankroll £2,000; per-trade risk budget 2% = £40. A token scores 33 (🟡 Moderate) → 0.5× → position £20.
- Your outcome estimates for this kind of token (placeholders): rug/soft-rug 30% (−100%), fade 40% (−60%), modest win 25% (+100%), big win 5% (+900%, i.e. 10x).
- EV per £1 = 0.30×(−1) + 0.40×(−0.6) + 0.25×(+1) + 0.05×(+9) = −0.30 − 0.24 + 0.25 + 0.45 = **+0.16** before costs.
- With ~4% round-trip costs (fees + slippage on a small trade ⏳), EV ≈ +0.12: marginally positive, and **entirely dependent on actually capturing the 10x** — if you typically sell big winners at 3x, the big-win term drops to 0.05×2 = 0.10 and EV turns negative (≈ −0.19 − costs).
- If the rug probability is really 45% (taken from the modest-win bucket, which drops to 10%), EV = −0.45 − 0.24 + 0.10 + 0.45 = −0.14 → skip.
- Lesson: small changes in rug probability or in your exit discipline flip the sign of EV. That's why sizing must assume your estimates are wrong.

**Related**
→ 1.12 Realistic expectations · → 8.2 Position sizing · → 8.3 Risk management rules · → 8.15 Expected value & win-rate maths · → 14.9 Bankroll management · → 17.26 Scoring model · → 18.27 Sizing a gem portfolio

---

## 17.31 — Evolving scam tactics & staying current ⏳

**Level:** 🔴 Expert

**What it is**
- Scam tactics **co-evolve with defences**: each time a check becomes standard (honeypot scanners, LP-lock checks, bundle flags, Bubblemaps), scammers shift to methods those checks don't see.
- The *goal* of a rug never changes (get buyers' money into insider hands); the *mechanism* migrates from contract tricks → liquidity tricks → supply-distribution tricks → social/promotion tricks → hybrid tricks.
- "Staying current" is a **deliberate routine**: tracking new patterns, testing whether your scorecard still catches them, and updating gates, factors and alerts.
- Everything in this topic is time-sensitive ⏳; treat specific tactics as examples of *categories*, which are more durable.

**What it's used for**
- Preventing **model decay**: a scorecard that caught most rugs last year can quietly stop working as tactics change.
- Recognising **checker-gaming**: tokens engineered to look clean on popular tools.
- Knowing **where the current risk concentrates** (which chains, launchpads, promotion channels) so you can tighten rules there ⏳.
- Avoiding **new wallet-level threats** that ride on meme trading (fake terminals, malicious bots, drainers).

**How to use it**
1. **Learn the evolutionary arc** (below) so new tactics slot into a known category.
2. **Follow a few high-signal sources**: credible on-chain investigators who publish evidence, analytics/security firms' reports (e.g. Chainalysis's annual crypto-crime research, SlowMist, Scam Sniffer on drainers ⏳), the blogs/changelogs of the tools you rely on (RugCheck, Bubblemaps, GoPlus, your terminal) ⏳, and your launchpad's announcements.
3. **Read with scepticism**: X threads alleging rugs are often partisan or wrong; prefer write-ups that publish transaction hashes and methods you can verify yourself.
4. **Monthly "red-team" review**: for each recent post-mortem (→ 17.29) and each notable public rug, ask "would my current gates and scorecard have caught this at entry?" If not, add or adjust one rule.
5. **Track tool changes**: when a checker changes how it labels insiders, bundles or LP, your thresholds may need re-calibration ⏳.
6. **Watch platform changes**: new launchpads, new token standards/extensions, new AMM/liquidity designs and fee models each open new rug surfaces ⏳.
7. **Retire stale rules** too: a gate that never fires and protects against a dead tactic adds time without value; move it to a lower-priority check rather than deleting it.

**The evolutionary arc (categories, with examples)**
- **Contract-level traps (classic):** honeypots, hidden mint, changeable taxes, blacklists. Countered by scanners like Honeypot.is, Token Sniffer, GoPlus → now more common on manual EVM deploys than on standardised launchpads.
- **Liquidity-level traps:** unlocked LP pulls, short locks, fake lockers. Countered by LP burn/lock checks and launchpads that handle liquidity → evolved into one-sided or concentrated-liquidity extraction (LIBRA, → 13.11) and lock-expiry tricks (→ 17.25).
- **Supply-distribution traps:** bundled launches and snipers holding hidden supply. Countered by bundle/sniper flags and Bubblemaps → evolved into **distribution across many fresh wallets** funded via different CEX withdrawals, multiple hops or bridges, so no wallet looks large and clusters don't link directly.
- **Optics-gaming:** inflating holder counts with dust transfers, volume bots creating "unique makers", aged/purchased wallets to fake organic history, paid trending/boosts to look popular (→ 17.14).
- **Social & promotion traps:** coordinated KOL waves, paid call groups, fake CTOs, renamed aged X accounts, impersonation of celebrities/brands, AI-generated personas and media (→ 17.15, 17.21, 17.22) ⏳.
- **Token-standard traps:** Solana Token-2022 extensions (permanent delegate, transfer hooks, transfer fees) re-introducing control on "renounced" tokens (→ 17.19).
- **Ecosystem attacks on traders:** fake trading terminals/bots and browser extensions, malicious "sniper bot" repos, drainer links in "claim/migrate your tokens" posts after a rug, address-poisoning with lookalike CAs (→ 2.10, 2.12, 9.11).

**Why it's good**
- Keeps your edge from decaying; most traders run last year's checklist against this year's scams.
- Shifts you from memorising tactics to recognising **categories**, which survive mechanism changes.
- Makes you sceptical of any single tool, which is the right posture when tools are actively gamed.
- Red-team reviews often reveal cheap new checks (e.g. "follow outgoing transfers from flagged wallets") with large protective value.

**Why it's bad / risks / limitations**
- **Information overload:** following too many sources becomes doom-scrolling; a few verified sources and a monthly review beat constant feeds.
- **Recency bias:** the latest scam story can make you over-weight one tactic and under-weight older, still-common ones (plain insider dumps remain the bread and butter).
- **Misinformation:** "rug alerts" are sometimes FUD from competitors or shorts; verify on-chain before acting on them.
- **Your knowledge always lags:** new tactics are by definition invisible until someone documents them, so sizing (→ 17.30) is your defence against the unknown.

**Expert notes**
- **Goodhart's law is the engine of scam evolution:** any public threshold (top-10 < 30%, bundles < 15%, "LP burned") becomes a design target. Prefer checks that are **expensive to fake** (funding provenance, timing correlation, money-out destinations) over cheap-to-fake ones (holder count, follower count, checker scores).
- **Fingerprinting beats address-matching.** Fresh wallets defeat blacklists, but behaviour leaks: wallets funded within the same minutes, identical buy sizes, the same priority-fee settings, the same account-creation patterns, or the same final CEX deposit address.
- **Timing correlation is hard to hide.** Many wallets buying in the same slot or within seconds of each other, or all being funded in a short window before launch, remains one of the most robust insider tells even when amounts are randomised.
- **Watch the "clean" tokens most closely** in a new meta: when a tactic is fresh, checker-clean tokens are where it hides.
- **Follow the money-out, not the money-in:** scammers randomise funding more easily than cash-out; exits converge on a few CEX accounts, bridges or OTC routes.
- **Platform defences change the game too:** launchpads and terminals add anti-bundle measures, creator-fee models or verification badges; each change shifts which rug type dominates ⏳. Re-read your gates after any major platform change.
- **Assume your tools are known to scammers.** If a terminal's bundle detector looks at same-slot buys, expect insiders to spread buys across slots; if Bubblemaps links direct transfers, expect CEX-routed funding.
- **AI lowers the cost of fake legitimacy**: polished websites, whitepapers, images, video and reply-bot armies are cheap now ⏳. Production quality is no longer evidence of a real team.
- **Keep a "tactics changelog"** in your vault/journal: date, tactic, how it evaded checks, rule added. Reviewing it shows how fast your environment changes.

**Worked example (hypothetical "checker-clean" token)**
- **$SPRK** (hypothetical) passes every scanner: mint/freeze revoked, LP platform-controlled, top-10 at 14%, terminal bundle flag 2%, no obvious Bubblemaps clusters.
- A deeper look finds 60 wallets each holding 0.3–0.8% (together ~31% of supply). None are flagged as bundles because they bought across 12 different slots in the first 40 seconds.
- **Funding provenance:** all 60 received SOL in a 25-minute window before launch, via withdrawals from two exchanges; amounts are randomised but each wallet's first transaction ever is the buy.
- **Behavioural fingerprint:** identical priority-fee settings and the same token-account creation pattern on every buy.
- **Scoring correction:** F4 (insider supply) should be ~31% (gate fail), not 2%; F6 should be 3. A checker-only process would have called it clean.
- **Outcome (hypothetical):** after a KOL wave, the 60 wallets sell over 90 minutes, and the price falls ~90%.
- **Rule added:** "If > 20 top-100 wallets have no history before this token and were funded within 60 minutes pre-launch, treat them as one insider cluster."

**Related**
→ 9.1 How people lose money · → 10.7 Bundle detection forensics · → 13.11 LIBRA · → 17.10 Bundle detection · → 17.13 Cluster analysis · → 17.19 Token-2022 risks · → 17.25 Fake renounces & locks · → 17.29 Post-mortems · → 18.31 Traps disguised as gems

---

## 17.32 — The master rug-avoidance protocol (full SOP)

**Level:** 🔴 Expert (usable from 🟡 Intermediate once Parts 1–3 are understood)

**What it is**
- The **standard operating procedure (SOP)** that strings every topic in Section 17 into one sequence, from the moment you see a contract address (CA) to the moment the position is closed, recorded and reviewed.
- It has **11 phases (0–10)**: setup → source → hard gates → forensics & score → decision & sizing → entry → post-entry verification → monitoring → management → exit → close-out & review.
- Each phase has an **output** (a written line, a number, an armed alert) so you can see where you skipped something.
- It is designed to be **fast when the answer is no** (most tokens die at Phase 1 or 2 in under a minute) and thorough only for tokens that survive early filters.
- It defends against rugs; it does **not** pick winners. Opportunity screening lives in Section 18 (→ 18.32); run both, and let this SOP veto.

**What it's used for**
- A single checklist to run on **every** token, every time, so that discipline doesn't depend on mood, time of day or FOMO.
- Training: new traders run it slowly and fully; experienced traders run Phases 1–3 in a few minutes using terminal panels.
- Auditing: when you lose, the phase outputs show exactly where the process broke (→ 17.29).

**Flow overview**

```
[0 SETUP] → [1 SOURCE: verify CA] ─fail→ STOP
                  ↓
           [2 HARD GATES: 60s] ─any fail→ STOP
                  ↓
           [3 FORENSICS & SCORE] → total + bands
                  ↓
           [4 DECIDE & SIZE] ─Extreme / EV<0→ STOP (log as "skipped")
                  ↓
           [5 ENTRY] → [6 VERIFY: sell path & holdings] ─fail→ EXIT
                  ↓
           [7 ARM MONITORING] → [8 MANAGE: re-score on triggers]
                  ↓                         ↓ Tier 1/2 signal
           [9 EXIT: planned TP/stop/time]  [9 EXIT: rug protocol]
                  ↓
           [10 CLOSE-OUT: revoke, sweep, journal, tax, post-mortem]
```

**Time budget** (typical; varies with tooling ⏳)

| Phase | Purpose | Time | Output |
|---|---|---|---|
| 0 | Setup (once per session) | 5 min | Wallets funded, tools open, limits written |
| 1 | Source & CA | 10–20 s | "CA verified from ___" |
| 2 | Hard gates | 30–60 s | G1–G12 pass/fail |
| 3 | Forensics & score | 3–6 min | F1–F11 + total + evidence |
| 4 | Decision & sizing | 1 min | Band, EV sanity, size, exit plan |
| 5–6 | Entry & verify | 1–2 min | Fill, holdings check, sell-path check |
| 7 | Monitoring | 2–3 min | Watchlist + tiered alerts armed |
| 8–9 | Manage & exit | ongoing | Re-scores, exits per plan/protocol |
| 10 | Close-out & review | 5–60 min | Journal, tax record, post-mortem |

**How to use it — the SOP**

*Phase 0 — Session setup (before you look at any token)*
1. **Check your state:** tired, tilted, drinking, chasing a loss? If yes, no new positions this session (→ 14.5, 14.8).
2. **Confirm wallet architecture:** trading/burner wallet only, holding only the session's bankroll slice; vault wallet untouched (→ 2.8).
3. **Fund gas:** enough SOL/ETH for entries plus several high-priority emergency sells (→ 5.9).
4. **Open your toolkit:** a chart/pair tool (DexScreener/Birdeye/GeckoTerminal), a safety checker (RugCheck for Solana; Honeypot.is/GoPlus/Token Sniffer/De.Fi for EVM), an explorer (Solscan/Etherscan/Basescan), Bubblemaps, your terminal (GMGN/Photon/BullX/Axiom), and your wallet tracker ⏳.
5. **Write the session limits:** max number of new positions, max total rug heat (→ 17.30), max loss for the session after which you stop.
6. **Load your blacklists** (deployers, funders, KOLs, call groups) from past post-mortems (→ 17.29).

*Phase 1 — Source & contract address (→ 17.4)*
7. **Get the CA from the primary source**: the project's own X/website/launchpad page, cross-checked against at least one independent view (DexScreener/terminal search by CA, not by ticker).
8. **Reject DM'd, reply-chain or "new CA/migration" addresses** outright (G1). Copycat tickers and address poisoning target exactly this moment (→ 2.12).
9. **Confirm chain and pair:** right chain, right pool, not a lookalike pool with a tiny copy of the name.
10. **Note where you found it** (feed, KOL, group): this is input for F9 and for post-mortems.

*Phase 2 — Hard gates, ≤ 60 seconds (→ 16.2, 17.5–17.8)*
11. **Authorities / privileges:** mint & freeze revoked (Solana); no owner mint, blacklist, adjustable tax or EOA-controlled proxy (EVM) (G2, G3, G7) (→ 17.6, 17.18).
12. **Token standard:** on Solana, check whether it's Token-2022 and which extensions are enabled; permanent delegate, unknown transfer hook or adjustable fee = fail (G4) (→ 17.19).
13. **Sellability:** honeypot/sell simulation passes, sell tax ≤ 10% and not modifiable, and real wallets have sold successfully on the explorer (G5) (→ 17.8).
14. **Liquidity control:** LP burned, platform-controlled or reputably locked for long enough; locker contract genuine (G6) (→ 17.7, 17.25).
15. **Concentration:** no single non-pool wallet > 10%; top-10 ex-pool/burn/CEX ≤ 30% (G8, G9) (→ 17.9).
16. **Insider supply & dev:** bundles/snipers still holding ≤ 15%; dev-linked ≤ 5%; deployer/funder not on your blacklist (G10–G12) (→ 17.10–17.12).
17. **Any fail → STOP.** Log it as "rejected at gates" in one line (useful later for false-positive review).

*Phase 3 — Forensics & scoring (→ 17.26)*
18. **Contract residuals (F1):** metadata mutability, small fixed taxes, unusual functions (EVM: read verified code or use a checker's function list) (→ 17.18).
19. **Liquidity structure (F2):** liquidity as % of mcap, number of pools, who added liquidity and how; for concentrated/DLMM pools, whether liquidity is one-sided or team-controlled (→ 10.5, 13.11).
20. **Holders (F3):** top-10 and top-20 after correct exclusions; watch for many similar-sized mid wallets (→ 17.9).
21. **Bundles/snipers (F4):** flagged supply still held **plus** tokens those wallets transferred to fresh wallets — follow the outgoing transfers (→ 17.10, 17.11, 17.29 lesson).
22. **Dev forensics (F5):** funding trace 2–4 hops, prior launches and their fates, dev sells so far (→ 17.12).
23. **Clusters (F6):** Bubblemaps plus funding-time correlation (wallets funded in the same window, same CEX withdrawal patterns) (→ 17.13, 17.31).
24. **Volume (F7):** unique makers vs transactions, size distribution, vol/liquidity with flat price (→ 17.14).
25. **Socials (F8):** account age and handle history, follower quality, Telegram/Discord behaviour, website (→ 17.15, 17.16).
26. **Promotion (F9):** who's promoting, timing synchronisation, whether promoters' wallets hold and sell (→ 17.22, 17.23).
27. **Order flow (F10):** staircases with no sells, absorbed dumps, liquidity drips, consolidation transfers (→ 17.24).
28. **Context (F11):** age, launchpad, chain, current rug waves ⏳; plus launchpad-specific patterns (→ 17.17) and CTO status (→ 17.21).
29. **Compute total, apply the "unknown = 2" and "two-3s" rules, write one evidence line per factor.**

*Phase 4 — Decision & sizing (→ 17.30)*
30. **Band → multiplier:** 🟢 1.0×, 🟡 0.5×, 🟠 0.25× scalp-only, 🔴 no trade.
31. **Opportunity check:** run your Section 18 opportunity screen (→ 18.25); low opportunity + any risk = skip, however clean.
32. **EV sanity check:** rough P(rug), P(fade), P(win) and realistic exit multiples; if EV ≤ 0 after costs, skip.
33. **Portfolio check:** total rug heat within limit; not correlated with existing positions (same deployer network, KOL wave or cohort).
34. **Write the exit plan** before buying (→ 16.4): TP ladder, invalidation price, time stop, and the **rug tier table** for this position (→ 17.28).
35. **Write the "if it rugs" sentence:** "a total loss costs me £__ = __% of bankroll, and I'm fine with that."

*Phase 5 — Entry execution*
36. **Use sensible slippage** for entry (tight enough not to be sandwiched, wide enough to fill) and MEV protection where available (→ 5.8, 5.10).
37. **Split large entries** if price impact > 2–3% (→ 5.11); don't chase green candles beyond your planned entry zone.
38. **Never sign anything unexpected**: a swap should be a swap; approvals on EVM should be limited where possible (→ 2.9).

*Phase 6 — Post-entry verification (first 1–5 minutes)*
39. **Confirm the fill on the explorer**, not just in the terminal: correct token, correct amount, correct CA.
40. **Verify sellability with your own wallet** where practical (e.g. a quote for a full sell routes normally; some traders do a tiny test sell on unfamiliar EVM contracts, accepting the fee cost) (→ 17.8).
41. **Re-check that nothing changed** between your gate check and your buy (authorities, tax, LP status) — fast-moving rugs sometimes flip settings right after launch interest builds.
42. **If anything fails, exit immediately** under Tier 1 (→ 17.28).

*Phase 7 — Arm monitoring (→ 17.27)*
43. **Build the position watchlist:** dev, dev-linked wallets, bundle/sniper clusters, top holders, KOL wallets, pool address.
44. **Arm tiered alerts:** liquidity (quote side), dev/insider sells and transfers, consolidation, privilege changes, socials, price.
45. **Pre-arm the emergency sell** preset with Tier 1 settings and confirm gas is available.
46. **Decide your availability:** if you won't be able to respond (sleep, work), reduce size now to what you'd accept losing unattended.

*Phase 8 — Manage the position*
47. **Re-score on triggers:** graduation/migration, any 🟠/🔴 alert, a 3x move either way, every 24 hours held (→ 17.26).
48. **Resize to the current band:** if the re-score moves up a band, cut to the size you'd take *now* (→ 17.30).
49. **Execute the TP ladder** as written (→ 16.4, 8.5); taking initials out early converts rug risk on your principal into rug risk on profits only (→ 8.6).
50. **Ignore social reassurance**: "dev is cooking", "just a shakeout", "LP is safe trust me" are not evidence; on-chain behaviour is.

*Phase 9 — Exit*
51. **Planned exits:** TP levels, invalidation, time stop — executed without renegotiation.
52. **Rug-protocol exits:** classify the signal (Tier 1/2/3) within 10 seconds and execute the pre-written action (→ 17.28).
53. **Failed sell handling:** raise priority, re-route, then check whether anyone can sell; if not, stop paying fees and move to documentation.
54. **Sign nothing new** after a rug: "migration", "claim", "unlock" and "recovery" offers are drainers or recovery scams (→ 2.10, 9.12).

*Phase 10 — Close-out & review*
55. **Confirm the position is fully closed** on the explorer (dust is fine); on EVM, revoke approvals you no longer need (Revoke.cash); on Solana, optionally close empty token accounts to reclaim rent ⏳ (→ 2.9).
56. **Sweep profits** from the trading wallet to the vault wallet or fiat per your bankroll rules (→ 14.9, 5.15).
57. **Record for tax** (UK): date, asset, amounts, GBP values and fees for every disposal; flag dead tokens for a possible negligible value claim (→ 12.2, 12.5).
58. **Journal** the trade with the phase outputs: score card, size, exit tier/reason, slippage (→ 16.5).
59. **Post-mortem** if it rugged, nearly rugged, or you broke a rule (→ 17.29); short form for small losses, full form for significant ones.
60. **Feed the system:** update blacklists, scorecard weights or gates, alert thresholds, and your tactics changelog (→ 17.31).
61. **Report** genuine fraud where appropriate (Chainabuse; Action Fraud/Report Fraud in the UK ⏳; the platform used) (→ 16.8).

**Why it's good**
- One procedure covers the full lifecycle; most losses happen in the gaps between "research" and "trading", which this closes.
- Fast rejection: the cheapest checks come first, so 80–90% of tokens are discarded in under a minute and your deep time goes to the few that deserve it.
- It's **auditable**: written outputs at each phase make post-mortems precise and stop you lying to yourself.
- It makes rugs a **bounded, expected cost** of trading rather than a catastrophe.
- It is modular: when tools or tactics change, you swap a step, not the whole method.

**Why it's bad / risks / limitations**
- **It will not catch everything.** Undetectable rugs (insiders with clean, well-hidden wallets who decide to dump later) exist; sizing is the only defence.
- **It costs speed:** on the hottest launches, the window may close while you score. Accept missing some runners; that's the price of avoiding most rugs (→ 18.1).
- **Process fatigue:** after 50 tokens a day, people start skipping phases. Fewer, better-checked trades beat many half-checked ones.
- **Tool dependency:** many steps rely on third-party flags and labels that can be wrong, gamed or offline ⏳; verify key claims on the explorer.
- **False comfort:** a token that passes the SOP is *less likely* to rug, not *safe* (→ 17.30).

**Expert notes**
- **Phase order is deliberate:** cheapest and most decisive checks first (source, gates), expensive forensics later, sizing after forensics, monitoring before you need it. Don't reorder because a token "looks good".
- **The SOP's biggest wins come from Phases 0, 4 and 10**, not the forensic phases: not trading tilted, sizing for rugs, and learning from every loss.
- **Compress, don't skip:** with experience, Phases 2–3 compress into a few minutes using terminal panels, but every phase still produces its output, even if it's one line.
- **Write rules as "if X then Y"** ("if bundle wallets transfer to fresh wallets after a KOL wave, then sell 100%"), never as "be careful about X".
- **Different launch types, same skeleton:** bonding-curve buys emphasise Phases 2–3 insider checks and fast monitoring; manual EVM deploys emphasise contract gates; celebrity/political launches emphasise insider allocation and liquidity structure (→ 17.17, 17.18, 17.23).
- **The "skip log" is gold:** recording rejected tokens and what happened to them tells you your false-positive rate and keeps the system honest (→ 17.29).
- **Re-run the full SOP after big platform changes** (new launchpad version, new token standard features, new AMM design) before trading at full size ⏳.
- **Pair with a trading buddy** for accountability: sharing your score card and "if it rugs" sentence before entry sharply reduces impulsive exceptions.
- **Know when to stop entirely:** if post-mortems keep showing category (a) skipped checks or category (d) late exits, the fix is fewer trades or a break, not more tools (→ 14.8).

**Worked example — end to end (hypothetical)**
- **Phase 0:** 19:00, calm, bankroll £2,000, trading wallet holds £300 + 0.3 SOL for gas; limits: max 3 new positions, max rug heat 3% (£60), stop session at −£80.
- **Phase 1:** you see **$TUMBL** (hypothetical) trending. CA copied from the project's X bio, matches the launchpad page and DexScreener's Solana pair. Found via a mid-size KOL post (noted for F9).
- **Phase 2 (45 s):** mint/freeze revoked ✅, standard SPL ✅, sells succeeding on the explorer ✅, graduated with platform-controlled LP ✅ ⏳, largest wallet 3.8% ✅, top-10 19% ✅, bundles holding 4% ✅, dev 0.6% ✅, deployer not blacklisted ✅.
- **Phase 3 (5 min):** F1 0, F2 0 (liquidity 12% of mcap), F3 1 (19%), F4 1 (4%, outgoing transfers followed: none to fresh wallets), F5 1 (fresh wallet, clean CEX-funded 2 days before, no prior launches), F6 1 (one 2% cluster), F7 1, F8 1 (new X account but organic replies), F9 1 (one KOL, disclosed), F10 0, F11 2 (14 hours old). Points: 0 + 0 + 4.0 + 5.0 + 4.0 + 3.3 + 2.7 + 2.3 + 2.0 + 0 + 2.0 = **25.3 → 🟡 Moderate**.
- **Phase 4:** 2% risk budget = £40 × 0.5 = **£20 position**. Opportunity screen: decent meme, early in a rising meta. EV rough check positive at your realistic exit multiples. Rug heat: £20 × ~25% = £5, within limit. Exit plan: TP1 2x sell 50%, TP2 4x sell 20%, invalidation −50%, time stop 6 hours if < +20%. Rug tiers: Tier 1 = dev or the 2% cluster selling > 25% of holdings, or any authority/LP change; Tier 2 = the KOL's wallet exiting or X handle renamed. "If it rugs, I lose £20 = 1% of bankroll — fine."
- **Phase 5–6:** bought at $900k mcap with 10% slippage and MEV protection; fill confirmed on Solscan; a full-sell quote routes normally; authorities unchanged.
- **Phase 7:** watchlist: dev, 2% cluster (3 wallets), top 10, KOL wallet, pool; alerts armed; emergency sell preset ready; you'll be at the desk for 3 hours, then reduce if still open.
- **Phase 8:** at $1.8M (2x) TP1 sells 50% → initials recovered. Re-score at 2x: unchanged (25).
- **Phase 9:** at $2.6M, 🟠 alert: KOL wallet sells its full position (Tier 2). Protocol: sell 50–100%; you sell all remaining 50% at ~2.7x on that half.
- **Phase 10:** position closed. First half (cost £10) sold for £20 at 2x; second half (cost £10) sold for ~£27 at ~2.7x → proceeds ~£47 on £20 cost, **profit ~£27 before fees**. Profit swept to vault; disposals recorded for CGT; journal entry written; no post-mortem needed, but the KOL's exit timing is added to your KOL notes.
- **What happened next (hypothetical):** $TUMBL fell 70% over the following day. You didn't predict that; the protocol simply took you out when a pre-defined risk signal fired.

**Related**
→ 6.15 Full research checklist · → 9.15 Master red-flag checklist · → 16.1 Pre-buy checklist · → 16.2 60-second rug check · → 16.4 Exit plan template · → 16.9 Quick decision flowchart · → 17.1–17.31 (all of Section 17) · → 18.32 Master early-discovery protocol

---

## Part summary — key takeaways

- Turn rug knowledge into a **system**: hard gates (any fail = no) plus a weighted 0–100 score, written down with evidence every time (→ 17.26).
- **Unknown = risky.** Unverifiable factors score 2, not 0; two factors at 3 = no trade regardless of total.
- The score is a **risk** measure, not a quality measure; opportunity is judged separately (→ 18.25).
- Prefer checks that are **expensive to fake** (funding provenance, timing correlation, money-out destinations) over cheap ones (holder counts, follower counts, checker badges) (→ 17.31).
- **Monitoring caps losses on slow rugs; it cannot beat one-transaction hard rugs** — sizing handles those (→ 17.27).
- Watch the **quote-asset side of the pool, dev/insider token accounts, consolidation transfers and privilege changes**, with tiered alerts and pre-decided actions.
- **Exit by protocol, not by chart:** Tier 1 = sell everything now with speed-first settings; Tier 2 = cut most and re-score; Tier 3 = trim and tighten (→ 17.28).
- In staged rugs, the **first −20% is the cheapest exit**; waiting for confirmation usually means selling after the second insider tranche.
- After a rug, **sign nothing new** — migration, claim and recovery offers are drainers or recovery scams.
- **Every rug, near miss and false positive gets a post-mortem** with a failure category (skipped, misread, model gap, execution, undetectable) and one concrete change (→ 17.29).
- **No coin is safe:** checks shift probabilities; size so that loss-given-rug = 100% still fits your risk budget (→ 17.30).
- Over a series of trades, at least one rug is close to certain; **portfolio rug heat** and correlated positions matter as much as any single token.
- Small changes in rug probability or exit discipline **flip expected value from positive to negative**; assume your estimates are wrong and size accordingly.
- Scam tactics **co-evolve with defences** (Goodhart's law); run a monthly red-team review of your rules against recent rugs (→ 17.31).
- The **master SOP** (→ 17.32) runs Phase 0 (state & setup) through Phase 10 (close-out, tax record, post-mortem); its biggest wins are not trading tilted, sizing for rugs, and learning from losses.
- **Not financial advice.** Most meme coins fail even without a rug; the aim of Section 17 is to make rugs rare and survivable, not to make meme trading safe.

## Quick-reference card

| Step | Do this | Instant NO / action |
|---|---|---|
| 0 Setup | Calm? Burner wallet funded + gas; tools open; session limits & blacklists loaded | Tilted/tired → no new trades |
| 1 Source | CA from official source, cross-checked by CA not ticker | DM'd/reply CA, "new CA" claims |
| 2 Gates (60 s) | Mint/freeze/owner; Token-2022 extensions; sell sim & tax; LP control; single wallet ≤ 10%; top-10 ≤ 30%; bundles ≤ 15%; dev ≤ 5%; blacklist | Any fail → STOP |
| 3 Score | F1–F11 (weights 10/12/12/15/12/10/8/7/6/5/3), unknown = 2, follow outgoing transfers | Two 3s or > 50 → no trade |
| 4 Size | 🟢 0–20 → 1×; 🟡 21–35 → 0.5×; 🟠 36–50 → 0.25× scalp; rug heat ≤ limit; EV > 0 after costs | Write the "if it rugs I lose £__" line |
| 5–6 Enter & verify | MEV-protected entry; confirm fill on explorer; sell route works; settings unchanged | Any failure → Tier 1 exit |
| 7 Monitor | Watch dev, clusters, top holders, KOLs, pool quote side, authorities, socials; tiered alerts; emergency sell pre-armed | Can't watch → reduce size |
| 8 Manage | Re-score on graduation, alerts, 3x moves, every 24 h; resize to current band; take initials | Score up a band → cut to new size |
| 9 Exit | 🔴 Tier 1 → sell 100% now (speed > price) · 🟠 Tier 2 → sell 50–100%, re-score · 🔵 Tier 3 → trim 25–50% | Sells fail → re-route, then stop paying fees |
| 10 Close-out | Revoke approvals; sweep profits; tax record (UK CGT); journal; post-mortem; update rules; report fraud | Sign nothing new after a rug |
