from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
import datetime
import os
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)), "CIS-Contractor-Monthly-Pack.xlsx")
F="Arial"; BLUE=Font(name=F,color="0000FF"); BLK=Font(name=F); B=Font(name=F,bold=True); H1=Font(name=F,bold=True,size=16)
WH=Font(name=F,bold=True,color="FFFFFF"); YEL=PatternFill("solid",fgColor="FFF2CC"); HDR=PatternFill("solid",fgColor="5B3A29"); GREY=PatternFill("solid",fgColor="F2F2F2"); GRN=Font(name=F,color="008000")
RED=PatternFill("solid",fgColor="F8D7DA")
thin=Side(style="thin",color="BFBFBF"); BOX=Border(left=thin,right=thin,top=thin,bottom=thin)
GBP='£#,##0.00;(£#,##0.00);-'; N=500; NS=40
wb=Workbook()
hw=wb.active; hw.title="How to use"; hw.column_dimensions["A"].width=112
for i,(t,f) in enumerate([("CIS Contractor Monthly Pack — subbie register, payments, monthly return figures, payment & deduction statements",H1),("",BLK),
("For UK contractors who pay subcontractors under the Construction Industry Scheme.",BLK),("",BLK),("How to use",B),
("1. Settings: your business name, employer (accounts office) reference and the tax year.",BLK),
("2. Subbies: one row per subcontractor — name, UTR, the rate HMRC gave when you verified them (0%, 20% or 30%), verification number (needed on statements for 30% / unmatched), date verified.",BLK),
("3. Payments: one row per payment — gross ex VAT and the materials part. Labour, deduction and net pay calculate from the subbie's rate.",BLK),
("4. Monthly: totals per tax month for your monthly CIS return, with the due dates.",BLK),
("5. Statement: pick a subbie and tax month → a payment and deduction statement to print/PDF and send them.",BLK),("",BLK),
("Key dates and rules (from gov.uk — always check current guidance at gov.uk/what-you-must-do-as-a-cis-contractor)",B),
("• Tax months run from the 6th of one month to the 5th of the next.",BLK),
("• Monthly return due by the 19th after the end of each tax month. Payment of deductions due by the 22nd if paid electronically (19th by post).",BLK),
("• Give each subcontractor a payment and deduction statement within 14 days of the end of each tax month you paid them.",BLK),
("• Verify a subcontractor with HMRC before you first pay them; HMRC tells you the rate (gross 0%, registered 20%, or 30%).",BLK),
("• Deduct only from the labour part — not VAT, not materials (including plant hire) the subbie paid for.",BLK),
("• If you paid no subcontractors in a month, tell HMRC (nil return or notice of inactivity) — check gov.uk for the rule that applies to you.",BLK),("",BLK),
("This workbook keeps your records and prepares the figures. You still file the return through HMRC online or your payroll/CIS software. Not tax advice.",Font(name=F,size=9,italic=True)),
("Colour key: yellow with blue text = you type. Grey = calculated. Opens with EXAMPLE data — replace it.",BLK)],1):
    c=hw.cell(i,1,t); c.font=f; c.alignment=Alignment(wrap_text=True)
st=wb.create_sheet("Settings"); st.column_dimensions["A"].width=44; st.column_dimensions["B"].width=34
st["A1"]="Settings"; st["A1"].font=H1
for i,(k,v,fm) in enumerate([("Contractor business name","[Your business name]",None),("Employer reference (e.g. 123/AB45678)","[123/AB45678]",None),("Accounts office reference","[123PA00012345]",None),("Tax year starts in April of year",2026,'0')],3):
    st.cell(i,1,k).font=BLK; c=st.cell(i,2,v); c.font=BLUE; c.fill=YEL; c.border=BOX
    if fm: c.number_format=fm
st["A8"]="Tax year start"; st["B8"]="=DATE(B6,4,6)"; st["B8"].number_format="dd/mm/yyyy"
st["A9"]="Tax year end"; st["B9"]="=DATE(B6+1,4,5)"; st["B9"].number_format="dd/mm/yyyy"
sb=wb.create_sheet("Subbies",1)
hd=[("Subcontractor name",26),("Trading name (if different)",20),("UTR",14),("Verified rate",10),("Verification number",16),("Date verified",12),("Phone / email",22),("Notes",24)]
for j,(h,w) in enumerate(hd,1):
    c=sb.cell(1,j,h); c.font=WH; c.fill=HDR; c.border=BOX; c.alignment=Alignment(wrap_text=True); sb.column_dimensions[c.column_letter].width=w
