# 06 — Research & Analysis (DYOR)

How to check a meme coin before you put money in it. This section covers the mindset, the free tools (DexScreener, explorers, safety checkers, Bubblemaps, wallet trackers), and how to read holders, liquidity, volume, charts, socials and narratives. It ends with one checklist that pulls everything together.
Research won't make a meme coin safe. What it does is filter out the obvious traps and tell you how much risk you're actually taking. *Not financial advice.*

**Contents**
- 6.1 The DYOR mindset
- 6.2 DexScreener
- 6.3 Birdeye, DEXTools, GeckoTerminal
- 6.4 Block explorers (Solscan, Etherscan, Basescan)
- 6.5 Contract & token safety checkers (RugCheck, Token Sniffer, GoPlus, Honeypot.is)
- 6.6 Holder distribution analysis
- 6.7 Bubblemaps & cluster analysis
- 6.8 Dev wallet & deployer history
- 6.9 Liquidity analysis
- 6.10 Volume authenticity & wash trading
- 6.11 Chart reading for meme coins
- 6.12 Social analysis (X, Telegram, Discord)
- 6.13 Narrative & meme strength analysis
- 6.14 Smart-money & wallet-tracking tools (GMGN, Cielo, Arkham, Nansen)
- 6.15 The full research checklist

---

## 6.1 — The DYOR mindset

**Level:** 🔵 Beginner

**What it is:** DYOR means "Do Your Own Research". In meme coins it means checking the facts yourself (on-chain data, contract settings, who holds the supply) before you trust a tweet, a Telegram call or a friend's tip. The mindset matters more than any single tool: treat every token as guilty until proven innocent.

**What it's used for:** Filtering. On launchpads like pump.fun, thousands of new tokens appear every day (⏳ the exact number varies a lot with market conditions), and almost all of them go to zero. DYOR helps you skip the rigged ones, size your position to the real risk, and avoid being someone else's exit liquidity. "Exit liquidity" means you are the buyer insiders sell to.

**How to use it:**
1. **Start sceptical.** Assume a token is a rug, a bundle or a pump-and-dump until the data says otherwise.
2. **Verify, don't trust.** Check what people claim ("LP burned", "dev doxxed", "CEX listing soon") on-chain or at the primary source.
3. **Separate facts from narrative.** Facts are contract authorities, holder %, liquidity and deployer history. Narrative is "this is the next WIF".
4. **Time-box it.** Spend 60 seconds on a quick rug check (→ 16.2) and only do the deep checklist (→ 6.15) on tokens that pass.
5. **Write your thesis down.** Note why you're buying, what would prove you wrong, and your exit plan.
6. **Re-check after you buy.** Holder structure and dev behaviour change by the hour.

**Why it's good:** It cuts out most of the cheapest ways to lose money: honeypots, mintable supply, a dev holding 30% in hidden wallets. It also makes you less likely to be talked into a token by people who are paid to shill it.

**Why it's bad / risks:** It can give you false confidence. A token can pass every check and still go to zero, because "not a scam" doesn't mean "will go up". Research also takes time, and fast-moving launches reward speed, which tempts people to skip steps. And scammers know the checklists, so they design tokens that pass them (→ 9.6 bundles spread across fresh wallets).

**Expert notes:** Experienced traders split research into **safety** (can I get rugged?) and **opportunity** (will anyone else want this?), and they treat these as separate questions. A perfectly safe token with no narrative is still a loser. The best sign of real DYOR is that you can say exactly why the next buyer will pay more than you did. If you can't, you're gambling. That's allowed, but size the bet like a gamble.

**Related:** → 6.15 Full research checklist · → 9.15 Master red-flag checklist · → 14.7 Confirmation bias · → 16.2 60-second rug check

---

## 6.2 — DexScreener

**Level:** 🔵 Beginner

**What it is:** DexScreener (dexscreener.com) is a free website and app that shows live charts and trading data for tokens traded on decentralised exchanges (DEXs) across dozens of chains: Solana, Ethereum, Base, BNB Chain and many more. For most people it's the default "front page" of meme coins.

**What it's used for:** Finding new and trending tokens, viewing price and market-cap charts, and checking liquidity, volume, transaction counts, buyers vs sellers and pair age. It also links out to a token's socials and website.

**How to use it:**
1. Search by token name, ticker or (best) **contract address (CA)**. Tickers aren't unique, and copycat tokens share names.
2. Check the **pair info panel**: liquidity, FDV/market cap, pair created time, and 5m/1h/6h/24h volume, transactions, buys/sells and number of **makers** (unique wallets trading).
3. Use the **chart** with the price/market-cap toggle. For memes, reading market cap is more intuitive than reading price.
4. Scroll the **Transactions** tab to see individual trades and wallet addresses. Look for repeated identical buys (bots) or large sells from early wallets.
5. Use the **Top Traders** / **Holders** tabs (⏳ feature names and availability vary by chain) for a quick look at concentration and PnL.
6. Open the built-in audit/security links (on many chains it shows summaries from third-party checkers) and then confirm them yourself (→ 6.5).
7. Use watchlists and price alerts on the mobile app.

