# ฉากชุดซีรีส์ "ตั๋วขาไป...แต่ไม่ได้กลับบ้าน" (SET-xx ใน bible): หมู่บ้านมุมสูง, ในบ้าน, หน้าโรงเรียน, ไซต์ก่อสร้าง, ตลาดเย็น, งานเลี้ยงกลางคืน, ใต้ต้นไม้หน้าบ้าน, สำนักงานจัดหางาน, ถนนดินกลางทุ่ง
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import bgs, bgs2, bgs5
WW,WH,G=bgs.WW,bgs.WH,bgs.GROUND; O=(22,20,28); glow=bgs2.glow; planks=bgs5.planks; banana=bgs5.banana; kf=bgs5.kf
NIGHT=('night','late')
def tree(im,cx,cy,rx=420,ry=300,trunk=(96,70,48),seed=5,col=(64,122,54),base=None):
    d=ImageDraw.Draw(im)
    if base: d.polygon([(cx-50,base),(cx+50,base),(cx+34,cy),(cx-34,cy)],fill=trunk,outline=O)
    L=Image.new('RGBA',im.size,(0,0,0,0)); ld=ImageDraw.Draw(L); r=np.random.default_rng(seed)
    for _ in range(int(rx*ry/220)):
        x=cx+r.normal(0,rx*0.55); y=cy+r.normal(0,ry*0.5); s=r.uniform(40,90); g=int(r.integers(-18,22))
        ld.ellipse((x-s,y-s*0.7,x+s,y+s*0.7),fill=(col[0]+g,col[1]+g,col[2]+g))
    im.alpha_composite(L)
def chickens(d,pts):
    for x,y,f in pts:
        d.ellipse((x-46,y-40,x+46,y+20),fill=(250,246,236) if f>0 else (176,96,50),outline=O,width=4)
        d.ellipse((x+f*30-20,y-74,x+f*30+20,y-34),fill=(250,246,236) if f>0 else (176,96,50),outline=O,width=4)
        d.polygon([(x+f*48,y-58),(x+f*66,y-52),(x+f*48,y-46)],fill=(240,180,40)); d.ellipse((x+f*26-8,y-88,x+f*26+8,y-70),fill=(220,40,40))
        d.line((x-12,y+18,x-14,y+44),fill=(220,160,40),width=5); d.line((x+12,y+18,x+14,y+44),fill=(220,160,40),width=5)
def lamp_night(im,cx,cy,r=700):
    im.alpha_composite(Image.new('RGBA',im.size,(10,14,40,70))); glow(im,cx,cy,r,(255,190,110),130,160)
def village(tod):
    # มุมสูง: ทุ่งนาเป็นแปลง ๆ บ้านไม้หลังเล็กกลางภาพ
    im=bgs.sky(tod); bgs.mountains(im,tod,820,seed=71); d=ImageDraw.Draw(im)
    d.rectangle((0,900,WW,WH),fill=(118,160,84)); r=np.random.default_rng(9)
    for row in range(9):
        y0=900+row**1.55*30; y1=900+(row+1)**1.55*30; n=4+row
        for c in range(n+1):
            x0=-200+c*(WW+400)/n+(row%2)*80; x1=x0+(WW+400)/n
            g=int(r.integers(-14,16)); col=(118+g,170+g,80+g) if (row+c)%3 else (150+g,182+g,88+g)
            d.polygon([(x0+8,y0+4),(x1-8,y0+4),(x1-8+row*6,y1-4),(x0+8+row*6,y1-4)],fill=col)
            d.line((x0+8+row*6,y1-2,x1-8+row*6,y1-2),fill=(160,140,96),width=3+row)   # คันนา
    # ถนนดิน
    d.polygon([(1150,900),(1230,900),(1700,WH),(1000,WH)],fill=(190,160,112))
    # บ้านไม้หลังเล็ก มุมสูง
    hx,hy=760,1700
    d.polygon([(hx,hy),(hx+520,hy),(hx+520,hy+260),(hx,hy+260)],fill=(122,86,56),outline=O)
    for k in range(4): d.line((hx+100+k*110,hy+260,hx+100+k*110,hy+400),fill=(96,66,42),width=18)
    bgs5.zinc_roof(d,[(hx-60,hy+20),(hx+40,hy-200),(hx+480,hy-200),(hx+580,hy+20)])
    d.rectangle((hx-160,hy+400,hx+700,hy+640),fill=(160,132,94))
    chickens(d,[(hx+120,hy+560,1),(hx+300,hy+590,-1),(hx+430,hy+540,1)])
    for bx,by,s in ((560,1650,0.7),(1420,1560,0.6),(1560,1900,0.8),(300,2000,0.9)): banana(d,bx,by,by+340*s,s)
    tree(im,1900,1300,300,200,seed=73,base=1520); tree(im,260,1250,260,180,seed=74,base=1440)
    glow(im,1950,300,500,(255,236,180),120,160)
    return im
