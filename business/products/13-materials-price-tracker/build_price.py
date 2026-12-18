from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
import datetime
import os
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)), "Roofing-Materials-Price-Tracker.xlsx")
F="Arial"; BLUE=Font(name=F,color="0000FF"); BLK=Font(name=F); B=Font(name=F,bold=True); H1=Font(name=F,bold=True,size=16)
WH=Font(name=F,bold=True,color="FFFFFF"); YEL=PatternFill("solid",fgColor="FFF2CC"); HDR=PatternFill("solid",fgColor="7A4F1D"); GREY=PatternFill("solid",fgColor="F2F2F2"); GRN=Font(name=F,color="008000")
CHEAP=PatternFill("solid",fgColor="D9EAD3")
thin=Side(style="thin",color="BFBFBF"); BOX=Border(left=thin,right=thin,top=thin,bottom=thin)
GBP='£#,##0.00;(£#,##0.00);-'; PCT='+0.0%;-0.0%;-'; NH=1000; NI=60
wb=Workbook()
hw=wb.active; hw.title="How to use"; hw.column_dimensions["A"].width=105
for i,(t,f) in enumerate([("Roofing Materials Price Tracker — compare merchants, track price rises",H1),("",BLK),
("Prices go up between quoting and buying. Log prices from receipts and merchant quotes; the tracker shows the latest price at each merchant, the cheapest, and how much each item has gone up.",BLK),("",BLK),
("1. Lists tab: your merchants (up to 4) and the items you buy (with the unit, e.g. per length, per roll, per 1,000).",BLK),
("2. Price log tab: one row each time you see a price — date, merchant, item, price (ex VAT). Takes 10 seconds per receipt line.",BLK),
("3. Compare tab: latest price per merchant (cheapest in green), the change since the first price you logged, and the price to use in your quotes.",BLK),("",BLK),
("Tip: put the 'Price for quotes' into your quote calculators' Prices tab each month.",BLK),
("Colour key: yellow cells with blue text = you type. Opens with EXAMPLE merchants and prices — replace them.",BLK)],1):
    c=hw.cell(i,1,t); c.font=f; c.alignment=Alignment(wrap_text=True)
ls=wb.create_sheet("Lists"); ls.column_dimensions["A"].width=30; ls.column_dimensions["C"].width=44; ls.column_dimensions["D"].width=16
ls["A1"]="Merchants"; ls["A1"].font=B; ls["C1"]="Items"; ls["C1"].font=B; ls["D1"]="Unit"; ls["D1"].font=B
for i,mname in enumerate(["Merchant A (EXAMPLE)","Merchant B (EXAMPLE)","Merchant C (EXAMPLE)",""],2):
    c=ls.cell(i,1,mname or None); c.font=BLUE; c.fill=YEL; c.border=BOX
items=[("Concrete interlocking tile","each"),("Plain tile","per 1,000"),("Breathable membrane 1m×50m","per roll"),("Treated batten 25×50 4.8m","per length"),
("Dry ridge kit","per 6 m"),("Lead code 4","per kg"),("EPDM membrane","per m²"),("OSB3 18mm 2440×1220","per board"),("uPVC fascia 5m","per length"),("Gutter 4m","per length")]
for i in range(2,2+NI):
    e=items[i-2] if i-2<len(items) else (None,None)
    for j,v in ((3,e[0]),(4,e[1])):
        c=ls.cell(i,j,v); c.font=BLUE; c.fill=YEL; c.border=BOX
pl=wb.create_sheet("Price log",1)
for col,w in zip("ABCDEF",[12,26,40,14,26,6]): pl.column_dimensions[col].width=w
for j,h in enumerate(["Date","Merchant","Item","Price ex VAT (£)","Notes (receipt / quote ref)"],1):
    c=pl.cell(1,j,h); c.font=WH; c.fill=HDR; c.border=BOX
pl.freeze_panes="A2"
log=[(datetime.date(2026,6,3),"Merchant A (EXAMPLE)","Concrete interlocking tile",1.12),(datetime.date(2026,6,3),"Merchant B (EXAMPLE)","Concrete interlocking tile",1.18),
(datetime.date(2026,11,20),"Merchant A (EXAMPLE)","Concrete interlocking tile",1.21),(datetime.date(2026,11,22),"Merchant C (EXAMPLE)","Concrete interlocking tile",1.16),
(datetime.date(2026,6,10),"Merchant A (EXAMPLE)","Breathable membrane 1m×50m",68),(datetime.date(2026,12,1),"Merchant A (EXAMPLE)","Breathable membrane 1m×50m",74),
(datetime.date(2026,12,1),"Merchant B (EXAMPLE)","Breathable membrane 1m×50m",71.5),(datetime.date(2026,9,5),"Merchant B (EXAMPLE)","Lead code 4",3.10)]
for r in range(2,NH+2):
    e=log[r-2] if r-2<len(log) else (None,)*4
    for j in range(1,6):
        c=pl.cell(r,j,e[j-1] if j<=4 else None); c.font=BLUE; c.fill=YEL; c.border=BOX
    pl.cell(r,1).number_format="dd/mm/yyyy"; pl.cell(r,4).number_format=GBP
