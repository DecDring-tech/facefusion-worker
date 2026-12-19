"""Build product 31: Van Mileage vs Actual Costs & Working-from-Home Checker (HMRC simplified expenses, UK sole traders).
Run: python3 build_simplified.py -> Van-Mileage-vs-Actual-Costs-Checker-UK.xlsx, then recalc with the xlsx skill's recalc.py.
Rates and rules from gov.uk/simpler-income-tax-simplified-expenses (vehicles, working-from-home pages), checked 19 Dec 2026:
cars and goods vehicles 55p a mile for the first 10,000 business miles and 25p after, motorcycles 24p (2026-27);
45p / 25p / 24p before 6 April 2026. Working from home: 25-50 hours a month £10, 51-100 £18, 101+ £26."""
import datetime as dt
import os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
from openpyxl.utils import get_column_letter as CL_

OUT = os.environ.get("OUT_XLSX") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "Van-Mileage-vs-Actual-Costs-Checker-UK.xlsx")
F = "Arial"
BLUE = Font(name=F, color="0000FF"); BOLD = Font(name=F, bold=True); NORM = Font(name=F)
H1 = Font(name=F, bold=True, size=16, color="1F3864"); H2 = Font(name=F, bold=True, color="FFFFFF")
GREY = Font(name=F, italic=True, color="595959", size=9); SMALLF = Font(name=F, size=9)
HFILL = PatternFill("solid", fgColor="1F3864"); INFILL = PatternFill("solid", fgColor="FFF2CC")
OUTFILL = PatternFill("solid", fgColor="E2EFDA"); PINK = PatternFill("solid", fgColor="FFC7CE")
AMBER = PatternFill("solid", fgColor="FFE699")
thin = Side(style="thin", color="BFBFBF"); BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
GBP = '£#,##0.00;-£#,##0.00;-'; DATE = 'dd/mm/yyyy'; PCT = '0.0%'
D = dt.date
V1, V2 = 6, 10            # vehicles (5)
C1, C2 = 6, 805           # cost rows (800)
YS = "Settings!$B$8"; YE = "Settings!$B$9"
VTYPES = [("Van or goods vehicle", "VAN"), ("Car", "CAR"), ("Motorcycle", "MOTO")]
CTYPES = [("Fuel", "RUN"), ("Insurance", "RUN"), ("Repairs and servicing", "RUN"), ("Tyres", "RUN"), ("MOT", "RUN"),
          ("Road tax", "RUN"), ("Breakdown cover", "RUN"), ("Lease or hire payments", "RUN"), ("Finance interest", "RUN"),
          ("Tolls and congestion charges", "PARK"), ("Other running cost", "RUN"), ("Parking (business trips)", "PARK")]


def key(x):
    return f'IF(ISERROR({x}),"",UPPER(TRIM(SUBSTITUTE({x}&"","\u00a0"," "))))'


def chain(tests, final):
    out = final
    for t, m in reversed(tests):
        out = f"IF({t},{m},{out})"
    return out


def num_bad(c):
    return f'OR(AND(TRIM({c}&"")<>"",NOT(ISNUMBER({c}))),N({c})<0)'


def yn(c):
    k = key(c)
    return f'IF(OR({k}="YES",{k}="Y"),1,IF(OR({k}="NO",{k}="N",{k}=""),0,-1))'


