"""Build product 43: UK Side Income & Online Selling Tracker (sales log, costs, tax-year summary with the £1,000 trading
allowance, Self Assessment dates, platform reporting check (30 sales / 2,000 euros per calendar year) and the £6,000 own-item flag).
Run: python3 build_side.py -> UK-Side-Income-Tracker.xlsx, then recalc with the xlsx skill's recalc.py.
Chosen from sales evidence (business/DEMAND_EVIDENCE.md #5; January Self Assessment window). Rules checked on gov.uk 19/12/2026:
 - Trading allowance: https://www.gov.uk/guidance/tax-free-allowances-on-property-and-trading-income
 - Online platforms: https://www.gov.uk/guidance/check-if-you-need-to-tell-hmrc-about-your-income-from-online-platforms
 - Platform reporting: https://www.gov.uk/guidance/selling-goods-or-services-on-a-digital-platform
 - Deadlines: https://www.gov.uk/self-assessment-tax-returns/deadlines and https://www.gov.uk/register-for-self-assessment"""
import datetime as dt
import os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side, Protection
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
from openpyxl.utils import get_column_letter as CL_
from openpyxl.chart import BarChart, Reference

OUT = os.environ.get("OUT_XLSX") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "UK-Side-Income-Tracker.xlsx")
F = "Arial"
BLUE = Font(name=F, color="0000FF"); BOLD = Font(name=F, bold=True); NORM = Font(name=F)
H1 = Font(name=F, bold=True, size=16, color="1E5631"); H2 = Font(name=F, bold=True, color="FFFFFF")
GREY = Font(name=F, italic=True, color="595959", size=9); SMALLF = Font(name=F, size=9); BIGF = Font(name=F, bold=True, size=13, color="1E5631")
HFILL = PatternFill("solid", fgColor="1E5631"); INFILL = PatternFill("solid", fgColor="FFF2CC")
OUTFILL = PatternFill("solid", fgColor="E2EFDA"); PINK = PatternFill("solid", fgColor="FFC7CE")
AMBER = PatternFill("solid", fgColor="FFE699"); GREEN = PatternFill("solid", fgColor="C6EFCE")
thin = Side(style="thin", color="BFBFBF"); BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
GBP = '£#,##0.00;-£#,##0.00;-'; DATE = 'dd/mm/yyyy'
D = dt.date
UNLOCK = Protection(locked=False)
S1, S2 = 6, 505         # 500 sales
E1, E2 = 6, 205         # 200 other costs
NP = 15                 # platforms
P1, P2 = 10, 24         # platform rows in Settings
TYPES = ["Own unwanted item", "Bought to resell", "Made to sell", "Service"]
IDX = "{" + ";".join(str(i) for i in range(1, NP + 1)) + "}"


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
    return f'OR(NOT(ISNUMBER({c})),N({c})<36526,N({c})>73051)'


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
# ------------------------------------------------------------------ Start Here
s = wb.active; s.title = "Start Here"; s.column_dimensions["A"].width = 120
lines = [
    ("UK Side Income & Online Selling Tracker – what you sold, what it cost, and what gov.uk says about tax and platform reports", H1),
    ("", NORM),
    ("HOW TO USE (about 10 minutes to set up)", BOLD),
    ("1. 'Settings': the tax year you want to see, the calendar year for the platform check, and where you sell (say if each is an online platform).", NORM),
    ("   Filing the return due 31 January 2027? That's the 2025-26 tax year: set the tax year to 2025 (it's set to 2025 to start with).", NORM),
    ("2. 'Sales': one line per sale: date, where, what, and its type. The type matters most:", NORM),
    ("     Own unwanted item = something you owned and used yourself (clothes, furniture, the loft clear-out).", NORM),
    ("     Bought to resell / Made to sell / Service = what gov.uk calls trading (including things you make as a hobby and sell).", NORM),
    ("   Amount received = what the buyer paid you, including postage they paid. Then what the item cost you, the fees, and postage you paid.", NORM),
    ("   Refund? Lower 'Amount received' on the original line (0 if fully refunded) and say so in Notes.", NORM),
    ("3. 'Other Costs': costs for your selling that aren't tied to one sale (for example packaging, labels, stall fees, materials bought in bulk).", NORM),
    ("   COUNT EACH COST ONCE: on the sale line (Item cost) or in Other Costs, never both. Bulk materials go in Other Costs, not in Item cost.", BOLD),
    ("   Most sole traders use the 'cash basis' (the default since April 2024): a cost counts in the tax year you paid it. So stock bought in one", NORM),
    ("   tax year and sold in the next: put what you paid in Other Costs, dated when you paid, and leave Item cost empty when it sells.", NORM),
    ("4. 'Dashboard': trading sales, costs and profit for the tax year (6 April to 5 April), the £1,000 allowance compared with your costs,", NORM),
    ("   the dates that apply, sales by month, and a check of each online platform against the reporting thresholds.", NORM),
    ("5. Filter arrows work on Sales and Other Costs. Sorting is blocked by the protection: Review > Unprotect Sheet (no password), sort, then protect again.", NORM),
    ("   Selling a lot? Use one copy of this file per tax year (500 sales each).", NORM),
    ("6. The example lines show how it works. Clear them (select the yellow cells, press Delete) and type your own. Blue = you type, green = worked out.", NORM),
    ("", NORM),
    ("WHAT GOV.UK SAYS (pointers, checked 19/12/2026, not tax advice – rules change, so check gov.uk for your own situation)", BOLD),
    ("• Selling your own unwanted things: 'If you're selling personal possessions you probably do not have to pay Income Tax on these.'", NORM),
    ("  But 'If you sell an item for more than £6,000, you may need to pay Capital Gains Tax', and the £6,000 also applies to the total of items forming a set.", NORM),
    ("  This tracker flags single items over £6,000; it can't spot sets, so add those up yourself. Cars and short-life items have their own rules (gov.uk HS293).", NORM),
    ("• Trading: 'You're probably trading if you sell goods that you have: bought intending to sell for a profit; made, including items you make for a hobby'.", NORM),
    ("• The trading allowance is 'up to £1,000 a year' of gross trading income (before costs). At £1,000 or less you usually don't need to tell HMRC,", NORM),
    ("  unless you need a tax return for another reason, or the income is from your employer or a company or partnership connected to you", NORM),
    ("  (then you can't use the allowance). If your costs are more than your sales, you may want to file anyway to claim the loss. Keep your records.", NORM),
    ("• Over £1,000: you need to tell HMRC. If you don't already send a tax return, register for Self Assessment by 5 October after the tax year ends.", NORM),
    ("  CHANGE COMING: gov.uk (Budget, 28 October 2026) says the allowance, and the level at which you must report, rise to £3,000 'from 6 April 2027,", NORM),
    ("  for the tax year 2027 to 2028 onwards', through the Finance Bill 2026-27 (not law yet when this was made). Settings uses £1,000 up to", NORM),
    ("  2026-27 and £3,000 from 2027-28; change them there if the law ends up different.", NORM),
    ("  Missed 5 October? Register now: gov.uk says HMRC then sends a filing deadline 3 months from its letter, and penalties can apply.", NORM),
    ("  You then either take off the £1,000 allowance OR your actual costs, not both. The Dashboard shows which gives the lower profit.", NORM),
    ("• Deadlines: online return and payment by 31 January after the tax year ends (for 2025-26: 31 January 2027). Paper returns: 31 October.", NORM),
    ("  Payments on account (advance payments towards next year's bill) may also be due on 31 January and 31 July: see gov.uk.", NORM),
    ("• Platform reports: since 1 January 2024 online platforms send sellers' details to HMRC each January, unless in the calendar year you made", NORM),
    ("  fewer than 30 sales of goods and received less than 2,000 euros (about £1,700). Own unwanted items count towards those numbers too.", NORM),
    ("  The 30 / 2,000 euro limits are for goods: services are usually reported whatever the amount.", NORM),
    ("  gov.uk: 'A platform reporting your details to HMRC does not automatically mean you owe tax.' Each platform works out its own figures.", NORM),
    ("• Other income (a job, other self-employment), Scotland's income tax bands, VAT, National Insurance and Universal Credit reporting are not covered here.", NORM),
    ("  It doesn't work out the tax or National Insurance you owe. Simplified expenses (mileage, working from home): see gov.uk 'Simplified expenses'.", NORM),
    ("  Free help: gov.uk (search 'trading allowance', 'selling online HMRC'), the HMRC helpline, or a qualified accountant.", NORM),
    ("", NORM),
    ("GOOD TO KNOW", BOLD),
    ("• Anything pink needs fixing; the Dashboard's CHECKS line says where. Sheets are protected without a password so formulas aren't typed over by accident.", NORM),
    ("• Made for Microsoft Excel on a computer (2010 or later) and tested in LibreOffice. Not tested in Google Sheets, Apple Numbers or on phones.", NORM),
    ("• Only as good as what you type: keep receipts and platform statements. This is a record-keeping tool, not an accountant.", NORM),
]
for i, (t, f_) in enumerate(lines, 1):
    s.cell(row=i, column=1, value=t).font = f_
