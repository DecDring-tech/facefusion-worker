# 23 — Trading Bots & Terminals · Part 4: 🔴 Building Your Own

> Parts 1–3 covered bots and terminals other people built. Part 4 is about **building your own**: how a sound trading bot is structured, how execution works on Solana (Jupiter, priority fees, Jito) and on EVM chains (aggregators, routers, private RPCs, nonces), how to keep keys safe, how to backtest without fooling yourself, and how to monitor a bot and stop it fast.
> It ends with **23.32, the master bot & terminal protocol**, which ties all of Section 23 together, from choosing a tool to the post-trade review, whether the tool is a Telegram bot, a terminal or your own code.
> Code here is **illustrative only**: untested, simplified and certain to drift as APIs change. Every endpoint, parameter and fee is marked ⏳; check the current official docs before running anything. Nothing here covers front-running, sandwiching, wash trading, volume bots or spoofing, except to explain why they are harmful and illegal (→ 23.31).
> **Not financial advice.** A self-built bot can lose money faster than you can by hand. The reader is assumed to be UK-based (HMRC, FCA).

**Contents**
- 23.25 Bot architecture: data → signal → risk → execution → logging
- 23.26 Solana execution technically: Jupiter API, priority fees & Jito ⏳
- 23.27 EVM execution technically: routers, private RPCs & nonces ⏳
- 23.28 Key management & security for self-built bots
- 23.29 Backtesting & paper trading
- 23.30 Monitoring, logging & kill switches
- 23.31 Legal & ethical lines: what bots must never do
- 23.32 The master bot & terminal protocol (full SOP)
- Part summary — key takeaways
- Quick-reference card

---

## 23.25 — Bot architecture: data → signal → risk → execution → logging

**Level:** 🔴 Expert

**What it is**
- A trading bot is a **pipeline**, not a script. Data comes in, a strategy turns it into a *proposal*, a risk layer approves, resizes or rejects it, an executor turns approved orders into signed transactions, and everything is written to an append-only log.
- The core design rule is **separation of concerns**: the signal module never touches keys, the executor never decides *whether* to trade, and the risk layer has the final veto. When one module has a bug, the others limit the damage.
- A second rule is that **state lives in one place**. Positions, open orders, daily P&L and spend counters sit in a single store, such as SQLite or Postgres, that every module reads. They are not spread across in-memory variables that vanish on a crash.
- A third rule is **fail closed**: when a data feed is stale, the RPC is erroring, or the risk layer can't read state, the default action is "do nothing and alert", never "trade anyway".
- This is the same architecture professional systematic traders use, scaled down. The difference in meme coins is that the data is noisier, liquidity is thinner, tokens can be malicious (honeypots, freeze authority), and the "exchange" is a public blockchain where your orders are visible.

**Architecture diagram**

```
                         ┌──────────────────────────────────────────────┐
                         │              CONFIG (read-only)              │
                         │  strategy params · risk limits · allow/deny  │
                         └───────────────┬──────────────────────────────┘
                                         │
 ┌──────────────┐   events   ┌───────────▼──────────┐  proposals  ┌──────────────────┐
 │  1. DATA     │──────────▶ │  2. SIGNAL/STRATEGY  │ ──────────▶ │  3. RISK ENGINE  │
 │ RPC/ws/gRPC  │            │ filters · scoring ·  │             │ hard gates · size│
 │ APIs·webhooks│            │ entry/exit rules     │             │ caps · kill flag │
 └──────┬───────┘            └──────────────────────┘             └────────┬─────────┘
        │ normalised, timestamped                                approved  │ orders
        ▼                                                                  ▼
 ┌──────────────┐                                              ┌──────────────────────┐
 │ STATE STORE  │◀──── positions, fills, counters ─────────────│  4. EXECUTION        │
 │ (SQLite/PG)  │                                              │ quote→build→simulate │
 └──────┬───────┘                                              │ →sign→send→confirm   │
        │                                                      └──────────┬───────────┘
        │                                                                 │ signer (isolated)
        ▼                                                                 ▼
 ┌──────────────────────────────────────────────────────────┐   ┌───────────────────┐
 │ 5. LOGGING & MONITORING: structured logs · metrics ·      │   │  KEY/SIGNER       │
 │ alerts (Telegram/Discord/email) · dashboards · KILL SWITCH│   │  (env/KMS/HSM)    │
 └──────────────────────────────────────────────────────────┘   └───────────────────┘
```

**What it's used for**
- **Containing bugs:** a broken scoring function can propose 500 trades, but the risk engine's "max 5 entries per hour" stops 495 of them.
- **Testing:** with a clean interface between modules you can swap the live data feed for a historical one (backtest), or swap the executor for a fake one that records "would-have" fills (paper trading, → 23.29), without touching the strategy.
- **Security:** only the executor and signer touch keys, so the large, fast-changing parts of the code (data parsing, strategy) can't leak them.
- **Auditing:** every decision has a log line explaining *why*, which you need for debugging, for tax records (→ 12.5) and for proving to yourself that the bot did what you designed.
- **Upgrading safely:** you can rewrite the strategy without re-reviewing the signing code, and change RPC providers without touching the strategy.

**Module responsibilities**

| Module | Owns | Must never |
|---|---|---|
| 1. Data | Connecting to RPC/websocket/gRPC streams and APIs; normalising events; timestamping; dedup; staleness detection | Make trading decisions; hold keys |
| 2. Signal | Turning events + state into *proposals* (token, side, intended size, reason, confidence) | Size beyond its budget; call the executor directly |
| 3. Risk | Hard gates (token safety, liquidity, authorities), position/notional caps, daily loss limit, rate limits, kill-switch check | Be bypassed by any code path; "fail open" on errors |
| 4. Execution | Quote → build → simulate → sign → send → confirm; retries with backoff; fee policy | Change size or direction; retry a sell into a honeypot forever |
| 5. Logging/monitoring | Structured logs, metrics, alerts, dashboards, kill switch | Log secrets (keys, API tokens, full env) |

**How to use it**
1. **Write the risk limits first**, before any strategy code: max per-trade size, max open positions, max total exposure, max daily loss, max trades per hour, allowed chains and DEXs. If you can't state them, you're not ready to automate.
2. **Define the event schema** for the data layer, for example `{source, chain, mint, pool, type, price, liq_usd, ts_chain, ts_received}`. Keep both chain time and receive time, so you can measure latency and detect stale data.
3. **Make the signal module a pure function** where possible: `propose(event, state, config) -> list[Proposal]`. Pure functions are easy to backtest and unit-test.
4. **Make the risk engine a separate gate** with a single entry point, `approve(proposal, state) -> Approved | Rejected(reason)`. Log every rejection with its reason, because rejection stats tell you which filters actually bite.
5. **Make the executor idempotent:** give every order a client ID and record it *before* sending, so a crash and restart can't send the same buy twice.
6. **Run the signer as a separate process or service** if you can (→ 23.28), so it only signs transactions that match a narrow policy, such as known program IDs and spend caps.
7. **Wire the kill switch into all three of risk, execution and monitoring** (→ 23.30). Any one of them should be able to halt new entries.
8. **Build in this order:** data + logging → signal in alert-only mode → paper executor → tiny-size live executor → gradual scale. Each stage runs for days, not minutes.

**Why it's good**
- You control fees: no per-trade bot fee (you still pay network fees, priority fees, tips and any aggregator or API fees ⏳).
- You control custody: keys stay on infrastructure you control instead of a Telegram bot's server (→ 23.4).
- You can encode *your* rules exactly, including the rug-risk model from 17.26 and the opportunity scoring from 18.25, instead of a vendor's generic presets.
- A clean architecture makes the bot explainable: you can answer "why did it buy that?" from the logs, which you rarely can with a closed-source bot.
- The same pipeline works as an **alert-only** system with the executor switched off, which is where most people should stay (→ 10.11).

**Why it's bad / risks / limitations**
- You become responsible for everything a bot vendor would handle: uptime, RPC failover, fee tuning, security patches, key storage, and every bug.
- Retail self-built bots rarely win speed contests. Professional searchers have co-located infrastructure, staked connections and private order flow (→ 10.12). Design for **discipline and consistency**, not for being first.
- Over-engineering is a real failure mode: a month spent on Kubernetes for a strategy that has never been paper-traded is wasted.
- A bug in a pipeline can repeat a mistake hundreds of times in minutes. Humans make one bad trade and stop; bots don't stop unless you build the stop.
- Every external dependency (SDKs, npm/PyPI packages, API providers) is attack surface and a point of failure (→ 23.28).

**Expert notes**
- **Event-driven beats polling** for entries, and polling is fine for slow exit checks. A hybrid is common: websocket or gRPC for new pools and trades, plus a 5–15 s poll to reconcile balances from the chain.
- **Reconcile against the chain, not your memory.** After every fill and on a timer, read actual token balances and compare them with the state store. Mismatches (partial fills, transfer-tax tokens, failed-but-logged-as-sent transactions) must raise alerts.
- **Treat the risk engine as a separate "team"**: put its limits in a config file the strategy can't modify, and require a manual restart to change them, so a hot-reloaded strategy tweak can't quietly raise your loss limit.
- **Use a queue between modules** (even an in-process `asyncio.Queue`) so a slow RPC call in execution can't block data ingestion and make every later signal stale.
- **Stamp every log line with a correlation ID** that follows a token from first event → proposal → risk decision → transaction signature → fill → exit. Post-mortems (→ 17.29) become a single query.
- **Version your config and strategy** (git commit hash in every log line). When performance changes, you need to know which version was running.
- **Separate "entry" and "exit" permissions.** A degraded-mode bot should be able to *sell* while blocked from *buying*. Most kill-switch states should block entries but allow exits.
- **Budget the latency per stage**, such as data 200 ms, signal 50 ms, risk 10 ms, build+simulate 400 ms and send, and alert when a stage blows its budget. "The bot got slow" is otherwise invisible until fills get bad.
- **Don't let the signal module see your P&L.** Strategies that "know" they're losing tend to get coded to size up to win it back, which is tilt in software form (→ 14).

**Worked example (hypothetical)**
- A trader builds a "graduation follower" on Solana: data watches for tokens migrating from a launchpad to an AMM (→ 23.17), and the signal proposes a buy when a token passes the 17.26 gates plus a holder-growth filter.
- The risk engine caps each buy at 0.2 SOL, at most 3 open positions and 6 entries per day, and blocks all entries for 24 h once realised daily loss reaches 1 SOL.
- On day 4 a parsing bug makes the data module emit the same migration event 40 times. The signal proposes 40 buys; the risk engine approves one (duplicate-mint gate) and rejects 39 with the reason `already_in_position`. The monitor alerts on "rejections per minute > 10".
- Without the separate risk layer, the same bug would have tried 40 buys of the same token, about 8 SOL into one illiquid coin.

**Related**
→ 10.11 Building your own alerts & bots · → 10.12 RPC nodes & infrastructure · → 17.26 Rug-risk scoring model · → 18.25 Opportunity scoring · → 23.3 How bots work under the hood · → 23.30 Monitoring & kill switches

