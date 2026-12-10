# 19 — Technical Anatomy of a Meme Coin · Part 1: Core Anatomy

> What a meme coin *actually is* underneath the chart: a few records on a shared database, some keys, some
> balances, a pool, and a lot of software reading those records and turning them into "price" and "market cap".
> Part 1 starts from absolute zero (🟢) with analogies and builds to intermediate (🟡) depth, always putting
> **EVM** (Ethereum, Base, BNB Chain) and **Solana** side by side. Part 2 (19.13–19.26) goes into deep internals.
> Code is short, read-only and illustrative; library/API details change, so they are marked ⏳. **Not financial advice.**

**Contents**
- 19.1 A meme coin is just a token: what actually exists on-chain
- 19.2 Addresses, accounts & keys
- 19.3 The token itself: mint/contract fields (supply, decimals, authorities)
- 19.4 Decimals, raw amounts & supply maths
- 19.5 Token metadata: name, symbol, image & URIs
- 19.6 How balances are stored (ERC-20 mapping vs Solana token accounts/ATAs)
- 19.7 Transfers, approvals, allowances & delegates
- 19.8 Transactions, signatures, fees, blocks/slots & finality
- 19.9 Where price comes from (there is no "price" field)
- 19.10 Liquidity pools technically: reserves, LP tokens & pool accounts
- 19.11 How market cap, FDV & circulating supply are calculated
- 19.12 Where the numbers you see come from: RPCs, indexers & data sites
- Part summary · Quick-reference card

**The one analogy to carry through this whole part:** a blockchain is a giant public spreadsheet that thousands of
computers keep identical copies of. A meme coin is *not* a file or object that sits in your wallet — it is a
**set of rows in that spreadsheet** (who owns how many units, what the token is called, who is allowed to change
what). Your wallet holds only the **key** that lets you edit your own rows. Everything else — price, charts,
market cap, holder counts — is calculated by software that reads the spreadsheet.

---

## 19.1 — A meme coin is just a token: what actually exists on-chain

**Level:** 🟢 Zero → 🔵 Beginner

**What it is**
- A meme coin is a **token**: an entry in a token program or token contract that tracks "address X owns N units". It has no special technology that makes it a "meme" — the meme is entirely cultural (→ 1.4).
- Analogy: think of a token as a **named column in a public ledger book**. Creating a token = adding a new column header ("$FROG"); owning tokens = having a number in your row under that column; trading = rewriting the numbers.
- Nothing is "sent" in a physical sense. A transfer is just one balance going down and another going up by the same amount, recorded permanently.
- On **EVM chains** (Ethereum, Base, BNB Chain) a token is a **smart contract** — a small program deployed at its own address, containing both the *code* (rules) and the *storage* (the balances table).
- On **Solana** a token is a **mint account** — a small data record owned by a shared, pre-written **Token Program**. The creator writes no code; they just ask the Token Program to create a new mint with chosen settings (→ 4.1).
- So the key structural difference: on EVM every token can have **its own custom rules**; on classic Solana SPL tokens every token follows **the same rules**, and only the settings differ (Token-2022 adds optional extensions, → 19.14).
- Around the core token record sit several other on-chain pieces: **metadata** (name, symbol, image link), **balances** (holder records), **one or more liquidity pools**, and often **launchpad state** (a bonding-curve account) from before graduation.
- Plus there is a **deployer/creator wallet** — the account that paid to create the token. It is not part of the token, but its history is a big part of research (→ 6.8).
- Everything *off*-chain — website, X account, Telegram, logo file on a server, lore — is not part of the token at all, and can vanish or change without any on-chain trace.

**What it's used for**
- Knowing the parts tells you **where each risk lives**: supply risk in the mint/contract, sell-block risk in transfer logic or freeze authority, rug risk in the pool, identity risk in metadata.
- It lets you verify claims ("supply is fixed", "LP is burned", "dev holds nothing") by checking the specific on-chain record that would prove or disprove them.
- It explains why the **contract address (CA) / mint address** is the token's true identity — names and tickers are just labels anyone can copy.
- It is the foundation for every later topic in this section and for the forensics in Sections 10 and 17.

**How to use it**
1. Get the token's address (EVM contract address starting `0x…`, or Solana mint address in base58) from a trusted source — never from a reply under a tweet (→ 17.4).
2. Open it on a block explorer (Etherscan/Basescan/BscScan or Solscan/Solana Explorer) and identify: is this a contract (EVM) or a mint account owned by `Token Program` / `Token-2022` (Solana)?
3. Find the core fields: total supply, decimals, and the authorities/owner (→ 19.3).
4. Find the metadata: name, symbol, image URI and who can change it (→ 19.5).
5. Find the holders list and identify which top "holders" are actually pools, bonding curves, burn addresses or exchanges (→ 19.6, 6.6).
6. Find the pool(s): DexScreener or the explorer's "DEX trades" tab shows the pair/pool address; open it and look at its reserves (→ 19.10).
7. Only then look at price and market cap, knowing they are *derived* numbers (→ 19.9, 19.11).

**Why it's good**
- Everything that matters about ownership is **public and verifiable** — anyone can read every balance and every rule (if source is verified on EVM).
- Creating a token is permissionless and cheap, which is why meme coins can be launched and traded within minutes.
- Standards (ERC-20, SPL) mean any wallet or DEX automatically understands a new token without integration work.
- On Solana, the shared Token Program means classic SPL tokens **cannot** hide custom sell-blocking code inside the token itself — a large structural safety advantage.

