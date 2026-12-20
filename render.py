#!/usr/bin/env python3
"""Render art.png: Santa's reindeer caught napping in the sleigh (wordless gag)."""
import math, random
from PIL import Image, ImageDraw, ImageFilter

random.seed(20261220)
S = 2
W = 1024
img = Image.new("RGB", (W*S, W*S), (10, 18, 52))
d = ImageDraw.Draw(img, "RGBA")

def sc(v): return v*S
def box(x0,y0,x1,y1): return [sc(x0),sc(y0),sc(x1),sc(y1)]
def ell(x0,y0,x1,y1,**k): d.ellipse(box(x0,y0,x1,y1),**k)
def rrect(x0,y0,x1,y1,r,**k): d.rounded_rectangle(box(x0,y0,x1,y1),radius=sc(r),**k)
def line(pts,**k):
    k.setdefault("joint","curve")
    d.line([(sc(x),sc(y)) for x,y in pts],**k)
def poly(pts,**k): d.polygon([(sc(x),sc(y)) for x,y in pts],**k)
def arc(x0,y0,x1,y1,a0,a1,**k): d.arc(box(x0,y0,x1,y1),a0,a1,**k)
def pieslice(x0,y0,x1,y1,a0,a1,**k): d.pieslice(box(x0,y0,x1,y1),a0,a1,**k)

OUT=(38,22,28,255)
def ol(w=5): return dict(outline=OUT,width=sc(w))

# ---------- sky gradient ----------
for y in range(W):
    t=y/W
    r=int(8+30*t); g=int(16+52*t); b=int(58+70*t)
    d.line([(0,sc(y)),(sc(W),sc(y))],fill=(r,g,b,255),width=sc(1)+1)
# aurora ribbons
for i,(col,off,amp) in enumerate([((70,255,190,42),90,34),((90,200,255,36),150,44),((190,120,255,30),60,26)]):
    pts=[(x, off+amp*math.sin(x/150+i*1.7)+x*0.05) for x in range(-20,1060,20)]
    pts2=[(x, off+70+amp*math.sin(x/150+i*1.7+0.4)+x*0.05) for x in range(1060,-20,-20)]
    poly(pts+pts2,fill=col)
# stars
for _ in range(520):
    x,y=random.uniform(0,W),random.uniform(0,560)
    r=random.uniform(0.8,2.6); a=random.randint(90,255)
    ell(x-r,y-r,x+r,y+r,fill=(255,250,220,a))
    if random.random()<0.08:
        line([(x-7,y),(x+7,y)],fill=(255,250,220,140),width=sc(1))
        line([(x,y-7),(x,y+7)],fill=(255,250,220,140),width=sc(1))
# moon + glow
for r,a in [(150,28),(122,40),(104,55)]:
    ell(812-r,58-r+40,812+r,58+r+40,fill=(255,240,190,a))
ell(738,24,886,172,fill=(255,244,196,255),**ol(4))
for (x,y,r) in [(782,72,17),(832,112,12),(800,132,9),(850,58,8)]:
    ell(x-r,y-r,x+r,y+r,fill=(232,214,160,255))
# sleepy moon face (closed eye + smile) echoes the gag
arc(768,66,806,96,15,165,fill=(150,120,70,255),width=sc(4))
arc(792,104,838,140,15,150,fill=(150,120,70,255),width=sc(4))

# ---------- distant rooftops / clock tower ----------
def pine(x,y,h,col=(18,74,66,255)):
    poly([(x,y-h),(x-h*0.30,y),(x+h*0.30,y)],fill=col)
    poly([(x,y-h*0.78),(x-h*0.36,y-h*0.28),(x+h*0.36,y-h*0.28)],fill=col)
    poly([(x,y-h),(x-h*0.16,y-h*0.72),(x+h*0.16,y-h*0.72)],fill=(235,246,255,220))
for x,h in [(30,150),(86,110),(952,170),(1002,120),(660,96)]:
    pine(x,640,h)
