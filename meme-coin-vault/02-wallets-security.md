# 02 — Wallets, Security & OpSec

> In meme coins you are far more likely to lose money to a drainer, phishing link or bad signature than to a
> bad trade. This section explains how wallets and keys work, which wallets people use, how to structure
> vault/trading/burner wallets, and every common attack — plus exactly what to do if you are hacked.
> Read it **before** you connect a wallet to anything. ⏳ Wallet features change often — verify on official sites.

**Contents**
2.1 Custodial vs self-custodial · 2.2 Seed phrases & private keys · 2.3 Hot vs cold wallets · 2.4 Phantom ·
2.5 MetaMask & Rabby · 2.6 Other wallets (Solflare, Backpack, Trust, Coinbase Wallet) · 2.7 Hardware wallets ·
2.8 Wallet architecture: vault / trading / burner · 2.9 Token approvals & revoking them · 2.10 Wallet drainers ·
2.11 Phishing & fake sites · 2.12 Address poisoning · 2.13 Malicious airdrops & dust ·
2.14 SIM swaps, 2FA & account security · 2.15 Device & browser hygiene · 2.16 What to do if you're hacked

---

## 2.1 — Custodial vs self-custodial

**Level:** 🟢 Zero

**What it is:**
- **Custodial**: a company holds the private keys for you — centralised exchanges (CEXs) like Coinbase, Kraken, Binance, Bybit, OKX. You log in with email/password; your "balance" is an IOU in their database.
- **Self-custodial (non-custodial)**: you hold the keys in a wallet app (Phantom, MetaMask, Rabby) or a hardware device. "Not your keys, not your coins."

Some newer wallets sit between: **embedded/smart wallets** (used by many trading terminals and Telegram bots) generate keys for you behind an email or social login, sometimes split using multi-party computation (MPC). How much control you really have depends on the provider.

**What it's used for:** Custodial accounts are for buying with fiat, trading listed coins and cashing out. Self-custody is needed for on-chain meme trading — buying tokens minutes after launch on DEXs.

**How to use it:**
1. Use a reputable, regulated CEX in your country for fiat on/off-ramp (→ 3.11, 5.15).
2. Withdraw to a self-custodial wallet for DEX trading.
3. Keep long-term holdings in self-custody on a hardware wallet (→ 2.7), or accept counterparty risk knowingly.
4. If using a terminal/bot with embedded wallets, check whether you can export the private key and what happens if the service shuts down.

**Why it's good:** Custodial = easy, password recovery, customer support, often insured for some operational risks. Self-custody = full control, access to any token, no freezes or withdrawal limits.

**Why it's bad / risks:** Custodial: exchange collapse or fraud (Mt. Gox 2014, FTX 2022), hacks (Bybit lost roughly $1.5B in February 2025), account freezes, KYC requirements. Self-custody: you're the security team — lose the seed phrase or sign a malicious transaction and funds are gone.

**Expert notes:** Telegram trading bots and many web terminals are effectively custodial or semi-custodial — your keys sit on their servers. Several bots have suffered exploits (e.g. Banana Gun had an incident in September 2024 and reimbursed users). Treat bot wallets as hot money only. Exchange proof-of-reserves reports help but are not full audits of liabilities.

**Related:** → 2.2 Seed phrases · → 2.8 Wallet architecture · → [5.7 Telegram trading bots](05-buying-selling.md) · → [9.14 Platform & counterparty risk](09-scams-risks.md)

---

## 2.2 — Seed phrases & private keys

**Level:** 🟢 Zero

**What it is:** A **private key** is a secret number that authorises spending from an address. A **seed phrase** (recovery phrase, mnemonic) is 12 or 24 words (BIP-39 standard) from which a wallet derives *many* private keys and addresses. Whoever has the seed phrase owns every account derived from it, on every chain the wallet supports.

**What it's used for:** Restoring your wallet on a new device; importing into another wallet app. Single private keys are used to import one specific account (common for burner wallets and bots).

**How to use it:**
1. Write the seed phrase **on paper or stamp it in metal** at creation. Double-check every word and the order.
2. Never type it into a website, never photograph it, never store it in cloud notes, email, password-managers-you-haven't-hardened, or screenshots.
3. Store backups in two separate secure physical locations.
4. Consider an optional **passphrase** (sometimes called the "25th word") on hardware wallets for an extra hidden layer — but if you lose it, funds are unrecoverable.
5. Test recovery with a small amount before trusting it with large sums.

**Why it's good:** One backup secures everything; portable between compatible wallets.

**Why it's bad / risks:** Single point of failure. Every major scam ultimately tries to get your phrase or a signature: fake "support" asking you to "validate your wallet", fake wallet-sync sites, fake browser extensions, malware scanning your files for 12/24-word lists.

