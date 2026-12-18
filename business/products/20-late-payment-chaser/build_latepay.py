"""Build product 20: Late Payment & Invoice Chaser (UK trades).
Run: python3 build_latepay.py  -> Late-Payment-Invoice-Chaser-UK.xlsx (next to this script)
Everything is a formula; blue-on-yellow cells are inputs. Recalc with the xlsx skill's recalc.py afterwards.

Law used (Late Payment of Commercial Debts (Interest) Act 1998, business-to-business only):
- statutory interest = Bank of England base rate on the reference day + 8%, simple interest per day;
  the rate is fixed for the six months (1 Jan-30 Jun / 1 Jul-31 Dec) in which the debt became overdue,
  using the base rate on 31 Dec / 30 Jun just before;
- fixed recovery sum per invoice: under £1,000 -> £40, £1,000 to £9,999.99 -> £70, £10,000 or more -> £100;
- if no payment date was agreed, payment is due 30 days after the invoice.
Homeowners (consumers) are NOT covered by the Act: only what your own terms say.
"""
import os
from copy import copy
from datetime import date
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule, FormulaRule

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Late-Payment-Invoice-Chaser-UK.xlsx")
F = "Arial"
BLUE = Font(name=F, color="0000FF")
BOLD = Font(name=F, bold=True)
NORM = Font(name=F)
H1 = Font(name=F, bold=True, size=16, color="1F3864")
H2 = Font(name=F, bold=True, size=11, color="FFFFFF")
HFILL = PatternFill("solid", fgColor="1F3864")
INFILL = PatternFill("solid", fgColor="FFF2CC")
OUTFILL = PatternFill("solid", fgColor="E2EFDA")
REDFILL = PatternFill("solid", fgColor="F8CBAD")
GREY = Font(name=F, italic=True, color="595959", size=9)
thin = Side(style="thin", color="BFBFBF")
BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
GBP = '£#,##0;(£#,##0);-'
GBP2 = '£#,##0.00;(£#,##0.00);-'
PCT = '0.00%'
DATE = 'dd/mm/yyyy'
N_ROWS = 200
R0, R1 = 5, 5 + N_ROWS - 1   # data rows on Invoices

wb = Workbook()

# ---------------- Start Here ----------------
s = wb.active
s.title = "Start Here"
s.column_dimensions["A"].width = 110
lines = [
    ("Late Payment & Invoice Chaser (UK trades)", H1),
    ("See who owes you money, how late it is, who to chase today - and what late-payment interest a business customer owes.", NORM),
    ("", NORM),
    ("HOW TO USE (about 10 minutes to set up, then 1 minute per invoice)", BOLD),
    ("1. 'Settings' tab: type your usual payment terms (days) and how often you want to chase. Check the interest-rate table (see below).", NORM),
    ("2. 'Invoices' tab: one row per invoice - number, customer, Business or Homeowner, date, total, terms. Delete the example rows first.", NORM),
    ("3. If part of an invoice is paid, type the total part-paid in 'Part-paid so far'. When the last payment arrives, type its date in", NORM),
    ("   'Date paid in full' and leave 'Part-paid so far' as it was - the sheet then works out interest on the part that was paid late.", NORM),
    ("4. When you chase someone, type the date in 'Last chased'. The sheet tells you when to chase again (CHASE shows in red).", NORM),
    ("5. 'Dashboard' tab: total owed, how late it is, who to chase today, average days to get paid.", NORM),
    ("6. 'Reminder Wording' tab: short polite reminder texts/emails you can copy and edit.", NORM),
    ("", NORM),
    ("COLOUR KEY", BOLD),
    ("Blue text on yellow = type here.   Black text = worked out for you (do not type over).   Green = key results.   Red = needs action.", NORM),
    ("", NORM),
    ("THE EXAMPLE INVOICES AND CUSTOMERS ARE MADE UP. Delete them and type your own.", BOLD),
    ("", NORM),
    ("LATE-PAYMENT INTEREST - WHAT THE SHEET DOES AND DOESN'T DO", BOLD),
    ("• Business customers only (a company, landlord, letting agent, builder...): the Late Payment of Commercial Debts (Interest) Act 1998", NORM),
    ("  lets you claim interest at the Bank of England base rate + 8% a year, plus a fixed sum of £40, £70 or £100 per invoice.", NORM),
    ("  Your own contract can set a different 'substantial' remedy - if your terms say something else, your terms may apply instead.", NORM),
    ("• Homeowners (consumers) are NOT covered by the Act. You can only charge interest if your written terms said so before the job.", NORM),
    ("  The sheet shows no interest for homeowners.", NORM),
    ("• The base rate changes. The rate used is the one on 31 December (for debts that become late from January to June) or", NORM),
    ("  30 June (July to December). Each January and July, check gov.uk ('Late commercial payments: charging interest') and add a row", NORM),
    ("  to the table on the Settings tab. If a row is missing the sheet shows ADD RATE.", NORM),
    ("• Interest is worked out simply: amount owed × rate × days late ÷ 365. Part-payments are treated as paid on time, so if some", NORM),
    ("  were late you could claim a little more than shown. The fixed sum is based on the amount that was paid late.", NORM),
    ("• Business customers with no agreed terms: by law payment is due 30 days after the invoice (Settings tab). Only use shorter", NORM),
    ("  terms for a business if they agreed your terms before the job.", NORM),
    ("• If your contract sets its own late-payment interest or charges, those apply instead of the figures here.", NORM),
    ("• You are responsible for checking the figures and rates before you rely on them or send them to anyone.", NORM),
    ("• This is a record-keeping tool, not legal advice. Before taking anyone to court, read the gov.uk guidance or speak to a solicitor.", NORM),
    ("", NORM),
    ("Made with the help of AI. The formulas were checked against worked examples.", GREY),
]
for i, (t, f) in enumerate(lines, 1):
    c = s.cell(row=i, column=1, value=t)
    c.font = f
    c.alignment = Alignment(wrap_text=True, vertical="top")

