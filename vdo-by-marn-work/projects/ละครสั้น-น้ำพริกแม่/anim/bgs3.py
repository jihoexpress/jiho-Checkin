# ฉากใหม่ EP.5: เตาอบ (จินตนาการ), ภูเขาหิมะ (จินตนาการ), โรงเรือนพริกหวาน, บ้านไทยมีพัดลม, ฤดูหนาว
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import bgs, bgs2
WW,WH=bgs.WW,bgs.WH; O=(22,20,28); glow=bgs2.glow
def oven(tod):
    im=Image.new('RGBA',(WW,WH),(60,30,20,255)); d=ImageDraw.Draw(im)
    d.rounded_rectangle((120,300,WW-120,2700),120,fill=(40,22,16),outline=O,width=24)
    for y in (900,1700,2450):
        for k in range(9): d.line((300+k*230,y-40,300+k*230+40,y+40),fill=(255,120,40),width=14)
        d.line((260,y,WW-260,y),fill=(200,190,180),width=16)
    glow(im,1200,1500,1100,(255,120,30),170,200); glow(im,1200,2500,800,(255,70,20),140,160); d=ImageDraw.Draw(im)
    for k in range(5): d.rectangle((280+k*400,520,420+k*400,580),fill=(255,170,60),outline=O,width=6)   # ไฟเตา
    return im
def snowland(tod):
    im=Image.new('RGBA',(WW,WH),(0,0,0,255)); a=np.zeros((WH,WW,3),np.float32); y=np.linspace(0,1,WH)[:,None]
    a[...,0]=170+60*y; a[...,1]=205+40*y; a[...,2]=245; im=Image.fromarray(a.clip(0,255).astype('uint8')).convert('RGBA'); d=ImageDraw.Draw(im)
    for cx,h,c in ((400,900,(205,220,240)),(1300,1100,(190,210,235)),(2100,950,(205,220,240))):
        d.polygon([(cx-800,1900),(cx,1900-h),(cx+800,1900)],fill=c,outline=O); d.polygon([(cx-220,1900-h+275),(cx,1900-h),(cx+220,1900-h+275),(cx+90,1900-h+230),(cx-60,1900-h+300)],fill=(255,255,255))
    for x in (300,700,1800,2150):
        for k in range(3): d.polygon([(x-160+k*40,1950-k*170),(x,1750-k*170),(x+160-k*40,1950-k*170)],fill=(60,120,90),outline=O)
        d.polygon([(x-90,1820),(x,1730),(x+90,1820)],fill=(250,252,255))
    d.rectangle((0,1900,WW,WH),fill=(246,249,255)); d.line((0,1900,WW,1900),fill=O,width=8)
    for k in range(9): d.ellipse((k*300-100,2000+(k%3)*120,k*300+250,2080+(k%3)*120),fill=(225,234,248))
    return im
def pepper_gh(tod):
    im=bgs.BUILD['greenhouse'](tod).copy(); d=ImageDraw.Draw(im); r=np.random.default_rng(11)
    for k in range(70):
        x=r.uniform(0,WW); y=r.uniform(1450,2100)
        if 900<x<1500 and y>1700: continue
        c=[(220,40,40),(250,200,40),(70,150,60),(240,130,30)][int(r.integers(0,4))]; s=r.uniform(28,44)
        d.rounded_rectangle((x-s,y-s*1.1,x+s,y+s*1.1),int(s*0.6),fill=c,outline=O,width=5); d.line((x,y-s*1.1,x+6,y-s*1.5),fill=(60,120,50),width=8)
    return im
def home_fan(tod):
    im=bgs2.home_table(tod).copy(); d=ImageDraw.Draw(im); x,y=2000,1900
    d.rectangle((x-30,y-420,x+30,y-40),fill=(230,230,236),outline=O,width=8); d.ellipse((x-140,y-60,x+140,y+20),fill=(230,230,236),outline=O,width=8)
    d.ellipse((x-210,y-720,x+210,y-300),fill=(150,200,235),outline=O,width=10)
    for k in range(6): d.line((x-200,y-720+k*80+20,x+200,y-720+k*80+20),fill=(90,110,130),width=4)
    d.ellipse((x-40,y-550,x+40,y-470),fill=(70,90,120),outline=O,width=6)
    return im
def winterize(im):
    a=np.asarray(im.convert('RGB')).astype(np.float32); g=a.mean(2,keepdims=True); a=a*0.45+g*0.35+np.array([70,85,110]); im=Image.fromarray(a.clip(0,255).astype('uint8')).convert('RGBA'); return im
def winter_road(tod):
    im=winterize(bgs.BUILD['van_out']('morning')); d=ImageDraw.Draw(im)
    d.rectangle((0,1690,WW,2150),fill=(244,247,252)); d.rectangle((0,2450,WW,WH),fill=(244,247,252))
    for k in range(10): d.ellipse((k*260-80,1640,k*260+220,1740),fill=(250,252,255))
    return im
def winter_gh(tod):
    im=winterize(bgs.BUILD['greenhouse']('morning')); d=ImageDraw.Draw(im)
    d.rectangle((0,2200,WW,WH),fill=(240,244,250)); return im
bgs.BUILD.update({'oven':oven,'snowland':snowland,'pepper_gh':pepper_gh,'home_fan':home_fan,'winter_road':winter_road,'winter_gh':winter_gh})
