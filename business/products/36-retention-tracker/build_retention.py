"""Build product 36: Retention Money Tracker for subcontractors (UK trades).
Run: python3 build_retention.py -> Retention-Money-Tracker.xlsx, then recalc with the xlsx skill's recalc.py.
Per job: retention held (contract value x %, or the figure on your statements), the share released at practical
completion and the rest after the defects period, what's been paid back, what's overdue, what's due soon, a chase list
sorted by date and totals by status. No legal rules worked out: the %, share and periods come from the user's subcontract."""
import datetime as dt
import os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side, Protection
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
from openpyxl.utils import get_column_letter as CL_

OUT = os.environ.get("OUT_XLSX") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "Retention-Money-Tracker.xlsx")
F = "Arial"
BLUE = Font(name=F, color="0000FF"); BOLD = Font(name=F, bold=True); NORM = Font(name=F)
H1 = Font(name=F, bold=True, size=16, color="1F3864"); H2 = Font(name=F, bold=True, color="FFFFFF")
GREY = Font(name=F, italic=True, color="595959", size=9); SMALLF = Font(name=F, size=9)
HFILL = PatternFill("solid", fgColor="1F3864"); INFILL = PatternFill("solid", fgColor="FFF2CC")
OUTFILL = PatternFill("solid", fgColor="E2EFDA"); PINK = PatternFill("solid", fgColor="FFC7CE")
AMBER = PatternFill("solid", fgColor="FFE699")
thin = Side(style="thin", color="BFBFBF"); BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
GBP = '£#,##0.00;-£#,##0.00;-'; DATE = 'dd/mm/yyyy'
D = dt.date
R1, R2 = 6, 205           # 200 jobs
UNLOCK = Protection(locked=False)
NCHASE = 15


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
s = wb.active; s.title = "Start Here"; s.column_dimensions["A"].width = 122
lines = [
    ("Retention Money Tracker – what main contractors are holding back from you, and when it's due", H1),
    ("For roofers and other trades working as subcontractors. Retention is the part of each payment a main contractor keeps back", NORM),
    ("until the work is finished and any defects are put right. It's easy to forget: this keeps every job's retention in one place.", NORM),
    ("", NORM),
    ("HOW TO USE", BOLD),
    ("1. 'Settings': your business name, the date to check against (empty = today), how many days ahead counts as 'due soon',", NORM),
    ("   and your usual terms: the share released at practical completion and the defects period. Rows can override these.", NORM),
    ("2. 'Jobs': one row per job. The value retention is taken on and the % (or the total retention taken on the job),", NORM),
    ("   the practical completion date when you know it, anything paid back so far, and notes.", NORM),
    ("3. 'Dashboard': what's held, what's overdue, what's due soon, what's waiting for completion, and a chase list by date.", NORM),
    ("", NORM),
    ("HOW IT WORKS", BOLD),
    ("• Held = value × retention %, unless you type the total retention taken on the job yourself: the full amount BEFORE anything", NORM),
    ("  was released or paid back (later payment notices may show it net of releases: don't use that figure).", NORM),
    ("• Part 1 (the share at completion) is due on the practical completion date; the rest at the end of the defects period", NORM),
    ("  (that many months after completion). Money paid back is set against part 1 first, then part 2.", NORM),
    ("• Released on or before the 'check date' = DUE NOW: ask for it. When they must actually pay (and whether you have to apply", NORM),
    ("  or invoice first) is in your subcontract's payment terms. Due within the 'due soon' days = amber.", NORM),
    ("• No completion date yet = 'waiting for completion': it's counted as held but not given a date.", NORM),
    ("", NORM),
    ("CHECK YOUR SUBCONTRACT", BOLD),
    ("• The %, the share at completion, the defects period and how you apply for release all come from YOUR subcontract.", NORM),
    ("  They vary: some release on the main contract's completion, some need you to ask or invoice for it. Note it in the row.", NORM),
    ("• If money that's due isn't paid, ask in writing first. If it still isn't paid, get advice (your trade body or a solicitor).", NORM),
    ("", NORM),
    ("COLOUR KEY", BOLD),
    ("Blue text on yellow = type here.   Green = worked out (locked so it can't be typed over; Review > Unprotect Sheet, no password).", NORM),
    ("Pink = due now, or something to fix.   Amber = due soon.   The example jobs and firms are made up: clear them first,", NORM),
    ("and clear the example check date in Settings (B5) so it uses today.", NORM),
    ("Use the empty rows; don't insert, delete, sort or cut rows. To empty a row, select its yellow cells and press Delete.", NORM),
    ("", NORM),
    ("• It only adds up what you type. It isn't legal, tax or accounting advice.", NORM),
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
S.column_dimensions["A"].width = 46; S.column_dimensions["B"].width = 16; S.column_dimensions["C"].width = 64
S["A1"] = "Settings"; S["A1"].font = H1
rows = [(4, "Business name", "Example Roofing", None, "", None),
        (5, "Check against this date (empty = today)", D(2026, 12, 18), DATE, "Released on or before this date = due now. The example uses 18/12/2026: clear it to use today.",
         '=IF(ISERROR(B5),INT(TODAY()),IF(AND(ISNUMBER(B5),B5>=36526,B5<=73051),INT(B5),INT(TODAY())))'),
        (6, "'Due soon' means within (days)", 60, "0", "Amber, and on the chase list.",
         '=IF(ISERROR(B6),60,IF(AND(ISNUMBER(B6),B6>=0,B6<=3650),INT(B6),60))'),
        (7, "Usual share released at practical completion", 0.5, "0%", "From your subcontracts. A row can have its own.",
         '=IF(ISERROR(B7),0.5,IF(AND(ISNUMBER(B7),B7>=0,B7<=1),B7,0.5))'),
        (8, "Usual defects period (months)", 12, "0", "From your subcontracts. A row can have its own.",
         '=IF(ISERROR(B8),12,IF(AND(ISNUMBER(B8),B8>=0,B8<=120),INT(B8),12))')]
S["E3"] = "Used (hidden)"
for r, lab, v, fmt, note, used in rows:
    S[f"A{r}"] = lab; S[f"B{r}"] = v; S[f"C{r}"] = note; S[f"C{r}"].font = GREY
    c = S[f"B{r}"]; c.font = BLUE; c.fill = INFILL; c.border = BOX; c.protection = UNLOCK
    if fmt:
        c.number_format = fmt
    if used:
        S[f"E{r}"] = used; S[f"E{r}"].number_format = fmt
S.column_dimensions["E"].hidden = True
ASAT = "Settings!$E$5"; SOON = "Settings!$E$6"; SHARE = "Settings!$E$7"; DEFM = "Settings!$E$8"
S["A10"] = "CHECKS"; S["A10"].font = BOLD
S["B10"] = "=" + chain([
    ("OR(ISERROR(B5),ISERROR(B6),ISERROR(B7),ISERROR(B8))", '"ERROR VALUE: RETYPE IT"'),
    (date_bad("B5"), '"CHECK DATE: A REAL DATE OR EMPTY"'),
    ('OR(NOT(ISNUMBER(B6)),N(B6)<0,N(B6)>3650)', '"DUE SOON: A NUMBER OF DAYS"'),
    ('OR(NOT(ISNUMBER(B7)),N(B7)<0,N(B7)>1)', '"SHARE AT COMPLETION: A % FROM 0% TO 100% (TYPE 50%, NOT 50)"'),
    ('OR(NOT(ISNUMBER(B8)),N(B8)<0,N(B8)>120,N(B8)<>INT(N(B8)))', '"DEFECTS PERIOD: WHOLE MONTHS, 0 TO 120"'),
], '"All OK"')
S["B10"].font = BOLD
S.conditional_formatting.add("B10", FormulaRule(formula=['$B$10<>"All OK"'], fill=PINK))
dv = DataValidation(type="date", operator="between", formula1="36526", formula2="73051", allow_blank=True,
                    showErrorMessage=True, errorTitle="Date", error="Type a date, or leave it empty.")
S.add_data_validation(dv); dv.add("B5")
S.print_area = "A1:C10"
protect(S)

# Jobs
J = wb.create_sheet("Jobs")
J["A1"] = "Jobs"; J["A1"].font = H1
J["A2"] = ('="Checked against "&TEXT(' + ASAT + ',"dd/mm/yyyy")&". Usual terms: "&TEXT(' + SHARE + ',"0%")&" at completion, the rest after "&'
           + DEFM + '&" months. Empty share / months = the usual."')
J["A2"].font = GREY
hd = ["Job / site", "Main contractor\n(holding it)", "Value retention\nis taken on £", "Retention\n%", "Or retention\nheld £ (optional)",
      "Practical\ncompletion date", "Share at\ncompletion %", "Defects period\n(months)", "Paid back\nso far £", "Notes",
      "Held £", "Still owed £", "Due now £", "Next due £", "Next due date", "Check"]
wd = [24, 22, 14, 10, 14, 13, 11, 12, 12, 22, 12, 12, 12, 12, 12, 40]
for j, (h, w) in enumerate(zip(hd, wd), 1):
    c = J.cell(row=5, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
    c.alignment = Alignment(wrap_text=True, vertical="center"); J.column_dimensions[CL_(j)].width = w
J.row_dimensions[5].height = 32
hl = ["any", "moved", "share", "months", "h0", "held", "d1", "d2", "a1", "a2", "rem1", "rem2", "owed", "overdue", "odsince",
      "nextamt", "nextdate", "soonamt", "check", "ok", "status", "key", "wait", "later", "typed over"]
Hc = {h: CL_(18 + i) for i, h in enumerate(hl)}
for h, col in Hc.items():
    J[f"{col}5"] = "h: " + h; J[f"{col}5"].font = GREY
for r in range(R1, R2 + 1):
    g = {h: f"{c}{r}" for h, c in Hc.items()}
    J[g["any"]] = f'=IFERROR(IF(SUMPRODUCT(LEN(TRIM(A{r}:J{r})))>0,1,0),1)'
    J[g["moved"]] = ("=IFERROR(IF(AND(" + ",".join(f"ROW({c}{r})=ROW(),COLUMN({c}{r})={i}" for i, c in enumerate("ABCDEFGHIJ", 1))
                     + "),0,1),1)")
    J[g["share"]] = f'=IF({g["ok"]}=0,0,IF({blank(f"G{r}")},{SHARE},N(G{r})))'
    J[g["months"]] = f'=IF({g["ok"]}=0,0,IF({blank(f"H{r}")},{DEFM},INT(N(H{r}))))'
    J[g["h0"]] = f'=ROUND(IF({blank(f"E{r}")},N(C{r})*N(D{r}),N(E{r})),2)'
    J[g["held"]] = f'=IF({g["ok"]}=1,{g["h0"]},0)'
    fd = f"INT(N(F{r}))"
    J[g["d1"]] = f'=IF({g["ok"]}=0,"",IF({blank(f"F{r}")},"",{fd}))'
    # end of defects period: same day number, n months on (31st -> last day of a shorter month)
    J[g["d2"]] = (f'=IF({g["ok"]}=0,"",IF({blank(f"F{r}")},"",DATE(YEAR({fd}),MONTH({fd})+{g["months"]},1)+'
                  f'MIN(DAY({fd}),DAY(DATE(YEAR({fd}),MONTH({fd})+{g["months"]}+1,0)))-1))')
    J[g["a1"]] = f'=ROUND({g["held"]}*{g["share"]},2)'
    J[g["a2"]] = f'={g["held"]}-{g["a1"]}'
    I_ = f"ROUND(N(I{r}),2)"
    J[g["rem1"]] = f'=IF({g["ok"]}=0,0,MAX(0,{g["a1"]}-{I_}))'
    J[g["rem2"]] = f'=IF({g["ok"]}=0,0,MAX(0,{g["held"]}-MAX({I_},{g["a1"]})))'
    J[g["owed"]] = f'={g["rem1"]}+{g["rem2"]}'
    J[g["overdue"]] = f'=IF({g["d1"]}="",0,IF({g["d1"]}<={ASAT},{g["rem1"]},0)+IF({g["d2"]}<={ASAT},{g["rem2"]},0))'
    J[g["odsince"]] = f'=IF({g["overdue"]}=0,"",IF(AND({g["rem1"]}>0,{g["d1"]}<={ASAT}),{g["d1"]},{g["d2"]}))'
    c1 = f'AND({g["d1"]}<>"",N({g["d1"]})>{ASAT},{g["rem1"]}>0)'; c2 = f'AND({g["d1"]}<>"",N({g["d2"]})>{ASAT},{g["rem2"]}>0)'
    J[g["nextdate"]] = f'=IF({c1},{g["d1"]},IF({c2},{g["d2"]},""))'   # d1 <= d2 always
    J[g["nextamt"]] = (f'=IF({g["nextdate"]}="",0,IF(AND({c1},N({g["d1"]})=N({g["nextdate"]})),{g["rem1"]},0)'
                       f'+IF(AND({c2},N({g["d2"]})=N({g["nextdate"]})),{g["rem2"]},0))')
    J[g["soonamt"]] = (f'=IF({g["d1"]}="",0,IF(AND({g["d1"]}>{ASAT},{g["d1"]}<={ASAT}+{SOON}),{g["rem1"]},0)'
                       f'+IF(AND({g["d2"]}>{ASAT},{g["d2"]}<={ASAT}+{SOON}),{g["rem2"]},0))')
    J[g["later"]] = (f'=IF({g["d1"]}="",0,IF({g["d1"]}>{ASAT}+{SOON},{g["rem1"]},0)+IF({g["d2"]}>{ASAT}+{SOON},{g["rem2"]},0))')
    J[g["wait"]] = f'=IF({g["d1"]}="",{g["owed"]},0)'
    tests = [
        (f"SUMPRODUCT(--ISERROR(A{r}:J{r}))>0", '"ERROR VALUE IN ROW: RETYPE IT"'),
        (f'{g["moved"]}<>0', '"ROW WAS CUT OR DRAGGED: UNDO IT (CTRL+Z)"'),
        (f'{g["any"]}=0', '""'),
        (f'AND({blank(f"A{r}")},{blank(f"B{r}")})', '"TYPE THE JOB OR THE CONTRACTOR"'),
        (num_bad(f"C{r}"), '"VALUE: A NUMBER, 0 OR MORE"'),
        (f'OR(AND(TRIM(D{r}&"")<>"",NOT(ISNUMBER(D{r}))),N(D{r})<0)', '"RETENTION %: A PERCENTAGE"'),
        (f'N(D{r})>0.5', '"RETENTION %: TYPE 5%, NOT 5 (OVER 50% LOOKS WRONG)"'),
        (num_bad(f"E{r}"), '"RETENTION HELD: A NUMBER, 0 OR MORE"'),
        (f'AND({blank(f"E{r}")},OR({blank(f"C{r}")},{blank(f"D{r}")}))', '"TYPE THE VALUE AND %, OR THE RETENTION HELD"'),
        (date_bad(f"F{r}"), '"COMPLETION: A REAL DATE OR EMPTY"'),
        (f'OR(AND(TRIM(G{r}&"")<>"",NOT(ISNUMBER(G{r}))),N(G{r})<0,N(G{r})>1)', '"SHARE AT COMPLETION: 0% TO 100% (TYPE 50%, NOT 50)"'),
        (f'OR(AND(TRIM(H{r}&"")<>"",NOT(ISNUMBER(H{r}))),N(H{r})<0,N(H{r})>120,N(H{r})<>INT(N(H{r})))', '"DEFECTS PERIOD: WHOLE MONTHS, 0 TO 120"'),
        (num_bad(f"I{r}"), '"PAID BACK: A NUMBER, 0 OR MORE"'),
        (f'ROUND(N(I{r}),2)>{g["h0"]}', '"PAID BACK IS MORE THAN WAS HELD: CHECK"'),
    ]
    J[g["check"]] = "=" + chain(tests, '"OK"')
    J[g["ok"]] = f'=IF({g["check"]}="OK",1,0)'
    J[g["status"]] = "=" + chain([
        (f'{g["ok"]}=0', g["check"]),
        (f'{g["held"]}=0', '"No retention on this job"'),
        (f'{g["owed"]}=0', '"All paid back"'),
        (f'{g["d1"]}=""', f'"Waiting for completion: £"&TEXT({g["owed"]},"#,##0.00")&" held"'),
        (f'{g["overdue"]}>0', f'"DUE NOW: £"&TEXT({g["overdue"]},"#,##0.00")&" since "&TEXT({g["odsince"]},"dd/mm/yyyy")&": ask for it"'
                              f'&IF({g["soonamt"]}>0," (+ £"&TEXT({g["soonamt"]},"#,##0.00")&" due soon, from "&TEXT({g["nextdate"]},"dd/mm/yyyy")&")","")'),
        (f'{g["soonamt"]}>0', f'"Due soon: £"&TEXT({g["nextamt"]},"#,##0.00")&" on "&TEXT({g["nextdate"]},"dd/mm/yyyy")'
                              f'&IF({g["soonamt"]}-{g["nextamt"]}>0.004," (+ £"&TEXT({g["soonamt"]}-{g["nextamt"]},"#,##0.00")&" on "&TEXT({g["d2"]},"dd/mm/yyyy")&")","")'),
    ], f'"Next: £"&TEXT({g["nextamt"]},"#,##0.00")&" on "&TEXT({g["nextdate"]},"dd/mm/yyyy")')
    # chase-list sort key: only rows with money overdue or due soon, by date (overdue date first)
    J[g["key"]] = (f'=IF({g["ok"]}=0,"",IF({g["overdue"]}>0,{g["odsince"]}+ROW()/100000,'
                   f'IF({g["soonamt"]}>0,{g["nextdate"]}+ROW()/100000,"")))')
    outs = {"K": "held", "L": "owed", "M": "overdue", "N": "nextamt", "O": "nextdate"}
    for colL, h in outs.items():
        J[f"{colL}{r}"] = f'=IF({g["ok"]}=0,"",{g[h]})'
    J[f"P{r}"] = f'={g["status"]}'
    J[g["typed over"]] = ("=IFERROR(IF(OR(" + ",".join(f'{c}{r}&""<>IF({g["ok"]}=0,"",{g[h]})&""' for c, h in outs.items())
                          + f',P{r}<>{g["status"]}),1,0),1)')
    for col in "ABCDEFGHIJ":
        c = J[f"{col}{r}"]; c.font = BLUE; c.fill = INFILL; c.border = BOX; c.protection = UNLOCK
    for col in "KLMNOP":
        c = J[f"{col}{r}"]; c.fill = OUTFILL; c.border = BOX
    for col in "CEIKLMN":
        J[f"{col}{r}"].number_format = GBP
    for col in "FO":
        J[f"{col}{r}"].number_format = DATE
    for col in "DG":
        J[f"{col}{r}"].number_format = "0%"
    for h in ("d1", "d2", "odsince", "nextdate"):
        J[g[h]].number_format = DATE
    for col in Hc.values():
        J[f"{col}{r}"].font = GREY
J.column_dimensions.group(Hc["any"], Hc["typed over"], hidden=True)
J.freeze_panes = "C6"
J.conditional_formatting.add(f"P{R1}:P{R2}", FormulaRule(formula=[f'AND($P{R1}<>"",EXACT(UPPER($P{R1}),$P{R1}))'], fill=PINK))
J.conditional_formatting.add(f"P{R1}:P{R2}", FormulaRule(formula=[f'LEFT($P{R1},8)="Due soon"'], fill=AMBER))
J.conditional_formatting.add(f"P{R1}:P{R2}", FormulaRule(formula=[f'LEFT($P{R1},7)="DUE NOW"'], fill=PINK))
for rng_, kind in ((f"C{R1}:C{R2}", "amt"), (f"E{R1}:E{R2}", "amt"), (f"I{R1}:I{R2}", "amt"), (f"D{R1}:D{R2}", "pct"),
                   (f"G{R1}:G{R2}", "pct"), (f"H{R1}:H{R2}", "months"), (f"F{R1}:F{R2}", "date")):
    if kind == "amt":
        dv = DataValidation(type="decimal", operator="between", formula1="0", formula2="100000000", allow_blank=True,
                            showErrorMessage=True, errorTitle="Amount", error="An amount, 0 or more.")
    elif kind == "pct":
        dv = DataValidation(type="decimal", operator="between", formula1="0", formula2="1", allow_blank=True,
                            showErrorMessage=True, errorTitle="Percentage", error="A percentage: type 5%, not 5.")
    elif kind == "months":
        dv = DataValidation(type="whole", operator="between", formula1="0", formula2="120", allow_blank=True,
                            showErrorMessage=True, errorTitle="Months", error="Whole months, 0 to 120.")
    else:
        dv = DataValidation(type="date", operator="between", formula1="36526", formula2="73051", allow_blank=True,
                            showErrorMessage=True, errorTitle="Date", error="Type a date.")
    J.add_data_validation(dv); dv.add(rng_)
J.print_title_rows = "5:5"; J.page_setup.orientation = "landscape"
J.page_setup.fitToWidth = 1; J.page_setup.fitToHeight = 0; J.sheet_properties.pageSetUpPr.fitToPage = True
J.print_area = f"A1:P{R2}"
protect(J)
ex = [("Riverside flats, block A", "Northgate Build (example)", 48000, 0.05, None, D(2025, 3, 14), None, None, 1200, "Half paid back Apr 25"),
      ("School roof, Hill St", "Carter & Sons Contractors (example)", 36500, 0.03, None, D(2025, 11, 28), None, None, None, "Applied 1 Dec, no reply"),
      ("Retail unit re-roof", "Northgate Build (example)", 22000, 0.05, None, D(2026, 2, 6), None, None, 550, ""),
      ("Care home extension", "Lakeview Construction (example)", 61250, 0.05, None, D(2026, 1, 9), 0.5, 12, 1531.25, ""),
      ("Housing phase 2 (plots 1-12)", "Carter & Sons Contractors (example)", 54000, 0.05, None, None, None, None, None, "Still on site"),
      ("Office refurb, Mill Lane", "Lakeview Construction (example)", 18400, None, 920, D(2026, 12, 4), 0.5, 12, None, "Figure from payment notice"),
      ("Garage block", "Redbrook Homes (example)", 9800, 0.025, None, D(2024, 10, 31), 1, 0, 245, "All back")]
for i, row in enumerate(ex):
    for j, v in enumerate(row):
        if v is not None and v != "":
            J.cell(row=R1 + i, column=j + 1, value=v)


def col(h):
    c = Hc[h]
    return f"Jobs!${c}${R1}:${c}${R2}"


# Dashboard
Db = wb.create_sheet("Dashboard", 1)
for c_, w in zip("ABCDEFG", [28, 31, 13, 12, 44, 4, 4]):
    Db.column_dimensions[c_].width = w
Db["A1"] = '="Retention money"&IF(ISERROR(Settings!B4),"",IF(TRIM(Settings!B4&"")="",""," - "&TRIM(Settings!B4&"")))'
Db["A1"].font = H1
Db["A2"] = ('="Checked against "&TEXT(' + ASAT + ',"dd/mm/yyyy")&IF(TRIM(Settings!B5&"")<>""," (a fixed date: clear Settings B5 to use today)","")'
            '&". Due soon = within "&' + SOON + '&" days."')
Db["A2"].font = GREY
kf = [(4, "Still held by contractors", f"=SUM({col('owed')})"),
      (5, "Due now (ask for it)", f"=SUM({col('overdue')})"),
      (6, "Due soon", f"=SUM({col('soonamt')})"),
      (7, "Due later (dated)", f"=SUM({col('later')})"),
      (8, "Waiting for completion (no date yet)", f"=SUM({col('wait')})"),
      (9, "Jobs with money due now", f"=COUNTIF({col('overdue')},\">0\")")]
for r, lab, f_ in kf:
    Db[f"A{r}"] = lab; Db[f"C{r}"] = f_; Db[f"C{r}"].fill = OUTFILL; Db[f"C{r}"].border = BOX; Db[f"C{r}"].font = BOLD
    Db[f"C{r}"].number_format = GBP if r < 9 else "0"
Db["A4"].font = BOLD
Db["D4"] = '=IF(ROUND(C4-C5-C6-C7-C8,2)<>0,"totals don\'t add up: check","= due now + soon + later + waiting")'
Db["D4"].font = GREY
Db.conditional_formatting.add("C5", FormulaRule(formula=['$C$5>0'], fill=PINK))
Db.conditional_formatting.add("C6", FormulaRule(formula=['$C$6>0'], fill=AMBER))
CH = 11
Db[f"A{CH}"] = "CHASE LIST: due now first, then due soon (by date)"; Db[f"A{CH}"].font = BOLD
for j, h in enumerate(["Job / site", "Main contractor", "Amount £", "Date", "Status"], 1):
    c = Db.cell(row=CH + 1, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
for k in range(1, NCHASE + 1):
    r = CH + 1 + k
    rowf = f"IFERROR(MATCH(SMALL({col('key')},{k}),{col('key')},0),0)"
    Db[f"H{r}"] = f"={rowf}"
    pick = lambda c_: f"INDEX(Jobs!${c_}${R1}:${c_}${R2},$H{r})"
    Db[f"A{r}"] = f'=IF($H{r}=0,"",{pick("A")}&"")'
    Db[f"B{r}"] = f'=IF($H{r}=0,"",{pick("B")}&"")'
    Db[f"C{r}"] = f'=IF($H{r}=0,"",IF(INDEX({col("overdue")},$H{r})>0,INDEX({col("overdue")},$H{r}),INDEX({col("nextamt")},$H{r})))'
    Db[f"D{r}"] = f'=IF($H{r}=0,"",IF(INDEX({col("overdue")},$H{r})>0,INDEX({col("odsince")},$H{r}),INDEX({col("nextdate")},$H{r})))'
    Db[f"E{r}"] = f'=IF($H{r}=0,"",{pick("P")})'
    for c_ in "ABCDE":
        Db[f"{c_}{r}"].border = BOX; Db[f"{c_}{r}"].font = SMALLF
    Db[f"C{r}"].number_format = GBP; Db[f"D{r}"].number_format = DATE
LASTC = CH + 1 + NCHASE
Db.conditional_formatting.add(f"A{CH + 2}:E{LASTC}", FormulaRule(formula=[f'LEFT($E{CH + 2},7)="DUE NOW"'], fill=PINK))
Db.conditional_formatting.add(f"A{CH + 2}:E{LASTC}", FormulaRule(formula=[f'LEFT($E{CH + 2},8)="Due soon"'], fill=AMBER))
Db[f"A{LASTC + 1}"] = (f'=IF(COUNT({col("key")})>{NCHASE},"+ "&(COUNT({col("key")})-{NCHASE})&" more on the Jobs tab (Check column).","")')
Db[f"A{LASTC + 1}"].font = GREY
CK = LASTC + 3
Db[f"A{CK}"] = "CHECKS"; Db[f"A{CK}"].font = BOLD; Db[f"A{CK}"].alignment = Alignment(vertical="top")
prob = f"SUMPRODUCT(({col('check')}<>\"OK\")*({col('check')}<>\"\"))"
Db[f"K{CK}"] = ('=IF(Settings!B10<>"All OK","Settings: "&Settings!B10&" ","")'
                f'&IF({prob}>0,{prob}&" job row(s) need fixing and are LEFT OUT of the totals: see the Check column. ","")'
                f'&IF(ROWS(Jobs!$A$1:$A${R2})<>{R2},"Rows were inserted or deleted: undo it (Ctrl+Z). ","")'
                f'&IF(COUNT({col("any")})<>{R2 - R1 + 1},"A Jobs row has lost its formulas (cut or cleared): undo it or get a fresh copy. ","")'
                f'&IF(SUM(L4:L{LASTC}),"A Dashboard figure has been typed over: undo it or get a fresh copy. ","")'
                f'&IF(SUM({col("typed over")})>0,"A green (worked-out) cell on Jobs has been typed over: undo it. ","")'
                f'&IF(COUNTA(Jobs!$A${R2 + 1}:$J$1048576)>0,"Something is typed below row {R2} on Jobs: it isn\'t counted. ","")'
                f'&IF(ROUND(C4-C5-C6-C7-C8,2)<>0,"Dashboard totals don\'t add up: get a fresh copy. ","")')
Db.merge_cells(f"B{CK}:E{CK + 1}"); Db[f"B{CK}"] = f'=IF(K{CK}="","All OK",TRIM(K{CK}))'
Db[f"B{CK}"].font = BOLD; Db[f"B{CK}"].border = BOX; Db[f"B{CK}"].alignment = Alignment(wrap_text=True, vertical="top")
Db.row_dimensions[CK].height = 30; Db.row_dimensions[CK + 1].height = 30
Db.conditional_formatting.add(f"B{CK}", FormulaRule(formula=[f'$B${CK}<>"All OK"'], fill=PINK))
Db[f"A{CK + 2}"] = "Only as good as what you type. The terms come from your subcontract. Not legal, tax or accounting advice."
Db[f"A{CK + 2}"].font = GREY
for r in range(4, LASTC + 1):   # typed-over checks for the Dashboard's worked-out cells
    cells = ["C"] if r <= 9 else (["A", "B", "C", "D", "E"] if r >= CH + 2 else [])
    cells = [c_ for c_ in cells if isinstance(Db[f"{c_}{r}"].value, str) and Db[f"{c_}{r}"].value.startswith("=")]
    if cells:
        Db[f"L{r}"] = "=IFERROR(IF(OR(" + ",".join(f'{c_}{r}&""<>({Db[f"{c_}{r}"].value[1:]})&""' for c_ in cells) + "),1,0),1)"
for c_ in "HKL":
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
