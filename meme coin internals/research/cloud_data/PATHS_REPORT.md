# Price-path backtest — buy at graduation, minute-candle exits

_Updated 2026-12-14 00:43 UTC_

- Coins with price paths: **575** (26 boomers, 549 duds; weighted to the real mix)
- Costs: 1.25% fee + 3% slippage per side; stop assumed to hit before target inside a candle

## All graduates (no filter)

| Strategy | Older coins: avg return/trade | Newer coins: avg return/trade |
|---|---|---|
| tp2_all_stop50 | -21.1% (n=345) | -24.1% (n=230) |
| tp3_all_stop50 | -20.5% (n=345) | -26.2% (n=230) |
| tp5_all_stop50 | -16.4% (n=345) | -22.8% (n=230) |
| tp10_all_stop50 | -9.3% (n=345) | -26.2% (n=230) |
| ladder_2_5_10_s50 | -17.0% (n=345) | -24.3% (n=230) |
| ladder_2_5_trail40 | +5.5% (n=345) | -21.0% (n=230) |
| tp3_stop30 | -12.8% (n=345) | -17.5% (n=230) |
| tp5_stop30_6h | -7.3% (n=345) | -14.3% (n=230) |
| hold16h_stop50 | -43.1% (n=345) | -48.3% (n=230) |
| tp2_stop30_2h | -13.4% (n=345) | -14.3% (n=230) |

## Best filter + strategy combos (picked on older coins, checked on newer)

| Filter | Strategy | Older: avg/trade (n) | Newer, unseen: avg/trade (n) |
|---|---|---|---|
| early_top1_pct <= 0.67087 | ladder_2_5_trail40 | +78.7% (67) | -15.9% (37) |
| early_max_buy_sol <= 0.158988 | ladder_2_5_trail40 | +59.1% (80) | -30.0% (46) |
| curve_txs_to_grad >= 451 | ladder_2_5_trail40 | +42.6% (123) | -14.7% (130) |
| curve_txs_to_grad >= 390 | ladder_2_5_trail40 | +36.0% (159) | -15.6% (145) |
| txs_per_min >= 130.244 | ladder_2_5_trail40 | +33.8% (142) | -20.9% (128) |
| early_top1_pct <= 1.49265 | ladder_2_5_trail40 | +30.2% (129) | -22.9% (60) |
| early_max_buy_sol >= 8.58416 | tp5_stop30_6h | +29.8% (63) | -8.4% (52) |
| curve_txs_to_grad >= 334 | ladder_2_5_trail40 | +25.8% (198) | -18.0% (160) |
| early_sell_ratio >= 0.4 | ladder_2_5_trail40 | +25.4% (151) | -24.4% (75) |
| secs_to_grad >= 232 | ladder_2_5_trail40 | +25.3% (176) | -16.2% (121) |
| early_max_buy_sol <= 0.313618 | ladder_2_5_trail40 | +24.6% (140) | -27.0% (76) |
| first_slot_sol >= 21.8568 | tp5_stop30_6h | +24.5% (53) | +5.0% (38) |
| txs_per_min >= 95.8952 | ladder_2_5_trail40 | +24.1% (176) | -23.1% (149) |
| early_top1_pct <= 2.42408 | ladder_2_5_trail40 | +23.7% (163) | -25.8% (78) |
| early_top1_pct >= 13.2332 | tp10_all_stop50 | +23.6% (69) | -28.5% (77) |

## Forward test of the lead (coins graduating after 2026-12-14 00:00 UTC only)

Rule: early unique buyers ≥ 12, buy at graduation, take profit 5×, stop −30%, exit after 6h.

- Trades so far: **0** · average return per trade: **—**
- Verdict threshold: ≥ 40 forward trades averaging above +10% per trade after costs.

## VERDICT: NO EDGE — nothing profitable on unseen coins after costs
