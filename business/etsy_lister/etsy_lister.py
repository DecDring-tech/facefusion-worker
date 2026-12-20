#!/usr/bin/env python3
"""List our digital products on the owner's OWN Etsy shop through the official Etsy Open API v3.

Subcommands (run from anywhere; paths are relative to this file):
  parse                 Read every business/products/*/LISTING.md (+ BUNDLE-LISTING.md), write plan.json,
                        and print every rule problem. Nothing is sent anywhere.
  auth [--force]        One-time OAuth 2.0 (PKCE) approval. Prints a link; the owner approves on Etsy and
                        pastes the address he lands on into THIS TERMINAL. Tokens go to .tokens.json.
  auth --start / --finish ADDRESS   The same in two steps, for a cloud session (the owner sends the address back).
  shop-text [--yes]     Sets the shop announcement and the message to buyers of digital items (SHOP_SETUP.md section 0).
  stats [--days N]      Weekly views, favourites, paid sales and gross per listing + the LAUNCH_PLAN verdict -> stats/.
  taxonomy [--search]   Look up Etsy's seller category ids (needs the API key; read-only).
  list [IDS] [--dry-run]  Default. Prints exactly what would be sent. No network.
  list IDS --create     Creates DRAFT listings (or updates the draft already recorded in state.json),
                        uploads the images and the product files. Never publishes.
  publish IDS --yes     Sets the named drafts to active (= live in the shop, listing fee applies).

Environment variables (never printed, never written to disk by this tool):
  ETSY_API_KEY        the app's keystring        ETSY_SHARED_SECRET  the app's shared secret
  ETSY_SHOP_ID        numeric shop id            ETSY_TAXONOMY_ID    numeric seller category id (see `taxonomy`)
  ETSY_REDIRECT_URI   optional; must match the callback registered for the app (default below)
  ETSY_VIA_PROXY=1    cloud use: the network proxy adds the real x-api-key header, so no secret is in this process

Standard library only (Python 3.8+).
"""
import argparse
import base64
import hashlib
import json
import mimetypes
import os
import re
import secrets
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
PRODUCTS_DIR = REPO / "business" / "products"
PLAN_PATH = HERE / "plan.json"
STATE_PATH = HERE / "state.json"
TOKENS_PATH = HERE / ".tokens.json"
PENDING_AUTH_PATH = HERE / ".auth_pending.json"   # PKCE verifier between `auth --start` and `auth --finish`
SHOP_SETUP_PATH = REPO / "business" / "products" / "SHOP_SETUP.md"
BUILD_DIR = HERE / "build"

# =====================================================================================================
# ETSY CONSTANTS. Checked on 18 Dec 2026 against:
#   A = https://developers.etsy.com/documentation/essentials/authentication
#   T = https://developers.etsy.com/documentation/tutorials/listings/
#   S = Etsy's OpenAPI spec https://www.etsy.com/openapi/generated/oas/3.0.0.json (the API reference source)
#   H = https://help.etsy.com/hc/en-gb/articles/115015628347 (digital items)
#   I = https://help.etsy.com/hc/en-gb/articles/115015663347 (images)
# Anything not confirmed there is marked VERIFY.
# =====================================================================================================
API_BASE = "https://api.etsy.com/v3/application"                # A, T, S
AUTHORIZE_URL = "https://www.etsy.com/oauth/connect"             # A, S
TOKEN_URL = "https://api.etsy.com/v3/public/oauth/token"         # A (S lists openapi.etsy.com; same API)
SCOPES = ["listings_r", "listings_w", "shops_r", "shops_w", "transactions_r"]  # A; shops_w: updateShop; transactions_r: receipts for `stats`
DEFAULT_REDIRECT_URI = "https://localhost:3003/etsy-callback"    # A: must start https:// and match the app exactly
# x-api-key is "keystring:shared_secret" on every request (A, T, S securitySchemes.api_key)

# createDraftListing (POST /shops/{shop_id}/listings, form-urlencoded). S "required":
#   quantity, title, description, price, who_made, when_made, taxonomy_id
WHO_MADE = "i_did"          # S enum: i_did | someone_else | collective
WHEN_MADE = "2020_2026"     # S enum includes made_to_order, 2020_2026, 2010_2019 ...
IS_SUPPLY = False           # S: "Requires 'who_made' and 'when_made'"; False = finished product
LISTING_TYPE = "download"   # S enum: physical | download | both
QUANTITY = 999              # S: positive non-zero int. 999 is OUR choice for unlimited downloads (VERIFY max)
SHOULD_AUTO_RENEW = True    # S: renews for 4 months on expiry; each renewal is charged the listing fee
TAXONOMY_ID = None          # VERIFY: no official public list; run `taxonomy --search template`, then set
                            # ETSY_TAXONOMY_ID (or this constant) to the seller category Etsy's own
                            # listing form offers for spreadsheet / document templates.
TITLE_MAX = 140             # shop rule (SHOP_SETUP.md) and Etsy's listing form
TAGS_EXACT = 13             # shop rule (Etsy's maximum)
TAG_MAX = 20                # shop rule (Etsy's maximum tag length)
TITLE_ONCE_CHARS = "%:&+"   # S: "You can only use the %, :, & and + characters once each."
TITLE_BAD_RE = re.compile(r"[^\w\s\-.,;:!?'\"()\[\]{}/\\|&%+*#@£$€=<>~^`·—–™©®]", re.UNICODE)  # approximation of S regex
TAG_BAD_RE = re.compile(r"[^\w\s\-'™©®]", re.UNICODE)               # S: letters, numbers, whitespace, - ' ™ © ®
DIGITAL_FILE_MAX_BYTES = 20 * 1024 * 1024   # H: "The maximum size for each file is 20 MB."
DIGITAL_FILES_MAX = 5                        # H: "You can upload up to five digital files."
# H "Supported file types" list. It does NOT name .xlsx/.docx (VERIFY: sellers do sell .xlsx; if Etsy
# rejects one, re-run `list IDS --create --zip`, which puts unlisted types in a .zip).
DIGITAL_TYPES_LISTED = {".bmp", ".doc", ".gif", ".jpeg", ".jpg", ".mobi", ".mov", ".mp3", ".mpeg", ".pdf",
                        ".png", ".psp", ".rtf", ".stl", ".txt", ".zip", ".epub", ".ibook"}
