"""Unit tests for etsy_lister.py. No network: every HTTP call goes to a fake transport, and urlopen is
patched to fail the test if anything tries to reach the internet.

Run:  python3 -m unittest business/etsy_lister/test_etsy_lister.py -v      (from the repo root)
"""
import json
import sys
import tempfile
import unittest
import urllib.parse
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import etsy_lister as el  # noqa: E402


class FakeTransport:
    def __init__(self):
        self.calls = []
        self.next_id = 1000

    def __call__(self, method, url, headers, body):
        self.calls.append({"method": method, "url": url, "headers": dict(headers), "body": body or b""})
        if url == el.TOKEN_URL:
            return 200, {}, json.dumps({"access_token": "42.newaccess", "refresh_token": "42.newrefresh",
                                        "expires_in": 3600}).encode()
        self.next_id += 1
        if method == "POST" and url.endswith("/listings"):
            return 201, {}, json.dumps({"listing_id": 555}).encode()
        if method == "POST" and url.endswith("/images"):
            return 201, {}, json.dumps({"listing_image_id": self.next_id}).encode()
        if method == "POST" and url.endswith("/files"):
            return 201, {}, json.dumps({"listing_file_id": self.next_id}).encode()
        if method == "DELETE":
            return 204, {}, b""
        return 200, {}, b"{}"

    def kinds(self):
        out = []
        for c in self.calls:
            u = c["url"]
            if u == el.TOKEN_URL:
                out.append("token")
            elif c["method"] == "POST" and u.endswith("/listings"):
                out.append("create")
            elif u.endswith("/images"):
                out.append("image")
            elif u.endswith("/files"):
                out.append("file")
            elif c["method"] == "PATCH":
                out.append("patch")
            elif c["method"] == "DELETE":
                out.append("delete")
            else:
                out.append(c["method"] + " " + u)
        return out


def _no_network(*a, **k):
    raise AssertionError("a test tried to use the network")


class Base(unittest.TestCase):
    def setUp(self):
        p = mock.patch("urllib.request.urlopen", _no_network)
        p.start()
        self.addCleanup(p.stop)
        self.tmp = Path(tempfile.mkdtemp())
        self.repo = self.tmp / "repo"
        folder = self.repo / "business" / "products" / "99-test"
        folder.mkdir(parents=True)
        (folder / "Thing.xlsx").write_bytes(b"PK fake xlsx")
        (folder / "etsy-thumbnail.png").write_bytes(b"\x89PNG thumb")
        (folder / "etsy-whats-inside.png").write_bytes(b"\x89PNG inside")
        rel = "business/products/99-test/"
        self.item = {"id": "99", "title": "Test Spreadsheet UK", "price_gbp": 7.0,
                     "description": "Does a thing.\n\nHow it was made: built with the help of AI tools.",
                     "tags": ["tag%d" % i for i in range(13)], "files": [rel + "Thing.xlsx"],
                     "images": [rel + "etsy-thumbnail.png", rel + "etsy-whats-inside.png"],
                     "errors": [], "warnings": []}
        self.tokens = self.tmp / ".tokens.json"
        self.tokens.write_text(json.dumps({"access_token": "42.access", "refresh_token": "42.refresh",
                                           "expires_at": 2e9, "refresh_by": 3e9}))
        self.state_path = self.tmp / "state.json"
        self.fake = FakeTransport()
        self.client = el.Etsy("KEYSTRING", "SHHSECRET", tokens_path=self.tokens, transport=self.fake,
                              clock=lambda: 1.9e9, sleep=lambda s: None)

    def sync(self, state):
        return el.sync_item(self.client, "123", self.item, state, 2078, state_path=self.state_path,
                            repo=self.repo, build_dir=self.tmp / "build", log=lambda *a: None)


