from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
from openpyxl.comments import Comment
from datetime import datetime
import os
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)), "UK-Fascia-Soffit-Guttering-Quote-Calculator.xlsx")
F="Arial"; BLUE=Font(name=F,color="0000FF"); BLK=Font(name=F); B=Font(name=F,bold=True); H1=Font(name=F,bold=True,size=16); H2=Font(name=F,bold=True,size=12,color="FFFFFF"); GRN=Font(name=F,color="008000")
RED=Font(name=F,bold=True,color="C00000"); SMALL=Font(name=F,size=8,italic=True,color="808080")
YEL=PatternFill("solid",fgColor="FFF2CC"); HDR=PatternFill("solid",fgColor="2F5D50"); GREY=PatternFill("solid",fgColor="F2F2F2"); PINK=PatternFill("solid",fgColor="F8CBAD")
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

# ---------------- How to use ----------------
hw=wb.active; hw.title="How to use"; hw.column_dimensions["A"].width=110
lines=[("UK Fascia, Soffit & Guttering (Roofline) Quote Calculator",H1),("",BLK),
("Measure each run, count the corners, outlets and downpipes. It gives a materials list in stock lengths, your cost, profit and a printable customer quote.",BLK),("",BLK),
("1. Prices tab: your details, merchant prices, stock lengths and bracket spacing (EXAMPLE values — replace them with yours).",BLK),
("2. Job tab: one row per run (e.g. front, back, each side). Lengths in METRES (9 m = 9, not 9000). Fascia, soffit and gutter lengths, plus corners, outlets, stop ends and downpipes with their height.",BLK),
("   Column K checks each row (text in a number cell, negatives, mm typed instead of metres, a downpipe with no height, fittings with no gutter). The CHECKS box under the table must say \"All OK\" before you quote.",BLK),
("3. Quantities & Quote tab: order list and the customer quote (print area set). Lines with nothing in them print blank.",BLK),("",BLK),
("How quantities are worked out: boards, gutter and downpipe are rounded up to whole stock lengths run by run (offcuts from one run are not assumed to fit another), with your waste allowance on top.",BLK),
("Unions = joints between gutter lengths on each run. Brackets = run length ÷ your spacing + 1 per run, plus the extra brackets you set per joint, outlet and corner.",BLK),
("Trims, vents and fixings are £-per-metre allowances, not a counted list — set them from what you normally spend.",BLK),("",BLK),
("Prices are ex-VAT. Only charge VAT if you are VAT registered (threshold £90,000 — gov.uk). Type Yes or No in Job!B25.",BLK),
("Bracket spacing and joint details must follow the gutter manufacturer's instructions (spacing is often closer near outlets and in snowy areas). Fascia/soffit fixings per manufacturer.",BLK),
("Working at height: plan access and edge protection properly — see HSE guidance on working at height.",BLK),("",BLK),
("Homeowner customers: if the job is agreed in their home, or by phone or email, they usually have a 14-day right to cancel (Consumer Contracts Regulations 2013), and you must give them the cancellation information and a cancellation form. This calculator does NOT include that wording — get it from your trade body or the model form on legislation.gov.uk.",RED),
("Estimating aid only. You are responsible for checking quantities, prices and the quote before you order or send it.",RED),("",BLK),
("Colour key: yellow cells with blue text = you type. The rest is calculated. Grey columns L–T on the Job tab are helpers — leave them alone. Opens with an EXAMPLE job.",BLK)]
for i,(t,f) in enumerate(lines,1):
    c=hw.cell(i,1,t); c.font=f; c.alignment=Alignment(wrap_text=True)

# ---------------- Prices ----------------
pr=wb.create_sheet("Prices"); pr.column_dimensions["A"].width=50; pr.column_dimensions["B"].width=16
pr["A1"]="Your details & prices (EXAMPLE values — replace with yours)"; pr["A1"].font=H1
head(pr,3,"Your business",2)
for i,(k,v) in enumerate([("Business name",""),("Phone",""),("Email",""),("Quote valid for (days)",30)],4):
    pr.cell(i,1,k).font=BLK; inp(pr.cell(i,2),v,"@" if i<7 else '0')
