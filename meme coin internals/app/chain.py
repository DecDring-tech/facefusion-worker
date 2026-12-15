"""Solana / pump.fun helpers: RPC calls, bonding-curve maths, local tx signing.

Endpoints and account layouts can change. If something breaks, check:
  - pump.fun bonding curve layout (8-byte discriminator, then u64 virtual
    token reserves, u64 virtual SOL reserves, u64 real token reserves,
    u64 real SOL reserves, u64 total supply, bool complete)
  - PumpPortal docs (pumpportal.fun) for /api/trade-local and the data feed
  - Jupiter docs for the quote endpoint
"""
import asyncio
import base64
import struct
import time

import requests

LAMPORTS = 1_000_000_000
TOKEN_DECIMALS = 6            # pump.fun tokens use 6 decimals
TOTAL_SUPPLY = 1_000_000_000  # pump.fun tokens: 1B supply
SOL_MINT = "So11111111111111111111111111111111111111112"
USDC_MINT = "EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v"
PUMPPORTAL_TRADE_LOCAL = "https://pumpportal.fun/api/trade-local"
PUMPPORTAL_WS = "wss://pumpportal.fun/api/data"
JUP_QUOTE = "https://lite-api.jup.ag/swap/v1/quote"
DEX_TOKENS = "https://api.dexscreener.com/latest/dex/tokens/"


class RateLimiter:
    def __init__(self, per_second):
        self.min_gap = 1.0 / max(per_second, 0.1)
        self.last = 0.0
        self.lock = asyncio.Lock()

    async def wait(self):
        async with self.lock:
            now = time.monotonic()
            gap = self.last + self.min_gap - now
            if gap > 0:
                await asyncio.sleep(gap)
            self.last = time.monotonic()


