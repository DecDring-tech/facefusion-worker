"""Build product 17: Trades Team Timesheet & Labour Cost Tracker.
python build_timesheet.py -> Trades-Timesheet-and-Labour-Cost-Tracker.xlsx ; then recalc with the xlsx skill's recalc.py"""
import os, datetime as dt
from copy import copy
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Trades-Timesheet-and-Labour-Cost-Tracker.xlsx")
F = "Arial"
BLUE = Font(name=F, color="0000FF"); BOLD = Font(name=F, bold=True); NORM = Font(name=F)
H1 = Font(name=F, bold=True, size=16, color="1F3864"); H2 = Font(name=F, bold=True, color="FFFFFF")
GREY = Font(name=F, italic=True, color="595959", size=9)
HFILL = PatternFill("solid", fgColor="1F3864"); INFILL = PatternFill("solid", fgColor="FFF2CC")
OUTFILL = PatternFill("solid", fgColor="E2EFDA")
thin = Side(style="thin", color="BFBFBF"); BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
GBP = '£#,##0.00;(£#,##0.00);-'; DATE = 'ddd dd/mm/yyyy'; HRS = '0.00;-0.00;-'
D = dt.date
wb = Workbook()


def header(ws, row, names, widths):
    for j, (h, w) in enumerate(zip(names, widths), 1):
        c = ws.cell(row=row, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
        c.alignment = Alignment(wrap_text=True, vertical="center")
        ws.column_dimensions[c.column_letter].width = w
    ws.row_dimensions[row].height = 30


def inp(c, fmt=None):
    c.font = BLUE; c.fill = INFILL; c.border = BOX
    if fmt: c.number_format = fmt


# ---------- Start Here ----------
s = wb.active; s.title = "Start Here"; s.column_dimensions["A"].width = 105
lines = [
    ("Trades Team Timesheet & Labour Cost Tracker", H1),
    ("Log who worked, on which job, for how long. See each person's weekly pay and the labour cost of every job.", NORM),
    ("", NORM),
    ("HOW TO USE", BOLD),
    ("1. 'Team' tab: list each person, whether they are an employee or a subcontractor, and their hourly or day rate.", NORM),
    ("2. 'Timesheet' tab: one line per person per job per day: date, name (pick from the list), job ref, hours.", NORM),
    ("3. 'Weekly Pay' tab: type any date to see everyone's hours and pay for that Monday-to-Sunday week.", NORM),
    ("4. 'Jobs' tab: type your job refs to see the hours and labour cost on each one. Copy the cost into your job costing.", NORM),
    ("", NORM),
    ("COLOUR KEY", BOLD),
    ("Blue text on yellow = type here.   Black = worked out for you.   The example rows are made up: delete them and add your own.", NORM),
    ("", NORM),
    ("IMPORTANT", BOLD),
    ("• 'Pay' here is the GROSS amount from hours × rate. It is not a payslip.", NORM),
    ("  Employees: income tax and National Insurance go through PAYE (payroll software or an accountant).", NORM),
    ("  You must also give holiday pay, and pay at least the National Minimum Wage.", NORM),
    ("• Subcontractors under CIS: deductions are worked out on the labour part of each payment. Use a CIS tracker or your", NORM),
    ("  accountant's software. This sheet gives you the labour totals to start from.", NORM),
    ("• 'On-cost %' (Team tab) lets you add employer costs such as employer NI, pension and holiday pay to job costs. Use your own figure.", NORM),
    ("• Whether someone is employed or self-employed depends on how they really work, not on what you call them. See gov.uk", NORM),
    ("  ('Check employment status for tax').", NORM),
    ("• Made for Excel 2019 / Microsoft 365 (older Excel versions aren't supported).", NORM),
    ("", NORM),
    ("Made with the help of AI. The formulas were checked against worked examples.", GREY),
]
for i, (t, f) in enumerate(lines, 1):
    s.cell(row=i, column=1, value=t).font = f

# ---------- Team ----------
T = wb.create_sheet("Team")
T["A1"] = "Team & rates"; T["A1"].font = H1
T["A2"] = "Up to 20 people. Rate is per hour or per day, as you pick."; T["A2"].font = GREY
header(T, 4, ["Name", "Employee / Subcontractor", "Paid per", "Rate £", "Notes"], [24, 18, 12, 12, 40])
TR1, TR2 = 5, 24
team = [("Example Worker A", "Employee", "Hour", 15.50, ""), ("Example Worker B", "Subcontractor", "Day", 180, "CIS registered"),
        ("Example Worker C", "Subcontractor", "Hour", 22, "")]
for r in range(TR1, TR2 + 1):
    for col in "ABCDE": inp(T[f"{col}{r}"])
    T[f"D{r}"].number_format = GBP
for k, row in enumerate(team):
    for col, v in zip("ABCDE", row):
        if v != "": T[f"{col}{TR1+k}"] = v
dv = DataValidation(type="list", formula1='"Employee,Subcontractor"', allow_blank=True); T.add_data_validation(dv); dv.add(f"B{TR1}:B{TR2}")
dv = DataValidation(type="list", formula1='"Hour,Day"', allow_blank=True); T.add_data_validation(dv); dv.add(f"C{TR1}:C{TR2}")
T["G4"] = "Settings"; T["G4"].font = BOLD
T["G5"] = "Hours in a full day (for day-rate people)"; T["H5"] = 8; inp(T["H5"], '0.0')
_dv = DataValidation(type="decimal", operator="greaterThan", formula1="0", allow_blank=False, showErrorMessage=True,
                     error="Type the hours in a full day, e.g. 8"); T.add_data_validation(_dv); _dv.add("H5")
T["G6"] = "Employer on-cost % added to EMPLOYEE job costs"; T["H6"] = 0; inp(T["H6"], '0.0%')
T["G7"] = "e.g. employer NI, pension, holiday pay. 0% = leave out."; T["G7"].font = GREY
T.column_dimensions["G"].width = 46; T.column_dimensions["H"].width = 10

# ---------- Timesheet ----------
S = wb.create_sheet("Timesheet")
S["A1"] = "Timesheet"; S["A1"].font = H1
S["A2"] = "One line per person, per job, per day. Up to 1,500 lines. Hours can be decimals (7.5 = 7½ hours)."; S["A2"].font = GREY
header(S, 4, ["Date", "Name", "Job ref", "Hours", "Notes", "Week commencing (Mon)", "Paid per", "Rate £", "Pay £",
              "Job cost £ (incl. on-cost)"], [16, 22, 12, 9, 26, 15, 10, 10, 12, 14])
SR1, SR2 = 5, 1504
ex = [(D(2026, 12, 7), "Example Worker A", "J101", 8, ""), (D(2026, 12, 7), "Example Worker B", "J101", 8, ""),
      (D(2026, 12, 8), "Example Worker A", "J101", 4, "Morning"), (D(2026, 12, 8), "Example Worker A", "J102", 3.5, "Afternoon"),
      (D(2026, 12, 8), "Example Worker B", "J102", 4, "Half day"), (D(2026, 12, 9), "Example Worker C", "J102", 6, ""),
      (D(2026, 12, 14), "Example Worker A", "J103", 8, "Next week")]
team_rng = f"Team!$A${TR1}:$A${TR2}"
for r in range(SR1, SR2 + 1):
    inp(S[f"A{r}"], DATE); inp(S[f"B{r}"]); inp(S[f"C{r}"]); inp(S[f"D{r}"], HRS); inp(S[f"E{r}"])
    S[f"F{r}"] = f'=IF(A{r}="","",A{r}-WEEKDAY(A{r},3))'; S[f"F{r}"].number_format = 'dd/mm/yyyy'
    S[f"G{r}"] = f'=IF(B{r}="","",IFERROR(INDEX(Team!$C${TR1}:$C${TR2},MATCH(B{r},{team_rng},0)),"NOT IN TEAM"))'
    S[f"H{r}"] = f'=IF(OR(B{r}="",G{r}="NOT IN TEAM"),"",INDEX(Team!$D${TR1}:$D${TR2},MATCH(B{r},{team_rng},0)))'
    S[f"H{r}"].number_format = GBP
    S[f"I{r}"] = f'=IF(OR(H{r}="",D{r}=""),"",IF(G{r}="Day",IF(N(Team!$H$5)>0,D{r}/Team!$H$5*H{r},"SET HOURS/DAY"),D{r}*H{r}))'; S[f"I{r}"].number_format = GBP
    S[f"J{r}"] = (f'=IF(NOT(ISNUMBER(I{r})),"",I{r}*IF(INDEX(Team!$B${TR1}:$B${TR2},MATCH(B{r},{team_rng},0))="Employee",1+Team!$H$6,1))')
    S[f"J{r}"].number_format = GBP
    S[f"K{r}"] = f'=IF(OR(B{r}="",C{r}=""),"",IF(COUNTIFS($B${SR1}:B{r},B{r},$C${SR1}:C{r},C{r})=1,1,0))'
    S[f"K{r}"].font = GREY
    for col in "FGHIJ": S[f"{col}{r}"].border = BOX
for k, row in enumerate(ex):
    for col, v in zip("ABCDE", row):
        if v != "": S[f"{col}{SR1+k}"] = v
dv = DataValidation(type="list", formula1=f"=Team!$A${TR1}:$A${TR2}", allow_blank=True); S.add_data_validation(dv); dv.add(f"B{SR1}:B{SR2}")
S.freeze_panes = "A5"
S["K4"] = "helper: 1st line for this person on this job"; S["K4"].font = GREY; S["K4"].alignment = Alignment(wrap_text=True)
S.column_dimensions["K"].width = 14

rngA = f"Timesheet!$A${SR1}:$A${SR2}"; rngB = f"Timesheet!$B${SR1}:$B${SR2}"; rngC = f"Timesheet!$C${SR1}:$C${SR2}"
rngD = f"Timesheet!$D${SR1}:$D${SR2}"; rngF = f"Timesheet!$F${SR1}:$F${SR2}"; rngI = f"Timesheet!$I${SR1}:$I${SR2}"
rngJ = f"Timesheet!$J${SR1}:$J${SR2}"

# ---------- Weekly Pay ----------
W = wb.create_sheet("Weekly Pay")
W["A1"] = "Weekly pay"; W["A1"].font = H1
W["A3"] = "Type any date in the week:"; W["A3"].font = BOLD
W["B3"] = D(2026, 12, 7); inp(W["B3"], 'dd/mm/yyyy')
W["A4"] = "Week commencing (Monday):"; W["B4"] = '=B3-WEEKDAY(B3,3)'; W["B4"].number_format = 'ddd dd/mm/yyyy'
W["B4"].font = BOLD
W["A5"] = "Timesheet lines with a name not on the Team tab:"; W["B5"] = f'=COUNTIF(Timesheet!$G${SR1}:$G${SR2},"NOT IN TEAM")'
header(W, 7, ["Name", "Employee / Subcontractor", "Hours this week", "Days (day-rate people)", "Gross pay £", "Timesheet lines"],
       [44, 18, 14, 14, 14, 12])
W.column_dimensions["B"].width = 18
for k in range(TR2 - TR1 + 1):
    r = 8 + k; t_ = TR1 + k
    W[f"A{r}"] = f'=IF(Team!A{t_}="","",Team!A{t_})'
    W[f"B{r}"] = f'=IF(A{r}="","",Team!B{t_})'
    W[f"C{r}"] = f'=IF(A{r}="","",SUMIFS({rngD},{rngB},A{r},{rngF},$B$4))'; W[f"C{r}"].number_format = HRS
    W[f"D{r}"] = f'=IF(A{r}="","",IF(AND(Team!C{t_}="Day",N(Team!$H$5)>0),C{r}/Team!$H$5,""))'; W[f"D{r}"].number_format = '0.00;-0.00;-'
    W[f"E{r}"] = f'=IF(A{r}="","",SUMIFS({rngI},{rngB},A{r},{rngF},$B$4))'; W[f"E{r}"].number_format = GBP
    W[f"F{r}"] = f'=IF(A{r}="","",COUNTIFS({rngB},A{r},{rngF},$B$4))'; W[f"F{r}"].number_format = '0;-0;-'
    for col in "ABCDEF": W[f"{col}{r}"].border = BOX
tr = 8 + TR2 - TR1 + 1
W[f"A{tr}"] = "Total"; W[f"A{tr}"].font = BOLD
W[f"C{tr}"] = f"=SUM(C8:C{tr-1})"; W[f"C{tr}"].number_format = HRS
W[f"E{tr}"] = f"=SUM(E8:E{tr-1})"; W[f"E{tr}"].number_format = GBP
for col in "CE": W[f"{col}{tr}"].font = BOLD; W[f"{col}{tr}"].fill = OUTFILL
W[f"A{tr+2}"] = "Gross pay before tax, NI and any CIS deduction. Not a payslip."; W[f"A{tr+2}"].font = GREY

# ---------- Jobs ----------
J = wb.create_sheet("Jobs")
J["A1"] = "Labour by job"; J["A1"].font = H1
J["A2"] = "Type your job refs (exactly as on the Timesheet). Up to 100 jobs."; J["A2"].font = GREY
header(J, 4, ["Job ref", "Description (optional)", "Total hours", "People", "Labour pay £", "Labour cost £ (incl. on-cost)",
              "First day", "Last day"], [12, 30, 12, 10, 14, 16, 15, 15])
JR1, JR2 = 5, 104
for r in range(JR1, JR2 + 1):
    inp(J[f"A{r}"]); inp(J[f"B{r}"])
    J[f"C{r}"] = f'=IF(A{r}="","",SUMIFS({rngD},{rngC},A{r}))'; J[f"C{r}"].number_format = HRS
    J[f"D{r}"] = f'=IF(A{r}="","",SUMIFS(Timesheet!$K${SR1}:$K${SR2},{rngC},A{r}))'
    J[f"D{r}"].number_format = '0'
    J[f"E{r}"] = f'=IF(A{r}="","",SUMIFS({rngI},{rngC},A{r}))'; J[f"E{r}"].number_format = GBP
    J[f"F{r}"] = f'=IF(A{r}="","",SUMIFS({rngJ},{rngC},A{r}))'; J[f"F{r}"].number_format = GBP
    J[f"G{r}"] = f'=IF(OR(A{r}="",C{r}=0),"",_xlfn.MINIFS({rngA},{rngC},A{r}))'; J[f"G{r}"].number_format = 'dd/mm/yyyy'
    J[f"H{r}"] = f'=IF(OR(A{r}="",C{r}=0),"",_xlfn.MAXIFS({rngA},{rngC},A{r}))'; J[f"H{r}"].number_format = 'dd/mm/yyyy'
    for col in "CDEFGH": J[f"{col}{r}"].border = BOX
for k, (ref, desc) in enumerate([("J101", "Example: re-roof rear slope"), ("J102", "Example: chimney flashing"),
                                 ("J103", "Example: gutter replacement")]):
    J[f"A{JR1+k}"] = ref; J[f"B{JR1+k}"] = desc
J["J4"] = "Check"; J["J4"].font = BOLD
J["J5"] = "Timesheet hours with no job ref"; J["K5"] = f'=SUMIFS({rngD},{rngC},"",{rngB},"<>")'; J["K5"].number_format = HRS
J["J6"] = "Timesheet hours on refs not listed here"
J["K6"] = (f'=SUMPRODUCT(({rngD})*(LEN({rngC})>0)*(COUNTIF($A${JR1}:$A${JR2},{rngC})=0))')
J["J7"] = "Job refs typed twice on this tab"
J["K7"] = f'=SUMPRODUCT((LEN(A{JR1}:A{JR2})>0)*(COUNTIF(A{JR1}:A{JR2},A{JR1}:A{JR2})>1))'; J["K7"].number_format = '0'
J["K6"].number_format = HRS
J.column_dimensions["J"].width = 36; J.column_dimensions["K"].width = 10

for ws in wb.worksheets:
    for row in ws.iter_rows():
        for c in row:
            if c.font is None or c.font.name != F:
                nf = copy(c.font); nf.name = F; c.font = nf
    ws.sheet_view.showGridLines = False
    ws.page_setup.orientation = "landscape"; ws.page_setup.paperSize = ws.PAPERSIZE_A4
    ws.sheet_properties.pageSetUpPr.fitToPage = True; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0
wb.save(OUT)
print("saved", OUT)
