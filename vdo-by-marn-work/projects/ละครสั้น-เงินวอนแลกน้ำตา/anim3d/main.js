// "เงินวอนแลกน้ำตา" — ตัวเล่นฉาก 3D: อ่าน scene.json → วางตัวละคร/อารมณ์/พร็อพ/กล้อง ทีละเฟรม
import * as THREE from 'three';
import {buildHuman,animate,faceParams,lerpObj} from './human.js';
import {ENV,PX,skyDome,setTime,std} from './world.js';
const W=1080,H=1920;
const renderer=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true}); renderer.setSize(W,H); renderer.setPixelRatio(1);
renderer.shadowMap.enabled=true; renderer.shadowMap.type=THREE.PCFSoftShadowMap; renderer.outputColorSpace=THREE.SRGBColorSpace; renderer.toneMapping=THREE.ACESFilmicToneMapping;
document.body.appendChild(renderer.domElement);
const scene=new THREE.Scene(); scene.fog=new THREE.Fog(0xffffff,30,160);
const camera=new THREE.PerspectiveCamera(30,W/H,0.03,900);
const sky=skyDome(); scene.add(sky);
const hemi=new THREE.HemisphereLight(0xffffff,0x444444,1); scene.add(hemi);
const sun=new THREE.DirectionalLight(0xffffff,2); sun.castShadow=true; sun.shadow.mapSize.set(2048,2048); const sc=sun.shadow.camera; sc.left=-6;sc.right=6;sc.top=6;sc.bottom=-6;sc.near=1;sc.far=60;
sun.shadow.bias=-0.0006; sun.shadow.normalBias=0.02; sun.shadow.radius=3; scene.add(sun); scene.add(sun.target); const L={sky,sun,hemi};
const fill=new THREE.DirectionalLight(0xffffff,0.0); scene.add(fill); scene.add(fill.target); // ไฟเสริมหน้า (key light แบบภาพยนตร์)
const D=await (await fetch('scene.json')).json(); const B=D.beats; window.SCENE_N=Math.ceil(D.dur*D.fps);
const ACT=['ek','fon','tong','kim','bua','phum','w1','w2']; const used=new Set(); for(const b of B) for(const a in b.st) if(b.st[a].vis) used.add(a);
const CH={}; for(const a of ACT){ if(!used.has(a)) continue; CH[a]=buildHuman(a); scene.add(CH[a]); }
const ZOFF={ek:0,fon:0.12,tong:-0.1,kim:0.05,bua:0,phum:0.1,w1:-0.35,w2:-0.5};
const ease=k=>{k=Math.max(0,Math.min(1,k)); return k*k*(3-2*k);};
function hash(s){ let h=0; for(const c of s) h=(h*31+c.charCodeAt(0))%9973; return h; }
// ---- props
function propMesh(p){ const g=new THREE.Group();
  const add=(geo,m,x=0,y=0,z=0,sx=1,sy=1,sz=1)=>{ const me=new THREE.Mesh(geo,m.isMaterial?m:std(m)); me.position.set(x,y,z); me.scale.set(sx,sy,sz); me.castShadow=true; g.add(me); return me; };
  if(p==='phone'){ add(new THREE.BoxGeometry(0.075,0.155,0.009),std(0x15161a,{roughness:0.3,metalness:0.4}),0,-0.06,0.03); const scr=add(new THREE.PlaneGeometry(0.068,0.145),new THREE.MeshStandardMaterial({color:0x000000,emissive:0x9ab8e8,emissiveIntensity:1.2}),0,-0.06,0.0352); g.userData.screen=scr;
    const pl=new THREE.PointLight(0xa8c4ff,0,1.5,1.2); pl.position.set(0,-0.06,0.25); g.add(pl); g.userData.light=pl; }
  if(p==='bottle'){ add(new THREE.CylinderGeometry(0.03,0.032,0.2,14),new THREE.MeshPhysicalMaterial({color:0xcfe6f4,roughness:0.05,transparent:true,opacity:0.55,clearcoat:1}),0,-0.06,0.03); add(new THREE.CylinderGeometry(0.014,0.014,0.025,10),0x2a6ab0,0,0.055,0.03); }
  if(p==='cup'){ add(new THREE.CylinderGeometry(0.038,0.03,0.09,16),0xf2eee6,0,-0.04,0.04); add(new THREE.CylinderGeometry(0.035,0.035,0.004,16),0x4a2a18,0,0.0,0.04); }
  if(p==='envelope'){ add(new THREE.BoxGeometry(0.2,0.11,0.006),0xf6f1e4,0,-0.05,0.04); add(new THREE.BoxGeometry(0.045,0.025,0.008),0xb83a30,0.06,-0.02,0.04); }
  if(p==='notebook'){ add(new THREE.BoxGeometry(0.13,0.18,0.012),0x2e4a7a,0,-0.06,0.04); add(new THREE.BoxGeometry(0.12,0.17,0.013),0xf4f0e4,0.004,-0.06,0.04); }
  if(p==='rice'){ add(new THREE.CylinderGeometry(0.06,0.04,0.05,16),0xf4f4f0,0,-0.03,0.05); add(new THREE.SphereGeometry(0.055,12,8),0xfbfaf4,0,-0.01,0.05,1,0.4,1); }
  if(p==='green'){ add(new THREE.SphereGeometry(0.028,12,10),0x9ac85a,0,-0.03,0.035); add(new THREE.CylinderGeometry(0.003,0.003,0.02),0x4a3a20,0,0.0,0.035); }
  if(p==='crate'){ add(new THREE.BoxGeometry(0.5,0.28,0.34),std(0x2a6ab0,{roughness:0.6}),0,0,0); for(let k=0;k<6;k++) add(new THREE.SphereGeometry(0.05,10,8),0xc8a050,-0.18+k*0.07,0.15,0.0); }
  return g; }
