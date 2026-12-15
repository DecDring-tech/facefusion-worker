# Lead 2 — all-in test (every graduate checked, no sampling)

_Updated 2026-12-15 11:36 UTC_

- Graduates scanned: **10832** · qualifying (≥ 21.9 SOL in launch block, not scripted): **1111** · with price paths: **901**
- Rule: buy at graduation (never below first real trade), TP 3×, stop −50%, exit after 16h. Costs: 1.25% fee + slippage per side.

| Test | Trades | Avg return/trade | Without top 3 trades | Win rate | First half / second half |
|---|---|---|---|---|---|
| **Main rule (3% slippage)** | 901 | +15.0% | +14.4% | 28% | +9.6% / +20.3% |
| Slippage 5% | 901 | +11.2% | +10.7% | 28% | +5.7% / +16.8% |
| Slippage 10% | 901 | +2.4% | +1.8% | 26% | -2.8% / +7.6% |
| Threshold 15 SOL | 1593 | +7.5% | +7.2% | 25% | +10.4% / +4.6% |
| Threshold 18 SOL | 1439 | +10.1% | +9.7% | 26% | +13.1% / +7.0% |
| Threshold 25 SOL | 518 | +16.0% | +15.0% | 29% | +18.0% / +14.0% |
| Threshold 30 SOL | 414 | +25.6% | +24.4% | 33% | +28.6% / +22.5% |
| TP 2× stop −50% | 901 | +2.8% | +2.6% | 39% | +3.8% / +1.9% |
| TP 4× stop −50% | 901 | +18.6% | +17.7% | 22% | +12.0% / +25.2% |
| TP 3× stop −30% | 901 | +19.3% | +18.7% | 24% | +18.5% / +20.1% |
| TP 3× stop −60% | 901 | +11.1% | +10.5% | 30% | +5.8% / +16.3% |
| TP 3× 6h limit | 901 | +15.2% | +14.6% | 29% | +9.9% / +20.5% |

## Day by day (main rule)

| Day (graduation, UTC) | Trades | Avg return/trade |
|---|---|---|
| 2026-11-30 | 10 | -28.2% |
| 2026-12-01 | 27 | -29.2% |
| 2026-12-02 | 67 | +12.2% |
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
| 2026-12-14 | 51 | +38.4% |

## Forward test — new coins only (graduated after 2026-12-14 05:30 UTC)

- Trades: **33** (need 40) · average return per trade: **+51.5%** · win rate: 45%
- New coins checked so far: 756; fit the pattern: 74 (each is priced once it is 17h old)

- Worst case: counting the 28 coins that fit but could not be priced as full stop-losses, the main rule averages **+13.0%** per trade over 929 trades.

## Older-coins test — coins never used to choose the rule (graduated before 2026-12-06 13:40 UTC)

- Trades: **415** · average per trade: **+12.5%** · without best 3: +11.3% · win rate: 27%
- Days: 11-30 -28% (10), 12-01 -29% (27), 12-02 +12% (67), 12-03 +6% (116), 12-04 +34% (105), 12-05 -10% (58), 12-06 +53% (32)

## OLDER-COINS VERDICT: PASSED — 415 unseen coins, +12.5% per trade

## VERDICT: NOT PROVEN — 486 trades, +17.1%/trade (needs ≥150 trades, > +10%/trade, > +5% without top 3, no losing day with ≥10 trades)
