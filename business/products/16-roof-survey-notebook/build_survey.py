"""Build product 16: Roof Survey Notebook (A4, KDP paperback + Etsy printable).
python build_survey.py  -> writes survey.html next to this script; then render with:
node -e "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+process.argv[1]);await p.pdf({path:process.argv[2],width:'8.27in',height:'11.69in',printBackground:true});await b.close()})()" survey.html Roof-Survey-Notebook-A4.pdf
"""
import math, os

N_SURVEYS = 50
css = """
@page { size: 8.27in 11.69in; margin: 0.6in 0.6in 0.55in 0.6in; }
* { box-sizing: border-box; }
body { margin:0; font-family: Arial, Helvetica, sans-serif; color:#111; }
.pg { page-break-after: always; height: 10.5in; position: relative; overflow: hidden; padding-top: 0.01in; }
h1 { font-size: 28pt; margin: 2.2in 0 0.2in; line-height:1.15; }
h2 { font-size: 14pt; margin: 0 0 0.08in; }
h3 { font-size: 10pt; margin: 0.12in 0 0.04in; }
.sub { font-size: 10pt; color:#444; }
p, li { font-size: 10pt; line-height: 1.45; }
table { width:100%; border-collapse: collapse; font-size: 8.5pt; table-layout: fixed; }
th { background:#e6e6e6; border:0.6pt solid #777; padding:2.5pt; text-align:left; }
td { border:0.6pt solid #999; height: 0.3in; padding:2pt; }
.ref td { height:auto; padding:3pt; }
.cb { display:inline-block; width:9pt; height:9pt; border:0.8pt solid #555; margin:0 3pt -1pt 8pt; }
.row { font-size: 9pt; margin: 3pt 0; }
.line { border-bottom: 0.6pt solid #999; height: 0.3in; }
.grid { height: 6.6in; border:0.8pt solid #777;
        background-image: radial-gradient(circle, #9a9a9a 0.9px, transparent 1px); background-size: 0.2in 0.2in; }
.foot { position:absolute; bottom:0; left:0; right:0; text-align:center; font-size:7.5pt; color:#888; }
.box { border:0.8pt solid #777; padding: 0.12in; margin-top: 0.15in; }
.two { display:flex; gap:0.15in; } .two > div { flex:1; }
"""
pages = []


def page(body, foot=""):
    pages.append(f'<div class="pg">{body}<div class="foot">{foot}</div></div>')


def cbs(items):
    return "".join(f'<span class="cb"></span>{x}' for x in items)


# --- front matter ---
page('<h1>Roof Survey Notebook</h1><div class="sub">50 surveys · measurements · condition checklist · sketch grid · quote notes</div>'
     '<div class="box" style="margin-top:1.2in"><p>Name / business:</p><div class="line"></div><p>Phone:</p><div class="line"></div>'
     '<p>Book number: ______ &nbsp;&nbsp; From: ___/___/______ &nbsp; To: ___/___/______</p><p>If found, please return to the above.</p></div>')
page('<h2>How to use this notebook</h2><ul>'
     '<li>Each survey has two pages. The <b>left</b> page is details, measurements and condition. The <b>right</b> page is the sketch grid and the quote notes.</li>'
     '<li>Give every survey a <b>job ref</b> (e.g. S014). Use the same ref on your photos, quote and invoice so everything matches up.</li>'
     '<li>Measure every slope. Write down the pitch you measure. To get the true slope area, use the table on the next page.</li>'
     '<li>Tick the condition boxes as you go: <b>OK</b>, <b>Repair</b> or <b>Replace</b>. Anything you can’t see, tick <b>Not seen</b>. Never guess.</li>'
     '<li>Take before-photos of everything you mark as Repair or Replace. Customers trust a photo more than words.</li>'
     '<li>Use the job index at the back to find a survey quickly when a customer rings back.</li>'
     '<li>This is a record book, not a safety document. Plan safe access for every survey and follow HSE guidance on working at height.</li></ul>')
# reference page: pitch factors (computed, not typed)
pitches = [15, 17.5, 20, 22.5, 25, 27.5, 30, 35, 40, 42.5, 45, 50, 55, 60]
rows = "".join(f"<tr><td>{p:g}°</td><td>{1/math.cos(math.radians(p)):.3f}</td></tr>" for p in pitches)
page('<h2>Quick reference</h2>'
     '<h3>Slope area from plan area (pitch factor)</h3>'
     '<p>Slope area = plan area (length × <b>horizontal</b> depth) × pitch factor.<br>'
     'If you measured the <b>rafter</b> (along the slope) instead: slope area = length × rafter length. Do not apply the factor again.<br>'
     'Rafter length = horizontal run (half the span on a simple gable) × pitch factor.</p>'
     f'<div class="two"><div><table class="ref"><tr><th>Pitch</th><th>Factor</th></tr>{rows}</table></div>'
     '<div><h3>Worked example</h3><p>Slope 9.6 m long, horizontal depth 4.2 m, pitch 35°.<br>'
     f'Plan area = 9.6 × 4.2 = 40.32 m².<br>Slope area = 40.32 × {1/math.cos(math.radians(35)):.4f} = '
     f'{40.32/math.cos(math.radians(35)):.2f} m².</p>'
     '<h3>Always add for waste</h3><p>Add a waste allowance for cuts at hips, valleys and verges. Use your own figures or the manufacturer’s.</p>'
     '<h3>Check before quoting</h3><p>Use the manufacturer’s minimum pitch and fixing specification for the tile, slate or membrane you will use.</p></div></div>')

