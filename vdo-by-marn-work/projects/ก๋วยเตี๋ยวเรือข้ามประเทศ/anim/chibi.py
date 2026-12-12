# ตัวละครหัวกลมแบบคลิปแม่แบบ (ลายเส้นหนาสีน้ำตาลเข้ม + แรเงาเส้นขีด) สำหรับเรื่องก๋วยเตี๋ยวเรือ
import math
import numpy as np
from PIL import Image, ImageDraw
import rig
INK=(48,32,26)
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
LOOK={ # สีเสื้อ/ผม/ของประจำตัว
 'boy':dict(top=(236,128,44),hair=(30,24,22),style='crop'),
 'tum':dict(top=(72,136,88),hair=(30,24,22),style='cap',cap=(205,48,42),wide=1.14),
 'noi':dict(top=(152,92,156),hair=(36,26,24),style='bob',scarf=(244,200,80)),
 'mom':dict(top=(214,116,128),hair=(196,192,188),style='bun',dots=True,wide=1.06),
 'staff':dict(top=(32,46,92),hair=(30,22,20),style='pony',tag=True),
 'boss':dict(top=(240,236,226),vest=(32,46,82),hair=(200,196,190),style='gray',wide=1.04),
}
SKIN={'boy':(204,146,100),'tum':(186,130,90),'noi':(214,160,118),'mom':(200,146,106),'staff':(222,172,134),'boss':(226,186,150)}
FLOOR=('sit_floor','eat_floor','offer_floor','write_floor','read_floor','phone_sit')
STOOL=('sit','eat_sit','laugh_sit','write_sit','offer')
FWD=('hold_small','offer','offer_floor','give','receive','read_floor','write_floor','write_sit','lift','carry','carry_walk')
def draw(img,who,x,g,s,t,act='stand',face='neutral',mouth=0.0,blink=0.0,facing=0,prop=None,walk=None,look=0.0,gest=0.0,speaking=False):
    L=LOOK[who]; c=rig.CHARS[who]; SK=SKIN[who]; SKD=sh(SK,0.78); top=L['top']; pants=c['pants']
    u=s; ow=max(3,int(9*u)); d=ImageDraw.Draw(img); wide=L.get('wide',1.0)
    fc=facing if facing else 1
    bob=0; lean=0
    if act in('laugh','laugh_sit'): bob=abs(math.sin(t*14))*14*u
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
        d.rounded_rectangle((x-bw*1.05,y-110*u,x+bw*1.05,y),55*u,fill=pants,outline=INK,width=ow)
        for side in(-1,1): d.rounded_rectangle((x+side*bw*0.95-44*u,y-62*u,x+side*bw*0.95+44*u,y),24*u,fill=(40,34,32),outline=INK,width=ow)
    elif stool or crouch:
        for side in(-1,1):
            kx=x+side*50*u+fc*80*u
            d.rounded_rectangle((x+side*50*u-28*u,by1-60*u,kx+28*u if fc>0 else x+side*50*u+28*u,by1),24*u,fill=pants,outline=INK,width=ow) if fc>0 else d.rounded_rectangle((kx-28*u,by1-60*u,x+side*50*u+28*u,by1),24*u,fill=pants,outline=INK,width=ow)
            gy=g-bob; d.rounded_rectangle((kx-26*u,by1-30*u,kx+26*u,gy-36*u),20*u,fill=pants,outline=INK,width=ow)
            d.rounded_rectangle((kx-40*u+fc*8*u,gy-48*u,kx+44*u+fc*8*u,gy),22*u,fill=(40,34,32),outline=INK,width=ow)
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
    hatch_shape(img,(x,by0,bx1,by1),lambda md,ox,oy:md.rounded_rectangle((x+20*u+ox,by0+20*u+oy,bx1-8*u+ox,by1-8*u+oy),90*u,fill=255)); d=ImageDraw.Draw(img)
    if L.get('scarf'):
        d.rounded_rectangle((x-120*u,by0+15*u,x+120*u,by0+85*u),35*u,fill=L['scarf'],outline=INK,width=ow)
        d.rounded_rectangle((x+40*u,by0+55*u,x+95*u,by0+210*u),20*u,fill=L['scarf'],outline=INK,width=ow)
    # ---- แขน (มุมจาก rig.act_pose ใช้เป็นแนวทาง)
    P=rig.act_pose(act,t,0,hash(who)%5)
    sy=by0+120*u; hands={}
    def arm(side,ex,ey):
        sx=x+side*(bw-8*u)
        d.line((sx,sy,ex,ey),fill=INK,width=int(68*u)+ow*2); d.line((sx,sy,ex,ey),fill=top,width=int(68*u))
        d.ellipse((sx-34*u-1,sy-34*u,sx+34*u,sy+34*u),fill=top)
        d.ellipse((ex-36*u,ey-36*u,ex+36*u,ey+36*u),fill=SK,outline=INK,width=ow); hands[side]=(ex,ey)
    hr=215*u; hy=by0-hr*0.80; hx=x
    if act=='bow': hy+=70*u; hx+=fc*70*u
    if crouch: hy+=10*u
    gw=math.sin(t*7)*gest
    for side in(-1,1):
        front=(side==fc)
        if act in FWD or (act=='eat_floor' or act=='eat_sit') and not front:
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
        else:
            up=gest*0.6 if (front and speaking) else 0
            ex=x+side*(bw+30*u)+side*gw*10*u; ey=sy+180*u-up*150*u
        arm(side,ex,ey)
    # ---- ของในมือ
    if prop and prop!='pillow':
        if act in FWD: px=x+fc*(bw+40*u); py=by0+215*u
        elif act in('eat_floor','eat_sit'): px,py=hands[-fc][0],hands[-fc][1]-10*u
        else: px,py=hands[fc][0],hands[fc][1]-20*u
        if act in('phone','phone_sit'): px,py=hands[fc][0],hands[fc][1]+20*u
        rig.draw_prop(d,prop,(px,py),lambda v:v*u*1.55,t)
        if act in('eat_floor','eat_sit') and prop in('noodle','rice','ramyeon'):
            hx_,hy_=hands[fc]; d.line((hx_,hy_,hx_-fc*60*u,hy_-130*u),fill=(150,110,60),width=int(9*u)); d.line((hx_+12*u,hy_,hx_-fc*40*u,hy_-140*u),fill=(150,110,60),width=int(9*u))
    # ---- หัว
    if act in('laugh','laugh_sit'): hy-=abs(math.sin(t*14))*6*u
    d.ellipse((hx-hr,hy-hr,hx+hr,hy+hr),fill=SK,outline=INK,width=ow)
    for side in(-1,1): d.ellipse((hx+side*hr*0.97-30*u,hy-15*u,hx+side*hr*0.97+30*u,hy+55*u),fill=SK,outline=INK,width=ow)
    d.ellipse((hx-hr+ow,hy-hr+ow,hx+hr-ow,hy+hr-ow),fill=SK)
    hatch_shape(img,(hx-hr,hy-hr,hx+hr,hy+hr),lambda md,ox,oy:(md.ellipse((hx-hr+8*u+ox,hy-hr+8*u+oy,hx+hr-8*u+ox,hy+hr-8*u+oy),fill=255),md.ellipse((hx-hr*1.25+ox,hy-hr*1.15+oy,hx+hr*0.62+ox,hy+hr*0.95+oy),fill=0))); d=ImageDraw.Draw(img)
    hair=L['hair']; st=L['style']
    if st=='crop':
        d.chord((hx-hr*1.02,hy-hr*1.06,hx+hr*1.02,hy+hr*0.45),180,360,fill=hair,outline=INK,width=ow)
        for q in range(-3,4): d.polygon([(hx+q*hr*0.25-hr*0.13,hy-hr*0.32),(hx+q*hr*0.25+hr*0.13,hy-hr*0.32),(hx+q*hr*0.25+hr*0.02,hy-hr*0.15)],fill=hair)
        for q in range(-2,3): d.polygon([(hx+q*hr*0.32-hr*0.12,hy-hr*0.98+abs(q)*hr*0.08),(hx+q*hr*0.32+hr*0.12,hy-hr*0.98+abs(q)*hr*0.08),(hx+q*hr*0.36,hy-hr*1.16+abs(q)*hr*0.1)],fill=hair,outline=INK)
    elif st=='cap':
        d.chord((hx-hr*1.0,hy-hr*0.9,hx+hr*1.0,hy+hr*0.35),180,360,fill=hair,outline=INK,width=ow)
        d.chord((hx-hr*1.02,hy-hr*1.1,hx+hr*1.02,hy+hr*0.2),180,360,fill=L['cap'],outline=INK,width=ow)
        d.rounded_rectangle((hx+fc*hr*0.2-hr*0.75,hy-hr*0.5,hx+fc*hr*0.2+hr*0.75+fc*hr*0.4,hy-hr*0.34),20*u,fill=sh(L['cap']),outline=INK,width=ow)
        d.ellipse((hx-22*u,hy-hr*1.12,hx+22*u,hy-hr*1.0+12*u),fill=sh(L['cap']),outline=INK,width=max(2,int(4*u)))
    elif st=='bob':
        for side in(-1,1): d.rounded_rectangle((hx+side*hr*0.8-hr*0.32,hy-hr*0.5,hx+side*hr*0.8+hr*0.32,hy+hr*0.55),40*u,fill=hair,outline=INK,width=ow)
        d.chord((hx-hr*1.08,hy-hr*1.1,hx+hr*1.08,hy+hr*0.5),180,360,fill=hair,outline=INK,width=ow)
        d.chord((hx-hr*0.9,hy-hr*0.62,hx+hr*0.5,hy+hr*0.05),180,360,fill=hair)
    elif st=='bun':
        d.ellipse((hx-hr*0.45,hy-hr*1.4,hx+hr*0.45,hy-hr*0.7),fill=hair,outline=INK,width=ow)
        d.chord((hx-hr*1.04,hy-hr*1.06,hx+hr*1.04,hy+hr*0.5),180,360,fill=hair,outline=INK,width=ow)
        for q in range(4): d.arc((hx-hr*0.8+q*hr*0.4,hy-hr*0.95,hx-hr*0.4+q*hr*0.4,hy-hr*0.4),200,330,fill=sh(hair,0.7),width=max(2,int(4*u)))
    elif st=='pony':
        d.ellipse((hx-fc*hr*1.15-hr*0.28,hy-hr*0.55,hx-fc*hr*1.15+hr*0.28,hy+hr*0.45),fill=hair,outline=INK,width=ow)
        d.chord((hx-hr*1.04,hy-hr*1.08,hx+hr*1.04,hy+hr*0.45),180,360,fill=hair,outline=INK,width=ow)
        d.chord((hx-hr*0.2,hy-hr*0.7,hx+hr*0.95,hy+hr*0.0),180,360,fill=hair)
    elif st=='gray':
        d.chord((hx-hr*1.02,hy-hr*1.0,hx+hr*1.02,hy+hr*0.35),180,360,fill=hair,outline=INK,width=ow)
        d.chord((hx-hr*1.15,hy-hr*1.3,hx+hr*1.15,hy-hr*0.1),180,360,fill=(70,62,52),outline=INK,width=ow)
        d.rounded_rectangle((hx-hr*1.3,hy-hr*0.78,hx+hr*1.3,hy-hr*0.6),20*u,fill=(70,62,52),outline=INK,width=ow)
    # ---- หน้า
    if act=='lie': face='sleepy'
    face_(d,hx,hy,hr,u,face,mouth,blink>0.5,look,t,who)
    if act=='bow': pass
    return hx,hy,hr
