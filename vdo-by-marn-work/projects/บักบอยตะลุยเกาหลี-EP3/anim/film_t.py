# เครื่องเล่นแอนิเมชัน: อ่าน script.py → สร้างไทม์ไลน์ → เรนเดอร์เฟรม (แบ่งช่วงให้หลายโปรเซส)
import sys, os, json, math, random, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import script as S, rig, bgs, bgs2, ink
import toon as chibi
D=sys.argv[1]; VO=json.load(open(D+'voice.json'))
W,H,FPS=1080,1920,24
R0='/tmp/claude-0/s/151178711689/scratchpad/'
FK=R0+'fonts/package/files/kanit-%s-%s-normal.woff'; FKR='/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc'
NAVY=(27,38,79); RED=(200,16,32); WHITE=(255,255,255); YEL=(255,214,60); INK=(25,22,28)
_fc={}
def fnt(k,w,z):
    key=(k,w,z)
    if key not in _fc: _fc[key]=ImageFont.truetype(FKR,z) if k=='ko' else ImageFont.truetype(FK%(k,w),z,layout_engine=ImageFont.Layout.RAQM)
    return _fc[key]
def kind(ch):
    o=ord(ch)
    if 0x0E00<=o<=0x0E7F: return 'thai'
    if 0xAC00<=o<=0xD7AF or 0x3130<=o<=0x318F: return 'ko'
    return 'latin'
def runs(tx):
    out=[]
    for ch in tx:
        k=kind(ch) if ch!=' ' else (out[-1][0] if out else 'latin')
        if out and out[-1][0]==k: out[-1][1]+=ch
        else: out.append([k,ch])
    return out
def tw(tx,z,w=700): return sum(fnt(k,w,z).getlength(s) for k,s in runs(tx))
def text(img,tx,cx,y,z,col,w=700,stroke=0,scol=INK,alpha=255):
    L=Image.new('RGBA',img.size,(0,0,0,0)); d=ImageDraw.Draw(L); x=cx-tw(tx,z,w)/2
    for k,s in runs(tx):
        f=fnt(k,w,z); d.text((x,y),s,font=f,fill=col+(alpha,),anchor='lm',stroke_width=stroke,stroke_fill=scol+(alpha,)); x+=f.getlength(s)
    img.alpha_composite(L)
def sh_(c): return tuple(int(v*0.85) for v in c)
def ease(x): x=max(0,min(1,x)); return x*x*(3-2*x)
NAMES=S.NAMES
NCOL=S.NCOL
ACTORS=list(NAMES)
# ---------- build timeline
GAP=0.04
TL=[]; t=0.0
for si,sc in enumerate(S.SCENES):
    state={a:dict(x=0,vis=False,act='stand',face='neutral',facing=0,prop=None,look=0,shake=0) for a in ACTORS}
    for a,v in sc['st'].items(): state[a].update(v); state[a].setdefault('vis',True)
    for a,v in sc['st'].items():
        if 'vis' not in v: state[a]['vis']=True
    tod=sc['tod']
    for bi,b in enumerate(sc['beats']):
        key=f'{si}_{bi}'; dur=b.get('dur',0)
        if not b.get('keep') and 'say' not in b: dur=max(S.SILENT_MIN,dur*S.SILENT_K)
        if 'say' in b: dur=VO[key]['dur']+GAP+0.06+b.get('hold',0.8)*S.HOLD_K
        st0={a:dict(v) for a,v in state.items()}
        st1={a:dict(v) for a,v in state.items()}
        for a,v in b.get('st',{}).items():
            st1[a].update(v)
            if 'vis' not in v and a in b.get('st',{}): st1[a]['vis']=st1[a].get('vis',True) if a in sc['st'] or st0[a]['vis'] else True
        moves={a:(st0[a]['x'],v['to']) for a,v in b.get('st',{}).items() if 'to' in v}
        TL.append(dict(t0=t,t1=t+dur,si=si,bi=bi,key=key,beat=b,scene=sc,st=st1,moves=moves,tod=tod,tod_to=b.get('tod_to')))
        for a,(x0,x1) in moves.items(): st1[a]['x']=x1; st1[a].pop('to',None)
        if b.get('tod_to'): tod=b['tod_to']
        state=st1; t+=dur
BODY=t; ENDCARD=0.5; DUR=BODY+ENDCARD; N=int(DUR*FPS)
json.dump([dict(t0=e['t0'],t1=e['t1'],key=e['key'],say=e['beat'].get('say',[None])[0],fx=e['beat'].get('fx'),scene=e['scene']['id'],tod=e['tod'],cap=e['beat'].get('cap'),music=e['beat'].get('music'),bg=e['scene']['bg'],shock=any(v.get('face')=='shock' for v in e['beat'].get('st',{}).values())) for e in TL]+[{'body':BODY,'dur':DUR}],open(D+'timeline.json','w'),ensure_ascii=False)
if len(sys.argv)>2 and sys.argv[2]=='plan': print('total',round(DUR,1)); sys.exit()
if len(sys.argv)>2 and sys.argv[2]=='export':
    ex=[]
    for e in TL:
        b=e['beat']; item=dict(t0=e['t0'],t1=e['t1'],bg=e['scene']['bg'],sid=e['si'],bi=e['bi'],tod=e['tod'],tod_to=e['tod_to'],cam=list(b.get('cam',('wide',))),
             st=e['st'],moves=e['moves'],fx=b.get('fx'),cap=b.get('cap'),title=b.get('title'),card=b.get('card'),freeze=bool(b.get('freeze')),music=b.get('music'),chat=b.get('chat'),phone=bool(e['scene'].get('phone')),cut=bool(e['scene'].get('cut')),sfirst=e['bi']==0,dur=e['t1']-e['t0'])
        if 'say' in b: item['say']=dict(who=b['say'][0],sub=b['say'][2],env=VO[e['key']]['env'])
        ex.append(item)
    json.dump(dict(beats=ex,body=BODY,dur=DUR,fps=FPS,names=NAMES,ncol=NCOL),open(sys.argv[3],'w'),ensure_ascii=False); print('exported',len(ex)); sys.exit()
# ---------- backgrounds cache
_bg={}
def BG(name,tod):
    k=(name,tod)
    if k not in _bg: _bg[k]=ink.inkify(bgs.BUILD[name](tod),edge_thr=30,dark_q=0.08)
    return _bg[k]
STRIP={}
GRADE={'predawn':((0.55,0.6,0.95),(0,0,10)),'dawn':((0.95,0.82,0.85),(10,0,0)),'morning':((1,1,1),(0,0,0)),'late_morning':((1.02,1.02,1),(0,0,0)),'noon':((1.04,1.04,1.02),(0,0,0)),
       'afternoon':((1.05,1.0,0.92),(4,0,0)),'golden':((1.08,0.96,0.8),(10,4,0)),'sunset':((1.05,0.82,0.75),(14,0,8)),'night':((0.62,0.66,0.88),(0,0,10)),'late':((0.45,0.5,0.72),(0,0,8)),'flash':((1.0,0.88,0.7),(28,16,0))}
GRADE_BG={('room','night'):((0.88,0.8,0.7),(6,2,0)),('room','late'):((0.55,0.58,0.78),(0,0,8)),('room','predawn'):((0.66,0.66,0.86),(0,0,10)),('home','night'):((0.86,0.95,0.92),(0,4,2)),('van_in','dawn'):((0.85,0.8,0.88),(6,0,6))}
def grade_arr(a,tod,tod_to,k,bg=None):
    m0,a0=GRADE_BG.get((bg,tod),GRADE[tod])
    if tod_to: m1,a1=GRADE[tod_to]; m=[m0[i]*(1-k)+m1[i]*k for i in range(3)]; ad=[a0[i]*(1-k)+a1[i]*k for i in range(3)]
    else: m,ad=m0,a0
    return np.clip(a*np.array(m,np.float32)+np.array(ad,np.float32),0,255)
