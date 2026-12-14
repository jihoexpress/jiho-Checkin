# แบบเสียง "ผู้บรรยายชายหนุ่ม เล่าแบบคน" (อ้างอิง styles/แบบเสียง-ผู้บรรยายชายหนุ่ม.md) · ใช้แทน anim/voice.py ได้เลย: cp styles/voice_human.py projects/<โปรเจกต์>/anim/voice.py
import subprocess, os, time, json, sys, hashlib, re
import numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import script as S
D=sys.argv[1]; os.makedirs(D,exist_ok=True)
env=dict(os.environ, SSL_CERT_FILE='/root/.ccr/ca-bundle.crt'); SR=48000
def seg(who,text,dr,dp,phone):
    v,r,p=S.VOICES[who]; r+=dr; p+=dp
    key=hashlib.md5(f'{v}|{r}|{p}|{text}'.encode()).hexdigest()[:12]; raw=D+f'seg_{key}.mp3'
    if not (os.path.exists(raw) and os.path.getsize(raw)>0):
        for a in range(int(os.environ.get('VTRIES','16'))):
            try: rr=subprocess.run(['python3','-m','edge_tts','--proxy',os.environ['HTTPS_PROXY'],'--voice',v,f'--rate={r:+d}%',f'--pitch={p:+d}Hz','--text',text,'--write-media',raw],env=env,capture_output=True,timeout=45)
            except subprocess.TimeoutExpired: continue
            if rr.returncode==0 and os.path.exists(raw) and os.path.getsize(raw)>0: break
            time.sleep(min(20,2*(a+1)))
        else:
            if os.environ.get('VSKIP'): MISS.append(text); return None
            raise SystemExit('fail '+text)
        time.sleep(0.6)
    af='atempo=%s,'%getattr(S,'TEMPO',1.0)+'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,'+S.EQ[who]
    if phone: af+=',highpass=f=320,lowpass=f=3600,acompressor=threshold=0.2:ratio=4'
    pcm=subprocess.run(['ffmpeg','-loglevel','error','-i',raw,'-af',af,'-f','s16le','-ar',str(SR),'-ac','1','-'],capture_output=True).stdout
    return np.frombuffer(pcm,np.int16).astype(np.float32)
out={}; MISS=[]
for si,sc in enumerate(S.SCENES):
    for bi,b in enumerate(sc['beats']):
        if 'say' not in b: continue
        who,txt,_=b['say']; parts=[]
        for piece in [x.strip() for x in txt.split('|') if x.strip()]:
            if piece.startswith('~'): parts.append(np.zeros(int(float(piece[1:])*SR),np.float32)); continue
            m=re.match(r'\{(-?\d+),(-?\d+)\}(.*)',piece); dr,dp,tx=(int(m[1]),int(m[2]),m[3]) if m else (0,0,piece)
            if getattr(S,'HUMAN',False):                     # ทำนองแบบคนเล่า: วลีแรกสูงขึ้นนิด วลีสุดท้ายลดเสียงและช้าลง (เสียงตกท้ายประโยค)
                pcs=[x for x in txt.split('|') if x.strip() and not x.strip().startswith('~')]
                k=sum(1 for p in parts if p.dtype==np.float32 and p.size and p.any()); last=(k==len(pcs)-1)
                jr=np.random.default_rng(int(hashlib.md5(tx.encode()).hexdigest()[:6],16)); dr+=int(jr.integers(-2,3)); dp+=int(jr.integers(-2,3))
                if k==0 and len(pcs)>1: dp+=3; dr+=2
                if last: dp-=3; dr-=3
            a=seg(who,tx,dr,dp,sc.get('phone') or b.get('tel'))
            if a is None: parts=None; break
            f=min(len(a)//4,240); a[:f]*=np.linspace(0,1,f); a[-f:]*=np.linspace(1,0,f)
            rg=np.random.default_rng(len(parts)+si*31+bi); a=a*rg.uniform(0.85,1.0)   # ความดังแต่ละวลีไม่เท่ากันแบบคนพูด
            parts+=[a,np.zeros(int(getattr(S,'PIECE_GAP',0.2)*rg.uniform(0.6,1.5)*SR),np.float32)]
        if parts is None: print('miss',si,bi,flush=True); continue
        a=np.concatenate(parts[:-1] if len(parts)>1 else parts)
        if getattr(S,'HUMAN',False) and who=='nar':          # หายใจเข้าเบา ๆ ก่อนเริ่มพูด (นอยส์กรองย่าน 1-5 kHz)
            br=np.random.default_rng(si*7+bi).standard_normal(int(0.32*SR)).astype(np.float32)
            br=np.convolve(br,np.ones(6)/6,'same')-np.convolve(br,np.ones(60)/60,'same'); br*=np.sin(np.linspace(0,np.pi,br.size))**2
            br=br/np.max(np.abs(br))*np.max(np.abs(a))*0.05; a=np.concatenate([br,np.zeros(int(0.07*SR),np.float32),a])
        if b.get('sing'):                                   # ร้องเพลง (ไม่มีดนตรีประกอบ): ลากเสียง + สั่นเสียง ; 'off' = ร้องเพี้ยนแบบแจ็ค
            fl={'off':'vibrato=f=2.2:d=0.75,vibrato=f=6:d=0.25,aecho=0.8:0.7:70:0.25','nice':'vibrato=f=5.2:d=0.16,aecho=0.8:0.6:55:0.18'}[b['sing']]
            a=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',fl,'-f','f32le','-'],input=a.astype(np.float32).tobytes(),capture_output=True).stdout,np.float32).copy()
        a=a/max(1,np.max(np.abs(a)))*0.9*32767
        wav=D+f'v_{si}_{bi}.wav'
        subprocess.run(['ffmpeg','-y','-loglevel','error','-f','s16le','-ar',str(SR),'-ac','1','-i','-','-af',('acompressor=threshold=0.2:ratio=2:attack=8:release=120' if getattr(S,'HUMAN',False) else 'acompressor=threshold=0.15:ratio=3:attack=5:release=80'),wav],input=a.astype(np.int16).tobytes(),check=True)
        m=1600; e=[float(np.sqrt(np.mean(a[j:j+m]**2))) for j in range(0,len(a),m)]; mx=max(e) or 1
        out[f'{si}_{bi}']={'dur':len(a)/SR,'env':[x/mx for x in e],'who':who}
        print('ok',si,bi,who,round(len(a)/SR,1),flush=True)
print('MISSING',len(MISS)) if MISS else None
print('lines',len(out),'speech',round(sum(v['dur'] for v in out.values()),1))
json.dump(out,open(D+'voice.json','w'))
