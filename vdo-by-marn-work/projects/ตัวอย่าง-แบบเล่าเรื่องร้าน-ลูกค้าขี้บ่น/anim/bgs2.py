# ฉากใหม่ EP.3: บ้านไทย (โต๊ะกินข้าว), ฝันเศรษฐี, ร้านสะดวกซื้อเกาหลี — ลายเส้นดำ แสงเงา มีมิติ
import math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import bgs
WW,WH,G=bgs.WW,bgs.WH,bgs.GROUND
O=(22,20,28)
def glow(im,cx,cy,r,col,a=110,blur=120):
    L=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(L).ellipse((cx-r,cy-r,cx+r,cy+r),fill=col+(a,)); im.alpha_composite(L.filter(ImageFilter.GaussianBlur(blur)))
def home_table(tod):
    im=Image.new('RGBA',(WW,WH),(120,84,54,255)); d=ImageDraw.Draw(im); r=np.random.default_rng(3)
    for x in range(0,WW,110): c=int(r.integers(-14,14)); d.rectangle((x,0,x+106,1900),fill=(128+c,90+c,58+c)); d.line((x,0,x,1900),fill=(78,52,32),width=6)
    d.rectangle((0,1900,WW,WH),fill=(160,124,82)); d.line((0,1900,WW,1900),fill=O,width=8)
    for y in range(1960,WH,80): d.line((0,y,WW,y),fill=(140,104,66),width=4)
    # หน้าต่างเห็นทุ่งนา
    d.rectangle((1350,520,2150,1250),fill=(150,200,240),outline=O,width=12)
    d.polygon([(1350,1000),(1600,880),(1900,960),(2150,900),(2150,1250),(1350,1250)],fill=(110,160,90)); d.rectangle((1350,1100,2150,1250),fill=(150,190,70))
    for k in range(9): d.line((1360+k*90,1100,1340+k*95,1250),fill=(120,160,60),width=5)
    d.line((1750,520,1750,1250),fill=O,width=12); d.line((1350,880,2150,880),fill=O,width=10)
    glow(im,1750,900,700,(255,240,200),90,160); d=ImageDraw.Draw(im)
    bgs.calendar(d,300,700); bgs.photo(d,700,650)
    d.rectangle((220,1300,620,1420),fill=(90,60,40),outline=O,width=8)   # ชั้นวาง
    for k in range(4): d.ellipse((250+k*90,1230,320+k*90,1300),fill=[(220,220,210),(200,90,60),(240,200,90),(160,200,220)][k],outline=O,width=5)
    # โต๊ะไม้เตี้ย + สำรับ
    d.rectangle((500,1880,1900,1960),fill=(150,100,60),outline=O,width=10); d.rectangle((560,1960,620,2260),fill=(120,80,48),outline=O,width=8); d.rectangle((1780,1960,1840,2260),fill=(120,80,48),outline=O,width=8)
    for i,(cx,c) in enumerate([(780,(245,245,240)),(1050,(230,120,50)),(1300,(120,170,80)),(1600,(245,245,240))]):
        d.chord((cx-110,1790,cx+110,1900),0,180,fill=(240,240,236),outline=O,width=7); d.ellipse((cx-95,1800,cx+95,1850),fill=c,outline=O,width=4)
    d.ellipse((1150,1720,1230,1800),fill=(235,230,215),outline=O,width=5)   # กระติบข้าวเหนียว
    d.polygon([(1130,1880),(1250,1880),(1230,1760),(1150,1760)],fill=(205,170,110),outline=O)
    return im
