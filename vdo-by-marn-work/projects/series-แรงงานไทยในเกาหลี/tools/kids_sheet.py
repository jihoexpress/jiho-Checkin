import sys, math
src=open('/tmp/claude-0/s/151178711689/scratchpad/render/story/video.py').read()
src=src[:src.index('# ---------- scenes')]
sys.argv=['x','/home/user/jiho-Checkin/vdo-by-marn-work/business/logo.jpg']
exec(src)
OUT=sys_out='/tmp/claude-0/s/151178711689/scratchpad/render/kids/'
def child(d,cx,top,sc,kind,expr='happy',t=0,arm=None):
    s=lambda v:v*sc
    if kind=='sis':
        sk=(206,150,112); hair=(22,20,24); top_c=(30,30,36); bottom=(30,30,36); hw=s(118); bw=s(230)
    else:
        sk=(214,162,122); hair=(26,24,28); top_c=(70,120,210); bottom=(110,112,120); hw=s(110); bw=s(170)
    hy=top+s(130)
    if kind=='sis':  # long hair behind
        d.rounded_rectangle((cx-hw-s(14),hy-s(40),cx+hw+s(14),hy+s(260)),s(60),fill=hair)
    # legs + shoes
    leg_top=hy+s(420) if kind=='sis' else hy+s(380)
    for sx in (-1,1):
        lx=cx+sx*s(45)
        d.rounded_rectangle((lx-s(24),leg_top-s(20),lx+s(24),leg_top+s(150)),s(20),fill=sk)
        if kind=='sis': d.rounded_rectangle((lx-s(40),leg_top+s(140),lx+s(40),leg_top+s(170)),s(12),fill=(60,62,70))
        else: d.rounded_rectangle((lx-s(40),leg_top+s(132),lx+s(42),leg_top+s(172)),s(16),fill=(225,225,230),outline=(150,150,160),width=3)
    # body
    if kind=='sis':
        d.rounded_rectangle((cx-bw/2,hy+s(100),cx+bw/2,hy+s(330)),s(60),fill=top_c)
        d.polygon([(cx-bw/2+s(5),hy+s(300)),(cx+bw/2-s(5),hy+s(300)),(cx+bw/2+s(15),leg_top+s(10)),(cx-bw/2-s(15),leg_top+s(10))],fill=bottom)
        d.polygon([(cx-s(40),hy+s(100)),(cx+s(40),hy+s(100)),(cx,hy+s(160))],fill=sk)
        d.ellipse((cx-bw/2-s(6),hy+s(120),cx-bw/2+s(20),hy+s(146)),fill=(240,240,245))  # bracelet hint
    else:
        d.rounded_rectangle((cx-bw/2,hy+s(95),cx+bw/2,hy+s(300)),s(45),fill=top_c)
        d.rounded_rectangle((cx-bw/2+s(5),hy+s(280),cx+bw/2-s(5),leg_top+s(20)),s(20),fill=bottom)
        d.text((cx,hy+s(190)),'★',font=fnt('latin',700,int(s(70))) if False else None) if False else d.ellipse((cx-s(28),hy+s(165),cx+s(28),hy+s(221)),fill=(240,240,250))
    # arms
    def arm_line(x0,y0,x1,y1,w=s(42)):
        d.line((x0,y0,x1,y1),fill=top_c if kind=='bro' else sk,width=int(w)); d.ellipse((x1-s(26),y1-s(26),x1+s(26),y1+s(26)),fill=sk)
    if arm=='wave':
        ang=math.sin(t*6)*0.25
        x1=cx-bw/2-s(30)+s(40)*math.sin(ang); y1=hy-s(20)
        arm_line(cx-bw/2+s(20),hy+s(150),x1,y1)
        for k in range(4): d.line((x1-s(18)+k*s(12),y1-s(20),x1-s(22)+k*s(14),y1-s(55)),fill=sk,width=int(s(11)))
        arm_line(cx+bw/2-s(20),hy+s(150),cx+bw/2+s(70),hy+s(210))
    else:
        arm_line(cx-bw/2+s(15),hy+s(150),cx-bw/2-s(15),hy+s(320)); arm_line(cx+bw/2-s(15),hy+s(150),cx+bw/2+s(15),hy+s(320))
    # head
    d.ellipse((cx-hw,hy-hw,cx+hw,hy+hw),fill=sk)
    if kind=='sis':
        d.chord((cx-hw-s(8),hy-hw-s(12),cx+hw+s(8),hy+hw*0.4),180,360,fill=hair)
        d.polygon([(cx-hw,hy-s(40)),(cx-s(20),hy-hw+s(5)),(cx+s(60),hy-hw+s(10)),(cx+hw,hy-s(30)),(cx+hw-s(10),hy-hw*0.7),(cx-hw+s(10),hy-hw*0.7)],fill=hair)
    else:
        d.chord((cx-hw-s(6),hy-hw-s(10),cx+hw+s(6),hy+hw*0.55),180,360,fill=hair)
        for k in range(5): d.polygon([(cx-hw+k*s(45),hy-s(45)),(cx-hw+k*s(45)+s(45),hy-s(45)),(cx-hw+k*s(45)+s(22),hy-s(15))],fill=hair)
    ey=hy+s(5); ex=s(42)
    if expr=='happy':
        for sx in (-1,1): d.arc((cx+sx*ex-s(18),ey-s(12),cx+sx*ex+s(18),ey+s(16)),200,340,fill=INK,width=int(s(7)))
    else:
        for sx in (-1,1): d.ellipse((cx+sx*ex-s(11),ey-s(11),cx+sx*ex+s(11),ey+s(11)),fill=INK)
    for sx in (-1,1): d.ellipse((cx+sx*s(68)-s(20),hy+s(32),cx+sx*s(68)+s(20),hy+s(54)),fill=(240,140,140))
    my=hy+s(58)
    if kind=='bro': d.chord((cx-s(34),my-s(16),cx+s(34),my+s(32)),0,180,fill=(120,40,50)); d.rectangle((cx-s(26),my+s(2),cx+s(26),my+s(10)),fill=WHITE)
    else: d.arc((cx-s(30),my-s(18),cx+s(30),my+s(18)),20,160,fill=INK,width=int(s(6)))
