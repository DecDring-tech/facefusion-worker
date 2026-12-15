# Lead 2 — all-in test (every graduate checked, no sampling)

_Updated 2026-12-15 10:01 UTC_

- Graduates scanned: **8012** · qualifying (≥ 21.9 SOL in launch block, not scripted): **762** · with price paths: **686**
- Rule: buy at graduation (never below first real trade), TP 3×, stop −50%, exit after 16h. Costs: 1.25% fee + slippage per side.

| Test | Trades | Avg return/trade | Without top 3 trades | Win rate | First half / second half |
|---|---|---|---|---|---|
| **Main rule (3% slippage)** | 686 | +16.8% | +16.0% | 29% | +14.7% / +18.8% |
| Slippage 5% | 686 | +12.9% | +12.2% | 28% | +9.5% / +16.3% |
| Slippage 10% | 686 | +4.3% | +3.6% | 27% | +0.5% / +8.2% |
| Threshold 15 SOL | 1222 | +6.6% | +6.1% | 25% | +8.6% / +4.5% |
| Threshold 18 SOL | 1089 | +8.9% | +8.4% | 26% | +10.7% / +7.1% |
| Threshold 25 SOL | 405 | +14.9% | +13.6% | 28% | +18.3% / +11.5% |
| Threshold 30 SOL | 318 | +25.0% | +23.5% | 33% | +27.6% / +22.5% |
| TP 2× stop −50% | 686 | +3.3% | +2.9% | 39% | +5.5% / +1.0% |
| TP 4× stop −50% | 686 | +20.7% | +19.5% | 22% | +14.2% / +27.2% |
| TP 3× stop −30% | 686 | +20.7% | +19.9% | 25% | +21.8% / +19.6% |
| TP 3× stop −60% | 686 | +13.4% | +12.7% | 30% | +11.7% / +15.2% |
| TP 3× 6h limit | 686 | +17.0% | +16.3% | 29% | +15.1% / +19.0% |

## Day by day (main rule)

| Day (graduation, UTC) | Trades | Avg return/trade |
|---|---|---|
| 2026-12-03 | 16 | -7.2% |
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
| 2026-12-14 | 39 | +17.2% |

## Forward test — new coins only (graduated after 2026-12-14 05:30 UTC)

- Trades: **21** (need 40) · average return per trade: **+19.5%** · win rate: 33%
- New coins checked so far: 690; fit the pattern: 71 (each is priced once it is 17h old)

## Older-coins test — coins never used to choose the rule (graduated before 2026-12-06 13:40 UTC)

- Trades: **211** · average per trade: **+21.7%** · without best 3: +19.3% · win rate: 31%
- Days: 12-03 -7% (16), 12-04 +34% (105), 12-05 -10% (58), 12-06 +53% (32)

## OLDER-COINS VERDICT: PASSED — 211 unseen coins, +21.7% per trade

## VERDICT: NOT PROVEN — 475 trades, +14.6%/trade (needs ≥150 trades, > +10%/trade, > +5% without top 3, no losing day with ≥10 trades)
