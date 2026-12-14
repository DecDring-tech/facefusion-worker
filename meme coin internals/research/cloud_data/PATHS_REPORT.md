# Price-path backtest — buy at graduation, minute-candle exits

_Updated 2026-12-14 04:31 UTC_

- Coins with price paths: **587** (28 boomers, 559 duds; weighted to the real mix)
- Costs: 1.25% fee + 3% slippage per side; stop assumed to hit before target inside a candle

## All graduates (no filter)

| Strategy | Older coins: avg return/trade | Newer coins: avg return/trade |
|---|---|---|
| tp2_all_stop50 | -6.3% (n=126) | -22.5% (n=114) |
| tp3_all_stop50 | -14.6% (n=126) | -25.3% (n=114) |
| tp5_all_stop50 | -15.9% (n=126) | -21.0% (n=114) |
| tp10_all_stop50 | -17.4% (n=126) | -24.1% (n=114) |
| ladder_2_5_10_s50 | -11.4% (n=126) | -22.5% (n=114) |
| ladder_2_5_trail40 | -8.2% (n=126) | -14.6% (n=114) |
| tp3_stop30 | -2.7% (n=126) | -11.5% (n=114) |
| tp5_stop30_6h | +0.3% (n=126) | -4.6% (n=114) |
| hold16h_stop50 | -36.9% (n=126) | -47.6% (n=114) |
| tp2_stop30_2h | +1.0% (n=126) | -8.4% (n=114) |

## Best filter + strategy combos (picked on older coins, checked on newer)

| Filter | Strategy | Older: avg/trade (n) | Newer, unseen: avg/trade (n) |
|---|---|---|---|
| dev_buy_sol <= 0.0838241 | hold16h_stop50 | +424.1% (4) | -33.5% (4) |
| early_top1_pct <= 4.31767 | hold16h_stop50 | +309.4% (4) | -47.2% (6) |
| dev_buy_sol <= 0.207407 | hold16h_stop50 | +168.9% (8) | -42.3% (7) |
| dev_buy_sol <= 0.207407 | tp5_all_stop50 | +136.4% (8) | +25.5% (7) |
| dev_buy_sol <= 0.207407 | tp5_stop30_6h | +126.9% (8) | +41.1% (7) |
| dev_buy_sol <= 0.207407 | tp3_all_stop50 | +108.6% (8) | -0.9% (7) |
| dev_buy_sol <= 0.350375 | hold16h_stop50 | +104.8% (11) | -44.3% (14) |
| dev_buy_sol <= 0.0838241 | tp10_all_stop50 | +97.6% (4) | -33.5% (4) |
| early_top1_pct <= 0.67087 | tp2_all_stop50 | +91.6% (1) | +19.7% (2) |
| early_top1_pct <= 0.67087 | tp2_stop30_2h | +91.6% (1) | +29.3% (2) |
| early_top1_pct <= 1.54672 | tp2_all_stop50 | +91.6% (1) | +19.7% (2) |
| early_top1_pct <= 1.54672 | tp2_stop30_2h | +91.6% (1) | +29.3% (2) |
| dev_buy_sol <= 0.207407 | ladder_2_5_trail40 | +91.5% (8) | +107.5% (7) |
| dev_buy_sol <= 0.207407 | tp3_stop30 | +88.8% (8) | +14.1% (7) |
| dev_buy_sol <= 0.350375 | tp5_all_stop50 | +83.0% (11) | -1.1% (14) |

## Forward test of the lead (coins graduating after 2026-12-14 00:00 UTC only)

Rule: early unique buyers ≥ 12, buy at graduation, take profit 5×, stop −30%, exit after 6h.

- Trades so far: **0** · average return per trade: **—**
- Verdict threshold: ≥ 40 forward trades averaging above +10% per trade after costs.

## VERDICT: NO EDGE — nothing profitable on unseen coins after costs
