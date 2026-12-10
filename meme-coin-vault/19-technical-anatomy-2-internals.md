# 19 — Technical Anatomy of a Meme Coin · Part 2: Deep Internals

> 🟠→🔴 **Advanced to Expert.** Part 1 (19.1–19.12) explained what exists on-chain: the token, accounts, balances, pools and the numbers built from them.
> Part 2 opens the machinery: the exact ERC-20 and SPL/Token-2022 data structures, what "renounced" and "burned" mean at the byte level, launchpad and AMM program state,
> a swap instruction by instruction, tax tokens, proxies, source verification, event decoding, cross-chain copies and MEV ordering. It ends with the whole life of a meme coin traced protocol-step by protocol-step on Solana and EVM.
> Code is illustrative, read-only and simplified for teaching. Libraries, program layouts, fees and platform mechanics change, so anything marked ⏳ needs checking against current docs or on-chain state. **Not financial advice.**

**Contents**
| # | Topic | Level |
|---|---|---|
| 19.13 | The ERC-20 standard in full (functions, events, code) | 🟠 |
| 19.14 | SPL Token & Token-2022 in depth | 🟠→🔴 |
| 19.15 | Ownership, authorities & renouncing — technically | 🟠 |
| 19.16 | Burning technically: burn instructions vs dead addresses | 🟠 |
| 19.17 | Launchpad program internals: bonding-curve state & graduation | 🔴 |
| 19.18 | AMM pools technically: Uniswap V2/V3/V4, Raydium, PumpSwap, Meteora | 🔴 |
| 19.19 | Anatomy of a swap, instruction by instruction | 🔴 |
| 19.20 | Fee-on-transfer & tax-token mechanics | 🟠→🔴 |
| 19.21 | Proxies & upgradeable contracts | 🔴 |
| 19.22 | Verified source code & how to read it | 🟠→🔴 |
| 19.23 | Events, logs & how explorers decode them | 🔴 |
| 19.24 | Cross-chain & wrapped versions of a token | 🟠 |
| 19.25 | Transaction ordering & MEV at protocol level | 🔴 |
| 19.26 | The life of a meme coin at protocol level, start to finish | 🔴 |

**Before you start:** you should be comfortable with Part 1 (→ 19.3 mint/contract fields, → 19.6 how balances are stored, → 19.10 pools), plus → 10.1 Reading raw transactions and → 10.2 AMM math.

---

## 19.13 — The ERC-20 standard in full (functions, events, code)

**Level:** 🟠 Advanced

**What it is**
- ERC-20 is the interface standard (formalised as EIP-20, first proposed in 2015) that almost every fungible token on Ethereum, Base, BNB Chain, Arbitrum and other EVM chains implements. It is a *shape*, not a program: any contract exposing these functions and events is treated as a token by wallets, DEXs and explorers.
- The mandatory core is six functions: `totalSupply()`, `balanceOf(address)`, `transfer(address,uint256)`, `approve(address,uint256)`, `allowance(address,address)` and `transferFrom(address,address,uint256)`.
- Two events are mandatory: `Transfer(address indexed from, address indexed to, uint256 value)` and `Approval(address indexed owner, address indexed spender, uint256 value)`.
- `name()`, `symbol()` and `decimals()` are technically *optional* metadata in EIP-20, but every serious wallet and DEX expects them; OpenZeppelin puts them in `IERC20Metadata`.
- Each meme coin on EVM is its own deployed contract with its own storage. There is no shared "token program" like Solana's (→ 19.14), which is why every EVM token can hide custom behaviour.
- Under the hood, balances are a `mapping(address => uint256)` and allowances a `mapping(address => mapping(address => uint256))`; each entry lives at a storage slot derived by `keccak256(abi.encode(key, mappingSlot))` (→ 19.6).
- Minting and burning are *not* part of the interface. By convention a mint emits `Transfer(address(0), to, amount)` and a burn emits `Transfer(from, address(0), amount)`, which is how explorers recognise them.

```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

// The full EIP-20 interface plus the metadata extension.
interface IERC20 {
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);

    function totalSupply() external view returns (uint256);
    function balanceOf(address account) external view returns (uint256);
    function transfer(address to, uint256 value) external returns (bool);
    function allowance(address owner, address spender) external view returns (uint256);
    function approve(address spender, uint256 value) external returns (bool);
    function transferFrom(address from, address to, uint256 value) external returns (bool);
}

interface IERC20Metadata is IERC20 {
    function name() external view returns (string memory);
    function symbol() external view returns (string memory);
    function decimals() external view returns (uint8);
}
```

```solidity
// A deliberately minimal, honest meme token for teaching. No owner, no tax, no mint after deploy.
// In production, use audited OpenZeppelin ERC20 instead of hand-rolling.
contract ExampleFrog {
    string public constant name = "Example Frog";
    string public constant symbol = "XFROG";
    uint8 public constant decimals = 18;
    uint256 public totalSupply;
    mapping(address => uint256) public balanceOf;
    mapping(address => mapping(address => uint256)) public allowance;

    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);

    constructor() {
        totalSupply = 1_000_000_000 * 1e18;              // 1B tokens, 18 decimals
        balanceOf[msg.sender] = totalSupply;
        emit Transfer(address(0), msg.sender, totalSupply); // "mint" convention
    }

    function transfer(address to, uint256 value) external returns (bool) {
        _move(msg.sender, to, value);
        return true;
    }

    function approve(address spender, uint256 value) external returns (bool) {
        allowance[msg.sender][spender] = value;
        emit Approval(msg.sender, spender, value);
        return true;
    }

    function transferFrom(address from, address to, uint256 value) external returns (bool) {
        uint256 current = allowance[from][msg.sender];
        if (current != type(uint256).max) {               // "infinite approval" is not decremented
            require(current >= value, "allowance");
            allowance[from][msg.sender] = current - value;
        }
        _move(from, to, value);
        return true;
    }

    function _move(address from, address to, uint256 value) internal {
        require(balanceOf[from] >= value, "balance");
        balanceOf[from] -= value;
        balanceOf[to] += value;
        emit Transfer(from, to, value);
    }
}
```

**What it's used for**
- It lets any wallet show any token, any DEX pool any token, and any explorer index any token without custom code per coin.
- `approve` + `transferFrom` is the "pull payment" pattern every DEX router, aggregator, bridge and lending market relies on: you authorise a contract, then it pulls tokens in the same transaction as the swap.
- `Transfer` events are the raw material for holder lists, "token transfers" tabs, charts and tax software (→ 19.23).
- Knowing the standard precisely is how you spot when a meme contract *deviates* from it (hidden fees, blocked sells, fake balances).

**How to use it**
1. Open the token on Etherscan/Basescan/BscScan → **Contract → Read Contract** and call `totalSupply`, `decimals`, `balanceOf(yourAddress)` directly instead of trusting a website.
2. Divide raw outputs by `10**decimals` to get human units (→ 19.4); a balance of `1500000000000000000` with 18 decimals is 1.5 tokens.
3. Check your allowances with `allowance(you, router)` or a revoke tool (→ 2.9); anything at `2**256−1` (`115792089237316195423570985008687907853269984665640564039457584007913129639935`) is an "infinite" approval.
4. Call functions by selector if you want to work below the UI: `0xa9059cbb` transfer, `0x095ea7b3` approve, `0x23b872dd` transferFrom, `0x70a08231` balanceOf, `0x18160ddd` totalSupply, `0xdd62ed3e` allowance, `0x313ce567` decimals. Verify any selector yourself with `cast sig "transfer(address,uint256)"` (Foundry ⏳).
5. Read raw with a script when you need many tokens or automation:

```python
# Read-only ERC-20 reads via raw eth_call (web3.py v6/v7 style ⏳). RPC_URL is your own endpoint.
from web3 import Web3
w3 = Web3(Web3.HTTPProvider(RPC_URL))

def call_uint(token: str, selector: str, addr: str | None = None) -> int:
    data = selector + (addr.lower().removeprefix("0x").rjust(64, "0") if addr else "")
    raw = w3.eth.call({"to": Web3.to_checksum_address(token), "data": data})
    return int.from_bytes(raw, "big")

supply_raw = call_uint(TOKEN, "0x18160ddd")            # totalSupply()
dec = call_uint(TOKEN, "0x313ce567")                    # decimals()
bal_raw = call_uint(TOKEN, "0x70a08231", HOLDER)        # balanceOf(HOLDER)
print(supply_raw / 10**dec, bal_raw / 10**dec)
```

**Why it's good**
- A tiny, universal interface is why a token deployed five minutes ago is instantly tradable on Uniswap and visible in MetaMask.
- The standard is fully transparent: every state change that matters for a holder (balance, allowance) can be read directly from storage or functions.
- OpenZeppelin's reference `ERC20` is heavily audited; a meme coin that imports it unmodified inherits that safety for the core logic.
- Events give an append-only public audit trail that any indexer can replay.