class TestCreateFlow(Base):
    def test_call_order_create_then_images_then_file(self):
        self.sync({})
        self.assertEqual(self.fake.kinds(), ["create", "image", "image", "file"])
        create = self.fake.calls[0]
        self.assertTrue(create["url"].endswith("/v3/application/shops/123/listings"))
        form = urllib.parse.parse_qs(create["body"].decode())
        for f in ("quantity", "title", "description", "price", "who_made", "when_made", "taxonomy_id"):
            self.assertIn(f, form)  # required by createDraftListing
        self.assertEqual(form["type"], ["download"])
        self.assertEqual(form["is_supply"], ["false"])
        self.assertEqual(form["tags"][0].count(","), 12)
        # headers: x-api-key is keystring:shared_secret, bearer token from the token file
        self.assertEqual(create["headers"]["x-api-key"], "KEYSTRING:SHHSECRET")
        self.assertEqual(create["headers"]["Authorization"], "Bearer 42.access")
        img = self.fake.calls[1]
        self.assertTrue(img["url"].endswith("/listings/555/images"))
        self.assertIn(b'name="image"; filename="etsy-thumbnail.png"', img["body"])
        self.assertIn(b'name="rank"\r\n\r\n1\r\n', img["body"])
        self.assertIn(b'name="rank"\r\n\r\n2\r\n', self.fake.calls[2]["body"])
        fil = self.fake.calls[3]
        self.assertTrue(fil["url"].endswith("/listings/555/files"))
        self.assertIn(b'name="file"; filename="Thing.xlsx"', fil["body"])
        self.assertIn(b'name="name"\r\n\r\nThing.xlsx', fil["body"])
        self.assertTrue(fil["headers"]["Content-Type"].startswith("multipart/form-data; boundary="))
        # nothing publishes
        self.assertFalse(any(b"state=active" in c["body"] for c in self.fake.calls))

    def test_state_json_idempotent(self):
        state = {}
        self.sync(state)
        saved = json.loads(self.state_path.read_text())
        self.assertEqual(saved["99"]["listing_id"], 555)
        self.assertEqual(len(saved["99"]["images"]), 2)
        self.assertEqual(len(saved["99"]["files"]), 1)
        # second run, fresh process: reload state from disk
        self.fake.calls.clear()
        self.sync(json.loads(self.state_path.read_text()))
        self.assertEqual(self.fake.kinds(), ["patch"])  # update, no duplicate listing, no re-uploads
        patch = urllib.parse.parse_qs(self.fake.calls[0]["body"].decode())
        self.assertTrue(self.fake.calls[0]["url"].endswith("/listings/555"))
        self.assertNotIn("price", patch)
        self.assertNotIn("quantity", patch)
        self.assertEqual(json.loads(self.state_path.read_text())["99"]["listing_id"], 555)

    def test_changed_file_replaces_old_copy(self):
        self.sync({})
        old_id = json.loads(self.state_path.read_text())["99"]["files"]["Thing.xlsx"]["listing_file_id"]
        (self.repo / self.item["files"][0]).write_bytes(b"PK new version")
        self.fake.calls.clear()
        self.sync(json.loads(self.state_path.read_text()))
        self.assertEqual(self.fake.kinds(), ["patch", "delete", "file"])
        self.assertTrue(self.fake.calls[1]["url"].endswith("/files/%s" % old_id))

    def test_crash_after_create_does_not_duplicate(self):
        calls = {"n": 0}
        real = self.fake

        def flaky(method, url, headers, body):
            calls["n"] += 1
            if url.endswith("/images"):
                return 500, {}, b'{"error": "boom"}'
            return real(method, url, headers, body)
        self.client.transport = flaky
        with self.assertRaises(el.EtsyError):
            self.sync({})
        self.client.transport = real
        real.calls.clear()
        self.sync(json.loads(self.state_path.read_text()))
        self.assertEqual(real.kinds(), ["patch", "image", "image", "file"])

    def test_expired_token_is_refreshed_first(self):
        self.tokens.write_text(json.dumps({"access_token": "42.old", "refresh_token": "42.refresh",
                                           "expires_at": 1.0, "refresh_by": 3e9}))
        self.sync({})
        self.assertEqual(self.fake.kinds()[0], "token")
        tok = urllib.parse.parse_qs(self.fake.calls[0]["body"].decode())
        self.assertEqual(tok["grant_type"], ["refresh_token"])
        self.assertEqual(tok["client_id"], ["KEYSTRING"])
        self.assertNotIn("x-api-key", self.fake.calls[0]["headers"])
        self.assertEqual(self.fake.calls[1]["headers"]["Authorization"], "Bearer 42.newaccess")
        self.assertEqual(json.loads(self.tokens.read_text())["access_token"], "42.newaccess")

    def test_blocked_items_are_never_sent(self):
        self.item["errors"] = ["title too long"]
        with self.assertRaises(SystemExit):
            self.sync({})
        self.item["errors"] = []
        with self.assertRaises(SystemExit):   # no category id
            el.sync_item(self.client, "123", self.item, {}, None, state_path=self.state_path, repo=self.repo)
        self.item["id"] = "18"
        with self.assertRaises(SystemExit):
            self.sync({})
        self.assertEqual(self.fake.calls, [])


