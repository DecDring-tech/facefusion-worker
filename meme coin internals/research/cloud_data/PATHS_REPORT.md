# Price-path backtest — buy at graduation, minute-candle exits

_Updated 2026-12-14 08:44 UTC_

- Coins with price paths: **572** (19 boomers, 553 duds; weighted to the real mix)
- Costs: 1.25% fee + 3% slippage per side; stop assumed to hit before target inside a candle

## All graduates (no filter)

| Strategy | Older coins: avg return/trade | Newer coins: avg return/trade |
|---|---|---|
| tp2_all_stop50 | -63.9% (n=341) | -56.8% (n=228) |
| tp3_all_stop50 | -63.3% (n=341) | -56.2% (n=228) |
| tp5_all_stop50 | -67.2% (n=341) | -56.9% (n=228) |
| tp10_all_stop50 | -65.3% (n=341) | -57.1% (n=228) |
| ladder_2_5_10_s50 | -65.1% (n=341) | -56.9% (n=228) |
| ladder_2_5_trail40 | -65.6% (n=341) | -55.0% (n=228) |
| tp3_stop30 | -62.0% (n=341) | -52.9% (n=228) |
| tp5_stop30_6h | -65.8% (n=341) | -51.3% (n=228) |
| hold16h_stop50 | -75.0% (n=341) | -71.7% (n=228) |
| tp2_stop30_2h | -62.9% (n=341) | -52.0% (n=228) |

## Best filter + strategy combos (picked on older coins, checked on newer)

| Filter | Strategy | Older: avg/trade (n) | Newer, unseen: avg/trade (n) |
|---|---|---|---|
| early_max_buy_sol >= 8.58416 | tp10_all_stop50 | +27.6% (59) | -30.2% (50) |
| dev_buy_sol >= 4.14815 | tp3_stop30 | +23.7% (40) | -5.9% (52) |
| dev_buy_sol >= 4.14815 | tp3_all_stop50 | +22.8% (40) | -11.5% (52) |
| first_slot_sol >= 21.8568 | tp3_all_stop50 | +22.5% (51) | +18.7% (35) |
| early_max_buy_sol >= 8.58416 | tp3_all_stop50 | +19.3% (59) | -5.4% (50) |
| early_max_buy_sol >= 8.58416 | ladder_2_5_10_s50 | +18.9% (59) | -16.8% (50) |
| early_max_buy_sol >= 8.58416 | tp5_all_stop50 | +18.3% (59) | -5.6% (50) |
| first_slot_sol >= 21.8568 | tp3_stop30 | +16.9% (51) | +11.4% (35) |
| early_max_buy_sol >= 8.58416 | tp3_stop30 | +16.0% (59) | -1.4% (50) |
| early_max_buy_sol >= 8.58416 | tp2_all_stop50 | +14.8% (59) | -15.8% (50) |
| dev_buy_sol >= 4.14815 | tp2_stop30_2h | +13.9% (40) | -6.3% (52) |
| early_max_buy_sol >= 8.58416 | tp2_stop30_2h | +13.7% (59) | -9.0% (50) |
| first_slot_sol >= 21.8568 | tp5_all_stop50 | +13.5% (51) | +5.5% (35) |
| first_slot_sol >= 21.8568 | tp5_stop30_6h | +12.6% (51) | +8.7% (35) |
| curve_txs_to_grad >= 749 | tp10_all_stop50 | +12.4% (57) | -11.5% (98) |

## Forward test of the lead (coins graduating after 2026-12-14 00:00 UTC only)

Rule: early unique buyers ≥ 12, buy at graduation, take profit 5×, stop −30%, exit after 6h.

- Trades so far: **0** · average return per trade: **—**
- Verdict threshold: ≥ 40 forward trades averaging above +10% per trade after costs.

## Forward test of lead 2 (coins graduating after 2026-12-14 05:30 UTC only)

Rule: ≥ 21.9 SOL bought in the launch block, buy at graduation (never below the first real trade), take profit 3×, stop −50%, exit after 16h.

- Trades so far: **0** · average return per trade: **—**
- Verdict threshold: ≥ 40 forward trades averaging above +10% per trade after costs.

## VERDICT: PROMISING — filter `first_slot_sol >= 21.8568` + `tp3_all_stop50`: +22.5%/trade on older coins, +18.7%/trade on 35 unseen newer coins (after costs)
