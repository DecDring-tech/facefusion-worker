from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
from openpyxl.comments import Comment
from datetime import datetime
import os
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)), "UK-Leadwork-Calculator-Chimney-Flashings.xlsx")
F="Arial"; BLUE=Font(name=F,color="0000FF"); BLK=Font(name=F); B=Font(name=F,bold=True); H1=Font(name=F,bold=True,size=16); H2=Font(name=F,bold=True,size=12,color="FFFFFF"); GRN=Font(name=F,color="008000")
RED=Font(name=F,bold=True,color="C00000"); SMALL=Font(name=F,size=8,italic=True,color="808080")
YEL=PatternFill("solid",fgColor="FFF2CC"); HDR=PatternFill("solid",fgColor="4A4A4A"); GREY=PatternFill("solid",fgColor="F2F2F2"); PINK=PatternFill("solid",fgColor="F8CBAD")
thin=Side(style="thin",color="BFBFBF"); BOX=Border(left=thin,right=thin,top=thin,bottom=thin)
GBP='£#,##0.00;(£#,##0.00);-'; M='0.00'; PCT='0.0%'; N0='#,##0;(#,##0);-'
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
def dv(ws,kind,rng,lo=None,hi=None,msg="",lst=None):
    if lst: d=DataValidation(type="list",formula1=lst,allow_blank=True)
    else: d=DataValidation(type=kind,operator="between",formula1=str(lo),formula2=str(hi),allow_blank=True)
    d.showErrorMessage=True; d.errorTitle="Check this entry"; d.error=msg
    ws.add_data_validation(d); d.add(rng)
def pinkif(ws,cell,ok='"All OK"'):
    ws.conditional_formatting.add(cell,FormulaRule(formula=[f'${cell[0]}${cell[1:]}<>{ok}'],fill=PINK))

# ---------------- How to use ----------------
hw=wb.active; hw.title="How to use"; hw.column_dimensions["A"].width=110
lines=[("UK Leadwork Calculator — chimney flashings, aprons, back gutters, soakers & any lead piece",H1),("",BLK),
("Works out lead weight and cost for every piece, an estimate of the rolls of each width and code to order, and a customer quote.",BLK),("",BLK),
("1. Lead data tab: thickness per code (BS EN 12588), your merchant's price per kg, roll length, waste and the roll widths you buy.",BLK),
("2. Chimney helper tab: enter the chimney width and side length (in METRES), tile/slate gauge and head lap — it suggests the usual pieces. The widths and codes are TYPICAL starting points — change them to suit the job and follow the lead manufacturer's / Lead Sheet Training Academy (LSTA) guidance on piece sizes, maximum lengths, laps and fixing.",BLK),
("3. Pieces tab: the chimney pieces appear automatically; add any other pieces (valleys, abutments, dormers, bays) in the extra rows. Column K checks every row: unknown code, text in a number cell, mm typed instead of metres, widths you don't stock, and pieces longer than your maximum piece length (often 1.5 m — long runs must be split with laps).",BLK),
("4. Order & Quote tab: rolls to order (each piece must fit in a roll, so this can be more than total metres ÷ roll length), lead cost, labour, markup and profit. The CHECKS box at the top must say \"All OK\".",BLK),
("5. Quote tab: your details and the customer's, then print the quote (print area set; your costs and profit are not on it).",BLK),("",BLK),
("Lead cost: choose whether to charge the customer for the ROLLS you buy (your real cash cost) or the PIECES used plus waste (if you keep and reuse offcuts).",BLK),
("Prices are ex-VAT. Only charge VAT if you are VAT registered (threshold £90,000 — gov.uk). Type Yes or No.",BLK),("",BLK),
("Lead is a hazardous material: see HSE guidance on working with lead (Control of Lead at Work Regulations 2002) and the lead manufacturer's / LSTA handling guidance. Rolls are heavy — plan manual handling. Working at height: see HSE guidance.",RED),
("Homeowner customers: if the job is agreed in their home, or by phone or email, they usually have a 14-day right to cancel (Consumer Contracts Regulations 2013), and you must give them the cancellation information and a cancellation form. This calculator does NOT include that wording — get it from your trade body or the model form on legislation.gov.uk.",RED),
("Estimating aid only. You are responsible for checking sizes, quantities, prices and the quote before you order or send it.",RED),("",BLK),
("Colour key: yellow cells with blue text = you type. The rest is calculated. Grey helper columns — leave alone. Opens with an EXAMPLE chimney and example prices.",BLK)]
for i,(t,f) in enumerate(lines,1):
    c=hw.cell(i,1,t); c.font=f; c.alignment=Alignment(wrap_text=True)

