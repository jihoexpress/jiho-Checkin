# ส่งออกบทพากย์แยกตามตัวละคร (บทพากย์.md) + ซับไตเติล (.srt) จาก timeline.json ของการเรนเดอร์จริง
import json, os, sys, re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import script as S
D,OUT=sys.argv[1],sys.argv[2]
tl=json.load(open(D+'timeline.json'))[:-1]
def ts(t,srt=True): h,m,s=int(t//3600),int(t%3600//60),t%60; return f'{h:02d}:{m:02d}:{s:06.3f}'.replace('.',',') if srt else f'{m:02d}:{int(s):02d}'
rows=[]
for e in tl:
    if not e.get('say'): continue
    si,bi=map(int,e['key'].split('_')); bb=S.SCENES[si]['beats'][bi]; who,txt,_=bb['say']
    txt=re.sub(r'\{-?\d+,-?\d+\}','',txt); txt=' '.join(x.strip() for x in txt.split('|') if x.strip() and not x.strip().startswith('~'))
    if bb.get('sub'): txt+=' (แปล: '+bb['sub'].replace('|',' ')+')'
    rows.append((e['t0'],e['t1'],who,txt,S.SCENES[si]['id']))
with open(OUT+'.srt','w') as f:
    for i,(a,b,w,t,_) in enumerate(rows,1): f.write(f'{i}\n{ts(a)} --> {ts(b)}\n{t}\n\n')
V=S.VOICES
with open(OUT+'-บทพากย์.md','w') as f:
    f.write('# บทพากย์แยกตามตัวละคร\n\nเวลาอ้างอิงจากไฟล์ MP4 · '+getattr(S,'LANG_NOTE','ทุกบทเป็นภาษาไทยกลาง')+'\n\n## ตารางเสียง (ห้ามสลับ)\n| ตัวละคร | เสียง | ความเร็ว | ระดับเสียง |\n|---|---|---|---|\n')
    for k in V:
        if any(r[2]==k for r in rows): f.write(f'| {S.NAMES[k]} | {V[k][0]} | {V[k][1]:+d}% | {V[k][2]:+d} Hz |\n')
    f.write('\n## บทตามลำดับเวลา\n| เวลา | ฉาก | ผู้พูด | บท |\n|---|---|---|---|\n')
    for a,b,w,t,sc in rows: f.write(f'| {ts(a,False)} | {sc} | {S.NAMES[w]} | {t} |\n')
    for k in V:
        rs=[r for r in rows if r[2]==k]
        if not rs: continue
        f.write(f'\n## {S.NAMES[k]} ({len(rs)} บท)\n')
        for a,b,w,t,sc in rs: f.write(f'- `{ts(a,False)}` {t}\n')
print(len(rows),'lines')