# clock tower left-back showing midnight
rrect(52,300,150,650,8,fill=(52,48,92,255),**ol(4))
poly([(38,308),(101,222),(164,308)],fill=(120,38,58,255),outline=OUT)
poly([(38,308),(101,222),(164,308)],outline=OUT)
line([(101,222),(101,196)],fill=OUT,width=sc(4)); ell(94,182,108,196,fill=(255,205,80,255),**ol(3))
ell(66,330,136,400,fill=(255,246,214,255),**ol(5))
for ang in range(0,360,30):
    x1=101+27*math.sin(math.radians(ang)); y1=365-27*math.cos(math.radians(ang))
    x2=101+32*math.sin(math.radians(ang)); y2=365-32*math.cos(math.radians(ang))
    line([(x1,y1),(x2,y2)],fill=OUT,width=sc(3))
line([(101,365),(101,338)],fill=(190,30,40,255),width=sc(5))   # minute hand at 12
line([(101,365),(108,344)],fill=OUT,width=sc(6))                # hour hand just past 12
ell(96,360,106,370,fill=OUT)
for wy in (440,510,580):
    rrect(84,wy,118,wy+42,14,fill=(255,196,84,255),**ol(3))
    line([(101,wy),(101,wy+42)],fill=OUT,width=sc(3))
# houses silhouettes with lit windows
for (x,y,w,h,c) in [(150,520,170,150,(44,44,86,255)),(700,540,180,140,(40,42,82,255)),(860,500,164,180,(48,44,90,255))]:
    rrect(x,y,x+w,y+h,6,fill=c,**ol(4))
    poly([(x-14,y+6),(x+w/2,y-58),(x+w+14,y+6)],fill=(96,34,54,255),outline=OUT)
    poly([(x-14,y+6),(x+w/2,y-58),(x+w/2,y-40),(x+8,y+6)],fill=(235,246,255,200))
    for i in range(3):
        for j in range(2):
            wx=x+22+i*(w-56)/2; wy=y+26+j*56
            if random.random()<0.85:
                rrect(wx,wy,wx+30,wy+38,4,fill=(255,199,92,255),**ol(3))
                line([(wx+15,wy),(wx+15,wy+38)],fill=OUT,width=sc(2))
                line([(wx,wy+19),(wx+30,wy+19)],fill=OUT,width=sc(2))
    # chimney + smoke curls
    rrect(x+w-52,y-78,x+w-22,y-30,3,fill=(110,58,58,255),**ol(3))
    for k in range(4):
        cx=x+w-37+math.sin(k*1.4)*12+k*7; cy=y-92-k*26; r=11+k*5
        ell(cx-r,cy-r*0.72,cx+r,cy+r*0.72,fill=(220,232,248,120))

# ---------- snow rooftop foreground ----------
poly([(-20,690),(1044,610),(1044,1044),(-20,1044)],fill=(232,243,255,255))
poly([(-20,690),(1044,610),(1044,660),(-20,752)],fill=(196,220,248,255))
# roof shingle hints under snow edge
for x in range(-10,1040,64):
    y=742-(x)*0.075
    arc(x,y,x+64,y+34,0,180,fill=(160,190,228,160),width=sc(3))
# snow sparkle + drifts
for _ in range(900):
    x=random.uniform(0,W); y=random.uniform(650,1024)-(x*0.04)
    r=random.uniform(0.8,2.4)
    ell(x-r,y-r,x+r,y+r,fill=(255,255,255,random.randint(120,255)))
for (x,y,rx,ry) in [(150,950,230,52),(560,990,300,58),(900,940,240,50),(330,880,180,36)]:
    ell(x-rx,y-ry,x+rx,y+ry,fill=(248,252,255,255))
    arc(x-rx,y-ry,x+rx,y+ry,180,340,fill=(178,205,238,255),width=sc(3))
# footprints / hoofprints trail
for i in range(9):
    x=90+i*46; y=930-math.sin(i)*10-i*4
    ell(x-9,y-5,x+9,y+5,fill=(188,212,242,255))
    ell(x+16,y+14,x+32,y+23,fill=(188,212,242,255))

