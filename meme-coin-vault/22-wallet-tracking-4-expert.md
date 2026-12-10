# 22 — Wallet Tracking & Copy-Trading Smart Money · Part 4: 🔴 Expert Systems

> Parts 1–3 covered what smart money is, how to find and vet wallets, and how to copy them without getting farmed. Part 4 turns that into a
> **system**: a weighted wallet scorecard, your own tracker built on APIs and webhooks, cohort analysis to see which "independent" wallets
> are really one crowd, reading intent from flows, spotting when a good wallet goes bad, protecting yourself from being tracked, the
> ethics and UK law, and one end-to-end SOP from finding a wallet to reviewing a closed copied trade.
> **Honesty first:** a better system does not remove the structural handicaps of copying (latency, worse fills, being someone's exit
> liquidity, survivorship-biased leaderboards). It helps you lose less to them and use wallets as a *research input*. All numbers are
> illustrative unless stated. **Not financial advice.** ⏳ = time-sensitive (tool features, APIs, law). UK reader: every swap is a CGT disposal (→ 12.2).

**Contents**
- 22.25 Building a wallet-scoring model (full weighted scorecard + worked scoring)
- 22.26 Building your own tracker with APIs & webhooks ⏳ (illustrative Python sketch)
- 22.27 Cohort analysis: wallet groups that move together (method + lift sketch)
- 22.28 Reading intent: accumulation, distribution & rotation
- 22.29 Wallet decay: when a good wallet stops being good
- 22.30 Privacy & opsec: being tracked yourself
- 22.31 Ethics & law: public data, insider dealing & doxxing ⏳
- 22.32 The master wallet-tracking & copy-trading protocol (full SOP)
- Part summary — key takeaways
- Quick-reference card

---

## 22.25 — Building a wallet-scoring model

**Level:** 🔴 Expert

**What it is**
- A written, repeatable **wallet scorecard**: a hard disqualification gate plus a weighted 0–100 score that turns a wallet's on-chain history into a tier (copy-eligible, alert-only, observe, or drop).
- It scores the wallet **as a signal source for you**, not the wallet's raw skill. A brilliant wallet can score low because you can't copy it: bot speed, first-block entries, or sizes in pools you could never exit.
- It has two layers, mirroring the token scorecard (→ 18.25) and the rug model (→ 17.26). **Layer 1 is a gate** (any fail = drop, and no score can outweigh it). **Layer 2 is a weighted score.**
- The inputs are the Part 2 vetting work (→ 22.11 realised vs unrealised PnL, → 22.12 fake smart money, → 22.14 bots, → 22.15 clustering) plus your own Part 3 execution data (→ 22.19 latency, → 22.24 capture ratio).
- The output feeds four things: watchlist tiers (→ 22.16), alert routing in your tracker (→ 22.26), how much a wallet counts towards confluence (→ 22.21), and decay monitoring (→ 22.29).
- The weights below are **starting priors, not research findings**. There is no published, validated wallet-scoring model for meme coins that you should trust blindly; your own journal re-weights these over time.

**Layer 1 — the wallet gate (every item must pass)**

| # | Disqualifier | Fail condition (starting thresholds, illustrative) | Detail |
|---|---|---|---|
| W1 | Insider / dev linkage | Received tokens before public trading, funds or is funded by deployers, or sits in launch bundles on ≥2 of its last ~20 tokens | → 22.12, 17.10, 17.12 |
| W2 | Cooked or unverifiable PnL | Realised PnL negative or unclear; most "profit" is unrealised on illiquid bags, or comes from tokens transferred in rather than bought | → 22.11, 22.12 |
| W3 | Uncopyable bot | Median hold under ~1–2 minutes, entries in the launch slot, hundreds of trades a day, arbitrage or MEV patterns | → 22.14, 10.6 |
| W4 | Sample too small | Fewer than ~30 closed trades, or fewer than ~45–60 days of activity | → 22.11 |
| W5 | Follower farming | Repeated pattern of a visible buy followed by selling into the copy wave within minutes; or public calls made after its own buy and sold into | → 22.13, 22.22 |
| W6 | Liquidity mismatch | Typical entries in pools so thin that your copy would exceed ~2% of the quote reserve, or its own buys move price more than ~10% | → 18.29, 22.19 |
| W7 | Bad cluster | Part of a funding cluster that includes wallets failing W1 or W5 | → 22.15, 22.27 |

**Layer 2 — weighted factors (rate 0–5; points = weight × rating ÷ 5)**

| # | Factor | Weight | How to measure | Weak (0–1) | Middling (2–3) | Strong (4–5) |
|---|---|---|---|---|---|---|
| F1 | Realised profitability, risk-adjusted | 15 | Realised PnL ÷ capital deployed; profit factor (gross wins ÷ gross losses), in SOL/ETH terms | Profit factor < ~1.2 | ~1.2–2 | > ~2 with clearly positive realised PnL in native-coin terms |
| F2 | Consistency & concentration | 15 | Share of weeks profitable; realised PnL **excluding its top 3 trades** | Ex-top-3 PnL negative (one lottery ticket) | Ex-top-3 roughly flat; ~50% of weeks green | Ex-top-3 still clearly positive; ≥ ~60% of weeks green |
| F3 | Sample & tenure | 10 | Closed trades, active days, market regimes covered | 30–60 trades, one regime | 60–200 trades over 2–4 months | 200+ trades across both hot and cold conditions |
| F4 | Copyability | 15 | Entry delay after pool creation, liquidity at entry, median hold, **your latency-adjusted replay** (→ 22.19) | Replay at your latency is negative | Latency eats about half the edge | Replay at your latency stays clearly positive |
| F5 | Risk control | 10 | Average loser vs average winner; largest loss as % of wallet; drawdown | Rides losers to zero; single losses > ~25% of wallet | Some cutting | Cuts fast; no single loss > ~5–10% of wallet |
| F6 | Exit behaviour | 10 | Scales out vs full dumps; time from buy to first sell; exits via transfers you can't see | Full dumps within minutes, or exits hidden | Mixed | Laddered exits over hours that you can see and react to |
| F7 | Independence | 10 | Funding source; co-movement lift with other watchlist wallets (→ 22.27); KOL or call-group ties | Same cohort as 3+ watchlist wallets | Some overlap | Distinct funding, low lift with everyone else |
| F8 | Recency & regime fit | 10 | Last 30–60 days vs lifetime; active on chains/launchpads you trade | Recent period negative or dormant | Recent period flat | Recent period at or above lifetime metrics |
| F9 | Size fit | 5 | Its typical size vs your size and pool depth | 100x+ your size in pools you can't exit, or dust | Partial fit | A few to tens of times your size, in pools with room for both |
| | **Total** | **100** | | | | |

**Soft penalties (subtract after scoring):** top of a public leaderboard, so crowded with copiers −5 · public KOL persona or paid caller −5 · frequent unexplained transfers to fresh wallets −3 · trades mostly on a chain you don't monitor −2.

**Tiers:** **80–100 = Tier 1** (copy-eligible with capped size, priority alerts) · **65–79 = Tier 2** (alert-only research lead) · **50–64 = Tier 3** (shadow-track, no money) · **< 50 or any gate fail = Drop** (log the reason code).

**What it's used for**
- Deciding, the same way every time, which wallets earn a place on your watchlist and which tier they sit in.
- Routing alerts: Tier 1 pings your phone, Tier 2 goes to a quieter channel, Tier 3 is only logged for later analysis (→ 22.26).
- Weighting confluence: two Tier 1 wallets from different cohorts mean more than five Tier 3 wallets from one cohort (→ 22.21, 22.27).
- Setting copy caps mechanically: tier decides the maximum size, and enthusiasm doesn't.
- Creating a labelled dataset (score at onboarding vs your later capture ratio) that lets you test whether the scorecard predicts anything.
- Forcing the dull checks (gate items W1–W7) that leaderboard browsing skips.

**How to use it**
1. **Pull the raw history.** Export or scrape at least 60–90 days of trades: every buy, sell, transfer in and transfer out, with timestamps, amounts and the pool used. Tool PnL summaries are a starting point only (→ 22.6).
2. **Run the gate in order (W1 → W7).** Stop at the first fail, log the reason code ("W2: 70% of PnL from transferred-in tokens"), and move on. Most leaderboard wallets should die here.
3. **Rebuild realised PnL yourself** for gate-passers: match buys to sells per token, count transfers in at zero cost and flag them, and express results in SOL/ETH as well as USD.
4. **Compute the metrics behind each factor:** profit factor, expectancy per trade (win rate × average win − loss rate × average loss), PnL excluding the top 3 trades, share of green weeks, median hold, average entry delay after pool creation.
5. **Run a latency replay for F4.** For each historical entry, look up the price 10, 30 and 60 seconds later and recompute the trade as if you had bought then, minus your realistic fees and slippage (→ 22.19).
6. **Rate each factor 0–5 with the evidence written beside it** ("PF 2.3 on 236 trades"), not adjectives. Multiply, sum, then apply penalties.
7. **Assign the tier** and set the tracker config (alert route, copy cap) from it. Never promote a wallet a tier on a hunch; demoting on a hunch is allowed.
8. **Put new wallets on probation:** even a Tier 1 score shadow-trades on paper for 2–4 weeks before any real copying, so you gather capture-ratio data (→ 22.24).
9. **Re-score monthly**, and immediately on a decay trigger (→ 22.29). Keep every past scorecard, as the history is the dataset.

**Why it's good**
- It separates "is this wallet good?" from "can *I* profit from following it?", which is the question that actually matters to a copier.
- A hard gate stops a spectacular-looking insider or bait wallet from scoring its way onto your list.
- Written evidence makes mistakes auditable: you can tell whether the model was wrong or you overrode it.
- It shrinks the watchlist to a few wallets worth attention, which fights alert fatigue.
- Re-scoring on a schedule builds in decay detection rather than leaving it to gut feel.

**Why it's bad / risks / limitations**
- **False precision.** A 67 versus a 63 is within the noise of the subjective ratings. Treat tiers as coarse buckets.
- **Survivorship bias.** You only ever score wallets that look good now. The many wallets with identical-looking histories that then blew up never reach your spreadsheet.
- **Gameable.** Anyone who knows what scorecards look for can build a wallet to pass them: steady fake wins on self-funded tokens, laddered exits and a clean CEX funding hop (→ 22.12).
- Data quality is the ceiling. Tool PnL figures can miss transfers, mislabel pools or price illiquid bags at fantasy marks, and your rebuilt PnL inherits whatever data you pulled.
- The latency replay (F4) needs trade-level price data that is fiddly to get and easy to get subtly wrong (wrong pool, wrong decimals).
- Past consistency is no guarantee. A wallet's edge can vanish the week after you onboard it (→ 22.29).
- Scoring takes time. That is intentional, but it means you will miss some wallets' best stretches while you're still vetting.

