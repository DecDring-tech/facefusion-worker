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
- A third holder, owned by a launchpad program and with no private key (a PDA), is the bonding curve — it should be **excluded** when you assess concentration.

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
