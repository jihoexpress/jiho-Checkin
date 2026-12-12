# คลิปตัวอย่าง 10 วิ "สไตล์หลัก" (เรียนเทคนิคจากคลิปต้นแบบ ไม่ลอกตัวละคร/เรื่อง)
# ภาพ: เซลเชด ขอบดำ กลางคืนโทนน้ำเงิน + แสงสีจุดเด่น · ตัวละครหัวกลมสีซีด ตาโต-ลูกตาเล็ก แสดงอารมณ์ชัด
# ตัดต่อ: ช็อตสั้น ~1.5-2.5 วิ กล้องขยับตลอด ตัดตรงกลางประโยค ซับทีละวลีสั้น · เสียง: พากย์แบ่งวลี+เสียงหายใจ เสียงประกอบถี่
import sys, os, math, json, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
A=sys.argv[1]; OUTF=sys.argv[2]; MODE=sys.argv[3] if len(sys.argv)>3 else 'render'
W,H,FPS,DUR=1080,1920,30,10.0
CW,CH=1620,2880                      # โลกของแต่ละช็อต (1.5 เท่า)
INK=(22,20,28); SKIN=(232,228,218); SKD=(196,194,200); HAIR=(26,24,30); JK=(58,120,110); JKD=(40,88,82)
VO=json.load(open(A+'voice.json'))
TL={'n1':0.15,'n2':4.25,'b1':6.0,'n3':7.55}
CH_={'n1':['ตีสอง...','ที่เกาหลี','ผมนอนไม่หลับอีกแล้ว'],'n2':['จู่ ๆ','โทรศัพท์ก็สว่างขึ้น'],'b1':['ของจากแม่!'],'n3':['กลิ่นบ้าน...','มาถึงแล้ว']}
SHOTS=[(0.0,2.3,'wide'),(2.3,4.2,'tired'),(4.2,5.85,'phone'),(5.85,7.25,'shock'),(7.25,10.0,'box')]
FK='/tmp/claude-0/s/151178711689/scratchpad/fonts/package/files/kanit-%s-%d-normal.woff'
_f={}
def font(w,z,sc='thai'):
    if (w,z,sc) not in _f: _f[(w,z,sc)]=ImageFont.truetype(FK%(sc,w),z,layout_engine=ImageFont.Layout.RAQM)
    return _f[(w,z,sc)]
def runs(tx):
    o=[]
    for ch in tx:
        k='thai' if 0x0E00<=ord(ch)<=0x0E7F else ('latin' if ch!=' ' else (o[-1][0] if o else 'thai'))
        if o and o[-1][0]==k: o[-1][1]+=ch
        else: o.append([k,ch])
    return o
def text_img(tx,z,col=(255,255,255),stroke=8,w=800):
    rs=runs(tx); wd=sum(font(w,z,k).getlength(t) for k,t in rs)+stroke*2+20; hh=int(z*1.9)+stroke*2
    im=Image.new('RGBA',(int(wd),hh),(0,0,0,0)); d=ImageDraw.Draw(im); x=10+stroke; b=int(z*1.25)+stroke
    for k,t in rs: f=font(w,z,k); d.text((x,b),t,font=f,fill=col,anchor='ls',stroke_width=stroke,stroke_fill=(10,10,14)); x+=f.getlength(t)
    bb=im.getbbox(); return im.crop((0,max(0,bb[1]-6),im.width,min(im.height,bb[3]+6)))