**Why it's bad / risks / limitations**
- Because creation is permissionless, **anyone can create a token with the same name, ticker and image** as a popular coin; only the address distinguishes them.
- On EVM, the token *is* code, and code can contain anything: hidden mint functions, blacklists, sell taxes, honeypot logic (→ 9.13, 10.8).
- The "token" being safe tells you nothing about the **pool** being safe — a perfectly normal token can still be rugged by pulling liquidity.
- Off-chain parts (website, socials, image host) are where most deception happens, and the chain gives no guarantee about any of them.
- Explorers and screeners show *interpretations* of the raw data; labels and logos can be wrong or spoofed (→ 19.12).

**Expert notes**
- A useful mental model is a **dependency graph**: token record → balances → pool(s) → price feeds → screener. A failure or manipulation at any node changes what you see downstream.
- On Solana, a typical launchpad meme touches at least: the mint account, a Metaplex metadata account (or Token-2022 metadata extension), the bonding-curve account and its token account, then a pool account plus two vault token accounts and an LP mint after graduation (→ 19.17, ⏳ exact layout varies per launchpad).
- On EVM a typical meme involves: the token contract, a pair/pool contract (or a V4 pool inside a singleton PoolManager), an LP token or position NFT, and often a router the users approve (→ 19.18).
- A coin can have **many pools** on many DEXs; screeners pick a "main pair", usually the one with the most liquidity, which is not necessarily where the real flow is.
- "Bridged" or "wrapped" versions on other chains are **separate tokens** with separate addresses, controlled by a bridge — not the same coin (→ 19.24).
- The chain records *state changes*, not intentions: an insider using 30 wallets looks identical to 30 strangers until you trace funding (→ 10.7, 17.10).

**Worked example (hypothetical)**
- A new Solana coin "$FROG" launched on a launchpad. On-chain you would find: a mint with supply 1,000,000,000 and 6 decimals, mint authority and freeze authority set to none; a metadata account with name "Frog", symbol "FROG" and a URI pointing at a JSON file on IPFS.
- Before graduation, roughly 80% of supply sits in the launchpad's bonding-curve token account (⏳ exact split per launchpad) — that is why it appears as the "top holder".
- After graduation, a pool account appears holding SOL (as wSOL) and FROG in two vault token accounts; DexScreener reads those vaults to compute a price.
- The X account, Telegram and website are completely separate and leave no on-chain trace at all.

**Related:** → [1.3 Coins vs tokens](01-foundations.md) · → [1.4 What a meme coin is](01-foundations.md) · → [4.1 Token standards](04-creation-launch.md) · → 19.3 Token fields · → 19.10 Pools · → 17.4 Verify the CA

---

## 19.2 — Addresses, accounts & keys

**Level:** 🟢 Zero → 🟡 Intermediate

