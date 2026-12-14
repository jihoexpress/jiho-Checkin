# ตัวละครสไตล์หลัก (styles/สไตล์หลัก-เล่าเรื่องอารมณ์.md): หัวกลมโต ตาโตขอบดำ ลูกตาเล็ก แขนเส้นเดียว แรเงาเซล อารมณ์เกินจริง
import math
import numpy as np
from PIL import Image, ImageDraw
import rig
INK=(22,20,28)
_H={}
def _hatch(w,h,gap=18,ang=60,alpha=75):
    k=(w,h)
    if k not in _H:
        L=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(L); r=math.radians(ang); dx,dy=math.cos(r),math.sin(r); big=w+h
        for o in range(-big,big,gap): d.line((o,0,o+dx*big*2,dy*big*2),fill=INK+(alpha,),width=3)
        _H[k]=L
    return _H[k]
def hatch_shape(img,bbox,draw_fn):
    """แรเงาเส้นขีดเฉพาะในรูปที่ draw_fn วาดลงหน้ากาก (พิกัดภาพ)"""
    x0,y0,x1,y1=[int(v) for v in bbox]; x0=max(0,x0); y0=max(0,y0); x1=min(img.width,x1); y1=min(img.height,y1)
    if x1-x0<4 or y1-y0<4: return
    M=Image.new('L',(x1-x0,y1-y0),0); md=ImageDraw.Draw(M); draw_fn(md,-x0,-y0)
    P=_hatch(img.width,img.height).crop((x0,y0,x1,y1)); m=np.asarray(M,np.float32)*np.asarray(P.split()[3],np.float32)/255
    img.paste(P,(x0,y0),Image.fromarray(m.astype('uint8')))
