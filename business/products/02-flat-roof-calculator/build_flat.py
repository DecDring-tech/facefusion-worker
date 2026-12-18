from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.comments import Comment
import os
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)), "UK-Flat-Roof-Quote-Calculator-GRP-EPDM-Felt.xlsx")
F="Arial"
BLUE=Font(name=F,color="0000FF"); BLK=Font(name=F); B=Font(name=F,bold=True); H1=Font(name=F,bold=True,size=16); H2=Font(name=F,bold=True,size=12,color="FFFFFF"); GRN=Font(name=F,color="008000")
YEL=PatternFill("solid",fgColor="FFF2CC"); HDR=PatternFill("solid",fgColor="1F5F8B"); GREY=PatternFill("solid",fgColor="F2F2F2")
thin=Side(style="thin",color="BFBFBF"); BOX=Border(left=thin,right=thin,top=thin,bottom=thin)
GBP='£#,##0.00;(£#,##0.00);-'; M='0.00'; PCT='0.0%'; N0='#,##0;(#,##0);-'; N2='#,##0.00;(#,##0.00);-'
wb=Workbook()
def head(ws,r,t,cols):
    for c in range(1,cols+1): ws.cell(r,c).fill=HDR
    ws.cell(r,1,t).font=H2
def inp(c,v,fmt=None):
    c.value=v; c.font=BLUE; c.fill=YEL; c.border=BOX
    if fmt: c.number_format=fmt
def fx(c,v,fmt=None,font=BLK):
    c.value=v; c.font=font; c.border=BOX
    if fmt: c.number_format=fmt
# How to use
hw=wb.active; hw.title="How to use"; hw.column_dimensions["A"].width=110
for i,(t,f) in enumerate([
("UK Flat Roof Quote & Materials Calculator — GRP, EPDM rubber & torch-on felt",H1),("",BLK),
("Pick the system, enter the roof areas and edge lengths, and get a materials list, your cost, your profit and a printable customer quote.",BLK),("",BLK),
("How to use",B),
("1. Prices tab: your business details and your merchant prices (once).",BLK),
("2. System data tab: coverage rates. These are TYPICAL figures — change them to match your supplier's data sheet.",BLK),
("3. Job tab: customer, up to 6 rectangular areas (length × width), upstand/edge lengths, and choices (system, new deck, insulation, markup, VAT).",BLK),
("4. Quantities & Quote tab: order list, costs and the customer quote (print area set — save as PDF).",BLK),("",BLK),
("Colour key: yellow cells with blue text = you type here. Green text = pulled from another tab. Everything else is calculated.",BLK),("",BLK),
("The file opens with an EXAMPLE job and EXAMPLE prices. Replace them before quoting.",BLK),("",BLK),
("Important",B),
("• Estimating aid only. Always follow the system manufacturer's installation guide (falls, upstand heights, trims, adhesives, curing temperatures).",BLK),
("• Torch-on felt: hot works — follow your insurer's and the manufacturer's hot-works rules.",BLK),
("• Check Building Regulations (thermal upgrade when renewing more than 25% of a roof; Part L) — a warm-roof upgrade may be required.",BLK),
("• Works in Microsoft Excel and Google Sheets.",BLK)],1):
    c=hw.cell(i,1,t); c.font=f; c.alignment=Alignment(wrap_text=True)
# System data
sd=wb.create_sheet("System data")
for col,w in zip("ABCD",[58,14,16,60]): sd.column_dimensions[col].width=w
sd["A1"]="Coverage rates — TYPICAL values, edit to match your supplier's data sheet"; sd["A1"].font=H1
for j,h in enumerate(["Item","Value","Unit","Notes"],1):
    c=sd.cell(3,j,h); c.font=B; c.fill=GREY; c.border=BOX