def house_in(tod):
    # ในบ้านไม้หลังเดิม (หลังเดียวกับ leak_room) ตอนเช้าแห้ง ๆ / กลางคืนตะเกียงไฟ
    im=Image.new('RGBA',(WW,WH),(110,80,52,255)); d=ImageDraw.Draw(im)
    planks(d,0,560,WW,2050,(124,90,58),seed=12)
    d.rectangle((0,0,WW,560),fill=(92,86,84))
    for x in range(0,WW,60): d.line((x,0,x,560),fill=(70,66,64),width=6)
    d.rectangle((0,520,WW,580),fill=(80,56,36),outline=O,width=6)
    for hx,hy in ((560,300),(1240,220),(1860,330)): d.ellipse((hx-30,hy-14,hx+30,hy+14),fill=(70,62,60))   # รอยรั่ว (ปะไว้)
    night=tod in NIGHT
    d.rectangle((1500,800,2050,1350),fill=(30,40,70) if night else (190,226,240),outline=O,width=14); d.line((1775,800,1775,1350),fill=O,width=10)
    if not night: d.polygon([(1510,1180),(1700,1080),(2040,1150),(2040,1340),(1510,1340)],fill=(120,176,90))
    bgs.calendar(d,300,900); bgs.photo(d,700,860)
    d.rectangle((960,880,1280,1020),fill=(240,236,226),outline=O,width=5)   # ใบประกาศเกียรติบัตรลูก
    d.ellipse((1080,900,1160,980),outline=(220,170,40),width=6)
    d.rectangle((0,2050,WW,WH),fill=(140,104,68)); d.line((0,2050,WW,2050),fill=O,width=8)
    for y in range(2110,WH,80): d.line((0,y,WW,y),fill=(122,90,58),width=4)
    if night: lamp_night(im,1200,1500,900)
    else:
        L=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(L).polygon([(1500,820),(2050,820),(1500,2700),(600,2700)],fill=(255,236,180,60)); im.alpha_composite(L.filter(ImageFilter.GaussianBlur(40)))
    return im
def school(tod):
    im=bgs.sky(tod); bgs.mountains(im,tod,1350,seed=91); im=bgs.grass(im,1700,(126,170,90),seed=92).convert('RGBA'); d=ImageDraw.Draw(im)
    d.rectangle((300,1050,2100,1650),fill=(246,226,150),outline=O,width=8); d.polygon([(220,1060),(1200,820),(2180,1060)],fill=(200,80,60),outline=O)
    for k in range(6): x=420+k*280; d.rectangle((x,1200,x+170,1420),fill=(160,206,230),outline=O,width=6)
    d.rectangle((0,1650,WW,1720),fill=(240,240,236),outline=O,width=5)   # รั้ว
    for x in range(0,WW,120): d.rectangle((x,1560,x+20,1650),fill=(240,240,236),outline=O,width=3)
    d.rectangle((760,1380,840,1960),fill=(236,236,236),outline=O,width=6); d.rectangle((1560,1380,1640,1960),fill=(236,236,236),outline=O,width=6)   # ประตูโรงเรียน
    d.rounded_rectangle((700,1280,1700,1420),20,fill=(40,80,150),outline=O,width=8)
    d.text((1200,1350),'โรงเรียน',font=kf(600,78),fill=(255,255,255),anchor='mm')
    d.line((2200,700,2200,1960),fill=(220,220,220),width=16)   # เสาธง
    for k,c in enumerate([(200,30,40),(250,250,250),(30,40,120),(250,250,250),(200,30,40)]): d.rectangle((2210,720+k**0+k*36,2450,756+k*36),fill=c)
    tree(im,200,1100,260,220,seed=93,base=1660)
    d.rectangle((0,1960,WW,WH),fill=(190,170,130)); d.line((0,1960,WW,1960),fill=O,width=6)
    return im
