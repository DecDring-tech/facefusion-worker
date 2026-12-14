# Price-path backtest — buy at graduation, minute-candle exits

_Updated 2026-12-14 00:39 UTC_

- Coins with price paths: **550** (25 boomers, 525 duds; weighted to the real mix)
- Costs: 1.25% fee + 3% slippage per side; stop assumed to hit before target inside a candle

## All graduates (no filter)

| Strategy | Older coins: avg return/trade | Newer coins: avg return/trade |
|---|---|---|
| tp2_all_stop50 | -20.2% (n=330) | -27.8% (n=220) |
| tp3_all_stop50 | -19.9% (n=330) | -28.8% (n=220) |
| tp5_all_stop50 | -16.2% (n=330) | -24.2% (n=220) |
| tp10_all_stop50 | -10.3% (n=330) | -26.6% (n=220) |
| ladder_2_5_10_s50 | -16.7% (n=330) | -26.6% (n=220) |
| ladder_2_5_trail40 | +7.5% (n=330) | -24.6% (n=220) |
| tp3_stop30 | -12.5% (n=330) | -19.4% (n=220) |
| tp5_stop30_6h | -7.5% (n=330) | -16.1% (n=220) |
| hold16h_stop50 | -42.9% (n=330) | -48.1% (n=220) |
| tp2_stop30_2h | -12.9% (n=330) | -17.2% (n=220) |

## Best filter + strategy combos (picked on older coins, checked on newer)

| Filter | Strategy | Older: avg/trade (n) | Newer, unseen: avg/trade (n) |
|---|---|---|---|
| early_top1_pct <= 0.67087 | ladder_2_5_trail40 | +87.0% (63) | -15.9% (37) |
| early_max_buy_sol <= 0.159457 | ladder_2_5_trail40 | +63.5% (77) | -31.4% (49) |
| curve_txs_to_grad >= 451 | ladder_2_5_trail40 | +46.1% (117) | -19.9% (120) |
| curve_txs_to_grad >= 389 | ladder_2_5_trail40 | +39.6% (151) | -20.7% (137) |
| first_slot_sol >= 21.8764 | tp5_stop30_6h | +38.9% (43) | -6.7% (31) |
| txs_per_min >= 129.412 | ladder_2_5_trail40 | +37.1% (136) | -27.6% (123) |
| early_top1_pct <= 1.58559 | ladder_2_5_trail40 | +34.2% (123) | -27.5% (65) |
| early_sell_ratio >= 0.4 | ladder_2_5_trail40 | +31.4% (140) | -28.8% (83) |
| early_max_buy_sol <= 0.316501 | ladder_2_5_trail40 | +29.2% (132) | -30.5% (81) |
| curve_txs_to_grad >= 332 | ladder_2_5_trail40 | +28.8% (189) | -23.1% (154) |
| early_top1_pct <= 2.67983 | ladder_2_5_trail40 | +28.1% (155) | -31.8% (85) |
| secs_to_grad >= 232 | ladder_2_5_trail40 | +27.1% (170) | -17.1% (115) |
| txs_per_min >= 95.5901 | ladder_2_5_trail40 | +26.6% (168) | -28.3% (141) |
| first_slot_sol >= 21.8764 | tp5_all_stop50 | +25.1% (43) | -21.4% (31) |
| early_max_buy_sol >= 8.83088 | tp5_stop30_6h | +24.7% (61) | -6.7% (43) |

## Forward test of the lead (coins graduating after 2026-12-14 00:00 UTC only)

Rule: early unique buyers ≥ 12, buy at graduation, take profit 5×, stop −30%, exit after 6h.

- Trades so far: **0** · average return per trade: **—**
- Verdict threshold: ≥ 40 forward trades averaging above +10% per trade after costs.

## VERDICT: NO EDGE — nothing profitable on unseen coins after costs