class Chain:
    def __init__(self, helius_key, rps_public, rps_helius):
        if helius_key:
            self.rpc_url = f"https://mainnet.helius-rpc.com/?api-key={helius_key}"
            self.limiter = RateLimiter(rps_helius)
            self.rpc_name = "Helius"
        else:
            self.rpc_url = "https://api.mainnet-beta.solana.com"
            self.limiter = RateLimiter(rps_public)
            self.rpc_name = "public Solana RPC (slow, rate-limited)"
        self.session = requests.Session()
        self.sol_usd = None
        self.sol_usd_at = 0

    # ---------- low level ----------
    async def rpc(self, method, params, retries=3):
        for attempt in range(retries):
            await self.limiter.wait()
            try:
                r = await asyncio.to_thread(
                    self.session.post, self.rpc_url,
                    json={"jsonrpc": "2.0", "id": 1, "method": method, "params": params},
                    timeout=20)
                if r.status_code == 429:
                    await asyncio.sleep(1.5 * (attempt + 1))
                    continue
                j = r.json()
                if "error" in j:
                    raise RuntimeError(f"RPC {method}: {j['error']}")
                return j.get("result")
            except (requests.RequestException, ValueError):
                await asyncio.sleep(1.0 * (attempt + 1))
        raise RuntimeError(f"RPC {method} failed after {retries} tries")

    async def http_get_json(self, url, params=None):
        r = await asyncio.to_thread(self.session.get, url, params=params, timeout=15)
        r.raise_for_status()
        return r.json()

    # ---------- reads ----------
    async def get_curve(self, curve_key):
        res = await self.rpc("getAccountInfo", [curve_key, {"encoding": "base64", "commitment": "confirmed"}])
        if not res or not res.get("value"):
            return None
        d = base64.b64decode(res["value"]["data"][0])
        if len(d) < 49:
            return None
        vt, vs, rt, rs, ts = struct.unpack_from("<QQQQQ", d, 8)
        return {"v_tok": vt, "v_sol": vs, "real_tok": rt, "real_sol": rs,
                "supply": ts, "complete": bool(d[48])}

    async def tx_count(self, address, limit=100):
        res = await self.rpc("getSignaturesForAddress", [address, {"limit": limit}])
        return len(res or [])

    async def largest_holders(self, mint):
        res = await self.rpc("getTokenLargestAccounts", [mint, {"commitment": "confirmed"}])
        return [int(a["amount"]) for a in (res or {}).get("value", [])]

    async def sol_balance(self, pubkey):
        res = await self.rpc("getBalance", [pubkey, {"commitment": "confirmed"}])
        return (res or {}).get("value", 0) / LAMPORTS

    async def token_balance_raw(self, owner, mint):
        res = await self.rpc("getTokenAccountsByOwner",
                             [owner, {"mint": mint}, {"encoding": "jsonParsed", "commitment": "confirmed"}])
        total = 0
        for acc in (res or {}).get("value", []):
            total += int(acc["account"]["data"]["parsed"]["info"]["tokenAmount"]["amount"])
        return total

    async def sol_price_usd(self):
        if self.sol_usd and time.time() - self.sol_usd_at < 60:
            return self.sol_usd
        try:
            q = await self.http_get_json(JUP_QUOTE, {"inputMint": SOL_MINT, "outputMint": USDC_MINT,
                                                     "amount": str(LAMPORTS), "slippageBps": "50"})
            self.sol_usd = int(q["outAmount"]) / 1e6
            self.sol_usd_at = time.time()
        except Exception:  # noqa: BLE001
            pass
        return self.sol_usd or 150.0

    async def jup_sell_value_sol(self, mint, raw_tokens):
        """Realistic SOL you'd get selling raw_tokens after graduation (includes price impact)."""
        if raw_tokens <= 0:
            return 0.0
        q = await self.http_get_json(JUP_QUOTE, {"inputMint": mint, "outputMint": SOL_MINT,
                                                 "amount": str(int(raw_tokens)), "slippageBps": "500"})
        return int(q["outAmount"]) / LAMPORTS

    async def jup_buy_tokens(self, mint, sol_in):
        """Raw tokens you'd get buying with sol_in SOL right now (real quote: pool fee + price impact)."""
        q = await self.http_get_json(JUP_QUOTE, {"inputMint": SOL_MINT, "outputMint": mint,
                                                 "amount": str(int(sol_in * LAMPORTS)), "slippageBps": "2000"})
        return int(q["outAmount"])

    async def dex_mcap_usd(self, mint):
        mc, _ = await self.dex_token(mint)
        return mc

    async def dex_token(self, mint):
        """(market cap USD, symbol) from DexScreener, or (None, None)."""
        try:
            j = await self.http_get_json(DEX_TOKENS + mint)
            pairs = j.get("pairs") or []
            caps = [p.get("marketCap") or p.get("fdv") or 0 for p in pairs]
            sym = next(((p.get("baseToken") or {}).get("symbol") for p in pairs
                        if (p.get("baseToken") or {}).get("address") == mint), None)
            return (max(caps) if caps else None), sym
        except Exception:  # noqa: BLE001
            return None, None

    # ---------- live trading (signs locally, key never leaves this machine) ----------
    async def trade_local(self, keypair, action, mint, amount, denominated_in_sol,
                          slippage_pct, priority_fee_sol):
        from solders.transaction import VersionedTransaction

        body = {"publicKey": str(keypair.pubkey()), "action": action, "mint": mint,
                "amount": amount, "denominatedInSol": "true" if denominated_in_sol else "false",
                "slippage": slippage_pct, "priorityFee": priority_fee_sol, "pool": "auto"}
        r = await asyncio.to_thread(self.session.post, PUMPPORTAL_TRADE_LOCAL, json=body, timeout=20)
        if r.status_code != 200:
            raise RuntimeError(f"PumpPortal {r.status_code}: {r.text[:200]}")
        tx = VersionedTransaction.from_bytes(r.content)
        signed = VersionedTransaction(tx.message, [keypair])
        sig = await self.rpc("sendTransaction", [base64.b64encode(bytes(signed)).decode(),
                                                 {"encoding": "base64", "skipPreflight": True,
                                                  "maxRetries": 3}])
        return sig

    async def confirm(self, sig, timeout_s=45):
        t0 = time.time()
        while time.time() - t0 < timeout_s:
            res = await self.rpc("getSignatureStatuses", [[sig], {"searchTransactionHistory": False}])
            st = (res or {}).get("value", [None])[0]
            if st:
                if st.get("err"):
                    return False, str(st["err"])
                if st.get("confirmationStatus") in ("confirmed", "finalized"):
                    return True, None
            await asyncio.sleep(1.5)
        return False, "not confirmed in time"


# ---------- bonding-curve maths (constant product on virtual reserves) ----------
def price_sol_per_token(curve):
    return (curve["v_sol"] / LAMPORTS) / (curve["v_tok"] / 10 ** TOKEN_DECIMALS)


def mcap_sol(curve):
    return price_sol_per_token(curve) * TOTAL_SUPPLY


def tokens_out_for_sol(curve, sol_in, fee_pct):
    """Raw tokens received for sol_in SOL after fee."""
    sol_net = sol_in * (1 - fee_pct / 100) * LAMPORTS
    k = curve["v_sol"] * curve["v_tok"]
    new_vsol = curve["v_sol"] + sol_net
    return curve["v_tok"] - k / new_vsol


def sol_out_for_tokens(curve, raw_tokens, fee_pct):
    """SOL received for selling raw_tokens on the curve after fee."""
    k = curve["v_sol"] * curve["v_tok"]
    new_vtok = curve["v_tok"] + raw_tokens
    sol_gross = (curve["v_sol"] - k / new_vtok) / LAMPORTS
    return max(sol_gross * (1 - fee_pct / 100), 0.0)
