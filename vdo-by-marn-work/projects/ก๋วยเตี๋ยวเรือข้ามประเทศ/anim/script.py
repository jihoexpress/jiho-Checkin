# บทถ่ายทำ "ก๋วยเตี๋ยวเรือข้ามประเทศ" — 2D แนวตั้ง 9:16 ~3:30
# say=(who,'ช่วงพูด | ช่วงต่อไป',ซับ) · {rate,pitch} · '~0.5' = เงียบ · pop='คำเด้ง' · hold=วิค้างหลังพูด
B,TM,N,M,ST,BS,NR='boy','tum','noi','mom','staff','boss','nar'
NAMES={'boy':'บอย','tum':'ตั้ม','noi':'พี่หน่อย','mom':'แม่','staff':'พนักงาน','boss':'เถ้าแก่','nar':'ผู้บรรยาย'}
NCOL={'boy':(220,110,30),'tum':(60,120,75),'noi':(140,80,140),'mom':(190,90,110),'staff':(27,38,79),'boss':(27,38,79),'nar':(200,16,32)}
ROOM_P={B:dict(x=1050,act='lie',face='sleepy',z=0.3),TM:dict(x=1700,act='sit_floor',face='neutral',facing=-1,z=-0.2)}
SCENES=[
 dict(id='S1 ฝัน', bg='bowl', tod='noon', dream=True, st={}, beats=[
  dict(dur=3.6, cam=('at',1200,1450,1500), cap='ก๋วยเตี๋ยวเรือ น้ำตกเข้ม ๆ', music='light', fx='boil'),
  dict(dur=2.6, cam=('at',1200,1350,1300), fx='chop', pop='อ้ำ...'),
 ]),
 dict(id='S1b ตื่น', bg='room', tod='predawn', cut=True, st=ROOM_P, beats=[
  dict(dur=1.6, cam=('wide',), fx='alarm', music='stop'),
  dict(say=(B,'{6,6}โอ๊ย! | ก๋วยเตี๋ยวกู! | {4,4}อีกนิดเดียวสิได้กินแล้ว!','โอ๊ย! ก๋วยเตี๋ยวกู! อีกนิดเดียวสิได้กินแล้ว!'), cam=('close',B), st={B:dict(act='sit_floor',face='shock',prop='pillow',z=0.3)}, fx='alarm', pop='ฝันไป!'),
  dict(say=(TM,'{2,-4}เป็นหยังมึง! | ตื่นมากะโวยวายแต่เซ้า!','เป็นหยังมึง! ตื่นมากะโวยวายแต่เซ้า!'), cam=('two',B,TM), st={B:dict(face='sad'),TM:dict(face='puzzled')}, music='light'),
 ]),
 dict(id='S2 ตีสี่', bg='room', tod='predawn', st={B:dict(x=900,act='hold_small',prop='toothbrush',face='sleepy',facing=1),TM:dict(x=1650,act='write_floor',prop='lunchbox',face='neutral',facing=-1)}, beats=[
  dict(dur=2.4, cam=('wide',), cap='ตีสี่ · ห้องพักแรงงานไทยที่เกาหลี'),
  dict(say=(B,'{0,0}เมื่อคืนกูฝันว่า | ได้กินก๋วยเตี๋ยวเรืออยู่บ้านเฮา','เมื่อคืนกูฝันว่าได้กินก๋วยเตี๋ยวเรืออยู่บ้านเฮา'), cam=('close',B), st={B:dict(face='soft',prop=None,act='stand')}),
  dict(say=(TM,'{4,0}มึงฝันถึงของกิน | {8,4}หรือฝันถึงสาวขายก๋วยเตี๋ยว?','มึงฝันถึงของกิน หรือฝันถึงสาวขายก๋วยเตี๋ยว?'), cam=('close',TM), st={TM:dict(face='laugh')}),
  dict(say=(B,'{8,6}ก๋วยเตี๋ยวโว้ย! | {4,2}น้ำตกเข้ม ๆ เผ็ด ๆ นัว ๆ','ก๋วยเตี๋ยวโว้ย! น้ำตกเข้ม ๆ เผ็ด ๆ นัว ๆ'), cam=('two',B,TM), st={B:dict(face='angry',act='point')}, pop='นัว ๆ'),
  dict(dur=2.6, cam=('wide',), st={TM:dict(act='stand',prop=None,face='laugh',to=2350,facing=1),B:dict(face='puzzled',act='stand')}, fx='door'),
 ]),
 dict(id='S3 รถ', bg='van_out', tod='dawn', st={}, beats=[
  dict(dur=3.0, cam=('wide',), fx='van', cap='ตีสี่ครึ่ง · รถรับส่งแรงงาน'),
 ]),
 dict(id='S3b ในรถ', bg='van_in', tod='dawn', st={N:dict(x=500,act='sit',face='neutral'),B:dict(x=1050,act='sit',face='happy',prop='phone'),TM:dict(x=1600,act='sit',face='sleepy',facing=-1)}, beats=[
  dict(dur=3.0, cam=('close',B), phonevid=True, fx='van', pop='น้ำลายไหล'),
  dict(say=(N,'{-4,-8}เบิ่งแต่ของกินแต่เซ้า | หิวข้าวบ้อ?','เบิ่งแต่ของกินแต่เซ้า หิวข้าวบ้อ?'), cam=('two',N,B), fx='van', st={N:dict(face='puzzled',facing=1)}),
  dict(say=(B,'{2,2}อยากกินก๋วยเตี๋ยวเรือหลายพี่ | อยู่บ้านกินประจำ | {-2,-2}พอมาอยู่นี่คิดฮอดคัก!','อยากกินก๋วยเตี๋ยวเรือหลายพี่ อยู่บ้านกินประจำ\nพอมาอยู่นี่คิดฮอดคัก!'), cam=('close',B), fx='van', st={B:dict(face='holdtears_light')}),
  dict(say=(TM,'{6,0}เบิ่งอีกจักหน่อย | {10,4}เดี๋ยวโทรศัพท์มึงกะเปียกน้ำลาย!','เบิ่งอีกจักหน่อย เดี๋ยวโทรศัพท์มึงกะเปียกน้ำลาย!'), cam=('two',B,TM), fx='van', st={TM:dict(face='laugh',act='laugh_sit'),N:dict(face='laugh')}),
 ]),
 dict(id='S4 โรงเรือน', bg='greenhouse', tod='morning', st={N:dict(x=400,act='crouch_pick',face='neutral',facing=1),B:dict(x=1100,act='crouch_pick',face='neutral',facing=1),TM:dict(x=1800,act='crouch_pick',face='tired',facing=-1)}, beats=[
  dict(dur=2.6, cam=('wide',), cap='แปดโมงเช้า · โรงเรือนแตงกวาและพริกหวาน', music='work'),
  dict(dur=2.0, cam=('med',B), st={B:dict(act='hold_small',prop='cucumber',face='awe')}),
  dict(say=(B,'{4,4}ถ้ามีผักบุ้ง ถั่วงอก | กับน้ำตกแซ่บ ๆ เด้!','ถ้ามีผักบุ้ง ถั่วงอก กับน้ำตกแซ่บ ๆ เด้!'), cam=('wide',), fx='thought', st={B:dict(act='stand',face='happy',prop=None)}, music='hope'),
  dict(say=(N,'{2,-6}บอย! | ตั้งใจเฮ็ดงานก่อน | ผักเต็มตะกร้าแล้ว!','บอย! ตั้งใจเฮ็ดงานก่อน ผักเต็มตะกร้าแล้ว!'), cam=('med',N), st={N:dict(act='point',face='stern')}, music='work'),
  dict(dur=1.6, cam=('close',B), st={B:dict(face='shock')}, pop='สะดุ้ง!'),
 ]),
 dict(id='S5 กลางวัน', bg='lunch', tod='noon', st={N:dict(x=500,act='eat_sit',prop='rice',face='neutral',facing=1),B:dict(x=1100,act='eat_sit',prop='ramyeon',face='tired',facing=1),TM:dict(x=1700,act='eat_sit',prop='lunchbox',face='happy',facing=-1)}, beats=[
  dict(dur=2.4, cam=('wide',), cap='เที่ยงตรง · พักกินข้าว', music='light'),
  dict(say=(B,'{-6,-4}กินเส้นคือกัน | แต่มันบ่แม่นรสชาติที่กูอยากกินว่ะ','กินเส้นคือกัน แต่มันบ่แม่นรสชาติที่กูอยากกินว่ะ'), cam=('close',B), st={B:dict(face='sad')}),
  dict(say=(N,'{-2,-8}กะโทรบอกแม่ให้ส่งมาให้สิ | เดี๋ยวนี้ส่งของจากไทยมาเกาหลีได้','กะโทรบอกแม่ให้ส่งมาให้สิ\nเดี๋ยวนี้ส่งของจากไทยมาเกาหลีได้'), cam=('two',N,B), st={N:dict(face='soft',act='sit')}),
  dict(say=(B,'{8,8}เออ! | เป็นหยังคือคิดบ่ออก!','เออ! เป็นหยังคือคิดบ่ออก!'), cam=('close',B), st={B:dict(face='awe',act='sit')}, pop='เออ!'),
 ]),
 dict(id='S6 โทรหาแม่', bg='yard', tod='afternoon', split=[('yard','afternoon',['boy'],'boy','เกาหลี'),('home_front','afternoon',['mom'],'mom','บ้านที่อีสาน')],
  st={B:dict(x=1200,act='hold_small',prop='phone',face='happy',facing=0),M:dict(x=1200,act='phone',prop='phone',face='soft',facing=0)}, beats=[
  dict(say=(B,'{2,4}แม่! | ลูกอยากกินก๋วยเตี๋ยวเรือบ้านเฮา | {-2,0}อยากกินจนฝันฮอดเลย','แม่! ลูกอยากกินก๋วยเตี๋ยวเรือบ้านเฮา อยากกินจนฝันฮอดเลย'), fx='ring', music='tender'),
  dict(say=(M,'{-10,-2}ป๊าด! | เป็นเอาหลายแท้ลูก | {-14,-4}เดี๋ยวแม่หาซื้อแบบสำเร็จรูปส่งไปให้','ป๊าด! เป็นเอาหลายแท้ลูก\nเดี๋ยวแม่หาซื้อแบบสำเร็จรูปส่งไปให้'), st={M:dict(face='happy')}),
  dict(say=(B,'{0,4}ส่งมาเกาหลีได้บ้อแม่?','ส่งมาเกาหลีได้บ้อแม่?'), st={B:dict(face='puzzled')}),
  dict(say=(M,'{-12,-2}ได้ลูก | เดี๋ยวแม่ใช้บริการบ้านส่งของเกาหลี','ได้ลูก เดี๋ยวแม่ใช้บริการบ้านส่งของเกาหลี'), st={M:dict(face='happy'),B:dict(face='laugh')}, hold=1.0),
 ]),
 dict(id='S7 ร้านค้า', bg='shop', tod='noon', st={M:dict(x=300,facing=1,face='happy',prop='basket')}, beats=[
  dict(dur=3.0, cam=('wide',), cap='ร้านค้าในหมู่บ้าน', st={M:dict(to=1100)}, music='light'),
  dict(dur=2.4, cam=('med',M), st={M:dict(act='hold_small',prop='boatpack',face='happy')}, pop='ก๋วยเตี๋ยวเรือ'),
  dict(say=(M,'{-14,-4}มันอยู่ไกลบ้าน | อยากกินหยัง | {-16,-6}แม่กะอยากส่งไปให้กิน','มันอยู่ไกลบ้าน อยากกินหยัง แม่กะอยากส่งไปให้กิน'), cam=('close',M), st={M:dict(face='soft',act='stand',prop='basket')}, music='tender', hold=0.8),
 ]),
 dict(id='S8 แพ็ก', bg='home', tod='morning', box=(1200,'open'), st={M:dict(x=700,act='offer_floor',prop='boatpack',face='happy',facing=1)}, beats=[
  dict(dur=3.0, cam=('wide',), cap='แพ็กของลงกล่อง', fx='tape', music='light'),
  dict(dur=2.0, cam=('med',M), box=(1200,'closed'), st={M:dict(act='sit_floor',prop=None,face='soft')}, fx='tape'),
 ]),
 dict(id='S8b ส่งของ', bg='counter', tod='noon', desk=True, box=(1180,'label'), st={ST:dict(x=700,face='happy',facing=0),M:dict(x=1850,face='soft',facing=-1)}, beats=[
  dict(dur=2.6, cam=('wide',), fx='scale', music='hope'),
  dict(say=(M,'{-12,-4}ฝากส่งไปให้ลูกที่เกาหลีด้วยเด้อจ้า | {-14,-4}มันอยากกินก๋วยเตี๋ยวหลาย','ฝากส่งไปให้ลูกที่เกาหลีด้วยเด้อจ้า\nมันอยากกินก๋วยเตี๋ยวหลาย'), cam=('two',ST,M)),
  dict(say=(ST,'{4,4}ได้เลยค่ะคุณแม่','ได้เลยค่ะคุณแม่'), cam=('med',ST), st={ST:dict(act='bow',face='happy')}, hold=1.2),
 ]),
 dict(id='S9 เดินทาง', bg='sky_travel', tod='morning', st={}, beats=[
  dict(dur=7.0, cam=('wide',), fx='plane', cap='จากเมืองไทย... สู่เกาหลี', music='hope'),
 ]),
 dict(id='S9b ถึงเกาหลี', bg='kor_land', tod='golden', cut=True, st={}, beats=[
  dict(dur=4.0, cam=('at',1000,1500,1600,1400), cap='ถึงเกาหลีแล้ว'),
 ]),
 dict(id='S10 เงินเดือน', bg='yard', tod='golden', st={B:dict(x=800,facing=1,face='tired'),TM:dict(x=450,facing=1,face='tired'),BS:dict(x=1550,facing=-1,face='stern',prop='envelope')}, beats=[
  dict(dur=2.4, cam=('wide',), cap='ตกเย็น · วันรับค่าจ้าง', music='light'),
  dict(say=(BS,'수고했어.','수고했어. — เหนื่อยหน่อยนะ'), cam=('two',B,BS), st={BS:dict(act='give',face='soft_stern'),B:dict(act='receive',prop='envelope',face='proud')}),
  dict(dur=2.6, cam=('close',B), st={B:dict(act='hold_small',prop='phone',face='neutral'),BS:dict(act='stand',prop=None)}, notif='พัสดุจากไทย มาถึงที่พักแล้ว', fx='ding'),
  dict(say=(B,'{10,8}เฮ้ย! ตั้ม! | ก๋วยเตี๋ยวกูฮอดแล้ว!','เฮ้ย! ตั้ม! ก๋วยเตี๋ยวกูฮอดแล้ว!'), cam=('two',B,TM), st={B:dict(face='laugh',act='pick_high')}, pop='ฮอดแล้ว!'),
  dict(say=(TM,'{4,0}มึงดีใจยิ่งกว่า | ได้เงินค่าแรงอีก!','มึงดีใจยิ่งกว่าได้เงินค่าแรงอีก!'), cam=('med',TM), st={TM:dict(face='laugh',act='laugh'),B:dict(act='stand')}),
  dict(dur=2.0, cam=('wide',), st={B:dict(to=2300,facing=1,face='happy',prop=None),BS:dict(vis=False)}),
 ]),
 dict(id='S11 เปิดกล่อง', bg='room', tod='night', box=(1200,'open',60), st={B:dict(x=700,act='sit_floor',face='happy',facing=1,z=0.2),TM:dict(x=1700,act='sit_floor',face='happy',facing=-1,z=0.2)}, beats=[
  dict(dur=2.2, cam=('wide',), cap='คืนนั้น · ห้องพัก', fx='tape', music='hope'),
  dict(say=(B,'{6,10}ป๊าดดด! | ก๋วยเตี๋ยวเรือมาแล้วโว้ย!','ป๊าดดด! ก๋วยเตี๋ยวเรือมาแล้วโว้ย!'), cam=('close',B), st={B:dict(act='pick_high',prop='boatpack',face='laugh')}, pop='ป๊าดดด!'),
  dict(say=(TM,'{4,2}แม่มึงส่งมาหลายปานนี้ | {8,4}เปิดร้านขายได้เลยเด้!','แม่มึงส่งมาหลายปานนี้ เปิดร้านขายได้เลยเด้!'), cam=('two',B,TM), st={TM:dict(face='laugh',act='laugh'),B:dict(act='sit_floor',face='laugh',prop='boatpack')}),
  dict(dur=1.8, cam=('wide',), st={B:dict(act='laugh',face='laugh')}),
 ]),
 dict(id='S12 ทำ', bg='room', tod='night', pot=1200, st={B:dict(x=700,act='offer_floor',prop='ladle',face='happy',facing=1,z=0.2),TM:dict(x=1750,act='stand',prop='noodle',face='happy',facing=-1,z=0.0)}, beats=[
  dict(dur=2.6, cam=('wide',), fx='boil', music='light'),
 ]),
 dict(id='S12b เทน้ำซุป', bg='bowl', tod='noon', cut=True, st={}, beats=[
  dict(dur=2.6, cam=('at',1200,1400,1500), fx='pour'),
 ]),
 dict(id='S12c', bg='room', tod='night', pot=1200, cut=True, st={B:dict(x=700,act='offer_floor',prop='ladle',face='happy',facing=1,z=0.2),TM:dict(x=1750,act='stand',prop='noodle',face='happy',facing=-1,z=0.0)}, beats=[
  dict(say=(TM,'{6,2}เสร็จแล้วบ่? | กูรอจนท้องฮ้องแล้ว!','เสร็จแล้วบ่? กูรอจนท้องฮ้องแล้ว!'), cam=('med',TM), fx='boil'),
  dict(say=(B,'{4,4}ใจเย็น! | ของดีต้องรอ!','ใจเย็น! ของดีต้องรอ!'), cam=('close',B), fx='boil', pop='ของดีต้องรอ'),
 ]),
 dict(id='S13 คำแรก', bg='bowl', tod='noon', cut=True, st={}, beats=[
  dict(dur=2.2, cam=('at',1200,1350,1300), fx='chop', music='tender'),
 ]),
 dict(id='S13b', bg='room', tod='night', pot=1200, cut=True, st={B:dict(x=700,act='eat_floor',prop='noodle',face='soft',facing=1,z=0.2),TM:dict(x=1700,act='eat_floor',prop='noodle',face='happy',facing=-1,z=0.2)}, beats=[
  dict(dur=2.0, cam=('close',B), st={B:dict(face='sleepy')}),
 ]),
 dict(id='S13c ย้อนความหลัง', bg='noodle_shop', tod='flash', flashback=True, cut=True, st={M:dict(x=1700,act='eat_sit',prop='noodle',face='happy',facing=-1),B:dict(x=2100,act='eat_sit',prop='noodle',face='happy',facing=-1)}, beats=[
  dict(dur=4.0, cam=('two',M,B), cap='ร้านก๋วยเตี๋ยวเรือ ที่บ้านเฮา'),
 ]),
 dict(id='S13d', bg='room', tod='night', pot=1200, cut=True, st={B:dict(x=700,act='eat_floor',prop='noodle',face='holdtears_light',facing=1,z=0.2),TM:dict(x=1700,act='eat_floor',prop='noodle',face='happy',facing=-1,z=0.2,sweat=1)}, beats=[
  dict(say=(B,'{-6,-2}โอ๊ย... | แม่นเลย | {-10,-4}รสชาติที่คิดฮอด!','โอ๊ย... แม่นเลย รสชาติที่คิดฮอด!'), cam=('close',B)),
  dict(say=(TM,'{6,4}แซ่บคัก! | เติมเส้นอีกได้บ่?','แซ่บคัก! เติมเส้นอีกได้บ่?'), cam=('close',TM), st={TM:dict(face='laugh',act='offer_floor')}),
  dict(say=(B,'{6,4}เบา ๆ มึง! | กูสิแบ่งไว้กินหลายมื้อ!','เบา ๆ มึง! กูสิแบ่งไว้กินหลายมื้อ!'), cam=('two',B,TM), st={B:dict(face='laugh',act='eat_floor')}),
  dict(dur=1.6, cam=('wide',), st={B:dict(face='laugh',act='laugh'),TM:dict(face='laugh',act='laugh')}),
  dict(say=(B,'{-10,-4}แม่... | ลูกได้กินก๋วยเตี๋ยวแล้วเด้อ | {-14,-6}ขอบคุณหลาย ๆ เด้อแม่','แม่... ลูกได้กินก๋วยเตี๋ยวแล้วเด้อ\nขอบคุณหลาย ๆ เด้อแม่'), cam=('close',B), st={B:dict(act='phone_sit',prop='phone',face='holdtears_light'),TM:dict(act='eat_floor',face='soft')}, music='tender'),
 ]),
 dict(id='S14 ปิด', bg='home_front', tod='golden', st={M:dict(x=1200,act='phone',prop='phone',face='happy',facing=0)}, beats=[
  dict(say=(NR,'{-6,-4}บางครั้ง... | สิ่งที่คนไกลบ้านคิดถึง | ไม่ใช่อาหารราคาแพง','บางครั้ง... สิ่งที่คนไกลบ้านคิดถึง\nไม่ใช่อาหารราคาแพง'), cam=('close',M), st={M:dict(face='holdtears_light')}),
 ]),
 dict(id='S14b', bg='room', tod='night', pot=1200, cut=True, st={N:dict(x=1250,act='eat_floor',prop='noodle',face='happy',facing=1,z=-0.4),B:dict(x=700,act='eat_floor',prop='noodle',face='happy',facing=1,z=0.2),TM:dict(x=1750,act='eat_floor',prop='noodle',face='happy',facing=-1,z=0.2)}, beats=[
  dict(say=(NR,'{-6,-4}แต่เป็นรสชาติธรรมดา | ที่เคยกินอยู่ที่บ้าน','แต่เป็นรสชาติธรรมดา ที่เคยกินอยู่ที่บ้าน'), cam=('wide',), hold=1.2),
 ]),
 dict(id='S14c ปิด', bg='room', tod='night', cut=True, st={}, beats=[
  dict(dur=5.0, endcard2=True, music='hope', keep=True),
 ]),
]
# จังหวะเร็วขึ้น (กันคนเลื่อนผ่าน): พูดเร็วขึ้น 15% เว้นช่วงสั้นลง ช็อตเงียบสั้นลง
TEMPO=1.15; PIECE_GAP=0.08; HOLD_K=0.3; SILENT_K=0.5; SILENT_MIN=1.0
VOICES={'boy':('th-TH-NiwatNeural',4,6),'tum':('th-TH-NiwatNeural',-4,-14),'noi':('th-TH-PremwadeeNeural',-4,-14),'mom':('th-TH-PremwadeeNeural',-12,-22),
        'staff':('th-TH-PremwadeeNeural',4,8),'boss':('ko-KR-InJoonNeural',-10,-8),'nar':('th-TH-PremwadeeNeural',-8,-6)}
EQ={'boy':'highpass=f=80','tum':'highpass=f=70,equalizer=f=180:t=q:w=1:g=2','noi':'highpass=f=100','mom':'highpass=f=110,lowpass=f=7000,equalizer=f=900:t=q:w=1:g=2',
    'staff':'highpass=f=120','boss':'highpass=f=70','nar':'highpass=f=90'}
