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
("5. Return lines: pick a tax month → one line per subbie (name, UTR, verification number, gross, materials, deduction) to copy into your monthly return.",BLK),
("6. Statement: pick a subbie and tax month → a payment and deduction statement to print/PDF and send them.",BLK),
("7. Fix anything shown in red in the Check columns before you pay or file. Net pay shows CHECK until the row is OK.",BLK),("",BLK),
("Key dates and rules (from gov.uk — always check current guidance at gov.uk/what-you-must-do-as-a-cis-contractor)",B),
("• Tax months run from the 6th of one month to the 5th of the next.",BLK),
("• Monthly return due by the 19th after the end of each tax month. Payment of deductions due by the 22nd if paid electronically (19th by post) — if the 22nd is a weekend or bank holiday, the money must reach HMRC by the last working day before (the sheet moves weekends; check bank holidays yourself).",BLK),
("• Give each subcontractor a payment and deduction statement within 14 days of the end of each tax month you paid them.",BLK),
("• Verify a subcontractor with HMRC before you first pay them; HMRC tells you the rate (gross 0%, registered 20%, or 30%).",BLK),
("• Deduct only from the labour part — not VAT, and not the subbie's actual cost of materials, consumable stores, fuel (except for travel) and plant hire they hired in for the job. Any mark-up they add counts as labour. If the subbie is VAT-registered, leave VAT out of the materials cost; if not, the VAT they paid is part of the cost. (HMRC CIS340.)",BLK),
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
hd=[("Subcontractor name",26),("Trading name (if different)",20),("UTR",14),("Verified rate",10),("Verification number",16),("Date verified",12),("Phone / email",22),("Notes",24),("Check",28),("helper: rate",8),("helper: name",14)]
for j,(h,w) in enumerate(hd,1):
    c=sb.cell(1,j,h); c.font=WH; c.fill=HDR; c.border=BOX; c.alignment=Alignment(wrap_text=True); sb.column_dimensions[c.column_letter].width=w
sb.row_dimensions[1].height=32
exs=[["Example Subbie One","","1234567890",0.2,"",datetime.date(2026,4,10),"",""],["Example Subbie Two","","9876543210",0.3,"V1234567890AB",datetime.date(2026,4,20),"","Unmatched — chase registration"],["Example Gross Ltd","","1122334455",0,"",datetime.date(2026,4,10),"",""]]
for r in range(2,NS+2):
    e=exs[r-2] if r-2<len(exs) else [None]*8
    for j in range(1,9):
        c=sb.cell(r,j,e[j-1]); c.font=BLUE; c.fill=YEL; c.border=BOX
    sb.cell(r,6).number_format="dd/mm/yyyy"; sb.cell(r,3).number_format="@"; sb.cell(r,4).number_format="0%"
    sb.cell(r,10,f'=IF(D{r}="",-1,IF(ISNUMBER(D{r}),IF(D{r}>1,D{r}/100,D{r}),IFERROR(VALUE(SUBSTITUTE(TRIM(D{r}),"%",""))/100,-1)))')
    sb.cell(r,11,f'=UPPER(TRIM(A{r}))')
    sb.cell(r,9,f'=IF(A{r}="","",IF(NOT(OR(J{r}=0,J{r}=0.2,J{r}=0.3)),"ADD THE RATE (0%, 20% or 30%)",IF(SUMPRODUCT(--($K$2:$K${NS+1}=K{r}))>1,"DUPLICATE NAME",IF(AND(J{r}=0.3,E{r}=""),"30%: ADD VERIFICATION NUMBER",IF(F{r}="","ADD DATE VERIFIED","OK")))))')
    for j in (10,11): c=sb.cell(r,j); c.font=Font(name=F,size=8,color="808080"); c.fill=PatternFill("solid",fgColor="E7E6E6")
    sb.cell(r,9).font=BLK; sb.cell(r,9).fill=GREY
