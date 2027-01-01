/* main.js: starting up, screen size, saving, the top bar, and the order things happen in */
(function(R){
const MT=R.MT,{$,$$,el,esc}=MT;
const clamp=(v,a,b)=>v<a?a:v>b?b:v;
const KEY=MT.KEY='muktap.v1';
MT.oops=e=>{console.error(e);MT.lastErr=String(e&&e.stack||e)};
/* ---------- screen ---------- */
MT.size=()=>{const app=$('#app');const W=MT.W=app.clientWidth||innerWidth,H=MT.H=app.clientHeight||innerHeight;const tall=MT.tall=W/H<1.05;const u=MT.u=tall?Math.min(W/900,H/1600):Math.min(W/1600,H/900);document.documentElement.style.setProperty('--u',u+'px');app.classList.toggle('tall',tall);app.classList.toggle('wide',!tall);app.classList.toggle('short',!tall&&H<520);MT.cw=20*(tall?10.4:8.8)*u;MT.ch=MT.cw*1.5;MT.hs=clamp(238/MT.cw,1.5,2.7);
  const p=$('#safe'),c=getComputedStyle(p);MT.st=parseFloat(c.paddingTop)||0;MT.sb=parseFloat(c.paddingBottom)||0;if(MT.stage)MT.stage.size(W,H);if(MT.bt&&MT.bt.g)MT.bt.layout(1);if(MT.onSize)MT.onSize()};
/* ---------- saving: this device first, then the shared copy that follows him to his other devices ---------- */
const read=()=>{try{return JSON.parse(localStorage.getItem(KEY))||{}}catch(e){return {}}};
const box=MT.box=read();box.meta=box.meta||{};box.set={music:.5,sfx:.75,voice:1,spd:1,name:'',...(box.set||{})};box.born=box.born||Date.now();
let T1=0;
MT.save=now=>{box.up=Date.now();const w=()=>{T1=0;try{localStorage.setItem(KEY,JSON.stringify(box))}catch(e){MT.noStore=1}MT.C&&MT.C.soon()};if(now){clearTimeout(T1);w()}else if(!T1)T1=setTimeout(w,250)};
MT.saveRun=()=>{if(MT.run&&MT.A.lane.road)MT.run.mus=MT.A.roadState();box.run=MT.run||null;box.runAt=Date.now();MT.save();noted()};
/* a quiet word at the top when the climb has been written down */
let noteT=0;const noted=()=>{const t=$('#top');if(!MT.run||!t||!t.firstChild||MT.noStore||MT.tall||MT.H<500||Date.now()-noteT<25000)return;noteT=Date.now();const e=el('div','svd','저장됨<small>Saved</small>');t.append(e);MT.an(e,[{opacity:0},{opacity:1,offset:.15},{opacity:1,offset:.7},{opacity:0}],2600,{fill:'none',easing:'linear'}).then(()=>e.remove())};
const store={load:()=>box.study||null,save:s=>{box.study=s;MT.save()}};
MT.set=(k,v)=>{box.set[k]=v;if(k==='name')box.nameAt=Date.now();MT.apply();MT.save()};
MT.apply=()=>{MT.langUp&&MT.langUp(1);const s=box.set;Object.assign(MT.A.vol,{music:s.music,sfx:s.sfx,voice:s.voice});MT.A.mix();MT.A.pace=s.say||1;MT.spd=s.spd||1;if(MT.stage){MT.stage.scale=MT.spd;MT.stage.low=!!s.low;MT.stage.calm=!!s.calm||matchMedia('(prefers-reduced-motion:reduce)').matches}};
MT.name=()=>{const n=(box.set.name||'').trim();return /^[가-힣]{2,4}$/.test(n)?n:'한이름'};
/* ---------- top bar ---------- */
const HEART='<svg viewBox="0 0 24 24" style="width:1.25em;height:1.25em;flex:none"><path d="M12 21C5 15.500 2.500 12 2.500 8.300 2.500 5.300 4.800 3.300 7.300 3.300c2 0 3.700 1.100 4.700 3 1-1.900 2.700-3 4.700-3 2.500 0 4.800 2 4.800 5 0 3.700-2.500 7.200-9.500 12.700z" fill="#b3202b" stroke="#2a0508" stroke-width="1.300"/><path d="M6.500 6c-1.200.5-1.900 1.600-1.900 2.900" stroke="#f3a8a4" stroke-width="1.300" fill="none" stroke-linecap="round"/></svg>';
/* a quiet word that the climb is safe */
MT.savedSign=()=>{const e=el('div','saved',MT.C&&MT.C.on&&MT.C.on()?'저장됨 <small>Saved on all your devices</small>':'저장됨 <small>Saved</small>');$('#app').append(e);setTimeout(()=>e.remove(),2600)};
MT.HEART=HEART;let hk='';
/* numbers in the strip run to their new value and flash */
const tick=(e,to,f)=>{const from=e.n0;e.n0=to;e.run=(e.run||0)+1;const id=e.run;if(from==null||from===to||!e.isConnected){e.textContent=f(to);return}const up=to>from,t0=performance.now(),D=Math.min(900,260+Math.abs(to-from)*22)/(MT.spd||1);e.classList.remove('up','dn');void e.offsetWidth;e.classList.add(up?'up':'dn');const st=t=>{if(e.run!==id)return;const k=clamp((t-t0)/D,0,1);e.textContent=f(Math.round(from+(to-from)*(1-Math.pow(1-k,2))));if(k<1)requestAnimationFrame(st)};requestAnimationFrame(st)};
MT.hud=force=>{const run=MT.run,t=$('#top'),r=$('#rel');if(!run){if(hk!=='x'||force){hk='x';t.innerHTML='';t.style.display='none';r.innerHTML=''}return}
  const key=[run.hp,run.maxHp,run.gold,run.potions.join(),run.deck.length,run.act,run.floor,run.relics.map(x=>x.id+(x.n||0)).join(),MT.bt?1:0,MT.tall].join('|');if(key===hk&&!force)return;hk=key;t.style.display='';
  if(!t.firstChild||force){t.innerHTML=`<button class="face" style="background-image:url(img/bg/hero_portrait.webp);background-size:340%;background-position:71% 12%"></button><div class="stat hp">${MT.uic('heart')}<span class="v"></span></div><div class="stat gold">${MT.uic('gold')}<span class="v"></span></div><div id="pots"></div><div class="stat fl">${MT.uic('stair')}<span class="v"></span></div><div class="mid"></div><div class="gap"></div>`;$('.face',t).onclick=()=>MT.openChron();const tb=(n,ko,en,f)=>{const b=el('button','tb tb-'+n,MT.uic(n==='cog'?'gear':n));b.title=ko+' / '+en;b.setAttribute('aria-label',ko+' '+en);b.onclick=()=>{MT.A.unlock();MT.A.fx('click');f()};t.append(b);return b};tb('map','지도','Map',()=>MT.openMap());const d=tb('deck','덱','Deck',()=>MT.pileView('내 덱','Your deck',MT.run.deck,1));d.append(el('i'));tb('cog','설정','Settings',()=>MT.openSettings());
    MT.hook($('.hp',t),()=>MT.tipBox('체력','Health','0이 되면 쓰러진다. 다음 막으로 가면 다시 찬다.','At 0 you fall. It refills when you reach the next act.'));MT.hook($('.fl',t),()=>MT.tipBox('층','Floor','지금까지 올라온 층이다. 한 막은 14층이다.','How high you have climbed. One act has 14 floors.'));MT.hook($('.gold',t),()=>MT.tipBox('건전지','Batteries','가게에서 카드와 유물을 살 수 있다.','Spend them at the Light Seller’s stall.'))}
  tick($('.hp .v',t),run.hp,v=>v+'/'+run.maxHp);tick($('.gold .v',t),run.gold,v=>v);{const q=$('.fl',t);q.style.visibility=run.floor?'':'hidden';$('.v',q).textContent=run.floor||''}$('.tb-deck i',t).textContent=run.deck.length;const A=MT.ENC[run.act];$('.mid',t).innerHTML=`<b>${run.act}막 · ${esc(A.k)}</b><small>Act ${run.act} · ${esc(A.e)}${run.floor?` · floor ${run.floor}`:''}${run.stage?run.stage<0?' · gentle':` · level ${run.stage}`:''}</small>`;
  const P=$('#pots',t);P.innerHTML='';run.potions.forEach((id,i)=>{const b=el('button','pot '+(id?'has':''),id?MT.icPot(id):'');P.append(b);if(id){MT.hook(b,()=>MT.potTip(id));b.onclick=()=>MT.potMenu(i,b)}});
  r.innerHTML='';for(const x of run.relics){const n=x.id==='mask'?x.n:0;const e=el('div','rl',MT.icRelic(x.id)+(n?`<u>${n}</u>`:''));e.dataset.id=x.id;MT.hook(e,()=>MT.relicTip(x));r.append(e)}MT.relH=(MT.tall?102:64)*MT.u+Math.max(r.offsetHeight||0,MT.tall?Math.max(30,80*MT.u):0)+8*MT.u;document.documentElement.style.setProperty('--relh',MT.relH+'px')};
MT.potMenu=(i,b)=>{const run=MT.run,id=run.potions[i];if(!id)return;const p=MT.POTIONS[id];const w=el('div','potm');w.innerHTML=MT.potTip(id);const a=el('div','act');a.style.justifyContent='flex-start';const close=()=>{w.remove();document.removeEventListener('pointerdown',out,true)};const out=e=>{if(!w.contains(e.target))close()};
  const use=MT.btn('쓰기','Use',()=>{close();MT.tip();if(MT.bt)MT.bt.potion(i,b);else if(p.any){run.potions[i]=null;p.any(run);MT.A.fx('heal');MT.hud();MT.saveRun()}});use.disabled=!(MT.bt||p.any);a.append(use,MT.btn('버리기','Throw away',()=>{close();MT.tip();run.potions[i]=null;MT.A.fx('discard');MT.hud();MT.saveRun()},'dk'));w.append(a);$('#app').append(w);MT.tip();const r=b.getBoundingClientRect(),q=w.getBoundingClientRect();w.style.left=clamp(r.left,6,MT.W-q.width-6)+'px';w.style.top=(r.bottom+8)+'px';setTimeout(()=>document.addEventListener('pointerdown',out,true),0)};
/* a relic flashing when it does something */
MT.flash=id=>{const e=$(`.rl[data-id="${id}"]`);if(!e)return;e.classList.remove('go');void e.offsetWidth;e.classList.add('go')};

/* ---------- keys ---------- */
const topSheet=()=>{const a=$('#ask').lastElementChild;return a&&a.firstElementChild&&a.firstElementChild.key?a.firstElementChild:null};
document.addEventListener('keydown',e=>{if(MT.wiping||e.ctrlKey||e.metaKey||e.altKey||/INPUT|TEXTAREA/.test((e.target||{}).tagName||''))return;MT.A.unlock();const k={KeyZ:'z',KeyX:'x',KeyC:'c',KeyV:'v',KeyE:'e',KeyR:'r',KeyM:'m',KeyD:'d'}[e.code]||e.key.toLowerCase();const s=topSheet();if(s){if(s.key(k)){e.preventDefault();return}return}
  const m=$('#modal').lastElementChild;if(m){if(k==='escape'&&m.close&&!m.lock){m.close();e.preventDefault()}else if(m.key&&m.key(k))e.preventDefault();return}
  if(MT.bt){if(MT.bt.key(k,e)){e.preventDefault();return}}else if(MT.roomKey&&MT.roomKey(k)){e.preventDefault();return}
  if(MT.run&&k==='m'){MT.openMap();e.preventDefault()}else if(MT.run&&k==='d'){MT.pileView('내 덱','Your deck',MT.run.deck,1);e.preventDefault()}else if(k==='escape'){MT.openSettings();e.preventDefault()}});

/* ================= the order of things ================= */
MT.start=async o=>{const run=MT.run=MT.newRun(o&&o.seed||Math.random().toString(36).slice(2,9),{stage:(o&&o.stage)||0});run.at={s:'spirit'};MT.S.seal(run);MT.saveRun();MT.hud(1);return MT.flow()};
MT.enter=(run,n)=>{run.floor++;if(n==='boss'){run.at={s:'fight',k:'boss',enc:MT.pickFight(run,'boss')};return}run.map.at={x:n.x,y:n.y,to:n.to,t:n.t};run.map.path.push([n.x,n.y]);let t=n.t;if(t==='event'){if(MT.has(run,'compass')){MT.heal(run,5);MT.flash('compass')}t=MT.unknown(run)}
  if(t==='enemy'||t==='elite')run.at={s:'fight',k:t,enc:MT.pickFight(run,t)};else if(t==='shop')run.at={s:'shop',d:MT.makeShop(run)};else if(t==='chest'){const g=MT.lootGold(run,MT.dice(run,'misc').int(42,53));run.at={s:'chest',rel:[MT.rollRelic(run)],gold:run.relics.some(r=>MT.RELICS[r.id].nogold)?0:g};if(MT.has(run,'key')){let k,i=0;do{k=MT.rollRelic(run)}while(run.at.rel.includes(k)&&i++<9);run.at.rel.push(k)}}else if(t==='rest')run.at={s:'rest'};else if(t==='wall')run.at={s:'wall'};else run.at={s:'event',id:MT.pickEvent(run).id}};
const ROOM={shop:1,chest:1,rest:1,wall:1,event:1};
/* what the place itself sounds like, under the music */
const amb=(run,a)=>MT.A.amb(a.s==='rest'?'rest':a.s==='shop'?'shop':a.s==='spirit'?({sp_mountain:'forest',sp_dragonking:'water'}[MT.SPIRITS[run.act].id]||'rest'):a.s==='end'?(a.win?'forest':'act1'):a.k==='boss'?({imugi:'water',jangsanbeom:'forest'}[(run.bosses||[])[run.act-1]]||'act'+run.act):'act'+run.act);
/* the next room is set up behind the brush strokes, so it is complete when they pull away */
const behind=async(run,a,to)=>{let P;const f=async()=>{$('#room').innerHTML='';MT.stage.clear();await MT.preScene(run,a);P=MT.rm[a.s](run,a);await new Promise(r=>setTimeout(r,40))},at=MT.from;MT.from=null;await(to==='climb'?MT.climb(f):MT.wipe(f,to||(a.s==='end'?a.win?'end1':'end0':a.s),{at}));return P};
MT.flow=async()=>{const run=MT.run,tok=MT.tok=(MT.tok||0)+1,live=()=>MT.run===run&&MT.tok===tok;let prev=null,now=null;
  while(live()){const a=run.at;prev=now;now=a.s;MT.hud();MT.langUp();amb(run,a);
    if(a.s==='spirit'){await behind(run,a,prev==='actend'?'climb':prev?'spirit':'run');if(!live())return;run.map=MT.makeMap(run);run.at={s:'map'};MT.saveRun();MT.actCard=1}
    else if(a.s==='map'){MT.savedSign();MT.A.music('act'+run.act);MT.A.soft(.74);const n=await new Promise(res=>MT.toMap(async()=>{MT.mapPick(run).then(res);if(MT.actCard){MT.actCard=0;setTimeout(()=>{const b=el('div','ban');b.style.setProperty('--t','2.2s');const A=MT.ENC[run.act];b.innerHTML=`<div><b>${run.act}막 · ${esc(A.k)}</b><br><small>Act ${run.act} · ${esc(A.e)}</small></div>`;$('#app').append(b);setTimeout(()=>b.remove(),2250);MT.A.fx('gong')},620)}},!run.map.at,prev));if(!live())return;MT.enter(run,n);MT.saveRun()}
    else if(a.s==='fight'){MT.A.soft(1);MT.A.music(a.k==='boss'?(run.act===3?'final':'boss'):a.k==='elite'?'elite':'act'+run.act);let bt;const at=MT.from;MT.from=null;const res=await new Promise(ok=>MT.wipe(async()=>{$('#room').innerHTML='';bt=new MT.Battle(run,a.enc,a.k);bt.opened=MT.opened;const rd=new Promise(r=>bt.shown=r);bt.start().then(ok);await Promise.race([rd,new Promise(r=>setTimeout(r,9000))])},a.k,{at}));if(!live())return;run.stats.time=(run.stats.time||0);{/* the words of the whole climb, for its last page */const M=run.lw=run.lw||[];for(const [i,r] of bt.g.metw||[]){const j=M.findIndex(x=>x[0]===i);const o=j>=0?M.splice(j,1)[0]:null;M.push([i,r===0?0:o&&o[1]===2?2:r])}while(M.length>60)M.shift()}if(res==='win'){run.stats[a.k==='enemy'?'fights':a.k==='elite'?'elites':'bosses']++;run.at={s:'loot',k:a.k,L:MT.rollLoot(run,a.k,bt.g),w:(bt.g.metw||[]).slice(-8)};MT.saveRun()}else{run.at={s:'end',win:0,by:((bt.g.E||[]).find(e=>e.hp>0)||{}).id};MT.saveRun()}}
    else if(a.s==='loot'){if(!MT.stage.units.length&&!MT.stage.bg.a)await MT.setScene('bg_act'+run.act,run.act,0);await MT.rm.loot(run,a);if(!live())return;run.at=a.k==='boss'?{s:'actend'}:{s:'map'};MT.saveRun()}
    else if(ROOM[a.s]){await behind(run,a);if(!live())return;run.at={s:'map'};MT.saveRun()}
    else if(a.s==='actend'){await behind(run,a);if(!live())return;if(run.act>=3)run.at={s:'end',win:1};else{run.act++;run.map=null;run.at={s:'spirit'}}MT.saveRun()}
    else if(a.s==='end'){const n=await behind(run,a);if(!live())return;MT.run=null;MT.saveRun();MT.hud(1);if(n==='again')return MT.start({stage:run.stage});return MT.wipe(()=>MT.title(),'title')}
    else{run.at={s:'map'};if(!run.map)run.at={s:'spirit'}}}};
MT.quit=()=>{$('#app').classList.remove('endst');MT.saveRun();MT.tok=(MT.tok||0)+1;if(MT.bt)MT.bt.stopAll();MT.roomKey=null;MT.onSize=null;$('#modal').innerHTML='';$('#ask').innerHTML='';$('#room').innerHTML='';MT.A.far(0);MT.A.hush();MT.stage.clear();const keep=MT.run;MT.run=null;MT.hud(1);MT.box.run=keep;MT.box.runAt=Date.now();MT.save(1);return MT.title()};
/* ---------- start ---------- */
const j=u=>fetch(u).then(r=>r.ok?r.json():null).catch(()=>null);
MT.boot=async()=>{const [D,aud,sfx,units,masks,art,songs,anim,live,lines,fit]=await Promise.all(['data/study.json','data/aud.json','data/sfx.json','img/units.json','img/masks.json','data/art.json','data/songs.json','data/anim.json','data/live.json','data/lines.json','data/fit.json'].map(j));
  MT.DATA=D;MT.ANIM=anim||{};MT.LIVE=live||{};MT.LINES=lines||{};MT.FIT=fit||null;MT.UNITS=units;MT.MASKS=masks||{};const a=art||{};MT.TONE=a.tone||{};MT.HAS=Object.fromEntries((a.ui||[]).map(n=>[n,1]));MT.HASC=new Set(a.c||[]);MT.HASB=new Set(a.bg||[]);MT.HASE=new Set(a.ev||[]);MT.WPIC=a.w||{};MT.GPIC=a.g||{};MT.FLIP=a.flip||{};MT.BITS=a.bits;if(a.pose)MT.POSE=a.pose;MT.BOX=a.box||{};if(songs){MT.SONGS=songs.songs;MT.MUSIC=songs.pools}
  MT.A.index(aud||{},sfx||{});MT.stage=new MT.Stage($('#stage'));MT.S=new MT.Study(D,store,{});MT.size();MT.apply();addEventListener('resize',()=>{clearTimeout(MT.rz);MT.rz=setTimeout(MT.size,60)});
  if(matchMedia('(pointer:coarse)').matches)$('#app').classList.add('touch');addEventListener('pointerdown',e=>{MT.touch=e.pointerType!=='mouse';$('#app').classList.toggle('touch',MT.touch);MT.A.unlock();MT.A.sfxLoad()},{passive:true,capture:true});
  if(document.fonts&&document.fonts.load)await Promise.race([Promise.all([document.fonts.load('400 20px DoHyeon','가'),document.fonts.load('400 20px Gugi','신'),document.fonts.load('400 20px PlexKR','가'),document.fonts.load('600 20px PlexKR','가')]),new Promise(r=>setTimeout(r,2500))]);
  $('#load').classList.add('off');setTimeout(()=>$('#load').remove(),700);
  if(MT.testHook)return MT.testHook();MT.C&&MT.C.start();MT.O&&MT.O.start();return MT.title()};
})(typeof window!=='undefined'?window:globalThis);
