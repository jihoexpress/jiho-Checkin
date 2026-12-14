# คลิปตัวอย่าง "แบบเล่าเรื่องร้าน" (ถอดโครงจากคลิปร้านซ่อมคอม: เปิดด้วยสรุปเรื่องทั้งหมด → ที่มากฎ → เหตุการณ์ → ถูกแซะ → ผลของทางลัด → กลับมาขอโทษ → ข้อคิด)
# เรื่องแต่งใหม่ของร้าน "บ้านส่งของเกาหลี" · ผู้บรรยายคนเดียวเล่าทั้งเรื่อง (อ่านบทพูดตัวละครด้วยน้ำเสียงต่างกันเล็กน้อย) แบบต้นแบบ
# ไม่ระบุราคา/ระยะเวลาส่ง/รายการของที่ส่งได้ · ขั้นตอนในเรื่อง (แพ็กกล่องใหม่) ให้เจ้าของร้านตรวจว่าตรงกับร้านจริงก่อนโพสต์
NR,MO,SF='nar','mom','staff'
NAMES={'nar':'ผู้บรรยาย','mom':'ป้าข้างบ้าน','staff':'น้องพนักงาน','own2':'คนรู้จัก'}
NCOL={k:(255,255,255) for k in NAMES}
TEMPO=1.0; PIECE_GAP=0.26; HOLD_K=0.85; SILENT_K=1.0; SILENT_MIN=1.2; FMIN=0.6
NOLOGO=True; DRAMA=True
TARGET={}
G0=-920   # ระดับเคาน์เตอร์ในฉากร้าน (เทียบพื้น)
# น้ำเสียงคำพูดตัวละคร (ผู้บรรยายอ่านเอง): ป้า = ช้าลงนิด สูงขึ้นนิด · น้องพนักงาน = นุ่ม สูงขึ้น
P_MO='{-4,10}'; P_SF='{2,22}'; P_SOFT='{-8,-4}'
SCENES=[
 # ===== 1 ฮุก: เล่าทั้งเรื่องใน ~15 วิ (ปัญหา → ความขัดแย้ง → ปมกลับใจ) =====
 dict(id='H1 ร้าน', g=1, bg='parcel_shop', tod='late_morning', st={MO:dict(x=760,act='carry',prop=None,face='happy',facing=1),SF:dict(x=1640,act='stand',face='soft',facing=-1)}, box=(1200,'old'), beats=[
  dict(say=(NR,'ป้าข้างบ้าน ยกกล่องของฝากเก่า ๆ | มาส่งให้ลูกสาวที่เกาหลี',''), cam=('wide',), music='low'),
  dict(say=(NR,'แต่พอน้องพนักงาน ขอเปลี่ยนกล่องแพ็กใหม่ให้แน่นหนา | ป้ากลับหน้าบึ้ง แล้วยกกล่องเดิมเดินออกจากร้าน',''), cam=('close',MO), st={MO:dict(face='angry')}),
 ]),
 dict(id='H2 กลับมา', g=1, bg='parcel_shop', tod='late_morning', cut=True, st={MO:dict(x=500,act='stand',face='sad',facing=1),SF:dict(x=1800,act='stand',face='puzzled',facing=-1)}, objs=[('orangebag',330,0)], beats=[
  dict(say=(NR,'ทว่าอาทิตย์ต่อมา | ป้าคนเดิม กลับหิ้วถุงส้ม เดินก้มหน้ากลับมาที่ร้านเอง',''), cam=('med',MO)),
 ]),
 # ===== 2 ที่มาของกฎ =====
 dict(id='R1 กฎร้าน', g=2, bg='parcel_shop', tod='late_morning', cut=True, st={SF:dict(x=1300,act='stand',face='soft',facing=-1)}, box=(800,'old'), beats=[
  dict(dur=1.6, cam=('at',1200,1700,1250), music='soft'),
  dict(say=(NR,'น้องพนักงานร้านส่งของ | เห็นกล่องมาแล้วทุกแบบ',''), cam=('med',SF)),
  dict(say=(NR,'กล่องเก่ายุบ เทปแปะไม่กี่รอบ | ยิ่งเดินทางไกล ก็ยิ่งเสี่ยงบุบแตกกลางทาง',''), cam=('at',800,2150,1500), st={SF:dict(face='worry')}),
  dict(say=(NR,'ร้านเลยมีกฎง่าย ๆ ข้อเดียว | ทุกกล่อง ต้องแพ็กให้แน่นก่อนส่ง | เหมือนกันทุกคน',''), cam=('two',SF,SF), box=(800,'wrapped'), st={SF:dict(face='proud',act='point')}),
 ]),
 # ===== 3 เหตุการณ์ =====
 dict(id='E1 ป้ามา', g=3, bg='parcel_shop', tod='late_morning', cut=True, st={MO:dict(x=-200,act='carry',face='happy',facing=1),SF:dict(x=1640,act='stand',face='soft',facing=-1)}, beats=[
  dict(say=(NR,'บ่ายวันหนึ่ง | ป้าข้างบ้าน ยกกล่องกระดาษเก่ามาวางบนพื้นหน้าเคาน์เตอร์',''), cam=('wide',), st={MO:dict(to=760)}, music='tense'),
  dict(say=(NR,P_MO+'ส่งไปหาลูกหน่อยนะหนู | ขนมป้าทำเองทั้งนั้น รีบ ๆ เลยนะ',''), cam=('close',MO), box=(1200,'old'), st={MO:dict(act='stand',face='happy')}),
  dict(say=(NR,'น้องพนักงานยิ้มรับ | ค่อย ๆ ก้มลงดูรอบกล่อง ก่อนจะบอกเบา ๆ ว่า',''), cam=('two',SF,MO), box=(1200,'old'), st={SF:dict(to=1520,act='crouch',face='worry')}),
  dict(say=(NR,P_SF+'กล่องนี้บางไปนิดค่ะป้า | ขอหนูเปลี่ยนกล่องใหม่ ห่อกันกระแทกให้ก่อนนะคะ',''), cam=('close',SF), box=(1200,'old'), st={SF:dict(act='stand',face='soft')}),
  dict(say=(NR,'รอยยิ้มของป้า หุบลงทันที',''), cam=('ecu',MO), box=(1200,'old'), st={MO:dict(face='stern')}),
  dict(say=(NR,P_MO+'รู้จักกันมาตั้งนาน | ทำไมยุ่งยากจัง กล่องเดิมก็ส่งได้',''), cam=('close',MO), box=(1200,'old'), st={MO:dict(face='angry',act='point')}),
  dict(say=(NR,'น้องพนักงานตอบเรียบ ๆ ว่า | '+P_SF+'ทุกกล่องที่ส่งจากร้าน แพ็กแบบเดียวกันหมดเลยค่ะ',''), cam=('ots',MO,SF), box=(1200,'old'), st={MO:dict(act='stand'),SF:dict(face='soft_stern')}),
  dict(say=(NR,'ป้าถอนหายใจแรง | ยกกล่องเดิม เดินออกไปโดยไม่หันกลับมา',''), cam=('wide',), st={MO:dict(act='carry',face='angry',to=-300,facing=-1),SF:dict(face='sad')}),
  dict(dur=1.6, cam=('med',SF), st={SF:dict(face='sad')}),
 ]),
 # ===== 4 ผลของทางลัด =====
 dict(id='C1 ฝากคนรู้จัก', g=4, bg='village_road', tod='late_morning', cut=True, st={MO:dict(x=800,act='give',face='neutral',facing=1),'own2':dict(x=1450,act='receive',face='happy',facing=-1)}, box=(1120,'old'), beats=[
  dict(say=(NR,'ป้าเอากล่องเดิม ไปฝากคนรู้จักที่บอกว่า | '+P_SOFT+'ส่งให้ได้เลย ไม่ต้องแพ็กใหม่หรอก',''), cam=('two',MO,'own2'), music='low'),
 ]),
 dict(id='C2 กล่องยุบ', g=4, bg='house_in', tod='late_morning', cut=True, st={MO:dict(x=1200,act='phone_sit',face='worry',facing=-1)}, beats=[
  dict(say=(NR,'แต่พอกล่องไปถึงมือลูกสาว | มุมกล่องยุบ ขนมข้างในแตกเละ',''), cam=('wide',), over='photo_crushed'),
  dict(say=(NR,'ลูกสาวส่งรูปมาให้ดู | ป้านั่งมองจออยู่นาน จนพูดอะไรไม่ออก',''), cam=('close',MO), st={MO:dict(face='holdtears')}),
  dict(dur=2.2, cam=('ecu',MO), st={MO:dict(face='holdtears')}),
 ]),
 # ===== 5 กลับมาที่ร้าน =====
 dict(id='B1 หน้าร้าน', g=5, bg='parcel_shop', tod='morning', cut=True, st={SF:dict(x=1640,act='lift',face='neutral',facing=1),MO:dict(x=-150,act='stand',face='sad',facing=1)}, beats=[
  dict(say=(NR,'เช้าวันเสาร์ | น้องพนักงานกำลังจัดชั้นกล่องอยู่ ก็ต้องหยุดมือ',''), cam=('med',SF), music='warm'),
  dict(say=(NR,'เมื่อเห็นป้าคนเดิม | ยืนลังเลอยู่หน้าร้าน',''), cam=('wide',), st={MO:dict(to=520,face='sad'),SF:dict(act='stand',face='awe',facing=-1)}),
  dict(say=(NR,'ป้าวางถุงส้ม กับกล่องขนมชุดใหม่ลงตรงหน้า | แล้วพูดเบา ๆ ว่า',''), cam=('two',MO,SF), objs=[('orangebag',800,0)], box=(1200,'old'), st={MO:dict(to=640,face='sad')}),
  dict(say=(NR,P_MO+'วันนั้นป้าพูดไม่ดีเลย | ขอโทษนะหนู',''), cam=('close',MO), objs=[('orangebag',800,0)], box=(1200,'old'), st={MO:dict(face='holdtears_light',act='bow')}),
  dict(say=(NR,P_MO+'คราวนี้ แพ็กให้แน่น ๆ | เหมือนลูกค้าทุกคนเลยนะ',''), cam=('close',MO), objs=[('orangebag',800,0)], box=(1200,'old'), st={MO:dict(face='soft',act='stand')}),
  dict(say=(NR,'น้องพนักงานยิ้มบาง ๆ แล้วตอบว่า',''), cam=('med',SF), objs=[('orangebag',800,0)], box=(1200,'old'), st={SF:dict(face='smile_small')}),
  dict(say=(NR,P_SF+'ที่ขอแพ็กใหม่วันนั้น ไม่ใช่อยากให้ป้ายุ่งยากนะคะ | หนูแค่อยากให้ของจากแม่ | ถึงมือลูกครบทุกชิ้น',''), cam=('close',SF), objs=[('orangebag',800,0)], box=(1200,'bubble'), st={SF:dict(face='soft')}),
  dict(say=(NR,'ป้าพยักหน้าช้า ๆ | แล้วเลื่อนถุงส้ม มาวางไว้ข้างตาชั่ง',''), cam=('at',1100,1950,1300,1150), objs=[('orangebag',800,0)], box=(1200,'wrapped'), st={MO:dict(face='happy'),SF:dict(face='happy')}),
 ]),
 # ===== 6 ข้อคิดปิดท้าย =====
 dict(id='M1 ข้อคิด', g=6, bg='parcel_shop', tod='morning', cut=True, st={MO:dict(x=640,act='stand',face='happy',facing=1),SF:dict(x=1640,act='stand',face='happy',facing=-1)}, objs=[('orangebag',800,0)], box=(1200,'wrapped'), beats=[
  dict(say=(NR,P_SOFT+'เพราะบางครั้ง ความละเอียดที่ดูเหมือนยุ่งยาก | คือสิ่งที่พาความห่วงใย ไปถึงปลายทางได้จริงครับ',''), cam=('at',1150,1900,1250,1500), music='tender'),
  dict(dur=2.6, cam=('at',1150,1700,1000,1120), music='hush'),
 ]),
]
VOICES={'nar':('th-TH-NiwatNeural',-10,-12)}
EQ={'nar':'highpass=f=90,equalizer=f=200:t=q:w=1:g=-2'}
