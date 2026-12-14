# Price-path backtest — buy at graduation, minute-candle exits

_Updated 2026-12-14 01:29 UTC_

- Coins with price paths: **578** (27 boomers, 551 duds; weighted to the real mix)
- Costs: 1.25% fee + 3% slippage per side; stop assumed to hit before target inside a candle

## All graduates (no filter)

| Strategy | Older coins: avg return/trade | Newer coins: avg return/trade |
|---|---|---|
| tp2_all_stop50 | -21.2% (n=346) | -24.1% (n=232) |
| tp3_all_stop50 | -20.7% (n=346) | -26.0% (n=232) |
| tp5_all_stop50 | -16.5% (n=346) | -22.4% (n=232) |
| tp10_all_stop50 | -9.5% (n=346) | -25.2% (n=232) |
| ladder_2_5_10_s50 | -17.1% (n=346) | -23.9% (n=232) |
| ladder_2_5_trail40 | +5.3% (n=346) | -20.5% (n=232) |
| tp3_stop30 | -12.8% (n=346) | -17.4% (n=232) |
| tp5_stop30_6h | -7.4% (n=346) | -13.9% (n=232) |
| hold16h_stop50 | -43.2% (n=346) | -48.4% (n=232) |
| tp2_stop30_2h | -13.5% (n=346) | -14.2% (n=232) |

## Best filter + strategy combos (picked on older coins, checked on newer)

| Filter | Strategy | Older: avg/trade (n) | Newer, unseen: avg/trade (n) |
|---|---|---|---|
| early_top1_pct <= 0.67087 | ladder_2_5_trail40 | +78.7% (67) | -16.8% (38) |
| early_max_buy_sol <= 0.159457 | ladder_2_5_trail40 | +56.4% (82) | -31.4% (49) |
| curve_txs_to_grad >= 451 | ladder_2_5_trail40 | +42.6% (123) | -13.5% (131) |
| curve_txs_to_grad >= 390 | ladder_2_5_trail40 | +36.0% (159) | -14.4% (146) |
| txs_per_min >= 130.244 | ladder_2_5_trail40 | +33.8% (142) | -19.7% (129) |
| early_max_buy_sol >= 8.58416 | tp5_stop30_6h | +29.7% (63) | -5.8% (53) |
| early_top1_pct <= 1.50368 | ladder_2_5_trail40 | +29.6% (130) | -23.9% (62) |
| curve_txs_to_grad >= 334 | ladder_2_5_trail40 | +25.8% (198) | -17.0% (161) |
| early_sell_ratio >= 0.4 | ladder_2_5_trail40 | +25.4% (151) | -24.8% (76) |
| secs_to_grad >= 232 | ladder_2_5_trail40 | +24.9% (177) | -14.8% (122) |
| first_slot_sol >= 21.8568 | tp5_stop30_6h | +24.4% (53) | +4.8% (38) |
| txs_per_min >= 95.8952 | ladder_2_5_trail40 | +24.1% (176) | -22.2% (151) |
| early_max_buy_sol <= 0.314074 | ladder_2_5_trail40 | +24.1% (141) | -27.7% (78) |
| early_top1_pct <= 2.42408 | ladder_2_5_trail40 | +23.7% (163) | -26.5% (80) |
| early_top1_pct >= 13.4642 | tp10_all_stop50 | +23.5% (69) | -24.0% (76) |

## Forward test of the lead (coins graduating after 2026-12-14 00:00 UTC only)

Rule: early unique buyers ≥ 12, buy at graduation, take profit 5×, stop −30%, exit after 6h.

- Trades so far: **0** · average return per trade: **—**
- Verdict threshold: ≥ 40 forward trades averaging above +10% per trade after costs.

## VERDICT: NO EDGE — nothing profitable on unseen coins after costs