dv(pr,"whole","B7",1,365,"Days the quote is valid: a whole number from 1 to 365.")
head(pr,9,"Stock lengths & spacing",2)
P={}
spec=[("Fascia board stock length (m)",5,M),("Soffit board stock length (m)",5,M),("Gutter stock length (m)",4,M),("Downpipe stock length (m)",2.5,M),
("Gutter bracket spacing (m)",0.8,M),("Downpipe clip spacing (m)",1.8,M),("Extra brackets per joint, outlet or corner",1,'0'),("Waste / offcut allowance",0.10,PCT)]
for i,(k,v,f) in enumerate(spec,10):
    pr.cell(i,1,k).font=BLK; inp(pr.cell(i,2),v,f); P[k]=f"Prices!$B${i}"
dv(pr,"decimal","B10:B15",0.1,20,"Stock lengths and spacings are in metres, between 0.1 and 20.")
dv(pr,"whole","B16",0,4,"Extra brackets per joint/outlet/corner: 0 to 4 (check the manufacturer's instructions).")
dv(pr,"decimal","B17",0,0.5,"Waste allowance between 0% and 50% (type 10% or 0.1).")
pr["B16"].comment=Comment("Many systems need a bracket close to each union, outlet and corner. Set 0 if yours does not — check the manufacturer's fitting instructions.","Calculator")
ms=10+len(spec)+1; head(pr,ms,"Material prices (ex VAT)",2)
mats=[("Fascia board (per length)",38),("Soffit board (per length)",22),("Gutter (per length)",9.5),("Gutter union / joint",3.2),("Gutter bracket",1.1),("Stop end",2.2),
("Running outlet",4.5),("Corner (internal or external)",5.5),("Downpipe (per length)",9),("Downpipe clip",1.2),("Shoe",3),("Offset / swan-neck set",9),
("Fascia trims, joints & corners allowance (£ per m of fascia)",1.5),("Soffit vents allowance (£ per m of soffit)",0.8),("Fixings & sundries allowance (£ per m of fascia + gutter)",0.6)]
for i,(k,v) in enumerate(mats,ms+1):
    pr.cell(i,1,k).font=BLK; inp(pr.cell(i,2),v,GBP); P[k]=f"Prices!$B${i}"
dv(pr,"decimal",f"B{ms+1}:B{ms+len(mats)}",0,10000,"Prices must be numbers (ex VAT), 0 or more.")
r0=ms+len(mats)+2; head(pr,r0,"Labour & other (ex VAT)",2)
lab=[("Crew size",2,'0'),("Days on the job",2,'0.0'),("Day rate per person (£)",180,GBP),("Strip-out & disposal (£ per m of fascia)",3,GBP),("Strip-out & disposal (£ per m of gutter only)",1,GBP),
("Access: scaffold / tower (£ lump)",450,GBP),("Skip / waste (£ lump)",120,GBP),("Other (£ lump)",0,GBP)]
for i,(k,v,f) in enumerate(lab,r0+1):
    pr.cell(i,1,k).font=BLK; inp(pr.cell(i,2),v,f); P[k]=f"Prices!$B${i}"
dv(pr,"decimal",f"B{r0+1}:B{r0+len(lab)}",0,100000,"Must be a number, 0 or more.")
pr.cell(r0+len(lab)+2,1,"Strip-out: runs with fascia use the fascia rate (covers the whole roofline on that run); runs with gutter but no fascia use the gutter-only rate.").font=SMALL

# ---------------- Job ----------------
jb=wb.create_sheet("Job",1)
widths=[22,11,11,11,9,9,9,10,12,12,26]+[7]*9
for col,w in zip("ABCDEFGHIJKLMNOPQRST",widths): jb.column_dimensions[col].width=w
jb["A1"]="Job details & measurements"; jb["A1"].font=H1
head(jb,3,"Customer",11)
for i,(k,v) in enumerate([("Customer","Mr Example (EXAMPLE)"),("Address","3 Example Way, Anytown"),("Date",datetime(2026,12,18)),("Quote ref","R-0001")],4):
    jb.cell(i,1,k).font=BLK; inp(jb.cell(i,2),v,"dd/mm/yyyy" if i==6 else "@"); jb.merge_cells(start_row=i,start_column=2,end_row=i,end_column=5)
