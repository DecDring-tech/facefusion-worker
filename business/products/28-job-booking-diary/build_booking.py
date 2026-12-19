"""Build product 28: Job Booking Diary & Forward Work Planner (UK roofers / trades).
Run: python3 build_booking.py -> Job-Booking-Diary-and-Work-Planner-UK.xlsx, then recalc with the xlsx skill's recalc.py."""
import datetime as dt
import os
import shutil
import zipfile
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
from openpyxl.utils import get_column_letter as CL_

OUT = os.environ.get("OUT_XLSX") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "Job-Booking-Diary-and-Work-Planner-UK.xlsx")
F = "Arial"
BLUE = Font(name=F, color="0000FF"); BOLD = Font(name=F, bold=True); NORM = Font(name=F)
H1 = Font(name=F, bold=True, size=16, color="1F3864"); H2 = Font(name=F, bold=True, color="FFFFFF")
GREY = Font(name=F, italic=True, color="595959", size=9); REDF = Font(name=F, bold=True, color="C00000")
SMALLF = Font(name=F, size=9)
HFILL = PatternFill("solid", fgColor="1F3864"); INFILL = PatternFill("solid", fgColor="FFF2CC")
OUTFILL = PatternFill("solid", fgColor="E2EFDA")
PINK = PatternFill("solid", fgColor="FFC7CE"); AMBER = PatternFill("solid", fgColor="FFE699")
thin = Side(style="thin", color="BFBFBF"); BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
GBP = '£#,##0.00;-£#,##0.00;-'; DATE = 'dd/mm/yyyy'; DDD = 'ddd dd/mm/yyyy'
D = dt.date
J1, J2 = 6, 205          # jobs (200)
H1R, H2R = 6, 105        # days off (100)
NT = 5                   # teams
NW = 12                  # weeks in the planner
TODAY = "Settings!$B$6"; WARN = "Settings!$E$7"
HOL = f"'Days off'!$C${H1R}:$C${H2R}"
STATUSES = ["Quoted (not booked)", "Booked", "In progress", "Finished", "Postponed (no date yet)", "Cancelled"]
NOTNEEDED = "Not needed"
# England & Wales bank holidays from gov.uk/bank-holidays.json, fetched 19 Dec 2026
BANK = [(D(2026, 1, 1), "New Year's Day"), (D(2026, 4, 3), "Good Friday"), (D(2026, 4, 6), "Easter Monday"),
        (D(2026, 5, 4), "Early May bank holiday"), (D(2026, 5, 25), "Spring bank holiday"), (D(2026, 8, 31), "Summer bank holiday"),
        (D(2026, 12, 25), "Christmas Day"), (D(2026, 12, 28), "Boxing Day (substitute day)"),
        (D(2027, 1, 1), "New Year's Day"), (D(2027, 3, 26), "Good Friday"), (D(2027, 3, 29), "Easter Monday"),
        (D(2027, 5, 3), "Early May bank holiday"), (D(2027, 5, 31), "Spring bank holiday"), (D(2027, 8, 30), "Summer bank holiday"),
        (D(2027, 12, 27), "Christmas Day (substitute day)"), (D(2027, 12, 28), "Boxing Day (substitute day)"),
        (D(2028, 1, 3), "New Year's Day (substitute day)"), (D(2028, 4, 14), "Good Friday"), (D(2028, 4, 17), "Easter Monday"),
        (D(2028, 5, 1), "Early May bank holiday"), (D(2028, 5, 29), "Spring bank holiday"), (D(2028, 8, 28), "Summer bank holiday"),
        (D(2028, 12, 25), "Christmas Day"), (D(2028, 12, 26), "Boxing Day")]


def key(x):
    return f'IF(ISERROR({x}),"",UPPER(TRIM(SUBSTITUTE({x}&"","\u00a0"," "))))'


def chain(tests, final):
    out = final
    for t, m in reversed(tests):
        out = f"IF({t},{m},{out})"
    return out


def pick(cell, rng):
    return (f'IF(ISERROR({cell}),0,IF(TRIM({cell}&"")="",0,'
            f'IFERROR(MATCH(TRUE,INDEX(UPPER({rng})={key(cell)},0),0),0)))')


def baddate(c):
    """Typed but not a sensible date (blank is fine; future is fine)."""
    return f'OR(AND(TRIM({c}&"")<>"",NOT(ISNUMBER({c}))),AND(ISNUMBER({c}),OR(N({c})<36526,N({c})>73051)))'


def pastdate(c):
    """Typed but not a sensible date, or in the future (for things that have already happened)."""
    return f'OR({baddate(c)},AND(ISNUMBER({c}),INT(N({c}))>{TODAY}))'


