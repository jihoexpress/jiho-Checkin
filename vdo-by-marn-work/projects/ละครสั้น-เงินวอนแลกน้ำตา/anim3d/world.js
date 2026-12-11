// ฉาก 3D แบบสมจริง (วัสดุ PBR + texture สุ่ม) — โรงเรือน ห้องเช่าคอนเทนเนอร์ รถตู้ สวนสาลี่ ที่พักกินข้าว ลานบ้านคิม บ้านอีสาน
import * as THREE from 'three';
export const PX=x=>(x-1200)/560;
const rng=s=>()=>{s=(s*16807)%2147483647;return (s-1)/2147483646;};
const TEX={};
function noiseTex(key,base,amp=30,streak=0,size=256,rep=4){ if(TEX[key]) return TEX[key]; const c=document.createElement('canvas'); c.width=c.height=size; const g=c.getContext('2d'); g.fillStyle=base; g.fillRect(0,0,size,size);
  const im=g.getImageData(0,0,size,size), d=im.data, r=rng(key.length*97+size); for(let i=0;i<size*size;i++){ const n=(r()-0.5)*amp; d[i*4]+=n; d[i*4+1]+=n; d[i*4+2]+=n; } g.putImageData(im,0,0);
  for(let k=0;k<streak;k++){ g.strokeStyle=`rgba(0,0,0,${0.04+r()*0.08})`; g.lineWidth=1+r()*4; g.beginPath(); const x=r()*size; g.moveTo(x,0); g.lineTo(x+(r()-0.5)*20,size); g.stroke(); }
  const t=new THREE.CanvasTexture(c); t.wrapS=t.wrapT=THREE.RepeatWrapping; t.repeat.set(rep,rep); t.colorSpace=THREE.SRGBColorSpace; TEX[key]=t; return t; }
export function std(c,o={}){ return new THREE.MeshStandardMaterial(Object.assign({color:c,roughness:0.85,metalness:0},o)); }
function tm(key,base,o={},amp=30,streak=0,rep=4){ return new THREE.MeshStandardMaterial(Object.assign({map:noiseTex(key,base,amp,streak,256,rep),roughness:0.9},o)); }
function box(g,w,h,d,m,x,y,z,ry=0){ const me=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),m); me.position.set(x,y,z); me.rotation.y=ry; me.castShadow=true; me.receiveShadow=true; g.add(me); return me; }
function cyl(g,r0,r1,h,m,x,y,z,seg=14){ const me=new THREE.Mesh(new THREE.CylinderGeometry(r0,r1,h,seg),m); me.position.set(x,y,z); me.castShadow=true; me.receiveShadow=true; g.add(me); return me; }
function plane(g,w,d,m,y=0,z=0,x=0){ const me=new THREE.Mesh(new THREE.PlaneGeometry(w,d),m); me.rotation.x=-Math.PI/2; me.position.set(x,y,z); me.receiveShadow=true; g.add(me); return me; }
function inst(geo,mat,list,shadow=true){ const m=new THREE.InstancedMesh(geo,mat,list.length); const o=new THREE.Object3D(); const col=new THREE.Color();
  list.forEach((p,i)=>{ o.position.set(p[0],p[1],p[2]); o.rotation.set(p[4]||0,p[5]||0,p[6]||0); const s=p[3]||1; o.scale.set(s*(p[7]||1),s*(p[8]||1),s*(p[9]||1)); o.updateMatrix(); m.setMatrixAt(i,o.matrix); if(p[10]!==undefined){ col.setHSL(p[10],p[11],p[12]); m.setColorAt(i,col);} });
  m.castShadow=shadow; m.receiveShadow=true; return m; }
function hills(g,seed,col,z0=-60){ const r=rng(seed); const m=std(col,{flatShading:true,roughness:1});
  for(let i=0;i<16;i++){ const h=10+r()*20, rad=20+r()*24; const me=new THREE.Mesh(new THREE.ConeGeometry(rad,h,9,2),m); me.position.set(-110+i*15+r()*8,h/2-2,z0-r()*45); me.rotation.y=r()*3; g.add(me); } }
