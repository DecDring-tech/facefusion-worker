# Week plan (18–25 Dec 2026) — find a heavily tested way to make money

Dec's instruction (18 Dec): "I'll be back in a week, don't stop for a second; when I come back I want a heavily
tested, proven way to make money and all I do is click start." Any market, or online business, as long as it makes
money. He is UK-based (FCA/HMRC). Honesty rules stay: only call something a money-maker if it passed strict testing
(next-bar fills, real costs, three time periods, robustness to small setting changes, fresh-data check) AND a live
practice run on real prices with fake money. Never fake results. No scams, no manipulation.

Work through this list top to bottom. Tick items with [x] and add a one-line result. Record details in
`FINDINGS_GOLD.md` (gold/markets) or a new file if it's a new area.

## Phase 1 — finish the gold search (minute data 2023–2026, `data/m1/`)
- [ ] Minute-data download back to 2023-01-01 complete (`dukascopy_m1.py 2023-01-01 2`, restart if stalled)
- [ ] Zone recovery exact setting ($20 zone, starts 07:00/13:30 UK) + price-scaled version (PCT=0.55) on 2023–Jul 2025
- [ ] London breakout exact rules + variants on 2023–Jul 2025
- [ ] All ICT models on full 2023–2026
- [ ] Strategy lab (`strategy_lab.py`): ~17 classic intraday/swing strategies on full 2023–2026

## Phase 2 — other markets (daily data from Yahoo, 2000–2026)
- [x] Diversified trend following — 35 ETFs, 24 versions: 0 pass (see FINDINGS §11). Original item: across ~25 futures markets, volatility-targeted, with costs;
      three periods; robustness (look-backs, rebalance frequency); compare with buy-and-hold
- [x] Simple diversified portfolios PASS (Golden Butterfly +9.6%/yr in GBP, worst −14%); trend filter doesn't help in GBP. PRESENTATION.md written. TODO next: robustness (start dates, annual rebalance, GBP-hedged bonds, UK-listed fund data), carry/risk parity
- [ ] If something passes: how a UK retail trader can run it (spread bets on IG / futures at IBKR / ETFs), minimum
      capital, costs, tax; add a vault section for it

## Phase 3 — live practice (forward test) of any candidate that passed
- [ ] Build a practice bot (real live prices, fake money) and keep it running all week (restart hourly)
- [ ] Daily results log in `LIVE_PRACTICE.md`

## Phase 4 — "click start" packaging (only if a candidate passed phases 1–3)
- [ ] Bot with Start button, paper mode default, live mode needs Dec's broker API key (he adds it himself)
- [ ] One-page guide: where to put money, how much, what to expect (including bad months)

## Phase 5 — non-trading online income (backup, always do)
- [ ] Honest report: realistic online businesses for Dec (e.g. selling the trading tools / knowledge base, services),
      with costs, time, risks, and first steps

## Vault upkeep
- [ ] Update `gold-vault/00-ROADMAP.md` for sections 23–35 and CLAUDE.md routing
- [ ] Fix stray links; add new sections for any new market used
