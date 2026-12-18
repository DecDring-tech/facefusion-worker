from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.comments import Comment
import os
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)), "UK-Pitched-Roof-Quote-Calculator.xlsx")
F="Arial"
BLUE=Font(name=F,color="0000FF"); BLK=Font(name=F); B=Font(name=F,bold=True); H1=Font(name=F,bold=True,size=16); H2=Font(name=F,bold=True,size=12,color="FFFFFF")
GRN=Font(name=F,color="008000")
YEL=PatternFill("solid",fgColor="FFF2CC"); HDR=PatternFill("solid",fgColor="B4441F"); GREY=PatternFill("solid",fgColor="F2F2F2")
thin=Side(style="thin",color="BFBFBF"); BOX=Border(left=thin,right=thin,top=thin,bottom=thin)
GBP='£#,##0.00;(£#,##0.00);-'; M='0.00'; PCT='0.0%'
wb=Workbook()

def head(ws,r,text,cols=8):
    for c in range(1,cols+1):
        ws.cell(r,c).fill=HDR
    ws.cell(r,1,text).font=H2
def inp(c,v,fmt=None):
    c.value=v; c.font=BLUE; c.fill=YEL; c.border=BOX
    if fmt: c.number_format=fmt
def fx(c,v,fmt=None,font=BLK):
    c.value=v; c.font=font; c.border=BOX
    if fmt: c.number_format=fmt

# ---------- How to use ----------
hw=wb.active; hw.title="How to use"
hw.column_dimensions["A"].width=110
lines=[("UK Pitched Roof Quote & Materials Calculator",H1),("",BLK),
("What it does: turns your roof measurements and YOUR merchant prices into a materials list and a customer quote.",BLK),
("",BLK),("How to use",B),
("1. Prices tab: enter your business details and your own merchant prices once (ex VAT if you're VAT-registered, inc VAT if not). Tile and slate prices go on the Tile data tab, one per type. Save the file as your master copy.",BLK),
("2. Job tab: enter the customer, each roof slope (width at eaves, width at ridge, horizontal run and pitch — or a measured rafter length), and the ridge/hip/valley/eaves/verge lengths. Measure the horizontal run from the outside edge of the eaves (including the overhang) to the ridge. Hips and valleys must be TRUE lengths along the slope — use the hip helper on the Job tab.",BLK),
("3. Job tab: pick the tile or slate, waste %, markup % and whether you charge VAT.",BLK),
("4. Check the red 'Checks' box on the Job tab says OK. Quantities & Quote tab = your order list and the customer quote (print or save as PDF).",BLK),
("",BLK),("Colour key",B),
("Yellow cells with blue text = you type here. Everything else is calculated — don't overwrite it.",BLK),
("Green text = pulled from another tab.",BLK),
("",BLK),("Example job",B),
("The file opens with an EXAMPLE job (a semi-detached gable roof) and EXAMPLE prices so you can see how it works. Replace them with your own before quoting.",BLK),
("Example prices are illustrations only, not current merchant prices.",BLK),
("",BLK),("Important — read this",B),
("• This is an estimating aid. Always check quantities on site and against the manufacturer's data sheet for your exact tile/slate, gauge and fixing specification.",BLK),
("• The Tile data tab holds TYPICAL sizes, gauges and minimum pitches. Manufacturers' figures differ by product — edit the table to match the product you use.",BLK),
("• Fixing must follow the manufacturer's instructions and BS 5534. Ask your local building control whether Building Regulations apply to the job (re-roofing a large part of a roof usually needs it).",BLK),
("• Plain tiles and slates (double-lap): the sheet adds an eaves course and a top course, and counts tile-and-a-half / slate-and-a-half for the verges — put their price on the Tile data tab.",BLK),
("• Waste: 10% suits a simple gable roof. Use more (e.g. 15%) for hipped roofs or roofs with valleys, which need more cutting.",BLK),
("• You are responsible for checking quantities and prices before you send a quote.",BLK),
("• Homeowner jobs agreed at the customer's home, or by phone or email, usually come with a 14-day right to cancel (Consumer Contracts Regulations 2013). You must give the cancellation information and the model cancellation form with your quote, or you may not get paid for work done in the 14 days. This file does NOT include them — get them from your trade body or legislation.gov.uk.",BLK),
("• Hipped slopes: enter width at ridge as 0 for a triangle (hip end) or the ridge length for a trapezoid.",BLK),
("• Works in Microsoft Excel and Google Sheets (File > Import).",BLK)]
for i,(t,f) in enumerate(lines,1):
    c=hw.cell(i,1,t); c.font=f; c.alignment=Alignment(wrap_text=True,vertical="top")

