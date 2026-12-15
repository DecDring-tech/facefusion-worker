# Lead 2 — all-in test (every graduate checked, no sampling)

_Updated 2026-12-15 10:43 UTC_

- Graduates scanned: **8606** · qualifying (≥ 21.9 SOL in launch block, not scripted): **842** · with price paths: **773**
- Rule: buy at graduation (never below first real trade), TP 3×, stop −50%, exit after 16h. Costs: 1.25% fee + slippage per side.

| Test | Trades | Avg return/trade | Without top 3 trades | Win rate | First half / second half |
|---|---|---|---|---|---|
| **Main rule (3% slippage)** | 773 | +16.5% | +15.8% | 29% | +14.4% / +18.6% |
| Slippage 5% | 773 | +12.8% | +12.1% | 28% | +9.5% / +16.1% |
| Slippage 10% | 773 | +4.2% | +3.6% | 27% | +0.8% / +7.6% |
| Threshold 15 SOL | 1354 | +6.9% | +6.5% | 25% | +8.6% / +5.2% |
| Threshold 18 SOL | 1213 | +9.2% | +8.8% | 26% | +9.3% / +9.1% |
| Threshold 25 SOL | 446 | +17.4% | +16.2% | 30% | +20.8% / +14.0% |
| Threshold 30 SOL | 354 | +27.2% | +25.8% | 34% | +28.7% / +25.7% |
| TP 2× stop −50% | 773 | +2.7% | +2.3% | 38% | +5.0% / +0.4% |
| TP 4× stop −50% | 773 | +19.9% | +18.9% | 22% | +13.2% / +26.6% |
| TP 3× stop −30% | 773 | +20.3% | +19.6% | 25% | +21.0% / +19.6% |
| TP 3× stop −60% | 773 | +12.8% | +12.1% | 30% | +10.6% / +14.9% |
| TP 3× 6h limit | 773 | +16.7% | +16.1% | 29% | +14.7% / +18.7% |

## Day by day (main rule)

| Day (graduation, UTC) | Trades | Avg return/trade |
|---|---|---|
| 2026-12-03 | 95 | +3.7% |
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
| 2026-12-14 | 47 | +30.8% |

## Forward test — new coins only (graduated after 2026-12-14 05:30 UTC)

- Trades: **29** (need 40) · average return per trade: **+41.0%** · win rate: 41%
- New coins checked so far: 721; fit the pattern: 73 (each is priced once it is 17h old)

## Older-coins test — coins never used to choose the rule (graduated before 2026-12-06 13:40 UTC)

- Trades: **290** · average per trade: **+17.4%** · without best 3: +15.6% · win rate: 29%
- Days: 12-03 +4% (95), 12-04 +34% (105), 12-05 -10% (58), 12-06 +53% (32)

## OLDER-COINS VERDICT: PASSED — 290 unseen coins, +17.4% per trade

## VERDICT: NOT PROVEN — 483 trades, +15.9%/trade (needs ≥150 trades, > +10%/trade, > +5% without top 3, no losing day with ≥10 trades)
