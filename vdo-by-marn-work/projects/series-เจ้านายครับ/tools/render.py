import sys, os, json, math, random, subprocess, importlib
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
sys.path.insert(0,os.path.join(HERE,'../../../characters')); import charlib
M=importlib.import_module(sys.argv[1]); D=sys.argv[2]; OUTV=D+'video.mp4'
LINES=M.LINES; VO=json.load(open(D+'voice.json'))
R0='/tmp/claude-0/s/151178711689/scratchpad/'
W,H,FPS=1080,1920,30
NAVY=(27,38,79); RED=(200,16,32); WHITE=(255,255,255); YEL=(255,214,60); INK=(25,22,28)
FK=R0+'fonts/package/files/kanit-%s-%s-normal.woff'; FKR='/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc'
_fc={}
def fnt(kind,w,z):
    k=(kind,w,z)
    if k not in _fc: _fc[k]=ImageFont.truetype(FKR,z) if kind=='ko' else ImageFont.truetype(FK%(kind,w),z,layout_engine=ImageFont.Layout.RAQM)
    return _fc[k]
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
def twidth(tx,z,w=700): return sum(fnt(k,w,z).getlength(s) for k,s in runs(tx))
def text(img,tx,cx,y,z,col,w=700,stroke=0,scol=INK,alpha=255):
    L=Image.new('RGBA',img.size,(0,0,0,0)); d=ImageDraw.Draw(L); x=cx-twidth(tx,z,w)/2
    for k,s in runs(tx):
        f=fnt(k,w,z); d.text((x,y),s,font=f,fill=col+(alpha,),anchor='lm',stroke_width=stroke,stroke_fill=scol+(alpha,)); x+=f.getlength(s)
    img.alpha_composite(L)
def wrap(tx,z,maxw):
    if '\n' in tx: return tx.split('\n')
    words=tx.split(' '); lines=['']
    for wd in words:
        c=(lines[-1]+' '+wd).strip()
        if twidth(c,z)<=maxw: lines[-1]=c
        else: lines.append(wd)
    # thai has few spaces: hard-split long lines
    out=[]
    for l in lines:
        while twidth(l,z)>maxw:
            k=len(l)
            while k>1 and twidth(l[:k],z)>maxw: k-=1
            # avoid splitting before thai combining marks
            while k>1 and l[k] in 'ัิีึืุู่้๊๋็์ำะา': k-=1
            out.append(l[:k]); l=l[k:]
        out.append(l)
    return [o for o in out if o]
# ---------------- cast
CAST={
 'mina': dict(age='adult',skin='medium',hair='long',hair_color=(45,30,25),top=(236,120,140),collar=True,blush=True,necklace=(240,200,90)),
 'minsu':dict(age='adult',skin='light',hair='sidepart',hair_color=(20,20,26),top=(45,55,85),collar=True,buttons=3,glasses='square',build='broad'),
 'jihun':dict(age='adult',skin='fair',hair='short',hair_color=(110,70,45),top=(130,200,170),build='slim'),
}
NAME={'mina':'มีนา','minsu':'คุณมินซู','jihun':'จีฮุน'}; NCOL={'mina':(220,70,110),'minsu':NAVY,'jihun':(40,140,110)}
# ---------------- office background (big, so close-ups can crop)
BW,BH=1620,2880
def office():
    rng=np.random.default_rng(3); a=np.zeros((BH,BW,3),np.float32); a[:]=(232,236,240)
    yy,xx=np.mgrid[0:BH,0:BW]
    a+=rng.normal(0,3,(BH,BW,1))
    im=Image.fromarray(np.clip(a,0,255).astype('uint8')).convert('RGBA'); d=ImageDraw.Draw(im)
    # window wall
    d.rectangle((0,300,BW,1500),fill=(170,205,235))
    for i in range(40):
        x=rng.integers(-60,BW); w=rng.integers(80,200); h=rng.integers(250,800); c=int(rng.integers(120,170))
        d.rectangle((x,1500-h,x+w,1500),fill=(c,c+15,c+40))
        for wy in range(1500-h+30,1490,55):
            for wx in range(x+15,x+w-20,40): d.rectangle((wx,wy,wx+18,wy+26),fill=(min(255,c+60),)*2+(min(255,c+80),))
    # tower on a hill
    d.ellipse((1050,1280,1550,1600),fill=(110,150,120)); d.rectangle((1295,880,1315,1320),fill=(240,240,240)); d.ellipse((1270,980,1340,1040),fill=(240,240,240)); d.line((1305,880,1305,780),fill=(240,240,240),width=6)
    for x in range(0,BW,270): d.rectangle((x,300,x+14,1500),fill=(200,205,212))
    d.rectangle((0,280,BW,320),fill=(200,205,212)); d.rectangle((0,1480,BW,1530),fill=(200,205,212))
    # floor
    d.rectangle((0,1530,BW,BH),fill=(196,200,208))
    for y in range(1600,BH,110): d.line((0,y,BW,y),fill=(185,189,198),width=3)
    # plant
    d.rectangle((60,1300,190,1560),fill=(240,240,240),outline=INK,width=6)
    for k in range(9):
        ang=math.radians(200+k*17); d.ellipse((125+150*math.cos(ang)-45,1300+160*math.sin(ang)-25,125+150*math.cos(ang)+45,1300+160*math.sin(ang)+25),fill=(80,150,90),outline=INK,width=4)
    # wall poster with chart
    d.rectangle((1360,380,1560,640),fill=WHITE,outline=INK,width=6)
    for k,h in enumerate([60,100,80,170]): d.rectangle((1385+k*45,610-h,1415+k*45,610),fill=(220,70,90) if k==3 else (120,160,210))
    return im.filter(ImageFilter.GaussianBlur(2.2))
