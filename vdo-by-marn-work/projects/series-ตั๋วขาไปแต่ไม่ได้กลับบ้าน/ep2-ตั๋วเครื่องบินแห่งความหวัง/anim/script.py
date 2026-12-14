# ซีรีส์ "ตั๋วขาไป...แต่ไม่ได้กลับบ้าน" · ตอนที่ 2 ตั๋วเครื่องบินแห่งความหวัง · 2D หัวกลม / ฉาก 2.5D · 9:16
# เรื่องแต่ง ได้รับแรงบันดาลใจจากข่าวแรงงานไทยในต่างประเทศ · ไม่เปิดเผยตอนจบล่วงหน้า · ไม่มีเลข EP / ไม่มี "โปรดติดตามตอนต่อไป" · ไม่มีป้าย AI / โลโก้
# ตามคำสั่งตอนที่ 2: บทพูดภาษาอีสานปนกลาง · ผู้บรรยายภาษาไทยกลาง · ไม่มีดนตรี · ไม่มีเสียงซ่าปูพื้น · จังหวะกระชับ · บทพูดไม่ทับกัน
Y,KP,BK,SP,DC,JK,NR='yod','kp','bk','sp','dech','jack','nar'
NAMES={'yod':'ยอด','kp':'แม่คำแพง','bk':'ใบข้าว','sp':'น้าสมพร','dech':'พี่เดช','jack':'แจ็ค','nar':'ผู้บรรยาย'}
NCOL={k:(255,255,255) for k in NAMES}
TEMPO=1.0; PIECE_GAP=0.15; HOLD_K=0.4; SILENT_K=0.55; SILENT_MIN=0.9; FMIN=0.6   # จังหวะกระชับ (แบบเดียวกับตอนที่ 1 ฉบับตัดช่วงเงียบ)
NOLOGO=True; DRAMA=True
TARGET={}
SCENES=[
 # ================= 1 คืนก่อนเดินทาง
 dict(id='S1 จัดกระเป๋า', g=1, bg='house_in', tod='night', objs=[('suitcase_open',1150),('lamp',1900,1,1250)],
  st={KP:dict(x=650,act='sit_floor',face='soft',facing=1),Y:dict(x=1650,act='sit_floor',face='neutral',facing=-1),BK:dict(x=2300,act='stand',face='neutral',facing=-1,vis=False)}, beats=[
  dict(dur=2.0, cam=('pan',500,1900), st={KP:dict(act='write_floor')}),
  dict(say=(NR,'คืนสุดท้ายก่อนวันเดินทาง | บ้านไม้หลังเดิม ดูเงียบกว่าทุกคืน',''), cam=('at',1150,1700,1700,1000), st={KP:dict(act='offer_floor',prop='shirt',face='soft'),Y:dict(face='soft')}),
  dict(say=(NR,'แม่คำแพงช่วยลูกชายจัดกระเป๋า | เสื้อผ้า เอกสาร ของใช้ ถูกพับอย่างตั้งใจทีละชิ้น',''), cam=('pan',700,1600), st={KP:dict(act='write_floor',prop=None),Y:dict(act='crouch_pick',prop='shirt',to=1450,face='neutral')}),
  dict(say=(KP,'{-2,0}เสื้อหนาวเอาไปนำเด้อ | ได้ยินว่าพุ้นหนาวหลาย',''), cam=('close',KP), st={KP:dict(act='give',prop='shirt',face='worry')}),
  dict(say=(Y,'ครับแม่ | เอกสารลูกกะใส่ซองไว้ครบแล้ว',''), cam=('close',Y), st={Y:dict(act='receive',prop='folder',face='soft'),KP:dict(act='sit_floor',prop=None)}),
  dict(say=(KP,'{-2,0}พาสปอร์ต ตั๋วเครื่องบิน | กวดเบิ่งอีกเทื่อหนึ่งเด้อลูก',''), cam=('two',KP,Y), st={Y:dict(act='read_floor',prop='folder')}),
  dict(dur=2.2, over='ticket', cam=('med',Y)),
  dict(say=(Y,'ครบแล้วแม่ | พาสปอร์ต ตั๋ว ใบรับรองครบหมด',''), cam=('close',Y), st={Y:dict(face='happy')}),
  dict(say=(KP,'{-2,0}แล้วน้ำพริกแม่ตำให้ใหม่ | ใส่กระปุกไว้ในกระเป๋าแล้วเด้อ',''), cam=('close',KP), st={KP:dict(act='give',prop='jar',face='soft')}),
  dict(say=(Y,'โอ๊ย แม่ | ไปเกาหลีกะยังมีน้ำพริกแม่นำ',''), cam=('two',KP,Y), st={Y:dict(act='receive',prop='jar',face='laugh'),KP:dict(act='sit_floor',prop=None,face='happy')}),
  dict(say=(KP,'{-2,0}กินข้าวบ่ลำ | กะเอาน้ำพริกแม่คลุกกิน',''), cam=('close',KP)),
  dict(dur=2.6, cam=('at',2000,1900,1200,1000), st={BK:dict(vis=True,x=2300,to=1300,act='stand',face='happy',facing=-1),Y:dict(act='sit_floor',prop=None,facing=-1)}),
  dict(dur=2.0, cam=('insert',BK), objs=[('suitcase_open',1150),('lamp',1900,1,1250),('doll',1180,-150)], st={BK:dict(act='crouch_pick',face='happy')}),
  dict(say=(Y,'เอาตุ๊กตาให้พ่อเฮ็ดหยัง?',''), cam=('two',Y,BK), objs=[('suitcase_open',1150),('lamp',1900,1,1250),('doll',1180,-150)], st={Y:dict(face='puzzled',facing=-1),BK:dict(act='stand',facing=1)}),
  dict(say=(BK,'เวลาเหงา | พ่อสิได้มีหมู่นอน',''), cam=('close',BK), objs=[('suitcase_open',1150),('lamp',1900,1,1250),('doll',1180,-150)], st={BK:dict(face='soft')}),
  dict(dur=1.6, cam=('ecu',Y), objs=[('suitcase_open',1150),('lamp',1900,1,1250),('doll',1180,-150)], st={Y:dict(face='holdtears_light')}),
  dict(say=(Y,'ขอบใจเด้อลูก | พ่อสิกอดมันนอนทุกคืนเลย',''), cam=('two',Y,BK), objs=[('suitcase_open',1150),('lamp',1900,1,1250),('doll',1180,-150)], st={Y:dict(face='soft')}),
  dict(say=(BK,'พ่อ | เกาหลีมีหิมะแท้บ่?',''), cam=('close',BK), objs=[('suitcase_open',1150),('lamp',1900,1,1250),('doll',1180,-150)], st={BK:dict(face='happy')}),
  dict(say=(Y,'มีลูก | ถ้าหิมะตก พ่อสิถ่ายรูปมาให้เบิ่ง',''), cam=('close',Y), objs=[('suitcase_open',1150),('lamp',1900,1,1250),('doll',1180,-150)], st={Y:dict(face='happy',act='sit_floor',prop=None)}),
  dict(say=(BK,'สัญญาเด้อ!',''), cam=('two',Y,BK), objs=[('suitcase_open',1150),('lamp',1900,1,1250),('doll',1180,-150)], st={BK:dict(act='point',face='laugh')}),
  dict(say=(Y,'สัญญาจ้า | ไปนอนได้แล้ว พรุ่งนี้ต้องตื่นเช้า',''), cam=('close',Y), objs=[('suitcase_open',1150),('lamp',1900,1,1250),('doll',1180,-150)]),
  dict(say=(NR,'ก่อนปิดกระเป๋า | แม่หยิบซองสีน้ำตาลออกมาจากใต้หมอน',''), cam=('med',KP), objs=[('suitcase_open',1150),('lamp',1900,1,1250),('doll',1180,-150)], st={KP:dict(act='give',prop='envelope',face='soft')}),
  dict(say=(KP,'{-4,-2}อันนี้เงินเก็บแม่ | เอาไว้ใช้ยามฉุกเฉินเด้อ',''), cam=('close',KP), objs=[('suitcase_open',1150),('lamp',1900,1,1250),('doll',1180,-150)]),
  dict(say=(Y,'แม่เก็บไว้ใช้เถาะ | ลูกไปหาเงิน บ่แม่นไปเอาเงินแม่',''), cam=('close',Y), objs=[('suitcase_open',1150),('lamp',1900,1,1250),('doll',1180,-150)], st={Y:dict(face='sad')}),
  dict(say=(KP,'{-6,-4}เอาไปเถาะลูก | แม่เป็นห่วง',''), cam=('two',KP,Y), objs=[('suitcase_open',1150),('lamp',1900,1,1250),('doll',1180,-150)], st={KP:dict(face='holdtears_light',x=1100,to=1250)}),
  dict(dur=2.6, cam=('wide',), objs=[('suitcase_open',1150),('lamp',1900,1,1250),('doll',1180,-150)], st={KP:dict(act='hug',prop=None,face='holdtears_light',x=1300),Y:dict(act='hug',face='holdtears_light',x=1550),BK:dict(act='hug',face='sad',x=1800,facing=-1)}),
 ]),
 # ================= 2 มื้อสุดท้ายก่อนเดินทาง
 dict(id='S2 มื้อสุดท้าย', g=2, bg='thai_house', tod='dawn', objs=[('tray',900),('suitcase',2150)],
  st={KP:dict(x=560,act='eat_floor',face='soft',facing=1),Y:dict(x=1250,act='eat_floor',face='neutral',facing=-1),BK:dict(x=900,act='eat_floor',face='happy',facing=1,z=0.15),SP:dict(x=1700,act='eat_floor',face='happy',facing=-1,z=-0.1)}, beats=[
  dict(dur=2.0, cam=('at',1100,1900,1500)),
  dict(say=(NR,'เช้ามืดวันเดินทาง | แม่ตื่นมาทำกับข้าวที่ลูกชายชอบไว้เต็มสำรับ',''), cam=('at',900,2200,900)),
  dict(say=(NR,'ข้าวเหนียว น้ำพริก ไข่เจียว | อาหารธรรมดา ที่ยอดกินมาทั้งชีวิต',''), cam=('two',Y,BK)),
  dict(dur=2.0, cam=('close',KP), st={KP:dict(face='soft')}),
  dict(say=(KP,'{-2,0}ไปอยู่พุ้น | อย่าลืมกินข้าวให้ตรงเวลาเด้อ',''), cam=('close',KP)),
  dict(say=(Y,'ฮู้แล้วแม่ | ลูกโตแล้ว',''), cam=('close',Y), st={Y:dict(face='smile_small')}),
  dict(say=(KP,'{-4,-2}โตปานใด๋ | กะยังเป็นลูกแม่คือเก่า',''), cam=('two',KP,Y), st={KP:dict(face='holdtears_light'),Y:dict(face='soft')}),
  dict(say=(BK,'พ่อ ป้อนหนูแหน่ | คือตอนหนูยังน้อย',''), cam=('close',BK), st={BK:dict(face='happy')}),
  dict(say=(Y,'มา ๆ ลูกสาวพ่อ | อ้าปากกว้าง ๆ',''), cam=('two',Y,BK), st={Y:dict(act='give',prop='rice',face='laugh'),BK:dict(face='laugh')}),
  dict(dur=1.8, cam=('two',Y,BK), st={BK:dict(face='happy'),Y:dict(act='eat_floor',prop=None,face='happy')}),
  dict(say=(BK,'พ่อ | ไปพุ้นพ่อสิกินหยัง?',''), cam=('close',BK), st={BK:dict(act='eat_floor')}),
  dict(say=(Y,'กินข้าวคือเฮานี่ล่ะลูก | แต่บ่แซ่บเท่าฝีมือย่า',''), cam=('close',Y), st={Y:dict(face='laugh')}),
  dict(say=(KP,'{-2,0}ปากหวานแท้ลูกคนนี้',''), cam=('two',KP,Y), st={KP:dict(face='happy')}),
  dict(say=(KP,'{-4,-2}ไปอยู่พุ้น | ไผมาชวนให้จ่ายเงิน อย่าฟ่าวเชื่อเด้อ',''), cam=('close',KP), st={KP:dict(face='worry')}),
  dict(say=(Y,'ครับแม่ | ลูกสิระวังตัว',''), cam=('close',Y), st={Y:dict(face='soft')}),
  dict(say=(SP,'{0,0}กินให้อิ่มเด้อยอด | รถสิออกตอนหกโมง',''), cam=('close',SP)),
  dict(say=(Y,'ครับน้า | ขอบคุณน้าหลายที่ไปส่ง',''), cam=('wide',)),
  dict(say=(SP,'{0,0}น้าห่อข้าวต้มมัดไว้ให้แล้ว | ไว้กินบนรถเด้อ',''), cam=('close',SP), st={SP:dict(act='give',prop='snack',face='happy')}),
 ]),
 # ================= 3 เดินทางไปสนามบิน
 dict(id='S3 ในรถ', g=3, bg='van_in', tod='morning', cut=True,
  st={Y:dict(x=1300,act='sit',face='soft',facing=-1),BK:dict(x=1000,act='sleep_sit',face='sleepy',facing=1),KP:dict(x=1900,act='sit',face='soft',facing=-1)}, beats=[
  dict(say=(NR,'น้าสมพรกับญาติขับรถพาทั้งครอบครัว | จากหมู่บ้านไปสนามบินสุวรรณภูมิ',''), cam=('wide',)),
  dict(say=(NR,'ใบข้าวหลับหนุนตักพ่อ | ยอดลูบหัวลูกเบา ๆ ตลอดทาง',''), cam=('two',Y,BK), st={Y:dict(act='pat')}),
  dict(dur=2.0, cam=('ecu',Y), st={Y:dict(act='sit',face='blank')}),
  dict(say=(NR,'ทุ่งนา บ้านเรือน ต้นไม้ที่คุ้นตา | ค่อย ๆ เลื่อนผ่านหน้าต่างไปทีละอย่าง',''), cam=('at',1200,1100,1300)),
  dict(say=(KP,'{-6,-4}หลับสาก่อนลูก | ทางยังอีกไกล',''), cam=('close',KP)),
  dict(say=(Y,'บ่ง่วงดอกแม่ | ลูกอยากเบิ่งบ้านเฮาไว้ให้ดน ๆ',''), cam=('close',Y), st={Y:dict(face='soft')}),
  dict(say=(BK,'{-8,-4}พ่อ... | ฮอดแล้วบ่?',''), cam=('two',Y,BK), st={BK:dict(face='sleepy')}),
  dict(say=(Y,'ยังลูก | นอนต่อเลย พ่ออยู่นี่',''), cam=('two',Y,BK), st={Y:dict(act='pat')}),
 ]),
 dict(id='S3b สนามบิน', g=3, bg='airport', tod='late_morning', cut=True, objs=[('suitcase',1500)],
  st={SP:dict(x=500,act='stand',face='happy',facing=1),KP:dict(x=850,act='stand',face='soft',facing=1),Y:dict(x=1250,act='stand',face='awe',facing=0),BK:dict(x=1700,act='stand',face='happy',facing=-1)}, beats=[
  dict(dur=1.8, cam=('wide',)),
  dict(say=(NR,'สนามบินกว้างกว่าที่ทุกคนเคยเห็น | ผู้คนเดินลากกระเป๋าสวนกันไปมา',''), cam=('at',1200,1300,1615,1300)),
  dict(say=(BK,'ว้าว! | เครื่องบินลำใหญ่แท้!',''), cam=('close',BK), st={BK:dict(act='point',face='awe')}),
  dict(say=(SP,'{0,0}ยอด | น้าไปถามเคาน์เตอร์ให้แล้ว | ยังมีเวลาอีกชั่วโมงหนึ่ง',''), cam=('two',SP,Y), st={BK:dict(act='stand',face='happy')}),
  dict(say=(SP,'{2,0}มา ๆ ถ่ายรูปหมู่กันก่อน | ยิ้มเด้อ หนึ่ง สอง สาม!',''), cam=('close',SP), st={SP:dict(act='phone',prop='phone',face='laugh')}),
  dict(dur=2.2, over='famselfie', cam=('wide',), st={Y:dict(face='happy'),KP:dict(face='happy')}),
  dict(say=(BK,'พ่อโทรหาหนูทุกมื้อได้บ่?',''), cam=('two',BK,Y), st={SP:dict(act='stand',prop=None),Y:dict(facing=1)}),
  dict(say=(Y,'พ่อสิพยายามโทรหาทุกมื้อเลย',''), cam=('close',Y), st={Y:dict(face='soft')}),
 ]),
 # ================= 4 การจากลา
 dict(id='S4 จากลา', g=4, bg='airport', tod='late_morning', cut=True, objs=[('suitcase',1500)],
  st={KP:dict(x=850,act='stand',face='soft',facing=1),Y:dict(x=1250,act='stand',face='soft',facing=-1),BK:dict(x=500,act='stand',face='sad',facing=1),SP:dict(x=250,act='stand',face='sad',facing=1,z=-0.15)}, beats=[
  dict(say=(NR,'ก่อนถึงประตูผู้โดยสารขาออก | แม่หยิบด้ายสายสิญจน์ออกมา ผูกข้อมือให้ลูกชาย',''), cam=('two',KP,Y), st={KP:dict(act='give')}),
  dict(dur=2.6, over='wrist', cam=('two',KP,Y)),
  dict(say=(KP,'{-6,-4}ขอให้ไปดีมาดี | ปลอดภัยเด้อลูก',''), cam=('close',KP), st={KP:dict(act='stand',face='holdtears_light')}),
  dict(say=(Y,'ครับแม่ | ลูกสิดูแลโตเองดี ๆ',''), cam=('close',Y), st={Y:dict(face='holdtears_light')}),
  dict(say=(SP,'{0,0}ทางนี้บ่ต้องห่วงเด้อยอด | น้ากับแม่สิเบิ่งใบข้าวให้',''), cam=('close',SP), st={SP:dict(face='soft')}),
  dict(say=(Y,'ขอบคุณหลายครับน้า | ฝากแม่กับลูกนำเด้อ',''), cam=('close',Y)),
  dict(say=(KP,'{-4,-2}เครื่องลงแล้ว | โทรบอกแม่เด้อ',''), cam=('close',KP), st={KP:dict(face='worry')}),
  dict(say=(Y,'ครับแม่ | ลงปุ๊บ ลูกสิโทรปั๊บ',''), cam=('close',Y), st={Y:dict(face='smile_small')}),
  dict(dur=1.6, cam=('wide',), st={BK:dict(to=1080,face='holdtears')}),
  dict(dur=1.8, cam=('two',Y,BK), st={Y:dict(act='crouch_hug',face='holdtears_light'),BK:dict(act='hug',face='holdtears')}),
  dict(say=(BK,'{-6,-2}หนูอยากให้พ่อกลับมาไว ๆ',''), cam=('close',BK)),
  dict(say=(Y,'รอพ่อเด้อหล่า | อยู่กับย่า ฟังย่าเด้อลูก',''), cam=('close',Y), st={Y:dict(face='holdtears_light')}),
  dict(dur=2.4, cam=('wide',), objs=[], st={Y:dict(act='stand',to=2000,facing=1,face='soft'),BK:dict(act='stand',face='holdtears',to=900),KP:dict(act='hold_small')}),
  dict(dur=1.4, cam=('med',Y), objs=[], st={Y:dict(act='wave',facing=-1,face='smile_small')}),
  dict(dur=1.4, cam=('two',BK,KP), objs=[], st={BK:dict(act='wave',face='holdtears'),SP:dict(act='wave')}),
  dict(dur=1.2, cam=('med',Y), objs=[], st={Y:dict(act='wave',face='holdtears_light')}),
  dict(say=(NR,'แม่ยืนมองอยู่ตรงนั้น | จนลูกชายหายไปจากสายตา',''), cam=('close',KP), objs=[], st={Y:dict(vis=False),KP:dict(face='holdtears',act='stand')}),
 ]),
 # ================= 5 ขึ้นเครื่องบินครั้งแรก
 dict(id='S5 ในเครื่อง', g=5, bg='cabin', tod='late_morning', cut=True, st={Y:dict(x=-150,act='stand',face='awe',facing=1)}, beats=[
  dict(dur=2.0, cam=('wide',), st={Y:dict(to=900)}),
  dict(say=(NR,'ยอดเดินเข้ามาในเครื่องบิน | มองหาเลขที่นั่ง อย่างตื่นเต้น',''), cam=('med',Y), st={Y:dict(face='awe')}),
  dict(dur=1.6, cam=('close',Y), st={Y:dict(act='sit',face='happy')}),
  dict(say=(NR,'เขาคาดเข็มขัดนิรภัย | ตามที่เห็นคนข้าง ๆ ทำ แล้วยิ้มกับตัวเองเบา ๆ',''), cam=('close',Y), st={Y:dict(face='smile_small')}),
  dict(dur=1.6, cam=('at',1600,1200,1000,900)),
 ]),
 dict(id='S5b ขึ้นบิน', g=5, bg='sky_travel', tod='late_morning', cut=True, st={}, beats=[
  dict(dur=3.6, cam=('wide',), fx='plane'),
 ]),
 dict(id='S5c ดูรูป', g=5, bg='cabin', tod='afternoon', cut=True, st={Y:dict(x=900,act='phone_sit',prop='phone',face='soft',facing=1)}, beats=[
  dict(say=(Y,'{-6,-4}ผมบ่เคยขึ้นเครื่องบินมาก่อน',''), cam=('med',Y), over='phonephoto'),
  dict(say=(Y,'{-6,-4}มื้อนั้นผมทั้งตื่นเต้น | ทั้งคิดฮอดบ้าน',''), cam=('close',Y), over='drawing', st={Y:dict(face='holdtears_light')}),
  dict(say=(Y,'{-6,-4}แต่ความหวัง | มันใหญ่กว่าความกลัว',''), cam=('at',1300,1300,1200,1000), st={Y:dict(face='soft')}),
  dict(say=(NR,'ด้านนอกหน้าต่าง | ทะเลเมฆสีขาวทอดยาวไม่มีที่สิ้นสุด',''), cam=('at',1600,1200,1000,800), st={Y:dict(act='sit',prop=None,facing=1)}),
  dict(say=(NR,'บ้านไม้หลังเก่า | อยู่ไกลออกไปทุกนาที',''), cam=('ecu',Y), st={Y:dict(face='blank')}),
 ]),
 # ================= 6 ถึงประเทศเกาหลี
 dict(id='S6 ถึงเกาหลี', g=6, bg='kor_land', tod='afternoon', cut=True, objs=[('suitcase',1500)],
  st={Y:dict(x=1250,act='stand',face='awe',facing=0)}, beats=[
  dict(dur=1.8, cam=('wide',)),
  dict(say=(NR,'หลายชั่วโมงต่อมา | ยอดก้าวออกมาจากสนามบินในเกาหลี',''), cam=('med',Y)),
  dict(say=(NR,'ป้ายภาษาที่อ่านไม่ออก ตึกสูง รถที่วิ่งขวักไขว่ | ทุกอย่างแปลกตาไปหมด',''), cam=('at',1200,1100,1615,1300), st={Y:dict(facing=-1,face='puzzled')}),
 ]),
 dict(id='S6b รถรับส่ง', g=6, bg='van_out', tod='afternoon', cut=True, st={}, beats=[
  dict(dur=2.4, cam=('wide',)),
 ]),
 dict(id='S6c ในรถ', g=6, bg='van_in', tod='afternoon', cut=True, st={Y:dict(x=1300,act='sit',face='awe',facing=-1)}, beats=[
  dict(say=(NR,'รถรับส่งพาเขาออกจากเมือง | ผ่านถนน ภูเขา และโรงเรือนเรียงกันสุดสายตา',''), cam=('at',1200,1100,1300)),
  dict(say=(NR,'ก่อนขึ้นรถ | ยอดก้มหัวทักทายคนขับ ด้วยคำแรกที่ใบข้าวสอน',''), cam=('close',Y), st={Y:dict(face='smile_small')}),
  dict(say=(Y,'{-4,0}อันยองฮาเซโยครับ',''), cam=('close',Y), st={Y:dict(act='bow',face='happy')}),
  dict(say=(Y,'{-6,-4}ใบข้าวเอ้ย | พ่อเว้าได้แล้วเด้อ',''), cam=('ecu',Y), st={Y:dict(act='sit',face='laugh')}),
 ]),
 dict(id='S6d โรงเรือน', g=6, bg='greenhouse', tod='golden', cut=True, objs=[('suitcase',1600)], st={Y:dict(x=1200,act='stand',face='happy',facing=0)}, beats=[
  dict(dur=1.8, cam=('wide',)),
  dict(dur=1.6, cam=('med',Y), st={Y:dict(act='phone',prop='phone')}),
  dict(say=(Y,'แม่ เบิ่งดู! | ลูกฮอดเกาหลีแล้วเด้อ!',''), cam=('med',Y), over='vcall', vc='kp', vface='happy', mface='laugh'),
  dict(say=(KP,'{-2,0}ฮอดแล้วกะดี | ตั้งใจทำงาน ดูแลโตเองนำ',''), cam=('med',Y), over='vcall', vc='kp', vface='soft'),
  dict(say=(KP,'{-2,0}พุ้นหนาวบ่ลูก?',''), cam=('med',Y), over='vcall', vc='kp', vface='worry'),
  dict(say=(Y,'เย็น ๆ ครับแม่ | แต่ยังบ่หนาวปานใด',''), cam=('close',Y), st={Y:dict(face='happy')}),
  dict(say=(BK,'พ่อ! | หนูเห็นพ่อแล้ว!',''), cam=('med',Y), over='vcall', vc='bk', vface='laugh'),
  dict(say=(Y,'เห็นแล้วลูก | คืนนี้พ่อสิโทรไปอีกเด้อ',''), cam=('close',Y), st={Y:dict(face='laugh')}),
 ]),
 # ================= 7 พบเพื่อนร่วมห้อง
 dict(id='S7 ห้องพัก', g=7, bg='dorm_s', tod='sunset', cut=True, objs=[('suitcase',2150)],
  st={DC:dict(x=700,act='sit_floor',face='neutral',facing=1),JK:dict(x=1150,act='eat_sit',prop='noodle',face='happy',facing=1),Y:dict(x=2500,act='stand',face='neutral',facing=-1)}, beats=[
  dict(say=(NR,'ห้องพักคนงานเล็ก ๆ | คือบ้านหลังใหม่ของยอดนับจากวันนี้',''), cam=('wide',), st={Y:dict(to=1750)}),
  dict(say=(DC,'{0,0}คนไทยมาใหม่บ้อ | เข้ามาเลย บ่ต้องเกรงใจ',''), cam=('close',DC), st={DC:dict(act='stand',face='happy')}),
  dict(say=(Y,'สวัสดีครับพี่ | ผมชื่อยอด มาจากบ้านเฮาคือกันครับ',''), cam=('two',DC,Y), st={Y:dict(act='bow',face='smile_small')}),
  dict(say=(JK,'อ้าย | มีน้ำพริกหรือปลาร้ามานำบ่?',''), cam=('close',JK), st={JK:dict(act='stand',prop=None,face='laugh'),Y:dict(act='stand')}),
  dict(say=(Y,'ยังบ่ทันถามชื่อกันเลย | ถามหาของกินแล้วติ!',''), cam=('two',JK,Y), st={Y:dict(face='laugh')}),
  dict(dur=1.4, cam=('wide',), st={DC:dict(act='laugh',face='laugh'),JK:dict(act='laugh',face='laugh'),Y:dict(act='laugh',face='laugh')}),
  dict(say=(Y,'แต่มีแท้เด้อ | แม่ตำน้ำพริกให้มาเต็มกระปุก',''), cam=('close',Y), st={Y:dict(act='give',prop='jar',face='happy'),DC:dict(act='stand',face='happy'),JK:dict(act='stand',face='happy')}),
  dict(say=(JK,'{4,4}โอ้โห! | คืนนี้ได้กินข้าวแซ่บแล้ว!',''), cam=('close',JK), st={JK:dict(act='clap',face='laugh'),Y:dict(act='stand',prop=None)}),
  dict(say=(DC,'{0,0}ข่อยชื่อเดช | ส่วนนี่แจ็ค กินเก่งที่สุดในห้อง',''), cam=('two',DC,JK), st={DC:dict(act='point',face='happy'),JK:dict(act='stand',face='happy'),Y:dict(act='stand',face='happy')}),
  dict(say=(JK,'กินเก่งแต่เฮ็ดงานกะเก่งเด้อ!',''), cam=('close',JK), st={JK:dict(act='pat_chest',face='proud'),DC:dict(act='stand')}),
  dict(say=(DC,'{0,0}แล้วกะชอบร้องเพลง | แต่ข่อยห้ามร้องตอนกลางคืน',''), cam=('close',DC), st={DC:dict(face='laugh')}),
  dict(say=(JK,'ห้ามเพราะร้องเพราะโพด | กลัวคนอื่นนอนบ่หลับ',''), cam=('close',JK), st={JK:dict(act='stand',face='proud')}),
  dict(say=(DC,'{0,0}เพราะหยังละ | เพี้ยนจนหมาเห่า',''), cam=('two',DC,JK), st={DC:dict(act='point',face='laugh'),JK:dict(face='puzzled')}),
  dict(say=(NR,'พี่เดชพาเดินดูที่พัก | ห้องน้ำ ห้องครัว แล้วช่วยปูที่นอนให้',''), cam=('two',DC,Y), st={DC:dict(act='point',to=1450,facing=1),Y:dict(to=1950,facing=-1)}),
  dict(say=(DC,'{0,0}ห้องน้ำอยู่ทางนั้น | ครัวใช้ร่วมกัน กินแล้วล้างให้เรียบร้อยเด้อ',''), cam=('close',DC), st={DC:dict(act='stand')}),
  dict(say=(Y,'ครับพี่ | ผมสิบ่ให้พี่ลำบากใจ',''), cam=('close',Y), st={Y:dict(face='soft')}),
  dict(say=(DC,'{-2,0}มาใหม่ ๆ มันคิดฮอดบ้านทุกคน | ข่อยมาหกปีแล้ว ยังคิดฮอดอยู่',''), cam=('close',DC), st={DC:dict(face='soft')}),
  dict(say=(DC,'{-2,0}มีหยังบ่เข้าใจ ถามข่อยได้ตลอดเด้อ | อย่าเก็บไว้คนเดียว',''), cam=('two',DC,Y), st={DC:dict(act='pat')}),
  dict(say=(Y,'ขอบคุณหลายครับพี่เดช',''), cam=('close',Y), st={Y:dict(face='happy')}),
  dict(say=(JK,'กินบะหมี่ก่อนอ้าย | คืนแรกท้องว่างนอนบ่หลับดอก',''), cam=('two',JK,Y), st={JK:dict(act='give',prop='noodle',to=1650,face='happy')}),
  dict(say=(Y,'ขอบใจหลายเด้อแจ็ค',''), cam=('close',Y), st={Y:dict(act='receive',prop='noodle',face='happy'),JK:dict(act='stand',prop=None)}),
  dict(say=(NR,'คืนนั้น บะหมี่ร้อน ๆ กับน้ำพริกของแม่ | กลายเป็นมื้อแรกในต่างแดน ที่อบอุ่นกว่าที่คิด',''), cam=('wide',), st={Y:dict(act='eat_sit',prop='noodle',x=1700),JK:dict(act='eat_sit',prop='noodle',x=1250,facing=1),DC:dict(act='eat_sit',prop='noodle',x=800,facing=1)}),
  dict(say=(JK,'{4,4}น้ำพริกแม่อ้ายแซ่บหลาย!',''), cam=('close',JK), st={JK:dict(face='laugh')}),
 ]),
 # ================= 8 คืนแรกในต่างแดน
 dict(id='S8 คืนแรก', g=8, bg='dorm_s', tod='night', cut=True, objs=[('doll',1530,-10)],
  st={Y:dict(x=1250,act='phone_sit',prop='phone',face='soft',facing=1),JK:dict(x=500,act='lie',face='sleepy',facing=1),DC:dict(x=2150,act='lie',face='sleepy',facing=-1)}, beats=[
  dict(say=(NR,'ก่อนนอน | ยอดโทรหาลูกสาวตามที่สัญญาไว้',''), cam=('med',Y)),
  dict(say=(BK,'{-4,-2}พ่อกลับมาได้แล้ว | หนูคิดฮอด',''), cam=('med',Y), over='vcall', vc='bk', vface='sad', mface='soft', vbg=(80,70,90)),
  dict(say=(Y,'พ่อเพิ่งฮอดเองลูก | ให้พ่อหาเงินก่อนเด้อ',''), cam=('close',Y), st={Y:dict(face='holdtears_light')}),
  dict(say=(BK,'{-4,-2}พ่อกอดตุ๊กตานอนเด้อ | อย่าลืม',''), cam=('med',Y), over='vcall', vc='bk', vface='soft', mface='soft', vbg=(80,70,90)),
  dict(say=(Y,'จ้า | ฝันดีเด้อลูก',''), cam=('close',Y), st={Y:dict(face='soft')}),
  dict(say=(DC,'{-6,-4}นอนเด้อยอด | มื้ออื่นต้องตื่นแต่เช้ามืด',''), cam=('at',2150,2000,1100,900), st={DC:dict(face='sleepy')}),
  dict(say=(Y,'ครับพี่',''), cam=('close',Y)),
  dict(dur=1.6, cam=('insert',Y), st={Y:dict(act='sit_floor',prop=None,face='soft')}),
  dict(dur=2.2, over='drawing', cam=('med',Y)),
  dict(say=(NR,'บ้านสีฟ้าในภาพวาด | คือเหตุผลที่เขามาอยู่ตรงนี้',''), cam=('close',Y), st={Y:dict(face='soft')}),
  dict(dur=1.8, cam=('at',1250,2050,1000,900), fx='snore'),
  dict(dur=1.6, cam=('close',Y), fx='snore', st={Y:dict(face='laugh')}),
  dict(say=(Y,'มีหมู่นอนหลายคนแท้ลูก',''), cam=('two',Y,JK), fx='snore', st={Y:dict(face='happy')}),
  dict(dur=2.0, over='alarm4', cam=('med',Y), st={Y:dict(act='lie',face='sleepy')}),
  dict(dur=3.0, cam=('at',1300,2000,1300,1000), fx='fadeout', st={Y:dict(face='sleepy')}),
 ]),
]

