# 🐸 Meme Coin Internals

An automated pump.fun trading bot with a one-click control page.
It watches every new launch, filters out likely rugs, buys the ones that pass ~10 seconds after launch,
and manages each position with a take-profit ladder, a moonbag aimed at $1M market cap, and stops.

> **Read this first — honestly.** Nobody, including this bot, can guarantee profit. Most new meme coins go to
> zero, and you compete with the coins' own creators and faster bots (see vault 8.8, 17, 18.1, 18.27).
> This bot gives you a disciplined, measurable system — **not** a money machine. Prove it in **Paper** mode first.
> Not financial advice.

---

## Quick start

1. **Install Python 3** (once) from <https://www.python.org/downloads/>. On Windows tick **"Add python.exe to PATH"**.
2. **Double-click START**
   - Mac: `START (Mac).command` (if macOS blocks it: right-click → Open → Open)
   - Windows: `START (Windows).bat`
   - Linux: `./start.sh`
3. Your browser opens the control page. Click **START**. It begins in **Paper** mode (fake money, real market data).

The first run creates two files in `keys/`. You only need them for live trading or better speed.

## The keys folder

| File | Line to fill in | Needed for |
|---|---|---|
| `keys/wallet secret key.txt` | `PHANTOM_SECRET_KEY=` your Phantom private key | Live trading |
| `keys/api keys required.txt` | `HELIUS_API_KEY=` free key from helius.dev | Live trading (and faster, more reliable paper mode) |
| | `PUMPPORTAL_API_KEY=` | Optional, not needed |

- Phantom: **Settings → Manage Accounts → (account) → Show Private Key**.
- **Use a brand-new Phantom account** holding only money you can afford to lose completely.
- These files are blocked from git (`.gitignore`) and never leave your computer. The key is only used to
  sign transactions locally. **Never paste it into any chat, site or DM.**
- After editing a key file: save it, close the bot window, and double-click START again.

## Going live (only after paper results justify it)

1. Run Paper mode for **several days** and read `data/trades.csv` and `data/outcomes.csv`.
   Paper results are *optimistic* (real fills are worse: bots, slippage, failed transactions).
2. Fill in both key files. Send a **small** amount of SOL to the bot wallet.
3. On the page: click **Live**, tick the confirmation box, click **Live** again, then **START**.
4. Start with tiny sizes (`buy_amount_sol` 0.01–0.05). The bot stops buying for the day at `daily_loss_limit_sol`.

Buttons: **START** = begin buying · **Stop buying** = no new buys, open positions still managed ·
**Sell all & stop** = exit everything now.

## How it decides (all in `app/settings.json`)

| Stage | Default rule | Why (vault) |
|---|---|---|
| Creation | Skip if dev bought > 1.5 SOL or > 8% of supply, mayhem mode, missing name | Big dev bags dump (17.12, 20.5) |
| Entry @ 10s | Still on the curve, market cap up **15–150%**, ≥ 10 transactions | Real early buying, not already pumped (18.9, 20.13) |
| Holders | Largest holder ≤ 8%, top 10 ≤ 30% (excluding the curve) | Concentration = rug risk (17.9) |
| Size | 0.05 SOL per buy, max 3 open, daily loss limit 0.3 SOL | Survive the zeros (18.27) |
| Take profit | Sell 50% at 2x (initials out), 25% at 5x, 15% at 20x | Bank wins early (8.5, 18.28) |
| Moonbag | Last 10% rides to **$1M market cap** | Your target |
| Stops | −50% stop loss · trailing stop 40% off peak once 2x · time stop if < 1.3x after 10 min | Cut losers fast (8.7) |

To change settings, copy `settings.json` to `settings.local.json`, edit that file, and restart.

## The data it collects (your edge-finder)

| File | What's in it |
|---|---|
| `data/launches.csv` | Every launch it judged: features at creation and at 10s, decision and reason |
| `data/trades.csv` | Every buy/sell with mode, size, multiple, market cap, signature |
| `data/outcomes.csv` | What happened 5 and 30 min later to coins it **bought and skipped** |

`outcomes.csv` is how you find out whether the filters actually pick winners — e.g. did the skipped coins
do better than the bought ones? Tune one setting at a time and compare.

## 🔬 The boomer study (runs automatically)

While START is running, a research recorder logs **every** pump.fun launch to `data/research/`:
its price path, transaction counts and a snapshot each time it first crosses $5k / $8k / $12k / $16k / $20k.
(With a Helius key it also records holder concentration at each snapshot.)

Double-click **BOOMER REPORT** any time. It:
1. Labels every coin at least 6 hours old: **boomer = reached $300k+** (fake market caps excluded —
   a "market cap" more than 50× the real liquidity is treated as fake).
2. Shows the base rate (how many coins that hit $12k became boomers) and the break-even hit rate.
3. For each early signal, shows the rule that most raises the boomer rate ("lift").

You need roughly **20–50 genuine boomers** before the rules mean anything — at ~3 a day that's 1–3 weeks of
leaving START running. The longer it runs, the better the answers. Run the report daily: it re-checks coins
and keeps their highest-seen market cap. Options, e.g. a $20k entry and $1M boomers:
`BOOMER REPORT` → or in a terminal: `python research/boomer_report.py --entry 20000 --boomer-usd 1000000`.

Findings so far: `research/FINDINGS.md`.

## Troubleshooting

| Problem | Fix |
|---|---|
| Page says "bot not running" | The START window was closed — double-click START again |
| Many "couldn't check holders" skips | Add a free `HELIUS_API_KEY` (public Solana RPC is rate-limited) |
| Live button refuses | It says why: missing key, missing Helius key, unticked box, or positions still open |
| Live buy/sell failed | Network congestion: raise `priority_fee_sol` slightly; check the wallet has SOL for fees |
| macOS "unidentified developer" | Right-click `START (Mac).command` → Open → Open |

## What it will never do

No sandwiching, front-running, wash trading, fake volume or pump-group coordination — those take money from
other traders by deception and are illegal (vault 23.31, 24.31). It only buys and sells for your own wallet.

⏳ pump.fun, PumpPortal and Jupiter change their systems. If trading breaks after an update, check their docs.