def desk_layer():
    L=Image.new('RGBA',(BW,BH),(0,0,0,0)); d=ImageDraw.Draw(L)
    d.rectangle((0,2150,BW,2240),fill=(230,215,190),outline=INK,width=8); d.rectangle((0,2240,BW,BH),fill=(205,190,165),outline=INK,width=8)
    for x0 in (230,1030):
        d.rounded_rectangle((x0,1900,x0+330,2120),16,fill=(50,55,70),outline=INK,width=8); d.rectangle((x0+20,1920,x0+310,2100),fill=(140,190,230))
        d.rectangle((x0+150,2120,x0+180,2150),fill=INK); d.rounded_rectangle((x0+40,2165,x0+290,2200),8,fill=(240,240,240),outline=INK,width=5)
    d.rounded_rectangle((620,2060,700,2150),10,fill=WHITE,outline=INK,width=6); d.arc((690,2080,730,2125),270,90,fill=INK,width=6)
    return L
def bbq_bg():
    rng=np.random.default_rng(5); a=np.zeros((BH,BW,3),np.float32); a[:]=(150,95,60)
    for x in range(0,BW,120): a[:,x:x+120]*=rng.uniform(0.85,1.08); a[:,x:x+4]*=0.6
    a+=rng.normal(0,5,(BH,BW,1)); yy,xx=np.mgrid[0:BH,0:BW]
    a*=(0.55+0.6*np.exp(-(((xx-BW/2)/900)**2+((yy-1200)/900)**2)))[...,None]
    im=Image.fromarray(np.clip(a,0,255).astype('uint8')).convert('RGBA'); d=ImageDraw.Draw(im)
    # menu boards + lanterns
    for k,x0 in enumerate((120,560,1000)):
        d.rectangle((x0,420,x0+400,640),fill=(245,235,210),outline=INK,width=8)
        for j in range(3): d.line((x0+40,480+j*55,x0+360-k*30,480+j*55),fill=(160,60,40),width=14)
    for x0 in (300,1300):
        d.line((x0,0,x0,760),fill=INK,width=5); d.rounded_rectangle((x0-70,760,x0+70,940),50,fill=(220,60,40),outline=INK,width=7)
    d.rectangle((0,1530,BW,BH),fill=(110,75,50))
    return im.filter(ImageFilter.GaussianBlur(2.2))
