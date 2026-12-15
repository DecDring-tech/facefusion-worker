# Research findings log

## 2026-12-11 — first boomer scan (free data)

Sources: GeckoTerminal PumpSwap top pools (2 sorts × 10 pages), DexScreener liquidity/volume, live recorder.
SOL ≈ $57.4.

| Measure | Value |
|---|---|
| Launches seen by recorder | ~135 in ~26 min ≈ **~7,500/day** |
| pump.fun graduations (SOL-quoted, "pump" mint) in last 3 days | ~81 (≈ 60/day on the latest day) |
| Graduation market cap at this SOL price | ≈ **$23k** (curve completes ≈ 410 SOL mcap) |
| Genuine $1M+ boomers among recent graduates | ~1–2 in 3 days (rough) |
| Fake-cap tokens among top pools | ≥5 flagged by mcap/liquidity > 150; more likely (see below) |

**Fake market caps are common.** Several new tokens showed $22M–$998M "market cap" with only $0.3–2M liquidity,
~20k near-identical 24h transaction counts and modest volume — creator-held supply + bot volume. Genuine runners
look different (e.g. BITPE: $1.4M mcap, $80k liquidity, $2.9M volume, 294k txns; mcap/liquidity ≈ 17).
Rule of thumb from this sample: genuine runners mcap/liquidity ≈ 10–30; fakes ≈ 75–500.

**Base-rate implication (rough, one day):** boomer ≈ 1 in ~7,500 launches, ≈ 1 in ~60 graduates,
probably ≈ 1 in ~100 coins that touch $12k. $12k → $1M ≈ 83x gross; realistic exit 40–60x → break-even
hit rate ≈ 2%. Buying every $12k coin is likely slightly negative; a filter with ≥2–3× boomer enrichment would
make the "cut duds fast, ride boomers" plan positive. Validating such a filter needs ~50+ genuine boomers
(weeks of free recording, or historical data from Dune/Bitquery).

**Technical notes**
- pump.fun now launches some coins quoted in other tokens (e.g. WBTC, ANT); their create events lack
  `bondingCurveKey`/`vSolInBondingCurve`. Bot and recorder skip them.
- After graduation, the old bonding-curve account keeps receiving creator-fee sweep transactions
  (`SweepCreatorFee`, `TransferCreatorFeesToPump`), so a boomer's launch trades are buried under many later
  signatures; boomer_study.py must page far back (or use a historical data source).
- Public Solana RPC blocks `getTokenLargestAccounts` (per-method 429); holder checks need a Helius key.

## 2026-12-11 (evening) — historical graduate study

- pump.fun graduations: ~1,150/day (from the migration account `39azUY…` ⏳).
- Labelling "boomer = DexScreener market cap ≥ $300k" over 3 days of graduates looked like ~2% boomers, but
  most of them were one **scripted fake-cap template**: creator buys the whole curve for exactly 85 SOL,
  graduates in 1 second, keeps 79.3% of supply, bots trade it to a "$1–7M market cap" on ~$60–160k liquidity
  (UOF, WEC, NBR, SPCX8F, KAI… repeated tickers).
- Genuine new runners in those 3 days: about one (QLAUDIA). Too few to learn any signal from.
- Changes: study and bot now treat "creator bought ≥50 SOL / ≥50% or graduated ≤5s with a ≥50% holder" as a
  scripted fake and never a boomer; DexScreener fake rule tightened to mcap/liquidity > 30 or liquidity < $20k.

## 2026-12-12 — verdict from 4 days of pump.fun graduates

- 2,984 graduates (Dec 8–12) resolved from the migration account; labelled with DexScreener (genuine = cap ≥ $300k,
  liquidity ≥ $20k, mcap/liquidity ≤ 30; scripted launches excluded).
- 18 "boomer" candidates studied: 4 were the scripted 85-SOL/1-second/79.3% template, ~5 were old coins (launched
  months/years ago) migrating recently, ~7 undecodable or non-SOL, ≈1 genuine new runner (graduated in ~35 min,
  peaked ≈ $840k).