dvr=DataValidation(type="list",formula1='"0%,20%,30%"'); dvr.showErrorMessage=True; dvr.error="Pick 0%, 20% or 30% (the rate HMRC gave you)"; sb.add_data_validation(dvr); dvr.add(f"D2:D{NS+1}")
sb.conditional_formatting.add(f"I2:I{NS+1}",FormulaRule(formula=['AND(I2<>"",I2<>"OK")'],fill=RED,font=Font(name=F,color="9C0006",bold=True)))
pay=wb.create_sheet("Payments",2)
cols=[("Date paid",12,1),("Subcontractor",26,1),("Their invoice ref",12,1),("Gross ex VAT (£)",13,1),("Materials at cost (£) — see How to use",13,1),("Labour (£)",12,0),("Rate",8,0),("CIS deduction (£)",12,0),("Net to pay ex VAT (£)",13,0),("Tax month",9,0),("Check",30,0),("helper: gross",9,2),("helper: materials",9,2),("helper: CIS",9,2),("helper: month",8,2),("helper: name",14,2),("helper: subbie row",8,2),("helper: first in month",8,2)]
for j,(h,w,_) in enumerate(cols,1):
    c=pay.cell(1,j,h); c.font=WH; c.fill=HDR; c.border=BOX; c.alignment=Alignment(wrap_text=True); pay.column_dimensions[c.column_letter].width=w
pay.row_dimensions[1].height=32; pay.freeze_panes="C2"
exp=[[datetime.date(2026,4,20),"Example Subbie One","S1-01",2000,400],[datetime.date(2026,4,27),"Example Subbie Two","S2-01",1000,0],[datetime.date(2026,5,1),"Example Gross Ltd","G-07",3000,500],[datetime.date(2026,5,12),"Example Subbie One","S1-02",1500,0]]
SB=f"Subbies!$A$2:$A${NS+1}"; SR=f"Subbies!$D$2:$D${NS+1}"
for r in range(2,N+2):
    e=exp[r-2] if r-2<len(exp) else [None]*5
    for j in range(1,12):
        c=pay.cell(r,j); c.border=BOX
        if cols[j-1][2]==1: c.fill=YEL; c.font=BLUE; c.value=e[j-1] if j-1<len(e) else None
        elif cols[j-1][2]==2: c.fill=PatternFill("solid",fgColor="E7E6E6"); c.font=Font(name=F,size=8,color="808080")
        else: c.fill=GREY; c.font=BLK
    pay.cell(r,12).value=f'=IF(ISNUMBER(D{r}),D{r},0)'
    pay.cell(r,13).value=f'=IF(ISNUMBER(E{r}),E{r},0)'
    pay.cell(r,14).value=f'=IF(ISNUMBER(H{r}),H{r},0)'
    pay.cell(r,15).value=f'=IF(ISNUMBER(J{r}),J{r},0)'
    pay.cell(r,16).value=f'=UPPER(TRIM(B{r}))'
    pay.cell(r,17).value=f'=IF(B{r}="",0,SUMPRODUCT((Subbies!$K$2:$K${NS+1}=P{r})*(ROW(Subbies!$K$2:$K${NS+1})-1)))'
    pay.cell(r,18).value=(f'=IF(O{r}=0,0,IF(SUMPRODUCT(($P$1:P{r-1}=P{r})*($O$1:O{r-1}=O{r}))=0,1,0))' if r>2 else f'=IF(O{r}=0,0,1)')
    pay.cell(r,6).value=f'=IF(D{r}="","",L{r}-M{r})'
    pay.cell(r,7).value=f'=IF(B{r}="","",IF(OR(Q{r}<1,Q{r}>{NS}),"?",INDEX(Subbies!$J$2:$J${NS+1},Q{r})))'
    pay.cell(r,8).value=f'=IF(OR(D{r}="",NOT(ISNUMBER(G{r}))),"",IF(OR(G{r}=0,G{r}=0.2,G{r}=0.3),ROUND(MAX(0,F{r})*G{r},2),""))'
    pay.cell(r,9).value=f'=IF(D{r}="","",IF(K{r}="OK",L{r}-N{r},"CHECK"))'
    pay.cell(r,10).value=f'=IF(OR(A{r}="",NOT(ISNUMBER(A{r}))),"",IF(OR(INT(A{r})<Settings!$B$8,INT(A{r})>Settings!$B$9),"Not this year",(YEAR(INT(A{r}))-Settings!$B$6)*12+MONTH(INT(A{r}))-4+IF(DAY(INT(A{r}))>=6,1,0)))'
    pay.cell(r,11).value=(f'=IF(AND(A{r}="",B{r}="",D{r}="",E{r}=""),"",IF(A{r}="","ADD THE DATE",IF(NOT(ISNUMBER(A{r})),"DATE IS TEXT - RETYPE IT",IF(J{r}="Not this year","NOT IN THIS TAX YEAR - left out",'
        f'IF(B{r}="","ADD THE SUBCONTRACTOR",IF(G{r}="?","SUBBIE NOT IN REGISTER",IF(OR(NOT(ISNUMBER(G{r})),AND(G{r}<>0,G{r}<>0.2,G{r}<>0.3)),"RATE MISSING ON SUBBIES TAB",'
        f'IF(D{r}="","ADD THE GROSS",IF(OR(NOT(ISNUMBER(D{r})),AND(E{r}<>"",NOT(ISNUMBER(E{r})))),"A NUMBER IS TEXT - RETYPE IT",IF(D{r}<0,"NEGATIVE - CHECK IT",IF(M{r}>L{r},"MATERIALS MORE THAN GROSS",'
        f'IF(AND(ISNUMBER(INDEX(Subbies!$F$2:$F${NS+1},Q{r})),INT(A{r})<INDEX(Subbies!$F$2:$F${NS+1},Q{r})),"PAID BEFORE VERIFIED - check","OK"))))))))))))')
    for j,fm in [(1,'dd/mm/yyyy'),(4,GBP),(5,GBP),(6,GBP),(7,'0%'),(8,GBP),(9,GBP),(10,'0')]: pay.cell(r,j).number_format=fm