head(jb,9,"Runs (one row per elevation / run) — lengths in metres",11)
hd=["Run","Fascia (m)","Soffit (m)","Gutter (m)","Corners","Outlets","Stop ends","Downpipes","Downpipe height each (m)","Offsets / swan-necks","Check"]
for j,h in enumerate(hd,1):
    c=jb.cell(10,j,h); c.font=B; c.fill=GREY; c.border=BOX; c.alignment=Alignment(wrap_text=True,vertical="center")
for j,L in enumerate("LMNOPQRST"):
    c=jb.cell(10,12+j,"helper "+"BCDEFGHIJ"[j]); c.font=SMALL; c.fill=GREY; c.alignment=Alignment(wrap_text=True)
jb.row_dimensions[10].height=45
ex=[("Front (EXAMPLE)",9,9,9,0,1,2,1,5.2,1),("Back (EXAMPLE)",9,9,9,0,1,2,1,5.2,1),("Side gables (EXAMPLE)",11,0,0,0,0,0,0,0,0)]
for r in range(11,19):
    e=ex[r-11] if r-11<len(ex) else ("",)+(None,)*9
    for j,v in enumerate(e,1): inp(jb.cell(r,j),v, None if j==1 else (M if j in (2,3,4,9) else '0'))
    # helpers: numbers only, never negative
    for j,src in enumerate("BCDEFGHIJ"):
        c=jb.cell(r,12+j,f"=IF(ISNUMBER({src}{r}),MAX(0,{src}{r}),0)"); c.font=SMALL; c.number_format='0.##'
    rg=f"B{r}:J{r}"
    k=(f'=IF(COUNTA({rg})=0,"",IF(SUMPRODUCT(--ISTEXT({rg}))>0,"TEXT IN A NUMBER CELL",IF(COUNTIF({rg},"<0")>0,"NEGATIVE NUMBER",'
       f'IF(MAX(B{r}:D{r})>50,"OVER 50 m — mm typed?",IF(AND(N(H{r})>0,N(I{r})<=0),"DOWNPIPE HEIGHT MISSING",'
       f'IF(AND(N(I{r})>0,N(H{r})<=0),"HEIGHT BUT NO DOWNPIPES",IF(N(I{r})>15,"HEIGHT OVER 15 m — check",'
       f'IF(AND(N(D{r})<=0,N(E{r})+N(F{r})+N(G{r})+N(H{r})>0),"FITTINGS BUT NO GUTTER","OK"))))))))')
    fx(jb.cell(r,11),k,None,B)
jb.conditional_formatting.add("K11:K18",FormulaRule(formula=['AND(K11<>"",K11<>"OK")'],fill=PINK))
dv(jb,"decimal","B11:D18",0,200,"Length in METRES (e.g. 9.5), between 0 and 200.")
dv(jb,"whole","E11:H18",0,50,"Whole number from 0 to 50.")
dv(jb,"whole","J11:J18",0,50,"Whole number from 0 to 50.")
dv(jb,"decimal","I11:I18",0,20,"Height of EACH downpipe in metres (e.g. 5.2), 0 to 20.")
jb["A19"]="Totals"; jb["A19"].font=B
for j in range(2,11):
    H="LMNOPQRST"[j-2]
    if j==9: fx(jb.cell(19,j),"=SUMPRODUCT(R11:R18,S11:S18)",M,B); continue
    fx(jb.cell(19,j),f"=SUM({H}11:{H}18)",M if j in (2,3,4) else '0',B)
