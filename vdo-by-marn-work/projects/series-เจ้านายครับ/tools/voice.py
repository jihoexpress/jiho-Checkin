import subprocess, os, time, json, sys, importlib, hashlib
import numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); L=importlib.import_module(sys.argv[1]).LINES; D=sys.argv[2]
env=dict(os.environ, SSL_CERT_FILE='/root/.ccr/ca-bundle.crt')
# 3 เสียงไม่ซ้ำกัน: มีนา=หญิงไทย · มินซู=ชายเกาหลี (พูดเกาหลี + ไทยสำเนียงเกาหลี) · จีฮุน=ชายไทย
V={'mina':('th-TH-PremwadeeNeural',4,4),'minsu':('ko-KR-HyunsuMultilingualNeural',-4,-2),'jihun':('th-TH-NiwatNeural',6,6)}
EQ={'mina':'highpass=f=90,equalizer=f=3000:t=q:w=1:g=2','minsu':'highpass=f=70,equalizer=f=150:t=q:w=1:g=2','jihun':'highpass=f=80,equalizer=f=2500:t=q:w=1:g=1.5'}
V.update(getattr(importlib.import_module(sys.argv[1]),'VOICES',{})); EQ.update(getattr(importlib.import_module(sys.argv[1]),'EQ',{}))
SR=48000
def seg(who,text,dr,dp):
    v,r,p=V[who]; r+=dr; p+=dp
    key=hashlib.md5(f'{v}|{r}|{p}|{text}'.encode()).hexdigest()[:12]; raw=D+f'seg_{key}.mp3'
    if not (os.path.exists(raw) and os.path.getsize(raw)>0):
        for k in range(6):
            rr=subprocess.run(['python3','-m','edge_tts','--proxy',os.environ['HTTPS_PROXY'],'--voice',v,f'--rate={r:+d}%',f'--pitch={p:+d}Hz','--text',text,'--write-media',raw],env=env,capture_output=True,text=True)
            if rr.returncode==0 and os.path.getsize(raw)>0: break
            time.sleep(3*(k+1))
        else: raise SystemExit('fail '+text)
        time.sleep(0.8)
    pcm=subprocess.run(['ffmpeg','-loglevel','error','-i',raw,'-af','silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,'+EQ[who],'-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
    return np.frombuffer(pcm,np.int16).astype(np.float32)
out=[]
for i,l in enumerate(L):
    who=l[0]; parts=[]
    for text,dr,dp,pause in l[1]:
        if text=='(หายใจ)':
            rng=np.random.default_rng(i); m=int(0.28*SR); x=np.arange(m)/SR
            b=np.convolve(rng.normal(0,1,m),np.ones(12)/12,'same')*np.sin(np.pi*x/0.28)**2*900
            parts+=[b.astype(np.float32),np.zeros(int(pause*SR),np.float32)]; continue
        a=seg(who,text,dr,dp); fade=min(len(a)//4,240); a[:fade]*=np.linspace(0,1,fade); a[-fade:]*=np.linspace(1,0,fade)
        parts+= [a, np.zeros(int(pause*SR),np.float32)]
    a=np.concatenate(parts); a=a/max(1,np.max(np.abs(a)))*0.9*32767
    wav=D+f'l{i}.wav'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','s16le','-ar',str(SR),'-ac','1','-i','-','-af','acompressor=threshold=0.15:ratio=3:attack=5:release=80',wav],input=a.astype(np.int16).tobytes(),check=True)
    n=1600; env_=[float(np.sqrt(np.mean(a[j:j+n]**2))) for j in range(0,len(a),n)]; m=max(env_) or 1
    out.append({'who':who,'dur':len(a)/SR,'env':[e/m for e in env_]}); print(i,who,round(len(a)/SR,2))
json.dump(out,open(D+'voice.json','w'))
