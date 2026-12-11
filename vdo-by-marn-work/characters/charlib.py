"""คลังตัวละคร vdo by marn — วาดตัวละครเต็มตัวด้วยโค้ด (PIL)
ใช้: draw_character(draw, cx, ground_y, height_px, spec, pose='stand', t=0)
spec = dict(skin, age, build, hair, hair_color, top, sleeve, bottom, bottom_color, shoes, glasses, hat, beard, extras...)
"""
import math
from PIL import ImageDraw
SKIN = {'fair':(248,220,200),'light':(236,196,166),'medium':(214,164,124),'tan':(194,140,100),
        'brown':(156,102,68),'dark':(110,70,44),'deep':(78,48,30)}
INK=(40,38,46)
def _shade(c,f): return tuple(max(0,min(255,int(v*f))) for v in c)
def _limb(d,pts,w,col):
    for a,b in zip(pts,pts[1:]): d.line((a,b),fill=col,width=int(w))
    for p in pts: d.ellipse((p[0]-w/2,p[1]-w/2,p[0]+w/2,p[1]+w/2),fill=col)
def draw_character(d, cx, ground, height, spec, pose='stand', t=0.0, face='smile'):
    age=spec.get('age','adult')
    u=height/1000.0
    prop={'toddler':dict(head=125,torso=270,leg=300,shw=150),
          'child':dict(head=105,torso=290,leg=380,shw=160),
          'teen':dict(head=82,torso=300,leg=450,shw=170),
          'adult':dict(head=75,torso=310,leg=455,shw=180),
          'elder':dict(head=76,torso=300,leg=430,shw=175)}[age]
    build={'slim':0.88,'average':1.0,'broad':1.22}[spec.get('build','average')]
    s=lambda v:v*u
    skin=SKIN[spec.get('skin','medium')]; skin_d=_shade(skin,0.85)
    hr=s(prop['head']); shw=s(prop['shw'])*build; hipw=shw*0.8
    hunch=s(18) if age=='elder' else 0
    hip_y=ground-s(prop['leg']); sh_y=hip_y-s(prop['torso']); neck_top=sh_y-s(22)
    hx=cx+hunch; hy=neck_top-hr*0.92
    top=spec.get('top',(90,120,200)); bottom_c=spec.get('bottom_color',(70,70,90)); shoes=spec.get('shoes',(60,60,70))
    bottom=spec.get('bottom','pants'); sleeve=spec.get('sleeve','short')
    limb_w=s(46)*(1.1 if build>1.1 else 1)*(1.15 if age in('toddler','child') else 1)
    # ---- back hair / hijab back
    hair=spec.get('hair','short'); hc=spec.get('hair_color',(28,26,30))
    if hair in('long','wavy','ponytail_long'): d.rounded_rectangle((hx-hr*1.08,hy-hr*0.4,hx+hr*1.08,sh_y+s(150)),s(60),fill=hc)
    if hair=='afro': d.ellipse((hx-hr*1.55,hy-hr*1.7,hx+hr*1.55,hy+hr*0.9),fill=hc)
    if hair=='hijab': d.rounded_rectangle((hx-hr*1.25,hy-hr*1.2,hx+hr*1.25,sh_y+s(120)),s(80),fill=spec.get('hijab_color',(60,110,100)))
    if hair=='ponytail': d.polygon([(hx+hr*0.7,hy-hr*0.6),(hx+hr*1.5,hy+hr*0.4),(hx+hr*1.2,hy+hr*1.4),(hx+hr*0.8,hy+hr*0.2)],fill=hc)
    # ---- legs
    foot_y=ground-s(18); knee_y=(hip_y+foot_y)/2
    stance=s(48)*build
    for side in(-1,1):
        hipx=cx+side*hipw*0.28; kx=cx+side*stance*0.9; fx=cx+side*stance
        leg_col=skin if bottom in('shorts','skirt') else bottom_c
        _limb(d,[(hipx,hip_y),(kx,knee_y),(fx,foot_y)],limb_w,skin)
        if bottom in('pants','jeans'): _limb(d,[(hipx,hip_y),(kx,knee_y),(fx,foot_y-s(10))],limb_w*1.12,bottom_c)
        if bottom=='shorts': _limb(d,[(hipx,hip_y),(kx,knee_y-s(30))],limb_w*1.2,bottom_c)
        # shoe
        d.rounded_rectangle((fx-s(42)+side*s(12),foot_y-s(16),fx+s(42)+side*s(12),ground+s(6)),s(14),fill=shoes)
        if spec.get('boots'): d.rounded_rectangle((fx-s(32),knee_y+s(40),fx+s(32),ground),s(10),fill=shoes)
    if bottom=='skirt': d.polygon([(cx-hipw*0.55,hip_y-s(40)),(cx+hipw*0.55,hip_y-s(40)),(cx+hipw*0.85,knee_y+s(10)),(cx-hipw*0.85,knee_y+s(10))],fill=bottom_c)
    if bottom in('long_skirt','sarong','dress'): d.polygon([(cx-hipw*0.55,hip_y-s(40)),(cx+hipw*0.55,hip_y-s(40)),(cx+hipw*0.75,foot_y-s(20)),(cx-hipw*0.75,foot_y-s(20))],fill=bottom_c)
    if bottom=='overalls': 
        for side in(-1,1): _limb(d,[(cx+side*hipw*0.28,hip_y),(cx+side*stance*0.9,knee_y)],limb_w*1.25,bottom_c)
    # ---- torso
    tw_top=shw; tw_bot=hipw*1.05
    d.polygon([(cx-tw_top/2+hunch*0.5,sh_y),(cx+tw_top/2+hunch*0.5,sh_y),(cx+tw_bot/2,hip_y+s(10)),(cx-tw_bot/2,hip_y+s(10))],fill=top)
    d.rounded_rectangle((cx-tw_top/2+hunch*0.5,sh_y-s(10),cx+tw_top/2+hunch*0.5,sh_y+s(70)),s(40),fill=top)
    if bottom=='overalls': d.rounded_rectangle((cx-tw_bot*0.4,sh_y+s(110),cx+tw_bot*0.4,hip_y+s(20)),s(14),fill=bottom_c); [d.line((cx+sx*tw_bot*0.32,sh_y,cx+sx*tw_bot*0.32,sh_y+s(115)),fill=bottom_c,width=int(s(16))) for sx in(-1,1)]
    if spec.get('coat'): 
        cc=spec['coat']; 
        for sx in(-1,1): d.polygon([(cx+sx*s(10)+hunch*0.5,sh_y),(cx+sx*tw_top/2+hunch*0.5,sh_y),(cx+sx*tw_bot/2*1.05,hip_y+s(60)),(cx+sx*s(14),hip_y+s(60))],fill=cc)
    if spec.get('vest'): 
        for sx in(-1,1): d.polygon([(cx+sx*s(18)+hunch*0.5,sh_y+s(5)),(cx+sx*tw_top/2+hunch*0.5,sh_y+s(5)),(cx+sx*tw_bot/2,hip_y),(cx+sx*s(18),hip_y)],fill=spec['vest'])
    if spec.get('stripes'): 
        for k in range(3): d.rectangle((cx-tw_bot/2,sh_y+s(80)+k*s(70),cx+tw_bot/2,sh_y+s(100)+k*s(70)),fill=spec['stripes'])
    if spec.get('logo_dot'): d.ellipse((cx-s(26)+hunch*0.5,sh_y+s(80),cx+s(26)+hunch*0.5,sh_y+s(132)),fill=spec['logo_dot'])
    # ---- arms
    shy=sh_y+s(30); L1=s(165); L2=s(150)
    def arm(side,a1,a2):
        sx=cx+side*(tw_top/2-s(18))+hunch*0.5
        ex=sx+side*L1*math.sin(math.radians(a1)); ey=shy+L1*math.cos(math.radians(a1))
        hx_=ex+side*L2*math.sin(math.radians(a2)); hy_=ey+L2*math.cos(math.radians(a2))
        _limb(d,[(sx,shy),(ex,ey),(hx_,hy_)],limb_w*0.9,skin)
        if sleeve=='long': _limb(d,[(sx,shy),(ex,ey),(hx_-(hx_-ex)*0.12,hy_-(hy_-ey)*0.12)],limb_w,spec.get('coat',top))
        elif sleeve=='short': _limb(d,[(sx,shy),(sx+(ex-sx)*0.5,shy+(ey-shy)*0.5)],limb_w*1.08,spec.get('coat',top))
        d.ellipse((hx_-s(30),hy_-s(30),hx_+s(30),hy_+s(30)),fill=skin)
        return hx_,hy_
    wave=pose=='wave'
    if wave: arm(1,150+12*math.sin(t*6),170+20*math.sin(t*6))
    else: arm(1,18,8)
    lh=arm(-1,18,8)
    if spec.get('cane'):
        d.line((lh[0],lh[1]-s(10),lh[0]-s(10),ground),fill=(120,80,50),width=int(s(16))); d.arc((lh[0]-s(40),lh[1]-s(40),lh[0]+s(10),lh[1]+s(10)),180,360,fill=(120,80,50),width=int(s(16)))
    if spec.get('bag'): d.rounded_rectangle((lh[0]-s(45),lh[1],lh[0]+s(45),lh[1]+s(100)),s(14),fill=spec['bag'])
    # ---- neck + head
    d.rectangle((hx-s(22),neck_top-s(10),hx+s(22),sh_y+s(10)),fill=skin_d)
    if hair!='hijab':
        for side in(-1,1): d.ellipse((hx+side*hr*0.95-s(16),hy-s(10),hx+side*hr*0.95+s(16),hy+s(30)),fill=skin)
    d.ellipse((hx-hr,hy-hr*1.05,hx+hr,hy+hr),fill=skin)
    if hair=='hijab':
        hj=spec.get('hijab_color',(60,110,100))
        d.ellipse((hx-hr*1.22,hy-hr*1.3,hx+hr*1.22,hy+hr*1.15),outline=hj,width=int(hr*0.5))
        d.chord((hx-hr*1.1,hy-hr*1.32,hx+hr*1.1,hy+hr*0.3),180,360,fill=hj)
    # ---- face
    ey=hy-hr*0.02; ex=hr*0.38; er=hr*0.11
    brow=(200,200,200) if age=='elder' else _shade(hc,0.9) if hair not in('bald','hijab') else INK
    for side in(-1,1):
        x=hx+side*ex
        if face=='laugh': d.arc((x-er*1.4,ey-er,x+er*1.4,ey+er*1.4),200,340,fill=INK,width=int(s(6)))
        else:
            d.ellipse((x-er,ey-er,x+er,ey+er),fill=INK); d.ellipse((x-er*0.35+er*0.2,ey-er*0.6,x+er*0.25+er*0.2,ey),fill=(255,255,255))
        d.line((x-er*1.6,ey-hr*0.28+(side*s(3)),x+er*1.6,ey-hr*0.30),fill=brow,width=int(s(7)))
        if age=='elder':
            d.line((x+side*er*2.2,ey-s(6),x+side*er*3.2,ey-s(14)),fill=skin_d,width=int(s(4))); d.line((x+side*er*2.2,ey+s(6),x+side*er*3.2,ey+s(12)),fill=skin_d,width=int(s(4)))
        if age in('toddler','child') or spec.get('blush'): d.ellipse((x+side*er*1.2-hr*0.14,hy+hr*0.28,x+side*er*1.2+hr*0.14,hy+hr*0.44),fill=(240,145,140))
    d.arc((hx-hr*0.12,hy+hr*0.05,hx+hr*0.12,hy+hr*0.28),20,160,fill=skin_d,width=int(s(5)))
    if age=='elder': d.line((hx-hr*0.3,hy-hr*0.55,hx+hr*0.3,hy-hr*0.55),fill=skin_d,width=int(s(4)))
    my=hy+hr*0.5
    if face=='laugh': d.chord((hx-hr*0.3,my-hr*0.12,hx+hr*0.3,my+hr*0.3),0,180,fill=(130,45,55))
    else: d.arc((hx-hr*0.28,my-hr*0.18,hx+hr*0.28,my+hr*0.14),20,160,fill=INK,width=int(s(6)))
    if spec.get('lipstick'): d.chord((hx-hr*0.2,my-hr*0.05,hx+hr*0.2,my+hr*0.12),0,180,fill=spec['lipstick'])
    bc=spec.get('beard_color',hc)
    if spec.get('beard')=='full': d.chord((hx-hr*0.95,hy-hr*0.2,hx+hr*0.95,hy+hr*1.25),10,170,fill=bc); d.arc((hx-hr*0.28,my-hr*0.18,hx+hr*0.28,my+hr*0.14),20,160,fill=(240,230,230),width=int(s(6)))
    if spec.get('beard') in('moustache','full'): d.chord((hx-hr*0.35,my-hr*0.32,hx+hr*0.35,my+hr*0.05),180,360,fill=bc)
    if spec.get('beard')=='stubble':
        for k in range(14): a=math.radians(20+k*10); d.ellipse((hx+hr*0.75*math.cos(a)-s(3),hy+hr*0.75*math.sin(a)-s(3),hx+hr*0.75*math.cos(a)+s(3),hy+hr*0.75*math.sin(a)+s(3)),fill=skin_d)
    if spec.get('earrings'): 
        for side in(-1,1): d.ellipse((hx+side*hr*0.95-s(8),hy+s(30),hx+side*hr*0.95+s(8),hy+s(46)),fill=spec['earrings'])
    # ---- front hair
    if hair in('short','sidepart','twoblock','spiky','long','wavy','ponytail','bob','bun','pigtails','buzz','bald_sides','perm','afro','ponytail_long'):
        if hair=='buzz': d.chord((hx-hr*1.02,hy-hr*1.08,hx+hr*1.02,hy+hr*0.2),180,360,fill=_shade(hc,1.0))
        elif hair=='bald_sides':
            for side in(-1,1): d.chord((hx+side*hr*0.7-hr*0.4,hy-hr*0.45,hx+side*hr*0.7+hr*0.4,hy+hr*0.25),90 if side<0 else 270,270 if side<0 else 90,fill=hc)
        elif hair=='perm':
            for k in range(9):
                a=math.radians(180+k*22.5); x=hx+hr*0.95*math.cos(a); y=hy-hr*0.1+hr*0.95*math.sin(a); d.ellipse((x-hr*0.32,y-hr*0.32,x+hr*0.32,y+hr*0.32),fill=hc)
        elif hair=='afro': d.chord((hx-hr*1.1,hy-hr*1.3,hx+hr*1.1,hy+hr*0.1),180,360,fill=hc)
        else:
            d.chord((hx-hr*1.08,hy-hr*1.18,hx+hr*1.08,hy+hr*0.55),180,360,fill=hc)
            if hair=='sidepart': d.polygon([(hx-hr*0.2,hy-hr*1.05),(hx+hr*1.05,hy-hr*0.2),(hx+hr*1.05,hy-hr*0.55)],fill=hc); d.line((hx-hr*0.25,hy-hr*1.1,hx-hr*0.5,hy-hr*0.5),fill=_shade(hc,1.6),width=int(s(4)))
            if hair=='twoblock': 
                for side in(-1,1): d.rectangle((hx+side*hr*0.98-s(10),hy-hr*0.35,hx+side*hr*0.98+s(10),hy+hr*0.1),fill=_shade(hc,0.6))
                d.polygon([(hx-hr*0.9,hy-hr*0.2),(hx-hr*0.2,hy-hr*0.5),(hx+hr*0.6,hy-hr*0.3),(hx+hr*0.5,hy-hr*0.8),(hx-hr*0.8,hy-hr*0.8)],fill=hc)
            if hair=='spiky':
                for k in range(6): x=hx-hr+k*hr*0.4; d.polygon([(x,hy-hr*0.8),(x+hr*0.4,hy-hr*0.8),(x+hr*0.2+s(20)*(k%2),hy-hr*1.6)],fill=hc)
            if hair in('long','wavy','bob','pigtails','short','ponytail','bun','ponytail_long'):
                d.polygon([(hx-hr*1.0,hy-hr*0.35),(hx-hr*0.5,hy-hr*0.8),(hx+hr*0.4,hy-hr*0.75),(hx+hr*1.0,hy-hr*0.3),(hx+hr*0.9,hy-hr*0.9),(hx-hr*0.9,hy-hr*0.9)],fill=hc)
            if hair=='bob':
                for side in(-1,1): d.rounded_rectangle((hx+side*hr*0.85-hr*0.3,hy-hr*0.5,hx+side*hr*0.85+hr*0.3,hy+hr*0.75),s(20),fill=hc)
            if hair=='wavy':
                for side in(-1,1):
                    for k in range(4): d.ellipse((hx+side*hr*1.0-hr*0.28,hy+k*hr*0.45-hr*0.3,hx+side*hr*1.0+hr*0.28,hy+k*hr*0.45+hr*0.2),fill=hc)
            if hair=='bun': d.ellipse((hx-hr*0.42,hy-hr*1.75,hx+hr*0.42,hy-hr*0.9),fill=hc)
            if hair=='pigtails':
                for side in(-1,1): d.ellipse((hx+side*hr*1.2-hr*0.32,hy-hr*0.5,hx+side*hr*1.2+hr*0.32,hy+hr*0.4),fill=hc); d.ellipse((hx+side*hr*1.0-s(10),hy-hr*0.45,hx+side*hr*1.0+s(10),hy-hr*0.25),fill=spec.get('ties',(230,80,90)))
            if hair=='short' and spec.get('fringe_spikes'):
                for k in range(5): d.polygon([(hx-hr+k*hr*0.4,hy-hr*0.45),(hx-hr+k*hr*0.4+hr*0.4,hy-hr*0.45),(hx-hr+k*hr*0.4+hr*0.2,hy-hr*0.15)],fill=hc)
    # ---- glasses
    g=spec.get('glasses')
    if g:
        gc=spec.get('glasses_color',INK)
        for side in(-1,1):
            x=hx+side*ex
            if g=='round': d.ellipse((x-er*2.3,ey-er*2.3,x+er*2.3,ey+er*2.3),outline=gc,width=int(s(6)))
            if g=='square': d.rounded_rectangle((x-er*2.6,ey-er*2,x+er*2.6,ey+er*2),s(8),outline=gc,width=int(s(6)))
            if g=='sun': d.rounded_rectangle((x-er*2.7,ey-er*2,x+er*2.7,ey+er*2.1),s(12),fill=(30,30,40))
        d.line((hx-ex+er*2.2,ey,hx+ex-er*2.2,ey),fill=gc if g!='sun' else (30,30,40),width=int(s(6)))
    # ---- hats
    h=spec.get('hat')
    if h=='cap':
        hcol=spec.get('hat_color',(200,40,50)); d.chord((hx-hr*1.08,hy-hr*1.2,hx+hr*1.08,hy+hr*0.2),180,360,fill=hcol); d.rounded_rectangle((hx,hy-hr*0.5,hx+hr*1.6,hy-hr*0.3),s(10),fill=_shade(hcol,0.8))
    if h=='straw':
        d.ellipse((hx-hr*2,hy-hr*0.85,hx+hr*2,hy-hr*0.35),fill=(220,190,120)); d.chord((hx-hr*1.0,hy-hr*1.5,hx+hr*1.0,hy-hr*0.2),180,360,fill=(230,200,130)); d.rectangle((hx-hr*1.0,hy-hr*0.75,hx+hr*1.0,hy-hr*0.6),fill=(170,60,60))
    if h=='helmet':
        d.chord((hx-hr*1.15,hy-hr*1.35,hx+hr*1.15,hy+hr*0.25),180,360,fill=(250,250,250),outline=(200,200,205),width=3); d.rectangle((hx-hr*1.3,hy-hr*0.62,hx+hr*1.3,hy-hr*0.48),fill=(250,250,250))
    if h=='beanie':
        hcol=spec.get('hat_color',(80,140,90)); d.chord((hx-hr*1.08,hy-hr*1.3,hx+hr*1.08,hy+hr*0.1),180,360,fill=hcol); d.rectangle((hx-hr*1.1,hy-hr*0.55,hx+hr*1.1,hy-hr*0.3),fill=_shade(hcol,0.8)); d.ellipse((hx-s(22),hy-hr*1.5,hx+s(22),hy-hr*1.2),fill=_shade(hcol,1.2))
    if spec.get('headphones'):
        hp=spec['headphones']; d.arc((hx-hr*1.15,hy-hr*1.3,hx+hr*1.15,hy+hr*0.6),190,350,fill=hp,width=int(s(14)))
        for side in(-1,1): d.rounded_rectangle((hx+side*hr*1.02-s(22),hy-s(30),hx+side*hr*1.02+s(22),hy+s(40)),s(12),fill=hp)
    if spec.get('stethoscope'): d.arc((cx-s(60),sh_y,cx+s(60),sh_y+s(150)),0,180,fill=(60,60,70),width=int(s(8))); d.ellipse((cx-s(14),sh_y+s(140),cx+s(14),sh_y+s(168)),fill=(160,160,170))
    return dict(head=(hx,hy,hr))

