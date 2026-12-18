"""Build product 24: Roof Inspection & Storm Damage Report Builder (UK roofers).
Run: python3 build_report.py -> Roof-Inspection-and-Storm-Damage-Report-UK.xlsx, then recalc with the xlsx skill's recalc.py."""
import datetime as dt
import os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Roof-Inspection-and-Storm-Damage-Report-UK.xlsx")
F = "Arial"
BLUE = Font(name=F, color="0000FF"); BOLD = Font(name=F, bold=True); NORM = Font(name=F)
H1 = Font(name=F, bold=True, size=16, color="1F3864"); H2 = Font(name=F, bold=True, color="FFFFFF")
GREY = Font(name=F, italic=True, color="595959", size=9); REDF = Font(name=F, bold=True, color="C00000")
SMALL = Font(name=F, size=9)
HFILL = PatternFill("solid", fgColor="1F3864"); INFILL = PatternFill("solid", fgColor="FFF2CC")
OUTFILL = PatternFill("solid", fgColor="E2EFDA"); HELPFILL = PatternFill("solid", fgColor="EDEDED")
RED = PatternFill("solid", fgColor="F8CBAD"); AMBER = PatternFill("solid", fgColor="FFE699")
PINK = PatternFill("solid", fgColor="FFC7CE"); LIGHT = PatternFill("solid", fgColor="DDEBF7")
thin = Side(style="thin", color="BFBFBF"); BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
GBP = '£#,##0.00;-£#,##0.00;-'; DATE = 'dd/mm/yyyy'
D = dt.date
R1, R2 = 6, 65          # finding rows (60)
NF = R2 - R1 + 1
NREP = NF               # finding lines on the printed report (all rows, so nothing is ever dropped)
CONDS = ["Urgent", "Damaged", "Wear", "OK", "Not inspected"]
AREAS = ["Ridge", "Hips", "Main roof slope (front)", "Main roof slope (rear)", "Side / other slope", "Valleys", "Verges",
         "Eaves / felt at eaves", "Chimney stack", "Chimney flashings / leadwork", "Abutment flashings", "Roof windows",
         "Flat roof", "Fascia / soffit", "Gutters / downpipes", "Loft / underside", "Other"]
CAUSES = ["Wind / weather", "Age / wear", "Earlier poor workmanship", "Blocked / water damage", "Can't tell"]

wb = Workbook()

# ---------- Start Here ----------
s = wb.active; s.title = "Start Here"; s.column_dimensions["A"].width = 118
lines = [
    ("Roof Inspection & Storm Damage Report Builder", H1),
    ("Type what you found on the roof, area by area. The 'Report' tab turns it into a tidy printable report for the customer:", NORM),
    ("urgent items first, photo references, what you recommend, and an estimate.", NORM),
    ("", NORM),
    ("HOW TO USE", BOLD),
    ("1. 'Settings': your business details and VAT (once). Each new job: save a copy of the file first.", NORM),
    ("2. 'Job details': customer, property, date, why you went up (storm, leak, routine, buying a house) and how you looked.", NORM),
    ("3. 'Findings': one row per thing you saw. Pick the area and condition, write what you saw in plain words, the photo numbers,", NORM),
    ("   what you recommend and your price for it (leave the price blank if nothing needs doing).", NORM),
    ("   Use the empty rows below the last one: don't insert rows in the middle (new rows have no formulas and the report flags them).", NORM),
    ("   To remove a row, select its cells A to G and press Delete (clear it) rather than deleting the row.", NORM),
    ("4. 'Report': check it reads right. If long text looks cut off, select the whole sheet and use Home > Format > AutoFit Row Height.", NORM),
    ("   Then File > Print (or Save as PDF) and send it to the customer. The front page has the summary, estimate and notes;", NORM),
    ("   the findings follow underneath, most urgent first. Check File > Print preview first: the printed pages depend on your printer.", NORM),
    ("", NORM),
    ("COLOUR KEY", BOLD),
    ("Blue text on yellow = type here.   Green = worked out.   The 'Check' column says OK or what's wrong with a row; rows that", NORM),
    ("are not OK are left off the report, and the report shows a red line until they're fixed. The example rows are made up.", NORM),
    ("", NORM),
    ("WRITING A REPORT THAT HELPS (and keeps you safe)", BOLD),
    ("• Say what you SAW, not what you guess: 'three tiles slipped on the rear slope, two cracked' beats 'storm damage'.", NORM),
    ("• 'Likely cause' is your opinion. Pick 'Can't tell' when you can't. The report says plainly that the insurer decides what is", NORM),
    ("  covered. Never change what you found to help a claim: an inaccurate report can be insurance fraud.", NORM),
    ("• Say how you looked (from the ground, ladder, drone, scaffold) and mark areas you couldn't see as 'Not inspected'.", NORM),
    ("• Take photos with something for scale, and number them to match the 'Photo refs' column.", NORM),
    ("• Don't go on a roof you can't work on safely. See the HSE's guidance on working at height and on fragile roofs.", NORM),
    ("• The report is a visual inspection, not a structural survey. It says so; leave that line in.", NORM),
    ("• If the customer agrees to the estimate at their home, they usually have cancellation rights (Consumer Contracts", NORM),
    ("  Regulations 2013). Give them the cancellation information before they agree: see the gov.uk / Business Companion guidance.", NORM),
    ("• The file holds the customer's name and address. Keep it secure and only share the report with them (or who they ask).", NORM),
    ("", NORM),
    ("• Made for Microsoft Excel. Uses only long-standing functions and no macros.", NORM),
    ("Made with the help of AI. The formulas were checked against worked examples.", GREY),
]
for i, (t, f) in enumerate(lines, 1):
    s.cell(row=i, column=1, value=t).font = f