**What it is**
- A **private key** is a secret random number. A **public key** is mathematically derived from it (one-way: you cannot go back). An **address** is the public identifier other people use to find you — derived from or equal to the public key.
- Analogy: the address is your **letterbox number** (public, anyone can drop things in); the private key is the **only key that opens it**. A seed phrase is a master key that can regenerate many letterbox keys.
- **EVM** uses the secp256k1 elliptic curve. The address is the **last 20 bytes of the Keccak-256 hash** of the public key, written as `0x` + 40 hex characters.
- EVM addresses often appear in mixed case (`0xAbC…`): that is the **EIP-55 checksum**, letting software detect typos. Lower-case and checksum versions are the same address.
- **Solana** uses the **Ed25519** curve. The address *is* the 32-byte public key, written in **base58** (32–44 characters, no `0`, `O`, `I` or `l` to avoid confusion).
- **EVM account types:** an **EOA** (externally owned account) controlled by a private key, and a **contract account** controlled by its code. Every account has a nonce, a native balance (ETH/BNB), and contracts also have code and storage.
- **Solana account model:** *everything* is an account — wallets, token mints, token balances, pools, programs. Each account has: lamports (SOL balance), data (bytes), an **owner** (the program allowed to modify it), and an executable flag.
- Solana **programs** (smart contracts) are stateless executable accounts; the *state* lives in separate data accounts the program owns. On EVM, code and state live together inside one contract.
- Solana **PDAs (Program Derived Addresses)** are addresses derived from seeds plus a program ID that deliberately fall *off* the Ed25519 curve — so **no private key exists** for them; only the program can "sign" for them. Bonding curves, pool authorities and token vaults are usually PDAs.
- Seed phrases (BIP-39, usually 12 or 24 words) derive keys along **derivation paths**: MetaMask's default EVM path is `m/44'/60'/0'/0/0`; Phantom's default Solana path is `m/44'/501'/0'/0'` (⏳ wallets can differ — this is why importing the same seed into a different wallet sometimes shows "empty" accounts).

**What it's used for**
- Identifying every actor in a meme coin: deployer, dev wallets, snipers, pools, bonding curves, burn addresses, exchanges.
- Knowing whether an address is a **person (key-controlled)** or a **program/contract (code-controlled)** — critical when interpreting top-holder lists.
- Verifying contract addresses and avoiding look-alikes (address poisoning, → 2.12).
- Understanding why the same EVM address works on every EVM chain, but a contract at that address on another chain may be totally different.

**How to use it**
1. When you see an address, first classify it: EVM (`0x` + 40 hex) or Solana (base58, 32–44 chars).
2. On an EVM explorer, check whether it has a "Contract" tab — if yes it's a contract, if no it's an EOA (⏳ EIP-7702 since the Pectra upgrade in 2025 lets EOAs attach delegated code, blurring this line; explorers mark such accounts).
3. On Solscan, check the account's **owner program**: `System Program` = normal wallet; `Token Program`/`Token-2022` = a mint or token account; a DEX/launchpad program = pool or curve state.
4. Always compare the **full** address (or at least the first and last 6+ characters plus the middle) — never just the first and last 4.
5. Treat any address that "looks like" a known contract but came from your transaction history with suspicion (poisoning).
6. Bookmark official CAs from the project's verified sources and cross-check on two independent sites.

**Why it's good**
- Addresses are pseudonymous but **permanently traceable**, which is what makes on-chain forensics (deployer history, clusters, bundles) possible at all.
- PDAs on Solana make "nobody holds the key" provable: a vault at a PDA can only be moved by its program's rules.
- Checksums (EVM) and base58's character set (Solana) reduce copy/typing errors.
- One seed can manage many wallets, making vault/trading/burner separation practical (→ 2.8).

**Why it's bad / risks / limitations**
- Anyone can generate unlimited addresses for free, so **one person can look like hundreds of holders**.
- **Vanity addresses** can be ground to match the first/last characters of a real address, defeating lazy checks (→ 2.12).
- Same EVM address on multiple chains confuses people: tokens sent on the wrong chain to a contract address may be unrecoverable; tokens sent to *your own* address on another chain are usually still yours (same key) but need that network added.
- Losing the private key/seed means permanent loss; leaking it means permanent theft — there is no recovery service (→ 2.2, 2.16).
- On Solana, sending tokens to a PDA or program address that has no way to move them out can lock them forever.

**Expert notes**
- Contract addresses on EVM are deterministic: `CREATE` derives from deployer address + nonce; `CREATE2` from deployer + salt + init-code hash. That lets deployers **pre-compute** or **vanity-grind** token addresses, and lets factories predict pool addresses before they exist.
- pump.fun mint addresses typically **end in "pump"** and LetsBonk mints often end in "bonk" — they are vanity-ground (⏳ launchpad conventions change). A fake copy may mimic the suffix, so the suffix is not proof of origin.
- On Solana, the **Associated Token Account** for a wallet+mint is a PDA computed from `[wallet, token_program_id, mint]` under the Associated Token Account program — anyone can compute where your balance "should" live (→ 19.6).
- Well-known Solana program IDs worth recognising: System Program `11111111111111111111111111111111`; SPL Token `TokenkegQfeZyiNwAJbNbGKPFXCWuBvf9Ss623VQ5DA`; Token-2022 `TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb`; Associated Token Account `ATokenGPvbdGVxr1b2hvZbsiqW5xWH25efTNsLJA8knL`; Metaplex Token Metadata `metaqbxxUerdq28cj1RbAWkYQm3ybzjb6a8bt518x1s`.
- Well-known EVM "sink" addresses: the zero address `0x0000000000000000000000000000000000000000` (used as the `from` in mints and `to` in standard burns) and the conventional dead address `0x000000000000000000000000000000000000dEaD` (no known key; used for "burns" by transfer, → 19.16).
- A Solana wallet address can hold SOL directly, but its **tokens** are held in separate token accounts that list the wallet as `owner` — so "this wallet holds X" is really "token accounts owned by this wallet hold X".

**Worked example**
- You see two addresses in a transaction: `0x7a25…488D` and a Solana address we will call `ABCd…wxyz` (hypothetical). The first is EVM; on Etherscan it shows a "Contract" tab and the label "Uniswap V2: Router 2" — not a person.
- The Solana address, opened on Solscan, shows owner program = System Program and SOL balance — a normal wallet. Its tokens appear under a "Portfolio/Tokens" tab, each in its own token account.
- A third address in the token's holder list, owned by a launchpad program and with no private key (a PDA), is the bonding curve — it should be **excluded** when you assess concentration.

**Related:** → [2.2 Seed phrases & private keys](02-wallets-security.md) · → [2.12 Address poisoning](02-wallets-security.md) · → [3.13 RPCs & explorers](03-blockchains-ecosystems.md) · → 19.6 Balances · → 19.15 Authorities technically

---

## 19.3 — The token itself: mint/contract fields (supply, decimals, authorities)

**Level:** 🔵 Beginner → 🟡 Intermediate

**What it is**
- Every token has a small set of **core facts**: how many units exist (supply), how finely a unit can be split (decimals), and **who has power** to change anything (authorities/owner).
- Analogy: the mint/contract is the token's **birth certificate plus rule-book**. The birth certificate (supply, decimals) is the same format for everyone; the rule-book (who can print more, who can freeze) is where the danger hides.
- **Solana SPL mint account** — exactly **82 bytes**, with five fields:
  - `mint_authority` (optional public key) — who can create new tokens; `None` = supply can never increase.
  - `supply` (u64) — total raw units in existence right now.
  - `decimals` (u8) — how many decimal places the UI shows (→ 19.4).
  - `is_initialized` (bool) — set once at creation.
  - `freeze_authority` (optional public key) — who can freeze any holder's token account; `None` = nobody can.
- **Token-2022** mints use the same first 82 bytes, then append **extensions** (transfer fee, transfer hook, permanent delegate, metadata pointer, default account state, etc.), each potentially with its *own* authority (→ 19.14, 17.19).
- **EVM ERC-20** has **no fixed data layout**. The standard only requires functions: `totalSupply()`, `balanceOf()`, `transfer()`, `approve()`, `allowance()`, `transferFrom()`, plus optional `name()`, `symbol()`, `decimals()` (→ 19.13).
- On EVM, "authorities" are whatever the code says: commonly an `owner()` from OpenZeppelin `Ownable`, roles via `AccessControl`, or custom variables like `taxWallet`, `marketingWallet`, `isExcludedFromFees`, `maxWallet`, `tradingOpen`.
- So on Solana you check **five standard fields plus any extensions**; on EVM you must read the **actual code** to know which powers exist.

**What it's used for**
- Confirming **fixed supply** (mint authority none on Solana; no reachable mint function on EVM).
- Confirming **nobody can freeze your tokens** (freeze authority none on Solana; no blacklist/pause logic on EVM).
- Getting `decimals` right for any maths (→ 19.4, 19.9).
- Spotting tokens using unusual programs or extensions that change transfer behaviour.

**How to use it**
1. **Solana / Solscan:** open the mint address → token overview shows Supply, Decimals, Mint Authority, Freeze Authority and the owner program (Token vs Token-2022). If Token-2022, open the extensions list.
2. **Solana / raw:** call `getAccountInfo` with `jsonParsed` encoding; the RPC returns `mintAuthority`, `supply`, `decimals`, `isInitialized`, `freezeAuthority` (example below).
3. **EVM / Etherscan:** open the token contract → "Contract" tab → check it is **verified**, then "Read Contract" for `totalSupply`, `decimals`, `owner`, and any fee/limit variables.
4. **EVM / code search:** in the verified source, search for `_mint`, `mint(`, `onlyOwner`, `blacklist`, `setFee`, `setTax`, `pause`, `upgradeTo`, `delegatecall` (→ 10.8, 17.18).
5. Cross-check with an automated checker (RugCheck, GoPlus, Token Sniffer, Honeypot.is — → 6.5), but treat checker output as a summary of these same fields, not as independent truth.
6. Record what you found in your journal: "mint none / freeze none / Token program classic / decimals 6 / supply 1B".

```python
# Read and decode a Solana mint account yourself (read-only). Requires: pip install requests base58  (⏳ versions)
import base64, struct, requests, base58
RPC  = "https://api.mainnet-beta.solana.com"   # public endpoint is rate-limited ⏳
MINT = "PASTE_MINT_ADDRESS"
r = requests.post(RPC, json={"jsonrpc": "2.0", "id": 1, "method": "getAccountInfo",
                             "params": [MINT, {"encoding": "base64"}]}, timeout=15).json()
acct = r["result"]["value"]
data = base64.b64decode(acct["data"][0])
def opt_key(off):  # COption<Pubkey>: 4-byte little-endian tag (0 = None, 1 = Some) + 32-byte key
    tag = struct.unpack_from("<I", data, off)[0]
    return base58.b58encode(data[off + 4: off + 36]).decode() if tag == 1 else None
print("owner program   :", acct["owner"])                  # Tokenkeg… (SPL) or Tokenz… (Token-2022)
print("mint_authority  :", opt_key(0))                     # bytes 0–35
print("supply (raw)    :", struct.unpack_from("<Q", data, 36)[0])  # bytes 36–43, u64
print("decimals        :", data[44])                       # byte 44
print("is_initialized  :", data[45] == 1)                  # byte 45
print("freeze_authority:", opt_key(46))                    # bytes 46–81
print("account length  :", len(data), "(82 = plain mint; longer = Token-2022 with extensions)")
```

**Why it's good**
- On Solana, the critical powers are **standard, named fields** — checking them takes seconds and is hard to fake.
- Revoked authorities are **irreversible**: once `mint_authority` is `None`, no instruction can set it again.
- On EVM, verified source makes every power inspectable by anyone willing to read it.
- Launchpads (pump.fun and most clones) create tokens with mint and freeze authorities already revoked, removing two classic rug vectors by default (⏳ check each launchpad).

**Why it's bad / risks / limitations**
- On EVM, `owner() == 0x0` ("renounced") does **not** prove safety: privileges can sit in another role, a hard-coded address, an upgradeable proxy, or an `isExcluded` mapping set before renouncing (→ 17.25, 19.21).
- Unverified EVM contracts hide their logic entirely; you are trusting bytecode you cannot easily read.
- On Solana, focusing only on mint/freeze misses **Token-2022 extension authorities** — a permanent delegate can move tokens from any holder.
- Supply fixed ≠ distribution fair: a revoked mint with 60% held by insiders is still dangerous (→ 6.6).
- Metadata update authority is a separate field in a separate account (→ 19.5); "all authorities revoked" claims sometimes ignore it.

**Expert notes**
- The `COption<Pubkey>` encoding (4-byte tag + 32 bytes) is why the mint account is 82 bytes: 36 + 8 + 1 + 1 + 36.
- Solana `supply` changes only via `MintTo` (up) and `Burn` (down) instructions. On EVM, `totalSupply` changes only if the code's mint/burn logic updates it — sending to `0x…dEaD` does **not** reduce it (→ 19.11, 19.16).
- Solana `decimals` is set at creation and **cannot be changed**. On EVM `decimals()` is just a function; in standard OpenZeppelin it returns a constant, but a custom contract *could* return something else — exotic, but worth a glance if numbers look wrong.
- `freeze_authority` is legitimately kept by regulated stablecoins (e.g. USDC) — context matters; for a meme coin there's no good reason to keep it (→ 4.11).
- On EVM, look for state variables that **gate transfers**: `tradingEnabled`, `maxTxAmount`, `maxWalletSize`, cooldown timers, `bots[]` mappings. These are the EVM equivalent of a freeze authority.
- Supply is stored as an integer of **raw units**; explorers divide by `10^decimals` for display — mismatched decimals are a frequent cause of wrong mcap on new screeners.

**Worked example**
- Solana mint (hypothetical): `mint_authority: None`, `supply: 1000000000000000`, `decimals: 6`, `freeze_authority: None`, owner program = SPL Token, length 82 → fixed 1,000,000,000 tokens, nobody can freeze, no extensions. ✅ structurally clean (distribution still unchecked).
- Variant: same but owner program = Token-2022, length 300+ bytes and a `PermanentDelegate` extension set to a dev wallet → the dev can move or burn anyone's tokens. 🚩 regardless of mint/freeze being revoked.
- EVM contract (hypothetical): verified, `owner()` = zero address, but source contains `mapping(address => bool) private _isBot;` checked in `_update()` and settable by a hard-coded `_operator` address. 🚩 "renounced" yet still able to block sellers.

**Related:** → [4.11 Mint/freeze authority & renouncing](04-creation-launch.md) · → [6.5 Safety checkers](06-research-analysis.md) · → [10.8 Contract red flags](10-advanced-onchain.md) · → 17.6 Verifying authorities yourself · → 19.14 SPL & Token-2022 · → 19.15 Authorities technically

---

## 19.4 — Decimals, raw amounts & supply maths

**Level:** 🔵 Beginner → 🟡 Intermediate

**What it is**
- Blockchains store token amounts as **whole numbers only** (integers) — no fractions, no decimal points. These are **raw units** (sometimes called "base units" or "atomic units").
- **Decimals** tells software where to put the decimal point for humans: `display amount = raw amount ÷ 10^decimals`.
- Analogy: pounds and pence. Your bank stores "1,234 pence" and shows "£12.34" — decimals = 2. A meme coin with 6 decimals stores "1,000,000" and shows "1 token".
- Typical values: most **Solana** memes use **6** decimals (pump.fun-style launchpads use 6 ⏳); most **EVM** tokens use **18** (the ERC-20 default in OpenZeppelin).
- Native coins have fixed decimals too: **SOL = 9** (1 SOL = 1,000,000,000 lamports); **ETH and BNB = 18** (1 ETH = 10^18 wei; 1 gwei = 10^9 wei).
- Stablecoins vary by chain: USDC uses 6 on Ethereum and Solana; USDT on Ethereum uses 6, but the Binance-Peg USDT on BNB Chain uses 18 — the "same dollar" has different raw maths on different chains (⏳ always read `decimals` rather than assuming).
- **Integer limits:** Solana amounts are `u64` (max 18,446,744,073,709,551,615 raw). With 6 decimals that caps supply at ≈18.4 trillion tokens; with 9 decimals ≈18.4 billion. EVM uses `uint256` (max ≈1.16 × 10^77), effectively unlimited.
- Decimals only change **display granularity** — they do not change value, ownership share or market cap.

**What it's used for**
- Converting what the chain says into what you see, and back again when building transactions or scripts.
- Computing **percentage of supply** held by a wallet (decimals cancel out: `raw_balance ÷ raw_supply`).
- Computing **price from pool reserves** correctly (each side must be scaled by its own decimals, → 19.9).
- Sanity-checking screeners and checkers: a decimals mistake shows up as a market cap off by a factor of 1,000 or 10^12.

**How to use it**
1. Read `decimals` from the mint (Solana) or `decimals()` (EVM) — never assume 6 or 18.
2. To display: `ui = raw / 10**decimals`. To build an amount: `raw = ui * 10**decimals`, rounded **down** to an integer.
3. For percentages: `pct = raw_balance / raw_supply * 100` — no decimals needed.
4. For prices from reserves: `price = (quote_raw / 10**quote_dec) / (base_raw / 10**base_dec)`.
5. In code, use **arbitrary-precision integers**: Python `int`/`Decimal`, JavaScript `BigInt`, ethers' `formatUnits`/`parseUnits`, never plain floating-point for raw amounts.
6. Read tiny prices carefully: DexScreener-style notation `$0.0₅4231` means **five zeros** after the decimal point, i.e. $0.000004231.
7. When you sell "100%" in a UI, check afterwards whether a dust balance (a few raw units) remains — it can block closing the token account (→ 19.6).

```python
from decimal import Decimal, getcontext
getcontext().prec = 50
raw_supply, decimals = 1_000_000_000_000_000, 6        # a 1B-supply, 6-decimal Solana meme
raw_balance           = 23_456_789_000_000             # one wallet's raw balance
print(Decimal(raw_supply) / 10**decimals)             # 1000000000      (whole tokens)
print(Decimal(raw_balance) / 10**decimals)            # 23456789        (whole tokens)
print(Decimal(raw_balance) / raw_supply * 100, "%")   # 2.3456789 %     (decimals cancel)
```

```js
// EVM (ethers v6 ⏳): never use Number for 18-decimal amounts
import { formatUnits, parseUnits } from "ethers";
const raw = 420690000000000000000000000000n;   // BigInt literal: 420.69 billion tokens × 10^18
console.log(formatUnits(raw, 18));            // "420690000000.0"
console.log(parseUnits("1.5", 18));           // 1500000000000000000n
```

**Why it's good**
- Integer maths is **exact and deterministic** — every node computes identical balances with no rounding disagreements.
- Decimals let a token be split finely enough for tiny purchases even at very low prices.
- Percentage-of-supply maths is decimal-free, so ownership analysis is robust even if a screener mislabels decimals.
- Solana's `TransferChecked` instruction makes the sender state the decimals, so the program rejects transfers built with the wrong scale.

**Why it's bad / risks / limitations**
- **Unit bias:** huge supplies and tiny prices make tokens *look* cheap; a $0.000004 price with 1 quadrillion supply is still a $4B market cap (→ 1.8).
- JavaScript's `Number` is exact only up to 2^53 − 1 (≈9.007 × 10^15); an 18-decimal amount like 10^27 silently loses precision — a real source of wrong bot orders and wrong dashboards.
- The same ticker on two chains can have **different decimals**, so copying a raw amount between chains is dangerous.
- Rounding in UIs can hide dust balances or display "0.00" for a holding that is meaningful in raw terms.
- Fee-on-transfer or Token-2022 transfer-fee tokens deliver **less** than the raw amount sent, so "amount in = amount out" assumptions break (→ 19.20).

**Expert notes**
- Supply design interacts with decimals on Solana: very large supplies need fewer decimals to fit in `u64` (BONK uses 5 decimals ⏳ verify on-chain).
- On EVM, `decimals()` was **optional** in the original ERC-20 spec; nearly all tokens implement it, but robust code handles a revert.
- Percent-held figures on explorers are usually `balance ÷ current totalSupply`; if burns were done by sending to a dead address (EVM), the denominator still includes those tokens (→ 19.11).
- Raw-amount arithmetic in AMMs rounds **in the pool's favour** (down on outputs), so tiny trades can receive slightly less than the "ideal" amount.
- When comparing prices across sites, check whether the price is quoted **per token** or per some fixed lot — and in USD vs SOL/ETH.
- Bonding-curve programs and AMMs operate on raw units; their "virtual reserves" constants are raw numbers, so reading them requires the token's decimals (→ 10.3, 19.17).
- In logs, ERC-20 `Transfer` values and Solana `uiTokenAmount` fields both exist: `amount` (raw string) is authoritative, `uiAmount` (float) is convenience and can be imprecise.

**Worked example (hypothetical)**
- A Base meme: `totalSupply() = 1,000,000,000,000,000,000,000,000,000` raw, `decimals() = 18` → 1,000,000,000 whole tokens (1B).
- A wallet holds `35,000,000,000,000,000,000,000,000` raw → 35,000,000 tokens → 35,000,000 ÷ 1,000,000,000 = **3.5%** of supply.
- Price is $0.00002 per token → that wallet's tokens are worth 35,000,000 × 0.00002 = **$700** at spot (selling may realise less, → 19.10).
- A screener that wrongly assumed 9 decimals would show 10^18 tokens and a market cap a billion times too big — an obvious sanity-check failure.

**Related:** → [1.8 Price, supply, market cap, FDV](01-foundations.md) · → 19.3 Token fields · → 19.9 Price · → 19.11 Market cap maths · → 19.20 Fee-on-transfer

---

## 19.5 — Token metadata: name, symbol, image & URIs

**Level:** 🔵 Beginner → 🟡 Intermediate

**What it is**
- **Metadata** is the human-friendly label on a token: name, ticker symbol, image/logo, description, links. The chain doesn't need any of it to move balances — it exists for people and apps.
- Analogy: the token's balances are the **contents of a jar**; metadata is the **sticky label** on the jar. Anyone can print a label saying "Jam" — the label tells you nothing about what's inside or who made it.
- **EVM:** `name()` and `symbol()` are functions in the token contract itself, usually set once in the constructor. ERC-20 has **no standard for images**.
- On EVM, logos come from **off-chain registries**: explorer token-info submissions (Etherscan/Basescan "update token info"), token lists, wallet asset repositories, CoinGecko/CoinMarketCap and DexScreener profiles (⏳ processes and fees change).
- **Solana (classic SPL):** metadata lives in a separate **Metaplex Token Metadata account**, a PDA derived from `["metadata", metadata_program_id, mint]`.
- Key Metaplex fields: `update_authority`, `mint`, `name` (max 32 bytes), `symbol` (max 10 bytes), `uri` (max 200 bytes), `seller_fee_basis_points` and `creators` (NFT royalty fields, normally unused for fungibles), `is_mutable`, `token_standard` (e.g. Fungible).
- The `uri` points to an **off-chain JSON file** containing `name`, `symbol`, `description`, `image` and often extra fields such as website/X/Telegram links (⏳ extra fields are launchpad conventions, not a strict standard).
- **Token-2022** can store metadata **inside the mint account** via the *Metadata Pointer* + *Token Metadata* extensions (name, symbol, uri and arbitrary key-value pairs), with its own update authority.
- Hosting options for the JSON and image: **IPFS** (content-addressed — the CID is a hash of the content), **Arweave** (pay-once permanent storage), or an ordinary **web server** (can change or disappear any time).

**What it's used for**
- Wallets, explorers and screeners use it to show the ticker, logo and description.
- Search: people search by ticker, which is exactly why copycats reuse popular names.
- Launchpads put social links into the JSON so screeners can show them — a quick way to find the official X/Telegram (but verify, → 17.15).
- Research: whether metadata is **mutable** and who controls it tells you if the label can be swapped later.

**How to use it**
1. **Solana:** on Solscan, open the mint → "Metadata" tab; note `update_authority`, `is_mutable`, and the URI.
2. Open the URI in a browser: check the JSON's name/symbol/image match the on-chain fields, and where the image is hosted (IPFS/Arweave vs a random domain).
3. **Token-2022:** check the mint's extensions for Metadata Pointer/Token Metadata and their update authority.
4. **EVM:** "Read Contract" → `name`, `symbol`; then search the verified source for functions that modify them (rare but possible, e.g. a custom `setName`).
5. For logos on EVM, remember they come from the explorer/screener/wallet database, **not** the contract — a logo proves only that someone submitted it.
6. Never search for a token by ticker and buy the first result; always go by address, and compare the metadata URI/image host with the official one if in doubt.
7. Treat any URL found *inside* token metadata (especially on unsolicited airdropped tokens) as potentially phishing — do not visit it (→ 2.13).

**Why it's good**
- Metaplex gives Solana a **single standard place** to look for metadata, with explicit mutability and authority fields.
- IPFS CIDs make content **tamper-evident**: the same CID always means the same bytes.
- Immutable metadata (`is_mutable = false`) means the name and image can never be swapped later.
- Social links in launchpad metadata give researchers a fast starting point for social due diligence.

**Why it's bad / risks / limitations**
- Names and tickers are **not unique** — dozens of tokens may share "PEPE" or "TRUMP"; only the address is identity.
- **Homoglyph tricks:** Cyrillic "а" vs Latin "a", zero-width characters, and emoji make visually identical names that are technically different strings.
- Mutable metadata can be **changed after a pump** — renaming a dead token to piggyback on a trending one, or swapping the image.
- If the image/JSON is on a normal server, the dev (or an expired domain buyer) can change or remove it; even IPFS content disappears from gateways if nobody **pins** it.
- Spam tokens use names like "Visit xyz to claim" as phishing adverts delivered straight into your wallet.
- Wallets and screeners **cache** metadata, so what you see may lag what is on-chain.

**Expert notes**
- On Metaplex, `is_mutable` can be flipped from true to false but **never back**; the update authority can also be set to a system/burn-like address or a program to make updates impossible (⏳ check each launchpad's practice).
- Some launchpads keep the update authority on a **platform-controlled** account rather than the creator — check who it is before assuming "the dev can't change it".
- The `uri` field is itself on-chain metadata: with a mutable account, pointing it at a new JSON changes the image even if the old IPFS file is untouched.
- On EVM, OpenZeppelin's `ERC20` stores name/symbol as private strings set in the constructor with no setter — but proxies (→ 19.21) can change the implementation and thus the name.
- Name collisions also hit **pool labels**: DexScreener shows "FROG/SOL", but two pools with that label can belong to different FROG mints.
- Explorers show "verified"/"reputation" badges and warning labels from their own curation — useful context, not on-chain facts.
- Metadata length limits (32/10/200 bytes on Metaplex) count **bytes**, not characters — emoji and non-Latin scripts use several bytes each.

**Worked example (hypothetical)**
- Token A: name "Frog", symbol "FROG", `is_mutable: false`, URI `ipfs://Qm…` whose JSON image is also on IPFS → label locked.
- Token B: name "Frog", symbol "FROG", `is_mutable: true`, update authority = a fresh wallet funded from the deployer, URI on `frog-token.xyz` → label can be swapped; the domain could be redirected or abandoned.
- Token C: name "Frоg" — the "о" is Cyrillic. It looks identical in most fonts, sorts separately in search, and imitates Token A. Only the mint address exposes it.

**Related:** → [2.13 Malicious airdrops & dust](02-wallets-security.md) · → [9.10 Impersonation scams](09-scams-risks.md) · → [11.10 DexScreener profiles](11-community-marketing.md) · → 17.4 Verify the CA · → 19.14 Token-2022 metadata

---

## 19.6 — How balances are stored (ERC-20 mapping vs Solana token accounts/ATAs)

**Level:** 🔵 Beginner → 🟡 Intermediate

**What it is**
- Your wallet does **not** contain tokens. It contains a key. The tokens are numbers stored somewhere else on-chain that record "this key's owner has N units". *Where* those numbers live is the big EVM/Solana difference.
- **EVM analogy — one big ledger book:** each token contract keeps its own internal table `mapping(address => uint256) balances`. Your "balance" is a row in *that contract's* table. Ten tokens = rows in ten different contracts' tables.
- **Solana analogy — one safe-deposit box per token:** for each token you hold, there is a separate **token account** (a small box) recording the mint, the owner (you) and the amount. Ten tokens = ten boxes, each a real on-chain account.
- A **Solana token account** (SPL Token) is **165 bytes**: `mint` (32), `owner` (32), `amount` (u64), `delegate` (optional key), `state` (Uninitialized / Initialized / **Frozen**), `is_native` (for wrapped SOL), `delegated_amount` (u64), `close_authority` (optional key).
- Every Solana account must hold a **rent-exempt deposit** of SOL proportional to its size; for a 165-byte token account this is about **0.00204 SOL** (2,039,280 lamports at current parameters ⏳). It is a deposit, not a fee — you get it back by **closing** the empty account.
- The **Associated Token Account (ATA)** is the *canonical* token account for a given wallet + mint, at a PDA derived from `[wallet, token_program_id, mint]`. Wallets and DEXs use ATAs by default so everyone knows where your balance for a mint "should" be.
- On EVM, receiving a token costs the recipient **nothing** and requires no setup — the sender's transaction writes a new row. On Solana, the recipient's token account must exist; if it doesn't, the **sender** (or buyer) usually pays its rent deposit to create it.
- Wrapped SOL (**wSOL**, mint `So11111111111111111111111111111111111111112`) is SOL held inside a token account so programs can treat it like any SPL token — that's what pools actually hold.

**What it's used for**
- Understanding **holder counts**: EVM holders = addresses with a non-zero row; Solana holders = token accounts (or their owners) with non-zero amount — sites differ in which they count.
- Understanding **costs**: the first buy of a new Solana token costs an extra ~0.002 SOL account deposit (⏳); closing empty accounts later recovers it.
- Reading **top-holder lists** correctly: Solana lists show *token accounts*; you must look up each account's `owner` to know who really holds it.
- Seeing **frozen** accounts directly (state = Frozen) — the on-chain fingerprint of a freeze authority being used.

**How to use it**
1. **EVM:** call `balanceOf(wallet)` on the token contract (explorer "Read Contract" or code below). To find which tokens a wallet holds, explorers/wallets replay `Transfer` events — the contract itself cannot list holders.
2. **Solana:** call `getTokenAccountsByOwner(wallet, {mint})` (or without a mint filter, by program) to list a wallet's token accounts and balances.
3. On Solscan's holder tab, click the top accounts: check each account's **owner** — is it a wallet, a pool authority PDA, a bonding curve, or a burn/locker program?
4. Merge multiple token accounts owned by the same wallet when estimating concentration (non-ATA accounts exist).
5. Periodically close empty token accounts (via your wallet's "close/burn empty accounts" feature or a reputable tool ⏳) to reclaim deposits — never sign "close" transactions from unknown sites.
6. When sending a Solana token to someone new, expect the wallet to create their ATA and charge you its rent deposit.

```python
# Solana: list a wallet's balance of one token (read-only, jsonParsed) ⏳ public RPC is rate-limited
import requests
RPC, WALLET, MINT = "https://api.mainnet-beta.solana.com", "PASTE_WALLET", "PASTE_MINT"
r = requests.post(RPC, json={"jsonrpc": "2.0", "id": 1, "method": "getTokenAccountsByOwner",
        "params": [WALLET, {"mint": MINT}, {"encoding": "jsonParsed"}]}, timeout=15).json()
for acc in r["result"]["value"]:
    info = acc["account"]["data"]["parsed"]["info"]
    print(acc["pubkey"], info["tokenAmount"]["amount"], "raw |", info["tokenAmount"]["uiAmountString"],
          "| state:", info["state"])        # "initialized" or "frozen"
```

```js
// EVM: balance of one token (ethers v6 ⏳)
import { ethers } from "ethers";
const provider = new ethers.JsonRpcProvider(process.env.RPC_URL);
const erc20 = new ethers.Contract(TOKEN, [
  "function balanceOf(address) view returns (uint256)",
  "function decimals() view returns (uint8)"], provider);
const [raw, dec] = await Promise.all([erc20.balanceOf(WALLET), erc20.decimals()]);
console.log(ethers.formatUnits(raw, dec));
```

**Why it's good**
- **EVM:** simple model, free to receive, one contract call gives any balance.
- **Solana:** balances are separate accounts, so transactions touching different holders can run **in parallel** — a key reason Solana handles meme-coin trading volume cheaply.
- Solana token accounts expose **delegate**, **frozen** state and **close authority** explicitly — safety-relevant facts you can read directly.
- The rent deposit is refundable, so the "cost" of holding many tokens is recoverable.

**Why it's bad / risks / limitations**
- **EVM:** because receiving is free and permissionless, anyone can drop spam or poisoned tokens into your history (→ 2.12, 2.13). Balance logic is just code: reflection/rebasing tokens compute `balanceOf` dynamically, and malicious code can show a balance you can never move.
- **EVM:** there's no on-chain holder list — holder counts depend entirely on indexers replaying events, and non-standard tokens can confuse them.
- **Solana:** "holders" can be inflated cheaply by creating many token accounts or wallets with tiny balances; and one wallet can hold several token accounts for the same mint.
- **Solana:** sending to an address that is itself a token account or a PDA (instead of a wallet) can strand tokens.
- Leftover rent deposits across hundreds of dead meme tokens quietly add up to a meaningful amount of SOL for active traders.

**Expert notes**
- An EVM balance's storage slot is `keccak256(abi.encode(holder, mappingSlot))` — that's how state-diff tools and some simulators read balances without calling the contract.
- `getTokenLargestAccounts` on Solana returns only the **top 20 token accounts** (not owners); full holder lists need `getProgramAccounts` with filters (`dataSize: 165`, `memcmp` on the mint at offset 0), which public RPCs often restrict ⏳ — that's why people use indexers (→ 19.12).
- Token-2022 token accounts are larger (extensions such as `ImmutableOwner`, withheld transfer fees, transfer-hook state), so their rent deposits are higher.
- Solana token accounts have an `owner` that can be changed with `SetAuthority` (except where ImmutableOwner applies, e.g. Token-2022 ATAs) — some drainers ask you to sign exactly this, silently giving away the whole account (→ 2.10, 19.7).
- On EVM, a contract can hold tokens just like a person; "holders" that are contracts include pools, lockers, vesting contracts, multisigs, routers and bridges — label them before judging distribution.
- Closing an account requires a zero token balance (except wSOL accounts, which unwrap on close); dust from fee-on-transfer or rounding can block closing until burned.
- Pre/post token balances in a Solana transaction are keyed by **account index**, not owner — always map index → token account → owner when doing forensics (→ 10.1).

**Worked example (hypothetical)**
- Solscan shows FROG's top holder at 18% of supply. Clicking it: token account owned by a PumpSwap/Raydium **pool authority PDA** → that's the pool's vault, not a whale.
- Holder #2 at 4%: token account owned by an ordinary wallet; that wallet also owns a *second* FROG token account holding another 2% → real exposure is 6%.
- A trader holding 300 dead meme-coin ATAs with zero balance has ≈300 × 0.00204 ≈ **0.61 SOL** of reclaimable rent (⏳ rent parameters).
- On Base, the same trader's dead tokens cost nothing to keep — but they also earn nothing back, and spam tokens with phishing names keep appearing in the wallet.

**Related:** → [2.9 Token approvals](02-wallets-security.md) · → [6.6 Holder distribution](06-research-analysis.md) · → [10.1 Reading raw transactions](10-advanced-onchain.md) · → 17.9 Holder red flags · → 19.2 Addresses & PDAs · → 19.14 SPL & Token-2022

---