# ---------- helpers for characters ----------
def bell(x,y,r=13):
    ell(x-r,y-r,x+r,y+r,fill=(255,196,52,255),**ol(3))
    arc(x-r*0.7,y-r*0.2,x+r*0.7,y+r*0.9,20,160,fill=(150,95,10,255),width=sc(3))
    ell(x-3,y+r*0.35,x+3,y+r*0.35+6,fill=(120,70,8,255))
    ell(x-r*0.45,y-r*0.55,x-r*0.1,y-r*0.2,fill=(255,240,180,255))
def gift(x,y,w,h,c1,c2,ang=0):
    g=Image.new("RGBA",(int((w+30)*S),int((h+40)*S)),(0,0,0,0)); gd=ImageDraw.Draw(g)
    gd.rounded_rectangle([15*S,25*S,(15+w)*S,(25+h)*S],radius=6*S,fill=c1,outline=OUT,width=4*S)
    gd.rectangle([(15+w/2-7)*S,25*S,(15+w/2+7)*S,(25+h)*S],fill=c2)
    gd.rectangle([15*S,(25+h/2-6)*S,(15+w)*S,(25+h/2+6)*S],fill=c2)
    gd.ellipse([(15+w/2-20)*S,6*S,(15+w/2-2)*S,26*S],outline=c2,width=6*S)
    gd.ellipse([(15+w/2+2)*S,6*S,(15+w/2+20)*S,26*S],outline=c2,width=6*S)
    for _ in range(26):
        px=random.uniform(19,11+w)*S; py=random.uniform(29,21+h)*S
        gd.ellipse([px,py,px+3*S,py+3*S],fill=(255,255,255,110))
    g=g.rotate(ang,expand=True,resample=Image.BICUBIC)
    img.paste(g,(int(sc(x)-g.width/2),int(sc(y)-g.height/2)),g)
def antler(x,y,flip=1,scale=1.0,col=(122,78,44,255)):
    pts=[(x,y),(x+flip*16*scale,y-42*scale),(x+flip*38*scale,y-78*scale),(x+flip*66*scale,y-98*scale)]
    line(pts,fill=col,width=sc(int(11*scale)))
    line([(x+flip*14*scale,y-38*scale),(x+flip*2*scale,y-76*scale)],fill=col,width=sc(int(8*scale)))
    line([(x+flip*34*scale,y-72*scale),(x+flip*30*scale,y-112*scale)],fill=col,width=sc(int(8*scale)))
    line([(x+flip*52*scale,y-88*scale),(x+flip*74*scale,y-118*scale)],fill=col,width=sc(int(7*scale)))

BROWN=(166,104,62,255); DBROWN=(128,74,42,255); CREAM=(246,222,182,255); PINK=(240,150,150,255)