# ---------------- Chimney helper ----------------
ch=wb.create_sheet("Chimney helper")
for col,w in zip("ABCDE",[50,14,14,40,8]): ch.column_dimensions[col].width=w
ch["A1"]="Chimney helper (one chimney on a pitched roof)"; ch["A1"].font=H1
ins=[("Chimney width across the slope (m)",0.9,M),("Chimney side length along the slope (m)",0.75,M),("Include soakers? (Yes for plain tiles / slate)","No",None),
("Tile / slate gauge (mm) — for soaker count and length",100,'0'),("Number of chimneys like this",1,'0'),("Head lap of the tiles / slates (mm) — for soaker length",65,'0')]
for i,(k,v,f) in enumerate(ins,3):
    ch.cell(i,1,k).font=BLK; inp(ch.cell(i,2),v,f)
dv(ch,None,"B5",lst='"Yes,No"',msg="Type Yes or No.")
dv(ch,"decimal","B3:B4",0.2,3,"Chimney size in METRES (e.g. 0.9), between 0.2 and 3.")
dv(ch,"whole","B6",50,400,"Gauge in mm (e.g. 100 for plain tiles), 50 to 400.")
dv(ch,"whole","B7",0,20,"Number of chimneys: 0 to 20.")
dv(ch,"whole","B8",0,200,"Head lap in mm, 0 to 200.")
ch["E5"]='=UPPER(LEFT(TRIM(B5),1))'; ch["E5"].font=SMALL
ch["A9"]="Suggested pieces (TYPICAL widths & codes — edit to suit)"; ch["A9"].font=B
for j,h in enumerate(["Piece","Code","Width (mm)","Typical length"],1):
    c=ch.cell(10,j,h); c.font=B; c.fill=GREY; c.border=BOX
sugg=[("Front apron",4,300,"chimney width + about 150 mm each side"),("Back gutter",5,450,"chimney width + about 150 mm each side"),
("Back gutter cover flashing",4,150,"chimney width + about 150 mm each side"),("Step flashing (both sides)",4,240,"side length + about 100 mm, × 2 sides"),
("Soakers (both sides)",3,180,"one per course: (side length ÷ gauge, rounded up) + 1, × 2 sides; length below")]
for i,(n,c_,w,rule) in enumerate(sugg,11):
    fx(ch.cell(i,1),n); inp(ch.cell(i,2),c_,'0'); inp(ch.cell(i,3),w,'0'); ch.cell(i,4,rule).font=Font(name=F,size=9,italic=True)
dv(ch,"whole","B11:B15",3,8,"Lead code: a whole number 3 to 8.")
dv(ch,"whole","C11:C15",50,1000,"Width in mm (e.g. 300), 50 to 1000.")
ch["A17"]="Soaker length each (mm) = gauge + lap + 25 mm"; ch.print_area="A1:D19"; inp(ch["B17"],"=B6+B8+25",'0')
ch["B17"].comment=Comment("Starting point: gauge + lap + 25 mm (e.g. 100 + 65 + 25 = 190 mm for plain tiles). Check for your tile/slate; you can type over this.","Calculator")
ch["A19"]="CHECKS"; ch["A19"].font=B
ch["B19"]=('=IF(AND(E5<>"Y",E5<>"N"),"Soakers: type Yes or No. ","")&IF(OR(NOT(ISNUMBER(B3)),NOT(ISNUMBER(B4)),N(B3)<=0,N(B4)<=0),"Enter chimney width and side length in metres. ","")'
           '&IF(OR(N(B3)>3,N(B4)>3),"Chimney over 3 m — mm typed? ","")&IF(AND(E5="Y",N(B6)<=0),"Soakers need a gauge. ","")')
ch["B19"]='=IF('+ch["B19"].value[1:]+'="","All OK",'+ch["B19"].value[1:]+')'
ch["B19"].font=B; ch.merge_cells("B19:D19"); ch["B19"].alignment=Alignment(wrap_text=True); pinkif(ch,"B19")

