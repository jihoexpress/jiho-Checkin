# mix_k: เวอร์ชันใช้ชุดเสียงต้นแบบ styles/sound_kit.py (แพดต่อเนื่อง คีย์ไมเนอร์เป็นหลัก riser→hit EQ เสียงพากย์ใหม่)
# เดิม: ผสมเสียงละคร: บทพูด + ดนตรีเปียโน/เชลโล่สังเคราะห์ตามอารมณ์ (ลดเสียงตอนพูด) + เสียงบรรยากาศตามฉาก + เอฟเฟกต์
import numpy as np, wave, json, subprocess, sys
D=sys.argv[1]; OUT=sys.argv[2]; PARTS=sys.argv[3] if len(sys.argv)>3 else 'p3d'
tl=json.load(open(D+'timeline.json')); meta=tl[-1]; tl=tl[:-1]; DUR=meta['dur']; BODY=meta['body']
sr=48000; n=int(sr*DUR); t=np.arange(n)/sr; rng=np.random.default_rng(7)
def X(d): return np.arange(int(d*sr))/sr
mus=np.zeros(n); amb=np.zeros(n); sfx=np.zeros(n)
def add(buf,sig,st,gain=1.0):
    i0=int(st*sr); i1=min(n,i0+len(sig))
    if 0<=i0<n and i1>i0: buf[i0:i1]+=gain*sig[:i1-i0]
def lp(x,k=8): return np.convolve(x,np.ones(k)/k,'same')
def piano(f,dur=2.6,amp=0.06):
    x=X(dur); env=np.exp(-x*2.2)*(1-np.exp(-x*300)); s=sum(a*np.sin(2*np.pi*f*h*x*(1+0.0004*h*h))*np.exp(-x*h*0.6) for h,a in [(1,1),(2,0.45),(3,0.22),(4,0.12),(5,0.06)])
    return amp*env*s
def cello(f,dur,amp=0.03):
    x=X(dur); vib=1+0.004*np.sin(2*np.pi*5.2*x); ph=2*np.pi*f*np.cumsum(vib)/sr; s=sum(np.sin(h*ph)/h for h in range(1,7))
    env=np.minimum(1,x/0.8)*np.minimum(1,(dur-x)/0.9); return amp*lp(s,6)*env
NOTE=lambda m: 440*2**((m-69)/12)
# อารมณ์ → คอร์ด (MIDI) + จังหวะ
MOODS={
 'tender':dict(bpm=62,ch=[[57,64,69,72],[53,60,65,69],[48,55,64,67],[52,59,64,67]],cello=True,amp=1.0),
 'soft':  dict(bpm=58,ch=[[50,57,62,65],[46,53,58,62],[48,55,60,64],[45,52,57,60]],cello=False,amp=0.7,sparse=True),
 'light': dict(bpm=76,ch=[[48,55,60,64],[45,52,57,60],[41,48,57,60],[43,50,55,59]],cello=False,amp=0.8),
 'work':  dict(bpm=84,ch=[[48,55,60,64],[43,50,55,59],[45,52,57,60],[41,48,53,57]],cello=False,amp=0.7),
 'hope':  dict(bpm=66,ch=[[48,55,60,64],[43,50,59,62],[45,52,60,64],[41,48,57,65]],cello=True,amp=0.9),
 'awe':   dict(bpm=60,ch=[[50,57,62,66],[47,54,59,62],[43,50,55,62],[45,52,57,61]],cello=True,amp=0.8),
 'night': dict(bpm=52,ch=[[45,52,57,60],[41,48,53,57],[38,45,53,57],[40,47,52,56]],cello=True,amp=0.8,sparse=True),
 'tense': dict(bpm=70,ch=[[40,47,52,55],[41,48,53,56],[40,47,52,55],[39,46,51,54]],cello=True,amp=0.8,pulse=True),
}
# ดนตรีแบบคลิปแม่แบบ: พลัคเด้ง ๆ + เบส + เชคเกอร์ + กลองเบา (เปลี่ยนคอร์ด/จังหวะตามอารมณ์)
def pluck(f,d=0.5,a=0.1):
    x=X(d); return a*sum(h*np.sin(2*np.pi*f*k*x)*np.exp(-x*(6+k*3)) for k,h in [(1,1),(2,0.5),(3,0.25),(4,0.12)])*(1-np.exp(-x*400))
