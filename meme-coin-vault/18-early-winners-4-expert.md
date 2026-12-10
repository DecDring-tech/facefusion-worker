# 18 — Finding Early Winners · Part 4: 🔴 Expert Systems

> Parts 1–3 taught you what early winners looked like, which signals matter and where an edge can come from. Part 4 turns
> that into a **system**: a scorecard with a hard rug gate, an automated discovery pipeline, portfolio maths for
> power-law outcomes, exit and liquidity maths, a journal you can backtest, a catalogue of traps that pose as gems, and a
> single end-to-end SOP. After this part you should be able to run discovery as a repeatable, measurable process,
> and size it so that the usual outcome (most picks go to zero) doesn't knock you out.
> **Honesty first:** nobody can reliably find 100x coins. A good system improves your odds slightly and keeps you alive long
> enough for rare outliers to matter. All numbers below are illustrative unless stated. **Not financial advice.** UK reader: every
> disposal, including token-to-token swaps, is a CGT event (→ 12.2).

**Contents**
- 18.25 Building a scoring system for early candidates
- 18.26 Screeners, alerts & automated discovery pipelines
- 18.27 Sizing a gem portfolio: many small bets & power-law returns
- 18.28 Exit planning for winners: scaling out & holding through volatility
- 18.29 Liquidity reality: can you actually sell at that market cap?
- 18.30 Journaling & backtesting your discovery process
- 18.31 Traps disguised as gems
- 18.32 The master early-discovery protocol (full SOP)
- Part summary · Quick-reference card

---

## 18.25 — Building a scoring system for early candidates

**Level:** 🔴 Expert

**What it is**
- A written, weighted **candidate scorecard** that turns "this one feels good" into a number you calculate the same way every time, whatever your mood.
- It has two layers. **Layer 1 is a rug-risk gate**: pass/fail checks where any single fail means reject. **Layer 2 is a weighted opportunity score** from 0 to 100.
- The gate is deliberately *not* a weighted factor. Rug risk must never be "outweighed" by a great meme. A purely additive model will happily pass a 92/100 meme whose mint authority is still live.
- The score maps to an **action band** (full unit, half unit, watchlist or reject). It is not a price prediction and says nothing about *how far* a coin will run.
- It is a model of *your* edge. Start with sensible prior weights (below), then let your own journal re-weight them over time (→ 18.30).

**The rug-risk gate (Layer 1: every item must pass)**

