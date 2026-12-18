from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
import datetime
import os
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)), "CIS-Subcontractor-Tracker.xlsx")
F="Arial"; BLUE=Font(name=F,color="0000FF"); BLK=Font(name=F); B=Font(name=F,bold=True); H1=Font(name=F,bold=True,size=16)
WH=Font(name=F,bold=True,color="FFFFFF"); YEL=PatternFill("solid",fgColor="FFF2CC"); HDR=PatternFill("solid",fgColor="34495E"); GREY=PatternFill("solid",fgColor="F2F2F2")
RED=PatternFill("solid",fgColor="F8D7DA"); HLP=PatternFill("solid",fgColor="E7E6E6")
thin=Side(style="thin",color="BFBFBF"); BOX=Border(left=thin,right=thin,top=thin,bottom=thin)
GBP='£#,##0.00;-£#,##0.00;-'; N=400; NS=120
wb=Workbook()
hw=wb.active; hw.title="How to use"; hw.column_dimensions["A"].width=110
txt=[("CIS Subcontractor Tracker — UK Construction Industry Scheme",H1),("",BLK),
("For self-employed subcontractors paid under CIS. Track every payment, the CIS that should be taken off, and the monthly payment and deduction statements — so you can spot mistakes and missing statements before your Self Assessment.",BLK),("",BLK),
("How to use",B),
("1. Settings: your name, the tax year (the year it starts, e.g. 2026 for 6 April 2026 – 5 April 2027), your usual deduction rate, and your contractors (type each name once, exactly as you'll use it).",BLK),
("2. Payments: one row per payment. Enter the date, contractor, the gross amount (excluding VAT), the materials part (see below) and what you were actually paid. The sheet works out the labour, the CIS that should have been taken off, the tax month and when the statement is due.",BLK),
("3. Statements: when a contractor's monthly payment and deduction statement arrives, enter ONE row for it — contractor, tax month (1–12), and the gross, materials and CIS shown on it. The sheet compares it with your payments for that contractor and month.",BLK),
("4. Summary: year totals, totals by tax month and by contractor, overdue statements and rows that need checking.",BLK),
("5. Fix anything shown in red in the Check columns. A blank Check means the row is empty.",BLK),("",BLK),
("Colour key: yellow cells with blue text = you type. Grey = calculated. Light grey columns at the right = helper columns, leave them alone. The example rows are EXAMPLES — overwrite them.",BLK),("",BLK),
("CIS basics (from gov.uk / HMRC CIS340 — check the current guidance at gov.uk/what-is-the-construction-industry-scheme)",B),
("• Deduction rates: 20% if you're registered for CIS, 30% if you're not registered, 0% if you have gross payment status.",BLK),
("• The deduction is taken from the labour part only — not from VAT, and not from the actual cost of materials, plant hire and consumable stores you bought for the job (or fuel, except fuel for travel). Put those in the Materials column at what they cost you. Any mark-up you add counts as labour.",BLK),
("• CIS tax months run from the 6th of one month to the 5th of the next. The contractor must give you a payment and deduction statement within 14 days of the end of each tax month they pay you in (by the 19th).",BLK),
("• Sole traders and partners: the CIS taken off is an advance payment towards your income tax and National Insurance, claimed on your Self Assessment return (self-employment pages). Limited companies: it is claimed back through the company's payroll (Employer Payment Summary), not Self Assessment.",BLK),
("• Use the CIS totals from the statements on your return. If they don't match your own figures, ask the contractor before you file.",BLK),("",BLK),
("This tracker is a record-keeping aid, not tax advice and not Making Tax Digital software. If in doubt, ask an accountant or HMRC.",BLK),
(f"Works in Microsoft Excel and Google Sheets. Room for {N} payments and {NS} statements. For a new tax year, save a copy, clear the rows and change the year in Settings.",BLK)]
for i,(t,f) in enumerate(txt,1):
    c=hw.cell(i,1,t); c.font=f; c.alignment=Alignment(wrap_text=True)
