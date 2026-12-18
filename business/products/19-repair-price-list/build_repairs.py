"""Build product 19: Roof Repair Price List Builder.
python build_repairs.py -> Roof-Repair-Price-List-Builder.xlsx ; then recalc with the xlsx skill's recalc.py"""
import os
from copy import copy
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Roof-Repair-Price-List-Builder.xlsx")
F = "Arial"
BLUE = Font(name=F, color="0000FF"); BOLD = Font(name=F, bold=True); NORM = Font(name=F)
H1 = Font(name=F, bold=True, size=16, color="1F3864"); H2 = Font(name=F, bold=True, color="FFFFFF")
GREY = Font(name=F, italic=True, color="595959", size=9)
HFILL = PatternFill("solid", fgColor="1F3864"); INFILL = PatternFill("solid", fgColor="FFF2CC")
OUTFILL = PatternFill("solid", fgColor="E2EFDA")
thin = Side(style="thin", color="BFBFBF"); BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
GBP = '£#,##0.00;(£#,##0.00);-'; GBP0 = '£#,##0;(£#,##0);-'
wb = Workbook()


def inp(c, fmt=None):
    c.font = BLUE; c.fill = INFILL; c.border = BOX
    if fmt: c.number_format = fmt


# ---------- Start Here ----------
s = wb.active; s.title = "Start Here"; s.column_dimensions["A"].width = 105
for i, (t, f) in enumerate([
    ("Roof Repair Price List Builder", H1),
    ("Work out a fair, consistent price for your everyday repairs, and print a 'prices from' list for phone enquiries.", NORM),
    ("", NORM),
    ("HOW TO USE", BOLD),
    ("1. 'Settings': your day rate (labour only), hours in a day, materials mark-up, minimum charge and VAT.", NORM),
    ("2. 'Repairs': for each repair, type the people, hours on site, materials and access cost (ladder, tower, scaffold).", NORM),
    ("   The EXAMPLE times and costs are made up. Replace every one with your own figures from real jobs.", BOLD),
    ("3. The price is worked out for you, rounded up to your chosen £ step and never below your minimum charge.", NORM),
    ("4. 'Price Guide': a clean list to print or send. It shows 'from' prices for each repair you mark 'Show = Yes'.", NORM),
    ("", NORM),
    ("COLOUR KEY", BOLD),
    ("Blue text on yellow = type here.   Black = worked out for you.", NORM),
    ("", NORM),
    ("GOOD TO KNOW", BOLD),
    ("• A 'from' price is a starting price. Always say the final price is confirmed after you've seen the roof.", NORM),
    ("  Displayed prices must not mislead (Digital Markets, Competition and Consumers Act 2024 / CMA guidance). If VAT applies,", NORM),
    ("  show prices including VAT to householders.", NORM),
    ("• Scaffold is usually priced per job. Use the 'Access' column or quote it separately.", NORM),
    ("• Works in Excel and Google Sheets.", NORM),
    ("", NORM),
    ("Made with the help of AI. The formulas were checked against worked examples.", GREY),
], 1):
    s.cell(row=i, column=1, value=t).font = f

# ---------- Settings ----------
S = wb.create_sheet("Settings")
S.column_dimensions["A"].width = 48; S.column_dimensions["B"].width = 14; S.column_dimensions["C"].width = 52
S["A1"] = "Settings"; S["A1"].font = H1
rows = [(3, "Day rate per person (labour only, ex VAT)", 250, GBP, "From a day-rate calculator or your current rate"),
        (4, "Hours in a working day", 8, '0.0', ""),
        (5, "Materials mark-up %", 0.15, '0%', ""),
        (6, "Access mark-up % (hire of tower, cherry picker, scaffold)", 0.10, '0%', ""),
        (7, "Minimum charge (ex VAT)", 120, GBP, "The least you'd go out for"),
        (8, "Round prices UP to the nearest £", 5, GBP0, "e.g. 5 → £187.40 becomes £190"),
        (9, "VAT-registered? (Yes/No)", "No", None, "If Yes, the guide shows prices including 20% VAT"),
        (10, "Hourly labour rate per person (worked out)", "=B3/B4", GBP, "")]
