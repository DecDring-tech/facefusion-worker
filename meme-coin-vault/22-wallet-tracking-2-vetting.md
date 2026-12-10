# 22 — Wallet Tracking & Copy-Trading Smart Money · Part 2: 🟡 Finding & Vetting Wallets

> **Level:** 🟡 Intermediate (with 🟠 Advanced forensics in 22.12 and 22.15). Assumes Part 1 (→ 22.1–22.8) plus the shorter treatments in 6.14, 8.12, 18.17 and 18.18.
>
> **Overview:** Part 1 explained what smart money is and how to read a wallet profile. Part 2 is the hard, unglamorous middle: **where candidate wallets come from, how to pull the genuine early buyers out of past runners, how to vet a record properly, and how to catch every common way a "smart" record is faked.** It then covers KOL wallets, bots you should never copy, clustering alt wallets through funding, and keeping a watchlist organised. Most candidates fail vetting, which is normal. A small, well-vetted, private list is a research input that helps on small, asymmetric bets. It is not a money machine. Not financial advice.
>
> **Ethics note:** everything here uses public blockchain data to judge *behaviour*. Do not use it to identify, expose or harass the people behind wallets (→ 22.31). All numeric thresholds are **heuristics**, and tool features change fast ⏳.

**Contents**
- 22.9 — Where to find wallets: leaderboards, top-trader lists & early buyers
- 22.10 — Reverse-engineering winners: pulling the early buyers of past runners
- 22.11 — Vetting a wallet: realised vs unrealised PnL, sample size & consistency
- 22.12 — Detecting fake smart money: insiders, dev alts, bundles, bait wallets & cooked PnL
- 22.13 — KOL wallets: matching public calls to on-chain behaviour
- 22.14 — Bots vs humans: MEV, snipers & arbitrage wallets you shouldn't copy
- 22.15 — Wallet clustering: linking alt wallets through funding sources
- 22.16 — Organising a watchlist: tiers, tags & review cycles
- Part summary · Quick-reference card

---

## 22.9 — Where to find wallets: leaderboards, top-trader lists & early buyers

**Level:** 🟡 Intermediate

**What it is**
- The **sourcing** stage of wallet tracking: building a long list of *candidate* addresses before any vetting. Nothing you find here is "smart" yet. Treat it as a list of suspects.
- Sources fall into three families: **ranked lists** (leaderboards and smart-money tags in terminals and analytics tools), **token-level lists** (the top traders, top holders and earliest buyers of one specific coin), and **graph-based discovery** (following funding flows, counterparties and co-occurrence outwards from wallets you already trust).
- Every source has a built-in bias. Leaderboards favour recent luck and high-variance styles. Top-trader tabs on a single token favour insiders and bundles. Early-buyer lists favour snipers. Social "wallet drops" favour whoever *wants* to be followed.
- Sourcing quality matters more than vetting effort. If 90% of your candidates come from one crowded public leaderboard, even perfect vetting leaves you with a crowded, heavily baited list.
- A typical funnel (heuristic): hundreds of raw addresses, then tens that survive quick filters, then a handful that pass full vetting (→ 22.11). Rejecting 90–95% of candidates is normal, not a sign you are doing it wrong.

**What it's used for**
- Producing the raw material for the reverse-engineering method (→ 22.10) and, after vetting, for your watchlist (→ 22.16).
- Diversifying across archetypes (curve traders, swing traders, conviction holders → 22.3) so you don't end up with 30 copies of the same sniper style.
- Finding wallets *before* they become popular. The earlier you find a genuinely good wallet, the less crowded and less baited it is.
- Mapping bad actors. The same sources surface serial deployers, bundlers and KOL dump wallets for your blacklist.
- Refreshing a decaying list (→ 22.29) with new candidates on a regular cycle.

**How to use it — source by source**
1. **Terminal smart-money and KOL tags** (GMGN, Axiom, Photon, BullX ⏳). Open the smart-money or KOL feeds and note addresses that keep reappearing. Treat the tag as a *nomination*, never a verdict, because tag criteria are proprietary and change without notice.
2. **Token "Top traders" tabs** (DexScreener, Birdeye, GMGN ⏳). On a coin that ran, sort by realised profit. Expect the top rows to be the dev cluster, bundle wallets and snipers. The interesting candidates are usually further down, with moderate entries and real sells.
3. **Early-buyer panels.** Some terminals list a token's first N buyers with their status (still holding, partly sold, sold) ⏳. This is a fast start, but you still have to strip out dev, bundle and bot wallets (→ 22.10).
4. **Wallet-level leaderboards** (Birdeye, GMGN, Cielo, Kolscan-style KOL boards ⏳; check which of these each tool currently offers). Use the longest window available (30 days or more) rather than 1 or 7 days, and copy down the *addresses*, not the PnL figures.
5. **Analytics labels** (Arkham entities, Nansen smart-money cohorts ⏳). These tend to be stronger for funds, market makers and large EVM wallets than for small Solana meme traders, and coverage depends on your plan ⏳.
6. **Community dashboards** (Dune, Flipside ⏳). Public queries that rank meme traders by profit. Read the SQL before trusting the ranking, because many count tokens received by transfer as zero-cost buys (→ 22.12).
7. **Your own trade history.** Look for wallets that were consistently ahead of you, or on the other side of your trades, in tokens you traded. Your own counterparties are a free source that almost nobody else is mining.
8. **Co-occurrence.** Take a wallet you have already vetted and look at who else bought the same tokens at similar times across several trades. Repeated co-occurrence can reveal a peer, or a cluster run by one person (→ 22.15).
9. **Funding trails.** Follow outgoing SOL/ETH from a vetted main wallet to see whether it funds fresh trading wallets (→ 22.15). This is about behaviour, not identity.
10. **Social "wallet drops"** (X threads, Telegram "alpha" channels, paid wallet lists). Lowest quality. Assume any wallet posted publicly is crowded or bait until it proves otherwise (→ 22.12, 22.22).
11. **Log every candidate before vetting** with source, date found and the reason you noted it. Later you can measure which sources produce wallets that actually survive vetting.

**Why it's good**
- Several independent sources stop one tool's opaque scoring, or one promoter's agenda, from shaping your whole list.
- Token-level and early-buyer sources are behaviour-first. They show who actually got in, not who is being marketed.
- Your own history and co-occurrence produce candidates that very few other people are tracking, so they are less crowded.
- Logging the source creates a feedback loop: you can drop sources that never produce survivors, which most copy-traders never bother to do.

**Why it's bad / risks / limitations**
- Leaderboards are survivorship-biased by construction. They show the winners of a lottery that thousands of wallets entered, not proof of skill (→ 18.1, 22.8).
- Short-window leaderboards (24 hours, 7 days) are dominated by a single lucky trade or a single insider win.
- Leaderboard rank is itself a target. Some operators farm stats specifically to appear there (→ 22.12).
- Public lists are crowded. If thousands of people track a wallet, its buys move the price on their own, and its owner knows it (→ 22.19, 22.22).
- Paid "private" wallet lists are often scraped from public leaderboards, already stale, or seeded with bait wallets, and you cannot verify what you're buying.
- Fake tracker sites and Telegram bots that ask you to "connect wallet" to view smart-money lists can be drainers (→ 2.10, 2.11). Use only tools you have verified, and never sign anything just to *view* data.
- Coverage differs by chain. Solana meme coverage is generally deeper than coverage of smaller EVM chains, and labels on new chains are thin ⏳.

**Expert notes**
- Rank sources by **"how hard is it to appear here through marketing?"** Early buyers of runners and your own counterparties are hard to game. Social drops are the easiest.
- **Read leaderboards from the middle.** Wallets ranked around 50–200 on a 30-day board, with moderate PnL and many tokens, are often better candidates than the top 10, which tend to be outliers or insiders.
- Deliberately look for **boring profiles**: steady realised gains, ordinary sizes, visible losses. Spectacular profiles attract followers and fakers alike.
- A wallet found by **two unrelated sources** (for example, an early buyer of two runners *and* on a 30-day board) deserves vetting priority.
- Run a separate **blacklist intake** from the same sources. The top rows of top-trader tabs often belong to dev and bundle clusters you'll want to recognise in future launches.
- Prefer sources that let you **export raw addresses**. Copying from screenshots introduces typos and tempts you to trust the numbers on the screenshot.
- Beware **look-alike vanity addresses**. Scammers can generate addresses with the same first and last characters as a famous wallet (the address-poisoning trick, → 2.11). Always compare the full address.

**Worked example (hypothetical)**
- You set aside two hours for sourcing. From a terminal's 30-day smart-money feed you note 25 addresses. From the top-trader tabs of 6 recent runners you note 60. From a KOL board you note 10. From co-occurrence with your three existing Tier 1 wallets you note 12.
- After removing duplicates and obvious bots (hundreds of trades a day), 71 remain. Six appear in two sources, so you flag them for priority vetting.
- Of the 25 from the smart-money feed, quick checks show 9 have traded fewer than 20 tokens and 5 made most of their profit from one creation-slot buy. They drop out early.
- Three months later, your source log shows that most surviving Tier 1 wallets came from co-occurrence and early-buyer lists, and the social-drop source produced none. You stop using it.

**Related:** → 22.5 Tool overview · → 22.10 Early buyers of runners · → 22.11 Vetting · → 22.12 Fake smart money · → 6.14 Smart-money tools · → 18.17 Discovery tracking · → 18.18 Watchlists & fake wallets

---

## 22.10 — Reverse-engineering winners: pulling the early buyers of past runners

**Level:** 🟡 Intermediate (the SQL/Python parts are 🟠 Advanced)

**What it is**
- A repeatable method: pick tokens that became big, list who bought them early, strip out every wallet whose early entry came from **privilege or machinery**, and keep the wallets that bought early *by choice, at a price you could also have had*.
- The aim is **recurrence**. One early buy in one runner is luck. The same wallet buying early in several unrelated runners, at copyable prices, is a candidate for skill.
- It expands step 1 of 18.17 into a full workflow, including the exclusion filters and a base-rate (control) check that most guides skip.
- **"Early" is defined by market cap, not clock time.** For example: a buy below 10% of the token's eventual peak market cap. A definition like "the first 60 seconds" mostly selects bots and insiders.
- The method needs a **control group**: early buyers of tokens that *died*. Without it you cannot tell a skilled picker from a wallet that simply buys everything.

**What it's used for**
- Sourcing high-quality candidates (→ 22.9) that rarely appear on public lists.
- Learning what genuine early entries looked like (market cap, curve %, time after launch) so you can calibrate your own entry rules (→ 18.9).
- Building a blacklist of deployers, bundlers and insider clusters that keep appearing in runners.
- Back-testing your current list: did the wallets you already track buy early in last month's runners? If not, your list may be stale (→ 22.29).

