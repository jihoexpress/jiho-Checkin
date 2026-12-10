import numpy as np, wave, json, subprocess
D='/tmp/claude-0/s/151178711689/scratchpad/render/story/'
tl=json.load(open(D+'timeline.json')); starts=tl['starts']; DUR=tl['dur']; BE=tl['body_end']
sr=48000; n=int(sr*DUR); t=np.arange(n)/sr; rng=np.random.default_rng(2)
mus=np.zeros(n)
def pluck(fq,st,dur=0.5,amp=0.1):
    i0=int(st*sr); i1=min(n,i0+int(dur*sr)); x=np.arange(i1-i0)/sr
    mus[i0:i1]+=amp*np.exp(-x*9)*(np.sin(2*np.pi*fq*x)+0.25*np.sin(4*np.pi*fq*x))
# playful pizzicato: chord progression C-Am-F-G, 112 bpm eighths
bpm=112; e=60/bpm/2
prog=[[261.6,329.6,392.0],[220.0,261.6,329.6],[174.6,220.0,261.6],[196.0,246.9,293.7]]
mel=[0,2,1,2,0,2,1,2]
k=0; st=0.3
while st<DUR-0.5:
    ch=prog[(k//8)%4]; pluck(ch[mel[k%8]]*2,st,0.35,0.07)
    if k%4==0: pluck(ch[0]/2,st,0.6,0.09)
    st+=e; k+=1
# warm section (scenes 11-12): softer
w=(t>starts[11]-0.6)&(t<BE); mus[w]*=0.7
mus*=np.minimum(1,(DUR-t)/1.5)
sfx=np.zeros(n)
def add(sig,st):
    i0=int(st*sr); i1=min(n,i0+len(sig)); sfx[i0:i1]+=sig[:i1-i0]
x=np.arange(int(0.35*sr))/sr
whistle=0.25*np.sin(2*np.pi*(2600+300*np.sin(2*np.pi*30*x))*x)*np.minimum(1,x/0.02)*np.exp(-x*3)
for k_ in range(3): add(whistle,starts[1]-0.4+0.6*k_)
x=np.arange(int(0.6*sr))/sr; ding=0.3*np.exp(-x*6)*(np.sin(2*np.pi*1318*x)+0.5*np.sin(2*np.pi*1760*x)); add(ding,starts[2]-0.6+1.2)
x=np.arange(int(0.5*sr))/sr; crash=0.35*rng.normal(0,1,len(x))*np.exp(-x*10); add(crash,starts[8]-0.6+0.6)
x=np.arange(int(0.25*sr))/sr; pop=0.25*np.sin(2*np.pi*(600+1600*x)*x)*np.exp(-x*14)
for k_ in range(3): add(pop,starts[9]-0.6+1.5+k_*2.2)
x=np.arange(int(1.2*sr))/sr; sparkle=sum(0.08*np.exp(-x*4)*np.sin(2*np.pi*f*x) for f in (1568,2093,2637)); add(sparkle,starts[6]-0.6+1.0)
bed=mus+sfx; bed=bed/np.max(np.abs(bed))*0.4
wv=wave.open(D+'bed.wav','wb'); wv.setnchannels(1); wv.setsampwidth(2); wv.setframerate(sr); wv.writeframes(np.int16(bed*32767).tobytes()); wv.close()
beats=json.load(open(D+'beats.json')); ins=['-i',D+'bed.wav']; fl=[]
for i,s in enumerate(starts):
    ins+=['-i',D+f'n{i}.wav']; fl.append(f'[{i+1}:a]adelay={int(s*1000)}:all=1[v{i}]')
k=len(starts)
fc=';'.join(fl)+';'+''.join(f'[v{i}]' for i in range(k))+f'amix=inputs={k}:normalize=0,apad=whole_dur={DUR}[vo];[vo]asplit[a][b];[0:a][a]sidechaincompress=threshold=0.03:ratio=5:attack=20:release=500[bd];[bd][b]amix=inputs=2:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11,aformat=channel_layouts=stereo[o]'
subprocess.run(['ffmpeg','-y','-loglevel','error']+ins+['-filter_complex',fc,'-map','[o]','-t',str(DUR),'-ar','48000',D+'mix.wav'],check=True)
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',D+'video.mp4','-i',D+'mix.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',D+'final.mp4'],check=True)
