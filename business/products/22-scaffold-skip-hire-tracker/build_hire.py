"""Build product 22: Scaffold & Skip Hire Tracker (UK roofers and builders).
Run: python3 build_hire.py -> Scaffold-and-Skip-Hire-Tracker-UK.xlsx, then recalc with the xlsx skill's recalc.py."""
import datetime as dt
import os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Scaffold-and-Skip-Hire-Tracker-UK.xlsx")
F = "Arial"
BLUE = Font(name=F, color="0000FF"); BOLD = Font(name=F, bold=True); NORM = Font(name=F)
H1 = Font(name=F, bold=True, size=16, color="1F3864"); H2 = Font(name=F, bold=True, color="FFFFFF")
GREY = Font(name=F, italic=True, color="595959", size=9)
REDF = Font(name=F, bold=True, color="C00000")
HFILL = PatternFill("solid", fgColor="1F3864"); INFILL = PatternFill("solid", fgColor="FFF2CC")
OUTFILL = PatternFill("solid", fgColor="E2EFDA"); HELPFILL = PatternFill("solid", fgColor="EDEDED")
RED = PatternFill("solid", fgColor="F8CBAD"); AMBER = PatternFill("solid", fgColor="FFE699")
PINK = PatternFill("solid", fgColor="FFC7CE")
thin = Side(style="thin", color="BFBFBF"); BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
GBP = '£#,##0.00;-£#,##0.00;-'; GBP0 = '£#,##0;-£#,##0;-'; DATE = 'dd/mm/yyyy'
D = dt.date
R1, R2 = 6, 305          # hire rows (300)
N = R2 - R1 + 1
ALERTS = 50              # rows in the Dashboard action list

wb = Workbook()


