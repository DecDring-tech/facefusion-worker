"""Build product 21: Enquiry & Marketing Tracker (UK trades) - which adverts and lead sites actually bring paying work.
Run: python3 build_enquiry.py -> Enquiry-and-Marketing-Tracker-UK.xlsx (next to this script)
Everything is a formula; blue-on-yellow cells are inputs. Recalc with the xlsx skill's recalc.py afterwards."""
import os
from copy import copy
from datetime import date
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule, FormulaRule

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Enquiry-and-Marketing-Tracker-UK.xlsx")
F = "Arial"
BLUE = Font(name=F, color="0000FF")
BOLD = Font(name=F, bold=True)
NORM = Font(name=F)
H1 = Font(name=F, bold=True, size=16, color="1F3864")
H2 = Font(name=F, bold=True, size=10, color="FFFFFF")
HFILL = PatternFill("solid", fgColor="1F3864")
INFILL = PatternFill("solid", fgColor="FFF2CC")
OUTFILL = PatternFill("solid", fgColor="E2EFDA")
REDFILL = PatternFill("solid", fgColor="F8CBAD")
GREY = Font(name=F, italic=True, color="595959", size=9)
thin = Side(style="thin", color="BFBFBF")
BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
GBP = '£#,##0;-£#,##0;-'
GBP2 = '£#,##0.00;-£#,##0.00;-'
PCT = '0%'
DATE = 'dd/mm/yyyy'
NE, NS = 300, 200            # enquiry rows, spend rows
E0, E1 = 5, 5 + NE - 1
S0, S1 = 5, 5 + NS - 1
NSRC = 12
SR0, SR1 = 6, 6 + NSRC - 1   # source list rows on Settings

wb = Workbook()

# ---------------- Start Here ----------------
s = wb.active
s.title = "Start Here"
s.column_dimensions["A"].width = 110
lines = [
    ("Enquiry & Marketing Tracker (UK trades)", H1),
    ("Find out which adverts, websites and lead sites actually bring you paying work - and which just cost money.", NORM),
    ("", NORM),
    ("HOW TO USE (10 minutes to set up, then 30 seconds per enquiry)", BOLD),
    ("1. 'Settings' tab: edit the list of places your work comes from (up to 12), and type your usual profit margin.", NORM),
    ("2. 'Enquiries' tab: every time someone gets in touch, add a row - date, name, where they found you, job type.", NORM),
    ("   When you send a quote, type the quote amount and pick Waiting. When they answer, change it to Won or Lost.", NORM),
    ("3. 'Spend' tab: every time you pay for an advert, lead, listing, leaflets or signage, add a row with the date, where, and the cost.", NORM),
    ("   A refund or credit (e.g. a bad lead refunded): type it as a minus amount.", NORM),
    ("4. 'Dashboard' tab: for each source - enquiries, quotes, jobs won, win rate, work won, what it cost, cost per job,", NORM),
    ("   and an estimate of profit after the marketing cost. Pick dates at the top to look at one month or a whole year.", NORM),
    ("", NORM),
    ("COLOUR KEY", BOLD),
    ("Blue text on yellow = type here.   Black text = worked out for you (do not type over).   Green = key results.   Red = losing money.", NORM),
    ("", NORM),
    ("THE EXAMPLE ENQUIRIES, CUSTOMERS AND COSTS ARE MADE UP. Delete them and type your own.", BOLD),
    ("", NORM),
    ("GOOD TO KNOW", BOLD),
    ("• Always ask 'Where did you find us?' and write down what they say. Unknown sources make the numbers less useful.", NORM),
    ("• 'Work won' is the value of the jobs, not your profit. The estimated profit uses ONE margin for every job - it's a rough guide.", NORM),
    ("  For real profit per job, use a job costing sheet (for example our Job Costing & Profit Tracker).", NORM),
    ("• A few months of records are needed before the numbers mean much. One big job can make a source look great for a month.", NORM),
    ("• Customer names are personal data. Keep the file private and don't keep details longer than you need them.", NORM),
    ("", NORM),
    ("Made with the help of AI. The formulas were checked against worked examples.", GREY),
]
for i, (t, f) in enumerate(lines, 1):
    c = s.cell(row=i, column=1, value=t); c.font = f
    c.alignment = Alignment(wrap_text=True, vertical="top")

