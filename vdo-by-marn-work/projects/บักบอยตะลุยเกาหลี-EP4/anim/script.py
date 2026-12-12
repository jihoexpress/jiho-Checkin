# บักบอย ตะลุยเกาหลี EP.4 — ตื่นตีสี่ แต่รถไม่รอ! · 2D แนวตั้ง 9:16 · สไตล์หลัก (styles/สไตล์หลัก-เล่าเรื่องอารมณ์.md)
# say=(who,'{rate,pitch}วลี | วลี','') · sub=ข้อความซับแทนเสียง (ใช้กับบทภาษาเกาหลี) · montage=ตัดหลายช็อตใต้เสียงเดียว · over=ภาพซ้อน
B,TM,N,K,Y,O2,W1,W2,NR='boy','tum','noi','boss','yai','own2','wk1','wk2','nar'
NAMES={'boy':'บอย','tum':'ตั้ม','noi':'พี่หน่อย','boss':'เถ้าแก่คิม','yai':'คุณยาย','own2':'เจ้าของสวน','wk1':'','wk2':'','nar':'บอย'}
NCOL={'boy':(238,126,40),'tum':(70,140,84),'noi':(150,90,160),'boss':(36,64,130),'yai':(220,120,150),'own2':(120,128,92),'wk1':(86,118,160),'wk2':(210,180,96),'nar':(238,126,40)}
TEMPO=1.06; PIECE_GAP=0.1; HOLD_K=0.4; SILENT_K=0.75; SILENT_MIN=0.8
ROOM_N={B:dict(x=900,act='lie',face='happy',z=0.25,rich='pj',prop='phone'),TM:dict(x=1650,act='lie',face='sleepy',z=-0.1)}
SCENES=[
 # ---------- 1 รถจ๋า รอกูก่อน!
 dict(id='S1 ไล่รถ', bg='van_out', tod='predawn', st={B:dict(x=-250,facing=1,act='walk',prop='shoe',face='shock',rich='pjpants')}, beats=[
  dict(dur=1.5, cam=('track',B), st={B:dict(to=700)}, van=(700,2600), fx='speed', music='tense'),
  dict(say=(B,'{14,16}ถ่าแหน่! | {16,18}ถ่ากูก่อน! | {14,20}กูยังบ่ได้ขึ้นรถ!',''), cam=('close',B), st={B:dict(to=1300)}, van=(1900,3400), snap=True, pop='ถ่าแหน่!'),
  dict(say=(NR,'{-2,-4}นี่คือวันที่ผมเกือบไม่ได้ทำงาน | {2,-2}เพราะนาฬิกาปลุกเพียงเครื่องเดียว!',''), cam=('close',B), van=None, st={B:dict(act='stand',face='nervous')}),
  dict(dur=1.6, card='30 นาทีก่อนหน้านี้', music='stop'),
 ]),
 # ---------- 2 คืนก่อนเกิดเหตุ
 dict(id='S2 ดึก', bg='room', tod='late', cut=True, st=ROOM_N, beats=[
  dict(dur=1.2, cam=('wide',), cap='00:12 น.', music='night'),
  dict(say=(B,'{2,2}เบิ่งอีกคลิปเดียว | {4,4}แล้วสินอน!',''), cam=('close',B), over='phonenight'),
  dict(say=(NR,'{-2,-4}คำว่าอีกคลิปเดียวของผม | {0,-6}สุดท้ายกินเวลาไปเกือบสองชั่วโมง',''), cam=('close',B), over='phonenight', fx='clockspin', st={B:dict(face='tired')}),
  dict(dur=1.2, cam=('wide',), st={B:dict(face='sleepy',prop=None)}, pop='หลับปุ๊บ'),
 ]),
 # ---------- 3 นาฬิกาปลุกไม่ดัง
 dict(id='S3 ตีสี่', bg='room', tod='predawn', cut=True, st={B:dict(x=900,act='lie',face='sleepy',z=0.25,rich='pj'),TM:dict(x=1650,act='stand',face='neutral',facing=-1,prop='lunchbox')}, beats=[
  dict(dur=1.1, cam=('wide',), cap='04:00 น.', fx='lighton'),
  dict(say=(TM,'{8,4}บอย! ตื่น! | {8,6}สิไปทำงานแล้ว!',''), cam=('two',B,TM), st={TM:dict(act='point',prop=None,face='stern')}),
  dict(say=(B,'{-16,-8}ขออีกห้านาที...',''), cam=('close',B)),
  dict(dur=1.2, cam=('wide',), st={TM:dict(face='flat',to=2600)}),
  dict(say=(NR,'{-6,-6}และห้านาทีที่ผมขอ | {-2,-8}ก็กลายเป็นหายนะครั้งใหญ่',''), cam=('close',B), over='phonedead', music='tense'),
 ]),
 # ---------- 4 ตื่นมาโลกเปลี่ยน
 dict(id='S4 ตื่น', bg='room', tod='morning', cut=True, st={B:dict(x=900,act='sit_floor',face='shock',z=0.25,rich='pj')}, beats=[
  dict(dur=0.9, cam=('close',B), snap=True, pop='ห๊ะ!', music='stop'),
  dict(dur=1.2, cam=('close',B), over='wallclock', fx='record'),
  dict(say=(B,'{12,14}บักตั้ม! | {14,16}จักโมงแล้ว!',''), cam=('ecu',B)),
  dict(dur=1.2, cam=('at',1650,1950,1100), st={B:dict(face='puzzled',look=1)}),
  dict(say=(B,'{14,18}ชิบหายแล้ว!',''), cam=('ecu',B), st={B:dict(face='shock')}, snap=True, pop='ชิบหายแล้ว!'),
 ]),
 dict(id='S4b เร่ง', bg='room', tod='morning', cut=True, montage=[
     ('room','morning',{B:dict(x=1100,act='stand',prop='toothbrush',face='shock',rich='pjpants')},('close',B),'speed'),
     ('room','morning',{B:dict(x=1100,act='shake',face='nervous',rich='pjpants')},('med',B),None),
     ('room','morning',{B:dict(x=1100,act='crouch',prop='note',face='shock',rich='pjpants')},('close',B),'speed'),
     ('room','morning',{B:dict(x=1100,act='hold_small',prop='lunchbox',face='nervous',rich='pjpants')},('close',B),None),
     ('room','morning',{B:dict(x=1100,act='walk',prop='lunchbox',face='shock',rich='pjpants')},('med',B),'speed')], mt=0.5,
  st={B:dict(x=1100,act='stand',face='shock',rich='pjpants')}, beats=[
  dict(dur=2.6, keep=True, music='work'),
 ]),
 # ---------- 5 วิ่งไล่รถ
 dict(id='S5 วิ่ง', bg='van_out', tod='dawn', cut=True, st={B:dict(x=-200,facing=1,act='walk',prop='lunchbox',face='shock',rich='pjpants')}, beats=[
  dict(dur=1.3, cam=('wide',), st={B:dict(to=600)}, van=(500,2600), fx='speed'),
  dict(say=(B,'{14,16}เถ้าแก่! | {16,18}ถ่าแหน่! | {14,20}ผมมาแล้ว!',''), cam=('track',B), st={B:dict(to=1300)}, van=(1700,3600), fx='speed'),
  dict(dur=1.0, cam=('close',B), van=None, st={B:dict(face='shock',prop='shoe')}, pop='รองเท้าหลุด!', snap=True),
  dict(say=(NR,'{-2,-4}วันนั้นผมวิ่งเร็วกว่าทุกวันที่เคยวิ่งมา | {-6,-8}แต่รถก็ยังเร็วกว่าผมอยู่ดี',''), cam=('close',B), van=None, st={B:dict(act='sit_ground',face='tired',prop=None)}, music='soft'),
 ]),
 # ---------- 6 โทรหาเพื่อน (แบ่งจอ)
 dict(id='S6 โทร', bg='van_out', tod='dawn', van=None, split=[('van_out','dawn',['boy'],'boy','ริมถนน'),('van_in','dawn',['tum'],'tum','บนรถ')],
  st={B:dict(x=1200,act='phone',prop='phone',face='angry',facing=0,rich='pjpants'),TM:dict(x=1200,act='sit',prop='snack',face='happy',facing=0)}, beats=[
  dict(say=(B,'{12,10}บักตั้ม! | {12,12}เป็นหยังมึงบ่ปลุกกู!',''), music='light'),
  dict(say=(TM,'{4,0}กูปลุกแล้ว | {6,2}มึงบอกอีกห้านาที!',''), st={TM:dict(face='smug')}),
  dict(say=(B,'{12,12}แล้วเป็นหยังบ่ถ่ากู!',''), st={B:dict(face='angry')}),
  dict(say=(TM,'{4,-2}รถเขาบ่แม่นรถส่วนตัวมึงเด้อ!',''), st={TM:dict(face='flat')}),
  dict(dur=1.3, st={TM:dict(face='happy'),B:dict(face='flat')}, pop='เซ็ง...'),
 ]),
 # ---------- 7 ภารกิจเดินไปสวน
 dict(id='S7 แผนที่', bg='van_out', tod='morning', cut=True, van=None, st={B:dict(x=1100,act='hold_small',prop='phone',face='proud',facing=0,rich='pjpants')}, beats=[
  dict(say=(B,'{8,6}เดินไปเองกะได้วะ! | {10,8}แค่นี้เอง!',''), cam=('close',B), over='map'),
  dict(dur=1.3, cam=('track',B), st={B:dict(x=300,act='walk',prop=None,to=1500,facing=1)}),
 ]),
 dict(id='S7b หอบ', bg='van_out', tod='noon', cut=True, van=None, st={B:dict(x=500,act='walk',face='tired',facing=1,rich='pjpants')}, beats=[
  dict(say=(NR,'{0,-2}ตอนเบิ่งในแผนที่คือใกล้ | {-6,-6}พอเดินจริงคือสิฮอดชาติหน้า',''), cam=('track',B), st={B:dict(to=1500)}, fx='sun'),
 ]),
 # ---------- 8 ยายเกาหลี
 dict(id='S8 ยาย', bg='van_out', tod='late_morning', cut=True, van=None, st={B:dict(x=800,face='nervous',facing=1,rich='pjpants'),Y:dict(x=1650,act='carry',prop='cart',face='happy',facing=-1)}, beats=[
  dict(say=(B,'{4,8}อันนยองฮาเซโย!',''), cam=('two',B,Y), st={B:dict(act='bow')}, music='light'),
  dict(dur=0.9, cam=('close',Y), st={Y:dict(face='laugh')}),
  dict(say=(B,'{8,8}สวนผักครับ! | {6,6}ผมสิไปทำงาน!',''), cam=('close',B), st={B:dict(act='crouch_show',prop='phone',face='nervous')}),
  dict(say=(Y,'저쪽으로 가세요.',''), sub='저쪽으로 가세요.|(ไปทางโน้นเลย)', cam=('close',Y), st={Y:dict(act='point',prop=None,face='happy',facing=1)}),
  dict(dur=1.2, cam=('two',B,Y), st={B:dict(act='bow',prop=None,face='happy')}, pop='ขอบคุณครับ!'),
  dict(say=(NR,'{0,-2}ภาษาเกาหลีผมมีอยู่ไม่กี่คำ | {2,-2}ที่เหลือใช้ภาษามือเอาล้วน ๆ',''), cam=('two',B,Y), st={B:dict(act='point',face='laugh')}),
 ]),
 # ---------- 9 เข้าผิดสวน!
 dict(id='S9 ผิดสวน', bg='greenhouse', tod='late_morning', cut=True, st={B:dict(x=200,face='laugh',facing=1,rich='pjpants'),W1:dict(x=1250,act='crouch_pick',face='neutral',facing=-1),W2:dict(x=1700,act='crouch_pick',face='neutral',facing=-1),O2:dict(x=2600,face='neutral',facing=-1)}, beats=[
  dict(say=(B,'{12,12}ฮอดแล้วโว้ย!',''), cam=('wide',), st={B:dict(to=800)}, pop='ฮอดแล้ว!'),
  dict(dur=1.3, cam=('two',B,W1), st={B:dict(face='puzzled'),W1:dict(act='stand',face='puzzled'),W2:dict(act='stand',face='puzzled')}, fx='record', music='stop'),
  dict(dur=1.2, cam=('close',O2), st={O2:dict(to=1500,face='puzzled')}),
  dict(say=(NR,'{-6,-4}ใช่ครับ... | ผมมาถึงสวนแล้ว | {6,4}แต่เป็นสวนของคนอื่น!',''), cam=('two',B,O2), st={B:dict(act='bow',face='nervous'),O2:dict(face='stern')}, music='light'),
  dict(dur=1.1, cam=('wide',), st={B:dict(act='stand',to=-300,face='nervous')}),
 ]),
 # ---------- 10 เพื่อนร่วมงานกำลังตามหา
 dict(id='S10 ตามหา', bg='greenhouse', tod='late_morning', cut=True, st={N:dict(x=700,act='crouch_pick',face='neutral',facing=1),TM:dict(x=1300,act='crouch_pick',prop='cucumber',face='neutral',facing=-1),K:dict(x=2600,face='stern',facing=-1)}, beats=[
  dict(dur=1.2, cam=('wide',), st={K:dict(to=1850)}),
  dict(say=(K,'보이 어디 있어요?',''), sub='보이 어디 있어요?|(บอยอยู่ไหน?)', cam=('close',K), st={N:dict(act='stand',face='nervous')}),
 ]),
 dict(id='S10b โทร', bg='greenhouse', tod='late_morning', van=None, split=[('greenhouse','late_morning',['noi'],'noi','สวนที่ทำงาน'),('van_out','noon',['boy'],'boy','ที่ไหนก็ไม่รู้')],
  st={N:dict(x=1200,act='phone',prop='phone',face='stern',facing=0),B:dict(x=1200,act='phone',prop='phone',face='tired',facing=0,rich='pjpants')}, beats=[
  dict(say=(N,'{6,-2}บอย! อยู่ไสแล้ว | {8,0}เถ้าแก่ถามหาอยู่!',''),),
  dict(say=(B,'{-10,-6}ผมอยู่สวนผักครับพี่ | {-4,-2}แต่บ่ฮู้ว่าสวนไผ!',''), st={B:dict(face='holdtears')}),
 ]),
 dict(id='S10c ตั้มขำ', bg='greenhouse', tod='late_morning', cut=True, st={TM:dict(x=1200,act='laugh',prop='cucumber',face='laugh',facing=0)}, beats=[
  dict(dur=1.2, cam=('close',TM), pop='ฮ่า ๆ ๆ'),
 ]),
 dict(id='S10d', bg='greenhouse', tod='late_morning', cut=True, st={N:dict(x=1200,act='phone',prop='phone',face='stern',facing=0)}, beats=[
  dict(say=(N,'{4,-2}ส่งตำแหน่งมา | {2,-4}เดี๋ยวพี่บอกทางให้!',''), cam=('close',N)),
 ]),
 # ---------- 11 มาถึงที่ทำงานเสียที
 dict(id='S11 ถึงสวน', bg='greenhouse', tod='noon', cut=True, st={B:dict(x=-100,face='tired',facing=1,rich='pjpants'),K:dict(x=1500,face='stern',facing=-1)}, beats=[
  dict(dur=1.4, cam=('wide',), st={B:dict(to=950)}, music='tense'),
  dict(say=(B,'{-8,-4}ชเวซงฮัมนีดา',''), sub='죄송합니다.|(ขอโทษครับ)', cam=('two',B,K), st={B:dict(act='bow',face='nervous')}),
  dict(dur=1.1, cam=('close',K), st={K:dict(act='hold_small',face='stern')}, fx='heartbeat'),
  dict(say=(NR,'{-2,-4}โชคดีที่เถ้าแก่ยังให้ผมทำงาน | {-6,-6}แต่ผมรู้ตัวดีว่ามื้อนี้ผมผิดเต็ม ๆ',''), cam=('two',B,K), st={K:dict(act='point',face='stern'),B:dict(act='bow',face='sad')}),
 ]),
 # ---------- 12 บทลงโทษจากเพื่อน
 dict(id='S12 แซว', bg='greenhouse', tod='noon', cut=True, st={B:dict(x=700,face='tired',facing=1),TM:dict(x=1350,act='stand',prop='basket',face='smug',facing=-1),N:dict(x=1850,face='smug',facing=-1)}, beats=[
  dict(say=(TM,'{4,0}มาแล้วบ้อ | {8,4}นักท่องเที่ยวเกาหลี!',''), cam=('close',TM), music='light'),
  dict(say=(N,'{2,-2}ไปเที่ยวมาจักสวนแล้วล่ะมื้อนี้?',''), cam=('close',N)),
  dict(say=(B,'{10,8}พอแล้วพี่! | {6,6}ผมเมื่อยขาจนสิย่างบ่ได้แล้ว!',''), cam=('close',B), st={B:dict(face='nervous')}),
  dict(say=(TM,'{4,0}ดีเลย | {8,4}มาเมื่อยต่อกับหมู่!',''), cam=('two',B,TM), st={TM:dict(act='give',face='laugh'),B:dict(act='receive',prop='basket',face='flat')}),
  dict(dur=1.4, cam=('wide',), st={TM:dict(act='laugh',prop=None),N:dict(act='laugh',face='laugh'),B:dict(act='laugh',prop=None,face='laugh')}, pop='ฮ่า ๆ ๆ'),
 ]),
 # ---------- 13 ทำงานจนหมดแรง
 dict(id='S13 ทำงาน', bg='greenhouse', tod='noon', cut=True, montage=[
     ('greenhouse','noon',{B:dict(x=1100,act='crouch_pick',prop='cucumber',face='tired',facing=1)},('close',B),'sun'),
     ('greenhouse','noon',{B:dict(x=1100,act='crouch_pick',face='tired',facing=-1)},('med',B),None),
     ('greenhouse','afternoon',{B:dict(x=1100,act='carry',prop='basket',face='nervous',facing=1)},('med',B),'sun'),
     ('greenhouse','afternoon',{B:dict(x=1100,act='carry',prop='crate',face='tired',facing=1)},('close',B),None)], mt=1.2,
  st={B:dict(x=1100,act='crouch_pick',face='tired',facing=1)}, beats=[
  dict(say=(NR,'{2,-2}ปกติทำงานก็เหนื่อยอยู่แล้ว | มื้อนี้แถมเดินหลงทางมาอีก | {6,0}ขาผมแทบจะลาออกก่อนตัวผมเสียอีก',''), music='work'),
 ]),
 dict(id='S13b แบตหมด', bg='greenhouse', tod='afternoon', cut=True, st={B:dict(x=1200,act='bow',face='tired',facing=0)}, beats=[
  dict(dur=1.5, cam=('close',B), fx='energy'),
  dict(say=(B,'{-10,-4}โอ๊ย... | {8,10}ขาเอ๊ย!',''), cam=('ecu',B), st={B:dict(face='holdtears')}, pop='โอ๊ย!', snap=True),
 ]),
 # ---------- 14 พักกินข้าวกลางวัน
 dict(id='S14 กินข้าว', bg='lunch', tod='noon', cut=True, st={N:dict(x=550,act='eat_sit',prop='rice',face='neutral',facing=1),B:dict(x=1150,act='eat_sit',prop='lunchbox',face='happy',facing=-1),TM:dict(x=1750,act='eat_sit',prop='chicken',face='happy',facing=-1)}, beats=[
  dict(dur=1.1, cam=('wide',), cap='พักเที่ยง', music='light'),
  dict(dur=1.4, cam=('insert',B), st={B:dict(act='hold_small',prop='lunch_plain',face='shock')}, pop='ข้าวเปล่า!?', fx='record'),
  dict(say=(B,'{-12,-6}ชีวิตกูมื้อนี้... | {-6,-4}คือบ่มีหยังดีเลยวะ!',''), cam=('close',B), st={B:dict(act='eat_sit',prop='lunch_plain',face='holdtears')}, music='soft'),
  dict(dur=1.2, cam=('two',B,TM), st={TM:dict(act='give',prop='chicken',face='happy')}),
  dict(say=(N,'{-2,-4}กินซะ | {0,-6}มื้อหน้ากะอย่านอนดึกอีก!',''), cam=('two',N,B), st={N:dict(act='give',prop='green',face='soft'),TM:dict(act='eat_sit',prop='chicken')}),
  dict(dur=1.3, cam=('close',B), st={B:dict(face='holdtears_light',act='eat_sit',prop='rice')}, music='tender'),
 ]),
 # ---------- 15 เลิกงานและรับค่าจ้าง
 dict(id='S15 ค่าจ้าง', bg='yard', tod='sunset', cut=True, st={B:dict(x=850,facing=1,face='tired'),TM:dict(x=400,facing=1,face='happy'),K:dict(x=1600,facing=-1,face='neutral',prop='envelope')}, beats=[
  dict(dur=1.1, cam=('wide',), cap='เลิกงาน', music='hope'),
  dict(say=(NR,'{-4,-4}มื้อนี้ผมเกือบเสียโอกาสทำงานไปแล้ว | {-6,-6}เพราะความประมาทของตัวเอง',''), cam=('two',B,K), st={K:dict(act='give',face='soft'),B:dict(act='bow',prop='envelope',face='soft')}),
  dict(say=(TM,'{4,0}ได้เงินแล้ว | {6,2}อย่าลืมไปซื้อนาฬิกาปลุกเด้อ!',''), cam=('two',TM,B), st={TM:dict(act='point',face='smug'),B:dict(act='hold_small',facing=-1)}),
  dict(dur=1.0, cam=('close',B), st={B:dict(face='stern')}, pop='จริงจัง!'),
 ]),
 # ---------- 16 กล่องจากเมืองไทย
 dict(id='S16 พัสดุ', bg='room', tod='night', cut=True, box=(1250,'brand',60), st={B:dict(x=650,act='sit_floor',face='awe',facing=1,z=0.2),TM:dict(x=1850,act='sit_floor',face='happy',facing=-1,z=0.0)}, beats=[
  dict(dur=1.3, cam=('wide',), cap='กล่องจากเมืองไทย', music='tender'),
  dict(dur=1.3, cam=('at',1250,1950,1000), box=(1250,'open',60), st={B:dict(face='awe',act='offer_floor')}, pop='ของจากแม่!'),
  dict(say=(B,'{8,8}โอ้โห! | {6,6}แม่คือฮู้ใจแท้! | {10,10}กาแฟมาพอดีเลย!',''), cam=('close',B), box=(1250,'open',60), st={B:dict(act='pick_high',prop='coffee',face='laugh')}),
  dict(say=(TM,'{2,-2}ชงกินตอนเซ้าเด้อ | {6,0}อย่าไปกินก่อนนอนอีก!',''), cam=('close',TM), box=(1250,'open',60), st={TM:dict(face='smug')}),
  dict(dur=1.2, cam=('close',B), box=(1250,'open',60), st={B:dict(face='angry',act='hold_small')}, pop='เดี๋ยวเถอะ...'),
 ]),
 # ---------- 17 ป้องกันความผิดพลาด
 dict(id='S17 ซื้อนาฬิกา', bg='store', tod='night', cut=True, st={B:dict(x=1000,act='pick_high',prop='clock',face='proud',facing=0)}, beats=[
  dict(dur=1.3, cam=('close',B), cap='ซื้อนาฬิกาปลุก', music='light'),
 ]),
 dict(id='S17b จัดของ', bg='room', tod='night', cut=True, st={B:dict(x=900,act='offer_floor',prop='clock',face='stern',facing=1,z=0.2),TM:dict(x=1800,act='sit_floor',face='puzzled',facing=-1,z=0.0)}, beats=[
  dict(say=(NR,'{0,-2}จากเหตุการณ์มื้อนั้น | ผมตัดสินใจว่าจะไม่ยอมให้ | {6,2}ประวัติศาสตร์ซ้ำรอยอีกเด็ดขาด!',''), cam=('close',B), over='alarms'),
  dict(say=(TM,'{2,-2}มึงสิไปทำงาน | {8,4}หรือสิเปิดร้านขายนาฬิกา?',''), cam=('two',B,TM), over='alarms', st={TM:dict(face='smug',act='point')}, pop='ร้านนาฬิกา?'),
 ]),
 # ---------- 18 เช้าวันใหม่
 dict(id='S18 ปลุก', bg='room', tod='predawn', cut=True, st={B:dict(x=900,act='lie',face='sleepy',z=0.25,rich='pj'),TM:dict(x=1650,act='lie',face='sleepy',z=-0.1)}, beats=[
  dict(dur=1.3, cam=('wide',), cap='04:00 น.', over='alarms', fx='alarm', music='stop'),
  dict(dur=1.1, cam=('close',TM), st={TM:dict(act='sit_floor',face='shock')}, fx='bump', snap=True, pop='ตุ้บ!'),
 ]),
 dict(id='S18b รีบ', bg='room', tod='predawn', cut=True, montage=[
     ('room','predawn',{B:dict(x=1100,act='stand',face='proud')},('med',B),'speed'),
     ('room','predawn',{B:dict(x=1100,act='drink',prop='cup',face='happy')},('close',B),None),
     ('room','predawn',{B:dict(x=1100,act='hold_small',prop='lunchbox',face='proud')},('close',B),'speed')], mt=0.6,
  st={B:dict(x=1100,act='stand',face='proud')}, beats=[
  dict(dur=1.8, keep=True, music='work'),
 ]),
 dict(id='S18c พร้อม', bg='room', tod='predawn', cut=True, st={B:dict(x=1200,act='pick_high',prop='lunchbox',face='proud',facing=0)}, beats=[
  dict(say=(B,'{10,10}มื้อนี้ | {12,12}กูพร้อมแล้ว!',''), cam=('close',B), snap=True, pop='พร้อม!'),
 ]),
 dict(id='S18d รอรถ', bg='van_out', tod='predawn', cut=True, van=None, st={B:dict(x=1200,act='hold_small',prop='lunchbox',face='proud',facing=0)}, beats=[
  dict(dur=1.5, cam=('wide',), music='soft'),
  dict(dur=1.4, cam=('close',B), cap='ผ่านไปสักพัก...', st={B:dict(face='puzzled',look=-1)}),
  dict(dur=1.2, cam=('close',B), st={B:dict(face='puzzled',look=1)}),
 ]),
 # ---------- 19 จุดหักมุม
 dict(id='S19 โทร', bg='van_out', tod='predawn', van=None, split=[('van_out','predawn',['boy'],'boy','หน้าห้องพัก'),('room','predawn',['noi'],'noi','ห้องพี่หน่อย')],
  st={B:dict(x=1200,act='phone',prop='phone',face='nervous',facing=0),N:dict(x=1200,act='phone_sit',prop='phone',face='sleepy',facing=0)}, beats=[
  dict(say=(B,'{8,6}พี่หน่อย! | {6,6}รถคือยังบ่มาครับ!',''),),
  dict(say=(N,'{-18,-10}บอย... | {-14,-8}มื้อนี้วันหยุด!',''),),
 ]),
 dict(id='S19b นิ่ง', bg='van_out', tod='predawn', cut=True, van=None, st={B:dict(x=1200,act='phone',prop='phone',face='shock',facing=0)}, beats=[
  dict(dur=1.1, cam=('close',B), fx='record', music='stop', snap=True),
  dict(dur=1.8, cam=('ecu',B), fx='leaves', st={B:dict(face='flat')}),
  dict(say=(B,'{6,10}แล้วกูสิตื่นตีสี่ | {14,18}เฮ็ดหยังงงง!',''), cam=('wide',), st={B:dict(act='pick_high',prop=None,face='holdtears')}, snap=True, pop='เฮ็ดหยังงง!'),
 ]),
 dict(id='S19c ตั้มนอน', bg='room', tod='predawn', cut=True, st={TM:dict(x=1200,act='lie',face='laugh',z=0.1)}, beats=[
  dict(say=(TM,'{4,0}ฮ่า ฮ่า ฮ่า ฮ่า',''), cam=('wide',), pop='ฮ่า ๆ ๆ', music='light'),
  dict(dur=7.0, endcard2=True, keep=True, music='hope'),
 ]),
]
VOICES={'boy':('th-TH-NiwatNeural',6,4),'nar':('th-TH-NiwatNeural',0,-4),'tum':('th-TH-NiwatNeural',-2,-16),'noi':('th-TH-PremwadeeNeural',-2,-12),
        'boss':('ko-KR-InJoonNeural',-8,-10),'yai':('ko-KR-SunHiNeural',-12,-22),'own2':('ko-KR-InJoonNeural',0,0)}
EQ={'boy':'highpass=f=80','nar':'highpass=f=80,equalizer=f=200:t=q:w=1:g=2','tum':'highpass=f=70,equalizer=f=180:t=q:w=1:g=2','noi':'highpass=f=100',
    'boss':'highpass=f=70','yai':'highpass=f=110,lowpass=f=7500,equalizer=f=900:t=q:w=1:g=2','own2':'highpass=f=70'}
