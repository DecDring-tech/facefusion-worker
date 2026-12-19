"""Etsy images for product 40 from renders of the REAL .docx files: thumbnail (3 CVs side by side) and a what's-inside image.
Run after build_cv.js: python3 make_cv_images.py (also makes UK-CV-Templates-Pack.zip, the file that is sold)"""
import os, subprocess, tempfile, base64, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
SOFFICE = "/root/.claude/skills/synced/48cc2af2-5ee5-4080-b7ea-030a3a4242e1_ae0e3ab5-a2d4-4c5e-b7dd-878c1cf09441/docx/scripts/office/soffice.py"
import zipfile
ORDER = [f"{k}-{d}.docx" for d in ("Classic", "Modern", "Minimal") for k in ("CV", "Cover-Letter", "References")] + ["Quick-Guide.docx"]
with zipfile.ZipFile(os.path.join(HERE, "UK-CV-Templates-Pack.zip"), "w", zipfile.ZIP_DEFLATED) as z:  # fixed dates: same bytes every build
    for n in ORDER:
        zi = zipfile.ZipInfo(n, date_time=(2026, 12, 19, 0, 0, 0)); zi.compress_type = zipfile.ZIP_DEFLATED
        z.writestr(zi, open(os.path.join(HERE, "out", n), "rb").read())
print("made UK-CV-Templates-Pack.zip with", len(ORDER), "files")
tmp = tempfile.mkdtemp()
imgs = {}
for n in ["CV-Classic", "CV-Modern", "CV-Minimal", "Cover-Letter-Classic", "References-Classic"]:
    shutil.copy(os.path.join(HERE, "out", n + ".docx"), tmp)
    subprocess.run(["python3", SOFFICE, "--headless", "--convert-to", "pdf", n + ".docx"], cwd=tmp, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    subprocess.run(["pdftoppm", "-png", "-r", "110", "-f", "1", "-l", "1", "-singlefile", n + ".pdf", n], cwd=tmp, check=True)
    imgs[n] = base64.b64encode(open(os.path.join(tmp, n + ".png"), "rb").read()).decode()
CSS = """body{margin:0;width:1500px;height:1125px;background:#1f3864;font-family:Arial,Helvetica,sans-serif;color:#fff;overflow:hidden}
.p{position:absolute;background:#fff;box-shadow:0 14px 40px rgba(0,0,0,.45)} .p img{width:100%;display:block}
h1{position:absolute;left:70px;top:44px;margin:0;font-size:74px;line-height:1.05}
.sub{position:absolute;left:72px;top:140px;font-size:34px;color:#dbe4f3}
.b{position:absolute;left:72px;bottom:46px;background:#fff2cc;color:#1f3864;font-weight:bold;font-size:32px;padding:16px 26px;border-radius:12px}
.n{position:absolute;right:60px;bottom:56px;font-size:26px;color:#dbe4f3}"""
def shot(html, out):
    hp = os.path.join(tmp, "t.html"); open(hp, "w").write(html)
    js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();"
          "const p=await b.newPage({viewport:{width:1500,height:1125},deviceScaleFactor:2});"
          f"await p.goto('file://{hp}');await p.screenshot({{path:'{out}'}});await b.close()}})()")
    subprocess.run(["node", "-e", js], check=True)
    from PIL import Image  # keep under Etsy's 1 MB advice: 256-colour PNG looks the same for flat graphics + text
    Image.open(out).convert("RGB").quantize(256, method=Image.Quantize.MEDIANCUT).save(out, optimize=True)
    print("made", out, os.path.getsize(out) // 1024, "KB")
im = lambda n: f'<img src="data:image/png;base64,{imgs[n]}">'
thumb = f"""<html><head><style>{CSS}</style></head><body>
<h1>UK CV Templates</h1><div class="sub">3 designs · CV, cover letter and references · editable Word, A4</div>
<div class="p" style="left:60px;top:240px;width:440px">{im("CV-Classic")}</div>
<div class="p" style="left:530px;top:220px;width:440px">{im("CV-Modern")}</div>
<div class="p" style="left:1000px;top:240px;width:440px">{im("CV-Minimal")}</div>
<div class="b">.docx · UK spelling · no photo needed</div><div class="n">Example details shown (made up)</div></body></html>"""
shot(thumb, os.path.join(HERE, "etsy-thumbnail.png"))
rows = "".join(f'<div class="t"><div class="k">{a}</div><div class="d">{b}</div></div>' for a, b in [
    ("3 × CV", "Classic, Modern (side column) and Minimal"), ("3 × cover letter", "UK letter layout, matching each design"),
    ("3 × references page", "Two referees, matching each design"), ("Quick guide", "How to edit in Word or Google Docs, and UK CV conventions")])
inside = f"""<html><head><style>{CSS}
.t{{background:#fff;color:#1f3864;border-radius:14px;padding:22px 30px;margin:0 0 18px 0;display:flex}} .k{{font-weight:bold;font-size:36px;width:430px}} .d{{font-size:30px;color:#333}}
.w{{position:absolute;left:72px;top:230px;width:820px}}</style></head><body>
<h1>What's inside</h1><div class="sub">10 editable Word files (.docx), A4</div><div class="w">{rows}</div>
<div class="p" style="left:950px;top:250px;width:250px;transform:rotate(-3deg)">{im("Cover-Letter-Classic")}</div>
<div class="p" style="left:1190px;top:300px;width:250px;transform:rotate(3deg)">{im("References-Classic")}</div>
<div class="b">instant download · made for Microsoft Word</div></body></html>"""
shot(inside, os.path.join(HERE, "etsy-whats-inside.png"))
