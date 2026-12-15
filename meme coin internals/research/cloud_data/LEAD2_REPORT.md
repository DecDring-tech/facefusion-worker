# Lead 2 — all-in test (every graduate checked, no sampling)

_Updated 2026-12-15 14:41 UTC_

- Graduates scanned: **20302** · qualifying (≥ 21.9 SOL in launch block, not scripted): **2216** · with price paths: **1325**
- Rule: buy at graduation (never below first real trade), TP 3×, stop −50%, exit after 16h. Costs: 1.25% fee + slippage per side.

| Test | Trades | Avg return/trade | Without top 3 trades | Win rate | First half / second half |
|---|---|---|---|---|---|
| **Main rule (3% slippage)** | 1325 | +25.1% | +24.8% | 33% | +31.4% / +18.9% |
| Slippage 5% | 1325 | +20.7% | +20.4% | 32% | +26.5% / +14.9% |
| Slippage 10% | 1325 | +10.8% | +10.4% | 30% | +15.4% / +6.1% |
| Threshold 15 SOL | 2706 | +9.2% | +9.0% | 26% | +11.7% / +6.7% |
| Threshold 18 SOL | 2498 | +11.4% | +11.2% | 27% | +12.2% / +10.6% |
| Threshold 25 SOL | 839 | +32.0% | +31.5% | 36% | +47.5% / +16.6% |
| Threshold 30 SOL | 693 | +44.6% | +44.0% | 41% | +60.2% / +29.1% |
| TP 2× stop −50% | 1325 | +9.3% | +9.1% | 43% | +14.4% / +4.2% |
| TP 4× stop −50% | 1325 | +29.1% | +28.6% | 25% | +35.6% / +22.8% |
| TP 3× stop −30% | 1325 | +19.1% | +18.7% | 24% | +16.5% / +21.6% |
| TP 3× stop −60% | 1325 | +21.3% | +20.9% | 34% | +27.1% / +15.5% |
| TP 3× 6h limit | 1325 | +25.5% | +25.1% | 33% | +31.8% / +19.1% |

## Day by day (main rule)

| Day (graduation, UTC) | Trades | Avg return/trade |
|---|---|---|
| 2026-11-17 | 7 | +16.3% |
| 2026-11-18 | 30 | +19.7% |
| 2026-11-19 | 42 | +44.0% |
| 2026-11-20 | 31 | +86.9% |
| 2026-11-21 | 25 | +110.7% |
| 2026-11-22 | 22 | +35.0% |
| 2026-11-23 | 28 | +59.1% |
| 2026-11-24 | 28 | +59.9% |
| 2026-11-25 | 48 | +44.7% |
| 2026-11-26 | 26 | +113.7% |
| 2026-11-27 | 38 | +16.1% |
| 2026-11-28 | 37 | +3.9% |
| 2026-11-29 | 33 | +42.2% |
| 2026-11-30 | 28 | +7.8% |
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
| 2026-12-14 | 57 | +28.9% |

## Forward test — new coins only (graduated after 2026-12-14 05:30 UTC)

- Trades: **39** (need 40) · average return per trade: **+35.6%** · win rate: 38%
- New coins checked so far: 821; fit the pattern: 75 (each is priced once it is 17h old)

- Worst case: counting the 55 coins that fit but could not be priced as full stop-losses, the main rule averages **+22.0%** per trade over 1380 trades.

## Older-coins test — coins never used to choose the rule (graduated before 2026-12-06 13:40 UTC)

- Trades: **833** · average per trade: **+30.4%** · without best 3: +29.8% · win rate: 35%
- Days: 11-17 +16% (7), 11-18 +20% (30), 11-19 +44% (42), 11-20 +87% (31), 11-21 +111% (25), 11-22 +35% (22), 11-23 +59% (28), 11-24 +60% (28), 11-25 +45% (48), 11-26 +114% (26), 11-27 +16% (38), 11-28 +4% (37), 11-29 +42% (33), 11-30 +8% (28), 12-01 -22% (29), 12-02 +13% (70), 12-03 +6% (116), 12-04 +34% (105), 12-05 -10% (58), 12-06 +53% (32)

## OLDER-COINS VERDICT: PASSED — 833 unseen coins, +30.4% per trade

## VERDICT: NOT PROVEN — 492 trades, +16.2%/trade (needs ≥150 trades, > +10%/trade, > +5% without top 3, no losing day with ≥10 trades)
