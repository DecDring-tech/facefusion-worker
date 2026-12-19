"""Build product 42: UK Debt Payoff Planner (snowball vs avalanche, month by month, up to 10 debts, 30 years).
Run: python3 build_debt.py -> UK-Debt-Payoff-Planner.xlsx, then recalc with the xlsx skill's recalc.py.
Chosen from sales evidence (business/DEMAND_EVIDENCE.md #1, budget/money spreadsheets; 19/12/2026). Pairs with product 39.
Model per month, per debt: interest = ROUND(balance x APR/12, 2); minimum = MIN(min payment, balance + interest);
money left = monthly amount - all minimums; it goes to debts in priority order (snowball: smallest starting balance first;
avalanche: highest APR first), each taking up to what it still owes, the rest rolling on to the next."""
import datetime as dt
import os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side, Protection
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
from openpyxl.utils import get_column_letter as CL_
from openpyxl.chart import LineChart, Reference

OUT = os.environ.get("OUT_XLSX") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "UK-Debt-Payoff-Planner.xlsx")
F = "Arial"
BLUE = Font(name=F, color="0000FF"); BOLD = Font(name=F, bold=True); NORM = Font(name=F)
H1 = Font(name=F, bold=True, size=16, color="1F4E79"); H2 = Font(name=F, bold=True, color="FFFFFF")
GREY = Font(name=F, italic=True, color="595959", size=9); SMALLF = Font(name=F, size=9); BIGF = Font(name=F, bold=True, size=13, color="1F4E79")
HFILL = PatternFill("solid", fgColor="1F4E79"); INFILL = PatternFill("solid", fgColor="FFF2CC")
OUTFILL = PatternFill("solid", fgColor="DDEBF7"); PINK = PatternFill("solid", fgColor="FFC7CE"); GREEN = PatternFill("solid", fgColor="C6EFCE")
thin = Side(style="thin", color="BFBFBF"); BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
GBP = '£#,##0.00;-£#,##0.00;-'; DATE = 'dd/mm/yyyy'
D = dt.date
UNLOCK = Protection(locked=False)
N = 10                  # debts
R1, R2 = 6, 15          # debt rows
MONTHS = 360            # 30 years
S1 = 7                  # first schedule row


def chain(tests, final):
    out = final
    for t, m in reversed(tests):
        out = f"IF({t},{m},{out})"
    return out


def blank(c):
    return f'TRIM({c}&"")=""'


def protect(ws_):
    p_ = ws_.protection
    p_.sheet = True; p_.formatColumns = False; p_.formatRows = False; p_.formatCells = False


def inp(c, fmt=None):
    c.font = BLUE; c.fill = INFILL; c.border = BOX; c.protection = UNLOCK
    if fmt:
        c.number_format = fmt


def outc(c, fmt=None):
    c.fill = OUTFILL; c.border = BOX
    if fmt:
        c.number_format = fmt


