"""Build product 23: Repeat Work & Maintenance Reminder Tracker (UK roofers / gutter & roof maintenance).
Run: python3 build_repeat.py -> Repeat-Work-and-Maintenance-Reminder-Tracker-UK.xlsx, then recalc with the xlsx skill's recalc.py."""
import datetime as dt
import os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Repeat-Work-and-Maintenance-Reminder-Tracker-UK.xlsx")
F = "Arial"
BLUE = Font(name=F, color="0000FF"); BOLD = Font(name=F, bold=True); NORM = Font(name=F)
H1 = Font(name=F, bold=True, size=16, color="1F3864"); H2 = Font(name=F, bold=True, color="FFFFFF")
GREY = Font(name=F, italic=True, color="595959", size=9); REDF = Font(name=F, bold=True, color="C00000")
HFILL = PatternFill("solid", fgColor="1F3864"); INFILL = PatternFill("solid", fgColor="FFF2CC")
OUTFILL = PatternFill("solid", fgColor="E2EFDA"); HELPFILL = PatternFill("solid", fgColor="EDEDED")
RED = PatternFill("solid", fgColor="F8CBAD"); AMBER = PatternFill("solid", fgColor="FFE699")
PINK = PatternFill("solid", fgColor="FFC7CE")
thin = Side(style="thin", color="BFBFBF"); BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
GBP = '£#,##0.00;-£#,##0.00;-'; DATE = 'dd/mm/yyyy'
D = dt.date
R1, R2 = 6, 505           # customer/service rows (500)
N = R2 - R1 + 1
CALLS = 50                # rows in the Dashboard contact list
NAREAS = 20

wb = Workbook()


