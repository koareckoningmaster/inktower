/* cloud.js: one save on all his devices, kept in a secret gist on his own GitHub account.
   Each device writes only its own file and reads the files of the others, so two devices can never overwrite each other:
   what they did apart is added together. The key opens his gists and nothing else. It stays on this device and is only
   ever sent to api.github.com. Everything that comes back is treated as data: checked, then merged item by item. */
(function(R){
const MT=R.MT,{$,$$,el,esc}=MT;
const box=()=>MT.box;
const K={tok:'muktap.sync.tok',gist:'muktap.sync.gist',dev:'muktap.sync.dev',st:'muktap.sync.st',api:'muktap.sync.api'};
const get=k=>{try{return localStorage.getItem(k)}catch(e){return null}},put=(k,v)=>{try{v==null?localStorage.removeItem(k):localStorage.setItem(k,v)}catch(e){}};
/* the name of the shared save never changes, or devices that are already connected would lose each other */
const DESC='묵탑 Ink Tower save (written by the game, do not edit)',TOK=/^github_pat_[A-Za-z0-9_]{20,255}$/,FILE=/^dev-[a-z0-9]{6}\.json$/;
const LOCAL=/^(localhost|127\.0\.0\.1)$/.test(location.hostname);
const API=()=>(LOCAL&&get(K.api))||'https://api.github.com';
const UA=navigator.userAgent||'',PAD=/iPad/.test(UA)||(navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1),IOS=PAD||/iPhone|iPod/.test(UA);
const KIND=PAD?'iPad':IOS?'iPhone':/Android/i.test(UA)?'Android':/Mac/.test(navigator.platform||UA)?'Mac':'PC';
MT.IOS=IOS;MT.KIND=KIND;MT.installed=()=>matchMedia('(display-mode: standalone)').matches||matchMedia('(display-mode: fullscreen)').matches||navigator.standalone===true;

/* ---------- this device ---------- */
let mem=null;
MT.devId=()=>{let d=get(K.dev)||mem;if(!/^[a-z0-9]{6}$/.test(d||'')){const a=new Uint8Array(6);crypto.getRandomValues(a);d=[...a].map(x=>'abcdefghijkmnpqrstuvwxyz23456789'[x%32]).join('');mem=d;put(K.dev,d)}return d};
const mine=()=>`dev-${MT.devId()}.json`;
const st=()=>{try{return JSON.parse(get(K.st))||{}}catch(e){return {}}},setSt=o=>{const s={...st(),...o};put(K.st,JSON.stringify(s));paint();return s};

/* ---------- putting two saves together ---------- */
const later=(a,b)=>!a?b:!b?a:((b.t||0)>(a.t||0)||((b.t||0)===(a.t||0)&&(b.n||0)>(a.n||0)))?b:a;
const each=(a,b,f)=>{const o={...(a||{})};for(const k in b||{})o[k]=k in o?f(o[k],b[k]):b[k];return o};
const most=(a,b)=>each(a,b,(x,y)=>typeof x==='number'&&typeof y==='number'?Math.max(x,y):x);
const days=(a,b)=>each(a,b,most);
/* a: this device, b: another one. id and bid are their names. The climb and the choices he made last win; everything he learned is kept. */
MT.mergeSave=(a,b,id,bid)=>{if(!b||!b.up)return a;if(!a||!a.up){const o=JSON.parse(JSON.stringify(b));a={...o,study:o.study?{...o.study,d:{},dx:{}}:null,runAt:0,nameAt:0,meta:{},set:a&&a.set||{}}}
  const o={...a,up:Math.max(a.up||0,b.up||0),born:Math.min(a.born||Infinity,b.born||Infinity)};if((b.runAt||0)>(a.runAt||0)){o.run=b.run||null;o.runAt=b.runAt}
  const x=a.study,y=b.study;if(x||y){const p=x||{},q=y||{},s=o.study={...q,...p};for(const k of ['w','l','y'])s[k]=each(p[k],q[k],later);s.x=each(p.x,q.x,Math.min);s.x2=most(p.x2,q.x2);
    s.set=((q.set||{}).at||0)>((p.set||{}).at||0)?q.set:p.set||q.set;s.st=Math.min(p.st||Infinity,q.st||Infinity);if(!isFinite(s.st))delete s.st;
    /* every device keeps its own diary; the others' are kept beside it, so a day is the sum of them all */
    s.d=p.d||{};s.dx=each(p.dx,q.dx,days);if(bid)s.dx[bid]=days(s.dx[bid],q.d);delete s.dx[id]}
  const m=o.meta={...(b.meta||{}),...(a.meta||{})};m.by=each((a.meta||{}).by,(b.meta||{}).by,most);m.best=Math.max((a.meta||{}).best||0,(b.meta||{}).best||0);m.top=Math.max((a.meta||{}).top||0,(b.meta||{}).top||0);if((a.meta||{}).log||(b.meta||{}).log){m.log=each((a.meta||{}).log,(b.meta||{}).log,x=>x);for(const k of Object.keys(m.log).sort((x,y)=>(m.log[y].t||0)-(m.log[x].t||0)).slice(24))delete m.log[k]}if((a.meta||{}).taught||(b.meta||{}).taught)m.taught=1;
  o.set={...(b.set||{}),...(a.set||{})};if((b.nameAt||0)>(a.nameAt||0)){o.set.name=(b.set||{}).name||'';o.nameAt=b.nameAt}return o};
/* how much he earned is counted by device and added up */
MT.tally=()=>{const m=box().meta,s={pts:0,runs:0,wins:0};if(!m.by)return;for(const d in m.by)for(const k in s)s[k]+=m.by[d][k]||0;Object.assign(m,s)};
MT.earn=(k,n)=>{const m=box().meta;if(!m.by){m.by={};m.by[MT.devId()]={pts:m.pts||0,runs:m.runs||0,wins:m.wins||0}}const x=m.by[MT.devId()]=m.by[MT.devId()]||{};x[k]=(x[k]||0)+n;MT.tally()};
const store=()=>({load:()=>box().study||null,save:s=>{box().study=s;MT.save()}});
const keepLocal=()=>{try{localStorage.setItem(MT.KEY,JSON.stringify(box()))}catch(e){}};
const fresh=w=>{const B=box(),set=B.set;for(const k in B)delete B[k];Object.assign(B,{meta:{},set:{...set,name:''},born:Date.now(),wiped:w||0});MT.S=new MT.Study(MT.DATA,store(),{});keepLocal();MT.apply()};
/* returns true if the title screen has something new to show */
function take(v,bid){const B=box(),before=[B.runAt||0,(B.meta||{}).pts||0].join();const m=MT.mergeSave(B,v,MT.devId(),bid);
  if(MT.run){m.run=B.run;m.runAt=B.runAt}const S=m.study;for(const k in B)delete B[k];Object.assign(B,m);B.set=B.set||{};B.meta=B.meta||{};MT.tally();
  if(S){if(MT.run){for(const k of ['w','l','y','x','x2','dx','set','st'])if(S[k]!==undefined)MT.S.S[k]=S[k];B.study=MT.S.S}else MT.S=new MT.Study(MT.DATA,store(),{})}
  MT.apply();keepLocal();return [B.runAt||0,B.meta.pts||0].join()!==before}

/* ---------- GitHub ---------- */
const E=c=>{const e=new Error(c);e.code=c;return e};
async function gh(method,path,body,etag,tok){tok=tok||get(K.tok);if(!tok)throw E('key');const ctl=new AbortController(),t=setTimeout(()=>ctl.abort(),12000);let r;
  try{r=await fetch(API()+path,{method,headers:{Authorization:'Bearer '+tok,Accept:'application/vnd.github+json',...(body?{'Content-Type':'application/json'}:{}),...(etag?{'If-None-Match':etag}:{})},body:body?JSON.stringify(body):undefined,cache:'no-store',credentials:'omit',referrerPolicy:'no-referrer',signal:ctl.signal})}catch(e){throw E(navigator.onLine===false?'offline':'net')}finally{clearTimeout(t)}
  if(r.status===304)return {same:1};let j=null;try{j=await r.json()}catch(e){}
  if(!r.ok){const m=String(j&&j.message||'').toLowerCase();if(r.status===401)throw E('key');if(r.status===403||r.status===429)throw E(/rate|abuse|secondary/.test(m)||r.headers.get('x-ratelimit-remaining')==='0'?'slow':'perm');if(r.status===404)throw E('gone');throw E('server')}
  return {j,etag:r.headers.get('ETag'),link:r.headers.get('Link')}}
async function find(tok){const L=[];for(let p=1;p<=10;p++){const r=await gh('GET',`/gists?per_page=100&page=${p}`,null,null,tok),a=Array.isArray(r.j)?r.j:[];for(const g of a)if(g&&g.description===DESC&&typeof g.id==='string')L.push(g);if(a.length<100)break}L.sort((a,b)=>String(a.created_at).localeCompare(String(b.created_at))||a.id.localeCompare(b.id));return L.length?L[0].id:null}
const page=()=>{const B=box();return JSON.stringify({app:'inktower',v:1,id:MT.devId(),kind:KIND,at:Date.now(),box:B})};
async function read(f){if(!f)return null;let t=f.content;if(f.truncated){let u;try{u=new URL(f.raw_url)}catch(e){return null}if(u.host!=='gist.githubusercontent.com'&&!LOCAL)return null;try{const r=await fetch(u.href,{cache:'no-store',credentials:'omit',referrerPolicy:'no-referrer'});t=r.ok?await r.text():null}catch(e){t=null}}
  if(typeof t!=='string'||t.length>6e6)return null;let o;try{o=JSON.parse(t)}catch(e){return null}return o&&o.app==='inktower'&&o.v===1&&o.box&&typeof o.box==='object'&&/^[a-z0-9]{6}$/.test(o.id||'')?o:null}

/* ---------- the exchange ---------- */
const C=MT.C={on:()=>!!(get(K.tok)&&get(K.gist)),kind:KIND};
let run=null,tag=null,seen={},sent=0,last=0,timer=0,first=null;
const exchange=async()=>{if(!C.on())return false;setSt({busy:1});let news=false;
  try{const id=encodeURIComponent(get(K.gist));const r=await gh('GET','/gists/'+id,null,tag);
    if(!r.same){tag=r.etag;const files=[];for(const n in r.j.files||{})if(FILE.test(n)&&n!==mine()){const o=await read(r.j.files[n]);if(o&&'dev-'+o.id+'.json'===n)files.push(o)}
      const B=box(),W=Math.max(B.wiped||0,...files.map(o=>+o.box.wiped||0));const old=W>(B.wiped||0)&&(B.born||0)<W;if(old&&!MT.run){fresh(W);news=true}else if(old)tag=null;
      const devs={};for(const o of files.sort((a,b)=>(a.box.up||0)-(b.box.up||0))){devs[o.id]={k:String(o.kind||'?').slice(0,8),at:+o.at||0};if((o.box.born||0)<W||seen[o.id]===o.box.up)continue;if(take(o.box,o.id))news=true;seen[o.id]=o.box.up}setSt({devs});}
    const B=box();if(B.up&&B.up!==sent){const up=B.up;await gh('PATCH','/gists/'+id,{files:{[mine()]:{content:page()}}});sent=up;tag=null}
    last=Date.now();setSt({busy:0,ok:last,err:null});return news}
  catch(e){const c=e&&e.code||'net';setSt({busy:0,err:c});if(c==='slow')later1(5*60000);else if(c!=='key'&&c!=='perm'&&c!=='gone')later1(60000);return news}};
const later1=ms=>{clearTimeout(timer);timer=setTimeout(()=>C.sync(),ms)};
C.sync=()=>{if(!C.on())return Promise.resolve(false);if(run)return run;clearTimeout(timer);timer=0;run=exchange().then(n=>{run=null;if(!timer&&C.on()&&box().up&&box().up!==sent&&!st().err)later1(20000);if(n&&$('.tt')&&!MT.run){if($('#modal').lastElementChild)C.stale=1;else MT.title()}return n},()=>{run=null;return false});return run};
/* after a save: soon, but never more than once in 20 seconds */
C.soon=ms=>{if(!C.on()||timer||run)return;later1(Math.max(ms||12000,20000-(Date.now()-last)))};
/* he waits for the other devices a moment before going on with a climb, never longer */
C.ready=()=>first?Promise.race([first,new Promise(r=>setTimeout(r,4500))]):Promise.resolve();
C.connect=async tok=>{tok=String(tok||'').replace(/\s+/g,'');if(!TOK.test(tok))throw E('form');let id=await find(tok);if(!id){if(!box().up)MT.save(1);const r=await gh('POST','/gists',{description:DESC,public:false,files:{[mine()]:{content:page()}}},null,tok);id=r.j&&r.j.id;const again=await find(tok);if(again)id=again}if(!id)throw E('server');put(K.tok,tok);put(K.gist,id);tag=null;seen={};sent=0;setSt({err:null,devs:{},since:Date.now()});try{navigator.storage&&navigator.storage.persist&&navigator.storage.persist()}catch(e){}await C.sync();const s=st();if(s.err){const c=s.err;if(c==='perm'||c==='key'){C.off()}throw E(c)}return s};
C.off=()=>{for(const k of ['tok','gist','st'])put(K[k],null);tag=null;seen={};sent=0;clearTimeout(timer);timer=0;paint()};
/* erase everything on every device: the empty save says when it was emptied, and older saves are left behind */
C.wipe=async()=>{const w=Date.now();fresh(w);box().up=w;keepLocal();if(C.on()){sent=0;try{const id=encodeURIComponent(get(K.gist));await gh('PATCH','/gists/'+id,{files:{[mine()]:{content:page()}}})}catch(e){}}};
C.start=()=>{if(!C.on())return;first=C.sync();document.addEventListener('visibilitychange',()=>{if(document.hidden){if(box().up&&box().up!==sent)C.sync()}else if(Date.now()-last>15000)C.sync()});addEventListener('online',()=>C.sync())};
/* a save code replaces what is here, as the newest climb and the newest answers */
MT.loadCode=o=>{const n=Date.now(),v={...o,up:n,runAt:n,born:n};delete v.wiped;try{localStorage.setItem(MT.KEY,JSON.stringify(v))}catch(e){}};
const ago=t=>{if(!t)return 'not yet';const s=(Date.now()-t)/1000;return s<70?'just now':s<3600?Math.round(s/60)+' min ago':s<172800?Math.round(s/3600)+' h ago':Math.round(s/86400)+' days ago'};
const MSG={offline:'No internet right now. The game goes on, and your devices catch up later.',net:'I can’t reach GitHub right now. I’ll try again by itself.',server:'GitHub is having trouble. I’ll try again by itself.',slow:'GitHub asked me to wait a few minutes. I’ll try again by itself.',key:'The key no longer works. Make a new one and connect again.',perm:'This key can’t save. Make a new one with the button here, and change nothing on that page.',gone:'The save on GitHub was deleted. Disconnect, then connect again to make a new one.',form:'That doesn’t look like a key. It starts with github_pat_. Copy it again.',cam:'I can’t use the camera. Allow it for this page, or paste the key instead.'};

/* ================= the page for his devices ================= */
const tplURL=()=>'https://github.com/settings/personal-access-tokens/new?'+new URLSearchParams({name:`No Signal ${KIND} ${MT.devId()}`.slice(0,40),description:'Lets my game No Signal share its save between my devices. Gists only.',expires_in:'366',gists:'write'});
let shown=null;const paint=()=>{if(shown&&shown.isConnected)draw(shown)};
const topikKey=()=>{const t=get('tpbsync.tok');return TOK.test(t||'')?t:null};
function draw(b){const B=$('.cb',b),s=st(),sig=[C.on(),s.busy,s.err,s.ok,JSON.stringify(s.devs)].join();if(b.sig===sig)return;b.sig=sig;const m=()=>$('.cmsg',b);const say=(t,bad)=>{const x=m();if(x){x.textContent=t;x.classList.toggle('bad',!!bad)}};
  const go=async(tok,btn)=>{if(btn)btn.disabled=true;say('Connecting…');try{await C.connect(tok);b.sig='';draw(b);MT.toast('연결했습니다.','Connected.',2200);if($('.tt')&&!MT.run){MT.title()}}catch(e){say(MSG[e.code]||MSG.net,1);if(btn)btn.disabled=false}};
  if(!C.on()){B.innerHTML=`<div class="note big">${MT.ke('폰과 컴퓨터가 같은 기록을 씁니다. 기록은 내 깃허브 계정의 비밀 노트에 저장됩니다.','Your phone and computer share one save. It lives in a secret note on your own GitHub account.')}</div>`;const a=el('div','cways');B.append(a);const tk=topikKey();
    if(tk){const w=el('div','cway','<b>On this computer</b><small>Your TOPIK app’s key is already in this browser. It opens your gists and nothing else.</small>');w.append(MT.btn('TOPIK 앱의 열쇠 쓰기','Use my TOPIK app’s key',e=>go(tk,e.currentTarget)));a.append(w)}
    if(MT.IOS||KIND==='Android'||MT.touch){const w=el('div','cway','<b>From a device that is connected</b><small>There, open Settings, then Your devices, then Show the key. Point this camera at it.</small>');w.append(MT.btn('코드 찍기','Scan the code',()=>scan(b,t=>go(t))));a.append(w)}
    const w=el('div','cway',`<b>With a new key</b><small>1. Tap Make a key. GitHub opens with everything filled in.<br>2. Change nothing. Scroll down and tap <b>Generate token</b>.<br>3. Copy the key, come back here and paste it.${MT.IOS&&MT.installed()?'<br>On iPhone, tap Done at the top to come back.':''}</small><div class="crow"><a class="btn dk" href="${esc(tplURL())}" target="_blank" rel="noopener noreferrer">열쇠 만들기<small>Make a key</small></a></div><div class="crow"><input type="password" class="tin ctok" placeholder="github_pat_…" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" aria-label="Paste your key"></div>`);const cb=MT.btn('연결하기','Connect',e=>go($('.ctok',b).value,e.currentTarget));$('.crow:last-child',w).append(cb);a.append(w);
    B.append(el('div','cmsg','')) ;B.append(el('details','dt fld','<summary>Is this safe?</summary><div class="el">The key can read and write your GitHub gists and nothing else. It stays on this device. The save is a secret gist: not listed anywhere, but anyone who had its exact address could read it. It holds your study progress and your climb, nothing personal. Your other apps on koareckoningmaster.github.io share this browser’s storage, which is why the TOPIK app’s key can be used here.</div>'));return}
  const devs=Object.entries(s.devs||{}).sort((x,y)=>y[1].at-x[1].at);B.innerHTML=`<div class="note big">${MT.ke('이 기기는 연결되어 있습니다.','This device is connected. What you do here shows up on your other devices.')}</div><div class="cdev"><div><b>${KIND}</b><span>this device</span><i>${s.busy?'syncing…':esc(ago(s.ok))}</i></div>${devs.map(([,d])=>`<div><b>${esc(d.k)}</b><span></span><i>${esc(ago(d.at))}</i></div>`).join('')}</div><div class="cmsg ${s.err?'bad':''}">${s.err?esc(MSG[s.err]||MSG.net):devs.length?'':'No other device yet. Open the game there, then Settings, then Your devices.'}</div>`;
  const a=el('div','act');a.style.justifyContent='flex-start';a.append(MT.btn('지금 맞추기','Sync now',()=>{last=0;b.sig='';C.sync()}),MT.btn('열쇠 보여 주기','Show the key',()=>showKey(),'dk'),MT.btn('연결 끊기','Disconnect',async()=>{if(await MT.askYes('이 기기의 연결을 끊을까요?','Stop sharing on this device? Your progress stays here.')){C.off();b.sig='';draw(b)}},'dk'));B.append(a)}
MT.openCloud=()=>{const b=el('div','sheet setw scr clp');b.innerHTML='<div class="hd"><span class="chip">내 기기</span><span class="el" style="flex:1">Your devices</span></div><div class="cb"></div>';let c;const x=el('button','ib sm',MT.sv('x'));x.onclick=()=>c();$('.hd',b).append(x);c=MT.modal(b);shown=b;draw(b)};
/* the key as a square code, for the camera of the other device. It hides itself after a minute. */
const showKey=async()=>{const b=el('div','sheet setw');b.style.maxWidth='min(92vw,430px)';b.innerHTML=`<div class="hd"><span class="chip">열쇠</span><span class="el" style="flex:1">Point your phone at this</span></div><div class="qr"></div><div class="el">On the phone: open the game from its Home Screen icon, then Settings, Your devices, Scan the code. Don’t let anyone else photograph this. It closes by itself after a minute.</div>`;let c;const x=el('button','ib sm',MT.sv('x'));x.onclick=()=>c();$('.hd',b).append(x);c=MT.modal(b);setTimeout(()=>{if(b.isConnected)c()},60000);
  try{const {encode}=await import('../lib/uqr.mjs');const q=encode('INKTOWER1:'+get(K.tok),{ecc:'M',border:3}),n=q.size;let d='';for(let y=0;y<n;y++)for(let z=0;z<n;z++)if(q.data[y][z])d+=`M${z} ${y}h1v1h-1z`;$('.qr',b).innerHTML=`<svg viewBox="0 0 ${n} ${n}" shape-rendering="crispEdges"><path fill="#fff" d="M0 0h${n}v${n}H0z"/><path fill="#000" d="${d}"/></svg>`}catch(e){$('.qr',b).textContent='The code could not be drawn. Paste a new key on the phone instead.'}};
const lib=u=>new Promise((ok,no)=>{const s=document.createElement('script');s.src=u;s.onload=ok;s.onerror=no;document.head.append(s)});
const scan=async(page,done)=>{const say=t=>{const x=$('.cmsg',page);if(x){x.textContent=t;x.classList.add('bad')}};let s;try{s=await navigator.mediaDevices.getUserMedia({video:{facingMode:'environment',width:{ideal:1280}},audio:false})}catch(e){return say(MSG.cam)}
  const b=el('div','sheet setw');b.style.maxWidth='min(92vw,460px)';b.innerHTML='<div class="hd"><span class="chip">코드 찍기</span><span class="el" style="flex:1">Point the camera at the code</span></div>';const v=document.createElement('video');v.playsInline=true;v.muted=true;v.className='camv';v.srcObject=s;b.append(v);let on=true,c;const stop=()=>{on=false;s.getTracks().forEach(t=>t.stop())};const x=el('button','ib sm',MT.sv('x'));x.onclick=()=>{stop();c()};$('.hd',b).append(x);c=MT.modal(b,{onClose:stop});
  try{await v.play();if(!R.jsQR)await lib('lib/jsQR.js')}catch(e){stop();c();return say(MSG.cam)}const cv=document.createElement('canvas'),g=cv.getContext('2d',{willReadFrequently:true});
  const look=()=>{if(!on||!b.isConnected)return stop();if(v.videoWidth){const k=Math.min(1,720/v.videoWidth);cv.width=v.videoWidth*k;cv.height=v.videoHeight*k;g.drawImage(v,0,0,cv.width,cv.height);const im=g.getImageData(0,0,cv.width,cv.height),q=R.jsQR(im.data,im.width,im.height,{inversionAttempts:'dontInvert'});const m=q&&/^INKTOWER1:(github_pat_[A-Za-z0-9_]+)$/.exec(q.data);if(m){MT.A.fx('stamp');stop();c();return done(m[1])}}setTimeout(look,140)};look()};

/* ================= what he has finished in the TOPIK app (same browser only, read and never written) ================= */
MT.topik=()=>{const j=(k,d)=>{try{const v=JSON.parse(get(k));return v==null?d:v}catch(e){return d}},a=(k,d)=>{const v=j(k,d);return Array.isArray(v)?v:d};const g=[...a('topikG125',[]).map(i=>'b1g'+(+i)),...a('topikG2650',[]).map(i=>'b2g'+(+i))],u=a('topikL3',[]).map(String),x=a('topikRare',[]).map(String),m=j('topikMet',{}),w=m&&typeof m==='object'?Object.keys(m):[];return g.length+u.length+x.length+w.length?{g,u,x,w}:null};
MT.bringTopik=()=>{const t=MT.topik();return t?MT.S.bring(t):null};
})(typeof window!=='undefined'?window:globalThis);
