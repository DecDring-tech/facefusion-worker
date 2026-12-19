"""Build product 26: Van & Yard Stock Tracker (UK roofers / trades).
Run: python3 build_stock.py -> Van-and-Yard-Stock-Tracker-UK.xlsx, then recalc with the xlsx skill's recalc.py."""
import datetime as dt
import os
import shutil
import zipfile
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Van-and-Yard-Stock-Tracker-UK.xlsx")
F = "Arial"
BLUE = Font(name=F, color="0000FF"); BOLD = Font(name=F, bold=True); NORM = Font(name=F)
H1 = Font(name=F, bold=True, size=16, color="1F3864"); H2 = Font(name=F, bold=True, color="FFFFFF")
GREY = Font(name=F, italic=True, color="595959", size=9); REDF = Font(name=F, bold=True, color="C00000")
SMALLF = Font(name=F, size=9)
HFILL = PatternFill("solid", fgColor="1F3864"); INFILL = PatternFill("solid", fgColor="FFF2CC")
OUTFILL = PatternFill("solid", fgColor="E2EFDA"); HELPFILL = PatternFill("solid", fgColor="EDEDED")
PINK = PatternFill("solid", fgColor="FFC7CE"); AMBER = PatternFill("solid", fgColor="FFE699")
thin = Side(style="thin", color="BFBFBF"); BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
GBP = '£#,##0.00;-£#,##0.00;-'; DATE = 'dd/mm/yyyy'; QTY = 'General'
D = dt.date
I1, I2 = 6, 205       # items (200)
M1, M2 = 6, 1005      # movements (1000)
NI = I2 - I1 + 1
NLIST = 40            # items in the reorder list
NMLIST = 20           # movement rows in the problem list
TODAY = "Settings!$B$6"
CATS = ["Tiles & slates", "Ridge & hip", "Battens & timber", "Membrane & felt", "Lead & flashings", "Fixings (nails, clips)",
        "Dry-fix & ventilation", "Flat roof materials", "Guttering & roofline", "Sealants & mortar", "Tools & consumables",
        "Safety & PPE", "Other"]
NCAT = 20             # category rows incl. spares
MTYPES = ["Stock count (set to this)", "Bought / delivered", "Used on job", "Returned from job", "Written off / damaged / lost"]
SIGN = {1: 0, 2: 1, 3: -1, 4: 1, 5: -1}


def key(x):
    """Upper-case, trimmed, non-breaking spaces made normal; blank for an error value."""
    return f'IF(ISERROR({x}),"",UPPER(TRIM(SUBSTITUTE({x}&"",CHAR(160)," "))))'


def chain(tests, final):
    out = final
    for t, m in reversed(tests):
        out = f"IF({t},{m},{out})"
    return out