**Why it's good:** Free, fast, multi-chain, and a de facto standard. Almost every trader, bot and Telegram group references DexScreener links, so it's where most attention flows.

**Why it's bad / risks:**
- **Trending isn't organic.** Projects can pay for "Boosts" and "Enhanced Token Info" (a paid profile with logo and socials; ⏳ prices change, historically a few hundred dollars), and boosts feed into trending visibility. A rocket icon or a full profile proves only that someone paid. Dev teams often pay for it straight after launch to look legit.
- Volume and maker counts can be inflated by bots (→ 6.10).
- The "security" summaries are third-party and can be wrong or out of date.
- Fake DexScreener links and lookalike domains are used for phishing (→ 2.11).

**Expert notes:** Treat "paid DexScreener profile + boost within minutes of launch" as neutral to slightly negative: it means a team with a budget and a plan, which could be a real effort or an organised dump. Pros watch the **5-minute** stats (buys vs sells, makers) more than 24h figures, because meme coins live and die in minutes. DexScreener also offers a public API (→ 10.10) that powers many alert bots.

**Related:** → 6.3 Birdeye/DEXTools/GeckoTerminal · → 6.10 Volume authenticity · → 11.10 DexScreener profiles, boosts & ads · → 10.10 APIs

---

## 6.3 — Birdeye, DEXTools, GeckoTerminal

**Level:** 🔵 Beginner

**What it is:** Three alternatives to DexScreener that also chart and analyse DEX-traded tokens:
- **Birdeye** (birdeye.so) started Solana-first and is now multi-chain. Strong on Solana token data, holder views, wallet portfolio/PnL, and a widely used data API.
- **DEXTools** (dextools.io) is one of the oldest DEX charting tools, originally Ethereum-focused. Known for its "DEXTscore" (an automated trust score), hot-pairs list, and a paid tier linked to its own token.
- **GeckoTerminal** (geckoterminal.com) is run by CoinGecko. It's a clean, free DEX chart and pool explorer with a GT Score and wide chain coverage, and it's handy because it ties into CoinGecko listings.

**What it's used for:** Cross-checking data, getting features a single tool lacks, and finding tokens through different trending lists.

**How to use it:**
1. Paste the contract address into two tools, not one. If liquidity, holders or market cap differ wildly, find out why (different pools, wrong pair, a stale index).
2. On Birdeye, check holder lists, top traders and the "security" tab for Solana tokens, and use the wallet view to inspect a whale's history.
3. On DEXTools, look at DEXTscore components (liquidity, holders, audit flags) but don't treat the score as a verdict.
4. On GeckoTerminal, look at **all pools** for a token. Some tokens have several pools, and price/liquidity are spread across them.

**Why it's good:** Redundancy catches errors. Each tool sees and labels things slightly differently, and trending lists differ, which helps you spot early movers. Their APIs (Birdeye in particular) power a lot of bots and dashboards.

**Why it's bad / risks:** Automated "trust scores" can be gamed and give false comfort. Trending lists on all of these can be influenced by paid promotion or wash volume. The best features often sit behind subscriptions (⏳ pricing changes).

**Expert notes:** Data discrepancies are themselves a signal. If one tool shows $500k liquidity and another $50k, there may be a fake or "honeypot" pool designed to display inflated liquidity, or a pool paired with an obscure token instead of SOL/WETH/USDC. Always check what the quote asset of the pool is. Liquidity in a worthless paired token is not real liquidity.

**Related:** → 6.2 DexScreener · → 6.9 Liquidity analysis · → 10.10 APIs for data

---

## 6.4 — Block explorers (Solscan, Etherscan, Basescan)

**Level:** 🔵 Beginner

**What it is:** A block explorer is a search engine for a blockchain. Paste any address, transaction hash or token and it shows the raw public record: balances, transfers, contract code, who deployed what and when.
- **Solana:** Solscan, Solana Explorer (official), SolanaFM, plus others (⏳ new explorers appear regularly).
- **Ethereum:** Etherscan. **Base:** Basescan (built by the Etherscan team). **BNB Chain:** BscScan. Most EVM chains have an Etherscan-style explorer or a Blockscout instance.

**What it's used for:** Ground truth. Charting sites are summaries, and the explorer is the source. You use it to verify contract settings, trace the dev's wallet, confirm LP burns, check whether a contract is verified, and audit your own transactions.

**How to use it:**
1. **Token page:** check total supply, decimals, holders list and transfers. On Solana, check **mint authority** and **freeze authority** (both should be revoked/null for a typical meme coin, → 4.11).
2. **Contract tab (EVM):** is the source code **verified**? Read for owner-only functions (`setFee`, `blacklist`, `mint`, `pause`). Check whether ownership was renounced (owner = zero address).
3. **Creator/deployer:** click the creator address, look at its first funding transaction (where did its money come from? a CEX? another dev wallet?) and its other deployments.
4. **LP proof:** find the LP token (EVM) or LP position and confirm it was sent to a burn address (e.g. `0x...dEaD`) or locked in a known locker contract.
5. **Your own tx:** check failed transactions, the fees paid, and exactly what you received.

