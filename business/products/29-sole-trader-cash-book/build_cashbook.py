"""Build product 29: Sole Trader Cash Book with Self Assessment categories (UK roofers / trades).
Run: python3 build_cashbook.py -> Sole-Trader-Cash-Book-UK.xlsx, then recalc with the xlsx skill's recalc.py.
Box numbers checked against HMRC SA103F 2026 (gov.uk, fetched 19 Dec 2026): 15 turnover, 16 other income, 17-30 expenses,
31 total expenses, 32-45 disallowable, 46 total disallowable, 47/48 net profit/loss, 81 CIS deductions."""
import datetime as dt
import os
import shutil
import zipfile
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
from openpyxl.utils import get_column_letter as CL_

OUT = os.environ.get("OUT_XLSX") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "Sole-Trader-Cash-Book-UK.xlsx")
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
R1, R2 = 6, 1505          # transactions (1,500)
TODAY = "Settings!$B$6"; YS = "Settings!$B$8"; YE = "Settings!$B$9"
# (category, SA103F box or 0, kind) kind: IN income, OUT expense box, CAP equipment, CISPAY CIS paid over to HMRC,
# PERS personal / not an expense, OWNIN money in that isn't income, TRANS transfer
CATS = [("Work done / sales (box 15)", 15, "IN"),
        ("Other business income (box 16)", 16, "IN"),
        ("VAT repayment from HMRC (box 16, only if you record amounts with VAT)", 16, "IN"),
        ("Materials and goods for jobs (box 17)", 17, "OUT"),
        ("Subcontractors (box 18)", 18, "OUT"),
        ("Wages and staff costs (box 19)", 19, "OUT"),
        ("Van, fuel and travel (box 20)", 20, "OUT"),
        ("Rent, rates, power and insurance (box 21)", 21, "OUT"),
        ("Repairs and maintenance of equipment (box 22)", 22, "OUT"),
        ("Phone, stationery and office (box 23)", 23, "OUT"),
        ("Advertising and entertaining (box 24; entertaining isn't allowable)", 24, "OUT"),
        ("Loan and finance interest only (box 25)", 25, "OUT"),
        ("Bank and card charges (box 26)", 26, "OUT"),
        ("Accountant and professional fees (box 28)", 28, "OUT"),
        ("Other business expenses (box 30)", 30, "OUT"),
        ("VAT paid to HMRC (box 30, only if you record amounts with VAT)", 30, "OUT"),
        ("Tools, van or equipment bought (shown separately)", 0, "CAP"),
        ("CIS you took off subcontractors, paid to HMRC (already in box 18)", 0, "CISPAY"),
        ("Personal spending / drawings (not an expense)", 0, "PERS"),
        ("Your own tax and National Insurance paid (not an expense)", 0, "PERS"),
        ("Loan repayment, the loan part (not an expense)", 0, "PERS"),
        ("Own money put into the business (not income)", 0, "OWNIN"),
        ("Loan received (not income)", 0, "OWNIN"),
        ("Tax refund from HMRC, e.g. CIS repayment (not income)", 0, "OWNIN"),
        ("Transfer between your own accounts", 0, "TRANS")]
NC = len(CATS)
BOXES = [(17, "Cost of goods bought for resale or goods used"), (18, "Construction industry – payments to subcontractors"),
         (19, "Wages, salaries and other staff costs"), (20, "Car, van and travel expenses"),
         (21, "Rent, rates, power and insurance costs"), (22, "Repairs and maintenance of property and equipment"),
         (23, "Phone, fax, stationery and other office costs"), (24, "Advertising and business entertainment costs"),
         (25, "Interest on bank and other loans"), (26, "Bank, credit card and other financial charges"),
         (27, "Irrecoverable debts written off"), (28, "Accountancy, legal and other professional fees"),
         (29, "Depreciation and loss or profit on sale of assets"), (30, "Other business expenses")]
PAY = ["Bank", "Card", "Cash", "Other"]


def key(x):
    return f'IF(ISERROR({x}),"",UPPER(TRIM(SUBSTITUTE({x}&"","\u00a0"," "))))'


def chain(tests, final):
    out = final
    for t, m in reversed(tests):
        out = f"IF({t},{m},{out})"
    return out


def money_bad(c):
    return f'OR(AND(TRIM({c}&"")<>"",NOT(ISNUMBER({c}))),N({c})<0)'


