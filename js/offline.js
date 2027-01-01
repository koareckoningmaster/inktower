/* offline.js: the game as an app. It keeps the files it has used, can fetch all of them for playing without internet,
   and swaps to a new version only on the title screen, never in the middle of a climb. */
(function(R){
const MT=R.MT,{$,el,esc}=MT;
const O=MT.O={ok:'serviceWorker' in navigator&&location.protocol!=='file:',have:null,busy:null,fresh:null,going:0};
const ask=(m,ms)=>new Promise(res=>{const w=navigator.serviceWorker.controller;if(!w)return res(null);const c=new MessageChannel(),t=setTimeout(()=>res(null),ms||8000);c.port1.onmessage=e=>{clearTimeout(t);res(e.data)};w.postMessage(m,[c.port2])});
O.count=async()=>{if(!O.ok)return null;O.have=await ask({t:'have'});return O.have};
/* fetch every file, a few at a time, and tell how far it is */
O.all=onStep=>{if(O.busy)return O.busy;return O.busy=(async()=>{try{navigator.storage&&navigator.storage.persist&&await navigator.storage.persist()}catch(e){}let r=await O.count();if(!r)return {ok:false};let bad=0;while(r&&r.left.length&&bad<4){const part=r.left.slice(0,8);const a=await ask({t:'get',list:part},120000);if(!a||a.bad)bad++;else bad=0;r=await O.count();if(r&&onStep)onStep(r)}return {ok:!!r&&!r.left.length,r}})().finally(()=>{O.busy=null})};
/* a new version waits, complete, until he is on the title screen. Then it takes over and the page loads again. */
O.start=()=>{if(!O.ok)return;const N=navigator.serviceWorker,had=!!N.controller;let t=0;
  const ready=w=>{if(!w||!N.controller)return;O.fresh=w;if(!O.swap()&&MT.run)MT.toast('새 버전이 준비되었습니다.','A new version is ready. It loads the next time you’re on the title screen.',3600)};
  N.register('sw.js',{updateViaCache:'none'}).then(g=>{if(g.waiting)ready(g.waiting);g.addEventListener('updatefound',()=>{const w=g.installing;if(w)w.addEventListener('statechange',()=>{if(w.state==='installed')ready(w)})});const look=()=>{if(Date.now()-t>15*60000){t=Date.now();g.update().catch(()=>{})}};t=Date.now();document.addEventListener('visibilitychange',()=>{if(!document.hidden)look()});setInterval(look,30*60000)}).catch(()=>{O.ok=false});
  /* the very first visit: what was already loaded before the worker was awake is kept too, so the title screen is there without internet */
  if(!had)N.addEventListener('controllerchange',()=>setTimeout(()=>{const b=new URL('./',location.href).href,l=[...new Set(performance.getEntriesByType('resource').map(r=>r.name.split('?')[0]).filter(u=>u.startsWith(b)).map(u=>decodeURIComponent(u.slice(b.length))))];ask({t:'get',list:l},120000)},1500),{once:true});
  N.addEventListener('controllerchange',()=>{if(O.going||(had&&!MT.run&&$('.tt')&&once()))location.reload()})};
/* never twice within half a minute, whatever happens */
const once=()=>{try{const n=+sessionStorage.getItem('muktap.swap')||0;if(Date.now()-n<30000)return false;sessionStorage.setItem('muktap.swap',Date.now());return true}catch(e){return false}};
/* called on the title screen */
O.swap=()=>{if(!O.fresh||O.going||MT.run||!$('.tt')||$('#modal').lastElementChild||!once())return false;O.going=1;O.fresh.postMessage({t:'go'});return true};
/* Chrome and Edge offer to install; iPhone and iPad need the Share menu */
let ev=null;addEventListener('beforeinstallprompt',e=>{e.preventDefault();ev=e;const m=$('.menu');if(m)O.offer(m)});addEventListener('appinstalled',()=>{ev=null;const b=$('.mi-app');if(b)b.remove()});
O.offer=m=>{if(MT.installed()||$('.mi-app',m))return;if(ev){const b=el('button','mi mi-app','<b>앱으로 설치하기</b><small>Install as an app</small>');b.onclick=async()=>{MT.A.fx('click');const e=ev;ev=null;try{e.prompt();await e.userChoice}catch(x){}b.remove()};m.append(b)}
  else if(MT.IOS){const b=el('button','mi mi-app','<b>홈 화면에 추가하기</b><small>Add it to your Home Screen</small>');b.onclick=()=>{MT.A.fx('click');howto()};m.append(b)}};
const howto=()=>{const b=el('div','sheet setw');b.style.maxWidth='min(92vw,460px)';b.innerHTML=`<div class="hd"><span class="chip">홈 화면</span><span class="el" style="flex:1">Home Screen</span></div><div class="note big">From its own icon the game opens full screen, keeps its save for good and works without internet.</div><ol class="hw"><li>Open this page in <b>Safari</b>.</li><li>Tap <b>Share</b> (the square with the arrow).</li><li>Tap <b>Add to Home Screen</b>, then <b>Add</b>.</li><li>Open 신호 없음 from the new icon and connect it under Settings, Your devices. The icon keeps its own save until then.</li></ol>`;let c;const a=el('div','act');a.append(MT.btn('알겠어요','Got it',()=>c()));b.append(a);c=MT.modal(b)};
const mb=n=>n>=1e6?Math.round(n/1e6)+' MB':Math.round(n/1e3)+' KB';
/* the row in the settings */
O.row=()=>{const f=el('div','fld row','<label>인터넷 없이 하기<small>Play without internet</small></label><div class="off1"></div>'),h=$('.off1',f);if(!O.ok){h.innerHTML='<div class="el">This browser can’t keep the game offline.</div>';return f}
  const show=r=>{if(!f.isConnected&&f.once)return;f.once=1;if(!r){h.innerHTML='<div class="el">Open the game once more to turn this on.</div>';return}const p=r.n?r.got/r.bytes:0;if(!r.left.length){h.innerHTML=`<div class="el">Everything is on this device (${mb(r.bytes)}).</div>`;return}h.innerHTML=`<div class="pbar"><i style="width:${(p*100).toFixed(1)}%"></i></div><div class="el">${mb(r.got)} of ${mb(r.bytes)}</div>`;if(!O.busy){const b=MT.btn('모두 내려받기','Download it all',()=>{b.remove();O.all(show).then(x=>{if(x.ok)MT.toast('이제 인터넷 없이도 할 수 있습니다.','You can now play without internet.',2600);else MT.toast('다 받지 못했습니다.','Some files are still missing. Try again later.',2600);O.count().then(show)})},'dk');h.append(b)}};O.count().then(show);return f};
})(typeof window!=='undefined'?window:globalThis);