def bbq_table():
    L=Image.new('RGBA',(BW,BH),(0,0,0,0)); d=ImageDraw.Draw(L)
    # hood pipe over grill
    d.rectangle((770,0,850,1640),fill=(185,190,198),outline=INK,width=7); d.polygon([(690,1640),(930,1640),(880,1560),(740,1560)],fill=(185,190,198),outline=INK)
    d.rectangle((0,2150,BW,2240),fill=(90,90,95),outline=INK,width=8); d.rectangle((0,2240,BW,BH),fill=(70,50,38),outline=INK,width=8)
    d.ellipse((610,2080,1010,2200),fill=(60,60,64),outline=INK,width=8)
    for k in range(6): d.line((650+k*60,2100,640+k*60,2185),fill=(150,150,155),width=6)
    for k,(x,y) in enumerate([(700,2120),(800,2140),(900,2115)]): d.rounded_rectangle((x,y,x+70,y+30),10,fill=(225,140,120),outline=INK,width=4)
    d.ellipse((380,2095,480,2170),fill=(240,240,240),outline=INK,width=6); d.ellipse((405,2108,455,2152),fill=(220,40,40))  # call bell
    for x in (140,1180,1400): d.ellipse((x,2160,x+110,2205),fill=WHITE,outline=INK,width=5); d.ellipse((x+25,2165,x+85,2195),fill=(210,60,40))  # banchan
    d.rounded_rectangle((1080,2050,1130,2150),10,fill=(90,180,110),outline=INK,width=5)  # soju
    return L
def factory_bg():
    rng=np.random.default_rng(7); a=np.zeros((BH,BW,3),np.float32); a[:]=(205,210,214)
    for x in range(0,BW,180): a[:1530,x:x+180]*=rng.uniform(0.93,1.04); a[:1530,x:x+5]*=0.75
    a+=rng.normal(0,4,(BH,BW,1)); yy,xx=np.mgrid[0:BH,0:BW]
    a*=(0.7+0.4*np.exp(-(((xx-BW/2)/1000)**2+((yy-900)/900)**2)))[...,None]
    im=Image.fromarray(np.clip(a,0,255).astype('uint8')).convert('RGBA'); d=ImageDraw.Draw(im)
    for x0 in (150,650,1150): d.rectangle((x0,330,x0+320,520),fill=(190,215,235),outline=INK,width=7); d.line((x0+160,330,x0+160,520),fill=INK,width=5)
    d.rounded_rectangle((520,640,1100,800),16,fill=(40,130,70),outline=INK,width=8)
    ko=fnt('ko',700,96); d.text((810,720),'안전제일',font=ko,fill=WHITE,anchor='mm')
    for x0 in (60,1350):  # shelves with boxes
        d.rectangle((x0,900,x0+220,1530),outline=INK,width=8)
        for y in (1090,1300): d.line((x0,y,x0+220,y),fill=INK,width=8)
        for y in (930,1130,1340):
            for k in range(2): d.rectangle((x0+15+k*100,y+60,x0+100+k*100,y+150),fill=(205,160,105),outline=INK,width=5)
    d.rectangle((0,1530,BW,BH),fill=(150,155,150)); d.rectangle((0,1530,BW,1560),fill=(230,200,40))
    for x in range(0,BW,80): d.polygon([(x,1530),(x+40,1530),(x+20,1560),(x-20,1560)],fill=INK)
    return im.filter(ImageFilter.GaussianBlur(2.2))
def conveyor():
    L=Image.new('RGBA',(BW,BH),(0,0,0,0)); d=ImageDraw.Draw(L)
    d.rectangle((0,2150,BW,2215),fill=(60,62,68),outline=INK,width=8)
    for x in range(30,BW,110): d.ellipse((x,2160,x+50,2210),fill=(150,150,158),outline=INK,width=4)
    d.rectangle((0,2215,BW,BH),fill=(110,115,112),outline=INK,width=8)
    for x0,w,h in [(130,170,120),(700,200,140),(1250,160,110)]:
        d.rectangle((x0,2150-h,x0+w,2150),fill=(210,165,110),outline=INK,width=7); d.line((x0+w/2,2150-h,x0+w/2,2150),fill=(170,120,70),width=10)
    return L