s.page_setup.orientation = "landscape"; s.page_setup.fitToWidth = 1; s.page_setup.fitToHeight = 1
s.sheet_properties.pageSetUpPr.fitToPage = True
s.print_area = f"A1:A{len(lines)}"

# ---------- Settings ----------
S = wb.create_sheet("Settings")
S.column_dimensions["A"].width = 40; S.column_dimensions["B"].width = 44; S.column_dimensions["C"].width = 60
S["A1"] = "Settings (your business)"; S["A1"].font = H1
srows = [
    (3, "Business name", "Example Roofing", "Shown at the top of the report."),
    (4, "Phone", "07700 900000", ""),
    (5, "Email", "hello@example.co.uk", ""),
    (6, "Address (one line)", "1 Example Street, Example Town", ""),
    (7, "VAT registered? (Yes / No)", "No", "If Yes, the estimate adds VAT."),
    (8, "VAT rate", 0.2, "Standard rate is 20%. Check the rate that applies to the work."),
    (9, "Days the estimate is valid", 30, ""),
]
for r, lab, val, note in srows:
    S[f"A{r}"] = lab; S[f"A{r}"].font = BOLD
    c = S[f"B{r}"]; c.value = val; c.font = BLUE; c.fill = INFILL; c.border = BOX
    S[f"C{r}"] = note; S[f"C{r}"].font = GREY
for r in (3, 4, 5, 6):
    S[f"B{r}"].number_format = "@"
S["B8"].number_format = "0%"; S["B9"].number_format = "0"
S["D7"] = '=IF(UPPER(LEFT(TRIM(B7),1))="Y",1,0)'; S["D7"].font = GREY; S["D7"].fill = HELPFILL
S["A11"] = "CHECKS"; S["A11"].font = BOLD
S["D11"] = ('=IF(TRIM(B3)="","Type your business name. ","")&IF(AND(UPPER(LEFT(TRIM(B7),1))<>"Y",UPPER(LEFT(TRIM(B7),1))<>"N"),'
            '"VAT registered: pick Yes or No. ","")&IF(AND(D7=1,OR(NOT(ISNUMBER(B8)),B8<=0,B8>0.5)),"VAT rate: type e.g. 20%. ","")'
            '&IF(OR(NOT(ISNUMBER(B9)),B9<1),"Days valid: type a number. ","")')