# ---------------- Pieces ----------------
pc=wb.create_sheet("Pieces")
for col,w in zip("ABCDEFGHIJKLMNOPQR",[34,8,11,11,8,10,11,11,9,9,30]+[7]*7): pc.column_dimensions[col].width=w
pc["A1"]="Lead pieces"; pc["A1"].font=H1
hdrs=["Piece","Code","Width (mm)","Length each (m)","Qty","Area (m²)","Weight (kg)","Cost (£, no waste)","Pieces per roll","Rolls used","Check"]
for j,h in enumerate(hdrs,1):
    c=pc.cell(3,j,h); c.font=B; c.fill=GREY; c.border=BOX; c.alignment=Alignment(wrap_text=True)
for j,h in enumerate(["code#","width#","length#","qty#","kg/m²","£/kg","off-list"],12):
    c=pc.cell(3,j,h); c.font=SMALL; c.fill=GREY
pc.row_dimensions[3].height=30
CH="'Chimney helper'"; SOAK=f'{CH}!$E$5="Y"'
auto=[("Front apron",f"={CH}!B11",f"={CH}!C11",f"={CH}!B3+0.3",f"={CH}!B7"),
("Back gutter",f"={CH}!B12",f"={CH}!C12",f"={CH}!B3+0.3",f"={CH}!B7"),
("Back gutter cover flashing",f"={CH}!B13",f"={CH}!C13",f"={CH}!B3+0.3",f"={CH}!B7"),
("Step flashing (per side)",f"={CH}!B14",f"={CH}!C14",f"={CH}!B4+0.1",f"=2*{CH}!B7"),
("Soakers",f"={CH}!B15",f"={CH}!C15",f"=N({CH}!B17)/1000",f'=IF(AND({SOAK},N({CH}!B6)>0),2*(ROUNDUP(N({CH}!B4)*1000/{CH}!B6,0)+1)*N({CH}!B7),0)')]
for i,row in enumerate(auto,4):
    for j,v in enumerate(row,1): fx(pc.cell(i,j),v,[None,'0','0',M,'0'][j-1],GRN)
for r in range(9,21):
    for j,f in zip(range(1,6),[None,'0','0',M,'0']): inp(pc.cell(r,j),None,f)
inp(pc["A9"],"Abutment flashing (EXAMPLE extra)"); inp(pc["B9"],4,'0'); inp(pc["C9"],150,'0'); inp(pc["D9"],1.5,M); inp(pc["E9"],2,'0')
dv(pc,"whole","B9:B20",3,8,"Lead code: a whole number 3 to 8.")
dv(pc,"whole","C9:C20",50,1000,"Width in mm (e.g. 150), 50 to 1000.")
dv(pc,"decimal","D9:D20",0.05,6,"Length of EACH piece in METRES (e.g. 1.5), 0.05 to 6.")
dv(pc,"whole","E9:E20",0,500,"Quantity: a whole number.")
LD="'Lead data'"; RL=f"N({LD}!$B$11)"; MAXP=f"N({LD}!$B$13)"; WID=f"{LD}!$A$15:$A$22"
for r in range(4,21):
    g=lambda c,f: fx(pc.cell(r,c),f,None,SMALL)
    g(12,f"=IF(ISNUMBER(B{r}),B{r},-1)"); g(13,f"=IF(ISNUMBER(C{r}),MAX(0,C{r}),0)"); g(14,f"=IF(ISNUMBER(D{r}),MAX(0,D{r}),0)"); g(15,f"=IF(ISNUMBER(E{r}),MAX(0,E{r}),0)")
    g(16,f"=IFERROR(SUMPRODUCT(({LD}!$A$4:$A$9=L{r})*{LD}!$C$4:$C$9),0)"); g(17,f"=IFERROR(SUMPRODUCT(({LD}!$A$4:$A$9=L{r})*{LD}!$D$4:$D$9),0)")
    g(18,f"=IF(AND(O{r}>0,COUNTIF({WID},M{r})=0),1,0)")
    fx(pc.cell(r,6),f"=M{r}/1000*N{r}*O{r}",'0.000')
    fx(pc.cell(r,7),f"=F{r}*P{r}",'0.0')
    fx(pc.cell(r,8),f"=G{r}*Q{r}",GBP)
    fx(pc.cell(r,9),f"=IF(AND(N{r}>0,{RL}>0),INT({RL}/N{r}+1E-9),0)",'0')
    fx(pc.cell(r,10),f"=IF(I{r}>0,O{r}/I{r},0)",'0.00')
    k=(f'=IF(COUNTA(B{r}:E{r})=0,"",IF(SUMPRODUCT(--ISTEXT(B{r}:E{r}))>0,"TEXT IN A NUMBER CELL",IF(COUNTIF(B{r}:E{r},"<0")>0,"NEGATIVE NUMBER",IF(O{r}=0,"",'
       f'IF(P{r}=0,"CODE NOT IN LEAD DATA",IF(OR(M{r}>1000,N{r}>10),"mm typed instead of m?",IF(OR(M{r}=0,N{r}=0),"WIDTH OR LENGTH MISSING",'
       f'IF(R{r}=1,"NOT A STOCK WIDTH — order separately",IF(N{r}>{RL},"LONGER THAN A ROLL",IF(AND({MAXP}>0,N{r}>{MAXP}),"OVER "&{MAXP}&" m — split with laps","OK"))))))))))')
    fx(pc.cell(r,11),k,None,B)
