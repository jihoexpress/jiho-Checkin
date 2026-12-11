import subprocess, os, time, json, sys, importlib
sys.path.insert(0,os.path.dirname(__file__)); L=importlib.import_module(sys.argv[1]).LINES; D=sys.argv[2]
env=dict(os.environ, SSL_CERT_FILE='/root/.ccr/ca-bundle.crt')
V={'mina':('th-TH-PremwadeeNeural','+4%','+6Hz'),'minsu':('th-TH-NiwatNeural','-6%','-6Hz'),'jihun':('th-TH-NiwatNeural','+8%','+8Hz')}
out=[]
for i,l in enumerate(L):
    who,t=l[0],l[1]; v,r,p=V[who]; raw=D+f'l{i}.mp3'
    if not (os.path.exists(raw) and os.path.getsize(raw)>0):
        for k in range(6):
            rr=subprocess.run(['python3','-m','edge_tts','--proxy',os.environ['HTTPS_PROXY'],'--voice',v,f'--rate={r}',f'--pitch={p}','--text',t,'--write-media',raw],env=env,capture_output=True,text=True)
            if rr.returncode==0 and os.path.getsize(raw)>0: break
            time.sleep(3*(k+1))
        else: raise SystemExit('fail %d'%i)
        time.sleep(1)
    wav=D+f'l{i}.wav'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',raw,'-af','silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,highpass=f=80,aecho=0.8:0.3:20:0.05','-ar','48000','-ac','1',wav],check=True)
    d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',wav]))
    # loudness envelope for lip-sync (per 1/30 s)
    pcm=subprocess.run(['ffmpeg','-loglevel','error','-i',wav,'-f','s16le','-ac','1','-ar','48000','-'],capture_output=True).stdout
    import numpy as np; a=np.frombuffer(pcm,np.int16).astype(float); n=1600
    env_=[float(np.sqrt(np.mean(a[j:j+n]**2))) for j in range(0,len(a),n)]; m=max(env_) or 1
    out.append({'who':who,'dur':d,'env':[e/m for e in env_]}); print(i,who,round(d,2))
json.dump(out,open(D+'voice.json','w'))
