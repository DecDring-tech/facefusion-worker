# Lead 2 — all-in test (every graduate checked, no sampling)

_Updated 2026-12-15 18:34 UTC_

- Graduates scanned: **26694** · qualifying (≥ 21.9 SOL in launch block, not scripted): **3469** · with price paths: **2055**
- Rule: buy at graduation (never below first real trade), TP 3×, stop −50%, exit after 16h. Costs: 1.25% fee + slippage per side.

| Test | Trades | Avg return/trade | Without top 3 trades | Win rate | First half / second half |
|---|---|---|---|---|---|
| **Main rule (3% slippage)** | 2055 | +33.0% | +32.8% | 36% | +51.8% / +14.3% |
| Slippage 5% | 2055 | +28.7% | +28.4% | 35% | +47.0% / +10.3% |
| Slippage 10% | 2055 | +18.1% | +17.8% | 33% | +34.9% / +1.2% |
| Threshold 15 SOL | 3916 | +13.5% | +13.4% | 28% | +22.2% / +4.8% |
| Threshold 18 SOL | 3653 | +16.1% | +15.9% | 29% | +25.6% / +6.6% |
| Threshold 25 SOL | 1441 | +43.6% | +43.3% | 40% | +60.7% / +26.6% |
| Threshold 30 SOL | 1227 | +55.5% | +55.1% | 45% | +72.3% / +38.7% |
| TP 2× stop −50% | 2055 | +13.5% | +13.4% | 46% | +22.7% / +4.3% |
| TP 4× stop −50% | 2055 | +36.3% | +36.0% | 27% | +54.8% / +17.9% |
| TP 3× stop −30% | 2055 | +28.5% | +28.3% | 28% | +40.0% / +17.0% |
| TP 3× stop −60% | 2055 | +29.2% | +29.0% | 37% | +48.2% / +10.2% |
| TP 3× 6h limit | 2055 | +33.3% | +33.0% | 36% | +52.1% / +14.5% |

## Day by day (main rule)

| Day (graduation, UTC) | Trades | Avg return/trade |
|---|---|---|
| 2026-11-10 | 110 | +85.0% |
| 2026-11-11 | 127 | +43.9% |
| 2026-11-12 | 131 | +50.8% |
| 2026-11-13 | 57 | +57.1% |
| 2026-11-14 | 52 | +19.4% |
| 2026-11-15 | 30 | +19.7% |
| 2026-11-16 | 44 | +26.8% |
| 2026-11-17 | 49 | +50.5% |
| 2026-11-18 | 40 | +19.7% |
| 2026-11-19 | 57 | +48.7% |
| 2026-11-20 | 37 | +83.8% |
| 2026-11-21 | 29 | +96.5% |
| 2026-11-22 | 26 | +40.0% |
| 2026-11-23 | 44 | +67.6% |
| 2026-11-24 | 35 | +64.8% |
| 2026-11-25 | 61 | +43.7% |
| 2026-11-26 | 37 | +83.8% |
| 2026-11-27 | 47 | +23.4% |
| 2026-11-28 | 43 | +1.7% |
| 2026-11-29 | 37 | +32.0% |
| 2026-11-30 | 38 | +4.6% |
| 2026-12-01 | 34 | -19.4% |
| 2026-12-02 | 74 | +12.6% |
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
| 2026-12-15 | 6 | -12.2% |

## Forward test — new coins only (graduated after 2026-12-14 05:30 UTC)

- Trades: **52** (need 40) · average return per trade: **+27.5%** · win rate: 35%
- New coins checked so far: 910; fit the pattern: 85 (each is priced once it is 17h old)

## FORWARD VERDICT: PASSED — 52 new coins, +27.5% per trade

- Worst case: counting the 95 coins that fit but could not be priced as full stop-losses, the main rule averages **+29.3%** per trade over 2150 trades.

## Older-coins test — coins never used to choose the rule (graduated before 2026-12-06 13:40 UTC)

- Trades: **1550** · average per trade: **+38.6%** · without best 3: +38.3% · win rate: 38%
- Days: 11-10 +85% (110), 11-11 +44% (127), 11-12 +51% (131), 11-13 +57% (57), 11-14 +19% (52), 11-15 +20% (30), 11-16 +27% (44), 11-17 +51% (49), 11-18 +20% (40), 11-19 +49% (57), 11-20 +84% (37), 11-21 +97% (29), 11-22 +40% (26), 11-23 +68% (44), 11-24 +65% (35), 11-25 +44% (61), 11-26 +84% (37), 11-27 +23% (47), 11-28 +2% (43), 11-29 +32% (37), 11-30 +5% (38), 12-01 -19% (34), 12-02 +13% (74), 12-03 +6% (116), 12-04 +34% (105), 12-05 -10% (58), 12-06 +53% (32)

## OLDER-COINS VERDICT: PASSED — 1550 unseen coins, +38.6% per trade

## VERDICT: NOT PROVEN — 505 trades, +15.9%/trade (needs ≥150 trades, > +10%/trade, > +5% without top 3, no losing day with ≥10 trades)