def farm_bg(stage):
    rng=np.random.default_rng(11); a=np.zeros((BH,BW,3),np.float32)
    yy,xx=np.mgrid[0:BH,0:BW]; a[:]=(150,200,240); a[...,0]+=yy*0.03; a[...,1]+=yy*0.01
    im=Image.fromarray(np.clip(a,0,255).astype('uint8')).convert('RGBA'); d=ImageDraw.Draw(im)
    for k in range(4): x=rng.integers(0,BW); d.ellipse((x-160,200+k*90,x+160,300+k*90),fill=(250,250,252))
    d.polygon([(0,1000),(400,700),(800,950),(1200,650),(BW,900),(BW,1300),(0,1300)],fill=(110,165,110))
    d.rectangle((0,1250,BW,BH),fill=(150,190,100))
    for y in range(1600,BH,140): d.line((0,y,BW,y-60),fill=(130,170,85),width=10)
    for k,(tx,sc) in enumerate([(140,0.8),(560,1.0),(1000,0.9),(1450,0.8),(330,0.55),(1250,0.55)]):
        ty=1300 if sc>0.6 else 1180
        d.rectangle((tx-22*sc,ty-260*sc,tx+22*sc,ty+150*sc),fill=(110,75,45),outline=INK,width=6)
        d.ellipse((tx-300*sc,ty-640*sc,tx+300*sc,ty-170*sc),fill=(70,140,70),outline=INK,width=7)
        for j in range(14):
            fx=tx+rng.uniform(-240,240)*sc; fy=ty+rng.uniform(-560,-230)*sc
            if stage==0: r=10*sc; c=(160,200,90)
            else: r=40*sc; c=(225,190,90)
            d.ellipse((fx-r,fy-r*1.1,fx+r,fy+r*1.1),fill=c,outline=INK,width=3)
    return im.filter(ImageFilter.GaussianBlur(2.0))
def crates():
    L=Image.new('RGBA',(BW,BH),(0,0,0,0)); d=ImageDraw.Draw(L)
    d.rectangle((0,2150,BW,BH),fill=(120,150,75),outline=INK,width=8)
    for x0 in (120,1220):
        d.rectangle((x0,2020,x0+280,2150),fill=(200,90,60),outline=INK,width=7)
        for k in range(3): d.line((x0,2050+k*33,x0+280,2050+k*33),fill=(150,60,40),width=5)
    d.ellipse((760,2080,880,2150),fill=(235,235,230),outline=INK,width=6)
    return L
SET=getattr(M,'SET','office')
BG,DESK={'bbq':(bbq_bg,bbq_table),'factory':(factory_bg,conveyor),'farm':(lambda:farm_bg(0),crates)}.get(SET,(office,desk_layer)); BG,DESK=BG(),DESK()
BG2=farm_bg(1) if SET=='farm' else BG
# ---------------- timeline
INTRO=2.0; EST=1.6
starts=[]; t=INTRO+EST; SKIPS=[]
for i,v in enumerate(VO):
    if LINES[i][5].get('skip'): SKIPS.append((t+0.2,t+1.8,LINES[i][5]['skip'])); t+=1.8
    t+=LINES[i][5].get('pre',0.2); starts.append(t); t+=v['dur']
    if LINES[i][5].get('card'): t+=0.6
STING=t+0.3; t=STING+1.8; BODY_END=t; END=1.0; ENDSPEED=1.5; ENDOFF=3.4; DUR=BODY_END+END; N=int(DUR*FPS)
json.dump({'starts':starts,'sting':STING,'body_end':BODY_END,'dur':DUR,'est':INTRO},open(D+'timeline.json','w'))
def line_at(t):
    i=None
    for k,s in enumerate(starts):
        if t>=s-min(0.25,max(0,LINES[k][5].get('pre',0.2))): i=k
    return i
