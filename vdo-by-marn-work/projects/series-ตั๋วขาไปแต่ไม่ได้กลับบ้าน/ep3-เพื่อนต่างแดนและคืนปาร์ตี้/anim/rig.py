# ตัวละคร 2D "เงินวอนแลกน้ำตา" — แยกส่วนขยับได้ + ใบหน้าแสดงอารมณ์ละเอียด (คิ้วใน/นอก เปลือกตา น้ำตา ริ้วรอย ปาก)
import math, random
from PIL import ImageDraw
OUT=(40,30,30)
def sh(c,k): return tuple(max(0,min(255,int(v*k))) for v in c)
def mix(a,b,k): return tuple(int(a[i]*(1-k)+b[i]*k) for i in range(3))
CHARS={
 'ek':  dict(skin=(150,100,70),hair=(22,18,16),hstyle='crop',top=(78,84,96),pants=(48,58,74),shoes=(45,45,45),build=1.02,height=1.0,stubble=0.6,age=0.25,male=True,sleeve='long'),
 'fon': dict(skin=(190,135,100),hair=(24,18,18),hstyle='pony',top=(214,160,172),pants=(60,60,74),shoes=(226,226,230),build=0.9,height=0.93,lash=True,age=0.15,scarf=(232,190,70),sleeve='long'),
 'tong':dict(skin=(135,88,60),hair=(20,16,16),hstyle='buzz',top=(200,70,46),pants=(60,60,50),shoes=(45,45,45),build=1.1,height=0.99,stubble=0.9,age=0.35,cap=(30,58,110),male=True,sleeve='short',stripe=(240,240,240)),
 'kim': dict(skin=(222,180,145),hair=(200,196,188),hstyle='gray',top=(238,234,226),vest=(31,44,78),pants=(122,110,82),shoes=(74,58,42),build=1.0,height=0.96,age=0.9,hat=True,male=True,sleeve='long'),
 'bua': dict(skin=(165,112,82),hair=(170,166,160),hstyle='bun',top=(106,142,94),pants=(74,58,90),shoes=(90,74,58),build=1.05,height=0.88,age=1.0,lash=False,sleeve='long',dots=(240,220,200)),
 'phum':dict(skin=(160,106,74),hair=(20,16,16),hstyle='kid',top=(242,242,240),pants=(42,58,106),shoes=(232,232,232),build=0.85,height=0.62,age=0,child=True,male=True,sleeve='short'),
 'w1':  dict(skin=(172,118,82),hair=(26,20,20),hstyle='short_f',top=(90,122,154),pants=(58,58,58),shoes=(42,42,42),build=0.95,height=0.92,age=0.4,lash=True,scarf=(138,90,160),sleeve='long'),
 'yai': dict(skin=(232,196,166),hair=(196,192,190),hstyle='gray',top=(246,206,214),pants=(110,84,130),shoes=(90,74,58),build=0.95,height=0.85,age=1.0,sleeve='long'),
 'own2':dict(skin=(222,182,146),hair=(60,56,54),hstyle='crop',top=(120,128,92),pants=(70,70,64),shoes=(60,50,40),build=1.05,height=0.97,age=0.7,male=True,sleeve='long'),
 'wk1': dict(skin=(226,186,150),hair=(30,26,26),hstyle='crop',top=(86,118,160),pants=(60,60,64),shoes=(45,45,45),build=1.0,height=0.97,age=0.3,male=True,sleeve='long'),
 'wk2': dict(skin=(232,196,166),hair=(40,30,28),hstyle='short_f',top=(210,180,96),pants=(70,60,64),shoes=(45,45,45),build=0.95,height=0.92,age=0.4,sleeve='long'),
 'yod': dict(skin=(140,92,62),hair=(22,18,18),hstyle='crop',top=(46,84,150),pants=(26,26,30),shoes=(45,45,45),build=0.85,height=1.08,age=0.2,male=True,sleeve='long'),
 'kp':  dict(skin=(176,126,90),hair=(200,198,196),hstyle='bun',top=(232,214,226),pants=(74,58,90),shoes=(90,74,58),build=0.9,height=0.86,age=1.0,sleeve='long'),
 'bk':  dict(skin=(190,138,100),hair=(28,22,22),hstyle='bob',top=(246,150,186),pants=(60,70,120),shoes=(240,240,240),build=0.85,height=0.6,age=0,child=True,sleeve='short'),
 'dech':dict(skin=(128,84,58),hair=(22,18,18),hstyle='crop',top=(38,92,58),pants=(60,60,56),shoes=(45,45,45),build=1.3,height=1.02,age=0.5,male=True,sleeve='long'),
 'jack':dict(skin=(236,204,172),hair=(30,26,26),hstyle='buzz',top=(246,204,60),pants=(70,74,90),shoes=(45,45,45),build=1.32,height=0.96,age=0.1,male=True,sleeve='short'),
 'duean':dict(skin=(200,150,112),hair=(28,22,22),hstyle='short_f',top=(138,78,168),pants=(58,58,70),shoes=(42,42,42),build=1.0,height=0.92,age=0.45,lash=True,sleeve='long'),
 'han': dict(skin=(230,196,164),hair=(150,146,140),hstyle='gray',hat=True,vest=(128,88,56),top=(222,216,198),pants=(90,84,70),shoes=(60,50,40),build=1.0,height=0.96,age=0.8,male=True,sleeve='long'),
 'sp':  dict(skin=(186,136,98),hair=(34,28,26),hstyle='short_f',top=(84,156,92),pants=(60,56,70),shoes=(60,50,40),build=1.3,height=0.92,age=0.6,sleeve='short'),
 'ton': dict(skin=(132,88,60),hair=(26,22,20),hstyle='crop',top=(186,84,58),pants=(70,66,60),shoes=(45,45,45),build=1.1,height=1.0,age=0.5,male=True,sleeve='short'),
 'keng':dict(skin=(170,120,86),hair=(20,18,18),hstyle='crop',top=(48,52,64),pants=(60,70,110),shoes=(240,240,240),build=0.95,height=1.02,age=0.3,male=True,sleeve='short'),
 'vend':dict(skin=(192,142,104),hair=(40,30,28),hstyle='bob',top=(232,150,60),pants=(80,60,60),shoes=(60,50,40),build=1.1,height=0.9,age=0.5,sleeve='short'),
 'clerk':dict(skin=(214,166,128),hair=(30,24,22),hstyle='bob',top=(240,240,236),pants=(40,40,50),shoes=(30,30,30),build=1.0,height=0.92,age=0.3,sleeve='long'),
 'kru': dict(skin=(206,156,118),hair=(36,28,26),hstyle='short_f',top=(236,236,240),pants=(40,40,60),shoes=(30,30,30),build=1.0,height=0.93,age=0.4,sleeve='long'),
 'rel': dict(skin=(196,146,110),hair=(40,32,30),hstyle='bun',top=(150,110,170),pants=(60,56,70),shoes=(60,50,40),build=1.0,height=0.9,age=0.6,sleeve='long'),
 'sua': dict(skin=(168,114,80),hair=(20,16,16),hstyle='crop',top=(235,125,40),pants=(52,62,86),shoes=(45,45,45),build=0.85,height=1.0,age=0.1,male=True,sleeve='long'),
 'moo': dict(skin=(196,146,104),hair=(20,16,16),hstyle='buzz',top=(70,130,85),pants=(60,60,52),shoes=(45,45,45),build=1.25,height=0.95,age=0.2,male=True,sleeve='short'),
 'oy':  dict(skin=(214,166,126),hair=(26,20,20),hstyle='short_f',top=(150,90,150),pants=(58,58,64),shoes=(42,42,42),build=1.05,height=0.92,age=0.5,sleeve='long'),
 'lee': dict(skin=(232,196,162),hair=(26,24,24),hstyle='crop',top=(232,232,226),pants=(60,64,74),shoes=(40,40,40),build=1.02,height=0.98,age=0.6,male=True,sleeve='long'),
 'mbua':dict(skin=(176,126,90),hair=(196,194,192),hstyle='bun',top=(236,226,206),pants=(74,58,90),shoes=(90,74,58),build=1.0,height=0.88,age=1.0,sleeve='long'),
 'boy': dict(skin=(168,114,80),hair=(20,16,16),hstyle='crop',top=(235,125,40),pants=(52,62,86),shoes=(45,45,45),build=0.98,height=0.98,stubble=0.15,age=0.05,male=True,sleeve='long'),
 'tum': dict(skin=(140,92,64),hair=(20,16,16),hstyle='buzz',top=(70,130,85),pants=(60,60,52),shoes=(45,45,45),build=1.15,height=0.97,stubble=0.7,age=0.25,cap=(200,40,40),male=True,sleeve='short'),
 'noi': dict(skin=(180,125,90),hair=(26,20,20),hstyle='short_f',top=(150,90,150),pants=(58,58,64),shoes=(42,42,42),build=1.0,height=0.92,age=0.45,lash=True,scarf=(240,200,90),sleeve='long'),
 'mom': dict(skin=(165,112,82),hair=(170,166,160),hstyle='bun',top=(200,110,120),pants=(74,58,90),shoes=(90,74,58),build=1.05,height=0.88,age=0.95,lash=False,sleeve='long',dots=(250,230,210)),
 'staff':dict(skin=(205,150,115),hair=(24,18,18),hstyle='pony',top=(27,38,79),pants=(50,50,60),shoes=(230,230,235),build=0.9,height=0.93,lash=True,age=0.05,sleeve='short'),
 'boss':dict(skin=(222,180,145),hair=(200,196,188),hstyle='gray',top=(238,234,226),vest=(31,44,78),pants=(122,110,82),shoes=(74,58,42),build=1.0,height=0.96,age=0.9,hat=True,male=True,sleeve='long'),
 'w2':  dict(skin=(128,84,58),hair=(24,18,18),hstyle='crop',top=(106,122,74),pants=(46,46,52),shoes=(42,42,42),build=1.08,height=0.98,stubble=0.7,age=0.5,male=True,capF=(200,180,138),sleeve='long'),
}
# ---- อารมณ์ใบหน้า (ค่ากลางที่ผสมกันได้)
FACES={
 'neutral':{}, 'normal':{}, 'talk':{},
 'tired':dict(lid=0.6,bin=0.3,frown=0.25,jaw=0.12,droop=0.1),
 'happy':dict(lid=0.75,low=0.35,smile=0.85,bout=0.15,blush=0.5,cheek=1),
 'soft':dict(lid=0.88,low=0.15,smile=0.4,bin=0.2,cheek=0.4),
 'laugh':dict(lid=0.15,low=0.6,smile=1,jaw=0.6,teeth=1,blush=0.6,cheek=1,bout=0.2),
 'shock':dict(lid=1.35,bin=0.9,bout=0.9,jaw=0.55),
 'awe':dict(lid=1.2,bin=0.45,bout=0.6,jaw=0.3,smile=0.15),
 'sad':dict(lid=0.68,bin=0.9,frown=0.6,look_down=0.6,droop=0.15),
 'holdtears':dict(lid=0.72,bin=1,frown=0.5,press=0.8,tear=0.6,wet=1,chin=0.7,droop=0.1),
 'holdtears_light':dict(lid=0.78,bin=0.7,frown=0.35,press=0.6,tear=0.3,wet=0.6,chin=0.4),
 'cry':dict(lid=0.3,bin=1,frown=0.9,jaw=0.3,tear=1,wet=1,stretch=0.8,chin=0.5,blush=0.5,droop=0.35,look_down=0.8),
 'worry':dict(lid=1.0,bin=0.65,bdown=0.2,press=0.4,frown=0.2),
 'puzzled':dict(bin=0.3,boutL=0.7,lid=1.0,jaw=0.08,tilt=1),
 'stern':dict(bdown=0.8,lid=0.78,press=0.5,frown=0.3),
 'soft_stern':dict(bdown=0.35,lid=0.88,smile=0.12),
 'smile_small':dict(smile=0.35,cheek=0.3,bdown=0.1,low=0.2),
 'sleepy':dict(lid=0.12,jaw=0.06,droop=0.15),
 'proud':dict(smile=0.55,cheek=0.5,lid=0.8,low=0.25,press=0.2),
 'strain':dict(lid=0.35,low=0.45,bdown=0.8,press=1,frown=0.3,stretch=0.3,blush=0.4),
 'tense':dict(bdown=0.5,bin=0.25,press=0.75,lid=0.9),
 'hurt_joke':dict(bin=0.75,lid=0.7,smile=0.35,jaw=0.25),
 'angry':dict(bdown=1,lid=0.85,press=0.6),
}
BASE=dict(lid=1,low=0,bin=0,bout=0,boutL=0,bdown=0,smile=0,frown=0,jaw=0,press=0,tear=0,wet=0,teeth=0,blush=0,cheek=0,stretch=0,chin=0,droop=0,look_down=0,tilt=0)
def face_params(name):
    if isinstance(name,dict): return name
    p=dict(BASE); p.update(FACES.get(name,{})); return p