**How to use it — step by step**
1. **Choose the runner set.** Take 10–30 tokens from the last 30–90 days that reached a meaningful peak (for example $5M+, or 50×+ from launch) on the chain you trade. Mix launchpads and narratives so that one group's launches don't dominate the sample.
2. **Choose a control set** of similar size: tokens launched in the same period on the same launchpads that reached a modest early market cap (for example, graduated or touched $100k–$300k) and then died.
3. **Define the early window for each token** by market cap: for example, "bought while market cap was below 10% of peak, and below a ceiling such as $500k". Record each token's creation slot or block.
4. **Pull every buy in that window**: wallet, slot/block, timestamp, amount in SOL/ETH, market cap at the time, and transaction signature. Sources include terminal early-buyer panels ⏳, explorer DeFi-activity exports ⏳, indexed APIs such as Helius, Birdeye or Bitquery ⏳ (→ 10.10), or Dune's decoded DEX-trade tables (sketch below).
5. **Remove infrastructure addresses**: pool and vault accounts, bonding-curve accounts, aggregator and router programs, launchpad and terminal fee wallets, and CEX hot wallets. These are not traders.
6. **Remove the dev.** That means the deployer/creator, the fee payer of the creation transaction, and any wallet the deployer funded in the days before launch (→ 17.12). Also remove wallets that later send tokens or SOL back to the deployer.
7. **Remove bundles.** Exclude wallets whose buy was in the same transaction or Jito bundle as token creation, or in the creation slot with identical or patterned sizes, or funded from one source minutes before launch (→ 10.7, 17.10). Remove the **whole funding cluster**, not just the wallets you happened to see.
8. **Remove sniper bots.** Exclude creation-slot and first-1–2-slot buyers that do this across hundreds of tokens a day, pay high priority fees or tips, and auto-sell within seconds or minutes (→ 22.14). A human cannot copy a block-zero entry.
9. **Remove insiders.** Exclude wallets that got tokens by **transfer** rather than swap, wallets funded by the dev's or team's cluster, wallets labelled as team/presale/KOL allocation, and wallets that repeatedly buy minutes before a public catalyst such as a KOL post or listing announcement (→ 22.13, 17.11).
10. **Remove MEV and arbitrage wallets.** Sandwich bots buy just before and sell just after a victim in the same slot. Arbitrage wallets touch several pools in one transaction (→ 10.6, 22.14).
11. **Remove volume-bot and wash wallets**: many small, balanced buys and sells in one token, near break-even, often funded together (→ 10.13, 17.14).
12. **Apply the "could I have got this?" filter** to what is left. The entry should be outside the first few slots, at a market cap you could realistically have bought, at a size the liquidity could absorb, and acquired by swap.
13. **Count recurrence.** For each surviving wallet, count how many runners it bought early. Keep wallets with at least 2–3 runner appearances (heuristic; it depends on the size of your set).
14. **Run the control check.** Count how many control tokens the same wallet bought early. A wallet early in 4 of 20 runners but also in 60 of 70 control tokens is a spray-and-pray buyer, not a picker. Compare the rate in runners with the rate in controls (code below).
15. **Check exits, not just entries.** Did it sell into strength and realise profit, or ride the runner back down? Early entry with no exits is not a strategy worth copying. In the control set, a wallet that bought early *and sold for a profit before the death* is a skilled curve trader, not a failure.
16. **Cluster-check the survivors** (→ 22.15). If five surviving wallets share a funder, they are one candidate, not five, and possibly an insider group.
17. **Pass the shortlist to full vetting** (→ 22.11) and record the runner and control counts in your watchlist notes (→ 22.16).

A rough starting point for step 4 on Solana (⏳ Dune table and column names change; check the current schema, and note that bonding-curve trades may sit in launchpad-specific tables rather than the general DEX table):

```sql
-- Sketch: early buyers of one token in its first 6 hours, skipping the first 2 slots.
-- Time is only a proxy; join market-cap data separately to apply the market-cap window.
WITH t0 AS (
  SELECT MIN(block_slot) AS s0, MIN(block_time) AS first_time
  FROM dex_solana.trades
  WHERE token_bought_mint_address = '{{mint}}'
)
SELECT tr.trader_id,
       MIN(tr.block_time) AS first_buy,
       MIN(tr.block_slot) - MIN(t0.s0) AS slots_after_first_trade,
       SUM(tr.amount_usd) AS usd_in,
       COUNT(*) AS buys
FROM dex_solana.trades tr CROSS JOIN t0
WHERE tr.token_bought_mint_address = '{{mint}}'
  AND tr.block_time < t0.first_time + INTERVAL '6' HOUR
  AND tr.block_slot > t0.s0 + 2
GROUP BY tr.trader_id
ORDER BY first_buy
```

A recurrence-and-lift counter for steps 13–14 (input: one CSV per token, already filtered by steps 5–12, with a `wallet` column):

```python
import csv, glob, collections
def load(pattern):
    files = glob.glob(pattern)
    hits = collections.Counter()
    for path in files:
        with open(path) as f:
            hits.update({row["wallet"] for row in csv.DictReader(f)})
    return hits, len(files)

runners, n_r = load("runners/*.csv")
controls, n_c = load("controls/*.csv")
for w, r in runners.most_common():
    if r < 2:
        break
    c = controls.get(w, 0)
    lift = (r / n_r) / ((c + 1) / (n_c + 1))   # +1 smoothing so zero controls doesn't divide by zero
    print(f"{w[:4]}…{w[-4:]}  runners {r}/{n_r}  controls {c}/{n_c}  lift {lift:.1f}x")
```

**Why it's good**
- It starts from **outcomes** (what actually ran) rather than from anyone's marketing, so it is much harder to game than a leaderboard.
- The exclusion steps double as forensic training. After a few rounds you'll recognise dev, bundle and bot wallets on sight in new launches (→ Section 17).
- The control set protects you from the most common error in wallet hunting: mistaking a wallet that buys everything for a wallet that picks well.
- It surfaces wallets that public tools haven't tagged yet, which are less crowded and less likely to be bait.
- The same data shows you realistic entry and exit points for your own rules, not just whom to follow.

**Why it's bad / risks / limitations**
- It is labour-intensive. Pulling and cleaning a few thousand early buys across 40–60 tokens can take hours, and paginating raw RPC data back to creation is slow (→ 10.7).
- **Hindsight bias**: you chose the runners after the fact. A wallet that looks prescient across 20 runners may just be very active. The control set reduces this but doesn't remove it.
- Exclusion filters are imperfect in both directions. Independent snipers also land in early slots (false positives), and careful insiders use aged wallets and CEX funding to look independent (false negatives).
- Small numbers mislead. Two appearances among 20 runners can be chance for a wallet that buys 100 tokens a day.
- Regimes change. Last quarter's runners may come from a different launchpad, chain or meta, and the wallets that won then may not win now (→ 18.21).
- Recurrence can reveal a **cabal rather than skill**: a group that launches and pumps its own tokens will appear early in "its" runners every time. Check whether runners share deployer funding before calling a wallet skilled.
- You are building behavioural profiles of real people's wallets. Keep it to behaviour and don't try to identify them (→ 22.31).

**Expert notes**
- **Weight entry quality**, not just presence: score each appearance by entry market cap relative to the peak and by the realised exit multiple.
- **Build two lists, entry and exit.** Wallets that consistently *sell near the top* are rarer and often more useful (as exit signals) than wallets that happen to buy early.
- **Mid-window recurrence is the most copyable.** A wallet that keeps buying runners at $200k–$1M is more useful to a manual trader than one that keeps buying at $10k, because you can actually get its price.
- **Collapse runners by deployer.** If four runners share a deployer or funding cluster, treat them as one data point, or you'll mistake the group's own wallets for skilled pickers.
- **Repeat monthly and track recurrence across months.** A wallet that recurs in three separate monthly batches is far more convincing than one that recurs three times in one hot week.
- **Use the dropped wallets.** Your exclusion lists (deployers, bundle funders, insider clusters) are a ready-made blacklist (→ 22.16).
- **Watch what the dev cluster does with the profits.** Deployer clusters often fund the next launch from the last one's proceeds, which lets you spot their next token early, defensively.
- **Check acquisition first.** Before any other filter, drop anything acquired by transfer. It removes a surprising share of "top traders" in one pass.

**Worked example (hypothetical)**
- You pick 20 Solana runners from the last 60 days (peaks $6M–$80M) and 60 control tokens that graduated and then died in the same period.
- Pulling buys below 10% of peak market cap (capped at $500k) gives 2,400 wallet–token pairs for runners and 5,100 for controls.
- Exclusions remove 310 infrastructure and fee addresses, 180 dev and dev-funded wallets, 420 bundle wallets, 650 sniper-bot appearances, 90 transfer-in recipients and 140 MEV, arbitrage and volume-bot wallets.
- Of what remains, 14 wallets appear in 3 or more runners. Eight of those also appear in over half the controls with no profitable exits, so they are spray buyers. Six show a lift of 5× or more.
- Clustering shows two of the six share a funder that also funded the deployer of three runners. They move to the blacklist. Four wallets go to full vetting (→ 22.11), and two eventually join your Tier 2 list.

**Related:** → 18.17 Smart-money discovery · → 10.7 Bundle forensics · → 17.10 Bundle detection · → 17.11 Sniper & insider supply · → 17.12 Dev wallet forensics · → 22.14 Bots vs humans · → 22.15 Clustering · → 10.9 On-chain analytics

---

## 22.11 — Vetting a wallet: realised vs unrealised PnL, sample size & consistency

**Level:** 🟡 Intermediate

**What it is**
- The process of turning a candidate address into a verdict, using its *whole* history rather than the headline numbers on a profile card (→ 22.6).
- **Realised PnL** is profit locked in by actual sells: proceeds of tokens sold, minus what those tokens cost, minus fees. **Unrealised PnL** is the paper value of what the wallet still holds at the current quoted price, which it may never be able to sell at.
- **Sample size** means the number of *independent decisions* in the record (distinct tokens, spread over distinct weeks), not the number of transactions. Fifty buys of one token is one decision.
- **Consistency** means whether profit is spread across many trades and many weeks, or comes from one trade, one week or one narrative.
- Vetting answers three separate questions, and a wallet must pass all three: **Is the record real?** (→ 22.12) **Is it skill rather than luck?** (this topic) **Can *I* copy it?** (speed, size, entry market cap → 22.14, 22.19)

**What it's used for**
- Deciding whether a candidate from 22.9 or 22.10 goes on the watchlist, which tier it gets, or whether it is rejected (→ 22.16).
- Giving each wallet a written, testable reason for being on the list, so later reviews compare evidence with a hypothesis instead of with a feeling.
- Re-vetting existing wallets on a schedule to catch decay (→ 22.29).
- Calibrating your trust in commercial "smart money" tags: vet a few tagged wallets yourself and see how many would pass.