NOMUSIC=True     # คำสั่งผู้ใช้: ห้ามดนตรี/เพลง/เสียงร้องเพลงทุกชนิด
DIEGETIC=True    # ใช้เฉพาะเสียงพูด + เสียงที่เกิดจริงในฉาก
MINFX=True       # เอฟเฟกต์เท่าที่จำเป็นต่อเรื่องเท่านั้น: ฝน/ฟ้าร้อง/น้ำหยด ถอนหายใจ แจ้งเตือนโทรศัพท์ (ตัดเสียงงานเลี้ยง ฝีเท้า ค้อน นก จานชาม ฯลฯ)
HUMAN=True       # ทำนองพูดแบบคน (voice_human): ต้นวลีสูง ท้ายประโยคตก ผู้บรรยายหายใจก่อนพูด
# เสียงหัวเราะจริงของตัวละคร (voice_extra.py สร้างไฟล์ laugh_<who>.wav) ใช้ในช็อตหัวเราะที่ไม่มีบทพูด
LAUGH={}
# เสียงล็อกตามไบเบิล (ห้ามสลับ) + ตัวละครใหม่ตอนที่ 2: พี่เดช (ทุ้ม ใจดี) แจ็ค (หนุ่ม สดใส)
VOICES={'nar':('th-TH-NiwatNeural',-5,4),'yod':('th-TH-NiwatNeural',-1,-6),'dech':('th-TH-NiwatNeural',-6,-22),'jack':('th-TH-NiwatNeural',8,22),
        'kp':('th-TH-PremwadeeNeural',-12,-30),'bk':('th-TH-PremwadeeNeural',2,42),'sp':('th-TH-PremwadeeNeural',4,-14)}
EQ={'nar':'highpass=f=90,equalizer=f=200:t=q:w=1:g=-2','yod':'highpass=f=80','dech':'highpass=f=70,equalizer=f=180:t=q:w=1:g=2','jack':'highpass=f=100',
    'kp':'highpass=f=110,lowpass=f=7500,equalizer=f=900:t=q:w=1:g=2','bk':'highpass=f=140','sp':'highpass=f=100,equalizer=f=400:t=q:w=1:g=2'}