**Why it's bad / risks / limitations**
- The interface says nothing about *what else* the contract does. `transfer` can legally contain taxes, blacklists, max-wallet rules or a revert-on-sell, and still be "ERC-20" from a wallet's point of view (→ 19.20, → 9.4).
- `balanceOf` is just a function; reflection tokens and malicious contracts compute it rather than store it, so it can disagree with the sum of `Transfer` events.
- The `approve` race condition: if you change an allowance from N to M, a spender who sees the pending transaction can spend N first and then M. Safer flows set to 0 first, or use permit-style signatures with nonces.
- Tokens sent directly to a contract that has no way to move them (including the token's own address) are stuck forever. ERC-20 has no "receiver hook" to reject them.
- Non-standard tokens exist: USDT on Ethereum famously does not return a `bool` from `transfer`, which is why integrators use OpenZeppelin `SafeERC20`. Meme coins copying odd templates can break routers in similar ways.
- Infinite approvals to a router or a malicious "claim" contract are the root of most drainer losses (→ 2.10).

**Expert notes**
- OpenZeppelin v5 funnels all balance changes through one hook, `_update(from, to, value)`, replacing v4's `_transfer`/`_beforeTokenTransfer`. When reading a v5-based meme token, *start with any override of `_update`* — that is where taxes and traps live.
- OpenZeppelin v5 reverts on transfers to `address(0)` (`ERC20InvalidReceiver`) and uses ERC-6093 custom errors (`ERC20InsufficientBalance`, `ERC20InsufficientAllowance`), which show up in failed-transaction traces.
- OpenZeppelin does not decrement an allowance of `type(uint256).max`; it also does not emit `Approval` on `transferFrom` in v5 (it did in v4). Indexers that reconstruct allowances from events need to know this.
- EIP-2612 `permit(owner, spender, value, deadline, v, r, s)` lets an off-chain signature set an allowance. Uniswap's Permit2 (`0x000000000022D473030F116dDEE9F6B43aC78BA3` on many EVM chains ⏳) generalises this. Both are why "just signing a message" can approve a drainer.
- Storage of a balance can be read without any function: slot = `keccak256(abi.encode(holder, BALANCES_SLOT))`. Forensics tools use this to detect contracts whose `balanceOf` lies about storage.
- `decimals` is purely presentational; the contract only ever deals in raw integers. 18 is the EVM default; a token with 9 decimals and 1e15 raw supply is still 1,000,000 tokens.
- ERC-777 and ERC-1363 add receiver/sender hooks on top of ERC-20 behaviour; hooks re-enter callers and caused real DeFi exploits (e.g. the 2020 imBTC/Uniswap V1 reentrancy). Meme coins rarely use them, which is good.
- Solidity 0.8+ has checked arithmetic, so the classic overflow bugs of 2018-era tokens (e.g. `batchOverflow`) are gone unless code uses `unchecked {}` blocks — note any you find.
- Gas cost per transfer is dominated by `SSTORE`s: writing to a fresh slot (new holder) costs far more than updating an existing non-zero balance, which is why first buys on L1 Ethereum are pricier.

**Worked example**
- *Hypothetical:* you hold `XFROG` and want to sell 10M tokens on Uniswap V2.
- Step 1 — your wallet sends `approve(router, 10_000_000e18)`; calldata = `0x095ea7b3` + router address padded to 32 bytes + `0x...` amount padded to 32 bytes; the contract emits `Approval(you, router, 1e25)`.
- Step 2 — you call the router's swap function; inside it the router calls `XFROG.transferFrom(you, pair, 1e25)`; your allowance drops to 0 and `Transfer(you, pair, 1e25)` is emitted.
- Step 3 — the pair sends WETH out (a WETH `Transfer(pair, router, …)`), and the router unwraps it to ETH for you (→ 19.19).
- If `XFROG` had overridden `_update` to revert whenever `to == pair` for non-whitelisted senders, Step 2 would fail with a revert — the "honeypot" outcome — and nothing about the ERC-20 interface would have warned you.

**Related:** → 4.1 Token standards · → 2.9 Approvals & revoking · → 19.6 How balances are stored · → 19.20 Fee-on-transfer · → 19.22 Reading verified code · → 19.23 Events & logs · → 10.8 Contract red flags

---

## 19.14 — SPL Token & Token-2022 in depth

**Level:** 🟠 Advanced → 🔴 Expert

**What it is**
- On Solana, tokens are *not* separate programs. One shared program — the **SPL Token program** (`TokenkegQfeZyiNwAJbNbGKPFXCWuBvf9Ss623VQ5DA`) — owns every classic token's data, and a meme coin is just a **mint account** that program manages.
- **Token-2022** (also called Token Extensions, `TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb`) is a newer, separate program with the same base layout plus optional **extensions** appended to the account data.
- A classic **mint account is 82 bytes**: `mint_authority` (COption<Pubkey>, 36 bytes = 4-byte tag + 32-byte key), `supply` (u64, 8), `decimals` (u8, 1), `is_initialized` (bool, 1), `freeze_authority` (COption<Pubkey>, 36).
- A classic **token account is 165 bytes**: `mint` (32), `owner` (32), `amount` (u64, 8), `delegate` (COption<Pubkey>, 36), `state` (u8: Uninitialized / Initialized / Frozen), `is_native` (COption<u64>, 12), `delegated_amount` (u64, 8), `close_authority` (COption<Pubkey>, 36).
- Every holder needs a token account per mint; the canonical one is the **Associated Token Account (ATA)**, a PDA of the ATA program (`ATokenGPvbdGVxr1b2hvZbsiqW5xWH25efTNsLJA8knL`) derived from seeds `[wallet, token_program_id, mint]`.
- Accounts must hold a **rent-exempt** lamport balance: about 0.00204 SOL for a 165-byte token account and about 0.00146 SOL for an 82-byte mint at current rent parameters ⏳. Closing the account returns it.
- Name, symbol and image are *not* in the mint. Classic tokens use a **Metaplex Token Metadata** account (program `metaqbxxUerdq28cj1RbAWkYQm3ybzjb6a8bt518x1s`, PDA seeds `["metadata", program_id, mint]`); Token-2022 can store metadata inside the mint via the `MetadataPointer` + `TokenMetadata` extensions (→ 19.5).
- Key SPL Token instructions (by index): `InitializeMint` 0, `InitializeAccount` 1, `Transfer` 3, `Approve` 4, `Revoke` 5, `SetAuthority` 6, `MintTo` 7, `Burn` 8, `CloseAccount` 9, `FreezeAccount` 10, `ThawAccount` 11, `TransferChecked` 12, `SyncNative` 17, `InitializeMint2` 20. Explorers decode these names for you.

```python
# Decode a classic SPL mint account by hand (read-only). Needs: requests, base58.
import base64, struct, requests, base58

def read_mint(rpc_url: str, mint: str) -> dict:
    r = requests.post(rpc_url, json={"jsonrpc": "2.0", "id": 1, "method": "getAccountInfo",
                                     "params": [mint, {"encoding": "base64"}]}).json()
    v = r["result"]["value"]
    raw = base64.b64decode(v["data"][0])
    tag_m, = struct.unpack_from("<I", raw, 0)            # COption tag: 0 = None, 1 = Some
    supply, = struct.unpack_from("<Q", raw, 36)
    tag_f, = struct.unpack_from("<I", raw, 46)
    return {
        "owner_program": v["owner"],                     # Tokenkeg... (SPL) or Tokenz... (Token-2022)
        "mint_authority": base58.b58encode(raw[4:36]).decode() if tag_m == 1 else None,
        "supply_raw": supply,
        "decimals": raw[44],
        "is_initialized": raw[45] == 1,
        "freeze_authority": base58.b58encode(raw[50:82]).decode() if tag_f == 1 else None,
        "has_extensions": len(raw) > 165,                # Token-2022 mints with extensions are longer
    }
```

**What it's used for**
- Verifying authorities and supply yourself instead of trusting RugCheck or a terminal badge (→ 17.6).
- Understanding why every new buyer pays a small rent deposit (the ATA creation), and why "holders" are really token accounts.
- Detecting Token-2022 extensions that change how a token behaves: transfer fees, transfer hooks, permanent delegates, default-frozen accounts (→ 17.19).
- Reading explorers precisely: "Create Associated Account", "Transfer Checked", "Set Authority", "Close Account" all map to the instructions above.

**How to use it**
1. Look up the mint on Solscan/SolanaFM; check the **owner program** first. `Tokenkeg…` = classic SPL; `Tokenz…` = Token-2022 and you must inspect extensions.
2. Read `mint_authority` and `freeze_authority`: for a meme coin, both should be empty ("None"/"disabled").
3. For Token-2022, open the explorer's extensions panel, or use `spl-token display <MINT>` from the CLI ⏳, and list every extension and its authority.
4. Derive a wallet's ATA yourself to confirm you are looking at the canonical account:

```python
# Derive an ATA and the Metaplex metadata PDA (solders library ⏳).
from solders.pubkey import Pubkey
ATA_PROGRAM = Pubkey.from_string("ATokenGPvbdGVxr1b2hvZbsiqW5xWH25efTNsLJA8knL")
TOKEN_PROGRAM = Pubkey.from_string("TokenkegQfeZyiNwAJbNbGKPFXCWuBvf9Ss623VQ5DA")
METADATA_PROGRAM = Pubkey.from_string("metaqbxxUerdq28cj1RbAWkYQm3ybzjb6a8bt518x1s")

def ata(wallet: Pubkey, mint: Pubkey, token_program: Pubkey = TOKEN_PROGRAM) -> Pubkey:
    return Pubkey.find_program_address([bytes(wallet), bytes(token_program), bytes(mint)], ATA_PROGRAM)[0]

def metadata_pda(mint: Pubkey) -> Pubkey:
    return Pubkey.find_program_address([b"metadata", bytes(METADATA_PROGRAM), bytes(mint)], METADATA_PROGRAM)[0]
```

5. Use `getTokenLargestAccounts` (top 20 token accounts) and then resolve each account's `owner` field — the top "holder" is often a pool vault or bonding-curve PDA, not a person.
6. To find all holders, use `getProgramAccounts` on the token program filtered by `dataSize: 165` and a `memcmp` at offset 0 equal to the mint (heavy; most public RPCs restrict it ⏳).

**Why it's good**
- One shared, audited program means a classic SPL meme coin *cannot* contain hidden transfer logic: there is no per-token code to hide a honeypot in.
- Authorities are explicit, typed fields, so "can the dev mint more?" has a yes/no answer readable in one RPC call.
- Rent deposits are refundable, and closing empty token accounts is a normal, verifiable operation.
- Token-2022 extensions are *declared in data*, so even "dangerous" features are discoverable before you buy.

**Why it's bad / risks / limitations**
- Freeze authority on a classic mint lets the holder of that key freeze any token account of that mint — effectively a honeypot switch if not revoked.
- Token-2022 reintroduces programmable risk: `TransferHook` calls an arbitrary program on every transfer, `PermanentDelegate` can move or burn anyone's balance, `DefaultAccountState` can make new accounts start frozen, `TransferFeeConfig` can tax transfers.
- Not every DEX, wallet or tool supports every Token-2022 extension; some pools refuse them, which can trap liquidity or make sells fail at the router.
- Token accounts not created as ATAs (random keypair accounts) are legal and can confuse holder counts and forensic clustering.
- Supply is a u64: maximum raw supply ≈ 1.8 × 10¹⁹. With 9 decimals that caps at ~18.4 billion whole tokens, which is why huge-supply meme coins on Solana usually use 5–6 decimals.

**Expert notes**
- Token-2022 layout: the 82-byte base mint is padded with zeros to 165 bytes, then byte 165 is the **AccountType** (1 = Mint, 2 = Account), then extensions follow as **TLV** entries (u16 type, u16 length, value). Padding makes mints and accounts distinguishable at the same offset.
- Extension type numbers in the spl-token-2022 source include: 1 `TransferFeeConfig`, 3 `MintCloseAuthority`, 6 `DefaultAccountState`, 7 `ImmutableOwner`, 9 `NonTransferable`, 12 `PermanentDelegate`, 14 `TransferHook`, 18 `MetadataPointer`, 19 `TokenMetadata`. Newer ones (e.g. `ScaledUiAmount`, `Pausable`) were added later ⏳ — check the current enum before hard-coding.
- `Transfer` (index 3) does not carry decimals or the mint; `TransferChecked` (12) does, and Token-2022 requires the checked variant for mints with features like transfer fees so that the fee can be validated ⏳.
- ATAs created by the ATA program in Token-2022 get the `ImmutableOwner` extension automatically, which stops an attacker re-assigning ownership of a canonical account.
- `CloseAccount` requires a zero token balance (for non-native accounts) and sends the rent lamports to a destination; "rent reclaim" tools batch this for dust tokens after you burn the dust.
- Wrapped SOL (`So11111111111111111111111111111111111111112`) is an SPL mint whose token accounts have `is_native` set; you deposit lamports and call `SyncNative`, then close the account to unwrap.
- `MintCloseAuthority` (Token-2022) allows closing a mint with zero supply and potentially re-creating an account at the same address with different settings — a rare but real confusion vector ⏳.
- pump.fun coins historically were classic SPL with 6 decimals and Metaplex metadata; platforms change token programs over time (reports of Token-2022 creation paths on some launchpads in 2025 ⏳), so always check the mint's owner rather than assuming.
- `getTokenLargestAccounts` returns token *accounts*, not wallets: two accounts can belong to one owner, and the owner can itself be a PDA — resolve before calling something "a whale".

**Worked example**
- *Hypothetical:* RugCheck says a new coin is "safe", but you decode it yourself with `read_mint()`.
- Output: `owner_program = TokenzQd…`, `mint_authority = None`, `freeze_authority = None`, `decimals = 6`, `supply_raw = 1_000_000_000_000_000` (1B tokens), `has_extensions = True`.
- You parse the TLV after byte 166 and find type 12 (`PermanentDelegate`) pointing to a key that also funded the deployer.
- That delegate can call `TransferChecked` or `Burn` from *your* token account without your signature. Authorities "revoked" or not, the coin is effectively rug-able at the protocol level.
- Contrast: a classic SPL mint with both authorities `None` and 82-byte data has no such escape hatch — its risks are in holders and liquidity, not in the token itself.

**Related:** → 4.1 Token standards · → 4.11 Mint & freeze authority · → 17.6 Verifying authorities · → 17.19 Token-2022 risks · → 19.3 Mint fields · → 19.5 Metadata · → 19.6 Token accounts/ATAs · → 19.15 Authorities · → 19.20 Transfer fees

---

## 19.15 — Ownership, authorities & renouncing — technically

**Level:** 🟠 Advanced

**What it is**
- "Renounced" means some privileged control has been set to an address nobody controls (EVM) or to *None* (Solana). The crucial question is always: **which** control, and is it the only one?
- On EVM, ownership is a convention, not part of ERC-20. Most tokens use OpenZeppelin `Ownable`: an `_owner` state variable, an `owner()` getter, an `onlyOwner` modifier, `transferOwnership(newOwner)` and `renounceOwnership()` which sets `_owner = address(0)` and emits `OwnershipTransferred(oldOwner, address(0))`.
- Renouncing `Ownable` disables only functions guarded by `onlyOwner`. Other privilege systems in the same contract — `AccessControl` roles, hard-coded addresses, a separate `_dev` variable, a proxy admin — are untouched.
- On Solana, a classic mint has two authorities: **mint authority** and **freeze authority**, changed with `SetAuthority` (instruction 6) and `AuthorityType::MintTokens` / `FreezeAccount`. Setting the new authority to `None` is irreversible.
- Solana token accounts also have authorities (`AccountOwner`, `CloseAccount`), and Token-2022 adds many more: transfer-fee config authority, withdraw-withheld authority, permanent delegate, transfer-hook authority, metadata-pointer and metadata update authorities, mint-close authority, pause authority ⏳.
- Separately, **metadata** has its own authority: Metaplex `update_authority` plus an `is_mutable` flag. A coin can have mint/freeze revoked but still let the dev change its name, image and URI.
- Programs themselves (launchpads, AMMs, transfer-hook programs) have an **upgrade authority** under Solana's BPF Upgradeable Loader; that is a different layer from the token's authorities (→ 19.21).

```solidity
// What OpenZeppelin's Ownable boils down to (v5, simplified)
abstract contract OwnableSketch {
    address private _owner;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);

    constructor(address initialOwner) { _transferOwnership(initialOwner); }
    modifier onlyOwner() { require(msg.sender == _owner, "not owner"); _; }
    function owner() public view returns (address) { return _owner; }
    function renounceOwnership() public onlyOwner { _transferOwnership(address(0)); }
    function transferOwnership(address n) public onlyOwner { require(n != address(0)); _transferOwnership(n); }
    function _transferOwnership(address n) internal {
        address old = _owner; _owner = n; emit OwnershipTransferred(old, n);
    }
}
```

**What it's used for**
- Deciding whether the deployer can still change supply, fees, trading status, blacklists, metadata or code after you buy.
- Separating *real* renounces from cosmetic ones that a scanner reports as "renounced" because `owner()` returns zero.
- Understanding why bridged or stablecoin mints legitimately keep authorities (→ 19.24) while meme coins should not.

**How to use it**
1. **EVM:** on Read Contract, call `owner()`. Then search the verified source for every modifier and `require(msg.sender == …)` check — `onlyOwner` is only one of them.
2. Look for `AccessControl` (`hasRole`, `grantRole`, `DEFAULT_ADMIN_ROLE`). Renouncing ownership does nothing to roles; check `getRoleMember`/`RoleGranted` events.
3. Search for hard-coded privileged addresses: `_taxWallet`, `marketingWallet`, `_dev`, `teamWallet`, or modifiers like `onlyDev`. If a function checks `msg.sender == _taxWallet`, renouncing `Ownable` leaves that power with the tax wallet.
4. Check whether the token is a proxy (→ 19.21). If so, the **proxy admin** can replace all the code regardless of `owner()`.
5. Confirm the renounce on-chain: find the `OwnershipTransferred(…, 0x0000…0000)` event and the transaction that emitted it, not just a website claim.
6. **Solana:** read the mint (→ 19.14 code). `mint_authority` and `freeze_authority` must be `None`; on Token-2022 also list each extension authority.
7. Read the metadata account: `update_authority` and `is_mutable`. If mutable, the dev can rename the token or swap its image/URI (common in impersonation scams).
8. On both chains, remember that LP control is a separate question (→ 19.16 and → 17.7).

**Why it's good**
- A genuinely renounced, immutable contract or a mint with all authorities `None` removes whole classes of rug: no new supply, no freezing, no fee changes.
- Solana's typed authority fields make verification fast and unambiguous for classic SPL tokens.
- On EVM, the `OwnershipTransferred` event gives a timestamped public record of exactly when control was given up.

**Why it's bad / risks / limitations**
- **Fake renounce** patterns: a second owner variable (`_realOwner`) checked in a custom modifier; ownership renounced *after* setting a malicious tax wallet that keeps its own privileges; a function that lets any address in an `_isAdmin` mapping act as owner.
- Renouncing is permanent, so honest projects that renounce lose the ability to fix bugs; some "non-renounced" contracts are legitimate (e.g. a CTO that needs to update metadata), which makes the signal context-dependent.
- A token can be renounced while its liquidity is fully unlocked; the dev can still pull the pool (→ 9.2).
- Renounced ≠ no dev supply. Most "renounced" rugs are simply dumps of tokens the deployer already holds.
- Scanners vary in what they check; a "renounced ✅" badge may only mean `owner() == 0`.

**Expert notes**
- `Ownable2Step` adds `pendingOwner` and `acceptOwnership()`; a "renounce" via transfer to a contract that can later call `acceptOwnership` is not a renounce. Check `pendingOwner()` is zero.
- Ownership can be transferred to a contract (a timelock, multisig or "locker") instead of `0x0`. That is not renounced: read the receiving contract's code to see who controls it.
- Some contracts implement `renounceOwnership()` but override `owner()` to return `address(0)` while keeping the real owner elsewhere. Read storage slots directly (`cast storage`) if anything looks odd.
- `tx.origin` checks in transfer logic (e.g. `if (tx.origin == _deployer) skip fees`) survive renouncing and can give the deployer tax-free sells.
- Solana `SetAuthority` to `None` emits no event, but the instruction is visible in the transaction; explorers label it "Set Authority". pump.fun-style launches revoke mint authority inside the create transaction itself (→ 19.17).
- Metaplex `is_mutable = false` is permanent; `update_authority` can still exist but can no longer change data. Token-2022 `TokenMetadata` uses an `update_authority` that can be set to `None`.
- On Solana, freeze authority is checked by the token program on every `Transfer`: a frozen account's `state` byte is 2 and *any* outbound transfer fails, including sells to a pool.
- For Token-2022 transfer-fee mints, a fee change takes effect only after a two-epoch delay (the "newer" fee config waits) ⏳ — a small built-in protection that EVM tax tokens lack.
- Launchpad program upgrade authorities matter too: if the program that controls a bonding curve is upgradeable by a single key, the curve's safety ultimately depends on that key (→ 19.21).

**Worked example**
- *Hypothetical EVM token:* scanner shows "Ownership renounced ✅".
- You open the source and find `modifier onlyTaxWallet { require(msg.sender == _taxWallet); _; }` guarding `setFees(uint256 buy, uint256 sell)` with no upper bound.
- `_taxWallet` was set in the constructor to the deployer's second wallet; renouncing `Ownable` did not touch it.
- So the deployer can still raise sell tax to 99% at any moment — a delayed honeypot. The scanner's "renounced" badge was technically true and practically meaningless.
- *Solana contrast:* a classic SPL mint shows `mint_authority: None`, `freeze_authority: None`, metadata `is_mutable: false`. There is no hidden second authority because the token program has no per-token code; remaining risk lives in holder distribution and LP (→ 17.9, → 17.7).

**Related:** → 4.11 Mint/freeze authority & renouncing · → 17.6 Verifying authorities yourself · → 17.18 EVM contract red flags · → 17.25 Fake renounces · → 19.14 SPL & Token-2022 · → 19.21 Proxies · → 19.22 Reading code

---

## 19.16 — Burning technically: burn instructions vs dead addresses

**Level:** 🟠 Advanced

**What it is**
- "Burning" means making tokens permanently unspendable. There are two technically different ways: **destroying** them (supply decreases) or **parking** them at an address nobody controls (supply unchanged).
- **EVM true burn:** the contract's `_burn(account, amount)` subtracts from the balance *and* from `totalSupply`, emitting `Transfer(account, address(0), amount)`. It needs the contract to expose a burn function (e.g. OpenZeppelin `ERC20Burnable.burn()`).
- **EVM dead-address burn:** a normal `transfer` to `0x000000000000000000000000000000000000dEaD` (or another unowned address). Balance moves, `totalSupply` stays the same, and the tokens still count in every supply figure unless the data site subtracts them.
- Sending to `address(0)` via `transfer` is blocked by OpenZeppelin-based tokens (`ERC20InvalidReceiver`), which is why "dead" addresses became the convention.
- **Solana true burn:** the SPL `Burn`/`BurnChecked` instruction (index 8/15) reduces both the token account's `amount` and the mint's `supply`. Explorers label it "Burn".
- **Solana parking:** sending tokens to an address with no known private key (people use the incinerator address `1nc1nerator11111111111111111111111111111111`) leaves supply unchanged; a true `Burn` is cleaner and verifiable.
- **LP burning** applies the same idea to liquidity-provider tokens: destroying or parking the LP tokens means nobody can call `removeLiquidity` to withdraw the pool's reserves (→ 4.10).
- On Uniswap V3/V4 and other concentrated-liquidity AMMs, positions are not fungible LP tokens. A V3 position is an ERC-721 NFT; "burning" it usually means transferring the NFT to a dead address or a permanent locker contract.

**What it's used for**
- Supply reduction for signalling ("dev burned 10% of supply") or deflationary token design.
- Permanently locking pool liquidity so the deployer cannot rug it — the most common legitimate use for meme coins.
- Removing dust: on Solana you burn leftover tokens so you can `CloseAccount` and reclaim rent.
- Launchpads burn or permanently lock the graduation LP as part of their trust model (→ 19.17).

**How to use it**
1. For a supply burn claim on EVM, compare `totalSupply()` before and after the claimed transaction. True burn: it falls. Dead-address burn: it does not, but `balanceOf(0x…dEaD)` rises.
2. Search the token's transfers for `to = 0x000…000` (true burns) and `to = 0x…dEaD` (parking). Sum both if you want "effectively burned".
3. For an LP burn on Uniswap V2-style pools, open the **pair** contract (the LP token), check its `totalSupply()` and the top holders. If ~100% of LP tokens sit at `0x0`/`0x…dEaD`, the liquidity is permanently locked (except the tiny `MINIMUM_LIQUIDITY` that is always at `0x0`).
4. For V3 positions, find the position NFT ID (from the `IncreaseLiquidity`/`Transfer` events of the NonfungiblePositionManager) and check `ownerOf(tokenId)`: dead address, locker contract, or a person?
5. On Solana, open the transaction and look for a `Burn`/`BurnChecked` instruction on the right mint; confirm the mint's `supply` dropped by the same raw amount.
6. For Solana LP, check the pool's **LP mint**: its supply and who holds it. Burned LP shows a `Burn` on the LP mint; Meteora-style pools may use permanent lock mechanisms instead of burns ⏳.

```python
# "Effectively burned" share for an EVM token (read-only, reuses call_uint() from 19.13)
DEAD = "0x000000000000000000000000000000000000dEaD"
ZERO = "0x0000000000000000000000000000000000000000"
supply = call_uint(TOKEN, "0x18160ddd")
parked = call_uint(TOKEN, "0x70a08231", DEAD) + call_uint(TOKEN, "0x70a08231", ZERO)
print(f"parked at dead/zero: {parked / supply:.2%} of current totalSupply")
# Note: true burns already reduced totalSupply, so they do not appear in `parked`.
```

**Why it's good**
- A true burn is cryptographically final and leaves a clean on-chain record (event + supply change).
- A fully burned V2 LP means the pool's reserves can only leave through swaps, never through a withdrawal by the deployer.
- Burns are easy for anyone to verify with one or two reads, no trust in the dev required.

**Why it's bad / risks / limitations**
- A dead-address "burn" is only as good as the assumption that nobody holds that key; vanity "dead-looking" addresses (e.g. `0x…dEaD` look-alikes) can be ordinary wallets the dev controls. Check the exact address.
- LP burned ≠ safe. The dev can still dump a large token bag into the pool and drain the *other* side through swaps — the economic effect is similar to a rug (→ 9.3).
- Partial LP burns (e.g. 90% burned, 10% held) still let the holder withdraw a meaningful slice; scanners round these differently.
- On V3, a dead-address NFT means the accumulated swap fees are also locked forever; on lockers, a fee-claim right usually remains with someone — read the locker.
- "Burning supply" on a token whose contract can still mint (EVM owner mint, Solana mint authority present) is theatre: new supply can replace it.
- Tax tokens can still become honeypots after an LP burn, because the trap is in the token's transfer logic, not in the pool.

**Expert notes**
- Uniswap V2 always mints `MINIMUM_LIQUIDITY = 1000` raw LP units to `address(0)` on the first deposit, so every V2 pair shows a tiny "burn". Don't count it as the dev's burn.
- V2 LP tokens (`UniswapV2ERC20`) do not block transfers to `address(0)`, so LP can be sent to zero or to `0x…dEaD`; both are permanent.
- V3's `NonfungiblePositionManager.burn(tokenId)` only works on positions with zero liquidity and no owed tokens; so a "burned" *live* V3 position is always a transfer of the NFT, never a call to `burn()`.
- Uniswap V4 positions are also tracked by a position manager NFT ⏳; the same "who owns the position" question applies, and V4 hooks may add custom withdrawal logic — read the hook.
- On Solana, burning reduces `supply` in the mint, so market-cap tools that read `supply` automatically reflect it; on EVM many sites read `totalSupply()` and will *not* subtract dead-address balances unless configured.
- Buyback-and-burn (protocol revenue used to buy tokens then burn them) is a real mechanism; check the burns actually occur on-chain and in the stated size.
- Some lockers support "lock forever" with a far-future unlock timestamp rather than a burn; read the lock's `unlockDate` and whether the owner can extend or migrate it (→ 17.25).
- pump.fun's historic Raydium migrations burned the LP tokens; for PumpSwap-era graduations, check the pool's LP mint holders rather than assuming the mechanism ⏳.

**Worked example**
- *Hypothetical:* a Base token claims "50% supply burned, LP burned".
- `totalSupply()` = 1,000,000,000e18 and `balanceOf(0x…dEaD)` = 500,000,000e18 → it was a dead-address park, not a true burn; DexScreener's FDV still counts it unless the site subtracts it.
- The V2 pair's LP `totalSupply()` ≈ 31,622.78e18 (= √(400M tokens × 2.5 ETH) for the seed), of which everything except the 1000 raw `MINIMUM_LIQUIDITY` units at `0x0` sits at `0x…dEaD` → LP is genuinely burned.
- But the deployer still holds 20% of the circulating tokens in three wallets. Burned LP stops a pool withdrawal; it does nothing to stop those wallets selling into the pool.
- Net reading: supply claim was cosmetic, LP claim was real, and the remaining risk is concentration (→ 17.9).

**Related:** → 4.10 LP burning & locking · → 17.7 Burned vs locked vs unlocked LP · → 17.25 Fake locks · → 19.10 LP tokens · → 19.11 Supply & FDV maths · → 19.18 AMM pools

---

## 19.17 — Launchpad program internals: bonding-curve state & graduation

**Level:** 🔴 Expert

**What it is**
- A launchpad like pump.fun is an on-chain **program** that creates the mint, holds the tradable supply in a program-controlled account, prices every trade with a formula (the **bonding curve**), and at a threshold moves liquidity into an AMM pool (**graduation/migration**).
- The pump.fun program (`6EF8rrecthR5Dkzon8Nwu78hRvfCKubJ14M5uBEwF6P`) is an Anchor program; every account it owns begins with an 8-byte Anchor **discriminator** that identifies the account type.
- Each coin has a **bonding-curve account** (a PDA, seeds `["bonding-curve", mint]`) storing the curve state. As documented in the public IDL, fields include `virtual_token_reserves`, `virtual_sol_reserves`, `real_token_reserves`, `real_sol_reserves`, `token_total_supply` (all u64), `complete` (bool), and in later versions a `creator` pubkey ⏳.
- The tokens for sale live in the **associated bonding curve** — the ATA of the bonding-curve PDA for that mint. Real SOL paid by buyers sits as lamports in the bonding-curve account itself.
- A singleton **Global** account stores platform parameters: initial virtual reserves, initial real token reserves, total supply, fee basis points, fee recipient(s), and an authority ⏳.
- Core instructions (IDL names): `create` (new coin), `buy(amount, max_sol_cost)`, `sell(amount, min_sol_output)`, and a migration instruction used at graduation; newer versions add creator-fee collection ⏳.
- Program **events** (Anchor `emit!`/`emit_cpi!`) such as `CreateEvent`, `TradeEvent` and `CompleteEvent` broadcast each step; terminals build live feeds from these (→ 19.23).
- EVM launchpads (Four.meme on BNB, Base launchers such as Clanker or Zora) follow the same idea in Solidity: a factory deploys the token, a manager contract holds supply and prices trades or seeds a concentrated-liquidity position, and then hands off to PancakeSwap/Uniswap ⏳.

```python
# Read a pump.fun-style bonding-curve account (layout per the public IDL — verify before relying on it ⏳)
import base64, struct, requests
from solders.pubkey import Pubkey
PUMP = Pubkey.from_string("6EF8rrecthR5Dkzon8Nwu78hRvfCKubJ14M5uBEwF6P")

def curve_state(rpc_url: str, mint: str) -> dict:
    pda = Pubkey.find_program_address([b"bonding-curve", bytes(Pubkey.from_string(mint))], PUMP)[0]
    r = requests.post(rpc_url, json={"jsonrpc": "2.0", "id": 1, "method": "getAccountInfo",
                                     "params": [str(pda), {"encoding": "base64"}]}).json()
    raw = base64.b64decode(r["result"]["value"]["data"][0])
    vtok, vsol, rtok, rsol, total = struct.unpack_from("<5Q", raw, 8)   # skip 8-byte discriminator
    complete = raw[48] == 1
    price_sol = (vsol / 1e9) / (vtok / 1e6)        # SOL per token (SOL 9 dp, token 6 dp)
    return {"virtual_tokens": vtok, "virtual_sol": vsol, "real_tokens": rtok, "real_sol": rsol,
            "total_supply": total, "complete": complete, "price_sol": price_sol,
            "mcap_sol": price_sol * total / 1e6}
```

**What it's used for**
- Reading the *true* state of a curve coin instead of a terminal's progress bar: real SOL raised, tokens left, exact price, whether it has completed.
- Computing exact fills for a buy/sell (constant product on virtual reserves, → 10.3) and therefore slippage and sniper advantage.
- Detecting graduation the instant it happens (the `complete` flag flips / `CompleteEvent` fires) and finding the destination pool.
- Distinguishing coins created by the real launchpad program from copycat programs or fake "pump" mints.

**How to use it**
1. Confirm the creating program: in the creation transaction, the outer instruction must be the launchpad's program ID. A mint ending in "pump" is a vanity convention, not proof ⏳.
2. Derive the bonding-curve PDA from the mint and read it (code above). If the account doesn't exist, the coin was not created by that program.
3. Progress ≈ `1 − real_token_reserves / initial_real_token_reserves` (historically 793.1M tokens for sale on pump.fun ⏳). SOL raised = `real_sol_reserves / 1e9`.
4. Simulate a buy: `tokens_out = vtok − (vsol·vtok)/(vsol + sol_in_after_fee)` in raw units, then compare with the `amount` and `max_sol_cost` slippage bounds the instruction will enforce.
5. Watch for `complete == True`: buys and sells on the curve now fail, and liquidity moves to the AMM. Find the new pool via the migration transaction's accounts.
6. On EVM launchpads, read the manager contract's per-token struct (sold amount, raised amount, launch status) on the explorer's Read tab, and check whether token transfers are restricted before launch ⏳.

**Why it's good**
- The curve is deterministic and public: every participant can compute the price and remaining supply from on-chain state.
- No individual owns the curve's liquidity; the dev cannot withdraw SOL from the curve, and mint authority is revoked at creation, so classic "pull LP" or "mint more" rugs are impossible during the curve phase.
- Standardised templates (fixed 1B supply, same decimals, same parameters) make every coin comparable and scannable.
- Graduation is automated by code, not by a dev's goodwill.

**Why it's bad / risks / limitations**
- The steep early part of the curve plus atomic bundles lets insiders take a large share of supply in the creation slot (→ 9.6, → 17.10). The program does not stop one person using many wallets.
- Platform parameters (fees, virtual reserves, graduation thresholds, creator fees, destination AMM) have changed repeatedly; code or heuristics written for one version silently break ⏳.
- Program upgrade authority means the platform itself can change rules; users trust the platform's key management and incentives (→ 9.14).
- Account layouts can grow (e.g. new fields appended), so parsers that hard-code sizes can misread state ⏳.
- Copycat launchpads exist; a lookalike program with a modified curve or withdraw function is a real risk.

**Expert notes**
- With the historically documented parameters (30 virtual SOL, 1.073B virtual tokens, 793.1M sellable), the curve completes at ≈ 85 real SOL and an implied ≈ 411 SOL market cap (→ 10.3 for the derivation) ⏳.
- At creation, the program creates the mint with a program PDA as mint authority, mints the full supply to the bonding-curve ATA, then revokes mint authority, all in one transaction — so "mint authority: none" is set from block one.
- Price is computed on *virtual* reserves; real reserves only track what can actually leave. That is why market cap on the curve exceeds the real SOL deposited by ~5×.
- The `complete` flag is set when real token reserves hit zero; the final buy is usually capped at whatever tokens remain, refunding the excess SOL implicitly by charging less ⏳.
- Historically, pump.fun graduations went to Raydium AMM v4 with a migration fee (reported as ~6 SOL) and an LP burn; since March 2025 they go to pump.fun's own **PumpSwap** AMM with no migration fee ⏳.
- Other launchpads share the pattern with different engines: Raydium **LaunchLab** (used by LetsBonk) graduating to Raydium pools, Meteora **Dynamic Bonding Curve** (used by launchpads such as Believe) graduating to Meteora DAMM pools, Four.meme graduating to PancakeSwap ⏳.
- Base launchers like Clanker skip the curve: they deploy the token and immediately add a single-sided Uniswap V3/V4 position above the current price and lock the position NFT, so the "curve" is the concentrated-liquidity range itself ⏳.
- `TradeEvent` data (mint, SOL amount, token amount, is_buy, user, timestamp, post-trade virtual reserves ⏳) lets you rebuild the whole curve history without replaying every account.
- Creator-fee mechanisms (introduced in 2025 ⏳) route a slice of trading fees to a creator vault PDA; dev wallets claiming from that vault are visible on-chain and are part of dev-behaviour analysis (→ 4.15).

**Worked example**
- *Hypothetical read using historical parameters:* `curve_state()` returns `virtual_sol = 55_000_000_000` (55 SOL) and `virtual_tokens = 585_272_727_272_727`.
- Price = 55 / 585,272,727 ≈ 9.40 × 10⁻⁸ SOL per token → market cap ≈ 94 SOL. Real SOL raised ≈ 55 − 30 = 25 SOL.
- Tokens sold so far ≈ 1,073M − 585.3M ≈ 487.7M, so progress ≈ 487.7 / 793.1 ≈ 61%.
- A 2 SOL buy (fees ignored) gives `585,272,727 − (55 × 585,272,727) / 57 ≈ 20.5M` tokens; the same buy at 30 virtual SOL would have given ~67M. Early slots are worth over 3× more tokens per SOL here.
- When `complete` flips to true, your next buy on the curve fails; you must route through the AMM pool created by the migration transaction (→ 19.26).

**Related:** → 4.5 pump.fun & bonding curves · → 4.6 Graduation · → 4.7 Other launchpads · → 8.9 Trading the curve · → 10.3 Bonding curve math · → 17.17 Launchpad rug patterns · → 18.10 Graduation dynamics · → 19.26 Full lifecycle

---

## 19.18 — AMM pools technically: Uniswap V2/V3/V4, Raydium, PumpSwap, Meteora

**Level:** 🔴 Expert

**What it is**
- An AMM pool is a contract/program holding two token reserves and a pricing rule. Part 1 covered the concept (→ 19.10); here are the data structures and entry points of the pools meme coins actually trade in.
- **Uniswap V2:** one `UniswapV2Pair` contract per pair, created by the factory with `CREATE2`, so the pair address is deterministic from `(factory, token0, token1)`. It stores `reserve0`, `reserve1` (uint112) and `blockTimestampLast` (uint32) in one slot, and is itself the ERC-20 LP token.
- V2 core functions are `mint(to)` (add liquidity), `burn(to)` (remove), `swap(amount0Out, amount1Out, to, data)`, `skim(to)` and `sync()`. It uses an "optimistic" design: tokens are sent to the pair *first*, then `swap` checks the constant-product invariant with fees applied.
- **Uniswap V3:** concentrated liquidity. Price is stored as `sqrtPriceX96` (√price × 2⁹⁶) in `slot0` with the current `tick`; liquidity `L` is active only within ranges; positions are ERC-721 NFTs from the NonfungiblePositionManager; fee tiers 0.01%/0.05%/0.3%/1%.
- **Uniswap V4** (live since early 2025 ⏳): a singleton `PoolManager` holds every pool; a pool is identified by a `PoolKey` (currency0, currency1, fee, tickSpacing, hooks); it uses flash accounting (net balances settled at the end) and supports native ETH and **hooks** — external contracts called before/after swaps and liquidity changes.
- **Raydium** (Solana): AMM v4 (legacy constant product, originally tied to an OpenBook market), **CPMM** (constant product without an order book, supports Token-2022), and **CLMM** (concentrated liquidity) ⏳.
- **PumpSwap** (Solana): pump.fun's constant-product AMM used for graduated coins since March 2025, with fees split between LPs, protocol and (since 2025) coin creators ⏳.
- **Meteora** (Solana): **DLMM** (liquidity in discrete price bins with dynamic fees), **DAMM v1/v2** (dynamic constant-product pools, often used for launchpad graduations) and **DBC** (bonding curves) ⏳.
- On Solana, a pool is a state account plus **vault** token accounts owned by a pool-authority PDA; "reserves" are those vault balances (minus any fees the program tracks separately).

```solidity
// Uniswap V2 pricing (UniswapV2Library.getAmountOut) — the exact maths behind every V2 quote
function getAmountOut(uint amountIn, uint reserveIn, uint reserveOut) internal pure returns (uint amountOut) {
    require(amountIn > 0, 'UniswapV2Library: INSUFFICIENT_INPUT_AMOUNT');
    require(reserveIn > 0 && reserveOut > 0, 'UniswapV2Library: INSUFFICIENT_LIQUIDITY');
    uint amountInWithFee = amountIn.mul(997);                 // 0.3% fee stays in the pool
    uint numerator = amountInWithFee.mul(reserveOut);
    uint denominator = reserveIn.mul(1000).add(amountInWithFee);
    amountOut = numerator / denominator;
}
// Inside UniswapV2Pair.swap the invariant check is (simplified):
//   balance0Adjusted = balance0 * 1000 - amount0In * 3
//   balance1Adjusted = balance1 * 1000 - amount1In * 3
//   require(balance0Adjusted * balance1Adjusted >= reserve0 * reserve1 * 1000**2, 'UniswapV2: K');
```

```python
# Price from a Uniswap V3 pool's slot0 (read-only)
def v3_price(sqrt_price_x96: int, dec0: int, dec1: int) -> float:
    raw = (sqrt_price_x96 / 2**96) ** 2          # token1 per token0 in raw units
    return raw * 10 ** (dec0 - dec1)             # human units: token1 per 1 token0

# V2 equivalent: price of token0 in token1 = (reserve1 / 10**dec1) / (reserve0 / 10**dec0)
```

**What it's used for**
- Computing exact quotes, price impact and how much the pool can absorb before your sell moves price 10%, 30%, 50% (→ 10.4, → 18.29).
- Knowing *which* pool type a meme coin trades in, because LP risk, fee capture and rug mechanics differ completely between V2 LP tokens, V3 NFTs, V4 hooks and Solana pool PDAs.
- Spotting when "liquidity" on a screener is mostly out-of-range concentrated liquidity that won't help your fill.
- Understanding graduation destinations and why some pools are safe from LP withdrawal (burned/locked) and others not.

**How to use it**
1. Identify the pool address on DexScreener/GeckoTerminal and open it on an explorer; note the program/contract (Uniswap V2 pair, V3 pool, V4 PoolManager + pool ID, Raydium CPMM, PumpSwap, Meteora DLMM…).
2. V2: call `getReserves()` and `token0()`/`token1()`; compute price and run `getAmountOut` for your size. Remember token0 is the lower address, so "reserve0" may be WETH or the meme coin.
3. V3: call `slot0()` for `sqrtPriceX96` and `tick`, and `liquidity()` for active L; use `v3_price()`. For depth, you need tick data (`ticks(i)`), not just the headline TVL.
4. V4: pools live inside the PoolManager; read state via the StateView/lens helpers or an indexer ⏳, and **always** inspect the hooks address in the `PoolKey` — zero means no hooks.
5. Solana: open the pool account on Solscan, find the two vault token accounts, read their balances, and identify the LP mint (if any) and who holds it.
6. Check LP control: V2 LP token holders; V3/V4 position NFT owner; Solana LP mint holders or lock accounts (→ 19.16).

**Why it's good**
- V2-style constant-product pools are simple, predictable and impossible to "turn off": as long as reserves exist, you can trade against them.
- Concentrated liquidity (V3, CLMM, DLMM) gives far deeper books near the current price for the same capital, which reduces slippage for normal-size trades.
- Deterministic addresses (CREATE2 pairs, Solana PDAs) let anyone find the canonical pool for a pair without trusting a website.
- V4 hooks and Meteora dynamic fees let launchers implement anti-sniper fees, creator fees or MEV capture transparently in code.

**Why it's bad / risks / limitations**
- V2 LP held by the deployer = full rug ability (`removeLiquidity` at any time).
- Concentrated liquidity can vanish from the active range when price moves; TVL headlines overstate usable depth, and single-sided "liquidity" may contain no quote asset at all.
- V4 hooks are arbitrary code: a malicious hook could block swaps, take extra fees or redirect funds. A V4 pool is only as safe as its hook.
- Pools for the same token across many DEXs fragment liquidity; screeners may show the biggest pool while your aggregator routes through a thin one.
- Solana pools on different programs follow different fee/authority models; some have admin-controlled parameters (fee rates, pausing) ⏳.
- Fee-on-transfer and Token-2022 extension tokens break assumptions in some pool types (→ 19.20).

**Expert notes**
- Pair address (V2) = last 20 bytes of `keccak256(0xff ++ factory ++ keccak256(token0 ++ token1) ++ initCodeHash)`; Uniswap V2 mainnet's init code hash is `0x96e8ac4277198ff8b6f785478aa9a39f403cb768dd02cbee326c3e7da348845f`. Forks (PancakeSwap, SushiSwap…) use their own factories and hashes.
- First V2 deposit mints `√(amount0 × amount1) − 1000` LP to the provider and locks 1000 raw units at `address(0)`, making the share price manipulation-resistant.
- `skim` and `sync` exist because the pair's *balance* and its stored *reserves* can diverge (e.g. someone sends tokens directly, or a rebasing/fee token changes balances); attackers and tax tokens exploit that gap.
- V2 also accumulates `price0CumulativeLast`/`price1CumulativeLast` for TWAP oracles; meme coins rarely matter for oracles but lending protocols that list them do.
- V3 maths: liquidity within a range behaves like a V2 pool with *virtual* reserves `x = L/√P` and `y = L·√P`; crossing a tick changes `L` — the source of sudden slippage jumps.
- Uniswap V3 pools check that the pool's balance increased by at least the owed amount after the swap callback; tokens that tax transfers *into* the pool therefore tend to fail on V3-style pools, which is one reason tax tokens cluster on V2 forks ⏳.
- PumpSwap, Raydium CPMM and Meteora DAMM are all constant-product at heart; their differences are fees, LP/lock mechanics, Token-2022 support and who can change parameters ⏳.
- Meteora DLMM's bins act like a stack of fixed-price ranges: inside a bin, price does not move at all (zero slippage) until the bin is exhausted, then it steps to the next bin with a dynamic fee ⏳.
- JIT (just-in-time) liquidity on V3: a searcher adds concentrated liquidity right before a large swap and removes it after, capturing the fee — visible as mint/burn around a swap in the same block (→ 19.25).

**Worked example**
- *Hypothetical V2 pool:* `reserve0` = 400,000,000 FROG (18 dp), `reserve1` = 20 WETH; price = 20 / 400M = 5 × 10⁻⁸ ETH per FROG.
- You sell 10M FROG: `amountInWithFee = 10M × 997`; `out = (9,970,000,000 × 20) / (400M × 1000 + 9,970,000,000) ≈ 0.4864 WETH`.
- Spot value at the pre-trade price would have been 0.5 WETH, so you lose ~2.7% to fee + price impact; the new price is ≈ 19.51 / 410M ≈ 4.76 × 10⁻⁸ (−4.8%).
- *Same token on a V3 1% pool* with most liquidity placed in a narrow range just above price: a large *buy* fills cheaply, but a large *sell* crosses ticks with little `L` and slips far more than the "TVL" suggests.
- *Same token on a V4 pool* with a non-zero hooks address: before trading, read the hook's `beforeSwap`/`afterSwap` logic; if unverified, treat the pool as unknown code.

**Related:** → 4.9 Pools & seeding · → 5.3 How a DEX swap works · → 5.5 Major DEXs · → 10.2 AMM math · → 10.4 Price impact · → 10.5 Concentrated liquidity & DLMM · → 19.10 Pools technically · → 19.19 Swap anatomy

---

## 19.19 — Anatomy of a swap, instruction by instruction

**Level:** 🔴 Expert

**What it is**
- A "swap" is never one action. It is a transaction containing several calls (EVM) or instructions (Solana) that move tokens in, run the pool's maths, move tokens out and enforce your slippage limit — all-or-nothing.
- **EVM, Uniswap V2 router, buying with ETH** — `swapExactETHForTokens(amountOutMin, path, to, deadline)` (selector `0x7ff36ab5`): the router checks the deadline, computes `getAmountsOut`, reverts if the output is below `amountOutMin`, wraps your ETH into WETH, transfers the WETH to the pair, and calls `pair.swap(...)`.
- Inside `pair.swap`, the pair *optimistically* transfers the meme tokens to you first, then reads its new balances, infers how much came in, checks the fee-adjusted `x·y ≥ k`, updates reserves, and emits `Sync` then `Swap`.
- **EVM log order** for that buy is therefore typically: WETH `Deposit` → WETH `Transfer(router → pair)` → TOKEN `Transfer(pair → you)` → pair `Sync(reserve0, reserve1)` → pair `Swap(sender, amount0In, amount1In, amount0Out, amount1Out, to)`.
- Selling on EVM adds an earlier step: `approve` (or a Permit2 signature), then `transferFrom(you → pair)` inside the router, then `pair.swap` sends WETH to the router, which unwraps and sends ETH to you.
- Modern front-ends usually call Uniswap's **Universal Router** `execute(commands, inputs, deadline)` (selector `0x3593564c`), where `commands` is a byte string of opcodes (wrap ETH, Permit2 permit, V2/V3/V4 swap, sweep, unwrap) ⏳.
- **Solana, typical buy with SOL through an AMM/aggregator** has a fixed shape: compute-budget instructions, create token accounts if needed, wrap SOL into WSOL, the DEX swap (with inner token transfers), close the WSOL account, and sometimes a tip transfer.
- Solana requires every account a transaction touches to be listed up front with read/write flags; that is how the runtime runs non-conflicting transactions in parallel — and why everyone trading the same hot pool contends for one write lock.

```text
Annotated Solana swap (SOL → MEME via a constant-product AMM). Typical, not universal ⏳

#1  ComputeBudget  SetComputeUnitLimit(…)        how much compute you reserve (max 1.4M CU per tx)
#2  ComputeBudget  SetComputeUnitPrice(…)        priority fee in micro-lamports per CU
#3  AssociatedToken CreateIdempotent  (WSOL ATA)  no-op if it already exists
#4  System         Transfer  you → WSOL ATA       lamports to wrap
#5  Token          SyncNative (WSOL ATA)          token amount := lamports above rent
#6  AssociatedToken CreateIdempotent  (MEME ATA)  first-time buyers pay ~0.002 SOL rent here
#7  AMM program    Swap(amount_in, min_out)       ← slippage check lives in this instruction
      inner: Token TransferChecked  WSOL ATA → pool WSOL vault   (signed by you)
      inner: Token TransferChecked  pool MEME vault → MEME ATA   (signed by pool PDA via invoke_signed)
#8  Token          CloseAccount (WSOL ATA)        unwrap leftovers, refund rent
#9  System         Transfer  you → tip/fee acct   Jito tip or bot fee (optional)
```

**What it's used for**
- Verifying exactly what you (or a dev, sniper or bot) did in a trade: amounts in/out, fees, tips, which pool, which route.
- Debugging failed transactions: knowing which instruction failed tells you whether it was slippage, rent/ATA, compute, a frozen account or a token-level revert.
- Recognising non-standard swaps: aggregators splitting across pools, bots charging fees, tax tokens swapping back, sandwich bots wrapping your trade (→ 19.25).

**How to use it**
1. Open the transaction on Etherscan/Basescan (EVM) or Solscan/SolanaFM (Solana).
2. **EVM:** read "Transaction Action" and then the **Logs** tab in order. Map each `Transfer` to a hop; count the `Swap` events to see how many pools were used.
3. **EVM:** decode input data ("Decode input data" button). Check `amountOutMin` — a value of 0 means the user accepted any price (sandwich bait).
4. **Solana:** read the **instruction list** top to bottom, then expand inner instructions for the DEX/aggregator call; check pre/post token balances for the true net change.
5. **Solana:** in the compute-budget instructions, calculate the priority fee: `CU limit × CU price / 1,000,000` lamports (plus 5,000 lamports base per signature ⏳).
6. If a transaction failed, find the failing instruction index in the error (`InstructionError: [7, Custom(…)]`) and look up the custom code in that program's IDL/docs; Anchor custom errors start at 6000 (`0x1770`), and their meaning is program-specific.
7. Before signing anything unusual, simulate it: `eth_call`/wallet simulation on EVM, `simulateTransaction` on Solana, and compare simulated balance changes with what you expect.

**Why it's good**
- Atomicity: if any step fails, everything reverts — you never end up with WETH sent and no tokens received.
- Slippage and deadline checks are enforced by code at execution time, not by the website.
- Every hop is publicly inspectable, so routing, fees and MEV can be audited after the fact.
- Solana's declared-accounts model makes parallel execution possible, which is why it can process many meme trades per second.

**Why it's bad / risks / limitations**
- Atomic execution also means a mis-set `amountOutMin`/`min_out` is enforced exactly as signed: set it to zero and a sandwich bot can legally take almost everything.
- Hot-pool write-lock contention on Solana means many transactions compete for the same slot; fees and tips spike and many transactions fail or land late.
- Aggregator and bot transactions are hard to read: dozens of inner instructions, lookup tables (v0 transactions) hiding account lists, and custom fee transfers.
- On EVM, unlimited approvals given for convenience remain after the swap and are a standing risk (→ 2.9).
- Simulations can differ from execution if state changes in between, or if a malicious contract detects simulation conditions.

**Expert notes**
- V2 pairs don't pull tokens; they compare balances against stored reserves. That's why a router (or anyone) must *transfer first, then call swap* in the same transaction, and why tokens sent directly to a pair can be taken by the next `swap`/`skim`.
- Multi-hop V2 swaps chain pairs: the router sends output of pair A directly to pair B by setting `to = pairB`, so intermediate tokens never touch your wallet.
- For tax tokens, routers offer `…SupportingFeeOnTransferTokens` variants that measure the pair's balance change instead of trusting the computed input (→ 19.20).
- Solana v0 transactions use **Address Lookup Tables** to fit many accounts into the 1,232-byte packet limit; explorers resolve them, raw RPC output lists them under `loadedAddresses`.
- A Solana transaction references a recent blockhash and expires roughly 150 slots (~60–90 seconds) later ⏳; that's why stuck buys simply disappear instead of filling late.
- pump.fun curve buys don't use WSOL: SOL moves by System Program transfers to the bonding-curve account and fee accounts, and tokens move by a Token transfer from the curve's ATA signed by the curve PDA ⏳.
- Pool vault transfers out are signed by a PDA using `invoke_signed` with the pool's seeds; no private key exists for pool authorities, which is why "the dev has the pool key" is not a thing for PDA pools — only for LP tokens or admin keys.
- `Swap` event amounts on V2 are gross; to get the true price paid including fees, use `amountIn / amountOut` from the event, not the pre-trade reserves.
- Bots often bundle the ATA creation, buy and a fee transfer to themselves; the extra System transfer in your transaction is the bot's fee, not a hack — but check the amount.

**Worked example**
- *Hypothetical EVM buy:* you send 0.5 ETH to Router02 with `amountOutMin = 9.5M FROG` and a 5-minute deadline.
- Logs show: WETH `Deposit(router, 0.5)`, WETH `Transfer(router→pair, 0.5)`, FROG `Transfer(pair→you, 9,727,541)`, `Sync(390,272,459 FROG, 20.5 WETH)`, `Swap(router, 0, 0.5 WETH in, 9,727,541 FROG out, 0, you)` (pool started at 400M FROG / 20 WETH).
- You received more than `amountOutMin`, so the check passed; effective price = 0.5 / 9,727,541 ≈ 5.14 × 10⁻⁸ ETH/FROG, versus a 5.0 × 10⁻⁸ spot price before the trade (fee + impact).
- *Hypothetical Solana failure:* error `InstructionError: [6, Custom(6001)]` (index 6 = the swap after two compute-budget and three wrapping/ATA instructions). You check the program's IDL: 6001 is its slippage error. Price moved past your `min_out` while you waited — not a honeypot.
- *Contrast:* if instead the error were a Token program error saying the account is frozen, the freeze authority was used on your account (→ 19.15) — a completely different, and alarming, diagnosis.

**Related:** → 5.3 How a DEX swap works · → 5.8 Slippage · → 5.9 Priority fees · → 5.14 Failed transactions · → 10.1 Reading raw transactions · → 19.8 Transactions & fees · → 19.18 AMM pools · → 19.25 MEV

---

## 19.20 — Fee-on-transfer & tax-token mechanics

**Level:** 🟠 Advanced → 🔴 Expert

**What it is**
- A **tax token** (fee-on-transfer token) charges a percentage on transfers — usually only on buys and sells, i.e. transfers *from* or *to* the DEX pair — and routes it to a marketing wallet, the contract itself, holders (reflections) or the pool.
- On EVM this is custom code inside the token's transfer path (`_transfer` in older templates, `_update` in OpenZeppelin v5). The token decides who pays and how much; nothing in ERC-20 limits it.
- The contract tells a buy from a sell by comparing addresses: `from == pair` is a buy, `to == pair` is a sell, anything else is a wallet-to-wallet transfer (often untaxed).
- Most templates also keep an **exclusion list** (`isExcludedFromFee`) — the deployer, the contract and sometimes favoured wallets pay no tax.
- Collected tokens usually accumulate in the token contract; when the balance passes a threshold, a later sell triggers a **swapback**: the contract sells its own tokens for ETH/BNB through the router and sends proceeds to a wallet.
- On Solana, classic SPL tokens *cannot* tax. Taxes require Token-2022's **TransferFee** extension, where the fee (basis points plus a maximum per transfer) is protocol-enforced and withheld in the recipient's token account.
- "Reflection" tokens (the 2021 SafeMoon/RFI pattern) redistribute fees to all holders by keeping balances in a scaled "reflected" space, so `balanceOf` changes without any `Transfer` event (→ 13.13).

```solidity
// Teaching sketch of a buy/sell tax using OpenZeppelin v5's _update hook. NOT for deployment.
import {ERC20} from "@openzeppelin/contracts/token/ERC20/ERC20.sol";
import {Ownable} from "@openzeppelin/contracts/access/Ownable.sol";

contract TaxedExample is ERC20, Ownable {
    address public pair;                         // DEX pair, set after liquidity is added
    uint256 public buyTaxBps = 300;              // 3%
    uint256 public sellTaxBps = 300;             // 3%
    mapping(address => bool) public isExcluded;

    constructor() ERC20("Taxed Example", "TAXEX") Ownable(msg.sender) {
        isExcluded[msg.sender] = true;
        isExcluded[address(this)] = true;
        _mint(msg.sender, 1_000_000_000 * 1e18);
    }

    function setPair(address p) external onlyOwner { pair = p; }

    function _update(address from, address to, uint256 value) internal override {
        uint256 fee;
        if (from != address(0) && to != address(0) && !isExcluded[from] && !isExcluded[to]) {
            if (from == pair) fee = value * buyTaxBps / 10_000;        // buy
            else if (to == pair) fee = value * sellTaxBps / 10_000;    // sell
        }
        if (fee > 0) {
            super._update(from, address(this), fee);                   // fee leg: its own Transfer event
            value -= fee;
        }
        super._update(from, to, value);                                // net leg
    }

    // The dangerous part in real scams: owner-adjustable taxes with no cap.
    function setTaxes(uint256 buyBps, uint256 sellBps) external onlyOwner {
        buyTaxBps = buyBps;
        sellTaxBps = sellBps;      // if this can reach 10_000 (100%), every sell returns nothing
    }
}
```

**What it's used for**
- Legitimately (in intent): funding marketing/dev wallets, auto-adding liquidity, or "rewarding holders" — common in 2021–2023 BNB/ETH meme coins.
- Anti-sniper launches: very high taxes in the first blocks that step down to a low steady rate.
- Maliciously: delayed honeypots (raise sell tax to ~100% after buyers arrive), hidden dev income, or selectively taxing non-insiders (→ 9.4, → 9.13).
- On Solana Token-2022: protocol-enforced royalties/fees with a declared cap and authority.

**How to use it**
1. Before buying, run a simulator (Honeypot.is, Token Sniffer, GoPlus, DEXTools audit ⏳) that performs a simulated buy and sell and reports effective taxes and gas.
2. Read the source for: tax variables, `setFee/setTaxes/updateFees` functions, any upper bound (`require(newFee <= 10)`), and who can call them.
3. Check `isExcludedFromFee`/whitelist functions: who is excluded now, and who can add addresses?
4. Look for trading controls packaged with taxes: `tradingOpen`/`enableTrading`, `maxTxAmount`, `maxWalletSize`, cooldowns, `blacklist`/`isBot` mappings.
5. Set slippage above the total tax (e.g. 5% tax needs >5% slippage plus price impact), and use routers/aggregators that support fee-on-transfer tokens.
6. On Solana, check whether the mint is Token-2022 with `TransferFeeConfig`; read `transfer_fee_basis_points`, `maximum_fee`, the config authority and the withdraw-withheld authority; also check the *newer* fee scheduled for a future epoch.
7. After a trade, compare what you received with what the pool's `Swap` event says left the pool; the difference is the tax.

**Why it's good**
- Transparent, capped taxes can fund a project's marketing/development in a way that is visible on-chain.
- Token-2022 transfer fees are enforced by the shared token program with an explicit max fee and an epoch delay on changes, which is much safer than arbitrary EVM tax code ⏳.
- Initial anti-snipe taxes can reduce the advantage of block-0 bots when implemented honestly and decay as promised.

**Why it's bad / risks / limitations**
- Adjustable, uncapped taxes are the single most common EVM honeypot mechanism: the dev sets sell tax to 99–100% and buyers can no longer exit.
- Swapbacks are automatic sell pressure: the contract dumps accumulated tokens into the pool on someone else's sell, often at the worst moment.
- Excluded wallets (team, "marketing") trade tax-free while everyone else pays — an asymmetric edge for insiders.
- Taxes break many integrations: V3/V4-style pools, some aggregators, bridges and CEX deposit systems may fail or mis-credit tax tokens.
- Taxes compound with price impact and slippage: a 10/10 tax token needs ~21%+ round-trip movement just to break even.
- Reflection tokens make balances and events disagree, which corrupts holder analytics, tax records and some explorers' displays.

**Expert notes**
- Each taxed transfer emits **two** `Transfer` events in the same transaction (fee leg to the contract/wallet, net leg to the recipient). Explorers show both; that pattern alone identifies a tax token.
- Swapbacks use a reentrancy flag (`inSwap`/`lockTheSwap`) so the contract's own sell isn't taxed recursively; in a transaction trace you'll see the user's sell *plus* an extra `Swap` from the token contract.
- Routers' `swapExactTokensForETHSupportingFeeOnTransferTokens` (and siblings) compute output from the pair's actual balance change rather than the requested input — necessary because the pair receives less than the user sent.
- Uniswap V3-style pools verify the balance increase after the callback, so tokens that tax inbound transfers to the pool typically make sells revert there ⏳ — tax tokens almost always live on V2 forks (Uniswap V2, PancakeSwap V2).
- Anti-bot patterns like "deadblocks" (`if (block.number <= launchBlock + N) isBot[to] = true`) blacklist anyone who buys in the first N blocks — sometimes honestly aimed at snipers, sometimes used to trap early buyers.
- Some scams tax only *sells by non-excluded addresses above a size* or switch tax based on `tx.origin`, so simulators with small amounts or a fresh address may see low tax while real users pay high tax.
- Token-2022 fees are withheld in the *destination* account's `withheld_amount`; the withdraw-withheld authority can harvest them to the mint and withdraw them. Pools that hold the token accumulate withheld fees too ⏳.
- Token-2022 fee config holds an "older" and a "newer" fee with an epoch at which the newer applies; changes take effect after a delay (documented as two epochs) so holders get warning ⏳.
- Gas: taxed transfers write extra storage (contract balance, maybe swapback), making buys/sells noticeably more expensive on Ethereum L1.

**Worked example**
- *Hypothetical:* a BNB token advertises "3/3 tax". You buy with 1 BNB; the pair's `Swap` event shows 1,000,000 tokens out; you receive 970,000 (two `Transfer` events: 30,000 to the contract, 970,000 to you).
- Later the contract holds 2,000,000 tokens (over its 1,500,000 swap threshold). Your next sell of 500,000 triggers a swapback: the contract first sells its 2,000,000 tokens into the same pool, pushing price down before your own sell executes at the lower price.
- Two weeks in, the deployer calls `setTaxes(300, 9900)`; Honeypot.is now shows 99% sell tax. Buys still work; sells return ~1% of value.
- Your defence would have been reading `setTaxes` and noticing there was no `require(sellBps <= …)` cap and that the owner was not renounced (→ 19.15).
- *Solana contrast:* a Token-2022 coin with a 1% transfer fee and `maximum_fee` set; even if the authority raises it, the new rate only applies after the scheduled epoch, and the cap is visible in the mint.

**Related:** → 4.12 Buy/sell taxes & contract features · → 9.4 Honeypots · → 9.13 Hidden functions · → 13.13 SafeMoon · → 17.8 Honeypot detection · → 17.18 EVM red flags · → 17.19 Token-2022 risks · → 19.13 ERC-20

---

## 19.21 — Proxies & upgradeable contracts

**Level:** 🔴 Expert

**What it is**
- EVM bytecode is immutable once deployed. A **proxy** gets around this: users talk to a proxy contract that holds all the storage (balances, allowances), and the proxy forwards every call with `delegatecall` to a separate **implementation** contract holding the logic.
- `delegatecall` runs the implementation's code *in the proxy's storage context* — so swapping the implementation address changes the token's behaviour while keeping every balance.
- **EIP-1967** standardised where proxies keep the implementation and admin addresses, using pseudo-random slots to avoid collisions: implementation slot `0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc` (= `keccak256("eip1967.proxy.implementation") − 1`) and admin slot `0xb53127684a568b3173ae13b9f8a6016e243e63b6e8ee1178d6a717850b5d6103`.
- Main patterns: **Transparent proxy** (upgrades via a separate ProxyAdmin contract), **UUPS** (EIP-1822; upgrade function lives in the implementation, `upgradeToAndCall`), **Beacon** (many proxies read one beacon's implementation), and **Diamond** (EIP-2535; many "facets" selected per function).
- **Minimal proxies/clones (EIP-1167)** forward to a fixed implementation and are *not* upgradeable; launchpads and factories use them to deploy many tokens cheaply.
- Proxies can't use constructors for setup (constructor code runs in the implementation's context), so they use `initialize()` functions guarded by an `initializer` modifier.
- On Solana, *programs* are upgradeable by default through the BPF Upgradeable Loader (an upgrade authority can redeploy the code), but a classic SPL meme coin is data owned by the shared token program, not a program of its own.

```solidity
// Teaching sketch: the heart of every EIP-1967 proxy (no admin/upgrade logic shown).
contract MiniProxy {
    bytes32 private constant IMPL_SLOT =
        0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc;

    constructor(address impl) { assembly { sstore(IMPL_SLOT, impl) } }

    fallback() external payable {
        assembly {
            let impl := sload(IMPL_SLOT)
            calldatacopy(0, 0, calldatasize())
            let ok := delegatecall(gas(), impl, 0, calldatasize(), 0, 0)   // runs impl code on OUR storage
            returndatacopy(0, 0, returndatasize())
            switch ok
            case 0 { revert(0, returndatasize()) }
            default { return(0, returndatasize()) }
        }
    }
}
// Whoever can write IMPL_SLOT (the admin, via an upgrade function) can change every rule of the token.
```

**What it's used for**
- Legitimate protocols and stablecoins (e.g. USDC on Ethereum is a proxy) use upgradeability to fix bugs, add features and respond to legal requirements.
- Some launch factories deploy tokens as clones to save gas — not upgradeable, but you must read the shared implementation.
- In meme coins, upgradeability is almost never needed — and it gives whoever controls the admin key the power to add minting, blacklists, taxes or a drain function later.

**How to use it**
1. On Etherscan/Basescan, look for "This contract may be a proxy" or the **Read as Proxy / Write as Proxy** tabs; that means calls are forwarded.
2. Read the implementation slot directly: `cast storage <TOKEN> 0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc --rpc-url $RPC` (Foundry ⏳). Non-zero = implementation address (last 20 bytes).
3. Read the admin slot (`0xb531…6103`) the same way; if it points to a ProxyAdmin, call that contract's `owner()` to find who can upgrade.
4. For UUPS, search the implementation for `upgradeToAndCall`/`_authorizeUpgrade` and see which modifier guards it.
5. Check upgrade history: filter the proxy's logs for `Upgraded(address indexed implementation)` events — every one is a code change.
6. Read the **implementation's** verified source, not just the proxy's; and check whether `initialize()` on the implementation has been called/disabled.
7. On Solana, for launchpads, AMMs or transfer-hook programs: check the program's upgrade authority (`solana program show <PROGRAM_ID>` ⏳ or the explorer's program page). "None" means immutable.