finish(s, f"A1:A{len(lines)}", orient="portrait")

# ------------------------------------------------------------------ Settings
St = wb.create_sheet("Settings")
St.column_dimensions["A"].width = 62; St.column_dimensions["B"].width = 26; St.column_dimensions["C"].width = 20; St.column_dimensions["D"].width = 30
St["A1"] = "Settings"; St["A1"].font = H1
St["A2"] = "Blue cells are yours to change."; St["A2"].font = GREY
setl = [
    (4, "Tax year to show (the year it starts: 2025 = 6 April 2025 to 5 April 2026)", 2025, "0"),
    (5, "Calendar year for the platform check (1 January to 31 December)", 2025, "0"),
    (6, "2,000 euros in £ for the platform check (gov.uk says about £1,700)", 1700, GBP),
    (7, "Trading allowance £, tax years up to 2026-27 (gov.uk: £1,000)", 1000, GBP),
    (8, "Trading allowance £, from 2027-28 (gov.uk: rising to £3,000 from 6 April 2027)", 3000, GBP),
]
for r, lab, v, fmt in setl:
    St[f"A{r}"] = lab; St[f"B{r}"] = v; inp(St[f"B{r}"], fmt)
St["A9"] = "Where you sell (up to 15)"; St["A9"].font = BOLD
St["B9"] = "Name"; St["C9"] = "Online platform? (Yes/No)"
for c in ("B9", "C9"):
    St[c].font = H2; St[c].fill = HFILL; St[c].alignment = Alignment(wrap_text=True)
St.row_dimensions[9].height = 30
PLATS = [("Online auction site", "Yes"), ("Clothes resale app", "Yes"), ("Craft marketplace", "Yes"),
         ("Local selling app", "Yes"), ("Car boot / in person", "No")]
for i in range(NP):
    r = P1 + i
    St[f"A{r}"] = f"Place {i + 1}"
    if i < len(PLATS):
        St[f"B{r}"], St[f"C{r}"] = PLATS[i]
    inp(St[f"B{r}"]); inp(St[f"C{r}"])
    St[f"F{r}"] = f'=IF(ISERROR(B{r}),"#",TRIM(B{r}&""))'
    St[f"G{r}"] = f'=IF(F{r}="",0,SUMPRODUCT(--($F${P1}:$F${P2}=F{r})))'
    St[f"H{r}"] = f'=IF(ISERROR(C{r}),"",IF(TRIM(C{r}&"")="Yes","Yes",""))'
    for c in "FGH":
        St[f"{c}{r}"].font = GREY
