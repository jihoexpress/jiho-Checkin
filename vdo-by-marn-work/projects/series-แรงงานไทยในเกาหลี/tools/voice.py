import subprocess, os, time, json, re, sys
D='/tmp/claude-0/s/151178711689/scratchpad/render/story/'
env=dict(os.environ, SSL_CERT_FILE='/root/.ccr/ca-bundle.crt')
md=open(sys.argv[1]).read()
rows=[l for l in md.splitlines() if re.match(r'^\| \d+ \|',l)]
beats=[]
for r in rows:
    c=[x.strip() for x in r.strip('|').split('|')]
    if c[2]!='—': beats.append(c[2])
out=[]
for i,t in enumerate(beats):
    raw=D+f'n{i}.mp3'
    if not (os.path.exists(raw) and os.path.getsize(raw)>0):
        for k in range(6):
            rr=subprocess.run(['python3','-m','edge_tts','--proxy',os.environ['HTTPS_PROXY'],'--voice','th-TH-NiwatNeural','--rate=-3%','--text',t,'--write-media',raw,'--write-subtitles',D+f'n{i}.srt'],env=env,capture_output=True,text=True)
            if rr.returncode==0 and os.path.getsize(raw)>0: break
            time.sleep(3*(k+1))
        else: raise SystemExit('fail %d'%i)
        time.sleep(1.2)
    wav=D+f'n{i}.wav'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',raw,'-af','silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,highpass=f=80,equalizer=f=200:t=q:w=1:g=2,aecho=0.8:0.4:25|40:0.08|0.05','-ar','48000','-ac','1',wav],check=True)
    d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',wav]))
    out.append({'text':t,'dur':d}); print(i,round(d,2))
json.dump(out,open(D+'beats.json','w'),ensure_ascii=False)
print('total',round(sum(b['dur'] for b in out),1))
