# Price-path backtest — buy at graduation, minute-candle exits

_Updated 2026-12-14 00:09 UTC_

- Coins with price paths: **507** (21 boomers, 486 duds; weighted to the real mix)
- Costs: 1.25% fee + 3% slippage per side; stop assumed to hit before target inside a candle

## All graduates (no filter)

| Strategy | Older coins: avg return/trade | Newer coins: avg return/trade |
|---|---|---|
| tp2_all_stop50 | -20.8% (n=304) | -26.4% (n=203) |
| tp3_all_stop50 | -20.9% (n=304) | -27.8% (n=203) |
| tp5_all_stop50 | -15.3% (n=304) | -23.1% (n=203) |
| tp10_all_stop50 | -10.6% (n=304) | -27.2% (n=203) |
| ladder_2_5_10_s50 | -16.9% (n=304) | -25.8% (n=203) |
| ladder_2_5_trail40 | +9.5% (n=304) | -22.8% (n=203) |
| tp3_stop30 | -12.6% (n=304) | -17.5% (n=203) |
| tp5_stop30_6h | -7.3% (n=304) | -12.9% (n=203) |
| hold16h_stop50 | -42.8% (n=304) | -48.1% (n=203) |
| tp2_stop30_2h | -13.2% (n=304) | -15.5% (n=203) |

## Best filter + strategy combos (picked on older coins, checked on newer)

| Filter | Strategy | Older: avg/trade (n) | Newer, unseen: avg/trade (n) |
|---|---|---|---|
| early_top1_pct <= 0.67087 | ladder_2_5_trail40 | +98.7% (58) | -18.3% (40) |
| early_max_buy_sol <= 0.160302 | ladder_2_5_trail40 | +69.7% (72) | -31.2% (49) |
| early_sell_ratio >= 0.425 | ladder_2_5_trail40 | +55.6% (91) | -37.1% (60) |
| curve_txs_to_grad >= 448 | ladder_2_5_trail40 | +50.8% (110) | -16.2% (111) |
| curve_txs_to_grad >= 384 | ladder_2_5_trail40 | +42.5% (141) | -17.0% (126) |
| txs_per_min >= 129.429 | ladder_2_5_trail40 | +41.4% (126) | -24.7% (106) |
| early_top1_pct <= 1.56738 | ladder_2_5_trail40 | +40.5% (113) | -27.6% (66) |
| early_max_buy_sol <= 0.315549 | ladder_2_5_trail40 | +34.7% (122) | -29.4% (77) |
| secs_to_grad >= 216 | ladder_2_5_trail40 | +33.5% (162) | -18.8% (119) |
| early_top1_pct <= 2.50847 | ladder_2_5_trail40 | +33.3% (143) | -30.3% (80) |
| curve_txs_to_grad >= 326 | ladder_2_5_trail40 | +31.2% (174) | -20.2% (144) |
| first_slot_sol <= 0.0986161 | ladder_2_5_trail40 | +29.5% (119) | -30.1% (79) |
| early_max_buy_sol <= 0.793672 | ladder_2_5_trail40 | +27.6% (157) | -31.1% (89) |
| early_uniq_buyers <= 6 | ladder_2_5_trail40 | +27.1% (155) | -30.3% (102) |
| first_slot_sol >= 21.8666 | tp5_stop30_6h | +26.9% (41) | +9.2% (28) |

## Forward test of the lead (coins graduating after 2026-12-14 00:00 UTC only)

Rule: early unique buyers ≥ 12, buy at graduation, take profit 5×, stop −30%, exit after 6h.

- Trades so far: **0** · average return per trade: **—**
- Verdict threshold: ≥ 40 forward trades averaging above +10% per trade after costs.

## VERDICT: NO EDGE — nothing profitable on unseen coins after costs
