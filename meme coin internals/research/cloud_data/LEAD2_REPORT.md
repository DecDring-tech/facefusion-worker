# Lead 2 — all-in test (every graduate checked, no sampling)

_Updated 2026-12-15 09:23 UTC_

- Graduates scanned: **6829** · qualifying (≥ 21.9 SOL in launch block, not scripted): **611** · with price paths: **521**
- Rule: buy at graduation (never below first real trade), TP 3×, stop −50%, exit after 16h. Costs: 1.25% fee + slippage per side.

| Test | Trades | Avg return/trade | Without top 3 trades | Win rate | First half / second half |
|---|---|---|---|---|---|
| **Main rule (3% slippage)** | 521 | +17.4% | +16.4% | 29% | +16.2% / +18.6% |
| Slippage 5% | 521 | +13.6% | +12.6% | 29% | +11.1% / +16.1% |
| Slippage 10% | 521 | +4.6% | +3.7% | 27% | +1.0% / +8.2% |
| Threshold 15 SOL | 973 | +4.5% | +3.9% | 24% | +3.1% / +6.0% |
| Threshold 18 SOL | 860 | +7.0% | +6.4% | 25% | +6.1% / +8.0% |
| Threshold 25 SOL | 304 | +13.6% | +11.8% | 28% | +14.5% / +12.6% |
| Threshold 30 SOL | 237 | +23.0% | +20.9% | 32% | +23.6% / +22.5% |
| TP 2× stop −50% | 521 | +2.3% | +1.8% | 38% | +3.5% / +1.1% |
| TP 4× stop −50% | 521 | +22.5% | +20.9% | 23% | +19.3% / +25.6% |
| TP 3× stop −30% | 521 | +19.2% | +18.2% | 24% | +20.1% / +18.2% |
| TP 3× stop −60% | 521 | +13.9% | +12.9% | 31% | +11.9% / +15.8% |
| TP 3× 6h limit | 521 | +17.7% | +16.8% | 30% | +16.6% / +18.9% |

## Day by day (main rule)

| Day (graduation, UTC) | Trades | Avg return/trade |
|---|---|---|
| 2026-12-05 | 18 | +27.7% |
| 2026-12-06 | 44 | +35.0% |
| 2026-12-07 | 68 | +7.8% |
| 2026-12-08 | 73 | +11.3% |
| 2026-12-09 | 51 | +12.8% |
| 2026-12-10 | 45 | +41.8% |
| 2026-12-11 | 51 | -5.2% |
| 2026-12-12 | 71 | +16.3% |
| 2026-12-13 | 65 | +24.8% |
| 2026-12-14 | 35 | +18.2% |

## Forward test — new coins only (graduated after 2026-12-14 05:30 UTC)

- Trades: **17** (need 40) · average return per trade: **+22.3%** · win rate: 35%
- New coins checked so far: 692; fit the pattern: 71 (each is priced once it is 17h old)

## Older-coins test — coins never used to choose the rule (graduated before 2026-12-06 13:40 UTC)

- Trades: **50** · average per trade: **+43.7%** · without best 3: +34.5% · win rate: 40%
- Days: 12-05 +28% (18), 12-06 +53% (32)

## VERDICT: NOT PROVEN — 471 trades, +14.6%/trade (needs ≥150 trades, > +10%/trade, > +5% without top 3, no losing day with ≥10 trades)