S["D11"].font = GREY; S["D11"].fill = HELPFILL
S["B11"] = '=IF(D11="","All OK",TRIM(D11))'
S["B11"].alignment = Alignment(wrap_text=True, vertical="top")
S["B11"].font = BOLD; S["B11"].border = BOX
S.conditional_formatting.add("B11", FormulaRule(formula=['$B$11<>"All OK"'], fill=PINK))
dv = DataValidation(type="list", formula1='"Yes,No"', showErrorMessage=True, errorTitle="Yes or No", error="Pick Yes or No.")
S.add_data_validation(dv); dv.add("B7")
dv = DataValidation(type="decimal", operator="between", formula1="0", formula2="0.5", showErrorMessage=True,
                    errorTitle="VAT rate", error="Type the rate as a percentage, e.g. 20%.")
S.add_data_validation(dv); dv.add("B8")
dv = DataValidation(type="whole", operator="between", formula1="1", formula2="365", showErrorMessage=True,
                    errorTitle="Days", error="Type a whole number of days, 1 to 365.")
S.add_data_validation(dv); dv.add("B9")
S.print_area = "A1:C11"

# ---------- Lists ----------
Ls = wb.create_sheet("Lists")
for j, (h, vals) in enumerate([("Area", AREAS), ("Condition", CONDS), ("Likely cause (your opinion)", CAUSES),
                               ("Reason for inspection", ["After a storm (customer reported)", "Leak", "Routine check", "House purchase / sale", "Other"]),
                               ("How inspected", ["From the ground", "Ladder at eaves", "On the roof", "Drone", "Scaffold / tower", "From the loft", "Mixed (see notes)"])], 1):
    Ls.cell(row=1, column=j, value=h).font = BOLD
    Ls.column_dimensions[Ls.cell(row=1, column=j).column_letter].width = 30
    for i, v in enumerate(vals, 2):
        Ls.cell(row=i, column=j, value=v)
NA = len(AREAS) + 1

# ---------- Job details ----------
J = wb.create_sheet("Job details")
J.column_dimensions["A"].width = 36; J.column_dimensions["B"].width = 50; J.column_dimensions["C"].width = 50
J["A1"] = "Job details"; J["A1"].font = H1
jrows = [
    (3, "Customer name", "Mrs A. Example", "@"),
    (4, "Property address", "12 Sample Road, Example Town, EX1 2AB", "@"),
    (5, "Date of inspection", D(2026, 12, 16), DATE),
    (6, "Report reference", "RI-2026-031", "@"),
    (7, "Reason for inspection (pick)", "After a storm (customer reported)", "@"),
    (8, "Weather on the day", "Dry, light wind", "@"),
    (9, "How inspected (pick)", "Ladder at eaves", "@"),
    (10, "Inspected by", "A. Roofer", "@"),
    (11, "Customer's description of the problem", "Tiles in the garden after the storm on 12 Dec; damp patch on bedroom ceiling.", "@"),
    (12, "Areas you could NOT see (and why)", "Rear valley: no safe access without scaffold.", "@"),
]
for r, lab, val, fmt in jrows:
    J[f"A{r}"] = lab; J[f"A{r}"].font = BOLD
    c = J[f"B{r}"]; c.value = val; c.font = BLUE; c.fill = INFILL; c.border = BOX; c.number_format = fmt
    c.alignment = Alignment(wrap_text=True, vertical="top")
J.merge_cells("B11:C11"); J.merge_cells("B12:C12"); J.row_dimensions[11].height = 30; J.row_dimensions[12].height = 30
dv = DataValidation(type="list", formula1="Lists!$D$2:$D$6", showErrorMessage=True, errorTitle="Pick", error="Pick from the list.")
J.add_data_validation(dv); dv.add("B7")
dv = DataValidation(type="list", formula1="Lists!$E$2:$E$8", showErrorMessage=True, errorTitle="Pick", error="Pick from the list.")
J.add_data_validation(dv); dv.add("B9")
dv = DataValidation(type="date", operator="between", formula1="36526", formula2="73051", showErrorMessage=True,
                    errorTitle="Date", error="Type a date, e.g. 16/12/2026.")
J.add_data_validation(dv); dv.add("B5")
J["A14"] = "CHECKS"; J["A14"].font = BOLD
J["D14"] = ('=IF(TRIM(B3)="","Type the customer name. ","")&IF(TRIM(B4)="","Type the property address. ","")'
            '&IF(NOT(ISNUMBER(B5)),"Type the inspection date (as a date). ",IF(B5>TODAY(),"Inspection date is in the future. ",'
            'IF(B5<DATE(2000,1,1),"Inspection date looks wrong. ","")))&IF(TRIM(B7)="","Pick the reason for the inspection. ","")'
            '&IF(TRIM(B9)="","Say how you inspected. ","")&IF(TRIM(B10)="","Type who inspected (it goes on the signature line). ","")')
