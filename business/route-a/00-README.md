# Route A — the roofer kit, sold by a commission-only rep

**What this is:** everything needed so that Dec does not have to sell. A self-employed rep sells the
"Never-Miss-a-Job Kit" (see `../01-trades-ai-services-research.md` §3.1) to roofers and other trades.
Claude does the delivery work (website copy, Google Business Profile posts, text templates, monthly
reports) inside accounts that are in Dec's name. Dec's only jobs are the ones the law says a person must do.

**Honest status:** nothing here is proven yet. It becomes "proven" only when real roofers have paid for
3 months and stayed. Until then treat every number as an estimate.

## Who does what

| Job | Who | Why |
|---|---|---|
| Open accounts (GoHighLevel or Twilio, domain, bank, Stripe/GoCardless), sign contracts, take payments | **Dec** | Claude can't own accounts, sign contracts or hold money. Accounts must be in a real person's name. |
| Register as sole trader with HMRC; pay ICO fee (£52/yr) | **Dec** (15 min online each) | Legal requirement. |
| Find and sign a rep | **Dec** posts the ad (`04-recruitment-ad.md`); Claude screens replies if Dec pastes them in | |
| Sell to roofers (visits, calls, merchants, trade groups) | **Rep** | Uses `01-pitch.md` and `02-objections.md` |
| Build each client's kit: site copy, GBP set-up text, posts, text templates, monthly report | **Claude** | `06-setup-guide.md` | Click-by-click tool set-up: GoHighLevel or a cheap DIY stack (Twilio + Make + Carrd), costs, tests, what can go wrong |
| `leaflet.html` | A5 leave-behind leaflet for the rep (print to PDF) |
| `demo-site/index.html` | Example roofer website for demos |
| `example-client/` | A full worked example for a FICTIONAL roofer: what a client gets in week 1 |
| `client-templates/` |
| Click "publish"/"send" inside the tools | **Dec**, about 10–20 min per new client | Claude has no logins to Dec's tools unless Dec connects them. |

## Files

| File | What it is |
|---|---|
| `01-pitch.md` | 5-minute pitch and demo script for the rep |
| `02-objections.md` | The 15 objections roofers will give, with honest answers |
| `03-rep-agreement.md` | Commission-only rep agreement (template — get it checked) |
| `04-recruitment-ad.md` | Ad to find a rep, where to post it, how to screen |
| `05-onboarding-checklists.md` | Rep onboarding, client onboarding, first-30-days |
| `client-templates/` | Client agreement, intake form, text messages, Google posts, website copy, monthly report |

## The money, per client (estimates, no VAT while under £90k turnover)

| | Founding (first 3) | Standard |
|---|---|---|
| Setup paid by roofer | £195 | £395 |
| Monthly paid by roofer | £149 | £149 |
| Rep commission (30% of setup + 30% of first 3 monthly payments) | £58.50 + £134.10 = **£192.60** | £118.50 + £134.10 = **£252.60** |
| Dec keeps in first 3 months, before tool costs | £195 + £447 − £192.60 = **£449.40** | £395 + £447 − £252.60 = **£589.40** |
| Dec keeps per month after month 3, before tool costs | £149 | £149 |

Tool costs: ~£75/month (GoHighLevel Starter, up to 3 clients) or ~£230/month (Unlimited), plus ~£5–£10/client
for texts and numbers. So the business **loses money until about 2 clients**, and makes roughly £1,100/month
at 10 clients (see research §5.1). Those are targets, not promises.

## Rules that must never be broken
- No cold marketing emails or texts to sole traders (PECR). Calls only to numbers not on TPS/CTPS. In-person is fine.
- No fake reviews, no "review gating" (only asking happy customers), no promises of a number of leads or jobs.
- The rep must say they are a self-employed agent selling on Dec's behalf.
- Every text sent to a roofer's customers carries an opt-out ("Reply STOP").
