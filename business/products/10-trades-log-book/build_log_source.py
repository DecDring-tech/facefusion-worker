"""Build product 10: Tradesperson's Job, Mileage & Expenses Log Book (6 x 9 in, KDP paperback + Etsy printable).
python3 build_log_source.py  -> writes logbook.html next to this script and prints the page count; then render with:
node -e "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+process.argv[1]);await p.pdf({path:process.argv[2],width:'6in',height:'9in',printBackground:true});await b.close()})()" \
  logbook.html Trades-Job-Mileage-Expenses-Log-Book-6x9.pdf
(logbook.html is a build file: it is not committed.)
"""
import os
months = ["April", "May", "June", "July", "August", "September", "October", "November", "December", "January", "February", "March"]
TITLE = "Tradesperson's Job, Mileage & Expenses Log Book"
css = """
@page { size: 6in 9in; margin: 0.55in 0.65in 0.5in 0.65in; }
* { box-sizing: border-box; }
body { margin:0; font-family: Arial, Helvetica, sans-serif; color:#111; }
.pg { page-break-after: always; height: 7.9in; position: relative; overflow: hidden; padding-top: 0.01in; }
h1 { font-size: 22pt; margin: 0.9in 0 0.2in; line-height:1.15; }
h2 { font-size: 12.5pt; margin: 0 0 0.06in; }
.sub { font-size: 9pt; color:#444; margin-bottom: 0.08in; }
table { width:100%; border-collapse: collapse; font-size: 7pt; table-layout: fixed; }
th { background:#e6e6e6; border:0.6pt solid #777; padding:2pt; text-align:left; font-weight:bold; vertical-align:bottom; }
td { border:0.6pt solid #999; height: 0.36in; padding:1pt 2pt; }
tr.tot td { background:#efefef; font-weight:bold; font-size:7pt; }
.small td { height: 0.27in; }
.tight td { height: 0.22in; }
p, li { font-size: 8.5pt; line-height: 1.35; margin: 0.04in 0; }
ul { padding-left: 0.18in; margin: 0.04in 0; }
.line { border-bottom: 0.6pt solid #999; height: 0.32in; }
.foot { position:absolute; bottom:0; left:0; right:0; text-align:center; font-size:7pt; color:#888; }
.box { border:0.8pt solid #777; padding: 0.1in; margin-top: 0.15in; }
.note { font-size: 7.5pt; color:#444; }
"""
pages = []
def page(body, number=True):
    n = len(pages) + 1
    foot = f'<div class="foot">{n}</div>' if number else ''
    pages.append(f'<div class="pg">{body}{foot}</div>')
    return n
def rows(ncols, n):
    return ('<tr>' + '<td></td>' * ncols + '</tr>') * n

# ---- column sets ----
JOB_H = [("Date", 9), ("Customer &amp; postcode", 20), ("Job", 19), ("Quoted £", 11), ("Invoice no.", 10), ("Invoiced £", 11), ("Paid (date)", 11), ("Paid by", 9)]
MIL_H = [("Date", 10), ("From", 15), ("To", 15), ("Purpose / job", 22), ("Start odo", 14), ("End odo", 14), ("Miles", 10)]
EXP_H = [("Date", 10), ("Supplier", 21), ("What for", 30), ("Code", 9), ("Amount £", 15), ("Receipt kept? (tick)", 15)]
def head(cols):
    return '<tr>' + ''.join(f'<th style="width:{w}%">{h}</th>' for h, w in cols) + '</tr>'
def tot(label, cols, at, extra=None):
    # a shaded total row: label across the first columns, blank cells from column index `at`
    cells = f'<td colspan="{at}" style="text-align:right">{label}</td>' + '<td></td>' * (len(cols) - at)
    return f'<tr class="tot">{cells}</tr>'
def job_page(title):
    return page(f'<h2>{title}</h2><table>{head(JOB_H)}{rows(len(JOB_H), 16)}{tot("Page total", JOB_H, 3)}</table>')
def mil_page(title):
    return page(f'<h2>{title}</h2><table>{head(MIL_H)}{tot("Brought forward (miles)", MIL_H, 6)}{rows(len(MIL_H), 15)}{tot("Carried forward (miles)", MIL_H, 6)}</table>')
def exp_page(title):
    return page(f'<h2>{title}</h2><table>{head(EXP_H)}{rows(len(EXP_H), 16)}{tot("Page total", EXP_H, 4)}</table>')

