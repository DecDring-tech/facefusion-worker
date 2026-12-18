"""Build product 14: Trades Day Rate & Pricing Calculator (UK).
Run: python build_dayrate.py  -> Trades-Day-Rate-and-Pricing-Calculator-UK.xlsx
Everything is a formula; blue cells are inputs. Recalc with the xlsx skill's recalc.py afterwards."""
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule

OUT = "Trades-Day-Rate-and-Pricing-Calculator-UK.xlsx"
F = "Arial"
BLUE = Font(name=F, color="0000FF")
BOLD = Font(name=F, bold=True)
NORM = Font(name=F)
H1 = Font(name=F, bold=True, size=16, color="1F3864")
H2 = Font(name=F, bold=True, size=12, color="FFFFFF")
HFILL = PatternFill("solid", fgColor="1F3864")
INFILL = PatternFill("solid", fgColor="FFF2CC")
OUTFILL = PatternFill("solid", fgColor="E2EFDA")
GREY = Font(name=F, italic=True, color="595959", size=9)
thin = Side(style="thin", color="BFBFBF")
BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
GBP = '£#,##0;(£#,##0);-'
GBP2 = '£#,##0.00;(£#,##0.00);-'
PCT = '0.0%'

wb = Workbook()

# ---------------- Start Here ----------------
s = wb.active
s.title = "Start Here"
s.column_dimensions["A"].width = 100
lines = [
    ("Trades Day Rate & Pricing Calculator (UK)", H1),
    ("Work out the day rate you need to charge to cover your costs and pay yourself what you want.", NORM),
    ("", NORM),
    ("HOW TO USE (about 15 minutes)", BOLD),
    ("1. 'Overheads' tab: type what each running cost costs you, and how often (week / month / year). Delete the example amounts.", NORM),
    ("2. 'Day Rate' tab: type your target profit, holidays, days lost to weather/illness, and time spent on quotes and admin.", NORM),
    ("3. Read your break-even day rate and the day rate you need. Type what you charge now to see the gap.", NORM),
    ("4. 'Job Price Check' tab: price a job from days on site + materials + hire, using your day rate.", NORM),
    ("5. 'What If' tab: see how the day rate moves with more bad-weather days or a higher target profit.", NORM),
    ("", NORM),
    ("COLOUR KEY", BOLD),
    ("Blue text on yellow = type here.   Black text = worked out for you (do not type over).   Green = key results.", NORM),
    ("", NORM),
    ("THE EXAMPLE NUMBERS ARE MADE UP. Replace every yellow cell with your own figures.", BOLD),
    ("", NORM),
    ("IMPORTANT", BOLD),
    ("• 'Profit' here means profit BEFORE income tax and National Insurance. To see what you keep after tax, use a tax calculator", NORM),
    ("  (e.g. the gov.uk estimator or our Self-Employed Tax Pot Planner).", NORM),
    ("• If you are VAT-registered, the rates here are before VAT. Add VAT on top for customers where it applies.", NORM),
    ("• Materials are NOT in the day rate. Price them per job (Job Price Check tab) with your own mark-up.", NORM),
    ("• This is a planning tool, not financial or tax advice. Check big decisions with an accountant.", NORM),
    ("", NORM),
    ("Made with the help of AI. The formulas were checked against worked examples.", GREY),
]
for i, (t, f) in enumerate(lines, 1):
    c = s.cell(row=i, column=1, value=t)
    c.font = f
    c.alignment = Alignment(wrap_text=True, vertical="top")

