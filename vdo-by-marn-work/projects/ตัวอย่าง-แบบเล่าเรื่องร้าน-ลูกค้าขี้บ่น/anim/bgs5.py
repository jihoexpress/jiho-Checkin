# ฉากใหม่ ละครสั้น "แม่...ลูกขอโทษ": บ้านไม้ชนบทอีสาน, ห้องหลังคารั่ว, ครัวไทย, สนามบิน, ในเครื่องบิน, ห้องพักคนงานหน้าร้อน, แปลงพริกกลางแดด, ร่มไม้, บ้านใหม่ในฝัน
import math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import bgs, bgs2
WW,WH,G=bgs.WW,bgs.WH,bgs.GROUND; O=(22,20,28); glow=bgs2.glow
bgs.SKY.update({'overcast':((112,118,130),(168,172,180)),'hot':((150,190,236),(252,246,226))})
_FK='/tmp/claude-0/s/151178711689/scratchpad/fonts/package/files/kanit-thai-%d-normal.woff'
def kf(w,z): return ImageFont.truetype(_FK%w,z,layout_engine=ImageFont.Layout.RAQM)
def planks(d,x0,y0,x1,y1,base,seed=1,w=95,vert=True):
    r=np.random.default_rng(seed)
    if vert:
        for x in range(int(x0),int(x1),w):
            c=int(r.integers(-16,16)); d.rectangle((x,y0,min(x1,x+w-4),y1),fill=(base[0]+c,base[1]+c,base[2]+c)); d.line((x,y0,x,y1),fill=bgs2.O,width=5)
            for k in range(2): yy=r.uniform(y0,y1); d.arc((x+20,yy,x+60,yy+40),0,180,fill=(base[0]-25,base[1]-25,base[2]-25),width=3)
    else:
        for y in range(int(y0),int(y1),w):
            c=int(r.integers(-16,16)); d.rectangle((x0,y,x1,min(y1,y+w-4)),fill=(base[0]+c,base[1]+c,base[2]+c)); d.line((x0,y,x1,y),fill=bgs2.O,width=5)
def zinc_roof(d,pts,col=(118,104,96),im=None):
    xs=[p[0] for p in pts]; ys=[p[1] for p in pts]; x0,y0,x1,y1=int(min(xs)),int(min(ys)),int(max(xs))+1,int(max(ys))+1
    L=Image.new('RGBA',(x1-x0,y1-y0),col+(255,)); ld=ImageDraw.Draw(L)
    for x in range(0,x1-x0,46): ld.line((x,0,x,y1-y0),fill=(col[0]-22,col[1]-22,col[2]-22),width=5)
    r=np.random.default_rng(4)
    for _ in range(14): x=r.uniform(0,x1-x0); y=r.uniform(0,y1-y0); s=r.uniform(20,60); ld.ellipse((x-s,y-s*0.5,x+s,y+s*0.5),fill=(150,90,60))
    M=Image.new('L',L.size,0); ImageDraw.Draw(M).polygon([(p[0]-x0,p[1]-y0) for p in pts],fill=255)
    d._image.paste(L,(x0,y0),M)
    d.line(pts+[pts[0]],fill=O,width=10)
def banana(d,bx,y0,y1,sc=1.0):
    d.rectangle((bx-22*sc,y0,bx+22*sc,y1),fill=(120,150,80),outline=O,width=4)
    for k in range(6): a=-0.3+k*0.75; d.ellipse((bx+math.cos(a)*190*sc-150*sc,y0+math.sin(a)*70*sc-55*sc,bx+math.cos(a)*190*sc+150*sc,y0+math.sin(a)*70*sc+55*sc),fill=(84,150,66) if k%2 else (100,168,74),outline=O,width=4)
