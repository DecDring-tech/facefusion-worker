# Lead 2 — all-in test (every graduate checked, no sampling)

_Updated 2026-12-15 10:18 UTC_

- Graduates scanned: **8290** · qualifying (≥ 21.9 SOL in launch block, not scripted): **804** · with price paths: **714**
- Rule: buy at graduation (never below first real trade), TP 3×, stop −50%, exit after 16h. Costs: 1.25% fee + slippage per side.

| Test | Trades | Avg return/trade | Without top 3 trades | Win rate | First half / second half |
|---|---|---|---|---|---|
| **Main rule (3% slippage)** | 714 | +16.7% | +16.0% | 29% | +14.1% / +19.3% |
| Slippage 5% | 714 | +12.9% | +12.2% | 28% | +9.0% / +16.8% |
| Slippage 10% | 714 | +4.1% | +3.4% | 27% | -0.5% / +8.7% |
| Threshold 15 SOL | 1263 | +6.5% | +6.1% | 25% | +7.0% / +6.0% |
| Threshold 18 SOL | 1129 | +8.8% | +8.3% | 26% | +9.7% / +7.9% |
| Threshold 25 SOL | 417 | +15.7% | +14.5% | 29% | +18.6% / +12.9% |
| Threshold 30 SOL | 329 | +25.2% | +23.7% | 33% | +26.3% / +24.1% |
| TP 2× stop −50% | 714 | +2.9% | +2.5% | 39% | +4.8% / +0.9% |
| TP 4× stop −50% | 714 | +20.6% | +19.5% | 22% | +14.4% / +26.8% |
| TP 3× stop −30% | 714 | +20.6% | +19.9% | 25% | +20.8% / +20.4% |
| TP 3× stop −60% | 714 | +13.2% | +12.5% | 30% | +10.9% / +15.6% |
| TP 3× 6h limit | 714 | +16.9% | +16.2% | 29% | +14.4% / +19.5% |

## Day by day (main rule)

| Day (graduation, UTC) | Trades | Avg return/trade |
|---|---|---|
| 2026-12-03 | 38 | -9.1% |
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
| 2026-12-14 | 45 | +29.2% |

## Forward test — new coins only (graduated after 2026-12-14 05:30 UTC)

- Trades: **27** (need 40) · average return per trade: **+39.1%** · win rate: 41%
- New coins checked so far: 722; fit the pattern: 73 (each is priced once it is 17h old)

## Older-coins test — coins never used to choose the rule (graduated before 2026-12-06 13:40 UTC)

- Trades: **233** · average per trade: **+18.7%** · without best 3: +16.5% · win rate: 30%
- Days: 12-03 -9% (38), 12-04 +34% (105), 12-05 -10% (58), 12-06 +53% (32)

## OLDER-COINS VERDICT: PASSED — 233 unseen coins, +18.7% per trade

## VERDICT: NOT PROVEN — 481 trades, +15.7%/trade (needs ≥150 trades, > +10%/trade, > +5% without top 3, no losing day with ≥10 trades)