const TWOHAND=['crate']; const LEFT={};
function setProp(a,p){ const ch=CH[a], P=ch.userData.P; if(ch.userData.pk===p) return; ch.userData.pk=p;
  for(const h of [P.lHand,P.rHand,P.chest]) for(const c of [...h.children]) if(c.userData.isProp) h.remove(c);
  ch.userData.prop=null; if(!p) return; const m=propMesh(p); m.userData.isProp=true;
  if(TWOHAND.includes(p)){ m.position.set(0,-0.14,0.3); P.chest.add(m); } else P.rHand.add(m);
  ch.userData.prop=m; }
// ---- environments
const ENVS={}; function env(name){ if(!ENVS[name]){ ENVS[name]=ENV[name](); ENVS[name].traverse(o=>{ if(o.isMesh&&o.receiveShadow===undefined) o.receiveShadow=true; }); scene.add(ENVS[name]); } for(const k in ENVS) ENVS[k].visible=(k===name); return ENVS[name]; }
const FX=new THREE.Group(); scene.add(FX); function clearFX(){ while(FX.children.length){ const c=FX.children.pop(); } }
const vaporM=new THREE.MeshBasicMaterial({color:0xffffff,transparent:true,opacity:0.18,depthWrite:false});
const stools=[]; for(let i=0;i<6;i++){ const s=new THREE.Group(); const m=std([0xd84a3a,0x3a78c8,0x4aa050][i%3],{roughness:0.5}); const top=new THREE.Mesh(new THREE.CylinderGeometry(0.16,0.16,0.03,18),m); s.add(top);
  for(const [x,z] of [[-0.1,-0.1],[0.1,-0.1],[-0.1,0.1],[0.1,0.1]]){ const l=new THREE.Mesh(new THREE.CylinderGeometry(0.015,0.02,1,6),m); l.position.set(x,-0.5,z); l.rotation.set(z*0.8,0,-x*0.8); s.add(l); } s.traverse(o=>{o.castShadow=true;o.receiveShadow=true;}); stools.push(s); scene.add(s); }