pc.conditional_formatting.add("K4:K20",FormulaRule(formula=['AND(K4<>"",K4<>"OK")'],fill=PINK))
pc["A21"]="Totals"; pc["A21"].font=B
fx(pc["F21"],"=SUM(F4:F20)",'0.000',B); fx(pc["G21"],"=SUM(G4:G20)",'0.0',B); fx(pc["H21"],"=SUM(H4:H20)",GBP,B)
pc["A22"]="Rows 4–8 come from the Chimney helper (green). Add extra pieces in rows 9–20. Lengths in metres, widths in mm."
pc["A22"].font=Font(name=F,size=9,italic=True)
pc.print_area="A1:K22"

# ---------------- Lead data ----------------
ld=wb.create_sheet("Lead data")
for col,w in zip("ABCDE",[16,16,18,18,50]): ld.column_dimensions[col].width=w
ld["A1"]="Lead sheet data"; ld["A1"].font=H1
for j,h in enumerate(["Code","Thickness (mm)","Weight (kg per m²)","Price per kg (£, ex VAT)","Notes"],1):
    c=ld.cell(3,j,h); c.font=B; c.fill=GREY; c.border=BOX
codes=[(3,1.32),(4,1.80),(5,2.24),(6,2.65),(7,3.15),(8,3.55)]
for i,(c_,t) in enumerate(codes,4):
    fx(ld.cell(i,1),c_,'0'); inp(ld.cell(i,2),t,'0.00'); fx(ld.cell(i,3),f"=N(B{i})*11.34",'0.00'); inp(ld.cell(i,4),3.2,GBP)
ld["E4"]="Thicknesses per BS EN 12588 (weight = thickness × 11.34 kg/m² per mm). Price per kg: EXAMPLE — use your merchant's price."
dv(ld,"decimal","B4:B9",0.5,5,"Thickness in mm, 0.5 to 5.")
dv(ld,"decimal","D4:D9",0,100,"Price per kg (£), a number.")
ld["A11"]="Roll length (m)"; inp(ld["B11"],3,M); ld["C11"]="Rolls are commonly sold in 3 m and 6 m lengths — set yours."
ld["A12"]="Waste allowance"; inp(ld["B12"],0.10,PCT)
ld["A13"]="Max piece length (m)"; inp(ld["B13"],1.5,M); ld["C13"]="Manufacturer fitting guides commonly say no flashing piece over 1.5 m — check the guidance for each use."
dv(ld,"decimal","B11",0.5,12,"Roll length in metres, 0.5 to 12.")
dv(ld,"decimal","B12",0,0.5,"Waste between 0% and 50% (type 10% or 0.1).")
dv(ld,"decimal","B13",0,6,"Maximum piece length in metres (0 = no check).")
ld["A14"]="Standard roll widths you buy (mm) — soakers are often bought pre-cut: if so, set their price per kg to match or add them as a sundry"; ld["A14"].font=B
for i,w in enumerate([150,180,240,300,390,450,540,600],15): inp(ld.cell(i,1),w,'0')
dv(ld,"whole","A15:A22",50,1000,"Roll width in mm, 50 to 1000.")
for i in range(15,23):
    fx(ld.cell(i,2),f'=IF(AND(A{i}<>"",COUNTIF($A$15:$A$22,A{i})>1),"DUPLICATE","")',None,RED); ld.cell(i,2).border=Border()

