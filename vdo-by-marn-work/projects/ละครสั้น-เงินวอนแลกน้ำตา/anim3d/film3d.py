# รวมภาพ 3D (cap.js) + เกรดสีแบบภาพยนตร์ + ซับไทย + หน้าจอวิดีโอคอล/แชต + การ์ดดำ + ป้าย AI → p3d{n}.mp4
import sys, os, io, struct, subprocess, math, numpy as np
from PIL import Image, ImageDraw, ImageFilter
HERE=os.path.dirname(os.path.abspath(__file__)); D=sys.argv[1]
sys.argv=[sys.argv[0],D]+sys.argv[2:]; sys.path.insert(0,os.path.join(HERE,'..','anim'))
import film as F
W,H,FPS=F.W,F.H,F.FPS
yy,xx=np.mgrid[0:H,0:W]
VIG=np.clip(1-0.42*(((xx-W/2)/(W*0.72))**2+((yy-H/2)/(H*0.78))**2),0.45,1)[...,None].astype(np.float32)
RNG=np.random.default_rng(3); GRAIN=[(RNG.standard_normal((H//2,W//2))*5.5).astype(np.float32) for _ in range(6)]
TINT={'afternoon':(1.04,1.0,0.94),'noon':(1.03,1.0,0.95),'morning':(1.0,1.0,0.98),'golden':(1.08,0.98,0.86),'dawn':(1.0,0.96,1.0),'predawn':(0.9,0.96,1.1),'night':(0.94,0.97,1.08),'late':(0.9,0.95,1.1)}
def grade(a,tod,fi):
    a=a/255.0; l=a.mean(axis=2,keepdims=True)
    a=l+(a-l)*0.9                                        # ลดความสดลงนิด ให้ดูเป็นหนัง
    sh=np.clip(1-l*2.2,0,1); a=a+sh*np.array([-0.012,0.004,0.02])   # เงาอมฟ้าอมเขียว (teal)
    a=a*np.array(TINT.get(tod,(1,1,1)))
    a=np.clip(a,0,1); a=a*a*(3-2*a)*0.35+a*0.65          # S-curve คอนทราสต์
    a=a*255*VIG
    g=GRAIN[fi%6]; g=np.repeat(np.repeat(g,2,0),2,1)[...,None]; return np.clip(a+g,0,255)
def phone_ui(fr,e,t):
    L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
    d.rectangle((0,0,W,230),fill=(0,0,0,90)); d.rectangle((0,H-330,W,H),fill=(0,0,0,70)); fr.alpha_composite(L)
    sec=int(t-e['t0'])+37; F.text(fr,'แม่บัว · น้องภูมิ',W/2,105,46,F.WHITE,700); F.text(fr,'วิดีโอคอล  %02d:%02d'%(sec//60+2,sec%60),W/2,165,32,(220,220,220),400)
    L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
    for k,(x,c) in enumerate([(W/2-230,(70,70,74)),(W/2,(225,50,50)),(W/2+230,(70,70,74))]): d.ellipse((x-62,H-262,x+62,H-138),fill=c+(230,))
    d.rounded_rectangle((W-300,260,W-60,640),26,fill=(30,40,30,255),outline=(255,255,255,200),width=4); fr.alpha_composite(L)
    F.text(fr,'พ่อ',W-180,600,30,F.WHITE,400)
def chat_ui(fr,e,t):
    msgs=e['beat']['chat']; lt=t-e['t0']; d0=max(0.01,e['t1']-e['t0']); n=sum(1 for k in range(len(msgs)) if lt>=0.3+k*(d0-0.6)/max(1,len(msgs)))
    L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L); top=330
    d.rounded_rectangle((70,top,W-70,top+120),40,fill=(20,22,28,215)); fr.alpha_composite(L); F.text(fr,'โต้ง',W/2,top+60,44,F.WHITE,700)
    y=top+170
    for k in range(n):
        m=msgs[k]; w_=min(W-220,F.tw(m,44)+80); L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
        d.rounded_rectangle((90,y,90+w_,y+100),40,fill=(245,245,245,235)); fr.alpha_composite(L); F.text(fr,m,90+w_/2,y+50,44,(25,25,30),400); y+=125
def card(t,e):
    lt=t-e['t0']; d0=e['t1']-e['t0']; fr=Image.new('RGBA',(W,H),(6,6,8,255)); ls=e['beat']['card'].split('|')
    out=min(1,(e['t1']-t)/0.5)
    for k,l in enumerate(ls):
        a=int(255*F.ease((lt-0.2-k*0.5)/0.7)*out)
        F.text(fr,l,W/2,880+k*140-(len(ls)-1)*70,(96 if len(l)<16 else 78) if k==0 else 54,(240,236,228) if k==0 else (200,170,110),700 if k==0 else 400,0,F.INK,a)
    F.text(fr,'ภาพประกอบและเสียงพากย์สร้างด้วย AI',W/2,1880,28,(200,200,200),400,3,F.INK)
    return fr
def compose(fi,jpg):
    t=fi/FPS; e=next(x for x in F.TL if x['t0']<=t<x['t1']); b=e['beat']; sc=e['scene']
    if b.get('card'): return card(t,e)
    im=Image.open(io.BytesIO(jpg)).convert('RGB')
    if sc.get('phone'): im=im.filter(ImageFilter.GaussianBlur(1.1))
    a=grade(np.asarray(im).astype(np.float32),e['tod'],fi)
    if sc.get('phone'): l=a.mean(axis=2,keepdims=True); a=l+(a-l)*1.15+np.array([4,2,-6])
    if e['bi']==0 and not sc.get('cut') and t-e['t0']<0.5: a*=F.ease((t-e['t0'])/0.5)
    fr=Image.fromarray(np.clip(a,0,255).astype('uint8')).convert('RGBA')
    if sc.get('phone'): phone_ui(fr,e,t)
    if b.get('chat'): chat_ui(fr,e,t)
    F.subtitle(fr,e,t); F.overlays(fr,e,t); return fr
if __name__=='__main__':
    if sys.argv[2]=='stills':
        import glob
        for f in sys.argv[3].split(','):
            fi=int(f); jpg=open(os.path.join(sys.argv[4],f'f{fi}.jpg'),'rb').read() if os.path.exists(os.path.join(sys.argv[4],f'f{fi}.jpg')) else None
            if jpg: compose(fi,jpg).convert('RGB').save(os.path.join(sys.argv[4],f'c{fi}.jpg'),quality=88)
        sys.exit()
    part,nparts=int(sys.argv[2]),int(sys.argv[3]); N=F.N
    f0=part*N//nparts; f1=(part+1)*N//nparts; fb=min(f1,int(F.BODY*FPS)+1)
    end=subprocess.run(['ffmpeg','-loglevel','error','-i',F.R0+'render/test.mp4','-vf','fps=24','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    fsz=W*H*3; endframes=[end[i:i+fsz] for i in range(0,len(end),fsz)]
    out=os.path.join(D,f'p3d{part}.mp4')
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','20','-preset','veryfast',out],stdin=subprocess.PIPE)
    cap=subprocess.Popen(['node',os.path.join(HERE,'cap.js'),str(f0),str(max(f0,fb))],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL) if fb>f0 else None
    for fi in range(f0,f1):
        t=fi/FPS
        if t>=F.BODY:
            p.stdin.write(endframes[min(len(endframes)-1,int((3.4+(t-F.BODY)*1.5)*24))]); continue
        n=struct.unpack('<I',cap.stdout.read(4))[0]; jpg=cap.stdout.read(n)
        p.stdin.write(compose(fi,jpg).convert('RGB').tobytes())
        if fi%240==0: print(part,fi,f1,flush=True)
    if cap: cap.wait()
    p.stdin.close(); p.wait(); print('done',part)
