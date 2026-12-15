# Lead 2 — all-in test (every graduate checked, no sampling)

_Updated 2026-12-15 15:40 UTC_

- Graduates scanned: **22609** · qualifying (≥ 21.9 SOL in launch block, not scripted): **2473** · with price paths: **1447**
- Rule: buy at graduation (never below first real trade), TP 3×, stop −50%, exit after 16h. Costs: 1.25% fee + slippage per side.

| Test | Trades | Avg return/trade | Without top 3 trades | Win rate | First half / second half |
|---|---|---|---|---|---|
| **Main rule (3% slippage)** | 1447 | +26.7% | +26.3% | 33% | +36.2% / +17.2% |
| Slippage 5% | 1447 | +22.4% | +22.1% | 32% | +31.4% / +13.4% |
| Slippage 10% | 1447 | +12.4% | +12.1% | 31% | +20.1% / +4.6% |
| Threshold 15 SOL | 2986 | +9.4% | +9.2% | 26% | +10.3% / +8.5% |
| Threshold 18 SOL | 2761 | +11.7% | +11.6% | 27% | +12.3% / +11.2% |
| Threshold 25 SOL | 940 | +34.7% | +34.2% | 37% | +52.2% / +17.1% |
| Threshold 30 SOL | 770 | +48.9% | +48.3% | 42% | +72.3% / +25.4% |
| TP 2× stop −50% | 1447 | +10.0% | +9.8% | 43% | +16.6% / +3.4% |
| TP 4× stop −50% | 1447 | +29.7% | +29.1% | 25% | +37.8% / +21.5% |
| TP 3× stop −30% | 1447 | +20.1% | +19.8% | 24% | +19.5% / +20.7% |
| TP 3× stop −60% | 1447 | +22.9% | +22.6% | 34% | +32.1% / +13.7% |
| TP 3× 6h limit | 1447 | +27.0% | +26.7% | 33% | +36.6% / +17.4% |

## Day by day (main rule)

| Day (graduation, UTC) | Trades | Avg return/trade |
|---|---|---|
| 2026-11-15 | 24 | +27.7% |
| 2026-11-16 | 38 | +33.8% |
| 2026-11-17 | 39 | +58.4% |
| 2026-11-18 | 35 | +23.2% |
| 2026-11-19 | 44 | +45.9% |
| 2026-11-20 | 33 | +93.0% |
| 2026-11-21 | 28 | +101.8% |
| 2026-11-22 | 22 | +35.0% |
| 2026-11-23 | 30 | +59.6% |
| 2026-11-24 | 29 | +56.0% |
| 2026-11-25 | 51 | +43.7% |
| 2026-11-26 | 27 | +107.5% |
| 2026-11-27 | 41 | +17.0% |
| 2026-11-28 | 39 | +1.0% |
| 2026-11-29 | 34 | +39.5% |
| 2026-11-30 | 30 | +11.8% |
| 2026-12-01 | 30 | -15.0% |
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
| 2026-12-14 | 57 | +28.9% |

## Forward test — new coins only (graduated after 2026-12-14 05:30 UTC)

- Trades: **39** (need 40) · average return per trade: **+35.6%** · win rate: 38%
- New coins checked so far: 840; fit the pattern: 77 (each is priced once it is 17h old)

- Worst case: counting the 65 coins that fit but could not be priced as full stop-losses, the main rule averages **+23.3%** per trade over 1512 trades.

## Older-coins test — coins never used to choose the rule (graduated before 2026-12-06 13:40 UTC)

- Trades: **955** · average per trade: **+32.1%** · without best 3: +31.6% · win rate: 35%
- Days: 11-15 +28% (24), 11-16 +34% (38), 11-17 +58% (39), 11-18 +23% (35), 11-19 +46% (44), 11-20 +93% (33), 11-21 +102% (28), 11-22 +35% (22), 11-23 +60% (30), 11-24 +56% (29), 11-25 +44% (51), 11-26 +108% (27), 11-27 +17% (41), 11-28 +1% (39), 11-29 +39% (34), 11-30 +12% (30), 12-01 -15% (30), 12-02 +13% (70), 12-03 +6% (116), 12-04 +34% (105), 12-05 -10% (58), 12-06 +53% (32)

## OLDER-COINS VERDICT: PASSED — 955 unseen coins, +32.1% per trade

## VERDICT: NOT PROVEN — 492 trades, +16.2%/trade (needs ≥150 trades, > +10%/trade, > +5% without top 3, no losing day with ≥10 trades)
