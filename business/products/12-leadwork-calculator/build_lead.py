from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.comments import Comment
import os
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)), "UK-Leadwork-Calculator-Chimney-Flashings.xlsx")
F="Arial"; BLUE=Font(name=F,color="0000FF"); BLK=Font(name=F); B=Font(name=F,bold=True); H1=Font(name=F,bold=True,size=16); H2=Font(name=F,bold=True,size=12,color="FFFFFF"); GRN=Font(name=F,color="008000")
YEL=PatternFill("solid",fgColor="FFF2CC"); HDR=PatternFill("solid",fgColor="4A4A4A"); GREY=PatternFill("solid",fgColor="F2F2F2")
thin=Side(style="thin",color="BFBFBF"); BOX=Border(left=thin,right=thin,top=thin,bottom=thin)
GBP='£#,##0.00;(£#,##0.00);-'; M='0.00'; PCT='0.0%'; N0='#,##0;(#,##0);-'; KG='#,##0.0 "kg"'
wb=Workbook()
def head(ws,r,t,cols):
    for c in range(1,cols+1): ws.cell(r,c).fill=HDR
    ws.cell(r,1,t).font=H2
def inp(c,v,fm=None):
    c.value=v; c.font=BLUE; c.fill=YEL; c.border=BOX
    if fm: c.number_format=fm
def fx(c,v,fm=None,font=BLK):
    c.value=v; c.font=font; c.border=BOX
    if fm: c.number_format=fm
hw=wb.active; hw.title="How to use"; hw.column_dimensions["A"].width=110
for i,(t,f) in enumerate([("UK Leadwork Calculator — chimney flashings, aprons, back gutters, soakers & any lead piece",H1),("",BLK),
("Work out lead weight and cost for every piece, how many rolls of each width and code to order, and a quote.",BLK),("",BLK),
("1. Lead data tab: thickness per code (BS EN 12588) and your roll prices. Weight = area × thickness × 11.34 kg/m² per mm.",BLK),
("2. Chimney helper tab: enter the chimney size and slope — it suggests the standard pieces (front apron, back gutter, step & cover flashings, soakers). The suggested widths and codes are TYPICAL starting points — change them to suit the job and follow the Lead Sheet Training Academy (LSTA) / Rolled Lead Sheet guidance, including maximum piece lengths and fixing.",BLK),
("3. Pieces tab: the chimney pieces appear automatically; add any other pieces (valleys, abutments, dormers, bay roofs) in the extra rows.",BLK),
("4. Order & Quote tab: rolls to order by width and code, materials cost, labour, and a customer quote.",BLK),("",BLK),
("Lead is heavy and toxic: follow safe handling (gloves, washing hands, no eating on the job) and your merchant's guidance. Estimating aid only.",BLK),
("Colour key: yellow cells with blue text = you type. Opens with an EXAMPLE chimney and example prices.",BLK)],1):
    c=hw.cell(i,1,t); c.font=f; c.alignment=Alignment(wrap_text=True)
ld=wb.create_sheet("Lead data")
for col,w in zip("ABCDE",[12,16,18,18,40]): ld.column_dimensions[col].width=w
ld["A1"]="Lead sheet data"; ld["A1"].font=H1
for j,h in enumerate(["Code","Thickness (mm)","Weight (kg per m²)","Price per kg (£)","Notes"],1):
    c=ld.cell(3,j,h); c.font=B; c.fill=GREY; c.border=BOX
codes=[(3,1.32),(4,1.80),(5,2.24),(6,2.65),(7,3.15),(8,3.55)]
for i,(c_,t) in enumerate(codes,4):
    fx(ld.cell(i,1),c_,'0'); inp(ld.cell(i,2),t,'0.00'); fx(ld.cell(i,3),f"=B{i}*11.34",'0.00'); inp(ld.cell(i,4),3.2,GBP)
ld["E4"]="Thicknesses per BS EN 12588. Price per kg: EXAMPLE — use your merchant's price."
ld["A11"]="Roll length (m)"; inp(ld["B11"],3,M); ld["C11"]="Rolls are commonly sold in 3 m and 6 m lengths — set yours."
ld["A12"]="Waste allowance"; inp(ld["B12"],0.10,PCT)
ld["A14"]="Standard roll widths you buy (mm)"; ld["A14"].font=B
for i,w in enumerate([150,240,300,390,450,600],15): inp(ld.cell(i,1),w,'0')
ch=wb.create_sheet("Chimney helper",1)
for col,w in zip("ABCD",[48,14,14,40]): ch.column_dimensions[col].width=w
ch["A1"]="Chimney helper (one chimney on a pitched roof)"; ch["A1"].font=H1
ins=[("Chimney width across the slope (m)",0.9,M),("Chimney side length along the slope (m)",0.75,M),("Include soakers? (Yes for plain tiles / slate)","No",None),("Tile / slate gauge (mm) — for soaker count",100,'0'),("Number of chimneys like this",1,'0')]
for i,(k,v,f) in enumerate(ins,3):
    ch.cell(i,1,k).font=BLK; inp(ch.cell(i,2),v,f)