# ---------------- Settings ----------------
st = wb.create_sheet("Settings")
for col, wdt in zip("ABCD", (44, 22, 22, 60)):
    st.column_dimensions[col].width = wdt
st["A1"] = "Settings"; st["A1"].font = H1
st["A2"] = "Your usual terms, how often to chase, and the late-payment interest rates."; st["A2"].font = GREY
rows = [
    (4, "Your business name", "Your Business Name", None, "Shown on the Dashboard"),
    (5, "Usual payment terms for homeowners (days)", 14, '0', "Used when a homeowner invoice row has no terms typed"),
    (6, "Work things out as at (leave blank = today)", None, DATE, "Only fill this to look back at a past date. Leave it blank normally"),
    (8, "Chase again every (days)", 7, '0', "After you chase, the sheet asks you to chase again this many days later"),
    (9, "Payment terms for business customers (days)", 30, '0', "The law's default is 30 days. Use less only if the customer agreed your terms before the job"),
]
for r, label, val, fmt, note in rows:
    st.cell(row=r, column=1, value=label).font = NORM
    c = st.cell(row=r, column=2, value=val); c.font = BLUE; c.fill = INFILL; c.border = BOX
    if fmt: c.number_format = fmt
    st.cell(row=r, column=4, value=note).font = GREY
st["A7"] = "Date used for 'how late'"; st["A7"].font = BOLD
st["B7"] = '=IF(B6="",TODAY(),INT(B6))'; st["B7"].number_format = DATE; st["B7"].fill = OUTFILL; st["B7"].border = BOX; st["B7"].font = BOLD

