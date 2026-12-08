# 12 — Tax, Legal & Regulation

> Tax and law are where meme coin traders get hurt *after* the trade: surprise tax bills, frozen bank transfers, and legal exposure for creators and promoters. This section explains how meme coins are taxed (with a deep focus on the **UK**), how regulators (SEC, FCA, EU MiCA) view them, and what is illegal.
>
> ⚠️ **General information only — not tax, legal or financial advice.** Rules differ by country and change often. Figures marked ⏳ (rates, allowances, thresholds, dates) must be checked against official sources (GOV.UK/HMRC, FCA, IRS, your national tax authority) or confirmed with a qualified adviser before you rely on them. Written December 2026.

**Contents**
12.1 Why tax matters even for small trades · 12.2 UK tax (HMRC, CGT, income) · 12.3 US tax (IRS) · 12.4 EU & other jurisdictions · 12.5 Record-keeping · 12.6 Crypto tax software · 12.7 Regulators' view of meme coins (SEC, FCA, MiCA) · 12.8 Market manipulation & insider-trading law · 12.9 KYC/AML on exchanges & off-ramps · 12.10 Legal risk for token creators · 12.11 Legal risk for promoters/KOLs

---

## 12.1 — Why tax matters even for small trades

**Level:** 🔵 Beginner

**What it is:** In most countries, every time you sell, swap or spend a meme coin you make a **disposal** — a taxable event that produces a gain or loss. Meme coin trading typically involves hundreds or thousands of small swaps, each of which may need to be calculated.

**What it's used for:** Understanding this early prevents three common disasters: (1) owing tax on gains you've since lost (you "round-tripped" but the earlier disposals were still taxable); (2) not being able to reconstruct records later; (3) penalties and interest from a tax authority that already has your exchange data.

**How to use it:**
1. Assume **crypto-to-crypto swaps are taxable** (true in the UK, US and many other countries — SOL → BONK is a disposal of SOL).
2. Keep records from day one (→ 12.5), including every wallet and bot you use.
3. Set aside a portion of realised profits for tax in stablecoins or fiat, not in more meme coins.
4. Track losses too — in many countries they can offset gains, but often only if you report/claim them.
5. Use tax software (→ 12.6) or an accountant before the filing deadline, not after.

**Why it's good:** Getting this right lets you use losses efficiently, avoid penalties, and sleep at night. Correct records also help prove source of funds when banks ask (→ 12.9).

**Why it's bad / risks:** Classic trap: a trader turns £1,000 into £60,000 in March, swaps it all into other memes, and loses most of it by May. The gains realised on the profitable disposals are still taxable for the tax year in which they happened, even though the money is gone. Exchanges increasingly report user data to tax authorities (the OECD **Crypto-Asset Reporting Framework, CARF**, and the EU's **DAC8** apply from 1 January 2026 in participating jurisdictions, with first data exchanges in 2027 ⏳).

**Expert notes:** "It's only small trades" doesn't help — thousands of small swaps can add up to large gains, and some countries require reporting based on *proceeds* (total sale value), not just profit. Hacks, rugs and scams usually do **not** automatically create a deductible loss; the treatment is specific and restrictive (→ 12.2, 12.3).

**Related:** → 12.2 UK tax · 12.5 Record-keeping · 12.6 Crypto tax software · 14.11 Dealing with big wins

---

## 12.2 — UK tax (HMRC, CGT, income)

**Level:** 🟠 Advanced

> **General information, not tax advice.** Based on HMRC's published approach (the HMRC *Cryptoassets Manual*) as understood in December 2026. Rates and allowances marked ⏳ change — check GOV.UK before filing, and consider a qualified adviser for large or complex situations.

**What it is:** HMRC (HM Revenue & Customs) treats cryptoassets such as meme coins as **property / chargeable assets**, not currency. For most individuals, buying and selling meme coins is taxed under **Capital Gains Tax (CGT)**. Some receipts (mining, some staking, airdrops received for doing something, creator fees, employment payments) are **Income Tax** instead. Only in rare cases is an individual treated as *trading* (→ below).

**What it's used for:** Working out what you owe for each UK tax year (**6 April to 5 April**) and how to report it.

### A. What counts as a disposal (CGT event)
- Selling a token for GBP or other fiat.
- **Swapping one token for another** (including into stablecoins) — each swap is a disposal valued in GBP at the time.
- Using a token to pay for goods or services.
- Giving tokens away (gifts to a **spouse or civil partner** you live with are "no gain, no loss" — no CGT at that point).
- Moving tokens between your *own* wallets is **not** a disposal (but keep records — fees paid in tokens can themselves be small disposals).

