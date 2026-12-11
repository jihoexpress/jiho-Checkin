// ตัวละครมนุษย์ 3D แบบกึ่งสมจริง: โครงกระดูก + IK แขน/ขา + ใบหน้าที่แสดงอารมณ์ได้ (หนังตา คิ้วใน/นอก กราม มุมปาก แก้ม จมูก น้ำตา เหงื่อ)
import * as THREE from 'three';
import {headGeometry,faceMaterial,shapeUnit,MORPHS,MOUTH_Y} from './face.js';
const TAU=Math.PI*2;
export const SPECS={
 ek:  {h:1.0,  build:1.12, skin:'#8a5a3e', hair:'#141010', hs:'crop', lip:'#7a4a3e', iris:'#5a3a22', top:'#4a4e56', top2:null, pants:'#2e3a4a', shoes:'#2a2a2a', boots:true, stubble:0.6, age:0.25, scar:true, male:true, sleeves:'long', pattern:'plain'},
 fon: {h:0.93, build:0.95, skin:'#b07c5c', hair:'#151111', hs:'pony', lip:'#9a5a52', iris:'#5a3a22', top:'#d9a3ae', pants:'#3a3a48', shoes:'#e2e2e6', boots:false, stubble:0, age:0.15, scarf:'#e8c24a', male:false, sleeves:'long', pattern:'plain'},
 tong:{h:0.99, build:1.05, skin:'#7a4c34', hair:'#121010', hs:'buzz', lip:'#6a3c32', iris:'#4a301c', top:'#c8462e', top2:'#f0f0f0', pants:'#3a3a32', shoes:'#2a2a2a', boots:true, stubble:0.9, age:0.35, cap:'#1e3a6e', male:true, sleeves:'short', pattern:'jersey', stache:true},
 kim: {h:0.96, build:1.0, skin:'#d8ae8a', hair:'#d8d4cc', hs:'gray', lip:'#a87060', iris:'#4a3220', top:'#ece9e2', vest:'#1f2c4e', pants:'#7a6e52', shoes:'#4a3a2a', boots:true, stubble:0.08, age:0.9, hat:true, male:true, sleeves:'long', pattern:'plain'},
 bua: {h:0.88, build:1.05, skin:'#9c6a4c', hair:'#a8a4a0', hs:'bun', lip:'#7a4a42', iris:'#4a3220', top:'#6a8e5e', pants:'#4a3a5a', shoes:'#5a4a3a', boots:false, stubble:0, age:1.0, male:false, sleeves:'long', pattern:'floral'},
 phum:{h:0.68, build:0.9, skin:'#946246', hair:'#121010', hs:'buzz', lip:'#9a5a4a', iris:'#4a2e1a', top:'#f2f2f0', pants:'#2a3a6a', shoes:'#e8e8e8', boots:false, stubble:0, age:0, child:true, male:true, sleeves:'short', pattern:'plain'},
 w1:  {h:0.92, build:1.0, skin:'#a2704e', hair:'#1a1414', hs:'short_f', lip:'#8a5048', iris:'#4a301c', top:'#5a7a9a', pants:'#3a3a3a', shoes:'#2a2a2a', boots:true, stubble:0, age:0.4, male:false, sleeves:'long', pattern:'plain', scarf:'#8a5aa0'},
 w2:  {h:0.98, build:1.1, skin:'#7e5038', hair:'#181212', hs:'crop', lip:'#6a3c32', iris:'#4a301c', top:'#6a7a4a', pants:'#2e2e34', shoes:'#2a2a2a', boots:true, stubble:0.7, age:0.5, male:true, sleeves:'long', pattern:'plain', capF:'#c8b48a'},
};
// ---------- procedural textures
function rnd(s){ return ()=>{ s=(s*16807)%2147483647; return (s-1)/2147483646; }; }
function canvas(w,h){ const c=document.createElement('canvas'); c.width=w; c.height=h; return c; }
function hex2rgb(h){ const n=parseInt(h.slice(1),16); return [(n>>16)&255,(n>>8)&255,n&255]; }
function skinTex(S,seed){ const W=512,Hh=256, c=canvas(W,Hh), g=c.getContext('2d'); const r=rnd(seed), [R,G,B]=hex2rgb(S.skin);
  g.fillStyle=S.skin; g.fillRect(0,0,W,Hh); const im=g.getImageData(0,0,W,Hh), d=im.data;
  for(let i=0;i<W*Hh;i++){ const n=(r()-0.5)*14; d[i*4]+=n; d[i*4+1]+=n*0.9; d[i*4+2]+=n*0.8; } g.putImageData(im,0,0);
  const fx=0.25*W; // หน้า
  const blob=(x,y,rx,ry,col,a)=>{ g.save(); g.globalAlpha=a; const gr=g.createRadialGradient(x,y,0,x,y,Math.max(rx,ry)); gr.addColorStop(0,col); gr.addColorStop(1,'rgba(0,0,0,0)'); g.fillStyle=gr; g.translate(x,y); g.scale(rx/Math.max(rx,ry),ry/Math.max(rx,ry)); g.translate(-x,-y); g.beginPath(); g.arc(x,y,Math.max(rx,ry),0,TAU); g.fill(); g.restore(); };
  blob(fx-36,Hh*0.58,26,16,'#c0504a',0.22); blob(fx+36,Hh*0.58,26,16,'#c0504a',0.22); blob(fx,Hh*0.57,10,12,'#b04a40',0.18);
  blob(fx-20,Hh*0.5,16,6,'#3a2018',0.18); blob(fx+20,Hh*0.5,16,6,'#3a2018',0.18); // ใต้ตาคล้ำ
  if(S.stubble){ g.save(); g.globalAlpha=0.5*S.stubble; for(let i=0;i<2600;i++){ const a=r()*TAU, rr=r(); const x=fx+(r()-0.5)*110, y=Hh*(0.64+r()*0.2); if(Math.abs(x-fx)<10&&y<Hh*0.66) continue; g.fillStyle='rgba(20,14,12,0.55)'; g.fillRect(x,y,1.2,1.2);} g.restore(); }
  const line=(pts,w,a)=>{ g.save(); g.globalAlpha=a; g.strokeStyle='#3a2218'; g.lineWidth=w; g.lineCap='round'; g.beginPath(); g.moveTo(pts[0],pts[1]); for(let i=2;i<pts.length;i+=2) g.lineTo(pts[i],pts[i+1]); g.stroke(); g.restore(); };
  const A=S.age||0;
  if(A>0.1){ for(let k=0;k<3;k++) line([fx-40,Hh*(0.3+k*0.035),fx-10,Hh*(0.295+k*0.035),fx+10,Hh*(0.295+k*0.035),fx+40,Hh*(0.3+k*0.035)],1.3,0.25*A);
    line([fx-14,Hh*0.56,fx-22,Hh*0.63,fx-24,Hh*0.67],1.6,0.35*A); line([fx+14,Hh*0.56,fx+22,Hh*0.63,fx+24,Hh*0.67],1.6,0.35*A);
    for(const s of [-1,1]) for(let k=0;k<3;k++) line([fx+s*44,Hh*(0.46+k*0.02),fx+s*54,Hh*(0.45+k*0.03)],1,0.3*A);
    line([fx-6,Hh*0.39,fx-4,Hh*0.43],1.2,0.3*A); line([fx+6,Hh*0.39,fx+4,Hh*0.43],1.2,0.3*A); }
  if(A>0.7){ for(let i=0;i<40;i++){ g.fillStyle='rgba(70,40,25,0.25)'; g.beginPath(); g.arc(fx+(r()-0.5)*150,Hh*(0.3+r()*0.4),1+r()*2,0,TAU); g.fill(); } }
  const t=new THREE.CanvasTexture(c); t.colorSpace=THREE.SRGBColorSpace; return t; }
