"""Reads the two key files in ../keys/. Creates them from templates if missing.

Keys never leave this computer: the secret key is only used to sign
transactions locally. Nothing in this app uploads it anywhere.
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
KEYS_DIR = os.path.join(os.path.dirname(HERE), "keys")
WALLET_FILE = os.path.join(KEYS_DIR, "wallet secret key.txt")
API_FILE = os.path.join(KEYS_DIR, "api keys required.txt")

WALLET_TEMPLATE = """# =====================================================================
#  WALLET SECRET KEY  —  KEEP THIS FILE PRIVATE. NEVER SHARE OR UPLOAD IT.
# =====================================================================
#  Use a FRESH Phantom wallet made only for this bot, holding only money
#  you can afford to lose completely. Never use your main wallet.
#
#  How to get it in Phantom:
#    Settings (gear) -> Manage Accounts -> pick the account ->
#    Show Private Key -> enter password -> copy.
#
#  Paste it after the = sign below (no spaces, no quotes). Save the file.
#  Leave it blank to run in PAPER mode only (fake money, no risk).
# =====================================================================

PHANTOM_SECRET_KEY=
"""

API_TEMPLATE = """# =====================================================================
#  API KEYS REQUIRED  —  KEEP THIS FILE PRIVATE.
# =====================================================================
#  Paste each key after its = sign. Save the file. Restart the bot.
#
#  HELIUS_API_KEY        REQUIRED for LIVE trading, strongly recommended
#                        for paper mode (fast, reliable Solana access).
#                        Free key: sign up at helius.dev -> Dashboard ->
#                        API Keys -> copy the key (just the key, not the URL).
#
#  PUMPPORTAL_API_KEY    OPTIONAL. Not needed to run. Reserved for a faster
#                        live trade feed in a future version (PumpPortal
#                        requires that key's wallet to hold >= 0.02 SOL).
#
#  (ElevenLabs is NOT needed - it is a voice service, not a trading one.)
# =====================================================================

HELIUS_API_KEY=
PUMPPORTAL_API_KEY=
"""


def ensure_key_files():
    os.makedirs(KEYS_DIR, exist_ok=True)
    created = []
    for path, tmpl in ((WALLET_FILE, WALLET_TEMPLATE), (API_FILE, API_TEMPLATE)):
        if not os.path.exists(path):
            with open(path, "w", encoding="utf-8") as f:
                f.write(tmpl)
            created.append(path)
    return created


def _read_kv(path):
    out = {}
    if not os.path.exists(path):
        return out
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            out[k.strip().upper()] = v.strip().strip('"').strip("'")
    return out


def load_keypair():
    """Returns (Keypair or None, error message or None)."""
    from solders.keypair import Keypair

    raw = _read_kv(WALLET_FILE).get("PHANTOM_SECRET_KEY", "")
    if not raw:
        return None, None
    try:
        if raw.startswith("["):
            nums = json.loads(raw)
            return Keypair.from_bytes(bytes(nums)), None
        if not re.fullmatch(r"[1-9A-HJ-NP-Za-km-z]{60,100}", raw):
            return None, "Secret key doesn't look like a Phantom private key (base58)."
        return Keypair.from_base58_string(raw), None
    except Exception as e:  # noqa: BLE001
        return None, f"Couldn't read secret key: {e.__class__.__name__}"


def load_api_keys():
    kv = _read_kv(API_FILE)
    return {
        "helius": kv.get("HELIUS_API_KEY", ""),
        "pumpportal": kv.get("PUMPPORTAL_API_KEY", ""),
    }
