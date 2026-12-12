# ผสมเสียงละคร: บทพูด + ดนตรีเปียโน/เชลโล่สังเคราะห์ตามอารมณ์ (ลดเสียงตอนพูด) + เสียงบรรยากาศตามฉาก + เอฟเฟกต์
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
# ช่วงเพลงจากคีย์ music ใน beat (ต่อเนื่องจนกว่าจะเปลี่ยน, 'stop' = เงียบ)
segs=[]; cur=None; st0=0
for e in tl:
    m=e.get('music')
    if m and m!=cur:
        if cur and cur!='stop': segs.append((cur,st0,e['t0']))
        cur=m; st0=e['t0']
if cur and cur!='stop': segs.append((cur,st0,BODY))
for mood,a,b in segs:
    M=MOODS.get(mood,MOODS['soft']); beat=60/M['bpm']; k=0; s=a; buf=np.zeros(n)
    while s<b-0.3:
        ch=M['ch'][(k//8)%4]; bar=k%8
        if bar==0:
            add(buf,piano(NOTE(ch[0]-12),3.5,0.07),s)
            if M.get('cello'): add(buf,cello(NOTE(ch[0]-12),beat*8+0.5,0.022),s)
        if M.get('pulse'): add(buf,piano(NOTE(ch[0]-12),0.6,0.035),s)
        if not M.get('sparse') or bar%2==0: add(buf,piano(NOTE(ch[1+(bar%3)]),2.4,0.038),s+beat*0.5)
        if bar in (2,5) : add(buf,piano(NOTE(ch[3]+12),2.2,0.028),s)
        if bar==0:
            xx=X(beat*8+0.6); pad=sum(np.sin(2*np.pi*NOTE(m)*xx*(1+dt)) for m in ch[1:] for dt in (-0.003,0.003))
            pad=lp(pad,30)*np.minimum(1,xx/1.2)*np.minimum(1,(beat*8+0.6-xx)/1.2)*0.006; add(buf,pad,s)
            add(buf,piano(NOTE(ch[0]-24),beat*8,0.05)*1.0,s); add(buf,cello(NOTE(ch[0]-24),beat*8,0.018),s)
        if mood in ('light','work','hope') :
            xx=X(0.09); add(buf,0.012*(rng.normal(0,1,len(xx))-lp(rng.normal(0,1,len(xx)),2))*np.exp(-xx*45),s+beat*0.5)
        s+=beat; k+=1
    i0,i1=int(a*sr),min(n,int(b*sr)); L=i1-i0
    if L>0:
        fade=np.minimum(1,np.minimum(np.arange(L)/(sr*1.2),(L-np.arange(L))/(sr*1.0))); buf[i0:i1]*=fade*M['amp']; buf[:i0]=0; buf[i1:]=0
    mus+=buf
# บรรยากาศตามฉาก
for e in tl:
    a,b=e['t0'],e['t1']; i0,i1=int(a*sr),min(n,int(b*sr)); L=i1-i0
    if L<=0: continue
    tt=t[i0:i1]; nz=rng.normal(0,1,L); bg=e.get('bg'); tod=e.get('tod')
    if 'ปิด' in e.get('scene',''): continue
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
prev=None
for e in tl:
    si_,bi_=map(int,e['key'].split('_')); bb=SC.SCENES[si_]['beats'][bi_]
    if bb.get('pop'): add(sfx,popup*1.3,e['t0']+0.12); add(sfx,whoosh(0.3,0.04),e['t0'])
    if bb.get('notif') or bb.get('phonevid'): add(sfx,whoosh(0.35,0.05),e['t0'])
    sid=e.get('scene','')
    if prev is not None and sid!=prev and e['t0']>0.5: add(sfx,whoosh(),e['t0']-0.3)
    prev=sid
    if e.get('cap'): add(sfx,popup,e['t0']+0.05)
    if e.get('say'): add(sfx,popup*0.3,e['t0'])
    if e.get('shock'): add(sfx,whoosh(0.35,0.07),e['t0'])
    if e.get('fx')=='spicy':
        for q in np.arange(e['t0']+0.1,e['t1'],0.5): add(sfx,0.03*(rng.normal(0,1,int(0.3*sr))-lp(rng.normal(0,1,int(0.3*sr)),2))*np.sin(np.pi*X(0.3)/0.3),q)
mus*=np.minimum(1,np.maximum(0,(BODY-t)/1.5)); mus[t>BODY]=0; amb[t>BODY]=0
bed=mus*0.75+amb+sfx; bed=bed/np.max(np.abs(bed))*0.30
wv=wave.open(D+'bed.wav','wb'); wv.setnchannels(1); wv.setsampwidth(2); wv.setframerate(sr); wv.writeframes(np.int16(bed*32767).tobytes()); wv.close()
ins=['-i',D+'bed.wav']; fl=[]; k=0
for e in tl:
    if e['say']:
        si,bi=e['key'].split('_'); ins+=['-i',D+f'v_{si}_{bi}.wav']; k+=1; fl.append(f'[{k}:a]highpass=f=85,bass=g=2:f=140,equalizer=f=300:t=q:w=1.2:g=-1,equalizer=f=3200:t=q:w=1.5:g=2.5,treble=g=4:f=6000,acompressor=threshold=0.1:ratio=3.5:attack=4:release=60:makeup=1.5,adelay={int(e["t0"]*1000)}:all=1[v{k}]')
fc=';'.join(fl)+';'+''.join(f'[v{i}]' for i in range(1,k+1))+f'amix=inputs={k}:normalize=0,aecho=0.8:0.4:18|31:0.04|0.025,apad=whole_dur={DUR}[vo];[vo]asplit[a][b];[0:a][a]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=500[bd];[bd][b]amix=inputs=2:normalize=0,acompressor=threshold=0.12:ratio=2.5:attack=10:release=200:makeup=2,loudnorm=I=-14:TP=-1.5:LRA=11,aformat=channel_layouts=stereo[o]'
subprocess.run(['ffmpeg','-y','-loglevel','error']+ins+['-filter_complex',fc,'-map','[o]','-t',str(DUR),'-ar','48000',D+'mix.wav'],check=True)
lst=D+'parts.txt'; open(lst,'w').write(''.join(f"file '{D}{PARTS}{i}.mp4'\n" for i in range(4)))
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',lst,'-c','copy',D+'video.mp4'],check=True)
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',D+'video.mp4','-i',D+'mix.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT],check=True)
for _pass in range(2):
  r=subprocess.run(['ffmpeg','-nostats','-i',OUT,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
  I=float([l for l in r.splitlines() if l.strip().startswith('I:')][-1].split()[1]); g=-14.0-I
  if abs(g)>0.3:
    tmp=OUT+'.tmp.mp4'; subprocess.run(['ffmpeg','-y','-loglevel','error','-i',OUT,'-c:v','copy','-af',f'volume={g:.2f}dB,alimiter=limit=0.89:level=disabled','-c:a','aac','-b:a','192k','-movflags','+faststart',tmp],check=True); __import__('os').replace(tmp,OUT)
print('ok',round(I,1),'->',-14)