def ease(x): x=max(0,min(1,x)); return 1-(1-x)**3
# positions in BG coords (wide): ground y=2150 behind desk (desk covers legs)
POS=getattr(M,'POS',{'mina':560,'minsu':1050,'jihun':250})
CAST.update(getattr(M,'CAST',{})); NAME.update(getattr(M,'NAME',{})); NCOL.update(getattr(M,'NCOL',{}))
DEF=getattr(M,'DEFAULT_FACES',{'mina':'normal','minsu':'serious','jihun':'normal'}); BOSS=getattr(M,'BOSS','minsu')
def compose(t,i,lt):
    img=(BG2 if (i is not None and any(LINES[k][5].get('harvest') for k in range(i+1))) else BG).copy(); d=ImageDraw.Draw(img)
    est=t<INTRO+EST
    if i is None:
        who_talk=None; faces=dict(DEF); ex={}
    else:
        L=LINES[i]; who_talk=L[0]; faces=dict(DEF); faces.update(L[4]); ex=L[5]
        if i>=5: faces.setdefault('minsu','happy')
    v=VO[i] if i is not None else None
    talking=None
    if v is not None:
        fi=int((t-starts[i])*FPS)
        if 0<=fi<len(v['env']) and v['env'][fi]>0.22 and (fi//3)%2==0: talking=who_talk
    order=sorted(POS,key=lambda k:(k==BOSS,POS[k]))
    for w in order:
        x=POS[w]
        if w==BOSS and est and t>INTRO: x=POS[BOSS]+int(700*(1-ease((t-INTRO)/1.3)))
        sh=(random.uniform(-6,6) if (ex.get('shake') and w=='mina') else 0)
        prop=None
        if w=='minsu' and SET=='office' and (i is None or i<5): prop=((240,240,240),60,80)
        if ex.get('prop') and w in ex['prop']: prop=ex['prop'][w]
        if w=='mina' and ex.get('bread') and lt>1.0: prop=((205,150,80),110,60)
        face=faces.get(w,'normal')
        charlib.draw_outline_char(d,x,2150,1100,CAST[w],face,prop=prop,shake=sh,talk=(talking==w))
    img.alpha_composite(DESK)
    # camera
    if i is None or LINES[i][3]=='wide' or est:
        cx,cy,cw=BW/2,1700,1450
        if est and t<INTRO+EST: cw=1500-50*ease((t-INTRO)/EST)
    else:
        cx,cy,cw=POS[who_talk],1730,1000-50*min(1,lt/3)
    if i is not None and ex.get('slap') and lt<0.5: cx+=random.uniform(-25,25); cy+=random.uniform(-25,25)
    ch=cw*H/W; cx=min(max(cx,cw/2),BW-cw/2); cy=min(max(cy,ch/2),BH-ch/2)
    fr=img.crop((int(cx-cw/2),int(cy-ch/2),int(cx+cw/2),int(cy+ch/2))).resize((W,H),Image.BILINEAR)
    return fr
def pop(fr,tx,lt,col=YEL,y=520,z=170):
    s=ease(lt/0.25); 
    if s<=0.02: return
    L=Image.new('RGBA',(W,H),(0,0,0,0)); text(L,tx,W/2,y,int(z*(0.6+0.4*s)),col,700,12,INK); fr.alpha_composite(L)
def header(fr):
    L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
    d.rounded_rectangle((40,70,W-40,170),50,fill=NAVY+(235,)); fr.alpha_composite(L)
    text(fr,M.TITLE,W/2,122,44,WHITE,700)
    text(fr,M.EPNAME,W/2,215,40,WHITE,600,6,INK)
    text(fr,'ภาพประกอบและเสียงพากย์สร้างด้วย AI',W/2,1880,28,WHITE,400,3,INK)
def subtitle(fr,i,lt):
    who=LINES[i][0]; tx=LINES[i][2]; z=60; lines=wrap(tx,z,W-120)
    y0=1560-(len(lines)-1)*40
    L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
    d.rounded_rectangle((40,y0-55,W-40,y0+(len(lines)-1)*82+50),36,fill=(20,24,45,165))
    nw=twidth(NAME[who],44)+60; d.rounded_rectangle((W/2-nw/2,y0-110,W/2+nw/2,y0-40),35,fill=NCOL[who]); fr.alpha_composite(L)
    text(fr,NAME[who],W/2,y0-76,44,WHITE,700)
    for k,l in enumerate(lines): text(fr,l,W/2,y0+k*82,z,WHITE,700,8,INK)
def card(fr,ko,th,lt):
    s=ease((lt-0.4)/0.3)
    if s<=0: return
    L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L); y=int(1130-60*(1-s))
    d.rounded_rectangle((110,y-150,W-110,y+150),40,fill=(255,250,235,int(245*s)),outline=INK+(int(255*s),),width=8); fr.alpha_composite(L)
    z1=110
    while twidth(ko,z1)>W-360: z1-=4
    z2=62
    while twidth(th,z2)>W-360: z2-=2
    text(fr,ko,W/2,y-55,z1,RED,700,0,INK,int(255*s)); text(fr,th,W/2,y+80,z2,NAVY,700,0,INK,int(255*s))