```python
# Read EIP-1967 slots with web3.py (read-only ⏳)
IMPL = "0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc"
ADMIN = "0xb53127684a568b3173ae13b9f8a6016e243e63b6e8ee1178d6a717850b5d6103"
def slot_addr(contract: str, slot: str) -> str:
    raw = w3.eth.get_storage_at(Web3.to_checksum_address(contract), int(slot, 16))
    return Web3.to_checksum_address(raw[-20:])
print("implementation:", slot_addr(TOKEN, IMPL), "admin:", slot_addr(TOKEN, ADMIN))
```

**Why it's good**
- Upgradeability allows bug fixes without migrating balances — essential for complex protocols and stablecoins.
- EIP-1967 slots and `Upgraded` events make upgradeability detectable and auditable by anyone.
- Timelocked, multisig-controlled upgrades (with public delays) give users time to exit before changes apply.

**Why it's bad / risks / limitations**
- An upgradeable meme coin is a trust-me token: everything you verified today (no mint, no tax, no blacklist) can be replaced tomorrow in one transaction.
- "Ownership renounced" on the implementation means nothing if the proxy admin can still upgrade (→ 19.15).
- Scanners and simulators analyse the *current* implementation only; they cannot predict the next one.
- Storage-layout mistakes during upgrades can corrupt balances; uninitialised implementations have historically allowed attackers to take control.
- Diamonds and custom proxies with non-standard slots can hide upgradeability from naive scanners.