function bumpTex(seed,scale=1,streaks=0){ const W=256, c=canvas(W,W), g=c.getContext('2d'); const r=rnd(seed); g.fillStyle='#808080'; g.fillRect(0,0,W,W);
  const im=g.getImageData(0,0,W,W), d=im.data; for(let i=0;i<W*W;i++){ const n=128+(r()-0.5)*60*scale; d[i*4]=d[i*4+1]=d[i*4+2]=n; } g.putImageData(im,0,0);
  for(let k=0;k<streaks;k++){ g.strokeStyle=`rgba(${r()<0.5?40:220},${r()<0.5?40:220},${r()<0.5?40:220},0.25)`; g.lineWidth=2+r()*5; g.beginPath(); const x=r()*W, y=r()*W; g.moveTo(x,y); g.bezierCurveTo(x+(r()-0.5)*60,y+40,x+(r()-0.5)*60,y+80,x+(r()-0.5)*40,y+120); g.stroke(); }
  const t=new THREE.CanvasTexture(c); t.wrapS=t.wrapT=THREE.RepeatWrapping; return t; }
function clothTex(S,col,seed,pattern){ const W=256, c=canvas(W,W), g=c.getContext('2d'); const r=rnd(seed); g.fillStyle=col; g.fillRect(0,0,W,W);
  if(pattern==='jersey'){ g.fillStyle=S.top2; for(let x=0;x<W;x+=48) g.fillRect(x,0,14,W); }
  if(pattern==='floral'){ for(let i=0;i<70;i++){ const x=r()*W,y=r()*W, s=4+r()*6; g.fillStyle=['#e8d6a0','#d87a6a','#f0f0e0'][i%3]; for(let p=0;p<5;p++){ g.beginPath(); g.arc(x+Math.cos(p*1.26)*s,y+Math.sin(p*1.26)*s,s*0.6,0,TAU); g.fill(); } } }
  const im=g.getImageData(0,0,W,W), d=im.data; for(let i=0;i<W*W;i++){ const n=(r()-0.5)*16; d[i*4]+=n; d[i*4+1]+=n; d[i*4+2]+=n; } g.putImageData(im,0,0);
  for(let k=0;k<26;k++){ g.strokeStyle=`rgba(0,0,0,${0.05+r()*0.08})`; g.lineWidth=1+r()*3; g.beginPath(); const x=r()*W; g.moveTo(x,r()*W); g.quadraticCurveTo(x+(r()-0.5)*40,r()*W,x+(r()-0.5)*30,r()*W); g.stroke(); }
  const t=new THREE.CanvasTexture(c); t.colorSpace=THREE.SRGBColorSpace; t.wrapS=t.wrapT=THREE.RepeatWrapping; return t; }
function irisTex(col,seed){ const W=256,H=256,c=canvas(W,H),g=c.getContext('2d'); const r=rnd(seed); const [R,G,B]=hex2rgb(col); const im=g.createImageData(W,H), d=im.data; const streak=new Float32Array(W); for(let i=0;i<W;i++) streak[i]=r();
  for(let y=0;y<H;y++) for(let x=0;x<W;x++){ const rr=Math.min(1,y/H); const o=(y*W+x)*4; const st=0.75+0.5*(streak[x]*0.6+streak[(x+3)%W]*0.4); let k=st*(0.85+0.5*Math.exp(-(((rr-0.5)/0.12)**2))); if(rr>0.82) k*=1-0.75*(rr-0.82)/0.18;
    d[o]=Math.min(255,R*k+18*Math.exp(-(((rr-0.5)/0.12)**2))); d[o+1]=Math.min(255,G*k+10*Math.exp(-(((rr-0.5)/0.12)**2))); d[o+2]=Math.min(255,B*k); d[o+3]=255; }
  g.putImageData(im,0,0); const t=new THREE.CanvasTexture(c); t.colorSpace=THREE.SRGBColorSpace; return t; }
