from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule
import datetime
import os
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)), "Trades-Job-Costing-and-Profit-Tracker.xlsx")
F="Arial"; BLUE=Font(name=F,color="0000FF"); BLK=Font(name=F); B=Font(name=F,bold=True); H1=Font(name=F,bold=True,size=16)
WH=Font(name=F,bold=True,color="FFFFFF"); YEL=PatternFill("solid",fgColor="FFF2CC"); HDR=PatternFill("solid",fgColor="2E6B4F"); GREY=PatternFill("solid",fgColor="F2F2F2")
thin=Side(style="thin",color="BFBFBF"); BOX=Border(left=thin,right=thin,top=thin,bottom=thin)
GBP='£#,##0.00;(£#,##0.00);-'; PCT='0.0%;-0.0%;-'
N=300
wb=Workbook()
hw=wb.active; hw.title="How to use"; hw.column_dimensions["A"].width=105
for i,(t,f) in enumerate([("Trades Job Costing & Profit Tracker",H1),("",BLK),
("See which jobs actually make money: what you quoted vs what the job really cost you in materials, labour, subbies, scaffold, skips and mileage.",BLK),("",BLK),
("How to use",B),("1. Settings tab: your day rate, cost per mile, job types and month to start the year.",BLK),
("2. Jobs tab: one row per quote. Fill the yellow columns as the job goes (quote → won → costs → paid). Grey columns calculate themselves.",BLK),
("3. Dashboard tab: win rate, income, profit and margin — overall, by job type and by month.",BLK),("",BLK),
("Colour key: yellow cells with blue text = you type. Everything else is calculated. The first 3 rows are EXAMPLES — delete or overwrite them.",BLK),
("Status meanings: Quoted (waiting), Won (accepted), Lost, In progress, Done (finished, not paid), Paid. Income and profit count Won, In progress, Done and Paid.",BLK),("",BLK),
("Profit here is job profit before overheads (van, insurance, phone, accountant) and before tax. It is a management tool, not a tax return.",BLK),
("Works in Microsoft Excel and Google Sheets. Room for 300 jobs — copy the last row down for more.",BLK)],1):
    c=hw.cell(i,1,t); c.font=f; c.alignment=Alignment(wrap_text=True)
st=wb.create_sheet("Settings"); st.column_dimensions["A"].width=40; st.column_dimensions["B"].width=22
st["A1"]="Settings"; st["A1"].font=H1
for i,(k,v,fm) in enumerate([("Business name","[Your business name]",None),("Default labour day rate per person (£)",180,GBP),("Vehicle cost per mile (£) — your own figure",0.45,'£0.00'),("Year starts (date)",datetime.date(2026,4,6),'dd/mm/yyyy')],3):
    st.cell(i,1,k).font=BLK; c=st.cell(i,2,v); c.font=BLUE; c.fill=YEL; c.border=BOX
    if fm: c.number_format=fm
st["C5"]="Example only. Use your real running cost, or the HMRC approved mileage rate if you prefer (check gov.uk for the current rate)."; st["C5"].font=Font(name=F,size=9,italic=True)
st["C6"]="e.g. 6 April for the UK tax year, or 1 January."; st["C6"].font=Font(name=F,size=9,italic=True)
st["A9"]="Job types (edit the list)"; st["A9"].font=B
types=["Re-roof","Repair","Flat roof","Chimney / lead","Fascias & gutters","Emergency","Other"]
for i,t in enumerate(types,10):
    c=st.cell(i,1,t); c.font=BLUE; c.fill=YEL; c.border=BOX
for i in range(10+len(types),22):
    c=st.cell(i,1); c.fill=YEL; c.border=BOX; c.font=BLUE
