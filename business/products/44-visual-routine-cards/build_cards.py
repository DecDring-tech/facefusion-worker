"""Build product 44: Visual Routine Cards (printable PDF, A4 + US Letter).
Chosen from sales evidence (business/DEMAND_EVIDENCE.md #4: narrow "ADHD morning routine cards" phrasing, 873 listings vs 71,558
for "ADHD planner"; FutureADHD 60,723 sales). Not UK-only, so it hedges the "UK-only shops sell little" risk.
Icons: Noto Color Emoji (Google), SIL Open Font License 1.1 (glyphs may be used in documents, including sold ones).
Run: python3 build_cards.py  -> Visual-Routine-Cards-A4.pdf, Visual-Routine-Cards-US-Letter.pdf (needs node + playwright)."""
import os, subprocess, html, json, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
# colour themes per routine
TH = {"morning": ("#FFE8A3", "#B7791F"), "after": ("#C9F2D0", "#2F855A"), "bed": ("#D6DCFF", "#434190"),
      "amorning": ("#FFE1CC", "#C05621"), "leave": ("#D3EEF7", "#2C7A7B"), "evening": ("#E9D8FD", "#6B46C1"),
      "blank": ("#EEEEEE", "#4A5568")}
BOARDS = [
    ("morning", "My morning", "For kids", [("⏰", "Wake up"), ("🚽", "Toilet / bathroom"), ("🧼", "Wash face and hands"), ("👕", "Get dressed"),
                                           ("🥣", "Breakfast"), ("🪥", "Brush teeth"), ("👟", "Shoes and coat on"), ("🎒", "School bag")]),
    ("after", "After school", "For kids", [("🧃", "Snack and drink"), ("🎒", "Unpack bag"), ("📒", "Homework"), ("📖", "Reading"),
                                           ("⚽", "Play or outside time"), ("🧸", "Tidy up toys"), ("🥄", "Help set the table"), ("🍝", "Dinner")]),
    ("bed", "My bedtime", "For kids", [("🛁", "Bath or wash"), ("🌙", "Pyjamas / PJs on"), ("🪥", "Brush teeth"), ("🚽", "Toilet / bathroom"),
                                       ("🎒", "Bag ready for tomorrow"), ("📚", "Story time"), ("🤗", "Goodnight hug"), ("😴", "Lights out, sleep")]),
    ("amorning", "Morning", "For adults", [("💧", "Drink a glass of water"), ("🚿", "Shower"), ("👕", "Get dressed"), ("☕", "Breakfast"),
                                           ("📅", "Check today's calendar"), ("📝", "Pick my top 3 tasks"), ("🧹", "10-minute tidy"), ("🔌", "Phone charged")]),
    ("leave", "Before I leave", "For adults", [("🔑", "Keys"), ("👛", "Wallet or purse"), ("📱", "Phone"), ("🎧", "Headphones"),
                                               ("🥪", "Lunch and water"), ("🌑", "Lights off"), ("🪟", "Windows shut"), ("🚪", "Door locked")]),
    ("evening", "Evening wind-down", "For adults", [("🧽", "Dishes done"), ("🧺", "Laundry on or away"), ("🚮", "Trash / bins out (if it's the night)"),
                                                    ("📅", "Look at tomorrow"), ("🔌", "Phone on charge"), ("📵", "Screens off"), ("📖", "Read or relax"), ("😴", "Bed")]),
]
KID_CARDS = [("⏰", "Wake up"), ("🚽", "Toilet / bathroom"), ("🧼", "Wash hands"), ("😊", "Wash face"), ("🪥", "Brush teeth"), ("🪮", "Brush hair"),
             ("👕", "Get dressed"), ("🧦", "Socks on"), ("👟", "Shoes on"), ("🧥", "Coat on"), ("🥣", "Breakfast"), ("💧", "Drink water"),
             ("🛌", "Make bed"), ("👓", "Glasses"), ("🧴", "Sunscreen"), ("💊", "Medicine or vitamins"), ("🍱", "Lunchbox"), ("🎒", "School bag"),
             ("🍎", "Snack"), ("🧃", "Drink"), ("📒", "Homework"), ("📖", "Reading"), ("🎹", "Practise music"), ("⚽", "Play outside"),
             ("📺", "Screen time"), ("🧩", "Quiet play"), ("🧸", "Tidy toys"), ("🧹", "Help clean up"), ("🥄", "Set the table"), ("🍝", "Dinner"),
             ("🍌", "Fruit"), ("🥛", "Milk"), ("🐕", "Feed the pet"), ("🪴", "Water the plants"), ("🧺", "Dirty clothes in basket"), ("🛁", "Bath"),
             ("🚿", "Shower"), ("🌙", "Pyjamas / PJs on"), ("👖", "Clothes out for tomorrow"), ("📚", "Story time"), ("🤗", "Hug"), ("🌑", "Lights out"),
             ("😴", "Sleep"), ("🧤", "Hat and gloves"), ("🌂", "Umbrella"), ("🚶", "Walk"), ("🎧", "Music"), ("🧘", "Calm breathing"),
             ("🎨", "Drawing"), ("🤸", "Move and stretch"), ("📞", "Call family"), ("🚗", "Car"), ("🚌", "Bus"), ("🏫", "School"),
             ("👋", "Say goodbye"), ("🛒", "Shopping"), ("🏊", "Swimming"), ("🦷", "Dentist"), ("💇", "Haircut"), ("⭐", "Well done!")]