# ---------- awake reindeer pair (left, harnessed, annoyed) ----------
def awake_reindeer(cx,cy,scale,look=1,point=False):
    # body
    ell(cx-95*scale,cy-58*scale,cx+95*scale,cy+62*scale,fill=BROWN,**ol(5))
    ell(cx-60*scale,cy-6*scale,cx+70*scale,cy+56*scale,fill=CREAM)
    # legs
    for lx,ph in [(-62,0),(-30,14),(42,10),(72,0)]:
        line([(cx+lx*scale,cy+44*scale),(cx+(lx+ph)*scale,cy+118*scale)],fill=DBROWN,width=sc(int(20*scale)))
        ell(cx+(lx+ph-13)*scale,cy+110*scale,cx+(lx+ph+15)*scale,cy+130*scale,fill=(70,42,30,255),**ol(3))
    # tail
    poly([(cx-92*scale,cy-34*scale),(cx-128*scale,cy-6*scale),(cx-88*scale,cy+16*scale)],fill=CREAM,outline=OUT)
    # neck + head turned back toward sleeper (to the right)
    line([(cx+70*scale,cy-30*scale),(cx+118*scale,cy-92*scale)],fill=BROWN,width=sc(int(46*scale)))
    hx,hy=cx+138*scale,cy-112*scale
    antler(hx-16*scale,hy-30*scale,flip=-1,scale=0.82*scale)
    antler(hx+22*scale,hy-34*scale,flip=1,scale=0.9*scale)
    ell(hx-58*scale,hy-42*scale,hx+58*scale,hy+46*scale,fill=BROWN,**ol(5))
    ell(hx-6*scale,hy+2*scale,hx+62*scale,hy+44*scale,fill=CREAM,**ol(4))  # muzzle
    ell(hx+38*scale,hy+8*scale,hx+66*scale,hy+34*scale,fill=(214,40,52,255),**ol(4))  # red nose
    ell(hx+44*scale,hy+12*scale,hx+54*scale,hy+20*scale,fill=(255,180,180,255))
    # annoyed eye: half-lid + angled brow, looking right
    ell(hx-2*scale,hy-24*scale,hx+28*scale,hy+6*scale,fill=(255,255,255,255),**ol(3))
    ell(hx+14*scale,hy-14*scale,hx+27*scale,hy+1*scale,fill=OUT)
    line([(hx-8*scale,hy-34*scale),(hx+30*scale,hy-20*scale)],fill=OUT,width=sc(6))
    arc(hx+8*scale,hy+22*scale,hx+44*scale,hy+44*scale,200,330,fill=OUT,width=sc(4))  # flat unimpressed mouth
    # ear
    ell(hx-72*scale,hy-26*scale,hx-34*scale,hy+8*scale,fill=DBROWN,**ol(4))
    ell(hx-62*scale,hy-16*scale,hx-42*scale,hy,fill=PINK)
    # harness strap + bells (properly on!)
    line([(cx+52*scale,cy-56*scale),(cx+30*scale,cy+58*scale)],fill=(196,30,44,255),width=sc(int(17*scale)))
    line([(cx-70*scale,cy-40*scale),(cx+78*scale,cy-18*scale)],fill=(196,30,44,255),width=sc(int(13*scale)))
    for bx,by in [(cx+44*scale,cy-6*scale),(cx+38*scale,cy+30*scale),(cx-6*scale,cy-34*scale)]:
        bell(bx,by,12*scale)
    if point:
        line([(cx+58*scale,cy+30*scale),(cx+150*scale,cy-6*scale)],fill=DBROWN,width=sc(int(19*scale)))
        ell(cx+140*scale,cy-20*scale,cx+170*scale,cy+4*scale,fill=(70,42,30,255),**ol(3))
    # fur strokes
    for _ in range(40):
        fx=cx+random.uniform(-80,80)*scale; fy=cy+random.uniform(-44,40)*scale
        line([(fx,fy),(fx+12*scale,fy+5*scale)],fill=(140,84,48,140),width=sc(2))

awake_reindeer(238,612,0.92,point=True)
awake_reindeer(120,688,0.72)
# reins from awake pair toward sleigh (taut, waiting)
line([(330,560),(520,600)],fill=(120,60,30,255),width=sc(5))
line([(322,586),(516,640)],fill=(120,60,30,255),width=sc(5))
line([(190,640),(330,586)],fill=(120,60,30,255),width=sc(4))

# ---------- sleigh (center-right, big) ----------
# shadow
ell(430,826,940,892,fill=(150,180,224,170))
# runners
arc(452,742,920,880,8,168,fill=(255,196,52,255),width=sc(13))
arc(452,742,920,880,8,168,fill=OUT,width=sc(3))
line([(500,800),(520,742)],fill=(255,196,52,255),width=sc(10))
line([(850,800),(832,742)],fill=(255,196,52,255),width=sc(10))
# body: grand curved sleigh
poly([(452,640),(520,742),(640,786),(800,786),(906,726),(936,606),(884,586),(858,668),(760,706),(590,700),(500,664)],fill=(196,30,44,255),outline=OUT)
poly([(452,640),(520,742),(640,786),(800,786),(906,726),(936,606),(900,596),(866,690),(740,736),(600,728),(512,678)],fill=(168,22,38,255))
# gold trim + swirls + wood/panel detail
line([(470,652),(540,728),(660,762),(800,758),(892,700),(918,616)],fill=(255,205,80,255),width=sc(8))
for (x,y,r) in [(580,716,26),(700,730,30),(812,706,24)]:
    arc(x-r,y-r,x+r,y+r,0,300,fill=(255,205,80,255),width=sc(6))
    arc(x-r*0.55,y-r*0.55,x+r*0.55,y+r*0.55,90,390,fill=(255,205,80,255),width=sc(5))