def bass(f,d,a=0.12): x=X(d); return a*(np.sin(2*np.pi*f*x)+0.3*np.sin(4*np.pi*f*x))*np.exp(-x*2.5)*(1-np.exp(-x*200))
PM={
 'light':dict(bpm=104,prog=[[60,64,67],[57,60,64],[53,57,60],[55,59,62]],mel=[72,74,76,79,76,74,72,67,69,72,74,72,69,67,64,67],drum=True,amp=1.0),
 'work': dict(bpm=112,prog=[[62,66,69],[59,62,66],[55,59,62],[57,61,64]],mel=[74,76,78,81,78,76,74,69,71,74,76,74,71,69,66,69],drum=True,amp=0.95),
 'hope': dict(bpm=96,prog=[[60,64,67],[55,59,62],[57,60,64],[53,57,60]],mel=[67,72,76,74,72,67,69,72,74,76,79,76,74,72,69,67],drum=True,amp=0.95),
 'tender':dict(bpm=84,prog=[[57,60,64],[53,57,60],[48,52,55],[52,55,59]],mel=[69,72,76,None,74,72,None,69,67,None,72,71,None,69,None,None],drum=False,amp=0.8),
 'soft': dict(bpm=80,prog=[[50,53,57],[46,50,53],[48,52,55],[45,48,52]],mel=[69,None,72,None,74,None,72,None,69,None,65,None,67,None,None,None],drum=False,amp=0.7),
 'night':dict(bpm=76,prog=[[45,48,52],[41,45,48],[38,41,45],[40,44,47]],mel=[69,None,None,72,None,None,71,None,69,None,None,64,None,None,None,None],drum=False,amp=0.7),
 'awe':  dict(bpm=88,prog=[[50,54,57],[47,50,54],[43,47,50],[45,49,52]],mel=[74,78,81,None,79,78,None,74,76,None,78,None,74,None,None,None],drum=False,amp=0.85),
 'tense':dict(bpm=100,prog=[[52,55,59],[53,56,60],[52,55,59],[51,54,58]],mel=[64,None,64,67,None,64,None,63,64,None,64,67,None,71,None,None],drum=True,amp=0.85),
 'warm': dict(bpm=78,prog=[[60,64,67],[57,60,64],[53,57,60],[55,59,62]],mel=[72,None,76,None,74,None,72,None,69,None,72,None,67,None,None,None],drum=False,amp=0.75),
 'hope2':dict(bpm=84,prog=[[60,64,67],[55,59,62],[57,60,64],[53,57,60]],mel=[67,None,72,76,None,74,72,None,69,None,74,None,72,None,None,None],drum=False,amp=0.8),
 'work2':dict(bpm=92,prog=[[62,66,69],[59,62,66],[55,59,62],[57,61,64]],mel=[74,None,78,None,76,None,74,None,71,None,74,None,69,None,None,None],drum=False,amp=0.7),
 'molam':dict(bpm=126,prog=[[57,60,64],[55,59,62],[57,60,64],[52,55,59]],mel=[76,79,81,79,76,74,72,74,76,None,72,69,72,74,76,None],drum=True,amp=0.8,khaen=True),
 'village':dict(bpm=90,prog=[[60,64,67],[57,60,64],[55,59,62],[60,64,67]],mel=[72,None,74,76,None,79,76,None,74,None,72,None,69,None,72,None],drum=False,amp=0.75),
 'low':  dict(bpm=66,prog=[[45,48,52],[41,45,48],[43,47,50],[40,44,47]],mel=[64,None,None,None,60,None,None,None,62,None,None,None,59,None,None,None],drum=False,amp=0.65),
}
def piano_seg(a,b_,buf):
    bt=60/60.0; prog=[[57,60,64],[53,57,60],[48,52,55],[55,59,62]]; mel=[76,None,74,None,72,None,None,None,74,None,72,None,69,None,None,None]; k=0; s=a
    while s<b_-0.5:
        ch=prog[(k//4)%4]
        if k%4==0: add(buf,piano(NOTE(ch[0]-12),3.5,0.05),s)
        add(buf,piano(NOTE(ch[k%3]),2.2,0.028),s+bt*0.5)
        mn=mel[k%16]
        if mn: add(buf,piano(NOTE(mn),2.8,0.045),s)
        s+=bt; k+=1
segs=[]; cur=None; st0=0
for e in tl:
    m=e.get('music')
    if m and m!=cur:
        if cur and cur not in('stop','hush'): segs.append((cur,st0,e['t0']))
        cur=m; st0=e['t0']
if cur and cur not in('stop','hush'): segs.append((cur,st0,BODY))
# หลัง 'stop' (ตกใจตื่น) เงียบแค่ 2.5 วิ แล้วเข้าเพลงเบา ๆ ต่อ ให้เสียงแน่นตลอดแบบคลิปแม่แบบ
_st=[e['t0'] for e in tl if e.get('music')=='stop']
for a_ in _st:
    nx=min([e['t0'] for e in tl if e.get('music') and e.get('music')!='stop' and e['t0']>a_]+[BODY])
    segs.append(('soft',a_+2.5,nx))
RHY={'village':0.55,'work2':0.5,'work':0.5,'molam':1.0,'light':0.5}   # เก็บดนตรีจังหวะเดิมไว้เฉพาะฉากงาน/หมู่บ้าน/งานบุญ ฉากอื่นใช้แพดของ sound_kit
for mood,a,b_ in segs:
    if mood not in RHY: continue
    M=PM.get(mood,PM['light']); bt=60/M['bpm']; k=0; s=a; buf=np.zeros(n)
    if mood=='piano': M=dict(M,amp=1.0); piano_seg(a,b_,buf); s=b_
    while s<b_-0.3:
        ch=M['prog'][(k//8)%4]
        if k%4==0: add(buf,bass(NOTE(ch[0]-24),bt*2),s)
        if k%2==1: add(buf,pluck(NOTE(ch[(k//2)%3]),0.35,0.05),s)
        mn=M['mel'][k%16]
        if mn: add(buf,pluck(NOTE(mn),0.45,0.07),s if k%2==0 else s+bt*0.5)
        if M['drum'] or k%2==0:
            xx=X(0.06); add(buf,0.02*(rng.normal(0,1,len(xx))-lp(rng.normal(0,1,len(xx)),2))*np.exp(-xx*60),s+bt*0.5)
        if M['drum'] and k%4==2: xx=X(0.12); add(buf,0.05*np.sin(2*np.pi*(180-80*xx/0.12)*xx)*np.exp(-xx*30),s)
        if M['drum'] and k%4==0: xx=X(0.15); add(buf,0.08*np.sin(2*np.pi*(110-60*xx/0.15)*xx)*np.exp(-xx*25),s)
        if not M['drum'] and k%8==0:
            xx=X(bt*8+0.4); pad=sum(np.sin(2*np.pi*NOTE(m)*xx*(1+dt)) for m in ch for dt in (-0.003,0.003))
            add(buf,lp(pad,30)*np.minimum(1,xx/1.0)*np.minimum(1,(bt*8+0.4-xx)/1.0)*0.008,s)
        s+=bt; k+=1
    if M.get('khaen'):
        for q in np.arange(a,b_-0.5,bt*8):
            ch=M['prog'][int((q-a)/bt)//8%4]; xx=X(bt*8+0.3); dr=sum(np.sign(np.sin(2*np.pi*NOTE(m)*xx))*0.5+np.sin(2*np.pi*NOTE(m)*xx) for m in (ch[0],ch[0]+7,ch[0]+12))
            add(buf,lp(dr,10)*np.minimum(1,xx/0.15)*np.minimum(1,(bt*8+0.3-xx)/0.2)*0.006,q)
    i0,i1=int(a*sr),min(n,int(b_*sr)); L=i1-i0
    if L>0:
        fade=np.minimum(1,np.minimum(np.arange(L)/(sr*0.6),(L-np.arange(L))/(sr*0.8))); buf[i0:i1]*=fade*M['amp']; buf[:i0]=0; buf[i1:]=0
    mus+=buf*RHY[mood]
# บรรยากาศตามฉาก
for e in tl:
    a,b=e['t0'],e['t1']; i0,i1=int(a*sr),min(n,int(b*sr)); L=i1-i0
    if L<=0: continue
    tt=t[i0:i1]; nz=rng.normal(0,1,L); bg=e.get('bg'); tod=e.get('tod')
    if 'ปิด' in e.get('scene',''): continue
    if e.get('rain'): amb[i0:i1]+=0.03*lp(nz,3)+0.02*lp(lp(nz,20),20)
    def birds(gain=0.018,every=1.6):
        for _ in range(int((b-a)/every)+1):
            x=X(0.2); f=2600+rng.uniform(-400,1100); add(amb,gain*np.sin(2*np.pi*(f+600*np.sin(2*np.pi*22*x))*x)*np.sin(np.pi*x/0.2),rng.uniform(a,b))
    def crickets(g=0.005): amb[i0:i1]+=g*np.sin(2*np.pi*4300*tt)*(np.sin(2*np.pi*18*tt)>0.4)*(0.6+0.4*np.sin(2*np.pi*0.4*tt))
    if bg in('village','yard_tree','village_road','school','house_in') and not e.get('rain'):
        night=tod in('night','late')
        amb[i0:i1]+=0.008*lp(nz,60)
        if night: crickets()
        else: birds(0.016 if bg!='house_in' else 0.009, 1.8)
        if bg=='village' and tod in('dawn','morning'):
            for q in np.arange(a+0.8,b,6.0): xx=X(1.1); f=520+240*np.sin(np.pi*xx/1.1); add(amb,0.02*np.sign(np.sin(2*np.pi*np.cumsum(f)/sr))*lp(np.ones(len(xx)),1)*np.sin(np.pi*xx/1.1)**2*0.6,q)   # ไก่ขัน
        if bg=='village_road': amb[i0:i1]+=0.03*np.sin(2*np.pi*62*tt)*(1+0.3*np.sin(2*np.pi*9*tt))+0.02*lp(nz,20)   # มอเตอร์ไซค์
        if bg=='school':
            for q in np.arange(a,b,0.9): xx=X(0.3); add(amb,0.006*np.sin(2*np.pi*rng.uniform(380,620)*xx)*np.sin(np.pi*xx/0.3),q+rng.uniform(0,0.5))   # เสียงเด็ก ๆ ไกล ๆ
        continue
    if bg=='construct':
        amb[i0:i1]+=0.012*lp(lp(nz,25),25)+0.005*np.sin(2*np.pi*5400*tt)*(0.5+0.5*np.sin(2*np.pi*30*tt))
        for q in np.arange(a,b,0.85): xx=X(0.18); add(amb,0.045*np.sin(2*np.pi*rng.uniform(1800,2600)*xx)*np.exp(-xx*35),q+rng.uniform(0,0.3))   # ค้อน/เกรียง
        for q in np.arange(a,b,2.3): xx=X(0.5); add(amb,0.025*lp(rng.normal(0,1,len(xx)),6)*np.sin(np.pi*xx/0.5),q+rng.uniform(0,1))   # ตักทราย
        continue
    if bg=='market':
        amb[i0:i1]+=0.012*lp(nz,8)*(0.7+0.3*np.sin(2*np.pi*0.3*tt))
        for q in np.arange(a,b,0.6): xx=X(0.35); add(amb,0.007*np.sin(2*np.pi*rng.uniform(170,320)*xx)*np.sin(np.pi*xx/0.35),q+rng.uniform(0,0.4))
        continue
    if bg=='party':
        amb[i0:i1]+=0.01*lp(nz,8); crickets(0.003)
        for q in np.arange(a,b,0.5): xx=X(0.3); add(amb,0.008*np.sin(2*np.pi*rng.uniform(160,330)*xx)*np.sin(np.pi*xx/0.3),q+rng.uniform(0,0.3))
        continue
    if bg=='office':
        amb[i0:i1]+=0.006*lp(lp(nz,40),40)+0.003*np.sin(2*np.pi*120*tt)
        for q in np.arange(a+1,b,3.1): xx=X(0.12); add(amb,0.012*np.sin(2*np.pi*1500*xx)*np.exp(-xx*20),q)
        continue
    if bg in('thai_house','newhouse') and not e.get('rain'):
        amb[i0:i1]+=0.01*lp(nz,60)
        for _ in range(int((b-a)/1.8)):
            x=X(0.2); f=2600+rng.uniform(-400,1100); add(amb,0.016*np.sin(2*np.pi*(f+600*np.sin(2*np.pi*22*x))*x)*np.sin(np.pi*x/0.2),rng.uniform(a,b))
        continue
    if bg=='leak_room':
        amb[i0:i1]+=0.02*lp(nz,4)+0.01*lp(lp(nz,20),20)
        for q in np.arange(a,b,1.1): xx=X(0.12); add(amb,0.05*np.sin(2*np.pi*(1300-500*xx/0.12)*xx)*np.exp(-xx*40),q+rng.uniform(0,0.4))
        continue
    if bg=='thai_kitchen':
        amb[i0:i1]+=0.008*lp(nz,30)
        for q in np.arange(a,b,0.13): xx=X(0.03); add(amb,0.02*rng.normal(0,1,len(xx))*np.exp(-xx*120),q+rng.uniform(0,0.1))
        continue
    if bg=='airport':
        amb[i0:i1]+=0.02*lp(lp(nz,12),12)*(0.8+0.2*np.sin(2*np.pi*0.3*tt))
        for q in np.arange(a,b,0.7): xx=X(0.4); add(amb,0.006*np.sin(2*np.pi*rng.uniform(160,260)*xx)*np.sin(np.pi*xx/0.4),q+rng.uniform(0,0.3))
        continue
    if bg=='cabin': amb[i0:i1]+=0.035*lp(lp(nz,30),30)+0.02*np.sin(2*np.pi*90*tt); continue
    if bg=='dorm_s':
        amb[i0:i1]+=0.006*lp(lp(nz,40),40)
        if tod in('night','predawn'):
            for q in np.arange(a,b,0.5): xx=X(0.08); add(amb,0.006*np.sin(2*np.pi*4300*xx)*np.exp(-xx*30),q)
        continue
    if bg in('pepper_field','field_shade'):
        amb[i0:i1]+=0.016*lp(lp(nz,25),25)*(0.6+0.4*np.sin(2*np.pi*0.25*tt))+(0.007*np.sin(2*np.pi*5600*tt)*(0.5+0.5*np.sin(2*np.pi*28*tt)) if tod=='hot' else 0)
        for q in np.arange(a,b,1.3): xx=X(0.15); add(amb,0.03*lp(rng.normal(0,1,len(xx)),3)*np.exp(-xx*25),q+rng.uniform(0,0.8))   # เสียงเด็ดพริก/วางตะกร้า
        continue
    if bg=='greenhouse': amb[i0:i1]+=0.012*np.sin(2*np.pi*110*tt)+0.012*lp(nz,4)+0.006*np.sin(2*np.pi*4800*tt)*(np.sin(2*np.pi*22*tt)>0.5)
    elif bg=='room':
        amb[i0:i1]+=0.006*lp(lp(nz,40),40)   # room tone (soft, dark)
        if tod in ('night','late'): amb[i0:i1]+=0.004*lp(lp(nz,12),12)*(0.5+0.5*np.sin(2*np.pi*0.15*tt))  # soft wind
    elif bg in ('van_in','van_out'): amb[i0:i1]+=0.05*np.sin(2*np.pi*48*tt)*(1+0.2*np.sin(2*np.pi*0.7*tt))+0.05*lp(nz,30)
    elif bg in ('orchard','lunch','yard'):
        amb[i0:i1]+=0.014*lp(nz,60)
        for _ in range(int((b-a)/1.6)):
            x=X(0.2); f=2600+rng.uniform(-400,1100); add(amb,0.022*np.sin(2*np.pi*(f+600*np.sin(2*np.pi*22*x))*x)*np.sin(np.pi*x/0.2),rng.uniform(a,b))
        if bg=='lunch': amb[i0:i1]+=0.009*np.sin(2*np.pi*5200*tt)*(0.5+0.5*np.sin(2*np.pi*33*tt))
        if bg=='yard': amb[i0:i1]+=0.006*np.sin(2*np.pi*4100*tt)*(np.sin(2*np.pi*15*tt)>0.6)
    elif bg in ('bowl','noodle_shop','shop'):
        amb[i0:i1]+=0.010*lp(nz,8)*(0.7+0.3*np.sin(2*np.pi*0.3*tt))
        if bg=='bowl':
            for q in np.arange(a,b,0.09): xx=X(0.05); add(amb,0.025*np.sin(2*np.pi*rng.uniform(250,700)*xx)*np.exp(-xx*70),q+rng.uniform(0,0.06))
        if bg=='noodle_shop':
            for q in np.arange(a,b,1.3): xx=X(0.25); add(amb,0.02*np.sin(2*np.pi*rng.uniform(900,1400)*xx)*np.exp(-xx*18),q+rng.uniform(0,0.5))
    elif bg in ('counter',):
        amb[i0:i1]+=0.006*lp(lp(nz,30),30)
    elif bg in ('sky_travel','kor_land'):
        amb[i0:i1]+=0.02*lp(lp(nz,20),20)+0.02*np.sin(2*np.pi*95*tt)*(0.5+0.5*np.sin(2*np.pi*0.2*tt))*(bg=='sky_travel')
    elif bg=='home_front' or (bg=='home' and tod!='night'):
        amb[i0:i1]+=0.012*lp(nz,60)
        for _ in range(int((b-a)/1.4)):
            x=X(0.2); f=2600+rng.uniform(-400,1100); add(amb,0.02*np.sin(2*np.pi*(f+600*np.sin(2*np.pi*22*x))*x)*np.sin(np.pi*x/0.2),rng.uniform(a,b))
    elif bg=='home':  # คืนบ้านอีสาน: จิ้งหรีด กบ พัดลม
        amb[i0:i1]+=0.0025*(nz-lp(nz,2))*(np.sin(2*np.pi*16*tt)>0.5)*(np.sin(2*np.pi*0.4*tt)>0.3)+0.008*lp(nz,25)
        for q in np.arange(a,b,0.9): x=X(0.12); add(amb,0.02*np.sin(2*np.pi*(380-120*x)*x)*np.exp(-x*25),q+rng.uniform(0,0.3))
# เอฟเฟกต์
x=X(0.14); beep=0.14*np.sin(2*np.pi*1760*x)*np.minimum(1,(0.14-x)/0.02)
ring=[piano(NOTE(m),0.5,0.12) for m in (76,83,81,79)]
x=X(0.35); buzz=0.12*np.sin(2*np.pi*170*x)*(np.sin(2*np.pi*30*x)>0)
x=X(0.12); pop=0.16*np.sin(2*np.pi*(700+1500*x)*x)*np.exp(-x*20)
x=X(0.35); thud=0.35*np.sin(2*np.pi*90*x)*np.exp(-x*14)+0.15*rng.normal(0,1,len(x))*np.exp(-x*30)
x=X(1.6); chime=sum(0.05*np.exp(-x*2.5)*np.sin(2*np.pi*f*x) for f in (784,988,1175))
x=X(1.8); creak=0.06*np.sin(2*np.pi*(240+80*np.sin(2*np.pi*3*x))*x)*np.sin(np.pi*x/1.8)
x=X(2.5); wind=0.06*lp(rng.normal(0,1,len(x)),80)*np.sin(np.pi*x/2.5)
x=X(1.0); engine=0.09*np.sin(2*np.pi*65*x)+0.03*np.sin(2*np.pi*130*x)
def breath(dur=1.2,amp=0.05):
    x=X(dur); return amp*lp(rng.normal(0,1,len(x)),5)*np.sin(np.pi*x/dur)**2
for e in tl:
    a,b=e['t0'],e['t1']; f=e.get('fx')
    if f=='alarm':
        for q in np.arange(a+0.1,b,0.6): add(sfx,beep,q); add(sfx,beep,q+0.2)
    if f=='ring':
        for q in np.arange(a+0.1,b,1.4):
            for k,r in enumerate(ring): add(sfx,r,q+k*0.16)
    if f=='buzz':
        for q in np.arange(a+0.2,b,0.9): add(sfx,buzz,q)
    if f=='breath':
        for q in np.arange(a,b-0.6,1.7): add(sfx,breath(1.3,0.04),q)
    if f=='sob':
        for q in np.arange(a+0.3,b-0.5,1.1): add(sfx,breath(0.5,0.05),q); add(sfx,breath(0.7,0.03),q+0.45)
    if f=='thin_k':
        for q in np.arange(a+0.3,b-0.2,1.1): add(sfx,pop,q); add(sfx,thud*0.25,q+0.6)
    if f=='bigdrop': add(sfx,pop,a+0.6); add(sfx,thud,a+1.3)
    if f=='van':
        for q in np.arange(a,b,1.0): add(sfx,engine,q)
    if f=='door': add(sfx,creak,a+0.1); add(sfx,wind,a+0.6)
    if f=='photo': add(sfx,chime,a+0.2,0.7)
    if f=='tap':
        for q in np.arange(a+0.3,b-0.3,0.13): add(sfx,pop*0.25,q+rng.uniform(0,0.05))
        for q in np.arange(a+0.3,b,(b-a-0.6)/3): add(sfx,chime*0.5,q+0.5)
    if f=='tape': xx=X(0.8); add(sfx,0.05*rng.normal(0,1,len(xx))*np.sin(np.pi*xx/0.8),a+0.3)
    if f=='boil':
        for q in np.arange(a,b,0.07): xx=X(0.05); add(sfx,0.03*np.sin(2*np.pi*rng.uniform(300,900)*xx)*np.exp(-xx*60),q+rng.uniform(0,0.05))
    if f=='scale': add(sfx,beep*0.6,a+1.0); add(sfx,beep*0.6,a+1.25)
    if f=='ding': add(sfx,chime,a+0.1,1.0)
    if f=='chop':
        xx=X(0.9); add(sfx,0.05*lp(rng.normal(0,1,len(xx)),2)*np.sin(np.pi*xx/0.9)*(1+np.sin(2*np.pi*9*xx)),a+0.7)  # ซู้ด
    if f=='pour':
        xx=X(b-a-0.2); add(sfx,0.04*lp(rng.normal(0,1,len(xx)),4)*np.minimum(1,xx/0.3)*np.minimum(1,(b-a-0.2-xx)/0.3),a+0.1)
    if f=='plane':
        xx=X(b-a); add(sfx,(0.05*np.sin(2*np.pi*110*xx)+0.04*lp(rng.normal(0,1,len(xx)),6))*np.sin(np.pi*xx/(b-a)),a)
    if f=='heat': add(sfx,X(0.05)*0+0.08*np.exp(-X(0.05)*90),a+0.1)
def whoosh(d=0.55,amp=0.05):
    xx=X(d); nzz=rng.normal(0,1,len(xx)); env=np.sin(np.pi*xx/d)**2
    k=np.clip((xx/d*28).astype(int)+2,2,30); out=np.zeros(len(xx)); c=np.cumsum(np.insert(nzz,0,0))
    idx=np.arange(len(xx)); lo=np.maximum(0,idx-k); out=(c[idx+1]-c[lo])/(idx+1-lo)
    return amp*(nzz*0.25+out)*env
popup=0.08*np.sin(2*np.pi*(900+2600*X(0.09))*X(0.09))*np.exp(-X(0.09)*30)
import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import script as SC
DIEG=getattr(SC,'DIEGETIC',False)   # True = ใช้เฉพาะเสียงที่เกิดจริงในฉาก (ไม่มีเสียงวูบ/ป๊อป/ไรเซอร์/ฮิต)
if DIEG:
    whoosh=lambda d=0.55,amp=0.05: np.zeros(int(d*sr)); popup=popup*0
prev=None
for e in tl:
    si_,bi_=map(int,e['key'].split('_')); bb=SC.SCENES[si_]['beats'][bi_]
    if bb.get('pop'): add(sfx,popup*1.3,e['t0']+0.12); add(sfx,whoosh(0.3,0.04),e['t0'])
    if bb.get('notif') or bb.get('phonevid'): add(sfx,whoosh(0.35,0.05),e['t0'])
    sid=e.get('scene','')
    if prev is not None and sid!=prev and e['t0']>0.5: add(sfx,whoosh(0.55,0.015 if getattr(SC,'DRAMA',False) else 0.05),e['t0']-0.3)
    prev=sid
    if e.get('cap'): add(sfx,popup,e['t0']+0.05)
    if e.get('say') and not getattr(SC,'DRAMA',False): add(sfx,popup*0.5,e['t0'])
    if any('to' in v for v in bb.get('st',{}).values()):
        for q in np.arange(e['t0']+0.1,e['t1']-0.1,0.42): xx=X(0.09); add(sfx,0.05*lp(rng.normal(0,1,len(xx)),3)*np.exp(-xx*35),q)
    if e.get('shock'): add(sfx,whoosh(0.35,0.07),e['t0'])
    f2=e.get('fx'); a,b=e['t0'],e['t1']
    if bb.get('snap'): add(sfx,whoosh(0.22,0.07),a); add(sfx,thud*0.35,a+0.08)
    if f2=='record': xx=X(0.5); add(sfx,0.12*np.sin(2*np.pi*(1400-2200*xx)*xx)*np.exp(-xx*5)+0.04*rng.normal(0,1,len(xx))*np.exp(-xx*8),a)
    if f2=='heartbeat':
        for q in np.arange(a+0.1,b-0.2,0.8): add(sfx,thud*0.6,q); add(sfx,thud*0.4,q+0.22)
    if f2 in('bills','thought_money'):
        for q in np.arange(a+0.1,b-0.1,0.18): xx=X(0.12); add(sfx,0.03*lp(rng.normal(0,1,len(xx)),2)*np.exp(-xx*25),q+rng.uniform(0,0.08))
        add(sfx,chime*0.6,a+0.1)
    if f2=='shatter':
        xx=X(1.0); add(sfx,0.2*rng.normal(0,1,len(xx))*np.exp(-xx*6)*(1+np.sin(2*np.pi*3000*xx)),a); add(sfx,thud,a)
    if f2=='vanish': xx=X(b-a); add(sfx,0.06*np.sin(2*np.pi*(600-400*xx/(b-a))*xx)*np.exp(-xx*0.8),a)
    if f2=='bump': add(sfx,thud*0.8,a+0.05)
    if f2=='lighton': add(sfx,beep*0.4,a+0.05)
    if f2=='rain': xx=X(b-a); add(sfx,0.05*lp(rng.normal(0,1,len(xx)),3),a)
    if f2=='clockspin':
        for q in np.arange(a,b,0.12): add(sfx,pop*0.2,q)
    if f2=='tally':
        for q in np.arange(a+0.1,b,0.07): add(sfx,pop*0.12,q)
    if SC.SCENES[si_].get('montage') and bi_==0 and e is not None:
        mt=SC.SCENES[si_].get('mt',1.0)
        for q in np.arange(a+mt,b,mt): add(sfx,whoosh(0.25,0.04),q-0.1)
    if f2=='growl': xx=X(1.0); add(sfx,0.12*np.sin(2*np.pi*(90+30*np.sin(2*np.pi*6*xx))*xx)*np.sin(np.pi*xx/1.0)*(0.6+0.4*np.sin(2*np.pi*13*xx)),a+0.1)
    if f2=='treasure': add(sfx,chime*1.3,a+0.05); add(sfx,chime*0.8,a+0.5); add(sfx,whoosh(0.6,0.06),a)
    if f2=='memory': add(sfx,chime*0.5,a+0.1)
    if f2=='heat': xx=X(b-a); add(sfx,0.03*lp(rng.normal(0,1,len(xx)),12)*(0.6+0.4*np.sin(2*np.pi*3*xx)),a)
    if f2=='heatblast':
        xx=X(1.2); add(sfx,0.14*lp(rng.normal(0,1,len(xx)),6)*np.exp(-xx*2.5),a); add(sfx,thud*0.6,a)
    if f2=='sweatfall':
        for q in np.arange(a,b,0.09): xx=X(0.06); add(sfx,0.05*np.sin(2*np.pi*rng.uniform(900,1600)*xx)*np.exp(-xx*70),q+rng.uniform(0,0.04))
    if f2=='dizzy': xx=X(b-a); add(sfx,0.06*np.sin(2*np.pi*(70+8*np.sin(2*np.pi*0.7*xx))*xx)+0.02*np.sin(2*np.pi*3000*xx)*np.minimum(1,xx/1.0),a)
    if f2 in('snow','winter'):
        for q in np.arange(a,b,1.6): add(sfx,wind*(1.6 if f2=='winter' else 0.6),q)
    if f2=='heaven': add(sfx,chime*1.2,a+0.05); xx=X(b-a); add(sfx,sum(0.02*np.sin(2*np.pi*f*xx) for f in (523,659,784))*np.minimum(1,xx/0.5)*np.minimum(1,(b-a-xx)/0.4),a)
    if f2=='speed':
        for q in np.arange(a,b-0.2,0.45): add(sfx,whoosh(0.4,0.06),q)
    if f2=='leaves': add(sfx,wind,a); add(sfx,wind,a+1.0)
    if f2=='energy':
        for k_,q in enumerate(np.arange(a+0.1,b-0.1,0.35)): xx=X(0.18); add(sfx,0.08*np.sin(2*np.pi*(900-k_*110)*xx)*np.exp(-xx*10),q)
    if f2=='alarm':
        for q in np.arange(a+0.05,b,0.25): add(sfx,beep*0.8,q); add(sfx,beep*0.6,q+0.08)
    ov=bb.get('over')
    if f2=='lightning':
        for q0 in (0.15,0.55):
            xx=X(2.2); add(sfx,0.16*lp(lp(rng.normal(0,1,len(xx)),30),20)*np.exp(-xx*1.4)*(1-np.exp(-xx*8)),a+q0*(b-a)+0.4)
    if ov=='travel' or ov=='search_kr' and False: add(sfx,chime,a+0.4,0.8)
    if ov=='search_kr':
        for q in np.arange(a+0.1,a+2.4,0.1): add(sfx,pop*0.15,q+rng.uniform(0,0.03))
        for k_ in range(3): add(sfx,popup*0.5,a+2.6+k_*0.8)
    if ov=='kphotos':
        for k_ in range(3): add(sfx,whoosh(0.3,0.03),a+k_*(b-a)/3)
    if ov=='calflip':
        for q in np.arange(a+0.55*(b-a)/4,b,(b-a)/4): xx=X(0.35); add(sfx,0.05*lp(rng.normal(0,1,len(xx)),2)*np.sin(np.pi*xx/0.35),q)
    if ov=='docs':
        for k_ in range(5): add(sfx,pop*0.4,a+0.6+k_*(b-a-1.5)/5+0.1)
    if ov in('ledger','hangul'):
        for q in np.arange(a+0.3,b-0.4,0.5): xx=X(0.3); add(sfx,0.02*lp(rng.normal(0,1,len(xx)),2)*np.sin(np.pi*xx/0.3)*(1+np.sin(2*np.pi*14*xx)),q)
    if ov in('drawing_b','pocketfold','shoes_cu'): xx=X(0.5); add(sfx,0.04*lp(rng.normal(0,1,len(xx)),3)*np.sin(np.pi*xx/0.5),a+0.05)
    if ov=='mixrice':
        for q in np.arange(a+0.2,b-0.2,0.32): xx=X(0.12); add(sfx,0.04*lp(rng.normal(0,1,len(xx)),3)*np.exp(-xx*18),q)
    if ov in('tray','thaifood','stilllife'): add(sfx,popup,a+0.1)
    if ov in('phonejob','phonephoto','phonekid','oldhouse','lunchbox','drawing'): add(sfx,whoosh(0.35,0.02),a)
    if ov=='phonemsg': add(sfx,chime*0.5,a+0.5)
    if ov=='callin':
        for q in np.arange(a+0.1,b,1.4):
            for k_,r_ in enumerate(ring): add(sfx,r_,q+k_*0.16)
    if f2=='phonedrop': add(sfx,thud*0.9,a+0.8)
    if f2=='lightoff': add(sfx,beep*0.3,a+(b-a)*0.45)
    if f2=='blackout':
        for q in np.arange(a+0.1,b,0.9): add(sfx,thud*0.5,q); add(sfx,thud*0.3,q+0.24)
    if f2=='ambulance':
        xx=X(b-a); add(sfx,0.05*np.sin(2*np.pi*np.cumsum(700+250*np.sign(np.sin(2*np.pi*1.2*xx)))/sr)*np.minimum(1,xx/0.8),a)
        for q in np.arange(a,b,1.0): add(sfx,engine,q)
    if ov=='letter': add(sfx,whoosh(0.4,0.04),a)
    if ov in('snowphone','momphoto'): add(sfx,popup,a+0.1)
    if ov=='phonenight':
        for q in np.arange(a+0.6,b-0.3,1.1): add(sfx,pop*0.3,q)
    if ov=='phonedead': xx=X(0.6); add(sfx,0.08*np.sin(2*np.pi*(500-300*xx)*xx)*np.exp(-xx*3),a+0.3)
    if ov=='wallclock':
        for q in np.arange(a+0.1,b,0.5): add(sfx,pop*0.25,q)
    if ov=='map': add(sfx,popup,a+0.1); add(sfx,chime*0.4,a+0.8)
    if ov=='alarms' and f2!='alarm':
        for q in np.arange(a+0.1,min(b,a+2.0),0.25): add(sfx,pop*0.35,q)
    if ov=='bignum': add(sfx,chime,a+0.05,1.2); add(sfx,thud*0.6,a+0.1)
    if ov in('calc','alarmset'):
        for q in np.arange(a+0.3,a+1.2,0.15): add(sfx,beep*0.25,q)
    if ov=='ledger':
        for q in np.linspace(a+0.2,b-0.4,6): add(sfx,pop*0.5,q)
    if ov=='transfer': add(sfx,chime,a+1.15,0.9)
    if ov=='wings':
        for q in np.arange(a,b,0.25): add(sfx,whoosh(0.2,0.03),q)
    if e.get('fx')=='spicy':
        for q in np.arange(e['t0']+0.1,e['t1'],0.5): add(sfx,0.03*(rng.normal(0,1,int(0.3*sr))-lp(rng.normal(0,1,int(0.3*sr)),2))*np.sin(np.pi*X(0.3)/0.3),q)
if DIEG:
    def rooster(q,g=0.022):
        xx=X(1.3); f=np.interp(xx,[0,0.15,0.35,0.9,1.3],[480,720,820,760,520]); v=np.sin(2*np.pi*np.cumsum(f)/sr)
        v=np.tanh(3*v)*0.5+0.5*np.sin(4*np.pi*np.cumsum(f)/sr); add(amb,g*v*np.minimum(1,xx/0.05)*np.minimum(1,(1.3-xx)/0.3),q)
    def murmur(a,b,g=0.006,every=0.45):
        for q in np.arange(a,b,every): xx=X(0.32); add(amb,g*np.sin(2*np.pi*rng.uniform(140,300)*xx)*(1+0.5*np.sin(2*np.pi*rng.uniform(4,7)*xx))*np.sin(np.pi*xx/0.32),q+rng.uniform(0,0.3))
    def rustle(q,d=0.6,g=0.04): xx=X(d); add(sfx,g*(rng.normal(0,1,len(xx))-lp(rng.normal(0,1,len(xx)),3))*np.sin(np.pi*xx/d)**2,q)
    def clink(q,g=0.035): xx=X(0.35); add(sfx,g*sum(np.sin(2*np.pi*f*xx)*np.exp(-xx*k) for f,k in ((2900,14),(4300,20),(6100,26))),q)
    LS=SC.LAUGH if hasattr(SC,'LAUGH') else {}
    for e in tl:
        a,b=e['t0'],e['t1']; bg=e.get('bg'); tod=e.get('tod'); si_,bi_=map(int,e['key'].split('_')); sc_=SC.SCENES[si_]; bb=sc_['beats'][bi_]
        objs=[o[0] for o in sc_.get('objs',[])]
        if bg=='thai_house' and tod in('dawn','morning') and bi_%3==0: rooster(a+0.6,0.016)
        if 'steamer' in objs:                       # นึ่งข้าวเหนียว: ไอน้ำฟู่ + น้ำเดือด
            xx=X(b-a); add(sfx,0.012*(rng.normal(0,1,len(xx))-lp(rng.normal(0,1,len(xx)),2)),a)
            for q in np.arange(a,b,0.11): xx=X(0.05); add(sfx,0.012*np.sin(2*np.pi*rng.uniform(250,700)*xx)*np.exp(-xx*60),q+rng.uniform(0,0.08))
        if 'tray' in objs and bi_%2==0:            # จานชาม/ช้อนกระทบ
            for q in np.arange(a+0.4,b,2.2): clink(q+rng.uniform(0,0.5),0.02)
        if bg=='construct': murmur(a,b,0.004,0.9)
        if bg=='party':                             # ปิ้งย่าง + จานชาม + คนคุยกัน (ไม่มีเพลง)
            xx=X(b-a); cr=rng.normal(0,1,len(xx))-lp(rng.normal(0,1,len(xx)),2); add(amb,0.010*cr*(rng.random(len(xx))<0.02)*8+0.004*cr,a)
            for q in np.arange(a+0.3,b,1.7): clink(q+rng.uniform(0,0.6),0.018)
            murmur(a,b,0.006,0.35)
        if bg=='market' and bi_ in(1,3,5): rustle(a+0.5,0.7,0.05)   # ถุงพลาสติก
        if bg=='yard_tree':                         # ลมพัดใบไม้
            for q in np.arange(a,b,3.0): rustle(q+rng.uniform(0,1),1.4,0.012)
        if bg=='leak_room' and bi_%4==1: xx=X(3.0); add(amb,0.05*lp(lp(rng.normal(0,1,len(xx)),40),30)*np.exp(-xx*1.2)*(1-np.exp(-xx*3)),a+0.5)   # ฟ้าร้องไกล ๆ
        if bb.get('sigh'): xx=X(1.3); add(sfx,0.05*lp(rng.normal(0,1,len(xx)),4)*np.sin(np.pi*xx/1.3)**2*np.linspace(1,0.3,len(xx)),a+0.4)
        if bb.get('over') in('ledger','hangul','calflip') : rustle(a+0.1,0.45,0.05)   # เปิดสมุด/พลิกหน้า
        # หัวเราะ: เสียงหัวเราะจริงของตัวละครเอง (ไฟล์ laugh_<who>.wav จาก voice_extra.py) ในช็อตที่ไม่มีบทพูด
        if not e.get('say'):
            for who,stv in bb.get('st',{}).items():
                if (stv.get('act')=='laugh' or stv.get('face')=='laugh') and os.path.exists(D+f'laugh_{who}.wav'):
                    w=wave.open(D+f'laugh_{who}.wav'); lg=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
                    add(sfx,lg*0.22,a+0.15+rng.uniform(0,0.3)); break
if getattr(SC,'MINFX',False):          # เหลือเฉพาะเสียงที่จำเป็นต่อเรื่อง
    amb[:]=0; sfx[:]=0
    for e in tl:
        a,b=e['t0'],e['t1']; i0,i1=int(a*sr),min(n,int(b*sr)); L=i1-i0
        if L<=0: continue
        si_,bi_=map(int,e['key'].split('_')); bb=SC.SCENES[si_]['beats'][bi_]; nz=rng.normal(0,1,L)
        if e.get('rain') or e.get('bg')=='leak_room':
            amb[i0:i1]+=0.022*lp(nz,4)+0.012*lp(lp(nz,20),20)                                   # ฝนตก
            for q in np.arange(a,b,1.6): xx=X(0.12); add(amb,0.03*np.sin(2*np.pi*(1300-500*xx/0.12)*xx)*np.exp(-xx*40),q+rng.uniform(0,0.4))   # น้ำหยดลงกะละมัง
        if e.get('fx')=='lightning':
            xx=X(2.2); add(sfx,0.14*lp(lp(rng.normal(0,1,len(xx)),30),20)*np.exp(-xx*1.4)*(1-np.exp(-xx*8)),a+0.4)   # ฟ้าร้อง
        if e.get('fx')=='ding': add(sfx,chime*0.7,a+0.1)                                          # แจ้งเตือนโทรศัพท์ (ข่าววันเดินทาง)
        if bb.get('sigh'): xx=X(1.3); add(sfx,0.05*lp(rng.normal(0,1,len(xx)),4)*np.sin(np.pi*xx/1.3)**2*np.linspace(1,0.3,len(xx)),a+0.4)
        if e.get('fx')=='plane': xx=X(b-a); add(sfx,(0.05*np.sin(2*np.pi*110*xx)+0.05*lp(rng.normal(0,1,len(xx)),6))*np.sin(np.pi*xx/(b-a)),a)   # เครื่องบินขึ้น
        if e.get('fx')=='alarm':                                                                  # นาฬิกาปลุก (ตอนที่ 3)
            for q in np.arange(a+0.1,min(b,a+2.6),0.6): add(sfx,beep,q); add(sfx,beep,q+0.2)
        if e.get('fx')=='clap':                                                                   # เพื่อนปรบมือ
            for q in np.arange(a+0.2,b-0.3,0.09): xx=X(0.05); add(sfx,0.05*rng.uniform(0.5,1)*(rng.normal(0,1,len(xx))-lp(rng.normal(0,1,len(xx)),2))*np.exp(-xx*90),q+rng.uniform(0,0.06))
        if e.get('fx')=='sizzle':                                                                 # หมูกระทะฉ่า
            xx=X(b-a); cr=rng.normal(0,1,len(xx))-lp(rng.normal(0,1,len(xx)),2); add(sfx,(0.012+0.05*(rng.random(len(xx))<0.004))*cr*np.minimum(1,xx/0.3)*np.minimum(1,(b-a-xx)/0.4),a)
        if getattr(SC,'LAUGHFX',False) and not e.get('say'):                                       # หัวเราะจริงของตัวละครในช็อตไม่มีบท
            k_=0
            for who,stv in bb.get('st',{}).items():
                if (stv.get('act')=='laugh' or stv.get('face')=='laugh') and os.path.exists(D+f'laugh_{who}.wav') and k_<3:
                    w=wave.open(D+f'laugh_{who}.wav'); lg=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
                    add(sfx,lg*0.2,a+0.12+k_*0.25+rng.uniform(0,0.15)); k_+=1
        if e.get('fx')=='snore':                                                                  # แจ็คนอนกรน
            for q in np.arange(a+0.2,b-0.6,1.9): xx=X(0.9); add(sfx,0.07*np.sin(2*np.pi*(70+20*np.sin(2*np.pi*35*xx))*xx)*(0.6+0.4*lp(rng.normal(0,1,len(xx)),3))*np.sin(np.pi*xx/0.9)**2,q)
if not getattr(SC,'MINFX',False): amb+=0.006*lp(rng.normal(0,1,n),3)+0.01*lp(lp(rng.normal(0,1,n),25),25)   # MINFX: ไม่ปูเสียงลม/ซ่าตลอดคลิป (ผู้ใช้ขอตัดเสียงซ่า)  # ลมอากาศเบา ๆ ตลอด ไม่ให้มีช่วงเงียบตาย
mus*=np.minimum(1,np.maximum(0,(BODY-t)/1.5)); mus[t>BODY]=0; amb[t>BODY]=0
# ================= ชุดเสียงต้นแบบ (sound_kit) =================
sys.path.insert(0,'/home/user/jiho-Checkin/vdo-by-marn-work/styles'); import sound_kit as K
assert K.SR==sr
KMOOD={'village':('lonely',0.10),'work2':('tense',0.10),'work':('tense',0.10),'low':('lonely',0.22),'warm':('warm',0.22),
       'night':('lonely',0.2),'soft':('lonely',0.2),'hope2':('hope',0.22),'hope':('hope',0.22),'tender':('warm',0.2),'light':('warm',0.1)}
mk=K.Track(DUR); segs_all=[]; cur=None; st0=0
for e in tl:
    m=e.get('music')
    if m and m!=cur:
        if cur: segs_all.append((cur,st0,e['t0']))
        cur=m; st0=e['t0']
segs_all.append((cur,st0,BODY))
krng=np.random.default_rng(11)
for mood,a,b_ in segs_all:
    if mood=='molam': continue                      # งานบุญ: ใช้หมอลำ+แคนเดิมเต็ม ๆ
    km,ga=KMOOD.get(mood,('lonely',0.12)) if mood!='hush' else ('lonely',0.12)
    bar=2.4 if km in('lonely','warm') else (1.8 if km=='tense' else 2.2)
    mel=[]                                          # ทำนองดีดห่าง ๆ บนโน้ตคอร์ด (ไม่ทับเสียงพูดเพราะดนตรีหลบเอง)
    if mood in('low','night','soft','warm','hope2','tender','hush'):
        chs=K.MOODS[km]
        for q in np.arange(a+0.6,b_-1.5,bar*2):
            ch=chs[int((q-a)/bar)%len(chs)]
            for k_,m_ in enumerate(krng.choice(ch[1:],2,replace=False)): mel.append((int(m_)+12,q+k_*bar*0.5))
    K.music_bed(mk,km,a,b_,bar=bar,melody=mel,a=ga)
    if mood in('village','work2','work'): pass
fade=np.minimum(1,np.maximum(0,(BODY-t)/2.5)); mk.b*=fade; mk.b[:,t>BODY]=0
mu=K.Track(DUR); mu.b=mk.b+np.vstack([mus,mus])*1.6
if getattr(SC,'NOMUSIC',False) or os.environ.get('NOMUSIC'): mu.b=mu.b*0   # ไม่มีดนตรี/เพลงทุกชนิด
fxk=K.Track(DUR); fxk.b=np.vstack([sfx,sfx])
am=K.Track(DUR); am.b=np.vstack([amb,amb])*0.8
prev=None; hits=[]
for e in tl:
    sid=e.get('scene','')
    if prev is not None and sid!=prev and e['t0']>0.5 and not DIEG: fxk.add(K.whoosh(0.4,0.09),e['t0']-0.37)   # วูบจบตรงจุดตัดฉาก
    prev=sid
    if e.get('shock'): hits.append(e['t0'])
for mood,a,b_ in segs_all:
    if mood=='low' and a>5: hits.append(a)          # ข่าวร้าย/อารมณ์ดิ่ง = จุดเปลี่ยนอารมณ์
for h in sorted(set(round(x,2) for x in hits)):
    if not DIEG: fxk.add(K.riser(1.2,0.18),h-1.2); fxk.add(K.hit(0.35),h)
if not DIEG: fxk.add(K.thud(0.25),0.05)
if DIEG: hits=[]
print('hits',sorted(hits))
K.VOICE_EQ='highpass=f=110,equalizer=f=200:t=q:w=1:g=-4,equalizer=f=3500:t=q:w=1.2:g=2.5,treble=g=3:f=6500,acompressor=threshold=0.1:ratio=4:attack=3:release=60:makeup=1.6'
VOX=[(D+'v_%s_%s.wav'%tuple(e['key'].split('_')),e['t0']) for e in tl if e['say']]
K.mix(D,DUR,mu,fxk,am,VOX,D+'mix.wav')
lst=D+'parts.txt'; open(lst,'w').write(''.join(f"file '{D}{PARTS}{i}.mp4'\n" for i in range(int(os.environ.get('NPARTS','4')))))
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',lst,'-c','copy',D+'video.mp4'],check=True)
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',D+'video.mp4','-i',D+'mix.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT],check=True)
for _pass in range(2):
  r=subprocess.run(['ffmpeg','-nostats','-i',OUT,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
  I=float([l for l in r.splitlines() if l.strip().startswith('I:')][-1].split()[1]); g=-14.0-I
  if abs(g)>0.3:
    tmp=OUT+'.tmp.mp4'; subprocess.run(['ffmpeg','-y','-loglevel','error','-i',OUT,'-c:v','copy','-af',f'volume={g:.2f}dB,alimiter=limit=0.89:level=disabled','-c:a','aac','-b:a','192k','-movflags','+faststart',tmp],check=True); __import__('os').replace(tmp,OUT)
print('ok',round(I,1),'->',-14)
