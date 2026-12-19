"""Make Etsy thumbnail images (3000 x 2250, 4:3) from renders of the REAL product files.
Usage: python make_thumbs.py            (needs LibreOffice via the xlsx skill's soffice wrapper, pdftoppm, node + playwright)
Each thumbnail = a page of the actual file + a short title panel + "example data shown". No mock-ups of things that don't exist."""
import os, subprocess, json, base64, shutil, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SOFFICE = "/root/.claude/skills/synced/48cc2af2-5ee5-4080-b7ea-030a3a4242e1_ae0e3ab5-a2d4-4c5e-b7dd-878c1cf09441/docx/scripts/office/soffice.py"

# product folder, file, page of the rendered PDF to show, title, bullets
JOBS = [
    ("44-visual-routine-cards", "Visual-Routine-Cards-A4.pdf", 2,
     "Visual Routine Cards", ["Kids and adults", "6 ready-made routine boards", "72 cut-out picture cards",
                              "Weekly chart, First / Then"], "Printable PDF · A4 + US Letter", "Pages from the PDF shown"),
    ("43-uk-side-income-tracker", "UK-Side-Income-Tracker.xlsx", 2,
     "UK Side Income Tracker", ["Online selling and side hustles", "Own items vs trading sales",
                                "£1,000 allowance vs your costs", "Platform report check"], ".xlsx spreadsheet · UK", "Example data shown"),
    ("42-uk-debt-payoff-planner", "UK-Debt-Payoff-Planner.xlsx", 2,
     "UK Debt Payoff Planner", ["Snowball vs avalanche", "Your debt-free date", "Interest with each method",
                                "Month-by-month plan"], ".xlsx spreadsheet · UK", "Example data shown"),
    ("41-uk-wedding-planner", "UK-Wedding-Planner.xlsx", 2,
     "UK Wedding Planner", ["Budget and payments due", "Guest list and RSVPs", "Meals, dietary needs, tables",
                            "Checklist from your date"], ".xlsx spreadsheet · UK", "Example data shown"),
    ("39-uk-budget-planner", "UK-Budget-Planner.xlsx", 2,
     "UK Budget Planner", ["Plan every month in £", "Log money in and out", "Plan vs actual, what's left",
                           "Savings goals and a chart"], ".xlsx spreadsheet · UK", "Example data shown"),
    ("38-employee-cost-calculator", "Employee-Cost-Calculator-UK.xlsx", 2,
     "Employee Cost Calculator", ["True yearly cost per person", "Employer NI and allowance", "Pension and minimum wage",
                                  "Compare with a subcontractor"], ".xlsx spreadsheet · UK 2026-27", "Example data shown"),
    ("37-mtd-income-tax-checker", "MTD-Income-Tax-Checker-Deadlines.xlsx", 2,
     "MTD for Income Tax Checker", ["Do I need it? From when?", "£50k / £30k / £20k tests", "Every quarterly deadline",
                                    "Late and due-soon flags"], ".xlsx spreadsheet · UK", "Example data shown"),
    ("36-retention-tracker", "Retention-Money-Tracker.xlsx", 2,
     "Retention Money Tracker", ["What contractors hold back", "Completion + defects dates", "Due now and due soon",
                                 "Chase list by date"], ".xlsx spreadsheet · UK", "Example data shown"),
    ("35-vat-threshold-tracker", "VAT-Threshold-Tracker-UK.xlsx", 2,
     "VAT Threshold Tracker", ["Rolling 12-month total", "Room left before £90k", "Register-by date if over",
                               "Next 30 days check"], ".xlsx spreadsheet · UK", "Example data shown"),
    ("34-cash-flow-forecast", "13-Week-Cash-Flow-Forecast-Trades.xlsx", 2,
     "13-Week Cash Flow", ["Bank balance each week", "Confirmed, likely, hopeful", "Weekly and monthly repeats",
                           "Spots tight weeks early"], ".xlsx spreadsheet · UK", "Example data shown"),
    ("33-hire-or-buy-calculator", "Hire-or-Buy-Tool-and-Plant-Calculator.xlsx", 2,
     "Hire or Buy?", ["Yearly cost of hiring vs owning", "Break-even hire days a year", "Resale, running costs, finance",
                      "Up to 30 tools and plant"], ".xlsx spreadsheet · UK", "Example data shown"),
    ("32-supplier-statement-checker", "Supplier-Invoice-and-Statement-Checker.xlsx", 2,
     "Supplier Invoices & Statements", ["What you owe each supplier", "Overdue and due this week", "Does their statement match?",
                                        "Disputed invoices kept apart"], ".xlsx spreadsheet · UK", "Example data shown"),
    ("31-simplified-expenses-checker", "Van-Mileage-vs-Actual-Costs-Checker-UK.xlsx", 2,
     "Van Mileage vs Actual Costs", ["55p a mile or real costs: which is more?", "Which method you're allowed",
                                    "Parking and tolls on top", "Working from home flat rate"], ".xlsx spreadsheet · UK", "Example data shown"),
    ("30-team-holiday-planner", "Team-Holiday-and-Leave-Planner-UK.xlsx", 2,
     "Team Holiday & Leave Planner", ["Holiday left for each person", "Part-time and starters pro rata",
                                      "Bank holidays in or on top", "12-week who's-off calendar"], ".xlsx spreadsheet · UK", "Example data shown"),
    ("29-sole-trader-cash-book", "Sole-Trader-Cash-Book-UK.xlsx", 2,
     "Sole Trader Cash Book", ["Every payment sorted by tax return box", "CIS taken off added up for you",
                               "Profit so far and month by month", "Part-personal costs split out"], ".xlsx spreadsheet · UK", "Example data shown"),
    ("28-job-booking-diary", "Job-Booking-Diary-and-Work-Planner-UK.xlsx", 2,
     "Job Booking Diary & Work Planner", ["Weeks booked ahead, per team", "Finish dates skip bank holidays",
                                          "Clash check and pre-start to-do", "12-week planner"], ".xlsx spreadsheet · UK", "Example data shown"),
    ("27-job-variations-extras-log", "Job-Variations-and-Extras-Log-UK.xlsx", 2,
     "Job Variations & Extras Log", ["Every extra: price, yes or no", "Who agreed, how, and the proof",
                                     "Chase list and done-not-invoiced", "Revised job price with VAT"], ".xlsx spreadsheet · UK", "Example data shown"),
    ("26-van-yard-stock-tracker", "Van-and-Yard-Stock-Tracker-UK.xlsx", 2,
     "Van & Yard Stock Tracker", ["What's in the van and the yard", "Reorder list before the next job",
                                  "Stock value at your cost", "Materials used per job"], ".xlsx spreadsheet · UK", "Example data shown"),
    ("25-waste-tip-log", "Waste-and-Tip-Log-UK.xlsx", 2,
     "Waste & Tip Log", ["Every skip, tip run and ticket", "Cost, charged and scrap money by job",
                         "Carrier register check reminders", "Keep-until dates for your notes"], ".xlsx spreadsheet · UK", "Example data shown"),
    ("24-roof-inspection-report", "Roof-Inspection-and-Storm-Damage-Report-UK.xlsx", 2,
     "Roof Inspection & Storm Damage Report", ["Findings area by area", "Urgent items first, photo refs",
                                               "Estimate with or without VAT", "Printable report for the customer"], ".xlsx spreadsheet · UK", "Example data shown"),
    ("23-repeat-work-reminder-tracker", "Repeat-Work-and-Maintenance-Reminder-Tracker-UK.xlsx", 2,
     "Repeat Work & Maintenance Reminders", ["Who is due: gutters, moss, roof checks", "Who to contact this week, soonest first",
                                             "Reminder text with opt-out", "Work due by month & area"], ".xlsx spreadsheet · UK", "Example data shown"),
    ("22-scaffold-skip-hire-tracker", "Scaffold-and-Skip-Hire-Tracker-UK.xlsx", 2,
     "Scaffold & Skip Hire Tracker", ["What every hire is costing you", "Off-hire before extra weeks", "Permit & inspection reminders",
                                      "Cost vs what you charged"], ".xlsx spreadsheet · UK", "Example data shown"),
    ("21-enquiry-marketing-tracker", "Enquiry-and-Marketing-Tracker-UK.xlsx", 2,
     "Enquiry & Marketing Tracker", ["Which adverts bring paying work", "Cost per enquiry & per job won", "Estimated profit after marketing",
                                     "Quotes waiting for an answer"], ".xlsx spreadsheet · UK", "Example data shown"),
    ("20-late-payment-chaser", "Late-Payment-Invoice-Chaser-UK.xlsx", 3,
     "Late Payment & Invoice Chaser", ["Who owes you, and how late", "Who to chase today", "Late-payment interest (business customers)",
                                       "Polite reminder wording"], ".xlsx spreadsheet · UK", "Example data shown"),
    ("19-repair-price-list", "Roof-Repair-Price-List-Builder.xlsx", 5,
     "Roof Repair Price List Builder", ["Price every repair the same way", "Your day rate, materials & access", "Minimum charge & per-unit items",
                                        "Printable 'prices from' guide"], ".xlsx spreadsheet · UK", "Example data shown"),
    ("08-roofing-paperwork-pack", "Roofing-Job-Paperwork-Pack.pdf", 5,
     "Roofing Job Paperwork Pack", ["Roof survey sheet", "Photo checklist & material order", "Extra works agreement",
                                    "Completion & sign-off"], "Editable document + PDF · A4", "Actual page from the pack"),
    ("10-trades-log-book", "Trades-Job-Mileage-Expenses-Log-Book-6x9.pdf", 6,
     "Job, Mileage & Expenses Log Book", ["Jobs, quotes & payments", "Business mileage", "Expenses & receipts",
                                          "Month & year summaries"], "Printable PDF · UK tax year", "Actual page from the book"),
    ("18-workmanship-guarantee", "Roofing-Workmanship-Guarantee-Certificate.pdf", 1,
     "Workmanship Guarantee Certificate", ["Certificate + plain-English terms", "What's covered & what's not", "How to claim",
                                           "States customer's legal rights"], "Editable document + PDF · A4", "Actual page from the template"),
    ("17-timesheet-labour-tracker", "Trades-Timesheet-and-Labour-Cost-Tracker.xlsx", 44,
     "Timesheet & Labour Cost Tracker", ["Hours per person, per job", "Weekly gross pay", "Labour cost of every job",
                                         "Employees & subcontractors"], ".xlsx spreadsheet · UK", "Example data shown"),
    ("01-pitched-roof-calculator", "UK-Pitched-Roof-Quote-Calculator.xlsx", 3,
     "Pitched Roof Quote Calculator", ["Tiles or slates, battens, membrane, ridge", "Labour, scaffold & VAT", "Customer quote page",
                                      "Edit the tile & slate data"], ".xlsx spreadsheet · UK", "Example data shown"),
    ("02-flat-roof-calculator", "UK-Flat-Roof-Quote-Calculator-GRP-EPDM-Felt.xlsx", 3,
     "Flat Roof Quote Calculator", ["GRP, EPDM or felt", "Materials from your measurements", "Labour, extras & VAT",
                                    "Customer quote page"], ".xlsx spreadsheet · UK", "Example data shown"),
    ("03-cis-subcontractor-tracker", "CIS-Subcontractor-Tracker.xlsx", 3,
     "CIS Subcontractor Tracker", ["Every payment & CIS deduction", "Check statements against your figures",
                                   "Totals by contractor & tax year", "Overdue statements flagged"], ".xlsx spreadsheet · UK", "Example data shown"),
    ("04-cis-contractor-pack", "CIS-Contractor-Monthly-Pack.xlsx", 3,
     "CIS Contractor Monthly Pack", ["Subcontractor register", "Monthly return figures", "Payment & deduction statements",
                                     "Pay-HMRC-by dates"], ".xlsx spreadsheet · UK", "Example data shown"),
    ("05-job-costing-tracker", "Trades-Job-Costing-and-Profit-Tracker.xlsx", 2,
     "Job Costing & Profit Tracker", ["Quote vs actual cost per job", "Profit by job and by month", "Win rate & costs on lost quotes",
                                      "One-page dashboard"], ".xlsx spreadsheet", "Example data shown"),
    ("07-quote-invoice-pack", "Trades-Quote-and-Invoice-Template-UK.xlsx", 3,
     "Quote & Invoice Template", ["No VAT, VAT or reverse charge", "CIS deduction shown", "Quote and invoice in one file",
                                  "Print or save as PDF"], ".xlsx spreadsheet · UK", "Example data shown"),
    ("09-tax-pot-planner", "Self-Employed-Tax-Pot-Planner-UK.xlsx", 2,
     "Self-Employed Tax Pot Planner", ["How much to put aside", "Income tax & Class 4 NI estimate", "Payments on account dates",
                                       "Irregular income budget"], ".xlsx spreadsheet · UK", "Example data shown"),
    ("11-roofline-gutter-calculator", "UK-Fascia-Soffit-Guttering-Quote-Calculator.xlsx", 2,
     "Fascia, Soffit & Gutter Calculator", ["Boards, gutter, unions, brackets", "Downpipes & clips", "Labour, extras & VAT",
                                            "Customer quote page"], ".xlsx spreadsheet · UK", "Example data shown"),
    ("12-leadwork-calculator", "UK-Leadwork-Calculator-Chimney-Flashings.xlsx", 2,
     "Leadwork Calculator", ["Chimney flashings & soakers", "Weight by lead code", "Rolls to order & cost",
                             "Quote with labour & VAT"], ".xlsx spreadsheet · UK", "Example data shown"),
    ("13-materials-price-tracker", "Roofing-Materials-Price-Tracker.xlsx", 2,
     "Materials Price Tracker", ["Compare up to 4 merchants", "Cheapest price highlighted", "Track price rises",
                                 "Price for quotes with a buffer"], ".xlsx spreadsheet · UK", "Example data shown"),
    ("14-day-rate-calculator", "Trades-Day-Rate-and-Pricing-Calculator-UK.xlsx", 3,
     "Day Rate Calculator", ["Break-even & target day rate", "From your own running costs", "Weather & admin days built in",
                             "Price a job in minutes"], ".xlsx spreadsheet · UK", "Example data shown"),
    ("15-tools-van-register", "Tools-Ladder-and-Van-Register.xlsx", 2,
     "Tools, Ladder & Van Register", ["Serial numbers & values for insurance", "Van kit vs your insurance limit",
                                      "Ladder check log", "MOT & renewal countdowns"], ".xlsx spreadsheet · UK", "Example data shown"),
    ("16-roof-survey-notebook", "Roof-Survey-Notebook-A4.pdf", 4,
     "Roof Survey Sheets", ["Measurements & pitch", "16-point condition checklist", "Sketch grid & quote notes",
                            "50 surveys · A4 printable"], "A4 PDF · print at home", "Actual page from the book"),
]