# ---------- ตัวละครสำเร็จรูป ----------
CAST = {
 'ยายบุญมี': dict(age='elder',skin='tan',build='slim',hair='bun',hair_color=(235,235,235),top=(200,120,150),sleeve='long',bottom='sarong',bottom_color=(90,60,120),shoes=(120,90,60),glasses='round',cane=True,
                 th='อายุ 72 · ยายใจดีจากอีสาน มวยผมขาว ใส่แว่นกลม ถือไม้เท้า ผ้าถุง',
                 en='elderly Thai woman, 72, white hair in a bun, round glasses, kind wrinkled face, long-sleeve pink blouse, purple sarong, wooden walking cane'),
 'ตาสมชาย': dict(age='elder',skin='brown',build='average',hair='bald_sides',hair_color=(225,225,225),beard='moustache',beard_color=(235,235,235),top=(70,110,160),stripes=(110,150,200),bottom='pants',bottom_color=(120,100,80),shoes=(70,50,40),hat='straw',
                 th='อายุ 75 · ตาชาวนา หัวล้านเหลือผมขาวข้าง หนวดขาว หมวกฟาง',
                 en='elderly Thai farmer, 75, bald with white hair at the sides, white moustache, straw hat, blue striped shirt, brown trousers'),
 'มินจุน': dict(age='adult',skin='fair',build='slim',hair='twoblock',hair_color=(110,70,40),top=(230,230,235),sleeve='long',coat=(90,110,140),bottom='jeans',bottom_color=(50,70,110),shoes=(240,240,240),
                 th='อายุ 25 · หนุ่มเกาหลี ผมทรงทูบล็อกสีน้ำตาล ผิวขาว แจ็กเก็ต',
                 en='young Korean man, 25, fair skin, brown two-block haircut, white shirt under a slate blue jacket, jeans, white sneakers'),
 'อามีนะห์': dict(age='adult',skin='medium',build='average',hair='hijab',hijab_color=(40,120,110),top=(240,200,120),sleeve='long',bottom='long_skirt',bottom_color=(60,70,110),shoes=(90,60,50),bag=(200,90,80),
                 th='อายุ 30 · สาวมุสลิมจากปัตตานี คลุมฮิญาบสีเขียว ยิ้มเก่ง ถือกระเป๋า',
                 en='Thai Muslim woman, 30, teal hijab, warm smile, mustard long-sleeve top, long navy skirt, carrying a red handbag'),
 'เจมส์': dict(age='adult',skin='deep',build='broad',hair='afro',hair_color=(25,22,22),beard='full',beard_color=(25,22,22),top=(240,240,240),sleeve='long',coat=(60,90,140),bottom='pants',bottom_color=(40,40,50),shoes=(150,90,50),
                 th='อายุ 35 · ครูสอนภาษาอังกฤษจากไนจีเรีย ผิวเข้ม ผมแอฟโฟร เคราเต็ม แจ็กเก็ตยีนส์',
                 en='Nigerian man, 35, deep dark skin, short afro, full beard, friendly smile, denim jacket over a white shirt, dark trousers'),
 'น้องข้าวหอม': dict(age='child',skin='light',hair='pigtails',hair_color=(30,25,25),top=(250,250,250),sleeve='short',bottom='skirt',bottom_color=(40,60,130),shoes=(30,30,35),ties=(240,90,110),
                 th='อายุ 7 · เด็กหญิงผมแกละ ชุดนักเรียน',
                 en='Thai girl, 7, black pigtails with pink ties, white school shirt, navy pleated skirt, black shoes'),
 'น้องภูมิ': dict(age='toddler',skin='medium',hair='short',fringe_spikes=True,hair_color=(30,25,25),top=(250,220,90),sleeve='short',bottom='overalls',bottom_color=(80,130,200),shoes=(230,80,80),
                 th='อายุ 4 · เด็กชายตัวจิ๋ว เอี๊ยมยีนส์ รองเท้าแดง',
                 en='Thai toddler boy, 4, short black hair with spiky bangs, yellow t-shirt, blue denim overalls, red shoes'),
 'พี่แนน': dict(age='adult',skin='light',build='slim',hair='wavy',hair_color=(95,60,35),glasses='square',top=(250,240,245),sleeve='long',bottom='skirt',bottom_color=(60,60,80),shoes=(40,40,50),earrings=(240,200,80),lipstick=(200,80,90),
                 th='อายุ 28 · สาวออฟฟิศ ผมยาวลอนสีน้ำตาล แว่นเหลี่ยม ต่างหูทอง',
                 en='Thai office woman, 28, long wavy brown hair, square glasses, gold earrings, light pink blouse, dark pencil skirt'),
 'ลุงเฉลิม': dict(age='adult',skin='tan',build='broad',hair='sidepart',hair_color=(140,140,140),glasses='sun',top=(60,140,90),sleeve='short',bottom='pants',bottom_color=(80,80,70),shoes=(40,40,40),boots=True,hat='cap',hat_color=(40,70,140),
                 th='อายุ 55 · ลุงเจ้าของสวน ผมดอกเลา แว่นดำ หมวกแก๊ป บู๊ตยาง',
                 en='Thai man, 55, salt-and-pepper side-parted hair, sunglasses, navy cap, green polo shirt, rubber boots, sturdy build'),
 'ป้าซุนจา': dict(age='elder',skin='light',build='average',hair='perm',hair_color=(70,60,60),top=(150,90,170),vest=(120,60,140),sleeve='long',bottom='pants',bottom_color=(80,80,95),shoes=(200,200,210),blush=True,
                 th='อายุ 65 · ป้าเกาหลีเจ้าของร้านอาหาร ผมดัดลอนสั้น เสื้อกั๊กม่วง',
                 en='Korean auntie, 65, short curly permed hair, purple padded vest, cheerful rosy cheeks, grey trousers'),
 'ต้า': dict(age='teen',skin='brown',build='slim',hair='spiky',hair_color=(30,28,30),headphones=(230,60,70),top=(240,150,40),logo_dot=(250,250,250),sleeve='short',bottom='shorts',bottom_color=(50,50,60),shoes=(250,250,250),
                 th='อายุ 16 · วัยรุ่นผมตั้ง ใส่หูฟังแดง เสื้อส้ม',
                 en='Thai teenage boy, 16, spiky black hair, red headphones, orange t-shirt, black shorts, white sneakers'),
 'หมอวิไล': dict(age='adult',skin='medium',build='average',hair='bob',hair_color=(30,28,30),glasses='round',glasses_color=(150,60,60),top=(120,170,210),sleeve='long',coat=(250,250,252),bottom='pants',bottom_color=(60,70,90),shoes=(40,40,50),stethoscope=True,
                 th='อายุ 45 · คุณหมอใจดี ผมบ็อบ แว่นกรอบแดง เสื้อกาวน์',
                 en='Thai female doctor, 45, black bob haircut, red round glasses, white lab coat over a light blue top, stethoscope'),
}

