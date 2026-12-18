from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
import datetime
import os
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)), "CIS-Subcontractor-Tracker.xlsx")
F="Arial"; BLUE=Font(name=F,color="0000FF"); BLK=Font(name=F); B=Font(name=F,bold=True); H1=Font(name=F,bold=True,size=16)
WH=Font(name=F,bold=True,color="FFFFFF"); YEL=PatternFill("solid",fgColor="FFF2CC"); HDR=PatternFill("solid",fgColor="34495E"); GREY=PatternFill("solid",fgColor="F2F2F2")
RED=PatternFill("solid",fgColor="F8D7DA")
thin=Side(style="thin",color="BFBFBF"); BOX=Border(left=thin,right=thin,top=thin,bottom=thin)
GBP='£#,##0.00;(£#,##0.00);-'; N=400
wb=Workbook()
hw=wb.active; hw.title="How to use"; hw.column_dimensions["A"].width=110
txt=[("CIS Subcontractor Tracker — UK Construction Industry Scheme",H1),("",BLK),
("For self-employed subcontractors paid under CIS. Track every payment, the CIS tax taken off, and whether you've got the payment and deduction statement — so your Self Assessment figures are ready and nothing goes missing.",BLK),("",BLK),
("How to use",B),
("1. Settings: your name, the tax year (enter the year it starts, e.g. 2026 for 6 April 2026 – 5 April 2027), your usual deduction rate, and your contractors.",BLK),
("2. Payments: one row per payment. Enter the gross amount (excluding VAT), the materials part, and what you were actually paid. The sheet works out the labour, the CIS that should have been taken off, and flags any difference.",BLK),
("3. When the contractor's monthly payment and deduction statement arrives, enter the CIS shown on it and tick 'Statement received'.",BLK),
("4. Summary: totals by tax month and by contractor, missing statements, and the year totals for your tax return.",BLK),("",BLK),
("Colour key: yellow cells with blue text = you type. Grey = calculated. Red rows = something to check. The first 3 rows are EXAMPLES — overwrite them.",BLK),("",BLK),
("CIS basics (from gov.uk — check the current guidance at gov.uk/what-is-the-construction-industry-scheme)",B),
("• Deduction rates: 20% if you're registered for CIS, 30% if you're not registered, 0% if you have gross payment status.",BLK),
("• The deduction is taken from the labour part of the payment only — not from VAT, and not from materials you bought for the job.",BLK),
("• CIS tax months run from the 6th of one month to the 5th of the next. Contractors must give you a payment and deduction statement each month they pay you.",BLK),
("• The CIS taken off is an advance payment towards your tax and National Insurance. You claim it on your Self Assessment return (self-employment pages).",BLK),("",BLK),
("This tracker is a record-keeping aid, not tax advice and not Making Tax Digital software. If in doubt, ask an accountant or HMRC.",BLK),
("Works in Microsoft Excel and Google Sheets. Room for 400 payments. For a new tax year, save a copy and change the year in Settings.",BLK)]
for i,(t,f) in enumerate(txt,1):
    c=hw.cell(i,1,t); c.font=f; c.alignment=Alignment(wrap_text=True)
st=wb.create_sheet("Settings"); st.column_dimensions["A"].width=44; st.column_dimensions["B"].width=26
st["A1"]="Settings"; st["A1"].font=H1
for i,(k,v,fm) in enumerate([("Your name / business","[Your name]",None),("Tax year starts in April of year",2026,'0'),("Your usual CIS deduction rate","20%",None)],3):
    st.cell(i,1,k).font=BLK; c=st.cell(i,2,v); c.font=BLUE; c.fill=YEL; c.border=BOX
    if fm: c.number_format=fm
st["A6"]="Tax year"; st["B6"]='=B4&"/"&RIGHT(B4+1,2)&"  (6 Apr "&B4&" – 5 Apr "&(B4+1)&")"'
st["A7"]="Year start"; st["B7"]="=DATE(B4,4,6)"; st["B7"].number_format="dd/mm/yyyy"
st["A8"]="Year end"; st["B8"]="=DATE(B4+1,4,5)"; st["B8"].number_format="dd/mm/yyyy"
dvr=DataValidation(type="list",formula1='"20%,30%,0%"'); st.add_data_validation(dvr); dvr.add("B5")
st["A10"]="Your contractors (type their names)"; st["A10"].font=B
for i in range(11,31):
    c=st.cell(i,1); c.fill=YEL; c.font=BLUE; c.border=BOX
