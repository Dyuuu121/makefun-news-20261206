from PIL import Image, ImageDraw, ImageFont
import os
W,H=1024,640
img=Image.new("RGB",(W,H),(18,22,38)); d=ImageDraw.Draw(img)
def font(s):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf","/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        if os.path.exists(p): return ImageFont.truetype(p,s)
    return ImageFont.load_default()
d.rectangle([0,0,W,110],fill=(200,40,50))
d.text((40,25),"6 DECEMBER 2026",font=font(44),fill="white")
d.text((40,75),"World news in one image",font=font(24),fill=(255,220,220))
items=[("HORMUZ","US F-16 down near Strait of Hormuz;\npilot rescued by drone boat"),("PAKISTAN","Militants attack Reko Diq mine;\neight workers killed"),("CHINA","Truck fire in Fujian highway tunnel\nkills 26"),("GAMBIA","Voters choose president with\nmarbles; results due Sunday"),("USA","Payrolls fall 6,000 in November"),("CULTURE","Henna joins UNESCO intangible\nheritage list")]
y=135
for k,v in items:
    d.rectangle([40,y,210,y+62],fill=(40,55,95)); d.text((55,y+18),k,font=font(22),fill=(140,200,255))
    d.multiline_text((235,y+5),v,font=font(26),fill="white",spacing=4); y+=78
os.makedirs("/output",exist_ok=True); img.save("/output/entry.png"); img.save("entry.png")
