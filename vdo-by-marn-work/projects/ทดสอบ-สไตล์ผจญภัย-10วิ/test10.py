# คลิปทดสอบ 10 วิ: ลายเส้นหนา + แรเงาเส้นขีด + ตัวละครหัวกลม + ซับตัวหนา + คำเด้ง + ป้ายนับวัน + เสียงแน่น
# เรื่องของเราเอง (เอก วันแรกที่เกาหลี) — เรียนเทคนิคจากคลิปตัวอย่าง ไม่ลอกตัวละคร/โลโก้ของเขา
import sys, os, math, random, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
A=sys.argv[1]            # โฟลเดอร์งาน (มีเสียง n1 n2 m1 e1 .wav)
OUTF=sys.argv[2]; MODE=sys.argv[3] if len(sys.argv)>3 else 'render'
W,H,FPS,DUR=1920,1080,30,10.0
WW,WH=4800,2700; GY=1950            # โลก (ความละเอียด 2 เท่า) · ระดับพื้น
INK=(48,32,26); SNOW=(242,245,250); SSH=(196,206,226)
FK='/tmp/claude-0/s/151178711689/scratchpad/fonts/package/files/kanit-%s-%d-normal.woff'
_f={}
def font(w,z,sc='thai'):
    w=max(700,w) if sc=='latin' else w
    if (w,z,sc) not in _f: _f[(w,z,sc)]=ImageFont.truetype(FK%(sc,w),z,layout_engine=ImageFont.Layout.RAQM)
    return _f[(w,z,sc)]
def runs(tx):
    out=[]
    for ch in tx:
        k='thai' if 0x0E00<=ord(ch)<=0x0E7F else ('latin' if ch!=' ' else (out[-1][0] if out else 'thai'))
        if out and out[-1][0]==k: out[-1][1]+=ch
        else: out.append([k,ch])
    return out
