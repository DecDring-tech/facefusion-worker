# 16 — Expert Checklists & Cheat Sheets

> **Purpose:** Print-and-use checklists that condense the whole vault into actions. Use them every time —
> the edge in meme coins comes from boring consistency, not from one great call.
>
> **Not financial advice.** Thresholds below are rules of thumb used by experienced on-chain traders, not
> guarantees. A token can pass every check and still go to zero. ⏳ = time-sensitive (tools, fees, laws,
> agency names). Written December 2026.

> **Deeper versions:** Each mastery section ends with a full step-by-step SOP that expands these checklists:
> 17.32 rug avoidance ([file](17-rug-avoidance-4-expert.md)) · 18.32 early discovery ([file](18-early-winners-4-expert.md)) ·
> 21.32 hype trading ([file](21-hype-virality-4-expert.md)) · 22.32 wallet tracking & copy trading ([file](22-wallet-tracking-4-expert.md)) ·
> 23.32 bots & terminals ([file](23-bots-terminals-4-expert.md)) · 24.32 crowd psychology ([file](24-crowd-psychology-4-expert.md)). Scorecards: 17.26 rug risk · 18.25 candidates · 21.29 virality · 22.25 wallets.
> Signal lookup: Section 20 (R-xx rug signals, M-xx moon signals, D-xx double-edged).

