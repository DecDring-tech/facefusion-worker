"""Build product 39: UK Budget Planner spreadsheet (monthly budget, money in/out log, actual vs plan, savings goals).
Run: python3 build_budget.py -> UK-Budget-Planner.xlsx, then recalc with the xlsx skill's recalc.py.
Chosen from sales evidence (business/DEMAND_EVIDENCE.md, 19/12/2026): budget spreadsheets are the strongest-selling Etsy
digital category found; the gap is UK-specific ones (£, any 12 months incl. April–March, UK bill names, council tax over 10 months)."""
import datetime as dt
import os
import random
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side, Protection
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule, DataBarRule
from openpyxl.utils import get_column_letter as CL_
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.chart.series import SeriesLabel

OUT = os.environ.get("OUT_XLSX") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "UK-Budget-Planner.xlsx")
F = "Arial"
BLUE = Font(name=F, color="0000FF"); BOLD = Font(name=F, bold=True); NORM = Font(name=F)
H1 = Font(name=F, bold=True, size=16, color="1F4E3D"); H2 = Font(name=F, bold=True, color="FFFFFF")
GREY = Font(name=F, italic=True, color="595959", size=9); SMALLF = Font(name=F, size=9); BIG = Font(name=F, bold=True, size=14)
HFILL = PatternFill("solid", fgColor="1F4E3D"); INFILL = PatternFill("solid", fgColor="FFF2CC")
OUTFILL = PatternFill("solid", fgColor="E2EFDA"); PINK = PatternFill("solid", fgColor="FFC7CE")
AMBER = PatternFill("solid", fgColor="FFE699"); GREYFILL = PatternFill("solid", fgColor="EDEDED")
thin = Side(style="thin", color="BFBFBF"); BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
GBP = '£#,##0.00;-£#,##0.00;-'; DATE = 'dd/mm/yyyy'
D = dt.date
UNLOCK = Protection(locked=False)
C1, C2 = 6, 65          # 60 categories on Plan
T1, T2 = 6, 1505        # 1,500 money in/out lines
GROUPS = ["Income", "Bills", "Everyday", "Fun", "Savings", "Debt"]
OUTG = GROUPS[1:]


def chain(tests, final):
    out = final
    for t, m in reversed(tests):
        out = f"IF({t},{m},{out})"
    return out


def num_bad(c):
    return f'OR(AND(TRIM({c}&"")<>"",NOT(ISNUMBER({c}))),N({c})<0)'


def date_bad(c):
    return f'AND(TRIM({c}&"")<>"",OR(NOT(ISNUMBER({c})),N({c})<36526,N({c})>73051))'


def blank(c):
    return f'TRIM({c}&"")=""'


def protect(ws_):
    p_ = ws_.protection
    p_.sheet = True; p_.formatColumns = False; p_.formatRows = False; p_.formatCells = False


wb = Workbook()
s = wb.active; s.title = "Start Here"; s.column_dimensions["A"].width = 118
lines = [
    ("UK Budget Planner – plan each month, log what comes in and goes out, and see where your money goes", H1),
    ("Made for UK households: pounds, any 12 months you like (January–December or April–March), and bills that don't come", NORM),
    ("every month (like council tax over 10 months) can have their own amount each month.", NORM),
    ("", NORM),
    ("HOW TO USE (about 20 minutes to set up, then a few minutes a week)", BOLD),
    ("1. 'Settings': your name, the first month of your budget year, and which month to look at on 'This month'.", NORM),
    ("2. 'Plan': your categories (Income, Bills, Everyday, Fun, Savings, Debt) and how much you plan each month.", NORM),
    ("   Type the usual amount in 'Each month'. If a month is different (no council tax in Feb and March, a yearly bill),", NORM),
    ("   type that month's amount in its own column; type 0 for a month with nothing.", NORM),
    ("3. 'Money in & out': one line per payment or payday (copy them from your banking app). Date, what, category, amount.", NORM),
    ("   Type amounts WITHOUT a minus sign: the category decides whether it's money in or out. Many banks show spending as minus", NORM),
    ("   numbers: remove the minus when you copy them. A minus amount counts as a refund (it takes money off that category).", NORM),
    ("4. 'This month': plan against actual for each category, and what's left. 'Actual by month': the whole year.", NORM),
    ("5. 'Dashboard': money in, spending, saving and what's left, month by month, with a chart.", NORM),
    ("6. 'Savings goals': what you're saving for, by when, and how much a month that takes.", NORM),
    ("", NORM),
    ("GOOD TO KNOW", BOLD),
    ("• 'Savings' and 'Debt' count as money set aside, not spending. 'Left over' = money in minus everything going out.", NORM),
    ("• Paid every 4 weeks (some benefits, some wages)? 13 payments a year, so one month gets two: that month will show extra money in.", NORM),
    ("• Lines dated outside your 12 months, or with a category that isn't on 'Plan', are flagged and NOT counted.", NORM),
    ("• It only adds up what you type. It isn't financial advice. For free help with debt, see MoneyHelper (moneyhelper.org.uk).", NORM),
    ("", NORM),
    ("COLOUR KEY", BOLD),
    ("Blue text on yellow = type here.   Green = worked out (locked so it can't be typed over; Review > Unprotect Sheet, no password).", NORM),
    ("Pink = over budget, or something to fix.   The example figures are made up: clear them before you start", NORM),
    ("(select the yellow cells on 'Plan', 'Money in & out' and 'Savings goals' and press Delete; on 'Settings' type your name and empty B6).", NORM),
    ("Next year: save a copy, change the first month in Settings, and clear 'Money in & out'. Your plan carries over.", NORM),
    ("Don't insert, delete or cut rows: there are 60 category rows and 1,500 lines ready to use. Sorting isn't needed.", NORM),
    ("• Made for desktop Microsoft Excel. Uses only long-standing functions and no macros. Not tested in Google Sheets or Numbers.", NORM),
    ("Made with the help of AI. The formulas were checked against an independent calculation.", GREY),
]
for i, (t, f) in enumerate(lines, 1):
    s.cell(row=i, column=1, value=t).font = f
s.page_setup.orientation = "portrait"; s.page_setup.fitToWidth = 1; s.page_setup.fitToHeight = 1
s.sheet_properties.pageSetUpPr.fitToPage = True
s.print_area = f"A1:A{len(lines)}"

