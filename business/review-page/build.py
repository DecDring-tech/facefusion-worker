"""Builds the one-page review of the wave-1 listings (index.html + small JPEGs) from etsy_lister/plan.json."""
import json, html, pathlib
from PIL import Image
HERE = pathlib.Path(__file__).parent; REPO = HERE.parent.parent
ORDER = [("43", "Day 1"), ("37", "Day 1"), ("39", "Day 2"), ("42", "Day 3"), ("41", "Day 4"), ("40", "Day 5")]
items = {i["id"]: i for i in json.load(open(HERE.parent / "etsy_lister/plan.json"))["items"]}
e = html.escape
cards = []
for pid, day in ORDER:
    it = items[pid]; imgs = []
    for n, src in enumerate(it["images"][:2]):
        out = HERE / "img" / f"{pid}-{n}.jpg"
        im = Image.open(REPO / src).convert("RGB"); im.thumbnail((1000, 1000)); im.save(out, quality=80)
        imgs.append(f"img/{out.name}")
    desc = "".join(f"<p>{e(p)}</p>" for p in it["description"].split("\n\n") if p.strip())
    tags = "".join(f"<li>{e(t)}</li>" for t in it["tags"])
    files = ", ".join(e(pathlib.Path(f).name) for f in it["files"])
    cards.append(f"""<article><img src="{imgs[0]}" alt="Listing photo for {e(it['title'][:60])}">
<div class="meta"><span class="day">{day}</span><span class="price">£{it['price_gbp']:.0f}</span></div>
<h3>{e(it['title'])}</h3><p class="chk">{e('; '.join(x.strip() for x in it['readme_status'].lstrip('✅ ').split(';') if not x.strip().startswith('needs')))}</p>
<details><summary>Full listing text, tags and second photo</summary><img src="{imgs[1]}" alt="What's inside">
<p class="file">Download file: {files}</p>{desc}<ul class="tags">{tags}</ul></details></article>""")
page = open(HERE / "template.html").read().replace("<!--CARDS-->", "\n".join(cards))
open(HERE / "index.html", "w").write(page)
print("ok", len(cards))