const BUMP=bumpTex(7,1,40), BUMP_SKIN=bumpTex(11,0.6,0), BUMP_HAIR=bumpTex(21,1.6,80);
function mat(col,o={}){ return new THREE.MeshStandardMaterial(Object.assign({color:col,roughness:0.85,metalness:0},o)); }
function M(geo,m,parent,x=0,y=0,z=0,sx=1,sy=1,sz=1){ const me=new THREE.Mesh(geo,m); me.position.set(x,y,z); me.scale.set(sx,sy,sz); me.castShadow=true; me.receiveShadow=true; parent&&parent.add(me); return me; }
function G(parent,x=0,y=0,z=0){ const g=new THREE.Group(); g.position.set(x,y,z); parent&&parent.add(g); return g; }
function taper(r0,r1,len,m,parent){ const g=new THREE.Group(); parent&&parent.add(g); const c=new THREE.CylinderGeometry(r1,r0,len,16,1,true); c.translate(0,-len/2,0); M(c,m,g); M(new THREE.SphereGeometry(r0,16,12),m,g); M(new THREE.SphereGeometry(r1,16,12),m,g,0,-len,0); return g; }
function lathe(pts,m,parent,sx=1,sz=0.7){ const geo=new THREE.LatheGeometry(pts.map(([r,y])=>new THREE.Vector2(r,y)),28); return M(geo,m,parent,0,0,0,sx,1,sz); }
function limb(r,len,m,parent){ const geo=new THREE.CapsuleGeometry(r,len,6,14); geo.translate(0,-len/2-r*0.2,0); return M(geo,m,parent); }
// ---------- build
export const DIM={L1:0.43,L2:0.42,ank:0.08,ua:0.28,fa:0.25};
export function buildHuman(who){
  const S=SPECS[who], P={}, root=new THREE.Group(); root.scale.setScalar(S.h); const seed=[...who].reduce((a,c)=>a*31+c.charCodeAt(0),7)%9973+1;
  const skinT=skinTex(S,seed);
  const skin=mat(S.skin,{roughness:0.6}), face=mat('#ffffff',{map:skinT,roughness:0.6,bumpMap:BUMP_SKIN,bumpScale:0.5});
  const topM=mat('#ffffff',{map:clothTex(S,S.top,seed+1,S.pattern),bumpMap:BUMP,bumpScale:1.5,roughness:0.92});
  const pantsM=mat('#ffffff',{map:clothTex(S,S.pants,seed+2,'plain'),bumpMap:BUMP,bumpScale:1.5,roughness:0.95});
  const shoeM=mat(S.shoes,{roughness:S.boots?0.45:0.8}), hairM=mat(S.hair,{roughness:0.75,bumpMap:BUMP_HAIR,bumpScale:2.5});
  const b=S.build, ch=S.child?1.28:1;
  // pelvis & legs
  const pelvis=G(root,0,DIM.L1+DIM.L2+DIM.ank,0); P.pelvis=pelvis;
  lathe([[0.001,-0.1],[0.1,-0.095],[0.15,-0.05],[0.168,0.02],[0.16,0.09],[0.15,0.13]],pantsM,pelvis,b,0.72);
  for(const s of [1,-1]){ const n=s>0?'l':'r';
    const th=G(pelvis,s*0.09*b,-0.02,0); taper(0.095*Math.min(1.2,b),0.064*Math.min(1.2,b),DIM.L1,pantsM,th);
    const sh=G(th,0,-DIM.L1,0); taper(0.058*Math.min(1.15,b),0.042,DIM.L2*0.5,pantsM,sh); const sh2=G(sh,0,-DIM.L2*0.5,0); taper(S.boots?0.055:0.046,S.boots?0.05:0.04,DIM.L2*0.5,S.boots?shoeM:pantsM,sh2); if(S.boots) M(new THREE.CylinderGeometry(0.062,0.06,0.04,14),shoeM,sh,0,-0.05,0);
    const ft=G(sh,0,-DIM.L2,0); const fg=new THREE.CapsuleGeometry(0.045,0.16,4,10); fg.rotateX(Math.PI/2); M(fg,shoeM,ft,0,-0.04,0.05,1.05,0.85,1);
    M(new THREE.BoxGeometry(0.1,0.02,0.26),mat('#1a1a1a',{roughness:0.9}),ft,0,-0.075,0.05);
    P[n+'Th']=th; P[n+'Sh']=sh; P[n+'Ft']=ft; }
  // spine/chest
  const spine=G(pelvis,0,0.04,0); P.spine=spine;
  lathe([[0.15,-0.04],[0.142,0.08],[0.138,0.16],[0.148,0.24]],topM,spine,1.05*b,0.68);
  const chest=G(spine,0,0.2,0); P.chest=chest;
  lathe([[0.148,-0.02],[0.165,0.08],[0.172,0.16],[0.165,0.22],[0.13,0.28],[0.07,0.32],[0.05,0.34]],S.vest?mat(S.vest,{roughness:0.9,bumpMap:BUMP,bumpScale:1.5}):topM,chest,1.18*b,0.62);
  if(S.vest){ M(new THREE.BoxGeometry(0.07,0.3,0.02),topM,chest,0,0.14,0.105*b); }
  if(S.pattern==='jersey'){ M(new THREE.TorusGeometry(0.06,0.012,6,16),mat(S.top2),chest,0,0.3,0.02,1,1,0.6).rotation.x=Math.PI/2; }
  if(S.male) M(new THREE.CylinderGeometry(0.142*b,0.142*b,0.035,18),mat('#2a2018',{roughness:0.6}),spine,0,0.02,0,1.06,1,0.78);
  // arms
  for(const s of [1,-1]){ const n=s>0?'l':'r'; const sm=S.sleeves==='long'?topM:skin;
    const shJ=G(chest,s*0.175*b,0.235,-0.005); M(new THREE.SphereGeometry(0.058*b,16,12),S.vest?mat(S.top,{roughness:0.9}):topM,shJ,0,-0.01,0,1.1,1,1);
    const up=G(shJ); taper(0.058*b,0.046*b,DIM.ua,S.sleeves==='long'?(S.vest?mat(S.top,{roughness:0.9}):topM):topM,up);
    if(S.sleeves==='short'){ taper(0.042*b,0.039*b,DIM.ua*0.5,skin,G(up,0,-DIM.ua*0.5,0)); }
    const fo=G(up,0,-DIM.ua,0); taper(0.047*b,0.031,DIM.fa,S.sleeves==='long'?(S.vest?mat(S.top,{roughness:0.9}):topM):skin,fo,0,0,0);
    const hand=G(fo,0,-DIM.fa,0); const palm=new THREE.CapsuleGeometry(0.03,0.04,4,10); palm.translate(0,-0.045,0); M(palm,skin,hand,0,0,0,1.15,1,0.55);
    const fingers=[]; for(let k=0;k<4;k++){ const fb=G(hand,(k-1.5)*0.017*s,-0.085,0.002); const f1=limb(0.0085,0.022,skin,fb); const f2=G(fb,0,-0.032,0); limb(0.0078,0.018,skin,f2); fingers.push([fb,f2]); }
    const tb=G(hand,s*0.032,-0.03,0.012); tb.rotation.z=s*0.6; limb(0.0095,0.03,skin,tb);
    const slot=G(hand,0,-0.075,0.035); P[n+'Up']=up; P[n+'Fo']=fo; P[n+'Hand']=hand; P[n+'Fing']=fingers; P[n+'Thumb']=tb; P[n+'Slot']=slot; P[n+'ShJ']=shJ; }
  // neck & head
  const neck=G(chest,0,0.31,0); P.neck=neck; M(new THREE.CylinderGeometry(0.045,0.052,0.11,14),skin,neck,0,0.03,0);
  if(S.scarf){ { const sm=mat(S.scarf,{roughness:0.95,bumpMap:BUMP,bumpScale:2,side:THREE.DoubleSide}); M(new THREE.CylinderGeometry(0.058,0.1,0.1,24,1,true),sm,neck,0,-0.025,0.0,1,1,0.85); }
    const tail=G(neck,0.03,-0.02,0.06); P.scarfTail=tail; M(new THREE.BoxGeometry(0.05,0.16,0.012),mat(S.scarf,{roughness:0.95}),tail,0,-0.08,0); }
  const head=G(neck,0,0.13,0.005); head.scale.setScalar(ch); P.head=head;
  const FM=faceMaterial(S,seed); P.uW=FM.uW; const hm=new THREE.Mesh(headGeometry(S),FM.mat); hm.castShadow=true; hm.receiveShadow=true; head.add(hm); P.headMesh=hm;
  for(const s of [1,-1]){ const e=M(new THREE.SphereGeometry(0.026,14,10),skin,head,s*0.087,-0.005,-0.008,0.42,1,0.75); }
  const U=(x,y)=>{ const z=Math.sqrt(Math.max(0,1-x*x-y*y)); return shapeUnit(x,y,z,S); };
  // ช่องปาก/ฟัน/ลิ้น
  const mp=U(0,MOUTH_Y); M(new THREE.SphereGeometry(0.03,16,12),new THREE.MeshStandardMaterial({color:0x2a0a0a,roughness:0.8}),head,0,mp[1]-0.004,mp[2]-0.03,1.05,0.75,0.7); M(new THREE.SphereGeometry(0.014,14,10),mat('#8a3a3c',{roughness:0.5}),head,0,mp[1]-0.012,mp[2]-0.034,1.1,0.4,1);
  const toothM=mat('#d6ccb6',{roughness:0.35}); const arc=(h)=>{ const gg=new THREE.CylinderGeometry(0.022,0.022,h,20,1,true,-0.75,1.5); return gg; }; P.teeth=M(arc(0.0065),toothM,head,0,mp[1]+0.0028,mp[2]-0.0245); P.teeth.material.side=THREE.DoubleSide;
  const lg=G(head,0,mp[1]-0.002,mp[2]-0.03); const lt=M(arc(0.005),toothM,lg,0,-0.006,0.006); P.lowTeeth=lt;
  // eyes
  const eyeM=new THREE.MeshPhysicalMaterial({color:'#e6ddd2',roughness:0.18,clearcoat:1,clearcoatRoughness:0.02}), irisM=new THREE.MeshPhysicalMaterial({map:irisTex(S.iris,seed+9),roughness:0.3,clearcoat:1,clearcoatRoughness:0.02}), pupM=new THREE.MeshPhysicalMaterial({color:'#050303',roughness:0.1,clearcoat:1,clearcoatRoughness:0}), lidM=skin, rimM=new THREE.MeshBasicMaterial({color:0x140c0a});
  P.eyes=[]; P.lids=[]; P.lowLids=[]; P.eyeballs=[]; P.tears=[]; P.streaks=[]; P.brows=[];
  for(const s of [1,-1]){ const ep=U(s*0.34,0.1);
    const eg=G(head,ep[0],ep[1]+0.0005,ep[2]-0.0095); const ball=G(eg); P.eyeballs.push(ball);
    P.eyes.push(M(new THREE.SphereGeometry(0.0118,24,16),eyeM,ball));
    M(new THREE.SphereGeometry(0.0121,24,8,0,Math.PI*2,0,0.52),irisM,ball).rotation.x=Math.PI/2; M(new THREE.SphereGeometry(0.01215,16,6,0,Math.PI*2,0,0.165),pupM,ball).rotation.x=Math.PI/2;
    const lid=G(eg); M(new THREE.SphereGeometry(0.0128,20,8,0,Math.PI*2,0,Math.PI/2),lidM,lid); const rim=M(new THREE.TorusGeometry(0.0128,0.0009,4,28),rimM,lid); rim.rotation.x=Math.PI/2; P.lids.push(lid);
    const low=G(eg); M(new THREE.SphereGeometry(0.0126,20,8,0,Math.PI*2,Math.PI/2,Math.PI/2),lidM,low); P.lowLids.push(low);
    const wetM=new THREE.MeshPhysicalMaterial({color:S.skin,roughness:0.02,clearcoat:1,clearcoatRoughness:0,transparent:true,opacity:0.55,depthWrite:false});
    const tp=U(s*0.3,0.035); const td=M(new THREE.SphereGeometry(0.0022,12,10),wetM,head,tp[0],tp[1],tp[2]+0.0006,0.8,1.5,0.55); P.tears.push(td);
    const sp=U(s*0.31,-0.12); const st=M(new THREE.CapsuleGeometry(0.0011,0.03,3,6),wetM,head,sp[0],sp[1],sp[2]+0.0004,1,1,0.45); st.rotation.z=s*0.12; P.streaks.push(st);
    const wl=M(new THREE.TorusGeometry(0.0118,0.0006,4,20,1.6),new THREE.MeshPhysicalMaterial({color:'#e8b0a8',roughness:0,clearcoat:1,transparent:true,opacity:0.8}),eg,0,0,0.001); wl.rotation.z=-Math.PI/2-0.8; wl.scale.set(1,0.5,1); P.wet=P.wet||[]; P.wet.push(wl); }
  if(false&&S.stache){ const sp=U(0,-0.34); M(new THREE.CapsuleGeometry(0.0035,0.032,3,8),mat('#16100e',{roughness:0.9}),head,sp[0],sp[1],sp[2]+0.001,1,1,0.6).rotation.z=Math.PI/2; }
  // sweat beads
  P.sweat=[]; const swM=new THREE.MeshPhysicalMaterial({color:S.skin,roughness:0.02,clearcoat:1,clearcoatRoughness:0,transparent:true,opacity:0.6,depthWrite:false}); const r=rnd(seed+5);
  for(let k=0;k<10;k++){ const p=U((r()-0.5)*0.9,0.42+r()*0.25); P.sweat.push(M(new THREE.SphereGeometry(0.0014+r()*0.001,8,6),swM,head,p[0],p[1],p[2]+0.0004,1,1.4,0.5)); }
  // hair
  const hs=S.hs;
  if(hs==='crop'||hs==='short_f'||hs==='buzz'||hs==='gray'){ const thick=hs==='buzz'?0.003:(hs==='gray'?0.006:0.009);
    const cap=M(new THREE.SphereGeometry(0.1+thick,32,20,0,TAU,0,Math.PI*0.6),hs==='buzz'?mat(S.hair,{roughness:0.95,bumpMap:BUMP_HAIR,bumpScale:3,transparent:true,opacity:0.92}):hairM,head,0,0.004,-0.004,0.93,1.18,1.06); cap.rotation.x=-0.95; }
  if(hs==='short_f'){ M(new THREE.SphereGeometry(0.06,16,12),hairM,head,0,-0.02,-0.08,1.4,1.0,0.8); }
  if(hs==='pony'||hs==='bun'){ const cap=M(new THREE.SphereGeometry(0.108,32,20,0,TAU,0,Math.PI*0.6),hairM,head,0,0.004,-0.004,0.93,1.17,1.06); cap.rotation.x=-0.88;
    M(new THREE.SphereGeometry(0.03,14,10),hairM,head,0,0.02,-0.11);
    if(hs==='pony'){ const pt=G(head,0,-0.01,-0.115); P.pony=pt; const pg=new THREE.CapsuleGeometry(0.022,0.12,6,10); pg.translate(0,-0.08,0); M(pg,hairM,pt,0,0,0,1,1,0.8); M(new THREE.TorusGeometry(0.02,0.006,6,12),mat('#c84a5a'),pt,0,0,0).rotation.x=Math.PI/2; }
    else M(new THREE.SphereGeometry(0.042,16,12),hairM,head,0,0.0,-0.125); }
  if(S.cap){ const cm=mat(S.cap,{roughness:0.85,bumpMap:BUMP,bumpScale:1}); M(new THREE.SphereGeometry(0.106,28,14,0,TAU,0,Math.PI*0.45),cm,head,0,0.02,0,0.95,1.12,1.06).rotation.x=0.1; M(new THREE.CylinderGeometry(0.07,0.07,0.008,20,1,false,0,Math.PI),cm,head,0,0.035,-0.1).rotation.x=-0.15; }
  if(S.capF){ const cm=mat(S.capF,{roughness:0.85}); M(new THREE.SphereGeometry(0.106,28,14,0,TAU,0,Math.PI*0.45),cm,head,0,0.02,0,0.95,1.12,1.06).rotation.x=-0.1; const br=M(new THREE.CylinderGeometry(0.07,0.07,0.008,20,1,false,Math.PI,Math.PI),cm,head,0,0.035,0.1); br.rotation.x=0.15; }
  if(S.hat){ const hm=mat('#d4bc84',{roughness:0.95,bumpMap:BUMP,bumpScale:3}); M(new THREE.CylinderGeometry(0.21,0.22,0.01,32),hm,head,0,0.075,0); M(new THREE.CylinderGeometry(0.085,0.1,0.08,24),hm,head,0,0.11,0); M(new THREE.CylinderGeometry(0.101,0.101,0.022,24),mat('#5a2a20'),head,0,0.085,0); }
  root.userData={P,S,who,seed}; return root;
}
// ---------- IK helpers
const _v1=new THREE.Vector3(),_v2=new THREE.Vector3(),_v3=new THREE.Vector3(),_q=new THREE.Quaternion(),_q2=new THREE.Quaternion(),_m=new THREE.Matrix4();
function legIK(hy,hz,fy,fz){ // sagittal: hip (hz,hy) → ankle (fz,fy); returns [flex, knee]
  const L1=DIM.L1,L2=DIM.L2; let dx=fz-hz, dy=fy-hy; let d=Math.hypot(dx,dy); d=Math.min(d,L1+L2-1e-4); d=Math.max(d,0.12);
  const a=Math.atan2(dx,-dy); const c1=(L1*L1+d*d-L2*L2)/(2*L1*d); const ck=(L1*L1+L2*L2-d*d)/(2*L1*L2);
  return [a+Math.acos(Math.max(-1,Math.min(1,c1))), Math.PI-Math.acos(Math.max(-1,Math.min(1,ck)))]; }