function photo(g,x,y,z,ry=0){ const c=document.createElement('canvas'); c.width=96; c.height=128; const q=c.getContext('2d'); const gr=q.createLinearGradient(0,0,0,128); gr.addColorStop(0,'#9ab8d0'); gr.addColorStop(1,'#d8c8a0'); q.fillStyle=gr; q.fillRect(0,0,96,128);
  q.fillStyle='#7a5a42'; q.beginPath(); q.arc(32,62,15,0,7); q.fill(); q.fillStyle='#e0e0e0'; q.fillRect(16,78,32,50); q.fillStyle='#6a4a36'; q.beginPath(); q.arc(66,48,17,0,7); q.fill(); q.fillStyle='#a8a4a0'; q.beginPath(); q.arc(66,36,15,3.1,6.3); q.fill(); q.fillStyle='#6a8e5e'; q.fillRect(48,66,38,62);
  const t=new THREE.CanvasTexture(c); t.colorSpace=THREE.SRGBColorSpace; const m=new THREE.Mesh(new THREE.PlaneGeometry(0.15,0.2),new THREE.MeshStandardMaterial({map:t,roughness:0.5})); m.position.set(x,y,z); m.rotation.y=ry; g.add(m); return m; }
function calendar(g,x,y,z){ const c=document.createElement('canvas'); c.width=128; c.height=180; const q=c.getContext('2d'); q.fillStyle='#f4f0e8'; q.fillRect(0,0,128,180); q.fillStyle='#c83030'; q.fillRect(0,0,128,40); q.fillStyle='#333'; for(let r=0;r<5;r++) for(let k=0;k<7;k++) q.fillRect(8+k*16,56+r*24,8,8);
  const t=new THREE.CanvasTexture(c); t.colorSpace=THREE.SRGBColorSpace; const m=new THREE.Mesh(new THREE.PlaneGeometry(0.32,0.45),new THREE.MeshStandardMaterial({map:t,roughness:0.8})); m.position.set(x,y,z); g.add(m); }
function pepperRows(g,zs,seed,xr=10){ const r=rng(seed), lv=[], fr=[], st=[]; for(const z of zs) for(let x=-xr;x<=xr;x+=0.32){ const xx=x+(r()-0.5)*0.1, h=0.55+r()*0.25;
    st.push([xx,h/2,z,1,0,0,0,1,h/0.6,1]); for(let k=0;k<5;k++) lv.push([xx+(r()-0.5)*0.35,h*(0.6+r()*0.5),z+(r()-0.5)*0.3,0.11+r()*0.07,0,r()*3,0,1,0.7,1, 0.27+r()*0.04,0.45,0.22+r()*0.1]);
    for(let k=0;k<3;k++) if(r()<0.7) fr.push([xx+(r()-0.5)*0.3,h*(0.4+r()*0.4),z+0.12+(r()-0.5)*0.2,0.025,0.3,0,0,1,2.6,1, r()<0.6?0.0:0.3,0.75,0.4]); }
  g.add(inst(new THREE.CylinderGeometry(0.012,0.016,0.6,5),std(0x5a7a3a),st)); g.add(inst(new THREE.IcosahedronGeometry(1,1),std(0xffffff,{roughness:0.75}),lv)); g.add(inst(new THREE.SphereGeometry(1,8,6),std(0xffffff,{roughness:0.35}),fr)); }
