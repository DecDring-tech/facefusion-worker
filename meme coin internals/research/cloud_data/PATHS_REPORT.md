# Price-path backtest — buy at graduation, minute-candle exits

_Updated 2026-12-14 03:33 UTC_

- Coins with price paths: **583** (27 boomers, 556 duds; weighted to the real mix)
- Costs: 1.25% fee + 3% slippage per side; stop assumed to hit before target inside a candle

## All graduates (no filter)

| Strategy | Older coins: avg return/trade | Newer coins: avg return/trade |
|---|---|---|
| tp2_all_stop50 | -21.4% (n=349) | -23.9% (n=234) |
| tp3_all_stop50 | -20.8% (n=349) | -25.7% (n=234) |
| tp5_all_stop50 | -16.6% (n=349) | -21.9% (n=234) |
| tp10_all_stop50 | -9.4% (n=349) | -24.0% (n=234) |
| ladder_2_5_10_s50 | -17.2% (n=349) | -23.4% (n=234) |
| ladder_2_5_trail40 | +4.9% (n=349) | -20.1% (n=234) |
| tp3_stop30 | -12.9% (n=349) | -17.2% (n=234) |
| tp5_stop30_6h | -7.5% (n=349) | -13.6% (n=234) |
| hold16h_stop50 | -42.6% (n=349) | -47.9% (n=234) |
| tp2_stop30_2h | -13.6% (n=349) | -14.1% (n=234) |

## Best filter + strategy combos (picked on older coins, checked on newer)

| Filter | Strategy | Older: avg/trade (n) | Newer, unseen: avg/trade (n) |
|---|---|---|---|
| early_top1_pct <= 0.67087 | ladder_2_5_trail40 | +76.7% (68) | -16.6% (39) |
| early_max_buy_sol <= 0.158065 | ladder_2_5_trail40 | +57.5% (81) | -30.0% (47) |
| curve_txs_to_grad >= 451 | ladder_2_5_trail40 | +41.8% (124) | -13.4% (133) |
| curve_txs_to_grad >= 390 | ladder_2_5_trail40 | +35.0% (161) | -14.1% (147) |
| txs_per_min >= 129.429 | ladder_2_5_trail40 | +33.5% (144) | -19.4% (131) |
| dev_buy_sol >= 3.95062 | tp5_stop30_6h | +29.8% (45) | +8.0% (57) |
| early_top1_pct <= 1.50368 | ladder_2_5_trail40 | +29.0% (131) | -23.6% (63) |
| early_max_buy_sol >= 7.90123 | tp5_stop30_6h | +28.1% (65) | -6.0% (55) |
| curve_txs_to_grad >= 336 | ladder_2_5_trail40 | +25.5% (199) | -16.3% (162) |
| curve_txs_to_grad >= 749 | tp10_all_stop50 | +25.1% (59) | -19.2% (105) |
| first_slot_sol >= 21.8568 | tp5_stop30_6h | +24.9% (53) | +6.0% (38) |
| secs_to_grad >= 235 | ladder_2_5_trail40 | +24.5% (178) | -14.2% (123) |
| early_sell_ratio >= 0.4 | ladder_2_5_trail40 | +24.4% (153) | -23.8% (75) |
| txs_per_min >= 94.755 | ladder_2_5_trail40 | +23.7% (178) | -21.8% (153) |
| early_max_buy_sol <= 0.313618 | ladder_2_5_trail40 | +23.5% (142) | -27.1% (77) |

## Forward test of the lead (coins graduating after 2026-12-14 00:00 UTC only)

Rule: early unique buyers ≥ 12, buy at graduation, take profit 5×, stop −30%, exit after 6h.

- Trades so far: **0** · average return per trade: **—**
- Verdict threshold: ≥ 40 forward trades averaging above +10% per trade after costs.

## VERDICT: NO EDGE — nothing profitable on unseen coins after costs