---

## 23.26 — Solana execution technically: Jupiter API, priority fees & Jito ⏳

**Level:** 🔴 Expert

**What it is**
- **Executing on Solana** means producing a signed transaction that calls a DEX program (or an aggregator route across several DEXs), with compute-budget instructions that set the priority fee, then getting it to a leader validator before its blockhash expires.
- **Jupiter** is the dominant Solana swap aggregator ⏳. Its API can return a quote, a fully assembled transaction ready to sign, or raw swap instructions for you to assemble yourself ⏳.
- **As of late 2026 Jupiter documents a "Swap API V2"** with two paths ⏳: a meta-aggregator path (`GET /swap/v2/order` returns a quote plus an assembled transaction; `POST /swap/v2/execute` takes your signed transaction and handles landing), and a router path (`GET /swap/v2/build` returns a quote plus raw instructions for you to assemble, simulate and send yourself) ⏳.
- **Older endpoints have been retired or deprecated** ⏳. The long-used `quote-api.jup.ag/v6` endpoints were reportedly retired in October 2025, and the v1 `/quote` + `/swap` pair is documented as superseded by V2 ⏳. Tutorials and bots copied from 2023–2025 are likely to call dead or deprecated endpoints.
- **Priority fees** on Solana are paid as a price per compute unit (micro-lamports per CU) multiplied by the compute-unit limit you request (→ 5.9). **Jito tips** are a separate SOL transfer to a Jito tip account, used when sending bundles through Jito's block engine (→ 10.6) ⏳.

**What it's used for**
- Getting best-route prices across many Solana DEXs and launchpad pools without integrating each DEX yourself.
- Producing transactions that your own signer signs, so keys never leave your infrastructure (unlike a Telegram bot, → 23.4).
- Controlling fee policy precisely: how much priority fee and tip to pay, and the maximum you will ever pay.
- Simulating before sending, which catches honeypot-style failures, insufficient balance, slippage failures and malformed transactions without paying fees.

**How to use it (the execution loop)**
1. **Check the kill switch and risk limits** before asking for a quote: per-trade size cap, daily spend and loss cap, max open positions, token allow/deny lists.
2. **Get a quote** with your input mint, output mint, amount in base units (lamports for SOL, raw units for SPL tokens) and a **slippage in basis points** that you set explicitly. Don't let the API choose it for you in a bot ⏳.
3. **Validate the quote** before using it: `outAmount` > 0, price impact under your limit, the minimum-out threshold consistent with your slippage, and route freshness.
4. **Get the transaction (or instructions) for your wallet**, setting the priority fee and any tip with a hard **maximum** in lamports ⏳.
5. **Deserialise and inspect** what you got. At minimum, confirm the fee payer and signer are your bot wallet and that the compute-unit limit and price are within policy.
6. **Simulate** through your own RPC (`simulateTransaction`). Reject on any error, and read the logs for slippage-exceeded or transfer failures.
7. **Sign locally** with a key loaded from an environment variable or secret store, never hard-coded (→ 23.28).
8. **Send** via the API's execute/landing endpoint or your own RPC/sender path, recording the signature and client order ID *before* waiting for confirmation.
9. **Confirm** at `confirmed` commitment for trading decisions, and then reconcile balances at `finalized` for accounting (→ 10.12).
10. **Log everything**: quote, expected out, actual out, fees, priority fee, tip, latency per step and the transaction signature.

**Illustrative Python sketch (⏳ endpoints and params as documented around late 2026; check current Jupiter docs before use)**

```python
# ILLUSTRATIVE ONLY: untested, simplified, will drift as APIs change. ⏳
# Assumes: pip install httpx solders  (verify package names and versions yourself)
# Uses Jupiter "Swap API V2" /order + /execute as documented around late 2026 ⏳.
import base64, os, sys, time, json
import httpx
from solders.keypair import Keypair
from solders.transaction import VersionedTransaction

# ---- Secrets and config from the ENVIRONMENT, never hard-coded --------------
KEYPAIR      = Keypair.from_base58_string(os.environ["BOT_SOLANA_SECRET_B58"])  # dedicated low-balance wallet
RPC_URL      = os.environ["SOLANA_RPC_URL"]          # your provider RPC (key embedded or via header)
JUP_API_KEY  = os.environ.get("JUP_API_KEY", "")     # ⏳ Jupiter documents an x-api-key header
JUP_BASE     = os.environ.get("JUP_BASE", "https://api.jup.ag/swap/v2")  # ⏳ verify current base URL
DRY_RUN      = os.environ.get("DRY_RUN", "true").lower() != "false"      # default SAFE: simulate only
KILL_FILE    = os.environ.get("KILL_FILE", "/var/run/bot/KILL")          # touch this file to halt

SOL_MINT = "So11111111111111111111111111111111111111112"   # wrapped SOL mint

# ---- Hard risk limits (keep these in a separate, read-only config in practice)
MAX_IN_LAMPORTS        = 200_000_000     # 0.2 SOL per trade
MAX_SLIPPAGE_BPS       = 300             # 3%
MAX_PRICE_IMPACT_PCT   = 2.0             # reject routes with >2% impact
MAX_PRIORITY_LAMPORTS  = 1_000_000       # 0.001 SOL hard cap on priority fee
MAX_TIP_LAMPORTS       = 0               # no Jito tip in this sketch
DAILY_SPEND_CAP        = 1_000_000_000   # 1 SOL per day (tracked in your state store)

class RiskReject(Exception): ...

def headers():
    return {"x-api-key": JUP_API_KEY} if JUP_API_KEY else {}

def check_kill_switch():
    if os.path.exists(KILL_FILE):
        raise RiskReject("kill switch engaged")

def pre_trade_checks(amount_lamports: int, spent_today: int, out_mint: str, denylist: set):
    check_kill_switch()
    if amount_lamports > MAX_IN_LAMPORTS:
        raise RiskReject("size above per-trade cap")
    if spent_today + amount_lamports > DAILY_SPEND_CAP:
        raise RiskReject("daily spend cap reached")
    if out_mint in denylist:
        raise RiskReject("token on denylist")

def get_order(out_mint: str, amount_lamports: int, slippage_bps: int) -> dict:
    params = {                                   # ⏳ param names per late-2026 docs; re-check
        "inputMint": SOL_MINT,
        "outputMint": out_mint,
        "amount": str(amount_lamports),
        "taker": str(KEYPAIR.pubkey()),          # omit taker = quote only, no transaction
        "slippageBps": str(slippage_bps),
        "priorityFeeLamports": str(MAX_PRIORITY_LAMPORTS),
        "jitoTipLamports": str(MAX_TIP_LAMPORTS),
        "broadcastFeeType": "maxCap",            # ⏳ treat fee as a ceiling, not an exact spend
    }
    r = httpx.get(f"{JUP_BASE}/order", params=params, headers=headers(), timeout=10)
    r.raise_for_status()
    return r.json()

def validate_order(order: dict, slippage_bps: int):
    if not order.get("transaction"):
        raise RiskReject(f"no transaction: {order.get('errorCode')} {order.get('errorMessage')}")
    if int(order.get("outAmount", 0)) <= 0:
        raise RiskReject("zero outAmount")
    impact_pct = abs(float(order.get("priceImpact", 0)))   # ⏳ documented as percentage points
    if impact_pct > MAX_PRICE_IMPACT_PCT:
        raise RiskReject(f"price impact {impact_pct:.2f}% above cap")
    min_out = int(order.get("otherAmountThreshold", 0))
    if min_out < int(order["outAmount"]) * (10_000 - slippage_bps) // 10_000:
        raise RiskReject("min-out looser than our slippage setting")

def sign(order: dict) -> VersionedTransaction:
    raw = VersionedTransaction.from_bytes(base64.b64decode(order["transaction"]))
    # Sanity check: the first account key (fee payer) must be OUR bot wallet.
    if raw.message.account_keys[0] != KEYPAIR.pubkey():
        raise RiskReject("fee payer is not the bot wallet")
    return VersionedTransaction(raw.message, [KEYPAIR])

def simulate(tx: VersionedTransaction):
    payload = {"jsonrpc": "2.0", "id": 1, "method": "simulateTransaction",
               "params": [base64.b64encode(bytes(tx)).decode(),
                          {"encoding": "base64", "commitment": "processed",
                           "sigVerify": False}]}
    res = httpx.post(RPC_URL, json=payload, timeout=10).json()
    value = res.get("result", {}).get("value", {})
    if res.get("error") or value.get("err") is not None:
        raise RiskReject(f"simulation failed: {res.get('error') or value.get('err')} "
                         f"logs={value.get('logs', [])[-5:]}")
    return value.get("unitsConsumed")

def execute(tx: VersionedTransaction, order: dict) -> dict:
    body = {"signedTransaction": base64.b64encode(bytes(tx)).decode(),
            "requestId": order["requestId"]}                      # ⏳ check current body schema
    r = httpx.post(f"{JUP_BASE}/execute", json=body, headers=headers(), timeout=30)
    r.raise_for_status()
    return r.json()        # ⏳ documented fields include status, signature, code, error

def buy(out_mint: str, amount_lamports: int, slippage_bps: int, spent_today: int, denylist: set):
    t0 = time.monotonic()
    slippage_bps = min(slippage_bps, MAX_SLIPPAGE_BPS)
    pre_trade_checks(amount_lamports, spent_today, out_mint, denylist)
    order = get_order(out_mint, amount_lamports, slippage_bps)
    validate_order(order, slippage_bps)
    tx = sign(order)
    units = simulate(tx)
    check_kill_switch()                                   # re-check right before sending
    log = {"mint": out_mint, "in": amount_lamports, "expected_out": order["outAmount"],
           "min_out": order.get("otherAmountThreshold"), "router": order.get("router"),
           "cu": units, "dry_run": DRY_RUN, "ms_to_send": int((time.monotonic() - t0) * 1000)}
    if DRY_RUN:
        print(json.dumps({**log, "status": "SIMULATED_ONLY"})); return log
    result = execute(tx, order)
    print(json.dumps({**log, "status": result.get("status"), "sig": result.get("signature"),
                      "code": result.get("code"), "error": result.get("error")}))
    return result

if __name__ == "__main__":
    try:
        buy(out_mint=sys.argv[1], amount_lamports=int(sys.argv[2]), slippage_bps=150,
            spent_today=0, denylist=set())               # spent_today must come from your state store
    except RiskReject as e:
        print(json.dumps({"status": "REJECTED", "reason": str(e)}))
```

- **Why `/order` + `/execute` in the sketch:** it's the simplest documented path, because Jupiter assembles the transaction and handles landing ⏳. The trade-off is that you depend on Jupiter's landing infrastructure and its fee and priority logic ⏳.
- **When to use `/build` instead ⏳:** if you want to assemble the transaction yourself (add your own compute-budget instructions, combine with other instructions, or send through your own RPC, staked connection or Jito), the router path returns raw instructions ⏳. Jupiter's docs recommend simulating `/build` transactions to set the compute-unit limit ⏳.
- **The sketch omits** retries, blockhash-expiry handling, state-store integration, sell logic, token-safety gates (17.26) and confirmation polling. All of these are required before real money.

