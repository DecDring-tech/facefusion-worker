from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.comments import Comment
import os
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)), "UK-Fascia-Soffit-Guttering-Quote-Calculator.xlsx")
F="Arial"; BLUE=Font(name=F,color="0000FF"); BLK=Font(name=F); B=Font(name=F,bold=True); H1=Font(name=F,bold=True,size=16); H2=Font(name=F,bold=True,size=12,color="FFFFFF"); GRN=Font(name=F,color="008000")
YEL=PatternFill("solid",fgColor="FFF2CC"); HDR=PatternFill("solid",fgColor="2F5D50"); GREY=PatternFill("solid",fgColor="F2F2F2")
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
hw=wb.active; hw.title="How to use"; hw.column_dimensions["A"].width=110
for i,(t,f) in enumerate([("UK Fascia, Soffit & Guttering (Roofline) Quote Calculator",H1),("",BLK),
("Measure each run, count the corners, outlets and downpipes — get a materials list in stock lengths, your cost, profit and a printable customer quote.",BLK),("",BLK),
("1. Prices tab: your details, merchant prices, stock lengths and bracket spacing (EXAMPLE values — replace).",BLK),
("2. Job tab: one row per run (e.g. front, back, sides): fascia, soffit and gutter lengths, plus corners, outlets, stop ends and downpipes.",BLK),
("3. Quantities & Quote tab: order list and the customer quote (print area set).",BLK),("",BLK),
("Notes: bracket spacing and joint details must follow the gutter manufacturer's instructions (spacing is often closer near outlets and in snowy areas). Fascia/soffit fixings per manufacturer. Estimating aid only.",BLK),
("Colour key: yellow cells with blue text = you type. The rest is calculated. Opens with an EXAMPLE job.",BLK)],1):
    c=hw.cell(i,1,t); c.font=f; c.alignment=Alignment(wrap_text=True)
pr=wb.create_sheet("Prices"); pr.column_dimensions["A"].width=50; pr.column_dimensions["B"].width=16
pr["A1"]="Your details & prices (EXAMPLE values — replace with yours)"; pr["A1"].font=H1
head(pr,3,"Your business",2)
for i,(k,v) in enumerate([("Business name","[Your business name]"),("Phone","[Your phone]"),("Email","[Your email]"),("Quote valid for (days)",30)],4):
    pr.cell(i,1,k).font=BLK; inp(pr.cell(i,2),v)
head(pr,9,"Stock lengths & spacing",2)
P={}
spec=[("Fascia board stock length (m)",5,M),("Soffit board stock length (m)",5,M),("Gutter stock length (m)",4,M),("Downpipe stock length (m)",2.5,M),
("Gutter bracket spacing (m)",0.8,M),("Downpipe clip spacing (m)",1.8,M),("Waste / offcut allowance",0.10,PCT)]
for i,(k,v,f) in enumerate(spec,10):
    pr.cell(i,1,k).font=BLK; inp(pr.cell(i,2),v,f); P[k]=f"Prices!$B${i}"
head(pr,18,"Material prices",2)
mats=[("Fascia board (per length)",38),("Soffit board (per length)",22),("Gutter (per length)",9.5),("Gutter union / joint",3.2),("Gutter bracket",1.1),("Stop end",2.2),
("Running outlet",4.5),("Corner (internal or external)",5.5),("Downpipe (per length)",9),("Downpipe clip",1.2),("Shoe",3),("Offset / swan-neck set",9),
("Fascia trims, joints & corners (per m of fascia)",1.5),("Soffit vents (per m of soffit)",0.8),("Fixings & sundries (per m of fascia)",0.9)]
for i,(k,v) in enumerate(mats,19):
    pr.cell(i,1,k).font=BLK; inp(pr.cell(i,2),v,GBP); P[k]=f"Prices!$B${i}"
r0=19+len(mats)+1; head(pr,r0,"Labour & other",2)
lab=[("Crew size",2,'0'),("Days on the job",2,'0.0'),("Day rate per person (£)",180,GBP),("Strip-out & disposal (£ per m of fascia)",3,GBP),("Access: scaffold / tower (£ lump)",450,GBP),("Skip / waste (£ lump)",120,GBP),("Other (£ lump)",0,GBP)]
for i,(k,v,f) in enumerate(lab,r0+1):
    pr.cell(i,1,k).font=BLK; inp(pr.cell(i,2),v,f); P[k]=f"Prices!$B${i}"
jb=wb.create_sheet("Job",1)
widths=[22,11,11,11,9,9,9,10,12,12]
for col,w in zip("ABCDEFGHIJ",widths): jb.column_dimensions[col].width=w
jb["A1"]="Job details & measurements"; jb["A1"].font=H1
head(jb,3,"Customer",10)
for i,(k,v) in enumerate([("Customer","Mr Example (EXAMPLE)"),("Address","3 Example Way, Anytown"),("Date","18/12/2026"),("Quote ref","R-0001")],4):
    jb.cell(i,1,k).font=BLK; inp(jb.cell(i,2),v); jb.merge_cells(start_row=i,start_column=2,end_row=i,end_column=5)
