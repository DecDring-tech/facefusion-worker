# Product 38 — Employee Cost Calculator UK 2026-27 (vs a subcontractor)

**File:** `Employee-Cost-Calculator-UK.xlsx`. Rebuild with `build_empcost.py`; it has 588 formulas and 0 errors.
It uses only long-standing Excel functions (SUMPRODUCT, ROUND, MIN/MAX, TEXT) and no macros. Made for desktop Excel; not tested in Google Sheets or Numbers.
Tabs: Start Here · Dashboard · Settings · People (20 rows).

**Who it's for:** small trades businesses thinking about taking on their first (or next) employee, and wondering how that compares with using subcontractors.

**What it does:** for each person (age, apprentice or not, hourly rate, paid hours a week, pension Auto/Yes/No) it works out:
- **Yearly pay**, and the **minimum wage** that applies for their age or apprenticeship. Pay below it is flagged pink.
- **Employer's National Insurance:** 15% over £5,000. Under-21s, and apprentices under 25, pay 0% up to £50,270.
- **Employment Allowance:** up to £10,500 for the team, shared in proportion to each person's NI. The user can switch it off.
- **Employer's pension:** for anyone auto-enrolled (aged 22 to State Pension age and earning over £10,000) or in the scheme anyway, 3% of qualifying earnings (£6,240 to £50,270).
- **Total yearly cost**, and the **cost per hour actually worked** (5.6 weeks of holiday is paid but not worked).
- **Pension opt-in cost:** for staff not auto-enrolled, what the employer must pay if they ask to join (anyone earning over £6,240).
- **Hours warnings:** under-18s over 40 hours a week are flagged pink; over 48 hours notes the written opt-out.
- **A subcontractor comparison:** optionally, what a sub on a given day rate would cost for the same working hours.

The Dashboard shows the team's pay, the holiday pay within it, NI before and after the allowance, pension, total, per month, and anyone below the minimum wage. It also has a stacked chart per person.

**Not included, and the file says so:** employer's liability insurance, sick pay, training, tools, PPE, van, and management time.
- It also says employee-or-subcontractor isn't a cost choice. It depends on how the work is done, and points to HMRC's "Check employment status for tax".
- It isn't payroll software. NI is worked out on yearly pay, not each pay period.

**Sources (gov.uk, read 19/12/2026):**
- "Rates and thresholds for employers 2026 to 2027" (updated 1 Dec 2026)
- "National Minimum Wage and National Living Wage rates"
- "Workplace pensions: what you, your employer and the government pay" and "How to enrol staff"
- "Holiday entitlement"
- "Employment Allowance" eligibility
- "Statutory Sick Pay"

⏳ Re-check every April (NI, the allowance, minimum wage and the pension thresholds all change).

**Worked example** (made up; 52 weeks paid, 5.6 weeks holiday):
- **Roofer**, 34, £17.50/hr, 40 hrs: pay £36,400; NI before allowance £4,710; pension £904.80. Compared with a sub at £200 a day (8 hrs) for the same 1,856 working hours (£46,400), employing costs £9,095 less, before insurance, van and tools.
- **Labourer**, 19, £11.50/hr: pay £23,920; NI £0 (under 21); not auto-enrolled (under 22).
- **Apprentice**, 17, 1st year, £8.50/hr, 37.5 hrs: pay £16,575; NI £0; minimum wage £8.00.
- **Part-time office**, 45, £13/hr, 16 hrs: pay £10,816; NI £872.40; pension £137.28.
- **Team:** pay £87,711 (holiday pay £9,445.80); NI £5,582.40, all covered by the Employment Allowance; pension £1,042.08; total £88,753.08 (£7,396.09 a month).

**How it was checked:**
- **Independent Python model.** Every person's pay, minimum wage, NI after the allowance, pension, total, cost per hour and sub comparison were compared with it, and so were the Dashboard totals.
- **Random tests.** 111 random people over 6 random sets of settings gave 0 differences. The people included ages 16–70 (including 18, 19, 20, 21, 22, 24, 25 and State Pension age), apprentices in their 1st or later year, rates 1p under each minimum wage, pension Auto/Yes/No/blank, part-time, and 45+ hours. The settings included the allowance on and off, a £5,000 allowance, 52.14 weeks, 6.4 weeks holiday, 7.5-hour sub days, NI 13.8% and threshold £9,100, and pension at 5%.
- **Bad inputs.** These are flagged and left out of the totals:
  - age not 16–100;
  - text in a number;
  - a wrong apprentice or pension choice;
  - a negative day rate;
  - error values pasted into any input (contained in that row).
- **Independent review (19/12/2026):** 13 findings (4 medium, 9 low, none blocking), all fixed and re-tested:
  - the pension opt-in cost is shown for staff who aren't auto-enrolled;
  - under-18 hours over 40 are flagged, and over 48 notes the opt-out;
  - a director's own salary is mentioned (add yourself as a row: it uses part of the allowance);
  - the sub comparison says "before insurance, van, tools, sick pay" and that it assumes the sub is booked for every hour;
  - a blank allowance setting now means "not claimed";
  - Settings mistakes stop the People rows ("FIX SETTINGS FIRST");
  - £12.705 an hour no longer passes the £12.71 minimum;
  - "over £10,000" wording;
  - notes on the 28-day holiday cap, college days, and veterans' relief not being included;
  - clearer messages;
  - the "payroll planner" tag was swapped.

  After the fixes: 0 differences on 100 more random people, and the reviewer's cases give the right answers.
- **Real LibreOffice row operations.** These are all flagged, with no double counting:
  - cutting a row;
  - deleting a row;
  - clearing a row's formulas;
  - typing over a worked-out cell or a Dashboard figure.

## ⚠️ Before listing — Dec
1. Put in one real worker (or the job you're thinking of creating) and, if you have one, compare with a payslip or your payroll software's employer costs for a month (×12).
2. Re-check the rates on gov.uk on the day you list.
3. Screenshots: the Dashboard (chart) and the People tab.

## Etsy listing
**Title:** Employee Cost Calculator UK 2026-27 | True Cost of Hiring Staff, Employer NI, Pension, Minimum Wage vs Subcontractor | Trades Spreadsheet

**Price:** £4

**Description:**
Thinking about taking someone on? The hourly rate is only part of it. This spreadsheet works out what each employee really costs
you a year, and per hour actually worked, using the 2026-27 rates published on gov.uk.

• Yearly pay, holiday pay (5.6 weeks paid but not worked) and cost per hour worked
• Employer's National Insurance, including the 0% rate for under-21s and apprentices under 25
• Employment Allowance (up to £10,500) shared across your team, with an on/off switch
• Workplace pension: who must be auto-enrolled and your 3% minimum
• Minimum wage check by age and apprenticeship year, flagged if pay is below it
• Optional comparison with a subcontractor's day rate for the same working hours
• Dashboard with team totals, per month, and a chart per person

What you get: 1 × Excel file (.xlsx), made for desktop Microsoft Excel. Instant download. Rates are in a Settings tab you can update each April.

Please note: it isn't payroll software, and it leaves out insurance, sick pay, tools and vans (listed in the file so you don't forget).
Whether someone is an employee or a subcontractor depends on how the work is done, not on cost. Use the government's employment
status checker. Not tax, legal or employment advice.

How it was made: designed for UK trades businesses. The spreadsheet was built with the help of AI tools, and the formulas were checked against an independent calculation.

**Tags (13):** employee cost · hiring staff uk · employer ni · small business uk · cost of employee · minimum wage · trades spreadsheet · roofer spreadsheet · subcontractor · staff cost · business planner · sole trader uk · first employee
