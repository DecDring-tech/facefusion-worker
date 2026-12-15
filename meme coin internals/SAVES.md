# Saves

Each save is a frozen point we can always go back to. Later saves are separate copies — they never change an earlier one.

## Save 1 — "Graduation bot" (lead 2) · frozen 2026-12-15 20:00 UTC

- **Git:** commit `f2356513b9b38ccea4896a3a6b365359c020f7e8` on branch `claude/meme-coins-knowledge-vault-56pq48`.
  To get it back exactly: download
  `https://github.com/DecDring-tech/facefusion-worker/archive/f2356513b9b38ccea4896a3a6b365359c020f7e8.zip`.
- **Where it runs:** your desktop `C:\MemeBot\meme coin internals\` and the pen drive copy (`<pen>:\MemeBot\`).
  Keep those as Save 1 — Save 2 lives in its own folder and never overwrites them.
- **What it does:** watches every pump.fun graduation; buys when ≥ 21.8568 SOL was bought in the coin's very first
  second (launch block), creator alone < 50 SOL, coin < 7 days old, address ends in "pump"; sells at 3×, −50%, or
  after 16 h. Paper mode by default; Live needs a wallet key + confirmation tick.
- **Bot features:** clean control page with live chart of the real PumpSwap pool, money settings (balance, per-coin
  size, max coins, daily loss limit, TP/SL/hold), open positions with entry/now/target/stop, full closed-trade
  history that survives restarts, wins/losses/profit rebuilt from history, missed-coin counter, Helius-friendly
  4-second check.
- **Research results (honest):**
  - The backtest looked strongly profitable (+11–30%/trade) **but that was an artifact**: "85 SOL" coins that
    graduate in the same second they launch jump ~2.65× within their first minute, and the test bought at the start
    of that minute. With a realistic buy price, lead 2 is about **−15%/trade overall**; the other coins are about
    −7% historically, +10% on 47 brand-new coins. See `research/FINDINGS.md` (2026-12-15 20:10 UTC).
  - Live practice trader day 1 (real prices, fake money, 0.1 SOL/coin): +0.51 SOL after 14 closed trades (5 wins),
    with several −86…−98% crashes. Small sample.
  - **Verdict: not proven. No real money.**
- **Key files:** `app/graduation.py` (the rule), `app/engine.py`, `app/web/index.html`, `app/settings.json`;
  research: `research/lead2_test.py`, `research/live_paper.py`, `research/backfill.py`, `research/FINDINGS.md`,
  `research/cloud_data/LEAD2_REPORT.md`, `research/cloud_data/LIVE_PAPER.md`.

## Save 2 — "Rapid sniper" · started 2026-12-15

- Copy of Save 1's bot in `meme coin internals/save 2/` — edited separately; Save 1 is never touched.
- Idea under test: very fast in-and-out trades that only ride rising ("green") moves.
- Status: research first — nothing is trusted until it passes the corrected, realistic test.
