"""Build product 41: UK Wedding Planner spreadsheet (budget + payments due, guest list + RSVPs + meals, tables, checklist).
Run: python3 build_wedding.py -> UK-Wedding-Planner.xlsx, then recalc with the xlsx skill's recalc.py.
Chosen from sales evidence (business/DEMAND_EVIDENCE.md #3, 19/12/2026): wedding planning templates sell, and a 2025 shop reached 652 sales."""
import datetime as dt
import os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side, Protection
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule, DataBarRule
from openpyxl.utils import get_column_letter as CL_
from openpyxl.chart import BarChart, Reference

OUT = os.environ.get("OUT_XLSX") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "UK-Wedding-Planner.xlsx")
F = "Arial"
BLUE = Font(name=F, color="0000FF"); BOLD = Font(name=F, bold=True); NORM = Font(name=F)
H1 = Font(name=F, bold=True, size=16, color="6B2D5C"); H2 = Font(name=F, bold=True, color="FFFFFF")
GREY = Font(name=F, italic=True, color="595959", size=9); SMALLF = Font(name=F, size=9); BIGF = Font(name=F, bold=True, size=14, color="6B2D5C")
HFILL = PatternFill("solid", fgColor="6B2D5C"); INFILL = PatternFill("solid", fgColor="FFF2CC")
OUTFILL = PatternFill("solid", fgColor="F3E8F0"); PINK = PatternFill("solid", fgColor="FFC7CE")
AMBER = PatternFill("solid", fgColor="FFE699"); GREEN = PatternFill("solid", fgColor="C6EFCE")
thin = Side(style="thin", color="BFBFBF"); BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
GBP = '£#,##0.00;-£#,##0.00;-'; DATE = 'dd/mm/yyyy'
D = dt.date
UNLOCK = Protection(locked=False)
B1_, B2_ = 6, 65        # 60 budget lines
G1, G2 = 6, 305         # 300 guests
K1, K2 = 6, 105         # 100 checklist tasks
NT = 30                 # tables
CATS = ["Venue", "Ceremony & legal", "Food", "Drinks", "Outfits", "Hair & make-up", "Photos & video", "Flowers & decor",
        "Music & entertainment", "Cake", "Stationery", "Rings", "Transport", "Favours & gifts", "Accommodation", "Honeymoon", "Other"]


def chain(tests, final):
    out = final
    for t, m in reversed(tests):
        out = f"IF({t},{m},{out})"
    return out


def blank(c):
    return f'TRIM({c}&"")=""'


def num_bad(c):
    return f'OR(AND(TRIM({c}&"")<>"",NOT(ISNUMBER({c}))),N({c})<0)'


def date_bad(c):
    return f'AND(TRIM({c}&"")<>"",OR(NOT(ISNUMBER({c})),N({c})<36526,N({c})>73051))'


def moved(r, cols):
    return "=IFERROR(IF(AND(" + ",".join(f"ROW({c}{r})=ROW(),COLUMN({c}{r})={ord(c) - 64}" for c in cols) + "),0,1),1)"


def protect(ws_):
    p_ = ws_.protection
    p_.sheet = True; p_.formatColumns = False; p_.formatRows = False; p_.formatCells = False