def ease(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def mouth_amp(k,t):
    t0=TL[k]; e=VO[k]['env']; i=int((t-t0)*30)
    return e[i] if 0<=i<len(e) else 0
def talk_at(t,ks): return max([mouth_amp(k,t) for k in ks]+[0])
# ---------------- ใบหน้า (หัวใจของสไตล์) ----------------
def head(d,cx,cy,r,emo,talk=0.0,blink=0.0,look=(0,0),t=0.0):
    ow=max(4,int(r*0.035))
    # หัวกลม + แรเงาด้านข้างแบบเซล
    d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=SKIN,outline=INK,width=ow)
    d.chord((cx-r+ow,cy-r+ow,cx+r-ow,cy+r-ow),300,60,fill=SKD)
    d.ellipse((cx-r*0.93,cy-r*0.95,cx+r*0.78,cy+r*0.93),fill=SKIN)
    # ผมยุ่ง ๆ (ทรงของเราเอง: ผมตั้งปลายแหลม + ปอยปรกหน้า)
    pts=[]
    for i in range(15):
        a=math.pi*(1.05+0.9*i/14); rr=r*(1.08 if i%2==0 else 0.9)
        pts.append((cx+math.cos(a)*rr,cy+math.sin(a)*rr-r*0.06))
    d.polygon([(cx-r*1.0,cy-r*0.05)]+pts+[(cx+r*1.0,cy-r*0.05),(cx+r*0.6,cy-r*0.45),(cx+r*0.25,cy-r*0.3),(cx,cy-r*0.5),(cx-r*0.35,cy-r*0.32),(cx-r*0.7,cy-r*0.5)],fill=HAIR,outline=INK)
    ex=r*0.36; ey=cy+r*0.08; lx,ly=look
    E=emo
    for s in(-1,1):
        x=cx+s*ex
        if E=='happy':   # ตาโค้งยิ้ม + น้ำตาคลอ
            d.arc((x-r*0.2,ey-r*0.16,x+r*0.2,ey+r*0.14),200,340,fill=INK,width=int(ow*1.6))
            ph=(t*0.9+s*0.3)%1; d.ellipse((x-r*0.05,ey+r*0.06+ph*r*0.35,x+r*0.05,ey+r*0.2+ph*r*0.35),fill=(150,210,250),outline=INK,width=2)
        else:
            sw=r*(0.2 if E!='shock' else 0.24); sh=r*(0.25 if E!='shock' else 0.3)
            d.ellipse((x-sw,ey-sh,x+sw,ey+sh),fill=(255,255,255),outline=INK,width=int(ow*1.5))
            pr=r*(0.055 if E!='shock' else 0.035)
            px=x+lx*sw*0.4; py=ey+ly*sh*0.4+(r*0.05 if E=='tired' else 0)
            d.ellipse((px-pr,py-pr,px+pr,py+pr),fill=INK)
            lid=blink if E!='tired' else max(0.48,blink)
            if lid>0:   # เปลือกตาบนตก (เหนื่อย/ง่วง/กะพริบ)
                d.chord((x-sw-2,ey-sh-2,x+sw+2,ey+sh+2),180,360,fill=SKIN) if lid>=0.5 else None
                yl=ey-sh+2*sh*lid*(0.5 if lid<0.5 else 1)*(1 if lid<0.5 else 0.5)
                d.line((x-sw*0.95,ey-sh*(1-2*lid) if lid<0.5 else ey,x+sw*0.95,ey-sh*(1-2*lid) if lid<0.5 else ey),fill=INK,width=int(ow*1.6))
            if E=='tired':  # ถุงใต้ตา
                d.arc((x-sw*0.9,ey+sh*0.6,x+sw*0.9,ey+sh*1.35),20,160,fill=(150,140,150),width=max(2,ow-1))
        # คิ้ว: เหนื่อย=ตกปลาย, ตกใจ=ยกสูงโค้ง, ดีใจ=โค้งขึ้น
        by=ey-r*0.42
        if E=='tired': d.line((x-s*r*0.2,by-r*0.02,x+s*r*0.2,by+r*0.08),fill=INK,width=int(ow*2))
        elif E=='shock': d.arc((x-r*0.2,by-r*0.2,x+r*0.2,by+r*0.06),200,340,fill=INK,width=int(ow*2))
        else: d.arc((x-r*0.2,by-r*0.12,x+r*0.2,by+r*0.1),205,335,fill=INK,width=int(ow*2))
    d.arc((cx-r*0.05,cy+r*0.3,cx+r*0.05,cy+r*0.4),90,270,fill=INK,width=max(2,ow-1))   # จมูกเล็ก
    if E in('happy','shock'):
        for s in(-1,1): d.ellipse((cx+s*r*0.55-r*0.1,cy+r*0.38,cx+s*r*0.55+r*0.1,cy+r*0.46),fill=(240,160,170))
    my=cy+r*0.6; o=talk
    if E=='shock' or o>0.12:   # ปากอ้า: ฟันบน + ลิ้นชมพู
        mw=r*(0.26+0.06*o); mh=r*(0.12+0.26*max(o,0.6 if E=='shock' else 0))
        d.ellipse((cx-mw,my-mh*0.45,cx+mw,my+mh),fill=(70,22,30),outline=INK,width=ow)
        d.chord((cx-mw*0.8,my-mh*0.45+ow,cx+mw*0.8,my+mh*0.3),180,360,fill=(250,250,245))
        d.chord((cx-mw*0.7,my+mh*0.2,cx+mw*0.7,my+mh*0.95),0,180,fill=(235,120,135))
    elif E=='happy': d.chord((cx-r*0.28,my-r*0.14,cx+r*0.28,my+r*0.22),0,180,fill=(70,22,30),outline=INK,width=ow); d.chord((cx-r*0.24,my-r*0.12,cx+r*0.24,my),0,180,fill=(250,250,245))
    else: d.arc((cx-r*0.16,my,cx+r*0.16,my+r*0.16),200,340,fill=INK,width=ow)   # ปากบึ้งเล็ก ๆ
    if E=='shock':   # หยดเหงื่อใหญ่
        sx,sy=cx+r*0.85,cy-r*0.55; d.ellipse((sx-r*0.12,sy,sx+r*0.12,sy+r*0.26),fill=(120,200,240),outline=INK,width=ow); d.polygon([(sx-r*0.1,sy+r*0.08),(sx+r*0.1,sy+r*0.08),(sx,sy-r*0.14)],fill=(120,200,240))
        d.line((sx-r*0.1,sy+r*0.08,sx,sy-r*0.14,sx+r*0.1,sy+r*0.08),fill=INK,width=ow)