**Expert notes**
- **Score in native-coin terms.** In a rising SOL or ETH market, USD PnL includes market beta. A wallet that is flat in SOL while SOL doubles had no trading edge.
- **Shrink small samples.** Use a Bayesian-style adjusted win rate such as (wins + 5) ÷ (trades + 10) so that 9/10 doesn't beat 140/220. Small samples look extreme by chance.
- **"Ex-top-N" is the single best anti-lottery test.** If removing the best three trades turns a wallet negative, you're looking at a lottery winner, not a process you can copy.
- **Recency-weight the metrics**, for example with a 30–60 day half-life, so last quarter's meta doesn't dominate today's score.
- **F1 and F2 are correlated.** A few huge wins inflate both. Cap their combined contribution, or score F1 on median trade return rather than the mean.
- **Profit factor beats win rate.** Many good meme traders win under 40% of trades and make it back on a few runners; many farmers show 80%+ win rates from tiny scalps and one large hidden loss.
- **Keep a separate "intel" list for gate fails that are still informative.** A W1 insider or a W3 sniper is useless to copy but valuable to watch *defensively*, because their selling is a warning (→ 22.28).
- **Calibrate against your own capture ratio.** After 50+ copied or shadow trades per tier, check whether Tier 1 actually beat Tier 2. If not, your weights are measuring the wallet's skill, not your ability to follow it.
- **Score per strategy, not per wallet**, where a wallet clearly runs two styles (for example curve snipes plus multi-day holds). Copy only the style that survives your latency.
- **Inter-rater test on yourself:** re-score five wallets blind a fortnight later. If totals differ by more than about 10 points, tighten the band definitions with numbers.

**Worked example (hypothetical wallets)**
- *Wallet A* `7xKX…AbCd` (Solana): active 118 days, 236 closed trades, realised +410 SOL on about 2,950 SOL deployed, profit factor 2.3, funded by a single CEX withdrawal.
- *Gate:* W1 ✅ no pre-launch receipts or bundle appearances · W2 ✅ realised PnL rebuilt and matches within ~5% · W3 ✅ median hold 3.1 h · W4 ✅ · W5 ✅ no sell-into-copier pattern found · W6 ✅ median entry pool ~$60k liquidity · W7 ✅ no shared funding with flagged wallets.
- *Ratings:* F1 4 → 12 · F2 3 → 9 (10 of 17 weeks green; ex-top-3 PnL +95 SOL) · F3 4 → 8 · F4 3 → 9 (a 20-second replay keeps about 60% of the edge) · F5 4 → 8 · F6 3 → 6 (about 30% of exits are full dumps within 10 minutes) · F7 5 → 10 · F8 3 → 6 (last 30 days +6% vs +14% lifetime) · F9 4 → 4. **Raw total 72.**
- *Penalty:* it sits in the top 50 of a public leaderboard ⏳, so it is crowded with copiers: −5 → **67 = Tier 2: alerts only, no auto-copy.**
- *Sensitivity:* if your replay at 60 seconds' latency turns its trades negative (F4 → 1), the total drops to 63 → Tier 3. Copyability, not skill, decided the tier.
- *Wallet B* `9fQm…Zt21` shows +$380k over 30 days and a 78% win rate on a leaderboard ⏳. Gate W1/W2 fail: about two-thirds of its realised profit came from two tokens received by transfer from deployer-linked wallets before trading opened. **Dropped without scoring**, but added to the intel list, because its sells are worth knowing about.

**Related**
→ 6.14 Smart-money tools · → 17.26 Rug-risk scoring model · → 18.25 Candidate scorecard · → 22.11 Vetting · → 22.12 Fake smart money · → 22.16 Watchlist tiers · → 22.24 Measuring results · → 22.29 Wallet decay

---

## 22.26 — Building your own tracker with APIs & webhooks ⏳

**Level:** 🔴 Expert

**What it is**
- A small program of your own that watches a list of wallets and tells you, within seconds, when one of them **buys a token**. It enriches each alert with the facts you need to triage it, and logs everything to a database.
- It is the wallet-centric sibling of the discovery pipeline in → 18.26 and the alert bots in → 10.11. Those watch *tokens*; this watches *wallets*.
- There are two ways to get the data. **Polling:** every N seconds, ask an API for each wallet's recent transactions. **Webhooks:** register the wallets once with a provider, which then pushes each new transaction to a URL you run.
- On Solana, providers such as Helius offer parsed ("enhanced") transaction history and address webhooks ⏳; Birdeye, Shyft, QuickNode, Moralis and others offer comparable wallet data ⏳. On EVM chains, Etherscan-family APIs, Alchemy/QuickNode webhooks and Moralis streams play the same role ⏳. Check which features exist on each provider's current plan; do not assume.
- It should be **read-only**: it reads public data and sends you alerts, never signs, and never holds a private key. Copy execution, if any, stays in a separate, capped tool or a manual click (→ 22.17, 23.x).

**What it's used for**
- Getting alerts you control, filtered by *your* wallet tiers (→ 22.25) rather than a hosted tool's idea of "smart money".
- Showing at a glance the number that matters for copiers: **how far the price has already moved since the wallet's fill**, which is the latency tax (→ 22.19).
- Counting confluence by **cohort** rather than by wallet, so one entity running five wallets counts once (→ 22.21, 22.27).
- Logging every watched-wallet buy, including the ones you ignored, so you can later measure decay (→ 22.29) and compare copied trades with the wallet's own (→ 22.24).
- Keeping your watchlist private. Hosted trackers know exactly which wallets you follow, while a self-hosted tracker doesn't tell anyone (→ 22.30).

**How to use it**
1. **Choose the provider and mode.** Start with polling (simplest, nothing to expose to the internet). Move to webhooks only once the logic works and you need lower latency or have more than a few dozen wallets.
2. **Create an API key and keep it in an environment variable** (`HELIUS_API_KEY` in the sketch). Never paste it into code, notebooks, screenshots or a repo; rotate it if it ever leaks.
3. **Write the watchlist as a local file** (`watchlist.json`) holding each address with its label, score and cohort ID. Keep that file out of version control.
4. **Detect buys from net balance changes, not labels.** A buy is "the wallet's balance of a non-quote token went up while its SOL went down". Provider "type" labels such as `SWAP` help to filter but can be wrong or missing for new launchpads ⏳.
5. **Enrich each buy** with current price, liquidity and market cap from a market API such as DexScreener (→ 10.10), then compute the gap between the wallet's fill price and now.
6. **Deduplicate** on (signature, wallet, mint), because webhooks can be delivered more than once and polling windows overlap.
7. **Log first, then filter.** Store every buy from every watched wallet; only *alert* on wallets at or above your tier threshold.
8. **Alert with triage facts and an explicit "research lead, not a buy signal"** label, then run the token gate yourself (→ 17.32, 18.25).
9. **Run in shadow mode for 2–4 weeks.** Compare its alerts with the hosted tools you trust, and fix misses (unusual swap routes, USDC-funded buys, new launchpad programs) before relying on it.

**Illustrative tracker sketch (Python, read-only).** The endpoint paths, parameters and payload fields follow Helius's documented enhanced-transaction format **as we understand it in December 2026. Check the current docs before running it ⏳.** It is a teaching skeleton, not a product.

```python
"""
wallet_tracker.py: ILLUSTRATIVE, READ-ONLY wallet-buy alert sketch (Solana).
Mode "poll":    every N seconds, fetch each watched wallet's recent parsed transactions.
Mode "webhook": run a small HTTP server that receives transactions pushed by the provider.
Never signs, never trades, never holds a private key. Endpoints/fields change: check docs ⏳
"""
import os, json, time, sqlite3, hmac, threading
from http.server import BaseHTTPRequestHandler, HTTPServer
import requests

# ---------- config: secrets come from environment variables, never from code ----------
HELIUS_KEY   = os.environ["HELIUS_API_KEY"]               # ⏳ auth method/plan limits may change
TG_TOKEN     = os.environ.get("TG_BOT_TOKEN")             # optional Telegram alerts (→ 10.11)
TG_CHAT      = os.environ.get("TG_CHAT_ID")
WEBHOOK_AUTH = os.environ.get("WEBHOOK_AUTH_SECRET", "")  # shared secret set when creating the webhook
MIN_SCORE    = float(os.environ.get("MIN_WALLET_SCORE", "65"))   # alert threshold = Tier 2+ (22.25)
CONFLUENCE_S = 30 * 60                                     # count distinct cohorts buying within 30 min

HELIUS = "https://api.helius.xyz/v0"                       # ⏳
DS     = "https://api.dexscreener.com"                     # ⏳ public, rate-limited
UA     = {"User-Agent": "personal-research-script"}        # generic client name, no personal info

# Public token-mint addresses (contracts, not anyone's wallet). Verify against official docs ⏳
WSOL = "So11111111111111111111111111111111111111112"       # wrapped SOL
USDC = "EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v"      # USDC (buys paid in USDC are NOT handled below)
QUOTE_MINTS = {WSOL, USDC}

# watchlist.json, kept OUT of version control, e.g.
# {"<wallet address>": {"label": "W-Alpha", "score": 72, "cohort": "C3"}, ...}
WATCH = json.load(open(os.environ.get("WATCHLIST_PATH", "watchlist.json")))

db = sqlite3.connect("tracker.db", check_same_thread=False)
lock = threading.Lock()
db.execute("""CREATE TABLE IF NOT EXISTS buys(
    sig TEXT, wallet TEXT, mint TEXT, ts INTEGER, seen INTEGER,
    tokens REAL, sol_spent REAL, wallet_px REAL, now_px REAL, gap_pct REAL,
    liq REAL, mcap REAL, cohort TEXT, score REAL,
    PRIMARY KEY (sig, wallet, mint))""")

# ---------- parsing: net balance changes, not the provider's "type" label ----------
def net_changes(tx, wallet):
    """Net SOL change and per-mint token change for one wallet in one enhanced transaction."""
    sol, toks = 0.0, {}
    for acc in tx.get("accountData", []):                  # ⏳ field names per provider docs
        if acc.get("account") == wallet:
            sol += (acc.get("nativeBalanceChange") or 0) / 1e9          # lamports -> SOL
        for c in acc.get("tokenBalanceChanges", []):
            if c.get("userAccount") != wallet:
                continue
            raw = c.get("rawTokenAmount") or {}
            amt = int(raw.get("tokenAmount", 0)) / 10 ** int(raw.get("decimals", 0))
            toks[c["mint"]] = toks.get(c["mint"], 0) + amt
    return sol, toks

def extract_buys(tx):
    buys = []
    for w in WATCH:
        sol, toks = net_changes(tx, w)
        spent = -(sol + toks.get(WSOL, 0))     # SOL that left; approx: includes fees, tips, account rent
        if spent < 0.01:                       # nothing paid = transfer/airdrop, not a buy (→ 22.12)
            continue
        for mint, amt in toks.items():
            if mint not in QUOTE_MINTS and amt > 0:
                buys.append((w, mint, amt, spent))
    return buys

# ---------- enrichment ----------
def market(mint):
    r = requests.get(f"{DS}/latest/dex/tokens/{mint}", headers=UA, timeout=10)
    if r.status_code != 200:
        return {}
    pairs = [p for p in (r.json().get("pairs") or [])
             if (p.get("quoteToken") or {}).get("address") == WSOL]
    if not pairs:
        return {}
    p = max(pairs, key=lambda x: (x.get("liquidity") or {}).get("usd", 0))
    return {"sym": p["baseToken"]["symbol"], "px": float(p.get("priceNative") or 0),
            "liq": (p.get("liquidity") or {}).get("usd", 0),
            "mcap": p.get("marketCap") or p.get("fdv") or 0}

def alert(text):
    if not TG_TOKEN:
        print("ALERT:", text); return
    requests.post(f"https://api.telegram.org/bot{TG_TOKEN}/sendMessage",
                  json={"chat_id": TG_CHAT, "text": text, "disable_web_page_preview": True}, timeout=10)

# ---------- core handler: log EVERY buy, alert only on tiered wallets ----------
def handle_tx(tx):
    sig, ts = tx.get("signature"), int(tx.get("timestamp") or time.time())
    for w, mint, amt, spent in extract_buys(tx):
        meta = WATCH[w]
        with lock:
            if db.execute("SELECT 1 FROM buys WHERE sig=? AND wallet=? AND mint=?",
                          (sig, w, mint)).fetchone():
                continue                                    # duplicate delivery
        m = market(mint)
        wallet_px = spent / amt
        gap = (m["px"] / wallet_px - 1) * 100 if m.get("px") else None   # latency tax so far (→ 22.19)
        with lock:
            db.execute("INSERT OR IGNORE INTO buys VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                       (sig, w, mint, ts, int(time.time()), amt, spent, wallet_px, m.get("px"),
                        gap, m.get("liq"), m.get("mcap"), meta.get("cohort"), meta.get("score")))
            db.commit()
            cohorts = {r[0] for r in db.execute(
                "SELECT DISTINCT cohort FROM buys WHERE mint=? AND ts>=? AND score>=?",
                (mint, ts - CONFLUENCE_S, MIN_SCORE))}
        if meta.get("score", 0) < MIN_SCORE:
            continue                                        # logged for analysis, no ping
        gap_txt = f"{gap:+.0f}%" if gap is not None else "n/a"
        alert(f"{meta['label']} (score {meta['score']}, cohort {meta.get('cohort')}) bought "
              f"{m.get('sym', mint[:6])}\n~{spent:.2f} SOL | price now {gap_txt} vs their fill | "
              f"lag {int(time.time()) - ts}s\nliq ${m.get('liq', 0):,.0f} | mcap ${m.get('mcap', 0):,.0f} | "
              f"distinct cohorts buying in 30m: {len(cohorts)}\n"
              f"RESEARCH LEAD, NOT A BUY SIGNAL: run the token gate first (17.32 / 18.25)\n"
              f"https://dexscreener.com/solana/{mint}")

# ---------- mode 1: polling ----------
def poll_loop(interval=20):
    last = {}                                               # wallet -> newest signature seen
    while True:
        for w in WATCH:
            params = {"api-key": HELIUS_KEY}                # ⏳ the key sits in the URL: never log full URLs
            if w in last:
                params["until"] = last[w]                   # ⏳ stop at the last signature already handled
            try:
                r = requests.get(f"{HELIUS}/addresses/{w}/transactions", params=params, timeout=15)
                if r.status_code == 429:
                    time.sleep(10); continue                # rate-limited: back off
                r.raise_for_status()
                txs = r.json()
            except Exception as e:
                print("poll error", w[:4], type(e).__name__); continue
            if txs:
                if w in last:                               # skip the historical backlog on first run
                    for tx in reversed(txs):                # oldest first
                        try: handle_tx(tx)
                        except Exception as e: print("handle error", type(e).__name__)
                last[w] = txs[0]["signature"]
            time.sleep(0.3)                                 # stay well under plan limits
        time.sleep(interval)

# ---------- mode 2: webhook receiver ----------
def register_webhook(public_https_url):
    """One-off: ask the provider to push transactions for all watched wallets ⏳."""
    body = {"webhookURL": public_https_url, "transactionTypes": ["Any"],
            "accountAddresses": list(WATCH), "webhookType": "enhanced", "authHeader": WEBHOOK_AUTH}
    r = requests.post(f"{HELIUS}/webhooks", params={"api-key": HELIUS_KEY}, json=body, timeout=15)
    r.raise_for_status()
    return r.json().get("webhookID")

class Hook(BaseHTTPRequestHandler):
    def do_POST(self):
        if not WEBHOOK_AUTH or not hmac.compare_digest(self.headers.get("Authorization", ""), WEBHOOK_AUTH):
            self.send_response(401); self.end_headers(); return   # reject anything without your secret
        n = int(self.headers.get("Content-Length", 0))
        if n > 5_000_000:
            self.send_response(413); self.end_headers(); return
        try:
            payload = json.loads(self.rfile.read(n) or b"[]")
        except ValueError:
            self.send_response(400); self.end_headers(); return
        self.send_response(200); self.end_headers()        # ack fast; slow acks can trigger retries ⏳
        txs = payload if isinstance(payload, list) else [payload]
        threading.Thread(target=lambda: [handle_tx(t) for t in txs], daemon=True).start()
    def log_message(self, *args):
        pass                                                # don't print request lines/headers

if __name__ == "__main__":
    if os.environ.get("MODE", "poll") == "webhook":
        # Expose only behind HTTPS (reverse proxy or tunnel); the provider needs a public URL.
        HTTPServer(("0.0.0.0", int(os.environ.get("PORT", "8080"))), Hook).serve_forever()
    else:
        poll_loop()
```