**How to use it**
1. **Pull at least 60–90 days of history**, ideally longer, from a wallet profile tool (GMGN, Birdeye, Cielo ⏳) *and* from raw trade data for spot checks (explorer, indexed API → 10.10).
2. **Rebuild positions per token**: every buy, sell, transfer in and transfer out. Do it by hand for at least the 5 most profitable tokens and 5 random ones, because tool summaries can mislead (→ 22.12).
3. **Calculate realised PnL net of fees** in the base asset (SOL or ETH) as well as in USD. If the base asset rallied in the period, USD PnL flatters every wallet that held it.
4. **Mark dead bags to zero.** Tokens still held whose liquidity has collapsed are realised losses in all but name. Treat them as losses when you score the wallet.
5. **Check how much of total PnL is realised.** A wallet whose "profit" is mostly unrealised in thin tokens has not proven it can get out (→ 10.4 price impact).
6. **Measure profit concentration.** What share of realised profit came from the single best trade, and from the top 3? Then recalculate PnL with the top 1 and top 3 trades removed. If it turns negative, the record is one lucky (or privileged) hit.
7. **Measure consistency over time.** Split the history into weeks and count how many weeks were net profitable. Look at the last 30 days separately from the rest.
8. **Look at win rate together with payoff.** A 35% win rate with average wins 4× average losses is strong. A 90% win rate usually means losers are being held, hidden or moved, not that the wallet never loses.
9. **Profile entries and exits**: median entry market cap, share of entries in the first 1–2 slots after creation, median hold time, and how it exits (ladders, full exits, rides to zero).
10. **Check acquisition type.** What share of profit came from tokens received by transfer rather than bought? Those are allocations, not trades.
11. **Check copyability.** Compare its median buy size and entry market cap with the pool liquidity at the time, and with your own intended size and reaction time.
12. **Check funding and cluster** (→ 22.15): where its first funds came from, and whether it shares funders with deployers or with other "smart" wallets.
13. **Check crowding**: whether it appears on public smart-money lists and whether small buyers pile in right after its buys (→ 22.12 follower-impact test).
14. **Score it against the checklist below**, write a one-line thesis ("mid-cap swing trader, sells into strength, independent funding"), and set a review date.

**Vetting checklist — pass/fail thresholds (⚠️ all thresholds are heuristics, not rules)**
These numbers are starting points for a manual trader on Solana memes. Adjust them for your chain, style and the market regime, and treat a borderline wallet as "Caution", not "Pass". No single row decides the verdict.

| # | Metric | Why it matters | ✅ Pass (heuristic) | ⚠️ Caution | ❌ Fail (heuristic) |
|---|---|---|---|---|---|
| 1 | Active history | Short records are anecdotes | ≥ 60 days of active trading | 30–60 days | < 30 days |
| 2 | Distinct tokens traded (window) | Sample size of decisions | ≥ 50 | 25–49 | < 25 |
| 3 | Active weeks | Spreads luck across time | Trades in ≥ 8 of last 12 weeks | 5–7 weeks | ≤ 4 weeks |
| 4 | Net realised PnL in SOL/ETH, after fees | Real, base-asset profit | Clearly positive | Positive in USD only, or near zero in SOL | Negative |
| 5 | Realised share of total PnL | Has it proven it can exit? | ≥ 70% realised | 40–70% | < 40% (mostly paper) |
| 6 | Top-1 trade share of realised profit | One-hit wonders | < 25% | 25–50% | > 50% |
| 7 | Top-3 trades share of realised profit | Concentration | < 50% | 50–75% | > 75% |
| 8 | PnL with top 3 trades removed | Robustness | Still positive | Around break-even | Negative |
| 9 | Profitable weeks | Consistency | ≥ 60% of active weeks | 40–60% | < 40% |
| 10 | Win rate *with* payoff ratio | Skill shape | 25–70% win rate and avg win ≥ 2× avg loss | > 80% win rate (check for hidden losers) | > 90% with dead bags held, or < 20% with no fat-tail winners |
| 11 | Largest realised loss | Risk control | ≤ ~2–3× its median position | One loss erased 30–50% of period profit | One loss erased > 50% of period profit |
| 12 | Entries in creation slot / first 2 slots | Sniper or insider? | < 10% of tokens | 10–30% | > 30% |
| 13 | Profit from transfer-in acquisitions | Allocations, not trades | < 5% of profit | 5–20% | > 20% |
| 14 | Median hold time | Can a human follow? | ≥ 10 minutes | 1–10 minutes | < 1 minute |
| 15 | Trades per day (median) | Bot signature | < 30 | 30–100 | > 100 |
| 16 | Median entry market cap | Can you get its price? | Inside the range you can execute | Mostly sub-$30k curve entries | Mostly creation-block entries |
| 17 | Its median buy vs pool liquidity | Copyable size | < 2% of liquidity | 2–10% | > 10% (its own buy moves price) |
| 18 | Funding source | Independence | Aged main wallet, or CEX withdrawal long ago | Unknown or multi-hop | Shared with deployers or other "smart" wallets |
| 19 | Last 30 days vs earlier history | Decay or takeover | Similar style and results | Weaker but same style | Abrupt change in style, size or funding |
| 20 | Crowding | Bait and latency risk | Not on public lists; price steady after its buys | On one public board | Heavily promoted; small buyers spike after its buys and its cluster sells into them |

**Why it's good**
- It replaces "this wallet made $2M" with evidence you can actually check, which is the difference between research and following a rumour.
- Realised-and-net-of-fees accounting removes the most common illusions (paper profits, zero-cost allocations, USD drift) in one pass.
- Concentration and consistency checks are cheap and catch most lucky and insider records without any advanced forensics.
- Writing a thesis and review date turns your watchlist into a set of testable hypotheses you can drop when they fail.
- The same checklist works on *you*. Running it on your own wallet is a sobering way to measure whether you have an edge (→ 8.15, 22.24).

**Why it's bad / risks / limitations**
- It takes time. A thorough vet of one wallet, with hand-rebuilt positions, can take 30–60 minutes. You can only properly vet a handful per week.
- Tool PnL methods differ: average cost vs first-in-first-out, whether fees are included, how transfers and closed accounts are treated, and whether open positions count ⏳. Two tools can show the same wallet very differently.
- **Statistical noise is large.** With 50 trades and an observed 50% win rate, a rough 95% confidence range for the true win rate is about 36–64%. Small samples cannot separate a good trader from a lucky one.
- Meme returns are **fat-tailed**: one 50× trade can outweigh a hundred small losses. That makes means misleading and makes even honest records look more concentrated than in other markets.
- Trades are not independent. Twenty buys in the same narrative on the same day are closer to one bet than twenty.
- Passing the checklist does not mean the wallet will keep winning. You found it *because* it looked good, so some regression towards average is expected (→ 22.29).
- Market regime dominates. In a hot meme season most active wallets pass. In a cold one, genuinely skilled wallets can fail several rows (→ 7.4).

**Expert notes**
- **Median beats mean** for every metric describing the trades you would copy: entry market cap, hold time, return per trade. Means are dominated by outliers.
- **Bootstrap the record.** Resample its trades with replacement a few thousand times and see how often total PnL is positive. If it is only positive in, say, 60% of resamples, the "edge" is fragile.
- **Benchmark it.** Compare the wallet's returns with simple baselines over the same period: holding SOL, or a naive "buy every graduate at $X and sell at 2× or −50%" rule. Beating a rising tide is not skill.
- **Fees are a real cost.** Many Telegram bots and terminals charge a fee per trade (commonly around 1% ⏳), on top of priority fees and tips. A wallet doing hundreds of small trades can be gross-positive and net-negative.
- **Separate entry skill from exit skill.** Some wallets pick well and exit badly. Some are average pickers with excellent exits. Know which one you're copying, because you'll copy their weakness too.
- **Weight recent data, but not too much.** A useful rule is "the last 30 days must not contradict the 90-day story". A sudden change needs explaining before it earns or loses a tier.
- **Look at the losses closely.** How a wallet loses (small, quick cuts versus big round-trips) tells you more about repeatability than how it wins.
- **Size relative to its own bankroll.** A $500 buy from a wallet that usually buys $5,000 is a test or a lottery ticket, not conviction. Note each wallet's normal size band so alerts can be read in context (→ 22.16).
- **Check the denominator in tools.** "Win rate" may be per token, per sell or per closed position, depending on the tool ⏳. Recalculate it per token yourself before comparing wallets.

**Worked example (hypothetical)**
- **Wallet A** (`9fQe…Lm2P`): 74 days, 118 tokens, +210 SOL realised net of fees, 81% of PnL realised. Top trade is 18% of profit and top 3 are 39%. With the top 3 removed it is still +128 SOL. Profitable in 9 of 11 weeks. Win rate 41%, average win 3.1× average loss. Median entry $340k, median hold 3.5 hours, 4% creation-slot entries, funded from a CEX 11 months ago. **Verdict: Pass, Tier 2 candidate**, thesis "mid-cap swing trader with good exits".
- **Wallet B** (`3kVd…Wx8T`): the profile card shows +$1.4M and an 88% win rate. Rebuilt: 21 days, 31 tokens, 64% of profit from one token bought in the creation slot, and 22 dead bags still held that the tool didn't count as losses.
- Marking B's dead bags to zero cuts its win rate to 45%. Removing the top trade turns realised PnL negative. **Verdict: Fail** (rows 1, 2, 6, 8, 10 and 12), then hand it to 22.12 checks to see whether it's an insider or a farmed record.
- **Wallet C** (`5pNr…Ty7Q`): genuinely profitable over 120 days, but median hold is 25 seconds and it averages 400 trades a day. **Verdict: real but uncopyable.** It goes on a "bots" reference list (→ 22.14), not on the watchlist.

**Related:** → 22.6 Reading a wallet profile · → 22.12 Fake smart money · → 22.25 Wallet-scoring model · → 22.29 Wallet decay · → 8.15 Expected value & win-rate math · → 18.18 Watchlists · → 10.4 Price impact

---

## 22.12 — Detecting fake smart money: insiders, dev alts, bundles, bait wallets & cooked PnL

**Level:** 🟡 Intermediate → 🟠 Advanced

**What it is**
- "Fake smart money" is any wallet whose impressive record comes from something **other than repeatable, copyable trading skill**. 18.18 lists the main families. This topic is the full catalogue: *how* each fake is produced, what it inflates, and a concrete test to catch it.
- Fakes fall into five groups:
  - **Privileged entries**: the profit is real, but it came from access you will never have.
  - **Accounting artefacts**: the profit isn't really there. The numbers are wrong because of how tools measure them.
  - **Manufactured trades**: the trades happened, but they were staged between wallets the same person controls.
  - **Selection and presentation**: the record is real but cherry-picked, cropped, impersonated or invented.
  - **Follower farming**: the record may once have been genuine, but the wallet now earns money *from the people copying it*.
- The incentive is simple. Wallet PnL is public and tracked by thousands of copy bots, so a convincing record **is an asset**. It brings followers, and followers are exit liquidity, paid-group subscribers or marks for paid promotions.
- The core defensive question from 18.18 still applies to every trade in a record: **"Could I have got this trade, at this price, at this time, with information that was public?"** If not, it doesn't count as skill.
- A fake is rarely a single trick. Real fakes usually stack several: a bundle-made headline win, hidden losers, a farmed win rate and a promotional screenshot.

**What it's used for**
- Rejecting candidates before they reach your list, and catching listed wallets that turn bad (→ 22.16, 22.29).
- Building a blacklist of operators, whose appearance in a new token is a fast reject (→ 18.8).
- Understanding *who profits* when a "smart wallet" buys, so you can avoid being the one who pays (→ 22.22).
- Judging whether a commercial "smart money" tag or a public leaderboard can be trusted, by testing a sample of tagged wallets yourself.

