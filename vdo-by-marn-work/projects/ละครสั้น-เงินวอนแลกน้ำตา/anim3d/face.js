// ใบหน้าปั้นจากผิวชิ้นเดียว + morph targets (อ้าปาก ยิ้ม ปากตก เม้ม คิ้วใน/นอก ขมวด ปีกจมูก ห่อปาก)
import * as THREE from 'three';
const R=0.1, SX=0.88, SY=1.15, SZ=1.02;
const g=(dx,dy,sx,sy)=>Math.exp(-(dx*dx)/(sx*sx)-(dy*dy)/(sy*sy));
const sstep=(a,b,x)=>{ const t=Math.max(0,Math.min(1,(x-a)/(b-a))); return t*t*(3-2*t); };
export const MOUTH_Y=-0.425, EYE_X=0.34, EYE_Y=0.1, EYE_W=0.135, EYE_H=0.05;
export function shapeUnit(x,y,z,S){ // พิกัดบนทรงกลมหน่วย → ตำแหน่งบนหัว (เมตร)
  let X=x,Y=y,Z=z; const fr=sstep(0.05,0.55,z);
  if(y<0){ const k=-y; X*=1-0.27*Math.pow(k,1.6); if(z<0) Z*=1-0.22*k; }
  if(y<-0.55&&z>0){ const k=sstep(-0.55,-0.9,y); X*=1-0.06*k*sstep(0.1,0.5,Math.abs(x)); }
  { const s0=Math.sign(x)||1; X-=s0*0.035*g(Math.abs(x)-0.82,y-0.3,0.12,0.15)*fr; }
  if(z<0&&y>0) Z*=1.06;
  for(const s of [1,-1]){
    Z-=0.11*g(x-s*0.34,y-0.1,0.16,0.1)*fr; Z+=0.045*g(x-s*0.33,y-0.27,0.24,0.06)*fr;
    const cb=g(x-s*0.52,y+0.06,0.18,0.14)*fr; Z+=0.045*cb; X+=s*0.025*cb; Z-=0.008*g(x-s*0.45,y+0.33,0.14,0.1)*fr; Z+=0.03*g(x-s*0.12,y+0.27,0.05,0.04)*fr; X+=s*0.012*g(x-s*0.12,y+0.27,0.05,0.04)*fr; Z+=0.012*g(x-s*0.32,y+0.02,0.14,0.05)*fr;
    Z+=0.075*g(x-s*0.1,y+0.26,0.06,0.05)*fr; }
  const w=Math.exp(-((x/0.075)**2)); let prof=0; if(y>-0.24){ const t=Math.max(0,Math.min(1,(0.14-y)/0.38)); prof=Math.pow(t,1.25)*0.29*(S&&S.nose||1);} else prof=0.29*(S&&S.nose||1)*Math.exp(-(((y+0.24)/0.045)**2));
  Z+=w*prof*fr; Z+=0.05*g(x,y+0.22,0.07,0.06)*fr; Z+=0.035*g(x,y-0.12,0.07,0.06)*fr;
  Z+=0.06*g(x,y+0.45,0.32,0.17)*fr; Z+=0.026*g(x,y+0.38,0.17,0.035)*fr; Z-=0.01*g(x,y+0.33,0.03,0.04)*fr;
  Z+=0.03*g(x,y+0.47,0.15,0.04)*fr; Z-=0.02*g(x,y+0.55,0.15,0.03)*fr; Z+=0.07*g(x,y+0.72,0.17,0.12)*fr;
  const ml=Math.abs(y-MOUTH_Y); if(ml<0.035&&Math.abs(x)<0.24&&z>0.4){ const k=(1-ml/0.035)*sstep(0.24,0.16,Math.abs(x)); Y+= (MOUTH_Y-y)*Math.min(0.97,0.97*k+0.2)*(k>0?1:0); Z-=0.006*k; }
  return [X*SX*R,Y*SY*R,Z*SZ*R]; }