**Why it's good:** It's free, it can't be faked by a project's marketing, and every other tool is built on this data. Learning to read an explorer is the single biggest step from beginner to intermediate.

**Why it's bad / risks:** Raw data is noisy and easy to misread (e.g. mistaking the bonding-curve or LP account for a whale). Explorers also show **spam tokens and dust** sent to your wallet, and clicking links in those token names can lead to drainers (→ 2.13). Labels ("Fake_Phishing", exchange names) help, but they're incomplete.

**Expert notes:** Funding-source tracing is the expert move. Fresh wallets that were all funded by the same address, or from the same CEX withdrawal batch within seconds, are usually one person. On Solana, look at the **first few transactions in the token's history**. If the dev and several wallets bought in the same slot (block), the launch was bundled (→ 6.7, 10.7). Solscan's "Defi activities" and transfer filters make this much faster than scrolling.

**Related:** → 3.13 RPCs & block explorers · → 4.11 Mint/freeze authority · → 6.8 Dev wallet history · → 10.1 Reading raw transactions

---

## 6.5 — Contract & token safety checkers (RugCheck, Token Sniffer, GoPlus, Honeypot.is)

**Level:** 🔵 Beginner

**What it is:** Automated scanners that read a token's contract and on-chain state and flag known dangers:
- **RugCheck** (rugcheck.xyz): Solana-focused. Gives a risk score and lists mint/freeze authority, LP locked/burned %, top-holder concentration, insider networks and "creator history" flags.
- **Token Sniffer** (by Solidus Labs): EVM-focused. Scores contracts, detects copy-pasted scam code and known honeypot patterns.
- **GoPlus Security**: a multi-chain token security API used inside many wallets, bots and terminals. Flags honeypots, hidden owners, adjustable taxes, blacklist functions, proxy contracts and more.
- **Honeypot.is**: EVM tool that simulates a buy and a sell to detect honeypots (tokens you can buy but not sell) and shows the real buy/sell tax.

Others exist (De.Fi Scanner, QuillCheck, SolSniffer, built-in checks in GMGN/Axiom/Photon; ⏳ the line-up changes).

**What it's used for:** A fast first-pass filter that catches the obvious technical traps before you spend time on deeper research.

**How to use it:**
1. Paste the **contract address** (not the ticker) into at least two checkers.
2. **Solana must-checks:** mint authority revoked, freeze authority revoked, LP burned/locked (or the token is still on a bonding curve, which works differently), and no single non-LP holder owns an outsized share.
3. **EVM must-checks:** contract verified, sell simulation works, tax is low and **not modifiable**, no blacklist/pause/mint functions, ownership renounced or a timelock in place, and it isn't a proxy contract unless that's justified.
4. Read the **individual flags**, not just the overall score.
5. Re-check later. Owners can change taxes or settings after launch if the contract allows it.

**Why it's good:** It catches many technical rugs and honeypots in seconds, for free, and you don't need to read code.

**Why it's bad / risks:**
- **"Good score" ≠ safe.** A clean contract can still be rugged by insiders who simply dump supply they hold. Scanners say little about *who* holds tokens.
- Scam devs test against these scanners and design around them (e.g. delayed tax changes, sell-limits that only trigger later, or proxy upgrades).
- Honeypot simulations can pass while the dev has whitelisted only certain wallets, or flips a switch after you buy.
- Scores can disagree, and new chains or token standards (e.g. Solana Token-2022 extensions like transfer hooks or transfer fees) may not be fully understood by every scanner.

**Expert notes:** Use scanners to **reject**, never to **approve**. On Solana, also check for **Token-2022 extensions**. A *permanent delegate* lets someone move tokens out of any wallet, and *transfer hooks* or *transfer fees* can be abused (→ 4.1). On EVM, a contract that is a proxy, or that calls an external contract to decide fees, gets extra scrutiny: what you audited today may not be what runs tomorrow.

**Related:** → 4.11 Mint/freeze authority · → 4.12 Buy/sell taxes · → 9.4 Honeypots · → 9.13 Malicious contracts · → 10.8 Smart contract red flags

---

## 6.6 — Holder distribution analysis

**Level:** 🟡 Intermediate

**What it is:** Looking at *who* owns the supply and *how concentrated* it is. If a handful of wallets control most of the tokens, they control the price, and they can dump on you whenever they want.

**What it's used for:** Estimating dump risk, spotting insiders and snipers, and judging whether a token has real organic distribution (many independent holders) or is a puppet show.

**How to use it:**
1. Open the holders list (explorer, DexScreener, Birdeye, GMGN, RugCheck).
2. **Exclude non-people wallets first:** the LP pool / bonding-curve account, burn addresses, and known CEX wallets. Those aren't dump risk in the same way.
3. **Top 10 holders %:** a common rule of thumb is that, after exclusions, a top 10 well above roughly 20–30% deserves caution. Any single wallet above ~5% deserves a look. These are heuristics, not laws, and very new tokens are naturally more concentrated.
4. **Look at the labels terminals provide:** "dev", "sniper", "bundler", "insider", "fresh wallet" %. GMGN and Axiom show these on Solana (⏳ label definitions differ by tool).
5. **Check wallet age and behaviour:** many brand-new wallets holding similar amounts usually means one person.
6. **Watch the trend:** is holder count rising with price (organic) or is price rising while holders fall (consolidation by whales, or fake holders being removed)?