# Settings
st=wb.create_sheet("Settings"); st.column_dimensions["A"].width=44; st.column_dimensions["B"].width=26; st.column_dimensions["C"].width=50
st["A1"]="Settings"; st["A1"].font=H1
for i,(k,v,fm) in enumerate([("Your name / business","[Your name]",None),("Tax year starts in April of year",2026,'0'),("Your usual CIS deduction rate",0.2,'0%')],3):
    st.cell(i,1,k).font=BLK; c=st.cell(i,2,v); c.font=BLUE; c.fill=YEL; c.border=BOX
    if fm: c.number_format=fm
st["A6"]="Tax year"; st["B6"]='=B4&"/"&RIGHT(B4+1,2)&"  (6 Apr "&B4&" – 5 Apr "&(B4+1)&")"'
st["A7"]="Year start"; st["B7"]="=DATE(B4,4,6)"; st["B7"].number_format="dd/mm/yyyy"
st["A8"]="Year end"; st["B8"]="=DATE(B4+1,4,5)"; st["B8"].number_format="dd/mm/yyyy"
st["A9"]="Check statements as at (blank = today)"; c=st["B9"]; c.fill=YEL; c.font=BLUE; c.border=BOX; c.number_format="dd/mm/yyyy"
st["C9"]='=IF(B9="",TODAY(),IF(ISNUMBER(B9),INT(B9),TODAY()))'; st["C9"].number_format="dd/mm/yyyy"
st["A10"]="Default rate used"; st["B10"]='=IF(ISNUMBER(B5),IF(B5>1,B5/100,B5),IFERROR(VALUE(SUBSTITUTE(TRIM(B5),"%",""))/100,-1))'; st["B10"].number_format="0%"
st["C10"]='=IF(OR(B10=0,B10=0.2,B10=0.3),"","CHECK: rate must be 20%, 30% or 0%")'; st["C10"].font=Font(name=F,bold=True,color="C00000")
dvr=DataValidation(type="list",formula1='"20%,30%,0%"'); dvr.showErrorMessage=True; dvr.error="Pick 20%, 30% or 0%"; st.add_data_validation(dvr); dvr.add("B5")
dvy=DataValidation(type="whole",operator="between",formula1="2020",formula2="2040"); dvy.showErrorMessage=True; dvy.error="Type the year, e.g. 2026"; st.add_data_validation(dvy); dvy.add("B4")
st["A12"]="Your contractors (type each name once)"; st["A12"].font=B
for i in range(13,33):
    c=st.cell(i,1); c.fill=YEL; c.font=BLUE; c.border=BOX
    st.cell(i,3,f'=IF(A{i}="","",IF(SUMPRODUCT(--(UPPER(TRIM($A$13:$A$32))=UPPER(TRIM(A{i}))))>1,"DUPLICATE NAME",""))').font=Font(name=F,bold=True,color="C00000")
for i,n in enumerate(["Example Builders Ltd","Example Roofing Contractors Ltd"],13): st.cell(i,1,n)
# Payments
pay=wb.create_sheet("Payments",1)
cols=[("Date paid",12,1),("Contractor",26,1),("Invoice / ref",11,1),("Gross amount ex VAT (£)",13,1),("Materials, plant hire & consumables at cost (£)",14,1),
("Labour (£)",12,0),("Deduction rate (blank = Settings)",11,1),("CIS that should be deducted (£)",13,0),("Expected net pay ex VAT (£)",13,0),("Actually paid ex VAT (£)",13,1),
("Difference (£)",11,0),("Tax month",9,0),("Statement due by",12,0),("Statement entered?",11,0),("Check",30,0),("Notes",24,1),
("helper: rate",8,2),("helper: gross",9,2),("helper: materials",9,2),("helper: CIS",9,2),("helper: paid",9,2),("helper: month",8,2),("helper: name",14,2)]
for j,(h,w,_) in enumerate(cols,1):
    c=pay.cell(1,j,h); c.font=WH; c.fill=HDR; c.alignment=Alignment(wrap_text=True,vertical="center"); c.border=BOX
    pay.column_dimensions[c.column_letter].width=w