# sheet image
img=paper((250,244,232)); d=ImageDraw.Draw(img)
d.rectangle((0,820,W,H),fill=(226,214,190))
child(d,700,230,1.0,'sis','happy',0.3,'wave'); child(d,1230,330,0.85,'bro','happy',0)
text(img,'สร้างตัวละครจากรูป',110,64,NAVY,700)
for x,n,c in [(700,'พี่สาว',RED),(1230,'น้องชาย',NAVY)]:
    P=Image.new('RGBA',(W,H),(0,0,0,0)); w=twidth(n,48)+70; ImageDraw.Draw(P).rounded_rectangle((x-w/2,950,x+w/2,1030),40,fill=c); img.alpha_composite(P); text(img,n,1008,48,WHITE,700,x=x)
img.convert('RGB').save(OUT+'sheet.png')
# 4s wave animation
import subprocess
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','20',OUT+'wave.mp4'],stdin=subprocess.PIPE)
for f in range(120):
    t=f/30; im=paper((250,244,232)) if f==0 else base.copy() if False else None
    im=Image.open(OUT+'sheet.png').convert('RGBA') if False else None
    im=paper_base.copy() if 'paper_base' in dir() else None
    if im is None:
        paper_base=paper((250,244,232)); ImageDraw.Draw(paper_base).rectangle((0,820,W,H),fill=(226,214,190)); im=paper_base.copy()
    d=ImageDraw.Draw(im); bob=6*math.sin(t*5)
    child(d,700,230+bob,1.0,'sis','happy',t,'wave'); child(d,1230,330-abs(20*math.sin(t*4)),0.85,'bro','happy',t)
    p.stdin.write(im.convert('RGB').tobytes())
p.stdin.close(); p.wait()