function armIK(ch,side,targetW,poleW){ const {P}=ch.userData; const n=side; const up=P[n+'Up'], fo=P[n+'Fo'];
  up.updateMatrixWorld(true); const S=up.getWorldPosition(new THREE.Vector3()); const sc=ch.scale.x*(ch.userData.S.h?1:1);
  const a=DIM.ua*ch.scale.x, b=DIM.fa*ch.scale.x+0.07*ch.scale.x; const T=targetW.clone(); let d=T.clone().sub(S); let L=d.length(); const maxL=(a+b)*0.999; if(L>maxL){ d.setLength(maxL); T.copy(S).add(d); L=maxL; }
  L=Math.max(L,Math.abs(a-b)+0.01); const dir=d.clone().normalize();
  const cosA=(a*a+L*L-b*b)/(2*a*L); const ang=Math.acos(Math.max(-1,Math.min(1,cosA)));
  const pole=poleW.clone().sub(dir.clone().multiplyScalar(poleW.dot(dir))).normalize(); // perpendicular toward pole
  const E=S.clone().add(dir.clone().multiplyScalar(Math.cos(ang)*a)).add(pole.clone().multiplyScalar(Math.sin(ang)*a));
  const d1=E.clone().sub(S).normalize(), d2=T.clone().sub(E).normalize();
  const yAx=d1.clone().negate(); let zAx=d2.clone().sub(d1.clone().multiplyScalar(d2.dot(d1))); if(zAx.lengthSq()<1e-8) zAx=pole.clone().negate(); zAx.normalize();
  // forearm bends toward local +z when rotation.x negative → local z should point toward bend side
  const xAx=new THREE.Vector3().crossVectors(yAx,zAx).normalize(); _m.makeBasis(xAx,yAx,zAx); const qW=new THREE.Quaternion().setFromRotationMatrix(_m);
  const parentQ=up.parent.getWorldQuaternion(new THREE.Quaternion()); up.quaternion.copy(parentQ.invert().multiply(qW));
  const bend=Math.acos(Math.max(-1,Math.min(1,d1.dot(d2)))); fo.rotation.set(-bend,0,0);
}
// ---------- face presets
export const FACES={
 neutral:{}, tired:{lid:0.6,browIn:0.25,jaw:0.18,frown:0.25,flare:0.5,headDown:0.08},
 happy:{lid:0.85,lowLid:0.3,smile:0.85,cheek:0.8,browOut:0.15,squint:0.35}, soft:{lid:0.92,lowLid:0.15,smile:0.4,cheek:0.35,browIn:0.15},
 laugh:{lid:0.5,lowLid:0.5,smile:1,cheek:1,jaw:0.55,headBack:0.12,teeth:1,squint:0.8,browOut:0.2}, shock:{lid:1.45,browIn:0.9,browOut:0.9,jaw:0.38,headBack:0.08,stretch:0.25},
 awe:{lid:1.25,browIn:0.45,browOut:0.6,jaw:0.22,smile:0.12}, sad:{lid:0.72,browIn:0.85,frown:0.5,headDown:0.2,lookDown:0.6,chin:0.35},
 holdtears:{lid:0.78,browIn:0.95,frown:0.45,press:0.7,tear:0.65,flare:0.35,tremble:1,blinkFast:1,wet:1,chin:0.75,stretch:0.15,squint:0.2}, holdtears_light:{lid:0.8,browIn:0.7,frown:0.35,press:0.55,tear:0.3,tremble:0.5,wet:0.6,chin:0.45},
 cry:{lid:0.42,browIn:1,frown:0.8,tear:1,jaw:0.2,headDown:0.4,tremble:1,wet:1,lookDown:0.8,stretch:0.85,chin:0.5,sneer:0.35,squint:0.6,browDown:0.15}, worry:{lid:1.05,browIn:0.65,browDown:0.25,press:0.45,saccade:1,chin:0.2},
 puzzled:{browIn:0.35,browOutL:0.6,lid:1.05,jaw:0.1,tilt:0.12}, stern:{browDown:0.7,lid:0.82,press:0.5,frown:0.25,squint:0.25,chin:0.2},
 soft_stern:{browDown:0.3,lid:0.9,smile:0.12}, smile_small:{smile:0.35,cheek:0.3,browDown:0.15,lowLid:0.2}, sleepy:{lid:0.22,jaw:0.08,headDown:0.12},
 proud:{smile:0.5,cheek:0.45,lid:0.85,lowLid:0.25,press:0.2,headBack:0.04}, strain:{lid:0.4,lowLid:0.45,browDown:0.7,press:1,flare:0.7,frown:0.3,squint:0.8,sneer:0.4,stretch:0.3},
 tense:{browDown:0.45,browIn:0.25,press:0.75,lid:0.92,saccade:0.6,chin:0.25}, hurt_joke:{browIn:0.75,lid:0.7,smile:0.35,jaw:0.3,cheek:0.2,chin:0.2},
};
export function faceParams(name){ return Object.assign({lid:1,lowLid:0,browIn:0,browOut:0,browOutL:0,browDown:0,smile:0,frown:0,jaw:0,press:0,cheek:0,flare:0,tear:0,stretch:0,sneer:0,squint:0,chin:0,headDown:0,headBack:0,tilt:0,tremble:0,blinkFast:0,wet:0,lookDown:0,saccade:0,teeth:0},FACES[name]||{}); }
export function lerpObj(a,b,k){ const o={}; for(const key in b){ const x=a[key], y=b[key]; o[key]=(typeof y==='number'&&typeof x==='number')?x+(y-x)*k:(k<0.5?(x!==undefined?x:y):y); } return o; }
// pseudo-random per character
function hrand(n){ const x=Math.sin(n*127.1+311.7)*43758.5453; return x-Math.floor(x); }
export function blinkAmount(seed,t,fast){ // คืนค่า 0..1 (1 = ปิดสนิท) — สุ่มจังหวะต่อคน ไม่พร้อมกัน
  let tt=hrand(seed)*3, i=0; const lo=fast?0.7:2.2, hi=fast?1.6:5.2;
  while(tt<t-0.3&&i<400){ tt+=lo+(hi-lo)*hrand(seed*7+i); i++; }
  for(let j=0;j<3;j++){ const s=tt+(j?(lo+(hi-lo)*hrand(seed*7+i+j-1)):0); }
  const dt=t-tt+0.3; let v=0; const blink=(x)=>x<0?0:x<0.07?x/0.07:x<0.17?1-(x-0.07)/0.1:0;
  // check current and previous scheduled blinks
  let s0=hrand(seed)*3, k=0; while(s0<t+0.2&&k<400){ v=Math.max(v,blink(t-s0)); if(hrand(seed*3+k)<0.12) v=Math.max(v,blink(t-s0-0.22)); s0+=lo+(hi-lo)*hrand(seed*7+k); k++; }
  return v; }
