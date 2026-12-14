# ต้นแบบคลิปสั้น (~45 วิ) "แบบเล่าเรื่องร้าน" ย่อจากคลิปตัวอย่างเต็ม (ถอดโครงจากคลิปร้านซ่อมคอม: เปิดด้วยสรุปเรื่องทั้งหมด → ที่มากฎ → เหตุการณ์ → ถูกแซะ → ผลของทางลัด → กลับมาขอโทษ → ข้อคิด)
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
P_MO='{-7,-6}'; P_SF='{1,14}'; P_SOFT='{-8,-4}'
SCENES=[
 # 1 ฮุก (~6 วิ)
 dict(id='H1 ฮุก', g=1, bg='parcel_shop', tod='late_morning', st={MO:dict(x=900,act='stand',face='sad',facing=1),SF:dict(x=1550,act='stand',face='puzzled',facing=-1)}, objs=[('orangebag',720,0)], beats=[
  dict(say=(NR,'ป้าที่เคยเดินหนีออกจากร้าน | วันนี้กลับมา พร้อมถุงส้มหนึ่งถุง',''), cam=('two',MO,SF), music='low'),
 ]),
 # 2 เหตุการณ์ (~14 วิ)
 dict(id='E1 ขอแพ็กใหม่', g=2, bg='parcel_shop', tod='late_morning', cut=True, st={MO:dict(x=760,act='stand',face='happy',facing=1),SF:dict(x=1640,act='stand',face='soft',facing=-1)}, box=(1200,'old'), beats=[
  dict(say=(NR,'อาทิตย์ก่อน ป้ายกกล่องเก่า ๆ มาส่งให้ลูกที่เกาหลี',''), cam=('two',MO,SF), music='tense'),
  dict(say=(NR,P_SF+'ขอหนูเปลี่ยนกล่อง แพ็กใหม่ให้แน่นก่อนนะคะ',''), cam=('close',SF), st={SF:dict(act='crouch',face='worry')}),
  dict(say=(NR,P_MO+'ยุ่งยากจัง กล่องเดิมก็ส่งได้',''), cam=('close',MO), st={MO:dict(face='angry',act='point')}),
  dict(say=(NR,'ป้ายกกล่องเดิม เดินออกไปทันที',''), cam=('wide',), st={MO:dict(act='carry',face='angry',to=-300,facing=-1),SF:dict(face='sad',act='stand')}),
 ]),
 # 3 ผลของทางลัด (~8 วิ)
 dict(id='C2 กล่องยุบ', g=3, bg='house_in', tod='late_morning', cut=True, st={MO:dict(x=1200,act='phone_sit',face='worry',facing=-1)}, beats=[
  dict(say=(NR,'ฝากคนอื่นส่งไปแบบเดิม | ของถึงมือลูก กล่องยุบ ขนมแตกเละ',''), cam=('wide',), over='photo_crushed', music='low'),
  dict(dur=1.4, cam=('ecu',MO), st={MO:dict(face='holdtears')}),
 ]),
 # 4 กลับมา + ข้อคิด (~15 วิ)
 dict(id='B1 ขอโทษ', g=4, bg='parcel_shop', tod='morning', cut=True, st={MO:dict(x=640,act='bow',face='holdtears_light',facing=1),SF:dict(x=1640,act='stand',face='awe',facing=-1)}, objs=[('orangebag',800,0)], box=(1200,'old'), beats=[
  dict(say=(NR,P_MO+'ขอโทษนะหนู | คราวนี้แพ็กให้แน่น ๆ เลย',''), cam=('close',MO), music='warm'),
  dict(say=(NR,P_SF+'หนูแค่อยากให้ของจากแม่ ถึงมือลูกครบทุกชิ้นค่ะ',''), cam=('close',SF), box=(1200,'bubble'), st={SF:dict(face='soft'),MO:dict(act='stand',face='soft')}),
 ]),
 dict(id='M1 ข้อคิด', g=5, bg='parcel_shop', tod='morning', cut=True, st={MO:dict(x=640,act='stand',face='happy',facing=1),SF:dict(x=1640,act='stand',face='happy',facing=-1)}, objs=[('orangebag',800,0)], box=(1200,'wrapped'), beats=[
  dict(say=(NR,P_SOFT+'เพราะบางครั้ง ความละเอียดที่ดูยุ่งยาก | คือสิ่งที่พาความห่วงใย ไปถึงปลายทางครับ',''), cam=('at',1150,1900,1250,1500), music='tender'),
  dict(dur=1.8, cam=('at',1150,1700,1000,1120), music='hush'),
 ]),
]
VOICES={'nar':('th-TH-NiwatNeural',-5,+4)}   # ผู้บรรยายชายเสียงหนุ่มขึ้น (ยกระดับเสียง ไม่ลากช้า)
HUMAN=True   # voice.py: ขึ้นต้นวลีสูง-ท้ายประโยคต่ำและช้าลง + หายใจเบา ๆ ก่อนพูด + บีบเสียงน้อยลง
EQ={'nar':'highpass=f=90,equalizer=f=200:t=q:w=1:g=-2'}