# ---------------- Settings ----------------
st = wb.create_sheet("Settings")
st.column_dimensions["A"].width = 34
st.column_dimensions["B"].width = 14
st.column_dimensions["C"].width = 60
st["A1"] = "Settings"; st["A1"].font = H1
st["A2"] = "Where your work comes from, and your usual margin."; st["A2"].font = GREY
c = st.cell(row=5, column=1, value="Where enquiries come from"); c.font = H2; c.fill = HFILL; c.border = BOX
c = st.cell(row=5, column=3, value="Notes"); c.font = H2; c.fill = HFILL; c.border = BOX
sources = [
    ("Word of mouth / repeat customer", "Recommendations, past customers"),
    ("Search engine / own website", ""),
    ("Online map listing / reviews", "Your free business profile on the map - rename if you like"),
    ("Trade directory site", "Paid yearly or monthly listing - rename to the one you use"),
    ("Lead-buying site", "Pay per lead - rename to the one you use"),
    ("Social media", "Posts, local groups or paid adverts - rename to the one you use"),
    ("Van signage", ""),
    ("Leaflets", ""),
    ("Local magazine / paper", ""),
    ("Other", ""),
    (None, ""), (None, ""),
]
for k, (name, note) in enumerate(sources):
    r = SR0 + k
    c = st.cell(row=r, column=1, value=name); c.font = BLUE; c.fill = INFILL; c.border = BOX
    st.cell(row=r, column=3, value=note).font = GREY
st.cell(row=SR1 + 1, column=1, value="Rename any source, or fill the two spare rows. Keep names the same once you start using them.").font = GREY
st.cell(row=SR1 + 2, column=1, value="Don't type the same name twice, and don't use * ? or ~ in a name (the Dashboard flags both).").font = GREY
st["A21"] = "Your usual profit margin on jobs"; st["A21"].font = BOLD
st["B21"] = 0.3; st["B21"].number_format = PCT; st["B21"].font = BLUE; st["B21"].fill = INFILL; st["B21"].border = BOX
st["C21"] = "Profit before marketing ÷ job price. A rough figure is fine. Used only for the 'estimated profit' column"
st["C21"].font = GREY; st["C21"].alignment = Alignment(wrap_text=True)
dvm = DataValidation(type="decimal", operator="between", formula1="0", formula2="1", allow_blank=False)
dvm.error = "Type a percentage between 0% and 100%"; st.add_data_validation(dvm); dvm.add("B21")
SRC = f"Settings!$A${SR0}:$A${SR1}"

# ---------------- Enquiries ----------------
en = wb.create_sheet("Enquiries")
en["A1"] = "Enquiries"; en["A1"].font = H1
en["A2"] = "One row per enquiry. Quote £ = what you quoted (blank if you didn't quote). Job value = final price if it changed (blank = same as quote)."
en["A2"].font = GREY
ecols = [("A", "Date", 12, True), ("B", "Customer", 24, True), ("C", "Where they found you", 30, True),
         ("D", "Job type", 20, True), ("E", "Quote £", 11, True), ("F", "Outcome", 11, True),
         ("G", "Final job value £ (if different)", 13, True), ("H", "Notes", 28, True),
         ("I", "Work won £", 11, False), ("J", "Check", 22, False), ("K", "Waiting £ (helper)", 10, False), ("L", "Waiting? (helper)", 9, False)]
for col, h, wdt, is_in in ecols:
    en.column_dimensions[col].width = wdt
    c = en[f"{col}4"]; c.value = h; c.font = H2; c.fill = HFILL; c.border = BOX
    c.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")
en.row_dimensions[4].height = 40
en.freeze_panes = "B5"
for r in range(E0, E1 + 1):
    for col, h, wdt, is_in in ecols:
        c = en[f"{col}{r}"]; c.border = BOX
        if is_in:
            c.font = BLUE; c.fill = INFILL
        if col == "A": c.number_format = DATE
        if col in "EGIK": c.number_format = GBP
    en[f"I{r}"] = f'=IF(AND(F{r}="Won",N(E{r})>0),IF(N(G{r})>0,G{r},E{r}),0)'
    en[f"J{r}"] = (f'=IF(AND(A{r}="",C{r}="",E{r}="",F{r}=""),"",IF(A{r}="","ADD DATE",IF(NOT(ISNUMBER(A{r})),"DATE IS TEXT - RETYPE",'
                   f'IF(C{r}="","ADD SOURCE",IF(SUMPRODUCT(--({SRC}=C{r}))=0,"SOURCE NOT IN LIST",'
                   f'IF(OR(ISTEXT(E{r}),ISTEXT(G{r})),"AMOUNT IS TEXT - RETYPE",'
                   f'IF(AND(OR(F{r}="Won",F{r}="Lost",F{r}="Waiting"),N(E{r})<=0),"ADD QUOTE £","OK")))))))')
    en[f"K{r}"] = f'=IF(AND(N(E{r})>0,OR(F{r}="Waiting",F{r}="")),E{r},0)'
    en[f"L{r}"] = f'=IF(K{r}>0,1,0)'
    for cc in "IJKL": en[f"{cc}{r}"].font = NORM
    en[f"L{r}"].number_format = '0'
