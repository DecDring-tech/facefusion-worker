# Lead 2 — all-in test (every graduate checked, no sampling)

_Updated 2026-12-15 16:40 UTC_

- Graduates scanned: **23301** · qualifying (≥ 21.9 SOL in launch block, not scripted): **2558** · with price paths: **1517**
- Rule: buy at graduation (never below first real trade), TP 3×, stop −50%, exit after 16h. Costs: 1.25% fee + slippage per side.

| Test | Trades | Avg return/trade | Without top 3 trades | Win rate | First half / second half |
|---|---|---|---|---|---|
| **Main rule (3% slippage)** | 1517 | +26.1% | +25.8% | 33% | +35.8% / +16.5% |
| Slippage 5% | 1517 | +21.8% | +21.5% | 32% | +30.8% / +12.8% |
| Slippage 10% | 1517 | +11.8% | +11.5% | 31% | +19.4% / +4.2% |
| Threshold 15 SOL | 3120 | +9.0% | +8.8% | 26% | +10.1% / +7.9% |
| Threshold 18 SOL | 2884 | +11.4% | +11.2% | 27% | +12.3% / +10.5% |
| Threshold 25 SOL | 990 | +34.3% | +33.8% | 36% | +51.6% / +17.0% |
| Threshold 30 SOL | 803 | +48.7% | +48.2% | 42% | +71.8% / +25.7% |
| TP 2× stop −50% | 1517 | +9.4% | +9.2% | 43% | +15.9% / +2.9% |
| TP 4× stop −50% | 1517 | +29.1% | +28.6% | 25% | +37.8% / +20.4% |
| TP 3× stop −30% | 1517 | +19.8% | +19.4% | 24% | +19.3% / +20.2% |
| TP 3× stop −60% | 1517 | +22.4% | +22.0% | 34% | +31.9% / +12.8% |
| TP 3× 6h limit | 1517 | +26.4% | +26.1% | 33% | +36.1% / +16.8% |

## Day by day (main rule)

| Day (graduation, UTC) | Trades | Avg return/trade |
|---|---|---|
| 2026-11-14 | 40 | +22.9% |
| 2026-11-15 | 25 | +24.5% |
| 2026-11-16 | 39 | +31.6% |
| 2026-11-17 | 41 | +53.0% |
| 2026-11-18 | 36 | +21.1% |
| 2026-11-19 | 46 | +52.0% |
| 2026-11-20 | 35 | +91.6% |
| 2026-11-21 | 28 | +101.8% |
| 2026-11-22 | 23 | +31.2% |
| 2026-11-23 | 32 | +60.1% |
| 2026-11-24 | 29 | +56.0% |
| 2026-11-25 | 54 | +42.8% |
| 2026-11-26 | 30 | +99.6% |
| 2026-11-27 | 44 | +17.7% |
| 2026-11-28 | 40 | -0.3% |
| 2026-11-29 | 35 | +36.8% |
| 2026-11-30 | 32 | +7.8% |
| 2026-12-01 | 30 | -15.0% |
| 2026-12-02 | 71 | +12.0% |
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
| 2026-12-14 | 61 | +23.6% |

## Forward test — new coins only (graduated after 2026-12-14 05:30 UTC)

- Trades: **43** (need 40) · average return per trade: **+27.4%** · win rate: 35%
- New coins checked so far: 850; fit the pattern: 79 (each is priced once it is 17h old)

## FORWARD VERDICT: PASSED — 43 new coins, +27.4% per trade

- Worst case: counting the 68 coins that fit but could not be priced as full stop-losses, the main rule averages **+22.8%** per trade over 1585 trades.

## Older-coins test — coins never used to choose the rule (graduated before 2026-12-06 13:40 UTC)

- Trades: **1021** · average per trade: **+31.2%** · without best 3: +30.7% · win rate: 35%
- Days: 11-14 +23% (40), 11-15 +25% (25), 11-16 +32% (39), 11-17 +53% (41), 11-18 +21% (36), 11-19 +52% (46), 11-20 +92% (35), 11-21 +102% (28), 11-22 +31% (23), 11-23 +60% (32), 11-24 +56% (29), 11-25 +43% (54), 11-26 +100% (30), 11-27 +18% (44), 11-28 -0% (40), 11-29 +37% (35), 11-30 +8% (32), 12-01 -15% (30), 12-02 +12% (71), 12-03 +6% (116), 12-04 +34% (105), 12-05 -10% (58), 12-06 +53% (32)

## OLDER-COINS VERDICT: PASSED — 1021 unseen coins, +31.2% per trade

## VERDICT: NOT PROVEN — 496 trades, +15.7%/trade (needs ≥150 trades, > +10%/trade, > +5% without top 3, no losing day with ≥10 trades)