TPL = """<!DOCTYPE html><html><head><meta charset="utf-8"><style>
body{margin:0;width:1500px;height:1125px;font-family:Arial,Helvetica,sans-serif;background:#1F3864;display:flex;overflow:hidden}
.l{width:560px;padding:90px 50px 60px 70px;color:#fff;display:flex;flex-direction:column}
h1{font-size:64px;line-height:1.08;margin:0 0 40px}
li{font-size:30px;line-height:1.35;margin-bottom:18px}
ul{padding-left:30px;margin:0}
.fmt{margin-top:auto;font-size:28px;background:#FFF2CC;color:#1F3864;padding:14px 22px;border-radius:10px;font-weight:bold;align-self:flex-start}
.r{flex:1;display:flex;align-items:center;justify-content:center;padding:40px 50px 40px 0;position:relative}
.r img{max-width:100%;max-height:1000px;padding:10px;background:#fff;box-shadow:0 20px 50px rgba(0,0,0,.45);border-radius:6px}
.ex{position:absolute;bottom:18px;right:60px;color:#cfd8ea;font-size:20px}
</style></head><body><div class="l"><h1>__T__</h1><ul>__B__</ul><div class="fmt">__F__</div></div>
<div class="r"><img src="data:image/png;base64,__IMG__"><div class="ex">__N__</div></div></body></html>"""


