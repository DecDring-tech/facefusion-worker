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

## 19.7 — Transfers, approvals, allowances & delegates

**Level:** 🔵 Beginner → 🟡 Intermediate

**What it is**
- A **transfer** is the token owner moving their own units to someone else: one balance down, another up. A **delegation/approval** is the owner giving *someone else* (a person or a contract) permission to move their units later.
- Analogy: a transfer is **handing over cash**; an approval is **signing a standing order** that lets a company take up to £X from your account whenever it likes, until you cancel it.
- **EVM transfer:** `transfer(to, amount)` called by the holder; the contract updates the balances mapping and emits `Transfer(from, to, value)`.
- **EVM approval:** `approve(spender, amount)` sets `allowance[owner][spender] = amount` and emits `Approval(owner, spender, value)`; the spender later calls `transferFrom(owner, to, amount)`, which spends the allowance.
- **Why EVM needs approvals:** basic ERC-20 has no way for a contract to "notice" incoming tokens and act on them, so DEX routers **pull** your tokens with `transferFrom`. That's why selling a token on Uniswap/PancakeSwap first needs an *approve* transaction.
- **Unlimited approval:** apps commonly request `2^256 − 1` ("max uint"); OpenZeppelin treats that as infinite and doesn't decrease it. Convenient, but it stays live until you revoke it.
- **Signature approvals:** **EIP-2612 `permit`** sets an allowance via an off-chain signed message (no gas); Uniswap's **Permit2** contract holds one approval and then grants per-app, time-limited allowances via signatures (⏳ details per app).
- **Solana transfer:** the Token Program's `Transfer` / `TransferChecked` instruction moves units between two **token accounts**; the source account's owner (or its delegate) must sign. `TransferChecked` also passes the mint and decimals for safety.
- **Solana swaps need no prior approval:** you sign the swap transaction itself, and the DEX program moves your tokens via a cross-program invocation that carries your signature — so there's no "approve" step and no lingering allowance from normal trading.
- **Solana delegate:** the `Approve` instruction sets one `delegate` and a `delegated_amount` on a token account (one delegate at a time); `Revoke` clears it.
- **Token-2022 permanent delegate:** a mint-level authority that can transfer or burn tokens from **any** holder's account of that mint, with no per-holder approval (→ 17.19).
- On EVM, the token's own `_transfer`/`_update` code runs on **every** transfer — that's where taxes, max-wallet limits, blacklists, cooldowns and honeypot reverts live. A buy is a transfer *from* the pool; a sell is a transfer *to* the pool, which is how tax tokens tell them apart (→ 19.20).

**What it's used for**
- Every swap, send, airdrop, LP deposit, staking deposit or bridge uses transfers, and on EVM usually approvals.
- Understanding approvals is the core of **wallet-drainer defence**: most EVM drains exploit an approval or a permit signature, not your seed (→ 2.9, 2.10).
- Understanding transfer logic is the core of **honeypot detection**: a token whose transfer-to-pool path reverts for normal holders cannot be sold (→ 9.4, 17.8).
- Reading delegates and authorities on Solana token accounts shows whether anyone else can already move your tokens.

