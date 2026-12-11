const {chromium}=require('playwright'); const http=require('http'),fs=require('fs'),path=require('path');
const ROOT=__dirname, TD='/tmp/claude-0/s/151178711689/scratchpad/three/node_modules/three/build';
const srv=http.createServer((q,r)=>{ let u=decodeURIComponent(q.url.split('?')[0]); let f=u.startsWith('/three/')?path.join(TD,u.slice(7)):path.join(ROOT,u); fs.readFile(f,(e,b)=>{ if(e){console.log('404',u);r.writeHead(404);r.end();return;} r.writeHead(200,{'Content-Type':f.endsWith('.js')?'text/javascript':'text/html'}); r.end(b);}); });
(async()=>{ await new Promise(ok=>srv.listen(0,ok)); const br=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const pg=await br.newPage(); pg.on('pageerror',e=>console.log('ERR',e.message)); pg.on('console',m=>console.log('[p]',m.text()));
 await pg.goto(`http://localhost:${srv.address().port}/dbg.html`); await pg.waitForFunction('window.READY===true',null,{timeout:90000}).catch(e=>console.log('timeout'));
 await br.close(); srv.close(); })();