jb["I20"]="(total downpipe metres)"; jb["I20"].font=Font(name=F,size=8,italic=True)
jb["A22"]="CHECKS"; jb["A22"].font=B; jb["A22"].alignment=Alignment(vertical="top")
jb["L24"]="=IF(ISNUMBER(B24),MAX(0,IF(B24>3,B24/100,B24)),0)"
jb["L25"]='=UPPER(LEFT(TRIM(B25),1))'
jb["L26"]="=IF(ISNUMBER(B26),IF(B26>1,B26/100,B26),0)"
for a in ("L24","L25","L26"): jb[a].font=SMALL
jb["L24"].number_format=PCT; jb["L26"].number_format=PCT
specs=",".join(f"Prices!B{i}" for i in range(10,16))
jb["L22"]=('=IF(SUMPRODUCT((K11:K18<>"")*(K11:K18<>"OK"))>0,SUMPRODUCT((K11:K18<>"")*(K11:K18<>"OK"))&" run row(s) to fix (see column K). ","")'
           '&IF(AND(L25<>"Y",L25<>"N"),"VAT: type Yes or No in B25. ","")'
           '&IF(OR(NOT(ISNUMBER(B24)),N(B24)<0),"Markup must be a number (e.g. 25%). ","")'
           '&IF(AND(L25="Y",OR(L26<=0,L26>0.3)),"VAT rate looks wrong. ","")'
           f'&IF(COUNTIF(Prices!B10:B15,">0")<6,"Prices tab: a stock length or spacing is blank or 0. ","")'
           '&IF(B19+C19+D19=0,"No measurements entered. ","")')
jb["L22"].font=SMALL
jb["B22"]='=IF(L22="","All OK",TRIM(L22))'; jb["B22"].font=B; jb["B22"].alignment=Alignment(wrap_text=True,vertical="top")
jb.merge_cells("B22:K22"); jb.row_dimensions[22].height=30
jb.conditional_formatting.add("B22",FormulaRule(formula=['$B$22<>"All OK"'],fill=PINK))
jb["A24"]="Markup on cost"; inp(jb["B24"],0.25,PCT)
jb["A25"]="Charge VAT? (Yes/No)"; inp(jb["B25"],"No")
jb["A26"]="VAT rate"; inp(jb["B26"],0.20,PCT)
dv(jb,None,"B25",lst='"Yes,No"',msg="Type Yes or No.")
dv(jb,"decimal","B24",0,3,"Markup between 0% and 300% (type 25% or 0.25).")
dv(jb,"decimal","B26",0,0.3,"VAT rate between 0% and 30% (standard rate is 20%).")
jb["B25"].comment=Comment("Only charge VAT if you're VAT registered (threshold £90,000, gov.uk).","Calculator")
jb.print_area="A1:K26"

# ---------------- Quantities & Quote ----------------
q=wb.create_sheet("Quantities & Quote")
for col,w in zip("ABCDE",[50,12,12,14,16]): q.column_dimensions[col].width=w
q["A1"]="Materials list & costs"; q["A1"].font=H1
for j,h in enumerate(["Item","Quantity","Unit","Unit price","Cost"],1):
    c=q.cell(3,j,h); c.font=B; c.fill=GREY; c.border=BOX