**How to use it**
1. **EVM:** review approvals with an approval checker (revoke.cash, Etherscan/Basescan token approval checker, Rabby's approvals view ⏳); revoke any you don't actively need, especially unlimited ones to unknown spenders.
2. When a DEX asks for approval, prefer **exact-amount** approvals for one-off sells if your wallet allows editing the amount.
3. Treat any request to sign a `permit`, `Permit2`, `setApprovalForAll` or "typed data" message from an unfamiliar site as a potential drain — read what it grants (spender, amount, deadline).
4. **Solana:** read the wallet's transaction simulation; be alarmed by unexpected `Approve`, `SetAuthority` (owner change) or `CloseAccount` instructions you didn't intend.
5. **Solana:** check a token account's `delegate` field on Solscan; use your wallet or a reputable tool to `Revoke` stray delegates.
6. Before buying, check the **transfer path** for sells: on EVM use a honeypot simulator; on Solana check the token program and extensions (transfer hook, transfer fee, permanent delegate, default-frozen state).
7. After any suspicious signature, move remaining assets to a fresh wallet first and revoke second (→ 16.8).

**Why it's good**
- Approvals enable non-custodial DeFi: you keep tokens in your wallet until the exact moment a contract pulls them.
- Solana's sign-the-whole-transaction model means routine trading leaves **no standing permissions** behind.
- Permit/Permit2 can reduce gas and approval clutter, and Permit2 allowances can carry **expiries**.
- Transfer events and Approval events are standard, so explorers and tools can audit every movement and every permission.

**Why it's bad / risks / limitations**
- Unlimited approvals are **standing risk**: if the spender contract is malicious, upgradeable or exploited, it can take your tokens long after you used it.
- Signature approvals are **invisible on-chain until used** — a phishing site can collect a permit signature and drain you later.
- EVM custom transfer logic means a token can **change sell behaviour after you buy** (owner raises tax, toggles a blacklist, disables trading).
- On Solana, a single malicious signed transaction can transfer everything, set a delegate, or reassign token-account ownership — the absence of approvals doesn't make signing safe.
- Token-2022 permanent delegate and transfer hooks put the equivalent of EVM-style powers back into Solana tokens.
- Some legacy EVM tokens (e.g. USDT on Ethereum) are non-standard — `approve` may need resetting to 0 first and may not return a bool — breaking naive tools.

**Expert notes**
- Function selectors to recognise in raw input data: `transfer` `0xa9059cbb`, `approve` `0x095ea7b3`, `transferFrom` `0x23b872dd`, `allowance` `0xdd62ed3e`, `balanceOf` `0x70a08231`.
- The `Approval` event topic0 is `0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925` — scanning a wallet's history for it reconstructs its approval set.
- The classic "approve race" (front-running a changed allowance) is why some tokens add `increaseAllowance`/`decreaseAllowance` (removed from newer OpenZeppelin versions ⏳).
- Fee-on-transfer tokens break routers expecting `amountIn == amountReceived`; Uniswap V2 routers provide `…SupportingFeeOnTransferTokens` swap functions for them (→ 19.20).
- On Solana, delegates set by legitimate protocols (some limit-order or lending programs ⏳) are normal; delegates set to unknown wallets are not.
- Solana's `CloseAccount` can send the rent deposit to any destination the authority chooses; drainers sometimes bundle "close" instructions to sweep rent from many accounts too.
- EIP-7702 (2025) lets EOAs delegate execution to contract code via a signed authorization — a new class of signature that can be abused like an approval (⏳ evolving wallet support and warnings).

**Worked example**
- **EVM sell (Uniswap V2-style):** Tx 1 — you call `approve(router, amount)` on the token; event `Approval(you, router, amount)`. Tx 2 — you call the router's swap; the router calls `transferFrom(you, pair, amount)`, the pair sends WETH out, and you receive ETH. Two transactions, two fees, and a live allowance if you approved more than you sold.
- **Solana sell (aggregator):** one transaction you sign; inside it the DEX program invokes `TransferChecked` from your token account to the pool vault (your signature carried through), and the pool's PDA signs to send wSOL back. No allowance remains afterwards.
- **Hypothetical drain:** a "claim airdrop" site asks you to sign a Solana transaction whose simulation shows `SetAuthority` on your token account to a stranger — signing gives them the account and everything in it.

**Related:** → [2.9 Token approvals & revoking](02-wallets-security.md) · → [2.10 Wallet drainers](02-wallets-security.md) · → [9.4 Honeypots](09-scams-risks.md) · → 17.8 Honeypot detection · → 19.13 ERC-20 in full · → 19.20 Fee-on-transfer

---

## 19.8 — Transactions, signatures, fees, blocks/slots & finality

**Level:** 🔵 Beginner → 🟡 Intermediate

**What it is**
- A **transaction** is a signed request to change on-chain state: "move these tokens", "call this swap", "create this account". A **signature** proves the key-holder authorised it; a **block** is a batch of transactions added to the chain; **finality** is the point after which it practically cannot be undone.
- Analogy: a transaction is a **signed instruction slip** you hand to a bank clerk; a block is a **page of the ledger**; finality is when the ink is dry and the page is locked in the vault.
- **EVM transaction fields (EIP-1559 type):** `chainId`, `nonce`, `to`, `value`, `data` (encoded function call), `gasLimit`, `maxFeePerGas`, `maxPriorityFeePerGas`, plus the signature. The tx hash is the Keccak-256 hash of the signed transaction.
- **EVM nonce:** each account's transactions must execute in strict order 0, 1, 2…; a low-fee tx with nonce 5 blocks nonce 6 until it lands or is replaced (same nonce, higher fee).
- **EVM fees:** `gasUsed × (baseFee + priorityTip)`. The base fee is **burned**; the tip goes to the block producer. A reverted transaction still pays for the gas it used.
- **Solana transaction structure:** one or more Ed25519 **signatures**, then a **message** = header, the list of **every account** it will read or write, a **recent blockhash**, and the **instructions** (each naming a program, its accounts and data). The first signature is the transaction ID; the first signer pays the fee.
- **Solana size limit:** 1,232 bytes per transaction (⏳ proposals to raise it exist); "v0" transactions use **address lookup tables** to fit more accounts.
- **Solana expiry instead of nonces:** a transaction is valid only while its recent blockhash is within the last **150 blocks** (roughly 60–90 seconds); after that it simply expires and is dropped rather than staying "stuck". (Durable-nonce accounts are the exception — they keep a signed transaction valid indefinitely.)
- **Solana fees:** base fee **5,000 lamports per signature**, plus an optional **priority fee** = compute-unit limit × compute-unit price (in micro-lamports per CU). Many traders also pay **Jito tips** as a separate SOL transfer (→ 10.6). Failed transactions still pay fees.
- **Solana compute budget:** default 200,000 compute units per instruction, up to 1.4M per transaction (⏳); setting an accurate CU limit lowers the priority fee you pay for the same CU price.
- **Blocks vs slots:** Solana divides time into **slots** of ~400 ms, each with a scheduled leader; a slot may produce a block or be **skipped**. Ethereum uses **12-second slots**; Base produces L2 blocks about every **2 seconds**; BNB Chain moved to sub-second blocks in 2025 upgrades (⏳ current target).

**What it's used for**
- Understanding why trades fail, land late, or cost more than expected (→ 5.9, 5.14).
- Verifying events with the **transaction ID** — the only proof that something happened.
- Reading timing in forensics: same-slot or same-block buys are the core evidence of bundles and snipers (→ 10.7, 17.10).
- Knowing when a deposit/withdrawal or a dev's action is truly final versus still reversible.

**How to use it**
1. Always keep the **tx hash / signature** of anything important; paste it into an explorer to see status, fee, block/slot and effects.
2. On Solana, check the **commitment** shown: `processed` (seen by one node — can still be dropped), `confirmed` (voted on by a supermajority), `finalized` (rooted; roughly 32 slots, ~13 seconds ⏳).
3. On Ethereum, treat a transaction as practically settled after a few blocks and fully **finalized** after ~2 epochs (~12.8 minutes); exchanges set their own confirmation counts.
4. On Base, the sequencer gives near-instant soft confirmation; full finality follows when the batch is posted to and finalized on Ethereum (⏳ Flashblocks provide ~200 ms preconfirmations).
5. If an EVM transaction is stuck, speed it up or cancel it by sending a replacement with the **same nonce** and a higher fee.
6. If a Solana transaction "disappears", it most likely **expired** — re-sign with a fresh blockhash and/or higher priority fee rather than waiting.
7. Use your wallet's **simulation** before signing: it previews balance changes and failures without paying fees.

```python
# Fee arithmetic (illustrative numbers, not current market rates ⏳)
# Solana: 1 signature + priority fee
base = 5_000                                   # lamports per signature
cu_limit, cu_price_micro = 200_000, 25_000      # compute units, micro-lamports per CU
priority = cu_limit * cu_price_micro // 1_000_000   # = 5,000 lamports
print((base + priority) / 1e9, "SOL")           # 0.00001 SOL (before any Jito tip)
# EVM: gasUsed × (baseFee + tip), gwei → ETH
gas_used, base_gwei, tip_gwei = 120_000, 1.5, 0.5
print(gas_used * (base_gwei + tip_gwei) / 1e9, "ETH")   # 0.00024 ETH
```

**Why it's good**
- Signatures make authorisation **unforgeable** without the key, and every transaction is permanently auditable.
- Solana's up-front account lists let non-overlapping transactions run **in parallel**, keeping fees low under heavy meme trading.
- Solana's blockhash expiry means old, forgotten transactions can't land surprisingly later (unless durable nonces are used).
- EVM's fee market and Solana's priority fees give users a **price lever** for urgency.

**Why it's bad / risks / limitations**
- Fees are paid even on **failure** — rushed, mis-configured snipes during hype can burn a lot in failed transactions.
- Public mempools (Ethereum) and leader-based ordering (Solana) expose trades to **MEV**: sandwiches and front-running (→ 5.10, 10.6).
- "Confirmed" in a wallet UI may mean only `processed`/soft-confirmed; acting on it for large sums is risky.
- **Durable nonce** signatures stay valid indefinitely — a drainer that obtains one can submit it whenever it likes.
- On L2s like Base, the sequencer is a **centralised orderer**; outages or censorship are possible, and the L1 data component of fees can spike with Ethereum activity.

**Expert notes**
- Solana base fees are split (50% burned, 50% to the validator) while priority fees go 100% to the validator since SIMD-0096 (⏳ verify current economics).
- Solana's **Alpenglow** consensus upgrade, approved by validator vote in 2025, targets finality in the ~100–150 ms range; rollout timing and real-world figures are ⏳ — check before relying on old "~13 s finality" numbers.
- Write-locked "hot" accounts (a trending pool, a bonding curve) are a contention point on Solana: everyone touching the same account competes, which is why priority fees spike per-pool during launches.
- On Ethereum, block **builders** and relays (PBS/MEV-Boost) assemble most blocks; private order flow (Flashbots Protect, MEV Blocker) bypasses the public mempool (⏳).
- The **slot number** (Solana) or **block number** (EVM) plus the transaction's index within it gives exact ordering — the key evidence for "bought in the same block as the deploy".
- A transaction's `fee payer` (Solana) or `from` (EVM) is not always the beneficiary — bots, relayers and smart wallets pay fees on behalf of others; follow the balance changes, not the signer.
- Ethereum reorgs deeper than a block are rare since the move to proof of stake, but `processed`-level drops on Solana are common under load.

**Worked example (hypothetical)**
- You buy a Solana meme with 1 signature, a 150,000 CU limit at 40,000 micro-lamports/CU, plus a 0.0005 SOL Jito tip: priority = 150,000 × 40,000 / 10^6 = 6,000 lamports; total network fee = 11,000 lamports (0.000011 SOL) + 0.0005 SOL tip.
- The transaction is `processed` in slot N, `confirmed` shortly after, and `finalized` a few seconds later (⏳ timing).
- Meanwhile, on Ethereum, a sell using 140,000 gas at 3 gwei total costs 0.00042 ETH and is finalized ~13 minutes later — even though the UI showed "success" after 12 seconds.

**Related:** → [3.9 Gas & transaction fees](03-blockchains-ecosystems.md) · → [5.9 Priority fees & tips](05-buying-selling.md) · → [5.14 Failed transactions](05-buying-selling.md) · → [10.1 Reading raw transactions](10-advanced-onchain.md) · → [10.6 MEV in depth](10-advanced-onchain.md) · → 19.25 Ordering & MEV

---

## 19.9 — Where price comes from (there is no "price" field)

**Level:** 🔵 Beginner → 🟡 Intermediate

**What it is**
- No token contract or mint account stores a "price". **Price is derived** — computed from the state of a market (a pool's reserves or a bonding curve) or from the last trade.
- Analogy: a house has no "price" written on its bricks. Its price is whatever the last comparable sale was, or what buyers and sellers in the market will pay right now. A pool is a **vending machine** that re-prices itself after every purchase.
- **AMM spot price** (constant-product pools): `price of token in quote = quote_reserve / token_reserve`, each scaled by its decimals (→ 10.2).
- **Bonding-curve price** (pump.fun-style launchpads): computed from the curve's (often *virtual*) reserves using its formula; it moves deterministically with every buy and sell (→ 10.3, 19.17).
- **Concentrated-liquidity price** (Uniswap V3/V4, Raydium CLMM, Orca Whirlpools): stored as a square root, e.g. Uniswap's `sqrtPriceX96`, where `price(token1 per token0) = (sqrtPriceX96 / 2^96)^2 × 10^(dec0 − dec1)` (→ 10.5).
- **DLMM bins** (Meteora): price is the active bin's price; liquidity is split into discrete bins (→ 10.5).
- **Last-trade price:** the execution price of the most recent swap — what most charts actually plot as candles.
- **Execution price** is what *you* get: always worse than spot for a buy (or sell) because your own trade moves the reserves (price impact) and pays fees.
- **USD price** = token price in SOL/ETH/BNB × the screener's SOL/ETH/BNB-in-USD price (from an oracle like Pyth/Chainlink, major pools or CEX feeds ⏳ each site chooses).
- **Every pool has its own price.** Arbitrage bots keep different pools of the same token close, but they can diverge briefly — especially in thin pools.

**What it's used for**
- Knowing what a chart's price actually measures, and why two sites can show different prices for the same coin at the same moment.
- Estimating fills and impact before trading (→ 10.4, 5.11).
- Spotting manipulation: a single trade in a thin pool can set a "price" that implies a huge market cap with almost no money behind it.
- Building your own price checks from raw on-chain state instead of trusting a screener.

**How to use it**
1. Find the main pool on DexScreener/GeckoTerminal and open the pool (pair) address in an explorer.
2. Read the reserves: EVM V2-style pair → `getReserves()`; Solana pools → the balances of the two **vault token accounts** (→ 19.10).
3. Identify which reserve is the meme token and which is the quote (SOL/WETH/WBNB/USDC). On Uniswap V2, `token0` is simply the lower address, so the meme can be either side.
4. Compute `price = (quote_raw / 10^quote_dec) / (token_raw / 10^token_dec)`, then × quote-asset USD price.
5. Compare your number with the screener; a big gap means a different pool, stale data, a decimals error or a tax token.
6. For the price *you* will get, simulate or use the AMM output formula with fees, not the spot price.
7. Treat price on pools with tiny liquidity as **unreliable** — check liquidity before believing any price or mcap.

```python
# EVM: price from a Uniswap V2-style pair using raw JSON-RPC (read-only) ⏳ any Ethereum/Base/BNB RPC
import requests
RPC, PAIR = "https://YOUR_EVM_RPC", "0xPAIR_ADDRESS"
def call(to, data):
    body = {"jsonrpc": "2.0", "id": 1, "method": "eth_call", "params": [{"to": to, "data": data}, "latest"]}
    return requests.post(RPC, json=body, timeout=15).json()["result"]
res = call(PAIR, "0x0902f1ac")                       # getReserves() -> (uint112, uint112, uint32)
r0, r1 = int(res[2:66], 16), int(res[66:130], 16)
token0 = "0x" + call(PAIR, "0x0dfe1681")[-40:]       # token0()
token1 = "0x" + call(PAIR, "0xd21220a7")[-40:]       # token1()
dec = lambda t: int(call(t, "0x313ce567"), 16)       # decimals()
p1_in_0 = (r0 / 10**dec(token0)) / (r1 / 10**dec(token1))   # price of token1, quoted in token0
print(token0, token1, "price of token1 in token0:", p1_in_0)
# (Floats are fine for a rough display price; use integers/Decimal for anything you trade on.)
```

**Why it's good**
- AMM prices are **transparent and verifiable**: anyone can recompute them from public reserves.
- There is always a price and always liquidity (at *some* price), even with no market maker.
- Deterministic formulas let you calculate impact precisely before you trade.
- Arbitrage across pools generally keeps prices consistent without any central coordinator.

**Why it's bad / risks / limitations**
- In thin pools, price is **trivially movable**: a few hundred dollars can double it, and screeners will faithfully report the new "price" and "market cap".
- A token can show a price but be **unsellable** (honeypot, frozen account, transfer hook) — price says nothing about your ability to exit.
- Fake or tiny secondary pools can show wildly different prices; sites that aggregate badly may display them.
- Last-trade prices on illiquid tokens can be **stale** for hours and not reflect what you'd get now.
- USD prices compound errors: a wrong SOL/USD feed or quote-token misidentification moves every derived number.

**Expert notes**
- Uniswap V2 also stores cumulative-price accumulators for TWAPs; on-chain TWAPs resist single-block manipulation but meme pools are rarely used as oracles anyway.
- For Solana pools, **vault balances** can include amounts not available to trade (e.g. accrued protocol/creator fees in some designs ⏳); many pool programs track "reserves" separately from raw vault balances — read the pool's state, not just the vaults, for exactness.
- For pump.fun-style curves, price at zero sales is set by *virtual* reserves, so the "starting market cap" is a design constant, not a market outcome (→ 10.3).
- Screeners usually choose a **main pair** for headline price and may compute volume-weighted or liquidity-weighted prices across pools (⏳ methodologies vary and aren't always published).
- Execution price differs further for **fee-on-transfer** tokens (tax taken in transfer) and Token-2022 transfer-fee tokens (fee withheld in the recipient account).
- When a coin is on both a DEX and a CEX, the CEX order book is a separate price source; arbitrageurs bridge the gap, with delays during congestion.

**Worked example (hypothetical)**
- A PumpSwap/Raydium-style pool holds **85 SOL** (wSOL, 9 decimals) and **200,000,000 FROG** (6 decimals).
- Spot price = 85 ÷ 200,000,000 = **0.000000425 SOL** per FROG. With SOL at a hypothetical $150 → **$0.00006375** per FROG.
- With 1B total supply, the implied market cap = 0.00006375 × 1,000,000,000 = **$63,750** — though only 85 SOL ($12,750) of real SOL is in the pool.
- Someone buys 8.5 SOL worth (10% of the SOL reserve): ignoring fees the spot price rises by (1.1)² ≈ **+21%** (→ 10.2), and every screener instantly reports a ~21% higher market cap.

**Related:** → [1.9 Liquidity explained](01-foundations.md) · → [5.11 Price impact](05-buying-selling.md) · → [10.2 AMM math](10-advanced-onchain.md) · → [10.3 Bonding curve math](10-advanced-onchain.md) · → 19.10 Pools · → 19.11 Market cap maths

---

## 19.10 — Liquidity pools technically: reserves, LP tokens & pool accounts

**Level:** 🔵 Beginner → 🟡 Intermediate

**What it is**
- A **liquidity pool** is an on-chain contract/account that holds **two token reserves** (e.g. FROG and SOL, or PEPE and WETH) and lets anyone swap one for the other at a formula-determined price.
- Analogy: a **self-service exchange booth** stocked by depositors. Depositors (liquidity providers, LPs) put in both currencies; travellers swap against the booth; depositors get a **receipt** for their share of whatever is in the booth.
- The receipt is the **LP token** (or **position NFT/account**). Redeeming it withdraws your proportional share of *both* reserves at their current amounts — not what you put in.
- **Uniswap V2-style (EVM):** each pair is its own contract created by a factory; the pair contract **is itself an ERC-20** LP token; reserves are stored as `reserve0`/`reserve1` (`uint112`), readable via `getReserves()`.
- On the very first deposit into a Uniswap V2 pair, LP minted = `sqrt(amount0 × amount1) − 1000`; those **1,000 minimum-liquidity units** are permanently minted to the zero address to prevent certain manipulations.
- Swap fees in V2-style pools (0.3% on Uniswap V2; 0.25% on PancakeSwap V2 ⏳) stay **inside the reserves**, so each LP token slowly becomes redeemable for more.
- **Uniswap V3:** liquidity is concentrated in price **ranges**; each position is an **NFT** (ERC-721) from the position manager, not a fungible LP token; fees are collected separately (→ 10.5).
- **Uniswap V4 (launched early 2025):** all pools live inside one **singleton PoolManager** contract and can attach **hooks** (custom code at swap/liquidity events); pools are identified by a pool ID, not a separate contract (→ 19.18, ⏳ adoption by meme launchers such as Base launch tools varies).
- **Solana constant-product pools** (Raydium AMM v4/CPMM, PumpSwap ⏳): a **pool state account**, two **vault token accounts** holding the reserves (owned by a pool-authority **PDA**), and an **LP mint** — an ordinary SPL token whose supply represents all LP shares.
- **Meteora DLMM / Orca Whirlpools / Raydium CLMM:** liquidity in bins or ticks; positions are per-user accounts or NFTs rather than one fungible LP mint (⏳ per protocol).
- When a launchpad token **graduates**, the launchpad program creates a pool and seeds it with SOL and the remaining tokens; on pump.fun → PumpSwap the resulting LP is burned (⏳ verify current mechanics per launchpad, → 4.6, 19.17).

**What it's used for**
- Pools are where meme coins **trade** after any launchpad phase; their reserves set price (→ 19.9) and their depth sets how much you can buy or sell without huge impact.
- LP tokens/positions determine **who can pull the liquidity** — the central question for rug risk (→ 9.2, 17.7).
- Pool events (Swap, Mint, Burn / add-remove liquidity) are the raw material for every chart, volume figure and trade feed.
- Reading pools lets you compute true exit liquidity rather than trusting a headline "liquidity $" number.

**How to use it**
1. From DexScreener/GeckoTerminal, copy the **pair/pool address** (not the token address) and open it in an explorer.
2. **EVM V2:** read `token0`, `token1`, `getReserves()` and `totalSupply()` (LP supply); then check the LP token's **holders** — zero/dead address (burned), a known locker contract (locked, check unlock date), or a wallet (unlocked = 🚩).
3. **EVM V3/V4:** find the position NFT(s) providing most liquidity and who owns them; a position held by an EOA can be withdrawn at any time.
4. **Solana:** open the pool account; find the two vaults and the LP mint; check LP mint **supply** and **holders** (burned = supply reduced or tokens sent to an incinerator; held by a wallet = removable).
5. Note the **quote reserve** (SOL/WETH/USDC side) — that's the real money available to buyers who sell into it.
6. Check for **multiple pools**: liquidity spread across several pools, or a dev-controlled side pool, changes the picture.
7. For concentrated/bin pools, check whether liquidity is **one-sided** (mostly tokens, little SOL) — it can look deep on screeners while offering little exit liquidity.

```python
# Value of an LP share in a constant-product pool (illustrative, ignores fees not yet compounded)
reserve_sol, reserve_tok = 120.0, 300_000_000.0     # pool reserves (UI units)
lp_supply, my_lp = 1_000_000.0, 25_000.0            # LP mint supply and my LP tokens
share = my_lp / lp_supply                            # 2.5 %
print("I can withdraw:", share * reserve_sol, "SOL +", share * reserve_tok, "tokens")
# -> 3.0 SOL + 7,500,000 tokens. If 95% of LP is held by one wallet, that wallet can remove 95% of both reserves.
```

**Why it's good**
- Pools give **instant, permissionless liquidity** from the first minute, with no listing process or market maker.
- LP ownership is fully visible on-chain, so whether liquidity can be pulled is **checkable** rather than a matter of trust.
- Burned LP on a constant-product pool means that liquidity can **never** be withdrawn by anyone (fees included).
- Standard pool designs let any aggregator route through them automatically (→ 5.4).

**Why it's bad / risks / limitations**
- Whoever holds removable LP can **pull the pool** — the classic hard rug: price collapses because the quote side is gone (→ 9.2).
- "Locked" liquidity depends on the locker contract's code and the unlock date; locks expire and some fake lockers are just the dev's own contract (→ 17.25).
- Burned LP doesn't stop **holders** dumping; the pool stays, but sellers can still drain the quote side by selling into it.
- Screener "liquidity" counts **both sides in USD**, so a "$40k liquidity" pool may have only ~$20k of SOL/ETH (→ 10.2).
- LPs in meme pools face extreme **impermanent loss** — if the token dies, LPs end up holding mostly the worthless token.
- Concentrated, bin-based or hook-based pools are harder to read: liquidity can be placed, moved or removed in ways a V2-only mental model misses.

**Expert notes**
- Uniswap V2 pair addresses are deterministic (`CREATE2` from factory + sorted token pair), so bots can watch for a pool **before** it is created and snipe the first liquidity add (→ 8.8).
- The *initial* price of a pool is simply the ratio the creator deposits — a dev can open a pool at any price they like, which is why pre-graduation and post-graduation prices are bridged by the launchpad's fixed seeding rules.
- On Solana, the pool's vaults are token accounts owned by a PDA; no private key exists, so only the AMM program's withdraw logic (requiring LP tokens or position ownership) can move them.
- Some Solana pool designs keep accumulated fees in the vaults but track tradable reserves separately; read the pool state's reserve fields when exact numbers matter (⏳).
- On V3/V4 and DLMM, a dev can place **single-sided token liquidity** above the current price that behaves like a sell wall, then remove it — liquidity provision itself can be a distribution tool.
- Uniswap V4 hooks can implement fees, limits or even restrictions at pool level — the pool, not just the token, can contain logic (→ 19.18).
- When reading a rug, look for a remove-liquidity event (V2 `Burn`, Solana withdraw instruction) followed by swaps of the withdrawn tokens elsewhere — the forensic signature of LP-pull rugs (→ 17.29).

**Worked example (hypothetical)**
- A Base token's V2 pair holds 10 WETH and 400,000,000 TOKEN; LP `totalSupply` = 63,245 (approx., after the first deposit). Holder list: 99.998% of LP held by the deployer EOA, 1,000 units at the zero address.
- Meaning: the deployer can call `removeLiquidity` and take ~10 WETH and ~400M TOKEN at any moment. 🚩 unlocked liquidity.
- Compare a Solana token whose LP mint supply was burned to zero at graduation (⏳ per launchpad) — nobody can withdraw; the 85 SOL in the vault can only leave through people **selling** tokens into it.

**Related:** → [1.9 Liquidity explained](01-foundations.md) · → [4.9 Pools & seeding](04-creation-launch.md) · → [4.10 LP burning & locking](04-creation-launch.md) · → [6.9 Liquidity analysis](06-research-analysis.md) · → 17.7 Verifying liquidity · → 19.18 AMM pools technically

---

## 19.11 — How market cap, FDV & circulating supply are calculated

**Level:** 🔵 Beginner → 🟡 Intermediate

**What it is**
- **Market cap (MC)** = price × circulating supply. **FDV** (fully diluted valuation) = price × total (or max) supply. Both are **multiplications**, not measurements of money in the coin (→ 1.8).
- Analogy: if one house on a street sells for £500k, the "market cap" of the street is £500k × number of houses. Nobody actually paid that — and if every owner tried to sell at once, they wouldn't get it.
- **Total supply** is read straight from chain: Solana mint `supply`; EVM `totalSupply()`.
- **Max supply** is only meaningful if minting is impossible: Solana `mint_authority = None`, or EVM code with no reachable mint path. If minting is still possible, max supply is effectively **unknown**.
- **Circulating supply** is **not on-chain** — it's a judgement: total supply minus tokens considered unavailable (burned-by-transfer, locked, vesting, treasury). Different sites make different judgements.
- **Burns differ by chain:** a Solana `Burn` instruction **reduces `supply`**; on EVM a proper `_burn` reduces `totalSupply`, but "burning" by sending to `0x…dEaD` leaves `totalSupply` **unchanged** (→ 19.16).
- **Launchpad tokens:** pump.fun-style tokens have 1B supply from the start, all "circulating", so MC = FDV ⏳; during the bonding-curve phase the unsold tokens sitting in the curve are still counted, so displayed MC is just price × 1B.
- Tokens inside the **liquidity pool** are conventionally counted as circulating, even though they're not owned by any holder.

**What it's used for**
- Comparing coins of different supplies on a like-for-like basis — the right unit for "how big is this?" (→ 7.7).
- Estimating upside in realistic terms ("to 10x, this needs a $50M market cap", → 18.2).
- Spotting dilution risk: a big FDV/MC gap means unlock or mint overhang.
- Spotting **paper valuations**: a huge MC with tiny liquidity means the number can't be realised.

**How to use it**
1. Read total supply yourself (explorer or RPC) and confirm decimals (→ 19.4).
2. Check mint status: if supply can grow, treat FDV as a floor, not a ceiling.
3. List the big non-circulating holders: dead/zero addresses (EVM), lockers/vesting contracts, team multisigs — decide what you count as circulating.
4. Recompute MC = your price (→ 19.9) × your circulating supply, and compare with the screener's figure.
5. Compute **MC ÷ quote-side liquidity**: a rough heuristic — the higher it is, the less of that MC could ever be sold for real money.
6. When a site shows "MC" and "FDV" as identical, it usually means it is using total supply for both — fine for launchpad memes, misleading for tokens with locks or dead-address burns.
7. Record MC at your entry, not price — it makes targets, journal reviews and comparisons sane (→ 8.16).

```python
# Recompute market cap the honest way (hypothetical EVM token)
total_supply  = 1_000_000_000          # from totalSupply() ÷ 10**decimals
dead_balance  =   350_000_000          # balanceOf(0x…dEaD) + balanceOf(0x0…0)
locked_vesting=   100_000_000          # tokens in a vesting/locker contract
price_usd     = 0.00012
circulating   = total_supply - dead_balance - locked_vesting      # 550,000,000
print("Screener-style FDV:", total_supply * price_usd)           # $120,000
print("Honest MC         :", circulating * price_usd)            # $66,000
print("FDV excluding dead :", (total_supply - dead_balance) * price_usd)  # $78,000
```

**Why it's good**
- Market cap neutralises **unit bias** — a $0.0000001 coin and a $1 coin can be compared directly.
- On-chain supply data is exact; you can always reproduce the calculation yourself.
- FDV vs MC highlights future selling pressure from unlocks and mintable supply.
- For launchpad memes with fixed 1B supply and no vesting, MC is a clean proxy for price.

**Why it's bad / risks / limitations**
- MC is **mark-to-market**: one buy in a thin pool can add hundreds of thousands to the displayed MC with a few thousand dollars.
- Circulating supply on aggregators is often **self-reported** by projects and may be stale or optimistic (→ 11.11).
- Dead-address burns inflate EVM FDV if the site uses `totalSupply`, and some sites exclude them while others don't — the same coin can show two different MCs.
- Bonding-curve MC counts tokens nobody has bought yet, so early MCs overstate what has actually been paid in.
- MC says nothing about **who holds** the supply; a $5M MC with 40% in one cluster is a very different asset from an evenly held one.

**Expert notes**
- "Realised" thinking: sum what was actually paid for tokens (net SOL/ETH in) versus the paper MC — the gap is how much "value" exists only on screens.
- For quick realism, compare MC with the **quote reserve** in the main pool: e.g. a $10M MC coin with $300k of SOL in the pool can't absorb even a small fraction of holders selling.
- Exchange-held tokens (CEX hot wallets) are circulating but behave differently — they often represent many small holders and pending sell pressure.
- Some screeners compute MC from the **main pair's** price only; if that pair is thin while a deeper pool exists, the MC can be wrong in either direction ⏳.
- FDV can exceed MC for meme coins with large team allocations or **unlock schedules** — check the vesting contract's release function and dates (→ 4.13).
- On Token-2022 tokens with transfer fees, withheld fees sit in holders' accounts until harvested — part of supply in an odd, temporarily unspendable state.
- A live mint authority makes **any** FDV figure meaningless, because supply has no upper bound.

**Worked example (hypothetical)**
- Solana launchpad meme: supply 1,000,000,000, mint revoked, no vesting. Price $0.00025 → MC = FDV = **$250,000**. The pool holds 85 SOL (~$12,750 at a hypothetical $150 SOL) → MC ÷ quote-liquidity ≈ 20×.
- Twenty minutes later, a 10 SOL buy into that 85 SOL pool multiplies spot price by (95 ÷ 85)² ≈ 1.25 (→ 10.2): price ≈ $0.00031 and MC jumps to ≈ $312,000 — about +$62k of "market cap" from a $1,500 purchase (ignoring fees).
- EVM variant: the screener shows FDV $120k for the token in the code example, but honest circulating MC is $66k — targets based on the screener number would be off by ~45%.

**Related:** → [1.8 Core numbers](01-foundations.md) · → [4.3 Supply & tokenomics](04-creation-launch.md) · → [7.7 Market-cap tiers](07-market-dynamics.md) · → 18.2 The maths of a 100x · → 18.29 Liquidity reality · → 19.16 Burning technically

---

## 19.12 — Where the numbers you see come from: RPCs, indexers & data sites

**Level:** 🔵 Beginner → 🟡 Intermediate

**What it is**
- Every number on a screener, wallet or terminal passed through a **pipeline**: validators/nodes hold the chain state → **RPC providers** serve raw reads → **indexers** parse and store events → **data sites/APIs** compute prices, charts, holders and labels → your screen.
- Analogy: the chain is the **original court record**; RPCs are **clerks** who fetch specific pages on request; indexers are **researchers** who read every page and build spreadsheets; screeners are **newspapers** that summarise the spreadsheets. Each layer can add delay, simplification or error.
- **RPC nodes** answer point queries: Solana `getAccountInfo`, `getTokenSupply`, `getTokenLargestAccounts`, `getSignaturesForAddress`, `getTransaction`, `getProgramAccounts`; EVM `eth_call`, `eth_getBalance`, `eth_getLogs`, `eth_getTransactionReceipt`, `eth_blockNumber`.
- **Streaming feeds** push changes as they happen: WebSocket subscriptions on both chains, and on Solana validator **Geyser** plugins (e.g. Yellowstone gRPC) offered by providers ⏳.
- **Indexers** decode program instructions and contract events (swaps, transfers, liquidity changes) into tables; examples include provider APIs (Helius, Alchemy, QuickNode ⏳), The Graph subgraphs, Bitquery, Codex, Birdeye's and DexScreener's own pipelines, and analytics warehouses such as Dune and Flipside (→ 10.9, 10.10).
- **Data sites** (DexScreener, GeckoTerminal, DEXTools, Birdeye, GMGN, Solscan/Etherscan analytics) add the human layer: USD prices, candles, MC, holder counts, "top traders", wallet labels, warnings.
- **Full vs archive nodes (EVM):** a full node serves current state; **historical** state ("what was this balance 3 months ago?") needs an archive node or an indexer.
- Labels such as "Dev", "Sniper", "Insider", "Smart money" or "Binance hot wallet" are **heuristics or curated tags** added by the data site — not on-chain facts.

**What it's used for**
- Knowing **how much to trust** each figure and how stale it might be.
- Diagnosing disagreements between sites (holder counts, MC, liquidity, volume).
- Going "one layer down" for critical decisions: verifying authority, supply, LP ownership or a dev sell directly via RPC/explorer.
- Building alerts and bots on the right layer: RPC/streams for speed, indexers for history (→ 10.11, 10.12).

**How to use it**
1. For **safety-critical facts** (mint/freeze authority, owner, LP holders, supply), read the chain directly via an explorer or RPC — not a screenshot or a Telegram bot summary.
2. For **market facts** (price, volume, candles), cross-check two independent sites; if they disagree, open the pool and compute it yourself (→ 19.9).
3. For **holder counts**, check what is being counted: token accounts vs owners, zero balances included or not, pools and curves excluded or not.
4. Note each tool's **lag**: block explorers can trail the tip by seconds; some analytics warehouses by minutes or more ⏳.
5. Use a reputable RPC provider for anything time-sensitive; public RPCs are rate-limited and may restrict heavy methods like `getProgramAccounts` ⏳.
6. Treat labels as hints: confirm a "dev wallet" by tracing it to the deployer/creator transaction yourself (→ 6.8, 17.12).
7. Keep raw evidence (tx signatures, account addresses) in your notes so you can re-verify later instead of relying on a site that may change its methodology.

```python
# Solana: supply and top-20 token accounts straight from RPC (read-only) ⏳
import requests
RPC, MINT = "https://api.mainnet-beta.solana.com", "PASTE_MINT"
rpc = lambda m, p: requests.post(RPC, json={"jsonrpc": "2.0", "id": 1, "method": m, "params": p}, timeout=15).json()["result"]
supply = rpc("getTokenSupply", [MINT])["value"]                # {'amount': raw, 'decimals': d, 'uiAmountString': …}
top = rpc("getTokenLargestAccounts", [MINT])["value"]          # up to 20 TOKEN ACCOUNTS (not owners!)
for t in top[:10]:
    owner = rpc("getAccountInfo", [t["address"], {"encoding": "jsonParsed"}])["value"]["data"]["parsed"]["info"]["owner"]
    print(f'{int(t["amount"]) / int(supply["amount"]) * 100:6.2f}%  token acct {t["address"][:6]}…  owner {owner}')
```

**Why it's good**
- The layered system makes data **accessible**: in seconds you get charts and holder maps that would take hours to compute from raw blocks.
- Because the base layer is public, **anyone can audit** a data site's claims by going one layer down.
- Competition between providers and sites means you can cross-check cheaply.
- Streams and good RPCs give near-real-time visibility — vital in markets that move in seconds.

**Why it's bad / risks / limitations**
- Each layer can be **wrong**: decimals mistakes, wrong main pair, missed events for non-standard tokens, mis-parsed new programs, double-counted volume.
- Data sites include **wash-traded and bot volume** unless they filter it, and filtering methods are rarely fully public (→ 6.10, 17.14).
- Paid "boosts", trending placements and enhanced profiles sit alongside organic data and can be mistaken for signal (→ 11.10).
- Free/public RPCs can be **slow, rate-limited or inconsistent** between nodes (one node may be a few slots behind another).
- A malicious or compromised RPC, fake explorer or fake screener can show **false data** designed to make you sign or buy (→ 3.13).
- New launchpads and pool types may not be indexed at all for hours or days, making a token look less active — or broken — than it is.

**Expert notes**
- Solana commitment matters for data: reading at `processed` gives freshest but revocable state; `confirmed` is the usual trading compromise; `finalized` for accounting.
- `getTokenLargestAccounts` returns **token accounts**; resolving owners, then merging accounts by owner and excluding PDAs (pools, curves, lockers), is the minimum for an honest concentration figure.
- EVM `eth_getLogs` over wide block ranges is often capped by providers ⏳; indexers exist largely because replaying logs for a whole token history is slow.
- Rebasing/reflection tokens and Token-2022 transfer-fee tokens break naive indexers that sum `Transfer` events, producing wrong balances and holder counts.
- Volume definitions differ: some sites count both legs of a routed swap, some count only the pool's side, some filter self-trades — never compare volume across sites without knowing which (⏳).
- Different USD reference prices (oracle vs pool vs CEX) create small but persistent MC differences across sites.
- For research you'll repeat, write small RPC scripts (like the one above) for the facts you check every time — your own pipeline has known assumptions.

**Worked example (hypothetical)**
- Site A shows FROG with **4,812 holders**, site B **3,960**, site C **5,104**. Site C counts every token account with a balance (including dust and pool vaults); site A counts owners with non-zero balance; site B excludes balances under a dust threshold.
- Site A shows **$1.2M** 24h volume, site B **$0.7M**: A includes aggregator-routed legs and a known volume-bot wallet; B filters some self-trades.
- You go one layer down: `getTokenSupply` confirms 1B supply; `getTokenLargestAccounts` + owner lookups show the top account is the pool vault, and the next five accounts belong to wallets funded from the same source — something none of the three headline numbers revealed (→ 17.13).

**Related:** → [3.13 RPCs & explorers](03-blockchains-ecosystems.md) · → [6.2 DexScreener](06-research-analysis.md) · → [6.10 Volume authenticity](06-research-analysis.md) · → [10.9 On-chain analytics](10-advanced-onchain.md) · → [10.10 APIs for data](10-advanced-onchain.md) · → [10.12 RPC infrastructure](10-advanced-onchain.md) · → 19.23 Events & logs

---

## Part summary — key takeaways

- A meme coin is just a token: an ERC-20 **contract** on EVM, or a **mint account** owned by the shared Token Program on Solana. The "meme" is purely cultural.
- The **contract/mint address** is the only true identity; names, tickers and logos can be copied by anyone.
- Your wallet holds **keys**, not tokens. Balances live in the token contract's mapping (EVM) or in separate **token accounts/ATAs** (Solana).
- Solana's mint has five standard fields — `mint_authority`, `supply`, `decimals`, `is_initialized`, `freeze_authority` — plus Token-2022 extensions with their own authorities.
- On EVM there is no standard authority layout: you must read the verified code; "renounced" owner ≠ no powers.
- All amounts are **integers in raw units**; decimals only move the display point. Use BigInt/Decimal in code.
- Metadata (name, symbol, image) is a **label**: check mutability, update authority and where the image is hosted.
- EVM selling usually needs an **approval**; Solana swaps don't, but a single malicious Solana signature can still transfer, delegate or reassign your tokens.
- Transactions cost fees even when they fail; Solana transactions **expire** (~150 blocks) while EVM ones queue by **nonce**.
- Finality differs: Solana seconds (⏳ faster with Alpenglow), Ethereum ~13 minutes, Base soft-confirms fast but finalises via Ethereum.
- There is **no price field**: price is derived from pool reserves, bonding curves or last trades — and each pool has its own.
- Pools hold two reserves; **whoever controls the LP tokens/positions can pull the liquidity**. Burned LP removes that risk but not dumping risk.
- Market cap and FDV are multiplications, not money in the coin; circulating supply is a judgement, and EVM dead-address burns stay in `totalSupply`.
- Every number on a screener passed through RPCs and indexers; for safety-critical facts, **go one layer down** and read the chain yourself.
- Most technical "safety" checks prove **what can't happen** (no mint, no freeze, LP burned) — they never prove a coin will be worth anything.

## Quick-reference card

| Concept | EVM (Ethereum / Base / BNB) | Solana |
|---|---|---|
| What the token is | Its own smart contract (code + storage) | Mint account owned by SPL Token or Token-2022 program |
| Identity | Contract address `0x…` (40 hex) | Mint address (base58, 32–44 chars) |
| Supply | `totalSupply()` | Mint `supply` (u64, raw) |
| Decimals (typical meme) | `decimals()` — usually 18 | Mint `decimals` — usually 6 |
| Can more be printed? | Read code for mint paths/roles/proxy | `mint_authority` = None? |
| Can holders be blocked? | Read code: blacklist, pause, tradingEnabled, taxes | `freeze_authority` = None? + Token-2022 extensions |
| Metadata | `name()`, `symbol()` in contract; logos off-chain | Metaplex metadata PDA or Token-2022 metadata extension; `uri` → JSON |
| Where balances live | `mapping(address ⇒ uint256)` in the token contract | 165-byte token accounts (usually ATAs), ~0.00204 SOL rent deposit ⏳ |
| Permission to move tokens | `approve` / `allowance` / `transferFrom`, permit, Permit2 | Owner signature; optional single `delegate`; Token-2022 permanent delegate |
| Fee | gasUsed × (baseFee + tip); base fee burned | 5,000 lamports/signature + priority fee (CU × price) + optional Jito tip |
| Ordering / expiry | Per-account nonce; stuck until replaced | Recent blockhash; expires after ~150 blocks |
| Block time / finality | ETH 12 s / ~12.8 min; Base ~2 s (L1-final later); BNB sub-second ⏳ | ~400 ms slots; finalized ~13 s today, faster with Alpenglow ⏳ |
| Pool & LP | V2 pair = ERC-20 LP; V3 = NFT positions; V4 = singleton + hooks | Pool state + 2 vault token accounts (PDA-owned) + LP mint; CLMM/DLMM positions |
| Price | Derived: reserves / `sqrtPriceX96` / last trade | Derived: vault reserves / curve state / bins / last trade |
| Burn | `_burn` lowers totalSupply; `0x…dEaD` does **not** | `Burn` instruction lowers supply |

**Five-command mental checklist:** *What is it?* (contract or mint + program) → *Who can change it?* (authorities/owner/extensions) → *Where are balances?* (holders, minus pools/curves/burns) → *Where is the money?* (pool quote reserve, LP ownership) → *Where did this number come from?* (chain vs indexer vs screener).
