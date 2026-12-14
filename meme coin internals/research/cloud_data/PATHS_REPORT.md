# Price-path backtest — buy at graduation, minute-candle exits

_Updated 2026-12-14 11:29 UTC_

- Coins with price paths: **572** (19 boomers, 553 duds; weighted to the real mix)
- Costs: 1.25% fee + 3% slippage per side; stop assumed to hit before target inside a candle

## All graduates (no filter)

| Strategy | Older coins: avg return/trade | Newer coins: avg return/trade |
|---|---|---|
| tp2_all_stop50 | -63.8% (n=341) | -56.6% (n=228) |
| tp3_all_stop50 | -63.1% (n=341) | -55.8% (n=228) |
| tp5_all_stop50 | -66.9% (n=341) | -56.2% (n=228) |
| tp10_all_stop50 | -64.7% (n=341) | -55.8% (n=228) |
| ladder_2_5_10_s50 | -64.8% (n=341) | -56.3% (n=228) |
| ladder_2_5_trail40 | -65.5% (n=341) | -54.6% (n=228) |
| tp3_stop30 | -61.9% (n=341) | -52.6% (n=228) |
| tp5_stop30_6h | -65.5% (n=341) | -50.7% (n=228) |
| hold16h_stop50 | -74.3% (n=341) | -71.3% (n=228) |
| tp2_stop30_2h | -62.8% (n=341) | -51.8% (n=228) |

## Best filter + strategy combos (picked on older coins, checked on newer)

| Filter | Strategy | Older: avg/trade (n) | Newer, unseen: avg/trade (n) |
|---|---|---|---|
| early_max_buy_sol >= 8.58416 | tp10_all_stop50 | +29.1% (59) | -28.2% (50) |
| dev_buy_sol >= 4.14815 | tp3_stop30 | +24.0% (40) | -5.3% (52) |
| dev_buy_sol >= 4.14815 | tp3_all_stop50 | +23.0% (40) | -11.0% (52) |
| first_slot_sol >= 21.8568 | tp3_all_stop50 | +22.9% (51) | +19.4% (35) |
| early_max_buy_sol >= 8.58416 | tp3_all_stop50 | +19.7% (59) | -4.8% (50) |
| early_max_buy_sol >= 8.58416 | ladder_2_5_10_s50 | +19.6% (59) | -16.0% (50) |
| early_max_buy_sol >= 8.58416 | tp5_all_stop50 | +19.3% (59) | -4.7% (50) |
| first_slot_sol >= 21.8568 | tp3_stop30 | +17.4% (51) | +12.2% (35) |
| early_max_buy_sol >= 8.58416 | tp3_stop30 | +16.4% (59) | -0.8% (50) |
| curve_txs_to_grad >= 749 | tp10_all_stop50 | +15.2% (57) | -8.7% (98) |
| early_max_buy_sol >= 8.58416 | tp2_all_stop50 | +15.0% (59) | -15.5% (50) |
| first_slot_sol >= 21.8568 | tp5_all_stop50 | +14.6% (51) | +6.7% (35) |
| dev_buy_sol >= 4.14815 | tp2_stop30_2h | +14.0% (40) | -6.0% (52) |
| early_max_buy_sol >= 8.58416 | tp2_stop30_2h | +13.9% (59) | -8.7% (50) |
| first_slot_sol >= 21.8568 | tp5_stop30_6h | +13.6% (51) | +10.0% (35) |

## Forward test of the lead (coins graduating after 2026-12-14 00:00 UTC only)

Rule: early unique buyers ≥ 12, buy at graduation, take profit 5×, stop −30%, exit after 6h.

- Trades so far: **0** · average return per trade: **—**
- Verdict threshold: ≥ 40 forward trades averaging above +10% per trade after costs.

## Forward test of lead 2 (coins graduating after 2026-12-14 05:30 UTC only)

Rule: ≥ 21.9 SOL bought in the launch block, buy at graduation (never below the first real trade), take profit 3×, stop −50%, exit after 16h.

- Trades so far: **0** · average return per trade: **—**
- Verdict threshold: ≥ 40 forward trades averaging above +10% per trade after costs.

## VERDICT: PROMISING — filter `first_slot_sol >= 21.8568` + `tp3_all_stop50`: +22.9%/trade on older coins, +19.4%/trade on 35 unseen newer coins (after costs)