for r, lab, v, fmt, note in rows:
    S[f"A{r}"] = lab; S[f"A{r}"].border = BOX
    c = S[f"B{r}"]; c.value = v; c.border = BOX
    if fmt: c.number_format = fmt
    if not (isinstance(v, str) and v.startswith("=")): inp(c, fmt)
    S[f"C{r}"] = note; S[f"C{r}"].font = GREY
S["B10"].fill = OUTFILL
dv = DataValidation(type="list", formula1='"Yes,No"', allow_blank=False); S.add_data_validation(dv); dv.add("B9")
dv = DataValidation(type="decimal", operator="greaterThan", formula1="0", allow_blank=False, showErrorMessage=True,
                    error="Type a positive amount, e.g. 1, 5 or 10"); S.add_data_validation(dv); dv.add("B8")

# ---------- Repairs ----------
R = wb.create_sheet("Repairs")
R["A1"] = "Repairs — build your prices"; R["A1"].font = H1
R["A2"] = ("EXAMPLE figures: replace with your own. 'Job' = a whole visit (minimum charge applies). 'Per unit' = price per tile/metre "
           "etc., added on to a job (no minimum, rounded up to £1).")
R["A2"].font = GREY
hdr = ["Repair", "Unit / what's included", "Job or Per unit", "People", "Hours on site", "Materials £", "Access £", "Labour £",
       "Materials charged £", "Access charged £", "Price (ex VAT)", "Show in guide?", "Order (helper)"]