dvs=DataValidation(type="list",formula1=f"={SB}"); dvs.showErrorMessage=True; dvs.errorStyle="warning"; dvs.error="Not in the Subbies register — add and verify them first."; pay.add_data_validation(dvs); dvs.add(f"B2:B{N+1}")
dvd=DataValidation(type="date",operator="between",formula1="DATE(2020,1,1)",formula2="DATE(2040,12,31)",allow_blank=True); dvd.showErrorMessage=True; dvd.error="Type a date, e.g. 20/04/2026"; pay.add_data_validation(dvd); dvd.add(f"A2:A{N+1}")
dvn=DataValidation(type="decimal",operator="between",formula1="-1000000",formula2="1000000",allow_blank=True); dvn.showErrorMessage=True; dvn.error="Type a number only (no £ sign or text)"; pay.add_data_validation(dvn); dvn.add(f"D2:E{N+1}")
pay.print_area="A1:K101"; pay.print_title_rows="1:1"
pay.conditional_formatting.add(f"K2:K{N+1}",FormulaRule(formula=['AND(K2<>"",K2<>"OK")'],fill=RED,font=Font(name=F,color="9C0006",bold=True)))
mo=wb.create_sheet("Monthly",1)
for col,w in zip("ABCDEFGHI",[9,12,12,14,14,14,14,14,16]): mo.column_dimensions[col].width=w
mo["A1"]="Monthly CIS return figures"; mo["A1"].font=H1
hd=["Tax month","From","To","Total paid gross ex VAT (£)","Materials (£)","Deductions (£)","Return due by","Pay HMRC by (electronic)","Subbies paid"]
for j,h in enumerate(hd,1):
    c=mo.cell(3,j,h); c.font=WH; c.fill=HDR; c.alignment=Alignment(wrap_text=True)
mo.row_dimensions[3].height=45
PJ=f"Payments!$O$2:$O${N+1}"; PD=f"Payments!$L$2:$L${N+1}"; PE=f"Payments!$M$2:$M${N+1}"; PH=f"Payments!$N$2:$N${N+1}"; PB=f"Payments!$P$2:$P${N+1}"; PK=f"Payments!$K$2:$K${N+1}"; PF=f"Payments!$R$2:$R${N+1}"
for i in range(1,13):
    r=3+i; mo.cell(r,1,i)
    mo.cell(r,2,f"=DATE(Settings!$B$6,3+A{r},6)").number_format="dd mmm yy"
    mo.cell(r,3,f"=DATE(Settings!$B$6,4+A{r},5)").number_format="dd mmm yy"
    mo.cell(r,4,f"=SUMPRODUCT(({PJ}=A{r})*{PD})").number_format=GBP
    mo.cell(r,5,f"=SUMPRODUCT(({PJ}=A{r})*{PE})").number_format=GBP
    mo.cell(r,6,f"=SUMPRODUCT(({PJ}=A{r})*{PH})").number_format=GBP
    mo.cell(r,7,f"=DATE(YEAR(C{r}),MONTH(C{r}),19)").number_format="dd mmm yy"
    mo.cell(r,8,f"=WORKDAY(DATE(YEAR(C{r}),MONTH(C{r}),22)+1,-1)").number_format="dd mmm yy"
    mo.cell(r,9,f'=SUMPRODUCT(({PJ}=A{r})*{PF})')
