# ละครสั้น "แม่...ลูกขอโทษ ที่ไม่ได้กลับไปสร้างบ้านให้" · 2D แนวตั้ง 9:16 · ดราม่าสะท้อนสังคม · เรื่องแต่งทั้งหมด
# จบในตอน ไม่มีเลข EP ไม่มี "ติดตามตอนต่อไป" ไม่มีป้าย AI บนจอ ไม่มีโลโก้/โฆษณาร้าน (เรื่องความสูญเสีย)
# จังหวะ: แต่ละฉากยืดช่วงเงียบให้ได้เวลาตามบท (TARGET) โดยไม่เร่งเสียงพากย์
Y,KP,BK,DE,HN,RL,W1,W2,NR='yod','kp','bk','dech','han','rel','wk1','wk2','nar'
NAMES={'yod':'ยอด','kp':'แม่คำแพง','bk':'ใบข้าว','dech':'พี่เดช','han':'เถ้าแก่ฮัน','rel':'ญาติ','wk1':'คนงาน','wk2':'คนงาน','nar':'ผู้บรรยาย'}
NCOL={k:(255,255,255) for k in NAMES}
TEMPO=1.0; PIECE_GAP=0.24; HOLD_K=0.75; SILENT_K=1.0; SILENT_MIN=1.2; FMIN=0.5
NOLOGO=True; DRAMA=True
TARGET={1:12,2:14,3:14,4:14,5:13,6:13,7:14,8:15,9:15,10:14,11:17,12:14,13:14,14:15,15:15,16:17,17:15,18:20,19:20}
SCENES=[
 # ---------- 1 ลูกกลับบ้านแล้ว (ปัจจุบัน ฝนตก โทนเทาน้ำเงิน)
 dict(id='S1 ลูกกลับบ้านแล้ว', g=1, bg='thai_house', tod='overcast', rain=True, look='blue', objs=[('urn',1090)],
  st={KP:dict(x=800,act='hug_floor',prop='frame',face='sad',facing=1,down=1),BK:dict(x=1420,act='sit_floor',face='neutral',facing=-1)}, beats=[
  dict(dur=3.0, cam=('wide',), music='piano'),
  dict(dur=2.4, cam=('close',KP)),
  dict(say=(BK,'{-2,-2}ยาย... | {0,0}แล้วพ่อสิกลับมาอีกตอนไหน?',''), cam=('close',BK), st={BK:dict(face='worry')}, hold=0.6),
  dict(dur=2.6, cam=('ecu',KP), st={KP:dict(face='holdtears',down=0)}),
  dict(say=(NR,'เขาบอกว่าจะกลับมาสร้างบ้านให้แม่ | แต่ไม่มีใครคิดว่า | การกลับบ้านครั้งนี้ | จะเป็นครั้งสุดท้าย',''), cam=('at',820,1880,900,1250), st={KP:dict(face='holdtears',down=1)}, hold=0.5),
  dict(dur=2.0, card='ย้อนกลับไปก่อนเดินทาง', music='hush'),
 ]),
 # ---------- 2 ความฝันของคนจน (แสงอุ่น ฝนรั่ว)
 dict(id='S2 หลังคารั่ว', g=2, bg='leak_room', tod='overcast', look='warm', objs=[('basin',560,300),('basin',1240,240),('basin',1860,350)],
  st={KP:dict(x=700,act='crouch_pick',prop='towel',face='tired',facing=1),Y:dict(x=1550,act='stand',face='worry',facing=-1)}, beats=[
  dict(dur=2.4, cam=('at',1240,1500,1615), music='warm'),
  dict(dur=2.0, cam=('med',KP)),
  dict(dur=1.8, cam=('close',Y)),
  dict(dur=2.2, cam=('insert',Y), over='phonejob', st={Y:dict(act='phone',prop='phone',face='neutral')}),
  dict(say=(Y,'แม่ | อดใจถ่าอีกจักหน่อยเด้อ | ลูกสิไปหาเงินมาสร้างบ้านใหม่ให้',''), cam=('two',KP,Y), st={Y:dict(act='stand',prop=None,face='soft'),KP:dict(act='stand',prop='towel',face='soft')}),
  dict(say=(KP,'{0,0}แม่อยู่แบบนี้ได้ลูก | {-2,-2}ขอให้เจ้าปลอดภัยกะพอแล้ว',''), cam=('close',KP), st={KP:dict(face='worry')}),
  dict(dur=1.8, cam=('close',Y), st={Y:dict(face='happy')}),
  dict(dur=1.8, cam=('at',1240,700,1300), st={Y:dict(face='stern')}),
 ]),
 # ---------- 3 คำสัญญากับลูกสาว
 dict(id='S3 จัดกระเป๋า', g=3, bg='leak_room', tod='night', look='warm', objs=[('suitcase_open',1250)],
  st={Y:dict(x=850,act='crouch_give',prop='shirt',face='neutral',facing=1),BK:dict(x=2250,act='stand',face='worry',facing=-1)}, beats=[
  dict(dur=2.2, cam=('med',Y), music='tender'),
  dict(dur=2.0, cam=('wide',), st={BK:dict(to=1120)}),
  dict(say=(BK,'{0,0}พ่อสิไปไส?',''), cam=('two',Y,BK), st={Y:dict(act='stand',prop=None,face='soft',facing=1),BK:dict(act='hug',face='worry')}, hold=0.5),
  dict(say=(Y,'พ่อสิไปหาเงินมาให้หนูเรียนหนังสือ',''), cam=('close',Y)),
  dict(say=(BK,'{-2,-2}หนูบ่อยากได้หยัง | {-4,-4}หนูอยากให้พ่ออยู่บ้าน',''), cam=('close',BK), st={BK:dict(face='sad')}),
  dict(dur=2.2, cam=('ecu',Y), st={Y:dict(face='holdtears')}),
  dict(dur=2.0, cam=('two',Y,BK), st={Y:dict(act='crouch_hug',face='holdtears'),BK:dict(act='hug',face='sad')}),
  dict(say=(Y,'{-6,-2}พ่อสิรีบกลับมาเด้อ',''), cam=('close',BK), hold=1.0),
 ]),
 # ---------- 4 ออกเดินทางสู่เกาหลี
 dict(id='S4 สนามบิน', g=4, bg='airport', tod='morning', look='warm', objs=[('suitcase',1820)],
  st={KP:dict(x=520,act='wave',face='sad',facing=1),BK:dict(x=860,act='wave',face='worry',facing=1),Y:dict(x=1580,act='wave',face='soft',facing=-1)}, beats=[
  dict(dur=2.4, cam=('wide',), music='hope2'),
  dict(dur=1.8, cam=('close',BK)),
  dict(dur=1.8, cam=('close',Y), st={Y:dict(face='holdtears')}),
 ]),
 dict(id='S4b เครื่องบิน', g=4, bg='sky_travel', tod='morning', cut=True, st={}, beats=[
  dict(dur=2.6, cam=('wide',), fx='plane'),
 ]),
 dict(id='S4c ในเครื่อง', g=4, bg='cabin', tod='morning', cut=True, st={Y:dict(x=950,act='sit',face='neutral',facing=1)}, beats=[
  dict(say=(NR,'สำหรับบางคน | การไปต่างประเทศคือการท่องเที่ยว',''), cam=('at',1300,1300,1300)),
  dict(say=(NR,'แต่สำหรับยอด | มันคือความหวังที่จะเปลี่ยนชีวิตของครอบครัว',''), cam=('insert',Y), over='phonephoto', st={Y:dict(act='phone',prop='phone',face='soft')}),
 ]),
 # ---------- 5 วันแรกในเกาหลี
 dict(id='S5 ห้องพัก', g=5, bg='dorm_s', tod='golden', objs=[('gear',1650)],
  st={DE:dict(x=1450,act='stand',face='neutral',facing=1),Y:dict(x=2200,act='stand',prop='bagw',face='awe',facing=-1)}, beats=[
  dict(dur=2.2, cam=('wide',), st={Y:dict(to=1050,prop=None)}, music='warm'),
  dict(say=(DE,'{0,0}มาใหม่บ้อ? | {0,0}พรุ่งนี้ตื่นแต่เซ้าเด้อ | {-2,0}รถมารับไปสวน',''), cam=('two',Y,DE), st={DE:dict(face='happy',facing=-1)}),
  dict(say=(Y,'{4,2}ได้เลยพี่ | {4,2}งานหนักปานใด๋ผมกะสู้',''), cam=('close',Y), st={Y:dict(face='happy',facing=1)}),
  dict(dur=2.2, cam=('med',Y), st={Y:dict(act='crouch_give',prop='famframe',face='soft',facing=-1,to=820)}),
  dict(dur=2.0, cam=('at',650,2120,650), objs=[('gear',1650),('famphoto',640)], st={Y:dict(act='sit_floor',prop=None,face='soft',facing=-1)}),
 ]),
 # ---------- 6 ตื่นตีสี่
 dict(id='S6 ตีสี่', g=6, bg='dorm_s', tod='predawn', cut=False, objs=[('famphoto',640)],
  st={Y:dict(x=900,act='lie',face='sleepy',z=0.2)}, beats=[
  dict(dur=2.0, cam=('wide',), fx='alarm', label='04:00 น.', music='soft'),
 ]),
 dict(id='S6b เตรียมตัว', g=6, bg='dorm_s', tod='predawn', cut=True, montage=[
     ('dorm_s','predawn',{Y:dict(x=1200,act='phone',prop='toothbrush',face='sleepy')},('med',Y),None),
     ('dorm_s','predawn',{Y:dict(x=1200,act='hold_small',prop='lunchbox',face='neutral')},('med',Y),None),
     ('dorm_s','predawn',{Y:dict(x=1200,act='hold_small',prop='bottle',face='neutral')},('close',Y),None)], mt=1.6,
  st={Y:dict(x=1200,act='stand',face='neutral')}, beats=[
  dict(dur=4.8, keep=True),
 ]),
 dict(id='S6c ดูรูปลูก', g=6, bg='dorm_s', tod='predawn', cut=True, objs=[('famphoto',640)], st={Y:dict(x=1000,act='phone_sit',prop='phone',face='soft',facing=1)}, beats=[
  dict(dur=1.6, cam=('insert',Y), over='phonekid'),
  dict(say=(Y,'{-10,-4}มื้อแรกแล้วเด้อ | {-8,-4}พ่อสิสู้เพื่อหนู',''), cam=('close',Y)),
  dict(dur=1.8, cam=('wide',), fx='lightoff', st={Y:dict(act='stand',prop=None,to=2150,face='neutral')}),
 ]),
 # ---------- 7 รถรับส่งแรงงาน
 dict(id='S7 ถนน', g=7, bg='van_out', tod='dawn', st={}, beats=[
  dict(dur=2.6, cam=('wide',), fx='van', van=(-800,2400), tod_to='morning', music='warm'),
 ]),
 dict(id='S7b ในรถ', g=7, bg='van_in', tod='morning', cut=True, st={W1:dict(x=480,act='sit',face='sleepy'),Y:dict(x=1300,act='sit',face='neutral',facing=1),DE:dict(x=1880,act='sit',face='neutral',facing=-1)}, beats=[
  dict(dur=1.8, cam=('close',W1), fx='van'),
  dict(say=(DE,'{0,0}ช่วงนี้เกาหลีฮ้อนหลายเด้อ | {0,0}ดื่มน้ำบ่อย ๆ | {-2,0}อย่าฝืน',''), cam=('two',Y,DE), fx='van'),
  dict(say=(Y,'{4,2}ผมคนอีสานพี่ | {6,4}เรื่องแดดผมสู้ได้',''), cam=('close',Y), st={Y:dict(face='happy')}, fx='van'),
  dict(dur=2.2, cam=('ecu',DE), st={DE:dict(face='worry')}, fx='van'),
 ]),
 # ---------- 8 เริ่มทำงานกลางแดด
 dict(id='S8 แปลงพริก', g=8, bg='pepper_field', tod='morning', look='hot',
  st={W1:dict(x=420,act='crouch_pick',face='tired',facing=1,z=-0.2),Y:dict(x=1150,act='crouch_pick',face='neutral',facing=1),DE:dict(x=1950,act='crouch_pick',face='neutral',facing=-1,z=-0.1)}, beats=[
  dict(dur=2.6, cam=('wide',), music='work2'),
  dict(dur=2.2, cam=('med',Y)),
  dict(dur=2.2, cam=('wide',), st={Y:dict(act='carry',prop='pepper_basket',to=1600,face='neutral')}),
  dict(say=(NR,'ความฝันที่จะหาเงิน | ทำให้เขาตั้งใจทำงานทุกอย่าง | แต่ร่างกายของคนที่เพิ่งเดินทางมา | ยังต้องใช้เวลาในการปรับตัว',''), cam=('close',Y), tod_to='hot', fx='heat', st={Y:dict(act='wipe_brow',prop=None,face='tired',sweat=0.7)}),
  dict(dur=2.4, cam=('ecu',Y), fx='sweatfall', st={Y:dict(sweat=1.3,face='tired')}),
 ]),
 # ---------- 9 พักกินข้าว
 dict(id='S9 ร่มไม้', g=9, bg='field_shade', tod='hot', look='hot',
  st={Y:dict(x=520,act='eat_floor',prop='rice',face='tired',facing=1,sweat=0.4),DE:dict(x=1000,act='sit_floor',face='neutral',facing=-1),W2:dict(x=1420,act='eat_floor',prop='rice',face='tired',facing=-1)}, beats=[
  dict(dur=2.2, cam=('wide',), music='soft'),
  dict(dur=2.2, cam=('insert',Y), over='lunchbox'),
  dict(say=(DE,'{0,0}มื้อนี้เป็นจั่งได๋ | {0,0}เหนื่อยบ่?',''), cam=('close',DE)),
  dict(say=(Y,'{-6,-2}เมื่อยอยู่พี่ | {-4,0}แต่คิดฮอดหนี้ | {-4,0}คิดฮอดลูก | {-2,0}กะต้องสู้',''), cam=('close',Y), st={Y:dict(face='smile_tired')}),
  dict(dur=2.2, cam=('insert',Y), over='oldhouse', st={Y:dict(act='phone_sit',prop='phone',face='sad')}),
  dict(say=(Y,'{-10,-4}อยากให้แม่ได้นอนบ้านที่ฝนบ่รั่วจักเทื่อ',''), cam=('close',Y), st={Y:dict(face='holdtears')}),
  dict(dur=2.2, cam=('close',DE), st={DE:dict(face='sad',down=1)}),
 ]),
 # ---------- 10 เงินค่าแรงก้อนแรก
 dict(id='S10 นับเงิน', g=10, bg='dorm_s', tod='night', look='warm', objs=[('famphoto',640)],
  st={Y:dict(x=1100,act='read_floor',prop='cash',face='happy',facing=1)}, beats=[
  dict(dur=2.2, cam=('med',Y), music='hope2'),
  dict(dur=2.0, cam=('ecu',Y), st={Y:dict(face='awe')}),
 ]),
 dict(id='S10b ฝันบ้านใหม่', g=10, bg='newhouse', tod='morning', cut=True, dream=True, st={KP:dict(x=950,act='stand',face='happy',facing=1),BK:dict(x=1400,act='wave',face='happy',facing=-1)}, beats=[
  dict(dur=2.6, cam=('wide',)),
  dict(dur=2.0, cam=('two',KP,BK)),
 ]),
 dict(id='S10c', g=10, bg='dorm_s', tod='night', cut=True, look='warm', objs=[('famphoto',640)], st={Y:dict(x=1100,act='read_floor',prop='cash',face='soft',facing=1)}, beats=[
  dict(say=(Y,'{-6,-2}อีกจักหน่อยเด้อแม่ | {-4,0}บ้านหลังใหม่ของเฮา',''), cam=('close',Y)),
  dict(dur=2.0, cam=('insert',Y), st={Y:dict(prop='envelope',face='soft')}),
 ]),
 # ---------- 11 โทรศัพท์ครั้งสุดท้าย (วิดีโอคอล)
 dict(id='S11 วิดีโอคอล', g=11, bg='dorm_s', tod='night', split=[('dorm_s','night',[Y],Y,'เกาหลี'),('leak_room','night',[KP,BK],BK,'บ้านที่อีสาน')],
  st={Y:dict(x=1100,act='phone_sit',prop='phone',face='smile_tired',facing=1),KP:dict(x=1050,act='sit_floor',face='soft',facing=1),BK:dict(x=1380,act='hold_small',prop='drawing',face='happy',facing=-1)}, beats=[
  dict(say=(BK,'{0,2}พ่อ | {2,4}หนูวาดบ้านของเฮาไว้แล้ว!',''), music='tender'),
  dict(dur=2.6, over='drawing'),
  dict(say=(Y,'{-4,0}งามหลายลูก | {-6,-2}เดี๋ยวพ่อสิสร้างให้คือในรูปเลย',''), st={Y:dict(face='smile_tired')}),
  dict(say=(KP,'{0,0}อย่าหักโหมหลายเด้อลูก | {-2,-2}เงินหาเมื่อไหร่กะได้',''), st={KP:dict(face='worry')}),
  dict(say=(Y,'{-6,-2}บ่ต้องห่วงแม่ | {-6,-2}ลูกอยู่ได้',''), st={Y:dict(face='smile_tired')}),
 ]),
 dict(id='S11b', g=11, bg='dorm_s', tod='night', cut=True, objs=[('famphoto',640)], st={Y:dict(x=1100,act='phone_sit',prop='phone',face='tired',facing=1,sweat=0.3)}, beats=[
  dict(dur=2.4, cam=('ecu',Y)),
 ]),
 # ---------- 12 วันที่สามในเกาหลี
 dict(id='S12 วันที่สาม', g=12, bg='dorm_s', tod='dawn', objs=[('famphoto',640)],
  st={Y:dict(x=950,act='sit_floor',face='tired',facing=1,down=1),DE:dict(x=1650,act='stand',face='neutral',facing=-1)}, beats=[
  dict(dur=2.4, cam=('wide',), label='วันที่ 3', music='low'),
  dict(dur=2.2, cam=('close',Y)),
  dict(dur=1.8, cam=('close',DE), st={DE:dict(face='worry')}),
  dict(say=(DE,'{-2,0}ถ้าบ่ไหว | {-2,0}บอกเถ้าแก่เด้อ | {-4,-2}อย่าฝืน',''), cam=('two',Y,DE)),
  dict(dur=1.8, cam=('close',Y), st={Y:dict(face='smile_tired',down=0,nod=True)}),
 ]),
 dict(id='S12b รถ', g=12, bg='van_out', tod='morning', cut=True, st={}, beats=[
  dict(dur=2.2, cam=('wide',), fx='van', van=(-800,2400)),
 ]),
 # ---------- 13 แดดที่ร้อนขึ้นเรื่อย ๆ
 dict(id='S13 แดดร้อน', g=13, bg='pepper_field', tod='hot', look='hot',
  st={Y:dict(x=1100,act='crouch_pick',face='tired',facing=1,sweat=1.0),DE:dict(x=2050,act='crouch_pick',face='neutral',facing=-1,z=-0.1)}, beats=[
  dict(dur=2.2, cam=('wide',), fx='heat', music='tense'),
  dict(dur=2.0, cam=('ecu',Y), fx='heat', st={Y:dict(face='dizzy',sweat=1.4)}),
  dict(dur=2.0, cam=('med',Y), fx='dizzy', objs=[('basket',1380)], st={Y:dict(act='hold_head',face='dizzy')}),
  dict(say=(Y,'{-16,-6}พี่เดช... | {-14,-8}ผมมึนหัวหลาย',''), cam=('close',Y), fx='heat', objs=[('basket',1380)]),
  dict(dur=1.6, cam=('wide',), objs=[('basket',1380)], st={DE:dict(act='stand',to=1500,face='shock')}),
  dict(say=(DE,'{6,4}หยุดงานก่อนยอด | {8,6}มานั่งพักตรงฮ่ม!',''), cam=('two',Y,DE), objs=[('basket',1380)], st={DE:dict(act='support',facing=-1,face='worry')}),
 ]),
 # ---------- 14 ช่วงเวลาฉุกเฉิน (ไม่แสดงภาพรุนแรง)
 dict(id='S14 ฉุกเฉิน', g=14, bg='pepper_field', tod='hot', look='hot', cut=True,
  st={Y:dict(x=1100,act='stand',face='dizzy',facing=1,sweat=1.4),DE:dict(x=1500,act='support',face='worry',facing=-1)}, beats=[
  dict(dur=2.0, cam=('close',Y), fx='dizzy'),
  dict(dur=1.6, cam=('close',Y), fx='blackout', music='hush', st={Y:dict(face='faint')}),
 ]),
 dict(id='S14b ร่มไม้', g=14, bg='field_shade', tod='hot', cut=True,
  st={Y:dict(x=1000,act='slump',face='faint',facing=1,sweat=1.0),DE:dict(x=1360,act='crouch_give',prop='towel',face='shock',facing=-1),W1:dict(x=680,act='crouch_give',prop='bottle',face='worry',facing=1)}, beats=[
  dict(dur=2.0, cam=('wide',), music='tense'),
  dict(say=(DE,'{12,8}ยอด! | {14,10}ได้ยินพี่บ่! | {14,10}ยอด!',''), cam=('close',DE)),
  dict(dur=2.2, cam=('med',DE), label='โทรแจ้งเหตุฉุกเฉิน 119', st={DE:dict(act='phone',prop='phone',face='worry',x=1480)}),
  dict(dur=2.2, cam=('two',W1,Y), st={HN:dict(x=2300,to=1750,act='stand',face='shock',facing=-1,vis=True,z=-0.25)}),
 ]),
 dict(id='S14c รถพยาบาล', g=14, bg='van_out', tod='noon', cut=True, st={}, beats=[
  dict(dur=2.6, cam=('wide',), fx='ambulance'),
 ]),
 # ---------- 15 ห้องพักที่ไม่มีเจ้าของกลับมา (ไม่มีบทพูด เปียโนเบา ๆ)
 dict(id='S15 ห้องว่าง', g=15, bg='dorm_s', tod='golden', look='blue', objs=[('table_items',1050)],
  st={DE:dict(x=2250,act='stand',face='sad',facing=-1)}, beats=[
  dict(dur=2.4, cam=('wide',), st={DE:dict(to=1650)}, music='piano'),
  dict(dur=2.2, cam=('at',600,2150,900,900)),
  dict(dur=2.6, cam=('at',1050,2120,950)),
  dict(dur=3.0, cam=('at',1050,2120,950), over='phonemsg'),
  dict(dur=2.6, cam=('ecu',DE), st={DE:dict(face='holdtears')}),
  dict(dur=2.2, cam=('med',DE), st={DE:dict(act='cover',face='cry')}),
 ]),
 # ---------- 16 ข่าวร้ายจากต่างแดน
 dict(id='S16 ครัว', g=16, bg='thai_kitchen', tod='afternoon', look='warm', objs=[('stove',1650)],
  st={KP:dict(x=1250,act='crouch_pick',prop='ladle',face='soft',facing=1)}, beats=[
  dict(dur=2.2, cam=('wide',), music='soft'),
  dict(dur=1.8, cam=('med',KP), fx='ring', st={KP:dict(face='puzzled')}),
  dict(dur=1.8, cam=('med',KP), over='callin', fx='ring', st={KP:dict(act='stand',prop=None,face='happy')}),
  dict(say=(KP,'{2,4}เลิกงานแล้วบ้อลูก?',''), cam=('close',KP), st={KP:dict(act='phone',prop='phone',face='happy')}),
  dict(dur=1.6, cam=('ecu',KP), music='hush', st={KP:dict(face='neutral')}),
  dict(say=(DE,'{-4,-2}แม่ครับ... | {-6,-2}ผมมีเรื่องของยอดสิแจ้งแม่',''), tel=True, cam=('ecu',KP), st={KP:dict(face='blank')}),
  dict(dur=2.4, cam=('ecu',KP), music='piano', look='gray', st={KP:dict(face='worry')}),
  dict(dur=2.4, cam=('ecu',KP), look='gray', st={KP:dict(face='holdtears')}),
  dict(dur=1.8, cam=('med',KP), look='gray', fx='phonedrop', who=KP, st={KP:dict(act='tremble',prop=None,face='cry')}),
  dict(dur=2.6, cam=('wide',), look='blue', st={KP:dict(act='cover_floor',face='cry'),RL:dict(x=2300,to=1600,act='support',face='sad',facing=-1,vis=True)}),
 ]),
 # ---------- 17 ลูกสาวยังคงรอพ่อ
 dict(id='S17 รอพ่อ', g=17, bg='thai_house', tod='overcast', look='blue', objs=[('paper',1380)],
  st={KP:dict(x=780,act='sit_floor',face='sad',facing=1),BK:dict(x=1180,act='write_floor',face='happy',facing=1)}, beats=[
  dict(dur=2.4, cam=('wide',), music='piano'),
  dict(dur=2.2, cam=('at',1380,2250,800), over='drawing'),
  dict(say=(BK,'{-2,-2}ยาย | {0,0}พ่อสิกลับมาสร้างบ้านให้เฮามื้อได๋?',''), cam=('close',BK), st={BK:dict(facing=-1)}),
  dict(dur=2.4, cam=('ecu',KP), st={KP:dict(face='holdtears')}),
  dict(dur=2.4, cam=('two',KP,BK), st={KP:dict(act='hug_floor',face='holdtears',x=900),BK:dict(act='sit_floor',face='neutral',facing=-1)}),
  dict(dur=3.0, cam=('two',KP,BK), over='drawing_zoom'),
 ]),
 # ---------- 18 การกลับบ้านครั้งสุดท้าย
 dict(id='S18 กลับบ้าน', g=18, bg='thai_house', tod='overcast', look='blue', objs=[('shrine',1200)],
  st={KP:dict(x=600,act='bow',face='sad',facing=1),BK:dict(x=1750,act='stand',prop='drawing',face='neutral',facing=-1)}, beats=[
  dict(dur=2.6, cam=('wide',), label='หลายวันต่อมา', music='piano'),
  dict(dur=2.2, cam=('at',1160,1880,850)),
  dict(dur=2.2, cam=('med',BK), st={BK:dict(act='hold_small',to=1550)}),
  dict(dur=2.0, cam=('at',1300,1950,900), objs=[('shrine_d',1200)], st={BK:dict(act='stand',prop=None,face='sad')}),
  dict(say=(KP,'{-4,0}แม่บ่ได้อยากได้บ้านใหม่ดอกลูก... | {-6,-2}แม่อยากได้ลูกคืนมา',''), cam=('close',KP), objs=[('shrine_d',1200)], st={KP:dict(act='hug_floor',prop='frame',face='cry')}, hold=1.2),
 ]),
 dict(id='S18b ความทรงจำ', g=18, bg='home_table', tod='afternoon', cut=True, montage=[
     ('home_table','afternoon',{Y:dict(x=1000,act='eat_floor',prop='rice',face='happy',facing=1),KP:dict(x=1500,act='eat_floor',prop='rice',face='happy',facing=-1)},('two',Y,KP),'memory'),
     ('thai_house','afternoon',{Y:dict(x=1000,act='laugh',face='laugh',facing=1),BK:dict(x=1400,act='laugh',face='laugh',facing=-1)},('two',Y,BK),'memory'),
     ('airport','morning',{Y:dict(x=1300,act='wave',face='soft',facing=-1)},('close',Y),'memory')], mt=2.2,
  st={Y:dict(x=1000,act='stand',face='happy')}, beats=[
  dict(dur=6.6, keep=True),
 ]),
 dict(id='S18c', g=18, bg='thai_house', tod='overcast', look='blue', cut=True, objs=[('shrine_d',1200)], st={KP:dict(x=600,act='hug_floor',prop='frame',face='cry',facing=1)}, beats=[
  dict(dur=2.4, cam=('ecu',KP)),
 ]),
 # ---------- 19 ข้อคิดถึงคนที่ยังมีโอกาสกลับบ้าน
 dict(id='S19 ข้อคิด', g=19, bg='thai_house', tod='sunset', look='dusk', objs=[('shrine_d',1700)],
  st={KP:dict(x=850,act='sit_floor',face='sad',facing=1,z=-0.1),BK:dict(x=1150,act='sit_floor',face='neutral',facing=-1,z=-0.1)}, beats=[
  dict(say=(NR,'หลายคนเดินทางไปต่างประเทศ | เพราะอยากให้คนที่บ้านมีชีวิตที่ดีขึ้น',''), cam=('wide',), music='piano'),
  dict(say=(NR,'แต่อย่าลืมว่า | สิ่งที่ครอบครัวต้องการมากกว่าเงิน | คือการได้เห็นคนที่เขารักกลับบ้านอย่างปลอดภัย',''), cam=('two',KP,BK), fx='fadeout', hold=1.2),
  dict(dur=9.0, endcard3=True),
 ]),
]
VOICES={'yod':('th-TH-NiwatNeural',-2,0),'dech':('th-TH-NiwatNeural',-6,-20),'kp':('th-TH-PremwadeeNeural',-12,-30),'bk':('th-TH-PremwadeeNeural',2,42),
        'nar':('th-TH-PremwadeeNeural',-10,-6)}
EQ={'yod':'highpass=f=80','dech':'highpass=f=70,equalizer=f=180:t=q:w=1:g=2','kp':'highpass=f=110,lowpass=f=7500,equalizer=f=900:t=q:w=1:g=2','bk':'highpass=f=140',
    'nar':'highpass=f=90,equalizer=f=220:t=q:w=1:g=1.5'}