ex_en = [
    (date(2026, 10, 2), "Mr Hughes (example)", "Word of mouth / repeat customer", "Re-roof", 8400, "Won", None),
    (date(2026, 10, 5), "Mrs Okafor (example)", "Lead-buying site", "Ridge repair", 450, "Lost", None),
    (date(2026, 10, 8), "J. Price (example)", "Lead-buying site", "Leak repair", None, "No quote", None),
    (date(2026, 10, 12), "Mr Shah (example)", "Online map listing / reviews", "Gutter replacement", 980, "Won", 1050),
    (date(2026, 10, 15), "Ms Byrne (example)", "Trade directory site", "Flat roof", 3200, "Won", None),
    (date(2026, 10, 21), "Mr Wood (example)", "Leaflets", "Chimney repoint", 1400, "Lost", None),
    (date(2026, 10, 27), "S. Clarke (example)", "Lead-buying site", "Slipped tiles", 220, "Won", None),
    (date(2026, 11, 3), "Mrs Lewis (example)", "Online map listing / reviews", "Re-roof", 9100, "Lost", None),
    (date(2026, 11, 6), "Mr Ali (example)", "Lead-buying site", "Fascias & soffits", 2600, "Lost", None),
    (date(2026, 11, 10), "Mrs Evans (example)", "Word of mouth / repeat customer", "Leak repair", 380, "Won", None),
    (date(2026, 11, 14), "D. Murphy (example)", "Social media", "Moss clean", 300, "Lost", None),
    (date(2026, 11, 19), "Mr Patel (example)", "Lead-buying site", "Velux flashing", 650, "Won", None),
    (date(2026, 11, 24), "Mrs Kerr (example)", "Trade directory site", "Leak repair", 290, "Lost", None),
    (date(2026, 11, 28), "Mr Green (example)", "Van signage", "Re-roof", 7800, "Waiting", None),
    (date(2026, 12, 2), "Ms Doyle (example)", "Online map listing / reviews", "Lead flashing", 720, "Won", None),
    (date(2026, 12, 7), "R. Singh (example)", "Lead-buying site", "Ridge repair", 480, "Waiting", None),
    (date(2026, 12, 11), "Mr Owen (example)", "Social media", "Gutter clean", 160, "Won", None),
    (date(2026, 12, 15), "Mrs Bell (example)", "Word of mouth / repeat customer", "Flat roof", 4100, "Waiting", None),
]
for k, (d, cust, srcname, job, q, out, fv) in enumerate(ex_en):
    r = E0 + k
    en[f"A{r}"] = d; en[f"B{r}"] = cust; en[f"C{r}"] = srcname; en[f"D{r}"] = job
    en[f"E{r}"] = q; en[f"F{r}"] = out; en[f"G{r}"] = fv
dv1 = DataValidation(type="list", formula1=f"={SRC}", allow_blank=True); dv1.error = "Pick a source from the list (edit the list on Settings)"
dv2 = DataValidation(type="list", formula1='"Won,Lost,Waiting,No quote"', allow_blank=True); dv2.error = "Pick Won, Lost, Waiting or No quote"
dvd = DataValidation(type="date", operator="between", formula1="DATE(2000,1,1)", formula2="DATE(2100,12,31)", allow_blank=True); dvd.error = "Type a date, e.g. 14/03/2027"
dvn = DataValidation(type="decimal", operator="greaterThanOrEqual", formula1="0", allow_blank=True); dvn.error = "Type an amount of 0 or more"
for dv in (dv1, dv2, dvd, dvn): en.add_data_validation(dv)
dv1.add(f"C{E0}:C{E1}"); dv2.add(f"F{E0}:F{E1}"); dvd.add(f"A{E0}:A{E1}"); dvn.add(f"E{E0}:E{E1}"); dvn.add(f"G{E0}:G{E1}")
en.conditional_formatting.add(f"J{E0}:J{E1}", CellIsRule(operator="notEqual", formula=['"OK"'], fill=REDFILL))