**Why it's good:** Concentration is one of the strongest predictors of a sudden crash, and it's visible on-chain to anyone.

**Why it's bad / risks:**
- **Holder count is easy to fake.** Bots airdrop dust to thousands of wallets to inflate "holders" (→ 9.8).
- Insiders split supply across dozens of fresh wallets so each looks small. The top-10 view then looks healthy while one person holds 40%.
- Some large holders are benign (a treasury, a CEX, a staking contract), so you have to identify them before you panic.

**Expert notes:** The question isn't "how many holders" but "how many *independent* holders, and how much do the top independent entities hold". Combine holder lists with cluster analysis (→ 6.7) and funding-source tracing (→ 6.4). Also watch **"diamond" vs "paper" composition**: if early buyers are still holding large unrealised profits, there's a big overhang of potential sell pressure. GMGN-style "% held by snipers/insiders" over time is useful: it falling steadily means insiders are distributing (selling into buyers).

**Related:** → 6.7 Bubblemaps · → 9.6 Bundled launches · → 9.7 Sniper & dev dumps · → 9.8 Fake holders

---

## 6.7 — Bubblemaps & cluster analysis

**Level:** 🟡 Intermediate

**What it is:** **Bubblemaps** (bubblemaps.io) draws a token's top holders as bubbles, with bubble size showing their share of supply. It draws lines between wallets that have **transferred tokens to each other**. Connected clusters suggest the wallets belong to the same person or group. "Cluster analysis" in general means grouping wallets that are probably controlled by one entity, using transfers, shared funding sources and synchronised behaviour.

**What it's used for:** Unmasking hidden concentration. A token whose top 50 holders all look small can turn out to be one big cluster holding 35% of supply. Bubblemaps and on-chain sleuths have exposed insider clusters in several high-profile launches (for example, public analyses during the LIBRA scandal and other celebrity/political tokens; → 13.11).

**How to use it:**
1. Open the token in Bubblemaps (supported chains include Solana, Ethereum, Base, BNB Chain and others; ⏳ coverage and features change, a V2 app launched in 2025).
2. Look for **big connected clusters**. Add up their combined share.
3. Use features that reveal **indirect links** (e.g. shared funding wallets, not just direct token transfers) where available.
4. Cross-check suspicious clusters on an explorer: did they buy in the same block? Were they funded by the same wallet?
5. Watch the map over time. Clusters selling into strength are a strong exit signal.

**Why it's good:** It turns hours of explorer work into a picture you can read in seconds, and it's one of the best defences against bundled/insider launches.

**Why it's bad / risks:**
- **No lines doesn't mean no links.** Sophisticated insiders fund wallets through CEX withdrawals, mixers, bridges or different chains, which breaks the visible connections.
- Connections can be innocent (a CEX hot wallet, a market maker, an airdrop distributor).
- It shows the top holders only, so many small sybil wallets (fake identities controlled by one person) can sit below the radar.

**Expert notes:** Combine three linking methods: **(1) token transfers between wallets, (2) common funding source (SOL/ETH from the same wallet or the same CEX withdrawal batch), and (3) timing** (buys in the same slot or within milliseconds, typical of bundles via Jito on Solana; → 10.6). A cluster that bought in the dev's launch transaction and still holds is the clearest red flag you'll find. Arkham and Nansen entity labels (→ 6.14) complement Bubblemaps by naming *who* a cluster is.

**Related:** → 6.6 Holder distribution · → 6.8 Dev wallet history · → 9.6 Bundled launches · → 10.7 Bundle detection forensics

---

## 6.8 — Dev wallet & deployer history

**Level:** 🟡 Intermediate

**What it is:** Investigating the wallet that created (deployed) the token, the "dev", and its past. Many scams are run by **serial deployers** who launch dozens or hundreds of tokens, dump each one, and move on.

**What it's used for:** Predicting behaviour. A dev who rugged their last 40 tokens within an hour will probably rug this one. A dev who has held and built for months is a different story.

**How to use it:**
1. Find the **creator/deployer address** (explorer "creator" field, pump.fun coin page, RugCheck, GMGN "dev" tag).
2. **Check previous launches.** On pump.fun, the creator's profile lists their coins. On EVM, look at the deployer's contract-creation transactions. Tools like GMGN and RugCheck summarise "dev launched X tokens, Y migrated/graduated".
3. **Check what the dev did with each past token:** sold everything in minutes? Held? How high did those tokens get?
4. **Trace funding:** where did the dev wallet's first SOL/ETH come from? A wallet linked to known ruggers, a fresh CEX withdrawal, or a mixer?
5. **Check current behaviour:** has the dev sold? Transferred tokens to other wallets (a hidden sell-off)? Bought more?
6. On a **CTO** (community takeover, → 4.14), the dev has usually abandoned the token. What matters then is the new community wallets, not the original dev.

