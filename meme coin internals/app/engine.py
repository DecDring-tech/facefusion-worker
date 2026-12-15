"""The trading engine.

Two strategies (settings.json "strategy"):
  "graduation" (default, the one that tested profitable — see graduation.py):
     buy coins at graduation when >= 21.9 SOL was bought in their launch block; sell at 3x / -50% / 16h.
  "early" (the original experiment below, NOT proven):

Flow for every new pump.fun launch (early strategy):
  1. Creation filter  (dev buy size, dev %, mayhem mode, name/symbol)
  2. Wait entry_delay_seconds (default 10s)
  3. Entry filter     (still on curve, real buying: tx count, market-cap growth
                       in a window, top-holder concentration)
  4. Buy              (paper = simulated on the real curve, live = real tx)
  5. Manage           (take-profit ladder, moonbag to target mcap, stop loss,
                       trailing stop, time stop)
  6. Log everything   (data/launches.csv, data/trades.csv, data/outcomes.csv)

Every threshold is a starting heuristic from the vault (17.x, 18.x, 20.x),
not a proven edge. Paper-trade first and let the CSVs tell you what works.
"""
import asyncio
import csv
import json
import os
import time
from collections import deque
from datetime import datetime, timezone

import websockets

import chain as ch

HERE = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(os.path.dirname(HERE), "data")


def now_iso():
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")


class CsvLog:
    def __init__(self, name, fields):
        os.makedirs(DATA_DIR, exist_ok=True)
        self.path = os.path.join(DATA_DIR, name)
        self.fields = fields
        if not os.path.exists(self.path):
            with open(self.path, "w", newline="", encoding="utf-8") as f:
                csv.DictWriter(f, fieldnames=fields).writeheader()

    def write(self, row):
        with open(self.path, "a", newline="", encoding="utf-8") as f:
            csv.DictWriter(f, fieldnames=self.fields, extrasaction="ignore").writerow(row)