# ---------- Tile data ----------
td=wb.create_sheet("Tile data")
for col,w in zip("ABCDEFGHIJ",[44,14,12,12,12,14,46,14,12,16]): td.column_dimensions[col].width=w
td["A1"]="Tile & slate data (TYPICAL values — edit to match your product's data sheet)"; td["A1"].font=H1
hd=["Tile / slate type","Cover width (mm)","Gauge (mm)","Tiles per m²","Batten m per m²","Typical min. pitch (°)","Notes","Your price per tile / slate (£)","Double-lap? (Yes/No)","Tile-and-a-half / slate-and-a-half price (£)"]
for j,h in enumerate(hd,1):
    c=td.cell(3,j,h); c.font=B; c.fill=GREY; c.border=BOX; c.alignment=Alignment(wrap_text=True)
rows=[("Concrete interlocking — large format",300,345,22.5,"e.g. ~420×330 tiles. Check your tile's data sheet for max gauge, cover width and min pitch.",1.20,"No"),
("Concrete interlocking — small/medium format",203,306,22.5,"e.g. ~381×229 tiles. Check the data sheet.",None,"No"),
("Plain tile (clay or concrete) 265×165",165,100,35,"Double-lap; 65 mm headlap gives 100 mm gauge. Check the data sheet.",None,"Yes"),
("Natural slate 500×250, 100 mm headlap",250,200,25,"Gauge = (length − headlap) ÷ 2. Headlap and min pitch depend on exposure — check BS 5534 / the supplier.",None,"Yes"),
("Natural slate 600×300, 100 mm headlap",300,250,20,"Gauge = (length − headlap) ÷ 2. Headlap and min pitch depend on exposure — check BS 5534 / the supplier.",None,"Yes"),
("Fibre cement slate 600×300, 100 mm headlap",300,250,20,"Check the manufacturer's exposure and headlap tables.",None,"Yes"),
("Custom (type your own)",300,300,22.5,"Edit cover width, gauge, min pitch and price.",None,"No")]
for i,(n,cw,g,mp,note,price,dl) in enumerate(rows,4):
    inp(td.cell(i,8),price,GBP); inp(td.cell(i,9),dl); inp(td.cell(i,10),None,GBP)
    inp(td.cell(i,1),n); inp(td.cell(i,2),cw); inp(td.cell(i,3),g)
    fx(td.cell(i,4),f"=IF(AND(B{i}>0,C{i}>0),1000000/(B{i}*C{i}),0)",'0.0')
    fx(td.cell(i,5),f"=IF(C{i}>0,1000/C{i},0)",'0.00')
    inp(td.cell(i,6),mp,'0.0'); td.cell(i,7,note).font=BLK
from openpyxl.workbook.defined_name import DefinedName
_dn=DefinedName("TileTypes",attr_text="'Tile data'!$A$4:$A$10")
try: wb.defined_names["TileTypes"]=_dn
except TypeError: wb.defined_names.append(_dn)
td["A13"]="Prices are EXAMPLES (only the first row has one). Type your merchant's price for every type you use — the Job tab warns if the chosen type has no price."; td["A13"].font=Font(name=F,italic=True,size=9)
td["A12"]="Tiles per m² = 1,000,000 ÷ (cover width × gauge). Batten metres per m² = 1,000 ÷ gauge. Sources: standard roofing arithmetic; sizes are typical examples, not a specific manufacturer's figures."
td["A12"].font=Font(name=F,italic=True,size=9)

