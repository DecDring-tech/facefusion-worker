"""Build product 34: 13-Week Cash Flow Forecast for Trades (UK).
Run: python3 build_cashflow.py -> 13-Week-Cash-Flow-Forecast-Trades.xlsx, then recalc with the xlsx skill's recalc.py.
Money in (with how sure: Confirmed / Likely / Hopeful) and money out, one-off or repeating (weekly, every 4 weeks, monthly),
spread into 13 weeks; week-end bank balance with confirmed + likely money in, and with confirmed only; lowest balance, weeks
below your buffer and over your overdraft limit; a balance chart. No tax rules worked out."""
import datetime as dt
import os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side, Protection
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
from openpyxl.utils import get_column_letter as CL_
from openpyxl.chart import LineChart, Reference

OUT = os.environ.get("OUT_XLSX") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "13-Week-Cash-Flow-Forecast-Trades.xlsx")
F = "Arial"
BLUE = Font(name=F, color="0000FF"); BOLD = Font(name=F, bold=True); NORM = Font(name=F)
H1 = Font(name=F, bold=True, size=16, color="1F3864"); H2 = Font(name=F, bold=True, color="FFFFFF")
GREY = Font(name=F, italic=True, color="595959", size=9); SMALLF = Font(name=F, size=9)
HFILL = PatternFill("solid", fgColor="1F3864"); INFILL = PatternFill("solid", fgColor="FFF2CC")
OUTFILL = PatternFill("solid", fgColor="E2EFDA"); PINK = PatternFill("solid", fgColor="FFC7CE")
AMBER = PatternFill("solid", fgColor="FFE699")
thin = Side(style="thin", color="BFBFBF"); BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
GBP = '£#,##0.00;-£#,##0.00;-'; GBP0 = '£#,##0;-£#,##0;-'; DATE = 'dd/mm/yyyy'
D = dt.date
R1, R2 = 6, 305           # rows on Money in / Money out (300 each)
NW = 13
WS = "Settings!$E$5"       # week 1 start (clean)
SURE = [("Confirmed", "CONF"), ("Likely", "LIKE"), ("Hopeful", "HOPE")]
FREQ = [("One-off", "ONE"), ("Weekly", "WK"), ("Every 2 weeks", "2WK"), ("Every 4 weeks", "4WK"), ("Monthly", "MON")]
OTYPES = ["Materials", "Wages", "Subcontractors", "Van, fuel and travel", "Loan or finance", "Rent", "Self Assessment tax",
          "VAT", "CIS paid to HMRC", "Insurance", "Phone and software", "Drawings (you)", "Other"]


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


def lookup(c, keys_col, labels_key_col):
    return (f'IF(ISERROR({c}),"?",IF(TRIM({c}&"")="","",IFERROR(INDEX({keys_col},MATCH(SUBSTITUTE(SUBSTITUTE({key(c)},"*","~*"),"?","~?"),'
            f'{labels_key_col},0)),"?")))')