for x in range(520,900,46):
    line([(x,690),(x+18,748)],fill=(140,16,30,150),width=sc(3))
# backrest curl
arc(838,470,958,620,270,120,fill=(196,30,44,255),width=sc(30))
arc(838,470,958,620,270,120,fill=OUT,width=sc(4))
ell(884,452,936,504,fill=(255,205,80,255),**ol(4))
# seat cushion
rrect(520,612,880,676,30,fill=(44,110,84,255),**ol(5))
for x in range(556,870,44):
    line([(x,622),(x,666)],fill=(30,84,62,255),width=sc(4))
    ell(x-4,640,x+4,648,fill=(255,205,80,255))
# gift sack (the pillow!) + gifts spilling
ell(742,470,918,650,fill=(150,96,52,255),**ol(5))
for _ in range(70):
    x=random.uniform(760,900); y=random.uniform(492,632)
    line([(x,y),(x+16,y+7)],fill=(118,70,34,150),width=sc(2))
arc(772,452,888,540,180,360,fill=(118,70,34,255),width=sc(12))
gift(800,478,86,72,(36,130,170,255),(255,205,80,255),-10)
gift(872,512,70,60,(120,60,170,255),(255,150,190,255),14)
gift(742,520,62,54,(240,140,30,255),(196,30,44,255),8)
gift(612,566,58,48,(44,150,90,255),(255,240,190,255),-14)
# string lights tangled over sleigh back
pts=[(860+70*math.sin(t*2.2),500+t*130) for t in [i/24 for i in range(25)]]
line(pts,fill=(30,70,50,255),width=sc(3))
for i,(x,y) in enumerate(pts[::2]):
    c=[(255,90,90,255),(255,205,80,255),(90,220,160,255),(110,180,255,255),(255,150,220,255)][i%5]
    ell(x-9,y-9,x+9,y+9,fill=c,**ol(2))
    ell(x-20,y-20,x+20,y+20,fill=c[:3]+(36,))

# ---------- THE SLEEPER sprawled across the seat ----------
# legs kicked up / dangling
line([(600,612),(540,540)],fill=DBROWN,width=sc(30))          # one leg up in the air
ell(508,506,562,548,fill=(70,42,30,255),**ol(4))
line([(648,626),(612,716)],fill=DBROWN,width=sc(30))          # one dangling over edge
ell(584,706,640,748,fill=(70,42,30,255),**ol(4))
line([(706,620),(770,566)],fill=DBROWN,width=sc(28))          # third leg flopped on sack
ell(756,532,810,574,fill=(70,42,30,255),**ol(4))
# body belly-up across seat
ell(520,520,800,676,fill=BROWN,**ol(6))
ell(566,548,756,664,fill=CREAM,**ol(4))                        # big cream belly
for _ in range(60):
    x=random.uniform(540,780); y=random.uniform(536,656)
    line([(x,y),(x+14,y+6)],fill=(140,84,48,130),width=sc(2))
# arm flopped over belly, other hanging limp
line([(640,580),(716,612)],fill=DBROWN,width=sc(26))
ell(704,596,750,634,fill=(70,42,30,255),**ol(4))
line([(566,600),(512,668)],fill=DBROWN,width=sc(26))
ell(482,654,534,694,fill=(70,42,30,255),**ol(4))
# HALF-ON harness: one strap buckled across belly, the other undone & dangling to the snow
line([(596,528),(640,668)],fill=(196,30,44,255),width=sc(22))
line([(596,528),(640,668)],fill=(255,205,80,255),width=sc(3))
rrect(606,586,650,626,8,outline=(255,205,80,255),width=sc(8))
for bx,by in [(604,556),(622,640)]:
    bell(bx,by,14)