def header(ws, row, names, widths=None):
    for j, h in enumerate(names, 1):
        c = ws.cell(row=row, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
        c.alignment = Alignment(wrap_text=True, vertical="center")
        if widths: ws.column_dimensions[c.column_letter].width = widths[j - 1]
    ws.row_dimensions[row].height = 45


# ---------- Start Here ----------
s = wb.active; s.title = "Start Here"; s.column_dimensions["A"].width = 112
lines = [
    ("Scaffold & Skip Hire Tracker", H1),
    ("Every scaffold, skip and bit of hired kit on one list: what it is costing you, when the included hire runs out, when the", NORM),
    ("council permit ends, when the scaffold was last inspected, and whether you charged the customer enough to cover it.", NORM),
    ("", NORM),
    ("HOW TO USE", BOLD),
    ("1. 'Settings': how many days' warning you want, and how your suppliers charge (when charges stop, and whether a part week is a full week).", NORM),
    ("2. 'Hires': one row per scaffold, skip or other hire. Type the date it went up / was delivered, the hire period included in the price", NORM),
    ("   (in weeks), the price, and the charge for each extra week (type 0 if there is none). When you ring or email to off-hire, type", NORM),
    ("   that date. When it is taken down or collected, type that date. 'Charged to customer' is what you put on the customer's quote for it.", NORM),
    ("   Weekly hire with no set period (e.g. a tower at £85 a week): type 0 weeks included, the weekly price in 'Each extra week £',", NORM),
    ("   and any delivery charge in 'Price for the included hire'. A fixed price with no time limit: type 0 weeks and 0 per week.", NORM),
    ("3. 'Dashboard': what is on site now, what it is costing, money paid for extra weeks, and an ACTION LIST of anything that needs", NORM),
    ("   a phone call today (included hire ending, extra weeks being charged, permit ending, inspection due, cost over what you charged).", NORM),
    ("", NORM),
    ("COLOUR KEY", BOLD),
    ("Blue text on yellow = type here.   Black on green = worked out for you.   Red = act now.   Amber = coming up.", NORM),
    ("The 'Check' column says OK, or what is wrong with a row (a date typed as text, a missing price, taken down before it went up...).", NORM),
    ("Rows that are not OK are left out of every total until they are fixed. The Dashboard counts them.", NORM),
    ("The example rows are made up. Delete them (clear the yellow cells) and add your own.", BOLD),
    ("", NORM),
    ("HOW THE COST IS WORKED OUT (check it against your supplier's terms)", BOLD),
    ("• The included hire ends 7 × weeks days after the date up. Taken down (or off-hired) on or before that day = no extra weeks.", NORM),
    ("• After that, each extra week (or part week, if you say so in Settings) is charged at the weekly rate you typed.", NORM),
    ("• Charges stop on the date you choose in Settings: the day it was taken down / collected (the default, safer), or the day you asked", NORM),
    ("  to off-hire, if that is how your supplier charges. Suppliers' terms differ: read yours. The figures are an estimate, not an invoice.", NORM),
    ("• Prices are whatever you type: keep them all ex VAT, or all inc VAT, not a mix.", NORM),
    ("", NORM),
    ("GOOD TO KNOW (pointers only, not legal advice)", BOLD),
    ("• Scaffold inspections: see the HSE's guidance on the Work at Height Regulations 2005 for who must inspect a scaffold and when", NORM),
    ("  (it covers inspection before first use, at regular intervals, and after anything that could affect it, such as high winds).", NORM),
    ("  The reminder interval is a setting (7 days to start with). This sheet only reminds you; it is not an inspection record or a safety check.", NORM),
    ("• A skip or scaffold on a road or pavement usually needs a permit or licence from the council (the local highway authority).", NORM),
    ("  Check the conditions on yours (lights, markings, end date). The sheet reminds you before the end date you type.", NORM),
    ("• Waste: check that your skip firm is a registered waste carrier (England: Environment Agency register; Wales, Scotland and", NORM),
    ("  Northern Ireland have their own), and keep your waste transfer notes. See the gov.uk guidance on your waste duty of care.", NORM),
    ("• Count of days: check one of your supplier's invoices. Some count the day it goes up as day 1, which can add a week.", NORM),
    ("• This sheet holds customer addresses if you type them. Keep the file secure.", NORM),
    ("• Made for Excel (2010 or later). Uses only long-standing functions and no macros.", NORM),
    ("", NORM),
    ("Made with the help of AI. The formulas were checked against worked examples by hand.", GREY),
]
for i, (t, f) in enumerate(lines, 1):
    s.cell(row=i, column=1, value=t).font = f
s.page_setup.orientation = "landscape"; s.page_setup.fitToWidth = 1; s.page_setup.fitToHeight = 1
s.sheet_properties.pageSetUpPr.fitToPage = True
s.print_area = f"A1:A{len(lines)}"

# ---------- Settings ----------
S = wb.create_sheet("Settings")
S.column_dimensions["A"].width = 52; S.column_dimensions["B"].width = 24; S.column_dimensions["C"].width = 70
S["A1"] = "Settings"; S["A1"].font = H1
S["A2"] = "Change the yellow cells. The grey cells are used by the sheet; leave them."; S["A2"].font = GREY
rows = [
    (4, "Today's date (leave BLANK to use today)", None, DATE,
     "Only type a date here to see how things will look on that day. Clear it afterwards."),
    (5, "Date used as 'today'", "=IF(ISNUMBER(B4),INT(B4),TODAY())", DATE, "Worked out."),
    (6, "Warn me this many days before", 7, "0", "For the included hire ending and the permit ending (0 to 60)."),
    (7, "Scaffold inspection reminder every (days)", 7, "0",
     "Check the HSE guidance for the interval that applies to you (1 to 60)."),
    (8, "Hire charges stop on", "Date down / collected", "@",
     "Pick from the list. 'Off-hire request date' only if your supplier's terms say so."),
    (9, "Part weeks charged as a full week?", "Yes", "@", "Yes = 1 day over is charged as a whole extra week."),
]
for r, label, val, fmt, note in rows:
    S[f"A{r}"] = label; S[f"A{r}"].font = BOLD
    c = S[f"B{r}"]; c.value = val; c.number_format = fmt; c.border = BOX
    if r == 5:
        c.font = NORM; c.fill = OUTFILL
    else:
        c.font = BLUE; c.fill = INFILL
    S[f"C{r}"] = note; S[f"C{r}"].font = GREY
# helper letters
S["D8"] = '=IF(UPPER(LEFT(TRIM(B8),1))="O","O","D")'
S["D9"] = '=IF(UPPER(LEFT(TRIM(B9),1))="N","N","Y")'
S["D6"] = '=IF(ISNUMBER(B6),MAX(0,INT(B6)),7)'
S["D7"] = '=IF(AND(ISNUMBER(B7),B7>=1),INT(B7),7)'
for a in ("D6", "D7", "D8", "D9"):
    S[a].font = GREY; S[a].fill = HELPFILL
S["D5"] = "helpers"; S["D5"].font = GREY
S.column_dimensions["D"].width = 9
S["A11"] = "CHECKS"; S["A11"].font = BOLD
S["B11"] = ('=IF(AND(B4<>"",NOT(ISNUMBER(B4))),"Today\'s date is text: clear it",'
            'IF(OR(NOT(ISNUMBER(B6)),B6<0,B6>60),"Warning days: type 0 to 60",'
            'IF(OR(NOT(ISNUMBER(B7)),B7<1,B7>60),"Inspection days: type 1 to 60",'
            'IF(AND(UPPER(LEFT(TRIM(B8),1))<>"D",UPPER(LEFT(TRIM(B8),1))<>"O"),"Charges stop on: pick from the list",'
            'IF(AND(UPPER(LEFT(TRIM(B9),1))<>"Y",UPPER(LEFT(TRIM(B9),1))<>"N"),"Part weeks: pick Yes or No",'
            'IF(ISNUMBER(B4),"All OK (but a test date is set in B4)","All OK"))))))')
S["B11"].font = BOLD; S["B11"].border = BOX
S.merge_cells("B11:C11")
S.conditional_formatting.add("B11:C11", FormulaRule(formula=['LEFT($B$11,6)<>"All OK"'], fill=PINK))
S.conditional_formatting.add("B11:C11", FormulaRule(formula=['$B$11="All OK (but a test date is set in B4)"'], fill=AMBER))
dv = DataValidation(type="list", formula1='"Date down / collected,Off-hire request date"', allow_blank=False,
                    showErrorMessage=True, errorTitle="Pick from the list", error="Pick one of the two options.")
S.add_data_validation(dv); dv.add("B8")
dv = DataValidation(type="list", formula1='"Yes,No"', allow_blank=False, showErrorMessage=True,
                    errorTitle="Yes or No", error="Pick Yes or No.")
S.add_data_validation(dv); dv.add("B9")
dv = DataValidation(type="whole", operator="between", formula1="0", formula2="60", showErrorMessage=True,
                    errorTitle="0 to 60", error="Type a whole number of days, 0 to 60.")
S.add_data_validation(dv); dv.add("B6")
dv = DataValidation(type="whole", operator="between", formula1="1", formula2="60", showErrorMessage=True,
                    errorTitle="1 to 60", error="Type a whole number of days, 1 to 60.")
S.add_data_validation(dv); dv.add("B7")
dv = DataValidation(type="date", operator="between", formula1="36526", formula2="73051", allow_blank=True,
                    showErrorMessage=True, errorTitle="Date", error="Type a date, e.g. 18/12/2026, or leave it blank.")
S.add_data_validation(dv); dv.add("B4")
S.print_area = "A1:C11"; S.page_setup.orientation = "landscape"
S.page_setup.fitToWidth = 1; S.page_setup.fitToHeight = 1; S.sheet_properties.pageSetUpPr.fitToPage = True

T0 = "Settings!$B$5"; WARN = "Settings!$D$6"; INSP = "Settings!$D$7"; STOP = "Settings!$D$8"; PART = "Settings!$D$9"

# ---------- Lists ----------
Ls = wb.create_sheet("Lists")
Ls["A1"] = "Type of hire"; Ls["A1"].font = BOLD; Ls.column_dimensions["A"].width = 30
for i, v in enumerate(["Scaffold", "Skip", "Other hire"], 2):
    Ls.cell(row=i, column=1, value=v)
Ls["A6"] = "Towers: pick 'Scaffold' if you want the inspection reminder, otherwise 'Other hire'."; Ls["A6"].font = GREY

# ---------- Hires ----------
H = wb.create_sheet("Hires")
H["A1"] = "Hires: scaffold, skips and other kit"; H["A1"].font = H1
H["A2"] = (f"One row per hire (up to {N}). Blue on yellow = type here. Green = worked out. "
           "Leave a date blank until it happens. Keep prices all ex VAT or all inc VAT.")
H["A2"].font = GREY
H["A3"] = "Today used:"; H["A3"].font = BOLD
H["B3"] = f"={T0}"; H["B3"].number_format = DATE; H["B3"].font = BOLD
H["C3"] = '=IF(Settings!B11="All OK","","Settings: "&Settings!B11)'; H["C3"].font = REDF
cols = ["Job / address", "Type\n(pick)", "Supplier", "Hire ref / order no.", "Date up /\ndelivered",
        "Hire included\n(weeks; 0 =\nweekly hire)", "Price for the\nincluded hire £", "Each extra\nweek £ (or\nweekly £)", "Off-hire\nasked on",
        "Date down /\ncollected", "Charged to\ncustomer £", "Council permit\nends (if any)", "Last scaffold\ninspection",
        "Notes",
        "Status", "Included hire\nends", "Weeks on hire\nso far", "Extra (or\nweekly) weeks\ncharged", "Hire cost so far\n(or booked) £",
        "Charged minus\ncost £", "Action / alert", "Check"]
widths = [26, 11, 18, 13, 12, 10, 13, 10, 11, 12, 12, 13, 13, 18, 14, 12, 10, 10, 14, 13, 52, 22]
header(H, 5, cols, widths)
help_cols = ["h: any", "h: type", "h: up#", "h: wks#", "h: price#", "h: wk£#", "h: offhire#", "h: down#",
             "h: stop#", "h: end", "h: days", "h: extra days", "h: wks charged", "h: active", "h: alert row",
             "h: extra wks", "h: red", "h: action text", "h: incl end"]
for j, h in enumerate(help_cols, 23):
    c = H.cell(row=5, column=j, value=h); c.font = GREY; c.fill = HELPFILL
    H.column_dimensions[c.column_letter].width = 9
# W any, X type, Y up, Z weeks, AA price, AB weekly, AC offhire, AD down, AE stop, AF end, AG days, AH extradays,
# AI extraweeks, AJ active(still on site), AK alert row
for r in range(R1, R2 + 1):
    H[f"W{r}"] = f'=IF(SUMPRODUCT(LEN(TRIM(A{r}:N{r})))>0,1,0)'
    H[f"X{r}"] = (f'=IF(TRIM(B{r})="","",IF(UPPER(TRIM(B{r}))="SCAFFOLD","SC",IF(UPPER(TRIM(B{r}))="SKIP","SK",'
                  f'IF(UPPER(TRIM(B{r}))="OTHER HIRE","OT","?"))))')
    H[f"Y{r}"] = f'=IF(ISNUMBER(E{r}),INT(E{r}),0)'
    H[f"Z{r}"] = f'=IF(ISNUMBER(F{r}),MAX(0,F{r}),0)'
    H[f"AA{r}"] = f'=IF(ISNUMBER(G{r}),MAX(0,G{r}),0)'
    H[f"AB{r}"] = f'=IF(ISNUMBER(H{r}),MAX(0,H{r}),0)'
    H[f"AC{r}"] = f'=IF(ISNUMBER(I{r}),INT(I{r}),0)'
    H[f"AD{r}"] = f'=IF(ISNUMBER(J{r}),INT(J{r}),0)'
    H[f"AE{r}"] = f'=IF({STOP}="O",IF(AC{r}>0,AC{r},AD{r}),AD{r})'
    H[f"AF{r}"] = f'=IF(AE{r}>0,AE{r},{T0})'
    H[f"AG{r}"] = f'=IF(Y{r}>0,MAX(0,AF{r}-Y{r}),0)'
    H[f"AH{r}"] = f'=MAX(0,AG{r}-ROUND(Z{r}*7,0))'
    H[f"AI{r}"] = (f'=IF(Z{r}=0,IF(Y{r}=0,0,IF({PART}="Y",MAX(1,ROUNDUP(AG{r}/7,0)),MAX(1,AG{r})/7)),'
                   f'IF(AH{r}=0,0,IF({PART}="Y",ROUNDUP(AH{r}/7,0),AH{r}/7)))')
    H[f"AJ{r}"] = f'=IF(AND(V{r}="OK",AD{r}=0,Y{r}<={T0}),1,0)'
    H[f"AL{r}"] = f'=IF(Z{r}=0,0,AI{r})'
    H[f"AM{r}"] = (f'=IF(OR(ISNUMBER(SEARCH("EXTRA",U{r})),ISNUMBER(SEARCH("ENDED",U{r})),ISNUMBER(SEARCH("OVERDUE",U{r})),'
                   f'ISNUMBER(SEARCH("COST OVER",U{r})),ISNUMBER(SEARCH("TODAY",U{r})),ISNUMBER(SEARCH("No inspection",U{r}))),1,0)')
    H[f"AK{r}"] = (f'=IF(W{r}=0,"",IF(V{r}<>"OK",ROW(),IF(AND(U{r}<>"",AD{r}=0),IF(AM{r}=1,ROW(),100000+ROW()),"")))')
    H[f"AN{r}"] = f'=IF(V{r}="OK",U{r},"CHECK THIS ROW: "&V{r})'
    H[f"AO{r}"] = f'=Y{r}+ROUND(Z{r}*7,0)'
    # visible outputs
    H[f"V{r}"] = (f'=IF(W{r}=0,"",IF(X{r}="","PICK A TYPE",IF(X{r}="?","TYPE NOT IN LIST",'
                  f'IF(OR(AND(E{r}<>"",NOT(ISNUMBER(E{r}))),AND(I{r}<>"",NOT(ISNUMBER(I{r}))),AND(J{r}<>"",NOT(ISNUMBER(J{r}))),'
                  f'AND(L{r}<>"",NOT(ISNUMBER(L{r}))),AND(M{r}<>"",NOT(ISNUMBER(M{r})))),"A DATE IS TEXT",'
                  f'IF(NOT(ISNUMBER(E{r})),"NO DATE UP",'
                  f'IF(OR(AND(ISNUMBER(E{r}),OR(E{r}<36526,E{r}>{T0}+731)),AND(ISNUMBER(I{r}),OR(I{r}<36526,I{r}>{T0}+731)),'
                  f'AND(ISNUMBER(J{r}),OR(J{r}<36526,J{r}>{T0}+731)),AND(ISNUMBER(L{r}),OR(L{r}<36526,L{r}>{T0}+731)),'
                  f'AND(ISNUMBER(M{r}),OR(M{r}<36526,M{r}>{T0}+731))),"DATE LOOKS WRONG",'
                  f'IF(OR(AND(F{r}<>"",NOT(ISNUMBER(F{r}))),AND(G{r}<>"",NOT(ISNUMBER(G{r}))),AND(H{r}<>"",NOT(ISNUMBER(H{r}))),'
                  f'AND(K{r}<>"",NOT(ISNUMBER(K{r})))),"A NUMBER IS TEXT",'
                  f'IF(OR(N(F{r})<0,N(G{r})<0,N(H{r})<0,N(K{r})<0),"NEGATIVE NUMBER",'
                  f'IF(N(F{r})>104,"OVER 104 WEEKS?",'
                  f'IF(F{r}="","WEEKS INCLUDED? (0 = weekly hire)",'
                  f'IF(H{r}="","EACH EXTRA WEEK £? (0 if none)",'
                  f'IF(AND(N(G{r})=0,N(H{r})=0),"NO PRICE",'
                  f'IF(AND(AC{r}>0,AC{r}<Y{r}),"OFF-HIRE BEFORE DATE UP",'
                  f'IF(AND(AD{r}>0,AD{r}<Y{r}),"DOWN BEFORE DATE UP",'
                  f'IF(AND(AD{r}>0,AC{r}>AD{r}),"OFF-HIRE AFTER DATE DOWN",'
                  f'IF(OR(AC{r}>{T0},AD{r}>{T0},AND(ISNUMBER(M{r}),N(M{r})>={T0}+1)),"DATE IN THE FUTURE",'
                  f'IF(AND(Y{r}>{T0},OR(AC{r}>0,AD{r}>0,M{r}<>"")),"BOOKED BUT HAS LATER DATES",'
                  f'"OK")))))))))))))))))')
    H[f"O{r}"] = (f'=IF(V{r}<>"OK","",IF(Y{r}>{T0},"Booked",IF(AD{r}>0,"Finished",'
                  f'IF(AC{r}>0,"Off-hire asked","On hire"))))')
    H[f"P{r}"] = f'=IF(V{r}<>"OK","",IF(Z{r}=0,"weekly",Y{r}+ROUND(Z{r}*7,0)))'
    H[f"Q{r}"] = f'=IF(V{r}<>"OK","",ROUND(AG{r}/7,1))'
    H[f"R{r}"] = f'=IF(V{r}<>"OK","",ROUND(AI{r},2))'
    H[f"S{r}"] = f'=IF(V{r}<>"OK","",ROUND(AA{r}+AI{r}*AB{r},2))'
    H[f"T{r}"] = f'=IF(OR(V{r}<>"OK",NOT(ISNUMBER(K{r}))),"",ROUND(K{r}-S{r},2))'
    # alert text
    still_charging = f'AND(AJ{r}=1,AE{r}=0)'
    H[f"U{r}"] = (
        f'=IF(V{r}<>"OK","",TRIM('
        # extra weeks running
        f'IF(AND({still_charging},Z{r}>0,AI{r}>0),"EXTRA WEEKS: "&IF(AI{r}=INT(AI{r}),AI{r},TEXT(AI{r},"0.0"))&" so far (£"&TEXT(AI{r}*AB{r},"#,##0")&")"'
        f'&"."&IF(AC{r}=0," Off-hire it?","")&" ","")'
        # included hire ending soon
        f'&IF(AND({still_charging},Z{r}=0,AB{r}>0,AC{r}=0,{PART}="Y",Y{r}+7*AI{r}-{T0}<=1),"Weekly hire: "&AI{r}&IF(AI{r}=1," week"," weeks")'
        f'&" so far. Off-hire by "&TEXT(Y{r}+7*AI{r},"dd/mm")&" to avoid another week. ","")'
        f'&IF(AND({still_charging},Z{r}>0,AC{r}=0,AI{r}=0,AO{r}-{T0}<={WARN}),'
        f'IF(AO{r}={T0},"Included hire ends TODAY. ","Included hire ends in "&(AO{r}-{T0})&IF(AO{r}-{T0}=1," day. "," days. ")),"")'
        # off-hire asked but not down
        f'&IF(AND(AJ{r}=1,AC{r}>0),"Off-hire asked "&TEXT(AC{r},"dd/mm")&" ("&({T0}-AC{r})&IF({T0}-AC{r}=1," day"," days")&" ago), not down yet. ","")'
        # permit
        f'&IF(AND(AJ{r}=1,ISNUMBER(L{r})),IF(INT(L{r})<{T0},"PERMIT ENDED "&TEXT(L{r},"dd/mm")&". ",'
        f'IF(INT(L{r})-{T0}<={WARN},IF(INT(L{r})={T0},"Permit ends TODAY. ","Permit ends in "&(INT(L{r})-{T0})&IF(INT(L{r})-{T0}=1," day. "," days. ")),"")),"")'
        # inspection (scaffold, on hire, not off-hired)
        f'&IF(AND(AJ{r}=1,X{r}="SC"),IF(NOT(ISNUMBER(M{r})),"No inspection logged. ",'
        f'IF(INT(M{r})+{INSP}<{T0},"INSPECTION OVERDUE (last "&TEXT(M{r},"dd/mm")&"). ",'
        f'IF(INT(M{r})+{INSP}={T0},"Inspection due TODAY. ",IF(INT(M{r})+{INSP}-{T0}=1,"Inspection due "&TEXT(INT(M{r})+{INSP},"dd/mm")&". ","")))),"")'
        # cost over what was charged
        f'&IF(AND(ISNUMBER(K{r}),S{r}>N(K{r})),"COST OVER WHAT YOU CHARGED by £"&TEXT(S{r}-K{r},"#,##0.00")&". ","")'
        f'))')
    for col in "ABCDEFGHIJKLMN":
        c = H[f"{col}{r}"]; c.font = BLUE; c.fill = INFILL; c.border = BOX
    for col in "OPQRSTUV":
        c = H[f"{col}{r}"]; c.font = NORM; c.fill = OUTFILL; c.border = BOX
    for col in ("E", "I", "J", "L", "M", "P"):
        H[f"{col}{r}"].number_format = DATE
    for col in ("G", "H", "K", "S", "T"):
        H[f"{col}{r}"].number_format = GBP
    H[f"F{r}"].number_format = "General"; H[f"Q{r}"].number_format = "0.0"; H[f"R{r}"].number_format = "General"
    H[f"D{r}"].number_format = "@"
    H[f"U{r}"].alignment = Alignment(wrap_text=True, vertical="top")
    for col in ["W", "X", "Y", "Z", "AA", "AB", "AC", "AD", "AE", "AF", "AG", "AH", "AI", "AJ", "AK", "AL", "AM", "AN", "AO"]:
        H[f"{col}{r}"].font = GREY
H.freeze_panes = "B6"
H.column_dimensions.group("W", "AO", hidden=True)
rng = f"A{R1}:V{R2}"
H.conditional_formatting.add(f"V{R1}:V{R2}", FormulaRule(formula=[f'AND($V{R1}<>"",$V{R1}<>"OK")'], fill=PINK))
H.conditional_formatting.add(f"U{R1}:U{R2}", FormulaRule(
    formula=[f'OR(ISNUMBER(SEARCH("EXTRA",$U{R1})),ISNUMBER(SEARCH("ENDED",$U{R1})),ISNUMBER(SEARCH("OVERDUE",$U{R1})),'
             f'ISNUMBER(SEARCH("COST OVER",$U{R1})),ISNUMBER(SEARCH("TODAY",$U{R1})),ISNUMBER(SEARCH("No inspection",$U{R1})))'],
    fill=RED))
H.conditional_formatting.add(f"U{R1}:U{R2}", FormulaRule(formula=[f'$U{R1}<>""'], fill=AMBER))
H.conditional_formatting.add(f"T{R1}:T{R2}", FormulaRule(formula=[f'AND(ISNUMBER($T{R1}),$T{R1}<0)'], fill=RED))

dv = DataValidation(type="list", formula1="Lists!$A$2:$A$4", allow_blank=True, showErrorMessage=True,
                    errorTitle="Pick from the list", error="Pick Scaffold, Skip or Other hire.")
H.add_data_validation(dv); dv.add(f"B{R1}:B{R2}")
dv = DataValidation(type="date", operator="between", formula1="36526", formula2="73051", allow_blank=True,
                    showErrorMessage=True, errorTitle="Date", error="Type a date, e.g. 18/12/2026.")
H.add_data_validation(dv)
for col in ("E", "I", "J", "L", "M"):
    dv.add(f"{col}{R1}:{col}{R2}")
dv = DataValidation(type="decimal", operator="between", formula1="0", formula2="104", allow_blank=True,
                    showErrorMessage=True, errorTitle="Weeks", error="Type the weeks included in the price, 0 to 104.")
H.add_data_validation(dv); dv.add(f"F{R1}:F{R2}")
dv = DataValidation(type="decimal", operator="between", formula1="0", formula2="1000000", allow_blank=True,
                    showErrorMessage=True, errorTitle="Amount", error="Type an amount in £ (0 or more).")
H.add_data_validation(dv)
for col in ("G", "H", "K"):
    dv.add(f"{col}{R1}:{col}{R2}")

examples = [
    ("12 Elm Road - re-roof", "Scaffold", "Example Scaffolding Ltd", "S-1041", D(2026, 11, 2), 6, 1150, 95, None, None,
     1400, None, D(2026, 12, 14), "Front and side elevation"),
    ("12 Elm Road - re-roof", "Skip", "Example Skips", "K-778", D(2026, 12, 7), 2, 280, 40, None, None, 320,
     D(2026, 12, 20), None, "8 yd, on the road"),
    ("4 Mill Lane - chimney", "Scaffold", "Example Scaffolding Ltd", "S-1077", D(2026, 11, 23), 4, 650, 60,
     D(2026, 12, 15), None, 750, D(2026, 12, 30), D(2026, 12, 8), "Pavement licence"),
    ("27 Park View - flat roof", "Other hire", "Example Tool Hire", "T-55", D(2026, 12, 14), 1, 120, 85, None, None,
     150, None, None, "Alloy tower"),
    ("9 Station Road - re-roof", "Scaffold", "Example Scaffolding Ltd", "S-0990", D(2026, 9, 28), 6, 1050, 90,
     D(2026, 11, 20), D(2026, 11, 24), 1200, None, D(2026, 11, 16), "Struck late: rain"),
    ("31 Oak Close - repairs", "Scaffold", "Example Scaffolding Ltd", "S-1102", D(2027, 1, 4), 3, 520, 60, None, None,
     600, None, None, "Booked"),
]
for i, row in enumerate(examples):
    r = R1 + i
    for j, v in enumerate(row):
        if v is not None:
            H.cell(row=r, column=j + 1, value=v)
H.print_area = f"A1:V{R2}"
H.print_title_rows = "5:5"
H.page_setup.orientation = "landscape"; H.page_setup.paperSize = H.PAPERSIZE_A4
H.page_setup.fitToWidth = 1; H.page_setup.fitToHeight = 0; H.sheet_properties.pageSetUpPr.fitToPage = True

# ---------- Dashboard ----------
B = wb.create_sheet("Dashboard", 1)
B.column_dimensions["A"].width = 44; B.column_dimensions["B"].width = 13; B.column_dimensions["C"].width = 18
B.column_dimensions["D"].width = 14; B.column_dimensions["E"].width = 15; B.column_dimensions["F"].width = 62
B["A1"] = "Hire dashboard"; B["A1"].font = H1
B["A2"] = "Today used:"; B["A2"].font = BOLD
B["B2"] = f"={T0}"; B["B2"].number_format = DATE; B["B2"].font = BOLD
B["C2"] = '=IF(ISNUMBER(Settings!B4),"(test date set in Settings)","")'; B["C2"].font = REDF
hr = f"Hires!$O${R1}:$O${R2}"; tr = f"Hires!$X${R1}:$X${R2}"; ok = f"Hires!$V${R1}:$V${R2}"
B["A4"] = "ON SITE NOW (up and not yet down)"; B["A4"].font = BOLD
B["B4"] = "Count"; B["C4"] = "Cost so far £"; B["D4"] = "Extra weeks £"
for c in ("B4", "C4", "D4"):
    B[c].font = H2; B[c].fill = HFILL
for i, (lab, code) in enumerate([("Scaffolds", "SC"), ("Skips", "SK"), ("Other hire", "OT")], 5):
    B[f"A{i}"] = lab
    B[f"B{i}"] = f'=SUMPRODUCT((Hires!$AJ${R1}:$AJ${R2}=1)*({tr}="{code}"))'
    B[f"C{i}"] = f'=SUMPRODUCT((Hires!$AJ${R1}:$AJ${R2}=1)*({tr}="{code}"),Hires!$AA${R1}:$AA${R2}+Hires!$AI${R1}:$AI${R2}*Hires!$AB${R1}:$AB${R2})'
    B[f"D{i}"] = f'=SUMPRODUCT((Hires!$AJ${R1}:$AJ${R2}=1)*({tr}="{code}"),Hires!$AL${R1}:$AL${R2}*Hires!$AB${R1}:$AB${R2})'
B["A8"] = "Total on site"; B["A8"].font = BOLD
B["B8"] = "=SUM(B5:B7)"; B["C8"] = "=SUM(C5:C7)"; B["D8"] = "=SUM(D5:D7)"
for r in range(5, 9):
    B[f"B{r}"].number_format = "0"; B[f"C{r}"].number_format = GBP; B[f"D{r}"].number_format = GBP
    for col in "ABCD":
        B[f"{col}{r}"].border = BOX
    for col in "BCD":
        B[f"{col}{r}"].fill = OUTFILL
B["A9"] = "Booked (date up still to come)"
B["B9"] = f'=COUNTIF({hr},"Booked")'; B["B9"].fill = OUTFILL; B["B9"].border = BOX
B["A10"] = "Off-hire asked, not down yet"
B["B10"] = f'=COUNTIF({hr},"Off-hire asked")'; B["B10"].fill = OUTFILL; B["B10"].border = BOX

B["A12"] = "ALL HIRES (optional dates: by date up)"; B["A12"].font = BOLD
B["A13"] = "From (blank = all)"; B["B13"].font = BLUE; B["B13"].fill = INFILL; B["B13"].border = BOX
B["A14"] = "To (blank = all)"; B["B14"].font = BLUE; B["B14"].fill = INFILL; B["B14"].border = BOX
B["B13"].number_format = DATE; B["B14"].number_format = DATE
B["C13"] = ('=IF(OR(AND(B13<>"",NOT(ISNUMBER(B13))),AND(B14<>"",NOT(ISNUMBER(B14)))),"A date is text",'
            'IF(AND(ISNUMBER(B13),ISNUMBER(B14),B14<B13),"To is before From",""))')
B["C13"].font = REDF
dv = DataValidation(type="date", operator="between", formula1="36526", formula2="73051", allow_blank=True,
                    showErrorMessage=True, errorTitle="Date", error="Type a date or leave it blank.")
B.add_data_validation(dv); dv.add("B13:B14")
inr = (f'(Hires!$V${R1}:$V${R2}="OK")*(Hires!$Y${R1}:$Y${R2}>=IF(ISNUMBER($B$13),INT($B$13),0))'
       f'*(Hires!$Y${R1}:$Y${R2}<=IF(ISNUMBER($B$14),INT($B$14),2958465))*(Hires!$Y${R1}:$Y${R2}<={T0})')
dash = [
    (15, "Hires counted (up on or before today)", f"=SUMPRODUCT({inr})", "0"),
    (16, "Hire cost (finished, plus so far on those still up)", f"=SUMPRODUCT({inr},Hires!$AA${R1}:$AA${R2}+Hires!$AI${R1}:$AI${R2}*Hires!$AB${R1}:$AB${R2})", GBP),
    (17, "  of which extra weeks (past the included hire)", f"=SUMPRODUCT({inr},Hires!$AL${R1}:$AL${R2}*Hires!$AB${R1}:$AB${R2})", GBP),
    (18, "Hires with 'Charged to customer' filled in", f"=SUMPRODUCT({inr}*ISNUMBER(Hires!$K${R1}:$K${R2}))", "0"),
    (19, "  their cost", f"=SUMPRODUCT({inr}*ISNUMBER(Hires!$K${R1}:$K${R2}),Hires!$AA${R1}:$AA${R2}+Hires!$AI${R1}:$AI${R2}*Hires!$AB${R1}:$AB${R2})", GBP),
    (20, "  what you charged", f"=SUMPRODUCT({inr}*ISNUMBER(Hires!$K${R1}:$K${R2}),Hires!$K${R1}:$K${R2})", GBP),
    (21, "  charged minus cost", "=B20-B19", GBP),
    (22, "  hires that cost more than you charged", f"=SUMPRODUCT({inr}*ISNUMBER(Hires!$K${R1}:$K${R2})*(Hires!$T${R1}:$T${R2}<0))", "0"),
]
for r, lab, fml, fmt in dash:
    B[f"A{r}"] = lab; B[f"B{r}"] = fml; B[f"B{r}"].number_format = fmt
    B[f"B{r}"].fill = OUTFILL; B[f"B{r}"].border = BOX
B.conditional_formatting.add("B21", FormulaRule(formula=["$B$21<0"], fill=RED))
B.conditional_formatting.add("B22", FormulaRule(formula=["$B$22>0"], fill=RED))
B.conditional_formatting.add("B17", FormulaRule(formula=["$B$17>0"], fill=AMBER))
B.conditional_formatting.add("D8", FormulaRule(formula=["$D$8>0"], fill=RED))

B["A24"] = "CHECKS"; B["A24"].font = BOLD; B["A24"].alignment = Alignment(vertical="top")
nok = f'(COUNTIF({ok},"?*")-COUNTIF({ok},"OK"))'
B["B24"] = (f'=IF(TRIM(IF({nok}>0,{nok}&" hire row(s) not OK: at the top of the action list, left out of all figures. ","")'
            f'&IF(LEFT(Settings!B11,6)<>"All OK","Settings: "&Settings!B11&". ","")'
            f'&IF(COUNT(Hires!$AK${R1}:$AK${R2})>{ALERTS},"More than {ALERTS} alerts: the rest are on the Hires tab. ","")'
            f'&IF(C13<>"","Dashboard dates: "&C13&". ",""))="","All OK",TRIM(IF({nok}>0,{nok}&" hire row(s) not OK: at the top of the action list, left out of all figures. ","")'
            f'&IF(LEFT(Settings!B11,6)<>"All OK","Settings: "&Settings!B11&". ","")'
            f'&IF(COUNT(Hires!$AK${R1}:$AK${R2})>{ALERTS},"More than {ALERTS} alerts: the rest are on the Hires tab. ","")'
            f'&IF(C13<>"","Dashboard dates: "&C13&". ","")))')
B["B24"].font = BOLD; B["B24"].alignment = Alignment(wrap_text=True, vertical="top"); B.row_dimensions[24].height = 30; B.merge_cells("B24:F24"); B["B24"].border = BOX
B.conditional_formatting.add("B24:F24", FormulaRule(formula=['$B$24<>"All OK"'], fill=PINK))

B["A26"] = "ACTION LIST (red first, then amber; anything that needs a call or a check)"; B["A26"].font = BOLD
B["E26"] = f'=COUNT(Hires!$AK${R1}:$AK${R2})&" alert(s)"'; B["E26"].font = BOLD
heads = ["Job / address", "Type", "Supplier", "Ref", "Status", "Action / alert"]
for j, h in enumerate(heads, 1):
    c = B.cell(row=27, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
for k in range(1, ALERTS + 1):
    r = 27 + k
    rowref = f"MOD(SMALL(Hires!$AK${R1}:$AK${R2},{k}),100000)"
    guard = f'IF(COUNT(Hires!$AK${R1}:$AK${R2})<{k},"",'
    for j, col in enumerate(["A", "B", "C", "D", "O", "AN"], 1):
        c = B.cell(row=r, column=j, value=f'={guard}INDEX(Hires!${col}:${col},{rowref})&"")')
        c.border = BOX; c.alignment = Alignment(wrap_text=True, vertical="top")
    B.conditional_formatting.add(f"F{r}", FormulaRule(
        formula=[f'OR(ISNUMBER(SEARCH("EXTRA",$F{r})),ISNUMBER(SEARCH("ENDED",$F{r})),ISNUMBER(SEARCH("OVERDUE",$F{r})),'
                 f'ISNUMBER(SEARCH("COST OVER",$F{r})),ISNUMBER(SEARCH("TODAY",$F{r})),ISNUMBER(SEARCH("No inspection",$F{r})),ISNUMBER(SEARCH("CHECK THIS ROW",$F{r})))'],
        fill=RED))
    B.conditional_formatting.add(f"F{r}", FormulaRule(formula=[f'$F{r}<>""'], fill=AMBER))
B[f"A{28 + ALERTS}"] = ("Figures are estimates from the dates and prices you typed. Check them against your suppliers' invoices "
                        "and terms. Not legal or safety advice.")
B[f"A{28 + ALERTS}"].font = GREY
B.print_area = f"A1:F{28 + ALERTS}"
B.page_setup.orientation = "landscape"; B.page_setup.paperSize = B.PAPERSIZE_A4
B.page_setup.fitToWidth = 1; B.page_setup.fitToHeight = 0; B.sheet_properties.pageSetUpPr.fitToPage = True

wb.move_sheet("Lists", offset=10)
wb.active = 0
wb.save(OUT)
print("saved", OUT)
