import * as THREE from 'three';
import {buildChar,pose,toon} from './chars3d.js';
import {ENV,PX,skyDome,setTime} from './world3d.js';
const W=1080,H=1920;
const renderer=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true}); renderer.setSize(W,H); renderer.setPixelRatio(1);
renderer.shadowMap.enabled=true; renderer.shadowMap.type=THREE.PCFShadowMap; renderer.outputColorSpace=THREE.SRGBColorSpace; renderer.toneMapping=THREE.ACESFilmicToneMapping; renderer.toneMappingExposure=1.05;
document.body.appendChild(renderer.domElement);
const scene=new THREE.Scene(); scene.fog=new THREE.Fog(0xffffff,25,140);
const camera=new THREE.PerspectiveCamera(30,W/H,0.05,900);
const sky=skyDome(); scene.add(sky);
const hemi=new THREE.HemisphereLight(0xffffff,0x444444,1); scene.add(hemi);
const sun=new THREE.DirectionalLight(0xffffff,2); sun.castShadow=true; sun.shadow.mapSize.set(2048,2048); const sc=sun.shadow.camera; sc.left=-9;sc.right=9;sc.top=9;sc.bottom=-9;sc.near=1;sc.far=60; sun.shadow.bias=-0.0006; sun.shadow.normalBias=0.02;
scene.add(sun); scene.add(sun.target); const L={sky,sun,hemi};
const D=await (await fetch('scene.json')).json(); const B=D.beats; window.SCENE_N=Math.ceil(D.dur*D.fps);
const ACT=['boy','noi','tum','kim','prae','wife']; const CH={}; for(const a of ACT){ CH[a]=buildChar(a); CH[a].userData.seed=(ACT.indexOf(a)*0.37)%1; scene.add(CH[a]); }
const ZOFF={boy:0.05,noi:-0.2,tum:0.15,kim:-0.1,prae:0.25,wife:-0.25};
// ---- props
function propMesh(p){ const g=new THREE.Group();
  const add=(geo,c,x=0,y=0,z=0,sx=1,sy=1,sz=1)=>{ const m=new THREE.Mesh(geo,toon(c)); m.position.set(x,y,z); m.scale.set(sx,sy,sz); m.castShadow=true; g.add(m); return m; };
  if(p==='bigpear'){ add(new THREE.SphereGeometry(0.12,16,12),0xd9ab55,0,-0.08,0.04,1,1.08,1); add(new THREE.CylinderGeometry(0.008,0.008,0.06),0x5a3a20,0,0.05,0.04); }
  if(p==='green'){ add(new THREE.SphereGeometry(0.03,10,8),0xa8cf62,0,-0.02,0.03); }
  if(p==='envelope'){ add(new THREE.BoxGeometry(0.24,0.13,0.012),0xfaf5e6,0,-0.06,0.05); add(new THREE.BoxGeometry(0.05,0.03,0.014),0xd23c3c,0.07,-0.03,0.05); }
  if(p==='bowl'){ add(new THREE.CylinderGeometry(0.1,0.065,0.08,16),0xf4f4f4,0,-0.04,0.06); add(new THREE.SphereGeometry(0.09,12,8),0xffffff,0,-0.01,0.06,1,0.4,1); }
  if(p==='cabbage'){ add(new THREE.SphereGeometry(0.15,14,10),0x78b45a,0,-0.12,0.06,0.95,1.25,0.95); add(new THREE.SphereGeometry(0.1,12,8),0xd8eaa8,0,-0.02,0.08,1,1.2,1); }
  if(p==='jar'){ add(new THREE.SphereGeometry(0.13,14,10),0xa86e3c,0,-0.12,0.06,1,1.1,1); add(new THREE.CylinderGeometry(0.07,0.07,0.04,14),0x7a4e2a,0,0.0,0.06); }
  if(p==='radish'){ add(new THREE.CapsuleGeometry(0.055,0.22,6,10),0xf6f6ec,0,-0.16,0.05); add(new THREE.ConeGeometry(0.07,0.18,6),0x5aa046,0,0.03,0.05); }
  if(p==='strawberry'){ const m=add(new THREE.ConeGeometry(0.045,0.08,10),0xd8232f,0,-0.05,0.05); m.rotation.x=Math.PI; add(new THREE.ConeGeometry(0.03,0.02,6),0x3c8c3c,0,-0.005,0.05); }
  if(p==='bagw'){ add(new THREE.BoxGeometry(0.12,0.16,0.08),0xe8daaf,0,-0.08,0.05); }
  return g; }