- Genuine new boomers ≈ 1 per several hundred graduates. Buying at graduation (≈ $23k) needs ≈ 16% hit rate to break
  even (capturing half of a $300k move); best early-signal rules hit ≈ 3% on older coins and none held up on newer
  unseen coins.
- **Verdict: NO EDGE.** Do not trade the bot with real money. Keep its scripted-launch filter.
- Caveats: labels use current (not peak) market cap; ~78 coins failed to decode — some real boomers are likely missed,
  but not enough to close a ~50× gap.

## 2026-12-14 — price-path backtest (7 days of graduates, 507 coins with minute candles)

- Buying every pump.fun graduate at graduation loses money with every exit rule tested: roughly −7% to −23% per
  trade after 1.25% fees + 3% slippage per side.
- Launch-feature signals that make boomers 3–5× more likely (slow graduation ≥48 min, ≥1,500 curve trades, ≥10
  early buyers) do **not** turn profitable once real exits and costs are simulated — except one lead:
- **Lead (not proven):** early unique buyers ≥ 12, buy at graduation, take profit 5×, stop −30%, exit after 6h:
  +2.3%/trade on older coins (n=84), +17.3%/trade on newer unseen coins (n=47). Older-period result ≈ break-even and
  samples are small; many rules were tried, so it may be luck. Being tested forward as new days of data arrive.
- Rules that looked best on older coins (+30% to +99%/trade) all lost on newer coins (−16% to −37%): driven by a few
  large winners, i.e. overfitting.

## 2026-12-14 05:30 — after fixing the price-path simulator

Bugs found and fixed (each had produced a fake "PROMISING"): one-candle wick spikes on tiny pools counted as
profits; junk copy pools used for dead coins (now the canonical pump.fun PumpSwap pool, derived from the mint);
old coins migrating long after launch treated as fresh graduates; buying below the first real trade; stops filled
at the stop level instead of the gap price.

Realistic results (buy at graduation, minute candles, 1.25% fee + 3% slippage per side):
- **Buying every fresh graduate loses ~50–75% per trade**: most collapse within the first minute after graduation.
- **Lead 2:** ≥ 21.9 SOL bought in the launch block (heavy bundling), TP 3×, stop −50%: **+22.3%/trade on older
  coins (n=51), +18.5% on newer unseen coins (n=35)**, still positive without the single best trade. ~900 combos
  were tried, so it may be chance; it also means buying alongside insiders. Forward-testing from 2026-12-14 05:30 UTC
  (needs ≥ 40 new trades averaging > +10%).

## 2026-12-14 19:40 — lead 2, full historical test (every graduate Dec 6–13, no sampling)

- 5,321 graduates scanned; 459 had ≥ 21.9 SOL bought in the launch block (not scripted); 426 with clean price paths.
- Rule (buy at graduation, never below first trade; sell at 3×; stop −50%; 16h limit; 1.25% fee + 3% slippage/side):
  **+13.1% per trade**, +11.8% without the top 3 trades, 27% of trades win. 95% range roughly +1% to +25% (earlier calc).
- Stress tests: 5% slippage +9.1%; **10% slippage −0.4% (edge gone)**; TP 4× +18.3%; stop −30% +14.1%; 6h limit +13.5%.
- Dose–response: launch-block buying ≥15 SOL −0.6%, ≥18 +2.0%, ≥21.9 +13.1%, ≥25 +10.2%, **≥30 SOL +20.1% (n=196,
  +19.5% / +20.7% halves)**.
- Day by day: 6 of 8 days positive (Dec 6 −12% on 12 trades, Dec 11 −5% on 51 trades).
- Status: strongest result of the whole project but **not proven**. Main risks: data-mined (~900 combos tried), thin
  margin vs real slippage when buying in the first seconds after graduation, short 8-day period. Deciding test: new
  coins graduating after 2026-12-14 05:30 UTC (need ≥ 40 trades averaging > +10%).

