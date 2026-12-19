"""Build product 35: VAT Threshold Tracker (UK) for sole traders and small trades businesses that aren't VAT registered.
Run: python3 build_vat.py -> VAT-Threshold-Tracker-UK.xlsx, then recalc with the xlsx skill's recalc.py.
Monthly taxable sales -> rolling 12-month total against the registration threshold (gov.uk/register-for-vat, Dec 2026:
GBP 90,000; register within 30 days of the end of the month you went over; effective date = first day of the second month
after), room left, most you can take next month, a rough projection at the last-3-month average, the 'next 30 days alone'
test, and the exception pointer (deregistration threshold GBP 88,000). Thresholds are Settings cells, not hard-coded."""
import datetime as dt
import os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side, Protection
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
from openpyxl.utils import get_column_letter as CL_
from openpyxl.chart import BarChart, LineChart, Reference

OUT = os.environ.get("OUT_XLSX") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "VAT-Threshold-Tracker-UK.xlsx")
F = "Arial"
BLUE = Font(name=F, color="0000FF"); BOLD = Font(name=F, bold=True); NORM = Font(name=F)
H1 = Font(name=F, bold=True, size=16, color="1F3864"); H2 = Font(name=F, bold=True, color="FFFFFF")
GREY = Font(name=F, italic=True, color="595959", size=9); SMALLF = Font(name=F, size=9)
HFILL = PatternFill("solid", fgColor="1F3864"); INFILL = PatternFill("solid", fgColor="FFF2CC")
OUTFILL = PatternFill("solid", fgColor="E2EFDA"); PINK = PatternFill("solid", fgColor="FFC7CE")
AMBER = PatternFill("solid", fgColor="FFE699")
thin = Side(style="thin", color="BFBFBF"); BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
GBP = '£#,##0.00;-£#,##0.00;-'; GBP0 = '£#,##0;-£#,##0;-'; DATE = 'dd/mm/yyyy'; MON = 'mmm yyyy'
D = dt.date
R1, NM = 6, 36            # Monthly sales rows 6..41 (36 months)
R2 = R1 + NM - 1
UNLOCK = Protection(locked=False)


def chain(tests, final):
    out = final
    for t, m in reversed(tests):
        out = f"IF({t},{m},{out})"
    return out


def num_bad(c):
    return f'OR(AND(TRIM({c}&"")<>"",NOT(ISNUMBER({c}))),N({c})<0)'


def date_bad(c):
    return f'AND(TRIM({c}&"")<>"",OR(NOT(ISNUMBER({c})),N({c})<36526,N({c})>73051))'


def protect(ws_):
    p_ = ws_.protection
    p_.sheet = True; p_.formatColumns = False; p_.formatRows = False; p_.formatCells = False


wb = Workbook()
s = wb.active; s.title = "Start Here"; s.column_dimensions["A"].width = 122
lines = [
    ("VAT Threshold Tracker (UK) – how close am I to having to register for VAT?", H1),
    ("For sole traders and small businesses that aren't VAT registered. You must register when your VAT taxable turnover for the", NORM),
    ("last 12 months goes over the threshold (£90,000 when this was made). That's a rolling 12 months, checked at the end of every", NORM),
    ("month – not the tax year. This adds up your months, shows the room left, and gives the register-by date if you go over.", NORM),
    ("", NORM),
    ("HOW TO USE", BOLD),
    ("1. 'Settings': your business name, the thresholds (check gov.uk/register-for-vat each April), the first month in the table", NORM),
    ("   and, if you started trading in the last 3 years, the date you started (months before it count as £0).", NORM),
    ("2. 'Monthly sales': each month's taxable sales. Type 0 for a month with none. Leave future months empty.", NORM),
    ("3. 'Dashboard': the last 12 months' total, the room left, the most you can take next month, and what to do if you're over.", NORM),
    ("4. 'Next 30 days': if one big job or contract could take you over the threshold in the next 30 days ALONE, check it there.", NORM),
    ("", NORM),
    ("WHAT TO COUNT (from gov.uk; ask an accountant if you're not sure)", BOLD),
    ("• Taxable turnover is everything you sell that is not VAT exempt or 'out of scope'. Zero-rated and reduced-rated sales DO count,", NORM),
    ("  and so do domestic reverse charge building services. Most building and roofing work counts.", NORM),
    ("• Use the full value of the work and materials you charged that month, before any CIS deduction (CIS is tax taken off, not a", NORM),
    ("  lower price). Count a sale in the month you did (finished) the work, or earlier if you were paid first: a deposit counts", NORM),
    ("  in the month you got it. Staged or ongoing work: ask an accountant.", NORM),
    ("• Don't include selling your own van, tools or equipment (capital assets): gov.uk's VAT Notice 700/1 says you can leave them out.", NORM),
    ("• The threshold was £85,000 before 1 April 2024. Months before then are tested against the Settings figure: check them yourself.", NORM),
    ("• Exempt or out-of-scope sales go in their own column: they're kept for your records but not counted.", NORM),
    ("", NORM),
    ("IF YOU GO OVER (gov.uk/register-for-vat)", BOLD),
    ("• Register within 30 days of the end of the month you went over. Your registration starts on the first day of the second month", NORM),
    ("  after. Example from gov.uk: over on 15 July → register by 30 August, effective 1 September. The Dashboard works these out.", NORM),
    ("• Going over in the next 30 days alone (e.g. one big contract): register by the end of those 30 days; it starts from the", NORM),
    ("  date you realised. See the 'Next 30 days' tab.", NORM),
    ("• Registering late: gov.uk says you must pay VAT on sales since the date you should have registered, and you might pay a penalty.", NORM),
    ("• Gone over more than once? The first time is the one that counts: the Dashboard gives its dates.", NORM),
    ("• Only over for a short time? You can apply to HMRC for an 'exception' if you can show your taxable sales will not go over the", NORM),
    ("  deregistration threshold (£88,000 when this was made) in the next 12 months. Search gov.uk: 'exception from registering for VAT'.", NORM),
    ("", NORM),
    ("COLOUR KEY", BOLD),
    ("Blue text on yellow = type here.   Green = worked out (locked so it can't be typed over; Review > Unprotect Sheet, no password).", NORM),
    ("Amber = getting close.   Pink = over the threshold, or something to fix.   The example figures are made up: clear them first.", NORM),
    ("Don't sort, cut or move the monthly figures: each one belongs to the month beside it.", NORM),
    ("", NORM),
    ("• It only adds up what you type. It isn't tax or accounting advice and it doesn't connect to HMRC or your bank.", NORM),
    ("• Made for desktop Microsoft Excel. Uses only long-standing functions and no macros. Not tested in Google Sheets or Numbers.", NORM),
    ("Made with the help of AI. The rules were checked against gov.uk in December 2026; the formulas against an independent calculation.", GREY),
]
for i, (t, f) in enumerate(lines, 1):
    s.cell(row=i, column=1, value=t).font = f
