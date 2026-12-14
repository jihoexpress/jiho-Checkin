# ซีรีส์ "ตั๋วขาไป...แต่ไม่ได้กลับบ้าน" · ตอนที่ 3 เพื่อนต่างแดนและคืนปาร์ตี้ · 2D หัวกลม / ฉาก 2.5D · 9:16
# เรื่องแต่ง ได้รับแรงบันดาลใจจากชีวิตแรงงานไทยในต่างประเทศ · ไม่มีเลข EP / ไม่มี "โปรดติดตามตอนต่อไป" · ไม่มีป้าย AI / โลโก้
# ตามคำสั่งตอนที่ 3: โทนสนุก มิตรภาพ ไม่เศร้าทั้งตอน · บทพูดอีสานปนกลาง · ผู้บรรยายภาษาไทยกลาง · เถ้าแก่ฮันพูดเกาหลี (ซับแปลไทย)
# ไม่ล้อเลียนนายจ้าง/คนเกาหลี · บทพูดไม่ทับกัน · ไม่มีดนตรีประกอบ (ร้องเพลงสด ไม่มีดนตรี เนื้อเพลงแต่งใหม่) · ไม่มีเสียงซ่าปูพื้น
Y,KP,BK,DC,JK,DU,HN,NR='yod','kp','bk','dech','jack','duean','han','nar'
NAMES={'yod':'ยอด','kp':'แม่คำแพง','bk':'ใบข้าว','dech':'พี่เดช','jack':'แจ็ค','duean':'พี่เดือน','han':'เถ้าแก่ฮัน','nar':'ผู้บรรยาย'}
NCOL={k:(255,255,255) for k in NAMES}
TEMPO=1.0; PIECE_GAP=0.15; HOLD_K=0.4; SILENT_K=0.55; SILENT_MIN=0.9; FMIN=0.6
NOLOGO=True; DRAMA=True
TARGET={}
LANG_NOTE='บทพูดภาษาอีสานปนกลาง · ผู้บรรยายภาษาไทยกลาง · เถ้าแก่ฮันพูดภาษาเกาหลี (มีคำแปลในวงเล็บ)'
ROOM=[('alarmclock',1500,0)]
GH=[('crates',1250),('boxstack',2150),('broom_s',300)]
PARTY=[('grill',1150),('party_food',1900),('karaoke',300)]
SCENES=[
 # ================= 1 ตื่นตีสี่ครั้งแรก
 dict(id='S1 ตื่นตีสี่', g=1, bg='dorm_s', tod='predawn', objs=ROOM,
  st={DC:dict(x=450,act='lie',face='sleepy',facing=1),Y:dict(x=1150,act='lie',face='sleepy',facing=1),JK:dict(x=1900,act='lie',face='sleepy',facing=-1)}, beats=[
  dict(dur=2.4, keep=True, cam=('at',1300,1900,1300,1000), fx='alarm', over='ring4'),
  dict(say=(NR,'ตีสี่ตรง | เช้าวันทำงานวันแรกของยอดในเกาหลี',''), cam=('med',Y)),
  dict(dur=1.3, cam=('med',DC), st={DC:dict(act='stand',face='happy')}),
  dict(say=(NR,'พี่เดชลุกก่อนใคร | ตักข้าวใส่กล่อง เตรียมไว้ให้ทุกคน',''), cam=('close',DC), st={DC:dict(act='give',prop='lunchbox',face='happy',to=700)}),
  dict(say=(DC,'{2,0}แจ็ค! | ตื่นได้แล้ว รถสิฮอดแล้ว!',''), cam=('two',DC,JK), st={DC:dict(act='point',prop=None,facing=1)}),
  dict(say=(JK,'{-8,-6}ขออีกห้านาทีอ้าย',''), cam=('close',JK)),
  dict(say=(Y,'เว้าคือกับลูกสาวผมเลย!',''), cam=('two',Y,JK), st={Y:dict(act='stand',face='laugh',facing=1)}),
  dict(dur=1.3, cam=('wide',), st={DC:dict(act='laugh',face='laugh'),Y:dict(act='laugh',face='laugh')}),
  dict(say=(NR,'ห้องน้ำมีห้องเดียว | สามหนุ่มเลยต้องแย่งกันเข้า',''), cam=('wide',), st={Y:dict(act='stand',face='neutral',to=1750),JK:dict(act='stand',face='shock',to=2000,facing=1),DC:dict(act='stand',face='happy')}),
  dict(say=(JK,'{6,4}ผมก่อน! | ผมรีบแท้ ๆ',''), cam=('close',JK), st={JK:dict(act='point',face='tense')}),
  dict(say=(Y,'อ้าว | ผมยืนรอก่อนเด้อ!',''), cam=('two',Y,JK), st={Y:dict(face='puzzled',facing=1),JK:dict(act='stand',to=2300)}),
  dict(say=(DC,'{0,0}คนละห้านาทีพอ | ไผช้า อดกินข้าวเช้า!',''), cam=('close',DC), st={DC:dict(face='laugh'),JK:dict(vis=False)}),
  dict(say=(JK,'{6,4}ว่างแล้ว! | แต่น้ำอุ่นหมดแล้วเด้อ!',''), cam=('two',Y,JK), st={JK:dict(vis=True,x=2300,to=2000,act='stand',prop='towel',face='laugh',facing=-1)}),
  dict(say=(Y,'{4,2}ห้ะ! | อาบน้ำเย็นตอนตีสี่ติ!',''), cam=('close',Y), st={Y:dict(face='shock')}),
  dict(dur=1.2, cam=('wide',), st={DC:dict(act='laugh',face='laugh'),JK:dict(act='laugh',face='laugh',prop=None),Y:dict(face='hurt_joke')}),
  dict(say=(NR,'ขวดน้ำ กล่องข้าว รองเท้าบู๊ต | ทุกอย่างถูกคว้าขึ้นมาอย่างรีบเร่ง',''), cam=('pan',600,1900), st={Y:dict(act='give',prop='bottle',face='happy',to=1300),DC:dict(act='give',prop='shoe',to=900),JK:dict(vis=True,x=2300,to=1700,act='give',prop='lunchbox',face='happy',facing=-1)}),
  dict(dur=1.6, cam=('wide',), st={Y:dict(to=2600,facing=1,act='stand'),DC:dict(to=2500,facing=1,act='stand'),JK:dict(to=2700,facing=1,act='stand')}),
 ]),
 dict(id='S1b รอรถ', g=1, bg='yard', tod='predawn', cut=True,
  st={DC:dict(x=800,act='stand',face='neutral',facing=1),Y:dict(x=1250,act='shiver',face='tense',facing=0),JK:dict(x=1700,act='stand',prop='lunchbox',face='sleepy',facing=-1)}, beats=[
  dict(say=(NR,'ฟ้ายังมืด | ทั้งสามยืนรอรถรับส่งหน้าที่พัก',''), cam=('wide',)),
  dict(say=(Y,'{-2,0}หนาวแท้พี่ | ลมเกาหลีเข้ากระดูกเลย',''), cam=('close',Y)),
  dict(say=(DC,'{0,0}อีกจักหน่อยกะชิน | มาใหม่ ๆ ทุกคนกะสั่นคือเจ้านี่ล่ะ',''), cam=('two',DC,Y), st={DC:dict(face='laugh')}),
 ]),
 # ================= 2 นั่งรถไปสวน
 dict(id='S2 ถนนชนบท', g=2, bg='van_out', tod='morning', cut=True, st={}, beats=[
  dict(dur=2.4, cam=('wide',)),
 ]),
 dict(id='S2b ในรถ', g=2, bg='van_in', tod='morning', cut=True,
  st={JK:dict(x=850,act='sleep_sit',face='sleepy',facing=1),Y:dict(x=1300,act='sit',face='awe',facing=-1),DC:dict(x=1800,act='sit',face='neutral',facing=-1),DU:dict(x=2250,act='sit',face='happy',facing=-1)}, beats=[
  dict(say=(NR,'รถตู้วิ่งผ่านถนนชนบท | ภูเขา หมอกยามเช้า และโรงเรือนนับร้อยหลัง',''), cam=('at',1200,1100,1300)),
  dict(dur=1.6, cam=('close',JK)),
  dict(say=(Y,'ป๊าด! โรงเรือนหลายปานนี้ | สุดตาเลยพี่',''), cam=('close',Y)),
  dict(say=(DC,'{0,0}เฮ็ดบ่เป็นกะถาม | ถ้าฟังภาษาเขาบ่ออก ให้พี่เดือนช่วย',''), cam=('two',Y,DC), st={DC:dict(act='point',face='happy')}),
  dict(say=(DU,'{0,0}พี่อยู่เกาหลีมาเก้าปีแล้ว | มีหยังถามพี่ได้ตลอดเด้อยอด',''), cam=('close',DU)),
  dict(say=(Y,'ครับพี่ | ผมสิพยายามเรียนรู้',''), cam=('close',Y), st={Y:dict(face='smile_small'),DC:dict(act='sit')}),
  dict(say=(DU,'{0,0}เข้าสวนแล้ว ทักเถ้าแก่ว่าอันยองฮาเซโย | ก้มหัวนิดหนึ่งเด้อ',''), cam=('close',DU)),
  dict(say=(Y,'{2,2}อันนี้ผมเว้าเป็นแล้วพี่ | ลูกสาวสอนมา!',''), cam=('close',Y), st={Y:dict(face='proud')}),
  dict(dur=1.0, cam=('close',JK), st={JK:dict(act='sit',face='shock')}),
  dict(say=(JK,'{4,2}ฮอดแล้วบ้อ? | ได้เวลากินข้าวแล้วบ่?',''), cam=('close',JK), st={JK:dict(face='happy')}),
  dict(dur=1.4, cam=('wide',), st={Y:dict(act='laugh',face='laugh'),DC:dict(act='laugh',face='laugh'),DU:dict(act='laugh',face='laugh')}),
  dict(say=(DU,'{0,0}เพิ่งหกโมงเช้าแจ็ค | ข้าวเที่ยงยังอีกไกล!',''), cam=('close',DU), st={DU:dict(act='sit',face='laugh'),Y:dict(act='sit'),DC:dict(act='sit')}),
 ]),
 # ================= 3 ตกตะลึงกับผักผลไม้เกาหลี
 dict(id='S3 โรงเรือนพริกหวาน', g=3, bg='pepper_gh', tod='morning', cut=True, objs=[('crates',1250)],
  st={Y:dict(x=-100,act='stand',face='awe',facing=1),JK:dict(x=-300,act='stand',face='happy',facing=1),DU:dict(x=2000,act='stand',face='happy',facing=-1),DC:dict(x=2300,act='stand',face='happy',facing=-1)}, beats=[
  dict(dur=2.0, cam=('pan',400,1900), st={Y:dict(to=900),JK:dict(to=600)}),
  dict(say=(NR,'โรงเรือนเรียงกันเป็นแถวยาวสุดสายตา | ผักผลไม้ถูกคัดเรียงอย่างสวยงาม',''), cam=('at',1250,1900,1300,1000)),
  dict(say=(Y,'ป๊าด! | พริกหยังลูกใหญ่ปานนี้!',''), cam=('close',Y), st={Y:dict(act='give',prop='bellpep',face='awe')}),
  dict(say=(JK,'{6,4}ใหญ่ส่ำแก้มกูแล้ว!',''), cam=('close',JK), st={JK:dict(act='phone',prop='bellpep',face='laugh')}),
  dict(dur=1.3, cam=('two',Y,JK), st={Y:dict(act='laugh',prop=None,face='laugh'),JK:dict(act='laugh',face='laugh')}),
  dict(say=(DU,'{0,0}แตงกวา มะเขือเทศ | ทุกลูกต้องคัดขนาดให้เท่ากันเด้อ',''), cam=('close',DU), st={DU:dict(act='point',face='happy'),Y:dict(act='stand'),JK:dict(act='stand',prop=None)}),
 ]),
 dict(id='S3b สวนผลไม้', g=3, bg='orchard', tod='morning', cut=True,
  st={HN:dict(x=650,act='stand',face='happy',facing=1),DU:dict(x=1050,act='stand',face='happy',facing=-1),Y:dict(x=1450,act='stand',face='neutral',facing=-1),JK:dict(x=1850,act='stand',face='happy',facing=-1)}, beats=[
  dict(say=(NR,'เถ้าแก่ฮันเจ้าของสวน | พาทุกคนไปดูสวนผลไม้ แล้วสาธิตงานแรกให้ดู',''), cam=('wide',)),
  dict(say=(HN,'이렇게 작은 열매는 | 따 주세요',''), sub='ลูกเล็ก ๆ แบบนี้ | ช่วยเด็ดออกนะ', cam=('close',HN), st={HN:dict(act='pick_high')}),
  dict(say=(Y,'อยู่เมืองไทยปลูกให้มันออกลูก | อยู่นี่เขาจ้างมาเด็ดลูกทิ้งติ!',''), cam=('close',Y), st={Y:dict(face='puzzled')}),
  dict(say=(DU,'{0,0}เด็ดลูกที่เกินออก | ลูกที่เหลือจะได้อาหารเต็มที่',''), cam=('med',DU), over='thin'),
  dict(say=(DU,'{0,0}ลูกจะใหญ่ขึ้น หวานขึ้น | ได้คุณภาพดีกว่าเก่า',''), cam=('close',DU), st={HN:dict(act='stand')}),
  dict(say=(HN,'하나, 둘만 | 남겨요',''), sub='เหลือไว้แค่ | หนึ่งหรือสองลูก', cam=('two',HN,DU), st={HN:dict(act='point',face='happy')}),
  dict(say=(Y,'อ๋อ เข้าใจแล้วครับ | คือแบ่งอาหารให้ลูกที่เหลือ',''), cam=('close',Y), st={Y:dict(face='happy',act='pick_high'),HN:dict(act='stand')}),
  dict(say=(HN,'아니요 아니요 | 큰 거는 남겨요',''), sub='ไม่ใช่ ไม่ใช่ | ลูกใหญ่เก็บไว้นะ', cam=('two',HN,Y), st={HN:dict(act='point',face='happy'),Y:dict(act='stand',face='shock')}),
  dict(say=(Y,'โอ๊ะ ขอโทษครับ | ลูกใหญ่ต้องเก็บไว้ ลูกน้อยค่อยเด็ด',''), cam=('close',Y), st={Y:dict(act='bow',face='hurt_joke'),HN:dict(act='stand',face='laugh')}),
  dict(say=(JK,'คือแม่ผมเลย | ลูกหลายคน เลยได้กินคนละหน่อย!',''), cam=('close',JK), st={JK:dict(face='laugh')}),
  dict(dur=1.3, cam=('wide',), st={Y:dict(act='laugh',face='laugh'),DU:dict(act='laugh',face='laugh'),HN:dict(face='laugh'),JK:dict(act='laugh',face='laugh')}),
 ]),
 # ================= 4 วันแรกที่ทำงานผิด ๆ ถูก ๆ
 dict(id='S4 ผิด ๆ ถูก ๆ', g=4, bg='greenhouse', tod='late_morning', cut=True, objs=GH,
  st={HN:dict(x=1900,act='stand',face='happy',facing=-1),Y:dict(x=1250,act='stand',face='neutral',facing=1),JK:dict(x=800,act='stand',face='happy',facing=1),DU:dict(x=2500,act='stand',face='happy',facing=-1,vis=False)}, beats=[
  dict(say=(NR,'แต่งานวันแรก | ไม่ได้ง่ายอย่างที่คิด',''), cam=('wide',)),
  dict(say=(HN,'상자 좀 | 가져와요',''), sub='ช่วยเอากล่อง | มาให้หน่อย', cam=('two',Y,HN), st={HN:dict(act='point',facing=1)}),
  dict(dur=1.2, cam=('close',Y), st={Y:dict(face='puzzled')}),
  dict(dur=1.6, cam=('wide',), st={Y:dict(to=450,facing=-1,act='stand'),HN:dict(act='stand',facing=-1)}),
  dict(dur=1.4, cam=('med',Y), objs=[('crates',1250),('boxstack',2150)], st={Y:dict(act='sweep',prop='broom',face='happy')}),
  dict(say=(JK,'{4,2}เขาให้เอากล่อง | บ่ได้ให้กวาดสวน!',''), cam=('two',JK,Y), objs=[('crates',1250),('boxstack',2150)], st={JK:dict(act='laugh',face='laugh',facing=-1)}),
  dict(say=(Y,'กะภาษาเขาเว้าเร็วโพด!',''), cam=('close',Y), objs=[('crates',1250),('boxstack',2150)], st={Y:dict(act='stand',face='hurt_joke'),JK:dict(act='stand')}),
  dict(say=(HN,'괜찮아요 | 괜찮아요',''), sub='ไม่เป็นไร | ไม่เป็นไร', cam=('close',HN), objs=[('crates',1250),('boxstack',2150)], st={HN:dict(face='laugh')}),
  dict(say=(NR,'ทั้งเช้า ยอดหยิบตะกร้าผิดใบ จัดผักผิดลัง | แต่ทุกคนค่อย ๆ ช่วยกันสอน',''), cam=('med',Y), objs=[('crates',1250),('boxstack',2150),('broom_s',300)], st={Y:dict(x=1100,act='carry',prop='basket',face='puzzled',facing=1)}),
  dict(say=(DU,'{0,0}มา พี่สอนศัพท์ง่าย ๆ | จำไว้ใช้ทุกวันเด้อ',''), cam=('med',DU), objs=GH, over='kwords', st={DU:dict(vis=True,x=1500,act='stand',face='happy',facing=-1),Y:dict(act='stand',prop=None)}),
  dict(say=(Y,'ซังจา กล่อง | พากูนี ตะกร้า | ปัลลี เร็ว ๆ',''), cam=('two',Y,DU), objs=GH, st={Y:dict(face='happy')}),
  dict(say=(DU,'{0,0}เก่งแล้ว! | ฟังคือคนเกาหลีเลย',''), cam=('close',DU), objs=GH, st={DU:dict(face='laugh')}),
  dict(dur=1.8, cam=('two',Y,HN), objs=GH, st={Y:dict(act='give',prop='box_e',face='happy',to=1600,facing=1)}),
  dict(say=(HN,'잘했어요!',''), sub='เก่งมาก!', cam=('close',HN), objs=GH, st={HN:dict(act='receive',prop='box_e',face='laugh',facing=-1),Y:dict(act='stand',prop=None)}),
  dict(say=(Y,'{2,2}คัมซาฮัมนีดาครับ!',''), cam=('two',Y,HN), objs=GH, st={Y:dict(act='bow',face='happy'),HN:dict(act='stand',prop=None)}),
 ]),
 # ================= 5 กินข้าวกลางวัน
 dict(id='S5 กินข้าวกลางวัน', g=5, bg='lunch', tod='noon', cut=True,
  st={DC:dict(x=600,act='eat_floor',prop='rice',face='happy',facing=1),Y:dict(x=1050,act='eat_floor',prop='kimchi',face='neutral',facing=1),JK:dict(x=1550,act='eat_floor',prop='rice',face='happy',facing=-1),DU:dict(x=1950,act='eat_floor',prop='rice',face='happy',facing=-1)}, beats=[
  dict(say=(NR,'เที่ยงวัน | ทุกคนนั่งพักกินข้าวใต้ร่มไม้',''), cam=('wide',)),
  dict(dur=1.4, cam=('close',Y), st={Y:dict(face='strain')}),
  dict(say=(Y,'{-2,0}กิมจิกะแซ่บอยู่ดอก | แต่ลิ้นผมยังบ่คุ้น',''), cam=('close',Y), st={Y:dict(face='hurt_joke')}),
  dict(say=(DC,'{0,0}เอ้า! เอาน้ำพริกพี่ไปคลุก | ห่อมาจากห้องพัก',''), cam=('two',DC,Y), st={DC:dict(act='give',prop='jar',face='happy')}),
  dict(dur=1.6, cam=('close',Y), st={Y:dict(act='eat_floor',prop='rice',face='happy'),DC:dict(act='eat_floor',prop='rice')}),
  dict(say=(Y,'{4,2}โอ๊ย! | แซ่บคืออยู่บ้านเลยพี่!',''), cam=('close',Y), st={Y:dict(face='laugh')}),
  dict(say=(JK,'{4,2}แบ่งกูนำแน!',''), cam=('close',JK), st={JK:dict(act='point',prop=None,face='happy')}),
  dict(say=(DC,'{0,0}แบ่งได้ แต่อย่ากินเบิด | พรุ่งนี้สิเอาหยังกิน!',''), cam=('two',DC,JK), st={DC:dict(face='laugh'),JK:dict(act='eat_floor',prop='rice',face='laugh')}),
  dict(dur=1.2, cam=('wide',), st={Y:dict(act='laugh',face='laugh'),DU:dict(act='laugh',face='laugh'),JK:dict(act='laugh',face='laugh')}),
  dict(say=(DU,'{0,0}พี่คิดฮอดส้มตำ | ร้านหน้าบ้านพี่',''), cam=('close',DU), st={DU:dict(act='eat_floor',face='soft'),Y:dict(act='eat_floor'),JK:dict(act='eat_floor')}),
  dict(say=(JK,'ผมคิดฮอดหมูปิ้งข้าวเหนียว | กินตอนเช้าก่อนไปโรงเรียน',''), cam=('close',JK), st={JK:dict(face='soft')}),
  dict(say=(DC,'{0,0}พี่คิดฮอดแกงหน่อไม้ | ฝีมือเมียพี่',''), cam=('close',DC), st={DC:dict(face='soft')}),
  dict(say=(Y,'ผมคิดฮอดไข่เจียวแม่ | ธรรมดา ๆ แต่แซ่บที่สุด',''), cam=('close',Y), st={Y:dict(face='soft')}),
  dict(say=(JK,'{4,2}เว้ากันจนหิวอีกแล้ว | ขอข้าวอีกกล่องได้บ่!',''), cam=('close',JK), st={JK:dict(face='laugh')}),
  dict(dur=1.3, cam=('wide',), st={Y:dict(act='laugh',face='laugh'),DC:dict(act='laugh',face='laugh'),DU:dict(act='laugh',face='laugh')}),
 ]),
 # ================= 6 เงินวอนก้อนแรก
 dict(id='S6 หลายสัปดาห์ต่อมา', g=6, bg='pepper_gh', tod='afternoon', cut=True, objs=[('crates',1250)],
  st={Y:dict(x=900,act='pick_high',face='happy',facing=1),HN:dict(x=1800,act='stand',face='happy',facing=-1),JK:dict(x=500,act='carry',prop='basket',face='happy',facing=1),DU:dict(x=2200,act='stand',face='happy',facing=-1)}, beats=[
  dict(dur=3.0, keep=True, over='calflip', m0=2, mn=3, cam=('at',1200,1200,1615)),
  dict(say=(NR,'หลายสัปดาห์ผ่านไป | ยอดทำงานคล่องขึ้น และเริ่มฟังภาษาเกาหลีออก',''), cam=('med',Y)),
  dict(say=(HN,'요드 씨 | 바구니 가져와요',''), sub='ยอด | เอาตะกร้ามาหน่อย', cam=('close',HN), st={HN:dict(act='point')}),
  dict(say=(Y,'{2,2}เน! | พากูนี ได้เลยครับ!',''), cam=('two',Y,HN), st={Y:dict(act='carry',prop='basket',to=1450,face='laugh')}),
  dict(say=(HN,'잘했어요!',''), sub='เก่งมาก!', cam=('close',HN), st={HN:dict(face='laugh',act='receive',prop='basket'),Y:dict(act='stand',prop=None,face='happy')}),
  dict(say=(NR,'และมีเพื่อนใหม่ | มากขึ้นทุกวัน',''), cam=('wide',), st={HN:dict(act='stand',prop=None),Y:dict(act='wave'),DU:dict(act='wave'),JK:dict(act='stand',prop=None)}),
  dict(say=(NR,'ตอนเย็น พี่เดือนสอนภาษาเกาหลีให้ที่ห้องพัก | ส่วนพี่เดชสอนวิธีเก็บเงินไม่ให้หมดก่อนสิ้นเดือน',''), cam=('med',DU), over='kwords', st={Y:dict(act='stand')}),
 ]),
 dict(id='S6b วันเงินเดือนออก', g=6, bg='dorm_s', tod='sunset', cut=True, objs=ROOM,
  st={Y:dict(x=1150,act='count',prop='won',face='awe',facing=0),JK:dict(x=2600,act='stand',face='happy',facing=-1),DC:dict(x=450,act='sit_floor',face='happy',facing=1)}, beats=[
  dict(say=(NR,'แล้ววันรับค่าจ้างเดือนแรก | ก็มาถึง',''), cam=('med',Y)),
  dict(dur=1.4, cam=('ecu',Y), st={Y:dict(face='happy')}),
  dict(say=(Y,'{2,0}ได้เงินแท้ ๆ แล้ว | เงินที่หามาด้วยมือตัวเอง',''), cam=('close',Y), st={Y:dict(face='happy')}),
  dict(dur=1.0, cam=('med',Y), st={Y:dict(act='phone',prop='phone',face='happy')}),
  dict(say=(Y,'{4,2}แม่! | ลูกได้เงินแล้วเด้อ!',''), cam=('med',Y), over='vcall', vc='kp', vface='happy', mface='laugh'),
  dict(say=(KP,'{-2,0}เก็บไว้กินไว้ใช้นำ | อย่าส่งมาเบิดเด้อลูก',''), cam=('med',Y), over='vcall', vc='kp', vface='soft', mface='happy'),
  dict(say=(Y,'ครับแม่ | ลูกแบ่งไว้แล้ว',''), cam=('close',Y), st={Y:dict(face='happy')}),
  dict(say=(NR,'ส่วนหนึ่งไว้กินใช้ | ส่วนหนึ่งส่งกลับบ้าน | อีกส่วนเก็บไว้สร้างบ้านให้แม่',''), cam=('med',Y), over='money3', st={Y:dict(act='count',prop='won')}),
  dict(say=(JK,'{6,4}ได้เงินแล้ว | มื้อนี้ไปฉลองกัน!',''), cam=('two',Y,JK), st={JK:dict(to=1650,act='dance',face='laugh'),Y:dict(act='stand',prop=None,facing=1)}),
  dict(say=(DC,'{0,0}คืนพรุ่งนี้วันหยุด | เถ้าแก่อนุญาตให้ใช้ลานหลังโรงเรือนแล้ว',''), cam=('close',DC), st={DC:dict(act='stand'),JK:dict(act='stand')}),
  dict(say=(Y,'{2,2}ไปครับ! | ส้มตำผมตำเอง!',''), cam=('close',Y), st={Y:dict(face='laugh')}),
 ]),

 dict(id='S7a เตรียมงาน', g=7, bg='party', tod='sunset', cut=True, objs=[('grill',1150),('party_food',1900)],
  st={DC:dict(x=950,act='pick_veg',prop='tongs',face='happy',facing=1),Y:dict(x=1500,act='pick_veg',prop='ladle',face='happy',facing=1),DU:dict(x=2050,act='pick_veg',prop='green',face='happy',facing=-1),JK:dict(x=300,act='carry',prop='crate',face='happy',facing=1)}, beats=[
  dict(say=(NR,'ตั้งแต่หัวค่ำ | ทุกคนช่วยกันเตรียม ผัก หมู น้ำจิ้ม ทุกอย่างทำกันเอง',''), cam=('wide',), st={JK:dict(to=700)}),
  dict(say=(JK,'{4,2}หมูชุดนี้ห้ามไผแตะเด้อ | ผมจองไว้แล้ว!',''), cam=('close',JK), st={JK:dict(act='point',prop=None,face='proud')}),
  dict(say=(DC,'{0,0}จองได้ | แต่ต้องมาช่วยหั่นผักก่อน',''), cam=('two',JK,DC), st={DC:dict(face='laugh')}),
  dict(say=(JK,'{-2,0}โธ่ อ้าย...',''), cam=('close',JK), st={JK:dict(act='stand',face='hurt_joke')}),
  dict(say=(Y,'พี่เดือน ชิมน้ำจิ้มแน | เผ็ดพอบ่?',''), cam=('two',Y,DU), st={Y:dict(act='give',prop='spoon',facing=1)}),
  dict(say=(DU,'{0,0}แซ่บ! | ใส่พริกอีกนิด สิแซ่บกว่านี้',''), cam=('close',DU), st={DU:dict(act='stand',prop=None,face='laugh')}),
 ]),
 # ================= 7 ปาร์ตี้ของแรงงานไทย
 dict(id='S7 ปาร์ตี้', g=7, bg='party', tod='night', cut=True, objs=PARTY,
  st={DC:dict(x=1000,act='pick_veg',prop='tongs',face='happy',facing=1),Y:dict(x=1650,act='stand',face='happy',facing=-1),DU:dict(x=2050,act='stand',face='happy',facing=-1),JK:dict(x=550,act='stand',face='happy',facing=1)}, beats=[
  dict(dur=2.0, cam=('pan',500,1900), fx='sizzle'),
  dict(say=(NR,'คืนก่อนวันหยุด | ลานหลังโรงเรือนกลายเป็นงานเลี้ยงเล็ก ๆ ของคนไทยไกลบ้าน',''), cam=('wide',), fx='sizzle'),
  dict(say=(DC,'{0,0}หมูกระทะมาแล้ว! | ไผหิวมาก่อนเด้อ',''), cam=('close',DC), fx='sizzle'),
  dict(say=(Y,'ส้มตำจานนี้ | สูตรแม่คำแพงเด้อ',''), cam=('two',Y,DU), st={Y:dict(act='give',prop='tray',face='proud')}),
  dict(say=(DU,'{0,0}แซ่บ! | ตำได้คือแม่ค้าร้านดังเลยยอด',''), cam=('close',DU), st={DU:dict(face='laugh'),Y:dict(act='stand',prop=None,face='happy')}),
  dict(dur=1.2, cam=('med',JK), st={JK:dict(act='sing',prop='mic',face='happy',x=450)}),
  dict(say=(JK,'{-22,-6}โอ้... นวลน้องเอ๋ย... | คิดฮอดหลาย... ยามเดือนหงาย...',''), sing='off', cam=('med',JK), st={JK:dict(act='sing',prop='mic',face='proud')}),
  dict(dur=1.3, cam=('wide',), st={Y:dict(act='laugh',face='laugh'),DU:dict(act='laugh',face='laugh'),DC:dict(act='laugh',prop=None,face='laugh')}),
  dict(say=(Y,'มึงร้องเพลงหรือมึงไล่ผีวะ!',''), cam=('close',Y), st={Y:dict(act='point',face='laugh')}),
  dict(say=(JK,'{4,2}เสียงระดับนักร้องเมืองไทย | เด้ออ้าย!',''), cam=('close',JK), st={JK:dict(act='pat_chest',prop=None,face='proud')}),
  dict(say=(DC,'{0,0}ร้องเพลงกับกรน | ฟังยากพอ ๆ กันนั่นล่ะ!',''), cam=('close',DC), st={DC:dict(act='laugh',face='laugh'),Y:dict(act='stand')}),
  dict(dur=1.2, cam=('two',JK,DC), st={JK:dict(act='stand',face='hurt_joke'),DC:dict(face='laugh')}),
  dict(say=(DU,'{0,0}มา ๆ เต้นรำวงกันเลย | ยอด ลุกเร็ว!',''), cam=('close',DU), st={DU:dict(act='dance',face='laugh')}),
  dict(say=(Y,'{2,2}ผมเต้นบ่เป็นเด้อพี่!',''), cam=('close',Y), st={Y:dict(act='stand',face='hurt_joke')}),
  dict(say=(JK,'{4,2}บ่เป็นหยัง | เต้นคือผมนี่ บิดไปบิดมา!',''), cam=('close',JK), st={JK:dict(act='dance',face='laugh')}),
  dict(say=(NR,'ทั้งร้องทั้งเต้น | หัวเราะกันจนลืมไปว่า อยู่ไกลบ้านหลายพันกิโลเมตร',''), cam=('wide',), st={JK:dict(act='dance',face='laugh'),DU:dict(act='dance',face='laugh'),Y:dict(act='clap',face='laugh'),DC:dict(act='pick_veg',prop='tongs',face='happy')}),
  dict(dur=1.6, cam=('two',JK,DU), st={JK:dict(act='dance'),DU:dict(act='dance')}),
 ]),
 dict(id='S7b เป้าหมายชีวิต', g=7, bg='party', tod='night', cut=True, objs=PARTY,
  st={DC:dict(x=800,act='sit_floor',face='happy',facing=1),JK:dict(x=1200,act='sit_floor',face='happy',facing=1),DU:dict(x=1600,act='sit_floor',face='happy',facing=-1),Y:dict(x=2000,act='sit_floor',face='happy',facing=-1)}, beats=[
  dict(dur=1.4, cam=('wide',)),
  dict(say=(JK,'ถ้าได้เงินหลาย ๆ | พวกอ้ายสิกลับไทยไปเฮ็ดหยัง?',''), cam=('close',JK)),
  dict(say=(DC,'{0,0}อยากเปิดร้านเล็ก ๆ | อยู่กับเมีย',''), cam=('close',DC), st={DC:dict(face='soft')}),
  dict(say=(DU,'{0,0}อยากกลับไปอยู่กับลูก',''), cam=('close',DU), st={DU:dict(face='soft')}),
  dict(say=(Y,'ผมอยากสร้างบ้านให้แม่ | เปิดร้านอาหารเล็ก ๆ อยู่บ้าน | บ่ต้องจากลูกมาอีก',''), cam=('close',Y), st={Y:dict(face='soft')}),
  dict(say=(DC,'{0,0}ได้แน่นอน | เฮาสิช่วยกันไปให้ถึง',''), cam=('two',DU,Y), st={DC:dict(face='happy'),DU:dict(act='pat',face='happy'),Y:dict(face='happy')}),
  dict(say=(JK,'{4,2}ผมสิไปกินร้านอ้ายทุกวัน | แต่ขอติดไว้ก่อนเด้อ!',''), cam=('close',JK), st={JK:dict(face='laugh'),DU:dict(act='sit_floor')}),
  dict(dur=1.2, cam=('wide',), st={Y:dict(act='laugh',face='laugh'),DC:dict(act='laugh',face='laugh'),DU:dict(act='laugh',face='laugh')}),
  dict(dur=1.0, cam=('med',Y), st={Y:dict(act='phone_sit',prop='phone',face='happy'),DC:dict(act='sit_floor'),DU:dict(act='sit_floor')}),
  dict(say=(Y,'ใบข้าว! | เบิ่งนี่ งานเลี้ยงของพ่อกับหมู่ ๆ',''), cam=('med',Y), over='vcall', vc='bk', vface='awe', mface='laugh', vbg=(250,226,200)),
  dict(say=(BK,'{2,2}พ่อร้องเพลงให้หนูฟังแน!',''), cam=('med',Y), over='vcall', vc='bk', vface='laugh', mface='happy', vbg=(250,226,200)),
  dict(say=(Y,'{-26,-4}นอนหลับฝันดี... ใบข้าวน้อย | พ่ออยู่ไกล... แต่ใจพ่อ อยู่ข้างลูก...',''), sing='nice', cam=('close',Y), st={Y:dict(face='soft')}),
  dict(dur=2.0, keep=True, cam=('wide',), fx='clap', st={JK:dict(act='clap',face='laugh'),DC:dict(act='clap',face='happy'),DU:dict(act='clap',face='happy'),Y:dict(face='laugh')}),
  dict(say=(BK,'{2,2}พ่อเก่งที่สุดเลย!',''), cam=('med',Y), over='vcall', vc='bk', vface='laugh', mface='laugh', vbg=(250,226,200), st={JK:dict(act='sit_floor'),DC:dict(act='sit_floor'),DU:dict(act='sit_floor')}),
  dict(say=(DU,'{0,0}มา ๆ ถ่ายรูปหมู่ก่อน | ยอดยืนกลางเลย!',''), cam=('wide',), st={DU:dict(act='stand',x=1550,face='happy'),Y:dict(act='stand',prop=None,x=1300,face='happy',facing=0),JK:dict(act='stand',x=1000,face='laugh',facing=0),DC:dict(act='stand',x=800,to=1750,face='happy',facing=0)}),
  dict(dur=3.0, keep=True, cam=('wide',), over='partyselfie'),
 ]),
 # ================= 8 เพื่อนที่เหมือนครอบครัว
 dict(id='S8 เก็บงาน', g=8, bg='party', tod='late', cut=True, objs=[('grill',1150)],
  st={Y:dict(x=500,act='sweep',prop='broom',face='happy',facing=1),JK:dict(x=1000,act='carry',prop='tray',face='happy',facing=1),DU:dict(x=1600,act='carry',prop='bucket',face='happy',facing=-1),DC:dict(x=2000,act='carry',prop='crate',face='happy',facing=-1)}, beats=[
  dict(say=(NR,'หลังงานเลี้ยง | ทุกคนช่วยกันเก็บโต๊ะ ล้างจาน ทำความสะอาดจนเรียบร้อย',''), cam=('wide',), st={JK:dict(to=1500),DC:dict(to=1300)}),
 ]),
 dict(id='S8b หน้าห้องพัก', g=8, bg='yard', tod='night', cut=True,
  st={DC:dict(x=950,act='sit',face='soft',facing=1),Y:dict(x=1450,act='sit',face='soft',facing=-1),JK:dict(x=2300,act='stand',face='happy',facing=-1,vis=False)}, beats=[
  dict(dur=1.4, cam=('wide',)),
  dict(say=(Y,'{-2,0}ถ้าบ่มีพวกพี่ | ผมคงเหงาหลาย',''), cam=('close',Y)),
  dict(say=(DC,'{-2,0}อยู่ไกลบ้าน | เฮากะต้องเบิ่งแยงกัน',''), cam=('two',DC,Y), st={DC:dict(act='pat',face='happy')}),
  dict(say=(Y,'ครับพี่ | ผมสิเบิ่งแยงพวกพี่คือกัน',''), cam=('close',Y), st={Y:dict(face='happy'),DC:dict(act='sit')}),
  dict(dur=1.0, cam=('med',Y), st={Y:dict(act='phone_sit',prop='phone')}),
  dict(say=(NR,'ยอดส่งรูปงานเลี้ยงให้แม่ | พร้อมข้อความสั้น ๆ',''), cam=('med',Y), over='sendphoto'),
  dict(dur=1.8, keep=True, cam=('med',Y), over='sendphoto'),
  dict(say=(NR,'ไม่นาน | แม่ก็ส่งข้อความเสียงกลับมา',''), cam=('close',Y), st={Y:dict(face='happy')}),
  dict(say=(KP,'{-2,0}แม่ดีใจนำเด้อลูก | หมู่ดีแบบนี้ รักษาไว้เด้อ',''), tel=True, cam=('close',Y), st={Y:dict(face='soft')}),
  dict(say=(JK,'{4,2}อ้าย! เข้ามานอนได้แล้ว | มื้ออื่นวันหยุด ผมสิกรนแต่หัววัน!',''), cam=('two',Y,JK), st={JK:dict(vis=True,x=2300,to=1900,face='laugh'),Y:dict(act='sit',prop=None,face='laugh')}),
  dict(dur=1.2, cam=('wide',), st={Y:dict(act='laugh',face='laugh'),DC:dict(act='laugh',face='laugh')}),
  dict(dur=3.0, keep=True, cam=('wide',), fx='fadeout', st={Y:dict(act='stand',to=2600,facing=1,face='happy'),DC:dict(act='stand',to=2500,facing=1,face='happy'),JK:dict(to=2700,facing=1)}),
 ]),
]