def body(d,cx,top,r,pose,t):
    ow=max(4,int(r*0.035)); bw=r*0.95
    d.rounded_rectangle((cx-bw,top,cx+bw,top+r*1.9),int(r*0.45),fill=JK,outline=INK,width=ow)
    d.rounded_rectangle((cx+bw*0.15,top+ow*2,cx+bw-ow*2,top+r*1.9-ow*2),int(r*0.35),fill=JKD)   # แรเงาซีกขวา
    d.line((cx,top+r*0.25,cx,top+r*1.85),fill=INK,width=ow)
    d.polygon([(cx-r*0.35,top),(cx,top+r*0.35),(cx+r*0.35,top)],fill=(225,225,220),outline=INK)
    # แขนยาวเส้นหนา (เส้นเดียวแบบเส้นก๋วยเตี๋ยว)
    if pose=='hug':
        for s in(-1,1): d.line((cx+s*bw*0.9,top+r*0.4,cx+s*bw*0.5,top+r*1.2,cx-s*bw*0.3,top+r*1.35),fill=INK,width=int(r*0.14),joint='curve')
    else:
        for s in(-1,1): d.line((cx+s*bw*0.9,top+r*0.4,cx+s*bw*1.2,top+r*1.0,cx+s*bw*0.7,top+r*1.55),fill=INK,width=int(r*0.14),joint='curve')
# ---------------- ฉาก ----------------
def room_bg():
    im=Image.new('RGB',(CW,CH),(46,52,92)); d=ImageDraw.Draw(im)
    d.polygon([(0,1950),(CW,1950),(CW,CH),(0,CH)],fill=(62,58,86)); d.line((0,1950,CW,1950),fill=INK,width=7)
    for x in range(0,CW,160): d.line((x,1950,x-260,CH),fill=(52,48,74),width=4)
    d.rectangle((160,560,820,1260),fill=(24,30,70),outline=INK,width=10); d.ellipse((560,660,700,800),fill=(250,245,220),outline=INK,width=5)
    d.line((490,560,490,1260),fill=INK,width=10); d.line((160,910,820,910),fill=INK,width=10)
    for k in range(6): d.rectangle((1100+k*62,1240-(k%2)*10,1150+k*62,1330),fill=[(200,60,50),(230,180,60)][k%2],outline=INK,width=4)
    d.rectangle((1060,1330,1500,1360),fill=(90,70,60),outline=INK,width=6)
    d.ellipse((1180,520,1360,700),fill=(230,230,225),outline=INK,width=7); d.line((1270,610,1270,550),fill=INK,width=6); d.line((1270,610,1320,630),fill=INK,width=6)
    d.rounded_rectangle((700,2150,1560,2420),40,fill=(150,150,175),outline=INK,width=8)       # ฟูก
    d.rounded_rectangle((1240,2100,1520,2200),40,fill=(200,200,215),outline=INK,width=6)      # หมอน
    d.rectangle((120,2050,560,2380),fill=(170,125,80),outline=INK,width=8); d.rectangle((120,2050,560,2110),fill=(190,145,95),outline=INK,width=6)   # กล่องพัสดุ
    d.rectangle((300,2050,380,2380),fill=(205,200,190)); d.rectangle((150,2160,300,2260),fill=(245,245,240),outline=INK,width=4)
    return im