s.page_setup.orientation = "portrait"; s.page_setup.fitToWidth = 1; s.page_setup.fitToHeight = 1
s.sheet_properties.pageSetUpPr.fitToPage = True
s.print_area = f"A1:A{len(lines)}"

# Settings
S = wb.create_sheet("Settings")
S.column_dimensions["A"].width = 44; S.column_dimensions["B"].width = 16; S.column_dimensions["C"].width = 70
S["A1"] = "Settings"; S["A1"].font = H1
rows = [(4, "Business name", "Example Roofing", None, "", None),
        (5, "VAT registration threshold £", 90000, GBP0, "£90,000 at gov.uk/register-for-vat (Dec 2026). Check each April.",
         '=IF(ISERROR(B5),90000,IF(AND(ISNUMBER(B5),B5>0),ROUND(B5,2),90000))'),
        (6, "Deregistration threshold £", 88000, GBP0, "£88,000 at gov.uk (Dec 2026). Used for the exception check.",
         '=IF(ISERROR(B6),88000,IF(AND(ISNUMBER(B6),B6>0),ROUND(B6,2),88000))'),
        (7, "Warn me when I reach (% of the threshold)", 0.8, "0%", "Amber from this point. 80% is £72,000.",
         '=IF(ISERROR(B7),0.8,IF(AND(ISNUMBER(B7),B7>0,B7<=1),B7,0.8))'),
        (8, "First month in the table", D(2025, 1, 1), MON, "Your first month of figures (any day in it). Don't change it after typing sales.",
         '=IF(ISERROR(B8),DATE(YEAR(TODAY()),MONTH(TODAY())-23,1),IF(AND(ISNUMBER(B8),B8>=36526,B8<=73051),'
         'DATE(YEAR(B8),MONTH(B8),1),DATE(YEAR(TODAY()),MONTH(TODAY())-23,1)))'),
        (9, "Date you started trading (optional)", D(2025, 1, 6), DATE,
         "Optional: months before it count as £0. Leave empty if you started more than 3 years ago.",
         '=IF(ISERROR(B9),0,IF(AND(ISNUMBER(B9),B9>=36526,B9<=73051),DATE(YEAR(B9),MONTH(B9),1),0))')]
S["E3"] = "Used (hidden)"
for r, lab, v, fmt, note, used in rows:
    S[f"A{r}"] = lab; S[f"B{r}"] = v; S[f"C{r}"] = note; S[f"C{r}"].font = GREY
    c = S[f"B{r}"]; c.font = BLUE; c.fill = INFILL; c.border = BOX; c.protection = UNLOCK
    if fmt:
        c.number_format = fmt
    if used:
        S[f"E{r}"] = used; S[f"E{r}"].number_format = fmt