**Priority fees in practice**
- **Fee = CU price × CU limit.** A bloated CU limit makes the same CU price cost more, so set the limit from simulation (units consumed plus a margin, such as 10–20%), not a blanket maximum (→ 5.9).
- **Estimate CU price from recent fees** using your RPC provider's priority-fee estimate API or `getRecentPrioritizationFees`, and pick a percentile that fits urgency ⏳. Jupiter's `/build` exposes a percentile option ⏳.
- **Always cap the fee in lamports.** A fee estimator during a hype spike can suggest absurd values. The cap is what stops a 0.1 SOL trade paying 0.05 SOL in fees.
- **Fees are paid on failed transactions too** (→ 5.14). A bot that retries aggressively during congestion can burn more in fees than it risks in trades. Count fees in the daily spend cap.

**Jito in practice ⏳**
- **Jito bundles** let you send up to five transactions that execute in order, all-or-nothing, with a tip to a Jito tip account (→ 10.6) ⏳. For a single swap, bundling mostly buys you a private path and atomicity.
- **A tip only pays out if the bundle lands**, because the tip transfer is inside the bundle, but you still need tip and fee caps.
- **Tip accounts and block-engine endpoints change**. Fetch them from Jito's documented API or SDK at runtime rather than hard-coding addresses from a blog post ⏳.
- **"MEV-protected" sending reduces, not removes, sandwich risk.** It depends on which validators and relays handle your transaction (→ 5.10, 10.6). Tight slippage is still your main defence.

**Why it's good**
- One integration gives you routing across most Solana liquidity, including many launchpad and AMM pools ⏳.
- You keep custody: the API returns an unsigned transaction and you sign locally.
- Simulation before send turns many expensive failures into free rejections.
- Fee policy is explicit and auditable instead of hidden in a bot's "Turbo" preset.

**Why it's bad / risks / limitations**
- **API dependence:** rate limits (keyless use is documented as heavily rate-limited ⏳), outages, deprecations and schema changes can stop your bot without warning. Have a "no route" fallback that is *do nothing*, not "try a random DEX".
- **Trust in the returned transaction:** you're signing bytes an API built. Checking the fee payer is a minimum; higher-assurance setups decode instructions and allow-list program IDs, or build from `/build` instructions themselves.
- **Brand-new tokens may not be routable** until the aggregator indexes their pool, so aggregators are a poor fit for the first seconds of a launch, and that is fine (→ 23.17 on why most retail sniping loses anyway).
- **Simulation is a snapshot.** A transaction that simulates fine can still fail or fill worse a few hundred milliseconds later, especially in fast-moving pools.
- **Token-2022 extensions** (transfer fees, transfer hooks, freeze/permanent delegate) can make sells fail or cost more than expected; simulation of the *buy* says nothing about whether you can *sell* (→ 19, 17.26 gates).

**Expert notes**
- **Simulate the sell path too.** Before (or right after) buying, request a quote and build+simulate a small sell back to SOL. A token you can't sell in simulation is a honeypot candidate (→ 9.4). Simulation can still be gamed by malicious programs, so treat a pass as necessary, not sufficient.
- **Blockhash lifetime is short** (on the order of a minute or two, measured in block height ⏳). Track `lastValidBlockHeight` and stop retrying once it passes; re-quote instead of re-sending stale transactions.
- **Re-sending the same signed transaction is safe** (same signature, so it can land at most once). Re-*building* creates a new transaction and can double-fill. Idempotency lives at the signature and order-ID level.
- **Measure realised slippage** as (expected out − actual out) ÷ expected out on every fill, and alert when its rolling median drifts up. Drift is often the first sign of MEV, stale quotes or a slow sender path (→ 23.22).
- **Separate quote from execution rate limits.** Polling quotes for watch-listed tokens can consume the budget you need for execution at the critical moment.
- **Use a commitment ladder:** `processed` for UI-style feedback, `confirmed` for "the fill happened, move on", and `finalized` for P&L and tax records.
- **Keep wrapped-SOL handling explicit** if you build transactions yourself (wrap/unwrap, ATA creation rent). Unexpected rent and ATA costs are a common "why is my balance lower" bug.
- **Referral or fee parameters** in aggregator APIs are for integrators charging *their* users ⏳. In your own bot, leave them off unless you know why you need them.

**Worked example (hypothetical)**
- The bot wants 0.2 SOL of token X at 150 bps slippage. The quote shows an expected 1,000,000 X, a minimum-out of 985,000 and a price impact of 0.8%, so it passes the 2% cap.
- Simulation succeeds using about 180k CU. The priority fee settles under the 0.001 SOL cap. With `DRY_RUN=true` the bot logs `SIMULATED_ONLY` and stops. After three weeks of dry runs it is switched on at 0.05 SOL size.
- One evening the quote for token Y shows a 6% price impact (thin pool). The bot rejects it with `price impact 6.00% above cap`, which is the risk layer working, not a bug.

**Related**
→ 5.4 DEX aggregators · → 5.9 Priority fees & tips · → 5.10 MEV & protection · → 5.14 Failed transactions · → 10.6 MEV in depth · → 10.12 RPC · → 23.20 Priority fees, Jito tips & landing rates · → 23.22 Speed & fill quality · → 23.28 Key management

---

## 23.27 — EVM execution technically: routers, private RPCs & nonces ⏳

**Level:** 🔴 Expert

**What it is**
- **EVM execution** (Ethereum, Base, BNB Chain, Arbitrum and others) means sending a transaction that calls a **router contract**, such as an aggregator's router or Uniswap's Universal Router ⏳, which swaps your input token for the output token across one or more pools, with a minimum-out check that reverts the trade if the price moves too far.
- **Aggregator APIs** (0x, 1inch, ParaSwap/Velora, KyberSwap, Odos and others ⏳) return a quote plus ready-made calldata (`to`, `data`, `value`, sometimes a gas estimate) for you to sign. Many now require an API key and change versions regularly ⏳.
- **Direct router integration** means building the calldata yourself with the DEX's SDK (for example Uniswap's SDKs) ⏳. You get more control, but more ways to get it wrong.
- **Approvals:** unlike native ETH or BNB, selling an ERC-20 first requires an `approve` (or a Permit2-style signature ⏳) that lets the router or a spender contract move your tokens (→ 2.9).
- **Private RPCs / order flow protection:** instead of broadcasting to the public mempool, where sandwich bots watch pending swaps, you send to a private endpoint such as Flashbots Protect or MEV Blocker on Ethereum mainnet ⏳, which forwards to block builders without public exposure (→ 5.10, 10.6).
- **Nonces:** every EVM account has a strictly increasing transaction counter. Transaction *n+1* can't be mined until *n* is, so nonce management is the main source of "stuck bot" bugs on EVM.

**What it's used for**
- Getting best-execution swaps on EVM chains from your own signer.
- Avoiding the public mempool for swaps on Ethereum mainnet, where sandwiching of visible pending swaps is common.
- Running more than one transaction in sequence (approve then swap, or several sells) without nonce collisions or stuck queues.
- Handling the EVM-specific failure modes: reverts, underpriced gas, stuck nonces, replaced transactions and taxed tokens.

**How to use it (the execution loop)**
1. **Pre-trade risk checks:** kill switch, size caps, daily caps, token allow/deny, and *chain ID* (a bot that signs for the wrong chain is a classic expensive bug).
2. **Token safety checks** before the first buy: honeypot and sell-tax simulation, owner privileges, blacklist functions, proxy upgradeability (→ 10.8, 17.26, 19).
3. **Get a quote and calldata** from an aggregator API (or build it with a router SDK), with explicit slippage and your bot address as `taker` and `recipient` ⏳.
4. **Validate the response:** `to` must be a router address on *your* allow-list for that chain, `value` must match what you intend to spend, and the minimum-out must match your slippage.
5. **Handle allowance:** for ERC-20 inputs, approve the **exact amount** needed (or use the documented permit flow ⏳), never "unlimited", for a bot wallet.
6. **Simulate** with `eth_call` (and `eth_estimateGas`) against the latest or pending block. Reject on revert and log the revert reason.
7. **Set fees** from `eth_feeHistory` or your client's fee estimate (EIP-1559 `maxFeePerGas`, `maxPriorityFeePerGas`), clamped to hard caps.
8. **Assign the nonce** from your own nonce manager (seeded from `getTransactionCount(address, "pending")`), not from a fresh RPC call per transaction.
9. **Send via a private RPC** where one exists for that chain (Ethereum mainnet: Flashbots Protect, MEV Blocker ⏳). On L2s like Base, understand that ordering is sequencer-based and "private mempool" products differ ⏳.
10. **Wait for the receipt with a timeout.** On timeout, decide by policy: replace with the same nonce and higher fees (speed-up), cancel with a 0-value self-transfer at the same nonce, or wait.
11. **Reconcile** actual token balances after the receipt (taxed tokens deliver less than the swap output) and log everything.

**Illustrative TypeScript sketch (⏳ viem-based; aggregator endpoint left generic, check current docs)**