# --- survey spreads ---
COND = ["Ridge", "Hips", "Valleys", "Verges", "Tiles / slates", "Flashings & abutments", "Chimney stack & pointing",
        "Felt / membrane", "Battens", "Fascias", "Soffits", "Gutters", "Downpipes", "Flat roof covering", "Roof windows",
        "Loft: ventilation / damp / insulation"]
for i in range(1, N_SURVEYS + 1):
    cond_rows = "".join(f"<tr><td>{c}</td><td></td><td></td><td></td><td></td><td></td></tr>" for c in COND)
    meas = "".join("<tr>" + "<td></td>" * 7 + "</tr>" for _ in range(6))
    left = (f'<h2>Survey {i} &nbsp;—&nbsp; Job ref: ________ &nbsp;&nbsp; Date: ___/___/______</h2>'
            '<table><tr><th style="width:50%">Customer name</th><th>Phone</th></tr><tr><td></td><td></td></tr>'
            '<tr><th>Address &amp; postcode</th><th>How they found you</th></tr><tr><td style="height:0.45in"></td><td></td></tr></table>'
            '<div class="row"><b>Property:</b>' + cbs(["House", "Bungalow", "Flat", "Commercial", "Listed / conservation area?"]) + '</div>'
            '<div class="row"><b>Roof:</b>' + cbs(["Pitched", "Flat", "Both"]) + ' &nbsp; <b>Covering:</b>' +
            cbs(["Concrete tile", "Clay tile", "Slate", "Felt", "GRP", "EPDM", "Other: ______"]) + '</div>'
            '<div class="row"><b>Access:</b>' + cbs(["Ladder", "Scaffold", "Tower", "Cherry picker"]) +
            ' &nbsp; Parking / skip space: ________ &nbsp; Storeys: ____</div>'
            '<h3>Measurements <span style="font-weight:normal;font-size:8pt">— area = length × horizontal depth × pitch factor, '
            'OR length × rafter length (no factor)</span></h3><table><tr><th style="width:20%">Slope / area</th><th>Length (m)</th>'
            '<th>Horizontal depth (m)</th><th>Rafter length (m)</th><th>Pitch °</th><th>Area (m²)</th><th style="width:17%">Notes</th></tr>'
            + meas + '</table>'
            '<h3>Condition</h3><table><tr><th style="width:34%">Item</th><th style="width:9%">OK</th><th style="width:10%">Repair</th>'
            '<th style="width:11%">Replace</th><th style="width:11%">Not seen</th><th>Notes</th></tr>' + cond_rows + '</table>'
            '<div class="row" style="margin-top:5pt"><b>Photos taken:</b>' + cbs(["Yes"]) + ' &nbsp; numbers / refs: ______________ '
            '&nbsp; <b>Asbestos suspected?</b>' + cbs(["No", "Yes – get it tested before work"]) + '</div>')
    page(left, f"Survey {i} · page 1")
    right = (f'<h2>Survey {i} &nbsp;—&nbsp; sketch &amp; quote notes</h2>'
             '<p class="sub">Sketch the roof plan: mark slopes, lengths, ridge, hips, valleys, chimneys, roof windows and problem areas.</p>'
             '<div class="grid"></div>'
             '<h3>Work needed / quote items</h3>' + '<div class="line"></div>' * 6 +
             '<div class="row" style="margin-top:6pt"><b>Quote sent:</b> ___/___/______ &nbsp; £__________ &nbsp; '
             '<b>Follow up:</b> ___/___/______ &nbsp; <b>Outcome:</b>' + cbs(["Won", "Lost", "No reply"]) + '</div>')
    page(right, f"Survey {i} · page 2")

# --- job index ---
for k in range(2):
    rows = "".join(f"<tr><td>{n}</td><td></td><td></td><td></td><td></td></tr>" for n in range(k * 25 + 1, k * 25 + 26))
    page(f'<h2>Job index ({k+1}/2)</h2><table><tr><th style="width:10%">Survey</th><th style="width:14%">Job ref</th>'
         f'<th style="width:14%">Date</th><th style="width:40%">Customer &amp; postcode</th><th>Outcome</th></tr>{rows}</table>')
for _ in range(2):
    page('<h2>Notes</h2>' + '<div class="line"></div>' * 30)

html = ('<!DOCTYPE html><html lang="en-GB"><head><meta charset="utf-8"><title>Roof Survey Notebook</title>'
        f'<style>{css}</style></head><body>{"".join(pages)}</body></html>')
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "survey.html")
open(out, "w").write(html)
print(len(pages), "pages ->", out)