function trellis(g,fruit,seed,zs=[-2.2,-5.0,-7.8,-10.6,-13.4,-16.2]){ const r=rng(seed), tr=[], lv=[], fr=[], po=[], br=[];
  for(const z of zs) for(let x=-14;x<=14;x+=2.4){ const xx=x+(r()-0.5)*0.5; tr.push([xx,0.75,z,1,0,0,(r()-0.5)*0.25,1+r()*0.2,1,1]);
    for(let k=0;k<4;k++){ const a=r()*Math.PI*2; br.push([xx+Math.cos(a)*0.6,1.72,z+Math.sin(a)*0.6,1,0,-a,Math.PI/2-0.15,1,1,1]); }
    for(let k=0;k<12;k++){ lv.push([xx+(r()-0.5)*2.6,1.9+r()*0.28,z+(r()-0.5)*2.4,0.3+r()*0.3,0,r()*3,0,1,0.4,1, 0.25+r()*0.06,0.45+r()*0.15,0.22+r()*0.1]); }
    for(let k=0;k<(fruit==='big'?8:18);k++) fr.push([xx+(r()-0.5)*2.4,1.62+r()*0.22,z+(r()-0.5)*2.2,fruit==='big'?0.07:0.024,0,0,0,1,1.12,1, fruit==='big'?0.11:0.2,fruit==='big'?0.55:0.5,fruit==='big'?0.6:0.5]); }
  for(const z of zs) for(let x=-15;x<=15;x+=4.8) po.push([x,1.0,z-1.2,1]);
  g.add(inst(new THREE.CylinderGeometry(0.08,0.13,1.5,8),tm('bark','#5a4030',{},40,40,1),tr)); g.add(inst(new THREE.CylinderGeometry(0.03,0.045,1.3,6),tm('bark','#5a4030',{},40,40,1),br));
  g.add(inst(new THREE.IcosahedronGeometry(1,2),std(0xffffff,{roughness:0.8}),lv)); g.add(inst(new THREE.SphereGeometry(1,10,8),std(0xffffff,{roughness:0.45}),fr));
  g.add(inst(new THREE.CylinderGeometry(0.035,0.035,2.0,6),std(0x8a8a8a,{metalness:0.5,roughness:0.5}),po));
  for(const z of zs){ const w=new THREE.Mesh(new THREE.CylinderGeometry(0.004,0.004,30,4),std(0x777777,{metalness:0.6,roughness:0.4})); w.rotation.z=Math.PI/2; w.position.set(0,1.95,z-1.2); g.add(w); } }
function ground(g,base,key,size=160,rep=40){ plane(g,size,size,tm(key,base,{roughness:1},40,0,rep),0,-size/2+20); }
function grassTufts(g,seed,n,area,col=[0.22,0.45,0.3]){ const r=rng(seed), L=[]; for(let i=0;i<n;i++){ const x=(r()-0.5)*area[0], z=area[1]-r()*area[2]; L.push([x,0.04,z,0.05+r()*0.08,0,r()*3,0,1,0.6,1, col[0]+r()*0.05,col[1],col[2]+r()*0.1]); } g.add(inst(new THREE.IcosahedronGeometry(1,0),std(0xffffff,{roughness:1}),L,false)); }
function greenhouseShell(g,len=40,rad=3.3,z0=4){ const film=new THREE.Mesh(new THREE.CylinderGeometry(rad,rad,len,40,1,true,0,Math.PI),new THREE.MeshStandardMaterial({color:0xf2f4ee,transparent:true,opacity:0.45,side:THREE.DoubleSide,roughness:0.3,emissive:0xfff4d8,emissiveIntensity:0.35,depthWrite:false}));
  film.rotation.set(Math.PI/2,0,Math.PI/2); film.position.set(0,0,z0-len/2); g.add(film);
  for(let z=z0;z>z0-len;z-=1.2){ const rib=new THREE.Mesh(new THREE.TorusGeometry(rad-0.02,0.022,6,40,Math.PI),std(0xbfc4c8,{metalness:0.6,roughness:0.35})); rib.position.z=z; g.add(rib); }
  for(const x of [-1.6,1.6]){ const lb=new THREE.Mesh(new THREE.CylinderGeometry(0.015,0.015,len,6),std(0xbfc4c8,{metalness:0.6})); lb.rotation.x=Math.PI/2; lb.position.set(x,2.88,z0-len/2); g.add(lb); } }
