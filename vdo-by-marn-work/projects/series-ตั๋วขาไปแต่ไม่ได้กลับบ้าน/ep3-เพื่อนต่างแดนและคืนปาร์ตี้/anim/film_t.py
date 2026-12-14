# เครื่องเล่นแอนิเมชัน: อ่าน script.py → สร้างไทม์ไลน์ → เรนเดอร์เฟรม (แบ่งช่วงให้หลายโปรเซส)
import sys, os, json, math, random, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import script as S, rig, bgs, bgs2, bgs3, bgs4, bgs5, bgs6, ink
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
def _raw(si,bi,b):
    key=f'{si}_{bi}'
    if 'say' in b: return VO[key]['dur']+GAP+0.06+b.get('hold',0.8)*S.HOLD_K,'say'
    d=b.get('dur',0)
    if b.get('keep') or b.get('fix') or b.get('endcard3'): return d,'fix'
    return max(S.SILENT_MIN,d*S.SILENT_K),'sil'
FACT={}
_TGT=getattr(S,'TARGET',{})
if _TGT:
    acc={}
    for si,sc in enumerate(S.SCENES):
        g=sc.get('g')
        for bi,b in enumerate(sc['beats']):
            d,k=_raw(si,bi,b); a=acc.setdefault(g,[0,0]); a[1 if k=='sil' else 0]+=d
    for g,(fx_,sl) in acc.items():
        if g in _TGT and sl>0: FACT[g]=min(1.8,max(getattr(S,'FMIN',0.7),(_TGT[g]-fx_)/sl))
TL=[]; t=0.0
for si,sc in enumerate(S.SCENES):
    state={a:dict(x=0,vis=False,act='stand',face='neutral',facing=0,prop=None,look=0,shake=0) for a in ACTORS}
    for a,v in sc['st'].items(): state[a].update(v); state[a].setdefault('vis',True)
    for a,v in sc['st'].items():
        if 'vis' not in v: state[a]['vis']=True
    tod=sc['tod']
    for bi,b in enumerate(sc['beats']):
        key=f'{si}_{bi}'; dur,kind_=_raw(si,bi,b)
        if kind_=='sil' and sc.get('g') in FACT: dur=max(1.0,dur*FACT[sc.get('g')])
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
json.dump([dict(t0=e['t0'],t1=e['t1'],key=e['key'],say=e['beat'].get('say',[None])[0],fx=e['beat'].get('fx'),scene=e['scene']['id'],tod=e['tod'],cap=e['beat'].get('cap'),music=e['beat'].get('music'),bg=e['scene']['bg'],rain=bool(e['scene'].get('rain')),g=e['scene'].get('g'),over=e['beat'].get('over'),shock=any(v.get('face')=='shock' for v in e['beat'].get('st',{}).values())) for e in TL]+[{'body':BODY,'dur':DUR}],open(D+'timeline.json','w'),ensure_ascii=False)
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
       'afternoon':((1.05,1.0,0.92),(4,0,0)),'golden':((1.08,0.96,0.8),(10,4,0)),'sunset':((1.05,0.82,0.75),(14,0,8)),'night':((0.62,0.66,0.88),(0,0,10)),'late':((0.45,0.5,0.72),(0,0,8)),'flash':((1.0,0.88,0.7),(28,16,0)),'overcast':((0.86,0.9,0.96),(0,0,6)),'hot':((1.1,1.04,0.9),(16,8,0))}
GRADE_BG={('house_in','night'):((0.92,0.84,0.74),(8,3,0)),('party','night'):((0.86,0.84,0.92),(4,2,8)),('room','night'):((0.88,0.8,0.7),(6,2,0)),('room','late'):((0.55,0.58,0.78),(0,0,8)),('room','predawn'):((0.66,0.66,0.86),(0,0,10)),('home','night'):((0.86,0.95,0.92),(0,4,2)),('van_in','dawn'):((0.85,0.8,0.88),(6,0,6))}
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
    if state=='open_np':
        d.polygon([(x-260,g-330),(x-330,g-430),(x-40,g-430),(x,g-330)],fill=dk,outline=INK); d.polygon([(x+260,g-330),(x+330,g-430),(x+40,g-430),(x,g-330)],fill=dk,outline=INK)
        for k in range(4): xx=x-190+k*125; d.rounded_rectangle((xx-48,g-420,xx+48,g-300),14,fill=(150,50,30),outline=INK,width=4); d.rectangle((xx-52,g-440,xx+52,g-410),fill=(230,190,50),outline=INK,width=4)
    elif state=='open':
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
    if name=='factory':   # ชิ้นส่วนวิ่งบนสายพาน
        for k in range(9):
            px=(t*260+k*300)%2700-150; d.rounded_rectangle((px,1800,px+150,1880),16,fill=(160,170,184),outline=INK,width=6); d.ellipse((px+50,1815,px+100,1865),fill=(90,96,110),outline=INK,width=4)
    vv=e['beat'].get('van',sc.get('van',1))
    if name=='van_out' and vv:
        v0,v1=vv if isinstance(vv,tuple) else (-800,2200); vx=v0+lt/d_*(v1-v0); bgs.draw_van(d,vx,2400+math.sin(t*20)*4,True)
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
    if name=='cabin':
        L=Image.new('RGBA',(580,760),(140,190,240,255)); ld=ImageDraw.Draw(L); rr=random.Random(4)
        for q in range(9):
            cx_=(rr.uniform(0,1400)-t*160)%1400-300; cy_=rr.uniform(80,700); z=rr.uniform(0.6,1.3)
            for j in range(4): ld.ellipse((cx_+j*70*z-110*z,cy_-50*z-(j%2)*30*z,cx_+j*70*z+110*z,cy_+50*z),fill=(255,255,255))
        M=Image.new('L',(580,760),0); ImageDraw.Draw(M).rounded_rectangle((0,0,579,759),280,fill=255); img.paste(L,(1310,820),M); d=ImageDraw.Draw(img)
    objs=e['beat'].get('objs',sc.get('objs',[]))
    for ob in objs:
        if not ob[0].endswith('!'): draw_obj(img,d,ob,t,lt,e)
    if fx=='ambulance': draw_amb(d,-900+min(1,ease(lt/(d_*0.75)))*2100,2400,t)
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
        if moving: act=act if act in('ride','push') else ('walk' if act!='carry' else 'carry_walk'); facing=mdir
        if st.get('spin'): facing=1 if int(t*6)%2 else -1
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
            if st.get('veh')=='moto': draw_moto(d,x,ground,1.12*hsc*sc,facing or 1,t,moving)
            if act in chibi.STOOL and act!='ride' and name not in('van_in','cabin') and not sc_.get('nostool'): u_=1.12*hsc*sc; d.rounded_rectangle((x-150*u_,ground-190*u_,x+150*u_,ground-150*u_),12,fill=(60,110,190),outline=chibi.INK,width=8); [d.line((x+k*120*u_,ground-150*u_,x+k*140*u_,ground),fill=chibi.INK,width=22) for k in (-1,1)]; [d.line((x+k*120*u_,ground-150*u_,x+k*140*u_,ground),fill=(60,110,190),width=10) for k in (-1,1)]
        if act=='lie':
            L=Image.new('RGBA',(1300,1500),(0,0,0,0)); ld=ImageDraw.Draw(L); kw['act']='stand'; kw['facing']=0
            hp=chibi.draw(L,a,650,1400,1.12*hsc*sc,t,act='lie',face=st.get('face','sleepy'),mouth=mouth,blink=bl); R=L.rotate(90,expand=True,resample=Image.BICUBIC)
            ox=int(x-850); oy=int(ground-650-170)
            img.alpha_composite(R,(max(0,ox),max(0,oy))); d=ImageDraw.Draw(img)
            bc=(110,140,190) if a!='fon' else (200,130,140); d.rounded_rectangle((ox+700,oy+470,ox+1420,oy+840),110,fill=bc,outline=INK,width=6)
            for q in range(3): d.line((ox+800+q*200,oy+500,ox+780+q*200,oy+810),fill=sh_(bc),width=5)
            hx,hy,hr=hp; heads[a]=(ox+hy, oy+(1300-hx), hr)
            continue
        dn=st.get('down',0)
        if st.get('nod'): dn=max(0,math.sin(lt*6))*1.1
        heads[a]=chibi.draw(img,a,x,ground,1.12*hsc*sc,t,act=act,face=st.get('face','neutral'),mouth=mouth,blink=bl,facing=facing,prop=pr,rich=st.get('rich',False),walk=(phase*2 if moving else None),look=st.get('look',0),gest=g,speaking=kw['speaking'],sweat=st.get('sweat',0),down=dn,pocket=st.get('pocket',False)); d=ImageDraw.Draw(img)
        if st.get('veh')=='barrow': draw_barrow(d,x,ground,1.12*hsc*sc,facing or 1,t,moving)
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
    for ob in objs:
        if ob[0].endswith('!'): draw_obj(img,d,(ob[0][:-1],)+tuple(ob[1:]),t,lt,e)
    if fx=='phonedrop':
        who=e['beat'].get('who','kp'); hx,hy,hr=heads.get(who,(1200,1500,200)); k=min(1,max(0,(lt-0.3)/0.5))
        px=hx+hr*1.1+k*60; py=hy+hr*1.3+k*k*(bgs.GROUND-hy-hr*1.3-20); rig.draw_prop(d,'phone',(px,py),lambda v:v*1.8,t)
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
    if e['beat'].get('sub'): return e['beat']['sub'].split('|')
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
    if getattr(S,'NOLOGO',False): return
    if _LOGO is None:
        _LOGO=Image.open('/home/user/jiho-Checkin/vdo-by-marn-work/business/logo.jpg').convert('RGBA').resize((130,130),Image.LANCZOS); m=Image.new('L',(130,130),0); ImageDraw.Draw(m).ellipse((0,0,129,129),fill=255); _LOGO.putalpha(m)
    fr.alpha_composite(_LOGO,(W-130-34,H-130-90))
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
    return fr
FREEZE={}
ENDF=[]
def frame(t):
    e=next(x for x in TL if x['t0']<=t<x['t1'])
    b=e['beat']
    if b.get('card'): return card2(t,e)
    if b.get('endcard'):
        i=min(len(ENDF)-1,int((t-e['t0'])*24)); fr=Image.frombytes('RGB',(W,H),ENDF[i]).convert('RGBA')
        return fr
    if e['scene'].get('split'): return split_frame(e,t)
    if b.get('endcard2'): return endcard2(t,e)
    if b.get('endcard3'): return endcard3(t,e)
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
    a=look_(a,b.get('look',e['scene'].get('look')))
    fx_=b.get('fx'); lt0=t-e['t0']; dd=max(0.01,e['t1']-e['t0'])
    if fx_=='lightning':
        for q0 in (0.15,0.55):
            if 0<lt0-q0*dd<0.5: a=a+(255-a)*0.28*(1-(lt0-q0*dd)/0.5)
    if fx_=='lightoff': a*=1-0.65*ease((lt0-dd*0.45)/0.25)
    if fx_=='blackout': a*=1-ease(lt0/dd*1.15)
    if fx_=='fadeout': a*=1-0.92*ease((lt0-dd*0.25)/(dd*0.75))
    if fx_=='siren':
        ph=int(t*4)%2; a=a*0.85+np.array([70,0,10] if ph else [0,10,80],np.float32)*0.6
    # quick fade-in at scene start
    if t>0.5 and e['bi']==0 and not e['scene'].get('cut') and t-e['t0']<0.4: a*= (t-e['t0'])/0.4
    fr=Image.fromarray(a.clip(0,255).astype('uint8')).convert('RGBA')
    if e['scene'].get('rain'): rain_(fr,t)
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
    if b.get('label'): label_(fr,e,t)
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
    if e['beat'].get('over'): over_(out,e,t)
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
def over_ep2(fr,e,t,o):
    lt=t-e['t0']; d_=max(0.01,e['t1']-e['t0']); kin=back_(lt/0.35)
    if o=='vcall':   # วิดีโอคอล: หน้าคนปลายสายเต็มจอ + กล้องตัวเองมุมขวาบน
        who=e['beat'].get('vc','kp'); me=e['beat'].get('me','yod'); bgc=e['beat'].get('vbg',(250,232,206))
        L,d=phone_box(); d.rectangle((34,90,606,1000),fill=bgc)
        heads_photo(d,34,260,572,740,[(who,e['beat'].get('vface','happy'))])
        d.rounded_rectangle((410,120,590,360),22,fill=(200,214,230),outline=(255,255,255),width=5); heads_photo(d,410,160,180,200,[(me,e['beat'].get('mface','happy'))])
        L.alpha_composite(timg('วิดีโอคอล',36,(40,40,50),0,600),(70,120)); d.ellipse((70,175,92,197),fill=(60,190,90))
        for x_,c in ((210,(220,50,50)),(430,(80,80,90))): d.ellipse((x_-50,880,x_+50,980),fill=c)
        put(fr,L,W/2,880+(1-kin)*900,1.0)
    if o=='famselfie':   # รูปหมู่ที่สนามบิน
        L,d=phone_box(); d.rectangle((34,90,606,1000),fill=(214,226,238)); d.rectangle((34,90,606,420),fill=(180,206,232))
        for q in range(4): d.rectangle((60+q*140,130,170+q*140,380),outline=(140,160,180),width=4)
        heads_photo(d,34,360,572,560,[('sp','happy'),('kp','soft'),('yod','happy'),('bk','happy')])
        a2=min(1,max(0,(lt-0.5)/0.15)); 
        if 0<a2<1: d.rectangle((34,90,606,1000),fill=(255,255,255))
        put(fr,L,W/2,880+(1-kin)*900,1.0)
    if o=='wrist':   # โคลสอัพ: แม่ผูกด้ายสายสิญจน์ที่ข้อมือยอด
        L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L); k=min(1,lt/max(0.5,d_*0.7)); a_=min(1,lt/0.3)
        d.rounded_rectangle((60,560,W-60,1360),60,fill=(236,214,186,int(250*a_)),outline=INK,width=10)
        d.rounded_rectangle((60,560,W-60,1360),60,outline=INK,width=10)
        d.rounded_rectangle((20,820,560,1100),120,fill=(46,84,150),outline=INK,width=10)                       # แขนเสื้อยอด
        d.rounded_rectangle((500,850,900,1070),100,fill=(140,92,62),outline=INK,width=10)                     # ข้อมือ
        d.ellipse((820,800,1060,1120),fill=(140,92,62),outline=INK,width=10)                                   # มือยอด
        for q in range(5):
            if k>q/5: d.arc((620+q*16,830,700+q*16,1090),255,465,fill=(252,252,246),width=9)               # ด้ายขาว
        hy=math.sin(t*7)*14
        d.ellipse((560,600+hy,780,800+hy),fill=(184,134,96),outline=INK,width=9)                              # มือแม่ (บน)
        d.ellipse((600,1100-hy,800,1290-hy),fill=(184,134,96),outline=INK,width=9)                            # มือแม่ (ล่าง)
        d.line((680,790+hy,665,860),fill=(252,252,246),width=7); d.line((700,1110-hy,690,1060),fill=(252,252,246),width=7)
        fr.alpha_composite(L)
    if o=='alarm4':
        L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L); r=300*kin
        if r>5: clock_face(d,W/2,820,r,4,0,(250,246,230))
        fr.alpha_composite(L); put(fr,timg('ตั้งปลุก 04:00',78,(255,255,255),10,800),W/2,1240,kin)
    if o=='ticket':   # ตั๋วเครื่องบิน (ไม่อ้างอิงสายการบินจริง)
        L=Image.new('RGBA',(900,440),(0,0,0,0)); d=ImageDraw.Draw(L); d.rounded_rectangle((4,4,896,436),40,fill=(250,250,246),outline=INK,width=8)
        d.rectangle((4,4,896,110),fill=(40,90,170)); L.alpha_composite(timg('บัตรโดยสาร',50,(255,255,255),0,700),(50,28))
        L.alpha_composite(timg('กรุงเทพฯ - เกาหลีใต้',58,(30,30,40),0,800),(50,170)); L.alpha_composite(timg('ผู้โดยสาร: ยอด',44,(90,90,100),0,600),(50,290))
        d.line((690,120,690,420),fill=(180,180,190),width=4)
        put(fr,L,W/2,900+(1-kin)*600,1.0)
