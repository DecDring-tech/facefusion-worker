# Lead 2 — all-in test (every graduate checked, no sampling)

_Updated 2026-12-15 19:34 UTC_

- Graduates scanned: **27988** · qualifying (≥ 21.9 SOL in launch block, not scripted): **3874** · with price paths: **2417**
- Rule: buy at graduation (never below first real trade), TP 3×, stop −50%, exit after 16h. Costs: 1.25% fee + slippage per side.

| Test | Trades | Avg return/trade | Without top 3 trades | Win rate | First half / second half |
|---|---|---|---|---|---|
| **Main rule (3% slippage)** | 2417 | +35.4% | +35.2% | 37% | +52.2% / +18.6% |
| Slippage 5% | 2417 | +31.0% | +30.8% | 36% | +47.6% / +14.4% |
| Slippage 10% | 2417 | +20.4% | +20.2% | 34% | +36.0% / +4.8% |
| Threshold 15 SOL | 4431 | +15.6% | +15.5% | 29% | +26.7% / +4.4% |
| Threshold 18 SOL | 4150 | +18.2% | +18.1% | 30% | +29.9% / +6.6% |
| Threshold 25 SOL | 1774 | +46.0% | +45.7% | 41% | +56.9% / +35.1% |
| Threshold 30 SOL | 1541 | +56.4% | +56.2% | 46% | +65.6% / +47.2% |
| TP 2× stop −50% | 2417 | +14.9% | +14.8% | 47% | +23.3% / +6.5% |
| TP 4× stop −50% | 2417 | +38.1% | +37.8% | 27% | +54.7% / +21.5% |
| TP 3× stop −30% | 2417 | +32.1% | +31.9% | 30% | +46.5% / +17.7% |
| TP 3× stop −60% | 2417 | +31.5% | +31.3% | 38% | +48.6% / +14.5% |
| TP 3× 6h limit | 2417 | +35.6% | +35.4% | 37% | +52.4% / +18.8% |

## Day by day (main rule)

| Day (graduation, UTC) | Trades | Avg return/trade |
|---|---|---|
| 2026-11-08 | 78 | +54.8% |
| 2026-11-09 | 148 | +60.4% |
| 2026-11-10 | 126 | +82.8% |
| 2026-11-11 | 138 | +46.6% |
| 2026-11-12 | 144 | +48.2% |
| 2026-11-13 | 69 | +41.6% |
| 2026-11-14 | 55 | +15.5% |
| 2026-11-15 | 34 | +18.3% |
| 2026-11-16 | 49 | +28.5% |
| 2026-11-17 | 53 | +51.8% |
| 2026-11-18 | 46 | +20.8% |
| 2026-11-19 | 59 | +49.4% |
| 2026-11-20 | 39 | +83.0% |
| 2026-11-21 | 32 | +97.6% |
| 2026-11-22 | 31 | +40.6% |
| 2026-11-23 | 50 | +58.0% |
| 2026-11-24 | 36 | +61.6% |
| 2026-11-25 | 69 | +46.5% |
| 2026-11-26 | 42 | +79.0% |
| 2026-11-27 | 50 | +28.5% |
| 2026-11-28 | 46 | -1.8% |
| 2026-11-29 | 42 | +27.7% |
| 2026-11-30 | 43 | +9.2% |
| 2026-12-01 | 38 | -10.2% |
| 2026-12-02 | 79 | +8.5% |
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
| 2026-12-14 | 64 | +27.5% |
| 2026-12-15 | 11 | +13.2% |

## Forward test — new coins only (graduated after 2026-12-14 05:30 UTC)

- Trades: **57** (need 40) · average return per trade: **+28.9%** · win rate: 35%
- New coins checked so far: 910; fit the pattern: 85 (each is priced once it is 17h old)

## FORWARD VERDICT: PASSED — 57 new coins, +28.9% per trade

- Worst case: counting the 108 coins that fit but could not be priced as full stop-losses, the main rule averages **+31.6%** per trade over 2525 trades.

## Older-coins test — coins never used to choose the rule (graduated before 2026-12-06 13:40 UTC)

- Trades: **1907** · average per trade: **+40.5%** · without best 3: +40.3% · win rate: 39%
- Days: 11-08 +55% (78), 11-09 +60% (148), 11-10 +83% (126), 11-11 +47% (138), 11-12 +48% (144), 11-13 +42% (69), 11-14 +15% (55), 11-15 +18% (34), 11-16 +29% (49), 11-17 +52% (53), 11-18 +21% (46), 11-19 +49% (59), 11-20 +83% (39), 11-21 +98% (32), 11-22 +41% (31), 11-23 +58% (50), 11-24 +62% (36), 11-25 +46% (69), 11-26 +79% (42), 11-27 +28% (50), 11-28 -2% (46), 11-29 +28% (42), 11-30 +9% (43), 12-01 -10% (38), 12-02 +9% (79), 12-03 +6% (116), 12-04 +34% (105), 12-05 -10% (58), 12-06 +53% (32)

## OLDER-COINS VERDICT: PASSED — 1907 unseen coins, +40.5% per trade

## VERDICT: NOT PROVEN — 510 trades, +16.2%/trade (needs ≥150 trades, > +10%/trade, > +5% without top 3, no losing day with ≥10 trades)