## 2026-12-15 10:05 UTC — lead 2 passes the older-coins test (fast backfill)

- New `backfill.py`: many threads, one rate limit per RPC method; ~55 coins/min (vs ~15 before). Coins graduated
  before 2026-12-06 13:40 UTC were never used to choose the rule, so they are an honest out-of-sample test with
  full price history available immediately (prices fetched in SOL so the SOL/$ rate can't distort entries).
- Older unseen coins: **211 trades, +21.7%/trade, +19.3% without best 3, 31% win rate** (95% CI on first 124:
  +1% to +39%). Days: Dec 3 −7% (16), Dec 4 +34% (105), Dec 5 −10% (58), Dec 6 +53% (32).
  Positive at thresholds 15/18/25/30 SOL; +10.5% at 10% slippage (first 124).
- New coins (forward): 21 trades, +19.5%/trade so far (need 40).
- Rule-picking period (Dec 6–13): ~475 trades, +14.6%.
- Caveats: losing days happen (−10% days); every trade is binary (≈ +187% or ≈ −52%); edge shrinks fast with
  worse fills (all-period +4.3% at 10% slippage). Bet size is limited by small pools.

## 2026-12-15 12:45 UTC — real-cost check on all 1,043 priced trades

Live practice trades showed: entries ~16% BELOW graduation price (coins dip right after graduating); stop-loss
exits fill at about -55..-60% instead of -52%; tips ~0.004 SOL per round trip. Applied to every priced trade:
- as tested: +17.7%/trade · real costs (stops -57%, tips): **+13.5%** (studied +10.3%, older unseen +14.4%,
  new +39.2%; bootstrap P(<=0) ~0%) · stops -62%: +10.0% · stops -62% AND 3x exits only 2.6x: +2.2%.
- Days (real costs): 15 of 19 profitable; avg ~+7.4 bets/day; worst -8.4 bets, best +31.8 bets.
- Remaining unknown: what the 3x take-profit sells really fill at. Live trades must hit 3x a few times to measure.

## 2026-12-15 13:00 UTC — take-profit fills checked (the last open question)

"Slow bot" test on all 334 trades that hit 3x: sell one full minute AFTER the price first reached 3x, at that
minute's close (capped at 3x), minus pool price impact for a 0.5 SOL bag (pool ~85·√k SOL at k×), minus costs.
Median fill 3.0x, worst 10% 2.78x, worst single 0.04x (rugged within the minute).
Everything combined (slow 3x sells + pool impact + live-measured stop fills of -57% + 0.004 SOL tips):
**+11.1% per trade over 1,120 trades.**

## 2026-12-15 20:10 UTC — MAJOR CORRECTION: the lead-2 edge was a testing artifact

Prompted by live trade 8MXutE (-94%, launch block exactly 85 SOL, bought 11 s after graduation at +148% vs
graduation price). Split all 2,535 priced qualifying trades:
- "85 SOL" coins (whole curve bought in the launch block, graduate in the SAME second, creator buys 0):
  1,127 trades, as tested +91.5%/trade, 60% win. Their price moves a median 2.65x within the first MINUTE.
  The simulator bought at that minute's open (or graduation price) — impossible in reality (we buy 10-25 s in,
  after the jump). Buying at the first minute's close instead: **-17.4%/trade, 15% win**.
- All other qualifying coins: 1,408 trades, **-7.3%/trade as tested** (first-minute move ~1.02x, so entry timing
  barely matters): Nov -17%, Dec 1-6 -2%, Dec 6-14 +1%, new coins (47) +10%.
- Everything combined with the realistic entry: **-15.5%/trade over 2,535 trades.**
Conclusion: lead 2 has NO proven edge. The earlier "+11-30%/trade" figures were inflated by the 85-SOL artifact.
The live practice trader's +45% over 14 trades (5 wins, none of them 85-SOL coins) is a small sample and may be luck.
Next: exclude instant-graduation coins; keep measuring the remaining coins live; do not use real money.
