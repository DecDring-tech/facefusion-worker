# 06 — Setup guide: building the Never-Miss-a-Job Kit (click by click)

**For:** Dec. You open the accounts. You don't need to be technical. Follow the steps in order.
**Checked:** 18 Dec 2026 ⏳. Prices and menu names change often. Anything marked ⏳ was true on that date.
Anything marked **[UNVERIFIED]** I could not confirm from an official page. Check it on screen as you go.
**Money:** prices are in US dollars (that's how GoHighLevel and Twilio bill). GBP is approximate at
**$1 ≈ £0.76** [UNVERIFIED rate: check xe.com on the day]. Your card provider may add a 0–3% foreign-currency fee.

What each roofer gets (from `00-README.md` and research §3.1):
1. **Missed-call text-back** on a UK number.
2. **Review request texts** after every job, to **every** customer. No "review gating".
3. **A simple website** with a quote form that texts the roofer.
4. **Google Business Profile (GBP)** managed by you, owned by the roofer.

---

## 0. Pick your option (5 min read)

| | **Option A: GoHighLevel (GHL)** | **Option B: DIY (Twilio + Make + Carrd)** |
|---|---|---|
| What it is | One app for everything. One "sub-account" per roofer. | Four cheap tools glued together. |
| Monthly cost to you | ~£74 for up to 3 roofers, ~£226 for unlimited, plus ~£4–£12 usage per roofer | ~£5–£8 per roofer, plus ~£9/month shared |
| Set-up difficulty | Medium. Lots of menus, but no "wiring". | Harder. More things to wire together and more to break. |
| Roofer can reply to texts in an app | Yes (LeadConnector app) | No. Replies get forwarded to his mobile as texts. |
| Copy a finished set-up to the next roofer | Yes ("snapshots") [UNVERIFIED which plan includes them] | No. Rebuild by hand each time (about 1–2 hours). |
| Best for | Demo + first clients (the research's recommendation, §1.3) | Keeping costs tiny, or if GHL won't approve your UK number |

**My advice:** start the **GHL 14-day free trial** and build a demo for a pretend "Demo Roofing" first.
Pay only when roofer #1 signs. Keep Option B as your back-up plan.

---

## 1. Have these ready before you start (15 min)

- [ ] A Google account just for the business (e.g. `dec.kit.business@gmail.com`). Use it for everything below.
- [ ] A debit/credit card in your name.
- [ ] Your passport or driving licence (photo or scan).
- [ ] Proof of your UK address less than 3 months old (utility bill, council tax, bank statement) as a PDF/photo.
- [ ] Your mobile number (must be a real mobile, not a Twilio/GHL number — the KYC forms ask for this).
- [ ] For each roofer: the filled-in intake form (`client-templates/02-intake-form.md`), their mobile number,
      their trading name and address, and **their** ID + proof of address if you buy a UK *local* (01/02) number for them (see A3).

---

# OPTION A — GoHighLevel

### A1. Open the GHL account (20 min)

1. Go to [gohighlevel.com/pricing](https://www.gohighlevel.com/pricing).
2. Pick **Starter** ($97/month ≈ £74, up to 3 client sub-accounts) ⏳. You get **14 days free** ⏳.
   - **Unlimited** is $297/month ≈ £226 and allows unlimited sub-accounts ⏳. Move to it at client #4.
   - Ignore "Founder/SaaS" ($497). You don't need it.
3. Enter your name, email, mobile and card. Billing starts automatically when the trial ends unless you cancel.
   Phone/text usage is charged even during the trial ([pricing page FAQ](https://www.gohighlevel.com/pricing)).
4. Answer the set-up questions. Say you're an agency serving "home services / trades".
5. Set a calendar reminder for **day 12** of the trial: decide to pay or cancel.

**Test it**
- [ ] You can log in and see the **Agency view** (left menu shows "Sub-Accounts").
- [ ] You've had the welcome email.

### A2. Create a sub-account for each roofer (10 min each)

1. Agency view → **Sub-Accounts** → **+ Create Sub-Account**.
2. Choose **Blank** (or your demo snapshot once you have one).
3. Enter the roofer's trading name, address, phone, website (if any), and time zone **Europe/London**.
4. Open the new sub-account (click its name, or use "Switch to sub-account").
5. **Settings → My Staff / Team → Add employee**: add the roofer as a **User** with his real mobile number.
   He needs this so his text alerts arrive and he can use the **LeadConnector** app [UNVERIFIED exact menu name].
6. Do the same for your demo: "Demo Roofing", your own mobile.

**Test it**
- [ ] You can switch between Agency view and the sub-account.
- [ ] The roofer is listed as a user with the right mobile in +44 format.

### A3. Get a UK phone number (30 min of clicking + 1–5 days waiting)

**Why this step is slow:** since 30 Sept 2024 every UK number used for texts or calls must be linked to an approved
"Regulatory Compliance bundle" (proof of who uses the number). Texts from foreign numbers to UK mobiles are blocked
([GHL UK compliance article](https://help.gohighlevel.com/support/solutions/articles/48001240411), [GHL UK KYC article](https://help.gohighlevel.com/support/solutions/articles/155000002831-know-your-customer-kyc-in-the-united-kingdom), updated 7 Oct 2026 ⏳).

**"A2P 10DLC" is a US-only registration. Ignore any GHL banner asking for it.** You are not texting US numbers.

**Which kind of UK number?**

| Number type | Looks like | Paperwork (individual) | Paperwork (business) | Price ⏳ |
|---|---|---|---|---|
| **Mobile (recommended)** | 07… | Name, ID (passport/licence), address anywhere | Business details, no documents | ~$2.50/mo ≈ £1.90 |
| Local | 01…/02… | ID + **UK** address **with proof** (utility bill etc.) of the actual user | UK business address | $1.15 or $3.50/mo (Twilio's page shows both) |

Sources: [Twilio UK regulatory guidelines](https://www.twilio.com/en-us/guidelines/gb/regulatory), [Twilio UK voice pricing](https://www.twilio.com/en-us/voice/pricing/gb), [Twilio UK SMS pricing](https://www.twilio.com/en-us/sms/pricing/gb) (marked current Nov 2026). GHL says its LC Phone prices "match Twilio's rates" ([LC Phone pricing guide](https://help.gohighlevel.com/support/solutions/articles/48001223556), updated 12 Oct 2026); UK rates are in a CSV at the bottom of that page.

**Use a 07 mobile number.** Less paperwork. Can text and take calls. Homeowners trust an 07 number.
Local 01/02 numbers need proof of the *actual user's* UK address — that's the roofer, not you.

**Whose details go on the bundle?** The rules say the details of the person or business that actually uses the number.
For a roofer's number that's the roofer. The simplest honest route: use **Business** type with the roofer's trading name and
address, and you as "authorised representative" only if GHL's form allows it [UNVERIFIED — GHL's article doesn't cover agency vs end-client].
Sole-trader catch: a GHL user has reported that UK **sole traders** don't get a clear option in GHL's bundle form
([GHL ideas board](https://ideas.gohighlevel.com/lcphonesystem/p/regulatory-bundle-adjustments-individuals-vs-business)).
If that happens, register as **Individual** with the roofer's own name and ID. Ask GHL support chat if stuck.

**Steps** (inside the roofer's sub-account):
1. **Settings → Phone System → Regulatory Bundle / Address** (some accounts show it as **Phone Numbers → Compliance** tab)
   ([GHL bundle article](https://help.gohighlevel.com/support/solutions/articles/48001213216), updated 18 Nov 2026 ⏳).
2. Click **+ Create** → **Regulatory Bundle**.
3. Country **United Kingdom**. Number type **Mobile**. Registrant **Business** (or **Individual**, see above).
4. Fill in every field. Upload the documents it asks for. Business type: say **"Direct customer"** for your own demo; for a
   client's number you are a **reseller/partner** — tick that and say you assign numbers to end customers (be honest here).
5. **Submit**. Watch the **Status** column. No fixed approval time is published. Allow 1–5 working days [EST].
6. When it says **Approved**: **Settings → Phone System → Phone Numbers → + Add Number**. Country UK, type Mobile.
   Tick **SMS** and **Voice**. Pick a number. Link it to the approved bundle when asked.
7. **Agency view → Billing / Wallet**: set **auto-recharge** to a low amount (e.g. top up $20 when below $10) so texts never stop.

**Test it**
- [ ] Bundle shows **Approved**.
- [ ] Number shows in Phone Numbers with SMS + Voice ticks.
- [ ] From the sub-account **Conversations**, text your own mobile. It arrives from the 07 number (not "Unknown").
- [ ] Reply "hi" from your mobile. The reply shows up in Conversations.

### A4. Missed-call text-back (30–45 min)

There are **two ways** to catch missed calls. **Pick one per roofer. Don't mix them in the first week.**

**Way 1 — "New number"** (easiest, works on any network)
The new 07 number goes on the website, Google profile, and van. GHL rings the roofer's mobile. If he doesn't pick up in 15 seconds, the caller gets a text.
- Downside: calls to his **old** number aren't covered. And every call routes through GHL, so you pay per minute on both legs (see costs).

**Way 2 — "Divert from his own mobile"** (covers the number customers already have)
The roofer's mobile diverts **only unanswered/busy/off** calls to the GHL number. Every call that reaches GHL is, by definition, a missed call → text.
- Downside: needs the divert codes in C1 to work on his network. The caller's number must come through on the diverted call (test it — see below).

#### Way 1 steps
1. Sub-account → **Settings → Phone System → Phone Numbers** → **⋮** next to the number → **Edit Configuration**
   ([GHL phone settings](https://help.gohighlevel.com/support/solutions/articles/155000006881)).
2. **Call Forwarding** tab → **External Phone Number** → roofer's mobile (+447…).
3. **Incoming Call Timeout: 15 seconds.** GHL recommends 10–20 seconds ([GHL missed-call article](https://help.gohighlevel.com/support/solutions/articles/48001239140), updated 7 Sept 2026 ⏳).
4. **Important:** the roofer's own voicemail must NOT answer before GHL's 15 seconds run out. If his voicemail picks up,
   GHL thinks the call was answered and **no text goes out** [UNVERIFIED but a common complaint]. Fix: set his phone's
   no-answer divert to 25–30 seconds (code in C1), or look for a **"call connect / whisper / press a key to accept"**
   option in the number's settings and turn it on [UNVERIFIED — not all accounts show it].
5. Leave call recording **off** (recording needs a notice to callers).
6. Save. Then do the text itself (step "Both ways" below).

#### Way 2 steps
1. Same **Edit Configuration** screen. **Do NOT forward this number back to the roofer's mobile.** That creates a loop.
   Leave forwarding empty / straight to voicemail. Upload a short voicemail greeting if you like.
2. On the roofer's phone, set the divert codes in **C1** to the GHL 07 number.
3. Then do "Both ways" below.

#### Both ways: switch on the text
1. Sub-account → **Settings → Phone System → Voice** tab → **Voicemail & Missed Call Text Back** → **Missed Call Text Back**.
2. Tick to enable → **Customize** → paste the text from `client-templates/03-text-messages.md`.
3. Send yourself a test. **Save** ([GHL article](https://help.gohighlevel.com/support/solutions/articles/48001239140)).
4. Use the built-in setting **or** a workflow, **not both** — both on = two texts per missed call.
   (Workflow version, if you prefer more control: **Automation → Workflows → + New → Start from scratch** → trigger **Call Status**
   (or **Call Details**), filter direction **Incoming**, status **No answer / Busy / Voicemail** → action **Send SMS**.
   Trigger names vary between help pages: [Call Status trigger](https://gohighlevelassist.freshdesk.com/support/solutions/articles/155000002552-workflow-trigger-call-status).)
5. Every missed call sends a text, even if the same person rings 3 times in a minute. If that's a problem, use the workflow
   version and add a filter like "tag *mctb-sent* not present" + a wait.
6. **Alert the roofer when the customer replies:** **Automation → Workflows → + New** → trigger **Customer Replied** (channel SMS)
   → action **Internal Notification** → type **SMS** → to **the roofer (user)** → message `Reply from {{contact.phone}}: {{message.body}}`
   [UNVERIFIED exact merge-field name; pick it from the "custom values" picker]
   ([Internal Notification action](https://help.gohighlevel.com/en/support/solutions/articles/155000003202)). Publish. Internal alerts cost normal SMS rates.
7. Also install the **LeadConnector** app on the roofer's phone and log him in, so he can reply from the business number.

**Test it** (use a phone that isn't the roofer's)
- [ ] Ring the number (Way 1) or his mobile (Way 2). Don't answer. Within ~30 seconds the test phone gets the text.
- [ ] The text comes from the 07 number, with the right business name and "Reply STOP".
- [ ] Reply "need a quote" → the roofer gets an alert text within a minute.
- [ ] **Way 2 only:** check the text went to the *caller*, not to the roofer. If it went to the roofer, his network
      isn't passing the caller's number through on diverts → switch to Way 1.
- [ ] Ring and **answer**. No text should go out.
- [ ] Ring with **number withheld** (dial 141 first). Nothing should go out, and nothing should break.
- [ ] Ring with the roofer's phone **switched off**. Text goes out (Way 2 needs the "unreachable" divert).

### A5. Review requests to every customer (45 min)

**First get the review link** (C2) and **manager access to his Google profile** (C3).

1. Sub-account → **Reputation → Settings → Review Link** → paste the Google review link (or connect Google under
   **Settings → Integrations → Google** with your manager account and pick his business) [UNVERIFIED exact menu].
2. **Reputation → Settings → SMS Requests** → turn on the top-right toggle. Paste the review text from
   `client-templates/03-text-messages.md`. Use the `{{reputation.review_link}}` token for the link
   ([GHL review requests article](https://help.gohighlevel.com/support/solutions/articles/48000980328-reviews-review-requests-and-the-highlevel-review-widget), updated Aug 2026 ⏳).
3. **Do not** switch on any feature that asks "How did we do?" first and only sends happy customers to Google, or sends
   unhappy ones to a private form. That is review gating. Google bans "selectively soliciting positive reviews"
   ([Google prohibited content policy](https://support.google.com/contributionpolicy/answer/7400114)). Everyone gets the same direct Google link.
4. **How the roofer says "job done"** — easiest is a tiny form on his phone:
   a. **Sites → Forms → Builder → + Add Form** → name it "Job done". Fields: customer first name, customer mobile, job type, PIN.
   b. Copy the form's share link. Send it to the roofer. On his phone: open it → Share → **Add to Home Screen**.
   c. **Automation → Workflows → + New → Start from scratch** → trigger **Form Submitted** → pick "Job done".
   d. Add **If/Else**: PIN equals your secret 4 digits (stops strangers triggering texts). "No" branch: end.
   e. "Yes" branch: **Wait** 2 hours → action **Send Review Request** → method **SMS** → add tag `review-requested`.
   f. Optional single reminder: **Wait** 5 days → **If/Else** "has left review?" isn't reliably detectable [UNVERIFIED], so
      either skip the reminder or send it to everyone once. Never more than one reminder.
   g. **Publish** (top right toggle) and **Save**.
5. Alternative: the roofer adds the customer in the LeadConnector app and taps **Send review request** [UNVERIFIED in app], or you send
   it manually from **Reputation → Requests**.

**Test it**
- [ ] Fill in "Job done" with your own mobile and the right PIN → review text arrives after the wait (set the wait to 1 min while testing, then back to 2 hours).
- [ ] Wrong PIN → nothing is sent.
- [ ] The link opens the Google "write a review" box for the right business (test on a phone, not logged in as you).
- [ ] Reply **STOP** → you get no more texts, and the contact shows as **DND** for SMS [UNVERIFIED — check the contact record].

### A6. Website + quote form + text alert to the roofer (1–3 hours)

1. Sub-account → **Sites → Websites → + New Website** → pick a simple template (or start from blank).
2. Paste the copy Claude writes from `client-templates/05-website-copy.md`. Add: click-to-call button (the 07 number from A3
   for Way 1, or his mobile for Way 2), areas covered, 6–10 real job photos, his Google reviews.
3. **Sites → Forms → Builder → + Add Form** → "Quote request": name, mobile, postcode, job type (dropdown), message,
   photo upload (optional), and a tick-box: "I agree [Business] can text or call me about this quote." Link the privacy notice (C5).
4. Drag the form onto the website page.
5. **Automation → Workflows → + New** → trigger **Form Submitted** ("Quote request") →
   action **Internal Notification** → **SMS** → to the roofer → `New quote: {{contact.first_name}} {{contact.phone}} {{contact.postal_code}}`.
6. Optional second action: **Send SMS** to the customer: "Thanks, [Name] at [Business] got your request and will call you today. Reply STOP to opt out."
7. Optional: **Wait** 3 days → quote follow-up text (template 03). Only to people who asked for a quote.
8. **Publish** the workflow and the website.

**Test it**
- [ ] Submit the form from your phone. Roofer gets the alert within a minute.
- [ ] The website looks right on a phone (most homeowners will see it on a phone).
- [ ] Click-to-call rings the right number.

### A7. Custom domain (20 min + up to 24–72 hours waiting)

1. Buy the domain (e.g. `smithroofingleeds.co.uk`) at any registrar, ideally **in the roofer's name or transferable to him**.
   GoDaddy or Cloudflare make the next step automatic ("Domain Connect") ([GHL domain guide](https://help.gohighlevel.com/support/solutions/articles/155000005132)).
2. Sub-account → **Settings → Domains & URL Redirects** → **+ Connect a domain** → Funnel/Website.
3. GHL shows the DNS records (an **A record** for the root and/or a **CNAME** for `www`). Add them exactly at your registrar.
   On Cloudflare set them to **DNS only** (grey cloud), not proxied ([GHL root/subdomain article](https://help.gohighlevel.com/support/solutions/articles/48001153720-set-up-a-root-domain-or-subdomain-for-highlevel-sites)).
4. Back in GHL click **Verify**. Then pick which website loads on the domain.

**Test it**
- [ ] `https://` address loads with a padlock, both with and without `www`.
- [ ] The form still works on the live domain.

### A8. After the demo works: save a snapshot (10 min)
Agency view → **Snapshots** → create from "Demo Roofing" [UNVERIFIED that Starter includes snapshots]. Next roofer: create the
sub-account from the snapshot, then change name, number, review link, texts. The UK bundle and number must still be done fresh.

**GHL time totals [EST]:** first demo 4–6 hours spread over a week (most of it waiting for the bundle). Each new roofer
after that: about 60–90 minutes of clicking + waiting for his bundle and his Google profile.

---

# OPTION B — Cheap DIY stack

Tools: **Twilio** (number + texts), **Twilio Studio** (missed-call text, free up to 1,000 runs/month), **Google Form + Sheet + Make.com**
(review texts), **Carrd** or **Google Sites** (website).

### B1. Twilio account (20 min)

1. [twilio.com](https://www.twilio.com) → **Sign up** → verify email and your mobile.
2. **Upgrade** the account (add card, add $20 credit). Trial accounts can only text verified numbers and add a "trial" notice [UNVERIFIED wording].
3. **Turn on 2-factor login.** Someone with your login could send texts on your card.
4. Set a low balance alert and **auto-recharge** (e.g. $20 when below $10).

**Test it**
- [ ] Console home shows "Upgraded" and a balance.

### B2. UK bundle + 07 number (30 min + wait)

Same rules as A3 ([Twilio UK regulatory](https://www.twilio.com/en-us/guidelines/gb/regulatory)). Twilio says there's no fee to register UK numbers ([GHL UK KYC FAQ](https://help.gohighlevel.com/support/solutions/articles/155000002831-know-your-customer-kyc-in-the-united-kingdom)).
Twilio added digital checks of business registration details for UK bundles in Jan 2025 ([Twilio changelog, Dec 2024](https://www.twilio.com/en-us/changelog/increased-digital-verification-for-uk-regulatory-compliance-bund)).

1. Console → **Phone Numbers → Regulatory Compliance → Bundles → Create a Regulatory Bundle** [UNVERIFIED exact menu name].
2. Country **United Kingdom**, number type **Mobile**, end-user **Business** (or **Individual**) → fill in → **Submit**.
3. When approved: **Phone Numbers → Manage → Buy a number** → Country UK → tick **Voice** and **SMS** → choose an 07 number → **Buy** → link the bundle.
4. One Twilio account can hold several bundles and numbers. Use a separate **subaccount** per roofer if you want separate bills [optional].

**Test it**
- [ ] Number shows in **Active numbers** with voice + SMS.

### B3. Missed-call text-back in Twilio Studio (45 min)

With diverts (Way 2 from A4), **every call that reaches the Twilio number is a missed call**. So the flow is simple:
answer → short message → take a voicemail → text the caller → text the roofer.

1. Console → **Studio → Flows → + Create new Flow** → name "Smith Roofing missed call" → **Start from scratch**.
2. The red **Trigger** box has three exits. Use **Incoming Call** and **Incoming Message**.
3. From **Incoming Call**, drag a **Say/Play** widget: "Sorry, Smith Roofing can't get to the phone. We'll text you now. Leave a message after the beep."
4. Then a **Record Voicemail** widget (max 60 seconds, transcription off).
5. In parallel from **Say/Play** (or after it), add **Send Message** widget "text-caller":
   - **To:** `{{trigger.call.From}}` (the caller). **From:** the Twilio 07 number.
   - **Body:** the missed-call text from template 03.
6. Then another **Send Message** widget "alert-roofer":
   - **To:** the roofer's mobile `+447…`. **Body:** `Missed call from {{trigger.call.From}}. They've been texted.`
7. From **Incoming Message** (customer replies), add **Send Message** "forward-reply":
   - **To:** roofer's mobile. **Body:** `Reply from {{trigger.message.From}}: {{trigger.message.Body}}`.
   - The roofer then rings or texts the customer from his own phone.
8. **Publish** (top of the canvas).
9. **Phone Numbers → Active numbers → (your number)** → **Voice: A call comes in → Studio Flow → this flow**. **Messaging: A message comes in → Studio Flow → this flow**. **Save**.
10. Studio is free for **1,000 flow runs a month**, then $0.0025 each ([Twilio serverless pricing](https://www.twilio.com/en-us/serverless/pricing)) ⏳. One roofer will use well under 1,000.

Make.com can do this too (Twilio webhook → Make → Twilio "send SMS"), but Studio is simpler and doesn't use Make credits.

**Test it**
- [ ] Ring the Twilio number directly from a test phone. Hear the message. Get the text. Roofer gets the alert.
- [ ] Reply to the text. The roofer gets "Reply from…".
- [ ] Then set up the divert (B4) and repeat the tests in A4 (answered, not answered, busy, phone off, withheld).
- [ ] Check **Monitor → Logs → Messaging**: status "delivered", not "failed/undelivered".

### B4. Divert the roofer's mobile to the Twilio number (10 min, with the roofer)

Use the codes in **C1**. Do it on his phone, with him there. Write down what his phone had before (`*#61#`) so you can undo it.

### B5. Review texts: Google Form → Sheet → Make → Twilio (60 min)

1. **Google Form** (in your business Google account) "Smith Roofing – job done": customer first name, mobile (+44…), PIN.
   **Responses → Link to Sheets** → create a new sheet. Send the form link to the roofer → he adds it to his home screen.
2. [make.com](https://www.make.com) → sign up. Free plan: **1,000 credits/month, 2 active scenarios, 15-minute minimum interval** ⏳.
   Core is $12/month ≈ £9 (unlimited scenarios, 1-minute interval) ([Make pricing](https://www.make.com/en/pricing)).
   You'll need **Core** from roofer #2 or #3, because each roofer needs a scenario.
3. **Create a new scenario** → first module **Google Sheets → Watch New Rows** → connect your Google account → pick the sheet.
4. Add a **Filter** on the link: PIN equals your secret. (Also: mobile starts with `+447` or `07`.)
5. Next module **Twilio → Create a Message** [UNVERIFIED exact module name] → connect with your Twilio **Account SID** + **Auth Token**
   (Console home) → From: the roofer's 07 number → To: the mobile column → Body: the review text with his Google review link.
   If the roofer types `07…`, add a Make text function to change the leading `0` to `+44`.
6. Schedule: every 15 min (free) or every few minutes (Core). Turn the scenario **ON**.
7. STOP replies come into the Twilio number → the B3 flow forwards them to the roofer. You also need Twilio to block
   further texts to that person — see C4.

**Test it**
- [ ] Submit the form with your mobile → review text within 15 minutes.
- [ ] Wrong PIN → nothing sent.
- [ ] The link opens the right Google review box.
- [ ] Make's **History** tab shows green ticks. Twilio log shows "delivered".

### B6. Website + quote form (2–3 hours per roofer)

**Carrd (cheapest proper option):** **Pro Standard $19/year ≈ £14.50 for 10 sites**, includes custom domains and forms ⏳
([Carrd Pro](https://carrd.com/pro)). Pro Lite has no forms or domains — don't buy it.
1. [carrd.co](https://carrd.co) → sign up → **Choose a template** (pick a one-page "landing" one).
2. Paste the website copy. Add a **Button** with link `tel:+447…`. Add an **Image gallery**.
3. Add a **Form** element → type **Contact** → fields as in A6 step 3 → delivery to **the roofer's email** (and yours).
   Text alerts from the form need a webhook to Make ("Send to URL") [UNVERIFIED whether that's Pro Standard or Pro Plus].
   Simpler: email to the roofer is fine to start. Many roofers check email less — tell him.
4. **Publish** → then **Settings → Domain** to connect his domain (Carrd shows the DNS records).

**Google Sites (free):** sites.google.com → **Blank** → build the page → embed a **Google Form** for quotes (Insert → Forms).
The form → Sheet → Make → Twilio text to roofer works the same as B5. Custom domain: **Settings → Custom domains → Start setup**;
you verify the domain with a TXT record and can wait up to 48 hours ([Google Sites custom domain](https://support.google.com/sites/answer/9068867)).
Warning: features that need a Google login may not work on a custom domain — test the form after connecting.

**Framer:** looks nicer, costs more per site [UNVERIFIED current UK price]. Only worth it if the roofer wants a "posh" site.

**Test it**
- [ ] Site loads on the domain with a padlock, on a phone.
- [ ] Quote form arrives (email and/or text) within 15 minutes.

**DIY time totals [EST]:** first set-up 5–8 hours. Each new roofer about 2–3 hours of clicking + waiting for bundle and Google profile.

---

# C. Shared steps (both options)

### C1. UK divert codes for the roofer's mobile (10 min) ⏳

These are standard GSM codes. Most UK networks accept them, but not always (see notes). Type them in the phone's dialler and press call.
Use the number in **international format**: `07700 900123` becomes `+447700900123`.

| What | Code | Notes |
|---|---|---|
| **Check what's set now (do this first, write it down)** | `*#61#` (no answer), `*#62#` (unreachable), `*#67#` (busy) | The number shown is usually his voicemail. You'll need it to undo. |
| Divert when **not answered** | `**61*+447XXXXXXXXX**25#` | `25` = ring for 25 seconds first (5–30, in steps of 5). Some networks want `*11*25#` instead of `**25#`. Without the time: `**61*+447XXXXXXXXX#` |
| Divert when **busy / he presses decline** | `**67*+447XXXXXXXXX#` | |
| Divert when **phone off / no signal** | `**62*+447XXXXXXXXX#` | Important on roofs and in dead spots. |
| Cancel the no-answer divert | `##61#` | |
| Cancel all conditional diverts | `##004#` | His voicemail may need setting back up — ring his network if so. |

**Never** use the "forward ALL calls" setting (iPhone **Settings → Phone → Call Forwarding**, or `**21*`). That sends every call to the text-back and he'd never ring.

Network notes ⏳ (forum reports, not official — **[UNVERIFIED]**):
- **Vodafone:** official help page covers setting divert times with `**61*` codes ([Vodafone call diverts](https://www.vodafone.co.uk/support/articles/how-do-i-manage-call-diverts----d0f09e55-4aae-4adc-89b0-5ee77d7b7111)).
- **EE:** some users say no-answer diverts to non-voicemail numbers fail by code; others say `**61*number*11*25#` works
  ([EE community](https://community.ee.co.uk/t5/Mobile-Services/Call-Divert-Not-Voicemail/td-p/1630581)). If it fails, ring **150** and ask EE to set "divert on no reply" to the number.
- **Three:** a 2024 user report says the codes stopped working ([Three community](https://community.three.co.uk/t5/Network/Forwarding-divert/m-p/26678)). Use the Three app or ring them.
- **O2 / giffgaff / Tesco / Sky / Lyca etc.:** usually standard codes; test.

**Does the roofer pay for diverted calls?** Yes, usually: a diverted call is billed to him like a call he made to that number.
On EE pay monthly it comes out of his allowance if a normal call to that number would ([EE price guide, Nov 2026](https://ee.co.uk/content/dam/help/terms-and-conditions/price-plans/mobile/_ee-pay-monthly-standard-and-non-standard-price-guide-4th_November_2026.pdf)).
Vodafone: uses his plan; charged only if he's out of minutes or roaming ([Vodafone](https://www.vodafone.co.uk/business/help/mobile-services/manage-call-diverts)).
Most unlimited-minute plans include UK 07 numbers, so it's usually **£0** — but **tell him to check** and put it in the client agreement.
This is one more reason to use a **07** number, not 03/08.

**Test it**
- [ ] `*#61#` now shows the GHL/Twilio 07 number.
- [ ] All the A4 tests pass. Especially: the text goes to the **caller**, not to the roofer.

### C2. Get the Google review short link (5 min)

1. The roofer (or you, as manager) opens his **Business Profile**: search his business name on Google while logged in, or use the Google Maps app.
2. Click **Read reviews** → **Get more reviews** (Google sometimes calls it **Ask for reviews** or **Share review form**) → **Copy link**
   ([Google help: review link or QR code](https://support.google.com/business/answer/16816815)).
3. The link usually looks like `https://g.page/r/XXXXXXXX/review`. Do **not** use the normal "Share" button on Maps — that links to the profile, not the review box.
4. The same screen gives a **QR code**: print it on his invoices and van.

**Test it**
- [ ] Open the link in a private/incognito window on a phone. It opens the star-rating box for the right business.

### C3. Google Business Profile: the roofer owns it, you're a manager (15 min, with the roofer)

**Rule: the roofer is the (primary) owner. You are only a Manager.** If you part ways, he keeps his profile and reviews.

**If he already has a profile:**
1. On his phone or laptop, logged into **his** Google account: open his Business Profile → **⋮ (three dots) → Business Profile settings → People and access**.
2. **Add** → type your business Google email → **Access: Manager** → **Invite**
   ([Google help: owners & managers](https://support.google.com/business/answer/3403100?hl=en-GB)).
3. You accept the invite email. Managers can edit info, post updates and reply to reviews. Only owners can add/remove people.
4. If **Add** doesn't show on his browser, try the Google Maps app.

**If he has no profile:** he creates it at [business.google.com](https://business.google.com) with **his** Google account (you sit with him and click).
Category **Roofing contractor**, service areas, hours, his 07 number (Way 1) or his mobile (Way 2). Google then verifies it — often by
video of his van/tools/signage [UNVERIFIED current method]. This can take days. Start on day 1. Then add you as Manager as above.

**If the profile is owned by someone else** (old web designer, ex-partner): he requests ownership through Google (**Request access**) — allow 7+ days.

**Test it**
- [ ] In your account you can see his profile and **Edit profile**.
- [ ] Under People and access, he is **Primary owner**, you are **Manager**.

### C4. UK texting rules you must follow

**Sender type**
- **Use the 07 number for all texts.** It can receive replies, including STOP.
- **Alphanumeric sender ID** (texts that come from "SMITHROOF" instead of a number) is one-way only — **customers can't reply**,
  so STOP replies don't work and you'd need another opt-out route, e.g. "To stop texts, ring 07…"
  ([Twilio alphanumeric senders](https://www.twilio.com/docs/numbers-and-senders/alphanumeric-senders), [GHL UK article](https://help.gohighlevel.com/support/solutions/articles/48001240411)).
  UK networks block generic IDs like "INFO" or "TEXT", and BT/EE may block brand-like IDs unless registered ([Twilio UK SMS guidelines](https://www.twilio.com/en-us/guidelines/gb/sms)).
  **Don't use alphanumeric for missed-call texts** — the whole point is that the customer replies.
- US numbers can't text UK mobiles (error 21612). Foreign numbers to UK are blocked ([GHL UK article](https://help.gohighlevel.com/support/solutions/articles/48001240411)).

**Opt-out (STOP)**
- Every text ends "Reply STOP to opt out". (This is already in template 03.)
- **GHL:** a STOP reply should mark the contact "Do Not Disturb" for SMS so the workflows skip them [UNVERIFIED for UK numbers — test it in A5].
- **Twilio:** default STOP filtering may only apply automatically to some countries [UNVERIFIED for UK]. Safer: put the number in a
  **Messaging Service** (Console → **Messaging → Services → Create**) and turn on **Advanced Opt-Out**, then test: reply STOP, then try to text
  that phone again — it should fail with error **21610** ("recipient unsubscribed"). If it doesn't, keep a "STOP list" sheet and add a Make filter.
- Never re-add someone who said STOP. Keep a note of who opted out and when.

**Cost and length**
- 1 text = 160 normal characters. Over that = 2 texts (2× cost).
- **Emojis and "smart" characters (— " " ') switch the text to a different encoding: only 70 characters per text**, so the bill can double or treble.
  Template 03 uses long dashes "—": **replace them with "-"** before loading them. In Twilio Messaging Services, turn on **Smart Encoding**.
- Send texts only in daytime (Twilio's UK guidance) — set the review wait so nothing goes out between 8pm and 8am.

### C5. Data protection (ICO) notes — plain version, not legal advice

- **Who is who:** the roofer is the "controller" of his customers' data. You are his "processor" (you run the tools for him).
  The client agreement (`client-templates/01-client-agreement.md`) should say what you do with the data, keep it secure,
  and delete it when the contract ends.
- **ICO fee:** tier 1 is **£52/year, or £47 by Direct Debit** ⏳ ([ICO fee guide](https://ico.org.uk/fee-guide); [ICO paying the fee](https://ico.org.uk/for-organisations/paying-the-data-protection-fee/)).
  You: pay it (it's in checklist 05-A). The roofer: tell him to do the ICO's 5-minute self-assessment at [ico.org.uk/fee](https://ico.org.uk/fee) — he may be exempt or may need to pay.
- **Missed-call texts** to someone who just rang = a reply to their enquiry, not marketing. Keep them free of offers.
- **Review requests** to the roofer's own customers after a job: keep them plain, no offers or promotions. The ICO says a message
  with promotional content counts as direct marketing even if that's not its main purpose
  ([ICO direct marketing and regulatory communications](https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/direct-marketing-and-regulatory-communications/)).
  If it becomes marketing, PECR needs consent or the "soft opt-in" ([ICO electronic mail marketing](https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/guide-to-pecr/electronic-and-telephone-marketing/electronic-mail-marketing/)).
  ICO guidance is being updated after the Data (Use and Access) Act 2025 — check again before you scale.
- **Past customers:** one review request each, only if they were real customers and could have expected contact (checklist 05-C).
- **Website privacy notice:** short page: who the roofer is, what the form collects, why, that texts/data go through US providers
  (GoHighLevel or Twilio/Make/Carrd), how long you keep it (e.g. 2 years), and how to ask for deletion. Claude can write it.
- **US providers:** GHL, Twilio, Make and Carrd process data outside the UK. Check each has a data processing agreement and a UK transfer
  mechanism (UK–US "data bridge" or IDTA) [UNVERIFIED per provider — look for "DPA" in their footer/legal pages].
- **Security:** 2-factor login on every account. Don't share logins with the rep.
- **Fake reviews:** never write, buy or "incentivise" reviews. Google removes them and the DMCC Act 2024 bans fake and concealed
  incentivised reviews (see README "Rules").

---

## Cost table ⏳ (checked 18 Dec 2026; $1 ≈ £0.76, approximate)

### Fixed costs (you)

| Item | Option A (GHL) | Option B (DIY) |
|---|---|---|
| Platform | Starter **$97/mo ≈ £74** (≤3 roofers) → Unlimited **$297/mo ≈ £226** ([GHL pricing](https://www.gohighlevel.com/pricing)) | £0 |
| Automation | included | Make free (1–2 roofers) → Core **$12/mo ≈ £9** ([Make](https://www.make.com/en/pricing)) |
| Website builder | included | Carrd Pro Standard **$19/yr ≈ £14.50 for 10 sites** ([Carrd](https://carrd.com/pro)) or Google Sites £0 |
| ICO fee | £52/yr (£47 DD) | £52/yr (£47 DD) |

### Per roofer, per month

| Item | Unit price ⏳ | Typical use [EST] | ≈ £/month |
|---|---|---|---|
| UK 07 number | $2.50/mo ([Twilio](https://www.twilio.com/en-us/voice/pricing/gb)) | 1 | £1.90 |
| Outbound text | $0.056/segment Twilio list; GHL shows $0.0524 after its May 2026 discount ([GHL changelog](https://ideas.gohighlevel.com/changelog/discounting-on-phone-number-messaging-pricing-effective-6th-may-2026)) | 80 (missed-call texts, alerts to roofer, review requests) | £3.20–£3.40 |
| Inbound text | $0.0075 ([Twilio SMS](https://www.twilio.com/en-us/sms/pricing/gb)) | 40 | £0.25 |
| Inbound call minutes | $0.01/min | Way 2: ~50 min (only missed calls) | £0.40 |
| Forwarding leg to roofer's mobile | $0.0305/min to UK mobile | **Way 1 only:** ~300 min (all his calls pass through) | **£7.00** |
| Studio runs (B only) | 1,000 free/month | ~60 | £0 |
| Domain .co.uk | ~£5–£12/yr [EST] | | ~£1 |
| Roofer's divert charges (his bill) | usually inside his plan | | £0 (check) |

**Rough totals per roofer [EST]:**
- **Option A, Way 2:** ~£6 usage + share of GHL (£25 each at 3 roofers on Starter; £23 each at 10 on Unlimited) ≈ **£29–£31**.
- **Option A, Way 1:** add ~£7 voice ≈ **£36–£38**.
- **Option B, Way 2:** ~£6 usage + ~£1–£2 share of Make/Carrd ≈ **£7–£8**.
- Your price to the roofer is £149/month, so both options leave a margin. GHL buys you time and reliability; DIY buys you margin.
- These are **estimates**. Check real usage in the GHL wallet or Twilio **Usage** page after month 1.

---

## What can go wrong (and what to do)

1. **UK bundle rejected or stuck.** Read the rejection reason, fix, resubmit. Use a 07 mobile number (less paperwork). Ask GHL/Twilio support. Start this on day 1.
2. **Sole trader can't fit the "Business" form.** Register as Individual in the roofer's name with his ID.
3. **Roofer's voicemail answers first (Way 1)** → GHL counts the call as answered → no text. Lengthen his voicemail divert to 25–30 s, or use Way 2.
4. **Divert codes don't work on his network** (EE/Three reports). Ring the network (EE 150) or use the network app. Or use Way 1.
5. **Text goes to the roofer instead of the caller (Way 2)** because his network shows his own number on diverted calls. Switch to Way 1.
6. **Call loop:** GHL number forwards to his mobile, and his mobile diverts back to GHL. Never forward the Way 2 number to his mobile.
7. **Two texts per missed call:** built-in Missed Call Text Back **and** a workflow both switched on. Turn one off.
8. **Withheld numbers:** no text can be sent. That's normal. The roofer still gets a voicemail/alert.
9. **Customer texts back and nobody sees it.** Test the reply alert (A4 step 6 / B3 step 7) every month.
10. **Wallet/credit runs out** → texts silently stop. Turn on auto-recharge and a low-balance email.
11. **Long dashes/emojis** double or treble text costs. Replace "—" with "-".
12. **Review link goes to the profile, not the review box.** Use the "Get more reviews" link, not "Share".
13. **Review gating by accident.** Don't switch on "rate us first" funnels. Everyone gets the same Google link.
14. **The rep or a stranger triggers review texts** to random numbers via the "Job done" form. Keep the PIN filter. Change the PIN if it leaks.
15. **You lose access to the roofer's Google profile** because you made yourself owner, or he removes you. Always: he's owner, you're manager.
16. **Domain in your name** causes a row when a roofer leaves. Register it in his name, or put in the agreement that you'll transfer it.
17. **Roofer turns his diverts off** (or a new phone/SIM wipes them). Check `*#61#` at each monthly report.
18. **GHL trial rolls into a paid plan** before you have a client. Reminder on day 12.
19. **Account takeover** → spam texts on your card and your number gets blocked. 2-factor login everywhere.
20. **Christmas:** Twilio pauses UK *number porting* completions 19 Dec 2026 – 4 Jan 2027 (doesn't affect buying new numbers) ([Twilio UK porting](https://www.twilio.com/en-us/guidelines/gb/porting)).

---

## Things I couldn't verify — check on screen on day 1

- [UNVERIFIED] Exact menu names in GHL (they move often). The help articles above are the best guide.
- [UNVERIFIED] Whether GHL Starter includes snapshots; whether a "call connect/whisper" option exists on your account.
- [UNVERIFIED] Exact GHL UK bundle form fields for sole traders and agency-vs-client details.
- [UNVERIFIED] Whether Twilio auto-handles STOP on UK numbers without a Messaging Service.
- [UNVERIFIED] Whether the caller's number survives a divert on each UK network (test per roofer).
- [UNVERIFIED] Carrd: which plan allows "Send to URL" (webhook) on forms. Framer's current price.
- [UNVERIFIED] Twilio local (01/02) number price — the page shows both $1.15 and $3.50.
- [UNVERIFIED] Current Google profile verification method (often video).
- [UNVERIFIED] The $/£ rate used here.

## Sources (main)
- GoHighLevel: [pricing](https://www.gohighlevel.com/pricing) · [UK SMS compliance](https://help.gohighlevel.com/support/solutions/articles/48001240411) · [UK KYC](https://help.gohighlevel.com/support/solutions/articles/155000002831-know-your-customer-kyc-in-the-united-kingdom) · [regulatory bundle](https://help.gohighlevel.com/support/solutions/articles/48001213216) · [LC Phone pricing](https://help.gohighlevel.com/support/solutions/articles/48001223556) · [missed call text back](https://help.gohighlevel.com/support/solutions/articles/48001239140) · [phone number settings](https://help.gohighlevel.com/support/solutions/articles/155000006881) · [review requests](https://help.gohighlevel.com/support/solutions/articles/48000980328-reviews-review-requests-and-the-highlevel-review-widget) · [internal notification](https://help.gohighlevel.com/en/support/solutions/articles/155000003202) · [domains](https://help.gohighlevel.com/support/solutions/articles/155000005132)
- Twilio: [UK regulatory](https://www.twilio.com/en-us/guidelines/gb/regulatory) · [UK SMS guidelines](https://www.twilio.com/en-us/guidelines/gb/sms) · [UK SMS pricing](https://www.twilio.com/en-us/sms/pricing/gb) · [UK voice pricing](https://www.twilio.com/en-us/voice/pricing/gb) · [Studio/serverless pricing](https://www.twilio.com/en-us/serverless/pricing) · [alphanumeric senders](https://www.twilio.com/docs/numbers-and-senders/alphanumeric-senders)
- Google: [review link/QR](https://support.google.com/business/answer/16816815) · [owners & managers](https://support.google.com/business/answer/3403100?hl=en-GB) · [prohibited content (review gating)](https://support.google.com/contributionpolicy/answer/7400114) · [Sites custom domain](https://support.google.com/sites/answer/9068867)
- Others: [Make pricing](https://www.make.com/en/pricing) · [Carrd Pro](https://carrd.com/pro) · [ICO fee guide](https://ico.org.uk/fee-guide) · [ICO marketing vs service messages](https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/direct-marketing-and-regulatory-communications/) · [Vodafone diverts](https://www.vodafone.co.uk/support/articles/how-do-i-manage-call-diverts----d0f09e55-4aae-4adc-89b0-5ee77d7b7111) · [EE price guide Nov 2026](https://ee.co.uk/content/dam/help/terms-and-conditions/price-plans/mobile/_ee-pay-monthly-standard-and-non-standard-price-guide-4th_November_2026.pdf)