wb = Workbook()
s = wb.active; s.title = "Start Here"; s.column_dimensions["A"].width = 120
lines = [
    ("13-Week Cash Flow Forecast – will there be enough in the bank each week?", H1),
    ("For trades and small businesses: big payments in and out land in different weeks. This shows each week's bank balance", NORM),
    ("for the next 13 weeks (about 3 months), so you can see a tight week coming and move a payment or chase a customer.", NORM),
    ("", NORM),
    ("HOW TO USE", BOLD),
    ("1. 'Settings': your business name, the first day of week 1 (empty = today), what's in the bank at the", NORM),
    ("   start of week 1, your overdraft limit (0 if none) and the lowest balance you're comfortable with (your buffer).", NORM),
    ("2. 'Money in': each payment you expect: date, who from, amount, how sure (Confirmed, Likely or Hopeful) and whether it", NORM),
    ("   repeats (weekly, every 2 or 4 weeks, or monthly, with an optional end date). The date of a repeat is its first one.", NORM),
    ("3. 'Money out': each bill: date due, who to, amount, type (optional) and whether it repeats. Wages, finance, fuel, tax,", NORM),
    ("   VAT, drawings, supplier accounts: everything that leaves the bank.", NORM),
    ("4. 'Dashboard': money in and out week by week, each week's closing balance, the lowest point, and a chart.", NORM),
    ("Update it every week: change the start date, type the real bank balance, and move any payment that didn't arrive.", NORM),
    ("Use the empty rows; don't insert or delete rows. To empty a row, select its yellow cells and press Delete.", NORM),
    ("To move a row: copy it, paste it, then clear the old one. Don't cut or drag rows (a cut row is flagged).", NORM),
    ("The green (worked-out) cells are locked so they can't be typed over by accident (Review > Unprotect Sheet; no password).", NORM),
    ("", NORM),
    ("COLOUR KEY", BOLD),
    ("Blue text on yellow = type here.   Green = worked out.   Pink = needs fixing (left out), or over your overdraft limit.", NORM),
    ("Amber = worth a look (below your buffer, or a date before week 1).", NORM),
    ("The example rows are made up: clear their yellow cells (select, press Delete) before you start.", NORM),
    ("", NORM),
    ("HOW IT WORKS", BOLD),
    ("• Week 1 starts on the date in Settings; each week is 7 days. Anything dated after week 13 isn't shown.", NORM),
    ("• Two balances: one counts Confirmed and Likely money in, the other counts Confirmed only (the careful view).", NORM),
    ("  Hopeful money is shown but never counted. A row with a pink Check is LEFT OUT until you fix it.", NORM),
    ("• Balances are at the END of each week. A bill early in a week can take you over your limit before money due later that", NORM),
    ("  week arrives: 'Look at' says 'Mid-week dip risk' when the week's money out could do that. Check the dates in that week.", NORM),
    ("• Monthly repeats fall on the same day each month (the 31st becomes the last day in shorter months).", NORM),
    ("• A one-off dated before week 1 is left out and flagged: if it's still coming, give it a new date.", NORM),
    ("• It only adds up what you type. It isn't accounting, tax or lending advice, and it doesn't connect to your bank.", NORM),
    ("  Tax and VAT dates and amounts: check gov.uk or your accountant.", NORM),
    ("", NORM),
    ("• Made for desktop Microsoft Excel. Uses only long-standing functions and no macros. Not tested in Google Sheets or Numbers.", NORM),
    ("Made with the help of AI. The formulas were checked against an independent calculation of the example.", GREY),
]
for i, (t, f) in enumerate(lines, 1):
    s.cell(row=i, column=1, value=t).font = f
s.page_setup.orientation = "portrait"; s.page_setup.fitToWidth = 1; s.page_setup.fitToHeight = 1
s.sheet_properties.pageSetUpPr.fitToPage = True
s.print_area = f"A1:A{len(lines)}"

# Lists
Ls = wb.create_sheet("Lists")
Ls["A1"] = "Sure"; Ls["D1"] = "Repeats"; Ls["G1"] = "Type out"
for i, (t, k) in enumerate(SURE, 2):
    Ls[f"A{i}"] = t; Ls[f"B{i}"] = k; Ls[f"C{i}"] = "=" + key(f"A{i}")
for i, (t, k) in enumerate(FREQ, 2):
    Ls[f"D{i}"] = t; Ls[f"E{i}"] = k; Ls[f"F{i}"] = "=" + key(f"D{i}")
for i, t in enumerate(OTYPES, 2):
    Ls[f"G{i}"] = t; Ls[f"H{i}"] = "=" + key(f"G{i}")
Ls.sheet_state = "hidden"
SL = f"Lists!$A$2:$A${len(SURE) + 1}"; SK = f"Lists!$B$2:$B${len(SURE) + 1}"; SU = f"Lists!$C$2:$C${len(SURE) + 1}"
FL = f"Lists!$D$2:$D${len(FREQ) + 1}"; FK = f"Lists!$E$2:$E${len(FREQ) + 1}"; FU = f"Lists!$F$2:$F${len(FREQ) + 1}"
OL = f"Lists!$G$2:$G${len(OTYPES) + 1}"; OU = f"Lists!$H$2:$H${len(OTYPES) + 1}"

# Settings
S = wb.create_sheet("Settings")
S.column_dimensions["A"].width = 38; S.column_dimensions["B"].width = 18; S.column_dimensions["C"].width = 80
S["A1"] = "Settings"; S["A1"].font = H1
S["A4"] = "Business name"; S["B4"] = "Example Roofing"
S["A5"] = "Week 1 starts on (empty = today)"; S["B5"] = D(2026, 12, 21)
S["A6"] = "In the bank at the start of week 1 £"; S["B6"] = 3200
S["C6"] = '="Your balance at the start of "&TEXT(E5,"ddd dd/mm/yyyy")&", before anything dated that day or later (minus if overdrawn)."'
S["A7"] = "Overdraft limit £ (0 if none)"; S["B7"] = 2000
S["A8"] = "Lowest balance you're comfortable with £"; S["B8"] = 1000
S["C8"] = "Your buffer. Weeks below it go amber."
S["E3"] = "Used (hidden)"
S["E5"] = '=IF(ISERROR(B5),INT(TODAY()),IF(AND(ISNUMBER(B5),B5>=36526,B5<=73051),INT(B5),INT(TODAY())))'
S["E6"] = '=IF(ISERROR(B6),0,IF(ISNUMBER(B6),ROUND(B6,2),0))'
S["E7"] = '=IF(ISERROR(B7),0,IF(AND(ISNUMBER(B7),B7>=0),ROUND(B7,2),0))'
S["E8"] = '=IF(ISERROR(B8),0,IF(ISNUMBER(B8),ROUND(B8,2),0))'
S.column_dimensions["E"].hidden = True
for c in ("B4", "B5", "B6", "B7", "B8"):
    S[c].font = BLUE; S[c].fill = INFILL; S[c].border = BOX; S[c].protection = Protection(locked=False)