function morphDelta(name,x,y,z){ const fr=sstep(0.05,0.55,z); let dx=0,dy=0,dz=0;
  const add=(a,b,c,k)=>{ dx+=a*k; dy+=b*k; dz+=c*k; };
  for(const s of [1,-1]){
    if(name==='smile'){ add(s*0.03,0.05,-0.015,g(x-s*0.22,y+0.43,0.1,0.1)*fr); add(0,0.03,0.02,g(x-s*0.38,y+0.12,0.18,0.14)*fr); add(0,0.022,0.005,g(x-s*0.33,y-0.02,0.12,0.04)*fr); }
    if(name==='frown'){ add(0,-0.04,0,g(x-s*0.22,y+0.45,0.09,0.09)*fr); }
    if(name==='browInL'&&s>0||name==='browInR'&&s<0){ add(0,0.05,0,g(x-s*0.15,y-0.3,0.12,0.09)*fr); }
    if(name==='browOutL'&&s>0||name==='browOutR'&&s<0){ add(0,0.045,0,g(x-s*0.45,y-0.28,0.13,0.09)*fr); }
    if(name==='browDown'){ add(-s*0.02,-0.04,0.015,g(x-s*0.17,y-0.27,0.14,0.08)*fr); }
    if(name==='flare'){ add(s*0.025,0,0,g(x-s*0.11,y+0.27,0.05,0.05)*fr); }
  }
  if(name==='frown'){ add(0,0.02,0.012,g(x,y+0.7,0.2,0.12)*fr); }
  for(const s of [1,-1]){
    if(name==='stretch'){ add(s*0.035,-0.035,-0.01,g(x-s*0.22,y+0.43,0.1,0.09)*fr); add(s*0.01,-0.01,0,g(x-s*0.3,y+0.55,0.12,0.1)*fr); }
    if(name==='sneer'){ add(0,0.028,0.004,g(x-s*0.1,y+0.24,0.06,0.06)*fr); add(0,0.018,0.005,g(x-s*0.06,y+0.37,0.1,0.04)*fr); add(0,0.012,0,g(x-s*0.36,y+0.05,0.14,0.06)*fr); }
    if(name==='squint'){ add(0,0.028,0.006,g(x-s*0.34,y-0.03,0.12,0.045)*fr); add(0,0.018,0.012,g(x-s*0.4,y+0.12,0.16,0.1)*fr); }
  }
  if(name==='stretch'){ add(0,-0.022,0,g(x,y+0.475,0.13,0.035)*fr); }
  if(name==='chin'){ add(0,0.03,0.018,g(x,y+0.7,0.16,0.1)*fr); add(0,0.014,0.012,g(x,y+0.48,0.12,0.035)*fr); }
  if(name==='press'){ const k=g(x,y+0.425,0.2,0.07)*fr; add(0,-(y-MOUTH_Y)*0.35,-0.018,k); }
  if(name==='pucker'){ const k=g(x,y+0.43,0.22,0.1)*fr; add(-x*0.25,0,0.03,k); }
  return [dx*SX*R,dy*SY*R,dz*SZ*R]; }
