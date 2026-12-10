# 23 — Trading Bots & Terminals · Part 1: 🟢🔵 Foundations

> Part 1 of the Tools track starts from absolute zero. It assumes you have never used a Telegram trading bot or a web trading terminal.
> It explains what these tools are, the four main families, what happens under the hood when you press "Buy", **who really holds your keys** (with the reported hacks and failures of 2023–2026), what you actually pay in fees, how to set up your first bot safely, what the core settings do, and which tools exist on which chains.
> It goes deeper than 5.6 (terminals), 5.7 (Telegram bots), 5.9 (priority fees), 5.10 (MEV) and 2.8 (wallet architecture), and refers back to them rather than repeating them. Parts 2–4 cover individual tools, advanced execution and building your own.
> **Not financial advice.** Every tool-specific fact (fees, features, chains, ownership, status) is marked ⏳ because this market changes month to month. Written December 2026. Reach every tool only through links you have verified yourself: phishing clones of bots and terminals are everywhere.

**Contents**
- 23.1 What trading bots & terminals are — and why meme traders use them
- 23.2 Telegram bots vs web terminals vs extensions vs self-built bots
- 23.3 How they work under the hood: generated wallets, keys, RPCs & transaction sending
- 23.4 Custody & security risk: who holds your keys (and past bot hacks)
- 23.5 Fees: per-trade %, referrals, priority fees & tips ⏳
- 23.6 Setting up your first bot safely
- 23.7 Core features explained: buy/sell presets, slippage, MEV protection & auto-sell
- 23.8 The landscape map: which tools exist on which chains ⏳
- Part summary · Quick-reference card

---

## 23.1 — What trading bots & terminals are — and why meme traders use them

**Level:** 🟢 Zero

**What it is**
- A **trading bot** is a piece of software that places trades on a blockchain for you. In the meme-coin world it usually means a *semi-manual* tool: you decide what to buy, and the bot handles the signing, routing, fees and speed.
- A **trading terminal** is a website (sometimes also a phone or desktop app) that puts a live feed of new tokens, charts, holder statistics and one-click buy/sell buttons on a single screen.
- The words overlap. Many terminals are "bots with a website", and many Telegram bots now have a web terminal attached. What matters is *how* you interact with them and *who* can sign transactions from your wallet.
- Neither is an exchange. They don't hold an order book or match buyers with sellers. They build a normal swap transaction and send it to the same DEX pools and launchpad curves you could use directly (→ 5.3, 5.5).
- Think of them as **a very fast remote control for a hot wallet**. The wallet, the pools and the blockchain are public infrastructure. The bot is the layer of convenience on top.
- At the heart of almost every product is a **wallet whose private key the software can use without asking you each time**. That is what removes the wallet pop-up and makes "one-click" possible, and it is also the main risk (→ 23.4).
- Automation comes in levels: **manual** (you press buy/sell) → **conditional orders** (limit, take-profit, stop-loss) → **rule-based automation** (auto-buy filters, copy-trading) → **fully autonomous** self-built bots that decide and act on their own (→ Part 4).
- Most popular meme tools sit in the middle of that range. A human picks the token, and the machine handles execution and simple exit rules.
- **Telegram bots** exist because Telegram lets developers create bot accounts that reply to messages and buttons. The trading logic runs on the company's servers, not inside Telegram.
- **The usual business model** is a percentage fee on every trade, plus referral schemes that pay people for bringing in new users (→ 23.5). The more you trade, the more they earn.
- "Bot" also describes the machines that trade **against** retail: snipers, sandwich bots and volume/wash bots (→ 5.10, 10.13). This section is about tools you use. Bots that exploit other users are only explained so you can defend against them.

**What it's used for**
- **Early entries.** On launchpads such as pump.fun, prices can multiply within seconds of a launch, and a wallet pop-up plus a manual swap can take too long.
- **Fast exits.** Selling quickly into a dump is often more valuable than buying quickly. A preset "sell 100%" button that lands in the next block can save a large part of a position.
- **Catching migrations.** Tools show tokens about to graduate from a bonding curve to a DEX pool (→ 4.6) so traders can act on the move.
- **Information triage.** Feeds with filters (dev holdings, top-10 holder %, bundle %, socials present) cut thousands of daily launches down to a shortlist (→ 6.15, 17.5).
- **Mobile trading.** A Telegram bot works on a phone without a browser wallet.
- **Orders while away.** Take-profit, stop-loss and limit orders run on the provider's servers while you sleep (→ 23.7, 23.18).
- **Wallet tracking and copy-trading.** Alerts when a watched wallet buys, or automatic mirroring of its trades (→ 22.4, 22.17).
- **Position tracking.** Live PnL per token without manually checking an explorer.

