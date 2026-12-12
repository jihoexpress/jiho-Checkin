# บทถ่ายทำ "อยากกินก๋วยเตี๋ยว" (ภาคแยกของ เงินวอนแลกน้ำตา)
# say=(who,'ช่วงพูด | ช่วงต่อไป',ซับ) · {rate,pitch} ปรับน้ำเสียง · '~0.8' = เงียบ
E,F,T,K,BU,PH,NR='ek','fon','tong','kim','bua','phum','nar'
NAMES={'ek':'เอก','fon':'น้ำฝน','tong':'โต้ง','kim':'เถ้าแก่คิม','bua':'แม่บัว','phum':'น้องภูมิ','nar':'ผู้บรรยาย'}
NCOL={'ek':(70,90,110),'fon':(190,95,120),'tong':(200,120,30),'kim':(27,38,79),'bua':(130,90,60),'phum':(40,130,170),'nar':(200,16,32)}
H=dict(vis=False)
ROOM1={E:dict(x=1000,act='hold_cup',prop='ramyeon',face='tired',facing=1,z=0.25,vapor=1),F:dict(x=1450,act='sit_floor',face='soft',facing=-1,z=0.1)}
PHONE_E={E:dict(x=1000,act='phone_sit',prop='phone',face='soft',facing=1,z=0.25),F:dict(x=1450,act='sit_floor',face='soft',facing=-1,z=0.1)}
POT={E:dict(x=700,act='sit_floor',face='happy',facing=1,z=0.2),F:dict(x=1700,act='sit_floor',face='happy',facing=-1,z=0.2)}
SCENES=[
 dict(id='S1 รามยอน', bg='room', tod='night', snow=True, st=ROOM1, beats=[
  dict(dur=3.0, cam=('wide',), cap='หน้าหนาว · ห้องพักคนงานที่เกาหลี', title='อยากกินก๋วยเตี๋ยว', music='soft'),
  dict(say=(E,'{-12,-4}รามยอนอีกแล้ว... | ~0.3 | {-6,-2}อยากกินก๋วยเตี๋ยวบ้านเฮาคักๆ','รามยอนอีกแล้ว... อยากกินก๋วยเตี๋ยวบ้านเฮาคัก ๆ'), cam=('close',E)),
  dict(say=(F,'{-2,0}กินกิมจิแกล้มไปก่อนเนาะ','กินกิมจิแกล้มไปก่อนเนาะ'), cam=('two',E,F), st={F:dict(act='offer_floor',prop='kimchi',face='happy')}),
  dict(say=(E,'{-10,-4}มันบ่แม่นน้ำซุปหมูตุ๋น | ของแม่เด้','มันบ่แม่นน้ำซุปหมูตุ๋นของแม่เด้'), cam=('close',E), st={E:dict(face='sad'),F:dict(act='sit_floor',prop=None,face='soft')}),
  dict(dur=2.0, cam=('med',E), st={E:dict(act='phone_sit',prop='phone',face='puzzled')}, fx='ring'),
 ]),
 dict(id='S2 แม่โทรมา', bg='home', tod='night', phone=True, cut=True, st={BU:dict(x=1150,face='puzzled',facing=0),PH:dict(x=1500,face='happy',facing=-1,z=-0.4)}, beats=[
  dict(say=(BU,'{-16,-4}กินมาม่าอีกแล้วบ้อ | ลูกเอ๊ย','กินมาม่าอีกแล้วบ้อ ลูกเอ๊ย'), cam=('close',BU)),
 ]),
 dict(id='S2b', bg='room', tod='night', snow=True, cut=True, st=PHONE_E, beats=[
  dict(say=(E,'{-10,-2}แม่... | ~0.3 | {-14,-4}คิดฮอดก๋วยเตี๋ยวแม่หลาย','แม่... คิดฮอดก๋วยเตี๋ยวแม่หลาย'), cam=('close',E), st={E:dict(face='holdtears_light')}, music='tender'),
 ]),
 dict(id='S2c', bg='home', tod='night', phone=True, cut=True, st={BU:dict(x=1150,face='happy',facing=0),PH:dict(x=1500,face='happy',facing=-1,z=-0.4)}, beats=[
  dict(say=(BU,'{-16,-4}จั่งซั้น... | {-12,-2}แม่สิส่งไปให้!','จั่งซั้น... แม่สิส่งไปให้!'), cam=('close',BU)),
 ]),
 dict(id='S3 จัดกล่อง', bg='home', tod='morning', box=(1200,'open'), st={BU:dict(x=750,act='sit_floor',face='happy',facing=1),PH:dict(x=1650,act='sit_floor',face='happy',facing=-1)}, beats=[
  dict(dur=3.2, cam=('wide',), cap='ทางบ้าน · อีสาน', st={BU:dict(act='offer_floor',prop='pack')}, music='light'),
  dict(say=(BU,'{-14,-2}ใส่ลูกชิ้นไปนำ | {-10,0}ลูกแม่มักลูกชิ้น','ใส่ลูกชิ้นไปนำ ลูกแม่มักลูกชิ้น'), cam=('two',BU,PH), st={BU:dict(act='offer_floor',prop='balls',face='happy')}),
  dict(say=(PH,'{6,4}แม่! | ถามร้านก่อน! | {2,2}บ่แม่นทุกอย่างส่งได้เด้อ','แม่! ถามร้านก่อน!\nบ่แม่นทุกอย่างส่งได้เด้อ'), cam=('med',PH), st={PH:dict(act='point',face='stern')}),
  dict(say=(BU,'{-14,-2}โอ๊ะ... | จั่งซั้นบ้อ','โอ๊ะ... จั่งซั้นบ้อ'), cam=('close',BU), st={BU:dict(act='sit_floor',prop='balls',face='puzzled')}),
  dict(dur=4.2, cam=('close',PH), st={PH:dict(act='phone_sit',prop='phone',face='neutral'),BU:dict(prop=None)}, chat=['สวัสดีครับ','อยากส่งของกินไปให้พ่อที่เกาหลี','ส่งอะไรได้บ้างครับ'], chat_to='บ้านส่งของเกาหลี', fx='tap'),
  dict(say=(BU,'{-16,-4}ถามให้แน่ เด้อลูก','ถามให้แน่ เด้อลูก'), cam=('two',BU,PH), st={BU:dict(face='soft'),PH:dict(face='happy')}),
  dict(say=(BU,'{-18,-6}กินให้อิ่มเด้อลูก...','กินให้อิ่มเด้อลูก...'), cam=('med',BU), box=(1200,'heart'), st={BU:dict(act='write_floor',prop='note',face='soft'),PH:dict(act='sit_floor',prop=None,face='soft')}, fx='tape', music='tender'),
  dict(dur=2.0, card='ต่อมา...|กล่องจากบ้าน เดินทางมาถึงเกาหลี'),
 ]),
 dict(id='S4 กล่องมาถึง', bg='room', tod='night', snow=True, box=(1450,'heart',0), st={E:dict(x=2200,facing=-1,face='tired'),F:dict(x=600,act='sit_floor',face='soft',facing=1,z=-0.3)}, beats=[
  dict(dur=3.0, cam=('wide',), cap='หลังเลิกงาน', st={E:dict(to=1000,face='shock')}),
  dict(say=(E,'{-2,2}กล่องจากแม่!','กล่องจากแม่!'), cam=('med',E), st={E:dict(act='crouch',face='happy',facing=1)}, music='light'),
  dict(dur=2.4, cam=('two',E,F), box=(1450,'open',0), st={E:dict(act='crouch_show',prop='note',face='awe')}),
  dict(say=(E,'{-14,-4}กินให้อิ่ม ห่มผ้าให้อุ่น | ~0.3 | {-18,-6}คิดฮอดเด้อลูก... แม่','"กินให้อิ่ม ห่มผ้าให้อุ่น คิดฮอดเด้อลูก... แม่"'), cam=('close',E), box=(1450,'open',0), st={E:dict(act='read_floor',prop='note',face='holdtears_light')}, music='tender'),
 ]),
 dict(id='S5 ต้มก๋วยเตี๋ยว', bg='room', tod='night', snow=True, pot=1200, st=POT, beats=[
  dict(dur=3.0, cam=('wide',), fx='boil', music='light'),
  dict(say=(F,'{0,2}หอมคือที่บ้านเลยพี่','หอมคือที่บ้านเลยพี่'), cam=('two',E,F), fx='boil'),
  dict(dur=1.8, cam=('wide',), fx='door', st={T:dict(x=2350,facing=-1,face='happy',z=-0.3)}),
  dict(say=(T,'{8,4}หอมไปฮอดห้องข้างๆ เด้ | {10,4}พี่เอก!','หอมไปฮอดห้องข้าง ๆ เด้ พี่เอก!'), cam=('med',T), fx='door_o', st={T:dict(to=2100,face='laugh'),K:dict(x=2350,facing=-1,face='puzzled',z=-0.5)}),
  dict(say=(K,'뭐야 이거?','뭐야 이거? (มวอยา อีกอ?) — อะไรเนี่ย'), cam=('med',K), fx='door_o', st={K:dict(face='puzzled')}),
  dict(say=(E,'{4,2}มาๆ | ก๋วยเตี๋ยวแม่ส่งมาจากบ้าน','มา ๆ ก๋วยเตี๋ยวแม่ส่งมาจากบ้าน'), cam=('two',E,K), fx='door_o', st={E:dict(act='offer_floor',prop='noodle',face='happy')}),
 ]),
 dict(id='S6 เผ็ด', bg='room', tod='night', snow=True, pot=1200, st={E:dict(x=450,act='eat_floor',prop='noodle',face='happy',facing=1,z=0.2),F:dict(x=800,act='eat_floor',prop='noodle',face='happy',facing=1,z=-0.2),K:dict(x=1650,act='eat_floor',prop='noodle',face='neutral',facing=-1,z=0.2),T:dict(x=2000,act='eat_floor',prop='noodle',face='happy',facing=-1,z=-0.2)}, beats=[
  dict(dur=2.6, cam=('wide',), fx='boil'),
  dict(dur=1.6, cam=('close',K), st={K:dict(face='awe')}),
  dict(say=(K,'{0,6}매워! | 매워!','매워! 매워! (แมวอ!) — เผ็ด! เผ็ด!'), cam=('close',K), fx='spicy', st={K:dict(face='shock',sweat=1)}),
  dict(dur=1.8, cam=('wide',), fx='spicy', st={T:dict(act='laugh',face='laugh'),E:dict(face='laugh'),F:dict(face='laugh')}),
  dict(say=(K,'{4,2}한 그릇 더!','한 그릇 더! (ฮัน กือรึด ทอ!) — อีกชาม!'), cam=('two',K,E), st={K:dict(act='offer_floor',face='happy',sweat=1),T:dict(act='eat_floor',face='laugh')}),
  dict(dur=2.0, cam=('wide',), st={E:dict(face='laugh',act='laugh'),T:dict(face='laugh',act='laugh'),F:dict(face='laugh')}),
 ]),
 dict(id='S7 ภูมิ', bg='home', tod='night', phone=True, cut=True, st={PH:dict(x=1200,face='happy',facing=0),BU:dict(x=1500,face='happy',facing=-1,z=-0.4)}, beats=[
  dict(say=(PH,'{4,6}พ่อ... | แซ่บบ่?','พ่อ... แซ่บบ่?'), cam=('close',PH), music='tender'),
 ]),
 dict(id='S7b', bg='room', tod='night', snow=True, cut=True, pot=1200, st={E:dict(x=800,act='hold_cup',prop='noodle',face='holdtears_light',facing=1,z=0.25),F:dict(x=1550,act='sit_floor',face='soft',facing=-1)}, beats=[
  dict(say=(E,'{-8,-2}แซ่บ... | ~0.4 | {-14,-4}แซ่บคือแม่เฮ็ดเลยลูก','แซ่บ... แซ่บคือแม่เฮ็ดเลยลูก'), cam=('close',E)),
  dict(dur=2.6, cam=('wide',), st={E:dict(face='happy'),F:dict(face='happy')}),
 ]),
 dict(id='S8 ปิด', bg='room', tod='night', st={}, beats=[
  dict(say=(NR,'อยากส่งรสมือจากบ้าน ไปให้คนที่รัก | ทักถามบ้านส่งของเกาหลี ก่อนแพ็กนะคะ','อยากส่งรสมือจากบ้าน ไปให้คนที่รัก ทักถามบ้านส่งของเกาหลีก่อนแพ็กนะคะ'), endcard=True, music='stop'),
 ]),
]
# เสียง: เอก/โต้ง = ชายไทย (ปรับโทนต่างกัน) · น้ำฝน/แม่บัว/ภูมิ = หญิงไทยปรับโทน · คิม = ชายเกาหลี
VOICES={'ek':('th-TH-NiwatNeural',-6,-8),'tong':('th-TH-NiwatNeural',8,6),'fon':('th-TH-PremwadeeNeural',-4,-4),'bua':('th-TH-PremwadeeNeural',-14,-22),
        'phum':('th-TH-PremwadeeNeural',2,38),'kim':('ko-KR-InJoonNeural',-10,-8),'nar':('th-TH-PremwadeeNeural',0,0)}
EQ={'ek':'highpass=f=70,equalizer=f=180:t=q:w=1:g=2.5,equalizer=f=3000:t=q:w=1:g=-1','tong':'highpass=f=100,equalizer=f=2600:t=q:w=1:g=3',
    'fon':'highpass=f=100,equalizer=f=2800:t=q:w=1:g=1','bua':'highpass=f=110,lowpass=f=6500,equalizer=f=900:t=q:w=1:g=2',
    'phum':'highpass=f=150,equalizer=f=3500:t=q:w=1:g=2','kim':'highpass=f=70,equalizer=f=160:t=q:w=1:g=2','nar':'highpass=f=90'}