```typescript
// ILLUSTRATIVE ONLY: untested, simplified; APIs and router addresses change. ⏳
// Assumes: npm i viem   (verify package and version yourself; pin and audit dependencies)
import { createPublicClient, createWalletClient, http, erc20Abi, parseEther,
         type Address, type Hex } from "viem";
import { privateKeyToAccount } from "viem/accounts";
import { mainnet } from "viem/chains";
import { existsSync } from "node:fs";

// ---- Secrets/config from the ENVIRONMENT, never hard-coded -------------------
const account = privateKeyToAccount(process.env.BOT_EVM_PRIVATE_KEY as Hex); // dedicated low-balance wallet
const READ_RPC = process.env.EVM_READ_RPC_URL!;     // provider RPC for reads/simulation
const SEND_RPC = process.env.EVM_PRIVATE_RPC_URL!;  // e.g. a private/protect RPC on mainnet ⏳
const DRY_RUN  = (process.env.DRY_RUN ?? "true") !== "false";
const KILL_FILE = process.env.KILL_FILE ?? "/var/run/bot/KILL";

// ---- Hard limits -------------------------------------------------------------
const MAX_VALUE_WEI      = parseEther("0.05");
const MAX_SLIPPAGE_BPS   = 300n;
const MAX_FEE_PER_GAS    = 60_000_000_000n;  // 60 gwei ceiling (tune per chain)
const MAX_PRIORITY_FEE   = 3_000_000_000n;   // 3 gwei ceiling
const ROUTER_ALLOWLIST   = new Set<string>(  // fill from the aggregator's OFFICIAL docs for this chain ⏳
  (process.env.ROUTER_ALLOWLIST ?? "").toLowerCase().split(",").filter(Boolean));

const pub    = createPublicClient({ chain: mainnet, transport: http(READ_RPC) });
const wallet = createWalletClient({ account, chain: mainnet, transport: http(SEND_RPC) });

// ---- Minimal local nonce manager (single process; persist it in real use) ---
let nextNonce: number | undefined;
async function takeNonce(): Promise<number> {
  if (nextNonce === undefined)
    nextNonce = await pub.getTransactionCount({ address: account.address, blockTag: "pending" });
  return nextNonce++;
}

type Quote = { to: Address; data: Hex; value: bigint; minOut: bigint; expectedOut: bigint };

// Placeholder: call your aggregator's CURRENT documented quote/swap endpoint here. ⏳
// Must return calldata built for taker = account.address with your slippage.
async function getAggregatorQuote(sellToken: Address, buyToken: Address,
                                  amount: bigint, slippageBps: bigint): Promise<Quote> {
  throw new Error("implement against the aggregator's current docs");
}

function assertRisk(q: Quote, slippageBps: bigint) {
  if (existsSync(KILL_FILE)) throw new Error("kill switch engaged");
  if (!ROUTER_ALLOWLIST.has(q.to.toLowerCase())) throw new Error(`router ${q.to} not allow-listed`);
  if (q.value > MAX_VALUE_WEI) throw new Error("value above per-trade cap");
  if (slippageBps > MAX_SLIPPAGE_BPS) throw new Error("slippage above cap");
  if (q.minOut < (q.expectedOut * (10_000n - slippageBps)) / 10_000n)
    throw new Error("min-out looser than our slippage");
}

export async function buyWithEth(token: Address, weth: Address, amountWei: bigint) {
  const slippageBps = 150n;
  const q = await getAggregatorQuote(weth, token, amountWei, slippageBps);
  assertRisk(q, slippageBps);

  // Simulate: eth_call + gas estimate. A revert here costs nothing.
  await pub.call({ account: account.address, to: q.to, data: q.data, value: q.value });
  const gas = await pub.estimateGas({ account: account.address, to: q.to, data: q.data, value: q.value });

  const fees = await pub.estimateFeesPerGas();
  const maxFeePerGas = fees.maxFeePerGas! > MAX_FEE_PER_GAS ? MAX_FEE_PER_GAS : fees.maxFeePerGas!;
  const maxPriorityFeePerGas =
    fees.maxPriorityFeePerGas! > MAX_PRIORITY_FEE ? MAX_PRIORITY_FEE : fees.maxPriorityFeePerGas!;

  const before = await pub.readContract({ address: token, abi: erc20Abi,
                                          functionName: "balanceOf", args: [account.address] });
  if (DRY_RUN) { console.log(JSON.stringify({ status: "SIMULATED_ONLY", gas: gas.toString() })); return; }

  if (existsSync(KILL_FILE)) throw new Error("kill switch engaged");   // re-check just before send
  const nonce = await takeNonce();
  const hash = await wallet.sendTransaction({
    to: q.to, data: q.data, value: q.value, nonce,
    gas: (gas * 120n) / 100n, maxFeePerGas, maxPriorityFeePerGas,
  });
  console.log(JSON.stringify({ status: "SENT", hash, nonce }));        // log BEFORE waiting

  const receipt = await pub.waitForTransactionReceipt({ hash, timeout: 120_000 });
  const after = await pub.readContract({ address: token, abi: erc20Abi,
                                         functionName: "balanceOf", args: [account.address] });
  console.log(JSON.stringify({ status: receipt.status, received: (after - before).toString(),
                               expected: q.expectedOut.toString() }));  // gap = tax/slippage
}
```

- **What the sketch deliberately leaves out:** the aggregator call itself (endpoints, auth headers and response fields change too often to hard-code ⏳), approval flow for sells, speed-up and cancel logic, nonce persistence across restarts, token-safety simulation, and multi-chain config.
- **Why reads and sends use different RPCs:** private "protect" endpoints are built for *sending*. Use a normal provider RPC for reads, simulation and receipts, and keep the private endpoint for `eth_sendRawTransaction` ⏳.

**Why it's good**
- Aggregators give you multi-pool routing on every major EVM chain with one integration ⏳.
- `eth_call` simulation is cheap and catches most reverts, honeypot sells and bad calldata before they cost gas.
- Private sending on Ethereum mainnet removes your swap from the public mempool where sandwich bots operate ⏳, and some private RPCs return a share of back-run value or gas refunds to users ⏳.
- EVM transactions are deterministic about failure: a failed swap reverts fully (you lose gas, not tokens), which makes reasoning about state simpler than partial fills.

**Why it's bad / risks / limitations**
- **Approvals are standing permissions.** An unlimited approval to a router that is later exploited can drain that token from your wallet. Router and bot exploits that abused approvals or router logic have been reported in 2023–2024 (→ 23.4).
- **Private RPCs trade speed and certainty for protection.** A protected transaction may take several blocks to land or not land at all, which is bad when you're racing a falling price ⏳.
- **Nonce bugs stall everything.** One underpriced or dropped transaction at nonce *n* blocks every later transaction, including your emergency sells.
- **Taxed and rebasing tokens** break naive accounting: the router says 1,000 tokens out, your wallet gets 900. Some taxes change after launch, which is a classic rug mechanic (→ 9.13).
- **Gas spikes** during hype can make a small trade uneconomic. The fee cap protects you but means the trade won't land, which is the correct outcome.

**Expert notes**
- **Allow-list `to` addresses per chain** from the aggregator's official docs, and re-verify them when the API version changes. A compromised API, DNS hijack or malicious proxy that swaps the router address is a realistic attack, and the allow-list is your last line.
- **Decode calldata for high-value trades** using the router's ABI and check the recipient is your bot wallet. "Recipient = attacker" is how a poisoned quote would steal output.
- **Persist nonces** in your state store with the transaction hash and status. On startup, compare your highest pending nonce with `getTransactionCount(pending)` and `latest` to detect gaps and stuck transactions.
- **Replacement rules:** a replacement at the same nonce generally needs a meaningful fee bump over the original (clients commonly enforce roughly 10%+ ⏳). Tiny bumps are rejected as underpriced.
- **One nonce lane per wallet per process.** Two bot instances sharing a wallet without a shared nonce manager will collide. Use separate wallets or a single signer service.
- **Exact approvals and revoke-after-sell** keep blast radius small. The gas cost of re-approving is cheap insurance on a bot wallet (→ 2.9).
- **Simulate sells, including tax:** an `eth_call` of a small sell right after buying tells you the effective sell tax *now*; re-check periodically, since owners can change taxes.
- **On L2s, fees have two parts** (L2 execution plus an L1 data component on rollups ⏳). Estimate total cost, not just `gasPrice × gas`, before deciding a small trade is worth it.
- **BNB Chain and others have their own private-RPC and builder ecosystems** ⏳. Check what's current and reputable for each chain instead of assuming Ethereum tools apply.
- **Permit2-style signatures** reduce on-chain approvals but are themselves powerful signed permissions; phishing sites abuse them heavily (→ 2.10). A bot should only ever sign permits whose spender is on its allow-list.

**Worked example (hypothetical)**
- A Base bot buys token Z. The quote promises 50,000 Z; the receipt shows 45,000 received. The logged gap reveals a 10% transfer tax the pre-trade check missed, because tax only applies on transfers from the pool.
- The post-trade sell simulation shows a 25% sell tax. The bot flags the token, blocks further buys and sells immediately at the planned size rather than holding into a possible tax increase.
- Separately, an Ethereum transaction sits pending for 15 blocks during a gas spike. The nonce manager sees nonce 41 pending and three queued transactions behind it. Policy: replace nonce 41 with a 0-value self-transfer at a 15% higher fee, let the queue clear, then re-quote the cancelled trade from scratch.

**Related**
→ 2.9 Token approvals · → 5.4 DEX aggregators · → 5.10 MEV & protection · → 9.13 Malicious contracts · → 10.6 MEV in depth (Flashbots) · → 10.8 Smart contract red flags · → 23.15 EVM bots and terminals · → 23.23 Failure modes

---

## 23.28 — Key management & security for self-built bots

**Level:** 🔴 Expert

**What it is**
- **Key management** is everything about how your bot's private keys are created, stored, loaded, used, rotated and destroyed. A trading bot needs a **hot key** that can sign without you present, which makes that key the most valuable thing on the server.
- The security model to adopt: **assume the bot wallet will eventually be compromised**, and design so that when it is, the loss is small, detected fast and contained to one wallet.
- This applies the vault / trading / burner wallet structure (→ 2.8) to software: the bot gets its own wallet(s), its own seed, and a balance it can afford to lose entirely.
- Threats come from four directions: **your machine** (malware, stolen laptop, shell history), **your code and dependencies** (malicious or compromised packages), **your infrastructure** (cloud account takeover, exposed ports, leaked environment), and **your own mistakes** (committing a key to GitHub, pasting it into a chat or AI tool, logging it).

**What it's used for**
- Preventing total loss when (not if) one layer fails.
- Keeping secrets out of code, git history, logs, screenshots and error trackers.
- Limiting what a stolen key can do: balance caps, spend policy, and sweeping profits out.
- Making incident response quick: know exactly which keys exist, where they're used and how to rotate them.

**How to use it (best practices)**
1. **Generate a fresh keypair for the bot** with official tools (`solana-keygen`, a reputable EVM library) on a trusted machine. Never reuse a seed that also controls your vault or main trading wallet (→ 2.2, 2.8).
2. **Fund it from your vault or exchange with a fixed working balance** only, such as one or two days of maximum trading spend, and **sweep profits out** on a schedule to a wallet the bot has no key for.
3. **Never hard-code keys.** Load them at runtime from environment variables at minimum, and preferably from a secret manager (cloud KMS/secret manager, HashiCorp Vault, 1Password CLI, OS keychain).
4. **Keep `.env` files out of git:** add them to `.gitignore` before the first commit, run a secret scanner (gitleaks, trufflehog or GitHub secret scanning) in pre-commit hooks and CI, and never commit "just a test key".
5. **Restrict file permissions** (`chmod 600` on key and env files), run the bot as a dedicated non-root user, and keep keys out of world-readable paths and container images.
6. **Never log secrets.** Redact env dumps and HTTP headers in logs and exception trackers. Error-reporting tools that capture local variables are a common silent leak.
7. **Separate the signer from the strategy.** Ideally a small signer process holds the key and signs only transactions that pass a policy (allowed program IDs or routers, max value, bot wallet as fee payer, recipient = bot wallet).
8. **Pin and audit dependencies:** lockfiles with hashes, minimal dependency count, no packages from random GitHub "bot" repos, and review of changes before upgrading.
9. **Harden the host:** a dedicated VPS or machine, SSH keys only (no passwords), firewall with no inbound ports except what you need, automatic security updates, and 2FA on the cloud account, registrar and GitHub (→ 2.14).
10. **Rotate keys** on a schedule and immediately after any suspected exposure: create a new wallet, move funds, update the secret store, and retire the old key.
11. **Keep an offline record** of which wallets exist, their purpose, their caps and where their keys live (without the keys themselves), so you can rotate them quickly in an incident.
12. **Write the incident runbook before you need it** (→ 23.30, 2.16): kill switch → move remaining funds to a fresh wallet → revoke approvals (EVM) → rotate API keys → investigate.

