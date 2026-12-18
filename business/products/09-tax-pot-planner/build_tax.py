from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
import os
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)), "Self-Employed-Tax-Pot-Planner-UK.xlsx")
F="Arial"; BLUE=Font(name=F,color="0000FF"); BLK=Font(name=F); B=Font(name=F,bold=True); H1=Font(name=F,bold=True,size=16)
WH=Font(name=F,bold=True,color="FFFFFF"); YEL=PatternFill("solid",fgColor="FFF2CC"); HDR=PatternFill("solid",fgColor="4B3B6B"); GREY=PatternFill("solid",fgColor="F2F2F2"); GRN=Font(name=F,color="008000")
thin=Side(style="thin",color="BFBFBF"); BOX=Border(left=thin,right=thin,top=thin,bottom=thin)
GBP='£#,##0.00;(£#,##0.00);-'; GBP0='£#,##0;(£#,##0);-'; PCT='0.0%'
wb=Workbook()
def inp(c,v,fm=None):
    c.value=v; c.font=BLUE; c.fill=YEL; c.border=BOX
    if fm: c.number_format=fm
def fx(c,v,fm=None,font=BLK):
    c.value=v; c.font=font; c.border=BOX
    if fm: c.number_format=fm
RED=Font(name=F,bold=True,color="C00000"); PINK=PatternFill("solid",fgColor="F8CBAD")
def dv(ws,rng,lo,hi,msg):
    d=DataValidation(type="decimal",operator="between",formula1=str(lo),formula2=str(hi),allow_blank=True)
    d.showErrorMessage=True; d.errorTitle="Numbers only"; d.error=msg; ws.add_data_validation(d); d.add(rng)
hw=wb.active; hw.title="How to use"; hw.column_dimensions["A"].width=110
for i,(t,f) in enumerate([("Self-Employed Tax Pot & Irregular Income Planner (UK — England, Wales & Northern Ireland)",H1),("",BLK),
("Helps you plan for the January tax bill. Each month, enter what came in and what went out; the planner estimates your income tax and Class 4 National Insurance for the year and tells you how much to move into a tax pot.",BLK),("",BLK),
("How to use",B),
("1. Rates tab: check the figures against gov.uk for the tax year you're using (they are editable). Enter last year's tax bill for payments on account.",BLK),
("2. Monthly tab: each month enter your income BEFORE any CIS deduction (the GROSS figure on your CIS payment statement, not what reached your bank), business expenses, the CIS tax deducted, what you moved into your tax pot, and anything you paid HMRC out of the pot.",BLK),
("   Why gross: CIS deducted is an advance payment of your tax. If you enter the net amount AND the CIS, the deduction is counted twice and you under-save.",RED),
("   VAT-registered? Enter income and expenses EXCLUDING VAT. This pot is for income tax and Class 4 NI only — it does not cover your VAT returns.",RED),
("   Months run with the tax year (6 April to 5 April): put 1–5 April income in March. A month with expenses but no income still counts — type 0 income or just the expenses.",BLK),
("3. Read 'Set aside this month' (worked out on your year so far, so CIS and quiet months even out) and whether the pot is on track. The Payments tab shows the 31 January and 31 July payments.",BLK),
("4. Budget tab: your monthly personal spending, a safety buffer, and a steady 'pay yourself' amount for lumpy income.",BLK),("",BLK),
("Limits — please read",B),
("• Not for Scotland (Scottish income tax bands differ). Sole traders only — not for limited companies.",BLK),
("• Estimates only: ignores other income (employment, pensions, savings, dividends, property), student loans, pension contributions, Gift Aid, Marriage Allowance and losses. Treat it as a savings guide, not your tax return.",BLK),
("• Not covered: Class 2 NI (for 2026/27 treated as paid if profits are £7,105 or more; below that it is voluntary and protects your State Pension record), the £1,000 trading allowance, Plan 1/2/4/5 student loan repayments collected through Self Assessment — check gov.uk if these apply to you.",BLK),
("• Payments on account: not needed if last year's bill was under £1,000 or more than 80% of your tax was paid at source (e.g. CIS). Enter last year's total before CIS on the Rates tab so the planner can test the 80% rule.",BLK),
("• Profit here = income − allowable business expenses. Your accountant or HMRC's calculation is what counts. Not tax advice.",BLK),
("Colour key: yellow cells with blue text = you type. Opens with EXAMPLE figures — replace them.",BLK)],1):
    c=hw.cell(i,1,t); c.font=f; c.alignment=Alignment(wrap_text=True)