pay.row_dimensions[1].height=62; pay.freeze_panes="C2"
ex=[[datetime.date(2026,4,24),"Example Builders Ltd","INV-001",1500,300,None,None,None,None,1260],
[datetime.date(2026,5,8),"Example Builders Ltd","INV-002",900,0,None,None,None,None,720],
[datetime.date(2026,5,15),"Example Roofing Contractors Ltd","INV-003",2000,500,None,None,None,None,1650]]
for r in range(2,N+2):
    e=ex[r-2] if r-2<len(ex) else [None]*10
    for j in range(1,len(cols)+1):
        c=pay.cell(r,j); c.border=BOX
        kind=cols[j-1][2]
        if kind==1:
            c.fill=YEL; c.font=BLUE
            if j-1<len(e) and e[j-1] is not None: c.value=e[j-1]
        elif kind==2: c.fill=HLP; c.font=Font(name=F,size=8,color="808080")
        else: c.fill=GREY; c.font=BLK
    blank=f'AND(A{r}="",B{r}="",D{r}="",E{r}="",J{r}="")'
    # helpers Q..W
    pay.cell(r,17).value=f'=IF(G{r}="",Settings!$B$10,IF(ISNUMBER(G{r}),IF(G{r}>1,G{r}/100,G{r}),IFERROR(VALUE(SUBSTITUTE(TRIM(G{r}),"%",""))/100,-1)))'
    pay.cell(r,18).value=f'=IF(ISNUMBER(D{r}),D{r},0)'
    pay.cell(r,19).value=f'=IF(ISNUMBER(E{r}),E{r},0)'
    pay.cell(r,20).value=f'=IF(ISNUMBER(H{r}),H{r},0)'
    pay.cell(r,21).value=f'=IF(ISNUMBER(J{r}),J{r},0)'
    pay.cell(r,22).value=f'=IF(ISNUMBER(L{r}),L{r},0)'
    pay.cell(r,23).value=f'=UPPER(TRIM(B{r}))'
    pay.cell(r,6).value=f'=IF(D{r}="","",R{r}-S{r})'
    pay.cell(r,8).value=f'=IF(D{r}="","",IF(OR(Q{r}=0,Q{r}=0.2,Q{r}=0.3),ROUND(MAX(0,F{r})*Q{r},2),""))'
    pay.cell(r,9).value=f'=IF(D{r}="","",R{r}-T{r})'
    pay.cell(r,11).value=f'=IF(OR(D{r}="",J{r}=""),"",U{r}-I{r})'
    pay.cell(r,12).value=f'=IF(A{r}="","",IF(NOT(ISNUMBER(A{r})),"",IF(OR(INT(A{r})<Settings!$B$7,INT(A{r})>Settings!$B$8),"Not this year",(YEAR(INT(A{r}))-Settings!$B$4)*12+MONTH(INT(A{r}))-4+IF(DAY(INT(A{r}))>=6,1,0))))'
    pay.cell(r,13).value=f'=IF(V{r}=0,"",DATE(Settings!$B$4,4+V{r},19))'
    pay.cell(r,14).value=f"=IF(V{r}=0,\"\",IF(SUMPRODUCT((Statements!$L$2:$L${NS+1}=W{r})*(Statements!$M$2:$M${NS+1}=V{r}))>0,\"Yes\",\"No\"))"
    pay.cell(r,15).value=(f'=IF({blank},"",IF(A{r}="","ADD THE DATE",IF(NOT(ISNUMBER(A{r})),"DATE IS TEXT - RETYPE IT",IF(L{r}="Not this year","NOT IN THIS TAX YEAR - left out of totals",'
        f'IF(B{r}="","ADD THE CONTRACTOR",IF(D{r}="","ADD THE GROSS AMOUNT",IF(OR(NOT(ISNUMBER(D{r})),AND(E{r}<>"",NOT(ISNUMBER(E{r}))),AND(J{r}<>"",NOT(ISNUMBER(J{r})))),"A NUMBER IS TEXT - RETYPE IT",'
        f'IF(NOT(OR(Q{r}=0,Q{r}=0.2,Q{r}=0.3)),"CHECK THE RATE (20%, 30% or 0%)",IF(D{r}<0,"REFUND / CREDIT - CHECK IT",IF(S{r}>R{r},"MATERIALS MORE THAN GROSS",'
        f'IF(SUMPRODUCT(--(UPPER(TRIM(Settings!$A$13:$A$32))=W{r}))=0,"CONTRACTOR NOT IN SETTINGS LIST",IF(AND(K{r}<>"",ABS(N(K{r}))>0.5),"PAID DIFFERS FROM EXPECTED",'
        f'IF(AND(N{r}="No",Settings!$C$9>M{r}),"STATEMENT OVERDUE - ask the contractor",IF(N{r}="No","OK - statement not due yet","OK"))))))))))))))')
    for j,fm in [(1,'dd/mm/yyyy'),(4,GBP),(5,GBP),(6,GBP),(8,GBP),(9,GBP),(10,GBP),(11,GBP),(12,'0'),(13,'dd/mm/yyyy'),(17,'0%')]:
        pay.cell(r,j).number_format=fm