**Expert notes**
- Transparent proxies route admin calls to the proxy's own functions and everyone else's to the implementation, avoiding "function selector clashes"; UUPS moves the upgrade function into the implementation, so a bad upgrade that omits it can brick upgrades forever.
- The ProxyAdmin pattern in OpenZeppelin v5 creates a ProxyAdmin per proxy, owned by an `initialOwner`; the token's `owner()` and the ProxyAdmin's `owner()` can be different addresses — check both.
- A beacon proxy's implementation is read from the beacon contract (`implementation()` on the beacon); upgrading the beacon upgrades every token pointing at it at once.
- EIP-1167 clones have a recognisable 45-byte runtime (`363d3d373d3d3d363d73<impl>5af43d82803e903d91602b57fd5bf3`); the embedded address is the implementation, fixed forever.
- "Metamorphic" contracts (redeploying different code to the same address via `CREATE2` + `selfdestruct`) were largely killed by EIP-6780 (Dencun, March 2024), which restricts `selfdestruct` to contracts created in the same transaction.
- Hidden upgradeability can also live in plain contracts: a token that calls an external "fee calculator" or "anti-bot" contract whose address the owner can change is effectively upgradeable logic.
- On Solana, the BPF Upgradeable Loader stores programs as a program account plus a programdata account holding the upgrade authority; setting the authority to none makes the program immutable.
- Token-2022 `TransferHook` points a mint at a program; if that hook program is upgradeable, the token's transfer behaviour is upgradeable too, even if the mint's own authorities are revoked ⏳.