def thai_house(tod):
    im=bgs.sky(tod)
    if tod=='overcast': im.alpha_composite(Image.new('RGBA',im.size,(120,124,134,120)))
    bgs.mountains(im,tod,1450,seed=61); im=bgs.grass(im,1750,(120,150,82),seed=62).convert('RGBA'); d=ImageDraw.Draw(im)
    # บ้านไม้ยกใต้ถุนสูง หลังคาสังกะสีเก่า
    planks(d,380,820,2020,1450,(122,86,56),seed=7)
    d.rectangle((380,1450,2020,1500),fill=(96,66,42),outline=O,width=6)   # คานพื้น
    for x in (420,880,1340,1960): d.rectangle((x,1500,x+60,2080),fill=(104,74,48),outline=O,width=6)   # เสา
    d.rectangle((0,1950,WW,2120),fill=(150,122,86)); d.line((0,1950,WW,1950),fill=O,width=6)   # ดินลาน
    zinc_roof(d,[(250,840),(1200,430),(2150,840)])
    d.rectangle((880,960,1180,1300),fill=(58,42,32),outline=O,width=8); d.rectangle((1430,960,1760,1210),fill=(70,60,56),outline=O,width=8)   # ประตูหน้าต่าง
    d.line((1595,960,1595,1210),fill=O,width=6)
    for k in range(7): d.line((1720+k*0,1500+k*80,1880,1500+k*80),fill=(104,74,48),width=14)   # บันได
    d.line((1700,1450,1700,2080),fill=O,width=6); d.line((1880,1450,1880,2080),fill=O,width=6)
    d.ellipse((150,1840,330,2020),fill=(120,80,58),outline=O,width=7); d.ellipse((170,1830,310,1880),fill=(60,46,40),outline=O,width=5)   # โอ่งน้ำ
    banana(d,120,1200,1950,1.0); banana(d,2280,1150,1950,1.1)
    d.rectangle((0,2120,WW,WH),fill=(160,132,94))
    for x in range(-200,WW,180): d.line((x,2120,x-120,WH),fill=(146,118,84),width=4)
    # เสื่อหน้าบ้าน
    d.polygon([(300,2260),(1500,2260),(1560,2460),(240,2460)],fill=(214,190,140),outline=O)
    for k in range(14): x=300+k*86; d.line((x,2260,x-4-k*4,2460),fill=(190,160,110),width=5)
    return im
def leak_room(tod):
    im=Image.new('RGBA',(WW,WH),(110,80,52,255)); d=ImageDraw.Draw(im)
    planks(d,0,560,WW,2050,(118,84,54),seed=12)
    # ใต้หลังคาเห็นแผ่นสังกะสี + รูรั่ว
    d.rectangle((0,0,WW,560),fill=(92,86,84)); 
    for x in range(0,WW,60): d.line((x,0,x,560),fill=(70,66,64),width=6)
    for x in range(0,WW,500): d.rectangle((x,480,x+40,560),fill=(80,56,36),outline=O,width=4)
    d.rectangle((0,520,WW,580),fill=(80,56,36),outline=O,width=6)
    for hx,hy in ((560,300),(1240,220),(1860,330)): d.ellipse((hx-34,hy-18,hx+34,hy+18),fill=(176,184,196),outline=O,width=4)
    d.rectangle((1500,800,2050,1350),fill=(150,160,172),outline=O,width=14); d.line((1775,800,1775,1350),fill=O,width=10)   # หน้าต่างฝนตก
    for k in range(18): x=1520+k*30; d.line((x,820,x-24,1330),fill=(196,204,214),width=3)
    bgs.calendar(d,300,900); bgs.photo(d,700,860)
    d.rectangle((0,2050,WW,WH),fill=(136,100,64)); d.line((0,2050,WW,2050),fill=O,width=8)
    for y in range(2110,WH,80): d.line((0,y,WW,y),fill=(118,86,54),width=4)
    for x,y in ((700,2330),(1600,2520)): d.ellipse((x-260,y-50,x+260,y+60),fill=(124,96,66))   # รอยน้ำเปียก
    return im
def thai_kitchen(tod):
    im=Image.new('RGBA',(WW,WH),(110,78,50,255)); d=ImageDraw.Draw(im)
    planks(d,0,0,WW,2000,(116,82,52),seed=21)
    d.rectangle((300,500,1100,1100),fill=(170,200,150),outline=O,width=14); d.line((700,500,700,1100),fill=O,width=10)   # หน้าต่างเห็นทุ่ง
    d.polygon([(310,900),(600,800),(1090,880),(1090,1090),(310,1090)],fill=(120,170,90))
    d.rectangle((1350,900,2250,940),fill=(90,62,40),outline=O,width=6)   # ชั้นวาง
    for k,c in enumerate([(200,200,205),(60,60,66),(150,90,50),(230,230,225),(90,130,60)]): x=1400+k*170; d.rounded_rectangle((x,790,x+130,900),20,fill=c,outline=O,width=5)
    for k in range(3): x=1450+k*260; d.ellipse((x,1000,x+160,1080),fill=(205,170,110),outline=O,width=5)   # กระติบ/กระด้ง
    d.rectangle((0,2000,WW,WH),fill=(140,112,80)); d.line((0,2000,WW,2000),fill=O,width=8)
    for y in range(2060,WH,80): d.line((0,y,WW,y),fill=(124,98,68),width=4)
    glow(im,1650,2150,500,(255,150,60),60,140)
    return im
