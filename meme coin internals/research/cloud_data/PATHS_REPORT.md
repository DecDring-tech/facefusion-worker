# Price-path backtest — buy at graduation, minute-candle exits

_Updated 2026-12-14 16:49 UTC_

- Coins with price paths: **573** (19 boomers, 554 duds; weighted to the real mix)
- Costs: 1.25% fee + 3% slippage per side; stop assumed to hit before target inside a candle

## All graduates (no filter)

| Strategy | Older coins: avg return/trade | Newer coins: avg return/trade |
|---|---|---|
| tp2_all_stop50 | -63.7% (n=341) | -56.4% (n=229) |
| tp3_all_stop50 | -62.9% (n=341) | -55.5% (n=229) |
| tp5_all_stop50 | -66.6% (n=341) | -55.7% (n=229) |
| tp10_all_stop50 | -64.2% (n=341) | -54.7% (n=229) |
| ladder_2_5_10_s50 | -64.5% (n=341) | -55.8% (n=229) |
| ladder_2_5_trail40 | -65.4% (n=341) | -54.3% (n=229) |
| tp3_stop30 | -61.7% (n=341) | -52.2% (n=229) |
| tp5_stop30_6h | -65.3% (n=341) | -50.2% (n=229) |
| hold16h_stop50 | -73.7% (n=341) | -71.0% (n=229) |
| tp2_stop30_2h | -62.7% (n=341) | -51.5% (n=229) |

## Best filter + strategy combos (picked on older coins, checked on newer)

| Filter | Strategy | Older: avg/trade (n) | Newer, unseen: avg/trade (n) |
|---|---|---|---|
| early_max_buy_sol >= 8.58416 | tp10_all_stop50 | +30.3% (59) | -27.1% (51) |
| dev_buy_sol >= 4.14815 | tp3_stop30 | +24.1% (40) | -4.8% (52) |
| first_slot_sol >= 21.8568 | tp3_all_stop50 | +23.3% (51) | +17.9% (36) |
| dev_buy_sol >= 4.14815 | tp3_all_stop50 | +23.2% (40) | -10.5% (52) |
| early_max_buy_sol >= 8.58416 | ladder_2_5_10_s50 | +20.2% (59) | -16.0% (51) |
| early_max_buy_sol >= 8.58416 | tp3_all_stop50 | +20.1% (59) | -5.4% (51) |
| early_max_buy_sol >= 8.58416 | tp5_all_stop50 | +20.1% (59) | -5.0% (51) |
| first_slot_sol >= 21.8568 | tp3_stop30 | +17.7% (51) | +11.5% (36) |
| curve_txs_to_grad >= 749 | tp10_all_stop50 | +17.4% (57) | -6.9% (99) |
| early_max_buy_sol >= 8.58416 | tp3_stop30 | +16.8% (59) | -1.0% (51) |
| first_slot_sol >= 21.8568 | tp5_all_stop50 | +15.5% (51) | +6.0% (36) |
| early_max_buy_sol >= 8.58416 | tp2_all_stop50 | +15.2% (59) | -16.0% (51) |
| first_slot_sol >= 21.8568 | tp5_stop30_6h | +14.4% (51) | +9.7% (36) |
| early_max_buy_sol >= 8.58416 | tp2_stop30_2h | +14.1% (59) | -9.0% (51) |
| dev_buy_sol >= 4.14815 | tp2_stop30_2h | +14.1% (40) | -5.8% (52) |

## Forward test of the lead (coins graduating after 2026-12-14 00:00 UTC only)

Rule: early unique buyers ≥ 12, buy at graduation, take profit 5×, stop −30%, exit after 6h.

- Trades so far: **0** · average return per trade: **—**
- Verdict threshold: ≥ 40 forward trades averaging above +10% per trade after costs.

## Forward test of lead 2 (coins graduating after 2026-12-14 05:30 UTC only)

Rule: ≥ 21.9 SOL bought in the launch block, buy at graduation (never below the first real trade), take profit 3×, stop −50%, exit after 16h.

- Trades so far: **0** · average return per trade: **—**
- Verdict threshold: ≥ 40 forward trades averaging above +10% per trade after costs.

## VERDICT: PROMISING — filter `first_slot_sol >= 21.8568` + `tp3_all_stop50`: +23.3%/trade on older coins, +17.9%/trade on 36 unseen newer coins (after costs)