# ---------- Prices ----------
pr=wb.create_sheet("Prices")
pr.column_dimensions["A"].width=52; pr.column_dimensions["B"].width=18; pr.column_dimensions["C"].width=46
pr["A1"]="Your details & prices (enter once, keep as your master copy)"; pr["A1"].font=H1
head(pr,3,"Your business",3)
biz=[("Business name","[Your business name]"),("Phone","[Your phone]"),("Email","[Your email]"),("Address / area","[Your town]"),("Quote valid for (days)",30)]
for i,(k,v) in enumerate(biz,4):
    pr.cell(i,1,k).font=BLK; inp(pr.cell(i,2),v)
pr["B5"].number_format="@"
head(pr,10,"Materials — your merchant prices (EXAMPLE values, replace; ex VAT if VAT-registered)",3)
mat=[("Price per tile / slate: now set per type on the Tile data tab (column H)",None,GBP,"Not used here"),
("Ridge / hip tile (£ each)",6.50,GBP,""),
("Ridge / hip tile cover length (m)",0.43,M,"e.g. 450 mm ridge ≈ 0.43 m cover"),
("Breathable membrane roll (£)",75.00,GBP,""),
("Membrane roll size (m²)",50,'0',"e.g. 1 m × 50 m"),
("Treated batten, one length (£)",5.50,GBP,"Graded batten; size depends on rafter spacing and covering — check the tile maker's spec / BS 5534"),
("Batten length (m)",4.8,M,""),
("Dry ridge / hip system (£ per m)",12.00,GBP,""),
("Dry verge (£ per m)",9.00,GBP,""),
("Eaves ventilation / eaves guard (£ per m)",4.00,GBP,""),
("Valley trough / lining (£ per m)",18.00,GBP,""),
("Lead flashing, code 4 incl. sundries (£ per m)",22.00,GBP,""),
("Nails, clips & sundries (£ per m² of roof)",2.50,GBP,"")]
for i,(k,v,f,n) in enumerate(mat,11):
    pr.cell(i,1,k).font=BLK; inp(pr.cell(i,2),v,f); pr.cell(i,3,n).font=Font(name=F,size=9,italic=True)
head(pr,25,"Labour & other costs (EXAMPLE values, replace)",3)
lab=[("Crew size (people)",2,'0'),("Days on the job",4,'0.0'),("Day rate per person (£)",180.00,GBP),
("Strip-out & disposal of old covering (£ per m²)",8.00,GBP),("Scaffolding (£ lump sum)",1200.00,GBP),("Skip(s) (£ lump sum)",300.00,GBP),("Other / extras (£ lump sum)",0,GBP)]
for i,(k,v,f) in enumerate(lab,26):
    pr.cell(i,1,k).font=BLK; inp(pr.cell(i,2),v,f)

# ---------- Job ----------
jb=wb.create_sheet("Job",1)
for col,w in zip("ABCDEFGHIJK",[30,15,15,15,11,17,15,13,30,9,10]): jb.column_dimensions[col].width=w
jb["A1"]="Job details & roof measurements"; jb["A1"].font=H1
head(jb,3,"Customer",8)
for i,(k,v) in enumerate([("Customer name","Mr & Mrs Example (EXAMPLE)"),("Property address","1 Example Road, Anytown"),("Date","18/12/2026"),("Quote reference","Q-0001")],4):
    jb.cell(i,1,k).font=BLK; inp(jb.cell(i,2),v)
head(jb,9,"Roof slopes (one row per slope — up to 8)",8)
hd=["Slope","Width at eaves (m)","Width at ridge (m)","Horizontal run incl. overhang (m)","Pitch (°)","Measured rafter length (m) — optional","Rafter length used (m)","Area (m²)","Check","Batten courses","Batten m"]
for j,h in enumerate(hd,1):
    c=jb.cell(10,j,h); c.font=B; c.fill=GREY; c.border=BOX; c.alignment=Alignment(wrap_text=True,vertical="center")