export const MORPHS=['jaw','smile','frown','press','browInL','browInR','browOutL','browOutR','browDown','flare','pucker','stretch','sneer','squint','chin'];
export function headGeometry(S){
  const geo=new THREE.SphereGeometry(1,200,200); const pos=geo.attributes.position; const n=pos.count; const unit=new Float32Array(pos.array);
  for(let i=0;i<n;i++){ const p=shapeUnit(unit[i*3],unit[i*3+1],unit[i*3+2],S); pos.setXYZ(i,p[0],p[1],p[2]); }
  // ตัดช่องปาก
  const idx=geo.index.array, keep=[];
  for(let i=0;i<idx.length;i+=3){ let cx=0,cz=0,ymin=9,ymax=-9; for(let k=0;k<3;k++){ const yy=unit[idx[i+k]*3+1]; cx+=unit[idx[i+k]*3]; cz+=unit[idx[i+k]*3+2]; ymin=Math.min(ymin,yy); ymax=Math.max(ymax,yy); } cx/=3; cz/=3;
    if(Math.abs(cx)<0.185&&ymin<MOUTH_Y&&ymax>=MOUTH_Y&&cz>0.5) continue;
    keep.push(idx[i],idx[i+1],idx[i+2]); }
  geo.setIndex(keep); geo.computeVertexNormals();
  const uv=geo.attributes.uv; for(let i=0;i<n;i++){ const x=unit[i*3],y=unit[i*3+1],z=unit[i*3+2]; if(z>=0) uv.setXY(i,0.4+x*0.4,0.5+y*0.5); else uv.setXY(i,0.9+x*0.09,0.5+y*0.5); }
  const mp=[], mn=[]; const piv=new THREE.Vector3(0,-0.012,-0.012);
  for(const name of MORPHS){ const arr=new Float32Array(pos.array.length);
    for(let i=0;i<n;i++){ const x=unit[i*3],y=unit[i*3+1],z=unit[i*3+2]; let X=pos.getX(i),Y=pos.getY(i),Z=pos.getZ(i);
      if(name==='jaw'){ const w=sstep(MOUTH_Y+0.005,MOUTH_Y-0.03,y)*sstep(-0.75,-0.1,z); const a=0.32*w; const dy=Y-piv.y, dz=Z-piv.z; Y=piv.y+dy*Math.cos(a)-dz*Math.sin(a); Z=piv.z+dy*Math.sin(a)+dz*Math.cos(a); }
      else { const d=morphDelta(name,x,y,z); X+=d[0]; Y+=d[1]; Z+=d[2]; }
      arr[i*3]=X; arr[i*3+1]=Y; arr[i*3+2]=Z; }
    const tg=geo.clone(); tg.setAttribute('position',new THREE.BufferAttribute(arr,3)); tg.computeVertexNormals();
    mp.push(new THREE.BufferAttribute(arr,3)); mn.push(tg.attributes.normal.clone()); }
  geo.morphAttributes.position=mp; geo.morphAttributes.normal=mn; return geo; }