head(jb,9,"Runs (one row per elevation / run)",10)
hd=["Run","Fascia (m)","Soffit (m)","Gutter (m)","Corners","Outlets","Stop ends","Downpipes","Downpipe height each (m)","Offsets / swan-necks"]
for j,h in enumerate(hd,1):
    c=jb.cell(10,j,h); c.font=B; c.fill=GREY; c.border=BOX; c.alignment=Alignment(wrap_text=True,vertical="center")
jb.row_dimensions[10].height=45
ex=[("Front (EXAMPLE)",9,9,9,0,1,2,1,5.2,1),("Back (EXAMPLE)",9,9,9,0,1,2,1,5.2,1),("Side gables (EXAMPLE)",11,0,0,0,0,0,0,0,0)]
for r in range(11,19):
    e=ex[r-11] if r-11<len(ex) else ("",)+(None,)*9
    for j,v in enumerate(e,1): inp(jb.cell(r,j),v, None if j==1 else (M if j in (2,3,4,9) else '0'))
jb["A19"]="Totals"; jb["A19"].font=B
for j in range(2,11):
    L=jb.cell(11,j).column_letter
    if j==9: fx(jb.cell(19,j),"=SUMPRODUCT(H11:H18,I11:I18)",M,B); continue
    fx(jb.cell(19,j),f"=SUM({L}11:{L}18)",M if j in (2,3,4) else '0',B)
jb["I20"]="(total downpipe metres)"; jb["I20"].font=Font(name=F,size=8,italic=True)
jb["A22"]="Gutter runs (count of rows with gutter)"; fx(jb["D22"],'=COUNTIF(D11:D18,">0")','0')
jb["A24"]="Markup on cost"; inp(jb["B24"],0.25,PCT)
jb["A25"]="Charge VAT? (Yes/No)"; inp(jb["B25"],"No")
jb["A26"]="VAT rate"; inp(jb["B26"],0.20,PCT)
dv=DataValidation(type="list",formula1='"Yes,No"'); jb.add_data_validation(dv); dv.add("B25")
jb["B25"].comment=Comment("Only charge VAT if you're VAT registered (threshold £90,000, gov.uk).","Calculator")
q=wb.create_sheet("Quantities & Quote")
for col,w in zip("ABCDE",[50,12,12,14,16]): q.column_dimensions[col].width=w
q["A1"]="Materials list & costs"; q["A1"].font=H1
for j,h in enumerate(["Item","Quantity","Unit","Unit price","Cost"],1):
    c=q.cell(3,j,h); c.font=B; c.fill=GREY; c.border=BOX
W=f"(1+{P['Waste / offcut allowance']})"
items=[("Fascia boards",f"=ROUNDUP(Job!B19*{W}/{P['Fascia board stock length (m)']},0)","lengths",P["Fascia board (per length)"]),
("Soffit boards",f"=ROUNDUP(Job!C19*{W}/{P['Soffit board stock length (m)']},0)","lengths",P["Soffit board (per length)"]),
("Gutter",f"=ROUNDUP(Job!D19*{W}/{P['Gutter stock length (m)']},0)","lengths",P["Gutter (per length)"]),
("Gutter unions / joints","=SUMPRODUCT((Job!D11:D18>0)*(ROUNDUP(Job!D11:D18/"+P['Gutter stock length (m)']+",0)-1))","each",P["Gutter union / joint"]),
("Gutter brackets","=SUMPRODUCT((Job!D11:D18>0)*(ROUNDUP(Job!D11:D18/"+P['Gutter bracket spacing (m)']+",0)+1))","each",P["Gutter bracket"]),
("Stop ends","=Job!G19","each",P["Stop end"]),("Running outlets","=Job!F19","each",P["Running outlet"]),("Corners","=Job!E19","each",P["Corner (internal or external)"]),
("Downpipe",f"=ROUNDUP(Job!I19*{W}/{P['Downpipe stock length (m)']},0)","lengths",P["Downpipe (per length)"]),
("Downpipe clips","=SUMPRODUCT((Job!H11:H18>0)*Job!H11:H18*(ROUNDUP(Job!I11:I18/"+P['Downpipe clip spacing (m)']+",0)+1))","each",P["Downpipe clip"]),
("Shoes","=Job!H19","each",P["Shoe"]),("Offsets / swan-neck sets","=Job!J19","each",P["Offset / swan-neck set"]),
("Fascia trims, joints & corners","=Job!B19","m",P["Fascia trims, joints & corners (per m of fascia)"]),
("Soffit vents","=Job!C19","m",P["Soffit vents (per m of soffit)"]),("Fixings & sundries","=Job!B19","m",P["Fixings & sundries (per m of fascia)"])]
for i,(k,qq,u,up) in enumerate(items,4):
    q.cell(i,1,k).font=BLK; q.cell(i,1).border=BOX
    fx(q.cell(i,2),qq,M if u=="m" else N0); q.cell(i,3,u).font=BLK; q.cell(i,3).border=BOX
    fx(q.cell(i,4),"="+up,GBP,GRN); fx(q.cell(i,5),f"=B{i}*D{i}",GBP)
