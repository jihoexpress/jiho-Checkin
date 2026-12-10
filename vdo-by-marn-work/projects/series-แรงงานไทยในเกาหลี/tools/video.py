import subprocess, json, math, random, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R0='/tmp/claude-0/s/151178711689/scratchpad/'; D=R0+'render/story/'
LOGO=sys.argv[1]
F=R0+'fonts/package/files/kanit-%s-%s-normal.woff'
_fc={}
def fnt(s,w,z):
    k=(s,w,z)
    if k not in _fc: _fc[k]=ImageFont.truetype(F%(s,w),z,layout_engine=ImageFont.Layout.RAQM)
    return _fc[k]
W,H,FPS=1920,1080,30
NAVY=(27,38,79); RED=(200,16,32); CREAM=(250,244,232); WHITE=(255,255,255); INK=(40,40,50)
beats=json.load(open(D+'beats.json')); GAP=1.4
starts=[];t0=0.6
for b in beats: starts.append(t0); t0+=b['dur']+GAP
BODY_END=t0; END=5.0; DUR=BODY_END+END; N=int(DUR*FPS)
json.dump({'starts':starts,'body_end':BODY_END,'dur':DUR},open(D+'timeline.json','w'))
random.seed(5); np.random.seed(5)
def paper(col):
    a=np.full((H,W,3),col,np.float32)+np.random.normal(0,4,(H,W,1)); return Image.fromarray(np.clip(a,0,255).astype('uint8')).convert('RGBA')
# ---------- backgrounds
def bg_snow(night=False):
    im=paper((40,52,90) if night else (214,226,240)); d=ImageDraw.Draw(im)
    for x in range(-50,W,300):
        h=random.randint(250,450); d.rectangle((x,600-h,x+240,760),fill=(60,72,110) if night else (180,192,212))
        for wy in range(600-h+30,740,70):
            for wx in range(x+25,x+220,60): d.rectangle((wx,wy,wx+30,wy+40),fill=(250,210,120) if night and random.random()<0.6 else ((90,100,140) if night else (230,236,245)))
    d.rectangle((0,760,W,H),fill=(235,240,248) if not night else (200,210,230))
    if night:
        d.rectangle((1500,300,1515,760),fill=(30,30,40)); d.ellipse((1460,270,1560,330),fill=(250,230,150))
        L=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(L).polygon([(1510,320),(1300,1000),(1720,1000)],fill=(255,240,180,40)); im.alpha_composite(L)
    return im.filter(ImageFilter.GaussianBlur(1))
def bg_factory():
    im=paper((226,230,236)); d=ImageDraw.Draw(im)
    d.rectangle((0,0,W,420),fill=(205,212,222))
    for x in range(-40,W,300): d.rectangle((x,60,x+230,380),fill=(186,194,207)); d.rectangle((x+30,100,x+200,200),fill=(160,200,220))
    d.rectangle((0,730,W,790),fill=(120,128,142))
    for x in range(0,W,90): d.ellipse((x,740,x+45,785),fill=(90,96,110))
    d.rectangle((0,790,W,H),fill=(200,204,210))
    d.rectangle((60,420,330,730),fill=(70,110,150)); d.ellipse((150,560,240,650),fill=(230,190,60))
    d.rectangle((1580,440,1860,730),fill=(200,90,60)); d.rectangle((1610,470,1830,560),fill=(240,200,160))
    return im.filter(ImageFilter.GaussianBlur(1))
def bg_room():
    im=paper((240,226,204)); d=ImageDraw.Draw(im)
    d.rectangle((0,780,W,H),fill=(200,170,130))
    d.rectangle((1380,140,1760,500),fill=(190,210,235)); d.line((1570,140,1570,500),fill=(240,226,204),width=10); d.line((1380,320,1760,320),fill=(240,226,204),width=10)
    for k in range(40): x=1380+random.random()*380; y=140+random.random()*360; d.ellipse((x,y,x+8,y+8),fill=WHITE)
    d.line((160,200,700,200),fill=(120,100,80),width=6)
    for x,c in [(220,(230,120,120)),(330,(120,160,220)),(440,(240,220,120)),(560,(150,200,150))]: d.polygon([(x,205),(x+70,205),(x+60,330),(x+10,330)],fill=c)
    d.rounded_rectangle((120,800,700,900),20,fill=(110,140,190)); d.rounded_rectangle((140,780,300,830),18,fill=WHITE)
    d.rectangle((1100,560,1260,780),fill=(90,90,100)); d.ellipse((1140,600,1220,680),fill=(170,170,180))
    return im.filter(ImageFilter.GaussianBlur(1))