IMAGE_TYPES = {".jpg", ".jpeg", ".gif", ".png", ".svg", ".heic"}   # I
IMAGE_SOFT_MAX_BYTES = 1024 * 1024  # I: "Images larger than 1MB ... may not finish uploading" (warning only)
IMAGES_MAX = 20                     # S: image_ids "can include up to 20 images"
# =====================================================================================================

HELD_PRODUCTS = {"18"}  # 18 = workmanship guarantee: HELD until a solicitor approves the wording. Never list.
PRODUCT_FILE_TYPES = {".xlsx", ".docx", ".pdf", ".zip"}  # .zip: packs of many files (e.g. 40)
IMAGE_NAMES = ["etsy-thumbnail.png", "etsy-whats-inside.png"]   # rank 1, rank 2
BRAND_WORDS = ["marley", "redland", "sandtoft", "forticrete", "russell roof", "checkatrade", "trustatrade",
               "mybuilder", "rated people", "hmrc", "excel", "microsoft", "google", "sheets", "canva", "etsy",
               "amazon", "kdp", "quickbooks", "xero"]
AI_LINE_RE = re.compile(r"^How it was made:.*\bAI\b", re.MULTILINE)
INTERNAL_NOTE_RE = re.compile(r"\s*\((?:Change to|Dec\b)[^)]*\)")
INTERNAL_WORDS_RE = re.compile(r"\bDec\b|SHOP_SETUP|TEST_DAY|\.md\b|\[EST\]|\bClaude\b")


# ------------------------------------------------------------------------------------------------ parsing
def _field(lines, name):
    """Value of a '**Name...:** value' line; if the value is empty, the next non-empty line."""
    pat = re.compile(r"^\s*(?:- )?\*\*" + name + r"\b[^*]*:\*\*\s*(.*)$")
    for i, line in enumerate(lines):
        m = pat.match(line)
        if m:
            val = m.group(1).strip()
            if not val:
                for nxt in lines[i + 1:]:
                    if nxt.strip():
                        val = nxt.strip()
                        break
            return val, i
    return None, None


def _description(lines):
    _, i = _field(lines, "Description")
    if i is None:
        return None
    first = re.sub(r"^\s*\*\*Description:\*\*\s*", "", lines[i]).strip()
    out = [first] if first else []
    for line in lines[i + 1:]:
        if re.match(r"^\s*(?:- )?\*\*[^*]+:\*\*", line) or line.startswith("#") or line.strip() == "---":
            break
        out.append(line.rstrip())
    return "\n".join(out).strip()


def _etsy_section(text):
    """The lines of the '## Etsy ...' section of a product LISTING.md (whole file if there is none)."""
    lines = text.splitlines()
    start = None
    for i, line in enumerate(lines):
        if re.match(r"^#{2,3} .*\bEtsy\b", line) and "Before listing" not in line:
            start = i
            break
    if start is None:
        return lines, False
    end = len(lines)
    for j in range(start + 1, len(lines)):
        if re.match(r"^#{1,2} ", lines[j]):
            end = j
            break
    return lines[start + 1:end], True


def _kdp_description(text):
    """The indented '- **Description:**' block of the KDP section (used by product 10's 'Same description')."""
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if re.match(r"^- \*\*Description:\*\*", line):
            out = []
            for nxt in lines[i + 1:]:
                if not nxt.startswith("  ") or not nxt.strip():
                    break
                out.append(nxt.strip())
            return "\n".join(out)
    return None


def _clean_description(desc, warnings):
    cleaned = INTERNAL_NOTE_RE.sub("", desc)
    if cleaned != desc:
        warnings.append("removed an internal note in brackets from the description (e.g. '(Change to ... Dec's "
                        "TEST_DAY test — see SHOP_SETUP.md.)') so it is not shown to buyers")
    return cleaned.replace("`", "")


def _files_in(folder):
    return sorted(p for p in folder.iterdir() if p.is_file() and p.suffix.lower() in PRODUCT_FILE_TYPES)


def _images_in(folder):
    named = [folder / n for n in IMAGE_NAMES if (folder / n).is_file()]
    # extra previews (make_previews.py): etsy-preview-1.png, -2.png ... as images 3+, in number order
    prev = sorted(folder.glob("etsy-preview-*.png"), key=lambda p: int(p.stem.rsplit("-", 1)[1]) if p.stem.rsplit("-", 1)[1].isdigit() else 999)
    return (named + prev)[:IMAGES_MAX]


def _readme_status(products_dir):
    status = {}
    readme = products_dir / "README.md"
    if readme.is_file():
        for line in readme.read_text(encoding="utf-8").splitlines():
            m = re.match(r"^\|\s*(\d{2})\s*\|[^|]*\|\s*([^|]*)\|", line)
            if m:
                status[m.group(1)] = m.group(2).strip()
    return status


def parse_product(folder, status=None):
    pid = folder.name[:2]
    rec = {"id": pid, "folder": str(folder.relative_to(REPO)), "source": str((folder / "LISTING.md").relative_to(REPO)),
           "title": None, "price_gbp": None, "description": None, "tags": [], "files": [], "images": [],
           "readme_status": (status or {}).get(pid, ""), "errors": [], "warnings": []}
    text = (folder / "LISTING.md").read_text(encoding="utf-8")
    lines, found = _etsy_section(text)
    if not found:
        rec["warnings"].append("no '## Etsy' heading found; parsed the whole file")
    title, _ = _field(lines, "Title")
    price, _ = _field(lines, "Price")
    tags, _ = _field(lines, "Tags")
    desc = _description(lines)
    if desc is None:
        section = "\n".join(lines)
        plus = re.search(r'Same description, plus "([^"]+)"', section)
        ai = re.search(r'"(How it was made:[^"]+)"', section)
        kdp = _kdp_description(text)
        if plus and ai and kdp:
            desc = kdp + "\n\n" + plus.group(1) + "\n\n" + ai.group(1)
            rec["warnings"].append("no Etsy **Description:** block; built it as the file says ('Same description, "
                                   "plus ...'): KDP description + the quoted print line + the quoted AI line. Review it.")
    rec["title"] = title
    if price:
        m = re.match(r"£\s*([0-9]+(?:\.[0-9]{1,2})?)", price)
        rec["price_gbp"] = float(m.group(1)) if m else None
    if tags:
        rec["tags"] = [t.strip() for t in tags.split("·") if t.strip()]
    if desc:
        rec["description"] = _clean_description(desc, rec["warnings"])
    rec["files"] = [str(p.relative_to(REPO)) for p in _files_in(folder)]
    rec["images"] = [str(p.relative_to(REPO)) for p in _images_in(folder)]
    validate(rec)
    return rec


