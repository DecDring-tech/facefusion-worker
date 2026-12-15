# Lead 2 — all-in test (every graduate checked, no sampling)

_Updated 2026-12-15 12:35 UTC_

- Graduates scanned: **13518** · qualifying (≥ 21.9 SOL in launch block, not scripted): **1407** · with price paths: **1014**
- Rule: buy at graduation (never below first real trade), TP 3×, stop −50%, exit after 16h. Costs: 1.25% fee + slippage per side.

| Test | Trades | Avg return/trade | Without top 3 trades | Win rate | First half / second half |
|---|---|---|---|---|---|
| **Main rule (3% slippage)** | 1014 | +15.9% | +15.4% | 29% | +14.3% / +17.5% |
| Slippage 5% | 1014 | +11.6% | +11.1% | 28% | +9.5% / +13.7% |
| Slippage 10% | 1014 | +2.2% | +1.7% | 26% | -0.2% / +4.6% |
| Threshold 15 SOL | 1904 | +5.5% | +5.3% | 24% | +7.0% / +4.1% |
| Threshold 18 SOL | 1736 | +7.8% | +7.5% | 25% | +7.7% / +7.9% |
| Threshold 25 SOL | 583 | +18.1% | +17.2% | 30% | +21.5% / +14.8% |
| Threshold 30 SOL | 472 | +28.0% | +27.0% | 34% | +30.4% / +25.6% |
| TP 2× stop −50% | 1014 | +4.1% | +3.8% | 39% | +6.2% / +1.9% |
| TP 4× stop −50% | 1014 | +19.1% | +18.3% | 22% | +15.6% / +22.6% |
| TP 3× stop −30% | 1014 | +18.1% | +17.6% | 24% | +18.1% / +18.1% |
| TP 3× stop −60% | 1014 | +11.7% | +11.2% | 30% | +9.4% / +14.0% |
| TP 3× 6h limit | 1014 | +16.1% | +15.6% | 29% | +14.3% / +17.9% |

## Day by day (main rule)

| Day (graduation, UTC) | Trades | Avg return/trade |
|---|---|---|
| 2026-11-27 | 28 | +23.4% |
| 2026-11-28 | 29 | +2.9% |
| 2026-11-29 | 31 | +40.6% |
| 2026-11-30 | 27 | +10.0% |
| 2026-12-01 | 29 | -22.0% |
| 2026-12-02 | 70 | +12.9% |
| 2026-12-03 | 116 | +6.4% |
| 2026-12-04 | 105 | +34.2% |
| 2026-12-05 | 58 | -9.8% |
| 2026-12-06 | 44 | +35.0% |
| 2026-12-07 | 68 | +7.8% |
| 2026-12-08 | 72 | +12.8% |
| 2026-12-09 | 51 | +12.8% |
| 2026-12-10 | 45 | +41.8% |
| 2026-12-11 | 51 | -5.2% |
| 2026-12-12 | 71 | +16.3% |
| 2026-12-13 | 65 | +24.8% |
| 2026-12-14 | 54 | +33.4% |

## Forward test — new coins only (graduated after 2026-12-14 05:30 UTC)

- Trades: **36** (need 40) · average return per trade: **+42.9%** · win rate: 42%
- New coins checked so far: 781; fit the pattern: 74 (each is priced once it is 17h old)

- Worst case: counting the 31 coins that fit but could not be priced as full stop-losses, the main rule averages **+13.9%** per trade over 1045 trades.

## Older-coins test — coins never used to choose the rule (graduated before 2026-12-06 13:40 UTC)

- Trades: **525** · average per trade: **+15.2%** · without best 3: +14.2% · win rate: 28%
- Days: 11-27 +23% (28), 11-28 +3% (29), 11-29 +41% (31), 11-30 +10% (27), 12-01 -22% (29), 12-02 +13% (70), 12-03 +6% (116), 12-04 +34% (105), 12-05 -10% (58), 12-06 +53% (32)

## OLDER-COINS VERDICT: PASSED — 525 unseen coins, +15.2% per trade

## VERDICT: NOT PROVEN — 489 trades, +16.6%/trade (needs ≥150 trades, > +10%/trade, > +5% without top 3, no losing day with ≥10 trades)
