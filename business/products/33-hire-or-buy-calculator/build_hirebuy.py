"""Build product 33: Hire or Buy? Tool & Plant Calculator (UK trades).
Run: python3 build_hirebuy.py -> Hire-or-Buy-Tool-and-Plant-Calculator.xlsx, then recalc with the xlsx skill's recalc.py.
For each item: yearly cost of hiring (days x day rate + delivery per hire) vs yearly cost of owning (loss in value spread over
the years you keep it + yearly running costs + optional cost of the money tied up), the difference, and the break-even number
of hire days a year. Before tax; no tax or legal rules are worked out."""
import os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
from openpyxl.utils import get_column_letter as CL_

OUT = os.environ.get("OUT_XLSX") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "Hire-or-Buy-Tool-and-Plant-Calculator.xlsx")
F = "Arial"
BLUE = Font(name=F, color="0000FF"); BOLD = Font(name=F, bold=True); NORM = Font(name=F)
H1 = Font(name=F, bold=True, size=16, color="1F3864"); H2 = Font(name=F, bold=True, color="FFFFFF")
GREY = Font(name=F, italic=True, color="595959", size=9); SMALLF = Font(name=F, size=9)
HFILL = PatternFill("solid", fgColor="1F3864"); INFILL = PatternFill("solid", fgColor="FFF2CC")
OUTFILL = PatternFill("solid", fgColor="E2EFDA"); PINK = PatternFill("solid", fgColor="FFC7CE")
AMBER = PatternFill("solid", fgColor="FFE699")
thin = Side(style="thin", color="BFBFBF"); BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
GBP = '£#,##0.00;-£#,##0.00;-'; GBP0 = '£#,##0;-£#,##0;-'; PCT = '0.0%'
R1, R2 = 6, 35            # items (30)
RATE = "Settings!$E$5"


def key(x):
    return f'IF(ISERROR({x}),"",UPPER(TRIM(SUBSTITUTE({x}&"","\u00a0"," "))))'


def esc(k):
    return f'SUBSTITUTE(SUBSTITUTE(SUBSTITUTE({k},"~","~~"),"*","~*"),"?","~?")'


def chain(tests, final):
    out = final
    for t, m in reversed(tests):
        out = f"IF({t},{m},{out})"
    return out


def blank(c):
    return f'TRIM({c}&"")=""'


def bad(c, lo, hi):
    """typed but not a number in [lo, hi]"""
    return f'AND(TRIM({c}&"")<>"",OR(NOT(ISNUMBER({c})),N({c})<{lo},N({c})>{hi}))'