# Rates
r=wb.create_sheet("Rates"); r.column_dimensions["A"].width=52; r.column_dimensions["B"].width=16; r.column_dimensions["C"].width=56
r["A1"]="Tax rates & thresholds — CHECK on gov.uk for your tax year"; r["A1"].font=H1
rows=[("Tax year (label)","2026/27",None,"e.g. 2026/27 = 6 Apr 2026 – 5 Apr 2027"),
("Personal allowance (£)",12570,GBP0,"gov.uk/income-tax-rates"),
("Income above which personal allowance is reduced (£)",100000,GBP0,"Reduced by £1 for every £2 above this"),
("Basic rate band width (£ of taxable income)",37700,GBP0,"Basic rate applies to the first £37,700 of taxable income"),
("Additional rate starts at taxable income of (£)",125140,GBP0,""),
("Basic rate",0.20,PCT,""),("Higher rate",0.40,PCT,""),("Additional rate",0.45,PCT,""),
("Class 4 NI lower profits limit (£)",12570,GBP0,"gov.uk/self-employed-national-insurance-rates"),
("Class 4 NI upper profits limit (£)",50270,GBP0,""),("Class 4 NI main rate",0.06,PCT,""),("Class 4 NI rate above upper limit",0.02,PCT,""),
("Payments on account not needed if last year's bill was under (£)",1000,GBP0,"Also not needed if 80%+ of your tax was collected at source (e.g. CIS/PAYE)"),
("Last year's Self Assessment bill (tax + Class 4, after CIS) (£)",4200,GBP,"From your last tax calculation — EXAMPLE"),
("Last year's total tax + Class 4 BEFORE CIS/PAYE was taken off (£)",4200,GBP,"Used for the 80% rule. Same as above if no CIS/PAYE — EXAMPLE"),
("Payments on account already made towards THIS year (£)",0,GBP,"The 31 Jan and 31 Jul payments for this year, if paid")]
for i,(k,v,fm,n) in enumerate(rows,3):
    r.cell(i,1,k).font=BLK; inp(r.cell(i,2),v,fm); r.cell(i,3,n).font=Font(name=F,size=9,italic=True)
R=lambda i: f"Rates!$B${i}"
PA,TAPER,BAND,ADD,BR,HR,AR,L4,U4,M4,A4,POAMIN,LAST,LASTGROSS,POAPAID=[R(i) for i in range(4,19)]
dv(r,"B4:B18",-1000000,10000000,"Type a number (no text).")
def tax_formula(p):
    pa=f"MAX(0,{PA}-MAX(0,({p}-{TAPER})/2))"
    tx=f"MAX(0,{p}-{pa})"
    it=f"(MIN({tx},{BAND})*{BR}+MAX(0,MIN({tx},{ADD})-{BAND})*{HR}+MAX(0,{tx}-{ADD})*{AR})"
    c4=f"(MAX(0,MIN({p},{U4})-{L4})*{M4}+MAX(0,{p}-{U4})*{A4})"
    return it,c4
# Monthly
m=wb.create_sheet("Monthly",1)
for col,w in zip("ABCDEFGHIJK",[12,15,14,14,13,15,15,15,15,15,15]): m.column_dimensions[col].width=w
m["A1"]="Monthly tracker"; m["A1"].font=H1
m["A2"]='="Tax year "&Rates!B3&" — estimates only (see How to use)"'; m["A2"].font=GRN
m["A3"]="Enter income GROSS — before CIS is taken off (from your CIS payment statement). CIS deducted goes in column D."; m["A3"].font=RED
hd=["Month","Income BEFORE CIS deduction (gross) (£)","Business expenses (£)","CIS tax deducted (£)","Profit (£)","Profit so far (£)","Estimated profit for year (£)","Set aside this month (£)","Actually moved to pot (£)","Pot balance (£)","Paid to HMRC out of the pot (£)"]
for j,h in enumerate(hd,1):
    c=m.cell(4,j,h); c.font=WH; c.fill=HDR; c.alignment=Alignment(wrap_text=True,vertical="center")
m.row_dimensions[4].height=60
m["H18"]="(brackets) = over-saved"; m["H18"].font=Font(name=F,size=8,italic=True)
m.print_area="A1:M18"
months=["Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec","Jan","Feb","Mar"]
ex=[(4200,900,0,700),(3100,650,0,500),(5200,1400,0,900)]
for i,mo in enumerate(months):
    rr=5+i
    fx(m.cell(rr,1),mo)
    e=ex[i] if i<len(ex) else (None,None,None,None)
    inp(m.cell(rr,2),e[0],GBP); inp(m.cell(rr,3),e[1],GBP); inp(m.cell(rr,4),e[2],GBP); inp(m.cell(rr,9),e[3],GBP); inp(m.cell(rr,11),None,GBP)
    act=f'AND(B{rr}="",C{rr}="")'
    c=m.cell(rr,14,f'=IF({act},0,1)'); c.font=Font(name=F,size=8,color="808080")
    fx(m.cell(rr,5),f'=IF({act},"",N(B{rr})-N(C{rr}))',GBP)
    fx(m.cell(rr,6),f'=IF({act},"",SUM($E$5:E{rr}))',GBP)
    fx(m.cell(rr,7),f'=IF({act},"",IF(ISNUMBER($M$5),$M$5,F{rr}/SUM($N$5:N{rr})*12))',GBP0)
    fx(m.cell(rr,8),f'=IF({act},"",MAX(0,SUM($E$5:E{rr})*$M$9-SUM($D$5:D{rr}))-SUM($H$4:H{rr-1}))',GBP)
    fx(m.cell(rr,10),f'=SUM($I$5:I{rr})-SUM($K$5:K{rr})',GBP)