**What the sketch deliberately leaves out:** buys paid in USDC or routed through other quote tokens, **sell alerts** (the mirror image: a non-quote balance going *down*, often more useful defensively → 22.28), token safety checks, cohort assignment (→ 22.27), retries for failed handler runs, and a health check that warns you when no events have arrived for an hour.

**Why it's good**
- You decide what counts as a buy, which wallets matter and how alerts are ranked. A hosted tool's black-box "smart money" tag doesn't decide for you.
- The fill-versus-now gap turns the abstract latency tax into a number on every alert, which kills many bad copies before you click.
- Logging every buy, including ignored and low-tier ones, gives you the raw data for decay checks, cohort analysis and capture-ratio reviews.
- Webhooks typically get you the event within seconds of confirmation, competitive with many hosted trackers ⏳ and much faster than checking by hand.
- It is cheap: for a few dozen wallets, many providers' free or entry tiers may be enough ⏳ (check current plan limits).
- Your watchlist stays private, so you are not adding your followed wallets to a vendor's dataset of who is being copied.

**Why it's bad / risks / limitations**
- **It cannot beat the structural latency of copying.** By the time a transaction is confirmed, parsed, pushed to you and read, bots and faster copiers have already moved the price. A self-built tracker narrows the gap; it never closes it (→ 22.19).
- **Parsing is the hard part.** New launchpads, aggregator routes, Token-2022 tokens and multi-hop swaps all produce balance changes that naive code mis-reads as buys, sells or nothing.
- **Provider risk:** schemas, endpoints, plan limits and pricing change without notice ⏳. A silent schema change can make the tracker report nothing for days while looking healthy.
- **Security:** a leaked API key can be abused against your quota, a webhook endpoint without authentication can be fed fake transactions, and a tracker that later grows a "just auto-buy" feature becomes a hot-key risk (→ 10.11, 23.4).
- **Hostile input:** token names, symbols and metadata are attacker-controlled. Never auto-open their links, and treat them as untrusted strings in alerts.
- The USD and SOL values are approximate: the SOL spent includes fees, tips and account rent, so small buys look more expensive than they were.
- Running a public webhook server means running an internet-facing service. Patch it, put it behind HTTPS, and expose nothing else on that machine.
- Building it can become procrastination. A well-coded tracker following bad wallets is still a bad system, so the scorecard (→ 22.25) matters more than the code.

**Expert notes**
- **Latency ladder, roughly fastest to slowest:** streaming gRPC/Geyser feeds ⏳ < websocket `logsSubscribe` / `accountSubscribe` on an RPC < provider webhooks < polling. For human-executed copying, webhooks or 10–20 second polling are usually enough; the human is the bottleneck.
- **Measure your own pipeline lag.** Log the on-chain block time, the time the event reached you and the time the alert was sent. If median lag is over ~10 seconds on webhooks, something is wrong.
- **Detect sells too, and route them separately.** A Tier 1 wallet selling a coin *you hold* is the most actionable alert the tracker can send (→ 22.20, 22.28).
- **Track the wallet's funding hops as well.** Large outbound SOL transfers to fresh addresses can mean the owner is rotating to a new wallet (→ 22.29) or splitting an exit (→ 22.28).
- **Size-normalise alerts:** a 0.2 SOL buy from a wallet that normally trades 20 SOL is often a test or bait buy. Compare each buy with the wallet's median size and say so in the alert.
- **Rate-limit and deduplicate alerts per token**, for example by collapsing all buys of one mint within 10 minutes into a single, updated confluence message. Otherwise one hot coin floods your phone.
- **Keep the provider swappable.** Put parsing behind one function, so moving from one provider to another (or to raw RPC) is a single change rather than a rewrite.
- **Back-fill on restart.** After downtime, poll the history for the gap so the log stays complete. Gaps in the log quietly bias every later analysis.
- **Webhook address limits and edit endpoints exist on most providers ⏳.** Script watchlist changes (add, demote, drop) so the webhook always matches `watchlist.json`.
- **Never let the tracker share a machine or a process with keys.** If you ever automate execution, that code runs elsewhere, with its own capped wallet and a kill switch (→ 10.11).

**Worked example (hypothetical run)**
- *Setup:* 24 watched wallets (4 Tier 1, 9 Tier 2, 11 Tier 3), webhook mode behind a cheap VPS with a reverse proxy, alerts to a private Telegram chat.
- *Event:* Tier 2 wallet `7xKX…AbCd` buys 4,100,000 $PLONK for about 6.2 SOL. The alert arrives 7 seconds after block time and shows "price now +31% vs their fill", liquidity $48k, market cap $310k, one cohort buying in 30 minutes.
- *Triage:* a 31% gap in 7 seconds means the wallet's own buy plus fast bots already moved a thin pool. At your size you would be buying well above their fill, so the alert is logged and **not copied**.
- *Twelve minutes later:* a second alert shows a Tier 1 wallet from a *different* cohort buying after a pullback, with the gap to its fill only +4% and two distinct cohorts now in. This is a genuine confluence lead, so you run the token gate (→ 17.32), which passes, and you take a Tier-capped position (→ 22.32).
- *Review:* over the month the log shows 410 watched-wallet buys, 96 alerts and 11 copies. The 85 alerts not taken had a median fill gap of +27%, which is strong evidence that "don't copy big gaps" is saving money (→ 22.24).

**Related**
→ 10.10 APIs for data · → 10.11 Alerts & bots · → 10.12 RPC infrastructure · → 18.26 Discovery pipelines · → 22.7 First watchlist & alerts · → 22.19 Latency · → 22.21 Confluence · → 22.27 Cohort analysis

---

## 22.27 — Cohort analysis: wallet groups that move together

**Level:** 🔴 Expert

**What it is**
- **Cohort analysis** finds groups of wallets whose trades are linked: they buy the same tokens, in the same order, within short time windows, far more often than chance would explain.
- It goes beyond funding-source clustering (→ 22.15, 6.7). Clustering asks "who funded whom?", while cohort analysis asks "who *trades* together?". Many linked wallets share no visible funding but still move as one.
- A cohort can be **one entity** running many wallets, a **call group or alpha chat** whose members act on the same message, a **leader and its copy-bot followers**, a **KOL network** buying before coordinated posts, or **genuinely independent traders** who reached the same conclusion.
- The core measurements are **co-buy frequency** (how often two wallets buy the same token within a window), **lift** (how much more often than chance), **lead–lag** (who buys first, and by how long) and **co-sell** behaviour (do they also exit together?).
- The output is a cohort ID for every watchlist wallet. Your tracker and confluence rules then count *cohorts*, not wallets (→ 22.21, 22.26).