# undone strap trailing off sleigh into snow with buckle + bells
line([(668,640),(700,730),(668,812),(716,856)],fill=(196,30,44,255),width=sc(17))
rrect(694,838,744,878,9,outline=(255,205,80,255),width=sc(9))
bell(684,772,14); bell(700,820,13)
# loose collar half off neck
arc(742,516,846,616,300,150,fill=(196,30,44,255),width=sc(18))
bell(792,606,14)
# head resting on gift sack, tilted back, blissful
hx,hy=736,488
antler(hx-30,hy-44,flip=-1,scale=1.05)
antler(hx+34,hy-48,flip=1,scale=1.1)
# string lights tangled in antlers
for (x,y) in [(726,398),(756,372),(838,378),(876,410),(806,352)]:
    c=random.choice([(255,90,90,255),(255,205,80,255),(90,220,160,255),(110,180,255,255)])
    ell(x-22,y-22,x+22,y+22,fill=c[:3]+(40,))
    ell(x-10,y-10,x+10,y+10,fill=c,**ol(2))
line([(712,414),(770,368),(830,362),(892,420)],fill=(30,70,50,255),width=sc(3))
ell(hx-78,hy-66,hx+78,hy+70,fill=BROWN,**ol(6))
# ears flopped
ell(hx-104,hy-30,hx-56,hy+16,fill=DBROWN,**ol(4)); ell(hx-92,hy-18,hx-66,hy+4,fill=PINK)
ell(hx+58,hy-44,hx+104,hy-2,fill=DBROWN,**ol(4)); ell(hx+70,hy-32,hx+94,hy-12,fill=PINK)
# muzzle up, red nose, tongue lolling, drool
ell(hx-16,hy+6,hx+80,hy+68,fill=CREAM,**ol(4))
ell(hx+44,hy+10,hx+84,hy+46,fill=(224,36,52,255),**ol(4))
ell(hx+52,hy+16,hx+66,hy+28,fill=(255,190,190,255))
poly([(hx+6,hy+52),(hx+44,hy+54),(hx+38,hy+96),(hx+12,hy+92)],fill=(246,130,160,255),outline=OUT)  # tongue out
line([(hx+24,hy+58),(hx+24,hy+88)],fill=(210,90,120,255),width=sc(3))
ell(hx-2,hy+88,hx+10,hy+108,fill=(170,220,255,220))  # drool drop
# closed blissful eye (curved) + raised sleep mask pushed up on forehead
arc(hx-52,hy-26,hx+2,hy+16,15,165,fill=OUT,width=sc(7))
arc(hx-48,hy+18,hx-8,hy+44,15,140,fill=(190,110,90,255),width=sc(4))  # rosy cheek curve
ell(hx-58,hy+8,hx-22,hy+34,fill=(246,150,140,170))
rrect(hx-66,hy-78,hx+40,hy-40,18,fill=(70,90,200,255),**ol(4))       # sleep mask shoved up
ell(hx-40,hy-70,hx-16,hy-48,fill=(255,240,180,255))                  # crescent on mask
ell(hx-30,hy-72,hx-8,hy-46,fill=(70,90,200,255))
line([(hx+40,hy-58),(hx+82,hy-44)],fill=(70,90,200,255),width=sc(9))
# snore bubbles (wordless!) growing from nose
for (x,y,r) in [(838,470,13),(868,430,20),(896,378,28)]:
    ell(x-r,y-r,x+r,y+r,fill=(200,230,255,90),outline=(230,246,255,255),width=sc(4))
    arc(x-r*0.6,y-r*0.6,x+r*0.2,y+r*0.2,180,300,fill=(255,255,255,255),width=sc(4))
# dream bubble: tiny carrot + cocoa dream
ell(596,262,752,378,fill=(255,255,255,235),**ol(4))
ell(690,384,712,404,fill=(255,255,255,235),**ol(3)); ell(720,410,736,426,fill=(255,255,255,235),**ol(3))
poly([(648,348),(706,292),(718,304),(668,358)],fill=(244,130,32,255),outline=OUT)  # dream carrot
for t in (0.25,0.5,0.75):
    x=654+52*t; y=346-46*t; line([(x-8,y+6),(x+8,y-6)],fill=(190,90,20,255),width=sc(3))