def lerp_face(a,b,k): return {key:a[key]+(b[key]-a[key])*k for key in BASE}
def limb(d,p0,p1,p2,w,col):
    d.line([p0,p1,p2],fill=OUT,width=int(w+6),joint='curve')
    for p in (p0,p1,p2): d.ellipse((p[0]-(w+6)/2,p[1]-(w+6)/2,p[0]+(w+6)/2,p[1]+(w+6)/2),fill=OUT)
    d.line([p0,p1,p2],fill=col,width=int(w),joint='curve')
    for p in (p0,p1,p2): d.ellipse((p[0]-w/2,p[1]-w/2,p[0]+w/2,p[1]+w/2),fill=col)
def seg2(origin,a1,l1,a2,l2):
    x,y=origin; x1=x+l1*math.sin(a1); y1=y+l1*math.cos(a1); x2=x1+l2*math.sin(a1+a2); y2=y1+l2*math.cos(a1+a2)
    return (x1,y1),(x2,y2)
def bez(p0,p1,p2,n=16): return [((1-t)**2*p0[0]+2*(1-t)*t*p1[0]+t*t*p2[0],(1-t)**2*p0[1]+2*(1-t)*t*p1[1]+t*t*p2[1]) for t in (i/n for i in range(n+1))]
# ---- ท่าทาง: ขาแบบไหน + แขน (la/lel = แขนหลัง, ra/rel = แขนหน้า; ค่าลบ = ยกไปข้างหน้า)
def act_pose(act,t,lt,seed):
    P=dict(legs='stand',la=0.08+0.04*math.sin(t*1.1+seed),ra=0.08+0.04*math.sin(t*1.1+seed+1.5),lel=0.22,rel=0.22,lean=0.0,headdy=0,shake=0,prop_hand='front')
    o=math.sin
    if act=='sit': P.update(legs='sit',la=-0.35,ra=-0.35,lel=-0.9,rel=-0.9)
    elif act=='sit_turn': P.update(legs='sit',la=-0.3,ra=-0.5,lel=-0.9,rel=-0.7)
    elif act=='sleep_sit': P.update(legs='sit',lean=0.14,la=-0.2,ra=-0.2,lel=-0.9,rel=-0.9,headdy=0.12+0.06*o(t*0.6))
    elif act=='laugh_sit': P.update(legs='sit',la=-0.4,ra=-0.4,lel=-1.6,rel=-1.6,lean=-0.06+0.04*o(t*14))
    elif act=='eat_sit': c=max(0,o(t*1.8+seed)); P.update(legs='sit',la=-0.6,lel=-1.2,ra=-0.7-0.3*c,rel=-1.2-1.1*c,prop_hand='back')
    elif act=='eat_floor': c=max(0,o(t*1.8+seed)); P.update(legs='floor',la=-0.6,lel=-1.2,ra=-0.7-0.3*c,rel=-1.2-1.1*c,prop_hand='back')
    elif act=='offer_floor': P.update(legs='floor',ra=-1.35,rel=-0.25,la=-0.35,lel=-0.9)
    elif act=='read_floor': P.update(legs='floor',la=-0.8,ra=-0.8,lel=-1.35,rel=-1.35,prop_hand='both',headdy=0.1)
    elif act=='write_floor': P.update(legs='floor',la=-0.6,lel=-0.9,ra=-0.7+0.04*o(t*9),rel=-0.9+0.05*o(t*13),lean=0.12,headdy=0.08)
    elif act=='write_sit': P.update(legs='sit',la=-0.6,lel=-0.9,ra=-0.7+0.04*o(t*9),rel=-0.9+0.05*o(t*13),lean=0.12,headdy=0.08)
    elif act=='offer': P.update(legs='sit',ra=-1.35,rel=-0.25,la=-0.35,lel=-0.9)
    elif act=='sit_ground': P.update(legs='ground',la=-0.5,ra=-0.6,lel=-0.5,rel=-0.4,lean=-0.05)
    elif act=='drink': k=min(1,lt/0.6); P.update(legs='ground',la=-0.5,lel=-0.5,ra=-0.6*k,rel=-2.45*k,lean=-0.08-0.1*max(0,o(min(1,lt/1.8)*math.pi)))
    elif act=='phone': P.update(legs='ground',ra=-0.95,rel=-1.55,la=-0.5,lel=-0.5,headdy=0.03)
    elif act=='phone_sit': P.update(legs='floor',ra=-0.9,rel=-1.55,la=-0.85,lel=-1.4,headdy=0.05)
    elif act=='sit_floor': P.update(legs='floor',la=-0.3,ra=-0.3,lel=-0.9,rel=-0.9)
    elif act=='shiver': P.update(legs='floor',la=-0.35,ra=-0.35,lel=-2.3,rel=-2.3,lean=0.08,shake=4)
    elif act=='hold_cup': s=max(0,o(t*0.8+seed)-0.6)*2.5; P.update(legs='floor',la=-0.7-0.3*s,ra=-0.7-0.3*s,lel=-1.3-0.9*s,rel=-1.3-0.9*s)
    elif act=='head_down': P.update(legs='ground',lean=0.5,la=-0.6,ra=-0.6,lel=-0.4,rel=-0.4,headdy=0.15,shake=1.5*max(0,o(t*7)))
    elif act=='crouch': P.update(legs='crouch',la=-0.7,ra=-0.7,lel=-0.5,rel=-0.5,lean=0.2)
    elif act=='crouch_show': P.update(legs='crouch',ra=-1.3,rel=-0.4,la=-0.7,lel=-0.5,lean=0.15)
    elif act=='crouch_pick': c=o(t*5.5+seed); P.update(legs='crouch',ra=-0.9+0.2*c,rel=-0.4,la=-0.6,lel=-0.7,lean=0.3)
    elif act in('lift','carry'):
        P.update(la=-0.95,ra=-0.95,lel=-0.85,rel=-0.85,prop_hand='both')
        if act=='lift': k=min(1,max(0,(lt-0.3)/1.4)); P.update(legs='crouch' if k<0.5 else 'stand',lean=0.3*(1-k))
    elif act=='pick_high': c=o(t*5); P.update(ra=-2.7+0.15*c,rel=-0.3,la=-2.4,lel=-0.4,lean=-0.08)
    elif act=='clap': c=abs(o(t*7)); P.update(la=-1.0-0.1*c,ra=-1.0+0.1*c,lel=-1.2,rel=-1.2)
    elif act=='point': P.update(ra=-1.45,rel=-0.1)
    elif act=='bow': P.update(lean=0.5,la=0.3,ra=0.3,lel=0.1,rel=0.1)
    elif act=='receive': P.update(lean=0.15,la=-1.2,ra=-1.2,lel=-0.45,rel=-0.45)
    elif act=='give': P.update(la=-1.3,ra=-1.3,lel=-0.25,rel=-0.25)
    elif act=='pat': P.update(ra=-1.6,rel=-0.15+0.08*o(t*8))
    elif act=='pat_chest': P.update(ra=-0.55,rel=-2.25)
    elif act=='clutch': P.update(la=-0.5,ra=-0.5,lel=-2.3,rel=-2.3,lean=-0.04)
    elif act=='laugh': P.update(la=-0.4,ra=-0.4,lel=-1.6,rel=-1.6,lean=-0.06+0.04*o(t*14))
    elif act=='hold_small': P.update(ra=-0.85,rel=-1.25,la=-0.75,lel=-1.3,headdy=0.08)
    elif act=='hold_small': pass
    return P
