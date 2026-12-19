"""Build product 38: True cost of an employee (UK 2026-27) vs a subcontractor, for small trades businesses.
Run: python3 build_empcost.py -> Employee-Cost-Calculator-UK.xlsx, then recalc with the xlsx skill's recalc.py.
Per person: yearly pay, minimum-wage check (age / apprentice), employer Class 1 NI (15% over £5,000; under-21s and apprentices
under 25 pay 0% up to £50,270), Employment Allowance shared across the team, auto-enrolment employer pension (3% of qualifying
earnings), total yearly cost, cost per hour actually worked (holiday paid but not worked), and a comparison with a subcontractor's
day rate for the same working hours. Worked out on yearly pay (payroll does it each pay period, so real figures can differ a little).
Sources (read 19/12/2026): gov.uk/guidance/rates-and-thresholds-for-employers-2026-to-2027 (updated 1 Dec 2026),
gov.uk/national-minimum-wage-rates, gov.uk/workplace-pensions-employers(/how-to-enrol-staff), gov.uk/holiday-entitlement-rights,
gov.uk/claim-employment-allowance/eligibility, gov.uk/statutory-sick-pay."""
import datetime as dt
import os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side, Protection
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
from openpyxl.utils import get_column_letter as CL_
from openpyxl.chart import BarChart, Reference
from openpyxl.chart.series import SeriesLabel

OUT = os.environ.get("OUT_XLSX") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "Employee-Cost-Calculator-UK.xlsx")
F = "Arial"
BLUE = Font(name=F, color="0000FF"); BOLD = Font(name=F, bold=True); NORM = Font(name=F)
H1 = Font(name=F, bold=True, size=16, color="1F3864"); H2 = Font(name=F, bold=True, color="FFFFFF")
GREY = Font(name=F, italic=True, color="595959", size=9); SMALLF = Font(name=F, size=9)
HFILL = PatternFill("solid", fgColor="1F3864"); INFILL = PatternFill("solid", fgColor="FFF2CC")
OUTFILL = PatternFill("solid", fgColor="E2EFDA"); PINK = PatternFill("solid", fgColor="FFC7CE")
AMBER = PatternFill("solid", fgColor="FFE699")
thin = Side(style="thin", color="BFBFBF"); BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
GBP = '£#,##0.00;-£#,##0.00;£0.00'; GBP0 = '£#,##0;-£#,##0;£0'
UNLOCK = Protection(locked=False)
P1, P2 = 6, 25      # 20 people


def chain(tests, final):
    out = final
    for t, m in reversed(tests):
        out = f"IF({t},{m},{out})"
    return out


def num_bad(c):
    return f'OR(AND(TRIM({c}&"")<>"",NOT(ISNUMBER({c}))),N({c})<0)'


def blank(c):
    return f'TRIM({c}&"")=""'


def protect(ws_):
    p_ = ws_.protection
    p_.sheet = True; p_.formatColumns = False; p_.formatRows = False; p_.formatCells = False


