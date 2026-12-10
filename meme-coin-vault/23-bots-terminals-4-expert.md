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