# ---------------- Order & Quote ----------------
oq=wb.create_sheet("Order & Quote")
for col,w in zip("ABCDEF",[44,12,14,14,14,16]): oq.column_dimensions[col].width=w
oq["A1"]="Rolls to order & costs"; oq["A1"].font=H1
for j,h in enumerate(["Width (mm)","Code","Total length (m)","+ waste (m)","Rolls to order","Cost of rolls (£)"],1):
    c=oq.cell(4,j,h); c.font=B; c.fill=GREY; c.border=BOX
r=5
PL="Pieces!$L$4:$L$20"; PM="Pieces!$M$4:$M$20"; PN="Pieces!$N$4:$N$20"; PO="Pieces!$O$4:$O$20"; PJ="Pieces!$J$4:$J$20"
for code in (3,4,5,6,7,8):
    for wi in range(8):
        fx(oq.cell(r,1),f"='Lead data'!A{15+wi}",'0',GRN); fx(oq.cell(r,2),code,'0')
        mt=f"({PL}=B{r})*({PM}=N(A{r}))"
        fx(oq.cell(r,3),f"=IF(N(A{r})=0,0,SUMPRODUCT({mt}*{PN}*{PO}))",M)
        fx(oq.cell(r,4),f"=C{r}*(1+N('Lead data'!$B$12))",M)
        fx(oq.cell(r,5),f"=IF(OR(C{r}=0,{RL}<=0),0,MAX(ROUNDUP(D{r}/{RL},0),ROUNDUP(SUMPRODUCT({mt}*{PJ})-1E-9,0)))",N0)
        fx(oq.cell(r,6),f"=E{r}*{RL}*N(A{r})/1000*IFERROR(SUMPRODUCT(('Lead data'!$A$4:$A$9=B{r})*'Lead data'!$C$4:$C$9*'Lead data'!$D$4:$D$9),0)",GBP)
        r+=1
end=r-1
oq.cell(r,1,"Pieces not on a stock width — order these separately (m; cost by weight + waste):").font=Font(name=F,size=9,italic=True)
fx(oq.cell(r,3),f"=SUMPRODUCT(Pieces!$R$4:$R$20*{PN}*{PO})",M); fx(oq.cell(r,6),f"=SUMPRODUCT(Pieces!$R$4:$R$20,Pieces!$H$4:$H$20)*(1+N('Lead data'!$B$12))",GBP); un=r; r+=1
oq.cell(r,1,"Total rolls / cost of lead you buy").font=B; fx(oq.cell(r,5),f"=SUM(E5:E{end})",N0,B); fx(oq.cell(r,6),f"=SUM(F5:F{un})",GBP,B); rt=r; r+=2
oq.cell(r,1,"Costs").font=B; r+=1
rows={}
def line(k,v,fm,is_in):
    global r
    oq.cell(r,1,k).font=BLK
    (inp if is_in else lambda c,v,fm: fx(c,v,fm,GRN))(oq.cell(r,6),v,fm); rows[k]=r; r+=1
line("Charge lead to the customer as (Rolls / Pieces)","Pieces",None,True)
line("Lead — the rolls you buy (£)",f"=F{rt}",GBP,False)
line("Lead — pieces used + waste (£)",f"=Pieces!H21*(1+N('Lead data'!$B$12))",GBP,False)
LB=f"F{rows['Charge lead to the customer as (Rolls / Pieces)']}"
oq.cell(r,1,"Lead used in the price (£)").font=B; fx(oq.cell(r,6),f'=IF(UPPER(LEFT(TRIM({LB}),1))="P",F{rows["Lead — pieces used + waste (£)"]},F{rows["Lead — the rolls you buy (£)"]})',GBP,B); leadr=r; r+=1
for k,v,fm in [("Clips, wedges, sealant, patination oil & sundries (£)",25,GBP),("Labour: days",1,'0.0'),("Labour: day rate per person (£)",180,GBP),("Crew size",2,'0'),
               ("Access: scaffold / tower (£)",450,GBP),("Markup on cost",0.25,PCT),("Charge VAT? (Yes/No)","No",None),("VAT rate",0.20,PCT)]:
    line(k,v,fm,True)
