"""Build product 37: Making Tax Digital for Income Tax checker + quarterly deadline planner (UK sole traders / landlords).
Run: python3 build_mtd.py -> MTD-Income-Tax-Checker-Deadlines.xlsx, then recalc with the xlsx skill's recalc.py.
Income tab: qualifying income (self-employment turnover + property income, before expenses) per tax year, tested against
gov.uk's thresholds (over £50,000 in 2024-25 -> from 6 April 2026; over £30,000 in 2025-26 -> 6 April 2027; over £20,000 in
2026-27 -> 6 April 2028). Deadlines tab: the 4 quarterly updates + tax return for each tax year from the start, standard or
calendar periods, date sent, late / due soon, and whether a late one may give a penalty point (gov.uk rules, Dec 2026).
Sources (checked 19/12/2026): gov.uk/guidance/find-out-if-and-when-you-need-to-use-making-tax-digital-for-income-tax,
.../work-out-your-qualifying-income-for-making-tax-digital-for-income-tax, .../use-making-tax-digital-for-income-tax/
send-quarterly-updates, .../submit-your-tax-return, .../penalties-for-making-tax-digital-for-income-tax,
.../find-out-if-you-can-get-an-exemption-from-making-tax-digital-for-income-tax, .../choose-the-right-software-..."""
import datetime as dt
import os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side, Protection
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
from openpyxl.utils import get_column_letter as CL_
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.chart.series import SeriesLabel

OUT = os.environ.get("OUT_XLSX") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "MTD-Income-Tax-Checker-Deadlines.xlsx")
F = "Arial"
BLUE = Font(name=F, color="0000FF"); BOLD = Font(name=F, bold=True); NORM = Font(name=F)
H1 = Font(name=F, bold=True, size=16, color="1F3864"); H2 = Font(name=F, bold=True, color="FFFFFF")
GREY = Font(name=F, italic=True, color="595959", size=9); SMALLF = Font(name=F, size=9); BIG = Font(name=F, bold=True, size=13)
HFILL = PatternFill("solid", fgColor="1F3864"); INFILL = PatternFill("solid", fgColor="FFF2CC")
OUTFILL = PatternFill("solid", fgColor="E2EFDA"); PINK = PatternFill("solid", fgColor="FFC7CE")
AMBER = PatternFill("solid", fgColor="FFE699"); GREYFILL = PatternFill("solid", fgColor="EDEDED")
thin = Side(style="thin", color="BFBFBF"); BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
GBP = '£#,##0;-£#,##0;£0'; DATE = 'dd/mm/yyyy'
D = dt.date
UNLOCK = Protection(locked=False)
I1, I2 = 6, 11          # Income: tax years 2024-25 .. 2029-30
Y0 = 2024
T1 = 6; TY = list(range(2026, 2031)); T2 = T1 + 5 * len(TY) - 1   # Deadlines: 2026-27 .. 2030-31, 5 rows each
WHAT = ["Quarterly update 1", "Quarterly update 2", "Quarterly update 3", "Quarterly update 4", "Tax return"]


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


def ty(y):
    return f"{y}-{str(y + 1)[2:]}"