**Why it's good**
- Keys on infrastructure you control remove the counterparty risk of a bot vendor's servers (→ 23.4), but only if your infrastructure is at least as well defended.
- A small working balance plus regular sweeps turns a catastrophic compromise into a bounded, survivable loss.
- Signer policies stop whole classes of attack: even a fully compromised strategy process can't sign a transfer to an attacker if the signer only allows swaps through allow-listed routers back to the bot wallet.
- Good hygiene also protects your API keys (RPC, aggregator, Telegram alert bot), which can be abused for cost or impersonation.

**Why it's bad / risks / limitations**
- **Environment variables aren't a vault.** They can leak via `/proc`, crash dumps, debug endpoints, child processes, `docker inspect` and CI logs. They are the minimum acceptable standard, not the goal.
- **Hardware wallets don't fit always-on bots.** A device that needs a button press can't sign at 3am, so bots inevitably use hot keys and rely on balance limits for protection.
- **Cloud KMS often doesn't natively support the curve your chain uses** (Solana uses ed25519; EVM uses secp256k1, which some KMS products support ⏳). You may end up with "secret manager stores an encrypted key, process decrypts it into memory", which is better but still hot.
- **Supply-chain attacks are real and recent.** In December 2024 two published versions of the widely used `@solana/web3.js` npm package (reported as 1.95.6 and 1.95.7) were compromised with code that exfiltrated private keys, affecting projects that handled keys directly and updated during the short window. Pinned, reviewed dependencies are not paranoia.
- **Fake "free sniper bot" repos and Telegram-shared scripts** are a long-running key-theft channel: the code sends your key to the author on first run (→ 9.11, 23.24).

**Expert notes**
- **Treat AI coding assistants, pastebins and screenshots as exfiltration channels.** Never paste a real key into any chat, issue tracker or prompt; use placeholders and load real values only at runtime.
- **Use separate keys per role:** one wallet for buying, optionally a separate "sell-only" or sweep destination, and separate RPC/API keys per environment (dev, paper, live), so a leaked dev key can't touch live funds.
- **Spend limits must live outside the strategy process.** On-chain enforcement is the strongest (smart-contract wallets or programs with spend policies ⏳), then a signer service, then in-process checks.
- **Watch the wallet from outside the bot.** A separate, read-only watcher that alerts on any outflow not matching a logged order catches a stolen key in minutes instead of days (→ 23.30).
- **Prefer short-lived cloud credentials** (instance roles, OIDC from CI) over long-lived access keys. Leaked cloud keys lead to the secret store, which leads to the wallet.
- **Pin dependency versions and enable 2FA on your package-registry accounts** if you publish anything. Review diffs of security-critical libraries (signing, key loading, HTTP) before upgrading, and avoid updating them on the day a release drops.
- **Back up keys offline and test restores.** A bot wallet key that exists only on one VPS disappears with that VPS. Back up encrypted, offline, in at least two places, and practise restoring to a fresh machine.
- **Beware "convenience" features** like web dashboards that can trigger trades. Every control surface you add (HTTP API, Telegram command bot) needs authentication, rate limits and an allow-list of user IDs, or it becomes a remote-control panel for attackers.
- **Know the documented bot incidents** (→ 23.4): reported 2023 router exploits at Telegram bots such as Maestro and Unibot, a reported 2024 Banana Gun incident involving its Telegram message handling, and the reported late-2024 DEXX loss attributed to private-key management. Each maps to a lesson: contract approvals, input handling and key storage.

**Worked example (hypothetical)**
- A trader runs a Solana bot on a VPS with a 3 SOL working balance; profits above 3 SOL are swept nightly to a vault address the bot has no key for.
- An outside watcher alerts that 2.9 SOL left the bot wallet with no matching order ID. The trader touches the kill file (the bot stops), finds an unknown SSH key in `authorized_keys`, and concludes the VPS is compromised.
- Damage: 2.9 SOL, not the 40 SOL of accumulated profits, thanks to the sweep. Response: new VPS from a clean image, new wallet, rotated RPC and Telegram tokens, post-mortem (password SSH had been briefly enabled for "testing").

**Related**
→ 2.2 Seed phrases & private keys · → 2.8 Wallet architecture · → 2.14 2FA & account security · → 2.15 Device hygiene · → 2.16 If you're hacked · → 9.11 Telegram & Discord scams · → 23.4 Custody & security risk · → 23.24 Bot scams

---

## 23.29 — Backtesting & paper trading

**Level:** 🔴 Expert

**What it is**
- **Backtesting** runs your strategy's rules against historical data to estimate how it *would have* performed. **Paper trading** (forward testing) runs the live bot against live data with a fake executor that records hypothetical fills without sending transactions.
- In meme coins, backtests are **unusually easy to get wrong** and almost always too optimistic. The data is biased towards survivors, liquidity is thin enough that your own trade moves price, the fastest participants are professional bots, and many tokens are designed to trap buyers.
- A useful backtest is not "how much would I have made" but "**does this edge survive pessimistic assumptions?**" If a strategy only works with perfect fills, zero latency and complete data, it doesn't work.
- Paper trading is the bridge: it uses *real-time* data, with real latency and real data gaps, and shows whether the live pipeline behaves like the backtest. It still can't show your market impact or MEV losses, which only tiny live trades reveal.

**What it's used for**
- Killing bad ideas cheaply before they cost real SOL or ETH.
- Calibrating parameters (filters, TP/SL levels, position sizes) within reason, without overfitting.
- Estimating the *distribution* of outcomes (drawdowns, losing streaks, rug frequency), not just the average, which feeds sizing (→ 14.9, 17.30).
- Validating the pipeline itself: does the bot see the events, make the decisions and log what you expect?

**How to use it**
1. **Write the hypothesis first** in one sentence ("tokens that graduate with >X holders and top-10 < Y% outperform over 1 h"), with the entry, exit, size and fee model fixed *before* looking at results.
2. **Build a survivorship-free dataset:** record *every* event your bot would have seen (all new pools, all graduations), including tokens that rugged, went to zero, were delisted from screeners or became unsellable. Collect it yourself going forward if you can't buy it.
3. **Model fills pessimistically:** compute fill price from pool reserves at the time *after* your realistic latency (→ 10.2, 10.4), add slippage, protocol and LP fees, priority fees, tips, failed-transaction costs and an MEV haircut.
4. **Model latency explicitly:** if your bot reacts 1–3 seconds after an event, your entry price is the price 1–3 seconds later, not the event price. Test sensitivity: 0.5 s, 2 s, 5 s, 10 s.
5. **Model exits as harshly as entries:** stop-losses in thin pools fill far below the stop level; some tokens can't be sold at all (honeypots, freeze authority, LP pulled), so model them as −100%.
6. **Split data by time:** develop on an early period, then test *once* on a later, untouched period (out-of-sample). Better still, use walk-forward testing (re-fit on a rolling window, test on the next window).
7. **Count your trials.** If you tried 200 parameter combinations, the best one is partly luck. Prefer simple rules with few parameters, and be suspicious of sharp performance peaks.
8. **Paper trade for weeks** using the live pipeline with the executor in simulate mode. Compare paper fills against the backtest's fill model on the same events.
9. **Go live at minimum size** and compare *real* fills with paper fills for the same signals. The gap is your true execution cost; feed it back into the backtest.
10. **Set "kill criteria" in advance:** e.g. stop if live results after N trades fall outside the backtest's worst plausible range (→ 23.30).

**Meme-coin-specific pitfalls**
- **Survivorship bias:** screeners, "top gainers" lists and many API endpoints show tokens that still exist and still have liquidity. A strategy tested on those never meets the large majority of launches that die, so it looks brilliant (→ 18 on why winners are rare).
- **Look-ahead bias:** using information that wasn't available at decision time, such as "final" holder counts, a token's eventual peak, tags like "migrated", or a dataset filtered by later market cap.
- **Unrealistic fills:** assuming you buy at the candle's open or close. In meme pools a 1–5 SOL buy can move price several percent, and the candle price itself is often your own or someone else's trade (→ 5.11, 10.4).
- **Ignoring the competition:** the first seconds after a launch or graduation are dominated by snipers and bundles (→ 9.6, 9.7). If your backtest enters at the "first price", it is assuming you beat professional infrastructure.
- **Ignoring failure costs:** on Solana, failed transactions still pay fees; on EVM, reverts still pay gas. A strategy with a 40% landing rate during hype pays for the 60% too (→ 23.23).
- **Ignoring MEV:** visible, predictable entries with loose slippage get sandwiched. Even a 1–2% average haircut can erase a thin edge (→ 5.10).
- **OHLCV granularity:** one-minute candles hide everything that matters for a 10-second strategy. Strategies sensitive to seconds need trade-level or slot-level data.
- **Wash-traded data:** volume and "makers" counts in the training data may be fake (→ 9.8, 10.13), so filters that rely on them can be learning the behaviour of volume bots, not real demand.
- **Regime change:** launchpad rules, fee structures, migration thresholds and dominant platforms change every few months ⏳. A strategy trained on one launchpad era may not survive the next.
- **Sell-ability blind spots:** backtests usually assume you can always sell. Taxed tokens, Token-2022 transfer hooks, freeze authority and blacklists break that assumption (→ 19, 17.26).
- **Small samples of extreme winners:** meme returns are dominated by a few huge winners. Missing or catching one 100× token swings the whole backtest, so report results with and without the top few trades.

**Why it's good**
- It's the cheapest way to discover that an idea doesn't work, and most ideas don't.
- Explicit fill, latency and fee models force you to understand where returns actually come from.
- Paper trading catches pipeline bugs (missed events, duplicate signals, wrong decimals) at zero cost.
- A documented backtest gives you a baseline to compare live results against, which is how you notice a strategy decaying.

**Why it's bad / risks / limitations**
- **False confidence** is the main risk: a beautiful equity curve encourages sizing up on something that only worked because of bias.
- Good meme-coin data is expensive or must be collected yourself over months. Free datasets usually carry exactly the biases above.
- Paper trading can't capture your own price impact, MEV against your orders or landing failures, so even good paper results overstate live performance.
- Markets adapt: if an edge is obvious enough to find in public data, other bots are probably already competing it away.

