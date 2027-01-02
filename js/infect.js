/* infect.js : when little is left of him, the rogue AI also gets into everything he sees of himself: health, power, cards, piles, signs, the map.
   It never replaces a part. The sick picture of a part has one and the same cut as the healthy one (tools/ui.py) and lies over it like a second
   exposure: see-through, for a moment, often only in a band, in crumbs or in a strip. Nothing at all above two fifths of his health. Korean that has to be read is never touched.
   Under two fifths of his health something flickers about every two seconds, clearly to be seen: the sick picture comes through whole, and rows of the part
   slip sideways in red and cyan. Under twenty points the parts also jump, tear harder and come loose, at ten it does not go away.
   states: 1 2 3 w: its own metal turns into mouths | a: the face of the rogue AI | h o: hollow, black with a red and a cyan edge */
(R=>{
const MT=R.MT,$=(q,r)=>(r||document).querySelector(q),$$=(q,r)=>[...(r||document).querySelectorAll(q)],now=()=>performance.now();
const rnd=(a,b)=>a+Math.random()*(b-a),any=L=>L[Math.floor(Math.random()*L.length)],/* hollow pictures are the rare ones */rare=/(h\d*|_o)$/,draw=(L,w)=>{const a=L.filter(v=>!rare.test(v)),b=L.filter(v=>rare.test(v));return !a.length?any(b):b.length&&Math.random()<(w||.14)?any(b):any(a)},clamp=(v,a,b)=>Math.max(a,Math.min(b,v)),fx=(n,o)=>MT.A.fx(n,o);
const url=n=>`url("${new URL('img/ui/'+n+'.webp',document.baseURI).href}")`;
/* ---------- the parts. k: how the picture is hung: bi a stretched frame, bg a plain picture, pile a card back, top the steel beam ---------- */
const PARTS=[
 {n:'bar',q:'.foe.me .bar',k:'bi',w:3,2:['hb2','hbh1'],3:['hb3','hbh3','hb2','hbh2']},
 {n:'nrg',q:'.nrg',k:'bg',w:2,2:['en1','enh1','enh2'],3:['en2','enh4','enh3']},
 {n:'end',q:'.end',k:'bi',w:2,2:['ar2','arh1'],3:['ar3','arh3','arh2']},
 {n:'pile',q:'.pile',all:1,k:'pile',w:2,2:['cb1','cbh1','cba1'],3:['cb2','cba2','cbh3','cba1']},
 {n:'top',q:'#top',k:'top',w:1,2:['tp1','tph1'],3:['tp2','tph2']},
 {n:'li',q:'.li',all:1,k:'bi',w:1,2:['rwh1','rww'],3:['rww','rwh2']},
 {n:'btn',q:'.btn:not(.big):not(.bk)',all:1,k:'bi',w:1,2:['bth1','btw'],3:['btw','bth2']},
 {n:'big',q:'.btn.big',all:1,k:'bi',w:1,2:['ar2','arh1'],3:['ar3','arh3','arh2']},
 {n:'rib',q:'.ttl.rib',all:1,k:'bg',w:.5,2:['bn_clothw'],3:['bn_clothw']}];
const PAN={sheet:{n:'sheet',k:'bi',2:['pnh','pnw'],3:['pna','pnw','pnh']},board:{n:'board',k:'bi',2:['pdw','pdh'],3:['pda','pdw','pdh']}};
const OWN=new Set(['bar','nrg','end','pile','top']);/* these belong to his own sight; at the end they stay sick */
const seen=e=>{if(!e.isConnected)return false;const r=e.getBoundingClientRect();return r.width>8&&r.bottom>0&&r.top<innerHeight&&r.right>0&&r.left<innerWidth};
/* ---------- pictures are fetched one stage ahead, a part only flickers when its pictures are there ---------- */
const PIC=new Map(),need=n=>{let p=PIC.get(n);if(!p){p={ok:0,i:new Image()};PIC.set(n,p);p.i.decoding='async';p.i.onload=()=>{p.ok=1};p.i.src='img/ui/'+n+'.webp'}return p.ok};
/* hollow pictures are something rare, otherwise nobody is afraid of them any more */
const HOL=/^(hb|en|ar|cb|tp|rw|bt|pn|pd)h\d?$|_o$/,choose=L=>{const a=L.filter(v=>!HOL.test(v)),b=L.filter(v=>HOL.test(v));return b.length&&(!a.length||Math.random()<.1)?any(b):any(a)};
const plain=e=>!e.querySelector('.md'),files=(p,v)=>p.n==='top'?['l','m','r'].map(k=>v+k):p.n==='li'?[v,v.replace('rw','rx')]:[v],ready=(p,v)=>files(p,v).map(need).every(Boolean);
let fetched=1;const fetchTo=L=>{if(L<=fetched)return;const l=[];for(let k=Math.max(2,fetched+1);k<=L;k++){for(const p of [...PARTS,PAN.sheet,PAN.board])for(const v of p[k])l.push(...files(p,v));l.push(k===2?'mpw':'mpa')}fetched=L;let i=0;const go=()=>{if(i<l.length){need(l[i++]);setTimeout(go,50)}};go()};
/* ---------- the second exposure ---------- */
/* crumbs: a tile of broken data, used as a stencil */
let CRUMB='';const crumbs=()=>{if(CRUMB)return CRUMB;const c=document.createElement('canvas');c.width=120;c.height=120;const g=c.getContext('2d');if(!g)return '';for(let y=0;y<20;y++){let on=Math.random()<.5;for(let x=0;x<20;){const n=1+Math.floor(Math.random()*5);if(on){g.globalAlpha=Math.random()<.7?1:.45;g.fillRect(x*6,y*6,n*6,6)}x+=n;on=!on}}return CRUMB=`url(${c.toDataURL()})`};
const layer=(e,p)=>{let z=e.zl;if(z&&z.isConnected&&z.parentNode===e)return z;z=document.createElement('z-l');z.className='zl zl-'+p.k;z.setAttribute('aria-hidden','true');if(p.k==='bi'){const c=getComputedStyle(e);for(const s of ['Left','Right','Top','Bottom'])z.style[s.toLowerCase()]='-'+c['border'+s+'Width']}e.insertBefore(z,e.firstChild);return e.zl=z};
const hang=(z,p,v)=>{if(p.k==='top'){for(const k of 'lmr')z.style.setProperty('--t'+k,url(v+k))}else if(p.k==='bi')z.style.borderImageSource=url(p.n==='li'&&plain(z.parentNode)?v.replace('rw','rx'):v);else z.style.backgroundImage=url(v)};
/* the ways it comes through: whole, as a band that runs down, in crumbs, as strips that are a little out of place */
const STENCIL=[
 [3,()=>null],
 [4,(z,ms)=>{const m='linear-gradient(#0000,#000 26%,#000 64%,#0000)',s=z.style;s.webkitMaskImage=s.maskImage=m;s.webkitMaskSize=s.maskSize='100% 58%';s.webkitMaskRepeat=s.maskRepeat='no-repeat';return z.animate([{maskPosition:'0 -140%',webkitMaskPosition:'0 -140%'},{maskPosition:'0 240%',webkitMaskPosition:'0 240%'}],{duration:ms,fill:'forwards'})}],
 [4,(z,ms)=>{const s=z.style;s.webkitMaskImage=s.maskImage=crumbs();s.webkitMaskSize=s.maskSize='120px';const P=Array.from({length:7},()=>{const v=`${Math.round(rnd(0,20))*6}px ${Math.round(rnd(0,20))*6}px`;return {maskPosition:v,webkitMaskPosition:v,easing:'steps(1)'}});return z.animate(P,{duration:ms,fill:'forwards'})}],
 [3,(z,ms)=>z.animate(Array.from({length:6},()=>{const a=rnd(0,66),b=Math.max(0,100-a-rnd(18,46));return {clipPath:`inset(${a.toFixed(0)}% -30% ${b.toFixed(0)}% -30%)`,translate:`${rnd(-7,7).toFixed(0)}px 0`,easing:'steps(1)'}}),{duration:ms,fill:'forwards'})]];
/* at two fifths it has to be recognized: mostly whole or in strips */const CLEAR=[0,0,0,0,3,3,3,1,2];
const SUM=STENCIL.reduce((a,x)=>a+x[0],0),stencil=(z,ms,n)=>{const s=z.style;for(const k of ['maskImage','maskSize','maskRepeat'])s[k]=s['webkit'+k[0].toUpperCase()+k.slice(1)]='';let r=Math.random()*SUM,f=STENCIL[0][1];if(n!=null)f=STENCIL[n][1];else for(const [w,g] of STENCIL)if((r-=w)<0){f=g;break}return f(z,ms)};
/* lay the sick picture over the healthy one: it swells up, drops, swells up again and is gone. stay: how much of it remains */
const expose=(z,ms,top,stay,n)=>{if(!z.animate)return;if(z.za)for(const a of z.za)a.cancel();const s0=z.zs||0,hold=stay||0;z.zs=hold;z.style.opacity=String(hold);z.style.mixBlendMode=hold?'normal':any(['normal','normal','normal','hard-light']);
  const m=hold?null:stencil(z,ms,n),j=()=>top*rnd(.55,1),a=z.animate([{opacity:s0},{opacity:j(),offset:.13},{opacity:top*rnd(.12,.3),offset:.25},{opacity:top,offset:.38},{opacity:j(),offset:.55},{opacity:top*.85,offset:.74},{opacity:hold}],{duration:ms,easing:'linear'});z.za=[a,m].filter(Boolean);z.zt=now()+ms;a.finished.then(()=>{if(m)m.cancel();stencil(z,0,0)},()=>0);return a};
const fade=(z,ms)=>{if(!z||!(z.zs>0))return;const s=z.zs;z.zs=0;z.style.opacity='0';if(z.animate)z.za=[z.animate([{opacity:s},{opacity:s*.3,offset:.3},{opacity:s*.7,offset:.45},{opacity:0}],{duration:ms||600})]};
/* L 2 or 3. o: top how strong at most, stay how much remains, ms, n which stencil, v which picture */
const flick=(p,e,L,o)=>{o=o||{};L=clamp(L,2,3);if(e.zl&&e.zl.zt>now()&&!o.now)return false;const pool=p[L].filter(v=>ready(p,v));if(!pool.length)return false;const z=layer(e,p),v=o.v||draw(pool);hang(z,p,v);expose(z,o.ms||(L>=3?rnd(420,780):rnd(540,920)),o.top||(L>=3?rnd(.72,.96):rnd(.88,1)),o.stay,o.n!=null?o.n:L<3&&!o.stay?any(CLEAR):null);
  if(L<3&&OWN.has(p.n)&&!o.calm)rip(e,rnd(170,330),p.n==='top'?rnd(.6,.85):rnd(.42,.68));
  const S=MT.stage;if(L>=3&&S&&S.blocks&&!S.low&&OWN.has(p.n)&&p.n!=='top'&&Math.random()<.5){const r=e.getBoundingClientRect();S.blocks(r.left+r.width/2,r.top+r.height/2,5,{w:r.width*1.2,h:r.height*1.15,s:clamp(MT.u*1.5,.9,2)})}return true};
const list=p=>p.all?$$(p.q):[$(p.q)].filter(Boolean);
const live=()=>PARTS.map(p=>[p,list(p).filter(e=>seen(e)&&!e.closest('[aria-hidden=true]')&&!(e.zl&&e.zl.zt>now()))]).filter(x=>x[1].length);
/* ---------- the cards in his hand. What he holds or looks at closely stays whole ---------- */
const hand=()=>$$('#hand .card').filter(e=>e.v&&!e.v.big&&e.c);
const skins=(c,L)=>{const d=MT.def(c),b=MT.frame(d);return b.startsWith('frame_curse')?[MT.face(d,c),MT.face(d,c),b+'_w',b+'_o']:(L>=3?['_a','_w','_a','_o']:['_w','_a','_o']).map(z=>b+z)};
const card=(e,L,o)=>{o=o||{};if(!e.c||e.zl&&e.zl.zt>now()&&!o.now)return false;const pool=skins(e.c,L).filter(need);if(!pool.length)return false;let z=e.zl;if(!z){z=e.zl=document.createElement('z-l');z.className='zl fr';z.setAttribute('aria-hidden','true')}if(z.parentNode!==e){const f=$('.fr',e);if(!f)return false;f.after(z)}z.style.backgroundImage=url(o.v||draw(pool));expose(z,o.ms||(L>=3?rnd(320,680):rnd(480,820)),o.top||(L>=3?rnd(.62,.9):rnd(.72,.92)),o.stay,o.n!=null?o.n:L<3&&!o.stay?any(CLEAR):null);if(L<3)rip(e,rnd(150,280),rnd(.4,.6));return true};
/* ---------- below twenty points his display comes loose: parts jump out of their place, rows of them slip sideways and the colors come apart.
   It is done with a filter, so the whole part tears, numbers included. On a card only picture and frame tear, the words stand still ---------- */
const NS='http://www.w3.org/2000/svg';let RIP=null,ripN=0;
const rips=()=>{if(RIP)return RIP;const g=document.createElementNS(NS,'svg');g.setAttribute('aria-hidden','true');g.style.cssText='position:absolute;width:0;height:0;pointer-events:none';
  g.innerHTML=[0,1,2,3].map(i=>`<filter id="rip${i}" x="-25%" y="-6%" width="150%" height="112%" color-interpolation-filters="sRGB"><feTurbulence type="fractalNoise" baseFrequency="0 .08" numOctaves="1" seed="${i*9+2}"/><feComponentTransfer result="m"><feFuncR type="discrete" tableValues="0 0 0 0 0 0 .3 .5 .5 .7 1 1 1 1 1 1"/><feFuncG type="discrete" tableValues=".5"/><feFuncB type="discrete" tableValues=".5"/><feFuncA type="discrete" tableValues="1"/></feComponentTransfer><feDisplacementMap in="SourceGraphic" in2="m" scale="20" xChannelSelector="R" yChannelSelector="G" result="t"/><feColorMatrix in="t" values="1 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1 0"/><feOffset dx="-2" result="r"/><feColorMatrix in="t" values="0 0 0 0 0 0 1 0 0 0 0 0 1 0 0 0 0 0 1 0"/><feOffset dx="2" result="c"/><feBlend in="r" in2="c" mode="screen"/></filter>`).join('');document.body.append(g);
  return RIP=[...g.children].map(f=>({tb:f.querySelector('feTurbulence'),dm:f.querySelector('feDisplacementMap'),of:f.querySelectorAll('feOffset')}))};
/* k: how hard */
const rip=(e,ms,k)=>{if(!e||e.rp||!e.isConnected)return;const F=rips(),i=ripN=(ripN+1)%F.length,f=F[i],X=e.c?[...e.children].filter(x=>/^(art|fr|zl fr)$/.test(x.className)):[e],h=e.offsetHeight||60,u=clamp(MT.u||1,.55,1.6),t0=now();e.rp=1;f.tb.setAttribute('baseFrequency','0 '+clamp(4.4/h,.016,.13).toFixed(3));for(const x of X)x.style.filter=`url(#rip${i})`;
  const step=()=>{if(now()-t0>ms||!e.isConnected){for(const x of X)x.style.filter='';e.rp=0;return}f.tb.setAttribute('seed',Math.floor(rnd(1,900)));f.dm.setAttribute('scale',(rnd(.4,1)*k*58*u*(Math.random()<.5?-1:1)).toFixed(1));const c=rnd(1,4.6)*k*u;f.of[0].setAttribute('dx',(-c).toFixed(1));f.of[1].setAttribute('dx',c.toFixed(1));setTimeout(step,rnd(42,88))};step()};
const jolt=(e,ms,k)=>{if(!e||!e.animate)return;const n=Math.max(3,Math.round(ms/52)),u=clamp(MT.u||1,.55,1.6),P=Array.from({length:n},(_,i)=>{const q=(1-.5*i/n)*k*u;return {translate:`${(rnd(-13,13)*q).toFixed(1)}px ${(rnd(-6,6)*q).toFixed(1)}px`,easing:'steps(1)'}});P.push({translate:'0px 0px'});e.animate(P,{duration:ms})};
const dire=()=>{const r=MT.run;return !!(r&&(MT.direAs!=null?MT.direAs:r.hp>0&&r.hp<20))};
/* one or several parts at once, or one after the other, as if something ran through the whole display */
const loose=(L,rd)=>{const E=live().filter(x=>OWN.has(x[0].n)).flatMap(([p,l])=>l.map(e=>[p,e])),H=hand(),hard=L>=3,k=hard?rnd(.75,1.25):rnd(.45,.85),hit=(p,e,d)=>setTimeout(()=>{if(off()||!e.isConnected)return;const ms=rnd(150,330)*(hard?1.25:1);rip(e,ms,k*(p.n==='top'?1.3:1));if(p.n!=='top')jolt(e,ms,k*(p.n==='pile'?.7:1));if(Math.random()<.6)flick(p,e,hard?3:2,{ms:ms*1.5,stay:e.zl&&e.zl.zs||0,now:1})},d),hc=(e,d)=>setTimeout(()=>{if(off()||!e.isConnected||e.v&&e.v.big)return;const ms=rnd(140,300);rip(e,ms,k*.8);if(!rd)jolt(e,ms,k*.5);if(Math.random()<.5)card(e,hard?3:2,{ms:ms*1.6})},d);if(!E.length&&!H.length)return;const r=Math.random();
  if(r<(hard?.34:.2)){/* it runs through everything from left to right */const A=[...E.filter(x=>x[0].n!=='top').map(([p,e])=>[e,()=>hit(p,e,0)]),...(rd?[]:H.map(e=>[e,()=>hc(e,0)]))].map(x=>[x[0].getBoundingClientRect().left,x[1]]).sort((a,b)=>a[0]-b[0]);A.forEach((x,i)=>setTimeout(x[1],i*rnd(38,70)))}
  else if(H.length&&!rd&&r<.58){const n=hard?2+Math.floor(Math.random()*3):1+(Math.random()<.4);for(let i=0;i<n;i++)hc(any(H),i*rnd(30,110))}
  else if(E.length){const n=hard?2:1+(Math.random()<.45);for(let i=0;i<n;i++){const [p,e]=any(E);hit(p,e,i*rnd(40,140))}}
  /* at the very end the whole display lurches */
  if(hard&&!rd&&Math.random()<.3)for(const q of ['#bt','#hand','#top']){const e=$(q);if(e)e.animate([{translate:`${(rnd(8,17)*(Math.random()<.5?-1:1)*MT.u).toFixed(0)}px 0`,easing:'steps(1)'},{translate:`${(rnd(-7,7)*MT.u).toFixed(0)}px 0`,easing:'steps(1)'},{translate:'0 0'}],{duration:rnd(90,170)})}
  fx('g_slip',{v:hard?.3:.2,r:rnd(.8,1.25)})};
/* two fifths, in a fight: never one little thing alone. It runs through the whole display, or through his hand, or through two or three parts at once */
const wave=(S,H)=>{const own=S.filter(x=>OWN.has(x[0].n)),at=e=>e.getBoundingClientRect().left,go=(f,d)=>setTimeout(()=>{if(MT.sick()===2&&!off()&&!MT.clearEyes())f()},d),P=own.flatMap(([p,l])=>l.map(e=>[p,e])),r=Math.random();
  if(r<.3){const A=[...P.filter(x=>x[0].n!=='top').map(([p,e])=>[at(e),()=>flick(p,e,2)]),...H.map(e=>[at(e),()=>card(e,2)])].sort((a,b)=>a[0]-b[0]),b=Math.random()<.5;if(b)A.reverse();const d=rnd(34,62);A.forEach((x,i)=>go(x[1],i*d));const t=own.find(x=>x[0].n==='top');if(t&&Math.random()<.6)go(()=>flick(t[0],t[1][0],2),rnd(60,300))}
  else if(H.length&&r<.64){const n=Math.min(H.length,2+Math.floor(Math.random()*3)),i=Math.floor(Math.random()*(H.length-n+1));H.slice(i,i+n).forEach((e,k)=>go(()=>card(e,2),k*rnd(30,80)));const q=P.filter(x=>x[0].n!=='pile');if(q.length){const [p,e]=any(q);go(()=>flick(p,e,2),rnd(40,200))}}
  else{const Q=P.slice().sort(()=>Math.random()-.5),n=2+(Math.random()<.55);Q.slice(0,n).forEach(([p,e],i)=>go(()=>flick(p,e,2),i*rnd(20,110)))}};
let nextR=now()+6000;
/* the plan of the district shows what lies under it */
MT.hauntMap=(L,ms)=>{const bx=$('#map'),sh=$('#map .sh'),n=L>=3?'mpa':'mpw';if(!sh||!need(n))return false;let e=$('.mpz',sh);if(!e){e=document.createElement('z-l');e.className='mpz';sh.insertBefore(e,sh.firstChild)}if(e.zt>now())return false;const w=sh.clientWidth,h=w*1.5,y=clamp(bx.scrollTop+bx.clientHeight/2-h/2,0,Math.max(0,sh.clientHeight-h));e.style.top=y+'px';e.style.height=h+'px';e.style.backgroundImage=url(n);const top=L>=3?rnd(.5,.85):rnd(.22,.4);e.zt=now()+ms;e.animate([{opacity:0},{opacity:top*.7,offset:.15},{opacity:top*.2,offset:.28},{opacity:top,offset:.45},{opacity:top*.8,offset:.75},{opacity:0}],{duration:ms});return true};
/* panels: only the frame around the paper, never the paper. It hangs in front of the panel, without a middle */
const panel=(e,L,o)=>{const p=e.classList.contains('board')?PAN.board:PAN.sheet,pool=p[clamp(L,2,3)].filter(need);if(!pool.length||!e.parentNode||e.zl&&e.zl.isConnected)return false;const c=getComputedStyle(e),z=e.zl=document.createElement('z-l'),s=z.style;z.className='zl zl-pan';z.setAttribute('aria-hidden','true');s.left=e.offsetLeft+'px';s.top=e.offsetTop+'px';s.width=e.offsetWidth+'px';s.height=e.offsetHeight+'px';s.borderWidth=[c.borderTopWidth,c.borderRightWidth,c.borderBottomWidth,c.borderLeftWidth].join(' ');s.borderImageSource=url(o&&o.v||draw(pool));s.borderImageSlice=c.borderImageSlice.replace(/\s*fill/,'');s.borderImageWidth=c.borderImageWidth;s.borderImageOutset=c.borderImageOutset;e.after(z);const a=expose(z,(o&&o.ms)||rnd(380,640),L>=3?rnd(.6,.9):rnd(.3,.48),0,o&&o.n),q=setInterval(()=>{if(!e.isConnected||!(z.zt>now())){clearInterval(q);z.remove()}},50);return !!a};
/* ---------- letters that fall apart: only on signs, never on anything he has to read ---------- */
const UP='\u0300\u0301\u0302\u0303\u0306\u0307\u0308\u030a\u030b\u030c\u0310\u0311\u0315\u031b\u033d\u034a\u0350\u0357\u035b',DN='\u0316\u0317\u0318\u0319\u031c\u0323\u0324\u0325\u0329\u032d\u0330\u0332\u0333\u0339\u0347\u0348\u0353\u0356',BOX='▓▒░█▚▞▙▟╳┼╪#%&/\\|';
const rot=(s,k)=>[...s].map(c=>c===' '?c:Math.random()<k*.34?BOX[Math.floor(Math.random()*BOX.length)]:Math.random()<k&&/[A-Za-z0-9]/.test(c)?c+Array.from({length:1+Math.floor(Math.random()*4*k)},()=>any(Math.random()<.6?UP:DN)).join(''):c).join('');
MT.zalgo=(e,ms,k)=>{if(!e||e.zg)return;const L=[];const w=n=>{for(const c of n.childNodes)c.nodeType===3?c.nodeValue.trim()&&L.push([c,c.nodeValue]):w(c)};w(e);if(!L.length)return;e.zg=1;const o=e.style.overflow,t0=now(),step=()=>{if(now()-t0>ms||!e.isConnected){for(const [c,s] of L)c.nodeValue=s;e.zg=0;e.style.overflow=o;return}for(const [c,s] of L)c.nodeValue=Math.random()<.25?s:rot(s,k||.6);setTimeout(step,rnd(45,95))};e.style.overflow='visible';step()};
/* ---------- when ---------- */
const off=()=>MT.quietEyes(),reading=()=>!!$('#ins .op:not(:disabled),#ask .op:not(:disabled),#modal .op:not(:disabled)')||MT.clearEyes();
/* a wrong answer: for a moment the page belongs to the other one */
const ans=MT.A.ans;if(ans)MT.A.ans=function(ok,...a){if(!ok&&!off()&&MT.sick()>=2){const e=$('#ins .sheet,#modal .sheet,.sheet');if(e)panel(e,MT.sick(),{ms:520})}return ans.call(this,ok,...a)};
let was=0,wasD=false,next=now()+9000,hpWas=null,zal=0;const T=new WeakMap();
const calmAll=ms=>{for(const p of PARTS)for(const e of list(p))fade(e.zl,ms);for(const e of $$('#hand .card'))fade(e.zl,ms)};
/* his health crosses a line */
const change=(L,o)=>{fetchTo(Math.min(3,L+1));if(L<3)calmAll(900);if(L===2&&o<2){/* two fifths: the first time it gets through to his own display. It runs over every part once, and the picture slips */next=now()+rnd(1900,2800);const go=(k=0)=>{if(MT.sick()!==2||k>20)return;if(!PARTS[0][2].some(v=>ready(PARTS[0],v)))return setTimeout(go,150,k+1);let d=0;for(const [p,E] of live().filter(x=>OWN.has(x[0].n)))for(const e of E){setTimeout(()=>{if(MT.sick()===2)flick(p,e,2,{ms:rnd(760,1150),top:1,n:0,now:1})},d);d+=70}hand().forEach((e,i)=>setTimeout(()=>{if(MT.sick()===2)card(e,2,{ms:rnd(620,900),top:1,n:0,now:1})},140+i*60));if($('#bt')){fx('g_big',{v:.42,r:1.15});if(MT.post)MT.post({must:1,mute:1,L:2,ms:360})}};setTimeout(go,380)}
  if(L===3){/* ten points or less: it takes hold of everything, one after the other */let d=0;for(const [p,E] of live().filter(x=>OWN.has(x[0].n)))for(const e of E){setTimeout(()=>{if(MT.sick()===3)flick(p,e,3,{ms:rnd(700,1100),top:1,stay:rnd(.45,.75),now:1})},d);d+=90}hand().forEach((e,i)=>setTimeout(()=>{if(MT.sick()===3)card(e,3,{ms:rnd(500,900),top:1})},160+i*70));fx('g_big',{v:.5});if(MT.post)MT.post({must:1,ms:620})}};
/* he lost health: the blow goes through his eyes as well */
MT.struck=n=>{const L=MT.sick();if(off()||!(n>0)||L<2)return;if(dire()){const k=L>=3?1.5:1.1;for(const [p,E] of live())if(OWN.has(p.n))for(const e of E){rip(e,rnd(220,420),k);if(p.n!=='top')jolt(e,rnd(240,420),k)}}const r=MT.run,f=r?n/r.maxHp:0;fetchTo(L);for(const [p,E] of live()){if(!OWN.has(p.n)||p.n!=='bar'&&(L<3||Math.random()>.35+f))continue;for(const e of E)flick(p,e,L,{ms:260+900*Math.min(.4,f),stay:e.zl&&e.zl.zs||0,now:1})}if(L>=3)for(const e of hand())if(Math.random()<.35)card(e,3,{ms:rnd(240,420)})};
/* called whenever the numbers on the screen are brought up to date */
MT.feel=()=>{const r=MT.run;if(!r){hpWas=null;return}if(hpWas!=null&&r.hp<hpWas&&$('#bt .foe.me'))MT.struck(hpWas-r.hp);hpWas=r.hp};
/* signs whose letters may fall apart */
const SIGN=['.end small','#top .mid small','.foe .who small','.ttl.rib small','.mi small','.li .fx small'];
const sign=(ms,k)=>{const e=any(SIGN.flatMap(q=>$$(q)).filter(seen).concat([null]));if(e)MT.zalgo(e,ms,k)};
const tick=()=>{if(document.hidden)return;const L=MT.run?MT.sick():0,t=now();if(off()){if(was){was=0;calmAll(200)}return}if(L!==was){const o=was;was=L;change(L,o)}{const d=dire();if(d&&!wasD&&L===2&&!MT.clearEyes()&&$('#bt')){fetchTo(3);for(let i=0;i<3;i++)setTimeout(()=>{if(dire()&&!off())loose(i===1?3:2,reading())},250+i*rnd(260,420));nextR=t+2600}wasD=d}if(dire()&&!MT.clearEyes()){const rd=reading();if(nextR-t>9000)nextR=t+1500;if(t>nextR){nextR=t+(L>=3?rnd(520,1700):rnd(1100,2700))*(rd?1.9:1);fetchTo(L>=3?3:2);loose(L,rd)}}if(!MT.run||L<2||MT.clearEyes())return;const rd=reading();
  if(L===3){/* what stays: every part of his own sight, always in motion */
    for(const [p,E] of live()){if(!OWN.has(p.n))continue;for(const e of E){if(t<(T.get(e)||0))continue;T.set(e,t+rnd(420,1900));flick(p,e,3,{ms:rnd(300,820),stay:Math.random()<.1?0:rnd(.45,.92)})}}
    for(const e of hand()){if(t<(T.get(e)||0))continue;T.set(e,t+rnd(900,3400));card(e,3,{ms:rnd(320,760),stay:Math.random()<.4?rnd(.3,.6):0})}
    if(t>zal){zal=t+rnd(2200,5600);sign(rnd(220,520),.8)}}
  if(t<next)return;next=t+(L===2?rnd(1150,2900)*(rd?2:1):rnd(1600,4200));
  /* what only flashes by. While a question is open, the page itself stays clean */
  const S=live().filter(x=>!(L===3&&OWN.has(x[0].n))&&!(rd&&/^(btn|li|rib)$/.test(x[0].n))),H=hand();
  if(L===2&&!rd&&$('#bt'))wave(S,H);
  else if(S.length){let s=0;for(const [p] of S)s+=p.w;let q=Math.random()*s,j=0;for(;j<S.length-1&&(q-=S[j][0].w)>=0;j++);flick(S[j][0],any(S[j][1]),L);if(L===2&&!rd)for(const c of [.62,.3])if(Math.random()<c){const q=any(S.filter(x=>x!==S[j]).concat([S[0]]));setTimeout(()=>{if(MT.sick()===2)flick(q[0],any(q[1]),2)},rnd(50,280))}}
  if($('#map .sh')&&Math.random()<(L===3?.7:.35))MT.hauntMap(L,rnd(420,800));
  if(L===2&&Math.random()<.14)sign(rnd(140,300),.5);
  if(L===3||Math.random()<.7)fx('g_tick',{v:L===3?.3:.2,r:rnd(.85,1.2)})};
setInterval(tick,140);
/* a panel that opens while he is weak opens with the other face first */
const open=new MutationObserver(M=>{if(off())return;const L=MT.sick();if(L<2||Math.random()>[0,0,.3,.8][L])return;for(const m of M)for(const n of m.addedNodes){if(n.nodeType!==1)continue;const e=n.matches('.sheet,.board')?n:n.querySelector&&n.querySelector('.sheet,.board');if(e){setTimeout(()=>{if(e.isConnected)panel(e,L,{ms:460+160*(L-2)})},300);return}}});
const watch=()=>{for(const q of ['#ins','#modal','#room']){const e=$(q);if(e)open.observe(e,{childList:true})}};document.readyState==='loading'?addEventListener('DOMContentLoaded',watch):watch();
MT.infect={rip,jolt,loose,parts:PARTS,pan:PAN,flick,card,panel,live,fetchTo,hand,change,fade};
})(typeof window!=='undefined'?window:globalThis);
