# Lead 2 — all-in test (every graduate checked, no sampling)

_Updated 2026-12-15 13:35 UTC_

- Graduates scanned: **16651** · qualifying (≥ 21.9 SOL in launch block, not scripted): **1793** · with price paths: **1138**
- Rule: buy at graduation (never below first real trade), TP 3×, stop −50%, exit after 16h. Costs: 1.25% fee + slippage per side.

| Test | Trades | Avg return/trade | Without top 3 trades | Win rate | First half / second half |
|---|---|---|---|---|---|
| **Main rule (3% slippage)** | 1138 | +20.1% | +19.7% | 30% | +23.1% / +17.2% |
| Slippage 5% | 1138 | +15.7% | +15.3% | 30% | +18.1% / +13.4% |
| Slippage 10% | 1138 | +6.1% | +5.7% | 28% | +7.5% / +4.7% |
| Threshold 15 SOL | 2245 | +6.3% | +6.0% | 25% | +6.9% / +5.6% |
| Threshold 18 SOL | 2056 | +8.7% | +8.4% | 26% | +8.7% / +8.6% |
| Threshold 25 SOL | 680 | +25.3% | +24.6% | 33% | +36.9% / +13.8% |
| Threshold 30 SOL | 562 | +35.6% | +34.8% | 37% | +48.7% / +22.6% |
| TP 2× stop −50% | 1138 | +6.7% | +6.5% | 41% | +10.5% / +2.9% |
| TP 4× stop −50% | 1138 | +23.8% | +23.1% | 23% | +25.9% / +21.6% |
| TP 3× stop −30% | 1138 | +18.4% | +17.9% | 24% | +17.6% / +19.1% |
| TP 3× stop −60% | 1138 | +16.0% | +15.6% | 32% | +18.7% / +13.4% |
| TP 3× 6h limit | 1138 | +20.4% | +20.0% | 31% | +23.4% / +17.5% |

## Day by day (main rule)

| Day (graduation, UTC) | Trades | Avg return/trade |
|---|---|---|
| 2026-11-22 | 1 | +187.4% |
| 2026-11-23 | 21 | +50.5% |
| 2026-11-24 | 25 | +73.3% |
| 2026-11-25 | 42 | +40.6% |
| 2026-11-26 | 22 | +111.2% |
| 2026-11-27 | 35 | +15.1% |
| 2026-11-28 | 32 | -2.3% |
| 2026-11-29 | 32 | +37.7% |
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
| 2026-12-14 | 56 | +30.3% |

## Forward test — new coins only (graduated after 2026-12-14 05:30 UTC)

- Trades: **38** (need 40) · average return per trade: **+37.9%** · win rate: 39%
- New coins checked so far: 800; fit the pattern: 74 (each is priced once it is 17h old)

- Worst case: counting the 36 coins that fit but could not be priced as full stop-losses, the main rule averages **+17.9%** per trade over 1174 trades.

## Older-coins test — coins never used to choose the rule (graduated before 2026-12-06 13:40 UTC)

- Trades: **647** · average per trade: **+23.0%** · without best 3: +22.2% · win rate: 32%
- Days: 11-22 +187% (1), 11-23 +51% (21), 11-24 +73% (25), 11-25 +41% (42), 11-26 +111% (22), 11-27 +15% (35), 11-28 -2% (32), 11-29 +38% (32), 11-30 +10% (27), 12-01 -22% (29), 12-02 +13% (70), 12-03 +6% (116), 12-04 +34% (105), 12-05 -10% (58), 12-06 +53% (32)

## OLDER-COINS VERDICT: PASSED — 647 unseen coins, +23.0% per trade

## VERDICT: NOT PROVEN — 491 trades, +16.4%/trade (needs ≥150 trades, > +10%/trade, > +5% without top 3, no losing day with ≥10 trades)
