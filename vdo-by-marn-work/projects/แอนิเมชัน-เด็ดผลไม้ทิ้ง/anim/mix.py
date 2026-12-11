# ผสมเสียง: บทพูด (ดังสุด) + ดนตรีเบาๆ (ลดเสียงอัตโนมัติตอนมีคนพูด) + เสียงบรรยากาศตามฉาก + เอฟเฟกต์
import numpy as np, wave, json, subprocess, sys
D=sys.argv[1]; OUT=sys.argv[2]
tl=json.load(open(D+'timeline.json')); meta=tl[-1]; tl=tl[:-1]; DUR=meta['dur']; BODY=meta['body']
sr=48000; n=int(sr*DUR); t=np.arange(n)/sr; rng=np.random.default_rng(1)
def X(d): return np.arange(int(d*sr))/sr
mus=np.zeros(n); amb=np.zeros(n); sfx=np.zeros(n)
def add(buf,sig,st):
    i0=int(st*sr); i1=min(n,i0+len(sig))
    if i0<n and i1>i0: buf[i0:i1]+=sig[:i1-i0]
def pluck(f,st,dur=0.9,amp=0.08):
    x=X(dur); add(mus,amp*np.exp(-x*4)*(np.sin(2*np.pi*f*x)+0.3*np.sin(4*np.pi*f*x)+0.1*np.sin(6*np.pi*f*x)),st)
# gentle rural melody: pentatonic (C D E G A), slow guitar-like arpeggio, 84 bpm
pent=[261.6,293.7,329.6,392.0,440.0]; prog=[(130.8,[0,2,3]),(110.0,[4,1,2]),(87.3,[4,0,2]),(98.0,[3,1,4])]
b=60/84; k=0; st=0.0; mel=[0,2,4,3,2,1,2,0]
while st<BODY:
    root,ch=prog[(k//8)%4]
    if k%4==0: pluck(root,st,1.6,0.10)
    pluck(pent[ch[k%3]]*(2 if k%8>3 else 1),st+b/2,0.8,0.045)
    if k%2==0: pluck(pent[mel[(k//2)%8]]*2,st,1.0,0.035)
    st+=b; k+=1
# ambience by scene
def seg_of(e): return e['t0'],e['t1']
for e in tl:
    a,b2=seg_of(e); m=(t>=a)&(t<b2); sc=e['scene']; L=m.sum()
    if L==0: continue
    nz=rng.normal(0,1,L)
    if 'หอพัก' in sc or ('วันเงินเดือน' in sc):  # crickets
        tt=t[m]; amb[m]+=0.02*np.sin(2*np.pi*4200*tt)*(np.sin(2*np.pi*14*tt)>0.6)*(np.sin(2*np.pi*0.7*tt)>-0.2)
    elif 'รถตู้' in sc:
        tt=t[m]; amb[m]+=0.05*np.sin(2*np.pi*55*tt)+0.04*np.convolve(nz,np.ones(60)/60,'same')
    elif 'โรงเรือน' in sc:
        tt=t[m]; amb[m]+=0.015*np.sin(2*np.pi*120*tt)+0.01*nz*0.3
    else:  # birds + light wind
        amb[m]+=0.012*np.convolve(nz,np.ones(30)/30,'same')
        for _ in range(int((b2-a)/1.3)):
            x=X(0.18); f=2800+rng.uniform(-500,900); add(amb,0.03*np.sin(2*np.pi*(f+700*np.sin(2*np.pi*25*x))*x)*np.sin(np.pi*x/0.18),rng.uniform(a,b2))
        if 'กินข้าว' in sc:  # cicadas at noon
            tt=t[m]; amb[m]+=0.012*np.sin(2*np.pi*5200*tt)*(0.5+0.5*np.sin(2*np.pi*35*tt))
# sfx
x=X(0.5); dun=0.35*np.sin(2*np.pi*(220-120*x)*x)*np.exp(-x*5)
x=X(0.12); beep=0.18*np.sin(2*np.pi*1800*x)
x=X(0.18); knock=0.5*rng.normal(0,1,len(x))*np.exp(-x*40)+0.4*np.sin(2*np.pi*140*x)*np.exp(-x*30)
x=X(0.12); pop=0.18*np.sin(2*np.pi*(700+1500*x)*x)*np.exp(-x*20)
x=X(0.35); thud=0.4*np.sin(2*np.pi*90*x)*np.exp(-x*14)+0.2*rng.normal(0,1,len(x))*np.exp(-x*30)
x=X(1.2); chime=sum(0.07*np.exp(-x*3)*np.sin(2*np.pi*f*x) for f in (1046,1318,1568))
x=X(0.6); whoosh=0.15*rng.normal(0,1,len(x))*np.sin(np.pi*x/0.6)
x=X(1.0); engine=0.1*np.sin(2*np.pi*70*x)
for e in tl:
    a,b2=e['t0'],e['t1']; fx=e.get('fx')
    if fx=='alarm':
        for q in np.arange(a,b2,0.5): add(sfx,beep,q); add(sfx,beep,q+0.18)
    if fx=='knock':
        for q in (a+0.1,a+0.4,a+0.7): add(sfx,knock,q)
    if fx in('thin_k','thin_b'):
        for q in np.arange(a+0.3,b2-0.2,0.72): add(sfx,pop,q); add(sfx,thud*0.3,q+0.45)
    if fx=='bigdrop': add(sfx,pop,a+0.8); add(sfx,thud,a+1.6)
    if fx=='van':
        for q in np.arange(a,b2,1.0): add(sfx,engine,q)
    if e.get('cap') or e['key'].endswith('_0'): add(sfx,whoosh,a)
# shock stings on lines where someone is shocked
for e in tl:
    if e.get('shock'): add(sfx,dun,e['t0'])
add(sfx,chime,tl[4]['t0']); add(sfx,chime,BODY-4.4)
mus*=np.minimum(1,np.maximum(0,(BODY-t)/1.5)); mus[t>BODY]=0
bed=mus*0.6+amb+sfx; bed=bed/np.max(np.abs(bed))*0.45
wv=wave.open(D+'bed.wav','wb'); wv.setnchannels(1); wv.setsampwidth(2); wv.setframerate(sr); wv.writeframes(np.int16(bed*32767).tobytes()); wv.close()
VO=json.load(open(D+'voice.json'))
ins=['-i',D+'bed.wav']; fl=[]; k=0
for e in tl:
    if e['say']:
        si,bi=e['key'].split('_'); ins+=['-i',D+f'v_{si}_{bi}.wav']; k+=1; fl.append(f'[{k}:a]adelay={int(e["t0"]*1000)}:all=1[v{k}]')
fc=';'.join(fl)+';'+''.join(f'[v{i}]' for i in range(1,k+1))+f'amix=inputs={k}:normalize=0,aecho=0.85:0.5:16|28:0.05|0.03,apad=whole_dur={DUR}[vo];[vo]asplit[a][b];[0:a][a]sidechaincompress=threshold=0.03:ratio=5:attack=20:release=400[bd];[bd][b]amix=inputs=2:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11,aformat=channel_layouts=stereo[o]'
subprocess.run(['ffmpeg','-y','-loglevel','error']+ins+['-filter_complex',fc,'-map','[o]','-t',str(DUR),'-ar','48000',D+'mix.wav'],check=True)
lst=D+'parts.txt'; open(lst,'w').write(''.join(f"file '{D}part{i}.mp4'\n" for i in range(4)))
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',lst,'-c','copy',D+'video.mp4'],check=True)
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',D+'video.mp4','-i',D+'mix.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT],check=True)
print('ok')
