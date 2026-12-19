"""Build product 25: Waste & Tip Log (UK roofers / trades).
Run: python3 build_waste.py -> Waste-and-Tip-Log-UK.xlsx, then recalc with the xlsx skill's recalc.py."""
import datetime as dt
import os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Waste-and-Tip-Log-UK.xlsx")
F = "Arial"
BLUE = Font(name=F, color="0000FF"); BOLD = Font(name=F, bold=True); NORM = Font(name=F)
H1 = Font(name=F, bold=True, size=16, color="1F3864"); H2 = Font(name=F, bold=True, color="FFFFFF")
GREY = Font(name=F, italic=True, color="595959", size=9); REDF = Font(name=F, bold=True, color="C00000")
HFILL = PatternFill("solid", fgColor="1F3864"); INFILL = PatternFill("solid", fgColor="FFF2CC")
OUTFILL = PatternFill("solid", fgColor="E2EFDA"); HELPFILL = PatternFill("solid", fgColor="EDEDED")
PINK = PatternFill("solid", fgColor="FFC7CE"); AMBER = PatternFill("solid", fgColor="FFE699")
thin = Side(style="thin", color="BFBFBF"); BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
GBP = '£#,##0.00;-£#,##0.00;-'; DATE = 'dd/mm/yyyy'
D = dt.date
W1, W2 = 6, 505     # waste log rows (500)
C1, C2 = 6, 35      # carrier rows (30)
NLIST = 40          # log rows shown in the "to look at" list
NCLIST = 10         # carriers shown in the "to sort out" list
TODAY = "Settings!$B$6"

TYPES = [("Mixed construction waste", "No"), ("Roof tiles / slates / ridge", "No"), ("Bricks, rubble, soil", "No"),
         ("Timber / battens", "No"), ("Felt / membrane (non-hazardous)", "No"), ("Plasterboard", "No"),
         ("Metal (lead, copper, steel)", "No"), ("Packaging / general", "No"), ("Green waste", "No"),
         ("Asbestos (e.g. cement sheets)", "Yes"), ("Other hazardous", "Yes"), ("Other", "No")]
NT = len(TYPES)
UNITS = ["Skip", "Bag", "Load", "Tonne", "kg", "m³", "Item"]
CTYPES = ["Skip / grab hire", "Licensed waste carrier", "Tip / transfer station", "Own van (you carry it)",
          "Scrap metal dealer", "Other"]


def chain(tests, final):
    """IF(t1,m1,IF(t2,m2,...,final)) built without counting brackets by hand."""
    out = final
    for t, m in reversed(tests):
        out = f"IF({t},{m},{out})"
    return out


wb = Workbook()
# ---------- Start Here ----------
s = wb.active; s.title = "Start Here"; s.column_dimensions["A"].width = 120
lines = [
    ("Waste & Tip Log (UK roofers and trades)", H1),
    ("One row for every skip, tip run or collection: what went, who took it, the ticket or waste transfer note number, what it cost,", NORM),
    ("what you charged the customer and any scrap money. The Dashboard adds it up by job, by waste type and by carrier,", NORM),
    ("and lists anything to sort out (a carrier you haven't checked on the register, a registration about to run out, a missing ticket number).", NORM),
    ("", NORM),
    ("HOW TO USE", BOLD),
    ("1. 'Settings': check the keep-for years and reminder days (once).", NORM),
    ("2. 'Carriers': everyone who takes your waste: skip firm, tip, licensed carrier, scrap dealer, and your own van if you carry waste.", NORM),
    ("   Type their registration / permit / licence number and the date you last looked them up on the public register.", NORM),
    ("3. 'Waste log': one row per load. 'Taken by' must match a name on the Carriers tab exactly (use the same spelling).", NORM),
    ("   Use the empty rows: don't insert rows in the middle (new rows have no formulas and the Dashboard flags them).", NORM),
    ("4. 'Dashboard': pick dates to see totals for a month or a year, type a job name to see that job's waste costs, and work", NORM),
    ("   through the 'to sort out' lists. To print the Waste log, File > Print prints only the rows you've used.", NORM),
    ("", NORM),
    ("COLOUR KEY", BOLD),
    ("Blue text on yellow = type here.   Green = worked out.   'Check' says OK or what's wrong with a row; rows that are not OK are left", NORM),
    ("out of the totals until they're fixed. The example rows and names are made up: replace them with your own.", NORM),
    ("", NORM),
    ("POINTERS (not legal advice: check the official guidance for your situation)", BOLD),
    ("• Your waste is your responsibility until it's dealt with properly (the 'duty of care'). Check that whoever takes it is registered:", NORM),
    ("  gov.uk has the public register of waste carriers for England; Wales (NRW), Scotland (SEPA) and Northern Ireland (DAERA) have their own.", NORM),
    ("• Get a waste transfer note or ticket for each load and keep it. In England the usual periods are 2 years for waste transfer notes", NORM),
    ("  and 3 years for hazardous waste consignment notes. Check the current rules for your nation and change the years in Settings if needed.", NORM),
    ("• If you carry your own building waste (roofing waste counts), in England you usually need an upper-tier carrier registration,", NORM),
    ("  not the free lower tier. Check 'register as a waste carrier' on gov.uk (Wales, Scotland and NI have their own rules).", NORM),
    ("• If waste you handed over is fly-tipped and you didn't take reasonable steps to check the carrier, you can be held responsible.", NORM),
    ("• Asbestos (for example old cement roof sheets) is hazardous waste. Don't break it up or remove it unless you're trained for that work;", NORM),
    ("  see the HSE's asbestos guidance, and use a carrier and site that are allowed to take it.", NORM),
    ("• Old roofing felt can contain coal tar or asbestos, which are hazardous. If you're not sure, ask the site before you take it.", NORM),
    ("• In England, Wales and Scotland scrap metal dealers need a licence from the council. You can ask to see it; the number goes on the Carriers tab.", NORM),
    ("• The file holds customer names and addresses. Keep it secure.", NORM),
    ("", NORM),
    ("• Made for Microsoft Excel. Uses only long-standing functions and no macros.", NORM),
    ("Made with the help of AI. The formulas were checked against worked examples.", GREY),
]
for i, (t, f) in enumerate(lines, 1):
    s.cell(row=i, column=1, value=t).font = f
