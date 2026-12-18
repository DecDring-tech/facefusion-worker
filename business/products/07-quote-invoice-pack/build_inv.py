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
("2. Quote: fill in the customer and the lines (mark each line Labour or Materials). Print or save as PDF.",BLK),
("3. Invoice: when the job's done, copy the lines across, pick the VAT treatment and whether CIS applies. Print or save as PDF.",BLK),
("4. Save a copy of each invoice with its number (e.g. INV-0001.xlsx or PDF) — invoice numbers must be unique and in sequence.",BLK),("",BLK),
("VAT treatment options",B),
("• Not VAT registered — no VAT shown. (You must not charge VAT unless you're registered.)",BLK),
("• VAT 20% — standard VAT invoice. Needs your VAT number.",BLK),
("• VAT 5% — only for work that qualifies for the reduced rate (check HMRC guidance, e.g. some energy-saving materials or conversions).",BLK),
("• Domestic reverse charge (construction) — for VAT-registered subcontractors invoicing a VAT- and CIS-registered contractor who is not the end user. VAT is shown but NOT added; the customer accounts for it to HMRC.",BLK),
("• CIS deduction — tick Yes when invoicing a contractor under the Construction Industry Scheme. The deduction is worked out on the labour lines only (not materials, not VAT).",BLK),
("• For CIS, mark materials you bought for the job AND plant hire (e.g. scaffold hire) as Materials — HMRC guidance (CIS340) treats them as materials, so no deduction is taken from them.",BLK),("",BLK),
("Rules come from gov.uk VAT invoice guidance, the VAT domestic reverse charge for building and construction services, and CIS guidance. Check gov.uk if unsure — this is a template, not tax advice.",Font(name=F,size=9,italic=True)),
("Colour key: yellow cells with blue text = you type. The rest is calculated. Opens with EXAMPLE details — replace them.",BLK)],1):
    c=hw.cell(i,1,t); c.font=f; c.alignment=Alignment(wrap_text=True)
me=wb.create_sheet("My details"); me.column_dimensions["A"].width=34; me.column_dimensions["B"].width=40
me["A1"]="My details"; me["A1"].font=H1
det=[("Business name","[Your business name]"),("Address line 1","[Address]"),("Town & postcode","[Town, Postcode]"),("Phone","[Phone]"),("Email","[Email]"),
("VAT number (if registered)",""),("Company number (if a Ltd)",""),("CIS deduction rate (20% / 30% / 0%)","20%"),
("Bank name","[Bank]"),("Account name","[Account name]"),("Sort code","[00-00-00]"),("Account number","[00000000]"),("Payment terms (days)",14),("Quote valid for (days)",30)]
for i,(k,v) in enumerate(det,3):
    me.cell(i,1,k).font=BLK; c=me.cell(i,2,v); c.font=BLUE; c.fill=YEL; c.border=BOX