data=[("GRP: laminating resin",1.5,"kg per m²","Typical for 600 g/m² chopped strand mat"),
("GRP: topcoat",0.55,"kg per m²",""),
("GRP: glass mat lap allowance",0.10,"fraction",""),
("GRP: glass mat roll size",16.5,"m² per roll","Check your roll (widths and lengths vary)"),
("GRP: resin pack size",20,"kg per pack",""),
("GRP: topcoat pack size",10,"kg per pack",""),
("GRP: catalyst bottle covers",40,"kg of resin+topcoat","Catalyst at ~1–3% by weight; check temperature chart"),
("EPDM: extra membrane for upstands/drip turn-down",0.10,"m per m of edge","Added width beyond upstand height"),
("EPDM: membrane waste allowance",0.10,"fraction",""),
("EPDM: deck adhesive coverage",18,"m² per tin",""),
("EPDM: contact adhesive coverage (perimeter)",25,"m of edge per tin",""),
("Felt: lap allowance",0.15,"fraction","Side and end laps"),
("Felt: underlay roll size",8,"m² per roll",""),
("Felt: cap sheet roll size",5,"m² per roll",""),
("Felt: primer coverage",25,"m² per tin",""),
("Felt: gas coverage",50,"m² per bottle (all layers)","Varies a lot with weather and skill"),
("Deck board size (OSB3 / ply 2440×1220)",2.977,"m² per board",""),
("Deck board waste",0.10,"fraction",""),
("Insulation board size (2400×1200)",2.88,"m² per board","")]
for i,(k,v,u,n) in enumerate(data,4):
    sd.cell(i,1,k).font=BLK; inp(sd.cell(i,2),v,'0.00' if v<1 else '0.0##'); sd.cell(i,3,u).font=BLK; sd.cell(i,4,n).font=Font(name=F,size=9,italic=True)
S=lambda k: f"'System data'!$B${4+[d[0] for d in data].index(k)}"
# Prices
pr=wb.create_sheet("Prices")
pr.column_dimensions["A"].width=50; pr.column_dimensions["B"].width=16
pr["A1"]="Your details & prices (EXAMPLE prices — replace with yours)"; pr["A1"].font=H1
head(pr,3,"Your business",2)
for i,(k,v) in enumerate([("Business name","[Your business name]"),("Phone","[Your phone]"),("Email","[Your email]"),("Quote valid for (days)",30)],4):
    pr.cell(i,1,k).font=BLK; inp(pr.cell(i,2),v)
head(pr,9,"Material prices",2)
plist=[("GRP resin pack (£)",95),("GRP topcoat pack (£)",85),("GRP glass mat roll (£)",60),("GRP catalyst bottle (£)",12),("GRP trims (£ per m, average)",6.5),
("EPDM membrane (£ per m²)",9),("EPDM deck adhesive tin (£)",45),("EPDM contact adhesive tin (£)",40),("EPDM trims (£ per m, average)",6),
("Felt underlay roll (£)",35),("Felt cap sheet roll (£)",55),("Felt primer tin (£)",40),("Felt gas bottle (£)",80),("Felt trims/drip (£ per m, average)",5),
("Deck board OSB3 18 mm (£ each)",24),("Insulation board (£ each)",45),("Fixings & sundries (£ per m²)",2)]
P={}
for i,(k,v) in enumerate(plist,10):
    pr.cell(i,1,k).font=BLK; inp(pr.cell(i,2),v,GBP); P[k]=f"Prices!$B${i}"
r0=10+len(plist)+1
head(pr,r0,"Labour & other",2)
lab=[("Crew size",2,'0'),("Days on the job",2,'0.0'),("Day rate per person (£)",180,GBP),("Strip-out & disposal (£ per m²)",10,GBP),("Access / scaffold / tower (£ lump)",350,GBP),("Skip (£ lump)",280,GBP),("Other (£ lump)",0,GBP)]
for i,(k,v,f) in enumerate(lab,r0+1):
    pr.cell(i,1,k).font=BLK; inp(pr.cell(i,2),v,f); P[k]=f"Prices!$B${i}"
# Job
jb=wb.create_sheet("Job",1)
for col,w in zip("ABCDE",[34,14,14,14,14]): jb.column_dimensions[col].width=w
jb["A1"]="Job details & measurements"; jb["A1"].font=H1
head(jb,3,"Customer",5)
for i,(k,v) in enumerate([("Customer name","Ms Example (EXAMPLE)"),("Property address","2 Example Close, Anytown"),("Date","18/12/2026"),("Quote reference","F-0001")],4):
    jb.cell(i,1,k).font=BLK; inp(jb.cell(i,2),v)