def party_photo(w=572,h=660):   # รูปหมู่งานเลี้ยงตอนที่ 3 (Asset สำคัญสำหรับตอนที่ 7) ยอดอยู่ตรงกลาง
    L=Image.new('RGBA',(w,h),(34,30,58,255)); d=ImageDraw.Draw(L)
    for q in range(14):
        x=20+q*(w-40)/13; y=60+14*math.sin(q*0.9); d.line((x-20,y-8,x+20,y+8),fill=(90,80,70),width=3); d.ellipse((x-10,y,x+10,y+20),fill=[(250,200,80),(250,120,120),(140,210,250),(170,240,140)][q%4])
    d.rectangle((0,int(h*0.62),w,h),fill=(70,56,48))
    def one(who,face,cx,cy,r):
        d.rounded_rectangle((cx-r*0.9,cy+r*0.8,cx+r*0.9,h),int(r*0.4),fill=chibi.LOOK[who]['top'],outline=INK,width=4); chibi.head_(d,cx,cy,r,1,who,face,0,False,0,0)
    r=w*0.15; one('duean','happy',w*0.38,h*0.36,r*0.9); one('jack','laugh',w*0.2,h*0.5,r); one('dech','happy',w*0.8,h*0.5,r); one('yod','happy',w*0.5,h*0.54,r*1.08)   # ยอดอยู่ตรงกลางแถวหน้า
    for k,c in ((0.18,(240,240,236)),(0.82,(240,240,236))): pass
    return L
def over_ep3(fr,e,t,o):
    lt=t-e['t0']; d_=max(0.01,e['t1']-e['t0']); kin=back_(lt/0.35)
    if o=='ring4':    # นาฬิกาปลุกตีสี่สั่นดัง
        L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L); r=260*kin; sh=math.sin(t*55)*10 if lt<2.2 else 0
        if r>5:
            for s_ in(-1,1): d.ellipse((W/2+s_*r*0.62-r*0.28+sh,760-r*1.08,W/2+s_*r*0.62+r*0.28+sh,760-r*0.55),fill=(220,60,60),outline=INK,width=8)
            clock_face(d,W/2+sh,760,r,4,0,(250,246,230))
            if lt<2.2:
                for k in range(3): d.arc((W/2-r-60-k*40,760-r-60-k*40,W/2+r+60+k*40,760+r+60+k*40),300,340,fill=WHITE,width=8); d.arc((W/2-r-60-k*40,760-r-60-k*40,W/2+r+60+k*40,760+r+60+k*40),200,240,fill=WHITE,width=8)
        fr.alpha_composite(L)
    if o=='kwords':   # พี่เดือนสอนศัพท์งานสวน
        L=card_box(920,1000,(252,250,240,252)); d=ImageDraw.Draw(L)
        for y in range(160,960,90): d.line((40,y,880,y),fill=(170,200,230),width=3)
        L.alpha_composite(timg('ศัพท์งานสวน',50,(40,50,90),0,700),(70,60))
        ws=[('상자','ซังจา = กล่อง'),('바구니','พากูนี = ตะกร้า'),('빨리','ปัลลี = เร็ว ๆ'),('천천히','ชอนชอนฮี = ช้า ๆ'),('잘했어요','ชัลแฮซอโย = เก่งมาก')]
        for q,(ko,th) in enumerate(ws):
            a=ease((lt-q*0.45)/0.4)
            if a>0: L.alpha_composite(timg(ko,58,(30,40,120),0,700),(80,180+q*150)); L.alpha_composite(timg(th,44,(60,60,70),0,500),(380,192+q*150))
        put(fr,L,W/2,960+(1-kin)*700,1.0)
    if o=='thin':     # ปลิดผลอ่อน: ผลเล็กหลายลูก -> เหลือน้อยลูกแต่โตขึ้น
        L=card_box(920,900,(236,246,230,252)); d=ImageDraw.Draw(L); k=ease((lt-0.6)/max(0.5,d_*0.45)); g=ease((lt-0.6-d_*0.45)/max(0.4,d_*0.35))
        d.line((60,250,860,230),fill=(110,80,50),width=22)
        for q,x in enumerate((150,270,390,510,630,750)):
            keep=q in(1,4); a=1 if keep else 1-k; r=34+(40*g if keep else 0)
            if a<=0.02: continue
            yy=330+r+(0 if keep else 120*k); d.line((x,240,x,yy-r),fill=(90,120,60),width=7)
            d.ellipse((x-r,yy-r,x+r,yy+r),fill=(int(160+80*g) if keep else 160,int(200-60*g) if keep else 200,90),outline=INK,width=6)
            if not keep and k>0: d.ellipse((x-r,yy-r,x+r,yy+r),fill=(236,246,230,int(255*(1-a))))
        L.alpha_composite(timg('ปลิดลูกเล็กออก ลูกที่เหลือได้อาหารเต็มที่',44,(40,60,40),0,600),(70,760))
        put(fr,L,W/2,960+(1-kin)*700,1.0)
    if o=='money3':   # แบ่งเงินเป็นสามกอง
        L=card_box(980,1000,(252,250,244,252)); d=ImageDraw.Draw(L)
        L.alpha_composite(timg('แบ่งเงินเดือนแรก',54,(40,50,90),0,700),(80,60))
        for q,(lab,col) in enumerate((('ค่าใช้จ่าย',(110,170,230)),('ส่งกลับบ้าน',(240,150,90)),('เก็บสร้างบ้าน',(120,190,110)))):
            a=ease((lt-0.3-q*0.6)/0.4); cx=170+q*320
            if a<=0: continue
            for j in range(int(2+q%2+3*a)):
                y=650-j*48; d.rectangle((cx-100,y,cx+100,y+44),fill=(236,206,130) if j%2 else (160,200,150),outline=INK,width=5)
            d.rounded_rectangle((cx-140,740,cx+140,820),24,fill=col,outline=INK,width=5)
            tt=timg(lab,40,(255,255,255),0,700); L.alpha_composite(tt,(int(cx-tt.width/2),752))
            if q==2: d.polygon([(cx-70,380),(cx+70,380),(cx+70,460),(cx-70,460)],fill=(250,246,236),outline=INK); d.polygon([(cx-90,380),(cx,320),(cx+90,380)],fill=(200,70,60),outline=INK)
        put(fr,L,W/2,960+(1-kin)*700,1.0)
    if o=='partyselfie':   # ถ่ายรูปหมู่ (แฟลชตอนกดถ่าย)
        L,d=phone_box(); d.rectangle((34,90,606,190),fill=(30,30,36)); P=party_photo(); L.alpha_composite(P,(34,190)); d.rectangle((34,850,606,1000),fill=(30,30,36))
        L.alpha_composite(timg('ถ่ายรูป',40,(255,255,255),0,600),(260,110)); d.ellipse((270,920,370,1020),fill=(250,250,250),outline=(120,120,130),width=6)
        a2=min(1,max(0,(lt-0.9)/0.12))
        if 0<a2<1: d.rectangle((34,90,606,1000),fill=(255,255,255))
        put(fr,L,W/2,880+(1-kin)*900,1.0)
    if o=='sendphoto':     # ส่งรูปงานเลี้ยงให้แม่ + ข้อความ
        L,d=phone_box(); d.rectangle((34,90,606,1000),fill=(232,236,242)); d.rectangle((34,90,606,200),fill=(60,120,90))
        L.alpha_composite(timg('แม่',46,(255,255,255),0,700),(80,118))
        P=party_photo(380,440); a=ease((lt-0.2)/0.4)
        if a>0: d.rounded_rectangle((196,230,590,684),26,fill=(200,236,200)); L.alpha_composite(P,(203,237))
        a=ease((lt-1.0)/0.4)
        if a>0:
            d.rounded_rectangle((120,710,590,960),30,fill=(200,236,200))
            for q,ln in enumerate(['ลูกอยู่ดี มีหมู่หลาย','บ่ต้องห่วงเด้อแม่']): L.alpha_composite(timg(ln,40,(30,40,30),0,600),(150,740+q*70))
        put(fr,L,W/2,880+(1-kin)*900,1.0)
def clock_face(d,cx,cy,r,hh,mm,col=(255,255,255)):
    d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=col,outline=INK,width=max(6,int(r*0.08)))
    for q in range(12): a=q/12*math.tau; d.line((cx+math.cos(a)*r*0.78,cy+math.sin(a)*r*0.78,cx+math.cos(a)*r*0.9,cy+math.sin(a)*r*0.9),fill=INK,width=max(4,int(r*0.04)))
    am=(mm/60)*math.tau-math.pi/2; ah=((hh%12+mm/60)/12)*math.tau-math.pi/2
    d.line((cx,cy,cx+math.cos(am)*r*0.72,cy+math.sin(am)*r*0.72),fill=INK,width=max(5,int(r*0.05)))
    d.line((cx,cy,cx+math.cos(ah)*r*0.48,cy+math.sin(ah)*r*0.48),fill=INK,width=max(8,int(r*0.08)))
    d.ellipse((cx-r*0.07,cy-r*0.07,cx+r*0.07,cy+r*0.07),fill=(200,40,40))