dvr=DataValidation(type="list",formula1='"20%,30%,0%"'); me.add_data_validation(dvr); dvr.add("B10")
def doc(name,kind):
    ws=wb.create_sheet(name)
    for col,w in zip("ABCDEF",[46,12,7,17,14,4]): ws.column_dimensions[col].width=w
    ws["A1"]="='My details'!B3"; ws["A1"].font=Font(name=F,bold=True,size=16)
    ws["A2"]="='My details'!B4&\", \"&'My details'!B5"; ws["A3"]="='My details'!B6&\"  ·  \"&'My details'!B7"
    for c in ("A2","A3"): ws[c].font=GRN
    ws["A4"]='=IF(\'My details\'!B8<>"","VAT no. "&\'My details\'!B8,"")&IF(\'My details\'!B9<>"","   Company no. "&\'My details\'!B9,"")'; ws["A4"].font=GRN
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
    for j,h in enumerate(["Description","Labour / Materials","Qty","Unit price (£)","Amount (£)"],1):
        c=ws.cell(hr,j,h); c.font=WH; c.fill=HDR; c.alignment=Alignment(wrap_text=True)
    ex=[("Strip and re-tile front roof slope","Labour",1,1800),("Concrete interlocking tiles, membrane, battens, dry ridge","Materials",1,1150),("Scaffold hire","Materials",1,600)]
    for r in range(hr+1,hr+13):
        e=ex[r-hr-1] if r-hr-1<len(ex) else (None,None,None,None)
        for j,v in enumerate(e,1):
            c=ws.cell(r,j,v); c.font=BLUE; c.fill=YEL; c.border=BOX
            if j==1: c.alignment=Alignment(wrap_text=True,vertical='top')
        ws.cell(r,3).number_format="0.##"; ws.cell(r,4).number_format=GBP
        c=ws.cell(r,5,f'=IF(OR(C{r}="",D{r}=""),"",C{r}*D{r})'); c.number_format=GBP; c.border=BOX
    dvl=DataValidation(type="list",formula1='"Labour,Materials"'); ws.add_data_validation(dvl); dvl.add(f"B{hr+1}:B{hr+12}")
    lo,hi=hr+1,hr+12; t=hi+2
    ws.cell(t,1,"VAT treatment").font=B; c=ws.cell(t,2,"Not VAT registered"); c.font=BLUE; c.fill=YEL; c.border=BOX; ws.merge_cells(start_row=t,start_column=2,end_row=t,end_column=3)
    dvv=DataValidation(type="list",formula1='"Not VAT registered,VAT 20%,VAT 5%,Reverse charge 20%"'); ws.add_data_validation(dvv); dvv.add(f"B{t}")
    cisrow=t+1
    ws.cell(cisrow,1,"CIS deduction applies? (Yes/No)").font=B; c=ws.cell(cisrow,2,"No"); c.font=BLUE; c.fill=YEL; c.border=BOX
    dvc=DataValidation(type="list",formula1='"Yes,No"'); ws.add_data_validation(dvc); dvc.add(f"B{cisrow}")
    V=f"$B${t}"; rate=f'IF({V}="VAT 20%",0.2,IF({V}="VAT 5%",0.05,IF({V}="Reverse charge 20%",0.2,0)))'
    rows=[("Labour",f'=SUMIF(B{lo}:B{hi},"Labour",E{lo}:E{hi})'),("Materials",f'=SUMIF(B{lo}:B{hi},"Materials",E{lo}:E{hi})'),
          ("Subtotal (ex VAT)",f"=SUM(E{lo}:E{hi})"),
          (f'=IF({V}="Reverse charge 20%","VAT at 20% (reverse charge — not added)",IF({rate}>0,"VAT at "&TEXT({rate},"0%"),"VAT"))',f"=ROUND(E{t+4}*{rate},2)"),
          ("VAT added to this "+kind.lower(),f'=IF({V}="Reverse charge 20%",0,E{t+5})'),
          ("Total",f"=E{t+4}+E{t+6}"),
          (f'="Less CIS deduction ("&\'My details\'!B10&" of labour)"',f'=IF(B{cisrow}="Yes",-ROUND(E{t+2}*VALUE(SUBSTITUTE(\'My details\'!B10,"%",""))/100,2),0)'),
          ("AMOUNT DUE" if kind=="Invoice" else "AMOUNT (after any CIS deduction)",f"=E{t+7}+E{t+8}")]
    for i,(k,f) in enumerate(rows,t+2):
        c=ws.cell(i,4,k); c.font=B if k in("Subtotal (ex VAT)","Total") or "AMOUNT" in str(k) else BLK; c.alignment=Alignment(horizontal="right")
        ws.merge_cells(start_row=i,start_column=1,end_row=i,end_column=4) if False else None
        c=ws.cell(i,5,f); c.number_format=GBP; c.border=BOX; c.font=B if i in (t+4,t+7,t+9) else BLK
    ws.cell(t+9,5).font=Font(name=F,bold=True,size=13)
    n=t+11
    if kind=="Invoice":
        notes=[f'=IF({V}="Reverse charge 20%","Reverse charge: customer to account for VAT to HMRC (VAT Act 1994 Section 55A).","")',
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
