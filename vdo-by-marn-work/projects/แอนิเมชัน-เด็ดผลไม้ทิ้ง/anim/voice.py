import subprocess, os, time, json, sys, hashlib
import numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import script as S
D=sys.argv[1]; os.makedirs(D,exist_ok=True)
env=dict(os.environ, SSL_CERT_FILE='/root/.ccr/ca-bundle.crt'); SR=48000
def seg(who,text,k):
    v,r,p=S.VOICES[who]; r+=[0,4,-3][k%3]; p+=[0,3,-2][k%3]
    key=hashlib.md5(f'{v}|{r}|{p}|{text}'.encode()).hexdigest()[:12]; raw=D+f'seg_{key}.mp3'
    if not (os.path.exists(raw) and os.path.getsize(raw)>0):
        for a in range(14):
            rr=subprocess.run(['python3','-m','edge_tts','--proxy',os.environ['HTTPS_PROXY'],'--voice',v,f'--rate={r:+d}%',f'--pitch={p:+d}Hz','--text',text,'--write-media',raw],env=env,capture_output=True,text=True)
            if rr.returncode==0 and os.path.getsize(raw)>0: break
            time.sleep(min(20,2*(a+1)))
        else: raise SystemExit('fail '+text)
        time.sleep(0.7)
    pcm=subprocess.run(['ffmpeg','-loglevel','error','-i',raw,'-af','silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,'+S.EQ[who],'-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
    return np.frombuffer(pcm,np.int16).astype(np.float32)
out={}
n=0
for si,sc in enumerate(S.SCENES):
    for bi,b in enumerate(sc['beats']):
        if 'say' not in b: continue
        who,txt,_=b['say']; parts=[]
        for k,piece in enumerate([x.strip() for x in txt.split('|') if x.strip()]):
            a=seg(who,piece,k); f=min(len(a)//4,240); a[:f]*=np.linspace(0,1,f); a[-f:]*=np.linspace(1,0,f)
            parts+=[a,np.zeros(int(0.16*SR),np.float32)]
        a=np.concatenate(parts[:-1]); a=a/max(1,np.max(np.abs(a)))*0.9*32767
        wav=D+f'v_{si}_{bi}.wav'
        subprocess.run(['ffmpeg','-y','-loglevel','error','-f','s16le','-ar',str(SR),'-ac','1','-i','-','-af','acompressor=threshold=0.15:ratio=3:attack=5:release=80',wav],input=a.astype(np.int16).tobytes(),check=True)
        m=1600; e=[float(np.sqrt(np.mean(a[j:j+m]**2))) for j in range(0,len(a),m)]; mx=max(e) or 1
        out[f'{si}_{bi}']={'dur':len(a)/SR,'env':[x/mx for x in e],'who':who}; n+=1
print('lines',n,'speech',round(sum(v['dur'] for v in out.values()),1))
json.dump(out,open(D+'voice.json','w'))