**Why it's good:** History is hard to fake, and past behaviour is one of the best predictors available. Many terminals now surface dev stats automatically.

**Why it's bad / risks:**
- Experienced scammers use a **fresh wallet for every launch**, so "no history" is common and proves nothing either way.
- "Dev sold" isn't always malicious. On pump.fun many devs sell their small initial buy, and a token can still run without them.
- Doxxed (publicly identified) devs can still rug or abandon. Being doxxed creates accountability but not a guarantee.

**Expert notes:** Look for **dev → many wallets** transfers right after launch (spreading supply to hide it) and dev wallets funding snipers. A known "dev sold" signal followed by a strong community bid is the classic CTO set-up. On EVM, a deployer that keeps `owner` rights and has deployed copy-paste contracts with tax-switch functions before is an immediate pass. If a team claims to be doxxed, verify it via the real people's long-standing accounts, not a new X profile.

**Related:** → 4.13 Dev allocations · → 4.14 CTOs · → 6.4 Block explorers · → 9.2 Hard rug pulls · → 9.7 Sniper & dev-insider dumps

---

## 6.9 — Liquidity analysis

**Level:** 🟡 Intermediate

**What it is:** Checking the **liquidity pool (LP)**, the pot of tokens plus SOL/ETH/USDC that a DEX uses to let people trade. How big is it, who controls it, and how does it compare to the market cap? Liquidity decides how much you can buy or sell before the price moves heavily (price impact).

**What it's used for:** Judging rug risk (can the LP be pulled?), how much you can realistically sell (exit capacity), and whether the market cap is "real" relative to the money backing it.

**How to use it:**
1. **Find all pools** for the token (GeckoTerminal/DexScreener "pools" view). Focus on pools paired with SOL, WETH, BNB or stablecoins.
2. **Check LP status:** burned (permanent), locked (until a date, via a known locker), or held by the dev (can be pulled = hard-rug risk; → 9.2). pump.fun-style launchpads migrate the curve to a DEX pool and burn or lock that LP automatically (⏳ mechanics change; verify per platform).
3. **Liquidity-to-market-cap ratio:** a very low ratio means even modest selling crashes the price. As a rough guide, many traders get uneasy when liquidity is well under ~5–10% of market cap on a small-cap meme. This is a heuristic only.
4. **Estimate your exit:** use the DEX's quote to see the price impact of selling your intended position size *before* you buy.
5. **Watch liquidity over time:** shrinking liquidity while market cap holds can mean LP withdrawals or one-sided selling.
6. For **concentrated liquidity / DLMM** pools (Meteora, Uniswap v3/v4), liquidity can be stacked in narrow price ranges, so check depth around the current price, not just the total.

**Why it's good:** LP checks are objective and quick, and they directly measure both rug risk and your ability to get out.

**Why it's bad / risks:**
- "LP burned" only covers pool withdrawal. Holders can still dump tokens into the pool and drain it of SOL/ETH (a "soft rug" via selling; → 9.3).
- Liquidity can be faked by pairing against a worthless token or by temporarily adding liquidity.
- Market cap on thin liquidity is mostly imaginary. You can't sell a $1M "bag" into a $30k pool.

**Expert notes:** The real number is **sellable depth**, meaning how much quote asset (SOL/ETH) you get for selling X% of supply. Run the AMM maths (→ 10.2): in a constant-product pool, selling tokens equal to 10% of the pool's token reserve moves price by roughly 17%, because the price falls with the square of the reserve change. Also note who the main LP providers are on concentrated pools. A single provider pulling out can delete most of the depth instantly.

**Related:** → 1.9 Liquidity explained · → 4.9 Liquidity pools · → 4.10 LP burning & locking · → 5.11 Price impact · → 10.2 AMM math · → 10.5 Concentrated liquidity & DLMM

---

## 6.10 — Volume authenticity & wash trading

**Level:** 🟡 Intermediate

**What it is:** Checking whether trading volume is real demand or **wash trading**: the same person (usually via bots) buying and selling to themselves to fake activity. **Volume bots** are services that generate thousands of small trades to push a token onto trending lists.

**What it's used for:** Avoiding tokens that only *look* popular. Fake volume lures in real buyers, who then become exit liquidity.

**How to use it:**
1. **Volume vs liquidity:** daily volume of many times the liquidity can happen in real manias, but on an unknown token with flat price and few holders it often means bots.
2. **Makers vs transactions:** 20,000 transactions from 300 makers means each wallet traded ~66 times. That's bot-like.
3. **Trade sizes:** rows of identical or near-identical buy/sell amounts at regular intervals are a classic volume-bot pattern.
4. **Buy/sell balance with flat price:** huge volume with no price movement and near-equal buys and sells means churn, not demand.
5. **Wallet check:** click a few traders. Fresh wallets, funded from the same source, trading only this token are bots.
6. **Holders vs volume:** if volume explodes but holder count doesn't grow, the "activity" isn't bringing in new people.

