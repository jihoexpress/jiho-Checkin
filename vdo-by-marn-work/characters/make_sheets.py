import sys
sys.path.insert(0,'/home/user/jiho-Checkin/vdo-by-marn-work/characters')
import charlib
from PIL import Image, ImageDraw, ImageFont
R='/tmp/claude-0/s/151178711689/scratchpad/'
F=R+'fonts/package/files/kanit-thai-700-normal.woff'; FL=R+'fonts/package/files/kanit-latin-700-normal.woff'
fth=ImageFont.truetype(F,40,layout_engine=ImageFont.Layout.RAQM); fsm=ImageFont.truetype(R+'fonts/package/files/kanit-thai-400-normal.woff',24,layout_engine=ImageFont.Layout.RAQM)
H_={'toddler':0.55,'child':0.68,'teen':0.92,'adult':1.0,'elder':0.95}
names=list(charlib.CAST)
def mtext(d,xy,tx,size,fill,w='700'):
    ft=ImageFont.truetype(R+f'fonts/package/files/kanit-thai-{w}-normal.woff',size,layout_engine=ImageFont.Layout.RAQM)
    fl=ImageFont.truetype(R+f'fonts/package/files/kanit-latin-{w}-normal.woff',size,layout_engine=ImageFont.Layout.RAQM)
    parts=[];cur='';th=None
    for ch in tx:
        if ch==' ': cur+=ch; continue
        isth='\u0e00'<=ch<='\u0e7f'
        if th is None: th=isth
        if isth!=th: parts.append((th,cur)); cur=''; th=isth
        cur+=ch
    parts.append((th,cur)); ws=[(ft if t else fl).getlength(x) for t,x in parts]; x=xy[0]-sum(ws)/2
    for (t,x_),w_ in zip(parts,ws): d.text((x,xy[1]),x_,font=ft if t else fl,fill=fill,anchor='lm'); x+=w_
OUT=sys.argv[1]
def sheet(idx,cols,rows,W,Hh,fname,title):
    img=Image.new('RGB',(W,Hh),(250,244,232)); d=ImageDraw.Draw(img)
    mtext(d,(W/2,70),title,60,(27,38,79))
    cw=W/cols; rh=(Hh-130)/rows
    for k,n in enumerate(idx):
        c=k%cols; r=k//cols; cx=cw*(c+0.5); gy=130+rh*(r+1)-110
        d.rounded_rectangle((cx-cw/2+14,130+rh*r+10,cx+cw/2-14,130+rh*(r+1)-10),24,fill=(255,250,242),outline=(225,215,195),width=3)
        d.ellipse((cx-120,gy-14,cx+120,gy+14),fill=(225,215,195))
        sp=charlib.CAST[n]; h=(rh-200)*H_[sp['age']]
        charlib.draw_character(d,cx,gy,h,sp,'wave' if k%3==0 else 'stand',t=0.3)
        mtext(d,(cx,gy+48),n,40,(200,16,32))
        mtext(d,(cx,gy+86),sp['th'].split('·')[0].strip(),26,(27,38,79),'400')
    img.save(OUT+fname)
sheet(names,4,3,1920,2000,'cast-all.png','คลังตัวละคร vdo by marn (12 ตัว)')
sheet(names[:6],2,3,1080,1920,'cast-1.png','คลังตัวละคร ชุดที่ 1')
sheet(names[6:],2,3,1080,1920,'cast-2.png','คลังตัวละคร ชุดที่ 2')