St["F9"] = "h: name"; St["G9"] = "h: dups"; St["H9"] = "h: online"
dvyn = DataValidation(type="list", formula1='"Yes,No"', allow_blank=True, showErrorMessage=True, errorTitle="Online?", error="Choose Yes or No.")
St.add_data_validation(dvyn); dvyn.add(f"C{P1}:C{P2}")
CHK_S = P2 + 2
St[f"A{CHK_S}"] = "Settings check"; St[f"A{CHK_S}"].font = BOLD
yr_bad = lambda c: f'OR(NOT(ISNUMBER({c})),N({c})<>INT(N({c})),N({c})<2000,N({c})>2100)'
St[f"B{CHK_S}"] = "=" + chain([
    (f"OR(SUMPRODUCT(--ISERROR(B4:B8))>0,SUMPRODUCT(--ISERROR(B{P1}:C{P2}))>0)", '"ERROR VALUE IN SETTINGS: RETYPE IT"'),
    (yr_bad("B4"), '"TAX YEAR: A YEAR LIKE 2026"'),
    (yr_bad("B5"), '"CALENDAR YEAR: A YEAR LIKE 2026"'),
    ("OR(NOT(ISNUMBER(B6)),N(B6)<=0)", '"2,000 EUROS IN £: A NUMBER ABOVE 0"'),
    ("OR(NOT(ISNUMBER(B7)),N(B7)<0,NOT(ISNUMBER(B8)),N(B8)<0)", '"TRADING ALLOWANCE: A NUMBER, 0 OR MORE"'),
    (f'COUNTIF(F{P1}:F{P2},"?*")=0', '"ADD AT LEAST ONE PLACE YOU SELL"'),
    (f"MAX(G{P1}:G{P2})>1", '"TWO PLACES HAVE THE SAME NAME: MAKE THEM DIFFERENT"'),
    (f'SUMPRODUCT((TRIM(C{P1}:C{P2}&"")<>"")*(TRIM(C{P1}:C{P2}&"")<>"Yes")*(TRIM(C{P1}:C{P2}&"")<>"No"))>0', '"ONLINE PLATFORM?: TYPE YES OR NO"'),
    (f'SUMPRODUCT((F{P1}:F{P2}<>"")*(TRIM(C{P1}:C{P2}&"")=""))>0', '"SAY YES OR NO FOR EACH PLACE (ONLINE PLATFORM?)"'),
    (f'SUMPRODUCT((F{P1}:F{P2}="")*(TRIM(C{P1}:C{P2}&"")<>""))>0', '"A YES/NO HAS NO NAME NEXT TO IT"'),
], '"All OK"')
St[f"B{CHK_S}"].font = BOLD
St.conditional_formatting.add(f"B{CHK_S}", FormulaRule(formula=[f'$B${CHK_S}<>"All OK"'], fill=PINK))
St[f"A{CHK_S + 2}"] = "The year and amount cells are checked; other values could be wrong without the sheet knowing. Check them against gov.uk."
St[f"A{CHK_S + 2}"].font = GREY
St["E4"] = f'=IF(B{CHK_S}="All OK",1,0)'
St["E5"] = f'=IF(E4=1,INT(B4),0)'
St["E6"] = f'=IF(E4=1,INT(B5),0)'
St["E7"] = f'=IF(E4=1,N(B6),0)'
St["E8"] = f'=IF(E4=1,IF(E5>=2027,N(B8),N(B7)),0)'
for c in ("E4", "E5", "E6", "E7", "E8"):
    St[c].font = GREY
St.column_dimensions.group("E", "H", hidden=True)
finish(St, f"A1:D{CHK_S + 2}", orient="portrait")
SOK, TY, CY, EUR, ALW = "Settings!$E$4", "Settings!$E$5", "Settings!$E$6", "Settings!$E$7", "Settings!$E$8"
PLAT, ONL = f"Settings!$F${P1}:$F${P2}", f"Settings!$H${P1}:$H${P2}"
PLATRNG = f"Settings!$B${P1}:$B${P2}"


def tmonth(c):
    """Tax-year month 1 (Apr from the 6th) .. 12 (Mar, plus 1-5 April)."""
    return f'IF(AND(MONTH({c})=4,DAY({c})<6),12,MOD(MONTH({c})-4,12)+1)'


def taxyear(c):
    return f'IF(INT({c})>=DATE(YEAR({c}),4,6),YEAR({c}),YEAR({c})-1)'


# ------------------------------------------------------------------ Sales
Sa = wb.create_sheet("Sales")
Sa["A1"] = "Sales"; Sa["A1"].font = H1
Sa["A2"] = ("Amount received = what the buyer paid you (including postage they paid). Item cost = what you paid for it or its materials. "
            "Profit is worked out for trading lines only. Refund: lower the amount (0 if all refunded) and say so in Notes.")
Sa["A2"].font = GREY
header(Sa, 5, ["Date sold", "Where (from Settings)", "Item", "Type", "Amount received £", "Item cost £", "Fees £",
               "Postage you paid £", "Notes", "Profit £", "Status"], [12, 22, 34, 18, 13, 11, 10, 13, 22, 11, 44])
sh = ["any", "moved", "check", "ok", "trade", "own", "svc", "ty", "tm", "cy", "pidx", "amt", "costs"]
Sh = {h: CL_(13 + i) for i, h in enumerate(sh)}
for h, col in Sh.items():
    Sa[f"{col}5"] = "h: " + h; Sa[f"{col}5"].font = GREY