line([(706,292),(732,264)],fill=(44,150,80,255),width=sc(8))
line([(706,292),(700,260)],fill=(44,150,80,255),width=sc(8))
line([(706,292),(760,282)],fill=(44,150,80,255),width=sc(8))

# ---------- Santa (right, hands on hips, tapping foot, holding ringing alarm) ----------
sx,sy=930,716
ell(sx-78,sy+150,sx+92,sy+182,fill=(150,180,224,170))  # shadow
# legs + boots, one foot tapping (raised heel + motion arcs)
line([(sx-26,sy+66),(sx-34,sy+140)],fill=(150,24,36,255),width=sc(34))
line([(sx+34,sy+66),(sx+58,sy+128)],fill=(150,24,36,255),width=sc(34))
rrect(sx-66,sy+132,sx-4,sy+162,10,fill=(52,34,28,255),**ol(4))
poly([(sx+34,sy+118),(sx+96,sy+104),(sx+100,sy+132),(sx+40,sy+146)],fill=(52,34,28,255),outline=OUT)
for r in (26,42):
    arc(sx+66-r,sy+118-r,sx+66+r,sy+118+r,300,40,fill=(90,120,170,255),width=sc(4))
# coat body
ell(sx-84,sy-96,sx+84,sy+92,fill=(204,32,46,255),**ol(6))
rrect(sx-84,sy+30,sx+84,sy+66,8,fill=(52,34,28,255),**ol(4))       # belt
rrect(sx-24,sy+34,sx+24,sy+62,6,outline=(255,205,80,255),width=sc(8))
line([(sx,sy-90),(sx,sy+30)],fill=(255,246,232,255),width=sc(20))  # fur trim
for by in (-58,-22,14):
    ell(sx-7,sy+by,sx+7,sy+by+14,fill=(255,205,80,255),**ol(2))
arc(sx-84,sy+52,sx+84,sy+110,10,170,fill=(255,246,232,255),width=sc(16))  # hem fur
# arms akimbo
line([(sx-70,sy-52),(sx-128,sy+6),(sx-72,sy+44)],fill=(204,32,46,255),width=sc(34))
ell(sx-92,sy+30,sx-52,sy+66,fill=(255,205,170,255),**ol(4))
line([(sx+70,sy-52),(sx+126,sy-2),(sx+78,sy+40)],fill=(204,32,46,255),width=sc(34))
ell(sx+58,sy+26,sx+98,sy+62,fill=(255,205,170,255),**ol(4))
# head, beard, hat
ell(sx-56,sy-196,sx+56,sy-88,fill=(255,205,170,255),**ol(5))
poly([(sx-58,sy-140),(sx+58,sy-140),(sx+34,sy-52),(sx,sy-34),(sx-34,sy-52)],fill=(250,250,248,255),outline=OUT)
for i in range(7):
    x=sx-42+i*14; line([(x,sy-128),(x+4,sy-70-random.randint(0,18))],fill=(205,214,226,255),width=sc(3))
ell(sx-16,sy-146,sx+16,sy-122,fill=(240,150,130,255),**ol(3))  # nose
line([(sx-16,sy-114),(sx+16,sy-118)],fill=(120,60,50,255),width=sc(5))  # flat mouth in beard
# exasperated eyes looking left at sleeper + one raised brow
for ex in (-32,18):
    ell(sx+ex,sy-172,sx+ex+26,sy-146,fill=(255,255,255,255),**ol(3))
    ell(sx+ex+2,sy-164,sx+ex+15,sy-150,fill=OUT)