def over_(fr,e,t):
    o=e['beat']['over']; lt=t-e['t0']; d_=max(0.01,e['t1']-e['t0']); kin=back_(lt/0.35)
    if o in('phonejob','phonephoto','phonekid','oldhouse','phonemsg','callin','lunchbox','drawing','drawing_zoom'): return over2_(fr,e,t,o)
    if o in('vcall','famselfie','wrist','alarm4','ticket'): return over_ep2(fr,e,t,o)
    if o in('kwords','thin','money3','partyselfie','sendphoto','ring4'): return over_ep3(fr,e,t,o)
    if o in OV3: return over3_(fr,e,t,o)
    if o=='phonenight':   # มือถือตอนดึก: คลิปอาหาร + แบตลดลง + เวลาเดิน
        L,d=phone_box(); k=lt/d_
        d.rectangle((34,150,606,560),fill=(250,200,120)); d.ellipse((150,230,490,500),fill=(255,255,255),outline=INK,width=6); d.ellipse((190,260,450,470),fill=(240,150,60))
        for q in range(6): d.line((210+q*40,300,230+q*40,440),fill=(250,230,170),width=10)
        L.alpha_composite(timg('ส้มตำแซ่บ ๆ คลิปที่ 47',40,(30,30,40),0,700),(60,590)); L.alpha_composite(timg('คลิปถัดไป...',34,(120,120,130),0,500),(60,660))
        bt=max(0.03,0.22-0.19*k); d.rectangle((470,104,560,136),outline=(30,30,30),width=4); d.rectangle((474,108,474+82*bt,132),fill=(220,40,40))
        mins=int(12+k*105); L.alpha_composite(timg('%02d:%02d'%(mins//60,mins%60),34,(30,30,30),0,700),(70,98))
        put(fr,L,W/2,880+(1-kin)*900,1.0)
    if o=='phonedead':
        L,d=phone_box(); d.rounded_rectangle((34,90,606,1000),40,fill=(8,8,10))
        d.rounded_rectangle((230,440,390,520),12,outline=(200,40,40),width=8); d.rectangle((390,465,406,495),fill=(200,40,40)); d.rectangle((242,452,256,508),fill=(200,40,40))
        if int(lt*3)%2==0: L.alpha_composite(timg('แบตเตอรี่หมด',44,(200,60,60),0,700),(190,560))
        put(fr,L,W/2,880,1.0+0.04*min(1,lt))
    if o=='wallclock':
        L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L); r=330*kin
        if r>5: clock_face(d,W/2,720,r,6,40)
        fr.alpha_composite(L); put(fr,timg('ตายแล้ว!',110,(230,40,40),12,900),W/2+330,430,kin)
    if o=='map':
        L=card_box(900,1000,(236,232,214,252)); d=ImageDraw.Draw(L)
        for q in range(3): d.polygon([(120+q*230,620),(230+q*230,420),(340+q*230,620)],fill=(140,170,120),outline=INK)
        d.line((80,880,300,760,520,820,700,640,780,330),fill=(255,255,255),width=34); d.line((80,880,300,760,520,820,700,640,780,330),fill=(150,150,150),width=4)
        pts=[(80,880),(300,760),(520,820),(700,640),(780,330)]; k=min(1,lt/d_*1.2); seg_=k*(len(pts)-1); i=min(len(pts)-2,int(seg_)); f_=seg_-i
        for j in range(i+1): d.line((pts[j],pts[j+1] if j<i else (pts[j][0]+(pts[j+1][0]-pts[j][0])*f_,pts[j][1]+(pts[j+1][1]-pts[j][1])*f_)),fill=(40,120,230),width=16)
        d.rounded_rectangle((700,200,860,330),20,fill=(240,240,236),outline=INK,width=6)
        for q in range(3): d.arc((700,180+q*40,860,330+q*40),200,340,fill=(150,150,150),width=4)
        d.ellipse((60,860,100,900),fill=(40,120,230),outline=(255,255,255),width=6)
        L.alpha_composite(timg('สวนผักที่ทำงาน',42,(30,30,40),0,700),(560,120)); L.alpha_composite(timg('แผนที่',56,(30,30,40),0,800),(60,50))
        put(fr,L,W/2,700,kin)
    if o=='letter':
        L=card_box(900,1000,(250,246,232,252)); ch=chunks_of(e); vd=VO[e['key']]['dur']; Ls=[len(c) for c in ch]; tot=sum(Ls); acc=0
        L.alpha_composite(timg('ถึง ลูกบอย',58,(40,50,110),0,600),(60,50))
        for q,c in enumerate(ch):
            if lt>=vd*acc/tot: L.alpha_composite(timg(c,48,(40,50,110),0,500),(70,170+q*110))
            acc+=Ls[q]
        L.alpha_composite(timg('จาก แม่',52,(40,50,110),0,600),(560,860)); ImageDraw.Draw(L).ellipse((780,850,840,910),fill=(220,40,60))
        put(fr,L,W/2,660,kin)
    if o=='snowphone':
        L,d=phone_box(); d.rectangle((34,150,606,700),fill=(190,215,245)); d.polygon([(34,560),(200,330),(330,470),(470,300),(606,520),(606,700),(34,700)],fill=(250,252,255),outline=INK)
        rr=random.Random(3)
        for q in range(40): x=34+rr.uniform(0,572); y=150+((rr.uniform(0,550)+lt*80)%550); d.ellipse((x-6,y-6,x+6,y+6),fill=(255,255,255))
        L.alpha_composite(timg('หิมะเกาหลี สวยมาก',44,(30,30,40),0,700),(60,740)); L.alpha_composite(timg('เย็นสบายทั้งปี?',38,(120,120,130),0,500),(60,810))
        put(fr,L,W/2,860+(1-kin)*900,1.0)
    if o=='momphoto':
        L,d=phone_box(); d.rectangle((34,150,606,1000),fill=(250,230,200))
        d.ellipse((170,330,470,630),fill=(176,126,90),outline=INK,width=8); d.chord((160,300,480,560),180,360,fill=(150,146,146),outline=INK,width=8)
        for s_ in(-1,1): d.ellipse((320+s_*60-18,470,320+s_*60+18,506),fill=INK)
        d.arc((270,520,370,580),20,160,fill=INK,width=8); d.rounded_rectangle((150,640,490,1000),80,fill=(236,226,206),outline=INK,width=8)
        put(fr,L,W/2,880+(1-kin)*900,1.0)
    if o=='tray':
        L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L); x0,y0=90,560
        d.rounded_rectangle((x0,y0,x0+900,y0+620),40,fill=(190,198,206),outline=INK,width=10)
        d.ellipse((x0+50,y0+60,x0+400,y0+300),fill=(250,250,248),outline=INK,width=8); d.ellipse((x0+90,y0+90,x0+360,y0+270),fill=(70,90,60))   # ซุปสาหร่าย
        for q in range(6): d.arc((x0+120+q*35,y0+130,x0+200+q*35,y0+230),0,180,fill=(40,60,40),width=6)
        d.ellipse((x0+480,y0+70,x0+840,y0+300),fill=(250,250,248),outline=INK,width=8); d.ellipse((x0+520,y0+100,x0+800,y0+270),fill=(252,252,248))   # ข้าว
        for k,(c) in enumerate([(210,60,40),(230,200,120),(110,160,80)]):
            cx=x0+170+k*280; d.ellipse((cx-120,y0+360,cx+120,y0+560),fill=(250,250,248),outline=INK,width=7); d.ellipse((cx-90,y0+390,cx+90,y0+530),fill=c)
        for q in range(3): yy=y0+80-((t*60+q*40)%120); d.arc((x0+180+q*60,yy-40,x0+220+q*60,yy+40),90,270,fill=(255,255,255,200),width=6)
        fr.alpha_composite(L)
        im2=L; put(fr,timg('ซุปสาหร่าย  กิมจิ  เครื่องเคียง',44,(255,255,255),6,700),W/2,y0+700,kin)
    if o=='mixrice':   # คลุกข้าวกับน้ำพริก ระยะใกล้
        L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L); cx,cy=W/2,1050; k=min(1,lt/max(0.1,d_*0.8))
        d.chord((cx-430,cy-260,cx+430,cy+420),0,180,fill=(250,250,248),outline=INK,width=12); d.line((cx-400,cy+120,cx+400,cy+120),fill=(30,90,170),width=14)
        c0=np.array((252,250,244)); c1=np.array((205,110,60)); rr=random.Random(5)
        d.ellipse((cx-400,cy-120,cx+400,cy+150),fill=tuple(int(v) for v in c0*(1-k*0.6)+c1*k*0.6),outline=INK,width=8)
        for q in range(90):
            a=rr.uniform(0,math.tau); r_=rr.uniform(0,1)**0.5; x=cx+math.cos(a+k*3)*r_*360; y=cy+15+math.sin(a+k*3)*r_*115
            if rr.random()<k: d.ellipse((x-10,y-6,x+10,y+6),fill=(170,60,30))
            else: d.ellipse((x-12,y-7,x+12,y+7),fill=(255,255,255),outline=(225,225,220))
        if k<0.25: d.ellipse((cx-90,cy-40,cx+90,cy+40),fill=(160,55,30),outline=INK,width=5)
        sa=t*5; sx,sy=cx+math.cos(sa)*160,cy+math.sin(sa)*50; d.line((sx,sy,sx+260,sy-380),fill=(200,200,206),width=22); d.ellipse((sx-60,sy-30,sx+60,sy+30),fill=(210,210,216),outline=INK,width=6)
        for q in range(4): yy=cy-200-((t*80+q*50)%200); d.arc((cx-180+q*110,yy-60,cx-120+q*110,yy+60),90,270,fill=(255,255,255,220),width=8)
        fr.alpha_composite(L)
    if o=='thaifood':   # ส้มตำ ไก่ย่าง ข้าวเหนียว น้ำพริก ลอยเหนือหัว
        L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
        d.ellipse((90,140,990,700),fill=(255,255,255,240),outline=INK,width=8); d.ellipse((800,700,880,770),fill=(255,255,255,240),outline=INK,width=6); d.ellipse((870,785,920,835),fill=(255,255,255,240),outline=INK,width=5)
        items=[(300,330,'somtam'),(700,330,'chicken'),(320,540,'sticky'),(700,540,'np')]
        for q,(x,y,kd) in enumerate(items):
            y+=math.sin(t*3+q)*14
            if kd=='somtam': d.ellipse((x-120,y-50,x+120,y+60),fill=(250,250,248),outline=INK,width=6); d.ellipse((x-95,y-35,x+95,y+40),fill=(190,210,110)); [d.ellipse((x-60+i*40,y-15,x-35+i*40,y+10),fill=(220,60,40)) for i in range(4)]
            if kd=='chicken': d.ellipse((x-110,y-60,x+90,y+50),fill=(200,120,50),outline=INK,width=6); d.line((x+60,y+20,x+130,y+90),fill=(245,240,225),width=20)
            if kd=='sticky': d.polygon([(x-70,y+70),(x+70,y+70),(x+50,y-60),(x-50,y-60)],fill=(205,170,110),outline=INK); d.ellipse((x-55,y-90,x+55,y-30),fill=(220,190,130),outline=INK,width=5)
            if kd=='np': d.rounded_rectangle((x-60,y-70,x+60,y+70),20,fill=(150,50,30),outline=INK,width=6); d.rectangle((x-66,y-95,x+66,y-62),fill=(230,190,50),outline=INK,width=5)
        fr.alpha_composite(L)
    if o=='stilllife':   # กล่อง + กระปุกน้ำพริก + ข้าวสวยร้อน
        L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L); g=1500
        d.rectangle((120,g-520,620,g),fill=(205,160,105),outline=INK,width=8); d.polygon([(120,g-520),(60,g-640),(370,g-640),(370,g-520)],fill=(170,125,80),outline=INK)
        d.rectangle((180,g-380,560,g-230),fill=(255,255,255),outline=INK,width=6)
        d.rounded_rectangle((640,g-330,860,g),30,fill=(150,50,30),outline=INK,width=8); d.rectangle((630,g-380,870,g-320),fill=(230,190,50),outline=INK,width=6)
        d.chord((800,g-260,1060,g+60),0,180,fill=(250,250,248),outline=INK,width=8); d.ellipse((815,g-130,1045,g-60),fill=(255,255,255))
        for q in range(3): yy=g-260-((t*60+q*50)%200); d.arc((850+q*60,yy-50,890+q*60,yy+50),90,270,fill=(255,255,255,220),width=7)
        fr.alpha_composite(L)
        put(fr,timg('บ้านส่งของเกาหลี',38,(27,38,79),0,700),370,g-330)
    if o=='alarms':   # นาฬิกาปลุกเรียงรอบเตียง
        L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L); n=min(7,int(lt/0.25)+1)
        for q in range(n):
            x=110+q*143; y=1290+(q%2)*60+(math.sin(t*40+q)*6 if e['beat'].get('fx')=='alarm' else 0)
            clock_face(d,x,y,62,4,0,[(230,60,50),(250,200,60),(80,150,220),(90,180,100)][q%4])
        fr.alpha_composite(L)
