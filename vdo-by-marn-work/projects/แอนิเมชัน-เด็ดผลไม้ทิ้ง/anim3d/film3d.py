# รวมภาพ 3D (จาก cap.js) + ซับไทย/การ์ด/ป้าย AI (ใช้ฟังก์ชันเดียวกับเวอร์ชัน 2D) → part{n}.mp4
import sys, os, io, struct, subprocess, numpy as np
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__)); D=sys.argv[1]
sys.argv=[sys.argv[0],D]+sys.argv[2:]; sys.path.insert(0,os.path.join(HERE,'..','anim'))
import film as F
W,H,FPS=F.W,F.H,F.FPS
VIG=np.clip(1-0.28*(((np.mgrid[0:H,0:W][1]-W/2)/(W*0.7))**2+((np.mgrid[0:H,0:W][0]-H/2)/(H*0.75))**2),0.62,1)[...,None].astype(np.float32)
def compose(fi,jpg):
    t=fi/FPS; e=next(x for x in F.TL if x['t0']<=t<x['t1']); b=e['beat']
    if b.get('card'): return F.card(t,e)
    im=Image.open(io.BytesIO(jpg)).convert('RGB')
    if b.get('freeze'):
        cw,ch=int(W*0.85),int(H*0.85); im=im.crop(((W-cw)//2,(H-ch)//2-60,(W+cw)//2,(H+ch)//2-60)).resize((W,H),Image.BICUBIC)
    a=np.asarray(im).astype(np.float32)*VIG
    if b.get('freeze'): a=a*0.75+np.array([30,20,0],np.float32)
    if e['bi']==0 and t-e['t0']<0.35: a*=(t-e['t0'])/0.35
    fr=Image.fromarray(a.clip(0,255).astype('uint8')).convert('RGBA')
    if b.get('fx')=='knock' and ((t-e['t0'])%0.6)<0.3: F.text(fr,'ก๊อก ก๊อก!',820,560,90,F.WHITE,700,8,F.INK)
    if not b.get('freeze'): F.subtitle(fr,e,t)
    F.overlays(fr,e,t); return fr
if __name__=='__main__':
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