def bg_shop():
    im=paper((252,236,240)); d=ImageDraw.Draw(im)
    for y in (170,350,530):
        d.rectangle((80,y+120,1840,y+140),fill=(210,180,190))
        for x in range(100,1820,70):
            c=random.choice([(250,190,200),(200,220,250),(255,240,200),(210,240,220),(240,210,250)]); h=random.randint(60,110)
            d.rounded_rectangle((x,y+120-h,x+50,y+120),10,fill=c); d.rectangle((x+10,y+120-h-14,x+40,y+120-h),fill=(240,240,245))
    d.rectangle((0,800,W,H),fill=(235,215,220)); d.rectangle((1150,640,1840,820),fill=(240,240,245)); d.rectangle((1150,640,1840,665),fill=(230,150,170))
    return im.filter(ImageFilter.GaussianBlur(1))
def bg_thai():
    im=paper((250,230,190)); d=ImageDraw.Draw(im)
    d.rectangle((0,0,W,H),fill=(200,150,100))
    for x in range(0,W,60): d.line((x,0,x,800),fill=(180,130,85),width=4)
    d.rectangle((1300,150,1700,520),fill=(170,210,150)); d.rectangle((1290,140,1710,160),fill=(130,90,60)); d.line((1500,150,1500,520),fill=(130,90,60),width=8)
    d.rectangle((0,800,W,H),fill=(160,110,70))
    return im.filter(ImageFilter.GaussianBlur(1))