s.page_setup.orientation = "landscape"; s.page_setup.fitToWidth = 1; s.page_setup.fitToHeight = 1
s.sheet_properties.pageSetUpPr.fitToPage = True
s.print_area = f"A1:A{len(lines)}"

# ---------- Lists ----------
Ls = wb.create_sheet("Lists")
for col, h, vals in (("A", "Waste type", [t for t, _ in TYPES]), ("B", "Hazardous?", [h for _, h in TYPES]),
                     ("C", "Unit", UNITS), ("D", "Carrier type", CTYPES)):
    Ls[f"{col}1"] = h; Ls[f"{col}1"].font = BOLD; Ls.column_dimensions[col].width = 32
    for i, v in enumerate(vals, 2):
        Ls[f"{col}{i}"] = v
NTL = 20                      # waste-type rows incl. spare rows the buyer can fill
NCT = 10                      # carrier-type rows incl. spares
TL = f"Lists!$A$2:$A${NTL + 1}"; HL = f"Lists!$B$2:$B${NTL + 1}"; CTL = f"Lists!$D$2:$D${NCT + 1}"
Ls["F1"] = "To add your own waste type, type it in an empty row under the list (up to 20); put Yes in column B if it's hazardous."
Ls["F2"] = "Carrier types work the same way (up to 10). Don't add rows below those limits, and don't insert rows."
Ls["F1"].font = GREY; Ls["F2"].font = GREY
for i in range(NT + 2, NTL + 2):
    Ls[f"A{i}"].fill = INFILL; Ls[f"B{i}"].fill = INFILL
for i in range(len(CTYPES) + 2, NCT + 2):
    Ls[f"D{i}"].fill = INFILL

# ---------- Settings ----------
S = wb.create_sheet("Settings")
S.column_dimensions["A"].width = 44; S.column_dimensions["B"].width = 22; S.column_dimensions["C"].width = 80
S["A1"] = "Settings"; S["A1"].font = H1
srows = [(4, "Business name (optional)", "Example Roofing", "@", ""),
         (5, "Test date (normally leave blank)", None, DATE, "Only for trying the file: a date here freezes 'today', so reminders stop moving. Clear it for real use."),
         (7, "Keep waste transfer notes for (years)", 2, "0", "Usual period in England. Check the rules for your nation."),
         (8, "Keep hazardous consignment notes for (years)", 3, "0", "Usual period in England. Check the rules for your nation."),
         (9, "Re-check each carrier on the register every (months)", 12, "0", "Your choice: how often you look them up again."),
         (10, "Warn this many days before a registration runs out", 30, "0", "")]
for r, lab, val, fmt, note in srows:
    S[f"A{r}"] = lab; S[f"A{r}"].font = BOLD
    c = S[f"B{r}"]; c.value = val; c.font = BLUE; c.fill = INFILL; c.border = BOX; c.number_format = fmt
    S[f"C{r}"] = note; S[f"C{r}"].font = GREY
S["A6"] = "Today used"; S["A6"].font = BOLD
S["B6"] = '=IF(ISNUMBER(B5),INT(B5),TODAY())'; S["B6"].number_format = DATE; S["B6"].fill = OUTFILL; S["B6"].border = BOX
S["D12"] = ('=IF(ISERROR(B5),"Test date: error value, clear it. ",IF(AND(B5<>"",OR(NOT(ISNUMBER(B5)),N(B5)<36526)),"Test date: type a date or leave blank. ",""))'
            '&IF(OR(NOT(ISNUMBER(B7)),N(B7)<1,N(B7)>20),"Keep years: type 1 to 20. ","")'
            '&IF(OR(NOT(ISNUMBER(B8)),N(B8)<1,N(B8)>20),"Keep years (hazardous): type 1 to 20. ","")'
            '&IF(OR(NOT(ISNUMBER(B9)),N(B9)<1,N(B9)>60),"Re-check months: type 1 to 60. ","")'
            '&IF(OR(NOT(ISNUMBER(B10)),N(B10)<0,N(B10)>365),"Warning days: type 0 to 365. ","")')
S["D12"].font = GREY; S["D12"].fill = HELPFILL; S.column_dimensions["D"].hidden = True
S["A12"] = "CHECKS"; S["A12"].font = BOLD
S["B12"] = '=IF(D12="","All OK",TRIM(D12))'; S["B12"].font = BOLD; S["B12"].border = BOX
S["B12"].alignment = Alignment(wrap_text=True, vertical="top"); S.merge_cells("B12:C12"); S.row_dimensions[12].height = 30
S.conditional_formatting.add("B12", FormulaRule(formula=['$B$12<>"All OK"'], fill=PINK))
for addr, lo, hi in (("B7", 1, 20), ("B8", 1, 20), ("B9", 1, 60), ("B10", 0, 365)):
    dv = DataValidation(type="whole", operator="between", formula1=str(lo), formula2=str(hi), showErrorMessage=True,
                        errorTitle="Number", error=f"Type a whole number from {lo} to {hi}.")
    S.add_data_validation(dv); dv.add(addr)
