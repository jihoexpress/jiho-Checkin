# ฉากใหม่ "น้ำพริกแม่": โรงอาหารโรงงาน, สายพานโรงงาน, ถนนนิคมอุตสาหกรรม, จุดรับพัสดุในไทย, โต๊ะอาหารเกาหลีในฝัน
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import bgs, bgs2
WW,WH=bgs.WW,bgs.WH; O=(22,20,28); glow=bgs2.glow
_FK='/tmp/claude-0/s/151178711689/scratchpad/fonts/package/files/kanit-thai-%d-normal.woff'
def kf(w,z): return ImageFont.truetype(_FK%w,z,layout_engine=ImageFont.Layout.RAQM)
def wall(col,seed=1):
    im=Image.new('RGBA',(WW,WH),col+(255,)); a=np.asarray(im).astype(np.float32); n=bgs.noise(WH,WW,40,seed)[...,None]; a[...,:3]*=0.93+0.1*n
    return Image.fromarray(a.clip(0,255).astype('uint8'))
def canteen(tod):
    im=wall((222,226,224),3); d=ImageDraw.Draw(im)
    for x in range(0,WW,300): d.line((x,0,x,1700),fill=(205,210,208),width=4)
    for k in range(4): d.rectangle((150+k*560,200,550+k*560,600),fill=(170,210,235),outline=O,width=10); d.line((350+k*560,200,350+k*560,600),fill=O,width=6)
    for k in range(5): d.rectangle((200+k*450,120,420+k*450,150),fill=(250,250,240)); glow(im,310+k*450,160,180,(255,255,235),60,80); d=ImageDraw.Draw(im)
    d.rectangle((0,1700,WW,WH),fill=(196,200,196)); d.line((0,1700,WW,1700),fill=O,width=8)
    for x in range(0,WW,200): d.line((x,1700,x-300,WH),fill=(180,184,180),width=3)
    # เคาน์เตอร์ตักอาหาร
    d.rectangle((150,1050,2250,1250),fill=(190,196,204),outline=O,width=10); d.rectangle((150,1000,2250,1050),fill=(150,156,166),outline=O,width=8)
    for k in range(6):
        cx=330+k*340; d.rectangle((cx-130,1000,cx+130,1060),fill=(120,120,126),outline=O,width=5)
        d.ellipse((cx-115,1010,cx+115,1050),fill=[(200,60,40),(230,180,60),(70,140,70),(240,230,210),(120,70,40),(200,100,60)][k])
    d.rectangle((1500,700,2200,930),fill=(40,60,90),outline=O,width=8)
    d.text((1850,815),'오늘의 메뉴',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',60) if False else kf(700,60),fill=(255,255,255),anchor='mm') if False else None
    for k in range(3): d.line((1560,760+k*60,2140,760+k*60),fill=(200,210,230),width=6)
    d.rectangle((0,1960,WW,2030),fill=(236,236,232),outline=O,width=8)   # โต๊ะยาว
    for k in range(6): x=150+k*400; d.rounded_rectangle((x,1925,x+220,1965),10,fill=(200,205,210),outline=O,width=4)
    return im
def factory(tod):
    im=wall((180,186,192),5); d=ImageDraw.Draw(im)
    for x in range(0,WW,400): d.rectangle((x,0,x+60,1650),fill=(150,156,164),outline=O,width=6)
    d.rectangle((0,0,WW,90),fill=(120,126,134)); 
    for k in range(4): d.rectangle((150+k*600,150,500+k*600,180),fill=(250,250,240)); glow(im,325+k*600,190,220,(255,255,240),60,90); d=ImageDraw.Draw(im)
    for k in range(3): d.rectangle((200+k*800,500,600+k*800,1100),fill=(110,130,150),outline=O,width=10); d.rectangle((260+k*800,560,540+k*800,760),fill=(40,60,80)); d.ellipse((380+k*800,850,420+k*800,890),fill=(80,220,90)); d.ellipse((440+k*800,850,480+k*800,890),fill=(230,60,50))
    d.rectangle((0,1650,WW,WH),fill=(150,156,150)); d.line((0,1650,WW,1650),fill=O,width=8)
    d.rectangle((0,2440,WW,2480),fill=(240,200,40)); 
    for x in range(0,WW,120): d.polygon([(x,2440),(x+60,2440),(x+20,2480),(x-40,2480)],fill=(30,30,30))
    # สายพาน
    d.rectangle((0,1880,WW,1990),fill=(60,62,70),outline=O,width=10); d.rectangle((0,1990,WW,2040),fill=(90,94,100),outline=O,width=6)
    for x in range(100,WW,400): d.rectangle((x,2040,x+50,2380),fill=(110,114,120),outline=O,width=6)
    return im
def ind_road(tod):
    im=bgs.sky(tod); im=im.convert('RGBA'); d=ImageDraw.Draw(im)
    for k,(x,w,h) in enumerate([(100,600,700),(800,500,900),(1400,700,600),(2000,500,800)]):
        y=1700-h; d.rectangle((x,y,x+w,1700),fill=(170,176,186),outline=O,width=8); d.rectangle((x,y,x+w,y+60),fill=(80,110,150))
        for i in range(w//120):
            for j in range((h-150)//150): d.rectangle((x+30+i*120,y+110+j*150,x+90+i*120,y+180+j*150),fill=(120,160,200),outline=O,width=3)
    d.rectangle((1250,600,1310,1100),fill=(150,150,156),outline=O,width=6); 
    d.rectangle((0,1700,WW,2150),fill=(110,140,100)); d.rectangle((0,2150,WW,2450),fill=(60,60,66))
    for x in range(0,WW,260): d.rectangle((x,2290,x+140,2310),fill=(230,220,150))
    d.rectangle((0,2450,WW,WH),fill=(100,130,90))
    for x in range(100,WW,600): bgs.pole(d,x,1500,2150)
    return im
def parcel_shop(tod):
    im=wall((246,236,214),7); d=ImageDraw.Draw(im)
    d.rectangle((0,1750,WW,WH),fill=(200,180,150)); d.line((0,1750,WW,1750),fill=O,width=8)
    for y in range(1800,WH,90): d.line((0,y,WW,y),fill=(185,165,135),width=3)
    # ชั้นกล่อง
    d.rectangle((1500,500,2300,1500),fill=(150,110,70),outline=O,width=10)
    for j in range(3):
        d.rectangle((1500,820+j*330,2300,850+j*330),fill=(120,84,52))
        for i in range(4): w=150+(i*37+j*23)%60; d.rectangle((1540+i*190,820+j*330-w,1540+i*190+w,820+j*330),fill=(205,160,105),outline=O,width=5)
    # ป้ายร้าน (เป็นธรรมชาติ ไม่ใหญ่)
    d.rounded_rectangle((250,300,1250,520),30,fill=(27,38,79),outline=O,width=8)
    d.text((750,375),'บ้านส่งของเกาหลี',font=kf(700,84),fill=(255,255,255),anchor='mm'); d.text((750,465),'จุดรับพัสดุ ไทย ⇄ เกาหลี'.replace(' ⇄ ',' - '),font=kf(500,46),fill=(255,214,40),anchor='mm')
    # เคาน์เตอร์ + ตาชั่ง
    d.rectangle((200,1500,1400,1780),fill=(230,230,226),outline=O,width=10); d.rectangle((200,1460,1400,1500),fill=(60,90,150),outline=O,width=6)
    d.rectangle((900,1380,1250,1460),fill=(90,90,96),outline=O,width=6); d.rectangle((960,1395,1100,1440),fill=(120,200,140))
    d.rectangle((300,1300,600,1460),fill=(40,40,46),outline=O,width=6); d.rectangle((320,1320,580,1420),fill=(150,190,230))   # คอมพิวเตอร์
    glow(im,1200,900,900,(255,240,200),60,160)
    return im
def kfeast(tod):
    im=bgs2.dream(tod).copy(); d=ImageDraw.Draw(im)
    d.rectangle((0,1700,WW,WH),fill=(120,70,40)); d.rectangle((200,1650,2200,1760),fill=(150,90,50),outline=O,width=10)
    # เตาย่าง + จาน
    d.ellipse((900,1500,1500,1700),fill=(60,60,66),outline=O,width=10)
    for k in range(5): d.rounded_rectangle((960+k*100,1560,1040+k*100,1620),14,fill=(200,90,70),outline=O,width=4)
    for cx,c in ((400,(240,150,50)),(700,(200,40,30)),(1700,(240,200,80)),(2000,(90,160,80))):
        d.ellipse((cx-150,1580,cx+150,1700),fill=(250,250,248),outline=O,width=8); d.ellipse((cx-110,1595,cx+110,1675),fill=c)
    return im
bgs.BUILD.update({'canteen':canteen,'factory':factory,'ind_road':ind_road,'parcel_shop':parcel_shop,'kfeast':kfeast})