# ---------------- Spend ----------------
sp = wb.create_sheet("Spend")
sp["A1"] = "Marketing spend"; sp["A1"].font = H1
sp["A2"] = "Every payment for adverts, leads, listings, leaflets, signage, website. Use the date you paid. Amounts as you paid them (if VAT-registered, before VAT)."
sp["A2"].font = GREY
scols = [("A", "Date paid", 12), ("B", "Where (source)", 30), ("C", "Amount £", 12), ("D", "What for", 40), ("E", "Check", 20)]
for col, h, wdt in scols:
    sp.column_dimensions[col].width = wdt
    c = sp[f"{col}4"]; c.value = h; c.font = H2; c.fill = HFILL; c.border = BOX
    c.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")
sp.freeze_panes = "A5"
for r in range(S0, S1 + 1):
    for col, h, wdt in scols:
        c = sp[f"{col}{r}"]; c.border = BOX
        if col != "E":
            c.font = BLUE; c.fill = INFILL
    sp[f"A{r}"].number_format = DATE; sp[f"C{r}"].number_format = GBP2
    sp[f"E{r}"] = (f'=IF(AND(A{r}="",B{r}="",C{r}=""),"",IF(A{r}="","ADD DATE",IF(NOT(ISNUMBER(A{r})),"DATE IS TEXT - RETYPE",'
                   f'IF(SUMPRODUCT(--({SRC}=B{r}))=0,"SOURCE NOT IN LIST",IF(ISTEXT(C{r}),"AMOUNT IS TEXT - RETYPE",'
                   f'IF(N(C{r})=0,"ADD AMOUNT","OK"))))))')
    sp[f"E{r}"].font = NORM
ex_sp = [
    (date(2026, 10, 1), "Trade directory site", 85, "Monthly listing"),
    (date(2026, 10, 1), "Lead-buying site", 120, "Leads bought in October"),
    (date(2026, 10, 18), "Leaflets", 140, "2,000 leaflets printed + delivered"),
    (date(2026, 11, 1), "Trade directory site", 85, "Monthly listing"),
    (date(2026, 11, 1), "Lead-buying site", 95, "Leads bought in November"),
    (date(2026, 11, 9), "Social media", 40, "Boosted post"),
    (date(2026, 12, 1), "Trade directory site", 85, "Monthly listing"),
    (date(2026, 12, 1), "Lead-buying site", 70, "Leads bought in December"),
]
for k, (d, srcname, amt, what) in enumerate(ex_sp):
    r = S0 + k
    sp[f"A{r}"] = d; sp[f"B{r}"] = srcname; sp[f"C{r}"] = amt; sp[f"D{r}"] = what
dv3 = DataValidation(type="list", formula1=f"={SRC}", allow_blank=True); dv3.error = "Pick a source from the list (edit the list on Settings)"
dvd2 = DataValidation(type="date", operator="between", formula1="DATE(2000,1,1)", formula2="DATE(2100,12,31)", allow_blank=True); dvd2.error = "Type a date"
dvn2 = DataValidation(type="decimal", operator="between", formula1="-100000", formula2="1000000", allow_blank=True); dvn2.error = "Type an amount (minus for a refund)"
for dv in (dv3, dvd2, dvn2): sp.add_data_validation(dv)
dv3.add(f"B{S0}:B{S1}"); dvd2.add(f"A{S0}:A{S1}"); dvn2.add(f"C{S0}:C{S1}")
sp.conditional_formatting.add(f"E{S0}:E{S1}", CellIsRule(operator="notEqual", formula=['"OK"'], fill=REDFILL))

# ---------------- Dashboard ----------------
db = wb.create_sheet("Dashboard", 1)
db["A1"] = "Where your work comes from"; db["A1"].font = H1
db["A3"] = "From (blank = from the start)"; db["A3"].font = BOLD
db["A4"] = "To (blank = up to now)"; db["A4"].font = BOLD
for a in ("B3", "B4"):
    db[a].font = BLUE; db[a].fill = INFILL; db[a].border = BOX; db[a].number_format = DATE
db["C3"] = '=IF(B3="",DATE(1900,1,1),INT(B3))'; db["C4"] = '=IF(B4="",DATE(2999,12,31),INT(B4))'
for a in ("C3", "C4"):
    db[a].font = Font(name=F, color="FFFFFF", size=8); db[a].number_format = DATE   # helpers (white text)
