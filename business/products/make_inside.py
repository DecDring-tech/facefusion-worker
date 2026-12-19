"""Make a 'What's inside' Etsy image (3000 x 2250) for each spreadsheet product, listing its REAL tabs.
Tab names are read from the file itself; the one-line description is the sheet's own title (cell A1),
except where A1 is a column header (then a short description from OVERRIDE). python make_inside.py"""
import os, glob, subprocess, tempfile
from openpyxl import load_workbook

HERE = os.path.dirname(os.path.abspath(__file__))
OVERRIDE = {  # (product folder prefix, tab) -> description, where A1 is a column header or blank
    ("43", "Dashboard"): "Tax-year totals, £1,000 test, dates, platform check",
    ("43", "Sales"): "500 sales: own items vs trading, costs, profit",
    ("43", "Other Costs"): "Packaging, materials and other selling costs",
    ("43", "Settings"): "Tax year, calendar year, where you sell",
    ("42", "Dashboard"): "Debt-free date, interest, both methods, chart",
    ("42", "Debts"): "Up to 10 debts: owed, APR, minimum payment",
    ("42", "Snowball"): "Smallest debt first, month by month, 30 years",
    ("42", "Avalanche"): "Highest APR first, month by month, 30 years",
    ("41", "Dashboard"): "Days to go, money, guests, meals, jobs, chart",
    ("41", "Budget"): "60 lines: price, paid, still to pay, due dates",
    ("41", "Guests"): "300 guests: RSVP, meal, table, gifts, thank-yous",
    ("41", "Tables"): "Guests per table, seats left, over-full flags",
    ("41", "Checklist"): "31 jobs counted back from your date (add more)",
    ("41", "Settings"): "Names, date, budget, meals, seats per table",
    ("39", "Dashboard"): "12 months: in, spent, saved, left over, chart",
    ("39", "This month"): "Plan vs actual, what's left, over-budget flags",
    ("39", "Money in & out"): "1,500 lines: date, what, category, amount",
    ("39", "Plan"): "60 categories, a different amount any month",
    ("39", "Actual by month"): "Every category, all 12 months, vs plan",
    ("39", "Savings goals"): "12 goals: how much a month to hit each",
    ("39", "Settings"): "Your name, first month, month to show",
    ("38", "Dashboard"): "Team totals, NI, pension, chart",
    ("38", "Settings"): "2026-27 rates from gov.uk (editable)",
    ("38", "People"): "20 people: pay, NI, pension, cost per hour",
    ("37", "Dashboard"): "The answer, next deadline, late count, chart",
    ("37", "Settings"): "Check date, update periods, thresholds",
    ("37", "Income"): "Qualifying income per tax year, tested",
    ("37", "Deadlines"): "Every update and return, sent or late",
    ("36", "Dashboard"): "Totals by status and a chase list",
    ("36", "Settings"): "Check date, due-soon days, usual terms",
    ("36", "Jobs"): "200 jobs: held, owed, overdue, next due",
    ("35", "Dashboard"): "12-month total, room left, status, chart",
    ("35", "Settings"): "Thresholds, warning level, first month",
    ("35", "Monthly sales"): "36 months: rolling total and checks",
    ("35", "Next 30 days"): "The one-big-contract test",
    ("34", "Dashboard"): "13 weeks: in, out, balances, lowest point, chart",
    ("34", "Settings"): "Start date, bank balance, overdraft, buffer",
    ("34", "Money in"): "Payments you expect, how sure, repeats",
    ("34", "Money out"): "Bills, wages, finance, tax, repeats",
    ("34", "Lists"): "Drop-down choices",
    ("33", "Dashboard"): "Each item both ways, the saving, money needed",
    ("33", "Settings"): "Business name and the cost of money",
    ("33", "Items"): "Hire and buy costs for up to 30 items",
    ("32", "Dashboard"): "Overdue, due soon, balances, statement check",
    ("32", "Settings"): "Business name, check date, how far ahead 'due soon' looks",
    ("32", "Suppliers"): "Up to 20 suppliers, their terms and last statement",
    ("32", "Invoices"): "Invoices, credits, payments: due date, status",
    ("32", "Lists"): "Drop-down choices",
    ("31", "Dashboard"): "Each vehicle both ways, what you can claim, totals",
    ("31", "Settings"): "Tax year and HMRC's rates (2025-26 and 2026-27 filled in)",
    ("31", "Vehicles"): "Miles, business share, actual vs flat rate",
    ("31", "Costs"): "Every fuel, insurance, repair and parking cost",
    ("31", "Home"): "Hours worked at home each month and the flat rate",
    ("31", "Lists"): "Drop-down choices",
    ("30", "Dashboard"): "Holiday left, who's off today, 12-week calendar",
    ("30", "Settings"): "Leave year, bank holidays in or on top, limits",
    ("30", "Bank holidays"): "England & Wales 2026–2028 filled in; change for your area",
    ("30", "Staff"): "Each person's working days, holiday and days left",
    ("30", "Leave"): "Every spell of leave: who, type, dates, half days",
    ("30", "Lists"): "Drop-down choices: leave types",
    ("29", "Dashboard"): "Totals by tax return box, profit, CIS, month by month",
    ("29", "Settings"): "Business name and which tax year",
    ("29", "Money in and out"): "Every payment: date, category, amount, receipt ref",
    ("29", "Lists"): "Categories and the tax return box each one goes in",
    ("28", "Dashboard"): "Weeks booked ahead, next free day, 12-week planner",
    ("28", "To do"): "Printable: clashes and what's not ready before a start",
    ("28", "Settings"): "Your teams and when to start reminding you",
    ("28", "Days off"): "Bank holidays (England & Wales) and your own days off",
    ("28", "Jobs"): "Each job: team, status, start, days, deposit, ready?",
    ("28", "Lists"): "Drop-down choices: job status",
    ("27", "Dashboard"): "To-do list, totals, job lookup with the revised price",
    ("27", "To do"): "Printable to-do: chase, invoice, confirm in writing",
    ("27", "Customer sheet"): "One job's extras and new price, for that customer",
    ("27", "Settings"): "VAT and when to chase an answer",
    ("27", "Jobs"): "Each job's original price and what's outstanding",
    ("27", "Extras"): "Every extra: price, answer, who agreed, how, invoiced",
    ("27", "Lists"): "Drop-down choices: reasons, answers, how agreed",
    ("26", "Dashboard"): "Reorder list, stock value by place and category, job lookup",
    ("26", "Settings"): "Your vans, yard and stores",
    ("26", "Items"): "What you keep: reorder level, cost per unit, supplier",
    ("26", "Movements"): "Counts, deliveries, used on jobs, returns, write-offs",
    ("26", "Lists"): "Drop-down choices: categories, movement types",
    ("25", "Dashboard"): "Totals by dates, job lookup, by type and carrier, to-sort-out lists",
    ("25", "Settings"): "Keep-for years, register re-check and warning days",
    ("25", "Carriers"): "Who takes your waste, registration numbers, register checks",
    ("25", "Waste log"): "One row per load: ticket number, cost, charged, scrap money",
    ("25", "Lists"): "Drop-down choices: waste types, units, carrier types",
    ("24", "Report"): "The printable report for the customer",
    ("24", "Settings"): "Your business details and VAT",
    ("24", "Job details"): "Customer, property, date, reason, how inspected",
    ("24", "Findings"): "What you saw, area by area, with photos and prices",
    ("24", "Lists"): "Drop-down choices: areas, conditions, causes",
    ("23", "Dashboard"): "Contact list, work due by month and by area",
    ("23", "Settings"): "Business name, look-ahead, re-contact gap, areas",
    ("23", "Customers"): "Each customer's repeat jobs, due dates, contact OK",
    ("23", "Lists"): "Drop-down choices and example repeat jobs",
    ("22", "Dashboard"): "On site now, cost so far, extra weeks, action list",
    ("22", "Settings"): "Warning days, inspection reminder, how you're charged",
    ("22", "Hires"): "Every scaffold, skip and hire: dates, price, status",
    ("22", "Lists"): "Hire types for the drop-down",
    ("03", "Summary"): "Tax-year totals and month by month", ("03", "Payments"): "Every payment: gross, materials, CIS deducted, net",
    ("03", "Settings"): "Your details, tax year, usual CIS rate", ("03", "Statements"): "One row per monthly statement, checked against your payments",
    ("04", "Subbies"): "Subcontractor register: UTR, verification, rate", ("04", "Payments"): "Every payment to a subcontractor",
    ("04", "Settings"): "Business details, HMRC references, tax year", ("04", "Return lines"): "One line per subbie for the monthly return",
    ("05", "Dashboard"): "Win rate, income, profit, by job type and month", ("05", "Jobs"): "One row per job: quote, costs, status, profit",
    ("05", "Settings"): "Day rate, cost per mile, job types",
    ("07", "My details"): "Your business details, entered once", ("07", "Quote"): "Printable quote: VAT, reverse charge, CIS",
    ("07", "Invoice"): "Printable invoice: VAT, reverse charge, CIS",
    ("09", "Payments"): "Payments to HMRC: balancing payment, payments on account",
    ("12", "Order & Quote"): "Rolls to order, lead cost, labour, markup, CHECKS",
    ("12", "Chimney helper"): "Enter the chimney size — it suggests the usual pieces",
    ("12", "Quote"): "Printable customer quote (no costs or profit on it)",
    ("19", "Settings"): "Day rate, mark-ups, minimum charge, VAT", ("19", "Repairs"): "Time, materials and access for each repair",
    ("19", "Price Guide"): "Printable prices-from list for customers",
    ("20", "Dashboard"): "Total owed, how late, who to chase, days to get paid",
    ("20", "Settings"): "Your terms, chase gap, interest-rate table",
    ("20", "Invoices"): "One row per invoice: due date, days late, interest",
    ("20", "Reminder Wording"): "Friendly, second and final reminder texts",
    ("21", "Dashboard"): "Each source: enquiries, jobs won, cost per job, profit",
    ("21", "Settings"): "Your sources (up to 12) and usual margin",
    ("21", "Enquiries"): "Every enquiry: source, quote, won or lost",
    ("21", "Spend"): "Every lead fee, listing, leaflet and advert",
    ("13", "Price log"): "Every price from receipts and merchant quotes",
    ("13", "Lists"): "Your merchants and the items you buy (step 1)",
    ("15", "Dashboard"): "Kit value, missing serials, ladders and dates due", ("15", "Tools"): "Serial numbers, values, where kept",
    ("17", "Timesheet"): "One line per person, per job, per day", ("17", "Jobs"): "Hours, people and labour cost per job",
}
SKIP = set()  # every visible tab is listed, so the tab count is true
TPL = """<!DOCTYPE html><html><head><meta charset="utf-8"><style>
body{margin:0;width:1500px;height:1125px;font-family:Arial,Helvetica,sans-serif;background:#1F3864;color:#fff;overflow:hidden}
.w{padding:80px 90px}
h1{font-size:60px;margin:0 0 10px} .s{font-size:28px;color:#cfd8ea;margin-bottom:45px}
.t{display:flex;align-items:baseline;background:#fff;color:#1F3864;border-radius:12px;margin-bottom:20px;padding:24px 30px}
.n{font-weight:bold;font-size:36px;min-width:400px} .d{font-size:31px;color:#333}
.f{position:absolute;bottom:50px;left:90px;font-size:26px;background:#FFF2CC;color:#1F3864;padding:12px 20px;border-radius:10px;font-weight:bold}
</style></head><body><div class="w"><h1>What's inside</h1><div class="s">__TITLE__ · __N__ tabs</div>__ROWS__</div>
<div class="f">1 spreadsheet file (.xlsx) · instant download</div></body></html>"""


