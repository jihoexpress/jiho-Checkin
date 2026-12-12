# เสียงพากย์แบบ "เหมือนคน": แบ่งวลีสั้น ปรับความเร็ว/ระดับเสียงทีละวลี ใส่เสียงหายใจ เว้นช่วงสั้นไม่เท่ากัน
import subprocess, os, sys, json, numpy as np, time
D=sys.argv[1]; SR=48000; env=dict(os.environ, SSL_CERT_FILE='/root/.ccr/ca-bundle.crt')
LINES=[ # (id, เสียง, [(วลี, rate%, pitchHz, เว้นหลัง)])
 ('n1','th-TH-NiwatNeural',[('ตีสอง...',-8,-6,0.22),('ที่เกาหลี',-2,-10,0.30),('ผมนอนไม่หลับอีกแล้ว',4,-8,0.0)]),
 ('n2','th-TH-NiwatNeural',[('จู่ ๆ',10,0,0.12),('โทรศัพท์ก็สว่างขึ้น',14,-2,0.0)]),
 ('b1','th-TH-NiwatNeural',[('ของจากแม่!',18,14,0.0)]),
 ('n3','th-TH-NiwatNeural',[('กลิ่นบ้าน...',-10,-8,0.25),('มาถึงแล้ว',-4,-12,0.0)]),
]
def tts(t,v,r,p,out):
    for a in range(10):
        q=subprocess.run(['python3','-m','edge_tts','--proxy',os.environ['HTTPS_PROXY'],'--voice',v,f'--rate={r:+d}%',f'--pitch={p:+d}Hz','--text',t,'--write-media',out],env=env,capture_output=True)
        if q.returncode==0 and os.path.getsize(out)>0: return
        time.sleep(2*(a+1))
    raise SystemExit('tts fail')
def pcm(f,af):
    b=subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-af',af,'-f','s16le','-ar',str(SR),'-ac','1','-'],capture_output=True).stdout
    return np.frombuffer(b,np.int16).astype(np.float32)/32768
rng=np.random.default_rng(4)
def breath(d=0.28,a=0.035):
    n=int(d*SR); z=rng.normal(0,1,n); z=np.convolve(z,np.ones(6)/6,'same')-np.convolve(z,np.ones(60)/60,'same'); return a*z*np.sin(np.pi*np.arange(n)/n)**2
out={}
for k,v,ph in LINES:
    parts=[breath()] if k!='b1' else [breath(0.18,0.05)]
    for i,(t,r,p,g) in enumerate(ph):
        f=D+f'{k}_{i}.mp3'
        if not os.path.exists(f): tts(t,v,r,p,f)
        a=pcm(f,'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse')
        a=a*(0.9+0.2*rng.random())   # เน้นหนักเบาไม่เท่ากัน
        parts+=[a,np.zeros(int(g*SR))]
    a=np.concatenate(parts); a=a/np.max(np.abs(a))*0.9
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-',
      '-af','highpass=f=75,equalizer=f=180:t=q:w=1:g=2,equalizer=f=3000:t=q:w=1.5:g=2.5,treble=g=3:f=7000,acompressor=threshold=0.12:ratio=3.5:attack=3:release=70:makeup=1.4,aecho=0.8:0.5:12|19:0.06|0.04',
      D+k+'.wav'],input=a.astype(np.float32).tobytes(),check=True)
    m=1600; e=[float(np.sqrt(np.mean(a[j:j+m]**2))) for j in range(0,len(a),m)]; mx=max(e)
    out[k]=dict(dur=len(a)/SR,env=[x/mx for x in e]); print(k,round(len(a)/SR,2))
json.dump(out,open(D+'voice.json','w'))