**Expert notes**
- **Use a conservative fill formula** for AMM pools: compute output from the constant-product formula with reserves at `t_event + latency`, subtract fees, then apply an extra haircut for MEV and adverse selection (→ 10.2). If the strategy survives a 2× haircut, it's more believable.
- **Report distributions, not just totals:** median trade, hit rate, worst 10 trades, max drawdown, longest losing streak, and returns excluding the top 1% of trades.
- **Separate "selection edge" from "execution edge":** test the same signals with exit-at-fixed-time versus your exit rules. If all the profit comes from one exit tweak, you may have overfit the exit.
- **Simulate rugs explicitly:** if your dataset can't tell whether a token became unsellable, assume a fraction of positions go to −100% and test whether the strategy survives.
- **Keep the backtest and live code identical** for signal and risk logic (shared module). Re-implementing logic in a notebook guarantees subtle differences.
- **Paper-trade with the real clock and real feeds**, including outages. A strategy that looks good only when the data feed is perfect won't survive a real Friday-night hype spike.
- **Track paper-versus-live slippage per token liquidity band** (for example <$50k, $50k–$250k, >$250k liquidity). The gap is usually worst exactly where meme strategies like to trade.
- **Beware "AI found a strategy" results.** Machine-learning models on noisy meme data overfit spectacularly. Out-of-sample, walk-forward testing and a trial count are non-negotiable.

**Worked example (hypothetical)**
- A backtest of "buy graduations with >300 holders, sell at +50% or −25%" on tokens from a screener's "top" list shows +180% over three months.
- Rebuilt on a self-collected dataset including dead tokens, with a 2-second latency, constant-product fills, fees and 30% of stop-losses filling at −60% instead of −25%, the result is −35%.
- The trader paper-trades a tighter variant for four weeks: roughly break-even before costs, negative after. Decision: don't automate it; keep the filters as manual alerts instead. The backtest did its job by saving the bankroll.

**Related**
→ 8.16 Trading journal · → 10.2 AMM math · → 10.4 Price impact · → 14.9 Bankroll management · → 17.29 Forensic post-mortems · → 18.25 Opportunity scoring · → 23.22 Measuring fill quality · → 23.25 Architecture

---

## 23.30 — Monitoring, logging & kill switches

**Level:** 🔴 Expert

**What it is**
- **Logging** is the bot's written record: every event, decision, rejection, transaction and fill, in a structured, searchable format (JSON lines or a database).
- **Monitoring** watches that record and the outside world (wallet balances, RPC health, data freshness, P&L) and decides whether something is wrong.
- **Alerting** tells you when something is wrong, through channels you'll actually notice (Telegram, Discord, SMS, push), with severity levels so you aren't trained to ignore them.
- A **kill switch** is a pre-built, tested mechanism that stops the bot from opening new positions (and optionally flattens existing ones) instantly, both **manually** (you press it) and **automatically** (a circuit breaker trips on a rule).

**What it's used for**
- Catching runaway behaviour (loops, duplicate orders, mis-sized trades) within seconds or minutes, not hours.
- Detecting a stolen key or malicious outflow quickly (→ 23.28).
- Knowing when the bot's assumptions are broken: stale data, RPC outages, abnormal fills, changed API responses.
- Producing the audit trail needed for post-mortems (→ 17.29), performance analysis (→ 23.29) and tax records (→ 12.5).

**How to use it**
1. **Log structured events** with a correlation ID, timestamp, module, git commit and config version: `event_received`, `proposal`, `risk_decision`, `quote`, `simulate_result`, `tx_sent`, `tx_confirmed`, `fill`, `reconcile`, `error`.
2. **Store logs off the box** (or replicate them), so a crashed or compromised server doesn't take the evidence with it.
3. **Define health metrics:** data lag (now − last event time), RPC error rate, quote and simulate failure rate, landing rate, realised slippage, open exposure, daily P&L, wallet balance and rejection counts by reason.
4. **Define alert levels:** *info* (daily summary), *warn* (landing rate dropping, data lag > 30 s), *critical* (daily loss limit hit, unexplained outflow, kill switch tripped). Critical alerts should be loud and rare.
5. **Build automatic circuit breakers** that move the bot into "no new entries" mode: daily realised loss ≥ limit; N consecutive losing trades; N failed transactions in M minutes; data stale for > X seconds; RPC errors > threshold; balance mismatch versus state store; unexplained outflow; and config or binary changed while running.
6. **Build manual kill switches** in at least two independent places: a kill file or flag on the server, a command from an authenticated Telegram user ID or admin endpoint, and, as a last resort, moving funds out of the bot wallet from a separate device.
7. **Decide what "kill" means** in advance with three levels: *pause entries* (exits still allowed), *flatten* (sell everything at a capped slippage, accepting losses), and *hard stop* (process exits; optionally sweep funds to a safe wallet).
8. **Make resets manual.** Once a breaker trips, the bot stays stopped until a human reviews and resets it. Auto-resume after a loss limit is just tilt with extra steps.
9. **Test the kill switch regularly** (monthly, and after every deploy) in paper and live-small modes. An untested kill switch is a hope, not a control.
10. **Send a daily summary:** trades, P&L, fees paid, landing rate, slippage, breakers tripped and balance versus expected. Read it every day.

**Illustrative circuit-breaker sketch (Python, simplified)**

```python
# ILLUSTRATIVE ONLY. State must be persisted (DB), not held only in memory.
import os, time

class Breaker:
    def __init__(self, daily_loss_limit, max_consec_losses, max_fails_10m, max_data_lag_s, kill_file):
        self.daily_loss_limit, self.max_consec_losses = daily_loss_limit, max_consec_losses
        self.max_fails_10m, self.max_data_lag_s, self.kill_file = max_fails_10m, max_data_lag_s, kill_file
        self.tripped_reason = None              # stays set until a HUMAN resets it

    def check(self, s):                         # s = snapshot read from the state store
        rules = [
            (os.path.exists(self.kill_file),                    "manual kill file present"),
            (s["realised_pnl_today"] <= -self.daily_loss_limit, "daily loss limit"),
            (s["consecutive_losses"] >= self.max_consec_losses, "losing streak"),
            (s["failed_tx_last_10m"] >= self.max_fails_10m,     "failed tx burst"),
            (time.time() - s["last_event_ts"] > self.max_data_lag_s, "stale data"),
            (s["unexplained_outflow"],                          "UNEXPLAINED OUTFLOW"),
            (s["balance_mismatch"],                             "balance mismatch"),
        ]
        for hit, reason in rules:
            if hit and not self.tripped_reason:
                self.tripped_reason = reason    # caller: alert(critical), block entries, allow exits
        return self.tripped_reason is None      # True = entries allowed

    def human_reset(self, operator_note: str):
        self.tripped_reason = None              # log operator_note with timestamp
```

**Why it's good**
- Bounded failure: the worst-case loss becomes "one breaker threshold", not "the whole wallet".
- Fast detection turns many disasters (stolen key, runaway loop, rug in progress) into manageable incidents.
- Logs make every trade explainable and every bug reproducible.
- Daily summaries surface slow decay, such as rising slippage or falling landing rates, that you'd never notice trade by trade.

**Why it's bad / risks / limitations**
- **Alert fatigue:** too many alerts and you'll mute the channel, including the one alert that mattered. Tune thresholds and use severity levels.
- **Monitoring that runs on the same box as the bot dies with the bot.** An external heartbeat or watchdog ("alert me if I haven't heard from the bot in 5 minutes") catches crashes and freezes.
- **A flatten-on-kill can itself lose money** by market-selling illiquid positions into thin pools. Sometimes "pause entries, keep stops" is the better kill level.
- **Logs can leak secrets or strategy details** if they include env vars, headers or raw config, and log storage becomes a target.
- **Telegram-based control is convenient but risky:** a compromised Telegram account becomes a trading remote. Allow-list user IDs, require confirmation for dangerous commands, and never allow "withdraw to address X" via chat.

**Expert notes**
- **Monitor the wallet from an independent watcher** with read-only RPC access and no keys, comparing on-chain outflows against the bot's order log. This is your stolen-key alarm (→ 23.28).
- **Heartbeat outward, alert on silence.** The bot pings a monitoring service every minute; the service alerts when pings stop. Crashes, frozen event loops and lost connectivity all look like silence.
- **Track landing rate and slippage as first-class metrics** (→ 23.22). Degradation there often precedes losses: congestion, a broken fee estimator or a sender-path change.
- **Detect API schema drift:** validate every API response against an expected schema and trip a breaker on mismatch. Aggregator APIs change, and a renamed field silently read as zero can do strange things (→ 23.26).
- **Separate entry and exit breakers.** A "stale data" breaker should block entries, while exits (stop-losses) may still need to run on the best data available.
- **Record breaker trips in your journal** with cause and fix. A breaker that trips weekly for the same reason is a bug report, not bad luck.
- **Make the kill switch faster than your fastest loss.** If a runaway loop can lose 1 SOL per minute and your manual kill takes 10 minutes to reach (laptop, SSH, VPN), you need an automatic breaker or a phone-reachable kill.
- **Keep an "everything off" runbook** on paper or in your phone notes: how to stop the process, sweep funds, revoke approvals and rotate keys, in order. Panicking at 3am is the wrong time to look up commands.
- **Retain logs** long enough for tax and audit purposes (→ 12.5) and to compare strategy versions months later.

**Worked example (hypothetical)**
- An aggregator changes a response field name. The bot's parser reads the expected-out as missing, the min-out check passes trivially, and buys start filling with 20%+ realised slippage.
- The "realised slippage median > 5% over 10 fills" warning fires after 4 trades; the schema-validation breaker (added after a previous incident) would have caught it on the first.
- The trader pauses entries via the authenticated Telegram command, patches the parser, adds a test with the new response shape, paper-trades for a day and resets the breaker manually. Total damage: four bad fills, not an evening of them.

**Related**
→ 2.16 If you're hacked · → 10.11 Alerts & bots · → 12.5 Record-keeping · → 17.27 Real-time monitoring on open positions · → 17.29 Post-mortems · → 23.22 Fill quality · → 23.23 Failure modes · → 23.25 Architecture

---

## 23.31 — Legal & ethical lines: what bots must never do

**Level:** 🔴 Expert

**What it is**
- Automation amplifies intent. The same pipeline that enforces your stop-losses can, with different code, **manipulate markets or exploit other traders**. This topic sets out the lines a self-built bot must not cross, and why.
- **This vault gives no code, configuration or step-by-step help for any of the prohibited behaviours below.** They are described only so you can recognise them, avoid building them by accident, and understand why they hurt people.
- The core test: **does the bot profit by trading on its own view of the market (legitimate), or by deceiving other participants or extracting value from their orders (not legitimate)?**
- Legality varies by jurisdiction and is changing fast ⏳. "Meme coins aren't securities" does **not** mean anything goes: fraud, money-laundering and computer-misuse laws apply regardless, and crypto-specific market-abuse regimes are arriving (→ 12.8).

