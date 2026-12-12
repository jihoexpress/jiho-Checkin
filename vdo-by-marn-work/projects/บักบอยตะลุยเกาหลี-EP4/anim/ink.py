# แปลงฉากหลังเป็นสไตล์แม่แบบ: เส้นขอบเข้มหนา + แรเงาเส้นขีด + โทนอุ่น + เนื้อกระดาษ
import numpy as np, math
from PIL import Image, ImageDraw, ImageFilter
INK=(48,32,26)
_H={}
def hatch(w,h,gap=16,ang=60,col=INK,wid=3,alpha=80):
    k=(w,h,gap,ang,col,wid,alpha)
    if k not in _H:
        L=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(L); r=math.radians(ang); dx,dy=math.cos(r),math.sin(r); big=w+h
        for o in range(-big,big*2,gap): d.line((o,0,o+dx*big*2,dy*big*2),fill=col+(alpha,),width=wid)
        _H[k]=L
    return _H[k]
def inkify(im,edge_thr=26,dark_q=0.32,warm=True):
    rgb=im.convert('RGB'); a=np.asarray(rgb).astype(np.float32)
    g=np.asarray(rgb.filter(ImageFilter.GaussianBlur(1.6)).convert('L')).astype(np.float32)
    gx=np.abs(np.diff(g,axis=1,append=g[:,-1:])); gy=np.abs(np.diff(g,axis=0,append=g[-1:,:])); e=np.maximum(gx,gy)
    m=Image.fromarray(((e>edge_thr)*255).astype('uint8')).filter(ImageFilter.MaxFilter(5))
    out=rgb.convert('RGBA')
    # แรเงาเส้นขีดในส่วนมืด
    lum=np.asarray(rgb.convert('L')).astype(np.float32); thr=np.quantile(lum,dark_q)
    dm=Image.fromarray((np.clip((thr-lum)/25,0,1)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(3))
    hp=hatch(out.width,out.height); ha=np.asarray(hp.split()[3],np.float32)*np.asarray(dm,np.float32)/255
    out.paste(hp,(0,0),Image.fromarray(ha.astype('uint8')))
    out.paste(Image.new('RGBA',out.size,INK+(255,)),(0,0),m)
    a=np.asarray(out.convert('RGB')).astype(np.float32)
    if warm: a=a*np.array([1.04,1.0,0.93])+np.array([8,3,-4])
    h,w=a.shape[:2]; yy,xx=np.mgrid[0:h,0:w]; v=np.clip(1-0.32*(((xx-w/2)/(w*0.65))**2+((yy-h*0.5)/(h*0.7))**2),0.62,1)[...,None]; a*=v
    n=np.random.default_rng(1).normal(0,1,(h//4+1,w//4+1)); n=np.kron(n,np.ones((4,4)))[:h,:w]; a[...,:3]*=(1+0.022*n)[...,None]
    return Image.fromarray(a.clip(0,255).astype('uint8')).convert('RGBA')
