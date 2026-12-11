# บทถ่ายทำ "เงินวอนแลกน้ำตา" ตอนที่ 1 — ฉาก/ช็อต/บทพูด/อารมณ์
# say=(who,'ช่วงพูด | ช่วงต่อไป',ซับ) · ช่วงพูดขึ้นต้น {rate,pitch} = ปรับน้ำเสียงเฉพาะช่วง · '~0.8' = เงียบ 0.8 วิ
# cam: wide / med A / close A / ecu A / two A B / ots A B (ข้ามไหล่ A มอง B) / track A / insert A
# face: neutral tired happy soft laugh shock awe sad holdtears worry puzzled stern sleepy cry
E,F,T,K,BU,PH,W1,W2='ek','fon','tong','kim','bua','phum','w1','w2'
NAMES={'ek':'เอก','fon':'น้ำฝน','tong':'โต้ง','kim':'เถ้าแก่คิม','bua':'แม่บัว','phum':'น้องภูมิ','w1':'คนงาน','w2':'คนงาน'}
NCOL={'ek':(70,90,110),'fon':(190,95,120),'tong':(200,120,30),'kim':(27,38,79),'bua':(130,90,60),'phum':(40,130,170),'w1':(90,90,90),'w2':(90,90,90)}
H=dict(vis=False)
SCENES=[
 dict(id='S1 ฮุก โรงเรือน', bg='greenhouse', tod='afternoon', st={E:dict(x=1050,act='sit_ground',face='tired',facing=1,sweat=1),F:dict(x=2100,facing=-1,face='worry',prop='bottle')}, beats=[
  dict(dur=3.4, cam=('wide',), fx='breath', cap='บ่ายสองโมง · โรงเรือนพริก ชนบทเกาหลีใต้', music='tender'),
  dict(dur=2.6, cam=('close',E), fx='breath'),
  dict(say=(F,'พี่... | กินน้ำก่อน ๆ | หน้าซีดหมดแล้ว','พี่... กินน้ำก่อน ๆ หน้าซีดหมดแล้ว'), cam=('two',E,F), st={F:dict(to=1450)}),
  dict(say=(E,'{-14,-4}บ่เป็นหยัง... | {-10,-4}นั่งแป๊บเดียวก็หาย','บ่เป็นหยัง... นั่งแป๊บเดียวก็หาย'), cam=('close',E), st={F:dict(act='crouch',face='worry')}, fx='breath'),
  dict(dur=2.4, cam=('med',E), st={E:dict(act='drink',prop='bottle'),F:dict(prop='phone')}, fx='ring'),
  dict(say=(F,'ภูมิโทรมา','ภูมิโทรมา'), cam=('two',E,F), st={E:dict(act='sit_ground',prop=None,face='soft'),F:dict(act='crouch_show',face='soft')}, fx='ring'),
 ]),
 dict(id='S1b สายจากลูก', bg='home', tod='night', phone=True, cut=True, st={PH:dict(x=1200,face='happy',facing=0),BU:dict(x=1450,face='soft',facing=-1,z=-0.5)}, beats=[
  dict(say=(PH,'พ่อ! | พ่อเหงื่อออกเยอะจัง','พ่อ! พ่อเหงื่อออกเยอะจัง'), cam=('close',PH)),
 ]),
 dict(id='S1c ตอบลูก', bg='greenhouse', tod='afternoon', cut=True, st={E:dict(x=1050,act='phone',face='soft',facing=1,sweat=1,prop='phone'),F:dict(x=1450,act='crouch',face='soft',facing=-1)}, beats=[
  dict(say=(E,'{-6,-2}อากาศร้อนลูก... | ภูมิกินข้าวแล้วบ่','อากาศร้อนลูก... ภูมิกินข้าวแล้วบ่'), cam=('close',E)),
 ]),
 dict(id='S1d คำถาม', bg='home', tod='night', phone=True, cut=True, st={PH:dict(x=1200,face='sad',facing=0),BU:dict(x=1450,face='sad',facing=-1,z=-0.5)}, beats=[
  dict(say=(PH,'{-12,0}พ่อ... | ~0.5 | {-14,-2}เมื่อไหร่จะกลับบ้าน','พ่อ... เมื่อไหร่จะกลับบ้าน'), cam=('close',PH), music='stop'),
 ]),
 dict(id='S1e น้ำตาคลอ', bg='greenhouse', tod='afternoon', cut=True, st={E:dict(x=1050,act='phone',face='holdtears',facing=1,sweat=1,prop='phone'),F:dict(x=1450,act='crouch',face='sad',facing=-1)}, beats=[
  dict(dur=2.6, cam=('ecu',E)),
  dict(say=(E,'{-18,-6}อีกไม่ดน... | ~0.4 | {-22,-8}อีกไม่ดนดอกลูก','อีกไม่ดน... อีกไม่ดนดอกลูก'), cam=('close',E), music='tender'),
  dict(dur=2.8, card='เงินวอนแลกน้ำตา|ตอนที่ 1 · พ่อ เมื่อไหร่จะกลับบ้าน'),
  dict(dur=2.0, card='ย้อนกลับไปเช้าวันนั้น...|ตีสี่'),
 ]),
 dict(id='S2 ห้องเช่าตีสี่', bg='room', tod='predawn', st={E:dict(x=1150,act='lie',face='sleepy',z=0.3),F:dict(x=1200,act='lie',face='sleepy',z=-0.45)}, beats=[
  dict(dur=2.6, cam=('wide',), fx='alarm', cap='ตีสี่ · ห้องเช่าคนงาน', music='soft'),
  dict(dur=1.8, cam=('med',F), fx='alarm', st={F:dict(act='sit_floor',face='sleepy',vapor=1)}),
  dict(say=(F,'{-4,-2}พี่... ตีสี่แล้ว... | รถมาสี่โมงครึ่งนะ','พี่... ตีสี่แล้ว... รถมาสี่โมงครึ่งนะ'), cam=('close',F), st={F:dict(face='tired')}),
  dict(say=(E,'{-20,-6}อีกห้านาที...','อีกห้านาที...'), cam=('close',E)),
  dict(say=(F,'ห้านาทีของพี่ | เมื่อวานกลายเป็นยี่สิบนาที','ห้านาทีของพี่ เมื่อวานกลายเป็นยี่สิบนาที'), cam=('close',F), st={F:dict(face='soft')}),
  dict(say=(E,'{-6,-2}หนาวคักแท้... | เมืองไทยบ่เคยหนาวจั่งซี่','หนาวคักแท้... เมืองไทยบ่เคยหนาวจั่งซี่'), cam=('two',E,F), st={E:dict(act='shiver',face='sleepy',vapor=1)}),
  dict(say=(F,'กินกาแฟก่อน ร้อน ๆ... | แล้วใส่เสื้อสองชั้นด้วย','กินกาแฟก่อน ร้อน ๆ... แล้วใส่เสื้อสองชั้นด้วย'), cam=('ots',E,F), st={F:dict(act='hold_cup',prop='cup',face='soft')}),
  dict(say=(E,'{-10,-4}วันนี้สิตั้งใจเฮ็ดเด้อ... | ~0.4 | {-14,-4}ภูมิ','วันนี้สิตั้งใจเฮ็ดเด้อ... ภูมิ'), cam=('close',E), st={E:dict(act='hold_cup',prop='cup',face='soft',look=-1),F:dict(act='sit_floor',prop=None)}, fx='photo'),
 ]),
 dict(id='S3 รถตู้ ถนน', bg='van_out', tod='predawn', st={E:H,F:H}, beats=[
  dict(dur=3.4, cam=('wide',), fx='van', cap='ตีสี่ครึ่ง · รถรับส่งคนงาน', music='light'),
 ]),
 dict(id='S3b ในรถตู้', bg='van_in', tod='dawn', st={W1:dict(x=200,act='sleep_sit',face='sleepy'),F:dict(x=600,act='sleep_sit',face='sleepy'),E:dict(x=1000,act='sit',face='sleepy'),T:dict(x=1550,act='sit_turn',face='happy',facing=-1),W2:dict(x=1950,act='sleep_sit',face='sleepy',facing=-1)}, beats=[
  dict(say=(T,'{8,4}เฮ้ย ตื่นแหน่ ๆ! | เอก มึงรู้บ่ | {4,2}เมื่อคืนกูฝันว่าใช้หนี้หมดแล้ว','เฮ้ย ตื่นแหน่ ๆ! เอก มึงรู้บ่\nเมื่อคืนกูฝันว่าใช้หนี้หมดแล้ว'), cam=('med',T)),
  dict(say=(E,'{-16,-6}แล้วจั่งได๋','แล้วจั่งได๋'), cam=('close',E)),
  dict(say=(T,'{6,2}ตื่นมา... | {10,4}ดอกเบี้ยยังอยู่ครบ! | ฝันยังบ่ช่วยใช้หนี้ให้','ตื่นมา... ดอกเบี้ยยังอยู่ครบ!\nฝันยังบ่ช่วยใช้หนี้ให้'), cam=('two',E,T), st={T:dict(face='laugh')}),
  dict(dur=2.0, cam=('wide',), st={E:dict(face='laugh',act='laugh_sit'),T:dict(face='laugh',act='laugh_sit'),W1:dict(act='sit',face='happy')}, fx='laugh'),
  dict(say=(T,'{8,2}เงินออกปุ๊บ... | แวะผ่านมือแป๊บเดียว | ไปอยู่กับเจ้าหนี้หมด | {12,6}เงินกูเป็นนักท่องเที่ยว!','เงินออกปุ๊บ แวะผ่านมือแป๊บเดียว ไปอยู่กับเจ้าหนี้หมด\nเงินกูเป็นนักท่องเที่ยว!'), cam=('med',T), st={E:dict(act='sit',face='happy'),T:dict(act='sit_turn',face='happy')}),
  dict(say=(F,'{-2,0}เงินพี่โต้งเที่ยวเก่ง | เพราะเจ้าของมันพาเที่ยวทุกคืน','เงินพี่โต้งเที่ยวเก่ง เพราะเจ้าของมันพาเที่ยวทุกคืน'), cam=('close',F), st={F:dict(act='sit',face='soft')}),
  dict(dur=1.8, cam=('wide',), st={E:dict(face='laugh',act='laugh_sit'),W1:dict(face='laugh',act='laugh_sit'),W2:dict(act='sit',face='laugh'),F:dict(face='happy')}, fx='laugh'),
  dict(say=(T,'{6,4}โอ๊ย... | น้ำฝนเว้าแรง!','โอ๊ย... น้ำฝนเว้าแรง!'), cam=('med',T), st={T:dict(act='clutch',face='hurt_joke'),E:dict(act='sit',face='happy')}),
 ]),
 dict(id='S4 สวนสาลี่', bg='orchard', tod='morning', st={E:dict(x=300,facing=1),F:dict(x=50,facing=1),T:dict(x=-200,facing=1),K:dict(x=2000,facing=-1,face='stern')}, beats=[
  dict(dur=4.0, cam=('track',E), cap='เจ็ดโมงเช้า · สวนสาลี่ของเถ้าแก่คิม', st={E:dict(to=1050,face='awe',look=1),F:dict(to=750),T:dict(to=400)}, music='awe'),
  dict(say=(E,'{-10,-2}โอ้โห... | สวนเขาใหญ่ปานนี้','โอ้โห... สวนเขาใหญ่ปานนี้'), cam=('close',E), st={E:dict(face='awe',look=1)}),
  dict(say=(K,'작은 건 다 따.','작은 건 다 따. — ลูกเล็ก เด็ดทิ้งให้หมด!'), cam=('med',K), st={K:dict(act='pick_high',to=1500,face='stern')}, fx='thin_k'),
  dict(dur=2.4, cam=('close',E), st={E:dict(face='shock')}, fx='bigdrop', music='stop'),
  dict(say=(E,'{-4,0}เด็ดทิ้ง? | ลูกมันยังดีอยู่เด้','เด็ดทิ้ง? ลูกมันยังดีอยู่เด้'), cam=('ots',F,E), st={E:dict(face='puzzled',prop='green',act='hold_small')}),
  dict(say=(F,'{-4,-2}เขาเหลือลูกเดียว | ให้มันโตใหญ่ ๆ พี่','เขาเหลือลูกเดียว ให้มันโตใหญ่ ๆ พี่'), cam=('ots',E,F), st={F:dict(face='soft')}),
  dict(say=(E,'{-12,-4}บ้านเฮา... | ลูกมะม่วงตกพื้น | {-16,-6}แม่ยังเก็บไปจิ้มพริกเกลือ','บ้านเฮา... ลูกมะม่วงตกพื้น\nแม่ยังเก็บไปจิ้มพริกเกลือ'), cam=('close',E), st={E:dict(face='sad',look=-1)}, music='tender'),
  dict(say=(K,'빨리!','빨리! (ปัลลี) — เร็ว ๆ!'), cam=('wide',), st={K:dict(act='clap',face='stern'),E:dict(face='worry',look=0)}),
 ]),
 dict(id='S5 พักกินข้าว', bg='lunch', tod='noon', st={W1:dict(x=350,act='sit',face='neutral',facing=1),F:dict(x=750,act='sit',face='neutral',facing=1),E:dict(x=1150,act='sit',face='neutral',facing=1),T:dict(x=1600,act='sit',face='happy',facing=-1),W2:dict(x=2000,act='sit',face='neutral',facing=-1)}, beats=[
  dict(dur=3.0, cam=('wide',), cap='เที่ยงตรง · พักกินข้าวข้างโรงเรือน', st={E:dict(act='eat_sit'),W1:dict(act='eat_sit'),W2:dict(act='eat_sit')}, music='light'),
  dict(say=(T,'{6,2}กิมจิกับปลาร้า... | ไทย-เกาหลี มิตรภาพแท้ ๆ','กิมจิกับปลาร้า... ไทย-เกาหลี มิตรภาพแท้ ๆ'), cam=('med',T), st={T:dict(act='eat_sit')}),
  dict(say=(F,'เดือนนี้หักค่าห้อง ค่าข้าว... | ที่เหลือ ส่งบ้านครึ่ง เก็บครึ่ง','เดือนนี้หักค่าห้อง ค่าข้าว...\nที่เหลือ ส่งบ้านครึ่ง เก็บครึ่ง'), cam=('close',F), st={F:dict(act='write_sit',prop='notebook',face='worry'),T:dict(act='sit')}),
  dict(say=(E,'{-10,-4}บ้านแม่หลังคารั่ว... | ต้องเปลี่ยนก่อนหน้าฝน','บ้านแม่หลังคารั่ว... ต้องเปลี่ยนก่อนหน้าฝน'), cam=('ots',F,E), st={E:dict(act='sit',face='worry')}),
  dict(say=(T,'{2,0}พวกมึงสองคนเก็บได้ | ~0.3 | {-6,-2}กูนี่... เก็บแต่ความคิดถึง','พวกมึงสองคนเก็บได้ กูนี่... เก็บแต่ความคิดถึง'), cam=('close',T), st={T:dict(face='soft')}),
  dict(say=(F,'{-6,-2}ลูกสาวพี่โต้ง | ขึ้น ป.4 แล้วไม่ใช่เหรอ','ลูกสาวพี่โต้ง ขึ้น ป.4 แล้วไม่ใช่เหรอ'), cam=('ots',T,F), st={F:dict(act='sit',prop=None,face='soft')}, music='tender'),
  dict(dur=2.6, cam=('close',T), st={T:dict(face='sad',look=-1)}),
  dict(say=(T,'{-4,-2}เออ... ตัวโตแล้วมั้ง | ~0.4 | {-12,-4}กูบ่ได้เห็นหน้าตั้งสองปี','เออ... ตัวโตแล้วมั้ง กูบ่ได้เห็นหน้าตั้งสองปี'), cam=('close',T), st={T:dict(face='holdtears_light')}),
  dict(dur=2.0, cam=('wide',), st={E:dict(face='sad'),F:dict(face='sad'),W1:dict(face='sad'),W2:dict(face='sad')}),
  dict(say=(E,'{-6,-2}กินเข้าไป... | เดี๋ยวบ่าย ๆ ฮ้อนกว่านี้อีก','กินเข้าไป... เดี๋ยวบ่าย ๆ ฮ้อนกว่านี้อีก'), cam=('two',E,T), st={E:dict(act='offer',prop='rice',face='soft'),T:dict(face='soft',look=0)}),
 ]),
 dict(id='S6 ทำงานหนัก', bg='greenhouse', tod='afternoon', st={E:dict(x=1000,act='crouch_pick',face='tired',sweat=1),F:dict(x=1600,act='crouch_pick',face='tired',sweat=1,facing=-1),T:dict(x=500,act='crouch_pick',face='tired',sweat=1),K:dict(x=2300,facing=-1,face='stern',z=-0.6)}, beats=[
  dict(dur=3.2, cam=('wide',), cap='บ่ายสาม · ร้อนที่สุดของวัน', fx='heat', music='work'),
  dict(dur=2.6, cam=('med',E), st={E:dict(act='lift',prop='crate',face='strain')}, fx='breath'),
  dict(say=(E,'{-4,0}ฮึบ... | อีกลังเดียว','ฮึบ... อีกลังเดียว'), cam=('close',E), st={E:dict(act='carry',prop='crate',face='strain',to=1300)}, fx='breath'),
  dict(say=(F,'{4,2}พี่ พักบ้าง! | หน้าแดงหมดแล้ว','พี่ พักบ้าง! หน้าแดงหมดแล้ว'), cam=('close',F), st={F:dict(act='stand',face='worry',look=-1)}),
  dict(say=(K,'야! | 물 마셔!','야! 물 마셔! — เฮ้ย! กินน้ำ!'), cam=('med',K), st={K:dict(act='point',face='stern')}),
  dict(say=(E,'{-6,-2}ครับ ๆ... | ซารางเฮโย... | {6,4}เอ๊ย... คัมซาฮัมนีดา','ครับ ๆ... ซารางเฮโย... เอ๊ย... คัมซาฮัมนีดา'), cam=('close',E), st={E:dict(act='stand',prop=None,face='happy',sweat=1)}),
  dict(dur=1.8, cam=('med',T), st={T:dict(act='laugh',face='laugh')}, fx='laugh'),
  dict(dur=3.0, cam=('close',E), st={E:dict(act='sit_ground',face='tired')}, fx='breath'),
 ]),
 dict(id='S7 วันเงินเดือน', bg='yard', tod='golden', st={E:dict(x=900,facing=1,face='tired'),F:dict(x=600,facing=1,face='soft'),T:dict(x=300,facing=1,face='happy'),K:dict(x=1500,facing=-1,face='stern',prop='envelope')}, beats=[
  dict(dur=2.8, cam=('wide',), cap='สิ้นเดือน · วันรับค่าจ้าง', music='hope'),
  dict(say=(K,'수고했어.','수고했어. — เหนื่อยหน่อยนะ ทำงานดี'), cam=('ots',E,K), st={K:dict(act='give',face='soft_stern')}),
  dict(dur=2.2, cam=('insert',E), st={E:dict(act='receive',prop='envelope',face='proud'),K:dict(act='stand',prop=None)}),
  dict(say=(E,'{-6,-2}คัมซาฮัมนีดา ครับเถ้าแก่','คัมซาฮัมนีดา ครับเถ้าแก่'), cam=('two',E,K), st={E:dict(act='bow',face='proud'),K:dict(act='pat',face='smile_small')}),
  dict(say=(T,'{10,4}เงินออกแล้ว! | คืนนี้ไปโซจูในเมืองกัน | {8,2}กูเลี้ยง... ครึ่งหนึ่ง!','เงินออกแล้ว! คืนนี้ไปโซจูในเมืองกัน\nกูเลี้ยง... ครึ่งหนึ่ง!'), cam=('two',E,T), st={E:dict(act='stand',prop=None,face='proud'),T:dict(to=700,act='stand',face='laugh'),K:dict(vis=False)}),
  dict(say=(E,'{-8,-2}บ่ไปดอก... | พรุ่งนี้กูสิไปส่งเงินกลับบ้าน','บ่ไปดอก... พรุ่งนี้กูสิไปส่งเงินกลับบ้าน'), cam=('close',E), st={E:dict(act='pat_chest',face='soft')}),
  dict(say=(T,'{4,2}เอกเอ้ย | มึงสิเป็นพระแล้วบ่','เอกเอ้ย มึงสิเป็นพระแล้วบ่'), cam=('med',T), st={T:dict(face='happy',act='stand')}),
  dict(say=(F,'{-6,-2}ไม่ใช่พระ... | ~0.3 | เป็นพ่อ','ไม่ใช่พระ... เป็นพ่อ'), cam=('two',F,E), st={F:dict(to=1150,face='proud'),E:dict(face='soft',act='stand')}),
 ]),
 dict(id='S8 คืนวิดีโอคอล', bg='room', tod='night', st={E:dict(x=1150,act='phone_sit',face='happy',prop='phone',z=0.25),F:dict(x=1200,act='lie',face='sleepy',z=-0.45)}, beats=[
  dict(dur=2.6, cam=('wide',), cap='สามทุ่ม · คืนเดียวกัน', music='night'),
 ]),
 dict(id='S8a แม่', bg='home', tod='night', phone=True, cut=True, st={BU:dict(x=1150,face='soft',facing=0),PH:dict(x=1450,face='neutral',facing=-1,z=-0.3)}, beats=[
  dict(say=(BU,'{-16,-4}เอกเอ้ย... | กินข้าวแล้วบ่ลูก | ผอมลงเด้อ','เอกเอ้ย... กินข้าวแล้วบ่ลูก ผอมลงเด้อ'), cam=('close',BU)),
 ]),
 dict(id='S8b', bg='room', tod='night', cut=True, st={E:dict(x=1150,act='phone_sit',face='happy',prop='phone',z=0.25),F:dict(x=1200,act='lie',face='sleepy',z=-0.45)}, beats=[
  dict(say=(E,'{-4,-2}กินแล้วแม่... | พรุ่งนี้เงินสิเข้าเด้อ | เอาไปเปลี่ยนหลังคาเลย','กินแล้วแม่... พรุ่งนี้เงินสิเข้าเด้อ เอาไปเปลี่ยนหลังคาเลย'), cam=('close',E)),
 ]),
 dict(id='S8c', bg='home', tod='night', phone=True, cut=True, st={BU:dict(x=1150,face='soft',facing=0),PH:dict(x=1450,face='neutral',facing=-1,z=-0.3)}, beats=[
  dict(say=(BU,'{-16,-4}บ่ต้องห่วงแม่ดอก... | ห่วงตัวเองแหน่','บ่ต้องห่วงแม่ดอก... ห่วงตัวเองแหน่'), cam=('close',BU)),
 ]),
 dict(id='S8d', bg='room', tod='night', cut=True, st={E:dict(x=1150,act='phone_sit',face='happy',prop='phone',z=0.25),F:dict(x=1200,act='lie',face='sleepy',z=-0.45)}, beats=[
  dict(say=(E,'{4,2}ภูมิ! | พ่อสิซื้อรถบังคับให้ | คันใหญ่ ๆ เลย เอาบ่','ภูมิ! พ่อสิซื้อรถบังคับให้คันใหญ่ ๆ เลย เอาบ่'), cam=('close',E)),
 ]),
 dict(id='S8e', bg='home', tod='night', phone=True, cut=True, st={PH:dict(x=1250,face='sad',facing=0),BU:dict(x=1550,face='sad',facing=-1,z=-0.4)}, beats=[
  dict(say=(PH,'~0.6 | {-12,0}ไม่เอาของเล่นแล้ว...','ไม่เอาของเล่นแล้ว...'), cam=('close',PH)),
 ]),
 dict(id='S8f', bg='room', tod='night', cut=True, st={E:dict(x=1150,act='phone_sit',face='puzzled',prop='phone',z=0.25),F:dict(x=1200,act='lie',face='sleepy',z=-0.45)}, beats=[
  dict(say=(E,'{-4,0}อ้าว... | แล้วอยากได้หยัง','อ้าว... แล้วอยากได้หยัง'), cam=('close',E)),
 ]),
 dict(id='S8g', bg='home', tod='night', phone=True, cut=True, st={PH:dict(x=1250,face='cry',facing=0),BU:dict(x=1550,face='sad',facing=-1,z=-0.4)}, beats=[
  dict(say=(PH,'{-16,-2}อยากได้พ่อ... | ~0.5 | {-20,-4}กลับบ้าน','อยากได้พ่อ... กลับบ้าน'), cam=('close',PH), music='stop'),
 ]),
 dict(id='S8h', bg='room', tod='night', cut=True, st={E:dict(x=1150,act='phone_sit',face='holdtears',prop='phone',z=0.25),F:dict(x=1200,act='lie',face='sleepy',z=-0.45)}, beats=[
  dict(dur=3.4, cam=('ecu',E)),
  dict(say=(E,'{-20,-8}...จ้า ลูก... | ~0.5 | {-24,-8}พ่อสิรีบกลับ','...จ้า ลูก... พ่อสิรีบกลับ'), cam=('close',E), music='tender'),
 ]),
 dict(id='S8i', bg='home', tod='night', phone=True, cut=True, st={BU:dict(x=1250,face='holdtears',facing=0),PH:dict(x=1550,face='cry',facing=-1,z=-0.4)}, beats=[
  dict(say=(BU,'{-20,-6}นอนเถาะลูก... | แม่กับหลานบ่เป็นหยัง','นอนเถาะลูก... แม่กับหลานบ่เป็นหยัง'), cam=('close',BU)),
 ]),
 dict(id='S8j', bg='room', tod='night', cut=True, st={E:dict(x=1150,act='head_down',face='cry',prop=None,z=0.25),F:dict(x=1200,act='lie',face='sleepy',z=-0.45)}, beats=[
  dict(dur=4.0, cam=('wide',), fx='sob'),
 ]),
 dict(id='S9 จุดเปลี่ยน', bg='room', tod='late', st={E:dict(x=1150,act='phone_sit',face='neutral',prop='phone',z=0.25),F:dict(x=1200,act='lie',face='sleepy',z=-0.45)}, beats=[
  dict(dur=3.0, cam=('close',E), cap='ห้าทุ่ม', fx='buzz', chat=['เอก! ออกมาหน่อย','มีวงไพ่ร้านลุงปาร์ค ได้เงินไว','คืนเดียวใช้หนี้หมด'], music='tense'),
  dict(dur=2.6, cam=('close',E), chat=['เอก! ออกมาหน่อย','มีวงไพ่ร้านลุงปาร์ค ได้เงินไว','คืนเดียวใช้หนี้หมด','มาเถอะ คืนเดียว ใครจะรู้ 😁'], st={E:dict(face='tense')}, fx='buzz'),
  dict(dur=2.4, cam=('ots',E,E), st={E:dict(look=-1,face='tense')}, fx='photo'),
  dict(say=(E,'{-22,-8}...คืนเดียว','...คืนเดียว'), cam=('ecu',E), st={E:dict(face='tense',look=0)}),
  dict(dur=2.4, cam=('wide',), st={E:dict(act='stand',prop=None,face='tense',to=1550,facing=1)}),
  dict(say=(F,'{-20,-6}พี่... | จะไปไหน...','พี่... จะไปไหน...'), cam=('close',F)),
  dict(say=(E,'{-18,-6}...นอนเถาะ | บ่ดนดอก','...นอนเถาะ บ่ดนดอก'), cam=('med',E), st={E:dict(facing=1,act='stand',look=1)}),
  dict(dur=3.6, cam=('wide',), st={E:dict(to=2350,facing=1)}, fx='door'),
  dict(dur=3.2, card='เอกจะเลือกทางไหน...?|ติดตามตอนต่อไป'),
 ]),
]
# เสียง: เอก/โต้ง = ชายไทย (ปรับโทนต่างกัน) · น้ำฝน/แม่บัว/ภูมิ = หญิงไทยปรับโทน · คิม = ชายเกาหลี
VOICES={'ek':('th-TH-NiwatNeural',-6,-8),'tong':('th-TH-NiwatNeural',8,6),'fon':('th-TH-PremwadeeNeural',-4,-4),'bua':('th-TH-PremwadeeNeural',-14,-22),
        'phum':('th-TH-PremwadeeNeural',2,38),'kim':('ko-KR-InJoonNeural',-10,-8)}
EQ={'ek':'highpass=f=70,equalizer=f=180:t=q:w=1:g=2.5,equalizer=f=3000:t=q:w=1:g=-1','tong':'highpass=f=100,equalizer=f=2600:t=q:w=1:g=3',
    'fon':'highpass=f=100,equalizer=f=2800:t=q:w=1:g=1','bua':'highpass=f=110,lowpass=f=6500,equalizer=f=900:t=q:w=1:g=2',
    'phum':'highpass=f=150,equalizer=f=3500:t=q:w=1:g=2','kim':'highpass=f=70,equalizer=f=160:t=q:w=1:g=2'}
