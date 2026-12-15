# keys folder — PRIVATE

The first time you press START, two files are created here:

| File | What goes in it |
|---|---|
| `wallet secret key.txt` | `PHANTOM_SECRET_KEY=` your Phantom wallet's private key (leave blank for paper mode) |
| `api keys required.txt` | `HELIUS_API_KEY=` (required for live), `PUMPPORTAL_API_KEY=` (optional) |

These `.txt` files are blocked from git (see `.gitignore`), so they are never uploaded to GitHub.
**Never** paste these keys into a chat, email, Discord or website. Anyone with the secret key owns the wallet.

Use a **brand-new Phantom account** that holds only money you can afford to lose.
