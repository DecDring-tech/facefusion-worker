# Gold — edge search findings (started 18 Dec 2026)

Same strict method as the meme-coin work: decide on closed bars only, trade at the next open, real costs,
three time periods (TRAIN oldest 50% / CHECK next 25% / FINAL newest 25%). A rule only counts if it wins in
all three. For gold the bar is higher than "made money", because simply holding gold made money:
**buy-and-hold GLD 2004–2026: +7.9%/yr, +10.5%/yr, +12.5%/yr in the three periods (Sharpe 0.48 / 0.78 / 0.71,
worst drop −45%).** A trading rule has to beat that on risk-adjusted return to be an edge.

## 1. Daily trend and dip-buying rules (`daily_edge_test.py`, GLD 2004–2026, 0.05% a side)
30 rules: price above 20/50/100/150/200-day average, average crossovers, 1/3/6/12-month momentum, Donchian
breakouts, RSI(2) dip-buying; long-only and long/short. **0 of 30 beat buy-and-hold in all three periods.**
Long/short versions lose badly (gold rose over the long run). Trend filters (e.g. "hold only when above the
200-day average") give similar returns in the later periods with smaller drops (FINAL: +11.3%/yr, worst
drop −20% vs −35%), so they are a risk-reduction tool, not a money-making edge.

## 2. Time of day (`session_test.py`, gold futures hourly, Jul 2024–Dec 2026, 0.01% a side)
276 hold windows (every start hour × 1–8 hour holds × long/short). **0 pass.** The 2–3 hours with t≈2 are what
chance alone produces when you test 24 hours.

## 3. Calendar and gold/silver ratio (`calendar_ratio_test.py`)
Day of week (open→close): all negative after costs. Turn of month: not significant (t=1.2).
Gold/silver ratio mean reversion (6 versions): **0 pass.**

## 4. The one real pattern: gold rises overnight, not during US trading hours
GLD 2004–2026, before costs: US daytime (open→close) ≈ +0.1%/yr; overnight (close→open) ≈ +10.7%/yr —
true in all three periods. Holding only overnight would have beaten buy-and-hold on risk-adjusted terms
**if trading were free** (Sharpe 0.59/1.14/1.02 vs 0.48/0.78/0.71).
But it means two trades every day (≈500 a year), so costs decide everything:
- at 0.005% a side it still beats buy-and-hold only in 2 of 3 periods;
- at 0.01% a side (about what a UK retail trader pays at best) it no longer beats buy-and-hold;
- via UK spread betting it is hopeless (overnight financing is charged every night it is held).
Checked on gold futures hourly data (Jul 2024–Dec 2026): it worked in the first two periods but turned
negative in the latest one (−0.02% to −0.06% a night). **Verdict: real historically, too thin after costs and
fading recently — not tradeable for a UK retail account.**

## 5. Macro filters (`macro_filter_test.py`)
Hold gold only when real yields are falling (TIPS ETF rising) or the dollar is falling over the past
1 week to 6 months: **0 of 8 beat buy-and-hold.** The textbook drivers explain gold after the fact but don't
time it well enough to beat simply holding. (FRED was unreachable from here, so TIP and DXY were used.)

## Bottom line so far
No trading edge found. The honest money-maker in gold has been **owning it cheaply for the long term**
(e.g. a low-fee UK gold ETC inside a Stocks & Shares ISA, or UK Britannia/Sovereign coins, which are
CGT-free), which is an investment decision, not a trading crack — and gold has had multi-year losing stretches
(1980–2001, 2011–2015).

## 6. ICT / intraday setups on one-minute bid/ask data (`ict_backtest.py`) — EARLY LOOK, Apr–Dec 2026 only
Real bid/ask spread + $0.05/oz slippage a side, limit orders fill only if a later bar trades through, stops fill at
the stop or worse on gaps, a bar touching both stop and target counts as a loss, decisions on closed bars only.
- Silver Bullet, London raid (Asian-range sweep reversal), Judas/NY reversal, Turtle Soup on PDH/PDL, FVG with daily
  bias — 4 reward:risk settings each: **0 of 21 pass.** London raid loses consistently (t = −3.2).