def airport(tod):
    im=bgs.sky('morning'); d=ImageDraw.Draw(im)
    d.rectangle((0,1350,WW,1700),fill=(150,150,156)); d.line((0,1500,WW,1500),fill=(240,240,240),width=8)   # ลานบิน
    # เครื่องบินจอดด้านนอก
    px,py=500,1330; d.rounded_rectangle((px,py-170,px+1500,py),80,fill=(246,246,250),outline=O,width=8); d.polygon([(px+1450,py-170),(px+1700,py-110),(px+1450,py)],fill=(246,246,250),outline=O)
    d.polygon([(px+80,py-160),(px+10,py-420),(px+200,py-420),(px+260,py-160)],fill=(200,40,50),outline=O)
    for k in range(14): d.ellipse((px+300+k*80,py-120,px+330+k*80,py-90),fill=(120,160,210))
    d.polygon([(px+600,py-60),(px+1000,py-60),(px+700,py+120)],fill=(220,222,230),outline=O)
    # กระจกบานใหญ่ + โครงเหล็ก
    for x in range(0,WW+1,400): d.rectangle((x-18,0,x+18,1750),fill=(70,76,90))
    d.rectangle((0,0,WW,160),fill=(70,76,90)); d.rectangle((0,1700,WW,1790),fill=(70,76,90))
    L=Image.new('RGBA',(WW,WH),(0,0,0,0)); ImageDraw.Draw(L).polygon([(200,0),(700,0),(200,1700),(-300,1700)],fill=(255,255,255,40)); im.alpha_composite(L)
    d=ImageDraw.Draw(im)
    d.rectangle((1500,240,2300,640),fill=(20,24,40),outline=O,width=10)   # จอเที่ยวบิน
    for k in range(5): y=300+k*65; d.rectangle((1540,y,1700,y+36),fill=(250,200,60)); d.rectangle((1730,y,2000,y+36),fill=(200,210,230)); d.rectangle((2040,y,2260,y+36),fill=(120,220,140) if k==1 else (200,210,230))
    d.rectangle((0,1790,WW,WH),fill=(214,216,222))   # พื้นมันวาว
    for x in range(-600,WW,300): d.line((x,1790,x+500,WH),fill=(200,202,210),width=6)
    for y in (2000,2300,2650): d.line((0,y,WW,y),fill=(200,202,210),width=6)
    L=Image.new('RGBA',(WW,WH),(0,0,0,0)); ImageDraw.Draw(L).rectangle((0,1790,WW,2200),fill=(255,255,255,50)); im.alpha_composite(L.filter(ImageFilter.GaussianBlur(40)))
    d=ImageDraw.Draw(im)
    for k in range(4): x=150+k*170; d.rounded_rectangle((x,2000,x+150,2140),20,fill=(40,70,120),outline=O,width=6)   # เก้าอี้รอ
    return im
def cabin(tod):
    im=Image.new('RGBA',(WW,WH),(226,224,218,255)); d=ImageDraw.Draw(im)
    d.rectangle((0,0,WW,520),fill=(210,208,204)); d.rounded_rectangle((-50,300,WW+50,560),60,fill=(236,234,230),outline=O,width=8)   # ช่องเก็บของ
    for x in range(200,WW,600): d.rounded_rectangle((x,470,x+60,520),10,fill=(180,180,176))
    d.rounded_rectangle((1250,760,1950,1640),320,fill=(196,194,190),outline=O,width=12)   # ขอบหน้าต่าง
    d.rounded_rectangle((1310,820,1890,1580),280,fill=(140,190,240),outline=O,width=8)
    d.rectangle((0,2050,WW,WH),fill=(80,86,104))
    return im
def dorm_s(tod):
    im=bgs.dorm(tod); d=ImageDraw.Draw(im)
    bgs.calendar(d,1180,1100)
    d.rectangle((1950,1650,1990,2060),fill=(230,230,236),outline=O,width=6); d.ellipse((1840,1450,2100,1700),fill=(150,200,235),outline=O,width=8)   # พัดลม
    for k in range(4): d.line((1860,1500+k*55,2080,1500+k*55),fill=(90,110,130),width=4)
    d.rounded_rectangle((1150,1880,1450,2060),30,fill=(40,60,110),outline=O,width=6)   # กระเป๋า
    return im