S.column_dimensions["E"].hidden = True
TH = "Settings!$E$5"; DTH = "Settings!$E$6"; WARN = "Settings!$E$7"; M0 = "Settings!$E$8"; BST = "Settings!$E$9"
S["A11"] = "CHECKS"; S["A11"].font = BOLD
S["B11"] = "=" + chain([
    ("OR(ISERROR(B5),ISERROR(B6),ISERROR(B7),ISERROR(B8),ISERROR(B9))", '"ERROR VALUE: RETYPE IT"'),
    ('OR(NOT(ISNUMBER(B5)),N(B5)<=0)', '"REGISTRATION THRESHOLD: A NUMBER (90000 IN DEC 2026)"'),
    ('OR(NOT(ISNUMBER(B6)),N(B6)<=0)', '"DEREGISTRATION THRESHOLD: A NUMBER (88000 IN DEC 2026)"'),
    ('OR(NOT(ISNUMBER(B7)),N(B7)<=0,N(B7)>1)', '"WARN AT: A PERCENTAGE UP TO 100%"'),
    ('TRIM(B8&"")=""', '"FIRST MONTH: TYPE IT (YOUR FIRST MONTH OF FIGURES)"'),
    (date_bad("B8"), '"FIRST MONTH: A REAL DATE"'),
    (date_bad("B9"), '"DATE STARTED: A REAL DATE OR EMPTY"'),
    ('N(B6)>N(B5)', '"DEREGISTRATION THRESHOLD IS ABOVE THE REGISTRATION ONE: CHECK"'),
    ('AND(ISNUMBER(B9),B9>=36526,DATE(YEAR(N(B9)),MONTH(N(B9)),1)>=DATE(YEAR(E8),MONTH(E8)+36,1))', '"DATE STARTED IS AFTER THE TABLE: CHECK THE FIRST MONTH"'),
], '"All OK"')
S["B11"].font = BOLD
S.conditional_formatting.add("B11", FormulaRule(formula=['$B$11<>"All OK"'], fill=PINK))
for c in ("B8", "B9"):
    dv = DataValidation(type="date", operator="between", formula1="36526", formula2="73051", allow_blank=True,
                        showErrorMessage=True, errorTitle="Date", error="Type a date, or leave it empty.")
    S.add_data_validation(dv); dv.add(c)
S.print_area = "A1:C11"
protect(S)

# Monthly sales
W = wb.create_sheet("Monthly sales")
W["A1"] = "Monthly sales"; W["A1"].font = H1
W["A2"] = ('="Rolling 12 months against the £"&TEXT(' + TH + ',"#,##0")&" threshold. Type 0 for a month with no sales; '
           'leave future months empty."')
W["A2"].font = GREY
hd = ["Month", "Taxable sales £\n(full value, before CIS)", "Exempt / out of\nscope £ (not counted)", "Notes",
      "Last 12 months £", "Months\nmissing", "% of the\nthreshold", "Most you can take\nnext month £", "Check"]