**Expert notes:**
- **No legitimate company, support agent, airdrop or dApp will ever need your seed phrase.** Ever.
- Derivation paths differ between wallets (e.g. Solana wallets have used different paths historically), so importing the same seed into another wallet may show different addresses — the funds aren't lost; check the derivation path.
- Advanced setups use **Shamir backups** (SLIP-39, supported by Trezor) or **multisig** (Safe on EVM, Squads on Solana) so no single secret controls everything.
- Exporting a private key from Phantom into a bot means that key now lives in two places — treat that wallet as hot forever.

**Related:** → 2.3 Hot vs cold · → 2.7 Hardware wallets · → [9.12 Fake support & recovery scams](09-scams-risks.md) · → [16.3 Wallet security checklist](16-checklists.md)

---

## 2.3 — Hot vs cold wallets

**Level:** 🟢 Zero

**What it is:**
- **Hot wallet** — keys live on an internet-connected device: browser extensions (Phantom, MetaMask), mobile apps, bot/terminal wallets.
- **Cold wallet** — keys are generated and kept offline, usually on a **hardware wallet** (Ledger, Trezor, Keystone), which signs transactions internally and never exposes the key to your computer.

**What it's used for:** Hot wallets for fast, frequent trading; cold wallets for storing value you are not actively trading.

**How to use it:**
1. Keep only what you're actively trading in hot wallets.
2. Sweep profits regularly to a cold "vault" wallet (→ 2.8).
3. Never connect your cold wallet to new or unknown dApps; use it to receive and occasionally send.

**Why it's good:** Separation limits damage. Malware on your laptop can't extract keys from a hardware device.

**Why it's bad / risks:** A hardware wallet still signs whatever you approve — if you blind-sign a malicious transaction, it will happily drain you. Hot wallets are exposed to malware, malicious extensions and phishing. Cold storage is slower, so beginners often skip it — then lose everything in one hack.

**Expert notes:** Meme trading on Solana requires speed, so most active traders sign with hot wallets. That's fine as long as the hot wallet holds a bounded amount. The real security failure is *keeping your whole net worth in the wallet you connect to random pump.fun clones*. "Cold" also depends on behaviour: a hardware wallet plugged into the same compromised machine for daily trading offers less protection than you think, because the display you rely on may be the only honest component.

**Related:** → 2.7 Hardware wallets · → 2.8 Wallet architecture · → 2.15 Device hygiene

---

## 2.4 — Phantom

**Level:** 🔵 Beginner

**What it is:** Phantom is the most widely used self-custodial wallet on Solana, available as a browser extension (Chrome, Brave, Firefox, Edge) and mobile app (iOS, Android). It has expanded to support Ethereum, Base, Polygon, Bitcoin, Sui and other networks ⏳ (check current list).

**What it's used for:** Holding SOL and SPL tokens; connecting to Solana dApps (pump.fun, Jupiter, Raydium, trading terminals); in-app swaps; viewing NFTs; staking SOL.

**How to use it:**
1. Download **only** from phantom.com or your official app store — check the publisher. Fake Phantom apps and ads are common.
2. Create a wallet, write down the 12-word recovery phrase offline, set a strong password.
3. Fund with SOL from an exchange (send to your Solana address; start with a small test).
4. Create multiple accounts within Phantom for vault/trading/burner separation (→ 2.8) — or better, separate seeds.
5. When connecting to a site, read the domain in the pop-up; read the **transaction simulation** ("You will send X, receive Y") before approving.
6. Optionally connect a Ledger for the vault account.

**Why it's good:** Polished UX, built-in swap aggregator, transaction previews and warnings for known malicious sites/tokens, spam token hiding, hardware wallet support, wide dApp support.

**Why it's bad / risks:** It's a hot wallet. Built-in swaps carry a service fee (historically about 0.85% ⏳ — check current rate), often more than going through Jupiter directly. Simulations can be bypassed by sophisticated drainers; warnings are not guarantees. Fake Phantom extensions and "Phantom support" scammers exist.

**Expert notes:**
- Phantom's transaction simulation is a major safety feature — if it says "Unable to simulate" or shows unexpected outgoing assets, **reject**.
- Solana token accounts hold a small rent deposit (~0.002 SOL each); closing empty token accounts (via Phantom's or other tools' "burn/close" functions) recovers it — but only use reputable tools, as "reclaim your SOL" sites are a common drainer lure.
- For speed, active traders often trade through terminals and use Phantom mainly as a funding/vault wallet.