J["D14"].font = GREY; J["D14"].fill = HELPFILL; J.column_dimensions["D"].hidden = True
J["B14"] = '=IF(D14="","All OK",TRIM(D14))'
J["B14"].alignment = Alignment(wrap_text=True, vertical="top"); J.row_dimensions[14].height = 30
J["B14"].font = BOLD; J["B14"].border = BOX
J.conditional_formatting.add("B14", FormulaRule(formula=['$B$14<>"All OK"'], fill=PINK))
J.print_area = "A1:C14"

# ---------- Findings ----------
Fd = wb.create_sheet("Findings")
Fd["A1"] = "Findings"; Fd["A1"].font = H1
Fd["A2"] = (f"One row per thing you saw (up to {NF}). Say what you saw in plain words. Leave the price blank if nothing needs doing. "
            "'Likely cause' is your opinion: pick 'Can't tell' if you can't. Use the empty rows: don't insert rows in the middle.")
Fd["A2"].font = GREY
cols = ["Area (pick)", "What you saw", "Condition\n(pick)", "Likely cause\n(your opinion)", "Photo refs",
        "What you recommend", "Estimate £\n(ex VAT)", "Check"]
widths = [24, 46, 13, 18, 12, 40, 13, 26]
for j, (h, w) in enumerate(zip(cols, widths), 1):
    c = Fd.cell(row=5, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
    c.alignment = Alignment(wrap_text=True, vertical="center")
    Fd.column_dimensions[c.column_letter].width = w
Fd.row_dimensions[5].height = 32
for j, h in enumerate(["h: any", "h: area ok", "h: cond#", "h: key", "h: £ used", "h: area name"], 9):
    c = Fd.cell(row=5, column=j, value=h); c.font = GREY; c.fill = HELPFILL
# I any, J area ok, K condition rank (1..5, 0 = bad), L sort key
for r in range(R1, R2 + 1):
    Fd[f"I{r}"] = f'=IFERROR(IF(SUMPRODUCT(LEN(TRIM(A{r}:G{r})))>0,1,0),1)'
    Fd[f"J{r}"] = f'=IFERROR(IF(SUMPRODUCT(--(UPPER(TRIM(Lists!$A$2:$A${NA}))=UPPER(TRIM(A{r}))))>0,1,0),0)'
    Fd[f"K{r}"] = (f'=IFERROR(IF(UPPER(TRIM(C{r}))="URGENT",1,IF(UPPER(TRIM(C{r}))="DAMAGED",2,IF(UPPER(TRIM(C{r}))="WEAR",3,'
                   f'IF(UPPER(TRIM(C{r}))="OK",4,IF(UPPER(TRIM(C{r}))="NOT INSPECTED",5,0))))),0)')
    Fd[f"L{r}"] = f'=IF(H{r}="OK",K{r}*1000+ROW(),"")'
    Fd[f"M{r}"] = f'=IF(H{r}="OK",IF(ISNUMBER(G{r}),ROUND(G{r},2),0),0)'
    Fd[f"N{r}"] = f'=IF(H{r}="OK",INDEX(Lists!$A$2:$A${NA},MATCH(TRIM(A{r}),Lists!$A$2:$A${NA},0)),"")'
    Fd[f"H{r}"] = (
        f'=IF(SUMPRODUCT(--ISERROR(A{r}:G{r}))>0,"ERROR VALUE IN ROW: RETYPE IT",IF(I{r}=0,"",IF(TRIM(A{r})="","PICK AN AREA",IF(J{r}=0,"AREA NOT IN LIST",IF(TRIM(C{r})="","PICK A CONDITION",'
        f'IF(K{r}=0,"CONDITION NOT IN LIST",IF(AND(TRIM(B{r})="",K{r}=5),"SAY WHAT YOU COULDN\'T SEE AND WHY",IF(AND(TRIM(B{r})="",K{r}<>4),"SAY WHAT YOU SAW",'
        f'IF(AND(G{r}<>"",NOT(ISNUMBER(G{r}))),"PRICE IS TEXT",IF(N(G{r})<0,"NEGATIVE PRICE",'
        f'IF(AND(N(G{r})>0,TRIM(F{r})=""),"PRICE BUT NO RECOMMENDATION",'
        f'IF(AND(K{r}=4,N(G{r})>0),"PRICE ON AN OK ROW?",'
        f'IF(AND(K{r}=1,TRIM(F{r})=""),"URGENT: SAY WHAT YOU RECOMMEND",'
        f'"OK")))))))))))))')
    for col in "ABCDEFG":
        c = Fd[f"{col}{r}"]; c.font = BLUE; c.fill = INFILL; c.border = BOX
        c.alignment = Alignment(wrap_text=True, vertical="top")
    Fd[f"H{r}"].font = NORM; Fd[f"H{r}"].fill = OUTFILL; Fd[f"H{r}"].border = BOX
    Fd[f"G{r}"].number_format = GBP
    for col in "IJKLMN":
        Fd[f"{col}{r}"].font = GREY
Fd.column_dimensions.group("I", "N", hidden=True)
Fd.freeze_panes = "A6"
Fd.conditional_formatting.add(f"H{R1}:H{R2}", FormulaRule(formula=[f'AND($H{R1}<>"",$H{R1}<>"OK")'], fill=PINK))
Fd.conditional_formatting.add(f"C{R1}:C{R2}", FormulaRule(formula=[f'UPPER(TRIM($C{R1}))="URGENT"'], fill=RED))
Fd.conditional_formatting.add(f"C{R1}:C{R2}", FormulaRule(formula=[f'UPPER(TRIM($C{R1}))="DAMAGED"'], fill=AMBER))
for rng_, src, msg in ((f"A{R1}:A{R2}", f"Lists!$A$2:$A${NA}", "Pick an area from the list."),
                       (f"C{R1}:C{R2}", "Lists!$B$2:$B$6", "Pick a condition from the list."),
                       (f"D{R1}:D{R2}", "Lists!$C$2:$C$6", "Pick from the list (or 'Can't tell').")):
    dv = DataValidation(type="list", formula1=src, allow_blank=True, showErrorMessage=True, errorTitle="Pick", error=msg)
    Fd.add_data_validation(dv); dv.add(rng_)
dv = DataValidation(type="decimal", operator="between", formula1="0", formula2="1000000", allow_blank=True,
                    showErrorMessage=True, errorTitle="Price", error="Type a price in £ (ex VAT), or leave blank.")
Fd.add_data_validation(dv); dv.add(f"G{R1}:G{R2}")
ex = [
    ("Main roof slope (rear)", "Five concrete interlocking tiles missing near the ridge; two more cracked. Tiles found in the garden.",
     "Urgent", "Wind / weather", "P3-P6", "Replace 7 tiles, check battens and membrane under them, refix nails/clips.", 320),
    ("Ridge", "Two ridge tiles loose, mortar bedding cracked along about 3 m.", "Damaged", "Age / wear", "P1-P2",
     "Re-bed 3 m of ridge (or fit a dry ridge system).", 450),
    ("Chimney flashings / leadwork", "Lead step flashing lifted on the left side of the stack by about 20 mm.", "Damaged",
     "Wind / weather", "P7", "Dress back and refix the flashing, re-point the joints.", 180),
    ("Gutters / downpipes", "Rear gutter partly blocked with moss and tile debris.", "Wear", "Blocked / water damage", "P8",
     "Clear the rear gutter and downpipe.", 75),
    ("Main roof slope (front)", "No slipped or broken tiles seen from the ladder.", "OK", "", "P9", "", None),
    ("Valleys", "Rear valley: not seen (no safe access without scaffold).", "Not inspected", "", "", "Inspect from a tower if the leak continues.", None),
    ("Loft / underside", "Damp staining on the rafters and membrane under the missing tiles; insulation damp in one area.",
     "Damaged", "Wind / weather", "P10", "Dry out and replace the wet insulation after the roof repair.", 90),
]
for i, row in enumerate(ex):
    for j, v in enumerate(row):
        if v not in (None, ""):
            Fd.cell(row=R1 + i, column=j + 1, value=v)
Fd.print_area = f"A1:H{R2}"; Fd.print_title_rows = "5:5"
Fd.page_setup.orientation = "landscape"; Fd.page_setup.fitToWidth = 1; Fd.page_setup.fitToHeight = 0
Fd.sheet_properties.pageSetUpPr.fitToPage = True

# ---------- Report ----------
Rp = wb.create_sheet("Report", 1)
for col, w in zip("ABCDEFG", [5, 22, 40, 12, 15, 13, 13]):
    Rp.column_dimensions[col].width = w
FR = f"Findings!$H${R1}:$H${R2}"
Rp.merge_cells("A1:G1"); Rp["A1"] = '=Settings!B3&""'; Rp["A1"].font = Font(name=F, bold=True, size=16, color="1F3864")
Rp["A1"].alignment = Alignment(horizontal="left")
Rp.merge_cells("A2:G2")
Rp["A2"] = ('=MID(IF(TRIM(Settings!B6)="","","  |  "&TRIM(Settings!B6))&IF(TRIM(Settings!B4)="","","  |  "&TRIM(Settings!B4))'
            '&IF(TRIM(Settings!B5)="","","  |  "&TRIM(Settings!B5)),6,500)')
Rp["A2"].font = SMALL
Rp.merge_cells("A4:G4"); Rp["A4"] = "ROOF INSPECTION REPORT"; Rp["A4"].font = Font(name=F, bold=True, size=14)
Rp.merge_cells("A5:G5")
badrows = f'(COUNTIF({FR},"?*")-COUNTIF({FR},"OK"))'
norows = (f'IFERROR(SUMPRODUCT((LEN(TRIM(Findings!$A${R1}:$A${R2}&Findings!$B${R1}:$B${R2}&Findings!$C${R1}:$C${R2}'
          f'&Findings!$D${R1}:$D${R2}&Findings!$E${R1}:$E${R2}&Findings!$F${R1}:$F${R2}&Findings!$G${R1}:$G${R2}))>0)'
          f'*({FR}="")),0)')
below = f'COUNTA(Findings!$A${R2 + 1}:$G$1000)'
Rp["A5"] = (f'=IF(OR(Settings!B11<>"All OK",\'Job details\'!B14<>"All OK",{badrows}>0,{norows}>0,{below}>0),'
            f'"CHECK BEFORE SENDING: "&IF(Settings!B11<>"All OK","Settings: "&Settings!B11&" ","")'
            f'&IF(\'Job details\'!B14<>"All OK","Job details: "&\'Job details\'!B14&" ","")'
            f'&IF({badrows}>0,{badrows}&" finding row(s) not OK (left off this report). ","")'
            f'&IF({norows}>0,"A Findings row has no formulas (inserted row?): it is NOT on this report. Type in the empty rows instead. ","")'
            f'&IF({below}>0,"Something is typed below Findings row {R2}: it is NOT on this report. ",""),"")')
Rp["A5"].font = REDF; Rp["A5"].alignment = Alignment(wrap_text=True, vertical="top"); Rp.row_dimensions[5].height = 30
det = [(7, "Customer", "='Job details'!B3&\"\""), (8, "Property", "='Job details'!B4&\"\""),
       (9, "Date inspected", "=IF(ISNUMBER('Job details'!B5),TEXT('Job details'!B5,\"dd/mm/yyyy\"),'Job details'!B5&\"\")"),
       (10, "Reference", "='Job details'!B6&\"\""), (11, "Reason", "='Job details'!B7&\"\""),
       (12, "How inspected", "='Job details'!B9&\"\""), (13, "Weather", "='Job details'!B8&\"\""),
       (14, "Inspected by", "='Job details'!B10&\"\""), (15, "Customer reported", "='Job details'!B11&\"\""),
       (16, "Not seen", "=IF(TRIM('Job details'!B12)=\"\",\"(none recorded)\",'Job details'!B12)")]
for r, lab, fml in det:
    Rp[f"A{r}"] = lab; Rp[f"A{r}"].font = BOLD; Rp[f"A{r}"].alignment = Alignment(vertical="top")
    Rp.merge_cells(f"A{r}:B{r}"); Rp.merge_cells(f"C{r}:G{r}")
    Rp[f"C{r}"] = fml; Rp[f"C{r}"].alignment = Alignment(wrap_text=True, vertical="top")
Rp.row_dimensions[15].height = 45; Rp.row_dimensions[16].height = 30
Rp["A18"] = "SUMMARY"; Rp["A18"].font = BOLD
sum_cells = [("B", "Urgent", 1, RED), ("C", "Damaged", 2, AMBER), ("D", "Wear", 3, None), ("E", "OK", 4, None),
             ("F", "Not inspected", 5, None)]
for col, lab, k, fill in sum_cells:
    Rp[f"{col}19"] = lab; Rp[f"{col}19"].font = H2; Rp[f"{col}19"].fill = HFILL; Rp[f"{col}19"].border = BOX
    Rp[f"{col}19"].alignment = Alignment(horizontal="center", wrap_text=True)
    Rp[f"{col}20"] = f'=SUMPRODUCT(({FR}="OK")*(Findings!$K${R1}:$K${R2}={k}))'
    Rp[f"{col}20"].border = BOX; Rp[f"{col}20"].alignment = Alignment(horizontal="center"); Rp[f"{col}20"].font = BOLD
    if fill:
        Rp.conditional_formatting.add(f"{col}20", FormulaRule(formula=[f"${col}$20>0"], fill=fill))
Rp["A22"] = "ESTIMATE (for the work recommended in the findings below)"; Rp["A22"].font = BOLD
t = 23
okrate = 'AND(Settings!$D$7=1,ISNUMBER(Settings!$B$8),Settings!$B$8>0,Settings!$B$8<=0.5)'
Rp[f"E{t}"] = '=IF(Settings!$D$7=1,"Estimate ex VAT","Estimate")'
Rp[f"G{t}"] = f"=SUM(Findings!$M${R1}:$M${R2})"
Rp[f"E{t + 1}"] = (f'=IF(Settings!$D$7=1,IF({okrate},"VAT at "&IF(ROUND(Settings!$B$8*100,0)=ROUND(Settings!$B$8*100,6),'
                   f'TEXT(Settings!$B$8,"0%"),TEXT(Settings!$B$8,"0.0%")),"VAT RATE NOT VALID (see Settings)"),"No VAT (not VAT registered)")')
Rp[f"G{t + 1}"] = f'=IF({okrate},ROUND(G{t}*Settings!$B$8,2),0)'
Rp[f"E{t + 2}"] = "Estimate total"; Rp[f"G{t + 2}"] = f"=G{t}+G{t + 1}"
for rr in (t, t + 1, t + 2):
    Rp.merge_cells(f"E{rr}:F{rr}"); Rp[f"E{rr}"].font = BOLD; Rp[f"G{rr}"].number_format = GBP
    Rp[f"G{rr}"].border = BOX; Rp[f"G{rr}"].font = BOLD
n = t + 4
notes = [
    '="Estimate valid for "&Settings!B9&" days from the inspection date. Prices are for the work listed only; hidden problems found once work starts will be discussed before any extra work."',
    "This is a visual inspection of the parts of the roof that could be seen safely on the day, by the method stated above. It is not a structural survey.",
    "'Likely cause' is the inspector's opinion from what could be seen. Your insurer decides whether a claim is covered.",
    "Photos referred to below are available on request.",
]
for i, txt in enumerate(notes):
    Rp.merge_cells(f"A{n + i}:G{n + i}"); Rp[f"A{n + i}"] = txt; Rp[f"A{n + i}"].font = SMALL
    Rp[f"A{n + i}"].alignment = Alignment(wrap_text=True, vertical="top"); Rp.row_dimensions[n + i].height = 24
sg = n + len(notes) + 1
Rp[f"A{sg}"] = "Signed:"; Rp[f"A{sg}"].font = BOLD; Rp[f"E{sg}"] = "Date:"; Rp[f"E{sg}"].font = BOLD
Rp.row_dimensions[sg].height = 30; Rp[f"A{sg}"].alignment = Alignment(vertical="top"); Rp[f"E{sg}"].alignment = Alignment(vertical="top")
Rp[f"A{sg + 1}"] = "='Job details'!B10&\"\""; Rp[f"A{sg + 1}"].font = SMALL
fh = sg + 3                      # findings title row
Rp[f"A{fh}"] = "FINDINGS (most urgent first)"; Rp[f"A{fh}"].font = BOLD
hd = fh + 1                      # header row
heads = ["#", "Area", "What was seen  /  Recommended", "Condition", "Likely cause\n(opinion)", "Photos",
         '=IF(Settings!$D$7=1,"Estimate £"&CHAR(10)&"(ex VAT)","Estimate £")']
for j, h in enumerate(heads, 1):
    c = Rp.cell(row=hd, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
    c.alignment = Alignment(wrap_text=True, vertical="center")
Rp.row_dimensions[hd].height = 28
L0 = hd + 1
for k in range(1, NREP + 1):
    r = hd + k
    rowref = f"MOD(SMALL(Findings!$L${R1}:$L${R2},{k}),1000)"
    g = f'IF(COUNT(Findings!$L${R1}:$L${R2})<{k},"",'
    Rp[f"A{r}"] = f'={g}{k})'
    Rp[f"B{r}"] = f'={g}INDEX(Findings!$N:$N,{rowref})&"")'
    Rp[f"C{r}"] = (f'={g}TRIM(INDEX(Findings!$B:$B,{rowref}))&IF(TRIM(INDEX(Findings!$F:$F,{rowref}))="","",'
                   f'"  >  Recommended: "&TRIM(INDEX(Findings!$F:$F,{rowref}))))')
    Rp[f"D{r}"] = f'={g}INDEX(Lists!$B$2:$B$6,INDEX(Findings!$K:$K,{rowref})))'
    Rp[f"E{r}"] = f'={g}TRIM(INDEX(Findings!$D:$D,{rowref})&""))'
    Rp[f"F{r}"] = f'={g}TRIM(INDEX(Findings!$E:$E,{rowref})&""))'
    Rp[f"G{r}"] = f'={g}IF(INDEX(Findings!$M:$M,{rowref})>0,INDEX(Findings!$M:$M,{rowref}),""))'
    for col in "ABCDEFG":
        c = Rp[f"{col}{r}"]; c.font = SMALL; c.alignment = Alignment(wrap_text=True, vertical="top")
    Rp[f"G{r}"].number_format = GBP
LN = hd + NREP
Rp.conditional_formatting.add(f"A{L0}:G{LN}", FormulaRule(formula=[f'$A{L0}<>""'], border=BOX))
Rp.conditional_formatting.add(f"D{L0}:D{LN}", FormulaRule(formula=[f'$D{L0}="Urgent"'], fill=RED))
Rp.conditional_formatting.add(f"D{L0}:D{LN}", FormulaRule(formula=[f'$D{L0}="Damaged"'], fill=AMBER))
Rp.page_setup.orientation = "portrait"; Rp.page_setup.paperSize = Rp.PAPERSIZE_A4
Rp.page_setup.fitToWidth = 1; Rp.page_setup.fitToHeight = 0; Rp.sheet_properties.pageSetUpPr.fitToPage = True
Rp.print_options.horizontalCentered = True
REPORT_PRINT = f"Report!$A$1:$G${LN}"
REPORT_DYNAMIC = f"OFFSET(Report!$A$1,0,0,{hd}+MAX(1,COUNT(Findings!$L${R1}:$L${R2})),7)"

wb.move_sheet("Lists", offset=10)
wb.active = 0
wb.save(OUT)

# Make the Report's print area grow with the number of findings (no pages of empty rows).
import zipfile, shutil, re
tmp = OUT + ".tmp"
with zipfile.ZipFile(OUT) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
    for item in zin.infolist():
        data = zin.read(item.filename)
        if item.filename == "xl/workbook.xml":
            x = data.decode("utf-8")
            idx = wb.sheetnames.index("Report")
            dn = f'<definedName name="_xlnm.Print_Area" localSheetId="{idx}">{REPORT_DYNAMIC}</definedName>'
            if "<definedNames>" in x:
                x = x.replace("<definedNames>", "<definedNames>" + dn, 1)
            else:
                x = x.replace("</sheets>", "</sheets><definedNames>" + dn + "</definedNames>", 1)
            data = x.encode("utf-8")
        zout.writestr(item, data)
shutil.move(tmp, OUT)
print("saved", OUT)