**Worked example**
- *Hypothetical:* a Base meme coin's page shows "Read as Proxy". `get_storage_at(IMPL)` returns implementation `0xAAA…`; admin slot returns `0xBBB…` (a ProxyAdmin).
- `ProxyAdmin(0xBBB).owner()` returns an EOA that also deployed the token and received 15% of supply.
- The implementation's source looks clean (OpenZeppelin ERC20, no tax), and `owner()` on the token returns `0x0` — "renounced".
- Log filter for `Upgraded` shows two events: the initial implementation, and a second one three days later whose code adds `function rescue(address from, uint256 amt) onlyAdmin`. That function moves anyone's balance.
- Conclusion: renounce badge irrelevant; the token is fully controlled by one EOA through the proxy admin. On Solana the equivalent check is the upgrade authority of any program the token depends on (hook program, launchpad, AMM).

**Related:** → 9.13 Malicious contracts & hidden functions · → 10.8 Contract red flags · → 17.18 Upgradeable proxies · → 19.15 Ownership & authorities · → 19.22 Verified source code

---

## 19.22 — Verified source code & how to read it

**Level:** 🟠 Advanced → 🔴 Expert

**What it is**
- On EVM chains, only **bytecode** is stored on-chain. "Verified source" means someone uploaded Solidity/Vyper source plus the exact compiler version and settings, the explorer recompiled it, and the output matched the deployed bytecode.
- Verification services: Etherscan-family explorers (Etherscan, Basescan, BscScan…), **Sourcify** (decentralised; "full/exact match" when even the metadata hash matches, "partial match" otherwise), and Blockscout ⏳.
- The match compares runtime bytecode (and creation code with ABI-encoded constructor arguments appended), largely ignoring the trailing CBOR metadata hash, which encodes the compiler version and source hash.
- Etherscan's **"Similar Match Source Code"** labels contracts whose bytecode matches *another* verified contract; it is a hint, not verification of this exact contract.
- On Solana, a classic SPL meme coin has no source to verify — the token logic is the shared SPL Token program. What can be verified are *programs* (launchpads, AMMs, transfer hooks) via **verifiable builds** (e.g. `solana-verify` and the OtterSec verification API, shown as "verified" on some explorers ⏳) and published Anchor IDLs.
- Reading source is a skill of knowing where risk hides: state variables, constructor/initialiser, transfer path overrides, privileged functions, and external calls.