**Topics:** [16.1 Pre-buy](#161--pre-buy-checklist) · [16.2 60-second rug check](#162--60-second-rug-check) ·
[16.3 Wallet security](#163--wallet-security-checklist) · [16.4 Exit plan](#164--exit-plan-template) ·
[16.5 Trade journal](#165--trade-journal-template) · [16.6 Daily routine](#166--daily-routine) ·
[16.7 Launch checklist](#167--launch-checklist-for-creators) · [16.8 Emergency](#168--ive-been-scammed-emergency-checklist) ·
[16.9 Flowchart](#169--quick-decision-flowchart)

---

## 16.1 — Pre-buy checklist

**Level:** 🟡 Intermediate → 🔴 Expert

**What it is / when to use it:** The full due-diligence pass before putting real money into any meme coin.
Use it for any position bigger than "lottery ticket" size, and for anything you plan to hold longer than
a few minutes. For ultra-fast trenches trades use 16.2 instead — but never skip both.

### Step 0 — Check yourself first

- [ ] I am not tilted, drunk, exhausted, or trying to win back a loss (→ 14.5).
- [ ] I found this token myself or verified it independently — not purely from a DM, a paid call, or a "trust me".
- [ ] I have not already hit today's max-loss or max-trades limit (→ 16.6).
- [ ] This money is risk capital I can lose 100% of without affecting rent, bills or debt.

### Step 1 — Identity of the token

- [ ] **CA** copied from an official source (project's X bio/pinned post *and* DexScreener/launchpad), not from a reply, DM or Google ad.
- [ ] CA matches across at least two independent sources (copycats share the same ticker and logo).
- [ ] Correct chain selected in wallet/terminal.
- [ ] Not a copycat of a trending token launched minutes after the original (check launch time vs original).

### Step 2 — Contract & permissions (the "can I be rugged by code?" check)

| Check | Solana | EVM (Ethereum/Base/BNB) | Pass condition |
|---|---|---|---|
| Mint authority | RugCheck / Solscan | `mint` function / owner | **Revoked / none** |
| Freeze authority | RugCheck / Solscan | (blacklist instead) | **Revoked / none** |
| Owner privileges | n/a (program-level) | Owner renounced, or only harmless functions | **Renounced** or fully understood |
| Token-2022 extensions | Check for permanent delegate, transfer hook, transfer fee | n/a | **None risky** (permanent delegate / unknown hook = hard no) |
| Taxes | Transfer fee extension | Buy/sell tax via Honeypot.is / GoPlus | **0–5%**, and **not changeable** by owner |
| Honeypot simulation | Test-sell tiny amount / checker | Honeypot.is, GoPlus, Token Sniffer | **Sellable** |
| Source code | Program is standard SPL/Token-2022 | **Verified** on explorer; not a proxy/upgradeable | Standard, verified, immutable |
| Blacklist / pause / max-tx | n/a | No hidden blacklist, pause, or adjustable limits | **None** |

- [ ] Run at least **two** different safety checkers (e.g. RugCheck + GMGN on Solana; Honeypot.is + GoPlus on EVM). ⏳
- [ ] If the checker says "unknown" for anything, treat it as a fail until you verify manually.

### Step 3 — Liquidity

- [ ] LP is **burned** or **locked** (lock expiry date noted — a lock ending next week ≈ no lock). Bonding-curve tokens: check the curve progress and that graduation LP is handled by the launchpad (→ 4.6). ⏳
- [ ] Liquidity is meaningful relative to mcap. Rough guide for post-graduation memes: **liquidity ≥ ~8–10% of mcap**; under ~5% means one seller can crater it.
- [ ] Your intended position is small enough that **price impact on exit < ~2–3%** (simulate the sell size in the swap UI).
- [ ] Pair is against SOL/WETH/USDC — not an obscure or self-issued quote token.
- [ ] No sign of single-sided or newly removed liquidity (check pool's add/remove history).

### Step 4 — Holders & distribution

| Metric | Healthy-ish | Caution | Red flag |
|---|---|---|---|
| Top 10 holders (excl. pool, curve, burn, CEX) | < 20% | 20–30% | > 30% |
| Largest single non-pool wallet | < 3% | 3–5% | > 5% |
| Dev / deployer holding | 0–3% (and disclosed) | 3–5% | > 5% or hidden across wallets |
| Bundle % at launch (GMGN / Bubblemaps / Trench tools) ⏳ | < 5% | 5–15% | > 15% still held |
| Sniper % (first blocks) still held | < 5% | 5–15% | > 15% |
| Insider / "rat" / fresh-wallet cluster % | low, scattered | one cluster < 10% | large connected cluster |
| Holder count trend | rising with price | flat | falling while price rises |

- [ ] Open the **bubblemap** — no large interlinked cluster funded from one source. (→ 6.7)
- [ ] Top holders are not mostly **fresh wallets** funded minutes before launch from the same CEX/withdrawal pattern.
- [ ] Holder count isn't padded by hundreds of dust wallets holding identical tiny amounts.

### Step 5 — Dev & insiders

- [ ] Deployer wallet history checked: **previous tokens created**, and how they ended (serial ruggers launch dozens). (→ 6.8)
- [ ] Deployer funded from where? (Mixer / fresh CEX withdrawal / known rugger wallet = red flag.)
- [ ] Dev has not sold, *or* sold transparently and a real CTO exists.
- [ ] No sign of the dev wallet sending tokens out to many wallets after launch (hiding supply).
- [ ] KOLs pushing it: did their wallets buy **before** posting? (Cielo/GMGN/Arkham tracking.) Paid undisclosed promos = assume they're exit-liquidity hunting.

### Step 6 — Volume & chart authenticity

- [ ] Volume vs liquidity is plausible (sustained 24h vol > 20–30× liquidity on a small cap often means bots).
- [ ] **Unique traders / makers** count is healthy relative to tx count (many txs from few makers = wash/volume bot). (→ 6.10)
- [ ] Trade sizes look varied and human, not repeating identical amounts at regular intervals.
- [ ] Buys and sells not perfectly balanced (bots often net to ~zero).
- [ ] Chart: you are **not** buying a vertical green candle after a 10x in an hour without a plan for a 50–70% pullback.
- [ ] DexScreener boosts/ads noted — they are paid and say nothing about quality. ⏳

### Step 7 — Socials & narrative

- [ ] X account **age** and history: not created yesterday, not a renamed account with a different past (check handle history).
- [ ] Followers/engagement look real (replies are varied people, not the same bot phrases; follower spikes match events).
- [ ] Telegram: chat not locked to admins only, no "DM me for support" patterns, admins never DM first.
- [ ] Website/domain age reasonable; no copied template full of promises of returns.
- [ ] **Narrative:** Can I explain in one sentence why this gets attention *now*? Is it early, mid or late in its meta? (→ 6.13, 7.2)
- [ ] Is there a real-world catalyst (news, celebrity, event)? Is it verified, or a rumour?
- [ ] Meme strength: would normies share it? Is it simple, funny, recognisable?

### Step 8 — Execution & exit plan (BEFORE you buy)

- [ ] **Position size ≤ 1–2% of total crypto bankroll** per trade; **≤ 0.5%** for fresh launches / bonding-curve tokens. (→ 8.2, 14.9)
- [ ] Buying from a **trading/burner wallet**, never your vault wallet. (→ 2.8)
- [ ] Slippage set deliberately (not 50% "just in case"); MEV protection on where available. (→ 5.8, 5.10)
- [ ] Enough SOL/ETH left for **gas to sell**.
- [ ] Exit plan filled in (16.4): TP ladder, invalidation level, time stop, and red-flag exits.
- [ ] Limit/TP orders placed immediately after entry if your tool supports them.

### Scoring sheet

| Block | Pass / Caution / Fail |
|---|---|
| 0 Self | |
| 1 Identity | |
| 2 Contract | |
| 3 Liquidity | |
| 4 Holders | |
| 5 Dev & insiders | |
| 6 Volume & chart | |
| 7 Socials & narrative | |
| 8 Plan | |

**Rule:** Any **Fail** in blocks 0, 1, 2 or 8 = **no trade**. Two or more Cautions elsewhere = halve the size or skip.

**Why it matters:** Most meme coin losses are not "bad luck" — they're detectable: unrevoked authorities,
pulled liquidity, bundled supply, fake volume, or no exit plan. This list forces you to look at all of them
before emotion takes over.

**Related:** 6.15 The full research checklist · 9.15 Master red-flag checklist · 8.2 Position sizing · 16.2 · 16.4

---

## 16.2 — 60-second rug check

**Level:** 🔵 Beginner → 🟡 Intermediate

**What it is / when to use it:** A timed, minimum-viable safety check for fast decisions (new launches,
trending tokens). It won't find everything, but it catches the majority of hard rugs and honeypots.
If you can't finish it, you don't buy.

| Time | Check | Tool (⏳ examples) | Instant NO if… |
|---|---|---|---|
| 0–10s | CA from official source; paste into checker | DexScreener → RugCheck / GoPlus | CA from a DM/reply; ticker mismatch |
| 10–20s | Mint & freeze authority / owner / taxes / honeypot | RugCheck (SOL), Honeypot.is (EVM) | Mint or freeze **not revoked**; sell tax > 10%; can't sell |
| 20–30s | LP status | RugCheck / DexScreener / launchpad | LP **not burned/locked** (post-graduation) |
| 30–40s | Top holders & bubblemap | Holders tab, Bubblemaps, GMGN | Top 10 > 30%; one big linked cluster |
| 40–50s | Dev, bundle & sniper % | GMGN / terminal flags | Dev holds > 5%; bundles/snipers > 15% still held; deployer = serial launcher |
| 50–60s | Volume & socials glance | DexScreener txns/makers; X profile | Few makers, robotic trades; X account days old with bought followers |

**Instant-NO cheat list (no further analysis needed):**

- [ ] Mint authority active
- [ ] Freeze authority active
- [ ] Permanent delegate or unknown transfer hook (Token-2022)
- [ ] Honeypot / sell simulation fails / sell tax changeable
- [ ] LP unlocked (or lock expires within days)
- [ ] Single non-pool wallet > 10%
- [ ] You were sent the CA in an unsolicited DM
- [ ] "Guaranteed", "can't go down", "dev will buy back", "next 1000x" language

**Why it matters:** Hard rugs and honeypots happen in minutes. A one-minute routine done every time beats an
hour-long analysis done occasionally.

**Related:** 9.2 Hard rugs · 9.4 Honeypots · 6.5 Safety checkers · 16.1

---

## 16.3 — Wallet security checklist

**Level:** 🟢 Zero → 🟠 Advanced

**What it is / when to use it:** Set-up, daily and periodic hygiene to keep your funds from being drained.
Do the set-up once, the daily items every session, and the review monthly.

### Wallet architecture (set up once)

| Wallet | Holds | Connects to | Device |
|---|---|---|---|
| **Vault** | Long-term holdings, most of your net crypto | Almost nothing; only trusted, verified apps | Hardware wallet |
| **Trading** | Current trading bankroll only | Known DEXs/terminals | Hot wallet, dedicated browser profile |
| **Burner** | Small amounts for new/unknown sites, mints, airdrops | Anything risky | Hot wallet, ideally separate profile/device |
| **Bot wallet** | Only what the bot needs today | Telegram/terminal bot | Bot-generated — assume it could be compromised |

- [ ] Vault, trading and burner wallets use **different seed phrases** (not just different accounts on one seed).
- [ ] Profits are swept from trading → vault on a schedule (e.g. weekly or after any big win).

### Seed phrase & keys

- [ ] Seed phrase written **offline** (paper or metal plate) — never photographed, screenshotted, emailed, cloud-synced or stored in a password manager note you don't fully trust.
- [ ] Stored in at least two secure physical locations; consider a BIP-39 passphrase for the vault (and back that up separately).
- [ ] I know: **no legitimate person, app, support team or "validator" ever needs my seed phrase.**
- [ ] Hardware wallet bought direct from the manufacturer; device set up by me, seed generated on the device.
- [ ] Blind signing disabled on hardware wallet unless needed for a specific, verified action.

### Accounts & device

- [ ] Email used for exchanges has a unique password and **authenticator-app or hardware-key 2FA** (not SMS).
- [ ] Exchange accounts: 2FA, withdrawal address whitelist, anti-phishing code set.
- [ ] Mobile carrier: **SIM/port-out PIN** set; phone number removed as account-recovery method where possible. (→ 2.14)
- [ ] Password manager in use; no reused passwords.
- [ ] OS, browser and wallet extensions up to date; only necessary extensions installed.
- [ ] Separate browser profile for crypto; no random extensions in it.
- [ ] No cracked software, "trading tools", game cheats or unknown downloads on the crypto device (top malware vector).
- [ ] Never run files or "verification" scripts sent via Telegram/Discord (fake Collab.Land / Safeguard bots are a known drainer route). ⏳

### Every transaction

- [ ] Site URL checked (bookmark official sites; never click sponsored search results or DM links).
- [ ] Read the wallet prompt: is it a swap, an approval, a "setApprovalForAll", a Permit/Permit2 signature, or a Solana transaction moving more than expected?
- [ ] Use wallets with **simulation** (Phantom, Rabby etc.) and stop if the simulated balance change isn't what you expect. ⏳
- [ ] Full address verified (first **and** last characters and middle) — beware address poisoning; use the address book.
- [ ] Test transaction first for large transfers.

### Monthly review

- [ ] Revoke unused EVM approvals (revoke.cash or explorer approval checker) and Solana token delegates. ⏳
- [ ] Review Telegram bot wallets: withdraw idle funds; rotate if in doubt.
- [ ] Check for unknown tokens/NFTs in wallets — **don't interact** (hide them; never visit their sites).
- [ ] Re-confirm seed backups are intact and readable.

**Why it matters:** One bad signature can empty a wallet in seconds, and blockchain transactions can't be
reversed. Security mistakes cost more than bad trades.

**Related:** 2.2 Seed phrases · 2.8 Wallet architecture · 2.9 Approvals · 2.10 Drainers · 2.16 If you're hacked · 16.8

---

## 16.4 — Exit plan template

**Level:** 🔵 Beginner → 🟠 Advanced

**What it is / when to use it:** A fill-in plan completed **before** you buy. Meme coins move too fast to
decide exits in the moment; the plan removes greed (round-tripping) and fear (panic-selling the bottom).

### Fill-in template

```
TOKEN: ____________   CA: ______________________________   CHAIN: ______
DATE/TIME: __________  ENTRY MCAP: $________  ENTRY PRICE: ________
SIZE: ______ (SOL/ETH/$)  = ____% of bankroll   WALLET: trading / burner
THESIS (1 sentence): ______________________________________________
CATALYST / NARRATIVE STAGE: early / mid / late

TAKE-PROFIT LADDER
  TP1 @ ____x (mcap $______) → sell ____%  (goal: initials out)
  TP2 @ ____x (mcap $______) → sell ____%
  TP3 @ ____x (mcap $______) → sell ____%
  TP4 @ ____x (mcap $______) → sell ____%
  MOONBAG: ____% held with NO target (or trailing exit at ____% below peak)

INVALIDATION (I'm wrong if…)
  Price/mcap below: $______  → sell 100%
  TIME STOP: if not up ____% within ____ min/hours → exit
  RED-FLAG EXITS (sell immediately, no debate):
   [ ] Dev / top insider sells a large chunk
   [ ] LP removed or lock about to expire
   [ ] Mint/freeze/owner privilege used
   [ ] Main KOL/caller wallet dumps
   [ ] Socials deleted / TG locked / X account renamed
   [ ] Volume dies (< ____ % of entry-day volume)

EXECUTION
  Max slippage on sells: ____%   MEV protection: on/off
  Split exits into ____ chunks if price impact > 2–3%
  Gas reserve kept: ______
  Orders pre-placed? yes / no (tool: ________)
```

### Example ladder (illustrative, not a recommendation)

| Level | Multiple | Sell | Cumulative sold | Purpose |
|---|---|---|---|---|
| TP1 | 2x | 50% | 50% | Initials out — remaining position is "house money" |
| TP2 | 4x | 15% | 65% | Lock real profit |
| TP3 | 8x | 15% | 80% | Lock more |
| TP4 | 15x | 10% | 90% | Lock more |
| Moonbag | — | hold 10% | — | Optional lottery ticket, zero stress |
| Stop | −40 to −60% or invalidation | 100% of remaining | — | Capital preservation |

- [ ] Write down **in advance** what you'll do if it pumps 5x in 10 minutes (most people freeze or get greedy).
- [ ] Plan is shared with a trading buddy or written in the journal (accountability).
- [ ] After a TP hits, **don't re-buy higher** with the profits unless it's a fresh trade with a fresh checklist.

**Expert notes:** Meme stop losses often fill far below the trigger in thin liquidity — size so that a full
loss is acceptable rather than relying on stops. Selling into strength (green candles, high volume) gets
better fills than selling into a dump. On bonding curves, exiting near graduation can be crowded; plan for it.

**Why it matters:** The most common way experienced traders lose is not buying bad tokens — it's
watching good trades round-trip to zero.

**Related:** 8.5 Exit strategies · 8.6 Initials out & moonbags · 8.7 Stop losses · 14.4 Greed & round-tripping · 5.13 How to sell properly

---

## 16.5 — Trade journal template

**Level:** 🟡 Intermediate → 🔴 Expert

**What it is / when to use it:** A record of every trade and why you made it. Use it every trade, then
review weekly. It's also your **tax record** (→ 12.5).

### Per-trade log (spreadsheet columns)

| # | Date/time (UTC) | Chain | Token / CA | Source of idea | Setup type | Entry mcap | Size (native + £/$) | % bankroll | Checklist score | Exit mcap(s) | Fees (gas/tips/bot) | Realised PnL | R-multiple | Followed plan? (Y/N) | Emotion (1–5) | Tx hashes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | | | | | | | | | | | | | | | | |

*Setup types:* new launch snipe · bonding-curve play · graduation · momentum breakout · dip/second leg ·
narrative rotation · KOL/catalyst · long-term hold.

### Post-trade review (fill within 24h)

```
What was my thesis?                         __________________________
What actually happened?                     __________________________
Did I follow the pre-buy checklist?  Y / N  Which items did I skip? ____
Did I follow the exit plan?          Y / N  Where did I deviate? _____
What did I see too late?                    __________________________
Would I take this trade again?       Y / N
One rule to add/change:                     __________________________
```

### Weekly / monthly metrics

| Metric | Formula | This period |
|---|---|---|
| Trades | count | |
| Win rate | wins ÷ trades | |
| Average win | Σ wins ÷ #wins | |
| Average loss | Σ losses ÷ #losses | |
| **Expected value / trade** | (win% × avg win) − (loss% × avg loss) | |
| Profit factor | gross profit ÷ gross loss (> 1.5 is solid) | |
| Largest win as % of total profit | biggest win ÷ net profit | (if > 100%, you're net negative without one lucky trade) |
| Max drawdown | biggest peak-to-trough bankroll drop | |
| Fees as % of volume | total fees ÷ total traded | |
| Rule breaks | count of "Followed plan = N" | |
| PnL by setup type / source | group by | |

- [ ] Kill or shrink setups with negative EV over 30+ trades.
- [ ] Stop following sources (callers, groups) whose ideas are net negative.
- [ ] If rule breaks > 20% of trades, the problem is discipline, not strategy (→ 14.10).

**Why it matters:** Without data you can't tell skill from luck, and memory is biased toward wins.
Journals turn gambling into a measurable process — and keep you compliant at tax time.

**Related:** 8.15 Expected value · 8.16 Trade journaling · 12.5 Record-keeping · 12.6 Crypto tax software

---

## 16.6 — Daily routine

**Level:** 🔵 Beginner → 🟠 Advanced

**What it is / when to use it:** A time-boxed structure for each trading session so the market doesn't run
your day. Adapt timings; keep the limits.

### Before the session (10–20 min)

- [ ] Sleep, food, mood check — if tired, angry or chasing a loss, **don't trade today**.
- [ ] Set **session limits** now: max trades ____, max daily loss ____ (e.g. 3–5% of bankroll), hard stop time ____.
- [ ] Macro glance: BTC / ETH / SOL trend, major news, any big unlocks or events. Memes bleed when majors dump. (→ 7.5)
- [ ] Meta scan: what's trending on DexScreener/GMGN/X today? Which narratives are heating up or dying? (→ 7.2)
- [ ] Review watchlist & tracked wallets alerts; update the CAs (verified sources only).
- [ ] Check open positions against their exit plans; adjust only according to plan rules.

### During the session

- [ ] Every new trade passes 16.2 (minimum) or 16.1 (full) and has a 16.4 exit plan.
- [ ] Log each trade immediately (16.5).
- [ ] After **2–3 consecutive losses** → mandatory 30-minute break.
- [ ] Daily loss limit hit → **stop trading**, close the terminal. No "one more".
- [ ] After a big win → stop or cut size for the rest of the day (euphoria is as dangerous as tilt). (→ 14.11)
- [ ] Ignore DMs entirely; never click links from chats.

### After the session (10 min)

- [ ] Journal reviews for closed trades.
- [ ] Sweep excess profit from trading/bot wallets to vault (or off-ramp).
- [ ] Export/record tx hashes for tax.
- [ ] Note one lesson.

### Weekly / monthly

- [ ] Weekly metrics review (16.5); adjust rules, not just hopes.
- [ ] Monthly security review (16.3): approvals, bot wallets, backups.
- [ ] Monthly profit-taking to fiat/stables per your bankroll rules (→ 14.9).
- [ ] At least one full day off per week from charts and CT.

### Gambling-harm self-check (be honest)

- [ ] Am I trading money I need, borrowing, or hiding losses from people close to me?
- [ ] Am I unable to stop when I planned, or thinking about charts constantly?

If yes to any: pause and talk to someone. ⏳ UK: National Gambling Helpline (GamCare) **0808 8020 133**;
GAMSTOP doesn't cover crypto exchanges, so use exchange self-exclusion/limit tools. US: **1-800-GAMBLER**.
Crisis support: UK Samaritans **116 123**; US **988**. (→ 14.8)

**Why it matters:** Meme markets run 24/7 and are engineered to trigger dopamine. Routine and hard limits
protect both bankroll and mental health.

**Related:** 14.9 Bankroll management · 14.10 Rules & routines · 14.8 Gambling warning signs · 7.5 Correlation

---

## 16.7 — Launch checklist (for creators)

**Level:** 🟠 Advanced → 🔴 Expert

**What it is / when to use it:** For anyone creating a meme coin who wants to do it **honestly and legally**.
Use it weeks before launch. If you can't tick the honesty section, don't launch.

> ⚠️ This is general education, not legal or tax advice. Rules differ by country and change fast. ⏳
> Get advice from a lawyer and accountant in your jurisdiction before launching.

### A. Purpose & honesty

- [ ] I can state publicly, truthfully: "This is a meme coin with no intrinsic value or expectation of profit."
- [ ] I am not promising returns, buybacks, price floors, "utility" I won't deliver, partnerships, or listings.
- [ ] I am not using a real person's name, likeness, brand or trademark without permission (impersonation/IP risk).
- [ ] I am prepared for the token to go to zero and for people to lose money — and I'll be honest about that.

### B. Legal & regulatory ⏳

- [ ] **UK:** Crypto promotions to UK consumers fall under the FCA financial promotions regime (since Oct 2023) — they must be made/approved by an authorised or registered firm, with risk warnings and cooling-off rules. Unlawful promotion is a criminal offence. Check current FCA rules and the new UK cryptoasset regime timeline.
- [ ] **EU:** MiCA (in force for crypto-asset offers since 30 Dec 2024) can require a crypto-asset **white paper** notified to a regulator when offering to the public, unless an exemption applies. Get advice on whether you're an "offeror".
- [ ] **US:** SEC staff said in Feb 2025 that typical meme coins are generally not securities — that is a staff view, not a safe harbour, and fraud, manipulation and false statements remain illegal (DOJ, CFTC, FTC, state AGs). Adding staking/revenue promises can change the analysis.
- [ ] Sanctions: don't accept funds from or target sanctioned jurisdictions/persons.
- [ ] Geo-restrict marketing (and front-end if needed) where you can't comply.
- [ ] Terms/disclaimer page: no investment promise, risks, no affiliation claims.

### C. Tax & records ⏳

- [ ] Creator fees, dev allocation sales and any tokens you receive are likely **taxable** (often as income or capital gains depending on country and facts).
- [ ] Record every wallet, transaction and fee from day one (16.5); use crypto tax software. (→ 12.5, 12.6)
- [ ] Set aside tax from profits in stablecoins/fiat as you go.

### D. Tokenomics & disclosure

- [ ] **No insider bundling.** No hidden wallets buying in the launch block; no Jito-bundled supply grabs.
- [ ] If I buy at launch, I **disclose the dev wallet address and amount** publicly before/at launch.
- [ ] Any team/marketing allocation is small, disclosed, and **locked/vested** with public proof.
- [ ] No pre-arranged allocations or discounted OTC deals to KOLs; if any exist, they're disclosed.
- [ ] Supply, decimals, and distribution published and verifiable on-chain.
- [ ] Commit publicly to how and when (if ever) I'll sell — and stick to it (e.g. "max X% per week, announced in advance").

### E. Contract & technical

- [ ] Use a standard, audited token program/launchpad; no custom hidden functions.
- [ ] **Mint authority revoked**, **freeze authority revoked** (Solana) / **ownership renounced**, no blacklist/pause/adjustable tax (EVM).
- [ ] No risky Token-2022 extensions (permanent delegate, transfer hooks) unless fully justified and disclosed.
- [ ] EVM: source code **verified** on the explorer; not upgradeable.
- [ ] Tested on devnet/testnet; metadata (name, ticker, image, links) correct and immutable where possible.
- [ ] Launch keys on a clean device; treasury in a **multisig** if there is one.

### F. Liquidity

- [ ] Launchpad graduation handled by the platform, **or** LP **burned** (or locked long-term with public proof).
- [ ] No plan to pull, migrate or "upgrade" liquidity without community notice.

### G. Marketing & community

- [ ] **All paid promotions disclosed** as ads (UK: ASA/CAP rules + FCA regime; US: FTC Endorsement Guides — "#ad"/"paid"). Make KOLs disclose too.
- [ ] **No** volume bots, wash trading, bump bots, fake followers or bot raids presenting as organic demand.
- [ ] Official links listed in one place; pinned anti-scam notice ("admins never DM first").
- [ ] Moderators briefed; no price promises in the chat.
- [ ] Plan for a graceful handover if you step away (announce it; enable an honest CTO) — don't disappear.

### H. Never do (these are how creators end up sued, prosecuted or banned)

- [ ] ❌ Rug (pull LP, mint and dump, abandon after selling)
- [ ] ❌ Secret bundles/snipes, hidden dev wallets
- [ ] ❌ Undisclosed paid shills, coordinated pump-and-dumps
- [ ] ❌ Fake volume/holders, fake partnerships, fake celebrity endorsements
- [ ] ❌ Selling to your community while telling them you're holding

**Why it matters:** Regulators, prosecutors and on-chain sleuths increasingly trace launches back to
wallets and people. Honest launches protect your community — and you.

**Related:** 10.14 Launching a token responsibly · 11.13 Ethics & disclosure · 12.10 Legal risk for creators · 12.11 Legal risk for promoters · 4.10 · 4.11

---

## 16.8 — "I've been scammed" emergency checklist

**Level:** 🟢 Zero → 🟡 Intermediate (read **before** you need it)

**What it is / when to use it:** Step-by-step actions after a drainer, phishing, seed leak, rug, or
investment scam. Act calmly but fast — attackers often come back for what's left. ⏳ Agency names,
URLs and phone numbers change: verify on official government sites.

### First 15 minutes — stop the bleeding

- [ ] **Stop.** Don't sign anything else. Disconnect the wallet from all sites. Don't click any "fix it" link.
- [ ] If you suspect **malware** (you ran a file, a script, a fake bot "verification"): disconnect that device from the internet; assume **every** wallet, password and session on it is compromised.
- [ ] On a **clean device** (different phone/computer, never infected), create a **brand-new wallet with a new seed phrase**.
- [ ] Move remaining assets from the compromised wallet to the new one — highest value first. If the **seed phrase/private key** leaked, revoking approvals is NOT enough: migrate everything.
- [ ] If an **approval/Permit** was the problem (seed not leaked): **revoke approvals** immediately (revoke.cash / explorer approval checkers on EVM; revoke token delegates on Solana via your wallet or a reputable tool). ⏳
- [ ] If a "sweeper" bot steals any gas you send to a compromised EVM wallet, stop sending gas — get advice from reputable, free community security resources rather than paying strangers.
- [ ] Move CEX funds to safety: change exchange password, reset 2FA, review API keys and withdrawal whitelist.

### First 24 hours — lock down accounts

- [ ] Change email password(s) and enable app/hardware-key 2FA; sign out all sessions.
- [ ] Change passwords for exchanges, Telegram, X, Discord, password manager.
- [ ] Telegram: Settings → Devices → terminate all other sessions; set a 2-step password.
- [ ] Mobile carrier: add/confirm SIM/port-out PIN (if a SIM swap is suspected, call the carrier now).
- [ ] Revoke Telegram trading bots' access / withdraw from bot wallets; rotate bot wallets.
- [ ] Wipe/reinstall the infected device before using it for crypto again.

### Document everything

- [ ] Victim wallet address(es), scammer address(es), **tx hashes/signatures**, dates/times (UTC).
- [ ] Screenshots: website URL, chats, usernames, adverts, the "support" person's profile.
- [ ] Amounts lost in crypto and £/$ value at the time.
- [ ] A short written timeline while memory is fresh.

### Report it ⏳

| Where | Who to report to |
|---|---|
| UK (England, Wales, NI) | **Action Fraud** — actionfraud.police.uk / 0300 123 2040 (⏳ being replaced by the new **Report Fraud** service — use whichever is live) |
| UK (Scotland) | **Police Scotland** — 101 |
| UK (FCA scam warnings) | Report scam firms/promotions to the FCA |
| US | **FBI IC3** — ic3.gov; also **FTC** — reportfraud.ftc.gov; your state Attorney General; CFTC/SEC tips for manipulation |
| Canada | Canadian Anti-Fraud Centre |
| Australia | ReportCyber (cyber.gov.au) and Scamwatch |
| EU / elsewhere | Your national police cybercrime/fraud unit |
| On-chain | Report addresses on **Chainabuse**; flag on the relevant explorer if supported |
| Where funds went | If stolen funds hit a **CEX** or a **stablecoin** (USDT/USDC), notify that exchange/issuer with tx hashes and your police reference — freezes usually need law-enforcement requests, so report fast |
| Bank / card | If you paid by card/bank transfer (e.g. to a fake platform), call your bank immediately |

- [ ] Get a crime reference number — exchanges, insurers and tax authorities may ask for it.

### Do NOT

- [ ] ❌ Pay any "**recovery service**", "hacker", "blockchain investigator" or "lawyer" who contacts you, or who demands upfront fees/crypto. These are almost always **second scams** (→ 9.12). Real police and agencies never ask for crypto.
- [ ] ❌ Share your seed phrase with anyone "to help".
- [ ] ❌ Interact with tokens/NFTs the scammer sends afterwards.
- [ ] ❌ Revenge-trade to win it back (→ 14.5).

### Aftermath

- [ ] Tax: losses from scams/rugs may be claimable in some situations (UK: e.g. negligible-value claims; US: rules are narrow — 2025 IRS guidance suggested some profit-motivated scam losses may be deductible). Ask a tax professional. ⏳
- [ ] Write the lesson into your security checklist (16.3).
- [ ] Talk to someone. Losing money to a scam is common and not a personal failing. UK Samaritans **116 123**; US **988**; UK Victim Support **08 08 16 89 111**. ⏳

**Why it matters:** Crypto transfers are irreversible, so speed and correct order matter: secure what's left
first, then document, then report — and never fall for the recovery scam that follows.

**Related:** 2.16 What to do if you're hacked · 2.10 Drainers · 9.12 Fake support & recovery scams · 12.5 Record-keeping · 14.12 Dealing with big losses

---

## 16.9 — Quick decision flowchart

**Level:** 🔵 Beginner → 🔴 Expert

**What it is / when to use it:** The whole buy decision in one picture. Run through it for every trade; if
any branch says NO, the answer is no.

```mermaid
flowchart TD
    A([New token idea]) --> B{Am I calm, within daily<br/>loss & trade limits?}
    B -- No --> X1[STOP — no trade today]
    B -- Yes --> C{CA verified from<br/>official source?}
    C -- No --> X2[NO TRADE — likely copycat/scam]
    C -- Yes --> D{Mint & freeze revoked /<br/>owner renounced / no bad extensions?}
    D -- No --> X3[NO TRADE — code can rug you]
    D -- Yes --> E{Sellable? Tax ≤ 5%<br/>and not changeable?}
    E -- No --> X4[NO TRADE — honeypot risk]
    E -- Yes --> F{LP burned/locked or<br/>still on bonding curve?}
    F -- No --> X5[NO TRADE — liquidity can be pulled]
    F -- Yes --> G{Top-10 < 30%, dev < 5%,<br/>bundles/snipers < 15%?}
    G -- No --> X6[SKIP or tiny size only]
    G -- Yes --> H{Volume organic?<br/>Socials real? Narrative clear?}
    H -- No --> X6
    H -- Yes --> I{Can I exit my size with<br/>< 3% price impact?}
    I -- No --> J[Reduce size until yes]
    J --> I
    I -- Yes --> K{Exit plan written?<br/>Size ≤ 1–2% bankroll?}
    K -- No --> L[Write 16.4 plan first]
    L --> K
    K -- Yes --> M([BUY from trading/burner wallet])
    M --> N[Place TPs · Journal · Monitor red-flag exits]
```

**Plain-text version:**

```
Calm & within limits? ──no──> STOP
        │yes
CA verified? ──no──> NO
        │yes
Authorities revoked / renounced? ──no──> NO
        │yes
Sellable, low fixed tax? ──no──> NO
        │yes
LP burned/locked (or on curve)? ──no──> NO
        │yes
Holders/dev/bundles OK? ──no──> SKIP / tiny
        │yes
Organic volume + real socials + clear narrative? ──no──> SKIP / tiny
        │yes
Exit impact < 3% at my size? ──no──> shrink size
        │yes
Exit plan + size ≤ 1–2%? ──no──> write plan first
        │yes
BUY → set TPs → journal → watch red-flag exits
```

**Why it matters:** Under FOMO people skip steps. A flowchart makes the order non-negotiable: safety first,
opportunity second, sizing and exits always.

**Related:** 16.1 · 16.2 · 16.4 · 9.15 Master red-flag checklist · 14.2 FOMO

---

**Related sections:** [00 — Roadmap](00-ROADMAP.md) · [06 — Research](06-research-analysis.md) · [08 — Strategies](08-trading-strategies.md) ·
[09 — Scams](09-scams-risks.md) · [14 — Mindset](14-mindset-bankroll.md) · [15 — Glossary](15-glossary.md)