NOMUSIC=True     # ไม่มีดนตรีประกอบ (ร้องเพลงสดแบบไม่มีดนตรีตามบท)
DIEGETIC=True    # ใช้เฉพาะเสียงพูด + เสียงที่เกิดจริงในฉาก
MINFX=True       # เอฟเฟกต์เท่าที่จำเป็นต่อเรื่อง: นาฬิกาปลุก หมูกระทะฉ่า ปรบมือ หัวเราะ (ไม่มีเสียงซ่าปูพื้น)
LAUGHFX=True     # ตอนสนุก: ใส่เสียงหัวเราะจริงของตัวละครในช็อตหัวเราะที่ไม่มีบท
HUMAN=True       # ทำนองพูดแบบคน (voice_human): ต้นวลีสูง ท้ายประโยคตก ผู้บรรยายหายใจก่อนพูด
# เสียงหัวเราะจริงของตัวละคร (voice_extra.py สร้างไฟล์ laugh_<who>.wav) ใช้ในช็อตหัวเราะที่ไม่มีบทพูด
LAUGH={'yod':'ฮ่า ฮ่า ฮ่า ฮ่า','jack':'ฮ่า ฮ่า ฮ่า ฮ่า ฮ่า','dech':'ฮ่า ฮ่า ฮ่า','duean':'ฮ่า ฮ่า ฮ่า ฮ่า'}
# เสียงล็อกตามไบเบิล (ห้ามสลับ) + ตัวละครใหม่ตอนที่ 3: พี่เดือน (หญิงวัยกลางคน ชัดถ้อยชัดคำ) เถ้าแก่ฮัน (ชายเกาหลี พูดเกาหลี)
VOICES={'nar':('th-TH-NiwatNeural',-5,4),'yod':('th-TH-NiwatNeural',-1,-6),'dech':('th-TH-NiwatNeural',-6,-22),'jack':('th-TH-NiwatNeural',8,22),
        'kp':('th-TH-PremwadeeNeural',-12,-30),'bk':('th-TH-PremwadeeNeural',2,42),'sp':('th-TH-PremwadeeNeural',4,-14),
        'duean':('th-TH-PremwadeeNeural',-3,-6),'han':('ko-KR-InJoonNeural',-8,-12)}
EQ={'nar':'highpass=f=90,equalizer=f=200:t=q:w=1:g=-2','yod':'highpass=f=80','dech':'highpass=f=70,equalizer=f=180:t=q:w=1:g=2','jack':'highpass=f=100',
    'kp':'highpass=f=110,lowpass=f=7500,equalizer=f=900:t=q:w=1:g=2','bk':'highpass=f=140','sp':'highpass=f=100,equalizer=f=400:t=q:w=1:g=2',
    'duean':'highpass=f=120,equalizer=f=2500:t=q:w=1:g=2','han':'highpass=f=80,equalizer=f=160:t=q:w=1:g=2'}