wb = Workbook()
# ---------- Start Here ----------
s = wb.active; s.title = "Start Here"; s.column_dimensions["A"].width = 120
lines = [
    ("Van & Yard Stock Tracker (UK roofers and trades)", H1),
    ("Know what's in the van and the yard, what to reorder before the next job, what stock is worth, and what materials", NORM),
    ("each job used from stock.", NORM),
    ("", NORM),
    ("HOW TO USE", BOLD),
    ("1. 'Settings': your vans / yard / store names (once).", NORM),
    ("2. 'Items': one row per thing you keep: name, category, unit, where it's kept, the level to reorder at, your cost per unit, supplier.", NORM),
    ("3. 'Movements': one row each time stock changes:", NORM),
    ("   • Stock count (set to this): what you counted. Use it to start (your opening stock) and whenever you do a check;", NORM),
    ("     the count replaces what the sheet worked out. Rows on the same date count in the order you type them, so put the", NORM),
    ("     count where it happened: above that day's use if you counted first thing, below it if you counted at the end of the day.", NORM),
    ("   • Bought / delivered, Used on job, Returned from job, Written off / damaged / lost: always type the quantity as a plus number.", NORM),
    ("   'Item' must match a name on the Items tab (same spelling; extra spaces and capitals don't matter).", NORM),
    ("4. 'Dashboard': the reorder list, stock value, totals for any dates, and a job lookup for materials used from stock.", NORM),
    ("Use the empty rows on Items and Movements: don't insert rows above the first row (the Dashboard warns if you do).", NORM),
    ("To remove a row, select its yellow cells and press Delete. Don't type over the green cells.", NORM),
    ("If you rename a place, category or item, change it on Items and Movements too (Home > Find & Select > Replace).", NORM),
    ("Movements holds 1,000 rows (the Dashboard shows how many are used). When it's nearly full: save a copy as an archive,", NORM),
    ("do a full count, clear the old Movements rows, and type the counts as your new opening stock.", NORM),
    ("", NORM),
    ("COLOUR KEY", BOLD),
    ("Blue text on yellow = type here.   Green = worked out.   'Check' says OK or what's wrong; rows that are not OK are left out", NORM),
    ("of the stock figures until they're fixed. The example items and jobs are made up: replace them with your own.", NORM),
    ("", NORM),
    ("GOOD TO KNOW", BOLD),
    ("• Stock value, and the value of materials used, use today's cost per unit on the Items tab (not always what you paid).", NORM),
    ("  When a delivery costs a different amount, the Movements row tells you, so you can update it.", NORM),
    ("• The figures are always as at today. If your accountant wants stock at your year end, do a count on your year-end day and", NORM),
    ("  print or save the Dashboard that day. They decide the figure that goes in your accounts.", NORM),
    ("• The job lookup shows materials taken from stock only. Things bought straight to a job don't pass through stock unless you log them.", NORM),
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
Ls["A1"] = "Category"; Ls["B1"] = "Movement type"; Ls["A1"].font = BOLD; Ls["B1"].font = BOLD
Ls.column_dimensions["A"].width = 30; Ls.column_dimensions["B"].width = 32; Ls.column_dimensions["D"].width = 90
for i, v in enumerate(CATS, 2):
    Ls[f"A{i}"] = v
for i in range(len(CATS) + 2, NCAT + 2):
    Ls[f"A{i}"].fill = INFILL
for i, v in enumerate(MTYPES, 2):
    Ls[f"B{i}"] = v
Ls["C1"] = "h: key"; Ls["C1"].font = GREY
for i in range(2, NCAT + 2):
    Ls[f"C{i}"] = "=" + key(f"A{i}"); Ls[f"C{i}"].font = GREY
Ls.column_dimensions["C"].hidden = True
Ls["D1"] = "To add your own category, type it in an empty yellow row under the list (up to 20). Don't change the movement types."
Ls["D1"].font = GREY
CL = f"Lists!$A$2:$A${NCAT + 1}"; CK = f"Lists!$C$2:$C${NCAT + 1}"; TL = f"Lists!$B$2:$B${len(MTYPES) + 1}"

# ---------- Settings ----------
S = wb.create_sheet("Settings")
S.column_dimensions["A"].width = 40; S.column_dimensions["B"].width = 26; S.column_dimensions["C"].width = 70
S["A1"] = "Settings"; S["A1"].font = H1
for r, lab, val, fmt, note in ((4, "Business name (optional)", "Example Roofing", "@", ""),
                               (5, "Test date (normally leave blank)", None, DATE,
                                "Only for trying the file: a date here freezes 'today'. Clear it for real use.")):
    S[f"A{r}"] = lab; S[f"A{r}"].font = BOLD
    c = S[f"B{r}"]; c.value = val; c.font = BLUE; c.fill = INFILL; c.border = BOX; c.number_format = fmt
    S[f"C{r}"] = note; S[f"C{r}"].font = GREY
S["A6"] = "Today used"; S["A6"].font = BOLD
S["B6"] = '=IF(ISNUMBER(B5),INT(B5),TODAY())'; S["B6"].number_format = DATE; S["B6"].fill = OUTFILL; S["B6"].border = BOX
S["A8"] = "WHERE STOCK IS KEPT (up to 10)"; S["A8"].font = BOLD
L1, L2 = 9, 18
LOCS = ["Van 1", "Van 2", "Yard"]
for i, r in enumerate(range(L1, L2 + 1)):
    c = S[f"B{r}"]; c.font = BLUE; c.fill = INFILL; c.border = BOX
    if i < len(LOCS):
        c.value = LOCS[i]
    S[f"A{r}"] = f"Place {i + 1}"
    S[f"E{r}"] = "=" + key(f"B{r}"); S[f"E{r}"].font = GREY
    S[f"C{r}"] = f'=IF(ISERROR(B{r}),"ERROR VALUE: RETYPE IT",IF(E{r}="","",IF(SUMPRODUCT(--($E${L1}:$E${L2}=E{r}))>1,"SAME NAME TWICE","")))'
    S[f"C{r}"].font = REDF
LL = f"Settings!$B${L1}:$B${L2}"; LK = f"Settings!$E${L1}:$E${L2}"
S.column_dimensions["E"].hidden = True
S["D20"] = ('=IF(ISERROR(B5),"Test date: error value, clear it. ",IF(AND(B5<>"",OR(NOT(ISNUMBER(B5)),N(B5)<36526)),"Test date: type a date or leave blank. ",""))'
            f'&IF(COUNTIF(C{L1}:C{L2},"SAME*")>0,"Two places have the same name. ","")'
            f'&IF(COUNTIF(C{L1}:C{L2},"ERROR*")>0,"A place has an error value. ","")'
            f'&IF(SUMPRODUCT(--(E{L1}:E{L2}<>""))=0,"Type at least one place (e.g. Van 1). ","")')
S["D20"].font = GREY; S.column_dimensions["D"].hidden = True
S["A20"] = "CHECKS"; S["A20"].font = BOLD
S["B20"] = '=IF(D20="","All OK",TRIM(D20))'; S["B20"].font = BOLD; S["B20"].border = BOX
S.merge_cells("B20:C20"); S["B20"].alignment = Alignment(wrap_text=True, vertical="top"); S.row_dimensions[20].height = 30
S.conditional_formatting.add("B20", FormulaRule(formula=['$B$20<>"All OK"'], fill=PINK))
dv = DataValidation(type="date", operator="between", formula1="36526", formula2="73051", allow_blank=True,
                    showErrorMessage=True, errorTitle="Date", error="Type a date, or leave blank.")
S.add_data_validation(dv); dv.add("B5")
S.print_area = "A1:C20"

# ---------- Items ----------
It = wb.create_sheet("Items")
It["A1"] = "Items you keep in stock"; It["A1"].font = H1
It["A2"] = (f"One row per item (up to {NI}). Names must be different. 'Reorder at': when stock is at or below this, it goes on the "
            "Dashboard reorder list (leave blank for no reminder).")
It["A2"].font = GREY
ih = ["Item name", "Category (pick)", "Unit (each, box, roll…)", "Where kept (pick)", "Reorder at\n(qty)", "Cost per\nunit £",
      "Supplier", "Notes", "In stock", "Stock value £", "Status", "Check"]
for j, (h, w) in enumerate(zip(ih, [34, 22, 14, 14, 11, 11, 20, 20, 10, 13, 34, 30]), 1):
    c = It.cell(row=5, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
    c.alignment = Alignment(wrap_text=True, vertical="center"); It.column_dimensions[c.column_letter].width = w
It.row_dimensions[5].height = 32
for j, h in enumerate(["h: any", "h: name key", "h: last count key", "h: reorder key", "h: stock num", "h: place key",
                       "h: category key", "h: typed over", "h: fix key"], 13):
    It.cell(row=5, column=j, value=h).font = GREY
MV = "Movements!"
def mr(col):
    return f"{MV}${col}${M1}:${col}${M2}"
for r in range(I1, I2 + 1):
    k = r - I1 + 1
    It[f"M{r}"] = f'=IFERROR(IF(SUMPRODUCT(LEN(TRIM(A{r}:H{r})))>0,1,0),1)'
    It[f"N{r}"] = "=" + key(f"A{r}")
    It[f"L{r}"] = "=" + chain([
        (f"SUMPRODUCT(--ISERROR(A{r}:H{r}))>0", '"ERROR VALUE IN ROW: RETYPE IT"'),
        (f"M{r}=0", '""'),
        (f'N{r}=""', '"TYPE A NAME"'),
        (f"SUMPRODUCT(--($N${I1}:$N${I2}=N{r}))>1", '"SAME NAME ON TWO ROWS"'),
        (f'TRIM(B{r}&"")=""', '"PICK A CATEGORY"'),
        (f'SUMPRODUCT(--({CK}={key(f"B{r}")}))=0', '"CATEGORY NOT IN LIST"'),
        (f'AND(TRIM(D{r}&"")<>"",SUMPRODUCT(--({LK}={key(f"D{r}")}))=0)', '"PLACE NOT IN SETTINGS"'),
        (f'OR(AND(TRIM(E{r}&"")<>"",NOT(ISNUMBER(E{r}))),N(E{r})<0)', '"REORDER AT: NUMBER, 0 OR MORE"'),
        (f'OR(AND(TRIM(F{r}&"")<>"",NOT(ISNUMBER(F{r}))),N(F{r})<0)', '"COST: NUMBER, 0 OR MORE"'),
    ], '"OK"')
    # last stock count for this item (key = date*10000+row on Movements), then count + later changes
    k = "(ROW()-ROW($A$5))"
    It[f"O{r}"] = f'=IF(L{r}<>"OK",0,SUMPRODUCT(MAX(({mr("M")}={k})*({mr("N")}=1)*{mr("Q")})))'
    It[f"Q{r}"] = (f'=IF(L{r}<>"OK",0,ROUND(SUMPRODUCT(({mr("M")}={k})*({mr("N")}=1)*({mr("Q")}=O{r})*(O{r}>0)*{mr("U")})'
                   f'+SUMPRODUCT(({mr("M")}={k})*({mr("Q")}>O{r})*{mr("H")}),6))')
    It[f"I{r}"] = f'=IF(L{r}<>"OK","",Q{r})'
    It[f"J{r}"] = f'=IF(L{r}<>"OK","",ROUND(MAX(Q{r},0)*N(F{r}),2))'
    It[f"K{r}"] = "=" + chain([
        (f'L{r}=""', '""'),
        (f'L{r}<>"OK"', '"FIX THIS ROW"'),
        (f"Q{r}<0", '"BELOW ZERO: CHECK THE MOVEMENTS OR DO A COUNT"'),
        (f'AND(TRIM(E{r}&"")<>"",Q{r}<=N(E{r}),Q{r}=0)', '"OUT OF STOCK: REORDER"'),
        (f'AND(TRIM(E{r}&"")<>"",Q{r}<=N(E{r}))', f'"REORDER (at or below "&E{r}&")"'),
        (f"Q{r}=0", '"None in stock"'),
    ], '"OK"')
    It[f"P{r}"] = f'=IF(OR(LEFT(K{r},3)="OUT",LEFT(K{r},7)="REORDER"),ROW(),"")'
    It[f"U{r}"] = f'=IF(OR(K{r}="FIX THIS ROW",LEFT(K{r},5)="BELOW"),ROW(),"")'
    It[f"R{r}"] = f'=IF(L{r}="OK",{key(f"D{r}")},"")'
    It[f"S{r}"] = f'=IF(L{r}="OK",{key(f"B{r}")},"")'
    It[f"T{r}"] = f'=IF(L{r}="OK",IF(N(I{r})=Q{r},0,1),0)'
    for col in "ABCDEFGH":
        c = It[f"{col}{r}"]; c.font = BLUE; c.fill = INFILL; c.border = BOX
    for col in "IJKL":
        c = It[f"{col}{r}"]; c.fill = OUTFILL; c.border = BOX; c.alignment = Alignment(wrap_text=True, vertical="top")
    It[f"E{r}"].number_format = QTY; It[f"I{r}"].number_format = QTY
    It[f"F{r}"].number_format = GBP; It[f"J{r}"].number_format = GBP
    for col in "MNOPQRSTU":
        It[f"{col}{r}"].font = GREY
It.column_dimensions.group("M", "U", hidden=True)
It.freeze_panes = "B6"
It.conditional_formatting.add(f"L{I1}:L{I2}", FormulaRule(formula=[f'AND($L{I1}<>"",$L{I1}<>"OK")'], fill=PINK))
It.conditional_formatting.add(f"K{I1}:K{I2}", FormulaRule(formula=[f'OR(LEFT($K{I1},3)="FIX",LEFT($K{I1},5)="BELOW",LEFT($K{I1},3)="OUT")'], fill=PINK))
It.conditional_formatting.add(f"K{I1}:K{I2}", FormulaRule(formula=[f'LEFT($K{I1},7)="REORDER"'], fill=AMBER))
for rng_, src, msg in ((f"B{I1}:B{I2}", CL, "Pick a category (add your own on the Lists tab)."),
                       (f"D{I1}:D{I2}", LL, "Pick a place (set them up in Settings).")):
    dv = DataValidation(type="list", formula1=src, allow_blank=True, showErrorMessage=True, errorTitle="Pick", error=msg)
    It.add_data_validation(dv); dv.add(rng_)
dv = DataValidation(type="decimal", operator="between", formula1="0", formula2="1000000", allow_blank=True,
                    showErrorMessage=True, errorTitle="Number", error="Type a number, 0 or more, or leave blank.")
It.add_data_validation(dv); dv.add(f"E{I1}:F{I2}")
iex = [("Concrete interlocking tile", "Tiles & slates", "each", "Yard", 50, 1.10, "Example Merchants", ""),
       ("Dry ridge kit 6 m", "Dry-fix & ventilation", "kit", "Van 1", 2, 68.00, "Example Merchants", ""),
       ("Treated batten 25x50 4.8 m", "Battens & timber", "length", "Yard", 20, 3.20, "Example Timber", ""),
       ("Breathable membrane roll", "Membrane & felt", "roll", "Van 1", 1, 52.00, "Example Merchants", ""),
       ("Code 4 lead 300 mm x 6 m", "Lead & flashings", "roll", "Van 1", 1, 95.00, "Example Lead Supplies", ""),
       ("Tile clips (box of 250)", "Fixings (nails, clips)", "box", "Van 1", 2, 14.50, "Example Merchants", ""),
       ("Lead sealant tube", "Sealants & mortar", "tube", "Van 1", 4, 6.80, "Example Merchants", ""),
       ("Copper nails 38 mm 1 kg", "Fixings (nails, clips)", "bag", "Van 2", 2, 18.00, "Example Merchants", "")]
for i, row in enumerate(iex):
    for j, v in enumerate(row):
        if v not in (None, ""):
            It.cell(row=I1 + i, column=j + 1, value=v)
It.print_title_rows = "5:5"; It.page_setup.orientation = "landscape"
It.page_setup.fitToWidth = 1; It.page_setup.fitToHeight = 0; It.sheet_properties.pageSetUpPr.fitToPage = True

# ---------- Movements ----------
Mv = wb.create_sheet("Movements")
Mv["A1"] = "Stock movements"; Mv["A1"].font = H1
Mv["A2"] = (f"One row each time stock changes (up to {M2 - M1 + 1}). Quantities are always plus numbers; the type decides in or out. "
            "A stock count sets the item to what you counted.")
Mv["A2"].font = GREY
mh = ["Date", "Item (as on Items tab)", "Type (pick)", "Qty", "Job / customer", "Cost per unit £\n(if bought)", "Notes",
      "Change\nto stock", "Value £", "Warning", "Check"]
for j, (h, w) in enumerate(zip(mh, [12, 32, 26, 9, 24, 13, 22, 10, 12, 36, 32]), 1):
    c = Mv.cell(row=5, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
    c.alignment = Alignment(wrap_text=True, vertical="center"); Mv.column_dimensions[c.column_letter].width = w
Mv.row_dimensions[5].height = 32
for j, h in enumerate(["h: any", "h: item#", "h: type#", "h: ok", "h: in dates", "h: key", "h: job key", "h: date",
                       "h: count qty", "h: alert key"], 12):
    Mv.cell(row=5, column=j, value=h).font = GREY
IK = f"Items!$N${I1}:$N${I2}"
for r in range(M1, M2 + 1):
    Mv[f"L{r}"] = f'=IFERROR(IF(SUMPRODUCT(LEN(TRIM(A{r}:G{r})))>0,1,0),1)'
    Mv[f"M{r}"] = f'=IF(ISERROR(B{r}),0,IF(TRIM(B{r}&"")="",0,IFERROR(MATCH(TRUE,INDEX({IK}={key(f"B{r}")},0),0),0)))'
    Mv[f"N{r}"] = f'=IF(ISERROR(C{r}),0,IF(TRIM(C{r}&"")="",0,IFERROR(MATCH(TRUE,INDEX(UPPER({TL})=UPPER(TRIM(C{r}&"")),0),0),0)))'
    Mv[f"S{r}"] = f'=IF(ISNUMBER(A{r}),INT(A{r}),"")'
    Mv[f"K{r}"] = "=" + chain([
        (f"SUMPRODUCT(--ISERROR(A{r}:G{r}))>0", '"ERROR VALUE IN ROW: RETYPE IT"'),
        (f"L{r}=0", '""'),
        (f'TRIM(A{r}&"")=""', '"NO DATE"'),
        (f"NOT(ISNUMBER(A{r}))", '"DATE IS TEXT: RETYPE AS A DATE"'),
        (f"A{r}<36526", '"DATE LOOKS WRONG"'),
        (f"INT(A{r})>{TODAY}", '"DATE IS IN THE FUTURE"'),
        (f'TRIM(B{r}&"")=""', '"WHICH ITEM?"'),
        (f"M{r}=0", '"ITEM NOT ON THE ITEMS TAB (SAME SPELLING)"'),
        (f'INDEX(Items!$L${I1}:$L${I2},M{r})<>"OK"', '"ITEMS TAB ROW NEEDS FIXING"'),
        (f'TRIM(C{r}&"")=""', '"PICK A TYPE"'),
        (f"N{r}=0", '"TYPE NOT IN LIST"'),
        (f'TRIM(D{r}&"")=""', '"NO QUANTITY"'),
        (f"NOT(ISNUMBER(D{r}))", '"QTY IS TEXT"'),
        (f"D{r}<0", '"QTY: TYPE A PLUS NUMBER (THE TYPE SAYS IN OR OUT)"'),
        (f"AND(D{r}=0,N{r}<>1)", '"QTY IS 0"'),
        (f'AND(OR(N{r}=3,N{r}=4),TRIM(E{r}&"")="")', '"WHICH JOB?"'),
        (f'OR(AND(TRIM(F{r}&"")<>"",NOT(ISNUMBER(F{r}))),N(F{r})<0)', '"COST: NUMBER, 0 OR MORE"'),
    ], '"OK"')
    Mv[f"O{r}"] = f'=IF(K{r}="OK",1,0)'
    Mv[f"Q{r}"] = f'=IF(O{r}=1,S{r}*10000+ROW(),0)'
    Mv[f"U{r}"] = f'=IF(O{r}=1,D{r},0)'
    Mv[f"H{r}"] = (f'=IF(O{r}=0,"",IF(N{r}=1,0,IF(OR(N{r}=2,N{r}=4),D{r},-D{r})))')
    # H must be numeric for the Items SUMPRODUCT: use 0 when not OK via a numeric mirror
    Mv[f"I{r}"] = (f'=IF(O{r}=0,"",IF(N{r}=1,"",ROUND(D{r}*IF(ISNUMBER(F{r}),F{r},N(INDEX(Items!$F${I1}:$F${I2},M{r}))),2)))')
    Mv[f"J{r}"] = (f'=IF(O{r}=0,"",IF(AND(N{r}=2,ISNUMBER(F{r})),IF(ROUND(F{r},2)<>ROUND(N(INDEX(Items!$F${I1}:$F${I2},M{r})),2),'
                   f'"Paid "&TEXT(F{r},"£#,##0.00")&" each; Items tab says "&TEXT(N(INDEX(Items!$F${I1}:$F${I2},M{r})),"£#,##0.00")'
                   f'&": update it if prices have changed.",""),""))')
    Mv[f"R{r}"] = f'=IF(ISERROR(E{r}),"",UPPER(TRIM(E{r}&"")))'
    Mv[f"T{r}"] = f'=IF(AND(K{r}<>"",K{r}<>"OK"),ROW(),"")'
    for col in "ABCDEFG":
        c = Mv[f"{col}{r}"]; c.font = BLUE; c.fill = INFILL; c.border = BOX
    for col in "HIJK":
        c = Mv[f"{col}{r}"]; c.fill = OUTFILL; c.border = BOX; c.alignment = Alignment(wrap_text=True, vertical="top")
    Mv[f"A{r}"].number_format = DATE; Mv[f"D{r}"].number_format = QTY; Mv[f"H{r}"].number_format = QTY
    Mv[f"F{r}"].number_format = GBP; Mv[f"I{r}"].number_format = GBP
    for col in "LMNOPQRSTU":
        Mv[f"{col}{r}"].font = GREY
Mv.column_dimensions.group("L", "V", hidden=True)
Mv.freeze_panes = "C6"
Mv.conditional_formatting.add(f"K{M1}:K{M2}", FormulaRule(formula=[f'AND($K{M1}<>"",$K{M1}<>"OK")'], fill=PINK))
Mv.conditional_formatting.add(f"J{M1}:J{M2}", FormulaRule(formula=[f'$J{M1}<>""'], fill=AMBER))
for rng_, src, msg in ((f"B{M1}:B{M2}", f"Items!$A${I1}:$A${I2}", "Pick an item from the Items tab (add it there first)."),
                       (f"C{M1}:C{M2}", TL, "Pick a type from the list.")):
    dv = DataValidation(type="list", formula1=src, allow_blank=True, showErrorMessage=True, errorTitle="Pick", error=msg)
    Mv.add_data_validation(dv); dv.add(rng_)
dv = DataValidation(type="date", operator="between", formula1="36526", formula2="73051", allow_blank=True,
                    showErrorMessage=True, errorTitle="Date", error="Type a date, e.g. 03/12/2026.")
Mv.add_data_validation(dv); dv.add(f"A{M1}:A{M2}")
dv = DataValidation(type="decimal", operator="between", formula1="0", formula2="1000000", allow_blank=True,
                    showErrorMessage=True, errorTitle="Number", error="Type a plus number (the type says in or out).")
Mv.add_data_validation(dv); dv.add(f"D{M1}:D{M2}"); dv.add(f"F{M1}:F{M2}")
CNT, BUY, USE, RET, WOFF = MTYPES
d1 = D(2026, 12, 1)
mex = [(d1, "Concrete interlocking tile", CNT, 220), (d1, "Dry ridge kit 6 m", CNT, 3), (d1, "Treated batten 25x50 4.8 m", CNT, 30),
       (d1, "Breathable membrane roll", CNT, 2), (d1, "Code 4 lead 300 mm x 6 m", CNT, 1), (d1, "Tile clips (box of 250)", CNT, 3),
       (d1, "Lead sealant tube", CNT, 8), (d1, "Copper nails 38 mm 1 kg", CNT, 4),
       (D(2026, 12, 3), "Concrete interlocking tile", USE, 160, "Elm Rd re-roof"),
       (D(2026, 12, 3), "Treated batten 25x50 4.8 m", USE, 24, "Elm Rd re-roof"),
       (D(2026, 12, 3), "Breathable membrane roll", USE, 1, "Elm Rd re-roof"),
       (D(2026, 12, 4), "Concrete interlocking tile", RET, 12, "Elm Rd re-roof"),
       (D(2026, 12, 8), "Code 4 lead 300 mm x 6 m", BUY, 2, "", 98.00),
       (D(2026, 12, 9), "Code 4 lead 300 mm x 6 m", USE, 1, "Church St chimney"),
       (D(2026, 12, 9), "Lead sealant tube", USE, 3, "Church St chimney"),
       (D(2026, 12, 10), "Dry ridge kit 6 m", USE, 1, "Elm Rd re-roof"),
       (D(2026, 12, 14), "Tile clips (box of 250)", WOFF, 1, "", None, "Box got wet"),
       (D(2026, 12, 15), "Treated batten 25x50 4.8 m", BUY, 40, "", 3.20)]
for i, row in enumerate(mex):
    for j, v in enumerate(row):
        if v not in (None, ""):
            Mv.cell(row=M1 + i, column=j + 1, value=v)
Mv.print_title_rows = "5:5"; Mv.page_setup.orientation = "landscape"
Mv.page_setup.fitToWidth = 1; Mv.page_setup.fitToHeight = 0; Mv.sheet_properties.pageSetUpPr.fitToPage = True

# numeric mirror of the change column for SUMPRODUCT (column V), and point the Items formula at it
for r in range(M1, M2 + 1):
    Mv[f"V{r}"] = f'=IF(O{r}=1,IF(N{r}=1,0,IF(OR(N{r}=2,N{r}=4),D{r},-D{r})),0)'
    Mv[f"X{r}"] = f'=IF(O{r}=1,IF(N(H{r})=V{r},0,1),0)'
    Mv[f"V{r}"].font = GREY; Mv[f"X{r}"].font = GREY
Mv["V5"] = "h: change num"; Mv["V5"].font = GREY; Mv["X5"] = "h: typed over"; Mv["X5"].font = GREY
Mv.column_dimensions.group("L", "X", hidden=True)
for r in range(I1, I2 + 1):
    It[f"Q{r}"] = It[f"Q{r}"].value.replace(mr("H"), mr("V"))
    It[f"Q{r}"].number_format = QTY

# ---------- Dashboard ----------
Db = wb.create_sheet("Dashboard", 1)
for col, w in zip("ABCDEFGH", [40, 15, 15, 15, 15, 3, 3, 80]):
    Db.column_dimensions[col].width = w
Db["A1"] = '="Van & Yard Stock"&IF(ISERROR(Settings!B4),"",IF(TRIM(Settings!B4&"")="",""," - "&TRIM(Settings!B4&"")))'; Db["A1"].font = H1
Db["A2"] = '="Today: "&TEXT(Settings!B6,"dd/mm/yyyy")'; Db["A2"].font = GREY
IT = "Items!"
def ir(col):
    return f"{IT}${col}${I1}:${col}${I2}"
Db["A4"] = "STOCK NOW"; Db["A4"].font = BOLD
now = [(5, "Items", f'=COUNTIF({ir("L")},"OK")', "0"),
       (6, "Stock value (at the cost per unit on Items)", f'=SUM({ir("J")})', GBP),
       (7, "To reorder (at or below the level)", f'=COUNTIF({ir("K")},"REORDER*")', "0"),
       (8, "Out of stock (with a reorder level)", f'=COUNTIF({ir("K")},"OUT*")', "0"),
       (9, "Below zero (check the movements)", f'=COUNTIF({ir("K")},"BELOW*")', "0"),
       (10, "Items rows with a problem", f'=COUNTIF({ir("K")},"FIX*")', "0"),
       (11, "Movements rows with a problem (left out)", f'=COUNTIF({mr("K")},"?*")-COUNTIF({mr("K")},"OK")', "0"),
       (12, "Movements rows used (of {:,})".format(M2 - M1 + 1), f'=SUM({mr("L")})', "0")]
for r, lab, fml, fmt in now:
    Db[f"A{r}"] = lab; Db[f"B{r}"] = fml; Db[f"B{r}"].number_format = fmt; Db[f"B{r}"].fill = OUTFILL; Db[f"B{r}"].border = BOX
Db["B6"].font = BOLD
for r, fill in ((7, AMBER), (8, PINK), (9, PINK), (10, PINK), (11, PINK)):
    Db.conditional_formatting.add(f"B{r}", FormulaRule(formula=[f"$B${r}>0"], fill=fill))
# CHECKS
nof_i = f'IFERROR(SUMPRODUCT((LEN(TRIM({ir("A")}&{ir("B")}&{ir("F")}))>0)*({ir("L")}="")),0)'
nof_m = f'IFERROR(SUMPRODUCT((LEN(TRIM({mr("A")}&{mr("B")}&{mr("C")}&{mr("D")}))>0)*({mr("K")}="")),0)'
Db["J13"] = ('=IF(Settings!B20<>"All OK","Settings: "&Settings!B20&" ","")'
             '&IF(ISNUMBER(Settings!B5),"Today is fixed at "&TEXT(Settings!B5,"dd/mm/yyyy")&" by the test date in Settings: clear it for real use. ","")'
             '&IF(OR(ISERROR(B17),ISERROR(B18)),"Dates: error value, clear From / To. ",IF(OR(AND(B17<>"",NOT(ISNUMBER(B17))),AND(B18<>"",NOT(ISNUMBER(B18)))),"Dates: type real dates or leave blank. ",'
             'IF(AND(ISNUMBER(B17),ISNUMBER(B18)),IF(INT(B17)>INT(B18),"Dates: From is after To. ",""),"")))'
             f'&IF(OR(ROW({IT}$A${I1})<>{I1},ROW({MV}$A${M1})<>{M1}),'
             '"Rows were inserted above the first row of Items or Movements: undo it (Ctrl+Z) and use the empty rows. ","")'
             f'&IF(SUM({ir("T")})+SUM({mr("X")})>0,"A green (worked-out) cell has been typed over on Items or Movements: copy the formula back from the row above. ","")'
             f'&IF(SUMPRODUCT(--ISERROR({CL}))>0,"Lists tab: a category has an error value. ","")'
             f'&IF(SUM({mr("L")})>{M2 - M1 + 1 - 50},"Movements is nearly full: see Start Here. ","")'
             f'&IF({nof_i}>0,"An Items row has no formulas (inserted row?): it is left out. ","")'
             f'&IF({nof_m}>0,"A Movements row has no formulas (inserted row?): it is left out. ","")'
             f'&IF(COUNTA({IT}$A${I2 + 1}:$H$1000)>0,"Something is typed below Items row {I2}: it is left out. ","")'
             f'&IF(COUNTA({MV}$A${M2 + 1}:$G$3000)>0,"Something is typed below Movements row {M2}: it is left out. ","")')
Db["J13"].font = GREY; Db.column_dimensions["J"].hidden = True
Db["A13"] = "CHECKS"; Db["A13"].font = BOLD; Db["A13"].alignment = Alignment(vertical="top")
Db.merge_cells("B13:E13"); Db.row_dimensions[13].height = 45
Db["B13"] = '=IF(J13="","All OK",TRIM(J13))'; Db["B13"].font = BOLD; Db["B13"].border = BOX
Db["B13"].alignment = Alignment(wrap_text=True, vertical="top")
Db.conditional_formatting.add("B13", FormulaRule(formula=['$B$13<>"All OK"'], fill=PINK))
# dates
Db["A16"] = "MOVEMENTS BETWEEN THESE DATES (blank = everything)"; Db["A16"].font = BOLD
for r, lab in ((17, "From"), (18, "To")):
    Db[f"A{r}"] = lab; c = Db[f"B{r}"]; c.font = BLUE; c.fill = INFILL; c.border = BOX; c.number_format = DATE
dv = DataValidation(type="date", operator="between", formula1="36526", formula2="73051", allow_blank=True,
                    showErrorMessage=True, errorTitle="Date", error="Type a date, or leave blank.")
Db.add_data_validation(dv); dv.add("B17:B18")
for r in range(M1, M2 + 1):
    Mv[f"P{r}"] = (f'=IF(O{r}=0,0,IF(OR(ISERROR(Dashboard!$B$17),ISERROR(Dashboard!$B$18)),0,'
                   f'IF(AND(OR(Dashboard!$B$17="",S{r}>=INT(N(Dashboard!$B$17))),OR(Dashboard!$B$18="",S{r}<=INT(N(Dashboard!$B$18)))),1,0)))')
    Mv[f"W{r}"] = f'=IF(AND(O{r}=1,N{r}<>1),N(I{r}),0)'; Mv[f"W{r}"].font = GREY
Mv["W5"] = "h: value num"; Mv["W5"].font = GREY
for j, h in enumerate(["Type", "Rows", "Value £"], 1):
    c = Db.cell(row=19, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
for i, t in enumerate(MTYPES[1:], 2):
    r = 18 + i
    Db[f"A{r}"] = t
    Db[f"B{r}"] = f'=SUMPRODUCT({mr("P")}*({mr("N")}={i}))'
    Db[f"C{r}"] = f'=SUMPRODUCT({mr("P")}*({mr("N")}={i})*{mr("W")})'
    Db[f"C{r}"].number_format = GBP
    for col in "ABC":
        Db[f"{col}{r}"].border = BOX
Db["A24"] = "Stock counts"; Db["B24"] = f'=SUMPRODUCT({mr("P")}*({mr("N")}=1))'; Db["A24"].border = BOX; Db["B24"].border = BOX
# job lookup
Db["A26"] = "JOB LOOKUP (materials from stock; all dates)"; Db["A26"].font = BOLD
Db["A27"] = "Job"; c = Db["B27"]; c.value = "Elm Rd re-roof"; c.font = BLUE; c.fill = INFILL; c.border = BOX
Db["J27"] = "=" + key("B27"); Db["J27"].font = GREY
jm = f'({mr("R")}=$J$27)*($J$27<>"")*({mr("O")}=1)'
job = [(28, "Used on this job", f'=SUMPRODUCT({jm}*({mr("N")}=3)*{mr("W")})'),
       (29, "Returned from this job", f'=SUMPRODUCT({jm}*({mr("N")}=4)*{mr("W")})'),
       (30, "Materials from stock (used - returned)", "=B28-B29")]
for r, lab, fml in job:
    Db[f"A{r}"] = lab; Db[f"B{r}"] = fml; Db[f"B{r}"].number_format = GBP; Db[f"B{r}"].fill = OUTFILL; Db[f"B{r}"].border = BOX
Db["B30"].font = BOLD
Db["A31"] = "Rows for this job left out (problems)"
Db["B31"] = f'=SUMPRODUCT(({mr("R")}=$J$27)*($J$27<>"")*({mr("K")}<>"OK")*({mr("K")}<>""))'
Db["B31"].fill = OUTFILL; Db["B31"].border = BOX
Db.conditional_formatting.add("B31", FormulaRule(formula=["$B$31>0"], fill=PINK))
Db["A32"] = "   Valued at today's cost per unit on the Items tab (or the cost typed on the row)."; Db["A32"].font = GREY
# by place and by category
bp = 34
Db[f"A{bp}"] = "STOCK VALUE BY PLACE"; Db[f"A{bp}"].font = BOLD
for j, h in enumerate(["Place", "Items", "Value £"], 1):
    c = Db.cell(row=bp + 1, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
for i, r0 in enumerate(range(L1, L2 + 1)):
    r = bp + 2 + i
    Db[f"A{r}"] = f'=IF(Settings!E{r0}="","",TRIM(Settings!B{r0}&""))'
    pm = f'({ir("R")}=Settings!$E${r0})*({ir("L")}="OK")'
    Db[f"B{r}"] = f'=IF(A{r}="","",SUMPRODUCT({pm}))'
    Db[f"C{r}"] = f'=IF(A{r}="","",SUMPRODUCT({pm},{ir("J")}))'
    Db[f"C{r}"].number_format = GBP
r = bp + 2 + (L2 - L1 + 1)
Db[f"A{r}"] = "(no place given)"
pm = f'({ir("R")}="")*({ir("L")}="OK")'
Db[f"B{r}"] = f"=SUMPRODUCT({pm})"; Db[f"C{r}"] = f"=SUMPRODUCT({pm},{ir('J')})"; Db[f"C{r}"].number_format = GBP
Db.conditional_formatting.add(f"A{bp + 2}:C{r}", FormulaRule(formula=[f'$A{bp + 2}<>""'], border=BOX))
bcat = r + 2
Db[f"A{bcat}"] = "STOCK VALUE BY CATEGORY"; Db[f"A{bcat}"].font = BOLD
for j, h in enumerate(["Category", "Items", "Value £"], 1):
    c = Db.cell(row=bcat + 1, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
for k in range(1, NCAT + 1):
    r = bcat + 1 + k
    Db[f"A{r}"] = f'=IF(INDEX({CK},{k})="","",TRIM(INDEX({CL},{k})&""))'
    cm = f'({ir("S")}=INDEX({CK},{k}))*({ir("L")}="OK")'
    Db[f"B{r}"] = f'=IF(A{r}="","",SUMPRODUCT({cm}))'
    Db[f"C{r}"] = f'=IF(A{r}="","",SUMPRODUCT({cm},{ir("J")}))'
    Db[f"C{r}"].number_format = GBP
lastc = bcat + 1 + NCAT
Db.conditional_formatting.add(f"A{bcat + 2}:C{lastc}", FormulaRule(formula=[f'$A{bcat + 2}<>""'], border=BOX))
# reorder / problem lists
def item_line(keycol, k):
    ref = f"SMALL({ir(keycol)},{k})"
    return (f'=IF(COUNT({ir(keycol)})<{k},"",IFERROR(INDEX({IT}$A:$A,{ref})&"","(name has an error value)")&"  -  "&INDEX({IT}$K:$K,{ref})'
            f'&IF(INDEX({IT}$K:$K,{ref})="FIX THIS ROW",": "&INDEX({IT}$L:$L,{ref}),'
            f'"  (in stock "&ROUND(INDEX({IT}$Q:$Q,{ref}),2)&IF(TRIM(INDEX({IT}$G:$G,{ref})&"")="","",", "&INDEX({IT}$G:$G,{ref}))&")"))')
NRL = 30; NFL = 10
Db["H4"] = "REORDER LIST"; Db["H4"].font = BOLD
for k in range(1, NRL + 1):
    Db[f"H{4 + k}"] = item_line("P", k); Db[f"H{4 + k}"].font = SMALLF
Db[f"H{5 + NRL}"] = f'=IF(COUNT({ir("P")})>{NRL},"...and "&(COUNT({ir("P")})-{NRL})&" more: see the Status column on the Items tab","")'
fl = 7 + NRL
Db[f"H{fl}"] = "ITEMS TO FIX (wrong entries, or stock below zero)"; Db[f"H{fl}"].font = BOLD
for k in range(1, NFL + 1):
    Db[f"H{fl + k}"] = item_line("U", k); Db[f"H{fl + k}"].font = Font(name=F, size=9, color="C00000")
Db[f"H{fl + NFL + 1}"] = f'=IF(COUNT({ir("U")})>{NFL},"...and "&(COUNT({ir("U")})-{NFL})&" more: see the Status column on the Items tab","")'
ml = fl + NFL + 3
Db[f"H{ml}"] = "MOVEMENTS ROWS TO FIX"; Db[f"H{ml}"].font = BOLD
for k in range(1, NMLIST + 1):
    r = ml + k
    rr = f"SMALL({mr('T')},{k})"
    Db[f"H{r}"] = (f'=IF(COUNT({mr("T")})<{k},"","Row "&{rr}&": "&IFERROR(TRIM(INDEX({MV}$B:$B,{rr})&""),"")&"  -  "&INDEX({MV}$K:$K,{rr}))')
    Db[f"H{r}"].font = SMALLF
Db[f"H{ml + NMLIST + 1}"] = f'=IF(COUNT({mr("T")})>{NMLIST},"...and more: see the Check column on Movements","")'
Db.print_area = f"A1:H{max(lastc, ml + NMLIST + 1)}"
Db.page_setup.orientation = "landscape"; Db.page_setup.fitToWidth = 1; Db.page_setup.fitToHeight = 0
Db.sheet_properties.pageSetUpPr.fitToPage = True

wb.move_sheet("Lists", offset=10)
wb.active = 0
wb.save(OUT)

# Items and Movements print only down to their last used row.
def dyn(sheet, anycol, r1, r2, ncols):
    q = f"'{sheet}'"
    return (f"OFFSET({q}!$A$1,0,0,MAX({r1},SUMPRODUCT(MAX(({q}!${anycol}${r1}:${anycol}${r2}=1)*ROW({q}!${anycol}${r1}:${anycol}${r2})))),{ncols})")
names = {"Items": dyn("Items", "M", I1, I2, 12), "Movements": dyn("Movements", "L", M1, M2, 11)}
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
