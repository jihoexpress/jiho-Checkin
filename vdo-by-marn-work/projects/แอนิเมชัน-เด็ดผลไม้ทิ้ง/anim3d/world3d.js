// ฉาก 3D ชนบทเกาหลี: ไร่สาลี่ แปลงผักกาด โรงเรือนสตรอว์เบอร์รี หอพัก รถตู้ ลานบ้าน + ท้องฟ้า/แสงตามเวลา
import * as THREE from 'three';
import {toon} from './chars3d.js';
export const PX=x=>(x-1200)/560;
const C=c=>new THREE.Color(c[0]/255,c[1]/255,c[2]/255);
export const SKY={predawn:[[14,20,52],[40,46,96]],dawn:[[60,70,140],[250,170,120]],morning:[[120,180,235],[215,232,245]],late_morning:[[105,170,235],[205,228,245]],
 noon:[[90,160,235],[200,225,245]],afternoon:[[110,165,225],[240,225,200]],golden:[[130,160,210],[250,200,130]],sunset:[[70,70,140],[250,140,90]]};
// แสงแดด: [มุมสูง, มุมทิศ, สี, ความแรง, สีฟ้า(hemi), สีพื้น(hemi), ความแรง hemi]
export const LIGHT={predawn:[0.6,0.6,0x8090d0,1.0,0x5868a8,0x302838,1.0],dawn:[0.12,-0.9,0xffb080,1.2,0x8090c0,0x604840,0.8],
 morning:[0.75,-0.6,0xfff2dc,2.3,0xbfdcff,0x7a6a50,1.0],late_morning:[0.95,-0.4,0xfff6e6,2.5,0xc0dcff,0x7a6a50,1.05],noon:[1.25,-0.2,0xffffff,2.6,0xc8e0ff,0x807050,1.1],
 afternoon:[0.8,0.5,0xffecd0,2.3,0xbcd4f0,0x806a50,1.0],golden:[0.32,0.75,0xffc880,2.2,0xa0b4e0,0x806040,0.9],sunset:[0.1,0.9,0xff9060,1.6,0x7070b0,0x704050,0.75]};
const rng=s=>()=>{s=(s*16807)%2147483647;return (s-1)/2147483646;};
function inst(geo,mat,list,shadow=true){ const m=new THREE.InstancedMesh(geo,mat,list.length); const o=new THREE.Object3D();
  list.forEach((p,i)=>{o.position.set(p[0],p[1],p[2]); o.rotation.set(p[4]||0,p[5]||0,p[6]||0); const s=p[3]||1; o.scale.set(s*(p[7]||1),s*(p[8]||1),s*(p[9]||1)); o.updateMatrix(); m.setMatrixAt(i,o.matrix);});
  m.castShadow=shadow; m.receiveShadow=true; return m; }
function box(w,h,d,c,x,y,z,sh=true){ const m=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),toon(c)); m.position.set(x,y,z); m.castShadow=sh; m.receiveShadow=true; return m; }
function ground(c,w=200,d=200,z=-60){ const g=new THREE.Mesh(new THREE.PlaneGeometry(w,d),toon(c)); g.rotation.x=-Math.PI/2; g.position.z=z+d/2-40; g.receiveShadow=true; return g; }
export function skyDome(){ const mat=new THREE.ShaderMaterial({side:THREE.BackSide,depthWrite:false,fog:false,uniforms:{top:{value:new THREE.Color()},bot:{value:new THREE.Color()},sun:{value:new THREE.Vector3(0,1,0)},sunc:{value:new THREE.Color()}},
  vertexShader:'varying vec3 vw; void main(){ vw=normalize(position); gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }',
  fragmentShader:'uniform vec3 top,bot,sunc,sun; varying vec3 vw; void main(){ float h=clamp(vw.y*1.6+0.08,0.,1.); vec3 c=mix(bot,top,pow(h,0.7)); float s=max(dot(vw,normalize(sun)),0.); c+=sunc*(pow(s,400.)*1.5+pow(s,8.)*0.25); gl_FragColor=vec4(c,1.); }'});
  const m=new THREE.Mesh(new THREE.SphereGeometry(400,32,16),mat); m.renderOrder=-1; return m; }
function hills(g,seed,col,zbase=-70){ const r=rng(seed); const mat=new THREE.MeshLambertMaterial({color:col,flatShading:true});
  for(let i=0;i<14;i++){ const h=8+r()*16, rad=18+r()*20; const m=new THREE.Mesh(new THREE.ConeGeometry(rad,h,7,1),mat); m.position.set(-90+i*14+r()*6,h/2-1,zbase-r()*40); m.rotation.y=r()*3; g.add(m);} }