js=wb.create_sheet("Jobs",1)
cols=[("Job ID",9,1),("Date quoted",12,1),("Customer",20,1),("Area / postcode",13,1),("Job type",16,1),("Status",12,1),
("Quoted price ex VAT (£)",13,1),("Date paid",12,1),("Materials (£)",12,1),("Labour days (people × days)",12,1),("Day rate (£) — blank = default",12,1),
("Labour cost (£)",12,0),("Subcontractors (£)",12,1),("Scaffold (£)",11,1),("Skip / waste (£)",11,1),("Miles",9,1),("Mileage cost (£)",11,0),("Other costs (£)",11,1),
("Total cost (£)",12,0),("Profit (£)",12,0),("Margin",9,0),("Counts as income?",10,0),("Notes",28,1)]
for j,(h,w,_) in enumerate(cols,1):
    c=js.cell(1,j,h); c.font=WH; c.fill=HDR; c.alignment=Alignment(wrap_text=True,vertical="center"); c.border=BOX
    js.column_dimensions[c.column_letter].width=w
js.row_dimensions[1].height=48; js.freeze_panes="C2"
ex=[["J001",datetime.date(2026,9,2),"Example — Mrs A","AB1","Re-roof","Paid",7200,datetime.date(2026,9,30),2150,8,None,None,0,1150,280,120,None,60],
["J002",datetime.date(2026,9,10),"Example — Mr B","AB2","Repair","Done",450,None,60,1,None,None,0,0,0,30,None,0],
["J003",datetime.date(2026,9,15),"Example — Ms C","AB3","Flat roof","Lost",3400,None,0,0,None,None,0,0,0,25,None,0]]
for r in range(2,N+2):
    e=ex[r-2] if r-2<len(ex) else [None]*18
    for j in range(1,24):
        c=js.cell(r,j); c.border=BOX
        inputcol=cols[j-1][2]==1
        if inputcol:
            c.fill=YEL; c.font=BLUE
            if j-1<len(e) and e[j-1] is not None: c.value=e[j-1]
        else:
            c.fill=GREY; c.font=BLK
    js.cell(r,12).value=f'=IF(J{r}="","",J{r}*IF(K{r}="",Settings!$B$4,K{r}))'
    js.cell(r,17).value=f'=IF(P{r}="","",P{r}*Settings!$B$5)'
    js.cell(r,19).value=f'=IF(F{r}="","",SUM(I{r},L{r},M{r},N{r},O{r},Q{r},R{r}))'
    js.cell(r,22).value=f'=IF(OR(F{r}="Won",F{r}="In progress",F{r}="Done",F{r}="Paid"),"Yes",IF(F{r}="","","No"))'
    js.cell(r,20).value=f'=IF(V{r}="Yes",G{r}-S{r},"")'
    js.cell(r,21).value=f'=IF(AND(V{r}="Yes",N(G{r})>0),T{r}/G{r},"")'
    for j,fm in [(2,'dd/mm/yyyy'),(8,'dd/mm/yyyy'),(7,GBP),(9,GBP),(11,GBP),(12,GBP),(13,GBP),(14,GBP),(15,GBP),(17,GBP),(18,GBP),(19,GBP),(20,GBP),(21,PCT),(10,'0.0'),(16,'0')]:
        js.cell(r,j).number_format=fm