sb.row_dimensions[1].height=32
exs=[["Example Subbie One","","1234567890","20%","",datetime.date(2026,4,10),"",""],["Example Subbie Two","","9876543210","30%","V123456789A",datetime.date(2026,5,2),"","Unmatched — chase registration"],["Example Gross Ltd","","1122334455","0%","",datetime.date(2026,4,10),"",""]]
for r in range(2,NS+2):
    e=exs[r-2] if r-2<len(exs) else [None]*8
    for j in range(1,9):
        c=sb.cell(r,j,e[j-1]); c.font=BLUE; c.fill=YEL; c.border=BOX
    sb.cell(r,6).number_format="dd/mm/yyyy"; sb.cell(r,3).number_format="@"
dvr=DataValidation(type="list",formula1='"0%,20%,30%"'); sb.add_data_validation(dvr); dvr.add(f"D2:D{NS+1}")
sb.conditional_formatting.add(f"E2:E{NS+1}",FormulaRule(formula=['AND($D2="30%",$E2="")'],fill=RED))
pay=wb.create_sheet("Payments",2)
cols=[("Date paid",12,1),("Subcontractor",26,1),("Their invoice ref",12,1),("Gross ex VAT (£)",13,1),("Materials (£)",12,1),("Labour (£)",12,0),("Rate",8,0),("CIS deduction (£)",12,0),("Net to pay ex VAT (£)",13,0),("Tax month",9,0),("Check",22,0)]
for j,(h,w,_) in enumerate(cols,1):
    c=pay.cell(1,j,h); c.font=WH; c.fill=HDR; c.border=BOX; c.alignment=Alignment(wrap_text=True); pay.column_dimensions[c.column_letter].width=w
pay.row_dimensions[1].height=32; pay.freeze_panes="C2"
exp=[[datetime.date(2026,4,20),"Example Subbie One","S1-01",2000,400],[datetime.date(2026,4,27),"Example Subbie Two","S2-01",1000,0],[datetime.date(2026,5,1),"Example Gross Ltd","G-07",3000,500],[datetime.date(2026,5,12),"Example Subbie One","S1-02",1500,0]]
SB=f"Subbies!$A$2:$A${NS+1}"; SR=f"Subbies!$D$2:$D${NS+1}"
for r in range(2,N+2):
    e=exp[r-2] if r-2<len(exp) else [None]*5
    for j in range(1,12):
        c=pay.cell(r,j); c.border=BOX
        if cols[j-1][2]: c.fill=YEL; c.font=BLUE; c.value=e[j-1] if j-1<len(e) else None
        else: c.fill=GREY; c.font=BLK
    pay.cell(r,6).value=f'=IF(D{r}="","",D{r}-N(E{r}))'
    pay.cell(r,7).value=f'=IF(B{r}="","",IFERROR(INDEX({SR},MATCH(B{r},{SB},0)),"?"))'
    pay.cell(r,8).value=f'=IF(OR(D{r}="",G{r}="?",G{r}=""),"",ROUND(F{r}*IF(ISNUMBER(G{r}),G{r},VALUE(SUBSTITUTE(G{r},"%",""))/100),2))'
    pay.cell(r,9).value=f'=IF(D{r}="","",D{r}-N(H{r}))'
    pay.cell(r,10).value=f'=IF(A{r}="","",IF(OR(A{r}<Settings!$B$8,A{r}>Settings!$B$9),"Not this year",(YEAR(A{r})-Settings!$B$6)*12+MONTH(A{r})-4+IF(DAY(A{r})>=6,1,0)))'
    pay.cell(r,11).value=f'=IF(D{r}="","",IF(G{r}="?","Subbie not in register",IF(G{r}="","Rate missing",IF(N(E{r})>D{r},"Materials more than gross","OK"))))'
    for j,fm in [(1,'dd/mm/yyyy'),(4,GBP),(5,GBP),(6,GBP),(8,GBP),(9,GBP),(10,'0')]: pay.cell(r,j).number_format=fm
dvs=DataValidation(type="list",formula1=f"={SB}"); pay.add_data_validation(dvs); dvs.add(f"B2:B{N+1}")
pay.conditional_formatting.add(f"K2:K{N+1}",FormulaRule(formula=['AND(K2<>"",K2<>"OK")'],fill=RED,font=Font(name=F,color="9C0006",bold=True)))
mo=wb.create_sheet("Monthly",1)
for col,w in zip("ABCDEFGHI",[9,12,12,14,14,14,14,14,16]): mo.column_dimensions[col].width=w
mo["A1"]="Monthly CIS return figures"; mo["A1"].font=H1
hd=["Tax month","From","To","Total paid gross ex VAT (£)","Materials (£)","Deductions (£)","Return due by","Pay HMRC by (electronic)","Subbies paid"]
for j,h in enumerate(hd,1):
    c=mo.cell(3,j,h); c.font=WH; c.fill=HDR; c.alignment=Alignment(wrap_text=True)