dvm=DataValidation(type="list",formula1="=Lists!$A$2:$A$5"); pl.add_data_validation(dvm); dvm.add(f"B2:B{NH+1}")
dvi=DataValidation(type="list",formula1=f"=Lists!$C$2:$C${NI+1}"); pl.add_data_validation(dvi); dvi.add(f"C2:C{NH+1}")
cp=wb.create_sheet("Compare",1)
for col,w in zip("ABCDEFGHIJK",[34,12,13,13,13,13,13,22,13,13,13]): cp.column_dimensions[col].width=w
cp["A1"]="Latest prices by merchant"; cp["A1"].font=H1
hd=["Item","Unit"]+[f'=IF(Lists!A{2+k}="","",Lists!A{2+k})' for k in range(4)]+["Cheapest (£)","Cheapest at","First price (£)","Latest price (£)","Change"]
for j,h in enumerate(hd,1):
    c=cp.cell(3,j,h); c.font=WH; c.fill=HDR; c.border=BOX; c.alignment=Alignment(wrap_text=True)
cp.row_dimensions[3].height=32
D=f"'Price log'!$A$2:$A${NH+1}"; Mr=f"'Price log'!$B$2:$B${NH+1}"; I=f"'Price log'!$C$2:$C${NH+1}"; P=f"'Price log'!$D$2:$D${NH+1}"
for i in range(NI):
    r=4+i
    cp.cell(r,1,f'=IF(Lists!C{2+i}="","",Lists!C{2+i})').font=GRN
    cp.cell(r,2,f'=IF(Lists!D{2+i}="","",Lists!D{2+i})').font=GRN
    for k in range(4):
        col=3+k; L=cp.cell(3,col).column_letter
        f=(f'=IF(OR($A{r}="",{L}$3=""),"",IF(COUNTIFS({I},$A{r},{Mr},{L}$3)=0,"",'
           f'SUMIFS({P},{I},$A{r},{Mr},{L}$3,{D},_xlfn.MAXIFS({D},{I},$A{r},{Mr},{L}$3))/COUNTIFS({I},$A{r},{Mr},{L}$3,{D},_xlfn.MAXIFS({D},{I},$A{r},{Mr},{L}$3))))')
        c=cp.cell(r,col,f); c.number_format=GBP; c.border=BOX
    c=cp.cell(r,7,f'=IF(COUNT(C{r}:F{r})=0,"",MIN(C{r}:F{r}))'); c.number_format=GBP; c.border=BOX; c.font=B
    cp.cell(r,8,f'=IF(G{r}="","",INDEX($C$3:$F$3,MATCH(G{r},C{r}:F{r},0)))').border=BOX
    c=cp.cell(r,9,f'=IF(OR($A{r}="",COUNTIFS({I},$A{r})=0),"",SUMIFS({P},{I},$A{r},{D},_xlfn.MINIFS({D},{I},$A{r}))/COUNTIFS({I},$A{r},{D},_xlfn.MINIFS({D},{I},$A{r})))'); c.number_format=GBP; c.border=BOX
    c=cp.cell(r,10,f'=IF(OR($A{r}="",COUNTIFS({I},$A{r})=0),"",SUMIFS({P},{I},$A{r},{D},_xlfn.MAXIFS({D},{I},$A{r}))/COUNTIFS({I},$A{r},{D},_xlfn.MAXIFS({D},{I},$A{r})))'); c.number_format=GBP; c.border=BOX
    c=cp.cell(r,11,f'=IF(OR(I{r}="",N(I{r})=0),"",J{r}/I{r}-1)'); c.number_format=PCT; c.border=BOX
cp.conditional_formatting.add(f"C4:F{NI+3}",FormulaRule(formula=['AND(C4<>"",C4=$G4)'],fill=CHEAP))
cp["A66"]="'First' and 'Latest' use any merchant (first and last date logged). Change = latest ÷ first − 1. Prices ex VAT."; cp["A66"].font=Font(name=F,size=9,italic=True)
cp["A68"]="Price for quotes (cheapest latest price + your buffer)"; cp["A68"].font=B
cp["A69"]="Buffer for price rises before you buy"; c=cp["B69"]; c.value=0.05; c.font=BLUE; c.fill=YEL; c.number_format='0%'; c.border=BOX
cp["A70"]="Use: Cheapest (£) × (1 + buffer) — shown in column L"; cp["A70"].font=Font(name=F,size=9,italic=True)
cp["L3"]="Price for quotes (£)"; cp["L3"].font=WH; cp["L3"].fill=HDR; cp["L3"].alignment=Alignment(wrap_text=True); cp.column_dimensions["L"].width=13
for i in range(NI):
    r=4+i; c=cp.cell(r,12,f'=IF(G{r}="","",ROUND(G{r}*(1+$B$69),2))'); c.number_format=GBP; c.border=BOX; c.font=B
cp.freeze_panes="C4"
for ws in wb.worksheets: ws.sheet_view.showGridLines=False
# --- print set-up: every sheet prints one page wide (A4; landscape when the sheet is wide) ---
from openpyxl.utils import get_column_letter as _gcl
for _ws in wb.worksheets:
    _tw = sum((_ws.column_dimensions[_gcl(i)].width or 8.43) for i in range(1, _ws.max_column + 1))
    _ws.page_setup.orientation = "landscape" if _tw > 95 else "portrait"
    _ws.page_setup.paperSize = _ws.PAPERSIZE_A4
    _ws.sheet_properties.pageSetUpPr.fitToPage = True
    _ws.page_setup.fitToWidth = 1
    _ws.page_setup.fitToHeight = 0
wb.save(OUT); print("saved")