- **Candidate found: London breakout of the Asian range** (Asian range = 00:00–05:00 UK; in 07:00–10:00 UK the first
  5-minute close beyond it → enter that way at the next minute; stop at the range mid or far side; target 1–3R; flat by
  16:00 UK). 129 trades: **7 of 8 variants pass**, about +0.15R to +0.30R and +$6–7/oz a trade, positive in all three
  periods, and it survives an extra $0.30–0.60 a trade of retail broker spread.
- **Big caveat:** this was found by looking at the London-raid result first (data snooping), on only 8½ months. It
  must now pass on data it has never seen (2023 – March 2026, downloading) before it counts.

## 7. Zone recovery / hedge-and-recover (`zone_recovery_test.py`, Apr–Dec 2026 one-minute bid/ask, $10,000 start)
- **Classic (growing sizes 1, 3, 6, 12, 24 oz…):** wins up to 94% of cycles but loses money in all 24 settings;
  zones of $3–10 wipe out the account; $20 zones end at −7% to −54%. A handful of blow-ups outweigh hundreds of
  small wins.
- **Fixed size on every leg (`FIXED=1`):** win rate falls to 35–48% (with equal sizes there is nothing to "recover"
  the locked-in loss except a clean breakout), and every setting still loses (best −8%); small zones grind the
  account to zero through spread + financing paid on both legs.
- Verdict: hedging does not create an edge; it only rearranges the same price moves and adds costs.

## 8. Getting to the bottom of the zone-recovery "winner" (`zr_robust.py`)
In-sample (Apr–Dec 2026) the session-start version (cycles start only at 07:00 and 13:30 UK) had one winning setting:
$20 zone / $20 target, 7 legs: +20%. On fresh data (Sep 2025 – Apr 2026) that exact setting made +14% again.
Then the robustness check on all 15 months (Sep 2025 – Dec 2026), changing one thing at a time:
- zone $15: −30% · $18: −37% · **$20: +41%** · $22: +18% · $25: −68% · $30: −41%
- start times 07:00 only: −12% · 13:30 only: −8% · 08:00 + 14:30: −60% · every hour 07–16: −50%
**A real edge is a broad plateau; this is a single spike.** Moving the zone by $2 or the start time by an hour flips
+41% into −37%…−60%. The whole result hangs on whether 4 or 12 blow-ups happen — i.e. on luck in where the chop
falls. Verdict: **not an edge. Do not trade it.**

## 9. London breakout on fresh data — FAILED
The candidate from section 6 (found on Apr–Dec 2026) was run unchanged on Aug 2025 – Apr 2026, data it had never
seen: **all 8 variants lose** (−$2 to −$7 per oz per trade, 118 trades; 36–50% winners), with or without extra broker
spread. The in-sample result was luck/regime — exactly the Save 1 trap, caught this time before any money went in.

## 10. Getting to the bottom of the London breakout (`lbo_robust.py`, Jul 2025 – Dec 2026, 257 trades)
Exact rules and 13 one-at-a-time changes (Asian window, entry window, stop, 1–3R, exit time). Every version shows the
same shape: **loses in the oldest period (Jul 2025 – spring 2026, about −$1 to −$5 per oz a trade) and wins in the two
later periods (+$2 to +$10)**. Over all 16 months it nets only about +$1 to +$3 per oz a trade — small next to gold's
$50–100 daily range and not statistically reliable. It is a **regime effect** (it paid while gold was in its 2026 slide),
not a steady edge: it fails the "win in all three periods" rule in every variant. Still to run: 2023 – mid-2025.

## 11. Other markets (Phase 2)
- **Diversified trend following** (`tf_portfolio.py`, 35 ETFs 2002–2026, vol-targeted, weekly/monthly, 6 look-back
  sets, long/short and long-only): **0 of 24 pass.** Long/short lost money from 2014 onward; long-only roughly matched or
  trailed simply holding the same markets.