wb = Workbook()
s = wb.active; s.title = "Start Here"; s.column_dimensions["A"].width = 120
lines = [
    ("Hire or Buy? Tool & Plant Calculator – is it cheaper to keep hiring it or to buy one?", H1),
    ("For scaffold towers, access kit, mixers, nail guns, diggers: anything you hire more than now and then.", NORM),
    ("", NORM),
    ("HOW TO USE", BOLD),
    ("1. 'Settings': your business name, and (optional) the yearly interest you pay, or could earn, on money: the cost of the", NORM),
    ("   money tied up in kit you buy. Leave it at 0% to ignore it. One item on finance? Type its APR in that item's row (not", NORM),
    ("   the 'flat rate' some finance quotes show, which looks about half as much).", NORM),
    ("2. 'Items': one row per thing. Hire side: the day rate, delivery and collection per hire, days per hire and hires a year.", NORM),
    ("   Buy side: the price, how many years you'd keep it, what you'd sell it for at the end, and yearly running costs if you", NORM),
    ("   own it (servicing, inspections, repairs, insurance, storage, fuel the hire price included).", NORM),
    ("   Hired by the week or weekend? Type that price ÷ the days. Include any damage waiver or hire insurance in the day rate.", NORM),
    ("   Keeping it under a year? Type 1 and the price you'd sell it for after that year.", NORM),
    ("3. 'Dashboard': each item's yearly cost both ways, which is cheaper and by how much, the break-even hire days a year, the", NORM),
    ("   saving a year from buying the items where that's cheaper, the money needed to buy them, and a CHECKS box.", NORM),
    ("Use the empty rows; don't insert or delete rows on any tab. To empty a row, select its yellow cells and press Delete.", NORM),
    ("Use the same VAT basis everywhere: prices without VAT if you're VAT registered, with VAT if you're not.", NORM),
    ("", NORM),
    ("COLOUR KEY", BOLD),
    ("Blue text on yellow = type here.   Green = worked out.   Pink = needs fixing (left out until it's fixed).   Amber = close call.", NORM),
    ("The example rows and prices are made up: clear their yellow cells (select, press Delete) and use your own quotes.", NORM),
    ("", NORM),
    ("HOW IT WORKS IT OUT (all figures per year, before tax)", BOLD),
    ("• Hiring: hires a year × (days per hire × day rate + delivery and collection per hire).", NORM),
    ("• Owning: (price − what you'd sell it for) ÷ years you keep it, + yearly running costs, + interest on the money tied up", NORM),
    ("  (an estimate: rate × the average of the price and the end value, not your actual loan interest).", NORM),
    ("  Hiring includes nothing for your time collecting and returning it.", NORM),
    ("• Break-even: the hire days a year at which both cost the same, if you keep hiring for the same number of days each time.", NORM),
    ("  Hire more days than that and buying is cheaper.", NORM),
    ("• 'Close call' = within 10% of each other: then the things the sums leave out matter more.", NORM),
    ("", NORM),
    ("WHAT THE SUMS LEAVE OUT", BOLD),
    ("• Tax: hire is a business expense; bought kit usually gets tax relief too, but at different times. Not worked out here:", NORM),
    ("  ask your accountant. This is not tax or financial advice.", NORM),
    ("• Owning means you're responsible for keeping it safe and inspected: e.g. towers and other access kit (Work at Height", NORM),
    ("  Regulations 2005) and lifting equipment (LOLER), and all work equipment (PUWER): see HSE guidance. Put the cost of", NORM),
    ("  inspections in running costs. Hiring doesn't remove your own duties as the user (e.g. checks after putting it up).", NORM),
    ("• Theft, breakdowns and downtime, storage space, newer models, and having it on the day you need it.", NORM),
    ("", NORM),
    ("• Made for desktop Microsoft Excel. Uses only long-standing functions and no macros. Not tested in Google Sheets or Numbers.", NORM),
    ("Made with the help of AI. The formulas were checked against worked examples.", GREY),
]
for i, (t, f) in enumerate(lines, 1):
    s.cell(row=i, column=1, value=t).font = f
s.page_setup.orientation = "portrait"; s.page_setup.fitToWidth = 1; s.page_setup.fitToHeight = 1
s.sheet_properties.pageSetUpPr.fitToPage = True
s.print_area = f"A1:A{len(lines)}"

# Settings
S = wb.create_sheet("Settings")
S.column_dimensions["A"].width = 34; S.column_dimensions["B"].width = 20; S.column_dimensions["C"].width = 62
S["A1"] = "Settings"; S["A1"].font = H1
S["A4"] = "Business name"; S["B4"] = "Example Roofing"
S["A5"] = "Cost of money (yearly interest %)"; S["B5"] = 0
S["C5"] = "Optional. 0% ignores it. E.g. your loan or overdraft rate, or what the cash could earn."
S["E3"] = "Used (hidden)"; S["E3"].font = GREY; S.column_dimensions["E"].hidden = True
S["E5"] = '=IF(ISERROR(B5),0,IF(AND(ISNUMBER(B5),B5>=0,B5<=0.3),B5,0))'; S["E5"].number_format = PCT
for c in ("B4", "B5"):
    S[c].font = BLUE; S[c].fill = INFILL; S[c].border = BOX
S["B5"].number_format = PCT; S["C5"].font = GREY; S["E5"].font = GREY
S["A7"] = "CHECKS"; S["A7"].font = BOLD
S["B7"] = "=" + chain([("ISERROR(B5)", '"ERROR VALUE: RETYPE IT"'),
                       (bad("B5", 0, 0.3), '"COST OF MONEY: 0% TO 30%"')], '"All OK"')
S["B7"].font = BOLD
S.conditional_formatting.add("B7", FormulaRule(formula=['$B$7<>"All OK"'], fill=PINK))
dv = DataValidation(type="decimal", operator="between", formula1="0", formula2="0.3", allow_blank=True,
                    showErrorMessage=True, errorTitle="Rate", error="0% to 30%.")