last=3+len(items); mt=last+1
q.cell(mt,1,"Materials total").font=B; fx(q.cell(mt,5),f"=SUM(E4:E{last})",GBP,B)
o=mt+2
oth=[("Labour",f"={P['Crew size']}*{P['Days on the job']}*{P['Day rate per person (£)']}"),("Strip-out & disposal",f"=Job!B19*{P['Strip-out & disposal (£ per m of fascia)']}"),
("Access",f"={P['Access: scaffold / tower (£ lump)']}"),("Skip / waste",f"={P['Skip / waste (£ lump)']}"),("Other",f"={P['Other (£ lump)']}")]
for i,(k,f) in enumerate(oth,o):
    q.cell(i,1,k).font=BLK; fx(q.cell(i,5),f,GBP)
tc=o+5
q.cell(tc,1,"Total cost to you").font=B; fx(q.cell(tc,5),f"=E{mt}+SUM(E{o}:E{o+4})",GBP,B)
q.cell(tc+1,1,"Markup").font=BLK; fx(q.cell(tc+1,5),f"=E{tc}*Job!B24",GBP)
q.cell(tc+2,1,"Price to customer (ex VAT)").font=B; fx(q.cell(tc+2,5),f"=E{tc}+E{tc+1}",GBP,B)
q.cell(tc+3,1,"Your profit on this job (before your own tax)").font=BLK; fx(q.cell(tc+3,5),f"=E{tc+1}",GBP)
qr=tc+6; head(q,qr,"CUSTOMER QUOTE (print or save as PDF)",5)
fx(q.cell(qr+1,1),"=Prices!B4",None,Font(name=F,bold=True,size=14)); fx(q.cell(qr+2,1),'=Prices!B5&"  ·  "&Prices!B6',None,GRN)
fx(q.cell(qr+4,1),'="Quote for: "&Job!B4',None,GRN); fx(q.cell(qr+5,1),'="Property: "&Job!B5',None,GRN); fx(q.cell(qr+6,1),'="Date: "&Job!B6&"   Ref: "&Job!B7',None,GRN)
d0=qr+8; q.cell(d0,1,"Description").font=B; q.cell(d0,5,"Price (£)").font=B
mk="(1+Job!$B$24)"
ql=[('="Supply and fit new uPVC fascia ("&TEXT(Job!B19,"0.0")&" m)"&IF(Job!C19>0,", soffit ("&TEXT(Job!C19,"0.0")&" m)","")&IF(Job!D19>0,", guttering ("&TEXT(Job!D19,"0.0")&" m)","")&IF(Job!H19>0," and "&Job!H19&" downpipe(s)","")&", including brackets, outlets, joints, trims and vents"',f"=(E{mt}+E{o})*{mk}"),
('="Remove and dispose of existing roofline"',f"=E{o+1}*{mk}"),('="Access equipment"',f"=E{o+2}*{mk}"),('="Waste removal and other items"',f"=(E{o+3}+E{o+4})*{mk}")]
for i,(d,pp) in enumerate(ql,d0+1):
    c=q.cell(i,1,d); c.font=BLK; c.alignment=Alignment(wrap_text=True,vertical="top"); q.merge_cells(start_row=i,start_column=1,end_row=i,end_column=4)
    fx(q.cell(i,5),pp,GBP)
q.row_dimensions[d0+1].height=45
st=d0+6
q.cell(st,1,"Subtotal (ex VAT)").font=B; fx(q.cell(st,5),f"=SUM(E{d0+1}:E{d0+4})",GBP,B)
q.cell(st+1,1,"VAT").font=BLK; fx(q.cell(st+1,5),f'=IF(Job!B25="Yes",E{st}*Job!B26,0)',GBP)
q.cell(st+2,1,"TOTAL").font=Font(name=F,bold=True,size=13); fx(q.cell(st+2,5),f"=E{st}+E{st+1}",GBP,Font(name=F,bold=True,size=13))
fx(q.cell(st+3,1),'=IF(Job!B25="Yes","Price includes VAT at "&TEXT(Job!B26,"0%")&".","Not VAT registered — no VAT charged.")')
for i,n in enumerate(['="This quote is valid for "&Prices!B7&" days."','="Not included unless stated: repairs to rafter ends or brickwork found once the old boards are removed (priced and agreed before work), drainage below ground."'],st+5):
    c=q.cell(i,1,n); c.font=Font(name=F,size=9); c.alignment=Alignment(wrap_text=True); q.merge_cells(start_row=i,start_column=1,end_row=i,end_column=5); q.row_dimensions[i].height=26
q.print_area=f"A{qr}:E{st+6}"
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
wb.save(OUT); print("saved",mt,tc,st)