const blankets={}; function blanket(a){ if(!blankets[a]){ const m=new THREE.Mesh(new THREE.CapsuleGeometry(0.2,0.85,6,16),std(a==='fon'?0xc89098:0x6a80a8,{roughness:0.95})); m.rotation.z=Math.PI/2; m.scale.set(0.75,1,1.3); m.castShadow=true; m.receiveShadow=true; scene.add(m); blankets[a]=m; } return blankets[a]; }
// ---- actors
function actorX(e,a,t){ const st=e.st[a]; if(e.moves[a]){ const [x0,x1]=e.moves[a]; const md=Math.min(e.t1-e.t0-0.1,Math.abs(x1-x0)/300+0.3); const k=Math.min(1,(t-e.t0)/md);
   const kk=ease(k)*0.4+k*0.6; return [x0+(x1-x0)*kk,k<1&&Math.abs(x1-x0)>40,x1>x0?1:-1,Math.abs((x1-x0)*kk)]; } return [st.x,false,st.facing||0,0]; }
function mouthOf(e,a,t){ if(!e.say||e.say.who!==a) return 0; const env=e.say.env; const fi=Math.floor((t-e.t0)*30); if(fi<0||fi>=env.length) return 0; const v=(env[fi]+(env[fi+1]||0))/2; return v>0.08?Math.min(1,v*1.4):0; }
function gestOf(e,a,t){ if(!e.say||e.say.who!==a) return 0; const env=e.say.env; const fi=Math.floor((t-e.t0)*30); const w=env.slice(Math.max(0,fi-10),fi+10); if(!w.length) return 0; return Math.min(1,w.reduce((x,y)=>x+y,0)/w.length*1.3); }
function prevFace(i,a){ const e=B[i]; if(e.sfirst||i===0) return null; const p=B[i-1]; if(p.sid!==e.sid||!p.st[a]) return null; return p.st[a].face; }
const SITS=['sit','sit_turn','sleep_sit','laugh_sit','eat_sit','write_sit','offer'];
const tmp=new THREE.Vector3();
function placeActors(i,e,t,g){ const heads={}, lt=t-e.t0; let si=0; stools.forEach(s=>s.visible=false); for(const k in blankets) blankets[k].visible=false;
  const speaker=e.say?e.say.who:null; const vis=ACT.filter(a=>CH[a]&&e.st[a]&&e.st[a].vis);
  for(const a of ACT){ const ch=CH[a]; if(!ch) continue; const st=e.st[a]; ch.visible=!!(st&&st.vis); if(!ch.visible) continue;
    let [x,moving,dir,dist]=actorX(e,a,t); let act=st.act||'stand'; if(moving) act=act==='carry'?'carry_walk':'walk';
    const S=ch.userData.S; let X=PX(x), z=(st.z!==undefined?st.z:0)+ZOFF[a]*(g.userData.indoor?0.3:1);
    let ry=moving?dir*1.35:(st.facing||0)*0.62;
    ch.position.set(X,0,z); ch.rotation.set(0,ry,0);
    if(act==='lie'){ ch.position.set(X+0.78*S.h,0.2,z); ch.rotation.set(0,0,0); const bk=blanket(a); bk.visible=true; bk.position.set(X+0.4*S.h,0.22,z+0.02); }
    if(SITS.includes(act)&&e.bg!=='van_in'){ const s=stools[si++]; if(s){ s.visible=true; const sy=g.userData.seat||0.45; s.position.set(X+Math.sin(ry)*-0.05,sy-0.015,z-0.05); s.children.slice(1).forEach(l=>{ l.scale.y=sy; l.position.y=-sy/2; }); } }
    const prev=prevFace(i,a); const fNow=faceParams(st.face||'neutral'); const face=prev&&prev!==st.face?lerpObj(faceParams(prev),fNow,ease(lt/0.8)):fNow;
    // หันศีรษะหาผู้พูด / ผู้ฟังหันหาคนพูด
    let lookYaw=0, lookPitch=0; const tgt=speaker&&speaker!==a&&CH[speaker]&&e.st[speaker].vis?speaker:(speaker===a?vis.find(b=>b!==a):null);
    if(tgt&&act!=='lie'){ const dx=PX(actorX(e,tgt,t)[0])-X, dz=((e.st[tgt].z||0)+ZOFF[tgt])-z; let yaw=Math.atan2(dx,dz+0.6)-ry; yaw=Math.max(-0.75,Math.min(0.75,yaw)); lookYaw=yaw*(speaker===a?0.45:0.8)*ease(lt/0.5+0.3); }
    if(st.look) lookYaw+=st.look*0.4;
    const pr=Array.isArray(st.prop)?st.prop[0]:st.prop; setProp(a,pr);
    animate(ch,{t:t+hash(a)*0.13,lt,act,phase:moving?dist/(470*S.h):0,face,mouth:mouthOf(e,a,t),speaking:speaker===a,gest:gestOf(e,a,t),lookYaw,lookPitch,seatY:g.userData.seat||0.45,sweat:st.sweat||0,hold:pr?(TWOHAND.includes(pr)?{l:1,r:1}:{r:1}):null});
    ch.updateMatrixWorld(true); ch.userData.P.head.getWorldPosition(tmp); heads[a]=tmp.clone(); heads[a].ry=ry; heads[a].act=act;
    const pm=ch.userData.prop; if(pm&&pm.userData.light){ const dark=['night','late','predawn'].includes(e.tod); pm.userData.light.intensity=dark?0.7:0; const ring=(e.fx==='ring'||e.fx==='buzz')?0.6+0.4*Math.abs(Math.sin(t*6)):1; pm.userData.screen.material.emissiveIntensity=(dark?1.6:1.0)*ring; }
    if(st.vapor&&heads[a]){ for(let k=0;k<3;k++){ const p=((t*0.5+k/3+hash(a)*0.01)%1); const breathing=Math.sin(t*1.6+hash(a))>0.2; if(!breathing) continue; const v=new THREE.Mesh(new THREE.SphereGeometry(0.03+p*0.07,10,8),vaporM); v.material=vaporM.clone(); v.material.opacity=0.16*(1-p);
      v.position.set(heads[a].x+Math.sin(ry)*(0.12+p*0.25),heads[a].y-0.06+p*0.08,heads[a].z+Math.cos(ry)*(0.12+p*0.25)); FX.add(v); } }
  }
  return heads; }