m["A17"]="Total"; m["A17"].font=B
m["N4"]="helper: month used"; m["N4"].font=Font(name=F,size=8,color="808080")
dv(m,"B5:D16",-1000000,10000000,"Type a number (no text, no £ sign needed).")
dv(m,"I5:I16",-1000000,10000000,"Type a number.")
dv(m,"K5:K16",0,10000000,"Type a number, 0 or more.")
dv(m,"M5",-10000000,10000000,"Type a number (a loss can be negative), or leave blank.")
for j in (2,3,4,5,8,9,11):
    L=m.cell(5,j).column_letter; fx(m.cell(17,j),f"=SUM({L}5:{L}16)",GBP,B)
# right-hand summary
for col,w in zip("LM",[44,16]): m.column_dimensions[col].width=w
m["L4"]="Your estimate for the year"; m["L4"].font=B
m["L5"]="Override: your own estimate of profit for the year (£) — leave blank to project from months so far"; m["L5"].alignment=Alignment(wrap_text=True); m.row_dimensions[5].height=30
inp(m["M5"],None,GBP0)
m["L6"]="Profit used for the estimate (£)"
fx(m["M6"],'=IF(ISNUMBER(M5),M5,IF(SUM(N5:N16)=0,0,SUM(E5:E16)/SUM(N5:N16)*12))',GBP0)
it,c4=tax_formula("M6")
m["L7"]="Estimated income tax (£)"; fx(m["M7"],f"=ROUND({it},2)",GBP)
m["L8"]="Estimated Class 4 NI (£)"; fx(m["M8"],f"=ROUND({c4},2)",GBP)
m["L9"]="Set-aside rate (tax + NI ÷ profit)"; fx(m["M9"],'=IF(M6>0,(M7+M8)/M6,0)',PCT)
m["L10"]="Estimated bill for the year (£)"; m["L10"].font=B; fx(m["M10"],"=M7+M8",GBP,B)
m["L11"]="Less CIS already deducted (£)"; fx(m["M11"],"=SUM(D5:D16)",GBP)
m["L12"]="Less payments on account already made (£)"; fx(m["M12"],f"={POAPAID}",GBP,GRN)
m["L13"]="Still to pay for this year (£)"; m["L13"].font=B; fx(m["M13"],"=MAX(0,M10-M11-M12)",GBP,B)
m["L14"]="Pot balance (£)"; fx(m["M14"],"=SUM(I5:I16)-SUM(K5:K16)",GBP)
m["L15"]="Owed so far on the year to date, after CIS (£)"; fx(m["M15"],"=MAX(0,SUM(E5:E16)*M9-SUM(D5:D16))",GBP)
m["L16"]="Pot (plus this year's payments on account paid) vs owed so far"
fx(m["M16"],'=IF(SUM(N5:N16)=0,"",IF(M14+M12>=M15-0.005,"On track","Behind by £"&TEXT(M15-M14-M12,"#,##0")))',None,B)
m["L18"]="CHECKS"; m["L18"].font=B
fx(m["M18"],'=IF(SUMPRODUCT(--ISTEXT(B5:D16))+SUMPRODUCT(--ISTEXT(I5:I16))+SUMPRODUCT(--ISTEXT(K5:K16))+SUMPRODUCT(--ISTEXT(Rates!B4:B18))>0,"Some amounts are TEXT — retype them as numbers",IF(AND(SUM(D5:D16)>0,SUM(D5:D16)>=SUM(B5:B16)*0.25),"CIS is 25%+ of income — is income entered GROSS?","All OK"))',None,B)
m["M18"].alignment=Alignment(wrap_text=True); m.row_dimensions[18].height=30
m.conditional_formatting.add("M18",FormulaRule(formula=['$M$18<>"All OK"'],fill=PINK))
# Payments
p=wb.create_sheet("Payments",2); p.column_dimensions["A"].width=60; p.column_dimensions["B"].width=18
p["A1"]="Payments to HMRC (Self Assessment)"; p["A1"].font=H1
p["A3"]="Payments on account for THIS year (based on last year's bill)"; p["A3"].font=B
p["A4"]="Last year's bill (£)"; fx(p["B4"],f"={LAST}",GBP,GRN)
p["A5"]="Payments on account needed?"; fx(p["B5"],f'=IF(B4<{POAMIN},"No (bill under threshold)",IF(AND(N({LASTGROSS})>0,B4<0.2*{LASTGROSS}),"No (over 80% paid at source)","Yes"))')
p["A6"]="1st payment on account — due 31 January (in the tax year) (£)"; fx(p["B6"],'=IF(B5="Yes",ROUND(B4/2,2),0)',GBP)
p["A7"]="2nd payment on account — due 31 July (after the tax year) (£)"; fx(p["B7"],'=IF(B5="Yes",ROUND(B4/2,2),0)',GBP)
p["A9"]="Next 31 January after the tax year ends"; p["A9"].font=B
p["A10"]="Balancing payment for this year (estimated bill − CIS − payments on account due), if both are paid in full (£) — brackets = overpaid"; fx(p["B10"],"=Monthly!M10-Monthly!M11-B6-B7",GBP)
p["A11"]="Plus 1st payment on account for NEXT year (half of this year's bill after CIS, if over threshold) (£)"
fx(p["B11"],f'=IF(OR(Monthly!M10-Monthly!M11<{POAMIN},Monthly!M11>0.8*Monthly!M10),0,ROUND((Monthly!M10-Monthly!M11)/2,2))',GBP)
p["A12"]="Estimated total due that January (£)"; p["A12"].font=B; fx(p["B12"],"=MAX(0,B10)+B11",GBP,B)
fx(p["A13"],'=IF(B10<0,"Payments on account are more than this year looks like needing: HMRC refunds the difference (or it is set against what you owe), and you can ask to reduce them — see the note below.","")',None,Font(name=F,size=9,italic=True))
p["A14"]="If your income has dropped, you can ask HMRC to reduce payments on account — but if you reduce them too far you'll pay interest. Check gov.uk/understand-self-assessment-bill/payments-on-account."
p["A14"].font=Font(name=F,size=9,italic=True); p["A14"].alignment=Alignment(wrap_text=True); p.row_dimensions[14].height=30
for rr in range(4,14): p.cell(rr,1).alignment=Alignment(wrap_text=True)
# Budget
b=wb.create_sheet("Budget",3); b.column_dimensions["A"].width=46; b.column_dimensions["B"].width=16
b["A1"]="Irregular income budget"; b["A1"].font=H1
items=[("Rent / mortgage",900),("Council tax",160),("Energy & water",220),("Food",400),("Phone & internet",60),("Car (personal share) & fuel",150),("Insurance (personal)",40),("Debt repayments",0),("Childcare",0),("Everything else",300)]
b["A3"]="Monthly personal spending"; b["A3"].font=B
for i,(k,v) in enumerate(items,4):
    b.cell(i,1,k).font=BLK; inp(b.cell(i,2),v,GBP0)