ADULT_CARDS = [("💧", "Drink water"), ("☕", "Coffee or tea"), ("🥣", "Breakfast"), ("🛌", "Make bed"), ("🚿", "Shower"), ("🪥", "Brush teeth"),
               ("👕", "Get dressed"), ("💊", "Medicine or vitamins"), ("👓", "Glasses"), ("🔑", "Keys"), ("👛", "Wallet"), ("📱", "Phone"),
               ("🎒", "Pack bag"), ("🔌", "Charge phone"), ("📅", "Check calendar"), ("📝", "Top 3 tasks"), ("⏳", "Set a timer"), ("🧹", "10-minute tidy"),
               ("🧺", "Laundry"), ("🧽", "Dishes"), ("🚮", "Trash / bins out"), ("🥪", "Make lunch"), ("🥗", "Eat lunch"), ("🍳", "Cook dinner"),
               ("🛒", "Shopping list"), ("🧾", "Pay bills"), ("💬", "Reply to messages"), ("📞", "Call someone"), ("🏃", "Exercise"), ("🚶", "Walk"),
               ("🧘", "Stretch"), ("🪴", "Water the plants"), ("📓", "Journal"), ("📵", "Screens off"), ("📖", "Read"), ("😴", "Bed")]
NK, NA = 60, 36   # card counts; text and images use these
PG_KIDS = 9; PG_ADULT = PG_KIDS + NK // 12; PG_BLANK = PG_ADULT + NA // 12; PG_WEEK = PG_BLANK + 1; PG_FT = PG_WEEK + 1
WEEK = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

CSS = """
*{box-sizing:border-box} body{margin:0;font-family:'DejaVu Sans',Arial,sans-serif;color:#2D3748}
.page{width:100%;height:100vh;padding:12mm 12mm 10mm;page-break-after:always;position:relative;overflow:hidden}
.page:last-child{page-break-after:auto}
h1{margin:0 0 2mm;font-size:30pt} h2{margin:0 0 4mm;font-size:13pt;font-weight:normal;color:#4A5568}
.e{font-family:'Noto Color Emoji'}
.board{border-radius:6mm;padding:7mm 8mm;height:calc(100% - 4mm)}
.row{display:flex;align-items:center;background:#fff;border-radius:4mm;margin:0 0 3.2mm;height:calc((100vh - 92mm) / 8);padding:0 5mm;border:0.6mm solid rgba(0,0,0,.12)}
.row .n{width:9mm;font-size:16pt;font-weight:bold;color:#718096}
.row .e{font-size:30pt;width:20mm;text-align:center}
.row .t{flex:1;font-size:18pt;padding-left:4mm}
.row .box{width:15mm;height:15mm;border:0.8mm solid #4A5568;border-radius:2.5mm;background:#fff}
.row.blank .t{border-bottom:0.4mm dashed #A0AEC0;height:10mm;margin-right:6mm}
.grid{display:grid;grid-template-columns:repeat(3,1fr);grid-auto-rows:1fr;gap:0;height:calc(100% - 12mm);border-left:0.3mm dashed #A0AEC0;border-top:0.3mm dashed #A0AEC0}
.card{border-right:0.3mm dashed #A0AEC0;border-bottom:0.3mm dashed #A0AEC0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:3mm}
.card .e{font-size:44pt;line-height:1.1} .card .t{font-size:15pt;margin-top:3mm;font-weight:bold}
.card .w{width:80%;border-bottom:0.4mm dashed #A0AEC0;height:12mm;margin-top:4mm}
.small{font-size:9pt;color:#718096}
.how p,.how li{font-size:13.5pt;line-height:1.5;margin:0 0 3mm}
table.week{width:100%;border-collapse:collapse;margin-top:4mm;table-layout:fixed} table.week td,table.week th{border:0.4mm solid #A0AEC0;height:20mm;text-align:center;font-size:13pt}
table.week th.l{width:37%} table.week td.l{text-align:left;padding-left:3mm}
.ft{display:flex;gap:8mm;height:118mm;margin-top:5mm} .ft div{flex:1;border:0.8mm solid #4A5568;border-radius:6mm;padding:5mm;font-size:30pt;font-weight:bold;text-align:center}
.foot{position:absolute;bottom:5mm;left:12mm;right:12mm;font-size:8pt;color:#A0AEC0;text-align:right}
"""


