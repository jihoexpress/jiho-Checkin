# บักบอย ตะลุยเกาหลี EP.3 — ผมได้เงินล้านในเกาหลี! · 2D แนวตั้ง 9:16 · สไตล์หลัก (styles/สไตล์หลัก-เล่าเรื่องอารมณ์.md)
# say=(who,'{rate,pitch}วลี | ~0.3 | วลี','') · ซับขึ้นทีละวลี · montage=ตัดหลายช็อตใต้เสียงเดียว · over=ภาพซ้อน (bignum/calc/ledger/transfer/letter/clockspin/tally/wings/pos)
B,TM,N,M,K,NR='boy','tum','noi','mom','boss','nar'
NAMES={'boy':'บอย','tum':'ตั้ม','noi':'พี่หน่อย','mom':'แม่','boss':'เถ้าแก่คิม','nar':'บอย','staff':'พนักงาน'}
NCOL={'boy':(238,126,40),'tum':(70,140,84),'noi':(150,90,160),'mom':(200,110,120),'boss':(36,64,130),'nar':(238,126,40),'staff':(30,40,80)}
TEMPO=1.08; PIECE_GAP=0.1; HOLD_K=0.35; SILENT_K=0.7; SILENT_MIN=0.8
ROOM={B:dict(x=900,act='lie',face='sleepy',z=0.25),TM:dict(x=1650,act='sit_floor',face='neutral',facing=-1,z=-0.1)}
SCENES=[
 # ---------- 1 ผมเป็นเศรษฐีแล้ว!
 dict(id='S1', bg='yard', tod='golden', st={B:dict(x=-200,facing=1,act='pick_high',prop='cash',face='money'),TM:dict(x=1750,facing=-1,face='flat')}, beats=[
  dict(dur=1.6, cam=('track',B), st={B:dict(to=1000)}, fx='bills', music='light', snap=False),
 ]),
 dict(id='S1b ฝัน', bg='dream', tod='noon', cut=True, st={B:dict(x=1200,act='pick_high',prop='cash',face='money',facing=0)}, beats=[
  dict(say=(B,'{8,10}แม่! | {10,12}ลูกเป็นเศรษฐีแล้ว! | {12,14}ลูกได้เงินล้านแล้วแม่!',''), cam=('med',B), fx='bills', pop='เศรษฐี!', snap=True, hold=0.4),
 ]),
 dict(id='S1c', bg='yard', tod='golden', cut=True, st={B:dict(x=1000,act='pick_high',prop='cash',face='money',facing=1),TM:dict(x=1750,facing=-1,face='flat')}, beats=[
  dict(say=(TM,'{-6,-4}ล้านวอนเด้อ... | {-2,-4}บ่แม่นล้านบาท!',''), cam=('close',TM), hold=0.3),
 ]),
 dict(id='S1d แตก', bg='dream', tod='noon', cut=True, st={B:dict(x=1200,act='stand',prop='cash',face='shock',facing=0)}, beats=[
  dict(dur=1.4, cam=('close',B), fx='shatter', snap=True),
 ]),
 dict(id='S1e', bg='yard', tod='golden', cut=True, st={B:dict(x=1000,act='stand',prop='cash',face='nervous',facing=1),TM:dict(x=1750,facing=-1,face='flat')}, beats=[
  dict(say=(NR,'{0,-2}แต่ว่า... | กว่าสิได้เงินล้านนี่มา | {4,-4}ชีวิตผมเกือบเอาบ่รอด!',''), cam=('ecu',B), music='tense'),
  dict(dur=1.6, card='ย้อนกลับไปก่อนหน้านี้', music='stop'),
 ]),
 # ---------- 2 ความฝันก่อนมาเกาหลี
 dict(id='S2 บ้านไทย', bg='home_table', tod='noon', st={B:dict(x=1450,act='eat_sit',prop='phone',face='awe',facing=-1),M:dict(x=850,act='eat_sit',prop='rice',face='soft',facing=1)}, beats=[
  dict(say=(NR,'{-2,-2}ก่อนมาเกาหลี | ผมคิดไว้เลยว่า | ทำงานเก็บเงินสักพัก | {6,2}กลับบ้านไปต้องได้เป็นเศรษฐีแน่นอน',''), cam=('close',B), phonevid='korea', fx='thought_money', music='light'),
  dict(say=(B,'{6,6}แม่! | ถ้าลูกมีเงินหลาย ๆ | {8,8}สิสร้างบ้านใหม่ให้แม่เด้อ!',''), cam=('two',M,B), st={B:dict(face='happy',act='point',prop=None)}),
  dict(say=(M,'{-4,0}เอาให้มีเงินกินข้าวก่อนเถาะลูก',''), cam=('close',M), st={M:dict(face='flat')}, pop='ฮ่า ๆ'),
 ]),
 # ---------- 3 ตีสี่
 dict(id='S3 ตีสี่', bg='room', tod='predawn', st=ROOM, snow=True, beats=[
  dict(dur=1.4, cam=('wide',), fx='alarm', cap='04:00 น.', music='stop'),
  dict(say=(NR,'{-4,-4}แต่ความฝันกับความจริง | มันต่างกันตั้งแต่มื้อแรก | ที่ต้องตื่นไปทำงาน',''), cam=('close',B), fx='alarm'),
  dict(dur=1.0, cam=('wide',), st={TM:dict(act='stand',to=1500,face='laugh')}, tod_to='night', fx='lighton'),
  dict(say=(TM,'{8,4}ลุก! เศรษฐี! | {10,6}รถสิฮอดแล้ว!',''), cam=('two',B,TM), st={TM:dict(act='point',face='laugh')}),
  dict(say=(B,'{10,10}เศรษฐีบ้านได๋ | ตื่นตีสี่วะ!',''), cam=('close',B), st={B:dict(act='sit_floor',face='angry',z=0.25)}, snap=True, pop='ตีสี่!!'),
 ]),
 # ---------- 4 รถรับส่ง
 dict(id='S4 รถ', bg='van_out', tod='dawn', st={}, beats=[
  dict(dur=1.8, cam=('wide',), fx='van', music='work'),
 ]),
 dict(id='S4b ในรถ', bg='van_in', tod='dawn', cut=True, st={N:dict(x=500,act='sit',face='sleepy'),B:dict(x=1100,act='sit',face='sleepy'),TM:dict(x=1700,act='sit',face='sleepy',facing=-1)}, beats=[
  dict(say=(NR,'{-2,-2}รถรับส่งคนงาน | กลายเป็นห้องนอนแห่งที่สองของผม',''), cam=('close',B), fx='van'),
  dict(dur=0.9, cam=('close',B), fx='bump', st={B:dict(face='shock')}, snap=True),
  dict(say=(B,'{4,4}ฮอดแล้วบ้อ?',''), cam=('close',B), st={B:dict(face='puzzled')}),
  dict(say=(TM,'{2,-4}ยัง! | หลับต่อโลด!',''), cam=('two',B,TM), st={TM:dict(face='flat'),B:dict(face='sleepy')}),
 ]),
 # ---------- 5 สวนผักครั้งแรก
 dict(id='S5 สวน', bg='greenhouse', tod='morning', cut=True, st={B:dict(x=900,face='awe',facing=1),N:dict(x=1650,face='smug',facing=-1)}, beats=[
  dict(dur=1.6, cam=('pan',600,1800), cap='สวนผักเกาหลี', music='light'),
  dict(say=(B,'{6,8}ป๊าด! | ผักงามคักแท้! | {4,6}งานแบบนี้ | คือสิสบายเนาะ!',''), cam=('close',B), st={B:dict(act='hold_small',prop='cucumber',face='awe')}, pop='งามคัก!'),
  dict(say=(N,'{-6,-6}จำคำเว้าเจ้าของไว้เด้อ!',''), cam=('close',N), st={N:dict(face='smug')}, music='tense'),
 ]),
 # ---------- 6 งานจริง (ตัดเร็วใต้เสียงบรรยาย)
 dict(id='S6 ทำงาน', bg='greenhouse', tod='late_morning', montage=[
     ('greenhouse','late_morning',{B:dict(x=1100,act='crouch_pick',face='tired',facing=1)},('close',B),None),
     ('greenhouse','noon',{B:dict(x=1100,act='carry',prop='basket',face='nervous',facing=1)},('med',B),'clockspin'),
     ('greenhouse','noon',{B:dict(x=1100,act='crouch_pick',face='tired',facing=-1)},('ecu',B),None),
     ('lunch','afternoon',{B:dict(x=1100,act='carry',prop='crate',face='tired',facing=1)},('med',B),'clockspin')], mt=1.1,
  st={B:dict(x=1100,act='crouch_pick',face='tired',facing=1)}, beats=[
  dict(say=(NR,'{4,-2}ผ่านไปไม่ทันไร | ผมเริ่มเข้าใจแล้วว่า | เงินที่เกาหลี | {0,-6}ไม่ได้ลอยลงมาจากฟ้า',''), music='work'),
 ]),
 dict(id='S6b โอ๊ย', bg='greenhouse', tod='afternoon', cut=True, st={B:dict(x=1000,act='bow',face='nervous',facing=1),TM:dict(x=1700,face='laugh',facing=-1,act='carry',prop='basket')}, beats=[
  dict(say=(B,'{8,10}โอ๊ย! หลังเอ๊ย! | {10,12}ขาเอ๊ย!',''), cam=('close',B), snap=True, pop='โอ๊ย!'),
  dict(say=(TM,'{6,0}อดเอา! | {8,2}เพื่อบ้านหลังใหม่ของมึง!',''), cam=('two',B,TM)),
 ]),
 # ---------- 7 พักกินข้าว
 dict(id='S7 กินข้าว', bg='lunch', tod='noon', cut=True, st={N:dict(x=550,act='eat_sit',prop='rice',face='neutral',facing=1),B:dict(x=1150,act='eat_sit',prop='lunchbox',face='puzzled',facing=-1),TM:dict(x=1750,act='eat_sit',prop='chicken',face='happy',facing=-1)}, beats=[
  dict(dur=1.2, cam=('wide',), cap='พักเที่ยง', music='light'),
  dict(say=(B,'{2,2}พี่หน่อย | ทำงานเกาหลีจักปี | ถึงสิรวย?',''), cam=('two',N,B)),
  dict(say=(N,'{-4,-6}อยู่ที่หาได้เท่าไหร่ | {-2,-6}แล้วเหลือเก็บเท่าไหร่ต่างหาก!',''), cam=('close',N), st={N:dict(face='stern',act='point',prop=None)}, pop='เหลือเก็บ!'),
  dict(say=(TM,'{4,-2}ส่วนกู | หาได้เท่าไหร่ | {8,2}ก็กินเกือบเบิด!',''), cam=('close',TM), st={TM:dict(face='laugh')}),
 ]),
 # ---------- 8 นับวันรอเงิน (มอนทาจ)
 dict(id='S8 นับวัน', bg='room', tod='predawn', montage=[
     ('room','predawn',{B:dict(x=900,act='sit_floor',face='tired',z=0.25)},('close',B),'alarm'),
     ('van_in','dawn',{B:dict(x=1100,act='sit',face='sleepy')},('close',B),None),
     ('greenhouse','morning',{B:dict(x=1100,act='crouch_pick',face='tired',facing=1)},('med',B),'rain'),
     ('greenhouse','noon',{B:dict(x=1100,act='carry',prop='basket',face='nervous',facing=1)},('med',B),'sun'),
     ('lunch','noon',{B:dict(x=1100,act='eat_sit',prop='lunchbox',face='tired',facing=1)},('close',B),None),
     ('room','night',{B:dict(x=900,act='sit_floor',face='tired',z=0.25)},('wide',),'tally')], mt=0.95,
  st={B:dict(x=900,act='sit_floor',face='tired',z=0.25)}, beats=[
  dict(say=(NR,'{-2,-4}ทุกมื้อที่เมื่อย | ผมก็บอกเจ้าของว่า | อดทนอีกจักหน่อย | {4,0}เงินกำลังรอเฮาอยู่',''), music='hope'),
 ]),
 # ---------- 9 วันรับค่าจ้าง
 dict(id='S9 ค่าจ้าง', bg='yard', tod='sunset', cut=True, st={B:dict(x=850,facing=1,face='tired'),TM:dict(x=450,facing=1,face='tired'),N:dict(x=250,facing=1,face='neutral',z=-0.3),K:dict(x=1600,facing=-1,face='stern',prop='envelope')}, beats=[
  dict(dur=1.2, cam=('wide',), cap='วันรับค่าจ้าง', music='tense', fx='heartbeat'),
  dict(say=(NR,'{-6,-4}และแล้ว... | {2,0}วันที่ผมรอคอยก็มาถึง!',''), cam=('two',B,K), st={K:dict(act='give',face='soft'),B:dict(act='receive',prop='envelope',face='awe')}, fx='heartbeat'),
  dict(say=(K,'수고했어요.',''), cam=('close',K), st={K:dict(act='bow',face='happy',prop=None)}),
  dict(dur=1.4, cam=('insert',B), st={B:dict(act='hold_small',prop='envelope',face='nervous')}, fx='heartbeat'),
  dict(say=(B,'{-6,0}หนึ่งแสน... | {-2,4}สองแสน... | {4,8}สามแสน...',''), cam=('ecu',B), st={B:dict(act='hold_small',prop='cash',face='money')}, fx='heartbeat'),
 ]),
 # ---------- 10 เงินหนึ่งล้านวอน!
 dict(id='S10 ล้าน', bg='yard', tod='sunset', cut=True, st={B:dict(x=1100,act='pick_high',prop='cash',face='money',facing=0),TM:dict(x=1750,face='flat',facing=-1,act='clap')}, beats=[
  dict(dur=1.8, cam=('close',B), over='bignum', snap=True, music='light', fx='bills'),
 ]),
 dict(id='S10b ฝันรวย', bg='dream', tod='noon', cut=True, st={B:dict(x=1200,act='laugh',face='laugh',facing=0,rich=True)}, beats=[
  dict(say=(B,'{8,12}ป๊าดดด! | {6,8}เกิดมาบ่เคยถือเงินหลายปานนี้!',''), cam=('med',B), fx='bills', snap=True),
  dict(say=(NR,'{-2,-2}ตอนนั้นผมรู้สึกเหมือนตัวเอง | กลายเป็นเศรษฐี | {4,0}ในชั่วพริบตา',''), cam=('wide',), st={B:dict(act='pick_high',face='proud')}),
 ]),
 dict(id='S10c ตั้มปรบมือ', bg='yard', tod='sunset', cut=True, st={TM:dict(x=1200,face='flat',facing=0,act='clap')}, beats=[
  dict(dur=1.3, cam=('close',TM), pop='แปะ แปะ'),
 ]),
 # ---------- 11 โทรอวดแม่ (แบ่งจอ)
 dict(id='S11 โทรหาแม่', bg='yard', tod='sunset', split=[('yard','sunset',['boy'],'boy','เกาหลี'),('home_front','afternoon',['mom'],'mom','บ้านที่อีสาน')],
  st={B:dict(x=1200,act='hold_small',prop='cash',face='money',facing=0),M:dict(x=1200,act='crouch_pick',prop='green',face='soft',facing=0)}, beats=[
  dict(say=(B,'{8,10}แม่! | ลูกได้เงินล้านแล้วเด้อ!',''), music='light'),
  dict(say=(M,'{2,10}ห๊ะ! | ล้านหนึ่งเลยบ้อลูก? | {0,4}สิได้สร้างบ้านใหม่แล้วบ้อ?',''), st={M:dict(act='stand',prop=None,face='shock')}),
  dict(say=(B,'{8,10}แม่นแม่! | ล้านหนึ่งเต็ม ๆ!',''), st={B:dict(face='laugh')}),
  dict(say=(M,'{10,14}มาฟังเร็ว! | ลูกข่อยได้เงินล้าน!',''), st={M:dict(act='point',face='laugh')}),
 ]),
 # ---------- 12 ความจริงอันเจ็บปวด
 dict(id='S12 ความจริง', bg='yard', tod='sunset', cut=True, st={B:dict(x=900,act='phone',prop='phone',face='laugh',facing=1),N:dict(x=1700,face='stern',facing=-1)}, beats=[
  dict(say=(N,'{2,-4}บอย! | บอกแม่แน | {0,-6}ว่าล้านวอน | บ่แม่นล้านบาท!',''), cam=('two',B,N), st={N:dict(act='point')}, music='stop'),
  dict(dur=1.3, cam=('ecu',B), st={B:dict(face='nervous')}, snap=True, fx='record'),
 ]),
 dict(id='S12b แม่ถาม', bg='home_front', tod='afternoon', cut=True, st={M:dict(x=1200,act='phone',prop='phone',face='puzzled',facing=0)}, beats=[
  dict(say=(M,'{-2,0}แล้วมันเป็นเงินไทยเท่าไหร่ล่ะลูก?',''), cam=('close',M)),
 ]),
 dict(id='S12c เครื่องคิดเลข', bg='yard', tod='sunset', cut=True, st={B:dict(x=1200,act='hold_small',prop='phone',face='nervous',facing=0)}, beats=[
  dict(say=(NR,'{-6,-4}พอผมแปลงเป็นเงินบาท | เท่านั้นล่ะครับ...',''), cam=('close',B), over='calc', music='tense'),
 ]),
 dict(id='S12d ฝันหาย', bg='dream', tod='noon', cut=True, st={B:dict(x=1200,act='stand',face='holdtears',facing=0,rich=True)}, beats=[
  dict(dur=1.4, cam=('wide',), fx='vanish'),
 ]),
 dict(id='S12e', bg='yard', tod='sunset', cut=True, st={B:dict(x=1200,act='phone',prop='phone',face='nervous',facing=0)}, beats=[
  dict(say=(B,'{-8,-2}แม่... | {-4,0}เรื่องบ้านใหม่ | {-2,2}รออีกจักหน่อยเด้อ!',''), cam=('close',B), pop='ฮือ...'),
 ]),
 # ---------- 13 ร้านสะดวกซื้อ
 dict(id='S13 ร้าน', bg='store', tod='night', cut=True, st={B:dict(x=700,facing=1,face='proud',act='carry',prop='basket_full'),TM:dict(x=1550,facing=-1,face='happy')}, beats=[
  dict(dur=1.2, cam=('wide',), cap='ร้านสะดวกซื้อ', music='light'),
  dict(say=(B,'{8,8}มื้อนี้ | {6,6}เศรษฐีเลี้ยงเอง!',''), cam=('close',B), pop='เลี้ยงเอง!'),
 ]),
 dict(id='S13b เคาน์เตอร์', bg='store_counter', tod='night', cut=True, st={B:dict(x=900,facing=1,face='shock',act='stand',z=-0.2)}, beats=[
  dict(dur=1.6, cam=('ecu',B), over='wings', snap=True, fx='record'),
  dict(say=(B,'{10,10}เดี๋ยวก่อน! | {6,6}เอาขนมออก | จักสองสามอย่างได้บ่?',''), cam=('close',B), st={B:dict(face='nervous')}),
 ]),
 dict(id='S13c ตั้มหัวเราะ', bg='store', tod='night', cut=True, st={TM:dict(x=1200,facing=0,face='laugh',act='laugh')}, beats=[
  dict(say=(TM,'{6,0}เศรษฐี | {8,2}สิ้นลายแล้ว!',''), cam=('close',TM), pop='สิ้นลาย!'),
 ]),
 # ---------- 14 ค่าใช้จ่าย
 dict(id='S14 จดค่าใช้จ่าย', bg='room', tod='night', cut=True, st={B:dict(x=1000,act='write_floor',prop='note',face='tired',facing=1,z=0.2)}, beats=[
  dict(say=(NR,'{-4,-4}ตอนรับเงิน | ผมคิดว่าตัวเองรวย | แต่พอหักค่าใช้จ่าย | ผมถึงเข้าใจว่า | หาเงินเก่งอย่างเดียวไม่พอ | {-6,-6}ต้องเก็บเงินให้เป็นด้วย',''), cam=('close',B), over='ledger', music='soft'),
 ]),
 # ---------- 15 เพื่อนเตือนสติ
 dict(id='S15 เตือนสติ', bg='room', tod='night', cut=True, st={B:dict(x=850,act='sit_floor',face='sad',facing=1,z=0.2),N:dict(x=1500,act='sit_floor',face='soft',facing=-1,z=0.2)}, beats=[
  dict(say=(N,'{-6,-6}จำไว้เด้อบอย | เฮามาเกาหลีเพื่อสร้างอนาคต | {-4,-6}บ่ได้มาแข่งกันว่าไผใช้เงินเก่ง',''), cam=('close',N), music='soft'),
  dict(say=(B,'{-4,-2}แม่นพี่ | {-6,-4}ผมเกือบลืมแล้วว่ามาทำงานเพื่อหยัง',''), cam=('close',B), st={B:dict(face='soft')}),
  dict(say=(TM,'{8,4}ส่วนกูมาเพื่อกิน!',''), cam=('two',B,N), st={TM:dict(x=2300,to=1900,act='hold_small',prop='snack',face='laugh',facing=-1,z=0.0,vis=True)}),
  dict(dur=1.3, cam=('wide',), st={B:dict(face='flat',facing=1),N:dict(face='flat',facing=1)}, pop='...'),
 ]),
 # ---------- 16 ส่งเงินกลับบ้าน
 dict(id='S16 ส่งเงิน', bg='room', tod='night', cut=True, st={B:dict(x=1200,act='hold_small',prop='phone',face='soft',facing=0)}, beats=[
  dict(dur=1.8, cam=('insert',B), over='transfer', music='hope'),
 ]),
 dict(id='S16b แม่ได้รับ', bg='home_front', tod='golden', cut=True, st={M:dict(x=1200,act='hold_small',prop='phone',face='proud',facing=0)}, beats=[
  dict(dur=1.6, cam=('close',M), notif='ได้รับเงินโอนจากลูกชาย', fx='ding'),
 ]),
 dict(id='S16c คุยกัน', bg='room', tod='night', split=[('room','night',['boy'],'boy','เกาหลี'),('home_front','golden',['mom'],'mom','บ้านที่อีสาน')],
  st={B:dict(x=1200,act='phone',prop='phone',face='soft',facing=0),M:dict(x=1200,act='phone',prop='phone',face='soft',facing=0)}, beats=[
  dict(say=(B,'{-2,0}แม่ | ลูกส่งเงินให้แล้วเด้อ | เอาไว้ซื้อของกิน | {-4,-2}อย่าประหยัดหลาย',''),),
  dict(say=(M,'{-6,-2}เก็บไว้ใช้เองนำเด้อลูก | {-8,-4}แม่อยู่ทางนี้บ่ต้องห่วง',''), st={B:dict(face='holdtears')}),
 ]),
 # ---------- 17 ของขวัญจากแม่
 dict(id='S17 พัสดุ', bg='room', tod='night', cut=True, box=(1250,'brand',60), st={B:dict(x=650,act='sit_floor',face='awe',facing=1,z=0.2)}, beats=[
  dict(dur=1.4, cam=('wide',), cap='หลายวันต่อมา', music='tender'),
  dict(dur=1.4, cam=('at',1250,1950,1000), box=(1250,'open',60), st={B:dict(face='awe',act='offer_floor')}, pop='ของจากบ้าน!'),
  dict(say=(M,'{-8,-2}เงินที่ลูกส่งมา | แม่เก็บไว้ให้เด้อ | ส่วนของกินนี่แม่ส่งมาให้ | {-10,-4}ตั้งใจทำงาน | แต่อย่าลืมดูแลตัวเอง',''), cam=('close',B), box=(1250,'open',60), over='letter', st={B:dict(face='holdtears',act='read_floor',prop='note')}),
 ]),
 # ---------- 18 เศรษฐีที่แท้จริง
 dict(id='S18 กินด้วยกัน', bg='room', tod='night', cut=True, box=(1250,'open',60), montage=[
     ('room','night',{B:dict(x=700,act='eat_floor',prop='noodle',face='happy',z=0.2),TM:dict(x=1750,act='eat_floor',prop='noodle',face='laugh',facing=-1,z=0.2)},('two',B,TM),None),
     ('home_front','golden',{M:dict(x=1200,act='eat_sit',prop='rice',face='soft',facing=0)},('close',M),None),
     ('room','night',{B:dict(x=700,act='eat_floor',prop='noodle',face='soft',z=0.2),TM:dict(x=1750,act='eat_floor',prop='noodle',face='happy',facing=-1,z=0.2)},('close',B),None),
     ('home_front','golden',{M:dict(x=1200,act='eat_sit',prop='rice',face='proud',facing=0)},('med',M),None)], mt=2.0,
  st={B:dict(x=700,act='eat_floor',prop='noodle',face='happy',z=0.2),TM:dict(x=1750,act='eat_floor',prop='noodle',face='laugh',facing=-1,z=0.2)}, beats=[
  dict(say=(NR,'{-6,-4}เงินล้านวอน | อาจไม่ได้ทำให้ผมเป็นเศรษฐีอย่างที่ฝัน | แต่การมีเงินส่งกลับไปให้แม่ | และยังมีคนที่บ้านคอยเป็นห่วง | {-8,-6}ผมว่าผมก็รวยมากแล้วครับ',''), music='tender'),
 ]),
 dict(id='S18b ขนม', bg='room', tod='night', cut=True, box=(1250,'open',60), st={B:dict(x=700,act='eat_floor',prop='noodle',face='happy',facing=1,z=0.2),TM:dict(x=1750,act='hold_small',prop='snack',face='smug',facing=-1,z=0.2)}, beats=[
  dict(say=(B,'{10,10}เฮ้ย! | อันนั้นแม่กูส่งมาให้กู!',''), cam=('close',B), st={B:dict(face='angry',act='point',prop=None)}, snap=True, music='light'),
  dict(say=(TM,'{4,0}เศรษฐี | {6,2}ต้องรู้จักแบ่งปันเด้อ!',''), cam=('close',TM)),
  dict(dur=1.6, cam=('two',B,TM), st={B:dict(act='laugh',face='laugh'),TM:dict(act='laugh',face='laugh')}, pop='ฮ่า ๆ ๆ'),
 ]),
 # ---------- 19 จบ
 dict(id='S19 นอน', bg='room', tod='late', cut=True, st={B:dict(x=900,act='lie',face='tired',z=0.25,prop='phone')}, beats=[
  dict(dur=1.2, cam=('close',B), over='alarmset', music='soft'),
  dict(say=(B,'{-6,-6}เป็นเศรษฐีได้มื้อเดียว | {-2,-4}พรุ่งนี้กะต้องตื่นตีสี่คือเก่า!',''), cam=('close',B)),
  dict(dur=1.2, cam=('close',B), fx='alarm', st={B:dict(face='shock')}, snap=True, pop='กริ๊งงง!', music='stop'),
  dict(dur=7.0, endcard2=True, keep=True, music='hope'),
 ]),
]
VOICES={'boy':('th-TH-NiwatNeural',6,4),'nar':('th-TH-NiwatNeural',0,-4),'tum':('th-TH-NiwatNeural',-2,-16),'noi':('th-TH-PremwadeeNeural',-2,-12),
        'mom':('th-TH-PremwadeeNeural',-10,-24),'boss':('ko-KR-InJoonNeural',-8,-10),'staff':('th-TH-PremwadeeNeural',4,8)}
EQ={'boy':'highpass=f=80','nar':'highpass=f=80,equalizer=f=200:t=q:w=1:g=2','tum':'highpass=f=70,equalizer=f=180:t=q:w=1:g=2','noi':'highpass=f=100',
    'mom':'highpass=f=110,lowpass=f=7500,equalizer=f=900:t=q:w=1:g=2','boss':'highpass=f=70','staff':'highpass=f=120'}