**What it's used for**
- **Fixing fake confluence.** Five "smart wallets" buying the same coin is meaningless if they are one person or one chat, and dangerous if they're one farmer.
- **Finding the leader.** If wallets B, C and D consistently buy 5–60 seconds after wallet A, A is the signal and the others are latency. Watch A, and drop the followers.
- **Spotting coordinated distribution early:** cohorts that entered together often exit together, and the first cohort member to sell is a warning for the rest (→ 22.28).
- **Detecting copy-bot crowding:** a growing cloud of wallets that buy seconds after your Tier 1 wallet means its trades are getting crowded, an early decay sign (→ 22.29).
- **Uncovering hidden insider networks** around launches, for defensive use: a cohort that repeatedly appears in the first minutes of tokens that later rug (→ 17.10, 17.13).

**How to use it**
1. **Collect events.** From your tracker log (→ 22.26), or by pulling the history of every watchlist wallet, build a table of (wallet, token, first-buy time, size) for the last 60–90 days. Include low-tier wallets; they often reveal the structure.
2. **Pick a co-buy window.** Start with 10 minutes for "acted on the same information" and 60 seconds for "same operator or a bot". Run both.
3. **Count pairwise co-buys:** for every pair of wallets, count the tokens both bought within the window, and record the signed lag (who was first, and by how many seconds).
4. **Correct for chance.** Popular tokens are bought by everyone. Compute **lift** = observed co-buys ÷ expected co-buys if the wallets were independent (for example, tokens bought by A × tokens bought by B ÷ all tokens in the dataset). Keep pairs with lift ≥ ~3 and at least ~5 co-buys.
5. **Test with a shuffle.** Randomly shift one wallet's buy times (or swap tokens between days) a few hundred times and recount. If the real co-buy count sits well above almost all shuffled counts, the link is unlikely to be chance.
6. **Build a graph.** Wallets are nodes; pairs that pass become edges, weighted by lift. Cohorts are the connected groups. Community detection such as Louvain (available in common graph libraries) splits large blobs into tighter groups.
7. **Label each cohort's type** using the fingerprints in the Expert notes: same-slot buys, identical sizes, consistent lags, shared funding, KOL posting times.
8. **Check co-selling.** Repeat steps 3–6 using first-sell times. Cohorts that co-buy *and* co-sell are almost certainly coordinated; co-buy-only cohorts may be independent traders who exit on their own.
9. **Assign cohort IDs in `watchlist.json`** and update the scorecard's independence factor (F7 in → 22.25).
10. **Re-run monthly.** Cohorts form, split and dissolve as chats break up, operators rotate wallets and copy bots switch targets.

**Illustrative lift sketch (Python, reads the `buys` table from the 22.26 tracker).** Crude by design, it shows the method rather than a finished tool.

```python
"""cohort_lift.py: ILLUSTRATIVE pairwise co-buy lift from your own tracker log."""
import sqlite3, itertools, collections, statistics

WINDOW_S = 600                     # co-buy window: 10 minutes
rows = sqlite3.connect("tracker.db").execute(
    "SELECT wallet, mint, MIN(ts) FROM buys GROUP BY wallet, mint").fetchall()

first = collections.defaultdict(dict)                  # mint -> {wallet: first buy time}
for wallet, mint, ts in rows:
    first[mint][wallet] = ts
n_tokens = len(first)
per_wallet = collections.Counter(w for buyers in first.values() for w in buyers)

co, lags = collections.Counter(), collections.defaultdict(list)
for buyers in first.values():
    for a, b in itertools.combinations(sorted(buyers), 2):
        lag = buyers[b] - buyers[a]                    # >0 means a bought first
        if abs(lag) <= WINDOW_S:
            co[(a, b)] += 1
            lags[(a, b)].append(lag)

for (a, b), k in co.most_common():
    expected = per_wallet[a] * per_wallet[b] / n_tokens   # overlap if independent (any time; conservative)
    lift = k / expected if expected else float("inf")
    if k >= 5 and lift >= 3:
        med = statistics.median(lags[(a, b)])
        print(f"{a[:4]}..{a[-4:]} ~ {b[:4]}..{b[-4:]}  co-buys={k}  lift={lift:.1f}  median lag={med:+.0f}s")
```

**Why it's good**
- It is the most direct fix for the most common copy-trading illusion: counting one crowd as many independent opinions.
- It often finds links that funding analysis misses, such as wallets funded through different CEX withdrawals but acting on the same chat message.
- Lead–lag tells you *whom* to watch, which cuts your watchlist and your latency at once.
- Co-sell patterns turn cohorts into an early-warning system for distribution.
- It uses data your tracker already collects, so the marginal cost is a script and an hour a month.

**Why it's bad / risks / limitations**
- **Correlation is not coordination.** In a hot meta, hundreds of unrelated traders buy the same trending coin within minutes. Without lift correction and shuffle tests you will "discover" cohorts that are just the market.
- **Small samples mislead.** Five co-buys among wallets that each trade 300 tokens a month is weak evidence; five among wallets that trade 15 is strong. Always look at lift, not raw counts.
- **The window choice changes the answer.** Too wide and everything links; too narrow and you miss chat-driven groups whose members react at human speed.
- **Coverage bias:** you only see cohorts among wallets you already watch. The leader may be a wallet outside your list.
- **Adversaries adapt.** Sophisticated operators add random delays, vary sizes and route through fresh wallets precisely to defeat this analysis (→ 22.12).
- **Labels are hypotheses.** "Same entity" versus "same chat" is often impossible to prove from chain data alone, so record your confidence.
- Graph tools make attractive pictures that feel more certain than the data behind them. Keep the numbers next to every edge.

**Expert notes**
- **Fingerprint: same entity.** Buys in the same slot or block, near-identical sizes or round-number ratios, shared funding a few hops back, identical priority-fee or tip settings, and the same trading hours. Treat it as one wallet.
- **Fingerprint: leader + copy bots.** Followers lag the leader by a tight, consistent few seconds; follower sizes are fixed or proportional; followers also mirror sells seconds later. Watch only the leader, and assume you are competing with those bots (→ 22.19).
- **Fingerprint: call group or alpha chat.** Lags spread over tens of seconds to a few minutes (human reaction time), sizes vary, there's often a public post or Telegram call shortly *after* the cohort entered, and funding is independent.
- **Fingerprint: KOL network.** Cohort buys cluster minutes to hours *before* public posts by linked accounts, and sells cluster during the post-driven volume spike (→ 22.13, 7.8).
- **Fingerprint: independent convergence.** Varied lags (minutes to hours), different sizes and styles, unrelated funding, no co-selling. This is the only kind that deserves full confluence credit.
- **Directional lift matters.** P(B buys within 10 min | A bought) can be high while P(A | B) is low. Asymmetry identifies leaders and followers more reliably than symmetric scores.
- **Normalise for token popularity.** Weight each co-buy by the inverse of how many watched wallets bought that token, so obscure shared picks count for more than a coin everyone bought.
- **Track cohort membership over time.** A Tier 1 wallet that suddenly joins a known KOL cohort has changed behaviour, even if its PnL looks the same (→ 22.29).
- **Co-buys with *your* wallet are worth checking too.** If a cluster of wallets reliably buys seconds after you, someone may be copying you (→ 22.30).

**Worked example (hypothetical, 90 days, 40 watched wallets, 3,100 buy events)**
- *Cohort C1 (5 wallets):* 38 shared tokens, 61% of them bought within 60 seconds, often the same slot; sizes cluster around 3.0 and 1.5 SOL; three are funded through one intermediary two hops back. Labelled **same entity, high confidence** and collapsed into one watchlist entry.
- *Cohort C2 (leader `4hTr…Qp9x` + 4 followers):* followers bought 6–25 seconds after the leader on about 70% of its buys and sold 10–40 seconds after its sells. Labelled **copy bots**. The followers are dropped; the leader stays, but its F4 copyability score falls because you're competing with bots.
- *Cohort C3 (3 wallets):* lift ~4, lags of 1–8 minutes, varied sizes, different funding, and a public alpha-channel post typically 3–15 minutes after the first buy. Labelled **call group, medium confidence**, counted as one vote in confluence.
- *Remaining 24 wallets:* no pair passes lift ≥ 3 with 5+ co-buys, so they're provisionally **independent**.
- *Effect:* a token earlier reported as "7 smart wallets buying" turns out to be C1 (4 wallets) + C3 (2 wallets) + one independent, which is **three votes, not seven**. Your confluence rule (→ 22.21) needed four independent votes, so it is a pass.
- *Bonus finding:* C1's members sold within the same two minutes on 9 of their 12 losing trades, so a C1 sell is now routed as a high-priority defensive alert for anything you hold.

**Related**
→ 6.7 Bubblemaps & clusters · → 10.7 Bundle forensics · → 17.13 Cluster analysis · → 22.15 Wallet clustering · → 22.21 Confluence · → 22.22 Follower farming · → 22.26 Tracker

---

## 22.28 — Reading intent: accumulation, distribution & rotation

**Level:** 🔴 Expert

**What it is**
- **Reading intent** means inferring what a wallet is *trying* to do from the shape of its flows over time, rather than reacting to single buy or sell alerts.
- **Accumulation** is building a position deliberately, usually in pieces, often on weakness, sometimes across several wallets to hide its size.
- **Distribution** is unloading a position into other people's buying, usually in pieces, often into strength, and often disguised by transfers to fresh wallets first.
- **Rotation** is moving capital from one place to another: from token A to token B, from one meta to the next, from one chain to another, or from tokens into SOL/stablecoins (risk-off).
- Intent is always an **inference with a confidence level**, never a fact. The same on-chain pattern can have innocent explanations, and you see only the on-chain part of anyone's book.

| Pattern on-chain | Likely intent | Innocent alternatives | What to check |
|---|---|---|---|
| Repeated buys on red candles, position growing while price is flat | Accumulation | DCA bot; averaging down a loser | Size pattern; does it also buy green? Total size vs its bankroll |
| Many small sells into green candles and volume spikes | Distribution into strength | Normal laddered take-profit | Share of position sold; speed; whether it re-buys |
| Tokens moved to several fresh wallets, which then sell | Disguised distribution | Moving to cold storage or a new trading wallet | Do the recipients sell within hours? Funding links (→ 22.15) |
| Tokens or SOL sent to a CEX deposit address | Cash-out or selling on a CEX order book | Paying taxes, moving to a CEX listing for liquidity | Entity labels (Arkham-style ⏳); size vs holding |
| Sell token A, buy token B within minutes | Rotation | Rebalancing; tax-loss selling | Is it repeated across a cohort? Same meta or a new one? |
| Large swaps into stablecoins across several wallets | Risk-off rotation | Paying expenses; year-end tax planning | Cohort-wide or one wallet? Market context |
| LP added or removed by a holder | Liquidity management, or preparing an exit | Fee farming | Who added it; is it the dev or an insider? (→ 17.7) |

**What it's used for**
- **Defence first.** Seeing Tier 1 wallets, insiders or a KOL cohort *distributing* a coin you hold is often the most valuable signal wallet tracking ever gives you (→ 6.14).
- **Telling a test buy from conviction:** one small buy is a probe; a series of buys taking the position to a meaningful share of the wallet's bankroll is conviction.
- **Timing your own exits:** if the wallet that got you into a trade is laddering out, you can ladder out alongside it rather than waiting for the full dump (→ 22.20).
- **Spotting meta rotation early:** when several independent good wallets sell one meta and start buying another, that is often visible before social media notices (→ 8.13, 18.21).
- **Avoiding traps:** "smart money accumulating" on a chart is a classic bait narrative. Proper intent reading often reveals the "accumulator" is one wallet recycling tokens between its own addresses (→ 9.8).