BG={'snow':bg_snow(),'night':bg_snow(True),'factory':bg_factory(),'room':bg_room(),'shop':bg_shop(),'thai':bg_thai()}
# ---------- people
SK={'keng':(214,160,118),'thong':(196,140,98),'park':(236,196,160),'mom':(206,150,110),'pae':(222,170,128),'staff':(240,205,175)}
def person(d,cx,top,sc,who,expr='normal',t=0,arm=None,talk=False):
    s=lambda v:v*sc; sk=SK[who]
    body={'keng':(110,110,118),'thong':(60,100,170),'park':(176,160,110),'mom':(240,170,190),'pae':(245,205,60),'staff':(250,250,252)}[who]
    hw=s(132) if who=='thong' else s(120); hy=top+s(140); bw=s(250) if who=='thong' else s(200)
    d.rounded_rectangle((cx-bw/2,hy+s(110),cx+bw/2,hy+s(520)),s(70),fill=body)
    if who=='keng':
        for sx in (-1,1): d.rounded_rectangle((cx+sx*s(25) if sx>0 else cx-bw/2+s(10),hy+s(150),cx+bw/2-s(10) if sx>0 else cx-s(25),hy+s(500)),s(40),fill=NAVY)
    if who=='thong':
        for yy in (s(330),s(400)): d.rectangle((cx-bw/2+s(8),hy+yy,cx+bw/2-s(8),hy+yy+s(18)),fill=(220,225,120))
    if who=='park':
        d.line((cx-s(40),hy+s(120),cx,hy+s(260),cx+s(40),hy+s(120)),fill=(200,40,40),width=int(s(8))); d.ellipse((cx-s(18),hy+s(250),cx+s(18),hy+s(286)),fill=(210,210,215))
    if who=='mom':
        for k in range(6): x=cx-bw/2+s(30)+k*s(30); y=hy+s(200)+(k%2)*s(80); d.ellipse((x,y,x+s(26),y+s(26)),fill=(250,230,120))
    if who=='staff': d.rounded_rectangle((cx-s(80),hy+s(170),cx+s(80),hy+s(500)),s(20),fill=(230,150,170))
    if arm=='up': d.line((cx+bw/2-s(20),hy+s(200),cx+bw/2+s(60),hy-s(120)),fill=body,width=int(s(60))); d.ellipse((cx+bw/2+s(30),hy-s(170),cx+bw/2+s(100),hy-s(100)),fill=sk)
    if arm=='point': d.line((cx+bw/2-s(20),hy+s(220),cx+bw/2+s(200),hy+s(150)),fill=body,width=int(s(55))); d.ellipse((cx+bw/2+s(180),hy+s(120),cx+bw/2+s(240),hy+s(180)),fill=sk)
    if arm=='pat': d.line((cx-bw/2+s(20),hy+s(220),cx-bw/2-s(160),hy+s(120)),fill=body,width=int(s(55))); d.ellipse((cx-bw/2-s(200),hy+s(90),cx-bw/2-s(130),hy+s(160)),fill=sk)
    if arm=='phone': d.line((cx+bw/2-s(30),hy+s(260),cx+bw/2+s(70),hy+s(120)),fill=body,width=int(s(55))); d.rounded_rectangle((cx+bw/2+s(40),hy-s(20),cx+bw/2+s(130),hy+s(150)),s(12),fill=INK)
    d.ellipse((cx-hw,hy-hw,cx+hw,hy+hw),fill=sk)
    hair=(25,25,30)
    if who=='keng': d.chord((cx-hw-s(4),hy-hw-s(10),cx+hw+s(4),hy+hw*0.6),180,360,fill=hair); d.polygon([(cx-s(30),hy-hw+s(10)),(cx+hw,hy-s(30)),(cx+hw,hy-hw*0.6)],fill=hair)
    elif who=='thong': d.chord((cx-hw-s(4),hy-hw-s(8),cx+hw+s(4),hy+hw*0.5),180,360,fill=(30,30,30)); d.chord((cx-hw-s(4),hy-hw*0.4,cx-hw+s(30),hy+s(10)),90,270,fill=(150,150,150)); d.chord((cx+hw-s(30),hy-hw*0.4,cx+hw+s(4),hy+s(10)),270,90,fill=(150,150,150))
    elif who=='park': d.chord((cx-hw-s(14),hy-hw-s(20),cx+hw+s(14),hy+hw*0.7),180,360,fill=WHITE,outline=(200,200,205),width=3); d.rectangle((cx-hw-s(30),hy-s(18),cx+hw+s(30),hy+s(2)),fill=WHITE)
    elif who=='mom': d.chord((cx-hw-s(6),hy-hw-s(10),cx+hw+s(6),hy+hw*0.5),180,360,fill=(40,35,35)); d.ellipse((cx-s(55),hy-hw-s(80),cx+s(55),hy-hw+s(20)),fill=(40,35,35))
    elif who=='pae': d.chord((cx-hw-s(6),hy-hw-s(8),cx+hw+s(6),hy+hw*0.6),180,360,fill=(30,25,25)); d.chord((cx-hw-s(30),hy-hw-s(50),cx+hw+s(30),hy-s(10)),180,360,fill=(215,195,160)); d.rounded_rectangle((cx+hw-s(10),hy-s(30),cx+hw+s(40),hy+s(160)),s(25),fill=(30,25,25))
    elif who=='staff': d.chord((cx-hw-s(6),hy-hw-s(10),cx+hw+s(6),hy+hw*0.9),180,360,fill=(70,45,35)); d.rectangle((cx-hw-s(6),hy-s(10),cx-hw+s(26),hy+s(110)),fill=(70,45,35)); d.rectangle((cx+hw-s(26),hy-s(10),cx+hw+s(6),hy+s(110)),fill=(70,45,35))
    ey=hy-s(5); ex=s(45)
    blink=(t*1.0+cx*0.001)%3.3<0.12
    if expr=='mask':
        d.ellipse((cx-hw+s(10),hy-hw+s(30),cx+hw-s(10),hy+hw-s(5)),fill=(250,250,252))
        for sx in (-1,1): d.ellipse((cx+sx*ex-s(20),ey-s(16),cx+sx*ex+s(20),ey+s(16)),fill=INK)
        d.ellipse((cx-s(20),hy+s(50),cx+s(20),hy+s(75)),fill=(120,40,50))
    else:
        if expr in('laugh','happy'):
            for sx in (-1,1): d.arc((cx+sx*ex-s(18),ey-s(12),cx+sx*ex+s(18),ey+s(16)),200,340,fill=INK,width=int(s(7)))
        elif blink: 
            for sx in (-1,1): d.line((cx+sx*ex-s(12),ey,cx+sx*ex+s(12),ey),fill=INK,width=int(s(6)))
        else:
            r=s(16) if expr=='shock' else s(10)
            for sx in (-1,1): d.ellipse((cx+sx*ex-r,ey-r,cx+sx*ex+r,ey+r),fill=INK)
        if who=='keng':
            for sx in (-1,1): d.ellipse((cx+sx*ex-s(30),ey-s(30),cx+sx*ex+s(30),ey+s(30)),outline=INK,width=int(s(5)))
            d.line((cx-s(15),ey,cx+s(15),ey),fill=INK,width=int(s(5)))
        if expr in('blush','happy','laugh') and who!='thong':
            for sx in (-1,1): d.ellipse((cx+sx*s(72)-s(22),hy+s(25),cx+sx*s(72)+s(22),hy+s(50)),fill=(240,140,140))
        if who=='thong': d.chord((cx-s(45),hy+s(30),cx+s(45),hy+s(70)),180,360,fill=(30,30,30))
        my=hy+s(60); op=talk and int(t*9)%2==0
        if expr=='shock': d.ellipse((cx-s(20),my-s(8),cx+s(20),my+s(30)),fill=(120,40,50))
        elif expr=='laugh' or op: d.chord((cx-s(32),my-s(18),cx+s(32),my+s(30)),0,180,fill=(120,40,50))
        elif expr in('smile','happy','blush'): d.arc((cx-s(30),my-s(20),cx+s(30),my+s(20)),20,160,fill=INK,width=int(s(6)))
        else: d.line((cx-s(20),my,cx+s(20),my),fill=INK,width=int(s(6)))
        if expr=='laugh' and who=='mom':
            for sx in (-1,1): d.ellipse((cx+sx*s(80)-s(8),ey+s(20),cx+sx*s(80)+s(8),ey+s(50)),fill=(120,180,230))
