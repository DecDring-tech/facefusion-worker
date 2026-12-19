"""Build product 30: Team Holiday & Leave Planner (UK small trades firms).
Run: python3 build_holiday.py -> Team-Holiday-and-Leave-Planner-UK.xlsx, then recalc with the xlsx skill's recalc.py.
Working days are counted from each person's own working pattern with plain arithmetic (no NETWORKDAYS.INTL), so it works in
every desktop Excel. Bank holidays: England and Wales 2026-2028 from gov.uk/bank-holidays.json (fetched Dec 2026)."""
import datetime as dt
import os
import shutil
import zipfile
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
from openpyxl.utils import get_column_letter as CL_

OUT = os.environ.get("OUT_XLSX") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "Team-Holiday-and-Leave-Planner-UK.xlsx")
F = "Arial"
BLUE = Font(name=F, color="0000FF"); BOLD = Font(name=F, bold=True); NORM = Font(name=F)
H1 = Font(name=F, bold=True, size=16, color="1F3864"); H2 = Font(name=F, bold=True, color="FFFFFF")
GREY = Font(name=F, italic=True, color="595959", size=9); SMALLF = Font(name=F, size=9)
HFILL = PatternFill("solid", fgColor="1F3864"); INFILL = PatternFill("solid", fgColor="FFF2CC")
OUTFILL = PatternFill("solid", fgColor="E2EFDA"); PINK = PatternFill("solid", fgColor="FFC7CE")
AMBER = PatternFill("solid", fgColor="FFE699"); GREYFILL = PatternFill("solid", fgColor="D9D9D9")
thin = Side(style="thin", color="BFBFBF"); BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
DATE = 'dd/mm/yyyy'; DAYS = '0.0;-0.0;-'
D = dt.date
S1, S2 = 6, 35            # staff rows (30)
L1, L2 = 6, 505           # leave rows (500)
B1, B2 = 6, 55            # bank holiday rows (50)
YS = "Settings!$B$8"; YE = "Settings!$B$9"; TODAY = "Settings!$B$6"
BH_ON = 'Settings!$E$10="YES"'
BHS = [D(2026, 1, 1), D(2026, 4, 3), D(2026, 4, 6), D(2026, 5, 4), D(2026, 5, 25), D(2026, 8, 31), D(2026, 12, 25), D(2026, 12, 28),
       D(2027, 1, 1), D(2027, 3, 26), D(2027, 3, 29), D(2027, 5, 3), D(2027, 5, 31), D(2027, 8, 30), D(2027, 12, 27), D(2027, 12, 28),
       D(2028, 1, 3), D(2028, 4, 14), D(2028, 4, 17), D(2028, 5, 1), D(2028, 5, 29), D(2028, 8, 28), D(2028, 12, 25), D(2028, 12, 26)]
TYPES = [("Holiday", "HOLIDAY"), ("Sick", "SICK"), ("Unpaid leave", "UNPAID"), ("Other paid leave", "OTHERPAID"),
         ("Other unpaid", "OTHERUNPAID")]
WD = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
HOLR = f"'Bank holidays'!$C${B1}:$C${B2}"      # helper: clean dates (36526 for blanks / bad)


def key(x):
    return f'IF(ISERROR({x}),"",UPPER(TRIM(SUBSTITUTE({x}&"","\u00a0"," "))))'


def chain(tests, final):
    out = final
    for t, m in reversed(tests):
        out = f"IF({t},{m},{out})"
    return out


def num_bad(c):
    return f'OR(AND(TRIM({c}&"")<>"",NOT(ISNUMBER({c}))),N({c})<0)'


def date_bad(c):
    return f'AND(TRIM({c}&"")<>"",OR(NOT(ISNUMBER({c})),N({c})<36526,N({c})>73051))'


def wdays(s, e, pat):
    """Working days from s to e (dates) on pattern pat (7-char '1'/'0' text, Mon..Sun), not counting bank holidays."""
    wk = [2, 3, 4, 5, 6, 7, 1]   # WEEKDAY(,1) number of Mon..Sun
    parts = "+".join(f'(MID({pat},{i + 1},1)="1")*INT((WEEKDAY({s}-{w})+{e}-{s})/7)' for i, w in enumerate(wk))
    bh = f'SUMPRODUCT(({HOLR}>={s})*({HOLR}<={e})*(MID({pat},WEEKDAY({HOLR},2),1)="1"))'
    return f"IF({e}<{s},0,{parts}-{bh})"