R=lambda k: f"F{rows[k]}"
dv(oq,None,LB,lst='"Rolls,Pieces"',msg="Choose Rolls or Pieces.")
dv(oq,None,R("Charge VAT? (Yes/No)"),lst='"Yes,No"',msg="Type Yes or No.")
dv(oq,"decimal",R("Markup on cost"),0,3,"Markup between 0% and 300% (type 25% or 0.25).")
dv(oq,"decimal",R("VAT rate"),0,0.3,"VAT rate between 0% and 30%.")
dv(oq,"decimal",f"{R('Clips, wedges, sealant, patination oil & sundries (£)')}:{R('Access: scaffold / tower (£)')}",0,100000,"Must be a number, 0 or more.")
VY=f'UPPER(LEFT(TRIM({R("Charge VAT? (Yes/No)")}),1))'
VYQ=f"UPPER(LEFT(TRIM('Order & Quote'!{R('Charge VAT? (Yes/No)')}),1))"
oq.cell(r,1,"Labour (£)").font=BLK; fx(oq.cell(r,6),f"=N({R('Labour: days')})*N({R('Labour: day rate per person (£)')})*N({R('Crew size')})",GBP); labr=r; r+=1
oq.cell(r,1,"Total cost to you (£)").font=B; fx(oq.cell(r,6),f"=F{leadr}+N({R('Clips, wedges, sealant, patination oil & sundries (£)')})+F{labr}+N({R('Access: scaffold / tower (£)')})",GBP,B); tc=r; r+=1
oq.cell(r,1,"Price to customer ex VAT (£)").font=B; fx(oq.cell(r,6),f"=ROUND(F{tc}*(1+N({R('Markup on cost')})),2)",GBP,B); pr_=r; r+=1
oq.cell(r,1,"VAT (£)").font=BLK; fx(oq.cell(r,6),f'=IF({VY}="Y",ROUND(F{pr_}*N({R("VAT rate")}),2),0)',GBP); vr=r; r+=1
oq.cell(r,1,"TOTAL (£)").font=Font(name=F,bold=True,size=13); fx(oq.cell(r,6),f"=F{pr_}+F{vr}",GBP,Font(name=F,bold=True,size=13)); tot=r; r+=1
oq.cell(r,1,"Your profit (£)").font=BLK; fx(oq.cell(r,6),f"=F{pr_}-F{tc}",GBP); r+=1
oq["A2"]="CHECKS"; oq["A2"].font=B
chk=(f'IF(SUMPRODUCT((Pieces!K4:K20<>"")*(Pieces!K4:K20<>"OK"))>0,SUMPRODUCT((Pieces!K4:K20<>"")*(Pieces!K4:K20<>"OK"))&" piece row(s) to check (Pieces column K). ","")'
     f'&IF({CH}!B19<>"All OK","Chimney helper: "&{CH}!B19&" ","")'
     f'&IF(AND({VY}<>"Y",{VY}<>"N"),"VAT: type Yes or No. ","")'
     f'&IF({RL}<=0,"Lead data: roll length missing. ","")'
     f'&IF(COUNTIF(\'Lead data\'!B15:B22,"DUPLICATE")>0,"Lead data: duplicate roll width. ","")'
     f'&IF(SUMPRODUCT(--ISTEXT(\'Lead data\'!B4:D9))+SUMPRODUCT(--ISTEXT(F{rows["Clips, wedges, sealant, patination oil & sundries (£)"]}:F{rows["VAT rate"]}))>1,"Text typed in a number cell (Lead data or costs). ","")')
oq["B2"]=f'=IF({chk}="","All OK",{chk})'; oq["B2"].font=B; oq["B2"].alignment=Alignment(wrap_text=True,vertical="top")
oq.merge_cells("B2:F2"); oq.row_dimensions[2].height=30; pinkif(oq,"B2")

# ---------------- Quote ----------------
qt=wb.create_sheet("Quote")
for col,w in zip("ABC",[60,14,16]): qt.column_dimensions[col].width=w
qt["A1"]="Customer quote — fill in the yellow cells, then print (print area set)"; qt["A1"].font=H1
det=[("Your business name",""),("Your phone",""),("Your email",""),("Customer","Mrs Example (EXAMPLE)"),("Property address","5 Example Road, Anytown"),
     ("Quote date",datetime(2026,12,18)),("Quote ref","L-0001"),("Quote valid for (days)",30)]