def fx_screen(fr,e,t):
    fx=e['beat'].get('fx'); lt=t-e['t0']; d_=max(0.01,e['t1']-e['t0'])
    if fx=='energy':   # แบตพลังงานเหนือหัว ลดลงเรื่อย ๆ
        L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L); k=max(0.06,1-lt/d_*1.1); x0,y0=W/2-190,250
        d.rounded_rectangle((x0,y0,x0+380,y0+150),26,fill=(255,255,255,235),outline=INK,width=10); d.rectangle((x0+380,y0+45,x0+410,y0+105),fill=INK)
        col=(80,190,90) if k>0.5 else (240,180,40) if k>0.25 else (220,40,40)
        d.rounded_rectangle((x0+18,y0+18,x0+18+344*k,y0+132),16,fill=col); fr.alpha_composite(L)
        put(fr,timg('%d%%'%int(k*100),56,(30,30,40),6,800),W/2,y0+75)
    if fx=='leaves':
        rr=random.Random(9); d=ImageDraw.Draw(fr)
        for q in range(14):
            x=(rr.uniform(-200,W)+lt*rr.uniform(500,900))%(W+300)-150; y=rr.uniform(300,1400)+math.sin(lt*3+q)*80; a=lt*5+q
            pts=[(x+math.cos(a+k*2.1)*28*(1.6 if k==0 else 0.8),y+math.sin(a+k*2.1)*18) for k in range(3)]
            d.polygon(pts,fill=[(200,140,60),(170,110,50),(120,150,70)][q%3],outline=INK)
    if fx in('heat','heatblast'):
        a=np.asarray(fr.convert('RGB')); out=a.copy(); amp=6 if fx=='heat' else 14
        for y0 in range(0,H,8): s_=int(math.sin(y0*0.03+t*9)*amp); out[y0:y0+8]=np.roll(a[y0:y0+8],s_,axis=1)
        L=Image.fromarray(out).convert('RGBA'); L.alpha_composite(Image.new('RGBA',(W,H),(255,120,20,40 if fx=='heat' else 70))); fr.paste(L)
        if fx=='heatblast':
            k=min(1,lt/0.5); d=ImageDraw.Draw(fr)
            for q in range(5): r=(k*1400+q*180)%1500; d.ellipse((W/2-r,1000-r*0.7,W/2+r,1000+r*0.7),outline=(255,170,60),width=14)
            rr=random.Random(int(t*15))
            for q in range(24): y=rr.uniform(300,1800); x=rr.uniform(0,W); d.line((x,y,x+rr.uniform(120,320),y),fill=(255,210,120),width=6)
    if fx=='sweatfall':
        d=ImageDraw.Draw(fr); rr=random.Random(4)
        for q in range(22):
            x=W/2+rr.uniform(-260,260); y0=820+rr.uniform(-60,60); y=y0+((lt*900+rr.uniform(0,900))%1000)
            d.ellipse((x-14,y-30,x+14,y+14),fill=(120,190,250),outline=INK,width=3)
        for q in range(4): x=W/2-240+q*160; d.rounded_rectangle((x-12,1850-((lt*40)%30),x+12,1920),10,fill=(120,190,250))
    if fx=='dizzy':
        k=min(1,lt/1.2); im=fr.filter(ImageFilter.GaussianBlur(6*k)); sh_=int(30*k*math.sin(t*4))
        fr.paste(Image.blend(im,ImageChops.offset(im,sh_,0),0.4*k))
        L=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(L).ellipse((-300,-200,W+300,H+200),outline=(0,0,0,int(200*k)),width=500); fr.alpha_composite(L.filter(ImageFilter.GaussianBlur(120)))
        fr.alpha_composite(Image.new('RGBA',(W,H),(255,255,255,int(50*k))))
    if fx in('snow','winter'):
        d=ImageDraw.Draw(fr); rr=random.Random(6)
        for q in range(110 if fx=='winter' else 70):
            x=(rr.uniform(0,W)+math.sin(t+q)*40+(t*160 if fx=='winter' else 0))%W; y=(rr.uniform(0,H)+t*rr.uniform(120,260))%H; r=rr.uniform(5,12); d.ellipse((x-r,y-r,x+r,y+r),fill=(255,255,255))
        if fx=='winter':
            L=Image.new('RGBA',(W,H),(0,0,0,0)); d2=ImageDraw.Draw(L); rr=random.Random(int(t*10))
            for q in range(14): y=rr.uniform(200,1700); x=rr.uniform(-200,W); d2.line((x,y,x+rr.uniform(200,500),y+30),fill=(235,245,255,150),width=5)
            fr.alpha_composite(L)
    if fx=='heaven':
        L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
        for q in range(7): a=math.pi/2+(q-3)*0.16+math.sin(t)*0.03; d.polygon([(W/2,-100),(W/2+math.cos(a-0.05)*2600,-100+math.sin(a-0.05)*2600),(W/2+math.cos(a+0.05)*2600,-100+math.sin(a+0.05)*2600)],fill=(255,250,220,60))
        fr.alpha_composite(L.filter(ImageFilter.GaussianBlur(20))); d=ImageDraw.Draw(fr); rr=random.Random(8)
        for q in range(18):
            x=rr.uniform(0,W); y=(rr.uniform(0,H)-t*120)%H; z=10+6*math.sin(t*6+q); d.polygon([(x,y-z),(x+z*0.3,y),(x,y+z),(x-z*0.3,y)],fill=(255,250,200))
    if fx=='memory':
        a=np.asarray(fr.convert('RGB')).astype(np.float32); g_=a.mean(2,keepdims=True); a=a*0.5+g_*0.5; a=a*np.array([1.08,0.96,0.78])+np.array([18,10,0])
        im=Image.fromarray(a.clip(0,255).astype('uint8')).convert('RGBA'); L=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(L).ellipse((-200,-100,W+200,H+100),outline=(255,240,210,230),width=260)
        im.alpha_composite(L.filter(ImageFilter.GaussianBlur(90))); fr.paste(im)
    if fx=='treasure':
        k=min(1,lt/0.6); L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L); cx,cy=W/2+120,1250
        for q in range(14): a=-math.pi+q/13*math.pi+math.sin(t*2)*0.04; d.polygon([(cx,cy),(cx+math.cos(a-0.06)*1800*k,cy+math.sin(a-0.06)*1800*k),(cx+math.cos(a+0.06)*1800*k,cy+math.sin(a+0.06)*1800*k)],fill=(255,215,90,120))
        fr.alpha_composite(L.filter(ImageFilter.GaussianBlur(10))); d=ImageDraw.Draw(fr); rr=random.Random(3)
        for q in range(20): x=cx+rr.uniform(-500,500); y=cy-((lt*300+rr.uniform(0,900))%900); z=12+6*math.sin(t*7+q); d.polygon([(x,y-z),(x+z*0.3,y),(x,y+z),(x-z*0.3,y)],fill=(255,240,160))
    if fx=='growl':
        d=ImageDraw.Draw(fr); k=(lt*2)%1
        for q in range(3): r=80+q*50+k*60; d.arc((W/2-r,1350-r*0.6,W/2+r,1350+r*0.6),200,340,fill=(255,255,255),width=8)
        put(fr,timg('โครกกก~',90,(255,214,40),10,900),W/2+250,1250+math.sin(t*20)*8)
    if fx=='speed':
        L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L); rr=random.Random(int(t*12))
        for q in range(26): y=rr.uniform(0,H); x=rr.uniform(-200,W); d.line((x,y,x+rr.uniform(200,500),y),fill=(255,255,255,150),width=rr.choice([3,5,8]))
        fr.alpha_composite(L)
    if fx=='clockspin':
        L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L); cx,cy,r=W-190,330,130
        d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(255,255,255,240),outline=INK,width=10)
        a=t*14; d.line((cx,cy,cx+math.cos(a)*r*0.75,cy+math.sin(a)*r*0.75),fill=INK,width=8); a=t*1.2; d.line((cx,cy,cx+math.cos(a)*r*0.5,cy+math.sin(a)*r*0.5),fill=INK,width=12)
        fr.alpha_composite(L)
    if fx=='bills':
        rr=random.Random(7)
        for q in range(14):
            x0=rr.uniform(-100,W+100); sp=rr.uniform(260,520); y=-150+((t*sp+rr.uniform(0,H)))%(H+300); x=x0+math.sin(t*2+q)*80
            im=note_img().rotate((t*rr.uniform(60,200)+q*40)%360,expand=True,resample=Image.BICUBIC); fr.alpha_composite(im,(int(x-im.width/2),int(y-im.height/2)))
_NOTE=None
def note_img():
    global _NOTE
    if _NOTE is None:
        n=Image.new('RGBA',(170,86),(0,0,0,0)); d=ImageDraw.Draw(n); d.rounded_rectangle((2,2,167,83),10,fill=(150,205,140),outline=INK,width=5)
        d.ellipse((60,18,110,68),outline=(70,130,70),width=5); _NOTE=n
    return _NOTE
def card_box(w,h,fill=(255,255,255,250)):
    L=Image.new('RGBA',(w,h),(0,0,0,0)); ImageDraw.Draw(L).rounded_rectangle((3,3,w-3,h-3),46,fill=fill,outline=INK,width=8); return L
def phone_box(w=640,h=1060):
    L=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(L); d.rounded_rectangle((3,3,w-3,h-3),70,fill=(24,24,30,255),outline=INK,width=8); d.rounded_rectangle((34,90,w-34,h-60),40,fill=(245,247,250,255)); return L,d
_LG=None
def endcard2(t,e):
    global _LG
    if _LG is None:
        _LG=Image.open('/home/user/jiho-Checkin/vdo-by-marn-work/business/logo.jpg').convert('RGBA').resize((400,400),Image.LANCZOS); m=Image.new('L',(400,400),0); ImageDraw.Draw(m).ellipse((0,0,399,399),fill=255); _LG.putalpha(m)
    lt=t-e['t0']; fr=Image.new('RGBA',(W,H),(12,12,18,255)); fa=lambda t0:min(1,max(0,(lt-t0)/0.3))
    fr=Image.new('RGBA',(W,H),(24,16,12,255)); L=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(L).ellipse((W/2-700,500,W/2+700,1500),fill=(255,170,80,70)); fr.alpha_composite(L.filter(ImageFilter.GaussianBlur(160)))
    for tx,c,z,t0,y in [('ไกลบ้านแค่ไหน',(255,255,255),70,0.2,380),('ก็ยังได้กินรสชาติที่คิดถึง',(255,214,40),64,0.7,480)]:
        put(fr,timg(tx,z,c,6),W/2,y,back_((lt-t0)/0.5),fa(t0))
    if lt>1.6:
        k=back_((lt-1.6)/0.5); L=_LG.resize((max(1,int(380*k)),max(1,int(380*k)))); fr.alpha_composite(L,(int(W/2-L.width/2),int(880-L.height/2)))
    put(fr,timg('บ้านส่งของเกาหลี',80,(255,214,40),6,900),W/2,1160,1.0,fa(2.4))
    put(fr,timg('ส่งของกิน ส่งความรัก ส่งความคิดถึง',50,(255,255,255),5,600),W/2,1270,1.0,fa(2.9))
    out=min(1,max(0,(e['t1']-t)/1.6))   # ค่อย ๆ หรี่แสงตอนจบ
    if out<1: fr.alpha_composite(Image.new('RGBA',(W,H),(0,0,0,int(255*(1-out)))))
    return fr
# ================= ละครสั้น "แม่...ลูกขอโทษ": วัตถุในฉาก / โทนสี / ฝน / ป้าย / หน้าจอโทรศัพท์ / ภาพวาดเด็ก / การ์ดจบ =================
def portrait(L,cx,cy,w,who='yod',face='soft'):
    d=ImageDraw.Draw(L); h=w*1.3
    d.rectangle((cx-w/2,cy-h/2,cx+w/2,cy+h/2),fill=(60,40,26),outline=INK,width=max(4,int(w*0.05))); d.rectangle((cx-w/2+w*0.09,cy-h/2+w*0.09,cx+w/2-w*0.09,cy+h/2-w*0.09),fill=(206,214,222))
    d.rounded_rectangle((cx-w*0.32,cy+h*0.12,cx+w*0.32,cy+h/2-w*0.09),int(w*0.12),fill=chibi.LOOK[who]['top'])
    chibi.head_(d,cx,cy-h*0.06,w*0.27,1,who,face,0,False,0,0)