**How to use it — the detection workflow**
1. **Get the full address.** If a promoter won't give it, or only shares a screenshot, stop. That is already the answer.
2. **Ignore the profile card. Rebuild the record from raw trades** for its 5 most profitable tokens and 5 random tokens (→ 22.11 step 2).
3. **For each top token, establish four facts**: how it was acquired (swap or transfer), how many slots after creation it bought, whether it bought before or after the first *public* catalyst, and how its funding relates to the deployer.
4. **Recalculate net realised PnL in SOL/ETH** after fees, with dead bags marked to zero and unrealised value capped at what the pool could actually absorb.
5. **List every token transfer *out*** that had no matching sell. Where did those tokens go, and were they losers?
6. **Map its siblings** (→ 22.15): which other wallets did its funder create, and what do *their* records look like?
7. **Check the counterparties of its best sells**: who bought the tokens it sold? Linked wallets mean self-dealing. Many brand-new small wallets mean it sold to followers.
8. **Run the follower-impact test** on its last 10–20 buys (detail below).
9. **Read the timeline**: dormant gaps, changes in funding source, changes in size or style, and the date it first appeared on public lists.
10. **Give a verdict**: *genuine & copyable*, *genuine but uncopyable* (insider/bot), *distorted* (accounting artefacts), *fake* (manufactured or presented) or *bait* (farming followers). Whitelist, reference-list or blacklist accordingly.
11. **Blacklist the cluster, not just the wallet.** Add the funder and the linked sibling wallets too.
12. **Re-run the checks whenever behaviour changes.** A wallet that passed six months ago can be sold, compromised or turned into bait (→ 22.29).

**The follower-impact test (detail)**
- For each recent buy by the tracked wallet, compare the 10 minutes *before* its buy with the 10 minutes *after*: count new unique buyers, their typical size, and the price move.
- Then check who sold in the 5–30 minutes after that, and at what price. Pay particular attention to wallets that bought *before* the tracked wallet.
- A genuine, lightly followed wallet shows little change in buyers right after its buy. A crowded wallet shows a burst of small buyers (copiers). A **bait** wallet shows that burst *plus* earlier, linked wallets selling into it.
- Repeat over 10–20 buys. One coincidence proves nothing, but a pattern repeated in most buys is very strong evidence.

**The fakery catalogue — how each fake is made, its tell, and the test**

*A. Privileged entries (real profit, uncopyable)*
- **Dev alt wallets.** The deployer funds sibling wallets that "buy early" in its own token and sell to the public. *Tell:* wins concentrated in tokens from one deployer or funding cluster. *Test:* trace first funding to the deployer within days of launch, and look for SOL or tokens flowing back to the deployer afterwards (→ 17.12).
- **Bundle wallets.** Wallets bought in the same transaction or Jito bundle as token creation, at near-zero cost basis, so every sale looks like 100×+. *Tell:* creation-slot entries with identical or patterned sizes. *Test:* open the creation transaction and its slot, and look for shared signers, tip transfers and a common funder (→ 10.7, 17.10).
- **Launch-group ("cabal") wallets.** A group coordinates launches across many deployers and buys into each other's tokens early. Every wallet looks skilled because the group decides which tokens get pushed. *Tell:* the same handful of wallets co-occur early across many tokens with different deployers. *Test:* build a co-occurrence count (→ 22.27) and check whether those tokens share funding sources, launch tooling or promotion channels.
- **Tip-off snipers.** Wallets of people told the contract address before it was public. They buy within seconds of creation without a bot's footprint. *Tell:* early entries in many tokens from one deployer, before any public post existed. *Test:* compare buy time with the first public appearance of the address (launchpad feed, X, Telegram).
- **Catalyst insiders.** Wallets that buy minutes before a KOL call, listing announcement or news event (→ 22.13). *Tell:* a tight, repeated lead before public catalysts. *Test:* tabulate buy time minus catalyst time across all its wins. A consistent negative lag is not skill you can copy, and it may raise market-abuse questions in some jurisdictions ⏳ (→ 12.8).
- **Allocation recipients.** KOLs, "marketing" wallets and team members receive tokens free or cheap, then sell. *Tell:* acquisition by transfer, with no SOL/ETH leaving at entry. *Test:* filter acquisitions by type. Profit from transfers is not a trade record (→ 18.18).
- **Presale, whitelist and claim wallets (mostly EVM).** Tokens obtained by claiming from a contract or a private sale at a set price. *Tell:* a "claim" or mint call instead of a swap. *Test:* read the acquisition transaction's method on the explorer (→ 6.4).

*B. Accounting artefacts (the numbers are wrong)*
- **Zero-cost-basis transfers.** Tools that can't see a purchase price treat transferred tokens as free, so selling them looks like pure profit. *Test:* rebuild cost basis by tracing where the tokens came from and what was paid upstream.
- **Hidden losers (never sold).** If a tool counts only *closed* positions, a wallet that never sells its losers shows a near-perfect realised win rate. *Tell:* a long list of held tokens worth almost nothing. *Test:* mark every dead bag to zero and recalculate (→ 22.11 step 4).
- **Losers moved to a burner.** Losing bags are *transferred* to another wallet instead of sold, so the position disappears from some PnL views. *Tell:* token transfers out with no sell, often in tokens that later died. *Test:* follow the transfers; if the destination is linked, count the loss.
- **Profitable dust sells.** The wallet sells a tiny slice of a position at a small profit early, then rides the rest to zero. Depending on the tool, this can register as a "win" ⏳. *Test:* calculate win/loss per token across the whole position, not per sell.
- **Window cherry-picking.** The promoter shows the 7-day view after a hot week, or the 30-day view that starts just after a disaster. *Test:* insist on 30-day, 90-day and all-time views, and look at the weekly breakdown.
- **USD drift.** If SOL or ETH rose strongly, a wallet's USD PnL rises even if its meme trades lost money in SOL terms. *Test:* recalculate in the base asset.
- **Unrealised value in illiquid tokens.** A huge bag of a token with a tiny pool is marked at the last trade price. *Tell:* the bag is worth more than the whole pool's liquidity. *Test:* estimate what selling would actually return using price-impact maths (→ 10.4). The real value is often a fraction of the displayed figure.
- **Fees ignored.** Gross PnL excludes priority fees, Jito tips, terminal/bot fees and account rent. High-frequency wallets can be gross-positive and net-negative. *Test:* sum all SOL/ETH spent on fees over the period.
- **Pricing glitches.** New tokens, odd decimals, fake pools or one manipulated trade can give a tool a wildly wrong price, producing absurd PnL. *Test:* check the SOL/ETH actually received in the sell transaction.
- **Split books.** Losses are kept in other wallets, while wins are concentrated in the showcase wallet. *Tell:* the showcase wallet is young and topped up repeatedly by a main wallet. *Test:* review the siblings (→ 22.15).