# ---------- text
def runs(tx):
    out=[];cur='';th=None
    for ch in tx:
        if ch==' ': cur+=ch; continue
        isth='฀'<=ch<='๿'
        if th is None: th=isth
        if isth!=th: out.append((th,cur));cur='';th=isth
        cur+=ch
    out.append((bool(th),cur)); return out
def twidth(tx,size,w=700): return sum(fnt('thai' if th else 'latin',w,size).getlength(s) for th,s in runs(tx))
def text(img,tx,y,size,col,w=700,alpha=1.0,stroke=0,scol=NAVY,x=None,anchor_center=True):
    if alpha<=0: return
    parts=[(fnt('thai' if th else 'latin',w,size),s) for th,s in runs(tx)]
    ws=[f.getlength(s) for f,s in parts]; xx=(W-sum(ws))/2 if x is None else (x-sum(ws)/2 if anchor_center else x)
    L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
    for (f,s),wd in zip(parts,ws): d.text((xx,y),s,font=f,fill=col+(int(255*alpha),),anchor='ls',stroke_width=stroke,stroke_fill=scol+(int(255*alpha),)); xx+=wd
    img.alpha_composite(L)
def ease(x): x=max(0,min(1,x)); return 1-(1-x)**3
def bubble(img,cx,cy,tx,size=64,col=WHITE,tcol=NAVY,alpha=1):
    w=twidth(tx,size)+80; L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
    d.rounded_rectangle((cx-w/2,cy-size,cx+w/2,cy+size*0.6),40,fill=col+(int(240*alpha),),outline=NAVY+(int(255*alpha),),width=5)
    img.alpha_composite(L); text(img,tx,cy+size*0.25,size,tcol,700,alpha,x=cx)