### B. Rates and allowance ⏳
- **Annual exempt amount (AEA):** **£3,000** for individuals for 2024-25, 2025-26 and 2026-27 ⏳ (it was £12,300 until 2022-23 and £6,000 in 2023-24).
- **CGT rates on crypto:** **18%** on gains falling within your unused basic-rate income-tax band and **24%** above it, for disposals on or after **30 October 2024** ⏳ (before that, 10% / 20%; 2024-25 is therefore a split year).
- Gains are added on top of your income to see which rate applies, so a salary plus a big meme win can push most of the gain into 24%.

### C. Matching rules: same-day, 30-day ("bed and breakfasting"), and the pool
Meme coins of the same type (same token/contract) are **fungible**, so HMRC uses share-style matching rules — you cannot pick which "lot" you sold. When you dispose of a token, the cost is matched in this order:
1. **Same-day rule:** match against acquisitions of the same token **on the same day**.
2. **30-day rule ("bed and breakfasting" rule):** then match against acquisitions of the same token in the **30 days *after*** the disposal (first-in, first-out within that window). This stops you selling to crystallise a loss and immediately buying back.
3. **Section 104 pool:** anything left is matched against the **pooled average cost** of all other holdings of that token.

*Worked example (simplified):* You buy 1,000,000 WIF-like tokens for £1,000 in January (pool: 1,000,000 tokens, £1,000). In June you buy 1,000,000 more for £3,000 (pool: 2,000,000, £4,000 — average £0.002 each). In August you sell 500,000 for £2,500. No same-day or 30-day buys, so cost comes from the pool: 500,000 × £0.002 = £1,000. Gain = £2,500 − £1,000 − fees = ~£1,500. Pool after: 1,500,000 tokens, £3,000.

*30-day trap:* Sell a token at a loss on 1 March, buy it back on 10 March → the disposal is matched against the 10 March purchase, not your original cost, so the loss largely disappears.

### D. Allowable costs
- Purchase price (in GBP at the time), **transaction fees**, exchange fees, network/gas fees and priority fees directly attributable to acquisition or disposal, and reasonable costs of valuing gains. You **cannot** deduct general costs such as subscriptions to trading terminals or hardware wallets against capital gains.

### E. Losses
- Capital losses offset gains in the same year (current-year losses must be used even if that "wastes" the AEA).
- Unused losses carry forward indefinitely **but must be claimed (reported) within 4 years** of the end of the tax year in which they arose.
- Brought-forward losses are used only to reduce gains down to the AEA.
- **Rugs, worthless tokens:** a token that becomes practically worthless may support a **negligible value claim**, treating it as sold and reacquired at (near) nil, crystallising the loss. HMRC's view is that theft/scam losses are generally **not** disposals, and losing private keys is not a disposal by itself — but a negligible value claim may be possible where the asset itself is worthless. Get advice for large amounts.

### F. Income tax cases
- **Airdrops:** generally income if received in return for doing something (a service/task); unsolicited airdrops are generally not income on receipt, but later disposal is subject to CGT.
- **Mining / staking rewards:** generally miscellaneous income (or trading income if at business scale); HMRC has consulted on DeFi lending/staking, including a "no gain, no loss" approach for some arrangements ⏳ — check current status.
- **Creator fees / dev rewards / KOL payments in tokens:** generally income (possibly self-employment/trading income) valued in GBP when received.
- **Paid in crypto by an employer:** PAYE and National Insurance may apply.

### G. Trading vs investment
HMRC applies the traditional **"badges of trade"** (frequency, organisation, intention, how the activity is financed, etc.). HMRC's published view is that it would be **unusual** for an individual buying and selling cryptoassets to be trading — it likens most activity to gambling or personal investment. Even very frequent meme coin trading is usually still CGT. If you *are* trading, profits fall under Income Tax and National Insurance (higher rates), though losses may be usable more flexibly. Don't self-assess as a trader to get a better outcome without professional advice.