export const ENV={
 greenhouse:()=>{ const g=new THREE.Group(); ground(g,'#6e5640','soil'); hills(g,3,0x6a8a70);
   // แปลงพริก: วิ่งตามแกน z (มองลึกเข้าไปในโรงเรือน) ด้านข้าง + แนวหน้า
   const r=rng(5); const L=[], F=[], S=[];
   for(const x of [-2.6,-1.9,1.9,2.6]) for(let z=2.5;z>-34;z-=0.3){ const h=0.6+r()*0.25; S.push([x+(r()-0.5)*0.08,h/2,z,1,0,0,0,1,h/0.6,1]); for(let k=0;k<4;k++) L.push([x+(r()-0.5)*0.4,h*(0.55+r()*0.5),z+(r()-0.5)*0.3,0.1+r()*0.07,0,r()*3,0,1,0.7,1,0.27+r()*0.04,0.45,0.2+r()*0.1]); if(r()<0.8) F.push([x+(r()-0.5)*0.35,h*(0.4+r()*0.4),z,0.024,0.2,0,0,1,2.6,1,r()<0.6?0.0:0.3,0.75,0.4]); }
   g.add(inst(new THREE.CylinderGeometry(0.012,0.016,0.6,5),std(0x5a7a3a),S)); g.add(inst(new THREE.IcosahedronGeometry(1,1),std(0xffffff,{roughness:0.75}),L)); g.add(inst(new THREE.SphereGeometry(1,8,6),std(0xffffff,{roughness:0.35}),F));
   for(const x of [-2.25,2.25]) plane(g,0.9,40,std(0x1a1a1a,{roughness:0.6}),0.012,-15,x); // ผ้าคลุมดิน
   greenhouseShell(g);
   const post=cyl(g,0.04,0.04,2.6,std(0x9a9ea2,{metalness:0.6,roughness:0.4}),PX(1050),1.3,-0.32); g.userData.post=post;
   box(g,0.5,0.3,0.36,std(0x2a6ab0,{roughness:0.6}),PX(1500),0.15,-0.6); box(g,0.5,0.3,0.36,std(0xd04030,{roughness:0.6}),PX(1500),0.45,-0.62,0.2); // ลังผัก
   box(g,0.5,0.3,0.36,std(0x2a6ab0,{roughness:0.6}),PX(600),0.15,-0.9,0.4);
   cyl(g,0.12,0.1,0.32,std(0x30a050,{roughness:0.5}),PX(800),0.16,-0.7); // ถังน้ำ
   const fan=new THREE.Group(); fan.position.set(0,2.4,-30); g.add(fan); box(fan,1.2,1.2,0.3,std(0x606468,{metalness:0.5}),0,0,0);
   g.userData.seat=0.13; return g; },
 room:()=>{ const g=new THREE.Group(); const wallM=tm('wall','#d8d4c8',{roughness:0.85},18,0,1), steel=tm('steel','#8a8c90',{roughness:0.55,metalness:0.4},20,60,2);
   plane(g,3.2,6,tm('floor','#b8955e',{roughness:0.7},22,30,3),0,-0.2,-0.05);
   box(g,3.3,2.5,0.06,wallM,-0.05,1.25,-1.2); box(g,0.06,2.5,6,wallM,-1.65,1.25,0.6); box(g,0.06,2.5,6,wallM,1.6,1.25,0.6);
   for(let x=-1.6;x<1.6;x+=0.12) box(g,0.05,2.5,0.03,steel,x,1.25,-1.24); box(g,3.3,0.06,6,steel,-0.05,2.52,0.6);
   // ฟูก+ผ้าห่ม
   box(g,1.0,0.08,2.0,tm('futon','#7a8eb0',{},20,0,2),PX(1150)+0.05,0.04,0.0,Math.PI/2); box(g,1.0,0.08,2.0,tm('futon2','#c89090',{},20,0,2),PX(1200)+0.05,0.04,-0.62,Math.PI/2);
   box(g,0.4,0.12,0.28,std(0xf0ece4),PX(1150)-0.9,0.12,0.25); box(g,0.4,0.12,0.28,std(0xf0ece4),PX(1200)-0.9,0.12,-0.6);
   // ฮีตเตอร์
   const ht=new THREE.Group(); ht.position.set(0.95,0,0.75); g.add(ht); box(ht,0.32,0.42,0.16,std(0xe8e8e8,{roughness:0.4}),0,0.21,0); const gl=box(ht,0.26,0.28,0.02,new THREE.MeshStandardMaterial({color:0x331100,emissive:0xff5a1a,emissiveIntensity:2.2}),0,0.24,0.085);
   const hl=new THREE.PointLight(0xff7a30,5,4,1.6); hl.position.set(0.95,0.35,0.95); g.add(hl); g.userData.heater=hl;
   // ของใช้: หม้อหุงข้าว มาม่า ราวผ้า ถุงมือ ปฏิทิน รูป
   box(g,0.55,0.7,0.4,tm('cab','#8a6a4a',{},25,10,1),-1.25,0.35,-0.95); cyl(g,0.12,0.12,0.2,std(0xf2f2f2,{roughness:0.35}),-1.25,0.8,-0.95,20);
   for(let k=0;k<4;k++) box(g,0.12,0.04,0.1,std([0xd03030,0xe0a020,0xd03030,0x2050a0][k]),-1.42+k*0.11,0.73,-0.8);
   const rope=new THREE.Mesh(new THREE.CylinderGeometry(0.004,0.004,3,4),std(0x666666)); rope.rotation.z=Math.PI/2; rope.position.set(0,2.1,-0.5); g.add(rope);
   [[0x5a5e66,-0.9],[0xd9a3ae,-0.5],[0xc8462e,0.1],[0x888888,0.6]].forEach(([c,x])=>{ const s=box(g,0.38,0.55,0.02,tm('sh'+c,'#'+c.toString(16).padStart(6,'0'),{},16,8,1),x,1.8,-0.5); });
   calendar(g,0.4,1.55,-1.16); g.userData.photo=photo(g,-0.15,1.4,-1.16);
   box(g,0.8,0.02,0.25,std(0x9a7a5a),0.6,1.15,-1.08); for(let k=0;k<5;k++) box(g,0.06,0.18,0.1,std([0x3a6ab0,0xe0c040,0xffffff,0x40a040,0xc04040][k]),0.3+k*0.13,1.25,-1.08);
   // หน้าต่าง + ประตู
   box(g,0.7,0.5,0.02,new THREE.MeshStandardMaterial({color:0x101828,emissive:0x0a1430,emissiveIntensity:0.6,roughness:0.1}),-0.85,1.65,-1.19);
   const door=new THREE.Group(); door.position.set(1.57,0,0.2); g.add(door); box(door,0.04,2.0,0.85,steel,0,1.0,0.425); g.userData.door=door;
   const bulb=new THREE.PointLight(0xffe2b0,0.0,6,1.4); bulb.position.set(0,2.3,0.4); g.add(bulb); g.userData.bulb=bulb;
   g.userData.indoor=true; g.userData.seat=0.13; return g; },
 van_out:()=>{ const g=new THREE.Group(); ground(g,'#3a4e3a','grassN'); hills(g,27,0x2a3e3a); plane(g,200,3.4,tm('asph','#3c3c40',{roughness:0.9},30,0,30),0.01,-2);
   for(let x=-60;x<60;x+=3) plane(g,1.4,0.1,std(0xe8dca0,{roughness:0.6}),0.02,-2,x);
   for(let x=-40;x<40;x+=6){ cyl(g,0.08,0.11,6,tm('pole','#5a5048',{},20,20,1),x,3,-4.6,8); box(g,1.4,0.08,0.08,std(0x4a4038),x,5.6,-4.6); }
   const van=new THREE.Group(); const vm=std(0xf2f2ee,{roughness:0.35,metalness:0.2}); box(van,4.2,1.5,1.8,vm,0,1.05,0); box(van,2.6,0.55,1.82,std(0x1a2230,{roughness:0.1,metalness:0.6}),-0.3,1.5,0); box(van,4.2,0.35,1.82,vm,0,2.0,0);
   for(const x of [-1.4,1.4]) for(const z of [-0.88,0.88]){ const w=cyl(van,0.34,0.34,0.24,std(0x1a1a1a,{roughness:0.8}),x,0.34,z,18); w.rotation.x=Math.PI/2; }
   for(const z of [-0.6,0.6]){ const hl=new THREE.Mesh(new THREE.SphereGeometry(0.1,10,8),new THREE.MeshStandardMaterial({color:0xffffff,emissive:0xfff4c0,emissiveIntensity:3})); hl.position.set(2.11,0.95,z); van.add(hl); }
   const beam=new THREE.SpotLight(0xfff0c0,60,30,0.45,0.6); beam.position.set(2.2,1.0,0); beam.target.position.set(12,0,0); van.add(beam); van.add(beam.target);
   const cab=new THREE.PointLight(0xffd8a0,3,3); cab.position.set(0,1.4,0); van.add(cab);
   van.position.z=-2; g.add(van); g.userData.van=van; return g; },
 van_in:()=>{ const g=new THREE.Group(); const trim=tm('vtrim','#5a5c62',{roughness:0.7},16,0,2);
   plane(g,8,3,tm('vfloor','#2e2e32',{roughness:0.9},20,40,4),0,0); box(g,8,0.9,0.06,trim,0,0.45,-0.75); box(g,8,0.55,0.06,trim,0,2.0,-0.75); box(g,8,0.06,3,trim,0,2.27,0.4);
   for(let x=-3.6;x<=3.6;x+=1.2) box(g,0.12,0.85,0.1,trim,x,1.33,-0.74);
   const win=new THREE.Group(); g.add(win); g.userData.scroll=win; const r=rng(31);
   const sk=new THREE.Mesh(new THREE.PlaneGeometry(80,6),new THREE.MeshBasicMaterial({color:0x8090b8})); sk.position.set(0,3,-12); g.add(sk); g.userData.skyPlane=sk;
   for(let i=0;i<70;i++){ const x=-40+i*1.2+r(); const t=new THREE.Mesh(new THREE.ConeGeometry(0.5+r()*0.5,2+r()*1.5,6),std(0x2e5a40)); t.position.set(x,1.4,-4-r()*4); win.add(t); if(i%4===0){ const p=cyl(win,0.05,0.05,3,std(0x4a4038),x,1.4,-2.6,6); } }
   const gr=new THREE.Mesh(new THREE.PlaneGeometry(90,12),std(0x4a6a40)); gr.rotation.x=-Math.PI/2; gr.position.set(0,0.4,-8); win.add(gr);
   // เบาะรถ (วางให้ตรงที่นั่งของแต่ละคน)
   const seatM=tm('seat','#2c3446',{roughness:0.8},20,0,2);
   for(const x of [PX(200),PX(600),PX(1000)]){ box(g,0.5,0.12,0.5,seatM,x,0.39,-0.05); box(g,0.5,0.7,0.12,seatM,x,0.8,-0.33); }
   for(const x of [PX(1550),PX(1950)]){ box(g,0.5,0.12,0.5,seatM,x,0.39,-0.05); box(g,0.5,0.7,0.12,seatM,x,0.8,-0.33); }
   box(g,0.6,0.3,0.3,std(0x6a5a3a),PX(1350),0.15,0.3); // ถุงเครื่องมือ
   const cl=new THREE.PointLight(0xffe2c0,5,5,1.3); cl.position.set(0,2.1,0.8); g.add(cl);
   g.userData.indoor=true; g.userData.seat=0.45; return g; },
 orchard:(big)=>{ const g=new THREE.Group(); ground(g,'#6e8a48','gr1'); hills(g,7,0x5f8a6a); trellis(g,big?'big':'small',7); grassTufts(g,8,900,[24,6,30]);
   const house=new THREE.Group(); house.position.set(9,0,-30); g.add(house); box(house,6,3,4,std(0xeae6dc),0,1.5,0); const roof=new THREE.Mesh(new THREE.ConeGeometry(4.6,1.6,4),std(0x2e5e9a)); roof.rotation.y=Math.PI/4; roof.scale.z=0.75; roof.position.y=3.8; house.add(roof);
   return g; },
 lunch:()=>{ const g=new THREE.Group(); ground(g,'#7a9a50','gr2'); hills(g,17,0x5f8a6a); grassTufts(g,9,700,[20,5,20]);
   const gh=new THREE.Group(); gh.position.set(0,0,-3.2); gh.rotation.y=Math.PI/2; g.add(gh); greenhouseShell(gh,30,2.6,15);
   const tarp=new THREE.Mesh(new THREE.PlaneGeometry(5,3.2,10,6),std(0x3a70b8,{side:THREE.DoubleSide,roughness:0.7})); tarp.rotation.x=-Math.PI/2+0.12; tarp.position.set(0,2.3,0.2); tarp.castShadow=true; g.add(tarp); g.userData.tarp=tarp;
   for(const [x,z] of [[-2.4,-1.3],[2.4,-1.3],[-2.4,1.6],[2.4,1.6]]) cyl(g,0.025,0.025,2.4,std(0x8a8a8a,{metalness:0.5}),x,1.2,z,6);
   plane(g,4.2,1.8,tm('mat','#3c74c0',{roughness:0.7},16,0,2),0.01,0.55);
   const food=[[0.0,0xd84030],[0.3,0xf4f2ea],[-0.35,0xe8c848],[0.65,0x8a6a3a],[-0.7,0xd84030]]; for(const [x,c] of food){ cyl(g,0.09,0.07,0.06,std(0xf4f4f0,{roughness:0.3}),x,0.04,0.65,16); cyl(g,0.08,0.08,0.012,std(c,{roughness:0.6}),x,0.075,0.65,16); }
   cyl(g,0.12,0.12,0.35,std(0xd8d8d8,{roughness:0.3,metalness:0.3}),1.3,0.18,0.9,16); box(g,0.3,0.12,0.2,std(0xa87a4a),-1.2,0.06,0.95);
   g.userData.seat=0.38; return g; },
 yard:()=>{ const g=new THREE.Group(); ground(g,'#9a8a68','yd'); hills(g,23,0x6a8a6e); plane(g,10,6,tm('conc','#a8a49a',{roughness:0.95},20,0,3),0.01,-0.5);
   const house=new THREE.Group(); house.position.set(-1.2,0,-3.4); g.add(house); box(house,6.5,2.8,3,tm('hw','#e8e2d6',{},14,0,2),0,1.4,0);
   const roof=box(house,7,0.25,3.6,std(0x3a5a8a,{roughness:0.6}),0,2.95,0); box(house,1.0,2.0,0.06,std(0x7a5a3a),1.5,1.0,1.52); box(house,1.6,1.0,0.05,std(0x9ab8d0,{roughness:0.1}),-1.4,1.6,1.52);
   const bulb=new THREE.Mesh(new THREE.SphereGeometry(0.06,10,8),new THREE.MeshStandardMaterial({color:0xfff2c0,emissive:0xffd880,emissiveIntensity:2})); bulb.position.set(0.6,2.3,-1.85); g.add(bulb); const bl=new THREE.PointLight(0xffd090,6,6,1.4); bl.position.copy(bulb.position); g.add(bl);
   const tree=new THREE.Group(); tree.position.set(2.8,0,-2.4); g.add(tree); cyl(tree,0.12,0.2,2.4,tm('bark','#5a4030',{},40,40,1),0,1.2,0,9); const r=rng(8), L=[], F=[];
   for(let i=0;i<60;i++) L.push([(r()-0.5)*2.6,2.4+r()*1.4,(r()-0.5)*2.2,0.25+r()*0.25,0,r()*3,0,1,0.7,1,0.22+r()*0.05,0.4,0.25+r()*0.08]); for(let i=0;i<30;i++) F.push([(r()-0.5)*2.4,2.3+r()*1.3,(r()-0.5)*2.0+0.3,0.06,0,0,0,1,1,1,0.07,0.85,0.5]);
   tree.add(inst(new THREE.IcosahedronGeometry(1,1),std(0xffffff,{roughness:0.85}),L)); tree.add(inst(new THREE.SphereGeometry(1,10,8),std(0xffffff,{roughness:0.4}),F));
   for(let k=0;k<6;k++) box(g,0.35,0.25,0.3,std([0xc04030,0x3a6ab0][k%2],{roughness:0.6}),-3.2+(k%3)*0.38,0.125+Math.floor(k/3)*0.25,-1.5);
   const ch=new THREE.Mesh(new THREE.CylinderGeometry(0.005,0.005,0.4,4),std(0x666666)); ch.position.set(0.9,2.2,-1.85); g.add(ch);
   return g; },
 home:()=>{ const g=new THREE.Group(); const wood=tm('wood','#7a5636',{roughness:0.8},30,60,2);
   plane(g,6,6,tm('wfloor','#8a6440',{roughness:0.7},26,50,3),0,0); for(let x=-3;x<3;x+=0.18) box(g,0.17,3,0.05,wood,x,1.5,-1.3);
   box(g,0.05,3,4,wood,-1.8,1.5,0.6);
   const net=new THREE.Mesh(new THREE.BoxGeometry(1.8,1.4,1.6),new THREE.MeshStandardMaterial({color:0xe8f0f0,transparent:true,opacity:0.22,side:THREE.DoubleSide,depthWrite:false})); net.position.set(1.4,0.7,-0.3); g.add(net);
   plane(g,1.6,1.4,std(0xc8a0c0),0.05,-0.3,1.4);
   const tube=new THREE.Mesh(new THREE.CylinderGeometry(0.02,0.02,1.0,8),new THREE.MeshStandardMaterial({color:0xffffff,emissive:0xe8fff8,emissiveIntensity:2.5})); tube.rotation.z=Math.PI/2; tube.position.set(0.0,2.2,-1.2); g.add(tube);
   const nl=new THREE.PointLight(0xe0fff4,9,7,1.3); nl.position.set(0,2.0,-0.6); g.add(nl);
   calendar(g,-0.9,1.5,-1.26); photo(g,0.6,1.6,-1.26);
   const fan=new THREE.Group(); fan.position.set(-1.3,0,0.2); g.add(fan); cyl(fan,0.12,0.15,0.04,std(0x3a6ab0),0,0.02,0); cyl(fan,0.02,0.02,0.6,std(0xdddddd),0,0.32,0); const fh=cyl(fan,0.18,0.18,0.05,new THREE.MeshStandardMaterial({color:0x9ac0e0,transparent:true,opacity:0.6}),0,0.65,0,20); fh.rotation.x=Math.PI/2;
   box(g,0.5,0.35,0.35,std(0x5a4a3a),-1.2,0.175,-0.9); cyl(g,0.15,0.12,0.25,std(0xb0a090),-1.2,0.48,-0.9,16);
   g.userData.indoor=true; g.userData.phone=true; return g; },
};
ENV.harvest=()=>ENV.orchard(true);
// ---- เวลา/แสง
const C=(c)=>new THREE.Color(c);
export const TOD={ // [skyTop, skyBottom, sunColor, sunInt, elev, az, hemiSky, hemiGround, hemiInt, fog, exposure]
 predawn:['#0c1230','#283462','#8090d0',0.5,0.6,0.6,'#3a4a80','#181420',0.55,'#1e2444',0.9],
 dawn:['#3a4688','#e8a080','#ffb080',1.4,0.1,-0.9,'#8090c0','#5a4840',0.75,'#b89098',1.0],
 morning:['#7ab0e6','#dfeaf4','#fff0d8',3.0,0.6,-0.6,'#bcd8ff','#7a6a50',0.9,'#c8d8e4',1.0],
 noon:['#5aa0e8','#cfe2f4','#ffffff',3.4,1.2,-0.2,'#c8e0ff','#806e50',1.0,'#cfe0ee',1.0],
 afternoon:['#80b0e0','#f0e4cc','#fff0d0',3.4,0.8,0.5,'#d0dcf0','#8a7050',1.0,'#e8dcc4',1.05],
 golden:['#7a98d0','#f4c088','#ffbe70',3.0,0.28,0.8,'#90a8d8','#806040',0.8,'#e8b888',1.0],
 night:['#05070e','#0c1020','#6070a0',0.15,0.8,0.4,'#202838','#0a0808',0.25,'#0a0c14',1.0],
 late:['#030409','#080a14','#5060a0',0.08,0.8,0.4,'#141a28','#060505',0.16,'#06070c',1.0],
};
export function skyDome(){ const mat=new THREE.ShaderMaterial({side:THREE.BackSide,depthWrite:false,fog:false,uniforms:{top:{value:new THREE.Color()},bot:{value:new THREE.Color()},sun:{value:new THREE.Vector3(0,1,0)},sunc:{value:new THREE.Color()}},
  vertexShader:'varying vec3 vw; void main(){ vw=normalize(position); gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }',
  fragmentShader:'uniform vec3 top,bot,sunc,sun; varying vec3 vw; void main(){ float h=clamp(vw.y*1.5+0.05,0.,1.); vec3 c=mix(bot,top,pow(h,0.65)); float s=max(dot(vw,normalize(sun)),0.); c+=sunc*(pow(s,600.)*2.0+pow(s,10.)*0.2); gl_FragColor=vec4(c,1.); }'});
  const m=new THREE.Mesh(new THREE.SphereGeometry(500,32,16),mat); m.renderOrder=-1; return m; }
export function setTime(scene,L,renderer,tod,indoor){ const T=TOD[tod]||TOD.morning; const el=T[4], az=T[5];
  const sd=new THREE.Vector3(Math.sin(az)*Math.cos(el),Math.sin(el),Math.cos(az)*Math.cos(el)*0.5+0.5).normalize();
  const u=L.sky.material.uniforms; u.top.value.set(T[0]); u.bot.value.set(T[1]); u.sun.value.copy(sd); u.sunc.value.set(T[2]).multiplyScalar(tod==='night'||tod==='late'||tod==='predawn'?0.04:1);
  L.sun.color.set(T[2]); L.sun.intensity=T[3]*(indoor?0.15:1); L.sun.position.copy(sd).multiplyScalar(25);
  L.hemi.color.set(T[6]); L.hemi.groundColor.set(T[7]); L.hemi.intensity=T[8]*(indoor?0.55:1);
  scene.fog.color.set(T[9]); scene.background=C(T[1]); renderer.toneMappingExposure=T[10]; }