wb = Workbook()
# ---------- Start Here ----------
s = wb.active; s.title = "Start Here"; s.column_dimensions["A"].width = 120
lines = [
    ("Sole Trader Cash Book (UK roofers and trades) – one tax year", H1),
    ("Record the money that comes in and goes out of the business, sort each line into the categories of the self-employment", NORM),
    ("pages of the Self Assessment tax return, and see the totals by box, the profit so far and a month-by-month table.", NORM),
    ("", NORM),
    ("HOW TO USE", BOLD),
    ("1. 'Settings': your business name and the tax year (type the year it starts: 2026 means 6 April 2026 to 5 April 2027).", NORM),
    ("2. 'Money in and out': one row per payment, in date order or not. Pick a category, then type the amount in ONE column:", NORM),
    ("   'Money in' for money received, or 'Money out' for money paid. Amounts are what actually moved, e.g. what hit the bank.", NORM),
    ("   • Paid under CIS? Type what you received in 'Money in' and the CIS the contractor took off in 'CIS taken off'.", NORM),
    ("     Turnover counts both, and the CIS adds up for the return.", NORM),
    ("   • You pay subcontractors under CIS? Category 'Subcontractors': what you paid them in 'Money out' and the CIS you took off", NORM),
    ("     in 'CIS taken off', so box 18 shows the full amount. When you pay that CIS over to HMRC, use 'CIS you took off", NORM),
    ("     subcontractors, paid to HMRC': it isn't counted again, and the Dashboard shows how much you've taken off and paid over.", NORM),
    ("   • Part personal (e.g. a phone you also use privately, or client entertaining)? Type the whole amount in 'Money out' and", NORM),
    ("     the part that isn't allowable in 'Not allowable part' (for entertaining, all of it).", NORM),
    ("   • Refunds: a supplier refunds you? Use the same expense category with the amount in 'Money in': it reduces that box.", NORM),
    ("     You refund a customer? Use 'Work done / sales' with the amount in 'Money out': it reduces turnover.", NORM),
    ("   • Drawings, your own tax payments, loan repayments, money you put in, loans received, tax refunds (e.g. a CIS repayment)", NORM),
    ("     and transfers between your accounts have their own categories: they're kept out of income and expenses.", NORM),
    ("     Loan interest goes in box 25; the loan itself doesn't.", NORM),
    ("   • Tools, a van or equipment: use 'Tools, van or equipment bought'. gov.uk says under the cash basis equipment such as", NORM),
    ("     tools and vans is usually claimed as a normal allowable expense, but cars have different rules (capital allowances).", NORM),
    ("     It's shown separately so you or your accountant can decide; the Dashboard shows the profit both ways.", NORM),
    ("     Selling old tools or a van you claimed for? Tell your accountant: the money may count as business income.", NORM),
    ("3. 'Dashboard': income, expenses box by box, profit, CIS, the short-form figures, a month-by-month table, and anything", NORM),
    ("   that needs fixing. Rows dated outside the tax year are left out and counted.", NORM),
    ("Use a new copy of the file for each tax year. Use the empty rows; don't insert rows above the first one (the Dashboard", NORM),
    ("warns if you do). To remove a row, select its yellow cells and press Delete. Don't type over the green cells.", NORM),
    ("", NORM),
    ("COLOUR KEY", BOLD),
    ("Blue text on yellow = type here.   Green = worked out.   'Check' says OK or what's wrong; rows that are not OK are left out", NORM),
    ("of every total until they're fixed. The example rows are made up: delete them before you start.", NORM),
    ("", NORM),
    ("GOOD TO KNOW (not tax advice – check with HMRC guidance or an accountant)", BOLD),
    ("• This is a cash basis record (money when it actually comes in or goes out). gov.uk calls the cash basis 'the standard", NORM),
    ("  way' for sole traders; you can choose traditional accounting instead. If you do, ask your accountant before relying on this.", NORM),
    ("• Box numbers are from HMRC's 2026 forms (for 2025-26): the full form SA103F, and the short form SA103S for turnover under", NORM),
    ("  £90,000. Check them against the form for your year. On the full form, boxes 17–30 are the total including any not", NORM),
    ("  allowable part, and boxes 32–45 show that part again (HMRC's notes). The Dashboard shows both forms' figures.", NORM),
    ("  Boxes 27 and 29 aren't used in a cash basis record.", NORM),
    ("• Capital allowances, losses, other adjustments and your tax bill are NOT worked out here.", NORM),
    ("• VAT: this file doesn't do VAT returns. HMRC's notes say that if you record amounts including VAT, VAT you pay to HMRC", NORM),
    ("  goes in box 30 and a VAT repayment in box 16: there are categories for both. Ask your accountant which way to record.", NORM),
    ("• Making Tax Digital for Income Tax (gov.uk, checked Dec 2026): if your self-employment plus property income is over £50,000", NORM),
    ("  (2024-25), MTD applies from 6 April 2026; over £30,000 (2025-26) from 6 April 2027; over £20,000 (2026-27) from 6 April 2028.", NORM),
    ("  MTD means digital records and quarterly updates sent with HMRC-recognised software: this spreadsheet can't send them on", NORM),
    ("  its own (you'd need bridging software). Check 'Find out if and when you need to use Making Tax Digital' on gov.uk.", NORM),
    ("• Keep your receipts and records for at least 5 years after the 31 January filing deadline for the tax year (gov.uk).", NORM),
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
for col, h, w in (("A", "Category", 52), ("B", "Box", 6), ("C", "Kind", 8), ("D", "h: key", 10), ("F", "Paid by", 10)):
    Ls[f"{col}1"] = h; Ls[f"{col}1"].font = BOLD; Ls.column_dimensions[col].width = w
for i, (c, b, k) in enumerate(CATS, 2):
    Ls[f"A{i}"] = c; Ls[f"B{i}"] = b; Ls[f"C{i}"] = k
    Ls[f"D{i}"] = "=" + key(f"A{i}"); Ls[f"D{i}"].font = GREY
for i, p in enumerate(PAY, 2):
    Ls[f"F{i}"] = p
Ls["H1"] = "These lists drive the drop-downs and the box totals: don't change them."; Ls["H1"].font = GREY
Ls.sheet_state = "hidden"
CLR = f"Lists!$A$2:$A${NC + 1}"; CKR = f"Lists!$D$2:$D${NC + 1}"
CBOX = f"Lists!$B$2:$B${NC + 1}"; CKIND = f"Lists!$C$2:$C${NC + 1}"; PL = f"Lists!$F$2:$F${len(PAY) + 1}"

# ---------- Settings ----------
S = wb.create_sheet("Settings")
S.column_dimensions["A"].width = 40; S.column_dimensions["B"].width = 24; S.column_dimensions["C"].width = 70
S["A1"] = "Settings"; S["A1"].font = H1
for r, lab, val, fmt, note in ((4, "Business name (optional)", "Example Roofing", "@", ""),
                               (5, "Test date (normally leave blank)", None, DATE,
                                "Only for trying the file: a date here freezes 'today'. Clear it for real use."),
                               (7, "Tax year starts in (year)", 2026, "0", "2026 = 6 April 2026 to 5 April 2027.")):
    S[f"A{r}"] = lab; S[f"A{r}"].font = BOLD
    c = S[f"B{r}"]; c.value = val; c.font = BLUE; c.fill = INFILL; c.border = BOX; c.number_format = fmt
    S[f"C{r}"] = note; S[f"C{r}"].font = GREY
S["A6"] = "Today used"; S["A6"].font = BOLD
S["B6"] = '=IF(ISNUMBER(B5),INT(B5),TODAY())'; S["B6"].number_format = DATE
S["E7"] = '=IFERROR(IF(AND(ISNUMBER(B7),B7>=2020,B7<=2040,INT(B7)=B7),B7,2026),2026)'; S["E7"].font = GREY
S["A8"] = "Tax year from"; S["A9"] = "Tax year to"
S["B8"] = "=DATE(E7,4,6)"; S["B9"] = "=DATE(E7+1,4,5)"
for c in ("B6", "B8", "B9"):
    S[c].number_format = DATE; S[c].fill = OUTFILL; S[c].border = BOX
S.column_dimensions["E"].hidden = True
S["D11"] = ('=IF(ISERROR(B5),"Test date: error value, clear it. ",IF(AND(TRIM(B5&"")<>"",OR(NOT(ISNUMBER(B5)),N(B5)<36526,N(B5)>73051)),"Test date: type a date or leave blank. ",""))'
            '&IF(ISERROR(B7),"Tax year: error value, retype it (2026 is used until you do). ",IF(E7<>B7,"Tax year: type the year it starts, e.g. 2026 (2026 is used until you do). ",""))')
S["D11"].font = GREY; S.column_dimensions["D"].hidden = True
S["A11"] = "CHECKS"; S["A11"].font = BOLD
S["B11"] = '=IF(D11="","All OK",TRIM(D11))'; S["B11"].font = BOLD; S["B11"].border = BOX
S.merge_cells("B11:C11"); S["B11"].alignment = Alignment(wrap_text=True, vertical="top"); S.row_dimensions[11].height = 30
S.conditional_formatting.add("B11", FormulaRule(formula=['$B$11<>"All OK"'], fill=PINK))
for rng_, kw in (("B5", dict(type="date", operator="between", formula1="36526", formula2="73051", error="Type a date, or leave blank.")),
                 ("B7", dict(type="whole", operator="between", formula1="2020", formula2="2040", error="Type the year the tax year starts, e.g. 2026."))):
    dv = DataValidation(allow_blank=True, showErrorMessage=True, errorTitle="Check", **kw)
    S.add_data_validation(dv); dv.add(rng_)
S.print_area = "A1:C11"
S.page_setup.orientation = "landscape"; S.page_setup.fitToWidth = 1; S.page_setup.fitToHeight = 1
S.sheet_properties.pageSetUpPr.fitToPage = True

# ---------- Money in and out ----------
T = wb.create_sheet("Money in and out")
TN = "'Money in and out'"
T["A1"] = "Money in and out"; T["A1"].font = H1
T["A2"] = ('="Tax year "&TEXT(Settings!B8,"dd/mm/yyyy")&" to "&TEXT(Settings!B9,"dd/mm/yyyy")&". One row per payment; '
           'type the amount in Money in OR Money out, never both. Refunds: same category, the other column."')
T["A2"].font = GREY
th = ["Date", "Description", "Customer / supplier", "Category (pick)", "Money in £", "CIS taken\noff £",
      "Money out £", "Not allowable\npart £", "Paid by", "Receipt / invoice ref", "Notes",
      "Box", "Income for\nthe box £", "Expense for\nthe box £", "In this\ntax year?", "Check"]
widths = [12, 30, 22, 40, 12, 13, 12, 12, 9, 16, 18, 6, 12, 12, 9, 34]
for j, (h, w) in enumerate(zip(th, widths), 1):
    c = T.cell(row=5, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
    c.alignment = Alignment(wrap_text=True, vertical="center"); T.column_dimensions[c.column_letter].width = w
T.row_dimensions[5].height = 32
helpers = ["any", "cat#", "kind", "box", "ok", "in year", "month", "gross in", "allowable", "disallow", "cap", "pers out",
           "own in", "check", "problem key", "typed over", "cis", "net in", "net out", "total exp", "cis subs", "cis paid"]
HC = {h: CL_(17 + i) for i, h in enumerate(helpers)}       # Q ...
for h, col in HC.items():
    T[f"{col}5"] = "h: " + h; T[f"{col}5"].font = GREY


def tr(h):
    col = HC.get(h, h)
    return f"{TN}!${col}${R1}:${col}${R2}"


for r in range(R1, R2 + 1):
    g = {h: f"{c}{r}" for h, c in HC.items()}
    T[g["any"]] = f'=IFERROR(IF(SUMPRODUCT(LEN(TRIM(A{r}:K{r})))>0,1,0),1)'
    T[g["cat#"]] = f'=IF(ISERROR(D{r}),0,IF(TRIM(D{r}&"")="",0,IFERROR(MATCH(TRUE,INDEX({CKR}={key(f"D{r}")},0),0),0)))'
    T[g["kind"]] = f'=IF({g["cat#"]}=0,"",INDEX({CKIND},{g["cat#"]}))'
    kd = g["kind"]
    bx = f'INDEX({CBOX},{g["cat#"]})'
    hasin = f'TRIM(E{r}&"")<>""'; hasout = f'TRIM(G{r}&"")<>""'
    T[g["check"]] = "=" + chain([
        (f"SUMPRODUCT(--ISERROR(A{r}:K{r}))>0", '"ERROR VALUE IN ROW: RETYPE IT"'),
        (f'{g["any"]}=0', '""'),
        (f'TRIM(A{r}&"")=""', '"NO DATE"'),
        (f'OR(NOT(ISNUMBER(A{r})),N(A{r})<36526,N(A{r})>73051)', '"DATE: TYPE A REAL DATE"'),
        (f'TRIM(D{r}&"")=""', '"PICK A CATEGORY"'),
        (f'{g["cat#"]}=0', '"CATEGORY NOT IN LIST"'),
        (money_bad(f"E{r}"), '"MONEY IN: A NUMBER, 0 OR MORE"'),
        (money_bad(f"F{r}"), '"CIS TAKEN OFF: A NUMBER, 0 OR MORE"'),
        (money_bad(f"G{r}"), '"MONEY OUT: A NUMBER, 0 OR MORE"'),
        (money_bad(f"H{r}"), '"NOT ALLOWABLE PART: A NUMBER, 0 OR MORE"'),
        (f"AND({hasin},{hasout})", '"MONEY IN OR MONEY OUT, NOT BOTH (USE TWO ROWS)"'),
        (f"AND(NOT({hasin}),NOT({hasout}))", '"TYPE AN AMOUNT IN MONEY IN OR MONEY OUT"'),
        (f'AND({hasin},OR({kd}="CAP",{kd}="CISPAY",{kd}="PERS"))', '"THIS CATEGORY IS FOR MONEY OUT"'),
        (f'AND({hasout},{kd}="OWNIN")', '"THIS CATEGORY IS FOR MONEY IN"'),
        (f'AND(N(F{r})>0,NOT(OR(AND({bx}=15,{hasin}),AND({bx}=18,{hasout}))))',
         '"CIS TAKEN OFF: ONLY ON WORK DONE (MONEY IN) OR SUBCONTRACTOR (MONEY OUT) ROWS"'),
        (f'AND(N(H{r})>0,NOT(AND({hasout},OR({kd}="OUT",{kd}="CAP"))))', '"NOT ALLOWABLE PART: ONLY ON EXPENSE OR EQUIPMENT ROWS WITH MONEY OUT"'),
        (f"N(H{r})>N(G{r})", '"NOT ALLOWABLE PART IS MORE THAN MONEY OUT"'),
    ], '"OK"')
    T[f"P{r}"] = f'={g["check"]}'
    ok = g["ok"]
    T[ok] = f'=IF({g["check"]}="OK",1,0)'
    T[g["in year"]] = f'=IF({ok}<>1,0,IF(AND(INT(A{r})>={YS},INT(A{r})<={YE}),1,0))'
    iy = g["in year"]
    T[g["box"]] = f'=IF({ok}<>1,0,{bx})'
    # 1 = April ... 12 = March, 13 = 1-5 April at the end of the tax year
    T[g["month"]] = f'=IF({iy}<>1,0,IF(INT(A{r})>=DATE(Settings!$E$7+1,4,1),13,MOD(MONTH(A{r})-4,12)+1))'
    gin = f'ROUND(N(E{r})+N(F{r})-N(G{r}),2)'          # income rows: a customer refund (money out) reduces it
    tex = f'ROUND(N(G{r})+N(F{r})-N(E{r}),2)'          # expense rows: CIS kept back from a sub adds, a supplier refund reduces
    T[g["gross in"]] = f'=IF(AND({iy}=1,{kd}="IN"),{gin},0)'
    T[g["cis"]] = f'=IF(AND({iy}=1,{kd}="IN",{g["box"]}=15),ROUND(N(F{r}),2),0)'
    T[g["total exp"]] = f'=IF(AND({iy}=1,{kd}="OUT"),{tex},0)'
    T[g["disallow"]] = f'=IF(AND({iy}=1,{kd}="OUT"),ROUND(N(H{r}),2),0)'
    T[g["allowable"]] = f'={g["total exp"]}-{g["disallow"]}'
    T[g["cis subs"]] = f'=IF(AND({iy}=1,{kd}="OUT",{g["box"]}=18),ROUND(N(F{r}),2),0)'
    T[g["cis paid"]] = f'=IF(AND({iy}=1,{kd}="CISPAY"),ROUND(N(G{r}),2),0)'
    T[g["cap"]] = f'=IF(AND({iy}=1,{kd}="CAP"),ROUND(N(G{r})-N(H{r}),2),0)'
    T[g["pers out"]] = f'=IF(AND({iy}=1,{kd}="PERS"),ROUND(N(G{r}),2),0)'
    T[g["own in"]] = f'=IF(AND({iy}=1,{kd}="OWNIN"),ROUND(N(E{r}),2),0)'
    T[g["net in"]] = f'=IF({iy}=1,ROUND(N(E{r}),2),0)'
    T[g["net out"]] = f'=IF({iy}=1,ROUND(N(G{r}),2),0)'
    T[f"L{r}"] = f'=IF(OR({ok}<>1,{g["box"]}=0),"",{g["box"]})'
    T[f"M{r}"] = f'=IF(AND({ok}=1,{kd}="IN"),{gin},"")'
    T[f"N{r}"] = f'=IF(AND({ok}=1,{kd}="OUT"),{tex},"")'
    T[f"O{r}"] = f'=IF({ok}<>1,"",IF({iy}=1,"Yes","NO: LEFT OUT"))'
    T[g["problem key"]] = f'=IF(AND({g["check"]}<>"",{g["check"]}<>"OK"),ROW(),"")'
    T[g["typed over"]] = (f'=IFERROR(IF(P{r}<>{g["check"]},1,IF({ok}<>1,0,IF(OR(N(M{r})<>IF({kd}="IN",{gin},0),'
                          f'N(N{r})<>IF({kd}="OUT",{tex},0)),1,0))),1)')
    for col in "ABCDEFGHIJK":
        c = T[f"{col}{r}"]; c.font = BLUE; c.fill = INFILL; c.border = BOX
    for col in "LMNOP":
        c = T[f"{col}{r}"]; c.fill = OUTFILL; c.border = BOX; c.alignment = Alignment(wrap_text=True, vertical="top")
    T[f"A{r}"].number_format = DATE
    for col in "EFGHMN":
        T[f"{col}{r}"].number_format = GBP
    for col in HC.values():
        T[f"{col}{r}"].font = GREY
T.column_dimensions.group(HC["any"], HC[helpers[-1]], hidden=True)
T.freeze_panes = "B6"
T.conditional_formatting.add(f"P{R1}:P{R2}", FormulaRule(formula=[f'AND($P{R1}<>"",$P{R1}<>"OK")'], fill=PINK))
T.conditional_formatting.add(f"O{R1}:O{R2}", FormulaRule(formula=[f'LEFT($O{R1},2)="NO"'], fill=AMBER))
for rng_, src, msg in ((f"D{R1}:D{R2}", CLR, "Pick a category from the list."), (f"I{R1}:I{R2}", PL, "Pick: Bank, Card, Cash or Other.")):
    dv = DataValidation(type="list", formula1=src, allow_blank=True, showErrorMessage=True, errorTitle="Pick", error=msg)
    T.add_data_validation(dv); dv.add(rng_)
dv = DataValidation(type="date", operator="between", formula1="36526", formula2="73051", allow_blank=True,
                    showErrorMessage=True, errorTitle="Date", error="Type a date, e.g. 14/04/2026.")
T.add_data_validation(dv); dv.add(f"A{R1}:A{R2}")
dv = DataValidation(type="decimal", operator="between", formula1="0", formula2="10000000", allow_blank=True,
                    showErrorMessage=True, errorTitle="Amount", error="Type an amount, 0 or more (no minus signs).")
T.add_data_validation(dv); dv.add(f"E{R1}:H{R2}")
C = {c: c for c, _, _ in CATS}
def CAT(name):
    return [c for c, _, _ in CATS if c.startswith(name)][0]


ex = [(D(2026, 4, 10), "Re-roof 7 Oak Lane (final)", "Mr E Example", CAT("Work done"), 4000, 1000, None, None, "Bank", "INV-101"),
      (D(2026, 4, 14), "Tiles and battens", "Example Merchants", CAT("Materials"), None, None, 1250, None, "Card", "R-5521"),
      (D(2026, 4, 20), "Fuel", "Example Fuel", CAT("Van, fuel"), None, None, 85, None, "Card", "R-5530"),
      (D(2026, 4, 28), "Mobile phone (30% personal)", "Example Mobile", CAT("Phone"), None, None, 40, 12, "Bank", "DD"),
      (D(2026, 5, 2), "Gutter repair 3 Church St", "Mr D Example", CAT("Work done"), 180, None, None, None, "Cash", "INV-102"),
      (D(2026, 5, 6), "Labourer, CIS 20% taken off", "A Example", CAT("Subcontractors"), None, 140, 560, None, "Bank", "PAY-01"),
      (D(2026, 6, 19), "CIS taken off A Example in May, paid to HMRC", "HMRC", CAT("CIS you took off"), None, None, 140, None, "Bank", "CIS-MAY"),
      (D(2026, 5, 15), "Drawings", "", CAT("Personal spending"), None, None, 1500, None, "Bank", ""),
      (D(2026, 5, 20), "New ladder", "Example Tools", CAT("Tools, van"), None, None, 320, None, "Card", "R-5602"),
      (D(2026, 5, 31), "Bank charges", "Example Bank", CAT("Bank and card"), None, None, 8.5, None, "Bank", ""),
      (D(2026, 3, 30), "Invoice paid late (last tax year)", "Mrs A Example", CAT("Work done"), 600, None, None, None, "Bank", "INV-099")]
for i, row in enumerate(ex):
    for j, v in enumerate(row):
        if v not in (None, ""):
            T.cell(row=R1 + i, column=j + 1, value=v)
T.print_title_rows = "5:5"; T.page_setup.orientation = "landscape"
T.page_setup.fitToWidth = 1; T.page_setup.fitToHeight = 0; T.sheet_properties.pageSetUpPr.fitToPage = True

# ---------- Dashboard ----------
Db = wb.create_sheet("Dashboard", 1)
for col, w in zip("ABCDEFG", [62, 16, 16, 16, 3, 3, 80]):
    Db.column_dimensions[col].width = w


def money(cell, bold=False):
    c = Db[cell]; c.number_format = GBP; c.fill = OUTFILL; c.border = BOX
    if bold:
        c.font = BOLD


Db["A1"] = '="Cash Book"&IF(ISERROR(Settings!B4),"",IF(TRIM(Settings!B4&"")="",""," - "&TRIM(Settings!B4&"")))'
Db["A1"].font = H1
Db["A2"] = '="Tax year "&TEXT(Settings!B8,"dd/mm/yyyy")&" to "&TEXT(Settings!B9,"dd/mm/yyyy")&".  Today: "&TEXT(Settings!B6,"dd/mm/yyyy")'
Db["A2"].font = GREY
Db["A4"] = "INCOME (full form SA103F)"; Db["A4"].font = BOLD
for r, lab, fml in ((5, "Box 15  Turnover (work done, including CIS taken off)", f'=SUMPRODUCT(({tr("box")}=15)*{tr("gross in")})'),
                    (6, "Box 16  Any other business income", f'=SUMPRODUCT(({tr("box")}=16)*{tr("gross in")})'),
                    (7, "Total business income", "=B5+B6")):
    Db[f"A{r}"] = lab; Db[f"B{r}"] = fml; money(f"B{r}", r == 7)
EH = 9
Db[f"A{EH}"] = "EXPENSES (full form SA103F box numbers)"; Db[f"A{EH}"].font = BOLD
for j, h in enumerate(["Box", "Total £\n(boxes 17–30)", "Not allowable £\n(boxes 32–45)", "Allowable £"], 1):
    c = Db.cell(row=EH + 1, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
    c.alignment = Alignment(wrap_text=True, vertical="center")
Db.row_dimensions[EH + 1].height = 30
for i, (b, lab) in enumerate(BOXES):
    r = EH + 2 + i
    Db[f"A{r}"] = f"Box {b}  {lab}"
    Db[f"B{r}"] = f'=SUMPRODUCT(({tr("box")}={b})*{tr("total exp")})'
    Db[f"C{r}"] = f'=SUMPRODUCT(({tr("box")}={b})*{tr("disallow")})'
    Db[f"D{r}"] = f"=B{r}-C{r}"
    for col in "ABCD":
        Db[f"{col}{r}"].border = BOX
    for col in "BCD":
        Db[f"{col}{r}"].number_format = GBP
TT = EH + 2 + len(BOXES)
Db[f"A{TT}"] = "Box 31 total expenses  /  box 46 total not allowable  /  allowable"; Db[f"A{TT}"].font = BOLD
for col in "BCD":
    Db[f"{col}{TT}"] = f"=SUM({col}{EH + 2}:{col}{TT - 1})"; money(f"{col}{TT}", True)
PR = TT + 2
Db[f"A{PR}"] = "PROFIT (before capital allowances and any other adjustments)"; Db[f"A{PR}"].font = BOLD
Db[f"A{PR + 1}"] = (f'=IF(ROUND(B7-B{TT},2)>=0,"Box 47  Net profit (box 15 + box 16 minus box 31)",'
                    f'"Box 48  Net loss (box 31 minus (box 15 + box 16))")')
Db[f"B{PR + 1}"] = f"=ABS(ROUND(B7-B{TT},2))"
Db[f"A{PR + 2}"] = "Profit with the not allowable part added back (box 47 + box 46)"
Db[f"B{PR + 2}"] = f"=ROUND(B7-D{TT},2)"
Db[f"A{PR + 3}"] = "...or if the equipment bought (below) counts as an expense"
Db[f"B{PR + 3}"] = f"=ROUND(B{PR + 2}-B{PR + 14},2)"
Db[f"A{PR + 4}"] = "Box 81  Total CIS deductions taken off your income"
Db[f"B{PR + 4}"] = f'=SUM({tr("cis")})'
for r in range(PR + 1, PR + 5):
    money(f"B{r}", r in (PR + 1, PR + 2))
SF = PR + 6
Db[f"A{SF}"] = "SHORT FORM SA103S (turnover under £90,000: total allowable expenses in one figure)"; Db[f"A{SF}"].font = BOLD
for r, lab, fml in ((SF + 1, "Box 9  Turnover", "=B5"), (SF + 2, "Box 10  Any other business income", "=B6"),
                    (SF + 3, "Box 20  Total allowable expenses", f"=D{TT}"),
                    (SF + 4, f'=IF(ROUND(B7-D{TT},2)>=0,"Box 21  Net profit","Box 22  Net loss")', f"=ABS(ROUND(B7-D{TT},2))"),
                    (SF + 5, "Box 38  Total CIS deductions taken off your income", f"=B{PR + 4}")):
    Db[f"A{r}"] = lab; Db[f"B{r}"] = fml; money(f"B{r}", r == SF + 4)
NE = SF + 7
Db[f"A{NE}"] = "NOT INCOME OR EXPENSES (shown so everything adds up)"; Db[f"A{NE}"].font = BOLD
assert NE + 1 == PR + 14
other = [(NE + 1, "Tools, van or equipment bought, business part (see Start Here)", f'=SUM({tr("cap")})'),
         (NE + 2, "CIS you took off subcontractors (in box 18)", f'=SUM({tr("cis subs")})'),
         (NE + 3, "CIS paid over to HMRC (this year's rows)", f'=SUM({tr("cis paid")})'),
         (NE + 4, "Personal spending, drawings, own tax and NI, loan repayments", f'=SUM({tr("pers out")})'),
         (NE + 5, "Own money, loans received and tax refunds", f'=SUM({tr("own in")})'),
         (NE + 6, "Transfers between your own accounts (in / out)",
          f'=TEXT(SUMPRODUCT(({tr("kind")}="TRANS")*{tr("net in")}),"£#,##0.00")&" in  /  "&TEXT(SUMPRODUCT(({tr("kind")}="TRANS")*{tr("net out")}),"£#,##0.00")&" out"')]
for r, lab, fml in other:
    Db[f"A{r}"] = lab; Db[f"B{r}"] = fml; money(f"B{r}")
Db[f"C{NE + 3}"] = f'=IF(ROUND(B{NE + 2}-B{NE + 3},2)=0,"",IF(B{NE + 2}>B{NE + 3},"Not paid over yet: "&TEXT(B{NE + 2}-B{NE + 3},"£#,##0.00"),"Paid more than taken off: "&TEXT(B{NE + 3}-B{NE + 2},"£#,##0.00")&" (last year\'s?)"))'
Db[f"C{NE + 3}"].font = SMALLF
CK = NE + 8
Db[f"A{CK}"] = "ROWS"; Db[f"A{CK}"].font = BOLD
rows_ = [(CK + 1, "Rows used (of {:,})".format(R2 - R1 + 1), f'=SUM({tr("any")})'),
         (CK + 2, "Rows with a problem (left out of every total)", f'=COUNT({tr("problem key")})'),
         (CK + 3, "Rows dated outside this tax year (left out)", f'=SUMPRODUCT({tr("ok")}*(1-{tr("in year")}))'),
         (CK + 4, "Money out rows with no receipt / invoice ref",
          f'=SUMPRODUCT({tr("in year")}*(({tr("kind")}="OUT")+({tr("kind")}="CAP"))*({tr("net out")}>0)*(LEN(TRIM({TN}!$J${R1}:$J${R2}&""))=0))')]
for r, lab, fml in rows_:
    Db[f"A{r}"] = lab; Db[f"B{r}"] = fml; Db[f"B{r}"].fill = OUTFILL; Db[f"B{r}"].border = BOX
Db.conditional_formatting.add(f"B{CK + 2}", FormulaRule(formula=[f"$B${CK + 2}>0"], fill=PINK))
Db.conditional_formatting.add(f"B{CK + 3}:B{CK + 4}", FormulaRule(formula=[f"B{CK + 3}>0"], fill=AMBER))
CH = CK + 6
nof = f'IFERROR(SUMPRODUCT((LEN(TRIM({TN}!$A${R1}:$A${R2}&{TN}!$D${R1}:$D${R2}&{TN}!$E${R1}:$E${R2}&{TN}!$G${R1}:$G${R2}))>0)*({TN}!$P${R1}:$P${R2}="")),0)'
Db[f"J{CH}"] = ('=IF(Settings!B11<>"All OK","Settings: "&Settings!B11&" ","")'
                '&IF(ISNUMBER(Settings!B5),"Today is fixed at "&TEXT(Settings!B5,"dd/mm/yyyy")&" by the test date in Settings: clear it for real use. ","")'
                f'&IF(ROWS({TN}!$A$1:$A${R2})>{R2},"Rows were inserted on Money in and out: an inserted row has no formulas. Delete it again and use the empty rows. ","")'
                f'&IF(SUM({tr("typed over")})>0,"A green (worked-out) cell has been typed over on Money in and out: copy the formula back from the row above. ","")'
                f'&IF(COUNT({tr("problem key")})>0,COUNT({tr("problem key")})&" row(s) need fixing and are left out of every total (list in column G of this tab). ","")'
                f'&IF({nof}>0,"A row has lost its formulas: copy a working row\'s formulas over it. ","")'
                f'&IF(SUM({tr("any")})>{R2 - R1 + 1 - 50},"Money in and out is nearly full: start a new copy for the next tax year. ","")'
                f'&IF(COUNTA({TN}!$A${R2 + 1}:$K$5000)>0,"Something is typed below row {R2}: it is left out. ","")')
Db[f"J{CH}"].font = GREY; Db.column_dimensions["J"].hidden = True
Db[f"A{CH}"] = "CHECKS"; Db[f"A{CH}"].font = BOLD; Db[f"A{CH}"].alignment = Alignment(vertical="top")
Db.merge_cells(f"B{CH}:D{CH}"); Db.row_dimensions[CH].height = 45
Db[f"B{CH}"] = f'=IF(J{CH}="","All OK",TRIM(J{CH}))'; Db[f"B{CH}"].font = BOLD; Db[f"B{CH}"].border = BOX
Db[f"B{CH}"].alignment = Alignment(wrap_text=True, vertical="top")
Db.conditional_formatting.add(f"B{CH}", FormulaRule(formula=[f'$B${CH}<>"All OK"'], fill=PINK))
Db[f"A{CH + 1}"] = "Not tax advice: capital allowances, losses and the tax bill aren't worked out here."
Db[f"A{CH + 1}"].font = GREY
MH = CH + 3
Db[f"A{MH}"] = "MONTH BY MONTH (business income and allowable expenses)"; Db[f"A{MH}"].font = BOLD
for j, h in enumerate(["Month", "Income £", "Expenses £", "Profit £"], 1):
    c = Db.cell(row=MH + 1, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
for m in range(1, 14):
    r = MH + 1 + m
    if m < 13:
        Db[f"A{r}"] = f'=TEXT(DATE(Settings!$E$7+IF({m}>9,1,0),MOD({m}+2,12)+1,1),"mmmm yyyy")'
    else:
        Db[f"A{r}"] = '="1-5 April "&(Settings!$E$7+1)'
    Db[f"B{r}"] = f'=SUMPRODUCT(({tr("month")}={m})*{tr("gross in")})'
    Db[f"C{r}"] = f'=SUMPRODUCT(({tr("month")}={m})*{tr("allowable")})'
    Db[f"D{r}"] = f"=B{r}-C{r}"
    for col in "ABCD":
        Db[f"{col}{r}"].border = BOX
    for col in "BCD":
        Db[f"{col}{r}"].number_format = GBP
r = MH + 15
Db[f"A{r}"] = "Total"; Db[f"B{r}"] = f"=SUM(B{MH + 2}:B{MH + 14})"; Db[f"C{r}"] = f"=SUM(C{MH + 2}:C{MH + 14})"; Db[f"D{r}"] = f"=B{r}-C{r}"
for col in "ABCD":
    Db[f"{col}{r}"].font = BOLD; Db[f"{col}{r}"].border = BOX
for col in "BCD":
    Db[f"{col}{r}"].number_format = GBP
LASTD = r
NPL = 25
Db["G4"] = "ROWS TO FIX"; Db["G4"].font = BOLD
for k in range(1, NPL + 1):
    rr = f"SMALL({tr('problem key')},{k})"
    Db[f"G{4 + k}"] = (f'=IF(COUNT({tr("problem key")})<{k},"","Row "&{rr}&": "&IFERROR(TRIM(INDEX({TN}!$B:$B,{rr})&""),"")'
                       f'&"  -  "&INDEX({TN}!${HC["check"]}:${HC["check"]},{rr}))')
    Db[f"G{4 + k}"].font = Font(name=F, size=9, color="C00000")
Db[f"G{5 + NPL}"] = f'=IF(COUNT({tr("problem key")})>{NPL},"...and "&(COUNT({tr("problem key")})-{NPL})&" more: see the Check column","")'
Db.print_area = f"A1:D{LASTD}"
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


names = {"Money in and out": dyn("Money in and out", HC["any"], R1, R2, 16)}
tmp = OUT + ".tmp"
with zipfile.ZipFile(OUT) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
    for item in zin.infolist():
        data = zin.read(item.filename)
        if item.filename == "xl/workbook.xml":
            x = data.decode("utf-8")
            dn = "".join(f'<definedName name="_xlnm.Print_Area" localSheetId="{wb.sheetnames.index(sh)}">'
                         + f.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("'", "&apos;")
                         + "</definedName>" for sh, f in names.items())
            x = x.replace("<definedNames>", "<definedNames>" + dn, 1) if "<definedNames>" in x else \
                x.replace("</sheets>", "</sheets><definedNames>" + dn + "</definedNames>", 1)
            data = x.encode("utf-8")
        zout.writestr(item, data)
shutil.move(tmp, OUT)
print("saved", OUT)