wb = Workbook()
# ---------- Start Here ----------
s = wb.active; s.title = "Start Here"; s.column_dimensions["A"].width = 120
lines = [
    ("Team Holiday & Leave Planner (UK small firms and trades) – one leave year", H1),
    ("Who's off when, how much holiday each person has left, and the days when too many people are off at once.", NORM),
    ("", NORM),
    ("HOW TO USE", BOLD),
    ("1. 'Settings': your leave year start date, whether bank holidays come out of the holiday allowance, any extra company", NORM),
    ("   days, and how many people can be off at once before it's flagged.", NORM),
    ("2. 'Staff': one row per person. Put Y under each day they normally work. Start date only if they started during this", NORM),
    ("   leave year; leaving date if they're leaving. Carry-over: days brought from last year (if you allow it).", NORM),
    ("   The sheet works out the holiday for the year (pro rata for part-time, starters and leavers), the bank holidays that", NORM),
    ("   fall on their working days, holiday taken and booked, and what's left.", NORM),
    ("3. 'Leave': one row per spell of leave: name, type, first day, last day (blank = one day), half day (one-day rows only).", NORM),
    ("   Only the person's own working days count; weekends they don't work and bank holidays are skipped.", NORM),
    ("4. 'Dashboard': who's off today, everyone's holiday left, a 12-week calendar of how many people are off each day,", NORM),
    ("   and anything that needs fixing.", NORM),
    ("5. 'Bank holidays': England and Wales 2026–2028 are filled in (gov.uk). Scotland or Northern Ireland: change the list.", NORM),
    ("Use a new copy for each leave year (copy the Staff tab across). Use the empty rows; don't insert rows above the first one.", NORM),
    ("To remove a row, select its yellow cells and press Delete. Don't type over the green cells.", NORM),
    ("", NORM),
    ("COLOUR KEY", BOLD),
    ("Blue text on yellow = type here.   Green = worked out.   Pink = needs fixing (left out of the totals until it's fixed).", NORM),
    ("Amber = worth a look. The example rows are made up: delete them before you start.", NORM),
    ("", NORM),
    ("GOOD TO KNOW (not legal advice – check gov.uk or Acas, and your contracts)", BOLD),
    ("• The minimum is 5.6 weeks a year: 28 days for someone working 5 days a week (the most anyone needs by law, even on 6 or 7", NORM),
    ("  days). Part-time workers get it pro rata: e.g. 3 days a week = 16.8 days. Bank holidays can be counted as part of it.", NORM),
    ("• Starters and leavers get a share for the part of the year they work. This file shares it out by calendar days and shows", NORM),
    ("  exact figures (gov.uk's examples round up to the nearest half day). In their first year, a worker builds up 1/12 of their", NORM),
    ("  leave each month, which limits how much they can take early on.", NORM),
    ("• Employers must pay for statutory leave that's built up and not taken when someone leaves. Money for holiday taken but", NORM),
    ("  not yet built up can only come out of final pay if that was agreed in writing beforehand.", NORM),
    ("• Booking: unless the contract says otherwise, a worker gives notice of at least twice the leave plus 1 day (3 days'", NORM),
    ("  notice for 1 day off); an employer refusing gives notice of the length of the leave plus 1 day.", NORM),
    ("• The leave year should be in the contract; if not, it starts on the worker's first day (for anyone who started after", NORM),
    ("  1 October 1998). The contract says how many days can be carried over, but by law leave missed through sickness (up to", NORM),
    ("  4 weeks, to be used within 18 months) or maternity and other family leave must be carried over (Acas).", NORM),
    ("• Bank holidays on top of the allowance ('No' in Settings): part-timers who don't work Mondays get fewer of them, so they", NORM),
    ("  may need a top-up to stay pro rata with full-timers (Acas). Bank holidays after the last date on the list aren't counted:", NORM),
    ("  the Dashboard warns when the leave year runs past it.", NORM),
    ("• Workers with irregular hours or who work only part of the year build up holiday differently (12.07% of hours worked for", NORM),
    ("  leave years starting on or after 1 April 2024). This file is for people with set working days: use gov.uk's holiday", NORM),
    ("  calculator for irregular-hours workers.", NORM),
    ("• Holiday still builds up while someone is off sick.", NORM),
    ("", NORM),
    ("• Made for desktop Microsoft Excel. Uses only long-standing functions and no macros. Not tested in Google Sheets or Numbers.", NORM),
    ("Made with the help of AI. The formulas were checked against worked examples.", GREY),
]
for i, (t, f) in enumerate(lines, 1):
    s.cell(row=i, column=1, value=t).font = f
s.page_setup.orientation = "portrait"; s.page_setup.fitToWidth = 1; s.page_setup.fitToHeight = 1
s.sheet_properties.pageSetUpPr.fitToPage = True
s.print_area = f"A1:A{len(lines)}"

# ---------- Lists ----------
Ls = wb.create_sheet("Lists")
Ls["A1"] = "Leave type"; Ls["B1"] = "key"; Ls["D1"] = "Yes/No"
for i, (t, k) in enumerate(TYPES, 2):
    Ls[f"A{i}"] = t; Ls[f"B{i}"] = k
Ls["D2"] = "Yes"; Ls["D3"] = "No"
Ls.sheet_state = "hidden"
TYPEL = f"Lists!$A$2:$A${len(TYPES) + 1}"; TYPEK = f"Lists!$B$2:$B${len(TYPES) + 1}"

# ---------- Settings ----------
S = wb.create_sheet("Settings")
S.column_dimensions["A"].width = 46; S.column_dimensions["B"].width = 18; S.column_dimensions["C"].width = 72
S["A1"] = "Settings"; S["A1"].font = H1
rows = [(4, "Business name (optional)", "Example Roofing", "@", ""),
        (5, "Test date (normally leave blank)", None, DATE, "Only for trying the file: a date here freezes 'today'. Clear it for real use."),
        (7, "Leave year starts on", D(2026, 4, 1), DATE, "Check your contracts. Many firms use 1 January or 1 April."),
        (10, "Bank holidays come out of the holiday allowance?", "Yes", "@",
         "Yes (common): a bank holiday on someone's working day uses a day of their allowance. No: extra (part-timers who don't work Mondays may need a top-up – Acas)."),
        (11, "Extra company days (for a 5-day week)", 0, "0.0", "On top of the legal minimum. Pro rata for part-time (no more for 6- or 7-day workers). 0 if none."),
        (12, "Most people off at once before it's flagged", 1, "0", "The 12-week calendar goes pink above this.")]
for r, lab, val, fmt, note in rows:
    S[f"A{r}"] = lab; S[f"A{r}"].font = BOLD
    c = S[f"B{r}"]; c.value = val; c.font = BLUE; c.fill = INFILL; c.border = BOX; c.number_format = fmt
    S[f"C{r}"] = note; S[f"C{r}"].font = GREY
S["A6"] = "Today used"; S["A6"].font = BOLD
S["B6"] = '=IFERROR(IF(AND(ISNUMBER(B5),N(B5)>=36526,N(B5)<=73051),INT(B5),TODAY()),TODAY())'
S["A8"] = "Leave year from"; S["A9"] = "Leave year to"
S["E7"] = '=IFERROR(IF(AND(ISNUMBER(B7),B7>=36526,B7<=73051,NOT(AND(MONTH(B7)=2,DAY(B7)=29))),INT(B7),DATE(YEAR(TODAY()),1,1)),DATE(YEAR(TODAY()),1,1))'
S["B8"] = "=E7"; S["B9"] = "=EDATE(E7,12)-1"
for c in ("B6", "B8", "B9"):
    S[c].number_format = DATE; S[c].fill = OUTFILL; S[c].border = BOX
S["E10"] = '=IF(' + key("B10") + '="NO","NO","YES")'
S["E11"] = '=IFERROR(IF(AND(ISNUMBER(B11),B11>=0,B11<=30),B11,0),0)'
S["E12"] = '=IFERROR(IF(AND(ISNUMBER(B12),B12>=0,INT(B12)=B12),B12,1),1)'
S.column_dimensions["E"].hidden = True; S.column_dimensions["D"].hidden = True
S["D14"] = (f'=IF(ISERROR(B5),"Test date: error value, clear it. ",IF({date_bad("B5")},"Test date: type a date or leave blank. ",""))'
            f'&IF(E7<>B7,"Leave year start: type a date, not 29 February (1 January of this year is used until you do). ","")'
            f'&IF(AND({key("B10")}<>"YES",{key("B10")}<>"NO"),"Bank holidays: type Yes or No (Yes is used until you do). ","")'
            f'&IF(IFERROR(E11<>B11,TRUE),"Extra company days: a number from 0 to 30 (0 is used until you do). ","")'
            f'&IF(IFERROR(E12<>B12,TRUE),"Most people off at once: a whole number, 0 or more (1 is used until you do). ","")')