head(jb,9,"Flat roof areas (rectangles; split L-shapes into two)",5)
for j,h in enumerate(["Area","Length (m)","Width (m)","Area (m²)"],1):
    c=jb.cell(10,j,h); c.font=B; c.fill=GREY; c.border=BOX
ex=[("Rear extension (EXAMPLE)",5.0,3.5),("Garage (EXAMPLE)",5.5,2.8)]
for r in range(11,17):
    e=ex[r-11] if r-11<len(ex) else ("",None,None)
    inp(jb.cell(r,1),e[0]); inp(jb.cell(r,2),e[1],M); inp(jb.cell(r,3),e[2],M)
    fx(jb.cell(r,4),f"=B{r}*C{r}",M)
jb["A17"]="Total deck area"; jb["A17"].font=B; fx(jb["D17"],"=SUM(D11:D16)",M,B)
head(jb,19,"Edges (m)",5)
edges=[("Drip edge / gutter edge",10.5),("Wall upstand / abutment",8.5),("Kerb / raised edge",5.5),("Upstand height (m)",0.15)]
for i,(k,v) in enumerate(edges,20):
    jb.cell(i,1,k).font=BLK; inp(jb.cell(i,2),v,M)
head(jb,25,"Choices",5)
ch=[("System (GRP / EPDM / Felt)","GRP",None),("Replace deck boards? (Yes/No)","Yes",None),("Add insulation — area (m²), 0 = none",0,M),("Insulation layers",1,'0'),("Markup on cost",0.25,PCT),("Charge VAT? (Yes/No)","No",None),("VAT rate",0.20,PCT)]
for i,(k,v,f) in enumerate(ch,26):
    jb.cell(i,1,k).font=BLK; inp(jb.cell(i,2),v,f)
dv=DataValidation(type="list",formula1='"GRP,EPDM,Felt"'); jb.add_data_validation(dv); dv.add("B26")
dv2=DataValidation(type="list",formula1='"Yes,No"'); jb.add_data_validation(dv2); dv2.add("B27"); dv2.add("B31")
jb["B30"].comment=Comment("25% markup on cost = 20% margin on the selling price.","Calculator")
jb["B31"].comment=Comment("Only charge VAT if you are VAT registered (threshold £90,000, gov.uk).","Calculator")
# Quantities & Quote
q=wb.create_sheet("Quantities & Quote")
for col,w in zip("ABCDE",[54,14,18,14,16]): q.column_dimensions[col].width=w
q["A1"]="Materials list & costs"; q["A1"].font=H1
head(q,3,"Areas",5)
q["A4"]="Deck area (m²)"; fx(q["C4"],"=Job!D17",M,GRN)
q["A5"]="Upstand area (m²) = (wall + kerb) × upstand height"; fx(q["C5"],"=(Job!B21+Job!B22)*Job!B23",M)
q["A6"]="Area to cover (m²)"; fx(q["C6"],"=C4+C5",M)
q["A7"]="Edge length for trims (m)"; fx(q["C7"],"=Job!B20+Job!B21+Job!B22",M)
q["A8"]="System"; fx(q["C8"],"=Job!B26",None,GRN)
head(q,10,"Materials (only the chosen system's lines are counted)",5)
for j,h in enumerate(["Item","Quantity","Unit","Unit price","Cost"],1):
    c=q.cell(11,j,h); c.font=B; c.fill=GREY; c.border=BOX