**Why it's good:** Spotting fake volume protects you from one of the most common modern meme-coin tactics and helps you focus on tokens with real buyers.

**Why it's bad / risks:** Bots have become more sophisticated, with randomised sizes and timing and many wallets, so detection is probabilistic. Some *legitimate* teams also run market-making or volume bots, which muddies the signal. Even real volume can be driven by a few large gamblers and vanish in minutes.

**Expert notes:** On Solana, very small trades can be cheap enough to fake large transaction counts. Look at **net flow** (net buy volume in SOL) rather than gross volume. Real demand shows up as net buying from **new, independent wallets** and a rising holder count. Paying for fake volume to mislead buyers can be illegal market manipulation in many jurisdictions (→ 12.8). It's explained here so you can defend against it, not copy it.

**Related:** → 9.8 Fake volume & fake holders · → 10.13 Market making & volume bots · → 1.10 Volume explained · → 12.8 Market manipulation law

---

## 6.11 — Chart reading for meme coins

**Level:** 🟡 Intermediate

**What it is:** Reading price/market-cap charts (usually **candlesticks**: each candle shows open, high, low and close for a time period) to understand what buyers and sellers are doing. Meme coin charts behave differently from stocks: they're dominated by launches, insiders, bots and hype, not by fundamentals.

**What it's used for:** Timing entries and exits, spotting distribution (insiders selling) vs accumulation, and recognising common meme-coin patterns.

**How to use it:**
1. **Pick the right timeframe:** 1s–1m for fresh launches, 5m–15m for intraday trades, 1h–4h for tokens that are days old, daily for "blue-chip" memes.
2. **Use market cap, not price.** Think in levels like "$1M, $5M, $10M". Round numbers act as psychological support/resistance.
3. **Read volume with price:** rising price on rising volume is healthier. Rising price on falling volume means momentum is fading.
4. **Know the meme patterns:**
   - *God candle:* a single huge green candle, often a coordinated buy, a KOL call or a listing.
   - *Dev/sniper dump wick:* a long red wick right after launch or a pump, when early holders exit.
   - *Staircase up with shallow dips:* steady buying, possibly organic.
   - *Lower highs after the top:* distribution; the run is probably over.
   - *Second leg:* consolidation after the first pump, then a new high (→ 8.11).
5. **Mark key levels:** launch/migration price, previous highs, consolidation zones.
6. **Overlay on-chain context:** a chart dip that coincides with a whale sell or dev transfer means something different from a random dip.

**Why it's good:** Charts compress the whole crowd's behaviour into one picture. Even basic reading helps you avoid buying the top of a god candle or holding through obvious distribution.

**Why it's bad / risks:** Classic technical analysis (indicators like RSI or MACD) is unreliable on thin, manipulated, young charts. Patterns can be painted by insiders deliberately (fake breakouts). Low-timeframe chart-watching is addictive and encourages overtrading (→ 14.5).

**Expert notes:** For young meme coins, **order flow beats indicators**: who is buying (new wallets vs recycled bots), who is selling (snipers, dev, KOL wallets), and net flow. A healthy chart has "higher lows" formed by *new* buyers absorbing sells from early holders. Also learn the bonding-curve phase (→ 4.5): price on a curve is formula-driven, and the chart around migration often shows a spike and a sharp sell-off as curve buyers take profit.

**Related:** → 8.4 Entry strategies · → 8.10 Momentum/breakout trading · → 8.11 Dip buying & second legs · → 4.5 Bonding curves

---

## 6.12 — Social analysis (X, Telegram, Discord)

**Level:** 🟡 Intermediate

**What it is:** Evaluating a token's online presence: its X (Twitter) account, Telegram group, Discord server and the wider conversation about it. You're checking whether the community is **real, growing and organic**, or bought and botted.

**What it's used for:** Meme coins have no cash flows. Their value is attention, so the quality of the attention is a core input. Social checks also catch impersonation and fake-team scams.

**How to use it:**
1. **X account:** check age, follower count vs engagement (thousands of followers but 5 likes per post is suspicious), and username history. Old accounts that were renamed to the token's name are common. Tools that track handle changes or score accounts (e.g. TweetScout-style "smart follower" scores; ⏳ availability changes) help.
2. **Who follows and mentions it:** are respected traders/builders engaging, or only anonymous accounts with crypto-emoji names?
3. **Search the CA and ticker on X:** look for organic posts, memes and replies. Copy-paste shill replies with the same wording point to paid or botted promotion.
4. **Telegram:** check member count vs active chatters, whether admins answer hard questions or ban them, constant "wen moon" spam, and whether links are locked. Fake "support" DMs right after you join are a scam (→ 9.11).
5. **Discord:** less common for memes now. Check for real conversation and watch out for fake verification bots (a drainer vector).
6. **Detect paid KOL waves:** many influencers posting the same token within the same hour usually means a paid campaign (→ 7.8, 11.7).

**Why it's good:** Social signals often move *before* price. Distinguishing organic memes from bought campaigns is one of the real edges in this market.