for i,n in enumerate(["Example Builders Ltd","Example Roofing Contractors Ltd"],11): st.cell(i,1,n)
pay=wb.create_sheet("Payments",1)
cols=[("Date paid",12,1),("Contractor",24,1),("Invoice / ref",11,1),("Gross amount ex VAT (£)",13,1),("Materials included (£)",12,1),
("Labour (£)",12,0),("Deduction rate",10,1),("CIS that should be deducted (£)",13,0),("Expected net pay ex VAT (£)",13,0),("Actually paid ex VAT (£)",13,1),
("Difference (£)",11,0),("CIS shown on statement (£)",13,1),("Statement received?",11,1),("Tax month",9,0),("Check",22,0),("Notes",26,1)]
for j,(h,w,_) in enumerate(cols,1):
    c=pay.cell(1,j,h); c.font=WH; c.fill=HDR; c.alignment=Alignment(wrap_text=True,vertical="center"); c.border=BOX
    pay.column_dimensions[c.column_letter].width=w
pay.row_dimensions[1].height=50; pay.freeze_panes="C2"
ex=[[datetime.date(2026,4,24),"Example Builders Ltd","INV-001",1500,300,None,"20%",None,None,1260,None,240,"Yes"],
[datetime.date(2026,5,8),"Example Builders Ltd","INV-002",900,0,None,"20%",None,None,720,None,None,"No"],
[datetime.date(2026,5,15),"Example Roofing Contractors Ltd","INV-003",2000,500,None,"20%",None,None,1650,None,300,"Yes"]]
for r in range(2,N+2):
    e=ex[r-2] if r-2<len(ex) else [None]*13
    for j in range(1,17):
        c=pay.cell(r,j); c.border=BOX
        if cols[j-1][2]==1:
            c.fill=YEL; c.font=BLUE
            if j-1<len(e) and e[j-1] is not None: c.value=e[j-1]
        else: c.fill=GREY; c.font=BLK
    pay.cell(r,6).value=f'=IF(D{r}="","",D{r}-N(E{r}))'
    pay.cell(r,8).value=f'=IF(D{r}="","",ROUND(F{r}*IF(G{r}="",VALUE(SUBSTITUTE(Settings!$B$5,"%",""))/100,IF(ISNUMBER(G{r}),G{r},VALUE(SUBSTITUTE(G{r},"%",""))/100)),2))'
    pay.cell(r,9).value=f'=IF(D{r}="","",D{r}-H{r})'
    pay.cell(r,11).value=f'=IF(OR(D{r}="",J{r}=""),"",J{r}-I{r})'
    pay.cell(r,14).value=f'=IF(A{r}="","",IF(OR(A{r}<Settings!$B$7,A{r}>Settings!$B$8),"Not this year",(YEAR(A{r})-Settings!$B$4)*12+MONTH(A{r})-4+IF(DAY(A{r})>=6,1,0)))'
    pay.cell(r,15).value=(f'=IF(D{r}="","",IF(N(E{r})>D{r},"Materials more than gross",IF(AND(K{r}<>"",ABS(N(K{r}))>0.5),"Paid differs from expected",'
                          f'IF(AND(L{r}<>"",ABS(N(L{r})-H{r})>0.5),"Statement CIS differs",IF(M{r}<>"Yes","Statement missing","OK")))))')
    for j,fm in [(1,'dd/mm/yyyy'),(4,GBP),(5,GBP),(6,GBP),(8,GBP),(9,GBP),(10,GBP),(11,GBP),(12,GBP),(14,'0')]:
        pay.cell(r,j).number_format=fm