// ---- fx
function fx(e,t,heads,g){ const lt=t-e.t0, d=Math.max(0.01,e.t1-e.t0), f=e.fx;
  if(e.bg==='van_out'&&g.userData.van){ g.userData.van.position.x=-7+lt/d*13; }
  if(e.bg==='van_in'){ g.userData.scroll.position.x=((t*6)%14.4); g.position.y=Math.sin(t*17)*0.004+Math.sin(t*5.3)*0.003; for(const a in CH) if(CH[a].visible) CH[a].position.y+=Math.sin(t*17+hash(a))*0.004; }
  if(g.userData.bulb){ g.userData.bulb.intensity={night:9,late:2.2,predawn:4}[e.tod]||5; }
  if(g.userData.heater){ g.userData.heater.intensity=2.6+0.3*Math.sin(t*3.1)+0.15*Math.sin(t*7.7); }
  if(g.userData.door){ g.userData.door.rotation.y=f==='door'?-Math.min(1.4,ease(lt/1.2)*1.4):0; }
  if(!f) return;
  if(f==='alarm'){ const s=Math.sin(t*70)*0.004; const ph=new THREE.Mesh(new THREE.BoxGeometry(0.075,0.01,0.155),std(0x111214,{roughness:0.3})); ph.position.set(PX(1150)-1.05+s,0.1,0.55); FX.add(ph);
    const scr=new THREE.Mesh(new THREE.PlaneGeometry(0.068,0.145),new THREE.MeshBasicMaterial({color:Math.sin(t*8)>0?0xfff2c0:0xa8c8ff})); scr.rotation.x=-Math.PI/2; scr.position.set(PX(1150)-1.05+s,0.106,0.55); FX.add(scr);
    const pl=new THREE.PointLight(0xc8d8ff,0.8+0.6*Math.max(0,Math.sin(t*8)),1.6,1.5); pl.position.set(PX(1150)-1.05,0.25,0.55); FX.add(pl); }
  if(f==='thin_k'||f==='bigdrop'){ const k=heads.kim||heads.ek; if(k){ const ph=(lt*0.9)%1; const m=new THREE.Mesh(new THREE.SphereGeometry(f==='bigdrop'?0.045:0.026,12,10),std(0x9ac85a,{roughness:0.5})); const fall=f==='bigdrop'?Math.max(0,Math.min(1,(lt-0.6)/0.7)):ph; m.position.set(k.x+0.3,Math.max(0.03,1.7-fall*fall*1.67),k.z+0.25); FX.add(m); } }
  if(f==='photo'&&g.userData.photo){ const pl=new THREE.PointLight(0xffe0b0,0.5,1.2); pl.position.copy(g.userData.photo.position).add(new THREE.Vector3(0,0,0.4)); FX.add(pl); }
}
// ---- cameras (เลนส์ยาวแบบภาพยนตร์ + กล้องมือถือเบา ๆ + ดอลลี่ช้า)
function noise(t,s){ return Math.sin(t*0.9+s)*0.5+Math.sin(t*2.3+s*1.7)*0.3+Math.sin(t*5.1+s*0.3)*0.2; }
function cameraFor(e,t,heads){ const cam=e.cam||['wide']; const lt=t-e.t0, d=Math.max(0.01,e.t1-e.t0), k=lt/d; const bg=e.bg; const hs=Object.values(heads);
  let tgt=new THREE.Vector3(0,1.2,0), fh=2.0, fov=30, dir=new THREE.Vector3(0.15,0.08,1), push=0.05;
  const H_=a=>heads[a]||hs[0]||new THREE.Vector3(0,1.4,0);
  const front=a=>{ const h=H_(a); const ry=h.ry||0; return new THREE.Vector3(Math.sin(ry)*0.55+0.08,0.07,Math.max(0.6,Math.cos(ry))); };
  switch(cam[0]){
   case 'wide': { const xs=hs.map(h=>h.x), ys=hs.map(h=>h.y); const cx=xs.length?(Math.min(...xs)+Math.max(...xs))/2:0; const cy=ys.length?Math.min(...ys):1.2; const spread=xs.length?Math.max(...xs)-Math.min(...xs):0;
     fh=Math.max(3.2,(spread+1.6)*16/9*0.75); tgt.set(cx,Math.max(0.7,cy-0.35),0); fov=34; dir.set(0.22,0.22,1); push=0.08; if(bg==='van_out'){ fh=7; tgt.set(0,1.4,-2); dir.set(0.4,0.12,1); }
     if(bg==='room'){ fh=Math.min(fh,2.3); tgt.y=0.6; dir.set(0.3,0.28,1); } if(bg==='van_in'){ fh=2.4; tgt.y=1.0; dir.set(0.1,0.12,1); } break; }
   case 'med': { const h=H_(cam[1]); tgt.set(h.x,h.y-0.28,h.z); fh=1.05; fov=26; dir=front(cam[1]); if(h.y<1.1) dir.y=0.32; push=0.06; break; }
   case 'close': { const h=H_(cam[1]); tgt.set(h.x,h.y-0.07,h.z); fh=0.56; fov=20; dir=front(cam[1]); push=0.05; if(h.act==='lie'){ dir.set(0.1,0.9,0.6); fh=0.6; } break; }
   case 'ecu': { const h=H_(cam[1]); tgt.set(h.x,h.y+0.02,h.z); fh=0.26; fov=16; dir=front(cam[1]); push=0.04; if(h.act==='lie'){ dir.set(0.1,0.9,0.6); } break; }
   case 'two': { const ps=cam.slice(1).map(H_); const xs=ps.map(p=>p.x); const cx=(Math.min(...xs)+Math.max(...xs))/2; const sp=Math.max(...xs)-Math.min(...xs); const cy=(ps[0].y+ps[1].y)/2;
     fh=Math.max(1.0,(sp+0.55)*16/9); tgt.set(cx,cy-fh*0.12,(ps[0].z+ps[1].z)/2); fov=26; dir.set(0.1,0.1,1); push=0.05; break; }
   case 'ots': { const A=H_(cam[1]), Bh=H_(cam[2]); if(cam[1]===cam[2]){ tgt.set(A.x,A.y-0.05,A.z); fh=0.55; fov=20; dir.set(-0.6,0.05,0.8); break; }
     const v=new THREE.Vector3().subVectors(A,Bh); v.y=0; v.normalize(); const side=new THREE.Vector3(-v.z,0,v.x); if(side.z<0) side.negate(); side.multiplyScalar(0.45);
     const pos=A.clone().add(v.clone().multiplyScalar(0.95)).add(side).add(new THREE.Vector3(0,0.06,0)); camera.fov=24; camera.updateProjectionMatrix(); const look=Bh.clone().add(new THREE.Vector3(0,-0.06,0));
     pos.lerp(A.clone().add(v.clone().multiplyScalar(0.62)).add(side),k*0.3); pos.x+=noise(t,1)*0.006; pos.y+=noise(t,2)*0.004; camera.position.copy(pos); camera.lookAt(look); return; }
   case 'track': { const h=H_(cam[1]); tgt.set(h.x,h.y-0.25,h.z); fh=1.3; fov=28; dir.set(0.75,0.08,1); push=0; break; }
   case 'insert': { const ch=CH[cam[1]]; const hp=new THREE.Vector3(); if(ch&&ch.userData.prop) ch.userData.prop.getWorldPosition(hp); else if(ch) ch.userData.P.rHand.getWorldPosition(hp); else hp.set(0,1,0);
     if(e.fx==='photo'&&ENVS.room&&ENVS.room.visible) hp.copy(ENVS.room.userData.photo.position); tgt.copy(hp); fh=0.32; fov=18; dir.set(0.15,0.25,1); push=0.06; break; }
  }
  fov=fov||30; camera.fov=fov; camera.updateProjectionMatrix(); dir.normalize();
  const dist=(fh/2)/Math.tan(THREE.MathUtils.degToRad(fov)/2)*(1-push*ease(k));
  const pos=tgt.clone().add(dir.multiplyScalar(dist)); pos.x+=noise(t,1)*0.004*dist; pos.y+=noise(t,2)*0.003*dist;
  camera.position.copy(pos); camera.lookAt(tgt.x+noise(t,3)*0.002*dist,tgt.y+noise(t,4)*0.0015*dist,tgt.z);
  // ไฟหลักเสริม (key) จากด้านกล้อง ทำให้หน้าไม่มืดในฉากกลางคืน
  const side=new THREE.Vector3().subVectors(camera.position,tgt).normalize(); const rt=new THREE.Vector3(side.z,0,-side.x); fill.position.copy(tgt).add(side.multiplyScalar(2)).add(rt.multiplyScalar(1.6)).add(new THREE.Vector3(0,1.3,0)); fill.target.position.copy(tgt); }
