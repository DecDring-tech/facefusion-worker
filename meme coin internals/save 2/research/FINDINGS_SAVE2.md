# Save 2 findings

## 2026-12-15 22:10 UTC — price-only rules: no crack
- Strict finder (decide on closed minutes, buy next minute's open, 1.25% fee + 3% slippage each way, body-top TP,
  gap-aware stops), 8,600–9,560 rules = 31 entry signals × launch-fact filters × 40 exits.
- Heavy-launch coins (3,812, Save 1 data): best rule +5.9% on TRAIN, fails CHECK. Baseline (buy ~1 min after
  graduation, 2x / −15%) +6% only at 1% slippage with optimistic stops; with stops filled at the minute's low:
  +1.7% (1% slip), −0.6% (2%), −2.7% (3%). Too fragile.
- Random graduates (1,268 usable): nothing passes CHECK; buying right after graduation loses ~4–5%/trade.
- Conclusion: trading on post-graduation price action alone has no reachable edge. Next: smart wallets (early-buyer
  track records), then pre-graduation curve runs, then rug prediction.

## 2026-12-16 01:40 UTC — first candidate (NOT proven): late breakout on quiet-launch coins
- Rule: coin had < 200 trades on pump.fun before graduating; at least 2 hours after graduation it makes a NEW HIGH on
  a 1-minute candle with volume >= 4x the average of the previous 30 traded minutes; buy at the next minute's open;
  sell at 2x, or -15%, or after 16 h.