dv = DataValidation(type="date", operator="between", formula1="36526", formula2="73051", allow_blank=True,
                    showErrorMessage=True, errorTitle="Date", error="Type a date, or leave blank.")
S.add_data_validation(dv); dv.add("B5")
S.print_area = "A1:C12"

# ---------- Carriers ----------
C = wb.create_sheet("Carriers")
C["A1"] = "Carriers and sites (who takes your waste)"; C["A1"].font = H1
C["A2"] = ("Look each one up on the public register and type the date you checked. Leave 'Registration expires' blank if it "
           "doesn't show an end date. Use the empty rows: don't insert rows in the middle.")
C["A2"].font = GREY
ch = ["Name (as you'll type it in the log)", "Type (pick)", "Registration / permit /\nlicence no.", "Last checked on\nthe register",
      "Registration\nexpires (if any)", "Notes", "Status", "Check"]
for j, (h, w) in enumerate(zip(ch, [34, 24, 22, 15, 15, 30, 42, 30]), 1):
    c = C.cell(row=5, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
    c.alignment = Alignment(wrap_text=True, vertical="center"); C.column_dimensions[c.column_letter].width = w
C.row_dimensions[5].height = 32
for j, h in enumerate(["h: any", "h: key", "h: name key"], 9):
    C.cell(row=5, column=j, value=h).font = GREY
for r in range(C1, C2 + 1):
    C[f"I{r}"] = f'=IFERROR(IF(SUMPRODUCT(LEN(TRIM(A{r}:F{r})))>0,1,0),1)'
    C[f"K{r}"] = f'=IF(ISERROR(A{r}),"",UPPER(TRIM(A{r})))'
    C[f"H{r}"] = "=" + chain([
        (f"SUMPRODUCT(--ISERROR(A{r}:F{r}))>0", '"ERROR VALUE IN ROW: RETYPE IT"'),
        (f"I{r}=0", '""'),
        (f'TRIM(A{r})=""', '"TYPE A NAME"'),
        (f"SUMPRODUCT(--($K${C1}:$K${C2}=K{r}))>1", '"SAME NAME ON TWO ROWS"'),
        (f'TRIM(B{r})=""', '"PICK A TYPE"'),
        (f"SUMPRODUCT(--(UPPER(TRIM({CTL}))=UPPER(TRIM(B{r}))))=0", '"TYPE NOT IN LIST"'),
        (f'TRIM(C{r})=""', '"NO REGISTRATION / PERMIT / LICENCE NO."'),
        (f'AND(D{r}<>"",OR(NOT(ISNUMBER(D{r})),N(D{r})<36526,INT(N(D{r}))>{TODAY}))', '"LAST CHECKED: DATE WRONG OR IN THE FUTURE"'),
        (f'AND(E{r}<>"",OR(NOT(ISNUMBER(E{r})),N(E{r})<36526))', '"EXPIRY: DATE WRONG"'),
    ], '"OK"')
    C[f"G{r}"] = "=" + chain([
        (f'H{r}=""', '""'),
        (f'H{r}<>"OK"', '"FIX THIS ROW"'),
        (f"AND(ISNUMBER(E{r}),INT(E{r})<{TODAY})", f'IF(UPPER(TRIM(B{r}))="OWN VAN (YOU CARRY IT)","EXPIRED: DON\'T CARRY WASTE UNTIL RENEWED","EXPIRED: DON\'T GIVE THEM WASTE UNTIL RENEWED")'),
        (f"AND(ISNUMBER(E{r}),INT(E{r})-{TODAY}<=N(Settings!$B$10))", f'"EXPIRES "&TEXT(E{r},"dd/mm/yyyy")&": CHECK IT\'S RENEWED"'),
        (f"NOT(ISNUMBER(D{r}))", '"NOT CHECKED: LOOK THEM UP ON THE REGISTER"'),
        (f"{TODAY}>EDATE(INT(D{r}),N(Settings!$B$9))", f'"RE-CHECK THE REGISTER (last "&TEXT(D{r},"dd/mm/yyyy")&")"'),
    ], '"OK"')
    C[f"J{r}"] = f'=IF(AND(G{r}<>"",G{r}<>"OK"),ROW(),"")'
    for col in "ABCDEF":
        c = C[f"{col}{r}"]; c.font = BLUE; c.fill = INFILL; c.border = BOX
    for col in "GH":
        c = C[f"{col}{r}"]; c.fill = OUTFILL; c.border = BOX; c.alignment = Alignment(wrap_text=True, vertical="top")
    for col in "DE":
        C[f"{col}{r}"].number_format = DATE
    C[f"C{r}"].number_format = "@"
    for col in "IJ":
        C[f"{col}{r}"].font = GREY
    C[f"K{r}"].font = GREY
C.column_dimensions.group("I", "K", hidden=True)
C.freeze_panes = "B6"
C.conditional_formatting.add(f"H{C1}:H{C2}", FormulaRule(formula=[f'AND($H{C1}<>"",$H{C1}<>"OK")'], fill=PINK))
C.conditional_formatting.add(f"G{C1}:G{C2}", FormulaRule(formula=[f'OR(LEFT($G{C1},3)="FIX",LEFT($G{C1},8)="EXPIRED:")'], fill=PINK))
C.conditional_formatting.add(f"G{C1}:G{C2}", FormulaRule(formula=[f'AND($G{C1}<>"",$G{C1}<>"OK")'], fill=AMBER))
dv = DataValidation(type="list", formula1=CTL, allow_blank=True, showErrorMessage=True,
                    errorTitle="Pick", error="Pick a type from the list.")
C.add_data_validation(dv); dv.add(f"B{C1}:B{C2}")
dv = DataValidation(type="date", operator="between", formula1="36526", formula2="73051", allow_blank=True,
                    showErrorMessage=True, errorTitle="Date", error="Type a date, e.g. 02/11/2026.")
C.add_data_validation(dv); dv.add(f"D{C1}:E{C2}")
cex = [("Example Skips Ltd", "Skip / grab hire", "EXAMPLE-0001", D(2026, 11, 2), None, "8-yard skips"),
       ("Example Recycling Centre", "Tip / transfer station", "EX-PERMIT-01", D(2026, 6, 10), None, "Trade account"),
       ("Own van (Example Roofing)", "Own van (you carry it)", "EXAMPLE-0002", D(2026, 1, 15), D(2027, 1, 10), "Renewal due"),
       ("Example Metals", "Scrap metal dealer", "EX-LICENCE-07", None, None, "Pays for lead and copper")]
for i, row in enumerate(cex):
    for j, v in enumerate(row):
        if v is not None:
            C.cell(row=C1 + i, column=j + 1, value=v)
C.print_area = f"A1:H{C2}"; C.page_setup.orientation = "landscape"
C.page_setup.fitToWidth = 1; C.page_setup.fitToHeight = 0; C.sheet_properties.pageSetUpPr.fitToPage = True

# ---------- Waste log ----------
Wl = wb.create_sheet("Waste log")
Wl["A1"] = "Waste log"; Wl["A1"].font = H1
Wl["A2"] = (f"One row per load (up to {W2 - W1 + 1}). 'Taken by' must match a name on the Carriers tab. "
            "Leave money cells blank if nothing was paid. Use the empty rows: don't insert rows in the middle.")
Wl["A2"].font = GREY
wh = ["Date", "Job / customer", "Waste type (pick)", "Qty", "Unit\n(pick)", "Taken by (as on\nCarriers tab)",
      "Ticket / waste\ntransfer note no.", "Cost £", "Charged to\ncustomer £", "Scrap money\nreceived £", "Notes",
      "Keep note\nuntil", "Net cost\nto you £", "Warning", "Check"]
for j, (h, w) in enumerate(zip(wh, [12, 26, 26, 7, 8, 28, 18, 11, 12, 12, 24, 12, 12, 40, 34]), 1):
    c = Wl.cell(row=5, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
    c.alignment = Alignment(wrap_text=True, vertical="center"); Wl.column_dimensions[c.column_letter].width = w
Wl.row_dimensions[5].height = 32
for j, h in enumerate(["h: any", "h: type#", "h: carrier#", "h: date", "h: in dates", "h: cost", "h: charged",
                       "h: scrap", "h: hazardous", "h: alert key", "h: ok", "h: past keep", "h: job key"], 16):
    Wl.cell(row=5, column=j, value=h).font = GREY
CN = f"Carriers!$A${C1}:$A${C2}"
for r in range(W1, W2 + 1):
    Wl[f"P{r}"] = f'=IFERROR(IF(SUMPRODUCT(LEN(TRIM(A{r}:K{r})))>0,1,0),1)'
    Wl[f"Q{r}"] = f'=IF(ISERROR(C{r}),0,IF(TRIM(C{r})="",0,IFERROR(MATCH(TRUE,INDEX(UPPER(TRIM({TL}))=UPPER(TRIM(C{r})),0),0),0)))'
    Wl[f"R{r}"] = f'=IF(ISERROR(F{r}),0,IF(TRIM(F{r})="",0,IFERROR(MATCH(TRUE,INDEX(Carriers!$K${C1}:$K${C2}=UPPER(TRIM(F{r})),0),0),0)))'
    Wl[f"AB{r}"] = f'=IF(ISERROR(B{r}),"",UPPER(TRIM(B{r})))'
    Wl[f"S{r}"] = f'=IF(ISNUMBER(A{r}),INT(A{r}),"")'
    Wl[f"O{r}"] = "=" + chain([
        (f"SUMPRODUCT(--ISERROR(A{r}:K{r}))>0", '"ERROR VALUE IN ROW: RETYPE IT"'),
        (f"P{r}=0", '""'),
        (f'TRIM(A{r})=""', '"NO DATE"'),
        (f"NOT(ISNUMBER(A{r}))", '"DATE IS TEXT: RETYPE AS A DATE"'),
        (f"A{r}<36526", '"DATE LOOKS WRONG"'),
        (f"INT(A{r})>{TODAY}", '"DATE IS IN THE FUTURE"'),
        (f'TRIM(C{r})=""', '"PICK A WASTE TYPE"'),
        (f"Q{r}=0", '"WASTE TYPE NOT IN LIST"'),
        (f'TRIM(F{r})=""', '"WHO TOOK IT? FILL IN TAKEN BY"'),
        (f"R{r}=0", '"TAKEN BY: ADD THEM ON THE CARRIERS TAB (SAME SPELLING)"'),
        (f'OR(AND(TRIM(H{r}&"")<>"",NOT(ISNUMBER(H{r}))),AND(TRIM(I{r}&"")<>"",NOT(ISNUMBER(I{r}))),AND(TRIM(J{r}&"")<>"",NOT(ISNUMBER(J{r}))))',
         '"MONEY TYPED AS TEXT: NUMBERS ONLY"'),
        (f"OR(N(H{r})<0,N(I{r})<0,N(J{r})<0)", '"NEGATIVE MONEY"'),
        (f'AND(TRIM(D{r}&"")<>"",NOT(ISNUMBER(D{r})))', '"QTY IS TEXT"'),
    ], '"OK"')
    Wl[f"Z{r}"] = f'=IF(O{r}="OK",1,0)'
    Wl[f"X{r}"] = f'=IF(Q{r}=0,0,IF(INDEX({HL},Q{r})="Yes",1,0))'
    Wl[f"U{r}"] = f'=IF(Z{r}=1,ROUND(N(H{r}),2),0)'
    Wl[f"V{r}"] = f'=IF(Z{r}=1,ROUND(N(I{r}),2),0)'
    Wl[f"W{r}"] = f'=IF(Z{r}=1,ROUND(N(J{r}),2),0)'
    Wl[f"T{r}"] = (f'=IF(Z{r}=0,0,IF(OR(ISERROR(Dashboard!$B$5),ISERROR(Dashboard!$B$6)),0,'
                   f'IF(AND(OR(Dashboard!$B$5="",N(S{r})>=INT(N(Dashboard!$B$5))),'
                   f'OR(Dashboard!$B$6="",N(S{r})<=INT(N(Dashboard!$B$6)))),1,0)))')
    Wl[f"L{r}"] = (f'=IF(OR(Z{r}=0,NOT(ISNUMBER(Settings!$B$7)),NOT(ISNUMBER(Settings!$B$8))),"",DATE(YEAR(A{r})+IF(X{r}=1,Settings!$B$8,Settings!$B$7),MONTH(A{r}),DAY(A{r})))')
    Wl[f"M{r}"] = f'=IF(Z{r}=0,"",U{r}-V{r}-W{r})'
    Wl[f"N{r}"] = (f'=IF(Z{r}=0,"",TRIM(IF(INDEX(Carriers!$H${C1}:$H${C2},R{r})<>"OK","Carriers tab row needs fixing. ",'
                   f'IF(AND(ISNUMBER(INDEX(Carriers!$E${C1}:$E${C2},R{r})),INDEX(Carriers!$E${C1}:$E${C2},R{r})<S{r}),'
                   f'"Carrier\'s registration had run out by this date. ","")'
                   f'&IF(NOT(ISNUMBER(INDEX(Carriers!$D${C1}:$D${C2},R{r}))),"Carrier not yet checked on the register. ",""))'
                   f'&IF(TRIM(G{r}&"")="",IF(X{r}=1,"Hazardous waste: get the consignment note and record its number. ",'
                   f'"No ticket / note number: ask the carrier or site for one. "),"")))')
    Wl[f"AA{r}"] = f'=IF(AND(Z{r}=1,ISNUMBER(L{r})),IF(L{r}<{TODAY},1,0),0)'
    for col in "ABCDEFGHIJK":
        c = Wl[f"{col}{r}"]; c.font = BLUE; c.fill = INFILL; c.border = BOX
    for col in "LMNO":
        c = Wl[f"{col}{r}"]; c.fill = OUTFILL; c.border = BOX; c.alignment = Alignment(wrap_text=True, vertical="top")
    Wl[f"A{r}"].number_format = DATE; Wl[f"L{r}"].number_format = DATE; Wl[f"G{r}"].number_format = "@"
    for col in "HIJM":
        Wl[f"{col}{r}"].number_format = GBP
    for col in ["P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z", "AA", "AB"]:
        Wl[f"{col}{r}"].font = GREY
Wl.column_dimensions.group("P", "AB", hidden=True)
Wl.freeze_panes = "C6"
Wl.conditional_formatting.add(f"O{W1}:O{W2}", FormulaRule(formula=[f'AND($O{W1}<>"",$O{W1}<>"OK")'], fill=PINK))
Wl.conditional_formatting.add(f"N{W1}:N{W2}", FormulaRule(formula=[f'$N{W1}<>""'], fill=AMBER))
for rng_, src, msg in ((f"C{W1}:C{W2}", TL, "Pick a waste type from the list."),
                       (f"E{W1}:E{W2}", f"Lists!$C$2:$C${len(UNITS) + 1}", "Pick a unit from the list."),
                       (f"F{W1}:F{W2}", CN, "Pick a name from the Carriers tab (add them there first).")):
    dv = DataValidation(type="list", formula1=src, allow_blank=True, showErrorMessage=True, errorTitle="Pick", error=msg)
    Wl.add_data_validation(dv); dv.add(rng_)
dv = DataValidation(type="date", operator="between", formula1="36526", formula2="73051", allow_blank=True,
                    showErrorMessage=True, errorTitle="Date", error="Type a date, e.g. 04/11/2026.")
Wl.add_data_validation(dv); dv.add(f"A{W1}:A{W2}")
dv = DataValidation(type="decimal", operator="between", formula1="0", formula2="1000000", allow_blank=True,
                    showErrorMessage=True, errorTitle="Money", error="Type an amount in £ (numbers only), or leave blank.")
Wl.add_data_validation(dv); dv.add(f"H{W1}:J{W2}")
wex = [(D(2026, 11, 4), "Elm Rd re-roof", "Roof tiles / slates / ridge", 1, "Skip", "Example Skips Ltd", "WTN 4471", 260, 260, None, ""),
       (D(2026, 11, 6), "Elm Rd re-roof", "Timber / battens", 1, "Skip", "Example Skips Ltd", "WTN 4480", 260, 260, None, ""),
       (D(2026, 11, 6), "Elm Rd re-roof", "Metal (lead, copper, steel)", 85, "kg", "Example Metals", "Receipt 0192", None, None, 120, "Old lead flashings"),
       (D(2026, 11, 20), "Station Rd repair", "Mixed construction waste", 6, "Bag", "Example Recycling Centre", "T-55102", 45, 45, None, ""),
       (D(2026, 12, 2), "Mill Lane flat roof", "Felt / membrane (non-hazardous)", 0.5, "Tonne", "Example Recycling Centre", "T-55877", 68, None, None, "Not in the quote"),
       (D(2026, 12, 9), "Church St chimney", "Bricks, rubble, soil", 8, "Bag", "Example Recycling Centre", "T-56110", 40, 40, None, "")]
for i, row in enumerate(wex):
    for j, v in enumerate(row):
        if v not in (None, ""):
            Wl.cell(row=W1 + i, column=j + 1, value=v)
Wl.print_title_rows = "5:5"; Wl.page_setup.orientation = "landscape"
Wl.page_setup.fitToWidth = 1; Wl.page_setup.fitToHeight = 0; Wl.sheet_properties.pageSetUpPr.fitToPage = True

# ---------- Dashboard ----------
Db = wb.create_sheet("Dashboard", 1)
for col, w in zip("ABCDEFGH", [40, 14, 14, 14, 14, 14, 3, 75]):
    Db.column_dimensions[col].width = w
Db["A1"] = '="Waste & Tip Log"&IF(TRIM(Settings!B4)="",""," - "&TRIM(Settings!B4))'; Db["A1"].font = H1
Db["A2"] = '="Today: "&TEXT(Settings!B6,"dd/mm/yyyy")'; Db["A2"].font = GREY
Db["A4"] = "DATES (leave blank for everything)"; Db["A4"].font = BOLD
for r, lab in ((5, "From"), (6, "To")):
    Db[f"A{r}"] = lab; c = Db[f"B{r}"]; c.font = BLUE; c.fill = INFILL; c.border = BOX; c.number_format = DATE
dv = DataValidation(type="date", operator="between", formula1="36526", formula2="73051", allow_blank=True,
                    showErrorMessage=True, errorTitle="Date", error="Type a date, or leave blank.")
Db.add_data_validation(dv); dv.add("B5:B6")
WL = "'Waste log'!"
def wr(col):
    return f"{WL}${col}${W1}:${col}${W2}"
Db["A8"] = "TOTALS FOR THESE DATES"; Db["A8"].font = BOLD
tot = [(9, "Loads / entries", f"=SUM({wr('T')})", "0"),
       (10, "Cost of getting rid of waste", f"=SUMPRODUCT({wr('T')},{wr('U')})", GBP),
       (11, "Charged to customers", f"=SUMPRODUCT({wr('T')},{wr('V')})", GBP),
       (12, "Scrap money received", f"=SUMPRODUCT({wr('T')},{wr('W')})", GBP),
       (13, "Net cost to you (minus = you came out ahead)", "=B10-B11-B12", GBP),
       (14, "Hazardous loads", f"=SUMPRODUCT({wr('T')},{wr('X')})", "0")]
for r, lab, fml, fmt in tot:
    Db[f"A{r}"] = lab; Db[f"B{r}"] = fml; Db[f"B{r}"].number_format = fmt
    Db[f"B{r}"].fill = OUTFILL; Db[f"B{r}"].border = BOX
Db["B13"].font = BOLD
Db["A16"] = "WHOLE LOG"; Db["A16"].font = BOLD
badw = f'(COUNTIF({wr("O")},"?*")-COUNTIF({wr("O")},"OK"))'
whole = [(17, "Log rows with a problem (left out of totals)", f"={badw}"),
         (18, "Log rows with a warning", f'=SUMPRODUCT(--({wr("N")}<>""))'),
         (19, "Carriers to sort out", f"=COUNT(Carriers!$J${C1}:$J${C2})"),
         (20, "Notes past their keep-until date", f'=SUM({wr("AA")})')]
for r, lab, fml in whole:
    Db[f"A{r}"] = lab; Db[f"B{r}"] = fml; Db[f"B{r}"].fill = OUTFILL; Db[f"B{r}"].border = BOX; Db[f"B{r}"].number_format = "0"
Db["A21"] = "   (check the rules before throwing any notes away)"; Db["A21"].font = GREY
for r in (17, 18, 19):
    Db.conditional_formatting.add(f"B{r}", FormulaRule(formula=[f"$B${r}>0"], fill=PINK if r == 17 else AMBER))
# CHECKS
nof = (f'IFERROR(SUMPRODUCT((LEN(TRIM({wr("A")}&{wr("B")}&{wr("C")}&{wr("F")}&{wr("G")}&{wr("H")}))>0)*({wr("O")}="")),0)')
nofc = (f'IFERROR(SUMPRODUCT((LEN(TRIM(Carriers!$A${C1}:$A${C2}&Carriers!$B${C1}:$B${C2}&Carriers!$C${C1}:$C${C2}))>0)'
        f'*(Carriers!$H${C1}:$H${C2}="")),0)')
Db["J23"] = ('=IF(Settings!B12<>"All OK","Settings: "&Settings!B12&" ","")'
             '&IF(ISNUMBER(Settings!B5),"Today is fixed at "&TEXT(Settings!B5,"dd/mm/yyyy")&" by the test date in Settings: clear it for real use. ","")'
             '&IF(OR(ISERROR(B5),ISERROR(B6)),"Dates: error value, clear From / To. ",IF(OR(AND(B5<>"",NOT(ISNUMBER(B5))),AND(B6<>"",NOT(ISNUMBER(B6)))),"Dates: type real dates or leave blank. ",'
             'IF(AND(ISNUMBER(B5),ISNUMBER(B6)),IF(INT(B5)>INT(B6),"Dates: From is after To. ",""),"")))'
             f'&IF(OR(ROW({WL}$A${W1})<>{W1},ROWS({WL}$A${W1}:$A${W2})<>{W2 - W1 + 1},ROW(Carriers!$A${C1})<>{C1},ROWS(Carriers!$A${C1}:$A${C2})<>{C2 - C1 + 1}),'
             '"Rows were inserted or deleted at the top or bottom of the Waste log or Carriers tab: undo it (Ctrl+Z) and use the empty rows. ","")'
             f'&IF(SUMPRODUCT(--ISERROR(Carriers!$A${C1}:$F${C2}))>0,"Carriers tab has an error value: retype it. ","")'
             f'&IF({nof}>0,"A Waste log row has no formulas (inserted row?): it is left out. Type in the empty rows. ","")'
             f'&IF(COUNTA({WL}$A${W2 + 1}:$K$3000)>0,"Something is typed below Waste log row {W2}: it is left out. ","")'
             f'&IF({nofc}>0,"A Carriers row has no formulas (inserted row?). ","")'
             f'&IF(COUNTA(Carriers!$A${C2 + 1}:$F$300)>0,"Something is typed below Carriers row {C2}: it is left out. ","")')
Db["J23"].font = GREY; Db.column_dimensions["J"].hidden = True
Db["A23"] = "CHECKS"; Db["A23"].font = BOLD; Db["A23"].alignment = Alignment(vertical="top")
Db.merge_cells("B23:F23"); Db.row_dimensions[23].height = 45
Db["B23"] = '=IF(J23="","All OK",TRIM(J23))'; Db["B23"].font = BOLD; Db["B23"].border = BOX
Db["B23"].alignment = Alignment(wrap_text=True, vertical="top")
Db.conditional_formatting.add("B23", FormulaRule(formula=['$B$23<>"All OK"'], fill=PINK))
# JOB LOOKUP
Db["A25"] = "JOB LOOKUP (type the job name exactly as in the log; all dates)"; Db["A25"].font = BOLD
Db["A26"] = "Job"; c = Db["B26"]; c.value = "Elm Rd re-roof"; c.font = BLUE; c.fill = INFILL; c.border = BOX
jm = f'({wr("AB")}=UPPER(TRIM($B$26&"")))*(TRIM($B$26&"")<>"")'
job = [(27, "Loads", f'=SUMPRODUCT({wr("Z")}*{jm})', "0"),
       (28, "Cost", f'=SUMPRODUCT({wr("U")}*{jm})', GBP),
       (29, "Charged to customer", f'=SUMPRODUCT({wr("V")}*{jm})', GBP),
       (30, "Scrap money", f'=SUMPRODUCT({wr("W")}*{jm})', GBP),
       (31, "Net cost to you on this job", "=B28-B29-B30", GBP),
       (32, "Rows for this job left out (problems)", f'=SUMPRODUCT(({wr("O")}<>"OK")*({wr("O")}<>"")*{jm})', "0")]
for r, lab, fml, fmt in job:
    Db[f"A{r}"] = lab; Db[f"B{r}"] = fml; Db[f"B{r}"].number_format = fmt; Db[f"B{r}"].fill = OUTFILL; Db[f"B{r}"].border = BOX
Db["B31"].font = BOLD
Db.conditional_formatting.add("B32", FormulaRule(formula=["$B$32>0"], fill=PINK))
# BY WASTE TYPE
bt = 34
Db[f"A{bt}"] = "BY WASTE TYPE (these dates)"; Db[f"A{bt}"].font = BOLD
for j, h in enumerate(["Waste type", "Loads", "Cost", "Charged", "Scrap", "Net cost"], 1):
    c = Db.cell(row=bt + 1, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
for k in range(1, NTL + 1):
    r = bt + 1 + k
    m = f'({wr("Q")}={k})'
    Db[f"A{r}"] = f'=IF(TRIM(INDEX({TL},{k})&"")="","",INDEX({TL},{k}))'
    Db[f"B{r}"] = f'=IF(A{r}="","",SUMPRODUCT({wr("T")}*{m}))'
    Db[f"C{r}"] = f'=IF(A{r}="","",SUMPRODUCT({wr("T")}*{m}*{wr("U")}))'
    Db[f"D{r}"] = f'=IF(A{r}="","",SUMPRODUCT({wr("T")}*{m}*{wr("V")}))'
    Db[f"E{r}"] = f'=IF(A{r}="","",SUMPRODUCT({wr("T")}*{m}*{wr("W")}))'
    Db[f"F{r}"] = f'=IF(A{r}="","",C{r}-D{r}-E{r})'
    for col in "CDEF":
        Db[f"{col}{r}"].number_format = GBP
Db.conditional_formatting.add(f"A{bt + 2}:F{bt + 1 + NTL}", FormulaRule(formula=[f'$A{bt + 2}<>""'], border=BOX))
bc = bt + NTL + 3
Db[f"A{bc}"] = "BY CARRIER / SITE (these dates)"; Db[f"A{bc}"].font = BOLD
for j, h in enumerate(["Carrier / site", "Loads", "Cost", "Charged", "Scrap", "Net cost"], 1):
    c = Db.cell(row=bc + 1, column=j, value=h); c.font = H2; c.fill = HFILL; c.border = BOX
for k in range(1, C2 - C1 + 2):
    r = bc + 1 + k
    m = f'({wr("R")}={k})'
    Db[f"A{r}"] = f'=IF(INDEX(Carriers!$K${C1}:$K${C2},{k})="","",TRIM(INDEX({CN},{k})))'
    Db[f"B{r}"] = f'=IF(A{r}="","",SUMPRODUCT({wr("T")}*{m}))'
    Db[f"C{r}"] = f'=IF(A{r}="","",SUMPRODUCT({wr("T")}*{m}*{wr("U")}))'
    Db[f"D{r}"] = f'=IF(A{r}="","",SUMPRODUCT({wr("T")}*{m}*{wr("V")}))'
    Db[f"E{r}"] = f'=IF(A{r}="","",SUMPRODUCT({wr("T")}*{m}*{wr("W")}))'
    Db[f"F{r}"] = f'=IF(A{r}="","",C{r}-D{r}-E{r})'
    for col in "ABCDEF":
        if col in "CDEF":
            Db[f"{col}{r}"].number_format = GBP
last = bc + 1 + (C2 - C1 + 1)
Db.conditional_formatting.add(f"A{bc + 2}:F{last}", FormulaRule(formula=[f'$A{bc + 2}<>""'], border=BOX))
# TO SORT OUT lists
Db["H4"] = "CARRIERS TO SORT OUT"; Db["H4"].font = BOLD
for k in range(1, NCLIST + 1):
    r = 4 + k
    ref = f"SMALL(Carriers!$J${C1}:$J${C2},{k})"
    Db[f"H{r}"] = (f'=IF(COUNT(Carriers!$J${C1}:$J${C2})<{k},"",IFERROR(INDEX(Carriers!$A:$A,{ref})&"","(name has an error value)")&"  -  "&INDEX(Carriers!$G:$G,{ref})'
                   f'&IF(INDEX(Carriers!$H:$H,{ref})="OK","",": "&INDEX(Carriers!$H:$H,{ref})))')
    Db[f"H{r}"].font = REDF
Db[f"H{5 + NCLIST}"] = f'=IF(COUNT(Carriers!$J${C1}:$J${C2})>{NCLIST},"...and more: see the Carriers tab","")'
lh = 7 + NCLIST
Db[f"H{lh}"] = "LOG ROWS TO LOOK AT (problems first, then warnings)"; Db[f"H{lh}"].font = BOLD
# key: problem rows first (ROW), warnings after (100000+ROW)
for r in range(W1, W2 + 1):
    Wl[f"Y{r}"] = f'=IF(AND(O{r}<>"",O{r}<>"OK"),ROW(),IF(N{r}<>"",100000+ROW(),""))'
for k in range(1, NLIST + 1):
    r = lh + k
    rr = f"MOD(SMALL({wr('Y')},{k}),100000)"
    Db[f"H{r}"] = (f'=IF(COUNT({wr("Y")})<{k},"","Row "&{rr}&": "&IF(ISNUMBER(INDEX({WL}$A:$A,{rr})),'
                   f'TEXT(INDEX({WL}$A:$A,{rr}),"dd/mm/yyyy"),"(no date)")&", "&IFERROR(TRIM(INDEX({WL}$B:$B,{rr})&""),"")&"  -  "'
                   f'&IF(INDEX({WL}$O:$O,{rr})<>"OK",INDEX({WL}$O:$O,{rr}),INDEX({WL}$N:$N,{rr})))')
    Db[f"H{r}"].font = Font(name=F, size=9)
Db[f"H{lh + NLIST + 1}"] = f'=IF(COUNT({wr("Y")})>{NLIST},"...and more: see the Check and Warning columns on the Waste log","")'
Db.print_area = f"A1:H{max(last, lh + NLIST + 1)}"
Db.page_setup.orientation = "landscape"; Db.page_setup.fitToWidth = 1; Db.page_setup.fitToHeight = 0
Db.sheet_properties.pageSetUpPr.fitToPage = True

wb.move_sheet("Lists", offset=10)
wb.active = 0

wb.save(OUT)

# Waste log prints only down to the last used row.
import zipfile, shutil
WL_DYNAMIC = (f"OFFSET('Waste log'!$A$1,0,0,MAX({W1},SUMPRODUCT(MAX(('Waste log'!$P${W1}:$P${W2}=1)"
              f"*ROW('Waste log'!$P${W1}:$P${W2})))),15)")
tmp = OUT + ".tmp"
with zipfile.ZipFile(OUT) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
    for item in zin.infolist():
        data = zin.read(item.filename)
        if item.filename == "xl/workbook.xml":
            x = data.decode("utf-8")
            dn = (f'<definedName name="_xlnm.Print_Area" localSheetId="{wb.sheetnames.index("Waste log")}">'
                  + WL_DYNAMIC.replace("'", "&apos;") + '</definedName>')
            x = x.replace("<definedNames>", "<definedNames>" + dn, 1) if "<definedNames>" in x else \
                x.replace("</sheets>", "</sheets><definedNames>" + dn + "</definedNames>", 1)
            data = x.encode("utf-8")
        zout.writestr(item, data)
shutil.move(tmp, OUT)
print("saved", OUT)