wb = Workbook()
s = wb.active; s.title = "Start Here"; s.column_dimensions["A"].width = 120
lines = [
    ("Van Mileage vs Actual Costs Checker (and working from home) – one tax year", H1),
    ("HMRC lets sole traders claim a flat rate per business mile instead of the actual costs of a vehicle, and a flat monthly", NORM),
    ("amount for working from home. This file works out both ways for each vehicle so you can see which is more, and keeps the", NORM),
    ("records behind it.", NORM),
    ("", NORM),
    ("HOW TO USE", BOLD),
    ("1. 'Settings': the tax year (2026 = 6 April 2026 to 5 April 2027). The mileage rates for 2025-26 and 2026-27 are filled in;", NORM),
    ("   for later years, type the new rates from gov.uk when HMRC publishes them.", NORM),
    ("2. 'Vehicles': one row per vehicle: type, total miles and business miles for the tax year (from your mileage log),", NORM),
    ("   and two questions: have you ever claimed capital allowances for it, put its cost in your expenses, or claimed its actual", NORM),
    ("   costs in an earlier year; and are you already using the flat rate for it from an earlier year.", NORM),
    ("3. 'Costs': every running cost for each vehicle (fuel, insurance, repairs, tyres, MOT, road tax, lease, interest...).", NORM),
    ("   Parking, tolls and congestion charges for business trips go in too: they can be claimed on top of either method.", NORM),
    ("4. 'Home': the hours you worked at home each month (only if you run the business from home).", NORM),
    ("5. 'Dashboard': each vehicle's two figures, which method you're allowed, which is more, and the home flat rate.", NORM),
    ("Use the empty rows; don't insert rows above the first one. To remove a row, select its yellow cells and press Delete.", NORM),
    ("", NORM),
    ("COLOUR KEY", BOLD),
    ("Blue text on yellow = type here.   Green = worked out.   Pink = needs fixing (left out until it's fixed).   Amber = worth a look.", NORM),
    ("The example rows are made up: delete them before you start.", NORM),
    ("", NORM),
    ("THE RULES (gov.uk 'Simplified expenses', checked December 2026 – not tax advice)", BOLD),
    ("• Flat rates per business mile for 2026-27: cars and goods vehicles 55p for the first 10,000 miles, 25p after; motorcycles", NORM),
    ("  24p. Before 6 April 2026: 45p, 25p and 24p.", NORM),
    ("• The flat rate is instead of the actual costs of buying and running the vehicle (e.g. insurance, repairs, servicing, fuel).", NORM),
    ("  Parking, tolls and congestion charges for business trips, and other travel (e.g. train fares), can be claimed on top.", NORM),
    ("• Once you use the flat rate for a vehicle, you must keep using it for as long as you use that vehicle for the business.", NORM),
    ("• You can't use the flat rate for a vehicle you've ever claimed capital allowances for, or included as an expense", NORM),
    ("  when working out your profits (e.g. a van bought and claimed as an expense under the cash basis). HMRC's manual", NORM),
    ("  (BIM75005) also says you can only change to or from actual costs when the vehicle is replaced.", NORM),
    ("• You don't have to use flat rates for all your vehicles. Sole traders and partnerships with no company partners only.", NORM),
    ("• Working from home: only if you work 25 hours or more a month at home: 25–50 hours £10, 51–100 £18, 101 or more £26 a", NORM),
    ("  month. It doesn't include phone or internet: claim the business part of those at actual cost.", NORM),
    ("• The 10,000 miles at the higher rate is for all your cars and vans on the flat rate together, not each one (the law:", NORM),
    ("  ITTOIA 2005 section 94F). This file gives them to vehicles already on the flat rate first, then to the others in row order.", NORM),
    ("• Not worked out here: the cost of buying a vehicle (under the cash basis a van's price can usually be claimed as an", NORM),
    ("  expense, cars differ: that would add to the actual-costs side in the year you buy it, and rules out the flat rate),", NORM),
    ("  restrictions on car leases, living at your business premises, and your actual home costs (if you claim those instead", NORM),
    ("  of the working-from-home flat rate, leave the Home tab empty). gov.uk has a simplified expenses checker too.", NORM),
    ("• Printing Costs: select the rows you've used and choose Print Selection (the tab has 800 rows).", NORM),
    ("", NORM),
    ("• Made for desktop Microsoft Excel. Uses only long-standing functions and no macros. Not tested in Google Sheets or Numbers.", NORM),
    ("Made with the help of AI. The formulas were checked against worked examples.", GREY),
]
for i, (t, f) in enumerate(lines, 1):
    s.cell(row=i, column=1, value=t).font = f
s.page_setup.orientation = "portrait"; s.page_setup.fitToWidth = 1; s.page_setup.fitToHeight = 1
s.sheet_properties.pageSetUpPr.fitToPage = True
s.print_area = f"A1:A{len(lines)}"

# Lists
Ls = wb.create_sheet("Lists")
Ls["A1"] = "Vehicle type"; Ls["B1"] = "key"; Ls["D1"] = "Cost type"; Ls["E1"] = "kind"; Ls["G1"] = "Yes/No"
for i, (t, k) in enumerate(VTYPES, 2):
    Ls[f"A{i}"] = t; Ls[f"B{i}"] = k
for i, (t, k) in enumerate(CTYPES, 2):
    Ls[f"D{i}"] = t; Ls[f"E{i}"] = k; Ls[f"F{i}"] = "=" + key(f"D{i}")
Ls["G2"] = "Yes"; Ls["G3"] = "No"
for i, (t, k) in enumerate(VTYPES, 2):
    Ls[f"C{i}"] = "=" + key(f"A{i}")
Ls.sheet_state = "hidden"
VTL = f"Lists!$A$2:$A${len(VTYPES) + 1}"; VTK = f"Lists!$B$2:$B${len(VTYPES) + 1}"; VTU = f"Lists!$C$2:$C${len(VTYPES) + 1}"
CTL = f"Lists!$D$2:$D${len(CTYPES) + 1}"; CTK = f"Lists!$E$2:$E${len(CTYPES) + 1}"; CTU = f"Lists!$F$2:$F${len(CTYPES) + 1}"
YNL = "Lists!$G$2:$G$3"

# Settings
S = wb.create_sheet("Settings")
S.column_dimensions["A"].width = 52; S.column_dimensions["B"].width = 16; S.column_dimensions["C"].width = 70
S["A1"] = "Settings"; S["A1"].font = H1
S["A4"] = "Business name (optional)"; S["B4"] = "Example Roofing"
S["A5"] = "Tax year starts in (year)"; S["B5"] = 2026; S["B5"].number_format = "0"
S["C5"] = "2026 = 6 April 2026 to 5 April 2027."
for c in ("B4", "B5"):
    S[c].font = BLUE; S[c].fill = INFILL; S[c].border = BOX
S["A4"].font = BOLD; S["A5"].font = BOLD
S["E5"] = '=IFERROR(IF(AND(ISNUMBER(B5),B5>=2020,B5<=2040,INT(B5)=B5),B5,2026),2026)'
S["A8"] = "Tax year from"; S["A9"] = "Tax year to"
S["B8"] = "=DATE(E5,4,6)"; S["B9"] = "=DATE(E5+1,4,5)"
for c in ("B8", "B9"):
    S[c].number_format = DATE; S[c].fill = OUTFILL; S[c].border = BOX
S["A11"] = "MILEAGE RATES (£ per business mile)"; S["A11"].font = BOLD
S["B11"] = "Rate used"; S["B11"].font = BOLD; S["D11"] = "Your rate (only for years not listed)"; S["D11"].font = BOLD
rates = [(12, "Cars and goods vehicles – first 10,000 miles", 0.45, 0.55),
         (13, "Cars and goods vehicles – after 10,000 miles", 0.25, 0.25),
         (14, "Motorcycles", 0.24, 0.24)]