def sh(c,k=0.82): return tuple(max(0,min(255,int(v*k))) for v in c)
LOOK={ # ละครสั้น แม่...ลูกขอโทษ
 # ===== ซีรีส์ "ตั๋วขาไป...แต่ไม่ได้กลับบ้าน" (ล็อกหน้าตา ดู bible/ตัวละคร.md) =====
 'yod':dict(top=(46,84,150),hair=(22,18,18),style='crop',stache=True,mole=True,wide=0.8),
 'kp':dict(top=(244,178,200),hair=(204,202,200),style='bun',flowers=True,wrinkles=True,sarong=(96,60,110),wide=0.84),
 'bk':dict(top=(246,150,186),hair=(28,22,22),style='pigtail',cheeks=True,wide=0.95),
 'sp':dict(top=(84,156,92),hair=(34,28,26),style='short',wide=1.32),
 'ton':dict(top=(186,84,58),hair=(26,22,20),style='cap',capc=(236,140,40),stache=True,wide=1.1),
 'keng':dict(top=(48,52,64),hair=(20,18,18),style='flat',wide=0.95),
 'vend':dict(top=(232,150,60),hair=(40,30,28),style='bob',wide=1.15),
 'clerk':dict(top=(240,240,236),vest=(40,60,110),hair=(30,24,22),style='bob',wide=1.0),
 'kru':dict(top=(236,236,240),hair=(36,28,26),style='short',glasses=True,wide=1.0),
 'dech':dict(top=(38,92,58),hair=(22,18,18),style='bucket',hatc=(140,96,58),wide=1.38),
 'han':dict(top=(222,216,198),vest=(128,88,56),hair=(150,146,140),style='kimhat',wrinkles=True,wide=1.04),
 'duean':dict(top=(138,78,168),hair=(28,22,22),style='short',glasses=True,wide=1.02),
 'rel':dict(top=(150,110,170),hair=(40,32,30),style='bob',wide=1.0),
 # ละครสั้น น้ำพริกแม่
 'sua':dict(top=(238,126,40),hair=(24,20,22),style='curly',stache=True,wide=0.8),
 'moo':dict(top=(70,140,84),hair=(30,26,26),style='buzz',wide=1.4,squint=True),
 'oy':dict(top=(150,90,160),hair=(34,26,26),style='short',glasses=True,wide=1.05),
 'lee':dict(top=(232,232,226),vest=(64,72,92),hair=(26,24,24),style='flat',square=True,wide=1.02),
 'mbua':dict(top=(236,226,206),hair=(196,194,192),style='bun',flowers=True,wrinkles=True,wide=1.0),
 # บักบอย EP.3
 'boy':dict(top=(238,126,40),hair=(24,20,22),style='curly',stache=True),
 'tum':dict(top=(70,140,84),hair=(30,26,26),style='buzz',wide=1.28),
 'noi':dict(top=(150,90,160),hair=(30,22,22),style='bob',glasses=True),
 'mom':dict(top=(236,226,206),hair=(150,146,146),style='bun',flowers=True,wide=1.06),
 'staff':dict(top=(32,46,92),hair=(30,22,20),style='bob'),
 'yai':dict(top=(246,206,214),hair=(196,192,190),style='perm',flowers=True,wide=0.98),
 'own2':dict(top=(120,128,92),hair=(60,56,54),style='cap',capc=(200,60,50),wide=1.1),
 'wk1':dict(top=(86,118,160),hair=(30,26,26),style='cap',capc=(240,240,236)),
 'wk2':dict(top=(96,130,110),hair=(40,30,28),style='cap',capc=(70,90,140)),
 'jack':dict(top=(246,204,60),hair=(30,26,26),style='buzz',wide=1.38,cheeks=True),
 'boss':dict(top=(240,236,226),vest=(36,64,130),hair=(196,192,186),style='kimhat',wide=1.04),
}
SKIN={'yod':(140,92,62),'kp':(184,134,96),'bk':(190,138,100),'sp':(186,136,98),'ton':(132,88,60),'keng':(170,120,86),'vend':(192,142,104),'clerk':(214,166,128),'kru':(206,156,118),'dech':(128,84,58),'han':(230,196,164),'rel':(196,146,110),'sua':(150,98,66),'moo':(196,146,104),'oy':(214,166,126),'lee':(232,196,162),'mbua':(176,126,90),'yai':(232,196,166),'own2':(222,182,146),'wk1':(226,186,150),'wk2':(232,196,166),'boy':(150,98,66),'tum':(196,146,104),'noi':(214,166,126),'mom':(176,126,90),'staff':(226,180,144),'boss':(232,196,162),'jack':(236,204,172),'duean':(200,150,112)}
FLOOR=('pick_veg','cover_floor','slump','hug_floor','sit_ground','sit_floor','eat_floor','offer_floor','write_floor','read_floor','phone_sit')
STOOL=('ride','sit','eat_sit','laugh_sit','write_sit','offer')
FWD=('ride','pick_veg','hug','hug_floor','support','crouch_give','crouch_hug','hold_small','offer','offer_floor','give','receive','read_floor','write_floor','write_sit','lift','carry','carry_walk')
def draw(img,who,x,g,s,t,act='stand',face='neutral',mouth=0.0,blink=0.0,facing=0,prop=None,walk=None,look=0.0,gest=0.0,speaking=False,rich=False,sweat=0,down=0,pocket=False):
    if rich=='pj': L=dict(LOOK[who],top=(150,196,240),dots=True,stache=LOOK[who].get('stache'))
    elif rich is True: L=dict(LOOK[who],top=(34,34,46))
    elif rich=='uniform': L=dict(LOOK[who],vest=(70,80,100),tag=True)
    elif rich=='coat': L=dict(LOOK[who],top=(210,50,50),scarf=(250,210,60))
    elif rich=='wet': L=dict(LOOK[who],top=tuple(int(v*0.82) for v in LOOK[who]['top']))
    else: L=LOOK[who]
    c=rig.CHARS[who]; SK=SKIN[who]; SKD=sh(SK,0.78); top=L['top']; pants=(120,170,226) if rich in('pj','pjpants') else c['pants']
    u=s; ow=max(3,int(9*u)); d=ImageDraw.Draw(img); wide=L.get('wide',1.0)
    fc=facing if facing else 1
    if act in('shiver','shake'): x+=math.sin(t*70)*7*u
    if face=='cry': x+=math.sin(t*19)*3*u
    bob=0; lean=0
    if act in('laugh','laugh_sit'): bob=abs(math.sin(t*14))*14*u
    if act=='dance': bob=abs(math.sin(t*6))*22*u; x+=math.sin(t*3)*18*u
    if act=='sing': bob=abs(math.sin(t*4))*8*u
    if walk is not None: bob=abs(math.sin(walk*math.pi))*20*u
    y=g-bob
    floor=act in FLOOR; stool=act in STOOL; crouch=act.startswith('crouch')
    bw=140*u*wide; bh=350*u
    if floor: bh=320*u; by1=y-40*u
    elif stool: by1=y-175*u
    elif crouch: bh=320*u; by1=y-120*u
    else: by1=y-120*u
    by0=by1-bh+math.sin(t*2.4+len(who))*6*u
    # ---- ขา
    if floor:
        d.rounded_rectangle((x-bw*1.05,y-110*u,x+bw*1.05,y),55*u,fill=L.get('sarong',pants),outline=INK,width=ow)
        for side in(-1,1): d.rounded_rectangle((x+side*bw*0.95-44*u,y-62*u,x+side*bw*0.95+44*u,y),24*u,fill=(40,34,32),outline=INK,width=ow)
    elif stool or crouch:
        for side in(-1,1):
            kx=x+side*50*u+fc*80*u
            d.rounded_rectangle((x+side*50*u-28*u,by1-60*u,kx+28*u if fc>0 else x+side*50*u+28*u,by1),24*u,fill=pants,outline=INK,width=ow) if fc>0 else d.rounded_rectangle((kx-28*u,by1-60*u,x+side*50*u+28*u,by1),24*u,fill=pants,outline=INK,width=ow)
            gy=g-bob; d.rounded_rectangle((kx-26*u,by1-30*u,kx+26*u,gy-36*u),20*u,fill=pants,outline=INK,width=ow)
            d.rounded_rectangle((kx-40*u+fc*8*u,gy-48*u,kx+44*u+fc*8*u,gy),22*u,fill=(40,34,32),outline=INK,width=ow)
    elif L.get('sarong'):
        sc_=L['sarong']; sw=math.sin(walk*math.pi)*30*u if walk is not None else 0
        d.polygon([(x-bw*0.78,by1-60*u),(x+bw*0.78,by1-60*u),(x+bw*0.7+sw*0.3,y-40*u),(x-bw*0.7-sw*0.3,y-40*u)],fill=sc_,outline=INK)
        d.line([(x-bw*0.78,by1-60*u),(x+bw*0.78,by1-60*u),(x+bw*0.7+sw*0.3,y-40*u),(x-bw*0.7-sw*0.3,y-40*u),(x-bw*0.78,by1-60*u)],fill=INK,width=ow)
        for q in range(3): yy=by1+q*35*u; d.line((x-bw*0.74,yy,x+bw*0.74,yy),fill=sh(sc_,1.35),width=max(2,int(6*u)))
        for side in(-1,1): d.rounded_rectangle((x+side*40*u-38*u+side*sw*0.5,y-46*u,x+side*40*u+40*u+side*sw*0.5,y),22*u,fill=(40,34,32),outline=INK,width=ow)
    else:
        for side in(-1,1):
            sw=math.sin(walk*math.pi)*side*30*u if walk is not None else 0
            d.rounded_rectangle((x+side*48*u-26*u+sw,y-150*u,x+side*48*u+26*u+sw,y-30*u),20*u,fill=pants,outline=INK,width=ow)
            d.rounded_rectangle((x+side*48*u-40*u+sw+side*8*u,y-48*u,x+side*48*u+44*u+sw+side*8*u,y),22*u,fill=(40,34,32),outline=INK,width=ow)
    # ---- ลำตัวทรงไข่
    if act=='bow': lean=1
    bx0,bx1=x-bw,x+bw
    d.rounded_rectangle((bx0,by0,bx1,by1),110*u,fill=top,outline=INK,width=ow)
    if L.get('vest'):
        d.rounded_rectangle((bx0+8*u,by0+40*u,x-25*u,by1-8*u),70*u,fill=L['vest']); d.rounded_rectangle((x+25*u,by0+40*u,bx1-8*u,by1-8*u),70*u,fill=L['vest']); d.rounded_rectangle((bx0,by0,bx1,by1),110*u,outline=INK,width=ow)
    if L.get('dots'):
        for q in range(8):
            qx=bx0+55*u+(q%3)*85*u+(q//3%2)*40*u; qy=by0+110*u+(q//3)*75*u
            if qx<bx1-40*u and qy<by1-40*u: d.ellipse((qx-14*u,qy-14*u,qx+14*u,qy+14*u),fill=(252,236,215))
    if L.get('tag'): d.rounded_rectangle((x+30*u,by0+110*u,x+110*u,by0+160*u),8*u,fill=(250,250,250),outline=INK,width=max(2,int(4*u)))
    d.rounded_rectangle((x+bw*0.25,by0+ow*2,bx1-ow*2,by1-ow*2),90*u,fill=sh(L.get('vest',top),0.8) if L.get('vest') else sh(top,0.82))
    if L.get('flowers'):
        for q in range(9):
            qx=bx0+50*u+(q%3)*90*u+(q//3%2)*30*u; qy=by0+90*u+(q//3)*85*u
            if qx<bx1-40*u and qy<by1-40*u:
                for k in range(5): a_=k*1.2566; d.ellipse((qx+math.cos(a_)*14*u-11*u,qy+math.sin(a_)*14*u-11*u,qx+math.cos(a_)*14*u+11*u,qy+math.sin(a_)*14*u+11*u),fill=[(220,70,90),(240,150,40),(90,120,200)][q%3])
                d.ellipse((qx-7*u,qy-7*u,qx+7*u,qy+7*u),fill=(250,220,80))
    d.rounded_rectangle((bx0,by0,bx1,by1),110*u,outline=INK,width=ow)
    if L.get('scarf'):
        d.rounded_rectangle((x-120*u,by0+15*u,x+120*u,by0+85*u),35*u,fill=L['scarf'],outline=INK,width=ow)
        d.rounded_rectangle((x+40*u,by0+55*u,x+95*u,by0+210*u),20*u,fill=L['scarf'],outline=INK,width=ow)
    if rich is True:   # สูท + สร้อยทอง (ภาพฝันเศรษฐี)
        d.polygon([(x-60*u,by0+10*u),(x,by0+120*u),(x+60*u,by0+10*u)],fill=(250,250,250)); d.polygon([(x-14*u,by0+60*u),(x+14*u,by0+60*u),(x+20*u,by0+220*u),(x,by0+250*u),(x-20*u,by0+220*u)],fill=(200,30,40))
        d.arc((x-110*u,by0-40*u,x+110*u,by0+170*u),20,160,fill=(250,205,60),width=int(16*u))
    # ---- แขน (มุมจาก rig.act_pose ใช้เป็นแนวทาง)
    P=rig.act_pose(act,t,0,hash(who)%5)
    sy=by0+120*u; hands={}
    def arm(side,ex,ey):
        sx=x+side*(bw-8*u)
        mx_=(sx+ex)/2+side*25*u; my_=(sy+ey)/2+20*u   # แขนเส้นเดียวโค้งแบบเส้นก๋วยเตี๋ยว
        d.line((sx,sy,mx_,my_,ex,ey),fill=INK,width=int(30*u),joint='curve')
        d.ellipse((ex-30*u,ey-30*u,ex+30*u,ey+30*u),fill=SK,outline=INK,width=ow); hands[side]=(ex,ey)
    hr=235*u*(1.22 if rig.CHARS[who].get('child') else 1); hy=by0-hr*0.78; hx=x
    if act=='slump': hy+=hr*0.28; hx+=fc*hr*0.12; down=max(down,1)
    if act in('cover','cover_floor'): hy+=hr*0.12; down=max(down,1)
    if act=='bow': hy+=70*u; hx+=fc*70*u
    if crouch: hy+=10*u
    gw=math.sin(t*7)*gest
    for side in(-1,1):
        front=(side==fc)
        if act in('hug','hug_floor','crouch_hug'): ex=x+fc*(bw+110*u)+side*70*u; ey=by0+170*u+side*30*u
        elif act=='wave' and front: ex=x+fc*(bw+80*u)+math.sin(t*9)*40*u; ey=hy-hr*0.1
        elif act=='wipe_brow' and front: ex=hx+fc*hr*0.3+math.sin(t*6)*30*u; ey=hy-hr*0.5
        elif act=='hold_head': ex=hx+side*hr*0.92; ey=hy-hr*0.1+math.sin(t*3)*6*u
        elif act in('cover','cover_floor'): ex=hx+side*hr*0.32; ey=hy+hr*0.28+math.sin(t*11+side)*5*u
        elif act=='slump': ex=x+side*(bw+25*u); ey=by1+10*u
        elif act=='tremble': ex=x+fc*(bw+30*u)+side*55*u+math.sin(t*47+side)*6*u; ey=by0+180*u+math.sin(t*41)*6*u
        elif act=='ride': ex=x+fc*(bw+120*u)+side*30*u; ey=by0+150*u
        elif act=='pick_veg': ex=x+fc*(bw+30*u)+side*45*u+math.sin(t*7+side*2)*14*u; ey=by0+250*u+math.cos(t*7+side)*10*u
        elif act in FWD or (act=='eat_floor' or act=='eat_sit') and not front:
            ex=x+fc*(bw+40*u)+side*40*u; ey=by0+230*u
        elif act in('eat_floor','eat_sit') and front:
            c_=max(0,math.sin(t*1.8)); ex=x+fc*(bw-10*u); ey=by0+200*u-c_*200*u
        elif act in('phone','phone_sit') and front: ex=hx+fc*(hr*0.95); ey=hy+30*u
        elif act=='point' and front: ex=x+fc*(bw+230*u); ey=sy+10*u
        elif act=='pick_high': ex=x+side*(bw+40*u)+math.sin(t*5)*10*u; ey=hy-hr*1.1
        elif act in('laugh','laugh_sit'): ex=x+side*(bw+40*u); ey=sy-60*u+math.sin(t*14)*10*u
        elif act=='crouch_pick' and front: ex=x+fc*(bw+70*u); ey=g-60*u+math.sin(t*5.5)*15*u
        elif act=='bow': ex=x+side*(bw*0.6); ey=by1-30*u
        elif act=='lie': ex=x+side*(bw+10*u); ey=sy+170*u
        elif act=='dance': ex=x+side*(bw+70*u)+math.sin(t*6+side)*40*u; ey=hy-hr*0.15+math.sin(t*6+side*1.5)*45*u
        elif act=='sing' and front: ex=hx+fc*hr*0.78; ey=hy+hr*0.95
        elif act=='sing': ex=x+side*(bw+110*u)+math.sin(t*4)*25*u; ey=sy-70*u+math.sin(t*4)*25*u
        elif act=='sweep': ex=x+fc*(bw+20*u)+side*25*u+math.sin(t*5)*45*u; ey=by0+200*u+side*35*u
        elif act=='count' : ex=x+fc*(bw-10*u)+side*55*u+(math.sin(t*9)*18*u if front else 0); ey=by0+200*u-(abs(math.sin(t*9))*20*u if front else 0)
        else:
            up=gest*0.6 if (front and speaking) else 0
            ex=x+side*(bw+30*u)+side*gw*10*u; ey=sy+180*u-up*150*u
        arm(side,ex,ey)
    # ---- ของในมือ
    if prop and prop!='pillow' and not (act=='sing' and prop=='mic'):
        if act in FWD: px=x+fc*(bw+40*u); py=by0+215*u
        elif act in('eat_floor','eat_sit'): px,py=hands[-fc][0],hands[-fc][1]-10*u
        else: px,py=hands[fc][0],hands[fc][1]-20*u
        if act in('phone','phone_sit'): px,py=hands[fc][0],hands[fc][1]+20*u
        if act=='sing': px,py=hands[fc][0],hands[fc][1]+30*u
        if act in('sweep','count'): px,py=(hands[1][0]+hands[-1][0])/2,(hands[1][1]+hands[-1][1])/2-10*u
        rig.draw_prop(d,prop,(px,py),lambda v:v*u*1.55,t)
        if act in('eat_floor','eat_sit') and prop in('noodle','rice','ramyeon'):
            hx_,hy_=hands[fc]; d.line((hx_,hy_,hx_-fc*60*u,hy_-130*u),fill=(150,110,60),width=int(9*u)); d.line((hx_+12*u,hy_,hx_-fc*40*u,hy_-140*u),fill=(150,110,60),width=int(9*u))
    # ---- หัว
    if act in('laugh','laugh_sit'): hy-=abs(math.sin(t*14))*6*u
    if act=='lie': face='sleepy'
    head_(d,hx,hy,hr,u,who,face,mouth,blink>0.5,look,t,fc,down)
    if act=='sing' and prop=='mic':                       # ไมค์อยู่หน้าปาก (วาดทับหัว)
        hx_,hy_=hx+fc*hr*0.78,hy+hr*0.95; mx_,my_=hx+fc*hr*0.42,hy+hr*0.5
        d.line((hx_,hy_,mx_,my_),fill=(40,40,48),width=int(22*u)); d.ellipse((mx_-34*u,my_-34*u,mx_+34*u,my_+34*u),fill=(160,160,170),outline=INK,width=ow)
        d.ellipse((hx_-30*u,hy_-30*u,hx_+30*u,hy_+30*u),fill=SK,outline=INK,width=ow)
    if sweat: sweat_(d,hx,hy,hr,who,t,sweat)
    if pocket and not floor:   # ภาพวาดบ้านพับอยู่ในกระเป๋าเสื้อ
        px=x-fc*45*u; py=by0+150*u; d.rectangle((px-34*u,py-10*u,px+34*u,py+60*u),fill=sh(top,0.75),outline=INK,width=max(2,int(4*u)))
        d.polygon([(px-24*u,py-10*u),(px+20*u,py-10*u),(px+16*u,py-50*u),(px-20*u,py-46*u)],fill=(250,248,240),outline=INK); d.line((px-12*u,py-30*u,px+8*u,py-34*u),fill=(110,170,230),width=max(2,int(5*u)))
    if rich is True:
        for s_ in(-1,1): d.rounded_rectangle((hx+s_*hr*0.36-hr*0.27,hy-hr*0.08,hx+s_*hr*0.36+hr*0.27,hy+hr*0.3),int(hr*0.1),fill=(15,15,20))
        d.line((hx-hr*0.1,hy+hr*0.02,hx+hr*0.1,hy+hr*0.02),fill=(15,15,20),width=int(hr*0.06))
    return hx,hy,hr
def sweat_(d,hx,hy,hr,who,t,k):
    import random as _r
    rr=_r.Random(len(who)*7)
    for q in range(int(2+1.5*k)):
        ph=(t*0.35*(0.7+rr.random())+rr.random())%1; x=hx+(1 if q%2 else -1)*rr.uniform(0.62,0.82)*hr; y=hy-hr*0.55+rr.uniform(0,0.5)*hr+ph*hr*0.5; z=hr*(0.04+0.02*k)
        d.ellipse((x-z,y-z*1.3,x+z,y+z*1.3),fill=(215,238,252),outline=(110,160,200),width=2)
def head_(d,hx,hy,hr,u,who,face,talk,blink,look,t,fc=1,down=0):
    L=LOOK[who]; SK=SKIN[who]; ow=max(4,int(hr*0.035)); st=L['style']; hair=L['hair']
    if st=='bun': d.ellipse((hx-hr*0.42,hy-hr*1.38,hx+hr*0.42,hy-hr*0.68),fill=hair,outline=INK,width=ow)
    if st=='pigtail':
        for s_ in(-1,1):
            px=hx+s_*hr*1.12; py=hy-hr*0.05+math.sin(t*3+s_)*hr*0.03
            d.ellipse((px-hr*0.26,py-hr*0.2,px+hr*0.26,py+hr*0.55),fill=hair,outline=INK,width=ow); d.ellipse((hx+s_*hr*0.86-hr*0.1,hy-hr*0.32,hx+s_*hr*0.86+hr*0.1,hy-hr*0.12),fill=(230,60,80),outline=INK,width=max(2,ow-2))
    if st=='bob':
        for s_ in(-1,1): d.rounded_rectangle((hx+s_*hr*0.82-hr*0.3,hy-hr*0.5,hx+s_*hr*0.82+hr*0.3,hy+hr*0.62),int(hr*0.2),fill=hair,outline=INK,width=ow)
    if L.get('square'):
        d.rounded_rectangle((hx-hr*0.95,hy-hr*0.98,hx+hr*0.95,hy+hr*0.95),int(hr*0.32),fill=SK,outline=INK,width=ow)
        d.rounded_rectangle((hx+hr*0.55,hy-hr*0.9,hx+hr*0.9,hy+hr*0.88),int(hr*0.25),fill=sh(SK,0.86))
    else:
        d.ellipse((hx-hr,hy-hr,hx+hr,hy+hr),fill=SK,outline=INK,width=ow)
        d.chord((hx-hr+ow,hy-hr+ow,hx+hr-ow,hy+hr-ow),300,60,fill=sh(SK,0.84)); d.ellipse((hx-hr*0.93,hy-hr*0.95,hx+hr*0.78,hy+hr*0.93),fill=SK)
    for s_ in(-1,1): d.ellipse((hx+s_*hr*0.98-hr*0.12,hy-hr*0.05,hx+s_*hr*0.98+hr*0.12,hy+hr*0.22),fill=SK,outline=INK,width=ow)
    # ---- ผม/หมวก
    if st=='crop':   # ผมสั้นเรียบร้อย
        d.chord((hx-hr*1.01,hy-hr*1.05,hx+hr*1.01,hy+hr*0.12),180,360,fill=hair,outline=INK,width=ow)
        pts=[(hx-hr*0.98,hy-hr*0.42)]+[(hx-hr*0.8+i*hr*0.2,hy-hr*(0.5 if i%2 else 0.62)) for i in range(9)]+[(hx+hr*0.98,hy-hr*0.42),(hx+hr*0.98,hy-hr*0.8),(hx-hr*0.98,hy-hr*0.8)]
        d.polygon(pts,fill=hair)
        for s_ in(-1,1): d.rectangle((hx+s_*hr*0.9-hr*0.07,hy-hr*0.5,hx+s_*hr*0.9+hr*0.07,hy-hr*0.08),fill=hair)
    elif st=='pigtail':
        d.chord((hx-hr*1.04,hy-hr*1.06,hx+hr*1.04,hy+hr*0.3),180,360,fill=hair,outline=INK,width=ow)
        d.polygon([(hx-hr*0.92,hy-hr*0.38),(hx-hr*0.5,hy-hr*0.5),(hx-hr*0.1,hy-hr*0.42),(hx+hr*0.3,hy-hr*0.52),(hx+hr*0.92,hy-hr*0.38),(hx+hr*0.92,hy-hr*0.75),(hx-hr*0.92,hy-hr*0.75)],fill=hair)
        d.line((hx,hy-hr*1.0,hx,hy-hr*0.55),fill=sh(hair,1.8),width=max(2,ow-2))
    elif st=='bucket':   # หมวกบักเก็ตสีน้ำตาล
        hc=L.get('hatc',(140,96,58)); d.chord((hx-hr*1.0,hy-hr*0.95,hx+hr*1.0,hy+hr*0.2),180,360,fill=hair)
        d.polygon([(hx-hr*1.3,hy-hr*0.38),(hx-hr*0.95,hy-hr*0.62),(hx+hr*0.95,hy-hr*0.62),(hx+hr*1.3,hy-hr*0.38),(hx+hr*1.0,hy-hr*0.3),(hx-hr*1.0,hy-hr*0.3)],fill=sh(hc,0.85),outline=INK)
        d.line([(hx-hr*1.3,hy-hr*0.38),(hx-hr*0.95,hy-hr*0.62),(hx+hr*0.95,hy-hr*0.62),(hx+hr*1.3,hy-hr*0.38),(hx+hr*1.0,hy-hr*0.3),(hx-hr*1.0,hy-hr*0.3),(hx-hr*1.3,hy-hr*0.38)],fill=INK,width=ow)
        d.rounded_rectangle((hx-hr*0.82,hy-hr*1.18,hx+hr*0.82,hy-hr*0.56),int(hr*0.3),fill=hc,outline=INK,width=ow); d.rectangle((hx-hr*0.82,hy-hr*0.74,hx+hr*0.82,hy-hr*0.62),fill=sh(hc,0.6))
    elif st=='curly':   # ผมหยิกเป็นก้อนกลม ๆ
        for i in range(11):
            a=math.pi*(1.02+0.96*i/10); rr=hr*0.95
            cx_,cy_=hx+math.cos(a)*rr,hy+math.sin(a)*rr*0.95; q=hr*(0.24 if i%2 else 0.28)
            d.ellipse((cx_-q,cy_-q,cx_+q,cy_+q),fill=hair,outline=INK,width=max(2,ow-2))
        d.chord((hx-hr*0.97,hy-hr*1.0,hx+hr*0.97,hy+hr*0.2),180,360,fill=hair)
        for i in range(7): cx_=hx-hr*0.6+i*hr*0.2; d.arc((cx_-hr*0.1,hy-hr*0.55,cx_+hr*0.1,hy-hr*0.35),180,360,fill=(60,52,56),width=max(2,ow-2))
    elif st=='buzz':
        d.chord((hx-hr*0.99,hy-hr*0.99,hx+hr*0.99,hy+hr*0.25),180,360,fill=sh(hair,1.9))
        for i in range(40):
            a=math.pi*(1.05+0.9*(i*0.618%1)); rr=hr*(0.55+0.4*((i*0.37)%1)); d.point((hx+math.cos(a)*rr,hy+math.sin(a)*rr),fill=hair)
        d.arc((hx-hr,hy-hr,hx+hr,hy+hr),180,360,fill=INK,width=ow)
    elif st=='bob':
        d.chord((hx-hr*1.06,hy-hr*1.1,hx+hr*1.06,hy+hr*0.45),180,360,fill=hair,outline=INK,width=ow)
        d.polygon([(hx-hr*0.9,hy-hr*0.45),(hx+hr*0.3,hy-hr*0.62),(hx+hr*0.9,hy-hr*0.4),(hx+hr*0.9,hy-hr*0.7),(hx-hr*0.9,hy-hr*0.75)],fill=hair)
    elif st=='bun':
        d.chord((hx-hr*1.03,hy-hr*1.05,hx+hr*1.03,hy+hr*0.4),180,360,fill=hair,outline=INK,width=ow)
        for q in range(5): d.arc((hx-hr*0.85+q*hr*0.35,hy-hr*0.95,hx-hr*0.45+q*hr*0.35,hy-hr*0.4),200,330,fill=(205,205,205),width=max(2,ow-2))
    elif st=='short':   # ผมสั้นซอยหน้าม้าเฉียง
        d.chord((hx-hr*1.04,hy-hr*1.08,hx+hr*1.04,hy+hr*0.3),180,360,fill=hair,outline=INK,width=ow)
        d.polygon([(hx-hr*0.95,hy-hr*0.3),(hx-hr*0.2,hy-hr*0.62),(hx+hr*0.6,hy-hr*0.42),(hx+hr*0.95,hy-hr*0.5),(hx+hr*0.95,hy-hr*0.8),(hx-hr*0.95,hy-hr*0.8)],fill=hair)
        for s_ in(-1,1): d.rounded_rectangle((hx+s_*hr*0.92-hr*0.14,hy-hr*0.5,hx+s_*hr*0.92+hr*0.14,hy+hr*0.18),int(hr*0.1),fill=hair,outline=INK,width=max(2,ow-2))
    elif st=='flat':   # ผมสั้นเรียบทรงเหลี่ยม
        d.rounded_rectangle((hx-hr*0.98,hy-hr*1.12,hx+hr*0.98,hy-hr*0.45),int(hr*0.25),fill=hair,outline=INK,width=ow)
        d.rectangle((hx-hr*0.98,hy-hr*0.6,hx-hr*0.82,hy-hr*0.1),fill=hair); d.rectangle((hx+hr*0.82,hy-hr*0.6,hx+hr*0.98,hy-hr*0.1),fill=hair)
    elif st=='perm':   # ผมดัดสั้นหยิกฟูของคุณยาย
        d.chord((hx-hr*1.0,hy-hr*1.02,hx+hr*1.0,hy+hr*0.3),180,360,fill=hair)
        for i in range(13):
            a=math.pi*(1.0+i/12); rr=hr*0.98; q=hr*0.2
            for k in (0,1):
                cx_,cy_=hx+math.cos(a)*(rr-k*hr*0.25),hy+math.sin(a)*(rr-k*hr*0.25)*0.98-hr*0.05
                d.ellipse((cx_-q,cy_-q,cx_+q,cy_+q),fill=hair,outline=INK,width=max(2,ow-3))
    elif st=='cap':
        d.chord((hx-hr*1.0,hy-hr*1.0,hx+hr*1.0,hy+hr*0.2),180,360,fill=hair)
        d.chord((hx-hr*0.98,hy-hr*1.12,hx+hr*0.98,hy+hr*0.0),180,360,fill=L.get('capc',(200,60,50)),outline=INK,width=ow)
        d.ellipse((hx-hr*0.2+fc*hr*0.5,hy-hr*0.66,hx+hr*0.9+fc*hr*0.5,hy-hr*0.44),fill=L.get('capc',(200,60,50)),outline=INK,width=ow)
    elif st=='kimhat':
        d.chord((hx-hr*1.0,hy-hr*0.9,hx+hr*1.0,hy+hr*0.3),180,360,fill=hair,outline=INK,width=ow)
        d.ellipse((hx-hr*1.55,hy-hr*0.62,hx+hr*1.55,hy-hr*0.28),fill=(214,190,140),outline=INK,width=ow)
        d.chord((hx-hr*0.9,hy-hr*1.3,hx+hr*0.9,hy-hr*0.2),180,360,fill=(214,190,140),outline=INK,width=ow)
        d.rectangle((hx-hr*0.88,hy-hr*0.62,hx+hr*0.88,hy-hr*0.5),fill=(60,50,40))
    face_(d,hx,hy,hr,u,face,talk,blink,look,t,who,down)
def face_(d,cx,cy,r,u,E,talk,blink,look,t,who,down=0):
    L=LOOK[who]; ow=max(4,int(r*0.035)); W_=(255,255,255); ex=r*0.36; ey=cy+r*0.1; lx=look*0.5
    if E in('soft_stern',): E='stern'
    if E=='holdtears_light': E='holdtears'
    if E=='weak': E='tired'
    if E=='faint': blink=True
    closed = E in('laugh','proud','faint') or blink
    for s in(-1,1):
        x=cx+s*ex+lx*r*0.05
        if L.get('squint') and E not in('shock','awe','nervous','money','laugh','proud','sleepy'):
            d.line((x-r*0.16,ey,x+r*0.16,ey-r*0.02),fill=INK,width=int(ow*2.2)); d.arc((x-r*0.16,ey-r*0.08,x+r*0.16,ey+r*0.04),200,340,fill=INK,width=int(ow*1.2))
            if E in('holdtears','sad') : d.ellipse((x-r*0.04,ey+r*0.05,x+r*0.04,ey+r*0.16),fill=(120,190,250))
        elif E=='cry': d.arc((x-r*0.18,ey-r*0.06,x+r*0.18,ey+r*0.16),200,340,fill=INK,width=int(ow*1.8))
        elif E in('sleepy',): d.arc((x-r*0.17,ey-r*0.1,x+r*0.17,ey+r*0.12),20,160,fill=INK,width=int(ow*1.6))
        elif closed and E in('laugh','proud','happy','soft'): d.arc((x-r*0.19,ey-r*0.13,x+r*0.19,ey+r*0.15),200,340,fill=INK,width=int(ow*1.7))
        elif closed: d.line((x-r*0.17,ey,x+r*0.17,ey),fill=INK,width=int(ow*1.6))
        elif E=='money':
            sw,sh_=r*0.22,r*0.27; d.ellipse((x-sw,ey-sh_,x+sw,ey+sh_),fill=(255,236,120),outline=INK,width=int(ow*1.4))
            z=r*0.13; d.line([(x-z,ey-z),(x-z*0.5,ey+z),(x,ey-z*0.2),(x+z*0.5,ey+z),(x+z,ey-z)],fill=(40,140,60),width=int(ow*1.3),joint='curve')
            d.line((x-z*1.1,ey-z*0.05,x+z*1.1,ey-z*0.05),fill=(40,140,60),width=max(2,int(ow*0.8))); d.line((x-z*1.1,ey+z*0.35,x+z*1.1,ey+z*0.35),fill=(40,140,60),width=max(2,int(ow*0.8)))
            if (t*6)%1<0.5: d.line((x+sw*0.6,ey-sh_*1.2,x+sw*1.1,ey-sh_*1.6),fill=(255,230,90),width=ow)
        else:
            big={'shock':1.22,'awe':1.15,'nervous':1.12,'blank':1.08,'worry':1.05}.get(E,1.0); sw=r*0.2*big; sh_=r*0.25*big
            d.ellipse((x-sw,ey-sh_,x+sw,ey+sh_),fill=W_,outline=INK,width=int(ow*1.5))
            pr=r*{'shock':0.034,'nervous':0.04,'awe':0.075,'blank':0.03,'worry':0.045}.get(E,0.055)
            py=ey+(r*0.06 if E in('sad','holdtears','tired','smile_tired','dizzy') else 0)+down*r*0.09; px=x+lx*sw*0.4
            if E=='dizzy': px+=math.sin(t*3+s)*r*0.06; py+=math.cos(t*3)*r*0.04
            if E=='nervous': px+=math.sin(t*40)*r*0.01
            d.ellipse((px-pr,py-pr,px+pr,py+pr),fill=INK)
            if E in('awe','holdtears'): d.ellipse((px-pr*0.5,py-pr*0.9,px+pr*0.1,py-pr*0.3),fill=W_); d.ellipse((px+pr*0.2,py+pr*0.1,px+pr*0.6,py+pr*0.5),fill=W_)
            if E in('tired','flat','smug','smile_tired','dizzy'):   # เปลือกตาตกครึ่ง
                d.chord((x-sw-1,ey-sh_-1,x+sw+1,ey+sh_*0.15),180,360,fill=SKIN[who]); d.line((x-sw,ey-sh_*0.05,x+sw,ey-sh_*0.05),fill=INK,width=int(ow*1.6))
            if E=='tired': d.arc((x-sw*0.9,ey+sh_*0.6,x+sw*0.9,ey+sh_*1.35),20,160,fill=(120,100,110),width=max(2,ow-1))
        # คิ้ว
        by=ey-r*0.44
        if E in('angry','stern'): d.line((x-s*r*0.2,by+r*0.06,x+s*r*0.02,by-r*0.06),fill=INK,width=int(ow*2.2))
        elif E in('sad','holdtears','tired','nervous','cry','worry','faint','smile_tired','dizzy'): d.line((x-s*r*0.2,by-r*0.06,x+s*r*0.02,by+r*0.06),fill=INK,width=int(ow*2.0))
        elif E in('shock','awe','money','blank'): d.arc((x-r*0.2,by-r*0.22,x+r*0.2,by+r*0.04),200,340,fill=INK,width=int(ow*2))
        elif E=='puzzled': d.arc((x-r*0.18,by-(r*0.18 if s>0 else r*0.06),x+r*0.18,by+r*0.06),200,340,fill=INK,width=int(ow*2))
        elif E in('flat','smug'): d.line((x-r*0.18,by+r*0.04,x+r*0.18,by+r*0.04),fill=INK,width=int(ow*2))
        else: d.arc((x-r*0.2,by-r*0.12,x+r*0.2,by+r*0.1),205,335,fill=INK,width=int(ow*2))
    if L.get('wrinkles'):
        for k in range(2 if L['style'] not in('bun','perm','kimhat') else 0): d.arc((cx-r*0.35,cy-r*0.72+k*r*0.12,cx+r*0.35,cy-r*0.48+k*r*0.12),200,340,fill=sh(SKIN[who],0.7),width=max(2,ow-1))
        for s in(-1,1): d.arc((cx+s*r*0.62-r*0.12,ey-r*0.08,cx+s*r*0.62+r*0.12,ey+r*0.12),(300 if s>0 else 120),(60 if s>0 else 240),fill=sh(SKIN[who],0.7),width=max(2,ow-2)); d.arc((cx+s*r*0.36-r*0.18,cy+r*0.36,cx+s*r*0.36+r*0.18,cy+r*0.62),(270 if s>0 else 180),(360 if s>0 else 270),fill=sh(SKIN[who],0.72),width=max(2,ow-2))
    if L.get('glasses'):
        for s in(-1,1): d.rounded_rectangle((cx+s*ex-r*0.27,ey-r*0.25,cx+s*ex+r*0.27,ey+r*0.25),int(r*0.08),outline=(15,15,18),width=int(ow*1.5))
        d.line((cx-ex+r*0.27,ey-r*0.05,cx+ex-r*0.27,ey-r*0.05),fill=(15,15,18),width=int(ow*1.2))
    d.arc((cx-r*0.06,cy+r*0.3,cx+r*0.06,cy+r*0.42),90,270,fill=INK,width=max(2,ow-1))
    if E in('happy','laugh','shock','awe','money','holdtears','proud','nervous','soft','cry') or L.get('cheeks'):
        for s in(-1,1): d.ellipse((cx+s*r*0.56-r*0.11,cy+r*0.4,cx+s*r*0.56+r*0.11,cy+r*0.49),fill=(236,140,150))
    my=cy+r*0.63
    if L.get('stache'):   # หนวดบาง ๆ
        for s in(-1,1): d.polygon([(cx,my-r*0.12),(cx+s*r*0.3,my-r*0.06),(cx+s*r*0.26,my-r*0.02),(cx,my-r*0.07)],fill=(28,22,24))
    if L.get('mole'):   # ไฝใต้ตาซ้าย (ซ้ายของตัวละคร = ขวาของคนดู)
        mx_=cx+ex+r*0.1; my_=ey+r*0.3; d.ellipse((mx_-r*0.035,my_-r*0.035,mx_+r*0.035,my_+r*0.035),fill=(40,24,20))
    if L.get('beard'):   # เคราบาง ๆ
        import random as _r
        rr=_r.Random(11)
        for q in range(46):
            a=rr.uniform(0.12,0.88)*math.pi; rad=r*rr.uniform(0.74,0.93); x_=cx+math.cos(a)*rad; y_=cy+r*0.08+math.sin(a)*rad*0.98
            if y_>cy+r*0.5: d.ellipse((x_-r*0.016,y_-r*0.016,x_+r*0.016,y_+r*0.016),fill=sh(SKIN[who],0.55))
    open_=max(talk, {'shock':0.75,'laugh':0.8,'awe':0.5,'money':0.6}.get(E,0) if talk<0.12 else 0)
    if open_>0.12:   # ปากอ้า: ฟันบน + ลิ้นชมพู
        mw=r*(0.24+0.08*open_); mh=r*(0.1+0.3*open_)
        if E in('laugh','money','happy'): d.chord((cx-mw*1.2,my-mh*0.5,cx+mw*1.2,my+mh*1.1),0,180,fill=(70,22,30),outline=INK,width=ow); d.chord((cx-mw,my-mh*0.45,cx+mw,my+mh*0.3),0,180,fill=W_)
        else:
            d.ellipse((cx-mw,my-mh*0.45,cx+mw,my+mh),fill=(70,22,30),outline=INK,width=ow)
            d.chord((cx-mw*0.8,my-mh*0.45+ow,cx+mw*0.8,my+mh*0.3),180,360,fill=W_)
        d.chord((cx-mw*0.6,my+mh*0.25,cx+mw*0.6,my+mh*0.95),0,180,fill=(235,120,135))
    elif E=='cry': d.chord((cx-r*0.22,my-r*0.04,cx+r*0.22,my+r*0.3),180,360,fill=(70,22,30),outline=INK,width=ow)
    elif E=='faint': d.ellipse((cx-r*0.06,my,cx+r*0.06,my+r*0.08),fill=(70,22,30))
    elif E=='blank': d.line((cx-r*0.08,my+r*0.04,cx+r*0.08,my+r*0.04),fill=INK,width=int(ow*1.2))
    elif E in('happy','soft','proud','smile_tired'): d.arc((cx-r*0.24,my-r*0.18,cx+r*0.24,my+r*0.12),20,160,fill=INK,width=int(ow*1.3))
    elif E=='smug': d.line((cx-r*0.16,my+r*0.04,cx+r*0.06,my+r*0.04),fill=INK,width=int(ow*1.3)); d.arc((cx,my-r*0.12,cx+r*0.22,my+r*0.06),0,90,fill=INK,width=int(ow*1.3))
    elif E in('sad','holdtears','tired','angry','stern'): d.arc((cx-r*0.2,my+r*0.02,cx+r*0.2,my+r*0.2),200,340,fill=INK,width=int(ow*1.3))
    elif E in('nervous','worry'):
        pts=[(cx-r*0.24+i*r*0.08,my+r*0.06+(r*0.03 if i%2 else -r*0.03)) for i in range(7)]; d.line(pts,fill=INK,width=int(ow*1.2))
    elif E=='puzzled': d.line((cx-r*0.14,my+r*0.06,cx+r*0.18,my-r*0.02),fill=INK,width=int(ow*1.2))
    else: d.line((cx-r*0.16,my+r*0.04,cx+r*0.16,my+r*0.04),fill=INK,width=int(ow*1.2))
    if E=='cry':
        for s in(-1,1):
            x=cx+s*ex; d.line((x,ey+r*0.12,x+s*r*0.03,cy+r*0.75),fill=(140,200,245),width=int(r*0.07))
            for q in range(2):
                ph=(t*1.3+q*0.5+s*0.2)%1; yy=cy+r*0.6+ph*r*0.5; d.ellipse((x-r*0.04,yy,x+r*0.04,yy+r*0.1),fill=(140,200,245),outline=INK,width=2)
    if E in('holdtears','sad'):
        for s in(-1,1):
            ph=(t*0.8+s*0.25)%1; x=cx+s*ex; d.ellipse((x-r*0.05,ey+r*0.18+ph*r*0.4,x+r*0.05,ey+r*0.32+ph*r*0.4),fill=(140,200,245),outline=INK,width=2)
    if E in('shock','nervous'):   # หยดเหงื่อใหญ่
        sx,sy=cx+r*0.85,cy-r*0.55+((t*0.6)%1)*r*0.3; d.ellipse((sx-r*0.12,sy,sx+r*0.12,sy+r*0.26),fill=(130,205,240),outline=INK,width=ow); d.polygon([(sx-r*0.1,sy+r*0.08),(sx+r*0.1,sy+r*0.08),(sx,sy-r*0.14)],fill=(130,205,240))
        d.line((sx-r*0.1,sy+r*0.08,sx,sy-r*0.14,sx+r*0.1,sy+r*0.08),fill=INK,width=ow)
    if E=='angry':
        vx,vy=cx+r*0.75,cy-r*0.8
        for a in range(4): r_=a*math.pi/2+math.pi/4; d.line((vx+math.cos(r_)*r*0.05,vy+math.sin(r_)*r*0.05,vx+math.cos(r_)*r*0.17,vy+math.sin(r_)*r*0.17),fill=(220,40,40),width=int(ow*1.5))
    if E=='sleepy':
        for k in range(3): yy=cy-r*1.1-k*r*0.3-((t*30)%30); d.text((cx+r*0.9+k*r*0.2,yy),'z',fill=(235,235,245))