def ease(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def back(x): x=max(0,min(1,x)); c=1.9; return 1+(c+1)*(x-1)**3+c*(x-1)**2
R=random.Random(3)
# ---------- เสียงพากย์ + ไทม์ไลน์
def rd(k):
    w=wave.open(A+k+'.wav'); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768; return a
LINES=[('n1',0.55,None,'ผมชื่อเอก วันนี้เป็นวันแรกที่ผมมาทำงานที่เกาหลี'),('n2',None,None,'หนาวจนขี้มูกแข็งเลยครับ'),
       ('m1',None,'แม่','กินข้าวแล้วบ่ลูก'),('e1',None,'เอก','กินแล้วแม่... รามยอนอีกแล้ว')]
GAPS={'n2':0.22,'m1':0.55,'e1':0.25}
TL=[]; t=0
for k,st,who,sub in LINES:
    a=rd(k); t=st if st is not None else t+GAPS[k]
    env=[float(np.sqrt(np.mean(a[i:i+1600]**2))) for i in range(0,len(a),1600)]; mx=max(env)
    TL.append(dict(k=k,t0=t,t1=t+len(a)/48000,who=who,sub=sub,env=[e/mx for e in env])); t+=len(a)/48000
T={x['k']:x for x in TL}
def line_at(t):
    for x in TL:
        if x['t0']-0.05<=t<x['t1']+0.15: return x
def mouth(t,k):
    x=T[k]
    if x['t0']<=t<x['t1']:
        i=int((t-x['t0'])*30); return x['env'][i] if i<len(x['env']) else 0
    return 0
# ---------- ลวดลายแรเงาเส้นขีด
def hatch_layer(w,h,gap=16,ang=-35,col=INK,wid=3,alpha=90):
    L=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(L); r=math.radians(ang); dx=math.cos(r); dy=math.sin(r)
    for o in range(-h-w,w+h,gap):
        d.line((o,0,o+dx*3*(w+h),-dy*3*(w+h) if False else dy*3*(w+h)),fill=col+(alpha,),width=wid)
    return L
HATCH=hatch_layer(WW,WH,18,60,INK,3,70); HATCH_S=hatch_layer(WW,WH,22,60,(110,125,160),3,110)
def hatch_into(img,mask,fine=False):
    bb=mask.getbbox()
    if not bb: return
    P=(HATCH if not fine else HATCH_S); bb=(max(0,bb[0]),max(0,bb[1]),min(bb[2],img.width,P.width),min(bb[3],img.height,P.height))
    if bb[2]<=bb[0] or bb[3]<=bb[1]: return
    pc=P.crop(bb); m=np.asarray(mask.crop(bb),np.float32)*np.asarray(pc.split()[3],np.float32)/255
    img.paste(pc,bb[:2],Image.fromarray(m.astype('uint8')))
# ---------- ฉากหลัง: ฟาร์มหิมะเกาหลี ภาพวาดดิจิทัล ลายเส้นหนา
def build_bg():
    im=Image.new('RGBA',(WW,WH)); a=np.zeros((WH,WW,3),np.float32); yy=np.linspace(0,1,WH)[:,None]
    top=np.array([150,178,215]); hor=np.array([250,228,208]); k=np.clip(yy/0.62,0,1)
    a[:]=(top*(1-k)+hor*k)[:,None,:].reshape(WH,1,3)
    im=Image.fromarray(a.astype('uint8')).convert('RGBA'); d=ImageDraw.Draw(im)
    G=Image.new('RGBA',(WW,WH),(0,0,0,0)); ImageDraw.Draw(G).ellipse((3300,-500,5200,1300),fill=(255,236,190,140)); im.alpha_composite(G.filter(ImageFilter.GaussianBlur(220)))
    d=ImageDraw.Draw(im)
    # เมฆ
    for cx,cy,s in [(800,380,1),(2300,250,0.8),(3900,420,1.1)]:
        for q in range(6): x=cx+(q-2.5)*170*s; d.ellipse((x-190*s,cy-110*s-(q%2)*50*s,x+190*s,cy+90*s),fill=(252,250,246),outline=None)
    # ภูเขาไกล 2 ชั้น
    def ridge(base,amp,seed,col,snow):
        rr=random.Random(seed); pts=[(0,WH)]; x=0
        while x<=WW: pts.append((x,base-amp*abs(math.sin(x/700+seed))-rr.uniform(0,amp*0.35))); x+=160
        pts.append((WW,WH)); d.polygon(pts,fill=col,outline=None); d.line(pts[1:-1],fill=INK+(0,),width=1)
        for i in range(1,len(pts)-2):
            x0,y0=pts[i]
            if y0<base-amp*0.75: d.polygon([(x0-90,y0+70),(x0,y0),(x0+90,y0+70),(x0+30,y0+55),(x0-20,y0+80)],fill=snow)
        d.line(pts[1:-1],fill=tuple(int(c*0.7) for c in col),width=6)
    ridge(1250,420,1.3,(156,170,200),(236,240,248));
    F=Image.new('RGBA',(WW,WH),(0,0,0,0)); ImageDraw.Draw(F).rectangle((0,1150,WW,1450),fill=(245,240,240,150)); im.alpha_composite(F.filter(ImageFilter.GaussianBlur(70))); d=ImageDraw.Draw(im)
    ridge(1450,300,4.1,(128,145,170),(228,234,244))
    # พื้นหิมะ
    d.rectangle((0,1520,WW,WH),fill=SNOW)
    rr=random.Random(9)
    for _ in range(26):
        x=rr.uniform(0,WW); y=rr.uniform(1560,2650); w=rr.uniform(300,800); d.ellipse((x-w,y-w*0.08,x+w,y+w*0.08),fill=SSH)
    M=Image.new('L',(WW,WH),0); md=ImageDraw.Draw(M)
    for _ in range(26):
        x=rr.uniform(0,WW); y=rr.uniform(1600,2650); w=rr.uniform(200,600); md.ellipse((x-w,y-w*0.07,x+w,y+w*0.07),fill=255)
    hatch_into(im,M,True); d=ImageDraw.Draw(im)
    # โรงเรือนพลาสติก (แบบเกาหลี) แถวกลางภาพ
    for gx in (300,1450,3350):
        x0,x1,yb=gx,gx+1000,1720; ytop=1180
        d.chord((x0,ytop,x1,yb+540),180,360,fill=(226,232,238),outline=INK,width=10); d.rectangle((x0,1450,x1,yb),fill=(226,232,238)); d.line((x0,1450,x0,yb),fill=INK,width=10); d.line((x1,1450,x1,yb),fill=INK,width=10); d.line((x0,yb,x1,yb),fill=INK,width=10)
        for q in range(1,6): xq=x0+q*(x1-x0)/6; d.line((xq,ytop+40+abs(q-3)*25,xq,yb),fill=(170,180,196),width=5)
        d.chord((x0+20,ytop-10,x1-20,ytop+260),180,360,fill=(250,252,255),outline=INK,width=8)  # หิมะบนหลังคา
        M=Image.new('L',(WW,WH),0); ImageDraw.Draw(M).rectangle((x0+(x1-x0)*0.62,1300,x1-6,yb-6),fill=255); hatch_into(im,M); d=ImageDraw.Draw(im)
        d.rectangle((x0+400,1500,x0+600,yb),fill=(120,95,70),outline=INK,width=8)  # ประตู
    # ต้นไม้แห้ง
    def tree(x,y,h,s):
        d.polygon([(x-22*s,y),(x-12*s,y-h),(x+12*s,y-h),(x+22*s,y)],fill=(98,72,55),outline=INK);
        rr=random.Random(int(x))
        def br(x0,y0,ang,L,wd,dep):
            if dep==0 or L<30: return
            x1=x0+math.cos(ang)*L; y1=y0-math.sin(ang)*L; d.line((x0,y0,x1,y1),fill=INK,width=int(wd)+4); d.line((x0,y0,x1,y1),fill=(98,72,55),width=int(wd))
            for da in (-0.45,0.4): br(x1,y1,ang+da+rr.uniform(-0.15,0.15),L*0.68,wd*0.65,dep-1)
        br(x,y-h,math.pi/2,h*0.45,18*s,5)
        d.ellipse((x-120*s,y-25,x+120*s,y+25),fill=SNOW,outline=INK,width=6)
    tree(2650,1760,520,1.0); tree(4500,1820,640,1.2); tree(150,1800,600,1.1)
    # รั้วไม้
    for x in range(2900,3300,110): d.rounded_rectangle((x,1610,x+40,1800),10,fill=(140,105,75),outline=INK,width=7); d.ellipse((x-12,1596,x+52,1630),fill=SNOW,outline=INK,width=4)
    d.line((2880,1660,3320,1650),fill=INK,width=16); d.line((2880,1660,3320,1650),fill=(140,105,75),width=8)
    # ทางเดิน (รอยล้อ)
    d.polygon([(1700,WH),(2150,1750),(2650,1750),(3300,WH)],fill=(214,206,200));
    for o in (-1,1): d.line((2400+o*120,1760,2400+o*520,WH),fill=(180,170,168),width=26)
    # พุ่มหิมะหน้าเฟรม
    for cx,cy,s in [(-80,2560,1.3),(4880,2520,1.4)]:
        for q in range(5): x=cx+(q-2)*190*s; d.ellipse((x-210*s,cy-170*s-(q%2)*60*s,x+210*s,cy+140*s),fill=SNOW,outline=INK,width=10)
    # กิ่งสนหน้าเฟรม (มุมบน) แบบภาพวาด
    for (bx,by,dirx) in [(-60,120,1),(4860,60,-1)]:
        for q in range(5):
            x0=bx; y0=by+q*90; x1=bx+dirx*(900-q*120); y1=y0+260+q*30
            d.line((x0,y0,x1,y1),fill=INK,width=34); d.line((x0,y0,x1,y1),fill=(80,60,45),width=20)
            for j in range(14):
                tx=x0+(x1-x0)*j/14; ty=y0+(y1-y0)*j/14
                for sg in (-1,1): d.line((tx,ty,tx+dirx*60,ty+sg*95),fill=INK,width=16); d.line((tx,ty,tx+dirx*60,ty+sg*95),fill=(50,95,70),width=9)
            d.ellipse((x1-120,y1-50,x1+120,y1+40),fill=SNOW,outline=INK,width=8)
    # แรเงาเส้นขีดด้านเงาภูเขา/ทางเดิน
    M=Image.new('L',(WW,WH),0); md=ImageDraw.Draw(M)
    md.polygon([(2650,1750),(3300,WH),(3600,WH),(2700,1750)],fill=255); md.rectangle((0,2450,WW,WH),fill=120)
    hatch_into(im,M); d=ImageDraw.Draw(im)
    # เกรดสีอุ่น + ขอบมืด
    a=np.asarray(im.convert('RGB')).astype(np.float32); a=a*np.array([1.03,1.0,0.94])+np.array([6,2,-4])
    yy,xx=np.mgrid[0:WH,0:WW]; v=np.clip(1-0.38*(((xx-WW/2)/(WW*0.62))**2+((yy-WH*0.55)/(WH*0.7))**2),0.6,1)[...,None]; a*=v
    im=Image.fromarray(a.clip(0,255).astype('uint8')).convert('RGBA')
    # เนื้อกระดาษ
    a=np.asarray(im).astype(np.float32); n=np.random.default_rng(1).normal(0,1,(WH//4,WW//4)); n=np.kron(n,np.ones((4,4)))[:WH,:WW]
    a[...,:3]*=(1+0.025*n)[...,None]; return Image.fromarray(a.clip(0,255).astype('uint8'))
def home_bg(w,h):
    im=Image.new('RGBA',(w,h),(150,105,70,255)); d=ImageDraw.Draw(im)
    for x in range(0,w,70): d.rectangle((x,0,x+66,h),fill=(150+(x//70%3)*8,106,70)); d.line((x,0,x,h),fill=INK,width=4)
    d.rectangle((0,int(h*0.78),w,h),fill=(190,150,100)); d.line((0,int(h*0.78),w,int(h*0.78)),fill=INK,width=6)
    d.rectangle((w*0.08,h*0.16,w*0.36,h*0.4),fill=(255,250,235),outline=INK,width=6)  # ปฏิทิน
    d.rectangle((w*0.08,h*0.16,w*0.36,h*0.22),fill=(210,40,40),outline=INK,width=6)
    return im
# ---------- ตัวละครหัวกลม
SK=(206,150,104); SKD=(170,112,74)
def body_shading(img,box_fn):
    pass
def chibi(img,x,g,s,t,who,talk=0.0,blink=False,look=0.0,shiver=0.0,arm=0.0,prop=None,brow=0.0,walk=None,face=1):
    d=ImageDraw.Draw(img); u=s; ow=max(3,int(9*u))
    if shiver: x+=math.sin(t*70)*7*shiver*u
    bob=0
    if walk is not None: bob=abs(math.sin(walk*math.pi))*22*u
    y=g-bob
    E=who=='ek'
    jacket=(92,98,112) if E else (70,140,90); pants=(40,48,70) if E else (60,60,70)
    # ขา
    for side in (-1,1):
        sw=math.sin(walk*math.pi)*side*30*u if walk is not None else 0
        d.rounded_rectangle((x+side*48*u-26*u+sw,y-150*u,x+side*48*u+26*u+sw,y-30*u),20*u,fill=pants,outline=INK,width=ow)
        d.rounded_rectangle((x+side*48*u-40*u+sw+side*8*u,y-48*u,x+side*48*u+44*u+sw+side*8*u,y),22*u,fill=(35,30,30),outline=INK,width=ow)
    # กระเป๋าเป้
    if E: d.rounded_rectangle((x-face*150*u-60*u,y-470*u,x-face*150*u+60*u,y-210*u),30*u,fill=(200,80,50),outline=INK,width=ow)
    # ลำตัว (ทรงไข่)
    bx0,by0,bx1,by1=x-140*u,y-470*u,x+140*u,y-120*u
    d.rounded_rectangle((bx0,by0,bx1,by1),110*u,fill=jacket,outline=INK,width=ow)
    M=Image.new('L',img.size,0); ImageDraw.Draw(M).rounded_rectangle((x+20*u,by0+20*u,bx1-8*u,by1-8*u),90*u,fill=255); hatch_into(img,M); d=ImageDraw.Draw(img)
    if E:
        d.line((x,by0+70*u,x,by1-10*u),fill=INK,width=max(2,int(5*u)))
        d.rounded_rectangle((x-120*u,by0+20*u,x+120*u,by0+90*u),35*u,fill=(210,60,50),outline=INK,width=ow)  # ผ้าพันคอ
        d.rounded_rectangle((x+40*u,by0+60*u,x+95*u,by0+230*u),20*u,fill=(210,60,50),outline=INK,width=ow)
    else:
        for q in range(7): qx=bx0+40*u+(q%3)*90*u; qy=by0+100*u+(q//3)*80*u; d.ellipse((qx-16*u,qy-16*u,qx+16*u,qy+16*u),fill=(245,235,120),outline=INK,width=max(2,int(4*u)))
    # แขน
    for side in (-1,1):
        up=arm if side==face else 0
        sx=x+side*135*u; sy=by0+120*u
        ex=sx+side*40*u; ey=sy+170*u - up*210*u; ex2=ex - side*up*60*u
        d.line((sx,sy,ex2,ey),fill=INK,width=int(70*u)+ow*2); d.line((sx,sy,ex2,ey),fill=jacket,width=int(70*u))
        d.ellipse((ex2-36*u,ey-36*u,ex2+36*u,ey+36*u),fill=SK,outline=INK,width=ow)
        if side==face and prop: draw_prop(d,prop,ex2,ey-30*u,u,t)
    # หัว
    hr=215*u; hy=by0-hr*0.82; hx=x
    d.ellipse((hx-hr,hy-hr,hx+hr,hy+hr),fill=SK,outline=INK,width=ow)
    M=Image.new('L',img.size,0); md=ImageDraw.Draw(M); md.ellipse((hx-hr+8*u,hy-hr+8*u,hx+hr-8*u,hy+hr-8*u),fill=255); md.ellipse((hx-hr*1.25,hy-hr*1.15,hx+hr*0.62,hy+hr*0.95),fill=0)
    hatch_into(img,M); d=ImageDraw.Draw(img)
    for side in (-1,1): d.ellipse((hx+side*hr*0.97-30*u,hy-15*u,hx+side*hr*0.97+30*u,hy+55*u),fill=SK,outline=INK,width=ow)
    if E:  # หมวกไหมพรมแดง + ปอมปอม
        d.chord((hx-hr*1.02,hy-hr*1.08,hx+hr*1.02,hy+hr*0.55),180,360,fill=(205,55,45),outline=INK,width=ow)
        d.rounded_rectangle((hx-hr*1.04,hy-hr*0.38,hx+hr*1.04,hy-hr*0.12),30*u,fill=(235,235,230),outline=INK,width=ow)
        for q in range(-3,4): d.line((hx+q*hr*0.22,hy-hr*0.95+abs(q)*hr*0.06,hx+q*hr*0.25,hy-hr*0.42),fill=(170,40,35),width=max(2,int(5*u)))
        d.ellipse((hx-50*u,hy-hr*1.22,hx+50*u,hy-hr*0.9),fill=(235,235,230),outline=INK,width=ow)
    else:  # มวยผมหงอก
        d.ellipse((hx-hr*0.45,hy-hr*1.35,hx+hr*0.45,hy-hr*0.65),fill=(200,200,205),outline=INK,width=ow)
        d.chord((hx-hr*1.02,hy-hr*1.05,hx+hr*1.02,hy+hr*0.5),180,360,fill=(200,200,205),outline=INK,width=ow)
    # หน้า
    ex=look*hr*0.12; ey=hy+hr*0.05
    for side in (-1,1):
        cx=hx+side*hr*0.36+ex
        if blink: d.line((cx-22*u,ey,cx+22*u,ey),fill=INK,width=max(3,int(8*u)))
        else:
            d.ellipse((cx-19*u,ey-30*u,cx+19*u,ey+30*u),fill=INK); d.ellipse((cx-9*u,ey-22*u,cx+3*u,ey-10*u),fill=(255,255,255))
        bi=brow; d.line((cx-34*u,ey-62*u+side*bi*16*u*-1,cx+34*u,ey-62*u-side*bi*16*u*-1),fill=INK,width=max(4,int(13*u)))
    d.ellipse((hx-hr*0.62+ex,hy+hr*0.28,hx-hr*0.36+ex,hy+hr*0.42),fill=(235,140,120))
    d.ellipse((hx+hr*0.36+ex,hy+hr*0.28,hx+hr*0.62+ex,hy+hr*0.42),fill=(235,140,120))
    d.arc((hx-14*u+ex,hy+hr*0.12,hx+14*u+ex,hy+hr*0.3),200,340,fill=SKD,width=max(2,int(5*u)))
    my=hy+hr*0.48
    if talk>0.12:
        o=talk*38*u; d.chord((hx-36*u+ex,my-o*0.3,hx+36*u+ex,my+o),0,180,fill=(120,40,40),outline=INK,width=max(3,int(6*u)))
    else: d.line((hx-28*u+ex,my,hx+28*u+ex,my),fill=INK,width=max(3,int(7*u)))
    if who=='bua': d.arc((hx-hr*0.5,hy+hr*0.25,hx+hr*0.5,hy+hr*0.75),20,160,fill=SKD,width=max(2,int(4*u)))
    return hx,hy,hr
def draw_prop(d,p,x,y,u,t):
    ow=max(3,int(8*u))
    if p=='phone': d.rounded_rectangle((x-30*u,y-60*u,x+30*u,y+30*u),12*u,fill=(30,30,36),outline=INK,width=ow); d.rectangle((x-20*u,y-50*u,x+20*u,y+18*u),fill=(150,200,240))
    if p=='ramyeon':
        d.polygon([(x-70*u,y-110*u),(x+70*u,y-110*u),(x+52*u,y+20*u),(x-52*u,y+20*u)],fill=(215,45,40),outline=INK); d.line([(x-70*u,y-110*u),(x+70*u,y-110*u),(x+52*u,y+20*u),(x-52*u,y+20*u),(x-70*u,y-110*u)],fill=INK,width=ow)
        d.rectangle((x-62*u,y-72*u,x+62*u,y-45*u),fill=(255,215,60)); d.ellipse((x-70*u,y-126*u,x+70*u,y-94*u),fill=(230,190,110),outline=INK,width=ow)
        for k in range(3): yy=y-170*u-((t*90+k*50)%120)*u; d.arc((x-40*u+k*30*u,yy-40*u,x-10*u+k*30*u,yy+40*u),90,270,fill=(255,255,255),width=max(3,int(8*u)))
# ---------- ตัวหนังสือแบบคลิปตัวอย่าง
def text_img(tx,z,col,stroke,w=900):
    rs=runs(tx); wd=sum(font(w,z,k).getlength(t) for k,t in rs)+stroke*2+20; hh=int(z*1.9)+stroke*2
    im=Image.new('RGBA',(int(wd),hh),(0,0,0,0)); d=ImageDraw.Draw(im); x=10+stroke; base=int(z*1.25)+stroke
    for k,t in rs: f=font(w,z,k); d.text((x,base),t,font=f,fill=col,anchor='ls',stroke_width=stroke,stroke_fill=(20,16,14)); x+=f.getlength(t)
    bb=im.getbbox(); return im.crop((0,max(0,bb[1]-6),im.width,min(im.height,bb[3]+6))) if bb else im
def put(fr,im,cx,cy,sc=1.0,alpha=1.0):
    if sc<=0.02 or alpha<=0: return
    im2=im.resize((max(1,int(im.width*sc)),max(1,int(im.height*sc))),Image.LANCZOS)
    if alpha<1: a=im2.split()[3].point(lambda v:int(v*alpha)); im2.putalpha(a)
    fr.alpha_composite(im2,(int(cx-im2.width/2),int(cy-im2.height/2)))
LOGO=Image.open('/home/user/jiho-Checkin/vdo-by-marn-work/business/logo.jpg').convert('RGBA').resize((120,120),Image.LANCZOS)
lm=Image.new('L',(120,120),0); ImageDraw.Draw(lm).ellipse((0,0,119,119),fill=255); LOGO.putalpha(lm)
def badge(fr,t):
    k=back((t-0.15)/0.35)
    if k<=0: return
    b=Image.new('RGBA',(330,84),(0,0,0,0)); d=ImageDraw.Draw(b); d.rounded_rectangle((4,4,326,80),24,fill=(244,150,38),outline=(20,16,14),width=6)
    d.text((40,40),'❄',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',38) if os.path.exists('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf') else font(800,38),fill=(255,255,255),anchor='mm')
    ti=text_img('วันที่ 1',44,(255,255,255),3,800); b.alpha_composite(ti,(68,42-ti.height//2)); t2=text_img('ที่เกาหลี',26,(255,250,235),2,700); b.alpha_composite(t2,(222,46-t2.height//2))
    put(fr,b,40+165,40+42,k)
KW=[('วันแรก',T['n1']['t0']+1.25,1.3,(1250,330)),('หนาวจัด!',T['n2']['t0']+0.15,1.5,(700,360)),('รามยอนอีกแล้ว',T['e1']['t0']+0.75,1.9,(560,330))]
def subtitle(fr,t):
    x=line_at(t)
    if not x: return
    tx=(x['who']+': ' if x['who'] else '')+x['sub']; im=text_img(tx,66,(255,255,255),9,800)
    a=min(1,(t-x['t0']+0.05)/0.08); put(fr,im,W/2,985,1.0,a)
# ---------- กล้อง + เฟรม
BG=None
def frame(t):
    global BG
    if BG is None: BG=build_bg()
    shotB=t>=T['m1']['t0']-0.25
    if not shotB: cw=4500-700*ease(t/5.3); cx=2400; cy=1500
    else: lt=t-(T['m1']['t0']-0.25); cw=3100-280*ease(lt/4); cx=2450; cy=1330
    sh=0
    if T['n2']['t0']<=t<T['n2']['t0']+0.35: sh=(1-(t-T['n2']['t0'])/0.35)*22
    cx+=math.sin(t*80)*sh; cy+=math.cos(t*67)*sh
    ch=cw*9/16; box=(int(cx-cw/2),int(cy-ch/2),int(cx+cw/2),int(cy+ch/2))
    img=BG.crop(box).resize((W*2,H*2),Image.BILINEAR); s=(W*2)/cw
    tw=lambda X,Y:((X-box[0])*s,(Y-box[1])*s)
    # เอก เดินเข้าแล้วยืน
    wk=min(1,t/2.4); ex=1500+900*ease(wk) if t<2.4 else 2400
    walking=t<2.4; gx,gy=tw(ex,GY)
    talk=max(mouth(t,'e1'),0)
    shiv=1.0 if T['n2']['t0']<=t<T['m1']['t0']+0.2 else (0.25 if t>=T['n2']['t0'] else 0)
    blink=(t%3.1)<0.1
    look=-0.6 if T['m1']['t0']<=t<T['m1']['t1']+0.3 else 0
    arm=ease((t-T['e1']['t0'])/0.5) if t>=T['e1']['t0'] else 0
    prop='ramyeon' if t>=T['e1']['t0'] else ('phone' if t>=T['m1']['t0']-0.3 else None)
    brow=0.8 if T['n2']['t0']<=t<T['m1']['t0'] else (-0.5 if t>=T['e1']['t0']+0.8 else 0)
    hx,hy,hr=chibi(img,gx,gy,s*1.4,t,'ek',talk=talk,blink=blink,look=look,shiver=shiv,arm=max(arm,0.55 if prop=='phone' else 0),prop=prop,brow=brow,walk=(t*2.2 if walking else None))
    d=ImageDraw.Draw(img)
    # ลมหายใจไอเย็น
    if t>=T['n2']['t0']:
        V=Image.new('RGBA',img.size,(0,0,0,0)); vd=ImageDraw.Draw(V)
        for q in range(3):
            ph=((t*1.1+q*0.33)%1); px=hx+hr*0.25+ph*hr*1.4; py=hy+hr*0.55-ph*hr*0.5; r=hr*(0.08+ph*0.22)
            vd.ellipse((px-r,py-r,px+r,py+r),fill=(255,255,255,int(170*(1-ph))))
        img.alpha_composite(V.filter(ImageFilter.GaussianBlur(6))); d=ImageDraw.Draw(img)
    # หิมะตก
    rr=random.Random(11)
    for q in range(90):
        x0=rr.uniform(0,W*2); sp=rr.uniform(120,320); z=rr.uniform(0.6,1.6); y0=(rr.uniform(0,H*2)+t*sp*z)%(H*2); x0+=math.sin(t*1.5+q)*20
        d.ellipse((x0-6*z,y0-6*z,x0+6*z,y0+6*z),fill=(255,255,255))
    fr=img.resize((W,H),Image.LANCZOS)
    # วงกลมแทรก: แม่ที่อีสาน
    if t>=T['m1']['t0']-0.2:
        k=back((t-(T['m1']['t0']-0.2))/0.35); out=1-ease((t-(T['e1']['t0']+0.2))/0.3) if t>T['e1']['t0']+0.2 else 1
        R0=300; C=Image.new('RGBA',(R0*2,R0*2),(0,0,0,0)); hb=home_bg(R0*2,R0*2); chibi(hb,R0*1.0,R0*2.45,0.82,t,'bua',talk=mouth(t,'m1'),blink=(t%2.7)<0.1,arm=0.6,prop='phone',face=1)
        m=Image.new('L',(R0*2,R0*2),0); ImageDraw.Draw(m).ellipse((0,0,R0*2-1,R0*2-1),fill=255); C.paste(hb,(0,0),m); cd=ImageDraw.Draw(C); cd.ellipse((4,4,R0*2-5,R0*2-5),outline=(255,255,255),width=18); cd.ellipse((0,0,R0*2-1,R0*2-1),outline=(20,16,14),width=6)
        put(fr,C,1450,380,k*out*0.92)
        if T['m1']['t0']<=t<T['m1']['t1']+0.2: put(fr,text_img('แม่ที่อีสาน',40,(255,255,255),6,800),1450,690,back((t-T['m1']['t0'])/0.3)*out)
    # คำเด้ง
    for tx,t0,dd,(kx,ky) in KW:
        if t0<=t<t0+dd: put(fr,text_img(tx,120 if len(tx)<8 else 104,(255,212,40),11),kx,ky,back((t-t0)/0.28)*(1-ease((t-(t0+dd-0.2))/0.2)))
    badge(fr,t); subtitle(fr,t)
    fr.alpha_composite(LOGO,(W-150,H-150))
    ai=text_img('ภาพประกอบและเสียงพากย์สร้างด้วย AI',24,(255,255,255),3,700); fr.alpha_composite(ai,(24,H-24-ai.height))
    return fr.convert('RGB')
if MODE=='still':
    for tt in sys.argv[4].split(','): frame(float(tt)).save(A+f'still_{tt}.png')
    sys.exit()
# ---------- เรนเดอร์ภาพ
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','19','-preset','medium',A+'video.mp4'],stdin=subprocess.PIPE)
for i in range(int(DUR*FPS)): p.stdin.write(frame(i/FPS).tobytes())
p.stdin.close(); p.wait()
# ---------- เสียง: เพลงแน่น + บรรยากาศ + เอฟเฟกต์ถี่ + เสียงพูดใส
sr=48000; n=int(sr*DUR); tt=np.arange(n)/sr; rng=np.random.default_rng(5)
def X(d): return np.arange(int(d*sr))/sr
def add(buf,sig,st,g=1.0):
    i0=int(st*sr); i1=min(n,i0+len(sig))
    if 0<=i0<n and i1>i0: buf[i0:i1]+=g*sig[:i1-i0]
def lp(x,k): return np.convolve(x,np.ones(k)/k,'same')
NOTE=lambda m:440*2**((m-69)/12)
def pluck(f,d=0.5,a=0.1):
    x=X(d); return a*sum(h*np.sin(2*np.pi*f*k*x)*np.exp(-x*(6+k*3)) for k,h in [(1,1),(2,0.5),(3,0.25),(4,0.12)])*(1-np.exp(-x*400))
def bass(f,d,a=0.12): x=X(d); return a*(np.sin(2*np.pi*f*x)+0.3*np.sin(4*np.pi*f*x))*np.exp(-x*2.5)*(1-np.exp(-x*200))
mus=np.zeros(n); bpm=104; b=60/bpm
prog=[[60,64,67],[57,60,64],[53,57,60],[55,59,62]]; mel=[72,74,76,79,76,74,72,67, 69,72,74,72,69,67,64,67]
k=0; s0=0.0
while s0<DUR-0.4:
    ch=prog[(k//8)%4]
    if k%4==0: add(mus,bass(NOTE(ch[0]-24),b*2),s0)
    if k%2==1: add(mus,pluck(NOTE(ch[(k//2)%3]),0.35,0.05),s0)
    add(mus,pluck(NOTE(mel[k%16]),0.45,0.07),s0+0.0 if k%2==0 else s0+b*0.5)
    xx=X(0.06); add(mus,0.02*(rng.normal(0,1,len(xx))-lp(rng.normal(0,1,len(xx)),2))*np.exp(-xx*60),s0+b*0.5)
    if k%4==2: xx=X(0.12); add(mus,0.05*np.sin(2*np.pi*(180-80*xx/0.12)*xx)*np.exp(-xx*30),s0)
    s0+=b; k+=1
mus*=np.minimum(1,tt/0.4)*np.minimum(1,(DUR-tt)/0.8)
amb=0.012*lp(lp(rng.normal(0,1,n),20),20)*(0.6+0.4*np.sin(2*np.pi*0.2*tt))  # ลมหนาว
sfx=np.zeros(n)
def whoosh(d,a):
    x=X(d); z=rng.normal(0,1,len(x)); out=np.zeros(len(x)); kk=(4+20*(x/d)).astype(int); c=np.cumsum(np.insert(z,0,0)); i=np.arange(len(x)); lo=np.maximum(0,i-kk)
    return a*((c[i+1]-c[lo])/(i+1-lo)+0.15*z)*np.sin(np.pi*x/d)**2
pop=lambda a=0.1:a*np.sin(2*np.pi*(700+2200*X(0.1))*X(0.1))*np.exp(-X(0.1)*28)
ding=lambda a=0.06:sum(a*np.exp(-X(1.0)*4)*np.sin(2*np.pi*f*X(1.0)) for f in (1319,1760))
add(sfx,whoosh(0.6,0.12),0.0); add(sfx,pop(0.12),0.2)
for i in range(6): xx=X(0.09); add(sfx,0.05*lp(rng.normal(0,1,len(xx)),3)*np.exp(-xx*35),0.25+i*0.42)  # เหยียบหิมะ
for tx,t0,dd,_ in KW: add(sfx,pop(0.13),t0); add(sfx,whoosh(0.3,0.05),t0-0.1)
add(sfx,whoosh(0.9,0.09)*1.0,T['n2']['t0']-0.1)   # ลมกระโชก
xx=X(0.5); add(sfx,0.04*np.sin(2*np.pi*90*xx)*np.sin(2*np.pi*13*xx)*np.sin(np.pi*xx/0.5),T['n2']['t0']+0.4)  # ตัวสั่นบรื๋อ
add(sfx,whoosh(0.4,0.09),T['m1']['t0']-0.45); add(sfx,ding(0.07),T['m1']['t0']-0.25)
add(sfx,pop(0.1),T['e1']['t0']+0.1); xx=X(1.2); add(sfx,0.012*(rng.normal(0,1,len(xx))-lp(rng.normal(0,1,len(xx)),2))*np.sin(np.pi*xx/1.2),T['e1']['t0']+0.3)  # ไอร้อน
xx=X(0.5); add(sfx,0.06*np.sin(2*np.pi*(320-200*xx)*xx)*np.exp(-xx*5),T['e1']['t1']+0.15)  # เสียงตก "ห่อเหี่ยว"
bed=mus*0.8+amb+sfx; bed=bed/np.max(np.abs(bed))*0.35
wv=wave.open(A+'bed.wav','wb'); wv.setnchannels(1); wv.setsampwidth(2); wv.setframerate(sr); wv.writeframes(np.int16(bed*32767).tobytes()); wv.close()
ins=['-i',A+'bed.wav']; fl=[]
for i,x in enumerate(TL):
    ins+=['-i',A+x['k']+'.wav']; eq='highpass=f=85,bass=g=2:f=140,equalizer=f=300:t=q:w=1.2:g=-1.5,equalizer=f=3200:t=q:w=1.5:g=3,treble=g=4:f=6000,acompressor=threshold=0.1:ratio=4:attack=3:release=60:makeup=1.6'
    fl.append(f'[{i+1}:a]{eq},adelay={int(x["t0"]*1000)}:all=1[v{i}]')
fc=';'.join(fl)+';'+''.join(f'[v{i}]' for i in range(len(TL)))+f'amix=inputs={len(TL)}:normalize=0,apad=whole_dur={DUR}[vo];[vo]asplit[a][b];[0:a][a]sidechaincompress=threshold=0.03:ratio=5:attack=15:release=300[bd];[bd][b]amix=inputs=2:normalize=0,acompressor=threshold=0.12:ratio=2.5:attack=8:release=150:makeup=2,loudnorm=I=-14:TP=-1.5:LRA=7,aformat=channel_layouts=stereo[o]'
subprocess.run(['ffmpeg','-y','-loglevel','error']+ins+['-filter_complex',fc,'-map','[o]','-t',str(DUR),'-ar','48000',A+'mix.wav'],check=True)
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',A+'video.mp4','-i',A+'mix.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUTF],check=True)
for _ in range(2):
    r=subprocess.run(['ffmpeg','-nostats','-i',OUTF,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
    I=float([l for l in r.splitlines() if l.strip().startswith('I:')][-1].split()[1]); g=-14.0-I
    if abs(g)>0.3: subprocess.run(['ffmpeg','-y','-loglevel','error','-i',OUTF,'-c:v','copy','-af',f'volume={g:.2f}dB,alimiter=limit=0.89:level=disabled','-c:a','aac','-b:a','192k','-movflags','+faststart',OUTF+'.t.mp4'],check=True); os.replace(OUTF+'.t.mp4',OUTF)
print('ok',OUTF)