G='$C$8="GRP"'; E='$C$8="EPDM"'; FL='$C$8="Felt"'
items=[
("GRP resin",f"=IF({G},ROUNDUP(C6*{S('GRP: laminating resin')}/{S('GRP: resin pack size')},0),0)","packs",P["GRP resin pack (£)"]),
("GRP topcoat",f"=IF({G},ROUNDUP(C6*{S('GRP: topcoat')}/{S('GRP: topcoat pack size')},0),0)","packs",P["GRP topcoat pack (£)"]),
("GRP glass mat",f"=IF({G},ROUNDUP(C6*(1+{S('GRP: glass mat lap allowance')})/{S('GRP: glass mat roll size')},0),0)","rolls",P["GRP glass mat roll (£)"]),
("GRP catalyst",f"=IF({G},ROUNDUP(C6*({S('GRP: laminating resin')}+{S('GRP: topcoat')})/{S('GRP: catalyst bottle covers')},0),0)","bottles",P["GRP catalyst bottle (£)"]),
("GRP trims",f"=IF({G},C7,0)","m",P["GRP trims (£ per m, average)"]),
("EPDM membrane",f"=IF({E},ROUNDUP((C6+C7*{S('EPDM: extra membrane for upstands/drip turn-down')})*(1+{S('EPDM: membrane waste allowance')}),0),0)","m²",P["EPDM membrane (£ per m²)"]),
("EPDM deck adhesive",f"=IF({E},ROUNDUP(C4/{S('EPDM: deck adhesive coverage')},0),0)","tins",P["EPDM deck adhesive tin (£)"]),
("EPDM contact adhesive",f"=IF({E},ROUNDUP(C7/{S('EPDM: contact adhesive coverage (perimeter)')},0),0)","tins",P["EPDM contact adhesive tin (£)"]),
("EPDM trims",f"=IF({E},C7,0)","m",P["EPDM trims (£ per m, average)"]),
("Felt underlay",f"=IF({FL},ROUNDUP(C6*(1+{S('Felt: lap allowance')})/{S('Felt: underlay roll size')},0),0)","rolls",P["Felt underlay roll (£)"]),
("Felt cap sheet",f"=IF({FL},ROUNDUP(C6*(1+{S('Felt: lap allowance')})/{S('Felt: cap sheet roll size')},0),0)","rolls",P["Felt cap sheet roll (£)"]),
("Felt primer",f"=IF({FL},ROUNDUP(C6/{S('Felt: primer coverage')},0),0)","tins",P["Felt primer tin (£)"]),
("Felt gas",f"=IF({FL},ROUNDUP(C6/{S('Felt: gas coverage')},0),0)","bottles",P["Felt gas bottle (£)"]),
("Felt trims / drip",f"=IF({FL},C7,0)","m",P["Felt trims/drip (£ per m, average)"]),
("Deck boards (OSB3)",f"=IF(Job!$B$27=\"Yes\",ROUNDUP(C4*(1+{S('Deck board waste')})/{S('Deck board size (OSB3 / ply 2440×1220)')},0),0)","boards",P["Deck board OSB3 18 mm (£ each)"]),
("Insulation boards",f"=ROUNDUP(Job!$B$28*Job!$B$29/{S('Insulation board size (2400×1200)')},0)","boards",P["Insulation board (£ each)"]),
("Fixings & sundries","=C4","m²",P["Fixings & sundries (£ per m²)"])]
first=12
for i,(k,qq,u,up) in enumerate(items,first):
    q.cell(i,1,k).font=BLK; q.cell(i,1).border=BOX
    fx(q.cell(i,2),qq,N2 if u in("m","m²") else N0); q.cell(i,3,u).font=BLK; q.cell(i,3).border=BOX
    fx(q.cell(i,4),"="+up,GBP,GRN); fx(q.cell(i,5),f"=B{i}*D{i}",GBP)
last=first+len(items)-1; mt=last+1
q.cell(mt,1,"Materials total").font=B; fx(q.cell(mt,5),f"=SUM(E{first}:E{last})",GBP,B)
lr=mt+2; head(q,lr,"Labour & other",5)
oth=[("Labour (crew × days × day rate)",f"={P['Crew size']}*{P['Days on the job']}*{P['Day rate per person (£)']}"),
("Strip-out & disposal",f"=C4*{P['Strip-out & disposal (£ per m²)']}"),("Access / scaffold / tower",f"={P['Access / scaffold / tower (£ lump)']}"),
("Skip",f"={P['Skip (£ lump)']}"),("Other",f"={P['Other (£ lump)']}")]
for i,(k,f) in enumerate(oth,lr+1):
    q.cell(i,1,k).font=BLK; fx(q.cell(i,5),f,GBP)
