from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
import datetime
import os
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)), "Roofing-Materials-Price-Tracker.xlsx")
F="Arial"; BLUE=Font(name=F,color="0000FF"); BLK=Font(name=F); B=Font(name=F,bold=True); H1=Font(name=F,bold=True,size=16)
WH=Font(name=F,bold=True,color="FFFFFF"); YEL=PatternFill("solid",fgColor="FFF2CC"); HDR=PatternFill("solid",fgColor="7A4F1D"); GREY=PatternFill("solid",fgColor="F2F2F2"); GRN=Font(name=F,color="008000")
RED=Font(name=F,bold=True,color="C00000"); SMALL=Font(name=F,size=8,italic=True,color="808080")
CHEAP=PatternFill("solid",fgColor="D9EAD3"); PINK=PatternFill("solid",fgColor="F8CBAD"); OLD=PatternFill("solid",fgColor="E7E6E6")
thin=Side(style="thin",color="BFBFBF"); BOX=Border(left=thin,right=thin,top=thin,bottom=thin)
GBP='£#,##0.00;(£#,##0.00);-'; GBP4='£#,##0.00##'; PCT='+0.0%;-0.0%;0.0%'; NH=1500; NI=60; LAST=NH+1
wb=Workbook()
def dvset(ws,d,rng,msg):
    d.showErrorMessage=True; d.errorTitle="Check this entry"; d.error=msg; ws.add_data_validation(d); d.add(rng)

# ---------------- How to use ----------------
hw=wb.active; hw.title="How to use"; hw.column_dimensions["A"].width=105
lines=[("Roofing Materials Price Tracker — compare merchants, track price rises",H1),("",BLK),
("Prices go up between quoting and buying. Log prices from receipts and merchant quotes; the tracker shows the latest price you've logged at each merchant, the cheapest of those, how old it is, and how much each merchant's price has changed.",BLK),("",BLK),
("1. Lists tab: your merchants (up to 4) and the items you buy (up to 60, with the unit, e.g. per length, per roll, per 1,000). Names must be unique.",BLK),
(f"2. Price log tab: FIRST delete the EXAMPLE rows (select rows 2–9, press Delete). Then one row each time you see a price — date, merchant, item (pick from the dropdowns), price EX VAT. Up to {NH:,} rows.",BLK),
("   If your receipt shows prices including VAT, divide by 1.2 for standard-rated items (some items, e.g. insulation for homes, may be zero-rated — check the receipt).",BLK),
("   Column F checks each row: a date that isn't a real date, a missing or text price, or a merchant/item that isn't on the Lists tab. Rows that aren't OK are left out of the Compare tab.",BLK),
("3. Compare tab: latest logged price per merchant (cheapest in green; prices older than your limit greyed), the cheapest and its date, the price change, and the price to use in your quotes.",BLK),
("   'Latest' = the most recent date you logged; if you logged two prices on the same day, the one lower down the log counts (so a corrected re-entry wins).",BLK),
("   'Change' = each merchant's own change from the first to the latest price you logged, averaged over the merchants with prices on 2+ different days — so it compares like with like.",BLK),("",BLK),
("Tip: put the 'Price for quotes' into your quote calculators' Prices tab each month. The cheapest is only the cheapest of the prices YOU have logged — check before you buy.",BLK),
(f"Printing: Compare prints on one page; Price log prints rows 1–101 — change the print area (Page Layout › Print Area) to print more.",BLK),
("Colour key: yellow cells with blue text = you type. The rest is calculated. Grey helper columns — leave alone. Opens with EXAMPLE merchants and prices — replace them.",BLK)]
for i,(t,f) in enumerate(lines,1):
    c=hw.cell(i,1,t); c.font=f; c.alignment=Alignment(wrap_text=True)

# ---------------- Lists ----------------
ls=wb.create_sheet("Lists")
for col,w in zip("ABCDE",[30,12,44,16,12]): ls.column_dimensions[col].width=w
ls["A1"]="Merchants"; ls["A1"].font=B; ls["C1"]="Items"; ls["C1"].font=B; ls["D1"]="Unit"; ls["D1"].font=B
for i,mname in enumerate(["Merchant A (EXAMPLE)","Merchant B (EXAMPLE)","Merchant C (EXAMPLE)",""],2):
    c=ls.cell(i,1,mname or None); c.font=BLUE; c.fill=YEL; c.border=BOX
    ls.cell(i,2,f'=IF(AND(A{i}<>"",SUMPRODUCT(--(UPPER(TRIM($A$2:$A$5))=UPPER(TRIM(A{i}))))>1),"DUPLICATE","")').font=RED