def draw_obj(img,d,ob,t,lt,e):
    k=ob[0]; x=ob[1]; G=bgs.GROUND
    if k in('shrine','shrine_d'):
        d.rectangle((x-330,G-300,x+330,G-250),fill=(120,80,48),outline=INK,width=7)
        for s_ in(-1,1): d.rectangle((x+s_*290-18,G-250,x+s_*290+18,G),fill=(100,66,40),outline=INK,width=5)
        d.rectangle((x-330,G-310,x+330,G-292),fill=(250,250,250))   # ผ้าขาวปูโต๊ะ
        portrait(img,x-40,G-470,240); d=ImageDraw.Draw(img)
        ux=x+220; d.rectangle((ux-80,G-450,ux+80,G-310),fill=(250,250,248),outline=INK,width=6); d.polygon([(ux-80,G-450),(ux,G-500),(ux+80,G-450)],fill=(250,250,248),outline=INK)   # อัฐิห่อผ้าขาว
        d.line((ux-80,G-400,ux+80,G-400),fill=(220,200,140),width=6)
        vx=x-260; d.polygon([(vx-40,G-310),(vx+40,G-310),(vx+28,G-420),(vx-28,G-420)],fill=(200,200,210),outline=INK)
        for q in range(7): a_=q/7*math.tau; d.ellipse((vx+math.cos(a_)*40-26,G-470+math.sin(a_)*26-26,vx+math.cos(a_)*40+26,G-470+math.sin(a_)*26+26),fill=(245,170,40) if q%2 else (250,250,245),outline=INK,width=3)
        for cx_ in (x-150,x+90):
            d.rectangle((cx_-12,G-380,cx_+12,G-310),fill=(250,246,236),outline=INK,width=3); fl=18+6*math.sin(t*17+cx_)
            d.ellipse((cx_-9,G-380-fl,cx_+9,G-384),fill=(255,200,80)); 
        for q in range(3): yy=G-420-((t*50+q*45)%160); d.arc((x+60+q*10,yy-40,x+90+q*10,yy+40),90,270,fill=(220,220,225),width=3)
        if k=='shrine_d': d.rectangle((x+120,G-300,x+330,G-160),fill=(252,250,244),outline=INK,width=5); dr=drawing_img(200,140); img.alpha_composite(dr,(int(x+125),int(G-298)))
    elif k=='urn':
        d.rectangle((x-70,G-150,x+70,G-30),fill=(250,250,248),outline=INK,width=6); d.polygon([(x-70,G-150),(x,G-195),(x+70,G-150)],fill=(250,250,248),outline=INK); d.line((x-70,G-100,x+70,G-100),fill=(220,200,140),width=5)
    elif k=='basin':
        d.ellipse((x-150,G-80,x+150,G-20),fill=(60,130,200),outline=INK,width=6); d.chord((x-150,G-110,x+150,G+40),0,180,fill=(60,130,200),outline=INK,width=6); d.ellipse((x-130,G-100,x+130,G-50),fill=(120,170,210))
        top=ob[2] if len(ob)>2 else 320; ph=((t+x*0.001)*0.9)%1; yy=top+ph*(G-90-top)
        d.ellipse((x-12,yy-20,x+12,yy+14),fill=(180,215,245),outline=INK,width=3)
        r=((t+x*0.001)*0.9)%1; d.ellipse((x-40-r*80,G-80-r*14,x+40+r*80,G-66+r*14),outline=(200,225,245),width=3)
    elif k=='suitcase_open':
        d.rectangle((x-250,G-120,x+250,G-10),fill=(40,40,48),outline=INK,width=7); d.polygon([(x-250,G-120),(x-230,G-330),(x+230,G-330),(x+250,G-120)],fill=(52,52,62),outline=INK)
        for q,c in enumerate([(46,84,150),(240,240,236),(120,124,108)]): d.rounded_rectangle((x-220+q*150,G-110,x-90+q*150,G-40),14,fill=c,outline=INK,width=4)
    elif k=='doll':   # ตุ๊กตาหมีตัวเล็กของใบข้าว (PR-DOLL)
        yo=ob[2] if len(ob)>2 else 0; G2=G+yo; c=(214,160,110)
        for s_ in(-1,1): d.ellipse((x+s_*34-20,G2-150,x+s_*34+20,G2-110),fill=c,outline=INK,width=4)
        d.ellipse((x-48,G2-80,x+48,G2-4),fill=c,outline=INK,width=5); d.ellipse((x-44,G2-150,x+44,G2-66),fill=c,outline=INK,width=5)
        for s_ in(-1,1): d.ellipse((x+s_*16-5,G2-118,x+s_*16+5,G2-108),fill=INK)
        d.ellipse((x-12,G2-104,x+12,G2-90),fill=(240,210,180),outline=INK,width=3); d.polygon([(x-16,G2-70),(x+16,G2-70),(x,G2-56)],fill=(220,50,60))
    elif k=='alarmclock':
        d.rounded_rectangle((x-70,G-120,x+70,G-10),22,fill=(230,60,50),outline=INK,width=6); d.rectangle((x-52,G-100,x+52,G-34),fill=(250,246,230),outline=INK,width=3)
        d.text((x-40,G-92),'04:00',fill=INK)
        for s_ in(-1,1): d.ellipse((x+s_*50-20,G-150,x+s_*50+20,G-112),fill=(230,60,50),outline=INK,width=5)
    elif k=='suitcase':
        d.rounded_rectangle((x-110,G-330,x+110,G-30),24,fill=(40,70,120),outline=INK,width=7); d.line((x-40,G-330,x-40,G-420,x+40,G-420,x+40,G-330),fill=(60,60,66),width=12)
        for s_ in(-1,1): d.ellipse((x+s_*70-22,G-40,x+s_*70+22,G+4),fill=(30,30,34))
    elif k=='famphoto':
        d.polygon([(x-90,G-20),(x+90,G-20),(x+80,G-230),(x-80,G-230)],fill=(150,100,50),outline=INK); rig.draw_prop(d,'famframe',(x,G-120),lambda v:v*1.3,t)
    elif k=='gear':
        for q in range(2): d.rounded_rectangle((x-120+q*70,G-70,x-70+q*70,G-10),16,fill=(240,236,220),outline=INK,width=4)
        d.ellipse((x+30,G-90,x+230,G-40),fill=(214,190,140),outline=INK,width=5); d.chord((x+70,G-150,x+190,G-50),180,360,fill=(214,190,140),outline=INK,width=5)
        d.rounded_rectangle((x+260,G-160,x+320,G-10),14,fill=(60,90,60),outline=INK,width=5)
    elif k=='table_items':
        d.rectangle((x-380,G-200,x+380,G-160),fill=(150,110,70),outline=INK,width=6)
        for s_ in(-1,1): d.rectangle((x+s_*340-15,G-160,x+s_*340+15,G),fill=(120,84,52),outline=INK,width=4)
        rig.draw_prop(d,'lunchbox',(x-270,G-215),lambda v:v*1.3,t)
        d.rounded_rectangle((x-150,G-260,x+10,G-200),12,fill=(46,84,150),outline=INK,width=5); d.line((x-150,G-235,x+10,G-235),fill=(36,66,120),width=4)
        rig.draw_prop(d,'envelope',(x+90,G-215),lambda v:v*1.2,t)
        rig.draw_prop(d,'famframe',(x+270,G-250),lambda v:v*1.1,t)
        lit=e['beat'].get('over')=='phonemsg'; px,py=x+120,G-205; d.rounded_rectangle((px-34,py-16,px+60,py+4),6,fill=(25,26,30),outline=INK,width=3)
        if lit: d.rounded_rectangle((px-28,py-12,px+54,py),4,fill=(200,230,255)); bgs2.glow(img,px+12,py-6,90,(200,230,255),120,30)
    elif k=='stove':
        d.polygon([(x-110,G),(x+110,G),(x+90,G-170),(x-90,G-170)],fill=(150,90,60),outline=INK); d.rectangle((x-50,G-110,x+50,G-40),fill=(40,20,10))
        for q in range(4): fl=30+12*math.sin(t*15+q*2); d.polygon([(x-40+q*26,G-50),(x-30+q*26,G-50-fl),(x-20+q*26,G-50)],fill=(255,150,40))
        d.chord((x-150,G-330,x+150,G-160),0,180,fill=(70,70,74),outline=INK,width=6); d.ellipse((x-150,G-260,x+150,G-220),fill=(110,80,50),outline=INK,width=5)
        for q in range(3): yy=G-300-((t*60+q*50)%200); d.arc((x-70+q*55,yy-50,x-30+q*55,yy+50),90,270,fill=(245,245,245),width=6)
    elif k in OBJ3: obj3(img,d,ob,t,lt,e)
    elif k=='basket':
        rig.draw_prop(d,'pepper_basket',(x,G-80),lambda v:v*1.4,t)
    elif k=='paper':
        d.polygon([(x-180,G-10),(x+180,G-10),(x+150,G-120),(x-150,G-120)],fill=(252,250,244),outline=INK)
        for q,c in enumerate([(220,60,50),(60,120,220),(250,190,40)]): d.rounded_rectangle((x+200+q*30,G-40,x+218+q*30,G+0),6,fill=c,outline=INK,width=2)
def draw_amb(d,x,y,t):
    d.rounded_rectangle((x,y-380,x+760,y-60),40,fill=(250,250,250),outline=INK,width=8); d.rectangle((x+520,y-300,x+740,y-200),fill=(130,170,210),outline=INK,width=5)
    d.rectangle((x,y-200,x+760,y-160),fill=(240,110,30)); d.rectangle((x+180,y-330,x+260,y-250),fill=(230,40,40)); d.rectangle((x+140,y-310,x+300,y-270),fill=(230,40,40))
    on=int(t*6)%2; d.rounded_rectangle((x+300,y-420,x+520,y-378),12,fill=(230,40,40) if on else (40,90,230),outline=INK,width=5)
    if on: bgs2.glow(d._image,x+410,y-400,260,(255,60,60),110,60)
    else: bgs2.glow(d._image,x+410,y-400,260,(60,120,255),110,60)
    for wx in (x+150,x+600): d.ellipse((wx-65,y-130,wx+65,y),fill=(35,35,40)); d.ellipse((wx-30,y-95,wx+30,y-35),fill=(170,170,175))
LOOKS={'warm':((1.06,0.99,0.88),(8,4,0),0),'hot':((1.12,1.03,0.84),(20,10,0),0),'blue':((0.86,0.93,1.1),(-4,0,12),0.55),'dusk':((0.96,0.9,0.94),(6,0,10),0.45),'gray':((0.95,0.95,1.0),(0,0,4),0.6)}
def look_(a,lk):
    if not lk or lk not in LOOKS: return a
    m,ad,ds=LOOKS[lk]
    if ds: g=a.mean(2,keepdims=True); a=a*(1-ds)+g*ds
    return np.clip(a*np.array(m,np.float32)+np.array(ad,np.float32),0,255)
def rain_(fr,t):
    L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L); rr=random.Random(int(t*24))
    for q in range(140): x=rr.uniform(-200,W); y=rr.uniform(-100,H); ln=rr.uniform(60,140); d.line((x,y,x-ln*0.25,y+ln),fill=(220,228,240,rr.randint(70,140)),width=rr.choice([2,3,4]))
    fr.alpha_composite(L)
def label_(fr,e,t):
    lt=t-e['t0']; d0=e['t1']-e['t0']; a=ease(lt/0.5)*(1-ease((lt-(d0-0.5))/0.5)); tx=e['beat']['label']
    if a<=0: return
    im=timg(tx,58,(255,255,255),0,600); L=Image.new('RGBA',(im.width+80,im.height+44),(0,0,0,0)); ImageDraw.Draw(L).rounded_rectangle((0,0,L.width-1,L.height-1),26,fill=(10,12,20,150)); L.alpha_composite(im,(40,22))
    put(fr,L,W/2,250,1.0,a)
def endcard3(t,e):
    lt=t-e['t0']; fr=Image.new('RGBA',(W,H),(6,6,9,255))
    ls=[('เงินหาใหม่ได้ แต่ชีวิตหาใหม่ไม่ได้',72,(255,255,255),0.3),('เหนื่อยก็พัก ไม่ไหวก็หยุด',72,(255,255,255),1.6),('คนที่บ้านไม่ได้รอแค่เงิน แต่กำลังรอคุณกลับไป',62,(240,214,150),2.9),
        ('หากเกิดอาการสับสนหรือหมดสติจากความร้อนในเกาหลี โทรฉุกเฉิน 119',54,(255,210,80),4.4)]
    y=520
    for tx,z,c,t0 in ls:
        rows=wrap(tx,z,W-140); a=ease((lt-t0)/0.8)
        for r_ in rows:
            if a>0: text(fr,r_,W/2,y,z,c,700 if z>60 else 600,0,INK,int(255*a))
            y+=int(z*1.45)
        y+=70
    a=ease((lt-5.6)/0.8); y=H-330
    for r_ in wrap('ละครเรื่องแต่ง ได้รับแรงบันดาลใจจากข่าวแรงงานไทยเสียชีวิตขณะทำงานในต่างประเทศ ตัวละครและบทสนทนาเป็นเรื่องสมมติ',34,W-180):
        if a>0: text(fr,r_,W/2,y,34,(170,170,176),400,0,INK,int(255*a))
        y+=52
    return fr
_DRW={}
def drawing_img(w,h,fam=True):
    key=(w,h,fam)
    if key in _DRW: return _DRW[key]
    S_=4; L=Image.new('RGBA',(w*S_,h*S_),(252,250,244,255)); d=ImageDraw.Draw(L); ww,hh=w*S_,h*S_; sc=ww/900
    def wob(pts,col,wd): d.line(pts,fill=col,width=int(wd*sc),joint='curve')
    d.ellipse((ww-200*sc,40*sc,ww-60*sc,180*sc),fill=(255,206,60)); [wob([(ww-130*sc,110*sc),(ww-130*sc+math.cos(a)*120*sc,110*sc+math.sin(a)*120*sc)],(250,180,40),8) for a in np.linspace(0,math.tau,10)[:-1]]
    wob([(0,hh-120*sc),(ww,hh-130*sc)],(90,170,70),14)
    hx,hy=180*sc,hh-130*sc; d.polygon([(hx,hy-330*sc),(hx+170*sc,hy-470*sc),(hx+340*sc,hy-330*sc)],fill=(230,70,60)); d.rectangle((hx+20*sc,hy-330*sc,hx+320*sc,hy),fill=(255,214,120)); d.rectangle((hx+130*sc,hy-160*sc,hx+210*sc,hy),fill=(150,100,60))
    d.rectangle((hx+40*sc,hy-280*sc,hx+110*sc,hy-210*sc),fill=(120,190,240)); d.rectangle((hx+230*sc,hy-280*sc,hx+300*sc,hy-210*sc),fill=(120,190,240))
    tx=60*sc; d.rectangle((tx,hy-200*sc,tx+30*sc,hy),fill=(140,90,50)); d.ellipse((tx-60*sc,hy-330*sc,tx+90*sc,hy-170*sc),fill=(80,170,70))
    if fam:
        for i,(c,hh_,hc) in enumerate([((46,84,150),1.0,(22,18,18)),((250,200,80),0.7,(28,22,22)),((226,150,190),0.85,(200,200,200))]):
            px=560*sc+i*120*sc; top=hy-260*sc*hh_
            d.ellipse((px-38*sc,top-80*sc,px+38*sc,top),fill=(200,150,110),outline=(40,30,30),width=int(5*sc)); d.chord((px-38*sc,top-82*sc,px+38*sc,top-30*sc),180,360,fill=hc)
            d.polygon([(px,top),(px-55*sc,hy-40*sc),(px+55*sc,hy-40*sc)],fill=c); wob([(px-20*sc,hy-40*sc),(px-25*sc,hy)],(40,30,30),7); wob([(px+20*sc,hy-40*sc),(px+25*sc,hy)],(40,30,30),7)
            if i<2: wob([(px+30*sc,top+70*sc),(px+90*sc,top+90*sc)],(40,30,30),7)
            d.arc((px-18*sc,top-50*sc,px+18*sc,top-20*sc),20,160,fill=(40,30,30),width=int(4*sc))
    L=L.resize((w,h),Image.LANCZOS); _DRW[key]=L; return L
