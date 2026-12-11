# ตัวละคร 2D แบบแยกส่วน (ศีรษะ ลำตัว แขน 2 ท่อน ขา 2 ท่อน ปาก ตา) — ขยับได้ทุกเฟรม
import math
from PIL import ImageDraw
OUT=(38,28,30)
def sh(c,k): return tuple(max(0,min(255,int(v*k))) for v in c)
CHARS={
 'boy': dict(skin=(150,98,66),hair=(24,18,16),hstyle='wavy',top=(236,120,40),pants=(35,35,40),shoes=(70,50,40),
             build=0.86,height=1.0,nose='big',stache=True,sleeve='long'),
 'noi': dict(skin=(198,146,108),hair=(30,22,22),hstyle='short_f',top=(140,80,170),pants=(70,70,80),shoes=(90,60,60),
             build=1.25,height=0.93,glasses=True,nose='small',lash=True,sleeve='long'),
 'tum': dict(skin=(232,196,160),hair=(40,32,30),hstyle='buzz',top=(70,160,80),pants=(110,85,60),shoes=(60,60,60),
             build=1.35,height=0.95,nose='round',sleepy=True,sleeve='short'),
 'prae':dict(skin=(184,128,92),hair=(28,20,20),hstyle='pony',top=(60,170,180),pants=(40,50,80),shoes=(230,230,235),
             build=0.9,height=0.9,nose='small',lash=True,sleeve='long'),
 'wife':dict(skin=(228,190,156),hair=(55,45,45),hstyle='perm',top=(235,130,160),pants=(90,80,110),shoes=(120,80,90),
             build=1.1,height=0.86,nose='small',wrinkles=True,lash=True,sleeve='long',visor=True),
 'kim': dict(skin=(226,186,150),hair=(170,166,160),hstyle='gray',top=(245,242,235),vest=(35,50,90),pants=(150,135,100),shoes=(80,60,45),
             build=1.0,height=0.97,nose='small',wrinkles=True,hat=True,sleeve='long'),
}
def limb(d,p0,p1,p2,w,col):
    d.line([p0,p1,p2],fill=OUT,width=int(w+6),joint='curve')
    for p in (p0,p1,p2): d.ellipse((p[0]-(w+6)/2,p[1]-(w+6)/2,p[0]+(w+6)/2,p[1]+(w+6)/2),fill=OUT)
    d.line([p0,p1,p2],fill=col,width=int(w),joint='curve')
    for p in (p0,p1,p2): d.ellipse((p[0]-w/2,p[1]-w/2,p[0]+w/2,p[1]+w/2),fill=col)
def seg2(origin,a1,l1,a2,l2):
    x,y=origin; x1=x+l1*math.sin(a1); y1=y+l1*math.cos(a1); x2=x1+l2*math.sin(a1+a2); y2=y1+l2*math.cos(a1+a2)
    return (x1,y1),(x2,y2)