items=[("Concrete interlocking tile","each"),("Plain tile","per 1,000"),("Breathable membrane 1m×50m","per roll"),("Treated batten 25×50 4.8m","per length"),
("Dry ridge kit","per 6 m"),("Lead code 4","per kg"),("EPDM membrane","per m²"),("OSB3 18mm 2440×1220","per board"),("uPVC fascia 5m","per length"),("Gutter 4m","per length")]
for i in range(2,2+NI):
    e=items[i-2] if i-2<len(items) else (None,None)
    for j,v in ((3,e[0]),(4,e[1])):
        c=ls.cell(i,j,v); c.font=BLUE; c.fill=YEL; c.border=BOX
    ls.cell(i,5,f'=IF(AND(C{i}<>"",SUMPRODUCT(--(UPPER(TRIM($C$2:$C${NI+1}))=UPPER(TRIM(C{i}))))>1),"DUPLICATE","")').font=RED
ls.print_area=f"A1:E{NI+1}"

# ---------------- Price log ----------------
pl=wb.create_sheet("Price log",1)
for col,w in zip("ABCDEF",[12,26,40,14,26,30]): pl.column_dimensions[col].width=w
for j,h in enumerate(["Date","Merchant","Item","Price ex VAT (£)","Notes (receipt / quote ref)","Check"],1):
    c=pl.cell(1,j,h); c.font=WH; c.fill=HDR; c.border=BOX; c.alignment=Alignment(wrap_text=True,vertical="center")
for j,h in enumerate(["merchant#","item#","key","score","price#"],7):
    c=pl.cell(1,j,h); c.font=SMALL; c.fill=GREY
pl.row_dimensions[1].height=30
pl.freeze_panes="A2"
log=[(datetime.date(2026,6,3),"Merchant A (EXAMPLE)","Concrete interlocking tile",1.12),(datetime.date(2026,6,3),"Merchant B (EXAMPLE)","Concrete interlocking tile",1.18),
(datetime.date(2026,11,20),"Merchant A (EXAMPLE)","Concrete interlocking tile",1.21),(datetime.date(2026,11,22),"Merchant C (EXAMPLE)","Concrete interlocking tile",1.16),
(datetime.date(2026,6,10),"Merchant A (EXAMPLE)","Breathable membrane 1m×50m",68),(datetime.date(2026,12,1),"Merchant A (EXAMPLE)","Breathable membrane 1m×50m",74),
(datetime.date(2026,12,1),"Merchant B (EXAMPLE)","Breathable membrane 1m×50m",71.5),(datetime.date(2026,9,5),"Merchant B (EXAMPLE)","Lead code 4",3.10)]
MER="Lists!$A$2:$A$5"; ITM=f"Lists!$C$2:$C${NI+1}"
for r in range(2,LAST+1):
    e=log[r-2] if r-2<len(log) else (None,)*4
    for j in range(1,6):
        c=pl.cell(r,j,e[j-1] if j<=4 else None); c.font=BLUE; c.fill=YEL; c.border=BOX
    pl.cell(r,1).number_format="dd/mm/yyyy"; pl.cell(r,4).number_format=GBP4
    sm=lambda col,f: setattr(pl.cell(r,col,f),"font",SMALL)
    sm(7,f'=IF(B{r}="",0,SUMPRODUCT((UPPER(TRIM({MER}))=UPPER(TRIM(B{r})))*({MER}<>"")*(ROW({MER})-1)))')
    sm(8,f'=IF(C{r}="",0,SUMPRODUCT((UPPER(TRIM({ITM}))=UPPER(TRIM(C{r})))*({ITM}<>"")*(ROW({ITM})-1)))')
    ok=f'AND(ISNUMBER(A{r}),N(A{r})>0,ISNUMBER(D{r}),N(D{r})>0,G{r}>0,G{r}<5,H{r}>0,H{r}<={NI})'
    sm(9,f'=IF({ok},H{r}*10+G{r},0)')
    sm(10,f'=IF(I{r}>0,INT(A{r})+ROW()/10000000,0)')
    sm(11,f'=IF(I{r}>0,D{r},0)')
    c=pl.cell(r,6,f'=IF(COUNTA(A{r}:D{r})=0,"",IF(NOT(ISNUMBER(A{r})),"DATE IS NOT A DATE (use dd/mm/yyyy)",IF(OR(NOT(ISNUMBER(D{r})),N(D{r})<=0),"PRICE MISSING, TEXT OR 0",'
                  f'IF(G{r}=0,"MERCHANT NOT ON LISTS TAB",IF(G{r}>4,"MERCHANT LISTED TWICE",IF(H{r}=0,"ITEM NOT ON LISTS TAB",IF(H{r}>{NI},"ITEM LISTED TWICE","OK")))))))')
    c.font=B; c.border=BOX