# subtitles chunks
def chunks(tx,maxc=34):
    words=tx.split(' '); out=[];cur=''
    for w_ in words:
        if len(cur)+len(w_)+1>maxc and cur: out.append(cur); cur=w_
        else: cur=(cur+' '+w_).strip()
    if cur: out.append(cur)
    return out
SUBS=[]
for b,s0 in zip(beats,starts):
    cs=chunks(b['text']); tot=sum(len(c) for c in cs); t=s0
    for c in cs: d_=b['dur']*len(c)/tot; SUBS.append((t,t+d_,c)); t+=d_
logo=Image.open(LOGO).convert('RGBA')
from PIL import ImageChops
bgw=Image.new('RGB',logo.size,WHITE); m=ImageChops.difference(logo.convert('RGB'),bgw).convert('L').point(lambda v:255 if v>18 else int(v*14)); logo.putalpha(m); logo=logo.crop(logo.getbbox())
flakes=[[random.uniform(0,W),random.uniform(0,H),random.uniform(3,8),random.uniform(50,130),random.uniform(0,6)] for _ in range(110)]
def snow(img,t,a=1):
    L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
    for fx,fy,r,sp,ph in flakes:
        y=(fy+sp*t)%(H+20)-10; x=fx+15*math.sin(ph+t)
        d.ellipse((x-r,y-r,x+r,y+r),fill=(255,255,255,int(220*a)))
    img.alpha_composite(L)