jb.row_dimensions[10].height=45
ex=[("Front slope (EXAMPLE)",9,9,4,35,None),("Back slope (EXAMPLE)",9,9,4,35,None)]
for r in range(11,19):
    e=ex[r-11] if r-11<len(ex) else ("",None,None,None,None,None)
    for j,v in enumerate(e,1):
        inp(jb.cell(r,j),v, None if j==1 else M)
    fx(jb.cell(r,7),f'=IF(F{r}>0,F{r},IF(AND(D{r}>0,E{r}>0,E{r}<90),D{r}/COS(RADIANS(E{r})),0))',M)
    fx(jb.cell(r,8),f'=MAX(0,(N(B{r})+N(C{r}))/2*G{r})',M)
    fx(jb.cell(r,9),f'=IF(AND(B{r}="",C{r}="",D{r}="",E{r}="",F{r}=""),"",IF(OR(ISTEXT(B{r}),ISTEXT(C{r}),ISTEXT(D{r}),ISTEXT(E{r}),ISTEXT(F{r})),"A NUMBER IS TEXT - RETYPE",IF(OR(N(B{r})<0,N(C{r})<0,N(D{r})<0,N(E{r})<0,N(F{r})<0),"NEGATIVE NUMBER",IF(H{r}<=0,"NO AREA - ADD WIDTH + RUN & PITCH, OR RAFTER","OK"))))')
    fx(jb.cell(r,10),f"=IF(H{r}>0,ROUNDUP(G{r}*'Quantities & Quote'!$C$8,0)+1,0)",'0')
    fx(jb.cell(r,11),f'=J{r}*(N(B{r})+N(C{r}))/2',M)
jb["A19"]="Total roof area"; jb["A19"].font=B
fx(jb["H19"],"=SUM(H11:H18)",M,B)
dvs=DataValidation(type="decimal",operator="between",formula1="0",formula2="200",allow_blank=True); dvs.error="Type a number in metres (no units)"; dvs.showErrorMessage=True; jb.add_data_validation(dvs); dvs.add("B11:D18"); dvs.add("F11:F18"); dvs.add("B23:B28")
dvp=DataValidation(type="decimal",operator="between",formula1="0",formula2="89",allow_blank=True); dvp.error="Type the pitch in degrees as a number, e.g. 35"; dvp.showErrorMessage=True; jb.add_data_validation(dvp); dvp.add("E11:E18")
jb["A20"]="Gable slope: width at ridge = width at eaves. Hip end (triangle): width at ridge = 0. Use EITHER horizontal run + pitch OR a measured rafter length (eaves to ridge along the slope). Batten courses = rafter ÷ gauge, rounded up, +1."
jb["A20"].font=Font(name=F,size=9,italic=True)
head(jb,22,"Lengths (m)",8)
L=[("Ridge",9),("Hips",0),("Valleys",0),("Eaves (total)",18),("Verges (total)",19.6),("Abutments / chimney lead flashing",0)]
for i,(k,v) in enumerate(L,23):
    jb.cell(i,1,k).font=BLK; inp(jb.cell(i,2),v,M)
jb["D23"]="Hip / valley length helper"; jb["D23"].font=B
jb["D24"]="Plan run of the hip end (m)"; inp(jb["G24"],None,M)
jb["D25"]="Pitch of the roof (°)"; inp(jb["G25"],None,'0.0')
jb["D26"]="True length of ONE hip (m)"; fx(jb["G26"],'=IF(AND(N(G24)>0,N(G25)>0,N(G25)<90),SQRT(2*G24^2+(G24*TAN(RADIANS(G25)))^2),"")',M)
jb["D27"]="Equal-pitch hips only. Add up all hips and type the total in Hips (B24)."; jb["D27"].font=Font(name=F,size=9,italic=True)
head(jb,30,"Choices",8)
jb["A31"]="Tile / slate type"; inp(jb["B31"],"Concrete interlocking — large format")
jb.merge_cells("B31:E31")
dv=DataValidation(type="list",formula1="=TileTypes",allow_blank=False); dv.showErrorMessage=True; dv.error="Pick a type from the list (edit the list on the Tile data tab)"; jb.add_data_validation(dv); dv.add("B31")
ch=[("Waste allowance (tiles & battens)",0.10,PCT),("Membrane lap allowance",0.15,PCT),("Markup on cost",0.25,PCT),("Charge VAT? (Yes/No)","No",None),("VAT rate",0.20,PCT)]
for i,(k,v,f) in enumerate(ch,32):
    jb.cell(i,1,k).font=BLK; inp(jb.cell(i,2),v,f)