**How to use it**
1. **Rebuild the position timeline** for the wallet in that token: every buy, sell, transfer in and transfer out, with time, size, price and cumulative position.
2. **Compute position as a share of the wallet's total holdings** (in SOL terms). A 2% position and a 40% position say very different things about conviction.
3. **Classify each action against price:** buying red or green, selling red or green, and how quickly after the previous action.
4. **Follow every outbound token transfer** one or two hops. If recipients are fresh wallets that sell within hours, count those sells as the original wallet's sells.
5. **Check for CEX deposit addresses** among recipients, using explorer and entity labels ⏳, while remembering labels can be wrong or missing.
6. **Look across the cohort** (→ 22.27). One wallet trimming is noise; a whole cohort trimming within an hour is a signal.
7. **Write the intent call with a confidence level and the evidence:** for example, "distribution, medium confidence: sold 45% of the position in 9 sells into the last two green hours; 20% moved to 2 fresh wallets that sold".
8. **Map it to an action you decided in advance:** accumulation by a Tier 1 wallet might allow a re-entry review; distribution by your source wallet triggers your exit ladder; distribution by insiders triggers your rug exit protocol (→ 17.28).
9. **Log the call and check it later.** Was the "accumulation" followed by a run, or by a dump? This calibrates your intent reading over time.

**Why it's good**
- It turns a stream of disconnected alerts into a story you can act on, which is how experienced traders actually use wallet data.
- Distribution signals are often visible on-chain before the chart breaks, especially when insiders use transfers to fresh wallets.
- It reduces bait risk: one visible buy means little until you see what the wallet does next.
- Rotation tracking across many good wallets is one of the few ways to see a meta shift while it's happening.
- It works with data you already log; the skill is in interpretation rather than tooling.

**Why it's bad / risks / limitations**
- **You see only the on-chain part.** A wallet may be hedged with perps on a CEX, own more of the token in wallets you haven't linked, or be trading a basket where this coin is a small piece.
- **Transfers are ambiguous.** Moving tokens to a fresh wallet can be security hygiene or opsec, not distribution (→ 22.30).
- **Hindsight bias:** after a dump, every earlier sell looks like obvious distribution. Judge your calls by what you wrote *at the time*, not by what you remember thinking.
- **Adversaries design fake intent:** visible accumulation from a public wallet while a hidden wallet sells is a known bait pattern (→ 22.22).
- **Lagging by nature.** By the time a pattern is clear (five sells, not one), part of the move has happened.
- **Entity labels are imperfect.** A "CEX deposit" tag can be wrong, and many exchange flows go through intermediate wallets that aren't labelled.
- **Speed constraints:** fast-moving coins give you minutes, not hours, so intent reading works better on slower positions held for hours or days.

**Expert notes**
- **Track realised vs remaining position, not individual transactions.** "Sold 60% of the position, still holds 40%" is far more informative than "sold 12 SOL".
- **Selling into strength vs into weakness:** professionals mostly sell into green candles and volume spikes; panicked or rugging insiders often sell into red, all at once. The first is normal profit-taking, the second an alarm.
- **Watch the re-buy.** A good trader who trims and then re-buys lower is managing a position; one who trims and never returns is exiting.
- **Transfers before sells are a classic insider tell.** Splitting a bag across 5–20 fresh wallets before selling is designed to hide distribution from holder lists and trackers (→ 17.13, 20.5).
- **Rotation into SOL or stablecoins across many independent Tier 1 wallets** is a market-regime signal, not a single-coin one. Consider reducing overall exposure (→ 7.4).
- **Meta rotation fingerprint:** several independent wallets exit tokens of one narrative and enter tokens of a new narrative within a day or two. Track the *category* of tokens bought, not only the tokens.
- **Pair intent with liquidity.** Distribution into a deep pool can take days and is survivable; the same distribution into a thin pool can halve the price in minutes (→ 18.29).
- **Bankroll-relative size beats absolute size.** A whale's 50 SOL buy may be a 0.5% probe; a small trader's 5 SOL buy may be a 30% conviction bet.
- **Keep an "intent ledger" for held positions:** one line per relevant wallet (accumulating, holding, trimming, exited), updated by your tracker. It makes exit decisions far calmer.
- **Look for asymmetry between words and wallets.** A KOL posting "still holding, not selling" while linked wallets distribute is among the strongest negative signals available (→ 22.13).

**Worked example (hypothetical)**
- *Setup:* you hold $GRUB after a Tier 1 wallet `3mVb…Kw7e` bought it. Its position: 42 SOL in 6 buys over 3 hours, about 12% of its holdings, mostly on red 5-minute candles. **Call: accumulation, high confidence.**
- *Day 2:* it sells 15% of the position across three sells during a green spike, then re-buys half of that on the next pullback. **Call: active management, still holding.** No action for you.
- *Day 3:* it sends 35% of its remaining $GRUB to two fresh wallets. Within 90 minutes both sell into a volume spike. The original wallet also sells another 30% into green. Cohort check: 2 of the 3 other Tier 1 wallets in $GRUB trim within the same hour.
- *Call:* **distribution, medium-high confidence** (disguised transfers, cohort-wide, selling into strength).
- *Action:* your plan said "if the source wallet and most Tier 1 holders distribute, sell 50% and trail the rest", so you do. The coin later fell around 45% from that point; you note in your journal that the transfer-then-sell pattern was the earliest reliable tell.
- *Counterfactual:* had the transfers gone to a hardware-wallet-style address that never sold, the right call would have been "custody move, no signal", which is why you follow transfers before judging.

**Related**
→ 6.14 Smart-money tools · → 7.9 Whales & insiders · → 8.13 Narrative rotation · → 17.28 Exit protocols · → 20.5 Dev & insider-wallet signals · → 20.14 Smart-money signals · → 22.20 Mirroring exits · → 22.27 Cohorts

---

## 22.29 — Wallet decay: when a good wallet stops being good

**Level:** 🔴 Expert

**What it is**
- **Wallet decay** is the decline in how useful a wallet is *to you*: its own performance falls, or it stays profitable but becomes impossible to copy profitably.
- It is the wallet-tracking version of **alpha decay**: any edge that becomes widely known and copied tends to shrink, because copiers move the price before and after the original trader.
- Decay has several distinct causes, and the cure differs for each: crowding, regime change, luck running out, lost information, the owner changing wallets or style, bankroll growth, or the wallet being sold or compromised.
- Detection compares **recent behaviour with the wallet's own baseline**, both performance (PnL, profit factor, capture ratio) and fingerprint (size, hold time, venues, hours, cohort).
- The response is a written process: watch, probation, demotion, retirement. It shouldn't be an emotional "it's just a bad week, keep copying".

| Decay cause | What it looks like | Typical response |
|---|---|---|
| Crowding by copiers | Its own PnL holds up, but your fill gap and capture ratio worsen; growing follower cohorts (→ 22.27) | Demote to alert-only; copy only slower setups |
| Regime or meta change | Losses concentrated in one launchpad, chain or meta that has gone cold | Probation; re-score after the regime settles |
| Luck regressing | Early stats were great on a small sample, now converging to average | Demote; this is what shrinkage (→ 22.25) anticipates |
| Lost information edge | Was early to many launches, now buys at the same time as everyone else | Retire (and question whether the old edge was insider access → 22.12) |
| Owner moved on | Activity falls, funds move out to fresh wallets | Retire; optionally research the destination (respecting → 22.31) |
| Style change / bankroll growth | Sizes up 5–10x, moves to bigger caps or longer holds | Re-score F4 and F9; may still be useful, differently |
| Sold, shared or compromised | Sudden change in hours, venues, priority-fee settings; strange approvals or drains | Retire immediately |

**What it's used for**
- Stopping you from copying a wallet for months after its edge has gone, which is how many copy traders give back their early gains.
- Separating a normal losing streak (which every good trader has) from a structural break.
- Keeping your watchlist small and current, as the review cycle in → 22.16 intends.
- Revealing whether your copying is part of the problem: if *you* and many others are crowding a wallet, the decay is partly self-inflicted.
- Learning about edge itself: the reasons wallets decay teach you which kinds of edge are durable.

**How to use it**
1. **Store a baseline for every wallet at onboarding:** profit factor, ex-top-3 PnL, median hold, median size, venues, active hours, cohort membership and your capture ratio during probation.
2. **Compute rolling metrics** weekly over a 30-day window (or the last 30 trades, whichever is larger) and compare each with the baseline.
3. **Check performance triggers:** rolling profit factor below ~1.2, rolling drawdown beyond its historical maximum, or your capture ratio below ~0.5 for 20+ copied trades (→ 22.24).
4. **Check fingerprint triggers:** median size changes more than ~3x, median hold changes more than ~3x, a new main chain or venue, a different active-hours pattern, or new cohort ties.
5. **Check crowding triggers:** average fill gap at your alert time rising month over month, or a growing cloud of wallets buying seconds after it.
6. **Apply the ladder:** any one trigger = **watch** (flag it, no change); two triggers or one severe = **probation** (alert-only, no copying, 2–4 weeks); probation fails = **demote** a tier or **retire**.
7. **Retire, don't delete.** Keep retired wallets in the log with the date and reason, so later analysis isn't survivorship-biased and you can spot a wallet that recovers.
8. **Write a one-line post-mortem** for each retirement: which trigger fired first, how much copying it cost after that point, and what you'll watch for next time.

**Why it's good**
- It replaces "hope it comes back" with rules decided while you were calm.
- Fingerprint checks catch some decay **before** it shows up in PnL, for example a sudden change of hours or settings that suggests a new operator.
- Measuring your own capture ratio over time separates "the wallet got worse" from "copying it got worse", which call for different responses.
- Retirement post-mortems sharpen your onboarding: the wallets that decay fastest often share features you can screen for.
- A steady flow of retirements keeps you sourcing new wallets, which is healthier than depending on one or two.

**Why it's bad / risks / limitations**
- **Variance mimics decay.** Meme trading is power-law: a good wallet can go eight weeks without a big winner. Strict triggers will retire some wallets just before their next runner.
- **Loose triggers are worse.** They keep you copying a dead edge, and the cost compounds quietly.
- **Small samples on both sides:** a 30-trade window is noisy, and the baseline itself was often built on a small sample.
- **Survivorship in your own records:** if you only re-score active wallets, retired wallets vanish from your stats and your "average wallet" looks better than it was.
- **You can't see the cause directly.** "Lost information edge" versus "bad run" is usually a judgement call.
- **Following a wallet's new address** after it rotates can cross from analysis into tracking a person, so be careful about ethics and privacy (→ 22.31).

**Expert notes**
- **Crowding is the most common decay in copy trading.** Wallets that top public leaderboards attract copy bots and followers, which raises everyone's latency tax. The wallet's own numbers can look fine while yours fall apart.
- **Watch the fill-gap trend.** Your tracker's "price now vs their fill" figure (→ 22.26), averaged per month, is a direct, cheap crowding gauge.
- **Use a cumulative-sum (CUSUM-style) chart of per-trade returns** against the baseline expectancy. A persistent downward drift is more meaningful than any single bad week.
- **Regime-tag every trade** (hot vs cold market, launchpad, meta). If losses cluster in one regime, the wallet may be fine in others; re-score per regime rather than retiring.
- **Profitable wallets grow.** A trader who was buying 2 SOL positions at $50k market cap and now buys 50 SOL positions at $2M has changed strategy; your old copy settings are probably wrong for the new style.
- **Abrupt fingerprint changes are a security tell.** New priority-fee settings, new hours and new venues overnight can mean a sold, shared or compromised wallet. Retire first, ask questions later.
- **Edges built on access decay hardest.** Wallets that were consistently first into launches often had launch-adjacent information; when that access ends, so does the edge, sometimes overnight (→ 22.12).
- **Decay is also a reason to rotate *your* sources.** Keep a pipeline of Tier 3 wallets in shadow-tracking so a retirement doesn't leave you with nothing to follow.
- **Measure "life expectancy"** in your own records: how many weeks do your Tier 1 wallets typically stay Tier 1? That number sets how often you need to source new ones.