CODES = [("M", "Materials &amp; goods used on jobs"), ("S", "Subcontractors (CIS payments to subbies)"), ("W", "Wages &amp; staff costs"),
         ("V1", "Parking, tolls, train/bus fares, hotels — claimable with either vehicle method"),
         ("V2", "Fuel, vehicle repairs, servicing, insurance, road tax — ONLY if you use the actual-costs method"),
         ("R", "Rent, rates, power &amp; business insurance (workshop, yard, use of home)"), ("K", "Repairs &amp; maintenance of tools, equipment, premises"),
         ("P", "Phone, internet, stationery &amp; office"), ("A", "Advertising (entertaining customers is NOT allowable)"),
         ("F", "Accountant, legal &amp; professional fees"), ("B", "Bank, card &amp; loan charges and interest"),
         ("T", "Tools &amp; equipment (big items may be capital allowances — ask your accountant)"), ("C", "Protective clothing &amp; PPE (everyday clothes are not allowable)"),
         ("O", "Other business costs")]

# ---- front pages ----
page(f'<h1>{TITLE.replace("&", "&amp;").replace(chr(39), "’")}</h1><div class="sub">One UK tax year · 6 April to 5 April</div>'
     '<div class="box" style="margin-top:0.6in"><p>Tax year: 20____ / 20____</p><p>Name / business:</p><div class="line"></div><p>Phone:</p><div class="line"></div><p>If found, please return to the above.</p></div>', number=False)
contents_at = len(pages)
page('')  # contents placeholder, filled in below
page('<h2>How to use this book</h2><ul>'
     '<li><b>Jobs:</b> log every job — quote, invoice number, invoiced amount and the date and way you were paid — so you can spot unpaid invoices.</li>'
     '<li><b>Mileage:</b> log every business journey with odometer readings. Commuting to a permanent workplace is not business mileage; travel to customers’ sites usually is. Carry the running total forward page to page.</li>'
     '<li><b>Expenses:</b> log every business purchase with a code (next page) and tick when you’ve kept the receipt (a photo or scan is fine).</li>'
     '<li><b>Month summary:</b> add up each month from the page totals — it makes your Self Assessment return quicker.</li>'
     '<li><b>Dates:</b> the tax year runs 6 April to 5 April. Start your first April pages on 6 April; the “1–5 April” page after March covers the last five days of the year.</li>'
     '<li>Keep your records for at least 5 years after the 31 January submission deadline for the tax year (gov.uk).</li></ul>'
     '<div class="box"><p><b>Vehicle costs — choose ONE method per vehicle</b> (tick it on the Vehicle page):</p>'
     '<p>(a) <b>Flat rate per business mile</b> (simplified expenses): multiply business miles by HMRC’s flat rate — check the current rates on gov.uk; there is a lower rate after the first 10,000 miles. Then do NOT also claim fuel, repairs, servicing or insurance for that vehicle (code V2). Parking and fares (V1) can still be claimed. Once you use the flat rate for a vehicle you must keep using it for that vehicle.</p>'
     '<p>(b) <b>Actual costs</b>: log fuel, repairs, insurance etc. (V2) and claim the business share (business miles ÷ total miles).</p></div>'
     '<div class="box"><p><b>Making Tax Digital (dates and limits change — check gov.uk)</b> — if you are in Making Tax Digital for Income Tax (from April 2026 for qualifying income over £50,000; £30,000 from April 2027; £20,000 from April 2028 — check gov.uk), you must also keep digital records in HMRC-compatible software and send quarterly updates. This book is a day-to-day notebook and backup, not a replacement for that software.</p></div>'
     '<p class="note" style="margin-top:0.12in">A record-keeping aid, not tax advice. Expense codes are a simple guide; ask an accountant or check gov.uk if unsure what is allowable.</p>')
page('<h2>Vehicle details</h2><table class="small"><tr><th style="width:45%">Item</th><th>Details</th></tr>'
     + ''.join(f'<tr><td>{x}</td><td></td></tr>' for x in ["Make &amp; model", "Registration", "Method: ☐ flat rate per mile   ☐ actual costs", "Odometer at start of tax year",
                                                       "Odometer at end of tax year", "Total miles in year", "Business miles in year", "Business % (business ÷ total)",
                                                       "Insurance renewal date", "MOT due", "Service due"]) + '</table>'
     '<h2 style="margin-top:0.14in">Expense codes</h2><table class="tight"><tr><th style="width:12%">Code</th><th>Category</th></tr>'
     + ''.join(f'<tr><td>{c}</td><td>{n}</td></tr>' for c, n in CODES) + '</table>')

SUMMARY = (["Jobs invoiced this month (£)", "Payments received this month (£)", "Still unpaid at month end (£)", "Business miles this month", "Business miles so far this tax year"]
           + [f"Expenses: {c} (£)" for c, _ in CODES] + ["Total expenses (£)", "CIS tax deducted by contractors (£)", "Moved to tax pot (£)"])
