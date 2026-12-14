# Price-path backtest — buy at graduation, minute-candle exits

_Updated 2026-12-14 04:30 UTC_

- Coins with price paths: **587** (28 boomers, 559 duds; weighted to the real mix)
- Costs: 1.25% fee + 3% slippage per side; stop assumed to hit before target inside a candle

## All graduates (no filter)

| Strategy | Older coins: avg return/trade | Newer coins: avg return/trade |
|---|---|---|
| tp2_all_stop50 | -21.7% (n=352) | -22.5% (n=235) |
| tp3_all_stop50 | -21.1% (n=352) | -23.3% (n=235) |
| tp5_all_stop50 | -17.0% (n=352) | -17.5% (n=235) |
| tp10_all_stop50 | -9.9% (n=352) | -17.2% (n=235) |
| ladder_2_5_10_s50 | -17.6% (n=352) | -19.9% (n=235) |
| ladder_2_5_trail40 | +4.4% (n=352) | -10.9% (n=235) |
| tp3_stop30 | -13.1% (n=352) | -15.0% (n=235) |
| tp5_stop30_6h | -7.7% (n=352) | -9.4% (n=235) |
| hold16h_stop50 | -42.9% (n=352) | -46.0% (n=235) |
| tp2_stop30_2h | -13.8% (n=352) | -12.9% (n=235) |

## Best filter + strategy combos (picked on older coins, checked on newer)

| Filter | Strategy | Older: avg/trade (n) | Newer, unseen: avg/trade (n) |
|---|---|---|---|
| early_top1_pct <= 0.67087 | ladder_2_5_trail40 | +76.7% (68) | +29.8% (40) |
| early_max_buy_sol <= 0.158988 | ladder_2_5_trail40 | +56.4% (82) | +11.3% (49) |
| curve_txs_to_grad >= 452 | ladder_2_5_trail40 | +39.9% (125) | -13.1% (133) |
| curve_txs_to_grad >= 392 | ladder_2_5_trail40 | +33.9% (162) | -12.8% (148) |
| txs_per_min >= 130.161 | ladder_2_5_trail40 | +32.8% (145) | -18.9% (130) |
| early_top1_pct <= 1.54672 | ladder_2_5_trail40 | +28.3% (132) | +5.6% (67) |
| early_max_buy_sol >= 7.69307 | tp5_stop30_6h | +27.0% (66) | -5.2% (59) |
| curve_txs_to_grad >= 344 | ladder_2_5_trail40 | +25.1% (200) | -14.6% (161) |
| secs_to_grad >= 239 | ladder_2_5_trail40 | +24.0% (179) | -11.9% (122) |
| early_sell_ratio >= 0.4 | ladder_2_5_trail40 | +23.9% (154) | +3.4% (76) |
| curve_txs_to_grad >= 754 | tp10_all_stop50 | +23.0% (60) | -16.0% (104) |
| early_max_buy_sol <= 0.314074 | ladder_2_5_trail40 | +23.0% (143) | -2.1% (80) |
| txs_per_min >= 95.5901 | ladder_2_5_trail40 | +22.8% (179) | -21.6% (153) |
| early_top1_pct >= 13.4642 | tp10_all_stop50 | +22.7% (70) | -17.8% (76) |
| first_slot_sol >= 21.8153 | tp5_stop30_6h | +22.5% (55) | +5.6% (38) |

## Forward test of the lead (coins graduating after 2026-12-14 00:00 UTC only)

Rule: early unique buyers ≥ 12, buy at graduation, take profit 5×, stop −30%, exit after 6h.

- Trades so far: **0** · average return per trade: **—**
- Verdict threshold: ≥ 40 forward trades averaging above +10% per trade after costs.

## VERDICT: PROMISING — filter `early_top1_pct <= 0.67087` + `ladder_2_5_trail40`: +76.7%/trade on older coins, +29.8%/trade on 40 unseen newer coins (after costs)