**Worked example (hypothetical)**
- *Wallet `5pLc…Yu4n`*, onboarded in June as Tier 1 (score 82). Baseline: profit factor 2.6, median hold 2.4 h, median size 9 SOL, your probation capture ratio 0.71.
- *September check:* its own rolling profit factor is still 2.2, so it looks fine on a leaderboard. But your capture ratio over the last 24 copies is 0.38, and the average fill gap at alert time rose from +6% in June to +19%.
- *Cohort re-run:* 11 new wallets now buy within 3–15 seconds of it on most trades. **Diagnosis: crowding.**
- *Action:* demoted to Tier 2 (alert-only), with copying allowed only on entries where the fill gap is under 8%. Estimated cost of having copied it for August–September: around a third of the gains it produced for you in June–July.
- *November:* it sends 80% of its SOL to fresh addresses and goes quiet. **Retired** with reason "owner rotated". You note it in the log and do not try to identify the person behind it.
- *Lesson logged:* "crowding showed up in fill gap about six weeks before it showed in my PnL; add fill-gap trend to the weekly review."

**Related**
→ 8.16 Journaling · → 14.6 Sunk cost · → 18.30 Backtesting · → 22.11 Vetting · → 22.16 Review cycles · → 22.19 Latency · → 22.24 Measuring results · → 22.25 Scoring

---

## 22.30 — Privacy & opsec: being tracked yourself

**Level:** 🔴 Expert

**What it is**
- Everything in this section works on **your** wallets too. If you trade well, or simply trade visibly, other people's trackers will label, score and copy you, and some will try to profit from you.
- **Opsec** (operational security) means controlling what your on-chain activity reveals: your strategy, your size, your other wallets and, worst of all, your real identity.
- The threats range from mild to serious: copiers crowding your entries, bots front-running your known patterns, scammers targeting you with tailored phishing, and, in rare but real cases, people with large visible holdings being targeted offline.
- Opsec is about **privacy, not concealment from the law.** In the UK you still owe HMRC full records of every wallet and every disposal (→ 12.2, 12.5), and exchanges still apply KYC and AML checks (→ 12.9).
- The goal is a sensible separation of identities and wallets, not paranoia. Most traders need a few habits, not a spy manual.

**What it's used for**
- Keeping your edge yours: if your best wallet is on a public leaderboard, copiers will raise your entry prices, as described in → 22.19 from the other side.
- Stopping bait and front-running aimed at you: once people know your patterns, they can position before you or design tokens to attract you.
- Reducing scam targeting: visible large balances attract address-poisoning, fake airdrops and tailored phishing (→ 2.11, 2.12, 2.13).
- Protecting your physical safety and your family's privacy by keeping your name, face and location away from your wallets.
- Avoiding legal and reputational trouble from what you post: PnL screenshots, calls and wallet reveals can create promotion or disclosure issues (→ 21.31, 22.31).

**How to use it**
1. **Use a wallet architecture** (→ 2.8): a vault wallet that never trades, separate trading wallets, and burners for new or untrusted sites. Never let the vault interact with meme coins directly.
2. **Separate your public identity from your wallets.** Don't attach a name service domain (.sol, ENS) that's linked to your identity to trading wallets, and don't use NFTs you're known for as a public profile picture tied to them.
3. **Don't post wallet addresses**, transaction links or uncropped PnL cards. Many PnL cards and terminal screenshots show addresses, exact sizes or times that let anyone find the wallet ⏳.
4. **Delay what you share.** If you post trades at all, post after you've exited, without exact times or sizes.
5. **Rotate trading wallets periodically**, especially after a wallet becomes visible on leaderboards, and fund new ones in ways that don't link straight back to your vault in one hop.
6. **Keep your records complete as you rotate.** Every wallet goes into your tax records and crypto-tax software (→ 12.5, 12.6). Rotation must never mean "lost track for HMRC".
7. **Check whether you're being copied:** run the cohort method (→ 22.27) on your own trades. A cluster of wallets buying seconds after you on most trades is a copy cohort.
8. **Harden your accounts:** hardware wallet for the vault, unique email for crypto services, app-based 2FA rather than SMS, and SIM-swap protection with your mobile provider (→ 2.14).
9. **Limit offline exposure:** don't discuss holdings in public places or with people you don't know, and be cautious about attending events where you're known as "the wallet that made X".

**Why it's good**
- It preserves your own fills: fewer copiers on your wallets means less latency tax on your own entries.
- It shrinks your attack surface for phishing, drainers and social engineering, which are where most individual losses actually happen (→ 9.1).
- Separation limits the blast radius: a drained burner costs a little, while a drained vault can cost everything.
- Habits are cheap once set up; the cost is a little friction per trade.
- Disciplined records across rotated wallets make tax reporting easier, not harder.

**Why it's bad / risks / limitations**
- **Perfect privacy on a public chain is not realistic.** Funding links, timing, sizes and venue habits can re-link wallets for a determined analyst (→ 22.15, 22.27).
- **Over-rotation creates its own risks:** more wallets mean more keys to secure, more records to keep and more chances to send funds to the wrong place.
- **Mixers and privacy tools carry legal and practical risk.** Exchanges may freeze or close accounts that receive funds from mixers, and sanctions treatment of specific mixers has changed over time ⏳. For a UK trader this is generally a bad trade-off.
- **Bots and terminals can see your trades.** Telegram bots and many terminals generate and may hold your trading wallet keys (→ 23.4), so the service operator can see everything those wallets do.
- **Your CEX knows who you are.** Withdrawals from a KYC'd exchange link wallets to your identity in the exchange's records, which is normal and lawful, but it means the exchange and authorities can connect them.
- **Opsec can slide into deception.** Using hidden wallets to sell while publicly claiming to hold, or to dump on people who follow you, is not opsec; it is the farming behaviour described in → 22.22.

**Expert notes**
- **The single biggest leak is self-inflicted:** posting PnL screenshots or "look at this entry" tweets. Analysts can often match an exact buy size and minute to a wallet in seconds.
- **Funding hops matter more than wallet count.** Ten wallets all funded directly from one vault are one cluster to any analyst. Funding via a CEX withdrawal to each wallet breaks the *public* link (though not the exchange's own records).
- **Vary your fingerprint** if you're being copied: priority-fee settings, trade sizes and active hours are all used to re-identify rotated wallets.
- **Dust and "tracking tokens":** unsolicited tokens or tiny transfers to your wallet can be marketing, phishing bait or attempts to probe activity. Don't interact with them (→ 2.13).
- **Address poisoning targets visible wallets.** Lookalike addresses appear in your history hoping you copy the wrong one. Always verify full addresses from your own saved book (→ 2.12).
- **Physical-security risk is real, if rare.** Violent "wrench attack" robberies and extortion targeting people known to hold crypto have been reported in several countries. Keeping identity and holdings separate is the main defence.
- **Watch what your tools see.** Hosted trackers know your watchlist; copy bots know your settings; browser extensions can read pages you visit. Minimise what each service can learn (→ 2.15).
- **Don't confuse privacy with immunity.** Hiding wallets doesn't change your legal obligations, and law enforcement can obtain exchange and provider records through lawful process.
- **Being copied can be turned into information.** If a copy cohort reliably follows you, your own fill gaps will show it; that's a reason to rotate, not to bait them (baiting followers is the farming you'd be condemning in others).

**Worked example (hypothetical)**
- *Situation:* your trading wallet `8qZe…Mn3r` has a strong three months and appears on a public PnL leaderboard ⏳. Within two weeks your average fill gap on entries rises, and a cohort check shows 7 wallets buying within 2–10 seconds of you on most trades.
- *Leak audit:* you find two old posts with uncropped PnL cards showing exact sizes and times, and the wallet was funded directly from your vault in one hop.
- *Fix:* delete the posts where possible, open a new trading wallet funded by a fresh CEX withdrawal, change priority-fee presets and typical sizes, and move the vault's remaining funds to a new hardware-wallet address.
- *Records:* add both new wallets to your tax software the same day, with a note linking the transfers, so your CGT records stay complete (→ 12.5).
- *Result:* after a month the copy cohort is gone from your new wallet's trades and your average fill gap is back near earlier levels. The old wallet is retired with a note in your own log.

**Related**
→ 2.8 Wallet architecture · → 2.12 Address poisoning · → 2.14 SIM swaps & 2FA · → 12.5 Record-keeping · → 12.9 KYC/AML · → 22.2 Why wallets are public · → 22.27 Cohort analysis · → 23.4 Bot custody risk

---

## 22.31 — Ethics & law: public data, insider dealing & doxxing ⏳

**Level:** 🔴 Expert

**What it is**
- The ethical and legal limits of wallet tracking and copy trading. Blockchain data is public, but **what you do with it** (combining it, publishing it, acting on it) can still be unethical or unlawful.
- Three areas matter most for a UK trader: **personal data and privacy**, **harassment and doxxing**, and **market abuse** (insider dealing and manipulation), plus the overlapping rules on **financial promotions** and **fraud**.
- UK law on cryptoasset market abuse is changing: a dedicated FCA cryptoasset regime with its own market-abuse rules is planned and, at the time of writing, expected to start around **October 2027** ⏳ (→ 12.8). Check the FCA and HM Treasury before relying on any of this.
- This topic is **general information, not legal advice.** If you run a public tracking service, a paid signals group or anything involving other people's money or identities, take professional advice.

**What it's used for**
- Knowing where tracking stops being analysis and starts being surveillance of a person.
- Avoiding offences and civil liability while researching, posting and sharing wallet data.
- Recognising when "copying a wallet" could amount to trading on inside information, or helping someone else to.
- Staying on the right side of promotion rules if you share trades, wallets or calls publicly (→ 21.31).
- Holding yourself to the same standard you expect from others: no farming, no bait, no undisclosed shilling.