def face_(d,hx,hy,hr,u,face,talk,blink,look,t,who):
    ex=look*hr*0.12; ey=hy+hr*0.05; lw=max(4,int(11*u)); W_=(255,255,255)
    closed=face in('laugh','proud') or blink
    for side in(-1,1):
        cx=hx+side*hr*0.36+ex
        if face=='sleepy' or face=='tired':
            d.arc((cx-26*u,ey-26*u,cx+26*u,ey+12*u),20,160,fill=INK,width=lw)
            if face=='tired': d.arc((cx-24*u,ey+10*u,cx+24*u,ey+36*u),20,160,fill=sh((206,150,104),0.7),width=max(2,int(4*u)))
        elif closed and face in('laugh','proud','happy','soft'):
            d.arc((cx-26*u,ey-14*u,cx+26*u,ey+30*u),200,340,fill=INK,width=lw)
        elif closed: d.line((cx-22*u,ey,cx+22*u,ey),fill=INK,width=lw)
        elif face=='shock':
            d.ellipse((cx-32*u,ey-40*u,cx+32*u,ey+40*u),fill=W_,outline=INK,width=max(3,int(6*u))); d.ellipse((cx-11*u,ey-11*u,cx+11*u,ey+11*u),fill=INK)
        elif face=='soft':
            d.arc((cx-26*u,ey-18*u,cx+26*u,ey+26*u),200,340,fill=INK,width=lw)
        else:
            big=1.2 if face=='awe' else 1.0
            d.ellipse((cx-19*u*big,ey-30*u*big,cx+19*u*big,ey+30*u*big),fill=INK); d.ellipse((cx-9*u,ey-22*u,cx+3*u,ey-10*u),fill=W_)
            if face=='awe' or face.startswith('holdtears'): d.ellipse((cx+2*u,ey+4*u,cx+10*u,ey+12*u),fill=W_)
        # คิ้ว
        by=ey-64*u
        if face in('angry','stern','soft_stern'): tilt=1 if face!='soft_stern' else 0.5
        elif face in('sad','holdtears_light','tired','puzzled' if side<0 else '_'): tilt=-1
        else: tilt=0
        if face=='puzzled' and side>0: by-=16*u
        if face=='shock': by-=18*u
        d.line((cx-34*u,by-side*tilt*14*u*-1,cx+34*u,by+side*tilt*14*u*-1),fill=INK,width=max(4,int(13*u)))
    # แก้มแดง
    if face not in('angry','stern','shock'):
        for side in(-1,1): d.ellipse((hx+side*hr*0.49-hr*0.13+ex,hy+hr*0.28,hx+side*hr*0.49+hr*0.13+ex,hy+hr*0.42),fill=(236,140,120))
    d.arc((hx-14*u+ex,hy+hr*0.12,hx+14*u+ex,hy+hr*0.3),200,340,fill=(150,100,70),width=max(2,int(5*u)))
    my=hy+hr*0.5; mx=hx+ex
    if talk>0.12:
        o=talk*40*u; d.chord((mx-38*u,my-o*0.3-6*u,mx+38*u,my+o+8*u),0,180,fill=(130,40,40),outline=INK,width=max(3,int(6*u)))
    elif face in('laugh','awe'):
        d.chord((mx-46*u,my-24*u,mx+46*u,my+50*u),0,180,fill=(130,40,40),outline=INK,width=max(3,int(6*u))); d.chord((mx-30*u,my+16*u,mx+30*u,my+46*u),180,360,fill=(230,110,110))
    elif face=='shock': d.ellipse((mx-18*u,my-14*u,mx+18*u,my+30*u),fill=(130,40,40),outline=INK,width=max(3,int(6*u)))
    elif face in('happy','soft','proud'): d.arc((mx-34*u,my-30*u,mx+34*u,my+18*u),20,160,fill=INK,width=max(3,int(8*u)))
    elif face in('sad','holdtears_light','tired','angry','stern','soft_stern'): d.arc((mx-28*u,my,mx+28*u,my+40*u),200,340,fill=INK,width=max(3,int(8*u)))
    elif face=='puzzled': d.line((mx-20*u,my+6*u,mx+24*u,my-4*u),fill=INK,width=max(3,int(7*u)))
    else: d.line((mx-28*u,my,mx+28*u,my),fill=INK,width=max(3,int(7*u)))
    if face.startswith('holdtears') or face=='sad':
        tt=(t*0.8)%1
        if face.startswith('holdtears'):
            for side in(-1,1): cx=hx+side*hr*0.36+ex; d.ellipse((cx-9*u,ey+34*u+tt*60*u,cx+9*u,ey+56*u+tt*60*u),fill=(140,200,245),outline=INK,width=2)
    if face=='puzzled':
        pass
    if face=='angry':
        vx,vy=hx+hr*0.75,hy-hr*0.75
        for a in range(4): r_=a*math.pi/2+math.pi/4; d.line((vx+math.cos(r_)*12*u,vy+math.sin(r_)*12*u,vx+math.cos(r_)*40*u,vy+math.sin(r_)*40*u),fill=(220,40,40),width=max(3,int(9*u)))