const PROP={}; function setProp(a,p,act){ const k=a+':'+p+':'+(act==='eat'||act==='hold'); if(CH[a].userData.pk===k) return; const P=CH[a].userData.P;
  for(const s of [P.lSlot,P.rSlot]) while(s.children.length) s.remove(s.children[0]); CH[a].userData.pk=k; if(!p) return;
  const m=propMesh(p); (act==='eat'?P.lSlot:P.rSlot).add(m); }
// ---- environments cache
const ENVS={}; let curEnv=null;
function env(name){ if(!ENVS[name]){ ENVS[name]=ENV[name](); scene.add(ENVS[name]); } for(const k in ENVS) ENVS[k].visible=(k===name); return ENVS[name]; }
// fx objects
const FX=new THREE.Group(); scene.add(FX);
const branchM=toon(0x5a412d), smallM=toon(0xa8cf62), bagM=toon(0xece0b8), clockM=toon(0xdc3c32), steamM=new THREE.MeshBasicMaterial({color:0xffffff,transparent:true,opacity:0.6});
function clearFX(){ while(FX.children.length) FX.remove(FX.children[0]); }
const ease=k=>{k=Math.max(0,Math.min(1,k)); return k*k*(3-2*k);};
function actorX(e,a,t){ const st=e.st[a]; if(e.moves[a]){ const [x0,x1]=e.moves[a]; const md=Math.min(e.t1-e.t0,Math.abs(x1-x0)/380+0.01); const k=Math.min(1,(t-e.t0)/md);
   const kk=md<0.8?k:(k*k*(3-2*k))*0.35+k*0.65; return [x0+(x1-x0)*kk,k<1,x1>x0?1:-1, Math.abs((x0+(x1-x0)*kk)-x0)]; } return [st.x,false,st.facing||1,0]; }
function env30(e,a,t){ if(e.say&&e.say.who===a){ const env=e.say.env; const fi=Math.floor((t-e.t0)*30); return [env,fi]; } return [null,0]; }
function mouthOf(e,a,t){ const [env,fi]=env30(e,a,t); if(!env||fi<0||fi>=env.length) return 0; return env[fi]>0.12?env[fi]*1.3:0; }
function gestOf(e,a,t){ const [env,fi]=env30(e,a,t); if(!env) return 0; const w=env.slice(Math.max(0,fi-8),fi+8); if(!w.length) return 0; return Math.min(1,w.reduce((x,y)=>x+y,0)/w.length*1.6); }
function hash(s){ let h=0; for(const c of s) h=(h*31+c.charCodeAt(0))%9973; return h; }
const headW={}; const tmp=new THREE.Vector3();
function placeActors(e,t){ const name=e.bg; const heads={};
  for(const a of ACT){ const ch=CH[a], st=e.st[a]; ch.visible=!!st.vis; if(!st.vis) continue;
    let [x,moving,dir,dist]=actorX(e,a,t); let act=st.act||'stand', facing=st.facing||1;
    if(moving){ act='walk'; facing=dir; }
    if(name==='dorm'&&act==='sleep_sit') act='lie';
    const h=ch.userData.S.h; const X=PX(x); let z=ZOFF[a];
    ch.rotation.set(0,0,0); ch.position.set(X,0,z);
    if(act==='lie'){ z=(a==='tum'?-0.95:0.45); ch.position.set(X+0.45,0.15*ch.userData.S.build*h+0.1,z+0.05); ch.rotation.set(0,0,Math.PI/2); }
    else if(act==='sit'||act==='sleep_sit'){ ch.position.z=(name==='van_in'?0.0:z); }
    // หันหน้า: 3/4 เข้ากล้อง, เดินหันข้างมากขึ้น
    if(act!=='lie') ch.rotation.y = moving? facing*1.25 : facing*0.55 + (st.look||0)*0.15;
    const sh=st.shake?Math.sin(t*55)*0.012:0; ch.position.x+=sh;
    const bl=((t+(hash(a)%7)*0.37)%3.6)<0.12;
    pose(ch,{t,act,phase:moving?dist/(464*h):0,face:st.face||'normal',mouth:mouthOf(e,a,t),blink:bl,look:st.look||0,gest:gestOf(e,a,t),seed:ch.userData.seed});
    let pr=st.prop; if(Array.isArray(pr)) pr=pr[0]; setProp(a,pr,act);
    ch.updateMatrixWorld(true); ch.userData.P.head.getWorldPosition(tmp); heads[a]=tmp.clone(); heads[a].facing=facing; }
  // เก้าอี้พลาสติกเตี้ยตอนกินข้าว
  return heads; }
