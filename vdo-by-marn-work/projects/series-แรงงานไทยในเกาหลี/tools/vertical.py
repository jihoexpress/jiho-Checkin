import sys, subprocess
R='/tmp/claude-0/s/151178711689/scratchpad/render/story/'
src=open(R+'video.py').read(); src=src[:src.index("p=subprocess.Popen")]
sys.argv=['x','/home/user/jiho-Checkin/vdo-by-marn-work/business/logo.jpg']
exec(src)
SW,SH=1920,1080; VW,VH=1080,1920
CROP={4:(300,1480),8:(150,1720),5:(260,1440),6:(260,1440),11:(360,1200),12:(360,1200),0:(360,1200),2:(300,1440)}
def setwh(a,b):
    global W,H; W,H=a,b
vbg=paper((250,244,232)) if False else None
setwh(VW,VH); VBG=paper(CREAM); setwh(SW,SH)
def vsubs(t):
    out=[]
    for s,e,c in SUBS:
        if s<=t<e: out.append(c)
    return out
end=subprocess.run(['ffmpeg','-loglevel','error','-i',R+'../test.mp4','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
fsz=VW*VH*3; endframes=[end[i:i+fsz] for i in range(0,len(end),fsz)]
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{VW}x{VH}','-r',str(FPS),'-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','20','-preset','veryfast',R+'vvideo.mp4'],stdin=subprocess.PIPE)
for fi in range(N):
    t=fi/FPS
    if t>=BODY_END:
        k=min(len(endframes)-1,int((t-BODY_END)*FPS)); p.stdin.write(endframes[k]); continue
    i=max([k for k,s in enumerate(starts) if s-0.6<=t] or [0]); lt=t-(starts[i]-0.6)
    nxt=starts[i+1]-0.6 if i+1<len(starts) else BODY_END; ln=nxt-(starts[i]-0.6)
    setwh(SW,SH)
    img=BG[SBG[i]].copy(); scene(i,t,lt,img)
    if SBG[i] in('snow','night'): snow(img,t)
    x0,cw=CROP.get(i,(240,1440)); z=1+0.05*lt/ln; cw2=cw/z; ch2=SH/z; cx=x0+cw/2
    sc=img.crop((int(cx-cw2/2),int(SH/2-ch2/2),int(cx+cw2/2),int(SH/2+ch2/2)))
    sh=int(VW*SH/cw); sc=sc.resize((VW,sh),Image.BILINEAR)
    setwh(VW,VH); v=VBG.copy()
    top=560 if sh<1000 else 520
    v.paste(sc,(0,top)); 
    L=Image.new('RGBA',(VW,VH),(0,0,0,0)); d=ImageDraw.Draw(L); d.rectangle((0,top-8,VW,top),fill=NAVY); d.rectangle((0,top+sh,VW,top+sh+8),fill=NAVY); v.alpha_composite(L)
    # header
    hd=Image.new('RGBA',(VW,VH),(0,0,0,0)); ImageDraw.Draw(hd).rounded_rectangle((290,120,790,196),38,fill=RED); v.alpha_composite(hd)
    text(v,'ฮวาอิททิง! เล่าเรื่อง',174,44,WHITE,700)
    text(v,'เงินเดือนแรกของผม',330,92,NAVY,700)
    text(v,'ตอนที่ 1',420,46,RED,600)
    text(v,'ภาพประกอบและเสียงพากย์ AI',70,28,NAVY,600,0.7)
    # subtitles below scene
    sb=vsubs(t)
    if sb:
        c=sb[0]; size=64 if len(c)<=24 else 56
        lines=chunks(c,22) if twidth(c,size)>VW-100 else [c]
        y0=top+sh+150
        for k,l in enumerate(lines): text(v,l,y0+k*(size+22),size,NAVY,700,1,6,WHITE)
    fa=max(0,1-lt/0.3)
    if fa>0:
        F_=Image.new('RGBA',(VW,VH),(0,0,0,0)); ImageDraw.Draw(F_).rectangle((0,top,VW,top+sh),fill=CREAM+(int(255*fa),)); v.alpha_composite(F_)
    p.stdin.write(v.convert('RGB').tobytes())
p.stdin.close(); p.wait()