def title_card(t):
    fr=compose(INTRO+EST,None,0).filter(ImageFilter.GaussianBlur(10))
    L=Image.new('RGBA',(W,H),(27,38,79,150)); fr.alpha_composite(L)
    a=ease(t/0.3)
    text(fr,'เจ้านายครับ...',W/2,700,100,WHITE,700,10,INK,int(255*a))
    text(fr,'คำนี้แปลว่าอะไรเหรอ?!',W/2,830,100,YEL,700,10,INK,int(255*ease((t-0.25)/0.35)))
    b=ease((t-0.6)/0.3); L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
    fr.alpha_composite(L)
    text(fr,M.EPNAME,W/2,1040,64,WHITE,700,8,INK,int(255*b))
    text(fr,'ภาพประกอบและเสียงพากย์สร้างด้วย AI',W/2,1880,28,WHITE,400,3,INK)
    return fr
end=subprocess.run(['ffmpeg','-loglevel','error','-i',R0+'render/test.mp4','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
fsz=W*H*3; endframes=[end[k:k+fsz] for k in range(0,len(end),fsz)]
random.seed(1)
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','20','-preset','veryfast',OUTV],stdin=subprocess.PIPE)
for fi in range(N):
    t=fi/FPS
    if t>=BODY_END: p.stdin.write(endframes[min(len(endframes)-1,int((ENDOFF+(t-BODY_END)*ENDSPEED)*FPS))]); continue
    if t<INTRO: p.stdin.write(title_card(t).convert('RGB').tobytes()); continue
    sk=[x for x in SKIPS if x[0]<=t<x[1]]
    if sk:
        a,b,txt=sk[0]; fr=BG2.crop((int(BW/2-700),200,int(BW/2+700),200+int(1400*H/W))).resize((W,H)).filter(ImageFilter.GaussianBlur(8)); fr.alpha_composite(Image.new('RGBA',(W,H),(27,38,79,140)))
        text(fr,txt,W/2,900,96,YEL,700,10,INK,int(255*ease((t-a)/0.3))); p.stdin.write(fr.convert('RGB').tobytes()); continue
    if t>=STING:
        fr=compose(t,len(LINES)-1,9); header(fr); lt=t-STING
        pop(fr,'ปิ๊งป่อง!',lt,YEL,640,150)
        if lt>0.5: text(fr,'ติดตามความป่วนของมีนา',W/2,1520,62,WHITE,700,8,INK); text(fr,'ตอนต่อไป!',W/2,1610,72,YEL,700,8,INK)
        p.stdin.write(fr.convert('RGB').tobytes()); continue
    i=line_at(t); lt=t-starts[i] if i is not None else 0
    fr=compose(t,i,lt); header(fr)
    if i is None:
        text(fr,getattr(M,'PLACE','เช้าวันจันทร์ · ออฟฟิศกลางกรุงโซล'),W/2,1560,54,WHITE,700,7,INK)
    else:
        ex=LINES[i][5]
        if ex.get('slap') and lt<1.2: pop(fr,'ป๊าบ!',lt,WHITE,1180,130)
        if ex.get('pop') and lt>(0.9 if ex.get('slap') else 0.3): pop(fr,ex['pop'],lt-(0.9 if ex.get('slap') else 0.3),YEL,1180,170)
        if ex.get('q'): pop(fr,'???',lt,WHITE,420,110)
        if ex.get('bell') and lt>VO[i]['dur']-0.25: pop(fr,'ติ๊งต่อง!',lt-VO[i]['dur']+0.25,(255,120,120),420,120)
        if ex.get('card'): card(fr,*ex['card'],lt)
        subtitle(fr,i,lt)
    p.stdin.write(fr.convert('RGB').tobytes())
p.stdin.close(); p.wait(); print('done',round(DUR,1))
