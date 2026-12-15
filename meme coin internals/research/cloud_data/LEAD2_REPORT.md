# Lead 2 — all-in test (every graduate checked, no sampling)

_Updated 2026-12-15 09:42 UTC_

- Graduates scanned: **7447** · qualifying (≥ 21.9 SOL in launch block, not scripted): **666** · with price paths: **596**
- Rule: buy at graduation (never below first real trade), TP 3×, stop −50%, exit after 16h. Costs: 1.25% fee + slippage per side.

| Test | Trades | Avg return/trade | Without top 3 trades | Win rate | First half / second half |
|---|---|---|---|---|---|
| **Main rule (3% slippage)** | 596 | +15.9% | +15.0% | 29% | +13.3% / +18.5% |
| Slippage 5% | 596 | +12.3% | +11.4% | 28% | +8.5% / +16.0% |
| Slippage 10% | 596 | +3.7% | +2.9% | 27% | -1.0% / +8.4% |
| Threshold 15 SOL | 1084 | +4.9% | +4.4% | 24% | +3.3% / +6.5% |
| Threshold 18 SOL | 962 | +7.2% | +6.7% | 25% | +6.4% / +8.1% |
| Threshold 25 SOL | 358 | +13.0% | +11.5% | 28% | +12.4% / +13.5% |
| Threshold 30 SOL | 281 | +22.4% | +20.6% | 32% | +20.7% / +24.1% |
| TP 2× stop −50% | 596 | +2.5% | +2.0% | 38% | +3.8% / +1.1% |
| TP 4× stop −50% | 596 | +19.9% | +18.5% | 22% | +12.7% / +27.0% |
| TP 3× stop −30% | 596 | +18.4% | +17.6% | 24% | +18.5% / +18.3% |
| TP 3× stop −60% | 596 | +11.9% | +11.1% | 30% | +8.6% / +15.3% |
| TP 3× 6h limit | 596 | +16.2% | +15.4% | 29% | +13.7% / +18.8% |

## Day by day (main rule)

| Day (graduation, UTC) | Trades | Avg return/trade |
|---|---|---|
| 2026-12-04 | 33 | +42.2% |
| 2026-12-05 | 59 | -11.3% |
| 2026-12-06 | 44 | +35.0% |
| 2026-12-07 | 68 | +7.8% |
| 2026-12-08 | 73 | +11.3% |
| 2026-12-09 | 51 | +12.8% |
| 2026-12-10 | 45 | +41.8% |
| 2026-12-11 | 51 | -5.2% |
| 2026-12-12 | 71 | +16.3% |
| 2026-12-13 | 65 | +24.8% |
| 2026-12-14 | 36 | +22.9% |

## Forward test — new coins only (graduated after 2026-12-14 05:30 UTC)

- Trades: **18** (need 40) · average return per trade: **+31.5%** · win rate: 39%
- New coins checked so far: 690; fit the pattern: 71 (each is priced once it is 17h old)

## Older-coins test — coins never used to choose the rule (graduated before 2026-12-06 13:40 UTC)

- Trades: **124** · average per trade: **+19.5%** · without best 3: +15.3% · win rate: 30%
- Days: 12-04 +42% (33), 12-05 -11% (59), 12-06 +53% (32)

## OLDER-COINS VERDICT: PASSED — 124 unseen coins, +19.5% per trade

## VERDICT: NOT PROVEN — 472 trades, +15.0%/trade (needs ≥150 trades, > +10%/trade, > +5% without top 3, no losing day with ≥10 trades)
