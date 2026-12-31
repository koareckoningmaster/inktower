/* sw.js: made by tools/site/mksite.py, do not edit by hand.
   The game's own files are kept as one matching set and replaced as one. Pictures, voices and music are kept as they are used,
   and each is known by the fingerprint of its contents, so an update only fetches what really changed. */
const V='__VER__',CORE=__CORE__,MEDIA=__MEDIA__;
const P='inktower-',C0=P+'core-'+V,C1=P+'media',base=new URL('./',self.location).href,root=new URL(base).pathname;
const key=(p,h)=>base+p+'?v='+h;
const hex=b=>[...new Uint8Array(b)].map(x=>x.toString(16).padStart(2,'0')).join('');
/* fetch one file and make sure it is exactly the one this version needs */
const pull=async(p,h)=>{const r=await fetch(key(p,h),{cache:'reload',credentials:'omit'});if(!r.ok)throw new Error(p+' '+r.status);const b=await r.arrayBuffer();if(hex(await crypto.subtle.digest('SHA-256',b)).slice(0,10)!==h)throw new Error(p+' is another version');return new Response(b,{headers:{'Content-Type':r.headers.get('Content-Type')||'application/octet-stream','Content-Length':String(b.byteLength)}})};
self.addEventListener('install',e=>e.waitUntil((async()=>{const c=await caches.open(C0),old=(await caches.keys()).filter(n=>n.startsWith(P+'core-')&&n!==C0);
  await Promise.all(Object.entries(CORE).map(async([p,h])=>{const k=key(p,h);if(await c.match(k))return;for(const n of old){const m=await(await caches.open(n)).match(k);if(m)return c.put(k,m)}await c.put(k,await pull(p,h))}))})()));
self.addEventListener('activate',e=>e.waitUntil((async()=>{for(const n of await caches.keys())if(n.startsWith(P)&&n!==C0&&n!==C1)await caches.delete(n);const c=await caches.open(C1),ok=new Set(Object.entries(MEDIA).map(([p,m])=>key(p,m[0])));for(const r of await c.keys())if(!ok.has(r.url))await c.delete(r);await self.clients.claim()})()));
const going={};
const media=p=>{const k=key(p,MEDIA[p][0]);return going[k]=going[k]||(async()=>{const c=await caches.open(C1);let r=await c.match(k);if(r)return r;r=await pull(p,MEDIA[p][0]);try{await c.put(k,r.clone())}catch(e){}return r})().finally(()=>{delete going[k]})};
/* films are asked for in pieces */
const part=async(r,q)=>{const m=/bytes=(\d+)-(\d*)/.exec(q.headers.get('range')||'');if(!m)return r.clone();const b=await r.clone().arrayBuffer(),a=+m[1],z=m[2]?Math.min(+m[2],b.byteLength-1):b.byteLength-1;return new Response(b.slice(a,z+1),{status:206,headers:{'Content-Type':r.headers.get('Content-Type')||'video/mp4','Content-Range':`bytes ${a}-${z}/${b.byteLength}`,'Content-Length':String(z-a+1),'Accept-Ranges':'bytes'}})};
self.addEventListener('fetch',e=>{const q=e.request;if(q.method!=='GET'||!q.url.startsWith(base))return;let p;try{p=decodeURIComponent(new URL(q.url).pathname.slice(root.length))}catch(x){return}if(p==='')p='index.html';
  if(CORE[p])e.respondWith((async()=>(await(await caches.open(C0)).match(key(p,CORE[p])))||fetch(q))());
  else if(MEDIA[p])e.respondWith((async()=>{try{return await part(await media(p),q)}catch(x){return fetch(q)}})())});
self.addEventListener('message',e=>{const m=e.data||{},say=v=>e.ports[0]&&e.ports[0].postMessage(v);
  if(m.t==='go')self.skipWaiting();
  else if(m.t==='have')e.waitUntil((async()=>{const s=new Set((await(await caches.open(C1)).keys()).map(r=>r.url));let got=0,bytes=0;const left=[];for(const p in MEDIA){const [h,z]=MEDIA[p];bytes+=z;if(s.has(key(p,h)))got+=z;else left.push(p)}say({v:V,n:Object.keys(MEDIA).length,got,bytes,left})})());
  else if(m.t==='get')e.waitUntil((async()=>{let bad=0;await Promise.all((m.list||[]).filter(p=>MEDIA[p]).map(p=>media(p).catch(()=>{bad++})));say({bad})})())});