dvc=DataValidation(type="list",formula1="=Settings!$A$13:$A$32"); dvc.showErrorMessage=True; dvc.errorStyle="warning"; dvc.error="This name isn't in your Settings list. Add it there first so it's counted by contractor."; pay.add_data_validation(dvc); dvc.add(f"B2:B{N+1}")
dvg=DataValidation(type="list",formula1='"20%,30%,0%"'); dvg.showErrorMessage=True; dvg.error="Pick 20%, 30% or 0% (or leave blank to use Settings)"; pay.add_data_validation(dvg); dvg.add(f"G2:G{N+1}")
dvd=DataValidation(type="date",operator="between",formula1="DATE(2020,1,1)",formula2="DATE(2040,12,31)",allow_blank=True); dvd.showErrorMessage=True; dvd.error="Type a date, e.g. 24/04/2026"; pay.add_data_validation(dvd); dvd.add(f"A2:A{N+1}")
dvn=DataValidation(type="decimal",operator="between",formula1="-1000000",formula2="1000000",allow_blank=True); dvn.showErrorMessage=True; dvn.error="Type a number only (no £ sign or text)"; pay.add_data_validation(dvn); dvn.add(f"D2:E{N+1}"); dvn.add(f"J2:J{N+1}")
pay.conditional_formatting.add(f"O2:O{N+1}",FormulaRule(formula=['AND(O2<>"",LEFT(O2,2)<>"OK")'],fill=RED,font=Font(name=F,color="9C0006",bold=True)))
pay.print_area="A1:P101"; pay.print_title_rows="1:1"
pay.cell(N+2,1,f"Rows below row {N+1} are not counted.").font=Font(name=F,italic=True,size=9)
# Statements
sts=wb.create_sheet("Statements",2)
scol=[("Contractor (as in Settings)",26,1),("Tax month (1-12)",9,1),("Gross on statement (£)",13,1),("Materials on statement (£)",13,1),("CIS deducted on statement (£)",13,1),("Date received",12,1),
("Your gross for that month (£)",13,0),("Your materials (£)",12,0),("CIS you expect (£)",12,0),("CIS difference (£)",11,0),("Check",34,0),("helper: name",14,2),("helper: month",8,2),("helper: CIS",9,2)]
for j,(h,w,_) in enumerate(scol,1):
    c=sts.cell(1,j,h); c.font=WH; c.fill=HDR; c.alignment=Alignment(wrap_text=True,vertical="center"); c.border=BOX
    sts.column_dimensions[c.column_letter].width=w