*C. Manufactured trades (staged between the same person's wallets)*
- **Self-dealing round trips.** The operator launches or dominates a token, buys cheap in the showcase wallet, then has sibling wallets buy higher so the showcase wallet "realises" profit. Across the cluster, the money has just moved from one pocket to another, minus fees. *Tell:* few outside buyers, and linked wallets on the other side of the winning sells. *Test:* check counterparties and funding for the buyers of its winning sells.
- **Thin-pool painting.** A tiny pool is created or dominated, a few trades set a high price, and the bag is marked to that price. *Test:* unique trader count, pool liquidity and the price-impact check (→ 17.14).
- **Wash trading for rank.** Balanced buying and selling between linked wallets inflates volume and trade count, sometimes to climb "top trader" lists. *Tell:* near-zero net position change and break-even trades. *Test:* net flow per wallet and funding links (→ 10.13).
- **Win-rate farming.** Many tiny, quick trades in liquid tokens that capture small gains pad out trade count and win rate, while the real bets are few and large. *Tell:* a bimodal size distribution of hundreds of micro-trades plus a few big ones. *Test:* calculate stats separately for each size band.

*D. Selection and presentation (the record is curated, cropped or invented)*
- **Wallet farms (survivorship by design).** Run 100 wallets with random small bets, then promote the few that got lucky. This is the most underrated fake because every trade in the promoted wallet is real. *Tell:* young wallet, few tokens, a funder with many similar children. *Test:* look at the siblings' records. If most lost, the "star" is just the lottery winner.
- **Screenshot PnL cards.** Terminal PnL cards can be cropped to one trade, chosen from thousands, or edited, and tools that generate fake cards circulate. *Test:* demand the full address and rebuild the trade. Never treat an image as evidence.
- **"My last 10 calls" threads.** Lists of hand-picked winners with no losers. *Test:* the full on-chain history, which can't be curated.
- **Fake or cloned tracker sites and bots.** Sites and Telegram bots that display invented "smart money" stats, sometimes as a front for wallet drainers. *Test:* use only tools you have verified, and never connect a wallet or sign anything just to view data (→ 2.10).
- **Look-alike vanity addresses.** Addresses generated to match the first and last characters of a famous wallet, posted as "the real one". *Test:* compare every character of the address, or copy it from a source you already trust.
- **Bought, aged or re-purposed wallets.** Wallets with long clean histories can change hands, be repurposed by the same owner for a new purpose, or be compromised. *Tell:* dormancy followed by a new funding source and a new style. *Test:* timeline review (step 9).
- **Gamed or mistaken labels.** Crowd-sourced or self-submitted labels and opaque "smart" tags can be wrong or targeted by operators ⏳. *Test:* treat any label as a claim and vet the wallet as if it were unlabelled.

*E. Follower farming (the wallet profits from you)*
- **Bait wallets.** A wallet with a strong public record makes small, visible buys in tokens where linked wallets already hold larger, cheaper positions. Copiers buy, and the hidden wallets sell into them. *Tell:* buys smaller than its usual size, in tokens with earlier linked holders. *Test:* the follower-impact test, and checking whether earlier buyers share its funding.
- **Copy-bot traps.** Because auto-copiers mirror buys instantly, an operator can have a followed wallet buy a minutes-old token from a related deployer, triggering a wave of copy-bot buys that the cluster sells into. On EVM chains the token can even be a honeypot or carry a high sell tax, so copiers can't sell at all (→ 9.4). *Test:* flag buys of very new tokens, check the deployer's links, and run contract safety checks before any copy (→ 6.5).
- **Lead-and-exit split.** The famous lead wallet keeps holding (looking like conviction) while sibling wallets bought at the same time sell into the followers. *Tell:* the lead's position looks static while the token's top holders shrink. *Test:* track the **cluster's net flow**, not the lead wallet alone.
- **Self-front-running.** The wallet buys, waits for its own copy wave, and sells within minutes. Its PnL is genuine, but the profit is coming from its followers. *Tell:* hold times shrank after it became popular, and profits cluster in the minutes after its own buys. *Test:* compare hold times and profit timing before and after it appeared on public lists.
- **Paid "smart money" placements.** A wallet that is paid (in tokens or cash) to buy a token visibly, so that trackers flag "smart money buying". *Tell:* acquisition by transfer or a deposit from the token's team shortly before the buy. *Test:* trace funding in the hours before the buy (→ 22.13).
- **Strategy drift after fame.** A once-genuine trader shifts to monetising followers through calls, paid groups or sponsored buys. *Test:* compare pre-fame and post-fame records separately, and only trust the pre-fame period as evidence of skill.

| Fake method | What it inflates | Fastest tell | Confirming test |
|---|---|---|---|
| Dev alts / bundles | Huge multiples | Creation-slot entries, patterned sizes | Funding trace to deployer; creation-slot review |
| Cabal / tip-off / catalyst insiders | Hit rate on runners | Early in one group's tokens; buys before public info | Co-occurrence; buy time vs first public mention |
| Allocations / claims | Realised PnL | Transfer-in or claim, no SOL/ETH out | Acquisition-type filter |
| Hidden or moved losers | Win rate | Many dead bags; transfers out without sells | Mark to zero; follow transfers |
| USD drift, fees, illiquid marks | Total PnL | Base asset rallied; many trades; giant bag vs tiny pool | Recalculate in SOL net of fees; price impact |
| Self-dealing / wash / painting | Realised PnL, volume rank | Few outside counterparties | Counterparty and funding check |
| Win-rate farming | Win rate, trade count | Bimodal trade sizes | Stats per size band |
| Wallet farms / screenshots / curated threads | Apparent skill | Young wallet, no full address, no losers shown | Sibling review; full rebuild |
| Bait / copy-bot traps / lead-and-exit / self-front-running | Profit taken from followers | Small visible buys; copy-wave then linked selling | Follower-impact test; cluster net flow |

**Why it's good**
- Most fakes collapse under a handful of cheap checks (acquisition type, creation slot, dead bags, concentration, siblings), so a disciplined process catches the majority without expensive tools.
- Understanding how fakes are built changes how you read *every* PnL claim on X and Telegram. You stop asking "how much?" and start asking "how?".
- Catching one operator often exposes a whole cluster and its future launches, which turns a rejection into a long-lived blacklist entry.
- The follower-impact test measures *intent* from behaviour, which is the only reliable way to catch a wallet whose historical record is genuine.

**Why it's bad / risks / limitations**
- Sophisticated operators defeat single checks on purpose: aged wallets, CEX-funded siblings, varied sizes and delays between launch and buy (→ 22.15). You often end up with probabilities, not proof.
- **False positives are real.** Independent snipers share slots with bundles. Busy CEX hot wallets fund thousands of unrelated users. Genuinely good traders are sometimes early because they are fast. Don't blacklist on one weak link.
- Some fakes, especially wallet farms and bait behaviour, can only be seen over weeks of observation. A one-off vet will miss them.
- Tool accounting differences mean you sometimes can't tell a fake from a tool artefact without rebuilding trades by hand, which takes time.
- Calling a specific person a scammer in public based on your analysis carries legal risk (for example defamation in the UK) and ethical risk if you're wrong. Keep conclusions private, or stick to verifiable on-chain facts (→ 22.31).
- Operators read the same guides. Any widely publicised tell eventually gets engineered around, so treat this catalogue as a living list ⏳.

**Expert notes**
- **Fakes stack. So should your tests.** A record that fails one test is "suspicious". A record that fails three independent tests (say, creation-slot wins, transfer-in profit and linked siblings) is effectively proven fake.
- **The best single fake-detector is the follower-impact test**, because it catches the one case vetting cannot: a wallet with a genuine past that is now farming its audience.
- **Net out the cluster.** For suspected self-dealing, add up realised PnL across all linked wallets. If the cluster nets roughly zero (or a loss after fees) while the showcase wallet shows big profits, you've found staging.
- **Ask what the record is *for*.** Genuine skilled traders often avoid attention, rotate wallets and never post PnL. A wallet whose record is heavily promoted has a reason to be promoted. Find it.
- **Measure "profit from strangers".** For a wallet's winning sells, estimate what share of the buyers were small, fresh wallets that bought within minutes of the wallet's own buy alert. A high share means its edge *is* its followers.
- **Date the fame.** Find when the wallet first appeared on public boards or tags ⏳, then compare before and after. Many genuine wallets turn into follower farms within weeks of becoming popular.
- **Look at what the operator does with losses.** Honest traders take losses visibly. Fakers manage them: holding forever, transferring out, or keeping them in siblings. Visible, controlled losses are one of the strongest signs of authenticity.
- **Beware "verification" theatre.** A promoter "proving" a wallet is theirs by signing a message only proves control of the wallet. It says nothing about whether the record was earned honestly.
- **Keep a private "how it was faked" log** for each rejected wallet. Over a few months it becomes a map of current operator tactics, and those tactics move with the meta ⏳.

**Worked example (hypothetical)**
- A Telegram channel promotes wallet `4hTa…Zq9R` as "90-day +4,100 SOL, 91% win rate" and sells access to its live alerts.
- **Rebuild:** 46 tokens. The top 4 wins (63% of profit) were creation-slot buys in tokens from two deployers. Both deployers were funded from wallet `Fm2c…8KpD`, which also funded `4hTa…Zq9R` itself three weeks before the first launch. That makes them **dev alts and bundles**.
- **Losers:** 29 tokens held at near-zero value, plus 7 tokens transferred out unsold to `Gw8n…3xVb`, a sibling of the same funder. After marking these as losses, the win rate is 37%, and the realised PnL from trades that were possible for an outsider is −60 SOL.
- **Siblings:** the funder created 38 similar wallets. Thirty-one of them have negative records. The promoted wallet is the **lottery winner** of a wallet farm.
- **Follower impact:** in 12 of its last 15 buys, small-buyer counts jumped 5–10× in the 3 minutes after its buy, and wallets funded by the same funder that had bought 2–20 minutes earlier sold into that spike. That is **bait**.
- **Verdict:** fake (privileged, distorted, farmed and baiting all at once). The wallet, the funder and all 38 siblings go on the blacklist. Any new token where they appear early becomes a fast reject.

**Related:** → 18.18 Fake "smart" wallets · → 22.13 KOL wallets · → 22.15 Clustering · → 22.22 Copy-trade traps · → 10.7 Bundle forensics · → 17.12 Dev wallet forensics · → 17.14 Fake volume · → 9.6 Bundled launches · → 12.8 Market abuse law

---

## 22.13 — KOL wallets: matching public calls to on-chain behaviour

**Level:** 🟡 Intermediate

**What it is**
- **KOL wallets** are wallets belonging to key opinion leaders: X accounts, Telegram callers, streamers and "alpha group" owners who publicly recommend tokens (→ 7.8).
- Matching calls to behaviour means lining up *what a KOL says publicly* (the time, price and wording of each call) against *what their wallets do* (when they bought, at what cost, and when they sold relative to the call).
- KOL wallets come in three kinds: **disclosed** (the KOL publishes the address), **attributed** (a tracking site or community links the address to the KOL ⏳, which can be wrong) and **inferred** (you suspect a link from timing patterns). Your confidence should drop sharply from the first kind to the last.
- A KOL's *public* wallet is not necessarily where their real trading happens. Many KOLs run several wallets, and the public one can be a showcase.
- This is the practical, wallet-level companion to 18.19 (where followers sit in the call chain) and 12.11 (the legal side of promotion).

**What it's used for**
- Deciding whether a KOL's calls are worth *any* attention, by measuring whether followers who act on calls could profit at all.
- Spotting **pre-positioning** (buying before the call) and **dumping into calls** (selling within minutes or hours of posting).
- Identifying paid promotions, which often show up on-chain as allocations received or as a team wallet funding the KOL shortly before the call.
- Using KOL wallets *defensively*: a KOL's sell after a call is one of the clearest exit signals there is if you are holding the same token.
- Separating the rare KOLs who trade their own conviction and hold through their calls from the many who are effectively selling to their audience.

**How to use it**
1. **Build a call log.** For each KOL, record every call: token address, post or message time (to the minute), platform, wording (a firm call, "watching", or a "not financial advice" hedge) and any disclosure of payment or holding.
2. **Link wallets carefully.** Use disclosed addresses first. Use attributed addresses from KOL-tracking boards ⏳ only after checking that their history actually lines up with the KOL's calls. Label inferred wallets as "unconfirmed" in your notes.
3. **For each call, pull the KOL wallet's activity** in that token from 48 hours before the call to 7 days after.
4. **Measure the pre-call lead**: when did the wallet buy relative to the call? Minutes before is normal pre-positioning. Hours or days before at a much lower market cap means followers are buying the KOL's bags.
5. **Measure the cost gap**: the KOL's average cost compared with the price in the first 5–15 minutes after the call, which is roughly where an alert follower gets filled.
6. **Measure call-to-sell time**: the time from the post to the KOL wallet's first sell, and what share of the position was sold within 1 hour, 24 hours and 7 days.
7. **Check the acquisition type.** Tokens received by transfer, or a team wallet sending SOL/ETH to the KOL shortly before the "buy", point to a paid promotion (→ 22.12 paid placements).
8. **Check for linked wallets** (→ 22.15). Fresh wallets funded by the KOL's known wallet that buy early in called tokens are a common way to hide pre-positioning.
9. **Calculate the follower outcome**: if someone bought at the post-call price and followed a simple rule (for example, sell at 2× or −50%, or after 24 hours), what was the average result across all calls? This matters more than the KOL's own PnL.
10. **Score each KOL** (for example: holds through calls / trades its calls / dumps into calls / paid-promo pattern) and set a review date. Remove KOLs whose follower outcome is negative across a decent sample.

**Metrics worth tracking (heuristics, per KOL over 20+ calls)**
- **Median pre-call lead** in minutes, plus the share of calls with a buy more than 1 hour before the post.
- **Median entry gap**: post-call price ÷ KOL average cost. A gap of 3× or more means followers start well behind.
- **Share of position sold within 1 hour of the call.** A high share across many calls is the signature of a dump-into-call pattern.
- **Follower expectancy**: the average result of the simple follower rule in step 9.
- **Transfer-in share**: the share of called tokens where the KOL received tokens by transfer.
- **Disclosure rate**: the share of calls with a clear holding or payment disclosure.

**Why it's good**
- It replaces reputation with measurement. A KOL with 300k followers and a negative follower expectancy is simply a cost.
- KOL sells are among the most useful *exit* signals for tokens you already hold, because KOLs often know when their promotion is ending.
- It reveals paid promotions that aren't disclosed, which is useful defensively and relevant to UK disclosure rules (→ 12.11).
- It identifies the occasional KOL whose on-chain behaviour matches their words: buying before calls at sensible sizes, holding through them and taking profit gradually. Those are worth watching.

**Why it's bad / risks / limitations**
- **Attribution can be wrong.** Wallets on KOL boards are sometimes mislabelled, out of date or deliberately planted ⏳. Building conclusions on a wrongly attributed wallet is unfair and can be defamatory if published.
- KOLs know they are watched. Many keep a "clean" public wallet for show and trade from unlabelled wallets, so the public wallet can look honest while the real activity happens elsewhere.
- Call timestamps are messy. Posts get edited or deleted, Telegram groups post in tiers (paid members first, public channel later), and screenshots can be faked.
- A KOL who sells soon after a call isn't automatically dishonest. Taking profit is legitimate if it's disclosed. The problem is *undisclosed* selling into one's own promotion.
- Even a perfectly honest KOL puts followers at a structural disadvantage: by the time a call is public, the KOL and faster bots are ahead (→ 18.19, 22.19).
- Calls aimed at paid tiers first make the public call the last stage of the chain. Free-channel followers are often the exit liquidity for paid-group members.

**Expert notes**
- **Follower expectancy is the only metric that matters to you.** A KOL's own spectacular PnL is irrelevant if people acting on the public call lose money on average.
- **Watch the 0–15 minutes after a call** on the token's trade feed. Many small, fresh buyers followed by a few larger wallets selling is the dump-into-call fingerprint. Compare those sellers' funding with the KOL's known wallets.
- **Track tiered groups separately.** If a group posts to paid members before the public channel, log both times. The gap between them is the window in which paid members front-run the public.
- **Look for SOL/ETH arriving from the token's team or deployer** in the 24 hours before a call. Combined with a transfer-in of tokens, it is strong evidence of an undisclosed paid promotion.
- **Cross-check "I'm holding" claims.** If a KOL says they're still in but the attributed wallet has sold or transferred to an exchange deposit address, believe the chain.
- **Separate a KOL's discovery value from their trade value.** Some KOLs are good at *finding* narratives early, even if their trades are self-serving. Their calls may be useful as research leads (→ 18.20), never as entries.
- **UK context ⏳:** promoting cryptoassets to UK consumers falls under the FCA's financial promotions regime, and the FCA has published finfluencer guidance (FG24/1). Ads must also be clearly identifiable under ASA/CAP rules. Undisclosed paid calls aimed at UK audiences may breach these rules (→ 12.11). This is general information, not legal advice.
- **Trading on non-public knowledge of a coming call** (for example, being told by a KOL before they post) may raise insider-dealing or market-abuse issues in some jurisdictions. The UK is planning a crypto-specific market-abuse regime ⏳ (→ 12.8). Even where no law currently applies, it is a privileged entry, not a skill (→ 22.12).
- **Keep it about behaviour.** Matching public calls to *publicly disclosed or attributed* wallets is research. Trying to unmask the private wallets or real-world identity of a KOL, or posting accusations about them, crosses into doxxing and harassment territory (→ 22.31).

**Worked example (hypothetical)**
- You log 25 calls from KOL "X" over two months, using the wallet the KOL disclosed (`8rLm…Qa4F`) and one attributed wallet that a tracking board links to them.
- **Disclosed wallet:** buys 5–20 minutes before most calls, at a median entry gap of 1.4×, and holds a median of 3 days with ladder sells. Follower expectancy using a "2× or −50%" rule is slightly positive. It looks like a genuine trader who calls his own positions.
- **Attributed wallet:** bought 18 of the 25 tokens 6–30 hours before the call, at a median entry gap of 4.2×, and sold 70% within an hour of the post on 15 of those calls. Six tokens were received by transfer from the token's deployer.
- Follower expectancy across all 25 calls, entering at the 10-minute post-call price, is about −35% per call.
- **Verdict:** the attribution looks credible because the timing matches too often to be chance, but you still label it "unconfirmed". You stop treating the KOL's calls as entries, keep the attributed wallet as a *sell* alert on anything you hold, and don't post accusations publicly.

**Related:** → 7.8 KOLs & influencers · → 18.19 KOL dynamics · → 11.7 KOL marketing · → 12.11 Legal risk for promoters · → 9.9 Paid shills · → 22.12 Fake smart money · → 22.31 Ethics & law

---

## 22.14 — Bots vs humans: MEV, snipers & arbitrage wallets you shouldn't copy

**Level:** 🟡 Intermediate

**What it is**
- Many of the most profitable wallets on any meme leaderboard are **automated systems** whose edge is speed, block position or transaction ordering, not token selection.
- **MEV bots** (maximal extractable value → 10.6) profit from the *ordering* of transactions. The meme-relevant kind is the **sandwich bot**, which buys just before a victim's buy and sells just after it in the same block or slot.
- **Arbitrage bots** buy a token where it's cheap and sell it where it's dearer (pool to pool, curve to DEX, chain to chain), often within one transaction. They are not making a bet on the token at all.
- **Sniper bots** buy in the creation block or the first few slots of a launch or graduation, and usually sell automatically within seconds to minutes.
- Other automated wallets: **volume bots** (fake activity → 10.13), **market-maker bots** (two-sided liquidity), **copy-trading bots** (wallets that are themselves copying someone else) and AI-agent trading wallets ⏳.
- In between are **semi-automated humans**: people using terminal or Telegram-bot features like auto take-profit, auto stop-loss, limit orders and priority-fee presets. Their transactions *look* bot-like even though a human chose the token.

**What it's used for**
- Keeping your watchlist free of wallets whose profits you can't capture, however good their numbers look (→ 22.11 rows 14–15).
- Reading early trade feeds correctly: knowing that the first 20 buyers of a token are mostly bots stops you mistaking them for organic demand (→ 18.9).
- Using bot activity as *information*: sniper exits mark the end of the first wave, and heavy sandwich activity tells you to tighten your slippage (→ 5.8 Slippage, 5.10 MEV protection).
- Avoiding copying a copier, which just adds an extra layer of delay.

**How to use it — classifying a wallet**
1. **Trade frequency.** Count trades per day. Hundreds or thousands is automated. Fewer than 30 is probably human-driven (heuristic).
2. **Hold time.** Calculate the median time between buying and selling the same token. Seconds suggests a bot. Minutes to hours suggests a fast human. Hours to days suggests a swing trader or holder.
3. **Same-block round trips.** Look for a buy and a sell of the same token in the same slot or block, wrapped around someone else's trade. That is a sandwich (→ 10.6).
4. **Multi-pool transactions.** One transaction that swaps through two or more pools and ends with more of the starting asset is arbitrage.
5. **Entry position.** Check how many slots after creation (or after graduation) it usually buys. A consistent slot 0–2 across many tokens means a sniper.
6. **Programs called.** On an explorer, see which program the wallet's transactions go through. Known terminal/bot routers suggest a human using a tool. A custom, unlabelled program called directly often means a purpose-built bot ⏳ (not a hard rule).
7. **Fees and tips.** Look at priority fees and Jito tips. Constant, high tips on every trade suggest a bot competing for block position. But many human terminal users also pay tips, so this is only supporting evidence.
8. **Failed transactions.** Bots often send many transactions that fail (they lost a race or a condition wasn't met). A high failure rate is a strong automation fingerprint.
9. **Daily rhythm.** Plot activity by hour over a few weeks. Humans sleep and have gaps. Bots trade evenly around the clock.
10. **Size patterns.** Identical sizes, or sizes that are a fixed fraction of something, suggest automation. Copy bots often buy a fixed amount or a fixed ratio of the wallet they follow.
11. **Leader–follower timing.** If a wallet's buys repeatedly land one or two slots *after* a specific other wallet's buys, in the same tokens, it is probably a copy bot. Track the leader instead, or neither.
12. **Classify and file.** Label the wallet (sandwich, arbitrage, sniper, volume, copy bot, semi-automated human, human) and send bots to a reference list rather than the watchlist (→ 22.16).

| Wallet type | Typical fingerprint | Why you can't copy it | What it *can* tell you |
|---|---|---|---|
| Sandwich bot | Buy–victim–sell in one slot; constant tips | Its profit comes from transaction ordering inside a block | High activity means use tighter slippage and protected routing |
| Arbitrage bot | Multi-pool swaps in one transaction; tiny margins | The edge is milliseconds and capital efficiency | Little; mostly noise in trader lists |
| Sniper bot | Slot 0–2 entries across many tokens; auto-sells | You can't get block-zero prices manually | Its exits mark the end of the first wave |
| Volume bot | Balanced small buys and sells in one token | It isn't trying to profit from price | Fake activity, a red flag for the token (→ 17.14) |
| Copy bot | Buys a slot or two after a leader | It's already one step behind the leader | Points you to the leader (who may be crowded) |
| Semi-automated human | Human token picks, tool-style execution | Often copyable, so vet normally | Normal research signal |

**Why it's good**
- Removing bots early saves a lot of vetting time, because they dominate raw "top trader" lists on busy tokens.
- Understanding bot behaviour explains a lot of confusing early price action: instant spikes, immediate dumps and the slippage you lose on every trade.
- Bot exits and bot crowding give you defensive information even though you'd never copy the bots themselves.
- Spotting copy bots shows you which wallets are already heavily followed, which feeds into crowding checks (→ 22.11 row 20).

**Why it's bad / risks / limitations**
- The line between "bot" and "human using tools" is blurry. Strict rules will throw out good semi-automated traders, and loose rules will let fast bots through.
- Bot operators adapt. Some add random delays, varied sizes and quiet hours to look human, specifically to get onto smart-money lists or avoid being blocked.
- Explorer labels for bots and MEV are incomplete, and the programs bots use change often ⏳.
- **Copying a sniper is actively harmful.** Your copy arrives seconds or more later, often just as the sniper sells, so you buy its exit.
- Even a "slow" bot that holds for minutes is usually reacting to on-chain signals faster than a human copying it can.

**Expert notes**
- **Copyability scales with hold time.** A useful rule of thumb: you need the wallet's median hold to be at least 10–20× your own end-to-end reaction time (alert, check, buy). If you need 60 seconds to act, wallets holding under 10–20 minutes aren't followable.
- **Snipers are a market signal, not a lead.** Heavy sniper share in a launch means lots of supply that will be sold quickly. Read it alongside 17.11 rather than as "smart money buying".
- **Find the leader behind copy bots.** When several wallets buy one or two slots after the same address, the leader is the one with the information. But by definition it is also crowded.
- **Watch for bots dressed as humans.** A "swing trader" with perfectly regular trade spacing, identical tips and activity at 4 a.m. every night is probably automated, whatever its hold time.
- **Semi-automated humans are often the best copy candidates.** A human picks the token, and tool-based exits make their behaviour consistent and easier to model.
- **Protect yourself from sandwiches** whenever you copy anything: sensible slippage limits and protected or private routing where your tool offers it ⏳ (→ 10.6, 22.18).
- **Use a bot reference list.** Keeping known snipers, sandwichers and copy bots on a list lets you filter them out of early-buyer and top-trader views instantly next time (→ 22.10 step 8).

**Worked example (hypothetical)**
- A leaderboard shows wallet `2bYc…Nh5S` with +900 SOL in 30 days. It trades about 1,800 times a day, its median hold is 14 seconds, 60% of its buys are in slots 0–2 of new tokens, and its activity is flat around the clock. **Sniper bot: reference list.**
- Wallet `6mWu…Ke3J` shows +300 SOL. Many of its transactions contain a buy and a sell wrapped around another trader's buy in the same slot. **Sandwich bot: reference list,** and a reminder to keep your slippage tight on that token.
- Wallet `Dq7f…Pv2A` shows +120 SOL. It makes 25 trades a day, holds for a median of 2 hours, sleeps from roughly 01:00 to 08:00 UTC, uses a popular terminal router with moderate tips, and has auto take-profit sells. **Semi-automated human: send to full vetting** (→ 22.11).
- Wallet `Hs4k…Bw6M` buys exactly 1 SOL of every token, one slot after `Dq7f…Pv2A`. **Copy bot:** it confirms `Dq7f…Pv2A` is already followed, so you note a crowding risk for it.

**Related:** → 10.6 MEV in depth · → 8.8 Sniping new launches · → 10.13 Volume bots · → 17.11 Sniper & insider supply · → 22.3 The wallet zoo · → 22.19 Latency · → 22.11 Vetting

---

## 22.15 — Wallet clustering: linking alt wallets through funding sources

**Level:** 🟡 Intermediate → 🟠 Advanced

**What it is**
- **Clustering** means grouping addresses that are probably controlled by the same person or group, using on-chain links such as who funded whom, where leftovers are swept, and shared fee payers or deposit addresses.
- It matters for wallet tracking in two directions. **Defensively**, it shows that "five independent smart wallets" are really one operator, or that a "smart" wallet is a dev alt (→ 22.12). **Offensively**, it lets you keep following a skilled trader who rotates to fresh wallets.
- 6.7, 10.7 and 17.13 cover clustering for *token holder* analysis (is the supply concentrated?). This topic applies the same techniques to *trader* analysis (who is this wallet, really?).
- Clustering produces **probabilities, not proof**. Each link has a strength, and only several independent links together make a solid case.
- It works on public data, but it edges towards identifying people. Keep it to linking *wallets to wallets*, not wallets to real-world identities (→ 22.31).

**What it's used for**
- Counting independent signals correctly: convergence rules (→ 22.21) only mean something if the converging wallets are not one entity.
- Exposing dev alts, bundle groups, wallet farms and bait clusters behind an impressive wallet (→ 22.12).
- Following a vetted trader's capital when they move to new wallets, before any tool labels the new ones.
- Netting out a cluster's true profit and loss to catch self-dealing.
- Keeping your watchlist tidy: one cluster ID per entity, so one operator never takes up five slots (→ 22.16).

**How to use it**
1. **Find the first funding transaction.** For the wallet you're investigating, locate its oldest incoming SOL/ETH transfer (explorer "first transaction" views, funding labels in some terminals ⏳, or the script below).
2. **Classify the funder.** Is it a CEX hot wallet, a bridge, a known service, a launchpad or terminal fee account, or an ordinary wallet? Only an ordinary wallet is a meaningful *direct* link. A big service funds millions of people.
3. **Look at the funder's other children.** List every wallet the funder sent SOL/ETH to around the same time. Similar amounts within minutes or hours is a strong sign of a batch of alts.
4. **Follow the money forward.** Where do the wallet's profits go? Repeated sweeps of leftovers to the same address, or regular top-ups from it, are strong links.
5. **Check shared fee payers (Solana).** If another account repeatedly pays the transaction fees for this wallet's trades, the two are almost certainly linked, unless the fee payer is a known relayer or service.
6. **Check where reclaimed rent goes (Solana).** Closing token accounts returns their rent deposit to a chosen destination. If several wallets keep sending reclaimed rent to the same address, they are very probably linked.
7. **Check CEX deposit addresses.** Many exchanges give each user a personal deposit address. If several wallets send to the *same* deposit address, they very likely belong to the same exchange account.
8. **Check token transfers between wallets.** Moving tokens (not swapping) between wallets is one of the strongest links, because strangers rarely gift each other meme tokens.
9. **Look at behavioural fingerprints.** Identical unusual amounts (for example 2.137 SOL), the same priority-fee and tip presets, buying the same tokens in the same order within seconds, and the same daily rhythm. These are supporting evidence only.
10. **Grade the links** using the table below and record the cluster with an ID, its member wallets, the links found and a confidence level.
11. **Visualise it.** Bubblemaps-style maps and Arkham's graph view (→ 6.7, 10.9) make clusters easy to see. Treat the drawn links as leads to verify, not as conclusions.
12. **Re-check periodically.** Operators add new wallets all the time. A cluster you mapped last month may have twice as many members now.

| Link type | Strength | Notes and false positives |
|---|---|---|
| Direct funding from an ordinary wallet, especially in batches | Strong | Weaker if the funder is a payment service, faucet or OTC desk |
| Token transfers between the wallets | Strong | Exceptions: airdrops, giveaways, payments for services |
| Shared fee payer (Solana) | Strong | Some relayers, apps and gasless services pay fees for many users |
| Same rent-reclaim or sweep destination | Strong | Check the destination isn't a service or terminal account |
| Same CEX deposit address | Strong | Exchange-specific; some exchanges reuse or rotate addresses ⏳ |
| Same CEX hot wallet, similar amounts within minutes | Medium | Big exchanges make thousands of withdrawals an hour; needs other links |
| Multi-hop chain (A→B→C) with timing match | Medium | Each hop adds uncertainty |
| Same tokens bought in the same order within seconds | Medium | Could be several copy bots following the same leader (→ 22.14) |
| Identical unusual amounts, fee presets, daily rhythm | Weak | Supporting evidence only; many people use the same tool presets |
| Same launchpad, terminal or program | Very weak | Millions of users share these |

A rough sketch for step 1 on Solana (⏳ the public RPC is rate-limited, use your own provider key for volume; this only checks top-level instructions, so funding via programs will be missed; very active wallets may need more pages):

```python
import requests
RPC = "https://api.mainnet-beta.solana.com"

def rpc(method, params):
    r = requests.post(RPC, json={"jsonrpc": "2.0", "id": 1, "method": method, "params": params}, timeout=20)
    return r.json().get("result")

def oldest_signatures(addr, max_pages=20):
    before, page = None, []
    for _ in range(max_pages):
        opts = {"limit": 1000}
        if before:
            opts["before"] = before
        batch = rpc("getSignaturesForAddress", [addr, opts]) or []
        if not batch:
            break
        page, before = batch, batch[-1]["signature"]
    return list(reversed(page))[:10]          # oldest first

def first_funder(addr):
    for s in oldest_signatures(addr):
        tx = rpc("getTransaction", [s["signature"], {"encoding": "jsonParsed", "maxSupportedTransactionVersion": 0}])
        if not tx:
            continue
        for ix in tx["transaction"]["message"]["instructions"]:
            parsed = ix.get("parsed")
            info = parsed.get("info", {}) if isinstance(parsed, dict) else {}
            if ix.get("program") == "system" and info.get("destination") == addr:
                return info.get("source"), info.get("lamports", 0) / 1e9, s.get("blockTime")
    return None

# print(first_funder("PASTE_WALLET"))
```

**Why it's good**
- It is the only way to know whether "convergence" is real, which makes it the foundation of any multi-wallet signal.
- One good cluster map often unmasks a whole operation: the dev alts, the bait wallet, the exit wallets and the next launch's funding.
- Following a skilled trader's funding to fresh wallets gives you an edge over people who only follow labelled addresses.
- The strong link types (fee payer, rent destination, deposit address, token transfers) are cheap to check and hard to fake by accident.

**Why it's bad / risks / limitations**
- **CEX withdrawals break the trail.** Funding fresh wallets from an exchange is the simplest and most common way to look independent, and it defeats direct funding analysis.
- Mixers, privacy tools, bridges, instant-swap services and multi-hop chains add further breaks. Using these may also carry legal or compliance risks of their own ⏳.
- **False positives are common and costly.** Exchange hot wallets, popular services, airdrop distributors and terminal fee accounts link thousands of unrelated people. Treating these as "the same entity" will blacklist innocent wallets.
- Clustering tools draw links using their own rules, which can differ from yours and are not always explained ⏳.
- It takes time, and the cost grows with each hop you trace.
- Linking wallets can drift into identifying people, particularly when a cluster touches an ENS/SNS name, a social profile or a known exchange account. Under UK data-protection law, information that can be linked to an identifiable person may count as personal data ⏳. Keep your analysis about wallets and don't publish identity guesses (→ 22.31).

**Expert notes**
- **Two strong links or three medium ones** is a sensible bar (heuristic) before you treat wallets as one entity for blacklisting or convergence purposes.
- **Timing turns weak links into strong ones.** Ten wallets funded by the same exchange is nothing. Ten wallets funded by the same exchange with near-identical amounts within four minutes, which all buy the same token an hour later, is a cluster.
- **Look at the exit, not just the entry.** Operators often take care to fund wallets independently but get lazy when consolidating profits. Sweep destinations and deposit-address reuse catch many "clean" clusters.
- **Clusters persist across tokens.** Once mapped, a cluster's wallets tend to reappear. Saving cluster IDs and members makes every future investigation faster (→ 22.16, 22.27).
- **Skilled traders rotate too.** If a vetted wallet goes quiet, check its last outgoing transfers. A new wallet receiving its balance and immediately trading in the same style is probably the same trader.
- **Use clustering to net PnL.** Add realised PnL across a suspected cluster. Big profits in one wallet and matching losses in its siblings is the signature of staging or a wallet farm (→ 22.12).
- **Beware link-planting.** Anyone can *send* a small amount to any address. A transfer *into* a wallet from a famous address proves the famous wallet sent it, but dust sent *from* an unknown wallet *to* famous wallets proves nothing about who controls them.
- **Write down what would break your conclusion.** For each cluster, note the weakest link. If it turns out to be a service account, you'll know immediately which conclusions fall apart.

**Worked example (hypothetical)**
- Three wallets on your list (`Ab3x…Lq9W`, `Cr7m…Ve2K`, `Kt5p…Hn8D`) all bought a new token within 40 minutes, which looks like strong convergence.
- **First funders:** each was funded from the same exchange hot wallet, which on its own means little. But the withdrawals were 4.80, 4.85 and 4.90 SOL within six minutes of each other, five weeks ago.
- **Exits:** all three regularly send profits to the same exchange deposit address, `Zp2q…Ty4C`. That is a strong link.
- **Rent:** two of the three close their token accounts with the rent going to the same wallet. Another strong link.
- **Verdict:** one entity with three wallets. You merge them under one cluster ID and count them as one vote in your convergence rule (→ 22.21). The "three-wallet convergence" was really one trader buying in three places.

**Related:** → 6.7 Bubblemaps · → 17.13 Cluster & Bubblemaps analysis · → 10.7 Bundle forensics · → 10.9 On-chain analytics · → 22.12 Fake smart money · → 22.21 Confluence · → 22.27 Cohort analysis · → 22.31 Ethics & law

---

## 22.16 — Organising a watchlist: tiers, tags & review cycles

**Level:** 🟡 Intermediate

**What it is**
- The system that turns a pile of vetted addresses into a **working tool**: each wallet gets a tier (how much its activity should change what you do), tags (what kind of wallet it is and in what context its moves mean something) and a review date.
- It extends the watchlist basics in 22.7 and 18.18 with explicit tier rules, a tag scheme, a data layout and a review cycle.
- A watchlist is really a set of **hypotheses**: "this wallet is a mid-cap swing trader with good exits and independent funding". Reviews test those hypotheses against new data.
- Alongside the whitelist you need a **reference list** (bots and uncopyable wallets that are useful context), a **blacklist** (operators and clusters you never want to be near) and a **graveyard** (removed wallets with the reason they left).

**What it's used for**
- Making alerts meaningful: a buy from a Tier 1 swing trader and a buy from a Tier 3 experimental wallet should trigger very different responses.
- Stopping duplicate signals: cluster IDs make sure one operator with several wallets counts once (→ 22.15).
- Catching decay early through scheduled reviews instead of noticing after a string of bad copies (→ 22.29).
- Measuring which sources and archetypes actually produce useful wallets (→ 22.9, 22.24).
- Feeding a later scoring model, which needs clean, consistent data to work (→ 22.25).

**How to use it**
1. **Define tiers with entry and exit rules** (see the table below) and write them down before you place any wallet.
2. **Give every wallet a cluster ID**, even if the cluster has one member. Linked wallets share an ID and one tier.
3. **Tag each wallet** with archetype, chain, typical entry market-cap band, median hold band, normal size band, source, vetting date, confidence and crowding level.
4. **Record a one-line thesis** for each wallet and the evidence behind it, ideally a link to your vetting notes (→ 22.11).
5. **Route alerts by tier** in your tracking tool ⏳: Tier 1 alerts on any buy; Tier 2 only above its normal size band, or when it agrees with another wallet; Tier 3 goes to a quiet log you review later; sells by any tier alert you if you hold the token.
6. **Log every alert outcome** in a simple sheet: whether you acted, the entry gap, and the result after 24 hours and 7 days. This is the data your reviews depend on (→ 22.24).
7. **Run reviews on a fixed cycle** (see the review table below) and promote, demote or retire wallets using pre-written rules, not mood.
8. **Cap the list size.** Most people can't properly use more than about 20–60 active wallets (heuristic). Beyond that, alerts turn into noise and reviews get skipped.
9. **Keep the blacklist and reference list next to the whitelist** so you can check any new token's early buyers against all three at once.
10. **Back up and keep it private.** The list is research you've invested time in, and a public list becomes crowded and baited (→ 22.30). Avoid storing notes that guess at real-world identities.

**Tier definitions (heuristics; adapt to your style)**

| Tier | Meaning | Entry rule | Alert routing | Demote / remove when |
|---|---|---|---|---|
| **Tier 1** | Core, high-confidence | Passed the full vet (→ 22.11) with no fails; independent funding; at least 30 days on Tier 2 or 3 with good alert outcomes | Any buy or sell, instantly | Two monthly reviews with poor alert outcomes, a style break, or signs of crowding or bait |
| **Tier 2** | Good but with caveats | Passed the vet with some "Caution" rows | Buys above its normal size, or in agreement with another tier; all sells | Fails a review, or goes quiet for over 30 days |
| **Tier 3** | Probation or experimental | Promising but small sample, or new source | Silent log; reviewed weekly | No promotion after 60 days, or any fail |
| **Reference** | Real but uncopyable (bots, insiders, big funds) | Classified as uncopyable (→ 22.14) | Context only, e.g. sniper exits or fund moves | Behaviour changes |
| **Blacklist** | Operators, dev and bundle clusters, bait | Proven or strongly suspected (→ 22.12) | Alert if seen early in any token you're researching | Rarely; record why if removed |
| **Graveyard** | Retired wallets | Removed from any tier | None | — keep the reason for removal, for learning |

**Suggested columns for a watchlist sheet**

| Column | Example |
|---|---|
| Address (full, stored privately) / short form | `9fQe…Lm2P` |
| Cluster ID | C-014 |
| Tier | 2 |
| Archetype | Swing trader |
| Chain | Solana |
| Entry market-cap band | $200k–$1M |
| Median hold band | 1–6 hours |
| Normal size band | 3–8 SOL |
| Source | Early buyer of runners (May batch) |
| Thesis | Mid-cap swing, good exits, independent funding |
| Last vetted / next review | 2026-11-20 / 2026-12-20 |
| Confidence / crowding | Medium / Low |
| Alert outcomes (30 days) | 9 acted, +14% average after 7 days (example) |

**Review cycle (heuristic)**

| When | What to do |
|---|---|
| Daily (5 minutes) | Scan alerts and log outcomes; note anything odd, such as an unusual size or a brand-new token |
| Weekly | Review Tier 3; check for wallets that have gone quiet; add new candidates from sources (→ 22.9) |
| Monthly | Recalculate key metrics for Tiers 1–2; compare alert outcomes by wallet; promote and demote by the written rules |
| Quarterly | Full re-vet of every Tier 1 wallet; check whether each source still produces survivors; purge stale wallets; refresh the blacklist |
| On any trigger | Immediate review if a wallet changes style, funding or size, appears on a public list, or fails a follower-impact test |

**Why it's good**
- Tiers and routing cut alert noise dramatically, so you only react to the alerts that justify it.
- Cluster IDs prevent the commonest convergence error: counting one operator many times.
- Written promotion and demotion rules stop you clinging to a favourite wallet after its edge has gone.
- The alert-outcome log lets you measure whether the whole list is adding value, which most copy-traders never find out (→ 22.24).
- A well-kept blacklist gives fast, high-confidence rejections that protect your capital even if the whitelist adds nothing.

**Why it's bad / risks / limitations**
- It is admin. Without the discipline to run reviews, the structure decays and gives false confidence.
- Tool limits on tracked wallets, labels and alerts vary by plan and change often ⏳, so your system may need to live partly in a spreadsheet.
- Tiers can create overconfidence. A Tier 1 buy is still only one input, not a reason to skip your own checks (→ 16.2, 18.8).
- Alert outcomes are noisy over short periods. A month of results is a small sample, especially in a changing market (→ 22.11).
- A list stored in cloud tools, shared groups or bots you don't control can leak, and a leaked list becomes crowded or targeted.

**Expert notes**
- **Store the thesis, not just the stats.** In a review, ask "is this still a mid-cap swing trader with good exits?", not just "is PnL still positive?". A wallet can stay profitable while turning into something you shouldn't copy.
- **Use the normal size band to read intent.** A buy far smaller than normal is often a test or bait. A buy much larger than normal is the most informative alert a wallet can send.
- **Promote slowly, demote fast.** Asymmetric rules suit a market where wallets decay and get baited far more often than they improve.
- **Track agreement between wallets.** Record when wallets in *different* clusters buy the same token. Over time this shows which wallets carry independent information and which merely echo each other (→ 22.27).
- **Keep a "do not alert" tag** for wallets whose activity you want logged but never pushed to you, such as reference bots or large funds. It keeps the data without the noise.
- **Version the list.** Keep monthly snapshots, so you can later test whether your tiering decisions actually predicted results (→ 22.25).
- **Separate lists per chain**, because bots, launchpads and fee structures differ, and a skilled Solana curve trader may be average on Base (→ 18.18).
- **Have a crowding tripwire.** When a wallet appears on a public board, in a Telegram drop or in a popular copy-trading leaderboard, move it to probation automatically and re-run the follower-impact test (→ 22.12).

**Worked example (hypothetical)**
- You have 42 wallets in 31 clusters: 6 Tier 1, 14 Tier 2, 11 Tier 3, plus 25 reference wallets and 120 blacklisted addresses in 18 clusters.
- In the monthly review, Tier 1 wallet `9fQe…Lm2P` shows a fall in alert outcomes and its median hold has dropped from 3.5 hours to 6 minutes since it appeared on a public smart-money feed two weeks ago. A follower-impact test shows copy waves after 8 of its last 10 buys.
- Your rules say demote fast, so it moves to Tier 3 with a "crowded" tag and alerts go to the silent log.
- Tier 3 wallet `Dq7f…Pv2A` has had 60 days of good alert outcomes, independent funding and no "Fail" rows in a re-vet, so it is promoted to Tier 2. It will be eligible for Tier 1 after another 30 days.
- Two Tier 2 wallets are found to share a sweep destination. You merge them into one cluster ID, so they now count as one vote.

**Related:** → 22.7 Your first watchlist · → 18.18 Watchlists · → 22.11 Vetting · → 22.15 Clustering · → 22.24 Measuring results · → 22.25 Wallet-scoring model · → 22.29 Wallet decay · → 22.30 Privacy & opsec

---

## Part summary — key takeaways

- Sourcing sets the ceiling: candidates from early buyers of runners, your own counterparties and co-occurrence beat public leaderboards and social "wallet drops" (→ 22.9).
- Read leaderboards on 30-day or longer windows, from the middle ranks, and copy the addresses rather than the PnL figures.
- Reverse-engineer runners using a **market-cap** definition of "early", strip out infrastructure, dev, bundle, sniper, insider, MEV and volume wallets, and keep only entries you could have had (→ 22.10).
- Always use a **control set** of dead tokens. Recurrence in runners only means something compared with how often the wallet buys tokens that die.
- Vet on **realised PnL net of fees, in SOL/ETH**, with dead bags marked to zero. Unrealised profit in thin tokens isn't proof of anything (→ 22.11).
- Check concentration (top 1 and top 3 trades) and recalculate with them removed. If the record collapses, it was luck or privilege.
- Very high win rates are a warning sign, not a recommendation. Hidden or moved losers are the usual explanation.
- Small samples are noisy and meme returns are fat-tailed. Prefer medians, use many weeks, and expect regression after you pick a wallet *because* it looked good.
- Fakes come in five families: privileged entries, accounting artefacts, manufactured trades, curated presentation and follower farming. Real fakes stack several (→ 22.12).
- The single best test for a wallet with a genuine past is the **follower-impact test**: does a copy wave follow its buys, and do linked wallets sell into it?
- Judge KOLs by **follower expectancy**, not their own PnL. Pre-positioning, transfer-in allocations and selling within an hour of posting are the key patterns (→ 22.13).
- Never copy snipers, sandwich or arbitrage bots, or copy bots. Their edge is speed and position, and copying a sniper means buying its exit (→ 22.14).
- Clustering produces probabilities. Two strong or three medium links before you merge wallets, and watch for exchange and service false positives (→ 22.15).
- Organise the list with tiers, cluster IDs, a thesis per wallet and fixed review cycles. Promote slowly, demote fast (→ 22.16).
- Keep everything about wallet **behaviour**. Don't try to identify or expose people behind wallets, and don't publish accusations (→ 22.31).
- A well-vetted list is a modest, decaying research edge that improves your odds on small bets. It isn't a way to guarantee profits, and nothing here is financial advice.

## Quick-reference card

```
FIND (22.9)      Early buyers of runners > own counterparties > co-occurrence > 30d+ boards
                 > tool tags > social drops (assume bait). Log source + date for every candidate.

PULL (22.10)     Runners (10–30) + controls (same size, same period). Early = < ~10% of peak mcap.
                 Remove: infra/fee/CEX → dev + dev-funded → bundles (whole cluster) → slot 0–2 snipers
                 → transfer-in/insiders/catalyst front-runners → MEV/arb → volume/wash.
                 Keep: "could I have got this?" entries. Count recurrence; compare lift vs controls.

VET (22.11)      ≥60 days · ≥50 tokens · ≥8/12 active weeks · net realised PnL in SOL > 0
                 · ≥70% realised · top-1 < 25%, top-3 < 50% · still positive ex-top-3
                 · creation-slot entries < 10% · transfer-in profit < 5% · hold ≥ 10 min
                 · < 30 trades/day · independent funding · not crowded.   (all heuristics)

FAKE? (22.12)    Acquisition type · slots after creation · buy vs first public mention · funder vs deployer
                 · dead bags + transfers out · fees + base-asset PnL · counterparties of best sells
                 · sibling records · follower-impact test · fame date.  Fails 3 = fake.

KOL (22.13)      Call log → pre-call lead · entry gap · % sold < 1h · transfer-ins · follower expectancy.

BOT? (22.14)     >100 trades/day · hold < 1 min · same-slot round trips · multi-pool tx · slot 0–2 entries
                 · high fail rate · 24h rhythm · fixed sizes · buys 1–2 slots after a leader.

CLUSTER (22.15)  Strong: direct batch funding · token transfers · shared fee payer · same rent/sweep
                 destination · same CEX deposit address. Need 2 strong or 3 medium. Beware CEX/service FPs.

ORGANISE (22.16) T1 / T2 / T3 / Reference / Blacklist / Graveyard · cluster ID · thesis · size band
                 · daily log · weekly T3 · monthly T1–2 · quarterly re-vet · promote slow, demote fast.

ALWAYS           Behaviour, not identity. Not financial advice. Tool features change ⏳.
```