def construct(tod):
    im=bgs.sky(tod); bgs.mountains(im,tod,1450,seed=101); im=bgs.grass(im,1800,(140,150,90),seed=102).convert('RGBA'); d=ImageDraw.Draw(im)
    # บ้านกำลังสร้าง: เสาปูน คาน ผนังอิฐครึ่ง ๆ นั่งร้านไม้ไผ่
    for x in (420,980,1540,2060): d.rectangle((x,900,x+80,1950),fill=(196,196,190),outline=O,width=6)
    d.rectangle((380,880,2140,960),fill=(190,190,184),outline=O,width=6)
    for row in range(11):
        y=1950-row*70; x1=1540 if row<8 else 1240
        for x in range(500,x1,150): d.rectangle((x+(row%2)*75,y-66,x+150+(row%2)*75-6,y),fill=(196,98,62),outline=(140,70,46),width=3)
    for x in (300,700,1300,1900,2250):
        d.line((x,700,x,1960),fill=(196,170,100),width=16);
    for y in (1100,1450,1800): d.line((250,y,2300,y-20),fill=(196,170,100),width=14)
    d.polygon([(1600,1960),(1820,1700),(2060,1960)],fill=(214,190,140),outline=O)   # กองทราย
    for k in range(3):
        for j in range(4-k): x=200+j*130+k*65; y=1960-k*60; d.rectangle((x,y-58,x+124,y),fill=(196,98,62),outline=O,width=4)   # กองอิฐ
    d.rectangle((0,1960,WW,WH),fill=(176,150,110)); d.line((0,1960,WW,1960),fill=O,width=6)
    for x in range(-200,WW,200): d.line((x,1960,x-100,WH),fill=(160,136,98),width=4)
    return im
def market(tod):
    im=bgs.sky(tod); im=bgs.grass(im,1500,(150,140,120),seed=111).convert('RGBA'); d=ImageDraw.Draw(im)
    for k,(c,c2) in enumerate([((220,60,60),(250,250,250)),((60,120,200),(250,250,250)),((240,170,40),(250,250,250)),((60,150,90),(250,250,250))]):
        x=-100+k*640
        for j in range(8): d.polygon([(x+j*80,900),(x+j*80+80,900),(x+j*80+90,1080),(x+j*80-10,1080)],fill=c if j%2 else c2,outline=O)
        d.rectangle((x+40,1080,x+60,1900),fill=(110,80,60)); d.rectangle((x+580,1080,x+600,1900),fill=(110,80,60))
        d.rectangle((x,1500,x+640,1600),fill=(150,110,70),outline=O,width=6)
        items=[[(230,60,50),(250,200,60),(90,160,60)],[(240,240,236),(200,150,100),(250,220,170)],[(240,140,40),(250,220,60),(200,60,40)],[(80,170,70),(120,190,90),(60,140,60)]][k]
        for q in range(10): xx=x+70+q*54; d.ellipse((xx-30,1460-(q%2)*14,xx+30,1510-(q%2)*14),fill=items[q%3],outline=O,width=3)
        if k==1:   # แผงรองเท้านักเรียน
            for q in range(5): xx=x+110+q*100; d.chord((xx-40,1380,xx+40,1450),180,360,fill=(24,24,28),outline=O,width=3)
    if tod in ('sunset','golden','night','late'):
        for k in range(16): x=80+k*150; glow(im,x,1110,60,(255,210,120),160,20); d=ImageDraw.Draw(im); d.ellipse((x-14,1096,x+14,1124),fill=(255,236,170))
    d=ImageDraw.Draw(im); d.rectangle((0,1960,WW,WH),fill=(120,116,110)); d.line((0,1960,WW,1960),fill=O,width=6)
    return im
def party(tod):
    im=bgs.sky('night'); im.alpha_composite(Image.new('RGBA',im.size,(8,10,30,170))); bgs.mountains(im,'night',1400,seed=121); im=bgs.grass(im,1750,(70,90,60),seed=122).convert('RGBA'); d=ImageDraw.Draw(im)
    planks(d,1500,1000,2400,1700,(100,74,50),seed=8); d.polygon([(1400,1020),(1950,760),(2500,1020)],fill=(90,84,80),outline=O)
    tree(im,300,900,320,240,seed=123,col=(40,70,40),base=1760)
    d=ImageDraw.Draw(im)
    for k in range(3): d.line((0,820+k*60,WW,900+k*40),fill=(40,40,40),width=3)
    cols=[(255,90,90),(255,220,80),(90,200,255),(140,255,140),(255,140,230)]
    for k in range(3):
        for j in range(30): x=j*84; y=820+k*60+(80-k*20)*(x/WW)+math.sin(x/140)*20; glow(im,x,y,26,cols[(j+k)%5],180,10)
    d=ImageDraw.Draw(im)
    for x in (600,1500): d.rectangle((x,1880,x+600,1940),fill=(220,226,236),outline=O,width=5); [d.line((x+q,1940,x+q,2060),fill=O,width=8) for q in (40,560)]   # โต๊ะพับ
    d.rectangle((2020,1620,2240,1960),fill=(30,30,34),outline=O,width=6); [d.ellipse((2060,1650+q*150,2200,1790+q*150),fill=(60,60,66),outline=O,width=5) for q in (0,1)]   # ลำโพง
    d.rectangle((0,1960,WW,WH),fill=(90,80,66)); d.line((0,1960,WW,1960),fill=O,width=6)
    glow(im,1200,2000,1100,(255,190,120),60,200)
    return im
