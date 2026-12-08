# 09 — Scams, Rugs & Risks

> How people actually lose money in meme coins, and how to recognise each trap before it closes on you.
> This section is **defensive**: every scam is explained so you can spot and avoid it, never so you can run it.
> Read it early (it's on the Beginner path) and come back often. Scams evolve; the patterns underneath them rarely do.
> **Not financial advice.** Items marked ⏳ are time-sensitive and should be checked against current sources.

**Contents**
- 9.1 Overview: how people lose money
- 9.2 Hard rug pulls
- 9.3 Soft rugs & slow rugs
- 9.4 Honeypots
- 9.5 Pump & dumps
- 9.6 Bundled launches & insider supply
- 9.7 Sniper & dev-insider dumps
- 9.8 Fake volume & fake holders
- 9.9 Fake socials, bots & paid shills
- 9.10 Celebrity & impersonation scams
- 9.11 Telegram & Discord scams
- 9.12 Fake support & recovery scams
- 9.13 Malicious contracts & hidden functions
- 9.14 Platform & counterparty risk
- 9.15 The master red-flag checklist

---

## 9.1 — Overview: how people lose money

**Level:** 🟢 Zero

**What it is**
A map of all the ways money leaves your wallet in the meme coin world. It helps to sort losses into four buckets:

1. **Outright theft**: someone gets your seed phrase (the 12/24 recovery words), tricks you into signing a malicious transaction (a *wallet drainer*), or steals from a platform holding your funds.
2. **Rigged tokens**: the token itself is a trap. Examples are honeypots you can't sell, contracts that let the dev print new supply, or liquidity the dev can pull.
3. **Rigged markets**: the token works, but the game is stacked. Insiders hold hidden supply, snipers bought first, volume is fake, and paid promoters are timed to sell to you.
4. **"Fair" losses**: nobody cheated you. You bought the top, sized too big, paid heavy slippage, or held a coin as attention moved elsewhere. Across the whole market this is probably the biggest bucket, and the hardest one to accept.

**What it's used for**
Working out which bucket a risk falls into tells you which defence applies. Wallet hygiene (Section 02) stops theft. Contract and holder checks (Section 06) catch rigged tokens. Skepticism about hype and volume protects you from rigged markets. Position sizing and exit plans (Section 08, 14) limit fair losses.

**How to spot & avoid it**
1. Before you buy, ask: *"How could I lose 100% here?"* List the specific ways.
2. Run the 60-second rug check (→ 16.2) on every token.
3. Never type your seed phrase anywhere except when restoring a wallet on a device you control.
4. Use a separate "trading/burner" wallet holding only what you're willing to lose (→ 2.8).
5. Assume every unsolicited DM, "support agent", and "guaranteed" call is hostile.

**Why it's good**
Knowing the full threat model turns vague fear into a checklist you can actually run. Most scams are variations on a dozen patterns.

**Why it's bad / risks**
No checklist catches everything. A token can pass every automated check and still be insider-controlled. False confidence after "it passed RugCheck" is itself a risk.

**Expert notes**
- Most meme coins go to near zero even without a scam, simply because attention moves on (→ 7.13). Treat "it wasn't a rug" as the bare minimum, not a reason to buy.
- Scammers copy the language of safety: "LP burned", "renounced", "CTO", "doxxed dev". Each claim has to be checked on-chain, not taken on trust.
- On launchpads like pump.fun, the contract is standardised, so the risk moves away from *contract tricks* and toward *market tricks*: bundles, snipers, fake volume and coordinated dumps.

**Related**
→ 1.12 Realistic expectations · → 2.10 Wallet drainers · → 6.15 Full research checklist · → 9.15 Master red-flag checklist · → 14.8 Gambling addiction warning signs

---

## 9.2 — Hard rug pulls

**Level:** 🔵 Beginner

**What it is**
A **rug pull** is when the people behind a token take the money and leave holders with something worthless. A *hard* rug happens suddenly and is usually built into the setup. The classic forms are:
- **Liquidity pull:** the dev created the liquidity pool (LP, the pot of token + SOL/ETH that makes trading possible) and still holds the LP tokens, the receipt for that pot. They withdraw the pool and the price collapses to roughly zero within one transaction.
- **Mint-and-dump:** the contract still has **mint authority**, the power to create new tokens. The dev mints billions more and sells them into the pool.
- **Freeze rug (Solana):** with **freeze authority** still active, the dev can freeze holders' token accounts so they can't sell, then exit on their own terms.
- **Contract switch:** an upgradeable (proxy) contract gets swapped for a malicious version.

**What it's used for**
Scammers use it for a fast, near-certain exit. It shows up most on tokens deployed manually, outside standardised launchpads.

**How to spot & avoid it**
1. **Check LP status.** Is the LP burned (sent to a dead address), locked in a reputable locker with a visible unlock date, or held by a wallet? Held by a wallet is the danger case. DexScreener, RugCheck and block explorers show this (→ 4.10, 6.9).
2. **Check mint & freeze authority.** On Solana both should be *revoked/disabled*. On EVM chains, look for a `mint` function callable by the owner.
3. **Check ownership & upgradeability.** Is the contract renounced? Is it a proxy (upgradeable)?
4. **Check liquidity vs market cap.** Tiny liquidity relative to market cap means a small pull wipes out holders anyway.
5. **Watch the deployer.** Has this wallet rugged before? (→ 6.8)

**Why it's good**
Nothing about it is good for holders. The one useful thing is that hard rugs are the *most detectable* scam type, because the levers (LP, mint, freeze) are visible on-chain.

**Why it's bad / risks**
Losses are total and instant. Even a "locked" LP can be a trap if the lock expires in hours, if the locker is a fake contract, or if only a small share of the LP is locked.

**Expert notes**
- pump.fun-style launchpads take away the classic liquidity pull. Supply is fixed, mint/freeze are disabled, and at graduation the liquidity is created by the platform (historically the LP was burned; check current behaviour ⏳). That *doesn't* stop insider dumps (→ 9.6, 9.7).
- "LP burned" only protects the *pool*. If insiders hold 40% of supply, they can still drain most of the pool's quote asset (the SOL/ETH side) by selling.
- Token-2022 on Solana adds extensions (permanent delegate, transfer hooks, transfer fees) that can recreate rug mechanics on a "renounced" token (→ 9.13).

**Related**
→ 4.10 LP burning & locking · → 4.11 Mint/freeze authority · → 6.5 Safety checkers · → 9.3 Soft rugs · → 9.13 Malicious contracts

---

## 9.3 — Soft rugs & slow rugs

**Level:** 🔵 Beginner

**What it is**
A **soft rug** is when the team doesn't use a contract trick. They just sell their (often large or hidden) holdings into buyers and abandon the project. The contract is "safe", and the outcome is the same.
A **slow rug** stretches this out over weeks or months. The team keeps posting and promising, while team wallets steadily sell, "marketing wallets" get emptied, LP is gradually withdrawn, or a treasury drains.

**What it's used for**
These are the commonest exit methods because they look like ordinary market activity and give the team plausible deniability ("we needed to fund marketing", "whales dumped, not us").

**How to spot & avoid it**
1. **Identify team/dev wallets early.** Note the deployer, its funding source and any wallets it sent tokens to (→ 6.8, 6.7).
2. **Track them.** Put dev and top-holder wallets in a wallet tracker (Cielo, GMGN, Arkham ⏳) and get alerts on sells.
3. **Watch the pattern, not the words.** Regular sells from linked wallets during "good news" posts are a classic slow-rug signal.
4. **Check "marketing" or "dev" allocations.** Are they vested on-chain (a smart-contract lock with a schedule) or just "trust me"?
5. **Watch community health.** Fewer dev updates, deleted roadmap items, a locked Telegram, mods banning people who ask questions: all warning signs.
6. If the dev sells meaningfully, treat it as information and reassess your position.

**Why it's good**
For readers, soft rugs are slower than hard rugs, which leaves a window to see the signals and leave.

**Why it's bad / risks**
- Hard to prove, and usually not illegal in an obvious way in many jurisdictions, so recovery is close to impossible.
- Hidden supply spread across dozens of wallets makes a "small dev bag" look harmless.
- Loyal communities often defend the team until the end ("FUD!"), which delays exits.

**Expert notes**
- A dev selling *some* tokens is not automatically a rug. On launchpads with creator fees (→ 4.15), devs may earn from volume rather than from selling. What matters is transparency and proportion.
- The phrase "dev sold, CTO incoming" is common. A community takeover (→ 4.14) can rescue a coin, but it can also be the same insiders running a second extraction.
- Slow rugs often line up with liquidity events such as a CEX listing or a big KOL post. Insiders use the extra buy-side liquidity to exit.

**Related**
→ 4.13 Dev allocations & vesting · → 4.14 CTO · → 6.8 Dev wallet history · → 6.14 Wallet tracking · → 9.7 Insider dumps

---

## 9.4 — Honeypots

**Level:** 🔵 Beginner

**What it is**
A **honeypot** is a token you can buy but can't sell, or can only sell at a 90–100% "tax". The price chart often looks fantastic, all green candles, *because nobody can sell*. Only the scammer's whitelisted wallets can exit.
Common mechanisms:
- A sell tax that the owner can raise to 99–100% after launch.
- A blacklist that stops non-whitelisted wallets from transferring.
- Transfer logic that reverts (fails) when the recipient is the liquidity pool, which is how a sell works on an AMM.
- A `maxSell`/`maxTx` limit that the owner can set to zero.
- On Solana: an active freeze authority, or Token-2022 transfer hooks/permanent delegate used to block or claw back transfers.

**What it's used for**
Scammers use it to collect buy-side money with zero sell pressure, then drain the pool. The Squid Game (SQUID) token in 2021 is the famous case (→ 13.12).

**How to spot & avoid it**
1. **Simulate a sell before buying.** Use Honeypot.is (EVM), Token Sniffer, GoPlus, or RugCheck (Solana) ⏳. They simulate buy and sell and report taxes.
2. **Look for real sells on-chain.** On DexScreener/explorer, look for successful sells from *many different, unrelated* wallets. A chart with almost no red candles is suspicious in itself.
3. **Check modifiable taxes.** Is there a function like `setFees`/`setTax` with no upper bound? Is the contract unverified (source code not published)?
4. **Check freeze authority and Token-2022 extensions** on Solana.
5. **Test with a tiny amount** if you must, and sell it immediately. Bear in mind this proves nothing about *future* behaviour if the owner can still change taxes.

**Why it's good**
Most honeypots are mechanically detectable through simulation and contract reading.

**Why it's bad / risks**
- **Delayed honeypots** pass simulation at launch, then flip (taxes raised, blacklist turned on) once enough money is in.
- Some contracts detect simulation tools or only block wallets that aren't on the whitelist, so simulations can show a false "safe".
- Unverified contracts can hide anything.

**Expert notes**
- "Renounced ownership" only helps if *every* dangerous function was owner-gated. Some contracts have a second privileged role (e.g. `_marketingWallet`, `operator`) that survives renouncement.
- Watch for `tx.origin` checks or obscured logic in `_transfer` (→ 10.8).
- If you're already in a honeypot, sending tokens to "unlock services" won't help. Those are recovery scams (→ 9.12).

**Related**
→ 6.5 Safety checkers · → 9.13 Malicious contracts · → 10.8 Smart contract red flags · → 13.12 Squid Game token

---

## 9.5 — Pump & dumps

**Level:** 🔵 Beginner

**What it is**
A **pump and dump** is a coordinated scheme. Organisers buy a token cheaply, push the price up with hype, paid promotion, or orchestrated "call" posts, then sell into the buyers they attracted. In meme coins it ranges from Telegram "pump groups" announcing a coin at a set time, to KOL (key opinion leader / influencer) networks paid in tokens to shill at the same moment, to whole launches run as a single extraction.

**What it's used for**
Organisers use it to turn other people's attention and FOMO (fear of missing out) into exit liquidity, meaning buyers they can sell to.

**How to spot & avoid it**
1. **Sudden, synchronised promotion.** Many accounts post the same ticker within minutes, often with near-identical wording.
2. **Check who bought before the hype.** Wallets that bought minutes or hours before the KOL posts and are now selling are the organisers (→ 6.14).
3. **"Call" channels with perfect records.** These are often cherry-picked, or the caller bought well before posting.
4. **Time pressure.** "Buying at 3:00 UTC sharp", "last chance", "next 100x". Real opportunities don't need countdowns.
5. **Rule:** if you're hearing about it from a paid or anonymous promoter, assume you're the exit liquidity. Size accordingly or skip.

**Why it's good**
For participants, nothing. Recognising the pattern does stop you buying the top of a coordinated move.

**Why it's bad / risks**
- Late buyers fund the organisers' profits. The price often falls 70–95% in minutes or hours.
- In many jurisdictions pump-and-dump schemes and undisclosed paid promotion can be illegal market manipulation or fraud (→ 12.8, 12.11). Joining a pump group can also put *you* at legal risk.

**Expert notes**
- The modern version is quieter: insiders split supply across many wallets (→ 9.6), KOLs get allocated tokens before launch, and posts are staggered to look organic.
- Look at the *order of events*: wallet accumulation → first KOL post → more posts → distribution. On-chain timestamps against post timestamps tell the story.
- High-profile incidents such as LIBRA (→ 13.11) showed that even official-seeming promotion can sit on top of insider-heavy distribution.

**Related**
→ 7.8 KOLs & influencers · → 9.9 Paid shills · → 11.7 KOL marketing · → 12.8 Market manipulation law · → 13.11 LIBRA

---

## 9.6 — Bundled launches & insider supply

**Level:** 🟡 Intermediate

**What it is**
A **bundled launch** is when the creator (or insiders) buys a large share of supply at launch through many wallets in the same block, often in the very transaction bundle that creates the token. On Solana this is typically done with **Jito bundles**, groups of transactions that execute together and in order (→ 10.6). The effect: the dev might control 20–60% of supply while each wallet looks like a small, independent holder, and the "dev holds 0%" label on screeners looks clean.

**What it's used for**
Insiders use it to hide concentrated ownership, get the cheapest possible entry on a bonding curve, and avoid the "dev bought a lot" red flag that scares buyers away.

**How to spot & avoid it**
1. **Check the first block/slot.** On Solscan or a terminal's trade list, look at the earliest trades. Are many buys in the *same slot* as creation, or within 1–2 slots?
2. **Use bundle detectors.** Several tools and terminals flag bundled supply (e.g. GMGN's "bundle" metrics, Axiom/Photon holder labels, third-party bundle checkers ⏳; features change often).
3. **Check funding sources.** Do the early wallets share a funder, or were they all funded minutes before launch from the same CEX withdrawal pattern? Bubblemaps-style cluster views help (→ 6.7).
4. **Look for identical amounts and fresh wallets.** Many buys of almost the same size from wallets with no prior history is a strong tell.
5. **Add up the cluster.** If linked wallets hold >10–15% combined, treat the dev as holding that much.

**Why it's good**
Nothing, for buyers. Spotting it just tells you the real supply distribution.

**Why it's bad / risks**
- Bundled supply can be dumped all at once, collapsing price.
- It makes holder counts and "top 10 %" metrics misleading.
- Insiders can sell gradually across wallets, which looks like organic profit-taking.

**Expert notes**
- Not every same-slot buyer is an insider. Professional snipers (→ 9.7) also land in the first slots. The difference is *links*: shared funding, shared timing patterns, transfers between them.
- Sophisticated bundlers fund wallets through several hops, mixers or different CEX accounts, and vary buy sizes to defeat simple detectors. Forensics in depth → 10.7.
- Bundled wallets often *transfer* tokens to fresh wallets after launch to break the visible link. Check token transfers, not just buys.

**Related**
→ 6.6 Holder distribution · → 6.7 Bubblemaps · → 9.7 Sniper dumps · → 10.6 MEV & Jito · → 10.7 Bundle detection forensics

---

## 9.7 — Sniper & dev-insider dumps

**Level:** 🟡 Intermediate

**What it is**
**Snipers** are bots or traders that buy a token in the first seconds or blocks after launch, often by watching for new pool or token-creation events and paying high priority fees. **Dev-insider dumps** happen when the creator, their friends, or pre-arranged wallets that got cheap early supply sell into later buyers. Both create heavy sell pressure soon after launch or right after the first hype wave.

**What it's used for**
Snipers want to capture the steepest early part of the price curve. Insiders use early access to guarantee profit regardless of whether the project succeeds.

**How to spot & avoid it**
1. **Check sniper share.** Many terminals and checkers show "snipers" or "first 70 buyers" and how much of their position they still hold ⏳.
2. **Dev holdings & history.** Did the dev buy at launch? Has their deployer wallet launched many tokens that were dumped within an hour? (→ 6.8)
3. **Watch top-holder P&L.** If the top holders are sitting on 20–50× gains with large unsold bags, they're potential sellers.
4. **Avoid chasing the first pump.** Many sniped launches dump hard once snipers take profit. Waiting for that first flush is one reason second-leg strategies exist (→ 8.11).
5. **Set alerts** on dev and large early-holder wallets.

**Why it's good**
Sniping is not inherently a scam; it's aggressive but often legitimate trading. Knowing who's sitting on cheap supply helps you time entries.

**Why it's bad / risks**
- Your entry is their exit. Late buyers in heavily sniped tokens face persistent sell pressure.
- Dev-insider dumps combined with hype amount to a pump & dump (→ 9.5).
- Insiders sometimes pretend to be snipers to hide their links to the dev.

**Expert notes**
- "Dev sold" isn't the whole story. A dev who sells 2% of supply matters less than an unlinked cluster holding 25%.
- After the snipers have exited, a token with real community interest can trend more healthily. A *clean* holder list after the flush is a better signal than a clean list at launch.
- Some launchpads have experimented with anti-sniper mechanics (dynamic fees, delayed trading, creator restrictions) ⏳. Check what the current platform rules actually are.

**Related**
→ 8.8 Sniping new launches · → 8.11 Second-leg plays · → 9.6 Bundled launches · → 6.14 Wallet tracking

---

## 9.8 — Fake volume & fake holders

**Level:** 🟡 Intermediate

**What it is**
Metrics on screeners can be faked:
- **Wash trading / volume bots:** the same entity buys and sells to itself (often across many wallets) to inflate 24h volume and transaction counts.
- **Maker/holder inflation:** bots make many tiny buys from fresh wallets so the token shows thousands of "makers" (unique traders) or holders.
- **Dust airdrops:** sending tiny amounts of the token to thousands of wallets to inflate holder counts.
- **Trending manipulation:** fake activity to climb DexScreener/terminal "trending" lists. Paid boosts (→ 11.10) are a separate, disclosed thing.

**What it's used for**
It makes a token look alive and popular, gets it onto trending lists, and tricks volume-based filters, all to pull in real buyers.

**How to spot & avoid it**
1. **Volume vs liquidity sanity check.** 24h volume many times larger than liquidity (e.g. 50–100×) with flat price is suspicious. Real interest usually moves price.
2. **Trade-size patterns.** Repeated identical or round amounts, regular intervals, buys and sells of matching size within seconds.
3. **Makers vs holders.** Thousands of "makers" but few holders with meaningful balances means fake breadth.
4. **Holder quality.** Click through holders: are they fresh wallets with a single action? Dust balances?
5. **Net flow.** Buy and sell volume nearly identical with no change in price points to churn.
6. More detail → 6.10.

**Why it's good**
Nothing, for traders. Knowing about it just stops you treating raw volume as validation.

**Why it's bad / risks**
- You overestimate liquidity and demand, and find out how thin the market is when you try to sell.
- Wash trading is illegal in many jurisdictions (→ 10.13, 12.8).

**Expert notes**
- Volume bots are sold openly as services on some platforms. Their presence alone doesn't prove a scam, but it does prove the team is willing to manipulate perception.
- On Solana, fees are cheap enough that churning thousands of trades costs little, so faked activity is common. Weight *unique, net buyers with meaningful size* far above raw transaction counts.
- DexScreener and others have added some filters or flags for suspicious activity over time ⏳. Don't rely on them.

**Related**
→ 6.10 Volume authenticity · → 10.13 Volume bots · → 11.10 DexScreener boosts · → 12.8 Market manipulation law

---

## 9.9 — Fake socials, bots & paid shills

**Level:** 🔵 Beginner

**What it is**
The social layer around a token can be manufactured: bought followers, bot replies ("LFG 🚀 100x gem"), engagement farms, and Telegram groups padded with fake members. **Paid shills** are accounts, often KOLs, paid in cash or tokens to promote a coin without saying so.

**What it's used for**
It creates *social proof*, the impression that "everyone is talking about this", which pushes real buyers toward FOMO.

**How to spot & avoid it**
1. **Check follower quality.** Account age, follower-to-engagement ratio, whether replies are generic and repetitive. A 50k-follower account whose posts get 12 likes is suspect.
2. **Check X account history.** Renamed or recycled accounts (handle changes) are common. Look for previous usernames using third-party tools ⏳.
3. **Telegram reality check.** Member count against active chatters. Are messages varied, or copy-paste hype? Are critical questions deleted?
4. **Look for disclosure.** Honest promoters label paid posts (#ad, "paid partnership"). Undisclosed shilling is a red flag and may break advertising or securities rules (→ 12.11).
5. **Cross-reference on-chain.** Did the shiller's known wallet buy before posting and sell after? (→ 6.14)

**Why it's good**
Fake social signals are often easy to spot once you know what you're looking for, and spotting them is a quick way to rule a token out.

**Why it's bad / risks**
- Social proof is persuasive, even to experienced traders.
- Real KOLs with real followings still take paid deals, so credibility alone isn't protection.
- AI-generated replies and accounts (an increasingly common pattern) are harder to tell apart from real users.

**Expert notes**
- Watch for **"KOL rounds"**: allocations given to influencers before launch. Those KOLs are structurally motivated to sell into their own audience.
- Look at *who* engages, not *how many*. A handful of respected, independent accounts discussing a coin organically means more than thousands of bot replies.
- Community-created art, memes and organic jokes are hard to fake at scale, and are a better health signal than follower counts (→ 6.12, 6.13).

**Related**
→ 6.12 Social analysis · → 7.8 KOLs · → 11.6 Raids & engagement farming · → 11.13 Ethics & disclosure · → 12.11 Legal risk for promoters

---

## 9.10 — Celebrity & impersonation scams

**Level:** 🔵 Beginner

**What it is**
Two related threats:
1. **Impersonation:** fake or hacked accounts of celebrities, politicians, brands or crypto projects announce a token. Hacked verified X accounts posting a contract address ("CA") are a recurring pattern. The token is usually launched minutes earlier by the attacker and dumped quickly.
2. **Real celebrity tokens with insider-heavy distribution:** a genuine public figure launches or promotes a token, but most supply sits with insiders or the token collapses after launch. Several 2024–2025 celebrity and political tokens drew criticism, lawsuits or investigations (→ 7.11, 13.10, 13.11, 13.14).

**What it's used for**
Borrowed trust. A famous name skips the buyer's normal skepticism.

**How to spot & avoid it**
1. **Verify through several independent channels.** Is the announcement on the person's official website, other verified accounts, or reported by credible media? One post isn't verification.
2. **Watch for signs of a hack.** Unusual writing style, a post that sits oddly with their history, replies turned off, quick deletion.
3. **Check the token's age.** If the contract was created minutes before the "announcement", be extremely cautious.
4. **Check distribution anyway.** Even a genuine celebrity token can have 80% of supply in a few wallets.
5. **Beware copycats.** Dozens of same-name tokens appear within minutes. Only trust a CA from an official, verified source, and even then do your own checks.

**Why it's good**
Genuine celebrity attention *can* drive huge liquidity, which is why the meta exists. The real problem is information asymmetry: insiders know more than you.

**Why it's bad / risks**
- Hacked-account tokens are almost always rugs.
- Genuine celebrity tokens have often seen steep declines after launch, with retail buyers holding the losses.
- Legal follow-up (lawsuits, investigations) rarely returns money to retail buyers quickly, if ever.

**Expert notes**
- Attackers sometimes use **lookalike handles** (letter swaps, extra underscores) and buy verification badges. Check the exact handle and account creation date.
- Fake "deleted tweet" screenshots and fake news articles are used to seed rumours.
- The safest stance is to treat a celebrity token as a high-variance gamble on attention, sized as if it could go to zero within hours.

**Related**
→ 7.11 Celebrity & political tokens · → 13.10 TRUMP & MELANIA · → 13.11 LIBRA · → 13.14 HAWK TUAH · → 2.11 Phishing

---

## 9.11 — Telegram & Discord scams

**Level:** 🔵 Beginner

**What it is**
Telegram and Discord are where most meme coin communities live, so scammers work there too. Common patterns:
- **Fake verification bots:** a group asks you to "verify you're human" through a bot or website. Instead of a captcha, it asks you to connect your wallet, enter your seed phrase, log into Telegram on a fake web page (session hijack), or paste a command into your computer's terminal/Run dialog, which installs malware. Fake "Safeguard"-style verification flows of this kind were reported widely in 2024–2025 ⏳.
- **Admin impersonation:** someone with the same display name and photo as a mod DMs you with "support" or a "whitelist spot".
- **Fake trading bots:** clones of popular Telegram trading bots that steal the private keys you import or the funds you deposit.
- **Compromised servers/groups:** a real project's Discord gets hacked and a fake "mint"/"airdrop" link is posted from an official channel.
- **Fake "alpha" groups:** paid groups selling calls that are actually pump & dump organisation (→ 9.5).

**What it's used for**
Stealing seed phrases, private keys, sessions and funds, or herding buyers into scams.

**How to spot & avoid it**
1. **Admins don't DM first.** Treat every unsolicited DM as a scam.
2. **Never paste anything into your terminal, PowerShell, or Run dialog** because a website or bot told you to.
3. **Never enter a seed phrase or private key** into a bot, form or website to "verify", "sync", "validate" or "claim".
4. **Use only official trading bots,** found from the project's official site, and check the exact @handle. Use a dedicated low-balance wallet with them (→ 5.7).
5. **Pause on links in official channels** during sudden "surprise airdrop/mint" announcements. Cross-check on X and the website.
6. Turn off DMs from non-contacts in Discord; restrict who can add you to Telegram groups.

**Why it's good**
These scams depend on you taking an action. Strict personal rules ("I never paste commands, never type my seed, never trust DMs") defeat almost all of them.

**Why it's bad / risks**
Malware can quietly steal browser-wallet data, saved passwords and session cookies, emptying several wallets and accounts at once. Recovery is rare.

**Expert notes**
- Telegram usernames can be very similar (`@ProjectSupport` vs `@ProjectSuport`). Check the numeric user ID if you can.
- Large groups often have scammers watching for anyone who posts "help, my tx failed", then instantly DMing them. Ask for help publicly and never in DMs.
- If you ran a suspicious command, treat the whole device as compromised (→ 2.16).

**Related**
→ 2.10 Wallet drainers · → 2.11 Phishing · → 2.15 Device hygiene · → 2.16 What to do if hacked · → 5.7 Telegram bots · → 11.4 Telegram · → 11.5 Discord

---

## 9.12 — Fake support & recovery scams

**Level:** 🔵 Beginner

**What it is**
- **Fake support:** someone posing as Phantom, MetaMask, Ledger, an exchange, or a project's team "helps" you with a problem and steers you toward giving up your seed phrase, installing remote-access software, or signing a malicious transaction.
- **Recovery scams:** after you've lost money, "recovery experts", "blockchain investigators", "ethical hackers" or fake law firms/government agencies promise to get your funds back for an upfront fee. They target scam victims specifically, sometimes using lists of known victims.

**What it's used for**
Exploiting stress and desperation. Victims of one scam become targets for the next.

**How to spot & avoid it**
1. **Real support never asks for your seed phrase. Ever.** No wallet, exchange or project needs it.
2. **Wallets like Phantom and MetaMask don't DM you on X, Telegram or Discord.** Reach support only through links inside the official app or website.
3. **Ignore replies to your public complaints.** Posting "my wallet got drained" brings a swarm of fake support and recovery accounts.
4. **No legitimate party can "reverse" a blockchain transaction** for a fee. Funds can sometimes be frozen if they reach a centralised exchange or a freezable stablecoin, but that goes through law enforcement and the platform, not a stranger in your DMs.
5. **Upfront fees, "gas to unlock", "tax before withdrawal"** are always scams.
6. Report theft to your local police/cybercrime unit (e.g. Action Fraud in the UK, IC3 in the US ⏳) and to any exchange the funds reached.

**Why it's good**
These scams are fully avoidable with one rule: never share secrets, never pay upfront for recovery.

**Why it's bad / risks**
Victims lose money twice. Some recovery scams also collect identity documents, which leads to identity theft.

**Expert notes**
- Legitimate blockchain forensics firms exist, but they generally work with law enforcement, exchanges, or large institutional cases. They don't cold-message retail victims promising guaranteed recovery.
- "Wallet validation" or "rectification" sites (fake dApps asking for your seed to "fix sync errors") are a long-running variant.
- Write down your own incident-response plan in advance (→ 16.8) so you aren't improvising under stress.

**Related**
→ 2.2 Seed phrases · → 2.16 What to do if hacked · → 9.11 Telegram & Discord scams · → 16.8 "I've been scammed" checklist

---

## 9.13 — Malicious contracts & hidden functions

**Level:** 🟡 Intermediate

**What it is**
Code inside a token's smart contract that gives insiders powers over holders, often hidden behind innocent names or obscured logic. Typical examples:
- **Hidden mint:** a function named like `rewardHolders` or `_update` that actually creates tokens for the owner.
- **Adjustable taxes:** `setFees` with no maximum, so it can be raised to 100% (honeypot, → 9.4).
- **Blacklist/whitelist:** the owner can block specific addresses (or everyone except themselves) from selling.
- **Max transaction/wallet limits** that can be set to zero.
- **Pausable transfers:** the owner can stop all trading.
- **Proxy/upgradeable contracts:** the logic can be swapped later.
- **Fake renouncement:** ownership is "renounced", but another privileged role remains, or ownership can be reclaimed.
- **External call tricks:** transfers call an external contract the owner controls, which can revert sells.
- **Solana-specific:** active mint or freeze authority, mutable metadata (name/image can change), and Token-2022 extensions like *permanent delegate* (an address that can move or burn anyone's tokens), *transfer hook* (custom code that runs on every transfer), *transfer fee* (built-in tax) and *non-transferable* or *pausable* settings ⏳.

**What it's used for**
Building rugs and honeypots into the token itself (→ 9.2, 9.4).

**How to spot & avoid it**
1. **Run automated scanners** (GoPlus, Token Sniffer, Honeypot.is, RugCheck, De.Fi scanner ⏳) and read *every* warning, not just the score.
2. **Is the source code verified?** An unverified contract on Etherscan/Basescan/BscScan is an immediate red flag.
3. **Read the owner/privileged functions.** On an explorer, the "Write Contract" tab lists callable functions. Look for fees, blacklist, mint, pause, limits, upgrade.
4. **Check the token's program on Solana.** Is it the standard SPL Token program or Token-2022? If Token-2022, which extensions are enabled? RugCheck and explorers show this.
5. **Compare against known templates.** Code that's been modified from a standard OpenZeppelin ERC-20 in odd places deserves suspicion.
6. Basic code-review skills → 10.8.

**Why it's good**
Contract risk is the most *objectively checkable* risk in meme coins. The code is public (if verified) and the authorities are on-chain.

**Why it's bad / risks**
- Scanners miss novel tricks, and obfuscated code can fool non-experts.
- A "clean" contract doesn't make the token safe; market-level scams still apply.

**Expert notes**
- Standardised launchpad contracts (pump.fun-style on Solana, factory-deployed tokens on some EVM launchpads) remove most custom-contract risk, which is part of why they dominate. Check that the token really came from the official factory/program and isn't a lookalike.
- On EVM, watch for `tx.origin`, assembly blocks, and modifiers that look harmless but gate `_transfer`.
- Ownership "renounced" to an address the deployer controls (not `0x000…000` or `0x…dEaD`) isn't renounced.

**Related**
→ 4.1 Token standards · → 4.11 Mint/freeze authority · → 4.12 Taxes & contract features · → 6.5 Safety checkers · → 10.8 Smart contract red flags

---

## 9.14 — Platform & counterparty risk

**Level:** 🟡 Intermediate

**What it is**
The risk that something *other than the token* fails: the exchange, launchpad, trading bot, bridge, wallet software, RPC provider, or even the blockchain itself. **Counterparty risk** specifically means relying on another party to keep your funds safe or honour its obligations.

Examples of the types of failure:
- **Centralised exchange (CEX) collapse or freeze:** FTX's 2022 collapse locked customer funds for years.
- **Platform exploits:** launchpads, DEXs and bots have been exploited. pump.fun suffered an exploit in May 2024 linked to a former employee, and Telegram trading bots have had incidents where users' funds were stolen ⏳ (exact figures vary by source).
- **Custodial trading bots/terminals:** many hold or generate your private keys, so a breach of their systems can mean loss of your funds.
- **Bridge hacks:** cross-chain bridges have been among the largest exploit targets in crypto history (→ 3.10).
- **Front-end hijacks:** a legitimate site's DNS or front-end is compromised and serves a drainer.
- **Chain-level issues:** outages, congestion, or extreme fees during hype periods.
- **Regulatory/legal action:** accounts frozen, services withdrawn from your country, stablecoin issuers freezing addresses.

**What it's used for**
Thinking through counterparty risk tells you where to keep funds and how much to trust each tool.

**How to spot & avoid it**
1. **Minimise time on platforms.** Keep long-term holdings in self-custody (ideally hardware-secured, → 2.7). Move only trading capital to bots and exchanges.
2. **Separate wallets** for each bot/terminal, funded with only what you need (→ 2.8).
3. **Check platform track record:** audits, incident history, how incidents were handled and whether users were reimbursed.
4. **Withdraw profits regularly** from CEXs and bots.
5. **Bookmark official URLs**; don't reach DeFi apps through search ads.
6. **Keep a backup route.** If one RPC, bot or front-end is down, know how to transact another way, e.g. through a different wallet or the DEX's own site.

**Why it's good**
Unlike token risk, platform risk can be greatly reduced through structure: where funds sit and for how long.

**Why it's bad / risks**
- Convenience tools (one-click bots, custodial terminals) trade security for speed.
- During market euphoria people leave large balances on platforms, which is exactly when the incentive to attack them is highest.

**Expert notes**
- "Non-custodial" claims vary. Some terminals generate a wallet whose key you can export, but which their backend also signs with. Understand the actual key model before depositing.
- Diversify across platforms, but don't spread so thin that you can't keep track of where your funds are.
- Proof-of-reserves reports from exchanges are useful, but partial and not a full audit of liabilities.

**Related**
→ 2.1 Custodial vs self-custodial · → 2.8 Wallet architecture · → 3.10 Bridging · → 5.6 Trading terminals · → 5.7 Telegram bots · → 10.12 RPC infrastructure

---

## 9.15 — The master red-flag checklist

**Level:** 🔵 Beginner

**What it is**
A consolidated list of warning signs from this section. One red flag isn't always fatal. **Several together usually are.**

**What it's used for**
A fast pre-buy screen, and a periodic check on coins you already hold.

**How to spot & avoid it** (run in order; stop at any 🚩🚩 you can't explain)

**Contract & token**
- 🚩🚩 Mint authority active / owner can mint
- 🚩🚩 Freeze authority active (Solana) or blacklist/pause functions (EVM)
- 🚩🚩 Can't simulate a sell / sell tax > ~10% or modifiable without a cap
- 🚩🚩 Unverified contract source (EVM)
- 🚩 Upgradeable proxy contract; fake or incomplete renouncement
- 🚩 Token-2022 with permanent delegate / transfer hook / transfer fee (Solana)
- 🚩 Mutable metadata

**Liquidity**
- 🚩🚩 LP held by a regular wallet (not burned/locked)
- 🚩 LP lock expiring soon, or only partially locked
- 🚩 Liquidity tiny relative to market cap

**Holders & insiders**
- 🚩🚩 Linked wallets (bundles/clusters) control a large share of supply
- 🚩 Top 10 holders (excluding LP/exchanges/burn) above ~30% (rule of thumb, not a law)
- 🚩 Many same-slot launch buys from fresh wallets
- 🚩 Deployer wallet with a history of dead or rugged tokens
- 🚩 Dev or insiders steadily selling

**Market activity**
- 🚩 Volume far exceeds liquidity with flat price
- 🚩 Repetitive trade sizes/timing; thousands of makers but few real holders
- 🚩 Chart with almost no sells (honeypot signal)

**Social**
- 🚩 Coordinated, simultaneous shilling; undisclosed paid promotion
- 🚩 Bot-like replies; inflated follower counts; deleted critical questions
- 🚩 Hacked/impersonated celebrity account posting a CA
- 🚩 Pressure tactics: "last chance", countdowns, guaranteed returns

**Personal safety**
- 🚩🚩 Anyone asking for your seed phrase or private key
- 🚩🚩 Anyone asking you to paste a command into your computer
- 🚩 Unsolicited DMs, "support", "recovery" offers

**Why it's good**
It turns scattered knowledge into a repeatable routine, and routine beats emotion (→ 14.10).

**Why it's bad / risks**
- A checklist is only as good as the honesty with which you run it. FOMO makes people skip steps.
- Passing every check still leaves market risk: the coin can simply die.

**Expert notes**
- Keep a personal log of tokens that passed your checks and still failed, and work out *why*. That's how the checklist improves.
- Speed matters in meme coins, but almost every catastrophic loss story includes "I skipped the checks because it was moving fast."
- A condensed version lives in → 16.2 (60-second rug check) and → 16.1 (pre-buy checklist).

**Related**
→ 6.15 Full research checklist · → 16.1 Pre-buy checklist · → 16.2 60-second rug check · → 16.8 Emergency checklist

---

## Section summary — key takeaways

- Losses come from four buckets: **theft, rigged tokens, rigged markets, and "fair" losses**. Each needs a different defence.
- **Hard rugs** (LP pull, mint, freeze) are the most detectable. Always check LP status and mint/freeze authority.
- **Soft and slow rugs** look like normal selling. Identify and track dev and insider wallets.
- **Honeypots** block selling. Simulate sells and watch for owner-modifiable taxes, blacklists and freeze authority.
- On launchpads the risk moves from contract tricks to **market tricks**: bundles, snipers, insider supply and fake volume.
- **Volume, holders and social buzz can all be faked.** Weight unique net buyers, organic community and independent voices.
- **Celebrity/impersonation tokens** need multi-channel verification, and even genuine ones can be insider-heavy.
- **Never share a seed phrase, never paste commands, never trust DMs, never pay for "recovery".**
- **Platform risk** is reduced by structure: self-custody for holdings, small dedicated wallets for bots and terminals.
- Several red flags together = walk away. Not financial advice.
