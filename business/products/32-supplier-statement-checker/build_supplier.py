"""Build product 32: Supplier Invoice & Statement Checker (UK trades: builders' merchants, roofing suppliers, plant hire).
Run: python3 build_supplier.py -> Supplier-Invoice-and-Statement-Checker.xlsx, then recalc with the xlsx skill's recalc.py.
What it does: list each supplier invoice, credit note and payment; works out each invoice's due date from the supplier's
terms, what's overdue and due soon (payments and credits clear the oldest invoices first), disputed invoices kept apart,
and compares the supplier's statement balance with your own records at the statement date."""
import datetime as dt
import os
import re
import shutil
import zipfile
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
from openpyxl.utils import get_column_letter as CL_

OUT = os.environ.get("OUT_XLSX") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "Supplier-Invoice-and-Statement-Checker.xlsx")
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
S1, S2 = 6, 25            # suppliers (20)
I1, I2 = 6, 1005          # invoice/credit/payment rows (1000)
AS = "Settings!$E$5"; SOON = "Settings!$E$6"
TERMS = [("Days after invoice date", "DAYS"), ("Days after month end", "MEND"), ("End of month following", "EOMF")]
DTYPES = [("Invoice", "INV"), ("Credit note", "CRN"), ("Payment", "PAY")]


def key(x):
    return f'IF(ISERROR({x}),"",UPPER(TRIM(SUBSTITUTE({x}&"","\u00a0"," "))))'


def esc(k):
    """Escape a key for MATCH/COUNTIF so * ? ~ are taken literally."""
    return f'SUBSTITUTE(SUBSTITUTE(SUBSTITUTE({k},"~","~~"),"*","~*"),"?","~?")'


def chain(tests, final):
    out = final
    for t, m in reversed(tests):
        out = f"IF({t},{m},{out})"
    return out


def num_bad(c):
    return f'OR(AND(TRIM({c}&"")<>"",NOT(ISNUMBER({c}))),N({c})<0)'


def date_bad(c):
    return f'AND(TRIM({c}&"")<>"",OR(NOT(ISNUMBER({c})),N({c})<36526,N({c})>73051))'


def yn(c):
    k = key(c)
    return f'IF(OR({k}="YES",{k}="Y"),1,IF(OR({k}="NO",{k}="N",{k}=""),0,-1))'