### H. Reporting and deadlines ⏳
- You generally need to report if your total gains exceed the AEA, **or** your total disposal **proceeds exceed £50,000** in the year (even if gains are below £3,000), or if you're already in Self Assessment and have chargeable gains.
- **Self Assessment:** register by **5 October** after the tax year if you're new; online return and payment due **31 January** following the end of the tax year. Self Assessment returns include **specific cryptoasset entries** in the capital gains pages ⏳.
- Alternatively HMRC's "report and pay Capital Gains Tax" service can be used in some cases if you're not in Self Assessment ⏳.
- Undeclared past gains: HMRC operates a **Cryptoasset Disclosure** route (via the Digital Disclosure Service). Voluntary disclosure normally gives much lower penalties than being caught.
- HMRC sends "nudge" letters to people it believes hold crypto, using data from exchanges. Under **CARF**, UK-based crypto service providers must collect user details from **1 January 2026** and report to HMRC from 2027 ⏳.

### I. Record keeping
HMRC expects you to keep, for each transaction: token type, date, whether bought/sold/swapped, number of units, GBP value, fees, cumulative pool cost, wallet addresses, and exchange records/bank statements. Keep records well beyond the minimum statutory period — HMRC can generally look back 4 years, 6 for carelessness, and up to 20 for deliberate behaviour. (→ 12.5)