dv=DataValidation(type="list",formula1='"Yes,No"'); ch.add_data_validation(dv); dv.add("B5")
ch["A9"]="Suggested pieces (TYPICAL widths & codes — edit to suit)"; ch["A9"].font=B
for j,h in enumerate(["Piece","Code","Width (mm)","Length rule"],1):
    c=ch.cell(10,j,h); c.font=B; c.fill=GREY; c.border=BOX
sugg=[("Front apron",4,300,"chimney width + 150 mm each side"),("Back gutter",4,450,"chimney width + 150 mm each side"),
("Back gutter cover flashing",4,150,"chimney width + 150 mm each side"),("Step flashing (both sides)",4,240,"side length + 100 mm, × 2 sides"),
("Soakers (both sides)",3,150,"one per course: (side length ÷ gauge, rounded up) + 1, × 2 sides; soaker length is set below")]
for i,(n,c_,w,rule) in enumerate(sugg,11):
    fx(ch.cell(i,1),n); inp(ch.cell(i,2),c_,'0'); inp(ch.cell(i,3),w,'0'); ch.cell(i,4,rule).font=Font(name=F,size=9,italic=True)
ch["A17"]="Soaker length each (mm) — e.g. gauge + lap + upstand allowance"; inp(ch["B17"],"=B6+175",'0')
ch["B17"].comment=Comment("Starting point only: check the soaker size for your tile/slate (often gauge + lap + 25 mm).","Calculator")
pc=wb.create_sheet("Pieces",2)
for col,w in zip("ABCDEFGH",[34,8,11,11,8,12,12,12]): pc.column_dimensions[col].width=w
pc["A1"]="Lead pieces"; pc["A1"].font=H1
for j,h in enumerate(["Piece","Code","Width (mm)","Length each (m)","Qty","Area (m²)","Weight (kg)","Cost (£)"],1):
    c=pc.cell(3,j,h); c.font=WH if False else B; c.fill=GREY; c.border=BOX; c.alignment=Alignment(wrap_text=True)
CH="'Chimney helper'"
auto=[("=\"Front apron\"",f"={CH}!B11",f"={CH}!C11",f"={CH}!B3+0.3",f"={CH}!B7"),
("=\"Back gutter\"",f"={CH}!B12",f"={CH}!C12",f"={CH}!B3+0.3",f"={CH}!B7"),
("=\"Back gutter cover flashing\"",f"={CH}!B13",f"={CH}!C13",f"={CH}!B3+0.3",f"={CH}!B7"),
("=\"Step flashing (per side)\"",f"={CH}!B14",f"={CH}!C14",f"={CH}!B4+0.1",f"=2*{CH}!B7"),
("=\"Soakers\"",f"={CH}!B15",f"={CH}!C15",f"={CH}!B17/1000",f'=IF({CH}!B5="Yes",2*(ROUNDUP({CH}!B4*1000/{CH}!B6,0)+1)*{CH}!B7,0)')]
for i,row in enumerate(auto,4):
    for j,v in enumerate(row,1): fx(pc.cell(i,j),v,[None,'0','0',M,'0'][j-1],GRN)
for r in range(9,21):
    for j,f in zip(range(1,6),[None,'0','0',M,'0']): inp(pc.cell(r,j),None,f)
inp(pc["A9"],"Abutment flashing (EXAMPLE extra)"); inp(pc["B9"],4,'0'); inp(pc["C9"],150,'0'); inp(pc["D9"],1.5,M); inp(pc["E9"],2,'0')
for r in range(4,21):
    fx(pc.cell(r,6),f'=IF(OR(C{r}="",D{r}="",E{r}=""),0,C{r}/1000*D{r}*E{r})','0.000')
    fx(pc.cell(r,7),f"=F{r}*IFERROR(INDEX('Lead data'!$C$4:$C$9,MATCH(B{r},'Lead data'!$A$4:$A$9,0)),0)",'0.0')
    fx(pc.cell(r,8),f"=G{r}*IFERROR(INDEX('Lead data'!$D$4:$D$9,MATCH(B{r},'Lead data'!$A$4:$A$9,0)),0)",GBP)
pc["A21"]="Totals"; pc["A21"].font=B
fx(pc["F21"],"=SUM(F4:F20)",'0.000',B); fx(pc["G21"],"=SUM(G4:G20)",'0.0',B); fx(pc["H21"],"=SUM(H4:H20)",GBP,B)
pc["A22"]="Rows 4–8 come from the Chimney helper (green). Add extra pieces in rows 9–20. Check maximum piece lengths for each code and use (LSTA guidance) — long runs need splitting with laps."
pc["A22"].font=Font(name=F,size=9,italic=True)
oq=wb.create_sheet("Order & Quote")
for col,w in zip("ABCDEF",[34,12,14,14,14,16]): oq.column_dimensions[col].width=w
oq["A1"]="Rolls to order"; oq["A1"].font=H1
for j,h in enumerate(["Width (mm)","Code","Total length (m)","+ waste (m)","Rolls to order"],1):
    c=oq.cell(3,j,h); c.font=B; c.fill=GREY; c.border=BOX