# Settings
S = wb.create_sheet("Settings")
S.column_dimensions["A"].width = 44; S.column_dimensions["B"].width = 16; S.column_dimensions["C"].width = 64
S["A1"] = "Settings"; S["A1"].font = H1
srows = [(4, "Your name (for the titles)", "The Example Household", None, ""),
         (5, "First month of your budget year", D(2026, 4, 1), "mmm yyyy", "Any date in that month. April = the UK tax year; January = calendar year."),
         (6, "Month to show on 'This month' (empty = this month)", D(2026, 11, 1), "mmm yyyy", "Any date in that month. The example shows November 2026.")]
for r, lab, v, fmt, note in srows:
    S[f"A{r}"] = lab; S[f"B{r}"] = v; S[f"C{r}"] = note; S[f"C{r}"].font = GREY
    c = S[f"B{r}"]; c.font = BLUE; c.fill = INFILL; c.border = BOX; c.protection = UNLOCK
    if fmt:
        c.number_format = fmt
S["E3"] = "Used (hidden)"
S["E5"] = '=IF(ISERROR(B5),DATE(YEAR(TODAY()),1,1),IF(AND(ISNUMBER(B5),B5>=36526,B5<=73051),DATE(YEAR(B5),MONTH(B5),1),DATE(YEAR(TODAY()),1,1)))'
S["E6"] = ('=IF(ISERROR(B6),1,IF(AND(ISNUMBER(B6),B6>=36526,B6<=73051),(YEAR(B6)-YEAR(E5))*12+MONTH(B6)-MONTH(E5)+1,'
           '(YEAR(TODAY())-YEAR(E5))*12+MONTH(TODAY())-MONTH(E5)+1))')
S["E7"] = "=IF(E6<1,1,IF(E6>12,12,E6))"
S["E5"].number_format = DATE
S.column_dimensions["E"].hidden = True
START = "Settings!$E$5"; VM = "Settings!$E$7"
for i in range(12):
    S[f"G{5 + i}"] = f"=DATE(YEAR({START}),MONTH({START})+{i},1)"; S[f"G{5 + i}"].number_format = "mmm yy"
S.column_dimensions["G"].hidden = True
S["A9"] = "Category groups (for the drop-downs)"; S["A9"].font = BOLD
for i, gname in enumerate(GROUPS):
    S[f"A{10 + i}"] = gname
S["A17"] = "CHECKS"; S["A17"].font = BOLD
S["B17"] = "=" + chain([
    ("OR(ISERROR(B5),ISERROR(B6))", '"ERROR VALUE: RETYPE IT"'),
    (f'OR({blank("B5")},{date_bad("B5")})', '"FIRST MONTH: TYPE A DATE"'),
    (date_bad("B6"), '"MONTH TO SHOW: A DATE OR EMPTY"'),
    (f'AND(NOT({blank("B6")}),OR(E6<1,E6>12))', '"MONTH TO SHOW ISN\'T IN YOUR 12 MONTHS: SHOWING THE NEAREST ONE"'),
], '"All OK"')
S["B17"].font = BOLD
S.conditional_formatting.add("B17", FormulaRule(formula=['$B$17<>"All OK"'], fill=PINK))
dvd = DataValidation(type="date", operator="between", formula1="36526", formula2="73051", allow_blank=True,
                     showErrorMessage=True, errorTitle="Date", error="Type a date.")
S.add_data_validation(dvd); dvd.add("B5"); dvd.add("B6")
S.print_area = "A1:C17"
protect(S)

# Plan
P = wb.create_sheet("Plan")
P["A1"] = "Plan: your categories and how much each month"; P["A1"].font = H1
P["A2"] = "Type the usual amount in 'Each month'. A month that's different: type it in that month's column (0 = nothing that month)."
P["A2"].font = GREY
P["A3"] = "Groups: Income (money in) · Bills · Everyday · Fun (spending) · Savings · Debt (money set aside). Category names must be different."
P["A3"].font = GREY
P["A5"] = "Group"; P["B5"] = "Category"; P["C5"] = "Each month £"
for i in range(12):
    P.cell(row=5, column=4 + i, value=f"=Settings!$G${5 + i}").number_format = "mmm yy"
P["P5"] = "Year plan £"; P["Q5"] = "Check"
for j, w in enumerate([11, 24, 12] + [9] * 12 + [12, 36], 1):
    P.column_dimensions[CL_(j)].width = w
    c = P.cell(row=5, column=j); c.font = H2; c.fill = HFILL; c.border = BOX; c.alignment = Alignment(wrap_text=True, vertical="center")
P.row_dimensions[5].height = 30
EP = 19   # hidden effective plan columns S..AD (12), then helpers
ph = ["any", "moved", "check", "ok", "grp", "nm"]
Ph = {h: CL_(EP + 12 + i) for i, h in enumerate(ph)}
for i in range(12):
    P[f"{CL_(EP + i)}5"] = f"h: plan m{i + 1}"; P[f"{CL_(EP + i)}5"].font = GREY
for h, col in Ph.items():
    P[f"{col}5"] = "h: " + h; P[f"{col}5"].font = GREY