W=f"(1+MAX(0,N({P['Waste / offcut allowance']})))"
def g(p,expr): return f"=IF(N({p})>0,{expr},0)"
fl,sl,gl,dl=P['Fascia board stock length (m)'],P['Soffit board stock length (m)'],P['Gutter stock length (m)'],P['Downpipe stock length (m)']
bs,cs,xb=P['Gutter bracket spacing (m)'],P['Downpipe clip spacing (m)'],P['Extra brackets per joint, outlet or corner']
R=lambda c: f"Job!${c}$11:${c}$18"
items=[("Fascia boards",g(fl,f"SUMPRODUCT(ROUNDUP({R('L')}*{W}/{fl},0))"),"lengths",P["Fascia board (per length)"]),
("Soffit boards",g(sl,f"SUMPRODUCT(ROUNDUP({R('M')}*{W}/{sl},0))"),"lengths",P["Soffit board (per length)"]),
("Gutter",g(gl,f"SUMPRODUCT(ROUNDUP({R('N')}*{W}/{gl},0))"),"lengths",P["Gutter (per length)"]),
("Gutter unions / joints",g(gl,f"SUMPRODUCT(({R('N')}>0)*(ROUNDUP({R('N')}/{gl},0)-1))"),"each",P["Gutter union / joint"]),
("Gutter brackets",g(bs,f"SUMPRODUCT(({R('N')}>0)*(ROUNDUP({R('N')}/{bs},0)+1))+MAX(0,N({xb}))*(B7+Job!F19+Job!E19)"),"each",P["Gutter bracket"]),
("Stop ends","=Job!G19","each",P["Stop end"]),("Running outlets","=Job!F19","each",P["Running outlet"]),("Corners","=Job!E19","each",P["Corner (internal or external)"]),
("Downpipe",g(dl,f"SUMPRODUCT({R('R')}*ROUNDUP({R('S')}*{W}/{dl},0))"),"lengths",P["Downpipe (per length)"]),
("Downpipe clips",g(cs,f"SUMPRODUCT(({R('R')}>0)*({R('S')}>0)*{R('R')}*(ROUNDUP({R('S')}/{cs},0)+1))"),"each",P["Downpipe clip"]),
("Shoes","=Job!H19","each",P["Shoe"]),("Offsets / swan-neck sets","=Job!J19","each",P["Offset / swan-neck set"]),
("Fascia trims, joints & corners (allowance)","=Job!B19","m",P["Fascia trims, joints & corners allowance (£ per m of fascia)"]),
("Soffit vents (allowance)","=Job!C19","m",P["Soffit vents allowance (£ per m of soffit)"]),("Fixings & sundries (allowance)","=Job!B19+Job!D19","m",P["Fixings & sundries allowance (£ per m of fascia + gutter)"])]
assert items[3][0].startswith("Gutter unions")  # unions are row 7, used by the brackets formula
for i,(k,qq,u,up) in enumerate(items,4):
    q.cell(i,1,k).font=BLK; q.cell(i,1).border=BOX
    fx(q.cell(i,2),qq,M if u=="m" else N0); q.cell(i,3,u).font=BLK; q.cell(i,3).border=BOX
    fx(q.cell(i,4),"="+up,GBP,GRN); fx(q.cell(i,5),f"=ROUND(B{i}*N(D{i}),2)",GBP)
last=3+len(items); mt=last+1
q.cell(mt,1,"Materials total").font=B; fx(q.cell(mt,5),f"=SUM(E4:E{last})",GBP,B)
o=mt+2
oth=[("Labour",f"=N({P['Crew size']})*N({P['Days on the job']})*N({P['Day rate per person (£)']})"),
("Strip-out & disposal",f"=SUMPRODUCT({R('L')}*N({P['Strip-out & disposal (£ per m of fascia)']})+({R('L')}=0)*{R('N')}*N({P['Strip-out & disposal (£ per m of gutter only)']}))"),
("Access",f"=N({P['Access: scaffold / tower (£ lump)']})"),("Skip / waste",f"=N({P['Skip / waste (£ lump)']})"),("Other",f"=N({P['Other (£ lump)']})")]
for i,(k,f) in enumerate(oth,o):
    q.cell(i,1,k).font=BLK; fx(q.cell(i,5),f,GBP)