wb = Workbook()
s = wb.active; s.title = "Start Here"; s.column_dimensions["A"].width = 124
lines = [
    ("Employee Cost Calculator (UK, 2026-27) – what taking someone on really costs, and how it compares with a subcontractor", H1),
    ("For small trades businesses thinking about their first (or next) employee. Type each person's age, hourly rate and hours,", NORM),
    ("and it works out the yearly pay, employer's National Insurance, the Employment Allowance, the workplace pension, the total cost,", NORM),
    ("the cost per hour they actually work (holiday is paid but not worked), and what a subcontractor would cost for the same hours.", NORM),
    ("", NORM),
    ("HOW TO USE", BOLD),
    ("1. 'Settings': the 2026-27 rates are filled in from gov.uk. Say whether you can claim the Employment Allowance.", NORM),
    ("2. 'People': one row per person (or per job you're thinking of creating). Age, apprentice or not, hourly rate, hours a week,", NORM),
    ("   pension (Auto = enrolled if the rules say so), and optionally a subcontractor's day rate to compare with.", NORM),
    ("3. 'Dashboard': the team's yearly cost, what it's made of, and a chart.", NORM),
    ("", NORM),
    ("THE RULES IT USES (gov.uk, read 19 December 2026; tax year 6 April 2026 to 5 April 2027)", BOLD),
    ("• Employer's National Insurance: 15% of pay over £5,000 a year. Under-21s, and apprentices under 25, pay 0% up to £50,270.", NORM),
    ("• Employment Allowance: up to £10,500 a year off your employer's NI. A company whose only employee is its one director can't", NORM),
    ("  claim it, and only one company in a connected group can. Check gov.uk 'Employment Allowance' before relying on it.", NORM),
    ("• Minimum wage from 1 April 2026: £12.71 (21 and over), £10.85 (18–20), £8.00 (under 18), £8.00 (apprentice: under 19,", NORM),
    ("  or 19 and over in the first year of the apprenticeship).", NORM),
    ("• Workplace pension: staff aged 22 to State Pension age earning over £10,000 must be enrolled (also when someone turns 22 or", NORM),
    ("  goes over £10,000); you pay at least 3% of pay between £6,240 and £50,270 ('qualifying earnings'). Others can ask to join:", NORM),
    ("  if they earn over £6,240 (£120 a week) you must pay in for them too. The People Status shows that cost. Check The Pensions Regulator.", NORM),
    ("• Holiday: 5.6 weeks' paid holiday a year (28 days for a 5-day week; it can include bank holidays). Paid, but not worked.", NORM),
    ("  The legal minimum is capped at 28 days, so for someone working 6 days a week it's less than 5.6 weeks (Settings B20 is for everyone).", NORM),
    ("• Hours: under-18s can't work more than 40 hours a week (8 a day). Adults: 48 a week on average unless they opt out in writing.", NORM),
    ("• Paying yourself a salary through your own company? Add yourself as a row: your employer's NI uses part of the Employment", NORM),
    ("  Allowance too. Paid training (like an apprentice's college day) is counted as hours worked here.", NORM),
    ("", NORM),
    ("WHAT IT DOESN'T DO", BOLD),
    ("• It isn't payroll software and doesn't work out the employee's own tax or NI. Payroll works NI out each pay period, so", NORM),
    ("  real figures can differ a little from these yearly ones (for example with uneven pay).", NORM),
    ("• It leaves out other NI reliefs (for example for veterans and freeports), and sick pay (SSP 2026-27: £123.25 a week or 80% of", NORM),
    ("  average weekly earnings, whichever is lower),", NORM),
    ("  employer's liability insurance (a legal must for most employers), training, tools, van, PPE and time spent managing.", NORM),
    ("• Employee or subcontractor is NOT your choice to make on cost: it depends on how the work is done (control, substitution,", NORM),
    ("  own tools, financial risk). Getting it wrong can mean back tax and NI. Use HMRC's 'Check employment status for tax' tool.", NORM),
    ("• Rates change every April: check gov.uk and update Settings. It's not tax, legal or employment advice.", NORM),
    ("", NORM),
    ("COLOUR KEY", BOLD),
    ("Blue text on yellow = type here.   Green = worked out (locked so it can't be typed over; Review > Unprotect Sheet, no password).", NORM),
    ("Pink = something to fix (like pay below the minimum wage).   The example people are made up: clear them first.", NORM),
    ("Don't insert, delete, sort or cut rows. To empty a row, select its yellow cells and press Delete.", NORM),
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
S.column_dimensions["A"].width = 50; S.column_dimensions["B"].width = 14; S.column_dimensions["C"].width = 72
S["A1"] = "Settings (2026-27 rates from gov.uk)"; S["A1"].font = H1
S["A2"] = "Read from gov.uk on 19/12/2026. They change every April: check and update them."; S["A2"].font = GREY


def numset(r, lab, v, fmt, note, lo, hi, dflt):
    return (r, lab, v, fmt, note, f'=IF(ISERROR(B{r}),{dflt},IF(AND(ISNUMBER(B{r}),B{r}>={lo},B{r}<={hi}),B{r},{dflt}))', lo, hi)


rows = [
    (4, "Business name", "Example Roofing", None, "", None, None, None),
    numset(5, "Employer's National Insurance rate", 0.15, "0.0%", "Class 1 secondary rate, 2026-27.", 0, 1, 0.15),
    numset(6, "Secondary threshold £ a year", 5000, GBP0, "Employer's NI is paid on pay above this.", 0, 1000000, 5000),
    numset(7, "Upper threshold for under-21s / apprentices under 25 £", 50270, GBP0, "0% employer's NI up to this for them.", 0, 1000000, 50270),
    (8, "Can you claim the Employment Allowance? (Yes / No)", "Yes", None,
     "No if your company's only employee is its one director, or another group company claims it. Paying yourself a director's salary? Add yourself on People: your NI uses part of it.",
     '=IF(ISERROR(B8),0,IF(LOWER(TRIM(B8&""))="yes",1,0))', None, None),
    numset(9, "Employment Allowance £ a year", 10500, GBP0, "Up to this comes off your employer's NI (2026-27).", 0, 1000000, 10500),
    numset(10, "Pension: earnings trigger £ a year", 10000, GBP0, "Aged 22 to State Pension age and earning OVER this: must be enrolled.", 0, 1000000, 10000),
    numset(11, "Pension: qualifying earnings from £", 6240, GBP0, "Employer pays the % on pay between these two figures.", 0, 1000000, 6240),
    numset(12, "Pension: qualifying earnings up to £", 50270, GBP0, "", 0, 1000000, 50270),
    numset(13, "Employer's pension contribution %", 0.03, "0.0%", "The legal minimum is 3% (your scheme may say more).", 0, 1, 0.03),
    numset(14, "State Pension age (years)", 66, "0", "Rising to 67 between 2026 and 2028 depending on birthday: check gov.uk.", 50, 80, 66),
    numset(15, "Minimum wage: 21 and over £ an hour", 12.71, GBP, "National Living Wage from 1 April 2026.", 0, 1000, 12.71),
    numset(16, "Minimum wage: 18 to 20 £ an hour", 10.85, GBP, "", 0, 1000, 10.85),
    numset(17, "Minimum wage: under 18 £ an hour", 8.00, GBP, "", 0, 1000, 8.00),
    numset(18, "Minimum wage: apprentice £ an hour", 8.00, GBP, "Under 19, or 19+ in the first year of the apprenticeship.", 0, 1000, 8.00),
    numset(19, "Weeks paid a year", 52, "0.00", "Holiday is paid, so a full year is paid.", 1, 53, 52),
    numset(20, "Weeks of paid holiday (incl. bank holidays)", 5.6, "0.0", "Legal minimum 5.6 weeks. Paid but not worked.", 0, 20, 5.6),
    numset(21, "Subcontractor comparison: hours in a day", 8, "0.0", "To turn a day rate into an hourly rate.", 1, 24, 8),
]
S["E3"] = "Used (hidden)"
for r, lab, v, fmt, note, used, lo, hi in rows:
    S[f"A{r}"] = lab; S[f"B{r}"] = v; S[f"C{r}"] = note; S[f"C{r}"].font = GREY
    c = S[f"B{r}"]; c.font = BLUE; c.fill = INFILL; c.border = BOX; c.protection = UNLOCK
    if fmt:
        c.number_format = fmt
    if used:
        S[f"E{r}"] = used
        if fmt:
            S[f"E{r}"].number_format = fmt
S.column_dimensions["E"].hidden = True
E = {k: f"Settings!$E${k}" for k in range(5, 22)}
dv = DataValidation(type="list", formula1='"Yes,No"', allow_blank=False, showErrorMessage=True, errorTitle="Yes or No", error="Choose Yes or No.")
S.add_data_validation(dv); dv.add("B8")
tests = [("SUMPRODUCT(--ISERROR(B5:B21))>0", '"ERROR VALUE: RETYPE IT"'),
         ('AND(LOWER(TRIM(B8&""))<>"yes",LOWER(TRIM(B8&""))<>"no")', '"EMPLOYMENT ALLOWANCE: YES OR NO"')]
for r, lab, v, fmt, note, used, lo, hi in rows:
    if lo is not None:
        tests.append((f'OR(NOT(ISNUMBER(B{r})),N(B{r})<{lo},N(B{r})>{hi})', f'"B{r}: A NUMBER FROM {lo} TO {hi}"'))
tests.append(('N(B11)>N(B12)', '"PENSION: \'FROM\' IS MORE THAN \'UP TO\'"'))
tests.append(('N(B20)>=N(B19)', '"HOLIDAY WEEKS MUST BE LESS THAN WEEKS PAID"'))
S["A23"] = "CHECKS"; S["A23"].font = BOLD
S["B23"] = "=" + chain(tests, '"All OK"'); S["B23"].font = BOLD
S.conditional_formatting.add("B23", FormulaRule(formula=['$B$23<>"All OK"'], fill=PINK))
S.print_area = "A1:C23"
protect(S)

# People
P = wb.create_sheet("People")
P["A1"] = "People: yearly cost of each employee"; P["A1"].font = H1
P["A2"] = ('="2026-27 rates. Employer\'s NI "&TEXT(' + E[5] + ',"0%")&" over £"&TEXT(' + E[6] + ',"#,##0")&". Pension "&TEXT(' + E[13]
           + ',"0%")&" of pay between £"&TEXT(' + E[11] + ',"#,##0")&" and £"&TEXT(' + E[12] + ',"#,##0")&". Holiday "&' + E[20]
           + '&" weeks paid, not worked."')
P["A2"].font = GREY
P["A3"] = ("Apprentice: No / 1st year / Later year.  Pension: Auto (enrolled if aged 22 to State Pension age and earning over the trigger),"
           " Yes (in the scheme anyway), No (they opted out themselves: you can't choose this for them). The sub comparison assumes you'd"
           " book the sub for every hour the employee works.")
P["A3"].font = GREY
hd = ["Name / role", "Age", "Apprentice?", "Hourly rate £", "Paid hours\na week", "Pension\n(Auto/Yes/No)", "Compare: sub's\nday rate £",
      "Notes", "Yearly pay £", "Minimum\nwage £/hr", "Employer's NI £\n(after allowance)", "Employer's\npension £",
      "TOTAL yearly\ncost £", "Cost per hour\nworked £", "Sub for the\nsame hours £", "Status"]
wd = [22, 7, 12, 11, 10, 11, 13, 20, 12, 10, 14, 11, 13, 12, 13, 46]
for j, (h, w) in enumerate(zip(hd, wd), 1):
    c = P.cell(row=5, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
    c.alignment = Alignment(wrap_text=True, vertical="center"); P.column_dimensions[CL_(j)].width = w
P.row_dimensions[5].height = 44
hl = ["any", "moved", "check", "ok", "pay", "minw", "relief", "ni0", "enrol", "pen", "ni", "total", "workh", "perh", "sub",
      "status", "hol", "typed over", "optin"]
Hc = {h: CL_(18 + i) for i, h in enumerate(hl)}
for h, col in Hc.items():
    P[f"{col}5"] = "h: " + h; P[f"{col}5"].font = GREY
EA_USED = "Dashboard!$K$4"; NI0_TOT = "Dashboard!$K$3"
for r in range(P1, P2 + 1):
    g = {h: f"{c}{r}" for h, c in Hc.items()}
    P[g["any"]] = f'=IFERROR(IF(SUMPRODUCT(LEN(TRIM(A{r}:H{r})))>0,1,0),1)'
    P[g["moved"]] = ("=IFERROR(IF(AND(" + ",".join(f"ROW({c}{r})=ROW(),COLUMN({c}{r})={i}" for i, c in enumerate("ABCDEFGH", 1))
                     + "),0,1),1)")
    app = f'LOWER(TRIM(C{r}&""))'; pen = f'LOWER(TRIM(F{r}&""))'
    P[g["check"]] = "=" + chain([
        (f"SUMPRODUCT(--ISERROR(A{r}:H{r}))>0", '"ERROR VALUE IN ROW: RETYPE IT"'),
        (f'{g["moved"]}<>0', '"ROW WAS CUT OR DRAGGED: UNDO IT (CTRL+Z)"'),
        (f'{g["any"]}=0', '""'),
        ('Settings!$B$23<>"All OK"', '"FIX SETTINGS FIRST (SEE SETTINGS B23)"'),
        (f'OR(NOT(ISNUMBER(B{r})),N(B{r})<16,N(B{r})>100,N(B{r})<>INT(N(B{r})))', '"AGE: A NUMBER (WHOLE YEARS, 16 TO 100), NOT TEXT"'),
        (f'AND({app}<>"",{app}<>"no",{app}<>"1st year",{app}<>"later year")', '"APPRENTICE: NO, 1ST YEAR OR LATER YEAR"'),
        (f'OR(NOT(ISNUMBER(D{r})),N(D{r})<=0)', '"HOURLY RATE: A NUMBER OVER 0"'),
        (f'OR(NOT(ISNUMBER(E{r})),N(E{r})<=0,N(E{r})>100)', '"HOURS A WEEK: A NUMBER, OVER 0 AND UP TO 100"'),
        (f'AND({pen}<>"",{pen}<>"auto",{pen}<>"yes",{pen}<>"no")', '"PENSION: AUTO, YES OR NO"'),
        (num_bad(f"G{r}"), '"SUB\'S DAY RATE: A NUMBER, 0 OR MORE (OR EMPTY)"'),
    ], '"OK"')
    P[g["ok"]] = f'=IF({g["check"]}="OK",1,0)'
    P[g["pay"]] = f'=IF({g["ok"]}=0,0,ROUND(N(D{r})*N(E{r})*{E[19]},2))'
    isapp = f'OR({app}="1st year",{app}="later year")'
    P[g["minw"]] = (f'=IF({g["ok"]}=0,0,IF(AND({isapp},OR(N(B{r})<19,{app}="1st year")),{E[18]},'
                    f'IF(N(B{r})>=21,{E[15]},IF(N(B{r})>=18,{E[16]},{E[17]}))))')
    P[g["relief"]] = f'=IF({g["ok"]}=0,0,IF(OR(N(B{r})<21,AND({isapp},N(B{r})<25)),1,0))'
    P[g["ni0"]] = (f'=IF({g["ok"]}=0,0,ROUND(IF({g["relief"]}=1,MAX(0,{g["pay"]}-MAX({E[6]},{E[7]})),MAX(0,{g["pay"]}-{E[6]}))*{E[5]},2))')
    P[g["enrol"]] = (f'=IF({g["ok"]}=0,0,IF({pen}="yes",1,IF({pen}="no",0,'
                     f'IF(AND(N(B{r})>=22,N(B{r})<{E[14]},{g["pay"]}>{E[10]}),1,0))))')
    P[g["pen"]] = f'=IF({g["enrol"]}=0,0,ROUND(MAX(0,MIN({g["pay"]},{E[12]})-{E[11]})*{E[13]},2))'
    P[g["ni"]] = f'=IF({g["ok"]}=0,0,IF({NI0_TOT}=0,0,ROUND({g["ni0"]}-{g["ni0"]}/{NI0_TOT}*{EA_USED},2)))'
    P[g["total"]] = f'={g["pay"]}+{g["ni"]}+{g["pen"]}'
    P[g["workh"]] = f'=IF({g["ok"]}=0,0,N(E{r})*({E[19]}-{E[20]}))'
    P[g["perh"]] = f'=IF({g["workh"]}<=0,0,ROUND({g["total"]}/{g["workh"]},2))'
    P[g["sub"]] = f'=IF({g["ok"]}=0,0,IF(N(G{r})=0,0,ROUND(N(G{r})/{E[21]}*{g["workh"]},2)))'
    P[g["optin"]] = f'=IF(OR({g["ok"]}=0,{g["enrol"]}=1,{pen}="no"),0,ROUND(MAX(0,MIN({g["pay"]},{E[12]})-{E[11]})*{E[13]},2))'
    P[g["hol"]] = f'=IF({g["ok"]}=0,0,ROUND({g["pay"]}*{E[20]}/{E[19]},2))'
    P[g["status"]] = "=" + chain([
        (f'{g["ok"]}=0', g["check"]),
        (f'N(D{r})<{g["minw"]}', f'"BELOW THE MINIMUM WAGE (£"&TEXT({g["minw"]},"0.00")&" AN HOUR FOR THEM)"'),
        (f'AND(N(B{r})<18,N(E{r})>40)', '"UNDER 18: NO MORE THAN 40 HOURS A WEEK (8 A DAY)"'),
        (f'N(E{r})>48', '"Over 48 hours a week: only if they\'ve opted out of the 48-hour limit in writing"'),
        (f'{g["optin"]}>0', f'"OK. Not auto-enrolled, but if they ask to join the pension you must pay about £"&TEXT({g["optin"]},"#,##0")&" a year"'),
        (f'N(G{r})=0', '"OK"'),
        (f'{g["sub"]}>{g["total"]}', f'"Employing costs £"&TEXT({g["sub"]}-{g["total"]},"#,##0")&" a year LESS than the sub for the same hours (before insurance, van, tools, sick pay)"'),
    ], f'"Employing costs £"&TEXT({g["total"]}-{g["sub"]},"#,##0")&" a year MORE than the sub for the same hours (before insurance, van, tools, sick pay)"')
    outs = {"I": g["pay"], "J": g["minw"], "K": g["ni"], "L": g["pen"], "M": g["total"], "N": g["perh"],
            "O": f'IF(N(G{r})=0,"",{g["sub"]})'}
    for colL, src in outs.items():
        P[f"{colL}{r}"] = f'=IF(OR({g["ok"]}=0,{g["any"]}=0),"",{src})'
    P[f"P{r}"] = f'={g["status"]}'
    P[g["typed over"]] = ("=IFERROR(IF(OR(" + ",".join(f'{c}{r}&""<>IF(OR({g["ok"]}=0,{g["any"]}=0),"",{src})&""' for c, src in outs.items())
                          + f',P{r}<>{g["status"]}),1,0),1)')
    for col in "ABCDEFGH":
        c = P[f"{col}{r}"]; c.font = BLUE; c.fill = INFILL; c.border = BOX; c.protection = UNLOCK
    for col in "IJKLMNOP":
        c = P[f"{col}{r}"]; c.fill = OUTFILL; c.border = BOX
    for col in "DGIJKLMNO":
        P[f"{col}{r}"].number_format = GBP
    P[f"M{r}"].font = BOLD
    for col in Hc.values():
        P[f"{col}{r}"].font = GREY
P.column_dimensions.group(Hc["any"], Hc["typed over"], hidden=True)
P.freeze_panes = "B6"
P.conditional_formatting.add(f"P{P1}:P{P2}", FormulaRule(formula=[f'AND($P{P1}<>"",EXACT(UPPER($P{P1}),$P{P1}),$P{P1}<>"OK")'], fill=PINK))
dva = DataValidation(type="list", formula1='"No,1st year,Later year"', allow_blank=True, showErrorMessage=True, errorTitle="Apprentice", error="No, 1st year or Later year.")
P.add_data_validation(dva); dva.add(f"C{P1}:C{P2}")
dvp = DataValidation(type="list", formula1='"Auto,Yes,No"', allow_blank=True, showErrorMessage=True, errorTitle="Pension", error="Auto, Yes or No.")
P.add_data_validation(dvp); dvp.add(f"F{P1}:F{P2}")
dvn = DataValidation(type="whole", operator="between", formula1="16", formula2="100", allow_blank=True, showErrorMessage=True, errorTitle="Age", error="Whole years, 16 to 100.")
P.add_data_validation(dvn); dvn.add(f"B{P1}:B{P2}")
P.page_setup.orientation = "landscape"; P.page_setup.fitToWidth = 1; P.page_setup.fitToHeight = 0
P.sheet_properties.pageSetUpPr.fitToPage = True; P.print_title_rows = "5:5"
P.print_area = f"A1:P{P2}"
protect(P)
ex = [("Roofer (example)", 34, "No", 17.50, 40, "Auto", 200, ""),
      ("Labourer (example)", 19, "No", 11.50, 40, "Auto", 130, ""),
      ("Apprentice (example)", 17, "1st year", 8.50, 37.5, "Auto", None, "College 1 day a week (paid)"),
      ("Part-time office (example)", 45, "No", 13.00, 16, "Auto", None, "")]
for i, row in enumerate(ex):
    for j, v in enumerate(row):
        if v is not None and v != "":
            P.cell(row=P1 + i, column=j + 1, value=v)


def col(h):
    c = Hc[h]
    return f"People!${c}${P1}:${c}${P2}"


# Dashboard
Db = wb.create_sheet("Dashboard", 1)
for c_, w in zip("ABCDE", [44, 16, 4, 30, 16]):
    Db.column_dimensions[c_].width = w
Db["A1"] = '="What your team costs (2026-27)"&IF(ISERROR(Settings!B4),"",IF(TRIM(Settings!B4&"")="",""," - "&TRIM(Settings!B4&"")))'
Db["A1"].font = H1
Db["A2"] = "Yearly figures from the People tab. Rates from gov.uk (19/12/2026). Not payroll software; not advice."; Db["A2"].font = GREY
Db["K3"] = f"=SUM({col('ni0')})"
Db["K4"] = f"=IF(Settings!$E$8=1,MIN({E[9]},K3),0)"
kf = [(4, "People counted", f'=SUMPRODUCT(({col("ok")}=1)*({col("any")}=1))', "0"),
      (5, "Yearly pay", f"=SUM({col('pay')})", GBP),
      (6, "   of which holiday pay (paid, not worked)", f"=SUM({col('hol')})", GBP),
      (7, "Employer's National Insurance before the allowance", "=K3", GBP),
      (8, "Employment Allowance used", "=-K4", GBP),
      (9, "Employer's National Insurance to pay", f"=SUM({col('ni')})", GBP),
      (10, "Employer's pension", f"=SUM({col('pen')})", GBP),
      (11, "TOTAL yearly cost", f"=SUM({col('total')})", GBP),
      (12, "Per month (÷12)", "=ROUND(B11/12,2)", GBP),
      (13, "Total on top of pay (NI + pension)", "=B11-B5", GBP),
      (14, "People with a pink warning (minimum wage, under-18 hours)", f'=SUMPRODUCT(({col("ok")}=1)*((LEFT({col("status")},5)="BELOW")+(LEFT({col("status")},8)="UNDER 18")))', "0")]
for r, lab, f_, fmt in kf:
    Db[f"A{r}"] = lab; Db[f"B{r}"] = f_; Db[f"B{r}"].number_format = fmt
    Db[f"B{r}"].fill = OUTFILL; Db[f"B{r}"].border = BOX
Db["A11"].font = BOLD; Db["B11"].font = BOLD
Db["D4"] = '=IF(ROUND(B5+B9+B10-B11,2)<>0,"totals don\'t add up: check","pay + NI + pension = total")'; Db["D4"].font = GREY
Db["D5"] = '=IF(Settings!$E$8=1,"Employment Allowance: claimed (Settings B8)","Employment Allowance: NOT claimed (Settings B8)")'
Db["D5"].font = GREY
Db.conditional_formatting.add("B14", FormulaRule(formula=['$B$14>0'], fill=PINK))
bar = BarChart(); bar.type = "bar"; bar.grouping = "stacked"; bar.overlap = 100
bar.title = "Yearly cost per person"; bar.height = 8; bar.width = 19; bar.gapWidth = 50
for c_, nm in (("I", "Pay"), ("K", "Employer's NI"), ("L", "Pension")):
    bar.add_data(Reference(P, min_col=ord(c_) - 64, min_row=P1, max_row=P1 + 7), titles_from_data=False)
    bar.series[-1].tx = SeriesLabel(v=nm)
bar.set_categories(Reference(P, min_col=1, min_row=P1, max_row=P1 + 7))
bar.x_axis.scaling.orientation = "maxMin"
bar.y_axis.numFmt = '£#,##0'
bar.roundedCorners = False; bar.legend.position = "b"; bar.legend.overlay = False; bar.title.overlay = False
bar.x_axis.delete = False; bar.y_axis.delete = False
Db.add_chart(bar, "A16")
Db["A32"] = "Chart shows the first 8 rows of the People tab."; Db["A32"].font = GREY
notes = ["NOT INCLUDED – budget for these too",
         "• Employer's liability insurance (a legal must for most employers), sick pay, training, tools, PPE, van, time managing.",
         "• Employee or subcontractor isn't a cost choice: it depends on how the work is done. Use HMRC's 'Check employment status for tax'.",
         "• Payroll works NI out each pay period, so real figures can differ a little from these yearly ones."]
for i, t in enumerate(notes):
    Db[f"A{34 + i}"] = t; Db[f"A{34 + i}"].font = BOLD if i == 0 else SMALLF
CK = 39
Db[f"A{CK}"] = "CHECKS"; Db[f"A{CK}"].font = BOLD; Db[f"A{CK}"].alignment = Alignment(vertical="top")
prob = f"SUMPRODUCT(({col('check')}<>\"OK\")*({col('check')}<>\"\"))"
Db[f"K{CK}"] = ('=IF(Settings!B23<>"All OK","Settings: "&Settings!B23&" ","")'
                f'&IF({prob}>0,{prob}&" row(s) on People need fixing and are LEFT OUT of the totals: see the Status column. ","")'
                f'&IF(B14>0,B14&" person/people below the minimum wage or over the under-18 hours limit: see People. ","")'
                f'&IF(ROWS(People!$A$1:$A${P2})<>{P2},"Rows were inserted or deleted: undo it (Ctrl+Z). ","")'
                f'&IF(COUNT({col("any")})<>{P2 - P1 + 1},"A People row has lost its formulas (cut or cleared): undo it or get a fresh copy. ","")'
                f'&IF(SUM(L4:L14),"A Dashboard figure has been typed over: undo it or get a fresh copy. ","")'
                f'&IF(SUM({col("typed over")})>0,"A green (worked-out) cell on People has been typed over: undo it. ","")'
                f'&IF(COUNTA(People!$A${P2 + 1}:$P$1048576)>0,"Something is typed below row {P2} on People: it isn\'t counted. ","")'
                f'&IF(ROUND(B5+B9+B10-B11,2)<>0,"Dashboard totals don\'t add up: get a fresh copy. ","")')
Db.merge_cells(f"B{CK}:E{CK + 1}"); Db[f"B{CK}"] = f'=IF(K{CK}="","All OK",TRIM(K{CK}))'
Db[f"B{CK}"].font = BOLD; Db[f"B{CK}"].border = BOX; Db[f"B{CK}"].alignment = Alignment(wrap_text=True, vertical="top")
Db.row_dimensions[CK].height = 30; Db.row_dimensions[CK + 1].height = 30
Db.conditional_formatting.add(f"B{CK}", FormulaRule(formula=[f'$B${CK}<>"All OK"'], fill=PINK))
Db[f"A{CK + 2}"] = "Only as good as what you type. Rates change every April: check gov.uk. Not tax, legal or employment advice."
Db[f"A{CK + 2}"].font = GREY
for r, lab, f_, fmt in kf:
    Db[f"L{r}"] = f'=IFERROR(IF(B{r}&""<>({f_[1:]})&"",1,0),1)'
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