def draw(d,who,cx,ground,H,t=0.0,act='stand',phase=0.0,face='normal',mouth=0.0,blink=False,facing=1,prop=None,look=0.0,shake=0.0,pose=None,gest=0.0):
    c=CHARS[who]; H*=c['height']; u=H/1000; s=lambda v:v*u; bw=s(150)*c['build']
    if shake: cx+=shake
    sit=act in('sit','sleep_sit')
    TAU=2*math.pi; seed=(sum(map(ord,who))%10)/10
    # --- defaults: relaxed idle — น้ำหนักถ่ายซ้ายขวาเบาๆ แขนห้อยงอศอกนิด แกว่งตามลมหายใจ
    sway=math.sin(t*0.9+seed*6)*s(7); bob=0; lean=0.0
    la=0.08+0.04*math.sin(t*1.1+seed); ra=0.08+0.04*math.sin(t*1.1+seed+1.5); lel=rel=0.22
    th=[0.0,0.0]; kn=[0.05,0.05]
    if act in('walk','run'):
        run=act=='run'; A=0.36 if not run else 0.62; K=0.7 if not run else 1.3
        for i,off in enumerate((0.0,0.5)):
            p=(phase+off)%1; th[i]=A*math.sin(TAU*p)
            kn[i]=0.06+K*max(0.0,math.cos(TAU*p))**2        # เข่างอตอนก้าวเท้ามาข้างหน้า
        bob=0
        lean=0.07 if not run else 0.18; sway=0
        la=-0.75*th[0]*(1.6 if run else 1.0); ra=-0.75*th[1]*(1.6 if run else 1.0)
        lel=0.3+0.35*max(0,-math.sin(TAU*phase))+(0.9 if run else 0); rel=0.3+0.35*max(0,math.sin(TAU*phase))+(0.9 if run else 0)
    elif act=='bow': lean=0.55; la=ra=0.35; lel=rel=0.1
    elif act=='wave': ra=-2.6+0.35*math.sin(t*10); rel=-0.4
    elif act=='pick': ra=-2.5+0.22*math.sin(t*6); rel=-0.5+0.35*math.sin(t*6); la=-0.7; lel=-1.3; lean=-0.05
    elif act=='eat': ra=-0.9+0.35*max(0,math.sin(t*4)); rel=-2.3+0.3*max(0,math.sin(t*4)); la=-0.5; lel=-1.2
    elif act=='hold': la=ra=-0.75; lel=rel=-1.15; lean=0.03
    elif act=='shrug': la=ra=-1.2; lel=rel=1.6
    elif act=='point': ra=-1.45; rel=-0.1; la=0.15
    elif act=='stretch': la=-2.9+0.1*math.sin(t*3); ra=-2.9+0.1*math.sin(t*3+1); lel=rel=-0.1; lean=-0.08
    elif act=='count': ra=-0.9; rel=-1.4; la=-0.8; lel=-1.4
    elif act=='sleep_sit': lean=0.12; la=ra=0.3; lel=rel=0.6
    # --- ท่าทางประกอบการพูด: มือขยับตามจังหวะเสียง + พยักหน้า
    nod=0
    if gest>0.05 and act in('stand','sit'):
        g=min(1,gest); ra=-0.35-0.75*g+0.15*math.sin(t*5); rel=-0.9-0.4*g
        if g>0.5: la=-0.2-0.4*g; lel=-0.7
        nod=s(7)*g*math.sin(t*7)
    if pose: la,ra,lel,rel=pose.get('la',la),pose.get('ra',ra),pose.get('lel',lel),pose.get('rel',rel)
    breathe=math.sin(t*2.2+seed)*s(4)
    leg=s(330); hip_y=ground-leg+bob+(s(6)*(1-math.cos(sum(th)*0)) )
    hcx=cx+sway
    if act in('walk','run'):
        low=max(seg2((0,0),facing*th[i],leg*0.5,-facing*kn[i],leg*0.5)[1][1] for i in range(2))
        hip_y=ground-s(4)-low                                   # เท้าข้างที่ลงน้ำหนักแตะพื้นพอดี ตัวขึ้นลงตามธรรมชาติ
        if act=='run': hip_y-=s(14)*max(0,math.sin(2*TAU*phase))
    if sit: hip_y=ground-s(150); hcx=cx
    torso=s(330); hr=s(165)
    scx=hcx+facing*math.sin(lean)*torso; sh_y=hip_y-math.cos(lean)*torso+breathe
    hx=scx+facing*math.sin(lean)*s(150); hy=sh_y-hr*0.92+math.sin(lean)*s(40)+nod
    # ---- legs (ต้นขา-หน้าแข้ง-เท้าแบนกับพื้น)
    for i,side in enumerate((-1,1)):
        ox=hcx+side*bw*0.26
        if sit: p1=(ox+facing*s(160),hip_y+s(15)); p2=(p1[0],ground-s(12))
        else:
            p1,p2=seg2((ox,hip_y),facing*th[i],leg*0.5,-facing*kn[i],leg*0.5)
            if not act in('walk','run'): p2=(p2[0],min(p2[1],ground-s(4)))
        limb(d,(ox,hip_y),p1,p2,s(62)*min(1.25,c['build']),c['pants'] if side>0 else sh(c['pants'],0.85))
        toe=facing*s(22); lift=0
        if act in('walk','run'): lift=max(0,math.cos(TAU*((phase+(0.5 if i else 0))%1)))*s(6)
        d.ellipse((p2[0]-s(46)+toe,p2[1]-s(24)-lift,p2[0]+s(50)+toe,p2[1]+s(22)-lift),fill=c['shoes'],outline=OUT,width=max(2,int(s(6))))
    def arm(side,a,el,front):
        ox=scx+side*bw*0.48; oy=sh_y+s(45)
        p1,p2=seg2((ox,oy),side*0.12-facing*a,s(150),-facing*el,s(140))
        col=c['top'] if c['sleeve']=='long' else c['skin']
        limb(d,(ox,oy),p1,p2,s(50),col if front else sh(col,0.85))
        if c['sleeve']=='short': d.ellipse((ox-s(34),oy-s(30),ox+s(34),oy+s(50)),fill=c['top'],outline=OUT,width=max(2,int(s(5))))
        d.ellipse((p2[0]-s(30),p2[1]-s(30),p2[0]+s(30),p2[1]+s(30)),fill=c['skin'],outline=OUT,width=max(2,int(s(5))))
        return p2
    back=-facing
    arm(back,la if back<0 else ra,lel if back<0 else rel,False)
    # ---- torso: แคปซูลเอียงตามท่า (โค้ง/เดินโน้มตัว)
    top=c['top']; tw=bw; r_=int(min(tw/2,s(60)*c['build']))
    if abs(lean)<0.02:
        d.rounded_rectangle((hcx-tw/2,sh_y,hcx+tw/2,hip_y+s(30)),r_,fill=top,outline=OUT,width=max(3,int(s(8))))
        d.rounded_rectangle((hcx-tw/2+s(10),sh_y+s(10),hcx-tw/2+tw*0.3,hip_y+s(20)),int(s(40)),fill=sh(top,0.88))
        vx0,vx1=hcx,hcx
    else:
        A_=(scx,sh_y+r_); B_=(hcx,hip_y+s(30)-r_)
        d.line([A_,B_],fill=OUT,width=int(tw+s(16))); d.line([A_,B_],fill=top,width=int(tw))
        for P in (A_,B_):
            d.ellipse((P[0]-tw/2-s(8),P[1]-r_-s(8),P[0]+tw/2+s(8),P[1]+r_+s(8)),fill=OUT); d.ellipse((P[0]-tw/2,P[1]-r_,P[0]+tw/2,P[1]+r_),fill=top)
        d.line([A_,B_],fill=top,width=int(tw))
        vx0,vx1=scx,hcx
    if c.get('vest'):
        for side in(-1,1): d.polygon([(vx0+side*s(18),sh_y+s(10)),(vx0+side*tw/2,sh_y+s(25)),(vx1+side*tw/2,hip_y+s(25)),(vx1+side*s(18),hip_y+s(25))],fill=c['vest'],outline=OUT)
    d.line((hcx-tw/2+s(8),hip_y,hcx+tw/2-s(8),hip_y),fill=sh(c['pants'],0.7),width=max(3,int(s(14))))
    d.rectangle((hx-s(34),sh_y-s(40),hx+s(34),sh_y+s(14)),fill=sh(c['skin'],0.85))
    # ---- head
    if c.get('hat'): d.ellipse((hx-hr*1.75,hy-hr*0.95,hx+hr*1.75,hy-hr*0.45),fill=(215,190,120),outline=OUT,width=max(3,int(s(7))))
    hs=c['hstyle']
    if hs=='pony':
        sw=math.sin(t*3)*s(20); d.ellipse((hx-facing*hr*1.2-s(60)+sw,hy-hr*0.5,hx-facing*hr*1.2+s(60)+sw,hy+hr*0.9),fill=c['hair'],outline=OUT,width=max(3,int(s(6))))
    if hs=='perm':
        for k in range(12):
            a=math.radians(160+k*20); px=hx+hr*0.98*math.cos(a); py=hy-hr*0.05+hr*0.98*math.sin(a)
            d.ellipse((px-hr*0.3,py-hr*0.3,px+hr*0.3,py+hr*0.3),fill=c['hair'],outline=OUT,width=max(2,int(s(4))))
    if hs=='short_f': d.ellipse((hx-hr*1.12,hy-hr*1.12,hx+hr*1.12,hy+hr*0.75),fill=c['hair'],outline=OUT,width=max(3,int(s(8))))
    d.ellipse((hx-hr*0.95,hy-hr,hx+hr*0.95,hy+hr*0.95),fill=c['skin'],outline=OUT,width=max(3,int(s(8))))
    for side in(-1,1): d.ellipse((hx+side*hr*0.9-s(26),hy-s(20),hx+side*hr*0.9+s(26),hy+s(40)),fill=c['skin'],outline=OUT,width=max(2,int(s(5))))
    # hair
    if hs=='wavy':
        for k in range(9):
            a=math.radians(190+k*20); px=hx+hr*0.95*math.cos(a); py=hy-hr*0.1+hr*0.95*math.sin(a)
            d.ellipse((px-hr*0.32,py-hr*0.3,px+hr*0.32,py+hr*0.3),fill=c['hair'],outline=OUT,width=max(2,int(s(4))))
        d.chord((hx-hr*0.9,hy-hr*1.05,hx+hr*0.9,hy+hr*0.2),180,360,fill=c['hair'])
    elif hs=='short_f':
        d.chord((hx-hr*0.98,hy-hr*1.05,hx+hr*0.98,hy+hr*0.15),180,360,fill=c['hair'])
        for k in range(5): d.pieslice((hx-hr*0.9+k*hr*0.36,hy-hr*0.5,hx-hr*0.5+k*hr*0.36,hy-hr*0.1),0,180,fill=c['hair'])
    elif hs=='buzz':
        d.chord((hx-hr*0.95,hy-hr*1.0,hx+hr*0.95,hy+hr*0.05),180,360,fill=sh(c['hair'],1.6),outline=OUT,width=max(2,int(s(5))))
        for k in range(40):
            a=math.radians(185+k*4.3); r=hr*0.85; d.point((hx+r*math.cos(a),hy-hr*0.15+r*0.9*math.sin(a)),fill=c['hair'])
    elif hs=='pony':
        d.chord((hx-hr*0.97,hy-hr*1.05,hx+hr*0.97,hy+hr*0.1),180,360,fill=c['hair'])
        d.pieslice((hx-hr*0.95,hy-hr*0.75,hx+hr*0.2,hy-hr*0.05),180,300,fill=c['hair'])
        d.ellipse((hx-facing*hr*0.9-s(22),hy-hr*0.35,hx-facing*hr*0.9+s(22),hy-hr*0.1),fill=(230,80,90))
    elif hs=='perm':
        d.chord((hx-hr*0.97,hy-hr*1.05,hx+hr*0.97,hy+hr*0.05),180,360,fill=c['hair'])
    elif hs=='gray':
        d.chord((hx-hr*0.97,hy-hr*1.02,hx+hr*0.97,hy+hr*0.1),185,355,fill=c['hair'])
        for side in(-1,1): d.ellipse((hx+side*hr*0.82-hr*0.2,hy-hr*0.45,hx+side*hr*0.82+hr*0.2,hy+hr*0.25),fill=c['hair'])
    if c.get('hat'):
        d.chord((hx-hr*1.0,hy-hr*1.5,hx+hr*1.0,hy-hr*0.2),180,360,fill=(225,200,130),outline=OUT,width=max(3,int(s(7))))
        d.line((hx-hr*0.95,hy-hr*0.78,hx+hr*0.95,hy-hr*0.78),fill=(120,40,40),width=int(s(16)))
    if c.get('visor'):
        d.chord((hx-hr*1.05,hy-hr*0.9,hx+hr*1.05,hy-hr*0.3),180,360,fill=(250,250,250),outline=OUT,width=max(3,int(s(6))))
        d.pieslice((hx+facing*hr*0.1-hr*0.9,hy-hr*0.75,hx+facing*hr*0.1+hr*1.0,hy-hr*0.25),0 if facing>0 else 180,180 if facing>0 else 360,fill=(240,90,120),outline=OUT)
    # face
    fx=hx+facing*hr*0.08+look*hr*0.15; ey=hy+hr*0.02; ex=hr*0.38
    sl=c.get('sleepy') and face in('normal','talk')
    for side in(-1,1):
        px=fx+side*ex
        if blink or face in('happy','laugh') or face=='sleepy':
            if face=='sleepy' or blink: d.line((px-s(30),ey+s(4),px+s(30),ey+s(4)),fill=OUT,width=max(3,int(s(8))))
            else: d.arc((px-s(32),ey-s(18),px+s(32),ey+s(26)),200,340,fill=OUT,width=max(3,int(s(9))))
        elif face=='shock':
            d.ellipse((px-s(44),ey-s(56),px+s(44),ey+s(48)),fill=(255,255,255),outline=OUT,width=max(3,int(s(7))))
            d.ellipse((px-s(10),ey-s(10),px+s(10),ey+s(10)),fill=OUT)
        else:
            ry=s(40) if not sl else s(22); top_=ey-ry+(s(10) if sl else 0)
            d.ellipse((px-s(30),top_,px+s(30),ey+s(36)),fill=(255,255,255),outline=OUT,width=max(3,int(s(6))))
            ix=px+look*s(10)+facing*s(4); d.ellipse((ix-s(19),ey-s(18)+(s(10) if sl else 0),ix+s(19),ey+s(28)),fill=(60,40,30))
            d.ellipse((ix-s(10),ey-s(12)+(s(8) if sl else 0),ix+s(10),ey+s(8)),fill=OUT); d.ellipse((ix-s(2),ey-s(10)+(s(6) if sl else 0),ix+s(9),ey+s(1)),fill=(255,255,255))
            if sl: d.line((px-s(34),ey-s(4),px+s(34),ey-s(4)),fill=OUT,width=max(3,int(s(8))))
            if c.get('lash'): d.line((px+side*s(26),ey-s(30),px+side*s(40),ey-s(40)),fill=OUT,width=max(2,int(s(5))))
        # brows
        by=ey-s(62)-(s(26) if face=='shock' else 0); tl=s(12)*({'angry':1,'sad':-1,'worry':-1}.get(face,0))
        inner=by+tl; outer=by-tl
        bc=sh(c['hair'],0.7) if c['hstyle']!='gray' else (120,115,110)
        d.line((px-side*s(32)*-1 if False else px-s(32),inner if side>0 else outer,px+s(32),outer if side>0 else inner),fill=bc,width=max(3,int(s(10))))
        if c.get('glasses'):
            d.rounded_rectangle((px-s(52),ey-s(42),px+s(52),ey+s(42)),int(s(12)),outline=(20,20,22),width=max(3,int(s(9))))
    if c.get('glasses'): d.line((fx-ex+s(52),ey-s(5),fx+ex-s(52),ey-s(5)),fill=(20,20,22),width=max(3,int(s(8))))
    if c.get('wrinkles'):
        for side in(-1,1): d.arc((fx+side*ex-s(50),ey+s(10),fx+side*ex+s(50),ey+s(60)),20,160,fill=sh(c['skin'],0.75),width=max(2,int(s(4))))
        d.line((fx-s(40),hy-hr*0.62,fx+s(40),hy-hr*0.62),fill=sh(c['skin'],0.8),width=max(2,int(s(4))))
    # cheeks
    if who in('noi','tum','prae','wife') or face in('happy','laugh'):
        for side in(-1,1): d.ellipse((fx+side*ex*1.25-s(30),ey+s(48),fx+side*ex*1.25+s(30),ey+s(72)),fill=(235,140,130) if who!='boy' else (170,90,70))
    # nose
    nx=fx+facing*s(10); ny=ey+s(60)
    if c['nose']=='big': d.ellipse((nx-s(30),ny-s(24),nx+s(30),ny+s(26)),fill=sh(c['skin'],0.88),outline=OUT,width=max(2,int(s(5))))
    elif c['nose']=='round': d.ellipse((nx-s(18),ny-s(12),nx+s(18),ny+s(14)),fill=sh(c['skin'],0.9),outline=OUT,width=max(2,int(s(4))))
    else: d.arc((nx-s(12),ny-s(14),nx+s(12),ny+s(12)),300,100,fill=OUT,width=max(2,int(s(5))))
    if c.get('stache'): d.arc((nx-s(50),ny+s(12),nx+s(50),ny+s(56)),200,340,fill=OUT,width=max(3,int(s(7))))
    # mouth
    my=hy+hr*0.62
    if face=='shock':
        oh=s(70)+s(30)*mouth; d.ellipse((fx-s(34),my-s(16),fx+s(34),my+oh),fill=(90,30,35),outline=OUT,width=max(3,int(s(6)))); d.ellipse((fx-s(18),my+oh-s(28),fx+s(18),my+oh-s(6)),fill=(220,100,110))
    elif mouth>0.08:
        oh=s(12)+s(44)*min(1,mouth); w_=s(40) if face!='laugh' else s(55)
        d.chord((fx-w_,my-s(14),fx+w_,my+oh),0 if face in('happy','laugh') else -10,180 if face in('happy','laugh') else 190,fill=(90,30,35),outline=OUT,width=max(3,int(s(6))))
        if oh>s(30): d.ellipse((fx-s(16),my+oh-s(22),fx+s(16),my+oh-s(4)),fill=(220,100,110))
    elif face in('happy','laugh'): d.arc((fx-s(42),my-s(26),fx+s(42),my+s(20)),20,160,fill=OUT,width=max(3,int(s(8))))
    elif face in('sad','worry'): d.arc((fx-s(30),my,fx+s(30),my+s(34)),200,340,fill=OUT,width=max(3,int(s(7))))
    elif face=='sleepy' and act=='sleep_sit': d.ellipse((fx-s(10),my-s(4),fx+s(10),my+s(16)),fill=(90,30,35))
    else: d.line((fx-s(24),my+s(2),fx+s(24),my),fill=OUT,width=max(3,int(s(7))))
    if face=='shock':  # sweat + shock lines
        d.ellipse((hx+facing*hr*1.0-s(16),hy-hr*0.5,hx+facing*hr*1.0+s(16),hy-hr*0.2),fill=(150,210,250),outline=OUT,width=max(2,int(s(4))))
        for k in range(4):
            a=math.radians(210+k*40); r1=hr*1.25; r2=hr*1.55
            d.line((hx+r1*math.cos(a),hy+r1*math.sin(a),hx+r2*math.cos(a),hy+r2*math.sin(a)),fill=OUT,width=max(3,int(s(8))))
    if face=='sleepy' and act=='sleep_sit':
        for k in range(3): z=s(40+k*15); d.text((hx+hr*1.1+k*s(50),hy-hr*1.1-k*s(60)),'z',fill=OUT)
    # ---- front arm + prop
    p=arm(-back,ra if back<0 else la,rel if back<0 else lel,True)
    if prop:
        kind,pc,sz=prop; r=s(sz)
        if kind=='fruit': d.ellipse((p[0]-r,p[1]-r*2+s(20),p[0]+r,p[1]+s(20)),fill=pc,outline=OUT,width=max(3,int(s(6)))); d.ellipse((p[0]-r*0.5,p[1]-r*1.6,p[0]-r*0.1,p[1]-r*1.2),fill=sh(pc,1.25)); d.line((p[0],p[1]-r*2+s(20),p[0]+s(8),p[1]-r*2),fill=(90,60,30),width=max(3,int(s(8))))
        elif kind=='envelope': d.rectangle((p[0]-r,p[1]-r*0.65,p[0]+r,p[1]+r*0.35),fill=pc,outline=OUT,width=max(3,int(s(6)))); d.line((p[0]-r,p[1]-r*0.65,p[0],p[1]-r*0.1,p[0]+r,p[1]-r*0.65),fill=OUT,width=max(2,int(s(4))))
        elif kind=='bowl': d.chord((p[0]-r,p[1]-r*0.8,p[0]+r,p[1]+r*0.6),0,180,fill=pc,outline=OUT,width=max(3,int(s(6)))); d.ellipse((p[0]-r*0.8,p[1]-r*0.35,p[0]+r*0.8,p[1]-r*0.05),fill=(250,250,245))
        elif kind=='bag': d.polygon([(p[0]-r*0.6,p[1]-r),(p[0]+r*0.6,p[1]-r),(p[0]+r*0.8,p[1]+r),(p[0]-r*0.8,p[1]+r)],fill=pc,outline=OUT)
        elif kind=='bucket': d.polygon([(p[0]-r,p[1]),(p[0]+r,p[1]),(p[0]+r*0.75,p[1]+r*1.4),(p[0]-r*0.75,p[1]+r*1.4)],fill=pc,outline=OUT); d.arc((p[0]-r,p[1]-r*0.8,p[0]+r,p[1]+r*0.4),180,360,fill=OUT,width=max(2,int(s(5))))
    return (hx,hy,hr)