# ---------- scenes
def scene(i,t,lt,img):
    d=ImageDraw.Draw(img)
    if i==0:
        person(d,960,330,0.9,'keng','happy',t,'up'); 
    elif i==1:
        person(d,600,280,0.85,'park','normal',t,'point'); person(d,1300,330,0.85,'keng','shock' if int(lt*1.5)%2 else 'normal',t)
        for k in range(3):
            a=ease((lt-0.6*k)/0.3)
            if a>0: bubble(img,[1000,1500,1150][k],[220,260,120][k],'ปัลลี!',58,alpha=a)
    elif i==2:
        person(d,600,330,0.85,'keng','shock' if lt>1.2 else 'normal',t)
        a=ease((lt-0.8)/0.4); ph=Image.new('RGBA',(W,H),(0,0,0,0)); dp=ImageDraw.Draw(ph)
        dp.rounded_rectangle((1050,140,1520,960),50,fill=INK+(int(255*a),)); dp.rounded_rectangle((1075,190,1495,910),30,fill=(240,244,250,int(255*a)))
        img.alpha_composite(ph)
        if lt>1.2:
            a2=ease((lt-1.2)/0.3); pill=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(pill).rounded_rectangle((1100,300,1470,520),24,fill=WHITE+(int(255*a2),),outline=(200,200,210,int(255*a2)),width=3); img.alpha_composite(pill)
            text(img,'เงินเดือนเข้า!',380,48,NAVY,700,a2,x=1285); text(img,'₩ ???,000,000' if False else '000,000,000',470,52,RED,700,a2,x=1285)
    elif i==3:
        person(d,1250,300,0.9,'thong','smile',t,'pat'); person(d,700,350,0.82,'keng','happy' if lt>3 else 'normal',t)
    elif i==4:
        person(d,420,380,0.8,'keng','smile',t)
        for k,(x,y,r) in enumerate([(620,420,18),(680,350,28),(760,270,40)]): d.ellipse((x-r,y-r,x+r,y+r),fill=WHITE,outline=NAVY,width=4)
        a=ease((lt-0.5)/0.5); cl=Image.new('RGBA',(W,H),(0,0,0,0)); dc=ImageDraw.Draw(cl); dc.ellipse((820,60,1820,820),fill=WHITE+(int(255*a),),outline=NAVY+(int(255*a),),width=6); img.alpha_composite(cl)
        if a>0.5:
            inner=BG['thai'].resize((W//2,H//2)); mk=Image.new('L',inner.size,0); ImageDraw.Draw(mk).ellipse((40,40,inner.size[0]-40,inner.size[1]-40),fill=255); img.paste(inner,(860,95),mk)
            d=ImageDraw.Draw(img); person(d,1320,250,0.5,'mom','laugh' if lt>4 else 'smile',t)
    elif i==5:
        person(d,1500,330,0.82,'staff','smile',t); person(d,650,350,0.82,'keng','normal',t,talk=lt>3)
        d.rounded_rectangle((820,620,1000,760),10,fill=(245,235,200),outline=INK,width=3)
    elif i==6:
        person(d,1450,330,0.82,'staff','happy',t,'point'); person(d,750,350,0.82,'keng','mask' if lt>1.0 else 'shock',t)
        for k in range(6):
            a=(math.sin(t*5+k)+1)/2; x=600+k*60; y=330+(k%3)*40; d.text((x,y),'✦',font=fnt('latin',400,40),fill=(240,200,80)) if False else d.ellipse((x,y,x+14,y+14),fill=(250,220,120))
    elif i==7:
        x=200+lt*130; person(d,x,380,0.75,'keng','mask',t)
        a=ease((lt-2.5)/0.6)
        if a>0: d.rounded_rectangle((1500-a*120,520,1600-a*120,900),40,fill=(70,70,90)); d.ellipse((1490-a*120,420,1610-a*120,540),fill=(70,70,90))
    elif i==8:
        person(d,330,330,0.82,'keng','mask',t); person(d,1000,360+ease((lt-0.6)/0.3)*80,0.82,'thong','shock',t)
        if lt>0.4: bubble(img,1000,230,'ผี!!',80,alpha=ease((lt-0.4)/0.2),tcol=RED)
        d=ImageDraw.Draw(img); d.ellipse((1180,800,1300,860),fill=(240,240,240)); d.chord((1180,790,1300,880),0,180,fill=(230,120,60))
        if lt>3.5:
            person(d,1600,330,0.8,'pae','happy',t,'phone')
            text(img,'LIVE',300,34,WHITE,700,1,x=1760); d.rounded_rectangle((1715,262,1805,312),10,outline=RED,width=0)
            L=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(L).rounded_rectangle((1710,265,1810,312),10,fill=RED); img.alpha_composite(L); text(img,'LIVE',302,34,WHITE,700,1,x=1760)
    elif i in (9,10):
        bx0,by0=760,560; d.rectangle((bx0,by0,bx0+400,by0+300),fill=(200,150,90),outline=(150,100,60),width=5)
        if i==9:
            d.polygon([(bx0,by0),(bx0-80,by0-90),(bx0+150,by0-60)],fill=(215,165,105)); d.polygon([(bx0+400,by0),(bx0+480,by0-90),(bx0+250,by0-60)],fill=(215,165,105))
            person(d,400,330,0.72,'keng','happy',t); person(d,1500,300,0.74,'thong','laugh',t); person(d,1150,250,0.6,'pae','happy',t)
            items=[(lambda: (d.rectangle((830,480,930,560),fill=WHITE,outline=INK,width=3),d.ellipse((860,495,900,535),fill=(250,250,252),outline=INK,width=2))),
                   (lambda: (d.ellipse((990,470,1050,530),fill=(230,60,70)),d.polygon([(1005,470),(1020,450),(1035,470)],fill=(60,160,80)))),
                   (lambda: (d.rectangle((1080,470,1150,540),fill=(250,240,150)),))]
            for k,f in enumerate(items):
                if lt>1.5+k*2.2: f()
        else:
            d.rectangle((bx0,by0+130,bx0+400,by0+170),fill=(220,200,160))
            L=logo.resize((200,int(logo.height*200/logo.width))); img.alpha_composite(L,(bx0+100,by0+20)); d=ImageDraw.Draw(img)
            person(d,450,330,0.8,'keng','happy',t,'up')
    elif i==11:
        d.rounded_rectangle((560,60,1360,1020),60,fill=INK); 
        inner=BG['thai'].crop((300,0,1100,960)).resize((740,900)); img.paste(inner,(590,90)); d=ImageDraw.Draw(img)
        person(d,960,260,0.9,'mom','laugh' if lt>2.5 else 'smile',t,talk=lt>6)
        if lt>1.5: d.rectangle((1080,560,1260,760),fill=WHITE,outline=INK,width=4); d.ellipse((1130,590,1210,670),fill=(250,250,252),outline=INK,width=2); [d.ellipse((1150+k*30,615,1162+k*30,627),fill=INK) for k in (0,1)]
    elif i==12:
        person(d,960,330,0.9,'keng','happy',t,'up')
        a=ease((lt-4)/0.6)
        if a>0: text(img,'ฮวาอิททิง!',230,120,RED,700,a,8,WHITE)
OUTDOOR={0:'snow',7:'night',12:'snow'}
SBG={0:'snow',1:'factory',2:'room',3:'factory',4:'room',5:'shop',6:'shop',7:'night',8:'room',9:'room',10:'room',11:'room',12:'snow'}
def endcard(t):
    img=Image.new('RGBA',(W,H),WHITE+(255,)); a=ease(t/0.6); sc=0.7+0.3*a
    lw=int(560*sc); L=logo.resize((lw,int(logo.height*lw/logo.width))); 
    if a<1: L.putalpha(L.getchannel('A').point(lambda v:int(v*a)))
    img.alpha_composite(L,((W-lw)//2-330+0,int(540-L.height/2)))
    a1=ease((t-0.8)/0.5); text(img,'ส่งความคิดถึง ไทย - เกาหลี',470,70,RED,700,a1,x=1300)
    a2=ease((t-1.3)/0.5)
    if a2>0:
        P=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(P).rounded_rectangle((930,540,1670,650),55,fill=NAVY+(int(255*a2),)); img.alpha_composite(P)
        text(img,'Facebook: บ้านส่งของเกาหลี',615,54,WHITE,600,a2,x=1300)
    text(img,'ทักแชตเพจได้เลย',740,44,NAVY,600,ease((t-1.9)/0.5),x=1300)
    return img
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','20','-preset','veryfast',D+'video.mp4'],stdin=subprocess.PIPE)
for fi in range(N):
    t=fi/FPS
    if t>=BODY_END: p.stdin.write(endcard(t-BODY_END).convert('RGB').tobytes()); continue
    i=max([k for k,s in enumerate(starts) if s-0.6<=t] or [0]); lt=t-(starts[i]-0.6)
    nxt=starts[i+1]-0.6 if i+1<len(starts) else BODY_END; ln=nxt-(starts[i]-0.6)
    img=BG[SBG[i]].copy(); scene(i,t,lt,img)
    if SBG[i] in('snow','night'): snow(img,t)
    if i==4 and lt>0: pass
    z=1+0.05*lt/ln; zw,zh=int(W/z),int(H/z); img=img.crop(((W-zw)//2,(H-zh)//2,(W-zw)//2+zw,(H-zh)//2+zh)).resize((W,H),Image.BILINEAR)
    # header
    hd=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(hd).rounded_rectangle((40,36,520,106),35,fill=RED+(235,)); img.alpha_composite(hd)
    text(img,'ฮวาอิททิง! เล่าเรื่อง',86,40,WHITE,700,1,x=280)
    text(img,'ภาพประกอบและเสียงพากย์ AI',60,26,NAVY,600,0.8,x=1700)
    if i==0:
        a=ease((lt-0.3)/0.5); text(img,'เงินเดือนแรกของผม',230,96,NAVY,700,a,8,WHITE)
    for s,e,c in SUBS:
        if s<=t<e:
            band=Image.new('RGBA',(W,H),(0,0,0,0)); w=twidth(c,54)+80; ImageDraw.Draw(band).rounded_rectangle(((W-w)/2,958,(W+w)/2,1040),20,fill=(20,26,50,190)); img.alpha_composite(band)
            text(img,c,1016,54,WHITE,700,1)
    fa=max(0,1-lt/0.3)
    if fa>0: img.alpha_composite(Image.new('RGBA',(W,H),CREAM+(int(255*fa),)))
    p.stdin.write(img.convert('RGB').tobytes())
p.stdin.close(); p.wait()
print('dur',DUR)