wb = Workbook()
s = wb.active; s.title = "Start Here"; s.column_dimensions["A"].width = 124
lines = [
    ("Making Tax Digital for Income Tax – do I need it, from when, and my deadlines", H1),
    ("For UK sole traders and landlords (roofers and other trades included). Type your income for each tax year and it shows", NORM),
    ("whether, on gov.uk's rules, you need to use Making Tax Digital (MTD) for Income Tax and from what date, then lists every", NORM),
    ("quarterly update and tax return deadline from then on, with a place to note when you sent each one.", NORM),
    ("", NORM),
    ("HOW TO USE", BOLD),
    ("1. 'Settings': your name, the date to check against (empty = today), standard or calendar update periods, and", NORM),
    ("   how many days ahead counts as 'due soon'. The thresholds are already filled in from gov.uk.", NORM),
    ("2. 'Income': for each tax year (6 April to 5 April), your self-employment turnover and your property income, both", NORM),
    ("   BEFORE expenses (the figures from your Self Assessment returns). Type 0 for none. The year you're in can be an estimate.", NORM),
    ("3. 'Dashboard': the answer, the next deadline and anything late. 'Deadlines': every deadline; type the date you send each one.", NORM),
    ("", NORM),
    ("THE RULES IT USES (gov.uk, checked 19 December 2026)", BOLD),
    ("• Qualifying income = self-employment income + property income, before expenses (turnover). For jointly owned property,", NORM),
    ("  only your share. NOT counted: wages (PAYE), your share of a partnership's profit, dividends, pensions.", NORM),
    ("• Over £50,000 in 2024-25 -> from 6 April 2026.  Over £30,000 in 2025-26 -> from 6 April 2027.", NORM),
    ("  Over £20,000 in 2026-27 -> from 6 April 2028. HMRC looks at the tax return for the year 2 years before.", NORM),
    ("  Later years stay at £20,000 (Settings B12; change it only if gov.uk does).", NORM),
    ("• Started trading part-way through a tax year? Type the months: the turnover is scaled up to a full year, as HMRC does.", NORM),
    ("  Property you had for only part of the year: gov.uk says scale it up to a full year yourself before typing it.", NORM),
    ("• Quarterly updates (each covers from the start of the tax year): due 7 August, 7 November, 7 February and 7 May.", NORM),
    ("  The tax return is due 31 January after the tax year ends. You must send an update even if there's nothing to report.", NORM),
    ("  You send updates for EACH self-employment and property business: a trade and a rental = 2 updates each quarter.", NORM),
    ("  Calendar periods: gov.uk lists them from 1 April; in your first MTD year your records start on 6 April.", NORM),
    ("• Before MTD starts, your normal Self Assessment returns are still due by 31 January as usual.", NORM),
    ("• Penalty points: one for each missed deadline; at 4 points HMRC charges a £200 penalty. No points for late quarterly", NORM),
    ("  updates in 2026-27, or in your first year if you start in April 2026 or April 2027, or if you joined as a volunteer.", NORM),
    ("  Your HMRC online account shows your real points (they can also expire or be reset). Late PAYMENT is a separate penalty.", NORM),
    ("• Once you're using MTD, if your income is under the threshold for 3 tax years in a row you can choose to opt out (gov.uk).", NORM),
    ("• Some people are exempt (for example qualifying income of £20,000 or less, or no National Insurance number):", NORM),
    ("  see gov.uk 'Find out if you can get an exemption from Making Tax Digital for Income Tax'.", NORM),
    ("• HMRC should write to you if you need to start, but gov.uk says it's still your responsibility to check.", NORM),
    ("", NORM),
    ("IMPORTANT", BOLD),
    ("• This file is NOT Making Tax Digital software: it doesn't keep your digital records or send anything to HMRC. You'll need", NORM),
    ("  software that works with MTD (gov.uk 'Choose the right software'); some 'bridging' software can send from a spreadsheet.", NORM),
    ("• Rules and dates can change: check gov.uk before relying on them. It's not tax advice; ask an accountant if unsure.", NORM),
    ("", NORM),
    ("COLOUR KEY", BOLD),
    ("Blue text on yellow = type here.   Green = worked out (locked so it can't be typed over; Review > Unprotect Sheet, no password).", NORM),
    ("Pink = late, or something to fix.   Amber = due soon.   The example figures are made up: clear them first,", NORM),
    ("and clear the example check date in Settings (B5) so it uses today.", NORM),
    ("Don't insert, delete, sort or cut rows. To empty a cell, select it and press Delete.", NORM),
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
S.column_dimensions["A"].width = 46; S.column_dimensions["B"].width = 16; S.column_dimensions["C"].width = 70
S["A1"] = "Settings"; S["A1"].font = H1
YEARS_LIST = ",".join(ty(y) for y in TY)
rows = [(4, "Your name / business name", "Example Roofing", None, "", None),
        (5, "Check against this date (empty = today)", D(2026, 12, 18), DATE,
         "Deadlines on or before this date are past. The example uses 18/12/2026: clear it to use today.",
         '=IF(ISERROR(B5),INT(TODAY()),IF(AND(ISNUMBER(B5),B5>=36526,B5<=73051),INT(B5),INT(TODAY())))'),
        (6, "Update periods: Standard or Calendar", "Standard", None,
         "Standard = to 5 July, 5 Oct, 5 Jan, 5 Apr. Calendar = to 30 June, 30 Sept, 31 Dec, 31 Mar. Same deadlines.",
         '=IF(ISERROR(B6),0,IF(LOWER(TRIM(B6&""))="calendar",1,0))'),
        (7, "'Due soon' means within (days)", 30, "0", "Amber on the Deadlines tab.",
         '=IF(ISERROR(B7),30,IF(AND(ISNUMBER(B7),B7>=0,B7<=366),INT(B7),30))'),
        (8, "Plan from this tax year (optional)", None, "@",
         "Only if you're joining early as a volunteer (e.g. 2026-27). Empty = from the year you must start.",
         f'=IF(ISERROR(B8),"",IF(TRIM(B8&"")="","",IFERROR(IF(AND(VALUE(LEFT(TRIM(B8&""),4))>={TY[0]},VALUE(LEFT(TRIM(B8&""),4))<={TY[-1]},'
         f'VALUE(LEFT(TRIM(B8&""),4))=INT(VALUE(LEFT(TRIM(B8&""),4)))),VALUE(LEFT(TRIM(B8&""),4)),""),"")))'),
        (9, "Threshold for 2024-25 income £", 50000, GBP, "Over this -> MTD from 6 April 2026 (gov.uk).",
         '=IF(ISERROR(B9),50000,IF(AND(ISNUMBER(B9),B9>=0),B9,50000))'),
        (10, "Threshold for 2025-26 income £", 30000, GBP, "Over this -> MTD from 6 April 2027 (gov.uk).",
         '=IF(ISERROR(B10),30000,IF(AND(ISNUMBER(B10),B10>=0),B10,30000))'),
        (11, "Threshold for 2026-27 income £", 20000, GBP, "Over this -> MTD from 6 April 2028 (gov.uk).",
         '=IF(ISERROR(B11),20000,IF(AND(ISNUMBER(B11),B11>=0),B11,20000))'),
        (12, "Threshold for 2027-28 income onwards £", 20000, GBP,
         "£20,000 for 2026-27 and later years (and £20,000 or less is exempt, gov.uk). Change it only if gov.uk does.",
         '=IF(ISERROR(B12),20000,IF(AND(ISNUMBER(B12),B12>=0),B12,20000))')]
S["E3"] = "Used (hidden)"
for r, lab, v, fmt, note, used in rows:
    S[f"A{r}"] = lab; S[f"C{r}"] = note; S[f"C{r}"].font = GREY
    c = S[f"B{r}"]; c.font = BLUE; c.fill = INFILL; c.border = BOX; c.protection = UNLOCK
    if v is not None:
        c.value = v
    if fmt:
        c.number_format = fmt
    if used:
        S[f"E{r}"] = used
        if fmt and fmt != "@":
            S[f"E{r}"].number_format = fmt
S.column_dimensions["E"].hidden = True
ASAT = "Settings!$E$5"; CAL = "Settings!$E$6"; SOON = "Settings!$E$7"; PLAN = "Settings!$E$8"
MREF = "Settings!$E$16"; SREF = "Settings!$E$17"
dvp = DataValidation(type="list", formula1='"Standard,Calendar"', allow_blank=True, showErrorMessage=True,
                     errorTitle="Periods", error="Choose Standard or Calendar.")
S.add_data_validation(dvp); dvp.add("B6")
dvy = DataValidation(type="list", formula1=f'"{YEARS_LIST}"', allow_blank=True, showErrorMessage=True,
                     errorTitle="Tax year", error="Choose a tax year from the list, or leave it empty.")
S.add_data_validation(dvy); dvy.add("B8")
dvd = DataValidation(type="date", operator="between", formula1="36526", formula2="73051", allow_blank=True,
                     showErrorMessage=True, errorTitle="Date", error="Type a date, or leave it empty.")
S.add_data_validation(dvd); dvd.add("B5")
S["A14"] = "CHECKS"; S["A14"].font = BOLD
S["B14"] = "=" + chain([
    ("OR(ISERROR(B5),ISERROR(B6),ISERROR(B7),ISERROR(B8),ISERROR(B9),ISERROR(B10),ISERROR(B11),ISERROR(B12))", '"ERROR VALUE: RETYPE IT"'),
    (date_bad("B5"), '"CHECK DATE: A REAL DATE OR EMPTY"'),
    ('AND(LOWER(TRIM(B6&""))<>"standard",LOWER(TRIM(B6&""))<>"calendar")', '"UPDATE PERIODS: STANDARD OR CALENDAR"'),
    ('OR(NOT(ISNUMBER(B7)),N(B7)<0,N(B7)>366)', '"DUE SOON: A NUMBER OF DAYS, 0 TO 366"'),
    (f'AND(TRIM(B8&"")<>"",E8="")', f'"PLAN FROM: A TAX YEAR FROM {ty(TY[0])} TO {ty(TY[-1])}, OR EMPTY"'),
    ('OR(NOT(ISNUMBER(B9)),N(B9)<0,NOT(ISNUMBER(B10)),N(B10)<0,NOT(ISNUMBER(B11)),N(B11)<0,NOT(ISNUMBER(B12)),N(B12)<0)',
     '"THRESHOLDS: AMOUNTS, 0 OR MORE"'),
    ('AND(E8<>"",E16<>"",N(E8)>N(E16))', '"PLAN FROM IS AFTER THE YEAR YOU MUST START: CLEAR IT (THE EARLIER YEAR IS USED)"'),
], '"All OK"')
S["B14"].font = BOLD
S.conditional_formatting.add("B14", FormulaRule(formula=['$B$14<>"All OK"'], fill=PINK))
S["D16"] = "Must start (tax year starting)"; S["D17"] = "Deadlines from (tax year starting)"
S.print_area = "A1:C14"

# Income
W = wb.create_sheet("Income")
W["A1"] = "Income: does Making Tax Digital for Income Tax apply to you?"; W["A1"].font = H1
W["A2"] = ("Each tax year runs 6 April to 5 April. Figures BEFORE expenses. Type 0 for none. The year you're in can be an estimate."
           " Started trading part-way through a year? Type the months (it's scaled up to a full year, as HMRC does).")
W["A2"].font = GREY
W["A3"] = ("Count: all your sole-trader businesses' income, and property income (your share if jointly owned; if you only had the"
           " property for part of the year, scale it up to a full year yourself). Don't count: wages, partnership profit share, dividends, pensions.")
W["A3"].font = GREY
hd = ["Tax year", "Self-employment\nturnover £", "Months trading\n(empty = 12)", "Property income £\n(your share)", "Notes",
      "Qualifying\nincome £", "Test: over £", "Means MTD from", "Status"]
wd = [10, 16, 13, 17, 28, 14, 12, 15, 62]
for j, (h, w) in enumerate(zip(hd, wd), 1):
    c = W.cell(row=5, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
    c.alignment = Alignment(wrap_text=True, vertical="center"); W.column_dimensions[CL_(j)].width = w
W.row_dimensions[5].height = 32
hl = ["y", "any", "moved", "check", "ok", "known", "q", "th", "over", "fromyr", "started", "ended", "missing",
      "optout", "status", "chart q", "typed over", "decides"]
Hc = {h: CL_(11 + i) for i, h in enumerate(hl)}
for h, col in Hc.items():
    W[f"{col}5"] = "h: " + h; W[f"{col}5"].font = GREY
for r in range(I1, I2 + 1):
    y = Y0 + r - I1
    g = {h: f"{c}{r}" for h, c in Hc.items()}
    W[f"A{r}"] = ty(y)
    W[g["y"]] = y
    W[g["any"]] = f'=IFERROR(IF(SUMPRODUCT(LEN(TRIM(B{r}:E{r})))>0,1,0),1)'
    W[g["moved"]] = ("=IFERROR(IF(AND(" + ",".join(f"ROW({c}{r})=ROW(),COLUMN({c}{r})={i}" for i, c in enumerate("ABCDE", 1))
                     + "),0,1),1)")
    W[g["check"]] = "=" + chain([
        (f"SUMPRODUCT(--ISERROR(B{r}:E{r}))>0", '"ERROR VALUE IN ROW: RETYPE IT"'),
        (f'{g["moved"]}<>0', '"ROW WAS CUT OR DRAGGED: UNDO IT (CTRL+Z)"'),
        (num_bad(f"B{r}"), '"TURNOVER: A NUMBER, 0 OR MORE (BEFORE EXPENSES)"'),
        (f'OR(AND(TRIM(C{r}&"")<>"",NOT(ISNUMBER(C{r}))),N(C{r})<0,N(C{r})>12,N(C{r})<>INT(N(C{r})),AND(TRIM(C{r}&"")<>"",N(C{r})=0))',
         '"MONTHS TRADING: WHOLE MONTHS, 1 TO 12 (OR EMPTY)"'),
        (f'AND(TRIM(C{r}&"")<>"",{blank(f"B{r}")})', '"MONTHS TYPED BUT NO TURNOVER: TYPE THE TURNOVER"'),
        (num_bad(f"D{r}"), '"PROPERTY INCOME: A NUMBER, 0 OR MORE (BEFORE EXPENSES)"'),
    ], '"OK"')
    W[g["ok"]] = f'=IF({g["check"]}="OK",1,0)'
    W[g["known"]] = f'=IF({g["ok"]}=0,0,IF(OR(NOT({blank(f"B{r}")}),NOT({blank(f"D{r}")})),1,0))'
    W[g["q"]] = f'=IF({g["known"]}=1,ROUND(N(B{r})*12/IF({blank(f"C{r}")},12,N(C{r}))+N(D{r}),2),0)'
    thref = {2024: "Settings!$E$9", 2025: "Settings!$E$10", 2026: "Settings!$E$11"}.get(y, "Settings!$E$12")
    W[g["th"]] = f"={thref}"
    W[g["over"]] = f'=IF({g["known"]}=0,0,IF({g["q"]}>{g["th"]},1,0))'
    W[g["fromyr"]] = f'=IF({g["over"]}=1,{y + 2},"")'
    W[g["started"]] = f'=IF({ASAT}>=DATE({y},4,6),1,0)'
    W[g["ended"]] = f'=IF({ASAT}>DATE({y + 1},4,5),1,0)'
    W[g["missing"]] = f'=IF({g["ok"]}=0,0,IF(AND({g["known"]}=0,{g["started"]}=1),1,0))'
    W[g["decides"]] = f'=IF({MREF}="",0,IF({y + 2}=N({MREF}),1,0))'
    # opt-out: 3 tax years in a row, all while in MTD (year >= start year), all ended, all not over
    if r >= I1 + 2:
        conds = ",".join(f'{Hc["known"]}{rr}=1,{Hc["over"]}{rr}=0,{Hc["ended"]}{rr}=1' for rr in (r, r - 1, r - 2))
        W[g["optout"]] = f'=IF({MREF}="",0,IF({y - 2}<N({MREF}),0,IF(AND({conds}),1,0)))'
    else:
        W[g["optout"]] = "=0"
    est = f'IF(AND({g["known"]}=1,{g["ended"]}=0)," (estimate: the year isn\'t over)","")'
    W[g["status"]] = "=" + chain([
        (f'{g["ok"]}=0', g["check"]),
        (f'AND({g["known"]}=0,{g["started"]}=1)', '"TYPE THE FIGURES (0 IF NONE; AN ESTIMATE IF THE YEAR ISN\'T OVER)"'),
        (f'{g["known"]}=0', '""'),
        (f'{g["optout"]}=1', '"Not over the threshold for 3 tax years in a row since you started MTD: you may be able to opt out (check gov.uk)"'),
        (f'AND({MREF}<>"",{y + 2}>{MREF})', f'IF(DATE(N({MREF}),4,6)>{ASAT},"MTD already starts 6 April "&{MREF}&" (an earlier year decided it)",'
                                            f'"Already in MTD (since 6 April "&{MREF}&")")&{est}'),
        (f'{g["over"]}=1', f'"OVER £"&TEXT({g["th"]},"#,##0")&": MTD from 6 April {y + 2}"&IF({ASAT}>=DATE({y + 2},4,6),'
                           f'" (that date has passed: you can still sign up, gov.uk)","")&{est}'),
    ], f'"Not over £"&TEXT({g["th"]},"#,##0")&{est}')
    W[g["chart q"]] = f'={g["q"]}'
    outs = {"F": f'IF({g["known"]}=1,{g["q"]},"")', "G": g["th"], "H": f'IF({g["decides"]}=1,DATE({y + 2},4,6),"")', "I": g["status"]}
    for colL, fml in outs.items():
        W[f"{colL}{r}"] = "=" + fml
    W[g["typed over"]] = ("=IFERROR(IF(OR(" + ",".join(f'{c}{r}&""<>({fml})&""' for c, fml in outs.items())
                          + f',A{r}&""<>"{ty(y)}"),1,0),1)')
    W[f"A{r}"].font = BOLD; W[f"A{r}"].border = BOX
    for col in "BCDE":
        c = W[f"{col}{r}"]; c.font = BLUE; c.fill = INFILL; c.border = BOX; c.protection = UNLOCK
    for col in "FGHI":
        c = W[f"{col}{r}"]; c.fill = OUTFILL; c.border = BOX
    for col in "BDFG":
        W[f"{col}{r}"].number_format = GBP
    W[f"C{r}"].number_format = "0"
    W[f"H{r}"].number_format = DATE
    W[g["chart q"]].number_format = GBP; W[g["th"]].number_format = GBP
    for col in Hc.values():
        W[f"{col}{r}"].font = GREY
    W.row_dimensions[r].height = 18
W.column_dimensions.group(Hc["y"], Hc["decides"], hidden=True)
W.freeze_panes = "B6"
W.conditional_formatting.add(f"I{I1}:I{I2}", FormulaRule(formula=[f'AND($I{I1}<>"",EXACT(UPPER($I{I1}),$I{I1}))'], fill=PINK))
W.conditional_formatting.add(f"I{I1}:I{I2}", FormulaRule(formula=[f'LEFT($I{I1},4)="OVER"'], fill=AMBER))
dva = DataValidation(type="decimal", operator="between", formula1="0", formula2="100000000", allow_blank=True,
                     showErrorMessage=True, errorTitle="Amount", error="An amount, 0 or more (before expenses).")
W.add_data_validation(dva); dva.add(f"B{I1}:B{I2}"); dva.add(f"D{I1}:D{I2}")
dvm = DataValidation(type="whole", operator="between", formula1="1", formula2="12", allow_blank=True,
                     showErrorMessage=True, errorTitle="Months", error="Whole months, 1 to 12, or leave it empty.")
W.add_data_validation(dvm); dvm.add(f"C{I1}:C{I2}")
W.page_setup.orientation = "landscape"; W.page_setup.fitToWidth = 1; W.page_setup.fitToHeight = 1
W.sheet_properties.pageSetUpPr.fitToPage = True
W.print_area = f"A1:I{I2}"
protect(W)
ex = {I1: (41800, None, None, "From my 2024-25 return"), I1 + 1: (36400, None, 4800, "Half share of a rented flat (before expenses)"),
      I1 + 2: (44000, None, 5000, "Estimate: the year isn't over")}
for r, (b, m_, d, n_) in ex.items():
    for colL, v in zip("BCDE", (b, m_, d, n_)):
        if v is not None:
            W[f"{colL}{r}"] = v

def icol(h):
    c = Hc[h]
    return f"Income!${c}${I1}:${c}${I2}"


S["E16"] = f'=IF(COUNT({icol("fromyr")})=0,"",MIN({icol("fromyr")}))'
S["E17"] = f'=IF({PLAN}="",E16,IF(E16="",{PLAN},MIN({PLAN},E16)))'
protect(S)

# Deadlines
T = wb.create_sheet("Deadlines")
T["A1"] = "Deadlines: quarterly updates and tax returns"; T["A1"].font = H1
T["A2"] = ('="Checked against "&TEXT(' + ASAT + ',"dd/mm/yyyy")&". "&IF(' + CAL + '=1,"Calendar","Standard")&" update periods. "&'
           'IF(' + SREF + '="","No start year yet (see the Dashboard).","Your deadlines start in tax year "&' + SREF
           + '&"-"&RIGHT(' + SREF + '+1,2)&".")&" Type the date you send each one."')
T["A2"].font = GREY
T["A3"] = ("Each update covers from the start of the tax year to the end of that period; you can send one up to 10 days early if nothing"
           " else will come in. You send one for EACH business (e.g. your trade AND a rental): note each in Notes (gov.uk).")
T["A3"].font = GREY
hd = ["Tax year", "What", "Covers from", "Covers to", "Deadline", "Date sent", "Notes", "If it's late", "Status"]
wd = [10, 19, 12, 12, 12, 13, 22, 30, 50]
for j, (h, w) in enumerate(zip(hd, wd), 1):
    c = T.cell(row=5, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
    c.alignment = Alignment(wrap_text=True, vertical="center"); T.column_dimensions[CL_(j)].width = w
T.row_dimensions[5].height = 30
dl_ = ["y", "n", "any", "moved", "inplan", "vol", "pfrom", "pto", "dl", "sent", "check", "ok", "late", "point", "pointtxt",
       "status", "pending", "latecount", "pointcount", "typed over"]
Dc = {h: CL_(11 + i) for i, h in enumerate(dl_)}
for h, col in Dc.items():
    T[f"{col}5"] = "h: " + h; T[f"{col}5"].font = GREY
for k, y in enumerate(TY):
    for n in range(1, 6):
        r = T1 + 5 * k + n - 1
        g = {h: f"{c}{r}" for h, c in Dc.items()}
        T[f"A{r}"] = ty(y); T[f"B{r}"] = WHAT[n - 1]
        T[g["y"]] = y; T[g["n"]] = n
        T[g["any"]] = f'=IFERROR(IF(SUMPRODUCT(LEN(TRIM(F{r}:G{r})))>0,1,0),1)'
        T[g["moved"]] = f"=IFERROR(IF(AND(ROW(F{r})=ROW(),COLUMN(F{r})=6,ROW(G{r})=ROW(),COLUMN(G{r})=7),0,1),1)"
        T[g["inplan"]] = f'=IF({SREF}="",0,IF({y}>={SREF},1,0))'
        T[g["vol"]] = f'=IF({g["inplan"]}=0,0,IF({MREF}="",1,IF({y}<{MREF},1,0)))'
        if n == 5:
            T[g["pfrom"]] = f"=DATE({y},4,6)"; T[g["pto"]] = f"=DATE({y + 1},4,5)"; T[g["dl"]] = f"=DATE({y + 2},1,31)"
        else:
            std_to = [f"DATE({y},7,5)", f"DATE({y},10,5)", f"DATE({y + 1},1,5)", f"DATE({y + 1},4,5)"][n - 1]
            cal_to = [f"DATE({y},6,30)", f"DATE({y},9,30)", f"DATE({y},12,31)", f"DATE({y + 1},3,31)"][n - 1]
            T[g["pfrom"]] = f"=IF({CAL}=1,DATE({y},4,1),DATE({y},4,6))"
            T[g["pto"]] = f"=IF({CAL}=1,{cal_to},{std_to})"
            T[g["dl"]] = "=" + [f"DATE({y},8,7)", f"DATE({y},11,7)", f"DATE({y + 1},2,7)", f"DATE({y + 1},5,7)"][n - 1]
        T[g["sent"]] = f'=IF(ISERROR(F{r}),"",IF({blank(f"F{r}")},"",IF(ISNUMBER(F{r}),INT(F{r}),"")))'
        early = (f'N({g["sent"]})<{g["pto"]}+1' if n == 5 else f'N({g["sent"]})<{g["pto"]}-10')
        early_msg = ('"SENT BEFORE THE TAX YEAR ENDED: CHECK THE DATE"' if n == 5
                     else '"SENT MORE THAN 10 DAYS BEFORE THE PERIOD ENDS: CHECK THE DATE"')
        T[g["check"]] = "=" + chain([
            (f"SUMPRODUCT(--ISERROR(F{r}:G{r}))>0", '"ERROR VALUE: RETYPE IT"'),
            (f'{g["moved"]}<>0', '"A CELL WAS CUT OR DRAGGED HERE: UNDO IT (CTRL+Z)"'),
            (date_bad(f"F{r}"), '"DATE SENT: A REAL DATE OR EMPTY"'),
            (f'AND({g["inplan"]}=0,{g["sent"]}<>"")', '"DATE TYPED BUT THIS IS BEFORE YOUR MTD START: CHECK"'),
            (f'AND({g["sent"]}<>"",N({g["sent"]})>{ASAT})', '"DATE SENT IS AFTER THE CHECK DATE: CHECK IT"'),
            (f'AND({g["sent"]}<>"",{early})', early_msg),
        ], '"OK"')
        T[g["ok"]] = f'=IF({g["check"]}="OK",1,0)'
        # days late: sent late, or not sent and the deadline has passed
        T[g["late"]] = (f'=IF(OR({g["ok"]}=0,{g["inplan"]}=0),0,IF({g["sent"]}<>"",MAX(0,{g["sent"]}-{g["dl"]}),'
                        f'MAX(0,{ASAT}-{g["dl"]})))')
        if n == 5:
            T[g["point"]] = f'=IF({g["inplan"]}=0,0,1)'
            T[g["pointtxt"]] = (f'=IF({g["inplan"]}=0,"",IF({g["vol"]}=1,"Penalty point (£200 at 4 points; 2 while you\'re a volunteer)",'
                                f'"Penalty point (£200 at 4 points)"))')
        else:
            T[g["point"]] = (f'=IF({g["inplan"]}=0,0,IF({g["vol"]}=1,0,IF({y}=2026,0,IF(AND({y}={MREF},OR({MREF}=2026,{MREF}=2027)),0,1))))')
            T[g["pointtxt"]] = (f'=IF({g["inplan"]}=0,"",IF({g["vol"]}=1,"No penalty point (volunteer)",IF({y}=2026,'
                                f'"No penalty point (none in 2026-27)",IF(AND({y}={MREF},OR({MREF}=2026,{MREF}=2027)),'
                                f'"No penalty point (your first year)","Penalty point (£200 at 4 points)"))))')
        days_to = f'{g["dl"]}-{ASAT}'
        T[g["status"]] = "=" + chain([
            (f'{g["ok"]}=0', g["check"]),
            (f'{g["inplan"]}=0', f'IF({SREF}="","","Before your MTD start")'),
            (f'AND({g["sent"]}<>"",{g["late"]}=0)', '"Sent on time"'),
            (f'{g["sent"]}<>""', f'"Sent late ("&{g["late"]}&IF({g["late"]}=1," day"," days")&")"&IF({g["point"]}=1,": may give a penalty point","")'
                             f'&IF({g["late"]}>90,". Over 90 days: is the year right?","")'),
            (f'{g["late"]}>0', f'"LATE: send it now ("&{g["late"]}&IF({g["late"]}=1," day"," days")&" late)"&IF({g["point"]}=1,": may give a penalty point","")'),
            (f'{ASAT}<={g["pto"]}', f'"Due "&TEXT({g["dl"]},"dd/mm/yyyy")&" (in "&({days_to})&IF(({days_to})=1," day"," days")&"). Period ends "&TEXT({g["pto"]},"dd/mm/yyyy")'),
        ], f'"Ready to send: due "&TEXT({g["dl"]},"dd/mm/yyyy")&IF(({days_to})=0," (today)"," (in "&({days_to})&IF(({days_to})=1," day)"," days)"))')
        T[g["pending"]] = f'=IF(AND({g["ok"]}=1,{g["inplan"]}=1,{g["sent"]}="",{g["dl"]}>={ASAT}),{g["dl"]}+{n}/10,"")'
        T[g["latecount"]] = f'=IF(AND({g["ok"]}=1,{g["inplan"]}=1,{g["sent"]}="",{g["late"]}>0),1,0)'
        T[g["pointcount"]] = f'=IF(AND({g["late"]}>0,{g["point"]}=1),1,0)'
        outs = {"C": f'IF({g["inplan"]}=1,{g["pfrom"]},"")', "D": f'IF({g["inplan"]}=1,{g["pto"]},"")',
                "E": f'IF({g["inplan"]}=1,{g["dl"]},"")', "H": g["pointtxt"], "I": g["status"]}
        for colL, fml in outs.items():
            T[f"{colL}{r}"] = "=" + fml
        T[g["typed over"]] = ("=IFERROR(IF(OR(" + ",".join(f'{c}{r}&""<>({fml})&""' for c, fml in outs.items())
                              + f',A{r}&""<>"{ty(y)}",B{r}&""<>"{WHAT[n - 1]}"),1,0),1)')
        T[f"A{r}"].border = BOX; T[f"B{r}"].border = BOX
        if n == 5:
            T[f"B{r}"].font = BOLD
        for col in "FG":
            c = T[f"{col}{r}"]; c.font = BLUE; c.fill = INFILL; c.border = BOX; c.protection = UNLOCK
        for col in "CDEHI":
            c = T[f"{col}{r}"]; c.fill = OUTFILL; c.border = BOX
        for col in "CDEF":
            T[f"{col}{r}"].number_format = DATE
        T[f"H{r}"].font = SMALLF
        for h in ("pfrom", "pto", "dl", "sent"):
            T[g[h]].number_format = DATE
        for col in Dc.values():
            T[f"{col}{r}"].font = GREY
        if n == 5:
            for col in "ABCDEHI":
                T[f"{col}{r}"].border = Border(left=thin, right=thin, top=thin, bottom=Side(style="medium", color="1F3864"))
T.column_dimensions.group(Dc["y"], Dc["typed over"], hidden=True)
T.freeze_panes = "C6"
T.conditional_formatting.add(f"A{T1}:E{T2}", FormulaRule(formula=[f'$I{T1}="Before your MTD start"'], fill=GREYFILL))
T.conditional_formatting.add(f"I{T1}:I{T2}", FormulaRule(formula=[f'AND($I{T1}<>"",EXACT(UPPER($I{T1}),$I{T1}))'], fill=PINK))
T.conditional_formatting.add(f"I{T1}:I{T2}", FormulaRule(formula=[f'LEFT($I{T1},4)="LATE"'], fill=PINK))
T.conditional_formatting.add(f"I{T1}:I{T2}", FormulaRule(formula=[f'AND(${Dc["pending"]}{T1}<>"",INT(N(${Dc["pending"]}{T1}))-{ASAT}<={SOON})'], fill=AMBER))
dvs = DataValidation(type="date", operator="between", formula1="36526", formula2="73051", allow_blank=True,
                     showErrorMessage=True, errorTitle="Date sent", error="Type the date you sent it, or leave it empty.")
T.add_data_validation(dvs); dvs.add(f"F{T1}:F{T2}")
T.print_title_rows = "5:5"; T.page_setup.orientation = "landscape"
T.page_setup.fitToWidth = 1; T.page_setup.fitToHeight = 0; T.sheet_properties.pageSetUpPr.fitToPage = True
T.print_area = f"A1:I{T2}"
protect(T)


def tcol(h):
    c = Dc[h]
    return f"Deadlines!${c}${T1}:${c}${T2}"


# Dashboard
Db = wb.create_sheet("Dashboard", 1)
for c_, w in zip("ABCDEF", [36, 22, 16, 16, 26, 4]):
    Db.column_dimensions[c_].width = w
Db["A1"] = '="Making Tax Digital for Income Tax"&IF(ISERROR(Settings!B4),"",IF(TRIM(Settings!B4&"")="",""," - "&TRIM(Settings!B4&"")))'
Db["A1"].font = H1
Db["A2"] = ('="Checked against "&TEXT(' + ASAT + ',"dd/mm/yyyy")&IF(ISERROR(Settings!B5),"",IF(TRIM(Settings!B5&"")<>""," (a fixed date: clear Settings B5 to use today)",""))'
            '&". Rules from gov.uk, checked 19/12/2026."')
Db["A2"].font = GREY
M = MREF
mrow = f'MATCH({M}-2,{icol("y")},0)'
inc_prob = f'SUMPRODUCT(({icol("check")}<>"OK")*1)'
Db["K4"] = f'=IF({M}="",0,SUMPRODUCT(({icol("missing")}=1)*({icol("y")}+2<N({M}))))'
Db["K5"] = f'=SUM({icol("missing")})'
Db["K6"] = f'=IF({M}="",0,INDEX({icol("ended")},{mrow}))'
Db["A4"] = "=" + chain([
    ('Settings!B14<>"All OK"', '"Fix Settings first: "&Settings!B14'),
    (f'{inc_prob}>0', '"Fix the Income tab first: see its Status column."'),
    (f'AND({M}="",INDEX({icol("known")},1)=0)', f'"Type your income on the Income tab (start with {ty(Y0)})."'),
    (f'AND({M}="",K5>0)', '"CAN\'T TELL YET: "&K5&" tax year(s) on the Income tab have no figures. Type them (0 if none, an estimate for this year)."'),
    (f'AND({M}<>"",DATE(N({M}),4,6)<={ASAT})', f'"YES: you should be using MTD for Income Tax since 6 April "&{M}&". If you haven\'t signed up, you still can (gov.uk)."'),
    (f'{M}<>""', f'"YES: you\'ll need MTD for Income Tax from 6 April "&{M}&" (in "&(DATE(N({M}),4,6)-{ASAT})&" days)."'),
], '"NOT on the figures you\'ve typed. Check again each year: the threshold falls to £20,000 for 2026-27 income."')
Db.merge_cells("A4:E5"); Db["A4"].font = BIG; Db["A4"].alignment = Alignment(wrap_text=True, vertical="center")
Db["A4"].fill = OUTFILL; Db["A4"].border = BOX
Db.row_dimensions[4].height = 24; Db.row_dimensions[5].height = 24
Db.conditional_formatting.add("A4", FormulaRule(formula=['OR(LEFT($A$4,3)="Fix",LEFT($A$4,3)="CAN")'], fill=PINK))
Db.conditional_formatting.add("A4", FormulaRule(formula=['LEFT($A$4,3)="YES"'], fill=AMBER))
nxt = f'IF(COUNT({tcol("pending")})=0,"",MATCH(MIN({tcol("pending")}),{tcol("pending")},0))'
Db["K10"] = "=" + nxt
pk = lambda c_: f"INDEX(Deadlines!${c_}${T1}:${c_}${T2},$K$10)"
pkd = f'INDEX({tcol("dl")},$K$10)'
kf = [
    (7, "MTD for Income Tax from", f'=IF({M}="","Not on your figures",DATE(N({M}),4,6))'),
    (8, "Why", f'=IF({M}="",IF(K5>0,K5&" tax year(s) on the Income tab have no figures yet",""),'
               f'INDEX(Income!$A${I1}:$A${I2},{mrow})&" qualifying income £"&TEXT(INDEX({icol("q")},{mrow}),IF(INDEX({icol("q")},{mrow})-INDEX({icol("th")},{mrow})<1,"#,##0.00","#,##0"))'
               f'&" is over £"&TEXT(INDEX({icol("th")},{mrow}),"#,##0")&IF(K6=0," (an estimate)",""))'),
    (9, "Could it be earlier?", f'=IF(K4>0,"Yes: "&K4&" earlier tax year(s) have no figures: type them",IF({M}="","","No (on the figures typed)"))'),
    (10, "Next MTD deadline", f'=IF($K$10="",IF({SREF}="","",IF(N({SREF})>{TY[-1]},"Your deadlines start in "&{SREF}&"-"&RIGHT({SREF}+1,2)&": after the years in this file","None left in this file")),{pk("B")}&", "&{pk("A")}&": "'
                          f'&TEXT({pkd},"dd/mm/yyyy")&IF({pkd}={ASAT}," (today)"," (in "&({pkd}-{ASAT})&IF({pkd}-{ASAT}=1," day)"," days)")))'),
    (11, "Late and not sent yet", f'=SUM({tcol("latecount")})'),
    (12, "Late ones that may give a penalty point", f'=SUM({tcol("pointcount")})'),
    (13, "Your update periods", f'=IF({CAL}=1,"Calendar: to 30 June, 30 Sept, 31 Dec, 31 Mar","Standard: to 5 July, 5 Oct, 5 Jan, 5 Apr")'),
    (14, "Last normal Self Assessment return", f'=IF({SREF}="","",(N({SREF})-1)&"-"&RIGHT({SREF},2)&", due 31/01/"&(N({SREF})+1)'
                                               f'&IF(AND({M}<>"",N({SREF})<N({M}))," (you\'re starting early as a volunteer)",""))'),
    (15, "Next normal Self Assessment return", f'=IF(OR({SREF}="",K15<N({SREF})),K15&"-"&RIGHT(K15+1,2)&", due 31/01/"&(K15+2)'
                                               f'&IF(DATE(K15+2,1,31)={ASAT}," (today)"," (in "&(DATE(K15+2,1,31)-{ASAT})&" days)"),"None: MTD from then on")'),
]
for r, lab, f_ in kf:
    Db[f"A{r}"] = lab; Db[f"B{r}"] = f_
    Db.merge_cells(f"B{r}:E{r}")
    c = Db[f"B{r}"]; c.fill = OUTFILL; c.border = BOX; c.font = BOLD; c.alignment = Alignment(horizontal="left")
Db["B7"].number_format = DATE; Db["B11"].number_format = "0"; Db["B12"].number_format = "0"
Db.conditional_formatting.add("B11", FormulaRule(formula=['N($B$11)>0'], fill=PINK))
Db.conditional_formatting.add("B12", FormulaRule(formula=['N($B$12)>0'], fill=PINK))
Db.conditional_formatting.add("B9", FormulaRule(formula=['LEFT($B$9,3)="Yes"'], fill=AMBER))
Db["K15"] = f'=IF({ASAT}<=DATE(YEAR({ASAT}),1,31),YEAR({ASAT})-2,YEAR({ASAT})-1)'
Db["A16"] = ('=IF(SUM(' + icol("optout") + ')>0,"Your income has been under the threshold for 3 tax years in a row since you started MTD: you may be able to opt out (check gov.uk).","")')
Db["A16"].font = BOLD
bar = BarChart(); bar.type = "col"; bar.title = "Qualifying income by tax year vs the threshold"; bar.height = 7.5; bar.width = 19
bar.add_data(Reference(W, min_col=11 + hl.index("chart q"), min_row=5, max_row=I2), titles_from_data=True)
bar.set_categories(Reference(W, min_col=1, min_row=I1, max_row=I2))
bar.y_axis.numFmt = '£#,##0'; bar.gapWidth = 60
ln = LineChart()
ln.add_data(Reference(W, min_col=11 + hl.index("th"), min_row=5, max_row=I2), titles_from_data=True)
ln.series[0].tx = SeriesLabel(v="Threshold for that year"); ln.series[0].smooth = False
bar.series[0].tx = SeriesLabel(v="Qualifying income £")
ln.y_axis.axId = 100; ln.series[0].graphicalProperties.line.solidFill = "C00000"; ln.series[0].graphicalProperties.line.width = 28000
bar += ln
bar.visible_cells_only = False
bar.roundedCorners = False; bar.legend.position = "b"; bar.legend.overlay = False; bar.title.overlay = False
bar.x_axis.delete = False; bar.y_axis.delete = False
Db.add_chart(bar, "A17")
NB = 33
notes = ["THE RULES (gov.uk, 19/12/2026) – see Start Here for more",
         "• Over £50,000 in 2024-25 -> from 6 April 2026. Over £30,000 in 2025-26 -> from 6 April 2027. Over £20,000 in 2026-27 -> from April 2028.",
         "• Counts: self-employment + property income before expenses. Not: wages, partnership share, dividends, pensions.",
         "• Updates due 7 Aug, 7 Nov, 7 Feb, 7 May; tax return 31 Jan. Late: penalty points, £200 at 4 (some exceptions).",
         "• This file is NOT MTD software: it doesn't keep digital records or send anything to HMRC."]
for i, t in enumerate(notes):
    Db[f"A{NB + i}"] = t; Db[f"A{NB + i}"].font = BOLD if i == 0 else SMALLF
CK = NB + len(notes) + 1
Db[f"A{CK}"] = "CHECKS"; Db[f"A{CK}"].font = BOLD; Db[f"A{CK}"].alignment = Alignment(vertical="top")
tprob = f'SUMPRODUCT(({tcol("check")}<>"OK")*1)'
Db[f"K{CK}"] = ('=IF(Settings!B14<>"All OK","Settings: "&Settings!B14&" ","")'
                f'&IF({inc_prob}>0,{inc_prob}&" Income row(s) need fixing: see its Status column. ","")'
                f'&IF({tprob}>0,{tprob}&" Deadlines row(s) need fixing: see its Status column. ","")'
                f'&IF(OR(ROWS(Income!$A$1:$A${I2})<>{I2},ROWS(Deadlines!$A$1:$A${T2})<>{T2}),"Rows were inserted or deleted: undo it (Ctrl+Z). ","")'
                f'&IF(OR(COUNT({icol("any")})<>{I2 - I1 + 1},COUNT({tcol("any")})<>{T2 - T1 + 1}),"A row has lost its formulas (cut or cleared): undo it or get a fresh copy. ","")'
                f'&IF(SUM(L4:L16),"A Dashboard figure has been typed over: undo it or get a fresh copy. ","")'
                f'&IF(SUM({icol("typed over")})+SUM({tcol("typed over")})>0,"A green (worked-out) cell has been typed over: undo it. ","")'
                f'&IF(COUNTA(Income!$A${I2 + 1}:$I$1048576)+COUNTA(Deadlines!$A${T2 + 1}:$I$1048576)>0,"Something is typed below the tables: it isn\'t counted. ","")')
Db.merge_cells(f"B{CK}:E{CK + 1}"); Db[f"B{CK}"] = f'=IF(K{CK}="","All OK",TRIM(K{CK}))'
Db[f"B{CK}"].font = BOLD; Db[f"B{CK}"].border = BOX; Db[f"B{CK}"].alignment = Alignment(wrap_text=True, vertical="top")
Db.row_dimensions[CK].height = 30; Db.row_dimensions[CK + 1].height = 30
Db.conditional_formatting.add(f"B{CK}", FormulaRule(formula=[f'$B${CK}<>"All OK"'], fill=PINK))
Db[f"A{CK + 2}"] = "Only as good as what you type. Rules can change: check gov.uk. Not tax advice; ask an accountant if unsure."
Db[f"A{CK + 2}"].font = GREY
for r in [4] + [x[0] for x in kf] + [16]:
    v = Db[f"{'A' if r in (4, 16) else 'B'}{r}"].value
    tgt = f"{'A' if r in (4, 16) else 'B'}{r}"
    Db[f"L{r}"] = f'=IFERROR(IF({tgt}&""<>({v[1:]})&"",1,0),1)'
for c_ in "KL":
    Db.column_dimensions[c_].hidden = True
Db[f"K{CK}"].font = GREY
Db.print_area = f"A1:E{CK + 2}"
Db.page_setup.orientation = "portrait"; Db.page_setup.fitToWidth = 1; Db.page_setup.fitToHeight = 1
Db.sheet_properties.pageSetUpPr.fitToPage = True
protect(Db)

for ws_ in wb.worksheets:
    ws_.page_setup.paperSize = 9
wb.active = 0
wb.save(OUT)
print("saved", OUT)