class TestPublish(Base):
    def test_publish_sets_active_only_with_draft_image_and_file(self):
        with self.assertRaises(SystemExit):
            el.publish_item(self.client, "123", self.item, {}, state_path=self.state_path, log=lambda *a: None)
        state = {}
        self.sync(state)
        self.fake.calls.clear()
        el.publish_item(self.client, "123", self.item, state, state_path=self.state_path, log=lambda *a: None)
        self.assertEqual(self.fake.kinds(), ["patch"])
        self.assertEqual(urllib.parse.parse_qs(self.fake.calls[0]["body"].decode()), {"state": ["active"]})
        self.assertEqual(json.loads(self.state_path.read_text())["99"]["state"], "active")

    def test_publish_without_yes_sends_nothing(self):
        with mock.patch.object(el, "Etsy", side_effect=AssertionError("client built")), \
                mock.patch("builtins.print"):
            self.assertEqual(el.main(["publish", "01"]), 0)
        with self.assertRaises(SystemExit):
            el.main(["publish", "18", "--yes"])


class TestAuthBits(unittest.TestCase):
    def test_pkce_rfc7636_vector(self):
        self.assertEqual(el.pkce_challenge("dBjftJeZ4CVP-mB92K27uhbUJU1p1r_wW1gFWFOEjXk"),
                         "E9Melhoa2OwvFrEMTJguCHaoeK1t8URWbuGJSstw-cM")
        v, c = el.pkce_pair()
        self.assertTrue(43 <= len(v) <= 128)
        self.assertEqual(el.pkce_challenge(v), c)

    def test_parse_redirect(self):
        url = "https://localhost:3003/etsy-callback?code=abc123&state=xyz"
        self.assertEqual(el.parse_redirect(url, "xyz"), "abc123")
        with self.assertRaises(SystemExit):
            el.parse_redirect(url, "other")
        self.assertEqual(el.parse_redirect("  abc123 \n", "xyz"), "abc123")
        with self.assertRaises(SystemExit):   # no scheme, wrong state: still checked
            el.parse_redirect("localhost:3003/etsy-callback?code=abc&state=bad", "xyz")
        self.assertEqual(el.parse_redirect("localhost:3003/etsy-callback?code=abc&state=xyz", "xyz"), "abc")