def header(ws, row, names, widths):
    for j, (h, w) in enumerate(zip(names, widths), 1):
        c = ws.cell(row=row, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
        c.alignment = Alignment(wrap_text=True, vertical="center")
        ws.column_dimensions[CL_(j)].width = w
    ws.row_dimensions[row].height = 30


def inp(c, fmt=None):
    c.font = BLUE; c.fill = INFILL; c.border = BOX; c.protection = UNLOCK
    if fmt:
        c.number_format = fmt


def outc(c, fmt=None):
    c.fill = OUTFILL; c.border = BOX
    if fmt:
        c.number_format = fmt


def finish(ws, area, orient="landscape", rows=None):
    ws.page_setup.orientation = orient; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True; ws.print_area = area; ws.page_setup.paperSize = 9
    if rows:
        ws.print_title_rows = rows
    protect(ws)


wb = Workbook()
s = wb.active; s.title = "Start Here"; s.column_dimensions["A"].width = 118
lines = [
    ("UK Wedding Planner – budget and payments, guest list and RSVPs, tables, and a checklist counted back from the day", H1),
    ("", NORM),
    ("HOW TO USE (about 30 minutes to set up)", BOLD),
    ("1. 'Settings': your names, the wedding date, your total budget, the meal choices and seats per table.", NORM),
    ("2. 'Budget': one line per thing you're paying for: estimate, final price once you have a quote, what you've paid, and when the next payment is due.", NORM),
    ("3. 'Guests': one line per guest: day or evening, RSVP (Yes / No / empty = waiting), meal, dietary needs and table number.", NORM),
    ("4. 'Checklist': a timeline of jobs counted back from the wedding date. Type a date in 'Done' when each is done. Add your own at the bottom.", NORM),
    ("5. 'Dashboard': days to go, money (budget, planned cost, paid, still to pay, overdue), guest numbers, meals, and jobs overdue.", NORM),
    ("6. 'Tables': how many guests are on each table, and any table over its seats. Give a table a name or its own number of seats if you like.", NORM),
    ("7. Each tab has filter arrows on its header row (for example, show only guests with dietary needs to send to the caterer).", NORM),
    ("", NORM),
    ("GOOD TO KNOW", BOLD),
    ("• Legal bit (a pointer, not advice): for a civil wedding in England or Wales you usually each give notice in person at the register office", NORM),
    ("  for the district you live in, after living there for at least 7 days. Notice must be given at least 29 days before the wedding and lasts 12 months.", NORM),
    ("  Appointments can book up weeks ahead. Church of England / Church in Wales weddings, couples where either person isn't a British or Irish citizen,", NORM),
    ("  and Scotland and Northern Ireland have different rules. Check gov.uk ('Marriages and civil partnerships') or your council's site for your case.", NORM),
    ("• Dates in the checklist are suggestions. Move any of them by changing 'Weeks before'.", NORM),
    ("• 'Today' is your computer's date. To see the plan as it was or will be on another day, type that date in Settings (clear it afterwards).", NORM),
    ("• No wedding date yet? Leave it empty: the budget and guest list still work, and the checklist dates appear once you add the date.", NORM),
    ("• Budget categories and meal choices are yours to change in Settings.", NORM),
    ("", NORM),
    ("COLOUR KEY", BOLD),
    ("Blue text on yellow = type here.   Purple-grey = worked out (locked so it can't be typed over; Review > Unprotect Sheet, no password).", NORM),
    ("Pink = overdue or something to fix.   Amber = due soon.   Green = done or paid.", NORM),
    ("The example names and figures are made up: clear them before you start (select the yellow cells and press Delete).", NORM),
    ("Don't insert, delete or cut rows: there are 60 budget lines, 300 guest lines and 100 checklist lines ready to use.", NORM),
    ("• Made for desktop Microsoft Excel. Uses only long-standing functions and no macros. Not tested in Google Sheets or Numbers.", NORM),
    ("Made with the help of AI. The formulas were checked against an independent calculation.", GREY),
]
for i, (t, f) in enumerate(lines, 1):
    s.cell(row=i, column=1, value=t).font = f
s.page_setup.orientation = "portrait"; s.page_setup.fitToWidth = 1; s.page_setup.fitToHeight = 1
s.column_dimensions["B"].width = 12; s.column_dimensions["C"].width = 12
s.sheet_properties.pageSetUpPr.fitToPage = True; s.print_area = f"A1:C{len(lines)}"; s.page_setup.paperSize = 9

# Settings
S = wb.create_sheet("Settings")
S.column_dimensions["A"].width = 40; S.column_dimensions["B"].width = 22; S.column_dimensions["C"].width = 60
S["A1"] = "Settings"; S["A1"].font = H1
srows = [(4, "Your names", "Alex & Jordan", None, ""),
         (5, "Wedding date (empty if not set yet)", D(2027, 9, 4), DATE, "Checklist dates and the countdown need this."),
         (6, "Total budget £ (empty if not set yet)", 21000, GBP, "What you want to spend in all."),
         (7, "Today (empty = your computer's date)", None, DATE, "Leave empty. Type a date only to see the plan as on another day."),
         (8, "Due soon = within this many days", 30, "0", "For payments and checklist jobs."),
         (9, "Seats per table", 10, "0", "Used by the Tables tab (a table can have its own number there).")]
for r, lab, v, fmt, note in srows:
    S[f"A{r}"] = lab; S[f"B{r}"] = v; S[f"C{r}"] = note; S[f"C{r}"].font = GREY
    inp(S[f"B{r}"], fmt)
S["A11"] = "Meal choices (up to 6)"; S["A11"].font = BOLD
for i, m in enumerate(["Beef", "Salmon", "Vegetarian", "Vegan", "Children's meal", ""]):
    r = 12 + i
    S[f"A{r}"] = f"Meal {i + 1}"
    if m:
        S[f"B{r}"] = m
    inp(S[f"B{r}"])
NCAT = 20
CAT1, CAT2 = 22, 21 + NCAT
S["A21"] = f"Budget categories (up to {NCAT}; rename them or add your own)"; S["A21"].font = BOLD
for i in range(NCAT):
    r = CAT1 + i
    S[f"A{r}"] = f"Category {i + 1}"
    if i < len(CATS):
        S[f"B{r}"] = CATS[i]
    inp(S[f"B{r}"])
S["C22"] = "Renaming a category here doesn't change Budget lines that already use the old name: they turn pink until you re-pick it."
S["C22"].font = GREY; S["C22"].alignment = Alignment(wrap_text=True, vertical="top"); S.merge_cells("C22:C25")
# hidden trimmed copies (F) and exact-duplicate counts (G) for meals and categories
for r in list(range(12, 18)) + list(range(CAT1, CAT2 + 1)):
    S[f"F{r}"] = f'=IF(ISERROR(B{r}),"",TRIM(B{r}&""))'
    a, b = (12, 17) if r <= 17 else (CAT1, CAT2)
    S[f"G{r}"] = f'=IF(F{r}="",0,SUMPRODUCT(--($F${a}:$F${b}=F{r})))'
S["F11"] = "trimmed (hidden)"; S["G11"] = "count (hidden)"
S["A19"] = "CHECKS"; S["A19"].font = BOLD
S["B19"] = "=" + chain([
    (f"SUMPRODUCT(--ISERROR(B4:B17))+SUMPRODUCT(--ISERROR(B{CAT1}:B{CAT2}))>0", '"ERROR VALUE: RETYPE IT"'),
    (date_bad("B5"), '"WEDDING DATE: A DATE OR EMPTY"'),
    (num_bad("B6"), '"BUDGET: AN AMOUNT, 0 OR MORE, OR EMPTY"'),
    (date_bad("B7"), '"TODAY: A DATE OR EMPTY"'),
    ('OR(NOT(ISNUMBER(B8)),N(B8)<0,N(B8)>365)', '"DUE SOON: DAYS FROM 0 TO 365"'),
    ('OR(NOT(ISNUMBER(B9)),N(B9)<1,N(B9)>100,N(B9)<>INT(N(B9)))', '"SEATS PER TABLE: A WHOLE NUMBER FROM 1 TO 100"'),
    ('MAX(G12:G17)>1', '"MEAL CHOICES: EACH NAME ONCE"'),
    (f'MAX(G{CAT1}:G{CAT2})>1', '"CATEGORIES: EACH NAME ONCE"'),
    (f'COUNTIF(F{CAT1}:F{CAT2},"?*")=0', '"CATEGORIES: TYPE AT LEAST ONE"'),
], '"All OK"')
S["B19"].font = BOLD
S.conditional_formatting.add("B19", FormulaRule(formula=['$B$19<>"All OK"'], fill=PINK))
# hidden working values
S["E3"] = "Used (hidden)"
S["E4"] = '=IF(B19="All OK",1,0)'                                                     # settings ok
S["E5"] = '=IF(E10=1,INT(B5),0)'                                                      # wedding date (0 = not set)
S["E6"] = '=IF(AND(E4=1,ISNUMBER(B6)),1,0)'                                           # budget set
S["E7"] = '=IF(E4=1,IF(ISNUMBER(B7),INT(B7),TODAY()),TODAY())'                        # today
S["E8"] = '=IF(E4=1,N(B8),30)'
S["E9"] = '=IF(E4=1,N(B9),10)'
S["E10"] = '=IF(AND(E4=1,ISNUMBER(B5)),1,0)'                                          # wedding date set
for c in ("E5", "E7"):
    S[c].number_format = DATE
for col in "EFG":
    S.column_dimensions[col].hidden = True
dvd = DataValidation(type="date", operator="between", formula1="36526", formula2="73051", allow_blank=True,
                     showErrorMessage=True, errorTitle="Date", error="Type a date.")
S.add_data_validation(dvd); dvd.add("B5"); dvd.add("B7")
S.print_area = f"A1:C{CAT2}"; S.page_setup.paperSize = 9
protect(S)
SOK, WD, TD, SOON, SEATS, HASWD, HASB = ("Settings!$E$4", "Settings!$E$5", "Settings!$E$7", "Settings!$E$8", "Settings!$E$9",
                                        "Settings!$E$10", "Settings!$E$6")
MEALS = "Settings!$B$12:$B$17"
MEALT = "Settings!$F$12:$F$17"
CATRNG = f"Settings!$B${CAT1}:$B${CAT2}"
CATT = f"Settings!$F${CAT1}:$F${CAT2}"
idx_const = lambda n: "{" + ";".join(str(i) for i in range(1, n + 1)) + "}"

# Budget
B = wb.create_sheet("Budget")
B["A1"] = "Budget and payments"; B["A1"].font = H1
B["A2"] = "Final price empty = the estimate is used. 'Paid so far' includes deposits. Next payment due: the date of the next payment (empty once it's all paid)."
B["A2"].font = GREY
header(B, 5, ["Category", "What / supplier", "Estimate £", "Final price £", "Paid so far £", "Next payment due", "Notes",
              "Cost used £", "Still to pay £", "Status"], [20, 30, 12, 12, 12, 13, 24, 12, 12, 40])
bh = ["any", "moved", "check", "ok", "cost", "paid", "left", "cat", "overdue", "soon", "due"]
Bh = {h: CL_(12 + i) for i, h in enumerate(bh)}
for h, col in Bh.items():
    B[f"{col}5"] = "h: " + h; B[f"{col}5"].font = GREY
for r in range(B1_, B2_ + 1):
    g = {h: f"{c}{r}" for h, c in Bh.items()}
    B[g["any"]] = f'=IFERROR(IF(SUMPRODUCT(LEN(TRIM(A{r}:G{r})))>0,1,0),1)'
    B[g["moved"]] = moved(r, "ABCDEFG")
    B[g["check"]] = "=" + chain([
        (f"SUMPRODUCT(--ISERROR(A{r}:G{r}))>0", '"ERROR VALUE IN ROW: RETYPE IT"'),
        (f'{g["moved"]}<>0', '"ROW WAS CUT OR DRAGGED: UNDO IT (CTRL+Z)"'),
        (f'{g["any"]}=0', '""'),
        (f'{SOK}=0', '"FIX SETTINGS FIRST"'),
        (f'IF({blank(f"A{r}")},TRUE,SUMPRODUCT(--({CATT}=TRIM(A{r}&"")))=0)', '"CHOOSE A CATEGORY FROM THE LIST"'),
        (f'AND({blank(f"C{r}")},{blank(f"D{r}")})', '"TYPE AN ESTIMATE OR A FINAL PRICE"'),
        (f'OR({num_bad(f"C{r}")},{num_bad(f"D{r}")},{num_bad(f"E{r}")})', '"AMOUNTS: NUMBERS, 0 OR MORE"'),
        (date_bad(f"F{r}"), '"NEXT PAYMENT DUE: A DATE OR EMPTY"'),
    ], '"OK"')
    B[g["ok"]] = f'=IF({g["check"]}="OK",1,0)'
    B[g["cost"]] = f'=IF({g["ok"]}=0,0,ROUND(IF({blank(f"D{r}")},N(C{r}),N(D{r})),2))'
    B[g["paid"]] = f'=IF({g["ok"]}=0,0,ROUND(N(E{r}),2))'
    B[g["left"]] = f'=IF({g["ok"]}=0,0,MAX(0,{g["cost"]}-{g["paid"]}))'
    B[g["cat"]] = f'=IF({g["ok"]}=0,"",INDEX({CATT},SUMPRODUCT(({CATT}=TRIM(A{r}&""))*{idx_const(NCAT)})))'
    B[g["due"]] = f'=IF({g["ok"]}=0,0,IF(AND(ISNUMBER(F{r}),{g["left"]}>0),INT(F{r}),0))'
    B[g["overdue"]] = f'=IF(AND({g["due"]}>0,{g["due"]}<{TD}),1,0)'
    B[g["soon"]] = f'=IF(AND({g["due"]}>0,{g["due"]}>={TD},{g["due"]}<={TD}+{SOON}),1,0)'
    B[f"H{r}"] = f'=IF({g["ok"]}=0,"",{g["cost"]})'
    B[f"I{r}"] = f'=IF({g["ok"]}=0,"",{g["left"]})'
    B[f"J{r}"] = (f'=IF({g["ok"]}=0,{g["check"]},IF({g["paid"]}>{g["cost"]}+0.004,"Paid £"&TEXT({g["paid"]}-{g["cost"]},"#,##0.00")&" more than the price: check it",'
                  f'IF({g["cost"]}=0,"No cost",IF({g["left"]}=0,"Paid in full",IF({g["overdue"]}=1,"OVERDUE: was due "&TEXT({g["due"]},"dd/mm/yyyy"),'
                  f'IF({g["soon"]}=1,"Due soon: "&TEXT({g["due"]},"dd/mm/yyyy"),IF({g["due"]}=0,"Add the next payment date",'
                  f'"Next payment "&TEXT({g["due"]},"dd/mm/yyyy"))))))))')
    for col in "ABCDEFG":
        inp(B[f"{col}{r}"])
    for col in "CDE":
        B[f"{col}{r}"].number_format = GBP
    B[f"F{r}"].number_format = DATE
    for col in "HIJ":
        outc(B[f"{col}{r}"], GBP if col != "J" else None)
    B[f"J{r}"].font = SMALLF
    for col in Bh.values():
        B[f"{col}{r}"].font = GREY
B.column_dimensions.group(Bh["any"], Bh["due"], hidden=True)
B.freeze_panes = "C6"
rngJ = f"A{B1_}:J{B2_}"
B.conditional_formatting.add(rngJ, FormulaRule(formula=[f'OR(LEFT($J{B1_},7)="OVERDUE",AND($J{B1_}<>"",EXACT(UPPER($J{B1_}),$J{B1_})))'], fill=PINK))
B.conditional_formatting.add(rngJ, FormulaRule(formula=[f'OR(LEFT($J{B1_},8)="Due soon",LEFT($J{B1_},4)="Paid ",$J{B1_}="Add the next payment date")'], fill=AMBER))
B.conditional_formatting.add(f"J{B1_}:J{B2_}", FormulaRule(formula=[f'OR($J{B1_}="Paid in full",$J{B1_}="No cost")'], fill=GREEN))
dvc = DataValidation(type="list", formula1=CATRNG, allow_blank=True, showErrorMessage=True, errorTitle="Category", error="Choose a category from the list.")
B.add_data_validation(dvc); dvc.add(f"A{B1_}:A{B2_}")
dvn = DataValidation(type="decimal", operator="between", formula1="0", formula2="10000000", allow_blank=True, showErrorMessage=True, errorTitle="Amount", error="An amount, 0 or more.")
B.add_data_validation(dvn); dvn.add(f"C{B1_}:E{B2_}")
dvdb = DataValidation(type="date", operator="between", formula1="36526", formula2="73051", allow_blank=True, showErrorMessage=True, errorTitle="Date", error="Type a date.")
B.add_data_validation(dvdb); dvdb.add(f"F{B1_}:F{B2_}")
budget_ex = [
    ("Venue", "Hall + grounds hire (deposit paid)", 6500, 6200, 1500, D(2027, 3, 1)),
    ("Ceremony & legal", "Notice of marriage (both) + registrar", 600, None, 0, D(2027, 6, 1)),
    ("Food", "Caterer: 80 day guests + evening buffet", 4800, None, 500, D(2027, 8, 4)),
    ("Drinks", "Welcome drink, wine, toast", 1400, None, 0, None),
    ("Outfits", "Dress + alterations", 1500, 1350, 1350, None),
    ("Outfits", "Suits (hire x 4)", 600, None, 0, D(2027, 7, 1)),
    ("Hair & make-up", "Morning of, 4 people", 450, None, 100, D(2027, 9, 4)),
    ("Photos & video", "Photographer, full day", 1600, 1750, 350, D(2027, 8, 1)),
    ("Flowers & decor", "Bouquets, buttonholes, table flowers", 900, None, 0, None),
    ("Music & entertainment", "Evening DJ", 650, 650, 150, D(2026, 12, 1)),
    ("Cake", "3-tier cake", 400, None, 0, None),
    ("Stationery", "Save the dates + invitations", 300, 265, 265, None),
    ("Rings", "Two bands", 900, None, 0, None),
    ("Transport", "Car to ceremony", 350, None, 0, None),
]
for i, (a, b_, c_, d_, e_, f_) in enumerate(budget_ex):
    r = B1_ + i
    B[f"A{r}"] = a; B[f"B{r}"] = b_; B[f"C{r}"] = c_; B[f"E{r}"] = e_
    if d_ is not None:
        B[f"D{r}"] = d_
    if f_:
        B[f"F{r}"] = f_
finish(B, f"A1:J{B2_}", rows="5:5")
B.auto_filter.ref = f"A5:J{B2_}"; B.protection.autoFilter = False

# Guests
Gs = wb.create_sheet("Guests")
Gs["A1"] = "Guest list and RSVPs"; Gs["A1"].font = H1
Gs["A2"] = "Invited to: Day (ceremony + meal + evening) or Evening. RSVP: Yes, No, or empty while you wait. Meal: from Settings. Gift and thank-you sent: for after the day. Table: a number from 1 to 30."
Gs["A2"].font = GREY
header(Gs, 5, ["Name", "Side / group", "Invited to", "RSVP", "Meal", "Dietary needs / allergies", "Table", "Notes", "Address", "Gift",
              "Thank-you sent (date)", "Status"], [26, 16, 11, 9, 16, 26, 7, 22, 30, 18, 12, 34])
gh = ["any", "moved", "check", "ok", "day", "eve", "yes", "no", "wait", "meal", "tbl", "diet", "tothank"]
Gh = {h: CL_(14 + i) for i, h in enumerate(gh)}
for h, col in Gh.items():
    Gs[f"{col}5"] = "h: " + h; Gs[f"{col}5"].font = GREY
for r in range(G1, G2 + 1):
    g = {h: f"{c}{r}" for h, c in Gh.items()}
    Gs[g["any"]] = f'=IFERROR(IF(SUMPRODUCT(LEN(TRIM(A{r}:K{r})))>0,1,0),1)'
    Gs[g["moved"]] = moved(r, "ABCDEFGHIJK")
    Gs[g["check"]] = "=" + chain([
        (f"SUMPRODUCT(--ISERROR(A{r}:K{r}))>0", '"ERROR VALUE IN ROW: RETYPE IT"'),
        (f'{g["moved"]}<>0', '"ROW WAS CUT OR DRAGGED: UNDO IT (CTRL+Z)"'),
        (f'{g["any"]}=0', '""'),
        (f'{SOK}=0', '"FIX SETTINGS FIRST"'),
        (blank(f"A{r}"), '"TYPE A NAME"'),
        (f'ISNA(MATCH(TRIM(C{r}&""),{{"Day","Evening"}},0))', '"INVITED TO: DAY OR EVENING"'),
        (f'AND(NOT({blank(f"D{r}")}),ISNA(MATCH(TRIM(D{r}&""),{{"Yes","No"}},0)))', '"RSVP: YES, NO OR EMPTY"'),
        (f'IF({blank(f"E{r}")},FALSE,SUMPRODUCT(--({MEALT}=TRIM(E{r}&"")))=0)', '"MEAL: ONE OF THE CHOICES IN SETTINGS"'),
        (f'AND(NOT({blank(f"G{r}")}),OR(NOT(ISNUMBER(G{r})),N(G{r})<1,N(G{r})>{NT},N(G{r})<>INT(N(G{r}))))', f'"TABLE: A WHOLE NUMBER FROM 1 TO {NT}"'),
        (date_bad(f"K{r}"), '"THANK-YOU SENT: A DATE OR EMPTY"'),
    ], '"OK"')
    Gs[g["ok"]] = f'=IF({g["check"]}="OK",1,0)'
    Gs[g["day"]] = f'=IF({g["ok"]}=0,0,IF(TRIM(C{r}&"")="Day",1,0))'
    Gs[g["eve"]] = f'=IF({g["ok"]}=0,0,1-{g["day"]})'
    Gs[g["yes"]] = f'=IF({g["ok"]}=0,0,IF(TRIM(D{r}&"")="Yes",1,0))'
    Gs[g["no"]] = f'=IF({g["ok"]}=0,0,IF(TRIM(D{r}&"")="No",1,0))'
    Gs[g["wait"]] = f'=IF({g["ok"]}=0,0,1-{g["yes"]}-{g["no"]})'
    Gs[g["meal"]] = f'=IF({g["ok"]}=0,0,IF(OR({g["day"]}=0,{g["no"]}=1,{blank(f"E{r}")}),0,SUMPRODUCT(({MEALT}=TRIM(E{r}&""))*{idx_const(6)})))'
    Gs[g["tbl"]] = f'=IF({g["ok"]}=0,0,IF(OR({g["no"]}=1,{blank(f"G{r}")}),0,N(G{r})))'
    Gs[g["diet"]] = f'=IF({g["ok"]}=0,0,IF({g["no"]}=1,0,IF({blank(f"F{r}")},0,1)))'
    Gs[g["tothank"]] = f'=IF({g["ok"]}=0,0,IF({blank(f"J{r}")},0,IF(ISNUMBER(K{r}),0,1)))'
    Gs[f"L{r}"] = (f'=IF({g["ok"]}=0,{g["check"]},IF({g["no"]}=1,"Not coming",IF({g["yes"]}=1,"Coming: "&IF({g["day"]}=1,"day","evening"),'
                   f'"Waiting for RSVP"))&IF(AND({g["day"]}=1,{g["no"]}=0,{blank(f"E{r}")}),", no meal chosen yet","")&IF({g["tothank"]}=1,", thank-you to send",""))')
    for col in "ABCDEFGHIJK":
        inp(Gs[f"{col}{r}"])
    Gs[f"K{r}"].number_format = DATE
    outc(Gs[f"L{r}"]); Gs[f"L{r}"].font = SMALLF
    for col in Gh.values():
        Gs[f"{col}{r}"].font = GREY
Gs.column_dimensions.group(Gh["any"], Gh["tothank"], hidden=True)
Gs.freeze_panes = "B6"
Gs.conditional_formatting.add(f"L{G1}:L{G2}", FormulaRule(formula=[f'AND($L{G1}<>"",EXACT(UPPER($L{G1}),$L{G1}))'], fill=PINK))
Gs.conditional_formatting.add(f"L{G1}:L{G2}", FormulaRule(formula=[f'LEFT($L{G1},6)="Coming"'], fill=GREEN))
dvty = DataValidation(type="date", operator="between", formula1="36526", formula2="73051", allow_blank=True, showErrorMessage=True, errorTitle="Date", error="Type the date you sent it.")
Gs.add_data_validation(dvty); dvty.add(f"K{G1}:K{G2}")
for rng, lst in ((f"C{G1}:C{G2}", '"Day,Evening"'), (f"D{G1}:D{G2}", '"Yes,No"')):
    dv = DataValidation(type="list", formula1=lst, allow_blank=True, showErrorMessage=True, errorTitle="Choose", error="Choose from the list.")
    Gs.add_data_validation(dv); dv.add(rng)
dvm = DataValidation(type="list", formula1=MEALS, allow_blank=True, showErrorMessage=True, errorTitle="Meal", error="Choose a meal from Settings.")
Gs.add_data_validation(dvm); dvm.add(f"E{G1}:E{G2}")
dvt = DataValidation(type="whole", operator="between", formula1="1", formula2=str(NT), allow_blank=True, showErrorMessage=True, errorTitle="Table", error=f"A table number from 1 to {NT}.")
Gs.add_data_validation(dvt); dvt.add(f"G{G1}:G{G2}")
first = ["Olivia", "Harry", "Amelia", "George", "Isla", "Noah", "Ava", "Leo", "Mia", "Oscar", "Freya", "Arthur", "Lily", "Theo",
         "Grace", "Jack", "Ella", "Charlie", "Rosie", "Alfie", "Evie", "Henry", "Poppy", "Archie", "Ruby", "Finley", "Sophie", "Jacob"]
last = ["Smith", "Jones", "Williams", "Brown", "Evans", "Wilson", "Khan", "Patel", "Roberts", "Walker", "Wright", "Hughes",
        "Hall", "Green", "Clarke", "Lewis", "Wood", "Harris", "Martin", "Jackson"]
import random as _r
rng_ = _r.Random(41)
guests = []
for i in range(56):
    nm = f"{first[i % len(first)]} {last[(i * 7) % len(last)]}"
    side = "Alex's family" if i < 18 else ("Jordan's family" if i < 34 else ("Friends" if i < 48 else "Work"))
    inv = "Day" if i < 44 else "Evening"
    rsvp = "Yes" if i % 5 in (0, 1, 2) else ("No" if i % 9 == 4 else None)
    meal = None
    if inv == "Day" and rsvp == "Yes":
        meal = ["Beef", "Salmon", "Vegetarian", "Beef", "Vegan", "Salmon"][i % 6] if i % 11 != 3 else None
    if i in (6, 7):
        meal = "Children's meal"
    diet = {2: "Nut allergy", 9: "Gluten free", 20: "No pork"}.get(i)
    tbl = (i // 8) + 1 if inv == "Day" and rsvp == "Yes" else None
    guests.append((nm, side, inv, rsvp, meal, diet, tbl))
for i, row in enumerate(guests):
    r = G1 + i
    for j, v in enumerate(row):
        if v is not None:
            Gs.cell(row=r, column=1 + j).value = v
finish(Gs, f"A1:L{G2}", rows="5:5")
Gs.auto_filter.ref = f"A5:L{G2}"; Gs.protection.autoFilter = False

# Tables
Tb = wb.create_sheet("Tables")
Tb["A1"] = "Tables"; Tb["A1"].font = H1
Tb["A2"] = '="Guests on each table (people who said No aren\'t counted). Seats empty = "&' + SEATS + '&" from Settings. Name a table if you like."'
Tb["A2"].font = GREY
header(Tb, 4, ["Table", "Name (optional)", "Seats (empty = Settings)", "Guests", "Seats left", "Status"], [8, 22, 12, 10, 11, 34])
Tb["H4"] = "h: bad"; Tb["H4"].font = GREY
T1, T2 = 5, 4 + NT
for t in range(1, NT + 1):
    r = 4 + t
    Tb[f"A{r}"] = t
    Tb[f"H{r}"] = (f'=IFERROR(IF(ISERROR(C{r}),1,IF({blank(f"C{r}")},0,IF(NOT(ISNUMBER(C{r})),1,'
                   f'IF(OR(C{r}<1,C{r}>100,C{r}<>INT(C{r})),1,0)))),1)')
    Tb[f"I{r}"] = f'=IF(H{r}=1,{SEATS},IF({blank(f"C{r}")},{SEATS},N(C{r})))'
    Tb[f"D{r}"] = f"=COUNTIF(Guests!${Gh['tbl']}${G1}:${Gh['tbl']}${G2},{t})"
    Tb[f"E{r}"] = f'=IF(OR(H{r}=1,D{r}=0),"",I{r}-D{r})'
    Tb[f"F{r}"] = (f'=IF(H{r}=1,"SEATS: A WHOLE NUMBER FROM 1 TO 100, OR EMPTY",IF(D{r}=0,"",IF(D{r}>I{r},"OVER BY "&(D{r}-I{r}),'
                   f'IF(D{r}=I{r},"Full",""))))')
    for col in "ABCDEF":
        Tb[f"{col}{r}"].border = BOX
    inp(Tb[f"B{r}"]); inp(Tb[f"C{r}"], "0")
    for col in "DEF":
        Tb[f"{col}{r}"].fill = OUTFILL
    Tb[f"H{r}"].font = GREY; Tb[f"I{r}"].font = GREY
Tb.column_dimensions["H"].hidden = True; Tb.column_dimensions["I"].hidden = True
Tb[f"A{5 + NT}"] = "Seated"; Tb[f"A{5 + NT}"].font = BOLD
Tb[f"D{5 + NT}"] = f"=SUM(D5:D{4 + NT})"; Tb[f"D{5 + NT}"].font = BOLD
Tb[f"A{6 + NT}"] = "Coming to the day without a table yet"; Tb[f"A{6 + NT}"].font = NORM
Tb[f"D{6 + NT}"] = (f"=SUMPRODUCT(Guests!${Gh['day']}${G1}:${Gh['day']}${G2},Guests!${Gh['yes']}${G1}:${Gh['yes']}${G2},"
                    f"--(Guests!${Gh['tbl']}${G1}:${Gh['tbl']}${G2}=0))")
Tb.conditional_formatting.add(f"F5:F{4 + NT}", FormulaRule(formula=['OR(LEFT($F5,4)="OVER",LEFT($F5,5)="SEATS")'], fill=PINK))
dvs = DataValidation(type="whole", operator="between", formula1="1", formula2="100", allow_blank=True, showErrorMessage=True,
                     errorTitle="Seats", error="A whole number from 1 to 100, or empty to use Settings.")
Tb.add_data_validation(dvs); dvs.add(f"C5:C{4 + NT}")
finish(Tb, f"A1:F{6 + NT}", orient="portrait")

# Checklist
C = wb.create_sheet("Checklist")
C["A1"] = "Checklist"; C["A1"].font = H1
C["A2"] = "'Do by' is counted back from the wedding date. Type the date you did each job in 'Done' (any date counts as done). Change 'Weeks before' to move a job; add your own below."
C["A2"].font = GREY
header(C, 5, ["Job", "Weeks before", "Done (date)", "Notes", "Do by", "Status"], [52, 10, 12, 26, 12, 34])
ch = ["any", "moved", "check", "ok", "dueby", "done", "overdue", "soon"]
Ch = {h: CL_(8 + i) for i, h in enumerate(ch)}
for h, col in Ch.items():
    C[f"{col}5"] = "h: " + h; C[f"{col}5"].font = GREY
for r in range(K1, K2 + 1):
    g = {h: f"{c}{r}" for h, c in Ch.items()}
    C[g["any"]] = f'=IFERROR(IF(SUMPRODUCT(LEN(TRIM(A{r}:D{r})))>0,1,0),1)'
    C[g["moved"]] = moved(r, "ABCD")
    C[g["check"]] = "=" + chain([
        (f"SUMPRODUCT(--ISERROR(A{r}:D{r}))>0", '"ERROR VALUE IN ROW: RETYPE IT"'),
        (f'{g["moved"]}<>0', '"ROW WAS CUT OR DRAGGED: UNDO IT (CTRL+Z)"'),
        (f'{g["any"]}=0', '""'),
        (f'{SOK}=0', '"FIX SETTINGS FIRST"'),
        (blank(f"A{r}"), '"TYPE THE JOB"'),
        (f'OR({blank(f"B{r}")},NOT(ISNUMBER(B{r})),N(B{r})<-52,N(B{r})>156)', '"WEEKS BEFORE: A NUMBER (-52 TO 156)"'),
        (date_bad(f"C{r}"), '"DONE: A DATE OR EMPTY"'),
    ], '"OK"')
    C[g["ok"]] = f'=IF({g["check"]}="OK",1,0)'
    C[g["dueby"]] = f'=IF({g["ok"]}=0,0,IF({HASWD}=0,0,{WD}-ROUND(N(B{r})*7,0)))'
    C[g["done"]] = f'=IF({g["ok"]}=0,0,IF(ISNUMBER(C{r}),1,0))'
    C[g["overdue"]] = f'=IF(AND({g["ok"]}=1,{g["done"]}=0,{HASWD}=1,{g["dueby"]}<{TD}),1,0)'
    C[g["soon"]] = f'=IF(AND({g["ok"]}=1,{g["done"]}=0,{HASWD}=1,{g["dueby"]}>={TD},{g["dueby"]}<={TD}+{SOON}),1,0)'
    C[f"E{r}"] = f'=IF(OR({g["ok"]}=0,{HASWD}=0),"",{g["dueby"]})'
    C[f"F{r}"] = (f'=IF({g["ok"]}=0,{g["check"]},IF({g["done"]}=1,"Done",IF({HASWD}=0,"Do-by date: add the wedding date in Settings",IF({g["overdue"]}=1,"OVERDUE by "&({TD}-{g["dueby"]})&" day(s)",'
                  f'IF({g["soon"]}=1,"Due soon: in "&({g["dueby"]}-{TD})&" day(s)","")))))')
    for col in "ABCD":
        inp(C[f"{col}{r}"])
    C[f"B{r}"].number_format = "General"; C[f"C{r}"].number_format = DATE
    outc(C[f"E{r}"], DATE); outc(C[f"F{r}"]); C[f"F{r}"].font = SMALLF
    for col in Ch.values():
        C[f"{col}{r}"].font = GREY
C.column_dimensions.group(Ch["any"], Ch["soon"], hidden=True)
C.freeze_panes = "B6"
rngC = f"A{K1}:F{K2}"
C.conditional_formatting.add(rngC, FormulaRule(formula=[f'OR(LEFT($F{K1},7)="OVERDUE",AND($F{K1}<>"",EXACT(UPPER($F{K1}),$F{K1})))'], fill=PINK))
C.conditional_formatting.add(rngC, FormulaRule(formula=[f'LEFT($F{K1},8)="Due soon"'], fill=AMBER))
C.conditional_formatting.add(f"F{K1}:F{K2}", FormulaRule(formula=[f'$F{K1}="Done"'], fill=GREEN))
dvcd = DataValidation(type="date", operator="between", formula1="36526", formula2="73051", allow_blank=True, showErrorMessage=True, errorTitle="Date", error="Type the date you did it.")
C.add_data_validation(dvcd); dvcd.add(f"C{K1}:C{K2}")
tasks = [
    ("Agree a total budget and who's paying for what", 60, D(2026, 9, 20)),
    ("Draft the guest list (day and evening)", 58, D(2026, 10, 2)),
    ("Choose a date and book the venue", 56, D(2026, 10, 14)),
    ("Book the registrar or officiant for the ceremony", 52, D(2026, 11, 2)),
    ("Get wedding insurance (optional; read what it covers)", 52, None),
    ("Book the photographer and/or videographer", 50, D(2026, 11, 20)),
    ("Book the caterer (if the venue doesn't do food)", 48, None),
    ("Book the band or DJ", 45, D(2026, 11, 28)),
    ("Send save-the-dates", 40, None),
    ("Choose the dress / outfits", 40, None),
    ("Book hair and make-up (with a trial date)", 36, None),
    ("Book the florist", 32, None),
    ("Book transport", 28, None),
    ("Order the cake", 26, None),
    ("Plan the honeymoon; check passports are valid", 26, None),
    ("Order the rings", 20, None),
    ("Book the suit hire / buy suits", 18, None),
    ("Send invitations (with an RSVP date)", 14, None),
    ("Book and give notice of marriage at your local register office (England & Wales: at least 29 days before; check gov.uk)", 14, None),
    ("Plan the ceremony: readings, music, vows", 10, None),
    ("Dress fittings", 8, None),
    ("Chase RSVPs that haven't come back", 6, None),
    ("Send final numbers and dietary needs to the caterer (filter the Guests tab)", 4, None),
    ("Do the table plan", 4, None),
    ("Pay the final balances (check each supplier's deadline)", 4, None),
    ("Confirm timings with every supplier", 2, None),
    ("Write the speeches", 2, None),
    ("Pack for the honeymoon", 1, None),
    ("Give the rings to the best person / ring bearer", 0.3, None),
    ("Return hired suits", -1, None),
    ("Send thank-you cards", -6, None),
]
for i, (t, w, done) in enumerate(tasks):
    r = K1 + i
    C[f"A{r}"] = t; C[f"B{r}"] = w
    if done:
        C[f"C{r}"] = done
finish(C, f"A1:F{K2}", rows="5:5")
C.auto_filter.ref = f"A5:F{K2}"; C.protection.autoFilter = False

# Dashboard
Db = wb.create_sheet("Dashboard", 1)
Db["A1"] = '="Wedding dashboard"&IF(ISERROR(Settings!B4),"",IF(TRIM(Settings!B4&"")="",""," - "&TRIM(Settings!B4&"")))'
Db["A1"].font = H1
Db["A3"] = (f'=IF({SOK}=0,"FIX SETTINGS FIRST: "&Settings!B19,IF({HASWD}=0,"Add your wedding date in Settings to see the countdown",'
            f'IF({WD}<{TD},"The wedding date has passed ("&TEXT({WD},"dd/mm/yyyy")&")",'
            f'IF({WD}={TD},"It\'s the big day!",({WD}-{TD})&" days to go ("&TEXT({WD},"dddd d mmmm yyyy")&")"))))')
Db["A3"].font = BIGF
Db["A4"] = (f'=IF(AND({SOK}=1,ISNUMBER(Settings!B7)),"Note: \'today\' is fixed at "&TEXT({TD},"dd/mm/yyyy")&" in Settings. '
            f'Clear it there to use your computer\'s date.","")')
Db["A4"].font = Font(name=F, bold=True, color="9C5700")
for col, w in zip("ABCDEFGHIJ", [40, 15, 3, 34, 14, 3, 22, 10, 10, 10]):
    Db.column_dimensions[col].width = w
def tile(r, col, lab, f_, fmt=GBP):
    Db[f"{col}{r}"] = lab
    v = Db.cell(row=r, column=ord(col) - 63, value=f_)
    v.number_format = fmt; v.fill = OUTFILL; v.border = BOX; v.font = BOLD
bl = lambda h: f"Budget!${Bh[h]}${B1_}:${Bh[h]}${B2_}"
gl = lambda h: f"Guests!${Gh[h]}${G1}:${Gh[h]}${G2}"
cl = lambda h: f"Checklist!${Ch[h]}${K1}:${Ch[h]}${K2}"
Db["A5"] = "MONEY"; Db["A5"].font = BOLD
tile(6, "A", "Total budget", f'=IF({HASB}=1,N(Settings!B6),"Not set")')
tile(7, "A", "Planned cost (prices + estimates)", f"=SUM({bl('cost')})")
tile(8, "A", "Over (-) / under budget", f'=IF({HASB}=1,B6-B7,"Not set")')
tile(9, "A", "Paid so far", f"=SUM({bl('paid')})")
tile(10, "A", "Still to pay", f"=SUM({bl('left')})")
tile(11, "A", "Balance on lines with a payment overdue", f"=SUMPRODUCT({bl('overdue')},{bl('left')})")
tile(12, "A", "Balance on lines with a payment due soon", f"=SUMPRODUCT({bl('soon')},{bl('left')})")
tile(13, "A", "Earliest unpaid payment date", f'=IF(COUNTIF({bl("due")},">0")=0,"None",SMALL({bl("due")},COUNTIF({bl("due")},0)+1))', DATE)
for r in range(6, 14):
    Db[f"B{r}"].alignment = Alignment(horizontal="right")
Db["D5"] = "GUESTS"; Db["D5"].font = BOLD
gt = [("Invited to the day", f"=SUM({gl('day')})"), ("Invited to the evening only", f"=SUM({gl('eve')})"),
      ("Coming (day)", f"=SUMPRODUCT({gl('day')},{gl('yes')})"), ("Coming (evening only)", f"=SUMPRODUCT({gl('eve')},{gl('yes')})"),
      ("At the evening do (everyone coming)", f"=SUM({gl('yes')})"),
      ("Not coming", f"=SUM({gl('no')})"), ("Waiting for RSVP", f"=SUM({gl('wait')})"),
      ("Dietary needs to pass on", f"=SUM({gl('diet')})"), ("Day guests coming, no meal chosen", f"=SUMPRODUCT({gl('day')},{gl('yes')},--({gl('meal')}=0))"),
      ("Gifts with no thank-you sent yet", f"=SUM({gl('tothank')})")]
for i, (lab, f_) in enumerate(gt):
    r = 6 + i
    Db[f"D{r}"] = lab; Db[f"E{r}"] = f_; Db[f"E{r}"].fill = OUTFILL; Db[f"E{r}"].border = BOX; Db[f"E{r}"].font = BOLD; Db[f"E{r}"].number_format = "0"
Db["G5"] = "MEALS (day guests not saying No)"; Db["G5"].font = BOLD
for i in range(6):
    r = 6 + i
    Db[f"G{r}"] = f'=Settings!$F${12 + i}'
    Db[f"H{r}"] = f'=IF(G{r}="","",COUNTIF({gl("meal")},{i + 1}))'
    Db[f"H{r}"].fill = OUTFILL; Db[f"H{r}"].border = BOX; Db[f"H{r}"].number_format = "0"
Db["G12"] = "Evening-only guests' meals aren't counted."; Db["G12"].font = GREY
Db["D17"] = "CHECKLIST"; Db["D17"].font = BOLD
for i, (lab, f_) in enumerate([("Jobs done", f"=SUM({cl('done')})"), ("Jobs overdue", f"=SUM({cl('overdue')})"),
                               ("Due soon", f"=SUM({cl('soon')})"), ("Jobs not done yet", f"=SUM({cl('ok')})-SUM({cl('done')})")]):
    r = 18 + i
    Db[f"D{r}"] = lab; Db[f"E{r}"] = f_; Db[f"E{r}"].fill = OUTFILL; Db[f"E{r}"].border = BOX; Db[f"E{r}"].font = BOLD; Db[f"E{r}"].number_format = "0"
Db.conditional_formatting.add("B8", FormulaRule(formula=["AND(ISNUMBER($B$8),$B$8<-0.004)"], fill=PINK))
Db.conditional_formatting.add("B11", FormulaRule(formula=["$B$11>0.004"], fill=PINK))
Db.conditional_formatting.add("B12", FormulaRule(formula=["$B$12>0.004"], fill=AMBER))
Db.conditional_formatting.add("E19", FormulaRule(formula=["$E$19>0"], fill=PINK))
# category table for the chart
CT1, CT2 = 24, 23 + NCAT
Db["A22"] = "BY CATEGORY"; Db["A22"].font = BOLD
for j, h in enumerate(["Category", "Planned £", "Paid £", "Still to pay £"]):
    c = Db.cell(row=23, column=[1, 2, 4, 5][j], value=h); c.font = H2; c.fill = HFILL; c.border = BOX
for i in range(NCAT):
    r = CT1 + i
    Db[f"A{r}"] = f"=Settings!$F${CAT1 + i}"
    Db[f"B{r}"] = f'=IF(A{r}="","",SUMPRODUCT(({bl("cat")}=A{r})*{bl("cost")}))'
    Db[f"D{r}"] = f'=IF(A{r}="","",SUMPRODUCT(({bl("cat")}=A{r})*{bl("paid")}))'
    Db[f"E{r}"] = f'=IF(A{r}="","",SUMPRODUCT(({bl("cat")}=A{r})*{bl("left")}))'
    for col in "ABDE":
        Db[f"{col}{r}"].border = BOX
    for col in "BDE":
        Db[f"{col}{r}"].number_format = GBP; Db[f"{col}{r}"].fill = OUTFILL
ch_ = BarChart(); ch_.type = "bar"; ch_.grouping = "stacked"; ch_.overlap = 100; ch_.title = "Paid and still to pay, by category"
ch_.height = 12.5; ch_.width = 10; ch_.gapWidth = 40
ch_.add_data(Reference(Db, min_col=4, min_row=23, max_row=CT2), titles_from_data=True)
ch_.add_data(Reference(Db, min_col=5, min_row=23, max_row=CT2), titles_from_data=True)
ch_.set_categories(Reference(Db, min_col=1, min_row=CT1, max_row=CT2))
ch_.x_axis.scaling.orientation = "maxMin"; ch_.y_axis.numFmt = '£#,##0'; ch_.x_axis.tickLblSkip = 1
ch_.roundedCorners = False; ch_.legend.position = "b"; ch_.legend.overlay = False; ch_.title.overlay = False
ch_.x_axis.delete = False; ch_.y_axis.delete = False
Db.add_chart(ch_, "G22")
CK = CT2 + 3
Db[f"A{CK}"] = "CHECKS"; Db[f"A{CK}"].font = BOLD
def probs(sheet, hcol, a, b):
    rng = f"{sheet}!${hcol}${a}:${hcol}${b}"
    return f'SUMPRODUCT(({rng}<>"OK")*({rng}<>""))'
bp, gp, cp = probs("Budget", Bh["check"], B1_, B2_), probs("Guests", Gh["check"], G1, G2), probs("Checklist", Ch["check"], K1, K2)
overp = f'SUMPRODUCT(--({bl("paid")}-{bl("cost")}>0.004))'
tbad = f"SUM(Tables!$H$5:$H${4 + NT})"
Db[f"K{CK}"] = ('=IF(Settings!B19<>"All OK","Settings: "&Settings!B19&" ","")'
                f'&IF({bp}>0,{bp}&" Budget line(s) need fixing (pink). ","")'
                f'&IF({overp}>0,{overp}&" Budget line(s) paid more than the price (amber): check them. ","")'
                f'&IF({gp}>0,{gp}&" Guest line(s) need fixing (pink). ","")'
                f'&IF({cp}>0,{cp}&" Checklist line(s) need fixing (pink). ","")'
                f'&IF({tbad}>0,{tbad}&" Table line(s) need fixing (pink). ","")'
                f'&IF(OR(ROWS(Budget!$A$1:$A${B2_})<>{B2_},ROWS(Guests!$A$1:$A${G2})<>{G2},ROWS(Checklist!$A$1:$A${K2})<>{K2},ROWS(Tables!$A$1:$A${4 + NT})<>{4 + NT}),"Rows were inserted or deleted: undo it (Ctrl+Z). ","")'
                f'&IF(OR(COUNT({bl("any")})<>{B2_ - B1_ + 1},COUNT({gl("any")})<>{G2 - G1 + 1},COUNT({cl("any")})<>{K2 - K1 + 1},COUNT(Tables!$H$5:$H${4 + NT})<>{NT}),"A row has lost its formulas (cut or cleared): undo it or get a fresh copy. ","")'
                f'&IF(COUNTA(Budget!$A${B2_ + 1}:$G$1048576)+COUNTA(Guests!$A${G2 + 1}:$K$1048576)+COUNTA(Checklist!$A${K2 + 1}:$D$1048576)>0,"Something is typed below a table: it isn\'t counted. ","")'
                f'&IF(OR(ROUND(SUM(B{CT1}:B{CT2})-B7,2)<>0,ROUND(SUM(D{CT1}:D{CT2})-B9,2)<>0,ROUND(SUM(E{CT1}:E{CT2})-B10,2)<>0,'
                f'ROUND(SUM(Budget!$H${B1_}:$H${B2_})-B7,2)<>0,ROUND(SUM(Budget!$I${B1_}:$I${B2_})-B10,2)<>0,Tables!D{5 + NT}<>COUNTIF({gl("tbl")},">0")),'
                '"Totals don\'t add up (a worked-out cell was typed over?): undo it or get a fresh copy. ","")')
Db.merge_cells(f"B{CK}:J{CK + 1}")
Db[f"B{CK}"] = f'=IF(ISERROR(K{CK}),"A ROW WAS DELETED OR A FORMULA BROKE: UNDO IT (CTRL+Z) OR GET A FRESH COPY",IF(K{CK}="","All OK",TRIM(K{CK})))'
Db[f"B{CK}"].font = BOLD; Db[f"B{CK}"].border = BOX; Db[f"B{CK}"].alignment = Alignment(wrap_text=True, vertical="top")
Db.row_dimensions[CK].height = 30; Db.row_dimensions[CK + 1].height = 30
Db.conditional_formatting.add(f"B{CK}", FormulaRule(formula=[f'$B${CK}<>"All OK"'], fill=PINK))
Db[f"A{CK + 2}"] = "Only as good as what you type. Check every payment date and amount against your supplier contracts."
Db[f"A{CK + 2}"].font = GREY
Db.column_dimensions["K"].hidden = True; Db[f"K{CK}"].font = GREY
finish(Db, f"A1:J{CK + 2}")
Db.page_setup.fitToHeight = 1
print("Dashboard CHECKS at", CK)

order = ["Start Here", "Dashboard", "Budget", "Guests", "Tables", "Checklist", "Settings"]
wb._sheets = [wb[n] for n in order]
wb.active = 0
wb.save(OUT)
print("saved", OUT)