**Related:** → 2.6 Other wallets · → [3.2 Solana](03-blockchains-ecosystems.md) · → [5.4 DEX aggregators](05-buying-selling.md) · → 2.10 Wallet drainers

---

## 2.5 — MetaMask & Rabby

**Level:** 🔵 Beginner

**What it is:**
- **MetaMask** (by Consensys) is the original and most widespread EVM wallet — works on Ethereum, Base, BNB Chain, Arbitrum and any EVM network. It has added non-EVM support such as Solana ⏳.
- **Rabby** (by the DeBank team) is an EVM browser/mobile wallet built for active DeFi users, known for strong **pre-signing transaction simulation** and risk warnings.

**What it's used for:** Trading memes on Ethereum mainnet, Base (e.g. via Uniswap, Aerodrome), BNB Chain (PancakeSwap, Four.meme) and other EVM chains; managing token approvals.

**How to use it:**
1. Install from the official site (metamask.io / rabby.io) or verified store listing.
2. Back up the seed phrase offline.
3. Add networks via the wallet's built-in list or chainlist.org (verify chain IDs) — avoid adding random RPCs from strangers.
4. Before each signature, read the simulation: which tokens leave, which approvals are granted, to which contract.
5. Periodically review and revoke approvals (→ 2.9). Rabby shows approvals natively.

**Why it's good:** Universal EVM compatibility; huge dApp support; hardware wallet integration; Rabby's simulation and automatic network switching reduce mistakes.

**Why it's bad / risks:** EVM chains use **token approvals** and **off-chain signatures** (Permit/Permit2), which drainers abuse — a single signature can let someone move your tokens later. MetaMask's built-in swap/bridge carries a fee (historically ~0.875% for swaps ⏳). Malicious RPCs can feed misleading data.

**Expert notes:**
- Many pros run Rabby for daily trading and MetaMask only as a compatibility fallback.
- Be extra suspicious of **`eth_sign`/typed-data signatures** labelled "Permit", "Permit2", "PermitSingle", "setApprovalForAll", or "Seaport order" — these are the most common drainer vectors and often cost no gas, so people sign carelessly.
- Since EIP-7702 (Pectra upgrade, May 2025) an EOA can delegate to smart-contract code; a malicious "delegation" signature can be devastating — treat unexpected authorisation requests as hostile ⏳.

**Related:** → 2.9 Token approvals · → 2.10 Wallet drainers · → [3.3 Ethereum mainnet](03-blockchains-ecosystems.md) · → [3.4 Base](03-blockchains-ecosystems.md)

---

## 2.6 — Other wallets (Solflare, Backpack, Trust, Coinbase Wallet)

**Level:** 🔵 Beginner

**What it is:** Popular alternatives ⏳ (features and branding change — verify):
- **Solflare** — long-running Solana-focused wallet, strong staking features, good Ledger support.
- **Backpack** — multichain wallet from the team behind Backpack Exchange (a regulated CEX in some jurisdictions); popular on Solana with integrated exchange features.
- **Trust Wallet** — mobile-first multichain wallet owned by Binance; supports dozens of chains including BNB Chain, Ethereum, Solana, Tron and TON.
- **Coinbase Wallet** — self-custodial wallet from Coinbase (separate from a Coinbase exchange account), closely tied to Base; Coinbase has been rebranding/merging it into the "Base App" with social and trading features ⏳.
- Chain-specific: **Tonkeeper** and Telegram's built-in Wallet for TON; **TronLink** for Tron; **Slush** (formerly Sui Wallet) for Sui; **OKX Wallet** and **Bitget Wallet** as multichain options.

**What it's used for:** Accessing chains Phantom/MetaMask don't cover well, personal UX preferences, mobile trading, and spreading risk across apps.

