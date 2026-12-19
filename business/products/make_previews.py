"""Make extra Etsy preview images (3000 x 2250) from renders of the REAL product files: one image per key tab,
with a short caption above it. Saved as etsy-preview-1.png, -2.png ... in the product folder (listing images 3+).
Usage: python make_previews.py [prefix ...]   e.g. python make_previews.py 41 42
Needs LibreOffice (via the docx skill's soffice wrapper), pdftoppm, pdftotext, node + playwright, Pillow.
Each page is found by text that appears on that tab's first printed page, so the image is always the real tab."""
import os, sys, subprocess, base64, shutil, tempfile, glob

HERE = os.path.dirname(os.path.abspath(__file__))
SOFFICE = "/root/.claude/skills/synced/48cc2af2-5ee5-4080-b7ea-030a3a4242e1_ae0e3ab5-a2d4-4c5e-b7dd-878c1cf09441/docx/scripts/office/soffice.py"

# folder, file, [(text on the tab's first page, caption, sub-caption)]
JOBS = [
    ("39-uk-budget-planner", "UK-Budget-Planner.xlsx", [
        ("Money in & out", "Log money in and out", "1,500 lines, a category drop-down and filters"),
        ("Plan: your categories", "Plan every month", "60 categories; any month can be different"),
        ("Savings goals", "Savings goals", "How much a month to reach each goal by its date")]),
    ("41-uk-wedding-planner", "UK-Wedding-Planner.xlsx", [
        ("Final price empty = the estimate is used", "Budget and payments", "Estimate, final price, paid, next payment due"),
        ("Invited to: Day (ceremony", "Guest list and RSVPs", "Day or evening, RSVP, meal, dietary needs, table"),
        ("'Do by' is counted back from the wedding date", "Checklist from your date", "31 jobs counted back from the day; add your own")]),
    ("42-uk-debt-payoff-planner", "UK-Debt-Payoff-Planner.xlsx", [
        ("Monthly amount for debts", "Your debts", "Up to 10: what you owe, APR and minimum"),
        ("Smallest starting balance first", "Month by month", "What you pay on each debt and what's left")]),
    ("43-uk-side-income-tracker", "UK-Side-Income-Tracker.xlsx", [
        ("Amount received = what the buyer", "Log every sale", "Own unwanted items kept apart from trading sales"),
        ("Costs for your trading that", "Other selling costs", "Packaging, materials and other costs by tax year")]),
    ("37-mtd-income-tax-checker", "MTD-Income-Tax-Checker-Deadlines.xlsx", [
        ("Income: does Making Tax Digital", "Do you need it, and from when?", "The £50k / £30k / £20k tests, tax year by tax year"),
        ("Deadlines: quarterly updates", "Every deadline in one place", "Quarterly updates and tax returns, with late flags")]),
]

TPL = """<!DOCTYPE html><html><head><meta charset="utf-8"><style>
body{margin:0;width:1500px;height:1125px;font-family:Arial,Helvetica,sans-serif;background:#1F3864;overflow:hidden;position:relative}
.t{color:#fff;padding:46px 70px 0}
h1{font-size:56px;margin:0 0 10px}
p{font-size:30px;margin:0;color:#cfd8ea}
.r{position:absolute;top:210px;left:70px;right:70px;bottom:60px;display:flex;align-items:flex-start;justify-content:center}
.r img{max-width:100%;max-height:100%;padding:10px;background:#fff;box-shadow:0 20px 50px rgba(0,0,0,.45);border-radius:6px}
.ex{position:absolute;bottom:16px;right:70px;color:#cfd8ea;font-size:20px}
</style></head><body><div class="t"><h1>__T__</h1><p>__S__</p></div>
<div class="r"><img src="data:image/png;base64,__IMG__"></div><div class="ex">Example data shown</div></body></html>"""


# CV pack: one image per design, CV and cover letter side by side (page 1 of each, rendered from the real .docx)
DOCX_JOBS = [
    ("40-uk-cv-templates", [
        (["out/CV-Classic.docx", "out/Cover-Letter-Classic.docx"], "Classic design", "CV and matching cover letter · Arial · A4"),
        (["out/CV-Modern.docx", "out/Cover-Letter-Modern.docx"], "Modern design", "Two-column CV and matching cover letter · Calibri · A4"),
        (["out/CV-Minimal.docx", "out/Cover-Letter-Minimal.docx"], "Minimal design", "CV and matching cover letter · Georgia · A4")]),
]