wb = Workbook()
# ---------- Start Here ----------
s = wb.active; s.title = "Start Here"; s.column_dimensions["A"].width = 120
lines = [
    ("Job Booking Diary & Forward Work Planner (UK roofers and trades)", H1),
    ("See how far ahead each team is booked, when each job should finish (skipping weekends and bank holidays), which jobs clash,", NORM),
    ("and what still needs doing before a start date: materials, scaffold or skip, deposit, telling the customer.", NORM),
    ("", NORM),
    ("HOW TO USE", BOLD),
    ("1. 'Settings': business name, your teams (or just 'Me'), and how many days before a start you want reminders.", NORM),
    ("2. 'Days off': bank holidays for England and Wales 2026–2028 are filled in. Add your own holidays and shutdown days.", NORM),
    ("   Scotland and Northern Ireland have different bank holidays: change the list (gov.uk/bank-holidays).", NORM),
    ("3. 'Jobs': one row per job: name, customer, site, team, status, start date and working days (your estimate).", NORM),
    ("   As you get ready, fill in the date you ordered materials and arranged scaffold or a skip (or type 'Not needed'),", NORM),
    ("   the date you told the customer the start date, and the deposit you asked for and received.", NORM),
    ("   Keep the status up to date: Quoted → Booked → In progress → Finished (or Postponed / Cancelled).", NORM),
    ("4. 'Dashboard': jobs and value booked, working days and weeks booked ahead per team, the next free day, a 12-week", NORM),
    ("   planner (days booked per team each week), and the to-do list. 'To do' is the same list, printable.", NORM),
    ("Use the empty rows: don't insert rows above the first row (the Dashboard warns if you do). To remove a row, select its", NORM),
    ("yellow cells and press Delete. Don't type over the green cells.", NORM),
    ("", NORM),
    ("COLOUR KEY", BOLD),
    ("Blue text on yellow = type here.   Green = worked out.   'Check' says OK or what's wrong; rows that are not OK are left out", NORM),
    ("of everything (Dashboard counts, team days, clash check, planner) until they're fixed. The Dashboard says how many.", NORM),
    ("The example jobs, people and prices are made up: replace them with your own.", NORM),
    ("", NORM),
    ("GOOD TO KNOW", BOLD),
    ("• Working days are Monday to Friday, less the days on the 'Days off' tab. A job's finish date is worked out from its", NORM),
    ("  first working day on or after the start date. Weather isn't known in advance: when a job slips, change its start", NORM),
    ("  date or days, and the finish date, the planner and the clash check all move with it.", NORM),
    ("• 'Weeks booked ahead' counts booked working days from today and divides by 5. Gaps between jobs aren't counted,", NORM),
    ("  so also look at the 12-week planner and each team's next free working day.", NORM),
    ("• The Days off list applies to every team, and Saturdays are never counted as working days. If one person is off,", NORM),
    ("  add a day or two to that team's jobs instead. A job running past its planned finish shows on the to-do list until you", NORM),
    ("  add days or set it to Finished.", NORM),
    ("• Renamed a team in Settings? Change it on the Jobs tab too (Home > Find & Select > Replace).", NORM),
    ("• Only keep the customer details you need for the job, and keep the file somewhere safe (UK GDPR).", NORM),
    ("", NORM),
    ("• Made for desktop Microsoft Excel. Uses only long-standing functions and no macros. Not tested in Google Sheets or Numbers.", NORM),
    ("Made with the help of AI. The formulas were checked against worked examples.", GREY),
]
for i, (t, f) in enumerate(lines, 1):
    s.cell(row=i, column=1, value=t).font = f
s.page_setup.orientation = "landscape"; s.page_setup.fitToWidth = 1; s.page_setup.fitToHeight = 1
s.sheet_properties.pageSetUpPr.fitToPage = True
s.print_area = f"A1:A{len(lines)}"

# ---------- Lists ----------
Ls = wb.create_sheet("Lists")
Ls["A1"] = "Status"; Ls["A1"].font = BOLD; Ls.column_dimensions["A"].width = 30
for i, v in enumerate(STATUSES, 2):
    Ls[f"A{i}"] = v
Ls["C1"] = "These lists drive the drop-downs and the formulas: don't change them."; Ls["C1"].font = GREY
Ls.sheet_state = "hidden"
SL = f"Lists!$A$2:$A${len(STATUSES) + 1}"

# ---------- Settings ----------
S = wb.create_sheet("Settings")
S.column_dimensions["A"].width = 42; S.column_dimensions["B"].width = 26; S.column_dimensions["C"].width = 70
S["A1"] = "Settings"; S["A1"].font = H1
for r, lab, val, fmt, note in ((4, "Business name (optional)", "Example Roofing", "@", ""),
                               (5, "Test date (normally leave blank)", None, DATE,
                                "Only for trying the file: a date here freezes 'today'. Clear it for real use."),
                               (7, "Remind me this many days before a start", 10, "0",
                                "Within this many days, anything not done (materials, scaffold, deposit, customer told) goes on the to-do list.")):
    S[f"A{r}"] = lab; S[f"A{r}"].font = BOLD
    c = S[f"B{r}"]; c.value = val; c.font = BLUE; c.fill = INFILL; c.border = BOX; c.number_format = fmt
    S[f"C{r}"] = note; S[f"C{r}"].font = GREY
S["A6"] = "Today used"; S["A6"].font = BOLD
S["B6"] = '=IF(ISNUMBER(B5),INT(B5),TODAY())'; S["B6"].number_format = DATE; S["B6"].fill = OUTFILL; S["B6"].border = BOX
S["E7"] = '=IFERROR(IF(AND(ISNUMBER(B7),B7>=1,B7<=90,INT(B7)=B7),B7,10),10)'; S["E7"].font = GREY
S["A9"] = "TEAMS (up to 5; one is fine)"; S["A9"].font = BOLD
T1, T2 = 10, 10 + NT - 1
TEAMS = ["Team A", "Team B"]
for i, r in enumerate(range(T1, T2 + 1)):
    S[f"A{r}"] = f"Team {i + 1}"
    c = S[f"B{r}"]; c.font = BLUE; c.fill = INFILL; c.border = BOX
    if i < len(TEAMS):
        c.value = TEAMS[i]
    S[f"E{r}"] = "=" + key(f"B{r}"); S[f"E{r}"].font = GREY
    S[f"C{r}"] = f'=IF(ISERROR(B{r}),"ERROR VALUE: RETYPE IT",IF(E{r}="","",IF(SUMPRODUCT(--($E${T1}:$E${T2}=E{r}))>1,"SAME NAME TWICE","")))'
    S[f"C{r}"].font = REDF
TL = f"Settings!$B${T1}:$B${T2}"; TK = f"Settings!$E${T1}:$E${T2}"
S.column_dimensions["E"].hidden = True
S["D16"] = ('=IF(ISERROR(B5),"Test date: error value, clear it. ",IF(AND(TRIM(B5&"")<>"",OR(NOT(ISNUMBER(B5)),N(B5)<36526,N(B5)>73051)),"Test date: type a date or leave blank. ",""))'
            '&IF(ISERROR(B7),"Reminder days: error value, retype it (10 is used until you do). ",IF(E7<>B7,"Reminder days: type a whole number from 1 to 90 (10 is used until you do). ",""))'
            f'&IF(COUNTIF(C{T1}:C{T2},"SAME*")>0,"Two teams have the same name. ","")'
            f'&IF(COUNTIF(C{T1}:C{T2},"ERROR*")>0,"A team name has an error value. ","")'
            f'&IF(SUMPRODUCT(--(E{T1}:E{T2}<>""))=0,"Type at least one team (e.g. Me). ","")')
