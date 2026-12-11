// ตัวละคร 3D แยกส่วน: สะโพก ลำตัว ศีรษะ แขน(ต้นแขน/ปลายแขน) ขา(ต้นขา/หน้าแข้ง) ตา คิ้ว ปาก — ขยับได้ทุกเฟรม
import * as THREE from 'three';
export const SPECS={
 boy:{skin:0x96624a,hair:0x181210,hs:'wavy',top:0xec7828,pants:0x232328,shoes:0x463228,build:0.86,h:1.0,nose:'big',stache:true,sleeve:'long'},
 noi:{skin:0xc6926c,hair:0x1e1616,hs:'short',top:0x8c50aa,pants:0x464650,shoes:0x5a3c3c,build:1.25,h:0.93,glasses:true,sleeve:'long'},
 tum:{skin:0xe8c4a0,hair:0x28201e,hs:'buzz',top:0x46a050,pants:0x6e553c,shoes:0x3c3c3c,build:1.35,h:0.95,nose:'round',sleepy:true,sleeve:'short'},
 prae:{skin:0xb8805c,hair:0x1c1414,hs:'pony',top:0x3caab4,pants:0x283250,shoes:0xe6e6eb,build:0.9,h:0.9,sleeve:'long'},
 wife:{skin:0xe4be9c,hair:0x372d2d,hs:'perm',top:0xeb82a0,pants:0x5a506e,shoes:0x78505a,build:1.1,h:0.86,wrinkles:true,visor:true,sleeve:'long'},
 kim:{skin:0xe2ba96,hair:0xaaa6a0,hs:'gray',top:0xf5f2eb,vest:0x23325a,pants:0x96875f,shoes:0x503c2d,build:1.0,h:0.97,wrinkles:true,hat:true,sleeve:'long'},
};
let GRAD=null;
function gradMap(){ if(GRAD) return GRAD; const d=new Uint8Array([90,170,255]); GRAD=new THREE.DataTexture(d,3,1,THREE.RedFormat); GRAD.minFilter=GRAD.magFilter=THREE.NearestFilter; GRAD.needsUpdate=true; return GRAD; }
const OUTLINE=new THREE.MeshBasicMaterial({color:0x221418,side:THREE.BackSide});
export function toon(c){ return new THREE.MeshToonMaterial({color:c,gradientMap:gradMap()}); }
function mesh(geo,mat,outline=0.025){ const g=new THREE.Group(); const m=new THREE.Mesh(geo,mat); m.castShadow=true; g.add(m);
  if(outline){ const o=new THREE.Mesh(geo,OUTLINE); o.scale.setScalar(1+outline*3); g.add(o);} g.userData.m=m; return g; }
function capsule(r,len,mat,ol=0.03){ const geo=new THREE.CapsuleGeometry(r,len,6,12); geo.translate(0,-len/2-r*0.3,0); const g=new THREE.Group(); const m=new THREE.Mesh(geo,mat); m.castShadow=true; g.add(m);
  const o=new THREE.Mesh(geo,OUTLINE); const k=(r+0.011)/r; o.scale.set(k,1+0.02/(len+r),k); g.add(o); return g; }