pl.conditional_formatting.add(f"F2:F{LAST}",FormulaRule(formula=['AND(F2<>"",F2<>"OK")'],fill=PINK))
d=DataValidation(type="list",formula1=f"={MER}",allow_blank=True); dvset(pl,d,f"B2:B{LAST}","Pick a merchant from the list (add new ones on the Lists tab).")
d=DataValidation(type="list",formula1=f"={ITM}",allow_blank=True); dvset(pl,d,f"C2:C{LAST}","Pick an item from the list (add new ones on the Lists tab).")
d=DataValidation(type="date",operator="between",formula1="DATE(2000,1,1)",formula2="DATE(2100,12,31)",allow_blank=True); dvset(pl,d,f"A2:A{LAST}","Type a real date, e.g. 03/06/2026.")
d=DataValidation(type="decimal",operator="greaterThan",formula1="0",allow_blank=True); dvset(pl,d,f"D2:D{LAST}","Price ex VAT: a number above 0 (no £ sign needed).")
pl.print_area="A1:F101"; pl.print_title_rows="1:1"

# ---------------- Compare ----------------
cp=wb.create_sheet("Compare",1)
for col,w in zip("ABCDEFGHIJK",[34,11,13,13,13,13,12,22,12,12,13]): cp.column_dimensions[col].width=w
cp["A1"]="Latest logged prices by merchant"; cp["A1"].font=H1
hd=["Item","Unit"]+[f'=IF(Lists!A{2+k}="","",Lists!A{2+k})' for k in range(4)]+["Cheapest (£)","Cheapest at","Date of that price","Change (same merchant)","Price for quotes (£)"]
for j,h in enumerate(hd,1):
    c=cp.cell(3,j,h); c.font=WH; c.fill=HDR; c.border=BOX; c.alignment=Alignment(wrap_text=True)
helpers=[f"latest {k}" for k in "1234"]+[f"score {k}" for k in "1234"]+[f"first {k}" for k in "1234"]+[f"count {k}" for k in "1234"]+[f"chg {k}" for k in "1234"]+["names"]
for j,h in enumerate(helpers,13):
    c=cp.cell(3,j,h); c.font=SMALL; c.fill=GREY
cp.row_dimensions[3].height=32
K=f"'Price log'!$I$2:$I${LAST}"; S=f"'Price log'!$J$2:$J${LAST}"; P=f"'Price log'!$K$2:$K${LAST}"
from openpyxl.utils import get_column_letter as gcl
for i in range(NI):
    r=4+i
    cp.cell(r,1,f'=IF(Lists!C{2+i}="","",Lists!C{2+i})').font=GRN
    cp.cell(r,2,f'=IF(Lists!D{2+i}="","",Lists!D{2+i})').font=GRN
    for k in range(4):
        key=f"{(i+1)*10+k+1}"
        Lc,Sc,Fc,Cc,Gc=[gcl(13+k+4*b) for b in range(5)]   # latest, score, first, count, change helpers
        sm=lambda col,f,fm=None: (setattr(cp[f"{col}{r}"],"value",f),setattr(cp[f"{col}{r}"],"font",SMALL),fm and setattr(cp[f"{col}{r}"],"number_format",fm))
        sm(Cc,f'=IF($A{r}="",0,COUNTIF({K},{key}))')
        sm(Sc,f'=IF({Cc}{r}=0,0,SUMPRODUCT(MAX(({K}={key})*{S})))')
        sm(Lc,f'=IF({Cc}{r}=0,0,SUMPRODUCT(({K}={key})*({S}={Sc}{r})*{P}))')
        sm(Fc,f'=IF({Cc}{r}<2,0,SUMPRODUCT(({K}={key})*({S}=1000000-SUMPRODUCT(MAX(({K}={key})*(1000000-{S}))))*{P}))')
        sm(Gc,f'=IF(AND({Fc}{r}>0,{Lc}{r}>0,INT({Sc}{r})>INT(1000000-SUMPRODUCT(MAX(({K}={key})*(1000000-{S}))))),{Lc}{r}/{Fc}{r}-1,"")')
        col=3+k; L=gcl(col)
        c=cp.cell(r,col,f'=IF(OR($A{r}="",{L}$3=""),"",IF({Lc}{r}=0,"",{Lc}{r}))'); c.number_format=GBP4
    c=cp.cell(r,7,f'=IF(COUNT(C{r}:F{r})=0,"",MIN(C{r}:F{r}))'); c.number_format=GBP4; c.font=B
    nm="".join(f'&IF(AND(G{r}<>"",{gcl(3+k)}{r}=G{r}),{gcl(3+k)}$3&" / ","")' for k in range(4))
    cp[f"AG{r}"]='=""'+nm; cp[f"AG{r}"].font=SMALL
    cp.cell(r,8,f'=IF(G{r}="","",LEFT(AG{r},LEN(AG{r})-3))')
    c=cp.cell(r,9,f'=IF(G{r}="","",INT(INDEX(Q{r}:T{r},MATCH(G{r},C{r}:F{r},0))))'); c.number_format="dd/mm/yyyy"
    c=cp.cell(r,10,f'=IF(COUNT(AC{r}:AF{r})=0,"",AVERAGE(AC{r}:AF{r}))'); c.number_format=PCT
    c=cp.cell(r,11,f'=IF(G{r}="","",G{r}*(1+N($I$1)))'); c.number_format=GBP4; c.font=B
