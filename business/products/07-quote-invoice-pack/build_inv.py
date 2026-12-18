from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
import datetime
import os
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)), "Trades-Quote-and-Invoice-Template-UK.xlsx")
F="Arial"; BLUE=Font(name=F,color="0000FF"); BLK=Font(name=F); B=Font(name=F,bold=True); H1=Font(name=F,bold=True,size=16)
WH=Font(name=F,bold=True,color="FFFFFF"); YEL=PatternFill("solid",fgColor="FFF2CC"); HDR=PatternFill("solid",fgColor="333F50"); GRN=Font(name=F,color="008000")
thin=Side(style="thin",color="BFBFBF"); BOX=Border(left=thin,right=thin,top=thin,bottom=thin)
GBP='£#,##0.00;(£#,##0.00);-'
wb=Workbook()
hw=wb.active; hw.title="How to use"; hw.column_dimensions["A"].width=110
for i,(t,f) in enumerate([("Trades Quote & Invoice Template (UK)",H1),("",BLK),
("1. My details: enter your business, bank and VAT/CIS details once.",BLK),
("2. Quote: fill in the customer and the lines (mark each line Labour or Materials). A line with no quantity counts as 1. Print or save as PDF.",BLK),
("3. Invoice: when the job's done, copy the lines across, pick the VAT treatment and whether CIS applies. Print or save as PDF.",BLK),
("4. Save a copy of each invoice with its number (e.g. INV-0001.xlsx or PDF) — invoice numbers must be unique and in sequence.",BLK),("",BLK),
("VAT treatment options",B),
("• Not VAT registered — no VAT shown. (You must not charge VAT unless you're registered.)",BLK),
("• VAT 20% — standard VAT invoice. Needs your VAT number.",BLK),
("• VAT 5% — only for work that qualifies for the reduced rate (e.g. some residential conversions and renovating homes empty for 2+ years — check HMRC Notice 708).",BLK),
("• VAT 0% (zero-rated) — e.g. installing qualifying energy-saving materials in homes (zero-rated until 31 March 2027 — check HMRC Notice 708/6) or some new-build homes.",BLK),
("• One VAT rate per document. If one job has work at different rates, make a separate quote/invoice for each rate.",BLK),
("• Domestic reverse charge (construction) — for VAT-registered subcontractors invoicing a VAT- and CIS-registered contractor who is not the end user. VAT is shown but NOT added; the customer accounts for it to HMRC. Pick 20% or 5% to match the rate the work would normally have.",BLK),
("• CIS deduction — tick Yes when invoicing a contractor under the Construction Industry Scheme. The deduction is worked out on the labour lines only (not materials, not VAT).",BLK),
("• For CIS, mark materials you bought for the job AND plant hire (e.g. scaffold hire) as Materials — HMRC guidance (CIS340) treats them as materials, so no deduction is taken from them.",BLK),
("• Enter materials at what they cost you. If you add a mark-up, put the mark-up on a Labour line — CIS is only taken off the actual cost of materials, so the contractor will deduct CIS from any mark-up.",BLK),
("• If you trade as a sole trader under a business name, put your own name in 'My details' so it shows on the documents.",BLK),
("• Homeowner jobs agreed at the customer's home, or by phone or email, usually come with a 14-day right to cancel (Consumer Contracts Regulations 2013). You must give the cancellation information and the model cancellation form with your quote, or you may not get paid for work done in the 14 days. This file does NOT include them — get them from your trade body or legislation.gov.uk.",BLK),("",BLK),
("Rules come from gov.uk VAT invoice guidance, the VAT domestic reverse charge for building and construction services, and CIS guidance. Check gov.uk if unsure — this is a template, not tax advice.",Font(name=F,size=9,italic=True)),
("Colour key: yellow cells with blue text = you type. The rest is calculated. Opens with EXAMPLE details — replace them.",BLK)],1):
    c=hw.cell(i,1,t); c.font=f; c.alignment=Alignment(wrap_text=True)
me=wb.create_sheet("My details"); me.column_dimensions["A"].width=34; me.column_dimensions["B"].width=40
me["A1"]="My details"; me["A1"].font=H1
det=[("Business name","[Your business name]"),("Address line 1","[Address]"),("Town & postcode","[Town, Postcode]"),("Phone","[Phone]"),("Email","[Email]"),
("VAT number (if registered)",""),("Company number (if a Ltd)",""),("CIS deduction rate (20% / 30% / 0%)",0.2),
("Bank name","[Bank]"),("Account name","[Account name]"),("Sort code","[00-00-00]"),("Account number","[00000000]"),("Payment terms (days)",14),("Quote valid for (days)",30),("Your name (if a sole trader)","[Your name]")]
for i,(k,v) in enumerate(det,3):
    me.cell(i,1,k).font=BLK; c=me.cell(i,2,v); c.font=BLUE; c.fill=YEL; c.border=BOX