S["B5"].number_format = DATE; S["E5"].number_format = DATE
for c in ("B6", "B7", "B8"):
    S[c].number_format = GBP
for c in ("C6", "C8"):
    S[c].font = GREY
S["A10"] = "CHECKS"; S["A10"].font = BOLD
S["B10"] = "=" + chain([
    ("OR(ISERROR(B5),ISERROR(B6),ISERROR(B7),ISERROR(B8))", '"ERROR VALUE: RETYPE IT"'),
    (date_bad("B5"), '"WEEK 1 START: A REAL DATE OR EMPTY"'),
    ('TRIM(B6&"")=""', '"TYPE WHAT\'S IN THE BANK (0 IF NOTHING)"'),
    ('NOT(ISNUMBER(B6))', '"BANK BALANCE: A NUMBER"'),
    ('TRIM(B7&"")=""', '"OVERDRAFT LIMIT: TYPE 0 IF NONE"'),
    (num_bad("B7"), '"OVERDRAFT LIMIT: A NUMBER, 0 OR MORE"'),
    ('AND(TRIM(B8&"")<>"",NOT(ISNUMBER(B8)))', '"BUFFER: A NUMBER"'),
    ('N(B6)<-N(B7)', '"YOU\'RE ALREADY OVER THE OVERDRAFT LIMIT"'),
], '"All OK"')
S["B10"].font = BOLD
S.conditional_formatting.add("B10", FormulaRule(formula=['$B$10<>"All OK"'], fill=PINK))
dv = DataValidation(type="date", operator="between", formula1="36526", formula2="73051", allow_blank=True,
                    showErrorMessage=True, errorTitle="Date", error="Type a date, or leave it empty.")
S.add_data_validation(dv); dv.add("B5")
S.print_area = "A1:C10"
OPEN = "Settings!$E$6"; LIMIT = "Settings!$E$7"; BUF = "Settings!$E$8"


def week_amt(r, j, dcol="A", acol="C", fk=None, ucol="F"):
    """Amount of row r falling in week j (1..13). fk = helper cell with ONE/WK/4WK/MON."""
    ws = f"({WS}+{7 * (j - 1)})"; we = f"({WS}+{7 * (j - 1) + 6})"
    d0 = f"INT(N({dcol}{r}))"; U = f'IF(TRIM({ucol}{r}&"")="",99999,INT(N({ucol}{r})))'; amt = f"ROUND(N({acol}{r}),2)"
    one = f"IF(AND({d0}>={ws},{d0}<={we}),{amt},0)"

    def step(n):
        occ = f"({d0}+{n}*IF({d0}>={ws},0,INT(({ws}-{d0}+{n - 1})/{n})))"
        return f"IF(AND({occ}<={we},{occ}<={U}),{amt},0)"
    k = f"MAX(0,(YEAR({ws})-YEAR({d0}))*12+MONTH({ws})-MONTH({d0}))"

    def mday(kk):
        return f"DATE(YEAR({d0}),MONTH({d0})+{kk},MIN(DAY({d0}),DAY(DATE(YEAR({d0}),MONTH({d0})+{kk}+1,0))))"
    c1 = mday(k); c2 = mday(f"({k}+1)")
    c = f"IF({c1}<{ws},{c2},{c1})"
    mon = f"IF(AND({c}>={d0},{c}>={ws},{c}<={we},{c}<={U}),{amt},0)"
    return f'IF({fk}="ONE",{one},IF({fk}="WK",{step(7)},IF({fk}="2WK",{step(14)},IF({fk}="4WK",{step(28)},IF({fk}="MON",{mon},0)))))'


def protect(ws_):
    """Lock formula cells (no password) so they can't be typed over by accident; yellow cells stay unlocked."""
    p_ = ws_.protection
    p_.sheet = True; p_.formatColumns = False; p_.formatRows = False; p_.formatCells = False; p_.sort = False; p_.autoFilter = False