def products_dir_for_bundles(path):
    return path.parent


def parse_bundles(path, products):
    text = path.read_text(encoding="utf-8")
    chunks = re.split(r"(?m)^# ", text)
    bundles = []
    n = 0
    for chunk in chunks:
        if not chunk.strip():
            continue
        n += 1
        lines = ("# " + chunk).splitlines()
        rec = {"id": "B%d" % n, "folder": None, "source": str(path.relative_to(REPO)), "heading": lines[0][2:].strip(),
               "title": None, "price_gbp": None, "description": None, "tags": [], "files": [], "images": [],
               "components": [], "readme_status": "", "errors": [], "warnings": []}
        contents, ci = _field(lines, "Contents")
        if ci is not None:
            block = []
            for line in lines[ci:]:
                if block and (not line.strip() or line.startswith("**")):
                    break
                block.append(line)
            found = re.findall(r"(?<![\d£.])(\d{2})(?= [A-Za-z])", " ".join(block))
            rec["components"] = list(dict.fromkeys(found))   # an "Overlap: 07 is also in..." note repeats ids
        rec["title"], _ = _field(lines, "Title")
        price, _ = _field(lines, "Price")
        if price:
            m = re.match(r"£\s*([0-9]+(?:\.[0-9]{1,2})?)", price)
            rec["price_gbp"] = float(m.group(1)) if m else None
        tags, _ = _field(lines, "Tags")
        if tags:
            rec["tags"] = [t.strip() for t in tags.split("·") if t.strip()]
        desc = _description(lines)
        if desc:
            rec["description"] = _clean_description(desc, rec["warnings"])
        byid = {p["id"]: p for p in products}
        for c in rec["components"]:
            if c in HELD_PRODUCTS:
                rec["errors"].append("bundle contains held product %s" % c)
            elif c not in byid:
                rec["errors"].append("bundle component %s not found" % c)
            else:
                rec["files"].extend(byid[c]["files"])
        bimg = products_dir_for_bundles(path) / "bundles" / ("%s-thumbnail.png" % rec["id"])
        if bimg.exists():
            rec["images"].append(str(bimg.relative_to(REPO)) if bimg.is_absolute() else str(bimg))
        rec["zip_as"] = "%s.zip" % re.sub(r"[^A-Za-z0-9]+", "-", re.split(r"[|,]", rec["title"] or rec["id"])[0]).strip("-")
        rec["warnings"].append("list only after its products are tested and live: %s" % ", ".join(rec["components"]))
        rec["warnings"].append("files are sent as one .zip (%s) because a listing takes at most %d files"
                               % (rec["zip_as"], DIGITAL_FILES_MAX))
        validate(rec)
        bundles.append(rec)
    return bundles


def validate(rec):
    e, w = rec["errors"], rec["warnings"]
    if rec["id"] in HELD_PRODUCTS:
        e.append("product %s is HELD (guarantee wording needs a solicitor) — never list it" % rec["id"])
    t = rec["title"]
    if not t:
        e.append("no **Title:** found")
    else:
        if len(t) > TITLE_MAX:
            e.append("title is %d chars (max %d)" % (len(t), TITLE_MAX))
        for ch in TITLE_ONCE_CHARS:
            if t.count(ch) > 1:
                e.append("title uses '%s' %d times; Etsy allows %%, :, & and + only once each" % (ch, t.count(ch)))
        bad = sorted(set(TITLE_BAD_RE.findall(t)))
        if bad:
            w.append("title has characters Etsy may reject: %s" % " ".join(bad))
    if rec["price_gbp"] is None:
        e.append("no '**Price:** £N' found")
    elif rec["price_gbp"] <= 0:
        e.append("price must be above 0")
    tags = rec["tags"]
    if len(tags) != TAGS_EXACT:
        e.append("has %d tags (need exactly %d)" % (len(tags), TAGS_EXACT))
    for tg in tags:
        if len(tg) > TAG_MAX:
            e.append("tag '%s' is %d chars (max %d)" % (tg, len(tg), TAG_MAX))
        if TAG_BAD_RE.search(tg):
            e.append("tag '%s' has characters Etsy rejects" % tg)
    if len({x.lower() for x in tags}) != len(tags):
        w.append("duplicate tags")
    for word in BRAND_WORDS:
        rx = re.compile(r"\b" + re.escape(word) + r"\b", re.I)
        if t and rx.search(t):
            e.append("brand name '%s' in title" % word)
        for tg in tags:
            if rx.search(tg):
                e.append("brand name '%s' in tag '%s'" % (word, tg))
    d = rec["description"]
    if not d:
        e.append("no **Description:** block found")
    else:
        if not AI_LINE_RE.search(d):
            e.append("AI-disclosure line ('How it was made: ... AI ...') missing from the description")
        m = INTERNAL_WORDS_RE.search(d)
        if m:
            e.append("description still contains internal text ('%s')" % m.group(0))
        ai_line = (AI_LINE_RE.search(d).group(0) if AI_LINE_RE.search(d) else "")
        if re.search(r"\btested\b", ai_line, re.I):
            w.append("AI line says 'tested'. Only true after the TEST_DAY test; if not tested yet, change it to "
                     "'designed for UK roofers' (SHOP_SETUP.md)")
    if not rec["files"]:
        e.append("no product file (.xlsx/.docx/.pdf) found")
    if rec.get("components") is None or not rec.get("components"):
        if len(rec["files"]) > DIGITAL_FILES_MAX:
            e.append("%d files; Etsy allows %d per listing" % (len(rec["files"]), DIGITAL_FILES_MAX))
        for f in rec["files"]:
            p = REPO / f
            if p.stat().st_size > DIGITAL_FILE_MAX_BYTES:
                e.append("%s is %.1f MB (Etsy max 20 MB)" % (p.name, p.stat().st_size / 1e6))
            if p.suffix.lower() not in DIGITAL_TYPES_LISTED:
                w.append("%s: '%s' is not in Etsy's published file-type list (VERIFY on first upload; "
                         "fallback: --zip)" % (p.name, p.suffix))
    if not rec["images"]:
        w.append("no listing image; Etsy needs at least one before the draft can be published (add one in Shop Manager)")
    for f in rec["images"]:
        p = REPO / f
        if p.suffix.lower() not in IMAGE_TYPES:
            e.append("%s: image type not accepted by Etsy" % p.name)
        if p.stat().st_size > IMAGE_SOFT_MAX_BYTES:
            w.append("%s is %.1f MB; Etsy says images over 1 MB may not finish uploading" % (p.name, p.stat().st_size / 1e6))
    if "list only after a real CIS contractor" in rec.get("readme_status", "").lower() or \
            "only after a real cis contractor" in rec.get("readme_status", "").lower():
        w.append("README: list only after a real CIS contractor has checked it")
    return rec