window.renderFrame=function(fi){ const t=fi/D.fps; if(t>=D.body) return '';
  let i=B.findIndex(b=>b.t0<=t&&t<b.t1); if(i<0) i=B.length-1; let e=B[i], tt=t;
  if(e.card) return '';
  if(e.freeze){ i=i-1; e=B[i]; tt=e.t1-0.05; }
  const g=env(e.bg); const kk=(tt-e.t0)/Math.max(0.01,e.t1-e.t0); const tod=e.tod_to&&kk>0.5?e.tod_to:e.tod; const indoor=!!g.userData.indoor;
  setTime(scene,L,renderer,tod,indoor); sky.visible=!indoor||e.bg==='van_in';
  if(indoor){ scene.background=new THREE.Color({room:0x120e0c,home:0x101410,van_in:0x202430}[e.bg]||0x101010); scene.fog.near=40; } else scene.fog.near=30;
  const dark=['night','late','predawn'].includes(tod);
  fill.intensity=e.phone?1.3:dark?0.7:(indoor?0.9:0.55); fill.color.set(e.phone?0xdde6ff:dark?0xb8c8ff:0xfff0e0);
  clearFX(); const heads=placeActors(i,e,tt,g); fx(e,tt,heads,g); cameraFor(e,tt,heads);
  for(const a in heads){ if(e.cam&&e.cam.slice(1).includes(a)) continue; const ch=CH[a]; const p=heads[a]; if(camera.position.distanceTo(p)<0.7||(camera.position.distanceTo(new THREE.Vector3(p.x,p.y-0.5,p.z))<0.6)) ch.visible=false; }
  const fc=heads[e.cam&&e.cam[1]]; if(fc){ sun.target.position.set(fc.x,0,fc.z); sun.position.add(sun.target.position); }
  renderer.render(scene,camera); return renderer.domElement.toDataURL('image/jpeg',0.92); };
window.READY=true;
