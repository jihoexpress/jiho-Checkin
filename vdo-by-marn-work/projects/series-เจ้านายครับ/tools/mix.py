import numpy as np, wave, json, subprocess, sys, importlib, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
LINES=importlib.import_module(sys.argv[1]).LINES; D=sys.argv[2]; OUT=sys.argv[3]
tl=json.load(open(D+'timeline.json')); starts=tl['starts']; DUR=tl['dur']; BE=tl['body_end']; ST=tl['sting']; INTRO=tl['est']
sr=48000; n=int(sr*DUR); t=np.arange(n)/sr; rng=np.random.default_rng(4)
mus=np.zeros(n)
def tone(fq,st,dur,amp,dec=8,h=0.3,buf=None):
    buf=mus if buf is None else buf; i0=int(st*sr); i1=min(n,i0+int(dur*sr)); x=np.arange(i1-i0)/sr
    buf[i0:i1]+=amp*np.exp(-x*dec)*(np.sin(2*np.pi*fq*x)+h*np.sin(4*np.pi*fq*x))
# bouncy sitcom bed: walking bass + offbeat stabs, 104 bpm, F-Dm-Bb-C
bpm=104; b=60/bpm; prog=[(87.3,[349.2,440,523.3]),(73.4,[293.7,349.2,440]),(58.3,[233.1,293.7,349.2]),(65.4,[261.6,329.6,392])]
k=0; st=0.0
while st<BE:
    root,ch=prog[(k//4)%4]
    tone(root*(1.5 if k%2 else 1),st,b*0.9,0.16,5,0.5)
    for f in ch: tone(f,st+b/2,0.18,0.035,14,0.2)
    st+=b; k+=1
mus*=np.minimum(1,np.maximum(0,(BE-t)/1.0)); mus[t<0.2]=0
sfx=np.zeros(n)
VO=json.load(open(D+'voice.json')); L_dur=lambda i: VO[i]['dur']
def add(sig,st):
    i0=int(st*sr); i1=min(n,i0+len(sig)); sfx[i0:i1]+=sig[:i1-i0]
def X(d): return np.arange(int(d*sr))/sr
x=X(0.25); slap=0.9*rng.normal(0,1,len(x))*np.exp(-x*30)+0.5*np.sin(2*np.pi*90*x)*np.exp(-x*20)
x=X(0.5); boing=0.3*np.sin(2*np.pi*(180+120*np.sin(2*np.pi*12*x))*x)*np.exp(-x*5)
x=X(0.9); slide=0.25*np.sin(2*np.pi*np.cumsum(900-700*x/0.9)/sr)*np.exp(-x*2)
x=X(0.7); ding=lambda f:0.3*np.exp(-x*5)*(np.sin(2*np.pi*f*x)+0.4*np.sin(2*np.pi*f*2.01*x))
x=X(0.6); whoosh=0.2*rng.normal(0,1,len(x))*np.sin(np.pi*x/0.6)
x=X(0.4); swish=0.25*np.sin(2*np.pi*(400+2000*x)*x)*np.exp(-x*6)
add(whoosh,0.1); add(swish,INTRO+0.4)
for i,L in enumerate(LINES):
    ex=L[5]; s=starts[i]
    if ex.get('slap'): add(slap,s-0.2)
    if ex.get('shake'): add(boing,s-0.15)
    if ex.get('q'): add(slide,s+0.1)
    if ex.get('skip'): add(whoosh,s-ex.get('pre',0.2)-1.7); add(ding(1568),s-ex.get('pre',0.2)-1.4)
    if ex.get('bell'): add(ding(1318),s+L_dur(i)-0.2); add(ding(1046),s+L_dur(i)+0.15)
    if ex.get('card'): add(ding(1318),s+0.4); add(ding(1760),s+0.55)
    if ex.get('pop') and not ex.get('slap'): add(swish,s+0.2)
    if ex.get('pop') and ex.get('slap'): add(ding(1046),s+0.9)
add(ding(1568),ST); add(ding(1046),ST+0.35)   # ปิ๊ง-ป่อง
# office room tone + soft keyboard clicks → ฟังเหมือนอยู่ในฉากจริง
amb=np.convolve(rng.normal(0,1,n),np.ones(40)/40,'same')*0.02
for k_ in range(int(DUR*3)):
    st_=rng.uniform(INTRO,BE)
    if rng.random()<0.5: add(0.05*rng.normal(0,1,int(0.012*sr))*np.exp(-np.arange(int(0.012*sr))/sr*300),st_)
amb*=(t<BE)
SETN=getattr(importlib.import_module(sys.argv[1]),'SET','office')
if SETN=='factory':
    amb+=(0.03*np.sin(2*np.pi*60*t)+0.015*np.sin(2*np.pi*120*t))*(t<BE)
    for k_ in range(int(DUR/2.5)): add(0.12*np.sin(2*np.pi*90*X(0.15))*np.exp(-X(0.15)*25),rng.uniform(INTRO,BE))
if SETN=='farm':
    for k_ in range(int(DUR/1.7)):
        x_=X(0.12); add(0.05*np.sin(2*np.pi*(3200+800*np.sin(2*np.pi*40*x_))*x_)*np.sin(np.pi*x_/0.12),rng.uniform(INTRO,BE))
    amb*=0.6
if SETN=='bbq':
    sz=rng.normal(0,1,n); sz=sz-np.convolve(sz,np.ones(8)/8,'same'); amb+=0.025*sz*(1+0.5*np.sin(2*np.pi*0.3*t))*(t<BE)
bed=mus*0.45+sfx+amb; bed=bed/np.max(np.abs(bed))*0.5
wv=wave.open(D+'bed.wav','wb'); wv.setnchannels(1); wv.setsampwidth(2); wv.setframerate(sr); wv.writeframes(np.int16(bed*32767).tobytes()); wv.close()
ins=['-i',D+'bed.wav']; fl=[]
for i,s in enumerate(starts): ins+=['-i',D+f'l{i}.wav']; fl.append(f'[{i+1}:a]adelay={int(s*1000)}:all=1[v{i}]')
k=len(starts)
fc=';'.join(fl)+';'+''.join(f'[v{i}]' for i in range(k))+f'amix=inputs={k}:normalize=0,aecho=0.85:0.5:18|31:0.07|0.04,apad=whole_dur={DUR}[vo];[vo]asplit[a][b];[0:a][a]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=400[bd];[bd][b]amix=inputs=2:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11,aformat=channel_layouts=stereo[o]'
subprocess.run(['ffmpeg','-y','-loglevel','error']+ins+['-filter_complex',fc,'-map','[o]','-t',str(DUR),'-ar','48000',D+'mix.wav'],check=True)
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',D+'video.mp4','-i',D+'mix.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT],check=True)
print('ok')
