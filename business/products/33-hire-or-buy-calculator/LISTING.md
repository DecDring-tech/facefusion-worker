# Product 33 — Hire or Buy? Tool & Plant Calculator (UK trades)

**File:** `Hire-or-Buy-Tool-and-Plant-Calculator.xlsx`. Rebuild with `build_hirebuy.py`; it has 789 formulas and 0 errors.
Only long-standing Excel functions are used (SUMPRODUCT, INDEX, COUNTIF, TEXT; no macros). Made for desktop Excel; not tested
in Google Sheets or Numbers.
Tabs: Start Here · Dashboard · Settings · Items (30 rows).

What it does: for each tool or piece of plant, the yearly cost of hiring it (hires a year × (days per hire × day rate +
delivery and collection)) against the yearly cost of owning it ((price − resale value) ÷ years kept + yearly running costs +
optional interest on the money tied up: rate × average of price and end value), which is cheaper and by how much (amber
"close call" within 10%), and the break-even hire days a year. Dashboard: all items, the yearly saving from buying the
items where buying is cheaper, and the money needed to buy them. Before tax; no tax rules worked out. Start Here points to
HSE guidance (PUWER, LOLER) for owners' inspection duties without stating them, and lists what the sums leave out.

**Worked example (made-up prices, checked by hand, cost of money 0% unless stated):**
- Scaffold tower: hire 10 × (3 × £45 + £30) = £1,650 a year; own (£1,800 − £300) ÷ 8 + £120 = £307.50 → buy, about £1,343 a
  year cheaper; break-even £307.50 ÷ (£45 + £30 ÷ 3) = 5.6 hire days a year.
- Mini digger (on finance at 6%): hire 4 × (2 × £110 + £90) = £1,240; own (£14,000 − £5,000) ÷ 10 + £900 + 6% × (£14,000 +
  £5,000) ÷ 2 = £2,370 → hire, about £1,130 cheaper; break-even 15.3 days.
- Nail gun: hire 6 × 5 × £25 = £750; own (£450 − £50) ÷ 4 + £40 = £140 → buy, £610 cheaper; break-even 5.6 days.
- Cement mixer: hire 5 × (5 × £18 + £20) = £550; own (£400 − £40) ÷ 5 + £30 = £102 → buy, £448 cheaper; 4.6 days.
- Dashboard: saving £2,400.50 a year from buying the tower, nail gun and mixer; money needed £2,650.
- Re-tested on copies: 5% cost of money (nail gun £152.50, mixer £113), a close call (£100 vs £99.75 → "About the same"),
  0 hires a year, a name with * (no false match), the same name in different case with a trailing space (flagged), "ten" as
  a rate, resale above price, more than 366 hire days, #N/A pasted in, a typed-over result, text below the last row, and a
  real LibreOffice row delete and insert (warned; other rows stay right).

## ⚠️ Before listing — Dec
1. Put in two things you really hire (your last hire invoices) and what they'd cost to buy. Do the answers match your gut?
2. Screenshots: the Dashboard and the Items tab.

## Etsy listing
**Title:** Hire or Buy Calculator UK | Tool and Plant Hire vs Buying Cost | Break Even Days | Builders Roofers Trades Spreadsheet

**Price:** £4

**Description:**
Keep hiring the scaffold tower, or buy one? This spreadsheet works out the yearly cost both ways for each tool or piece of
plant, and how many hire days a year it takes before buying is cheaper.

• Hiring: day rate, delivery and collection, days per hire, hires a year
• Owning: price, years you'd keep it, what you'd sell it for, yearly running costs (servicing, inspections, insurance, storage)
• Optional cost of money: your loan or finance rate, or what the cash could earn
• Which is cheaper and by how much, with close calls highlighted
• Break-even hire days a year for each item
• Up to 30 items, with a summary of the saving and the money needed to buy
• Flags missing or mistyped entries

What you get: 1 × Excel file (.xlsx), made for desktop Microsoft Excel. Instant download.
The example prices are made up: use your own quotes. Figures are before tax, and it only works with the numbers you type: not
tax or financial advice. Owning kit can bring safety-inspection duties: Start Here points to the HSE guidance.

How it was made: designed for UK roofers and trades. The spreadsheet was built with the help of AI tools.

**Tags (13):** hire or buy · plant hire · tool hire · break even · cost calculator · builders spreadsheet · roofer spreadsheet · trades spreadsheet · small business uk · sole trader uk · equipment cost · scaffold tower · spreadsheet template