**How to use it:**
1. Choose one primary wallet per chain family and learn it well.
2. Install only from official links (verify on the project's X account and official docs).
3. Apply the same seed-phrase rules (→ 2.2).

**Why it's good:** Competition improves features; some wallets have better chain support, staking or hardware integration.

**Why it's bad / risks:** More wallets = more seed phrases and more attack surface. Fake apps impersonating Trust Wallet, Tonkeeper and others are widespread. Exchange-affiliated wallets may integrate tightly with the exchange's promotions — read what you're signing up for.

**Expert notes:** Some wallets inject "discover" feeds and in-app token trading — convenient, but these surfaces can list risky tokens. Check fee schedules: in-app swaps almost always include a wallet fee on top of DEX fees. On mobile, prefer wallets with biometric locks and avoid sideloaded APKs.

**Related:** → 2.4 Phantom · → 2.5 MetaMask & Rabby · → [3.6 Tron](03-blockchains-ecosystems.md) · → [3.7 TON](03-blockchains-ecosystems.md)

---

## 2.7 — Hardware wallets (Ledger, Trezor etc.)

**Level:** 🔵 Beginner

**What it is:** Dedicated physical devices that generate and store private keys offline and sign transactions internally. Main brands: **Ledger** (Nano S Plus, Nano X, Stax, Flex), **Trezor** (Model One, Safe 3, Safe 5), **Keystone** (air-gapped QR signing), **GridPlus Lattice1**, **Tangem** (NFC cards), **BitBox02** ⏳ (models change).

**What it's used for:** Securing your "vault" — long-term holdings and profits. Many connect to Phantom, MetaMask, Rabby or Solflare as the signing device.

**How to use it:**
1. Buy **only** directly from the manufacturer or an authorised reseller. Never buy second-hand.
2. Initialise it yourself; the device must generate a *new* seed. If a device arrives with a pre-printed seed card, it's a scam.
3. Write down the seed offline; store securely.
4. Connect it to your software wallet as a separate account.
5. Verify the receiving address **on the device screen**, and verify transaction details on the device before confirming.
6. Keep firmware updated via the official app only.

**Why it's good:** Malware on your computer can't extract keys. Physical confirmation adds friction against impulsive or malicious signing.

**Why it's bad / risks:**
- **Blind signing**: many DeFi/Solana transactions show as opaque data on the device; you're trusting the computer's display. The Bybit hack (Feb 2025) involved signers approving a malicious transaction shown as legitimate in a compromised web interface — hardware didn't save them.
- Supply-chain and phishing risks: Ledger's 2020 customer data leak led to years of phishing letters and even fake devices mailed to customers; the December 2023 Ledger Connect Kit library compromise briefly injected a drainer into dApps.
- Ledger's 2023 "Recover" feature sparked debate over whether keys can ever leave the device.

**Expert notes:** Prefer devices that clearly decode transactions ("clear signing"). For large holdings use **multisig** (Safe on EVM, Squads on Solana) across different hardware brands. Don't use the vault hardware wallet to interact with new meme contracts — that defeats its purpose.

**Related:** → 2.3 Hot vs cold · → 2.8 Wallet architecture · → 2.10 Wallet drainers

---

## 2.8 — Wallet architecture: vault / trading / burner wallets

**Level:** 🟡 Intermediate

**What it is:** A deliberate structure of separate wallets so that one mistake can't wipe you out:
- **Vault wallet** — hardware-secured, cold, never connects to new dApps. Holds the majority of funds and profits.
- **Trading wallet** — hot wallet with a working balance for buying/selling memes on trusted platforms.
- **Burner wallet(s)** — throwaway wallets for minting, claiming airdrops, testing new sites, or interacting with anything unverified. Holds near-zero value.
- **Bot/terminal wallets** — keys imported into or generated by trading bots/terminals; treat as compromised-by-default and keep balances limited.
- Optional **public/identity wallet** — linked to your X/ENS/SNS name; never hold much there, since it's publicly tied to you.

**What it's used for:** Limiting blast radius, keeping privacy, and making accounting easier.

**How to use it:**
1. Create the vault on a hardware wallet with its own seed.
2. Create trading and burner wallets with a *different* seed (so one leaked seed doesn't expose the vault).
3. Fund trading wallets from the CEX or vault in fixed amounts (your bankroll, → 14.9).
4. Sweep profits from trading → vault on a schedule (e.g. daily or after any big win).
5. Use a burner for every unknown site; fund it only with what the action requires.
6. Label wallets in a notes file (without seeds) and in your tax software.

**Why it's good:** Contains losses; enforces bankroll discipline; keeps your main wallet clean of spam/dust and malicious tokens; improves privacy.

**Why it's bad / risks:** More admin; moving funds between wallets on-chain links them publicly (anyone can see vault ↔ trading transfers). Multiple seeds mean more backups to secure.

**Expert notes:** For privacy, route funding through a CEX rather than direct wallet-to-wallet transfers — though CEXs link everything to your identity. Advanced traders rotate trading wallets periodically so copy-traders and MEV bots can't easily track them. Note that bundlers and insiders use the *same* multi-wallet techniques — which is why analysts look for funding-source clusters (→ 6.7).

**Related:** → 2.3 Hot vs cold · → [14.9 Bankroll management](14-mindset-bankroll.md) · → [16.3 Wallet security checklist](16-checklists.md) · → [12.5 Record-keeping](12-tax-legal.md)

---

## 2.9 — Token approvals & revoking them

**Level:** 🟡 Intermediate

**What it is:** On EVM chains (Ethereum, Base, BNB Chain, Arbitrum), a DEX or contract can't move your ERC-20 tokens unless you **approve** it with an allowance. Many dApps request **unlimited** approvals for convenience. Those approvals persist until revoked. **Permit / Permit2** signatures grant approvals off-chain (no gas), and NFT approvals (`setApprovalForAll`) cover whole collections.

On Solana, the model differs: transactions are usually atomic and don't leave standing ERC-20-style allowances, but the token program does have a **delegate** (Approve) instruction, and malicious transactions can change token-account or account **ownership/authority**. So the Solana risk is mainly in *what you sign right now*.

**What it's used for:** Approvals enable swaps, staking and NFT trading. Revoking removes risk from old or compromised contracts.

**How to use it:**
1. Before approving, check the spender address — is it the real Uniswap/1inch/PancakeSwap router?
2. Prefer **exact-amount** approvals for unfamiliar contracts.
3. Review approvals regularly with **revoke.cash**, the Etherscan/Basescan "Token Approval Checker", or Rabby's approvals panel.
4. Revoke approvals to contracts you no longer use or don't recognise (costs a small gas fee per revoke).
5. On Solana, use wallet security features and reputable tools to inspect delegates; close unused token accounts only through trusted tools.

**Why it's good:** Revoking is cheap insurance; it closes doors attackers could use later (e.g. when a once-legit contract gets exploited).

**Why it's bad / risks:** Revoking doesn't help if the attacker already moved the tokens. Fake "revoke" sites are themselves drainers. Each revoke costs gas on mainnet.

**Expert notes:** Permit2 (by Uniswap) consolidates approvals: you approve Permit2 once, then sign gasless permits per spend — convenient but means a malicious off-chain signature is enough to drain approved tokens. Watch the **deadline** and **spender** fields in typed-data signatures. After any suspected compromise, revoking approvals is step one *only if* the private key itself isn't compromised — otherwise move assets first (→ 2.16).

**Related:** → 2.10 Wallet drainers · → 2.5 MetaMask & Rabby · → [10.8 Smart contract red flags](10-advanced-onchain.md)

---

## 2.10 — Wallet drainers

**Level:** 🟡 Intermediate

**What it is:** A **wallet drainer** is malicious code on a website that tricks you into signing transactions or messages that transfer your assets to an attacker. Drainers are sold as **"drainer-as-a-service"** kits — names like Inferno Drainer, Pink Drainer, Angel Drainer and others have been tracked by security firms — where the kit operator takes a percentage (often cited around 20–30%) of stolen funds and affiliates bring the traffic.

**What it's used for (by attackers):** Draining tokens, NFTs and native coins via:
- Fake mint/claim/airdrop pages ("claim your $TOKEN").
- Malicious "connect wallet → verify" flows.
- EVM approvals, Permit/Permit2 signatures, `setApprovalForAll`.
- Solana transactions bundling hidden transfers or authority changes into an innocuous-looking action.
- Compromised legitimate sites via DNS hijacking or supply-chain attacks (e.g. Ledger Connect Kit, Dec 2023).

**How to use it (defensively):**
1. Never click wallet-connect links from DMs, replies, ads or "airdrop" posts. Navigate via bookmarks.
2. Read every signature request. If the simulation shows assets leaving that you didn't intend — **reject**.
3. Treat "unable to simulate", "this site is flagged", or unusually complex transactions as red flags.
4. Use burner wallets for any unknown site (→ 2.8).
5. Use wallet security features (Phantom/Rabby warnings, Blockaid-powered alerts, Pocket Universe, Wallet Guard-type extensions ⏳).

**Why it's good (knowing about it):** Most drainer losses are avoidable with consistent habits.

**Why it's bad / risks:** Drainers evolve to evade simulation (e.g. delaying the malicious state change, using durable nonces on Solana, or deploying contracts after the scan). Even experienced users get drained in moments of hurry or FOMO.

**Expert notes:** Signatures that cost **zero gas** are not harmless — off-chain permits are the #1 EVM drainer vector. On Solana, watch for transactions that request to set a new owner/authority on your accounts, or that bundle many instructions. Drainer operators love **trending moments** (a new launch, a big airdrop, a celebrity token) because victims are rushed. If a "claim" deadline is minutes away, slow down.

**Related:** → 2.9 Approvals · → 2.11 Phishing · → 2.16 If you're hacked · → [9.13 Malicious contracts](09-scams-risks.md)

---

## 2.11 — Phishing & fake sites

**Level:** 🔵 Beginner

**What it is:** Phishing uses impersonation to get you to visit a fake site, install a fake app or give up your seed phrase/signature. Common forms in meme coins:
- **Search ads** for "pump fun", "phantom", "jupiter" pointing to lookalike domains.
- **Typosquat domains** (`phantom-app.co`, `jup-ag.io`, `pump-fun.xyz`) and Unicode lookalikes.
- **Fake X accounts** replying to official posts with "claim" links; hacked verified accounts posting drainer links.
- **Fake Telegram "verification" bots** (e.g. "Safeguard"/"Collab.land" clones) that ask you to run code or log in.
- **Fake support** in Discord/Telegram DMs.
- **Email/letters** to known crypto customers (Ledger leak, exchange leaks).

**What it's used for (by attackers):** Harvesting seed phrases, signatures, session cookies or installing malware.

**How to use it (defensively):**
1. Bookmark official URLs for every tool you use; navigate only via bookmarks.
2. Never click sponsored search results for crypto tools.
3. Verify links from the project's official X profile and docs; cross-check on CoinGecko/DefiLlama.
4. Assume any DM offering help, opportunities or airdrops is a scam.
5. Never paste code into your terminal/PowerShell because a Telegram bot or "verification" page tells you to.

**Why it's good (knowing it):** Simple habits block the vast majority of phishing.

**Why it's bad / risks:** Fake sites can be pixel-perfect; hacked official accounts make even "verified" links untrustworthy. Fake Telegram verification bots that inject commands to run on your computer led to many infostealer infections in 2024–2025.

**Expert notes:** Watch for **CTRL+V/clipboard "captcha" attacks** ("press Win+R and paste to verify you're human") — this is malware delivery. Use a browser profile dedicated to crypto, a password manager (which won't autofill on fake domains — a useful phishing detector), and domain-level warning tools. Wallet-level domain blocklists catch known sites but not brand-new ones.

**Related:** → 2.10 Wallet drainers · → 2.15 Device hygiene · → [9.11 Telegram & Discord scams](09-scams-risks.md) · → [9.12 Fake support & recovery scams](09-scams-risks.md)

---

## 2.12 — Address poisoning

**Level:** 🟡 Intermediate

**What it is:** Attackers generate a **vanity address** that matches the first and last few characters of an address you often transact with, then send you a tiny or zero-value transfer (or a fake token transfer) from it. It now appears in your transaction history. Later, you copy "the address you used last time" from your history — and send funds to the attacker's lookalike.

A well-known case: in May 2024 a victim sent about 1,155 WBTC (roughly $68M at the time) to a poisoned address on Ethereum; unusually, the attacker later returned most of the funds after negotiation and tracing pressure.

**What it's used for (by attackers):** Exploiting the habit of checking only the start and end of addresses.

**How to use it (defensively):**
1. Never copy addresses from transaction history.
2. Use your wallet's **address book / saved contacts**, or copy from the source (exchange deposit page) each time.
3. Verify the **full** address, or at least many characters in the middle as well as start/end.
4. Send a test transaction for large transfers — and verify the test arrived at the right destination *before* sending the rest (poisoners may react to your test with a fresh poison).
5. Enable spam/fake-transfer filtering in your wallet and explorer.

**Why it's good (knowing it):** Completely preventable with process.

**Why it's bad / risks:** Very common on stablecoin-heavy chains (Ethereum, Tron, BNB Chain, Solana). Transfers are irreversible.

**Expert notes:** On EVM chains attackers exploit `transferFrom` with zero amounts, or fake ERC-20s emitting Transfer events with your real counterparty's lookalike. On Solana, poisoning arrives as tiny SOL transfers or spam token transfers. Name services (ENS `.eth`, SNS `.sol`) help but can also be spoofed by lookalike names — confirm the resolved address.

**Related:** → 2.13 Malicious airdrops & dust · → [3.13 Block explorers](03-blockchains-ecosystems.md) · → [5.15 Cashing out](05-buying-selling.md)

---

## 2.13 — Malicious airdrops & dust

**Level:** 🔵 Beginner

**What it is:** Unsolicited tokens or NFTs sent to your wallet. "Dust" is a tiny amount of coin/token. Common types:
- **Scam tokens** with names like "Visit claim-xyz.com for reward" — the token is just an advertisement for a drainer site.
- **Fake airdrops of real-looking tokens** (fake USDC, fake trending memes) whose "value" shows in some interfaces but cannot be sold — or whose sell attempt triggers a malicious approval.
- **Spam NFTs** with QR codes or URLs.
- **Tracking dust** used to de-anonymise wallets by linking them.
- **Address-poisoning dust** (→ 2.12).

**What it's used for (by attackers):** Luring you into interacting with malicious contracts or websites.

**How to use it (defensively):**
1. **Ignore** unknown tokens — don't try to sell, swap, transfer or "claim" them.
2. Use the wallet's **hide/spam** feature.
3. Never visit URLs embedded in token names or NFT images.
4. On Solana, you may close junk token accounts to reclaim rent only via well-known tools — and only from a wallet you're willing to risk, ideally after checking the tool's reputation.
5. Don't assume an airdropped token you didn't earn is a gift.

**Why it's good (knowing it):** Ignoring is free and fully protective.

**Why it's bad / risks:** Curiosity is the attack vector. Some airdropped tokens are designed to fail on sale and prompt you to "approve" something. Displayed values can be fake (manipulated pool prices).

**Expert notes:** Legitimate airdrops (e.g. from protocols you used) are almost always *claimed* on the protocol's official site rather than pushed to you as a spendable token — and are announced via official channels. On EVM, interacting with a malicious token contract can trigger arbitrary logic, so even "sending it back" is unsafe. Some trackers and tax tools will also show spam as income — mark it as spam rather than counting it.

**Related:** → 2.12 Address poisoning · → 2.10 Drainers · → [12.5 Record-keeping](12-tax-legal.md)

---

## 2.14 — SIM swaps, 2FA & account security

**Level:** 🔵 Beginner

**What it is:** Your crypto security also depends on your *accounts*: email, phone number, X, Telegram, Discord and exchange logins.
- **SIM swap**: an attacker convinces (or bribes) your mobile carrier to move your number to their SIM, then receives your SMS codes and resets passwords. In January 2024 the US SEC's X account was taken over via a SIM swap and used to post a fake Bitcoin ETF approval — showing how even institutions are vulnerable.
- **2FA (two-factor authentication)**: a second proof besides your password. Strength ranking: **hardware security keys / passkeys** (YubiKey, FIDO2) > **authenticator apps** (Google Authenticator, Aegis, Authy-type, 1Password) > **SMS** (weakest).

**What it's used for:** Protecting exchange accounts (where your fiat and KYC'd funds live), your email (the master key to resetting everything), and social accounts (which scammers hijack to shill drainers or rugs to your followers).

**How to use it:**
1. Use a **unique, strong password** for every account via a password manager.
2. Put hardware-key or passkey 2FA on your email, exchanges and X. Use an authenticator app where keys aren't supported.
3. **Remove your phone number** as a recovery/2FA method wherever possible.
4. Ask your carrier for a port-out PIN / SIM lock.
5. Use a separate, private email for crypto accounts that isn't public.
6. Enable exchange **withdrawal address whitelists** and anti-phishing codes.
7. On Telegram, set a cloud password (2-step verification); review active sessions regularly.

**Why it's good:** Account takeover is one of the most common ways people lose exchange funds and reputations.

**Why it's bad / risks:** Backup codes and authenticator seeds are themselves secrets that must be stored safely. Losing your hardware key without backups can lock you out.

**Expert notes:** Attackers target KOLs and project founders specifically — hacked accounts are used to post fake contract addresses ("we're launching our token, CA below"), rugging followers within minutes. If you run a public account, treat it like a bank login. Stolen session cookies (from infostealer malware) can bypass 2FA entirely — device hygiene matters as much as 2FA (→ 2.15).

**Related:** → 2.15 Device hygiene · → 2.11 Phishing · → [9.10 Celebrity & impersonation scams](09-scams-risks.md)

---

## 2.15 — Device & browser hygiene

**Level:** 🟡 Intermediate

**What it is:** Keeping the computer and phone you trade on free of malware and leaky extensions. Major threats:
- **Infostealers** (malware families tracked under names like Lumma, RedLine, Atomic macOS Stealer) that grab browser-stored passwords, session cookies, wallet extension data and seed phrases from files.
- **Clipboard hijackers** that replace copied addresses with the attacker's.
- **Malicious browser extensions** — including fake wallet extensions, or legitimate extensions that get sold/updated with malicious code.
- **Fake software**: trojanised "trading bots", cracked software, fake games, fake meeting apps (e.g. "Zoom update" links sent in fake job/partnership calls — a tactic linked to North Korean groups).

**What it's used for:** Ensuring the device you sign transactions with is trustworthy — because every wallet ultimately trusts what your screen shows.

**How to use it:**
1. Keep OS, browser and wallet apps updated.
2. Use a **dedicated browser profile** (or dedicated device) for crypto with minimal extensions.
3. Install only well-known extensions; review permissions; remove unused ones.
4. Never run downloaded "bots", scripts or "verification" commands from strangers.
5. Don't store seed phrases or private keys as files, screenshots or in notes apps.
6. Avoid public Wi-Fi for signing, or use a trusted VPN.
7. Lock your phone; disable SMS previews on lock screen; avoid sideloaded apps.
8. Be wary of "job offers" or "collabs" that require installing software or joining calls via unusual links.

**Why it's good:** Prevents the "silent" losses where funds disappear without you signing anything.

**Why it's bad / risks:** Perfect hygiene is hard; one moment of carelessness (opening a "contract PDF", running a GitHub repo for a "job test") can compromise a device.

**Expert notes:** Serious traders keep a **clean, single-purpose machine** (or at least a separate OS user) for high-value signing and use hardware wallets for the vault. Fake GitHub "trading bot" repos and npm/PyPI packages with wallet-stealing code are recurring threats — read code before running it, or don't run it. If you suspect infection, assume *every* secret on the device is compromised (→ 2.16).

**Related:** → 2.14 Account security · → 2.11 Phishing · → 2.16 If you're hacked · → [10.11 Building your own alerts & bots](10-advanced-onchain.md)

---

## 2.16 — What to do if you're hacked

**Level:** 🟡 Intermediate

**What it is:** An emergency response plan. Speed matters: attackers often run **sweeper bots** that instantly steal anything sent to a compromised wallet (including the SOL/ETH you send to pay fees).

**What it's used for:** Saving whatever remains, preventing repeat losses, and documenting for reports/tax.

**How to use it:**
1. **Stay calm and act fast.** Disconnect the suspected device from the internet if malware is likely.
2. **Identify what's compromised:** a single approval/signature (key still safe) vs the private key/seed (everything from that seed is unsafe).
3. **If only an approval was abused:** revoke it immediately (revoke.cash or explorer tools) from a clean device, then move remaining assets.
4. **If the seed/key is compromised:** from a **clean device**, create a brand-new wallet with a **new seed**, and move any remaining assets there. Don't reuse anything from the old seed.
5. **Sweeper bot present?** Sending gas gets stolen instantly. On Ethereum, specialists use Flashbots bundles to fund and transfer in one atomic bundle; on Solana, a fee-payer from a separate safe wallet can pay fees. Get help only from known, reputable security responders — never from people who DM you.
6. **Secure accounts:** change passwords and 2FA for email, exchanges, X, Telegram from a clean device; revoke sessions.
7. **Document everything:** transaction hashes, attacker addresses, timestamps, screenshots.
8. **Report:** to the exchange(s) where funds may land (they can sometimes freeze them), to police (UK: Action Fraud / the national fraud reporting service ⏳; US: FBI IC3), and to the token issuer if stablecoins (Tether/Circle can freeze USDT/USDC in some cases).
9. **Reinstall or wipe** the compromised device before using it again.
10. **Beware recovery scams:** anyone promising to "recover your crypto" for a fee is almost certainly scamming you a second time.

**Why it's good:** A pre-made plan cuts reaction time from hours to minutes.

**Why it's bad / risks:** Most stolen crypto is never recovered. Panicked victims often make it worse — sending funds to the compromised wallet, or trusting fake "recovery experts".

**Expert notes:** Trace funds with Etherscan/Solscan, Arkham or MetaSleuth to see where they go; if they hit a CEX quickly, contact that exchange's security team with evidence. Security communities (e.g. SEAL 911, a volunteer emergency group in the crypto security space ⏳) can sometimes help with live incidents — verify contact through their official channels. Losses from theft may have tax implications — keep records (→ 12.5).

**Related:** → 2.9 Approvals · → 2.10 Drainers · → [9.12 Fake support & recovery scams](09-scams-risks.md) · → [16.8 "I've been scammed" emergency checklist](16-checklists.md)

---

## Section summary — key takeaways

- **Not your keys, not your coins** — but self-custody makes *you* the security team. Exchanges and bots carry counterparty risk.
- The seed phrase is everything: offline, never typed into a website, never shared. Nobody legitimate will ever ask for it.
- Use a **vault / trading / burner** structure with separate seeds; keep only working capital hot and sweep profits to cold storage.
- Hardware wallets protect keys, **not judgment** — blind-signing a malicious transaction still drains you.
- Read every signature. Zero-gas signatures (Permit/Permit2) can drain EVM wallets; on Solana, watch for unexpected transfers or authority changes in simulations.
- Review and revoke approvals regularly; ignore unsolicited tokens and NFTs.
- Never copy addresses from transaction history — address poisoning is cheap and common.
- Bookmark official sites; never click ads, DM links or "claim" posts; never run commands strangers give you.
- Use passkeys/hardware 2FA, remove SMS recovery, lock your SIM, and keep a clean device and browser for crypto.
- Have a hack-response plan ready: new seed, clean device, move funds, revoke, document, report — and ignore "recovery" offers.
