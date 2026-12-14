# Price-path backtest — buy at graduation, minute-candle exits

_Updated 2026-12-14 05:33 UTC_

- Coins with price paths: **568** (18 boomers, 550 duds; weighted to the real mix)
- Costs: 1.25% fee + 3% slippage per side; stop assumed to hit before target inside a candle

## All graduates (no filter)

| Strategy | Older coins: avg return/trade | Newer coins: avg return/trade |
|---|---|---|
| tp2_all_stop50 | -63.8% (n=338) | -56.6% (n=227) |
| tp3_all_stop50 | -63.2% (n=338) | -56.0% (n=227) |
| tp5_all_stop50 | -67.2% (n=338) | -56.8% (n=227) |
| tp10_all_stop50 | -65.3% (n=338) | -57.2% (n=227) |
| ladder_2_5_10_s50 | -65.0% (n=338) | -56.8% (n=227) |
| ladder_2_5_trail40 | -65.5% (n=338) | -54.8% (n=227) |
| tp3_stop30 | -61.9% (n=338) | -52.6% (n=227) |
| tp5_stop30_6h | -65.7% (n=338) | -51.0% (n=227) |
| hold16h_stop50 | -75.1% (n=338) | -71.6% (n=227) |
| tp2_stop30_2h | -62.8% (n=338) | -51.7% (n=227) |

## Best filter + strategy combos (picked on older coins, checked on newer)

| Filter | Strategy | Older: avg/trade (n) | Newer, unseen: avg/trade (n) |
|---|---|---|---|
| early_max_buy_sol >= 8.58416 | tp10_all_stop50 | +27.2% (59) | -30.8% (50) |
| dev_buy_sol >= 4.14815 | tp3_stop30 | +23.7% (40) | -6.0% (52) |
| dev_buy_sol >= 4.14815 | tp3_all_stop50 | +22.7% (40) | -11.7% (52) |
| first_slot_sol >= 21.8568 | tp3_all_stop50 | +22.4% (51) | +18.5% (35) |
| early_max_buy_sol >= 8.58416 | tp3_all_stop50 | +19.2% (59) | -5.5% (50) |
| early_max_buy_sol >= 8.58416 | ladder_2_5_10_s50 | +18.7% (59) | -17.1% (50) |
| early_max_buy_sol >= 8.58416 | tp5_all_stop50 | +18.0% (59) | -5.8% (50) |
| first_slot_sol >= 21.8568 | tp3_stop30 | +16.7% (51) | +11.2% (35) |
| early_max_buy_sol >= 8.58416 | tp3_stop30 | +15.8% (59) | -1.5% (50) |
| early_max_buy_sol >= 8.58416 | tp2_all_stop50 | +14.7% (59) | -15.8% (50) |
| dev_buy_sol >= 4.14815 | tp2_stop30_2h | +13.9% (40) | -6.3% (52) |
| early_max_buy_sol >= 8.58416 | tp2_stop30_2h | +13.7% (59) | -9.1% (50) |
| first_slot_sol >= 21.8568 | tp5_all_stop50 | +13.2% (51) | +5.1% (35) |
| first_slot_sol >= 21.8568 | tp5_stop30_6h | +12.3% (51) | +8.3% (35) |
| curve_txs_to_grad >= 731 | tp10_all_stop50 | +11.7% (57) | -12.7% (99) |

## Forward test of the lead (coins graduating after 2026-12-14 00:00 UTC only)

Rule: early unique buyers ≥ 12, buy at graduation, take profit 5×, stop −30%, exit after 6h.

- Trades so far: **0** · average return per trade: **—**
- Verdict threshold: ≥ 40 forward trades averaging above +10% per trade after costs.

## Forward test of lead 2 (coins graduating after 2026-12-14 05:30 UTC only)

Rule: ≥ 21.9 SOL bought in the launch block, buy at graduation (never below the first real trade), take profit 3×, stop −50%, exit after 16h.

- Trades so far: **0** · average return per trade: **—**
- Verdict threshold: ≥ 40 forward trades averaging above +10% per trade after costs.

## VERDICT: PROMISING — filter `first_slot_sol >= 21.8568` + `tp3_all_stop50`: +22.4%/trade on older coins, +18.5%/trade on 35 unseen newer coins (after costs)