def make_sheet(name, is_in):
    W = wb.create_sheet(name)
    W["A1"] = name; W["A1"].font = H1
    W["A2"] = ('="Week 1 starts "&TEXT(Settings!$E$5,"dd/mm/yyyy")&"; week 13 ends "&TEXT(Settings!$E$5+90,"dd/mm/yyyy")&'
               '". For a repeat, the date is its first one."')
    W["A2"].font = GREY
    if is_in:
        hd = ["Date expected", "From (customer / job)", "Amount £", "How sure? (pick)", "Repeats? (pick)", "Repeats until\n(optional)",
              "Notes", "In the 13 weeks £", "Check"]
        wd = [13, 28, 12, 15, 15, 13, 24, 14, 34]
    else:
        hd = ["Date due", "To (who / what)", "Amount £", "Type (optional)", "Repeats? (pick)", "Repeats until\n(optional)",
              "Notes", "In the 13 weeks £", "Check"]
        wd = [13, 28, 12, 20, 15, 13, 24, 14, 34]
    for j, (h, w) in enumerate(zip(hd, wd), 1):
        c = W.cell(row=5, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
        c.alignment = Alignment(wrap_text=True, vertical="center"); W.column_dimensions[c.column_letter].width = w
    W.row_dimensions[5].height = 32
    hl = ["any", "sure", "freq", "moved", "check", "ok", "early", "problem", "typed over"] + [f"w{j}" for j in range(1, NW + 1)]
    Hc = {h: CL_(11 + i) for i, h in enumerate(hl)}
    for h, col in Hc.items():
        W[f"{col}5"] = "h: " + h; W[f"{col}5"].font = GREY
    for r in range(R1, R2 + 1):
        g = {h: f"{c}{r}" for h, c in Hc.items()}
        W[g["any"]] = f'=IFERROR(IF(SUMPRODUCT(LEN(TRIM(A{r}:G{r})))>0,1,0),1)'
        if is_in:
            W[g["sure"]] = "=" + lookup(f"D{r}", SK, SU)
        else:
            W[g["sure"]] = f'=IF(ISERROR(D{r}),"?",IF(TRIM(D{r}&"")="","",IF(ISNUMBER(MATCH(SUBSTITUTE(SUBSTITUTE({key(f"D{r}")},"*","~*"),"?","~?"),{OU},0)),"OUT","?")))'
        W[g["freq"]] = "=" + lookup(f"E{r}", FK, FU)
        W[g["moved"]] = ("=IFERROR(IF(AND(" + ",".join(f"ROW({c}{r})=ROW(),COLUMN({c}{r})={i}" for i, c in enumerate("ABCDEFG", 1))
                         + "),0,1),1)")
        tests = [
            (f'{g["moved"]}<>0', '"ROW WAS CUT OR DRAGGED: UNDO IT (CTRL+Z)"'),
            (f"SUMPRODUCT(--ISERROR(A{r}:G{r}))>0", '"ERROR VALUE IN ROW: RETYPE IT"'),
            (f'{g["any"]}=0', '""'),
            (f'TRIM(A{r}&"")=""', '"NO DATE"'),
            (f'OR(NOT(ISNUMBER(A{r})),N(A{r})<36526,N(A{r})>73051)', '"DATE: TYPE A REAL DATE"'),
            (f'TRIM(C{r}&"")=""', '"NO AMOUNT"'),
            (num_bad(f"C{r}"), '"AMOUNT: A NUMBER, 0 OR MORE"'),
            (f'{g["sure"]}=""' if is_in else None, '"PICK HOW SURE"'),
            (f'{g["sure"]}="?"' if is_in else None, '"HOW SURE: PICK FROM THE LIST"'),
            (f'{g["freq"]}="?"', '"REPEATS: PICK FROM THE LIST"'),
            (date_bad(f"F{r}"), '"REPEATS UNTIL: A REAL DATE OR EMPTY"'),
            (f'AND(TRIM(F{r}&"")<>"",N(F{r})<INT(N(A{r})))', '"REPEATS UNTIL IS BEFORE THE FIRST DATE"'),
        ]
        W[g["check"]] = "=" + chain([t for t in tests if t[0]], '"OK"')
        ok = g["ok"]
        W[ok] = f'=IF({g["check"]}="OK",1,0)'
        fk = f'IF({g["freq"]}="","ONE",{g["freq"]})'
        W[g["early"]] = f'=IF({ok}<>1,0,IF(AND({fk}="ONE",INT(N(A{r}))<{WS}),1,0))'
        for j in range(1, NW + 1):
            W[g[f"w{j}"]] = f'=IF({ok}<>1,0,{week_amt(r, j, fk=fk)})'
        tot = f'SUM({g["w1"]}:{g[f"w{NW}"]})'
        W[f"H{r}"] = f'=IF({ok}<>1,"",{tot})'
        W[f"I{r}"] = f'=IF({g["early"]}=1,"BEFORE WEEK 1: LEFT OUT (NEW DATE IF STILL DUE)",{g["check"]})'
        W[g["problem"]] = f'=IF(AND({g["check"]}<>"",{g["check"]}<>"OK"),ROW(),"")'
        W[g["typed over"]] = (f'=IFERROR(IF(OR(I{r}<>IF({g["early"]}=1,"BEFORE WEEK 1: LEFT OUT (NEW DATE IF STILL DUE)",{g["check"]}),'
                              f'H{r}&""<>IF({ok}<>1,"",{tot})&""),1,0),1)')
        for col in "ABCDEFG":
            c = W[f"{col}{r}"]; c.font = BLUE; c.fill = INFILL; c.border = BOX; c.protection = Protection(locked=False)
        for col in "HI":
            c = W[f"{col}{r}"]; c.fill = OUTFILL; c.border = BOX
        for col in "AF":
            W[f"{col}{r}"].number_format = DATE
        for col in "CH":
            W[f"{col}{r}"].number_format = GBP
        for col in Hc.values():
            W[f"{col}{r}"].font = GREY
    W.column_dimensions.group(Hc["any"], Hc[f"w{NW}"], hidden=True)
    W.freeze_panes = "A6"
    W.conditional_formatting.add(f"I{R1}:I{R2}", FormulaRule(formula=[f'LEFT($I{R1},6)="BEFORE"'], fill=AMBER))
    W.conditional_formatting.add(f"I{R1}:I{R2}", FormulaRule(formula=[f'AND($I{R1}<>"",$I{R1}<>"OK")'], fill=PINK))
    for rng_, src in ((f"D{R1}:D{R2}", SL if is_in else OL), (f"E{R1}:E{R2}", FL)):
        dv = DataValidation(type="list", formula1=src, allow_blank=True, showErrorMessage=True, errorTitle="Pick", error="Pick from the list.")
        W.add_data_validation(dv); dv.add(rng_)
    dv = DataValidation(type="date", operator="between", formula1="36526", formula2="73051", allow_blank=True,
                        showErrorMessage=True, errorTitle="Date", error="Type a date.")
    W.add_data_validation(dv); dv.add(f"A{R1}:A{R2}"); dv.add(f"F{R1}:F{R2}")
    dv = DataValidation(type="decimal", operator="between", formula1="0", formula2="100000000", allow_blank=True,
                        showErrorMessage=True, errorTitle="Amount", error="An amount, 0 or more.")
    W.add_data_validation(dv); dv.add(f"C{R1}:C{R2}")
    W.print_title_rows = "5:5"; W.page_setup.orientation = "landscape"
    W.page_setup.fitToWidth = 1; W.page_setup.fitToHeight = 0; W.sheet_properties.pageSetUpPr.fitToPage = True
    W.print_area = f"A1:I{R2}"
    protect(W)
    return W, Hc


MI, HI_ = make_sheet("Money in", True)
MO, HO_ = make_sheet("Money out", False)
ex_in = [(D(2026, 12, 23), "Smith re-roof: final payment", 4800, "Confirmed", None, None, "Invoice sent"),
         (D(2027, 1, 8), "Jones: leak repair", 650, "Likely", None, None, ""),
         (D(2027, 1, 15), "Patel flat roof: deposit", 1500, "Confirmed", None, None, ""),
         (D(2027, 1, 29), "Patel flat roof: balance", 3900, "Likely", None, None, ""),
         (D(2027, 2, 5), "Brown: gutters", 420, "Hopeful", None, None, "Quote sent"),
         (D(2027, 1, 4), "Small repairs (average)", 300, "Likely", "Weekly", None, ""),
         (D(2027, 3, 12), "Retention release (Green job)", 1200, "Hopeful", None, None, ""),
         (D(2026, 12, 10), "Old invoice: Taylor", 380, "Likely", None, None, "Late payer"),
         (D(2027, 2, 12), "Wilson re-roof: stage 1", 4500, "Confirmed", None, None, "Agreed in contract"),
         (D(2027, 2, 26), "Wilson re-roof: final", 4000, "Likely", None, None, ""),
         (D(2027, 3, 5), "Ahmed: chimney and leadwork", 2800, "Likely", None, None, "")]
ex_out = [(D(2026, 12, 24), "Labourer wages", 650, "Wages", "Weekly", None, ""),
          (D(2027, 1, 1), "Van finance", 320, "Loan or finance", "Monthly", None, ""),
          (D(2026, 12, 21), "Fuel", 90, "Van, fuel and travel", "Weekly", None, ""),
          (D(2026, 12, 31), "Builders merchant account", 2100, "Materials", None, None, ""),
          (D(2027, 1, 31), "Builders merchant account", 1650, "Materials", None, None, ""),
          (D(2027, 2, 28), "Builders merchant account", 1400, "Materials", None, None, ""),
          (D(2027, 1, 31), "Self Assessment (example figure)", 4200, "Self Assessment tax", None, None, "Ask your accountant"),
          (D(2027, 1, 15), "Insurance", 85, "Insurance", "Monthly", None, ""),
          (D(2027, 1, 5), "Phone and software", 45, "Phone and software", "Monthly", None, ""),
          (D(2026, 12, 28), "Drawings", 400, "Drawings (you)", "Weekly", None, "")]
for W, ex in ((MI, ex_in), (MO, ex_out)):
    for i, row in enumerate(ex):
        for j, v in enumerate(row):
            if v not in (None, ""):
                W.cell(row=R1 + i, column=j + 1, value=v)


def col_range(W, Hc, h):
    c = Hc[h]
    return f"'{W.title}'!${c}${R1}:${c}${R2}"


# Dashboard
Db = wb.create_sheet("Dashboard", 1)
for col, w in zip("ABCDEFGHI", [13, 13, 13, 13, 13, 15, 15, 12, 46]):
    Db.column_dimensions[col].width = w
Db["A1"] = '="Cash flow: next 13 weeks"&IF(ISERROR(Settings!B4),"",IF(TRIM(Settings!B4&"")="",""," - "&TRIM(Settings!B4&"")))'
Db["A1"].font = H1
Db["A2"] = ('="From "&TEXT(Settings!$E$5,"dd/mm/yyyy")&". In the bank at the start: "&TEXT(Settings!$E$6,"£#,##0.00")&'
            '". Overdraft limit: "&TEXT(Settings!$E$7,"£#,##0")&". Buffer: "&TEXT(Settings!$E$8,"£#,##0")&"."')
Db["A2"].font = GREY
hdr = ["Week\nstarting", "Money in\nconfirmed £", "Money in\nlikely £", "Money out £", "Net £\n(conf. + likely)",
       "Balance at\nweek end £", "Balance if only\nconfirmed £", "Hopeful £\n(not counted)", "Look at"]
for j, h in enumerate(hdr, 1):
    c = Db.cell(row=4, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
    c.alignment = Alignment(wrap_text=True, vertical="center")
Db.row_dimensions[4].height = 32
for j in range(1, NW + 1):
    r = 4 + j
    wcol_in = col_range(MI, HI_, f"w{j}"); sure = col_range(MI, HI_, "sure"); wcol_out = col_range(MO, HO_, f"w{j}")
    Db[f"A{r}"] = f"={WS}+{7 * (j - 1)}"; Db[f"A{r}"].number_format = DATE
    Db[f"B{r}"] = f'=SUMPRODUCT(({sure}="CONF")*{wcol_in})'
    Db[f"C{r}"] = f'=SUMPRODUCT(({sure}="LIKE")*{wcol_in})'
    Db[f"D{r}"] = f"=SUM({wcol_out})"
    Db[f"E{r}"] = f"=B{r}+C{r}-D{r}"
    Db[f"F{r}"] = f"={OPEN}+SUM($E$5:E{r})" if j == 1 else f"=F{r - 1}+E{r}"
    Db[f"G{r}"] = f"={OPEN}+B{r}-D{r}" if j == 1 else f"=G{r - 1}+B{r}-D{r}"
    Db[f"H{r}"] = f'=SUMPRODUCT(({sure}="HOPE")*{wcol_in})'
    prev = OPEN if j == 1 else f"F{r - 1}"; prevg = OPEN if j == 1 else f"G{r - 1}"
    Db[f"I{r}"] = (f'=MID(IF(F{r}<-{LIMIT},", OVER LIMIT",IF(F{r}<0,", Overdrawn",IF(F{r}<{BUF},", Below buffer","")))'
                   f'&IF(AND(F{r}>=-{LIMIT},G{r}<-{LIMIT}),", Over limit if likely is late","")'
                   f'&IF(AND(F{r}>=-{LIMIT},{prev}-D{r}<-{LIMIT}),", Mid-week dip risk",""),3,200)')
    Db[f"L{r}"] = (f'=IFERROR(IF(OR(A{r}<>{WS}+{7 * (j - 1)},B{r}<>SUMPRODUCT(({sure}="CONF")*{wcol_in}),'
                   f'C{r}<>SUMPRODUCT(({sure}="LIKE")*{wcol_in}),D{r}<>SUM({wcol_out}),E{r}<>B{r}+C{r}-D{r},'
                   f'F{r}<>{prev}+E{r},G{r}<>{prevg}+B{r}-D{r},H{r}<>SUMPRODUCT(({sure}="HOPE")*{wcol_in})),1,0),1)')
    for col in "ABCDEFGHI":
        c = Db[f"{col}{r}"]; c.border = BOX; c.font = SMALLF
    for col in "BCDEFGH":
        Db[f"{col}{r}"].number_format = GBP0
TT = 5 + NW
Db[f"A{TT}"] = "Total"; Db[f"A{TT}"].font = BOLD
for col in "BCDEH":
    Db[f"{col}{TT}"] = f"=SUM({col}5:{col}{TT - 1})"; Db[f"{col}{TT}"].number_format = GBP0; Db[f"{col}{TT}"].font = BOLD
Db.conditional_formatting.add(f"F5:G{TT - 1}", FormulaRule(formula=[f"F5<-{LIMIT}"], fill=PINK))
Db.conditional_formatting.add(f"F5:G{TT - 1}", FormulaRule(formula=[f"F5<{BUF}"], fill=AMBER))
Db.conditional_formatting.add(f"I5:I{TT - 1}", FormulaRule(formula=['ISNUMBER(FIND("OVER LIMIT",$I5))'], fill=PINK))
Db.conditional_formatting.add(f"I5:I{TT - 1}", FormulaRule(formula=['$I5<>""'], fill=AMBER))
K = TT + 2
kf = [("Lowest (confirmed + likely)", f"=MIN(F5:F{TT - 1})", f'="week of "&TEXT(INDEX(A5:A{TT - 1},MATCH(C{K},F5:F{TT - 1},0)),"dd/mm/yyyy")'),
      ("Lowest (confirmed only)", f"=MIN(G5:G{TT - 1})", f'="week of "&TEXT(INDEX(A5:A{TT - 1},MATCH(C{K + 1},G5:G{TT - 1},0)),"dd/mm/yyyy")'),
      ("Weeks below buffer only", f'=COUNTIFS(F5:F{TT - 1},"<"&{BUF},F5:F{TT - 1},">="&-{LIMIT})', ""),
      ("Weeks over overdraft limit", f'=COUNTIF(F5:F{TT - 1},"<"&-{LIMIT})', ""),
      ("Balance at the end of week 13", f"=F{TT - 1}", "")]
for i, (lab, f_, note) in enumerate(kf):
    r = K + i
    Db[f"A{r}"] = lab; Db[f"C{r}"] = f_; Db[f"C{r}"].fill = OUTFILL; Db[f"C{r}"].border = BOX
    Db[f"C{r}"].number_format = GBP0 if i in (0, 1, 4) else "0"
    if note:
        Db[f"D{r}"] = f"=IFERROR({note[1:]},\"\")"; Db[f"D{r}"].font = GREY
Db[f"A{K}"].font = BOLD; Db[f"C{K}"].font = BOLD
if True:
    Db[f"L{TT}"] = "=IFERROR(IF(OR(" + ",".join(f"{c}{TT}<>SUM({c}5:{c}{TT - 1})" for c in "BCDEH") + "),1,0),1)"
Db[f"L{K}"] = ("=IFERROR(IF(OR(" + ",".join(f"C{K + i}<>{f_[1:]}" for i, (_, f_, _n) in enumerate(kf)) + "),1,0),1)")
for col in "ABCDEFGHI":
    for rr in range(5, TT + 1):
        Db[f"{col}{rr}"].protection = Protection(locked=True)
Db.conditional_formatting.add(f"C{K}:C{K + 1}", FormulaRule(formula=[f"C{K}<-{LIMIT}"], fill=PINK))
Db.conditional_formatting.add(f"C{K}:C{K + 1}", FormulaRule(formula=[f"C{K}<{BUF}"], fill=AMBER))
CK = K + 6
nof = lambda W: f"SUMPRODUCT((LEN(TRIM('{W}'!$A${R1}:$A${R2}&'{W}'!$C${R1}:$C${R2}))>0)*('{W}'!$I${R1}:$I${R2}=\"\"))"
Db[f"K{CK}"] = ('=IF(Settings!B10<>"All OK","Settings: "&Settings!B10&" ","")'
                f'&IF(COUNT({col_range(MI, HI_, "problem")})>0,COUNT({col_range(MI, HI_, "problem")})&" Money in row(s) need fixing (left out): see the Check column. ","")'
                f'&IF(COUNT({col_range(MO, HO_, "problem")})>0,COUNT({col_range(MO, HO_, "problem")})&" Money out row(s) can\'t be read and are LEFT OUT, so the balances may be too high: see the Check column. ","")'
                f'&IF(SUM({col_range(MI, HI_, "early")})+SUM({col_range(MO, HO_, "early")})>0,SUM({col_range(MI, HI_, "early")})+SUM({col_range(MO, HO_, "early")})&" one-off(s) dated before week 1 (left out): give them a new date if still due. ","")'
                f'&IF(OR(ROWS(\'Money in\'!$A$1:$A${R2})<>{R2},ROWS(\'Money out\'!$A$1:$A${R2})<>{R2},ROWS(Dashboard!$A$1:$A${TT})<>{TT}),"Rows were inserted or deleted: undo it (Ctrl+Z). To empty a row, select its yellow cells and press Delete. ","")'
                f'&IF(SUM({col_range(MI, HI_, "typed over")})+SUM({col_range(MO, HO_, "typed over")})>0,"A green (worked-out) cell has been typed over: copy the formula back from the row above. ","")'
                f'&IF(SUM(L5:L{K}),"A Dashboard figure has been typed over: get a fresh copy of the file or undo it (Ctrl+Z). ","")'
                f'&IF(IFERROR({nof("Money in")}+{nof("Money out")},1)>0,"A row has lost its formulas: copy a working row\'s formulas over it. ","")'
                f'&IF(COUNTA(\'Money in\'!$A${R2 + 1}:$G$1048576)+COUNTA(\'Money out\'!$A${R2 + 1}:$G$1048576)>0,"Something is typed below row {R2}: it is left out. ","")')
Db[f"K{CK}"].font = GREY; Db.column_dimensions["K"].hidden = True; Db.column_dimensions["L"].hidden = True
Db[f"A{CK}"] = "CHECKS"; Db[f"A{CK}"].font = BOLD; Db[f"A{CK}"].alignment = Alignment(vertical="top")
Db.merge_cells(f"B{CK}:I{CK + 1}")
Db[f"B{CK}"] = f'=IF(K{CK}="","All OK",TRIM(K{CK}))'; Db[f"B{CK}"].font = BOLD; Db[f"B{CK}"].border = BOX
Db[f"B{CK}"].alignment = Alignment(wrap_text=True, vertical="top")
Db.row_dimensions[CK].height = 36; Db.row_dimensions[CK + 1].height = 36
Db.conditional_formatting.add(f"B{CK}", FormulaRule(formula=[f'$B${CK}<>"All OK"'], fill=PINK))
Db[f"A{CK + 2}"] = "Look at: OVER LIMIT, Overdrawn, Below buffer = the week-end balance. Over limit if likely is late = the confirmed-only balance."
Db[f"A{CK + 3}"] = "Mid-week dip risk = if the week's money out went before its money in, you'd go over the limit. Check the dates in that week."
Db[f"A{CK + 4}"] = "Balances are at the end of each week. Only as good as the dates and amounts you type. Not accounting, tax or lending advice."
for rr in (CK + 2, CK + 3, CK + 4):
    Db[f"A{rr}"].font = GREY
ch = LineChart(); ch.title = "Bank balance at the end of each week"; ch.height = 7.5; ch.width = 24
ch.y_axis.title = "£"; ch.x_axis.title = "Week starting"; ch.y_axis.numFmt = '£#,##0'
ch.add_data(Reference(Db, min_col=6, min_row=4, max_row=TT - 1), titles_from_data=True)
ch.add_data(Reference(Db, min_col=7, min_row=4, max_row=TT - 1), titles_from_data=True)
ch.set_categories(Reference(Db, min_col=1, min_row=5, max_row=TT - 1))
ch.x_axis.number_format = 'dd/mm'; ch.roundedCorners = False
ch.legend.position = "b"; ch.legend.overlay = False; ch.title.overlay = False
ch.x_axis.delete = False; ch.y_axis.delete = False
Db.add_chart(ch, f"A{CK + 6}")
Db.print_area = f"A1:I{CK + 21}"
protect(Db); protect(S)
Db.page_setup.orientation = "portrait"; Db.page_setup.fitToWidth = 1; Db.page_setup.fitToHeight = 1
Db.sheet_properties.pageSetUpPr.fitToPage = True

for ws_ in wb.worksheets:
    ws_.page_setup.paperSize = 9
wb.move_sheet("Lists", offset=10)
wb.active = 0
wb.save(OUT)
print("saved", OUT)