wb = Workbook()
# ---------- Start Here ----------
s = wb.active; s.title = "Start Here"; s.column_dimensions["A"].width = 120
lines = [
    ("Supplier Invoice & Statement Checker – what you owe your merchants, and does their statement match?", H1),
    ("For trades who buy on account (builders' merchants, roofing suppliers, plant and scaffold hire). List each invoice,", NORM),
    ("credit note and payment; the file works out due dates, what's overdue or due soon, and checks the supplier's statement.", NORM),
    ("", NORM),
    ("HOW TO USE", BOLD),
    ("1. 'Settings': your business name. Leave 'Check as at' empty to use today's date. 'Due soon' = how many days ahead to look.", NORM),
    ("2. 'Suppliers': one row per supplier: name, account number, payment terms (pick) and days. When a statement arrives,", NORM),
    ("   type its date and the balance it says you owe (0 if nothing; a minus figure if you're in credit).", NORM),
    ("3. 'Invoices': every invoice, credit note and payment for each supplier: date, supplier (as on Suppliers), type, their", NORM),
    ("   reference and the amount as on the paperwork (with VAT). Amounts are always typed as positive figures.", NORM),
    ("   A different due date on one invoice? Type it in 'Due date (only if different)'. Disputing one? Pick Yes in 'Disputed?'.", NORM),
    ("4. 'Dashboard': overdue and due-soon totals, each supplier's balance and statement difference, and anything to fix.", NORM),
    ("Use the empty rows; don't insert or delete rows. To empty a row, select its yellow cells and press Delete.", NORM),
    ("", NORM),
    ("COLOUR KEY", BOLD),
    ("Blue text on yellow = type here.   Green = worked out.   Pink = needs fixing (left out until it's fixed), or overdue.", NORM),
    ("Amber = worth a look (due soon, disputed, or a statement that doesn't match).", NORM),
    ("The example rows are made up: before you start, clear their yellow cells on Suppliers and Invoices (select, press Delete).", NORM),
    ("Hidden helper columns hold the workings: leave them alone.", NORM),
    ("", NORM),
    ("HOW IT WORKS OUT WHAT'S LEFT TO PAY", BOLD),
    ("• Payments and credit notes clear a supplier's oldest invoices first (by invoice date). Many suppliers do the same. If a", NORM),
    ("  payment or credit note is for a particular invoice, the total you owe is the same, but which invoice shows as unpaid, and", NORM),
    ("  so the overdue and due-soon figures, can differ: use the supplier's paperwork for those.", NORM),
    ("• Disputed invoices are left out of overdue and due-soon (they still count in the balance, because the supplier counts them).", NORM),
    ("  Payments and credits go to undisputed invoices first; only what's left over is put against disputed ones.", NORM),
    ("• Payment terms: 'Days after invoice date' (e.g. 30 days), 'Days after month end' (e.g. 30 days after the end of the invoice's", NORM),
    ("  month) and 'End of month following' (by the last day of the month after the invoice). Use the due-date column for others.", NORM),
    ("• Statement check: your balance on the statement date (invoices less credits and payments dated up to then) compared with", NORM),
    ("  the supplier's figure. A difference usually means a missing invoice or credit note, or a payment that crossed with the", NORM),
    ("  statement. A plus difference means the statement says you owe more than your records show; minus means less.", NORM),
    ("  It doesn't say who's right: check the paperwork.", NORM),
    ("• Paying late can mean charges or interest under the supplier's terms or the late payment law, and can put an account on", NORM),
    ("  stop. This file only adds up what you type: it isn't accounting or legal advice.", NORM),
    ("• Printing Invoices prints the rows you've used.", NORM),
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
Ls["A1"] = "Terms"; Ls["B1"] = "key"; Ls["D1"] = "Type"; Ls["E1"] = "key"; Ls["G1"] = "Yes/No"
for i, (t, k) in enumerate(TERMS, 2):
    Ls[f"A{i}"] = t; Ls[f"B{i}"] = k; Ls[f"C{i}"] = "=" + key(f"A{i}")
for i, (t, k) in enumerate(DTYPES, 2):
    Ls[f"D{i}"] = t; Ls[f"E{i}"] = k; Ls[f"F{i}"] = "=" + key(f"D{i}")
Ls["G2"] = "Yes"; Ls["G3"] = "No"
Ls.sheet_state = "hidden"
TL = f"Lists!$A$2:$A${len(TERMS) + 1}"; TK = f"Lists!$B$2:$B${len(TERMS) + 1}"; TU = f"Lists!$C$2:$C${len(TERMS) + 1}"
DL = f"Lists!$D$2:$D${len(DTYPES) + 1}"; DK = f"Lists!$E$2:$E${len(DTYPES) + 1}"; DU = f"Lists!$F$2:$F${len(DTYPES) + 1}"
YNL = "Lists!$G$2:$G$3"

# ---------- Settings ----------
S = wb.create_sheet("Settings")
S.column_dimensions["A"].width = 30; S.column_dimensions["B"].width = 22; S.column_dimensions["C"].width = 60
S.column_dimensions["E"].width = 14
S["A1"] = "Settings"; S["A1"].font = H1
S["A4"] = "Business name"; S["B4"] = "Example Roofing"
S["A5"] = "Check as at (empty = today)"; S["C5"] = "Leave empty to use today's date. Type a date to see how things stood on that day."
S["A6"] = "Due soon = within this many days"; S["B6"] = 7; S["C6"] = "0 to 60."
S["E3"] = "Used"; S["E3"].font = GREY
S["E5"] = '=IF(ISERROR(B5),TODAY(),IF(AND(ISNUMBER(B5),B5>=36526,B5<=73051),INT(B5),TODAY()))'
S["E6"] = '=IF(ISERROR(B6),7,IF(TRIM(B6&"")="",7,IF(AND(ISNUMBER(B6),B6>=0,B6<=60),INT(B6),7)))'
S["E5"].number_format = DATE
for c in ("B4", "B5", "B6"):
    S[c].font = BLUE; S[c].fill = INFILL; S[c].border = BOX
S["B5"].number_format = DATE
for c in ("C5", "C6", "E5", "E6"):
    S[c].font = GREY
S["A8"] = "CHECKS"; S["A8"].font = BOLD
S["B8"] = "=" + chain([
    ("OR(ISERROR(B5),ISERROR(B6))", '"ERROR VALUE: RETYPE IT"'),
    (date_bad("B5"), '"CHECK AS AT: A REAL DATE OR EMPTY"'),
    (f'AND(TRIM(B6&"")<>"",OR(NOT(ISNUMBER(B6)),N(B6)<0,N(B6)>60))', '"DUE SOON: A NUMBER FROM 0 TO 60"'),
], '"All OK"')
S["B8"].font = BOLD
S.conditional_formatting.add("B8", FormulaRule(formula=['$B$8<>"All OK"'], fill=PINK))
dv = DataValidation(type="date", operator="between", formula1="36526", formula2="73051", allow_blank=True,
                    showErrorMessage=True, errorTitle="Date", error="Type a date, or leave it empty.")
S.add_data_validation(dv); dv.add("B5")
dv = DataValidation(type="whole", operator="between", formula1="0", formula2="60", allow_blank=True,
                    showErrorMessage=True, errorTitle="Days", error="0 to 60 days.")
S.add_data_validation(dv); dv.add("B6")
S.print_area = "A1:C8"

# ---------- Suppliers (layout first; formulas need Invoices helper letters) ----------
Su = wb.create_sheet("Suppliers"); SN = "Suppliers"
Iv = wb.create_sheet("Invoices"); IN = "Invoices"
sh = ["Supplier", "Account no.", "Payment terms (pick)", "Days", "Last statement\ndate", "Statement says\nyou owe £",
      "Notes", "Balance now £\n(their view)", "Overdue £", "Statement\ndifference £", "Check"]
sw = [26, 13, 24, 7, 13, 14, 20, 14, 12, 13, 34]
for j, (h, w) in enumerate(zip(sh, sw), 1):
    c = Su.cell(row=5, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
    c.alignment = Alignment(wrap_text=True, vertical="center"); Su.column_dimensions[c.column_letter].width = w
Su.row_dimensions[5].height = 46
Su["A1"] = "Suppliers"; Su["A1"].font = H1
Su["A2"] = "One row per supplier. Statement date and balance: from the supplier's latest statement (leave both empty if none)."
Su["A2"].font = GREY
shelp = ["any", "name key", "terms", "days", "check", "ok", "pool", "bal", "overdue", "soon", "disputed", "stmtyours",
         "diff", "lastpay", "undisp", "typed over"]
SH = {h: CL_(13 + i) for i, h in enumerate(shelp)}
for h, col in SH.items():
    Su[f"{col}5"] = "h: " + h; Su[f"{col}5"].font = GREY


def sr(h):
    col = SH.get(h, h)
    return f"{SN}!${col}${S1}:${col}${S2}"


ih = ["Date", "Supplier (as on Suppliers)", "Type (pick)", "Their ref", "Amount £\n(with VAT)", "Due date\n(only if different)",
      "Disputed?\n(Yes/No)", "Job / notes", "Due date", "Left to pay £", "Status", "Check"]
iw = [11, 22, 12, 12, 11, 12, 10, 18, 11, 11, 36, 26]
for j, (h, w) in enumerate(zip(ih, iw), 1):
    c = Iv.cell(row=5, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
    c.alignment = Alignment(wrap_text=True, vertical="center"); Iv.column_dimensions[c.column_letter].width = w
Iv.row_dimensions[5].height = 32
Iv["A1"] = "Invoices, credit notes and payments"; Iv["A1"].font = H1
Iv["A2"] = ('="Checked as at "&TEXT(Settings!$E$5,"dd/mm/yyyy")&". Amounts as on the paperwork (with VAT), always positive. '
            'Payments and credits clear the oldest invoices first."')
Iv["A2"].font = GREY
ihelp = ["any", "sup#", "type", "check", "ok", "amt", "inasat", "due", "dispraw", "disp", "dn", "cum", "left", "refkey",
         "dup", "status", "signed", "problem", "sortkey", "elig", "typed over"]
IH = {h: CL_(14 + i) for i, h in enumerate(ihelp)}
for h, col in IH.items():
    Iv[f"{col}5"] = "h: " + h; Iv[f"{col}5"].font = GREY


def ir(h):
    col = IH.get(h, h)
    return f"{IN}!${col}${I1}:${col}${I2}"


# Suppliers formulas
for r in range(S1, S2 + 1):
    g = {h: f"{c}{r}" for h, c in SH.items()}
    pos = f"ROWS($A${S1}:$A{r})"
    Su[g["any"]] = f'=IFERROR(IF(SUMPRODUCT(LEN(TRIM(A{r}:G{r})))>0,1,0),1)'
    Su[g["name key"]] = "=" + key(f"A{r}")
    Su[g["terms"]] = f'=IF(ISERROR(C{r}),"?",IF(TRIM(C{r}&"")="","",IFERROR(INDEX({TK},MATCH({esc(key(f"C{r}"))},{TU},0)),"?")))'
    Su[g["check"]] = "=" + chain([
        (f"SUMPRODUCT(--ISERROR(A{r}:G{r}))>0", '"ERROR VALUE IN ROW: RETYPE IT"'),
        (f'{g["any"]}=0', '""'),
        (f'{g["name key"]}=""', '"NO NAME"'),
        (f'COUNTIF({sr("name key")},{esc(g["name key"])})>1', '"SAME NAME TWICE"'),
        (f'{g["terms"]}=""', '"PICK PAYMENT TERMS"'),
        (f'{g["terms"]}="?"', '"TERMS NOT IN THE LIST"'),
        (f'AND({g["terms"]}<>"EOMF",TRIM(D{r}&"")="")', '"TYPE THE DAYS (0 IF DUE ON THE DAY)"'),
        (f'AND({g["terms"]}="EOMF",TRIM(D{r}&"")<>"")', '"DAYS AREN\'T USED WITH END OF MONTH FOLLOWING: CLEAR THEM"'),
        (f'AND(TRIM(D{r}&"")<>"",OR(NOT(ISNUMBER(D{r})),N(D{r})<0,N(D{r})>365,N(D{r})<>INT(N(D{r}))))', '"DAYS: A WHOLE NUMBER, 0 TO 365"'),
        (date_bad(f"E{r}"), '"STATEMENT DATE: A REAL DATE"'),
        (f'AND(TRIM(F{r}&"")<>"",NOT(ISNUMBER(F{r})))', '"STATEMENT BALANCE: A NUMBER"'),
        (f'AND(TRIM(F{r}&"")<>"",TRIM(E{r}&"")="")', '"TYPE THE STATEMENT DATE TOO"'),
        (f'AND(TRIM(E{r}&"")<>"",TRIM(F{r}&"")="")', '"TYPE THE STATEMENT BALANCE TOO (0 IF NOTHING)"'),
    ], '"OK"')
    ok = g["ok"]
    Su[ok] = f'=IF({g["check"]}="OK",1,0)'
    Su[g["days"]] = f'=IF({ok}<>1,0,IF({g["terms"]}="EOMF",0,INT(N(D{r}))))'
    Su[g["pool"]] = f'=IF({ok}<>1,0,SUMPRODUCT(({ir("sup#")}={pos})*({ir("type")}<>"INV")*({ir("inasat")}=1)*{ir("amt")}))'
    Su[g["bal"]] = f'=IF({ok}<>1,0,ROUND(SUMPRODUCT(({ir("sup#")}={pos})*({ir("type")}="INV")*({ir("inasat")}=1)*{ir("amt")})-{g["pool"]},2))'
    Su[g["overdue"]] = f'=IF({ok}<>1,0,ROUND(SUMPRODUCT(({ir("sup#")}={pos})*({ir("due")}>0)*({ir("due")}<{AS})*{ir("left")}),2))'
    Su[g["soon"]] = (f'=IF({ok}<>1,0,ROUND(SUMPRODUCT(({ir("sup#")}={pos})*({ir("due")}>={AS})*({ir("due")}<={AS}+{SOON})'
                     f'*{ir("left")}),2))')
    Su[g["disputed"]] = f'=IF({ok}<>1,0,ROUND(SUMPRODUCT(({ir("sup#")}={pos})*({ir("disp")}=1)*{ir("left")}),2))'
    Su[g["undisp"]] = f'=IF({ok}<>1,0,SUMPRODUCT(({ir("sup#")}={pos})*({ir("disp")}=0)*{ir("elig")}))'
    Su[g["stmtyours"]] = (f'=IF(OR({ok}<>1,TRIM(E{r}&"")=""),0,ROUND(SUMPRODUCT(({ir("sup#")}={pos})*({ir("dn")}>0)'
                          f'*({ir("dn")}<=INT(N(E{r})))*{ir("signed")}),2))')
    Su[g["diff"]] = f'=IF(OR({ok}<>1,TRIM(E{r}&"")=""),"",ROUND(N(F{r})-{g["stmtyours"]},2))'
    Su[g["lastpay"]] = f'=IF({ok}<>1,0,SUMPRODUCT(MAX(({ir("sup#")}={pos})*({ir("type")}="PAY")*({ir("inasat")}=1)*{ir("dn")})))'
    Su[f"H{r}"] = f'=IF({ok}<>1,"",{g["bal"]})'
    Su[f"I{r}"] = f'=IF({ok}<>1,"",{g["overdue"]})'
    Su[f"J{r}"] = f'=IF({ok}<>1,"",{g["diff"]})'
    Su[f"K{r}"] = f'={g["check"]}'
    Su[g["typed over"]] = (f'=IFERROR(IF(K{r}<>{g["check"]},1,IF({ok}<>1,0,IF(OR(N(H{r})<>{g["bal"]},N(I{r})<>{g["overdue"]},'
                           f'J{r}&""<>{g["diff"]}&""),1,0))),1)')
    for col in "ABCDEFG":
        c = Su[f"{col}{r}"]; c.font = BLUE; c.fill = INFILL; c.border = BOX
    for col in "HIJK":
        c = Su[f"{col}{r}"]; c.fill = OUTFILL; c.border = BOX
    Su[f"E{r}"].number_format = DATE
    for col in "FHIJ":
        Su[f"{col}{r}"].number_format = GBP
    for col in SH.values():
        Su[f"{col}{r}"].font = GREY
Su.column_dimensions.group(SH["any"], SH[shelp[-1]], hidden=True)
Su.freeze_panes = "B6"
Su.conditional_formatting.add(f"K{S1}:K{S2}", FormulaRule(formula=[f'AND($K{S1}<>"",$K{S1}<>"OK")'], fill=PINK))
Su.conditional_formatting.add(f"J{S1}:J{S2}", FormulaRule(formula=[f'AND(ISNUMBER($J{S1}),$J{S1}<>0)'], fill=AMBER))
Su.conditional_formatting.add(f"I{S1}:I{S2}", FormulaRule(formula=[f'AND(ISNUMBER($I{S1}),$I{S1}>0)'], fill=AMBER))
dv = DataValidation(type="list", formula1=TL, allow_blank=True, showErrorMessage=True, errorTitle="Pick", error="Pick from the list.")
Su.add_data_validation(dv); dv.add(f"C{S1}:C{S2}")
dv = DataValidation(type="whole", operator="between", formula1="0", formula2="365", allow_blank=True,
                    showErrorMessage=True, errorTitle="Days", error="A whole number of days, 0 to 365.")
Su.add_data_validation(dv); dv.add(f"D{S1}:D{S2}")
dv = DataValidation(type="date", operator="between", formula1="36526", formula2="73051", allow_blank=True,
                    showErrorMessage=True, errorTitle="Date", error="Type a date.")
Su.add_data_validation(dv); dv.add(f"E{S1}:E{S2}")
for i, row in enumerate([("Builders merchant (example)", "ACC123", "End of month following", None, D(2026, 11, 30), 2086.20, ""),
                         ("Roofing supplies (example)", "RS-889", "Days after invoice date", 30, D(2026, 11, 30), 2310, ""),
                         ("Plant hire (example)", "", "Days after invoice date", 14, None, None, "Mini digger, scaffold tower")]):
    for j, v in enumerate(row):
        if v not in (None, ""):
            Su.cell(row=S1 + i, column=j + 1, value=v)
Su.print_area = f"A1:K{S2}"
Su.page_setup.orientation = "landscape"; Su.page_setup.fitToWidth = 1; Su.page_setup.fitToHeight = 1
Su.sheet_properties.pageSetUpPr.fitToPage = True

# Invoices formulas
for r in range(I1, I2 + 1):
    g = {h: f"{c}{r}" for h, c in IH.items()}
    Iv[g["any"]] = f'=IFERROR(IF(SUMPRODUCT(LEN(TRIM(A{r}:H{r})))>0,1,0),1)'
    Iv[g["sup#"]] = f'=IF({key(f"B{r}")}="",0,IFERROR(MATCH({esc(key(f"B{r}"))},{sr("name key")},0),0))'
    Iv[g["type"]] = f'=IF(ISERROR(C{r}),"?",IF(TRIM(C{r}&"")="","",IFERROR(INDEX({DK},MATCH({esc(key(f"C{r}"))},{DU},0)),"?")))'
    Iv[g["dispraw"]] = "=" + yn(f"G{r}")
    Iv[g["check"]] = "=" + chain([
        (f"SUMPRODUCT(--ISERROR(A{r}:H{r}))>0", '"ERROR VALUE IN ROW: RETYPE IT"'),
        (f'{g["any"]}=0', '""'),
        (f'TRIM(A{r}&"")=""', '"NO DATE"'),
        (f'OR(NOT(ISNUMBER(A{r})),N(A{r})<36526,N(A{r})>73051)', '"DATE: TYPE A REAL DATE"'),
        (f'{key(f"B{r}")}=""', '"PICK THE SUPPLIER"'),
        (f'{g["sup#"]}=0', '"SUPPLIER NOT ON THE SUPPLIERS TAB"'),
        (f'INDEX({sr("ok")},{g["sup#"]})<>1', '"FIX THIS SUPPLIER\'S ROW FIRST"'),
        (f'{g["type"]}=""', '"PICK A TYPE"'),
        (f'{g["type"]}="?"', '"TYPE NOT IN THE LIST"'),
        (f'TRIM(E{r}&"")=""', '"NO AMOUNT"'),
        (num_bad(f"E{r}"), '"AMOUNT: A NUMBER, 0 OR MORE (CREDITS TOO)"'),
        (date_bad(f"F{r}"), '"DUE DATE: A REAL DATE OR EMPTY"'),
        (f'AND({g["type"]}<>"INV",TRIM(F{r}&"")<>"")', '"DUE DATE IS ONLY FOR INVOICES"'),
        (f'AND(TRIM(F{r}&"")<>"",N(F{r})<INT(N(A{r})))', '"DUE DATE IS BEFORE THE INVOICE DATE"'),
        (f'{g["dispraw"]}<0', '"DISPUTED: YES OR NO"'),
        (f'AND({g["type"]}<>"INV",{g["dispraw"]}=1)', '"ONLY INVOICES CAN BE DISPUTED"'),
    ], '"OK"')
    ok = g["ok"]
    Iv[ok] = f'=IF({g["check"]}="OK",1,0)'
    Iv[g["amt"]] = f'=IF({ok}<>1,0,ROUND(N(E{r}),2))'
    Iv[g["dn"]] = f'=IF({ok}<>1,0,INT(N(A{r})))'
    Iv[g["inasat"]] = f'=IF({ok}<>1,0,IF({g["dn"]}<={AS},1,0))'
    t = f'INDEX({sr("terms")},{g["sup#"]})'; dd = f'INDEX({sr("days")},{g["sup#"]})'
    Iv[g["due"]] = (f'=IF(OR({ok}<>1,{g["type"]}<>"INV"),0,IF(TRIM(F{r}&"")<>"",INT(N(F{r})),'
                    f'IF({t}="EOMF",DATE(YEAR({g["dn"]}),MONTH({g["dn"]})+2,0),IF({t}="MEND",DATE(YEAR({g["dn"]}),MONTH({g["dn"]})+1,0)+{dd},'
                    f'{g["dn"]}+{dd}))))')
    Iv[g["disp"]] = f'=IF(AND({ok}=1,{g["type"]}="INV",{g["dispraw"]}=1),1,0)'
    # oldest first: undisputed invoices take payments and credits first; anything left over goes to disputed ones
    Iv[g["sortkey"]] = f'=ROUND({g["dn"]}+ROW()/100000,5)'
    Iv[g["elig"]] = f'=IF(AND({ok}=1,{g["type"]}="INV",{g["inasat"]}=1),{g["amt"]},0)'
    Iv[g["cum"]] = (f'=IF({g["elig"]}=0,0,SUMIFS({ir("elig")},{ir("sup#")},{g["sup#"]},{ir("disp")},{g["disp"]},'
                    f'{ir("sortkey")},"<="&{g["sortkey"]}))')
    pool = f'INDEX({sr("pool")},{g["sup#"]})'
    avail = f'IF({g["disp"]}=1,MAX(0,{pool}-INDEX({sr("undisp")},{g["sup#"]})),{pool})'
    Iv[g["left"]] = (f'=IF(OR({ok}<>1,{g["type"]}<>"INV",{g["inasat"]}<>1),0,'
                     f'ROUND(MAX(0,MIN({g["amt"]},{g["cum"]}-{avail})),2))')
    Iv[g["refkey"]] = "=" + key(f"D{r}")
    Iv[g["dup"]] = (f'=IF(OR({ok}<>1,{g["type"]}<>"INV",{g["refkey"]}=""),0,IF(COUNTIFS({ir("sup#")},{g["sup#"]},'
                    f'{ir("type")},"INV",{ir("ok")},1,{ir("refkey")},"="&{esc(g["refkey"])})>1,1,0))')
    Iv[g["signed"]] = f'=IF({ok}<>1,0,IF({g["type"]}="INV",{g["amt"]},-{g["amt"]}))'
    L_, U_ = g["left"], g["due"]
    Iv[g["status"]] = "=" + chain([
        (f'{ok}<>1', '""'),
        (f'{g["inasat"]}<>1', '"Dated after the check date: not counted yet"'),
        (f'{g["type"]}="CRN"', '"Credit note: taken off the balance"'),
        (f'{g["type"]}="PAY"', '"Payment: taken off the balance (oldest invoices first)"'),
        (f'AND({g["disp"]}=1,{L_}=0)', '"Disputed (covered by payments or credits)"'),
        (f'{g["disp"]}=1', f'"Disputed: "&TEXT({L_},"£#,##0.00")&" left out of what\'s due"'),
        (f'{L_}=0', '"Cleared"'),
        (f'{U_}<{AS}', f'"OVERDUE "&({AS}-{U_})&" day(s): "&TEXT({L_},"£#,##0.00")&IF({L_}<{g["amt"]}," left (part paid)"," to pay")'),
        (f'{U_}<={AS}+{SOON}', f'"Due "&TEXT({U_},"dd/mm/yyyy")&": "&TEXT({L_},"£#,##0.00")&IF({L_}<{g["amt"]}," left (part paid)"," to pay")'),
    ], f'"Not due yet ("&TEXT({U_},"dd/mm/yyyy")&")"&IF({L_}<{g["amt"]},": "&TEXT({L_},"£#,##0.00")&" left (part paid)","")')
    Iv[g["status"]] = f'={Iv[g["status"]].value[1:]}&IF({g["dup"]}=1," · SAME REF TWICE?","")'
    Iv[g["problem"]] = f'=IF(AND({g["check"]}<>"",{g["check"]}<>"OK"),ROW(),"")'
    Iv[f"I{r}"] = f'=IF({U_}=0,"",{U_})'
    Iv[f"J{r}"] = f'=IF(OR({ok}<>1,{g["type"]}<>"INV",{g["inasat"]}<>1),"",{L_})'
    Iv[f"K{r}"] = f'={g["status"]}'
    Iv[f"L{r}"] = f'={g["check"]}'
    Iv[g["typed over"]] = (f'=IFERROR(IF(OR(L{r}<>{g["check"]},K{r}<>{g["status"]},I{r}&""<>IF({U_}=0,"",{U_})&"",'
                           f'J{r}&""<>IF(OR({ok}<>1,{g["type"]}<>"INV",{g["inasat"]}<>1),"",{L_})&""),1,0),1)')
    for col in "ABCDEFGH":
        c = Iv[f"{col}{r}"]; c.font = BLUE; c.fill = INFILL; c.border = BOX
    for col in "IJKL":
        c = Iv[f"{col}{r}"]; c.fill = OUTFILL; c.border = BOX
    for col in "AFI":
        Iv[f"{col}{r}"].number_format = DATE
    for col in "EJ":
        Iv[f"{col}{r}"].number_format = GBP
    for col in IH.values():
        Iv[f"{col}{r}"].font = GREY
Iv.column_dimensions.group(IH["any"], IH[ihelp[-1]], hidden=True)
Iv.freeze_panes = "A6"
Iv.conditional_formatting.add(f"L{I1}:L{I2}", FormulaRule(formula=[f'AND($L{I1}<>"",$L{I1}<>"OK")'], fill=PINK))
Iv.conditional_formatting.add(f"K{I1}:K{I2}", FormulaRule(formula=[f'OR(LEFT($K{I1},7)="OVERDUE",ISNUMBER(SEARCH("TWICE",$K{I1})))'], fill=PINK))
Iv.conditional_formatting.add(f"K{I1}:K{I2}", FormulaRule(formula=[f'OR(LEFT($K{I1},4)="Due ",LEFT($K{I1},8)="Disputed")'], fill=AMBER))
dv = DataValidation(type="list", formula1=f"{SN}!$A${S1}:$A${S2}", allow_blank=True, showErrorMessage=False)
Iv.add_data_validation(dv); dv.add(f"B{I1}:B{I2}")
dv = DataValidation(type="list", formula1=DL, allow_blank=True, showErrorMessage=True, errorTitle="Pick", error="Pick a type.")
Iv.add_data_validation(dv); dv.add(f"C{I1}:C{I2}")
dv = DataValidation(type="list", formula1=YNL, allow_blank=True, showErrorMessage=True, errorTitle="Pick", error="Yes or No.")
Iv.add_data_validation(dv); dv.add(f"G{I1}:G{I2}")
dv = DataValidation(type="date", operator="between", formula1="36526", formula2="73051", allow_blank=True,
                    showErrorMessage=True, errorTitle="Date", error="Type a date.")
Iv.add_data_validation(dv); dv.add(f"A{I1}:A{I2}"); dv.add(f"F{I1}:F{I2}")
dv = DataValidation(type="decimal", operator="between", formula1="0", formula2="10000000", allow_blank=True,
                    showErrorMessage=True, errorTitle="Amount", error="An amount, 0 or more (credits and payments too).")
Iv.add_data_validation(dv); dv.add(f"E{I1}:E{I2}")
BM = "Builders merchant (example)"; RS = "Roofing supplies (example)"; PH = "Plant hire (example)"
inv_ex = [(D(2026, 10, 5), BM, "Invoice", "BM-1001", 640.00, None, None, "Smith job"),
          (D(2026, 10, 22), BM, "Invoice", "BM-1017", 1206.20, None, None, "Jones re-roof"),
          (D(2026, 11, 14), BM, "Payment", "Bank transfer", 640.00, None, None, ""),
          (D(2026, 11, 18), BM, "Invoice", "BM-1044", 880.00, None, None, "Jones re-roof"),
          (D(2026, 11, 25), BM, "Credit note", "CN-77", 60.00, None, None, "Returned 2 rolls of membrane"),
          (D(2026, 12, 8), BM, "Invoice", "BM-1069", 415.50, None, None, "Patel flat roof"),
          (D(2026, 11, 3), RS, "Invoice", "RS-5521", 1450.00, None, None, "Jones re-roof"),
          (D(2026, 11, 20), RS, "Invoice", "RS-5590", 860.00, None, None, "Patel flat roof"),
          (D(2026, 12, 1), RS, "Invoice", "RS-5633", 320.00, None, "Yes", "Wrong colour ridge tiles"),
          (D(2026, 11, 28), PH, "Invoice", "PH-288", 156.00, None, None, "Tower hire"),
          (D(2026, 12, 12), PH, "Payment", "Card", 156.00, None, None, ""),
          (D(2026, 12, 7), PH, "Invoice", "PH-301", 192.00, None, None, "Mini digger 2 days")]
for i, row in enumerate(inv_ex):
    for j, v in enumerate(row):
        if v not in (None, ""):
            Iv.cell(row=I1 + i, column=j + 1, value=v)
Iv.print_title_rows = "5:5"; Iv.page_setup.orientation = "landscape"
Iv.page_setup.fitToWidth = 1; Iv.page_setup.fitToHeight = 0; Iv.sheet_properties.pageSetUpPr.fitToPage = True

# ---------- Dashboard ----------
Db = wb.create_sheet("Dashboard", 1)
for col, w in zip("ABCDEFGH", [28, 14, 13, 13, 13, 15, 14, 3]):
    Db.column_dimensions[col].width = w
Db["A1"] = '="Suppliers: what you owe"&IF(ISERROR(Settings!B4),"",IF(TRIM(Settings!B4&"")="",""," - "&TRIM(Settings!B4&"")))'
Db["A1"].font = H1
Db["A2"] = '="Checked as at "&TEXT(Settings!$E$5,"dd/mm/yyyy")&". Due soon = in the next "&Settings!$E$6&" days. Disputed invoices are left out of what\'s due."'
Db["A2"].font = GREY
kf = [("Overdue now", f'=SUM({sr("overdue")})'),
      ("Due soon", f'=SUM({sr("soon")})'),
      ("To pay now and soon", "=C4+C5"),
      ("Disputed (left out)", f'=SUM({sr("disputed")})'),
      ("Owed to all suppliers (their view, less any credit)", f'=SUM({sr("bal")})')]
for i, (lab, f_) in enumerate(kf):
    r = 4 + i
    Db[f"A{r}"] = lab; Db[f"C{r}"] = f_; Db[f"C{r}"].number_format = GBP; Db[f"C{r}"].fill = OUTFILL; Db[f"C{r}"].border = BOX
Db["A6"].font = BOLD; Db["C6"].font = BOLD
Db.conditional_formatting.add("C4", FormulaRule(formula=["$C$4>0"], fill=PINK))
Db["A10"] = "SUPPLIERS"; Db["A10"].font = BOLD
for j, h in enumerate(["Supplier", "Balance £\n(their view)", "Overdue £", "Due soon £", "Disputed £", "Statement\ndifference £",
                       "Last payment"], 1):
    c = Db.cell(row=11, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
    c.alignment = Alignment(wrap_text=True, vertical="center")
Db.row_dimensions[11].height = 30
NS = S2 - S1 + 1
for k in range(1, NS + 1):
    r = 11 + k
    srcs = [f"{SN}!$A${S1}:$A${S2}", sr("bal"), sr("overdue"), sr("soon"), sr("disputed"), sr("diff"), sr("lastpay")]
    for j, src in enumerate(srcs, 1):
        c = Db.cell(row=r, column=j)
        if j == 7:
            c.value = f'=IFERROR(IF(INDEX({sr("ok")},{k})<>1,"",IF(INDEX({src},{k})=0,"None",INDEX({src},{k}))),"")'
            c.number_format = DATE
        else:
            c.value = f'=IFERROR(IF(INDEX({sr("ok")},{k})<>1,"",INDEX({src},{k})),"")'
            if j > 1:
                c.number_format = GBP
        c.border = BOX; c.font = SMALLF
Db.conditional_formatting.add(f"F12:F{11 + NS}", FormulaRule(formula=['AND(ISNUMBER($F12),$F12<>0)'], fill=AMBER))
Db.conditional_formatting.add(f"C12:C{11 + NS}", FormulaRule(formula=['AND(ISNUMBER($C12),$C12>0)'], fill=PINK))
CK = 13 + NS
nof = f'IFERROR(SUMPRODUCT((LEN(TRIM({IN}!$A${I1}:$A${I2}&{IN}!$B${I1}:$B${I2}&{IN}!$E${I1}:$E${I2}))>0)*({IN}!$L${I1}:$L${I2}="")),0)'
Db[f"I{CK}"] = ('=IF(Settings!B8<>"All OK","Settings: "&Settings!B8&" ","")'
                f'&IF(COUNTIF({SN}!$K${S1}:$K${S2},"?*")-COUNTIF({SN}!$K${S1}:$K${S2},"OK")>0,"A Suppliers row needs fixing (left out). ","")'
                f'&IF(COUNT({ir("problem")})>0,COUNT({ir("problem")})&" Invoices row(s) need fixing (left out). ","")'
                f'&IF(SUM({ir("dup")})>0,SUM({ir("dup")})&" invoice(s) have the same supplier and reference as another: entered twice? ","")'
                f'&IF(SUMPRODUCT(({sr("ok")}=1)*ISNUMBER({sr("diff")})*({sr("diff")}<>0))>0,SUMPRODUCT(({sr("ok")}=1)*ISNUMBER({sr("diff")})*({sr("diff")}<>0))&" supplier statement(s) don\'t match your records: see the amber figures. ","")'
                f'&IF(SUMPRODUCT(({sr("ok")}=1)*({sr("bal")}<0))>0,"A supplier balance is in credit (minus): they owe you, or a payment or credit was typed twice. ","")'
                f'&IF(SUMPRODUCT(({ir("ok")}=1)*({ir("inasat")}=0))>0,SUMPRODUCT(({ir("ok")}=1)*({ir("inasat")}=0))&" row(s) dated after the check date (not counted yet). ","")'
                f'&IF(OR(ROWS({IN}!$A$1:$A${I2})<>{I2},ROWS({SN}!$A$1:$A${S2})<>{S2}),"Rows were inserted or deleted on Suppliers or Invoices: undo it (Ctrl+Z). To empty a row, select its yellow cells and press Delete. ","")'
                f'&IF(SUM({sr("typed over")})+SUM({ir("typed over")})+IFERROR(IF(OR(C4<>SUM({sr("overdue")}),C5<>SUM({sr("soon")}),'
                f'C6<>C4+C5,C7<>SUM({sr("disputed")}),C8<>SUM({sr("bal")}),SUM(C12:C{11 + NS})<>SUM({sr("overdue")}),'
                f'SUM(B12:B{11 + NS})<>SUM({sr("bal")}),SUM(D12:D{11 + NS})<>SUM({sr("soon")})),1,0),1)>0,"A green (worked-out) cell has been typed over: copy the formula back from the row above. ","")'
                f'&IF({nof}>0,"An Invoices row has lost its formulas: copy a working row\'s formulas over it. ","")'
                f'&IF(COUNTA({IN}!$A${I2 + 1}:$H$1048576)>0,"Something is typed below row {I2} on Invoices: it is left out. ","")')
Db[f"I{CK}"].font = GREY; Db.column_dimensions["I"].hidden = True
Db[f"A{CK}"] = "CHECKS"; Db[f"A{CK}"].font = BOLD; Db[f"A{CK}"].alignment = Alignment(vertical="top")
Db.merge_cells(f"B{CK}:G{CK + 1}")
Db[f"B{CK}"] = f'=IF(I{CK}="","All OK",TRIM(I{CK}))'; Db[f"B{CK}"].font = BOLD; Db[f"B{CK}"].border = BOX
Db[f"B{CK}"].alignment = Alignment(wrap_text=True, vertical="top")
Db.row_dimensions[CK].height = 60; Db.row_dimensions[CK + 1].height = 60
Db.conditional_formatting.add(f"B{CK}", FormulaRule(formula=[f'$B${CK}<>"All OK"'], fill=PINK))
PL = CK + 3
Db[f"A{PL}"] = "INVOICES ROWS TO FIX"; Db[f"A{PL}"].font = BOLD
for k in range(1, 9):
    rr = f"SMALL({ir('problem')},{k})"
    Db[f"A{PL + k}"] = f'=IF(COUNT({ir("problem")})<{k},"","Row "&{rr}&": "&INDEX({IN}!$L:$L,{rr}))'
    Db[f"A{PL + k}"].font = Font(name=F, size=9, color="C00000")
Db[f"A{PL + 9}"] = f'=IF(COUNT({ir("problem")})>8,"...and "&(COUNT({ir("problem")})-8)&" more: see the Check column","")'
Db[f"A{PL + 10}"] = "Not accounting or legal advice: it adds up what you type. Check against the supplier's paperwork."
Db[f"A{PL + 10}"].font = GREY
Db.print_area = f"A1:G{PL + 10}"
Db.page_setup.orientation = "portrait"; Db.page_setup.fitToWidth = 1; Db.page_setup.fitToHeight = 1
Db.sheet_properties.pageSetUpPr.fitToPage = True

for ws_ in wb.worksheets:
    ws_.page_setup.paperSize = 9
wb.move_sheet("Lists", offset=10)
wb.active = 0
wb.save(OUT)


def dyn(sheet, anycol, r1, r2, ncols):
    q = f"'{sheet}'"
    return (f"OFFSET({q}!$A$1,0,0,MAX({r1},SUMPRODUCT(MAX(({q}!${anycol}${r1}:${anycol}${r2}=1)*ROW({q}!${anycol}${r1}:${anycol}${r2})))),{ncols})")


names_ = {"Invoices": dyn("Invoices", IH["any"], I1, I2, 12)}
tmp = OUT + ".tmp"
with zipfile.ZipFile(OUT) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
    for item in zin.infolist():
        data = zin.read(item.filename)
        if item.filename == "xl/workbook.xml":
            x = data.decode("utf-8")
            dn = "".join(f'<definedName name="_xlnm.Print_Area" localSheetId="{wb.sheetnames.index(sh_)}">'
                         + f.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("'", "&apos;")
                         + "</definedName>" for sh_, f in names_.items())
            x = re.sub(r'<definedName name="_xlnm.Print_Area" localSheetId="(%s)">[^<]*</definedName>'
                       % "|".join(str(wb.sheetnames.index(sh_)) for sh_ in names_), "", x)
            x = x.replace("<definedNames>", "<definedNames>" + dn, 1) if "<definedNames>" in x else \
                x.replace("</sheets>", "</sheets><definedNames>" + dn + "</definedNames>", 1)
            data = x.encode("utf-8")
        zout.writestr(item, data)
shutil.move(tmp, OUT)
print("saved", OUT)