tlist = "OR(" + ",".join(f'TRIM(D{{r}}&"")="{t}"' for t in TYPES) + ")"
for r in range(S1, S2 + 1):
    g = {h: f"{c}{r}" for h, c in Sh.items()}
    Sa[g["any"]] = f'=IFERROR(IF(SUMPRODUCT(LEN(TRIM(A{r}:I{r})))>0,1,0),1)'
    Sa[g["moved"]] = moved(r, "ABCDEFGHI")
    Sa[g["check"]] = "=" + chain([
        (f"SUMPRODUCT(--ISERROR(A{r}:I{r}))>0", '"ERROR VALUE IN ROW: RETYPE IT"'),
        (f'{g["moved"]}<>0', '"ROW WAS CUT OR DRAGGED: UNDO IT (CTRL+Z)"'),
        (f'{g["any"]}=0', '""'),
        (f'{SOK}=0', '"FIX SETTINGS FIRST"'),
        (date_bad(f"A{r}"), '"DATE SOLD: TYPE A DATE"'),
        (f'IF({blank(f"B{r}")},TRUE,SUMPRODUCT(--({PLAT}=TRIM(B{r}&"")))=0)', '"WHERE: CHOOSE FROM THE LIST (ADD PLACES IN SETTINGS)"'),
        ("NOT(" + tlist.format(r=r) + ")", '"TYPE: CHOOSE FROM THE LIST"'),
        (f'OR({blank(f"E{r}")},{num_bad(f"E{r}")})', '"AMOUNT RECEIVED: A NUMBER, 0 OR MORE"'),
        (f'OR({num_bad(f"F{r}")},{num_bad(f"G{r}")},{num_bad(f"H{r}")})', '"COSTS: NUMBERS, 0 OR MORE (OR EMPTY)"'),
    ], '"OK"')
    Sa[g["ok"]] = f'=IF({g["check"]}="OK",1,0)'
    Sa[g["own"]] = f'=IF({g["ok"]}=0,0,IF(TRIM(D{r}&"")="{TYPES[0]}",1,0))'
    Sa[g["svc"]] = f'=IF({g["ok"]}=0,0,IF(TRIM(D{r}&"")="{TYPES[3]}",1,0))'
    Sa[g["trade"]] = f'=IF(AND({g["ok"]}=1,{g["own"]}=0),1,0)'
    Sa[g["ty"]] = f'=IF({g["ok"]}=0,0,{taxyear(f"A{r}")})'
    Sa[g["tm"]] = f'=IF({g["ok"]}=0,0,{tmonth(f"A{r}")})'
    Sa[g["cy"]] = f'=IF({g["ok"]}=0,0,YEAR(A{r}))'
    Sa[g["pidx"]] = f'=IF({g["ok"]}=0,0,SUMPRODUCT(({PLAT}=TRIM(B{r}&""))*{IDX}))'
    Sa[g["amt"]] = f'=IF({g["ok"]}=0,0,ROUND(N(E{r}),2))'
    Sa[g["costs"]] = f'=IF({g["ok"]}=0,0,ROUND(N(F{r})+N(G{r})+N(H{r}),2))'
    Sa[f"J{r}"] = f'=IF({g["trade"]}=0,"",{g["amt"]}-{g["costs"]})'
    Sa[f"K{r}"] = (f'=IF({g["ok"]}=0,{g["check"]},IF({g["own"]}=1,IF({g["amt"]}>6000,'
                   f'"Own item over £6,000: Capital Gains Tax may apply (see Start Here)","Own item: usually no Income Tax (gov.uk)"),'
                   f'IF({g["svc"]}=1,"Service (trading)","Trading sale")&IF({g["amt"]}-{g["costs"]}<-0.004,": sold at a loss","")))')
    for col in "ABCDEFGHI":
        inp(Sa[f"{col}{r}"])
    Sa[f"A{r}"].number_format = DATE
    for col in "EFGH":
        Sa[f"{col}{r}"].number_format = GBP
    outc(Sa[f"J{r}"], '£#,##0.00;-£#,##0.00;£0.00'); outc(Sa[f"K{r}"]); Sa[f"K{r}"].font = SMALLF
    for col in Sh.values():
        Sa[f"{col}{r}"].font = GREY
Sa.column_dimensions.group(Sh["any"], Sh["costs"], hidden=True)
Sa.freeze_panes = "B6"
rngS = f"A{S1}:K{S2}"
Sa.conditional_formatting.add(rngS, FormulaRule(formula=[f'AND($K{S1}<>"",EXACT(UPPER($K{S1}),$K{S1}))'], fill=PINK))
Sa.conditional_formatting.add(f"K{S1}:K{S2}", FormulaRule(formula=[f'OR(LEFT($K{S1},14)="Own item over ",RIGHT($K{S1},6)="a loss")'], fill=AMBER))
dvp = DataValidation(type="list", formula1=PLATRNG, allow_blank=True, showErrorMessage=True, errorTitle="Where", error="Choose from the list (add places in Settings).")
dvt = DataValidation(type="list", formula1='"' + ",".join(TYPES) + '"', allow_blank=True, showErrorMessage=True, errorTitle="Type", error="Choose a type from the list.")
dvd = DataValidation(type="date", operator="between", formula1="36526", formula2="73051", allow_blank=True, showErrorMessage=True, errorTitle="Date", error="Type a date, e.g. 14/05/2026.")
for dv_, rng in ((dvp, f"B{S1}:B{S2}"), (dvt, f"D{S1}:D{S2}"), (dvd, f"A{S1}:A{S2}")):
    Sa.add_data_validation(dv_); dv_.add(rng)
