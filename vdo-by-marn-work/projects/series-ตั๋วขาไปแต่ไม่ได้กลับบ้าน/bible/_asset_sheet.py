# สร้าง asset_sheet.png และ character_sheet.png ของซีรีส์ (รันจากโฟลเดอร์ anim: python3 ../../bible/_asset_sheet.py <dir ที่มี voice.json>)
import sys, os; D=sys.argv[1]; sys.argv=['film_t.py',D,'lib']; sys.path.insert(0,'.')
import film_t as F, bgs, rig, toon as chibi
from PIL import Image, ImageDraw
OUT=os.path.dirname(os.path.abspath(__file__))+'/'
# ---- character sheet
cast=[('yod','CH-YOD-01','ยอด 36'),('kp','CH-KP-01','แม่คำแพง 63'),('bk','CH-BK-01','ใบข้าว 7'),('sp','CH-SP-01','น้าสมพร 51'),('ton','CH-TON-01','พี่ต้น'),('keng','CH-KENG-01','บักเก่ง'),('vend','CH-VEND-01','แม่ค้า'),('clerk','CH-CLERK-01','เจ้าหน้าที่'),('kru','CH-KRU-01','คุณครู')]
im=Image.new('RGBA',(3600,2300),(250,246,236,255))
F.text(im,'ตั๋วขาไป...แต่ไม่ได้กลับบ้าน · Character Sheet',1800,140,96,(40,30,30),700)
for i,(a,code,n) in enumerate(cast):
    x=200+i*400; g=1700
    chibi.draw(im,a,x,g,1.12*rig.CHARS[a]['height']*0.8,0.3,act='stand',face='soft' if a!='kp' else 'neutral',pocket=(a=='yod'))
    F.text(im,n,x,g+110,56,(40,30,30),700); F.text(im,code,x,g+190,40,(120,100,90),500)
F.text(im,'ยอด: ไฝใต้ตาซ้าย หนวดบาง เสื้อน้ำเงิน กางเกงดำ · แม่คำแพง: ผมหงอกมัดรวบ เสื้อดอกชมพู ผ้าถุง · ใบข้าว: เปียสองข้าง ยางรัดผมแดง เสื้อชมพู',1800,2150,44,(80,70,70),500)
im.convert('RGB').resize((1800,1150)).save(OUT+'character_sheet.png')
# ---- asset sheet
A=Image.new('RGBA',(3600,2700),(250,246,236,255)); F.text(A,'ฉากและของสำคัญ (ใช้ต่อทุกตอน)',1800,110,88,(40,30,30),700)
sets=[('thai_house','morning','SET-HOUSE-EXT'),('house_in','morning','SET-HOUSE-IN'),('leak_room','night','SET-HOUSE-LEAK'),('yard_tree','late_morning','SET-YARD-TREE'),('village','morning','SET-VILLAGE'),('construct','noon','SET-SITE')]
for i,(n,t,c) in enumerate(sets):
    b=F.BG(n,t).convert('RGB').resize((560,672)); x=60+i*590; A.paste(b,(x,220)); F.text(A,c,x+280,940,40,(40,30,30),700)
dr=F.drawing_blue(900,700); A.alpha_composite(dr.resize((1080,840)),(80,1080)); F.text(A,'PR-DRAW-BLUE ภาพวาดบ้านสีฟ้าของใบข้าว',620,1980,48,(40,30,30),700)
d=ImageDraw.Draw(A)
rig.draw_prop(d,'shoes',(1700,1500),lambda v:v*3.2,0); F.text(A,'PR-SHOE-NEW',1700,1620,44,(40,30,30),700)
rig.draw_prop(d,'oldshoes',(2500,1500),lambda v:v*3.2,0); F.text(A,'PR-SHOE-OLD',2500,1620,44,(40,30,30),700)
F.draw_moto(d,3200,1560,0.8,1,0,False); F.text(A,'PR-MOTO',3200,1620,44,(40,30,30),700)
G=bgs.GROUND
L=Image.new('RGBA',(2400,2880),(0,0,0,0)); dl=ImageDraw.Draw(L); F.obj3(L,dl,('steamer',600),0,0,{'beat':{}}); F.obj3(L,dl,('tray',1600),0,0,{'beat':{}})
A.alpha_composite(L.crop((200,1700,2200,2420)).resize((1500,540)),(1600,1800)); F.text(A,'PR-STEAMER หวดนึ่งข้าว · PR-TRAY สำรับเช้า',2350,2420,44,(40,30,30),700)
A.convert('RGB').resize((1800,1350)).save(OUT+'asset_sheet.png'); print('ok')