def esc(s):
    return html.escape(s)


def board(key, title, who, steps, blank=False):
    bg, fg = TH[key]
    rows = ""
    for i in range(8):
        if blank:
            rows += f'<div class="row blank"><span class="n">{i + 1}</span><span class="t"></span><span class="box"></span></div>'
        else:
            e, t = steps[i]
            rows += f'<div class="row"><span class="n">{i + 1}</span><span class="e">{e}</span><span class="t">{esc(t)}</span><span class="box"></span></div>'
    return (f'<div class="page"><div class="board" style="background:{bg}"><h1 style="color:{fg}">{esc(title)}</h1>'
            f'<h2>{esc(who)} · tick each box when it\'s done</h2>{rows}</div></div>')


def cards(title, items, blank=False):
    out = ""
    for k in range(0, len(items), 12):
        cells = ""
        for e, t in items[k:k + 12]:
            if blank:
                cells += '<div class="card"><div class="w"></div><div class="w"></div></div>'
            else:
                cells += f'<div class="card"><div class="e">{e}</div><div class="t">{esc(t)}</div></div>'
        out += (f'<div class="page"><h2 style="margin-bottom:3mm"><b>{esc(title)}</b> · cut along the dashed lines '
                f'(page {k // 12 + 1} of {(len(items) + 11) // 12})</h2><div class="grid">{cells}</div></div>')
    return out


def how():
    return f"""<div class="page how"><h1 style="color:#2C7A7B">Visual Routine Cards</h1>
<h2>Picture routines for kids and adults: 6 ready-made boards, a blank board, 96 cut-out cards, blank cards, a weekly chart and a First / Then board</h2>
<p><b>How to use</b></p>
<ol>
<li>Print the pages you want. They print at actual size on A4 or US Letter (choose the matching file; set "Actual size" or 100%, not "Fit").</li>
<li><b>Ready-made boards</b> (pages 2–7): pin one up where the routine happens. Tick each box as a step is done.
Laminate it, or put it in a plastic sleeve, and use a dry-wipe pen so you can wipe it clean and use it again.</li>
<li><b>Your own routine</b>: use the blank board (page 8), or cut out the cards (pages {PG_KIDS}–{PG_BLANK - 1}) and stick them in order on a door, fridge or card
with reusable adhesive or hook-and-loop dots. Move each card to a "Done" spot when it's finished.</li>
<li><b>Blank cards</b> (page {PG_BLANK}): draw or write your own steps.</li>
<li><b>Weekly chart</b> (page {PG_WEEK}): write up to 8 steps on the left and tick or add a sticker each day.</li>
<li><b>First / Then</b> (page {PG_FT}): put a task card under "First" and something to look forward to under "Then".</li>
</ol>
<p><b>Tips</b>: start with 4–6 steps and add more once they're easy. Keep the board at eye level. Say the steps out loud together the first few times.</p>
<p class="small"><b>Please note:</b> these are simple printable picture cards for building routines. They're not a medical product, treatment or
therapy, and they aren't a substitute for advice from a doctor, teacher or specialist. If you have concerns about a child's or your own
attention, behaviour or development, talk to a doctor or health professional.</p>
<p class="small">For personal and classroom use. Please don't resell or share the files. Made with the help of AI tools and checked by hand.
Icons: Noto Color Emoji © Google, used under the SIL Open Font License 1.1.</p>
</div>"""