EX = [  # (date, where, item, type, received, cost, fees, postage)
    (D(2025, 4, 12), "Clothes resale app", "Winter coat (own, worn)", TYPES[0], 38, None, None, None),
    (D(2025, 4, 20), "Online auction site", "Vintage lamp (car boot find)", TYPES[1], 64.5, 8, 8.55, 6.2),
    (D(2025, 5, 3), "Craft marketplace", "Hand-made earrings x3", TYPES[2], 42, 9.6, 4.9, 2.7),
    (D(2025, 5, 18), "Online auction site", "Retro camera (charity shop)", TYPES[1], 120, 25, 15.4, 4.5),
    (D(2025, 6, 2), "Local selling app", "Old sofa (own)", TYPES[0], 150, None, None, None),
    (D(2025, 6, 21), "Craft marketplace", "Hand-made earrings x5", TYPES[2], 70, 16, 8.1, 4.5),
    (D(2025, 7, 9), "Online auction site", "Box of vinyl records (bought to sell)", TYPES[1], 185, 60, 24.1, 9.8),
    (D(2025, 7, 26), "Car boot / in person", "Hand-made earrings x6", TYPES[2], 60, 19.2, None, None),
    (D(2025, 8, 14), "Clothes resale app", "Designer jeans (bought to resell)", TYPES[1], 55, 12, None, 3.2),
    (D(2025, 9, 5), "Local selling app", "Garden mower repair (service)", TYPES[3], 45, 6, None, None),
    (D(2025, 9, 28), "Craft marketplace", "Hand-made earrings x8", TYPES[2], 112, 25.6, 12.9, 5.4),
    (D(2025, 10, 17), "Online auction site", "Antique clock (bought to resell)", TYPES[1], 240, 90, 30.2, 12.5),
    (D(2025, 11, 8), "Clothes resale app", "Kids' clothes bundle (own)", TYPES[0], 22, None, None, None),
    (D(2025, 11, 22), "Craft marketplace", "Christmas earrings x10", TYPES[2], 150, 32, 17.3, 6.8),
    (D(2025, 12, 6), "Online auction site", "Games console (bought to resell)", TYPES[1], 210, 140, 26.6, 9.5),
    (D(2025, 12, 13), "Craft marketplace", "Christmas earrings x9", TYPES[2], 135, 28.8, 15.6, 6.1),
]
for i, row in enumerate(EX):
    r = S1 + i
    for j, v in enumerate(row):
        if v is not None:
            Sa.cell(row=r, column=j + 1, value=v)
    Sa[f"I{r}"] = "Example – clear me"
Sa.auto_filter.ref = f"A5:K{S2}"
finish(Sa, f"A1:K{S2}", rows="5:5")
Sa.protection.autoFilter = False

# ------------------------------------------------------------------ Other Costs
Oc = wb.create_sheet("Other Costs")
Oc["A1"] = "Other selling costs"; Oc["A1"].font = H1
Oc["A2"] = ("Costs for your trading that aren't tied to one sale: packaging, labels, materials bought in bulk. Not things for personal use. "
            "Count each cost once (here OR as Item cost on a sale). gov.uk 'Expenses if you're self-employed' and 'Simplified expenses' (mileage) explain what counts.")
Oc["A2"].font = GREY
header(Oc, 5, ["Date", "What for", "Amount £", "Notes", "Status"], [12, 34, 12, 30, 40])
oh = ["any", "moved", "check", "ok", "ty", "tm", "amt"]
Oh = {h: CL_(7 + i) for i, h in enumerate(oh)}
for h, col in Oh.items():
    Oc[f"{col}5"] = "h: " + h; Oc[f"{col}5"].font = GREY
for r in range(E1, E2 + 1):
    g = {h: f"{c}{r}" for h, c in Oh.items()}
    Oc[g["any"]] = f'=IFERROR(IF(SUMPRODUCT(LEN(TRIM(A{r}:D{r})))>0,1,0),1)'
    Oc[g["moved"]] = moved(r, "ABCD")
    Oc[g["check"]] = "=" + chain([
        (f"SUMPRODUCT(--ISERROR(A{r}:D{r}))>0", '"ERROR VALUE IN ROW: RETYPE IT"'),
        (f'{g["moved"]}<>0', '"ROW WAS CUT OR DRAGGED: UNDO IT (CTRL+Z)"'),
        (f'{g["any"]}=0', '""'),
        (f'{SOK}=0', '"FIX SETTINGS FIRST"'),
        (date_bad(f"A{r}"), '"DATE: TYPE A DATE"'),
        (f'OR({blank(f"C{r}")},{num_bad(f"C{r}")})', '"AMOUNT: A NUMBER, 0 OR MORE"'),
    ], '"OK"')
    Oc[g["ok"]] = f'=IF({g["check"]}="OK",1,0)'
    Oc[g["ty"]] = f'=IF({g["ok"]}=0,0,{taxyear(f"A{r}")})'
    Oc[g["tm"]] = f'=IF({g["ok"]}=0,0,{tmonth(f"A{r}")})'
    Oc[g["amt"]] = f'=IF({g["ok"]}=0,0,ROUND(N(C{r}),2))'
    Oc[f"E{r}"] = f'=IF({g["ok"]}=0,{g["check"]},"OK: tax year "&{g["ty"]}&"-"&RIGHT({g["ty"]}+1,2))'
    for col in "ABCD":
        inp(Oc[f"{col}{r}"])
    Oc[f"A{r}"].number_format = DATE; Oc[f"C{r}"].number_format = GBP
    outc(Oc[f"E{r}"]); Oc[f"E{r}"].font = SMALLF
    for col in Oh.values():
        Oc[f"{col}{r}"].font = GREY