contents = []
for mo in months:
    label = "April (6–30)" if mo == "April" else mo
    first = None
    for k in (1, 2):
        n = job_page(f'Jobs — {label} ({k}/2)'); first = first or n
    for k in (1, 2, 3):
        mil_page(f'Mileage — {label} ({k}/3)')
    for k in (1, 2, 3):
        exp_page(f'Expenses — {label} ({k}/3)')
    page(f'<h2>{label} — month summary</h2><table class="small"><tr><th style="width:68%">Item</th><th>Amount</th></tr>'
         + ''.join(f'<tr><td>{x}</td><td></td></tr>' for x in SUMMARY) + '</table>')
    contents.append((label, first))
# last five days of the tax year
n = page('<h2>1–5 April (end of the tax year)</h2><p class="note">Jobs</p><table>' + head(JOB_H) + rows(len(JOB_H), 4) + '</table>'
         '<p class="note">Mileage</p><table>' + head(MIL_H) + rows(len(MIL_H), 5) + '</table>'
         '<p class="note">Expenses</p><table>' + head(EXP_H) + rows(len(EXP_H), 5) + '</table>')
contents.append(("1–5 April", n))
YR = (["Total invoiced (£)", "Total received (£)", "Total business miles"] + [f"Expenses: {c} (£)" for c, _ in CODES]
      + ["Total expenses (£)", "CIS deducted (£)", "Tax pot total (£)"])
def yr_page(title, cols):
    w = 60 // len(cols)
    return page(f'<h2>{title}</h2><p class="note">Copy from the month summaries. April = 6–30 April; add the 1–5 April page to Jan–Mar.</p>'
                f'<table class="small"><tr><th style="width:{100 - w * len(cols)}%">Item</th>' + ''.join(f'<th style="width:{w}%">{c}</th>' for c in cols) + '</tr>'
                + ''.join(f'<tr><td>{x}</td>' + '<td></td>' * len(cols) + '</tr>' for x in YR) + '</table>')
ys = yr_page("Year summary (1 of 3)", ["Apr–Jun", "Jul–Sep"])
yr_page("Year summary (2 of 3)", ["Oct–Dec", "Jan–Mar"])
page('<h2>Year summary (3 of 3) — whole year</h2><table class="small"><tr><th style="width:60%">Item</th><th>Whole year</th></tr>'
     + ''.join(f'<tr><td>{x}</td><td></td></tr>' for x in YR) + '</table>'
     '<div class="box"><p><b>Mileage claim (flat-rate method only)</b> — check the rates on gov.uk</p>'
     '<p>Business miles up to 10,000: ________ × ____p = £________</p><p>Business miles over 10,000: ________ × ____p = £________</p>'
     '<p>Total mileage claim: £________</p></div>')
contents.append(("Year summary", ys))
sp = mil_page("Spare mileage page (1/4)")
for k in (2, 3, 4): mil_page(f"Spare mileage page ({k}/4)")
contents.append(("Spare mileage pages", sp))
se = exp_page("Spare expenses page (1/4)")
for k in (2, 3, 4): exp_page(f"Spare expenses page ({k}/4)")
contents.append(("Spare expenses pages", se))
nt = len(pages) + 1
for _ in range(2):
    page('<h2>Notes</h2>' + '<div class="line"></div>' * 21)
if len(pages) % 2:  # one more notes page so the total page count is even (KDP)
    page('<h2>Notes</h2>' + '<div class="line"></div>' * 21)
contents.append(("Notes", nt))
# fill in contents (page 2)
pages[contents_at] = ('<div class="pg"><h2>Contents</h2><table class="small"><tr><th style="width:70%">Section</th><th>Page</th></tr>'
                      '<tr><td>How to use · vehicle methods · Making Tax Digital</td><td>3</td></tr><tr><td>Vehicle details · expense codes</td><td>4</td></tr>'
                      + ''.join(f'<tr><td>{s} (jobs, mileage, expenses, month summary)</td><td>{p}</td></tr>' if s in months or s.startswith("April") else f'<tr><td>{s}</td><td>{p}</td></tr>' for s, p in contents)
                      + '</table><div class="foot">2</div></div>')
assert len(pages) % 2 == 0
html = f'<!DOCTYPE html><html lang="en-GB"><head><meta charset="utf-8"><title>{TITLE.replace("&", "&amp;")}</title><style>{css}</style></head><body>{"".join(pages)}</body></html>'
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'logbook.html'), 'w').write(html)
print(len(pages), "pages")