wb = Workbook()
s = wb.active; s.title = "Start Here"; s.column_dimensions["A"].width = 118
lines = [
    ("UK Debt Payoff Planner – see when you could be debt-free, and compare the snowball and avalanche methods", H1),
    ("", NORM),
    ("HOW TO USE (about 10 minutes)", BOLD),
    ("1. 'Debts': each debt's name, what you owe now, its interest rate (APR %) and the minimum monthly payment. Up to 10.", NORM),
    ("2. Same tab: the total you can pay towards debts each month, and the month you start.", NORM),
    ("3. 'Dashboard': your debt-free date and total interest with each method, side by side, and a chart.", NORM),
    ("4. 'Snowball' and 'Avalanche': every month, what you pay on each debt and what's left.", NORM),
    ("", NORM),
    ("THE TWO METHODS", BOLD),
    ("• Both pay every minimum each month, then put all the money left over on ONE debt at a time until it's cleared, then the next.", NORM),
    ("• Snowball: the smallest starting balance first. You clear whole debts sooner, which many people find keeps them going.", NORM),
    ("• Avalanche: the highest interest rate first. Usually costs less interest overall.", NORM),
    ("", NORM),
    ("GOOD TO KNOW", BOLD),
    ("• PRIORITY BILLS FIRST: keep up with rent or mortgage, council tax, energy, court fines and hire-purchase car finance before paying", BOLD),
    ("  extra on anything here. This planner is for credit cards, store cards, overdrafts, catalogues, loans and similar.", NORM),
    ("• It's a simple model: each APR is turned into a monthly rate, interest is added monthly, and rates and minimums stay as you typed them.", NORM),
    ("  Real statements will differ (daily interest, fees, 0% deals ending, minimums that fall as the balance falls). Use it as a guide.", NORM),
    ("• Printing a schedule prints the month, what you pay and what's owed on each debt.", NORM),
    ("• It isn't financial advice. If you're struggling, free, confidential debt help: MoneyHelper (moneyhelper.org.uk), StepChange,", NORM),
    ("  National Debtline or Citizens Advice. Talk to them before taking any new loan to pay off debts, or if you can't pay the minimums.", NORM),
    ("", NORM),
    ("COLOUR KEY", BOLD),
    ("Blue text on yellow = type here.   Blue-grey = worked out (locked; Review > Unprotect Sheet, no password).   Pink = something to fix.", NORM),
    ("The example debts are made up: clear them before you start (select the yellow cells and press Delete).", NORM),
    ("Don't insert, delete or cut rows. Made for desktop Microsoft Excel; no macros. Not tested in Google Sheets or Numbers.", NORM),
    ("Made with the help of AI. The month-by-month results were checked against an independent calculation.", GREY),
]
for i, (t, f) in enumerate(lines, 1):
    s.cell(row=i, column=1, value=t).font = f
s.page_setup.orientation = "portrait"; s.page_setup.fitToWidth = 1; s.page_setup.fitToHeight = 1
s.column_dimensions["B"].width = 12; s.column_dimensions["C"].width = 12
s.sheet_properties.pageSetUpPr.fitToPage = True; s.print_area = f"A1:C{len(lines)}"; s.page_setup.paperSize = 9

