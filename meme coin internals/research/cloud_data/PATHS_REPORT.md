# Price-path backtest — buy at graduation, minute-candle exits

_Updated 2026-12-14 02:29 UTC_

- Coins with price paths: **579** (27 boomers, 552 duds; weighted to the real mix)
- Costs: 1.25% fee + 3% slippage per side; stop assumed to hit before target inside a candle

## All graduates (no filter)

| Strategy | Older coins: avg return/trade | Newer coins: avg return/trade |
|---|---|---|
| tp2_all_stop50 | -21.3% (n=347) | -24.0% (n=232) |
| tp3_all_stop50 | -20.7% (n=347) | -25.9% (n=232) |
| tp5_all_stop50 | -16.5% (n=347) | -22.1% (n=232) |
| tp10_all_stop50 | -9.4% (n=347) | -24.6% (n=232) |
| ladder_2_5_10_s50 | -17.1% (n=347) | -23.7% (n=232) |
| ladder_2_5_trail40 | +5.2% (n=347) | -20.3% (n=232) |
| tp3_stop30 | -12.8% (n=347) | -17.2% (n=232) |
| tp5_stop30_6h | -7.4% (n=347) | -13.7% (n=232) |
| hold16h_stop50 | -42.9% (n=347) | -48.2% (n=232) |
| tp2_stop30_2h | -13.5% (n=347) | -14.1% (n=232) |

## Best filter + strategy combos (picked on older coins, checked on newer)

| Filter | Strategy | Older: avg/trade (n) | Newer, unseen: avg/trade (n) |
|---|---|---|---|
| early_top1_pct <= 0.670218 | ladder_2_5_trail40 | +78.7% (67) | -15.9% (37) |
| early_max_buy_sol <= 0.158988 | ladder_2_5_trail40 | +57.8% (81) | -30.5% (47) |
| curve_txs_to_grad >= 448 | ladder_2_5_trail40 | +44.1% (126) | -13.8% (133) |
| curve_txs_to_grad >= 390 | ladder_2_5_trail40 | +36.1% (159) | -14.4% (147) |
| txs_per_min >= 130.161 | ladder_2_5_trail40 | +34.0% (143) | -19.6% (130) |
| early_top1_pct <= 1.49265 | ladder_2_5_trail40 | +29.6% (130) | -23.4% (61) |
| early_max_buy_sol >= 7.90123 | tp5_stop30_6h | +27.9% (65) | -6.5% (55) |
| curve_txs_to_grad >= 336 | ladder_2_5_trail40 | +26.3% (197) | -16.4% (160) |
| secs_to_grad >= 235 | ladder_2_5_trail40 | +25.3% (176) | -14.4% (122) |
| early_sell_ratio >= 0.4 | ladder_2_5_trail40 | +24.9% (152) | -24.3% (75) |
| first_slot_sol >= 21.8568 | tp5_stop30_6h | +24.6% (53) | +5.3% (38) |
| early_max_buy_sol <= 0.313618 | ladder_2_5_trail40 | +24.1% (141) | -27.4% (77) |
| curve_txs_to_grad >= 731 | tp10_all_stop50 | +23.8% (59) | -20.3% (104) |
| early_top1_pct >= 13.4642 | tp10_all_stop50 | +23.7% (69) | -23.2% (76) |
| txs_per_min >= 95.5901 | ladder_2_5_trail40 | +23.7% (177) | -22.1% (152) |

## Forward test of the lead (coins graduating after 2026-12-14 00:00 UTC only)

Rule: early unique buyers ≥ 12, buy at graduation, take profit 5×, stop −30%, exit after 6h.

- Trades so far: **0** · average return per trade: **—**
- Verdict threshold: ≥ 40 forward trades averaging above +10% per trade after costs.

## VERDICT: NO EDGE — nothing profitable on unseen coins after costs