| # | Gate check | Pass condition (thresholds are starting points ⏳) | Detail |
|---|---|---|---|
| G1 | Contract address verified | Same CA from ≥2 independent sources (launchpad page + project's own pinned post) | → 17.4 |
| G2 | No mint power | Solana mint authority revoked; EVM: no hidden/owner mint, ownership renounced or provably harmless | → 17.6, 17.18 |
| G3 | No freeze/seizure power | Freeze authority revoked; no permanent delegate, transfer hook or non-trivial transfer fee (Token-2022); no blacklist or adjustable tax | → 17.18, 17.19 |
| G4 | Liquidity can't be pulled | Still on bonding curve, or LP burned/locked with lock expiry verified on-chain | → 17.7, 17.25 |
| G5 | You can sell | Honeypot simulation clean and a tiny test sell succeeds; tax ≤ stated and immutable | → 17.8 |
| G6 | Concentration | Top 10 (excluding pool, curve and known CEX/lock accounts) ≤ ~25–30%; no single non-pool wallet > ~5% | → 17.9 |
| G7 | Insider supply | Bundled/sniper wallets still holding ≤ ~10–15% combined, and not one funded cluster | → 17.10, 17.11, 17.13 |
| G8 | Dev history | Deployer not linked to previous rugs or to a known rugger funding cluster | → 17.12 |
| G9 | Exit feasibility | Your planned size ≤ ~1–2% of the pool's quote-side reserve | → 18.29 |

**The opportunity score (Layer 2: rate each factor 0–5, score = Σ weight × rating ÷ 5)**

| # | Factor | Weight | Weak (0–1) | Middling (2–3) | Strong (4–5) |
|---|---|---|---|---|---|
| F1 | Meme quality & spreadability | 15 | Copycat ticker, generic art, no story | Recognisable template, decent art | Original, explains itself in one image, easy to remix (→ 18.4) |
| F2 | Narrative/meta fit & timing | 10 | Off-meta or exhausted meta | On-meta but late | Early in an accelerating meta, or has its own live catalyst (→ 18.5, 18.16) |
| F3 | Holder growth & distribution | 15 | Flat or falling holders, top-heavy | Steady growth | Fast organic growth, widening distribution, many small buys (→ 18.11) |
| F4 | Volume quality & order flow | 10 | Wash-like: uniform sizes, vol/liq extreme, one-sided | Mixed | Varied sizes, many unique buyers, dips get bought (→ 18.12) |
| F5 | Wallet quality | 10 | Fresh/farmed wallets, KOL-only | One or two decent wallets | Several independent proven wallets, entered early, still holding (→ 18.17, 18.18) |
| F6 | Organic social velocity | 10 | None, or bot-padded | Some genuine engagement | Accelerating, cross-platform, unprompted user content (→ 18.13, 18.14, 18.20) |
| F7 | Liquidity depth vs mcap | 10 | Liquidity < 5% of mcap | 5–10% | > 10–15% and rising (→ 18.29) |
| F8 | Dev/team behaviour | 10 | Selling, absent, renamed accounts | Neutral, quiet | Transparent, holding or locked, building without paid shilling (→ 18.15) |
| F9 | Asymmetry remaining | 10 | Already 50–100x from launch, large cap | Mid-stage | Early cap (~$50k–$1M) yet past the first survival tests (→ 18.22) |
| | **Total** | **100** | | | |

**Soft-flag penalties (subtract after scoring):** copycat of a live runner −5 · early holder list dominated by known KOL/call-group wallets −5 · a funded cluster below the gate threshold but present −3 · one vertical candle with no consolidation −3 · paid trending/boosts with no organic traction behind them −3.

**Action bands:** **80–100 = A** (full unit) · **65–79 = B** (half unit) · **50–64 = C** (watchlist plus alerts, re-score at next milestone) · **< 50, or any gate fail = Reject** (log the reason).

**What it's used for**
- Making decisions consistent across the hundreds of candidates a week a serious discovery process sees.
- Ranking candidates against each other when you have room for only one or two new positions today.
- Setting position size mechanically: band to unit, with no "I really like this one" upsizing.
- Producing labelled data (score at decision time vs outcome) that you can later backtest and re-weight (→ 18.30).
- Slowing down FOMO. If you have to fill nine fields before buying, impulse buys drop sharply.
- Splitting the work: the objective half (F4, F7, F9, most of the gate) can be automated by the pipeline in 18.26, while you judge the subjective half (F1, F2, F6, F8).

**How to use it**
1. **Run the gate first, in order (G1 → G9).** Stop at the first fail and log it. Most candidates should die here, which is cheap and fast.
2. Score only gate-passers. Rate each factor 0–5 using **observable evidence written next to the rating** ("holders 310 → 640 in 30 min; median buy 0.4 SOL"), not adjectives.
3. Multiply each rating ÷ 5 by its weight, sum, then apply soft-flag penalties.
4. Map to a band and size accordingly (→ 18.27). Never move up a band because of a hunch. Moving *down* on a hunch is allowed.
5. Record the score, every rating, the gate results and a screenshot in your journal *before* you click buy (→ 18.30).
6. **Re-score at milestones** (2x, graduation, $1M, $5M), not continuously. Early scores go stale within minutes to hours.
7. If any gate item changes after entry (LP unlock, authority re-enabled, cluster distributing), the gate fail overrides the score. Run your exit protocol (→ 17.28).
8. Monthly: compare outcomes by band. If A does not beat C, your weights or definitions are noise, so revise them (see Expert notes).

**Why it's good**
- It separates "will this run?" from "will this kill me?" and protects the second question from being traded away for the first.
- Written criteria are auditable. When a trade goes wrong you can see whether the *model* failed or *you* overrode it.
- It makes size a function of evidence rather than excitement, which is the main defence against oversizing a hyped coin.
- Bands give you a clear "watchlist" outcome, so good-but-not-ready coins aren't forced into a buy/no-buy choice.
- Over time it becomes a dataset, and the dataset is where a real edge, if you have one, can be measured.

**Why it's bad / risks / limitations**
- **False precision.** "68 vs 64" looks scientific, but the subjective factors carry ±10 points of noise. Treat bands as coarse buckets.
- **Gameable.** Sophisticated insiders know what checkers and scorecards look at. They spread supply across hundreds of wallets, fake distribution and seed "organic" chatter (→ 18.31).
- Meme quality (F1) and narrative timing (F2), arguably the biggest drivers of big winners, are the hardest to rate objectively.
- Weights built from famous winners (13.x case studies) suffer **survivorship bias**: many dead coins had the same features.
- Scoring takes minutes, and on bonding-curve coins minutes matter. The scorecard trades some speed for fewer catastrophic picks, and that trade is intentional.
- A high score does not mean a coin is likely to win. Even A-band picks will mostly fail. The score only shifts the odds at the margin.

**Expert notes**
- **Calibrate with your own data.** After roughly 100+ scored decisions, compute the share of picks that reached ≥3x (realisable, → 18.29) per band. A working model shows a monotonic gradient (A > B > C > rejects). A flat line means you're scoring noise.
- Do not fit a regression until you have hundreds of labelled outcomes. With 50 samples and 9 factors you will overfit beautifully and learn nothing.
- **Watch for correlated factors.** Social velocity (F6) and holder growth (F3) move together, so scoring both high double-counts one underlying fact, "attention is arriving". Consider capping their combined contribution.
- **Regime-dependent weights:** in a hot meme season, narrative and social factors (F2, F6) explain more. In cold markets, liquidity and distribution (F3, F7) matter more, because only the cleanest coins attract scarce buyers (→ 7.4).
- **Test inter-rater reliability on yourself:** re-score 10 past candidates blind a week later. If your totals differ by more than ~10 points, tighten the band descriptions with concrete thresholds.
- **Gate thresholds are platform-specific.** On a pump.fun-style curve the biggest "holder" is the curve account and must be excluded. Some EVM launchers lock LP by design. Know the defaults of each launchpad ⏳ (→ 17.17).
- If more than ~30% of raw candidates pass your gate, it is probably too loose. On fresh launchpad feeds, the large majority should fail.
- Keep a **"why I'd be wrong"** field. Forcing yourself to write the bear case lowers confirmation bias (→ 14.7).
- A separate **"exit-feasibility" sub-score** (F7 plus G9) is worth tracking on its own. Many "winners" were paper wins nobody could exit at size.
- Don't add factors just because data exists. Every factor you add without evidence dilutes the ones that work.

**Worked example (hypothetical token)**
- *Candidate:* **$GLORP** on Solana, graduated from a pump.fun-style curve to PumpSwap ⏳ 40 minutes ago. Mcap $220k, pool liquidity $38k (~17% of mcap), 640 holders. Bankroll $10,000; standard unit 0.5% = $50.
- *Gate:* G1 ✅ CA matches on the launchpad page and the dev's pinned X post · G2/G3 ✅ mint and freeze revoked, classic SPL token · G4 ✅ migrated LP handled by the launchpad (verified on Solscan) · G5 ✅ $3 test sell filled, no tax · G6 ✅ top 10 excl. pool 21%, largest 3.8% · G7 ✅ but noted: one 6-wallet cluster funded from one address holds 7% · G8 ✅ deployer launched 3 prior tokens, all faded, none rugged · G9 ✅ $50 vs ~$19k quote reserve ≈ 0.26%.
- *Ratings:* F1 4 → 12 · F2 3 → 6 · F3 4 → 12 · F4 3 → 6 · F5 2 → 4 · F6 3 → 6 · F7 4 → 8 · F8 3 → 6 · F9 4 → 8. Raw total **68**.
- *Penalties:* funded cluster present below the gate −3, giving **65 → band B → half unit, $25**.
- *Counterfactual:* the same coin with an unrevoked freeze authority is an automatic reject, even if every factor were 5/5. That is the point of the gate.
- *Re-score at $1M two hours later:* two independent proven wallets have entered (F5 → 4), holders are at 2,100 (F3 stays 4), but asymmetry falls (F9 → 2). The new total of about 68 still says B, so no add. The plan stays as written.

**Related**
→ 6.15 Full research checklist · → 16.1 Pre-buy checklist · → 17.26 Personal rug-risk scoring model · → 18.8 First-five-minutes filter · → 18.26 Pipelines · → 18.27 Sizing · → 18.30 Backtesting

---