mo["A16"]="Total"; mo["A16"].font=B
for j in (4,5,6):
    L=mo.cell(4,j).column_letter; c=mo.cell(16,j,f"=SUM({L}4:{L}15)"); c.font=B; c.number_format=GBP
mo["A20"]="Payment rows that need checking"; mo["F20"]=f'=SUMPRODUCT((LEN({PK})>0)*({PK}<>"OK"))'; mo["F20"].font=Font(name=F,bold=True,color="C00000")
mo["A21"]="Payment rows left out of the totals (date missing, text or not this tax year)"; mo["F21"]=f'=SUMPRODUCT((LEN({PK})>0)*({PJ}=0))'; mo["F21"].font=Font(name=F,bold=True,color="C00000")
mo["A22"]=f'=IF(COUNTA(Payments!A{N+2}:E{N+300})>0,"WARNING: data below row {N+1} on Payments is NOT counted","")'; mo["A22"].font=Font(name=F,bold=True,color="C00000")
mo["A23"]="Pay-HMRC dates move back from weekends to the Friday; bank holidays are not allowed for — check them."; mo["A23"].font=Font(name=F,size=9,italic=True)
mo["A18"]="'Subbies paid' counts different subcontractors paid in the month. A month with no payments still needs telling HMRC about — see How to use."; mo["A18"].font=Font(name=F,size=9,italic=True)
sm=wb.create_sheet("Statement",2)
for col,w in zip("ABCD",[38,26,4,4]): sm.column_dimensions[col].width=w
sm["A1"]="Statement maker (this box doesn't print)"; sm["A1"].font=B
sm["A6"]="Payment and deduction statement"; sm["A6"].font=H1
sm["A3"]="Choose subcontractor →"; sm["A3"].font=B; c=sm["B3"]; c.value="Example Subbie One"; c.font=BLUE; c.fill=YEL; c.border=BOX
sm["A4"]="Choose tax month (1–12) →"; sm["A4"].font=B; c=sm["B4"]; c.value=1; c.font=BLUE; c.fill=YEL; c.border=BOX
dv3=DataValidation(type="list",formula1=f"={SB}"); dv3.showErrorMessage=True; dv3.error="Pick a subbie from the register"; sm.add_data_validation(dv3); dv3.add("B3")
dv4=DataValidation(type="whole",operator="between",formula1="1",formula2="12"); dv4.showErrorMessage=True; dv4.error="Tax month 1 to 12"; sm.add_data_validation(dv4); dv4.add("B4")
SK=f"Subbies!$K$2:$K${NS+1}"
srow=f"SUMPRODUCT(({SK}=UPPER(TRIM(B3)))*(ROW({SK})-1))"
sk=f"({PB}=UPPER(TRIM($B$3)))*({PJ}=$B$4)"
rows=[("Contractor","=Settings!B3"),("Employer reference","=Settings!B4"),("Tax month ending",f"=DATE(Settings!$B$6,4+B4,5)"),
("Subcontractor",'=B3'),("Subcontractor UTR",f'=IF({srow}<1,"NOT IN REGISTER",INDEX(Subbies!$C$2:$C${NS+1},{srow})&"")'),
("Verification number (if 30% / unmatched)",f'=IF({srow}<1,"",IF(INDEX(Subbies!$J$2:$J${NS+1},{srow})=0.3,INDEX(Subbies!$E$2:$E${NS+1},{srow})&"",""))'),
("Gross amount paid (excluding VAT)",f"=SUMPRODUCT({sk}*{PD})"),("Less cost of materials",f"=SUMPRODUCT({sk}*{PE})"),
("Amount liable to deduction",f"=B13-B14"),("Amount deducted",f"=SUMPRODUCT({sk}*{PH})"),("Amount payable (gross less deduction)","=B13-B16")]
for i,(k,f) in enumerate(rows,7):
    sm.cell(i,1,k).font=B if i in (13,16,17) else BLK; c=sm.cell(i,2,f); c.border=BOX; c.font=GRN if i<13 else (B if i in (16,17) else BLK)
    if i>=13: c.number_format=GBP