sts.row_dimensions[1].height=50; sts.freeze_panes="B2"
sex=[["Example Builders Ltd",1,1500,300,240,datetime.date(2026,5,12)],["Example Roofing Contractors Ltd",2,2000,500,300,datetime.date(2026,6,15)]]
PW=f"Payments!$W$2:$W${N+1}"; PV=f"Payments!$V$2:$V${N+1}"; PR=f"Payments!$R$2:$R${N+1}"; PS=f"Payments!$S$2:$S${N+1}"; PT=f"Payments!$T$2:$T${N+1}"; PU=f"Payments!$U$2:$U${N+1}"; PO=f"Payments!$O$2:$O${N+1}"
for r in range(2,NS+2):
    e=sex[r-2] if r-2<len(sex) else [None]*6
    for j in range(1,len(scol)+1):
        c=sts.cell(r,j); c.border=BOX; kind=scol[j-1][2]
        if kind==1:
            c.fill=YEL; c.font=BLUE
            if j-1<len(e) and e[j-1] is not None: c.value=e[j-1]
        elif kind==2: c.fill=HLP; c.font=Font(name=F,size=8,color="808080")
        else: c.fill=GREY; c.font=BLK
    sts.cell(r,12).value=f'=UPPER(TRIM(A{r}))'
    sts.cell(r,13).value=f'=IF(ISNUMBER(B{r}),B{r},0)'
    sts.cell(r,14).value=f'=IF(ISNUMBER(E{r}),E{r},0)'
    k=f'({PW}=L{r})*({PV}=M{r})'
    sts.cell(r,7).value=f'=IF(A{r}="","",SUMPRODUCT({k}*{PR}))'
    sts.cell(r,8).value=f'=IF(A{r}="","",SUMPRODUCT({k}*{PS}))'
    sts.cell(r,9).value=f'=IF(A{r}="","",SUMPRODUCT({k}*{PT}))'
    sts.cell(r,10).value=f'=IF(OR(A{r}="",E{r}=""),"",N{r}-I{r})'
    sts.cell(r,11).value=(f'=IF(AND(A{r}="",B{r}="",C{r}="",E{r}=""),"",IF(A{r}="","ADD THE CONTRACTOR",IF(OR(NOT(ISNUMBER(B{r})),M{r}<1,M{r}>12,M{r}<>INT(M{r})),"TAX MONTH MUST BE 1-12",'
        f'IF(SUMPRODUCT(($L$2:$L${NS+1}=L{r})*($M$2:$M${NS+1}=M{r}))>1,"DUPLICATE - one row per contractor per month",IF(E{r}="","ADD THE CIS FROM THE STATEMENT",IF(NOT(ISNUMBER(E{r})),"A NUMBER IS TEXT - RETYPE IT",'
        f'IF(SUMPRODUCT({k})=0,"NO PAYMENTS FOUND for this contractor and month",IF(ABS(N{r}-I{r})>0.5,"CIS DIFFERS FROM YOUR PAYMENTS - ask the contractor",IF(AND(ISNUMBER(C{r}),ABS(C{r}-G{r})>0.5),"GROSS DIFFERS FROM YOUR PAYMENTS",IF(AND(ISNUMBER(D{r}),ABS(D{r}-H{r})>0.5),"MATERIALS DIFFER","OK"))))))))))')
    for j,fm in [(3,GBP),(4,GBP),(5,GBP),(6,'dd/mm/yyyy'),(7,GBP),(8,GBP),(9,GBP),(10,GBP)]:
        sts.cell(r,j).number_format=fm