grp_list = "{" + ",".join(f'"{x}"' for x in GROUPS) + "}"
for r in range(C1, C2 + 1):
    g = {h: f"{c}{r}" for h, c in Ph.items()}
    P[g["any"]] = f'=IFERROR(IF(SUMPRODUCT(LEN(TRIM(A{r}:O{r})))>0,1,0),1)'
    P[g["moved"]] = ("=IFERROR(IF(AND(" + ",".join(f"ROW({CL_(i)}{r})=ROW(),COLUMN({CL_(i)}{r})={i}" for i in range(1, 16)) + "),0,1),1)")
    nums_bad = "OR(" + ",".join(num_bad(f"{CL_(i)}{r}") for i in range(3, 16)) + ")"
    P[g["check"]] = "=" + chain([
        (f"SUMPRODUCT(--ISERROR(A{r}:O{r}))>0", '"ERROR VALUE IN ROW: RETYPE IT"'),
        (f'{g["moved"]}<>0', '"ROW WAS CUT OR DRAGGED: UNDO IT (CTRL+Z)"'),
        (f'{g["any"]}=0', '""'),
        (blank(f"B{r}"), '"TYPE A CATEGORY NAME"'),
        (f'ISNA(MATCH(TRIM(A{r}&""),{grp_list},0))', '"GROUP: INCOME, BILLS, EVERYDAY, FUN, SAVINGS OR DEBT"'),
        (f'OR(ISNUMBER(SEARCH("~*",B{r}&"")),ISNUMBER(SEARCH("~?",B{r}&"")),ISNUMBER(SEARCH("~~",B{r}&"")),'
         f'OR(LEFT(TRIM(B{r}&""),1)={{"=","<",">"}}))', '"NAME: NO * ? ~ AND DON\'T START WITH = < >"'),
        (f'SUMPRODUCT(--(${Ph["nm"]}${C1}:${Ph["nm"]}${C2}=TRIM(B{r}&"")))>1', '"SAME NAME AS ANOTHER CATEGORY: MAKE IT DIFFERENT"'),
        (nums_bad, '"AMOUNTS: NUMBERS, 0 OR MORE"'),
    ], '"OK"')
    P[g["ok"]] = f'=IF({g["check"]}="OK",1,0)'
    P[g["grp"]] = f'=IF({g["ok"]}=0,"",INDEX({grp_list},MATCH(TRIM(A{r}&""),{grp_list},0)))'
    P[g["nm"]] = f'=IF(ISERROR(B{r}),"",TRIM(B{r}&""))'
    for i in range(12):
        mc = CL_(4 + i)
        P[f"{CL_(EP + i)}{r}"] = f'=IF({g["ok"]}=0,0,ROUND(IF({blank(f"{mc}{r}")},N(C{r}),N({mc}{r})),2))'
    P[f"P{r}"] = f'=IF({g["ok"]}=0,"",SUM({CL_(EP)}{r}:{CL_(EP + 11)}{r}))'
    P[f"Q{r}"] = f'={g["check"]}'
    for j in range(1, 16):
        c = P.cell(row=r, column=j); c.font = BLUE; c.fill = INFILL; c.border = BOX; c.protection = UNLOCK
        if j >= 3:
            c.number_format = GBP
    for col in "PQ":
        P[f"{col}{r}"].fill = OUTFILL; P[f"{col}{r}"].border = BOX
    P[f"P{r}"].number_format = GBP; P[f"Q{r}"].font = SMALLF
    for i in range(12 + len(ph)):
        P.cell(row=r, column=EP + i).font = GREY
P.column_dimensions.group(CL_(EP), Ph["nm"], hidden=True)
P.freeze_panes = "C6"
P.conditional_formatting.add(f"Q{C1}:Q{C2}", FormulaRule(formula=[f'AND($Q{C1}<>"",$Q{C1}<>"OK")'], fill=PINK))
dvg = DataValidation(type="list", formula1="Settings!$A$10:$A$15", allow_blank=True, showErrorMessage=True,
                     errorTitle="Group", error="Choose Income, Bills, Everyday, Fun, Savings or Debt.")
P.add_data_validation(dvg); dvg.add(f"A{C1}:A{C2}")
dva = DataValidation(type="decimal", operator="between", formula1="0", formula2="10000000", allow_blank=True,
                     showErrorMessage=True, errorTitle="Amount", error="An amount, 0 or more.")
P.add_data_validation(dva); dva.add(f"C{C1}:O{C2}")
P.page_setup.orientation = "landscape"; P.page_setup.fitToWidth = 1; P.page_setup.fitToHeight = 0
P.sheet_properties.pageSetUpPr.fitToPage = True; P.print_title_rows = "5:5"; P.print_area = f"A1:Q{C2}"
protect(P)
plan_ex = [("Income", "Take-home pay", 2450, {}), ("Income", "Child Benefit", 105, {}),
           ("Bills", "Rent / mortgage", 950, {}), ("Bills", "Council tax", 165, {10: 0, 11: 0}),
           ("Bills", "Gas & electric", 140, {}), ("Bills", "Water", 45, {}), ("Bills", "Broadband", 32, {}),
           ("Bills", "Mobile phones", 28, {}), ("Bills", "Car insurance", 0, {6: 480}), ("Everyday", "Food shop", 420, {}),
           ("Everyday", "Fuel", 120, {}), ("Everyday", "Kids' clubs", 60, {}), ("Fun", "Eating out", 80, {}),
           ("Fun", "Subscriptions", 26, {}), ("Fun", "Christmas", 0, {8: 350}), ("Savings", "Emergency fund", 150, {}),
           ("Savings", "Holiday pot", 75, {}), ("Debt", "Credit card", 100, {})]
for i, (gname, nm, each, ov) in enumerate(plan_ex):
    r = C1 + i
    P[f"A{r}"] = gname; P[f"B{r}"] = nm; P[f"C{r}"] = each
    for m, v in ov.items():
        P.cell(row=r, column=3 + m, value=v)
PLAN_EX = plan_ex