def draw(d,who,cx,ground,H,t=0.0,lt=0.0,act='stand',phase=0.0,face='neutral',mouth=0.0,blink=0.0,facing=1,prop=None,look=0.0,gest=0.0,sweat=0,vapor=0,speaking=False,lying=False):
    c=CHARS[who]; H*=c['height']; u=H/1000; s=lambda v:v*u; bw=s(150)*c['build']
    fac=facing if facing else 1; front_face=(facing==0)
    TAU=2*math.pi; seed=(sum(map(ord,who))%10)/10
    F=face_params(face)
    P=act_pose(act,t,lt,seed)
    sway=math.sin(t*0.9+seed*6)*s(6) if P['legs']=='stand' else 0
    th=[0.0,0.0]; kn=[0.05,0.05]; lean=P['lean']
    la,ra,lel,rel=P['la'],P['ra'],P['lel'],P['rel']
    if act in('walk','carry_walk'):
        A=0.36; K=0.7
        for i,off in enumerate((0.0,0.5)):
            p=(phase+off)%1; th[i]=A*math.sin(TAU*p); kn[i]=0.06+K*max(0.0,math.cos(TAU*p))**2
        lean=0.06; sway=0
        if act=='walk': la=-0.75*th[0]; ra=-0.75*th[1]; lel=0.3+0.35*max(0,-math.sin(TAU*phase)); rel=0.3+0.35*max(0,math.sin(TAU*phase))
    nod=0
    if gest>0.05 and act in('stand','sit','sit_turn','walk') and not prop:
        g=min(1,gest); ra=-0.35-0.7*g+0.15*math.sin(t*5); rel=-0.9-0.4*g; nod=s(6)*g*math.sin(t*6.5)
    if speaking and mouth>0.1: nod+=s(4)*math.sin(t*6.3)
    if P['shake']: cx+=math.sin(t*40)*s(P['shake'])
    breathe=math.sin(t*1.8+seed)*s(4)
    leg=s(330) if not c.get('child') else s(300); legs=P['legs']
    hip_y=ground-leg; hcx=cx+sway
    if act in('walk','carry_walk'):
        low=max(seg2((0,0),fac*th[i],leg*0.5,-fac*kn[i],leg*0.5)[1][1] for i in range(2)); hip_y=ground-s(4)-low
    if legs=='sit': hip_y=ground-s(175)
    if legs in('ground','floor'): hip_y=ground-s(45)
    if legs=='crouch': hip_y=ground-s(185)
    torso=s(330) if not c.get('child') else s(270); hr=s(165) if not c.get('child') else s(185)
    scx=hcx+fac*math.sin(lean)*torso; sh_y=hip_y-math.cos(lean)*torso+breathe
    hx=scx+fac*math.sin(lean)*s(150); hy=sh_y-hr*0.92+math.sin(lean)*s(40)+nod+P['headdy']*hr+F['droop']*hr*0.15
    # ---- legs
    for i,side in enumerate((-1,1)):
        ox=hcx+side*bw*0.26
        if legs=='sit': p1=(ox+fac*s(165),hip_y+s(12)); p2=(p1[0]+fac*s(10),ground-s(12))
        elif legs=='ground': p1=(ox+fac*s(150),hip_y-s(95)+side*s(8)); p2=(ox+fac*s(300),ground-s(14))
        elif legs=='floor': p1=(ox+fac*s(175),ground-s(40)); p2=(ox+fac*s(40)+side*s(30),ground-s(22))
        elif legs=='crouch': p1=(ox+fac*s(150),hip_y-s(40)); p2=(ox+fac*s(70),ground-s(12))
        else:
            p1,p2=seg2((ox,hip_y),fac*th[i],leg*0.5,-fac*kn[i],leg*0.5)
            if act not in('walk','carry_walk'): p2=(p2[0],min(p2[1],ground-s(4)))
        limb(d,(ox,hip_y),p1,p2,s(64)*min(1.25,c['build']),c['pants'] if side>0 else sh(c['pants'],0.85))
        toe=fac*s(22); lift=0
        if act in('walk','carry_walk'): lift=max(0,math.cos(TAU*((phase+(0.5 if i else 0))%1)))*s(6)
        d.ellipse((p2[0]-s(46)+toe,p2[1]-s(24)-lift,p2[0]+s(50)+toe,p2[1]+s(22)-lift),fill=c['shoes'],outline=OUT,width=max(2,int(s(6))))
    def arm(side,a,el,front):
        ox=scx+side*bw*0.48; oy=sh_y+s(45)
        p1,p2=seg2((ox,oy),side*0.12-fac*a,s(150),-fac*el,s(140))
        col=c['top'] if c['sleeve']=='long' else c['skin']
        limb(d,(ox,oy),p1,p2,s(50),col if front else sh(col,0.85))
        if c['sleeve']=='short': d.ellipse((ox-s(34),oy-s(30),ox+s(34),oy+s(50)),fill=c['top'] if front else sh(c['top'],0.85),outline=OUT,width=max(2,int(s(5))))
        d.ellipse((p2[0]-s(30),p2[1]-s(30),p2[0]+s(30),p2[1]+s(30)),fill=c['skin'],outline=OUT,width=max(2,int(s(5))))
        return p2
    back=-fac
    pb=arm(back,la,lel,False)
    # ---- torso
    top=c['top']; tw=bw; r_=int(min(tw/2,s(60)*c['build']))
    A_=(scx,sh_y+r_); B_=(hcx,hip_y+s(30)-r_)
    d.line([A_,B_],fill=OUT,width=int(tw+s(16)))
    for Pp in (A_,B_): d.ellipse((Pp[0]-tw/2-s(8),Pp[1]-r_-s(8),Pp[0]+tw/2+s(8),Pp[1]+r_+s(8)),fill=OUT)
    for Pp in (A_,B_): d.ellipse((Pp[0]-tw/2,Pp[1]-r_,Pp[0]+tw/2,Pp[1]+r_),fill=top)
    d.line([A_,B_],fill=top,width=int(tw))
    if c.get('stripe'):
        for k in (-1,1): d.line([(A_[0]+k*tw*0.22,A_[1]-r_*0.6),(B_[0]+k*tw*0.22,B_[1]+r_*0.4)],fill=c['stripe'],width=int(s(16)))
    if c.get('dots'):
        rr=random.Random(7)
        for _ in range(14):
            k=rr.random(); x=A_[0]+(B_[0]-A_[0])*k+rr.uniform(-tw*0.38,tw*0.38); y=A_[1]+(B_[1]-A_[1])*k+rr.uniform(-r_*0.4,r_*0.4); d.ellipse((x-s(9),y-s(9),x+s(9),y+s(9)),fill=c['dots'])
    if c.get('vest'):
        for side in(-1,1): d.polygon([(A_[0]+side*s(18),sh_y+s(10)),(A_[0]+side*tw/2,sh_y+s(25)),(B_[0]+side*tw/2,hip_y+s(25)),(B_[0]+side*s(18),hip_y+s(25))],fill=c['vest'],outline=OUT)
    d.line((hcx-tw/2+s(8),hip_y,hcx+tw/2-s(8),hip_y),fill=sh(c['pants'],0.7),width=max(3,int(s(14))))
    d.rectangle((hx-s(34),sh_y-s(40),hx+s(34),sh_y+s(14)),fill=sh(c['skin'],0.85))
    if c.get('scarf'): d.rounded_rectangle((hx-s(70),sh_y-s(30),hx+s(70),sh_y+s(30)),int(s(28)),fill=c['scarf'],outline=OUT,width=max(2,int(s(5))))
    hp=draw_head(d,c,hx,hy,hr,s,F,fac,front_face,t,mouth,blink,look,sweat,act,who)
    # ---- front arm + prop
    pf=arm(-back,ra,rel,True)
    if prop:
        hand=pf if P['prop_hand']!='back' else pb
        if P['prop_hand']=='both': hand=((pf[0]+pb[0])/2,(pf[1]+pb[1])/2)
        draw_prop(d,prop,hand,s,t)
        if P['prop_hand']=='both': d.ellipse((pf[0]-s(30),pf[1]-s(30),pf[0]+s(30),pf[1]+s(30)),fill=c['skin'],outline=OUT,width=max(2,int(s(5))))
    if vapor:
        for k in range(3):
            p=((t*0.6+k/3)%1); r=s(18+p*50); vx=hx+fac*(hr*1.0+p*s(120)); vy=hy+hr*0.45-p*s(40)
            if math.sin(t*1.6+seed*5)>0.1: d.ellipse((vx-r,vy-r*0.7,vx+r,vy+r*0.7),outline=(235,240,250),width=max(2,int(s(5*(1-p)+1))))
    return hp