dv2=DataValidation(type="list",formula1='"Yes,No"'); dv2.showErrorMessage=True; dv2.error="Pick Yes or No"; jb.add_data_validation(dv2); dv2.add("B35")
jb["B32"].comment=Comment("10% suits a simple gable roof. Use more (e.g. 15%) for hipped roofs or roofs with valleys.","Calculator")
jb["B34"].comment=Comment("Markup on cost: 25% markup = 20% margin of the selling price.","Calculator")
jb["B35"].comment=Comment("Only charge VAT if you are VAT registered (UK registration threshold £90,000 turnover, gov.uk).","Calculator")
jb["A38"]="Pitch check"; jb["A38"].font=B
fx(jb["B38"],"=IF(ISNA(MATCH(B31,TileTypes,0)),\"TILE TYPE NOT FOUND — pick one from the list\",IF(COUNTIFS(E11:E18,\">0\",E11:E18,\"<\"&'Quantities & Quote'!C9)>0,\"WARNING: a slope is below the typical minimum pitch for this tile — check the manufacturer's guidance\",IF(COUNTIFS(F11:F18,\">0\",E11:E18,\"\")>0,\"OK for slopes with a pitch typed — slopes entered by rafter length only aren't checked\",\"OK — all entered pitches at or above the typical minimum\")))")
jb.merge_cells("B38:H38")
jb["A40"]="CHECKS"; jb["A40"].font=Font(name=F,bold=True,color="C00000")
fx(jb["B40"],"=IF(COUNTIF(I11:I18,\"OK\")<COUNTA(I11:I18)-COUNTBLANK(I11:I18),\"FIX THE RED 'Check' COLUMN ON THE SLOPES\",IF(H19<=0,\"NO ROOF AREA YET\",IF(ISNA(MATCH(B31,TileTypes,0)),\"TILE TYPE NOT IN THE TILE DATA LIST\",IF(N('Quantities & Quote'!D13)<=0,\"NO PRICE FOR THIS TILE TYPE (Tile data, column H)\",IF(AND('Quantities & Quote'!B14>0,N('Quantities & Quote'!D14)<=0),\"NO TILE-AND-A-HALF PRICE (Tile data, column J)\",\"OK\")))))",None,Font(name=F,bold=True,color="C00000"))
jb.merge_cells("B40:H40")

# ---------- Quantities & Quote ----------
q=wb.create_sheet("Quantities & Quote")
for col,w in zip("ABCDE",[52,14,16,16,18]): q.column_dimensions[col].width=w
q["A1"]="Materials list & costs"; q["A1"].font=H1
J="Job"; P="Prices"
head(q,3,"Roof",5)
rows=[("Roof area (m²)",f"={J}!H19",M),("Tile type",f"={J}!B31",None),
("Tiles per m²",f"=IFERROR(INDEX('Tile data'!$D$4:$D$10,MATCH({J}!B31,'Tile data'!$A$4:$A$10,0)),0)",'0.0'),
("Batten m per m²",f"=IFERROR(INDEX('Tile data'!$E$4:$E$10,MATCH({J}!B31,'Tile data'!$A$4:$A$10,0)),0)",M),
("Typical minimum pitch (°)",f"=IFERROR(INDEX('Tile data'!$F$4:$F$10,MATCH({J}!B31,'Tile data'!$A$4:$A$10,0)),0)",'0.0')]
for i,(k,f,fm) in enumerate(rows,5):
    q.cell(i,1,k).font=BLK; fx(q.cell(i,3),f,fm,GRN if i in (5,6) else BLK)
