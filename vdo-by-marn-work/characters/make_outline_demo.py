import sys, numpy as np
sys.path.insert(0,'/home/user/jiho-Checkin/vdo-by-marn-work/characters'); import charlib
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R='/tmp/claude-0/s/151178711689/scratchpad/'
W,H=1080,1920
def background():
    rng=np.random.default_rng(1)
    a=np.zeros((H,W,3),np.float32); a[:]=(196,150,105)
    for x in range(0,W,90):  # planks
        a[:,x:x+90]*=rng.uniform(0.86,1.06); a[:,x:x+3]*=0.55
    a+=rng.normal(0,7,(H,W,1)); a[1250:]=(150,105,70); 
    for y in range(1250,H,70): a[y:y+3]*=0.6
    yy,xx=np.mgrid[0:H,0:W]; light=np.exp(-(((xx-760)/700)**2+((yy-500)/800)**2))
    a*= (0.45+0.75*light)[...,None]; a[...,0]*=1.04; a[...,2]*=0.9
    v=1-0.55*(((xx-W/2)/(W*0.75))**2+((yy-H/2)/(H*0.75))**2); a*=np.clip(v,0.3,1)[...,None]
    im=Image.fromarray(np.clip(a,0,255).astype('uint8')).convert('RGBA'); d=ImageDraw.Draw(im)
    d.rectangle((600,330,960,760),fill=(30,45,85),outline=(70,50,35),width=18); d.line((780,330,780,760),fill=(70,50,35),width=12); d.line((600,545,960,545),fill=(70,50,35),width=12)
    d.ellipse((860,380,910,430),fill=(235,235,210))
    d.rectangle((60,900,330,1250),fill=(110,75,50),outline=(60,40,28),width=8); d.rectangle((90,780,300,900),fill=(240,230,200),outline=(60,40,28),width=6)
    d.polygon([(120,780),(270,780),(240,700),(150,700)],fill=(230,190,120)); d.line((195,700,195,640),fill=(60,40,28),width=6)
    return im.filter(ImageFilter.GaussianBlur(1.6))
img=background(); d=ImageDraw.Draw(img)
keng=dict(age='adult',skin='medium',hair='sidepart',hair_color=(28,26,30),top=(90,120,170),collar=True,glasses='round')
sun=dict(age='elder',skin='light',hair='perm',hair_color=(60,52,55),top=(170,90,130),buttons=3,necklace=(230,190,80),blush=True)
charlib.draw_outline_char(d,330,1500,1150,sun,'happy',prop=None)
charlib.draw_outline_char(d,760,1500,1150,keng,'scared',prop=((240,215,140),70,90),shake=6)
F=R+'fonts/package/files/kanit-thai-700-normal.woff'
f=ImageFont.truetype(F,62,layout_engine=ImageFont.Layout.RAQM)
for k,l in enumerate(['ป้าซุนจายิ้มแบบนี้ทีไร','ผมรู้เลยว่าค่าเช่าขึ้นอีกแล้ว']):
    d.text((W/2,1640+k*90),l,font=f,fill=(255,255,255),anchor='mm',stroke_width=7,stroke_fill=(20,20,25))
img.convert('RGB').save(R+'render/outline_demo.png')