Oc.column_dimensions.group(Oh["any"], Oh["amt"], hidden=True)
Oc.freeze_panes = "A6"
Oc.conditional_formatting.add(f"A{E1}:E{E2}", FormulaRule(formula=[f'AND($E{E1}<>"",EXACT(UPPER($E{E1}),$E{E1}))'], fill=PINK))
dvd2 = DataValidation(type="date", operator="between", formula1="36526", formula2="73051", allow_blank=True, showErrorMessage=True, errorTitle="Date", error="Type a date, e.g. 14/05/2026.")
Oc.add_data_validation(dvd2); dvd2.add(f"A{E1}:A{E2}")
for i, (d_, w, a) in enumerate([(D(2025, 4, 15), "Craft fair stall fee", 25.0), (D(2025, 6, 10), "Padded envelopes x100", 18.5),
                                (D(2025, 10, 2), "Gift boxes and tissue paper", 22.75)]):
    r = E1 + i
    Oc[f"A{r}"], Oc[f"B{r}"], Oc[f"C{r}"], Oc[f"D{r}"] = d_, w, a, "Example – clear me"
Oc.auto_filter.ref = f"A5:E{E2}"
finish(Oc, f"A1:E{E2}", orient="portrait", rows="5:5")
Oc.protection.autoFilter = False


# ------------------------------------------------------------------ Dashboard
def sl(h):
    return f"Sales!${Sh[h]}${S1}:${Sh[h]}${S2}"


def ol(h):
    return f"'Other Costs'!${Oh[h]}${E1}:${Oh[h]}${E2}"


Db = wb.create_sheet("Dashboard")
for col, w in zip("ABCDEFGH", [52, 16, 3, 22, 13, 13, 13, 13]):
    Db.column_dimensions[col].width = w
Db["A1"] = "Side income: tax-year summary"; Db["A1"].font = H1
Db["A2"] = f'=IF({SOK}=0,"Fix Settings first (see the Settings tab).","Tax year "&{TY}&"-"&RIGHT({TY}+1,2)&": 6 April "&{TY}&" to 5 April "&({TY}+1))'
Db["A2"].font = BIGF
Db["A3"] = "Not tax advice: a summary of what you typed, with pointers to what gov.uk says. Change the tax year in Settings."
Db["A3"].font = GREY
inty = f"({sl('ty')}={TY})"
tiles = [
    (5, "Trading sales (gross: bought to resell, made to sell, services)", f"=SUMPRODUCT({sl('trade')}*{inty}*{sl('amt')})"),
    (6, "Costs on those sales (item cost, fees, postage)", f"=SUMPRODUCT({sl('trade')}*{inty}*{sl('costs')})"),
    (7, "Other selling costs (Other Costs tab)", f"=SUMPRODUCT(({ol('ty')}={TY})*{ol('amt')})"),
    (8, "Profit using your costs", "=B5-B6-B7"),
    (9, "Profit using the trading allowance instead", f"=MAX(0,B5-{ALW})"),
    (11, "Own unwanted items sold (number)", f"=SUMPRODUCT({sl('own')}*{inty})"),
    (12, "Own unwanted items sold (total received)", f"=SUMPRODUCT({sl('own')}*{inty}*{sl('amt')})"),
    (13, "Own items sold for over £6,000 (number)", f"=SUMPRODUCT({sl('own')}*{inty}*({sl('amt')}>6000))"),
]
for r, lab, f_ in tiles:
    Db[f"A{r}"] = lab; Db[f"B{r}"] = f_
    outc(Db[f"B{r}"], "0" if r in (11, 13) else '£#,##0.00;-£#,##0.00;£0.00')
Db["B8"].font = BOLD
Db["A10"] = "Lower profit figure"
Db["B10"] = ('=IF(B5=0,"No trading sales",IF(B8<0,"A loss: costs are more",IF(B5<=' + ALW + ',"Allowance covers it",IF(ROUND(B8-B9,2)<0,"Using your costs",'
             'IF(ROUND(B8-B9,2)>0,"Using the allowance","The same either way")))))')
outc(Db["B10"]); Db["B10"].font = BOLD
Db["A15"] = "WHAT GOV.UK SAYS FOR THESE FIGURES (pointers, not advice)"; Db["A15"].font = BOLD
Db["A16"] = ('=IF(' + SOK + '=0,"",IF(B5=0,"No trading sales in this tax year yet.",IF(B5<=' + ALW + ',"Trading sales are £"&TEXT(' + ALW +
             ',"#,##0")&" or less: gov.uk says you usually don\'t need to tell HMRC, unless you need a tax return for another reason or the income is from your employer or a connected company or partnership. Keep your records.",'
             '"Trading sales are over £"&TEXT(' + ALW + ',"#,##0")&": gov.uk says you need to tell HMRC. If you don\'t already send a tax return, register for Self Assessment by 5 October "&(' +
             TY + '+1)&" (missed it? register now: HMRC then sets a deadline 3 months from its letter; penalties can apply). File online and pay by 31 January "&(' + TY + '+2)&", plus any payments on account. Take off the allowance or your costs, not both.")))'
             '&IF(AND(' + SOK + '=1,B8<0)," Your costs are more than your trading sales: you may be able to claim the loss on a tax return.","")')
Db["A17"] = ('=IF(' + SOK + '=0,"",IF(B11=0,"No own unwanted items sold in this tax year.",IF(B13>0,"You sold an own item for over £6,000: gov.uk says '
             'Capital Gains Tax may be due. See gov.uk HS293 (personal possessions).","Own unwanted items: gov.uk says you probably don\'t pay Income Tax on these. '
             'None is over £6,000 (sets count together: add those up yourself).")))')
