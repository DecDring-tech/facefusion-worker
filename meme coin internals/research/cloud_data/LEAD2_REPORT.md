# Lead 2 — all-in test (every graduate checked, no sampling)

_Updated 2026-12-15 09:51 UTC_

- Graduates scanned: **7731** · qualifying (≥ 21.9 SOL in launch block, not scripted): **712** · with price paths: **641**
- Rule: buy at graduation (never below first real trade), TP 3×, stop −50%, exit after 16h. Costs: 1.25% fee + slippage per side.

| Test | Trades | Avg return/trade | Without top 3 trades | Win rate | First half / second half |
|---|---|---|---|---|---|
| **Main rule (3% slippage)** | 641 | +17.1% | +16.3% | 29% | +16.3% / +17.9% |
| Slippage 5% | 641 | +13.2% | +12.4% | 29% | +10.8% / +15.5% |
| Slippage 10% | 641 | +4.4% | +3.6% | 27% | +1.5% / +7.3% |
| Threshold 15 SOL | 1151 | +5.8% | +5.3% | 25% | +6.5% / +5.1% |
| Threshold 18 SOL | 1025 | +8.0% | +7.5% | 25% | +9.4% / +6.6% |
| Threshold 25 SOL | 386 | +15.1% | +13.7% | 28% | +19.1% / +11.0% |
| Threshold 30 SOL | 307 | +24.7% | +23.1% | 33% | +29.1% / +20.3% |
| TP 2× stop −50% | 641 | +3.1% | +2.7% | 39% | +5.4% / +0.9% |
| TP 4× stop −50% | 641 | +20.6% | +19.3% | 22% | +15.5% / +25.6% |
| TP 3× stop −30% | 641 | +20.3% | +19.5% | 25% | +22.6% / +18.1% |
| TP 3× stop −60% | 641 | +13.9% | +13.0% | 31% | +13.3% / +14.4% |
| TP 3× 6h limit | 641 | +17.4% | +16.6% | 29% | +16.7% / +18.2% |

## Day by day (main rule)

| Day (graduation, UTC) | Trades | Avg return/trade |
|---|---|---|
| 2026-12-04 | 77 | +37.5% |
| 2026-12-05 | 58 | -9.8% |
| 2026-12-06 | 44 | +35.0% |
| 2026-12-07 | 68 | +7.8% |
| 2026-12-08 | 73 | +11.3% |
| 2026-12-09 | 51 | +12.8% |
| 2026-12-10 | 45 | +41.8% |
| 2026-12-11 | 51 | -5.2% |
| 2026-12-12 | 71 | +16.3% |
| 2026-12-13 | 65 | +24.8% |
| 2026-12-14 | 38 | +19.0% |

## Forward test — new coins only (graduated after 2026-12-14 05:30 UTC)

- Trades: **20** (need 40) · average return per trade: **+23.1%** · win rate: 35%
- New coins checked so far: 690; fit the pattern: 71 (each is priced once it is 17h old)

## Older-coins test — coins never used to choose the rule (graduated before 2026-12-06 13:40 UTC)

- Trades: **167** · average per trade: **+24.0%** · without best 3: +21.0% · win rate: 32%
- Days: 12-04 +38% (77), 12-05 -10% (58), 12-06 +53% (32)

## OLDER-COINS VERDICT: PASSED — 167 unseen coins, +24.0% per trade

## VERDICT: NOT PROVEN — 474 trades, +14.7%/trade (needs ≥150 trades, > +10%/trade, > +5% without top 3, no losing day with ≥10 trades)