def build_plan(products_dir=PRODUCTS_DIR):
    status = _readme_status(products_dir)
    products, unparsed = [], []
    for folder in sorted(p for p in products_dir.iterdir() if p.is_dir() and re.match(r"^\d{2}-", p.name)):
        if not (folder / "LISTING.md").is_file():
            unparsed.append({"folder": folder.name, "problem": "no LISTING.md"})
            continue
        try:
            rec = parse_product(folder, status)
        except Exception as exc:  # report, don't crash
            unparsed.append({"folder": folder.name, "problem": "parse failed: %s" % exc})
            continue
        if rec["id"] in HELD_PRODUCTS:
            unparsed.append({"folder": folder.name, "problem": "HELD — excluded from the plan (never listed)"})
            continue
        products.append(rec)
    bundles = []
    bfile = products_dir / "BUNDLE-LISTING.md"
    if bfile.is_file():
        bundles = parse_bundles(bfile, products)
    return {"generated": time.strftime("%Y-%m-%d %H:%M"), "items": products + bundles, "excluded": unparsed}


def cmd_parse(args):
    plan = build_plan()
    PLAN_PATH.write_text(json.dumps(plan, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    n_err = 0
    for it in plan["items"]:
        mark = "OK " if not it["errors"] else "ERR"
        print("[%s] %-3s £%-5s %3d chars, %2d tags, %d file(s), %d image(s)  %s" % (
            mark, it["id"], ("%g" % it["price_gbp"]) if it["price_gbp"] else "?", len(it["title"] or ""),
            len(it["tags"]), len(it["files"]), len(it["images"]), it["title"] or "(no title)"))
        for e in it["errors"]:
            print("        ERROR: " + e)
            n_err += 1
        if args.verbose:
            for w in it["warnings"]:
                print("        warn:  " + w)
    for x in plan["excluded"]:
        print("[---] %s: %s" % (x["folder"], x["problem"]))
    nw = sum(len(i["warnings"]) for i in plan["items"])
    print("\n%d listings parsed (%d products + %d bundles), %d with errors (%d errors), %d warnings%s. Plan: %s"
          % (len(plan["items"]), sum(1 for i in plan["items"] if not i["id"].startswith("B")),
             sum(1 for i in plan["items"] if i["id"].startswith("B")),
             sum(1 for i in plan["items"] if i["errors"]), n_err, nw,
             "" if args.verbose else " (use -v to see them)", PLAN_PATH.relative_to(REPO)))
    return 1 if (args.strict and n_err) else 0


# ------------------------------------------------------------------------------------------------ HTTP
class EtsyError(Exception):
    def __init__(self, status, message):
        super().__init__("Etsy API error %s: %s" % (status, message))
        self.status = status


def urllib_transport(method, url, headers, body):
    req = urllib.request.Request(url, data=body, method=method, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return r.status, dict(r.headers), r.read()
    except urllib.error.HTTPError as exc:
        return exc.code, dict(exc.headers or {}), exc.read()


def multipart(fields, files):
    """fields: {name: value}; files: {name: (filename, bytes)} -> (content_type, body)."""
    boundary = "----etsylister" + uuid.uuid4().hex
    out = []
    for k, v in fields.items():
        out.append(("--%s\r\nContent-Disposition: form-data; name=\"%s\"\r\n\r\n%s\r\n" % (boundary, k, v)).encode())
    for k, (fname, data) in files.items():
        ctype = mimetypes.guess_type(fname)[0] or "application/octet-stream"
        out.append(("--%s\r\nContent-Disposition: form-data; name=\"%s\"; filename=\"%s\"\r\nContent-Type: %s\r\n\r\n"
                    % (boundary, k, fname, ctype)).encode() + data + b"\r\n")
    out.append(("--%s--\r\n" % boundary).encode())
    return "multipart/form-data; boundary=" + boundary, b"".join(out)


def form_value(v):
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (list, tuple)):
        return ",".join(str(x) for x in v)   # S: tags is "A comma-separated list of tag strings"
    return str(v)


def pkce_pair():
    verifier = base64.urlsafe_b64encode(secrets.token_bytes(48)).rstrip(b"=").decode()  # 64 chars
    return verifier, pkce_challenge(verifier)


def pkce_challenge(verifier):
    return base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest()).rstrip(b"=").decode()


def _write_private(path, text):
    """Create/replace a file readable only by its owner from the first byte (no chmod-after-write window)."""
    path = Path(path)
    tmp = path.with_name(path.name + ".tmp")
    fd = os.open(str(tmp), os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w") as f:
        f.write(text)
    os.replace(tmp, path)


class Etsy:
    def __init__(self, keystring, shared_secret, tokens_path=TOKENS_PATH, transport=urllib_transport,
                 clock=time.time, sleep=time.sleep):
        if not keystring or not shared_secret:
            raise SystemExit("Set ETSY_API_KEY (keystring) and ETSY_SHARED_SECRET first — see README.md.")
        self.keystring, self._secret = keystring, shared_secret
        self.tokens_path, self.transport, self.clock, self.sleep = Path(tokens_path), transport, clock, sleep

    # tokens
    def load_tokens(self):
        if not self.tokens_path.is_file():
            raise SystemExit("No Etsy approval yet. Run:  python3 etsy_lister.py auth")
        return json.loads(self.tokens_path.read_text())

    def save_tokens(self, tok):
        data = {"access_token": tok["access_token"], "refresh_token": tok["refresh_token"],
                "expires_at": self.clock() + int(tok.get("expires_in", 3600)),
                "refresh_by": self.clock() + 90 * 86400}  # A: refresh token lasts 90 days
        _write_private(self.tokens_path, json.dumps(data))
        return data

    def token_request(self, form):
        body = urllib.parse.urlencode(form).encode()
        status, _, raw = self.transport("POST", TOKEN_URL, {"Content-Type": "application/x-www-form-urlencoded"}, body)
        if status != 200:
            raise EtsyError(status, _err_text(raw))
        return json.loads(raw)

    def access_token(self):
        tok = self.load_tokens()
        if tok["expires_at"] - 60 <= self.clock():
            if tok.get("refresh_by", 1e18) <= self.clock():
                raise SystemExit("Etsy approval has expired (90 days). Run `auth --force` (or `auth --start`) again.")
            new = self.token_request({"grant_type": "refresh_token", "client_id": self.keystring,
                                      "refresh_token": tok["refresh_token"]})
            tok = self.save_tokens(new)
        return tok["access_token"]

    # calls
    def call(self, method, path, form=None, files=None, auth=True):
        url = path if path.startswith("http") else API_BASE + path
        for attempt in range(3):
            headers = {"x-api-key": "%s:%s" % (self.keystring, self._secret)}
            if auth:
                headers["Authorization"] = "Bearer " + self.access_token()
            body = None
            if files is not None:
                headers["Content-Type"], body = multipart({k: form_value(v) for k, v in (form or {}).items()}, files)
            elif form is not None:
                headers["Content-Type"] = "application/x-www-form-urlencoded"
                body = urllib.parse.urlencode({k: form_value(v) for k, v in form.items()}).encode()
            status, rh, raw = self.transport(method, url, headers, body)
            if status == 429 and attempt < 2:
                self.sleep(float(rh.get("Retry-After", 5)))
                continue
            if status >= 400:
                raise EtsyError(status, _err_text(raw))
            return json.loads(raw) if raw else {}
        raise EtsyError(429, "rate limited")


def _err_text(raw):
    try:
        j = json.loads(raw)
        return j.get("error_description") or j.get("error") or str(j)[:300]
    except Exception:
        return (raw or b"")[:300].decode("utf-8", "replace")


# ------------------------------------------------------------------------------------------------ state
def load_state(path=STATE_PATH):
    return json.loads(Path(path).read_text()) if Path(path).is_file() else {}


def save_state(state, path=STATE_PATH):
    tmp = Path(str(path) + ".tmp")
    tmp.write_text(json.dumps(state, indent=2) + "\n")
    tmp.replace(path)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


# ------------------------------------------------------------------------------------------------ listing
def listing_fields(item, taxonomy_id):
    return {"quantity": QUANTITY, "title": item["title"], "description": item["description"],
            "price": item["price_gbp"], "who_made": WHO_MADE, "when_made": WHEN_MADE,
            "taxonomy_id": taxonomy_id, "is_supply": IS_SUPPLY, "type": LISTING_TYPE, "tags": item["tags"],
            "should_auto_renew": SHOULD_AUTO_RENEW}


def update_fields(item, taxonomy_id):
    f = listing_fields(item, taxonomy_id)
    for k in ("quantity", "price"):   # S: updateListing has no quantity/price (those live in the inventory)
        f.pop(k)
    return f


def _zip_deterministic(paths, out):
    out.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for p in paths:
            zi = zipfile.ZipInfo(Path(p).name, date_time=(2026, 1, 1, 0, 0, 0))
            zi.compress_type = zipfile.ZIP_DEFLATED
            zi.external_attr = 0o644 << 16
            z.writestr(zi, Path(p).read_bytes())
    return out


def upload_files_for(item, zip_unlisted=False, repo=REPO, build_dir=BUILD_DIR):
    """The digital files to send, as absolute Paths. Bundles become one zip; optionally zip unlisted types."""
    paths = [repo / f for f in item["files"]]
    if item["id"].startswith("B"):
        return [_zip_deterministic(paths, build_dir / item["zip_as"])]
    if zip_unlisted:
        odd = [p for p in paths if p.suffix.lower() not in DIGITAL_TYPES_LISTED]
        if odd:
            name = re.sub(r"\.[^.]+$", "", odd[0].name) + ".zip"
            return [p for p in paths if p not in odd] + [_zip_deterministic(odd, build_dir / name)]
    return paths


def check_can_send(item, taxonomy_id):
    if item["id"] in HELD_PRODUCTS:
        raise SystemExit("Product %s is HELD and must never be listed." % item["id"])
    if item["errors"]:
        raise SystemExit("%s has problems; fix the LISTING.md first:\n  - %s" % (item["id"], "\n  - ".join(item["errors"])))
    if not taxonomy_id:
        raise SystemExit("No category id. Run `taxonomy --search template`, pick the id, then set ETSY_TAXONOMY_ID.")


def sync_item(client, shop_id, item, state, taxonomy_id, state_path=STATE_PATH, zip_unlisted=False,
              repo=REPO, build_dir=BUILD_DIR, log=print):
    """Create (or update) one DRAFT listing, then upload its images and files. Idempotent via state.json."""
    check_can_send(item, taxonomy_id)
    pid = item["id"]
    st = state.setdefault(pid, {"images": {}, "files": {}})
    base = "/shops/%s/listings" % shop_id
    if not st.get("listing_id"):
        res = client.call("POST", base, form=listing_fields(item, taxonomy_id))
        st.update(listing_id=res["listing_id"], state="draft", price_gbp=item["price_gbp"], title=item["title"])
        save_state(state, state_path)
        log("  created draft listing %s" % st["listing_id"])
    else:
        try:
            client.call("PATCH", "%s/%s" % (base, st["listing_id"]), form=update_fields(item, taxonomy_id))
        except EtsyError as exc:
            if exc.status == 404:
                raise SystemExit("Listing %s for %s is gone on Etsy. If you deleted it, remove the \"%s\" entry "
                                 "from state.json and run again." % (st["listing_id"], pid, pid))
            raise
        st["title"] = item["title"]
        save_state(state, state_path)
        log("  updated listing %s (title, description, tags, category)" % st["listing_id"])
        if st.get("price_gbp") != item["price_gbp"]:
            log("  NOTE: price changed £%s -> £%s; change it in Shop Manager (the API sets price via inventory)"
                % (st.get("price_gbp"), item["price_gbp"]))
    lid = st["listing_id"]
    for rank, rel in enumerate(item["images"], 1):
        p = repo / rel
        h = sha256(p)
        old = st["images"].get(p.name)
        if old and old["sha256"] == h:
            continue
        form = {"rank": rank, "overwrite": bool(old), "alt_text": ("%s — preview" % item["title"])[:500]}
        res = client.call("POST", "%s/%s/images" % (base, lid), form=form, files={"image": (p.name, p.read_bytes())})
        st["images"][p.name] = {"sha256": h, "listing_image_id": res.get("listing_image_id"), "rank": rank}
        save_state(state, state_path)
        log("  uploaded image %s (rank %d)" % (p.name, rank))
    for rank, p in enumerate(upload_files_for(item, zip_unlisted, repo, build_dir), 1):
        h = sha256(p)
        old = st["files"].get(p.name)
        if old and old["sha256"] == h:
            continue
        if old and old.get("listing_file_id"):
            client.call("DELETE", "%s/%s/files/%s" % (base, lid, old["listing_file_id"]))
            log("  removed old copy of %s" % p.name)
        res = client.call("POST", "%s/%s/files" % (base, lid), form={"name": p.name, "rank": rank},
                          files={"file": (p.name, p.read_bytes())})
        st["files"][p.name] = {"sha256": h, "listing_file_id": res.get("listing_file_id"), "rank": rank}
        save_state(state, state_path)
        log("  uploaded file %s" % p.name)
    return st


def publish_item(client, shop_id, item, state, state_path=STATE_PATH, log=print):
    pid = item["id"]
    st = state.get(pid) or {}
    if pid in HELD_PRODUCTS:
        raise SystemExit("Product %s is HELD and must never be listed." % pid)
    if not st.get("listing_id"):
        raise SystemExit("%s has no draft yet. Run `list %s --create` first." % (pid, pid))
    if not st.get("images"):
        raise SystemExit("%s has no image; Etsy won't publish without one. Add one, then retry." % pid)
    if not st.get("files"):
        raise SystemExit("%s has no digital file uploaded; Etsy won't publish it." % pid)
    client.call("PATCH", "/shops/%s/listings/%s" % (shop_id, st["listing_id"]), form={"state": "active"})
    st["state"] = "active"
    save_state(state, state_path)
    log("  %s is now LIVE (listing %s)" % (pid, st["listing_id"]))


# ------------------------------------------------------------------------------------------------ commands
def _client():
    """The keystring is the app's public id (it is in every Etsy approval link). The shared secret comes from
    ETSY_SHARED_SECRET, or, in a Claude cloud session with ETSY_VIA_PROXY=1, the session's network proxy puts the real
    `keystring:shared_secret` into the x-api-key header itself, so the secret is never in this process."""
    secret = os.environ.get("ETSY_SHARED_SECRET", "").strip()
    if not secret and os.environ.get("ETSY_VIA_PROXY") == "1":
        secret = "set-by-proxy"
    return Etsy(_env("ETSY_API_KEY"), secret)


def _env(name, required=True):
    v = os.environ.get(name, "").strip()
    if required and not v:
        raise SystemExit("Environment variable %s is not set — see README.md." % name)
    return v


def _taxonomy_id():
    v = os.environ.get("ETSY_TAXONOMY_ID", "").strip() or TAXONOMY_ID
    return int(v) if v else None


def _select(plan, ids, allow_all):
    items = {i["id"]: i for i in plan["items"]}
    ids = [i.upper() if i.lower().startswith("b") else i.zfill(2) for i in ids]
    for i in ids:
        if i in HELD_PRODUCTS:
            raise SystemExit("Product %s is HELD and must never be listed." % i)
        if i not in items:
            raise SystemExit("Unknown product id %s. Known: %s" % (i, " ".join(items)))
    if not ids:
        if not allow_all:
            raise SystemExit("Name the products, e.g.  list 01 02 --create  (one or a few at a time on purpose).")
        return list(items.values())
    return [items[i] for i in ids]


def _human(n):
    return "%.0f KB" % (n / 1024) if n < 1024 * 1024 else "%.1f MB" % (n / 1048576)


def cmd_list(args):
    plan = build_plan()
    items = _select(plan, args.ids, allow_all=not args.create)
    tax = _taxonomy_id()
    shop = os.environ.get("ETSY_SHOP_ID", "").strip() or "{ETSY_SHOP_ID}"
    state = load_state()
    if args.create:
        client = _client()
        shop = _env("ETSY_SHOP_ID")
        for it in items:
            print("== %s %s" % (it["id"], it["title"]))
            sync_item(client, shop, it, state, tax, zip_unlisted=args.zip)
        print("\nDone. These are DRAFTS: open Shop Manager > Listings > Drafts, check each one, add your own photos, "
              "answer Etsy's AI question, then publish.")
        return 0
    print("DRY RUN — nothing is sent. Headers on every call: x-api-key: <ETSY_API_KEY:ETSY_SHARED_SECRET, hidden>; "
          "Authorization: Bearer <token from .tokens.json, hidden>\n")
    for it in items:
        st = state.get(it["id"], {})
        blocked = list(it["errors"]) + ([] if tax else ["taxonomy_id not set (VERIFY: run `taxonomy`, set ETSY_TAXONOMY_ID)"])
        print("=" * 100)
        print("%s  %s  [%s]" % (it["id"], it["title"], "BLOCKED: " + "; ".join(blocked) if blocked else "ready"))
        for w in it["warnings"]:
            print("   warn: " + w)
        base = "%s/shops/%s/listings" % (API_BASE, shop)
        if st.get("listing_id"):
            print("1) PATCH %s/%s   (updateListing; draft already exists)" % (base, st["listing_id"]))
            fields = update_fields(it, tax or "<VERIFY>")
        else:
            print("1) POST %s   (createDraftListing, application/x-www-form-urlencoded)" % base)
            fields = listing_fields(it, tax or "<VERIFY>")
        for k, v in fields.items():
            if k == "description":
                print("     description=<<<\n%s\n>>>" % v)
            else:
                print("     %s=%s" % (k, form_value(v)))
        lid = st.get("listing_id") or "<listing_id from step 1>"
        n = 2
        for rank, rel in enumerate(it["images"], 1):
            p = REPO / rel
            print("%d) POST %s/%s/images   (uploadListingImage, multipart) image=@%s [%s] rank=%d" % (
                n, base, lid, rel, _human(p.stat().st_size), rank))
            n += 1
        for rank, p in enumerate(upload_files_for(it, args.zip), 1):
            note = " (contains: %s)" % ", ".join(zipfile.ZipFile(p).namelist()) if p.suffix == ".zip" else ""
            print("%d) POST %s/%s/files   (uploadListingFile, multipart) file=@%s [%s] name=%s rank=%d%s" % (
                n, base, lid, p.relative_to(REPO) if REPO in p.parents else p, _human(p.stat().st_size), p.name, rank, note))
            n += 1
        print("   (stays a DRAFT. Publishing is a separate step: publish %s --yes)" % it["id"])
    return 0


def cmd_publish(args):
    plan = build_plan()
    if not args.ids:
        raise SystemExit("Name the products to publish, e.g.  publish 01 --yes")
    items = _select(plan, args.ids, allow_all=False)
    if not args.yes:
        print("Would set these drafts LIVE (each costs Etsy's listing fee): %s\nAdd --yes to do it."
              % " ".join(i["id"] for i in items))
        return 0
    client = _client()
    shop = _env("ETSY_SHOP_ID")
    state = load_state()
    for it in items:
        check_can_send(it, _taxonomy_id() or -1)
        for w in it["warnings"]:
            if "tested" in w:
                print("  reminder (%s): %s" % (it["id"], w))
        publish_item(client, shop, it, state)
    return 0


def parse_redirect(pasted, expected_state):
    pasted = pasted.strip()
    if "code=" in pasted or "error=" in pasted:
        if not re.match(r"^[a-z]+://", pasted):
            pasted = "https://" + pasted
        q = urllib.parse.parse_qs(urllib.parse.urlparse(pasted).query)
        if "error" in q:
            raise SystemExit("Etsy said: %s" % q.get("error_description", q["error"])[0])
        code, state = q.get("code", [""])[0], q.get("state", [""])[0]
        if state != expected_state:
            raise SystemExit("The 'state' in that address doesn't match. Start `auth` again (possible CSRF).")
        return code
    return pasted   # bare code


def cmd_auth(args):
    client = _client()
    redirect = os.environ.get("ETSY_REDIRECT_URI", "").strip() or DEFAULT_REDIRECT_URI
    if TOKENS_PATH.is_file() and not (args.force or args.start or args.finish):
        try:
            client.access_token()   # refreshes if needed
            print("Already approved; token is valid (refreshed if it had expired). Use `auth --force` to approve again.")
            return 0
        except (SystemExit, EtsyError) as exc:
            print("The saved approval no longer works (%s). Starting a fresh approval." % exc)
    if args.finish:
        pend = json.loads(PENDING_AUTH_PATH.read_text()) if PENDING_AUTH_PATH.is_file() else None
        if not pend:
            raise SystemExit("Run `auth --start` first.")
        return _finish_auth(client, args.finish, pend["state"], pend["verifier"], pend["redirect"])
    verifier, challenge = pkce_pair()
    state = secrets.token_urlsafe(16)
    url = AUTHORIZE_URL + "?" + urllib.parse.urlencode({
        "response_type": "code", "client_id": client.keystring, "redirect_uri": redirect,
        "scope": " ".join(SCOPES), "state": state, "code_challenge": challenge, "code_challenge_method": "S256"},
        quote_via=urllib.parse.quote)
    print("1. Open this link in the browser where you're logged in to YOUR Etsy shop, and click 'Allow access':\n")
    print("   " + url + "\n")
    print("2. Your browser then goes to %s... and may show 'can't connect' — that's fine." % redirect)
    if args.start:
        print("   Copy the WHOLE address from the address bar and send it back to whoever runs this tool (the code in"
              " it is single-use and useless without this machine's saved verifier).\n")
    else:
        print("   Copy the WHOLE address from the address bar and paste it here.\n")
    if args.start:
        _write_private(PENDING_AUTH_PATH, json.dumps({"state": state, "verifier": verifier, "redirect": redirect}))
        print("Then run:  python3 etsy_lister.py auth --finish '<the whole address>'  (the code in it works once, "
              "only with this machine's saved verifier, and expires in minutes)")
        return 0
    return _finish_auth(client, input("Paste the address here: "), state, verifier, redirect)


def _finish_auth(client, pasted, state, verifier, redirect):
    code = parse_redirect(pasted, state)
    tok = client.token_request({"grant_type": "authorization_code", "client_id": client.keystring,
                                "redirect_uri": redirect, "code": code, "code_verifier": verifier})
    client.save_tokens(tok)
    PENDING_AUTH_PATH.unlink(missing_ok=True)
    print("Approved. Saved to %s (private; never commit it)." % TOKENS_PATH.name)
    try:
        me = client.call("GET", "/users/me")
        print("Your shop id is %s — set ETSY_SHOP_ID to this." % me.get("shop_id"))
    except EtsyError as exc:
        print("(Couldn't read your shop id: %s)" % exc)
    return 0


def shop_announcement(path=SHOP_SETUP_PATH):
    """The announcement text from SHOP_SETUP.md section 0 (one paragraph after '**Announcement:**')."""
    m = re.search(r"\*\*Announcement:\*\*(.*?)(?:\n_|\n\n)", Path(path).read_text(), re.S)
    if not m:
        raise SystemExit("No **Announcement:** paragraph found in %s" % path)
    return " ".join(m.group(1).split())


def digital_sale_message(path=SHOP_SETUP_PATH):
    """The buyer message from SHOP_SETUP.md section 0 (paragraph after '**Message to buyers of digital items**')."""
    m = re.search(r"\*\*Message to buyers of digital items\*\*[^\n]*\n(.*?)\n\n", Path(path).read_text(), re.S)
    if not m:
        raise SystemExit("No buyer message found in %s" % path)
    return " ".join(m.group(1).split())


def cmd_shop_text(args):
    text = shop_announcement()
    dmsg = digital_sale_message()
    if len(text) > 5000:   # VERIFY: Etsy's announcement limit; ours is far shorter
        raise SystemExit("Announcement too long")
    if not args.yes:
        print("Would set the shop announcement to:\n  %s\nand the message to buyers of digital items to:\n  %s\n"
              "Add --yes to do it." % (text, dmsg))
        return 0
    client = _client()
    # updateShop: PUT /shops/{shop_id}, form fields `announcement`, `digital_sale_message`, scope shops_w (S; VERIFY on first use)
    client.call("PUT", "/shops/%s" % _env("ETSY_SHOP_ID"), form={"announcement": text, "digital_sale_message": dmsg})
    print("Shop announcement and buyer message set.")
    return 0


STATS_DIR = HERE / "stats"


def diagnose(views, favs, sales, days):
    """LAUNCH_PLAN.md section 5, as a rule. Returns (what it usually means, what we change)."""
    if sales > 0:
        return "There's demand", "2-3 related products and a bundle; consider Etsy Ads on this listing"
    if days < 14:
        return "Too early (under 2 weeks live)", "Wait"
    if views < 50:
        return "Search isn't finding it", "Title, tags and the first photo"
    if favs <= max(0, views // 100):
        return "Views, but almost no favourites", "New first image; try a lower price"
    return "Favourites, but no sales", "Description, more preview images, a price test"


def gather_stats(client, shop_id, now, days=28):
    """Per-listing views, favourites, sales and revenue. Keeps only totals: no buyer names, addresses or messages."""
    listings, offset = [], 0
    while True:
        res = client.call("GET", "/shops/%s/listings?state=active&limit=100&offset=%d" % (shop_id, offset))
        listings += res.get("results", [])
        offset += 100
        if offset >= res.get("count", 0):
            break
    sold = {}
    offset, since = 0, int(now - days * 86400)
    while True:
        res = client.call("GET", "/shops/%s/receipts?min_created=%d&was_paid=true&was_canceled=false&limit=100&offset=%d" % (shop_id, since, offset))
        for r in res.get("results", []):
            for t in r.get("transactions", []):
                lid = t.get("listing_id")
                pr = t.get("price") or {}
                q = int(t.get("quantity") or 1)
                n, g = sold.get(lid, (0, 0.0))
                sold[lid] = (n + q, g + q * pr.get("amount", 0) / (pr.get("divisor") or 100))
        offset += 100
        if offset >= res.get("count", 0):
            break
    rows = []
    for l in listings:
        created = l.get("state_timestamp") or l.get("original_creation_timestamp") or l.get("creation_timestamp") or now
        n, g = sold.get(l["listing_id"], (0, 0.0))
        age = int((now - created) // 86400)
        views, favs = int(l.get("views") or 0), int(l.get("num_favorers") or 0)   # VERIFY `views` on first use
        rows.append({"title": l.get("title", "")[:60], "days": age, "views": views, "favs": favs, "sales": n,
                     "gross": round(g, 2), "verdict": diagnose(views, favs, n, age)})
    return sorted(rows, key=lambda r: (-r["sales"], -r["views"]))


def stats_markdown(rows, day, days=28):
    out = ["# Etsy shop stats, %s (sales: last %d days; views and favourites: since listed)" % (day, days), "",
           "| Listing | Days live | Views | Favourites | Sales | Gross £ | What it usually means | What we change |",
           "|---|---|---|---|---|---|---|---|"]
    for r in rows:
        out.append("| %s | %d | %d | %d | %d | %.2f | %s | %s |" % (r["title"].replace("|", "/"), r["days"], r["views"],
                   r["favs"], r["sales"], r["gross"], r["verdict"][0], r["verdict"][1]))
    out += ["", "Sales are paid, not-cancelled orders. Gross is before Etsy's fees, VAT, payment processing and any refunds. "
            "Etsy counts views once a day. Rule source: LAUNCH_PLAN.md section 5."]
    return "\n".join(out) + "\n"


def cmd_stats(args):
    now = time.time()
    rows = gather_stats(_client(), _env("ETSY_SHOP_ID"), now, args.days)
    day = time.strftime("%Y-%m-%d", time.gmtime(now))
    STATS_DIR.mkdir(exist_ok=True)
    path = STATS_DIR / ("%s.md" % day)
    path.write_text(stats_markdown(rows, day, args.days))
    print(path.read_text())
    return 0


def cmd_taxonomy(args):
    client = _client()
    res = client.call("GET", "/seller-taxonomy/nodes", auth=False)
    rows = []

    def walk(nodes, path):
        for n in nodes:
            p = path + [n["name"]]
            rows.append((n["id"], " > ".join(p), not n.get("children")))
            walk(n.get("children") or [], p)
    walk(res.get("results", []), [])
    terms = [t.lower() for t in args.search]
    for tid, path, leaf in rows:
        if all(t in path.lower() for t in terms):
            print("%8s  %s%s" % (tid, path, "" if leaf else "   (has sub-categories)"))
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd")
    p = sub.add_parser("parse", help="parse LISTING.md files into plan.json and check shop rules")
    p.add_argument("-v", "--verbose", action="store_true", help="also show warnings")
    p.add_argument("--strict", action="store_true", help="exit 1 if any listing has errors")
    p = sub.add_parser("auth", help="one-time Etsy approval (PKCE)")
    p.add_argument("--force", action="store_true")
    g = p.add_mutually_exclusive_group()
    g.add_argument("--start", action="store_true", help="print the approval link and save the verifier (cloud use)")
    g.add_argument("--finish", metavar="ADDRESS", help="finish with the address Etsy sent the browser to")
    p = sub.add_parser("shop-text", help="set the shop announcement from SHOP_SETUP.md section 0 (needs --yes)")
    p.add_argument("--yes", action="store_true")
    p = sub.add_parser("stats", help="weekly views/favourites/sales per listing, with the launch-plan verdict")
    p.add_argument("--days", type=int, default=28)
    p = sub.add_parser("taxonomy", help="search Etsy seller categories")
    p.add_argument("--search", nargs="*", default=["template"])
    p = sub.add_parser("list", help="dry-run (default) or create DRAFT listings")
    p.add_argument("ids", nargs="*", help="product ids, e.g. 01 02 B1")
    g = p.add_mutually_exclusive_group()
    g.add_argument("--dry-run", action="store_true", default=True)
    g.add_argument("--create", action="store_true")
    p.add_argument("--zip", action="store_true", help="put file types not on Etsy's list (.xlsx/.docx) in a .zip")
    p = sub.add_parser("publish", help="set drafts live (needs --yes)")
    p.add_argument("ids", nargs="*")
    p.add_argument("--yes", action="store_true")
    args = ap.parse_args(argv)
    if not args.cmd:
        ap.print_help()
        return 0
    return {"parse": cmd_parse, "auth": cmd_auth, "taxonomy": cmd_taxonomy, "list": cmd_list,
            "publish": cmd_publish, "shop-text": cmd_shop_text, "stats": cmd_stats}[args.cmd](args)


if __name__ == "__main__":
    sys.exit(main())
