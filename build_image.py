from PIL import Image, ImageDraw, ImageFont
import math, textwrap

W=H=1024
img=Image.new('RGB',(W,H),(246,241,231))
d=ImageDraw.Draw(img)
SERIF='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
SERIF_R='/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf'
SANS='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
SANS_R='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def F(p,s): return ImageFont.truetype(p,s)
INK=(22,22,22); RED=(165,32,32); GOLD=(176,132,52); NAVY=(24,42,66); GREY=(90,86,78)

def wrap(text,font,maxw):
    words=text.split(); lines=[]; cur=''
    for w in words:
        t=(cur+' '+w).strip()
        if d.textlength(t,font=font)<=maxw: cur=t
        else: lines.append(cur); cur=w
    if cur: lines.append(cur)
    return lines
def text(x,y,s,font,fill=INK,maxw=None,lh=None,align='left'):
    lines=wrap(s,font,maxw) if maxw else s.split('\n')
    lh=lh or int(font.size*1.18)
    for ln in lines:
        xx=x
        if align=='center': xx=x+(maxw-d.textlength(ln,font=font))/2
        d.text((xx,y),ln,font=font,fill=fill); y+=lh
    return y

# masthead
d.rectangle([0,0,W,14],fill=RED)
text(48,30,'SATURDAY · 5 DECEMBER 2026',F(SANS,21),RED)
text(48,58,'THE WORLD IN ONE PAGE',F(SERIF,54),INK)
d.line([48,132,976,132],fill=INK,width=3)
text(48,142,'War spreads, markets slide — and, far from Earth, a spacecraft touches an asteroid.',F(SERIF_R,23),GREY,maxw=928)

# main panel: Hormuz / Middle East
d.rectangle([48,196,604,520],fill=NAVY)
# sea + strait
for i in range(7):
    y=430+i*12
    pts=[(48+x, y+6*math.sin((x+i*30)/45)) for x in range(0,557,16)]
    d.line(pts,fill=(90,140,180),width=2)
# land masses
d.polygon([(48,196),(300,196),(380,300),(250,390),(48,430)],fill=(196,164,110))
d.polygon([(604,250),(604,520),(470,520),(430,380),(520,300)],fill=(172,140,92))
# jet silhouette (simple)
cx,cy=495,372
d.polygon([(cx+95,cy),(cx+20,cy-14),(cx-45,cy-58),(cx-30,cy-10),(cx-85,cy-28),(cx-70,cy+2),(cx-88,cy+34),(cx-28,cy+16),(cx-42,cy+62),(cx+18,cy+15)],fill=(240,240,235))
d.line([(cx-85,cy+5),(cx-190,cy+45)],fill=(255,180,80),width=5)
d.ellipse([cx-205,cy+38,cx-180,cy+62],fill=(255,120,40))
text(72,214,'MIDDLE EAST',F(SANS,19),(255,205,120))
text(72,240,'ESCALATION\nAT HORMUZ',F(SERIF,40),(255,255,255),lh=50)
text(72,452,'A U.S. F-16 crashes near the strait; the pilot is rescued.\nSaudi Arabia vows a response to Houthi attacks.',F(SANS_R,19),(235,238,242),lh=25)

# right column top: Kyiv
d.rectangle([628,196,976,356],fill=(255,252,246),outline=INK,width=2)
text(652,214,'UKRAINE',F(SANS,17),RED)
text(652,238,'KYIV UNDER FIRE',F(SERIF,27),INK)
text(652,282,'Deadly Russian strikes hit the capital again as the war grinds on and diplomacy stalls.',F(SANS_R,19),GREY,maxw=300,lh=25)
for i,(x,y) in enumerate([]):
    d.ellipse([x,y,x+26,y+26],outline=RED,width=3)

# right column: Fujian
d.rectangle([628,372,976,520],fill=(40,34,30))
text(652,388,'CHINA',F(SANS,17),(255,180,90))
text(652,412,'TUNNEL FIRE\nKILLS 26',F(SERIF,32),(255,255,255),lh=40)
text(652,490,'Truck blaze in a Fujian tunnel.',F(SANS_R,18),(225,218,205),maxw=300)

# bottom row three panels
panels=[
 ('PAKISTAN','30 HOSTAGES\nAT MINE','Separatists seize workers at the Reko Diq copper-gold site.',RED),
 ('SPACE + HEALTH','A TOUCH OF\nHOPE','China\u2019s Tianwen-2 samples an asteroid; a $40-a-year HIV prevention shot reaches Zambia.',(28,110,86)),
 ('MARKETS','STOCKS\nSLIDE','S&P 500 \u22121.5% · Nasdaq \u22122.4%\nAI shares lead the fall.',NAVY),
]
x=48
for kicker,head,body,color in panels:
    d.rectangle([x,544,x+296,800],fill=(255,252,246),outline=INK,width=2)
    d.rectangle([x,544,x+296,556],fill=color)
    text(x+22,572,kicker,F(SANS,16),color)
    text(x+22,598,head,F(SERIF,30),INK,lh=36)
    text(x+22,682,body,F(SANS_R,18),GREY,maxw=252,lh=24)
    x+=316

# footer strip: people
d.rectangle([48,824,976,976],fill=INK)
text(72,844,'THE DAY IN PEOPLE',F(SANS,17),GOLD)
text(72,872,'Buffett buried at 96',F(SERIF,30),(255,255,255))
text(72,912,'The investor who gave away billions is laid to rest in Omaha.',F(SANS_R,18),(210,210,205),maxw=420,lh=24)
d.line([540,848,540,952],fill=GOLD,width=2)
text(568,872,'Lagarde to chair WEF',F(SERIF,30),(255,255,255))
text(568,912,'Europe\u2019s central banker takes the Davos gavel.',F(SANS_R,18),(210,210,205),maxw=380,lh=24)

img.save('entry.png',optimize=True)
print('saved')