st["A10"] = "Late-payment interest rate table (business customers only)"; st["A10"].font = BOLD
hdr = ["Half-year starting (1 Jan or 1 Jul)", "Bank of England base rate on the reference day", "Interest rate you can claim (base + 8%)", "Reference day / where to check"]
for j, h in enumerate(hdr, 1):
    c = st.cell(row=11, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
    c.alignment = Alignment(wrap_text=True, vertical="center")
st.row_dimensions[11].height = 30
rates = [
    (date(2026, 1, 1), 0.0375, "Base rate on 31 Dec 2025. Check on gov.uk"),
    (date(2026, 7, 1), 0.0375, "Base rate on 30 Jun 2026. Check on gov.uk"),
    (date(2027, 1, 1), 0.04, "Base rate on 31 Dec 2026: 4% since 5 Nov 2026 (news reports say held on 17 Dec). Confirm on gov.uk in January"),
]
RT0, RT1 = 12, 23
for k in range(RT1 - RT0 + 1):
    r = RT0 + k
    a = st.cell(row=r, column=1); b = st.cell(row=r, column=2)
    for c in (a, b):
        c.font = BLUE; c.fill = INFILL; c.border = BOX
    a.number_format = DATE; b.number_format = PCT
    if k < len(rates):
        a.value, b.value, note = rates[k]
        st.cell(row=r, column=4, value=note).font = GREY
    elif k == len(rates):
        st.cell(row=r, column=4, value="Next row: 01/07/2027 - type it once the 30 Jun 2027 base rate is known. Until then late invoices show ADD RATE").font = GREY
    cc = st.cell(row=r, column=3, value=f'=IF(OR(A{r}="",B{r}=""),"",B{r}+0.08)')
    cc.number_format = PCT; cc.border = BOX; cc.fill = OUTFILL
st.cell(row=RT1 + 1, column=1, value="Dates must be 1 January or 1 July. Rates for 2026-27 typed in December 2026 - always check gov.uk.").font = GREY
dvr1 = DataValidation(type="date", operator="between", formula1="DATE(2000,1,1)", formula2="DATE(2100,12,31)", allow_blank=True)
dvr1.error = "Type a date: 1 January or 1 July of a year"; st.add_data_validation(dvr1); dvr1.add(f"A{RT0}:A{RT1}")
dvr2 = DataValidation(type="decimal", operator="between", formula1="0", formula2="0.2", allow_blank=True)
dvr2.error = "Type the base rate as a percentage, e.g. 4%"; st.add_data_validation(dvr2); dvr2.add(f"B{RT0}:B{RT1}")

st["A26"] = "Fixed recovery sum per late invoice (business customers only)"; st["A26"].font = BOLD
for j, h in enumerate(["Invoice total from", "Fixed sum you can claim", "", "Notes"], 1):
    if h:
        c = st.cell(row=27, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
fixed = [(0, 40, "Up to £999.99"), (1000, 70, "£1,000 to £9,999.99"), (10000, 100, "£10,000 or more")]
for k, (frm, amt, note) in enumerate(fixed):
    r = 28 + k
    a = st.cell(row=r, column=1, value=frm); b = st.cell(row=r, column=2, value=amt)
    for c in (a, b):
        c.font = BLUE; c.fill = INFILL; c.border = BOX; c.number_format = GBP
    st.cell(row=r, column=4, value=note).font = GREY
st["A32"] = ("Source: gov.uk 'Late commercial payments: charging interest and debt recovery'. A new law (the Commercial Payments "
             "Bill) was going through Parliament in 2026 - if it changes these rules, update this tab.")
st["A32"].font = GREY; st["A32"].alignment = Alignment(wrap_text=True, vertical="top")
st.merge_cells("A32:D33"); st.row_dimensions[32].height = 18

# ---------------- Invoices ----------------
iv = wb.create_sheet("Invoices")
iv["A1"] = "Invoices - who owes what"; iv["A1"].font = H1
iv["A2"] = ("Blue = type. One row per invoice. Customer type decides if late-payment interest applies (Business only). "
            "Interest and fixed sum are what the law allows you to ask a business customer for - it's your choice whether to.")
iv["A2"].font = GREY
cols = [
    ("A", "Invoice no.", 11, True), ("B", "Customer", 33, True), ("C", "Business or Homeowner", 13, True),
    ("D", "Invoice date", 12, True), ("E", "Invoice total £ (inc VAT)", 13, True), ("F", "Terms (days) - blank = usual", 11, True),
    ("G", "Due date", 12, False), ("H", "Part-paid so far £", 12, True), ("I", "Date paid in full", 12, True),
    ("J", "Still owed £", 12, False), ("K", "Days late", 8, False), ("L", "Status", 17, False),
    ("M", "Interest rate (business)", 11, False), ("N", "Interest to date £", 11, False), ("O", "Fixed sum £", 9, False),
    ("P", "Total you can ask for £", 13, False), ("Q", "Last chased", 12, True), ("R", "Next chase", 12, False),
    ("S", "Chase now?", 9, False), ("T", "Notes", 30, True), ("U", "Days late if unpaid (helper)", 9, False),
    ("V", "Days to get paid (helper)", 9, False),
]
for col, h, wdt, is_in in cols:
    iv.column_dimensions[col].width = wdt
    c = iv[f"{col}4"]; c.value = h; c.font = H2; c.fill = HFILL; c.border = BOX
    c.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")
iv.row_dimensions[4].height = 44
iv.freeze_panes = "C5"

RA = f"Settings!$A${RT0}:$A${RT1}"
RC = f"Settings!$C${RT0}:$C${RT1}"
ASAT = "Settings!$B$7"
for r in range(R0, R1 + 1):
    PAID = f'AND(ISNUMBER(I{r}),I{r}<={ASAT})'
    AFTER = f'AND(ISNUMBER(D{r}),INT(D{r})>{ASAT})'
    DEBT = f'IF({PAID},MAX(0,N(E{r})-N(H{r})),J{r})'
    f = {
        "G": f'=IF(OR(A{r}="",D{r}=""),"",INT(D{r})+IF(F{r}="",IF(C{r}="Business",Settings!$B$9,Settings!$B$5),F{r}))',
        "J": f'=IF(A{r}="","",IF(OR(ISTEXT(E{r}),ISTEXT(H{r})),"CHECK AMOUNT",IF(OR({AFTER},{PAID}),0,MAX(0,N(E{r})-N(H{r})))))',
        "K": f'=IF(G{r}="","",IF({AFTER},0,IF({PAID},MAX(0,INT(I{r})-G{r}),IF(AND(ISNUMBER(J{r}),N(J{r})<=0),0,MAX(0,{ASAT}-G{r})))))',
        "L": (f'=IF(A{r}="","",IF(G{r}="","ADD DATE",IF(ISTEXT(J{r}),"CHECK AMOUNT",IF({AFTER},"After as-at date",'
              f'IF(J{r}<=0,IF(K{r}>0,"Paid late","Paid"),'
              f'IF(K{r}=0,"Not due yet",IF(K{r}<=30,"1-30 days late",IF(K{r}<=60,"31-60 days late",'
              f'IF(K{r}<=90,"61-90 days late","Over 90 days late")))))))))'),
        "M": (f'=IF(OR(A{r}="",C{r}<>"Business",G{r}=""),"",IFERROR(INDEX({RC},MATCH(DATE(YEAR(G{r}+1),'
              f'IF(MONTH(G{r}+1)<=6,1,7),1),{RA},0))+0,"ADD RATE"))'),
        "N": (f'=IF(A{r}="","",IF(OR(C{r}<>"Business",NOT(ISNUMBER(M{r})),NOT(ISNUMBER(J{r})),N(K{r})<=0),0,'
              f'ROUND({DEBT}*M{r}*K{r}/365,2)))'),
        "O": (f'=IF(A{r}="","",IF(AND(C{r}="Business",N(K{r})>0,ISNUMBER(J{r})),IF({DEBT}<=0,0,IF({DEBT}>=Settings!$A$30,Settings!$B$30,'
              f'IF({DEBT}>=Settings!$A$29,Settings!$B$29,Settings!$B$28))),0))'),
        "P": f'=IF(A{r}="","",IF(ISNUMBER(J{r}),J{r}+N{r}+O{r},"CHECK AMOUNT"))',
        "R": f'=IF(OR(A{r}="",N(J{r})<=0,N(K{r})<=0),"",IF(Q{r}="",{ASAT},Q{r}+Settings!$B$8))',
        "S": f'=IF(R{r}="","",IF(R{r}<={ASAT},"CHASE",""))',
        "U": f'=IF(AND(ISNUMBER(J{r}),N(J{r})>0),N(K{r}),0)',
        "V": f'=IF(AND({PAID},ISNUMBER(D{r})),INT(I{r})-INT(D{r}),"")',
    }
    for col, h, wdt, is_in in cols:
        c = iv[f"{col}{r}"]; c.border = BOX
        if is_in:
            c.font = BLUE; c.fill = INFILL
        else:
            c.value = f[col]; c.font = NORM
        if col in "DGIQR": c.number_format = DATE
        elif col in "EHJNOP": c.number_format = GBP2
        elif col == "M": c.number_format = PCT
        elif col in "FKUV": c.number_format = '0'
    iv[f"P{r}"].fill = OUTFILL

ex = [
    ("INV-099", "Mr Taylor (example)", "Homeowner", date(2026, 8, 14), 1150, 14, None, None, date(2026, 12, 1), "Promised to pay end of month"),
    ("INV-101", "Mrs Patel (example)", "Homeowner", date(2026, 10, 2), 4850, 14, None, date(2026, 10, 20), None, ""),
    ("INV-102", "Brookside Lettings Ltd (example)", "Business", date(2026, 10, 9), 1260, 30, None, None, date(2026, 11, 20), "Accounts dept"),
    ("INV-103", "Mr & Mrs Jones (example)", "Homeowner", date(2026, 10, 23), 780, 14, 300, None, date(2026, 12, 14), "Paying in parts"),
    ("INV-104", "Oakfield Builders Ltd (example)", "Business", date(2026, 10, 30), 12400, 30, 6000, None, None, "Subbie work - stage 1"),
    ("INV-105", "Mr Green (example)", "Homeowner", date(2026, 11, 13), 350, 14, None, None, None, ""),
    ("INV-106", "Hill Farm Estates (example)", "Business", date(2026, 11, 20), 2940, 30, None, None, None, ""),
    ("INV-107", "Ms Ahmed (example)", "Homeowner", date(2026, 12, 1), 6200, 14, None, date(2026, 12, 10), None, ""),
    ("INV-108", "Riverside Property Ltd (example)", "Business", date(2026, 12, 5), 640, 14, None, None, None, ""),
]
for k, (no, cust, typ, d, tot, terms, paid, pdate, chased, note) in enumerate(ex):
    r = R0 + k
    iv[f"A{r}"] = no; iv[f"B{r}"] = cust; iv[f"C{r}"] = typ; iv[f"D{r}"] = d; iv[f"E{r}"] = tot
    iv[f"F{r}"] = terms; iv[f"H{r}"] = paid; iv[f"I{r}"] = pdate; iv[f"Q{r}"] = chased; iv[f"T{r}"] = note

dv = DataValidation(type="list", formula1='"Business,Homeowner"', allow_blank=True)
dv.error = "Pick Business or Homeowner"; iv.add_data_validation(dv); dv.add(f"C{R0}:C{R1}")
dvd = DataValidation(type="date", operator="between", formula1="DATE(2000,1,1)", formula2="DATE(2100,12,31)", allow_blank=True)
dvd.error = "Type a date, e.g. 14/03/2027"; iv.add_data_validation(dvd)
for col in "DIQ": dvd.add(f"{col}{R0}:{col}{R1}")
dvn = DataValidation(type="decimal", operator="greaterThanOrEqual", formula1="0", allow_blank=True)
dvn.error = "Type an amount of 0 or more"; iv.add_data_validation(dvn)
for col in "EH": dvn.add(f"{col}{R0}:{col}{R1}")
dvt = DataValidation(type="whole", operator="between", formula1="0", formula2="365", allow_blank=True)
dvt.error = "Type the number of days, 0 to 365"; iv.add_data_validation(dvt); dvt.add(f"F{R0}:F{R1}")
for c5, ftxt in ((st["B5"], None), (st["B8"], None)):
    pass
dvs = DataValidation(type="whole", operator="between", formula1="1", formula2="365", allow_blank=False)
dvs.error = "Type a number of days from 1 to 365"; st.add_data_validation(dvs); dvs.add("B5"); dvs.add("B8"); dvs.add("B9")

iv.conditional_formatting.add(f"S{R0}:S{R1}", CellIsRule(operator="equal", formula=['"CHASE"'], fill=REDFILL, font=Font(name=F, bold=True, color="9C0006")))
iv.conditional_formatting.add(f"L{R0}:L{R1}", FormulaRule(formula=[f'OR(L{R0}="61-90 days late",L{R0}="Over 90 days late")'], fill=REDFILL))
iv.conditional_formatting.add(f"M{R0}:M{R1}", CellIsRule(operator="equal", formula=['"ADD RATE"'], fill=REDFILL))

# ---------------- Dashboard ----------------
db = wb.create_sheet("Dashboard", 1)
db.column_dimensions["A"].width = 54
db.column_dimensions["B"].width = 18
db.column_dimensions["C"].width = 12
db.column_dimensions["D"].width = 50
db["A1"] = "=Settings!B4&\" - money owed\""; db["A1"].font = H1
db["A2"] = '="Worked out as at "&TEXT(Settings!B7,"dd/mm/yyyy")'; db["A2"].font = GREY
I = lambda col: f"Invoices!${col}${R0}:${col}${R1}"


def put(r, label, formula, fmt=GBP2, key=False, note=""):
    db.cell(row=r, column=1, value=label).font = BOLD if key else NORM
    c = db.cell(row=r, column=2, value=formula); c.number_format = fmt; c.border = BOX
    if key:
        c.fill = OUTFILL; c.font = BOLD
    if note:
        db.cell(row=r, column=4, value=note).font = GREY


def head(r, text):
    for j in range(1, 5):
        db.cell(row=r, column=j).fill = HFILL
    db.cell(row=r, column=1, value=text).font = H2


head(4, "MONEY OWED TO YOU")
put(5, "Total still owed", f"=SUM({I('J')})", key=True)
put(6, "Of which late", f'=SUMIFS({I("J")},{I("K")},">0")', key=True)
put(7, "Not due yet", "=B5-B6")
put(8, "Invoices not fully paid", f'=COUNTIFS({I("J")},">0")', '0')
head(10, "HOW LATE (still owed)")
db["B10"].value = None
db.cell(row=10, column=2, value="£").font = H2; db.cell(row=10, column=3, value="Invoices").font = H2
bands = [("1-30 days late", 1, 30), ("31-60 days late", 31, 60), ("61-90 days late", 61, 90), ("Over 90 days late", 91, 100000)]
for k, (lab, lo, hi) in enumerate(bands):
    r = 11 + k
    put(r, lab, f'=SUMIFS({I("J")},{I("K")},">={lo}",{I("K")},"<={hi}")')
    c = db.cell(row=r, column=3, value=f'=COUNTIFS({I("J")},">0",{I("K")},">={lo}",{I("K")},"<={hi}")'); c.number_format = '0'; c.border = BOX
head(16, "TO DO")
put(17, "Invoices to chase today", f'=COUNTIF({I("S")},"CHASE")', '0', key=True, note="Filter the Invoices tab on 'Chase now?' = CHASE")
put(18, "Longest-late unpaid invoice (days)", f"=MAX({I('U')})", '0')
put(19, "...customer", f'=IF(B18>0,INDEX({I("B")},MATCH(B18,{I("U")},0)),"-")', 'General')
put(20, "Rows to fix (ADD RATE / ADD DATE / CHECK AMOUNT)", f'=COUNTIF({I("M")},"ADD RATE")+COUNTIF({I("L")},"ADD DATE")+COUNTIF({I("L")},"CHECK AMOUNT")', '0', note="ADD RATE = add a row on Settings")
head(22, "BUSINESS CUSTOMERS - WHAT THE LAW LETS YOU ADD")
put(23, "Interest on late invoices still unpaid", f'=SUMIFS({I("N")},{I("J")},">0")', note="Late Payment of Commercial Debts (Interest) Act 1998")
put(24, "Fixed sums on late invoices still unpaid", f'=SUMIFS({I("O")},{I("J")},">0")', note="£40 / £70 / £100 per invoice")
put(25, "Interest + fixed sums on invoices paid late", f'=SUMIFS({I("N")},{I("J")},0)+SUMIFS({I("O")},{I("J")},0)', note="You can still ask for these after they've paid")
head(27, "HOW QUICKLY YOU GET PAID")
put(28, "Average days from invoice to paid in full", f'=IFERROR(AVERAGE({I("V")}),"-")', '0.0', note="Paid invoices only")
put(29, "Invoices paid in full", f'=COUNT({I("V")})', '0')
put(30, "...of which paid late", f'=COUNTIF({I("L")},"Paid late")', '0')
db["A32"] = "Homeowners are not covered by the late-payment interest law - the sheet shows no interest for them."; db["A32"].font = GREY

# ---------------- Reminder Wording ----------------
rw = wb.create_sheet("Reminder Wording")
rw.column_dimensions["A"].width = 110
txt = [
    ("Reminder wording - copy, edit, send", H1),
    ("Change the [square brackets]. Keep it polite and factual. Make a note of the date in 'Last chased' on the Invoices tab.", GREY),
    ("", NORM),
    ("1. FRIENDLY REMINDER (a few days late) - text or email", BOLD),
    ("Hi [name], just a quick reminder that invoice [number] for £[amount] was due on [due date]. If it's already on its way, thank you", NORM),
    ("and please ignore this. Bank details are on the invoice. Any questions, give me a ring on [phone]. Thanks, [your name]", NORM),
    ("", NORM),
    ("2. SECOND REMINDER (2-3 weeks late)", BOLD),
    ("Hi [name], invoice [number] for £[amount] is now [days] days overdue (it was due on [due date]). Please can you pay it by [date],", NORM),
    ("or let me know if there's a problem with the work or the invoice so we can sort it out. If paying in one go is difficult,", NORM),
    ("call me and we can agree a plan. Thanks, [your name], [business name], [phone]", NORM),
    ("", NORM),
    ("3a. FINAL REMINDER - BUSINESS CUSTOMER", BOLD),
    ("Dear [name], invoice [number] for £[amount] was due on [due date] and is still unpaid after [days] days. Please pay it in full by [date].", NORM),
    ("As we are both businesses, the Late Payment of Commercial Debts (Interest) Act 1998 allows us to claim interest at [rate]% a year", NORM),
    ("[or: the late-payment interest in our terms, if your contract sets its own]", GREY),
    ("(currently £[interest] and rising) plus a fixed recovery sum of £[40/70/100]. If payment isn't received by [date] we will add these", NORM),
    ("and consider further steps to recover the debt. Regards, [your name], [business name]", NORM),
    ("", NORM),
    ("3b. FINAL REMINDER - HOMEOWNER", BOLD),
    ("Dear [name], invoice [number] for £[amount] for the work at [address] was due on [due date] and is still unpaid. Please pay it in full", NORM),
    ("by [date], or contact me before then to agree how you will pay. If I don't hear from you, I may have to take further steps to", NORM),
    ("recover the money. Regards, [your name], [business name], [phone]", NORM),
    ("", NORM),
    ("GOOD TO KNOW", BOLD),
    ("• Only say you will charge interest to a homeowner if your written terms (agreed before the job) said so.", NORM),
    ("• If your contract sets its own late-payment interest or charges, use those instead of the Act's figures.", NORM),
    ("• Never threaten anything you don't intend to do, contact people at unreasonable times, or tell anyone else about their debt.", NORM),
    ("• Before going to court, gov.uk ('Make a court claim for money') explains the steps, including the letter you must send first.", NORM),
    ("• Keep copies of every reminder you send. This wording is a starting point, not legal advice.", NORM),
]
for i, (t, f) in enumerate(txt, 1):
    c = rw.cell(row=i, column=1, value=t); c.font = f
    c.alignment = Alignment(wrap_text=True, vertical="top")

for ws in wb.worksheets:
    for row in ws.iter_rows():
        for c in row:
            if c.font is None or c.font.name != F:
                nf = copy(c.font); nf.name = F; c.font = nf
    ws.sheet_view.showGridLines = False
    ws.page_setup.paperSize = ws.PAPERSIZE_A4
    ws.page_setup.orientation = "landscape" if ws.title in ("Invoices", "Settings", "Start Here", "Reminder Wording") else "portrait"
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
iv.print_title_rows = "4:4"
iv.print_area = f"A1:T{R1}"
wb.save(OUT)
print("saved", OUT)