wd = [11, 18, 17, 26, 15, 9, 10, 17, 44]
for j, (h, w) in enumerate(zip(hd, wd), 1):
    c = W.cell(row=5, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
    c.alignment = Alignment(wrap_text=True, vertical="center"); W.column_dimensions[CL_(j)].width = w
W.row_dimensions[5].height = 32
hl = ["typed", "bad", "known", "val", "moved", "missing", "roll", "pct", "next", "over", "carry", "first", "regby", "eff", "status",
      "typedrow", "firstrow", "typed over", "chart th"]
Hc = {h: CL_(11 + i) for i, h in enumerate(hl)}
for h, col in Hc.items():
    W[f"{col}5"] = "h: " + h; W[f"{col}5"].font = GREY
for r in range(R1, R2 + 1):
    k = r - R1
    g = {h: f"{c}{r}" for h, c in Hc.items()}
    top = max(R1, r - 11); top10 = max(R1, r - 10)
    W[f"A{r}"] = f"=DATE(YEAR({M0}),MONTH({M0})+{k},1)"
    W[g["typed"]] = f'=IF({g["moved"]}<>0,0,IFERROR(IF(TRIM(B{r}&"")<>"",1,0),1))'
    W[g["bad"]] = f'=IFERROR(IF({g["typed"]}=0,0,IF(OR(NOT(ISNUMBER(B{r})),B{r}<0),1,0)),1)'
    W[g["known"]] = f'=IF(AND({g["typed"]}=1,{g["bad"]}=0),1,IF(AND({g["typed"]}=0,{BST}>0,A{r}<{BST}),1,0))'
    W[g["val"]] = f'=IF(AND({g["typed"]}=1,{g["bad"]}=0),ROUND(B{r},2),0)'
    W[g["moved"]] = ("=IFERROR(IF(AND(" + ",".join(f"ROW({c}{r})=ROW(),COLUMN({c}{r})={i}" for i, c in enumerate("ABCD", 1))
                     + "),0,1),1)")
    before = 11 - (r - top)   # months of the 12-month window that fall before the table
    gapm = f"MAX(0,(YEAR({M0})-YEAR({BST}))*12+MONTH({M0})-MONTH({BST}))"   # months before the table on/after the start month
    before_unknown = f"IF({BST}=0,{before},MIN({before},{gapm}))" if before > 0 else "0"
    W[g["missing"]] = f'=COUNTIF({Hc["known"]}{top}:{Hc["known"]}{r},0)+{before_unknown}'
    W[g["roll"]] = f'=SUM({Hc["val"]}{top}:{Hc["val"]}{r})'
    W[g["pct"]] = f'={g["roll"]}/{TH}'
    before10 = 10 - (r - top10)
    bu10 = f"IF({BST}=0,{before10},MIN({before10},{gapm}))" if before10 > 0 else "0"
    W[g["next"]] = (f'=IF(COUNTIF({Hc["known"]}{top10}:{Hc["known"]}{r},0)+{bu10}>0,"",'
                    f'MAX(0,{TH}-SUM({Hc["val"]}{top10}:{Hc["val"]}{r})))')
    W[g["over"]] = f'=IF(AND({g["typed"]}=1,{g["bad"]}=0,{g["roll"]}>{TH}),1,0)'
    valid = f'AND({g["typed"]}=1,{g["bad"]}=0)'
    W[g["carry"]] = f'=IF({valid},{g["over"]},' + ("0)" if r == R1 else f'{Hc["carry"]}{r - 1})')
    W[g["first"]] = f'=IF({g["over"]}=0,0,' + ("1)" if r == R1 else f'IF({Hc["carry"]}{r - 1}=0,1,0))')
    W[g["regby"]] = f'=IF({g["over"]}=1,DATE(YEAR(A{r}),MONTH(A{r})+1,1)-1+30,"")'
    W[g["eff"]] = f'=IF({g["over"]}=1,DATE(YEAR(A{r}),MONTH(A{r})+2,1),"")'
    W[g["firstrow"]] = f'=IF({g["first"]}=1,ROW(),"")'
    W[g["typedrow"]] = f'=IF(AND({g["typed"]}=1,{g["bad"]}=0),ROW(),"")'
    tests = [
        (f"OR(ISERROR(B{r}),ISERROR(C{r}),ISERROR(D{r}))", '"ERROR VALUE IN ROW: RETYPE IT"'),
        (f'{g["moved"]}<>0', '"ROW WAS CUT OR DRAGGED: UNDO IT (CTRL+Z)"'),
        (f'AND({g["typed"]}=0,TRIM(C{r}&"")<>"")', '"TYPE THE TAXABLE SALES TOO (0 IF NONE)"'),
        (f'{g["typed"]}=0', '""'),
        (f'{g["bad"]}=1', '"SALES: A NUMBER, 0 OR MORE"'),
        (num_bad(f"C{r}"), '"EXEMPT: A NUMBER, 0 OR MORE"'),
        (f'{g["first"]}=1', f'"OVER: REGISTER BY "&TEXT({g["regby"]},"dd/mm/yyyy")&" (STARTS "&TEXT({g["eff"]},"dd/mm/yyyy")&")"'),
        (f'{g["over"]}=1', '"Still over the threshold"'),
        (f'{g["missing"]}>0', f'"Add "&{g["missing"]}&" earlier month(s) (0 if none) for the full 12"'),
        (f'{g["pct"]}>={WARN}', f'"Close: "&TEXT(ROUNDDOWN({g["pct"]},3),"0.0%")&" of the threshold"'),
    ]
    W[g["status"]] = "=" + chain(tests, '"Under the threshold"')
    W[f"E{r}"] = f'=IF({g["typed"]}=0,"",{g["roll"]})'
    W[f"F{r}"] = f'=IF({g["typed"]}=0,"",{g["missing"]})'
    W[f"G{r}"] = f'=IF({g["typed"]}=0,"",ROUNDDOWN({g["pct"]},3))'
    W[f"H{r}"] = f'=IF({g["typed"]}=0,"",{g["next"]})'
    W[f"I{r}"] = f'={g["status"]}'
    W[g["typed over"]] = (f'=IFERROR(IF(OR(A{r}<>DATE(YEAR({M0}),MONTH({M0})+{k},1),E{r}&""<>IF({g["typed"]}=0,"",{g["roll"]})&"",'
                          f'F{r}&""<>IF({g["typed"]}=0,"",{g["missing"]})&"",G{r}&""<>IF({g["typed"]}=0,"",ROUNDDOWN({g["pct"]},3))&"",'
                          f'H{r}&""<>IF({g["typed"]}=0,"",{g["next"]})&"",I{r}<>{g["status"]}),1,0),1)')
    W[g["chart th"]] = f"={TH}"
    for col in "BCD":
        c = W[f"{col}{r}"]; c.font = BLUE; c.fill = INFILL; c.border = BOX; c.protection = UNLOCK
    for col in "AEFGHI":
        c = W[f"{col}{r}"]; c.fill = OUTFILL; c.border = BOX
    W[f"A{r}"].number_format = MON
    for col in "BCEH":
        W[f"{col}{r}"].number_format = GBP
    W[f"G{r}"].number_format = "0.0%"
    for col in (Hc["regby"], Hc["eff"]):
        W[f"{col}{r}"].number_format = DATE
    for col in Hc.values():
        W[f"{col}{r}"].font = GREY
W.column_dimensions.group(Hc["typed"], Hc["chart th"], hidden=True)
W.freeze_panes = "B6"
W.conditional_formatting.add(f"I{R1}:I{R2}", FormulaRule(formula=[f'AND($I{R1}<>"",OR(LEFT($I{R1},4)="OVER",LEFT($I{R1},5)="Still",'
                                                                 f'EXACT(UPPER($I{R1}),$I{R1})))'], fill=PINK))
W.conditional_formatting.add(f"I{R1}:I{R2}", FormulaRule(formula=[f'OR(LEFT($I{R1},5)="Close",LEFT($I{R1},3)="Add")'], fill=AMBER))
W.conditional_formatting.add(f"G{R1}:G{R2}", FormulaRule(formula=[f'${Hc["over"]}{R1}=1'], fill=PINK))
W.conditional_formatting.add(f"G{R1}:G{R2}", FormulaRule(formula=[f'AND(ISNUMBER($G{R1}),$G{R1}>={WARN})'], fill=AMBER))
dv = DataValidation(type="decimal", operator="between", formula1="0", formula2="100000000", allow_blank=True,
                    showErrorMessage=True, errorTitle="Amount", error="An amount, 0 or more.")
W.add_data_validation(dv); dv.add(f"B{R1}:C{R2}")
W.print_title_rows = "5:5"; W.page_setup.orientation = "landscape"
W.page_setup.fitToWidth = 1; W.page_setup.fitToHeight = 0; W.sheet_properties.pageSetUpPr.fitToPage = True
W.print_area = f"A1:I{R2}"
protect(W)
ex = [4200, 4600, 5800, 6400, 7100, 7600, 7900, 6800, 7200, 6500, 5400, 5200,
      6000, 6200, 6900, 7400, 7800, 8100, 8400, 7300, 7900, 8300, 8100]
for i, v in enumerate(ex):
    W[f"B{R1 + i}"] = v
W[f"D{R1}"] = "Started trading 6 Jan"
W[f"D{R1 + 22}"] = "Example figures"


def col(h):
    c = Hc[h]
    return f"'Monthly sales'!${c}${R1}:${c}${R2}"


# Next 30 days
N = wb.create_sheet("Next 30 days")
N.column_dimensions["A"].width = 52; N.column_dimensions["B"].width = 16; N.column_dimensions["C"].width = 64
N["A1"] = "Next 30 days alone"; N["A1"].font = H1
N["A2"] = "Separate test from gov.uk: will your taxable sales in the next 30 days ON THEIR OWN go over the threshold?"
N["A3"] = "Example: one big contract. Leave this empty if it doesn't apply."
for c in ("A2", "A3"):
    N[c].font = GREY
N["A5"] = "Date you realised (e.g. the contract was agreed)"; N["B5"] = None; N["B5"].number_format = DATE
N["A6"] = "Taxable sales you expect in the 30 days from that date £"; N["B6"] = None; N["B6"].number_format = GBP0
for c in ("B5", "B6"):
    N[c].font = BLUE; N[c].fill = INFILL; N[c].border = BOX; N[c].protection = UNLOCK
N["A8"] = "Result"; N["A8"].font = BOLD
N["B8"] = "=" + chain([
    ("OR(ISERROR(B5),ISERROR(B6))", '"ERROR VALUE: RETYPE IT"'),
    ('AND(TRIM(B5&"")="",TRIM(B6&"")="")', '"Not used (empty)"'),
    (date_bad("B5"), '"DATE: A REAL DATE"'),
    ('TRIM(B5&"")=""', '"TYPE THE DATE YOU REALISED"'),
    ('TRIM(B6&"")=""', '"TYPE THE AMOUNT"'),
    (num_bad("B6"), '"AMOUNT: A NUMBER, 0 OR MORE"'),
    (f"N(B6)>{TH}", f'"OVER: REGISTER BY "&TEXT(INT(B5)+29,"dd/mm/yyyy")&". YOUR REGISTRATION STARTS "&TEXT(INT(B5),"dd/mm/yyyy")&" (THE DATE YOU REALISED)."'),
], f'"Not over the threshold in those 30 days alone ("&TEXT(ROUNDDOWN(N(B6)/{TH},3),"0.0%")&"). The 12-month test on the Dashboard still applies."')
N["B8"].font = BOLD; N.merge_cells("B8:C9"); N["B8"].alignment = Alignment(wrap_text=True, vertical="top")
N.row_dimensions[8].height = 30
N.conditional_formatting.add("B8", FormulaRule(formula=['LEFT($B$8,4)="OVER"'], fill=PINK))
N.conditional_formatting.add("B8", FormulaRule(formula=['EXACT(UPPER($B$8),$B$8)'], fill=PINK))
N["A11"] = ("gov.uk example: a £100,000 contract agreed on 1 May → register by 30 May; registration starts 1 May. "
            "The register-by date here is the 30th day counting the date you realised as day 1.")
N["A11"].font = GREY
dv = DataValidation(type="date", operator="between", formula1="36526", formula2="73051", allow_blank=True,
                    showErrorMessage=True, errorTitle="Date", error="Type a date.")
N.add_data_validation(dv); dv.add("B5")
N.print_area = "A1:C11"
protect(N)

# Dashboard
Db = wb.create_sheet("Dashboard", 1)
for c_, w in zip("ABCDEFGHI", [40, 4, 16, 34, 10, 10, 10, 10, 10]):
    Db.column_dimensions[c_].width = w
Db["A1"] = '="VAT threshold check"&IF(ISERROR(Settings!B4),"",IF(TRIM(Settings!B4&"")="",""," - "&TRIM(Settings!B4&"")))'
Db["A1"].font = H1
Db["A2"] = ('="Registration threshold: £"&TEXT(' + TH + ',"#,##0")&" for the last 12 months (rolling, checked at the end of each month). '
            'Check it at gov.uk/register-for-vat."')
Db["A2"].font = GREY
LR = f"MAX({col('typedrow')})"                     # last typed row (0 if none)
def at(h):
    return f"INDEX({col(h)},{LR}-{R1 - 1})"
kf = [
    (4, "Latest month typed", f'=IF({LR}=0,"",INDEX(\'Monthly sales\'!$A${R1}:$A${R2},{LR}-{R1 - 1}))', MON),
    (5, "Taxable sales, last 12 months", f'=IF({LR}=0,"",{at("roll")})', GBP0),
    (6, "% of the threshold", f'=IF({LR}=0,"",ROUNDDOWN({at("pct")},3))', "0.0%"),
    (7, "Room left before the threshold", f'=IF({LR}=0,"",{TH}-{at("roll")})', GBP0),
    (8, "Most you can take next month (this or less)", f'=IF({LR}=0,"",{at("next")})', GBP),
    (9, "Average of the last 3 months typed", '', GBP0),
]
for r, lab, f_, fmt in kf:
    Db[f"A{r}"] = lab; Db[f"C{r}"] = f_ if f_ else None
    Db[f"C{r}"].number_format = fmt; Db[f"C{r}"].fill = OUTFILL; Db[f"C{r}"].border = BOX; Db[f"C{r}"].font = BOLD
# last-3 average: only if the 3 rows up to the last typed row are all typed and valid
Db["C9"] = (f'=IF({LR}<{R1 + 2},"",IF(SUMPRODUCT((ROW({col("typedrow")})>={LR}-2)*(ROW({col("typedrow")})<={LR})*'
            f'({col("typed")}=1)*({col("bad")}=0))<3,"",SUMPRODUCT((ROW({col("val")})>={LR}-2)*(ROW({col("val")})<={LR})*{col("val")})/3))')
Db["D5"] = f'=IF({LR}=0,"",IF({at("missing")}>0,{at("missing")}&" month(s) missing: add earlier months",""))'
Db["D8"] = f'=IF({LR}=0,"",IF({at("next")}="","needs the last 11 months","in "&TEXT(DATE(YEAR(C4),MONTH(C4)+1,1),"mmmm yyyy")))'
for c_ in ("D5", "D8"):
    Db[c_].font = GREY
Db.conditional_formatting.add("C6", FormulaRule(formula=['ISNUMBER(C7)*(C7<0)'], fill=PINK))
Db.conditional_formatting.add("C6", FormulaRule(formula=[f'AND(ISNUMBER($C$6),$C$6>={WARN})'], fill=AMBER))
Db.conditional_formatting.add("C7", FormulaRule(formula=['AND(ISNUMBER($C$7),$C$7<0)'], fill=PINK))
# status
FR = f"MIN({col('firstrow')})"   # the FIRST time over: that's when the duty to register arose
NEP = f"COUNT({col('firstrow')})"
fm = f"INDEX('Monthly sales'!$A${R1}:$A${R2},{FR}-{R1 - 1})"
rb = f"INDEX({col('regby')},{FR}-{R1 - 1})"; ef = f"INDEX({col('eff')},{FR}-{R1 - 1})"
Db["A11"] = "STATUS"; Db["A11"].font = BOLD; Db["A11"].alignment = Alignment(vertical="top")
Db["K11"] = ("=" + chain([
    (f"{LR}=0", '"Type your monthly sales on the Monthly sales tab."'),
    (f"AND({FR}>0,{at('over')}=1)",
     f'"OVER THE THRESHOLD since "&TEXT({fm},"mmmm yyyy")&": register by "&TEXT({rb},"dd/mm/yyyy")&"; your registration starts "'
     f'&TEXT({ef},"dd/mm/yyyy")&" (gov.uk rule)."&IF({at("missing")}>0," Could be earlier: "&{at("missing")}&" month(s) in the last 12 are missing.","")'
     f'&IF({rb}<TODAY()," That date has passed: register now and speak to an accountant (gov.uk: VAT is due from the start date).",'
     f'" Only over for a short time? See the exception note below.")'),
    (f"{FR}>0",
     f'"You went over in "&TEXT({fm},"mmmm yyyy")&" (register by "&TEXT({rb},"dd/mm/yyyy")&", starts "&TEXT({ef},"dd/mm/yyyy")&"). '
     f'You\'re under now, but going back under doesn\'t cancel that: if you didn\'t register or get an exception from HMRC, speak to an accountant."'),
    (f"{at('missing')}>0", f'"Not enough months yet: add "&{at("missing")}&" earlier month(s) on the Monthly sales tab (0 if none)."'
                           f'&IF({at("pct")}>={WARN}," Already at least "&TEXT(ROUNDDOWN({at("pct")},3),"0.0%")&" of the threshold: the missing months can only add to it.","")'),
    (f"{at('pct')}>={WARN}", f'"CLOSE: "&TEXT(ROUNDDOWN({at("pct")},3),"0.0%")&" of the threshold. Take £"&TEXT({at("next")},"#,##0.00")'
                             f'&" or less next month to stay under, or get ready to register (talk to an accountant)."'),
], f'"Under the threshold ("&TEXT(ROUNDDOWN({at("pct")},3),"0.0%")&"). Keep updating it every month."')
    + f'&IF({NEP}>1," You went over more than once: the first time is the one that counts (see the Check column).","")')
Db.merge_cells("B11:I12"); Db["B11"] = "=K11"; Db["B11"].font = BOLD; Db["B11"].border = BOX
Db["B11"].alignment = Alignment(wrap_text=True, vertical="top")
Db.row_dimensions[11].height = 30; Db.row_dimensions[12].height = 30
Db.conditional_formatting.add("B11", FormulaRule(formula=['OR(LEFT($B$11,4)="OVER",LEFT($B$11,8)="You went")'], fill=PINK))
Db.conditional_formatting.add("B11", FormulaRule(formula=['OR(LEFT($B$11,5)="CLOSE",LEFT($B$11,3)="Not")'], fill=AMBER))
# projection at the last-3 average: k = 1..12 months after the latest month
Db["L3"] = "h: k"; Db["M3"] = "h: month"; Db["N3"] = "h: projected 12-month total"
for k in range(1, 13):
    r = 3 + k
    Db[f"L{r}"] = k
    Db[f"M{r}"] = f'=IF($C$4="","",DATE(YEAR($C$4),MONTH($C$4)+L{r},1))'
    Db[f"N{r}"] = (f'=IF(OR($C$9="",$C$4=""),"",SUMIFS({col("val")},\'Monthly sales\'!$A${R1}:$A${R2},">="&DATE(YEAR($C$4),MONTH($C$4)-11+L{r},1),'
                   f'\'Monthly sales\'!$A${R1}:$A${R2},"<="&$C$4)+L{r}*$C$9)')
    Db[f"M{r}"].number_format = MON; Db[f"N{r}"].number_format = GBP0
Db["O4"] = '=IFERROR(MATCH(1,INDEX((N4:N15<>"")*(N4:N15>' + TH + '),0),0),0)'
Db["A14"] = "At that average"; Db["A14"].font = BOLD; Db["A14"].alignment = Alignment(vertical="top")
Db["K14"] = ("=" + chain([
    ('$C$9=""', '"Needs the last 3 months typed."'),
    (f'{at("missing")}>0', '"Needs a full 12 months first."'),
    (f"{at('over')}=1", f'"Next 12 months at £"&TEXT($C$9,"#,##0")&" a month: about £"&TEXT(12*$C$9,"#,##0")&" (deregistration threshold £"'
                        f'&TEXT({DTH},"#,##0")&"). An exception needs you to SHOW HMRC you\'ll stay under it."'),
    ("$O$4>0", f'"At £"&TEXT($C$9,"#,##0")&" a month you\'d go over in about "&TEXT(INDEX($M$4:$M$15,$O$4),"mmmm yyyy")&'
               f'". A rough guide, not a forecast: busy and quiet months change it."'),
], f'"At £"&TEXT($C$9,"#,##0")&" a month you wouldn\'t go over in the next 12 months. A rough guide, not a forecast."'))
Db.merge_cells("B14:I15"); Db["B14"] = "=K14"; Db["B14"].border = BOX
Db["B14"].alignment = Alignment(wrap_text=True, vertical="top")
Db.row_dimensions[14].height = 30; Db.row_dimensions[15].height = 30
# checks
Db["A17"] = "CHECKS"; Db["A17"].font = BOLD; Db["A17"].alignment = Alignment(vertical="top")
prob = f"SUMPRODUCT(({col('status')}<>\"\")*EXACT(UPPER({col('status')}),{col('status')})*(LEFT({col('status')},4)<>\"OVER\"))"
Db["K17"] = ('=IF(Settings!B11<>"All OK","Settings: "&Settings!B11&" ","")'
             f'&IF({prob}>0,{prob}&" month(s) on Monthly sales need fixing: see the Check column. ","")'
             f'&IF(SUMPRODUCT(({col("known")}=0)*(ROW({col("known")})<{LR})*(ROW({col("known")})>={R1}))>0,"There\'s an empty month before your latest one: type 0 if there were no sales. ","")'
             f'&IF(Settings!$E$8<DATE(2024,4,1),"Months before April 2024: the threshold was then £85,000, not the Settings figure: check those yourself. ","")'
             f'&IF(SUM(P4:P14),"A Dashboard figure has been typed over: undo it or get a fresh copy. ","")'
             f'&IF(OR(ROWS(\'Monthly sales\'!$A$1:$A${R2})<>{R2},ROWS(Dashboard!$A$1:$A$20)<>20),"Rows were inserted or deleted: undo it (Ctrl+Z). ","")'
             f'&IF(SUM({col("typed over")})>0,"A green (worked-out) cell on Monthly sales has been typed over: undo it or get a fresh copy. ","")'
             f'&IF(COUNTA(\'Monthly sales\'!$A${R2 + 1}:$I$1048576)>0,"Something is typed below the table: it isn\'t counted. ","")'
             f'&IF(AND(LEFT(\'Next 30 days\'!B8,3)<>"Not",\'Next 30 days\'!B8<>"Not used (empty)"),"See the Next 30 days tab. ","")')
Db.merge_cells("B17:I18"); Db["B17"] = '=IF(K17="","All OK",TRIM(K17))'; Db["B17"].font = BOLD; Db["B17"].border = BOX
Db["B17"].alignment = Alignment(wrap_text=True, vertical="top")
Db.row_dimensions[17].height = 30; Db.row_dimensions[18].height = 30
Db.conditional_formatting.add("B17", FormulaRule(formula=['$B$17<>"All OK"'], fill=PINK))
Db["A19"] = "Only as good as the figures you type. Not tax or accounting advice: if you're close or over, talk to an accountant."
Db["A20"] = "Exception: if you've only gone over for a short time, search gov.uk for 'exception from registering for VAT'."
for c_ in ("A19", "A20"):
    Db[c_].font = GREY
for c_ in ("K11", "K14", "K17"):
    Db[c_].font = GREY
for r in list(range(4, 10)) + [11, 14, 17]:   # typed-over checks for the Dashboard's worked-out cells
    src = Db[f"K{r}"].value if r in (11, 14) else (Db[f"B{r}"].value if r == 17 else Db[f"C{r}"].value)
    tgt = f"B{r}" if r in (11, 14, 17) else f"C{r}"
    if r in (11, 14):
        src = f"=K{r}"
    Db[f"P{r}"] = f'=IFERROR(IF({tgt}&""<>({src[1:]})&"",1,0),1)'
for c_ in "KLMNOP":
    Db.column_dimensions[c_].hidden = True
bar = BarChart(); bar.type = "col"; bar.title = "Taxable sales, last 12 months (rolling)"; bar.height = 7.5; bar.width = 22
ms = wb["Monthly sales"]
bar.add_data(Reference(ms, min_col=5, min_row=5, max_row=R2), titles_from_data=True)
bar.set_categories(Reference(ms, min_col=1, min_row=R1, max_row=R2))
bar.y_axis.numFmt = '£#,##0'; bar.x_axis.number_format = 'mmm yy'; bar.gapWidth = 40
ln = LineChart()
ln.add_data(Reference(ms, min_col=11 + hl.index("chart th"), min_row=5, max_row=R2), titles_from_data=True)
ln.series[0].tx = None
from openpyxl.chart.series import SeriesLabel
ln.series[0].tx = SeriesLabel(v="Threshold")
bar.series[0].tx = SeriesLabel(v="Last 12 months £")
ln.y_axis.axId = 100; ln.series[0].graphicalProperties.line.solidFill = "C00000"; ln.series[0].graphicalProperties.line.width = 28000
bar += ln
bar.visible_cells_only = False   # the threshold series lives in a hidden helper column
bar.roundedCorners = False; bar.legend.position = "b"; bar.legend.overlay = False; bar.title.overlay = False
bar.x_axis.delete = False; bar.y_axis.delete = False
Db.add_chart(bar, "A22")
Db.print_area = "A1:I37"
Db.page_setup.orientation = "portrait"; Db.page_setup.fitToWidth = 1; Db.page_setup.fitToHeight = 1
Db.sheet_properties.pageSetUpPr.fitToPage = True
protect(Db)

for ws_ in wb.worksheets:
    ws_.page_setup.paperSize = 9
wb.active = 0
wb.save(OUT)
print("saved", OUT)
