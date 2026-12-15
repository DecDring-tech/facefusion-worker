# Lead 2 — all-in test (every graduate checked, no sampling)

_Updated 2026-12-15 09:32 UTC_

- Graduates scanned: **7135** · qualifying (≥ 21.9 SOL in launch block, not scripted): **630** · with price paths: **560**
- Rule: buy at graduation (never below first real trade), TP 3×, stop −50%, exit after 16h. Costs: 1.25% fee + slippage per side.

| Test | Trades | Avg return/trade | Without top 3 trades | Win rate | First half / second half |
|---|---|---|---|---|---|
| **Main rule (3% slippage)** | 560 | +14.7% | +13.8% | 28% | +12.2% / +17.2% |
| Slippage 5% | 560 | +11.0% | +10.1% | 28% | +7.3% / +14.8% |
| Slippage 10% | 560 | +2.3% | +1.5% | 26% | -2.4% / +7.1% |
| Threshold 15 SOL | 1036 | +3.6% | +3.1% | 24% | +0.8% / +6.5% |
| Threshold 18 SOL | 916 | +6.0% | +5.4% | 25% | +4.1% / +8.0% |
| Threshold 25 SOL | 335 | +10.3% | +8.7% | 27% | +8.4% / +12.1% |
| Threshold 30 SOL | 264 | +19.0% | +17.1% | 30% | +17.5% / +20.6% |
| TP 2× stop −50% | 560 | +1.6% | +1.1% | 38% | +2.6% / +0.6% |
| TP 4× stop −50% | 560 | +19.1% | +17.7% | 22% | +14.3% / +23.9% |
| TP 3× stop −30% | 560 | +17.4% | +16.5% | 23% | +17.7% / +17.1% |
| TP 3× stop −60% | 560 | +10.9% | +10.0% | 29% | +7.7% / +14.1% |
| TP 3× 6h limit | 560 | +15.1% | +14.1% | 29% | +12.7% / +17.5% |

## Day by day (main rule)

| Day (graduation, UTC) | Trades | Avg return/trade |
|---|---|---|
| 2026-12-05 | 56 | -9.1% |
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

- Trades: **88** · average per trade: **+13.4%** · without best 3: +7.2% · win rate: 27%
- Days: 12-05 -9% (56), 12-06 +53% (32)

## VERDICT: NOT PROVEN — 472 trades, +15.0%/trade (needs ≥150 trades, > +10%/trade, > +5% without top 3, no losing day with ≥10 trades)