db["D3"] = "Type dates to look at one month, a quarter or a year."; db["D3"].font = GREY
db["D4"] = '=IF(AND(ISNUMBER(B3),ISNUMBER(B4)),IF(B4<B3,"To is before From - fix the dates",""),"")'
db["D4"].font = Font(name=F, bold=True, color="C00000")
dvdb = DataValidation(type="date", operator="between", formula1="DATE(2000,1,1)", formula2="DATE(2100,12,31)", allow_blank=True)
dvdb.error = "Type a date"; db.add_data_validation(dvdb); dvdb.add("B3:B4")
hd = ["Source", "Enquiries", "Quotes sent", "Jobs won", "Quotes lost", "Win rate (of answered quotes)", "Work won £",
      "Marketing spend £", "Cost per enquiry £", "Cost per job won £", "Work won per £1 spent", "Estimated profit after marketing £"]
widths = [40, 10, 9, 8, 8, 11, 12, 12, 11, 13, 11, 14]
for j, (h, wdt) in enumerate(zip(hd, widths), 1):
    col = chr(64 + j)
    db.column_dimensions[col].width = wdt
    c = db.cell(row=6, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
    c.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")
db.row_dimensions[6].height = 44
ER = lambda col: f"Enquiries!${col}${E0}:${col}${E1}"
SPR = lambda col: f"Spend!${col}${S0}:${col}${S1}"
DT_E = f'{ER("A")},">="&$C$3,{ER("A")},"<"&($C$4+1)'
DT_S = f'{SPR("A")},">="&$C$3,{SPR("A")},"<"&($C$4+1)'
FMT = {"B": '0', "C": '0', "D": '0', "E": '0', "F": PCT, "G": GBP, "H": GBP, "I": GBP, "J": GBP, "K": '£0.00', "L": GBP}
D0 = 7
for k in range(NSRC):
    r = D0 + k
    srow = SR0 + k
    nm = f"Settings!A{srow}"
    dup = f"SUMPRODUCT(--(Settings!$A${SR0}:$A${srow-1}={nm}))>0" if k > 0 else "FALSE"
    bad = f'OR(ISNUMBER(FIND("*",{nm})),ISNUMBER(FIND("?",{nm})),ISNUMBER(FIND("~",{nm})))'
    V = f'AND($A{r}<>"",$A{r}={nm})'
    f = {
        "A": f'=IF({nm}="","",IF({dup},"DUPLICATE - "&{nm},IF({bad},"REMOVE * ? ~ - "&{nm},{nm})))',
        "B": f'=IF(NOT({V}),"",COUNTIFS({ER("C")},$A{r},{DT_E}))',
        "C": f'=IF(NOT({V}),"",COUNTIFS({ER("C")},$A{r},{ER("E")},">0",{DT_E}))',
        "D": f'=IF(NOT({V}),"",COUNTIFS({ER("C")},$A{r},{ER("F")},"Won",{ER("E")},">0",{DT_E}))',
        "E": f'=IF(NOT({V}),"",COUNTIFS({ER("C")},$A{r},{ER("F")},"Lost",{ER("E")},">0",{DT_E}))',
        "F": f'=IF(NOT({V}),"",IF(D{r}+E{r}>0,D{r}/(D{r}+E{r}),"-"))',
        "G": f'=IF(NOT({V}),"",SUMIFS({ER("I")},{ER("C")},$A{r},{DT_E}))',
        "H": f'=IF(NOT({V}),"",SUMIFS({SPR("C")},{SPR("B")},$A{r},{DT_S}))',
        "I": f'=IF(NOT({V}),"",IF(B{r}>0,H{r}/B{r},"-"))',
        "J": f'=IF(NOT({V}),"",IF(D{r}>0,H{r}/D{r},IF(H{r}>0,"no jobs yet","-")))',
        "K": f'=IF(NOT({V}),"",IF(H{r}>0,G{r}/H{r},"-"))',
        "L": f'=IF(NOT({V}),"",G{r}*Settings!$B$21-H{r})',
    }
    for j, col in enumerate("ABCDEFGHIJKL", 1):
        c = db.cell(row=r, column=j, value=f[col]); c.border = BOX; c.font = NORM
        c.number_format = FMT.get(col, "General")
    db.cell(row=r, column=12).fill = OUTFILL
TR = D0 + NSRC
db.cell(row=TR, column=1, value="All sources in the list").font = BOLD
tot = {
    "B": f'=SUM(B{D0}:B{TR-1})', "C": f'=SUM(C{D0}:C{TR-1})', "D": f'=SUM(D{D0}:D{TR-1})', "E": f'=SUM(E{D0}:E{TR-1})',
    "F": f'=IF(D{TR}+E{TR}>0,D{TR}/(D{TR}+E{TR}),"-")', "G": f'=SUM(G{D0}:G{TR-1})', "H": f'=SUM(H{D0}:H{TR-1})',
    "I": f'=IF(B{TR}>0,H{TR}/B{TR},"-")', "J": f'=IF(D{TR}>0,H{TR}/D{TR},"-")', "K": f'=IF(H{TR}>0,G{TR}/H{TR},"-")',
    "L": f'=G{TR}*Settings!$B$21-H{TR}',
}
for j, col in enumerate("BCDEFGHIJKL", 2):
    c = db.cell(row=TR, column=j, value=tot[col]); c.font = BOLD; c.border = BOX; c.fill = OUTFILL
    c.number_format = FMT[col]
db.cell(row=TR, column=1).border = BOX
for rr in range(D0, TR + 1):
    for cc in range(2, 13):
        db.cell(row=rr, column=cc).alignment = Alignment(horizontal="right")
db.conditional_formatting.add(f"L{D0}:L{TR}", CellIsRule(operator="lessThan", formula=["0"], fill=REDFILL))
db.conditional_formatting.add(f"A{D0}:A{TR-1}", FormulaRule(formula=[f'OR(LEFT(A{D0},9)="DUPLICATE",LEFT(A{D0},6)="REMOVE")'], fill=REDFILL))
R2 = TR + 2
db.cell(row=R2, column=1, value="Quotes waiting for an answer").font = BOLD
c = db.cell(row=R2, column=2, value=f'=SUMIFS({ER("L")},{DT_E})'); c.number_format = '0'; c.border = BOX
c = db.cell(row=R2, column=3, value=f'=SUMIFS({ER("K")},{DT_E})'); c.number_format = GBP; c.border = BOX
db.cell(row=R2, column=4, value="Outcome 'Waiting' or blank - follow these up").font = GREY
db.cell(row=R2 + 1, column=1, value="Enquiries with no source").font = BOLD
c = db.cell(row=R2 + 1, column=2, value=f'=COUNTIFS({ER("J")},"ADD SOURCE")'); c.number_format = '0'; c.border = BOX
db.cell(row=R2 + 1, column=4, value="Not counted above - always ask 'Where did you find us?'").font = GREY
db.cell(row=R2 + 2, column=1, value="Rows needing a fix (Enquiries + Spend)").font = BOLD
c = db.cell(row=R2 + 2, column=2, value=(f'=SUMPRODUCT(({ER("J")}<>"OK")*(LEN({ER("J")})>0))+SUMPRODUCT(({SPR("E")}<>"OK")*(LEN({SPR("E")})>0))'))
c.number_format = '0'; c.border = BOX
db.cell(row=R2 + 2, column=4, value="Left out of the figures above until fixed - see the red 'Check' column on those tabs").font = GREY
db.conditional_formatting.add(f"B{R2+2}", CellIsRule(operator="greaterThan", formula=["0"], fill=REDFILL))
db.cell(row=R2 + 4, column=1, value=("Win rate = jobs won ÷ (won + lost); quotes still waiting aren't counted. Estimated profit = work won × your margin "
                                     "(Settings) − marketing spend: a rough guide with one margin for every job. Money spent in one month can bring "
                                     "jobs later (leaflets, signage, yearly listings), so look at a few months together.")).font = GREY
db.merge_cells(start_row=R2 + 4, start_column=1, end_row=R2 + 6, end_column=12)
db.cell(row=R2 + 4, column=1).alignment = Alignment(wrap_text=True, vertical="top")

for ws in wb.worksheets:
    for row in ws.iter_rows():
        for c in row:
            if c.font is None or c.font.name != F:
                nf = copy(c.font); nf.name = F; c.font = nf
    ws.sheet_view.showGridLines = False
    ws.page_setup.paperSize = ws.PAPERSIZE_A4
    ws.page_setup.orientation = "landscape"
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
en.print_title_rows = "4:4"; sp.print_title_rows = "4:4"
wb.save(OUT)
print("saved", OUT)
