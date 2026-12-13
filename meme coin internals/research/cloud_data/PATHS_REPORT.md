# Price-path backtest — buy at graduation, minute-candle exits

_Updated 2026-12-13 23:17 UTC_

- Coins with price paths: **198** (21 boomers, 177 duds; weighted to the real mix)
- Costs: 1.25% fee + 3% slippage per side; stop assumed to hit before target inside a candle

## All graduates (no filter)

| Strategy | Older coins: avg return/trade | Newer coins: avg return/trade |
|---|---|---|
| tp2_all_stop50 | -24.3% (n=118) | -29.6% (n=80) |
| tp3_all_stop50 | -24.0% (n=118) | -30.1% (n=80) |
| tp5_all_stop50 | -12.2% (n=118) | -33.6% (n=80) |
| tp10_all_stop50 | -4.5% (n=118) | -44.4% (n=80) |
| ladder_2_5_10_s50 | -16.3% (n=118) | -34.3% (n=80) |
| ladder_2_5_trail40 | -10.7% (n=118) | -31.2% (n=80) |
| tp3_stop30 | -15.8% (n=118) | -21.3% (n=80) |
| tp5_stop30_6h | -8.6% (n=118) | -23.1% (n=80) |
| hold16h_stop50 | -44.1% (n=118) | -46.6% (n=80) |
| tp2_stop30_2h | -17.3% (n=118) | -15.8% (n=80) |

## Best filter + strategy combos (picked on older coins, checked on newer)

| Filter | Strategy | Older: avg/trade (n) | Newer, unseen: avg/trade (n) |
|---|---|---|---|
| curve_txs_to_grad >= 366 | tp10_all_stop50 | +29.6% (57) | -40.1% (45) |
| early_sell_ratio <= 0.230769 | tp10_all_stop50 | +20.7% (37) | -38.0% (27) |
| early_uniq_buyers >= 12 | tp5_stop30_6h | +20.0% (30) | +22.2% (19) |
| first_slot_sol >= 0.296296 | tp10_all_stop50 | +18.4% (54) | -33.6% (35) |
| dev_buy_sol >= 0.313618 | tp5_stop30_6h | +17.1% (49) | -5.6% (31) |
| first_slot_sol >= 0.296296 | tp5_stop30_6h | +15.9% (54) | -5.5% (35) |
| first_slot_sol >= 0.296296 | ladder_2_5_trail40 | +15.4% (54) | -10.7% (35) |
| first_slot_sol >= 5.01857 | tp5_stop30_6h | +14.7% (36) | -2.0% (26) |
| curve_txs_to_grad >= 304 | tp10_all_stop50 | +14.3% (69) | -42.4% (57) |
| curve_txs_to_grad >= 366 | tp5_all_stop50 | +13.7% (57) | -43.0% (45) |
| first_slot_sol >= 0.296296 | tp5_all_stop50 | +11.7% (54) | -20.3% (35) |
| early_sell_ratio <= 0.230769 | tp5_stop30_6h | +11.0% (37) | -23.8% (27) |
| secs_to_grad >= 388 | tp5_all_stop50 | +10.7% (45) | -42.3% (35) |
| curve_txs_to_grad >= 366 | ladder_2_5_trail40 | +9.8% (57) | -24.9% (45) |
| dev_buy_sol >= 0.197226 | ladder_2_5_trail40 | +8.9% (60) | -15.6% (37) |

## VERDICT: NO EDGE — nothing profitable on unseen coins after costs