class Engine:
    def __init__(self, settings, keypair, api_keys, key_error=None):
        self.s = settings
        self.keypair = keypair
        self.key_error = key_error
        self.api_keys = api_keys
        self.chain = ch.Chain(api_keys.get("helius"), settings["rpc_requests_per_second_public"],
                              settings["rpc_requests_per_second_helius"])
        self.loop = None
        self.running = False
        self.mode = "paper"
        self.paper_balance = float(settings["paper_starting_balance_sol"])
        self.wallet_sol = None
        self.positions = {}
        self.closed = deque(maxlen=500)
        self.closed_path = os.path.join(DATA_DIR, "closed_trades.jsonl")   # history survives restarts
        if os.path.exists(self.closed_path):
            try:
                from graduation import canonical_pool
                for line in open(self.closed_path, encoding="utf-8").readlines()[-500:]:
                    c = json.loads(line)
                    if not c.get("pool") and str(c.get("mint", "")).endswith("pump"):
                        try:
                            c["pool"] = canonical_pool(c["mint"])
                        except Exception:  # noqa: BLE001
                            pass
                    self.closed.appendleft(c)
            except (OSError, ValueError):
                pass
        self.log_lines = deque(maxlen=300)
        self.day = datetime.now(timezone.utc).date()
        self.day_pnl = 0.0
        self.total_pnl = {"paper": 0.0, "live": 0.0}
        self.stats = {"seen": 0, "passed_creation": 0, "evaluated": 0, "passed_entry": 0,
                      "bought": 0, "skipped_busy": 0, "wins": 0, "losses": 0,
                      "missed_unreadable": 0, "fit_too_late": 0}
        self.pending_evals = 0
        self._rebuild_totals()
        self.recorder = None
        self.feed_status = "not connected"
        self.launch_log = CsvLog("launches.csv", [
            "time", "mint", "symbol", "name", "stage", "decision", "reason", "dev_buy_sol",
            "dev_pct", "mcap_sol_create", "mcap_sol_entry", "growth_pct", "txs", "top1_pct",
            "top10_pct", "age_s"])
        self.trade_log = CsvLog("trades.csv", [
            "time", "mode", "mint", "symbol", "side", "reason", "sol", "tokens", "multiple",
            "mcap_usd", "pnl_sol", "signature"])
        self.outcome_log = CsvLog("outcomes.csv", [
            "time", "mint", "symbol", "decision", "mcap_sol_at_decision", "check_min",
            "mcap_usd", "multiple_vs_decision", "graduated"])
        if key_error:
            self.log(f"⚠️ {key_error}")
        self.log(f"Using {self.chain.rpc_name}.")
        if not api_keys.get("helius"):
            self.log("Tip: add a free HELIUS_API_KEY in keys/api keys required.txt for speed and reliability.")

    # ------------------------------------------------------------------ util
    def _rebuild_totals(self):
        """Wins, losses, today's and total profit, and the practice balance — rebuilt from the saved trade
        history so they survive restarts."""
        reset_at = float(self.s.get("paper_reset_at") or 0)
        today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
        self.stats["wins"] = self.stats["losses"] = 0
        self.total_pnl = {"paper": 0.0, "live": 0.0}
        self.day_pnl = 0.0
        for c in self.closed:
            ts = c.get("ts")
            if ts is None:
                try:
                    ts = datetime.strptime(f"{c.get('date')} {c.get('time')}", "%Y-%m-%d %H:%M:%S").replace(
                        tzinfo=timezone.utc).timestamp()
                except (TypeError, ValueError):
                    ts = 0
            mode, pnl = c.get("mode", "paper"), float(c.get("pnl_sol") or 0)
            if mode == "paper" and ts < reset_at:
                continue                     # before the practice balance was last reset
            self.stats["wins" if pnl > 0 else "losses"] += 1
            self.total_pnl[mode] = self.total_pnl.get(mode, 0.0) + pnl
            if c.get("date") == today or (ts and datetime.fromtimestamp(ts, timezone.utc).strftime("%Y-%m-%d") == today):
                self.day_pnl += pnl
        self.paper_balance = float(self.s["paper_starting_balance_sol"]) + self.total_pnl["paper"]

    def now(self):
        return now_iso()

    def log(self, msg):
        self.log_lines.appendleft(f"{datetime.now().strftime('%H:%M:%S')}  {msg}")

    def _roll_day(self):
        today = datetime.now(timezone.utc).date()
        if today != self.day:
            self.day, self.day_pnl = today, 0.0

    def live_ready(self):
        if not self.keypair and self.key_error:
            return False, f"Wallet key problem: {self.key_error}"
        if not self.keypair:
            return False, ("Live needs your bot wallet's secret key: paste it after PHANTOM_SECRET_KEY= in "
                           "keys/wallet secret key.txt, save, then restart the bot.")
        if not self.api_keys.get("helius"):
            return False, "Live needs HELIUS_API_KEY in keys/api keys required.txt (then restart the bot)."
        return True, None

    def balance(self):
        return self.paper_balance if self.mode == "paper" else (self.wallet_sol or 0.0)

    # ------------------------------------------------------------ controls
    # (called from the web-server thread)
    def cmd_start(self):
        self.running = True
        what = ("graduations (buying coins with heavy launch-block buying; sell 3x / -50% / 16h)"
                if self.s.get("strategy") == "graduation" else "new launches")
        self.log(f"▶️ STARTED in {self.mode.upper()} mode. Watching {what}…")

    def cmd_stop(self):
        self.running = False
        self.log("⏸️ Stopped buying. Open positions are still managed (use Sell all to exit).")

    def cmd_set_mode(self, mode, confirmed):
        if mode == self.mode:
            return True, None
        if self.positions:
            return False, "Close all open positions before switching mode."
        if mode == "live":
            ok, why = self.live_ready()
            if not ok:
                return False, why
            if not confirmed:
                return False, "Tick the confirmation box to enable LIVE trading."
        self.running = False
        self.mode = mode
        self.log(f"Mode set to {mode.upper()}. Press Start to begin.")
        return True, None

    EDITABLE = {  # key: (min, max, cast)
        "paper_starting_balance_sol": (0.1, 100000, float), "buy_amount_sol": (0.01, 50, float),
        "max_open_positions": (1, 100, int), "daily_loss_limit_sol": (0.01, 10000, float),
        "grad_take_profit_multiple": (1.2, 50, float), "grad_stop_multiple": (0.05, 0.95, float),
        "grad_max_hold_hours": (0.5, 72, float),
    }

    def cmd_settings(self, data):
        """Change money settings from the control page; saved to settings.local.json (never committed)."""
        changed = {}
        for k, (lo, hi, cast) in self.EDITABLE.items():
            if k not in data or data[k] in ("", None):
                continue
            try:
                v = cast(float(data[k]))
            except (TypeError, ValueError):
                return False, f"{k}: not a number"
            if not lo <= v <= hi:
                return False, f"{k} must be between {lo} and {hi}"
            changed[k] = v
        if "paper_starting_balance_sol" in changed and changed["paper_starting_balance_sol"] != self.s.get(
                "paper_starting_balance_sol"):
            if self.positions and self.mode == "paper":
                return False, "Close open paper positions before changing the practice balance."
            self.paper_balance = changed["paper_starting_balance_sol"]
            self.total_pnl["paper"] = 0.0
            changed["paper_reset_at"] = time.time()     # practice results count from here
        self.s.update(changed)
        local = os.path.join(HERE, "settings.local.json")
        try:
            cur = json.load(open(local, encoding="utf-8")) if os.path.exists(local) else {}
        except ValueError:
            cur = {}
        cur.update(changed)
        with open(local, "w", encoding="utf-8") as f:
            json.dump(cur, f, indent=2)
        if changed:
            self.log("⚙️ Settings saved: " + ", ".join(f"{k}={v}" for k, v in changed.items()))
        return True, None

    def cmd_sell_all(self):
        if self.loop:
            for mint in list(self.positions):
                asyncio.run_coroutine_threadsafe(self._sell(mint, None, "manual sell all"), self.loop)
        self.running = False
        self.log("🛑 Selling all positions and stopping.")

    # -------------------------------------------------------------- snapshot
    def snapshot(self):
        wins, losses = self.stats["wins"], self.stats["losses"]
        return {
            "running": self.running, "mode": self.mode,
            "wallet": str(self.keypair.pubkey()) if self.keypair else None,
            "wallet_sol": self.wallet_sol, "paper_balance": round(self.paper_balance, 4),
            "balance": round(self.balance(), 4), "day_pnl": round(self.day_pnl, 4),
            "total_pnl": {k: round(v, 4) for k, v in self.total_pnl.items()},
            "win_rate": round(100 * wins / (wins + losses), 1) if wins + losses else None,
            "stats": dict(self.stats), "feed": self.feed_status, "rpc": self.chain.rpc_name,
            "sol_usd": self.chain.sol_usd, "live_ready": self.live_ready()[0], "live_why": self.live_ready()[1],
            "strategy": self.s.get("strategy", "early"),
            "research": ({"recorded": self.recorder.stats.get("finished", 0),
                          "tracking": len(self.recorder.tokens)} if self.recorder else None),
            "settings": {k: self.s.get(k) for k in self.EDITABLE},
            "positions": [{
                "symbol": p["symbol"], "mint": p["mint"], "pool": p.get("pool"), "multiple": round(p["multiple"], 2),
                "peak": round(p["peak"], 2), "value_sol": round(p["value_sol"], 4),
                "cost_sol": round(p["cost_sol"], 4), "realized_sol": round(p["realized_sol"], 4),
                "pnl_sol": round(p["value_sol"] + p["realized_sol"] - p["cost_sol"], 4),
                "pnl_pct": round(100 * ((p["value_sol"] + p["realized_sol"]) / p["cost_sol"] - 1), 1)
                if p["cost_sol"] else 0,
                "mcap_usd": round(p["mcap_usd"] or 0), "entry_mcap_usd": round(p.get("entry_mcap_usd") or 0),
                "graduated": p["graduated"], "opened": datetime.fromtimestamp(p["opened"]).strftime("%H:%M:%S"),
                "age_min": round((time.time() - p["opened"]) / 60, 1),
                "tp_value": round(p["cost_sol"] * self.s.get("grad_take_profit_multiple", 3), 4),
                "stop_value": round(p["cost_sol"] * self.s.get("grad_stop_multiple", 0.5), 4),
                "left_h": round(max(0, self.s.get("grad_max_hold_hours", 16) - (time.time() - p["opened"]) / 3600), 1)
                if p.get("strategy") == "graduation" else None,
                "why": p.get("why", ""),
                "left_pct": round(100 * p["tokens_left"] / p["tokens_orig"]) if p["tokens_orig"] else 0,
            } for p in self.positions.values()],
            "closed": list(self.closed)[:40],
            "log": list(self.log_lines)[:120],
        }

    # ------------------------------------------------------------------ run
    async def run(self):
        self.loop = asyncio.get_running_loop()
        if self.s.get("strategy") == "graduation":
            from graduation import GraduationFeed
            self.log("Strategy: GRADUATION (tested: +15–19% per trade on past coins, most trades lose, "
                     "a third hit 3x). Practice in PAPER mode first.")
            await asyncio.gather(GraduationFeed(self).run(), self._manage_loop(), self._wallet_loop())
        else:
            await asyncio.gather(self._feed(), self._manage_loop(), self._wallet_loop())

    async def _wallet_loop(self):
        while True:
            try:
                await self.chain.sol_price_usd()
                if self.keypair:
                    self.wallet_sol = await self.chain.sol_balance(str(self.keypair.pubkey()))
            except Exception as e:  # noqa: BLE001
                self.log(f"Wallet/price refresh issue: {e}")
            await asyncio.sleep(20)

    async def _feed(self):
        backoff = 2
        while True:
            try:
                async with websockets.connect(ch.PUMPPORTAL_WS, open_timeout=20, ping_interval=20) as ws:
                    await ws.send(json.dumps({"method": "subscribeNewToken"}))
                    self.feed_status = "connected"
                    self.log("📡 Connected to the live pump.fun launch feed.")
                    backoff = 2
                    async for raw in ws:
                        msg = json.loads(raw)
                        if msg.get("txType") == "create" and msg.get("mint"):
                            self.stats["seen"] += 1
                            if not msg.get("bondingCurveKey") or msg.get("vSolInBondingCurve") is None:
                                continue   # non-SOL-quoted / new-format launch: price maths assumes SOL
                            if self.running:
                                self._on_create(msg)
            except Exception as e:  # noqa: BLE001
                self.feed_status = f"reconnecting ({e.__class__.__name__})"
                await asyncio.sleep(backoff)
                backoff = min(backoff * 2, 60)

    # ---------------------------------------------------------- entry logic
    def _on_create(self, m):
        s = self.s
        dev_sol = float(m.get("solAmount") or 0)
        dev_pct = 100 * float(m.get("initialBuy") or 0) / ch.TOTAL_SUPPLY
        row = {"time": now_iso(), "mint": m["mint"], "symbol": m.get("symbol", ""),
               "name": m.get("name", ""), "stage": "creation", "dev_buy_sol": round(dev_sol, 4),
               "dev_pct": round(dev_pct, 2), "mcap_sol_create": round(float(m.get("marketCapSol") or 0), 2)}
        reason = None
        if not m.get("name") or not m.get("symbol"):
            reason = "missing name/symbol"
        elif s.get("filter_skip_mayhem_mode") and m.get("is_mayhem_mode"):
            reason = "mayhem mode"
        elif dev_sol >= 50 or dev_pct >= 50:
            reason = f"scripted launch: creator bought {dev_sol:.0f} SOL / {dev_pct:.0f}% (fake-cap template)"
        elif dev_sol > s["filter_max_dev_buy_sol"]:
            reason = f"dev bought {dev_sol:.2f} SOL"
        elif dev_pct > s["filter_max_dev_buy_pct"]:
            reason = f"dev holds {dev_pct:.1f}%"
        if reason:
            self.launch_log.write({**row, "decision": "reject", "reason": reason})
            return
        self.stats["passed_creation"] += 1
        if self.pending_evals >= 6:
            self.stats["skipped_busy"] += 1
            self.launch_log.write({**row, "decision": "skip", "reason": "busy (RPC budget)"})
            return
        self.pending_evals += 1
        asyncio.get_running_loop().create_task(self._evaluate(m, row, time.time()))

    async def _evaluate(self, m, row, created):
        s = self.s
        try:
            await asyncio.sleep(max(0, created + s["entry_delay_seconds"] - time.time()))
            self.stats["evaluated"] += 1
            curve = await self.chain.get_curve(m["bondingCurveKey"])
            row.update({"stage": "entry", "age_s": round(time.time() - created, 1)})
            if not curve:
                return self._reject(row, "curve not readable")
            if curve["complete"]:
                return self._reject(row, "already graduated")
            mc_now = ch.mcap_sol(curve)
            mc_create = float(m.get("marketCapSol") or mc_now)
            growth = 100 * (mc_now / mc_create - 1) if mc_create else 0
            row.update({"mcap_sol_entry": round(mc_now, 2), "growth_pct": round(growth, 1)})
            if growth < s["filter_min_mcap_growth_pct"]:
                return self._reject(row, f"weak buying (+{growth:.0f}%)", m, mc_now)
            if growth > s["filter_max_mcap_growth_pct"]:
                return self._reject(row, f"already pumped (+{growth:.0f}%)", m, mc_now)
            txs = await self.chain.tx_count(m["bondingCurveKey"])
            row["txs"] = txs
            if txs < s["filter_min_txs_at_entry"]:
                return self._reject(row, f"only {txs} txs", m, mc_now)
            holders = None
            try:
                holders = await self.chain.largest_holders(m["mint"])
            except Exception:  # noqa: BLE001
                if self.api_keys.get("helius"):
                    return self._reject(row, "couldn't check holders", m, mc_now)
                if not getattr(self, "_warned_holders", False):
                    self._warned_holders = True
                    self.log("ℹ️ Public Solana RPC blocks the holder check, so it's being skipped. "
                             "Add a free HELIUS_API_KEY to enable it.")
            if holders is not None:
                raw_supply = ch.TOTAL_SUPPLY * 10 ** ch.TOKEN_DECIMALS
                others = list(holders)
                for i, amt in enumerate(others):          # drop the curve's own token account
                    if curve["real_tok"] and abs(amt - curve["real_tok"]) <= 0.005 * curve["real_tok"]:
                        others.pop(i)
                        break
                top1 = 100 * (others[0] if others else 0) / raw_supply
                top10 = 100 * sum(others[:10]) / raw_supply
                row.update({"top1_pct": round(top1, 2), "top10_pct": round(top10, 2)})
                if top1 > s["filter_max_top_holder_pct"]:
                    return self._reject(row, f"top holder {top1:.1f}%", m, mc_now)
                if top10 > s["filter_max_top10_pct"]:
                    return self._reject(row, f"top10 hold {top10:.1f}%", m, mc_now)
            # ---- passed every filter ----
            self.stats["passed_entry"] += 1
            ok, why = self._can_open()
            if not ok:
                return self._reject(row, f"passed filters but {why}", m, mc_now, decision="pass-no-buy")
            self.launch_log.write({**row, "decision": "BUY", "reason": "passed all filters"})
            self._track_outcome(m, mc_now, "BUY")
            await self._buy(m, curve, mc_now)
        except Exception as e:  # noqa: BLE001
            self._reject(row, f"error: {e.__class__.__name__}: {str(e)[:80]}")
        finally:
            self.pending_evals -= 1

    def _reject(self, row, reason, m=None, mc_now=None, decision="reject"):
        self.launch_log.write({**row, "decision": decision, "reason": reason})
        if row.get("stage") == "entry":
            self.log(f"· skipped {row.get('symbol', '?')}: {reason}")
        if m is not None and mc_now:
            self._track_outcome(m, mc_now, decision)

    def _can_open(self):
        self._roll_day()
        s = self.s
        if not self.running:
            return False, "bot stopped"
        if len(self.positions) >= s["max_open_positions"]:
            return False, "max positions open"
        if self.day_pnl <= -abs(s["daily_loss_limit_sol"]):
            if self.running:
                self.running = False
                self.log(f"🧯 Daily loss limit ({s['daily_loss_limit_sol']} SOL) hit. Buying stopped for today.")
            return False, "daily loss limit"
        need = s["buy_amount_sol"] + s["priority_fee_sol"] + s["keep_sol_reserve"]
        if self.balance() < need:
            return False, f"balance below {need:.3f} SOL"
        return True, None

    # ------------------------------------------------------------- trading
    async def _buy(self, m, curve, mc_now):
        s, mint, sym = self.s, m["mint"], m.get("symbol", "?")
        cost = s["buy_amount_sol"] + s["priority_fee_sol"]
        sig = ""
        if self.mode == "paper":
            tokens = ch.tokens_out_for_sol(curve, s["buy_amount_sol"], s["paper_fee_pct"])
            self.paper_balance -= cost
        else:
            sig = await self.chain.trade_local(self.keypair, "buy", mint, s["buy_amount_sol"], True,
                                               s["slippage_pct"], s["priority_fee_sol"])
            ok, err = await self.chain.confirm(sig)
            if not ok:
                self.log(f"❌ Live buy {sym} failed: {err}")
                return
            tokens = 0
            for _ in range(5):
                tokens = await self.chain.token_balance_raw(str(self.keypair.pubkey()), mint)
                if tokens:
                    break
                await asyncio.sleep(1.5)
            if not tokens:
                self.log(f"❌ Live buy {sym}: confirmed but no tokens found.")
                return
        sol_usd = await self.chain.sol_price_usd()
        self.positions[mint] = {
            "mint": mint, "symbol": sym, "curve_key": m["bondingCurveKey"], "opened": time.time(),
            "cost_sol": cost, "tokens_orig": tokens, "tokens_left": tokens, "realized_sol": 0.0,
            "entry_price": cost / tokens, "multiple": 1.0, "peak": 1.0, "value_sol": s["buy_amount_sol"],
            "rungs_done": set(), "graduated": False, "mcap_usd": mc_now * sol_usd, "fails": 0,
        }
        self.stats["bought"] += 1
        self.trade_log.write({"time": now_iso(), "mode": self.mode, "mint": mint, "symbol": sym, "side": "BUY",
                              "reason": "entry", "sol": round(cost, 5), "tokens": tokens,
                              "multiple": 1.0, "mcap_usd": round(mc_now * sol_usd), "signature": sig})
        self.log(f"🟢 BUY {sym} for {s['buy_amount_sol']} SOL at ~${mc_now * sol_usd:,.0f} mcap ({self.mode}).")

    async def _grad_buy(self, mint, lb):
        """Buy a graduated coin (paper: real Jupiter quote; live: real transaction signed on this computer)."""
        s = self.s
        sym = mint[:6]
        cost = s["buy_amount_sol"] + s["priority_fee_sol"]
        sig = ""
        if self.mode == "paper":
            tokens = 0
            for _ in range(4):                    # a brand-new pool can take a few seconds to be quotable
                try:
                    tokens = await self.chain.jup_buy_tokens(mint, s["buy_amount_sol"])
                    break
                except Exception:  # noqa: BLE001
                    await asyncio.sleep(3)
            if not tokens:
                self.log(f"· {sym}: no price quote yet, skipped")
                return
            self.paper_balance -= cost
        else:
            try:
                sig = await self.chain.trade_local(self.keypair, "buy", mint, s["buy_amount_sol"], True,
                                                   s["slippage_pct"], s["priority_fee_sol"])
                ok, err = await self.chain.confirm(sig)
            except Exception as ex:  # noqa: BLE001
                ok, err = False, str(ex)[:120]
            if not ok:
                self.log(f"❌ Live buy {sym} failed: {err}")
                return
            tokens = 0
            for _ in range(5):
                tokens = await self.chain.token_balance_raw(str(self.keypair.pubkey()), mint)
                if tokens:
                    break
                await asyncio.sleep(1.5)
            if not tokens:
                self.log(f"❌ Live buy {sym}: confirmed but no tokens found.")
                return
        sol_usd = await self.chain.sol_price_usd()
        self.positions[mint] = {
            "mint": mint, "symbol": sym, "curve_key": None, "opened": time.time(), "strategy": "graduation",
            "cost_sol": cost, "tokens_orig": tokens, "tokens_left": tokens, "realized_sol": 0.0,
            "entry_price": cost / tokens, "multiple": 1.0, "peak": 1.0, "value_sol": s["buy_amount_sol"],
            "rungs_done": set(), "graduated": True, "mcap_usd": 411 * sol_usd, "fails": 0,
            "entry_mcap_usd": (s["buy_amount_sol"] / (tokens / 10 ** ch.TOKEN_DECIMALS)) * ch.TOTAL_SUPPLY * sol_usd,
            "why": f"{lb['launch_sol']:.0f} SOL bought in launch block",
        }
        try:
            from graduation import canonical_pool
            self.positions[mint]["pool"] = canonical_pool(mint)
        except Exception:  # noqa: BLE001
            pass
        try:
            mc, real_sym = await self.chain.dex_token(mint)
            if real_sym:
                self.positions[mint]["symbol"] = sym = real_sym
        except Exception:  # noqa: BLE001
            pass
        self.stats["bought"] += 1
        self.trade_log.write({"time": now_iso(), "mode": self.mode, "mint": mint, "symbol": sym, "side": "BUY",
                              "reason": f"graduation, launch block {lb['launch_sol']:.1f} SOL", "sol": round(cost, 5),
                              "tokens": tokens, "multiple": 1.0, "signature": sig})
        self.log(f"🟢 BUY {sym}… for {s['buy_amount_sol']} SOL at graduation "
                 f"(launch block {lb['launch_sol']:.0f} SOL) ({self.mode}).")

    async def _manage_loop(self):
        while True:
            for mint in list(self.positions):
                try:
                    await self._manage(mint)
                except Exception as e:  # noqa: BLE001
                    p = self.positions.get(mint)
                    if p:
                        p["fails"] += 1
                        if p["fails"] % 15 == 1:
                            self.log(f"Price check issue on {p['symbol']}: {e.__class__.__name__}")
            await asyncio.sleep(self.s["price_poll_seconds"])

    async def _value(self, p):
        """Current realistic sell value (SOL) of the remaining tokens, plus mcap in USD."""
        sol_usd = await self.chain.sol_price_usd()
        if not p["graduated"]:
            curve = await self.chain.get_curve(p["curve_key"])
            if curve and not curve["complete"]:
                return ch.sol_out_for_tokens(curve, p["tokens_left"], self.s["paper_fee_pct"]), \
                       ch.mcap_sol(curve) * sol_usd
            p["graduated"] = True
            self.log(f"🎓 {p['symbol']} graduated to a DEX. Pricing via Jupiter now.")
        value = await self.chain.jup_sell_value_sol(p["mint"], p["tokens_left"])
        if p.get("strategy") == "graduation" and p["tokens_left"]:
            # market cap from the bot's own live price (same number the profit/loss uses; websites lag)
            return value, (value / (p["tokens_left"] / 10 ** ch.TOKEN_DECIMALS)) * ch.TOTAL_SUPPLY * sol_usd
        mcap = p["mcap_usd"]
        if time.time() - p.get("mcap_at", 0) > 15:
            mcap = await self.chain.dex_mcap_usd(p["mint"]) or mcap
            p["mcap_at"] = time.time()
        return value, mcap

    async def _manage(self, mint):
        p, s = self.positions[mint], self.s
        value, mcap = await self._value(p)
        p["fails"] = 0
        p["value_sol"], p["mcap_usd"] = value, mcap
        price_now = value / p["tokens_left"] if p["tokens_left"] else 0
        p["multiple"] = price_now / p["entry_price"] if p["entry_price"] else 0
        p["peak"] = max(p["peak"], p["multiple"])
        mult = p["multiple"]

        if p.get("strategy") == "graduation":
            if mult >= s["grad_take_profit_multiple"]:
                return await self._sell(mint, None, f"take profit at {mult:.2f}x")
            if mult <= s["grad_stop_multiple"]:
                return await self._sell(mint, None, f"stop at {mult:.2f}x")
            if time.time() - p["opened"] >= s["grad_max_hold_hours"] * 3600:
                return await self._sell(mint, None, f"time limit ({mult:.2f}x after {s['grad_max_hold_hours']}h)")
            return

        if mult <= s["stop_loss_multiple"]:
            return await self._sell(mint, None, f"stop loss at {mult:.2f}x")
        for i, rung in enumerate(s["tp_ladder"]):
            if i not in p["rungs_done"] and mult >= rung["at_multiple"]:
                amt = min(p["tokens_left"], int(p["tokens_orig"] * rung["sell_pct_of_original"] / 100))
                if await self._sell(mint, amt, f"take profit {rung['sell_pct_of_original']}% at {mult:.1f}x"):
                    p["rungs_done"].add(i)
                if mint not in self.positions:
                    return
        if len(p["rungs_done"]) == len(s["tp_ladder"]) and (mcap or 0) >= s["moonbag_target_mcap_usd"]:
            return await self._sell(mint, None, f"🚀 moonbag hit ${mcap:,.0f} target")
        if p["peak"] >= s["trailing_stop_arms_at_multiple"] and \
                mult <= p["peak"] * (1 - s["trailing_stop_from_peak_pct"] / 100):
            return await self._sell(mint, None, f"trailing stop ({mult:.2f}x from {p['peak']:.2f}x peak)")
        if (time.time() - p["opened"]) / 60 >= s["time_stop_minutes"] and mult < s["time_stop_min_multiple"]:
            return await self._sell(mint, None, f"time stop ({mult:.2f}x after {s['time_stop_minutes']}m)")

    async def _sell(self, mint, raw_amount, reason):
        p = self.positions.get(mint)
        if not p or p["tokens_left"] <= 0:
            return False
        if p.get("selling"):
            return False
        p["selling"] = True
        try:
            return await self._sell_inner(p, mint, raw_amount, reason)
        finally:
            p["selling"] = False

    async def _sell_inner(self, p, mint, raw_amount, reason):
        s = self.s
        amount = p["tokens_left"] if raw_amount is None else min(raw_amount, p["tokens_left"])
        frac = amount / p["tokens_left"]
        est_sol = p["value_sol"] * frac
        sig = ""
        if self.mode == "paper":
            got = max(est_sol - s["priority_fee_sol"], 0)
            self.paper_balance += got
        else:
            ui = "100%" if raw_amount is None else amount / 10 ** ch.TOKEN_DECIMALS
            try:
                sig = await self.chain.trade_local(self.keypair, "sell", mint, ui, False,
                                                   s["slippage_pct"], s["priority_fee_sol"])
                ok, err = await self.chain.confirm(sig)
            except Exception as e:  # noqa: BLE001
                ok, err = False, str(e)[:120]
            if not ok:
                self.log(f"❌ Live sell {p['symbol']} failed ({err}). Will retry next check.")
                return False
            got = max(est_sol - s["priority_fee_sol"], 0)   # estimate; wallet balance is the truth
            left = await self.chain.token_balance_raw(str(self.keypair.pubkey()), mint)
            amount = p["tokens_left"] - left
        p["tokens_left"] -= amount
        p["realized_sol"] += got
        p["exit_reason"] = reason
        self.trade_log.write({"time": now_iso(), "mode": self.mode, "mint": mint, "symbol": p["symbol"],
                              "side": "SELL", "reason": reason, "sol": round(got, 5), "tokens": amount,
                              "multiple": round(p["multiple"], 3), "mcap_usd": round(p["mcap_usd"] or 0),
                              "signature": sig})
        self.log(f"🔴 SELL {p['symbol']}: {reason} → {got:.4f} SOL")
        if p["tokens_left"] <= p["tokens_orig"] * 0.001:
            self._close(mint)
        return True

    def _close(self, mint):
        p = self.positions.pop(mint)
        pnl = p["realized_sol"] - p["cost_sol"]
        self._roll_day()
        self.day_pnl += pnl
        self.total_pnl[self.mode] += pnl
        self.stats["wins" if pnl > 0 else "losses"] += 1
        self.closed.appendleft({"time": now_iso()[11:], "ts": time.time(), "symbol": p["symbol"], "mint": p["mint"], "pool": p.get("pool"),
                                "pnl_sol": round(pnl, 4), "x": round(p["realized_sol"] / p["cost_sol"], 2),
                                "peak": round(p["peak"], 2), "mode": self.mode,
                                "opened": datetime.fromtimestamp(p["opened"]).strftime("%H:%M:%S"),
                                "held_min": round((time.time() - p["opened"]) / 60),
                                "cost_sol": round(p["cost_sol"], 4), "got_sol": round(p["realized_sol"], 4),
                                "pnl_pct": round(100 * (p["realized_sol"] / p["cost_sol"] - 1), 1),
                                "entry_mcap_usd": round(p.get("entry_mcap_usd") or 0),
                                "exit_mcap_usd": round(p.get("mcap_usd") or 0),
                                "reason": p.get("exit_reason", "")})
        try:
            os.makedirs(DATA_DIR, exist_ok=True)
            with open(self.closed_path, "a", encoding="utf-8") as f:
                f.write(json.dumps({**self.closed[0], "date": now_iso()[:10]}) + "\n")
        except OSError:
            pass
        self.trade_log.write({"time": now_iso(), "mode": self.mode, "mint": mint, "symbol": p["symbol"],
                              "side": "CLOSED", "reason": "position closed", "sol": round(p["realized_sol"], 5),
                              "pnl_sol": round(pnl, 5), "multiple": round(p["realized_sol"] / p["cost_sol"], 3)})
        self.log(f"{'✅' if pnl > 0 else '⚪'} CLOSED {p['symbol']}: {pnl:+.4f} SOL "
                 f"({p['realized_sol'] / p['cost_sol']:.2f}x, peak {p['peak']:.1f}x)")

    # ---------------------------------------------------- outcome tracking
    def _track_outcome(self, m, mc_decision, decision):
        if not self.s.get("track_outcomes"):
            return
        for minutes in self.s["outcome_check_minutes"]:
            asyncio.get_running_loop().create_task(self._outcome(m, mc_decision, decision, minutes))

    async def _outcome(self, m, mc_decision, decision, minutes):
        await asyncio.sleep(minutes * 60)
        try:
            sol_usd = await self.chain.sol_price_usd()
            curve = await self.chain.get_curve(m["bondingCurveKey"])
            grad = bool(curve and curve["complete"])
            if curve and not grad:
                mcap_usd = ch.mcap_sol(curve) * sol_usd
            else:
                mcap_usd = await self.chain.dex_mcap_usd(m["mint"]) or 0
            mult = mcap_usd / (mc_decision * sol_usd) if mc_decision else 0
            self.outcome_log.write({"time": now_iso(), "mint": m["mint"], "symbol": m.get("symbol", ""),
                                    "decision": decision, "mcap_sol_at_decision": round(mc_decision, 2),
                                    "check_min": minutes, "mcap_usd": round(mcap_usd),
                                    "multiple_vs_decision": round(mult, 3), "graduated": grad})
        except Exception:  # noqa: BLE001
            pass