# Debts
Dt = wb.create_sheet("Debts")
Dt["A1"] = "Your debts"; Dt["A1"].font = H1
Dt["A2"] = "Monthly amount for debts £"; inp(Dt["C2"], GBP); Dt["C2"] = 900
Dt["D2"] = "The total you can pay towards all these debts each month (at least the minimums added up)."; Dt["D2"].font = GREY
Dt["A3"] = "First month"; inp(Dt["C3"], "mmm yyyy"); Dt["C3"] = D(2027, 1, 1)
Dt["D3"] = "Any date in the month you start."; Dt["D3"].font = GREY
hd = ["Debt", "Owed now £", "APR %", "Minimum a month £", "Notes", "Check"]
for j, (h, w) in enumerate(zip(hd, [26, 14, 10, 16, 30, 46]), 1):
    c = Dt.cell(row=5, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX; c.alignment = Alignment(wrap_text=True)
    Dt.column_dimensions[CL_(j)].width = w
dh = ["any", "moved", "check", "ok", "bal", "apr", "min", "rsnow", "raval"]
Dh = {h: CL_(8 + i) for i, h in enumerate(dh)}
for h, col in Dh.items():
    Dt[f"{col}5"] = "h: " + h; Dt[f"{col}5"].font = GREY
for r in range(R1, R2 + 1):
    g = {h: f"{c}{r}" for h, c in Dh.items()}
    Dt[g["any"]] = f'=IFERROR(IF(SUMPRODUCT(LEN(TRIM(A{r}:E{r})))>0,1,0),1)'
    Dt[g["moved"]] = "=IFERROR(IF(AND(" + ",".join(f"ROW({c}{r})=ROW(),COLUMN({c}{r})={i}" for i, c in enumerate("ABCDE", 1)) + "),0,1),1)"
    Dt[g["check"]] = "=" + chain([
        (f"SUMPRODUCT(--ISERROR(A{r}:E{r}))>0", '"ERROR VALUE IN ROW: RETYPE IT"'),
        (f'{g["moved"]}<>0', '"ROW WAS CUT OR DRAGGED: UNDO IT (CTRL+Z)"'),
        (f'{g["any"]}=0', '""'),
        (blank(f"A{r}"), '"TYPE A NAME FOR THE DEBT"'),
        (f'OR({blank(f"B{r}")},NOT(ISNUMBER(B{r})),N(B{r})<0)', '"OWED NOW: AN AMOUNT, 0 OR MORE"'),
        (f'OR({blank(f"C{r}")},NOT(ISNUMBER(C{r})),N(C{r})<0,N(C{r})>100)', '"APR %: A NUMBER FROM 0 TO 100 (E.G. 24.9)"'),
        (f'AND(N(C{r})>0,N(C{r})<1)', '"APR UNDER 1: FOR 24.9% TYPE 24.9, NOT 0.249 OR 24.9%"'),
        (f'OR({blank(f"D{r}")},NOT(ISNUMBER(D{r})),N(D{r})<0)', '"MINIMUM: AN AMOUNT, 0 OR MORE"'),
        (f'AND(N(B{r})>0,N(D{r})>0,N(D{r})<1)', '"MINIMUM UNDER £1: TYPE THE AMOUNT IN £ (E.G. 25), NOT A %"'),
    ], '"OK"')
    Dt[g["ok"]] = f'=IF({g["check"]}="OK",1,0)'
    Dt[g["bal"]] = f'=IF({g["ok"]}=1,ROUND(B{r},2),0)'
    Dt[g["apr"]] = f'=IF({g["ok"]}=1,(1+N(C{r})/100)^(1/12)-1,0)'   # monthly rate from the APR
    Dt[g["min"]] = f'=IF({g["ok"]}=1,ROUND(D{r},2),0)'
    bal_r, apr_r, ok_r = (f"${Dh[h]}${R1}:${Dh[h]}${R2}" for h in ("bal", "apr", "ok"))
    rows_ = f"ROW(${Dh['bal']}${R1}:${Dh['bal']}${R2})"
    # snowball: smallest balance first; ties by row. avalanche: highest APR first; ties by smaller balance, then row.
    Dt[g["rsnow"]] = (f'=IF({g["ok"]}=0,99,SUMPRODUCT({ok_r}*(({bal_r}<{g["bal"]})+(({bal_r}={g["bal"]})*({rows_}<ROW()))))+1)')
    Dt[g["raval"]] = (f'=IF({g["ok"]}=0,99,SUMPRODUCT({ok_r}*(({apr_r}>{g["apr"]})+(({apr_r}={g["apr"]})*({bal_r}<{g["bal"]}))'
                      f'+(({apr_r}={g["apr"]})*({bal_r}={g["bal"]})*({rows_}<ROW()))))+1)')
    Dt[f"F{r}"] = f'={g["check"]}'
    for col in "ABCDE":
        inp(Dt[f"{col}{r}"])
    Dt[f"B{r}"].number_format = GBP; Dt[f"C{r}"].number_format = "0.0#"; Dt[f"D{r}"].number_format = GBP
    outc(Dt[f"F{r}"]); Dt[f"F{r}"].font = SMALLF
    for col in Dh.values():
        Dt[f"{col}{r}"].font = GREY
Dt.column_dimensions.group(Dh["any"], Dh["raval"], hidden=True)
Dt["A16"] = "Totals"; Dt["A16"].font = BOLD
Dt["B16"] = f"=SUM({Dh['bal']}{R1}:{Dh['bal']}{R2})"; Dt["D16"] = f"=SUMPRODUCT(({Dh['bal']}{R1}:{Dh['bal']}{R2}>0)*{Dh['min']}{R1}:{Dh['min']}{R2})"
for c in ("B16", "D16"):
    outc(Dt[c], GBP); Dt[c].font = BOLD
Dt["A18"] = "CHECKS"; Dt["A18"].font = BOLD
SETOK = '$H$18'
Dt["B18"] = "=" + chain([
    ("OR(ISERROR(C2),ISERROR(C3))", '"ERROR VALUE IN C2 OR C3: RETYPE IT"'),
    (f'OR({blank("C2")},NOT(ISNUMBER(C2)),N(C2)<=0)', '"MONTHLY AMOUNT: TYPE AN AMOUNT OVER 0"'),
    (f'OR({blank("C3")},NOT(ISNUMBER(C3)),N(C3)<36526,N(C3)>73051)', '"FIRST MONTH: TYPE A DATE"'),
    (f'SUMPRODUCT(({Dh["check"]}{R1}:{Dh["check"]}{R2}<>"OK")*({Dh["check"]}{R1}:{Dh["check"]}{R2}<>""))>0', '"A DEBT ROW NEEDS FIXING (SEE ITS CHECK)"'),
    (f'SUM({Dh["ok"]}{R1}:{Dh["ok"]}{R2})=0', '"TYPE AT LEAST ONE DEBT"'),
    ('ROUND(N(C2),2)<D16', '"THE MONTHLY AMOUNT DOES NOT COVER THE MINIMUMS. IF YOU CANNOT PAY MORE, GET FREE HELP NOW: STEPCHANGE, NATIONAL DEBTLINE, CITIZENS ADVICE"'),
], '"All OK"')
Dt.merge_cells("B18:F18"); Dt["B18"].font = BOLD
Dt["H18"] = '=IF(B18="All OK",1,0)'; Dt["H18"].font = GREY
Dt.conditional_formatting.add("B18", FormulaRule(formula=['$B$18<>"All OK"'], fill=PINK))
Dt.conditional_formatting.add(f"F{R1}:F{R2}", FormulaRule(formula=[f'AND($F{R1}<>"",$F{R1}<>"OK")'], fill=PINK))
Dt["A20"] = "APR is the yearly rate on your statement (type 24.9 for 24.9%). For a 0% card, type 0, but note when the 0% ends: after that the rate rises and this plan will be out of date."
Dt["A21"] = "Priority bills first: rent or mortgage, council tax, energy, court fines and hire-purchase car finance come before paying extra here."
Dt["A21"].font = Font(name=F, bold=True, color="9C0006")
Dt["A20"].font = GREY
for rng_, f1, f2, msg in ((f"B{R1}:B{R2}", "0", "100000000", "An amount, 0 or more."), (f"C{R1}:C{R2}", "0", "100", "A rate from 0 to 100, e.g. 24.9."),
                          (f"D{R1}:D{R2}", "0", "100000000", "An amount, 0 or more."), ("C2", "0", "100000000", "An amount over 0.")):
    dv = DataValidation(type="decimal", operator="between", formula1=f1, formula2=f2, allow_blank=True, showErrorMessage=True, errorTitle="Check", error=msg)
    Dt.add_data_validation(dv); dv.add(rng_)
dvd = DataValidation(type="date", operator="between", formula1="36526", formula2="73051", allow_blank=True, showErrorMessage=True, errorTitle="Date", error="Type a date.")
Dt.add_data_validation(dvd); dvd.add("C3")
ex = [("Credit card A", 3200, 24.9, 96), ("Store card", 650, 29.9, 25), ("Car finance", 7400, 9.9, 245),
      ("Overdraft", 900, 39.9, 30), ("Credit card B", 1850, 19.9, 55), ("Catalogue", 420, 44.9, 20)]
for i, row in enumerate(ex):
    for j, v in enumerate(row):
        Dt.cell(row=R1 + i, column=1 + j).value = v
Dt.freeze_panes = "A6"
Dt.page_setup.orientation = "landscape"; Dt.page_setup.fitToWidth = 1; Dt.page_setup.fitToHeight = 1
Dt.sheet_properties.pageSetUpPr.fitToPage = True; Dt.print_area = "A1:F21"; Dt.page_setup.paperSize = 9
protect(Dt)


def schedule(name, rank_h):
    W = wb.create_sheet(name)
    W["A1"] = f"{name}: month by month"; W["A1"].font = H1
    W["A2"] = ("Smallest starting balance first." if name == "Snowball" else "Highest interest rate first.") + \
        " Each block has one column per debt, in the order on the Debts tab. Rows stop changing once everything is paid."
    W["A2"].font = GREY
    blocks = ["Owed at month end £", "Interest £", "Minimum paid £", "Extra paid £"]
    # columns: A month no, B month date, C total paid, D total owed at end, then blocks of N
    W["A5"] = "#"; W["B5"] = "Month"; W["C5"] = "Paid £"; W["D5"] = "Owed at end £"
    col0 = 5
    BC = {}
    for bi, bname in enumerate(blocks + ["after"]):
        BC[bname] = col0 + bi * N
    # row 4: block names; row 5: debt names; row 3 (hidden-ish): priority rank of each debt
    for bi, bname in enumerate(blocks):
        W.cell(row=4, column=BC[bname], value=bname).font = BOLD
    W.cell(row=4, column=BC["after"], value="After minimums £ (working)").font = GREY
    for bname in blocks + ["after"]:
        for i in range(N):
            c = W.cell(row=5, column=BC[bname] + i, value=f'=IF(Debts!${Dh["ok"]}${R1 + i}=1,Debts!$A${R1 + i}&"","Debt {i + 1}")')
            c.font = H2 if bname != "after" else GREY; c.fill = HFILL if bname != "after" else PatternFill(); c.alignment = Alignment(wrap_text=True)
            W.column_dimensions[CL_(BC[bname] + i)].width = 11
            if bname == "after":   # the working block uses the rank itself (99 = no debt)
                W.cell(row=3, column=BC[bname] + i, value=f"=Debts!${Dh[rank_h]}${R1 + i}").font = GREY
            else:
                W.cell(row=3, column=BC[bname] + i, value=f'=IF(Debts!${Dh[rank_h]}${R1 + i}=99,"",Debts!${Dh[rank_h]}${R1 + i})').font = GREY
    for j in range(1, 5):
        c = W.cell(row=5, column=j); c.font = H2; c.fill = HFILL; c.alignment = Alignment(wrap_text=True, vertical="bottom")
    W["A3"] = "priority →"; W["A3"].font = GREY
    W.column_dimensions["A"].width = 5; W.column_dimensions["B"].width = 10; W.column_dimensions["C"].width = 12; W.column_dimensions["D"].width = 14
    W.row_dimensions[5].height = 30
    A0 = BC["after"]
    aft_first, aft_last = CL_(A0), CL_(A0 + N - 1)
    CHKC = CL_(A0 + N)   # hidden: interest re-worked from last month's balances (0 = matches)
    W.cell(row=4, column=A0 + N, value="interest check (working)").font = GREY
    for i in range(N):
        W.cell(row=2, column=A0 + i, value=f"=Debts!${Dh['apr']}${R1 + i}").font = GREY   # APR per debt, for the check
    for m in range(1, MONTHS + 1):
        r = S1 + m - 1
        W[f"A{r}"] = m
        W[f"B{r}"] = f'=IF(Debts!$H$18=0,"",DATE(YEAR(Debts!$C$3),MONTH(Debts!$C$3)+{m - 1},1))'; W[f"B{r}"].number_format = "mmm yy"
        for i in range(N):
            ic, mc, xc, ec, ac = (CL_(BC[b] + i) for b in ("Interest £", "Minimum paid £", "Extra paid £", "Owed at month end £", "after"))
            prev = f"Debts!${Dh['bal']}${R1 + i}" if m == 1 else f"{ec}{r - 1}"
            W[f"{ic}{r}"] = f"=IF(Debts!{SETOK}=0,0,ROUND({prev}*Debts!${Dh['apr']}${R1 + i},2))"
            W[f"{mc}{r}"] = f"=IF(Debts!{SETOK}=0,0,MIN(Debts!${Dh['min']}${R1 + i},{prev}+{ic}{r}))"
            W[f"{ac}{r}"] = f"={prev}+{ic}{r}-{mc}{r}"
            W[f"{xc}{r}"] = (f"=MAX(0,MIN({ac}{r},$C{r}-SUM(${CL_(BC['Minimum paid £'])}{r}:${CL_(BC['Minimum paid £'] + N - 1)}{r})"
                             f"-SUMIF(${aft_first}$3:${aft_last}$3,\"<\"&{ac}$3,${aft_first}{r}:${aft_last}{r})))")
            W[f"{ec}{r}"] = f"=ROUND({ac}{r}-{xc}{r},2)"
        prevtot = f"Debts!$B$16" if m == 1 else f"D{r - 1}"
        # money available this month: the monthly amount while anything is owed (capped at what's owed + interest)
        intsum = f"SUM({CL_(BC['Interest £'])}{r}:{CL_(BC['Interest £'] + N - 1)}{r})"
        W[f"C{r}"] = f"=IF(Debts!{SETOK}=0,0,MIN(ROUND(Debts!$C$2,2),{prevtot}+{intsum}))"
        W[f"D{r}"] = f"=SUM({CL_(BC['Owed at month end £'])}{r}:{CL_(BC['Owed at month end £'] + N - 1)}{r})"
        if m == 1:
            W[f"{CHKC}{r}"] = 0
        else:
            W[f"{CHKC}{r}"] = (f"=IF(Debts!{SETOK}=0,0,ROUND({intsum}-SUMPRODUCT(ROUND({CL_(BC['Owed at month end £'])}{r - 1}:"
                               f"{CL_(BC['Owed at month end £'] + N - 1)}{r - 1}*${aft_first}$2:${aft_last}$2,2)),2))")
        W[f"{CHKC}{r}"].font = GREY
        for j in range(3, A0 + N):
            W.cell(row=r, column=j).number_format = GBP
    last = S1 + MONTHS - 1
    W.freeze_panes = f"E{S1}"
    W.column_dimensions.group(CL_(A0), CL_(A0 + N), hidden=True)
    W.page_setup.orientation = "landscape"; W.page_setup.fitToWidth = 1; W.page_setup.fitToHeight = 0
    W.sheet_properties.pageSetUpPr.fitToPage = True; W.print_title_rows = "4:5"; W.print_area = f"A1:{CL_(BC['Owed at month end £'] + N - 1)}{last}"; W.page_setup.paperSize = 9
    protect(W)
    return W, BC, last


SW, SBC, LAST = schedule("Snowball", "rsnow")
AW, ABC, _ = schedule("Avalanche", "raval")

# Dashboard
Db = wb.create_sheet("Dashboard", 1)
Db["A1"] = "Debt payoff dashboard"; Db["A1"].font = H1
Db["A2"] = '=IF(Debts!$H$18=1,"Paying "&TEXT(Debts!C2,"£#,##0.00")&" a month towards "&TEXT(Debts!B16,"£#,##0.00")&" of debt, from "&TEXT(Debts!C3,"mmmm yyyy")&"."&IF(Debts!C3<TODAY()-31,"  Note: that month is in the past, so \'Owed now\' should be what you owed then.",""),"FIX THE DEBTS TAB FIRST: "&Debts!B18)'
Db["A2"].font = BOLD
for col, w in zip("ABCDEF", [34, 18, 18, 3, 26, 12]):
    Db.column_dimensions[col].width = w
for j, h in enumerate(["", "Snowball", "Avalanche"]):
    c = Db.cell(row=4, column=1 + j, value=h or None)
    if h:
        c.font = H2; c.fill = HFILL; c.border = BOX
ENDC = lambda BC: CL_(BC["Owed at month end £"])


def summary(sheet, BC):
    dcol = f"{sheet}!$D${S1}:$D${LAST}"
    months = f'IF(Debts!$H$18=0,"",IF({sheet}!$D${LAST}>=0.005,"",COUNTIF({dcol},">=0.005")+1))'
    return months, dcol


rows_ = [("Months to debt-free", "months"), ("Debt-free in", "date"), ("Total interest £", "int"), ("Total paid £", "paid")]
for k, (lab, key) in enumerate(rows_):
    r = 5 + k
    Db[f"A{r}"] = lab
    for j, (sheet, BC) in enumerate((("Snowball", SBC), ("Avalanche", ABC))):
        col = "B" if j == 0 else "C"
        months, dcol = summary(sheet, BC)
        icols = f"{sheet}!${CL_(BC['Interest £'])}${S1}:${CL_(BC['Interest £'] + N - 1)}${LAST}"
        if key == "months":
            f_ = f'=IF(Debts!$H$18=0,"-",IF(Debts!$B$16<0.005,0,IF({sheet}!$D${LAST}>=0.005,"Over 30 years",COUNTIF({dcol},">=0.005")+1)))'
        elif key == "date":
            f_ = f'=IF(ISNUMBER({col}5),IF({col}5=0,"Nothing owed",DATE(YEAR(Debts!$C$3),MONTH(Debts!$C$3)+{col}5-1,1)),"-")'
        elif key == "int":
            f_ = f'=IF(Debts!$H$18=0,"-",IF({col}5="Over 30 years","Not cleared",SUM({icols})))'
        else:
            f_ = f'=IF(Debts!$H$18=0,"-",IF({col}5="Over 30 years","Not cleared",SUM({sheet}!$C${S1}:$C${LAST})))'
        c = Db[f"{col}{r}"]; c.value = f_; outc(c); c.font = BOLD
        c.number_format = {"months": "0", "date": "mmmm yyyy", "int": GBP, "paid": GBP}[key]
    Db[f"A{r}"].border = BOX
Db["A10"] = ('=IF(Debts!$H$18=0,"",IF(AND(ISNUMBER(B7),ISNUMBER(C7)),IF(ABS(B7-C7)<0.005,"Both methods cost the same interest here.",'
             'IF(C7<B7,"Avalanche saves "&TEXT(B7-C7,"£#,##0.00")&" in interest","Snowball saves "&TEXT(C7-B7,"£#,##0.00")&" in interest")'
             '&IF(AND(ISNUMBER(B5),ISNUMBER(C5)),IF(B5=C5,", and both finish in the same month.",IF(C5<B5,", and finishes "&(B5-C5)&" month(s) sooner.",", but finishes "&(C5-B5)&" month(s) later.")),".")),""))')
Db["A10"].font = BIGF
undercov = f'SUMPRODUCT((Debts!${Dh["bal"]}${R1}:${Dh["bal"]}${R2}>0)*(Debts!${Dh["min"]}${R1}:${Dh["min"]}${R2}<ROUND(Debts!${Dh["bal"]}${R1}:${Dh["bal"]}${R2}*Debts!${Dh["apr"]}${R1}:${Dh["apr"]}${R2},2)))'
Db["A11"] = ('=IF(OR(B5="Over 30 years",C5="Over 30 years"),"At this monthly amount the debts aren\'t cleared within 30 years: the interest is eating most or all of the payments, so the totals can\'t be worked out. Get free debt advice (see Start Here).",'
             f'IF(AND(Debts!$H$18=1,{undercov}>0),"Note: on "&{undercov}&" debt(s) the minimum is less than a month\'s interest, so the minimum alone would never clear it. Check the minimum on your statement.",""))')
Db["A11"].font = BOLD
Db.conditional_formatting.add("A11", FormulaRule(formula=['$A$11<>""'], fill=PINK))
# per debt payoff
Db["A13"] = "When each debt is paid off"; Db["A13"].font = BOLD
for j, h in enumerate(["Debt", "Snowball", "Avalanche"]):
    c = Db.cell(row=14, column=1 + j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
for i in range(N):
    r = 15 + i
    Db[f"A{r}"] = f'=IF(Debts!${Dh["ok"]}${R1 + i}=1,Debts!$A${R1 + i}&"","")'
    for col, sheet, BC in (("B", "Snowball", SBC), ("C", "Avalanche", ABC)):
        ec = CL_(BC["Owed at month end £"] + i)
        rng = f"{sheet}!${ec}${S1}:${ec}${LAST}"
        Db[f"{col}{r}"] = (f'=IF(OR($A{r}="",Debts!$H$18=0),"",IF({sheet}!${ec}${LAST}>=0.005,"Over 30 years",'
                           f'DATE(YEAR(Debts!$C$3),MONTH(Debts!$C$3)+COUNTIF({rng},">=0.005"),1)))')
        Db[f"{col}{r}"].number_format = "mmm yyyy"
    for col in "ABC":
        Db[f"{col}{r}"].border = BOX
    for col in "BC":
        Db[f"{col}{r}"].fill = OUTFILL
Db["A26"] = "A debt with nothing owed shows its first month. Debts are cleared in order of priority, but a debt with a high minimum can finish first anyway."
Db["A26"].font = GREY
# chart data (hidden columns H:J): 41 points, spaced to cover the longer payoff (up to 360 months)
Db["H3"] = '=IF(AND(ISNUMBER(B5),ISNUMBER(C5)),MAX(1,ROUNDUP(MAX(B5,C5)/40,0)),9)'
Db["H4"] = "Month"; Db["I4"] = "Snowball"; Db["J4"] = "Avalanche"
for k in range(0, 41):
    r = 5 + k
    Db[f"H{r}"] = f"={k}*$H$3"
    if k == 0:
        Db[f"I{r}"] = "=Debts!$B$16"; Db[f"J{r}"] = "=Debts!$B$16"
    else:
        Db[f"I{r}"] = f"=INDEX(Snowball!$D${S1}:$D${LAST},H{r})"; Db[f"J{r}"] = f"=INDEX(Avalanche!$D${S1}:$D${LAST},H{r})"
for col in "HIJ":
    Db.column_dimensions[col].hidden = True
lc = LineChart(); lc.title = "Total owed over time"; lc.height = 8; lc.width = 17
lc.visible_cells_only = False   # the chart data sits in hidden columns
lc.add_data(Reference(Db, min_col=9, min_row=4, max_row=5 + 40), titles_from_data=True)
lc.add_data(Reference(Db, min_col=10, min_row=4, max_row=5 + 40), titles_from_data=True)
lc.set_categories(Reference(Db, min_col=8, min_row=5, max_row=5 + 40))
lc.y_axis.numFmt = '£#,##0'; lc.x_axis.title = "Months from the start"
for k_, se in enumerate(lc.series):
    se.smooth = False
    se.graphicalProperties.line.width = 38100 if k_ == 0 else 19050   # snowball thicker, so both lines show when they overlap
    se.graphicalProperties.line.solidFill = "4472C4" if k_ == 0 else "C00000"
lc.roundedCorners = False; lc.legend.position = "b"; lc.legend.overlay = False; lc.title.overlay = False; lc.x_axis.title.overlay = False
lc.x_axis.delete = False; lc.y_axis.delete = False
Db.add_chart(lc, "A33")
CK = 29
def intchk(sh, BC):
    c = CL_(BC["after"] + N)
    return f"SUMPRODUCT(ABS({sh}!${c}${S1}:${c}${LAST}))>0"
def balchk(sh, BC):
    ints = f"SUM({sh}!${CL_(BC['Interest £'])}${S1}:${CL_(BC['Interest £'] + N - 1)}${LAST})"
    return f"ABS(Debts!$B$16+{ints}-SUM({sh}!$C${S1}:$C${LAST})-{sh}!$D${LAST})>0.005+1E-12*ABS({ints})"
Db[f"A{CK}"] = "CHECKS"; Db[f"A{CK}"].font = BOLD
Db[f"K{CK}"] = ('=IF(Debts!$B$18<>"All OK","Debts tab: "&Debts!$B$18&" ","")'
                f'&IF(ROWS(Debts!$A$1:$A${R2})<>{R2},"Rows were inserted or deleted on Debts: undo it (Ctrl+Z). ","")'
                f'&IF(COUNT(Debts!${Dh["any"]}${R1}:${Dh["any"]}${R2})<>{N},"A debt row has lost its formulas: undo it or get a fresh copy. ","")'
                f'&IF(OR(COUNT(Snowball!$D${S1}:$D${LAST})<>{MONTHS},COUNT(Avalanche!$D${S1}:$D${LAST})<>{MONTHS}),"A month row has lost its formulas: get a fresh copy. ","")'
                f'&IF(AND(Debts!$H$18=1,OR({balchk("Snowball", SBC)},{balchk("Avalanche", ABC)},{intchk("Snowball", SBC)},{intchk("Avalanche", ABC)})),'
                '"Totals don\'t add up (a worked-out cell was typed over?): get a fresh copy. ","")')
Db.merge_cells(f"B{CK}:F{CK + 1}")
Db[f"B{CK}"] = f'=IF(ISERROR(K{CK}),"A ROW WAS DELETED OR A FORMULA BROKE: UNDO IT (CTRL+Z) OR GET A FRESH COPY",IF(K{CK}="","All OK",TRIM(K{CK})))'
Db[f"B{CK}"].font = BOLD; Db[f"B{CK}"].alignment = Alignment(wrap_text=True, vertical="top"); Db[f"B{CK}"].border = BOX
Db.conditional_formatting.add(f"B{CK}", FormulaRule(formula=[f'$B${CK}<>"All OK"'], fill=PINK))
Db[f"A{CK + 2}"] = "A simple monthly model, not financial advice. Free debt help: moneyhelper.org.uk, StepChange, National Debtline, Citizens Advice."
Db[f"A{CK + 2}"].font = GREY
Db.column_dimensions["K"].hidden = True; Db[f"K{CK}"].font = GREY
Db.page_setup.orientation = "landscape"; Db.page_setup.fitToWidth = 1; Db.page_setup.fitToHeight = 1
Db.sheet_properties.pageSetUpPr.fitToPage = True; Db.print_area = f"A1:F{CK + 20}"; Db.page_setup.paperSize = 9
protect(Db)

order = ["Start Here", "Dashboard", "Debts", "Snowball", "Avalanche"]
wb._sheets = [wb[n] for n in order]
wb.active = 0
wb.save(OUT)
print("saved", OUT)