- Strict test (3% slippage each way, stops filled at the minute's LOW when hit in the entry minute):
  TRAIN 46 trades +9.9% · CHECK 33 +4.5% · FINAL 51 +12.8%. At 5% slippage: +6.5% / +0.8% / +9.1%.
- Weak points: small samples; without the 3 best trades CHECK turns negative (-3.0%); depends on a few big winners.
- Also fixed: a rule must now make money on TRAIN to count as passing (the wallet "passes" lost money on TRAIN).
- Next: forward test — only coins graduating after 2026-12-16 01:27 UTC (unix 1797384468) count, priced 17 h later.

## 2026-12-16 03:30 UTC — lead: smart-wallet rule passes three gates (NOT proven)
- Rule: a graduating coin whose first ~12 pump.fun buyers (creator excluded) include a wallet with >= 3 earlier coins
  and >= 40% of them reaching 3x after graduation (record built only from coins graduated > 17 h earlier); buy at the
  open of minute 1 after graduation; sell at 3x, -30%, or after 16 h.
- 1,140 coins (Nov 7 - Dec 15), 132 signals. 3% slippage, stops at the minute's low: TRAIN 53 +24.9% · CHECK 53
  +18.9% · FINAL 26 +14.3%. 5% slippage: +18.2% / +16.4% / +11.8%. 8%: +10.4% / +0.8% / +0.2%.
  Coins without a smart early buyer: -11.5%/trade.
- Weak points: FINAL is 26 trades and turns negative without its best 3; 68 distinct wallets, the top one in 31 of
  132 signals; ~60% of their buys are in the launch block (insider groups that relaunch).
- Live practice started 2026-12-16 03:30 UTC: live_wallet_paper.py (0.1 SOL, Jupiter quotes, buy ~60 s after graduation).

## 2026-12-16 09:30 UTC — rug spotting: fails once stop-losses are realistic
- rugcheck.py: 66 filters (launch facts, first-12-trades facts, graduation-minute facts) × 18 exits; 8,300+ coins.
  16 filters "passed" all three gates with big samples, e.g. "nobody sold in the first 12 trades", 3x / -15%:
  +4.5% / +9.8% / +8.0% (399 / 319 / 321 trades) — BUT only if every stop sells exactly at -15%.
- Same filters with stops filled at the minute's low: about -17% to -24% per trade; profitable on 1 of 16 days.
  Live evidence (Save 1 practice trader): stops set at -50% actually filled at -53% .. -98% (median about -79%),
  because these coins crash within seconds. So the realistic answer is between the two and almost surely negative.
- Conclusion: skipping "risky-looking" coins does not create a usable edge; the apparent profit is a stop-loss
  fill artifact. Smart-wallet rules also faded with more data (0 passing at 3,300 coins) and live (1 win of 5).
- Run-up-to-graduation test: launch recorder (save 2/research/recorder.py, output data/launches/) started
  2026-12-16 ~09:05 UTC; needs about a day of launches before it can be tested.

## 2026-12-16 11:45 UTC — launch recorder data: filter needed
- ~44% of new pump.fun launches are now NOT standard SOL curves (other quote tokens / "mayhem mode"); PumpPortal
  still reports vSolInBondingCurve=30 for them, so the recorder decoded their reserves as if SOL (nonsense values).
- Fix in analysis: keep only coins whose samples satisfy the SOL constant-product invariant
  v_sol × v_tok = 30e9 × 1.073e15 (±2%). After filtering: 329 standard coins in the first ~2.5 h, 0 graduated,
  2 reached 90%+ of the curve.
- Pace: ~140 standard launches/hour → ~1% graduate → a meaningful run-up test (~150 graduations) needs several
  days of recording. Dune (all historical pump.fun trades) would make it a same-day test.

### 2026-12-16 13:30 UTC — recorder bug: graduations were never marked (fixed)
When a coin graduates, pump.fun zeroes the curve's reserves (verified on-chain: reserves 0, complete flag 1).
The recorder's decoder threw away zero-reserve readings, so `graduated_at` stayed empty for every coin
(0 of 626 standard coins marked graduated). Fixed in `recorder.py` (takes effect from the next restart).
For data recorded before the fix: a standard coin that `ended == "time"` but whose samples stop well before
45 min (6 of 626, about 1% — the expected graduation rate) graduated; confirm with getAccountInfo on its
bondingCurveKey (complete flag = byte 48) before using it in the run-up test.

### 2026-12-17 00:40 UTC — run-up-to-graduation test, first look (3,070 standard coins, 72 graduated)
`runup_test.py`: buy once the curve is P% full within T seconds (P 20-90%, T 60 s-45 min), exit at
graduation / take-profit / stop, strict fills (next sample + 1.25% fee + 3% slippage each way).
240 rules. **0 pass all three gates**, even with the optimistic exit (sell at the full curve price at
graduation). Best rules lose -3% to -10% a trade in at least one gate; with a realistic exit (price 20%
below the curve price after migration) everything loses -4% to -18%. Winners are too rare: most coins
that reach 50-80% stall and bleed back, and the few that graduate don't pay enough to cover them.
Will re-run at 4,000 and 12,000 coins, but this looks like another dead end.

### 2026-12-17 07:30 UTC — run-up test at 4,072 standard coins (91 graduated): still 0 of 240 pass
Same in both runs (optimistic and 20%-haircut graduation exit). Best rule (buy at 20% full within 60 s,
take profit 1.5x / stop 0.7x) loses -6% to -15% a trade depending on the period. Smart-wallet live
practice: 38 closed, 6 won, -0.97 SOL at 0.1 SOL per coin.

### 2026-12-17 08:45 UTC — "just catch green candles" (Dec's idea), all graduates' minute candles
`green_candles_test.py`: after N green minutes in a row (each up >= 0/5/10/20%), buy at the next minute's
open, sell at the next open after the first red minute (or a max hold of 1/3/10/60 min), trading the first
1/6/24 h after graduation. 23,378 coins, 192 versions, strict fills + 1.25% fee + 3% slippage each way.
**0 pass all three gates.** Quick in-and-out (hold 1-3 min) loses in every period. The "best" versions
(3-4 big green candles in a row) win only ~22-26% of trades and lose money in the CHECK period; their
big FINAL-period averages come from a handful of freak coins, which is luck, not a pattern. Real slippage
when chasing a coin that just went up 20%+ a minute three times is far worse than 3%, so live it would be
worse still.

## 2026-12-18 — SAVE 2 CLOSED (Dec switched to gold)
Final state: run-up-to-graduation 9,469 standard launches / 192 graduated, 0 of 240 rules pass;
green-candle 0 of 192; smart-wallet live practice 69 closed, 12 won, -1.41 SOL at 0.1 SOL a coin.
Conclusion: buying meme coins from the outside with public information loses after real costs. The money
goes to coin creators/insiders, platforms and bots (fees), paid promoters and the fastest bots.
Hourly routine disabled (not deleted); recorder and live practice stopped. All data kept here.
