# ละครสั้น "น้ำพริกแม่ อร่อยที่สุดในเกาหลี" · 2D แนวตั้ง 9:16 · สไตล์หลัก · จบในตอน ไม่มีเลข EP ไม่มี "ติดตามตอนต่อไป" · ไม่มีป้าย AI บนจอ
# จังหวะช้าลงกว่าซีรีส์บักบอย: เปลี่ยนมุมกล้องราว 3–5 วิ ตามที่สั่ง
S_,MO,OY,LE,MB,ST,NR='sua','moo','oy','lee','mbua','staff','nar'
NAMES={'sua':'เสือ','moo':'หมู','oy':'พี่อ้อย','lee':'หัวหน้าลี','mbua':'แม่บัว','staff':'พนักงาน','nar':'เสือ'}
NCOL={'sua':(238,126,40),'moo':(70,140,84),'oy':(150,90,160),'lee':(64,72,92),'mbua':(200,110,120),'staff':(30,40,80),'nar':(238,126,40)}
TEMPO=1.0; PIECE_GAP=0.14; HOLD_K=0.8; SILENT_K=1.0; SILENT_MIN=1.2
U='uniform'
SCENES=[
 # ---------- 1 ฮุก
 dict(id='S1 ฮุก', bg='canteen', tod='noon', st={S_:dict(x=900,act='eat_sit',prop='rice',face='holdtears',facing=1,rich=U),MO:dict(x=1550,act='eat_sit',prop='tray',face='shock',facing=-1,rich=U)}, beats=[
  dict(dur=2.0, cam=('insert',S_), over='mixrice', music='tender'),
  dict(dur=1.4, cam=('close',S_)),
  dict(say=(MO,'{2,0}เผ็ดปานนั้นเลยบ้อ?',''), cam=('two',S_,MO)),
  dict(say=(S_,'{6,4}บ่แม่น! | {-2,-2}กูบ่ได้กินข้าวแซ่บมาหลายมื้อแล้ว!',''), cam=('close',S_)),
  dict(say=(NR,'{-4,-4}มาเกาหลีมีเงินเต็มกระเป๋า | แต่สิ่งที่ผมอยากได้ที่สุด | {-2,-6}กลับเป็นน้ำพริกกระปุกเดียว!',''), cam=('ecu',S_), st={S_:dict(act='pick_high',prop='jar',face='holdtears')}),
  dict(dur=1.6, card='ย้อนกลับไปก่อนหน้านี้', music='stop'),
 ]),
 # ---------- 2 ความฝันของคนอยากรวย
 dict(id='S2 บ้าน', bg='home_fan', tod='afternoon', st={S_:dict(x=1500,act='sit_floor',prop='phone',face='awe',facing=-1,z=0.2),MB:dict(x=700,act='sit_floor',face='soft',facing=1,z=0.0)}, beats=[
  dict(dur=1.8, cam=('close',S_), phonevid='korea', music='light'),
  dict(say=(S_,'{4,4}ไปเกาหลีคราวนี้ | {6,6}ลูกสิหาเงินหลาย ๆ มาให้แม่!',''), cam=('two',MB,S_), st={S_:dict(act='point',prop=None,face='proud')}),
  dict(say=(MB,'{-8,-2}ไปอยู่บ้านเขา | {-10,-4}กินอาหารเขาให้ได้เด้อลูก',''), cam=('close',MB)),
  dict(say=(S_,'{6,4}สบายมากแม่ | {8,6}เรื่องกินบ่เคยเป็นปัญหาสำหรับลูก!',''), cam=('close',S_), st={S_:dict(act='pat_chest',face='laugh')}),
 ]),
 # ---------- 3 ตื่นไปทำงาน
 dict(id='S3 ตีห้า', bg='room', tod='predawn', cut=True, st={S_:dict(x=900,act='lie',face='sleepy',z=0.25),MO:dict(x=1650,act='lie',face='sleepy',z=-0.1)}, beats=[
  dict(dur=1.6, cam=('wide',), cap='05:00 น.', fx='alarm'),
 ]),
 dict(id='S3b แต่งตัว', bg='room', tod='predawn', cut=True, montage=[
     ('room','predawn',{S_:dict(x=1100,act='shake',face='sleepy',rich=U)},('med',S_),None),
     ('room','predawn',{MO:dict(x=1100,act='hold_small',prop='lunchbox',face='sleepy',rich=U)},('med',MO),None),
     ('room','predawn',{S_:dict(x=900,act='walk',face='neutral',rich=U),MO:dict(x=1500,act='walk',face='neutral',rich=U)},('wide',),None)], mt=1.4,
  st={S_:dict(x=1100,act='stand',face='sleepy',rich=U),MO:dict(x=1100,act='stand',face='sleepy',rich=U)}, beats=[
  dict(dur=4.2, keep=True, music='light'),
 ]),
 dict(id='S3c', bg='room', tod='predawn', cut=True, st={S_:dict(x=850,act='stand',face='happy',facing=1,rich=U),MO:dict(x=1500,act='stand',face='happy',facing=-1,rich=U)}, beats=[
  dict(say=(S_,'{2,2}ดีเนาะ | โรงงานมีข้าวให้กิน | {6,4}บ่ต้องเสียเงินซื้อกับข้าว!',''), cam=('two',S_,MO)),
  dict(say=(MO,'{4,-2}แม่น! | {6,0}ประหยัดเงินได้อีกหลาย!',''), cam=('close',MO), st={MO:dict(face='laugh',act='point')}),
 ]),
 # ---------- 4 นั่งรถไปโรงงาน
 dict(id='S4 ถนน', bg='ind_road', tod='morning', st={}, beats=[
  dict(dur=2.0, cam=('wide',), fx='van', van=(-800,2400), music='hope'),
 ]),
 dict(id='S4b ในรถ', bg='van_in', tod='morning', cut=True, st={OY:dict(x=500,act='sit',face='neutral',rich=U),S_:dict(x=1100,act='sit',face='awe',rich=U),MO:dict(x=1700,act='sit',face='sleepy',facing=-1,rich=U)}, beats=[
  dict(say=(NR,'{-2,-2}ตอนนั้นผมคิดว่ามาทำงานเกาหลี | {0,-2}คงได้กินอาหารอร่อย ๆ ทุกมื้อ',''), cam=('close',S_), fx='van'),
 ]),
 dict(id='S4c ฝันอาหาร', bg='kfeast', tod='noon', cut=True, st={S_:dict(x=1200,act='pick_high',face='money',facing=0)}, beats=[
  dict(dur=2.0, cam=('med',S_), pop='ปิ้งย่าง! ไก่ทอด!', music='awe', fx='heaven'),
 ]),
 dict(id='S4d', bg='van_in', tod='morning', cut=True, st={OY:dict(x=500,act='sit',face='neutral',rich=U),S_:dict(x=1100,act='pat_chest',face='happy',rich=U),MO:dict(x=1700,act='sit',face='sleepy',facing=-1,rich=U)}, beats=[
  dict(dur=1.8, cam=('two',S_,MO), music='light'),
 ]),
 # ---------- 5 ชีวิตคนงานโรงงาน
 dict(id='S5 โรงงาน', bg='factory', tod='morning', cut=True, st={S_:dict(x=1000,act='crouch_show',face='neutral',facing=1,rich=U),OY:dict(x=1750,act='crouch_show',face='neutral',facing=-1,rich=U)}, beats=[
  dict(dur=2.0, cam=('wide',), music='work'),
  dict(dur=1.8, cam=('close',S_), st={S_:dict(face='stern')}),
  dict(dur=1.4, cam=('ecu',S_), fx='clockspin', st={S_:dict(face='tired',look=1)}),
  dict(say=(S_,'{-6,-2}เมื่อยขาคัก | {4,4}อีกจักหน่อยกะได้กินข้าวแล้ว!',''), cam=('close',S_), st={S_:dict(face='tired')}),
 ]),
 # ---------- 6 อาหารเกาหลีมื้อแรก
 dict(id='S6 มื้อแรก', bg='canteen', tod='noon', cut=True, st={S_:dict(x=300,act='walk',prop='tray',face='happy',facing=1,rich=U),MO:dict(x=1550,act='eat_sit',prop='tray',face='happy',facing=-1,rich=U)}, beats=[
  dict(dur=1.8, cam=('track',S_), st={S_:dict(to=900)}, music='light'),
  dict(dur=2.2, cam=('insert',S_), over='tray'),
  dict(dur=1.6, cam=('close',S_), st={S_:dict(act='eat_sit',prop='spoon',face='puzzled')}, pop='เอ๊ะ...?'),
  dict(dur=1.4, cam=('ecu',S_), st={S_:dict(act='eat_sit',prop='spoon',face='flat')}),
  dict(say=(S_,'{-6,-2}บักหมู... | {-2,0}น้ำพริกอยู่ไส?',''), cam=('two',S_,MO), st={S_:dict(act='eat_sit',prop='tray',face='nervous')}),
  dict(say=(MO,'{4,-2}โรงงานเกาหลีเด้อ | {8,2}มึงสิหาน้ำพริกแม่มึงอยู่ไส!',''), cam=('close',MO), st={MO:dict(face='laugh')}),
  dict(dur=1.6, cam=('two',S_,MO), st={MO:dict(face='happy'),S_:dict(face='sad')}),
 ]),
 # ---------- 7 กินข้าวไม่ลง
 dict(id='S7 กินไม่ลง', bg='canteen', tod='noon', cut=True, st={S_:dict(x=900,act='drink',prop='cup',face='nervous',facing=1,rich=U),MO:dict(x=1550,act='eat_sit',prop='tray',face='happy',facing=-1,rich=U)}, beats=[
  dict(dur=1.6, cam=('close',S_)),
  dict(say=(MO,'{4,0}มึงบ่กินกูขอเด้อ!',''), cam=('close',MO), st={MO:dict(act='point')}),
  dict(say=(S_,'{-2,-2}เอาไปโลด | {-4,-4}กูบ่คุ้นกับรสชาติแบบนี้!',''), cam=('two',S_,MO), st={S_:dict(act='give',prop='tray',face='sad')}),
  dict(say=(NR,'{-4,-4}อาหารเขาก็มีคนชอบมากมาย | {-6,-6}แต่ผมคงติดรสชาติอาหารบ้านเฮามากเกินไป',''), cam=('wide',), st={S_:dict(act='eat_sit',prop=None,face='sad'),MO:dict(act='eat_sit',prop='tray',face='laugh')}),
 ]),
 # ---------- 8 ผ่านไปหลายวัน (มอนทาจ)
 dict(id='S8 หลายวัน', bg='room', tod='predawn', cut=True, montage=[
     ('room','predawn',{S_:dict(x=900,act='sit_floor',face='tired',z=0.25)},('close',S_),'alarm'),
     ('van_in','morning',{S_:dict(x=1100,act='sit',face='sleepy',rich=U)},('close',S_),None),
     ('factory','morning',{S_:dict(x=1100,act='crouch_show',face='tired',facing=1,rich=U)},('med',S_),None),
     ('canteen','noon',{S_:dict(x=1100,act='eat_sit',prop='tray',face='nervous',facing=1,rich=U)},('close',S_),None),
     ('room','night',{S_:dict(x=900,act='sit_floor',face='sad',z=0.25)},('wide',),None)], mt=1.5,
  st={S_:dict(x=900,act='sit_floor',face='tired',z=0.25)}, beats=[
  dict(say=(NR,'{-2,-4}คนอื่นตั้งหน้าตั้งตารอพักเที่ยง | {-6,-6}แต่ผมกลับไม่อยากให้ถึงเวลากินข้าวเลย',''), cap='หลายวันผ่านไป', music='soft'),
 ]),
 # ---------- 9 ทำงานไป คิดถึงอาหารไทยไป
 dict(id='S9 คิดถึง', bg='factory', tod='late_morning', cut=True, st={S_:dict(x=1100,act='crouch_show',face='awe',facing=0,rich=U),LE:dict(x=2600,face='neutral',facing=-1)}, beats=[
  dict(dur=2.0, cam=('close',S_), over='thaifood', music='awe'),
  dict(dur=1.4, cam=('close',S_), fx='growl', st={S_:dict(face='nervous')}),
  dict(say=(S_,'{-10,-2}โอ๊ย... | {-4,2}คิดฮอดน้ำพริกแม่เด้!',''), cam=('ecu',S_), st={S_:dict(face='holdtears')}, music='tender'),
  dict(dur=1.4, cam=('wide',), st={LE:dict(to=1750,face='puzzled')}),
  dict(say=(LE,'괜찮아요?',''), sub='괜찮아요?|(ไหวไหม?)', cam=('two',S_,LE), st={LE:dict(face='soft')}),
  dict(dur=1.6, cam=('close',S_), st={S_:dict(act='bow',face='happy')}, pop='ไหวครับ!'),
  dict(dur=1.4, cam=('med',S_), st={S_:dict(act='crouch_show',face='stern')}, music='work'),
 ]),
 # ---------- 10 โทรหาแม่ (แบ่งจอ)
 dict(id='S10 โทรหาแม่', bg='room', tod='night', split=[('room','night',['sua'],'sua','เกาหลี'),('home_fan','golden',['mbua'],'mbua','บ้านที่อีสาน')],
  st={S_:dict(x=1200,act='phone',prop='phone',face='tired',facing=0),MB:dict(x=1200,act='eat_sit',prop='rice',face='happy',facing=0)}, beats=[
  dict(say=(MB,'{-6,0}กินข้าวกินปลาแซ่บอยู่บ้อลูก?',''), music='soft'),
  dict(say=(S_,'{-8,-4}บ่เลยแม่ | {-10,-4}ลูกอยากกินน้ำพริกบ้านเฮาหลาย',''), st={S_:dict(face='holdtears')}),
  dict(dur=1.6, st={MB:dict(face='sad')}),
  dict(say=(MB,'{-8,-2}จั่งซั่นเดี๋ยวแม่ส่งไปให้เด้อ | {-10,-4}อดใจถ่าจักหน่อย',''), st={MB:dict(face='soft')}),
  dict(dur=1.6, st={S_:dict(face='laugh')}, music='light'),
 ]),
 # ---------- 11 ความรักที่แม่ใส่ลงในกล่อง
 dict(id='S11 แม่จัดกล่อง', bg='home_fan', tod='golden', cut=True, box=(1350,'open_np',60), st={MB:dict(x=750,act='offer_floor',prop='jar',face='soft',facing=1,z=0.1)}, beats=[
  dict(dur=2.2, cam=('at',1300,1950,1050), music='tender'),
  dict(say=(MB,'{-10,-4}อยู่ไกลบ้าน | เฮ็ดงานกะเหนื่อย | {-12,-6}ขอให้ลูกแม่ได้กินข้าวแซ่บ ๆ กะพอแล้ว',''), cam=('close',MB), box=(1350,'open_np',60)),
  dict(dur=2.0, cam=('close',MB), box=(1350,'open_np',60), st={MB:dict(act='write_floor',prop='note',face='soft')}),
 ]),
 # ---------- 12 ส่งของ
 dict(id='S12 จุดรับพัสดุ', bg='parcel_shop', tod='morning', cut=True, box=(1750,'brand',60), st={MB:dict(x=500,face='soft',facing=1),ST:dict(x=1150,face='happy',facing=-1)}, beats=[
  dict(dur=1.8, cam=('wide',), music='light'),
  dict(say=(MB,'{-8,-2}ฝากส่งไปให้ลูกที่เกาหลีแนเด้อจ้า | {-10,-4}มันกินข้าวบ่ค่อยได้',''), cam=('two',MB,ST)),
  dict(say=(ST,'{2,4}ได้เลยค่ะคุณแม่',''), cam=('close',ST)),
  dict(dur=2.4, cam=('at',1600,1950,1100), box=(1750,'label',60), cap='ตรวจของ · ชั่งน้ำหนัก · แพ็ก · ติดใบส่ง', st={ST:dict(act='point',facing=1)}),
 ]),
 # ---------- 13 รอน้ำพริก
 dict(id='S13 รอ', bg='room', tod='predawn', cut=True, montage=[
     ('room','predawn',{S_:dict(x=1100,act='phone',prop='phone',face='awe')},('close',S_),None),
     ('factory','morning',{S_:dict(x=1100,act='phone',prop='phone',face='nervous',rich=U)},('close',S_),None),
     ('van_in','sunset',{S_:dict(x=1100,act='phone_sit',prop='phone',face='awe',rich=U)},('close',S_),None)], mt=1.4,
  st={S_:dict(x=1100,act='phone',prop='phone',face='awe')}, beats=[
  dict(dur=4.2, keep=True, music='hope'),
 ]),
 dict(id='S13b แซว', bg='canteen', tod='noon', cut=True, st={S_:dict(x=900,act='phone',prop='phone',face='awe',facing=1,rich=U),MO:dict(x=1550,act='eat_sit',prop='tray',face='smug',facing=-1,rich=U)}, beats=[
  dict(say=(MO,'{2,-2}มึงรอข้อความจากสาวติ?',''), cam=('close',MO)),
  dict(say=(S_,'{10,8}สาวอีหยัง! | {8,8}กูรอน้ำพริกแม่!',''), cam=('two',S_,MO), st={S_:dict(face='angry')}, pop='น้ำพริก!!'),
 ]),
 # ---------- 14 ข่าวดี
 dict(id='S14 ข่าวดี', bg='ind_road', tod='sunset', cut=True, van=None, st={S_:dict(x=1000,act='hold_small',prop='phone',face='neutral',facing=1,rich=U),MO:dict(x=1650,face='neutral',facing=-1,rich=U)}, beats=[
  dict(dur=1.6, cam=('close',S_), cap='เลิกงาน', music='light'),
  dict(dur=1.8, cam=('close',S_), notif='พัสดุของคุณมาถึงแล้ว', fx='ding', st={S_:dict(face='shock')}),
  dict(say=(S_,'{12,12}ฮอดแล้วโว้ย! | {14,14}น้ำพริกกูฮอดแล้ว!',''), cam=('med',S_), st={S_:dict(act='pick_high',face='laugh')}, snap=True, pop='ฮอดแล้ว!'),
  dict(say=(MO,'{2,-2}เงินเดือนออก | {6,2}มึงยังบ่ดีใจปานนี้เลย!',''), cam=('two',S_,MO), st={MO:dict(face='smug')}),
 ]),
 # ---------- 15 เปิดกล่องสมบัติ
 dict(id='S15 เปิดกล่อง', bg='room', tod='night', cut=True, box=(1250,'brand',60), st={S_:dict(x=650,act='sit_floor',face='awe',facing=1,z=0.2),MO:dict(x=1900,act='sit_floor',face='happy',facing=-1,z=0.0)}, beats=[
  dict(dur=1.6, cam=('wide',), music='tender'),
  dict(dur=2.0, cam=('at',1250,1950,1000), box=(1250,'open_np',60), fx='treasure', st={S_:dict(act='offer_floor',face='awe')}, pop='สมบัติ!', music='awe'),
  dict(say=(S_,'{-2,8}โอ๊ยแม่! | {4,10}ลูกสิได้กินข้าวแซ่บแล้ว!',''), cam=('close',S_), box=(1250,'open_np',60), st={S_:dict(act='pick_high',prop='jar',face='holdtears')}),
  dict(say=(MO,'{4,0}กอดปานแฟนมึงเลยเนาะ!',''), cam=('close',MO), box=(1250,'open_np',60), st={MO:dict(face='smug')}, music='light'),
 ]),
 # ---------- 16 ข้าวคลุกน้ำพริกมื้อแรก
 dict(id='S16 มื้อแรก', bg='canteen', tod='noon', cut=True, st={S_:dict(x=1100,act='eat_sit',prop='jar',face='happy',facing=1,rich=U)}, beats=[
  dict(dur=1.6, cam=('close',S_), cap='วันต่อมา', music='tender'),
  dict(dur=3.6, cam=('insert',S_), over='mixrice', keep=True),
  dict(dur=2.0, cam=('ecu',S_), st={S_:dict(prop='spoon',face='holdtears')}),
 ]),
 dict(id='S16b ความทรงจำ', bg='home_table', tod='noon', cut=True, st={S_:dict(x=1450,act='eat_sit',prop='rice',face='laugh',facing=-1),MB:dict(x=850,act='eat_sit',prop='rice',face='soft',facing=1)}, beats=[
  dict(dur=2.6, cam=('two',MB,S_), fx='memory', keep=True),
 ]),
 dict(id='S16c', bg='canteen', tod='noon', cut=True, st={S_:dict(x=1000,act='eat_sit',prop='spoon',face='laugh',facing=1,rich=U)}, beats=[
  dict(say=(S_,'{6,8}โอ๊ย! แซ่บคัก! | {8,10}ข้าวเปล่ากะแซ่บได้ว่ะ!',''), cam=('close',S_), music='light'),
  dict(dur=1.6, cam=('track',S_), st={S_:dict(act='walk',prop='tray',to=1900,face='laugh')}, pop='เติมข้าว!'),
 ]),
 # ---------- 17 หัวหน้าลีขอลองชิม
 dict(id='S17 ลองชิม', bg='canteen', tod='noon', cut=True, st={S_:dict(x=850,act='eat_sit',prop='jar',face='happy',facing=1,rich=U),LE:dict(x=2500,face='puzzled',facing=-1)}, beats=[
  dict(dur=1.6, cam=('wide',), st={LE:dict(to=1550)}),
  dict(say=(S_,'{4,4}เผ็ดเด้อครับหัวหน้า!',''), cam=('two',S_,LE), st={S_:dict(act='give',prop='jar',face='nervous')}),
  dict(dur=1.6, cam=('close',LE), st={LE:dict(act='eat_sit',prop='spoon',face='neutral')}),
  dict(dur=1.4, cam=('ecu',LE), st={LE:dict(act='eat_sit',prop='spoon',face='shock')}, fx='heat', snap=True, pop='เผ็ด!!'),
  dict(dur=1.4, cam=('close',LE), st={LE:dict(act='drink',prop='cup',face='nervous')}),
  dict(say=(LE,'맛있어요!',''), sub='맛있어요!|(อร่อยครับ!)', cam=('close',LE), st={LE:dict(act='point',prop=None,face='laugh')}),
  dict(dur=1.8, cam=('two',S_,LE), st={S_:dict(act='laugh',prop=None,face='laugh'),LE:dict(act='laugh',face='laugh')}, pop='ฮ่า ๆ ๆ'),
 ]),
 # ---------- 18 น้ำพริกเกือบหมดกระปุก
 dict(id='S18 เกือบหมด', bg='canteen', tod='noon', cut=True, st={MO:dict(x=1400,act='eat_sit',prop='jar',face='laugh',facing=-1,rich=U),S_:dict(x=500,act='walk',prop='tray',face='happy',facing=1,rich=U),OY:dict(x=2000,act='eat_sit',prop='rice',face='neutral',facing=-1,rich=U)}, beats=[
  dict(dur=1.6, cam=('close',MO), st={S_:dict(to=850)}),
  dict(dur=1.4, cam=('ecu',S_), st={S_:dict(act='stand',face='shock')}, fx='record', snap=True, pop='เกือบหมดกระปุก!?', music='stop'),
  dict(say=(S_,'{10,8}บักหมู! | มึงกินอาหารเกาหลีได้อยู่แล้ว | {12,10}มากินน้ำพริกกูเฮ็ดหยัง!',''), cam=('two',S_,MO), st={S_:dict(act='point',prop=None,face='angry')}, music='light'),
  dict(say=(MO,'{4,0}กะน้ำพริกแม่มึง | {8,4}มันแซ่บ!',''), cam=('close',MO), st={MO:dict(face='laugh')}),
  dict(say=(S_,'{6,6}อันนี้ | {10,8}เสบียงชีวิตกูเด้อ!',''), cam=('close',S_), st={S_:dict(act='pick_high',prop='jar',face='proud'),MO:dict(prop='spoon')}),
  dict(dur=1.8, cam=('wide',), st={S_:dict(act='laugh',face='laugh'),MO:dict(act='laugh_sit',face='laugh'),OY:dict(act='laugh_sit',face='laugh')}, pop='ฮ่า ๆ ๆ'),
 ]),
 # ---------- 19 รสชาติของความคิดถึง
 dict(id='S19 วิดีโอคอล', bg='room', tod='night', split=[('room','night',['sua'],'sua','เกาหลี'),('home_fan','golden',['mbua'],'mbua','บ้านที่อีสาน')],
  st={S_:dict(x=1200,act='eat_sit',prop='rice',face='happy',facing=0),MB:dict(x=1200,act='phone',prop='phone',face='soft',facing=0)}, beats=[
  dict(say=(MB,'{-6,0}บัดนี้กินข้าวแซ่บแล้วบ้อลูก?',''), music='tender'),
  dict(say=(S_,'{4,4}แซ่บหลายแม่ | {8,6}ลูกกินข้าวเบิดสองจานเลย!',''), st={S_:dict(face='laugh')}),
  dict(dur=1.8, st={MB:dict(face='laugh')}),
 ]),
 dict(id='S19b สลับภาพ', bg='room', tod='night', cut=True, montage=[
     ('home_fan','golden',{MB:dict(x=1200,act='eat_sit',prop='rice',face='soft',facing=0)},('close',MB),None),
     ('room','night',{S_:dict(x=1200,act='eat_floor',prop='rice',face='soft',facing=0,z=0.2)},('close',S_),None)], mt=2.6,
  st={S_:dict(x=1200,act='eat_floor',prop='rice',face='soft',facing=0,z=0.2),MB:dict(x=1200,act='eat_sit',prop='rice',face='soft')}, beats=[
  dict(say=(NR,'{-6,-4}ตอนอยู่เมืองไทย | ผมเคยคิดว่าน้ำพริกกับข้าวเปล่า | เป็นอาหารธรรมดา | แต่พอมาอยู่ไกลบ้าน | ผมถึงรู้ว่าอาหารธรรมดาของแม่ | {-8,-6}มีค่ากับผมมากแค่ไหน',''), music='tender'),
 ]),
 dict(id='S19c ภาพปิด', bg='room', tod='night', cut=True, st={S_:dict(x=-600,vis=False)}, beats=[
  dict(dur=3.0, cam=('wide',), over='stilllife', keep=True),
  dict(dur=8.0, endcard2=True, keep=True, music='tender'),
 ]),
]
VOICES={'sua':('th-TH-NiwatNeural',4,2),'nar':('th-TH-NiwatNeural',-2,-4),'moo':('th-TH-NiwatNeural',-4,-18),'oy':('th-TH-PremwadeeNeural',-2,-12),
        'mbua':('th-TH-PremwadeeNeural',-10,-24),'lee':('ko-KR-InJoonNeural',-6,-8),'staff':('th-TH-PremwadeeNeural',4,8)}
EQ={'sua':'highpass=f=80','nar':'highpass=f=80,equalizer=f=200:t=q:w=1:g=2','moo':'highpass=f=70,equalizer=f=180:t=q:w=1:g=2','oy':'highpass=f=100',
    'mbua':'highpass=f=110,lowpass=f=7500,equalizer=f=900:t=q:w=1:g=2','lee':'highpass=f=70','staff':'highpass=f=120'}
