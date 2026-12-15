"""Meme Coin Internals — starts the trading engine and the local control page.

The page is served only on this computer (127.0.0.1). Nothing is exposed to
the internet. Close this window (or press Ctrl+C) to shut the bot down.
"""
import asyncio
import json
import os
import sys
import threading
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import keys  # noqa: E402
from engine import Engine  # noqa: E402

sys.path.insert(0, os.path.join(os.path.dirname(HERE), "research"))


def load_settings():
    with open(os.path.join(HERE, "settings.json"), encoding="utf-8") as f:
        s = json.load(f)
    local = os.path.join(HERE, "settings.local.json")
    if os.path.exists(local):
        with open(local, encoding="utf-8") as f:
            s.update(json.load(f))
    return s


def make_handler(engine):
    web_dir = os.path.join(HERE, "web")

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *a):  # keep the console quiet
            pass

        def _json(self, obj, code=200):
            body = json.dumps(obj).encode()
            self.send_response(code)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self):
            if self.path == "/api/state":
                return self._json(engine.snapshot())
            path = "index.html" if self.path in ("/", "/index.html") else None
            if not path:
                self.send_error(404)
                return
            with open(os.path.join(web_dir, path), "rb") as f:
                body = f.read()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def do_POST(self):
            # Only accept requests from this page (blocks other websites poking the bot).
            origin = self.headers.get("Origin", "")
            if origin and not origin.startswith(("http://127.0.0.1", "http://localhost")):
                return self._json({"ok": False, "error": "forbidden origin"}, 403)
            length = int(self.headers.get("Content-Length") or 0)
            data = json.loads(self.rfile.read(length) or b"{}")
            if self.path == "/api/start":
                engine.cmd_start()
                return self._json({"ok": True})
            if self.path == "/api/stop":
                engine.cmd_stop()
                return self._json({"ok": True})
            if self.path == "/api/sell_all":
                engine.cmd_sell_all()
                return self._json({"ok": True})
            if self.path == "/api/settings":
                ok, err = engine.cmd_settings(data)
                return self._json({"ok": ok, "error": err})
            if self.path == "/api/mode":
                ok, err = engine.cmd_set_mode(data.get("mode", "paper"), bool(data.get("confirmed")))
                return self._json({"ok": ok, "error": err})
            self._json({"ok": False, "error": "unknown"}, 404)

    return Handler


def main():
    created = keys.ensure_key_files()
    settings = load_settings()
    keypair, key_err = keys.load_keypair()
    api = keys.load_api_keys()
    engine = Engine(settings, keypair, api, key_err)
    if created:
        engine.log("Created the key files in the keys folder. Fill them in, save, then restart to trade live.")

    port = int(settings.get("web_port", 8777))
    server = ThreadingHTTPServer(("127.0.0.1", port), make_handler(engine))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{port}/"
    print("=" * 60)
    print(" Meme Coin Internals is running.")
    print(f" Control page: {url}")
    print(f" Wallet: {keypair.pubkey() if keypair else 'none (paper mode only)'}")
    print(" Keep this window open. Close it (or Ctrl+C) to stop the bot.")
    print("=" * 60)
    if "--no-browser" not in sys.argv:
        webbrowser.open(url)
    async def run_all():
        tasks = [engine.run()]
        if settings.get("record_research", True):
            from recorder import Recorder
            rec = Recorder(engine.chain.rpc_url, None, verbose=False)
            engine.recorder = rec
            engine.log("🔬 Research recorder on: logging every launch to data/research/ (for the boomer study).")
            tasks.append(rec.run())
        await asyncio.gather(*tasks)

    try:
        asyncio.run(run_all())
    except KeyboardInterrupt:
        print("\nShutting down. Any open live positions stay in your wallet.")
    finally:
        server.shutdown()


if __name__ == "__main__":
    main()
