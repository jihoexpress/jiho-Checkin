import math, subprocess, wave, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R='/tmp/claude-0/s/151178711689/scratchpad/'; D=R+'render/dance/'
F=R+'fonts/package/files/kanit-%s-%s-normal.woff'
def fnt(s,w,z): return ImageFont.truetype(F%(s,w),z,layout_engine=ImageFont.Layout.RAQM)
W,H,FPS=1080,1920,30; BPM=120; BEAT=60/BPM; DUR=16.5; N=int(DUR*FPS)
INK=(40,40,50); NAVY=(27,38,79); RED=(200,16,32); WHITE=(255,255,255); CREAM=(250,244,232)
def lerp(a,b,x): return a+(b-a)*x
def sm(x): x=max(0,min(1,x)); return x*x*(3-2*x)
# ---- pose by beat
def pose(t,kind):
    b=t/BEAT; ph=b%1; bar=int(b//8)%4; k=int(b)
    bounce=abs(math.sin(math.pi*b))  # 0..1 each beat
    P=dict(la=20,ra=20,lift=0,sway=0,legs=0,blink=False,mouth=k%2==0,squash=0)
    P['lift']=-18*bounce; P['squash']=0.04*(1-bounce)
    if t<1.0: P.update(la=lerp(20,150,sm(t)),ra=20)          # intro wave
    elif bar==0:   # arms pump alternate
        up=k%2==0; P['la']=160 if up else 40; P['ra']=40 if up else 160; P['sway']=0
        P['la']=lerp(P['la'],160 if not up else 40,0) 
    elif bar==1:   # side step + clap overhead
        P['sway']=60*math.sin(math.pi*b/2); P['la']=P['ra']=175 if ph<0.5 else 140; P['legs']=1
    elif bar==2:   # disco point
        up=(k//2)%2==0; P['ra']=150 if up else 30; P['la']=30 if up else 150; P['sway']=25*(1 if up else -1)
    else:          # jumps with V arms
        P['lift']=-(110 if kind=='bro' else 70)*abs(math.sin(math.pi*b/2)); P['la']=P['ra']=145; P['legs']=1
    if t>15.0:     # final pose
        x=sm((t-15.0)/0.3); P.update(la=lerp(P['la'],150,x),ra=lerp(P['ra'],20,x) if kind=='sis' else lerp(P['ra'],150,x),lift=lerp(P['lift'],0,x),sway=0)
    P['blink']=(t*0.9+(0.5 if kind=='bro' else 0))%2.7<0.1
    return P
def child(d,cx,ground,sc,kind,P):
    s=lambda v:v*sc
    if kind=='sis': sk=(206,150,112); hair=(22,20,24); topc=(30,30,36); hw=s(118); bw=s(230); legL=s(160); bodyH=s(320)
    else: sk=(214,162,122); hair=(26,24,28); topc=(70,120,210); hw=s(110); bw=s(170); legL=s(150); bodyH=s(300)
    lift=s(P['lift']); sway=s(P['sway'])
    hip_y=ground-legL+lift; bx=cx+sway*0.6; hy=hip_y-bodyH-hw*0.75; hx=cx+sway
    # legs
    spread=s(70) if P['legs'] else s(45)
    for sx in (-1,1):
        fx=cx+sx*spread*(1.3 if P['legs'] else 1); kx=bx+sx*s(45)
        d.line((kx,hip_y-s(10),fx,ground+lift*0.2-s(20)),fill=sk,width=int(s(48)))
        shoe=(60,62,70) if kind=='sis' else (228,228,232)
        d.rounded_rectangle((fx-s(42),ground+lift*0.2-s(34),fx+s(42),ground+lift*0.2+s(4)),s(14),fill=shoe,outline=None if kind=='sis' else (150,150,160),width=3)
    if kind=='sis':
        d.rounded_rectangle((hx-hw-s(14),hy-s(40),hx+hw+s(14),hy+s(260)),s(60),fill=hair)
        d.polygon([(bx-bw/2+s(5),hip_y-s(110)),(bx+bw/2-s(5),hip_y-s(110)),(bx+bw/2+s(20),hip_y+s(30)),(bx-bw/2-s(20),hip_y+s(30))],fill=topc)
    else:
        d.rounded_rectangle((bx-bw/2+s(5),hip_y-s(40),bx+bw/2-s(5),hip_y+s(40)),s(20),fill=(110,112,120))
    sq=1+P['squash']
    by0=hip_y-bodyH*sq; d.rounded_rectangle((bx-bw/2,by0,bx+bw/2,hip_y-s(20)),s(60),fill=topc)
    if kind=='sis': d.polygon([(hx-s(40),by0),(hx+s(40),by0),(hx,by0+s(60))],fill=sk)
    else: d.ellipse((bx-s(28),by0+s(70),bx+s(28),by0+s(126)),fill=(240,240,250))
    # arms (angle from straight down, degrees; left arm goes left)
    shy=by0+s(55); L=s(190)
    for side,ang in ((-1,P['la']),(1,P['ra'])):
        sxp=bx+side*(bw/2-s(15)); a=math.radians(ang)
        ex=sxp+side*L*math.sin(a); ey=shy+L*math.cos(a)
        d.line((sxp,shy,ex,ey),fill=topc if kind=='bro' else sk,width=int(s(42)))
        if kind=='bro': d.line((sxp+side*L*0.45*math.sin(a),shy+L*0.45*math.cos(a),ex,ey),fill=sk,width=int(s(36)))
        d.ellipse((ex-s(27),ey-s(27),ex+s(27),ey+s(27)),fill=sk)
    # head
    d.ellipse((hx-hw,hy-hw,hx+hw,hy+hw),fill=sk)
    if kind=='sis':
        d.chord((hx-hw-s(8),hy-hw-s(12),hx+hw+s(8),hy+hw*0.4),180,360,fill=hair)
        d.polygon([(hx-hw,hy-s(40)),(hx-s(20),hy-hw+s(5)),(hx+s(60),hy-hw+s(10)),(hx+hw,hy-s(30)),(hx+hw-s(10),hy-hw*0.7),(hx-hw+s(10),hy-hw*0.7)],fill=hair)
    else:
        d.chord((hx-hw-s(6),hy-hw-s(10),hx+hw+s(6),hy+hw*0.55),180,360,fill=hair)
        for k in range(5): d.polygon([(hx-hw+k*s(45),hy-s(45)),(hx-hw+k*s(45)+s(45),hy-s(45)),(hx-hw+k*s(45)+s(22),hy-s(15))],fill=hair)
    ey=hy+s(5); ex=s(42)
    for sx in (-1,1):
        if P['blink']: d.line((hx+sx*ex-s(13),ey,hx+sx*ex+s(13),ey),fill=INK,width=int(s(6)))
        else: d.arc((hx+sx*ex-s(18),ey-s(12),hx+sx*ex+s(18),ey+s(16)),200,340,fill=INK,width=int(s(7)))
        d.ellipse((hx+sx*s(68)-s(20),hy+s(32),hx+sx*s(68)+s(20),hy+s(54)),fill=(240,140,140))
    my=hy+s(58)
    if P['mouth']: d.chord((hx-s(32),my-s(16),hx+s(32),my+s(32)),0,180,fill=(120,40,50))
    else: d.arc((hx-s(30),my-s(18),hx+s(30),my+s(18)),20,160,fill=INK,width=int(s(6)))
# ---- background
random.seed(4)
base=Image.new('RGBA',(W,H),(255,236,214,255)); bd=ImageDraw.Draw(base)
for k in range(14):
    a0=k*360/14; bd.pieslice((-1200+W/2,-1200+700,1200+W/2,1200+700),a0,a0+360/28,fill=(255,224,196,255))
bd.rectangle((0,1430,W,H),fill=(120,90,160)); 
for x in range(0,W,120):
    for y in range(1430,H,120): bd.rectangle((x+((y//120)%2)*60,y,x+((y//120)%2)*60+60,y+60),fill=(140,110,180))
conf=[[random.uniform(0,W),random.uniform(-H,0),random.uniform(80,200),random.choice([(240,80,90),(70,140,230),(250,200,60),(90,190,120),(230,120,200)]),random.uniform(0,6)] for _ in range(70)]
def text(img,tx,y,size,col,stroke=0,scol=NAVY,alpha=1):
    f=fnt('thai',700,size); fl=fnt('latin',700,size)
    parts=[];cur='';th=None
    for ch in tx:
        isth='฀'<=ch<='๿' or ch==' '
        if th is None: th=isth
        if isth!=th and ch!=' ': parts.append((th,cur));cur='';th=isth
        cur+=ch
    parts.append((th,cur)); ws=[(f if th else fl).getlength(s_) for th,s_ in parts]; x=(W-sum(ws))/2
    L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
    for (th,s_),w in zip(parts,ws): d.text((x,y),s_,font=f if th else fl,fill=col+(int(255*alpha),),anchor='ls',stroke_width=stroke,stroke_fill=scol+(int(255*alpha),)); x+=w
    img.alpha_composite(L)
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','19','-preset','veryfast',D+'v.mp4'],stdin=subprocess.PIPE)
for fi in range(N):
    t=fi/FPS; b=t/BEAT; pulse=max(0,1-(b%1)*3)
    img=base.copy(); d=ImageDraw.Draw(img)
    # spotlights pulse on beat
    L=Image.new('RGBA',(W,H),(0,0,0,0)); dl=ImageDraw.Draw(L)
    for k,(x,c) in enumerate([(300,(255,120,140)),(780,(120,170,255))]):
        a=int(50+70*pulse) if (int(b)%2==k) else 40
        dl.polygon([(x,0),(x-260,1500),(x+260,1500)],fill=c+(a,))
    img.alpha_composite(L.filter(ImageFilter.GaussianBlur(20)))
    # confetti
    for c in conf:
        y=(c[1]+c[2]*t)%(H+100)-50; x=c[0]+30*math.sin(c[4]+t*2)
        d.rectangle((x,y,x+16,y+26),fill=c[3])
    # dancers
    child(d,350,1560,1.0,'sis',pose(t,'sis'))
    child(d,760,1560,0.9,'bro',pose(t+BEAT*0.0,'bro'))
    # shadows drawn after? simple: none
    # title
    sc=1+0.06*pulse
    text(img,'เต้นกันเถอะ!',300,int(120*sc),RED,10,WHITE)
    text(img,'พี่สาว & น้องชาย',420,58,NAVY,6,WHITE)
    fa=max(0,1-t/0.3)
    if fa>0: img.alpha_composite(Image.new('RGBA',(W,H),CREAM+(int(255*fa),)))
    if t>DUR-0.5: img.alpha_composite(Image.new('RGBA',(W,H),CREAM+(int(255*sm((t-DUR+0.5)/0.5)),)))
    p.stdin.write(img.convert('RGB').tobytes())
p.stdin.close(); p.wait()
# ---- music
sr=48000; n=int(sr*DUR); tt=np.arange(n)/sr; out=np.zeros(n); rng=np.random.default_rng(3)
def put(sig,st,g=1.0):
    i0=int(st*sr); i1=min(n,i0+len(sig)); out[i0:i1]+=g*sig[:i1-i0]
x=np.arange(int(0.35*sr))/sr
kick=np.sin(2*np.pi*(55+90*np.exp(-x*30))*x)*np.exp(-x*9)
clap=rng.normal(0,1,int(0.2*sr))*np.exp(-np.arange(int(0.2*sr))/sr*22)
hat=rng.normal(0,1,int(0.05*sr))*np.exp(-np.arange(int(0.05*sr))/sr*90); hat=np.diff(hat,prepend=0)
roots=[130.81,110.0,87.31,98.0]  # C A F G
chords=[[523.25,659.25,783.99],[440,523.25,659.25],[349.23,440,523.25],[392,493.88,587.33]]
mel=[0,1,2,1,2,1,0,2]
nb=int(DUR/BEAT)
for k in range(nb):
    st=k*BEAT; bar=(k//4)%4
    if st>DUR-0.6: break
    put(kick,st,0.9)
    if k%2==1: put(clap,st,0.35)
    for h in (0,0.5): put(hat,st+h*BEAT,0.18)
    # bass on 8ths
    for h in (0,0.5):
        L=int(0.22*sr); xb=np.arange(L)/sr; f=roots[bar]*(1 if h==0 else 2)
        put(0.35*np.sign(np.sin(2*np.pi*f*xb))*np.exp(-xb*8)*0.5,st+h*BEAT)
    if k>=2:
        for h in (0,0.5):
            f=chords[bar][mel[(2*k+int(h*2))%8]]; L=int(0.2*sr); xm=np.arange(L)/sr
            put(0.18*(np.sin(2*np.pi*f*xm)+0.4*np.sin(4*np.pi*f*xm))*np.exp(-xm*12),st+h*BEAT)
out*=np.minimum(1,(DUR-tt)/0.6)
out=out/np.max(np.abs(out))*0.9
wv=wave.open(D+'m.wav','wb'); wv.setnchannels(1); wv.setsampwidth(2); wv.setframerate(sr); wv.writeframes(np.int16(out*32767).tobytes()); wv.close()
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',D+'v.mp4','-i',D+'m.wav','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-14:TP=-1.5','-c:a','aac','-b:a','192k','-ac','2','-ar','48000','-shortest','-movflags','+faststart',D+'dance.mp4'],check=True)