VIG=None
_PAP=None
def paper():
    global _PAP
    if _PAP is None:
        n=np.random.default_rng(2).normal(0,1,(H//3+1,W//3+1)); _PAP=(1+0.02*np.kron(n,np.ones((3,3)))[:H,:W])[...,None].astype(np.float32)
    return _PAP
def vignette():
    global VIG
    if VIG is None:
        yy,xx=np.mgrid[0:H,0:W]; VIG=np.clip(1-0.35*(((xx-W/2)/(W*0.7))**2+((yy-H/2)/(H*0.75))**2),0.55,1)[...,None].astype(np.float32)
    return VIG
PROPS={'cabbage':('fruit',(140,190,90),95),'radish':('fruit',(245,245,235),70),'strawberry':('fruit',(220,40,50),45),'green':('fruit',(170,205,95),28),
       'bigpear':('fruit',(212,170,90),85),'jar':('fruit',(170,110,60),55),'envelope':('envelope',(250,245,230),70),'bagw':('bag',(232,218,175),50),
       'bucket':('bucket',(70,120,200),70),'bowl':('bowl',(240,240,240),65)}
def prop_of(v):
    p=v.get('prop')
    if not p: return None
    if isinstance(p,tuple): p=p[0]
    return PROPS.get(p)
def actor_x(e,a,t):
    st=e['st'][a]
    if a in e['moves']:
        x0,x1=e['moves'][a]; md=min(e['t1']-e['t0'], abs(x1-x0)/380.0+0.01); k=min(1,(t-e['t0'])/md)
        # ออกตัว-หยุดนุ่มๆ (ไม่กระตุก)
        kk=k if md<0.8 else (k*k*(3-2*k))*0.35+k*0.65
        return x0+(x1-x0)*kk, k<1, (1 if x1>x0 else -1)
    return st['x'],False,st.get('facing',1)
def speaker_mouth(e,a,t):
    b=e['beat']
    if 'say' in b and b['say'][0]==a:
        env=VO[e['key']]['env']; fi=int((t-e['t0'])*30)
        if 0<=fi<len(env): return env[fi]*1.3 if env[fi]>0.12 else 0
    return 0.0
SEAT_Y={'van_in':2380}
def gesture(e,a,t):
    b=e['beat']
    if 'say' in b and b['say'][0]==a:
        env=VO[e['key']]['env']; fi=int((t-e['t0'])*30); w=env[max(0,fi-8):fi+8]
        if w: return min(1,sum(w)/len(w)*1.6)
    return 0.0
def draw_box(d,x,g,state,t):
    W_=7; c=(205,160,105); dk=(170,125,80)
    d.rectangle((x-260,g-330,x+260,g),fill=c,outline=INK,width=W_); d.line((x-260,g-200,x+260,g-200),fill=dk,width=4)
    if state=='open':
        d.polygon([(x-260,g-330),(x-330,g-430),(x-40,g-430),(x,g-330)],fill=dk,outline=INK); d.polygon([(x+260,g-330),(x+330,g-430),(x+40,g-430),(x,g-330)],fill=dk,outline=INK)
        for k,(cc,w) in enumerate([((250,240,200),110),((215,50,40),90),((150,90,40),80),((245,235,215),100)]): xx=x-190+k*125; d.rounded_rectangle((xx-w/2,g-400,xx+w/2,g-300),16,fill=cc,outline=INK,width=4)
    else:
        d.rectangle((x-260,g-345,x+260,g-320),fill=(225,190,140),outline=INK,width=5); d.rectangle((x-30,g-345,x+30,g),fill=(200,200,195))
        if state=='brand':
            d.rectangle((x-210,g-270,x+210,g-110),fill=(255,255,255),outline=INK,width=6); text_d(d,'บ้านส่งของเกาหลี',x,g-215,46,(27,38,79)); text_d(d,'จากไทย ถึงเกาหลี',x,g-150,34,(200,16,32))
        if state=='label':
            d.rectangle((x-150,g-260,x+40,g-120),fill=(255,255,255),outline=INK,width=5); text_d(d,'เกาหลี',x-55,g-215,46,(27,38,79))
            for q in range(3): d.line((x-130,g-170+q*18,x+20,g-170+q*18),fill=(60,60,60),width=4)
        if state=='heart':
            text_d(d,'ถึงเอก',x-120,g-150,70,(40,40,90)); hx,hy=x+150,g-150
            d.ellipse((hx-44,hy-40,hx+4,hy+8),fill=RED); d.ellipse((hx-4,hy-40,hx+44,hy+8),fill=RED); d.polygon([(hx-44,hy-10),(hx+44,hy-10),(hx,hy+50)],fill=RED)
def text_d(d,tx,cx,cy,z,col):
    f=fnt('thai',700,z); d.text((cx,cy),tx,font=f,fill=col,anchor='mm')
def draw_pot(d,x,g,t):
    d.rounded_rectangle((x-190,g-110,x+190,g),20,fill=(60,60,66),outline=INK,width=6); d.rectangle((x-120,g-140,x+120,g-110),fill=(40,40,44))
    for k in range(5): fl=24+10*math.sin(t*20+k*2); d.polygon([(x-90+k*45,g-110),(x-75+k*45,g-110-fl),(x-60+k*45,g-110)],fill=(80,140,255))
    d.chord((x-230,g-420,x+230,g-130),0,180,fill=(190,190,195),outline=INK,width=7); d.rectangle((x-230,g-300,x+230,g-275),fill=(170,170,176),outline=INK,width=5)
    for side in(-1,1): d.rounded_rectangle((x+side*230-(40 if side>0 else 0),g-300,x+side*230+(0 if side>0 else 40)+side*0,g-280),8,fill=(40,40,44))
    d.ellipse((x-215,g-320,x+215,g-268),fill=(160,80,40)); 
    for k in range(5): d.arc((x-160+k*60,g-315,x-110+k*60,g-285),0,180,fill=(245,235,200),width=6)
    for k in range(4):
        yy=g-380-((t*70+k*55)%230); a=1-((t*70+k*55)%230)/230
        d.arc((x-150+k*85,yy-60,x-90+k*85,yy+60),90,270,fill=(250,250,250),width=int(4+8*a))
def back_(x):
    x=max(0,min(1,x)); c=1.7; return 1+(c+1)*(x-1)**3+c*(x-1)**2
def draw_world(e,t):
    sc=e['scene']; sc_=sc; name=sc['bg']; lt=t-e['t0']; d_=e['t1']-e['t0']
    img=BG(name,e['tod']).copy(); d=ImageDraw.Draw(img)
    if name=='van_in':
        if e['tod'] not in STRIP: STRIP[e['tod']]=bgs.van_window_strip(e['tod'])
        if e['tod_to'] and e['tod_to'] not in STRIP: STRIP[e['tod_to']]=bgs.van_window_strip(e['tod_to'])
        off=int((t*420)%3000); win=STRIP[e['tod']].crop((off,0,off+2400,900))
        if e['tod_to']: win=Image.blend(win,STRIP[e['tod_to']].crop((off,0,off+2400,900)),ease(lt/d_))
        img.paste(win,(0,700)); 
        for x in range(0,WW_ if False else 2400,600): d.rectangle((x,650,x+60,1650),fill=(60,62,70))
        d.rectangle((0,640,2400,700),fill=(60,62,70)); d.rectangle((0,1600,2400,1680),fill=(60,62,70))
        for x0 in (250,1050,1650): d.rounded_rectangle((x0-50,1500,x0+450,2300),60,fill=(40,45,70),outline=INK,width=8)
    if name=='van_out':
        vx=-800+lt/d_*3000; bgs.draw_van(d,vx,2400+math.sin(t*20)*4,True)
    # fx behind actors
    fx=e['beat'].get('fx')
    if sc.get('snow') and name=='room':
        rr=random.Random(5)
        for k in range(70):
            x0=rr.uniform(330,1070); sp=rr.uniform(60,140); y0=730+((rr.uniform(0,600)+t*sp)%590); x0+=math.sin(t*1.3+k)*12
            if not (680<x0<720): d.ellipse((x0-7,y0-7,x0+7,y0+7),fill=(235,240,250))
        d.rectangle((326,1300,1074,1326),fill=(245,248,252))
    if name=='bowl':
        for q in range(5):
            ph=((t*0.35+q*0.2)%1); yy=1500-ph*900; xx=700+q*250+math.sin(t*1.5+q)*60
            d.arc((xx-90,yy-200,xx+90,yy+200),90,270,fill=(255,255,255) if ph<0.7 else (235,225,215),width=int(20*(1-ph))+4)
        if fx=='pour':
            k=ease(lt/0.6); d.line((1500,600,1380,900),fill=(180,180,190),width=40); d.chord((1250,820,1560,1060),0,180,fill=(190,190,198),outline=INK,width=8)
            d.line((1330,1000,1300+math.sin(t*20)*6,1620),fill=(130,60,30),width=int(46*k))
        if fx=='chop':
            k=ease(lt/1.2); yy=1500-k*700
            for o in (-30,40): d.line((1150+o,yy-900,1200+o*0.3,yy+60),fill=(160,115,60),width=26)
            for j in range(9): d.line((1150+j*12,yy+40,1140+j*14+math.sin(t*5+j)*10,yy+40+(1-k)*80+500*k),fill=(250,240,205),width=12)
    if name=='sky_travel' and fx=='plane':
        k=lt/max(0.01,d_); px=-700+3800*k; py=1500-500*k+math.sin(t*2)*30
        d.polygon([(px,py),(px+700,py-40),(px+820,py),(px+700,py+60),(px,py+60)],fill=(250,250,252),outline=INK); d.line([(px,py),(px+700,py-40),(px+820,py),(px+700,py+60),(px,py+60),(px,py)],fill=INK,width=8)
        d.polygon([(px+300,py+20),(px+520,py+20),(px+250,py+330)],fill=(230,232,240),outline=INK); d.polygon([(px+40,py+10),(px+120,py+10),(px+10,py-200)],fill=(200,16,32),outline=INK)
        for q in range(6): d.ellipse((px+200+q*80,py+5,px+240+q*80,py+35),fill=(120,160,210))
        d.rectangle((px+250,py+90,px+330,py+160),fill=(205,160,105),outline=INK,width=5)
    bx_=e['beat'].get('box',sc.get('box'))
    if bx_ and not sc.get('desk'): draw_box(d,bx_[0],bgs.GROUND+bx_[2] if len(bx_)>2 else bgs.GROUND,bx_[1],t)
    if fx=='alarm':
        sh=math.sin(t*60)*8; d.rounded_rectangle((180+sh,2290,330+sh,2360),14,fill=(25,25,30),outline=INK,width=5); d.rectangle((195+sh,2300,315+sh,2350),fill=(255,240,180) if math.sin(t*8)>0 else (170,200,250))
        for k in range(3): d.arc((140+sh-k*30,2240-k*30,370+sh+k*30,2400+k*30),200,250,fill=WHITE,width=6)
    if fx in('door','door_o') and name=='room':
        k=ease(lt/1.2) if fx=='door' else 1; d.rectangle((2050,800,2050+350*(1-k),2060),fill=(140,105,75),outline=(38,28,30),width=8); d.rectangle((2050+350*(1-k),800,2400,2060),fill=(15,18,30))
    # actors: คนอยู่ลึก (z ลบ) วาดก่อน ตัวเล็กลงนิด
    order=sorted([a for a in ACTORS if e['st'][a]['vis']],key=lambda a:(e['st'][a].get('z',0) or 0, e['st'][a]['x']))
    heads={}; idx=TL.index(e.get('_src',e)); prev=TL[idx-1] if idx>0 and TL[idx-1]['si']==e['si'] else None
    for a in order:
        st=e['st'][a]; x,moving,mdir=actor_x(e,a,t); act=st.get('act','stand'); facing=st.get('facing',0)
        if moving: act='walk' if act!='carry' else 'carry_walk'; facing=mdir
        z=st.get('z',0) or 0; sc=1+z*0.12; ground=bgs.GROUND+z*260+(0 if name!='van_in' else -120)
        mouth=speaker_mouth(e,a,t); g=gesture(e,a,t)
        hsc=rig.CHARS[a]['height']; phase=(abs(x-e['moves'][a][0])/(464*hsc)) if a in e['moves'] else 0
        ph=((t+hash(a)%7*0.37)%3.6); bl=max(0,1-abs(ph-0.06)/0.06)
        f1=rig.face_params(st.get('face','neutral'))
        if prev and prev['st'][a]['vis'] and prev['st'][a].get('face')!=st.get('face'): f1=rig.lerp_face(rig.face_params(prev['st'][a].get('face','neutral')),f1,ease(lt/0.8))
        pr=st.get('prop'); pr=pr[0] if isinstance(pr,(tuple,list)) else pr
        kw=dict(t=t,lt=lt,act=act,phase=phase,gest=g,face=f1,mouth=mouth,blink=bl,facing=facing,prop=pr,look=st.get('look',0),sweat=st.get('sweat',0),vapor=st.get('vapor',0),speaking=('say' in e['beat'] and e['beat']['say'][0]==a))
        if act in rig.act_pose.__code__.co_consts or True:
            P_=rig.act_pose(act,t,lt,0)
            if act in chibi.STOOL and name!='van_in': u_=1.12*hsc*sc; d.rounded_rectangle((x-150*u_,ground-190*u_,x+150*u_,ground-150*u_),12,fill=(60,110,190),outline=chibi.INK,width=8); [d.line((x+k*120*u_,ground-150*u_,x+k*140*u_,ground),fill=chibi.INK,width=22) for k in (-1,1)]; [d.line((x+k*120*u_,ground-150*u_,x+k*140*u_,ground),fill=(60,110,190),width=10) for k in (-1,1)]
        if act=='lie':
            L=Image.new('RGBA',(1300,1500),(0,0,0,0)); ld=ImageDraw.Draw(L); kw['act']='stand'; kw['facing']=0
            hp=chibi.draw(L,a,650,1400,1.12*hsc*sc,t,act='lie',face=st.get('face','sleepy'),mouth=mouth,blink=bl); R=L.rotate(90,expand=True,resample=Image.BICUBIC)
            ox=int(x-850); oy=int(ground-650-170)
            img.alpha_composite(R,(max(0,ox),max(0,oy))); d=ImageDraw.Draw(img)
            bc=(110,140,190) if a!='fon' else (200,130,140); d.rounded_rectangle((ox+700,oy+470,ox+1420,oy+840),110,fill=bc,outline=INK,width=6)
            for q in range(3): d.line((ox+800+q*200,oy+500,ox+780+q*200,oy+810),fill=sh_(bc),width=5)
            hx,hy,hr=hp; heads[a]=(ox+hy, oy+(1300-hx), hr)
            continue
        heads[a]=chibi.draw(img,a,x,ground,1.12*hsc*sc,t,act=act,face=st.get('face','neutral'),mouth=mouth,blink=bl,facing=facing,prop=pr,rich=st.get('rich',False),walk=(phase*2 if moving else None),look=st.get('look',0),gest=g,speaking=kw['speaking']); d=ImageDraw.Draw(img)
    # fx in front
    if sc_.get('desk'):
        bgs.counter_desk(d)
        if bx_: draw_box(d,bx_[0],1950,bx_[1],t)
    if fx in('thought','thought_money') and 'boy' in heads:
        hx,hy,hr=heads['boy']; cx_=hx+560; cy_=hy-520; k=back_(lt/0.5)
        for q,(ox,oy,rr) in enumerate([(-300,330,40),(-220,230,60)]): d.ellipse((hx+ox*k+150-rr*k,hy-120+oy*0-rr*k-q*90,hx+ox*k+150+rr*k,hy-120+rr*k-q*90),fill=(255,255,255),outline=INK,width=6)
        for j in range(7): a_=j/7*math.tau; d.ellipse((cx_+math.cos(a_)*380*k-200*k,cy_+math.sin(a_)*250*k-150*k,cx_+math.cos(a_)*380*k+200*k,cy_+math.sin(a_)*250*k+150*k),fill=(255,255,255),outline=INK,width=6)
        d.ellipse((cx_-480*k,cy_-300*k,cx_+480*k,cy_+300*k),fill=(255,255,255))
        if k>0.5 and fx=='thought': bgs.draw_bowl(d,cx_,cy_+40,640*k)
        if k>0.5 and fx=='thought_money': money_pile(d,cx_,cy_+60,k)
        for q in range(3): yy=cy_-150-((t*90+q*60)%200); d.arc((cx_-120+q*90,yy-60,cx_-60+q*90,yy+60),90,270,fill=(200,200,205),width=8)
    if e['scene'].get('pot'): draw_pot(d,e['scene']['pot'],bgs.GROUND+150,t)
    if fx in('thin_k','thin_b','bag_k','bag_b'):
        who='kim' if fx.endswith('_k') else 'ek'
        x,_,_=actor_x(e,who,t); fac=e['st'][who].get('facing',1); bx=x+fac*230; by=bgs.GROUND-1180
        d.line((bx-260,by-40,bx+260,by+10),fill=(90,65,45),width=22)
        if fx=='thin_b':
            gx=x-fac*160; gy=bgs.GROUND; d.polygon([(gx-70,gy-130),(gx+70,gy-130),(gx+52,gy),(gx-52,gy)],fill=(70,120,200),outline=INK); d.ellipse((gx-70,gy-150,gx+70,gy-110),fill=(160,200,90),outline=INK,width=4)
        if fx.startswith('thin'):
            n=max(1,5-int(4*min(1,lt/(d_*0.85))))
            for k in range(5):
                fxk=bx-80+k*40; fyk=by+40+abs(k-2)*10
                if k==2: d.ellipse((fxk-22,fyk-20,fxk+22,fyk+26),fill=(170,205,95),outline=INK,width=4)
                elif k< 2 and n>k+3 or k>2 and n>k-1 or False: d.ellipse((fxk-14,fyk-12,fxk+14,fyk+16),fill=(160,200,90),outline=INK,width=3)
            # falling small fruit
            ph=(lt*1.4)%1
            d.ellipse((bx+60-12,by+60+ph*600-12,bx+60+12,by+60+ph*600+12),fill=(160,200,90),outline=INK,width=3)
        else:
            k=min(1,lt/(d_*0.7)); d.rectangle((bx-30,by+20,bx+30,by+20+90*k+10),fill=(232,218,175),outline=INK,width=4)
    if fx=='bigdrop':
        x,_,_=actor_x(e,'kim' if e['st']['kim']['vis'] else 'ek',t); bx=x+230; by=bgs.GROUND-1150; k=min(1,max(0,(lt-0.8)/0.8))
        d.line((bx-260,by-40,bx+260,by+10),fill=(90,65,45),width=22)
        yb=by+40+k*k*900; d.ellipse((bx-26,yb-24,bx+26,yb+30),fill=(170,205,95),outline=INK,width=4)
    if fx=='spicy' and 'kim' in heads:
        hx,hy,hr=heads['kim']
        for k in range(3):
            yy=hy-hr*1.2-((t*120+k*80)%240); d.arc((hx-80+k*60,yy,hx-30+k*60,yy+80),90,270,fill=(240,240,240),width=8)
    if fx=='knock':
        if (lt%0.6)<0.3: text(img,'ก๊อก ก๊อก!',2200,1300,90,WHITE,700,8,INK)
    return img,heads
def camera(e,t,heads):
    cam=e['beat'].get('cam',('wide',)); lt=t-e['t0']; d_=max(0.01,e['t1']-e['t0']); k=lt/d_
    ground=bgs.GROUND
    if cam[0]=='wide': cw=1615-100*k; cx=1200; cy=ground-1200+(160 if e['scene']['bg']=='van_in' else 0)
    elif cam[0]=='pan': cw=1500; cx=cam[1]+(cam[2]-cam[1])*ease(k); cy=ground-1500+300*ease(k)
    elif cam[0]=='close':
        a=cam[1]; hx,hy,hr=heads.get(a,(1200,ground-900,150)); cw=900-70*k; cx=hx; cy=hy+cw*16/9*0.12
    elif cam[0]=='two':
        xs=[heads[a][0] for a in cam[1:] if a in heads] or [1200]; hy=min([heads[a][1] for a in cam[1:] if a in heads] or [ground-900])
        cw=max(1200,abs(max(xs)-min(xs))+700)-60*k; cx=(max(xs)+min(xs))/2; cy=hy+cw*16/9*0.22
    elif cam[0]=='med':
        a=cam[1]; hx,hy,hr=heads.get(a,(1200,ground-900,150)); cw=1250-60*k; cx=hx; cy=hy+cw*16/9*0.22
    elif cam[0]=='ecu':
        a=cam[1]; hx,hy,hr=heads.get(a,(1200,ground-900,150)); cw=hr*3.2-hr*0.2*k; cx=hx; cy=hy+cw*0.05
    elif cam[0]=='ots':
        A,Bn=cam[1],cam[2]; bx,by,br=heads.get(Bn,(1200,ground-900,150)); ax=heads.get(A,(bx-400,0,0))[0]
        cw=1000-50*k; cx=bx+(ax-bx)*0.3 if A!=Bn else bx; cy=by+cw*16/9*0.15
    elif cam[0]=='insert':
        a=cam[1]; hx,hy,hr=heads.get(a,(1200,ground-900,150)); cw=650; cx=hx; cy=hy+hr*2.2
        if e['beat'].get('fx')=='photo': cx,cy,cw=1525,1250,520
    elif cam[0]=='at':
        cx,cy,cw=cam[1],cam[2],cam[3]*(1-0.06*k)
        if len(cam)>4: cx+= (cam[4]-cam[1])*ease(k)
    elif cam[0]=='track':
        a=cam[1]; hx=heads.get(a,(1200,0,0))[0]; cw=1500; cx=hx+200; cy=ground-1050
    cw=min(max(cw,360),1615); ch=cw*16/9; cx=min(max(cx,cw/2),2400-cw/2); cy=min(max(cy,ch/2),2880-ch/2)
    return cx,cy,cw,ch
def timg(tx,z,col,stroke,w=800):
    rs=runs(tx); wd=sum(fnt(k,w if k!='latin' else max(w,700),z).getlength(q) for k,q in rs)+stroke*2+20; hh=int(z*1.9)+stroke*2
    im=Image.new('RGBA',(int(wd),hh),(0,0,0,0)); d=ImageDraw.Draw(im); x=10+stroke; base=int(z*1.25)+stroke
    for k,q in rs: f=fnt(k,w if k!='latin' else max(w,700),z); d.text((x,base),q,font=f,fill=col,anchor='ls',stroke_width=stroke,stroke_fill=(20,16,14)); x+=f.getlength(q)
    bb=im.getbbox(); return im.crop((0,max(0,bb[1]-6),im.width,min(im.height,bb[3]+6))) if bb else im
def put(fr,im,cx,cy,sc=1.0,alpha=1.0):
    if sc<=0.02 or alpha<=0: return
    im2=im.resize((max(1,int(im.width*sc)),max(1,int(im.height*sc))),Image.LANCZOS) if sc!=1 else im.copy()
    if alpha<1: im2.putalpha(im2.split()[3].point(lambda v:int(v*alpha)))
    fr.alpha_composite(im2,(int(cx-im2.width/2),int(cy-im2.height/2)))
from pythainlp.tokenize import word_tokenize
def _w(x,z): return tw(x,z,800) if x.strip() else 0
def wrap(tx,z,maxw):
    tk=[q for q in word_tokenize(tx,engine='newmm',keep_whitespace=True) if q]
    # ไม่ให้ "ๆ" หรือเครื่องหมายขึ้นบรรทัดใหม่เดี่ยว ๆ
    m=[]
    for q in tk:
        if m and (q.strip() in('ๆ','!','?','...','..','.',',') or q==' ' or m[-1].endswith(':')): m[-1]+=q
        else: m.append(q)
    if _w(''.join(m),z)<=maxw: return [''.join(m).strip()]
    best=None
    for i in range(1,len(m)):
        a=''.join(m[:i]).strip(); b=''.join(m[i:]).strip(); w_=max(_w(a,z),_w(b,z))
        if best is None or w_<best[0]: best=(w_,[a,b])
    if best and best[0]<=maxw: return best[1]
    lines=['']
    for q in m:
        c=lines[-1]+q
        if _w(c,z)>maxw and lines[-1].strip(): lines.append(q.lstrip())
        else: lines[-1]=c
    return [l.strip() for l in lines]
_SUB={}
import re as _re
def chunks_of(e):
    txt=e['beat']['say'][1]; out=[]
    for p in txt.split('|'):
        p=p.strip()
        if not p or p.startswith('~'): continue
        p=_re.sub(r'^\{-?\d+,-?\d+\}','',p).strip()
        if p: out.append(p)
    return out
def subtitle(fr,e,t,y=1500):
    b=e['beat']
    if 'say' not in b: return
    lt=t-e['t0']; vd=VO[e['key']]['dur']
    if lt>vd+0.35: return
    ch=chunks_of(e); L=[len(c)+4 for c in ch]; tot=sum(L); acc=0; cur=ch[-1]
    for c,l in zip(ch,L):
        acc+=l
        if lt<vd*acc/tot: cur=c; break
    key=(e['key'],cur,y)
    if key not in _SUB:
        z=76; ls=wrap(cur,z,W-110)
        while len(ls)>2 or max(_w(l,z) for l in ls)>W-110: z-=4; ls=wrap(cur,z,W-110)
        _SUB[key]=[timg(l,z,(255,255,255),10) for l in ls]
    ims=_SUB[key]; hh=ims[0].height+4; y0=y-(len(ims)-1)*hh/2
    for k,im in enumerate(ims): put(fr,im,W/2,y0+k*hh,1.0,1.0)
_LOGO=None
_BADGE={}
def badge(fr,tx,k):
    if tx not in _BADGE:
        ti=timg(tx,46,(255,255,255),4,800); bw_=ti.width+50; b=Image.new('RGBA',(bw_,ti.height+40),(0,0,0,0)); d=ImageDraw.Draw(b)
        d.rounded_rectangle((3,3,bw_-3,b.height-3),24,fill=(244,150,38),outline=(20,16,14),width=6); b.alpha_composite(ti,(25,20)); _BADGE[tx]=b
    b=_BADGE[tx]; put(fr,b,36+b.width/2,150+b.height/2,k)
def overlays(fr,e,t):
    global _LOGO
    b=e['beat']; lt=t-e['t0']
    if b.get('cap'):
        k=back_((lt-0.1)/0.35)*(1-ease((lt-(e['t1']-e['t0']-0.3))/0.3)); badge(fr,b['cap'],k)
    if b.get('title'):
        ls=b['title'].split('|'); a=ease(lt/0.4)
        for k,l in enumerate(ls): put(fr,timg(l,120,YEL if k==len(ls)-1 else WHITE,12),W/2,620+k*150-(len(ls)-1)*75,back_(lt/0.4),a)
    if _LOGO is None:
        _LOGO=Image.open('/home/user/jiho-Checkin/vdo-by-marn-work/business/logo.jpg').convert('RGBA').resize((130,130),Image.LANCZOS); m=Image.new('L',(130,130),0); ImageDraw.Draw(m).ellipse((0,0,129,129),fill=255); _LOGO.putalpha(m)
    fr.alpha_composite(_LOGO,(W-130-34,H-130-90))
    put(fr,timg('ภาพประกอบและเสียงพากย์สร้างด้วย AI',28,(255,255,255),3,500),W/2,1880)
def card(t,e):
    lt=t-e['t0']; fr=Image.new('RGBA',(W,H),(14,18,40,255)); ls=e['beat']['card'].split('|')
    for k,l in enumerate(ls): text(fr,l,W/2,880+k*130,80 if k==0 else 110,WHITE if k==0 else YEL,700,8,INK,int(255*ease((lt-k*0.4)/0.5)))
    return fr
def phone_ui(fr,e,t):
    L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
    d.rectangle((0,0,W,230),fill=(0,0,0,90)); d.rectangle((0,H-330,W,H),fill=(0,0,0,70)); fr.alpha_composite(L)
    sec=int(t-e['t0'])+37; text(fr,'แม่บัว · น้องภูมิ',W/2,105,46,WHITE,700); text(fr,'วิดีโอคอล  %02d:%02d'%(sec//60+2,sec%60),W/2,165,32,(220,220,220),400)
    L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
    for x,c in [(W/2-230,(70,70,74)),(W/2,(225,50,50)),(W/2+230,(70,70,74))]: d.ellipse((x-62,H-262,x+62,H-138),fill=c+(230,))
    fr.alpha_composite(L)
def chat_ui(fr,e,t):
    msgs=e['beat']['chat']; lt=t-e['t0']; d0=max(0.01,e['t1']-e['t0']); n=sum(1 for k in range(len(msgs)) if lt>=0.3+k*(d0-0.6)/max(1,len(msgs)))
    L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L); top=330
    hdr=e['beat'].get('chat_to','โต้ง'); outg='chat_to' in e['beat']
    d.rounded_rectangle((70,top,W-70,top+120),40,fill=(20,22,28,215) if not outg else NAVY+(235,)); fr.alpha_composite(L); text(fr,hdr,W/2,top+60,44,WHITE,700)
    y=top+170
    if outg:
        for k in range(n):
            m=msgs[k]; w_=min(W-220,tw(m,44)+80); L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
            d.rounded_rectangle((W-90-w_,y,W-90,y+100),40,fill=(40,120,230,240)); fr.alpha_composite(L); text(fr,m,W-90-w_/2,y+50,44,WHITE,400); y+=125
        return
    for k in range(n):
        m=msgs[k]; w_=min(W-220,tw(m,44)+80); L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
        d.rounded_rectangle((90,y,90+w_,y+100),40,fill=(245,245,245,235)); fr.alpha_composite(L); text(fr,m,90+w_/2,y+50,44,(25,25,30),400); y+=125
def card2(t,e):
    lt=t-e['t0']; fr=Image.new('RGBA',(W,H),(10,10,14,255)); ls=e['beat']['card'].split('|'); out=min(1,(e['t1']-t)/0.5)
    for k,l in enumerate(ls):
        a=int(255*ease((lt-0.2-k*0.5)/0.7)*out)
        text(fr,l,W/2,880+k*140-(len(ls)-1)*70,(96 if len(l)<16 else 78) if k==0 else 54,(240,236,228) if k==0 else (220,180,110),700 if k==0 else 400,0,INK,a)
    text(fr,'ภาพประกอบและเสียงพากย์สร้างด้วย AI',W/2,1880,28,(200,200,200),400,3,INK)
    return fr
FREEZE={}
ENDF=[]
def frame(t):
    e=next(x for x in TL if x['t0']<=t<x['t1'])
    b=e['beat']
    if b.get('card'): return card2(t,e)
    if b.get('endcard'):
        i=min(len(ENDF)-1,int((t-e['t0'])*24)); fr=Image.frombytes('RGB',(W,H),ENDF[i]).convert('RGBA')
        text(fr,'ภาพประกอบและเสียงพากย์สร้างด้วย AI',W/2,1880,28,(90,90,90),400); return fr
    if e['scene'].get('split'): return split_frame(e,t)
    if b.get('endcard2'): return endcard2(t,e)
    tt=t
    if b.get('freeze'):
        prev=TL[TL.index(e)-1]; tt=prev['t1']-0.05; e2=prev
    else: e2=e
    if e['scene'].get('montage'): e2=montage_view(e,t)
    img,heads=draw_world(e2,tt)
    cx,cy,cw,ch=camera(e2 if not b.get('freeze') else e2,tt,heads)
    if b.get('freeze'): cw*=0.85; ch=cw*16/9
    lt_=t-e['t0']
    if b.get('snap'):   # ซูมกระแทก + เด้ง
        sn=0.2*(1-math.exp(-lt_*14))*(1+0.25*math.exp(-lt_*6)*math.cos(lt_*25)); cw/=1+sn; ch=cw*16/9
    if b.get('pop'):
        sk=max(0,1-lt_/0.35)*cw*0.012; cx+=math.sin(t*80)*sk; cy+=math.cos(t*67)*sk
    if e2['beat'].get('fx')=='bump' and lt_<0.5: cy+=math.sin(lt_*60)*cw*0.03*(1-lt_/0.5)
    cx=min(max(cx,cw/2),2400-cw/2); cy=min(max(cy,ch/2),2880-ch/2)
    fr=img.crop((int(cx-cw/2),int(cy-ch/2),int(cx+cw/2),int(cy+ch/2))).resize((W,H),Image.BILINEAR)
    k=(t-e['t0'])/max(0.01,e['t1']-e['t0'])
    a=np.asarray(fr.convert('RGB')).astype(np.float32); a=grade_arr(a,e2['tod'],e2['tod_to'],k,e2['scene']['bg'])*(0.5+0.5*vignette())*np.array([1.03,1.0,0.95],np.float32)*paper()
    if b.get('freeze'): a=a*0.75+np.array([30,20,0],np.float32)
    # quick fade-in at scene start
    if t>0.5 and e['bi']==0 and not e['scene'].get('cut') and t-e['t0']<0.4: a*= (t-e['t0'])/0.4
    fr=Image.fromarray(a.clip(0,255).astype('uint8')).convert('RGBA')
    if e['scene'].get('phone'): phone_ui(fr,e,t)
    if b.get('chat'): chat_ui(fr,e,t)
    if e['scene'].get('dream'):
        L=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(L).rectangle((0,0,W,H),outline=(255,255,255,200),width=90); fr.alpha_composite(L.filter(ImageFilter.GaussianBlur(60)))
    if e['scene'].get('flashback'):
        L=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(L).rectangle((0,0,W,H),outline=(40,25,10,230),width=70); fr.alpha_composite(L.filter(ImageFilter.GaussianBlur(50)))
    fx_screen(fr,e2,t)
    if b.get('over'): over_(fr,e,t)
    if b.get('phonevid'): phone_vid(fr,e,t)
    if b.get('notif'): notif(fr,e,t)
    if not b.get('freeze'): subtitle(fr,e,t)
    if b.get('pop'): pop_word(fr,e,t)
    overlays(fr,e,t)
    return fr
_PV=None
def phone_vid(fr,e,t):
    global _PV
    if _PV is None: _PV=bgs.BUILD['greenhouse']('morning').crop((300,700,2100,2600)).resize((520,550),Image.LANCZOS)
    lt=t-e['t0']; k=back_(lt/0.4); L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
    x0,y0=W/2-300,560+(1-k)*900; d.rounded_rectangle((x0,y0,x0+600,y0+1000),60,fill=(25,25,30),outline=INK,width=8)
    L.alpha_composite(_PV,(int(x0+40),int(y0+120))); d.rectangle((x0+40,y0+680,x0+560,y0+920),fill=(250,250,250))
    d.ellipse((x0+260,y0+340,x0+340,y0+420),fill=(255,255,255,170)); d.polygon([(x0+288,y0+356),(x0+288,y0+404),(x0+325,y0+380)],fill=(40,40,40))
    fr.alpha_composite(L); text(fr,'ชีวิตทำงานที่เกาหลี',x0+300,y0+740,36,(20,20,20),700); text(fr,'❤ 12K   💬 980',x0+300,y0+830,30,(120,120,120),400) if False else text(fr,'ยอดวิว 2.3 แสน',x0+300,y0+830,30,(120,120,120),400)
    for q in range(3): yy=y0+600-((t*110+q*60)%230); dd=ImageDraw.Draw(fr); dd.arc((x0+200+q*70,yy-40,x0+240+q*70,yy+40),90,270,fill=(255,255,255),width=6)
def notif(fr,e,t):
    lt=t-e['t0']; k=back_(lt/0.4); y=120-(1-k)*300; L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
    d.rounded_rectangle((60,y,W-60,y+190),40,fill=(250,250,252,245),outline=INK,width=4); d.rounded_rectangle((95,y+40,205,y+150),26,fill=(205,160,105)); fr.alpha_composite(L)
    text(fr,'แจ้งเตือน',W/2+40,y+60,34,(110,110,115),500); text(fr,e['beat']['notif'],W/2+60,y+125,44,(20,20,24),700)
_POP={}
def pop_word(fr,e,t):
    lt=t-e['t0']; d0=e['t1']-e['t0']; k=back_((lt-0.1)/0.3); a=1-ease((lt-(d0-0.25))/0.25)
    if k<=0.02 or a<=0: return
    tx=e['beat']['pop']
    if tx not in _POP: _POP[tx]=timg(tx,140 if len(tx)<9 else 112,(255,214,40),12,900)
    im=_POP[tx]; sc=min(1,(W-80)/im.width)
    put(fr,im,W/2+math.sin(e['t0']*7)*120,470,k*sc,a)
def split_frame(e,t):
    sp=e['scene']['split']; out=Image.new('RGBA',(W,H),(255,255,255,255)); lt=t-e['t0']; k=lt/max(0.01,e['t1']-e['t0'])
    for i,(bgn,tod,acts,focus,label) in enumerate(sp):
        es=dict(e); es['_src']=e; es['scene']=dict(e['scene'],bg=bgn); es['tod']=tod; es['tod_to']=None
        es['st']={a:(v if a in acts else dict(v,vis=False)) for a,v in e['st'].items()}
        img,heads=draw_world(es,t); hx,hy,hr=heads.get(focus,(1200,1500,150))
        cw=1250-60*k; ch=cw*954/1080; cx=min(max(hx,cw/2),2400-cw/2); cy=min(max(hy+ch*0.22,ch/2),2880-ch/2)
        fr=img.crop((int(cx-cw/2),int(cy-ch/2),int(cx+cw/2),int(cy+ch/2))).resize((W,954),Image.BILINEAR)
        a=np.asarray(fr.convert('RGB')).astype(np.float32); a=grade_arr(a,tod,None,k,bgn)
        out.paste(Image.fromarray(a.clip(0,255).astype('uint8')),(0,i*966))
        L=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(L).rounded_rectangle((40,i*966+40,40+tw(label,40)+70,i*966+120),40,fill=NAVY+(230,)); out.alpha_composite(L); text(out,label,40+(tw(label,40)+70)/2,i*966+80,40,WHITE,700)
    subtitle(out,e,t); overlays(out,e,t); return out
# ================= EP.3: มอนทาจ / เอฟเฟกต์จอ / ภาพซ้อน =================
SCSTART={}
for _e_ in TL: SCSTART.setdefault(_e_['si'],_e_['t0'])
def montage_view(e,t):
    sc=e['scene']; mt=sc.get('mt',1.0); ms=sc['montage']; t0=SCSTART[e['si']]; i=int((t-t0)/mt)%len(ms)
    bgn,tod,st,cam,fx=ms[i]; es=dict(e); es['_src']=e; es['scene']=dict(sc,bg=bgn,montage=None,box=sc.get('box') if bgn=='room' else None)
    es['tod']=tod; es['tod_to']=None; es['moves']={}; es['t0']=t0+int((t-t0)/mt)*mt; es['t1']=es['t0']+mt
    es['st']={a:(dict(v,**st[a],vis=True) if a in st else dict(v,vis=False)) for a,v in e['st'].items()}
    bb=dict(e['beat'],cam=cam,fx=fx); bb.pop('say',None); es['beat']=bb; return es
def money_pile(d,cx,cy,k):
    for j in range(4):
        for i in range(5-j):
            x=cx-260+i*110+j*55; y=cy+120-j*70; d.rectangle((x,y,x+100,y+60),fill=(120,190,110),outline=INK,width=5); d.ellipse((x+35,y+15,x+65,y+45),outline=(60,120,60),width=4)
    d.polygon([(cx+150,cy-40),(cx+330,cy-40),(cx+330,cy+80),(cx+150,cy+80)],fill=(250,246,236),outline=INK); d.polygon([(cx+130,cy-40),(cx+240,cy-130),(cx+350,cy-40)],fill=(200,70,60),outline=INK)
_NOTE=None
def note_img():
    global _NOTE
    if _NOTE is None:
        n=Image.new('RGBA',(170,86),(0,0,0,0)); d=ImageDraw.Draw(n); d.rounded_rectangle((2,2,167,83),10,fill=(150,205,140),outline=INK,width=5)
        d.ellipse((60,18,110,68),outline=(70,130,70),width=5); d.rectangle((14,14,40,72),fill=(120,180,110)); d.rectangle((130,14,156,72),fill=(120,180,110)); _NOTE=n
    return _NOTE
def fx_screen(fr,e,t):
    fx=e['beat'].get('fx'); lt=t-e['t0']; d_=max(0.01,e['t1']-e['t0'])
    if fx=='bills':
        rr=random.Random(7)
        for q in range(22):
            x0=rr.uniform(-100,W+100); sp=rr.uniform(260,520); y=-150+((t*sp+rr.uniform(0,H)))%(H+300); x=x0+math.sin(t*2+q)*80
            im=note_img().rotate((t*rr.uniform(60,200)+q*40)%360,expand=True,resample=Image.BICUBIC); sc=rr.uniform(0.6,1.2)
            im=im.resize((int(im.width*sc),int(im.height*sc))); fr.alpha_composite(im,(int(x-im.width/2),int(y-im.height/2)))
    if fx=='shatter':
        L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L); k=min(1,lt/0.25); rr=random.Random(3)
        for q in range(14):
            a=rr.uniform(0,math.tau); r1=rr.uniform(500,1300)*k; pts=[(W/2,H*0.45)]
            for j in range(1,5): pts.append((W/2+math.cos(a+rr.uniform(-0.2,0.2))*r1*j/4,H*0.45+math.sin(a+rr.uniform(-0.2,0.2))*r1*j/4))
            d.line(pts,fill=(255,255,255,240),width=7)
        if lt>0.45:
            g=min(1,(lt-0.45)/0.6); d.rectangle((0,0,W,H),fill=(10,10,14,int(230*g)))
        fr.alpha_composite(L)
    if fx=='vanish':
        k=min(1,lt/d_); a=np.asarray(fr.convert('RGB'),np.float32); gy=a.mean(2,keepdims=True); a=a*(1-k)+gy*k*0.55
        fr.paste(Image.fromarray(a.clip(0,255).astype('uint8')).convert('RGBA'))
        d=ImageDraw.Draw(fr); rr=random.Random(5)
        for q in range(60): x=rr.uniform(0,W); y=H-((t*rr.uniform(200,500)+rr.uniform(0,H))%H); d.ellipse((x-6,y-6,x+6,y+6),fill=(255,235,160,int(200*(1-k))))
    if fx=='rain':
        L=Image.new('RGBA',(W,H),(40,60,110,60)); d=ImageDraw.Draw(L); rr=random.Random(2)
        for q in range(160): x=(rr.uniform(0,W)+t*300)%W; y=(rr.uniform(0,H)+t*2400)%H; d.line((x,y,x-30,y+90),fill=(220,230,255,170),width=4)
        fr.alpha_composite(L)
    if fx=='sun':
        L=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(L).ellipse((W-500,-400,W+300,400),fill=(255,230,120,200)); fr.alpha_composite(L.filter(ImageFilter.GaussianBlur(90)))
        L=Image.new('RGBA',(W,H),(255,180,60,40)); fr.alpha_composite(L)
    if fx=='clockspin':
        L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L); cx,cy,r=W-190,330,130
        d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(255,255,255,240),outline=INK,width=10)
        for h_ in range(12): a=h_/12*math.tau; d.line((cx+math.cos(a)*r*0.8,cy+math.sin(a)*r*0.8,cx+math.cos(a)*r*0.92,cy+math.sin(a)*r*0.92),fill=INK,width=6)
        a=t*14; d.line((cx,cy,cx+math.cos(a)*r*0.75,cy+math.sin(a)*r*0.75),fill=INK,width=8); a=t*1.2; d.line((cx,cy,cx+math.cos(a)*r*0.5,cy+math.sin(a)*r*0.5),fill=INK,width=12)
        fr.alpha_composite(L)
    if fx=='tally':
        L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L); x0,y0=W/2-330,300
        d.rectangle((x0,y0,x0+660,y0+520),fill=(250,248,240,250),outline=INK,width=10); d.rectangle((x0,y0,x0+660,y0+100),fill=(200,40,40,255),outline=INK,width=10)
        n=int(8+lt*14)
        for q in range(n):
            g_,j=divmod(q,5); gx=x0+60+(g_%5)*115; gy=y0+150+(g_//5)*170
            if j<4: d.line((gx+j*22,gy,gx+j*22,gy+120),fill=(30,30,40),width=9)
            else: d.line((gx-10,gy+100,gx+80,gy+20),fill=(200,30,30),width=9)
        fr.alpha_composite(L)
def card_box(w,h,fill=(255,255,255,250)):
    L=Image.new('RGBA',(w,h),(0,0,0,0)); ImageDraw.Draw(L).rounded_rectangle((3,3,w-3,h-3),46,fill=fill,outline=INK,width=8); return L
def phone_box(w=640,h=1060):
    L=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(L); d.rounded_rectangle((3,3,w-3,h-3),70,fill=(24,24,30,255),outline=INK,width=8); d.rounded_rectangle((34,90,w-34,h-60),40,fill=(245,247,250,255)); return L,d
def over_(fr,e,t):
    o=e['beat']['over']; lt=t-e['t0']; d_=max(0.01,e['t1']-e['t0']); kin=back_(lt/0.35)
    if o=='bignum':
        im=timg('1,000,000',150,(255,214,40),14,900); im2=timg('KRW',90,(255,255,255),10,900)
        put(fr,im,W/2,640,kin*min(1,(W-60)/im.width)); put(fr,im2,W/2,800,kin)
        d=ImageDraw.Draw(fr)
        for q in range(10):
            a=q/10*math.tau+t*1.5; r=420+40*math.sin(t*6+q); x=W/2+math.cos(a)*r; y=700+math.sin(a)*r*0.5; z=18+10*math.sin(t*9+q)
            d.polygon([(x,y-z),(x+z*0.3,y-z*0.3),(x+z,y),(x+z*0.3,y+z*0.3),(x,y+z),(x-z*0.3,y+z*0.3),(x-z,y),(x-z*0.3,y-z*0.3)],fill=(255,240,150))
    if o=='calc':
        L,d=phone_box(); y=260
        Lt=timg('1,000,000 KRW',64,(30,30,40),0,700); L.alpha_composite(Lt,(L.width-60-Lt.width,y))
        q='฿ ' + ''.join('?' if (int(t*8)+i)%3 else '?' for i in range(4))
        Lq=timg('= ฿ ???',96,(200,30,30),0,900); L.alpha_composite(Lq,(L.width-60-Lq.width,y+120))
        for r_ in range(4):
            for c_ in range(4): x=70+c_*130; yy=560+r_*110; d.rounded_rectangle((x,yy,x+110,yy+90),24,fill=(225,228,235) if c_<3 else (250,160,40))
        put(fr,L,W/2+math.sin(t*30)*4*(lt>0.6),820+(1-kin)*900,1.0)
    if o=='ledger':
        L=card_box(820,1000,(252,250,240,250)); d=ImageDraw.Draw(L)
        for q in range(10): d.line((40,180+q*80,780,180+q*80),fill=(170,190,220),width=3)
        L.alpha_composite(timg('รายจ่ายที่รออยู่',60,(30,40,80),0,800),(60,50))
        items=['ค่าที่พัก','ค่าอาหาร','ค่าเดินทาง','ค่าใช้จ่ายส่วนตัว','เงินส่งให้ครอบครัว','เงินเก็บ']
        n=min(len(items),int(lt/ (d_*0.85/len(items)))+1)
        for q in range(n):
            col=(200,30,30) if q<4 else (30,120,60); L.alpha_composite(timg('• '.replace('•','-')+items[q],52,col,0,700),(70,175+q*92))
        put(fr,L,W/2,640,kin)
        # กองเงินค่อย ๆ ลดลง
        dd=ImageDraw.Draw(fr); m=max(1,10-int(lt/d_*9))
        for j in range(m): x=W/2-90; y=1260-j*26; dd.rectangle((x,y,x+180,y+40),fill=(150,205,140),outline=INK,width=5)
    if o=='transfer':
        L,d=phone_box(); L.alpha_composite(timg('ส่งเงินกลับบ้าน',58,(30,40,80),0,800),(70,140))
        k=min(1,lt/1.1); d.rounded_rectangle((70,420,570,470),25,fill=(220,224,232)); d.rounded_rectangle((70,420,70+500*k,470),25,fill=(40,160,90))
        if k>=1:
            d.ellipse((220,560,420,760),fill=(40,160,90)); d.line((265,660,310,705,380,615),fill=(255,255,255),width=22,joint='curve')
            L.alpha_composite(timg('สำเร็จ',64,(40,160,90),0,800),(240,790))
        else: L.alpha_composite(timg('กำลังดำเนินการ...',44,(110,110,120),0,500),(140,520))
        put(fr,L,W/2,900+(1-kin)*900,1.0)
    if o=='letter':
        L=card_box(900,1040,(250,246,232,252)); d=ImageDraw.Draw(L)
        ch=chunks_of(e); vd=VO[e['key']]['dur']; Ls=[len(c) for c in ch]; tot=sum(Ls); acc=0
        L.alpha_composite(timg('ถึง ลูกบอย',58,(40,50,110),0,600),(60,50))
        for q,c in enumerate(ch):
            if lt>=vd*acc/tot: L.alpha_composite(timg(c,48,(40,50,110),0,500),(70,170+q*110))
            acc+=Ls[q]
        L.alpha_composite(timg('จาก แม่',52,(40,50,110),0,600),(560,900))
        d.ellipse((780,890,840,950),fill=(220,40,60))
        put(fr,L,W/2,660,kin)
    if o=='wings':
        rr=random.Random(4); d=ImageDraw.Draw(fr)
        for q in range(9):
            st=q*0.12; k=max(0,lt-st); x=W/2+rr.uniform(-380,380)+math.sin(k*4+q)*60; y=1500-k*900
            if y<-100: continue
            im=note_img(); fr.alpha_composite(im,(int(x-85),int(y-43)))
            f_=math.sin(t*30+q)*30
            for s_ in(-1,1): d.ellipse((x+s_*90-50,y-60-f_*s_*0+f_*0.5,x+s_*90+50,y-10),fill=(255,255,255),outline=INK,width=5)
    if o=='alarmset':
        L,d=phone_box(560,900); L.alpha_composite(timg('นาฬิกาปลุก',50,(30,40,80),0,700),(60,130))
        Lt=timg('04:00',150,(20,20,26),0,800); L.alpha_composite(Lt,(int(280-Lt.width/2),260))
        d.rounded_rectangle((180,560,380,660),50,fill=(40,160,90)); d.ellipse((290,570,370,650),fill=(255,255,255))
        put(fr,L,W/2,820+(1-kin)*900,1.0)
_LG=None
def endcard2(t,e):
    global _LG
    if _LG is None:
        _LG=Image.open('/home/user/jiho-Checkin/vdo-by-marn-work/business/logo.jpg').convert('RGBA').resize((420,420),Image.LANCZOS); m=Image.new('L',(420,420),0); ImageDraw.Draw(m).ellipse((0,0,419,419),fill=255); _LG.putalpha(m)
    lt=t-e['t0']; fr=Image.new('RGBA',(W,H),(12,12,18,255))
    seq=[('เงินล้านวอนแรกของคุณ',(255,255,255),70,0.2,430),('ได้มายากแค่ไหน?',(255,214,40),84,0.6,540)]
    for tx,c,z,t0,y in seq: put(fr,timg(tx,z,c,6),W/2,y,back_((lt-t0)/0.4),min(1,max(0,(lt-t0)/0.3)))
    if lt>1.5:
        k=back_((lt-1.5)/0.5); L=_LG.resize((max(1,int(420*k)),max(1,int(420*k)))); fr.alpha_composite(L,(int(W/2-L.width/2),int(900-L.height/2)))
    for tx,c,z,t0,y in [('ส่งความรัก ส่งความคิดถึง',(255,255,255),56,2.2,1200),('จากไทยถึงเกาหลี',(255,255,255),56,2.4,1280),('บ้านส่งของเกาหลี',(255,214,40),80,2.8,1400)]:
        put(fr,timg(tx,z,c,5),W/2,y,1.0,min(1,max(0,(lt-t0)/0.3)))
    a=min(1,max(0,(lt-3.3)/0.3))
    if a>0:
        L=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(L).rounded_rectangle((150,1500,W-150,1600),50,fill=(27,38,79,int(255*a))); fr.alpha_composite(L)
        put(fr,timg('Facebook: บ้านส่งของเกาหลี',46,(255,255,255),0,700),W/2,1550,1.0,a)
    put(fr,timg('โปรดติดตามตอนต่อไป',52,(200,200,210),0,600),W/2,1720,1.0,min(1,max(0,(lt-4.0)/0.4)))
    put(fr,timg('ภาพประกอบและเสียงพากย์สร้างด้วย AI',28,(170,170,180),0,400),W/2,1870)
    return fr
if __name__=='__main__':
    mode=sys.argv[2]
    if mode=='stills':
        ts=[float(x) for x in sys.argv[3].split(',')]; ims=[frame(x).convert('RGB').resize((270,480)) for x in ts]
        sh=Image.new('RGB',(270*len(ims),480))
        for i,im in enumerate(ims): sh.paste(im,(i*270,0))
        sh.save(D+'stills.png'); sys.exit()
    part,nparts=int(sys.argv[3]),int(sys.argv[4])
    f0=part*N//nparts; f1=(part+1)*N//nparts
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','21','-preset','veryfast',D+f't/part{part}.mp4'],stdin=subprocess.PIPE)
    for fi in range(f0,f1):
        t=fi/FPS
        if t>=BODY: p.stdin.write(frame(BODY-0.01).convert('RGB').tobytes()); continue
        p.stdin.write(frame(t).convert('RGB').tobytes())
        if fi%240==0: print(part,fi,f1,flush=True)
    p.stdin.close(); p.wait()