def dream(tod):
    im=Image.new('RGBA',(WW,WH),(0,0,0,255)); a=np.zeros((WH,WW,3),np.float32); y=np.linspace(0,1,WH)[:,None]
    a[...,0]=255*(0.55+0.4*y); a[...,1]=255*(0.32+0.45*y); a[...,2]=255*(0.75-0.35*y); im=Image.fromarray(a.clip(0,255).astype('uint8')).convert('RGBA'); d=ImageDraw.Draw(im)
    # แสงรัศมีทอง
    for k in range(16):
        ang=k/16*math.tau; d.polygon([(1200,1100),(1200+math.cos(ang)*3000,1100+math.sin(ang)*3000),(1200+math.cos(ang+0.12)*3000,1100+math.sin(ang+0.12)*3000)],fill=(255,230,150,255) if k%2 else (250,205,120,255))
    glow(im,1200,1100,700,(255,250,220),200,150); d=ImageDraw.Draw(im)
    # คฤหาสน์
    d.rectangle((300,1200,1100,2000),fill=(250,246,236),outline=O,width=10); d.polygon([(250,1220),(700,900),(1150,1220)],fill=(200,70,60),outline=O)
    for i in range(3):
        for j in range(2): d.rectangle((380+i*250,1320+j*300,500+i*250,1480+j*300),fill=(120,180,230),outline=O,width=6)
    for i in range(4): d.rectangle((330+i*240,1200,360+i*240,2000),fill=(235,230,215),outline=O,width=4)
    # รถสปอร์ต
    d.polygon([(1250,1950),(1350,1800),(1700,1760),(1950,1820),(2250,1860),(2250,1990),(1250,1990)],fill=(220,30,40),outline=O); d.line([(1250,1950),(1350,1800),(1700,1760),(1950,1820),(2250,1860),(2250,1990),(1250,1990),(1250,1950)],fill=O,width=10)
    d.polygon([(1450,1810),(1700,1780),(1880,1830),(1450,1840)],fill=(150,200,240),outline=O)
    for x in(1450,2050): d.ellipse((x-110,1900,x+110,2120),fill=(30,30,34),outline=O,width=8); d.ellipse((x-50,1960,x+50,2060),fill=(200,200,205))
    # กองทองคำ
    for i in range(6):
        for j in range(3-i//3):
            x=900+i*120-(j*60); yy=2250-j*80; d.polygon([(x,yy),(x+110,yy),(x+90,yy-70),(x+20,yy-70)],fill=(250,200,60),outline=O); d.line((x+20,yy-70,x+90,yy-70),fill=(255,240,160),width=6)
    d.rectangle((0,2250,WW,WH),fill=(240,200,120)); d.line((0,2250,WW,2250),fill=O,width=8)
    return im
def store(tod):
    im=Image.new('RGBA',(WW,WH),(236,238,240,255)); d=ImageDraw.Draw(im)
    d.rectangle((0,0,WW,260),fill=(40,120,200)); d.rectangle((0,260,WW,300),fill=(250,140,40))
    from PIL import ImageFont
    f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',120); d.text((1200,130),'24 HOURS  MART',fill=(255,255,255),anchor='mm',font=f)
    for row in range(4):   # ชั้นขนม
        y=600+row*330; d.rectangle((100,y,1500,y+24),fill=(180,184,190),outline=O,width=6)
        rr=random.Random(row)
        x=130
        while x<1460:
            w=rr.randint(60,120); h=rr.randint(120,220); c=rr.choice([(220,60,50),(250,200,50),(60,140,220),(90,180,90),(240,130,40),(200,90,170)])
            d.rounded_rectangle((x,y-h,x+w,y),12,fill=c,outline=O,width=5); d.rectangle((x+10,y-h+30,x+w-10,y-h+60),fill=(255,255,255)); x+=w+14
    d.rectangle((1650,380,2350,1900),fill=(200,225,240),outline=O,width=10)   # ตู้แช่
    for k in range(1,3): d.line((1650+k*233,380,1650+k*233,1900),fill=O,width=8)
    for row in range(5):
        for k in range(9): x=1680+k*72; y=560+row*280; d.rounded_rectangle((x,y-150,x+50,y),14,fill=[(120,200,120),(250,240,240),(240,120,80),(100,160,230)][(k+row)%4],outline=O,width=4)
    d.rectangle((0,1900,WW,WH),fill=(210,214,220)); 
    for x in range(0,WW,240): d.line((x,1900,x-300,WH),fill=(190,194,200),width=4)
    d.line((0,1900,WW,1900),fill=O,width=8)
    glow(im,1200,400,1200,(255,255,255),70,200)
    return im
def store_counter(tod):
    im=store(tod); d=ImageDraw.Draw(im)
    d.rectangle((0,1650,WW,2300),fill=(240,240,236),outline=O,width=10); d.rectangle((0,1650,WW,1720),fill=(40,120,200))
    d.rectangle((1500,1250,1950,1600),fill=(30,32,40),outline=O,width=10); d.rectangle((1530,1280,1920,1570),fill=(30,60,40))   # จอยอดชำระ
    d.rectangle((1690,1600,1760,1650),fill=(60,60,70))
    return im
bgs.BUILD.update({'home_table':home_table,'dream':dream,'store':store,'store_counter':store_counter})