def light(arr,cx,cy,rad,col,k):
    yy,xx=np.ogrid[0:arr.shape[0],0:arr.shape[1]]; m=np.clip(1-np.sqrt((xx-cx)**2+(yy-cy)**2)/rad,0,1)**1.6*k
    arr+= m[...,None]*np.array(col,np.float32)
def shaft(arr,poly,col,k):
    M=Image.new('L',(arr.shape[1],arr.shape[0]),0); ImageDraw.Draw(M).polygon(poly,fill=255); M=M.filter(ImageFilter.GaussianBlur(30))
    arr+= (np.asarray(M,np.float32)/255*k)[...,None]*np.array(col,np.float32)
BG=None
def world(kind,t,lt):
    global BG
    if BG is None: BG=room_bg()
    if kind=='wide':
        im=BG.copy(); d=ImageDraw.Draw(im)
        bob=math.sin(t*2)*4; body(d,1100,1700+bob,230,'hug',t); head(d,1100,1520+bob,230,'tired',0,0.5,(-0.6,0.3),t)
        d.rounded_rectangle((900,2280,970,2400),12,fill=(20,20,26),outline=INK,width=5)  # มือถือบนฟูก (ยังมืด)
        a=np.asarray(im,np.float32); shaft(a,[(160,1260),(820,1260),(1300,2500),(450,2600)],(70,90,150),0.9); light(a,630,730,500,(60,70,110),0.6)
        return a
    if kind=='tired':
        im=Image.new('RGB',(CW,CH),(30,34,66)); d=ImageDraw.Draw(im)
        d.rectangle((0,0,520,1500),fill=(36,42,84)); d.line((520,0,520,1500),fill=INK,width=8)
        body(d,830,1820,560,'hug',t)
        bl=1.0 if (lt%1.6)>1.48 else 0.0
        head(d,830,1380,560,'tired',talk_at(t,['n1']),bl,(-0.5,0.5),t)
        a=np.asarray(im,np.float32); light(a,200,1200,1200,(60,80,140),0.7)
        return a
    if kind=='phone':
        im=Image.new('RGB',(CW,CH),(46,44,70)); d=ImageDraw.Draw(im)
        d.rounded_rectangle((-100,1700,CW+100,CH),40,fill=(120,120,145),outline=INK,width=8)
        on=lt>0.25; sx=math.sin(t*90)*8 if 0.25<lt<0.9 else 0
        x0,y0=430+sx,760
        d.rounded_rectangle((x0,y0,x0+760,y0+1420),80,fill=(18,18,24),outline=INK,width=12)
        d.rounded_rectangle((x0+36,y0+80,x0+724,y0+1340),46,fill=(232,238,248) if on else (10,10,14))
        if on:   # แจ้งเตือนบนจอมือถือ
            k=min(1,(lt-0.3)/0.15) if lt>0.3 else 0
            if k>0:
                n=Image.new('RGBA',(660,230),(0,0,0,0)); dn=ImageDraw.Draw(n)
                dn.rounded_rectangle((0,0,659,229),36,fill=(255,255,255,255),outline=INK,width=5); dn.rounded_rectangle((26,50,146,170),26,fill=(176,128,82))
                t1=text_img('แจ้งเตือน',32,(110,110,120),0,500); t2=text_img('พัสดุจากแม่',52,(20,20,26),0,700); t3=text_img('มาถึงแล้ว',40,(40,40,50),0,600)
                n.alpha_composite(t1,(170,22)); n.alpha_composite(t2,(168,72)); n.alpha_composite(t3,(170,148))
                im.paste(n,(int(x0+50),int(y0+260-(1-k)*50)),n)
        a=np.asarray(im,np.float32)
        if on: light(a,x0+380,y0+700,1200,(140,170,200),min(1,(lt-0.25)/0.15)*0.7)
        return a
    if kind=='shock':
        im=Image.new('RGB',(CW,CH),(26,26,44)); d=ImageDraw.Draw(im)
        body(d,810,1780,580,'open',t)
        emo='shock'; head(d,810,1300,580,emo,talk_at(t,['b1']),0,(0,-0.2),t)
        a=np.asarray(im,np.float32); light(a,810,2600,1500,(170,190,215),0.55)   # แสงมือถือจากด้านล่าง
        return a
    if kind=='box':
        im=Image.new('RGB',(CW,CH),(40,40,70)); d=ImageDraw.Draw(im)
        d.rectangle((0,1900,CW,CH),fill=(62,58,86)); d.line((0,1900,CW,1900),fill=INK,width=7)
        body(d,810,1260,420,'open',t); head(d,810,900,420,'happy',talk_at(t,['n3'])*0.0,0,(0,0.3),t)
        bx0,by0=260,1780; d.rectangle((bx0,by0,bx0+1100,by0+700),fill=(176,128,82),outline=INK,width=10)
        k=ease((t-7.3)/0.5)
        d.polygon([(bx0,by0),(bx0-260*k,by0-160*k),(bx0+500,by0-160*k),(bx0+550,by0)],fill=(196,146,96),outline=INK)
        d.polygon([(bx0+1100,by0),(bx0+1100+260*k,by0-160*k),(bx0+600,by0-160*k),(bx0+550,by0)],fill=(196,146,96),outline=INK)
        if k>0.5:   # ของจากบ้าน (ไม่มีแบรนด์จริง)
            for i,(c,w_) in enumerate([((200,50,40),170),((240,200,70),150),((90,150,80),160),((230,120,40),150),((245,240,225),170)]):
                xx=bx0+120+i*190; d.rounded_rectangle((xx,by0-110,xx+w_*0.9,by0+60),18,fill=c,outline=INK,width=6)
        for s in(-1,1): d.line((810+s*380,1400,810+s*480,1600,bx0+550+s*420,by0+20),fill=INK,width=58,joint='curve')
        a=np.asarray(im,np.float32); light(a,bx0+550,by0+40,1300,(255,150,60),0.85*k)    # แสงอุ่นจากกล่อง
        return a