**The lines: what bots must never do**
- **Sandwiching / front-running other users:** inserting trades before and after a victim's pending swap so they fill at a worse price (→ 5.10, 10.6). It takes value directly from another person's trade. It's widely regarded as abusive, validators taking part have reportedly been removed from Solana Foundation delegation ⏳, and it is plausibly market manipulation or fraud depending on jurisdiction ⏳.
- **Front-running your own followers or clients:** a call group, signal channel or copy-trade service whose operator (or bot) buys before posting the call and sells into followers' buying. Undisclosed, it's a classic pump-and-dump structure (→ 9.5, 11.13).
- **Wash trading and volume bots:** trading between wallets you control to create fake volume, fake "makers" or trending ranks (→ 9.8, 10.13). There's no genuine change of ownership; the only purpose is to mislead. This was the conduct at the centre of the US "Operation Token Mirrors" charges announced in October 2024 (→ 12.8).
- **Spoofing and layering:** placing orders you intend to cancel to create a false impression of supply or demand. On meme coins this mainly arises on order-book venues (CEXs, on-chain order books, perp DEXs) ⏳. It's an established manipulation offence in traditional markets, and crypto regimes are adopting the same concepts.
- **Pump-and-dump coordination:** bots that coordinate buys across many wallets or groups to inflate price for an exit, or that automate shilling with undisclosed holdings (→ 9.5, 9.9, 11.13).
- **Deceptive launch practices:** bundling or sniping your own launch through many wallets while advertising a "fair launch", or using bots to hide insider supply (→ 9.6, 10.7, 10.14).
- **Exploiting bugs or other people's systems:** draining a buggy contract, abusing an oracle, or attacking a bot's infrastructure. "The code allowed it" is not a reliable defence. Exploits have been prosecuted as fraud or manipulation, although the law is still developing (for example, the 2025 vacating of the Mango Markets convictions ⏳).
- **Spam and denial of service:** flooding the network, RPCs or APIs with transactions or requests to crowd others out, or evading rate limits with many accounts. At minimum it breaks providers' terms; at worst it may engage computer-misuse laws ⏳.
- **Laundering or obfuscating flows:** using bots to hop funds through many wallets to hide their origin, especially proceeds of any of the above (→ 12.9).

**What it's used for**
- Keeping your own bot clearly on the right side: trading your own capital, on your own signals, at prices other people freely set.
- Recognising manipulation in the market so you aren't its victim (→ 9.8, 10.13).
- Avoiding legal exposure from "harmless" features, such as a copy-trade or call bot that front-runs its users.
- Knowing what to refuse when someone offers you a "volume package", "sniper bundle service" or "MEV bot that prints".

**How to use it (a compliance checklist for your own bot)**
1. **State the bot's edge in one sentence.** If the honest sentence includes "other traders' pending orders", "make it look like", "fake" or "before my followers", stop.
2. **Trade only your own capital** from wallets you own, and don't trade with yourself. Add a risk-layer gate that rejects any trade where the counterparty could be one of your own wallets.
3. **Don't read pending transactions to trade against them.** Using the public mempool or private order flow to position ahead of specific users' trades is the front-running line.
4. **If you publish calls or run a group,** disclose your holdings and intended selling clearly, and never have automation trade ahead of what you publish (→ 11.13, 12.11).
5. **Respect providers' terms of service:** rate limits, API key sharing rules, scraping restrictions and data licences.
6. **Don't offer your bot to others as a service** (custody of their funds, trading on their behalf, selling signals) without legal advice. In the UK, that can stray into regulated activity and financial-promotion rules ⏳.
7. **Keep records** of every trade and decision (→ 23.30, 12.5). Good logs are how you show your trading was genuine.
8. **When in doubt, don't automate it.** If a feature would embarrass you when explained to an FCA investigator or a journalist, it doesn't go in the bot.

**UK context ⏳**
- **Now (December 2026):** UK MAR largely doesn't cover unregulated tokens, but the **Fraud Act 2006** (fraud by false representation, for example fake "fair launches" or fake volume used to sell), the **Proceeds of Crime Act 2002** (handling proceeds of crime) and the **Computer Misuse Act 1990** (unauthorised access to systems) can apply to bot-driven abuse ⏳. See → 12.8 for detail.
- **Coming:** the FCA has published final rules for its cryptoasset regime, including a **Market Abuse Regime for Cryptoassets (MARC)** prohibiting insider dealing, unlawful disclosure and market manipulation in qualifying cryptoassets. Final policy statements were published in mid-2026, the authorisation window was set to open in late September 2026, and the regime is scheduled to go live on **25 October 2027** ⏳. Check the FCA's current pages for scope, especially how it applies to tokens traded only on DEXs.
- **Financial promotions:** since October 2023, promoting cryptoassets to UK consumers has been subject to the FCA's financial-promotion rules ⏳. Advertising a bot's returns, selling signals or paid shilling can fall within them (→ 12.7, 12.11).
- **Tax:** a bot trading at high frequency raises the question of whether HMRC sees the activity as a *trade* (income tax) rather than investment (CGT). For most individuals it is CGT, but bots push towards the "badges of trade" ⏳ (→ 12.2). Keep complete records either way.
- **Cross-border:** a UK resident running a bot that trades on global venues can still be subject to other countries' laws (US wire fraud and CEA, EU MiCA Title VI) if the conduct touches those markets or victims ⏳.

**Why it's good (staying on the right side)**
- Legitimate strategies compound reputation and capital; manipulative ones end in bans, seizures, prosecutions or all three.
- Exchanges, aggregators and RPC providers increasingly monitor for abusive patterns and cut off accounts. Clean bots keep their infrastructure.
- Ethical constraints are also good risk management: they remove whole categories of "edge" that are really legal liability in disguise.
- You can explain your bot's logs to anyone, including HMRC, your bank's compliance team and a court.

**Why it's bad / risks / limitations (of the grey areas)**
- **The law is unsettled.** Some conduct (aggressive sniping, MEV back-running, copy-trading public wallets) is legal in most places today but could be caught by new regimes or creative prosecutions ⏳.
- **On-chain is permanent and public.** Conduct that seems anonymous today can be attributed later through funding trails and exchange KYC (→ 12.9).
- **Courts look at intent and effect,** not just technique. A "market-making" bot that in practice only ever pumps one token is likely to be judged on what it did.
- **"Everyone does it" is not a defence**, and the meme space's culture normalises things (bundled launches, volume bots, undisclosed shilling) that may be unlawful.

**Expert notes**
- **MEV is a spectrum.** Arbitrage between pools and back-running (trading *after* a public trade to rebalance prices) are generally treated as legitimate market functions. Sandwiching, which deliberately worsens a specific victim's execution, is not. Don't build anything that targets identifiable users' pending orders.
- **Copy-trading public wallets** (→ 23.19) is generally lawful because the data is public, but a service that *sells* copy-trades while its operator front-runs subscribers is not.
- **Sniping** your own launch or a launch you have inside information about is a different act from sniping a public launch on public information. The former can be insider dealing (under MARC-type regimes) or fraud if concealed ⏳.
- **"Market making" is legitimate only with real two-sided risk**, disclosed arrangements and no wash trades. If someone sells you "market making" that is defined by volume targets, it's a volume bot (→ 10.13).
- **Disclose automation where relevant.** If your bot posts publicly (alerts, calls), say it's a bot and say whether you hold the token.
- **Get legal advice before any commercial use:** running bots for other people, selling access or managing pooled funds are the fastest ways to fall into regulated activity.

**Worked example (hypothetical)**
- A developer is offered £2,000 to add a "volume mode" to their bot for a new token team: rotating wallets that buy and sell to keep the token trending.
- Checklist step 1 fails immediately ("make it look like there's demand"). It's wash trading, it deceives buyers, and it's the exact conduct targeted in Operation Token Mirrors. They decline.
- The same developer's own bot, which copies a public whale's buys with a delay, passes the checklist; the developer still adds a public note to their alert channel that it's automated and that they hold the tokens it alerts on.

**Related**
→ 9.5 Pump & dumps · → 9.6 Bundled launches · → 9.8 Fake volume · → 10.6 MEV in depth · → 10.13 Market making & volume bots · → 11.13 Ethics & disclosure · → 12.7 Regulators' view · → 12.8 Market manipulation law · → 12.11 Legal risk for promoters

---

## 23.32 — The master bot & terminal protocol (full SOP)

**Level:** 🔴 Expert

**What it is**
- A single **standard operating procedure** for any automated or semi-automated trading tool: a Telegram bot, a web terminal, a browser extension or your own code. It pulls together Sections 23.1–23.31 with the wallet (2), execution (5), scam (9), rug (17) and early-winner (18) protocols.
- It runs in **eight phases**: 0 Decide → 1 Choose → 2 Wallet & security setup → 3 Configure → 4 Pre-trade → 5 Execute & manage → 6 Exit & reconcile → 7 Review & maintain, plus an incident-response branch that can interrupt any phase.
- Each phase has **hard gates** (stop if failed) and **soft checks** (proceed with reduced size or more caution).
- The SOP is deliberately conservative. Speed matters less than not losing the bankroll to custody failures, bugs, scams and fees.

**What it's used for**
- Making tool use repeatable and auditable instead of improvised.
- Preventing the expensive classics: connecting a vault wallet to a bot, mis-set slippage, phishing clones, runaway bots and fee bleed.
- Giving self-built bots the same discipline as off-the-shelf tools, and vice versa.
- Providing a checklist for periodic reviews, upgrades and incident response.

**How to use it — Phase 0: Decide whether to automate at all**
1. **Write the goal:** speed (sniping), discipline (TP/SL), convenience (mobile trading), monitoring (alerts) or research. Many goals are met by **alerts plus manual execution** (→ 10.11), which keeps keys in your own wallet.
2. **Gate:** if you can't state your risk limits (per-trade size, daily loss, max positions), you're not ready to automate. Go back to 14.9 and 8.16.
3. **Gate:** if the strategy hasn't been paper-traded (self-built) or tested at minimum size (off-the-shelf), it doesn't get real size (→ 23.29).