q["A2"]="Estimating aid: you are responsible for checking quantities and prices before you send a quote."; q["A2"].font=Font(name=F,italic=True,size=9)
fx(q["A10"],'=IF(Job!B40="OK","","CHECK THE JOB TAB: "&Job!B40)',None,Font(name=F,bold=True,color="C00000"))
# rows 5..9 -> C5 area, C6 type, C7 tiles/m2, C8 batten/m2, C9 min pitch
head(q,11,"Materials",5)
for j,h in enumerate(["Item","Quantity","Unit","Unit price","Cost"],1):
    c=q.cell(12,j,h); c.font=B; c.fill=GREY; c.border=BOX
items=[
("Tiles / slates",f"=ROUNDUP(C5*C7*(1+{J}!B32),0)+IF(IFERROR(INDEX('Tile data'!$I$4:$I$10,MATCH({J}!B31,'Tile data'!$A$4:$A$10,0)),\"No\")=\"Yes\",ROUNDUP(({J}!B26+{J}!B23)/(IFERROR(INDEX('Tile data'!$B$4:$B$10,MATCH({J}!B31,'Tile data'!$A$4:$A$10,0)),300)/1000),0),0)","each",f"=IFERROR(INDEX('Tile data'!$H$4:$H$10,MATCH({J}!B31,'Tile data'!$A$4:$A$10,0)),0)"),
("Tile-and-a-half / slate-and-a-half (verges, double-lap only)",f"=IF(IFERROR(INDEX('Tile data'!$I$4:$I$10,MATCH({J}!B31,'Tile data'!$A$4:$A$10,0)),\"No\")=\"Yes\",ROUNDUP({J}!B27*C8/2,0),0)","each",f"=IFERROR(INDEX('Tile data'!$J$4:$J$10,MATCH({J}!B31,'Tile data'!$A$4:$A$10,0)),0)"),
("Ridge & hip tiles",f"=IF({P}!B13>0,ROUNDUP(({J}!B23+{J}!B24)/{P}!B13*(1+{J}!B32),0),0)","each",f"={P}!B12"),
("Breathable membrane",f"=IF({P}!B15>0,ROUNDUP(C5*(1+{J}!B33)/{P}!B15,0),0)","rolls",f"={P}!B14"),
("Battens",f"=IF({P}!B17>0,ROUNDUP(SUM({J}!K11:K18)*(1+{J}!B32)/{P}!B17,0),0)","lengths",f"={P}!B16"),
("Dry ridge / hip system",f"={J}!B23+{J}!B24","m",f"={P}!B18"),
("Dry verge",f"={J}!B27","m",f"={P}!B19"),
("Eaves ventilation / guard",f"={J}!B26","m",f"={P}!B20"),
("Valley trough / lining",f"={J}!B25","m",f"={P}!B21"),
("Lead flashing",f"={J}!B28","m",f"={P}!B22"),
("Nails, clips & sundries","=C5","m²",f"={P}!B23")]
for i,(k,qq,u,up) in enumerate(items,13):
    q.cell(i,1,k).font=BLK; q.cell(i,1).border=BOX
    fx(q.cell(i,2),qq,'#,##0.00' if u in("m","m²") else '#,##0'); q.cell(i,3,u).font=BLK; q.cell(i,3).border=BOX
    fx(q.cell(i,4),up,GBP,GRN); fx(q.cell(i,5),f"=B{i}*D{i}",GBP)
q["A24"]="Materials total"; q["A24"].font=B; fx(q["E24"],"=SUM(E13:E23)",GBP,B)
head(q,25,"Labour & other costs",5)
oc=[("Labour (crew × days × day rate)",f"={P}!B26*{P}!B27*{P}!B28"),("Strip-out & disposal",f"=C5*{P}!B29"),
("Scaffolding",f"={P}!B30"),("Skip(s)",f"={P}!B31"),("Other / extras",f"={P}!B32")]
for i,(k,f) in enumerate(oc,26):
    q.cell(i,1,k).font=BLK; fx(q.cell(i,5),f,GBP)