function tree(g,x,z,s,leaf=0x4e8a3c,trunk=0x6a4a32,fruit=null,seed=1){ const r=rng(seed);
  const t=new THREE.Mesh(new THREE.CylinderGeometry(0.12*s,0.18*s,2.2*s,8),toon(trunk)); t.position.set(x,1.1*s,z); t.castShadow=true; g.add(t);
  const L=[]; for(let i=0;i<16;i++) L.push([x+(r()-0.5)*2.4*s,2.3*s+(r()-0.3)*1.2*s,z+(r()-0.5)*1.6*s,(0.55+r()*0.4)*s]); g.add(inst(new THREE.IcosahedronGeometry(1,1),toon(leaf),L));
  if(fruit){ const F=[]; for(let i=0;i<22;i++) F.push([x+(r()-0.5)*2.6*s,2.0*s+(r()-0.3)*1.2*s,z+0.3+(r()-0.2)*1.2*s,0.1*s]); g.add(inst(new THREE.SphereGeometry(1,10,8),toon(fruit),F)); } }
function trellis(g,fruit,seed){ // แถวสาลี่บนค้าง: ลำต้นเตี้ย กิ่งแผ่ตามลวด หลังคาใบไม้ระดับ 2.1 ม.
  const r=rng(seed), trunks=[], leaves=[], fr=[], bags=[], poles=[];
  for(const z of [-1.6,-4.4,-7.2,-10,-12.8,-15.6,-18.4]) for(let x=-14;x<=14;x+=2.6){ const xx=x+(r()-0.5)*0.4;
    trunks.push([xx,0.85,z,1,0,0,(r()-0.5)*0.2]);
    for(let k=0;k<7;k++){ const lx=xx+(r()-0.5)*2.8, lz=z+(r()-0.5)*2.2; leaves.push([lx,2.15+r()*0.25,lz,0.55+r()*0.35,0,r()*3,0,1,0.45,1]); }
    for(let k=0;k<(fruit==='big'?9:14);k++){ const fx=xx+(r()-0.5)*2.6, fz=z+(r()-0.5)*2.0; fr.push([fx,1.78+r()*0.18,fz,fruit==='big'?0.13:0.05,0,0,0,1,fruit==='big'?1.15:1,1]); } }
  for(const z of [-1.6,-4.4,-7.2,-10]) for(let x=-15;x<=15;x+=5.2) poles.push([x,1.1,z-1.3,1]);
  g.add(inst(new THREE.CylinderGeometry(0.1,0.16,1.7,7),toon(0x6e4c34),trunks));
  g.add(inst(new THREE.IcosahedronGeometry(1,1),toon(fruit==='big'?0x5c8a3a:0x5e9e44),leaves));
  g.add(inst(new THREE.SphereGeometry(1,10,8),toon(fruit==='big'?0xd9ab55:0xa8cf62),fr));
  g.add(inst(new THREE.CylinderGeometry(0.04,0.04,2.2,6),toon(0x9a9a9a),poles));
}
function farmhouse(g,x,z,s,roof){ g.add(box(4*s,2.2*s,3*s,0xf0ebe0,x,1.1*s,z)); const r=new THREE.Mesh(new THREE.ConeGeometry(3.3*s,1.4*s,4),toon(roof)); r.rotation.y=Math.PI/4; r.scale.z=0.8; r.position.set(x,2.9*s,z); r.castShadow=true; g.add(r);}
export const ENV={
 orchard:(o)=>{const g=new THREE.Group(); g.add(ground(0x86a85a)); hills(g,3,0x5f8a6a); trellis(g,o&&o.big?'big':'small',7); farmhouse(g,9,-28,1.3,0x3a6eaa); return g;},
 harvest:()=>ENV.orchard({big:true}),
 fields:()=>{const g=new THREE.Group(); g.add(ground(0x9c8058)); hills(g,9,0x6a8a70); farmhouse(g,7,-30,1.2,0x327aa0);
   for(const x of [-9,-4]){ const v=new THREE.Mesh(new THREE.CylinderGeometry(2,2,10,16,1,false,0,Math.PI),new THREE.MeshLambertMaterial({color:0xf2f4f8})); v.rotation.set(0,0,Math.PI/2); v.rotation.order='ZYX'; v.rotation.y=Math.PI/2; v.position.set(x,0,-22); g.add(v);} 
   const r=rng(13), out=[], inn=[]; for(let z=-26;z<=3.5;z+=0.9){ if(Math.abs(z)<0.7) continue; for(let x=-12;x<=12;x+=0.75){ const s=0.28+r()*0.06; const p=[x+(r()-0.5)*0.15,s*0.7,z+(r()-0.5)*0.12,s,0,r()*3,0,1,0.85,1]; out.push(p); inn.push([p[0],s*1.05,p[2],s*0.62,0,0,0,1,1.3,1]); } }
   g.add(inst(new THREE.IcosahedronGeometry(1,1),toon(0x6eaa50),out)); g.add(inst(new THREE.SphereGeometry(1,10,8),toon(0xd2e6a0),inn)); return g;},
 greenhouse:()=>{const g=new THREE.Group(); g.add(ground(0x7a6450)); const ribM=toon(0xc8ccd2);
   for(let z=4;z>-30;z-=2){ const rib=new THREE.Mesh(new THREE.TorusGeometry(4.2,0.05,6,32,Math.PI),ribM); rib.position.set(0,0,z); g.add(rib);} 
   const film=new THREE.Mesh(new THREE.CylinderGeometry(4.25,4.25,36,32,1,true,-Math.PI/2,Math.PI),new THREE.MeshLambertMaterial({color:0xf4f8f4,transparent:true,opacity:0.55,side:THREE.DoubleSide,emissive:0xd8e0d8,emissiveIntensity:0.5}));
   film.rotation.x=Math.PI/2; film.position.z=-13; g.add(film);
   const berries=[], lv=[]; const r=rng(5);
   for(const x of [-2.6,2.6,-3.6,3.6]){ g.add(box(0.8,0.75,34,0xeef0f4,x,0.375,-13)); for(let z=3.5;z>-29;z-=0.35){ lv.push([x+(r()-0.5)*0.5,0.82,z,0.18+r()*0.06,0,r()*3,0,1,0.5,1]); if(r()<0.8) berries.push([x+(x>0?-0.42:0.42),0.68-r()*0.1,z+(r()-0.5)*0.2,0.05,0,0,0,1,1.25,1]); } }
   g.add(inst(new THREE.IcosahedronGeometry(1,1),toon(0x4a9046),lv)); g.add(inst(new THREE.SphereGeometry(1,10,8),toon(0xd8232f),berries)); return g;},
 dorm:()=>{const g=new THREE.Group(); const fl=new THREE.Mesh(new THREE.PlaneGeometry(40,40),toon(0xd6aa5f)); fl.rotation.x=-Math.PI/2; fl.receiveShadow=true; g.add(fl);
   g.add(box(14,7,0.2,0xcfc3aa,0,3.5,-2.6,false)); g.add(box(0.2,7,8,0xc8bca2,-4.2,3.5,1.4,false)); g.add(box(0.2,7,8,0xc8bca2,4.6,3.5,1.4,false));
   g.add(box(1.6,1.1,0.1,0x18234a,-1.7,2.4,-2.48,false)); g.add(box(1.75,0.1,0.14,0x7a5e46,-1.7,1.82,-2.46)); g.add(box(1.75,0.1,0.14,0x7a5e46,-1.7,2.98,-2.46)); g.add(box(0.08,1.2,0.14,0x7a5e46,-1.7,2.4,-2.44));
   const moon=new THREE.Mesh(new THREE.CircleGeometry(0.08,16),new THREE.MeshBasicMaterial({color:0xf2eec8})); moon.position.set(-1.3,2.7,-2.42); g.add(moon);
   g.add(box(0.9,2.3,0.1,0x8c6948,2.25,1.15,-2.5)); const kn=new THREE.Mesh(new THREE.SphereGeometry(0.05,8,6),toon(0xdcbe5a)); kn.position.set(1.95,1.1,-2.43); g.add(kn);
   g.add(box(1.0,1.2,0.5,0x96785a,0.9,0.6,-2.3)); g.add(box(0.3,0.25,0.3,0xf0f0f0,0.8,1.33,-2.3));
   g.add(box(8,0.03,0.03,0x5a5046,-0.2,2.95,-2.4,false));
   [[0xf08c3c,-3.6],[0x46a050,-3.15],[0x8c50aa,-2.7]].forEach(([c,x])=>{ const s=box(0.38,0.5,0.04,c,x,2.65,-2.38); g.add(s); });
   for(const [x,z,c] of [[PX(700),0.45,0x7896c8],[PX(1200),-0.95,0xc87878]]){ g.add(box(1.95,0.1,0.95,c,x-0.35,0.05,z)); g.add(box(0.45,0.16,0.4,0xf2f2f2,x-1.1,0.16,z)); }
   const lamp=new THREE.PointLight(0xffd8a0,9,14,1.2); lamp.position.set(0.9,1.8,-1.6); const fillL=new THREE.PointLight(0xa8b8ff,5,16,1.2); fillL.position.set(-1,2.6,3); g.add(fillL); g.add(lamp);
   const lampM=new THREE.Mesh(new THREE.SphereGeometry(0.1,10,8),new THREE.MeshBasicMaterial({color:0xffe2a8})); lampM.position.copy(lamp.position); g.add(lampM);
   g.userData.indoor=true; return g;},
 van_in:()=>{const g=new THREE.Group(); g.add(box(8,0.1,3,0x34343a,0,-0.05,0,false)); g.add(box(8,3,0.1,0x4a4c54,0,1.5,-1.3,false)); g.add(box(8,0.1,3,0x55575f,0,2.35,0,false));
   const win=new THREE.Group(); g.add(win); g.userData.scroll=win;
   const r=rng(31); const bg=new THREE.Group(); win.add(bg);
   for(let i=0;i<40;i++){ const x=-30+i*1.6; const t=new THREE.Mesh(new THREE.ConeGeometry(0.5+r()*0.4,1.6+r(),6),toon(0x3c6a4c)); t.position.set(x,1.2+r()*0.3,-4-r()*2); bg.add(t); const p=new THREE.Mesh(new THREE.CylinderGeometry(0.04,0.04,2.5,6),toon(0x4a4038)); p.position.set(x+0.6,1.4,-2.2); if(i%3===0) bg.add(p);} 
   const gr=new THREE.Mesh(new THREE.PlaneGeometry(80,10),toon(0x557a45)); gr.rotation.x=-Math.PI/2; gr.position.set(0,0.6,-6); win.add(gr);
   for(const x of [-3,-1,1,3]){ const fr=box(0.18,1.2,0.12,0x3c3e46,x,1.5,-1.2); g.add(fr);} g.add(box(8,0.2,0.14,0x3c3e46,0,0.9,-1.2)); g.add(box(8,0.2,0.14,0x3c3e46,0,2.1,-1.2));
   const glass=new THREE.Mesh(new THREE.PlaneGeometry(8,1.2),new THREE.MeshBasicMaterial({color:0xffffff,transparent:true,opacity:0})); glass.position.set(0,1.5,-1.25); 
   // cut window: put wall only below/above windows
   g.children.filter(c=>c.geometry&&c.geometry.parameters&&c.geometry.parameters.height===3&&c.position.z===-1.3).forEach(w=>{ g.remove(w); g.add(box(8,0.9,0.1,0x4a4c54,0,0.45,-1.3,false)); g.add(box(8,0.85,0.1,0x4a4c54,0,2.5,-1.3,false)); });
   for(const x of [PX(250),PX(650),PX(1250),PX(1750)]){ g.add(box(0.75,0.42,0.6,0x283050,x,0.21,-0.05)); g.add(box(0.75,0.9,0.14,0x283050,x,0.75,-0.38)); }
   const cl=new THREE.PointLight(0xffe6c0,8,10,1.2); cl.position.set(0,2.1,1.2); g.add(cl); g.userData.indoor=true; g.userData.seatY=0.0; return g;},
 van_out:()=>{const g=new THREE.Group(); g.add(ground(0x3c5a48)); hills(g,27,0x2f4a44); g.add(box(200,0.02,3.2,0x3c3c42,0,0.01,-1.5,false));
   for(let x=-40;x<40;x+=2.4) g.add(box(1.2,0.03,0.12,0xe6dc96,x,0.03,-1.5,false));
   for(let x=-30;x<30;x+=5){ const p=new THREE.Mesh(new THREE.CylinderGeometry(0.08,0.1,5,6),toon(0x4a4038)); p.position.set(x,2.5,-4.5); g.add(p); g.add(box(1.2,0.08,0.08,0x4a4038,x,4.6,-4.5)); }
   const van=new THREE.Group(); van.add(box(3.6,1.4,1.7,0xf2f2f0,0,1.0,0)); van.add(box(2.0,0.6,1.6,0x2c3448,-0.2,1.7,0)); van.add(box(3.6,0.5,1.72,0xf2f2f0,0,2.0,0));
   for(const x of [-1.2,1.2]) for(const z of [-0.85,0.85]){ const w=new THREE.Mesh(new THREE.CylinderGeometry(0.33,0.33,0.25,14),toon(0x222222)); w.rotation.x=Math.PI/2; w.position.set(x,0.33,z); van.add(w);} 
   const hl=new THREE.Mesh(new THREE.SphereGeometry(0.12,8,6),new THREE.MeshBasicMaterial({color:0xfff6c0})); hl.position.set(1.82,0.95,0.6); van.add(hl); const hl2=hl.clone(); hl2.position.z=-0.6; van.add(hl2);
   const beam=new THREE.SpotLight(0xfff0c0,30,25,0.5,0.6); beam.position.set(1.9,1.0,0); beam.target.position.set(10,0,0); van.add(beam); van.add(beam.target);
   van.position.z=-1.5; g.add(van); g.userData.van=van; return g;},
 lunch:()=>{const g=new THREE.Group(); g.add(ground(0x7eaa50)); hills(g,17,0x5f8a6a); const t=new THREE.Group(); trellis(t,'small',19); t.position.z=-4; g.add(t);
   tree(g,4.2,-1.6,1.5,0x3e7e36,0x5f4632,null,5);
   const mat=new THREE.Mesh(new THREE.BoxGeometry(5.4,0.02,1.6),toon(0x3c78be)); mat.position.set(0.1,0.01,0.3); mat.receiveShadow=true; g.add(mat);
   for(const [x,c] of [[-0.5,0xe63c28],[-0.25,0xfafaf0],[0.35,0xf0c850],[1.05,0xe63c28]]){ const b=new THREE.Mesh(new THREE.CylinderGeometry(0.11,0.08,0.07,14),toon(0xfafafa)); b.position.set(x,0.05,0.75); g.add(b); const f=new THREE.Mesh(new THREE.CylinderGeometry(0.095,0.095,0.02,14),toon(c)); f.position.set(x,0.085,0.75); g.add(f);} 
   return g;},
 yard:()=>{const g=new THREE.Group(); g.add(ground(0xa89c78)); hills(g,23,0x6a8a6e);
   g.add(box(5,2.4,2.4,0xebebf0,-3.6,1.2,-3.5)); g.add(box(5.1,0.2,2.5,0x3c64a0,-3.6,2.5,-3.5)); for(let k=0;k<3;k++) g.add(box(0.8,0.6,0.05,0x96bedc,-5.2+k*1.5,1.5,-2.28));
   g.add(box(0.8,1.8,0.05,0x8c6e50,-1.6,0.9,-2.28));
   tree(g,3.4,-3.4,1.25,0x5a823c,0x64462f,0xf08228,8);
   g.add(box(5.5,0.02,0.02,0x3c3c3c,0.6,2.05,-2.9,false)); [0xf08c3c,0x8c50aa,0x46a050,0x3caab4].forEach((c,k)=>g.add(box(0.45,0.6,0.04,c,-1.0+k*0.75,1.72,-2.9)));
   return g;},
};
export function setTime(scene,L,tod,tod_to,k,indoor){
  const a=SKY[tod], b=tod_to?SKY[tod_to]:null; const top=C(a[0]), bot=C(a[1]); if(b){ top.lerp(C(b[0]),k); bot.lerp(C(b[1]),k); }
  const l0=LIGHT[tod], l1=tod_to?LIGHT[tod_to]:l0; const mix=(i)=>l0[i]+(l1[i]-l0[i])*k;
  const el=mix(0), az=mix(1); const sd=new THREE.Vector3(Math.sin(az)*Math.cos(el),Math.sin(el),Math.cos(az)*Math.cos(el)*0.6+0.4).normalize();
  L.sky.material.uniforms.top.value.copy(top); L.sky.material.uniforms.bot.value.copy(bot); L.sky.material.uniforms.sun.value.copy(sd);
  L.sky.material.uniforms.sunc.value.copy(new THREE.Color(l0[2]).lerp(new THREE.Color(l1[2]),k)).multiplyScalar(tod==='predawn'?0.05:1);
  L.sun.color.copy(new THREE.Color(l0[2]).lerp(new THREE.Color(l1[2]),k)); L.sun.intensity=mix(3)*(indoor?0.25:1);
  L.sun.position.copy(sd).multiplyScalar(20); L.sun.target.position.set(0,0,0);
  L.hemi.color.copy(new THREE.Color(l0[4]).lerp(new THREE.Color(l1[4]),k)); L.hemi.groundColor.copy(new THREE.Color(l0[5]).lerp(new THREE.Color(l1[5]),k)); L.hemi.intensity=mix(6)*(indoor?0.8:1);
  scene.fog.color.copy(bot); scene.background=bot;
}
