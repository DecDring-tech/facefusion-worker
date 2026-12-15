# Lead 2 — all-in test (every graduate checked, no sampling)

_Updated 2026-12-15 11:36 UTC_

- Graduates scanned: **9144** · qualifying (≥ 21.9 SOL in launch block, not scripted): **927** · with price paths: **816**
- Rule: buy at graduation (never below first real trade), TP 3×, stop −50%, exit after 16h. Costs: 1.25% fee + slippage per side.

| Test | Trades | Avg return/trade | Without top 3 trades | Win rate | First half / second half |
|---|---|---|---|---|---|
| **Main rule (3% slippage)** | 816 | +17.0% | +16.4% | 29% | +14.9% / +19.0% |
| Slippage 5% | 816 | +13.1% | +12.5% | 29% | +10.2% / +16.0% |
| Slippage 10% | 816 | +4.6% | +4.0% | 27% | +1.6% / +7.6% |
| Threshold 15 SOL | 1424 | +8.2% | +7.8% | 25% | +10.5% / +5.9% |
| Threshold 18 SOL | 1278 | +10.8% | +10.4% | 27% | +12.6% / +8.9% |
| Threshold 25 SOL | 471 | +16.8% | +15.7% | 29% | +18.1% / +15.4% |
| Threshold 30 SOL | 377 | +26.2% | +24.9% | 33% | +28.1% / +24.4% |
| TP 2× stop −50% | 816 | +2.8% | +2.4% | 38% | +4.7% / +0.8% |
| TP 4× stop −50% | 816 | +21.0% | +20.1% | 22% | +16.2% / +25.9% |
| TP 3× stop −30% | 816 | +20.7% | +20.1% | 25% | +21.3% / +20.1% |
| TP 3× stop −60% | 816 | +13.5% | +12.8% | 31% | +11.7% / +15.2% |
| TP 3× 6h limit | 816 | +17.2% | +16.6% | 29% | +15.2% / +19.2% |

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
| 2026-12-14 | 51 | +38.4% |

## Forward test — new coins only (graduated after 2026-12-14 05:30 UTC)

- Trades: **33** (need 40) · average return per trade: **+51.5%** · win rate: 45%
- New coins checked so far: 760; fit the pattern: 74 (each is priced once it is 17h old)

- Worst case: counting the 25 coins that fit but could not be priced as full stop-losses, the main rule averages **+14.9%** per trade over 841 trades.

## Older-coins test — coins never used to choose the rule (graduated before 2026-12-06 13:40 UTC)

- Trades: **329** · average per trade: **+17.2%** · without best 3: +15.7% · win rate: 29%
- Days: 12-02 +18% (17), 12-03 +6% (117), 12-04 +34% (105), 12-05 -10% (58), 12-06 +53% (32)

## OLDER-COINS VERDICT: PASSED — 329 unseen coins, +17.2% per trade

## VERDICT: NOT PROVEN — 487 trades, +16.8%/trade (needs ≥150 trades, > +10%/trade, > +5% without top 3, no losing day with ≥10 trades)