def phone_screen(lt,kin):
    L,d=phone_box(); return L,d
def heads_photo(d,boxx,boxy,w,h,who_list):
    for i,(who,face) in enumerate(who_list):
        cx=boxx+w*(i+1)/(len(who_list)+1); r=w*0.16*(0.82 if who=='bk' else 1); cy=boxy+h*0.42+(r*0.25 if who=='bk' else 0)
        d.rounded_rectangle((cx-r*0.9,cy+r*0.8,cx+r*0.9,boxy+h),int(r*0.4),fill=chibi.LOOK[who]['top'],outline=INK,width=4)
        chibi.head_(d,cx,cy,r,1,who,face,0,False,0,0)
def over2_(fr,e,t,o):
    lt=t-e['t0']; d_=max(0.01,e['t1']-e['t0']); kin=back_(lt/0.35)
    if o=='phonejob':
        L,d=phone_box(); d.rectangle((34,90,606,230),fill=(40,90,170)); L.alpha_composite(timg('หางานต่างประเทศ',46,(255,255,255),0,700),(70,120))
        for q,(tt,c) in enumerate([('เกาหลีใต้',(214,40,60)),('งานภาคเกษตร',(60,140,70)),('สวนผัก · โรงเรือน',(120,120,130))]):
            y=280+q*200; d.rounded_rectangle((60,y,580,y+160),24,fill=(255,255,255),outline=(210,210,215),width=4); d.rounded_rectangle((80,y+25,190,y+135),20,fill=c); L.alpha_composite(timg(tt,40,(30,30,40),0,600),(215,y+50))
        put(fr,L,W/2,900+(1-kin)*900,1.0)
    if o in('phonephoto','phonekid'):
        L,d=phone_box(); d.rectangle((34,90,606,1000),fill=(250,232,206))
        heads_photo(d,34,200,572,700,[('kp','soft'),('bk','happy')] if o=='phonephoto' else [('bk','happy')])
        put(fr,L,W/2,880+(1-kin)*900,1.0)
    if o=='oldhouse':
        L,d=phone_box(); d.rectangle((34,90,606,1000),fill=(150,156,166))
        d.rectangle((110,560,530,820),fill=(122,86,56),outline=INK,width=6); d.polygon([(70,570),(320,400),(570,570)],fill=(118,104,96),outline=INK)
        for x in (160,420): d.ellipse((x-14,470,x+14,490),fill=(176,184,196))
        for x in (120,280,500): d.rectangle((x,820,x+20,960),fill=(104,74,48))
        L.alpha_composite(timg('บ้านเกิด',40,(255,255,255),4,700),(70,130))
        put(fr,L,W/2,880+(1-kin)*900,1.0)
    if o=='phonemsg':
        L,d=phone_box(); d.rectangle((34,90,606,1000),fill=(30,40,70)); a=ease((lt-0.5)/0.5)
        L.alpha_composite(timg('18:42',90,(255,255,255),0,500),(200,150))
        if a>0:
            d.rounded_rectangle((60,420,580,760),36,fill=(250,250,252),outline=(200,200,210),width=3); d.ellipse((85,445,165,525),fill=(250,200,80),outline=INK,width=3)
            L.alpha_composite(timg('ใบข้าว',40,(30,30,40),0,700),(185,455))
            for q,ln in enumerate(['พ่อ เลิกงานหรือยัง','หนูรอคุยกับพ่ออยู่']): L.alpha_composite(timg(ln,40,(40,40,50),0,500),(90,560+q*80))
        put(fr,L,W/2,880,1.0)
    if o=='callin':
        L,d=phone_box(); d.rectangle((34,90,606,1000),fill=(40,48,60))
        L.alpha_composite(timg('สายเรียกเข้า',44,(220,220,230),0,500),(190,200)); L.alpha_composite(timg('เบอร์จากเกาหลี',56,(255,255,255),0,700),(140,300))
        sh_=math.sin(t*40)*6
        for x,c in ((180,(220,50,50)),(460,(60,190,90))): d.ellipse((x-70+sh_,780,x+70+sh_,920),fill=c)
        put(fr,L,W/2+math.sin(t*50)*5,880,1.0)
    if o=='lunchbox':
        L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L); x0,y0=100,620
        d.rounded_rectangle((x0,y0,x0+880,y0+560),40,fill=(240,180,60),outline=INK,width=10); d.rounded_rectangle((x0+30,y0+30,x0+850,y0+530),30,fill=(250,248,240),outline=INK,width=6)
        d.ellipse((x0+70,y0+70,x0+480,y0+480),fill=(252,252,248),outline=(220,220,214),width=4)   # ข้าวสวย
        for q in range(30): rr=random.Random(q); xx=x0+110+rr.uniform(0,330); yy=y0+110+rr.uniform(0,330); d.ellipse((xx-10,yy-6,xx+10,yy+6),fill=(255,255,255),outline=(230,230,226))
        for q in range(2): cx=x0+620; cy=y0+150+q*150; d.ellipse((cx-90,cy-60,cx+90,cy+60),fill=(252,250,244),outline=INK,width=5); d.ellipse((cx-40,cy-35,cx+40,cy+35),fill=(250,200,60))   # ไข่ต้ม
        d.rounded_rectangle((x0+530,y0+380,x0+810,y0+500),20,fill=(160,60,34),outline=INK,width=5)   # น้ำพริก
        for q in range(12): rr=random.Random(q+50); xx=x0+550+rr.uniform(0,240); yy=y0+400+rr.uniform(0,80); d.ellipse((xx-6,yy-6,xx+6,yy+6),fill=(200,40,30))
        fr.alpha_composite(L); put(fr,timg('ข้าวสวย  ไข่ต้ม  น้ำพริกจากเมืองไทย',44,(255,255,255),6,700),W/2,y0+660,kin)
    if o in('drawing','drawing_zoom'):
        z=1.0 if o=='drawing' else 1.0+0.45*ease(lt/d_)
        im=drawing_img(900,700); im=im.resize((int(900*z),int(700*z)),Image.LANCZOS)
        L=Image.new('RGBA',(im.width+40,im.height+40),(0,0,0,0)); ImageDraw.Draw(L).rectangle((0,0,L.width-1,L.height-1),fill=(252,250,244),outline=INK,width=8); L.alpha_composite(im,(20,20))
        put(fr,L,W/2,930,kin if o=='drawing' else 1.0)

# ================= ซีรีส์ "ตั๋วขาไป...แต่ไม่ได้กลับบ้าน": ยานพาหนะ / ของในฉาก / ภาพซ้อน =================
def draw_moto(d,x,g,u,f,t,moving):
    bob=math.sin(t*22)*3*u if moving else 0; wy=g-100*u
    for wx in (x+f*300*u,x-f*260*u):
        d.ellipse((wx-100*u,wy-100*u+bob*0,wx+100*u,wy+100*u),fill=(30,30,34),outline=INK,width=8); d.ellipse((wx-44*u,wy-44*u,wx+44*u,wy+44*u),fill=(170,170,176),outline=INK,width=5)
        if moving:
            for q in range(3): a_=t*14+q*2.09; d.line((wx,wy,wx+math.cos(a_)*40*u,wy+math.sin(a_)*40*u),fill=INK,width=5)
    body=[(x-f*300*u,g-210*u+bob),(x+f*120*u,g-210*u+bob),(x+f*250*u,g-330*u+bob),(x+f*330*u,g-170*u+bob),(x+f*220*u,g-110*u+bob),(x-f*200*u,g-110*u+bob)]
    d.polygon(body,fill=(200,40,40),outline=INK); d.line(body+[body[0]],fill=INK,width=8)
    d.rounded_rectangle((min(x-f*280*u,x+f*60*u),g-240*u+bob,max(x-f*280*u,x+f*60*u),g-190*u+bob),18,fill=(30,30,34),outline=INK,width=5)   # เบาะ
    d.line((x+f*250*u,g-330*u+bob,x+f*200*u,g-420*u+bob),fill=INK,width=int(14*u)); d.line((x+f*170*u,g-420*u+bob,x+f*260*u,g-420*u+bob),fill=INK,width=int(16*u))   # แฮนด์
    d.ellipse((x+f*300*u-26*u,g-300*u+bob,x+f*300*u+26*u,g-250*u+bob),fill=(255,240,170),outline=INK,width=4)
    if moving:
        for q in range(3): px=x-f*(380+q*70+(t*300%70))*u; d.ellipse((px-22*u,g-60*u-q*10,px+22*u,g-20*u-q*10),fill=(210,190,160))
def draw_barrow(d,x,g,u,f,t,moving):
    bx=x+f*330*u; wy=g-70*u
    d.ellipse((bx+f*130*u-70*u,wy-70*u,bx+f*130*u+70*u,wy+70*u),fill=(40,40,44),outline=INK,width=7)
    tray=[(bx-f*170*u,g-330*u),(bx+f*170*u,g-330*u),(bx+f*110*u,g-150*u),(bx-f*110*u,g-150*u)]
    d.polygon(tray,fill=(90,140,90),outline=INK); d.line(tray+[tray[0]],fill=INK,width=8)
    d.chord((bx-f*160*u-0,g-400*u,bx+f*160*u,g-280*u),180,360,fill=(214,190,140),outline=INK,width=5) if f>0 else d.chord((bx+f*160*u,g-400*u,bx-f*160*u,g-280*u),180,360,fill=(214,190,140),outline=INK,width=5)
    d.line((bx-f*160*u,g-300*u,x-f*0*u+f*60*u,g-440*u),fill=INK,width=int(14*u))
    d.line((bx-f*100*u,g-150*u,bx-f*120*u,g),fill=INK,width=int(12*u))