tc=o+5
q.cell(tc,1,"Total cost to you").font=B; fx(q.cell(tc,5),f"=E{mt}+SUM(E{o}:E{o+4})",GBP,B)
q.cell(tc+1,1,"Markup").font=BLK; fx(q.cell(tc+1,5),f"=E{tc}*Job!$L$24",GBP)
q.cell(tc+2,1,"Price to customer (ex VAT, before rounding the quote lines)").font=B; fx(q.cell(tc+2,5),f"=E{tc}+E{tc+1}",GBP,B)
q.cell(tc+3,1,"Your profit on this job (before your own tax)").font=BLK; fx(q.cell(tc+3,5),f"=E{tc+1}",GBP)
qr=tc+6; head(q,qr,"CUSTOMER QUOTE (print or save as PDF)",5)
fx(q.cell(qr+1,1),'=IF(Prices!B4="","[Your business name — Prices tab]",Prices!B4)',None,Font(name=F,bold=True,size=14))
fx(q.cell(qr+2,1),'=Prices!B5&IF(AND(Prices!B5<>"",Prices!B6<>"")," · ","")&Prices!B6',None,GRN)
fx(q.cell(qr+3,1),'=IF(Job!B22="All OK","","CHECK BEFORE SENDING: "&Job!B22)',None,RED)
fx(q.cell(qr+4,1),'="Quote for: "&Job!B4',None,GRN); fx(q.cell(qr+5,1),'="Property: "&Job!B5',None,GRN)
fx(q.cell(qr+6,1),'="Date: "&IF(ISNUMBER(Job!B6),TEXT(Job!B6,"dd/mm/yyyy"),Job!B6)&"   Ref: "&Job!B7',None,GRN)
d0=qr+8; q.cell(d0,1,"Description").font=B; q.cell(d0,5,"Price (£)").font=B
mk="(1+Job!$L$24)"
parts=('=IF(Job!B19>0,"; new uPVC fascia ("&TEXT(Job!B19,"0.0")&" m)","")&IF(Job!C19>0,"; soffit ("&TEXT(Job!C19,"0.0")&" m)","")'
       '&IF(Job!D19>0,"; guttering ("&TEXT(Job!D19,"0.0")&" m)","")&IF(Job!H19>0,"; "&Job!H19&IF(Job!H19=1," downpipe"," downpipes"),"")')
hc=q.cell(d0+1,7,parts); hc.font=SMALL; q.cell(d0,7,"helper (not printed)").font=SMALL; q.column_dimensions["G"].width=10
ql=[(f'=IF(G{d0+1}="","Supply and fit materials","Supply and fit "&MID(G{d0+1},3,500)&", including the fittings and fixings needed")',f"(E{mt}+E{o})*{mk}"),
(f'=IF(E{d0+2}="","","Remove and dispose of the existing roofline being replaced")',f"E{o+1}*{mk}"),
(f'=IF(E{d0+3}="","","Access equipment")',f"E{o+2}*{mk}"),(f'=IF(E{d0+4}="","","Waste removal and other items")',f"(E{o+3}+E{o+4})*{mk}")]
for i,(d,pp) in enumerate(ql,d0+1):
    c=q.cell(i,1,d); c.font=BLK; c.alignment=Alignment(wrap_text=True,vertical="top"); q.merge_cells(start_row=i,start_column=1,end_row=i,end_column=4)
    fx(q.cell(i,5),f'=IF(ROUND({pp},2)=0,"",ROUND({pp},2))',GBP)
q.row_dimensions[d0+1].height=45
st=d0+6
q.cell(st,1,"Subtotal (ex VAT)").font=B; fx(q.cell(st,5),f"=SUM(E{d0+1}:E{d0+4})",GBP,B)
q.cell(st+1,1,"VAT").font=BLK; fx(q.cell(st+1,5),f'=IF(Job!$L$25="Y",ROUND(E{st}*Job!$L$26,2),0)',GBP)
q.cell(st+2,1,"TOTAL").font=Font(name=F,bold=True,size=13); fx(q.cell(st+2,5),f"=E{st}+E{st+1}",GBP,Font(name=F,bold=True,size=13))
fx(q.cell(st+3,1),'=IF(Job!$L$25="Y","Price includes VAT at "&TEXT(Job!$L$26,"0%")&".",IF(Job!$L$25="N","Not VAT registered — no VAT charged.","CHECK VAT: type Yes or No on the Job tab."))')
for i,n in enumerate(['=IF(ISNUMBER(Prices!B7),"This quote is valid for "&Prices!B7&" days.","")','="Not included unless stated: repairs to rafter ends or brickwork found once the old boards are removed (priced and agreed before work), drainage below ground."'],st+5):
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
q.page_setup.orientation = "portrait"   # the customer quote prints portrait
hw.page_setup.fitToHeight = 1   # How-to fits on one page
wb.save(OUT); print("saved",mt,tc,qr,st)