cp.conditional_formatting.add(f"C4:F{NI+3}",FormulaRule(formula=['AND(C4<>"",C4=$G4)'],fill=CHEAP))
cp.conditional_formatting.add(f"C4:F{NI+3}",FormulaRule(formula=['AND(C4<>"",N($K$1)>0,TODAY()-INT(INDEX($Q4:$T4,COLUMN()-2))>$K$1)'],fill=OLD,font=Font(italic=True,color="808080")))
cp.conditional_formatting.add(f"I4:I{NI+3}",FormulaRule(formula=['AND(I4<>"",N($K$1)>0,TODAY()-I4>$K$1)'],fill=PINK))
cp["A2"]="CHECKS"; cp["A2"].font=B
chk=(f'IF(COUNTIF(\'Price log\'!F2:F{LAST},"OK")<COUNTIF(\'Price log\'!F2:F{LAST},"?*"),COUNTIF(\'Price log\'!F2:F{LAST},"?*")-COUNTIF(\'Price log\'!F2:F{LAST},"OK")&" Price log row(s) left out — see column F. ","")'
     f'&IF(COUNTIF(Lists!B2:B5,"DUPLICATE")+COUNTIF(Lists!E2:E{NI+1},"DUPLICATE")>0,"Duplicate name on the Lists tab. ","")'
     f'&IF(COUNTA(\'Price log\'!A{LAST+1}:D{LAST+5000})>0,"Rows below row {LAST} of the Price log are ignored. ","")')
cp["B2"]=f'=IF({chk}="","All OK",{chk})'; cp["B2"].font=B; cp.merge_cells("B2:K2"); cp["B2"].alignment=Alignment(wrap_text=True,vertical="top")
cp.conditional_formatting.add("B2",FormulaRule(formula=['$B$2<>"All OK"'],fill=PINK))
cp["H1"]="Buffer for price rises (for 'Price for quotes')"; c=cp["I1"]; c.value=0.05; c.font=BLUE; c.fill=YEL; c.number_format='0%'; c.border=BOX
cp["J1"]="Grey prices older than (days)"; c=cp["K1"]; c.value=90; c.font=BLUE; c.fill=YEL; c.number_format='0'; c.border=BOX
for a in ("H1","J1"): cp[a].font=Font(name=F,size=9); cp[a].alignment=Alignment(wrap_text=True,horizontal="right",vertical="center")
cp.row_dimensions[1].height=30
from openpyxl.styles.differential import DifferentialStyle
cp.conditional_formatting.add(f"A4:K{NI+3}",FormulaRule(formula=['$A4<>""'],border=BOX))
d=DataValidation(type="decimal",operator="between",formula1="0",formula2="1",allow_blank=True); dvset(cp,d,"I1","Buffer between 0% and 100% (type 5% or 0.05).")
d=DataValidation(type="whole",operator="between",formula1="0",formula2="3650",allow_blank=True); dvset(cp,d,"K1","Days, 0 to 3650.")
cp.freeze_panes="C4"; cp.print_area=f"A1:K{NI+3}"
for ws in wb.worksheets: ws.sheet_view.showGridLines=False
# --- print set-up: every sheet prints one page wide (A4; landscape when the sheet is wide) ---
for _ws in wb.worksheets:
    _tw = sum((_ws.column_dimensions[gcl(i)].width or 8.43) for i in range(1, min(_ws.max_column,11) + 1))
    _ws.page_setup.orientation = "landscape" if _tw > 95 else "portrait"
    _ws.page_setup.paperSize = _ws.PAPERSIZE_A4
    _ws.sheet_properties.pageSetUpPr.fitToPage = True
    _ws.page_setup.fitToWidth = 1
    _ws.page_setup.fitToHeight = 0
cp.page_setup.fitToHeight = 1; hw.page_setup.fitToHeight = 1
wb.save(OUT); print("saved")