**How to use it (deciding whether you need one at all)**
1. **Be honest about your style.** If you hold tokens for days or weeks, a normal self-custody wallet plus an aggregator (→ 5.4) is enough, cheaper and safer. Bots are built for minute-by-minute trading.
2. **Learn the manual route first.** Do a few swaps through a normal wallet and aggregator so you understand slippage, priority fees and what a successful transaction looks like on an explorer (→ 5.3, 6.4).
3. **Pick one tool, not five.** Every additional bot or terminal is another company that can sign from a wallet of yours, another login and another phishing target.
4. **Treat its wallet as a hot burner** from day one (→ 2.8): small balance, swept often, never your savings.
5. **Start with tiny trades** in a liquid token to learn the buttons before touching a new launch.
6. **Compare a few fills** against what an aggregator would have given you, to see what the convenience actually costs (→ 23.5).
7. **Set your own rules first** (max position size, daily loss limit) and only then choose features that help you follow them (→ 14.9, 14.10).

**Why it's good**
- The speed advantage is real for short-term meme trading, where removing a wallet confirmation can save seconds.
- Presets reduce fat-finger mistakes such as typing the wrong amount or forgetting to set slippage.
- Integrated data saves switching between DexScreener, an explorer, a holder checker and a wallet.
- Exit automation set in advance helps you avoid frozen indecision while the price is collapsing.
- It narrows (but doesn't close) the gap between ordinary traders and professionals who used to run private bots.

**Why it's bad / risks / limitations**
- **Custody.** Most of these tools hold your private key or can sign with it. If the company is hacked, goes rogue or shuts down, your funds are exposed (→ 23.4).
- **Fees add up.** Paying a percentage on every buy *and* every sell, plus priority fees and tips, costs a frequent trader a lot (→ 23.5).
- **Speed feeds impulsiveness.** One-click buying makes it easy to overtrade and chase, and short-term meme trading already has poor odds for most people (→ 1.12, 14.5).
- **You're still slow.** Professional snipers co-locate servers and pay higher tips. Retail "speed" only beats other retail.
- **Platform risk.** Tools pause or close: BullX suspended trading in its app from 1 June 2026 (wallet withdrawals reportedly stayed open), and Coinbase said it would shut Vector.fun's trading apps after agreeing to buy it in November 2025 ⏳.
- **The feed is mostly junk.** A fast feed of new launches is mainly a fast feed of tokens that will go to zero.
- **Biased advice.** Many recommendations for a tool come from people earning referral fees on it.

**Expert notes**
- The edge is rarely the tool, because thousands of traders use the same tools. The edge is research, timing, sizing and discipline. A tool only executes a decision faster.
- Most terminals route through the same pools and often the same aggregators, so "better prices" usually come from fee level, slippage settings and landing speed rather than secret liquidity.
- Market share shifts fast. Industry trackers in 2026 reported Axiom taking the largest share of Solana terminal fees, GMGN usually second, and older leaders such as Photon and Trojan losing share ⏳. Don't assume last year's favourite is still the best maintained.
- Several tools grew partly on **points and airdrop expectations**. Users farmed fees hoping for a token, and some of those hopes were never met (BullX's delayed airdrop drew public criticism) ⏳.
- Using a tool can make you identifiable. A trade that pays a known fee wallet can be labelled on-chain as coming from that product, which affects privacy (→ 22.30).
- Treat every "new, faster bot" advertised in a reply or DM as a scam until proven otherwise (→ 23.24).

**Worked example (hypothetical)**
- Amy wants to buy a token she has researched, listed on pump.fun 3 minutes ago.
- **Manual route:** she opens an aggregator, connects Phantom, pastes the contract address, checks the quote, sets slippage, clicks swap, reads the pop-up, approves. Realistically this takes 20–40 seconds, during which the price may move a lot.
- **Terminal route:** she has a preset of 0.2 SOL with 15% slippage and a priority fee. She pastes the address and clicks one button. The terminal signs with its stored key and sends the transaction straight away.
- The terminal is faster, but it also charged a platform fee and she paid a tip. Her key now sits with a third party, and the speed made it easy to buy before finishing her checks.
- Her conclusion: the speed helps on exits during a dump far more than on entries, so she uses the terminal mainly for its sell presets and stop-losses.

**Related**
→ 5.6 Trading terminals · → 5.7 Telegram trading bots · → 2.8 Wallet architecture · → 14.5 Revenge trading & tilt · → 23.4 Custody risk · → 23.16 Choosing a tool

---

## 23.2 — Telegram bots vs web terminals vs extensions vs self-built bots

**Level:** 🟢 Zero

**What it is**
- There are four main families of meme trading tools, plus a fifth "built-in" category that grows every year. They differ in interface, custody model and who controls the code.
- **1. Telegram bots.** You chat with a bot account in Telegram. It generates a wallet for you, you paste a contract address, and you trade using buttons in the chat. Examples have included Trojan, BONKbot, Maestro, Banana Gun, Sigma and Bloom ⏳.
- **2. Web terminals.** Websites with live token feeds, charts, holder data and one-click trading. You log in with a wallet signature, email or social login, and usually trade from an embedded wallet the site creates. Examples have included Axiom, GMGN, Photon, Padre (now pump.fun-owned) and BullX ⏳.
- **3. Browser extensions.** Add-ons that overlay buy/sell buttons on sites such as DexScreener, X or pump.fun, usually linked to a terminal account or wallet. Some terminals ship their own extension ⏳. This is the category most abused by malware (→ 23.4).
- **4. Self-built bots.** Your own code that gets quotes from an aggregator API, signs with a key you control and sends transactions through an RPC you choose (→ Part 4).
- **5. Built-in trading.** Wallets (e.g. Phantom), launchpads (e.g. pump.fun's own app), aggregators (e.g. Jupiter) and data sites have added fast-trade features of their own ⏳. These are often the lowest-custody option because you sign in your own wallet.
- **Mobile apps** of terminals and wallets blur the lines further. Check which family the app actually belongs to: does it hold your key, or does your own wallet sign?

| Family | Interface | Who holds the signing key (typical) | Speed | Main extra risk |
|---|---|---|---|---|
| Telegram bot ⏳ | Chat + buttons | Provider's servers | High | Telegram account takeover, fake bot clones |
| Web terminal ⏳ | Website / app | Provider (embedded wallet) or your connected wallet | High | Phishing clone sites, provider compromise |
| Extension ⏳ | Overlay in browser | Linked terminal/wallet; extension can read pages | High | Malicious or hijacked extensions |
| Self-built | Your code | You | Depends on your setup | Your own bugs and key leaks |
| Built-in (wallet/launchpad/aggregator) ⏳ | Familiar wallet UI | You (usually) | Medium | Fewer automation features |

**What it's used for**
- **Telegram bots:** phone-first trading, quick contract-address trades from group chats, simple sniping and copy-trading.
- **Web terminals:** desktop "trench" trading with many tokens on screen, filters, wallet trackers and multi-wallet management.
- **Extensions:** trading directly from the page where you discovered a token, without switching tabs.
- **Self-built bots:** custom strategies, logging, strict risk limits and full control of keys and infrastructure.
- **Built-in trading:** occasional trades with your own wallet when convenience matters less than custody.

**How to use it (choosing a family)**
1. **List your needs:** phone or desktop, how many trades a day, whether you need automation (TP/SL, copy) or just quick buys.
2. **Rank your tolerance for custody risk.** If you won't accept a third party holding a key, rule out most bots and embedded-wallet terminals and look at built-in or self-built options.
3. **If you choose a Telegram bot,** secure your Telegram account first (→ 23.6, 2.14), because whoever controls your Telegram can usually control the bot.
4. **If you choose a web terminal,** check whether it lets you *connect your own wallet* or forces an embedded wallet, and whether you can export that wallet's key.
5. **Avoid extensions as a beginner.** If you later use one, install only the official one linked from the provider's verified site, and keep it in a separate browser profile.
6. **Consider building your own** only once you can code, test and secure keys properly. A buggy home-made bot is not safer than a reputable product.
7. **Whatever you pick, keep one tool per wallet.** Don't import the same key into several bots. If something gets drained, you need to know which tool leaked it.

**Why it's good**
- Each family fits a different style, so you can match the tool to how you actually trade.
- Telegram bots need no browser setup and work anywhere.
- Terminals give the richest information on one screen.
- Built-in and self-built options let you keep the key yourself.

**Why it's bad / risks / limitations**
- **Telegram bots** inherit Telegram's risks: account takeover, impersonator bots with near-identical usernames and scam "support" DMs (→ 9.11).
- **Web terminals** are cloned constantly. Fake sites appear in search ads and replies and drain anyone who logs in or "connects" (→ 2.11).
- **Extensions** can read and change what you see in the browser. A malicious one can swap addresses or add hidden transfers to transactions. In late 2025 Socket researchers reported a Chrome extension, "Crypto Copilot", that added a hidden SOL transfer to users' Raydium swaps ⏳.
- **Self-built bots** move all the risk onto you: bugs, leaked keys in code repositories and mistakes in transaction building.
- **Built-in tools** often lack the speed, filters and automation that short-term traders want.
- Families keep merging, so a "Telegram bot" may also have a web terminal and an extension, which means more ways in for an attacker.

**Expert notes**
- The real dividing line is not the interface but the **signing model**: (a) provider signs with a key it holds, (b) a third-party embedded-wallet system signs under rules you approve, or (c) you sign in your own wallet. Ask which one applies before anything else.
- Some terminals let you trade with a connected external wallet but need a pop-up per trade, which is slower. Others create an embedded wallet for instant trades. Many users end up on the embedded wallet for speed without noticing the custody change.
- A bot's username is its identity on Telegram. Usernames that differ by one character (`_bot` vs `bot`, `l` vs `I`) are a standard impersonation trick. Always reach the bot through the link on the official website.
- Extensions update automatically. An extension that was safe when you installed it can be sold or hijacked and pushed a malicious update later. This has happened across the wider browser ecosystem, not just in crypto.
- Self-built bots do not have to be fast to be useful. Many experienced traders build them for **discipline and logging** (strict size limits, automatic journaling) rather than speed (→ 23.25).
- Copy-trading and sniping features exist in all families now, but their quality varies a lot (→ 23.17, 23.19).

**Worked example (hypothetical)**
- Ben trades on his phone during his commute and wants quick sells. A Telegram bot suits him, so he secures his Telegram with two-step verification before anything else.
- Chloe trades at a desk, watches 20 new launches at once and wants filters. A web terminal suits her, and she checks that she can export the embedded wallet's key.
- Dev, a software engineer, wants strict risk limits and a full trade log. He builds a small bot using an aggregator API and keeps the key in a secrets manager (→ 23.28).
- All three keep their savings in a separate hardware-wallet vault that never touches any of these tools (→ 2.7, 2.8).

**Related**
→ 2.11 Phishing & fake sites · → 2.15 Device & browser hygiene · → 5.6 Terminals · → 5.7 Telegram bots · → 23.13 Other terminals & built-in trading · → 23.24 Bot scams · → 23.25 Bot architecture

---

## 23.3 — How they work under the hood: generated wallets, keys, RPCs & transaction sending

**Level:** 🔵 Beginner

**What it is**
- Every bot or terminal does the same five jobs: **hold or reach a key**, **watch the market**, **build a transaction**, **sign it**, and **get it into a block quickly**. Knowing these five jobs tells you where things can break and where your risk sits.
- **Wallet generation.** When you press "Start" in a Telegram bot or sign up to a terminal, the provider creates a new keypair (private key + public address). Your "account" is that address on-chain, plus a record on their servers linking it to your Telegram ID or login.
- **Key storage models** (roughly from most to least provider control):
  - *Server-held keys:* the provider stores your private key (hopefully encrypted) and its servers sign whenever you press a button. Most classic Telegram bots work like this.
  - *Embedded-wallet / key-management services:* the key is split or kept in secure hardware by a specialist provider, and signing happens under rules tied to your login. This reduces some risks, but the system can still sign without a pop-up, by design.
  - *Your own wallet:* you connect Phantom, MetaMask, Rabby etc. and approve each transaction. Slowest, but the provider never holds the key.
- **"Non-custodial" is a marketing word, not a guarantee.** DEXX described its wallets as non-custodial, yet after its November 2024 hack, community members reported that exported private keys could be seen in plaintext through browser developer tools, which suggested they were held on its servers (→ 23.4).
- **RPC (Remote Procedure Call) nodes** are the servers that read blockchain data and accept transactions (→ 3.13, 10.12). The quality of the provider's RPCs largely decides how fast your trades land.
- **Market watching.** Terminals run indexers that watch every new pool, launch and trade in real time (on Solana often via low-latency data streams from validators/RPC providers) and push them to your screen over a live connection ⏳.
- **Building the transaction.** For a buy, the server works out the route (bonding curve, DEX pool, or an aggregator such as Jupiter), the expected output, and the minimum output allowed by your slippage setting (→ 5.8).
- **Fee instructions.** On Solana the transaction also includes *compute budget* instructions that set the priority fee (a price per unit of compute), and often a small SOL transfer as a **tip** to a block-engine operator such as Jito (→ 5.9, 10.6).
- **The platform's own fee** is usually taken inside the same transaction, either as an extra transfer to the provider's fee wallet or by the provider's router contract keeping a cut. You can see it on an explorer (→ 23.5).
- **Sending.** The signed transaction goes out through one or more routes at once: standard RPC, "staked" connections that validators prioritise, block-engine bundles (Jito on Solana), or private relays/RPCs on EVM chains that hide it from the public mempool ⏳.
- **Confirming.** The bot watches for confirmation, retries if the transaction is dropped, and updates your balance and PnL. If the transaction fails (slippage exceeded, price moved, blockhash expired) you usually still pay the base and priority fee (→ 5.14).
- **EVM chains are different in one important way: approvals.** To sell a token through a bot's router contract, your wallet first grants that contract permission to move the token (→ 2.9, 19.7). A bug in the router can let an attacker use those approvals, which is exactly what happened to Maestro and Unibot in 2023 (→ 23.4).
- **Solana swaps don't need standing approvals** for normal trading, because the owner signs each transaction. The risk moves to whoever holds the signing key.
- **Telegram adds a messaging layer.** Your button press goes from your app to Telegram's servers to the bot's servers. The bot trusts that the message came from your Telegram account. Banana Gun's September 2024 incident was attributed by the team to a vulnerability in the "Telegram message oracle" it used (→ 23.4).

**What it's used for**
- **Diagnosing problems.** "My buy failed" could be slippage, an expired blockhash, an overloaded RPC or a tip too small. Knowing the pipeline tells you which.
- **Judging providers.** Asking "where is the key stored, how is signing authorised, which RPCs do you use?" separates serious providers from risky ones.
- **Reading your own transactions** on Solscan or Etherscan to confirm what you were charged and what really happened (→ 6.4, 10.1).
- **Understanding why tips matter.** Most landing speed comes from the sending route and the fee/tip, not from the button.
- **Preparing for Part 4,** where you build the same pipeline yourself.

**How to use it (trace one of your own trades)**
1. Make a small test buy in your bot or terminal.
2. Copy the transaction signature/hash from the bot (most show a link) and open it on Solscan or Etherscan.
3. Check the **signer**: it should be your bot wallet address. If it is a different address, find out why before trading more.
4. On Solana, find the **compute budget instructions**: one sets a compute limit, the other a price per compute unit. Multiply them to see your priority fee, or read it from the explorer's fee field.
5. Look for a **SOL transfer to a tip account** (often labelled as a Jito tip on explorers) and note the amount.
6. Look for a **transfer to the provider's fee wallet** or a router instruction. Compare it with the advertised fee percentage.
7. Find the **swap instruction** itself and check which pool or program it used (pump.fun curve, PumpSwap, Raydium, Meteora, or an aggregator route).
8. On EVM, open your wallet on an approvals checker (→ 2.9) and see which **router contracts** your bot wallet has approved, and for how much.
9. Save this as a reference. Next time a trade looks wrong, compare it with your known-good example.

**Why it's good**
- Server-side signing removes the slowest human step, the wallet pop-up, which is why these tools feel instant.
- Professional providers pay for premium RPCs, staked connections and block-engine access that a beginner couldn't easily set up.
- Bundling the swap, fee and tip into one transaction means you either get the whole thing or nothing (apart from network fees on failure).
- Everything is visible on-chain, so you can audit fees and routes yourself rather than trusting the dashboard.

**Why it's bad / risks / limitations**
- **Instant signing cuts both ways.** If a system can sign without asking you, anyone who takes over that system, or your login to it, can also sign without asking you.
- **Centralised key stores are honeypots.** One server holding thousands of users' keys is a far more attractive target than any single user's laptop.
- **Off-chain logic is invisible.** Stop-losses, limit orders and copy-trades run on the provider's servers. If they lag or go down, your order doesn't fire (→ 23.23).
- **Router contracts on EVM concentrate risk** in one piece of code that many users have approved.
- **You can't verify the server code.** Even with an audit, you are trusting what the provider runs today.
- **Failed transactions still cost money,** and aggressive retries during congestion can cost more in fees than you expected.

**Expert notes**
- "Exportable key" doesn't mean "only you have the key". If you can export it, the provider's system can read it at some point. Export is a recovery feature, not proof of non-custody.
- Some embedded-wallet systems let you set **policies** (for example, withdrawals only to whitelisted addresses, or withdrawal confirmations). Where offered, these are worth more than any speed setting ⏳.
- On Solana, a transaction references a recent blockhash and expires after roughly a minute or so if not included. Bots resend until confirmation or expiry, so a "stuck" trade usually resolves one way or the other quickly.
- Sending the same transaction through several routes at once is normal. It's still one signed transaction, so it can only execute once.
- Priority fee = compute units × price per unit. A swap through a complex route uses more compute units, so the same "price" setting can cost more on some trades than others (→ 23.20).
- On EVM, private RPCs and relays keep your transaction out of the public mempool, which is the main defence against sandwiching there (→ 5.10). On Solana there is no public mempool in the same sense, but sandwiching still happens through other channels, which is why "MEV protection" settings exist (→ 23.7).
- Data and execution are separate systems. A terminal can show a stale price while its execution engine works fine, or the other way round. When something looks wrong, check DexScreener or an explorer independently.
- Your bot wallet is a normal on-chain wallet. You can import its exported key into Phantom or another wallet and move funds without the bot, which matters if the bot goes offline (→ 23.6).

**Worked example (hypothetical)**
- Fatima buys 0.5 SOL of a token through a Solana terminal and opens the transaction on Solscan.
- She sees: two compute budget instructions (priority fee about 0.0004 SOL), a SOL transfer of 0.001 SOL to an account labelled as a Jito tip, a SOL transfer of 0.005 SOL to the terminal's fee wallet (1% of 0.5 SOL), an instruction creating her token account, and the swap on the pump.fun bonding curve.
- Total cost on top of the swap: about 0.0064 SOL plus refundable token-account rent, about 1.3% of the trade before any price impact or slippage.
- She confirms the signer is her terminal wallet. She then exports that wallet's key, imports it into a spare Phantom profile and checks the same balance appears, so she knows she can reach her funds without the terminal.
- All the figures here are illustrative. Real fee levels and tip sizes vary by tool and by network conditions ⏳.

**Related**
→ 3.13 RPCs & explorers · → 5.9 Priority fees & tips · → 5.10 MEV · → 10.1 Reading raw transactions · → 10.12 RPC infrastructure · → 19.8 Transactions & fees · → 23.20 Priority fees & Jito · → 23.26 Solana execution technically

---

## 23.4 — Custody & security risk: who holds your keys (and past bot hacks)

**Level:** 🔵 Beginner

**What it is**
- **Custody** means who can move the funds. In crypto, whoever can sign with the private key controls the money, whatever the app or terms of service say (→ 2.1, 2.2).
- With most Telegram bots and many terminals, **the provider can sign with your key**. In practice that makes them custodial, even when the marketing says "non-custodial" or "you own your wallet".
- Unlike a UK bank or a regulated broker, these services generally have **no deposit protection** (no FSCS cover), usually no UK regulatory permission for this activity, and often anonymous or offshore teams. If funds go, repayment is at the provider's discretion ⏳.
- **The risk has seven doors.** You can lose money through: (1) provider key compromise, (2) smart-contract/router bugs, (3) app or infrastructure vulnerabilities, (4) insiders misusing access or data, (5) your own account or device being compromised, (6) impostor bots, sites and extensions, and (7) the business pausing, closing or failing.
- **Reported incidents, 2023–2026** (figures as reported at the time; sources differ on exact amounts):

| Date (reported) | Tool | Type | Reported impact | Outcome (as reported) | Door |
|---|---|---|---|---|---|
| 24 Oct 2023 | Maestro (TG bot, EVM) | Router contract exploit draining tokens users had approved | ~280 ETH | Maestro said it refunded affected users in full, paying ~610 ETH in total from its revenue | 2 |
| 31 Oct 2023 | Unibot (TG bot, EVM) | New router contract approval exploit | ~$560k–$640k | Team pledged compensation | 2 |
| Late Mar 2024 | Solareum (TG bot, Solana) | Wallet-draining exploit, 2,000+ SOL | ~$520k, 300+ users reported | Shut down; said it couldn't afford refunds | 1/3 |
| 19 Sep 2024 | Banana Gun (TG bot, EVM + Solana) | Attributed by team to a Telegram message-oracle vulnerability | ~$3M from 11 users (team figure) | Team refunded from its treasury; bots briefly switched off | 3 |
| 16 Nov 2024 | DEXX (Solana terminal) | Centralised private keys reportedly leaked | Estimates ~$17M–$30M; thousands of wallets | Pledged compensation; claimed "non-custodial" design disputed | 1 |
| Dec 2024–Jan 2025 | Fake "Safeguard" verification bots (Telegram) | Bots tricked users into running PowerShell malware that steals keys | Multiple victims reported | Telegram removed the bots it identified | 5/6 |
| Nov 2025 (disclosed) | "Crypto Copilot" Chrome extension | Added a hidden SOL transfer to Raydium swaps | Small on-chain total reported, low install count | Takedown requested by researchers | 6 |
| Feb 2026 | Axiom (terminal) | ZachXBT alleged an employee used internal tools to look up users' wallets for insider trading | Allegation, unproven; data/privacy, not theft | Axiom said it took steps and revoked access | 4 |
| 1 Jun 2026 | BullX (terminal) | Trading in app paused "for upgrades" | Users lost the trading service; withdrawals reportedly kept open | No confirmed restart as of late 2026 ⏳ | 7 |
| 26 Oct 2026 | Bloom (TG bot, Solana) | Wallets drained in ~94 seconds; team blamed remote code execution in a third-party module | ~9,400 SOL (~$950k) reported | Team pledged 100% repayment to new wallets ⏳ | 3 |

- **Pattern 1 — keys held centrally get stolen centrally.** DEXX shows the worst case: one breach, thousands of wallets. Solareum shows what happens when the provider can't pay: users simply lose.
- **Pattern 2 — contract bugs hit everyone who approved the contract.** The Maestro and Unibot router exploits both used token approvals users had granted to the bot's router (→ 2.9).
- **Pattern 3 — the weak link is often not the key store but something around it:** a messaging oracle (Banana Gun), a third-party code module (Bloom, as the team described it). Attackers look for any path that leads to a signature.
- **Pattern 4 — insider and data risk is real even with no theft.** A terminal sees every wallet you link, every token you watch and every trade you make. The Axiom allegations (unproven) and pump.fun's May 2024 incident, in which a former employee was reported to have used privileged access to drain about $1.9M from the platform, show that people inside a company are part of the threat model.
- **Pattern 5 — most individual losses come from the user side:** phishing clones, fake support DMs, malware and stolen Telegram accounts. These rarely make headlines, but they are the most common route (→ 9.11, 23.24).
- **Pattern 6 — reimbursement is discretionary.** Maestro and Banana Gun refunded; Solareum didn't; other pledges are only as good as the treasury behind them. Never size positions on the assumption that you'll be made whole.
- **Pattern 7 — tools disappear.** Pauses (BullX), shutdowns after acquisitions (Vector.fun's apps, per Coinbase) and closures after hacks (Solareum) all leave you needing to get funds out on your own.

**What it's used for**
- **Sizing your bot balance.** If you accept that the provider could lose everything in the wallet tomorrow, you naturally keep only what you can afford to lose there.
- **Choosing between tools.** Track record, how incidents were handled, transparency about key management and the size of the treasury all matter more than a 0.1% fee difference.
- **Planning recovery.** Knowing in advance how to export the key, where else you could import it and how to sweep funds turns a crisis into a routine task (→ 23.6, 2.16).
- **Spotting marketing spin.** Words like "non-custodial", "bank-grade security" and "audited" mean nothing without specifics.

**How to use it (a custody-risk routine)**
1. **Assume compromise is possible** and decide your maximum bot balance before funding (for example, one day's trading money, not your bankroll).
2. **Before signing up, research the tool's incident history.** Search "[tool name] hack", "[tool name] exploit" and "[tool name] drained" on reputable crypto news sites, and read how the team responded.
3. **Ask the custody question directly:** where are keys stored, who can trigger a signature, can I export the key, can I set withdrawal whitelists or confirmations?
4. **Export and back up the key** of every bot wallet immediately, offline (→ 23.6). If the bot vanishes, this is your only way in.
5. **Use one tool per wallet** and never import a wallet that holds anything else. Solareum-era victims had reportedly exported keys from one bot and imported them into others, which made the source of the leak harder to establish.
6. **On EVM, review and revoke router approvals** you no longer need (→ 2.9). Approvals to a bot router stay live until you remove them.
7. **Sweep profits to your vault** on a fixed schedule, such as daily or after any large win (→ 2.8).
8. **Lock down the login:** Telegram two-step verification, authenticator-app 2FA (not SMS) on terminal accounts, passkeys where offered, and no reused passwords (→ 2.14).
9. **Watch for incident news.** Follow the tool's official channels. If a hack is reported, don't wait: move remaining funds to a brand-new wallet whose key the tool never saw.
10. **After any incident, treat the old key as burned.** Even if the team says keys were "not accessed", Bloom's advice in 2026 was to move to wallets with freshly generated keys.

**Why it's good**
- Understanding custody lets you use fast tools while capping the damage to a small, known amount.
- The incident record shows clear, repeatable lessons, so you don't have to learn them with your own money.
- A clear routine (export, cap, sweep, revoke) takes minutes a week.

**Why it's bad / risks / limitations**
- You can't audit the provider's servers, staff or third-party code, so some risk always remains.
- Exporting and backing up keys creates another copy that you must protect. A screenshot of a private key in cloud photos is a common leak.
- Reported figures in incident write-ups are often estimates, and early reports frequently get revised. Treat them as indications of scale, not exact facts.
- Platform pauses can freeze trading (but not withdrawals) at the worst moment, leaving you holding tokens you can only sell by importing the key elsewhere.
- UK consumer protections that you might expect from a bank or regulated firm generally don't apply. Complaints routes such as the Financial Ombudsman are unlikely to cover an unregulated offshore bot ⏳ (→ 12.7).

**Expert notes**
- The safest custody model for speed is a **dedicated hot wallet you generated yourself**, used only for one tool and capped in size, plus a vault wallet that never connects to anything (→ 2.8).
- Specialist embedded-wallet and key-management services reduce the "one database of plaintext keys" risk, but they don't remove the provider's ability to request signatures. Policies and withdrawal confirmations are the controls that matter.
- **Speed of response decides losses.** The Bloom drain was reported as lasting about 94 seconds. You can't react in that window, so only your pre-set balance cap protects you.
- Incidents often come in waves. When one bot is exploited, attackers and copycat phishers target users of similar bots with "migrate your funds" scams. Any message telling you to move funds via a link is suspect (→ 23.24).
- On EVM, prefer bots that approve exact amounts or use per-trade approvals, and check whether the router contract is upgradeable. An upgradeable router can be changed after you approved it ⏳.
- Privacy is also custody-adjacent. Your terminal knows your linked wallets, trackers and habits. Keep tracked wallet lists and alpha you care about out of tools you don't trust, and remember that any leak of that data can be traded against you (→ 22.30).
- A provider refunding users is a good sign about the team, but it is not insurance. Treasury size and willingness can change from one incident to the next.
- If you hold large positions, don't leave them in the bot wallet. Move longer-term holds to your own wallet where only you can sign.

**Worked example (hypothetical, modelled on the reported incident patterns)**
- Grace keeps 2 SOL in a Solana bot wallet and 40 SOL in a hardware-wallet vault. She sweeps profits every evening.
- One morning the bot's official channel reports "unauthorised transfers" and the bot is switched off. Her bot wallet shows 0 SOL. It was drained in the first minute.
- She loses 2 SOL, not 42. Because she exported the key on day one, she imports it into a spare wallet to confirm the balance is gone and to check whether any tokens remain. A few low-value tokens are still there. She sells them from the imported wallet without using the bot.
- She does **not** click any "claim your refund" links in replies. She only follows announcements in the official channel she bookmarked months ago, and she generates a completely new wallet for any future trading.
- She records the loss for her tax records (→ 12.5) and notes that losses from theft are treated differently from trading losses for UK tax, so she checks HMRC guidance or an adviser (→ 12.2) ⏳.

**Related**
→ 2.1 Custodial vs self-custodial · → 2.8 Wallet architecture · → 2.9 Token approvals · → 2.14 2FA & account security · → 2.16 If you're hacked · → 9.11 Telegram scams · → 16.8 Emergency checklist · → 23.23 Failure modes · → 23.24 Bot scams · → 23.28 Key management

---