S["D16"].font = GREY; S.column_dimensions["D"].hidden = True
S["A16"] = "CHECKS"; S["A16"].font = BOLD
S["B16"] = '=IF(D16="","All OK",TRIM(D16))'; S["B16"].font = BOLD; S["B16"].border = BOX
S.merge_cells("B16:C16"); S["B16"].alignment = Alignment(wrap_text=True, vertical="top"); S.row_dimensions[16].height = 30
S.conditional_formatting.add("B16", FormulaRule(formula=['$B$16<>"All OK"'], fill=PINK))
for rng_, kw in (("B5", dict(type="date", operator="between", formula1="36526", formula2="73051", error="Type a date, or leave blank.")),
                 ("B7", dict(type="whole", operator="between", formula1="1", formula2="90", error="Type a number of days, 1 to 90."))):
    dv = DataValidation(allow_blank=True, showErrorMessage=True, errorTitle="Check", **kw)
    S.add_data_validation(dv); dv.add(rng_)
S.print_area = "A1:C16"
S.page_setup.orientation = "landscape"; S.page_setup.fitToWidth = 1; S.page_setup.fitToHeight = 1
S.sheet_properties.pageSetUpPr.fitToPage = True

# ---------- Days off ----------
Do = wb.create_sheet("Days off")
Do["A1"] = "Days off (bank holidays and your own)"; Do["A1"].font = H1
Do["A2"] = ("England and Wales bank holidays 2026–2028 from gov.uk/bank-holidays (checked 19 Dec 2026). Scotland and Northern "
            "Ireland differ: change the list. Add your own holidays and shutdowns in the empty rows.")
Do["A2"].font = GREY; Do["A2"].alignment = Alignment(wrap_text=True, vertical="top")
Do.merge_cells("A2:D3"); Do.row_dimensions[2].height = 30
for j, (h, w) in enumerate(zip(["Date", "What", "h: date num", "Check"], [16, 40, 10, 34]), 1):
    c = Do.cell(row=5, column=j, value=h); c.font = H2 if j != 3 else GREY
    if j != 3:
        c.fill = HFILL; c.border = BOX
    Do.column_dimensions[c.column_letter].width = w
for r in range(H1R, H2R + 1):
    Do[f"C{r}"] = f'=IFERROR(IF(AND(ISNUMBER(A{r}),A{r}>=36526,A{r}<=73051),INT(A{r}),36526),36526)'
    Do[f"C{r}"].font = GREY
    Do[f"D{r}"] = (f'=IF(ISERROR(A{r}),"ERROR VALUE: RETYPE IT",IF(TRIM(A{r}&"")="",IF(TRIM(B{r}&"")="","","NO DATE"),'
                   f'IF(OR(NOT(ISNUMBER(A{r})),N(A{r})<36526,N(A{r})>73051),"TYPE A REAL DATE","OK")))')
    for col in "AB":
        c = Do[f"{col}{r}"]; c.font = BLUE; c.fill = INFILL; c.border = BOX
    Do[f"A{r}"].number_format = DDD
    Do[f"D{r}"].fill = OUTFILL; Do[f"D{r}"].border = BOX
for i, (d, t) in enumerate(BANK):
    Do[f"A{H1R + i}"] = d; Do[f"B{H1R + i}"] = t
Do.column_dimensions["C"].hidden = True
Do.conditional_formatting.add(f"D{H1R}:D{H2R}", FormulaRule(formula=[f'AND($D{H1R}<>"",$D{H1R}<>"OK")'], fill=PINK))
dv = DataValidation(type="date", operator="between", formula1="36526", formula2="73051", allow_blank=True,
                    showErrorMessage=True, errorTitle="Date", error="Type a date, e.g. 24/12/2026.")
Do.add_data_validation(dv); dv.add(f"A{H1R}:A{H2R}")
Do.freeze_panes = "A6"
Do.page_setup.fitToWidth = 1; Do.page_setup.fitToHeight = 0
Do.sheet_properties.pageSetUpPr.fitToPage = True

# ---------- Jobs ----------
Jb = wb.create_sheet("Jobs")
Jb["A1"] = "Jobs"; Jb["A1"].font = H1
Jb["A2"] = (f"One row per job (up to {J2 - J1 + 1}). Booked and In progress jobs need a team, a start date and working days. "
            "Scaffold / skip: the date you booked it, or type 'Not needed'.")
Jb["A2"].font = GREY
jh = ["Job name", "Customer", "Site / address", "Team (pick)", "Status (pick)", "Start date", "Working\ndays", "Job price £",
      "Deposit\nasked £", "Deposit\nreceived £", "Materials ordered\n(date or\nNot needed)", "Scaffold / skip\narranged (date\nor Not needed)", "Date you told\nthe customer\nthe start date",
      "Notes", "First\nworking day", "Planned\nfinish", "Days to\nstart", "Next step", "Check"]