# ---------- สไตล์ "เส้นขอบ + ตัวแคปซูล" (เรียนรู้จากหลักการการ์ตูนเล่าเรื่อง ไม่ลอกตัวละคร) ----------
OUT=(25,22,28)
def draw_outline_char(d, cx, ground, height, spec, face='normal', view='front', prop=None, shake=0.0, talk=False):
    """หัวกลมใหญ่สีผิว + ตัวแคปซูลสีเสื้อ + แขนขาเส้นเดียว · ขอบดำหนา"""
    u=height/1000.0; s=lambda v:v*u; lw=max(3,int(s(9)))
    skin=SKIN[spec.get('skin','medium')]; top=spec.get('top',(90,120,200)); hc=spec.get('hair_color',(28,26,30))
    age=spec.get('age','adult'); hr=s({'toddler':170,'child':155,'teen':140,'adult':135,'elder':135}[age])
    body_h=s({'toddler':260,'child':300,'teen':360,'adult':380,'elder':360}[age]); bw=s(170)*{'slim':0.9,'average':1.0,'broad':1.2}[spec.get('build','average')]
    leg=s({'toddler':160,'child':220,'teen':300,'adult':300,'elder':280}[age])
    hip=ground-leg; btop=hip-body_h; hy=btop-hr*0.82; x=cx+shake
    # legs (stick) + feet
    for sd in(-1,1):
        d.line((x+sd*bw*0.22,hip-s(20),x+sd*bw*0.26,ground-s(14)),fill=OUT,width=lw)
        d.ellipse((x+sd*bw*0.26-s(30),ground-s(26),x+sd*bw*0.26+s(30),ground+s(4)),fill=OUT)
    # arms (stick) — hang slightly out
    for sd in(-1,1):
        ax0=x+sd*bw*0.42; ay0=btop+s(70); ax1=x+sd*bw*0.62; ay1=btop+body_h*0.78
        d.line((ax0,ay0,ax1,ay1),fill=OUT,width=lw); d.ellipse((ax1-s(12),ay1-s(12),ax1+s(12),ay1+s(12)),fill=OUT)
        if prop and sd==1:
            pc,pw,ph=prop[:3]
            if len(prop)>3 and prop[3]=='round':
                d.ellipse((ax1-pw*u/2,ay1-s(30),ax1+pw*u/2,ay1-s(30)+ph*u),fill=pc,outline=OUT,width=max(2,lw//2))
                d.ellipse((ax1-pw*u*0.25,ay1-s(30)+ph*u*0.15,ax1-pw*u*0.05,ay1-s(30)+ph*u*0.35),fill=(255,255,240))
            else: d.rectangle((ax1-pw*u/2,ay1-s(10),ax1+pw*u/2,ay1+ph*u),fill=pc,outline=OUT,width=max(2,lw//2))
    # capsule body
    d.rounded_rectangle((x-bw/2,btop,x+bw/2,hip+s(10)),int(bw/2),fill=top,outline=OUT,width=lw)
    if spec.get('collar'): 
        for sd in(-1,1): d.polygon([(x,btop+s(8)),(x+sd*s(55),btop+s(4)),(x+sd*s(40),btop+s(50))],fill=_shade(top,0.85),outline=OUT)
    for k in range(spec.get('buttons',0)): d.ellipse((x-s(9),btop+s(70)+k*s(60),x+s(9),btop+s(88)+k*s(60)),fill=_shade(top,0.6))
    if spec.get('necklace'): d.arc((x-s(50),btop-s(30),x+s(50),btop+s(60)),20,160,fill=spec['necklace'],width=max(2,lw//2))
    # head
    hair=spec.get('hair','short')
    if view=='back':
        d.ellipse((x-hr,hy-hr,x+hr,hy+hr),fill=hc,outline=OUT,width=lw)
        for k in range(7): a=math.radians(200+k*20); d.arc((x-hr*0.9,hy-hr*0.9,x+hr*0.9,hy+hr*0.9),200+k*20,215+k*20,fill=_shade(hc,1.8),width=max(2,lw//2))
        return
    if hair=='perm':
        for k in range(11):
            a=math.radians(160+k*22); px=x+hr*0.95*math.cos(a); py=hy-hr*0.05+hr*0.95*math.sin(a)
            d.ellipse((px-hr*0.36,py-hr*0.36,px+hr*0.36,py+hr*0.36),fill=hc,outline=OUT,width=max(2,lw//2))
    if hair in('long','wavy'): d.rounded_rectangle((x-hr*1.05,hy-hr*0.3,x+hr*1.05,hy+hr*1.4),int(hr*0.5),fill=hc,outline=OUT,width=lw)
    d.ellipse((x-hr,hy-hr,x+hr,hy+hr),fill=skin,outline=OUT,width=lw)
    if hair in('short','sidepart','long','wavy','messy','bob','bun'):
        pts=[(x-hr*1.02,hy+hr*0.05)]
        for k in range(9):
            a=math.radians(180+k*22.5); r=hr*1.08
            pts.append((x+r*math.cos(a),hy+r*math.sin(a)-hr*0.05))
        pts.append((x+hr*1.02,hy+hr*0.05))
        # fringe zigzag
        fr=[(x+hr*0.98,hy-hr*0.15)]
        for k in range(7): fr.append((x+hr*0.98-k*hr*0.33,hy-hr*(0.55 if k%2 else 0.25)))
        d.polygon(pts+fr[::-1][:-1] if False else pts+fr,fill=hc,outline=OUT)
        for k in range(5): d.line((x-hr*0.6+k*hr*0.3,hy-hr*0.95,x-hr*0.7+k*hr*0.32,hy-hr*0.45),fill=_shade(hc,1.9),width=max(2,lw//3))
        if hair=='bun': d.ellipse((x-hr*0.35,hy-hr*1.55,x+hr*0.35,hy-hr*0.85),fill=hc,outline=OUT,width=lw)
        if hair=='bob':
            for sd in(-1,1): d.rounded_rectangle((x+sd*hr*0.88-hr*0.22,hy-hr*0.4,x+sd*hr*0.88+hr*0.22,hy+hr*0.7),int(hr*0.15),fill=hc,outline=OUT,width=max(2,lw//2))
    if hair=='hijab':
        hj=spec.get('hijab_color',(60,110,100)); d.ellipse((x-hr*1.18,hy-hr*1.2,x+hr*1.18,hy+hr*1.25),outline=hj,width=int(hr*0.32)); d.chord((x-hr*1.05,hy-hr*1.15,x+hr*1.05,hy+hr*0.1),180,360,fill=hj)
    # face
    ey=hy+hr*0.05; ex=hr*0.36
    for sd in(-1,1):
        px=x+sd*ex
        if face in('happy','laugh'): d.arc((px-s(22),ey-s(14),px+s(22),ey+s(18)),200,340,fill=OUT,width=lw)
        elif face=='tired':
            d.ellipse((px-s(28),ey-s(4),px+s(28),ey+s(40)),fill=_shade(skin,0.78)); d.chord((px-s(16),ey-s(16),px+s(16),ey+s(16)),0,180,fill=OUT)
        elif face=='scared': d.ellipse((px-s(18),ey-s(22),px+s(18),ey+s(22)),fill=(255,255,255),outline=OUT,width=max(2,lw//2)); d.ellipse((px-s(7),ey-s(7),px+s(7),ey+s(7)),fill=OUT)
        else: d.ellipse((px-s(13),ey-s(16),px+s(13),ey+s(16)),fill=OUT)
        tilt=s(10) if face in('scared','tired') else (-s(16) if face=='serious' else 0)
        d.line((px-s(26),ey-hr*0.32-(tilt if sd>0 else -tilt)*0.5,px+s(26),ey-hr*0.32+(tilt if sd>0 else -tilt)*0.5),fill=OUT,width=max(2,int(lw*0.8)))
        if spec.get('blush') or age in('child','toddler'): d.ellipse((px+sd*s(10)-s(26),ey+hr*0.25,px+sd*s(10)+s(26),ey+hr*0.25+s(18)),fill=(240,150,150))
    d.line((x+s(2),hy+hr*0.18,x-s(10),hy+hr*0.34),fill=OUT,width=max(2,lw//2)); d.line((x-s(10),hy+hr*0.34,x+s(8),hy+hr*0.36),fill=OUT,width=max(2,lw//2))
    my=hy+hr*0.55
    if face=='laugh' or (talk and face=='happy'): d.chord((x-s(34),my-s(16),x+s(34),my+s(40)),0,180,fill=OUT); d.chord((x-s(20),my+s(14),x+s(20),my+s(36)),0,180,fill=(220,90,100))
    elif face=='happy': d.arc((x-s(30),my-s(22),x+s(30),my+s(14)),20,160,fill=OUT,width=lw)
    elif face=='scared': d.ellipse((x-s(16),my-s(14),x+s(16),my+s(18+(10 if talk else 0))),fill=OUT)
    elif talk: d.ellipse((x-s(20),my-s(10),x+s(20),my+s(22)),fill=OUT)
    else: d.line((x-s(18),my,x+s(18),my),fill=OUT,width=max(2,int(lw*0.8)))
    g=spec.get('glasses')
    if g:
        for sd in(-1,1):
            px=x+sd*ex
            if g=='round': d.ellipse((px-s(38),ey-s(38),px+s(38),ey+s(38)),outline=OUT,width=max(2,lw//2))
            else: d.rounded_rectangle((px-s(42),ey-s(30),px+s(42),ey+s(30)),s(8),outline=OUT,width=max(2,lw//2))
        d.line((x-ex+s(38),ey,x+ex-s(38),ey),fill=OUT,width=max(2,lw//2))
    if shake:
        for sd in(-1,1):
            bx=x+sd*(bw*0.9+s(40)); pts=[(bx+(s(14) if k%2 else -s(14)),btop-s(40)+k*s(30)) for k in range(5)]
            d.line(pts,fill=(255,255,255),width=lw+4); d.line(pts,fill=OUT,width=max(2,lw//2))