- **Simple buy-and-hold portfolios** (`portfolios_test.py`, monthly rebalance, 0.1% costs): diversified mixes made money in
  all three periods. In pounds (UK investor, 2005–2026): **Golden Butterfly +9.6%/yr, worst drop −14%, 2 losing years of 22**;
  Permanent Portfolio +8.8%/yr (−16%); 60/40 +9.9%/yr (−19%); shares+gold 80/20 +12.0%/yr (−23%). A 10-month trend filter
  lowered returns in pounds without reliably lowering drops.
- **Conclusion:** the only thing that passed every test is long-term ownership of a diversified mix (investing, not
  trading). Written up for Dec in `PRESENTATION.md`.
- **Robustness (`portfolios_robust.py`, pounds):** every 5-year window starting each month 2005–2021 made money for all four
  mixes. Golden Butterfly: worst +4.8%/yr, median +9.7%, best +15.0% (195 windows, 0% losing).
- **Borrow-to-invest & withdrawals (`gb_loans_income.py`):** a £10k personal loan invested in the Golden Butterfly and repaid
  monthly nets only a few hundred to ~£2k at 6–8% APR and ends below zero in 14–43% of start dates; at ≥10% APR it loses more
  often than not. Living off £1M: 4–7% a year never ran out (2005–2026); 9% ran out in 3% of start dates and the median pot
  shrank to ~£610k. Realistic: ~£50–60k/yr per £1M.

## 12. Strategy lab (`strategy_lab.py`) — gold, one-minute bid/ask, Jun 2024 – Dec 2026 (data still downloading back to 2023)
30 classic strategies (opening-range breakouts NY/London, failed-break fades, VWAP/TWAP reversion, intraday momentum,
previous-day high/low breakout and fade, NR7 and inside-day breakouts, Raschke 80-20, Asian Bollinger reversion, and H1
swing systems: EMA crosses, Supertrend, MACD, Donchian 20/55, RSI(2), Bollinger squeeze). PASS bar: positive in all three
periods AND t > 3 (multiple-testing correction). **0 pass.** Positive in all three periods but not significant (t ≈ 1–2):
previous-day-high/low breakout (+0.07–0.08%/trade, t≈2.0), NR7 and inside-day breakouts (+0.16–0.19%, ~90 trades),
H1 EMA 9/21, MACD and Donchian 55 trend systems. These are all "trend/breakout" rules and 2024–2026 was an unusually
trending period for gold (big rally then a 35% slide) — they must be re-checked on 2023 and on other markets (EUR/USD,
S&P 500 downloading) before they count. Fades/mean-reversion lost.

## 13. Full 2023–2026 one-minute data (download finished 18 Dec; 1,010 trading days, 11 missing days)
Everything re-run on the full history. **Nothing passes.**

