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
