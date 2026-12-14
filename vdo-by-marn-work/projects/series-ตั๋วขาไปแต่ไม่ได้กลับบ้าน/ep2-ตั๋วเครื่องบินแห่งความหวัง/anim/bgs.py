# ฉากหลังชนบทเกาหลีใต้ (วาดด้วยโค้ด) — โลกขนาด 2400x2880, พื้นที่ตัวละครยืน y=GROUND
import math, numpy as np
from PIL import Image, ImageDraw, ImageFilter
WW,WH=2400,2880; GROUND=2380; OUT=(38,28,30)
SKY={'predawn':((14,20,52),(40,46,96)),'dawn':((60,70,140),(250,170,120)),'morning':((120,180,235),(215,232,245)),'late_morning':((105,170,235),(205,228,245)),
     'noon':((90,160,235),(200,225,245)),'afternoon':((110,165,225),(240,225,200)),'golden':((130,160,210),(250,200,130)),'sunset':((70,70,140),(250,140,90)),'night':((8,10,24),(20,26,52)),'late':((5,6,16),(12,16,34))}
def noise(h,w,sc,seed):
    r=np.random.default_rng(seed); n=r.normal(0,1,(h//sc+2,w//sc+2)).astype(np.float32)
    im=Image.fromarray(((n-n.min())/(n.max()-n.min())*255).astype('uint8')).resize((w,h),Image.BICUBIC)
    return np.asarray(im,np.float32)/255
def sky(tod):
    a,b=SKY[tod]; y=np.linspace(0,1,WH)[:,None,None]
    arr=np.array(a,np.float32)*(1-y)+np.array(b,np.float32)*y; arr=np.repeat(arr,WW,1)
    im=Image.fromarray(arr.astype('uint8')).convert('RGBA'); d=ImageDraw.Draw(im); r=np.random.default_rng(3)
    if tod=='predawn':
        for _ in range(160): x,yy=r.integers(0,WW),r.integers(0,1300); s=r.uniform(1,4); d.ellipse((x-s,yy-s,x+s,yy+s),fill=(255,255,235))
        d.ellipse((1900,250,2020,370),fill=(245,240,210))
    else:
        for k in range(6):
            cx=r.integers(0,WW); cy=r.integers(150,900); cc=(255,250,245) if tod not in('sunset','golden','dawn') else (255,210,190)
            for j in range(6): ox=r.integers(-220,220); oy=r.integers(-40,40); rr=r.integers(80,160); d.ellipse((cx+ox-rr,cy+oy-rr*0.55,cx+ox+rr,cy+oy+rr*0.55),fill=cc+(150,))
        if tod in('dawn','sunset','golden'):
            sy={'dawn':1250,'sunset':1150,'golden':700}[tod]
            L=Image.new('RGBA',(WW,WH),(0,0,0,0)); ImageDraw.Draw(L).ellipse((1500,sy-500,2500,sy+500),fill=(255,220,150,90)); im.alpha_composite(L.filter(ImageFilter.GaussianBlur(120)))
            d.ellipse((1880,sy-90,2060,sy+90),fill=(255,236,190))
    return im
def mountains(im,tod,base=1450,seed=1):
    a,b=SKY[tod]; far=np.array(b)*0.6+np.array(a)*0.4
    for k,(h,col_k,blur) in enumerate([(520,0.82,6),(420,0.65,3),(300,0.45,1)]):
        r=np.random.default_rng(seed+k); xs=np.arange(0,WW+40,40); ys=base-h+k*120+np.cumsum(r.normal(0,28,len(xs)))
        ys=ys-0.5*(ys.max()-ys.min())*0+np.sin(xs/380+k)*90
        col=tuple(int(v) for v in (far*col_k+np.array([60,90,70])*(1-col_k)))
        L=Image.new('RGBA',(WW,WH),(0,0,0,0)); ImageDraw.Draw(L).polygon([(0,WH)]+list(zip(xs,ys))+[(WW,WH)],fill=col)
        im.alpha_composite(L.filter(ImageFilter.GaussianBlur(blur)))
    # mist band
    L=Image.new('RGBA',(WW,WH),(0,0,0,0)); ImageDraw.Draw(L).rectangle((0,base+60,WW,base+260),fill=(240,240,245,120 if tod in('predawn','dawn','morning') else 40))
    im.alpha_composite(L.filter(ImageFilter.GaussianBlur(60)))
def grass(im,y0,col,seed=4):
    a=np.asarray(im).astype(np.float32); n=noise(WH-y0,WW,24,seed)[...,None]; n2=noise(WH-y0,WW,6,seed+1)[...,None]
    a[y0:,:,:3]=np.array(col,np.float32)*(0.8+0.25*n+0.12*n2); return Image.fromarray(a.clip(0,255).astype('uint8'))
def farmhouse(d,x,y,sc=1.0,roof=(60,110,170)):
    w=420*sc; h=230*sc
    d.rectangle((x,y-h,x+w,y),fill=(236,230,215),outline=OUT,width=4); d.polygon([(x-40*sc,y-h),(x+w/2,y-h-150*sc),(x+w+40*sc,y-h)],fill=roof,outline=OUT)
    for k in range(2): d.rectangle((x+60*sc+k*190*sc,y-h+60*sc,x+150*sc+k*190*sc,y-h+140*sc),fill=(170,200,220),outline=OUT,width=3)
def pole(d,x,y0,y1):
    d.rectangle((x-9,y0,x+9,y1),fill=(110,100,95)); d.rectangle((x-70,y0+30,x+70,y0+44),fill=(110,100,95))
def trellis_orchard(im,tod,fruit='small',seed=6):
    d=ImageDraw.Draw(im); r=np.random.default_rng(seed)
    # rows of flat-trained pear trees under wire trellis (แบบไร่สาลี่เกาหลี)
    for row,(yb,sc) in enumerate([(1700,0.45),(1900,0.65),(2150,0.85)]):
        canopy=yb-int(900*sc)
        for x in range(-100,WW+200,int(330*sc)):
            d.line((x,yb,x+r.integers(-20,20),canopy),fill=(90,65,45),width=max(6,int(34*sc)))
            for side in(-1,1): d.line((x,canopy+40*sc,x+side*170*sc,canopy-10*sc),fill=(90,65,45),width=max(4,int(16*sc)))
        L=Image.new('RGBA',(WW,WH),(0,0,0,0)); ld=ImageDraw.Draw(L)
        for _ in range(int(900*sc)):
            x=r.uniform(-50,WW+50); y=canopy+r.normal(0,70*sc); s=r.uniform(20,55)*sc
            g=r.integers(0,40); ld.ellipse((x-s,y-s*0.6,x+s,y+s*0.6),fill=(60+g,125+g,55+g//2,235))
        if fruit=='small':
            for _ in range(int(220*sc)):
                x=r.uniform(0,WW); y=canopy+r.normal(30,40)*sc; s=7*sc+3; ld.ellipse((x-s,y-s,x+s,y+s),fill=(170,205,95))
        elif fruit=='bag':
            for _ in range(int(160*sc)):
                x=r.uniform(0,WW); y=canopy+r.normal(50,40)*sc; s=22*sc; ld.rectangle((x-s,y-s,x+s,y+s*1.4),fill=(230,215,170))
        elif fruit=='big':
            for _ in range(int(180*sc)):
                x=r.uniform(0,WW); y=canopy+r.normal(60,45)*sc; s=30*sc+4; ld.ellipse((x-s,y-s*0.95,x+s,y+s*1.05),fill=(212,170,90),outline=(150,110,60))
                ld.ellipse((x-s*0.45,y-s*0.6,x-s*0.1,y-s*0.25),fill=(240,210,140))
        im.alpha_composite(L.filter(ImageFilter.GaussianBlur(max(0,2.5-row*1.2))))
        for k in range(3): d.line((0,canopy-60*sc+k*25*sc,WW,canopy-60*sc+k*25*sc),fill=(200,200,205),width=max(1,int(3*sc)))
def orchard(tod,fruit='small'):
    im=sky(tod); mountains(im,tod,1450)
    d=ImageDraw.Draw(im); farmhouse(d,250,1560,0.6,(60,110,170)); farmhouse(d,1800,1580,0.5,(170,70,60)); pole(d,1350,1150,1620)
    im=grass(im,1560,(120,165,80)).convert('RGBA'); d=ImageDraw.Draw(im)
    d.polygon([(1000,1560),(1400,1560),(2100,WH),(300,WH)],fill=(185,160,120))  # farm path
    trellis_orchard(im,tod,fruit)
    d=ImageDraw.Draw(im)
    for x in range(0,WW,70):  # stone wall front-left
        if x<700: d.ellipse((x,2420,x+90,2500),fill=(150,145,140),outline=OUT,width=3)
    return im
def fields(tod):
    im=sky(tod); mountains(im,tod,1400,seed=9); d=ImageDraw.Draw(im); farmhouse(d,1700,1520,0.55,(50,120,160))
    for x in (300,900): d.polygon([(x,1520),(x+260,1520),(x+230,1390),(x+30,1390)],fill=(245,245,250),outline=OUT)  # vinyl houses far
    im=grass(im,1500,(140,115,80),seed=12).convert('RGBA'); d=ImageDraw.Draw(im); r=np.random.default_rng(13)
    for row in range(9):  # napa cabbage rows, perspective
        y=1560+row**1.55*45; sc=0.25+row*0.12
        for x in np.arange(-50,WW+50,180*sc):
            w=110*sc; xj=x+r.uniform(-10,10)
            d.ellipse((xj-w,y-w*1.15,xj+w,y+w*0.25),fill=(110,170,80),outline=(60,100,50),width=max(1,int(3*sc)))
            d.ellipse((xj-w*0.6,y-w*1.3,xj+w*0.6,y-w*0.1),fill=(200,225,150),outline=(90,140,70),width=max(1,int(3*sc)))
            d.line((xj,y-w*1.2,xj,y),fill=(240,245,220),width=max(1,int(4*sc)))
    d.rectangle((0,2330,WW,WH),fill=(160,135,95))
    return im
def greenhouse(tod):
    im=Image.new('RGBA',(WW,WH),(235,240,238,255)); d=ImageDraw.Draw(im)
    for k in range(10):  # arches
        cx=WW/2; w=2600-k*170; h=2000-k*110; y=2400-k*40
        d.arc((cx-w/2,y-h,cx+w/2,y+h*0.9),180,360,fill=(205,210,215),width=10)
    L=Image.new('RGBA',(WW,WH),(255,255,250,0)); ImageDraw.Draw(L).ellipse((300,-600,2100,1200),fill=(255,255,240,140)); im.alpha_composite(L.filter(ImageFilter.GaussianBlur(160)))
    d.rectangle((0,2000,WW,WH),fill=(120,100,80))
    for side in(-1,1):  # แปลงพริกเรียงลึกเข้าไป
        for k in range(16):
            t=k/15; x0=WW/2+side*(200+t*950); y=1650+t*700; w=(50+t*200)
            d.rectangle((x0-w,y+20*t,x0+w,y+40+t*70),fill=(40,40,44))
            r=np.random.default_rng(k+(side>0)*50)
            for j in range(6):
                lx=x0+r.uniform(-w,w); hh=120+380*t
                d.line((lx,y+20,lx,y-hh*0.7),fill=(70,110,50),width=max(2,int(3+5*t)))
                for q in range(5):
                    bx=lx+r.uniform(-60,60)*(0.3+t); by=y-hh*r.uniform(0.3,0.9); rr=14+34*t
                    d.ellipse((bx-rr,by-rr*0.7,bx+rr,by+rr*0.7),fill=(60+r.integers(0,30),125+r.integers(0,30),55))
                for q in range(3):
                    fx=lx+r.uniform(-50,50)*(0.3+t); fy=y-hh*r.uniform(0.3,0.7); L=10+40*t
                    d.line((fx,fy,fx+3,fy+L),fill=(210,40,35) if r.random()<0.6 else (90,150,50),width=max(3,int(4+8*t)))
    d.rectangle((WW/2-30,2000,WW/2+30,2050),fill=(110,90,70))
    d.rectangle((640,1150,668,2380),fill=(150,155,160),outline=OUT,width=3)  # เสาโรงเรือน
    for x0,c in [(1700,(42,106,176)),(1750,(210,60,50))]: d.rectangle((x0-130,2240,x0+130,2380),fill=c,outline=OUT,width=5)
    d.rectangle((1580,2100,1830,2240),fill=(42,106,176),outline=OUT,width=5)
    return im
def dorm(tod):
    im=Image.new('RGBA',(WW,WH),(200,190,170,255)); d=ImageDraw.Draw(im)
    a=np.asarray(im).astype(np.float32); n=noise(WH,WW,40,21)[...,None]; a[...,:3]*=0.92+0.12*n; im=Image.fromarray(a.clip(0,255).astype('uint8')); d=ImageDraw.Draw(im)
    d.rectangle((0,2050,WW,WH),fill=(214,170,95))   # yellow ondol floor paper
    for y in range(2100,WH,90): d.line((0,y,WW,y),fill=(195,150,80),width=3)
    d.rectangle((300,700,1100,1350),fill=(25,35,75),outline=(120,95,70),width=26); d.line((700,700,700,1350),fill=(120,95,70),width=16)
    d.ellipse((900,800,980,880),fill=(240,236,200))
    d.rectangle((2050,800,2400,2060),fill=(140,105,75),outline=OUT,width=8); d.ellipse((2090,1450,2130,1490),fill=(220,190,90))  # door
    d.rectangle((1500,1500,1900,2060),fill=(150,120,90),outline=OUT,width=6)  # cabinet
    for k in range(3): d.rectangle((1520,1530+k*170,1880,1680+k*170),outline=OUT,width=4)
    d.rectangle((1600,1420,1700,1500),fill=(240,240,240),outline=OUT,width=4)  # rice cooker
    # futons
    for x0,c in [(300,(120,150,200)),(900,(200,120,120))]: d.rounded_rectangle((x0,2150,x0+620,2330),40,fill=c,outline=OUT,width=6)
    d.line((0,980,WW,980),fill=(90,80,70),width=6)
    for k,x in enumerate((200,330,460)): d.rectangle((x,990,x+90,1150),fill=[(240,140,60),(70,160,80),(140,80,170)][k],outline=OUT,width=3)  # work shirts hanging
    return im
def photo(d,x,y,w=150,h=200):
    d.rectangle((x,y,x+w,y+h),fill=(150,110,70),outline=OUT,width=5); d.rectangle((x+12,y+12,x+w-12,y+h-12),fill=(170,200,220))
    d.ellipse((x+25,y+70,x+70,y+115),fill=(120,80,60)); d.rectangle((x+25,y+115,x+70,y+h-12),fill=(110,150,95))
    d.ellipse((x+80,y+90,x+120,y+130),fill=(130,90,65)); d.rectangle((x+80,y+130,x+120,y+h-12),fill=(240,240,240))
def calendar(d,x,y):
    d.rectangle((x,y,x+200,y+260),fill=(245,240,230),outline=OUT,width=4); d.rectangle((x,y,x+200,y+60),fill=(200,50,50))
    for r_ in range(5):
        for k in range(6): d.rectangle((x+15+k*30,y+80+r_*34,x+30+k*30,y+95+r_*34),fill=(80,80,80))
def room(tod):
    im=dorm(tod); d=ImageDraw.Draw(im)
    calendar(d,1180,1100); photo(d,1450,1150)
    d.rounded_rectangle((1880,1840,2040,2060),20,fill=(235,235,235),outline=OUT,width=6); d.rectangle((1905,1880,2015,2010),fill=(255,110,40))  # ฮีตเตอร์
    L=Image.new('RGBA',(WW,WH),(0,0,0,0)); ImageDraw.Draw(L).ellipse((1600,1650,2350,2400),fill=(255,120,40,70)); im.alpha_composite(L.filter(ImageFilter.GaussianBlur(120)))
    d=ImageDraw.Draw(im); d.ellipse((1180,380,1240,440),fill=(255,240,190)); d.line((1210,0,1210,380),fill=(60,60,60),width=4)  # หลอดไฟ
    return im
def home(tod):
    im=Image.new('RGBA',(WW,WH),(110,78,50,255)); d=ImageDraw.Draw(im); r=np.random.default_rng(41)
    for x in range(0,WW,120): c=int(r.integers(-12,12)); d.rectangle((x,0,x+116,2050),fill=(110+c,78+c,50+c)); d.line((x,0,x,2050),fill=(70,48,30),width=6)
    d.rectangle((0,2050,WW,WH),fill=(150,120,80))
    for y in range(2100,WH,70): d.line((0,y,WW,y),fill=(130,100,65),width=4)
    d.rectangle((700,400,1700,430),fill=(250,255,250)); L=Image.new('RGBA',(WW,WH),(0,0,0,0)); ImageDraw.Draw(L).ellipse((300,0,2100,1400),fill=(230,255,245,70)); im.alpha_composite(L.filter(ImageFilter.GaussianBlur(160)))
    d=ImageDraw.Draw(im); calendar(d,250,900); photo(d,1900,850)
    d.rectangle((1500,1500,2300,2200),fill=(230,240,240),outline=(200,210,210),width=4)  # มุ้ง
    for x in range(1500,2300,40): d.line((x,1500,x,2200),fill=(210,220,222),width=2)
    d.ellipse((300,1700,520,1920),fill=(120,170,220),outline=OUT,width=6); d.line((410,1920,410,2200),fill=(220,220,220),width=12)  # พัดลม
    return im
def van_in(tod):
    im=Image.new('RGBA',(WW,WH),(70,72,80,255)); d=ImageDraw.Draw(im)
    d.rectangle((0,0,WW,600),fill=(90,92,100))
    d.rectangle((0,2050,WW,WH),fill=(50,50,56))
    return im
def van_window_strip(tod,length=6000):
    im=Image.new('RGBA',(length,900),(0,0,0,255)); a,b=SKY[tod]; y=np.linspace(0,1,900)[:,None,None]
    arr=(np.array(a,np.float32)*(1-y)+np.array(b,np.float32)*y); im=Image.fromarray(np.repeat(arr,length,1).astype('uint8')).convert('RGBA'); d=ImageDraw.Draw(im); r=np.random.default_rng(31)
    xs=np.arange(0,length+60,60); ys=420+np.cumsum(r.normal(0,22,len(xs)))*0.6+np.sin(xs/300)*80
    d.polygon([(0,900)]+list(zip(xs,ys))+[(length,900)],fill=(70,100,90))
    L=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(L).rectangle((0,460,length,620),fill=(240,240,245,150)); im.alpha_composite(L.filter(ImageFilter.GaussianBlur(40)))
    d.rectangle((0,700,length,900),fill=(100,130,80))
    for x in range(0,length,420): d.rectangle((x,520,x+12,760),fill=(60,55,50))
    return im
def lunch(tod):
    im=sky(tod); mountains(im,tod,1450,seed=17); im=grass(im,1560,(125,170,80),seed=18).convert('RGBA'); d=ImageDraw.Draw(im)
    trellis_orchard(im,tod,'small',seed=19); d=ImageDraw.Draw(im)
    d.rectangle((2120,700,2240,2300),fill=(95,70,50),outline=OUT,width=6)   # big shade tree
    L=Image.new('RGBA',(WW,WH),(0,0,0,0)); ld=ImageDraw.Draw(L); r=np.random.default_rng(5)
    for _ in range(500): x=2180+r.normal(0,420); y=650+r.normal(0,220); s=r.uniform(40,90); g=r.integers(0,30); ld.ellipse((x-s,y-s*0.7,x+s,y+s*0.7),fill=(55+g,120+g,50))
    im.alpha_composite(L)
    d=ImageDraw.Draw(im); d.polygon([(150,2300),(2300,2300),(2400,2560),(50,2560)],fill=(60,120,190),outline=OUT)  # blue mat
    for x in range(150,2350,120): d.line((x,2300,x-30,2560),fill=(50,105,170),width=4)
    for x,c in [(900,(230,60,40)),(1050,(250,250,240)),(1350,(240,200,80)),(1750,(230,60,40))]: d.ellipse((x,2420,x+120,2480),fill=(250,250,250),outline=OUT,width=4); d.ellipse((x+15,2425,x+105,2465),fill=c)
    return im
def yard(tod):
    im=sky(tod); mountains(im,tod,1500,seed=23); im=grass(im,1650,(150,140,95),seed=24).convert('RGBA'); d=ImageDraw.Draw(im)
    d.rectangle((150,1150,1150,1700),fill=(235,235,240),outline=OUT,width=8); d.rectangle((150,1110,1150,1160),fill=(60,100,160))  # container dorm
    for k in range(3): d.rectangle((230+k*300,1300,400+k*300,1450),fill=(150,190,220),outline=OUT,width=5)
    d.rectangle((1700,1100,1760,1700),fill=(100,75,55),outline=OUT,width=5)  # persimmon tree
    L=Image.new('RGBA',(WW,WH),(0,0,0,0)); ld=ImageDraw.Draw(L); r=np.random.default_rng(8)
    for _ in range(260): x=1730+r.normal(0,260); y=1000+r.normal(0,150); s=r.uniform(30,70); ld.ellipse((x-s,y-s*0.7,x+s,y+s*0.7),fill=(90,130,60))
    for _ in range(40): x=1730+r.normal(0,230); y=1000+r.normal(0,130); ld.ellipse((x-18,y-18,x+18,y+18),fill=(240,130,40),outline=OUT)
    im.alpha_composite(L); d=ImageDraw.Draw(im)
    d.line((1150,1300,1700,1250),fill=(60,60,60),width=4)
    for k,c in enumerate([(240,140,60),(140,80,170),(70,160,80),(60,170,180)]): x=1220+k*120; d.rectangle((x,1265-k*5,x+80,1380-k*5),fill=c,outline=OUT,width=3)
    d.rectangle((0,2300,WW,WH),fill=(175,160,130))
    return im
def van_out(tod):
    im=sky(tod); mountains(im,tod,1500,seed=27); im=grass(im,1700,(60,90,70),seed=28).convert('RGBA'); d=ImageDraw.Draw(im)
    d.rectangle((0,2150,WW,2450),fill=(60,60,66)); 
    for x in range(0,WW,260): d.rectangle((x,2290,x+140,2310),fill=(230,220,150))
    for x in range(100,WW,600): pole(d,x,1500,2150)
    return im
BUILD={'room':room,'home':home,'orchard':lambda t:orchard(t,'small'),'harvest':lambda t:orchard(t,'big'),'bagged':lambda t:orchard(t,'bag'),'fields':fields,'greenhouse':greenhouse,'dorm':dorm,'van_in':van_in,'lunch':lunch,'yard':yard,'van_out':van_out}
def draw_van(d,x,y,lights=True):
    d.rounded_rectangle((x,y-330,x+700,y-60),50,fill=(240,240,245),outline=OUT,width=8); d.polygon([(x+520,y-330),(x+700,y-200),(x+700,y-330)],fill=(240,240,245))
    for k in range(3): d.rounded_rectangle((x+60+k*150,y-300,x+190+k*150,y-200),15,fill=(120,150,190),outline=OUT,width=5)
    d.polygon([(x+530,y-300),(x+650,y-210),(x+530,y-210)],fill=(120,150,190),outline=OUT)
    for wx in (x+140,x+560): d.ellipse((wx-62,y-125,wx+62,y),fill=(35,35,40)); d.ellipse((wx-28,y-90,wx+28,y-34),fill=(170,170,175))
    if lights:
        L=[(x+700,y-150),(x+1300,y-260),(x+1300,y+20)]; d.polygon(L,fill=(255,245,190)); d.ellipse((x+680,y-170,x+715,y-130),fill=(255,250,220))
# ===== ฉากใหม่: ก๋วยเตี๋ยวเรือข้ามประเทศ
from PIL import ImageFont
_FK='/tmp/claude-0/s/151178711689/scratchpad/fonts/package/files/kanit-thai-%d-normal.woff'
def kfont(w,z): return ImageFont.truetype(_FK%w,z,layout_engine=ImageFont.Layout.RAQM)
def bokeh(im,cols,n=40,seed=2,blur=40):
    L=Image.new('RGBA',(WW,WH),(0,0,0,0)); ld=ImageDraw.Draw(L); r=np.random.default_rng(seed)
    for _ in range(n): x=r.uniform(0,WW); y=r.uniform(0,1500); s=r.uniform(50,160); c=cols[r.integers(0,len(cols))]; ld.ellipse((x-s,y-s,x+s,y+s),fill=c+(int(r.uniform(60,130)),))
    im.alpha_composite(L.filter(ImageFilter.GaussianBlur(blur)))
def draw_bowl(d,cx,cy,w,full=True):
    h=w*0.32
    d.chord((cx-w/2,cy-h*1.3,cx+w/2,cy+h*1.9),0,180,fill=(250,250,248),outline=OUT,width=12)
    d.line((cx-w*0.45,cy+h*0.55,cx+w*0.45,cy+h*0.55),fill=(30,90,170),width=16); d.line((cx-w*0.42,cy+h*0.8,cx+w*0.42,cy+h*0.8),fill=(30,90,170),width=8)
    d.ellipse((cx-w/2,cy-h/2,cx+w/2,cy+h/2),fill=(250,250,248),outline=OUT,width=12)
    if not full: return
    d.ellipse((cx-w/2+30,cy-h/2+25,cx+w/2-30,cy+h/2-20),fill=(105,45,25))  # น้ำตกเข้ม
    r=np.random.default_rng(int(cx))
    for k in range(26):  # เส้น
        x0=cx+r.uniform(-w*0.33,w*0.2); y0=cy+r.uniform(-h*0.25,h*0.2); d.arc((x0,y0-25,x0+w*0.14,y0+25),190,350,fill=(250,240,205),width=9)
    for k in range(5): x0=cx+r.uniform(-w*0.3,w*0.3); y0=cy+r.uniform(-h*0.2,h*0.25); d.ellipse((x0-48,y0-40,x0+48,y0+40),fill=(150,110,85),outline=OUT,width=6); d.ellipse((x0-25,y0-26,x0-5,y0-10),fill=(190,155,130))
    for k in range(9):  # ผักบุ้ง
        x0=cx+r.uniform(-w*0.35,w*0.3); y0=cy+r.uniform(-h*0.28,h*0.2); d.line((x0,y0,x0+70,y0-25),fill=(40,120,40),width=14); d.ellipse((x0+50,y0-55,x0+120,y0-15),fill=(60,150,50),outline=OUT,width=4)
    for k in range(70): x0=cx+r.uniform(-w*0.38,w*0.38); y0=cy+r.uniform(-h*0.32,h*0.3); d.ellipse((x0-7,y0-6,x0+7,y0+6),fill=(225,170,70))  # กระเทียมเจียว
    for k in range(20): x0=cx+r.uniform(-w*0.38,w*0.38); y0=cy+r.uniform(-h*0.3,h*0.3); d.ellipse((x0-6,y0-6,x0+6,y0+6),fill=(215,40,30))
def bowl(tod):
    im=Image.new('RGBA',(WW,WH),(90,55,35,255)); a=np.linspace(0,1,WH)[:,None,None]
    arr=np.array([60,35,25],np.float32)*(1-a)+np.array([150,95,55],np.float32)*a; im=Image.fromarray(np.repeat(arr,WW,1).astype('uint8')).convert('RGBA')
    bokeh(im,[(255,200,110),(255,160,80),(255,230,170)],60,5,50); d=ImageDraw.Draw(im)
    d.rectangle((0,1900,WW,WH),fill=(200,200,205)); d.line((0,1900,WW,1900),fill=OUT,width=8)  # โต๊ะสเตนเลส
    for x in range(-200,WW,300): d.line((x,1900,x+500,WH),fill=(225,225,230),width=20)
    draw_bowl(d,1200,1750,1900)
    return im
def shop(tod):
    im=Image.new('RGBA',(WW,WH),(238,232,215,255)); d=ImageDraw.Draw(im)
    d.rectangle((0,0,WW,260),fill=(200,40,40)); d.text((1200,130),'ร้านค้าชุมชน',font=kfont(700,120),fill=(255,255,255),anchor='mm')
    r=np.random.default_rng(12); cols=[(220,60,40),(40,140,70),(250,200,40),(240,120,30),(60,100,200),(150,60,40)]
    for row in range(4):
        y=520+row*380; d.rectangle((80,y+250,2320,y+290),fill=(150,150,160),outline=OUT,width=5)
        x=110
        while x<2260:
            w=r.integers(90,150); hh=r.integers(160,240); c=cols[r.integers(0,len(cols))]
            d.rounded_rectangle((x,y+250-hh,x+w,y+250),12,fill=c,outline=OUT,width=4); d.rectangle((x+12,y+250-hh+30,x+w-12,y+250-hh+80),fill=(255,250,235)); x+=w+14
    d.rectangle((0,2080,WW,WH),fill=(215,210,200))
    for x in range(0,WW,200): d.line((x,2080,x,WH),fill=(190,185,175),width=4)
    for y in range(2080,WH,150): d.line((0,y,WW,y),fill=(190,185,175),width=4)
    return im
def counter(tod):
    im=Image.new('RGBA',(WW,WH),(244,246,250,255)); d=ImageDraw.Draw(im)
    d.rectangle((0,0,WW,1180),fill=(27,38,79)); d.rectangle((0,1160,WW,1200),fill=(200,16,32))
    try:
        lg=Image.open('/home/user/jiho-Checkin/vdo-by-marn-work/business/logo.jpg').convert('RGBA').resize((640,640),Image.LANCZOS)
        m=Image.new('L',(640,640),0); ImageDraw.Draw(m).ellipse((0,0,639,639),fill=255); lg.putalpha(m); im.alpha_composite(lg,(130,260))
    except Exception: pass
    d=ImageDraw.Draw(im); d.text((1530,560),'บ้านส่งของเกาหลี',font=kfont(800,150),fill=(255,255,255),anchor='mm'); d.text((1530,760),'ส่งง่าย   ถึงไว   ไว้ใจเรา',font=kfont(600,80),fill=(255,210,80),anchor='mm')
    for k in range(3):  # กล่องซ้อน
        for j in range(3-k): x=1750+j*200+k*100; y=1900-k*190; d.rectangle((x,y-190,x+190,y),fill=(205,160,105),outline=OUT,width=6); d.line((x+95,y-190,x+95,y),fill=(230,225,215),width=14)
    d.rectangle((0,2050,WW,WH),fill=(210,212,220))
    return im
def counter_desk(d):
    d.rectangle((0,1950,1500,2420),fill=(27,38,79),outline=OUT,width=8); d.rectangle((0,1950,1500,2000),fill=(240,240,245),outline=OUT,width=6)
    d.rectangle((950,1890,1250,1950),fill=(80,80,90),outline=OUT,width=6); d.rectangle((1000,1870,1200,1890),fill=(160,160,170),outline=OUT,width=4)
    d.rounded_rectangle((1060,1910,1140,1940),6,fill=(120,230,140))
def sky_travel(tod):
    im=sky('morning'); d=ImageDraw.Draw(im); r=np.random.default_rng(31)
    for k in range(14):
        cx=r.uniform(0,WW); cy=r.uniform(300,2700); s=r.uniform(0.7,1.6)
        for j in range(5): ox=(j-2)*150*s; d.ellipse((cx+ox-170*s,cy-90*s-(j%2)*40*s,cx+ox+170*s,cy+80*s),fill=(255,255,255))
    return im
def noodle_shop(tod):
    im=sky('afternoon'); d=ImageDraw.Draw(im)
    d.polygon([(0,700),(WW,520),(WW,700),(0,880)],fill=(170,175,180),outline=OUT); 
    for x in range(0,WW,120): d.line((x,880-x*0.075,x,700-x*0.075),fill=(140,145,150),width=6)
    d.rectangle((0,880,WW,2300),fill=(230,205,160)); d.rectangle((0,2300,WW,WH),fill=(160,150,140))
    for x in (120,2250): d.rectangle((x,800,x+50,2300),fill=(120,90,60),outline=OUT,width=5)
    # เรือก๋วยเตี๋ยว
    d.polygon([(250,1700),(1350,1700),(1250,2000),(350,2000)],fill=(150,80,40),outline=OUT); d.line((250,1700,1350,1700),fill=(110,55,30),width=30)
    for k in range(3): x=420+k*300; d.rectangle((x,1520,x+220,1700),fill=(200,200,205),outline=OUT,width=6); d.ellipse((x-10,1490,x+230,1550),fill=(210,210,215),outline=OUT,width=6)
    d.text((800,1860),'ก๋วยเตี๋ยวเรือ',font=kfont(800,90),fill=(255,230,120),anchor='mm')
    d.rectangle((1500,1800,2300,1850),fill=(215,215,222),outline=OUT,width=6)  # โต๊ะ
    for x in (1550,2240): d.rectangle((x,1850,x+20,2300),fill=(180,180,188))
    return im
def home_front(tod):
    im=sky(tod if tod in SKY else 'afternoon'); mountains(im,'afternoon' if tod not in SKY else tod,1500,seed=41); im=grass(im,1700,(120,160,70),seed=42).convert('RGBA'); d=ImageDraw.Draw(im)
    d.rectangle((350,1000,2050,1600),fill=(130,90,58),outline=OUT,width=8); d.polygon([(250,1010),(1200,560),(2150,1010)],fill=(120,60,50),outline=OUT)
    for x in range(350,2050,90): d.line((x,1000,x,1600),fill=(105,72,46),width=5)
    for x in (420,1100,1950): d.rectangle((x,1600,x+50,2050),fill=(100,70,45),outline=OUT,width=5)
    d.rectangle((900,1150,1200,1450),fill=(60,45,35),outline=OUT,width=6)
    d.rectangle((300,2050,1500,2110),fill=(150,105,65),outline=OUT,width=6)  # แคร่
    for x in (320,1460): d.rectangle((x,2110,x+30,2300),fill=(120,85,55))
    for bx in (100,2250):  # กล้วย
        d.rectangle((bx,1300,bx+50,2200),fill=(120,150,80),outline=OUT,width=4)
        for k in range(5): a=k*1.2; d.ellipse((bx+25+math.cos(a)*200-150,1300+math.sin(a)*80-60,bx+25+math.cos(a)*200+150,1300+math.sin(a)*80+60),fill=(90,160,70),outline=OUT,width=4)
    return im
def kor_land(tod):
    im=sky('golden'); mountains(im,'golden',1500,seed=51); im=grass(im,1900,(110,140,90),seed=52).convert('RGBA'); d=ImageDraw.Draw(im)
    r=np.random.default_rng(53)
    for k in range(14):
        x=200+k*150; h=r.uniform(300,700); d.rectangle((x,1900-h,x+120,1900),fill=(190,195,210),outline=OUT,width=4)
        for yy in range(int(1900-h+30),1880,60):
            for xx in (x+20,x+70): d.rectangle((xx,yy,xx+30,yy+30),fill=(250,230,160))
    return im
BUILD.update({'bowl':bowl,'shop':shop,'counter':counter,'sky_travel':sky_travel,'noodle_shop':noodle_shop,'home_front':home_front,'kor_land':kor_land})