| Test | Result on 2023–Dec 2026 |
|---|---|
| Strategy lab, 30 strategies (`strategy_lab.py`) | **0 pass.** The two "near" ones from §12 fall apart: PDH/PDL breakout RR2 t=1.25 (loses in the oldest period), intraday momentum Asia+London→NY t=1.48 (flat in the first two periods). Trend rules (H1 EMA 9/21, 50/200, Supertrend, Donchian 20) are positive in all three periods but t=0.4–1.5 — that's gold's huge 2023–26 rally, not an edge. Fades and mean reversion still lose. |
| ICT models, 29 variants (`ict_backtest.py`) | **0 pass.** FVG+bias t=−3.6, Silver Bullet t=−3.5 — reliably *negative*. Same on 2023–Jul 2025 alone: 0 of 29. |
| Zone recovery, exact "winner" ($20 zone, 07:00/13:30 UK starts) on 2023–Jul 2025 | **Loses: −3% to −31%** across legs/targets; price-scaled version (PCT=0.55) −33% to −41%. Confirms §8: the earlier +14% was a lucky period. |
| London breakout robustness grid (`lbo_robust.py`) | Positive in all three periods in 10 of 14 versions, +$0.6–1.6/oz per trade. But see the next row. |
| London breakout, deeper (`lbo_deep.py`, in R so the gold price level doesn't distort it) | All trades: +0.035R, **t=1.0** (needs >3). By year: 2023 −0.10R, 2024 +0.08R, 2025 +0.03R, 2026 +0.13R. The winning side flips: longs made the money in 2024–25 (gold rally), shorts in 2026. **Verdict: noise plus the bull market, not a repeatable edge.** |
| EUR/USD and US500 labs | Only ~6 and ~12 months of data so far — 0 pass, too short to judge. Downloads continue. |

**Bottom line after ~400 strategy/setting tests on gold: no short-term trading rule beats costs reliably.**
Holding gold (or a portfolio with gold — `GOLDEN_BUTTERFLY.md`) is the only thing that made money in a way that held up.

## 14. Other markets on the same full one-minute data (2023–2026)

Same strict rules as §12–13: decide on closed bars, enter at the next bar's open at the real bid/ask, plus slippage,
stop-first if a bar touches both, TRAIN / CHECK / FINAL periods by date. Pass = positive in all three AND t>3.

| Market | Data | Strategy lab (30 rules) | ICT / SMC (29 variants) |
|---|---|---|---|
| **US500** (S&P 500 index CFD) | 1,329,104 one-minute bars, 1,024 days, Jan 2023 – Dec 2026, 6 missing days; slip 0.06 pts/side | **0 pass.** Best: NY opening-range 09:30–10:00 RR2 t=+1.22; PDH/PDL fade RR2 t=+0.80 (lost in FINAL). Worst: London failed-break fade t=−3.54, Donchian 20 t=−3.05 | **0 pass.** Best: Judas/NY reversal RR1.5 t=+0.12 (lost in FINAL). Silver Bullet t=−6.96, FVG+bias t=−5.11, London breakout t=−4.38 — reliably losing after costs |
| **EUR/USD** | 1,473,247 one-minute bars, 1,240 days, Jan 2023 – Dec 2026, 1 missing day; slip 0.00001 (0.1 pip)/side | **0 pass.** Best: H1 RSI(2)+EMA200 t=+1.04 (positive in all three periods, but only +0.005% a trade — far too small to be sure it is real); VWAP reversion k=2 t=+0.73. Worst: London failed-break fade t=−4.47, NY failed-break fade t=−2.44 | **0 pass.** Best: London raid RR3 t=+1.57 (lost in TRAIN). Silver Bullet t=−4.02, FVG+bias t=−4.06, Turtle Soup t=−2.63 — losing after costs |
| **Silver (XAG/USD)** | 1,392,511 one-minute bars, 1,024 days, Jan 2023 – Dec 2026, 7 missing days; real bid/ask spread + slippage | **0 pass.** Best: H1 Donchian 55 trend breakout t=+0.85 (positive in all three periods, but only 201 trades and one big year — not enough to trust); Donchian 20, EMA, Supertrend near zero. Worst: London failed-break fade t=−13.3, NY failed-break fade t=−7.8, NY 08:20 ORB t=−5.1 | **0 pass, all 29 negative.** Silver Bullet t=−12.9, Turtle Soup t=−10.8, FVG+bias t=−8.7. Silver's wider spread makes every short-term setup lose clearly |

What this adds: US500, EUR/USD and silver all match gold — 0 of 236 tests passed across the four markets. The well-known intraday setups are free or slightly negative
before costs, and the costs then make them losers. The ICT "Silver Bullet" lost on the US index too (t=−7),
the clearest negative result in the whole project, and it lost on EUR/USD (t=−4) and silver (t=−13) as well.
Across gold, US500, EUR/USD and silver, the Silver Bullet and FVG+bias rules lost money in every market.
The one faint pattern: slow hourly trend breakouts (Donchian 55) were positive in all three periods on silver, but t<1 —
the same family that failed on 35 daily markets (§11). Not worth trading; noted only so it isn't re-tested from scratch.
(Results files: `results/us500_lab_full_12181620.txt`, `results/us500_ict_full_12181620.txt`, `results/eurusd_lab_full_12181705.txt`, `results/eurusd_ict_full_12181705.txt`, `results/xagusd_lab_full_12181746.txt`, `results/xagusd_ict_full_12181746.txt`.)
