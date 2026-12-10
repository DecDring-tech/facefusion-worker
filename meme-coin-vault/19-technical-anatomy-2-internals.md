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