// ---------- apply pose & face
// o: {t, lt, act, phase, face(obj), mouth, gest, lookYaw, lookPitch, seatY, sweat, speaking}
export function animate(ch,o){
  const {P,S,seed}=ch.userData; const t=o.t, f=o.face, act=o.act, sd=seed%97;
  const legH=DIM.L1+DIM.L2+DIM.ank;
  // ---- body params
  let pel={y:legH-0.01,z:0,x:0,rz:0,ry:0,sx:0}, spX=0.02, spZ=0, spY=0, chX=0, nk={x:0,y:0,z:0};
  let feet={l:[0.0,0.0,0.09],r:[0.0,0.0,-0.09]}, fk=null; // [z,y,x]
  let arms={l:null,r:null}; // targets {frame:'chest'|'root', p:[x,y,z]} or null (FK relaxed)
  const breath=Math.sin(t*(o.breathRate||1.6)+sd)*(o.breathAmp||1);
  // idle weight shift
  const ws=Math.sin(t*0.9+sd*0.3)*0.5+Math.sin(t*0.37+sd)*0.5; pel.sx=0.022*ws; pel.rz=-0.035*ws;
  const relaxed=(s)=>null;
  const seat=o.seatY||0.45;
  const sitBase=(fz=0.36)=>{ pel.y=seat+0.07; pel.x=-0.05; spX=0.16; chX=0.08; pel.sx=0; pel.rz=0; feet={l:[fz,0,0.11],r:[fz-0.02,0,-0.11]}; };
  const groundBase=(knee=0.42)=>{ pel.y=0.13; pel.z=-0.05; pel.x=-0.25; spX=0.1; chX=0.05; pel.sx=0; pel.rz=0; feet={l:[knee,0,0.13],r:[knee-0.03,0,-0.13]}; };
  const crouchBase=()=>{ pel.y=0.46; pel.z=-0.16; pel.x=0.5; spX=0.35; chX=0.1; pel.sx=0; pel.rz=0; feet={l:[0.06,0,0.14],r:[0.02,0,-0.14]}; nk.x=-0.45; };
  const lt=o.lt||0;
  switch(act){
   case 'walk': case 'carry_walk': { fk='walk'; break; }
   case 'sit': sitBase(); arms.l={f:'root',p:[0.12,seat+0.18,0.28]}; arms.r={f:'root',p:[-0.12,seat+0.18,0.28]}; break;
   case 'sit_turn': sitBase(); spY=-0.45; pel.ry=-0.15; arms.l={f:'root',p:[0.15,seat+0.2,0.2]}; break;
   case 'sleep_sit': { sitBase(); spX=0.22; chX=0.12; const cyc=(t*0.21+sd*0.13)%1; nk.x=cyc<0.88?0.25+0.35*cyc/0.88:0.6*(1-(cyc-0.88)/0.12); nk.z=0.15; arms.l={f:'root',p:[0.08,seat+0.12,0.22]}; arms.r={f:'root',p:[-0.08,seat+0.12,0.24]}; break; }
   case 'laugh_sit': sitBase(); spX=0.05+0.05*Math.sin(t*14); chX=-0.05; arms.l={f:'chest',p:[0.08,-0.02,0.16]}; arms.r={f:'chest',p:[-0.08,0.0,0.17]}; nk.x=-0.15+0.05*Math.sin(t*14); break;
   case 'eat_sit': { sitBase(); const c=Math.max(0,Math.sin(t*1.8+sd)); arms.l={f:'chest',p:[0.07,-0.05,0.3]}; arms.r={f:'chest',p:[-0.04+0.02*c,-0.04+0.34*c,0.28-0.1*c]}; nk.x=0.12-0.1*c; break; }
   case 'write_sit': sitBase(); arms.l={f:'chest',p:[0.07,-0.02,0.32]}; arms.r={f:'chest',p:[-0.03+0.015*Math.sin(t*9),0.0+0.008*Math.sin(t*13),0.33]}; nk.x=0.3; break;
   case 'offer': sitBase(); arms.r={f:'chest',p:[-0.2,0.08,0.45]}; arms.l={f:'root',p:[0.12,seat+0.18,0.28]}; break;
   case 'sit_ground': groundBase(); arms.l={f:'root',p:[0.16,0.5,0.4]}; arms.r={f:'root',p:[-0.16,0.48,0.38]}; nk.x=-0.12; break;
   case 'drink': { groundBase(); const c=Math.min(1,lt/0.6), tip=Math.max(0,Math.sin(Math.min(1,lt/1.8)*Math.PI)); arms.r={f:'chest',p:[-0.02,0.26+0.12*c,0.2-0.06*c]}; arms.l={f:'root',p:[0.16,0.5,0.4]}; nk.x=-0.15-0.4*tip; break; }
   case 'phone': groundBase(); arms.r={f:'chest',p:[-0.16,0.2,0.36]}; arms.l={f:'root',p:[0.16,0.5,0.4]}; nk.x=0.06; break;
   case 'sit_floor': groundBase(0.36); pel.x=-0.12; spX=0.18; arms.l={f:'root',p:[0.15,0.46,0.34]}; arms.r={f:'root',p:[-0.15,0.45,0.33]}; break;
   case 'shiver': groundBase(0.36); pel.x=-0.1; spX=0.22; chX=0.12; arms.r={f:'chest',p:[0.14+0.01*Math.sin(t*30),0.16,0.12]}; arms.l={f:'chest',p:[-0.14,0.13+0.01*Math.sin(t*31),0.14]}; nk.x=0.1+0.02*Math.sin(t*28); break;
   case 'hold_cup': groundBase(0.36); pel.x=-0.12; spX=0.15; { const sip=Math.max(0,Math.sin(t*0.8+sd)-0.6)*2.5; arms.l={f:'chest',p:[0.035,0.1+0.2*sip,0.24-0.08*sip]}; arms.r={f:'chest',p:[-0.035,0.1+0.2*sip,0.24-0.08*sip]}; nk.x=-0.1*sip; } break;
   case 'phone_sit': groundBase(0.36); pel.x=-0.15; spX=0.16; arms.l={f:'chest',p:[0.04,0.24,0.28]}; arms.r={f:'chest',p:[-0.04,0.24,0.28]}; nk.x=0.12; break;
   case 'head_down': groundBase(0.3); pel.x=-0.1; spX=0.55; chX=0.3; nk.x=0.55; arms.l={f:'root',p:[0.08,0.42,0.42]}; arms.r={f:'root',p:[-0.08,0.42,0.42]}; chX+=0.03*Math.max(0,Math.sin(t*7))*(Math.sin(t*0.9)>-0.2?1:0); break;
   case 'crouch': crouchBase(); arms.l={f:'root',p:[0.12,0.42,0.38]}; arms.r={f:'root',p:[-0.12,0.42,0.36]}; break;
   case 'crouch_show': crouchBase(); arms.r={f:'chest',p:[-0.2,0.2,0.42]}; arms.l={f:'root',p:[0.12,0.42,0.38]}; break;
   case 'crouch_pick': { crouchBase(); const c=(t*0.9+sd*0.1)%1; const reach=Math.sin(c*TAU); arms.r={f:'root',p:[-0.1+0.05*reach,0.12+0.1*Math.max(0,reach),0.42]}; arms.l={f:'root',p:[0.12,0.14,0.4+0.04*reach]}; break; }
   case 'lift': { const k=Math.min(1,Math.max(0,(lt-0.3)/1.4)), e=k*k*(3-2*k); crouchBase(); const c0={y:pel.y,z:pel.z,x:pel.x,sp:spX};
     pel.y=c0.y+(legH-0.04-c0.y)*e; pel.z=c0.z*(1-e); pel.x=c0.x*(1-e)-0.04*e; spX=c0.sp*(1-e)-0.04*e; chX=0.1*(1-e); nk.x=-0.45*(1-e)+0.05;
     feet={l:[0.06,0,0.15],r:[0.02,0,-0.15]}; arms.l={f:'chest',p:[0.21,-0.12,0.26]}; arms.r={f:'chest',p:[-0.21,-0.12,0.26]}; break; }
   case 'carry': pel.x=-0.05; spX=-0.06; arms.l={f:'chest',p:[0.21,-0.12,0.26]}; arms.r={f:'chest',p:[-0.21,-0.12,0.26]}; break;
   case 'pick_high': { const c=Math.sin(t*5); arms.r={f:'chest',p:[-0.07,0.5+0.03*c,0.45]}; arms.l={f:'chest',p:[0.1,0.48,0.42]}; nk.x=-0.35; spX=-0.06; break; }
   case 'clap': { const c=Math.abs(Math.sin(t*7)); arms.l={f:'chest',p:[0.02+0.07*c,0.14,0.32]}; arms.r={f:'chest',p:[-0.02-0.07*c,0.14,0.32]}; break; }
   case 'point': arms.r={f:'chest',p:[-0.28,0.3,0.48]}; break;
   case 'bow': spX=0.42; nk.x=0.2; arms.l={f:'chest',p:[0.06,-0.08,0.3]}; arms.r={f:'chest',p:[-0.06,-0.08,0.3]}; break;
   case 'receive': spX=0.15; nk.x=0.15; arms.l={f:'chest',p:[0.06,0.02,0.4]}; arms.r={f:'chest',p:[-0.06,0.02,0.4]}; break;
   case 'give': spX=0.1; arms.l={f:'chest',p:[0.06,0.08,0.44]}; arms.r={f:'chest',p:[-0.06,0.08,0.44]}; break;
   case 'pat': arms.r={f:'chest',p:[-0.22,0.25,0.42+0.02*Math.sin(t*8)]}; break;
   case 'pat_chest': arms.r={f:'chest',p:[-0.06,0.2,0.17]}; break;
   case 'clutch': spX=-0.1; arms.l={f:'chest',p:[0.04,0.2,0.17]}; arms.r={f:'chest',p:[-0.04,0.22,0.17]}; nk.x=-0.2; break;
   case 'laugh': spX=0.08+0.05*Math.sin(t*14); arms.l={f:'chest',p:[0.09,-0.02,0.17]}; arms.r={f:'chest',p:[-0.09,0.0,0.18]}; nk.x=-0.12+0.04*Math.sin(t*14); break;
   case 'hold_small': arms.r={f:'chest',p:[-0.05,0.06,0.33]}; nk.x=0.3; break;
   case 'back_ache': spX=-0.12; arms.r={f:'chest',p:[-0.12,-0.25,-0.1]}; break;
  }
  // talk gestures (standing/sitting free right arm)
  const g=o.gest||0;
  if(g>0.05&&!arms.r&&act!=='walk'){ arms.r={f:'chest',p:[-0.16,0.0+0.12*g+0.03*Math.sin(t*4.5),0.28+0.05*Math.sin(t*3.1)],w:Math.min(1,g*1.6)}; }
  if(o.speaking) nk.x+=0.035*Math.sin(t*6.3)*Math.min(1,o.mouth*2);
  // ---- apply body
  ch.rotation.z=act==='lie'?Math.PI/2:0;
  P.pelvis.position.set(pel.sx,pel.y,pel.z); P.pelvis.rotation.set(pel.x,pel.ry,pel.rz);
  P.spine.rotation.set(spX+breath*0.006,spY,spZ); P.chest.rotation.set(chX,0,-pel.rz*0.6); P.chest.scale.set(1,1+breath*0.008,1+breath*0.012);
  // legs
  if(act==='lie'){ for(const [n,fl,kn] of [['l',0.7,0.9],['r',0.45,0.6]]){ P[n+'Th'].rotation.set(-fl,0,0); P[n+'Sh'].rotation.set(kn,0,0); P[n+'Ft'].rotation.set(fl-kn,0,0);} }
  else if(fk==='walk'){ const ph=o.phase||0, A=0.42, K=0.85; let low=0, th=[0,0], kn=[0,0];
    [0,0.5].forEach((off,i)=>{ const p=(ph+off)%1; th[i]=A*Math.sin(TAU*p); kn[i]=0.08+K*Math.pow(Math.max(0,Math.cos(TAU*p+0.4)),2); });
    for(let i=0;i<2;i++){ const y=DIM.L1*Math.cos(th[i])+DIM.L2*Math.cos(th[i]-kn[i]); low=Math.max(low,y); }
    P.pelvis.position.y=low+DIM.ank; P.pelvis.position.x=0.018*Math.sin(TAU*ph); P.pelvis.rotation.set(0.06,0.08*Math.sin(TAU*ph),0.03*Math.sin(TAU*ph));
    P.spine.rotation.y=-0.12*Math.sin(TAU*ph); P.spine.rotation.x=0.03; if(act==='carry_walk') P.spine.rotation.x=-0.06;
    ['l','r'].forEach((n,i)=>{ P[n+'Th'].rotation.set(-th[i]-0.06,0,0); P[n+'Sh'].rotation.set(kn[i],0,0); P[n+'Ft'].rotation.set(th[i]-kn[i]+0.06+0.25*Math.max(0,-Math.sin(TAU*((ph+i*0.5)%1))),0,0); });
    if(act==='walk'){ arms.l=null; arms.r=null; ['l','r'].forEach((n,i)=>{ P[n+'Up'].rotation.set(0.5*th[i]*1.0,0,(n==='l'?1:-1)*0.1); P[n+'Fo'].rotation.set(-0.25-0.3*Math.max(0,th[i]),0,0); }); }
  } else { const px=P.pelvis.position, pr=P.pelvis.rotation.x;
    for(const n of ['l','r']){ const [fz,fy,fx]=feet[n]; const hx=(n==='l'?0.09:-0.09)*S.build+px.x; const [flex,kn]=legIK(px.y-0.02-DIM.ank,px.z,fy,fz);
      P[n+'Th'].rotation.set(-flex-pr,0,Math.atan2(fx-hx,px.y)*0.9); P[n+'Sh'].rotation.set(kn,0,0); P[n+'Ft'].rotation.set(flex-kn,0,0); } }
  // arms: FK relaxed defaults, then IK targets
  const sw=0.04*Math.sin(t*1.1+sd);
  for(const n of ['l','r']){ const s=n==='l'?1:-1; P[n+'Up'].rotation.set(0.06+sw*s,0,s*0.1); P[n+'Fo'].rotation.set(-0.28,0,0); P[n+'Hand'].rotation.set(0.1,0,0); }
  P.neck.rotation.set(nk.x,0,nk.z); P.head.rotation.set(0,0,0);
  ch.updateMatrixWorld(true);
  for(const n of ['l','r']){ const A=arms[n]; if(!A) continue; const s=n==='l'?1:-1;
    const fr=A.f==='root'?ch:P.chest; const tw=new THREE.Vector3(A.p[0]/(A.f==='root'?1:1),A.p[1],A.p[2]); fr.localToWorld(tw);
    const poleL=new THREE.Vector3(s*0.6,-0.6,-0.5); const pw=poleL.applyQuaternion(ch.getWorldQuaternion(new THREE.Quaternion()));
    if(A.w!==undefined&&A.w<1){ // blend relaxed→gesture
      const hw=P[n+'Hand'].getWorldPosition(new THREE.Vector3()); tw.lerpVectors(hw,tw,A.w); }
    armIK(ch,n,tw,pw); P[n+'Hand'].rotation.set(-0.2,0,0); }
  // fingers curl if holding
  for(const n of ['l','r']){ const hold=o.hold&&o.hold[n]; const c=hold?1.1:0.25+0.05*Math.sin(t+sd); P[n+'Fing'].forEach(([a,b],k)=>{ a.rotation.x=-c*0.9; b.rotation.x=-c*0.8; }); P[n+'Thumb'].rotation.x=hold?-0.6:-0.15; }
  // ---- head look
  P.head.rotation.y=(o.lookYaw||0); P.head.rotation.x=(o.lookPitch||0)+f.headDown*0.5-f.headBack*0.6; P.head.rotation.z=f.tilt;
  if(f.tremble) P.head.rotation.x+=0.004*Math.sin(t*23)*f.tremble;
  if(P.pony){ P.pony.rotation.x=0.25+0.08*Math.sin(t*2.1)+(act==='walk'?0.15*Math.sin(TAU*(o.phase||0)*2):0); P.pony.rotation.z=0.12*Math.sin(t*1.7+1); }
  if(P.scarfTail){ P.scarfTail.rotation.z=0.12*Math.sin(t*1.9)+0.05; P.scarfTail.rotation.x=0.1*Math.sin(t*1.3); }
  // ---- face
  const bl=blinkAmount(sd+1,t,f.blinkFast>0.5);
  let lid=f.lid*(1-bl)+(o.lidBias||0); lid=Math.max(0,lid);
  const lidRot=1.55-lid*2.45; P.lids.forEach(l=>l.rotation.x=Math.max(-1.35,Math.min(1.55,lidRot)));
  P.lowLids.forEach(l=>l.rotation.x=0.75-f.lowLid*0.45-bl*0.15);
  // eyes: saccades + look
  const sac=Math.floor(t*(0.6+f.saccade*1.4)+sd), sx=(hrand(sac*3+sd)-0.5)*(0.12+f.saccade*0.25), sy=(hrand(sac*5+sd)-0.5)*0.08;
  P.eyeballs.forEach(e=>{ e.rotation.y=(o.eyeYaw||0)+sx; e.rotation.x=sy+f.lookDown*0.35+(o.eyePitch||0); });
  P.eyes.forEach(e=>e.material.color.setRGB(0.94,0.9-f.wet*0.1,0.88-f.wet*0.12));
  const talk=o.mouth||0; const vow=talk>0.15?0.5+0.5*Math.sin(t*9.3+Math.sin(t*4.1)*2):0;
  const jaw=Math.min(1,(f.jaw*0.55+talk*0.75*(0.6+0.4*vow)+(f.tremble?0.03*Math.sin(t*17):0))*(1-f.press*0.85));
  const pk=o.speaking?Math.max(0,talk-0.5)*0.5:0;
  const inf={jaw:jaw,smile:f.smile,frown:f.frown,press:f.press,browInL:f.browIn+pk*0.3,browInR:f.browIn+pk*0.3,browOutL:f.browOut+f.browOutL+pk,browOutR:f.browOut+pk,browDown:f.browDown,flare:f.flare*(0.6+0.4*Math.sin(t*(o.breathRate||1.6)*2)),pucker:talk>0.15?0.5*(1-vow)*talk:0,stretch:f.stretch,sneer:f.sneer,squint:f.squint+f.cheek*0.5,chin:f.chin+(f.tremble?0.12*Math.sin(t*13)*f.chin:0)};
  if(P.uW){ const A=ch.userData.S.age||0; P.uW.value.set(Math.min(1.2,A*0.35+Math.max(f.browIn,f.browOut+f.browOutL)*1.1),Math.min(1.2,A*0.2+f.browDown*1.1+f.browIn*0.55+f.sneer*0.6),Math.min(1.2,A*0.4+f.smile*f.cheek*0.9+f.squint*0.5),Math.min(1,f.wet*0.55+f.tear*0.3)); }
  P.headMesh.morphTargetInfluences=MORPHS.map(k=>Math.max(-0.2,Math.min(1.3,inf[k]||0)));
  P.teeth.visible=jaw>0.08||f.teeth>0.5; P.lowTeeth.parent.rotation.x=jaw*0.32; P.lowTeeth.visible=jaw>0.25;
  P.tears.forEach((tr,i)=>{ tr.visible=f.tear>0.05; const k=0.5+f.tear*0.7; tr.scale.set(0.8*k,1.5*k,0.55*k); });
  P.streaks.forEach((s,i)=>{ s.visible=f.tear>0.85; }); (P.wet||[]).forEach(w=>{ w.visible=f.wet>0.3; });
  P.sweat.forEach((s,i)=>{ s.visible=(o.sweat||0)>0.3; s.position.y-= (o.sweat?0:0); });
}
export const HOLD_PROPS=['bottle','phone','cup','crate','envelope','notebook','rice','green'];
