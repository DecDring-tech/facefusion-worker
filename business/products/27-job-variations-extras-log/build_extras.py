"""Build product 27: Job Variations & Extras Log (UK roofers / trades).
Run: python3 build_extras.py -> Job-Variations-and-Extras-Log-UK.xlsx, then recalc with the xlsx skill's recalc.py."""
import datetime as dt
import os
import shutil
import zipfile
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Job-Variations-and-Extras-Log-UK.xlsx")
F = "Arial"
BLUE = Font(name=F, color="0000FF"); BOLD = Font(name=F, bold=True); NORM = Font(name=F)
H1 = Font(name=F, bold=True, size=16, color="1F3864"); H2 = Font(name=F, bold=True, color="FFFFFF")
GREY = Font(name=F, italic=True, color="595959", size=9); REDF = Font(name=F, bold=True, color="C00000")
SMALLF = Font(name=F, size=9)
HFILL = PatternFill("solid", fgColor="1F3864"); INFILL = PatternFill("solid", fgColor="FFF2CC")
OUTFILL = PatternFill("solid", fgColor="E2EFDA")
PINK = PatternFill("solid", fgColor="FFC7CE"); AMBER = PatternFill("solid", fgColor="FFE699")
thin = Side(style="thin", color="BFBFBF"); BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
GBP = '£#,##0.00;-£#,##0.00;-'; DATE = 'dd/mm/yyyy'
D = dt.date
J1, J2 = 6, 105       # jobs (100)
E1, E2 = 6, 505       # extras (500)
TODAY = "Settings!$B$6"
REASONS = ["Hidden damage found", "Customer asked for it", "Customer asked to leave out (saving)", "Access / scaffold change",
           "Material change / upgrade", "Extra time (delay not our fault)", "Other"]
NREAS = 15
ANSWERS = ["Priced, waiting for answer", "Agreed", "Declined", "Withdrawn (we took it back)"]
HOWS = ["Signed (paper or e-sign)", "Email", "Text / WhatsApp message", "Verbal (in person or phone)",
        "Verbal, then confirmed by text / email"]
WORKS = ["Not started", "In progress", "Done"]


def key(x):
    return f'IF(ISERROR({x}),"",UPPER(TRIM(SUBSTITUTE({x}&""," "," "))))'


def chain(tests, final):
    out = final
    for t, m in reversed(tests):
        out = f"IF({t},{m},{out})"
    return out


def pick(cell, rng):
    """Position of a typed value in a fixed list (0 if blank, not found or an error)."""
    return (f'IF(ISERROR({cell}),0,IF(TRIM({cell}&"")="",0,'
            f'IFERROR(MATCH(TRUE,INDEX(UPPER({rng})={key(cell)},0),0),0)))')


def baddate(c, blank_ok=True):
    return (f'OR(AND(TRIM({c}&"")<>"",NOT(ISNUMBER({c}))),AND(ISNUMBER({c}),OR(N({c})<36526,INT(N({c}))>{TODAY})))'
            if blank_ok else f'OR(NOT(ISNUMBER({c})),N({c})<36526,INT(N({c}))>{TODAY})')