// texture: planar front projection (u = 0.4+0.4x, v = 0.5+0.5y) — ความละเอียดสูงบริเวณหน้า
function rnd(s){ return ()=>{ s=(s*16807)%2147483647; return (s-1)/2147483646; }; }
function hex(h){ const n=parseInt(h.slice(1),16); return [(n>>16)&255,(n>>8)&255,n&255]; }
export function eyeField(x,y,s){ const ax=x-s*EYE_X; const ex=ax/EYE_W, ey=(y-EYE_Y-0.012*(1-Math.min(1,Math.abs(ax)/EYE_W))-0.012*s*ax/EYE_W*0)/EYE_H; const sh=1-0.25*Math.max(0,s*ax)/EYE_W; return [Math.sqrt(ex*ex+(ey*ey)/(sh*sh)),ex*s,ey]; }
// brow centre line (|x| -> y) and half-thickness
function brow(ax){ const t=(ax-0.085)/0.47; if(t<0||t>1) return null; return [0.235+0.075*Math.sin(Math.min(1,t*1.25)*Math.PI*0.62)-0.03*Math.max(0,t-0.75)*4*0.5, 0.034*(1-t)+0.011*t+0.006*Math.sin(t*Math.PI), t]; }
function vnoise(x,y,seed){ return Math.sin(x*12.9+seed)*Math.sin(y*15.3+seed*1.7)*0.5+Math.sin(x*31.1+y*7.3+seed*2.1)*0.3+Math.sin(x*67+y*53+seed)*0.2; }
export function faceTexture(S,seed){ const W=2048,H=2048; const c=document.createElement('canvas'); c.width=W; c.height=H; const ctx=c.getContext('2d'); const im=ctx.createImageData(W,H), d=im.data; const r=rnd(seed);
  const M=1024, mc=document.createElement('canvas'); mc.width=mc.height=M; const mctx=mc.getContext('2d'); const mim=mctx.createImageData(M,M), md=mim.data;
  const sk=hex(S.skin), lp=hex(S.lip); const A=S.age||0; const gray=S.hs==='gray'||S.hs==='bun'; const bc=gray?[120,114,106]:[30,22,18]; const fem=!S.male;
  const browRnd=new Float32Array(4096); for(let i=0;i<4096;i++) browRnd[i]=r();
  for(let py=0;py<H;py++){ const v=1-(py+0.5)/H, y=(v-0.5)*2; for(let px=0;px<W;px++){ const u=(px+0.5)/W; const o=(py*W+px)*4;
    let R1=sk[0],G1=sk[1],B1=sk[2]; const n=(r()-0.5)*7; R1+=n; G1+=n*0.9; B1+=n*0.8; let alpha=255;
    if(u>0.8){ d[o]=R1; d[o+1]=G1; d[o+2]=B1; d[o+3]=255; continue; }
    const x=(u-0.4)/0.4; const zz=1-x*x-y*y; if(zz<0.0025){ d[o]=R1; d[o+1]=G1; d[o+2]=B1; d[o+3]=255; continue; } const z=Math.sqrt(zz);
    const fr=sstep(0.05,0.55,z); let dark=0, red=0, blot=vnoise(x,y,seed%97)*0.035; dark+=blot;
    for(const s of [1,-1]){ dark+=0.13*g(x-s*0.34,y-0.1,0.18,0.12)*fr; red+=0.12*g(x-s*0.42,y+0.2,0.16,0.12)*fr; dark+=0.2*g(x-s*0.06,y+0.29,0.014,0.008)*fr; dark+=0.07*g(x-s*0.11,y+0.27,0.03,0.03)*fr; dark+=0.07*g(x-s*0.075,y+0.08,0.028,0.13)*fr; dark-=0.05*g(x,y+0.05,0.02,0.16)*fr; dark+=0.06*g(x-s*0.5,y+0.4,0.15,0.12)*fr; dark+=0.05*g(x,y-0.02,0.06,0.04)*fr*0;
      // ตา
      const [de,ex,ey]=eyeField(x,y,s);
      if(de<1.0&&ex<-0.8){ const k=sstep(-0.8,-0.92,ex); R1=R1*(1-k)+190*k; G1=G1*(1-k)+110*k; B1=B1*(1-k)+105*k; }
      else if(de<1.035){ alpha=Math.round(255*sstep(0.975,1.035,de)); }
      if(de>=0.97&&de<2.6){ if(ey>-0.25){ const lw=0.2+0.1*Math.max(0,ex); if(de<1+lw) dark+=0.85*(1-(de-1)/lw)*(0.75+0.25*Math.max(0,ex)); if(ey>0.2){ dark+=0.1*g(de,1.45,0.3,1); if(!fem||S.age>0.5) dark+=0.16*g(de,1.85,0.07,1)*sstep(0.2,0.7,ey); else dark+=0.1*g(de,1.75,0.06,1)*sstep(0.2,0.7,ey); } }
        else { if(de<1.09) dark+=0.35*(1-(de-1)/0.09); red+=0.25*g(de,1.06,0.04,1); dark+=(0.1+0.08*A)*g(de,1.7,0.45,1)*sstep(-0.3,-0.8,ey); } }
      // คิ้ว (ปัดเส้นขน)
      const b=brow(s*x); if(b&&fr>0.3){ const dy=y-b[0], h=b[1]; if(Math.abs(dy)<h*1.6){ const t=b[2]; const edge=1-sstep(h*0.55,h*1.35,Math.abs(dy)+0.004*(browRnd[(px*7+py*13)&4095]-0.5));
        const ang=t<0.25?1.25-t*2.0:0.55-0.35*(t-0.25); const q=(s*x)*Math.sin(ang)-y*Math.cos(ang); const strand=0.55+0.45*Math.sin(q*900+browRnd[(Math.floor(q*900/6.283))&4095]*6.28); const dens=edge*(0.6+0.4*strand)*(t<0.08?t/0.08:1)*(gray?0.75:0.95);
        R1=R1*(1-dens)+bc[0]*dens; G1=G1*(1-dens)+bc[1]*dens; B1=B1*(1-dens)+bc[2]*dens; } }
    }
    red+=0.1*g(x,y+0.22,0.08,0.07)*fr;
    if(A>0.1&&fr>0.2){ if(y>0.42&&y<0.68&&Math.abs(x)<0.42){ const vv=Math.abs(Math.sin((y-0.42)*42)); if(vv>0.95) dark+=0.16*A; }
      for(const s of [1,-1]){ const ax=s*0.13, ay=-0.22, bx=s*0.24, by=-0.48; const t=Math.max(0,Math.min(1,((x-ax)*(bx-ax)+(y-ay)*(by-ay))/((bx-ax)**2+(by-ay)**2))); const dd=Math.hypot(x-(ax+t*(bx-ax)),y-(ay+t*(by-ay))); dark+=0.16*A*Math.exp(-(dd*dd)/0.0005); } }
    if(S.stubble&&fr>0.1&&y<-0.26&&y>-0.95&&!(Math.abs(y-MOUTH_Y)<0.07&&Math.abs(x)<0.17)){ const sm=sstep(-0.26,-0.36,y)*sstep(0.62,0.45,Math.abs(x)); if(r()<0.3*S.stubble*sm) dark+=0.28; dark+=0.06*S.stubble*sm; }
    if(S.stubble&&fr>0.1&&y<-0.3&&y>-0.36&&Math.abs(x)<0.2&&Math.abs(x)>0.02){ if(r()<0.35*S.stubble) dark+=0.3; }
    dark=Math.min(0.92,dark);
    R1=R1*(1-dark)+34*red; G1=G1*(1-dark)-8*red; B1=B1*(1-dark)-6*red;
    const lm=Math.min(1,(g(x,y+0.385,0.17,0.03)+g(x,y+0.468,0.155,0.036))*1.2)*fr; R1=R1*(1-lm)+lp[0]*lm; G1=G1*(1-lm)+lp[1]*lm; B1=B1*(1-lm)+lp[2]*lm;
    const ml=g(x,y-MOUTH_Y,0.17,0.006)*fr; R1*=1-0.45*ml; G1*=1-0.5*ml; B1*=1-0.5*ml;
    d[o]=R1; d[o+1]=G1; d[o+2]=B1; d[o+3]=alpha; } }
  ctx.putImageData(im,0,0);
  // wrinkle / redness mask: R หน้าผาก, G ระหว่างคิ้ว+สันจมูก, B ตีนกา+ร่องแก้ม, A แดงตอนร้องไห้
  for(let py=0;py<M;py++){ const y=(1-(py+0.5)/M-0.5)*2; for(let px=0;px<M;px++){ const u=(px+0.5)/M, o=(py*M+px)*4; if(u>0.8){ md[o+3]=255; continue; } const x=(u-0.4)/0.4; if(x*x+y*y>0.99){ md[o+3]=255; continue; }
    let R=0,Gc=0,B=0,Ac=0;
    if(y>0.36&&y<0.72&&Math.abs(x)<0.48){ const wv=y+0.03*Math.sin(x*6+seed)-0.02*Math.cos(x*3.1); const ph=(wv-0.36)*48; const l=Math.pow(Math.abs(Math.cos(ph)),14); R=l*sstep(0.48,0.25,Math.abs(x))*sstep(0.36,0.42,y)*sstep(0.72,0.6,y); if(Math.abs(x)<0.14) R*=0.6+0.4*Math.abs(x)/0.14; }
    for(const s of [1,-1]){ const lx=x-s*0.04; if(y>0.18&&y<0.36) Gc+=0.55*Math.exp(-(lx*lx)/0.0005)*sstep(0.18,0.27,y)*sstep(0.36,0.29,y);
      
      for(let k=-1;k<=1;k++){ const a=k*0.35; const cx=s*0.5, cy=0.1; const dx=x-cx, dy=y-cy; const along=dx*s*Math.cos(a)+dy*Math.sin(a), across=-dx*s*Math.sin(a)+dy*Math.cos(a); if(along>0&&along<0.12) B+=Math.exp(-(across*across)/0.00006)*(1-along/0.12); }
      const ax=s*0.12, ay=-0.22, bx=s*0.25, by=-0.5; const t=Math.max(0,Math.min(1,((x-ax)*(bx-ax)+(y-ay)*(by-ay))/((bx-ax)**2+(by-ay)**2))); const dd=Math.hypot(x-(ax+t*(bx-ax)),y-(ay+t*(by-ay))); B+=0.7*Math.exp(-(dd*dd)/0.0008)*(1-0.4*t);
      Ac+=g(x-s*0.34,y-0.08,0.16,0.09)+0.6*g(x-s*0.4,y+0.15,0.12,0.1); }
    Ac+=0.9*g(x,y+0.24,0.08,0.06);
    md[o]=Math.min(255,R*255); md[o+1]=Math.min(255,Gc*255); md[o+2]=Math.min(255,B*255); md[o+3]=255; } }
  mctx.putImageData(mim,0,0);
  const t=new THREE.CanvasTexture(c); t.colorSpace=THREE.SRGBColorSpace; t.anisotropy=8; const mt=new THREE.CanvasTexture(mc); mt.premultiplyAlpha=false;
  return {map:t,mask:mt}; }