**Phase 1: Choose the tool**
4. **Off-the-shelf:** shortlist using the comparison matrix (→ 23.16); prefer tools with a long track record, clear custody model, transparent fees and documented incident history (→ 23.4, 23.5) ⏳.
5. **Verify the genuine link** from at least two independent official sources (the project's verified X account, docs and pinned messages), then bookmark it. Never use links from DMs, replies, ads or search ads (→ 23.24, 2.11).
6. **Self-built:** follow the 23.25 architecture; start with data + logging + alerts, and add execution last.
7. **Gate:** reject any tool or code that asks for your **seed phrase**, a vault wallet's key or unlimited approvals, or that arrived as an unsolicited "free bot" (→ 9.11, 23.24).

**Phase 2: Wallet & security setup**
8. **Create dedicated trading wallet(s)** for the tool, with a seed separate from your vault (→ 2.8). Never connect or import a vault wallet.
9. **Export and back up** any bot-generated private key immediately, offline, so you can recover funds if the bot disappears (→ 23.6).
10. **Enable every account protection:** 2FA (authenticator app, not SMS) on the bot/terminal account, Telegram (cloud password), email, exchange, cloud and GitHub (→ 2.14).
11. **Fund with a fixed working balance** you can lose completely, and set a sweep schedule that moves profits to the vault.
12. **Self-built:** keys from a secret manager or env vars, never in code; `.env` in `.gitignore`; secret scanning on; dependencies pinned; signer isolated where possible (→ 23.28).
13. **Write down** (offline) which wallets exist, what each is for, its cap, and where its key lives.

**Phase 3: Configure**
14. **Set slippage deliberately** per context: tight for liquid tokens, wider only when needed for thin pools, never "auto" without a cap (→ 5.8).
15. **Set priority fee and tip caps** proportional to trade size, and count them as P&L (→ 5.9, 23.20).
16. **Enable MEV protection** where available and understand what it actually does on that chain (→ 5.10, 23.20) ⏳.
17. **Set default TP/SL and auto-sell rules** before the first trade, not during it (→ 23.18).
18. **Configure risk limits in the tool where possible** (max buy, daily limits), and in your own written rules where not.
19. **Self-built:** run with `DRY_RUN=true`; check the kill switch, circuit breakers and alerts in paper mode; and test the kill switch once before going live (→ 23.30).

**Phase 4: Pre-trade (every trade)**
20. **Run the rug gates and score** (→ 17.26, 17.32). Any hard-gate failure = no trade, regardless of what the bot or a caller says.
21. **Run the opportunity score** (→ 18.25) and decide size from the combined risk/opportunity picture (→ 17.30).
22. **Check liquidity and price impact** for both your entry *and* your planned exit size (→ 5.11, 10.4).
23. **Check sell-ability:** simulate or test-sell a tiny amount on suspicious tokens; check taxes, freeze authority and transfer hooks (→ 9.4, 19).
24. **Check the tool's health:** is it degraded, rate-limited or having an outage (→ 23.23)? A degraded tool is a reason to skip the trade.
25. **Gate:** if you're tilted, tired or chasing a loss, no trade (→ 14).

**Phase 5: Execute & manage**
26. **Execute at the pre-decided size**, using presets rather than typing amounts under pressure.
27. **Verify the fill on the explorer:** amount received, fees paid, and signs of being sandwiched (same signer immediately before and after you) (→ 5.10, 23.22).
28. **Set or confirm the exits on the tool** (TP/SL, trailing stop) immediately after the fill, and check they're actually active.
29. **Monitor with alerts, not by staring at charts:** dev or whale sells, liquidity drops, holder concentration changes (→ 17.27).
30. **Self-built:** watch the health metrics (landing rate, slippage, data lag) and leave the breakers alone; don't override them mid-session.

**Phase 6: Exit & reconcile**
31. **Exit by plan:** TP ladder, stop-loss or time stop; mid-trade rug signals trigger the exit protocol (→ 17.28).
32. **Confirm the sell landed** and the proceeds arrived. Stuck or failed sells need the troubleshooting path (→ 5.14, 23.23), not panicked repeated clicks with ever-higher slippage.
33. **Revoke approvals** on EVM bot wallets after exiting positions you won't trade again (→ 2.9).
34. **Sweep profits** above the working balance to the vault on schedule.
35. **Reconcile balances** against the tool's or bot's records; investigate any mismatch.

**Phase 7: Review & maintain**
36. **Journal every trade** with tool, fees, slippage, landing time, outcome and lesson (→ 8.16). Fees and failed transactions are part of P&L.
37. **Weekly:** compare realised fills with quotes, total fees as % of volume, landing rate and rule violations. If fees or slippage eat most of the edge, change tools or stop.
38. **Monthly:** re-verify the tool's status, ownership, fees and incident news ⏳; rotate keys if anything changed; test the kill switch and restore from backup (self-built).
39. **After any tool update or API change:** paper/dry-run again before full size (→ 23.26, 23.27).
40. **Keep tax records** complete and exportable: every swap, fee and transfer between your own wallets (→ 12.2, 12.5).

**Incident-response branch (can interrupt any phase)**
41. **Trigger:** unexplained outflow, suspected phishing, a tool's announced exploit, a runaway bot or a lost device.
42. **Stop:** kill switch or stop all automations; pause entries everywhere.
43. **Secure:** move remaining funds from affected wallets to a **fresh** wallet created on a clean device; revoke EVM approvals (→ 2.16).
44. **Rotate:** bot keys, API keys, Telegram/terminal sessions, passwords and 2FA where compromised.
45. **Record and report:** document everything with timestamps and transaction hashes. In England, Wales and Northern Ireland, report to **Report Fraud**, the City of London Police service that replaced Action Fraud from December 2025 (in Scotland, Police Scotland on 101) ⏳, and beware "recovery" scammers who follow (→ 9.12).
46. **Post-mortem:** root cause, fix and SOP update before resuming (→ 17.29).

**Why it's good**
- Converts lessons from every earlier section into one repeatable routine.
- Makes custody and security decisions once, calmly, instead of mid-trade.
- Works for any tool, so switching from a Telegram bot to a terminal to your own code doesn't reset your discipline.
- The review phase catches slow bleeds (fees, slippage, failed transactions) that individual trades hide.

**Why it's bad / risks / limitations**
- It's slower than "click buy". In the fastest launch races the SOP will cost you entries, which is by design.
- A checklist followed mechanically without understanding can still miss a novel scam. Keep reading the scam-evolution topics (→ 17.31, 23.24).
- Tool facts go out of date quickly ⏳. The SOP's tool-specific steps need re-verification, not memorisation.
- No protocol makes meme coins safe: most tokens still go to zero, and the SOP only limits how much of that you absorb (→ 17.30).

**Expert notes**
- **Print the gates** (steps 2, 3, 7, 20, 25) and keep them visible. Gates fail in practice through skipping, not misunderstanding.
- **Treat every new tool as untrusted for its first two weeks:** minimum size, small balance, extra verification of every fill.
- **Diversify infrastructure, not just positions:** a backup tool and a backup RPC (and, for self-built, a manual way to sell via a normal wallet) mean one outage doesn't trap you.
- **Make "do nothing" a valid, logged outcome.** Many of the best days for a meme bankroll are the days the SOP said no.
- **Measure the SOP itself:** track how often each gate blocked a trade and what those tokens did afterwards. That's how you tune gates with evidence (→ 17.29).

**Worked example (hypothetical)**
- A UK trader moves from a Telegram bot to a self-built Solana bot. Phases 0–2: the goal is discipline (automated TP/SL on manually chosen tokens), with a new wallet, a 2 SOL working balance, keys in a secret manager and the signer isolated.
- Phase 3: three weeks of dry runs reveal a decimals bug for one token standard, which is fixed. Phase 4–6: live at 0.1 SOL per trade with exits automated; one trade is skipped because the sell simulation failed (later confirmed as a honeypot).
- Phase 7: the weekly review shows fees at 4% of volume, driven by an uncapped priority-fee percentile. Capping it halves fees with no measurable change in landing rate. The incident branch has never been used, but the kill switch is tested monthly.

**Related**
→ 2.8 Wallet architecture · → 2.16 If you're hacked · → 5.8 Slippage · → 8.16 Trading journal · → 14.9 Bankroll · → 16 Checklists · → 17.32 Master rug-avoidance protocol · → 18.32 Early-winner protocol · → 23.6 Setting up your first bot safely · → 23.16 Choosing a tool

---

## Part summary — key takeaways

- Build a bot as a **pipeline** (data → signal → risk → execution → logging) with one state store, and design every module to **fail closed**.
- The **risk engine has the final veto** and lives in config the strategy can't change; most kill states block entries but still allow exits.
- **Start alert-only**, then paper, then tiny live size. Most traders get most of the benefit from alerts plus manual execution.
- On Solana, Jupiter's documented API has moved to **Swap API V2** (`/order` + `/execute`, or `/build` for self-assembly) and old v6/v1 endpoints are retired or deprecated ⏳. Check current docs before coding.
- **Simulate before every send**, sign locally, cap priority fees and tips in lamports, and track blockhash expiry.
- **Simulate the sell path too:** a buy that simulates fine says nothing about whether you can exit.
- On EVM, **allow-list router addresses**, approve exact amounts, send swaps through a **private RPC** where available, and run a **persistent nonce manager** ⏳.
- **Keys:** dedicated bot wallets, small working balances, profit sweeps, secrets from env vars or a secret manager, never in code, logs or chats; isolate the signer and pin dependencies.
- **Supply-chain attacks and fake "free bots" are real key-theft channels**, as the compromised `@solana/web3.js` releases of December 2024 showed.
- **Backtests in meme coins are biased optimistic:** survivorship, look-ahead, unrealistic fills, ignored latency, fees, failed transactions and MEV. Model them pessimistically and test out-of-sample.
- **Paper trading** validates the pipeline; only tiny live trades reveal true execution cost.
- **Monitoring** needs structured logs with correlation IDs, health metrics, severity-based alerts, an external heartbeat and an independent wallet watcher.
- **Kill switches** must be multi-channel, tested regularly, and **manually reset** after tripping.
- **Never build** sandwich/front-running, wash-trading/volume, spoofing, pump-coordination or exploit bots. They harm other people and are unlawful or likely to become so.
- **UK:** fraud, proceeds-of-crime and computer-misuse law apply now; the FCA's crypto market-abuse regime (MARC) is scheduled to go live on **25 October 2027** ⏳.
- **The master SOP** (23.32) applies to every tool: decide → choose → secure → configure → pre-trade → execute → exit → review, with an incident branch.

## Quick-reference card

| Area | Do | Don't |
|---|---|---|
| Architecture | Pipeline, single state store, separate risk veto, fail closed | Let strategy code call the signer directly |
| Build order | Data + logs → alerts → paper → tiny live → scale | Go live on day one |
| Solana exec ⏳ | Quote → validate → build → simulate → sign → send → confirm; cap fees; track blockhash | Copy v6-era tutorials; uncapped "auto" fees |
| EVM exec ⏳ | Allow-list routers, exact approvals, `eth_call` simulation, private RPC, nonce manager | Unlimited approvals; public mempool for big swaps |
| Keys | Dedicated wallet, small balance, sweeps, secret manager/env, isolated signer, pinned deps | Hard-code, commit, log or paste keys anywhere |
| Backtesting | Survivorship-free data, latency + fees + MEV haircut, out-of-sample | Screener "top" lists, candle-close fills |
| Monitoring | Structured logs, heartbeat, wallet watcher, severity alerts, daily summary | Alert on everything; monitor only on the bot's own box |
| Kill switch | Multi-channel, tiered (pause / flatten / hard stop), tested monthly, manual reset | Auto-resume after a loss limit |
| Ethics/law ⏳ | Trade your own capital on your own signals; disclose; keep records | Sandwich, wash trade, spoof, front-run followers, exploit bugs |
| Incident | Stop → secure funds to fresh wallet → revoke → rotate → report → post-mortem | Panic-click; trust "recovery" services |

**Golden rules:** dedicated wallet · simulate before send · caps on everything · tested kill switch · never hard-code keys · never manipulate · check current docs ⏳ · not financial advice.