class TestCloudMode(Base):
    def test_auth_start_then_finish(self):
        pend, toks = self.tmp / "pend.json", self.tmp / "new_tokens.json"
        fake = self.fake
        real = el.Etsy
        mk = lambda k, s, **kw: real(k, s, tokens_path=toks, transport=fake, clock=lambda: 1.9e9)
        env = {"ETSY_API_KEY": "KEYSTRING", "ETSY_VIA_PROXY": "1"}
        with mock.patch.dict("os.environ", env, clear=True), mock.patch.object(el, "PENDING_AUTH_PATH", pend), \
                mock.patch.object(el, "TOKENS_PATH", toks), mock.patch.object(el, "Etsy", side_effect=mk), \
                mock.patch("builtins.print") as pr:
            self.assertEqual(el.main(["auth", "--start"]), 0)
            link = [c.args[0] for c in pr.call_args_list if "oauth/connect" in str(c.args[0])][0]
            q = urllib.parse.parse_qs(urllib.parse.urlparse(link.strip()).query)
            self.assertEqual(q["client_id"], ["KEYSTRING"])
            self.assertIn("shops_w", q["scope"][0])
            st = json.loads(pend.read_text())["state"]
            with self.assertRaises(SystemExit):   # wrong state is refused
                el.main(["auth", "--finish", "https://localhost:3003/etsy-callback?code=c1&state=bad"])
            el.main(["auth", "--finish", "https://localhost:3003/etsy-callback?code=c1&state=" + st])
        self.assertTrue(toks.is_file())
        self.assertFalse(pend.exists())
        self.assertEqual(oct(toks.stat().st_mode & 0o777), "0o600")
        # with tokens already saved, a fresh --start/--finish still goes through (re-approval for new scopes)
        with mock.patch.dict("os.environ", env, clear=True), mock.patch.object(el, "PENDING_AUTH_PATH", pend), \
                mock.patch.object(el, "TOKENS_PATH", toks), mock.patch.object(el, "Etsy", side_effect=mk), \
                mock.patch("builtins.print"):
            el.main(["auth", "--start"])
            st2 = json.loads(pend.read_text())["state"]
            n = len(self.fake.calls)
            el.main(["auth", "--finish", "https://localhost:3003/etsy-callback?code=c2&state=" + st2])
        self.assertEqual(urllib.parse.parse_qs(self.fake.calls[n]["body"].decode())["code"], ["c2"])
        body = urllib.parse.parse_qs(self.fake.calls[0]["body"].decode())
        self.assertEqual(body["code"], ["c1"])
        self.assertEqual(body["client_id"], ["KEYSTRING"])
        # the secret never reaches this process: the header carries the proxy placeholder
        self.assertEqual(self.fake.calls[1]["headers"]["x-api-key"], "KEYSTRING:set-by-proxy")

    def test_no_secret_and_no_proxy_stops(self):
        with mock.patch.dict("os.environ", {"ETSY_API_KEY": "K"}, clear=True), self.assertRaises(SystemExit):
            el._client()

    def test_shop_text(self):
        ann = el.shop_announcement()
        self.assertTrue(ann.startswith("New for January"))
        self.assertNotIn("Change it in February", ann)
        with mock.patch.dict("os.environ", {"ETSY_API_KEY": "K", "ETSY_SHARED_SECRET": "S", "ETSY_SHOP_ID": "123"}), \
                mock.patch.object(el, "Etsy", return_value=self.client), mock.patch("builtins.print"):
            el.main(["shop-text"])
            self.assertEqual(self.fake.calls, [])   # without --yes nothing is sent
            el.main(["shop-text", "--yes"])
        c = self.fake.calls[-1]
        self.assertEqual((c["method"], c["url"]), ("PUT", el.API_BASE + "/shops/123"))
        body = urllib.parse.parse_qs(c["body"].decode())
        self.assertEqual(body["announcement"], [ann])
        self.assertTrue(body["digital_sale_message"][0].startswith("Thank you for your order."))
        self.assertTrue(body["digital_sale_message"][0].endswith("refund you."))