OBJ3=('chickens','steamer','tray','shoes_new','shoes_old','lamp','mixer','bricks','sand','party_food','speaker','vegbasket','desk','bedding','schoolbag','bowl_rice','books_kr','motoparked')
def obj3(img,d,ob,t,lt,e):
    k=ob[0]; x=ob[1]; G=bgs.GROUND; sc=ob[2] if len(ob)>2 and not isinstance(ob[2],str) else 1.0; s=lambda v:v*sc
    if k=='chickens':
        for q,(ox,f) in enumerate(((0,1),(260,-1),(470,1),(700,-1))[:int(ob[3]) if len(ob)>3 else 3]):
            peck=max(0,math.sin(t*3.1+q*1.7))**6; wx=x+ox+math.sin(t*0.6+q)*60; y=G-10
            col=(250,246,236) if q%2==0 else (176,96,50); hy=y-110+peck*60; hx=wx+f*70
            d.ellipse((wx-80,y-110,wx+70,y-10),fill=col,outline=INK,width=6); d.polygon([(wx-f*70,y-80),(wx-f*130,y-140),(wx-f*110,y-60)],fill=col,outline=INK)
            d.ellipse((hx-34,hy-40,hx+34,hy+28),fill=col,outline=INK,width=5); d.polygon([(hx+f*30,hy-8),(hx+f*62,hy+2),(hx+f*30,hy+12)],fill=(240,180,40),outline=INK)
            d.ellipse((hx-14,hy-62,hx+14,hy-34),fill=(220,40,40)); d.ellipse((hx+f*10-5,hy-14,hx+f*10+5,hy-4),fill=INK)
            for lx in (-20,20): d.line((wx+lx,y-14,wx+lx,y+8),fill=(220,160,40),width=7)
    elif k=='steamer':
        d.polygon([(x-110,G),(x+110,G),(x+90,G-170),(x-90,G-170)],fill=(150,90,60),outline=INK); d.rectangle((x-50,G-110,x+50,G-40),fill=(40,20,10))
        for q in range(4): fl=30+12*math.sin(t*15+q*2); d.polygon([(x-40+q*26,G-50),(x-30+q*26,G-50-fl),(x-20+q*26,G-50)],fill=(255,150,40))
        d.polygon([(x-120,G-170),(x+120,G-170),(x+100,G-290),(x-100,G-290)],fill=(170,176,184),outline=INK)   # หม้อนึ่ง
        d.polygon([(x-90,G-290),(x+90,G-290),(x+30,G-480),(x-30,G-480)],fill=(214,180,110),outline=INK)   # หวด
        for q in range(5): d.line((x-80+q*40,G-292,x-26+q*13,G-476),fill=(186,150,86),width=4)
        d.ellipse((x-60,G-520,x+60,G-470),fill=(240,236,226),outline=INK,width=4)
        for q in range(3): yy=G-540-((t*60+q*50)%200); d.arc((x-70+q*55,yy-50,x-30+q*55,yy+50),90,270,fill=(245,245,245),width=6)
    elif k=='tray':   # สำรับบนเสื่อ: กระติบข้าวเหนียว น้ำพริก ไข่ต้ม ผักลวก
        d.ellipse((x-330,G-120,x+330,G+20),fill=(150,104,60),outline=INK,width=7)
        rig.draw_prop(d,'kratip',(x-200,G-70),lambda v:v*1.2,t)
        d.ellipse((x-60,G-110,x+70,G-50),fill=(250,250,248),outline=INK,width=4); d.ellipse((x-40,G-100,x+50,G-62),fill=(170,60,34))
        for q in range(3): ex=x+130+q*50; d.ellipse((ex-30,G-110,ex+30,G-60),fill=(252,250,244),outline=INK,width=3); d.ellipse((ex-14,G-96,ex+14,G-72),fill=(250,200,60))
        for q in range(6): d.line((x-20+q*30,G-40,x+10+q*30,G-10),fill=(90,170,70),width=12)
        rig.draw_prop(d,'veg',(x+250,G-20),lambda v:v*0.8,t)
    elif k in('shoes_new','shoes_old'):
        rig.draw_prop(d,'shoes' if k=='shoes_new' else 'oldshoes',(x,G-10),lambda v:v*1.4*sc,t)
        if k=='shoes_new':
            for q in range(3): a_=t*2+q*2.1; sx=x+math.cos(a_)*110; sy=G-90+math.sin(a_)*40; z=8+6*math.sin(t*6+q); d.line((sx-z,sy,sx+z,sy),fill=(255,240,160),width=4); d.line((sx,sy-z,sx,sy+z),fill=(255,240,160),width=4)
    elif k=='lamp':
        y=ob[3] if len(ob)>3 else 1200; d.line((x,0,x,y-60),fill=INK,width=5); d.ellipse((x-40,y-60,x+40,y+20),fill=(255,236,170),outline=INK,width=4); bgs2.glow(img,x,y,320,(255,200,120),90,80)
    elif k=='mixer':
        d.rectangle((x-30,G-260,x+30,G),fill=(90,90,96),outline=INK,width=5); a_=t*2.4
        d.ellipse((x-200,G-520,x+200,G-200),fill=(240,170,40),outline=INK,width=8)
        for q in range(3): aa=a_+q*2.09; d.line((x+math.cos(aa)*60,G-360+math.sin(aa)*60,x+math.cos(aa)*180,G-360+math.sin(aa)*130),fill=(200,130,30),width=8)
        d.ellipse((x+120,G-480,x+230,G-380),fill=(120,120,124),outline=INK,width=5)
        for s_ in(-1,1): d.ellipse((x+s_*160-50,G-100,x+s_*160+50,G),fill=(30,30,34))
    elif k=='bricks':
        for r_ in range(int(ob[3]) if len(ob)>3 else 4):
            for j in range(4-r_%2): xx=x+j*130+(r_%2)*65; y=G-r_*60; d.rectangle((xx,y-58,xx+124,y),fill=(196,98,62),outline=INK,width=4)
    elif k=='sand':
        d.polygon([(x-260,G),(x,G-260),(x+260,G)],fill=(214,190,140),outline=INK); rig.draw_prop(d,'hoe',(x+200,G-20),lambda v:v*1.3,t)
    elif k=='grill':     # หมูกระทะ
        d.ellipse((x-170,G-60,x+170,G+10),fill=(60,60,66),outline=INK,width=6); d.chord((x-150,G-150,x+150,G+40),180,360,fill=(150,150,160),outline=INK,width=6)
        d.arc((x-170,G-80,x+170,G),0,180,fill=(200,200,210),width=14)
        for q in range(5): px=x-90+q*45; d.rounded_rectangle((px-22,G-120+abs(q-2)*12,px+22,G-100+abs(q-2)*12),8,fill=(220,150,130) if (int(t*2)+q)%3 else (170,100,70),outline=INK,width=3)
        for q in range(3): yy=G-170-((t*60+q*50)%160); d.arc((x-60+q*50,yy-30,x-30+q*50,yy+30),90,270,fill=(240,240,240),width=4)
    elif k=='karaoke':   # จอคาราโอเกะ (ตัวหนังสือเป็นเส้น ไม่ใช่เนื้อเพลงจริง)
        d.rectangle((x-30,G-260,x+30,G),fill=(70,60,56),outline=INK,width=5); d.rectangle((x-260,G-560,x+260,G-250),fill=(20,24,60),outline=INK,width=8)
        for q in range(3): w_=300-q*60; hl=((t*0.7)%1)*w_; y_=G-470+q*70; d.rounded_rectangle((x-w_/2,y_,x+w_/2,y_+26),12,fill=(240,240,250)); d.rounded_rectangle((x-w_/2,y_,x-w_/2+hl,y_+26),12,fill=(250,200,60)) if q==1 else None
    elif k=='boxstack':
        for q in range(3):
            for j in range(3-q): bx=x-150+j*110+q*55; by=G-q*90; d.rectangle((bx-50,by-90,bx+50,by),fill=(200,160,110),outline=INK,width=5); d.line((bx-50,by-60,bx+50,by-60),fill=INK,width=3)
    elif k=='crates':    # ผลผลิตคัดเรียงในลัง
        for q,(c_,n_) in enumerate((((250,200,40),'p'),((220,50,40),'t'),((80,150,60),'c'))):
            cx_=x-260+q*260; d.rectangle((cx_-110,G-110,cx_+110,G),fill=(120,170,220),outline=INK,width=6)
            for j in range(6):
                px=cx_-80+(j%3)*80; py=G-130-(j//3)*36
                if n_=='c': d.rounded_rectangle((px-14,py-40,px+14,py+30),12,fill=c_,outline=INK,width=3)
                else: d.ellipse((px-34,py-30,px+34,py+30),fill=c_,outline=INK,width=4)
    elif k=='broom_s':
        d.line((x,G-330,x+40,G-60),fill=(170,120,60),width=14); d.polygon([(x+10,G-70),(x+80,G-70),(x+110,G),(x-20,G)],fill=(220,190,110),outline=INK)
    elif k=='party_food':
        for q in range(5): px=x-240+q*120; d.ellipse((px-56,G-40,px+56,G),fill=(250,250,248),outline=INK,width=4); d.ellipse((px-40,G-34,px+40,G-8),fill=[(230,140,60),(200,60,40),(120,180,80),(240,200,90),(170,90,50)][q])
        for q in range(3): yy=G-60-((t*50+q*40)%140); d.arc((x-120+q*110,yy-30,x-90+q*110,yy+30),90,270,fill=(240,240,240),width=4)
    elif k=='speaker':
        bm=1+0.06*max(0,math.sin(t*math.tau*2.1))**4
        d.rectangle((x-110,G-380,x+110,G),fill=(30,30,34),outline=INK,width=6)
        for q in (0,1): r_=60*bm; cy=G-290+q*170; d.ellipse((x-r_,cy-r_,x+r_,cy+r_),fill=(60,60,66),outline=INK,width=5)
    elif k=='vegbasket':
        d.chord((x-150,G-170,x+150,G+40),0,180,fill=(205,170,110),outline=INK,width=6)
        for q in range(int(2+min(4,lt*1.2))): rig.draw_prop(d,'veg',(x-90+q*45,G-60),lambda v:v*0.7,t)
    elif k=='desk':
        d.rectangle((x-260,G-200,x+260,G-170),fill=(140,100,64),outline=INK,width=6)
        for s_ in(-1,1): d.rectangle((x+s_*230-14,G-170,x+s_*230+14,G),fill=(120,84,52),outline=INK,width=4)
        if len(ob)<4 or ob[3]!='empty': rig.draw_prop(d,'book',(x-60,G-200),lambda v:v*1.1,t); d.line((x+80,G-230,x+170,G-205),fill=(40,80,170),width=8)
    elif k=='bedding':
        d.rounded_rectangle((x-330,G-70,x+330,G),30,fill=(220,226,240),outline=INK,width=6); d.rounded_rectangle((x-310,G-110,x-170,G-60),20,fill=(250,250,250),outline=INK,width=5)
        rig.draw_prop(d,'blanket',(x+60,G-40),lambda v:v*1.6,t)
    elif k=='schoolbag': rig.draw_prop(d,'schoolbag',(x,G-30),lambda v:v*1.3,t)
    elif k=='books_kr':
        rig.draw_prop(d,'book',(x,G-40),lambda v:v*1.4,t)
        for q in range(3): rig.draw_prop(d,'flashcard',(x+180+q*60,G-10-q*6),lambda v:v*0.9,t)
    elif k=='motoparked': draw_moto(d,x,G,1.0,1 if len(ob)<3 else ob[2],t,False)
_DRB={}
def drawing_blue(w,h):
    if (w,h) in _DRB: return _DRB[(w,h)]
    S_=4; L=Image.new('RGBA',(w*S_,h*S_),(252,250,244,255)); d=ImageDraw.Draw(L); ww,hh=w*S_,h*S_; sc=ww/900
    def wob(pts,col,wd): d.line(pts,fill=col,width=int(wd*sc),joint='curve')
    d.ellipse((ww-200*sc,40*sc,ww-60*sc,180*sc),fill=(255,206,60)); [wob([(ww-130*sc,110*sc),(ww-130*sc+math.cos(a)*120*sc,110*sc+math.sin(a)*120*sc)],(250,180,40),8) for a in np.linspace(0,math.tau,10)[:-1]]
    for cx_ in (180,420):
        for j in range(3): d.ellipse(((cx_+j*50-60)*sc,(90-j%2*20)*sc,(cx_+j*50+40)*sc,(150-j%2*20)*sc),fill=(200,226,250))
    wob([(0,hh-120*sc),(ww,hh-130*sc)],(90,170,70),14)
    for q in range(26): gx=q*36*sc; wob([(gx,hh-125*sc),(gx+8*sc,hh-160*sc)],(90,170,70),5)
    hx,hy=120*sc,hh-130*sc; hw=460*sc
    d.polygon([(hx-30*sc,hy-300*sc),(hx+hw/2,hy-470*sc),(hx+hw+30*sc,hy-300*sc)],fill=(40,90,190)); d.rectangle((hx,hy-300*sc,hx+hw,hy),fill=(150,200,245))
    wob([(hx,hy-300*sc),(hx+hw,hy-300*sc),(hx+hw,hy),(hx,hy),(hx,hy-300*sc)],(40,60,120),6)
    d.rectangle((hx+190*sc,hy-170*sc,hx+270*sc,hy),fill=(150,100,60)); d.ellipse((hx+250*sc,hy-90*sc,hx+262*sc,hy-78*sc),fill=(250,210,60))
    for wx in (hx+50*sc,hx+330*sc): d.rectangle((wx,hy-250*sc,wx+90*sc,hy-170*sc),fill=(255,250,210)); wob([(wx+45*sc,hy-250*sc),(wx+45*sc,hy-170*sc)],(40,60,120),4); wob([(wx,hy-210*sc),(wx+90*sc,hy-210*sc)],(40,60,120),4)
    d.ellipse((hx+hw/2-35*sc,hy-420*sc,hx+hw/2+35*sc,hy-350*sc),fill=(255,230,120)); wob([(hx+hw/2-28*sc,hy-385*sc),(hx+hw/2+28*sc,hy-385*sc)],(240,90,110),5)   # หัวใจ/โคม
    fl=[(240,90,110),(250,200,60),(250,250,250),(240,90,110)]
    for q in range(8): fx_=40*sc+q*110*sc; [d.ellipse((fx_+math.cos(a)*14*sc-10*sc,hh-110*sc+math.sin(a)*14*sc-10*sc,fx_+math.cos(a)*14*sc+10*sc,hh-110*sc+math.sin(a)*14*sc+10*sc),fill=fl[q%4]) for a in np.linspace(0,math.tau,6)[:-1]]
    figs=[((46,84,150),1.0,(22,18,18),'พ่อ'),((244,178,200),0.86,(200,200,200),'ย่า'),((246,150,186),0.66,(28,22,22),'หนู')]
    for i,(c,hh_,hc,lb) in enumerate(figs):
        px=650*sc+i*95*sc; top=hy-250*sc*hh_
        d.ellipse((px-34*sc,top-72*sc,px+34*sc,top),fill=(196,140,100) if i!=2 else (200,150,110),outline=(40,30,30),width=int(5*sc)); d.chord((px-34*sc,top-74*sc,px+34*sc,top-28*sc),180,360,fill=hc)
        d.polygon([(px,top),(px-48*sc,hy-40*sc),(px+48*sc,hy-40*sc)],fill=c); wob([(px-18*sc,hy-40*sc),(px-22*sc,hy)],(40,30,30),7); wob([(px+18*sc,hy-40*sc),(px+22*sc,hy)],(40,30,30),7)
        if i<2: wob([(px+28*sc,top+60*sc),(px+70*sc,top+80*sc)],(40,30,30),7)
        d.arc((px-16*sc,top-46*sc,px+16*sc,top-18*sc),20,160,fill=(40,30,30),width=int(4*sc))
        if i==2:
            for s_ in(-1,1): d.ellipse((px+s_*40*sc-10*sc,top-50*sc,px+s_*40*sc+10*sc,top-30*sc),fill=(220,40,40))
    L=L.resize((w,h),Image.LANCZOS)
    t1=timg('บ้านของเรา',int(h*0.085),(40,70,170),0,600); L.alpha_composite(t1,(int(w*0.07),int(h*0.04)))
    _DRB[(w,h)]=L; return L
_KP={}
def kphoto(name,tod,w,h,cx=1200,cy=1500,cw=1700):
    key=(name,w,h)
    if key not in _KP:
        im=BG(name,tod).copy(); ch=cw*h/w
        if name=='van_out': bgs.draw_van(ImageDraw.Draw(im),900,2400,False)
        _KP[key]=im.crop((int(cx-cw/2),int(cy-ch/2),int(cx+cw/2),int(cy+ch/2))).resize((w,h),Image.LANCZOS)
    return _KP[key]
def squig(d,x,y,w,col=(60,60,80)):
    r=random.Random(int(x*7+y)); pts=[(x+q*w/10,y+r.uniform(-8,8)) for q in range(11)]; d.line(pts,fill=col,width=5)
OV3=('title3','ledger','kphotos','search_kr','hangul','docs','travel','drawing_b','drawing_bz','calflip','shoes_cu','oldshoes_cu','pocketfold')
def over3_(fr,e,t,o):
    lt=t-e['t0']; d_=max(0.01,e['t1']-e['t0']); kin=back_(lt/0.35); out=1-ease((lt-(d_-0.4))/0.4)
    if o=='title3':
        L=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(L).rectangle((0,560,W,1140),fill=(8,10,20,int(150*min(1,lt/0.6)*out))); fr.alpha_composite(L.filter(ImageFilter.GaussianBlur(30)))
        a=ease((lt-0.3)/0.8)*out; put(fr,timg('ตั๋วขาไป...',110,(255,255,255),10),W/2,700,1.0,a); put(fr,timg('แต่ไม่ได้กลับบ้าน',110,(255,214,60),10),W/2,840,1.0,a)
        a2=ease((lt-1.4)/0.8)*out; put(fr,timg('ชีวิตที่เลือกไม่ได้',66,(255,255,255),6,600),W/2,990,1.0,a2)
        a3=ease((lt-2.4)/0.8)*out; put(fr,timg('ละครเรื่องแต่ง ได้รับแรงบันดาลใจจากข่าวแรงงานไทยในต่างประเทศ',30,(235,235,240),4,500),W/2,1090,1.0,a3)
    if o=='ledger':
        L=card_box(900,1100,(252,250,240,252)); d=ImageDraw.Draw(L)
        for y in range(180,1060,70): d.line((40,y,860,y),fill=(170,200,230),width=3)
        d.line((120,40,120,1060),fill=(230,120,120),width=4)
        L.alpha_composite(timg('รายรับ - รายจ่าย',52,(40,50,90),0,700),(160,70))
        rows=[('ค่าแรงวันนี้',1),('ค่าเทอมลูก',0),('ค่าใช้หนี้',0),('ค่ากับข้าว',0),('ค่าไฟ ค่าน้ำ',0),('รองเท้าลูก',0)]
        n=min(len(rows),int(lt/max(0.4,(d_-1.6)/len(rows)))+1)
        for q,(tt,inc) in enumerate(rows[:n]):
            y=200+q*110; L.alpha_composite(timg(('+ ' if inc else '- ')+tt,42,(40,130,70) if inc else (190,50,50),0,600),(150,y)); squig(d,620,y+36,200,(40,130,70) if inc else (190,50,50))
        if lt>d_*0.7:
            a=ease((lt-d_*0.7)/0.5); d.line((150,880,840,880),fill=(40,40,60),width=6); L.alpha_composite(timg('เหลือ',50,(40,40,60),0,700),(160,910))
            d.ellipse((560,900,840,1010),outline=(220,40,40,int(255*a)),width=8); squig(d,600,955,200,(40,40,60))
        put(fr,L,W/2,960+(1-kin)*700,1.0,out)
    if o=='kphotos':
        L,d=phone_box(); d.rectangle((34,90,606,1000),fill=(20,22,28))
        caps=[('greenhouse','morning','งานในโรงเรือน'),('van_out','dawn','รถรับส่งไปทำงาน'),('newhouse','morning','บ้านที่สร้างให้พ่อแม่')]
        i=min(2,int(lt/(d_/3))) if 'ph' not in e['beat'] else e['beat']['ph']; li=lt-(i*d_/3 if 'ph' not in e['beat'] else 0); sl=ease(li/0.4)
        im=kphoto(caps[i][0],caps[i][1],572,700); L.alpha_composite(im,(int(34+(1-sl)*400),180))
        L.alpha_composite(timg(caps[i][2],40,(255,255,255),0,600),(60,900));
        for q in range(3): d.ellipse((290+q*30-7,960-7,290+q*30+7,960+7),fill=(255,255,255) if q==i else (90,90,100))
        put(fr,L,W/2,900+(1-kin)*900,1.0,out)
    if o=='search_kr':
        L,d=phone_box(); d.rectangle((34,90,606,1000),fill=(240,242,246)); d.rounded_rectangle((60,120,580,200),40,fill=(255,255,255),outline=(200,200,210),width=3)
        q_='ไปทำงานเกาหลี ถูกกฎหมาย'; n=min(len(q_),int(lt*10)); L.alpha_composite(timg(q_[:n] if n else ' ',34,(40,40,50),0,500),(90,138))
        res=[('สมัครผ่านกรมการจัดหางาน',(40,90,170)),('ต้องสอบภาษาเกาหลีก่อน',(60,140,80)),('ระวังนายหน้าเถื่อน หลอกเก็บเงิน',(200,50,50))]
        for k_,(tt,c) in enumerate(res):
            a=ease((lt-2.6-k_*0.8)/0.4)
            if a>0: y=250+k_*230; d.rounded_rectangle((60,y,580,y+200),24,fill=(255,255,255),outline=(210,210,215),width=3); d.rectangle((60,y,80,y+200),fill=c); L.alpha_composite(timg(tt,36,(30,30,40),0,600),(100,y+40)); squig(d,100,y+140,380,(170,170,180))
        bgs2.glow(fr,W/2,900,500,(150,190,255),40,80)
        put(fr,L,W/2,900+(1-kin)*900,1.0,out)
    if o=='hangul':
        L=card_box(920,1000,(252,250,240,252)); d=ImageDraw.Draw(L)
        for y in range(160,960,90): d.line((40,y,880,y),fill=(170,200,230),width=3)
        L.alpha_composite(timg('ศัพท์เกาหลีวันนี้',48,(40,50,90),0,700),(70,60))
        ws=[('안녕하세요','สวัสดี'),('감사합니다','ขอบคุณ'),('일','งาน'),('가족','ครอบครัว'),('집','บ้าน')]
        for q,(ko,th) in enumerate(ws):
            a=ease((lt-q*0.5)/0.4)
            if a>0: L.alpha_composite(timg(ko,58,(30,40,120),0,700),(90,180+q*150)); L.alpha_composite(timg('= '+th,46,(60,60,70),0,500),(520,190+q*150))
        put(fr,L,W/2,960+(1-kin)*700,1.0,out)
    if o=='docs':
        L=card_box(900,1000,(250,250,246,252)); d=ImageDraw.Draw(L); L.alpha_composite(timg('เตรียมเอกสาร',54,(40,50,90),0,700),(80,60))
        items=['บัตรประชาชน','ทะเบียนบ้าน','หนังสือเดินทาง','ใบรับรองแพทย์','ผลสอบภาษาเกาหลี']
        for q,tt in enumerate(items):
            y=200+q*150; d.rounded_rectangle((80,y,150,y+70),12,outline=(60,60,80),width=6); L.alpha_composite(timg(tt,46,(40,40,50),0,600),(190,y+4))
            a=ease((lt-0.6-q*(d_-1.5)/5)/0.3)
            if a>0: d.line((92,y+36,112,y+58,92+int(60*a),y+58-int(64*a)),fill=(40,150,70),width=12)
        put(fr,L,W/2,960+(1-kin)*700,1.0,out)
    if o=='travel':
        L,d=phone_box(); d.rectangle((34,90,606,1000),fill=(30,40,70)); a=ease((lt-0.4)/0.5)
        L.alpha_composite(timg('ข้อความใหม่',44,(220,220,230),0,500),(200,160))
        if a>0:
            d.rounded_rectangle((60,330,580,820),36,fill=(250,250,252),outline=(200,200,210),width=3)
            d.rounded_rectangle((90,360,200,470),16,fill=(255,255,255),outline=(200,60,60),width=6); d.rectangle((90,360,200,395),fill=(200,60,60))
            L.alpha_composite(timg('ผ่านการคัดเลือก',38,(40,140,70),0,700),(225,390))
            for q,ln in enumerate(['แจ้งกำหนดวันเดินทาง','ไปทำงานที่ประเทศเกาหลี','กรุณามารายงานตัวตามนัด']): L.alpha_composite(timg(ln,40 if q==0 else 34,(30,30,40) if q==0 else (70,70,80),0,700 if q==0 else 500),(90,510+q*80))
        put(fr,L,W/2+(math.sin(t*40)*4 if lt<0.6 else 0),900+(1-kin)*900,1.0,out)
    if o in('drawing_b','drawing_bz'):
        z=1.0 if o=='drawing_b' else 1.0+0.5*ease(lt/d_)
        im=drawing_blue(900,700); im=im.resize((int(900*z),int(700*z)),Image.LANCZOS)
        L=Image.new('RGBA',(im.width+40,im.height+40),(0,0,0,0)); ImageDraw.Draw(L).rectangle((0,0,L.width-1,L.height-1),fill=(252,250,244),outline=INK,width=8); L.alpha_composite(im,(20,20))
        put(fr,L,W/2,930,kin if o=='drawing_b' else 1.0,out if o=='drawing_b' else 1.0)
    if o=='calflip':
        ms=['มกราคม','กุมภาพันธ์','มีนาคม','เมษายน','พฤษภาคม','มิถุนายน','กรกฎาคม','สิงหาคม']; i0=e['beat'].get('m0',2); n=e['beat'].get('mn',4)
        per=d_/n; i=min(n-1,int(lt/per)); li=(lt-i*per)/per
        for j,(ii,yy) in enumerate(((i+1,0),(i,1))):
            if ii>=n and j==0: continue
            L=card_box(760,820,(255,255,255,255)); d=ImageDraw.Draw(L); d.rectangle((8,8,752,170),fill=(200,50,50)); L.alpha_composite(timg(ms[(i0+ii)%len(ms)],70,(255,255,255),0,700),(60,45))
            for q in range(28): cx_=90+(q%7)*100; cy_=250+(q//7)*130; d.text((cx_,cy_),str(q+1),font=fnt('latin',600,44),fill=(60,60,70),anchor='mm')
            if j==1 and li>0.55 and i<n-1:
                k_=ease((li-0.55)/0.45); L=L.transform(L.size,Image.AFFINE,(1,0,0,0,1/(max(0.05,1-k_)),0),resample=Image.BILINEAR); L.putalpha(L.getchannel('A').point(lambda v:int(v*(1-k_))))
            put(fr,L,W/2,960,1.0,out)
    if o in('shoes_cu','oldshoes_cu'):
        L=card_box(860,700,(246,240,228,250)); d=ImageDraw.Draw(L); rig.draw_prop(d,'shoes' if o=='shoes_cu' else 'oldshoes',(430,470),lambda v:v*4.0,t)
        if o=='shoes_cu':
            for q in range(4): a_=t*2+q*1.6; sx=430+math.cos(a_)*300; sy=300+math.sin(a_)*90; z=14+10*math.sin(t*6+q); d.line((sx-z,sy,sx+z,sy),fill=(250,210,60),width=6); d.line((sx,sy-z,sx,sy+z),fill=(250,210,60),width=6)
        put(fr,L,W/2,900+(1-kin)*600,1.0,out)
    if o=='pocketfold':
        k_=ease(lt/(d_*0.8)); im=drawing_blue(900,700); sx=max(0.08,1-k_*0.92); im=im.resize((max(8,int(900*sx)),max(8,int(700*(1-k_*0.6)))),Image.LANCZOS)
        L=Image.new('RGBA',(im.width+20,im.height+20),(0,0,0,0)); ImageDraw.Draw(L).rectangle((0,0,L.width-1,L.height-1),fill=(252,250,244),outline=INK,width=6); L.alpha_composite(im,(10,10))
        put(fr,L,W/2+k_*120,930+k_*300,1.0,1-ease((lt-d_*0.8)/(d_*0.2)))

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