**Why it's bad / risks:** Followers, members, likes and comments can all be bought cheaply. Echo chambers make every token look like it's "going to $1B" (→ 14.7). Engaging in token groups exposes you to scammers, phishing links and fake admins.

**Expert notes:** The best organic signal is **unprompted meme production**: people making their own art, videos and jokes without being paid or asked. Second best is engagement from accounts with real reputations outside crypto shilling. Note that the "pay-to-post / InfoFi" reward ecosystem (e.g. mindshare leaderboards) was heavily disrupted when X restricted API access for apps that reward posting, reported in early 2026 (⏳ verify current status). Expect social metrics tooling to keep changing.

**Related:** → 9.9 Fake socials, bots & paid shills · → 11.3 X · → 11.4 Telegram · → 11.5 Discord · → 7.8 KOLs

---

## 6.13 — Narrative & meme strength analysis

**Level:** 🟡 Intermediate

**What it is:** Judging how strong the *idea* behind a token is: the meme, the story, the cultural moment. A **narrative** is the story the market tells about why something matters ("AI agents are the future", "this dog is the Solana mascot"). **Meme strength** is how instantly recognisable, funny, shareable and durable the meme is.

**What it's used for:** Answering the opportunity question from 6.1: why would new buyers keep coming? Two equally "safe" tokens can have wildly different outcomes because one has a meme people want to spread.

**How to use it:**
1. **Recognisability:** is it a meme people already know outside crypto (Doge, Pepe, a viral animal like Moo Deng)? Can a stranger "get it" in 3 seconds?
2. **Simplicity of ticker and image:** short, memorable tickers and a clean, iconic image spread better.
3. **Fit with the current meta:** does it ride what the market is rewarding right now (→ 7.2)? Early in a meta is best. The 30th copy is usually worst.
4. **Originality vs copycat:** is this the "original" (OG) token for the meme, or one of many clones? The market tends to consolidate around one winner per meme.
5. **Cultural tailwinds:** is the underlying meme still growing in mainstream attention (Google Trends, TikTok, news), or already fading?
6. **Lore & community fit:** does it invite participation (people making content, "lore" around it)?

**Why it's good:** Narrative is the main long-run driver of meme value. Strong memes recover from drawdowns, while weak memes don't come back after the first dump.

**Why it's bad / risks:** It's subjective and easy to fool yourself with (→ 14.7). Strong memes can still be rugged or badly distributed. Narratives rotate fast (→ 7.6), and by the time a narrative is obvious, insiders may already be selling.

**Expert notes:** Ask "**who is the marginal buyer?**" Crypto-native traders? Mainstream retail via a CEX app? A specific community (a game, a country, a fandom)? Tokens that can tap new buyer pools outside the existing "trenches" (the hyper-speculative on-chain meme scene) have more room to grow. Also watch for **"OG" disputes**: when two tokens share a meme, the one with more holders, better distribution and earlier timestamp usually wins. Paid DexScreener profiles aren't evidence of being OG.

**Related:** → 7.1 Attention economy · → 7.2 Narratives & metas · → 7.14 What separates long-lasting memes · → 11.2 Meme culture & lore

---

## 6.14 — Smart-money & wallet-tracking tools (GMGN, Cielo, Arkham, Nansen)

**Level:** 🟠 Advanced

**What it is:** Tools that label and track specific wallets, especially **"smart money"** (wallets with consistently profitable histories), KOLs, insiders and funds, so you can see what they buy and sell.
- **GMGN** (gmgn.ai): a trading terminal (Solana, plus EVM chains like Base, BNB Chain and Ethereum; ⏳ chain list changes) with smart-money/KOL tags, dev and insider %, sniper counts, wallet PnL and copy-trade features.
- **Cielo** (cielo.finance): multi-chain wallet tracker with real-time Telegram/app alerts when tracked wallets trade.
- **Arkham** (arkm.com): on-chain intelligence with entity labels (exchanges, funds, governments, known individuals), visual tracers and alerts. Has its own token and a bounty marketplace for de-anonymisation ("Intel Exchange").
- **Nansen** (nansen.ai): analytics with large-scale wallet labelling, "Smart Money" dashboards and token god-mode views; mostly paid.

Also common: Kolscan-style KOL leaderboards, Birdeye wallet views, and built-in trackers in Axiom, Photon and BullX (⏳).

**What it's used for:** Finding tokens early by following skilled wallets, checking whether insiders or KOLs are buying or quietly selling, and confirming who controls big holdings.

**How to use it:**
1. Build a **watchlist** of wallets with long, verifiable track records. Check PnL over months, not one lucky trade.
2. Set **alerts** (Cielo/GMGN/Arkham) for buys and sells above a size threshold.
3. When a tracked wallet buys, **don't copy blindly.** Run the safety checklist (→ 6.15) and check *when* they bought: if they're already up 10×, you're late.
4. Use labels to answer "who is selling?" on a dump: dev, KOL, sniper, or a CEX deposit.
5. For KOLs, compare what they *post* with what their wallets *do*. Many sell into their own calls.