# ---------------- กล้อง: ขยับตลอด ----------------
def cam(kind,lt,d_):
    k=lt/d_
    if kind=='wide': z=1.0+0.18*ease(k); cx=CW/2+60*k; cy=CH/2+120*k
    elif kind=='tired': z=1.05+0.08*k; cx=CW/2-40*k; cy=CH/2-30*k
    elif kind=='phone': z=1.1+0.25*ease(k); cx=CW/2+10; cy=CH/2-180+60*k; z+= (0.04*math.sin(lt*70) if 0.25<lt<0.6 else 0)
    elif kind=='shock':
        sn=0.22*(1-math.exp(-lt*14))*(1+0.25*math.exp(-lt*6)*math.cos(lt*25))   # ซูมกระแทก + เด้งนิด ๆ
        z=1.0+sn; cx=CW/2; cy=CH/2-120*sn
    else: z=1.3-0.3*ease(k); cx=CW/2; cy=CH/2-60
    cw=CW/z; ch=CH/z; return (cx-cw/2,cy-ch/2,cx+cw/2,cy+ch/2)
LOGO=Image.open('/home/user/jiho-Checkin/vdo-by-marn-work/business/logo.jpg').convert('RGBA').resize((120,120),Image.LANCZOS)
lm=Image.new('L',(120,120),0); ImageDraw.Draw(lm).ellipse((0,0,119,119),fill=255); LOGO.putalpha(lm)
AIL=text_img('ภาพประกอบและเสียงพากย์สร้างด้วย AI',26,stroke=3,w=500)
SUBC={}
def sub_at(t):
    for k,t0 in TL.items():
        d_=VO[k]['dur']; chs=CH_[k]
        if t0<=t<t0+d_+0.25:
            L=[len(c) for c in chs]; tot=sum(L); acc=0
            for c,l in zip(chs,L):
                acc+=l
                if t<t0+d_*acc/tot+0.05 or c==chs[-1]: return c
    return None