dvc=DataValidation(type="list",formula1="=Settings!$A$11:$A$30"); pay.add_data_validation(dvc); dvc.add(f"B2:B{N+1}")
dvg=DataValidation(type="list",formula1='"20%,30%,0%"'); pay.add_data_validation(dvg); dvg.add(f"G2:G{N+1}")
dvy=DataValidation(type="list",formula1='"Yes,No"'); pay.add_data_validation(dvy); dvy.add(f"M2:M{N+1}")
pay.conditional_formatting.add(f"O2:O{N+1}",FormulaRule(formula=['AND(O2<>"",O2<>"OK")'],fill=RED,font=Font(name=F,color="9C0006",bold=True)))
sm=wb.create_sheet("Summary",1)
for col,w in zip("ABCDEFG",[30,15,15,15,15,15,15]): sm.column_dimensions[col].width=w
sm["A1"]="Summary"; sm["A1"].font=H1
sm["A2"]='="Tax year "&Settings!B6'; sm["A2"].font=Font(name=F,color="008000",bold=True)
D_=f"Payments!$D$2:$D${N+1}"; E_=f"Payments!$E$2:$E${N+1}"; H_=f"Payments!$H$2:$H${N+1}"; J_=f"Payments!$J$2:$J${N+1}"; L_=f"Payments!$L$2:$L${N+1}"; N_=f"Payments!$N$2:$N${N+1}"; B_=f"Payments!$B$2:$B${N+1}"; O_=f"Payments!$O$2:$O${N+1}"; M_=f"Payments!$M$2:$M${N+1}"
sm["A4"]="Year totals (this tax year only)"; sm["A4"].font=B
yt=[("Gross payments ex VAT (£)",f'=SUMIFS({D_},{N_},">=1",{N_},"<=12")'),("Materials (£)",f'=SUMIFS({E_},{N_},">=1",{N_},"<=12")'),
("CIS deducted — calculated (£)",f'=SUMIFS({H_},{N_},">=1",{N_},"<=12")'),("CIS deducted — per statements received (£)",f'=SUMIFS({L_},{N_},">=1",{N_},"<=12",{M_},"Yes")'),
("Net actually received ex VAT (£)",f'=SUMIFS({J_},{N_},">=1",{N_},"<=12")'),("Payments with no statement yet",f'=COUNTIFS({O_},"Statement missing")'),("Rows that need checking (any issue)",f'=SUMPRODUCT(({O_}<>"OK")*(LEN({O_})>0))')]
for i,(k,f) in enumerate(yt,5):
    sm.cell(i,1,k).font=BLK; c=sm.cell(i,2,f); c.font=B; c.border=BOX; c.number_format=GBP if "£" in k else "0"
sm["A12"]="For your Self Assessment, use the CIS totals from the contractors' payment and deduction statements. If they don't match the calculated total, ask the contractor before you file."
sm["A12"].font=Font(name=F,size=9,italic=True)
sm["A14"]="By tax month"; sm["A14"].font=B
for j,h in enumerate(["Tax month","From","To","Gross (£)","CIS calculated (£)","CIS on statements (£)","Net received (£)"],1):
    c=sm.cell(15,j,h); c.font=WH; c.fill=HDR; c.alignment=Alignment(wrap_text=True)
for i in range(1,13):
    r=15+i
    sm.cell(r,1,i)
    c=sm.cell(r,2,f"=DATE(Settings!$B$4,3+A{r},6)"); c.number_format="dd mmm yy"
    c=sm.cell(r,3,f"=DATE(Settings!$B$4,4+A{r},5)"); c.number_format="dd mmm yy"
    for j,rng in [(4,D_),(5,H_),(7,J_)]:
        sm.cell(r,j,f"=SUMIF({N_},A{r},{rng})").number_format=GBP
    sm.cell(r,6,f'=SUMIFS({L_},{N_},A{r},{M_},"Yes")').number_format=GBP
sm["A28"]="Total"; sm["A28"].font=B
for j in range(4,8):
    col=sm.cell(16,j).column_letter; c=sm.cell(28,j,f"=SUM({col}16:{col}27)"); c.font=B; c.number_format=GBP
sm["A30"]="By contractor"; sm["A30"].font=B
for j,h in enumerate(["Contractor","Payments","Gross (£)","CIS calculated (£)","CIS on statements (£)","Statements missing"],1):
    c=sm.cell(31,j,h); c.font=WH; c.fill=HDR; c.alignment=Alignment(wrap_text=True)
for i in range(20):
    r=32+i
    sm.cell(r,1,f'=IF(Settings!A{11+i}="","",Settings!A{11+i})').font=Font(name=F,color="008000")
    sm.cell(r,2,f'=IF(A{r}="","",COUNTIFS({B_},A{r},{N_},">=1",{N_},"<=12"))')
    sm.cell(r,3,f'=IF(A{r}="","",SUMIFS({D_},{B_},A{r},{N_},">=1",{N_},"<=12"))').number_format=GBP
    sm.cell(r,4,f'=IF(A{r}="","",SUMIFS({H_},{B_},A{r},{N_},">=1",{N_},"<=12"))').number_format=GBP
    sm.cell(r,5,f'=IF(A{r}="","",SUMIFS({L_},{B_},A{r},{N_},">=1",{N_},"<=12",{M_},"Yes"))').number_format=GBP
    sm.cell(r,6,f'=IF(A{r}="","",COUNTIFS({B_},A{r},{O_},"Statement missing"))')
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