**Why it's good:** It shows real behaviour instead of words, can surface early opportunities, and is powerful for spotting insider exits and KOL hypocrisy.

**Why it's bad / risks:**
- **Smart money adapts.** Once a wallet is widely tracked, its owner may switch wallets, or deliberately buy small to bait copy-traders and then sell to them.
- Copy-trading is slow: by the time you see the alert and buy, the price has moved, and you may be their exit liquidity.
- Labels can be wrong, and past PnL may be survivorship bias.
- Paid tiers are expensive (⏳), and a "smart money" label isn't a guarantee.

**Expert notes:** The most valuable use is often **defensive**: seeing insiders, KOLs and early snipers distribute before the crowd notices. When building lists, prefer wallets with **many medium wins and controlled losses** over one giant hit. Watch for "decoy" behaviour (small buy publicly visible, larger sell later) and for wallet clusters that rotate (→ 6.7). Treat convergence (several *independent* good wallets buying the same token) as more meaningful than any single wallet.

**Related:** → 8.12 Copy trading & wallet tracking · → 10.9 On-chain analytics · → 7.8 KOLs · → 7.9 Whales & insiders

---

## 6.15 — The full research checklist

**Level:** 🟡 Intermediate

**What it is:** A single, ordered checklist that combines everything in this section. Use it before any meaningful buy. (A shorter 60-second version lives in → 16.2.)

**What it's used for:** Consistency. Checklists stop emotion, FOMO and time pressure from making you skip the one check that would have saved you.

**How to use it:** Work top to bottom. Any ❌ in Part A is an automatic pass (don't buy).

**A. Safety (hard filters)**
1. Correct contract address, confirmed from the official source / multiple places (not a copycat).
2. Mint authority revoked / no mint function. Freeze authority revoked (Solana). No blacklist/pause.
3. Sell works (honeypot simulation passes), taxes low and **not changeable**.
4. LP burned or locked (or still on a reputable bonding curve), and pool paired with SOL/ETH/stable.
5. No Token-2022 abuse (permanent delegate, hostile transfer hooks) or upgradeable proxy without good reason.

**B. Distribution**
6. Top 10 independent holders at a reasonable % after excluding LP/burn/CEX.
7. No large connected clusters (Bubblemaps), no heavy bundle at launch.
8. Dev holdings and history acceptable. No serial-rug pattern.
9. Sniper/insider % falling slowly or stable, not dumping hard.

**C. Market quality**
10. Liquidity enough for *your* exit size (check price impact).
11. Volume looks organic: makers vs txns, varied trade sizes, net buying, holder growth.
12. Chart: not buying straight into a god candle. Clear invalidation level.

**D. Opportunity**
13. Socials real and growing, organic memes, no copy-paste shill waves.
14. Narrative fits the current meta, and it's the OG, not a late clone.
15. Smart wallets buying (not selling), KOLs not dumping into their own calls.

**E. Your plan**
16. Position size fits your bankroll (→ 8.2). Entry, take-profit and exit rules written down (→ 16.4).

**Why it's good:** It turns scattered knowledge into a repeatable process, and over hundreds of trades that removes many avoidable losses.

**Why it's bad / risks:** A completed checklist doesn't stop a token going to zero. Checklists can become box-ticking. And under time pressure (fresh launches) you can't complete them all, so you must accept higher risk or skip the trade.

**Expert notes:** Weight the parts: A is binary, B and C determine *size*, D determines *upside*. Many pros run A+B in under two minutes using a terminal's built-in panels, then decide. Keep a journal (→ 8.16) of which checks you skipped on losing trades. Patterns emerge quickly.

**Related:** → 16.1 Pre-buy checklist · → 16.2 60-second rug check · → 9.15 Master red-flag checklist · → 8.2 Position sizing

---

## Section summary — key takeaways

- **DYOR means verify, don't trust.** Use scanners and checks to *reject* tokens, never to "approve" them.
- **Separate safety from opportunity.** A safe token with no narrative still loses. A great meme with rigged supply still rugs.
- **DexScreener/Birdeye/GeckoTerminal are summaries. Block explorers are the truth.** Paid profiles, boosts and trending spots prove only that someone paid.
- **Contract checks first:** mint/freeze authority, honeypot simulation, fixed taxes, LP burned/locked, no malicious Token-2022 extensions or proxies.
- **Distribution is where most modern rugs hide:** bundles, sniper clusters and fresh wallets funded from one source. Use holder analysis, Bubblemaps and funding traces together.
- **Dev history predicts behaviour,** but fresh wallets make "no history" common. It's neutral, not positive.
- **Liquidity limits your exit.** Measure the price impact of your sell size before you buy.
- **Volume and holders are easy to fake.** Look at makers vs transactions, net flow and genuine holder growth.
- **Charts on young memes are order flow, not indicators:** who's buying and who's selling matters most.
- **Social and narrative strength decide upside.** Organic meme production and new buyer pools beat paid shill waves.
- **Smart-money tools are most useful defensively,** for spotting insiders and KOLs exiting before the crowd.
- **Use the full checklist (6.15) every time,** and size positions as if any token can go to zero, because it can.