// วัสดุผิวหน้า: ร่องย่น/แดง ขยับตามอารมณ์ (uW = หน้าผาก, ระหว่างคิ้ว, ตีนกา/ร่องแก้ม, แดง)
export function faceMaterial(S,seed){ const {map,mask}=faceTexture(S,seed); const uW={value:new THREE.Vector4()};
  const m=new THREE.MeshPhysicalMaterial({map,roughness:0.55,sheen:0.35,sheenColor:new THREE.Color(0.9,0.45,0.35),sheenRoughness:0.5,alphaTest:0.5,alphaToCoverage:true,side:THREE.DoubleSide,specularIntensity:0.6});
  m.onBeforeCompile=sh=>{ sh.uniforms.uW=uW; sh.uniforms.wMap={value:mask};
    sh.fragmentShader=sh.fragmentShader.replace('#include <common>','#include <common>\nuniform vec4 uW; uniform sampler2D wMap;').replace('#include <map_fragment>',`#include <map_fragment>
      vec4 wm=texture2D(wMap,vMapUv); float wk=wm.r*uW.x+wm.g*uW.y+wm.b*uW.z; diffuseColor.rgb*=1.0-clamp(wk,0.,1.)*0.5; vec2 fq=vec2((vMapUv.x-0.4)/0.4,(vMapUv.y-0.5)*2.0); float rd=0.0; for(int k=0;k<2;k++){ float sx=k==0?1.0:-1.0; vec2 e=fq-vec2(sx*0.34,0.08); rd+=exp(-e.x*e.x/0.0256-e.y*e.y/0.0081); vec2 c2=fq-vec2(sx*0.4,-0.15); rd+=0.6*exp(-c2.x*c2.x/0.0144-c2.y*c2.y/0.01); } vec2 nz=fq-vec2(0.,-0.24); rd+=0.9*exp(-nz.x*nz.x/0.0064-nz.y*nz.y/0.0036); rd*=step(vMapUv.x,0.8);
      diffuseColor.rgb=mix(diffuseColor.rgb,diffuseColor.rgb*vec3(1.2,0.78,0.78),clamp(rd*uW.w,0.,1.));`); };
  return {mat:m,uW}; }