### J. FCA rules relevant to UK users
- **Financial promotions regime (since 8 October 2023):** promotions of cryptoassets to UK consumers must be made or approved by an **FCA-authorised firm**, or made by a **cryptoasset business registered with the FCA** under the Money Laundering Regulations, and must include the prescribed risk warning ("Don't invest unless you're prepared to lose all the money you invest. This is a high-risk investment and you should not expect to be protected if something goes wrong."), a **24-hour cooling-off** period for first-time investors with a firm, an **appropriateness assessment**, and **no incentives to invest** (e.g. refer-a-friend bonuses). It applies to promotions *communicated to* people in the UK, even from overseas. Communicating an unlawful financial promotion can be a **criminal offence** under section 21 FSMA (up to 2 years' imprisonment and/or a fine). This matters for KOLs, Telegram callers and token teams targeting UK audiences (→ 12.11).
- **FCA stance:** the FCA repeatedly warns that cryptoassets are high-risk and largely unregulated, that you should be prepared to lose all your money, and that **FSCS** (compensation) and **Financial Ombudsman** protections generally don't apply. FCA "registration" of a crypto firm is for anti-money-laundering purposes only — not endorsement. The FCA publishes a **Warning List** of unauthorised firms. In December 2024 pump.fun restricted UK users after an FCA warning.
- **New UK cryptoasset regime ⏳:** the FCA published final rules in 2026 for a full authorisation regime (trading platforms, intermediaries, admissions & disclosures, and a **crypto market abuse regime**) due to apply from **25 October 2027** ⏳. Retail access to crypto exchange-traded notes (ETNs) on recognised UK exchanges has been allowed since October 2025; the retail ban on crypto derivatives remains ⏳.

**How to use it (step by step):**
1. Export every exchange, wallet and bot transaction history for the tax year (and prior years for pool history).
2. Load into UK-aware tax software (→ 12.6) that implements same-day/30-day/s104 rules.
3. Fix missing prices, internal transfers and unknown tokens (airdropped spam should be marked, not treated as income).
4. Review gains/losses; consider negligible value claims for dead tokens.
5. Report via Self Assessment by 31 January; pay any CGT.
6. Keep the full report and raw data.

**Why it's good:** Clear rules once understood; losses carry forward; spouse transfers and AEA provide small planning opportunities; correct reporting protects you from penalties.

**Why it's bad / risks:** The AEA is now small (£3,000 ⏳), so even modest meme profits create liabilities; swaps between tokens are taxable; the 30-day rule catches loss-harvesting; scam losses usually aren't deductible; HMRC receives increasing exchange data. Penalties for careless or deliberate errors can be up to 100% of the tax (more for offshore matters), plus interest.

**Expert notes:** Each distinct token (including wrapped vs native versions, or migrated tokens after a "v2") may be a separate pool — migrations and relaunches can create disposals. Very small "dust" and spam airdrops are best ignored as income but tracked so pools stay correct. If gains are large, consider timing disposals across tax years and using a spouse's AEA (genuine outright transfers only). Seek professional advice for DeFi, liquidity pools, creator income or non-UK residence.

**Related:** → 12.5 Record-keeping · 12.6 Crypto tax software · 12.7 Regulators' view · 12.9 KYC/AML · 12.11 Legal risk for promoters

---

## 12.3 — US tax (IRS)

**Level:** 🟡 Intermediate

> General information, not tax advice. ⏳ US rules change frequently.

**What it is:** The IRS treats digital assets as **property** (Notice 2014-21). Selling, swapping or spending meme coins triggers capital gains or losses; receiving tokens as payment, staking rewards or certain airdrops is ordinary income at fair market value when you gain control (Rev. Rul. 2023-14 covers staking).

**What it's used for:** Determining federal tax on US persons (citizens are taxed on worldwide income even if living abroad).

**How to use it:**
1. Answer the **digital asset question** on Form 1040 truthfully.
2. Report each disposal on **Form 8949** and summarise on **Schedule D**.
3. **Short-term** (held ≤ 1 year) gains are taxed at ordinary income rates (10–37% ⏳); **long-term** (> 1 year) at 0/15/20% ⏳, plus possibly the 3.8% Net Investment Income Tax and state tax.
4. Net capital losses offset gains; up to **$3,000** per year of excess loss can offset ordinary income, with the rest carried forward.
5. Track basis **per wallet/account** — from 1 January 2025 the IRS requires wallet-by-wallet (rather than universal) basis tracking ⏳.
6. Expect **Form 1099-DA** from US brokers: gross proceeds reporting for transactions from 2025, with cost-basis reporting for covered assets acquired from 2026 ⏳. (A separate rule extending broker reporting to DeFi front-ends was repealed by Congress in April 2025.)

**Why it's good:** Long-term rates reward holding > 1 year; losses can offset income partly; currently the **wash-sale rule does not apply to crypto** (it applies to securities), so selling at a loss and rebuying immediately is generally allowed ⏳ — proposals to change this have recurred.

**Why it's bad / risks:** Most meme coin trading is short-term, taxed at full income rates. Scam and theft losses for personal investments are heavily restricted (an IRS Chief Counsel memo in 2025 suggested some profit-motivated scam losses may be deductible — fact-specific). State taxes can add materially. Penalties for unreported income apply.

**Expert notes:** Airdrops and "free" tokens can create income you owe tax on even if you never sell. Specific identification of lots is permitted if you keep adequate records; otherwise FIFO applies. Non-US readers trading on US platforms may still face US reporting forms (e.g. W-8BEN).

**Related:** → 12.1 Why tax matters · 12.5 Record-keeping · 12.6 Crypto tax software

---

## 12.4 — EU & other jurisdictions

**Level:** 🟡 Intermediate

> Snapshot only. Every rate below is ⏳ — verify locally.

**What it is:** Tax on crypto is set nationally, so treatment varies enormously. The EU harmonises *regulation* (MiCA → 12.7) and *reporting* (**DAC8**, from 1 January 2026), not tax rates.

**What it's used for:** Understanding broad models if you live in, move to, or compare jurisdictions.

**How to use it — common models (illustrative ⏳):**
1. **Holding-period exemption:** **Germany** — private disposals held over **1 year** are tax-free; shorter-term gains taxed at income rates, with a small annual exemption (€1,000 total private sale gains from 2024 ⏳). **Portugal** — gains on crypto held ≥ 365 days generally exempt; shorter at 28% (since 2023) ⏳.
2. **Flat tax:** **France** — flat 30% on crypto disposals into fiat/goods; crypto-to-crypto swaps generally not taxable events ⏳. **Italy** — substitute tax on crypto gains (26% in 2025, legislated rise to 33% from 2026 ⏳).
3. **Progressive / savings rates:** **Spain** — savings income scale (roughly 19–30% ⏳). 
4. **Wealth-based:** **Netherlands** — "Box 3" deemed-return tax on wealth, including crypto (system under reform ⏳). **Switzerland** — private investors' capital gains generally tax-free but wealth tax applies; professional traders taxed on income.
5. **Other notable:** **Australia** — CGT with a 50% discount for assets held > 12 months; **Canada** — 50% inclusion rate for capital gains ⏳; **UAE** — no personal income tax; **Singapore** — no CGT for genuine investors (traders may be taxed on income).

**Why it's good:** Some jurisdictions reward long-term holding or don't tax gains; knowing this matters if you relocate.

**Why it's bad / risks:** Moving countries for tax reasons has complex residency and exit-tax rules (and the UK has "temporary non-residence" rules that can tax gains realised abroad if you return within five years ⏳). Information exchange (CARF/DAC8) makes non-reporting increasingly visible.

**Expert notes:** Meme coin traders rarely qualify for long-holding exemptions because of turnover. Residency tests are fact-heavy — never assume you've "left" a tax system without advice.

**Related:** → 12.2 UK tax · 12.3 US tax · 12.7 MiCA

---

## 12.5 — Record-keeping

**Level:** 🔵 Beginner

**What it is:** Keeping a complete, accurate history of every acquisition, disposal, transfer, fee and income receipt, with values in your home currency at the time.

**What it's used for:** Calculating tax correctly, defending your figures if audited/enquired into, proving **source of funds** to banks and exchanges, and claiming losses.

**How to use it:**
1. **List every wallet and account** (each Phantom/MetaMask address, burner wallets, Telegram bot wallets, trading terminal wallets, CEX accounts).
2. **Export regularly** (monthly/quarterly): CEX CSVs, wallet histories via explorers, bot trade logs. Exchanges and bots shut down — download before they do.
3. Record for each transaction: date/time (UTC), token and contract address, quantity, counter-asset, GBP (or home currency) value, fees, tx hash, wallet.
4. **Label internal transfers** between your own wallets so software doesn't treat them as disposals.
5. Keep **bank statements** showing fiat in/out.
6. Store securely (encrypted backup) and keep for many years.

**Why it's good:** Turns tax season from impossible into routine; protects you in an HMRC/IRS enquiry; speeds up bank source-of-funds checks.

**Why it's bad / risks:** Meme trading generates enormous volumes of transactions across many wallets — missing one bot wallet can break pool calculations. Obscure tokens often have no reliable historical price feed, so you may need to derive values from the swap itself (e.g. SOL amount × SOL/GBP price).

**Expert notes:** For swaps, value the disposal using the more reliable side of the trade (usually SOL/ETH/USDC rather than an illiquid meme). Document your valuation method and apply it consistently. Save screenshots/notes for rugs and scams (dates, contract, evidence) to support negligible value claims or police reports.

**Related:** → 12.2 UK tax · 12.6 Crypto tax software · 16.5 Trade journal template

---

## 12.6 — Crypto tax software

**Level:** 🔵 Beginner

**What it is:** Services that import exchange and wallet data, match transactions, price them, and produce tax reports. Common examples ⏳: **Koinly**, **CoinLedger**, **CoinTracker**, **Recap** (UK-focused), **Crypto Tax Calculator**, **ZenLedger**, **TokenTax**, **Awaken** (strong on Solana/DeFi).

**What it's used for:** Doing the heavy lifting of thousands of meme coin swaps, applying country-specific rules (e.g. UK same-day/30-day/s104 pooling), and generating HMRC- or IRS-ready reports.

**How to use it:**
1. Choose software that explicitly supports your country's rules **and** your chains (Solana support quality varies a lot).
2. Connect wallets by **public address** and exchanges by **read-only API keys** or CSVs. **Never** enter a seed phrase or give withdrawal permissions.
3. Review "missing cost basis", "unknown token" and "uncategorised" warnings; mark internal transfers.
4. Spot-check a few calculations by hand.
5. Export the report, keep a copy, and file (or hand to an accountant).

**Why it's good:** Saves dozens of hours; reduces errors; handles complex matching rules.

**Why it's bad / risks:** Garbage in, garbage out — mis-labelled transfers or missing wallets produce wrong numbers. Pricing of tiny-cap tokens is often wrong. Subscription tiers by transaction count can be expensive for active traders. Fake "tax tools" and phishing apps asking for seed phrases exist.

**Expert notes:** Run reports early in the tax year to understand your position, not just at deadline. Bot-heavy trading (e.g. via Telegram bots) can create huge transaction counts and odd transaction types — check those carefully. If figures are material, pay an accountant to review the software output.

**Related:** → 12.5 Record-keeping · 2.11 Phishing & fake sites · 5.7 Telegram trading bots

---

## 12.7 — Regulators' view of meme coins (SEC, FCA, MiCA)

**Level:** 🟠 Advanced

**What it is:** How major regulators classify and treat meme coins — mainly whether they are **securities/regulated investments**, and what rules apply to platforms and promoters.

**What it's used for:** Understanding legal risk for buyers, creators, exchanges and promoters, and why consumer protections are thin.

**How to use it — key positions:**

1. **US — SEC Staff Statement on Meme Coins (27 February 2025):** The SEC's Division of Corporation Finance said that transactions in meme coins *of the type described* — crypto assets inspired by internet memes, characters, current events or trends, bought for entertainment, social interaction and cultural purposes, with value driven by market demand and speculation, and with no expectation of profit from the managerial efforts of others — **do not involve the offer and sale of securities** under federal securities law. Limits: it is a **staff statement, not a rule** (no legal force, not binding on the Commission or courts); it does **not** protect products labelled "meme coins" that are really securities (e.g. promised returns, profit-sharing, development roadmaps used to sell); and **fraud remains illegal** under other laws (state law, CFTC, DOJ wire fraud). Commissioner Caroline Crenshaw issued a dissenting response the same day. The CFTC may still assert jurisdiction over meme coins as commodities for fraud/manipulation.
2. **UK — FCA:** meme coins are generally **unregulated cryptoassets** (not "specified investments") for conduct purposes today, but: their *promotion* is regulated (financial promotions regime since October 2023); crypto firms must register for AML; and a full regime including market abuse rules is scheduled for **25 October 2027** ⏳. The FCA's consumer message: high risk, you could lose everything, no FSCS/FOS protection (→ 12.2 J).
3. **EU — MiCA (Markets in Crypto-Assets Regulation, Regulation (EU) 2023/1114):** fully applicable since **30 December 2024** (stablecoin rules from 30 June 2024; transitional periods for existing firms ended no later than 1 July 2026 ⏳). Meme coins are typically "**other crypto-assets**" under **Title II**: offering them to the public or seeking admission to a trading platform generally requires a **crypto-asset white paper** with risk disclosures, notified to the national regulator — though exemptions exist (e.g. free offers, offers to fewer than 150 persons per member state, offers below €1 million over 12 months). Crypto-asset service providers (CASPs) need authorisation and can passport across the EU. **Title VI market abuse rules** (insider dealing, unlawful disclosure, manipulation) apply to crypto-assets admitted to trading on EU platforms.
4. **Others:** most regulators (e.g. Singapore's MAS, Hong Kong's SFC, Australia's ASIC) issue strong retail warnings and focus on licensing platforms rather than individual meme coins.

**Why it's good:** Clarity helps — the SEC statement reduced uncertainty for US users and platforms; MiCA gives EU users disclosures and licensed venues; UK promotion rules curb the worst marketing.

**Why it's bad / risks:** "Not a security" also means **no securities-law protections** for buyers (no disclosure duties, no SEC-style remedies). Regulatory positions shift with political leadership (US policy changed markedly in 2025) ⏳. Offshore launchpads may ignore all of this.

**Expert notes:** Watch for the line between "meme" and "investment contract": profit promises, staking yields from project revenue, team roadmaps and buyback promises can pull a token out of the SEC staff statement's description. Pending US market-structure legislation (e.g. the CLARITY Act, which passed the House in 2025) may reshape SEC/CFTC jurisdiction ⏳.

**Related:** → 12.2 UK tax (FCA) · 12.8 Market manipulation · 12.10 Legal risk for creators · 7.11 Celebrity & political tokens

---

## 12.8 — Market manipulation & insider-trading law

**Level:** 🟠 Advanced

**What it is:** Laws prohibiting creating false or misleading impressions of price/demand (manipulation: wash trading, spoofing, pump-and-dumps, coordinated "calls" with undisclosed selling) and trading on confidential information (insider trading/dealing, e.g. on upcoming listings).

**What it's used for:** These laws are how prosecutors and regulators pursue people who rig meme coin markets — even where meme coins aren't securities.

**How to use it — what applies where (general):**
1. **US:** Securities fraud (if the token is a security); **Commodity Exchange Act** anti-fraud/anti-manipulation powers of the CFTC (crypto commodities); **wire fraud** and conspiracy (DOJ) — the most flexible tool. Examples: the 2022 prosecution of a former Coinbase product manager (Ishan Wahi) for tipping associates about upcoming listings; **"Operation Token Mirrors"** (announced October 2024), in which the FBI created its own token to catch market-making firms offering wash trading services, leading to charges against firms and individuals (some pleaded guilty).
2. **UK:** the current market abuse regime (UK MAR) largely doesn't cover unregulated tokens, but **fraud (Fraud Act 2006)**, **misleading statements/impressions offences** where relevant investments are involved, and **money-laundering (Proceeds of Crime Act 2002)** can apply; a crypto-specific **market abuse regime** is planned with the new FCA regime from **October 2027** ⏳.
3. **EU:** **MiCA Title VI** prohibits insider dealing, unlawful disclosure of inside information and market manipulation for crypto-assets admitted to trading.

**Why it's good:** Deters the worst behaviour and gives victims some recourse; recent cases show enforcement does reach crypto.

**Why it's bad / risks:** Enforcement is patchy, slow and cross-border; many manipulators are anonymous or offshore. Traders who *participate* in coordinated pump groups, wash trading or "insider" listing tips can themselves be liable.

**Expert notes:** Practices common in meme culture that can cross legal lines: bundling supply while claiming a "fair launch", paying for fake volume, call groups that front-run followers, telling people "a listing is confirmed" when you know it's false (or true and confidential). Some convictions have been overturned on appeal on technical grounds (e.g. the Mango Markets case in 2025), so law here is still developing ⏳.

**Related:** → 9.5 Pump & dumps · 9.8 Fake volume & fake holders · 10.13 Market making & volume bots · 11.12 Getting CEX listings

---

## 12.9 — KYC/AML on exchanges & off-ramps

**Level:** 🟡 Intermediate

**What it is:** **KYC** (know your customer) is identity verification; **AML** (anti-money laundering) is the monitoring of where funds come from and go. Regulated exchanges, on/off-ramps and banks must do both.

**What it's used for:** Preventing money laundering, sanctions evasion and fraud — and, in practice, deciding whether your deposits and withdrawals are accepted.

**How to use it:**
1. Use exchanges **registered/authorised in your country** (UK: check the FCA register; EU: MiCA-authorised CASPs ⏳).
2. Complete KYC fully up front; expect **source of funds/wealth** requests for large deposits or withdrawals — have records ready (→ 12.5).
3. **Travel Rule:** in the UK (since 1 September 2023) and EU, exchanges must share sender/recipient information for crypto transfers; you may be asked to declare whether a withdrawal goes to a self-hosted wallet you own.
4. Avoid receiving funds from mixers, sanctioned addresses or known scam wallets; blockchain analytics tools flag "tainted" funds.
5. Before cashing out large meme profits, tell your bank in advance if possible; some UK banks limit or block payments to/from crypto exchanges ⏳.

**Why it's good:** Protects the financial system; a clean KYC history makes cashing out easier; regulated venues offer some protections.

**Why it's bad / risks:** Accounts can be frozen pending reviews, sometimes for weeks. Meme coin profits from fast-moving on-chain trading can look suspicious to banks. Dusting (tiny transfers from flagged addresses) can occasionally trigger alerts. Non-KYC "instant swap" services can freeze funds and offer little recourse.

**Expert notes:** Keep a clear trail: CEX → own wallet → DEX trades → own wallet → CEX → bank. Avoid peer-to-peer cash-outs with strangers (fraud and money-mule risk). Never use someone else's account or let anyone use yours — that's a money-laundering red flag.

**Related:** → 3.11 Getting funds on-chain · 5.15 Cashing out to fiat · 12.5 Record-keeping · 9.14 Platform & counterparty risk

---

## 12.10 — Legal risk for token creators

**Level:** 🔴 Expert

**What it is:** The legal exposure of people who **create, launch or run** a meme coin (devs, teams, CTO leads, celebrity launchers).

**What it's used for:** Understanding why "just launch a token for fun" can lead to lawsuits, regulatory action or criminal charges.

**How to use it — main risk areas:**
1. **Securities/investment law:** promising returns, roadmaps, staking yields, buybacks or revenue sharing can make a token look like an investment contract (US Howey test) or a regulated investment elsewhere — outside the SEC meme coin statement (→ 12.7).
2. **Fraud:** rug pulls, undisclosed insider/bundled supply, fake "fair launch" claims, or misrepresenting LP locks can amount to fraud/theft. SafeMoon's former CEO was convicted in 2025 and sentenced in 2026 (→ 13.13).
3. **Financial promotions:** marketing to UK residents must comply with the FCA regime (→ 12.2 J); EU offers may need a MiCA white paper (→ 12.7).
4. **Consumer protection / civil suits:** class actions have targeted launchers and platforms (e.g. suits over HAWK, LIBRA and pump.fun) — even when they fail, defending them is expensive.
5. **IP & personality rights:** using celebrities, brands, artists' characters or real people without permission.
6. **Tax:** dev allocations, creator fees and sales of team tokens are usually taxable (often as income).
7. **Sanctions/AML:** accepting funds from sanctioned persons or laundering proceeds.

**Why it's good:** Understanding this lets honest creators reduce risk: no promises, transparent allocations, no insider sniping, clear disclaimers, proper tax treatment.

**Why it's bad / risks:** Anonymity is weaker than people think — on-chain forensics, exchange KYC and platform data regularly identify devs. Disclaimers ("not financial advice") do not cure fraud or misleading statements.

**Expert notes:** Safer practice (not a guarantee): launch fairly with no hidden supply; don't buy your own token via bundles/alt wallets; disclose any dev holdings and selling plans; avoid using real people/brands; geoblock or avoid marketing in jurisdictions where your promotions would be unlawful; take legal advice before launching anything with "utility" or revenue features.

**Related:** → 4.13 Dev allocations · 9.6 Bundled launches · 10.14 Launching a token responsibly · 16.7 Launch checklist

---

## 12.11 — Legal risk for promoters/KOLs

**Level:** 🟠 Advanced

**What it is:** The legal exposure of anyone who promotes tokens — influencers/KOLs, Telegram callers, celebrities, CTO teams and "ambassadors" — especially when paid.

**What it's used for:** Knowing where promotion becomes unlawful.

**How to use it — key rules:**
1. **Disclose compensation.** US: **Section 17(b) of the Securities Act** (anti-touting) requires disclosure of payment for promoting securities — the SEC fined **Kim Kardashian $1.26 million (October 2022)** over EthereumMax and settled with **Floyd Mayweather and DJ Khaled (2018)** over ICO promotions. The **FTC Endorsement Guides** require clear disclosure of material connections for any product. UK: the **ASA/CAP Code** requires ads to be obviously identifiable (e.g. "#ad"), and the **CMA** polices hidden advertising.
2. **UK financial promotions:** promoting crypto to UK audiences without the required approval/risk warnings can be a **criminal offence** (s21 FSMA). The FCA published finfluencer guidance (FG24/1, March 2024) and brought criminal charges against finfluencers in 2024 over unauthorised promotions.
3. **Fraud & manipulation:** buying before a call and selling into followers, or promoting a token you know is a rug, can be fraud or manipulation (→ 12.8).
4. **Civil liability:** promoters are frequently named in class actions (e.g. the HAWK lawsuit targeted the team and promoters behind the launch, not Haliey Welch herself).

**Why it's good:** Clear disclosure protects both promoter and audience and keeps accounts and reputations intact.

**Why it's bad / risks:** "I didn't know it was a scam" is a weak defence if you were paid and didn't check. Token-based payments with no vesting create obvious conflicts. Reputational damage from on-chain sleuths is fast and permanent.

**Expert notes:** Safer practice: disclose every paid relationship and holding; don't trade around your own posts; include risk warnings; avoid UK audiences unless your promotion is compliant; keep contracts and records; refuse deals that require you to hide payment.

**Related:** → 11.7 KOL marketing · 11.13 Ethics & disclosure · 7.8 KOLs & influencers · 9.9 Paid shills

---

## Section summary — key takeaways

- **General information only — not tax or legal advice.** Check ⏳ figures on GOV.UK/HMRC, FCA and official sources, and use a qualified adviser for large or complex cases.
- **Every swap is usually a taxable disposal** (UK, US and many others). Round-tripping can leave you with a tax bill on money you've already lost.
- **UK:** CGT on most meme trading; **£3,000 AEA** and **18%/24%** rates ⏳; **same-day → 30-day → s104 pool** matching; claim losses within 4 years; report if gains exceed the AEA **or proceeds exceed £50,000**; Self Assessment due **31 January**; HMRC is receiving exchange data (CARF from 2026 ⏳).
- **FCA:** crypto promotions to UK consumers are regulated since October 2023 (risk warnings, cooling-off, approval); breaches can be criminal; no FSCS/FOS protection; full regime from **October 2027** ⏳.
- **US:** property treatment, short vs long-term rates, $3,000 loss offset, Form 1099-DA reporting from 2025 ⏳; wash-sale rule currently doesn't apply to crypto ⏳.
- **SEC staff statement (27 Feb 2025):** typical meme coins aren't securities — but it's non-binding, excludes disguised securities, and **fraud is still illegal**.
- **MiCA:** EU-wide rules since 30 December 2024; white papers for public offers (with exemptions); market abuse rules for traded crypto.
- **Creators and promoters carry real legal risk:** disclose payments and holdings, make no return promises, no hidden supply, no fake volume.
- **Keep records from day one** and use tax software that supports your country's rules and your chains.
