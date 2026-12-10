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