**How to use it**
1. **Analyse wallets, not people.** Keep your notes about addresses and behaviour. Don't try to attach names, faces, employers or locations to wallets unless there's a clear, lawful public-interest reason (for example, a well-documented public figure's own disclosed wallet).
2. **Don't publish compiled profiles of identifiable private individuals.** Under UK GDPR and the Data Protection Act 2018, a wallet address linked to an identifiable person can be personal data, and publishing profiles generally falls outside the "purely personal or household" exemption ⏳.
3. **Never harass, threaten or pile on.** Repeatedly contacting, tagging or publicly targeting someone over their wallet activity can amount to harassment (Protection from Harassment Act 1997) or communications offences ⏳.
4. **Never access anything you're not authorised to.** Guessing passwords, using leaked databases or social-engineering a provider to unmask a wallet risks offences under the Computer Misuse Act 1990 and data-protection law.
5. **Ask the "inside information" question before copying a wallet you suspect is an insider:** do you know something specific and non-public (a listing, a partnership, a launch) and are you trading because of it? If yes, stop and take advice. Rules differ by jurisdiction and asset ⏳.
6. **Don't run or join schemes that trade against followers:** buying before you alert subscribers and selling into their buying (scalping) is the farming you are trying to avoid, and it can amount to fraud or market manipulation (→ 12.8, 22.22).
7. **If you share calls, wallets or trades publicly, check promotion rules.** UK cryptoasset financial promotions must generally be made or approved by an authorised or registered firm, with prescribed risk warnings ⏳ (→ 21.31, 12.11).
8. **Disclose your own positions** when you discuss a coin publicly, and never present a curated or bait wallet as your genuine record.
9. **Keep records** of your research, decisions and trades. They help with tax (→ 12.2) and show good faith if anyone later questions your trading.

**Why it's good**
- It protects the people behind wallets, most of whom are ordinary traders with a right to privacy.
- It protects you from legal exposure that could cost far more than any copied trade could earn.
- Ethical limits keep the useful parts of wallet tracking (defence, research, accountability for KOLs) from being lost to harassment and scams.
- Clear personal rules make borderline situations easier: if you've already decided you won't unmask people, a bounty or a leaked dataset isn't a temptation.

**Why it's bad / risks / limitations**
- **The law is unsettled and differs by country.** What's lawful in one jurisdiction may not be in another, and crypto-specific regimes are still arriving ⏳.
- **"Public" is not a defence for everything.** Combining public data points into a profile of a person can create privacy, harassment or defamation exposure that no single data point would.
- **Labels can be wrong.** Publicly accusing a wallet (and by extension a person) of insider dealing or rugging on weak evidence can be defamatory and can direct abuse at the wrong person.
- **De-anonymisation markets exist.** Some analytics platforms have run bounty systems that pay for linking wallets to identities (Arkham's "Intel Exchange" is one example ⏳). Participating raises real ethical and legal questions about the people being identified.
- **Enforcement is patchy,** which tempts people to treat grey areas as safe. Cases are brought years later, and a lack of current enforcement is not permission.

**Expert notes**
- **UK insider dealing (Criminal Justice Act 1993, Part V)** applies to defined securities; most meme coins are unlikely to fall within it, and UK MAR covers financial instruments on regulated venues, which most meme coins are not ⏳. That gap is what the planned cryptoasset market-abuse regime is meant to close (→ 12.8).
- **Fraud and money-laundering law apply regardless of asset type.** Running bait wallets with cooked PnL to attract copiers, or lying about holdings to pump a coin, can be fraud by false representation under the Fraud Act 2006, and its proceeds can engage the Proceeds of Crime Act 2002 (→ 12.8).
- **EU:** MiCA Title VI prohibits insider dealing, unlawful disclosure and market manipulation for crypto-assets admitted to trading on EU platforms, and applies to UK residents' conduct in those markets in some circumstances ⏳.
- **US:** prosecutors have treated trading ahead of a platform's own token listings or featured items as wire fraud or insider trading, with outcomes that have varied on appeal ⏳ (→ 12.8). Copying a wallet you *know* belongs to such an insider is not a safe harbour.
- **Copying public trades is generally not insider dealing in itself:** you're acting on public on-chain information. The risk arises when you have the *non-public* information behind the trade, for example because someone in a private group told you why the wallet is buying.
- **Data protection applies to services, not only individuals.** If you build a public tracker or a paid wallet-intelligence feed that names people, you may be a data controller with duties under UK GDPR, which is a reason for advice before launch ⏳.
- **Doxxing has no single offence in England and Wales,** but the conduct can fall under harassment, stalking, communications or data-protection law, and platforms' terms usually ban it outright ⏳.
- **Online Safety Act 2023** duties sit mainly with platforms, but it also created individual communications offences such as threatening communications ⏳. Don't post threats or knowingly false claims about wallet owners.
- **Sanctions:** some addresses are on UK (OFSI) and US (OFAC) sanctions lists. Interacting with them can be an offence; most terminals and exchanges screen for them, but not all ⏳.
- **Tax is not optional because data is public.** Profits from copy trading are taxable like any other; HMRC treats each disposal, including token-to-token swaps, as a CGT event, and frequent trading may in some cases be treated as income ⏳ (→ 12.2).

**Worked example (hypothetical)**
- *Situation:* you discover through funding analysis that the wallet `6tRw…Hc8s`, a big holder of a coin you're researching, links to the dev team's deployer. An online group offers a bounty to "find out who's behind it".
- *Ethical path:* you treat it as a **defensive** signal (insider-held supply → 22.28, 17.12), you reduce or avoid the position, and you note the link in your own log.
- *What you don't do:* you don't try to find the person's name, you don't post the link alongside guesses about someone's identity, and you don't join the bounty.
- *If you post at all:* you share the on-chain facts (the funding path, the supply percentage) without accusations about a named individual, and you disclose whether you hold the coin.
- *Inside-information check:* a friend in a private chat says "this wallet is the team buying before a CEX listing next week". You now hold specific, non-public information; the safe course is not to trade on it, and to take advice if you're unsure ⏳.

**Related**
→ 12.2 UK tax · → 12.7 Regulators' view · → 12.8 Market manipulation & insider-trading law · → 12.11 Legal risk for promoters/KOLs · → 21.31 Promotion & finfluencer rules · → 22.2 Why wallets are public · → 22.22 Follower farming

---

## 22.32 — The master wallet-tracking & copy-trading protocol (full SOP)

**Level:** 🔴 Expert

**What it is**
- One written **standard operating procedure** covering the whole lifecycle: finding a wallet → vetting and scoring it → onboarding it → triaging its alerts → deciding, sizing and executing a copy → managing and closing the trade → journaling, attributing and reviewing it.
- It pulls together all of Section 22 (and the rug and discovery protocols it depends on, → 17.32, 18.32) into a sequence you can follow tired, excited or bored.
- It assumes a **research-first** stance: wallet activity is a *lead* that starts your own checks, and copying is a capped, measured tactic inside a wider bankroll plan (→ 14.9).
- It has hard stops. At several points the correct output is "drop the wallet", "ignore the alert" or "exit now", and the SOP makes those outcomes normal rather than painful.
- Print the checklist version (see the Quick-reference card) and keep it next to your screen.

**What it's used for**
- Making every copied trade traceable back to a scored wallet, a specific alert, a passed token gate and a written plan.
- Preventing the classic failure chain: leaderboard → blind copy → buy the top → hold while the wallet exits → "it was smart money".
- Keeping wallet, token and position risk separate: a great wallet doesn't make a bad token safe, and a safe token doesn't justify an oversized copy.
- Producing the data you need to answer the only question that matters: **is copying actually making me money after latency, fees and tax?** (→ 22.24)
- Giving you a clear process for winding down: if the numbers say copying doesn't work for you, the SOP ends with you using wallets for research only.

**How to use it — the protocol**

*Phase 0 — Foundations (once, then quarterly)*
1. **Set the budget.** Copy trading gets a fixed slice of your risk capital (for example, no more than 10–20% of your meme bankroll), and a maximum loss per month at which copying pauses (→ 14.9, 22.23).
2. **Set up the wallets:** vault (never copies), copy-trading wallet(s) holding only the copy budget, and a burner for unknown sites (→ 2.8). If a bot holds keys, assume total loss is possible (→ 23.4).
3. **Set up the tooling:** your tracker or a hosted tracker (→ 22.26, 22.5), a market data view (→ 6.2), token-safety checkers (→ 6.5) and a journal template (→ 8.16).
4. **Write your rules down:** tier thresholds (→ 22.25), confluence rule (→ 22.21), max fill gap, position caps, exit plan and decay triggers (→ 22.29).

*Phase 1 — Find (weekly)*
5. **Source candidates** from leaderboards, top-trader lists, early buyers of past runners and your own tracker's low-tier logs (→ 22.9, 22.10). Aim for a steady trickle, such as 5–15 new candidates a week, not hundreds.
6. **Pre-screen in two minutes:** discard obvious bots, wallets under ~45 days old and wallets whose PnL is mostly unrealised (→ 22.11, 22.14).

*Phase 2 — Vet & score (per wallet)*
7. **Run the wallet gate W1–W7** (→ 22.25). Log the reason code for every fail, and add informative fails (insiders, snipers) to the defensive intel list.
8. **Rebuild realised PnL in native-coin terms,** compute ex-top-3 PnL, profit factor and hold times, and run the latency replay at your realistic delay.
9. **Check clusters and cohorts** (→ 22.15, 22.27). Assign a cohort ID, or collapse same-entity wallets into one entry.
10. **Score F1–F9, apply penalties and assign a tier.** Write the evidence beside each rating.

*Phase 3 — Onboard (per wallet)*
11. **Add it to the watchlist** with label, tier, cohort, date and baseline metrics (→ 22.16).
12. **Configure alerts by tier:** Tier 1 to your phone, Tier 2 to a quiet channel, Tier 3 logged only. Add sell alerts for any wallet relevant to coins you hold.
13. **Probation:** 2–4 weeks of paper copies (record the price you *would* have got at your real latency) before any money follows it.

*Phase 4 — Alert triage (per alert, target ≤ 60 seconds)*
14. **Who?** Tier, cohort, recent decay flags. Tier 3, or a flagged wallet → log and stop.
15. **What size?** Compare the buy with the wallet's median size. A tiny buy from a big wallet is a probe, or bait; don't treat it as conviction.
16. **How late?** Check the fill gap (price now vs its fill). Above your maximum (for example +15% for normal pools, less for thin ones) → stop. Chasing is the main way copiers lose (→ 22.19).
17. **How many independent votes?** Count distinct cohorts, not wallets (→ 22.21, 22.27).
18. **Is it a trap pattern?** Fresh token, KOL cohort, follower-farming history, or a wallet that sells within minutes → stop (→ 22.22).

*Phase 5 — Token gate (per surviving alert, a few minutes)*
19. **Run the full token safety gate** (→ 17.32 / 18.25 gate): contract address, authorities, LP, honeypot test, holder concentration, bundles, dev history, exit feasibility. Any fail → stop, regardless of who bought.
20. **Check liquidity against your size:** your position should be no more than ~1–2% of the pool's quote reserve (→ 18.29).

*Phase 6 — Decide, size & execute*
21. **Size by rules:** wallet tier sets the cap, token score adjusts within it, and the result never exceeds your per-trade maximum (→ 8.2, 22.18, 22.23).
22. **Write the plan before clicking:** entry, invalidation (where you're wrong), take-profit ladder, time stop, and which wallet events trigger action (source wallet distributing, insiders selling).
23. **Execute** with sensible slippage and priority-fee settings, MEV protection where available, and a manual or capped automated route (→ 5.8, 5.9, 5.10, 22.18).
24. **Record immediately:** your fill, the wallet's fill, the gap, time from wallet buy to your buy, fees paid.

*Phase 7 — Manage*
25. **Manage your own exits; don't just mirror.** Follow your ladder; treat the source wallet's sells as inputs, not commands (→ 22.20).
26. **Keep an intent ledger** for the coin: source wallet, other tiered holders, insiders, each marked accumulating / holding / trimming / exited (→ 22.28).
27. **Act on pre-agreed triggers:** source wallet distributing → trim per plan; insider or dev distribution, or a gate item changing (LP unlock, authority change) → run the rug exit protocol (→ 17.28).
28. **Respect the time stop:** if nothing happens within your planned window, exit and free the capital.

*Phase 8 — Close & review*
29. **Close the trade fully** (or leave only a deliberately sized moonbag, → 8.6) and record exit fills, fees and the wallet's own exit for comparison.
30. **Attribute the result:** your return vs the wallet's on the same token, split into entry gap, exit gap and fees, then update that wallet's capture ratio (→ 22.24).
31. **Journal the lessons:** was the alert triage right, was the token gate right, did you follow the plan? Mark any rule you broke.
32. **Update records for tax:** each buy and sell is in your CGT records with sterling values at the time (→ 12.2, 12.5).

*Phase 9 — Periodic reviews*
33. **Weekly:** decay checks on all Tier 1 and Tier 2 wallets (→ 22.29), alert-volume check, tracker health check.
34. **Monthly:** re-score wallets, re-run cohort analysis, compare results by tier, review the "alerts not taken" log, and check whether copying beat simply doing your own research.
35. **Quarterly:** review the whole programme. If copying has a negative return after costs over a meaningful sample (for example 50+ trades), stop copying and keep wallets as research inputs only.

| Phase | Frequency | Time budget (rough) | Hard stop examples |
|---|---|---|---|
| 0 Foundations | Once, quarterly review | A few hours | No written rules = no copying |
| 1 Find | Weekly | 30–60 min | Bots, < 45 days, unrealised-only PnL |
| 2 Vet & score | Per wallet | 30–90 min | Any gate fail W1–W7 |
| 3 Onboard | Per wallet | 10 min + 2–4 weeks probation | Poor paper capture ratio |
| 4 Alert triage | Per alert | ≤ 60 s | Fill gap too big, single cohort, trap pattern |
| 5 Token gate | Per surviving alert | 2–5 min | Any token gate fail |
| 6 Execute | Per trade | 1–2 min | Size exceeds caps or pool limits |
| 7 Manage | During trade | Alerts-driven | Insider distribution, gate change |
| 8 Close & review | Per trade | 10 min | — |
| 9 Reviews | Weekly / monthly / quarterly | 1–3 h | Negative programme returns → stop copying |

**Why it's good**
- It turns copy trading from a reflex into a pipeline with explicit gates, which is the only way its structural disadvantages can be managed.
- Most of the protection is in the stops: the SOP is designed so that the majority of wallets, alerts and tokens never reach your money.
- Every trade produces attribution data, so you learn whether the problem is the wallet, the latency, the token selection or your own discipline.
- It builds in its own off-switch: if the numbers say copying doesn't work for you, the protocol tells you to stop.
- Separating wallet tier, token gate and position sizing prevents one strong signal from overriding the others.

**Why it's bad / risks / limitations**
- **It is slow by design.** Many profitable copies happen in the first seconds, and this SOP will often miss them. That's deliberate: those are also the trades where copiers most often become exit liquidity.
- **It can't fix bad inputs.** If your wallet sourcing is survivorship-biased or your tracker misses trades, the process faithfully processes bad data.
- **It is heavy for small accounts.** If your copy budget is very small, the time spent may be worth more than the expected gains, which is a legitimate reason to use wallets only for research.
- **Discipline decays too.** The most common failure isn't a missing rule but skipping steps after a few wins.
- **Even perfect execution leaves real risk.** Rugs that pass every gate, sudden insider exits and bot or platform failures can all still cause losses (→ 17.30).
- **Tool and law details change** ⏳. Phases that reference specific tools, fees or rules need updating at every quarterly review.

**Expert notes**
- **The best metric for the whole programme is "after-cost return vs your own research".** If your non-copied trades do as well, copying adds risk without edge.
- **Track the "alerts not taken" basket.** If the alerts you rejected for large fill gaps would have lost money on average, your triage is working; if they'd have done better than your copies, your triage is too strict or your copies too slow.
- **Shorten Phase 4 with precomputation.** Have your tracker put tier, cohort, fill gap, median-size ratio and cohort count in the alert itself so triage really takes seconds (→ 22.26).
- **Pre-commit exits in the copy tool if you automate,** but with your own ladder, not mirrored sells. Mirroring sells means exiting after the wallet's sell has already moved the price (→ 22.20).
- **Separate defensive alerts from offensive ones.** Sell alerts on coins you hold and insider-distribution alerts should be impossible to mute together with buy alerts.
- **Use drawdown circuit-breakers:** for example, three copied losses in a row from one wallet → that wallet goes to probation; monthly copy budget down 30% → copying pauses until the monthly review (→ 14.5).
- **Fewer wallets, better data.** Ten well-understood wallets with cohort labels and baselines beat a hundred untested ones.
- **Keep ethics in the loop.** The SOP never involves identifying people, joining de-anonymisation bounties, front-running your own followers or promoting coins without disclosure (→ 22.31).
- **Re-read the protocol after big wins as well as big losses.** Overconfidence after a hot streak is when steps get skipped (→ 14.11).

**Worked example (hypothetical, full lifecycle)**
- *Find (week 1):* reverse-engineering the early buyers of a past runner (→ 22.10) surfaces `2kNs…Wf6p`, which bought 40 minutes after graduation rather than in the first block.
- *Vet & score (week 1):* gate W1–W7 passes; rebuilt realised PnL is +180 SOL over 140 days and 190 trades, profit factor 2.1, ex-top-3 still positive; a 20-second replay keeps most of the edge; cohort analysis finds no strong links. Score 81 → **Tier 1**, cohort C9 (its own).
- *Probation (weeks 2–4):* 14 paper copies at your real latency, with a capture ratio of 0.68. It passes, and the copy cap is set at 1% of the copy budget per trade.
- *Alert (week 5, 14:02):* Tier 1 `2kNs…Wf6p` buys $FROND for 7 SOL, its median size. Fill gap +6%. A Tier 2 wallet from a different cohort bought 9 minutes earlier: **two independent votes**, which meets your rule for Tier 1 + one confirmation. No trap pattern.
- *Token gate (14:04):* contract address verified, authorities revoked, migrated LP, $2 test sell fine, top 10 holders at 19%, no bundle cluster above 5%, deployer clean, your $40 is 0.2% of the quote reserve. **Pass.**
- *Plan & execution (14:06):* entry $40 (1% of a $4,000 copy budget). Invalidation −40%. Take 30% off at 2x and 30% at 3x, trail the rest, with a 24-hour time stop. Trigger: if the source wallet sells more than half, trim half. Filled at a gap of +9% to the wallet's price.
- *Manage (day 1):* at 2.1x you take 30% off per plan. The intent ledger shows the source wallet trimming 20% into strength and re-buying some, so you note "active management" and hold.
- *Close (day 2):* the source wallet sends 40% of its bag to two fresh wallets, which sell; another Tier 1 holder trims too. This is distribution, your trigger, so you close the remainder at 2.4x. **Result:** about +$50 on $40 after fees, before tax.
- *Attribution:* the wallet made about 2.9x on its position. Your blended exit of about 2.3x gives a capture ratio of roughly 0.65 (entry gap −9%, earlier partial exits, fees). The journal notes that following your own ladder cost upside here but would have saved you on its two previous losers.
- *Records & review:* buys and sells are logged with sterling values for CGT. At the monthly review the wallet stays Tier 1; its fill gaps are stable, with no crowding signs.

**Related**
→ 8.16 Journaling · → 14.9 Bankroll · → 16.1 Pre-buy checklist · → 17.28 Exit protocols · → 17.32 Rug-avoidance SOP · → 18.32 Early-discovery SOP · → 22.16 Watchlist · → 22.21 Confluence · → 22.24 Measuring results · → 22.25 Scoring

---

## Part summary — key takeaways

- Score wallets as **signal sources for you**, not as trophies: a brilliant wallet you can't copy is a Tier 3 at best.
- Use a **hard gate** for insiders, cooked PnL, bots, small samples, follower farming, liquidity mismatch and bad clusters. No score outweighs a gate fail.
- Measure profitability **in native-coin terms**, check **PnL excluding the top 3 trades**, and shrink small samples. These three habits kill most leaderboard illusions.
- **Copyability** (a latency-adjusted replay of the wallet's entries) usually decides the tier more than raw skill does.
- A self-built tracker is cheap, private and controllable. Detect buys from **net balance changes**, log everything, alert only on tiered wallets, and keep it **read-only** with keys in environment variables.
- Put the **fill gap** (price now vs the wallet's fill) on every alert. It is the latency tax made visible, and the strongest reason to skip a copy.
- **Count cohorts, not wallets.** Lift-corrected co-buy analysis exposes same-entity wallets, copy-bot followers and call groups posing as independent confluence.
- Find the **leader** in a cohort and watch it; the followers are just latency.
- **Intent** comes from position timelines, not single alerts. Follow transfers before judging, and treat transfer-then-sell patterns and cohort-wide trimming as distribution.
- The most valuable alert is often **defensive**: tiered wallets or insiders distributing a coin you hold.
- **Every good wallet decays.** Crowding is the most common cause for copiers; watch your capture ratio and the fill-gap trend, not just the wallet's own PnL.
- Run a written **watch → probation → demote → retire** ladder, and keep retired wallets in your records to avoid survivorship bias.
- Assume **you are being tracked** too: separate wallets, don't post addresses or uncropped PnL cards, rotate when copied, and keep full records for HMRC.
- Public data doesn't make everything acceptable: **analyse wallets, not people**; no doxxing, harassment, bounties or follower farming; take care with inside information and promotion rules ⏳.
- The SOP's job is mostly to **say no**: most wallets, alerts and tokens should never reach your money.
- Judge the whole programme on **after-cost results against your own research**. If copying doesn't add value, stop copying and keep wallets as research inputs.

## Quick-reference card

```
WALLET GATE (any fail = drop)            SCORE (0-5 x weight / 5)            TIERS
W1 insider/dev links  W5 follower farm   F1 realised, risk-adj   15         80+  T1 capped copy
W2 cooked PnL         W6 liquidity fit   F2 consistency/ex-top3  15         65-79 T2 alert only
W3 bot/uncopyable     W7 bad cluster     F3 sample/tenure        10         50-64 T3 shadow only
W4 <30 trades/<45d                       F4 copyability          15         <50/gate fail: drop
                                         F5 risk control 10  F6 exits 10
                                         F7 independence 10  F8 recency 10  F9 size fit 5
PENALTIES: leaderboard-crowded -5 | KOL -5 | fresh-wallet transfers -3 | unmonitored chain -2

ALERT TRIAGE (<=60s):  WHO (tier/cohort/decay?) -> SIZE (vs its median) -> LATE? (fill gap)
                       -> VOTES (distinct cohorts) -> TRAP? (farmer/KOL/fresh)  => any fail: LOG & SKIP
THEN: full token gate (17.32 / 18.25) -> size by tier caps, <=1-2% of pool quote reserve
PLAN BEFORE CLICK: entry | invalidation | TP ladder | time stop | wallet-event triggers
MANAGE: own ladder, not mirrored sells | intent ledger | insider dump or gate change = rug exit (17.28)
CLOSE: attribute (entry gap, exit gap, fees) -> capture ratio -> journal -> CGT record (GBP)

DECAY TRIGGERS: PF<1.2 rolling | capture<0.5 over 20+ | fill-gap trend up | size/hold x3 change
                new venue/hours/settings | new follower cohort  => watch -> probation -> demote/retire
COHORT FINGERPRINTS: same slot+sizes=ONE ENTITY | tight lag seconds=COPY BOTS
                     1-5 min lags + later post=CALL GROUP | buys before posts=KOL NETWORK
OPSEC: vault never trades | no name-service/PFP links | no addresses/uncropped PnL | rotate when copied
LAW/ETHICS (UK, general, ⏳): wallets not people | no doxxing/harassment | inside info = don't trade
                             promotions rules apply | every swap = CGT disposal
TRACKER: read-only | keys in env vars | net balance changes | dedupe | log all, alert tiered
```

*Not financial advice. Copy trading is structurally disadvantaged; size it so being wrong is survivable. ⏳ Tool, API and legal details change fast — check current sources.*