S.column_dimensions["D"].width = 16; S.column_dimensions["E"].hidden = True
S["F11"] = "2025-26"; S["G11"] = "2026-27"
for r, lab, r25, r26 in rates:
    S[f"A{r}"] = lab
    S[f"F{r}"] = r25; S[f"G{r}"] = r26
    S[f"B{r}"] = (f'=IF(E5<=2025,F{r},IF(E5=2026,G{r},IF(AND(ISNUMBER(D{r}),N(D{r})>0,N(D{r})<5),D{r},G{r})))')
    S[f"B{r}"].number_format = '£0.00'; S[f"B{r}"].fill = OUTFILL; S[f"B{r}"].border = BOX
    c = S[f"D{r}"]; c.font = BLUE; c.fill = INFILL; c.border = BOX; c.number_format = '£0.00'
    for col in "FG":
        S[f"{col}{r}"].number_format = '£0.00'; S[f"{col}{r}"].font = GREY
S["A15"] = "Source: gov.uk 'Simplified expenses – vehicles', checked 19 Dec 2026 (2026-27 rates; earlier years used the 2025-26 rates)."
S["A15"].font = GREY
S["A17"] = "WORKING FROM HOME (£ a month)"; S["A17"].font = BOLD
for r, lab, v in ((18, "25 to 50 hours a month", 10), (19, "51 to 100 hours a month", 18), (20, "101 hours or more a month", 26)):
    S[f"A{r}"] = lab; S[f"B{r}"] = v; S[f"B{r}"].number_format = GBP; S[f"B{r}"].fill = OUTFILL; S[f"B{r}"].border = BOX
S["A21"] = "Source: gov.uk 'Simplified expenses – working from home', checked 19 Dec 2026."; S["A21"].font = GREY
S["H23"] = ('=IF(ISERROR(B5),"Tax year: error value, retype it. ",IF(E5<>B5,"Tax year: type the year it starts, e.g. 2026 (2026 is used until you do). ",""))'
            '&IF(AND(E5>2026,OR(NOT(ISNUMBER(D12)),NOT(ISNUMBER(D13)),NOT(ISNUMBER(D14)))),"Mileage rates for "&E5&"-"&RIGHT(E5+1,2)&" aren\'t in this file: type them from gov.uk in column D (2026-27 rates are used until you do). ","")'
            '&IF(SUMPRODUCT(--ISERROR(D12:D14))>0,"Your rate: error value, clear it. ",IF(SUMPRODUCT((LEN(D12:D14&"")>0)*(ISNUMBER(D12:D14)=FALSE))+SUMPRODUCT(ISNUMBER(D12:D14)*((D12:D14<=0)+(D12:D14>=5)))>0,"Your rate: a number like 0.55. ",""))')
S.column_dimensions["H"].hidden = True
S["A23"] = "CHECKS"; S["A23"].font = BOLD
S["B23"] = '=IF(H23="","All OK",TRIM(H23))'; S["B23"].font = BOLD; S["B23"].border = BOX
S.merge_cells("B23:C23"); S["B23"].alignment = Alignment(wrap_text=True, vertical="top"); S.row_dimensions[23].height = 45
S.conditional_formatting.add("B23", FormulaRule(formula=['$B$23<>"All OK"'], fill=PINK))
dv = DataValidation(type="whole", operator="between", formula1="2020", formula2="2040", allow_blank=False,
                    showErrorMessage=True, errorTitle="Year", error="The year the tax year starts, e.g. 2026.")
S.add_data_validation(dv); dv.add("B5")
S.print_area = "A1:D23"
S.page_setup.orientation = "landscape"; S.page_setup.fitToWidth = 1; S.page_setup.fitToHeight = 1
S.sheet_properties.pageSetUpPr.fitToPage = True
R1 = "Settings!$B$12"; R2 = "Settings!$B$13"; RM = "Settings!$B$14"

# Vehicles
Vh = wb.create_sheet("Vehicles")
VN = "Vehicles"
Vh["A1"] = "Vehicles"; Vh["A1"].font = H1
Vh["A2"] = '="Tax year "&TEXT(Settings!B8,"dd/mm/yyyy")&" to "&TEXT(Settings!B9,"dd/mm/yyyy")&". Miles from your mileage log for this tax year."'
Vh["A2"].font = GREY
vh = ["Vehicle (name or reg)", "Type (pick)", "Ever claimed capital\nallowances, its cost, or\nits actual costs? (Yes/No)",
      "Already using the\nflat rate for it from\nan earlier year? (Yes/No)", "Total miles\nthis tax year", "Business miles\nthis tax year", "Notes",
      "Business\nshare", "Running costs £\n(all)", "Actual costs\nclaim £", "Flat rate\nclaim £", "Parking, tolls £\n(on top)", "What you can claim", "Check"]