def main():
    tmp = tempfile.mkdtemp()
    for folder, fname, pg, title, bullets, fmt, note in JOBS:
        src = os.path.join(HERE, folder, fname)
        work = os.path.join(tmp, folder); os.makedirs(work)
        shutil.copy(src, work)
        pdf = os.path.join(work, fname)
        if not fname.endswith(".pdf"):
            subprocess.run(["python3", SOFFICE, "--headless", "--convert-to", "pdf", fname], cwd=work,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            pdf = os.path.join(work, os.path.splitext(fname)[0] + ".pdf")
        subprocess.run(["pdftoppm", "-png", "-r", "130", "-f", str(pg), "-l", str(pg), "-singlefile", pdf,
                        os.path.join(work, "page")], check=True)
        from PIL import Image, ImageOps
        im = Image.open(os.path.join(work, "page.png")).convert("RGB")
        box = ImageOps.invert(im.convert("L")).point(lambda v: 255 if v > 12 else 0).getbbox()
        if box:  # trim white margins so the real content fills the frame
            pad = 40
            im = im.crop((max(0, box[0]-pad), max(0, box[1]-pad), min(im.width, box[2]+pad), min(im.height, box[3]+pad)))
        im.save(os.path.join(work, "page.png"))
        img = base64.b64encode(open(os.path.join(work, "page.png"), "rb").read()).decode()
        html = (TPL.replace("__T__", title).replace("__B__", "".join(f"<li>{b}</li>" for b in bullets))
                .replace("__F__", fmt).replace("__N__", note).replace("__IMG__", img))
        hp = os.path.join(work, "t.html"); open(hp, "w").write(html)
        out = os.path.join(HERE, folder, "etsy-thumbnail.png")
        js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();"
              "const p=await b.newPage({viewport:{width:1500,height:1125},deviceScaleFactor:2});"
              f"await p.goto('file://{hp}');await p.screenshot({{path:'{out}'}});await b.close()}})()")
        subprocess.run(["node", "-e", js], check=True)
        print("made", out)


if __name__ == "__main__":
    main()
