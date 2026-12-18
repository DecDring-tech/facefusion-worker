months=["April","May","June","July","August","September","October","November","December","January","February","March"]
css="""
@page { size: 6in 9in; margin: 0.55in 0.5in 0.5in 0.5in; }
* { box-sizing: border-box; }
body { margin:0; font-family: Arial, Helvetica, sans-serif; color:#111; }
.pg { page-break-after: always; height: 7.9in; position: relative; overflow: hidden; padding-top: 0.01in; }
h1 { font-size: 22pt; margin: 0.9in 0 0.2in; line-height:1.15; }
h2 { font-size: 13pt; margin: 0 0 0.08in; }
.sub { font-size: 9pt; color:#444; margin-bottom: 0.08in; }
table { width:100%; border-collapse: collapse; font-size: 7.5pt; table-layout: fixed; }
th { background:#e6e6e6; border:0.6pt solid #777; padding:2pt; text-align:left; font-weight:bold; }
td { border:0.6pt solid #999; height: 0.385in; }
.small td { height: 0.3in; }
p, li { font-size: 9pt; line-height: 1.4; }
.line { border-bottom: 0.6pt solid #999; height: 0.32in; }
.foot { position:absolute; bottom:0; left:0; right:0; text-align:center; font-size:7pt; color:#888; }
.box { border:0.8pt solid #777; padding: 0.1in; margin-top: 0.15in; }
"""
pages=[]
def page(body,n=None):
    pages.append(f'<div class="pg">{body}</div>')
page('<h1>Tradesperson’s Job, Mileage &amp; Expenses Log Book</h1><div class="sub">One tax year · 6 April to 5 April</div>'
     '<div class="box" style="margin-top:0.6in"><p>Tax year: 20____ / 20____</p><p>Name / business:</p><div class="line"></div><p>Phone:</p><div class="line"></div><p>If found, please return to the above.</p></div>')
page('<h2>How to use this book</h2><ul>'
     '<li><b>Jobs:</b> log every job — quote, invoice and the date you were paid — so nothing goes unpaid.</li>'
     '<li><b>Mileage:</b> log every business journey with the odometer readings. Commuting to a permanent workplace is not business mileage; travel to customers’ sites usually is.</li>'
     '<li><b>Expenses:</b> log every business purchase and tick when you’ve kept the receipt (a photo is fine).</li>'
     '<li><b>Month summary:</b> add up each month — it makes your Self Assessment return much quicker.</li>'
     '<li>Keep your records for at least 5 years after the 31 January submission deadline for the tax year (gov.uk).</li>'
     '<li>If you use simplified expenses for your vehicle, multiply business miles by HMRC’s approved mileage rate — check the current rate on gov.uk.</li></ul>'
     '<p style="font-size:8pt;color:#555;margin-top:0.3in">This log book is a record-keeping aid, not tax advice. Expense categories are a simple guide; ask an accountant or check gov.uk if unsure what is allowable.</p>')
page('<h2>Vehicle details</h2><table class="small"><tr><th style="width:45%">Item</th><th>Details</th></tr>'+''.join(f'<tr><td>{x}</td><td></td></tr>' for x in ["Make & model","Registration","Odometer at start of tax year","Odometer at end of tax year","Total miles in year","Business miles in year","Business % (business ÷ total)","Insurance renewal date","MOT due","Service due"])+'</table>'
     '<h2 style="margin-top:0.25in">Expense categories (use the code)</h2><table class="small"><tr><th style="width:15%">Code</th><th>Category</th></tr>'+''.join(f'<tr><td>{c}</td><td>{n}</td></tr>' for c,n in [("M","Materials & goods for jobs"),("S","Subcontractors"),("V","Vehicle & fuel"),("T","Tools & equipment"),("P","Phone, internet & office"),("I","Insurance"),("A","Advertising"),("F","Accountant & bank fees"),("O","Other")])+'</table>')
for mo in months:
    for k in (1,2):
        page(f'<h2>Jobs — {mo} ({k}/2)</h2><table><tr><th style="width:11%">Date</th><th style="width:24%">Customer &amp; postcode</th><th style="width:25%">Job</th><th style="width:13%">Quoted £</th><th style="width:13%">Invoiced £</th><th style="width:14%">Paid (date)</th></tr>'+'<tr><td></td><td></td><td></td><td></td><td></td><td></td></tr>'*17+'</table>')
    for k in (1,2):
        page(f'<h2>Mileage — {mo} ({k}/2)</h2><table><tr><th style="width:11%">Date</th><th style="width:20%">From</th><th style="width:20%">To</th><th style="width:19%">Purpose / job</th><th style="width:10%">Start odo</th><th style="width:10%">End odo</th><th style="width:10%">Miles</th></tr>'+'<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>'*17+'</table>')
    for k in (1,2):
        page(f'<h2>Expenses — {mo} ({k}/2)</h2><table><tr><th style="width:11%">Date</th><th style="width:22%">Supplier</th><th style="width:31%">What for</th><th style="width:9%">Code</th><th style="width:15%">Amount £</th><th style="width:12%">Receipt ✓</th></tr>'+'<tr><td></td><td></td><td></td><td></td><td></td><td></td></tr>'*17+'</table>')
    rows=["Jobs invoiced this month (£)","Payments received this month (£)","Still unpaid at month end (£)","Business miles this month","Expenses: M — Materials (£)","Expenses: S — Subcontractors (£)","Expenses: V — Vehicle & fuel (£)","Expenses: T — Tools (£)","Expenses: P — Phone & office (£)","Expenses: I — Insurance (£)","Expenses: A — Advertising (£)","Expenses: F — Fees (£)","Expenses: O — Other (£)","Total expenses (£)","CIS tax deducted by contractors (£)","Moved to tax pot (£)"]
    page(f'<h2>{mo} — month summary</h2><table class="small"><tr><th style="width:68%">Item</th><th>Amount</th></tr>'+''.join(f'<tr><td>{x}</td><td></td></tr>' for x in rows)+'</table><p style="margin-top:0.15in">Notes:</p><div class="line"></div><div class="line"></div>')
yr=["Total invoiced (£)","Total received (£)","Total business miles","Materials (£)","Subcontractors (£)","Vehicle & fuel (£)","Tools (£)","Phone & office (£)","Insurance (£)","Advertising (£)","Fees (£)","Other (£)","Total expenses (£)","CIS deducted (£)","Tax pot total (£)"]
page('<h2>Year summary</h2><table class="small"><tr><th style="width:40%">Item</th>'+''.join(f'<th>{q}</th>' for q in ["Apr–Jun","Jul–Sep","Oct–Dec","Jan–Mar","Year"])+'</tr>'+''.join(f'<tr><td>{x}</td>'+'<td></td>'*5+'</tr>' for x in yr)+'</table>')
for i in range(3):
    page('<h2>Notes</h2>'+'<div class="line"></div>'*21)
html=f'<!DOCTYPE html><html lang="en-GB"><head><meta charset="utf-8"><title>Log book</title><style>{css}</style></head><body>{"".join(pages)}</body></html>'
import os
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'logbook.html'),'w').write(html)  # render to PDF with playwright (6x9 in), see product 16's script header; print(len(pages),"pages")