line([(sx-38,sy-186),(sx-4,sy-178)],fill=(250,250,248,255),width=sc(9))
line([(sx+14,sy-192),(sx+48,sy-184)],fill=(250,250,248,255),width=sc(9))
ell(sx-52,sy-152,sx-26,sy-132,fill=(246,150,140,160)); ell(sx+28,sy-152,sx+54,sy-132,fill=(246,150,140,160))
# hat flopped
poly([(sx-60,sy-186),(sx+60,sy-186),(sx+96,sy-262),(sx+30,sy-248)],fill=(204,32,46,255),outline=OUT)
rrect(sx-64,sy-198,sx+64,sy-172,13,fill=(250,250,248,255),**ol(4))
ell(sx+78,sy-282,sx+118,sy-242,fill=(250,250,248,255),**ol(4))
# ringing alarm clock in snow at Santa's feet, ignored (motion lines)
ax,ay=806,884
for r in (52,70):
    arc(ax-r,ay-r,ax+r,ay+r,200,300,fill=(90,120,170,255),width=sc(5))
    arc(ax-r,ay-r,ax+r,ay+r,240,340,fill=(90,120,170,255),width=sc(5))
ell(ax-40,ay-40,ax+40,ay+40,fill=(255,246,214,255),**ol(6))
ell(ax-40,ay-40,ax+40,ay+40,outline=(214,40,52,255),width=sc(8))
for ang in range(0,360,30):
    line([(ax+26*math.sin(math.radians(ang)),ay-26*math.cos(math.radians(ang))),
          (ax+32*math.sin(math.radians(ang)),ay-32*math.cos(math.radians(ang)))],fill=OUT,width=sc(3))
line([(ax,ay),(ax,ay-26)],fill=(190,30,40,255),width=sc(5))
line([(ax,ay),(ax+7,ay-18)],fill=OUT,width=sc(6))
ell(ax-46,ay-58,ax-14,ay-34,fill=(255,196,52,255),**ol(4))
ell(ax+14,ay-58,ax+46,ay-34,fill=(255,196,52,255),**ol(4))
line([(ax-24,ay+36),(ax-36,ay+56)],fill=OUT,width=sc(6)); line([(ax+24,ay+36),(ax+36,ay+56)],fill=OUT,width=sc(6))
# spilled cocoa + untouched carrots in snow
ell(560,902,680,934,fill=(122,72,40,220))
rrect(596,856,648,904,10,fill=(36,130,170,255),**ol(4))
arc(640,862,682,898,270,90,fill=(36,130,170,255),width=sc(9))
ell(600,852,644,868,fill=(90,52,28,255),**ol(3))
for (x,y,a) in [(452,896,-18),(492,918,12)]:
    poly([(x,y),(x+64,y-12),(x+66,y+2),(x+6,y+16)],fill=(244,130,32,255),outline=OUT)
    line([(x,y+2),(x-22,y-12)],fill=(44,150,80,255),width=sc(7))
    line([(x,y+6),(x-24,y+8)],fill=(44,150,80,255),width=sc(7))
# wreath on chimney foreground right edge + garland along roof edge
for i in range(0):
    x=20+i*40; y=1012+math.sin(i*1.3)*6
    ell(x-13,y-13,x+13,y+13,fill=(30,110,70,255))
    if i%2==0: ell(x-5,y-5,x+5,y+5,fill=(214,40,52,255))
    if i%3==0:
        c=[(255,205,80,255),(110,180,255,255),(255,150,220,255)][i%3]
        ell(x-16,y-2,x-2,y+12,fill=c,**ol(2))

# falling snow (dense, varied) + texture grain for byte density
for _ in range(650):
    x,y=random.uniform(0,W),random.uniform(0,W)
    r=random.uniform(1.2,4.2)
    ell(x-r,y-r,x+r,y+r,fill=(255,255,255,random.randint(90,230)))

img=img.resize((W,W),Image.LANCZOS)
# subtle grain
noise=Image.effect_noise((W,W),24).convert("L")
img=Image.blend(img,Image.merge("RGB",(noise,noise,noise)),0.065)
img=img.filter(ImageFilter.UnsharpMask(radius=2,percent=80,threshold=2))
img=img.quantize(colors=256,method=Image.MEDIANCUT,dither=Image.FLOYDSTEINBERG)
img.save("art.png",optimize=True)
import os; print("art.png",os.path.getsize("art.png"))