wb = Workbook()
# ---------- Start Here ----------
s = wb.active; s.title = "Start Here"; s.column_dimensions["A"].width = 120
lines = [
    ("Job Variations & Extras Log (UK roofers and trades)", H1),
    ("Keep track of every extra and change on a job: what it was, the price, whether the customer agreed, how, and whether", NORM),
    ("it's been done and invoiced, so no agreed extra gets forgotten on the final bill and nothing gets done without a yes.", NORM),
    ("", NORM),
    ("HOW TO USE", BOLD),
    ("1. 'Settings': business name, whether you're VAT registered, the VAT rate, and after how many days to chase an answer.", NORM),
    ("2. 'Jobs': one row per job: a short job name (e.g. 'Elm Rd re-roof'), customer, site and the original agreed price before VAT.", NORM),
    ("3. 'Extras': one row per extra or change. Pick the job, say what it is and why, the price before VAT (a minus number for a", NORM),
    ("   saving, e.g. leaving something out), then the answer: Priced (waiting), Agreed, Declined or Withdrawn.", NORM),
    ("   When it's agreed, fill in when, who agreed and how, and where the proof is (photo, text, email, signed sheet).", NORM),
    ("   Then update 'Work' (not started / in progress / done) and the invoice number and date when you bill it.", NORM),
    ("4. 'Dashboard': a to-do list (chase answers, extras done but not invoiced, work started before a yes, word-only", NORM),
    ("   agreements to confirm in writing), totals, and a job lookup with the revised price and that job's extras.", NORM),
    ("5. 'To do': the same to-do list, printable.  'Customer sheet': one job's extras and revised price to print for that", NORM),
    ("   customer (it shows nothing about your other jobs). Pick the job in the Dashboard's job lookup.", NORM),
    ("Use the empty rows: don't insert rows above the first row (the Dashboard warns if you do). To remove a row, select its", NORM),
    ("yellow cells and press Delete. Don't type over the green cells. If you rename a job, change it on Extras too.", NORM),
    ("", NORM),
    ("COLOUR KEY", BOLD),
    ("Blue text on yellow = type here.   Green = worked out.   'Check' says OK or what's wrong; rows that are not OK are left out", NORM),
    ("of the totals until they're fixed. The example jobs, people and prices are made up: replace them with your own.", NORM),
    ("", NORM),
    ("GOOD TO KNOW", BOLD),
    ("• Get the price agreed before you do the extra work, and get it in writing (a text or email is far better than nothing).", NORM),
    ("  If it was agreed by word only, send a short text or email confirming what, the price and the date, and note it here.", NORM),
    ("• For jobs for householders, the price and what's included should be clear before the work is done; check gov.uk or", NORM),
    ("  Citizens Advice guidance on consumer contracts if you're unsure. This file is a record-keeper, not legal advice.", NORM),
    ("• VAT: the job lookup adds VAT at the Settings rate to the whole revised price. If part of a job is at a different rate,", NORM),
    ("  ask your accountant and work that part out separately. If you work as a subcontractor under CIS, the VAT domestic", NORM),
    ("  reverse charge may mean you don't charge VAT at all: ask your accountant.", NORM),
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
for col, h, w in (("A", "Reason", 38), ("B", "Answer", 30), ("C", "How agreed", 30), ("D", "Work", 14), ("F", "", 90)):
    Ls[f"{col}1"] = h; Ls[f"{col}1"].font = BOLD; Ls.column_dimensions[col].width = w
for i, v in enumerate(REASONS, 2):
    Ls[f"A{i}"] = v
for i in range(len(REASONS) + 2, NREAS + 2):
    Ls[f"A{i}"].fill = INFILL
for col, vals in (("B", ANSWERS), ("C", HOWS), ("D", WORKS)):
    for i, v in enumerate(vals, 2):
        Ls[f"{col}{i}"] = v
Ls["E1"] = "h: key"; Ls["E1"].font = GREY
for i in range(2, NREAS + 2):
    Ls[f"E{i}"] = "=" + key(f"A{i}"); Ls[f"E{i}"].font = GREY
Ls.column_dimensions["E"].hidden = True
Ls["F1"] = "To add your own reason, type it in an empty yellow row under the list (up to 15). Don't change the other lists."
Ls["F1"].font = GREY
Ls.page_setup.orientation = "landscape"; Ls.page_setup.fitToWidth = 1; Ls.page_setup.fitToHeight = 1
Ls.sheet_properties.pageSetUpPr.fitToPage = True
RL = f"Lists!$A$2:$A${NREAS + 1}"; RK = f"Lists!$E$2:$E${NREAS + 1}"
AL = f"Lists!$B$2:$B${len(ANSWERS) + 1}"; HL = f"Lists!$C$2:$C${len(HOWS) + 1}"; WL = f"Lists!$D$2:$D${len(WORKS) + 1}"

# ---------- Settings ----------
S = wb.create_sheet("Settings")
S.column_dimensions["A"].width = 40; S.column_dimensions["B"].width = 26; S.column_dimensions["C"].width = 70
S["A1"] = "Settings"; S["A1"].font = H1
for r, lab, val, fmt, note in ((4, "Business name (optional)", "Example Roofing", "@", ""),
                               (5, "Test date (normally leave blank)", None, DATE,
                                "Only for trying the file: a date here freezes 'today'. Clear it for real use."),
                               (7, "VAT registered? (Yes / No)", "Yes", "@", "Used for the VAT line in the job lookup."),
                               (8, "VAT rate", 0.2, "0.0%", "20% standard rate. Check with your accountant if a job is different."),
                               (9, "Chase an answer after (days)", 7, "0", "Priced extras with no answer after this many days go on the to-do list.")):
    S[f"A{r}"] = lab; S[f"A{r}"].font = BOLD
    c = S[f"B{r}"]; c.value = val; c.font = BLUE; c.fill = INFILL; c.border = BOX; c.number_format = fmt
    S[f"C{r}"] = note; S[f"C{r}"].font = GREY
S["A6"] = "Today used"; S["A6"].font = BOLD
S["B6"] = '=IF(ISNUMBER(B5),INT(B5),TODAY())'; S["B6"].number_format = DATE; S["B6"].fill = OUTFILL; S["B6"].border = BOX
S["E7"] = '=IF(ISERROR(B7),"",UPPER(TRIM(B7&"")))'; S["E7"].font = GREY
S["E9"] = '=IFERROR(IF(AND(ISNUMBER(B9),B9>=1,B9<=365,INT(B9)=B9),B9,7),7)'; S["E9"].font = GREY; S.column_dimensions["E"].hidden = True
S["D11"] = ('=IF(ISERROR(B5),"Test date: error value, clear it. ",IF(AND(TRIM(B5&"")<>"",OR(NOT(ISNUMBER(B5)),N(B5)<36526)),"Test date: type a date or leave blank. ",""))'
            '&IF(AND(E7<>"YES",E7<>"NO"),"VAT registered: type Yes or No. ","")'
            '&IF(E7="YES",IF(ISERROR(B8),"VAT rate: error value. ",IF(OR(NOT(ISNUMBER(B8)),N(B8)<=0,N(B8)>0.5),"VAT rate: type a rate like 20%. ","")),"")'
            '&IF(E9<>B9,"Chase days: type a whole number from 1 to 365 (7 is used until you do). ","")')
S["D11"].font = GREY; S.column_dimensions["D"].hidden = True
S["A11"] = "CHECKS"; S["A11"].font = BOLD
S["B11"] = '=IF(D11="","All OK",TRIM(D11))'; S["B11"].font = BOLD; S["B11"].border = BOX
S.merge_cells("B11:C11"); S["B11"].alignment = Alignment(wrap_text=True, vertical="top"); S.row_dimensions[11].height = 30
S.conditional_formatting.add("B11", FormulaRule(formula=['$B$11<>"All OK"'], fill=PINK))
for rng_, kw in (("B5", dict(type="date", operator="between", formula1="36526", formula2="73051", error="Type a date, or leave blank.")),
                 ("B7", dict(type="list", formula1='"Yes,No"', error="Pick Yes or No.")),
                 ("B8", dict(type="decimal", operator="between", formula1="0", formula2="0.5", error="Type a rate like 20%.")),
                 ("B9", dict(type="whole", operator="between", formula1="1", formula2="365", error="Type a number of days, 1 to 365."))):
    dv = DataValidation(allow_blank=True, showErrorMessage=True, errorTitle="Check", **kw)
    S.add_data_validation(dv); dv.add(rng_)
S.print_area = "A1:C11"
S.page_setup.orientation = "landscape"; S.page_setup.fitToWidth = 1; S.page_setup.fitToHeight = 1
S.sheet_properties.pageSetUpPr.fitToPage = True
VATON = '(Settings!$E$7="YES")'; CHASE = "Settings!$E$9"

# ---------- Jobs ----------
Jb = wb.create_sheet("Jobs")
Jb["A1"] = "Jobs"; Jb["A1"].font = H1
Jb["A2"] = (f"One row per job (up to {J2 - J1 + 1}). Job names must be different; the Extras tab uses them. "
            "Original price = the price agreed before any extras, before VAT (or your total if you're not VAT registered).")
Jb["A2"].font = GREY
jh = ["Job name", "Customer", "Site / address", "Original price £\n(before VAT)", "Price agreed on", "Notes",
      "Agreed extras £", "Revised price £\n(before VAT)", "Waiting for\nanswer £", "Done, not\ninvoiced £", "To do", "Check"]
for j, (h, w) in enumerate(zip(jh, [26, 22, 28, 15, 13, 20, 13, 15, 13, 13, 40, 28]), 1):
    c = Jb.cell(row=5, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
    c.alignment = Alignment(wrap_text=True, vertical="center"); Jb.column_dimensions[c.column_letter].width = w
Jb.row_dimensions[5].height = 32
for j, h in enumerate(["h: any", "h: key", "h: agreed", "h: waiting", "h: done not inv", "h: bad rows", "h: n waiting",
                       "h: n chase", "h: n started", "h: n verbal", "h: typed over", "h: savings", "h: n waiting+started"], 13):
    Jb.cell(row=5, column=j, value=h).font = GREY


def er(col):
    return f"Extras!${col}${E1}:${col}${E2}"


def jr(col):
    return f"Jobs!${col}${J1}:${col}${J2}"


for r in range(J1, J2 + 1):
    k = "(ROW()-ROW($A$5))"
    Jb[f"M{r}"] = f'=IFERROR(IF(SUMPRODUCT(LEN(TRIM(A{r}:F{r})))>0,1,0),1)'
    Jb[f"N{r}"] = "=" + key(f"A{r}")
    Jb[f"L{r}"] = "=" + chain([
        (f"SUMPRODUCT(--ISERROR(A{r}:F{r}))>0", '"ERROR VALUE IN ROW: RETYPE IT"'),
        (f"M{r}=0", '""'),
        (f'N{r}=""', '"TYPE A JOB NAME"'),
        (f"SUMPRODUCT(--($N${J1}:$N${J2}=N{r}))>1", '"SAME JOB NAME TWICE"'),
        (f'TRIM(D{r}&"")=""', '"TYPE THE ORIGINAL PRICE (0 IF NONE)"'),
        (f"NOT(ISNUMBER(D{r}))", '"PRICE IS TEXT: TYPE A NUMBER"'),
        (f"D{r}<0", '"PRICE BELOW 0"'),
        (baddate(f"E{r}"), '"DATE: TYPE A REAL DATE, NOT IN THE FUTURE"'),
    ], '"OK"')
    ok = f'(L{r}="OK")'
    m = f'({er("T")}={k})*({er("X")}=1)'
    Jb[f"O{r}"] = f'=IF({ok},SUMPRODUCT({m}*({er("U")}=2)*{er("Y")}),0)'
    Jb[f"P{r}"] = f'=IF({ok},SUMPRODUCT({m}*({er("U")}=1)*{er("Y")}),0)'
    Jb[f"Q{r}"] = f'=IF({ok},SUMPRODUCT({m}*({er("AG")}=1)*{er("Y")}),0)'
    Jb[f"R{r}"] = f'=IF({ok},SUMPRODUCT(({er("T")}={k})*({er("X")}=0)*({er("S")}=1)),0)'
    Jb[f"S{r}"] = f'=IF({ok},SUMPRODUCT({m}*({er("U")}=1)),0)'
    Jb[f"T{r}"] = f'=IF({ok},SUMPRODUCT({m}*({er("AH")}=1)),0)'
    Jb[f"U{r}"] = f'=IF({ok},SUMPRODUCT({m}*({er("AK")}=1)),0)'
    Jb[f"V{r}"] = f'=IF({ok},SUMPRODUCT({m}*({er("AJ")}=1)),0)'
    Jb[f"X{r}"] = f'=IF({ok},SUMPRODUCT({m}*({er("U")}=2)*({er("AF")}=1)*({er("AI")}=0)*{er("Y")}),0)'
    Jb[f"Y{r}"] = f'=IF({ok},SUMPRODUCT({m}*({er("U")}=1)*({er("AK")}=1)),0)'
    Jb[f"G{r}"] = f'=IF({ok},O{r},"")'
    Jb[f"H{r}"] = f'=IF({ok},ROUND(D{r}+O{r},2),"")'
    Jb[f"I{r}"] = f'=IF({ok},P{r},"")'
    Jb[f"J{r}"] = f'=IF({ok},Q{r},"")'
    Jb[f"W{r}"] = f'=IF({ok},IF(AND(N(G{r})=O{r},N(H{r})=ROUND(D{r}+O{r},2),N(I{r})=P{r},N(J{r})=Q{r}),0,1),0)'
    Jb[f"K{r}"] = (f'=IF(L{r}="","",IF(NOT({ok}),"FIX THIS ROW",IF(AND(R{r}+T{r}+U{r}+V{r}+S{r}=0,Q{r}=0,X{r}=0),"Nothing outstanding",TRIM('
                   f'IF(R{r}>0,"Extras rows to fix: "&R{r}&". ","")'
                   f'&IF(Q{r}<>0,"Done, not invoiced: "&TEXT(Q{r},"£#,##0.00;-£#,##0.00")&". ","")'
                   f'&IF(U{r}>0,"Work started before a yes: "&U{r}&". ","")'
                   f'&IF(T{r}>0,"To chase: "&T{r}&". ","")'
                   f'&IF(S{r}-T{r}-Y{r}>0,"Waiting: "&(S{r}-T{r}-Y{r})&". ","")'
                   f'&IF(V{r}>0,"Confirm in writing: "&V{r}&". ","")'
                   f'&IF(X{r}<0,"Saving to take off the invoice: "&TEXT(-X{r},"£#,##0.00")&". ","")))))')
    for col in "ABCDEF":
        c = Jb[f"{col}{r}"]; c.font = BLUE; c.fill = INFILL; c.border = BOX
    for col in "GHIJKL":
        c = Jb[f"{col}{r}"]; c.fill = OUTFILL; c.border = BOX; c.alignment = Alignment(wrap_text=True, vertical="top")
    for col in "DGHIJ":
        Jb[f"{col}{r}"].number_format = GBP
    Jb[f"E{r}"].number_format = DATE
    for col in "MNOPQRSTUVWXY":
        Jb[f"{col}{r}"].font = GREY
Jb.column_dimensions.group("M", "Y", hidden=True)
Jb.freeze_panes = "B6"
Jb.conditional_formatting.add(f"L{J1}:L{J2}", FormulaRule(formula=[f'AND($L{J1}<>"",$L{J1}<>"OK")'], fill=PINK))
Jb.conditional_formatting.add(f"K{J1}:K{J2}", FormulaRule(formula=[f'$K{J1}="FIX THIS ROW"'], fill=PINK))
Jb.conditional_formatting.add(f"K{J1}:K{J2}", FormulaRule(formula=[f'AND($K{J1}<>"",$K{J1}<>"Nothing outstanding")'], fill=AMBER))
dv = DataValidation(type="decimal", operator="between", formula1="0", formula2="10000000", allow_blank=True,
                    showErrorMessage=True, errorTitle="Price", error="Type the price as a number, 0 or more.")
Jb.add_data_validation(dv); dv.add(f"D{J1}:D{J2}")
dv = DataValidation(type="date", operator="between", formula1="36526", formula2="73051", allow_blank=True,
                    showErrorMessage=True, errorTitle="Date", error="Type a date, e.g. 10/11/2026.")
Jb.add_data_validation(dv); dv.add(f"E{J1}:E{J2}")
jex = [("Elm Rd re-roof", "Mrs A Example", "12 Elm Road", 8400, D(2026, 11, 10)),
       ("Church St chimney", "Mr D Example", "3 Church Street", 1250, D(2026, 11, 28)),
       ("Park Ave flat roof", "Mr C Example", "40 Park Avenue", 3600, D(2026, 12, 5))]
for i, row in enumerate(jex):
    for j, v in enumerate(row):
        Jb.cell(row=J1 + i, column=j + 1, value=v)
Jb.print_title_rows = "5:5"; Jb.page_setup.orientation = "landscape"
Jb.page_setup.fitToWidth = 1; Jb.page_setup.fitToHeight = 0; Jb.sheet_properties.pageSetUpPr.fitToPage = True

# ---------- Extras ----------
Ex = wb.create_sheet("Extras")
Ex["A1"] = "Extras and changes"; Ex["A1"].font = H1
Ex["A2"] = (f"One row per extra or change (up to {E2 - E1 + 1}). Prices before VAT; a saving is a minus number. "
            "When it's agreed: the answer date, who agreed, how, and where the proof is.")
Ex["A2"].font = GREY
eh = ["Job (as on Jobs tab)", "Date raised", "Ref", "What's the extra or change", "Reason (pick)", "Price £\n(before VAT)",
      "Answer (pick)", "Answer date", "Agreed by (name)", "How agreed (pick)", "Proof kept (where)", "Work (pick)",
      "Invoice no.", "Invoiced on", "Notes", "Days\nwaiting", "Next step", "Check"]
for j, (h, w) in enumerate(zip(eh, [22, 12, 7, 38, 22, 12, 24, 12, 18, 22, 22, 12, 11, 12, 18, 8, 40, 30]), 1):
    c = Ex.cell(row=5, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
    c.alignment = Alignment(wrap_text=True, vertical="center"); Ex.column_dimensions[c.column_letter].width = w
Ex.row_dimensions[5].height = 32
for j, h in enumerate(["h: any", "h: job#", "h: answer#", "h: how#", "h: work#", "h: ok", "h: price", "h: job key",
                       "h: todo key", "h: problem key", "h: raw job key", "h: lookup key", "h: reason#", "h: saving",
                       "h: saving", "h: done not inv", "h: chase", "h: invoiced", "h: verbal", "h: started early", "h: check", "h: next step"], 19):
    Ex.cell(row=5, column=j, value=h).font = GREY
JK = jr("N")
for r in range(E1, E2 + 1):
    Ex[f"S{r}"] = f'=IFERROR(IF(SUMPRODUCT(LEN(TRIM(A{r}:O{r})))>0,1,0),1)'
    Ex[f"T{r}"] = f'=IF(ISERROR(A{r}),0,IF(TRIM(A{r}&"")="",0,IFERROR(MATCH(TRUE,INDEX({JK}={key(f"A{r}")},0),0),0)))'
    Ex[f"U{r}"] = "=" + pick(f"G{r}", AL)
    Ex[f"V{r}"] = "=" + pick(f"J{r}", HL)
    Ex[f"W{r}"] = "=" + pick(f"L{r}", WL)
    Ex[f"AE{r}"] = f'=IF(ISERROR(E{r}),0,IF(TRIM(E{r}&"")="",0,IFERROR(MATCH(TRUE,INDEX({RK}={key(f"E{r}")},0),0),0)))'
    Ex[f"AI{r}"] = f'=IFERROR(IF(OR(TRIM(M{r}&"")<>"",TRIM(N{r}&"")<>""),1,0),0)'
    Ex[f"AL{r}"] = "=" + chain([
        (f"SUMPRODUCT(--ISERROR(A{r}:O{r}))>0", '"ERROR VALUE IN ROW: RETYPE IT"'),
        (f"S{r}=0", '""'),
        (f'TRIM(A{r}&"")=""', '"WHICH JOB?"'),
        (f"T{r}=0", '"JOB NOT ON THE JOBS TAB (SAME SPELLING)"'),
        (f'INDEX({jr("L")},T{r})<>"OK"', '"JOBS TAB ROW NEEDS FIXING"'),
        (f'TRIM(B{r}&"")=""', '"NO DATE RAISED"'),
        (baddate(f"B{r}", False), '"DATE RAISED: TYPE A REAL DATE, NOT IN THE FUTURE"'),
        (f'TRIM(D{r}&"")=""', '"SAY WHAT THE EXTRA IS"'),
        (f'TRIM(E{r}&"")=""', '"PICK A REASON"'),
        (f"AE{r}=0", '"REASON NOT IN LIST"'),
        (f'TRIM(F{r}&"")=""', '"NO PRICE (TYPE 0 IF FREE)"'),
        (f"NOT(ISNUMBER(F{r}))", '"PRICE IS TEXT: TYPE A NUMBER"'),
        (f'TRIM(G{r}&"")=""', '"PICK AN ANSWER (PRICED, WAITING IF NO ANSWER YET)"'),
        (f"U{r}=0", '"ANSWER NOT IN LIST"'),
        (f'AND(U{r}=1,TRIM(H{r}&"")<>"")', '"ANSWER DATE FILLED BUT STILL WAITING: PICK THE ANSWER"'),
        (f'AND(OR(U{r}=2,U{r}=3),TRIM(H{r}&"")="")', '"WHEN DID THEY ANSWER?"'),
        (baddate(f"H{r}"), '"ANSWER DATE: TYPE A REAL DATE, NOT IN THE FUTURE"'),
        (f"AND(ISNUMBER(H{r}),INT(N(H{r}))<INT(B{r}))", '"ANSWER DATE IS BEFORE THE DATE RAISED"'),
        (f'AND(U{r}=2,TRIM(I{r}&"")="")', '"WHO AGREED?"'),
        (f'AND(U{r}=2,TRIM(J{r}&"")="")', '"HOW WAS IT AGREED?"'),
        (f'AND(TRIM(J{r}&"")<>"",V{r}=0)', '"HOW AGREED: PICK FROM THE LIST"'),
        (f'AND(TRIM(L{r}&"")<>"",W{r}=0)', '"WORK: PICK FROM THE LIST"'),
        (baddate(f"N{r}"), '"INVOICED ON: TYPE A REAL DATE, NOT IN THE FUTURE"'),
        (f"AND(ISNUMBER(N{r}),INT(N(N{r}))<INT(B{r}))", '"INVOICED BEFORE IT WAS RAISED?"'),
        (f"AND(AI{r}=1,U{r}<>2)", '"INVOICED BUT NOT AGREED?"'),
    ], '"OK"')
    Ex[f"R{r}"] = f"=AL{r}"
    Ex[f"X{r}"] = f'=IF(AL{r}="OK",1,0)'
    Ex[f"Y{r}"] = f'=IF(X{r}=1,ROUND(F{r},2),0)'
    Ex[f"AF{r}"] = f'=IF(AND(X{r}=1,Y{r}<0),1,0)'
    started = f"OR(W{r}=2,W{r}=3)"
    Ex[f"P{r}"] = f'=IF(AND(X{r}=1,U{r}=1),{TODAY}-INT(B{r}),"")'
    # flags (numbers) then the words
    Ex[f"AG{r}"] = f'=IF(X{r}<>1,0,IF(AND(U{r}=2,W{r}=3,AI{r}=0,Y{r}>0),1,0))'
    Ex[f"AH{r}"] = f'=IF(X{r}<>1,0,IF(AND(U{r}=1,NOT({started}),{TODAY}-INT(B{r})>={CHASE}),1,0))'
    Ex[f"AJ{r}"] = f'=IF(X{r}<>1,0,IF(AND(U{r}=2,V{r}=4),1,0))'
    Ex[f"AK{r}"] = f'=IF(X{r}<>1,0,IF(AND(U{r}<>2,{started}),1,0))'
    Ex[f"Q{r}"] = f"=AM{r}"
    Ex[f"AM{r}"] = (f'=IF(X{r}=0,"",TRIM(' + chain([
        (f"AK{r}=1", f'IF(U{r}=1,"WORK STARTED BEFORE A YES: GET THE PRICE AGREED IN WRITING NOW","NOT AGREED BUT WORK SHOWS STARTED: CHECK")'),
        (f"AG{r}=1", '"DONE, NOT INVOICED: ADD IT TO THE INVOICE"'),
        (f"AH{r}=1", f'"CHASE: NO ANSWER FOR "&({TODAY}-INT(B{r}))&" DAYS"'),
        (f"U{r}=1", f'"Waiting for an answer ("&({TODAY}-INT(B{r}))&IF({TODAY}-INT(B{r})=1," day)"," days)")'),
        (f"U{r}=3", '"Declined: don\'t do it"'),
        (f"U{r}=4", '"Withdrawn"'),
        (f"AI{r}=1", '"Invoiced"'),
        (f"Y{r}<0", '"Agreed saving: take it off the final invoice"'),
        (f"W{r}=2", '"Agreed, in progress"'),
    ], f'IF(W{r}=1,"Agreed, not started","Agreed: set Work when you start")') + f'&IF(AJ{r}=1," + AGREED BY WORD ONLY: CONFIRM IN WRITING","")))')
    Ex[f"AA{r}"] = f'=IF(AND(X{r}=1,AG{r}+AH{r}+AJ{r}+AK{r}>0),ROW(),"")'
    Ex[f"AB{r}"] = f'=IF(AND(R{r}<>"",R{r}<>"OK"),ROW(),"")'
    Ex[f"Z{r}"] = f'=IF(X{r}=1,INDEX({JK},T{r}),"")'
    Ex[f"AC{r}"] = "=" + key(f"A{r}")
    Ex[f"AD{r}"] = f'=IF(AND(X{r}=1,Dashboard!$J$19<>"",Z{r}=Dashboard!$J$19),ROW(),"")'
    for col in "ABCDEFGHIJKLMNO":
        c = Ex[f"{col}{r}"]; c.font = BLUE; c.fill = INFILL; c.border = BOX
    for col in "PQR":
        c = Ex[f"{col}{r}"]; c.fill = OUTFILL; c.border = BOX; c.alignment = Alignment(wrap_text=True, vertical="top")
    for col in "BHN":
        Ex[f"{col}{r}"].number_format = DATE
    Ex[f"F{r}"].number_format = GBP; Ex[f"P{r}"].number_format = "0"
    for col in ["S", "T", "U", "V", "W", "X", "Y", "Z", "AA", "AB", "AC", "AD", "AE", "AF", "AG", "AH", "AI", "AJ", "AK", "AL", "AM"]:
        Ex[f"{col}{r}"].font = GREY
Ex.column_dimensions.group("S", "AM", hidden=True)
Ex.freeze_panes = "B6"
Ex.conditional_formatting.add(f"R{E1}:R{E2}", FormulaRule(formula=[f'AND($R{E1}<>"",$R{E1}<>"OK")'], fill=PINK))
Ex.conditional_formatting.add(f"Q{E1}:Q{E2}", FormulaRule(formula=[f'ISNUMBER($AA{E1})'], fill=AMBER))
for rng_, src, msg in ((f"A{E1}:A{E2}", f"Jobs!$A${J1}:$A${J2}", "Pick a job from the Jobs tab (add it there first)."),
                       (f"E{E1}:E{E2}", RL, "Pick a reason (add your own on the Lists tab)."),
                       (f"G{E1}:G{E2}", AL, "Pick an answer from the list."),
                       (f"J{E1}:J{E2}", HL, "Pick how it was agreed."),
                       (f"L{E1}:L{E2}", WL, "Pick: Not started, In progress or Done.")):
    dv = DataValidation(type="list", formula1=src, allow_blank=True, showErrorMessage=True, errorTitle="Pick", error=msg)
    Ex.add_data_validation(dv); dv.add(rng_)
dv = DataValidation(type="date", operator="between", formula1="36526", formula2="73051", allow_blank=True,
                    showErrorMessage=True, errorTitle="Date", error="Type a date, e.g. 18/11/2026.")
Ex.add_data_validation(dv); dv.add(f"B{E1}:B{E2}"); dv.add(f"H{E1}:H{E2}"); dv.add(f"N{E1}:N{E2}")
dv = DataValidation(type="decimal", operator="between", formula1="-10000000", formula2="10000000", allow_blank=True,
                    showErrorMessage=True, errorTitle="Price", error="Type a number (a minus number for a saving).")
Ex.add_data_validation(dv); dv.add(f"F{E1}:F{E2}")
WAIT, AGREED, DECL, WDRAWN = ANSWERS
SIGNED, EMAIL, TEXT_, VERBAL = HOWS[:4]
NS, INPROG, DONE = WORKS
eex = [("Elm Rd re-roof", D(2026, 11, 18), "V1", "Replace rotten rafter feet (6) found when stripped", REASONS[0], 420, AGREED,
        D(2026, 11, 18), "Mrs A Example", TEXT_, "Text 18/11 + photos", DONE, "INV-1042", D(2026, 12, 2)),
       ("Elm Rd re-roof", D(2026, 11, 20), "V2", "Dry verge both gables instead of mortar", REASONS[4], 260, AGREED,
        D(2026, 11, 21), "Mr B Example", VERBAL, "", DONE),
       ("Elm Rd re-roof", D(2026, 11, 25), "V3", "Leave out new guttering (customer's own fitter)", REASONS[2], -180, AGREED,
        D(2026, 11, 25), "Mrs A Example", EMAIL, "Email 25/11"),
       ("Church St chimney", D(2026, 12, 1), "V1", "Rebed chimney pot and fit a cowl", REASONS[0], 185, WAIT,
        None, None, None, None, NS),
       ("Park Ave flat roof", D(2026, 12, 10), "V1", "Extra outlet and 3 m of upstand", REASONS[1], 340, WAIT,
        None, None, None, None, INPROG),
       ("Park Ave flat roof", D(2026, 12, 12), "V2", "Replace damaged firring pieces", REASONS[0], 150, DECL,
        D(2026, 12, 13), "Mr C Example"),
       ("Church St chimney", D(2026, 12, 15), "V2", "Paint fascia while the scaffold is up", REASONS[1], 95, WAIT,
        None, None, None, None, NS)]
for i, row in enumerate(eex):
    for j, v in enumerate(row):
        if v not in (None, ""):
            Ex.cell(row=E1 + i, column=j + 1, value=v)
Ex.print_title_rows = "5:5"; Ex.page_setup.orientation = "landscape"
Ex.page_setup.fitToWidth = 1; Ex.page_setup.fitToHeight = 0; Ex.sheet_properties.pageSetUpPr.fitToPage = True

# ---------- Dashboard ----------
Db = wb.create_sheet("Dashboard", 1)
for col, w in zip("ABCDEFGH", [44, 14, 14, 26, 14, 3, 3, 95]):
    Db.column_dimensions[col].width = w
Db["A1"] = '="Job Variations & Extras"&IF(ISERROR(Settings!B4),"",IF(TRIM(Settings!B4&"")="",""," - "&TRIM(Settings!B4&"")))'
Db["A1"].font = H1
Db["A2"] = '="Today: "&TEXT(Settings!B6,"dd/mm/yyyy")'; Db["A2"].font = GREY
Db["A4"] = "ALL JOBS"; Db["A4"].font = BOLD
Db["B4"] = "£ before VAT"; Db["C4"] = "Rows"
for c in ("B4", "C4"):
    Db[c].font = GREY
allr = [(5, "Jobs", None, f'=COUNTIF({jr("L")},"OK")'),
        (6, "Extras rows used (of {:,})".format(E2 - E1 + 1), None, f'=SUM({er("S")})'),
        (7, "Agreed extras (savings taken off)", f'=SUMPRODUCT({er("X")}*({er("U")}=2)*{er("Y")})',
         f'=SUMPRODUCT({er("X")}*({er("U")}=2))'),
        (8, "Priced, waiting for an answer", f'=SUMPRODUCT({er("X")}*({er("U")}=1)*{er("Y")})',
         f'=SUMPRODUCT({er("X")}*({er("U")}=1))'),
        (9, "   of which to chase (no answer for the chase days)", f'=SUMPRODUCT({er("AH")}*{er("Y")})', f'=SUM({er("AH")})'),
        (10, "Done, not invoiced yet", f'=SUMPRODUCT({er("AG")}*{er("Y")})', f'=SUM({er("AG")})'),
        (11, "Work started before a yes", f'=SUMPRODUCT({er("AK")}*{er("Y")})', f'=SUM({er("AK")})'),
        (12, "Agreed by word only (confirm in writing)", f'=SUMPRODUCT({er("AJ")}*{er("Y")})', f'=SUM({er("AJ")})'),
        (13, "Declined or withdrawn", f'=SUMPRODUCT({er("X")}*({er("U")}>=3)*{er("Y")})',
         f'=SUMPRODUCT({er("X")}*({er("U")}>=3))'),
        (14, "Extras rows with a problem (left out)", None, f'=SUM({er("S")})-SUM({er("X")})'),
        (15, "Jobs rows with a problem", None, f'=COUNTIF({jr("L")},"?*")-COUNTIF({jr("L")},"OK")')]
for r, lab, money, cnt in allr:
    Db[f"A{r}"] = lab
    if money:
        Db[f"B{r}"] = money; Db[f"B{r}"].number_format = GBP; Db[f"B{r}"].fill = OUTFILL; Db[f"B{r}"].border = BOX
    Db[f"C{r}"] = cnt; Db[f"C{r}"].number_format = "0"; Db[f"C{r}"].fill = OUTFILL; Db[f"C{r}"].border = BOX
Db["B7"].font = BOLD
for r, fill in ((9, AMBER), (10, PINK), (11, PINK), (12, AMBER), (14, PINK), (15, PINK)):
    Db.conditional_formatting.add(f"C{r}", FormulaRule(formula=[f"$C${r}>0"], fill=fill))
nof_j = f'IFERROR(SUMPRODUCT((LEN(TRIM({jr("A")}&{jr("B")}&{jr("D")}))>0)*({jr("L")}="")),0)'
nof_e = f'IFERROR(SUMPRODUCT((LEN(TRIM({er("A")}&{er("D")}&{er("F")}&{er("G")}))>0)*({er("R")}="")),0)'
Db["J16"] = ('=IF(Settings!B11<>"All OK","Settings: "&Settings!B11&" ","")'
             '&IF(ISNUMBER(Settings!B5),"Today is fixed at "&TEXT(Settings!B5,"dd/mm/yyyy")&" by the test date in Settings: clear it for real use. ","")'
             f'&IF(OR(ROWS(Jobs!$A$1:$A${J2})<>{J2},ROWS(Extras!$A$1:$A${E2})<>{E2}),'
             '"Rows were inserted or deleted on Jobs or Extras: undo it (Ctrl+Z). Use the empty rows, and to remove a row clear its yellow cells. ","")'
             f'&IF(SUM({jr("W")})>0,"A green (worked-out) cell has been typed over on Jobs: copy the formula back from the row above. ","")'
             f'&IF(SUMPRODUCT(--({er("R")}<>{er("AL")}))+SUMPRODUCT(--({er("Q")}<>{er("AM")}))>0,"A green (worked-out) cell has been typed over on Extras: copy the formula back from the row above. ","")'
             f'&IF(SUMPRODUCT(--ISERROR({RL}))>0,"Lists tab: a reason has an error value. ","")'
             f'&IF(SUM({er("S")})>{E2 - E1 + 1 - 25},"Extras is nearly full: save a copy as an archive and clear finished jobs. ","")'
             f'&IF({nof_j}>0,"A Jobs row has no formulas (inserted row?): it is left out. ","")'
             f'&IF({nof_e}>0,"An Extras row has no formulas (inserted row?): it is left out. ","")'
             f'&IF(COUNTA(Jobs!$A${J2 + 1}:$F$1000)>0,"Something is typed below Jobs row {J2}: it is left out. ","")'
             f'&IF(COUNTA(Extras!$A${E2 + 1}:$O$3000)>0,"Something is typed below Extras row {E2}: it is left out. ","")')
Db["J16"].font = GREY; Db.column_dimensions["J"].hidden = True
Db["A16"] = "CHECKS"; Db["A16"].font = BOLD; Db["A16"].alignment = Alignment(vertical="top")
Db.merge_cells("B16:E16"); Db.row_dimensions[16].height = 45
Db["B16"] = '=IF(J16="","All OK",TRIM(J16))'; Db["B16"].font = BOLD; Db["B16"].border = BOX
Db["B16"].alignment = Alignment(wrap_text=True, vertical="top")
Db.conditional_formatting.add("B16", FormulaRule(formula=['$B$16<>"All OK"'], fill=PINK))
# job lookup
Db["A18"] = "JOB LOOKUP"; Db["A18"].font = BOLD
Db["A19"] = "Job"; c = Db["B19"]; c.value = "Elm Rd re-roof"; c.font = BLUE; c.fill = INFILL; c.border = BOX
Db.merge_cells("B19:D19")
Db["J19"] = "=" + key("B19"); Db["J19"].font = GREY
Db["J20"] = f'=IF(J19="",0,IFERROR(MATCH(TRUE,INDEX({JK}=J19,0),0),0))'; Db["J20"].font = GREY
Db["J21"] = f'=IF(J20=0,0,IF(INDEX({jr("L")},J20)="OK",J20,0))'; Db["J21"].font = GREY
dv = DataValidation(type="list", formula1=f"Jobs!$A${J1}:$A${J2}", allow_blank=True, showErrorMessage=False)
Db.add_data_validation(dv); dv.add("B19")
g = "$J$21"
def jv(col):
    return f"INDEX({jr(col)},{g})"
look = [(20, "Customer / site", f'=IF({g}=0,IF(J19="","Pick a job",IF(J20=0,"Job not found on the Jobs tab","That job\'s row on the Jobs tab needs fixing")),'
                                 f'TRIM({jv("B")}&"")&IF(TRIM({jv("C")}&"")="","",", "&TRIM({jv("C")}&"")))', "@"),
        (21, "Original price", f'=IF({g}=0,"",{jv("D")})', GBP),
        (22, "Agreed extras (savings taken off)", f'=IF({g}=0,"",{jv("O")})', GBP),
        (23, "Revised price before VAT", f'=IF({g}=0,"",ROUND({jv("D")}+{jv("O")},2))', GBP),
        (24, "VAT", f'=IF({g}=0,"",IF(NOT({VATON}),0,IFERROR(IF(AND(ISNUMBER(Settings!$B$8),Settings!$B$8>0,Settings!$B$8<=0.5),'
                    f'ROUND(B23*Settings!$B$8,2),"Fix the VAT rate in Settings"),"Fix the VAT rate in Settings")))', GBP),
        (25, "Revised price", f'=IF({g}=0,"",IF(ISNUMBER(B24),B23+B24,""))', GBP),
        (26, "Extras already invoiced", f'=IF({g}=0,"",SUMPRODUCT(({er("Z")}=$J$19)*({er("AI")}=1)*{er("Y")}))', GBP),
        (27, "Agreed extras not invoiced yet (any work stage)",
         f'=IF({g}=0,"",SUMPRODUCT(({er("Z")}=$J$19)*({er("U")}=2)*({er("AI")}=0)*({er("Y")}>0)*{er("Y")}))', GBP),
        (28, "   of which done", f'=IF({g}=0,"",{jv("Q")})', GBP),
        (29, "Agreed savings not yet on an invoice", f'=IF({g}=0,"",{jv("X")})', GBP),
        (30, "Waiting for an answer", f'=IF({g}=0,"",{jv("P")})', GBP),
        (31, "Extras rows for this job left out (problems)",
         f'=IF(J19="","",SUMPRODUCT(({er("AC")}=$J$19)*({er("S")}=1)*({er("X")}=0)))', "0")]
for r, lab, fml, fmt in look:
    Db[f"A{r}"] = lab; Db[f"B{r}"] = fml; Db[f"B{r}"].number_format = fmt; Db[f"B{r}"].fill = OUTFILL; Db[f"B{r}"].border = BOX
Db.merge_cells("B20:D20")
Db["A24"] = (f'=IF({VATON},IF(AND(ISNUMBER(Settings!$B$8),N(Settings!$B$8)>0,N(Settings!$B$8)<=0.5),'
             f'"VAT at "&TEXT(Settings!$B$8*100,"0.##")&"%","VAT (rate in Settings needs fixing)"),"VAT (not VAT registered)")')
Db["A25"] = f'=IF({VATON},"Revised price including VAT","Revised price (no VAT)")'
Db["B23"].font = BOLD; Db["B25"].font = BOLD
Db.conditional_formatting.add("B28", FormulaRule(formula=["N($B$28)<>0"], fill=PINK))
Db.conditional_formatting.add("B31", FormulaRule(formula=["N($B$31)>0"], fill=PINK))
Db.conditional_formatting.add("B24", FormulaRule(formula=["ISTEXT($B$24)"], fill=PINK))
Db["A32"] = "   Savings already invoiced are included in 'Extras already invoiced' (as minus amounts)."; Db["A32"].font = GREY
NJL = 30; LH = 35          # list header row; lines LH+1 .. LH+NJL
Db[f"A{LH - 1}"] = "EXTRAS ON THIS JOB (all answers, in Extras row order)"; Db[f"A{LH - 1}"].font = BOLD
for j, h in enumerate(["What (ref)", "Date raised", "Price £", "Answer", "Work"], 1):
    c = Db.cell(row=LH, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
for k in range(1, NJL + 1):
    r = LH + k
    rr = f"SMALL({er('AD')},{k})"
    has = f"COUNT({er('AD')})<{k}"
    Db[f"A{r}"] = f'=IF({has},"",TRIM(INDEX(Extras!$D:$D,{rr})&"")&IF(TRIM(INDEX(Extras!$C:$C,{rr})&"")="",""," ("&TRIM(INDEX(Extras!$C:$C,{rr})&"")&")"))'
    Db[f"B{r}"] = f'=IF({has},"",INDEX(Extras!$B:$B,{rr}))'
    Db[f"C{r}"] = f'=IF({has},"",INDEX(Extras!$Y:$Y,{rr}))'
    Db[f"D{r}"] = f'=IF({has},"",INDEX(Lists!$B:$B,INDEX(Extras!$U:$U,{rr})+1)&IF(ISNUMBER(INDEX(Extras!$H:$H,{rr}))," "&TEXT(INDEX(Extras!$H:$H,{rr}),"dd/mm/yy"),""))'
    Db[f"E{r}"] = f'=IF({has},"",IF(INDEX(Extras!$W:$W,{rr})=0,"",INDEX(Lists!$D:$D,INDEX(Extras!$W:$W,{rr})+1)))'
    Db[f"B{r}"].number_format = DATE; Db[f"C{r}"].number_format = GBP
    Db[f"A{r}"].alignment = Alignment(wrap_text=True, vertical="top")
Db.conditional_formatting.add(f"A{LH + 1}:E{LH + NJL}", FormulaRule(formula=[f'$A{LH + 1}<>""'], border=BOX))
LEND = LH + NJL + 1
Db[f"A{LEND}"] = f'=IF(COUNT({er("AD")})>{NJL},"...and "&(COUNT({er("AD")})-{NJL})&" more on the Extras tab","")'
Db[f"A{LEND}"].font = GREY
# on-screen to-do and problem lists (column H; printed on the To do tab instead)
NTD, NPL = 30, 20
Db["H4"] = "TO DO (in Extras row order; print it from the 'To do' tab)"; Db["H4"].font = BOLD
for k in range(1, NTD + 1):
    rr = f"SMALL({er('AA')},{k})"
    Db[f"H{4 + k}"] = (f'=IF(COUNT({er("AA")})<{k},"",TRIM(INDEX(Extras!$A:$A,{rr})&"")&": "&TRIM(INDEX(Extras!$D:$D,{rr})&"")'
                       f'&" ("&TEXT(INDEX(Extras!$Y:$Y,{rr}),"£#,##0.00;-£#,##0.00")&")  -  "&INDEX(Extras!$AM:$AM,{rr}))')
    Db[f"H{4 + k}"].font = SMALLF
Db[f"H{5 + NTD}"] = f'=IF(COUNT({er("AA")})>{NTD},"...and "&(COUNT({er("AA")})-{NTD})&" more: see the To do tab","")'
Db[f"H{5 + NTD}"].font = GREY
pl = 7 + NTD
Db[f"H{pl}"] = "EXTRAS ROWS TO FIX"; Db[f"H{pl}"].font = BOLD
for k in range(1, NPL + 1):
    rr = f"SMALL({er('AB')},{k})"
    Db[f"H{pl + k}"] = (f'=IF(COUNT({er("AB")})<{k},"","Row "&{rr}&": "&IFERROR(TRIM(INDEX(Extras!$A:$A,{rr})&""),"")'
                        f'&"  -  "&INDEX(Extras!$AL:$AL,{rr}))')
    Db[f"H{pl + k}"].font = Font(name=F, size=9, color="C00000")
Db[f"H{pl + NPL + 1}"] = f'=IF(COUNT({er("AB")})>{NPL},"...and more: see the Check column on Extras","")'
Db.print_area = f"A1:E{LEND}"
Db.page_setup.orientation = "portrait"; Db.page_setup.fitToWidth = 1; Db.page_setup.fitToHeight = 1
Db.sheet_properties.pageSetUpPr.fitToPage = True

# ---------- To do (printable) ----------
NT = 60
Td = wb.create_sheet("To do", 2)
Td["A1"] = "To do"; Td["A1"].font = H1
Td["A2"] = ('="In Extras row order. "&COUNT(' + er("AA") + ')&" item(s). Today: "&TEXT(Settings!B6,"dd/mm/yyyy")'
            '&IF(COUNT(' + er("AB") + ')>0,"  |  "&COUNT(' + er("AB") + ')&" Extras row(s) need fixing first: see the Dashboard.","")')
Td["A2"].font = GREY
for j, (h, w) in enumerate(zip(["Job", "What (ref)", "Price £", "Next step", "Extras row"], [24, 40, 12, 58, 9]), 1):
    c = Td.cell(row=4, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
    c.alignment = Alignment(wrap_text=True, vertical="center"); Td.column_dimensions[c.column_letter].width = w
for k in range(1, NT + 1):
    r = 4 + k
    rr = f"SMALL({er('AA')},{k})"
    has = f"COUNT({er('AA')})<{k}"
    Td[f"A{r}"] = f'=IF({has},"",TRIM(INDEX(Extras!$A:$A,{rr})&""))'
    Td[f"B{r}"] = f'=IF({has},"",TRIM(INDEX(Extras!$D:$D,{rr})&"")&IF(TRIM(INDEX(Extras!$C:$C,{rr})&"")="",""," ("&TRIM(INDEX(Extras!$C:$C,{rr})&"")&")"))'
    Td[f"C{r}"] = f'=IF({has},"",INDEX(Extras!$Y:$Y,{rr}))'
    Td[f"D{r}"] = f'=IF({has},"",INDEX(Extras!$AM:$AM,{rr}))'
    Td[f"E{r}"] = f'=IF({has},"",{rr})'
    Td[f"C{r}"].number_format = GBP
    for col in "ABCDE":
        Td[f"{col}{r}"].alignment = Alignment(wrap_text=True, vertical="top")
Td.conditional_formatting.add(f"A5:E{4 + NT}", FormulaRule(formula=['$A5<>""'], border=BOX))
Td[f"A{5 + NT}"] = f'=IF(COUNT({er("AA")})>{NT},"...and "&(COUNT({er("AA")})-{NT})&" more: see Next step on the Extras tab","")'
Td.print_title_rows = "4:4"; Td.page_setup.orientation = "landscape"
Td.page_setup.fitToWidth = 1; Td.page_setup.fitToHeight = 0; Td.sheet_properties.pageSetUpPr.fitToPage = True

# ---------- Customer sheet (one job, nothing about other jobs) ----------
Cs = wb.create_sheet("Customer sheet", 3)
for col, w in zip("ABCD", [52, 14, 16, 26]):
    Cs.column_dimensions[col].width = w
Cs["A1"] = '=IF(ISERROR(Settings!B4),"",TRIM(Settings!B4&""))'; Cs["A1"].font = H1
Cs["A2"] = '="Extras and changes: "&IF(ISERROR(Dashboard!B19),"",TRIM(Dashboard!B19&""))'; Cs["A2"].font = Font(name=F, bold=True, size=13)
Cs["A3"] = '="Date: "&TEXT(Settings!B6,"dd/mm/yyyy")'; Cs["A3"].font = GREY
for i, (src, lab) in enumerate([(20, "Customer / site"), (21, "Original price"), (22, "Agreed extras (savings taken off)"),
                                 (23, "Revised price before VAT"), (24, None), (25, None)]):
    r = 5 + i
    Cs[f"A{r}"] = lab if lab else f"=Dashboard!A{src}"
    Cs[f"B{r}"] = f'=IF(Dashboard!$J$21=0,IF({src}=20,Dashboard!B20,""),Dashboard!B{src})'
    Cs[f"B{r}"].number_format = "@" if src == 20 else GBP; Cs[f"B{r}"].border = BOX
Cs.merge_cells("B5:D5")
Cs["A8"].font = BOLD; Cs["B8"].font = BOLD; Cs["A10"].font = BOLD; Cs["B10"].font = BOLD
Cs["A12"] = "EXTRAS AND CHANGES"; Cs["A12"].font = BOLD
for j, h in enumerate(["What (ref)", "Date raised", "Price £ (before VAT)", "Answer"], 1):
    c = Cs.cell(row=13, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
    c.alignment = Alignment(wrap_text=True, vertical="center")
for k in range(1, NJL + 1):
    r = 13 + k; d = LH + k
    for col in "ABCD":
        Cs[f"{col}{r}"] = f'=IF(Dashboard!$A${d}="","",Dashboard!{col}{d})'
        Cs[f"{col}{r}"].alignment = Alignment(wrap_text=True, vertical="top")
    Cs[f"B{r}"].number_format = DATE; Cs[f"C{r}"].number_format = GBP
Cs.conditional_formatting.add(f"A14:D{13 + NJL}", FormulaRule(formula=['$A14<>""'], border=BOX))
Cs[f"A{14 + NJL}"] = f'=Dashboard!A{LEND}'; Cs[f"A{14 + NJL}"].font = GREY
Cs[f"A{15 + NJL}"] = "Please tell us straight away if anything here doesn't match what you agreed."; Cs[f"A{15 + NJL}"].font = GREY
Cs["F1"] = "Pick the job in the Dashboard's job lookup. This sheet shows that job only, so you can print it for that customer."
Cs["F1"].font = GREY
Cs.print_area = f"A1:D{15 + NJL}"
Cs.page_setup.orientation = "portrait"; Cs.page_setup.fitToWidth = 1; Cs.page_setup.fitToHeight = 1
Cs.sheet_properties.pageSetUpPr.fitToPage = True

wb.move_sheet("Lists", offset=10)
wb.active = 0
wb.save(OUT)


def dyn(sheet, anycol, r1, r2, ncols):
    q = f"'{sheet}'"
    return (f"OFFSET({q}!$A$1,0,0,MAX({r1},SUMPRODUCT(MAX(({q}!${anycol}${r1}:${anycol}${r2}=1)*ROW({q}!${anycol}${r1}:${anycol}${r2})))),{ncols})")


names = {"Jobs": dyn("Jobs", "M", J1, J2, 12), "Extras": dyn("Extras", "S", E1, E2, 18),
         "To do": f"OFFSET('To do'!$A$1,0,0,5+MAX(1,MIN({NT},COUNT(Extras!$AA${E1}:$AA${E2}))),5)"}
tmp = OUT + ".tmp"
with zipfile.ZipFile(OUT) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
    for item in zin.infolist():
        data = zin.read(item.filename)
        if item.filename == "xl/workbook.xml":
            x = data.decode("utf-8")
            dn = "".join(f'<definedName name="_xlnm.Print_Area" localSheetId="{wb.sheetnames.index(sh)}">'
                         + f.replace("'", "&apos;") + "</definedName>" for sh, f in names.items())
            x = x.replace("<definedNames>", "<definedNames>" + dn, 1) if "<definedNames>" in x else \
                x.replace("</sheets>", "</sheets><definedNames>" + dn + "</definedNames>", 1)
            data = x.encode("utf-8")
        zout.writestr(item, data)
shutil.move(tmp, OUT)
print("saved", OUT)