# Money in & out
T = wb.create_sheet("Money in & out")
TN = "'Money in & out'"
T["A1"] = "Money in & out"; T["A1"].font = H1
T["A2"] = '="Your 12 months: "&TEXT(' + START + ',"mmm yyyy")&" to "&TEXT(DATE(YEAR(' + START + '),MONTH(' + START + ')+11,1),"mmm yyyy")&". Amounts always positive: the category decides in or out."'
T["A2"].font = GREY
hd = ["Date", "What", "Category (from Plan)", "Amount £", "Notes", "Status"]
for j, (h, w) in enumerate(zip(hd, [12, 28, 22, 12, 22, 46]), 1):
    c = T.cell(row=5, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
    T.column_dimensions[CL_(j)].width = w
th = ["any", "moved", "mi", "ci0", "ci", "check", "ok", "amt", "kci", "kmi"]
Th = {h: CL_(8 + i) for i, h in enumerate(th)}
for h, col in Th.items():
    T[f"{col}5"] = "h: " + h; T[f"{col}5"].font = GREY
for r in range(T1, T2 + 1):
    g = {h: f"{c}{r}" for h, c in Th.items()}
    T[g["any"]] = f'=IFERROR(IF(SUMPRODUCT(LEN(TRIM(A{r}:E{r})))>0,1,0),1)'
    T[g["moved"]] = ("=IFERROR(IF(AND(" + ",".join(f"ROW({c}{r})=ROW(),COLUMN({c}{r})={i}" for i, c in enumerate("ABCDE", 1)) + "),0,1),1)")
    T[g["mi"]] = (f'=IF(ISERROR(A{r}),0,IF(NOT(ISNUMBER(A{r})),0,IF(OR(A{r}<36526,A{r}>73051),0,'
                  f'(YEAR(A{r})-YEAR({START}))*12+MONTH(A{r})-MONTH({START})+1)))')
    T[g["ci0"]] = f'=IF(ISERROR(C{r}),0,IFERROR(MATCH(TRIM(C{r}&""),Plan!${Ph["nm"]}${C1}:${Ph["nm"]}${C2},0),0))'
    T[g["ci"]] = f'=IF({g["ci0"]}=0,0,IF(INDEX(Plan!${Ph["nm"]}${C1}:${Ph["nm"]}${C2},{g["ci0"]})=TRIM(C{r}&""),{g["ci0"]},0))'
    T[g["check"]] = "=" + chain([
        (f"SUMPRODUCT(--ISERROR(A{r}:E{r}))>0", '"ERROR VALUE IN ROW: RETYPE IT"'),
        (f'{g["moved"]}<>0', '"ROW WAS CUT OR DRAGGED: UNDO IT (CTRL+Z)"'),
        (f'{g["any"]}=0', '""'),
        (f'OR({blank(f"A{r}")},{date_bad(f"A{r}")})', '"DATE: TYPE A DATE"'),
        (blank(f"C{r}"), '"CHOOSE A CATEGORY"'),
        (f'{g["ci"]}=0', '"CATEGORY NOT ON THE PLAN TAB: CHECK THE SPELLING OR ADD IT"'),
        (f'INDEX(Plan!${Ph["ok"]}${C1}:${Ph["ok"]}${C2},{g["ci"]})=0', '"THAT CATEGORY\'S ROW ON PLAN NEEDS FIXING"'),
        (f'OR({blank(f"D{r}")},NOT(ISNUMBER(D{r})))', '"AMOUNT: TYPE A NUMBER"'),
        (f'OR({g["mi"]}<1,{g["mi"]}>12)', '"NOT IN YOUR 12 MONTHS (SEE SETTINGS): NOT COUNTED"'),
    ], '"OK"')
    T[g["ok"]] = f'=IF({g["check"]}="OK",1,0)'
    T[g["amt"]] = f'=IF({g["ok"]}=1,ROUND(D{r},2),0)'
    T[g["kci"]] = f'=IF({g["ok"]}=1,{g["ci"]},0)'
    T[g["kmi"]] = f'=IF({g["ok"]}=1,{g["mi"]},0)'
    T[f"F{r}"] = (f'=IF({g["ok"]}=1,INDEX(Plan!${Ph["grp"]}${C1}:${Ph["grp"]}${C2},{g["ci"]})&IF(INDEX(Plan!${Ph["grp"]}${C1}:${Ph["grp"]}${C2},{g["ci"]})="Income",'
                  f'": money in",": money out")&IF(D{r}<0," (minus: a refund)",""),{g["check"]})')
    for col in "ABCDE":
        c = T[f"{col}{r}"]; c.font = BLUE; c.fill = INFILL; c.border = BOX; c.protection = UNLOCK
    T[f"A{r}"].number_format = DATE; T[f"D{r}"].number_format = GBP
    T[f"F{r}"].fill = OUTFILL; T[f"F{r}"].border = BOX; T[f"F{r}"].font = SMALLF
    for col in Th.values():
        T[f"{col}{r}"].font = GREY
T.column_dimensions.group(Th["any"], Th["kmi"], hidden=True)
T.freeze_panes = "A6"
T.conditional_formatting.add(f"F{T1}:F{T2}", FormulaRule(formula=[f'AND($F{T1}<>"",EXACT(UPPER($F{T1}),$F{T1}))'], fill=PINK))
dvc = DataValidation(type="list", formula1=f"Plan!$B${C1}:$B${C2}", allow_blank=True, showErrorMessage=False)
T.add_data_validation(dvc); dvc.add(f"C{T1}:C{T2}")
dvt = DataValidation(type="date", operator="between", formula1="36526", formula2="73051", allow_blank=True,
                     showErrorMessage=True, errorTitle="Date", error="Type a date.")
T.add_data_validation(dvt); dvt.add(f"A{T1}:A{T2}")
dvn = DataValidation(type="decimal", operator="between", formula1="-10000000", formula2="10000000", allow_blank=True,
                     showErrorMessage=True, errorTitle="Amount", error="Type an amount. A minus amount counts as a refund.")
T.add_data_validation(dvn); dvn.add(f"D{T1}:D{T2}")
T.auto_filter.ref = f"A5:F{T2}"
T.page_setup.orientation = "portrait"; T.page_setup.fitToWidth = 1; T.page_setup.fitToHeight = 0
T.sheet_properties.pageSetUpPr.fitToPage = True; T.print_title_rows = "5:5"; T.print_area = f"A1:F{T2}"
protect(T); T.protection.autoFilter = False
# example money in/out lines: Apr–Nov 2026, made up, deterministic
random.seed(39)
tx = []
for m in range(8):
    y, mo = (2026, 4 + m) if 4 + m <= 12 else (2027, 4 + m - 12)
    def d(day):
        return D(y, mo, day)
    tx += [(d(28), "Salary", "Take-home pay", 2450.00)]
    tx += [(d(1), "Rent", "Rent / mortgage", 950.00), (d(15), "Energy direct debit", "Gas & electric", 140.00),
           (d(20), "Water", "Water", 45.00), (d(10), "Broadband", "Broadband", 32.00), (d(12), "Phones", "Mobile phones", 28.00),
           (d(25), "Credit card payment", "Credit card", 100.00), (d(28), "To savings", "Emergency fund", 150.00),
           (d(28), "To holiday pot", "Holiday pot", 75.00 if m != 3 else 0), (d(5), "Streaming + music", "Subscriptions", 26.00)]
    if m < 10:
        tx.append((d(1), "Council tax", "Council tax", 165.00))
    if m == 5:
        tx.append((d(14), "Car insurance renewal", "Car insurance", 512.40))
    for _ in range(4):
        tx.append((d(random.randint(1, 28)), "Supermarket", "Food shop", round(random.uniform(70, 135), 2)))
    for _ in range(2):
        tx.append((d(random.randint(1, 28)), "Petrol", "Fuel", round(random.uniform(45, 72), 2)))
    tx.append((d(random.randint(1, 28)), "Football + swimming", "Kids' clubs", 60.00))
    for _ in range(random.randint(1, 3)):
        tx.append((d(random.randint(1, 28)), "Takeaway / meal out", "Eating out", round(random.uniform(18, 55), 2)))
    if mo == 11:
        tx.append((d(22), "Presents", "Christmas", 140.00))
cb = D(2026, 4, 7)
while cb <= D(2026, 11, 30):      # Child Benefit is paid every 4 weeks, so one month gets two payments
    tx.append((cb, "Child Benefit", "Child Benefit", 105.00)); cb += dt.timedelta(days=28)
tx = [t for t in tx if t[3] > 0]
tx.sort(key=lambda t: t[0])
for i, (dd, what, cat, amt) in enumerate(tx):
    r = T1 + i
    T[f"A{r}"] = dd; T[f"B{r}"] = what; T[f"C{r}"] = cat; T[f"D{r}"] = amt
TX_EX = tx


def tcol(h):
    c = Th[h]
    return f"{TN}!${c}${T1}:${c}${T2}"


# Actual by month
A = wb.create_sheet("Actual by month")
AN = "'Actual by month'"
A["A1"] = "Actual by month (from 'Money in & out')"; A["A1"].font = H1
A["A2"] = "Worked out: one row per category on Plan. Lines with a pink status aren't counted."; A["A2"].font = GREY
A["A5"] = "Group"; A["B5"] = "Category"
for i in range(12):
    A.cell(row=5, column=3 + i, value=f"=Settings!$G${5 + i}").number_format = "mmm yy"
VMTXT = f'TEXT(DATE(YEAR({START}),MONTH({START})+{VM}-1,1),"mmm yy")'
A["O5"] = f'="Actual to "&{VMTXT}&" £"'; A["P5"] = f'="Plan to "&{VMTXT}&" £"'; A["Q5"] = "Difference to date £"; A["R5"] = "Full-year plan £"
A["B4"] = "month no. →"; A["B4"].font = GREY
for i in range(12):
    A.cell(row=4, column=3 + i, value=i + 1).font = GREY
for j, w in enumerate([11, 24] + [10] * 12 + [12, 12, 12, 12], 1):
    A.column_dimensions[CL_(j)].width = w
    c = A.cell(row=5, column=j); c.font = H2; c.fill = HFILL; c.border = BOX; c.alignment = Alignment(wrap_text=True)
for r in range(C1, C2 + 1):
    k = r - C1 + 1
    A[f"A{r}"] = f'=IF(Plan!{Ph["ok"]}{r}=1,Plan!{Ph["grp"]}{r},"")'
    A[f"B{r}"] = f'=IF(Plan!{Ph["ok"]}{r}=1,TRIM(Plan!B{r}&""),"")'
    for i in range(12):
        A.cell(row=r, column=3 + i, value=f'=IF($A{r}="","",SUMIFS({tcol("amt")},{tcol("kci")},{k},{tcol("kmi")},{i + 1}))')
    A[f"O{r}"] = f'=IF($A{r}="","",SUMIF($C$4:$N$4,"<="&{VM},C{r}:N{r}))'
    A[f"P{r}"] = f'=IF($A{r}="","",SUMIF($C$4:$N$4,"<="&{VM},Plan!{CL_(EP)}{r}:{CL_(EP + 11)}{r}))'
    A[f"Q{r}"] = f'=IF($A{r}="","",IF(OR($A{r}="Income",$A{r}="Savings",$A{r}="Debt"),O{r}-P{r},P{r}-O{r}))'
    A[f"R{r}"] = f'=IF($A{r}="","",SUM(Plan!{CL_(EP)}{r}:{CL_(EP + 11)}{r}))'
    for j in range(1, 19):
        c = A.cell(row=r, column=j); c.fill = OUTFILL; c.border = BOX
        if j >= 3:
            c.number_format = GBP
A["A67"] = "To date = from your first month to the month shown on 'This month' (Settings B6). Positive difference = better than plan: more money in, less spent, or more saved or paid off."; A["A67"].font = GREY
A.freeze_panes = "C6"
A.conditional_formatting.add(f"Q{C1}:Q{C2}", FormulaRule(formula=[f'AND(ISNUMBER($Q{C1}),$Q{C1}<-0.004)'], fill=PINK))
A.page_setup.orientation = "landscape"; A.page_setup.fitToWidth = 1; A.page_setup.fitToHeight = 0
A.sheet_properties.pageSetUpPr.fitToPage = True; A.print_area = f"A1:R{C2}"
protect(A)


def grp_sum(gname, m, src):
    """sum of group gname for month m (1..12). src 'act' or 'plan'"""
    if src == "act":
        rng = f"{AN}!${CL_(2 + m)}${C1}:${CL_(2 + m)}${C2}"
        return f'SUMIF({AN}!$A${C1}:$A${C2},"{gname}",{rng})'
    rng = f"Plan!${CL_(EP + m - 1)}${C1}:${CL_(EP + m - 1)}${C2}"
    return f'SUMIF(Plan!${Ph["grp"]}${C1}:${Ph["grp"]}${C2},"{gname}",{rng})'


# This month
M = wb.create_sheet("This month")
M["A1"] = '="This month: "&TEXT(DATE(YEAR(' + START + '),MONTH(' + START + ')+' + VM + '-1,1),"mmmm yyyy")'
M["A1"].font = H1
M["A2"] = "Change the month in Settings (B6). Spending: left = plan minus actual. Income, Savings and Debt: actual minus plan (more is better)."; M["A2"].font = GREY
for j, w in enumerate([13, 24, 13, 13, 13, 34], 1):
    M.column_dimensions[CL_(j)].width = w
M["A4"] = "Group"; M["C4"] = "Plan £"; M["D4"] = "Actual £"; M["E4"] = "Left / extra £"
for j in range(1, 7):
    c = M.cell(row=4, column=j); c.font = H2; c.fill = HFILL; c.border = BOX
VMc = VM
for i, gname in enumerate(GROUPS):
    r = 5 + i
    M[f"A{r}"] = gname
    pl = f"SUMIF(Plan!${Ph['grp']}${C1}:${Ph['grp']}${C2},\"{gname}\",INDEX(Plan!${CL_(EP)}${C1}:${CL_(EP + 11)}${C2},0,{VMc}))"
    ac = f"SUMIF({AN}!$A${C1}:$A${C2},\"{gname}\",INDEX({AN}!$C${C1}:$N${C2},0,{VMc}))"
    M[f"C{r}"] = f"={pl}"; M[f"D{r}"] = f"={ac}"
    M[f"E{r}"] = f"=D{r}-C{r}" if gname in ("Income", "Savings", "Debt") else f"=C{r}-D{r}"
M["A11"] = "Left over"; M["A11"].font = BOLD
M["C11"] = "=C5-SUM(C6:C10)"; M["D11"] = "=D5-SUM(D6:D10)"; M["E11"] = "=D11-C11"
for r in range(5, 12):
    for col in "ACDE":
        M[f"{col}{r}"].border = BOX
    for col in "CDE":
        M[f"{col}{r}"].fill = OUTFILL; M[f"{col}{r}"].number_format = GBP
M["F11"] = '=IF(D11<0,"More went out than came in this month","")'; M["F11"].font = BOLD
M.conditional_formatting.add("E5:E11", FormulaRule(formula=['E5<-0.004'], fill=PINK))
M["A13"] = "By category"; M["A13"].font = BOLD
for j, h in enumerate(["Group", "Category", "Plan £", "Actual £", "Left / extra £", "Status"], 1):
    c = M.cell(row=14, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
MB = 15
for k in range(C2 - C1 + 1):
    r = MB + k; pr = C1 + k
    M[f"A{r}"] = f"={AN}!A{pr}"
    M[f"B{r}"] = f"={AN}!B{pr}"
    M[f"C{r}"] = f'=IF($A{r}="","",INDEX(Plan!${CL_(EP)}{pr}:${CL_(EP + 11)}{pr},1,{VMc}))'
    M[f"D{r}"] = f'=IF($A{r}="","",INDEX({AN}!$C{pr}:$N{pr},1,{VMc}))'
    M[f"E{r}"] = f'=IF($A{r}="","",IF(OR($A{r}="Income",$A{r}="Savings",$A{r}="Debt"),D{r}-C{r},C{r}-D{r}))'
    M[f"F{r}"] = (f'=IF($A{r}="","",IF($A{r}="Income",IF(E{r}<-0.004,"£"&TEXT(-E{r},"#,##0.00")&" less in than planned",""),'
                  f'IF(OR($A{r}="Savings",$A{r}="Debt"),IF(E{r}<-0.004,"£"&TEXT(-E{r},"#,##0.00")&" less than planned",IF(E{r}>0.004,"£"&TEXT(E{r},"#,##0.00")&" more than planned",IF(C{r}>0,"On plan",""))),'
                  f'IF(E{r}<-0.004,"OVER by £"&TEXT(-E{r},"#,##0.00"),IF(AND(C{r}>0,E{r}<=0.004),"On plan",IF(AND(C{r}>0,D{r}>=C{r}*0.9),"Nearly all used: £"&TEXT(E{r},"#,##0.00")&" left",""))))))')
    for col in "ABCDEF":
        M[f"{col}{r}"].border = BOX; M[f"{col}{r}"].font = SMALLF
    for col in "CDE":
        M[f"{col}{r}"].number_format = GBP
M.conditional_formatting.add(f"A{MB}:F{MB + C2 - C1}", FormulaRule(formula=[f'LEFT($F{MB},4)="OVER"'], fill=PINK))
M.conditional_formatting.add(f"A{MB}:F{MB + C2 - C1}", FormulaRule(formula=[f'LEFT($F{MB},6)="Nearly"'], fill=AMBER))
M.freeze_panes = "A5"
M.page_setup.orientation = "portrait"; M.page_setup.fitToWidth = 1; M.page_setup.fitToHeight = 0
M.sheet_properties.pageSetUpPr.fitToPage = True; M.print_area = f"A1:F{MB + C2 - C1}"
protect(M)

# Savings goals
G = wb.create_sheet("Savings goals")
G["A1"] = "Savings goals"; G["A1"].font = H1
G["A2"] = '="Months left are counted from "&TEXT(INT(TODAY()),"dd/mm/yyyy")&" (today) to the month before the date you need it."'
G["A2"].font = GREY
hd = ["What for", "Target £", "Need it by", "Saved so far £", "Still to save £", "Months left", "Per month £", "Progress", "Status"]
for j, (h, w) in enumerate(zip(hd, [24, 12, 12, 13, 13, 10, 12, 10, 40]), 1):
    c = G.cell(row=4, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
    G.column_dimensions[CL_(j)].width = w
for r in range(5, 17):
    any_ = f'SUMPRODUCT(LEN(TRIM(A{r}:D{r})))>0'
    chk = chain([(f"SUMPRODUCT(--ISERROR(A{r}:D{r}))>0", '"ERROR VALUE: RETYPE IT"'),
                 (f"NOT({any_})", '""'),
                 (f'OR({blank(f"B{r}")},NOT(ISNUMBER(B{r})),N(B{r})<=0)', '"TARGET: AN AMOUNT OVER 0"'),
                 (date_bad(f"C{r}"), '"NEED IT BY: A DATE OR EMPTY"'),
                 (num_bad(f"D{r}"), '"SAVED SO FAR: A NUMBER, 0 OR MORE"')], '"OK"')
    G[f"K{r}"] = "=" + chk
    ok = f'$K{r}="OK"'
    G[f"E{r}"] = f'=IF({ok},MAX(0,ROUND(N(B{r})-N(D{r}),2)),"")'
    G[f"F{r}"] = f'=IF(AND({ok},ISNUMBER(C{r})),MAX(0,(YEAR(C{r})-YEAR(TODAY()))*12+MONTH(C{r})-MONTH(TODAY())),"")'
    G[f"G{r}"] = f'=IF(AND({ok},ISNUMBER(F{r})),IF(E{r}=0,0,IF(F{r}=0,E{r},ROUND(E{r}/F{r},2))),"")'
    G[f"H{r}"] = f'=IF({ok},MIN(1,N(D{r})/N(B{r})),"")'
    G[f"I{r}"] = (f'=IF(K{r}<>"OK",K{r},IF(E{r}=0,"Done: target reached",IF(NOT(ISNUMBER(C{r})),"Add a date to see how much a month",'
                  f'IF(F{r}=0,"Due this month or past: £"&TEXT(E{r},"#,##0.00")&" still to find","Save £"&TEXT(G{r},"#,##0.00")&" a month for "&F{r}&" month(s)"))))')
    for col in "ABCD":
        c = G[f"{col}{r}"]; c.font = BLUE; c.fill = INFILL; c.border = BOX; c.protection = UNLOCK
    for col in "EFGHI":
        G[f"{col}{r}"].fill = OUTFILL; G[f"{col}{r}"].border = BOX
    for col in "BDEG":
        G[f"{col}{r}"].number_format = GBP
    G[f"C{r}"].number_format = DATE; G[f"H{r}"].number_format = "0%"; G[f"I{r}"].font = SMALLF
    G[f"K{r}"].font = GREY
G.column_dimensions["K"].hidden = True
G.conditional_formatting.add("H5:H16", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1, color="63BE7B"))
G.conditional_formatting.add("I5:I16", FormulaRule(formula=['AND($I5<>"",EXACT(UPPER($I5),$I5))'], fill=PINK))
for (a, b, c_, d_) in [("Emergency fund (3 months' bills)", 4500, D(2027, 12, 31), 1350), ("Summer holiday", 1800, D(2027, 7, 1), 600),
                       ("New boiler fund", 2500, None, 400)]:
    r = 5 + [x[0] for x in [("Emergency fund (3 months' bills)",), ("Summer holiday",), ("New boiler fund",)]].index(a)
    G[f"A{r}"] = a; G[f"B{r}"] = b; G[f"D{r}"] = d_
    if c_:
        G[f"C{r}"] = c_
for rng_, typ, f1, f2, msg in (("B5:B16", "decimal", "0", "10000000", "An amount, 0 or more."), ("D5:D16", "decimal", "0", "10000000", "An amount, 0 or more."),
                               ("C5:C16", "date", "36526", "73051", "Type a date.")):
    dv_ = DataValidation(type=typ, operator="between", formula1=f1, formula2=f2, allow_blank=True, showErrorMessage=True, errorTitle="Check", error=msg)
    G.add_data_validation(dv_); dv_.add(rng_)
G.page_setup.orientation = "landscape"; G.page_setup.fitToWidth = 1; G.page_setup.fitToHeight = 1
G.sheet_properties.pageSetUpPr.fitToPage = True; G.print_area = "A1:I16"
protect(G)

# Dashboard
Db = wb.create_sheet("Dashboard", 1)
Db["A1"] = '="Budget dashboard"&IF(ISERROR(Settings!B4),"",IF(TRIM(Settings!B4&"")="",""," - "&TRIM(Settings!B4&"")))'
Db["A1"].font = H1
Db["A2"] = '="Your 12 months: "&TEXT(' + START + ',"mmm yyyy")&" to "&TEXT(DATE(YEAR(' + START + '),MONTH(' + START + ')+11,1),"mmm yyyy")&". Actual = from Money in & out; Plan = from Plan."'
Db["A2"].font = GREY
hd = ["Month", "Money in £", "Spending £", "Saved + debt £", "Left over £", "Planned left £"]
for j, (h, w) in enumerate(zip(hd, [12, 14, 14, 15, 14, 15]), 1):
    c = Db.cell(row=4, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
    Db.column_dimensions[CL_(j)].width = w
Db.column_dimensions["G"].width = 3; Db.column_dimensions["H"].width = 30; Db.column_dimensions["I"].width = 16
for m in range(1, 13):
    r = 4 + m
    Db[f"A{r}"] = f"=Settings!$G${4 + m}"; Db[f"A{r}"].number_format = "mmm yy"
    Db[f"B{r}"] = "=" + grp_sum("Income", m, "act")
    Db[f"C{r}"] = "=" + "+".join(grp_sum(x, m, "act") for x in ("Bills", "Everyday", "Fun"))
    Db[f"D{r}"] = "=" + "+".join(grp_sum(x, m, "act") for x in ("Savings", "Debt"))
    Db[f"E{r}"] = f"=B{r}-C{r}-D{r}"
    Db[f"F{r}"] = "=" + grp_sum("Income", m, "plan") + "-(" + "+".join(grp_sum(x, m, "plan") for x in OUTG) + ")"
    for col in "ABCDEF":
        Db[f"{col}{r}"].border = BOX
    for col in "BCDEF":
        Db[f"{col}{r}"].number_format = GBP; Db[f"{col}{r}"].fill = OUTFILL
Db["A17"] = f'="To "&TEXT(DATE(YEAR({START}),MONTH({START})+{VM}-1,1),"mmm yy")'; Db["A17"].font = BOLD
Db["A18"] = "Full year"; Db["A18"].font = BOLD
for col in "BCDEF":
    Db[f"{col}17"] = f"=SUMPRODUCT((ROW({col}5:{col}16)-4<={VM})*{col}5:{col}16)"
    Db[f"{col}18"] = f"=SUM({col}5:{col}16)"
    for rr in (17, 18):
        Db[f"{col}{rr}"].font = BOLD; Db[f"{col}{rr}"].number_format = GBP; Db[f"{col}{rr}"].fill = OUTFILL; Db[f"{col}{rr}"].border = BOX
Db.conditional_formatting.add("E5:E18", FormulaRule(formula=['E5<-0.004'], fill=PINK))
kf = [(3, "So far = up to the month shown on This month", None), (4, "Money in so far", "=B17"), (5, "Spent so far", "=C17"), (6, "Saved + paid off debt", "=D17"),
      (7, "Left over so far", "=E17"), (8, "Saved + debt paid ÷ money in", '=IF(B17=0,"",D17/B17)'),
      (9, "Months with more out than in", '=COUNTIF(E5:E16,"<-0.004")')]
for r, lab, f_ in kf:
    Db[f"H{r}"] = lab
    if f_ is None:
        Db[f"H{r}"].font = GREY; continue
    Db[f"I{r}"] = f_; Db[f"I{r}"].fill = OUTFILL; Db[f"I{r}"].border = BOX; Db[f"I{r}"].font = BOLD
    Db[f"I{r}"].number_format = GBP
Db["I8"].number_format = "0%"; Db["I9"].number_format = "0"
bar = BarChart(); bar.type = "col"; bar.title = "Money in vs money out, by month"; bar.height = 8; bar.width = 22
bar.add_data(Reference(Db, min_col=2, min_row=4, max_row=16), titles_from_data=True)
bar.add_data(Reference(Db, min_col=3, min_row=4, max_row=16), titles_from_data=True)
bar.add_data(Reference(Db, min_col=4, min_row=4, max_row=16), titles_from_data=True)
bar.set_categories(Reference(Db, min_col=1, min_row=5, max_row=16))
bar.y_axis.numFmt = '£#,##0'; bar.x_axis.number_format = 'mmm yy'; bar.gapWidth = 60
bar.roundedCorners = False; bar.legend.position = "b"; bar.legend.overlay = False; bar.title.overlay = False
bar.x_axis.delete = False; bar.y_axis.delete = False
Db.add_chart(bar, "A20")
CK = 37
Db[f"A{CK}"] = "CHECKS"; Db[f"A{CK}"].font = BOLD
pprob = f'SUMPRODUCT((Plan!${Ph["check"]}${C1}:${Ph["check"]}${C2}<>"OK")*(Plan!${Ph["check"]}${C1}:${Ph["check"]}${C2}<>""))'
tprob = f'SUMPRODUCT(({tcol("check")}<>"OK")*({tcol("check")}<>""))'
Db[f"K{CK}"] = ('=IF(Settings!B17<>"All OK","Settings: "&Settings!B17&" ","")'
                f'&IF({pprob}>0,{pprob}&" Plan row(s) need fixing (see its Check column). ","")'
                f'&IF({tprob}>0,{tprob}&" Money in & out line(s) aren\'t counted (pink Status): fix or check them. ","")'
                f'&IF(OR(ROWS(Plan!$A$1:$A${C2})<>{C2},ROWS({TN}!$A$1:$A${T2})<>{T2}),"Rows were inserted or deleted: undo it (Ctrl+Z). ","")'
                f'&IF(OR(COUNT(Plan!${Ph["any"]}${C1}:${Ph["any"]}${C2})<>{C2 - C1 + 1},COUNT({tcol("any")})<>{T2 - T1 + 1}),"A row has lost its formulas (cut or cleared): undo it or get a fresh copy. ","")'
                f'&IF(COUNTA({TN}!$A${T2 + 1}:$E$1048576)+COUNTA(Plan!$A${C2 + 1}:$O$1048576)>0,"Something is typed below the tables: it isn\'t counted. ","")'
                f'&IF(OR(ROUND(SUM({tcol("amt")})-SUM({AN}!$C${C1}:$N${C2}),2)<>0,ROUND(B18+C18+D18-SUM({AN}!$C${C1}:$N${C2}),2)<>0,'
                f'ROUND(SUM(E5:E16)-(B18-C18-D18),2)<>0,ROUND(SUM({AN}!$O${C1}:$O${C2})-(B17+C17+D17),2)<>0,ROUND(SUM(F5:F16)-(2*SUMIF(Plan!${Ph["grp"]}${C1}:${Ph["grp"]}${C2},"Income",Plan!$P${C1}:$P${C2})-SUM(Plan!$P${C1}:$P${C2})),2)<>0),'
                f'"Totals don\'t add up (a worked-out cell was typed over?): undo it or get a fresh copy. ","")')
Db.merge_cells(f"B{CK}:I{CK + 1}"); Db[f"B{CK}"] = f'=IF(ISERROR(K{CK}),"A ROW WAS DELETED OR A FORMULA BROKE: UNDO IT (CTRL+Z) OR GET A FRESH COPY",IF(K{CK}="","All OK",TRIM(K{CK})))'
Db[f"B{CK}"].font = BOLD; Db[f"B{CK}"].border = BOX; Db[f"B{CK}"].alignment = Alignment(wrap_text=True, vertical="top")
Db.row_dimensions[CK].height = 30; Db.row_dimensions[CK + 1].height = 30
Db.conditional_formatting.add(f"B{CK}", FormulaRule(formula=[f'$B${CK}<>"All OK"'], fill=PINK))
Db[f"B{CK + 2}"] = (f'=IF(COUNTIF({tcol("amt")},"<0")=0,"",COUNTIF({tcol("amt")},"<0")&" minus amount(s) counted as refunds. '
                     f'If you copied spending from your bank with minus signs, remove them.")')
Db[f"B{CK + 2}"].font = BOLD
Db.conditional_formatting.add(f"B{CK + 2}", FormulaRule(formula=[f'$B${CK + 2}<>""'], fill=AMBER))
Db[f"A{CK + 3}"] = "Only as good as what you type. Not financial advice. Free money and debt help: moneyhelper.org.uk."
Db[f"A{CK + 3}"].font = GREY
Db.column_dimensions["K"].hidden = True; Db[f"K{CK}"].font = GREY
Db.print_area = f"A1:I{CK + 3}"
Db.page_setup.orientation = "landscape"; Db.page_setup.fitToWidth = 1; Db.page_setup.fitToHeight = 1
Db.sheet_properties.pageSetUpPr.fitToPage = True
protect(Db)
# order: Start Here, Dashboard, This month, Money in & out, Plan, Actual by month, Savings goals, Settings
order = ["Start Here", "Dashboard", "This month", "Money in & out", "Plan", "Actual by month", "Savings goals", "Settings"]
wb._sheets = [wb[n] for n in order]
for ws_ in wb.worksheets:
    ws_.page_setup.paperSize = 9
wb.active = 0
wb.save(OUT)
print("saved", OUT, len(TX_EX), "example lines")