r=4
PB="Pieces!$B$4:$B$20"; PC="Pieces!$C$4:$C$20"; PD="Pieces!$D$4:$D$20"; PE="Pieces!$E$4:$E$20"
for code in (3,4,5,6,7,8):
    for wi in range(6):
        fx(oq.cell(r,1),f"='Lead data'!A{15+wi}",'0',GRN); fx(oq.cell(r,2),code,'0')
        fx(oq.cell(r,3),f"=SUMPRODUCT(({PB}=B{r})*({PC}=A{r})*{PD}*{PE})",M)
        fx(oq.cell(r,4),f"=C{r}*(1+'Lead data'!$B$12)",M)
        fx(oq.cell(r,5),f"=IF(D{r}=0,0,ROUNDUP(D{r}/'Lead data'!$B$11,0))",N0)
        r+=1
end=r-1
oq.cell(r,1,"Pieces with a width not in your standard list (metres) — cut from a wider roll:").font=Font(name=F,size=9,italic=True)
fx(oq.cell(r,5),f"=SUMPRODUCT({PD},{PE})-SUM(C4:C{end})",M); un=r
r+=2
oq.cell(r,1,"Costs").font=B; r+=1
lab=[("Lead (from Pieces, by weight)","=Pieces!H21"),("Lead clips, wedges, sealant & sundries (£)",None),("Labour: days",None),("Labour: day rate per person (£)",None),("Crew size",None),("Access: scaffold / tower (£)",None),("Markup on cost",None),("Charge VAT? (Yes/No)",None),("VAT rate",None)]
defaults=[None,25,1,180,2,450,0.25,"No",0.20]; fmts=[GBP,GBP,'0.0',GBP,'0',GBP,PCT,None,PCT]
rows={}
for (k,f),dv_,fm in zip(lab,defaults,fmts):
    oq.cell(r,1,k).font=BLK
    if f: fx(oq.cell(r,6),f,fm,GRN)
    else: inp(oq.cell(r,6),dv_,fm)
    rows[k]=r; r+=1
dvv=DataValidation(type="list",formula1='"Yes,No"'); oq.add_data_validation(dvv); dvv.add(f"F{rows['Charge VAT? (Yes/No)']}")
R=lambda k: f"F{rows[k]}"
oq.cell(r,1,"Labour (£)").font=BLK; fx(oq.cell(r,6),f"={R('Labour: days')}*{R('Labour: day rate per person (£)')}*{R('Crew size')}",GBP); labr=r; r+=1
oq.cell(r,1,"Total cost to you (£)").font=B; fx(oq.cell(r,6),f"={R('Lead (from Pieces, by weight)')}+{R('Lead clips, wedges, sealant & sundries (£)')}+F{labr}+{R('Access: scaffold / tower (£)')}",GBP,B); tc=r; r+=1
oq.cell(r,1,"Price to customer ex VAT (£)").font=B; fx(oq.cell(r,6),f"=F{tc}*(1+{R('Markup on cost')})",GBP,B); pr_=r; r+=1
oq.cell(r,1,"VAT (£)").font=BLK; fx(oq.cell(r,6),f'=IF({R("Charge VAT? (Yes/No)")}="Yes",F{pr_}*{R("VAT rate")},0)',GBP); vr=r; r+=1
oq.cell(r,1,"TOTAL (£)").font=Font(name=F,bold=True,size=13); fx(oq.cell(r,6),f"=F{pr_}+F{vr}",GBP,Font(name=F,bold=True,size=13)); tot=r; r+=1
oq.cell(r,1,"Your profit (£)").font=BLK; fx(oq.cell(r,6),f"=F{pr_}-F{tc}",GBP); r+=2
oq.cell(r,1,"Quote wording:").font=B; r+=1
c=oq.cell(r,1,f'="Supply and fit new code "&\'Chimney helper\'!B11&" lead flashings to "&\'Chimney helper\'!B7&" chimney(s) — front apron, back gutter with cover flashing, step flashings"&IF(\'Chimney helper\'!B5="Yes"," and soakers","")&" — dressed and fixed with lead clips/wedges and sealed. Price: £"&TEXT(F{tot},"#,##0.00")&IF({R("Charge VAT? (Yes/No)")}="Yes"," inc. VAT."," (not VAT registered).")')
c.font=BLK; c.alignment=Alignment(wrap_text=True,vertical="top"); oq.merge_cells(start_row=r,start_column=1,end_row=r,end_column=6); oq.row_dimensions[r].height=60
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
wb.save(OUT); print("saved",end,un,tc,tot)