# ---------------- Overheads ----------------
o = wb.create_sheet("Overheads")
o.column_dimensions["A"].width = 38
o.column_dimensions["B"].width = 14
o.column_dimensions["C"].width = 14
o.column_dimensions["D"].width = 16
o.column_dimensions["E"].width = 44
o["A1"] = "Business running costs (overheads)"; o["A1"].font = H1
o["A2"] = "Type the amount and pick how often you pay it. Leave blank or 0 if it doesn't apply."; o["A2"].font = GREY
hdr = ["Cost", "Amount £", "How often", "Per year £", "Notes"]
for j, h in enumerate(hdr, 1):
    c = o.cell(row=4, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
items = [
    ("Van finance / lease", 350, "Month", ""),
    ("Van insurance", 1400, "Year", ""),
    ("Fuel", 60, "Week", "Business miles only"),
    ("Van servicing, tyres, MOT", 900, "Year", ""),
    ("Public liability insurance", 450, "Year", ""),
    ("Tool insurance / other insurance", 200, "Year", ""),
    ("Tools & equipment (replacement)", 1200, "Year", "Average per year"),
    ("Workwear & PPE", 300, "Year", ""),
    ("Phone & internet", 40, "Month", "Business share"),
    ("Accountant / bookkeeping", 600, "Year", ""),
    ("Software & apps", 25, "Month", "Invoicing, accounts, etc."),
    ("Advertising & website", 50, "Month", ""),
    ("Training, cards & memberships", 250, "Year", ""),
    ("Bank charges", 8, "Month", ""),
    ("Storage / yard rent", 0, "Month", ""),
    ("Skips & waste (if not charged per job)", 0, "Year", ""),
    ("Pension contributions", 0, "Month", "If you want them covered by the rate"),
    ("Other 1", 0, "Year", ""),
    ("Other 2", 0, "Year", ""),
    ("Other 3", 0, "Year", ""),
]
first = 5
for k, (name, amt, freq, note) in enumerate(items):
    r = first + k
    o.cell(row=r, column=1, value=name).font = BLUE
    o.cell(row=r, column=2, value=amt).font = BLUE
    o.cell(row=r, column=3, value=freq).font = BLUE
    for col in (1, 2, 3):
        o.cell(row=r, column=col).fill = INFILL
    o.cell(row=r, column=2).number_format = GBP2
    o.cell(row=r, column=4, value=f'=IF(B{r}="",0,B{r}*IF(C{r}="Week",52,IF(C{r}="Month",12,1)))').number_format = GBP
    o.cell(row=r, column=5, value=note).font = GREY
    for col in range(1, 6):
        o.cell(row=r, column=col).border = BOX
last = first + len(items) - 1
dv = DataValidation(type="list", formula1='"Week,Month,Year"', allow_blank=True)
o.add_data_validation(dv); dv.add(f"C{first}:C{last}")
tot = last + 1
o.cell(row=tot, column=1, value="Total overheads per year").font = BOLD
o.cell(row=tot, column=4, value=f"=SUM(D{first}:D{last})").number_format = GBP
o.cell(row=tot, column=4).font = BOLD; o.cell(row=tot, column=4).fill = OUTFILL
OVH = f"Overheads!$D${tot}"

# ---------------- Day Rate ----------------
d = wb.create_sheet("Day Rate")
d.column_dimensions["A"].width = 60
d.column_dimensions["B"].width = 16
d.column_dimensions["C"].width = 56
d["A1"] = "Your day rate"; d["A1"].font = H1
rows = [
    # (row, label, value/formula, fmt, input?, note)
    (3, "STEP 1 — Your working year", None, None, False, ""),
    (4, "Weeks in a year", 52, '0', False, ""),
    (5, "Holiday weeks you take (not counting bank holidays)", 4, '0.0', True, "Holiday weeks on top of bank holidays (don't count Christmas/Boxing Day twice)"),
    (6, "Bank holidays you don't work", 8, '0', True, "England & Wales 8, Scotland 9, Northern Ireland 10"),
    (7, "Days you work per week", 5, '0.0', True, ""),
    (8, "Days lost to weather per year", 15, '0', True, "Roofers: be honest — rain, wind, frost"),
    (9, "Days lost to illness / van off the road", 5, '0', True, ""),
    (10, "Working days in the year", "=MAX(0,(B4-B5)*B7-B6-B8-B9)", '0', False, ""),
    (11, "% of working time NOT paid (quoting, admin, buying, travel)", 0.15, PCT, True, "Time you can't bill a customer for"),
    (12, "Paid (billable) days per year", "=B10*(1-B11)", '0.0', False, ""),
    (13, "Hours on site per paid day", 8, '0.0', True, ""),
    (15, "STEP 2 — What it must cover", None, None, False, ""),
    (16, "Overheads per year (from Overheads tab)", f"={OVH}", GBP, False, ""),
    (17, "Profit you want per year (before tax & NI)", 40000, GBP, True, "What you want to earn for yourself, before tax"),
    (18, "Buffer for slow months / bad debts (%)", 0.05, PCT, True, "Extra on top, as a % of the above"),
    (19, "Money the day rate must bring in per year", "=(B16+B17)*(1+B18)", GBP, False, "Labour only — materials are priced separately"),
    (21, "STEP 3 — Your rates", None, None, False, ""),
    (22, "Break-even day rate (covers overheads only, £0 profit)", '=IF(B12>0,B16/B12,0)', GBP2, False, "Charge less than this and you lose money"),
    (23, "Day rate you need", '=IF(B12>0,B19/B12,0)', GBP2, False, "Excludes VAT and materials"),
    (24, "Hourly rate you need", '=IF(B13>0,B23/B13,0)', GBP2, False, ""),
    (25, "Day rate incl. 20% VAT (only if VAT-registered)", '=B23*1.2', GBP2, False, "What a domestic customer would pay"),
    (27, "STEP 4 — Check what you charge now", None, None, False, ""),
    (28, "Your current day rate (labour, ex VAT)", 220, GBP2, True, ""),
    (29, "Profit per year at your current rate (before tax)", "=B28*B12/(1+B18)-B16", GBP, False, "After overheads and buffer"),
    (30, "Gap to your target profit", "=B29-B17", GBP, False, "Negative = you are short of your target"),
    (31, "Change in day rate needed", '=IF(B28>0,B23/B28-1,0)', PCT, False, "e.g. 12% = put your rate up 12%"),
    (32, "Verdict", '=IF(B12<=0,"Check Step 1 - no paid days left",IF(B28<B22,"LOSING MONEY - below break-even",IF(B28<B23,"Covering costs but below your target","At or above your target")))', None, False, ""),
]
for r, label, val, fmt, inp, note in rows:
    a = d.cell(row=r, column=1, value=label)
    if val is None:
        a.font = H2; a.fill = HFILL
        d.cell(row=r, column=2).fill = HFILL; d.cell(row=r, column=3).fill = HFILL
        continue
    a.font = NORM; a.border = BOX
    b = d.cell(row=r, column=2, value=val); b.border = BOX
    if fmt: b.number_format = fmt
    if inp:
        b.font = BLUE; b.fill = INFILL
    else:
        b.font = NORM
    d.cell(row=r, column=3, value=note).font = GREY
for r in (22, 23, 24, 29, 32):
    d.cell(row=r, column=2).fill = OUTFILL; d.cell(row=r, column=2).font = BOLD
d["B32"].alignment = Alignment(wrap_text=True)
d.column_dimensions["B"].width = 22
d.conditional_formatting.add("B30", CellIsRule(operator="lessThan", formula=["0"], font=Font(name=F, color="C00000", bold=True)))
d["A34"] = "Profit here is before income tax and Class 4 NI. Rates exclude materials and VAT. Planning tool only, not advice."
d["A34"].font = GREY

# ---------------- Job Price Check ----------------
j = wb.create_sheet("Job Price Check")
j.column_dimensions["A"].width = 46
j.column_dimensions["B"].width = 16
j.column_dimensions["C"].width = 50
j["A1"] = "Job price check"; j["A1"].font = H1
j["A2"] = "Price one job using the day rate from the Day Rate tab. Type the yellow cells."; j["A2"].font = GREY
jrows = [
    (4, "Job name / ref", "Example: front slope re-tile", None, True, ""),
    (5, "Days on site (one person)", 3, '0.0', True, "Total person-days, e.g. 2 people x 1.5 days = 3"),
    (6, "Your day rate (from Day Rate tab)", "='Day Rate'!B23", GBP2, False, "Change it on the Day Rate tab"),
    (7, "Labour", "=B5*B6", GBP2, False, ""),
    (8, "Materials cost to you (ex VAT)", 1200, GBP2, True, ""),
    (9, "Mark-up on materials (%)", 0.15, PCT, True, "Covers collecting, waste, risk"),
    (10, "Materials charged", "=B8*(1+B9)", GBP2, False, ""),
    (11, "Hire: scaffold / skip / access (ex VAT)", 650, GBP2, True, ""),
    (12, "Mark-up on hire (%)", 0.10, PCT, True, ""),
    (13, "Hire charged", "=B11*(1+B12)", GBP2, False, ""),
    (14, "Price ex VAT", "=B7+B10+B13", GBP2, False, ""),
    (15, "VAT-registered? (Yes/No)", "No", None, True, "Domestic jobs: VAT on top if you are registered"),
    (16, "VAT (20%)", '=IF(B15="Yes",B14*0.2,0)', GBP2, False, "Reverse charge jobs (CIS, VAT-registered contractor): no VAT added here — check your invoice wording"),
    (17, "Price to quote", "=B14+B16", GBP2, False, ""),
    (19, "Check: profit on this job (before tax)", "=B7-B5*'Day Rate'!B22+(B10-B8)+(B13-B11)", GBP2, False, "Labour above break-even + mark-ups"),
    (20, "Check: profit as % of price ex VAT", '=IF(B14>0,B19/B14,0)', PCT, False, ""),
]
for r, label, val, fmt, inp, note in jrows:
    j.cell(row=r, column=1, value=label).font = NORM
    j.cell(row=r, column=1).border = BOX
    b = j.cell(row=r, column=2, value=val); b.border = BOX
    if fmt: b.number_format = fmt
    if inp:
        b.font = BLUE; b.fill = INFILL
    j.cell(row=r, column=3, value=note).font = GREY
    j.cell(row=r, column=3).alignment = Alignment(wrap_text=True)
for r in (17, 19):
    j.cell(row=r, column=2).fill = OUTFILL; j.cell(row=r, column=2).font = BOLD
dv2 = DataValidation(type="list", formula1='"Yes,No"', allow_blank=False)
j.add_data_validation(dv2); dv2.add("B15")
j.column_dimensions["B"].width = 26

# ---------------- What If ----------------
w = wb.create_sheet("What If")
w.column_dimensions["A"].width = 30
w["A1"] = "What if? Day rate you need"; w["A1"].font = H1
w["A2"] = ("Rows = profit you want per year. Columns = days lost to weather. "
           "Everything else comes from the Day Rate and Overheads tabs."); w["A2"].font = GREY
w["A4"] = "Profit wanted ↓  /  weather days →"; w["A4"].font = BOLD
weather = [0, 10, 15, 20, 30, 40]
profits = [25000, 30000, 35000, 40000, 45000, 50000, 60000, 70000]
for k, wd in enumerate(weather):
    c = w.cell(row=4, column=2 + k, value=wd); c.font = BLUE; c.fill = INFILL; c.number_format = '0'
    w.column_dimensions[chr(66 + k)].width = 13
for i, p in enumerate(profits):
    r = 5 + i
    c = w.cell(row=r, column=1, value=p); c.font = BLUE; c.fill = INFILL; c.number_format = GBP
    for k in range(len(weather)):
        col = chr(66 + k)
        # paid days with this many weather days, same other inputs
        days = (f"(MAX(0,('Day Rate'!$B$4-'Day Rate'!$B$5)*'Day Rate'!$B$7-'Day Rate'!$B$6-{col}$4-'Day Rate'!$B$9)"
                f"*(1-'Day Rate'!$B$11))")
        f = f"=IF({days}>0,('Day Rate'!$B$16+$A{r})*(1+'Day Rate'!$B$18)/{days},0)"
        cc = w.cell(row=r, column=2 + k, value=f); cc.number_format = GBP; cc.border = BOX; cc.font = NORM
w["A14"] = "Yellow headings can be changed too."; w["A14"].font = GREY

from copy import copy
for ws in wb.worksheets:
    for row in ws.iter_rows():
        for c in row:
            if c.font is None or c.font.name != F:
                nf = copy(c.font); nf.name = F; c.font = nf
    ws.sheet_view.showGridLines = False
    ws.page_setup.orientation = "landscape"
    ws.page_setup.paperSize = ws.PAPERSIZE_A4
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
wb.save(OUT)
print("saved", OUT)