def docx_previews(prefixes, tmp):
    from PIL import Image
    for folder, shots in DOCX_JOBS:
        if prefixes and not any(folder.startswith(p) for p in prefixes):
            continue
        work = os.path.join(tmp, folder); os.makedirs(work, exist_ok=True)
        for old in glob.glob(os.path.join(HERE, folder, "etsy-preview-*.png")):
            os.remove(old)
        for k, (files, cap, sub) in enumerate(shots, 1):
            pages = []
            for f in files:
                shutil.copy(os.path.join(HERE, folder, f), work)
                name = os.path.basename(f)
                subprocess.run(["python3", SOFFICE, "--headless", "--convert-to", "pdf", name], cwd=work,
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                stem = os.path.join(work, os.path.splitext(name)[0])
                subprocess.run(["pdftoppm", "-png", "-r", "110", "-f", "1", "-l", "1", "-singlefile", stem + ".pdf", stem], check=True)
                pages.append(Image.open(stem + ".png").convert("RGB"))
            h = 835; gap = 30
            pages = [im.resize((int(im.width * h / im.height), h), Image.LANCZOS) for im in pages]
            sheet = Image.new("RGB", (sum(im.width for im in pages) + gap * (len(pages) - 1), h), (31, 56, 100))
            x = 0
            for im in pages:
                sheet.paste(im, (x, 0)); x += im.width + gap
            base = os.path.join(work, f"d{k}")
            sheet.save(base + ".png")
            img = base64.b64encode(open(base + ".png", "rb").read()).decode()
            html = TPL.replace("__T__", cap).replace("__S__", sub).replace("__IMG__", img).replace("Example data shown", "Example details shown")
            html = html.replace("</style>", ".r img{padding:0;background:none;border-radius:0}</style>")
            hp = base + ".html"; open(hp, "w").write(html)
            out = os.path.join(HERE, folder, f"etsy-preview-{k}.png")
            js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();"
                  "const p=await b.newPage({viewport:{width:1500,height:1125},deviceScaleFactor:2});"
                  f"await p.goto('file://{hp}');await p.screenshot({{path:'{out}'}});await b.close()}})()")
            subprocess.run(["node", "-e", js], check=True)
            q = Image.open(out).convert("RGB").quantize(colors=256, method=Image.Quantize.MEDIANCUT)
            q.save(out, optimize=True)
            print("made", out, os.path.getsize(out) // 1024, "KB")


def find_page(pdf, text, work):
    n = int([l.split()[-1] for l in subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout.splitlines()
             if l.startswith("Pages:")][0])
    for pg in range(1, n + 1):
        t = subprocess.run(["pdftotext", "-f", str(pg), "-l", str(pg), "-layout", pdf, "-"], capture_output=True, text=True).stdout
        top = [l.strip() for l in t.replace("\u2019", "'").splitlines() if l.strip()][:3]   # the tab's own heading lines
        if any(l.startswith(text) for l in top):
            return pg
    raise SystemExit(f"text not found in {pdf}: {text!r}")


def main(prefixes):
    from PIL import Image, ImageOps
    tmp = tempfile.mkdtemp()
    docx_previews(prefixes, tmp)
    for folder, fname, shots in JOBS:
        if prefixes and not any(folder.startswith(p) for p in prefixes):
            continue
        work = os.path.join(tmp, folder); os.makedirs(work)
        shutil.copy(os.path.join(HERE, folder, fname), work)
        subprocess.run(["python3", SOFFICE, "--headless", "--convert-to", "pdf", fname], cwd=work,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        pdf = os.path.join(work, os.path.splitext(fname)[0] + ".pdf")
        for old in glob.glob(os.path.join(HERE, folder, "etsy-preview-*.png")):
            os.remove(old)
        for k, (text, cap, sub) in enumerate(shots, 1):
            pg = find_page(pdf, text, work)
            base = os.path.join(work, f"p{k}")
            subprocess.run(["pdftoppm", "-png", "-r", "130", "-f", str(pg), "-l", str(pg), "-singlefile", pdf, base], check=True)
            im = Image.open(base + ".png").convert("RGB")
            box = ImageOps.invert(im.convert("L")).point(lambda v: 255 if v > 12 else 0).getbbox()
            if box:
                pad = 30
                im = im.crop((max(0, box[0] - pad), max(0, box[1] - pad), min(im.width, box[2] + pad), min(im.height, box[3] + pad)))
            # long tabs: keep the top part, at the frame's shape (1360 x 855), so the text stays readable
            want_h = int(im.width * 855 / 1360)
            if im.height > want_h:
                im = im.crop((0, 0, im.width, want_h))
            sc = min(1340 / im.width, 835 / im.height)   # fill the frame (CSS only shrinks)
            if sc > 1:
                im = im.resize((int(im.width * sc), int(im.height * sc)), Image.LANCZOS)
            im.save(base + ".png")
            img = base64.b64encode(open(base + ".png", "rb").read()).decode()
            html = TPL.replace("__T__", cap).replace("__S__", sub).replace("__IMG__", img)
            hp = base + ".html"; open(hp, "w").write(html)
            out = os.path.join(HERE, folder, f"etsy-preview-{k}.png")
            js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();"
                  "const p=await b.newPage({viewport:{width:1500,height:1125},deviceScaleFactor:2});"
                  f"await p.goto('file://{hp}');await p.screenshot({{path:'{out}'}});await b.close()}})()")
            subprocess.run(["node", "-e", js], check=True)
            q = Image.open(out).convert("RGB").quantize(colors=256, method=Image.Quantize.MEDIANCUT)
            q.save(out, optimize=True)
            print("made", out, f"(page {pg})", os.path.getsize(out) // 1024, "KB")


if __name__ == "__main__":
    main(sys.argv[1:])