**What it's used for**
- Confirming a token is a plain, audited template (e.g. unmodified OpenZeppelin `ERC20`) or spotting what was changed.
- Finding owner powers that scanners miss: uncapped setters, blacklists, hidden mints, external call hooks, proxy admin rights.
- Calling read functions safely (Read Contract tab) and understanding exactly what Write functions would do before using them.
- Comparing a token to known scam templates — many rugs are copy-pasted with tiny edits.

**How to use it**
1. Check the **Contract** tab for the green tick and "Contract Source Code Verified (Exact Match)". Unverified → treat as unreadable and assume worst case.
2. Note compiler version, optimisation and license; very old compilers (<0.8) mean unchecked arithmetic unless SafeMath is used.
3. Read **state variables** first: owner/admin addresses, fee variables, mappings like `_isExcluded`, `isBot`, `blacklist`, `_maxTx`, and any address variable pointing to an external contract.
4. Read the **constructor/initializer**: who gets the supply, who is excluded from fees, what addresses are hard-coded.
5. Read the **transfer path**: `_update` (OZ v5) or `_transfer` (custom/v4). Every `require`, `if`, fee calculation and external call here affects whether you can sell.
6. List every function with a privilege check (`onlyOwner`, custom modifiers, `msg.sender ==` checks) and ask: can this mint, freeze, tax, block, pause, upgrade or move others' tokens?
7. Search the file for red-flag keywords: `mint`, `_mint` outside the constructor, `blacklist`, `isBot`, `setFee`, `setTax`, `maxTx`, `tradingOpen`, `tx.origin`, `delegatecall`, `call(`, `assembly`, `selfdestruct`, `approve(` inside transfer logic, and direct writes to `_balances`.
8. If it imports libraries, confirm they are the real OpenZeppelin files and versions (path and content), not modified copies with the same names.
9. Cross-check with a scanner (→ 6.5) and with a simulated buy/sell; if your reading and the simulator disagree, find out why before trading.

**Why it's good**
- Verified source turns a black box into something you can audit line by line; most EVM rugs are visible in the code to anyone who looks.
- Bytecode matching is cryptographically strong: you are reading exactly what runs (for that address, at the current implementation).
- Read Contract lets you query live state with no tools beyond a browser.

**Why it's bad / risks / limitations**
- Verification proves the source *matches*, not that it is *safe*. Scammers verify contracts on purpose to look legitimate.
- For proxies, the verified proxy is boilerplate; the risk lives in the implementation — and can change (→ 19.21).
- Obfuscation tricks survive verification: misleading comments, innocuous names (`_checkTransfer` that actually blocks sells), long bloated files, Unicode look-alike identifiers, and logic split across inherited contracts.
- External contract calls (e.g. a "router helper" or "anti-bot" contract whose address the owner can set) move logic off-page; you must read that contract too, and it may be unverified.
- Unverified contracts can be decompiled (e.g. Dedaub, heimdall-rs ⏳), but output is hard to read and lossy.
- Reading code takes time; in the first minutes of a launch most traders don't, which is exactly what scammers count on.

**Expert notes**
- Library substitution scam: the file imports something named `SafeMath` or `Context` but its body is altered (e.g. `_msgSender()` returns a hard-coded address in certain conditions). Diff imported code against the official release.
- Fake `balanceOf`/`allowance` patterns: a token whose `transferFrom` ignores allowance for a privileged address, or whose `balanceOf` returns a value from an external contract, lets an insider move or fake balances.
- Look for `approve` calls inside the transfer path or constructor that pre-approve the router or dev wallet to spend the *contract's* or users' tokens.
- Watch for `if (from != owner && block.timestamp > someTime) revert` style time bombs, and `require` conditions using variables that only the owner can change — classic delayed honeypots.
- Assembly blocks in a meme token are rarely justified; they're a common way to write storage directly (e.g. set someone's balance) without any visible Solidity assignment.
- Verified ≠ deployed by whom you think: verify the *address* from an official source (→ 17.4), then read its code; scammers deploy perfectly honest-looking copies at different addresses.
- Constructor arguments are visible at the bottom of the Contract tab, decoded; they often reveal tax wallets, router addresses and initial fees not visible as constants.
- For Solana programs, also check whether the on-chain program matches the claimed repo commit (verifiable build hash) and whether the IDL account is up to date; an outdated IDL makes explorers mis-decode instructions ⏳.
- Diffing against a known template (e.g. a popular "SafeMoon fork" or the OpenZeppelin wizard output) is the fastest expert technique: only read the lines that differ.

**Worked example**
- *Hypothetical ETH token, verified, 600 lines, "OpenZeppelin-based".*
- Constructor: mints 1B to deployer, sets `_marketing = 0x9f…` and `_isExcluded[_marketing] = true`. Constant `MAX_FEE` is declared but never used.
- `_update` override: `if (to == pair && !_isExcluded[from]) { require(_canSell[from] || block.timestamp < launchTime + 10 minutes); }` — after ten minutes, only whitelisted wallets can sell.
- `setCanSell(address, bool)` is guarded by `onlyMarketing`, not `onlyOwner`; ownership was renounced but `_marketing` keeps the power.
- Simulators run in the first ten minutes would have shown "not a honeypot". Reading the transfer path showed a timed honeypot.

**Related:** → 6.4 Block explorers · → 6.5 Safety checkers · → 9.13 Hidden functions · → 10.8 Contract red flags · → 17.18 EVM red flags · → 19.13 ERC-20 · → 19.20 Tax mechanics · → 19.21 Proxies

---

## 19.23 — Events, logs & how explorers decode them

**Level:** 🔴 Expert

**What it is**
- **EVM logs** are records a contract emits during execution with `emit`. Each log has: the emitting contract `address`, up to four `topics` (32 bytes each), and `data` (ABI-encoded bytes). They are stored in transaction receipts, not in contract storage.
- `topics[0]` is normally the **event signature hash**: `keccak256("Transfer(address,address,uint256)")` = `0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef`. `indexed` parameters go in `topics[1..3]`; non-indexed parameters are ABI-encoded in `data`.
- Other topic0 hashes you will see constantly: ERC-20 `Approval` `0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925`, Uniswap V2 `Swap` `0xd78ad95fa46c994b6551d0da85fc275fe613ce37657fb8d5e3d130840159d822`, V2 `Sync` `0x1c411e9a96e071241c2f21f7726b17ae89e3cab4c78be50e062b03a9fffbbad1`, V3 `Swap` `0xc42079f94a6350d7e6235f29174924f928cc2ac818eb64fed8004e115fbcca67`, `OwnershipTransferred` `0x8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0`. Recompute any of them yourself with `cast keccak "Swap(address,uint256,uint256,uint256,uint256,address)"` ⏳.
- **Solana** has no EVM-style log objects. Programs write text logs (`Program log: …` via `msg!`) and binary data logs (`Program data: <base64>` via `sol_log_data`, which Anchor's `emit!` uses). Log output per transaction is capped (about 10 KB) and truncated beyond that ⏳.
- Because logs can be truncated, Anchor programs increasingly use **`emit_cpi!`**: the program calls itself with the event as instruction data, so the event lives in the transaction's **inner instructions**, which are never truncated.
- Explorers decode by matching: EVM topic0 → event ABI (from verified source or signature databases like 4byte/openchain ⏳); Solana instruction discriminators → program IDL; plus pre/post balance diffs.

```python
# Decode ERC-20 Transfer events from a transaction receipt (read-only, web3.py ⏳)
TRANSFER = bytes.fromhex("ddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef")

receipt = w3.eth.get_transaction_receipt(TX_HASH)
for log in receipt["logs"]:
    t = log["topics"]
    # ERC-721 Transfer shares topic0 but has 4 topics (tokenId indexed) — keep only ERC-20 shape
    if len(t) == 3 and bytes(t[0]) == TRANSFER:
        token = log["address"]                                   # which contract emitted it
        frm = Web3.to_checksum_address(bytes(t[1])[-20:])        # indexed address = last 20 bytes of topic
        to = Web3.to_checksum_address(bytes(t[2])[-20:])
        value_raw = int.from_bytes(bytes(log["data"]), "big")    # non-indexed uint256 in data
        kind = "MINT" if int(frm, 16) == 0 else "BURN" if int(to, 16) == 0 else "TRANSFER"
        print(kind, token, frm, "→", to, value_raw)              # divide by 10**decimals for UI units
```

**What it's used for**
- Every holder list, transfer history, candle chart, PnL tracker and tax report is ultimately built from decoded events (EVM) or decoded instructions/balance diffs (Solana) (→ 19.12).
- Real-time feeds: terminals subscribe to `eth_subscribe("logs")` or Solana `logsSubscribe`/Geyser streams to show new pairs, trades and graduations within seconds.
- Forensics: filtering `eth_getLogs` by topic (e.g. all `Transfer` events where `topics[1]` = dev wallet) is the fastest way to reconstruct a dev's selling.

**How to use it**
1. On Etherscan/Basescan, open the transaction's **Logs** tab: each entry shows address, topics (with the decoded event name if the ABI is known) and data.
2. Check the **emitting address** of every event. A `Transfer` event emitted by a contract that is not the token is meaningless for that token.
3. For bulk analysis, use `eth_getLogs` with `address` = token and `topics = [TRANSFER]`, chunked by block range (providers cap range and result size ⏳).
4. On Solana, open the transaction's **Logs/Program logs** section and the **inner instructions**; Solscan/SolanaFM decode Anchor events and instructions when the IDL is known.
5. When an explorer cannot decode something, decode it yourself: EVM via the event ABI; Solana by taking the base64 data, checking the 8-byte discriminator (`sha256("event:<EventName>")[:8]` for Anchor events) and unpacking the fields per the IDL.
6. Always confirm events against **state**: compare an event-derived balance with `balanceOf` (EVM) or the token account `amount` (Solana).

**Why it's good**
- Logs are cheap to emit and cheap to query (indexed topics and per-block bloom filters), which makes large-scale indexing possible.
- Standard event signatures mean one decoder works across thousands of tokens and pools.
- Solana's pre/post token balances give a state-based truth that doesn't depend on programs emitting honest logs.

**Why it's bad / risks / limitations**
- **Events are not state.** A contract can emit any event it likes. Scam contracts emit fake `Transfer` events (e.g. "from" a famous wallet) to make tokens appear in explorers' histories — a tactic behind fake airdrops and address poisoning (→ 2.12, → 2.13).
- Reflection and rebasing tokens change balances without events, so event-replayed holder lists are wrong for them.
- Solana log truncation, program upgrades and stale IDLs cause mis-decoded or missing trades on explorers and data sites.
- Reorgs (EVM) and dropped/forked slots (Solana) can briefly show events that later disappear; finality matters for automated systems (→ 19.8).
- Log queries over long ranges are expensive and rate-limited on public RPCs; indexers fill this gap but add their own errors and delays.

**Expert notes**
- EVM log cost: 375 gas base + 375 per topic + 8 gas per data byte (plus memory) — which is why addresses are indexed (searchable) and big values go in data.
- Each block header contains a 2048-bit **logs bloom** filter; nodes use it to skip blocks that certainly don't contain your address/topic, making `eth_getLogs` feasible.
- `anonymous` events have no signature topic, allowing four indexed parameters — and making them invisible to signature-based decoders; rare in tokens, suspicious if present.
- ERC-20 and ERC-721 `Transfer` share topic0; distinguish them by topic count (3 vs 4), as in the code above.
- Uniswap V2 `Swap` amounts are in raw units and must be paired with `token0`/`token1` and decimals; a common indexer bug is inverting buys and sells by misreading which side is the meme coin.
- On Solana, the most robust trade reconstruction uses `preTokenBalances`/`postTokenBalances` keyed by account index plus owner, rather than logs; pump.fun-style `TradeEvent`s are convenient but program-specific ⏳.
- Geyser plugins (e.g. Yellowstone gRPC ⏳) stream account and transaction updates directly from validators; most fast terminals use them rather than polling RPC.
- Spoofed-event detection: check `log.address` equals the real token, check `to`/`from` balances actually changed, and be wary of tokens whose `transfer` emits events for third parties.
- Data sites build candles by grouping decoded `Swap` events per time bucket; a single mis-decoded event (e.g. a decimals error) produces the "impossible wick" spikes sometimes seen on new tokens.

**Worked example**
- *Hypothetical:* your wallet history shows "Received 10,000 USDC from Binance Hot Wallet" from a token contract you've never heard of.
- Logs tab: the `Transfer` event's emitting address is `0xF4k3…`, not the real USDC contract; topic1 is the Binance address, topic2 is you.
- `balanceOf(you)` on real USDC is unchanged. The event was emitted by a scam contract to make the explorer show a fake inbound transfer (often part of address poisoning or a "claim your tokens" lure).
- Decoding with the script above shows `kind = TRANSFER, token = 0xF4k3…` — your filter on `log["address"]` would have discarded it.
- Solana equivalent: check post-token balances for your account on the real mint; display names in explorers are metadata, and a token named "USDC" with a different mint address is not USDC.

**Related:** → 2.12 Address poisoning · → 2.13 Malicious airdrops · → 6.4 Block explorers · → 10.1 Reading raw transactions · → 10.9 On-chain analytics · → 10.10 Data APIs · → 19.12 Where numbers come from · → 19.19 Swap anatomy

---

## 19.24 — Cross-chain & wrapped versions of a token

**Level:** 🟠 Advanced

**What it is**
- A token exists on exactly one chain. "The same coin on another chain" is always a *different* token contract/mint that represents it, created by a **bridge** or a **native multi-chain deployment**.
- **Lock-and-mint bridges** lock the original on the home chain and mint a wrapped representation on the destination (e.g. Wormhole Portal–wrapped tokens). The wrapped token's value depends on the bridge's custody of the locked originals.
- **Burn-and-mint frameworks** (e.g. LayerZero OFT, Wormhole Native Token Transfers, Chainlink CCIP token pools ⏳) let the issuer deploy official versions on several chains; tokens are burned on one side and minted on the other, keeping total supply constant across chains.
- **Wrapped native assets** (WETH, WSOL, WBNB) are a different concept: an ERC-20/SPL version of the chain's own gas coin on the *same* chain, used because pools need token-standard assets (→ 19.14 for WSOL).
- On the destination chain, the bridge contract or program is the **mint authority/minter** of the wrapped token — so "mint authority present" is expected there, and the risk is the bridge, not a dev.
- Explorers and wallets identify bridged versions by contract address only; names and symbols are just metadata and can be copied by anyone.

**What it's used for**
- Letting a Solana meme coin trade on EVM DEXs (or vice versa), reaching new buyers and CEXs that support a different chain.
- Moving holdings to cheaper or more liquid venues, arbitraging price differences between chain versions.
- Listings on perp/derivative venues and CEXs that require a specific chain's deposit address (→ 10.15).

**How to use it**
1. Get the official list of addresses per chain from the project's verified site/socials *and* cross-check with the bridge's own token registry or explorer ⏳.
2. On the destination chain, confirm the token's minter is the bridge contract/program (e.g. Wormhole's token bridge on that chain), not an EOA.
3. Compare supply: wrapped supply on chain B should not exceed what's locked (lock-and-mint) or what was burned on chain A (burn-and-mint). Bridges' dashboards and explorers show these ⏳.
4. Check liquidity per chain separately; a coin can have $5M liquidity on Solana and $20k on its bridged EVM pool.
5. When depositing to a CEX, match chain *and* contract exactly; sending a bridged version the exchange doesn't support can lose funds.
6. Before bridging, check the bridge's status, fees and finality wait; meme coin bridges are often low-volume and slow.