def week():
    head = "".join(f"<th>{d}</th>" for d in WEEK)
    rows = "".join('<tr><td class="l"></td>' + "<td></td>" * 7 + "</tr>" for _ in range(8))
    return (f'<div class="page"><h1 style="color:#2F855A">My week</h1><h2>Write a step on the left. Tick it or add a sticker each day.</h2>'
            f'<table class="week"><tr><th class="l">Step</th>{head}</tr>{rows}</table></div>')


def firstthen():
    return ('<div class="page"><h1 style="color:#434190">First / Then</h1><h2>Put a task card under First and something to look forward to under Then.</h2>'
            '<div class="ft"><div style="background:#FFF5E1">First</div><div style="background:#E6FFFA">Then</div></div>'
            '<div class="ft" style="height:85mm"><div style="background:#F7FAFC;font-size:22pt">To do</div><div style="background:#F0FFF4;font-size:22pt">Done ✓</div></div></div>')


def build_html():
    parts = [how()] + [board(*b) for b in BOARDS] + [board("blank", "My routine", "Write your own steps", [], blank=True)]
    parts += [cards("Cards for kids", KID_CARDS), cards("Cards for adults", ADULT_CARDS), cards("Blank cards", [("", "")] * 12, blank=True)]
    parts += [week(), firstthen()]
    return f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{''.join(parts)}</body></html>"


def main():
    assert len(KID_CARDS) == NK == 60 and len(ADULT_CARDS) == NA == 36, "card counts changed: update '96 cut-out cards' in the text and images"
    assert len({e for e, _ in KID_CARDS}) == NK and len({e for e, _ in ADULT_CARDS}) == NA, "duplicate icon"
    h = build_html()
    with tempfile.TemporaryDirectory() as td:
        hp = os.path.join(td, "cards.html"); open(hp, "w", encoding="utf-8").write(h)
        jobs = [("A4", "Visual-Routine-Cards-A4.pdf"), ("Letter", "Visual-Routine-Cards-US-Letter.pdf")]
        js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();"
              f"await p.goto('file://{hp}');await p.waitForTimeout(500);"
              + "".join(f"await p.pdf({{path:{json.dumps(os.path.join(HERE, out))},format:'{fmt}',printBackground:true,margin:{{top:'0',bottom:'0',left:'0',right:'0'}}}});"
                        for fmt, out in jobs)
              + "await b.close();})()")
        subprocess.run(["node", "-e", js], check=True)
    for _, out in jobs:
        print("made", out)


if __name__ == "__main__":
    main()


def previews():
    """etsy-preview-1..3.png (3000 x 2250): three real pages side by side, rendered from the A4 PDF."""
    from PIL import Image, ImageDraw, ImageFont
    pdf = os.path.join(HERE, "Visual-Routine-Cards-A4.pdf")
    FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    shots = [([2, 3, 4], "Ready-made routines for kids", "Morning, after school and bedtime: tick each step"),
             ([5, 6, 7], "Ready-made routines for adults", "Morning, before I leave, and evening wind-down"),
             ([PG_KIDS, PG_ADULT, PG_FT], "96 cut-out cards, plus blanks", "Build your own routine, a weekly chart and a First / Then board")]
    with tempfile.TemporaryDirectory() as td:
        for k, (pages, title, sub) in enumerate(shots, 1):
            im = Image.new("RGB", (3000, 2250), (31, 56, 100)); d = ImageDraw.Draw(im)
            d.text((120, 70), title, font=ImageFont.truetype(FB, 120), fill=(255, 255, 255))
            d.text((120, 230), sub, font=ImageFont.truetype(FR, 64), fill=(210, 220, 235))
            for j, pg in enumerate(pages):
                base = os.path.join(td, f"p{pg}")
                subprocess.run(["pdftoppm", "-png", "-r", "110", "-f", str(pg), "-l", str(pg), "-singlefile", pdf, base], check=True)
                p = Image.open(base + ".png").convert("RGB")
                w = 860; h = int(p.height * w / p.width); p = p.resize((w, h))
                x = 120 + j * (w + 60); y = 400; im.paste(p, (x, y)); d.rectangle([x, y, x + w - 1, y + h - 1], outline=(255, 255, 255), width=4)
            out = os.path.join(HERE, f"etsy-preview-{k}.png")
            im.quantize(colors=256, method=Image.Quantize.MEDIANCUT).save(out, optimize=True)
            print("made", out, os.path.getsize(out) // 1024, "KB")


if __name__ == "__main__" and os.environ.get("PREVIEWS"):
    previews()