dvsc=DataValidation(type="list",formula1="=Settings!$A$13:$A$32"); dvsc.showErrorMessage=True; dvsc.errorStyle="warning"; dvsc.error="This name isn't in your Settings list."; sts.add_data_validation(dvsc); dvsc.add(f"A2:A{NS+1}")
dvm=DataValidation(type="whole",operator="between",formula1="1",formula2="12",allow_blank=True); dvm.showErrorMessage=True; dvm.error="Tax month 1 (6 Apr–5 May) to 12 (6 Mar–5 Apr)"; sts.add_data_validation(dvm); dvm.add(f"B2:B{NS+1}")
dvsn=DataValidation(type="decimal",operator="between",formula1="-1000000",formula2="1000000",allow_blank=True); dvsn.showErrorMessage=True; dvsn.error="Type a number only"; sts.add_data_validation(dvsn); dvsn.add(f"C2:E{NS+1}")
sts.print_area=f"A1:K{min(NS+1,61)}"; sts.print_title_rows="1:1"
sts.conditional_formatting.add(f"K2:K{NS+1}",FormulaRule(formula=['AND(K2<>"",K2<>"OK")'],fill=RED,font=Font(name=F,color="9C0006",bold=True)))
sts.cell(NS+3,1,"Tax month 1 = 6 Apr–5 May, 2 = 6 May–5 Jun … 12 = 6 Mar–5 Apr. The Payments tab shows each payment's tax month.").font=Font(name=F,italic=True,size=9)
# Summary
sm=wb.create_sheet("Summary",1)
for col,w in zip("ABCDEFG",[34,15,15,15,15,15,15]): sm.column_dimensions[col].width=w
sm["A1"]="Summary"; sm["A1"].font=H1
sm["A2"]='="Tax year "&Settings!B6'; sm["A2"].font=Font(name=F,color="008000",bold=True)
IN=f"({PV}>=1)*({PV}<=12)"
SL=f"Statements!$L$2:$L${NS+1}"; SM=f"Statements!$M$2:$M${NS+1}"; SN=f"Statements!$N$2:$N${NS+1}"; SK=f"Statements!$K$2:$K${NS+1}"
sm["A4"]="Year totals (this tax year only)"; sm["A4"].font=B
yt=[("Gross payments ex VAT (£)",f'=SUMPRODUCT({IN}*{PR})'),("Materials, plant hire & consumables (£)",f'=SUMPRODUCT({IN}*{PS})'),
("CIS deducted — what it should be (£)",f'=SUMPRODUCT({IN}*{PT})'),("CIS deducted — per statements entered (£)",f'=SUMPRODUCT(({SM}>=1)*({SM}<=12)*{SN})'),
("Net actually received ex VAT (£)",f'=SUMPRODUCT({IN}*{PU})'),("Payments whose statement is overdue",f'=COUNTIF({PO},"STATEMENT OVERDUE*")'),
("Payment rows that need checking",f'=SUMPRODUCT((LEN({PO})>0)*(LEFT({PO},2)<>"OK"))'),("Statement rows that need checking",f'=SUMPRODUCT((LEN({SK})>0)*({SK}<>"OK"))'),
("Payments left out (not this tax year)",f'=COUNTIF({PO},"NOT IN THIS TAX YEAR*")')]
for i,(k,f) in enumerate(yt,5):
    sm.cell(i,1,k).font=BLK; c=sm.cell(i,2,f); c.font=B; c.border=BOX; c.number_format=GBP if "£" in k else "0"
sm["C11"]=f'=IF(COUNTA(Payments!A{N+2}:E{N+300})>1,"WARNING: data below row {N+1} on Payments is NOT counted","")'; sm["C11"].font=Font(name=F,bold=True,color="C00000")
sm["A15"]="For your Self Assessment, use the CIS totals from the contractors' payment and deduction statements (keep them). If they don't match what it should be, ask the contractor before you file. Not tax advice."
sm["A15"].font=Font(name=F,size=9,italic=True)
sm["A17"]="By tax month"; sm["A17"].font=B
for j,h in enumerate(["Tax month","From","To","Gross (£)","CIS should be (£)","CIS on statements (£)","Net received (£)"],1):
    c=sm.cell(18,j,h); c.font=WH; c.fill=HDR; c.alignment=Alignment(wrap_text=True)
