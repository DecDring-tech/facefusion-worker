# Lead 2 — all-in test (every graduate checked, no sampling)

_Updated 2026-12-15 11:06 UTC_

- Graduates scanned: **9106** · qualifying (≥ 21.9 SOL in launch block, not scripted): **926** · with price paths: **812**
- Rule: buy at graduation (never below first real trade), TP 3×, stop −50%, exit after 16h. Costs: 1.25% fee + slippage per side.

| Test | Trades | Avg return/trade | Without top 3 trades | Win rate | First half / second half |
|---|---|---|---|---|---|
| **Main rule (3% slippage)** | 812 | +16.5% | +15.8% | 29% | +14.7% / +18.2% |
| Slippage 5% | 812 | +12.5% | +11.9% | 28% | +9.9% / +15.2% |
| Slippage 10% | 812 | +4.1% | +3.5% | 27% | +1.9% / +6.3% |
| Threshold 15 SOL | 1415 | +7.9% | +7.5% | 25% | +10.2% / +5.6% |
| Threshold 18 SOL | 1271 | +10.4% | +10.0% | 26% | +12.3% / +8.5% |
| Threshold 25 SOL | 468 | +16.2% | +15.1% | 29% | +18.6% / +13.8% |
| Threshold 30 SOL | 374 | +25.6% | +24.3% | 33% | +28.5% / +22.6% |
| TP 2× stop −50% | 812 | +2.5% | +2.2% | 38% | +4.7% / +0.4% |
| TP 4× stop −50% | 812 | +20.2% | +19.2% | 22% | +16.6% / +23.8% |
| TP 3× stop −30% | 812 | +20.4% | +19.8% | 25% | +21.0% / +19.8% |
| TP 3× stop −60% | 812 | +12.9% | +12.3% | 30% | +11.4% / +14.4% |
| TP 3× 6h limit | 812 | +16.7% | +16.0% | 29% | +15.0% / +18.4% |

## Day by day (main rule)

| Day (graduation, UTC) | Trades | Avg return/trade |
|---|---|---|
| 2026-12-02 | 17 | +18.3% |
| 2026-12-03 | 117 | +5.6% |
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
- New coins checked so far: 722; fit the pattern: 73 (each is priced once it is 17h old)

- Worst case: counting the 25 coins that fit but could not be priced as full stop-losses, the main rule averages **+14.4%** per trade over 837 trades.

## Older-coins test — coins never used to choose the rule (graduated before 2026-12-06 13:40 UTC)

- Trades: **329** · average per trade: **+17.2%** · without best 3: +15.7% · win rate: 29%
- Days: 12-02 +18% (17), 12-03 +6% (117), 12-04 +34% (105), 12-05 -10% (58), 12-06 +53% (32)

## OLDER-COINS VERDICT: PASSED — 329 unseen coins, +17.2% per trade

## VERDICT: NOT PROVEN — 483 trades, +15.9%/trade (needs ≥150 trades, > +10%/trade, > +5% without top 3, no losing day with ≥10 trades)