def main():
    tmp = tempfile.mkdtemp()
    for path in sorted(glob.glob(os.path.join(HERE, "*", "*.xlsx"))):
        wb = load_workbook(path)
        tabs = [ws for ws in wb if ws.title not in SKIP and ws.sheet_state == "visible"]
        rows = []
        for ws in tabs:
            a1 = ws["A1"].value
            desc = OVERRIDE.get((os.path.basename(os.path.dirname(path))[:2], ws.title)) or (a1 if isinstance(a1, str) and not a1.startswith("=") else "")
            if desc == ws.title:
                desc = ""
            if ws.title in ("How to use", "Start Here"):
                desc = "Step-by-step instructions and colour key"
            rows.append(f'<div class="t"><div class="n">{ws.title}</div><div class="d">{desc.split(" (")[0][:60]}</div></div>')
        title = tabs[0]["A1"].value if isinstance(tabs[0]["A1"].value, str) else os.path.basename(path)
        html = TPL.replace("__TITLE__", title.split(" — ")[0]).replace("__N__", str(len(tabs))).replace("__ROWS__", "".join(rows))
        if len(tabs) > 7:  # tighter rows so 8+ tabs fit above the footer badge
            html = html.replace("</style>", ".t{padding:13px 30px;margin-bottom:11px} .n{font-size:32px} .d{font-size:27px} .s{margin-bottom:28px} .w{padding-top:60px}</style>")
        hp = os.path.join(tmp, os.path.basename(path) + ".html"); open(hp, "w").write(html)
        out = os.path.join(os.path.dirname(path), "etsy-whats-inside.png")
        js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();"
              "const p=await b.newPage({viewport:{width:1500,height:1125},deviceScaleFactor:2});"
              f"await p.goto('file://{hp}');await p.screenshot({{path:'{out}'}});await b.close()}})()")
        subprocess.run(["node", "-e", js], check=True)
        print("made", out, len(tabs), "tabs")


if __name__ == "__main__":
    main()