for i in range(1,13):
    r=18+i
    sm.cell(r,1,i)
    c=sm.cell(r,2,f"=DATE(Settings!$B$4,3+A{r},6)"); c.number_format="dd mmm yy"
    c=sm.cell(r,3,f"=DATE(Settings!$B$4,4+A{r},5)"); c.number_format="dd mmm yy"
    for j,rng in [(4,PR),(5,PT),(7,PU)]:
        sm.cell(r,j,f"=SUMPRODUCT(({PV}=A{r})*{rng})").number_format=GBP
    sm.cell(r,6,f"=SUMPRODUCT(({SM}=A{r})*{SN})").number_format=GBP
sm["A31"]="Total"; sm["A31"].font=B
for j in range(4,8):
    col=sm.cell(19,j).column_letter; c=sm.cell(31,j,f"=SUM({col}19:{col}30)"); c.font=B; c.number_format=GBP
sm["A33"]="By contractor"; sm["A33"].font=B
for j,h in enumerate(["Contractor","Payments","Gross (£)","CIS should be (£)","CIS on statements (£)","Statements overdue"],1):
    c=sm.cell(34,j,h); c.font=WH; c.fill=HDR; c.alignment=Alignment(wrap_text=True)
for i in range(20):
    r=35+i
    sm.cell(r,1,f'=IF(Settings!A{13+i}="","",Settings!A{13+i})').font=Font(name=F,color="008000")
    key=f"({PW}=UPPER(TRIM(A{r})))"
    sm.cell(r,2,f'=IF(A{r}="","",SUMPRODUCT({key}*{IN}))')
    sm.cell(r,3,f'=IF(A{r}="","",SUMPRODUCT({key}*{IN}*{PR}))').number_format=GBP
    sm.cell(r,4,f'=IF(A{r}="","",SUMPRODUCT({key}*{IN}*{PT}))').number_format=GBP
    sm.cell(r,5,f'=IF(A{r}="","",SUMPRODUCT(({SL}=UPPER(TRIM(A{r})))*({SM}>=1)*({SM}<=12)*{SN}))').number_format=GBP
    sm.cell(r,6,f'=IF(A{r}="","",SUMPRODUCT({key}*(LEFT({PO},17)="STATEMENT OVERDUE")))')
r=55
sm.cell(r,1,"Other / not in the Settings list").font=BLK
sm.cell(r,2,f"=SUMPRODUCT({IN})-SUM(B35:B54)"); sm.cell(r,3,f"=B5-SUM(C35:C54)").number_format=GBP; sm.cell(r,4,f"=B7-SUM(D35:D54)").number_format=GBP
sm.cell(r,5,f"=B8-SUM(E35:E54)").number_format=GBP; sm.cell(r,6,f"=B10-SUM(F35:F54)")
sm.cell(56,1,"Total").font=B
for j in range(2,7):
    col=sm.cell(35,j).column_letter; c=sm.cell(56,j,f"=SUM({col}35:{col}55)"); c.font=B; c.number_format=GBP if j in (3,4,5) else "0"
sm["A57"]='=IF(OR(ABS(B55)>0,ABS(C55)>0.005,ABS(D55)>0.005,ABS(E55)>0.005),"Some payments or statements use a name that is not in the Settings list (or is listed twice) - check the red rows","")'; sm["A57"].font=Font(name=F,bold=True,color="C00000")
for ws in wb.worksheets: ws.sheet_view.showGridLines=False
from openpyxl.utils import get_column_letter as _gcl
for _ws in wb.worksheets:
    _tw = sum((_ws.column_dimensions[_gcl(i)].width or 8.43) for i in range(1, _ws.max_column + 1))
    _ws.page_setup.orientation = "landscape" if _tw > 95 else "portrait"
    _ws.page_setup.paperSize = _ws.PAPERSIZE_A4
    _ws.sheet_properties.pageSetUpPr.fitToPage = True
    _ws.page_setup.fitToWidth = 1
    _ws.page_setup.fitToHeight = 0
wb.save(OUT); print("saved")