const stools=[]; for(let i=0;i<6;i++){ const s=new THREE.Mesh(new THREE.CylinderGeometry(0.17,0.2,0.36,12),toon([0xe04a3c,0x3c78c8,0x46a050][i%3])); s.position.y=0.18; s.castShadow=true; s.receiveShadow=true; stools.push(s); scene.add(s); }
function fx(e,t,heads){ clearFX(); const lt=t-e.t0, d=Math.max(0.01,e.t1-e.t0), f=e.fx;
  stools.forEach(s=>s.visible=false);
  if(e.bg==='lunch'){ let i=0; for(const a of ACT){ const st=e.st[a]; if(st.vis&&(st.act==='sit'||st.act==='sleep_sit')){ const s=stools[i++]; s.visible=true; s.position.set(CH[a].position.x,0.18,CH[a].position.z-0.05);} } }
  if(e.bg==='van_out'&&ENVS.van_out) ENVS.van_out.userData.van.position.x=-6+lt/d*12;
  if(e.bg==='van_in'&&ENVS.van_in){ ENVS.van_in.userData.scroll.position.x=((t*7.5)%19.2); ENVS.van_in.position.y=Math.sin(t*19)*0.006; }
  for(const a of ACT){ const ch=CH[a]; if(ch.visible&&ch.userData.lying){ const bl=new THREE.Mesh(new THREE.CapsuleGeometry(0.2,0.75,4,10),toon(a==='tum'?0xe8b0a0:0xb8c8e8)); bl.rotation.z=Math.PI/2; bl.scale.set(0.9,1,1.25); bl.position.set(ch.position.x-0.05,0.2,ch.position.z+0.02); bl.castShadow=true; FX.add(bl);} }
  if(!f) return;
  if(f==='alarm'){ const s=Math.sin(t*60)*0.02; const c=new THREE.Mesh(new THREE.CylinderGeometry(0.11,0.11,0.07,16),clockM); c.rotation.x=Math.PI/2; c.position.set(1.35+s,0.13,0.55); FX.add(c);
    const fc=new THREE.Mesh(new THREE.CircleGeometry(0.085,16),new THREE.MeshBasicMaterial({color:0xffffff})); fc.position.set(1.35+s,0.13,0.59); FX.add(fc);
    for(const sx of [-1,1]){ const b=new THREE.Mesh(new THREE.SphereGeometry(0.04,8,6),clockM); b.position.set(1.35+s+sx*0.07,0.25,0.55); FX.add(b);} }
  if(['thin_k','thin_b','bag_k','bag_b','bigdrop'].includes(f)){
    const who=(f.endsWith('_k'))?'kim':'boy'; const ch=CH[who]; const fac=e.st[who].facing||1; const bx=ch.position.x+fac*0.4, by=2.02, bz=0.32;
    const br=new THREE.Mesh(new THREE.CylinderGeometry(0.035,0.045,1.1,8),branchM); br.rotation.z=Math.PI/2+0.08; br.position.set(bx,by,bz); FX.add(br);
    const lv=new THREE.Mesh(new THREE.IcosahedronGeometry(0.28,1),toon(0x5e9e44)); lv.scale.set(1.4,0.5,1); lv.position.set(bx+0.25,by+0.15,bz-0.1); FX.add(lv);
    if(f.startsWith('thin')){ const n=Math.max(1,5-Math.floor(4*Math.min(1,lt/(d*0.85))));
      for(let k=0;k<5;k++){ const big=k===2; if(!big&&!((k<2&&n>k+3)||(k>2&&n>k-1))) continue; const m=new THREE.Mesh(new THREE.SphereGeometry(big?0.045:0.032,10,8),smallM); m.position.set(bx-0.12+k*0.06,by-0.08-Math.abs(k-2)*0.015,bz+0.04); FX.add(m); }
      const ph=(lt*1.4)%1; const fall=new THREE.Mesh(new THREE.SphereGeometry(0.032,10,8),smallM); fall.position.set(bx+0.12,by-0.1-ph*ph*1.9,bz+0.05); FX.add(fall);
      if(f==='thin_b'){ const bk=new THREE.Mesh(new THREE.CylinderGeometry(0.17,0.13,0.3,14,1,true),toon(0x4678c8)); bk.material.side=THREE.DoubleSide; bk.position.set(ch.position.x-fac*0.35,0.15,0.35); FX.add(bk);
        const fill=new THREE.Mesh(new THREE.CylinderGeometry(0.16,0.16,0.02,14),toon(0xa8cf62)); fill.position.set(ch.position.x-fac*0.35,0.26,0.35); FX.add(fill);} }
    else if(f.startsWith('bag')){ const k=Math.min(1,lt/(d*0.7)); const m=new THREE.Mesh(new THREE.SphereGeometry(0.045,10,8),smallM); m.position.set(bx,by-0.09,bz+0.04); FX.add(m);
      const bag=new THREE.Mesh(new THREE.BoxGeometry(0.12,0.2*k+0.02,0.1),bagM); bag.position.set(bx,by-0.04-0.1*k,bz+0.04); FX.add(bag); }
    else { const k=Math.max(0,Math.min(1,(lt-0.8)/0.8)); const m=new THREE.Mesh(new THREE.SphereGeometry(0.045,10,8),smallM); m.position.set(bx,Math.max(0.05,by-0.09-k*k*1.95),bz+0.05); FX.add(m); } }
  if(f==='spicy'&&heads.kim){ for(let k=0;k<4;k++){ const p=((t*0.9+k*0.25)%1); const s=new THREE.Mesh(new THREE.SphereGeometry(0.05+p*0.06,10,8),steamM); s.position.set(heads.kim.x-0.15+k*0.1,heads.kim.y+0.3+p*0.5,heads.kim.z+0.1); FX.add(s);} }
}
function cameraFor(e,t,heads){ const cam=e.cam||['wide']; const lt=t-e.t0, d=Math.max(0.01,e.t1-e.t0), k=lt/d; let w,cx,cy; const bg=e.bg;
  const wy={dorm:1.35,van_in:1.1,lunch:1.5}[bg]||1.85;
  if(cam[0]==='wide'){ w=3.4-0.25*k; cx=0.1; cy=wy; if(bg==='van_out') { w=6.5; cy=2.6; } }
  else if(cam[0]==='pan'){ w=2.8; cx=PX(cam[1])+(PX(cam[2])-PX(cam[1]))*ease(k); cy=2.5-0.6*ease(k); }
  else if(cam[0]==='close'){ const h=heads[cam[1]]||new THREE.Vector3(0,1.5,0); w=1.3-0.1*k; cx=h.x; cy=h.y-w*16/9*0.12; if(CH[cam[1]]&&CH[cam[1]].userData.lying){ w=2.0-0.1*k; cx=h.x+0.6; cy=h.y+0.6; } }
  else if(cam[0]==='two'){ const hs=cam.slice(1).filter(a=>heads[a]).map(a=>heads[a]); const xs=hs.map(h=>h.x); const hy=Math.max(...hs.map(h=>h.y),0.6);
    w=Math.max(2.0,(Math.max(...xs)-Math.min(...xs))+1.25)-0.1*k; cx=(Math.max(...xs)+Math.min(...xs))/2; cy=hy-w*16/9*0.2; }
  else if(cam[0]==='track'){ const h=heads[cam[1]]||new THREE.Vector3(0,1.5,0); w=2.8; cx=h.x+0.35; cy=1.75; }
  const vf=THREE.MathUtils.degToRad(camera.fov), hf=2*Math.atan(Math.tan(vf/2)*camera.aspect); const dist=(w/2)/Math.tan(hf/2);
  const drift=Math.sin(t*0.4)*0.04;
  camera.position.set(cx+dist*0.1+drift,cy+dist*0.07,dist); camera.lookAt(cx,cy,0); }
let lastBeat=-1;
window.renderFrame=function(fi){ const t=fi/D.fps; if(t>=D.body) return '';
  let i=B.findIndex(b=>b.t0<=t&&t<b.t1); if(i<0) i=B.length-1; let e=B[i], tt=t;
  if(e.card) return '';
  if(e.freeze){ e=B[i-1]; tt=e.t1-0.05; }
  const g=env(e.bg); const kk=(tt-e.t0)/Math.max(0.01,e.t1-e.t0);
  setTime(scene,L,e.tod,e.tod_to,kk,!!g.userData.indoor);
  if(g.userData.indoor){ scene.background=new THREE.Color(e.bg==='dorm'?0x241c18:0x202228); scene.fog.near=60; } else scene.fog.near=25;
  sky.visible=!g.userData.indoor;
  const heads=placeActors(e,tt); fx(e,tt,heads); cameraFor(e,tt,heads);
  renderer.render(scene,camera); return renderer.domElement.toDataURL('image/jpeg',0.93); };
window.READY=true;
