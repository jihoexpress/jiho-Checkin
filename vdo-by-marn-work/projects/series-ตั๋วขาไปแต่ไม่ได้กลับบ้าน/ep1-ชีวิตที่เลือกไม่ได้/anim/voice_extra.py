# สร้างเสียงหัวเราะจริงของตัวละครแต่ละตัว (laugh_<who>.wav) ด้วยเสียงเดียวกับบทพูด เพื่อใช้ในช็อตหัวเราะที่ไม่มีบท
import subprocess, os, sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import script as S
D=sys.argv[1]; env=dict(os.environ, SSL_CERT_FILE='/root/.ccr/ca-bundle.crt')
for who,txt in S.LAUGH.items():
    v,r,p=S.VOICES[who]; raw=D+f'laugh_{who}.mp3'
    for _ in range(8):
        rr=subprocess.run(['python3','-m','edge_tts','--proxy',os.environ['HTTPS_PROXY'],'--voice',v,f'--rate={r+15:+d}%',f'--pitch={p+6:+d}Hz','--text',txt,'--write-media',raw],env=env,capture_output=True,timeout=45)
        if rr.returncode==0 and os.path.getsize(raw)>0: break
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',raw,'-af','silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,'+S.EQ[who],'-ar','48000','-ac','1',D+f'laugh_{who}.wav'],check=True)
    print('laugh',who)