dv=DataValidation(type="list",formula1="=Settings!$A$10:$A$21"); js.add_data_validation(dv); dv.add(f"E2:E{N+1}")
dv2=DataValidation(type="list",formula1='"Quoted,Won,Lost,In progress,Done,Paid"'); js.add_data_validation(dv2); dv2.add(f"F2:F{N+1}")
js.conditional_formatting.add(f"T2:T{N+1}",CellIsRule(operator="lessThan",formula=["0"],font=Font(name=F,color="C00000",bold=True)))
# Dashboard
d=wb.create_sheet("Dashboard",1)
for col,w in zip("ABCDEFG",[30,14,14,14,14,14,14]): d.column_dimensions[col].width=w
d["A1"]="Dashboard"; d["A1"].font=H1
R=f"Jobs!$F$2:$F${N+1}"; G_=f"Jobs!$G$2:$G${N+1}"; T_=f"Jobs!$T$2:$T${N+1}"; V_=f"Jobs!$V$2:$V${N+1}"; E_=f"Jobs!$E$2:$E${N+1}"; B_=f"Jobs!$B$2:$B${N+1}"
k=[("Quotes given",f'=COUNTA({R})',"0"),("Jobs won (won/in progress/done/paid)",f'=COUNTIF({V_},"Yes")',"0"),("Jobs lost",f'=COUNTIF({R},"Lost")',"0"),
("Win rate (won ÷ decided)",'=IF(B4+B5=0,"",B4/(B4+B5))',PCT),("Income from won jobs (£)",f'=SUMIF({V_},"Yes",{G_})',GBP),("Job profit (£)",f'=SUM({T_})',GBP),
("Average margin",'=IF(B7=0,"",B8/B7)',PCT),("Done but not paid (£)",f'=SUMIF({R},"Done",{G_})',GBP),("Still waiting on quotes (£)",f'=SUMIF({R},"Quoted",{G_})',GBP),("Costs spent on lost quotes (£)",f'=SUMIF({R},"Lost",Jobs!$S$2:$S${N+1})',GBP)]
for i,(lab,f,fm) in enumerate(k,3):
    d.cell(i,1,lab).font=BLK; c=d.cell(i,2,f); c.number_format=fm; c.border=BOX; c.font=B
d["A14"]="By job type"; d["A14"].font=B
for j,h in enumerate(["Job type","Quotes","Won","Win rate","Income (£)","Profit (£)","Margin"],1):
    c=d.cell(15,j,h); c.font=WH; c.fill=HDR
for i in range(12):
    r=16+i
    d.cell(r,1,f'=IF(Settings!A{10+i}="","",Settings!A{10+i})').font=Font(name=F,color="008000")
    d.cell(r,2,f'=IF(A{r}="","",COUNTIF({E_},A{r}))')
    d.cell(r,3,f'=IF(A{r}="","",COUNTIFS({E_},A{r},{V_},"Yes"))')
    d.cell(r,4,f'=IF(A{r}="","",IF(COUNTIFS({E_},A{r},{V_},"Yes")+COUNTIFS({E_},A{r},{R},"Lost")=0,"",C{r}/(COUNTIFS({E_},A{r},{V_},"Yes")+COUNTIFS({E_},A{r},{R},"Lost"))))').number_format=PCT
    d.cell(r,5,f'=IF(A{r}="","",SUMIFS({G_},{E_},A{r},{V_},"Yes"))').number_format=GBP
    d.cell(r,6,f'=IF(A{r}="","",SUMIFS({T_},{E_},A{r}))').number_format=GBP
    d.cell(r,7,f'=IF(A{r}="","",IF(N(E{r})=0,"",F{r}/E{r}))').number_format=PCT
d["A30"]="By month (month the job was quoted)"; d["A30"].font=B
for j,h in enumerate(["Month starting","Quotes","Won","Income (£)","Profit (£)"],1):
    c=d.cell(31,j,h); c.font=WH; c.fill=HDR
for i in range(12):
    r=32+i
    c=d.cell(r,1,f"=DATE(YEAR(Settings!$B$6),MONTH(Settings!$B$6)+{i},1)"); c.number_format="mmm yyyy"
    nx=f"DATE(YEAR(A{r}),MONTH(A{r})+1,1)"
    d.cell(r,2,f'=COUNTIFS({B_},">="&A{r},{B_},"<"&{nx})')
    d.cell(r,3,f'=COUNTIFS({B_},">="&A{r},{B_},"<"&{nx},{V_},"Yes")')
    d.cell(r,4,f'=SUMIFS({G_},{B_},">="&A{r},{B_},"<"&{nx},{V_},"Yes")').number_format=GBP
    d.cell(r,5,f'=SUMIFS({T_},{B_},">="&A{r},{B_},"<"&{nx})').number_format=GBP
d["A45"]="Months use the 1st of the month of your 'Year starts' date. Profit is before overheads and tax."; d["A45"].font=Font(name=F,size=9,italic=True)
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