def frame(t):
    for i,(a,b,kind) in enumerate(SHOTS):
        if a<=t<b: break
    lt=t-a; arr=world(kind,t,lt)
    arr=np.clip(arr,0,255).astype(np.uint8); im=Image.fromarray(arr)
    box=cam(kind,lt,b-a); fr=im.crop(tuple(int(v) for v in box)).resize((W,H),Image.BICUBIC).convert('RGBA')
    # ขอบมืดรอบภาพ + เกรนบาง ๆ
    a=np.asarray(fr.convert('RGB'),np.float32)
    global VIG
    if 'VIG' not in globals():
        yy,xx=np.mgrid[0:H,0:W]; globals()['VIG']=np.clip(1-0.42*(((xx-W/2)/(W*0.62))**2+((yy-H/2)/(H*0.62))**2),0.45,1)[...,None]
    a=a*VIG+np.random.default_rng(int(t*30)).normal(0,3.5,(H,W,1))
    fr=Image.fromarray(np.clip(a,0,255).astype(np.uint8)).convert('RGBA')
    c=sub_at(t)
    if c:
        if c not in SUBC: SUBC[c]=text_img(c,68)
        s=SUBC[c]; fr.alpha_composite(s,(int(W/2-s.width/2),1480))
    fr.alpha_composite(LOGO,(W-120-30,H-120-110)); fr.alpha_composite(AIL,(int(W/2-AIL.width/2),H-80))
    if t>8.9:
        k=min(1,(t-8.9)/0.2); s=text_img('บ้านส่งของเกาหลี',60,(255,214,60),8,800)
        s2=s.resize((max(1,int(s.width*(0.6+0.4*k))),max(1,int(s.height*(0.6+0.4*k))))); fr.alpha_composite(s2,(int(W/2-s2.width/2),300))
    return fr.convert('RGB')
if MODE=='stills':
    ts=[1.0,3.0,4.9,6.3,8.0,9.5]; ims=[frame(x).resize((360,640)) for x in ts]; sh=Image.new('RGB',(360*len(ims),640))
    for i,im in enumerate(ims): sh.paste(im,(i*360,0))
    sh.save(A+'stills.png'); sys.exit()
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','19','-preset','medium',A+'video.mp4'],stdin=subprocess.PIPE)
for i in range(int(DUR*FPS)): p.stdin.write(frame(i/FPS).tobytes())
p.stdin.close(); p.wait()
# ---------------- เสียง: บรรยากาศมืด → ความอบอุ่น, เสียงประกอบถี่, พากย์เด่น ----------------
sr=48000; n=int(sr*DUR); tt=np.arange(n)/sr; rng=np.random.default_rng(9)
def X(d): return np.arange(int(d*sr))/sr
def add(buf,s,st,g=1.0):
    i0=int(st*sr); i1=min(n,i0+len(s))
    if 0<=i0<n and i1>i0: buf[i0:i1]+=g*s[:i1-i0]
def lp(x,k): return np.convolve(x,np.ones(k)/k,'same')
NOTE=lambda m:440*2**((m-69)/12)
mus=np.zeros(n)
def pad(ch,st,d,a):
    x=X(d); s=sum(np.sin(2*np.pi*NOTE(m)*x*(1+dt)) for m in ch for dt in(-0.003,0.003)); add(mus,a*lp(s,20)*np.minimum(1,x/0.8)*np.minimum(1,(d-x)/0.6),st)
pad([45,52,57,60],0,4.3,0.018); pad([41,48,53,57],4.1,3.3,0.02); pad([48,55,60,64,67],7.2,2.8,0.026)
for k_,m in enumerate([76,79,81,84,83,79]): x=X(0.6); add(mus,0.05*np.sin(2*np.pi*NOTE(m)*x)*np.exp(-x*5)*(1-np.exp(-x*300)),7.35+k_*0.38)   # ทำนองอุ่นตอนเปิดกล่อง
x=X(2.0); add(mus,0.11*np.sin(2*np.pi*NOTE(33)*x)*np.exp(-x*1.2),0.0)   # เบสต่ำเปิดเรื่อง
amb=0.006*lp(lp(rng.normal(0,1,n),30),30)+0.004*np.sin(2*np.pi*58*tt)*(tt<7.25)   # ห้องเงียบ + เสียงตู้เย็น
sfx=np.zeros(n)
for q in np.arange(0.1,4.2,0.5): x=X(0.03); add(sfx,0.05*np.sin(2*np.pi*2600*x)*np.exp(-x*200),q)   # นาฬิกาติ๊กต็อก
def whoosh(d,a):
    x=X(d); z=rng.normal(0,1,len(x)); c=np.cumsum(np.insert(z,0,0)); i=np.arange(len(x)); kk=(3+25*(x/d)).astype(int); lo=np.maximum(0,i-kk)
    return a*((c[i+1]-c[lo])/(i+1-lo)+0.12*z)*np.sin(np.pi*x/d)**2