e=4+len(items)
b.cell(e,1,"Total monthly need (£)").font=B; fx(b.cell(e,2),f"=SUM(B4:B{e-1})",GBP0,B)
b.cell(e+2,1,"Safety buffer target (months of spending)").font=BLK; inp(b.cell(e+2,2),3,'0')
b.cell(e+3,1,"Buffer target (£)").font=B; fx(b.cell(e+3,2),f"=B{e}*B{e+2}",GBP0,B)
b.cell(e+5,1,"Average monthly profit so far (£)").font=BLK; fx(b.cell(e+5,2),'=IF(COUNT(Monthly!B5:B16)=0,0,SUM(Monthly!E5:E16)/COUNT(Monthly!B5:B16))',GBP0,GRN)
b.cell(e+6,1,"Less tax & NI set-aside at your rate (£)").font=BLK; fx(b.cell(e+6,2),f"=B{e+5}*Monthly!M9",GBP0)
b.cell(e+7,1,"Safe steady 'pay yourself' amount per month (£)").font=B; fx(b.cell(e+7,2),f"=ROUND((B{e+5}-B{e+6})*0.9,-1)",GBP0,B)
b.cell(e+8,1,"Covers your monthly need?").font=BLK; fx(b.cell(e+8,2),f'=IF(B{e+7}>=B{e},"Yes","Short by £"&TEXT(B{e}-B{e+7},"#,##0"))')
b.cell(e+10,1,"Pay yourself the same amount every month from the business account; good months top up the buffer, bad months draw on it. 'Safe' = 90% of average profit after tax, rounded.").font=Font(name=F,size=9,italic=True)
b.cell(e+10,1).alignment=Alignment(wrap_text=True); b.row_dimensions[e+10].height=30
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
hw.page_setup.fitToHeight = 1   # How-to fits on one page
wb.save(OUT); print("saved")