o1,o5=lr+1,lr+5; tc=o5+1
q.cell(tc,1,"Total cost to you").font=B; fx(q.cell(tc,5),f"=E{mt}+SUM(E{o1}:E{o5})",GBP,B)
q.cell(tc+1,1,"Markup").font=BLK; fx(q.cell(tc+1,5),f"=E{tc}*Job!B30",GBP)
q.cell(tc+2,1,"Price to customer (ex VAT)").font=B; fx(q.cell(tc+2,5),f"=E{tc}+E{tc+1}",GBP,B)
q.cell(tc+3,1,"Your profit on this job (before your own tax)").font=BLK; fx(q.cell(tc+3,5),f"=E{tc+1}",GBP)
# quote
qr=tc+6; head(q,qr,"CUSTOMER QUOTE (print or save as PDF)",5)
fx(q.cell(qr+1,1),"=Prices!B4",None,Font(name=F,bold=True,size=14))
fx(q.cell(qr+2,1),'=Prices!B5&"  ·  "&Prices!B6',None,GRN)
fx(q.cell(qr+4,1),'="Quote for: "&Job!B4',None,GRN); fx(q.cell(qr+5,1),'="Property: "&Job!B5',None,GRN); fx(q.cell(qr+6,1),'="Date: "&Job!B6&"   Ref: "&Job!B7',None,GRN)
d0=qr+8; q.cell(d0,1,"Description").font=B; q.cell(d0,5,"Price (£)").font=B
mk="(1+Job!$B$30)"
sysname='IF($C$8="GRP","GRP fibreglass",IF($C$8="EPDM","EPDM single-ply rubber","torch-on felt (underlay and mineral cap sheet)"))'
ql=[(f'="Supply and install new "&{sysname}&" flat roof to approx. "&TEXT(C4,"0.0")&" m²"&IF(Job!$B$27="Yes",", including new 18 mm OSB3 deck","")&IF(Job!$B$28>0,", including insulation","")&", with edge trims and upstands"',f"=(E{mt}+E{o1})*{mk}"),
('="Strip and dispose of existing roof covering"',f"=E{o1+1}*{mk}"),('="Access equipment"',f"=E{o1+2}*{mk}"),('="Waste removal and other items"',f"=(E{o1+3}+E{o1+4})*{mk}")]
for i,(d,p) in enumerate(ql,d0+1):
    c=q.cell(i,1,d); c.font=BLK; c.alignment=Alignment(wrap_text=True,vertical="top"); q.merge_cells(start_row=i,start_column=1,end_row=i,end_column=4)
    fx(q.cell(i,5),p,GBP)
q.row_dimensions[d0+1].height=45
st=d0+6
q.cell(st,1,"Subtotal (ex VAT)").font=B; fx(q.cell(st,5),f"=SUM(E{d0+1}:E{d0+4})",GBP,B)
q.cell(st+1,1,"VAT").font=BLK; fx(q.cell(st+1,5),f'=IF(Job!B31="Yes",E{st}*Job!B32,0)',GBP)
q.cell(st+2,1,"TOTAL").font=Font(name=F,bold=True,size=13); fx(q.cell(st+2,5),f"=E{st}+E{st+1}",GBP,Font(name=F,bold=True,size=13))
fx(q.cell(st+3,1),'=IF(Job!B31="Yes","Price includes VAT at "&TEXT(Job!B32,"0%")&".","Not VAT registered — no VAT charged.")')
for i,n in enumerate(['="This quote is valid for "&Prices!B7&" days."','="Not included unless stated: replacing joists or firrings, correcting falls, rotten timber found once the old roof is removed (priced and agreed before work), guttering and downpipes."','="Payment terms: [enter your terms]."'],st+5):
    c=q.cell(i,1,n); c.font=Font(name=F,size=9); c.alignment=Alignment(wrap_text=True); q.merge_cells(start_row=i,start_column=1,end_row=i,end_column=5)
q.row_dimensions[st+6].height=30
q.print_area=f"A{qr}:E{st+7}"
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
wb.save(OUT); print("saved", mt, tc, st)