**Why it's good**
- Bridging gives a meme coin more venues, more liquidity sources and access to different user bases.
- Burn-and-mint frameworks with the issuer's own contracts avoid wrapped-token fragmentation (one canonical token per chain).
- Arbitrageurs keep chain versions' prices aligned, so users on each chain get similar prices if liquidity is decent.

**Why it's bad / risks / limitations**
- **Bridge risk:** wrapped tokens are IOUs. Major bridge exploits include Wormhole (Feb 2022, ~120k wETH minted without collateral), Ronin (Mar 2022, ~$600M+) and Nomad (Aug 2022, ~$190M). If the bridge fails, wrapped tokens can become unbacked.
- **Fake bridged tokens:** anyone can deploy "PEPE" on Solana or "BONK" on Base. Only the bridge registry and official docs prove a version is real.
- Liquidity fragments across chains; thin bridged pools are easy to manipulate and expensive to exit.
- Data sites may double-count supply across chains or show the wrong chain's market cap and holders.
- Scanners may flag a legitimate bridged token as risky ("mint authority enabled") or miss risks in the bridge itself.
- Deterministic deploys can put contracts at the *same address* on many EVM chains; same address does not mean same code or same owner on each chain.

**Expert notes**
- Wormhole-wrapped tokens on Solana are minted by a Wormhole token-bridge PDA; on EVM they are deployed by the token bridge contract. Metadata often includes a "(Wormhole)" suffix in the name ⏳ — useful, but forgeable on a copycat.
- OFT (LayerZero) has two modes: native OFT (token itself burns/mints) and OFT Adapter (locks an existing token on the home chain). Adapter mode reintroduces lock-and-mint custody risk ⏳.
- Burn-and-mint frameworks rely on rate limits and verifier/DVN configurations; who can change those settings (an admin key, a multisig) is part of the token's real trust model ⏳.
- Cross-chain prices diverge during congestion or bridge delays; the "discount" on a bridged version can reflect real exit difficulty, not opportunity.
- A coin's "total supply" across chains = home supply (minus locked, for lock-and-mint) + all wrapped supplies; check the methodology before trusting a site's FDV.
- Solana and EVM addresses are different formats (base58 32-byte vs hex 20-byte); any site showing "the same address" on both is wrong or showing a mapping.
- Hyperliquid spot and perps on meme coins are separate instruments; perp prices come from oracles/marks and don't require the token to be bridged at all ⏳ (→ 10.15).
- Bridging a token with transfer taxes or Token-2022 extensions can fail or mis-account, because bridge contracts assume amounts in = amounts locked.
- Copycat tokens often launch on a second chain right after a coin trends, riding the ticker; check whether the project acknowledges any official cross-chain version at all.

**Worked example**
- *Hypothetical:* a Solana coin `$CAT` trends; a Base token named "CAT (Wormhole)" appears with $40k liquidity.
- On Basescan you find its deployer is an EOA that funded itself from a CEX an hour ago — not the Wormhole token bridge. It's a copycat, not a bridged version.
- The real bridged version, listed in the bridge's registry, has its minter set to the bridge contract and supply ≈ the amount locked on Solana.
- Its pool, however, has only $15k liquidity: selling $5k of it would move price heavily, so "being on Base" adds little real exit capacity.
- Lesson: verify address → minter → supply → liquidity, in that order, every time a coin appears on a second chain.

**Related:** → 3.10 Bridging between chains · → 10.15 Cross-chain & perps · → 17.4 Verify the contract address · → 19.11 Supply maths · → 19.14 WSOL · → 19.15 Authorities

---

## 19.25 — Transaction ordering & MEV at protocol level

**Level:** 🔴 Expert

**What it is**
- **MEV (maximal extractable value)** is profit available to whoever decides the *order* of transactions in a block: frontrunning, backrunning, sandwiching, arbitrage, liquidations and sniping all come from ordering power (→ 5.10, → 10.6).
- **Ethereum L1:** users broadcast to a public mempool; specialised **searchers** build bundles; **builders** assemble full blocks to maximise fees + MEV; **relays** pass blocks to the **proposer** (the validator chosen for that 12-second slot) via MEV-Boost (proposer–builder separation). Within a block, order is whatever the winning builder chose.
- **Base and other OP-stack L2s:** a single **sequencer** orders transactions; there is no public mempool, and ordering is largely by priority fee with fast block times (2s blocks, with sub-second "Flashblocks" pre-confirmations on Base ⏳). Sandwiching is harder without a mempool, but spam-based backrunning and sniping are common.
- **BNB Chain:** a public mempool and a validator/builder MEV marketplace, with block times reduced to sub-second in 2025 upgrades ⏳; sandwiching of PancakeSwap trades has historically been widespread.
- **Solana:** no global mempool. A known **leader schedule** assigns each validator consecutive slots (4 slots of ~400ms); transactions are forwarded directly to the current/upcoming leaders over QUIC. The scheduler favours higher priority fee per compute unit, but ordering is not a strict auction.
- **Jito** (a widely run Solana validator client ⏳) adds a block engine where searchers submit **bundles**: up to 5 transactions executed sequentially and atomically, with a tip to Jito tip accounts. Bundles are how devs launch-and-buy atomically and how many bots land trades.
- Jito shut down its public mempool stream in March 2024 to curb sandwiching, but sandwiching on Solana continued through other private channels and validator-level behaviour; the Solana Foundation has removed validators from its delegation programme over sandwiching ⏳.
- Fees: Ethereum EIP-1559 burns the base fee and pays the priority tip to the proposer; Solana charges 5,000 lamports per signature (half burned) plus a priority fee that, since SIMD-0096 (2025), goes fully to the validator ⏳.

**What it's used for**
- Understanding why your buy got a worse price than quoted (sandwich), why your launch was sniped in block 0, and why priority fees/tips spike during hype.
- Recognising atomic bundles in forensics: many wallets buying in the creation transaction's slot/block is an ordering artefact, not organic demand (→ 17.10).
- Choosing execution settings and routes that reduce MEV exposure.

**How to use it**
1. To check for a sandwich on EVM, open the block containing your swap and look at the transactions immediately before and after it on the same pool: a buy right before and a sell right after by the same address (or contract) = sandwich.
2. On Solana, open your transaction's slot on an explorer and scan for the same pool being traded by one wallet immediately before and after you within the slot; also look for bundle tip transfers.
3. Quantify it: your actual fill vs. the quote; the attacker's profit ≈ their sell proceeds − buy cost − fees.
4. Reduce exposure: tight slippage (but not so tight that you fail constantly), smaller orders, private/MEV-protected RPCs on Ethereum (e.g. Flashbots Protect, MEV Blocker ⏳), and on Solana, wallets/terminals offering MEV protection or sending via bundles ⏳.
5. For launch forensics, list all buys in the creation block/slot and in the next few; check whether they were in the same bundle (Jito tip in the same bundle, identical fee patterns, shared funding).
6. On Solana, set compute-unit limit close to what you need: priority fee is charged on the *requested* limit × price, so overstating the limit wastes SOL.

**Why it's good**
- Arbitrage MEV keeps prices consistent across pools and chains; without it, every new pool would drift from the market.
- Bundles give honest users atomicity (e.g. "buy only if my other transaction lands") and inclusion guarantees.
- Transparent fee markets let you pay for priority when it matters instead of relying on luck.
- MEV-protected routes can return some value to users (backrun rebates on some Ethereum services ⏳).

**Why it's bad / risks / limitations**
- Sandwiches are a hidden tax on every swap with loose slippage; meme coins (thin pools, high slippage settings) are prime targets.
- Atomic bundles let insiders acquire large supply at the very first price while looking like many independent buyers.
- Fee and tip wars during hype make small trades uneconomic and transactions unreliable.
- Ordering power concentrates in a few builders (Ethereum) or in validators running particular clients (Solana), creating trust and censorship concerns.
- MEV "protection" services are themselves trusted intermediaries whose policies and coverage change ⏳.

**Expert notes**
- Sandwich maths: the attacker's maximum extraction is bounded by your slippage tolerance; with constant-product pools, they choose a frontrun size that pushes price to just inside your `amountOutMin`.
- On Ethereum, transactions with identical priority fee have no protocol-defined order; builders' ordering is private logic — "first in mempool" means nothing once a builder is involved.
- Uniswap V3 **JIT liquidity**: searcher mints a concentrated position immediately before a large swap and burns it after, capturing most of that swap's fees; it is visible as Mint → Swap → Burn on the same pool in one block.
- Solana's leader rotation means a transaction sent to the wrong leader or arriving late misses its window; stake-weighted QoS gives staked RPC connections more bandwidth, which is why paid "staked" RPCs land trades more reliably ⏳.
- Solana write locks: all buys of one hot pump.fun coin write to the same bonding-curve account, so they serialise; in a busy slot, only the highest-paying subset gets in.
- Jito bundles are all-or-nothing and execute in the order given; a create + dev buy + 4 sniper wallets in one bundle is the classic "bundled launch" fingerprint ⏳.
- Jito has introduced newer block-building designs (e.g. BAM, the Block Assembly Marketplace, announced 2025) that may change ordering and MEV visibility on Solana ⏳.
- Backrunning a big buy (arbitrage between PumpSwap and a Meteora pool, for example) is benign MEV; it appears as a bot trading both pools right after the big trade.
- On L2s, MEV shifts toward latency and spam: bots send many cheap transactions to be first after a liquidity add, which is why `enableTrading` blocks on Base are crowded.

**Worked example**
- *Hypothetical Solana sandwich:* pool has 200 SOL / 100M tokens. You buy with 5 SOL at 10% slippage.
- A bot front-runs with 8 SOL (getting ~3.85M tokens, fees ignored), pushing price up; your 5 SOL now buys ~2.26M tokens instead of the ~2.44M you were quoted — about 7.5% fewer, still inside your 10% slippage, so your transaction succeeds.
- The bot then sells its ~3.85M tokens back into the pool (now 213 SOL / ~93.9M tokens) right after you and receives ~8.38 SOL: ~0.38 SOL profit before fees and tip, taken from your fill.
- On the explorer, you'd see bot buy → your buy → bot sell on the same pool in one slot, often with a tip transfer.
- With 1% slippage, the front-run would have pushed you past `min_out`, your transaction would have failed, and the bot's attack would not have been profitable.

**Related:** → 5.9 Priority fees & tips · → 5.10 MEV & sandwich protection · → 9.6 Bundled launches · → 10.6 MEV in depth · → 10.7 Bundle forensics · → 17.10 Bundle detection · → 19.8 Transactions & finality · → 19.19 Swap anatomy

---

## 19.26 — The life of a meme coin at protocol level, start to finish

**Level:** 🔴 Expert

**What it is**
- This topic stitches Part 1 and Part 2 together: every stage of a meme coin's life as the actual accounts, instructions, contracts and events involved — first for a Solana pump.fun-style coin, then for an EVM (Uniswap V2-style and launcher-style) coin.
- Exact instructions, account names and fees vary between launchpad versions; treat the sequences below as the documented typical flow ⏳ and confirm against the specific coin's transactions.

