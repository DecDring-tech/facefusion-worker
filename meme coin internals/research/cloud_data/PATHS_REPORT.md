# Price-path backtest — buy at graduation, minute-candle exits

_Updated 2026-12-14 06:35 UTC_

- Coins with price paths: **569** (18 boomers, 551 duds; weighted to the real mix)
- Costs: 1.25% fee + 3% slippage per side; stop assumed to hit before target inside a candle

## All graduates (no filter)

| Strategy | Older coins: avg return/trade | Newer coins: avg return/trade |
|---|---|---|
| tp2_all_stop50 | -63.8% (n=339) | -56.5% (n=227) |
| tp3_all_stop50 | -63.2% (n=339) | -55.8% (n=227) |
| tp5_all_stop50 | -67.1% (n=339) | -56.4% (n=227) |
| tp10_all_stop50 | -65.1% (n=339) | -56.4% (n=227) |
| ladder_2_5_10_s50 | -64.9% (n=339) | -56.4% (n=227) |
| ladder_2_5_trail40 | -65.5% (n=339) | -54.6% (n=227) |
| tp3_stop30 | -62.0% (n=339) | -52.4% (n=227) |
| tp5_stop30_6h | -65.7% (n=339) | -50.7% (n=227) |
| hold16h_stop50 | -74.8% (n=339) | -71.3% (n=227) |
| tp2_stop30_2h | -62.9% (n=339) | -51.5% (n=227) |

## Best filter + strategy combos (picked on older coins, checked on newer)

| Filter | Strategy | Older: avg/trade (n) | Newer, unseen: avg/trade (n) |
|---|---|---|---|
| early_max_buy_sol >= 8.58416 | tp10_all_stop50 | +28.0% (59) | -29.7% (50) |
| dev_buy_sol >= 4.14815 | tp3_stop30 | +23.8% (40) | -5.7% (52) |
| dev_buy_sol >= 4.14815 | tp3_all_stop50 | +22.8% (40) | -11.4% (52) |
| first_slot_sol >= 21.8568 | tp3_all_stop50 | +22.6% (51) | +18.9% (35) |
| early_max_buy_sol >= 8.58416 | tp3_all_stop50 | +19.4% (59) | -5.2% (50) |
| early_max_buy_sol >= 8.58416 | ladder_2_5_10_s50 | +19.1% (59) | -16.6% (50) |
| early_max_buy_sol >= 8.58416 | tp5_all_stop50 | +18.6% (59) | -5.3% (50) |
| first_slot_sol >= 21.8568 | tp3_stop30 | +17.0% (51) | +11.6% (35) |
| early_max_buy_sol >= 8.58416 | tp3_stop30 | +16.1% (59) | -1.2% (50) |
| early_max_buy_sol >= 8.58416 | tp2_all_stop50 | +14.8% (59) | -15.7% (50) |
| dev_buy_sol >= 4.14815 | tp2_stop30_2h | +13.9% (40) | -6.2% (52) |
| first_slot_sol >= 21.8568 | tp5_all_stop50 | +13.8% (51) | +5.8% (35) |
| early_max_buy_sol >= 8.58416 | tp2_stop30_2h | +13.8% (59) | -8.9% (50) |
| curve_txs_to_grad >= 731 | tp10_all_stop50 | +13.1% (57) | -11.2% (99) |
| first_slot_sol >= 21.8568 | tp5_stop30_6h | +12.9% (51) | +9.0% (35) |

## Forward test of the lead (coins graduating after 2026-12-14 00:00 UTC only)

Rule: early unique buyers ≥ 12, buy at graduation, take profit 5×, stop −30%, exit after 6h.

- Trades so far: **0** · average return per trade: **—**
- Verdict threshold: ≥ 40 forward trades averaging above +10% per trade after costs.

## Forward test of lead 2 (coins graduating after 2026-12-14 05:30 UTC only)

Rule: ≥ 21.9 SOL bought in the launch block, buy at graduation (never below the first real trade), take profit 3×, stop −50%, exit after 16h.

- Trades so far: **0** · average return per trade: **—**
- Verdict threshold: ≥ 40 forward trades averaging above +10% per trade after costs.

## VERDICT: PROMISING — filter `first_slot_sol >= 21.8568` + `tp3_all_stop50`: +22.6%/trade on older coins, +18.9%/trade on 35 unseen newer coins (after costs)