vw = [22, 18, 20, 20, 12, 13, 16, 9, 13, 12, 12, 10, 46, 30]
for j, (h, w) in enumerate(zip(vh, vw), 1):
    c = Vh.cell(row=5, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
    c.alignment = Alignment(wrap_text=True, vertical="center"); Vh.column_dimensions[c.column_letter].width = w
Vh.row_dimensions[5].height = 46
vhelp = ["any", "name key", "type", "ca", "flat", "share", "run", "actual", "flatamt", "park", "ok", "check", "verdict", "best",
         "typed over", "carvan", "fbm", "avail", "chosen"]
VH = {h: CL_(15 + i) for i, h in enumerate(vhelp)}
for h, col in VH.items():
    Vh[f"{col}5"] = "h: " + h; Vh[f"{col}5"].font = GREY


def vr(h):
    col = VH.get(h, h)
    return f"{VN}!${col}${V1}:${col}${V2}"


Co = wb.create_sheet("Costs")
CN = "Costs"


def cr(h):
    return f"{CN}!${h}${C1}:${h}${C2}"


for r in range(V1, V2 + 1):
    g = {h: f"{c}{r}" for h, c in VH.items()}
    pos = f"ROWS($A${V1}:$A{r})"
    Vh[g["any"]] = f'=IFERROR(IF(SUMPRODUCT(LEN(TRIM(A{r}:G{r})))>0,1,0),1)'
    Vh[g["name key"]] = "=" + key(f"A{r}")
    Vh[g["type"]] = f'=IF(ISERROR(B{r}),"?",IF(TRIM(B{r}&"")="","",IFERROR(INDEX({VTK},MATCH({key(f"B{r}")},{VTU},0)),"?")))'
    Vh[g["ca"]] = "=" + yn(f"C{r}")
    Vh[g["flat"]] = "=" + yn(f"D{r}")
    Vh[g["check"]] = "=" + chain([
        (f"SUMPRODUCT(--ISERROR(A{r}:G{r}))>0", '"ERROR VALUE IN ROW: RETYPE IT"'),
        (f'{g["any"]}=0', '""'),
        (f'{g["name key"]}=""', '"NO NAME"'),
        (f'COUNTIF({vr("name key")},{g["name key"]})>1', '"SAME NAME TWICE"'),
        (f'{g["type"]}=""', '"PICK A TYPE"'),
        (f'{g["type"]}="?"', '"TYPE NOT IN THE LIST"'),
        (f'{g["ca"]}<0', '"CAPITAL ALLOWANCES: YES OR NO"'),
        (f'{g["flat"]}<0', '"FLAT RATE ALREADY: YES OR NO"'),
        (f'AND({g["ca"]}=1,{g["flat"]}=1)', '"CAN\'T BE BOTH YES: CHECK WITH YOUR ACCOUNTANT"'),
        (f'TRIM(E{r}&"")=""', '"TYPE THE TOTAL MILES"'),
        (num_bad(f"E{r}"), '"TOTAL MILES: A NUMBER, 0 OR MORE"'),
        (f'TRIM(F{r}&"")=""', '"TYPE THE BUSINESS MILES (0 IF NONE)"'),
        (num_bad(f"F{r}"), '"BUSINESS MILES: A NUMBER, 0 OR MORE"'),
        (f"N(F{r})>N(E{r})", '"BUSINESS MILES ARE MORE THAN TOTAL MILES"'),
        (f'AND(N(E{r})=0,IFERROR(SUMPRODUCT(({cr("M")}={pos})*ISNUMBER({cr("D")})*({cr("D")}>0)),0)>0)',
         '"TOTAL MILES IS 0 BUT IT HAS COSTS"'),
    ], '"OK"')
    Vh[f"N{r}"] = f'={g["check"]}'
    ok = g["ok"]
    Vh[ok] = f'=IF({g["check"]}="OK",1,0)'
    Vh[g["share"]] = f'=IF(OR({ok}<>1,N(E{r})=0),0,N(F{r})/N(E{r}))'
    Vh[g["run"]] = f'=IF({ok}<>1,0,ROUND(SUMPRODUCT(({cr("M")}={pos})*({cr("P")}=1)*({cr("N")}="RUN")*{cr("O")}),2))'
    Vh[g["park"]] = f'=IF({ok}<>1,0,ROUND(SUMPRODUCT(({cr("M")}={pos})*({cr("P")}=1)*({cr("N")}="PARK")*{cr("O")}),2))'
    Vh[g["actual"]] = f'=ROUND({g["run"]}*{g["share"]},2)'
    bm = f"N(F{r})"
    fb, ch, av = VH["fbm"], VH["chosen"], VH["avail"]
    Vh[g["fbm"]] = f'=IF(AND({ok}=1,{g["flat"]}=1,{g["type"]}<>"MOTO"),{bm},0)'
    Vh[g["avail"]] = (f'=IF({g["flat"]}=1,MAX(0,10000-SUM({fb}${V1 - 1}:{fb}{r - 1})),'
                      f'MAX(0,10000-SUM({vr("fbm")})-SUM({ch}${V1 - 1}:{ch}{r - 1})))')
    Vh[g["flatamt"]] = (f'=IF({ok}<>1,0,ROUND(IF({g["type"]}="MOTO",{bm}*{RM},MIN({bm},{g["avail"]})*{R1}+({bm}-MIN({bm},{g["avail"]}))*{R2}),2))')
    Vh[g["chosen"]] = (f'=IF(AND({ok}=1,{g["flat"]}=0,{g["ca"]}=0,{g["type"]}<>"MOTO",{bm}>0,{g["flatamt"]}>{g["actual"]}),{bm},0)')
    Vh[g["carvan"]] = f'=IF(AND({ok}=1,{g["type"]}<>"MOTO"),{bm},0)'
    Vh[f"H{r}"] = f'=IF({ok}<>1,"",{g["share"]})'
    Vh[f"I{r}"] = f'=IF({ok}<>1,"",{g["run"]})'
    Vh[f"J{r}"] = f'=IF({ok}<>1,"",{g["actual"]})'
    Vh[f"K{r}"] = f'=IF({ok}<>1,"",IF({g["ca"]}=1,"Not allowed",{g["flatamt"]}))'
    Vh[f"L{r}"] = f'=IF({ok}<>1,"",{g["park"]})'
    diff = f'TEXT(ABS({g["flatamt"]}-{g["actual"]}),"£#,##0.00")'
    Vh[g["verdict"]] = "=" + chain([
        (f'{ok}<>1', '""'),
        (f'{g["flat"]}=1', f'"Flat rate (you must stay on it for this vehicle): "&TEXT({g["flatamt"]},"£#,##0.00")'),
        (f'{g["ca"]}=1', f'"Actual costs (you can\'t switch this vehicle to the flat rate): "&TEXT({g["actual"]},"£#,##0.00")'),
        (f'N(F{r})=0', '"No business miles: nothing to claim for this vehicle"'),
        (f'{g["flatamt"]}>{g["actual"]}', f'"Flat rate is "&{diff}&" more than running costs (buying the vehicle not included). Choosing it means staying on it for this vehicle"'),
        (f'{g["flatamt"]}<{g["actual"]}', f'"Actual costs are "&{diff}&" more (so far this year)"'),
    ], '"Both the same"')
    Vh[f"M{r}"] = f'={g["verdict"]}'
    Vh[g["best"]] = (f'=IF({ok}<>1,0,IF({g["flat"]}=1,{g["flatamt"]},IF({g["ca"]}=1,{g["actual"]},MAX({g["flatamt"]},{g["actual"]}))))')
    Vh[g["typed over"]] = (f'=IFERROR(IF(OR(N{r}<>{g["check"]},M{r}<>{g["verdict"]}),1,IF({ok}<>1,0,'
                           f'IF(OR(N(J{r})<>{g["actual"]},N(I{r})<>{g["run"]}),1,0))),1)')
    for col in "ABCDEFG":
        c = Vh[f"{col}{r}"]; c.font = BLUE; c.fill = INFILL; c.border = BOX
    for col in "HIJKLMN":
        c = Vh[f"{col}{r}"]; c.fill = OUTFILL; c.border = BOX; c.alignment = Alignment(wrap_text=True, vertical="top")
    Vh[f"H{r}"].number_format = PCT
    for col in "IJKL":
        Vh[f"{col}{r}"].number_format = GBP
    for col in "EF":
        Vh[f"{col}{r}"].number_format = '#,##0'
    for col in VH.values():
        Vh[f"{col}{r}"].font = GREY
    Vh.row_dimensions[r].height = 30
Vh.column_dimensions.group(VH["any"], VH[vhelp[-1]], hidden=True)
Vh.conditional_formatting.add(f"N{V1}:N{V2}", FormulaRule(formula=[f'AND($N{V1}<>"",$N{V1}<>"OK")'], fill=PINK))
for rng_, src in ((f"B{V1}:B{V2}", VTL), (f"C{V1}:D{V2}", YNL)):
    dv = DataValidation(type="list", formula1=src, allow_blank=True, showErrorMessage=True, errorTitle="Pick", error="Pick from the list.")
    Vh.add_data_validation(dv); dv.add(rng_)
dv = DataValidation(type="decimal", operator="between", formula1="0", formula2="1000000", allow_blank=True,
                    showErrorMessage=True, errorTitle="Miles", error="A number of miles, 0 or more.")
Vh.add_data_validation(dv); dv.add(f"E{V1}:F{V2}")
for i, row in enumerate([("Transit (example)", "Van or goods vehicle", "No", "No", 18000, 14500, ""),
                         ("Old Caddy (example)", "Van or goods vehicle", "Yes", "No", 6000, 3000, "Bought 2025, cost claimed"),
                         ("Car (example)", "Car", "No", "Yes", 9000, 2000, "On flat rate since 2024")]):
    for j, v in enumerate(row):
        if v not in (None, ""):
            Vh.cell(row=V1 + i, column=j + 1, value=v)
Vh.print_area = f"A1:N{V2}"
Vh.page_setup.orientation = "landscape"; Vh.page_setup.fitToWidth = 1; Vh.page_setup.fitToHeight = 1
Vh.sheet_properties.pageSetUpPr.fitToPage = True

# Costs
Co["A1"] = "Vehicle costs"; Co["A1"].font = H1
Co["A2"] = '="Tax year "&TEXT(Settings!B8,"dd/mm/yyyy")&" to "&TEXT(Settings!B9,"dd/mm/yyyy")&". What you paid (with VAT if you\'re not VAT registered)."'
Co["A2"].font = GREY
chh = ["Date", "Vehicle (as on Vehicles)", "Cost type (pick)", "Amount £", "Receipt ref / notes", "In this\ntax year?", "Check"]
cw = [12, 22, 26, 12, 26, 12, 36]
for j, (h, w) in enumerate(zip(chh, cw), 1):
    c = Co.cell(row=5, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
    c.alignment = Alignment(wrap_text=True, vertical="center"); Co.column_dimensions[c.column_letter].width = w
Co.row_dimensions[5].height = 30
for col, h in zip("LMNOPQRS", ["h: any", "h: vehicle#", "h: kind", "h: amount", "h: in year", "h: check", "h: problem key", "h: typed over"]):
    Co[f"{col}5"] = h; Co[f"{col}5"].font = GREY
for r in range(C1, C2 + 1):
    Co[f"L{r}"] = f'=IFERROR(IF(SUMPRODUCT(LEN(TRIM(A{r}:E{r})))>0,1,0),1)'
    Co[f"M{r}"] = f'=IF({key(f"B{r}")}="",0,IFERROR(MATCH({key(f"B{r}")},{vr("name key")},0),0))'
    Co[f"N{r}"] = f'=IF(ISERROR(C{r}),"?",IF(TRIM(C{r}&"")="","",IFERROR(INDEX({CTK},MATCH({key(f"C{r}")},{CTU},0)),"?")))'
    Co[f"Q{r}"] = "=" + chain([
        (f"SUMPRODUCT(--ISERROR(A{r}:E{r}))>0", '"ERROR VALUE IN ROW: RETYPE IT"'),
        (f"L{r}=0", '""'),
        (f'TRIM(A{r}&"")=""', '"NO DATE"'),
        (f'OR(NOT(ISNUMBER(A{r})),N(A{r})<36526,N(A{r})>73051)', '"DATE: TYPE A REAL DATE"'),
        (f'{key(f"B{r}")}=""', '"PICK THE VEHICLE"'),
        (f"M{r}=0", '"VEHICLE NOT ON THE VEHICLES TAB"'),
        (f'INDEX({vr("ok")},M{r})<>1', '"FIX THIS VEHICLE\'S ROW FIRST"'),
        (f'N{r}=""', '"PICK A COST TYPE"'),
        (f'N{r}="?"', '"COST TYPE NOT IN THE LIST"'),
        (f'TRIM(D{r}&"")=""', '"NO AMOUNT"'),
        (num_bad(f"D{r}"), '"AMOUNT: A NUMBER, 0 OR MORE"'),
    ], '"OK"')
    Co[f"G{r}"] = f"=Q{r}"
    Co[f"P{r}"] = f'=IF(Q{r}<>"OK",0,IF(AND(INT(A{r})>={YS},INT(A{r})<={YE}),1,0))'
    Co[f"O{r}"] = f'=IF(Q{r}<>"OK",0,ROUND(N(D{r}),2))'
    Co[f"F{r}"] = f'=IF(Q{r}<>"OK","",IF(P{r}=1,"Yes","NO: LEFT OUT"))'
    Co[f"R{r}"] = f'=IF(AND(Q{r}<>"",Q{r}<>"OK"),ROW(),"")'
    Co[f"S{r}"] = f'=IFERROR(IF(G{r}<>Q{r},1,0),1)'
    for col in "ABCDE":
        c = Co[f"{col}{r}"]; c.font = BLUE; c.fill = INFILL; c.border = BOX
    for col in "FG":
        c = Co[f"{col}{r}"]; c.fill = OUTFILL; c.border = BOX
    Co[f"A{r}"].number_format = DATE; Co[f"D{r}"].number_format = GBP
    for col in "LMNOPQRS":
        Co[f"{col}{r}"].font = GREY
Co.column_dimensions.group("L", "S", hidden=True)
Co.freeze_panes = "A6"
Co.conditional_formatting.add(f"G{C1}:G{C2}", FormulaRule(formula=[f'AND($G{C1}<>"",$G{C1}<>"OK")'], fill=PINK))
Co.conditional_formatting.add(f"F{C1}:F{C2}", FormulaRule(formula=[f'LEFT($F{C1},2)="NO"'], fill=AMBER))
dv = DataValidation(type="list", formula1=f"{VN}!$A${V1}:$A${V2}", allow_blank=True, showErrorMessage=False)
Co.add_data_validation(dv); dv.add(f"B{C1}:B{C2}")
dv = DataValidation(type="list", formula1=CTL, allow_blank=True, showErrorMessage=True, errorTitle="Pick", error="Pick a cost type.")
Co.add_data_validation(dv); dv.add(f"C{C1}:C{C2}")
dv = DataValidation(type="date", operator="between", formula1="36526", formula2="73051", allow_blank=True,
                    showErrorMessage=True, errorTitle="Date", error="Type a date.")
Co.add_data_validation(dv); dv.add(f"A{C1}:A{C2}")
dv = DataValidation(type="decimal", operator="between", formula1="0", formula2="1000000", allow_blank=True,
                    showErrorMessage=True, errorTitle="Amount", error="An amount, 0 or more.")
Co.add_data_validation(dv); dv.add(f"D{C1}:D{C2}")
T = "Transit (example)"; K_ = "Old Caddy (example)"; CAR = "Car (example)"
cost_ex = [(D(2026, 4, 30), T, "Fuel", 2400), (D(2026, 5, 1), T, "Insurance", 1450), (D(2026, 6, 12), T, "Repairs and servicing", 620),
           (D(2026, 7, 3), T, "Tyres", 380), (D(2026, 9, 1), T, "Road tax", 345), (D(2026, 9, 20), T, "MOT", 55),
           (D(2026, 10, 2), T, "Finance interest", 900), (D(2026, 11, 5), T, "Parking (business trips)", 64),
           (D(2026, 5, 20), K_, "Fuel", 900), (D(2026, 8, 10), K_, "Insurance", 700), (D(2026, 8, 30), CAR, "Parking (business trips)", 12),
           (D(2026, 3, 28), T, "Fuel", 150)]
for i, (dd, v, t, a) in enumerate(cost_ex):
    r = C1 + i
    Co[f"A{r}"] = dd; Co[f"B{r}"] = v; Co[f"C{r}"] = t; Co[f"D{r}"] = a
Co.print_title_rows = "5:5"; Co.page_setup.orientation = "portrait"
Co.page_setup.fitToWidth = 1; Co.page_setup.fitToHeight = 0; Co.sheet_properties.pageSetUpPr.fitToPage = True

# Home
Hm = wb.create_sheet("Home")
Hm["A1"] = "Working from home"; Hm["A1"].font = H1
Hm["A2"] = "Hours you worked on the business at home each month (whole hours). Under 25 hours a month: no flat rate that month."
Hm["A2"].font = GREY
for j, (h, w) in enumerate([("Month", 18), ("Hours at home", 14), ("Flat rate £", 12), ("Check", 30)], 1):
    c = Hm.cell(row=5, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
    Hm.column_dimensions[c.column_letter].width = w
hours_ex = [30, 30, 60, 20, 0, 45, 110, 40, None, None, None, None]
for m in range(12):
    r = 6 + m
    Hm[f"A{r}"] = f'=TEXT(DATE(Settings!$E$5+IF({m}>8,1,0),MOD({m}+3,12)+1,1),"mmmm yyyy")'
    if hours_ex[m] is not None:
        Hm[f"B{r}"] = hours_ex[m]
    Hm[f"D{r}"] = (f'=IF(ISERROR(B{r}),"ERROR VALUE: RETYPE IT",IF(TRIM(B{r}&"")="","",IF(OR(NOT(ISNUMBER(B{r})),N(B{r})<0,N(B{r})>744),'
                   f'"HOURS: A NUMBER FROM 0 TO 744","")))')
    Hm[f"C{r}"] = (f'=IF(OR(ISERROR(B{r}),D{r}<>""),0,IF(N(B{r})>=101,Settings!$B$20,IF(N(B{r})>=51,Settings!$B$19,'
                   f'IF(N(B{r})>=25,Settings!$B$18,0))))')
    Hm[f"B{r}"].font = BLUE; Hm[f"B{r}"].fill = INFILL
    for col in "ABCD":
        Hm[f"{col}{r}"].border = BOX
    Hm[f"C{r}"].number_format = GBP; Hm[f"C{r}"].fill = OUTFILL
    Hm[f"D{r}"].font = Font(name=F, bold=True, color="C00000", size=9)
Hm["A18"] = "Total"; Hm["A18"].font = BOLD; Hm["C18"] = "=SUM(C6:C17)"; Hm["C18"].number_format = GBP; Hm["C18"].font = BOLD
Hm["A20"] = "Hours of 50.5 count in the 25–50 band and 100.5 in the 51–100 band (gov.uk's bands are whole hours)."
Hm["A20"].font = GREY
Hm["A21"] = "Phone and internet aren't covered by the flat rate: claim the business part at actual cost."; Hm["A21"].font = GREY
Hm["A22"] = "If you claim your actual home costs instead of the flat rate, leave this tab empty."; Hm["A22"].font = GREY
dv = DataValidation(type="decimal", operator="between", formula1="0", formula2="744", allow_blank=True,
                    showErrorMessage=True, errorTitle="Hours", error="Hours in the month, 0 to 744.")
Hm.add_data_validation(dv); dv.add("B6:B17")
Hm.print_area = "A1:D22"

# Dashboard
Db = wb.create_sheet("Dashboard", 1)
for col, w in zip("ABCDEFG", [24, 13, 13, 13, 13, 56, 3]):
    Db.column_dimensions[col].width = w
Db["A1"] = '="Van & Home Expenses Check"&IF(ISERROR(Settings!B4),"",IF(TRIM(Settings!B4&"")="",""," - "&TRIM(Settings!B4&"")))'
Db["A1"].font = H1
Db["A2"] = ('="Tax year "&TEXT(Settings!B8,"dd/mm/yyyy")&" to "&TEXT(Settings!B9,"dd/mm/yyyy")&". Mileage rates used: "'
            '&TEXT(Settings!B12*100,"0")&"p / "&TEXT(Settings!B13*100,"0")&"p (motorcycles "&TEXT(Settings!B14*100,"0")&"p)."')
Db["A2"].font = GREY
Db["A4"] = "VEHICLES"; Db["A4"].font = BOLD
for j, h in enumerate(["Vehicle", "Business\nmiles", "Actual costs\nclaim £", "Flat rate\nclaim £", "Parking, tolls\n£ (on top)", "What you can claim"], 1):
    c = Db.cell(row=5, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
    c.alignment = Alignment(wrap_text=True, vertical="center")
Db.row_dimensions[5].height = 30
NV = V2 - V1 + 1
for k in range(1, NV + 1):
    r = 5 + k
    for j, col in enumerate(["A", "F", "J", "K", "L", "M"], 1):
        c = Db.cell(row=r, column=j)
        c.value = f'=IFERROR(IF(INDEX({vr("ok")},{k})<>1,"",INDEX({VN}!${col}${V1}:${col}${V2},{k})),"")'
        c.border = BOX; c.font = SMALLF; c.alignment = Alignment(wrap_text=True, vertical="top")
        if j in (3, 4, 5):
            c.number_format = GBP
        if j == 2:
            c.number_format = '#,##0'
    Db.row_dimensions[r].height = 28
TR = 6 + NV
Db[f"A{TR}"] = "Vehicle claim (best allowed)"; Db[f"A{TR}"].font = BOLD
Db[f"C{TR}"] = f'=SUM({vr("best")})'; Db[f"C{TR}"].number_format = GBP; Db[f"C{TR}"].font = BOLD
Db[f"C{TR}"].fill = OUTFILL; Db[f"C{TR}"].border = BOX
Db[f"A{TR + 1}"] = "Parking, tolls, congestion (on top)"; Db[f"C{TR + 1}"] = f'=SUM({vr("park")})'
Db[f"A{TR + 2}"] = "Working from home flat rate (if used)"; Db[f"C{TR + 2}"] = "=Home!C18"
Db[f"A{TR + 3}"] = "Total of the three"; Db[f"A{TR + 3}"].font = BOLD; Db[f"C{TR + 3}"] = f"=SUM(C{TR}:C{TR + 2})"
for r in range(TR + 1, TR + 4):
    Db[f"C{r}"].number_format = GBP; Db[f"C{r}"].fill = OUTFILL; Db[f"C{r}"].border = BOX
Db[f"C{TR + 3}"].font = BOLD
Db[f"A{TR + 4}"] = ("These are expenses for your Self Assessment. Not tax advice: check gov.uk or an accountant.")
Db[f"A{TR + 4}"].font = GREY
Db[f"A{TR + 5}"] = (f'=IF(SUM({vr("fbm")})+SUM({vr("chosen")})>10000,"Your cars and vans on the flat rate have "&TEXT(SUM({vr("fbm")})+SUM({vr("chosen")}),"#,##0")'
                    f'&" business miles between them: only 10,000 get the higher rate in total (already-on-flat-rate vehicles first, then row order).","")')
Db[f"A{TR + 5}"].font = GREY
CK = TR + 6
nof = f'IFERROR(SUMPRODUCT((LEN(TRIM({CN}!$A${C1}:$A${C2}&{CN}!$B${C1}:$B${C2}&{CN}!$D${C1}:$D${C2}))>0)*({CN}!$G${C1}:$G${C2}="")),0)'
Db[f"H{CK}"] = ('=IF(Settings!B23<>"All OK","Settings: "&Settings!B23&" ","")'
                f'&IF(COUNTIF({VN}!$N${V1}:$N${V2},"?*")-COUNTIF({VN}!$N${V1}:$N${V2},"OK")>0,"A Vehicles row needs fixing (left out). ","")'
                f'&IF(COUNT({cr("R")})>0,COUNT({cr("R")})&" Costs row(s) need fixing (left out). ","")'
                f'&IF(SUMPRODUCT(({cr("Q")}="OK")*({cr("P")}=0))>0,SUMPRODUCT(({cr("Q")}="OK")*({cr("P")}=0))&" Costs row(s) are dated outside this tax year (left out). ","")'
                f'&IF(COUNTIF(Home!$D$6:$D$17,"?*")>0,"Home: an hours figure needs fixing. ","")'
                f'&IF(OR(ROWS({CN}!$A$1:$A${C2})<>{C2},ROWS({VN}!$A$1:$A${V2})<>{V2},ROWS(Home!$A$6:$A$17)<>12),"Rows were inserted or deleted on Vehicles, Costs or Home: undo it (Ctrl+Z). To empty a row, select its yellow cells and press Delete. ","")'
                f'&IF(SUM({vr("typed over")})+SUM({cr("S")})>0,"A green (worked-out) cell has been typed over: copy the formula back from the row above. ","")'
                f'&IF({nof}>0,"A Costs row has lost its formulas: copy a working row\'s formulas over it. ","")'
                f'&IF(COUNTA({CN}!$A${C2 + 1}:$E$3000)>0,"Something is typed below row {C2} on Costs: it is left out. ","")')
Db[f"H{CK}"].font = GREY; Db.column_dimensions["H"].hidden = True
Db[f"A{CK}"] = "CHECKS"; Db[f"A{CK}"].font = BOLD; Db[f"A{CK}"].alignment = Alignment(vertical="top")
Db.merge_cells(f"B{CK}:F{CK + 1}")
Db[f"B{CK}"] = f'=IF(H{CK}="","All OK",TRIM(H{CK}))'; Db[f"B{CK}"].font = BOLD; Db[f"B{CK}"].border = BOX
Db[f"B{CK}"].alignment = Alignment(wrap_text=True, vertical="top")
Db.conditional_formatting.add(f"B{CK}", FormulaRule(formula=[f'$B${CK}<>"All OK"'], fill=PINK))
PL = CK + 3
Db[f"A{PL}"] = "COSTS ROWS TO FIX"; Db[f"A{PL}"].font = BOLD
for k in range(1, 9):
    rr = f"SMALL({cr('R')},{k})"
    Db[f"A{PL + k}"] = f'=IF(COUNT({cr("R")})<{k},"","Row "&{rr}&": "&INDEX({CN}!$Q:$Q,{rr}))'
    Db[f"A{PL + k}"].font = Font(name=F, size=9, color="C00000")
Db[f"A{PL + 9}"] = f'=IF(COUNT({cr("R")})>8,"...and "&(COUNT({cr("R")})-8)&" more: see the Check column","")'
Db.print_area = f"A1:F{PL + 9}"
Db.page_setup.orientation = "landscape"; Db.page_setup.fitToWidth = 1; Db.page_setup.fitToHeight = 1
Db.sheet_properties.pageSetUpPr.fitToPage = True

for ws_ in wb.worksheets:
    ws_.page_setup.paperSize = 9
wb.move_sheet("Lists", offset=10)
wb.active = 0
wb.save(OUT)
print("saved", OUT)