S["D14"].font = GREY
S["A14"] = "CHECKS"; S["A14"].font = BOLD
S["B14"] = '=IF(D14="","All OK",TRIM(D14))'; S["B14"].font = BOLD; S["B14"].border = BOX
S.merge_cells("B14:C14"); S["B14"].alignment = Alignment(wrap_text=True, vertical="top"); S.row_dimensions[14].height = 30
S.conditional_formatting.add("B14", FormulaRule(formula=['$B$14<>"All OK"'], fill=PINK))
dv = DataValidation(type="list", formula1="Lists!$D$2:$D$3", allow_blank=True, showErrorMessage=True, errorTitle="Pick", error="Yes or No.")
S.add_data_validation(dv); dv.add("B10")
for rng_ in ("B5", "B7"):
    dv = DataValidation(type="date", operator="between", formula1="36526", formula2="73051", allow_blank=True,
                        showErrorMessage=True, errorTitle="Date", error="Type a date.")
    S.add_data_validation(dv); dv.add(rng_)
S.print_area = "A1:C14"
S.page_setup.orientation = "landscape"; S.page_setup.fitToWidth = 1; S.page_setup.fitToHeight = 1
S.sheet_properties.pageSetUpPr.fitToPage = True

# ---------- Bank holidays ----------
BHs = wb.create_sheet("Bank holidays")
BHs["A1"] = "Bank holidays"; BHs["A1"].font = H1
BHs["A2"] = "England and Wales 2026–2028 from gov.uk. Add, change or delete dates for your part of the UK. One date per row."
BHs["A2"].font = GREY
for j, (h, w) in enumerate([("Date", 14), ("Name (optional)", 30)], 1):
    c = BHs.cell(row=5, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
    BHs.column_dimensions[c.column_letter].width = w
BHs.column_dimensions["C"].hidden = True; BHs.column_dimensions["D"].width = 30
BHs["C5"] = "h: date"
for i, r in enumerate(range(B1, B2 + 1)):
    if i < len(BHS):
        BHs[f"A{r}"] = BHS[i]
    dup = "FALSE" if r == B1 else f"COUNTIF($C${B1}:C{r - 1},INT(N(A{r})))>0"
    BHs[f"C{r}"] = f'=IF(ISERROR(A{r}),36526,IF(AND(ISNUMBER(A{r}),N(A{r})>=36526,N(A{r})<=73051),IF({dup},36526,INT(A{r})),36526))'
    BHs[f"D{r}"] = (f'=IF(ISERROR(A{r}),"ERROR VALUE: RETYPE IT",IF(AND(TRIM(A{r}&"")<>"",C{r}=36526),'
                    f'IF(AND(ISNUMBER(A{r}),N(A{r})>=36526),"SAME DATE TWICE: COUNTED ONCE, DELETE ONE","NOT A DATE: LEFT OUT"),""))')
    BHs[f"D{r}"].font = Font(name=F, bold=True, color="C00000", size=9)
    for col in "AB":
        BHs[f"{col}{r}"].font = BLUE; BHs[f"{col}{r}"].fill = INFILL; BHs[f"{col}{r}"].border = BOX
    BHs[f"A{r}"].number_format = DATE
names = ["New Year's Day", "Good Friday", "Easter Monday", "Early May bank holiday", "Spring bank holiday", "Summer bank holiday",
         "Christmas Day", "Boxing Day (substitute day)", "New Year's Day", "Good Friday", "Easter Monday", "Early May bank holiday",
         "Spring bank holiday", "Summer bank holiday", "Christmas Day (substitute day)", "Boxing Day (substitute day)",
         "New Year's Day (substitute day)", "Good Friday", "Easter Monday", "Early May bank holiday", "Spring bank holiday",
         "Summer bank holiday", "Christmas Day", "Boxing Day"]
for i, n in enumerate(names):
    BHs[f"B{B1 + i}"] = n
dv = DataValidation(type="date", operator="between", formula1="36526", formula2="73051", allow_blank=True,
                    showErrorMessage=True, errorTitle="Date", error="Type a date.")
BHs.add_data_validation(dv); dv.add(f"A{B1}:A{B2}")
BHs.print_area = f"A1:B{B2}"

# ---------- Staff ----------
St = wb.create_sheet("Staff")
SN = "Staff"
St["A1"] = "Staff"; St["A1"].font = H1
St["A2"] = ('="Leave year "&TEXT(Settings!B8,"dd/mm/yyyy")&" to "&TEXT(Settings!B9,"dd/mm/yyyy")&". Put Y under each day '
            'the person normally works. Holiday figures are in days."')
St["A2"].font = GREY
sth = ["Name", "Started\n(if this year)", "Leaving\ndate", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun", "Extra days\nfor this person",
       "Carried over\nfrom last year", "Notes",
       "Days a\nweek", "Holiday for\nthe year", "Bank hols on\nworking days", "Holiday\ntaken", "Holiday\nbooked", "Holiday\nleft",
       "Sick\ndays", "Unpaid\ndays", "Check", "Next step"]
stw = [22, 11, 11, 5, 5, 5, 5, 5, 5, 5, 10, 11, 18, 7, 10, 11, 9, 9, 9, 7, 8, 30, 46]
for j, (h, w) in enumerate(zip(sth, stw), 1):
    c = St.cell(row=5, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
    c.alignment = Alignment(wrap_text=True, vertical="center"); St.column_dimensions[c.column_letter].width = w
St.row_dimensions[5].height = 32
shelp = ["any", "name key", "dup", "pat", "ndays", "from", "to", "frac", "full", "ok", "check", "next", "off today", "problem key",
         "typed over", "listkey", "left raw"]
SH = {h: CL_(24 + i) for i, h in enumerate(shelp)}       # X ...
for h, col in SH.items():
    St[f"{col}5"] = "h: " + h; St[f"{col}5"].font = GREY


def sr(h):
    col = SH.get(h, h)
    return f"{SN}!${col}${S1}:${col}${S2}"


# ---------- Leave ----------
Lv = wb.create_sheet("Leave")
LN = "Leave"
Lv["A1"] = "Leave"; Lv["A1"].font = H1
Lv["A2"] = ('="Leave year "&TEXT(Settings!B8,"dd/mm/yyyy")&" to "&TEXT(Settings!B9,"dd/mm/yyyy")&". One row per spell of leave. '
            'Last day blank = one day."')
Lv["A2"].font = GREY
lvh = ["Name (as on Staff)", "Type (pick)", "First day", "Last day", "Half day?\n(Yes/blank)", "Notes / agreed by",
       "Working days\n(this year)", "Taken /\nbooked", "In this\nleave year?", "Check"]
lvw = [22, 16, 12, 12, 10, 24, 11, 10, 14, 40]
for j, (h, w) in enumerate(zip(lvh, lvw), 1):
    c = Lv.cell(row=5, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
    c.alignment = Alignment(wrap_text=True, vertical="center"); Lv.column_dimensions[c.column_letter].width = w
Lv.row_dimensions[5].height = 32
lhelp = ["any", "staff#", "type", "pat", "s", "e", "s in", "e in", "raw days", "days", "taken", "booked", "ok", "check",
         "problem key", "overlap", "typed over", "half", "emp from", "emp to"]
LH = {h: CL_(11 + i) for i, h in enumerate(lhelp)}       # K ...
for h, col in LH.items():
    Lv[f"{col}5"] = "h: " + h; Lv[f"{col}5"].font = GREY


def lr(h):
    col = LH.get(h, h)
    return f"{LN}!${col}${L1}:${col}${L2}"


# Staff rows
for r in range(S1, S2 + 1):
    g = {h: f"{c}{r}" for h, c in SH.items()}
    St[g["any"]] = f'=IFERROR(IF(SUMPRODUCT(LEN(TRIM(A{r}:M{r})))>0,1,0),1)'
    St[g["name key"]] = "=" + key(f"A{r}")
    St[g["dup"]] = f'=IF({g["name key"]}="",0,COUNTIF({sr("name key")},{g["name key"]}))'
    St[g["pat"]] = "=" + "&".join(f'IF(OR({key(f"{c}{r}")}="Y",{key(f"{c}{r}")}="YES",{key(f"{c}{r}")}="X"),"1","0")' for c in "DEFGHIJ")
    St[g["ndays"]] = f'=LEN(SUBSTITUTE({g["pat"]},"0",""))'
    St[g["from"]] = f'=MAX({YS},IF(ISNUMBER(B{r}),INT(B{r}),0))'
    St[g["to"]] = f'=MIN({YE},IF(ISNUMBER(C{r}),INT(C{r}),{YE}))'
    St[g["frac"]] = f'=MAX(0,{g["to"]}-{g["from"]}+1)/({YE}-{YS}+1)'
    St[g["full"]] = f'=MIN(5.6*{g["ndays"]},28)+Settings!$E$11*MIN({g["ndays"]},5)/5+N(K{r})'
    St[g["check"]] = "=" + chain([
        (f"SUMPRODUCT(--ISERROR(A{r}:M{r}))>0", '"ERROR VALUE IN ROW: RETYPE IT"'),
        (f'{g["any"]}=0', '""'),
        (f'{g["name key"]}=""', '"NO NAME"'),
        (f'{g["dup"]}>1', '"SAME NAME TWICE: MAKE THEM DIFFERENT"'),
        (date_bad(f"B{r}"), '"STARTED: TYPE A DATE OR LEAVE BLANK"'),
        (date_bad(f"C{r}"), '"LEAVING: TYPE A DATE OR LEAVE BLANK"'),
        (f'AND(ISNUMBER(B{r}),ISNUMBER(C{r}),N(C{r})<N(B{r}))', '"LEAVING DATE IS BEFORE THE START DATE"'),
        (f'{g["ndays"]}=0', '"PUT Y UNDER THE DAYS THEY WORK"'),
        (f"OR({num_bad(f'K{r}')},N(K{r})>60)", '"EXTRA DAYS: A NUMBER FROM 0 TO 60"'),
        (f"OR({num_bad(f'L{r}')},N(L{r})>60)", '"CARRIED OVER: A NUMBER FROM 0 TO 60"'),
    ], '"OK"')
    St[f"V{r}"] = f'={g["check"]}'
    ok = g["ok"]
    St[ok] = f'=IF({g["check"]}="OK",1,0)'
    idx = f'ROWS($A${S1}:$A{r})'
    hol = f'IF({g["frac"]}=0,0,ROUND({g["full"]}*{g["frac"]}+N(L{r}),2))'
    bh = f'IF({BH_ON},SUMPRODUCT(({HOLR}>={g["from"]})*({HOLR}<={g["to"]})*(MID({g["pat"]},WEEKDAY({HOLR},2),1)="1")),0)'
    St[f"N{r}"] = f'=IF({ok}<>1,"",{g["ndays"]})'
    St[f"O{r}"] = f'=IF({ok}<>1,"",{hol})'
    St[f"P{r}"] = f'=IF({ok}<>1,"",{bh})'
    St[f"Q{r}"] = f'=IF({ok}<>1,"",SUMPRODUCT(({lr("staff#")}={idx})*({lr("type")}="HOLIDAY")*{lr("taken")}))'
    St[f"R{r}"] = f'=IF({ok}<>1,"",SUMPRODUCT(({lr("staff#")}={idx})*({lr("type")}="HOLIDAY")*{lr("booked")}))'
    St[g["left raw"]] = f'=IF({ok}<>1,0,ROUND(N(O{r})-N(P{r})-N(Q{r})-N(R{r}),2))'
    St[f"S{r}"] = f'=IF({ok}<>1,"",{g["left raw"]})'
    St[f"T{r}"] = f'=IF({ok}<>1,"",SUMPRODUCT(({lr("staff#")}={idx})*({lr("type")}="SICK")*{lr("days")}))'
    St[f"U{r}"] = f'=IF({ok}<>1,"",SUMPRODUCT(({lr("staff#")}={idx})*(({lr("type")}="UNPAID")+({lr("type")}="OTHERUNPAID"))*{lr("days")}))'
    leaver = f'AND(ISNUMBER(C{r}),N(C{r})>={YS},N(C{r})<={YE})'
    St[g["next"]] = "=" + chain([
        (f'{ok}<>1', '""'),
        (f'AND(ISNUMBER(C{r}),N(C{r})<{YS})', '"Left before this leave year: clear the row\'s yellow cells"'),
        (f'AND(ISNUMBER(B{r}),N(B{r})>{YE})', '"Starts after this leave year"'),
        (f'AND({leaver},{g["left raw"]}>0)', f'"LEAVER: "&TEXT({g["left raw"]},"0.0#")&" days built up and not taken (normally paid in final pay)"'),
        (f'AND({leaver},{g["left raw"]}<0)', f'"LEAVER: "&TEXT(-{g["left raw"]},"0.0#")&" days more taken than built up (take back only if agreed in writing beforehand)"'),
        (f'{g["left raw"]}<0', f'"OVER BY "&TEXT(-{g["left raw"]},"0.0#")&" DAYS (bank holidays + holiday taken and booked)"'),
    ], '""')
    St[f"W{r}"] = f'={g["next"]}'
    # off today: first ok leave row for this person covering today on a working day
    St[g["off today"]] = (f'=IF(OR({ok}<>1,MID({g["pat"]},WEEKDAY({TODAY},2),1)<>"1",COUNTIF({HOLR},{TODAY})>0),"",IFERROR(INDEX({TYPEL},'
                          f'MATCH(INDEX({lr("type")},MATCH(1,INDEX(({lr("staff#")}={idx})*({lr("ok")}=1)*({lr("s")}<={TODAY})*({lr("e")}>={TODAY}),0),0)),{TYPEK},0)),""))')
    St[g["listkey"]] = f'=IF({g["off today"]}="","",ROW())'
    St[g["problem key"]] = f'=IF(AND({g["check"]}<>"",{g["check"]}<>"OK"),ROW(),"")'
    St[g["typed over"]] = (f'=IFERROR(IF(OR(V{r}<>{g["check"]},W{r}<>{g["next"]}),1,IF({ok}<>1,0,'
                           f'IF(OR(N(O{r})<>{hol},N(S{r})<>{g["left raw"]}),1,0))),1)')
    for col in "ABCDEFGHIJKLM":
        c = St[f"{col}{r}"]; c.font = BLUE; c.fill = INFILL; c.border = BOX
    for col in "NOPQRSTUVW":
        c = St[f"{col}{r}"]; c.fill = OUTFILL; c.border = BOX; c.alignment = Alignment(wrap_text=True, vertical="top")
    for col in "BC":
        St[f"{col}{r}"].number_format = DATE
    for col in "KLOPQRSTU":
        St[f"{col}{r}"].number_format = DAYS
    for col in "DEFGHIJ":
        St[f"{col}{r}"].alignment = Alignment(horizontal="center")
    for col in SH.values():
        St[f"{col}{r}"].font = GREY
St.column_dimensions.group(SH["any"], SH[shelp[-1]], hidden=True)
St.freeze_panes = "B6"
St.conditional_formatting.add(f"V{S1}:V{S2}", FormulaRule(formula=[f'AND($V{S1}<>"",$V{S1}<>"OK")'], fill=PINK))
St.conditional_formatting.add(f"W{S1}:W{S2}", FormulaRule(formula=[f'$W{S1}<>""'], fill=AMBER))
St.conditional_formatting.add(f"S{S1}:S{S2}", FormulaRule(formula=[f'AND(ISNUMBER($S{S1}),$S{S1}<0)'], fill=PINK))
for rng_ in (f"B{S1}:C{S2}",):
    dv = DataValidation(type="date", operator="between", formula1="36526", formula2="73051", allow_blank=True,
                        showErrorMessage=True, errorTitle="Date", error="Type a date, or leave blank.")
    St.add_data_validation(dv); dv.add(rng_)
dv = DataValidation(type="decimal", operator="between", formula1="0", formula2="60", allow_blank=True,
                    showErrorMessage=True, errorTitle="Days", error="A number of days, 0 to 60.")
St.add_data_validation(dv); dv.add(f"K{S1}:L{S2}")
staff_ex = [("Dave Example", None, None, "YYYYY", None, 2), ("Sam Example", None, None, "YYY", None, None),
            ("Lee Example", D(2026, 10, 1), None, "YYYYY", None, None), ("Jo Example", None, D(2026, 12, 31), "YYYYY", None, None)]
for i, (n, st_, lv_, pat, extra, carry) in enumerate(staff_ex):
    r = S1 + i
    St[f"A{r}"] = n
    if st_:
        St[f"B{r}"] = st_
    if lv_:
        St[f"C{r}"] = lv_
    for j, ch in enumerate(pat):
        St.cell(row=r, column=4 + j, value="Y")
    if carry:
        St[f"L{r}"] = carry
St.print_title_rows = "5:5"; St.page_setup.orientation = "landscape"
St.page_setup.fitToWidth = 1; St.page_setup.fitToHeight = 0; St.sheet_properties.pageSetUpPr.fitToPage = True

# Leave rows
for r in range(L1, L2 + 1):
    g = {h: f"{c}{r}" for h, c in LH.items()}
    St_key = key(f"A{r}")
    Lv[g["any"]] = f'=IFERROR(IF(SUMPRODUCT(LEN(TRIM(A{r}:F{r})))>0,1,0),1)'
    Lv[g["staff#"]] = f'=IF({St_key}="",0,IFERROR(MATCH({St_key},{sr("name key")},0),0))'
    Lv[g["type"]] = f'=IF(ISERROR(B{r}),"?",IF(TRIM(B{r}&"")="","",IFERROR(INDEX({TYPEK},MATCH({key(f"B{r}")},{TYPEK},0)),IFERROR(INDEX({TYPEK},MATCH(TRUE,INDEX(UPPER({TYPEL})={key(f"B{r}")},0),0)),"?"))))'
    sn = g["staff#"]
    Lv[g["pat"]] = f'=IFERROR(IF({sn}=0,"0000000",INDEX({sr("pat")},{sn})),"0000000")'
    Lv[g["s"]] = f'=IF(ISERROR(C{r}),0,IF(ISNUMBER(C{r}),INT(C{r}),0))'
    Lv[g["e"]] = f'=IF(ISERROR(D{r}),0,IF(TRIM(D{r}&"")="",{g["s"]},IF(ISNUMBER(D{r}),INT(D{r}),0)))'
    Lv[g["emp from"]] = f'=IFERROR(IF({sn}=0,0,N(INDEX({SN}!$B${S1}:$B${S2},{sn}))),0)'
    Lv[g["emp to"]] = f'=IFERROR(IF({sn}=0,0,N(INDEX({SN}!$C${S1}:$C${S2},{sn}))),0)'
    Lv[g["s in"]] = f'=MAX({g["s"]},{YS})'
    Lv[g["e in"]] = f'=MIN({g["e"]},{YE})'
    Lv[g["raw days"]] = "=" + wdays(g["s"], g["e"], g["pat"])
    Lv[g["half"]] = f'=IF({key(f"E{r}")}="",0,IF(OR({key(f"E{r}")}="YES",{key(f"E{r}")}="Y"),1,-1))'
    Lv[g["overlap"]] = (f'=IF(OR({sn}=0,{g["s"]}=0,{g["e"]}<{g["s"]}),0,SUMPRODUCT(({lr("staff#")}={sn})*({lr("s")}>0)*'
                        f'({lr("s")}<={g["e"]})*({lr("e")}>={g["s"]})))')
    Lv[g["check"]] = "=" + chain([
        (f"SUMPRODUCT(--ISERROR(A{r}:F{r}))>0", '"ERROR VALUE IN ROW: RETYPE IT"'),
        (f'{g["any"]}=0', '""'),
        (f'{St_key}=""', '"NO NAME"'),
        (f'{sn}=0', '"NAME NOT ON THE STAFF TAB (SPELLING?)"'),
        (f'INDEX({sr("ok")},{sn})<>1', '"FIX THIS PERSON\'S ROW ON THE STAFF TAB FIRST"'),
        (f'{g["type"]}=""', '"PICK A TYPE"'),
        (f'{g["type"]}="?"', '"TYPE NOT IN THE LIST"'),
        (f'TRIM(C{r}&"")=""', '"NO FIRST DAY"'),
        (date_bad(f"C{r}"), '"FIRST DAY: TYPE A DATE"'),
        (date_bad(f"D{r}"), '"LAST DAY: TYPE A DATE OR LEAVE BLANK"'),
        (f'{g["e"]}<{g["s"]}', '"LAST DAY IS BEFORE THE FIRST DAY"'),
        (f'{g["half"]}<0', '"HALF DAY: TYPE YES OR LEAVE BLANK"'),
        (f'AND({g["half"]}=1,{g["e"]}<>{g["s"]})', '"HALF DAY IS ONLY FOR A ONE-DAY ROW"'),
        (f'AND(ISNUMBER({g["emp from"]}),{g["emp from"]}>0,{g["s"]}<INT(N({g["emp from"]})))', '"STARTS BEFORE THEY JOINED"'),
        (f'AND(ISNUMBER({g["emp to"]}),{g["emp to"]}>0,{g["e"]}>INT(N({g["emp to"]})))', '"GOES PAST THEIR LEAVING DATE"'),
        (f'{g["overlap"]}>1', '"OVERLAPS ANOTHER ROW FOR THIS PERSON"'),
        (f'{g["raw days"]}=0', '"NO WORKING DAYS FOR THEM IN THESE DATES"'),
    ], '"OK"')
    Lv[f"J{r}"] = f'={g["check"]}'
    ok = g["ok"]
    Lv[ok] = f'=IF({g["check"]}="OK",1,0)'
    inyr = wdays(g["s in"], g["e in"], g["pat"])
    Lv[g["days"]] = f'=IF({ok}<>1,0,IF({g["half"]}=1,0.5*{inyr},{inyr}))'
    tk_e = f'MIN({g["e in"]},{TODAY})'
    Lv[g["taken"]] = f'=IF({ok}<>1,0,IF({g["half"]}=1,IF({g["s"]}<={TODAY},{g["days"]},0),{wdays(g["s in"], tk_e, g["pat"])}))'
    Lv[g["booked"]] = f'={g["days"]}-{g["taken"]}'
    Lv[f"G{r}"] = f'=IF({ok}<>1,"",{g["days"]})'
    Lv[f"H{r}"] = f'=IF({ok}<>1,"",IF({g["days"]}=0,"",IF({g["booked"]}=0,"Taken",IF({g["taken"]}=0,IF({g["type"]}="SICK","Future date?","Booked"),"Part taken"))))'
    Lv[f"I{r}"] = (f'=IF({ok}<>1,"",IF({g["days"]}=0,"NO: LEFT OUT",IF({g["days"]}<IF({g["half"]}=1,0.5,1)*{g["raw days"]},'
                   f'"PART: other year left out","Yes")))')
    Lv[g["problem key"]] = f'=IF(AND({g["check"]}<>"",{g["check"]}<>"OK"),ROW(),"")'
    Lv[g["typed over"]] = f'=IFERROR(IF(J{r}<>{g["check"]},1,IF({ok}<>1,0,IF(N(G{r})<>{g["days"]},1,0))),1)'
    for col in "ABCDEF":
        c = Lv[f"{col}{r}"]; c.font = BLUE; c.fill = INFILL; c.border = BOX
    for col in "GHIJ":
        c = Lv[f"{col}{r}"]; c.fill = OUTFILL; c.border = BOX; c.alignment = Alignment(wrap_text=True, vertical="top")
    for col in "CD":
        Lv[f"{col}{r}"].number_format = DATE
    Lv[f"G{r}"].number_format = DAYS
    for col in LH.values():
        Lv[f"{col}{r}"].font = GREY
Lv.column_dimensions.group(LH["any"], LH[lhelp[-1]], hidden=True)
Lv.freeze_panes = "B6"
Lv.conditional_formatting.add(f"J{L1}:J{L2}", FormulaRule(formula=[f'AND($J{L1}<>"",$J{L1}<>"OK")'], fill=PINK))
Lv.conditional_formatting.add(f"I{L1}:I{L2}", FormulaRule(formula=[f'AND($I{L1}<>"",$I{L1}<>"Yes")'], fill=AMBER))
dv = DataValidation(type="list", formula1=f"={SN}!$A${S1}:$A${S2}", allow_blank=True, showErrorMessage=False)
Lv.add_data_validation(dv); dv.add(f"A{L1}:A{L2}")
dv = DataValidation(type="list", formula1=TYPEL, allow_blank=True, showErrorMessage=True, errorTitle="Pick", error="Pick a type from the list.")
Lv.add_data_validation(dv); dv.add(f"B{L1}:B{L2}")
dv = DataValidation(type="list", formula1="Lists!$D$2:$D$2", allow_blank=True, showErrorMessage=True, errorTitle="Half day", error="Yes, or leave blank.")
Lv.add_data_validation(dv); dv.add(f"E{L1}:E{L2}")
dv = DataValidation(type="date", operator="between", formula1="36526", formula2="73051", allow_blank=True,
                    showErrorMessage=True, errorTitle="Date", error="Type a date, e.g. 14/04/2026.")
Lv.add_data_validation(dv); dv.add(f"C{L1}:D{L2}")
lv_ex = [("Dave Example", "Holiday", D(2026, 8, 10), D(2026, 8, 21), None, "Summer holiday"),
         ("Dave Example", "Holiday", D(2026, 12, 29), D(2026, 12, 31), None, ""),
         ("Dave Example", "Sick", D(2026, 11, 2), None, None, ""),
         ("Sam Example", "Holiday", D(2026, 7, 13), D(2026, 7, 17), None, "Works Mon–Wed"),
         ("Sam Example", "Holiday", D(2026, 12, 21), None, "Yes", "Morning only"),
         ("Lee Example", "Holiday", D(2026, 12, 22), D(2026, 12, 24), None, ""),
         ("Jo Example", "Holiday", D(2026, 6, 1), D(2026, 6, 5), None, ""),
         ("Jo Example", "Holiday", D(2026, 12, 22), D(2026, 12, 23), None, "Before leaving")]
for i, row in enumerate(lv_ex):
    for j, v in enumerate(row):
        if v not in (None, ""):
            Lv.cell(row=L1 + i, column=j + 1, value=v)
Lv.print_title_rows = "5:5"; Lv.page_setup.orientation = "landscape"
Lv.page_setup.fitToWidth = 1; Lv.page_setup.fitToHeight = 0; Lv.sheet_properties.pageSetUpPr.fitToPage = True

# ---------- Dashboard ----------
Db = wb.create_sheet("Dashboard", 1)
for col, w in zip("ABCDEFGHIJ", [22, 9, 11, 11, 9, 9, 9, 8, 8, 4]):
    Db.column_dimensions[col].width = w
Db.column_dimensions["L"].width = 60
Db["A1"] = '="Holiday & Leave"&IF(ISERROR(Settings!B4),"",IF(TRIM(Settings!B4&"")="",""," - "&TRIM(Settings!B4&"")))'
Db["A1"].font = H1
Db["A2"] = '="Leave year "&TEXT(Settings!B8,"dd/mm/yyyy")&" to "&TEXT(Settings!B9,"dd/mm/yyyy")&".  Today: "&TEXT(Settings!B6,"ddd dd/mm/yyyy")'
Db["A2"].font = GREY
Db["A4"] = "HOLIDAY LEFT (days)"; Db["A4"].font = BOLD
dh = ["Name", "Days a\nweek", "Holiday for\nthe year", "Bank hols", "Taken", "Booked", "Left", "Sick", "Unpaid"]
for j, h in enumerate(dh, 1):
    c = Db.cell(row=5, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
    c.alignment = Alignment(wrap_text=True, vertical="center")
Db.row_dimensions[5].height = 30
NS = S2 - S1 + 1
src = ["A", "N", "O", "P", "Q", "R", "S", "T", "U"]
for k in range(1, NS + 1):
    r = 5 + k
    for j, col in enumerate(src, 1):
        c = Db.cell(row=r, column=j)
        c.value = f'=IFERROR(IF(INDEX({SN}!${SH["ok"]}${S1}:${SH["ok"]}${S2},{k})<>1,"",INDEX({SN}!${col}${S1}:${col}${S2},{k})),"")'
        c.border = BOX; c.font = SMALLF
        if j > 2:
            c.number_format = DAYS
Db.conditional_formatting.add(f"G6:G{5 + NS}", FormulaRule(formula=['AND(ISNUMBER($G6),$G6<0)'], fill=PINK))
LASTT = 5 + NS
# right-hand: today, checks, problems
Db["L4"] = "OFF TODAY"; Db["L4"].font = BOLD
Db["L15"] = f'=IF(COUNT({sr("listkey")})>10,"...and "&(COUNT({sr("listkey")})-10)&" more: see the calendar","")'
Db["L15"].font = SMALLF
for k in range(1, 11):
    rr = f"SMALL({sr('listkey')},{k})"
    Db[f"L{4 + k}"] = (f'=IF(COUNT({sr("listkey")})<{k},IF({k}=1,"Nobody",""),INDEX({SN}!$A:$A,{rr})&" - "&INDEX({SN}!${SH["off today"]}:${SH["off today"]},{rr}))')
    Db[f"L{4 + k}"].font = SMALLF
nof_s = f'IFERROR(SUMPRODUCT((LEN(TRIM({SN}!$A${S1}:$A${S2}))>0)*({SN}!$V${S1}:$V${S2}="")),0)'
nof_l = f'IFERROR(SUMPRODUCT((LEN(TRIM({LN}!$A${L1}:$A${L2}&{LN}!$C${L1}:$C${L2}))>0)*({LN}!$J${L1}:$J${L2}="")),0)'
Db["N16"] = ('=IF(Settings!B14<>"All OK","Settings: "&Settings!B14&" ","")'
             '&IF(ISNUMBER(Settings!B5),"Today is fixed at "&TEXT(Settings!B5,"dd/mm/yyyy")&" by the test date in Settings: clear it for real use. ","")'
             f'&IF(OR(ROWS({SN}!$A$1:$A${S2})>{S2},ROWS({LN}!$A$1:$A${L2})>{L2}),"Rows were inserted on Staff or Leave: an inserted row has no formulas. Delete it again and use the empty rows. ","")'
             f'&IF(SUM({sr("typed over")})+SUM({lr("typed over")})>0,"A green (worked-out) cell has been typed over on Staff or Leave: copy the formula back from the row above. ","")'
             f'&IF(COUNT({sr("problem key")})>0,COUNT({sr("problem key")})&" Staff row(s) need fixing (left out). ","")'
             f'&IF(COUNT({lr("problem key")})>0,COUNT({lr("problem key")})&" Leave row(s) need fixing (left out). ","")'
             f'&IF({nof_s}+{nof_l}>0,"A row has lost its formulas: copy a working row\'s formulas over it. ","")'
             f'&IF(SUMPRODUCT(--(\'Bank holidays\'!$D${B1}:$D${B2}<>""))>0,"Bank holidays: see the notes in column D of that tab. ","")'
             f'&IF(MAX({HOLR})<{YE},"Bank holidays: the list stops at "&TEXT(MAX({HOLR}),"dd/mm/yyyy")&": add the dates up to "&TEXT({YE},"dd/mm/yyyy")&" (gov.uk/bank-holidays). ","")'
             f'&IF({TODAY}>{YE},"Today is after the end of this leave year: start a new copy for the next one. ","")'
             f'&IF(SUM({lr("any")})>{L2 - L1 + 1 - 30},"Leave is nearly full: start a new copy for the next leave year. ","")'
             f'&IF(COUNTA({LN}!$A${L2 + 1}:$F$3000)+COUNTA({SN}!$A${S2 + 1}:$M$500)>0,"Something is typed below the last row on Staff or Leave: it is left out. ","")')
Db["N16"].font = GREY; Db.column_dimensions["N"].hidden = True
Db["L16"] = "CHECKS"; Db["L16"].font = BOLD
Db["L17"] = '=IF(N16="","All OK",TRIM(N16))'; Db["L17"].font = BOLD; Db["L17"].border = BOX
Db["L17"].alignment = Alignment(wrap_text=True, vertical="top"); Db.merge_cells("L17:L18")
Db.conditional_formatting.add("L17", FormulaRule(formula=['$L$17<>"All OK"'], fill=PINK))
Db["L19"] = "ROWS TO FIX"; Db["L19"].font = BOLD
NPL = 12
for k in range(1, NPL + 1):
    sk = f"SMALL({sr('problem key')},{k})"
    lk = f"SMALL({lr('problem key')},{k}-COUNT({sr('problem key')}))"
    Db[f"L{19 + k}"] = (f'=IF(COUNT({sr("problem key")})>={k},"Staff row "&{sk}&": "&INDEX({SN}!${SH["check"]}:${SH["check"]},{sk}),'
                        f'IF(COUNT({sr("problem key")})+COUNT({lr("problem key")})>={k},"Leave row "&{lk}&": "&INDEX({LN}!${LH["check"]}:${LH["check"]},{lk}),""))')
    Db[f"L{19 + k}"].font = Font(name=F, size=9, color="C00000")
Db[f"L{20 + NPL}"] = (f'=IF(COUNT({sr("problem key")})+COUNT({lr("problem key")})>{NPL},"...and "&(COUNT({sr("problem key")})+COUNT({lr("problem key")})-{NPL})'
                      '&" more: see the Check columns","")')
# 12-week calendar
CH = LASTT + 2
Db[f"A{CH}"] = '="NEXT 12 WEEKS: people off each day (pink = more than "&Settings!$E$12&"; grey = bank holiday)"'
Db[f"A{CH}"].font = BOLD
for j, h in enumerate(["Week of"] + WD, 1):
    c = Db.cell(row=CH + 1, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
Db[f"I{CH + 1}"] = "Clash\ndays"; Db[f"I{CH + 1}"].font = H2; Db[f"I{CH + 1}"].fill = HFILL
Db[f"I{CH + 1}"].alignment = Alignment(wrap_text=True)
Db.row_dimensions[CH + 1].height = 28
MON = f"({TODAY}-WEEKDAY({TODAY},2)+1)"
for w in range(12):
    r = CH + 2 + w
    Db[f"A{r}"] = f"={MON}+{7 * w}"; Db[f"A{r}"].number_format = "ddd dd/mm/yy"; Db[f"A{r}"].border = BOX
    for d in range(7):
        col = CL_(2 + d)
        day = f"($A{r}+{d})"
        Db[f"{col}{r}"] = (f'=SUMPRODUCT(({lr("ok")}=1)*({lr("s")}<={day})*({lr("e")}>={day})*(MID({lr("pat")},{d + 1},1)="1"))'
                           f'*(COUNTIF({HOLR},{day})=0)')
        Db[f"{col}{r}"].border = BOX; Db[f"{col}{r}"].number_format = "0;-0;"; Db[f"{col}{r}"].alignment = Alignment(horizontal="center")
    Db[f"I{r}"] = f'=SUMPRODUCT(--(B{r}:H{r}>Settings!$E$12))'
    Db[f"I{r}"].border = BOX; Db[f"I{r}"].number_format = "0;-0;"
CE = CH + 13
Db.conditional_formatting.add(f"B{CH + 2}:H{CE}", FormulaRule(formula=[f'COUNTIF({HOLR},$A{CH + 2}+COLUMN()-2)>0'], fill=GREYFILL, stopIfTrue=True))
Db.conditional_formatting.add(f"B{CH + 2}:H{CE}", FormulaRule(formula=[f'B{CH + 2}>Settings!$E$12'], fill=PINK))
Db.conditional_formatting.add(f"I{CH + 2}:I{CE}", FormulaRule(formula=[f'I{CH + 2}>0'], fill=PINK))
Db[f"A{CE + 1}"] = "Counts people off on a day they normally work (holiday, sick or other leave). Half days count as off."
Db[f"A{CE + 1}"].font = GREY
Db.print_area = f"A1:L{CE + 1}"
Db.page_setup.orientation = "landscape"; Db.page_setup.fitToWidth = 1; Db.page_setup.fitToHeight = 1
Db.sheet_properties.pageSetUpPr.fitToPage = True
Db.freeze_panes = "A4"

for ws_ in wb.worksheets:
    ws_.page_setup.paperSize = 9
wb.move_sheet("Lists", offset=10)
wb.active = 0
wb.save(OUT)


def dyn(sheet, anycol, r1, r2, ncols):
    q = f"'{sheet}'"
    return (f"OFFSET({q}!$A$1,0,0,MAX({r1},SUMPRODUCT(MAX(({q}!${anycol}${r1}:${anycol}${r2}=1)*ROW({q}!${anycol}${r1}:${anycol}${r2})))),{ncols})")


names_ = {"Leave": dyn("Leave", LH["any"], L1, L2, 10), "Staff": dyn("Staff", SH["any"], S1, S2, 23)}
tmp = OUT + ".tmp"
with zipfile.ZipFile(OUT) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
    for item in zin.infolist():
        data = zin.read(item.filename)
        if item.filename == "xl/workbook.xml":
            x = data.decode("utf-8")
            dn = "".join(f'<definedName name="_xlnm.Print_Area" localSheetId="{wb.sheetnames.index(sh)}">'
                         + f.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("'", "&apos;")
                         + "</definedName>" for sh, f in names_.items())
            import re
            x = re.sub(r'<definedName name="_xlnm.Print_Area" localSheetId="(%s)">[^<]*</definedName>'
                       % "|".join(str(wb.sheetnames.index(sh)) for sh in names_), "", x)
            x = x.replace("<definedNames>", "<definedNames>" + dn, 1) if "<definedNames>" in x else \
                x.replace("</sheets>", "</sheets><definedNames>" + dn + "</definedNames>", 1)
            data = x.encode("utf-8")
        zout.writestr(item, data)
shutil.move(tmp, OUT)
print("saved", OUT)