export function buildChar(who){
  const S=SPECS[who], H=S.h, P={}; const root=new THREE.Group(); root.scale.setScalar(H);
  const skin=toon(S.skin), top=toon(S.top), pants=toon(S.pants), shoes=toon(S.shoes), hair=toon(S.hair), dark=new THREE.MeshBasicMaterial({color:0x281418});
  const bw=0.17*S.build;
  const hips=new THREE.Group(); hips.position.y=0.58; root.add(hips); P.hips=hips;
  for(const side of [-1,1]){
    const th=capsule(0.075*Math.min(1.25,S.build),0.2,pants); th.position.set(side*bw*0.55,0,0); hips.add(th);
    const sh=capsule(0.065*Math.min(1.25,S.build),0.2,pants); sh.position.y=-0.29; th.add(sh);
    const ft=mesh(new THREE.BoxGeometry(0.13,0.07,0.22),shoes,0.02); ft.position.set(0,-0.29,0.04); sh.add(ft);
    P[side<0?'lTh':'rTh']=th; P[side<0?'lSh':'rSh']=sh;
  }
  const torso=new THREE.Group(); hips.add(torso); P.torso=torso;
  const tgeo=new THREE.CapsuleGeometry(bw,0.3,6,14); tgeo.translate(0,0.3,0); const tb=mesh(tgeo,top,0.012); tb.scale.set(1,1,0.72); torso.add(tb);
  if(S.vest){ const vg=new THREE.CapsuleGeometry(bw*1.03,0.27,6,14,); vg.translate(0,0.24,0); const v=new THREE.Mesh(vg,toon(S.vest)); v.scale.set(1,1,0.74); 
    const cut=new THREE.Mesh(new THREE.BoxGeometry(bw*0.5,0.6,0.05),top); cut.position.set(0,0.3,bw*0.73); torso.add(v); torso.add(cut);}
  const hp=mesh(new THREE.SphereGeometry(bw*1.02,16,12),pants,0.012); hp.scale.set(1,0.75,0.74); hp.position.y=0.04; torso.add(hp);
  const belt=new THREE.Mesh(new THREE.CylinderGeometry(bw*1.02,bw*1.02,0.04,16),toon(0x3a2a20)); belt.scale.z=0.74; belt.position.y=0.11; torso.add(belt);
  // arms
  for(const side of [-1,1]){
    const sl=S.sleeve==='long'?top:skin;
    const up=capsule(0.055,0.17,sl); up.position.set(side*(bw+0.04),0.47,0); torso.add(up);
    if(S.sleeve==='short'){ const s=mesh(new THREE.SphereGeometry(0.075,12,10),top,0.02); s.position.y=-0.03; up.add(s); }
    const fo=capsule(0.048,0.15,sl); fo.position.y=-0.25; up.add(fo);
    const hand=mesh(new THREE.SphereGeometry(0.055,12,10),skin,0.02); hand.position.y=-0.24; fo.add(hand);
    const slot=new THREE.Group(); slot.position.set(0,-0.3,0.03); fo.add(slot);
    P[side<0?'lUp':'rUp']=up; P[side<0?'lFo':'rFo']=fo; P[side<0?'lSlot':'rSlot']=slot;
  }
  // head
  const neck=new THREE.Group(); neck.position.y=0.56; torso.add(neck); P.neck=neck;
  const nk=new THREE.Mesh(new THREE.CylinderGeometry(0.05,0.06,0.08,10),skin); neck.add(nk);
  const head=new THREE.Group(); head.position.y=0.3; neck.add(head); P.head=head;
  const R=0.27; const hb=mesh(new THREE.SphereGeometry(R,28,22),skin,0.01); hb.scale.set(1,0.98,0.94); head.add(hb);
  for(const side of [-1,1]){ const e=mesh(new THREE.SphereGeometry(0.05,10,8),skin,0.02); e.position.set(side*R*0.95,-0.01,0); e.scale.set(0.5,1,1); head.add(e); }
  // hair
  const hs=S.hs;
  if(hs==='wavy'||hs==='perm'){ const n=hs==='wavy'?26:30; for(let i=0;i<n;i++){ const a=i/n*Math.PI*2, b=0.2+0.55*((i*7)%5)/5;
      const s=new THREE.Mesh(new THREE.SphereGeometry(hs==='wavy'?0.09:0.085,10,8),hair); s.position.set(Math.cos(a)*R*Math.cos(b*1.2)*0.98,R*(0.25+0.65*Math.sin(b*1.9)),Math.sin(a)*R*0.9*Math.cos(b)); if(s.position.z>R*0.55&&s.position.y<R*0.55) continue; head.add(s);} 
    const cap=new THREE.Mesh(new THREE.SphereGeometry(R*1.03,24,16,0,Math.PI*2,0,Math.PI*0.42),hair); cap.rotation.x=-0.25; head.add(cap); }
  if(hs==='short'){ const cap=mesh(new THREE.SphereGeometry(R*1.08,24,16,0,Math.PI*2,0,Math.PI*0.62),hair,0.008); cap.rotation.x=-0.45; head.add(cap);
    const fr=new THREE.Mesh(new THREE.SphereGeometry(R*1.06,24,10,-Math.PI*0.35,Math.PI*0.7,Math.PI*0.18,Math.PI*0.17),hair); head.add(fr); }
  if(hs==='buzz'){ const cap=new THREE.Mesh(new THREE.SphereGeometry(R*1.01,24,16,0,Math.PI*2,0,Math.PI*0.4),toon(0x6a5a52)); cap.rotation.x=-0.2; head.add(cap); }
  if(hs==='gray'){ const cap=new THREE.Mesh(new THREE.SphereGeometry(R*1.02,24,16,0,Math.PI*2,0,Math.PI*0.36),hair); cap.rotation.x=-0.3; head.add(cap);
    for(const side of [-1,1]){ const s=new THREE.Mesh(new THREE.SphereGeometry(0.1,10,8),hair); s.position.set(side*R*0.85,0.04,-0.05); s.scale.set(0.5,1,1); head.add(s);} }
  if(hs==='pony'){ const cap=mesh(new THREE.SphereGeometry(R*1.05,24,16,0,Math.PI*2,0,Math.PI*0.5),hair,0.008); cap.rotation.x=-0.35; head.add(cap);
    const pt=new THREE.Group(); pt.position.set(0,0.12,-R*0.95); head.add(pt); const tail=capsule(0.07,0.18,hair); tail.rotation.x=0.5; pt.add(tail); P.pony=pt;
    const tie=new THREE.Mesh(new THREE.TorusGeometry(0.05,0.018,8,14),toon(0xe65060)); tie.position.set(0,0.12,-R*0.95); head.add(tie); }
  if(S.hat){ const b=mesh(new THREE.CylinderGeometry(R*1.9,R*1.9,0.02,28),toon(0xd7be78),0.01); b.position.y=R*0.55; head.add(b);
    const c=mesh(new THREE.CylinderGeometry(R*0.85,R*1.0,0.2,24),toon(0xe1c882),0.01); c.position.y=R*0.72; head.add(c);
    const band=new THREE.Mesh(new THREE.CylinderGeometry(R*1.01,R*1.01,0.05,24),toon(0x782828)); band.position.y=R*0.65; head.add(band); }
  if(S.visor){ const band=new THREE.Mesh(new THREE.TorusGeometry(R*1.0,0.03,8,28),toon(0xffffff)); band.rotation.x=Math.PI/2; band.position.y=R*0.45; head.add(band);
    const brim=mesh(new THREE.CylinderGeometry(R*0.9,R*0.9,0.02,20,1,false,-Math.PI/2,Math.PI),toon(0xf05a78),0.01); brim.position.set(0,R*0.45,R*0.45); head.add(brim); }
  // face
  const F=new THREE.Group(); head.add(F); P.face=F; const fz=R*0.9;
  const white=new THREE.MeshBasicMaterial({color:0xffffff}), pupilM=new THREE.MeshBasicMaterial({color:0x2a1a14});
  P.eyes=[];P.pupils=[];P.brows=[];
  for(const side of [-1,1]){
    const eg=new THREE.Group(); eg.position.set(side*0.095,0.0,fz-0.02); F.add(eg);
    const ew=new THREE.Mesh(new THREE.SphereGeometry(0.052,16,12),white); ew.scale.set(0.9,1.15,0.45); eg.add(ew);
    const eo=new THREE.Mesh(new THREE.SphereGeometry(0.052,16,12),dark); eo.scale.set(0.98,1.24,0.4); eo.position.z=-0.006; eg.add(eo);
    const pu=new THREE.Group(); pu.position.z=0.022; eg.add(pu);
    const ir=new THREE.Mesh(new THREE.SphereGeometry(0.03,12,10),toon(0x5a3a28)); ir.scale.set(1,1.2,0.4); pu.add(ir);
    const pp=new THREE.Mesh(new THREE.SphereGeometry(0.018,10,8),pupilM); pp.scale.set(1,1.2,0.4); pp.position.z=0.006; pu.add(pp);
    const hl=new THREE.Mesh(new THREE.SphereGeometry(0.008,8,6),white); hl.position.set(0.01,0.014,0.014); pu.add(hl);
    P.eyes.push(eg); P.pupils.push(pu);
    const br=new THREE.Mesh(new THREE.BoxGeometry(0.08,0.016,0.02),toon(hs==='gray'?0x8a8680:0x1a1210)); br.position.set(side*0.095,0.085,fz); F.add(br); P.brows.push(br);
    if(S.glasses){ const ring=new THREE.Mesh(new THREE.TorusGeometry(0.065,0.011,6,20),dark); ring.position.set(side*0.1,0,fz+0.03); F.add(ring); }
    const ch=new THREE.Mesh(new THREE.SphereGeometry(0.04,10,8),new THREE.MeshBasicMaterial({color:who==='boy'?0xaa5a46:0xeb8c82,transparent:true,opacity:0.65})); ch.scale.set(1,0.55,0.3); ch.position.set(side*0.16,-0.08,fz-0.03); F.add(ch);
    if(S.wrinkles){ const w=new THREE.Mesh(new THREE.TorusGeometry(0.04,0.004,4,10,Math.PI*0.7),dark); w.position.set(side*0.17,0.0,fz-0.04); w.rotation.z=side>0?-0.3:Math.PI+0.3; F.add(w);}
  }
  if(S.glasses){ const br=new THREE.Mesh(new THREE.BoxGeometry(0.06,0.01,0.01),dark); br.position.set(0,0,fz+0.03); F.add(br); }
  const nose=mesh(new THREE.SphereGeometry(S.nose==='big'?0.045:(S.nose==='round'?0.032:0.022),12,10),skin,0.03); nose.position.set(0,-0.06,fz+0.02); F.add(nose);
  if(S.stache){ const st=new THREE.Mesh(new THREE.TorusGeometry(0.05,0.008,6,14,Math.PI),dark); st.position.set(0,-0.115,fz); st.rotation.z=0; F.add(st); }
  const mouth=new THREE.Mesh(new THREE.SphereGeometry(0.05,16,12),new THREE.MeshBasicMaterial({color:0x5a1e23})); mouth.position.set(0,-0.15,fz-0.03); F.add(mouth); P.mouth=mouth;
  const tongue=new THREE.Mesh(new THREE.SphereGeometry(0.025,10,8),new THREE.MeshBasicMaterial({color:0xdc6470})); tongue.position.set(0,-0.025,0.03); mouth.add(tongue);
  const smile=new THREE.Mesh(new THREE.TorusGeometry(0.045,0.009,6,16,Math.PI),dark); smile.rotation.z=Math.PI; smile.position.set(0,-0.13,fz); F.add(smile); P.smile=smile;
  const line=new THREE.Mesh(new THREE.BoxGeometry(0.06,0.01,0.01),dark); line.position.set(0,-0.15,fz+0.005); F.add(line); P.mline=line;
  const sweat=new THREE.Mesh(new THREE.SphereGeometry(0.035,10,8),new THREE.MeshBasicMaterial({color:0x96d2fa})); sweat.scale.set(0.8,1.3,0.6); sweat.position.set(R*0.85,0.12,R*0.4); head.add(sweat); P.sweat=sweat;
  root.userData={P,S,who}; return root;
}
// ท่าทาง (พอร์ตจากเวอร์ชัน 2D)
export function pose(ch,o){
  const {P,S}=ch.userData; const TAU=Math.PI*2; const t=o.t, act=o.act||'stand', ph=o.phase||0, g=o.gest||0;
  const seed=(o.seed||0);
  let sway=Math.sin(t*0.9+seed*6)*0.012, lean=0, la=0.08+0.04*Math.sin(t*1.1+seed), ra=0.08+0.04*Math.sin(t*1.1+seed+1.5), lel=0.22, rel=0.22;
  let th=[0,0], kn=[0.05,0.05], hipY=0.58, sit=(act==='sit'||act==='sleep_sit');
  if(act==='walk'||act==='run'){ const run=act==='run', A=run?0.62:0.36, K=run?1.3:0.7;
    [0,0.5].forEach((off,i)=>{ const p=(ph+off)%1; th[i]=A*Math.sin(TAU*p); kn[i]=0.06+K*Math.pow(Math.max(0,Math.cos(TAU*p)),2); });
    lean=run?0.18:0.07; sway=0; la=-0.75*th[0]*(run?1.6:1); ra=-0.75*th[1]*(run?1.6:1);
    lel=0.3+0.35*Math.max(0,-Math.sin(TAU*ph))+(run?0.9:0); rel=0.3+0.35*Math.max(0,Math.sin(TAU*ph))+(run?0.9:0);
    const L=0.29; let low=0; for(let i=0;i<2;i++){ const y=L*Math.cos(th[i])+L*Math.cos(th[i]-kn[i]); low=Math.max(low,y);} hipY=low+0.04;
  }
  else if(act==='bow'){ lean=0.55; la=ra=0.35; lel=rel=0.1; }
  else if(act==='wave'){ ra=-2.6+0.35*Math.sin(t*10); rel=-0.4; }
  else if(act==='pick'){ ra=-2.5+0.22*Math.sin(t*6); rel=-0.5+0.35*Math.sin(t*6); la=-0.7; lel=-1.3; lean=-0.05; }
  else if(act==='eat'){ ra=-0.9+0.35*Math.max(0,Math.sin(t*4)); rel=-2.3+0.3*Math.max(0,Math.sin(t*4)); la=-0.5; lel=-1.2; }
  else if(act==='hold'){ la=ra=-0.75; lel=rel=-1.15; lean=0.03; }
  else if(act==='point'){ ra=-1.45; rel=-0.1; la=0.15; }
  else if(act==='stretch'){ la=-2.9+0.1*Math.sin(t*3); ra=-2.9+0.1*Math.sin(t*3+1); lel=rel=-0.1; lean=-0.08; }
  else if(act==='sleep_sit'){ // หลับคาที่นั่ง: มือวางบนตัก ไหล่ห้อย ศีรษะค่อยๆ ตก แล้วสะดุ้งขึ้น
    const cyc=(t*0.23+seed)%1, drop=cyc<0.9?cyc/0.9:1-(cyc-0.9)/0.1*1; lean=0.1+0.06*drop;
    const br=Math.sin(t*1.6+seed)*0.03; la=-0.55+br; ra=-0.5+br; lel=1.05; rel=1.1; }
  else if(act==='lie'){ // นอนตะแคงบนฟูก: แขนล่างหนุนหัว แขนบนพาดลำตัว ขางอสบายๆ
    const br=Math.sin(t*1.5+seed)*0.025; la=-2.75; lel=1.9; ra=-0.55+br; rel=0.5+br; lean=0.05; }
  let nod=0;
  if(g>0.05&&(act==='stand'||act==='sit')){ ra=-0.35-0.75*g+0.15*Math.sin(t*5); rel=-0.9-0.4*g; if(g>0.5){la=-0.2-0.4*g; lel=-0.7;} nod=0.06*g*Math.sin(t*7); }
  const breathe=Math.sin(t*2.2+seed)*0.006;
  if(sit){ hipY=0.42; th=[1.45,1.45]; kn=[1.5,1.5]; }
  if(act==='lie'){ th=[0.55,0.35]; kn=[0.8,0.55]; sway=0; }
  P.hips.position.set(sway,hipY,0);
  P.lTh.rotation.x=-th[0]; P.rTh.rotation.x=-th[1]; P.lSh.rotation.x=kn[0]; P.rSh.rotation.x=kn[1];
  P.torso.rotation.x=lean; P.torso.scale.y=1+breathe;
  P.lUp.rotation.set(la,0,-0.12); P.rUp.rotation.set(ra,0,0.12);
  P.lFo.rotation.x=-Math.abs(lel); P.rFo.rotation.x=-Math.abs(rel);
  let headDrop=0; if(act==='sleep_sit'){ const cyc=(t*0.23+seed)%1; headDrop=cyc<0.9?0.15+0.45*(cyc/0.9):0.6*(1-(cyc-0.9)/0.1); }
  P.neck.rotation.x=-lean*0.4+nod+headDrop; P.neck.rotation.z=(act==='sleep_sit'?0.18:(act==='lie'?-0.15:0));
  ch.userData.lying=act==='lie';
  if(P.pony) P.pony.rotation.z=Math.sin(t*3)*0.25;
  // face
  const face=o.face||'normal', blink=o.blink, m=o.mouth||0;
  let eyeY=1, eyeS=1, puS=1, browY=0.085, browR=0;
  if(face==='shock'){ eyeS=1.45; puS=0.5; browY=0.12; }
  if(face==='happy'||face==='laugh'){ eyeY=0.18; }
  if(face==='sleepy'||(S.sleepy&&face==='normal')){ eyeY=face==='sleepy'?0.15:0.55; }
  if(face==='angry'){ browR=0.35; } if(face==='worry'||face==='sad'){ browR=-0.3; }
  if(blink) eyeY=0.08;
  P.eyes.forEach((e,i)=>{ e.scale.set(eyeS,eyeS*eyeY,1); }); P.pupils.forEach(p=>{ p.scale.setScalar(puS); p.position.x=(o.look||0)*0.012; });
  P.brows.forEach((b,i)=>{ b.position.y=browY; b.rotation.z=(i===0?-1:1)*browR; });
  const open=face==='shock'?0.9+0.3*m:(m>0.08?0.25+0.75*Math.min(1,m):0);
  P.mouth.visible=open>0; P.mouth.scale.set(face==='laugh'?1.15:0.85,0.2+open*0.9,0.4);
  P.smile.visible=!P.mouth.visible&&(face==='happy'||face==='laugh'); P.mline.visible=!P.mouth.visible&&!P.smile.visible;
  P.sweat.visible=(face==='shock'||face==='worry');
}