wid = [32, 32, 10, 8, 9, 11, 10, 11, 12, 12, 13, 10, 9]
for j, (h, w) in enumerate(zip(hdr, wid), 1):
    c = R.cell(row=4, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
    c.alignment = Alignment(wrap_text=True, vertical="center"); R.column_dimensions[c.column_letter].width = w
R.row_dimensions[4].height = 32
items = [
    ("Replace slipped or broken tiles", "Up to 5 tiles, ladder access", "Job", 1, 2, 15, 0),
    ("Replace slipped or broken slates", "Up to 5 slates, with tingles", "Job", 1, 2.5, 20, 0),
    ("Re-bed ridge tiles", "Each extra ridge tile, mortar", "Per unit", 1, 0.75, 4, 0),
    ("Dry ridge system", "Per metre, kit supplied", "Per unit", 2, 0.75, 22, 0),
    ("Clear gutters", "Up to 15 m, ladder access", "Job", 1, 1.5, 0, 0),
    ("Unblock downpipe", "One downpipe", "Job", 1, 1, 0, 0),
    ("Repoint chimney stack", "Average stack, tower access", "Job", 2, 6, 25, 180),
    ("Replace lead flashing", "Per metre (code 4)", "Per unit", 1, 1.5, 30, 0),
    ("Flat roof patch repair", "Up to 1 m², felt", "Job", 1, 2, 25, 0),
    ("Fit roof vent tiles", "Per vent tile", "Per unit", 1, 1, 18, 0),
    ("Moss removal & treatment", "Per roof slope, ladder access", "Job", 2, 3, 15, 0),
    ("Emergency tarp (temporary)", "Up to 4 x 6 m, same day", "Job", 2, 1.5, 30, 0),
]
RR1, RR2 = 5, 54
for r in range(RR1, RR2 + 1):
    for col in "ABCDEFGL": inp(R[f"{col}{r}"])
    R[f"D{r}"].number_format = '0'; R[f"E{r}"].number_format = '0.00'; R[f"F{r}"].number_format = GBP; R[f"G{r}"].number_format = GBP
    R[f"H{r}"] = f'=IF(A{r}="","",D{r}*E{r}*Settings!$B$10)'
    R[f"I{r}"] = f'=IF(A{r}="","",F{r}*(1+Settings!$B$5))'
    R[f"J{r}"] = f'=IF(A{r}="","",G{r}*(1+Settings!$B$6))'
    R[f"K{r}"] = (f'=IF(A{r}="","",IF(C{r}="Per unit",CEILING(H{r}+I{r}+J{r},1),'
                  f'MAX(Settings!$B$7,IF(N(Settings!$B$8)>0,CEILING(H{r}+I{r}+J{r},Settings!$B$8),ROUNDUP(H{r}+I{r}+J{r},2)))))')
    for col in "HIJK": R[f"{col}{r}"].number_format = GBP; R[f"{col}{r}"].border = BOX
    R[f"K{r}"].font = BOLD; R[f"K{r}"].fill = OUTFILL
    R[f"M{r}"] = f'=IF(AND(A{r}<>"",L{r}="Yes"),COUNTIFS($A${RR1}:A{r},"<>",$L${RR1}:L{r},"Yes"),"")'
    R[f"M{r}"].font = GREY
for k, it in enumerate(items):
    r = RR1 + k
    for col, v in zip("ABCDEFG", it): R[f"{col}{r}"] = v
    R[f"L{r}"] = "Yes"
dv = DataValidation(type="list", formula1='"Yes,No"', allow_blank=True); R.add_data_validation(dv); dv.add(f"L{RR1}:L{RR2}")
dv = DataValidation(type="list", formula1='"Job,Per unit"', allow_blank=True); R.add_data_validation(dv); dv.add(f"C{RR1}:C{RR2}")
R.freeze_panes = "B5"

# ---------- Price Guide ----------
G = wb.create_sheet("Price Guide")
G.column_dimensions["A"].width = 38; G.column_dimensions["B"].width = 36; G.column_dimensions["C"].width = 18
G["A1"] = "[Your business name] — repair prices"; G["A1"].font = H1
G["A2"] = '=IF(Settings!B9="Yes","Prices from, including VAT. Final price confirmed after inspection.","Prices from. Final price confirmed after inspection.")'
G["A3"] = ('="Minimum charge per visit: "&TEXT(CEILING(Settings!B7*IF(Settings!B9="Yes",1.2,1),1),"£#,##0")'
           '&". Per-unit prices are added to a visit."')
G["A3"].font = BOLD
for j, h in enumerate(["Repair", "What's included", "Price"], 1):
    c = G.cell(row=5, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
GR1 = 6
for k in range(RR2 - RR1 + 1):
    r = GR1 + k; n = k + 1
    m = f"MATCH({n},Repairs!$M${RR1}:$M${RR2},0)"
    G[f"A{r}"] = f'=IFERROR(INDEX(Repairs!$A${RR1}:$A${RR2},{m}),"")'
    G[f"B{r}"] = f'=IFERROR(INDEX(Repairs!$B${RR1}:$B${RR2},{m}),"")'
    G[f"C{r}"] = (f'=IFERROR(IF(INDEX(Repairs!$C${RR1}:$C${RR2},{m})="Per unit","","from ")'
                  f'&TEXT(CEILING(INDEX(Repairs!$K${RR1}:$K${RR2},{m})*IF(Settings!$B$9="Yes",1.2,1),1),"£#,##0")'
                  f',"")')
    G[f"C{r}"].font = BOLD; G[f"C{r}"].alignment = Alignment(horizontal="right")
    G[f"C{r}"].alignment = Alignment(horizontal="right")
from openpyxl.formatting.rule import FormulaRule
G.conditional_formatting.add(f"A{GR1}:C{GR1 + RR2 - RR1}", FormulaRule(formula=[f'$A{GR1}<>""'], border=BOX))
G[f"A{GR1 + RR2 - RR1 + 2}"] = "Every roof is different. We'll always confirm the price before starting any work."
G[f"A{GR1 + RR2 - RR1 + 2}"].font = GREY

for ws in wb.worksheets:
    for row in ws.iter_rows():
        for c in row:
            if c.font is None or c.font.name != F:
                nf = copy(c.font); nf.name = F; c.font = nf
    ws.sheet_view.showGridLines = False
    ws.page_setup.paperSize = ws.PAPERSIZE_A4
    ws.page_setup.orientation = "portrait" if ws.title == "Price Guide" else "landscape"
    ws.sheet_properties.pageSetUpPr.fitToPage = True; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0
wb.save(OUT)
print("saved", OUT)