for i,(k,v) in enumerate(det,3):
    qt.cell(i,1,k).font=BLK; inp(qt.cell(i,2),v,"dd/mm/yyyy" if k=="Quote date" else ('0' if k.startswith("Quote valid") else "@"))
    qt.merge_cells(start_row=i,start_column=2,end_row=i,end_column=3)
dv(qt,"whole","B10",1,365,"Days the quote is valid: 1 to 365.")
q0=13; head(qt,q0,"QUOTATION",3)
fx(qt.cell(q0+1,1),'=IF(B3="","[Your business name]",B3)',None,Font(name=F,bold=True,size=14))
fx(qt.cell(q0+2,1),'=B4&IF(AND(B4<>"",B5<>"")," · ","")&B5',None,GRN)
fx(qt.cell(q0+3,1),"=IF('Order & Quote'!B2=\"All OK\",\"\",\"CHECK BEFORE SENDING: \"&'Order & Quote'!B2)",None,RED)
fx(qt.cell(q0+4,1),'="Quote for: "&B6',None,GRN); fx(qt.cell(q0+5,1),'="Property: "&B7',None,GRN)
fx(qt.cell(q0+6,1),'="Date: "&IF(ISNUMBER(B8),TEXT(B8,"dd/mm/yyyy"),B8)&"   Ref: "&B9',None,GRN)
d0=q0+8; qt.cell(d0,1,"Description").font=B; qt.cell(d0,3,"Price (£)").font=B
ext="".join(f'&IF(AND(Pieces!A{x}<>"",Pieces!O{x}>0),", "&Pieces!A{x}&IF(Pieces!O{x}>1," (×"&Pieces!O{x}&")",""),"")' for x in range(9,21))
fx(qt.cell(d0,5),'=""'+ext,None,SMALL); qt.cell(d0-1,5,"helper (not printed)").font=SMALL
desc=(f'=IF(N({CH}!B7)>0,"Supply and fit new rolled lead sheet flashings to "&{CH}!B7&" chimney(s): front apron, back gutter with cover flashing, step flashings"&IF(AND({SOAK},Pieces!O8>0)," and soakers","")&", dressed, fixed and sealed","Supply and fit new rolled lead sheet")'
      f'&IF(E{d0}<>"",IF(N({CH}!B7)>0,". Also: ",": ")&MID(E{d0},3,999),"")&"."')
c=qt.cell(d0+1,1,desc); c.font=BLK; c.alignment=Alignment(wrap_text=True,vertical="top"); qt.merge_cells(start_row=d0+1,start_column=1,end_row=d0+1,end_column=2); qt.row_dimensions[d0+1].height=75
fx(qt.cell(d0+1,3),f"='Order & Quote'!F{pr_}",GBP)
qt.cell(d0+3,1,"Subtotal (ex VAT)").font=B; fx(qt.cell(d0+3,3),f"=C{d0+1}",GBP,B)
qt.cell(d0+4,1,"VAT").font=BLK; fx(qt.cell(d0+4,3),f"='Order & Quote'!F{vr}",GBP)
qt.cell(d0+5,1,"TOTAL").font=Font(name=F,bold=True,size=13); fx(qt.cell(d0+5,3),f"=C{d0+3}+C{d0+4}",GBP,Font(name=F,bold=True,size=13))
fx(qt.cell(d0+6,1),f'=IF({VYQ}="Y","Price includes VAT at "&TEXT(\'Order & Quote\'!{R("VAT rate")},"0%")&".",IF({VYQ}="N","No VAT charged.","CHECK VAT: type Yes or No on the Order & Quote tab."))')
for i,n in enumerate(['=IF(ISNUMBER(B10),"This quote is valid for "&B10&" days. Lead prices change: the price is based on lead prices on the quote date.","")',
                      '="Not included unless stated: repairs to brickwork, pointing, rafters or battens found once the old flashings are removed (priced and agreed before work)."'],d0+8):
    c=qt.cell(i,1,n); c.font=Font(name=F,size=9); c.alignment=Alignment(wrap_text=True); qt.merge_cells(start_row=i,start_column=1,end_row=i,end_column=3); qt.row_dimensions[i].height=26
qt.print_area=f"A{q0}:C{d0+9}"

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
qt.page_setup.orientation = "portrait"; hw.page_setup.fitToHeight = 1
pc.page_setup.orientation = "landscape"
wb.save(OUT); print("saved",end,un,rt,tc,pr_,tot,d0)
