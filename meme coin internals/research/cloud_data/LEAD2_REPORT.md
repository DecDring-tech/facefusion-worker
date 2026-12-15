# Lead 2 — all-in test (every graduate checked, no sampling)

_Updated 2026-12-15 10:34 UTC_

- Graduates scanned: **8427** · qualifying (≥ 21.9 SOL in launch block, not scripted): **826** · with price paths: **751**
- Rule: buy at graduation (never below first real trade), TP 3×, stop −50%, exit after 16h. Costs: 1.25% fee + slippage per side.

| Test | Trades | Avg return/trade | Without top 3 trades | Win rate | First half / second half |
|---|---|---|---|---|---|
| **Main rule (3% slippage)** | 751 | +16.8% | +16.1% | 29% | +13.0% / +20.6% |
| Slippage 5% | 751 | +13.1% | +12.4% | 28% | +8.0% / +18.1% |
| Slippage 10% | 751 | +4.4% | +3.8% | 27% | -0.6% / +9.5% |
| Threshold 15 SOL | 1322 | +6.8% | +6.4% | 25% | +7.6% / +6.0% |
| Threshold 18 SOL | 1184 | +9.0% | +8.6% | 26% | +10.2% / +7.9% |
| Threshold 25 SOL | 435 | +17.9% | +16.7% | 30% | +21.3% / +14.4% |
| Threshold 30 SOL | 345 | +27.9% | +26.5% | 34% | +31.0% / +24.8% |
| TP 2× stop −50% | 751 | +2.8% | +2.5% | 38% | +4.1% / +1.5% |
| TP 4× stop −50% | 751 | +20.6% | +19.5% | 22% | +12.2% / +28.9% |
| TP 3× stop −30% | 751 | +20.6% | +20.0% | 25% | +20.2% / +21.1% |
| TP 3× stop −60% | 751 | +13.2% | +12.5% | 30% | +9.5% / +16.9% |
| TP 3× 6h limit | 751 | +17.1% | +16.4% | 29% | +13.3% / +20.8% |

## Day by day (main rule)

| Day (graduation, UTC) | Trades | Avg return/trade |
|---|---|---|
| 2026-12-03 | 74 | +2.3% |
| 2026-12-04 | 105 | +34.2% |
| 2026-12-05 | 58 | -9.8% |
| 2026-12-06 | 44 | +35.0% |
| 2026-12-07 | 68 | +7.8% |
| 2026-12-08 | 73 | +11.3% |
| 2026-12-09 | 51 | +12.8% |
| 2026-12-10 | 45 | +41.8% |
| 2026-12-11 | 51 | -5.2% |
| 2026-12-12 | 71 | +16.3% |
| 2026-12-13 | 65 | +24.8% |
| 2026-12-14 | 46 | +32.6% |

## Forward test — new coins only (graduated after 2026-12-14 05:30 UTC)

- Trades: **28** (need 40) · average return per trade: **+44.4%** · win rate: 43%
- New coins checked so far: 722; fit the pattern: 73 (each is priced once it is 17h old)

## Older-coins test — coins never used to choose the rule (graduated before 2026-12-06 13:40 UTC)

- Trades: **269** · average per trade: **+18.1%** · without best 3: +16.2% · win rate: 29%
- Days: 12-03 +2% (74), 12-04 +34% (105), 12-05 -10% (58), 12-06 +53% (32)

## OLDER-COINS VERDICT: PASSED — 269 unseen coins, +18.1% per trade

## VERDICT: NOT PROVEN — 482 trades, +16.1%/trade (needs ≥150 trades, > +10%/trade, > +5% without top 3, no losing day with ≥10 trades)