for st_ in [2.3,4.2,7.25]: add(sfx,whoosh(0.35,0.06),st_-0.2)
x=X(0.6); add(sfx,0.16*np.sin(2*np.pi*170*x)*(np.sin(2*np.pi*28*x)>0)*(x<0.25)+0.16*np.sin(2*np.pi*170*x)*(np.sin(2*np.pi*28*x)>0)*(x>0.35),4.45)  # มือถือสั่น
x=X(0.9); add(sfx,sum(0.06*np.exp(-x*4)*np.sin(2*np.pi*f*x) for f in(1319,1760)),4.55)   # ติ๊ง
add(sfx,whoosh(0.25,0.12),5.68); x=X(0.18); add(sfx,0.22*np.sin(2*np.pi*(90-40*x/0.18)*x)*np.exp(-x*20),5.86)   # ซูมกระแทก
x=X(0.5); add(sfx,0.05*rng.normal(0,1,len(x))*np.exp(-x*8)*np.sin(np.pi*x/0.5),7.28)    # ฝากล่องเปิด
x=X(1.4); add(sfx,0.03*lp(rng.normal(0,1,len(x)),3)*np.sin(np.pi*x/1.4),7.45)           # ซากระดาษ
for q in (5.9,6.5): x=X(0.25); add(sfx,0.12*np.sin(2*np.pi*55*x)*np.exp(-x*18),q)       # ใจเต้น
add(sfx,whoosh(0.4,0.05),8.75); x=X(0.15); add(sfx,0.09*np.sin(2*np.pi*(800+2200*x)*x)*np.exp(-x*25),8.9)
bed=mus+amb+sfx; bed=bed/np.max(np.abs(bed))*0.4
wv=wave.open(A+'bed.wav','wb'); wv.setnchannels(1); wv.setsampwidth(2); wv.setframerate(sr); wv.writeframes(np.int16(bed*32767).tobytes()); wv.close()
ins=['-i',A+'bed.wav']; fl=[]
for i,k in enumerate(TL): ins+=['-i',A+k+'.wav']; fl.append(f'[{i+1}:a]adelay={int(TL[k]*1000)}:all=1[v{i}]')
fc=';'.join(fl)+';'+''.join(f'[v{i}]' for i in range(len(TL)))+f'amix=inputs={len(TL)}:normalize=0,apad=whole_dur={DUR}[vo];[vo]asplit[a][b];[0:a][a]sidechaincompress=threshold=0.03:ratio=4:attack=15:release=250[bd];[bd][b]amix=inputs=2:normalize=0,acompressor=threshold=0.12:ratio=2.5:attack=8:release=150:makeup=2,loudnorm=I=-14:TP=-1.5:LRA=7,aformat=channel_layouts=stereo[o]'
subprocess.run(['ffmpeg','-y','-loglevel','error']+ins+['-filter_complex',fc,'-map','[o]','-t',str(DUR),'-ar','48000',A+'mix.wav'],check=True)
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',A+'video.mp4','-i',A+'mix.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUTF],check=True)
for _ in range(2):
    r=subprocess.run(['ffmpeg','-nostats','-i',OUTF,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
    I=float([l for l in r.splitlines() if l.strip().startswith('I:')][-1].split()[1]); g=-14.0-I
    if abs(g)>0.3: subprocess.run(['ffmpeg','-y','-loglevel','error','-i',OUTF,'-c:v','copy','-af',f'volume={g:.2f}dB,alimiter=limit=0.89:level=disabled','-c:a','aac','-b:a','192k','-movflags','+faststart',OUTF+'.t.mp4'],check=True); os.replace(OUTF+'.t.mp4',OUTF)
print('ok',OUTF)