q["A31"]="Total cost to you"; q["A31"].font=B; fx(q["E31"],"=E24+SUM(E26:E30)",GBP,B)
q["A32"]="Markup"; fx(q["E32"],f"=E31*{J}!B34",GBP)
q["A33"]="Price to customer (ex VAT)"; q["A33"].font=B; fx(q["E33"],"=E31+E32",GBP,B)
q["A34"]="Your profit on this job (before your own tax)"; fx(q["E34"],"=E32",GBP)

# Quote block (printable)
head(q,37,"CUSTOMER QUOTE (print or save as PDF)",5)
fx(q["A38"],f"={P}!B4",None,Font(name=F,bold=True,size=14)); fx(q["A39"],f'={P}!B5&"  ·  "&{P}!B6&"  ·  "&{P}!B7',None,GRN)
fx(q["A41"],f'="Quote for: "&{J}!B4',None,GRN); fx(q["A42"],f'="Property: "&{J}!B5',None,GRN)
fx(q["A43"],f'="Date: "&IF(ISNUMBER({J}!B6),TEXT({J}!B6,"dd/mm/yyyy"),{J}!B6)&"   Ref: "&{J}!B7',None,GRN)
q["A45"]="Description"; q["A45"].font=B; q["E45"]="Price (£)"; q["E45"].font=B
mk=f"(1+{J}!B34)"
ql=[(f'="Supply and fit new "&IF(LEFT({J}!B31,6)="Custom","tile / slate",LOWER({J}!B31))&" roof covering to approx. "&TEXT(C5,"0")&" m², including breathable membrane, new treated battens"&IF(B18>0,", dry ridge/hip","")&IF(B19>0,", dry verge","")&IF(B20>0,", eaves ventilation","")&IF(B21>0,", valley lining","")',f"=(E24-E22+E26)*{mk}"),
('="Strip and dispose of existing roof covering"',f"=E27*{mk}"),
('="Scaffolding (erect, hire and dismantle)"',f"=E28*{mk}"),
('="Leadwork"',f"=E22*{mk}"),
('="Waste removal (skip) and other items"',f"=(E29+E30)*{mk}")]
for i,(d,p) in enumerate(ql,46):
    c=q.cell(i,1,d); c.font=BLK; c.alignment=Alignment(wrap_text=True,vertical="top"); q.merge_cells(start_row=i,start_column=1,end_row=i,end_column=4)
    fx(q.cell(i,5),p,GBP)
q.row_dimensions[46].height=45
q["A52"]="Subtotal (ex VAT)"; q["A52"].font=B; fx(q["E52"],"=SUM(E46:E50)",GBP,B)
q["A53"]="VAT"; fx(q["E53"],f'=IF(UPPER(LEFT({J}!B35,1))="Y",E52*N({J}!B36),0)',GBP)
q["A54"]="TOTAL"; q["A54"].font=Font(name=F,bold=True,size=13); fx(q["E54"],"=E52+E53",GBP,Font(name=F,bold=True,size=13))
fx(q["A55"],f'=IF(UPPER(LEFT({J}!B35,1))="Y","Price includes VAT at "&TEXT({J}!B36,"0%")&".","Not VAT registered — no VAT charged.")',None)
notes=[f'="This quote is valid for "&{P}!B8&" days."',
'="Not included unless stated: replacement of rotten rafters, timbers or decking found once the old covering is removed (priced separately and agreed before work), chimney rebuilds, guttering, fascias and soffits."',
'="Payment terms: [enter your terms]."']
for i,n in enumerate(notes,57):
    c=q.cell(i,1,n); c.font=Font(name=F,size=9); c.alignment=Alignment(wrap_text=True); q.merge_cells(start_row=i,start_column=1,end_row=i,end_column=5)
q.row_dimensions[58].height=30
q.print_area="A37:E59"
for ws in wb.worksheets:
    ws.sheet_view.showGridLines=False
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
