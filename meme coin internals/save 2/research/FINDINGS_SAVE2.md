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