def draw_prop(d,p,h,s,t):
    x,y=h; W_=max(2,int(s(5)))
    if p=='phone':
        d.rounded_rectangle((x-s(30),y-s(70),x+s(30),y+s(20)),int(s(10)),fill=(25,26,30),outline=OUT,width=W_); d.rounded_rectangle((x-s(23),y-s(62),x+s(23),y+s(12)),int(s(6)),fill=(150,185,230))
    elif p=='bottle': d.rounded_rectangle((x-s(22),y-s(95),x+s(22),y+s(25)),int(s(12)),fill=(200,225,240),outline=OUT,width=W_); d.rectangle((x-s(12),y-s(115),x+s(12),y-s(95)),fill=(40,100,180),outline=OUT)
    elif p=='cup':
        d.polygon([(x-s(30),y-s(45)),(x+s(30),y-s(45)),(x+s(22),y+s(20)),(x-s(22),y+s(20))],fill=(245,240,232),outline=OUT)
        for k in range(2): yy=y-s(70)-((t*40+k*30)%60)*s(1); d.arc((x-s(15)+k*s(14),yy-s(20),x+s(5)+k*s(14),yy+s(20)),90,270,fill=(235,235,235),width=W_)
    elif p=='envelope': d.rectangle((x-s(60),y-s(38),x+s(60),y+s(22)),fill=(250,246,232),outline=OUT,width=W_); d.line((x-s(60),y-s(38),x,y-s(5),x+s(60),y-s(38)),fill=OUT,width=W_)
    elif p=='notebook': d.rectangle((x-s(42),y-s(60),x+s(42),y+s(30)),fill=(46,74,122),outline=OUT,width=W_); d.rectangle((x-s(34),y-s(52),x+s(36),y+s(22)),fill=(245,242,230))
    elif p=='rice': d.chord((x-s(50),y-s(40),x+s(50),y+s(30)),0,180,fill=(245,245,240),outline=OUT,width=W_); d.ellipse((x-s(42),y-s(18),x+s(42),y+s(2)),fill=(252,252,248))
    elif p=='ramyeon':
        d.polygon([(x-s(48),y-s(70)),(x+s(48),y-s(70)),(x+s(36),y+s(25)),(x-s(36),y+s(25))],fill=(215,40,35),outline=OUT); d.rectangle((x-s(42),y-s(40),x+s(42),y-s(20)),fill=(250,220,60))
        d.ellipse((x-s(48),y-s(82),x+s(48),y-s(60)),fill=(235,200,120),outline=OUT,width=W_)
        for k in range(2): yy=y-s(105)-((t*40+k*30)%60)*s(1); d.arc((x-s(18)+k*s(18),yy-s(22),x+s(2)+k*s(18),yy+s(22)),90,270,fill=(240,240,240),width=W_)
    elif p=='noodle':
        d.chord((x-s(62),y-s(55),x+s(62),y+s(40)),0,180,fill=(245,245,240),outline=OUT,width=W_); d.line((x-s(50),y-s(2),x+s(50),y-s(2)),fill=(40,90,170),width=W_)
        d.ellipse((x-s(56),y-s(22),x+s(56),y+s(6)),fill=(170,90,45)); 
        for k in range(4): d.arc((x-s(40)+k*s(18),y-s(20),x-s(10)+k*s(18),y),0,180,fill=(245,235,200),width=W_)
        d.ellipse((x+s(10),y-s(20),x+s(26),y-s(8)),fill=(90,170,70))
        d.line((x+s(20),y-s(10),x+s(70),y-s(95)),fill=(150,110,60),width=W_); d.line((x+s(30),y-s(10),x+s(85),y-s(90)),fill=(150,110,60),width=W_)
        for k in range(3): yy=y-s(70)-((t*45+k*25)%60)*s(1); d.arc((x-s(30)+k*s(20),yy-s(22),x-s(10)+k*s(20),yy+s(22)),90,270,fill=(240,240,240),width=W_)
    elif p=='kimchi': d.chord((x-s(45),y-s(40),x+s(45),y+s(25)),0,180,fill=(240,240,240),outline=OUT,width=W_); d.ellipse((x-s(38),y-s(25),x+s(38),y-s(2)),fill=(205,70,40))
    elif p=='note': d.rectangle((x-s(55),y-s(70),x+s(55),y+s(20)),fill=(255,250,225),outline=OUT,width=W_); [d.line((x-s(42),y-s(50)+k*s(18),x+s(40),y-s(50)+k*s(18)),fill=(70,90,160),width=max(1,W_-2)) for k in range(4)]
    elif p=='pack': d.rectangle((x-s(50),y-s(75),x+s(50),y+s(25)),fill=(250,240,200),outline=OUT,width=W_); [d.arc((x-s(40),y-s(55)+k*s(14),x+s(40),y-s(35)+k*s(14)),180,360,fill=(240,220,150),width=W_) for k in range(5)]
    elif p=='balls': d.rounded_rectangle((x-s(50),y-s(70),x+s(50),y+s(25)),int(s(14)),fill=(225,235,245),outline=OUT,width=W_); [d.ellipse((x-s(38)+(k%3)*s(26),y-s(50)+(k//3)*s(28),x-s(14)+(k%3)*s(26),y-s(26)+(k//3)*s(28)),fill=(190,170,150),outline=OUT) for k in range(6)]
    elif p=='boatpack':
        d.rounded_rectangle((x-s(48),y-s(80),x+s(48),y+s(25)),int(s(8)),fill=(200,40,35),outline=OUT,width=W_); d.rectangle((x-s(38),y-s(60),x+s(38),y-s(20)),fill=(250,230,150)); d.chord((x-s(30),y-s(55),x+s(30),y-s(15)),0,180,fill=(110,50,25))
    elif p=='basket':
        d.rectangle((x-s(90),y-s(20),x+s(90),y+s(90)),fill=(220,50,50),outline=OUT,width=W_); d.arc((x-s(70),y-s(80),x+s(70),y+s(40)),180,360,fill=OUT,width=W_)
        for k in range(3): d.rounded_rectangle((x-s(70)+k*s(48),y-s(55),x-s(30)+k*s(48),y),int(s(6)),fill=[(200,40,35),(250,200,40),(40,140,70)][k],outline=OUT,width=max(2,W_-2))
    elif p=='toothbrush': d.line((x-s(5),y-s(10),x+s(40),y-s(70)),fill=(60,140,230),width=int(s(10))); d.rectangle((x+s(32),y-s(86),x+s(50),y-s(66)),fill=(250,250,250),outline=OUT)
    elif p=='lunchbox': d.rounded_rectangle((x-s(60),y-s(40),x+s(60),y+s(25)),int(s(10)),fill=(240,180,60),outline=OUT,width=W_); d.line((x-s(60),y-s(15),x+s(60),y-s(15)),fill=OUT,width=W_)
    elif p=='ladle': d.line((x,y,x+s(10),y-s(150)),fill=(180,180,190),width=int(s(10))); d.chord((x-s(40),y-s(20),x+s(40),y+s(40)),0,180,fill=(190,190,198),outline=OUT,width=W_)
    elif p=='pillow': d.rounded_rectangle((x-s(110),y-s(60),x+s(110),y+s(60)),int(s(40)),fill=(240,240,250),outline=OUT,width=W_)
    elif p=='cucumber': d.rounded_rectangle((x-s(14),y-s(70),x+s(14),y+s(10)),int(s(14)),fill=(70,140,60),outline=OUT,width=W_)
    elif p=='shoe': d.polygon([(x-s(55),y-s(10)),(x+s(15),y-s(40)),(x+s(60),y-s(10)),(x+s(60),y+s(20)),(x-s(55),y+s(20))],fill=(60,60,70),outline=OUT); d.rectangle((x-s(55),y+s(12),x+s(60),y+s(24)),fill=(240,240,240))
    elif p=='coffee':
        d.rectangle((x-s(30),y-s(80),x+s(30),y+s(10)),fill=(130,70,40),outline=OUT,width=W_); d.rectangle((x-s(30),y-s(55),x+s(30),y-s(25)),fill=(240,200,60))
    elif p=='clock':
        d.ellipse((x-s(45),y-s(80),x+s(45),y+s(10)),fill=(230,60,50),outline=OUT,width=W_); d.ellipse((x-s(32),y-s(67),x+s(32),y-s(3)),fill=(255,255,255)); d.line((x,y-s(35),x,y-s(58)),fill=OUT,width=W_); d.line((x,y-s(35),x+s(16),y-s(35)),fill=OUT,width=W_)
    elif p=='lunch_plain':
        d.rounded_rectangle((x-s(70),y-s(40),x+s(70),y+s(25)),int(s(10)),fill=(70,140,200),outline=OUT,width=W_); d.rounded_rectangle((x-s(60),y-s(34),x+s(60),y+s(10)),int(s(8)),fill=(252,252,248))
    elif p=='cart':
        d.rectangle((x+s(10),y-s(10),x+s(200),y+s(150)),fill=(120,120,130),outline=OUT,width=W_)
        for k in range(5): d.ellipse((x+s(20)+k*s(36),y-s(60)+(k%2)*s(15),x+s(70)+k*s(36),y),fill=[(90,170,80),(60,140,70),(220,90,60),(90,170,80),(240,200,70)][k],outline=OUT,width=max(2,W_-2))
        for wx in (x+s(40),x+s(170)): d.ellipse((wx-s(22),y+s(180),wx+s(22),y+s(224)),fill=(40,40,44))
        d.line((x+s(40),y+s(150),x+s(40),y+s(190)),fill=OUT,width=W_); d.line((x+s(170),y+s(150),x+s(170),y+s(190)),fill=OUT,width=W_)
    elif p=='jar': d.rounded_rectangle((x-s(38),y-s(70),x+s(38),y+s(20)),int(s(12)),fill=(150,50,30),outline=OUT,width=W_); d.rectangle((x-s(42),y-s(88),x+s(42),y-s(64)),fill=(230,190,50),outline=OUT,width=W_)
    elif p=='tray':
        d.rounded_rectangle((x-s(90),y-s(30),x+s(90),y+s(20)),int(s(8)),fill=(190,198,206),outline=OUT,width=W_)
        for k in range(3): d.ellipse((x-s(75)+k*s(52),y-s(25),x-s(35)+k*s(52),y+s(5)),fill=[(70,90,60),(210,60,40),(252,252,248)][k])
    elif p=='spoon': d.line((x,y,x+s(20),y-s(80)),fill=(200,200,206),width=int(s(8))); d.ellipse((x-s(16),y-s(10),x+s(16),y+s(12)),fill=(210,210,216),outline=OUT)
    elif p=='melon': d.chord((x-s(70),y-s(70),x+s(70),y+s(70)),180,360,fill=(240,70,80),outline=OUT,width=W_); d.line((x-s(70),y,x+s(70),y),fill=(70,160,70),width=int(s(14)))
    elif p=='towel': d.rounded_rectangle((x-s(30),y-s(20),x+s(30),y+s(110)),int(s(10)),fill=(250,250,250),outline=OUT,width=W_); d.line((x-s(30),y+s(80),x+s(30),y+s(80)),fill=(90,160,220),width=int(s(8)))
    elif p=='icecream': d.polygon([(x-s(22),y-s(30)),(x+s(22),y-s(30)),(x,y+s(40))],fill=(220,170,100),outline=OUT); d.ellipse((x-s(30),y-s(80),x+s(30),y-s(20)),fill=(250,200,220),outline=OUT,width=W_)
    elif p=='shirt': d.polygon([(x-s(70),y-s(60)),(x-s(30),y-s(80)),(x+s(30),y-s(80)),(x+s(70),y-s(60)),(x+s(50),y-s(30)),(x+s(40),y-s(30)),(x+s(40),y+s(60)),(x-s(40),y+s(60)),(x-s(40),y-s(30)),(x-s(50),y-s(30))],fill=(200,230,250),outline=OUT)
    elif p=='pepper': d.rounded_rectangle((x-s(35),y-s(70),x+s(35),y+s(10)),int(s(22)),fill=(220,40,40),outline=OUT,width=W_); d.line((x,y-s(70),x+s(6),y-s(95)),fill=(60,120,50),width=int(s(9)))
    elif p=='mic': d.line((x,y,x-s(30),y-s(90)),fill=(40,40,48),width=int(s(18))); d.ellipse((x-s(26)-s(34),y-s(140),x+s(26)-s(34),y-s(88)),fill=(150,150,160),outline=OUT,width=W_)
    elif p=='broom':
        d.line((x-s(10),y-s(160),x+s(30),y+s(170)),fill=(170,120,60),width=int(s(12))); d.polygon([(x+s(10),y+s(160)),(x+s(60),y+s(160)),(x+s(85),y+s(250)),(x-s(15),y+s(250))],fill=(220,190,110),outline=OUT)
    elif p=='tongs': d.line((x,y,x+s(70),y-s(110)),fill=(190,190,198),width=int(s(9))); d.line((x+s(8),y,x+s(86),y-s(100)),fill=(170,170,178),width=int(s(9)))
    elif p=='bellpep':
        d.ellipse((x-s(85),y-s(150),x+s(85),y+s(10)),fill=(250,200,40),outline=OUT,width=W_); d.line((x-s(28),y-s(140),x-s(22),y),fill=(220,160,20),width=W_); d.line((x+s(28),y-s(140),x+s(22),y),fill=(220,160,20),width=W_)
        d.rectangle((x-s(12),y-s(185),x+s(12),y-s(145)),fill=(70,140,60),outline=OUT,width=W_)
    elif p=='won':
        for k in range(5): d.rectangle((x-s(75)+k*s(7),y-s(40)-k*s(9),x+s(75)+k*s(7),y+s(10)-k*s(9)),fill=(236,206,130) if k%2 else (160,200,150),outline=OUT,width=W_)
        d.ellipse((x+s(4),y-s(70),x+s(40),y-s(40)),outline=(150,110,60),width=W_)
    elif p=='box_e': d.rectangle((x-s(80),y-s(110),x+s(80),y+s(20)),fill=(200,160,110),outline=OUT,width=W_); d.line((x-s(80),y-s(80),x+s(80),y-s(80)),fill=OUT,width=W_)
    elif p=='cash':
        for k in range(4): d.rectangle((x-s(70)+k*s(6),y-s(40)-k*s(10),x+s(70)+k*s(6),y+s(10)-k*s(10)),fill=(150,205,140),outline=OUT,width=W_)
        d.ellipse((x-s(16)+s(18),y-s(52),x+s(16)+s(18),y-s(20)),outline=(70,130,70),width=W_)
    elif p=='chicken': d.ellipse((x-s(40),y-s(60),x+s(30),y+s(10)),fill=(200,120,50),outline=OUT,width=W_); d.line((x+s(20),y,x+s(50),y+s(40)),fill=(245,240,225),width=int(s(14)))
    elif p=='snack': d.rounded_rectangle((x-s(45),y-s(80),x+s(45),y+s(20)),int(s(10)),fill=(240,180,40),outline=OUT,width=W_); d.rectangle((x-s(35),y-s(50),x+s(35),y-s(20)),fill=(220,60,50))
    elif p=='basket_full':
        d.rectangle((x-s(100),y-s(20),x+s(100),y+s(90)),fill=(40,120,200),outline=OUT,width=W_)
        for k in range(6): d.rounded_rectangle((x-s(95)+k*s(32),y-s(90)-(k%2)*s(20),x-s(65)+k*s(32),y),int(s(6)),fill=[(220,60,50),(250,200,50),(90,180,90),(240,130,40),(200,90,170),(250,250,250)][k],outline=OUT,width=max(2,W_-2))
    elif p=='green': d.ellipse((x-s(20),y-s(40),x+s(20),y),fill=(165,205,95),outline=OUT,width=W_)
    elif p=='crate':
        d.rectangle((x-s(150),y-s(90),x+s(150),y+s(40)),fill=(42,106,176),outline=OUT,width=W_)
        for k in range(5): d.ellipse((x-s(130)+k*s(60),y-s(120),x-s(80)+k*s(60),y-s(75)),fill=(200,160,80),outline=OUT)
        for k in range(4): d.line((x-s(150)+k*s(100),y-s(80),x-s(150)+k*s(100),y+s(30)),fill=sh((42,106,176),0.7),width=W_)
    elif p=='frame':   # กรอบรูปลูกชาย
        d.rectangle((x-s(62),y-s(90),x+s(62),y+s(40)),fill=(120,80,40),outline=OUT,width=W_); d.rectangle((x-s(50),y-s(78),x+s(50),y+s(28)),fill=(200,214,226))
        d.ellipse((x-s(26),y-s(66),x+s(26),y-s(14)),fill=(140,92,62),outline=OUT,width=max(2,W_-2)); d.chord((x-s(27),y-s(68),x+s(27),y-s(30)),180,360,fill=(22,18,18)); d.rounded_rectangle((x-s(38),y-s(12),x+s(38),y+s(28)),int(s(14)),fill=(46,84,150))
    elif p=='bricks':
        for k in range(3):
            for j in range(2): d.rectangle((x-s(70)+j*s(70),y-s(30)-k*s(28),x+j*s(70),y-k*s(28)),fill=(196,96,60),outline=OUT,width=max(2,W_-2))
    elif p=='cementbag': d.rounded_rectangle((x-s(80),y-s(60),x+s(80),y+s(30)),int(s(14)),fill=(220,214,200),outline=OUT,width=W_); d.rectangle((x-s(50),y-s(35),x+s(50),y),fill=(200,60,50))
    elif p=='hoe': d.line((x,y,x+s(30),y-s(220)),fill=(150,110,60),width=int(s(12))); d.polygon([(x-s(60),y+s(10)),(x+s(30),y+s(10)),(x+s(20),y+s(50)),(x-s(50),y+s(50))],fill=(150,150,156),outline=OUT)
    elif p in('shoes','oldshoes'):
        new_=p=='shoes'; c=(26,24,30) if new_ else (78,70,64)
        for k,ox in enumerate((-s(30),s(40))):
            xx=x+ox; yy=y-k*s(10)
            d.rounded_rectangle((xx-s(70),yy-s(12),xx+s(62),yy+s(4)),int(s(6)),fill=(236,232,224) if new_ else (150,140,128),outline=OUT,width=max(2,W_-2))   # พื้นรองเท้า
            up=[(xx-s(68),yy-s(12)),(xx-s(66),yy-s(52)),(xx-s(30),yy-s(58)),(xx+s(10),yy-s(40)),(xx+s(46),yy-s(36)),(xx+s(62),yy-s(22)),(xx+s(62),yy-s(12))]
            d.polygon(up,fill=c,outline=OUT); d.line(up,fill=OUT,width=W_)
            d.chord((xx-s(58),yy-s(66),xx-s(6),yy-s(40)),0,180,fill=(40,30,30))   # ช่องใส่เท้า
            d.line((xx-s(40),yy-s(56),xx+s(6),yy-s(30)),fill=OUT if new_ else (60,54,50),width=int(s(7)))   # สายคาด
            d.rectangle((xx-s(2),yy-s(38),xx+s(10),yy-s(26)),fill=(230,230,236) if new_ else (150,140,120),outline=OUT,width=2)
            if new_: d.arc((xx+s(14),yy-s(44),xx+s(54),yy-s(24)),200,300,fill=(250,250,255),width=int(s(4)))   # เงาวาว
            else:
                d.ellipse((xx+s(30),yy-s(30),xx+s(46),yy-s(18)),fill=(200,170,140),outline=OUT,width=2)   # รูขาด
                d.line((xx-s(60),yy-s(4),xx-s(20),yy-s(8)),fill=(110,100,90),width=3)
    elif p=='book':
        d.rectangle((x-s(70),y-s(55),x+s(70),y+s(35)),fill=(250,248,240),outline=OUT,width=W_); d.line((x,y-s(55),x,y+s(35)),fill=OUT,width=W_); d.rectangle((x-s(70),y-s(62),x+s(70),y-s(55)),fill=(200,60,60))
        for k in range(4): d.line((x-s(60),y-s(40)+k*s(16),x-s(10),y-s(40)+k*s(16)),fill=(120,120,130),width=max(2,W_-2)); d.line((x+s(10),y-s(40)+k*s(16),x+s(60),y-s(40)+k*s(16)),fill=(120,120,130),width=max(2,W_-2))
    elif p=='flashcard': d.rounded_rectangle((x-s(50),y-s(70),x+s(50),y+s(10)),int(s(8)),fill=(255,250,220),outline=OUT,width=W_); d.ellipse((x-s(22),y-s(50),x+s(2),y-s(26)),outline=(40,80,170),width=int(s(5))); d.line((x+s(12),y-s(56),x+s(12),y-s(10)),fill=(40,80,170),width=int(s(5)))
    elif p=='folder': d.rectangle((x-s(70),y-s(80),x+s(70),y+s(20)),fill=(60,120,200),outline=OUT,width=W_); d.rectangle((x-s(56),y-s(92),x+s(50),y-s(76)),fill=(250,250,248),outline=OUT,width=max(2,W_-2))
    elif p=='veg':
        for k in range(5): d.line((x-s(30)+k*s(14),y+s(20),x-s(40)+k*s(20),y-s(60)),fill=(60,140,60),width=int(s(9)))
        for k in range(4): d.ellipse((x-s(50)+k*s(22),y-s(80),x-s(20)+k*s(22),y-s(50)),fill=(90,170,70),outline=OUT,width=max(2,W_-2))
    elif p=='blanket': d.rounded_rectangle((x-s(90),y-s(50),x+s(90),y+s(30)),int(s(18)),fill=(200,120,130),outline=OUT,width=W_); [d.line((x-s(90),y-s(30)+k*s(20),x+s(90),y-s(30)+k*s(20)),fill=(170,95,105),width=max(2,W_-2)) for k in range(3)]
    elif p=='schoolbag': d.rounded_rectangle((x-s(50),y-s(70),x+s(50),y+s(30)),int(s(16)),fill=(220,60,80),outline=OUT,width=W_); d.rectangle((x-s(30),y-s(10),x+s(30),y+s(18)),fill=(250,200,80),outline=OUT)
    elif p=='kratip': d.polygon([(x-s(40),y+s(30)),(x+s(40),y+s(30)),(x+s(32),y-s(50)),(x-s(32),y-s(50))],fill=(205,170,110),outline=OUT); d.ellipse((x-s(36),y-s(70),x+s(36),y-s(40)),fill=(220,190,130),outline=OUT,width=W_)
    elif p=='pepper_basket':
        d.rectangle((x-s(100),y-s(20),x+s(100),y+s(90)),fill=(40,120,200),outline=OUT,width=W_)
        for k in range(14): xx=x-s(88)+(k%7)*s(29); yy=y-s(30)-(k//7)*s(22); d.rounded_rectangle((xx-s(9),yy-s(24),xx+s(9),yy+s(12)),int(s(8)),fill=(214,40,34) if k%4 else (60,140,60),outline=OUT,width=max(2,W_-3))
        for k in range(3): d.line((x-s(100),y+s(10)+k*s(26),x+s(100),y+s(10)+k*s(26)),fill=sh((40,120,200),0.7),width=max(2,W_-2))
    elif p=='famframe':
        d.rectangle((x-s(70),y-s(80),x+s(70),y+s(30)),fill=(150,100,50),outline=OUT,width=W_); d.rectangle((x-s(58),y-s(68),x+s(58),y+s(18)),fill=(220,230,236))
        for k,(c,hc,yy) in enumerate([((46,84,150),(140,92,62),-40),((226,206,222),(176,126,90),-34),((250,200,80),(190,138,100),-24)]):
            xx=x-s(36)+k*s(36); d.ellipse((xx-s(14),y+s(yy)-s(14),xx+s(14),y+s(yy)+s(14)),fill=hc); d.rectangle((xx-s(16),y+s(yy)+s(14),xx+s(16),y+s(18)),fill=c)
    elif p=='drawing':
        d.rectangle((x-s(80),y-s(60),x+s(80),y+s(50)),fill=(252,250,244),outline=OUT,width=W_); d.polygon([(x-s(40),y-s(5)),(x,y-s(45)),(x+s(40),y-s(5))],fill=(40,90,190)); d.rectangle((x-s(32),y-s(5),x+s(32),y+s(35)),fill=(150,200,245)); d.rectangle((x-s(6),y+s(12),x+s(8),y+s(35)),fill=(150,100,60))
        d.ellipse((x+s(48),y-s(40),x+s(72),y-s(16)),fill=(250,190,40))
    elif p=='bucket':
        d.polygon([(x-s(55),y-s(60)),(x+s(55),y-s(60)),(x+s(42),y+s(40)),(x-s(42),y+s(40))],fill=(70,130,200),outline=OUT); d.ellipse((x-s(55),y-s(72),x+s(55),y-s(48)),fill=(150,200,240),outline=OUT,width=W_)
    elif p=='gloves': d.rounded_rectangle((x-s(30),y-s(40),x+s(30),y+s(20)),int(s(14)),fill=(240,236,220),outline=OUT,width=W_)
def draw_head(d,c,hx,hy,hr,s,F,fac,front_face,t,mouth,blink,look,sweat,act,who):
    W=lambda v:max(2,int(s(v)))
    skin=c['skin']; dk=sh(skin,0.72); age=c.get('age',0)
    if c.get('hat'): d.ellipse((hx-hr*1.75,hy-hr*0.95,hx+hr*1.75,hy-hr*0.45),fill=(215,190,120),outline=OUT,width=W(7))
    hs=c['hstyle']
    if hs=='pony':
        sw=math.sin(t*2.6)*s(14); d.ellipse((hx-fac*hr*1.15-s(55)+sw,hy-hr*0.45,hx-fac*hr*1.15+s(55)+sw,hy+hr*0.95),fill=c['hair'],outline=OUT,width=W(6))
    if hs=='bun': d.ellipse((hx-fac*hr*0.55-hr*0.42,hy-hr*1.3,hx-fac*hr*0.55+hr*0.42,hy-hr*0.5),fill=c['hair'],outline=OUT,width=W(6))
    if hs=='short_f': d.ellipse((hx-hr*1.1,hy-hr*1.1,hx+hr*1.1,hy+hr*0.7),fill=c['hair'],outline=OUT,width=W(8))
    # head: แก้มกว้าง คางเรียว (วาดเป็นวงรี + คาง)
    jw=0.78 if not c.get('child') else 0.86
    d.polygon([(hx-hr*0.93,hy-hr*0.1),(hx-hr*jw,hy+hr*0.55),(hx-hr*0.35,hy+hr*0.98),(hx+hr*0.35,hy+hr*0.98),(hx+hr*jw,hy+hr*0.55),(hx+hr*0.93,hy-hr*0.1)],fill=OUT)
    d.ellipse((hx-hr*0.97,hy-hr*1.02,hx+hr*0.97,hy+hr*0.9),fill=OUT)
    d.ellipse((hx-hr*0.93,hy-hr*0.98,hx+hr*0.93,hy+hr*0.86),fill=skin)
    d.polygon([(hx-hr*0.89,hy-hr*0.1),(hx-hr*(jw-0.04),hy+hr*0.53),(hx-hr*0.33,hy+hr*0.93),(hx+hr*0.33,hy+hr*0.93),(hx+hr*(jw-0.04),hy+hr*0.53),(hx+hr*0.89,hy-hr*0.1)],fill=skin)
    d.chord((hx-hr*0.36,hy+hr*0.62,hx+hr*0.36,hy+hr*0.95),0,180,fill=skin)
    for side in(-1,1): d.ellipse((hx+side*hr*0.93-s(24),hy-s(15),hx+side*hr*0.93+s(24),hy+s(48)),fill=skin,outline=OUT,width=W(5))
    # stubble
    if c.get('stubble'):
        rr=random.Random(hash(who)%999)
        for _ in range(int(140*c['stubble'])):
            a=rr.uniform(0.15,0.85)*math.pi; r=rr.uniform(0.55,0.95)*hr; x=hx+r*math.cos(a)*0.85; y=hy+hr*0.35+r*math.sin(a)*0.6
            if abs(x-hx)<hr*0.3 and hy+hr*0.5<y<hy+hr*0.72: continue
            d.point((x,y),fill=sh(skin,0.55)); d.point((x+1,y),fill=sh(skin,0.6))
    # hair
    H_=c['hair']
    if hs=='crop':
        d.chord((hx-hr*0.97,hy-hr*1.04,hx+hr*0.97,hy-hr*0.2),180,360,fill=H_)
        for k in range(7): x=hx-hr*0.8+k*hr*0.27; d.polygon([(x,hy-hr*0.62),(x+hr*0.27,hy-hr*0.62),(x+hr*0.16,hy-hr*0.5)],fill=H_)
        for side in(-1,1): d.rectangle((hx+side*hr*0.86-s(14),hy-hr*0.55,hx+side*hr*0.86+s(14),hy-hr*0.1),fill=H_)
    elif hs in('buzz','kid'):
        d.chord((hx-hr*0.95,hy-hr*1.0,hx+hr*0.95,hy+hr*0.02),180,360,fill=mix(H_,skin,0.35) if hs=='buzz' else H_)
        if hs=='kid':
            for k in range(6): x=hx-hr*0.7+k*hr*0.28; d.pieslice((x-hr*0.16,hy-hr*0.62,x+hr*0.16,hy-hr*0.3),0,180,fill=H_)
    elif hs=='short_f':
        d.chord((hx-hr*0.98,hy-hr*1.05,hx+hr*0.98,hy+hr*0.12),180,360,fill=H_)
        for k in range(5): d.pieslice((hx-hr*0.9+k*hr*0.36,hy-hr*0.52,hx-hr*0.5+k*hr*0.36,hy-hr*0.12),0,180,fill=H_)
    elif hs=='pony':
        d.chord((hx-hr*0.97,hy-hr*1.05,hx+hr*0.97,hy+hr*0.05),180,360,fill=H_)
        d.pieslice((hx-hr*0.95,hy-hr*0.72,hx+hr*0.25,hy-hr*0.1),180,300,fill=H_)
        for side in(-1,1): d.line((hx+side*hr*0.9,hy-hr*0.45,hx+side*hr*0.86,hy+hr*0.15),fill=H_,width=W(14))
    elif hs in('gray','bun'):
        d.chord((hx-hr*0.97,hy-hr*1.03,hx+hr*0.97,hy+hr*0.08),185,355,fill=H_)
        for k in range(6): d.arc((hx-hr*0.7+k*hr*0.22,hy-hr*0.95,hx-hr*0.4+k*hr*0.22,hy-hr*0.5),200,300,fill=sh(H_,0.8),width=W(3))
    if c.get('hat'):
        d.chord((hx-hr*1.0,hy-hr*1.5,hx+hr*1.0,hy-hr*0.2),180,360,fill=(225,200,130),outline=OUT,width=W(7)); d.line((hx-hr*0.95,hy-hr*0.78,hx+hr*0.95,hy-hr*0.78),fill=(120,40,40),width=int(s(16)))
    if c.get('cap'):
        d.chord((hx-hr*1.0,hy-hr*1.15,hx+hr*1.0,hy-hr*0.15),180,360,fill=c['cap'],outline=OUT,width=W(6))
        d.pieslice((hx+fac*hr*0.2-hr*0.95,hy-hr*0.85,hx+fac*hr*0.2+hr*1.05,hy-hr*0.35),0 if fac>0 else 180,180 if fac>0 else 360,fill=sh(c['cap'],0.85),outline=OUT)
    if c.get('capF'):
        d.chord((hx-hr*1.0,hy-hr*1.15,hx+hr*1.0,hy-hr*0.15),180,360,fill=c['capF'],outline=OUT,width=W(6))
    # ---- face features
    ff=0 if front_face else fac*0.09
    fx=hx+ff*hr+look*hr*0.08; ey=hy+hr*0.03+F['look_down']*hr*0.02; ex=hr*0.38
    ew,eh=hr*0.2,hr*0.13
    lid=max(0.0,F['lid']*(1-blink)); low=F['low']
    # ร่องแก้ม/ริ้วรอยตามอารมณ์และอายุ
    lw=W(4)
    if F['smile']*F['cheek']>0.25 or age>0.6:
        k=max(F['smile']*F['cheek'],age*0.5)
        for side in(-1,1): d.arc((fx+side*hr*0.15-hr*0.35,ey+hr*0.25,fx+side*hr*0.15+hr*0.35,ey+hr*0.75),(200 if side<0 else 270) if False else (180 if side<0 else 300),(240 if side<0 else 360),fill=mix(skin,dk,min(1,k*1.4)),width=lw)
    fl=max(F['bin'],F['bout'])*1.0+age*0.5
    if fl>0.35:
        for k in range(3 if fl>0.7 else 2):
            yy=hy-hr*(0.4+k*0.075)-F['bin']*hr*0.03; d.arc((fx-hr*0.42,yy,fx+hr*0.42,yy+hr*0.25),200,340,fill=mix(skin,dk,min(1,(fl-0.3)*1.2)),width=lw)
    if F['bdown']>0.3 or F['bin']>0.7:
        for side in(-1,1): d.line((fx+side*hr*0.06,ey-hr*0.42,fx+side*hr*0.045,ey-hr*0.25),fill=mix(skin,dk,0.9),width=lw)
    if age>0.5 or F['smile']>0.7:
        for side in(-1,1):
            for k in (-1,0,1): d.line((fx+side*(ex+ew*1.15),ey+k*hr*0.05,fx+side*(ex+ew*1.5),ey+k*hr*0.09),fill=mix(skin,dk,0.7),width=W(3))
    # ตา
    wet=F['wet']
    for side in(-1,1):
        px=fx+side*ex
        # เบ้าตาเงา
        if lid<0.08:
            curve=ey+eh*0.15; d.arc((px-ew,curve-eh*0.9,px+ew,curve+eh*0.8),20,160,fill=OUT,width=W(7)) if F['smile']<0.5 else d.line((px-ew,curve,px+ew,curve+eh*0.1),fill=OUT,width=W(7))
        else:
            d.ellipse((px-ew,ey-eh,px+ew,ey+eh),fill=(250,246,240) if wet<0.5 else (250,232,228))
            ix=px+look*ew*0.35+ff*ew*0.6; iy=ey+F['look_down']*eh*0.35; ir=eh*0.95
            d.ellipse((ix-ir,iy-ir,ix+ir,iy+ir),fill=(78,52,36)); d.ellipse((ix-ir*0.52,iy-ir*0.52,ix+ir*0.52,iy+ir*0.52),fill=(15,10,8))
            d.ellipse((ix-ir*0.15-ir*0.35,iy-ir*0.62,ix-ir*0.15+ir*0.05,iy-ir*0.22),fill=(255,255,255))
            if wet>0.4: d.ellipse((ix+ir*0.2,iy+ir*0.1,ix+ir*0.45,iy+ir*0.38),fill=(255,255,255))
            # เปลือกตาบน (ปิดตามค่า lid) — ใช้สีผิวปิดทับ
            top=ey-eh-eh*0.2+(1-min(1,lid))*eh*1.9; inner_drop=(F['bin']*0.25-F['bdown']*0.25)*eh
            pts=[(px-ew*1.25,ey-eh*2.2),(px+ew*1.25,ey-eh*2.2),(px+ew*1.25,top+eh*0.3),(px+side*-0.0,top-eh*0.15)]
            L_=(px-ew*1.08,top+eh*0.35+(inner_drop if side>0 else -inner_drop)*0); R_=(px+ew*1.08,top+eh*0.35)
            mid=(px,top-eh*0.25*min(1,lid))
            upper=bez(L_,mid,R_)
            d.polygon([(px-ew*1.3,ey-eh*2.4),(px+ew*1.3,ey-eh*2.4)]+list(reversed(upper)),fill=skin)
            # เปลือกตาล่าง
            bot=ey+eh+eh*0.15-low*eh*0.9
            lower=bez((px-ew*1.08,bot-eh*0.3),(px,bot+eh*0.1),(px+ew*1.08,bot-eh*0.3))
            d.polygon([(px-ew*1.3,ey+eh*2.2),(px+ew*1.3,ey+eh*2.2)]+list(reversed(lower)),fill=skin)
            d.ellipse((px-ew*1.3,ey+eh*1.25,px+ew*1.3,ey+eh*2.3),fill=mix(skin,dk,0.12)) if False else None
            d.line(upper,fill=OUT,width=W(9 if c.get('lash') else 7))
            if c.get('lash'): d.line((R_[0] if side>0 else L_[0],R_[1],(R_[0] if side>0 else L_[0])+side*ew*0.3,R_[1]-eh*0.45),fill=OUT,width=W(5))
            d.line(lower,fill=(200,110,110) if wet>0.4 else mix(skin,OUT,0.5),width=W(4 if wet>0.4 else 3))
            if lid<1 and lid>0.08: d.arc((px-ew*1.05,top-eh*0.7,px+ew*1.05,top+eh*0.7),200,340,fill=mix(skin,dk,0.8),width=W(3))
        # น้ำตา
        if F['tear']>0.05:
            tx=px+side*ew*0.4; ty=ey+eh*1.2; L=hr*0.55*F['tear']
            if F['tear']>0.4: d.line((tx,ty,tx+side*hr*0.04,ty+L),fill=(170,210,235),width=W(7))
            dy=ty+L*(0.4+0.6*((t*0.5)%1))*(1 if F['tear']>0.4 else 0.2); r=hr*0.05*(0.6+F['tear'])
            d.ellipse((tx-r*0.8,dy-r,tx+r*0.8,dy+r*1.3),fill=(200,230,250),outline=(120,170,210),width=W(2))
        # คิ้ว: ในยก (เศร้า) / ขมวดลง (โกรธ) / นอกยก (ตกใจ)
        by=ey-eh*2.35; bin_=F['bin']; bout=F['bout']+(F['boutL'] if side>0 else 0); bd=F['bdown']
        ix_=px-side*ew*1.05; ox_=px+side*ew*1.35
        iy_=by-bin_*hr*0.13+bd*hr*0.09-F['press']*hr*0.01; oy_=by+hr*0.02-bout*hr*0.11-bd*hr*0.01+bin_*hr*0.03
        my_=by-hr*0.05-bout*hr*0.06+bd*hr*0.02-bin_*hr*0.02
        if bd>0.4: ix_+=side*hr*0.03
        bc=sh(c['hair'],0.75) if c['hstyle'] not in('gray','bun') else (130,124,118)
        brow=bez((ix_,iy_),(px+side*ew*0.2,my_),(ox_,oy_),12)
        th_=hr*(0.075 if c.get('male') else 0.055)
        poly=[(x,y-th_*(1-0.6*k/12)*0.5) for k,(x,y) in enumerate(brow)]+[(x,y+th_*(1-0.6*k/12)*0.5) for k,(x,y) in reversed(list(enumerate(brow)))]
        d.polygon(poly,fill=bc)
    # จมูก
    nx=fx+ff*hr*0.6; ny=ey+hr*0.33
    d.arc((nx-hr*0.13,ny-hr*0.22,nx+hr*0.13,ny+hr*0.08),(30 if fac>0 else 120) if not front_face else 60,(150 if fac>0 else 220) if not front_face else 120,fill=mix(skin,OUT,0.45),width=W(5))
    for side in(-1,1): d.ellipse((nx+side*hr*0.07-hr*0.03,ny-hr*0.01,nx+side*hr*0.07+hr*0.03,ny+hr*0.035),fill=mix(skin,OUT,0.55))
    d.line((nx-fac*hr*0.05 if not front_face else nx-hr*0.035,ey-hr*0.15,nx-hr*0.03,ny-hr*0.12),fill=mix(skin,dk,0.5),width=W(3))
    if F['blush']>0.1 or F['wet']>0.5:
        d.ellipse((nx-hr*0.06,ny-hr*0.05,nx+hr*0.06,ny+hr*0.04),fill=mix(skin,(220,90,90),0.35*max(F['blush'],F['wet']*0.6)))
    if F['blush']>0.1 or F['cheek']>0.5:
        for side in(-1,1): d.ellipse((fx+side*ex*1.15-hr*0.15,ey+hr*0.3,fx+side*ex*1.15+hr*0.15,ey+hr*0.45),fill=mix(skin,(225,110,100),0.3*max(F['blush'],F['cheek']*0.6)))
    # ปาก
    my=ey+hr*0.58; mw=hr*0.27*(1+0.18*F['smile']+0.25*F['stretch']-0.15*F['press'])
    cy_=-F['smile']*hr*0.09+F['frown']*hr*0.08+F['stretch']*hr*0.05
    talk=min(1,mouth); op=hr*0.3*min(1,F['jaw']+talk*0.8)*(1-F['press']*0.7)
    lipc=mix(skin,(150,60,60),0.35)
    if op>hr*0.03:
        up=bez((fx-mw,my+cy_),(fx,my-hr*0.05-F['smile']*hr*0.02),(fx+mw,my+cy_)); lo=bez((fx+mw,my+cy_),(fx,my+op+F['smile']*hr*0.06),(fx-mw,my+cy_))
        d.polygon(up+lo,fill=(95,35,38),outline=OUT)
        if F['teeth']>0.5 or F['smile']>0.5:
            tt=bez((fx-mw*0.85,my+cy_*0.8),(fx,my-hr*0.03),(fx+mw*0.85,my+cy_*0.8)); d.polygon(tt+[(fx+mw*0.7,my+cy_*0.6+hr*0.06),(fx-mw*0.7,my+cy_*0.6+hr*0.06)],fill=(245,242,232))
        if op>hr*0.12: d.ellipse((fx-mw*0.45,my+op*0.6,fx+mw*0.45,my+op*0.98),fill=(200,90,95))
        d.line(up,fill=OUT,width=W(5)); d.line(lo,fill=lipc,width=W(6))
    else:
        mid_y=my+(F['smile']*hr*0.06-F['frown']*hr*0.035)
        line=bez((fx-mw,my+cy_),(fx,mid_y),(fx+mw,my+cy_))
        d.line(line,fill=OUT,width=W(7 if F['press']<0.5 else 8))
        d.line(bez((fx-mw*0.6,my+hr*0.05),(fx,my+hr*0.1+F['frown']*hr*0.02),(fx+mw*0.6,my+hr*0.05)),fill=lipc,width=W(5))
        if F['smile']>0.3:
            for side in(-1,1): d.arc((fx+side*mw-hr*0.04,my+cy_-hr*0.04,fx+side*mw+hr*0.04,my+cy_+hr*0.04),0,360,fill=mix(skin,dk,0.6),width=W(2))
    if F['chin']>0.3:
        d.arc((fx-hr*0.13,my+hr*0.15,fx+hr*0.13,my+hr*0.32),200,340,fill=mix(skin,dk,0.8),width=W(3))
        for k in range(3): d.point((fx-hr*0.05+k*hr*0.05,my+hr*0.24+math.sin(t*20+k)*hr*0.01*F['chin']),fill=mix(skin,dk,0.9))
    # เหงื่อ
    if sweat:
        rr=random.Random(5)
        for k in range(4):
            x=hx+rr.uniform(-0.6,0.6)*hr; y=hy-hr*0.55+rr.uniform(0,0.3)*hr+((t*0.3+k*0.25)%1)*hr*0.4
            d.ellipse((x-hr*0.035,y-hr*0.05,x+hr*0.035,y+hr*0.05),fill=(225,240,250),outline=(140,180,210),width=W(2))
    return (hx,hy,hr)