S.add_data_validation(dv); dv.add("B5")
S.print_area = "A1:C7"

# Items
It = wb.create_sheet("Items"); IN = "Items"
hd = ["Item", "Hire: day\nrate £", "Hire: delivery &\ncollection £\nper hire", "Hire: days\nper hire", "Hires a\nyear",
      "Buy: price £", "Years you'd\nkeep it", "Sell it for at\nthe end £", "Running costs\nif owned £\na year",
      "Interest %\n(only if\ndifferent)", "Notes",
      "Hire days\na year", "Hiring £\na year", "Owning £\na year", "Cheaper", "Break-even\nhire days\na year", "Check"]
wd = [26, 10, 13, 9, 8, 11, 9, 12, 13, 10, 18, 9, 11, 11, 34, 10, 30]
for j, (h, w) in enumerate(zip(hd, wd), 1):
    c = It.cell(row=5, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
    c.alignment = Alignment(wrap_text=True, vertical="center"); It.column_dimensions[c.column_letter].width = w
It.row_dimensions[5].height = 58
It["A1"] = "Items: hire or buy?"; It["A1"].font = H1
It["A2"] = '="All costs per year, before tax. Cost of money used: "&TEXT(Settings!$E$5,"0.0%")&" unless an item has its own rate."'
It["A2"].font = GREY
help_ = ["any", "name key", "check", "ok", "days", "hire", "own", "rate", "perday", "be", "verdict", "close", "price", "typed over"]
H = {h: CL_(19 + i) for i, h in enumerate(help_)}
for h, col in H.items():
    It[f"{col}5"] = "h: " + h; It[f"{col}5"].font = GREY


def ir(h):
    col = H.get(h, h)
    return f"{IN}!${col}${R1}:${col}${R2}"


for r in range(R1, R2 + 1):
    g = {h: f"{c}{r}" for h, c in H.items()}
    It[g["any"]] = f'=IFERROR(IF(SUMPRODUCT(LEN(TRIM(A{r}:K{r})))>0,1,0),1)'
    It[g["name key"]] = "=" + key(f"A{r}")
    It[g["check"]] = "=" + chain([
        (f"SUMPRODUCT(--ISERROR(A{r}:K{r}))>0", '"ERROR VALUE IN ROW: RETYPE IT"'),
        (f'{g["any"]}=0', '""'),
        (f'{g["name key"]}=""', '"NO NAME"'),
        (f'SUMPRODUCT(--({ir("name key")}={g["name key"]}))>1', '"SAME NAME TWICE"'),
        (blank(f"B{r}"), '"TYPE THE HIRE DAY RATE"'),
        (bad(f"B{r}", 0, 1000000), '"DAY RATE: A NUMBER, 0 OR MORE"'),
        (bad(f"C{r}", 0, 1000000), '"DELIVERY: A NUMBER, 0 OR MORE (OR EMPTY)"'),
        (blank(f"D{r}"), '"TYPE THE DAYS PER HIRE"'),
        (bad(f"D{r}", 0.5, 366), '"DAYS PER HIRE: 0.5 TO 366"'),
        (blank(f"E{r}"), '"TYPE THE HIRES A YEAR (0 IF NONE)"'),
        (bad(f"E{r}", 0, 366), '"HIRES A YEAR: 0 TO 366"'),
        (f'N(D{r})*N(E{r})>366', '"MORE THAN 366 HIRE DAYS A YEAR"'),
        (blank(f"F{r}"), '"TYPE THE PRICE TO BUY"'),
        (bad(f"F{r}", 0, 100000000), '"PRICE: A NUMBER, 0 OR MORE"'),
        (blank(f"G{r}"), '"TYPE THE YEARS YOU\'D KEEP IT"'),
        (bad(f"G{r}", 1, 50), '"YEARS: 1 TO 50 (UNDER A YEAR: TYPE 1)"'),
        (bad(f"H{r}", 0, 100000000), '"END VALUE: A NUMBER, 0 OR MORE (OR EMPTY)"'),
        (f"N(H{r})>N(F{r})", '"END VALUE IS MORE THAN THE PRICE"'),
        (bad(f"I{r}", 0, 100000000), '"RUNNING COSTS: A NUMBER, 0 OR MORE (OR EMPTY)"'),
        (bad(f"J{r}", 0, 0.3), '"INTEREST: 0% TO 30% (TYPE 6% NOT 6), OR EMPTY"'),
        (f'N(B{r})+N(C{r})=0', '"HIRE COSTS NOTHING? CHECK THE DAY RATE"'),
    ], '"OK"')
    ok = g["ok"]
    It[ok] = f'=IF({g["check"]}="OK",1,0)'
    It[g["days"]] = f'=IF({ok}<>1,0,N(D{r})*N(E{r}))'
    It[g["hire"]] = f'=IF({ok}<>1,0,ROUND(N(E{r})*(N(D{r})*N(B{r})+N(C{r})),2))'
    It[g["rate"]] = f'=IF({ok}<>1,0,IF(TRIM(J{r}&"")="",{RATE},N(J{r})))'
    It[g["own"]] = (f'=IF({ok}<>1,0,ROUND((N(F{r})-N(H{r}))/N(G{r})+N(I{r})+{g["rate"]}*(N(F{r})+N(H{r}))/2,2))')
    It[g["price"]] = f'=IF({ok}<>1,0,N(F{r}))'
    It[g["perday"]] = f'=IF({ok}<>1,0,N(B{r})+N(C{r})/N(D{r}))'
    It[g["be"]] = f'=IF(OR({ok}<>1,{g["perday"]}<=0),0,ROUND({g["own"]}/{g["perday"]},1))'
    It[g["close"]] = f'=IF({ok}<>1,0,IF(ABS({g["hire"]}-{g["own"]})<=0.1*MAX({g["hire"]},{g["own"]}),1,0))'
    diff = f'TEXT(ABS({g["hire"]}-{g["own"]}),"£#,##0")'
    It[g["verdict"]] = "=" + chain([
        (f'{ok}<>1', '""'),
        (f'ABS({g["hire"]}-{g["own"]})<1', '"About the same either way"'),
        (f'{g["own"]}<{g["hire"]}', f'"BUY: about "&{diff}&" a year cheaper"&IF({g["close"]}=1," (close call)","")'),
    ], f'"HIRE: about "&{diff}&" a year cheaper"&IF({g["close"]}=1," (close call)","")')
    It[f"L{r}"] = f'=IF({ok}<>1,"",{g["days"]})'
    It[f"M{r}"] = f'=IF({ok}<>1,"",{g["hire"]})'
    It[f"N{r}"] = f'=IF({ok}<>1,"",{g["own"]})'
    It[f"O{r}"] = f'={g["verdict"]}'
    It[f"P{r}"] = f'=IF({ok}<>1,"",{g["be"]})'
    It[f"Q{r}"] = f'={g["check"]}'
    It[g["typed over"]] = (f'=IFERROR(IF(OR(Q{r}<>{g["check"]},O{r}<>{g["verdict"]}),1,IF({ok}<>1,IF(L{r}&M{r}&N{r}&P{r}<>"",1,0),IF(OR(N(L{r})<>{g["days"]},'
                           f'N(M{r})<>{g["hire"]},N(N{r})<>{g["own"]},N(P{r})<>{g["be"]}),1,0))),1)')
    for col in "ABCDEFGHIJK":
        c = It[f"{col}{r}"]; c.font = BLUE; c.fill = INFILL; c.border = BOX
    for col in "LMNOPQ":
        c = It[f"{col}{r}"]; c.fill = OUTFILL; c.border = BOX
    for col in "BCFHIMN":
        It[f"{col}{r}"].number_format = GBP
    It[f"J{r}"].number_format = PCT
    It[f"P{r}"].number_format = '0.0'
    It[f"L{r}"].number_format = '0.#'
    It[f"O{r}"].alignment = Alignment(wrap_text=True, vertical="top")
    for col in H.values():
        It[f"{col}{r}"].font = GREY
It.column_dimensions.group(H["any"], H[help_[-1]], hidden=True)
It.freeze_panes = "B6"
It.conditional_formatting.add(f"Q{R1}:Q{R2}", FormulaRule(formula=[f'AND($Q{R1}<>"",$Q{R1}<>"OK")'], fill=PINK))
It.conditional_formatting.add(f"O{R1}:O{R2}", FormulaRule(formula=[f'ISNUMBER(SEARCH("close call",$O{R1}))'], fill=AMBER))
for rng_, lo, hi, msg in ((f"B{R1}:C{R2}", "0", "1000000", "An amount, 0 or more."), (f"D{R1}:D{R2}", "0.5", "366", "0.5 to 366 days."), (f"E{R1}:E{R2}", "0", "366", "0 to 366."),
                          (f"F{R1}:F{R2}", "0", "100000000", "An amount, 0 or more."), (f"G{R1}:G{R2}", "1", "50", "1 to 50 years."),
                          (f"H{R1}:I{R2}", "0", "100000000", "An amount, 0 or more."), (f"J{R1}:J{R2}", "0", "0.3", "0% to 30%.")):
    dv = DataValidation(type="decimal", operator="between", formula1=lo, formula2=hi, allow_blank=True,
                        showErrorMessage=True, errorTitle="Check", error=msg)
    It.add_data_validation(dv); dv.add(rng_)
ex = [("Scaffold tower (example)", 45, 30, 3, 10, 1800, 8, 300, 120, None, "Made-up prices"),
      ("Mini digger (example)", 110, 90, 2, 4, 14000, 10, 5000, 900, 0.06, "On finance at 6%"),
      ("Roofing nail gun (example)", 25, None, 5, 6, 450, 4, 50, 40, None, ""),
      ("Cement mixer (example)", 18, 20, 5, 5, 400, 5, 40, 30, None, "")]
for i, row in enumerate(ex):
    for j, v in enumerate(row):
        if v not in (None, ""):
            It.cell(row=R1 + i, column=j + 1, value=v)
It.print_area = f"A1:Q{R2}"
It.page_setup.orientation = "landscape"; It.page_setup.fitToWidth = 1; It.page_setup.fitToHeight = 0
It.sheet_properties.pageSetUpPr.fitToPage = True; It.print_title_rows = "5:5"

# Dashboard
Db = wb.create_sheet("Dashboard", 1)
for col, w in zip("ABCDEFG", [28, 12, 13, 13, 40, 13, 3]):
    Db.column_dimensions[col].width = w
Db["A1"] = '="Hire or Buy?"&IF(ISERROR(Settings!B4),"",IF(TRIM(Settings!B4&"")="",""," - "&TRIM(Settings!B4&"")))'
Db["A1"].font = H1
Db["A2"] = '="Per year, before tax. Cost of money: "&TEXT(Settings!$E$5,"0.0%")&" unless an item has its own rate. Prices as you typed them."'
Db["A2"].font = GREY
for j, h in enumerate(["Item", "Hire days\na year", "Hiring £\na year", "Owning £\na year", "Cheaper", "Break-even\nhire days"], 1):
    c = Db.cell(row=4, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
    c.alignment = Alignment(wrap_text=True, vertical="center")
Db.row_dimensions[4].height = 30
NR = R2 - R1 + 1
for k in range(1, NR + 1):
    r = 4 + k
    for j, col in enumerate(["A", "L", "M", "N", "O", "P"], 1):
        c = Db.cell(row=r, column=j)
        c.value = f'=IFERROR(IF(INDEX({ir("ok")},{k})<>1,"",INDEX({IN}!${col}${R1}:${col}${R2},{k})),"")'
        c.border = BOX; c.font = SMALLF
        if j in (3, 4):
            c.number_format = GBP0
        if j == 6:
            c.number_format = '0.0'
        if j == 2:
            c.number_format = '0.#'
for k in range(1, NR + 1):
    r = 4 + k
    exp = [f'IFERROR(IF(INDEX({ir("ok")},{k})<>1,"",INDEX({IN}!${col}${R1}:${col}${R2},{k})),"")' for col in ["A", "L", "M", "N", "O", "P"]]
    Db[f"I{r}"] = "=IFERROR(IF(OR(" + ",".join(f'{CL_(j)}{r}&""<>{e}&""' for j, e in enumerate(exp, 1)) + "),1,0),1)"
    Db[f"I{r}"].font = GREY
Db.conditional_formatting.add(f"E5:E{4 + NR}", FormulaRule(formula=['ISNUMBER(SEARCH("close call",$E5))'], fill=AMBER))
TR = 5 + NR
Db[f"A{TR}"] = "Saving a year if you buy where buying is cheaper (close calls included)"; Db[f"A{TR}"].font = BOLD
SAVE = f'SUMPRODUCT(({ir("ok")}=1)*({ir("hire")}-{ir("own")}>=1)*({ir("hire")}-{ir("own")}))'
Db[f"D{TR}"] = "=" + SAVE
Db[f"A{TR + 1}"] = "Money needed to buy those items"
Db[f"D{TR + 1}"] = f'=SUMPRODUCT(({ir("ok")}=1)*({ir("hire")}-{ir("own")}>=1)*{ir("price")})'
for rr in (TR, TR + 1):
    Db[f"D{rr}"].number_format = GBP0; Db[f"D{rr}"].fill = OUTFILL; Db[f"D{rr}"].border = BOX
Db[f"D{TR}"].font = BOLD
Db[f"A{TR + 2}"] = "Before tax, and only as good as the prices and usage you typed. Not tax or financial advice."
Db[f"A{TR + 2}"].font = GREY
CK = TR + 4
Db[f"H{CK}"] = ('=IF(Settings!B7<>"All OK","Settings: "&Settings!B7&" ","")'
                f'&IF(COUNTIF({IN}!$Q${R1}:$Q${R2},"?*")-COUNTIF({IN}!$Q${R1}:$Q${R2},"OK")>0,'
                f'(COUNTIF({IN}!$Q${R1}:$Q${R2},"?*")-COUNTIF({IN}!$Q${R1}:$Q${R2},"OK"))&" Items row(s) need fixing (left out): see the Check column. ","")'
                f'&IF(ROWS({IN}!$A$1:$A${R2})<>{R2},"Rows were inserted or deleted on Items: undo it (Ctrl+Z). To empty a row, select its yellow cells and press Delete. ","")'
                f'&IF(ROWS(Dashboard!$A$1:$A${4 + NR})<>{4 + NR},"Rows were deleted or inserted on the Dashboard: undo it (Ctrl+Z). ","")'
                f'&IF(SUM({ir("typed over")})>0,"A green (worked-out) cell on Items has been typed over: copy the formula back from the row above. ","")'
                f'&IF(IFERROR(OR(SUM(I5:I{4 + NR})>0,D{TR}<>{SAVE},D{TR + 1}<>SUMPRODUCT(({ir("ok")}=1)*({ir("hire")}-{ir("own")}>=1)*{ir("price")})),TRUE),'
                f'"A Dashboard figure has been typed over: undo it (Ctrl+Z). ","")'
                f'&IF(IFERROR(Settings!E5<>IF(AND(ISNUMBER(Settings!B5),Settings!B5>=0,Settings!B5<=0.3),Settings!B5,0),TRUE),"Settings: a hidden cell has been changed: use B5. ","")'
                f'&IF(COUNTA({IN}!$A${R2 + 1}:$K$1048576)>0,"Something is typed below row {R2} on Items: it is left out. ","")')
Db[f"H{CK}"].font = GREY; Db.column_dimensions["H"].hidden = True; Db.column_dimensions["I"].hidden = True
Db[f"A{CK}"] = "CHECKS"; Db[f"A{CK}"].font = BOLD; Db[f"A{CK}"].alignment = Alignment(vertical="top")
Db.merge_cells(f"B{CK}:F{CK + 1}")
Db[f"B{CK}"] = f'=IF(H{CK}="","All OK",TRIM(H{CK}))'; Db[f"B{CK}"].font = BOLD; Db[f"B{CK}"].border = BOX
Db[f"B{CK}"].alignment = Alignment(wrap_text=True, vertical="top")
Db.row_dimensions[CK].height = 30; Db.row_dimensions[CK + 1].height = 30
Db.conditional_formatting.add(f"B{CK}", FormulaRule(formula=[f'$B${CK}<>"All OK"'], fill=PINK))
Db.print_area = f"A1:F{CK + 1}"
Db.page_setup.orientation = "portrait"; Db.page_setup.fitToWidth = 1; Db.page_setup.fitToHeight = 1
Db.sheet_properties.pageSetUpPr.fitToPage = True

for ws_ in wb.worksheets:
    ws_.page_setup.paperSize = 9
wb.active = 0
wb.save(OUT)
print("saved", OUT)