widths = [24, 18, 22, 12, 20, 12, 10, 12, 10, 10, 14, 15, 14, 18, 15, 15, 8, 46, 30]
for j, (h, w) in enumerate(zip(jh, widths), 1):
    c = Jb.cell(row=5, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
    c.alignment = Alignment(wrap_text=True, vertical="center"); Jb.column_dimensions[c.column_letter].width = w
Jb.row_dimensions[5].height = 58
helpers = ["any", "name key", "team#", "status#", "ok", "active", "first day", "finish", "team key", "clash", "todo key",
           "problem key", "days left", "deposit due", "missing", "check", "next step", "price", "typed over", "free raw", "free cand"]
HC = {h: CL_(20 + i) for i, h in enumerate(helpers)}          # T, U, V, ...
WK1 = 20 + len(helpers)                                        # first weekly column
WKC = [CL_(WK1 + k) for k in range(NW)]
for h, col in HC.items():
    Jb[f"{col}5"] = "h: " + h; Jb[f"{col}5"].font = GREY
for k, col in enumerate(WKC):
    Jb[f"{col}5"] = f"h: wk{k + 1}"; Jb[f"{col}5"].font = GREY
LAST_HELPER = WKC[-1]
# week starts live on the Dashboard (row PL1.. column A)
PL1 = 27
def wk(k):
    return f"Dashboard!$A${PL1 + k}"


def jr(h):
    col = HC.get(h, h)
    return f"Jobs!${col}${J1}:${col}${J2}"


for r in range(J1, J2 + 1):
    g = {h: f"{c}{r}" for h, c in HC.items()}
    Jb[g["any"]] = f'=IFERROR(IF(SUMPRODUCT(LEN(TRIM(A{r}:N{r})))>0,1,0),1)'
    Jb[g["name key"]] = "=" + key(f"A{r}")
    Jb[g["team#"]] = f'=IF(ISERROR(D{r}),0,IF(TRIM(D{r}&"")="",0,IFERROR(MATCH(TRUE,INDEX({TK}={key(f"D{r}")},0),0),0)))'
    Jb[g["status#"]] = "=" + pick(f"E{r}", SL)
    st = g["status#"]; ld = f"OR({st}=2,{st}=3,{st}=4)"; act = f"OR({st}=2,{st}=3)"
    def nn(c):
        return f'OR({key(c)}="NOT NEEDED",{key(c)}="N/A",{key(c)}="NA",{key(c)}="NONE",{key(c)}="-")'
    Jb[g["check"]] = "=" + chain([
        (f"SUMPRODUCT(--ISERROR(A{r}:N{r}))>0", '"ERROR VALUE IN ROW: RETYPE IT"'),
        (f'{g["any"]}=0', '""'),
        (f'{g["name key"]}=""', '"TYPE A JOB NAME"'),
        (f'TRIM(E{r}&"")=""', '"PICK A STATUS"'),
        (f"{st}=0", '"STATUS NOT IN LIST"'),
        (f'AND({act},TRIM(D{r}&"")<>"",{g["team#"]}=0)', '"TEAM NOT IN SETTINGS (RENAMED? CHANGE IT HERE TOO)"'),
        (f'AND(OR({st}=2,{st}=3),TRIM(D{r}&"")="")', '"PICK A TEAM"'),
        (f'AND({act},TRIM(F{r}&"")="")', '"NO START DATE"'),
        (baddate(f"F{r}"), '"START: TYPE A REAL DATE"'),
        (f'AND({act},TRIM(G{r}&"")="")', '"HOW MANY WORKING DAYS?"'),
        (f'AND(TRIM(G{r}&"")<>"",OR(NOT(ISNUMBER(G{r})),N(G{r})<1,N(G{r})>500,INT(N(G{r}))<>N(G{r})))', '"WORKING DAYS: WHOLE NUMBER, 1 OR MORE"'),
        (f'OR(AND(TRIM(H{r}&"")<>"",NOT(ISNUMBER(H{r}))),N(H{r})<0)', '"PRICE: NUMBER, 0 OR MORE"'),
        (f'OR(AND(TRIM(I{r}&"")<>"",NOT(ISNUMBER(I{r}))),N(I{r})<0)', '"DEPOSIT ASKED: NUMBER, 0 OR MORE"'),
        (f'OR(AND(TRIM(J{r}&"")<>"",NOT(ISNUMBER(J{r}))),N(J{r})<0)', '"DEPOSIT RECEIVED: NUMBER, 0 OR MORE"'),
        (f'AND(NOT({nn(f"K{r}")}),{baddate(f"K{r}")})', '"MATERIALS: A DATE OR \'NOT NEEDED\'"'),
        (f'AND(NOT({nn(f"L{r}")}),{baddate(f"L{r}")})', '"SCAFFOLD / SKIP: A DATE OR \'NOT NEEDED\'"'),
        (baddate(f"M{r}"), '"TOLD THE CUSTOMER: TYPE A REAL DATE"'),
    ], '"OK"')
    Jb[f"S{r}"] = f'={g["check"]}'
    ok = g["ok"]
    Jb[ok] = f'=IF({g["check"]}="OK",1,0)'
    Jb[g["active"]] = f'=IF({ok}<>1,0,IF(OR({st}=2,{st}=3),1,0))'
    Jb[g["first day"]] = f'=IF({ok}<>1,0,IF(AND({ld},ISNUMBER(F{r})),WORKDAY(INT(F{r})-1,1,{HOL}),0))'
    Jb[g["finish"]] = f'=IF({g["first day"]}=0,0,WORKDAY({g["first day"]},MAX(1,N(G{r}))-1,{HOL}))'
    Jb[g["team key"]] = f'=IF({g["active"]}=1,INDEX({TK},{g["team#"]}),"")'
    fd, fn = g["first day"], g["finish"]
    Jb[g["clash"]] = (f'=IF({g["active"]}<>1,0,IF(SUMPRODUCT(({jr("team key")}={g["team key"]})*({jr("active")}=1)'
                      f'*({jr("first day")}<={fn})*({jr("finish")}>={fd}))>1,1,0))')
    Jb[g["days left"]] = f'=IF(OR({g["active"]}<>1,{fn}<{TODAY}),0,NETWORKDAYS(MAX({fd},{TODAY}),{fn},{HOL}))'
    Jb[g["deposit due"]] = f'=IF({g["active"]}<>1,0,MAX(0,ROUND(N(I{r})-N(J{r}),2)))'
    Jb[g["price"]] = f'=IF({ok}=1,N(H{r}),0)'
    Jb[g["missing"]] = (f'=IF({g["active"]}<>1,"",IF(TRIM(K{r}&"")="","order materials (or type Not needed), ","")'
                        f'&IF(TRIM(L{r}&"")="","book scaffold / skip (or type Not needed), ","")'
                        f'&IF({g["deposit due"]}>0,"deposit "&TEXT({g["deposit due"]},"£#,##0.00")&" not in, ","")'
                        f'&IF(TRIM(M{r}&"")="","tell the customer, ",""))')
    ms = g["missing"]; dts = f"({fd}-{TODAY})"
    when_u = f'IF({dts}=0,"TODAY",IF({dts}=1,"TOMORROW","IN "&{dts}&" DAYS"))'
    when_l = f'IF({dts}=0,"today",IF({dts}=1,"tomorrow","in "&{dts}&" days"))'
    booked = chain([
        (f"{fn}<{TODAY}", '"DATES HAVE PASSED: SET IN PROGRESS / FINISHED, OR MOVE THE DATE"'),
        (f"{fd}<{TODAY}", '"SHOULD HAVE STARTED: SET IN PROGRESS, OR MOVE THE DATE"'),
        (f"{dts}<={WARN}", f'IF({ms}="","Ready: starts "&{when_l},"STARTS "&{when_u}&": "&LEFT({ms},LEN({ms})-2))'),
        (f'TRIM(M{r}&"")=""', '"Booked: tell the customer the start date"'),
    ], '"Booked"')
    nxt = chain([
        (f"{ok}<>1", '""'),
        (f"{st}=1", '"Quoted: not booked yet"'),
        (f"{st}=2", booked),
        (f"{st}=3", f'IF({fd}>{TODAY},"IN PROGRESS BUT THE START DATE IS IN THE FUTURE: CHECK IT",IF({fn}<{TODAY},"PAST THE PLANNED FINISH: SET FINISHED, OR ADD DAYS","In progress: planned finish "&TEXT({fn},"ddd dd/mm")))'),
        (f"{st}=4", f'IF(AND(ISNUMBER(F{r}),INT(N(F{r}))>{TODAY}),"Finished (but the start date is in the future?)","Finished")'),
        (f"{st}=5", '"Postponed: pick a new date"'),
    ], '"Cancelled"')
    Jb[g["next step"]] = f'=IF({g["clash"]}=1,"CLASH: "&TRIM(D{r}&"")&" has another job on the same days. ","")&{nxt}'
    Jb[f"R{r}"] = f'={g["next step"]}'
    Jb[g["todo key"]] = (f'=IF({g["active"]}<>1,"",IF(OR({g["clash"]}=1,{fn}<{TODAY},AND({st}=2,{fd}<{TODAY}),AND({st}=3,{fd}>{TODAY}),'
                         f'AND({st}=2,{dts}<={WARN},{ms}<>"")),{fd}*1000+ROW(),""))')
    Jb[g["problem key"]] = f'=IF(AND({g["check"]}<>"",{g["check"]}<>"OK"),ROW(),"")'
    Jb[f"O{r}"] = f'=IF({fd}=0,"",{fd})'
    Jb[f"P{r}"] = f'=IF({fd}=0,"",{fn})'
    Jb[f"Q{r}"] = f'=IF(AND({g["active"]}=1,{st}=2),{dts},"")'
    Jb[g["typed over"]] = (f'=IFERROR(IF({ok}<>1,IF(AND(S{r}<>{g["check"]},{g["any"]}=1),1,0),'
                           f'IF(OR(S{r}<>{g["check"]},R{r}<>{g["next step"]},N(O{r})<>{fd},N(P{r})<>{fn}),1,0)),1)')
    Jb[g["free raw"]] = f'=IF({g["active"]}<>1,0,WORKDAY({fn},1,{HOL}))'
    fr = g["free raw"]
    Jb[g["free cand"]] = (f'=IF(OR({g["active"]}<>1,{fr}<Dashboard!$L$17),99999,IF(SUMPRODUCT(({jr("team key")}={g["team key"]})'
                          f'*({jr("active")}=1)*({jr("first day")}<={fr})*({jr("finish")}>={fr}))>0,99999,{fr}))')
    for k, col in enumerate(WKC):
        ws_ = wk(k)
        Jb[f"{col}{r}"] = (f'=IF({g["active"]}<>1,0,IF(OR({fd}>{ws_}+4,{fn}<{ws_}),0,'
                           f'NETWORKDAYS(MAX({fd},{ws_}),MIN({fn},{ws_}+4),{HOL})))')
    for col in "ABCDEFGHIJKLMN":
        c = Jb[f"{col}{r}"]; c.font = BLUE; c.fill = INFILL; c.border = BOX
    for col in "OPQRS":
        c = Jb[f"{col}{r}"]; c.fill = OUTFILL; c.border = BOX; c.alignment = Alignment(wrap_text=True, vertical="top")
    for col in "FKLMOP":
        Jb[f"{col}{r}"].number_format = DATE
    for col in "OP":
        Jb[f"{col}{r}"].number_format = DDD
    for col in "HIJ":
        Jb[f"{col}{r}"].number_format = GBP
    Jb[f"Q{r}"].number_format = "0"
    for col in list(HC.values()) + WKC:
        Jb[f"{col}{r}"].font = GREY
Jb.column_dimensions.group(HC["any"], LAST_HELPER, hidden=True)
Jb.freeze_panes = "B6"
Jb.conditional_formatting.add(f"S{J1}:S{J2}", FormulaRule(formula=[f'AND($S{J1}<>"",$S{J1}<>"OK")'], fill=PINK))
Jb.conditional_formatting.add(f"R{J1}:R{J2}", FormulaRule(formula=[f'ISNUMBER(${HC["todo key"]}{J1})'], fill=AMBER))
for rng_, src, msg in ((f"D{J1}:D{J2}", TL, "Pick a team (set them up in Settings)."),
                       (f"E{J1}:E{J2}", SL, "Pick a status from the list.")):
    dv = DataValidation(type="list", formula1=src, allow_blank=True, showErrorMessage=True, errorTitle="Pick", error=msg)
    Jb.add_data_validation(dv); dv.add(rng_)
dv = DataValidation(type="date", operator="between", formula1="36526", formula2="73051", allow_blank=True,
                    showErrorMessage=True, errorTitle="Date", error="Type a date, e.g. 04/01/2027.")
Jb.add_data_validation(dv); dv.add(f"F{J1}:F{J2}"); dv.add(f"M{J1}:M{J2}")
dv = DataValidation(type="whole", operator="between", formula1="1", formula2="500", allow_blank=True,
                    showErrorMessage=True, errorTitle="Days", error="Type a whole number of working days.")
Jb.add_data_validation(dv); dv.add(f"G{J1}:G{J2}")
dv = DataValidation(type="decimal", operator="between", formula1="0", formula2="10000000", allow_blank=True,
                    showErrorMessage=True, errorTitle="Money", error="Type an amount, 0 or more.")
Jb.add_data_validation(dv); dv.add(f"H{J1}:J{J2}")
QUO, BOOK, INPR, FIN, POST, CANC = STATUSES
jex = [("Oak Lane re-roof", "Mr E Example", "7 Oak Lane", "Team A", BOOK, D(2027, 1, 4), 8, 9800, 1000, 1000,
        D(2026, 12, 15), D(2026, 12, 16), D(2026, 12, 10)),
       ("Mill St chimney rebuild", "Ms F Example", "22 Mill Street", "Team B", BOOK, D(2026, 12, 22), 3, 2400, 300, None,
        None, D(2026, 12, 18), D(2026, 12, 17)),
       ("High St flat roof", "Mr G Example", "5 High Street", "Team A", INPR, D(2026, 12, 14), 6, 3100, 500, 500,
        D(2026, 12, 9), NOTNEEDED, D(2026, 12, 7)),
       ("Elm Rd gutters", "Mrs A Example", "12 Elm Road", "Team B", BOOK, D(2026, 12, 23), 2, 380, None, None,
        D(2026, 12, 16), NOTNEEDED, D(2026, 12, 16)),
       ("Park Ave re-roof", "Mr C Example", "40 Park Avenue", None, QUO, None, 7, 7200),
       ("Church St repairs", "Mr D Example", "3 Church Street", "Team A", BOOK, D(2027, 1, 14), 2, 450, None, None,
        None, None, None),
       ("Bridge Rd repair", "Mr H Example", "9 Bridge Road", "Team A", POST, None, 1, 280)]
for i, row in enumerate(jex):
    for j, v in enumerate(row):
        if v not in (None, ""):
            Jb.cell(row=J1 + i, column=j + 1, value=v)
Jb.print_title_rows = "5:5"; Jb.page_setup.orientation = "landscape"
Jb.page_setup.fitToWidth = 1; Jb.page_setup.fitToHeight = 0; Jb.sheet_properties.pageSetUpPr.fitToPage = True

# ---------- Dashboard ----------
Db = wb.create_sheet("Dashboard", 1)
for col, w in zip("ABCDEFGHIJ", [44, 16, 16, 17, 17, 16, 18, 3, 3, 95]):
    Db.column_dimensions[col].width = w
Db["A1"] = '="Job Booking Diary"&IF(ISERROR(Settings!B4),"",IF(TRIM(Settings!B4&"")="",""," - "&TRIM(Settings!B4&"")))'
Db["A1"].font = H1
Db["A2"] = '="Today: "&TEXT(Settings!B6,"ddd dd/mm/yyyy")'; Db["A2"].font = GREY
Db["A4"] = "JOBS"; Db["A4"].font = BOLD; Db["B4"] = "Jobs"; Db["C4"] = "Value £"
for c in ("B4", "C4"):
    Db[c].font = GREY
ok_ = f'({jr("ok")}=1)'
for i, (lab, n) in enumerate([("Booked", 2), ("In progress", 3), ("Quoted, not booked", 1), ("Postponed (no date yet)", 5)]):
    r = 5 + i
    Db[f"A{r}"] = lab
    Db[f"B{r}"] = f'=SUMPRODUCT({ok_}*({jr("status#")}={n}))'
    Db[f"C{r}"] = f'=SUMPRODUCT({ok_}*({jr("status#")}={n})*{jr("price")})'
    Db[f"C{r}"].number_format = GBP
    for col in "BC":
        Db[f"{col}{r}"].fill = OUTFILL; Db[f"{col}{r}"].border = BOX
other = [(9, "Deposits not received yet (booked jobs)", f'=SUMPRODUCT({jr("deposit due")})', GBP,
          f'=SUMPRODUCT(--({jr("deposit due")}>0))'),
         (10, "Jobs in a clash (same team, same days)", None, None, f'=SUM({jr("clash")})'),
         (11, "To-do items", None, None, f'=COUNT({jr("todo key")})'),
         (12, "Jobs rows with a problem (left out)", None, None, f'=COUNT({jr("problem key")})'),
         (13, "Jobs rows used (of {:,})".format(J2 - J1 + 1), None, None, f'=SUM({jr("any")})')]
for r, lab, money, fmt, cnt in other:
    Db[f"A{r}"] = lab
    if money:
        Db[f"C{r}"] = money; Db[f"C{r}"].number_format = fmt; Db[f"C{r}"].fill = OUTFILL; Db[f"C{r}"].border = BOX
    Db[f"B{r}"] = cnt; Db[f"B{r}"].fill = OUTFILL; Db[f"B{r}"].border = BOX
for r in (10, 12):
    Db.conditional_formatting.add(f"B{r}", FormulaRule(formula=[f"$B${r}>0"], fill=PINK))
for r in (9, 11):
    Db.conditional_formatting.add(f"B{r}", FormulaRule(formula=[f"$B${r}>0"], fill=AMBER))
nof = f'IFERROR(SUMPRODUCT((LEN(TRIM({jr("A")}&{jr("E")}&{jr("F")}))>0)*({jr("S")}="")),0)'
Db["L14"] = ('=IF(Settings!B16<>"All OK","Settings: "&Settings!B16&" ","")'
             '&IF(ISNUMBER(Settings!B5),"Today is fixed at "&TEXT(Settings!B5,"dd/mm/yyyy")&" by the test date in Settings: clear it for real use. ","")'
             f'&IF(OR(ROWS(Jobs!$A$1:$A${J2})>{J2},ROWS(\'Days off\'!$A$1:$A${H2R})>{H2R}),'
             '"Rows were inserted on Jobs or Days off: an inserted row has no formulas. Delete it again (right-click the row number > Delete) and use the empty rows. ","")'
             f'&IF(SUM({jr("typed over")})>0,"A green (worked-out) cell has been typed over on Jobs: copy the formula back from the row above. ","")'
             f'&IF(COUNTIF(\'Days off\'!$D${H1R}:$D${H2R},"?*")-COUNTIF(\'Days off\'!$D${H1R}:$D${H2R},"OK")>0,"Days off: a row needs fixing (it is ignored). ","")'
             f'&IF(MAX(\'Days off\'!$C${H1R}:$C${H2R})<{TODAY}+120,"Days off: add next year\'s bank holidays (gov.uk/bank-holidays). ","")'
             f'&IF(SUM({jr("any")})>{J2 - J1 + 1 - 15},"Jobs is nearly full: save a copy as an archive and clear old finished jobs. ","")'
             f'&IF({nof}>0,"Jobs row "&IFERROR(MATCH(1,INDEX((LEN(TRIM({jr("A")}&{jr("E")}&{jr("F")}))>0)*({jr("S")}=""),0),0)+{J1 - 1},"?")&" has lost its formulas: copy a working row\'s formulas over it (its figures may be wrong or missing). ","")'
             f'&IF(COUNT({jr("problem key")})>0,COUNT({jr("problem key")})&" Jobs row(s) need fixing and are left out of the counts, team days, clash check and planner. ","")'
             f'&IF(COUNTA(Jobs!$A${J2 + 1}:$N$1000)>0,"Something is typed below Jobs row {J2}: it is left out. ","")')
Db["L14"].font = GREY; Db.column_dimensions["L"].hidden = True
Db["A14"] = "CHECKS"; Db["A14"].font = BOLD; Db["A14"].alignment = Alignment(vertical="top")
Db.merge_cells("B14:G14"); Db.row_dimensions[14].height = 45
Db["B14"] = '=IF(L14="","All OK",TRIM(L14))'; Db["B14"].font = BOLD; Db["B14"].border = BOX
Db["B14"].alignment = Alignment(wrap_text=True, vertical="top")
Db.conditional_formatting.add("B14", FormulaRule(formula=['$B$14<>"All OK"'], fill=PINK))
# teams
TR = 17
Db[f"A{TR - 1}"] = "TEAMS (booked and in-progress jobs)"; Db[f"A{TR - 1}"].font = BOLD
for j, h in enumerate(["Team", "Working days\nbooked ahead", "Weeks\nahead", "Next free\nworking day", "Free after the\nlast booking"], 1):
    c = Db.cell(row=TR, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
    c.alignment = Alignment(wrap_text=True, vertical="center")
Db.row_dimensions[TR].height = 30
for i, r0 in enumerate(range(T1, T2 + 1)):
    r = TR + 1 + i
    tk = f"Settings!$E${r0}"
    Db[f"A{r}"] = f'=IF({tk}="","",TRIM(Settings!$B${r0}&""))'
    tm = f'({jr("team key")}={tk})*({jr("active")}=1)'
    Db[f"B{r}"] = f'=IF(A{r}="","",SUMPRODUCT({tm}*{jr("days left")}))'
    Db[f"C{r}"] = f'=IF(A{r}="","",ROUND(B{r}/5,1))'
    Db[f"D{r}"] = (f'=IF(A{r}="","",IF(SUMPRODUCT({tm}*({jr("first day")}<=$L$17)*({jr("finish")}>=$L$17))=0,$L$17,'
                   f'SUMPRODUCT(MIN(({jr("team key")}={tk})*{jr("free cand")}+({jr("team key")}<>{tk})*99999))))')
    Db[f"E{r}"] = f'=IF(A{r}="","",WORKDAY(MAX({TODAY}-1,SUMPRODUCT(MAX({tm}*{jr("finish")}))),1,{HOL}))'
    Db[f"B{r}"].number_format = "0"; Db[f"C{r}"].number_format = "0.0"
    Db[f"D{r}"].number_format = DDD; Db[f"E{r}"].number_format = DDD
Db.conditional_formatting.add(f"A{TR + 1}:E{TR + NT}", FormulaRule(formula=[f'$A{TR + 1}<>""'], border=BOX))
Db[f"A{TR + NT + 1}"] = "   Weeks ahead = working days booked from today ÷ 5 (gaps between jobs aren't counted). Next free = first working day with no job."
Db["L17"] = f"=WORKDAY({TODAY}-1,1,{HOL})"; Db["L17"].font = GREY
Db[f"A{TR + NT + 1}"].font = GREY
# 12-week planner
assert PL1 == TR + NT + 5, (PL1, TR + NT + 5)
Db[f"A{PL1 - 2}"] = "NEXT 12 WEEKS: working days booked per team (pink = more than the working days that week)"
Db[f"A{PL1 - 2}"].font = BOLD
c = Db.cell(row=PL1 - 1, column=1, value="Week starting (Monday)"); c.font = H2; c.fill = HFILL; c.border = BOX
for i, r0 in enumerate(range(T1, T2 + 1)):
    c = Db.cell(row=PL1 - 1, column=2 + i, value=f'=IF(Settings!$E${r0}="","",TRIM(Settings!$B${r0}&""))')
    c.font = H2; c.fill = HFILL; c.border = BOX
c = Db.cell(row=PL1 - 1, column=2 + NT, value="Working days\nin the week"); c.font = H2; c.fill = HFILL; c.border = BOX
c.alignment = Alignment(wrap_text=True)
Db.row_dimensions[PL1 - 1].height = 30
for k in range(NW):
    r = PL1 + k
    Db[f"A{r}"] = f"={TODAY}-WEEKDAY({TODAY},2)+1+IF(WEEKDAY({TODAY},2)>5,7,0)+{7 * k}"
    Db[f"A{r}"].number_format = DDD; Db[f"A{r}"].border = BOX
    for i, r0 in enumerate(range(T1, T2 + 1)):
        col = CL_(2 + i)
        Db[f"{col}{r}"] = (f'=IF(Settings!$E${r0}="","",SUMPRODUCT(({jr("team key")}=Settings!$E${r0})*{jr(WKC[k])}))')
        Db[f"{col}{r}"].border = BOX; Db[f"{col}{r}"].alignment = Alignment(horizontal="center")
    wcol = CL_(2 + NT)
    Db[f"{wcol}{r}"] = f"=NETWORKDAYS(A{r},A{r}+4,{HOL})"; Db[f"{wcol}{r}"].border = BOX
    Db[f"{wcol}{r}"].alignment = Alignment(horizontal="center")
last_pl = PL1 + NW - 1
rng = f"B{PL1}:{CL_(1 + NT)}{last_pl}"
Db.conditional_formatting.add(rng, FormulaRule(formula=[f'AND(ISNUMBER(B{PL1}),B{PL1}>${CL_(2 + NT)}{PL1})'], fill=PINK))
Db.conditional_formatting.add(rng, FormulaRule(formula=[f'AND(ISNUMBER(B{PL1}),B{PL1}>0,B{PL1}=${CL_(2 + NT)}{PL1})'], fill=AMBER))
Db[f"A{last_pl + 1}"] = "   Amber = fully booked that week. The week's working days leave out weekends and the Days off list."
Db[f"A{last_pl + 1}"].font = GREY
# on-screen lists (column J)
NTD, NPL = 30, 15
Db["J4"] = "TO DO (soonest start first; print it from the 'To do' tab)"; Db["J4"].font = BOLD
for k in range(1, NTD + 1):
    rr = f"MOD(SMALL({jr('todo key')},{k}),1000)"
    Db[f"J{4 + k}"] = (f'=IF(COUNT({jr("todo key")})<{k},"",TRIM(INDEX(Jobs!$A:$A,{rr})&"")&"  -  "&INDEX(Jobs!${HC["next step"]}:${HC["next step"]},{rr}))')
    Db[f"J{4 + k}"].font = SMALLF
Db[f"J{5 + NTD}"] = f'=IF(COUNT({jr("todo key")})>{NTD},"...and "&(COUNT({jr("todo key")})-{NTD})&" more: see the To do tab","")'
pl = 7 + NTD
Db[f"J{pl}"] = "JOBS ROWS TO FIX"; Db[f"J{pl}"].font = BOLD
for k in range(1, NPL + 1):
    rr = f"SMALL({jr('problem key')},{k})"
    Db[f"J{pl + k}"] = (f'=IF(COUNT({jr("problem key")})<{k},"","Row "&{rr}&": "&IFERROR(TRIM(INDEX(Jobs!$A:$A,{rr})&""),"")'
                        f'&"  -  "&INDEX(Jobs!${HC["check"]}:${HC["check"]},{rr}))')
    Db[f"J{pl + k}"].font = Font(name=F, size=9, color="C00000")
Db[f"J{pl + NPL + 1}"] = f'=IF(COUNT({jr("problem key")})>{NPL},"...and "&(COUNT({jr("problem key")})-{NPL})&" more: see the Check column on Jobs","")'
Db.print_area = f"A1:G{last_pl + 1}"
Db.page_setup.orientation = "portrait"; Db.page_setup.fitToWidth = 1; Db.page_setup.fitToHeight = 1
Db.sheet_properties.pageSetUpPr.fitToPage = True

# ---------- To do (printable) ----------
NTT = 60
Td = wb.create_sheet("To do", 2)
Td["A1"] = "To do"; Td["A1"].font = H1
Td["A2"] = ('="Soonest start first. "&COUNT(' + jr("todo key") + ')&" item(s). Today: "&TEXT(Settings!B6,"ddd dd/mm/yyyy")'
            '&IF(COUNT(' + jr("problem key") + ')>0,"  |  "&COUNT(' + jr("problem key") + ')&" Jobs row(s) need fixing first: see the Dashboard.","")')
Td["A2"].font = GREY
for j, (h, w) in enumerate(zip(["Job", "Team", "Starts", "Next step", "Jobs row"], [26, 12, 15, 70, 9]), 1):
    c = Td.cell(row=4, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
    Td.column_dimensions[c.column_letter].width = w
for k in range(1, NTT + 1):
    r = 4 + k
    rr = f"MOD(SMALL({jr('todo key')},{k}),1000)"
    has = f"COUNT({jr('todo key')})<{k}"
    Td[f"A{r}"] = f'=IF({has},"",TRIM(INDEX(Jobs!$A:$A,{rr})&""))'
    Td[f"B{r}"] = f'=IF({has},"",TRIM(INDEX(Jobs!$D:$D,{rr})&""))'
    Td[f"C{r}"] = f'=IF({has},"",INDEX(Jobs!${HC["first day"]}:${HC["first day"]},{rr}))'
    Td[f"D{r}"] = f'=IF({has},"",INDEX(Jobs!${HC["next step"]}:${HC["next step"]},{rr}))'
    Td[f"E{r}"] = f'=IF({has},"",{rr})'
    Td[f"C{r}"].number_format = DDD
    for col in "ABCDE":
        Td[f"{col}{r}"].alignment = Alignment(wrap_text=True, vertical="top")
Td.conditional_formatting.add(f"A5:E{4 + NTT}", FormulaRule(formula=['$A5<>""'], border=BOX))
Td[f"A{5 + NTT}"] = f'=IF(COUNT({jr("todo key")})>{NTT},"...and "&(COUNT({jr("todo key")})-{NTT})&" more: see Next step on the Jobs tab","")'
Td.print_title_rows = "4:4"; Td.page_setup.orientation = "landscape"
Td.page_setup.fitToWidth = 1; Td.page_setup.fitToHeight = 0; Td.sheet_properties.pageSetUpPr.fitToPage = True

for ws_ in wb.worksheets:
    ws_.page_setup.paperSize = 9
wb.move_sheet("Lists", offset=10)
wb.active = 0
wb.save(OUT)


def dyn(sheet, anycol, r1, r2, ncols):
    q = f"'{sheet}'"
    return (f"OFFSET({q}!$A$1,0,0,MAX({r1},SUMPRODUCT(MAX(({q}!${anycol}${r1}:${anycol}${r2}=1)*ROW({q}!${anycol}${r1}:${anycol}${r2})))),{ncols})")


names = {"Jobs": dyn("Jobs", HC["any"], J1, J2, 19),
         "Days off": (f"OFFSET('Days off'!$A$1,0,0,{H1R - 1}+MAX(1,SUMPRODUCT(MAX((LEN('Days off'!$A${H1R}:$A${H2R}&'Days off'!$B${H1R}:$B${H2R})>0)"
                      f"*(ROW('Days off'!$A${H1R}:$A${H2R})-{H1R - 1})))),4)"),
         "To do": f"OFFSET('To do'!$A$1,0,0,5+MAX(1,MIN({NTT},COUNT(Jobs!${HC['todo key']}${J1}:${HC['todo key']}${J2}))),5)"}
tmp = OUT + ".tmp"
with zipfile.ZipFile(OUT) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
    for item in zin.infolist():
        data = zin.read(item.filename)
        if item.filename == "xl/workbook.xml":
            x = data.decode("utf-8")
            dn = "".join(f'<definedName name="_xlnm.Print_Area" localSheetId="{wb.sheetnames.index(sh)}">'
                         + f.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("'", "&apos;") + "</definedName>" for sh, f in names.items())
            x = x.replace("<definedNames>", "<definedNames>" + dn, 1) if "<definedNames>" in x else \
                x.replace("</sheets>", "</sheets><definedNames>" + dn + "</definedNames>", 1)
            data = x.encode("utf-8")
        zout.writestr(item, data)
shutil.move(tmp, OUT)
print("saved", OUT)