def header(ws, row, names, widths=None, height=45):
    for j, h in enumerate(names, 1):
        c = ws.cell(row=row, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
        c.alignment = Alignment(wrap_text=True, vertical="center")
        if widths: ws.column_dimensions[c.column_letter].width = widths[j - 1]
    ws.row_dimensions[row].height = height


# ---------- Start Here ----------
s = wb.active; s.title = "Start Here"; s.column_dimensions["A"].width = 118
lines = [
    ("Repeat Work & Maintenance Reminder Tracker", H1),
    ("Gutter clears, moss treatments, roof checks, chimney checks: jobs that come round every year. This list shows who is due,", NORM),
    ("who to contact this week, what that work is worth, and gives you a short reminder text for each customer.", NORM),
    ("", NORM),
    ("HOW TO USE", BOLD),
    ("1. 'Settings': your business name (used in the reminder text), how many days ahead to look, and your areas (optional).", NORM),
    ("2. 'Customers': one row per customer per repeat job (a customer with gutters AND a roof check = 2 rows). Type when it was last", NORM),
    ("   done, the price, how often it should be done (months), and whether they are happy to be contacted.", NORM),
    ("3. 'Dashboard': the CONTACT LIST (due or overdue, OK to contact, not booked, not contacted recently), soonest first, with a", NORM),
    ("   reminder text you can copy into a message. Below it: work due in each of the next 12 months, and by area.", NORM),
    ("4. When you contact someone, type the date in 'Last contacted' so they drop off the list for a while (Settings).", NORM),
    ("   Type in the empty yellow rows; don't insert rows (inserted rows have no formulas, and the Dashboard will warn you).", NORM),
    ("   When they book, type the date in 'Booked for'. When you do the job, type the new date over 'Last done' (and the new price),", NORM),
    ("   and clear 'Booked for'. The next due date moves on by itself.", NORM),
    ("", NORM),
    ("COLOUR KEY", BOLD),
    ("Blue text on yellow = type here.   Black on green = worked out for you.   Red = overdue or a problem.   Amber = due soon.", NORM),
    ("The 'Check' column says OK, or what is wrong with a row. Rows that are not OK are left out of the figures and the contact list", NORM),
    ("until fixed; the Dashboard counts them. The example rows are made up: delete them (clear the yellow cells) and add your own.", BOLD),
    ("", NORM),
    ("CONTACTING CUSTOMERS: the rules (pointers only, not legal advice; read the ICO's guidance before you start)", BOLD),
    ("• Texts and emails that offer your services are 'electronic marketing' under PECR. For your own past customers there is a", NORM),
    ("  'soft opt-in': it can apply if you got their details during a sale or negotiations (a job or a quote), you only offer your", NORM),
    ("  own similar services, and you gave them a simple way to say no when you took their details and in every message.", NORM),
    ("• Mark 'Yes' only if they agreed to hear from you or the soft opt-in applies. Otherwise mark 'Not asked' and ask in person", NORM),
    ("  at your next visit or call. Don't text or email to ask: a message asking for permission counts as marketing too.", NORM),
    ("• If anyone says stop, mark EVERY row for that person 'No - stop' straight away (the Check column flags a row you missed).", NORM),
    ("  The contact list only includes people marked 'Yes'. The reminder text ends with an opt-out line and says who it's from: keep both.", NORM),
    ("• Phone calls have different rules: the soft opt-in doesn't cover calls, and you mustn't make marketing calls to numbers", NORM),
    ("  registered with the Telephone Preference Service (TPS) unless that person has told you they're happy for you to call.", NORM),
    ("• This file holds customers' names, addresses and numbers (personal data). Keep it secure (password on the file / device),", NORM),
    ("  don't share it, and delete people you no longer need. Tell customers how you'll use their details when you take them, and", NORM),
    ("  use the ICO's self-assessment to check whether you need to pay the data protection fee.", NORM),
    ("• 'Worth' figures use the last price you typed. They are a guide to work that might come in, not a forecast.", NORM),
    ("", NORM),
    ("• Made for Excel (2010 or later). Uses only long-standing functions and no macros.", NORM),
    ("Made with the help of AI. The formulas were checked against worked examples.", GREY),
]
for i, (t, f) in enumerate(lines, 1):
    s.cell(row=i, column=1, value=t).font = f
s.page_setup.orientation = "landscape"; s.page_setup.fitToWidth = 1; s.page_setup.fitToHeight = 1
s.sheet_properties.pageSetUpPr.fitToPage = True
s.print_area = f"A1:A{len(lines)}"

# ---------- Settings ----------
S = wb.create_sheet("Settings")
S.column_dimensions["A"].width = 46; S.column_dimensions["B"].width = 26; S.column_dimensions["C"].width = 66
S.column_dimensions["D"].width = 9
S["A1"] = "Settings"; S["A1"].font = H1
S["A2"] = "Change the yellow cells. The grey cells are used by the sheet; leave them."; S["A2"].font = GREY
rows = [
    (4, "Your business name (for the reminder text)", "Example Roofing", "@", "Keep it short. Shown as 'it's Example Roofing'."),
    (5, "Today's date (leave BLANK to use today)", None, DATE, "Only type a date to see how things will look on that day."),
    (6, "Date used as 'today'", "=IF(ISNUMBER(B5),INT(B5),TODAY())", DATE, "Worked out."),
    (7, "Look ahead: show jobs due within (days)", 30, "0", "0 to 180. Overdue jobs always show."),
    (8, "Don't re-contact for (days) after 'Last contacted'", 21, "0", "1 to 365."),
    (9, "Usual 'every (months)' if left blank", 12, "0", "1 to 60."),
]
for r, label, val, fmt, note in rows:
    S[f"A{r}"] = label; S[f"A{r}"].font = BOLD
    c = S[f"B{r}"]; c.value = val; c.number_format = fmt; c.border = BOX
    if r == 6:
        c.font = NORM; c.fill = OUTFILL
    else:
        c.font = BLUE; c.fill = INFILL
    S[f"C{r}"] = note; S[f"C{r}"].font = GREY
S["D3"] = "helpers"; S["D3"].font = GREY
S["D4"] = '=TRIM(B4)'
S["D7"] = '=IF(AND(ISNUMBER(B7),B7>=0,B7<=180),INT(B7),30)'
S["D8"] = '=IF(AND(ISNUMBER(B8),B8>=1,B8<=365),INT(B8),21)'
S["D9"] = '=IF(AND(ISNUMBER(B9),B9>=1,B9<=60),INT(B9),12)'
for a in ("D4", "D7", "D8", "D9"):
    S[a].font = GREY; S[a].fill = HELPFILL
S["A11"] = "Your areas (optional, for the Dashboard)"; S["A11"].font = BOLD
S["C11"] = "Type the area names you use in the 'Area' column (e.g. a town or postcode district). Up to 20."
S["C11"].font = GREY
for i in range(NAREAS):
    c = S.cell(row=12 + i, column=2); c.font = BLUE; c.fill = INFILL; c.border = BOX
    S.cell(row=12 + i, column=1, value=f"Area {i + 1}").font = GREY
    S.cell(row=12 + i, column=4, value=f'=IF(TRIM(B{12 + i})="","",IF(SUMPRODUCT(--(UPPER(TRIM($B$12:$B${11 + NAREAS}))=UPPER(TRIM(B{12 + i}))))>1,"DUPLICATE",""))').font = REDF
for i, a in enumerate(["North", "South", "Town centre", "Villages"]):
    S.cell(row=12 + i, column=2, value=a)
AREA_END = 11 + NAREAS
S["A33"] = "CHECKS"; S["A33"].font = BOLD; S["A33"].alignment = Alignment(vertical="top")
S["B33"] = (f'=IF(TRIM(B4)="","Type your business name in B4 (texts must say who they are from)",'
            f'IF(AND(B5<>"",NOT(ISNUMBER(B5))),"Today\'s date is text: clear it",'
            f'IF(OR(NOT(ISNUMBER(B7)),B7<0,B7>180),"Look ahead: type 0 to 180",'
            f'IF(OR(NOT(ISNUMBER(B8)),B8<1,B8>365),"Re-contact days: type 1 to 365",'
            f'IF(OR(NOT(ISNUMBER(B9)),B9<1,B9>60),"Usual months: type 1 to 60",'
            f'IF(COUNTIF(D12:D{AREA_END},"DUPLICATE")>0,"An area is listed twice",'
            f'IF(ISNUMBER(B5),"All OK (but a test date is set in B5)","All OK")))))))')
S["B33"].font = BOLD; S["B33"].border = BOX; S.merge_cells("B33:C33")
S.conditional_formatting.add("B33:C33", FormulaRule(formula=['LEFT($B$33,6)<>"All OK"'], fill=PINK))
S.conditional_formatting.add("B33:C33", FormulaRule(formula=['$B$33="All OK (but a test date is set in B5)"'], fill=AMBER))
for rng_, lo, hi, msg in (("B7", 0, 180, "0 to 180"), ("B8", 1, 365, "1 to 365"), ("B9", 1, 60, "1 to 60")):
    dv = DataValidation(type="whole", operator="between", formula1=str(lo), formula2=str(hi), showErrorMessage=True,
                        errorTitle="Number", error=f"Type a whole number, {msg}.")
    S.add_data_validation(dv); dv.add(rng_)
dv = DataValidation(type="date", operator="between", formula1="36526", formula2="73051", allow_blank=True,
                    showErrorMessage=True, errorTitle="Date", error="Type a date or leave it blank.")
S.add_data_validation(dv); dv.add("B5")
S.print_area = "A1:D33"; S.page_setup.orientation = "portrait"
S.page_setup.fitToWidth = 1; S.page_setup.fitToHeight = 1; S.sheet_properties.pageSetUpPr.fitToPage = True
T0 = "Settings!$B$6"; AHEAD = "Settings!$D$7"; GAP = "Settings!$D$8"; DEFM = "Settings!$D$9"; BIZ = "Settings!$D$4"

# ---------- Lists ----------
Ls = wb.create_sheet("Lists")
Ls["A1"] = "OK to contact?"; Ls["A1"].font = BOLD; Ls.column_dimensions["A"].width = 26
for i, v in enumerate(["Yes", "Not asked", "No - stop"], 2):
    Ls.cell(row=i, column=1, value=v)
Ls["B1"] = "Repeat jobs (examples; any text is fine)"; Ls["B1"].font = BOLD; Ls.column_dimensions["B"].width = 40
for i, v in enumerate(["Gutter clear", "Moss removal & treatment", "Roof check", "Chimney check", "Flat roof check",
                       "Gutter & downpipe clear", "Valley clear"], 2):
    Ls.cell(row=i, column=2, value=v)

# ---------- Customers ----------
C = wb.create_sheet("Customers")
C["A1"] = "Customers and repeat jobs"; C["A1"].font = H1
C["A2"] = (f"One row per customer per repeat job (up to {N}). Blue on yellow = type here. Green = worked out. "
           "When you redo a job, type the new date over 'Last done' and clear 'Booked for'.")
C["A2"].font = GREY
C["A3"] = "Today used:"; C["A3"].font = BOLD
C["B3"] = f"={T0}"; C["B3"].number_format = DATE; C["B3"].font = BOLD
C["C3"] = '=IF(LEFT(Settings!B33,6)="All OK","","Settings: "&Settings!B33)'; C["C3"].font = REDF
cols = ["Customer name\n(as you'd text them)", "Address", "Area\n(optional)", "Phone", "Email", "Repeat job\n(as it should\nread in a text)",
        "Price last\ntime £", "Last done", "Every\n(months;\nblank = usual)", "OK to\ncontact?\n(pick)",
        "Last\ncontacted", "Booked for", "Notes",
        "Next due", "Days until\ndue", "Status", "Reminder text (copy into a message)", "Check"]
widths = [20, 26, 12, 14, 22, 20, 10, 12, 10, 11, 12, 12, 18, 12, 9, 22, 60, 24]
header(C, 5, cols, widths, height=58)
hcols = ["h: any", "h: last#", "h: months", "h: next#", "h: ok", "h: contacted#", "h: booked#", "h: callable", "h: key",
         "h: in area"]
for j, h in enumerate(hcols, 19):   # S..AB
    c = C.cell(row=5, column=j, value=h); c.font = GREY; c.fill = HELPFILL
    C.column_dimensions[c.column_letter].width = 9
# S any, T last#, U months, V next#, W ok(1/0), X contacted#, Y booked#, Z callable, AA key, AB area matched
for r in range(R1, R2 + 1):
    C[f"S{r}"] = f'=IF(SUMPRODUCT(LEN(TRIM(A{r}:M{r})))>0,1,0)'
    C[f"T{r}"] = f'=IF(ISNUMBER(H{r}),INT(H{r}),0)'
    C[f"U{r}"] = f'=IF(ISNUMBER(I{r}),INT(I{r}),{DEFM})'
    C[f"V{r}"] = f'=IF(OR(T{r}=0,U{r}<1),0,DATE(YEAR(T{r}),MONTH(T{r})+U{r},MIN(DAY(T{r}),DAY(DATE(YEAR(T{r}),MONTH(T{r})+U{r}+1,0)))))'
    C[f"W{r}"] = f'=IF(UPPER(TRIM(J{r}))="YES",1,0)'
    C[f"X{r}"] = f'=IF(ISNUMBER(K{r}),INT(K{r}),0)'
    C[f"Y{r}"] = f'=IF(ISNUMBER(L{r}),INT(L{r}),0)'
    C[f"Z{r}"] = (f'=IF(AND(R{r}="OK",W{r}=1,OR(Y{r}=0,Y{r}<=T{r}),V{r}-{T0}<={AHEAD},'
                  f'OR(X{r}<=T{r},{T0}-X{r}>={GAP})),1,0)')
    C[f"AA{r}"] = f'=IF(Z{r}=1,V{r}*1000+ROW(),"")'
    C[f"AB{r}"] = (f'=IF(TRIM(C{r})="",0,IF(SUMPRODUCT(--(UPPER(TRIM(Settings!$B$12:$B${AREA_END}))=UPPER(TRIM(C{r}))))>0,1,0))')
    # Check
    C[f"R{r}"] = (
        f'=IF(S{r}=0,"",IF(TRIM(A{r})="","NO NAME",IF(TRIM(F{r})="","NO REPEAT JOB",'
        f'IF(OR(AND(H{r}<>"",NOT(ISNUMBER(H{r}))),AND(K{r}<>"",NOT(ISNUMBER(K{r}))),AND(L{r}<>"",NOT(ISNUMBER(L{r})))),"A DATE IS TEXT",'
        f'IF(NOT(ISNUMBER(H{r})),"NO LAST-DONE DATE",'
        f'IF(OR(H{r}<36526,AND(ISNUMBER(K{r}),K{r}<36526),AND(ISNUMBER(L{r}),OR(L{r}<36526,L{r}>{T0}+731))),"DATE LOOKS WRONG",'
        f'IF(T{r}>{T0},"LAST DONE IS IN THE FUTURE",'
        f'IF(X{r}>{T0},"CONTACTED IN THE FUTURE",'
        f'IF(OR(AND(G{r}<>"",NOT(ISNUMBER(G{r}))),AND(I{r}<>"",NOT(ISNUMBER(I{r})))),"A NUMBER IS TEXT",'
        f'IF(N(G{r})<0,"NEGATIVE PRICE",'
        f'IF(AND(I{r}<>"",OR(N(I{r})<1,N(I{r})>60,N(I{r})<>INT(N(I{r})))),"MONTHS: WHOLE NUMBER 1 TO 60",'
        f'IF(AND(TRIM(J{r})<>"",UPPER(TRIM(J{r}))<>"YES",UPPER(TRIM(J{r}))<>"NOT ASKED",UPPER(TRIM(J{r}))<>"NO - STOP"),"CONTACT: PICK FROM LIST",'
        f'IF(AND(TRIM(C{r})<>"",AB{r}=0,SUMPRODUCT(--(LEN(TRIM(Settings!$B$12:$B${AREA_END}))>0))>0),"AREA NOT IN SETTINGS",'
        f'IF(SUMPRODUCT((UPPER(TRIM($A${R1}:$A${R2}))=UPPER(TRIM(A{r})))*(UPPER(TRIM($B${R1}:$B${R2}))=UPPER(TRIM(B{r})))'
        f'*(UPPER(TRIM($F${R1}:$F${R2}))=UPPER(TRIM(F{r}))))>1,"DUPLICATE ROW (same name, address, job)",'
        f'IF(AND(W{r}=1,OR(AND(TRIM(D{r})<>"",SUMPRODUCT((SUBSTITUTE($D${R1}:$D${R2}," ","")=SUBSTITUTE(D{r}," ",""))'
        f'*(UPPER(TRIM($J${R1}:$J${R2}))="NO - STOP"))>0),SUMPRODUCT((UPPER(TRIM($A${R1}:$A${R2}))=UPPER(TRIM(A{r})))'
        f'*(UPPER(TRIM($B${R1}:$B${R2}))=UPPER(TRIM(B{r})))*(UPPER(TRIM($J${R1}:$J${R2}))="NO - STOP"))>0)),'
        f'"STOP ON ANOTHER ROW: mark all their rows No - stop",'
        f'IF(AND(W{r}=1,TRIM(D{r})="",TRIM(E{r})=""),"NO PHONE OR EMAIL",'
        f'"OK"))))))))))))))))')
    C[f"N{r}"] = f'=IF(R{r}<>"OK","",V{r})'
    C[f"O{r}"] = f'=IF(R{r}<>"OK","",V{r}-{T0})'
    C[f"P{r}"] = (
        f'=IF(R{r}<>"OK","",IF(AND(Y{r}>T{r},Y{r}>0),IF(Y{r}<{T0},"BOOKING PASSED "&TEXT(Y{r},"dd/mm")&": done? Update Last done","Booked "&TEXT(Y{r},"dd/mm/yy")),'
        f'IF(UPPER(TRIM(J{r}))="NO - STOP","Don\'t contact (stop)",'
        f'IF(V{r}<{T0},"OVERDUE",IF(V{r}={T0},"Due today",IF(V{r}-{T0}<={AHEAD},"Due soon","Not due yet")))'
        f'&IF(AND(X{r}>T{r},{T0}-X{r}<{GAP},OR(Y{r}=0,Y{r}<=T{r})),", contacted "&TEXT(X{r},"dd/mm"),"")'
        f'&IF(AND(W{r}=0,UPPER(TRIM(J{r}))<>"NO - STOP",V{r}-{T0}<={AHEAD}),", ask in person if OK to text (don\'t text to ask)","")'
        f')))')
    C[f"Q{r}"] = (
        f'=IF(OR(R{r}<>"OK",W{r}=0),"",IF(TRIM(Settings!$B$4)="","TYPE YOUR BUSINESS NAME IN SETTINGS FIRST",'
        f'"Hi "&TRIM(A{r})&", it\'s "&{BIZ}&". Your "'
        f'&IF(EXACT(MID(TRIM(F{r}),2,1),LOWER(MID(TRIM(F{r}),2,1))),LOWER(LEFT(TRIM(F{r}),1))&MID(TRIM(F{r}),2,200),TRIM(F{r}))'
        f'&" was last done in "'
        f'&TEXT(T{r},"mmmm yyyy")&". Would you like me to book it in again?"'
        f'&IF(N(G{r})>0," Last time it was £"&IF(G{r}=INT(G{r}),TEXT(G{r},"#,##0"),TEXT(G{r},"#,##0.00"))&".","")'
        f'&" If you\'d rather not get these reminders, reply STOP."))')
    for col in "ABCDEFGHIJKLM":
        c = C[f"{col}{r}"]; c.font = BLUE; c.fill = INFILL; c.border = BOX
    for col in "NOPQR":
        c = C[f"{col}{r}"]; c.font = NORM; c.fill = OUTFILL; c.border = BOX
    for col in ("H", "K", "L", "N"):
        C[f"{col}{r}"].number_format = DATE
    C[f"G{r}"].number_format = GBP; C[f"O{r}"].number_format = "0"; C[f"I{r}"].number_format = "General"
    C[f"D{r}"].number_format = "@"
    for col in ["S", "T", "U", "V", "W", "X", "Y", "Z", "AA", "AB"]:
        C[f"{col}{r}"].font = GREY
C.freeze_panes = "B6"
C.column_dimensions.group("S", "AB", hidden=True)
C.conditional_formatting.add(f"R{R1}:R{R2}", FormulaRule(formula=[f'AND($R{R1}<>"",$R{R1}<>"OK")'], fill=PINK))
C.conditional_formatting.add(f"P{R1}:P{R2}", FormulaRule(formula=[f'OR(LEFT($P{R1},7)="OVERDUE",LEFT($P{R1},7)="BOOKING")'], fill=RED))
C.conditional_formatting.add(f"P{R1}:P{R2}", FormulaRule(formula=[f'OR(LEFT($P{R1},8)="Due soon",LEFT($P{R1},9)="Due today")'], fill=AMBER))
dv = DataValidation(type="list", formula1="Lists!$A$2:$A$4", allow_blank=True, showErrorMessage=True,
                    errorTitle="Pick from the list", error="Pick Yes, Not asked, or No - stop.")
C.add_data_validation(dv); dv.add(f"J{R1}:J{R2}")
dv = DataValidation(type="date", operator="between", formula1="36526", formula2="73051", allow_blank=True,
                    showErrorMessage=True, errorTitle="Date", error="Type a date, e.g. 18/12/2026.")
C.add_data_validation(dv)
for col in ("H", "K", "L"):
    dv.add(f"{col}{R1}:{col}{R2}")
dv = DataValidation(type="whole", operator="between", formula1="1", formula2="60", allow_blank=True,
                    showErrorMessage=True, errorTitle="Months", error="Type a whole number of months, 1 to 60, or leave blank.")
C.add_data_validation(dv); dv.add(f"I{R1}:I{R2}")
dv = DataValidation(type="decimal", operator="between", formula1="0", formula2="1000000", allow_blank=True,
                    showErrorMessage=True, errorTitle="Price", error="Type a price in £ (0 or more).")
C.add_data_validation(dv); dv.add(f"G{R1}:G{R2}")

ex = [
    ("Mrs Patel", "14 Hill Road", "North", "07700 900111", None, "Gutter clear", 95, D(2025, 12, 2), 12, "Yes", None, None, "Bungalow"),
    ("Mr Jones", "3 Mill Close", "South", "07700 900222", None, "Moss removal & treatment", 380, D(2024, 11, 20), 24, "Yes", None, None, "Front slope only"),
    ("Dave", "8 Church Lane", "Villages", "07700 900333", None, "Gutter clear", 120, D(2025, 11, 10), None, "Yes", D(2026, 12, 9), None, "Texted, no reply yet"),
    ("Sarah", "22 Park Avenue", "Town centre", "07700 900444", None, "Roof check", 75, D(2025, 12, 28), 12, "Yes", None, D(2027, 1, 12), "Booked in"),
    ("Mr Green", "5 Elm Way", "North", "07700 900555", None, "Gutter clear", 95, D(2025, 6, 15), 6, "No - stop", None, None, "Asked not to be texted"),
    ("Mrs Patel", "14 Hill Road", "North", "07700 900111", None, "Roof check", 75, D(2026, 3, 4), 12, "Yes", None, None, "Same visit as gutters?"),
    ("Tom", "41 Station Road", "South", "07700 900666", None, "Gutter clear", 110, D(2025, 12, 20), 12, "Not asked", None, None, "New in 2025"),
]
for i, row in enumerate(ex):
    for j, v in enumerate(row):
        if v is not None:
            C.cell(row=R1 + i, column=j + 1, value=v)
C.print_area = f"A1:P{R2}"; C.print_title_rows = "5:5"
C.page_setup.orientation = "landscape"; C.page_setup.paperSize = C.PAPERSIZE_A4
C.page_setup.fitToWidth = 1; C.page_setup.fitToHeight = 0; C.sheet_properties.pageSetUpPr.fitToPage = True

# ---------- Dashboard ----------
B = wb.create_sheet("Dashboard", 1)
for col, w in zip("ABCDEFG", [46, 20, 20, 12, 12, 18, 70]):
    B.column_dimensions[col].width = w
B["A1"] = "Repeat work dashboard"; B["A1"].font = H1
B["A2"] = "Today used:"; B["A2"].font = BOLD
B["B2"] = f"={T0}"; B["B2"].number_format = DATE; B["B2"].font = BOLD
B["C2"] = '=IF(ISNUMBER(Settings!B5),"(test date set in Settings)","")'; B["C2"].font = REDF
ok = f"Customers!$R${R1}:$R${R2}"; nxt = f"Customers!$V${R1}:$V${R2}"; prc = f"Customers!$G${R1}:$G${R2}"
okm = f'(Customers!$R${R1}:$R${R2}="OK")'
notbooked = f'((Customers!$Y${R1}:$Y${R2}=0)+(Customers!$Y${R1}:$Y${R2}<=Customers!$T${R1}:$T${R2})>0)'
booked = f'(Customers!$Y${R1}:$Y${R2}>Customers!$T${R1}:$T${R2})'
stop = f'(UPPER(TRIM(Customers!$J${R1}:$J${R2}))="NO - STOP")'
summary = [
    (4, "To contact now (contact list)", f"=SUM(Customers!$Z${R1}:$Z${R2})", f"=SUMPRODUCT(Customers!$Z${R1}:$Z${R2},{prc})"),
    (5, "Overdue, not booked (all)", f"=SUMPRODUCT({okm}*{notbooked}*({nxt}<{T0})*(1-{stop}))",
     f"=SUMPRODUCT({okm}*{notbooked}*({nxt}<{T0})*(1-{stop}),{prc})"),
    (6, "Due within the look-ahead, not booked", f"=SUMPRODUCT({okm}*{notbooked}*({nxt}>={T0})*({nxt}-{T0}<={AHEAD})*(1-{stop}))",
     f"=SUMPRODUCT({okm}*{notbooked}*({nxt}>={T0})*({nxt}-{T0}<={AHEAD})*(1-{stop}),{prc})"),
    (7, "Booked in", f"=SUMPRODUCT({okm}*{booked})", f"=SUMPRODUCT({okm}*{booked},{prc})"),
    (10, "Booking date passed, 'Last done' not updated", f"=SUMPRODUCT({okm}*{booked}*(Customers!$Y${R1}:$Y${R2}<{T0}))", None),
    (8, "Due/overdue but contact not agreed ('Not asked' or blank)",
     f"=SUMPRODUCT({okm}*{notbooked}*({nxt}-{T0}<={AHEAD})*(Customers!$W${R1}:$W${R2}=0)*(1-{stop}))",
     f"=SUMPRODUCT({okm}*{notbooked}*({nxt}-{T0}<={AHEAD})*(Customers!$W${R1}:$W${R2}=0)*(1-{stop}),{prc})"),
    (9, "Marked 'No - stop' (never on the contact list)", f"=SUMPRODUCT({okm}*{stop})", None),
]
B["B3"] = "Count"; B["C3"] = "Worth (last price) £"
for c in ("B3", "C3"):
    B[c].font = H2; B[c].fill = HFILL
for r, lab, f1, f2 in summary:
    B[f"A{r}"] = lab; B[f"B{r}"] = f1; B[f"B{r}"].number_format = "0"
    if f2: B[f"C{r}"] = f2; B[f"C{r}"].number_format = GBP
    for col in "BC":
        B[f"{col}{r}"].fill = OUTFILL; B[f"{col}{r}"].border = BOX
B.conditional_formatting.add("B5", FormulaRule(formula=["$B$5>0"], fill=RED))
B.conditional_formatting.add("B8", FormulaRule(formula=["$B$8>0"], fill=AMBER))
B.conditional_formatting.add("B10", FormulaRule(formula=["$B$10>0"], fill=RED))
B["A12"] = "CHECKS"; B["A12"].font = BOLD; B["A12"].alignment = Alignment(vertical="top")
nok = f'(COUNTIF({ok},"?*")-COUNTIF({ok},"OK"))'
msg = (f'IF({nok}>0,{nok}&" row(s) not OK: see the Check column on Customers (left out of everything). ","")'
       f'&IF(LEFT(Settings!B33,6)<>"All OK","Settings: "&Settings!B33&". ","")'
       f'&IF(SUMPRODUCT((LEN(TRIM(Customers!$A${R1}:$A${R2}))>0)*(Customers!$R${R1}:$R${R2}=""))+COUNTA(Customers!$A${R2 + 1}:$M$3000)>0,'
       f'"A row has no formulas (inserted row, or typed below row {R2}): type in the empty rows instead. ","")'
       f'&IF(SUM(Customers!$Z${R1}:$Z${R2})>{CALLS},"More than {CALLS} to contact: the list shows the {CALLS} due soonest. ","")')
B["B12"] = f'=IF(TRIM({msg})="","All OK",TRIM({msg}))'
B["B12"].font = BOLD; B["B12"].border = BOX; B["B12"].alignment = Alignment(wrap_text=True, vertical="top")
B.merge_cells("B12:G12"); B.row_dimensions[12].height = 30
B.conditional_formatting.add("B12:G12", FormulaRule(formula=['$B$12<>"All OK"'], fill=PINK))

B["A13"] = "CONTACT LIST: due or overdue, OK to contact, not booked, not contacted recently (soonest first)"; B["A13"].font = BOLD
heads = ["Customer", "Repeat job", "Phone", "Next due", "Last price £", "Status", "Reminder text (copy into a message)"]
for j, h in enumerate(heads, 1):
    c = B.cell(row=14, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
for k in range(1, CALLS + 1):
    r = 14 + k
    rowref = f"MOD(SMALL(Customers!$AA${R1}:$AA${R2},{k}),1000)"
    guard = f'IF(COUNT(Customers!$AA${R1}:$AA${R2})<{k},"",'
    for j, col in enumerate(["A", "F", "D", "N", "G", "P", "Q"], 1):
        if col in ("N", "G"):
            fml = f'={guard}INDEX(Customers!${col}:${col},{rowref}))'
        else:
            fml = f'={guard}INDEX(Customers!${col}:${col},{rowref})&"")'
        c = B.cell(row=r, column=j, value=fml); c.border = BOX
        c.alignment = Alignment(wrap_text=True, vertical="top")
    B[f"D{r}"].number_format = DATE; B[f"E{r}"].number_format = GBP
    B.conditional_formatting.add(f"F{r}", FormulaRule(formula=[f'LEFT($F{r},7)="OVERDUE"'], fill=RED))
    B.conditional_formatting.add(f"F{r}", FormulaRule(formula=[f'OR(LEFT($F{r},8)="Due soon",LEFT($F{r},9)="Due today")'], fill=AMBER))
r0 = 16 + CALLS
B[f"A{r0}"] = "WORK DUE IN THE NEXT 12 MONTHS (not booked, not 'No - stop'; by month of the next due date)"
B[f"A{r0}"].font = BOLD
for j, h in enumerate(["Month", "Jobs", "Worth £"], 1):
    c = B.cell(row=r0 + 1, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
for m in range(12):
    r = r0 + 2 + m
    start = f"DATE(YEAR({T0}),MONTH({T0})+{m},1)"; end = f"DATE(YEAR({T0}),MONTH({T0})+{m + 1},1)"
    cond = f"{okm}*{notbooked}*(1-{stop})*({nxt}>={start})*({nxt}<{end})"
    B[f"A{r}"] = f"={start}"; B[f"A{r}"].number_format = "mmm yyyy"
    B[f"B{r}"] = f"=SUMPRODUCT({cond})"; B[f"C{r}"] = f"=SUMPRODUCT({cond},{prc})"
    B[f"C{r}"].number_format = GBP
    for col in "ABC":
        B[f"{col}{r}"].border = BOX; B[f"{col}{r}"].fill = OUTFILL
B[f"A{r0 + 14}"] = "Jobs that fell due before this month are not in this table: they are in the 'Overdue' count at the top."; B[f"A{r0 + 14}"].font = GREY

a0 = r0 + 16
B[f"A{a0}"] = "BY AREA (due or overdue within the look-ahead, not booked, not 'No - stop')"; B[f"A{a0}"].font = BOLD
for j, h in enumerate(["Area", "Jobs", "Worth £"], 1):
    c = B.cell(row=a0 + 1, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
for i in range(NAREAS):
    r = a0 + 2 + i
    cond = (f"{okm}*{notbooked}*(1-{stop})*({nxt}-{T0}<={AHEAD})"
            f"*(UPPER(TRIM(Customers!$C${R1}:$C${R2}))=UPPER(TRIM(Settings!$B${12 + i})))")
    B[f"A{r}"] = f'=IF(TRIM(Settings!$B${12 + i})="","",TRIM(Settings!$B${12 + i}))'
    B[f"B{r}"] = f'=IF(A{r}="","",SUMPRODUCT({cond}))'
    B[f"C{r}"] = f'=IF(A{r}="","",SUMPRODUCT({cond},{prc}))'
    B[f"C{r}"].number_format = GBP
    for col in "ABC":
        B[f"{col}{r}"].border = BOX
r = a0 + 2 + NAREAS
cond = f"{okm}*{notbooked}*(1-{stop})*({nxt}-{T0}<={AHEAD})*(Customers!$AB${R1}:$AB${R2}=0)"
B[f"A{r}"] = "No area, or not in your list"; B[f"B{r}"] = f"=SUMPRODUCT({cond})"; B[f"C{r}"] = f"=SUMPRODUCT({cond},{prc})"
B[f"C{r}"].number_format = GBP
for col in "ABC":
    B[f"{col}{r}"].border = BOX
B[f"A{r + 2}"] = ("'Worth' uses the last price you typed: a guide to work that might come in, not a forecast. "
                  "Only contact people who have agreed (see Start Here).")
B[f"A{r + 2}"].font = GREY
B.print_area = f"A1:G{r + 2}"
B.page_setup.orientation = "landscape"; B.page_setup.paperSize = B.PAPERSIZE_A4
B.page_setup.fitToWidth = 1; B.page_setup.fitToHeight = 0; B.sheet_properties.pageSetUpPr.fitToPage = True

wb.move_sheet("Lists", offset=10)
wb.active = 0
wb.save(OUT)
print("saved", OUT)
