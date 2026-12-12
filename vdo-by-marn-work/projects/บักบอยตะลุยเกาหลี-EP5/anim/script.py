# บักบอย ตะลุยเกาหลี EP.5 — เกาหลีร้อนกว่าที่คิด! · 2D แนวตั้ง 9:16 · สไตล์หลัก · ไม่มีป้าย AI บนจอ (เจ้าของสั่ง)
B,TM,N,K,M,NR='boy','tum','noi','boss','mom','nar'
NAMES={'boy':'บอย','tum':'ตั้ม','noi':'พี่หน่อย','boss':'เถ้าแก่คิม','mom':'แม่','nar':'บอย'}
NCOL={'boy':(238,126,40),'tum':(70,140,84),'noi':(150,90,160),'boss':(36,64,130),'mom':(200,110,120),'nar':(238,126,40)}
TEMPO=1.06; PIECE_GAP=0.1; HOLD_K=0.4; SILENT_K=0.75; SILENT_MIN=0.8
SCENES=[
 # ---------- 1 นี่สวนผักหรือเตาอบ!
 dict(id='S1 ร้อน', bg='pepper_gh', tod='noon', st={B:dict(x=1200,act='stand',face='tired',facing=0,rich='wet')}, beats=[
  dict(dur=1.5, cam=('close',B), fx='heat', music='tense'),
 ]),
 dict(id='S1b เตาอบ', bg='oven', tod='noon', cut=True, st={B:dict(x=1200,act='pick_high',face='shock',facing=0,spin=True,rich='wet')}, beats=[
  dict(say=(B,'{12,14}กูหนีอากาศร้อนจากเมืองไทย | {14,18}มาเป็นไก่อบอยู่เกาหลีติ!',''), cam=('med',B), fx='heat', snap=True, pop='ไก่อบ!'),
 ]),
 dict(id='S1c', bg='pepper_gh', tod='noon', cut=True, st={B:dict(x=1200,act='stand',face='tired',facing=0,rich='wet')}, beats=[
  dict(say=(NR,'{-2,-4}ก่อนมาเกาหลี | ผมเคยคิดว่าประเทศนี้หนาวตลอดปี | {6,0}แต่ผมคิดผิดอย่างแรง!',''), cam=('ecu',B), fx='heat'),
  dict(dur=1.5, card='ย้อนกลับไปก่อนมาเกาหลี', music='stop'),
 ]),
 # ---------- 2 ความฝันก่อนมาเกาหลี
 dict(id='S2 บ้านไทย', bg='home_fan', tod='noon', st={B:dict(x=1550,act='sit_floor',prop='phone',face='tired',facing=1,z=0.2),M:dict(x=700,act='sit_floor',face='soft',facing=1,z=0.0)}, beats=[
  dict(dur=1.2, cam=('close',B), fx='heat', music='light'),
  dict(dur=1.4, cam=('close',B), over='snowphone', st={B:dict(face='awe')}),
 ]),
 dict(id='S2b ฝันหิมะ', bg='snowland', tod='noon', cut=True, st={B:dict(x=700,act='walk',face='laugh',facing=1,rich='coat')}, beats=[
  dict(say=(B,'{6,6}อีกหน่อยกูสิไปอยู่เกาหลี | อากาศเย็นสบาย | {8,8}บ่ต้องมานั่งตากพัดลมแล้ว!',''), cam=('track',B), st={B:dict(to=1700)}, fx='snow', music='awe'),
 ]),
 dict(id='S2c แม่เตือน', bg='home_fan', tod='noon', cut=True, st={B:dict(x=1550,act='sit_floor',prop='phone',face='proud',facing=-1,z=0.2),M:dict(x=700,act='sit_floor',face='flat',facing=1,z=0.0)}, beats=[
  dict(say=(M,'{-8,-2}ประเทศเขากะมีหน้าฮ้อนคือกันเด้อลูก',''), cam=('close',M), music='light'),
  dict(dur=1.2, cam=('close',B), st={B:dict(face='smug')}, pop='ชิล ๆ'),
 ]),
 # ---------- 3 ตื่นนอนตอนตีสี่
 dict(id='S3 ตีสี่', bg='room', tod='predawn', cut=True, st={B:dict(x=900,act='lie',face='sleepy',z=0.25),TM:dict(x=1700,act='sit_floor',prop='bottle',face='neutral',facing=-1,z=-0.1)}, beats=[
  dict(dur=1.2, cam=('wide',), cap='04:00 น.', fx='alarm'),
  dict(say=(B,'{6,6}โอ้โห! | อากาศดีคัก | {8,8}มื้อนี้คือสิทำงานสบาย!',''), cam=('close',B), st={B:dict(act='pick_high',face='happy')}, music='light'),
  dict(dur=1.2, cam=('close',TM), st={TM:dict(act='hold_small',prop='towel')}, pop='น้ำเต็มกระเป๋า!'),
  dict(say=(B,'{4,4}มึงสิเอาน้ำไปกิน | {8,6}หรือสิเอาไปขายวะ?',''), cam=('two',B,TM), st={B:dict(act='point',face='puzzled')}),
  dict(say=(TM,'{-6,-6}เดี๋ยวมึงกะฮู้!',''), cam=('ecu',TM), st={TM:dict(face='smug')}),
 ]),
 # ---------- 4 รถรับส่ง
 dict(id='S4 รถ', bg='van_out', tod='dawn', st={}, beats=[
  dict(dur=1.7, cam=('wide',), fx='van', music='hope'),
 ]),
 dict(id='S4b ในรถ', bg='van_in', tod='dawn', cut=True, st={N:dict(x=500,act='sit',face='neutral'),B:dict(x=1100,act='sit',face='happy'),TM:dict(x=1700,act='sit',face='sleepy',facing=-1)}, beats=[
  dict(say=(NR,'{-2,-2}ตอนเช้าอากาศดีมาก | {0,-4}จนผมคิดว่าวันนี้คงเป็นวันที่สบายที่สุด',''), cam=('close',B), fx='van'),
  dict(say=(N,'{-2,-6}เตรียมน้ำมาแล้วบ้อบอย | {0,-6}มื้อนี้แดดสิแรงเด้อ',''), cam=('two',N,B), st={N:dict(facing=1)}),
  dict(say=(B,'{8,6}สบายมากพี่ | {10,8}ผมคนอีสาน!',''), cam=('close',B), st={B:dict(act='pat_chest',face='proud')}),
 ]),
 # ---------- 5 เปิดประตูสู่อีกโลกหนึ่ง
 dict(id='S5 ประตู', bg='pepper_gh', tod='late_morning', cut=True, st={B:dict(x=1000,face='proud',facing=1),TM:dict(x=500,face='smug',facing=1),N:dict(x=250,face='neutral',facing=1,z=-0.3)}, beats=[
  dict(dur=1.0, cam=('wide',), music='stop'),
  dict(dur=1.4, cam=('close',B), st={B:dict(face='shock',act='shake')}, fx='heatblast', snap=True, pop='ฟู่ววว!'),
  dict(say=(B,'{12,14}ป๊าดดด! | {10,12}เถ้าแก่เปิดฮีตเตอร์ไว้บ้อ!',''), cam=('ecu',B), st={B:dict(face='shock',rich='wet')}, fx='heat'),
  dict(say=(TM,'{6,0}ฮีตเตอร์อีหยัง | {8,2}นี่แหละหน้าฮ้อน!',''), cam=('two',B,TM), st={TM:dict(face='laugh',act='point')}, fx='heat', music='work'),
 ]),
 # ---------- 6 ผักงาม แต่คนเริ่มเหี่ยว
 dict(id='S6 ผักงาม', bg='pepper_gh', tod='noon', cut=True, st={B:dict(x=1100,act='crouch_pick',face='tired',facing=1,rich='wet'),TM:dict(x=1800,face='laugh',facing=-1)}, beats=[
  dict(dur=1.4, cam=('pan',400,2000), st={B:dict(vis=False),TM:dict(vis=False)}),
  dict(say=(NR,'{-2,-2}ผักที่เกาหลียิ่งเบิ่งยิ่งงาม | {-4,-6}แต่คนเก็บผักอย่างผม | เริ่มเหี่ยวลงทุกนาที',''), cam=('close',B), st={B:dict(vis=True),TM:dict(vis=True)}, fx='heat'),
  dict(say=(B,'{4,4}ผักยังสดอยู่เลย | {10,10}แต่กูคือสิสุกแล้ว!',''), cam=('close',B), st={B:dict(act='hold_small',prop='pepper',face='holdtears')}, fx='heat'),
  dict(dur=1.1, cam=('close',TM), st={TM:dict(act='laugh')}, pop='ฮ่า ๆ ๆ'),
 ]),
 # ---------- 7 เหงื่อไหลเหมือนเปิดก๊อกน้ำ
 dict(id='S7 เหงื่อ', bg='pepper_gh', tod='noon', cut=True, st={B:dict(x=1200,act='crouch_pick',face='tired',facing=0,rich='wet')}, beats=[
  dict(dur=1.5, cam=('close',B), fx='sweatfall', pop='ก๊อกแตก!'),
 ]),
 dict(id='S7b พุง', bg='pepper_gh', tod='noon', cut=True, st={B:dict(x=900,act='stand',face='tired',facing=1,rich='wet'),TM:dict(x=1550,act='drink',prop='bottle',face='happy',facing=-1)}, beats=[
  dict(say=(B,'{8,8}ตั้ม! | {6,6}กูคือสิผอมลงหลายโลแล้วมื้อนี้!',''), cam=('two',B,TM)),
  dict(say=(TM,'{2,-2}น้ำหนักลงเพราะเสียเหงื่อ | {4,-2}บ่แม่นไขมันเด้อ!',''), cam=('close',TM), st={TM:dict(act='point',prop=None,face='smug')}),
  dict(say=(B,'{-4,-2}แล้วของมึง | {6,4}เป็นหยังยังอยู่ครบ?',''), cam=('close',B), st={B:dict(act='point',face='smug')}),
  dict(dur=1.2, cam=('close',TM), st={TM:dict(act='clutch',face='nervous')}, pop='ปิดพุง!', snap=True),
 ]),
 # ---------- 8 ตามหาลมเย็น
 dict(id='S8 ลมเย็น', bg='pepper_gh', tod='noon', cut=True, st={B:dict(x=400,act='carry',prop='basket',face='tired',facing=1,rich='wet')}, beats=[
  dict(dur=1.2, cam=('track',B), st={B:dict(to=1200)}),
  dict(dur=1.3, cam=('close',B), st={B:dict(act='stand',prop=None,face='laugh')}, fx='heaven', music='awe'),
 ]),
 dict(id='S8b หิมะ', bg='snowland', tod='noon', cut=True, st={B:dict(x=1200,act='lie',face='laugh',z=0.2)}, beats=[
  dict(dur=1.6, cam=('wide',), fx='snow', pop='สวรรค์...'),
 ]),
 dict(id='S8c ตื่นจากฝัน', bg='pepper_gh', tod='noon', cut=True, st={B:dict(x=1200,act='stand',face='laugh',facing=0,rich='wet'),N:dict(x=1900,act='point',face='stern',facing=-1)}, beats=[
  dict(say=(N,'{8,0}บอย! | {6,-2}มาช่วยยกตะกร้าก่อน!',''), cam=('two',B,N), fx='record', music='stop', snap=True),
  dict(say=(B,'{-4,4}ขออยู่ตรงนี้อีกจักหน่อย | {0,6}ได้บ่พี่!',''), cam=('close',B), st={B:dict(face='holdtears')}, music='light'),
 ]),
 # ---------- 9 พักดื่มน้ำ
 dict(id='S9 พักน้ำ', bg='lunch', tod='noon', cut=True, st={K:dict(x=2000,face='soft',facing=-1),N:dict(x=500,act='eat_sit',prop='bottle',face='neutral',facing=1),B:dict(x=1050,act='eat_sit',prop='bottle',face='tired',facing=1,rich='wet'),TM:dict(x=1600,act='eat_sit',face='happy',facing=-1)}, beats=[
  dict(dur=1.4, cam=('wide',), cap='พักในที่ร่ม', st={K:dict(act='point')}),
  dict(dur=1.2, cam=('insert',B), st={B:dict(act='hold_small',face='nervous')}, pop='น้ำจะหมด!'),
  dict(say=(TM,'{-4,-6}ตอนเซ้าไผถามว่า | {6,-2}กูเอาน้ำมาขาย?',''), cam=('two',B,TM), st={TM:dict(act='give',prop='bottle',face='smug')}),
  dict(say=(B,'{6,6}ขอบใจหลาย ๆ เด้อเพื่อน | {10,10}มื้อนี้มึงหล่อที่สุดแล้ว!',''), cam=('close',B), st={B:dict(act='hold_small',prop='bottle',face='laugh'),TM:dict(act='eat_sit',prop=None)}),
  dict(dur=1.2, cam=('close',TM), st={TM:dict(act='pat_chest',face='proud')}, pop='หล่อสุด!'),
 ]),
 # ---------- 10 พักกินข้าวกลางวัน
 dict(id='S10 กินข้าว', bg='lunch', tod='noon', cut=True, st={N:dict(x=550,act='eat_sit',prop='rice',face='neutral',facing=1),B:dict(x=1150,act='eat_sit',prop='lunchbox',face='happy',facing=-1),TM:dict(x=1750,act='eat_sit',prop='melon',face='happy',facing=-1)}, beats=[
  dict(dur=1.2, cam=('wide',), cap='พักเที่ยง', music='light'),
  dict(dur=1.3, cam=('close',TM), st={TM:dict(act='give',prop='melon')}, pop='แตงโมเย็น ๆ!'),
  dict(dur=1.2, cam=('ecu',B), st={B:dict(act='eat_sit',prop='melon',face='laugh')}, fx='snow', music='awe'),
  dict(say=(B,'{-6,4}โอ๊ย! | {6,8}คือได้เกิดใหม่เลยวะ!',''), cam=('close',B), st={B:dict(face='laugh',prop='melon')}, fx='snow'),
  dict(say=(N,'{-4,-6}กินแล้วกะพักให้หายเมื่อยก่อนเด้อ',''), cam=('close',N), music='light'),
 ]),
 # ---------- 11 กลับเข้าทำงาน
 dict(id='S11 ทำงาน', bg='pepper_gh', tod='afternoon', cut=True, montage=[
     ('pepper_gh','afternoon',{B:dict(x=1100,act='crouch_pick',prop='pepper',face='tired',facing=1)},('close',B),None),
     ('pepper_gh','afternoon',{TM:dict(x=1100,act='carry',prop='basket',face='tired',facing=1)},('med',TM),None),
     ('lunch','afternoon',{N:dict(x=1100,act='crouch_show',prop='pepper',face='neutral',facing=1)},('close',N),None),
     ('pepper_gh','afternoon',{B:dict(x=1100,act='carry',prop='crate',face='tired',facing=1)},('med',B),'heat')], mt=1.2,
  st={B:dict(x=1100,act='crouch_pick',face='tired',facing=1),TM:dict(x=1100,act='carry',face='tired'),N:dict(x=1100,face='neutral')}, beats=[
  dict(say=(NR,'{-4,-4}ชีวิตแรงงานต่างแดน | บางวันก็สบาย | {-8,-8}บางวันก็เหนื่อยจนอยากกลับบ้าน',''), music='soft'),
 ]),
 dict(id='S11b แม่', bg='pepper_gh', tod='afternoon', cut=True, st={B:dict(x=1200,act='hold_small',prop='phone',face='soft',facing=0,rich='wet')}, beats=[
  dict(dur=1.3, cam=('close',B), over='momphoto'),
  dict(say=(B,'{-14,-6}สู้เอาวะ | {-10,-4}เพื่อแม่!',''), cam=('ecu',B), st={B:dict(face='stern',prop=None,act='stand')}, music='hope'),
 ]),
 # ---------- 12 บอยเริ่มไม่ไหว
 dict(id='S12 มึน', bg='pepper_gh', tod='afternoon', cut=True, st={B:dict(x=1100,act='carry',prop='basket',face='tired',facing=1,rich='wet'),N:dict(x=2300,face='neutral',facing=-1)}, beats=[
  dict(dur=1.8, cam=('close',B), fx='dizzy', st={B:dict(face='sleepy')}, music='stop'),
  dict(dur=1.2, cam=('close',B), st={B:dict(act='sit_ground',prop=None,face='tired')}, fx='dizzy'),
  dict(say=(N,'{8,0}บอย! | เป็นหยัง | {6,-2}หน้ามึงคือซีดแท้?',''), cam=('two',B,N), st={N:dict(to=1650,face='nervous')}, music='tense'),
  dict(say=(B,'{-16,-6}ผมมึนหัวพี่ | {-18,-8}คือสิไปต่อบ่ไหวแล้ว',''), cam=('close',B)),
  dict(say=(N,'{8,0}หยุดงานก่อน! | {6,-2}อย่าฝืน!',''), cam=('close',N), st={N:dict(act='crouch',face='stern')}),
 ]),
 # ---------- 13 เพื่อนร่วมงานช่วยเหลือ
 dict(id='S13 ช่วย', bg='lunch', tod='afternoon', cut=True, st={B:dict(x=1100,act='sit',face='tired',facing=1),N:dict(x=600,act='stand',face='nervous',facing=1),TM:dict(x=1650,act='stand',prop='towel',face='nervous',facing=-1),K:dict(x=2100,face='nervous',facing=-1)}, beats=[
  dict(dur=1.6, cam=('wide',), cap='พักในที่เย็น', st={K:dict(to=1950,act='point')}, music='soft'),
  dict(say=(TM,'{-4,-4}เงินหาใหม่ได้เด้อ | {-6,-8}แต่ถ้าร่างกายพัง | มันบ่คุ้ม!',''), cam=('two',B,TM), st={TM:dict(act='give',prop='towel',face='soft')}),
  dict(say=(NR,'{-6,-6}วันนั้นผมได้รู้ว่า | ต่อให้อยากหาเงินมากแค่ไหน | {-8,-8}สุขภาพก็สำคัญกว่า',''), cam=('close',B), st={B:dict(act='hold_small',prop='towel',face='soft'),TM:dict(act='stand',prop=None)}),
  dict(dur=1.2, cam=('two',B,TM), st={B:dict(act='bow',face='soft')}),
 ]),
 # ---------- 14 เลิกงานและรับเงิน
 dict(id='S14 ค่าจ้าง', bg='yard', tod='sunset', cut=True, st={B:dict(x=850,facing=1,face='soft'),TM:dict(x=400,facing=1,face='happy'),K:dict(x=1600,facing=-1,face='soft',prop='envelope')}, beats=[
  dict(dur=1.1, cam=('wide',), cap='เลิกงาน', music='hope'),
  dict(say=(NR,'{-6,-4}เงินทุกวอนที่ผมหาได้ | มีทั้งเหงื่อ ความเหนื่อย | {-8,-6}และความอดทนอยู่ในนั้น',''), cam=('two',B,K), st={K:dict(act='give'),B:dict(act='receive',prop='cash',face='soft')}),
  dict(say=(TM,'{4,2}มื้อนี้ได้เงินแล้ว | {8,6}ไปซื้อไอศกรีมกันบ่?',''), cam=('two',TM,B), st={TM:dict(act='point',face='laugh'),B:dict(facing=-1,act='hold_small')}, music='light'),
  dict(say=(B,'{10,10}ซื้อให้กูสองแท่งเลย!',''), cam=('close',B), st={B:dict(face='laugh',act='point',prop=None)}, pop='สองแท่ง!'),
 ]),
 # ---------- 15 ร้านสะดวกซื้อ
 dict(id='S15 ร้าน', bg='store', tod='night', cut=True, st={B:dict(x=1100,act='pick_high',face='laugh',facing=0),TM:dict(x=1750,face='flat',facing=-1)}, beats=[
  dict(dur=1.6, cam=('close',B), fx='heaven', cap='ร้านสะดวกซื้อ', music='awe'),
  dict(say=(TM,'{2,-2}มึงสิซื้อของ | {6,2}หรือสิย้ายมาอยู่ในร้าน?',''), cam=('two',B,TM), fx='heaven', music='light'),
  dict(say=(B,'{6,6}ถ้าเถ้าแก่มีงานในร้านนี้ | {10,10}กูสมัครทันที!',''), cam=('close',B), st={B:dict(act='point',face='proud')}),
  dict(dur=1.2, cam=('close',TM), st={TM:dict(act='hold_small',prop='icecream',face='flat',to=2200)}, pop='เฮ้อ...'),
 ]),
 # ---------- 16 โทรหาแม่ (แบ่งจอ)
 dict(id='S16 วิดีโอคอล', bg='room', tod='night', split=[('room','night',['boy'],'boy','เกาหลี'),('home_fan','golden',['mom'],'mom','บ้านที่อีสาน')],
  st={B:dict(x=1200,act='phone',prop='phone',face='tired',facing=0),M:dict(x=1200,act='phone',prop='phone',face='happy',facing=0)}, beats=[
  dict(say=(M,'{-6,0}อยู่เกาหลีอากาศเย็นสบายอยู่บ้อลูก?',''), music='light'),
  dict(dur=1.0, st={B:dict(face='flat')}),
  dict(say=(B,'{8,8}เย็นอีหยังแม่! | {10,10}ลูกเกือบเป็นไก่ย่างแล้วมื้อนี้!',''), st={B:dict(face='holdtears')}),
  dict(say=(M,'{-2,6}ฮ่า ๆ | {-6,0}แม่บอกแล้ว | {-4,2}เจ้ากะบ่เชื่อ!',''), st={M:dict(face='laugh'),B:dict(face='happy')}),
 ]),
 # ---------- 17 กล่องพัสดุช่วยชีวิต
 dict(id='S17 พัสดุ', bg='room', tod='night', cut=True, box=(1250,'brand',60), st={B:dict(x=650,act='sit_floor',face='awe',facing=1,z=0.2)}, beats=[
  dict(dur=1.3, cam=('wide',), cap='หลายวันต่อมา', music='tender'),
  dict(dur=1.3, cam=('at',1250,1950,1000), box=(1250,'open',60), st={B:dict(face='awe',act='offer_floor')}, pop='ของจากแม่!'),
  dict(dur=1.3, cam=('close',B), box=(1250,'open',60), st={B:dict(act='pick_high',prop='shirt',face='laugh')}),
  dict(say=(M,'{-10,-4}ฮ้อนหลายกะพักแนเด้อลูก | อย่าฝืนเฮ็ดงานจนล้ม | {-12,-6}แม่เป็นห่วง',''), cam=('close',B), box=(1250,'open',60), over='letter', st={B:dict(face='holdtears',act='read_floor',prop='note')}),
  dict(dur=1.3, cam=('ecu',B), box=(1250,'open',60), st={B:dict(face='holdtears',act='read_floor',prop='note')}),
 ]),
 # ---------- 18 เริ่มต้นวันใหม่
 dict(id='S18 วันใหม่', bg='room', tod='predawn', cut=True, montage=[
     ('room','predawn',{B:dict(x=1100,act='stand',prop='shirt',face='stern')},('med',B),'alarm'),
     ('room','predawn',{B:dict(x=1100,act='hold_small',prop='towel',face='stern')},('close',B),None),
     ('pepper_gh','morning',{B:dict(x=1100,act='crouch_pick',face='neutral',facing=1)},('med',B),None),
     ('pepper_gh','late_morning',{B:dict(x=1100,act='drink',prop='bottle',face='happy',facing=1)},('close',B),None),
     ('lunch','noon',{B:dict(x=1100,act='sit',prop='bottle',face='soft',facing=1)},('close',B),None)], mt=1.4,
  st={B:dict(x=1100,act='stand',face='stern')}, beats=[
  dict(say=(NR,'{-4,-4}ผมยังต้องทำงานเหมือนเดิม | แต่ตอนนี้ผมรู้แล้วว่า | การอดทน | {-6,-6}ไม่ได้หมายความว่าต้องฝืนร่างกายจนเป็นอันตราย',''), music='hope'),
 ]),
 dict(id='S18b ขายน้ำ', bg='pepper_gh', tod='morning', cut=True, st={B:dict(x=900,act='hold_small',prop='bottle',face='proud',facing=1),TM:dict(x=1550,face='smug',facing=-1)}, beats=[
  dict(say=(TM,'{2,-2}มื้อนี้ | {6,2}มึงสิเอาน้ำมาขายบ้อ?',''), cam=('two',B,TM), st={TM:dict(act='point')}, music='light'),
  dict(dur=1.3, cam=('close',B), st={B:dict(act='laugh',face='laugh')}, pop='ฮ่า ๆ ๆ'),
 ]),
 # ---------- 19 ฤดูหนาว
 dict(id='S19 หนาว', bg='winter_gh', tod='morning', cut=True, st={B:dict(x=1200,act='shiver',face='nervous',facing=0,rich='coat')}, beats=[
  dict(dur=1.4, cam=('wide',), cap='หลายเดือนต่อมา', fx='winter', music='soft'),
 ]),
 dict(id='S19b ตัวสั่น', bg='winter_road', tod='morning', cut=True, van=None, st={B:dict(x=1000,act='shiver',face='nervous',facing=1,rich='coat'),TM:dict(x=1650,face='neutral',facing=-1,rich='coat')}, beats=[
  dict(say=(B,'{10,14}โอ๊ยยย! | หนาวคัก! | {8,10}กูอยากได้หน้าฮ้อนคืนมาแล้ว!',''), cam=('close',B), fx='winter', snap=True, pop='หนาวคัก!'),
  dict(say=(TM,'{4,-2}ตกลงมึง | {10,4}สิเอาจั่งได๋กับชีวิต!',''), cam=('close',TM), fx='winter', st={TM:dict(face='shock',act='point')}),
  dict(say=(TM,'{4,0}ฮ่า ฮ่า ฮ่า ฮ่า',''), card='ฮ่า ๆ ๆ ๆ', music='stop'),
  dict(dur=7.0, endcard2=True, keep=True, music='hope'),
 ]),
]
VOICES={'boy':('th-TH-NiwatNeural',6,4),'nar':('th-TH-NiwatNeural',0,-4),'tum':('th-TH-NiwatNeural',-2,-16),'noi':('th-TH-PremwadeeNeural',-2,-12),
        'mom':('th-TH-PremwadeeNeural',-10,-24),'boss':('ko-KR-InJoonNeural',-8,-10)}
EQ={'boy':'highpass=f=80','nar':'highpass=f=80,equalizer=f=200:t=q:w=1:g=2','tum':'highpass=f=70,equalizer=f=180:t=q:w=1:g=2','noi':'highpass=f=100',
    'mom':'highpass=f=110,lowpass=f=7500,equalizer=f=900:t=q:w=1:g=2','boss':'highpass=f=70'}