Db["A18"] = (f'=IF({TY}>=2027,"From 2027-28 the allowance used is "&TEXT({ALW},"£#,##0")&" (announced in Budget 2026; check it became law). ","")'
             '&"Other income (a job, other self-employment) can change the answer. Check gov.uk, the HMRC helpline or an accountant."')
for r in (16, 17):
    Db.merge_cells(f"A{r}:H{r}"); Db[f"A{r}"].alignment = Alignment(wrap_text=True, vertical="top"); Db.row_dimensions[r].height = 48 if r == 16 else 30
Db["A18"].font = GREY
Db.conditional_formatting.add("A17", FormulaRule(formula=['$B$13>0'], fill=AMBER))
Db.conditional_formatting.add("A16", FormulaRule(formula=[f'$B$5>{ALW}'], fill=AMBER))
# month table
M1 = 21
for j, h in enumerate(["Month", "Trading sales £", "", "Costs £ (sales + other)", "Profit £", "Own items £"]):
    if h:
        c = Db.cell(row=M1 - 1, column=j + 1, value=h); c.font = H2; c.fill = HFILL; c.alignment = Alignment(wrap_text=True)
Db.row_dimensions[M1 - 1].height = 30
MON = ["Apr (from 6th)", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec", "Jan", "Feb", "Mar (to 5 Apr)"]
for i, m in enumerate(MON):
    r = M1 + i
    mm = f"({sl('tm')}={i + 1})"
    Db[f"A{r}"] = m
    Db[f"B{r}"] = f"=SUMPRODUCT({sl('trade')}*{inty}*{mm}*{sl('amt')})"
    Db[f"D{r}"] = f"=SUMPRODUCT({sl('trade')}*{inty}*{mm}*{sl('costs')})+SUMPRODUCT(({ol('ty')}={TY})*({ol('tm')}={i + 1})*{ol('amt')})"
    Db[f"E{r}"] = f"=B{r}-D{r}"
    Db[f"F{r}"] = f"=SUMPRODUCT({sl('own')}*{inty}*{mm}*{sl('amt')})"
    for c in "BDEF":
        outc(Db[f"{c}{r}"], '£#,##0.00;-£#,##0.00;-')
M2 = M1 + 11
Db[f"A{M2 + 1}"] = "Total"; Db[f"A{M2 + 1}"].font = BOLD
for c in "BDEF":
    Db[f"{c}{M2 + 1}"] = f"=SUM({c}{M1}:{c}{M2})"; outc(Db[f"{c}{M2 + 1}"], '£#,##0.00;-£#,##0.00;-'); Db[f"{c}{M2 + 1}"].font = BOLD
ch_ = BarChart(); ch_.type = "col"; ch_.title = "Trading sales and profit by month"; ch_.height = 7.5; ch_.width = 17
ch_.add_data(Reference(Db, min_col=2, min_row=M1 - 1, max_row=M2), titles_from_data=True)
ch_.add_data(Reference(Db, min_col=5, min_row=M1 - 1, max_row=M2), titles_from_data=True)
ch_.set_categories(Reference(Db, min_col=1, min_row=M1, max_row=M2))
ch_.y_axis.numFmt = '£#,##0'; ch_.x_axis.tickLblSkip = 1
ch_.roundedCorners = False; ch_.legend.position = "b"; ch_.legend.overlay = False; ch_.title.overlay = False
ch_.x_axis.delete = False; ch_.y_axis.delete = False
ch_.series[0].graphicalProperties.solidFill = "1E5631"; ch_.series[1].graphicalProperties.solidFill = "A9D08E"
Db.add_chart(ch_, f"A{M2 + 3}")
# platform check
PH = M2 + 19
Db[f"A{PH - 2}"] = f'=IF({SOK}=0,"","PLATFORM REPORTING CHECK: calendar year "&{CY}&" (1 January to 31 December)")'; Db[f"A{PH - 2}"].font = BOLD
Db[f"A{PH - 1}"] = ('=IF(' + SOK + '=0,"","Online platforms report you to HMRC unless you made fewer than 30 sales of goods AND received less than 2,000 euros (about £"&TEXT(' + EUR +
                    ',"#,##0")&") there in the year. All goods count, own items too (refunded £0 lines don\'t). Services are usually reported whatever the amount. Being reported doesn\'t by itself mean you owe tax.")')
Db[f"A{PH - 1}"].font = GREY
Db.merge_cells(f"A{PH - 1}:H{PH - 1}"); Db[f"A{PH - 1}"].alignment = Alignment(wrap_text=True, vertical="top"); Db.row_dimensions[PH - 1].height = 26
for j, h in enumerate(["Where", "Online platform?", "", "Sales of goods (number)", "Goods £", "Services (number)", "Services £"]):
    if h:
        c = Db.cell(row=PH, column=j + 1, value=h); c.font = H2; c.fill = HFILL; c.alignment = Alignment(wrap_text=True)
c = Db.cell(row=PH, column=8, value="What it means"); c.font = H2; c.fill = HFILL
Db.row_dimensions[PH].height = 30
Db.column_dimensions["H"].width = 46
incy = f"({sl('cy')}={CY})"
for i in range(NP):
    r = PH + 1 + i
    sr = P1 + i
    pm = f"({sl('pidx')}={i + 1})"
    Db[f"A{r}"] = f"=Settings!F{sr}"
    Db[f"B{r}"] = f'=IF(A{r}="","",IF(Settings!H{sr}="Yes","Yes","No"))'
    Db[f"D{r}"] = f'=IF(A{r}="","",SUMPRODUCT({sl('ok')}*(1-{sl('svc')})*{incy}*{pm}*({sl('amt')}>0)))'
    Db[f"E{r}"] = f'=IF(A{r}="","",SUMPRODUCT({sl('ok')}*(1-{sl('svc')})*{incy}*{pm}*{sl('amt')}))'
    Db[f"F{r}"] = f'=IF(A{r}="","",SUMPRODUCT({sl('svc')}*{incy}*{pm}*({sl('amt')}>0)))'
    Db[f"G{r}"] = f'=IF(A{r}="","",SUMPRODUCT({sl('svc')}*{incy}*{pm}*{sl('amt')}))'
    Db[f"H{r}"] = (f'=IF(OR({SOK}=0,A{r}=""),"",IF(B{r}<>"Yes",IF(D{r}+F{r}>0,"Not an online platform","")," "&IF(OR(D{r}>=30,E{r}>={EUR}),'
                   f'"Over the threshold: likely to be reported to HMRC",IF(F{r}>0,"Services: usually reported, any amount",'
                   f'IF(D{r}>0,"Under 30 sales and 2,000 euros: probably not reported","")))))')
    Db[f"H{r}"] = Db[f"H{r}"].value.replace('," "&IF(', ',IF(')
    for c in "ABDEFG":
        outc(Db[f"{c}{r}"], GBP if c in "EG" else ("0" if c in "DF" else None))
    Db[f"H{r}"].font = SMALLF
PE = PH + NP
Db.conditional_formatting.add(f"H{PH + 1}:H{PE}", FormulaRule(formula=[f'LEFT($H{PH + 1},4)="Over"'], fill=AMBER))
Db.conditional_formatting.add(f"H{PH + 1}:H{PE}", FormulaRule(formula=[f'LEFT($H{PH + 1},5)="Under"'], fill=GREEN))
Db[f"A{PE + 1}"] = "Each platform works out its own numbers (for example after refunds or in euros at its own rate), so treat this as a guide."
Db[f"A{PE + 1}"].font = GREY
CK = PE + 3
Db[f"A{CK}"] = "CHECKS"; Db[f"A{CK}"].font = BOLD


def probs(sheet, hcol, a, b):
    rng = f"{sheet}!${hcol}${a}:${hcol}${b}"
    return f'SUMPRODUCT(({rng}<>"OK")*({rng}<>""))'


sp, op = probs("Sales", Sh["check"], S1, S2), probs("'Other Costs'", Oh["check"], E1, E2)
okcy = f"SUMPRODUCT({sl('ok')}*{incy}*{sl('amt')})"
Db[f"K{CK}"] = (f'=IF(Settings!B{CHK_S}<>"All OK","Settings: "&Settings!B{CHK_S}&" ","")'
                f'&IF({sp}>0,{sp}&" Sales line(s) need fixing (pink). ","")'
                f'&IF({op}>0,{op}&" Other Costs line(s) need fixing (pink). ","")'
                f'&IF(OR(ROWS(Sales!$A$1:$A${S2})<>{S2},ROWS(\'Other Costs\'!$A$1:$A${E2})<>{E2},ROWS(Settings!$A$1:$A${P2})<>{P2}),"Rows were inserted or deleted: undo it (Ctrl+Z). ","")'
                f'&IF(OR(COUNT({sl("any")})<>{S2 - S1 + 1},COUNT({sl("costs")})<>{S2 - S1 + 1},COUNT({ol("any")})<>{E2 - E1 + 1},COUNT({ol("amt")})<>{E2 - E1 + 1}),"A row has lost its formulas (cut or cleared): undo it or get a fresh copy. ","")'
                f'&IF(COUNTA(Sales!$A${S2 + 1}:$I$1048576)+COUNTA(\'Other Costs\'!$A${E2 + 1}:$D$1048576)>0,"Something is typed below a table: it isn\'t counted. ","")'
                f'&IF(OR(ROUND(B{M2 + 1}-B5,2)<>0,ROUND(D{M2 + 1}-B6-B7,2)<>0,ROUND(F{M2 + 1}-B12,2)<>0,ROUND(E{M2 + 1}-B8,2)<>0,'
                f'ROUND(SUM(E{PH + 1}:E{PE})+SUM(G{PH + 1}:G{PE})-{okcy},2)<>0,'
                f'ROUND(SUM(Sales!$J${S1}:$J${S2})-SUMPRODUCT({sl("trade")}*({sl("amt")}-{sl("costs")})),2)<>0),'
                '"Totals don\'t add up (a worked-out cell was typed over?): undo it or get a fresh copy. ","")')
Db.merge_cells(f"B{CK}:H{CK + 1}")
Db[f"B{CK}"] = f'=IF(ISERROR(K{CK}),"A ROW WAS DELETED OR A FORMULA BROKE: UNDO IT (CTRL+Z) OR GET A FRESH COPY",IF(K{CK}="","All OK",TRIM(K{CK})))'
Db[f"B{CK}"].font = BOLD; Db[f"B{CK}"].border = BOX; Db[f"B{CK}"].alignment = Alignment(wrap_text=True, vertical="top")
Db.row_dimensions[CK].height = 30; Db.row_dimensions[CK + 1].height = 30
Db.conditional_formatting.add(f"B{CK}", FormulaRule(formula=[f'$B${CK}<>"All OK"'], fill=PINK))
Db[f"A{CK + 2}"] = "Only as good as what you type. Keep receipts and platform statements; check anything important on gov.uk."
Db[f"A{CK + 2}"].font = GREY
Db.column_dimensions["K"].hidden = True; Db[f"K{CK}"].font = GREY
finish(Db, f"A1:H{CK + 2}", orient="portrait")
print("Dashboard: months", M1, M2, "platforms", PH, PE, "CHECKS at", CK)

order = ["Start Here", "Dashboard", "Sales", "Other Costs", "Settings"]
wb._sheets = [wb[n] for n in order]
wb.active = 0
wb.save(OUT)
print("saved", OUT)