**Lifecycle A — Solana, pump.fun-style**
1. **Off-chain preparation:** the creator uploads an image and a metadata JSON (name, symbol, description, image link, socials) to storage such as IPFS; the resulting URI will go into the on-chain metadata. The creator wallet is funded — its funding source is the first forensic clue (→ 17.12).
2. **Mint keypair:** a fresh keypair is generated for the mint address; pump.fun mints usually end in `…pump` because the platform grinds vanity addresses ⏳. The mint keypair must co-sign the creation transaction.
3. **Create transaction:** one transaction calls the launchpad's `create` instruction, which via CPIs creates the 82-byte mint account (System `CreateAccount` + `InitializeMint2`, 6 decimals, mint authority = program PDA, no freeze authority), creates the bonding-curve PDA and its ATA, and creates the Metaplex metadata account with the name, symbol and URI ⏳.
4. **Supply and revoke, same transaction:** the program `MintTo`s the full 1,000,000,000 tokens (raw 10¹⁵) into the bonding-curve ATA, then `SetAuthority(MintTokens → None)`. From this moment supply is fixed forever. A `CreateEvent` is emitted.
5. **Optional dev buy / bundle:** the creator can append a `buy` in the same transaction, or submit a Jito bundle of create + several buys from other wallets that execute atomically in the creation slot (→ 19.25, → 17.10).
6. **Curve trading:** each `buy` moves SOL from the buyer to the bonding-curve account and fee accounts (System transfers) and moves tokens from the curve's ATA to the buyer's ATA (Token transfer signed by the curve PDA). First-time buyers also create their ATA (~0.002 SOL rent). Each trade updates the virtual/real reserves and emits a `TradeEvent`.
7. **Sells on the curve** run in reverse: tokens go back into the curve's ATA, SOL leaves the curve account to the seller minus fees. Price falls along the same `x·y=k` curve (→ 10.3).
8. **Creator fees:** under 2025+ fee models, a share of trading fees accrues to a creator vault that the creator can claim — visible as claim transactions from the dev wallet ⏳.
9. **Completion:** the buy that takes `real_token_reserves` to zero sets `complete = true` and emits a `CompleteEvent` (historically at ~85 real SOL with original parameters ⏳). Further curve trades fail.
10. **Migration:** a migration transaction withdraws the curve's SOL and the reserved tokens (~206.9M under the historical parameters) and creates a **PumpSwap** pool: pool state account, LP mint, base and quote vaults owned by the pool authority PDA. Tokens and wrapped SOL are deposited; the LP tokens are burned or otherwise made non-withdrawable ⏳. (Before March 2025 this step created a Raydium AMM v4 pool with a migration fee and LP burn.)
11. **AMM phase:** trading now runs through the PumpSwap program; aggregators (e.g. Jupiter) route through it; anyone can create additional pools (Meteora DLMM, Raydium CPMM…) for the same mint, and arbitrage bots keep them aligned (→ 19.18).
12. **Visibility layer (off-chain):** data sites index the pool; teams or communities may pay for DexScreener profiles/boosts (→ 11.10). None of this changes on-chain state.
13. **Maturity events:** large transfers to CEX deposit addresses signal listings (→ 7.10); bridged or NTT versions may appear on other chains (→ 19.24); perps may list on derivatives venues (→ 10.15).
14. **Decay or revival:** volume fades; holders sell, `Burn` dust and `CloseAccount` to reclaim rent; the mint account, its fixed supply and the pool persist forever on-chain. A CTO (→ 4.14) can revive social activity, but the protocol objects never change.

**Lifecycle B — EVM, classic Uniswap V2-style (Ethereum/Base/BNB)**
1. **Write/copy and compile** an ERC-20 (often OpenZeppelin-based, sometimes a tax template). Deployer wallet funded — again the first forensic clue.
2. **Deploy:** a contract-creation transaction (no `to` address) runs the constructor; the contract address is derived from deployer + nonce (`CREATE`) or from a salt (`CREATE2` via a factory). The constructor typically `_mint`s the whole supply to the deployer, emitting `Transfer(0x0 → deployer, totalSupply)`; many templates also call `factory.createPair(token, WETH)` here, emitting `PairCreated`.
3. **Verify source** on the explorer (→ 19.22). Not doing so is itself a signal.
4. **Approve and add liquidity:** deployer calls `approve(router, amount)` then `router.addLiquidityETH(token, amount, minToken, minETH, to, deadline)` with ETH attached. The router transfers tokens and WETH into the pair; `pair.mint` issues LP tokens to `to` and 1000 raw LP to `address(0)`; `Mint` and `Sync` events fire.
5. **Open trading:** tax/limit templates gate trading behind `openTrading()`/`enableTrading()`; often the same owner call adds liquidity and opens trading. The first block after this is where snipers (via private builder bundles or L2 priority fees) buy.
6. **LP handling:** the LP tokens are either sent to `0x…dEaD`/`0x0` (permanent burn) or deposited into a locker with an unlock date (→ 19.16). Kept in the deployer wallet = rug-able.
7. **Renounce:** `renounceOwnership()` emits `OwnershipTransferred(deployer → 0x0)`; templates often call `removeLimits()` and lower taxes first (→ 19.15).
8. **Trading phase:** swaps emit `Transfer` + `Sync` + `Swap`; tax tokens add fee-leg transfers and periodic swapbacks (→ 19.20).
9. **Growth/maturity:** aggregators route, additional V3/V4 pools may be created, bridges or OFT deployments add chains, CEX deposits appear.
10. **Decay or rug:** either the coin fades with fixed supply and a permanent pool, or — if LP or privileges remain — the deployer calls `removeLiquidityETH`, mints, raises taxes or upgrades a proxy (→ 9.2).

**Lifecycle B′ — EVM launcher variants**
1. **Bonding-curve launchers (e.g. Four.meme on BNB):** a manager contract deploys the token, holds supply and sells along a curve; at its target it adds liquidity on PancakeSwap and burns/locks the LP ⏳. Pre-graduation transfers may be restricted.
2. **Concentrated-liquidity launchers (e.g. Clanker on Base):** a factory deploys the token (often via `CREATE2`), mints the supply straight into a single-sided Uniswap V3/V4 position above the starting price, and locks the position NFT in a locker that pays LP fees to creator/protocol ⏳. There is no curve phase: buys immediately move price through the range.
3. **Hook-based launchers (e.g. Zora coins on Uniswap V4):** pools use V4 hooks to route fees and enforce launch rules ⏳; the hook contract is part of what you must read.

| Stage | Solana pump.fun-style — what to check | EVM V2-style — what to check |
|---|---|---|
| Creation | Create tx: launchpad program ID, `SetAuthority → None`, bundle in same slot? | Deploy tx: constructor mints, verified source, owner powers |
| Liquidity | Bonding-curve PDA state, real SOL, progress | `addLiquidityETH` tx, LP recipient, pair reserves |
| Safety lock | Mint/freeze `None`; no Token-2022 traps | LP burned/locked; `renounceOwnership`; no proxy |
| Graduation | `complete = true`, migration tx, PumpSwap pool + LP mint | N/A (or launcher's graduation to PancakeSwap/Uniswap) |
| Trading | `TradeEvent`s / pool vault balances | `Swap`/`Sync`, tax legs, swapbacks |
| Late life | ATAs closed, volume decay, CEX/bridge flows | Same; plus residual owner/LP risk |

**What it's used for**
- Placing any coin you're looking at on this timeline instantly tells you which risks are live: curve-phase risks (bundles, dev dumps), migration risks (graduation dumps), and pool-phase risks (LP control, taxes, upgrades).
- Building forensic narratives: "who funded the creator → who bought in the creation slot → who sold at graduation" is a lifecycle trace (→ 17.29).
- Designing alerts that fire on protocol events: `CompleteEvent`, `PairCreated`, LP transfers, `OwnershipTransferred`, `Upgraded`, large CEX deposits (→ 10.11).

**How to use it**
1. Find the **creation transaction** (Solscan "Mint" history / earliest transaction on the mint; Etherscan "Contract Creator" link) and read it fully.
2. List all trades in the creation slot/block and the next few; flag atomic bundles and shared funders.
3. Determine the coin's current **phase**: curve (Solana bonding-curve PDA not complete / EVM launcher pre-launch), just graduated, or mature pool.
4. For graduated/pooled coins, find the canonical pool, its LP control (burned, locked, held) and its reserves.
5. Check every authority layer: mint/freeze/extension authorities or owner/roles/proxy admin; metadata mutability.
6. Trace dev and top-holder flows across stages: did they sell into graduation, move to CEXs, bridge out?
7. Re-check at each new stage; a coin's risk profile changes at migration, at renounce, and at any upgrade or authority change.

**Why it's good**
- Every stage leaves immutable, public evidence; with this map you can verify a coin's history in minutes instead of trusting narratives.
- Standardised launchpad lifecycles (fixed supply, revoked authorities, automated graduation, burned LP) remove several classic rug mechanisms by design.
- Knowing what *should* happen at each step makes anomalies (an extra authority, an LP transfer, an upgrade) stand out.

**Why it's bad / risks / limitations**
- The protocol-level lifecycle says nothing about people: bundled supply, coordinated KOL dumps and wash trading all run *on top* of a perfectly standard lifecycle.
- Launchpad mechanics, fee splits and migration destinations change frequently; a trace interpreted with last year's assumptions can mislead ⏳.
- Some stages are off-chain (metadata hosting, DexScreener profiles, CEX listings) and can disappear or be altered independently of the chain.
- Multi-pool and multi-chain coins have several parallel lifecycles that data sites may merge incorrectly.

**Expert notes**
- On Solana, the creation transaction is the single most informative transaction: program, mint, authorities, dev buy, and (for bundles) the identities of the first buyers are all in it or its slot.
- On EVM, the deployer's nonce history shows previous tokens deployed from the same wallet — a quick serial-rugger check (→ 17.12).
- Metadata URIs pointing to mutable hosting (a normal web server rather than content-addressed storage) mean the image/description can change even when on-chain metadata is immutable.
- Graduation transactions are public and predictable; bots watch curve progress and position for the migration, which is why price often spikes then dumps around it (→ 18.10).
- After migration on Solana, the bonding-curve account still exists with `complete = true`; old tools that read it will show a stale "price" — always read the pool.
- EVM tokens whose pair was created in the constructor may be "pre-traded" by bots calling the pair directly the moment liquidity lands; trading gates in the token are the only defence, and they are also the honeypot mechanism — the dual-use problem.
- A coin's *protocol* life never ends: the mint/contract and pool persist forever, so "dead" coins can be revived, airdropped to, or used for spoofing and dust attacks years later.
- When reconstructing a full lifecycle at scale, combine: creation transaction, event streams (→ 19.23), pool reserves over time, authority/owner changes, and funding-graph analysis (→ 17.13).
- Base launchers' locked LP positions still earn fees; the creator's fee claims become a revenue stream visible on-chain, which changes dev incentives versus a burned-LP pump.fun coin (→ 4.15).

**Worked example**
- *Hypothetical Solana coin `$MOSS`:* Slot S: creation tx by wallet C (funded 20 minutes earlier from a CEX). Same slot: Jito bundle with 4 buys from wallets W1–W4, each funded by C an hour earlier → ~18% of supply bundled.
- Slots S+1…S+9,000 (~1 hour): 1,400 `TradeEvent`s; curve completes at slot S+9,050 with ~85 SOL raised; `complete = true`.
- Migration tx at S+9,051 creates a PumpSwap pool; LP mint supply goes to zero via burn; reserves ≈ the reserved tokens and the migrated SOL ⏳.
- Within 30 slots, W1–W4 sell 15% of supply into the new pool; price falls 55% — a graduation dump visible as four large sells on PumpSwap.
- *Hypothetical EVM coin `$OAK` on Base:* deploy (constructor `createPair`) → `addLiquidityETH` (3 ETH + 80% supply) in block B → `openTrading()` in block B+1 with 7 buys in that block → LP sent to `0x…dEaD` in B+40 → `renounceOwnership()` in B+60. Renounced and LP-burned — but 7 block-one buyers hold 22% of supply, so the remaining risk is a coordinated dump, not a contract rug.

**Related:** → 1.13 Meme coin lifecycle · → 4.5 pump.fun · → 4.6 Graduation · → 4.9 Pools & seeding · → 4.10 LP burning · → 17.3 Anatomy of a rug timeline · → 17.29 Forensic post-mortems · → 18.10 Graduation dynamics · → 19.1 What exists on-chain · → 19.17 Launchpad internals · → 19.18 AMM pools

---

## Part summary — key takeaways

- ERC-20 is only an interface: six functions and two events. Everything dangerous in an EVM meme coin lives in what the contract does *besides* that interface, usually in `_update`/`_transfer`.
- Classic SPL tokens share one audited program, so they cannot hide transfer logic; their risks are authorities, holders and liquidity. Token-2022 reintroduces programmable risk through extensions — always check the mint's owner program.
- "Renounced" must be checked layer by layer: `Ownable` owner, roles, hard-coded privileged addresses, proxy admin, Solana mint/freeze/extension authorities, and metadata update authority.
- True burns reduce supply (EVM `Transfer` to `0x0` via `_burn`, Solana `Burn`); dead-address parking does not. LP burned stops pool withdrawals, not dumps.
- Launchpad curves are readable state: virtual/real reserves and a `complete` flag. Compute price, progress and fills yourself instead of trusting a progress bar.
- Pools differ structurally: V2 LP tokens, V3/V4 position NFTs, V4 hooks, Solana pool PDAs and vaults. Who controls the LP position is a different question in each.
- Every swap is a multi-step atomic transaction; your `amountOutMin`/`min_out` is the only protection you sign, and loose values invite sandwiches.
- Tax tokens are custom transfer code on EVM (often uncapped and owner-adjustable) versus capped, delayed, protocol-enforced Token-2022 transfer fees on Solana.
- Proxies make tokens upgradeable; read the EIP-1967 slots, the admin's owner and `Upgraded` history. An upgradeable meme coin is a trust-me token.
- Verified source proves *what* runs, not that it is safe. Read state variables, constructor, transfer path, privileged functions and external calls; diff against known templates.
- Events are claims, state is truth. Check emitting addresses and confirm against balances; fake `Transfer` events are a real attack.
- A token on another chain is a different token. Verify address, minter (bridge vs EOA), supply and liquidity per chain.
- Ordering power creates MEV: builders/relays on Ethereum, sequencers on L2s, leaders and Jito bundles on Solana. Bundles explain many "organic-looking" launch buys.
- Every coin's life is a sequence of on-chain stages — creation, curve/liquidity, graduation, pool trading, decay — each with specific checks. Re-check risk at every stage change.
- Anything marked ⏳ (program layouts, fees, platform mechanics, tool commands) changes; verify against live on-chain state before relying on it.

## Quick-reference card

| Need | EVM (Ethereum/Base/BNB) | Solana |
|---|---|---|
| Token code | Each token's own contract (read verified source) | Shared SPL Token (`Tokenkeg…`) or Token-2022 (`Tokenz…`) |
| Supply | `totalSupply()` (`0x18160ddd`) | Mint `supply` (u64 at byte 36) |
| Decimals | `decimals()` (`0x313ce567`) | Mint byte 44 |
| Can mint more? | Search `_mint` outside constructor; owner/roles; proxy | `mint_authority` must be `None` |
| Can freeze/block? | Blacklists, trading gates, `_update` reverts | `freeze_authority` `None`; no `DefaultAccountState` frozen; no `PermanentDelegate` |
| Taxes | Custom code; simulate buy/sell | Token-2022 `TransferFeeConfig` (bps, max fee, epoch delay) |
| Upgradeable? | EIP-1967 impl slot `0x3608…2bbc`, admin slot `0xb531…6103`, `Upgraded` events | Token: no (data only); check hook/launchpad program upgrade authority |
| Renounced? | `owner()` = 0 **and** no roles/hard-coded admins/proxy admin | All authorities `None`; metadata `is_mutable = false` |
| Burn proof | `totalSupply` falls; `Transfer(… → 0x0)` | `Burn`/`BurnChecked`; mint `supply` falls |
| LP control | V2 LP token holders; V3/V4 position NFT `ownerOf` | Pool LP mint holders/burns; lock accounts |
| Price | V2 `getReserves()`; V3 `slot0().sqrtPriceX96` | Pool vault balances; curve virtual reserves |
| Transfer event | topic0 `0xddf252ad…b3ef`, 3 topics for ERC-20 | Pre/post token balances; program events/inner instructions |
| Swap sanity | `amountOutMin`, deadline, log order Deposit→Transfer→Transfer→Sync→Swap | Compute budget → ATA/WSOL → swap (`min_out`) → close WSOL → tip |
| MEV check | Same pool, attacker tx right before & after you in the block | Same pool, wallet before & after you in the slot; Jito tips |

```text
Key formulas
V2 out      = (in·997·Rout) / (Rin·1000 + in·997)
V3 price    = (sqrtPriceX96 / 2^96)^2 · 10^(dec0 − dec1)      (token1 per token0)
Curve price = (virtual_sol / 1e9) / (virtual_tokens / 1e6)    (SOL per token, pump-style, 6 dp)
Curve out   = vT − (vS·vT) / (vS + SOL_in_after_fee)
Priority fee (Solana) = CU_limit × CU_price(µlamports) / 1e6 lamports  (+ 5,000 lamports per signature)
ATA         = PDA(ATA_program, [wallet, token_program, mint])
```

**Not financial advice.** Protocol knowledge reduces *technical* risk; it does not make any meme coin safe.