class TestStats(unittest.TestCase):
    def test_diagnose_follows_launch_plan(self):
        self.assertEqual(el.diagnose(500, 0, 2, 3)[0], "There's demand")
        self.assertEqual(el.diagnose(10, 0, 0, 5)[1], "Wait")
        self.assertEqual(el.diagnose(49, 5, 0, 14)[0], "Search isn't finding it")
        self.assertEqual(el.diagnose(300, 3, 0, 20)[0], "Views, but almost no favourites")
        self.assertEqual(el.diagnose(300, 4, 0, 20)[0], "Favourites, but no sales")

    def test_gather_totals_only(self):
        now = 1.9e9
        def transport(method, url, headers, body):
            if "/listings?" in url:
                return 200, {}, json.dumps({"count": 2, "results": [
                    {"listing_id": 1, "title": "A | B", "views": 80, "num_favorers": 4,
                     "original_creation_timestamp": now - 30 * 86400, "state_timestamp": now - 20 * 86400},
                    {"listing_id": 2, "title": "C", "views": 10, "num_favorers": 0,
                     "original_creation_timestamp": now - 3 * 86400}]}).encode()
            return 200, {}, json.dumps({"count": 1, "results": [{"name": "Buyer Name", "transactions": [
                {"listing_id": 1, "quantity": 2, "price": {"amount": 400, "divisor": 100}}]}]}).encode()
        tok = Path(tempfile.mkdtemp()) / "t.json"
        tok.write_text(json.dumps({"access_token": "a", "refresh_token": "r", "expires_at": 2e9, "refresh_by": 3e9}))
        c = el.Etsy("K", "S", tokens_path=tok, transport=transport, clock=lambda: now)
        seen = []
        orig = transport
        def transport2(method, url, headers, body):
            seen.append(url)
            return orig(method, url, headers, body)
        c.transport = transport2
        rows = el.gather_stats(c, "123", now)
        self.assertTrue(any("was_paid=true" in u and "was_canceled=false" in u for u in seen))
        self.assertEqual([(r["sales"], r["gross"], r["days"]) for r in rows], [(2, 8.0, 20), (0, 0.0, 3)])
        md = el.stats_markdown(rows, "2027-01-20")
        self.assertNotIn("Buyer Name", md)
        self.assertIn("| A / B | 20 | 80 | 4 | 2 | 8.00 | There's demand |", md)


class TestRealListings(unittest.TestCase):
    """Parses the real business/products files (read-only)."""

    @classmethod
    def setUpClass(cls):
        cls.plan = el.build_plan()

    def test_product_18_is_never_in_the_plan(self):
        self.assertNotIn("18", [i["id"] for i in self.plan["items"]])
        self.assertTrue(any(x["folder"].startswith("18-") for x in self.plan["excluded"]))

    def test_preview_images_follow_thumbnail_in_order(self):
        rec = next(i for i in self.plan["items"] if i["id"] == "41")
        names = [x.rsplit("/", 1)[1] for x in rec["images"]]
        self.assertEqual(names[:2], ["etsy-thumbnail.png", "etsy-whats-inside.png"])
        self.assertEqual(names[2:], ["etsy-preview-1.png", "etsy-preview-2.png", "etsy-preview-3.png"])

    def test_every_listing_parsed(self):
        ids = [i["id"] for i in self.plan["items"]]
        self.assertEqual(ids, ["01", "02", "03", "04", "05", "07", "08", "09", "10", "11", "12", "13", "14", "15",
                               "16", "17", "19", "20", "21", "22", "23", "24", "25", "26", "27", "28", "29", "30", "31", "32", "33", "34", "35", "36", "37", "38", "39", "40", "41", "42", "43", "44", "B1", "B2", "B3", "B4", "B5", "B6", "B7", "B8"])
        for it in self.plan["items"]:
            self.assertTrue(it["title"] and it["description"] and it["price_gbp"], it["id"])
            self.assertEqual(len(it["tags"]), 13, it["id"])
            self.assertTrue(it["files"], it["id"])
            self.assertIn("How it was made:", it["description"], it["id"])
            self.assertNotIn("SHOP_SETUP", it["description"], it["id"])
            for f in it["files"]:
                self.assertNotRegex(f, r"build_|make_", it["id"])
            self.assertEqual(len(it["files"]), len(set(it["files"])), it["id"])
            if it["id"].startswith("B"):
                self.assertEqual(len(it["components"]), len(set(it["components"])), it["id"])

    def test_rule_checker_catches_problems(self):
        rec = {"id": "99", "title": "x" * 141 + " & a & b", "price_gbp": 5.0, "description": "No disclosure.",
               "tags": ["a"] * 11 + ["this tag is far too long"], "files": [], "images": []}
        rec.update(errors=[], warnings=[])
        el.validate(rec)
        joined = " | ".join(rec["errors"])
        for needle in ("title is", "'&' 2 times", "need exactly 13", "max 20", "AI-disclosure", "no product file"):
            self.assertIn(needle, joined)


if __name__ == "__main__":
    unittest.main()
