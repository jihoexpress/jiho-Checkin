const {chromium}=require('playwright'); const http=require('http'),fs=require('fs'),path=require('path');
const ROOT=__dirname, TD='/tmp/claude-0/s/151178711689/scratchpad/three/node_modules/three/build';
const srv=http.createServer((q,r)=>{ let u=decodeURIComponent(q.url.split('?')[0]); let f=u.startsWith('/three/')?path.join(TD,u.slice(7)):path.join(ROOT,u); fs.readFile(f,(e,b)=>{ if(e){r.writeHead(404);r.end();return;} r.writeHead(200,{'Content-Type':f.endsWith('.js')?'text/javascript':f.endsWith('.json')?'application/json':'text/html'}); r.end(b);}); });
(async()=>{ await new Promise(ok=>srv.listen(0,ok)); const br=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
 const pg=await br.newPage({viewport:{width:1080,height:1920}}); pg.on('pageerror',e=>console.error('ERR',e.message)); pg.on('console',m=>{ if(!m.text().includes('GL Driver')) console.error('[p]',m.text()); });
 await pg.goto(`http://localhost:${srv.address().port}/${process.argv[2]}`); await pg.waitForFunction('window.READY===true',null,{timeout:300000});
 const specs=JSON.parse(fs.readFileSync(process.argv[3]));
 for(const [name,s] of Object.entries(specs)){ const d=await pg.evaluate(x=>window.shot(x),JSON.stringify(s)); fs.writeFileSync(path.join(process.argv[4],name+'.jpg'),Buffer.from(d.split(',')[1],'base64')); }
 await br.close(); srv.close(); })().catch(e=>{console.error(e);process.exit(1);});
