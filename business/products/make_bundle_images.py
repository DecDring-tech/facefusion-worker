"""Bundle thumbnails (3000 x 2250) made from the REAL thumbnails of the products in each bundle.
Usage: python3 make_bundle_images.py  -> bundles/B1-thumbnail.png ... B6-...  (run make_thumbs.py first)."""
import os
from PIL import Image, ImageDraw, ImageFont
HERE=os.path.dirname(os.path.abspath(__file__))
W,H=3000,2250; NAVY=(31,56,100); CREAM=(255,242,204); WHITE=(255,255,255)
FB="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; FR="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BUNDLES=[("B1","Roofing Business Bundle",["01","02","05","07","08"],"5 products · spreadsheets, forms & PDF · UK"),
("B2","Self-Employed Trades Admin Bundle",["03","09","13","14","15"],"5 spreadsheets · UK"),
("B3","Get Paid & Win Work Bundle",["05","17","19","20","21"],"5 spreadsheets · UK"),
("B4","Roofer Site & Yard Bundle",["22","23","24","25","26"],"5 spreadsheets · UK"),
           ("B5","Win It, Book It, Bill It Bundle",["21","07","28","27","20"],"5 spreadsheets · UK"),
           ("B6","Sole Trader & Small Team Bundle",["29","09","10","17","30"],"4 spreadsheets + 1 printable · UK"),
           ("B7","Trades Costs Bundle",["31","32","33","13","14"],"5 spreadsheets · UK"),
           ("B8","UK Money Planner Bundle",["39","42","43"],"3 spreadsheets in £ · budget, debt, side income · UK")]
def folder(pid): return [d for d in os.listdir(HERE) if d.startswith(pid+"-")][0]
def main():
    for bid,title,ids,sub in BUNDLES:
        im=Image.new("RGB",(W,H),NAVY); d=ImageDraw.Draw(im)
        d.text((120,90),title,font=ImageFont.truetype(FB,130),fill=WHITE)
        d.text((120,260),sub,font=ImageFont.truetype(FR,72),fill=(210,220,235))
        # 3 on top row, 2 centred below
        tw,th=880,660; gap=60; top=420
        pos=[(120+i*(tw+gap),top) for i in range(3)]+[(120+(tw+gap)//2+i*(tw+gap),top+th+gap) for i in range(2)]
        if len(ids)==3: pos=[(120+i*(tw+gap),top+(th+gap)//2) for i in range(3)]
        for (x,y),pid in zip(pos,ids):
            t=Image.open(os.path.join(HERE,folder(pid),"etsy-thumbnail.png")).convert("RGB").resize((tw,th))
            im.paste(t,(x,y)); d.rectangle([x,y,x+tw-1,y+th-1],outline=WHITE,width=4)
        d.rounded_rectangle([120,H-170,1900,H-70],radius=24,fill=CREAM)
        d.text((160,H-152),"Instant download · all files in one .zip",font=ImageFont.truetype(FB,52),fill=NAVY)
        out=os.path.join(HERE,"bundles",f"{bid}-thumbnail.png"); im.save(out,optimize=True); print("made",out,os.path.getsize(out)//1024,"KB")
if __name__=="__main__": main()
