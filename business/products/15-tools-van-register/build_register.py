"""Build product 15: Tools, Ladder & Van Register (UK trades).
Run: python build_register.py -> Tools-Ladder-and-Van-Register.xlsx, then recalc with the xlsx skill's recalc.py."""
import datetime as dt
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule

OUT = "Tools-Ladder-and-Van-Register.xlsx"
F = "Arial"
BLUE = Font(name=F, color="0000FF"); BOLD = Font(name=F, bold=True); NORM = Font(name=F)
H1 = Font(name=F, bold=True, size=16, color="1F3864"); H2 = Font(name=F, bold=True, color="FFFFFF")
GREY = Font(name=F, italic=True, color="595959", size=9)
HFILL = PatternFill("solid", fgColor="1F3864"); INFILL = PatternFill("solid", fgColor="FFF2CC")
OUTFILL = PatternFill("solid", fgColor="E2EFDA")
RED = PatternFill("solid", fgColor="F8CBAD"); AMBER = PatternFill("solid", fgColor="FFE699")
thin = Side(style="thin", color="BFBFBF"); BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
GBP = '£#,##0;(£#,##0);-'; DATE = 'dd/mm/yyyy'
D = dt.date

wb = Workbook()


def header(ws, row, names, widths):
    for j, (h, w) in enumerate(zip(names, widths), 1):
        c = ws.cell(row=row, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
        c.alignment = Alignment(wrap_text=True, vertical="center")
        ws.column_dimensions[c.column_letter].width = w
    ws.row_dimensions[row].height = 30


def inputs(ws, r1, r2, cols, fmts=None):
    fmts = fmts or {}
    for r in range(r1, r2 + 1):
        for col in cols:
            c = ws[f"{col}{r}"]; c.font = BLUE; c.fill = INFILL; c.border = BOX
            if col in fmts: c.number_format = fmts[col]


# ---------- Start Here ----------
s = wb.active; s.title = "Start Here"; s.column_dimensions["A"].width = 105
lines = [
    ("Tools, Ladder & Van Register", H1),
    ("One place for your tool list (serial numbers and values for insurance and theft), ladder checks, and every renewal date.", NORM),
    ("", NORM),
    ("HOW TO USE", BOLD),
    ("1. 'Tools' tab: list your tools and kit with serial numbers and what you paid. Take a photo of each item and its serial plate.", NORM),
    ("   Type your tools-in-van insurance limit on the Dashboard to see if the kit left in the van is over it.", NORM),
    ("2. 'Ladder Checks' tab: give each ladder/stepladder/tower an ID (e.g. L1) and log every detailed check (and any pre-use check that finds a problem). Put the IDs in the list at the top.", NORM),
    ("3. 'Dates' tab: MOT, service, van tax, insurance renewals, cards and tickets, tax deadlines. It counts down the days.", NORM),
    ("4. 'Dashboard': total kit value, missing serials/photos, ladders due a check, and anything overdue or due soon.", NORM),
    ("", NORM),
    ("COLOUR KEY", BOLD),
    ("Blue text on yellow = type here.   Black = worked out for you.   Red = overdue.   Amber = due soon.", NORM),
    ("The example rows are made up. Delete them (clear the yellow cells) and add your own.", BOLD),
    ("", NORM),
    ("GOOD TO KNOW", BOLD),
    ("• If kit is stolen, the police and your insurer will ask for make, model, serial number and proof of value. Keep receipts.", NORM),
    ("• Ladders: check them before use every day and carry out regular detailed checks as the manufacturer says. This tab is", NORM),
    ("  only a record of the checks you do. See the HSE leaflet INDG455 'Safe use of ladders and stepladders'.", NORM),
    ("• This sheet holds no customer data. If you add names or numbers of other people, keep the file secure.", NORM),
    ("• Made for Excel 2019 / Microsoft 365 (older Excel versions aren't supported).", NORM),
    ("", NORM),
    ("Made with the help of AI. The formulas were checked against worked examples.", GREY),
]
for i, (t, f) in enumerate(lines, 1):
    s.cell(row=i, column=1, value=t).font = f

# ---------- Lists ----------
L = wb.create_sheet("Lists")
L["A1"] = "Where kept"; L["B1"] = "Yes/No"; L["C1"] = "Check result"
for i, v in enumerate(["Van", "Yard / lock-up", "Home", "On site", "Lent out", "Sold / scrapped"], 2): L.cell(row=i, column=1, value=v)
for i, v in enumerate(["Yes", "No"], 2): L.cell(row=i, column=2, value=v)
for i, v in enumerate(["Pass", "Fail - taken out of use", "Repaired - pass"], 2): L.cell(row=i, column=3, value=v)
for c in "ABC": L[f"{c}1"].font = BOLD; L.column_dimensions[c].width = 24

# ---------- Tools ----------
T = wb.create_sheet("Tools")
T["A1"] = "Tools & equipment"; T["A1"].font = H1
T["A2"] = "One row per item. 'Value' is what you paid unless you type a current value. Up to 300 items."; T["A2"].font = GREY
cols = ["Item", "Make", "Model", "Serial number", "Date bought", "Price paid £", "Current value £ (optional)",
        "Value used £", "Where kept", "Photo taken?", "Receipt kept?", "Notes"]
header(T, 4, cols, [26, 14, 16, 18, 13, 12, 14, 12, 15, 10, 10, 30])
TR1, TR2 = 5, 304
inputs(T, TR1, TR2, "ABCDEFGIJKL", {"E": DATE, "F": GBP, "G": GBP})
ex = [
    ("SDS drill", "Example make", "X-100", "SN12345678", D(2025, 3, 14), 189, None, "Van", "Yes", "Yes", ""),
    ("Cordless circular saw", "Example make", "CS-55", "CS998877", D(2024, 11, 2), 229, 150, "Van", "Yes", "No", "Receipt lost - bank statement"),
    ("Slate cutter", "Example make", "", "", D(2023, 6, 20), 95, None, "Van", "No", "No", "No serial on it - marked with postcode"),
    ("Roofing nail gun", "Example make", "RN-2", "RN556677", D(2026, 2, 8), 420, None, "Yard / lock-up", "Yes", "Yes", ""),
    ("Laser level", "Example make", "LL-3", "LL112233", D(2025, 8, 30), 160, None, "Home", "Yes", "Yes", ""),
]
for k, row in enumerate(ex):
    r = TR1 + k
    for col, v in zip("ABCDEFGIJKL", row):
        if v is not None and v != "": T[f"{col}{r}"] = v
for r in range(TR1, TR2 + 1):
    c = T[f"H{r}"]; c.value = f'=IF(A{r}="","",IF(G{r}<>"",G{r},F{r}))'; c.number_format = GBP; c.border = BOX
dv = DataValidation(type="list", formula1="=Lists!$A$2:$A$7", allow_blank=True); T.add_data_validation(dv); dv.add(f"I{TR1}:I{TR2}")
dv = DataValidation(type="list", formula1="=Lists!$B$2:$B$3", allow_blank=True); T.add_data_validation(dv); dv.add(f"J{TR1}:K{TR2}")
T.freeze_panes = "B5"
T.conditional_formatting.add(f"D{TR1}:D{TR2}", FormulaRule(formula=[f'AND($A{TR1}<>"",$D{TR1}="")'], fill=AMBER))
T.conditional_formatting.add(f"J{TR1}:J{TR2}", FormulaRule(formula=[f'AND($A{TR1}<>"",$J{TR1}<>"Yes")'], fill=AMBER))

# ---------- Ladder Checks ----------
C = wb.create_sheet("Ladder Checks")
C["A1"] = "Ladder & access equipment checks"; C["A1"].font = H1
C["A2"] = ("Top: your ladders and how often each needs a detailed check (follow the manufacturer's instructions). "
           "Bottom: log every detailed check, and any pre-use check that finds a problem. Only DETAILED checks reset the due date; "
           "the latest check of any type that is a Fail marks the ladder OUT OF USE."); C["A2"].font = GREY
header(C, 4, ["Ladder ID", "Description", "Detailed check every (days)", "Last detailed check", "Last detailed result",
              "Next detailed check due", "Days left", "Status", "Latest check (any type)", "Latest result (any type)"],
       [12, 30, 14, 13, 22, 14, 10, 14, 13, 22])
LR1, LR2 = 5, 16
LOG_H = 19; G1, G2 = 20, 2019
inputs(C, LR1, LR2, "ABC", {"C": '0'})
for k, (lid, desc, days) in enumerate([("L1", "Extension ladder 3-section", 90), ("L2", "Roof ladder", 90),
                                       ("L3", "Stepladder 6-tread", 90)]):
    r = LR1 + k; C[f"A{r}"] = lid; C[f"B{r}"] = desc; C[f"C{r}"] = days
for r in range(LR1, LR2 + 1):
    C[f"D{r}"] = (f'=IF(A{r}="","",IF(COUNTIFS($A${G1}:$A${G2},A{r},$C${G1}:$C${G2},"Detailed")=0,"none yet",'
                  f'_xlfn.MAXIFS($B${G1}:$B${G2},$A${G1}:$A${G2},A{r},$C${G1}:$C${G2},"Detailed")))')
    C[f"D{r}"].number_format = DATE
    C[f"E{r}"] = (f'=IF(OR(A{r}="",D{r}="none yet"),"",INDEX($E${G1}:$E${G2},'
                  f'MATCH(1,INDEX(($A${G1}:$A${G2}=A{r})*($B${G1}:$B${G2}=D{r})*($C${G1}:$C${G2}="Detailed"),0),0)))')
    C[f"I{r}"] = f'=IF(A{r}="","",IF(COUNTIF($A${G1}:$A${G2},A{r})=0,"none yet",_xlfn.MAXIFS($B${G1}:$B${G2},$A${G1}:$A${G2},A{r})))'
    C[f"I{r}"].number_format = DATE
    C[f"J{r}"] = (f'=IF(OR(A{r}="",I{r}="none yet"),"",INDEX($E${G1}:$E${G2},'
                  f'MATCH(1,INDEX(($A${G1}:$A${G2}=A{r})*($B${G1}:$B${G2}=I{r}),0),0)))')
    C[f"F{r}"] = f'=IF(A{r}="","",IF(D{r}="none yet",TODAY(),D{r}+C{r}))'; C[f"F{r}"].number_format = DATE
    C[f"G{r}"] = f'=IF(A{r}="","",F{r}-TODAY())'; C[f"G{r}"].number_format = '0'
    C[f"H{r}"] = (f'=IF(A{r}="","",IF(LEFT(J{r},4)="Fail","OUT OF USE",IF(G{r}<0,"OVERDUE",'
                  f'IF(G{r}<=14,"DUE SOON","OK"))))')
    for col in "DEFGHIJ": C[f"{col}{r}"].border = BOX
C.conditional_formatting.add(f"H{LR1}:H{LR2}", FormulaRule(formula=[f'OR($H{LR1}="OVERDUE",$H{LR1}="OUT OF USE")'], fill=RED))
C.conditional_formatting.add(f"H{LR1}:H{LR2}", FormulaRule(formula=[f'$H{LR1}="DUE SOON"'], fill=AMBER))
C[f"A{LOG_H-1}"] = "Check log"; C[f"A{LOG_H-1}"].font = BOLD
for j, h in enumerate(["Ladder ID", "Date checked", "Type of check", "Checked by", "Result", "Defects found / action taken"], 1):
    c = C.cell(row=LOG_H, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
C.column_dimensions["F"].width = 34
inputs(C, G1, G2, "ABCDEF", {"B": DATE})
logex = [("L1", D(2026, 10, 1), "Detailed", "Example name", "Pass", "Feet and rungs OK"),
         ("L2", D(2026, 9, 1), "Detailed", "Example name", "Pass", ""),
         ("L3", D(2026, 11, 20), "Detailed", "Example name", "Fail - taken out of use", "Cracked stile - labelled DO NOT USE"),
         ("L1", D(2026, 12, 15), "Detailed", "Example name", "Pass", "")]
for k, row in enumerate(logex):
    for col, v in zip("ABCDEF", row): C[f"{col}{G1+k}"] = v
dv = DataValidation(type="list", formula1="=Lists!$C$2:$C$4", allow_blank=True); C.add_data_validation(dv); dv.add(f"E{G1}:E{G2}")
dv = DataValidation(type="list", formula1='"Pre-use,Detailed"', allow_blank=True); C.add_data_validation(dv); dv.add(f"C{G1}:C{G2}")
# the result column (E) above needs to be wide enough for 'Fail - taken out of use'
C.column_dimensions["E"].width = 24

# ---------- Dates ----------
Dt = wb.create_sheet("Dates")
Dt["A1"] = "Dates & renewals"; Dt["A1"].font = H1
Dt["A2"] = "Type the due date and how many days' warning you want. Up to 80 items."; Dt["A2"].font = GREY
header(Dt, 4, ["What", "Due date", "Warn me (days before)", "Days left", "Status", "Notes"], [36, 13, 13, 10, 12, 40])
DR1, DR2 = 5, 84
inputs(Dt, DR1, DR2, "ABCF", {"B": DATE, "C": '0'})
dex = [("Van MOT", D(2027, 4, 12), 30, ""), ("Van service", D(2027, 2, 1), 21, ""),
       ("Van tax (VED)", D(2027, 3, 31), 14, ""), ("Van insurance renewal", D(2027, 5, 20), 30, "Get quotes 3-4 weeks before"),
       ("Public liability insurance renewal", D(2027, 1, 9), 30, ""), ("Tool insurance renewal", D(2027, 1, 9), 30, ""),
       ("Self Assessment return + balancing payment", D(2027, 1, 31), 30, "31 January each year"),
       ("2nd payment on account", D(2027, 7, 31), 30, "31 July, if you make payments on account"),
       ("Skills / site card expiry", D(2028, 6, 30), 60, ""), ("Website / domain renewal", D(2027, 8, 1), 30, "")]
for k, row in enumerate(dex):
    for col, v in zip("ABCF", row): Dt[f"{col}{DR1+k}"] = v
for r in range(DR1, DR2 + 1):
    Dt[f"D{r}"] = f'=IF(B{r}="","",B{r}-TODAY())'; Dt[f"D{r}"].number_format = '0'
    Dt[f"E{r}"] = f'=IF(B{r}="","",IF(D{r}<0,"OVERDUE",IF(D{r}<=IF(C{r}="",30,C{r}),"DUE SOON","OK")))'
    for col in "DE": Dt[f"{col}{r}"].border = BOX
Dt.conditional_formatting.add(f"E{DR1}:E{DR2}", FormulaRule(formula=[f'$E{DR1}="OVERDUE"'], fill=RED))
Dt.conditional_formatting.add(f"E{DR1}:E{DR2}", FormulaRule(formula=[f'$E{DR1}="DUE SOON"'], fill=AMBER))
Dt.freeze_panes = "A5"

# ---------- Dashboard ----------
B = wb.create_sheet("Dashboard", 1)
B["A1"] = "Dashboard"; B["A1"].font = H1
B.column_dimensions["A"].width = 52; B.column_dimensions["B"].width = 18; B.column_dimensions["C"].width = 50
tr = f"Tools!$A${TR1}:$A${TR2}"
rows = [
    (3, "TOOLS", None, None, ""),
    (4, "Items listed", f'=COUNTA({tr})', '0', ""),
    (5, "Total value of kit (not counting sold / scrapped)", f'=SUM(Tools!$H${TR1}:$H${TR2})-SUMIF(Tools!$I${TR1}:$I${TR2},"Sold / scrapped",Tools!$H${TR1}:$H${TR2})', GBP, "Price paid, or current value where typed"),
    (6, "Value kept in the van", f'=SUMIF(Tools!$I${TR1}:$I${TR2},"Van",Tools!$H${TR1}:$H${TR2})', GBP, ""),
    (7, "Your tools-in-van insurance limit", 1000, GBP, "Type it from your policy"),
    (8, "Van kit vs insurance limit", '=IF(B7="","",IF(B6>B7,"OVER LIMIT by £"&TEXT(B6-B7,"#,##0"),"Within limit"))', None, "Check your policy for single-item limits too"),
    (9, "Items with no serial number", f'=SUMPRODUCT((LEN({tr})>0)*(LEN(Tools!$D${TR1}:$D${TR2})=0))', '0', "Mark them (e.g. postcode) and photograph"),
    (10, "Items with no photo", f'=SUMPRODUCT((LEN({tr})>0)*(Tools!$J${TR1}:$J${TR2}<>"Yes"))', '0', ""),
    (11, "Items with no receipt", f'=SUMPRODUCT((LEN({tr})>0)*(Tools!$K${TR1}:$K${TR2}<>"Yes"))', '0', "A bank statement line can help"),
    (13, "LADDERS", None, None, ""),
    (14, "Ladders listed", f"=COUNTA('Ladder Checks'!$A${LR1}:$A${LR2})", '0', ""),
    (15, "Overdue a check or out of use", f"=COUNTIF('Ladder Checks'!$H${LR1}:$H${LR2},\"OVERDUE\")+COUNTIF('Ladder Checks'!$H${LR1}:$H${LR2},\"OUT OF USE\")", '0', "Do not use a ladder marked OUT OF USE"),
    (16, "Due a check in the next 14 days", f"=COUNTIF('Ladder Checks'!$H${LR1}:$H${LR2},\"DUE SOON\")", '0', ""),
    (18, "DATES", None, None, ""),
    (19, "Overdue", f'=COUNTIF(Dates!$E${DR1}:$E${DR2},"OVERDUE")', '0', ""),
    (20, "Due soon", f'=COUNTIF(Dates!$E${DR1}:$E${DR2},"DUE SOON")', '0', ""),
    (21, "Next thing due (not overdue)", f'=IF(COUNTIF(Dates!$D${DR1}:$D${DR2},">=0")=0,"",INDEX(Dates!$A${DR1}:$A${DR2},MATCH(_xlfn.MINIFS(Dates!$D${DR1}:$D${DR2},Dates!$D${DR1}:$D${DR2},">=0"),Dates!$D${DR1}:$D${DR2},0)))', None, ""),
    (22, "…due in (days)", f'=IF(B21="","",_xlfn.MINIFS(Dates!$D${DR1}:$D${DR2},Dates!$D${DR1}:$D${DR2},">=0"))', '0', ""),
]
for r, lab, f, fmt, note in rows:
    a = B.cell(row=r, column=1, value=lab)
    if f is None:
        a.font = H2; a.fill = HFILL; B.cell(row=r, column=2).fill = HFILL; B.cell(row=r, column=3).fill = HFILL; continue
    a.font = NORM; a.border = BOX
    b = B.cell(row=r, column=2, value=f); b.border = BOX; b.font = BOLD; b.fill = OUTFILL
    if fmt: b.number_format = fmt
    B.cell(row=r, column=3, value=note).font = GREY
B["B7"].font = BLUE; B["B7"].fill = INFILL
B["B8"].alignment = Alignment(wrap_text=True); B["B21"].alignment = Alignment(wrap_text=True)
B.column_dimensions["B"].width = 30
for ref in ("B15", "B19"):
    B.conditional_formatting.add(ref, FormulaRule(formula=[f"{ref}>0"], fill=RED))
B.conditional_formatting.add("B8", FormulaRule(formula=['LEFT(B8,4)="OVER"'], fill=RED))

from copy import copy
for ws in wb.worksheets:
    for row in ws.iter_rows():
        for c in row:
            if c.font is None or c.font.name != F:
                nf = copy(c.font); nf.name = F; c.font = nf
    ws.sheet_view.showGridLines = False
    ws.page_setup.orientation = "landscape"; ws.page_setup.paperSize = ws.PAPERSIZE_A4
    ws.sheet_properties.pageSetUpPr.fitToPage = True; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0
L.sheet_state = "visible"
wb.move_sheet("Lists", offset=10)
wb.save(OUT)
print("saved", OUT)