dvr=DataValidation(type="list",formula1='"20%,30%,0%"'); dvr.showErrorMessage=True; dvr.error="Pick 20%, 30% or 0%"; me.add_data_validation(dvr); dvr.add("B10")
for _r in (4,5,6,7,8,9,11,12,13,14,17): me.cell(_r,2).number_format="@"
me.print_area="A1:B17"
me["B10"].number_format="0%"
me["C10"]='=IF(ISNUMBER(B10),B10,IF(B10="","",IFERROR(VALUE(SUBSTITUTE(B10,"%",""))/100,"")))'; me["C10"].number_format="0%"
me["D10"]="← rate the sheet uses"; me["D10"].font=Font(name=F,size=9,italic=True); me.column_dimensions["D"].width=22
def doc(name,kind):
    ws=wb.create_sheet(name)
    for col,w in zip("ABCDEF",[46,12,7,17,14,4]): ws.column_dimensions[col].width=w
    ws["A1"]="='My details'!B3"; ws["A1"].font=Font(name=F,bold=True,size=16)
    ws["A2"]="='My details'!B4&\", \"&'My details'!B5"; ws["A3"]="='My details'!B6&\"  ·  \"&'My details'!B7"
    for c in ("A2","A3"): ws[c].font=GRN
    ws["A4"]='=TRIM(IF(OR(\'My details\'!B17="",\'My details\'!B17="[Your name]"),"",\'My details\'!B17&"   ")&IF(\'My details\'!B8<>"","VAT no. "&\'My details\'!B8,"")&IF(\'My details\'!B9<>"","   Company no. "&\'My details\'!B9,""))'; ws["A4"].font=GRN
    ws["D1"]=kind.upper(); ws["D1"].font=Font(name=F,bold=True,size=20,color="333F50")
    labels=[("Number",f"{'Q' if kind=='Quote' else 'INV'}-0001"),("Date",datetime.date(2026,12,18))]
    if kind=="Invoice": labels.append(("Tax point",datetime.date(2026,12,17)))
    for i,(k,v) in enumerate(labels,2):
        ws.cell(i,4,k).font=B; c=ws.cell(i,5,v); c.font=BLUE; c.fill=YEL; c.border=BOX
        if isinstance(v,datetime.date): c.number_format="dd/mm/yyyy"
    ws["A6"]=("Quote for" if kind=="Quote" else "Bill to"); ws["A6"].font=B
    cust=["Example Customer (EXAMPLE)","1 Example Road","Anytown AB1 2CD"]
    for i,v in enumerate(cust,7):
        c=ws.cell(i,1,v); c.font=BLUE; c.fill=YEL; c.border=BOX
    ws["A10"]="Job / site address"; ws["A10"].font=B
    c=ws["B10"]; c.value="Same as above"; c.font=BLUE; c.fill=YEL; ws.merge_cells("B10:E10")
    hr=12
    for j,h in enumerate(["Description","Labour / Materials","Qty","Unit price £ (ex VAT)","Amount (£)"],1):
        c=ws.cell(hr,j,h); c.font=WH; c.fill=HDR; c.alignment=Alignment(wrap_text=True)
    ex=[("Strip and re-tile front roof slope","Labour",1,1800),("Concrete interlocking tiles, membrane, battens, dry ridge","Materials",1,1150),("Scaffold hire","Materials",1,600)]
    for r in range(hr+1,hr+13):
        e=ex[r-hr-1] if r-hr-1<len(ex) else (None,None,None,None)
        for j,v in enumerate(e,1):
            c=ws.cell(r,j,v); c.font=BLUE; c.fill=YEL; c.border=BOX
            if j==1: c.alignment=Alignment(wrap_text=True,vertical='top')
        ws.cell(r,3).number_format="General"; ws.cell(r,4).number_format=GBP
        c=ws.cell(r,5,f'=IF(D{r}="","",ROUND(IF(C{r}="",1,C{r})*D{r},2))'); c.number_format=GBP; c.border=BOX
    dvl=DataValidation(type="list",formula1='"Labour,Materials"'); ws.add_data_validation(dvl); dvl.add(f"B{hr+1}:B{hr+12}")
    lo,hi=hr+1,hr+12; t=hi+2
    ws.cell(t,1,"VAT treatment").font=B; c=ws.cell(t,2,"Not VAT registered"); c.font=BLUE; c.fill=YEL; c.border=BOX; ws.merge_cells(start_row=t,start_column=2,end_row=t,end_column=3)
    dvv=DataValidation(type="list",formula1='"Not VAT registered,VAT 20%,VAT 5%,VAT 0% (zero-rated),Reverse charge 20%,Reverse charge 5%"'); ws.add_data_validation(dvv); dvv.add(f"B{t}")
    cisrow=t+1
    ws.cell(cisrow,1,"CIS deduction applies? (Yes/No)").font=B; c=ws.cell(cisrow,2,"No"); c.font=BLUE; c.fill=YEL; c.border=BOX
    dvc=DataValidation(type="list",formula1='"Yes,No"'); ws.add_data_validation(dvc); dvc.add(f"B{cisrow}")
    V=f"$B${t}"; rate=f'IF(OR({V}="VAT 20%",{V}="Reverse charge 20%"),0.2,IF(OR({V}="VAT 5%",{V}="Reverse charge 5%"),0.05,0))'
    RC=f'LEFT({V},14)="Reverse charge"'
    RED=Font(name=F,bold=True,color="C00000")
    c=ws.cell(t,4,f'=IF(AND({V}<>"Not VAT registered",\'My details\'!B8=""),"ENTER YOUR VAT NUMBER (My details)","")'); c.font=RED
    c=ws.cell(t+1,4,f'=IF(ROUND(E{t+2}+E{t+3}-E{t+4},2)<>0,"MARK EVERY LINE LABOUR OR MATERIALS",IF(AND(B{cisrow}="Yes",\'My details\'!C10=""),"SET THE CIS RATE (My details)",""))'); c.font=RED
    rows=[("Labour",f'=SUMIF(B{lo}:B{hi},"Labour",E{lo}:E{hi})'),("Materials",f'=SUMIF(B{lo}:B{hi},"Materials",E{lo}:E{hi})'),
          ("Subtotal (ex VAT)",f"=SUM(E{lo}:E{hi})"),
          (f'=IF({RC},"VAT at "&TEXT({rate},"0%")&" (reverse charge — not added)",IF({V}="Not VAT registered","VAT","VAT at "&TEXT({rate},"0%")))',f"=ROUND(E{t+4}*{rate},2)"),
          ("VAT added to this "+kind.lower(),f'=IF({RC},0,E{t+5})'),
          ("Total",f"=E{t+4}+E{t+6}"),
          (f'=IF(\'My details\'!C10="","Less CIS deduction (rate not set)","Less CIS deduction ("&TEXT(\'My details\'!C10,"0%")&" of labour)")',f'=IF(AND(B{cisrow}="Yes",ISNUMBER(\'My details\'!C10)),-ROUND(E{t+2}*\'My details\'!C10,2),0)'),
          ("AMOUNT DUE" if kind=="Invoice" else "AMOUNT (after any CIS deduction)",f"=E{t+7}+E{t+8}")]
    for i,(k,f) in enumerate(rows,t+2):
        c=ws.cell(i,4,k); c.font=B if k in("Subtotal (ex VAT)","Total") or "AMOUNT" in str(k) else BLK; c.alignment=Alignment(horizontal="right")
        ws.merge_cells(start_row=i,start_column=1,end_row=i,end_column=4) if False else None
        c=ws.cell(i,5,f); c.number_format=GBP; c.border=BOX; c.font=B if i in (t+4,t+7,t+9) else BLK
    ws.cell(t+9,5).font=Font(name=F,bold=True,size=13)
    n=t+11
    if kind=="Invoice":
        notes=[f'=IF({RC},"Reverse charge: customer to account for VAT to HMRC (VAT Act 1994 Section 55A).","")',
               f'=IF(B{cisrow}="Yes","CIS deduction shown is on labour only. Please send your payment and deduction statement.","")',
               f'="Payment due within "&\'My details\'!B15&" days. Bank: "&\'My details\'!B11&"  Account name: "&\'My details\'!B12&"  Sort code: "&\'My details\'!B13&"  Account: "&\'My details\'!B14',
               f'="Please quote "&E2&" as the payment reference. Thank you for your business."']
    else:
        notes=['="This quote is valid for "&\'My details\'!B16&" days from the date above."',
               '="Not included unless listed: hidden defects found once work starts (e.g. rotten timbers) — these will be priced and agreed with you before any extra work."',
               f'=IF({V}="Not VAT registered","No VAT is charged.","Prices above show VAT as listed.")',
               '="To accept, reply in writing (email/WhatsApp is fine) quoting the number above."']
    for i,x in enumerate(notes,n):
        c=ws.cell(i,1,x); c.font=Font(name=F,size=9); c.alignment=Alignment(wrap_text=True,vertical="top"); ws.merge_cells(start_row=i,start_column=1,end_row=i,end_column=5)
        ws.row_dimensions[i].height=26
    ws.print_area=f"A1:E{n+len(notes)-1}"
    ws.page_setup.fitToWidth=1; ws.sheet_properties.pageSetUpPr.fitToPage=True; ws.page_setup.fitToHeight=0
    ws.sheet_view.showGridLines=False
    return t
tq=doc("Quote","Quote"); ti=doc("Invoice","Invoice")
for ws in wb.worksheets: ws.sheet_view.showGridLines=False
wb.save(OUT); print("saved",tq,ti)