def yard_tree(tod):
    im=bgs5.thai_house(tod if tod!='hot' else 'late_morning'); d=ImageDraw.Draw(im)
    L=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(L).ellipse((-400,2050,2600,2800),fill=(20,40,20,90)); im.alpha_composite(L.filter(ImageFilter.GaussianBlur(50)))
    d=ImageDraw.Draw(im); d.polygon([(330,2100),(470,2100),(420,300),(380,300)],fill=(96,70,48),outline=O)
    tree(im,600,260,900,380,seed=131,col=(56,118,50))
    d=ImageDraw.Draw(im)
    d.rectangle((900,2120,1900,2180),fill=(196,170,110),outline=O,width=6)   # แคร่ไม้ไผ่
    for x in range(920,1900,60): d.line((x,2122,x,2178),fill=(170,146,92),width=4)
    for x in (940,1860): d.rectangle((x,2180,x+30,2380),fill=(170,146,92),outline=O,width=4)
    return im
def office(tod):
    im=Image.new('RGBA',(WW,WH),(226,230,226,255)); d=ImageDraw.Draw(im)
    d.rectangle((0,0,WW,1960),fill=(232,236,230)); d.rectangle((0,1300,WW,1960),fill=(200,214,206))
    d.rectangle((200,500,1000,1100),fill=(250,250,246),outline=O,width=8)   # บอร์ดประกาศ
    d.text((600,580),'ประชาสัมพันธ์',font=kf(600,70),fill=(30,60,120),anchor='mm')
    for k in range(4): x=260+(k%2)*370; y=660+(k//2)*210; d.rectangle((x,y,x+320,y+180),fill=[(255,236,170),(200,230,250),(250,210,210),(210,240,210)][k],outline=O,width=4); [d.line((x+30,y+40+q*34,x+290,y+40+q*34),fill=(120,120,130),width=6) for q in range(4)]
    d.rectangle((1300,560,2200,860),fill=(40,80,150),outline=O,width=8); d.text((1750,710),'ยื่นเอกสาร ตามคิว',font=kf(600,72),fill=(255,255,255),anchor='mm')
    d.rectangle((1200,1500,2400,1640),fill=(196,170,130),outline=O,width=8); d.rectangle((1200,1640,2400,1960),fill=(170,146,108),outline=O,width=8)   # เคาน์เตอร์
    d.rectangle((1500,1300,1800,1500),fill=(60,64,74),outline=O,width=6); d.rectangle((1520,1320,1780,1480),fill=(150,190,220))   # จอคอม
    for x in (200,520,840): d.rounded_rectangle((x,1700,x+260,1800),16,fill=(60,110,180),outline=O,width=5); d.line((x+40,1800,x+40,1960),fill=O,width=10); d.line((x+220,1800,x+220,1960),fill=O,width=10)
    d.rectangle((0,1960,WW,WH),fill=(214,210,200)); d.line((0,1960,WW,1960),fill=O,width=6)
    for x in range(0,WW,240): d.line((x,1960,x-200,WH),fill=(196,192,182),width=4)
    return im
def village_road(tod):
    im=bgs.sky(tod); bgs.mountains(im,tod,1350,seed=141); im=bgs.grass(im,1600,(110,166,80),seed=142).convert('RGBA'); d=ImageDraw.Draw(im)
    for k in range(6): y=1620+k*70; d.line((0,y,WW,y),fill=(130,180,92),width=6)   # แถวข้าว
    for x in range(150,WW,700): d.rectangle((x,950,x+24,1900),fill=(150,140,130),outline=O,width=4); d.line((x-60,990,x+84,990),fill=O,width=8)   # เสาไฟ
    d.line((0,1000,WW,1010),fill=(40,40,40),width=3); d.line((0,1030,WW,1040),fill=(40,40,40),width=3)
    for bx,s in ((400,0.9),(1300,0.7),(2100,1.0)): banana(d,bx,1500,1900,s)
    d.rectangle((0,1960,WW,2700),fill=(196,166,118)); d.line((0,1960,WW,1960),fill=O,width=6)   # ถนนดินแดง
    for x in range(0,WW,160): d.ellipse((x,2100+(x%3)*90,x+60,2120+(x%3)*90),fill=(176,146,100))
    d.rectangle((0,2700,WW,WH),fill=(110,160,80))
    return im
bgs.BUILD.update({'village':village,'house_in':house_in,'school':school,'construct':construct,'market':market,'party':party,'yard_tree':yard_tree,'office':office,'village_road':village_road})