sm["B9"].number_format="dd/mm/yyyy"
sm["A19"]="Give this to the subcontractor within 14 days of the end of the tax month (by the 19th). Keep a copy. Fix any red rows on Payments first."; sm["A19"].font=Font(name=F,size=9,italic=True)
sm["A2"]=f'=IF(SUMPRODUCT({sk}*(Payments!$K$2:$K${N+1}<>"OK"))>0,"WARNING: a payment to this subbie this month has a red Check - fix it first","")'; sm["A2"].font=Font(name=F,bold=True,color="C00000")
sm.print_area="A6:B17"
# Return lines (per subbie, per month)
rl=wb.create_sheet("Return lines",2)
for col,w in zip("ABCDEFGH",[30,14,18,10,15,15,15,24]): rl.column_dimensions[col].width=w
rl["A1"]="Monthly return — one line per subcontractor"; rl["A1"].font=H1
rl["A3"]="Tax month (1–12) →"; rl["A3"].font=B; c=rl["B3"]; c.value=1; c.font=BLUE; c.fill=YEL; c.border=BOX
dv5=DataValidation(type="whole",operator="between",formula1="1",formula2="12"); dv5.showErrorMessage=True; dv5.error="Tax month 1 to 12"; rl.add_data_validation(dv5); dv5.add("B3")
rl["C3"]='="6 "&TEXT(DATE(Settings!$B$6,3+B3,6),"mmm yyyy")&" to 5 "&TEXT(DATE(Settings!$B$6,4+B3,5),"mmm yyyy")'
for j,h in enumerate(["Subcontractor","UTR","Verification no. (30%)","Rate","Total payments (£)","Materials (£)","CIS deducted (£)","Check"],1):
    c=rl.cell(5,j,h); c.font=WH; c.fill=HDR; c.alignment=Alignment(wrap_text=True)
for i in range(NS):
    r=6+i; sr=2+i
    rk=f"({PB}=Subbies!$K${sr})*({PJ}=$B$3)"
    rl.cell(r,1,f'=IF(OR(Subbies!A{sr}="",SUMPRODUCT({rk})=0),"",Subbies!A{sr})')
    rl.cell(r,2,f'=IF(A{r}="","",Subbies!C{sr}&"")')
    rl.cell(r,3,f'=IF(A{r}="","",IF(Subbies!J{sr}=0.3,Subbies!E{sr}&"",""))')
    rl.cell(r,4,f'=IF(A{r}="","",Subbies!J{sr})').number_format="0%"
    rl.cell(r,5,f'=IF(A{r}="","",SUMPRODUCT({rk}*{PD}))').number_format=GBP
    rl.cell(r,6,f'=IF(A{r}="","",SUMPRODUCT({rk}*{PE}))').number_format=GBP
    rl.cell(r,7,f'=IF(A{r}="","",SUMPRODUCT({rk}*{PH}))').number_format=GBP
    rl.cell(r,8,f'=IF(A{r}="","",IF(SUMPRODUCT({rk}*({PK}<>"OK"))>0,"FIX RED ROWS ON PAYMENTS","OK"))').font=Font(name=F,bold=True,color="C00000")
r=6+NS
rl.cell(r,1,"Total (should match the Monthly tab)").font=B
for j in (5,6,7):
    L=rl.cell(6,j).column_letter; c=rl.cell(r,j,f"=SUM({L}6:{L}{r-1})"); c.font=B; c.number_format=GBP
rl.cell(r+1,1,f'=IF(ABS(SUM(E6:E{r-1})-INDEX(Monthly!$D$4:$D$15,$B$3))>0.005,"Some payments in this month use a name not in the register - see Payments","")').font=Font(name=F,bold=True,color="C00000")
rl.cell(r+2,1,"Only subbies paid in the month are shown. You file the return through HMRC online or your CIS software; this sheet just gathers the figures.").font=Font(name=F,size=9,italic=True)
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