def pepper_rows(d,im,y0=1640,seed=3):
    r=np.random.default_rng(seed)
    for row in range(10):
        y=y0+row**1.6*40; sc=0.22+row*0.13
        d.rectangle((0,y+6*sc,WW,y+40*sc),fill=(118,92,64))
        for x in np.arange(-60,WW+60,150*sc):
            xj=x+r.uniform(-8,8); w=95*sc
            d.ellipse((xj-w,y-w*1.5,xj+w,y+w*0.25),fill=(70+int(r.integers(0,30)),128+int(r.integers(0,26)),56),outline=(40,80,36),width=max(1,int(3*sc)))
            for q in range(3): fx=xj+r.uniform(-w*0.6,w*0.6); fy=y-r.uniform(0.2,1.1)*w; d.line((fx,fy,fx+3*sc,fy+34*sc),fill=(214,40,34),width=max(2,int(9*sc)))
def pepper_field(tod):
    im=bgs.sky(tod); bgs.mountains(im,tod,1450,seed=71); d=ImageDraw.Draw(im)
    for x in (200,620,1040): d.polygon([(x,1560),(x+340,1560),(x+300,1420),(x+40,1420)],fill=(240,242,246),outline=O)   # โรงเรือนไวนิลไกล ๆ
    bgs.farmhouse(d,1750,1580,0.5,(60,110,170))
    im=bgs.grass(im,1580,(140,118,82),seed=72).convert('RGBA'); d=ImageDraw.Draw(im)
    pepper_rows(d,im)
    if tod in('hot','noon','late_morning'):
        glow(im,1900,320,520,(255,250,215),230,120); glow(im,1900,320,1100,(255,240,190),90,220); d=ImageDraw.Draw(im); d.ellipse((1820,240,1980,400),fill=(255,253,235))
    return im
def field_shade(tod):
    im=pepper_field(tod); d=ImageDraw.Draw(im)
    d.rectangle((130,600,290,2330),fill=(96,70,50),outline=O,width=8)
    L=Image.new('RGBA',(WW,WH),(0,0,0,0)); ld=ImageDraw.Draw(L); r=np.random.default_rng(5)
    for _ in range(1500): x=260+r.normal(0,420); y=600+r.normal(0,190); s=r.uniform(50,110); g=int(r.integers(0,30)); ld.ellipse((x-s,y-s*0.7,x+s,y+s*0.7),fill=(50+g,112+g,46))
    im.alpha_composite(L)
    L=Image.new('RGBA',(WW,WH),(0,0,0,0)); ImageDraw.Draw(L).ellipse((-500,1950,1900,2700),fill=(20,40,20,110)); im.alpha_composite(L.filter(ImageFilter.GaussianBlur(40)))   # เงาร่มไม้
    d=ImageDraw.Draw(im); d.polygon([(120,2280),(1500,2280),(1580,2520),(60,2520)],fill=(60,120,190),outline=O)
    for x in range(120,1560,110): d.line((x,2280,x-30,2520),fill=(50,105,170),width=4)
    return im
def newhouse(tod):
    im=bgs.sky('morning'); bgs.mountains(im,'morning',1500,seed=81); im=bgs.grass(im,1800,(120,176,90),seed=82).convert('RGBA'); d=ImageDraw.Draw(im)
    d.rectangle((420,1080,1980,1800),fill=(250,246,236),outline=O,width=10); d.polygon([(300,1100),(1200,600),(2100,1100)],fill=(196,64,54),outline=O)
    for k in range(9): d.line((420+k*170,1100-k*0+0,1200,620),fill=(176,54,46),width=3) if False else None
    for y in range(700,1100,70): d.line((1200-(y-600)*1.8,y,1200+(y-600)*1.8,y),fill=(176,54,46),width=4)
    for x in (580,1560): d.rectangle((x,1250,x+260,1500),fill=(150,200,235),outline=O,width=8); d.line((x+130,1250,x+130,1500),fill=O,width=6)
    d.rectangle((1050,1300,1350,1800),fill=(150,104,70),outline=O,width=8); d.ellipse((1300,1540,1330,1570),fill=(240,200,90))
    for x in range(100,WW,140):   # ดอกไม้หน้าบ้าน
        c=[(240,90,110),(250,200,60),(250,250,250)][(x//140)%3]
        for k in range(5): a=k*1.2566; d.ellipse((x+math.cos(a)*16-12,1880+math.sin(a)*16-12,x+math.cos(a)*16+12,1880+math.sin(a)*16+12),fill=c)
        d.ellipse((x-8,1872,x+8,1888),fill=(250,220,80))
    d.rectangle((0,1950,WW,WH),fill=(150,190,110))
    glow(im,1200,800,900,(255,245,210),90,200)
    return im
bgs.BUILD.update({'thai_house':thai_house,'leak_room':leak_room,'thai_kitchen':thai_kitchen,'airport':airport,'cabin':cabin,'dorm_s':dorm_s,'pepper_field':pepper_field,'field_shade':field_shade,'newhouse':newhouse})