mo.row_dimensions[3].height=45
PJ=f"Payments!$J$2:$J${N+1}"; PD=f"Payments!$D$2:$D${N+1}"; PE=f"Payments!$E$2:$E${N+1}"; PH=f"Payments!$H$2:$H${N+1}"; PB=f"Payments!$B$2:$B${N+1}"
for i in range(1,13):
    r=3+i; mo.cell(r,1,i)
    mo.cell(r,2,f"=DATE(Settings!$B$6,3+A{r},6)").number_format="dd mmm yy"
    mo.cell(r,3,f"=DATE(Settings!$B$6,4+A{r},5)").number_format="dd mmm yy"
    mo.cell(r,4,f"=SUMIF({PJ},A{r},{PD})").number_format=GBP
    mo.cell(r,5,f"=SUMIF({PJ},A{r},{PE})").number_format=GBP
    mo.cell(r,6,f"=SUMIF({PJ},A{r},{PH})").number_format=GBP
    mo.cell(r,7,f"=DATE(YEAR(C{r}),MONTH(C{r}),19)").number_format="dd mmm yy"
    mo.cell(r,8,f"=DATE(YEAR(C{r}),MONTH(C{r}),22)").number_format="dd mmm yy"
    mo.cell(r,9,f'=SUMPRODUCT(({PJ}=A{r})/COUNTIFS({PJ},{PJ}&"",{PB},{PB}&""))')
mo["A16"]="Total"; mo["A16"].font=B
for j in (4,5,6):
    L=mo.cell(4,j).column_letter; c=mo.cell(16,j,f"=SUM({L}4:{L}15)"); c.font=B; c.number_format=GBP
mo["A18"]="'Subbies paid' counts different subcontractors paid in the month. A month with no payments still needs telling HMRC about — see How to use."; mo["A18"].font=Font(name=F,size=9,italic=True)
sm=wb.create_sheet("Statement",2)
for col,w in zip("ABCD",[38,26,4,4]): sm.column_dimensions[col].width=w
sm["A1"]="Payment and deduction statement"; sm["A1"].font=H1
sm["A3"]="Choose subcontractor →"; sm["A3"].font=B; c=sm["B3"]; c.value="Example Subbie One"; c.font=BLUE; c.fill=YEL; c.border=BOX
sm["A4"]="Choose tax month (1–12) →"; sm["A4"].font=B; c=sm["B4"]; c.value=1; c.font=BLUE; c.fill=YEL; c.border=BOX
dv3=DataValidation(type="list",formula1=f"={SB}"); sm.add_data_validation(dv3); dv3.add("B3")
dv4=DataValidation(type="whole",operator="between",formula1="1",formula2="12"); sm.add_data_validation(dv4); dv4.add("B4")
rows=[("Contractor","=Settings!B3"),("Employer reference","=Settings!B4"),("Tax month ending",f"=DATE(Settings!$B$6,4+B4,5)"),
("Subcontractor",'=B3'),("Subcontractor UTR",f'=IFERROR(INDEX(Subbies!$C$2:$C${NS+1},MATCH(B3,{SB},0))&"","")'),
("Verification number (if 30% / unmatched)",f'=IFERROR(IF(INDEX({SR},MATCH(B3,{SB},0))="30%",INDEX(Subbies!$E$2:$E${NS+1},MATCH(B3,{SB},0))&"",""),"")'),
("Gross amount paid (excluding VAT)",f"=SUMIFS({PD},{PB},B3,{PJ},B4)"),("Less cost of materials",f"=SUMIFS({PE},{PB},B3,{PJ},B4)"),
("Amount liable to deduction",f"=B13-B14"),("Amount deducted",f"=SUMIFS({PH},{PB},B3,{PJ},B4)"),("Amount payable (gross less deduction)","=B13-B16")]
for i,(k,f) in enumerate(rows,7):
    sm.cell(i,1,k).font=B if i in (13,16,17) else BLK; c=sm.cell(i,2,f); c.border=BOX; c.font=GRN if i<13 else (B if i in (16,17) else BLK)
    if i>=13: c.number_format=GBP
sm["B9"].number_format="dd/mm/yyyy"
sm["A19"]="Give this to the subcontractor within 14 days of the end of the tax month. Keep a copy."; sm["A19"].font=Font(name=F,size=9,italic=True)
sm.print_area="A1:B19"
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
