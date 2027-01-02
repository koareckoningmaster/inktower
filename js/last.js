/* last.js: what becomes of the last administrator when almost nothing is left of him. Everyone he ever connected breaks out of his back:
   one body, wings of skin, two rings of phones that look at you. His old body kneels below like an empty shell.
   First a short film, cut to the song: eight seconds, painted picture by picture and broken apart here. Then the form itself. It never
   stands still: its own picture is torn over itself, the man he fights shows in it again and again, and for a blink the old man stands
   there as he was. Only what he looks like changes. The rules, his moves and his numbers stay the same. */
(function(R){
const MT=R.MT,A=MT.A,S0=MT.Stage.prototype,U0=MT.Unit.prototype,B0=MT.Battle.prototype,W=MT.words,X=W.x;
const clamp=(v,a,b)=>v<a?a:v>b?b:v,rnd=(a,b)=>a+Math.random()*(b-a),any=L=>L[Math.floor(Math.random()*L.length)],now=()=>performance.now(),sm=(a,b,v)=>{v=clamp((v-a)/(b-a),0,1);return v*v*(3-2*v)},lerp=(a,b,t)=>a+(b-a)*t,turn=c=>(c+rnd(3,17))%61;
const fx=(n,o)=>A.sfxI&&A.sfxI[n]&&A.fx(n,o);
const OLD='boss_mukwang',NEW='boss_last',url=n=>'img/u/'+n+'.webp',shot=n=>'img/ev/last_'+n+'.webp';
/* from here on he is the other one, and from here on his pictures are made ready */
const AT=.25,EARLY=.5;
/* the same form with the look of the hero, for every pose there is */
const HERO={[NEW]:['m1_','m2_','m3_','m4_','m5_'].map(p=>p+NEW),[NEW+'_windup']:['m1_','m2_'].map(p=>p+NEW+'_windup'),[NEW+'_attack']:['m1_','m2_'].map(p=>p+NEW+'_attack')};
const KEYS=['k1','k2','k3','k4','k5'],SHOTS=['c1','c2','c3','c4','c5'];
const L=MT.LAST={k:'하나가 된 우리',e:'We Became One',who:['g','모두가 한 몸이 되었다. 늙은 관리자는 이제 빈 껍데기다.','Everyone has become one body. The old administrator is now an empty shell.'],at:AT};
/* what he says. He has read in the head of the man before him that his brother called on the last night and nobody picked up */
const SAYS=[
 ['나는 너야.','I am you.'],
 ['왜 전화를 안 받았어?','Why didn’t you answer the phone?'],
 ['그게 마지막 전화였어.','That was the last call.'],
 /* from here on everybody speaks (sfx/amalgam.py). at: when each sign is said */
 ['이제 우리는 하나야.','Now we are one.',{fx:'last_say1',ms:2881,at:[0.11,0.37,0.83,1.04,1.25,1.82,2.06,2.29,2.63],beat:[0.0,0.06,0.11,0.37,0.73,0.79,0.83,1.04,1.25,1.6,1.66,2.79,2.88,2.96,3.03,3.08,3.13,3.18,3.21,3.26,3.51,3.75,4.1,4.58],cut:[[1.724,1.784]]}],
 ['너도 들어와.','Come in. You too.',{fx:'last_say2',ms:2848,at:[0.11,0.44,1.19,1.41,1.63,1.97],beat:[0.0,0.06,0.11,0.44,0.8,0.86,0.92,0.96,1.06,2.13,2.22,2.29,2.36,2.42,2.47,2.51,2.55,2.59,2.82,3.05,3.4,3.87],cut:[[1.096,1.156]]}],
 ['우리를 두고 가지 마!','Don’t leave us behind!',{fx:'last_say3',ms:2401,at:[0.11,0.29,0.49,0.94,1.15,1.71,1.95,2.21,2.55],beat:[0.0,0.06,0.11,0.29,0.49,0.84,0.9,0.94,1.15,1.5,1.56,2.71,2.8,2.88,2.95,3.0,3.05,3.1,3.15,3.4,3.67,4.02],cut:[[1.624,1.684]]}]];/*says*/
/* each of them once in a fight, and only while nothing has to be read or heard */
const tell=(B,i,o)=>{const d=B.said=B.said||{},Q=B.tq=B.tq||new Set();if(d[i]||!W.tell||MT.bt!==B||B.g.over)return Promise.resolve(0);const t=now(),open=()=>B.ins&&B.ins.lastElementChild&&B.ins.style.visibility!=='hidden',free=()=>(B.g.turn>0||i===3)&&![...Q].some(x=>x<i)&&!document.querySelector('.ban')&&!document.querySelector('#modal').lastElementChild&&!document.querySelector('#ask').lastElementChild&&!W.own&&!W.singing()&&!A.now&&!(MT.tall&&open())&&!(MT.stage&&(MT.stage.film||MT.stage.fail))&&!MT.cover&&!document.hidden;d[i]=1;Q.add(i);return new Promise(ok=>{const go=()=>{if(MT.bt!==B||B.g.over)return ok(0);if(!free()){if(now()-t>((o&&o.wait)||24000)){d[i]=0;Q.delete(i);return ok(0)}return setTimeout(go,180)}Q.delete(i);const q=SAYS[i][2]||{};W.tell(SAYS[i][0],SAYS[i][1],{ms:2200,way:'side',...q,...(o||{}),on:()=>{/* when the line is stuck, he is stuck in it as well, with the face of the other one */if(!q.beat||X.soft())return;for(const b of q.beat)setTimeout(()=>{const v=MT.bt===B&&[...B.vs.values()].find(v=>v.last&&!v.dead);if(v&&W.own&&W.own.k===SAYS[i][0]){wear(v.unit,rnd(40,90),{mute:1});v.unit.jt=Math.max(v.unit.jt||0,9*MT.u)}},b*1000)}}).then(ok)};go()})};L.tell=tell;
/* ---------- from far away ---------- */
/* the last form is so large that the camera has to stand far back: another painting of the same hall. Everybody of normal size becomes small in it,
   the old man as well when he shows for a blink */
const FAR='bg_boss_mukwang_far';
const wide=async B=>{if(B.far!=null)return;if(!MT.HASB||!MT.HASB.has(FAR)){B.far=0;return}B.far=1;await MT.setScene(FAR,3,0)};
/* the camera draws back: at first he stands there as large as he always did, then one sees what stands in front of him. The floor moves with his feet */
const pull=(B,ms)=>{const S=MT.stage,c=S.cam,k=B.fz,u=MT.u,near=MT.tall?S.W*.19:Math.max(S.W*.155,190*u),ax=(near-B.me.x/k)/(1-1/k),ay=B.ground,o={v:0,get k(){return this.v},set k(v){this.v=v;const z=Math.pow(1/k,1-v);c.z=z;c.x=(ax-S.W/2)*(1-1/z);c.y=(ay-S.H/2)*(1-1/z)}};o.k=0;return S.to(o,{k:1},ms,'io').then(()=>{c.x=c.y=0;c.z=1})};
/* ---------- pictures ---------- */
const mask=(S,n)=>{const k='mask:'+n;if(!MT.MASKS||!MT.MASKS[n]||S.tex[k])return;const T=S.tex[k]={};const im=new Image();im.onload=()=>{T.im=im;S.upload(T)};im.src='data:image/png;base64,'+MT.MASKS[n]};
const has=n=>!!(MT.UNITS||{})[n],there=(S,n)=>{const T=S.tex[url(n)];return !!(T&&T.t)},seen=(S,n)=>{const T=S.tex[shot(n)];return !!(T&&T.t)};
/* one after the other, long before they are needed, so the fight never stutters */
L.load=B=>{if(B.lastP)return B.lastP;const S=MT.stage;if(!S||!S.gl||!has(NEW))return B.lastP=Promise.resolve(0);S.keepU=[OLD,NEW];/* a phone has no room for all his old moves besides the film */if(S.low||Math.min(S.W,S.H)<520)S.celMax=60e6;const U=[NEW,...KEYS.map(k=>NEW+'_'+k),...HERO[NEW],NEW+'_k1h',NEW+'_windup',NEW+'_attack',NEW+'_hurt',...HERO[NEW+'_windup'],...HERO[NEW+'_attack']].filter(has);
  return B.lastP=(async()=>{try{await W.ready()}catch(e){}for(const n of U.slice(0,11)){if(MT.bt!==B)return 0;await S.load(url(n));mask(S,n)}if(MT.HASB&&MT.HASB.has(FAR)){if(MT.bt!==B)return 0;await S.load('img/bg/'+FAR+(MT.tall&&MT.HASB.has(FAR+'_tall')?'_tall':'')+'.webp')}for(const c of [...SHOTS,'c1h']){if(MT.bt!==B)return 0;if(MT.EVS&&!MT.EVS.has('last_'+c))continue;await S.load(shot(c))}try{for(const q of [...SAYS,...VOW]){const k=MT.lineKey&&MT.lineKey(q[0]);if(k&&A.ctx)A.clip(k)/* the voices lie ready */}}catch(e){}try{X.sheet(S,'침묵은');X.sheet(S,'끝');X.sheet(S,'끝났어');X.sheet(S,ALL);X.strip(S,ALLE,1)}catch(e){}B.lastOk=1;for(const n of U.slice(11)){if(MT.bt!==B)return 0;await S.load(url(n));mask(S,n)}return 1})()};
/* what only the film needed leaves the graphics card again */
const tidy=S=>{for(const k of KEYS)if(k!=='k1')S.free(url(NEW+'_'+k));for(const c of [...SHOTS,'c1h'])S.free(shot(c));for(const n of ['g1_','g2_','m2_','m3_','m4_'])S.free(url(n+OLD));for(const k in S.tex)if(/^img\/a\/(?:[gm]_)?boss_mukwang_(?!die)/.test(k)&&S.tex[k].t)S.free(k)};
/* ---------- the form ---------- */
/* which way its own picture is torn: 1 bands, 2 tape, 3 blocks, 5 smear, 6 running colors, 7 scanner, 9 slices */
const SELF=[1,1,9,3,5,2,6,7];
const size=()=>{const u=(MT.UNITS||{})[NEW]||[1,1];return u[1]/u[0]};
L.height=(W,u,tall,G,top,far)=>far?(tall?Math.min(W*1.06*size(),(G-top)*.97):Math.min(G*1.07,W*.5*size())):tall?Math.min(W*.84*size(),(G-top)*.8):Math.min(G-44*u,W*.5*size());
const possess=U0.possess;U0.possess=function(){possess.call(this);const H=this.gh;if(this.base!==NEW||!H)return;Object.assign(H,{last:1,twin:true,mir:null,mode:0,mt:0,nk:0,np:0,kt:.3,at:.5,nh:rnd(900,2200),no:rnd(4200,8000),set:null,m:1,k:.3,amp:.5,up:1,nb:rnd(2000,5000)});this.pm={cast:'windup'}};
/* the man he fights. ms: how long, twice: two of them, one after the other */
const wear=(U,ms,o)=>{const H=U.gh,L=HERO[U.name];if(!H||!H.last||H.off||!MT.glOn())return 0;const P=(L||[]).filter(n=>there(U.S,n));if(!P.length)return 0;let n=any(P);for(let i=0;i<6&&P.length>1&&n===H.nm;i++)n=any(P);H.nm=n;H.set=[n,n];H.mode=1;H.pn=U.name;H.mx=0;H.m=any([1,1,3,9,5]);H.c1=turn(H.c1);H.c2=turn(H.c2);H.kt=rnd(.9,1.03);H.am=rnd(.25,.7);H.mt=H.t+(ms||rnd(100,290));H.tw=o&&o.twice||0;if(!(o&&o.mute)&&Math.random()<.35)fx('g_slip',{v:.15,r:rnd(.7,1.1)});return 1};
/* the old man, as he was */
const was=(U,ms)=>{const H=U.gh;if(!H||!H.last||H.off||!H.man||!there(U.S,OLD)||!MT.glOn())return 0;H.set=['@','@'];H.mode=2;H.ho=0;H.he=0;H.nb=Math.max(H.nb,H.t+900);H.pn=U.name;H.mx=0;H.m=any([1,9,3]);H.c1=turn(H.c1);H.c2=turn(H.c2);H.kt=1.2;H.am=rnd(.3,.8);H.mt=H.t+(ms||rnd(120,270));if(U.S.blocks)U.shards(4);fx('g_slip',{v:.22,r:.6});return 1};
/* for a while nothing but faces of the hero, faster and faster */
U0.storm=function(ms){const H=this.gh;if(!H||!H.last||H.off||MT.glq()<1)return 0;H.stm=H.t+ms;wear(this,rnd(70,130),{mute:1});return ms};
const live=(U,dt)=>{const H=U.gh,ms=dt*1000,S=U.S,q=MT.glq(),g=q<1||S.calm?2.4:1;H.t+=ms;const t=H.t;
  /* its torn picture hangs behind a little, some kinds drop frames */
  const G=H.lg||(H.lg={x:U.x,y:U.y,ox:U.ox,oy:U.oy,sx:1,sy:1,rot:0,bend:0,wind:0}),jump=H.m===9||H.m===5;H.lt=(H.lt||0)+ms;if(!jump||H.lt>120){const f=jump?.9:Math.min(1,dt*15);H.lt=0;for(const k of ['x','y','ox','oy','sx','sy','rot','bend'])G[k]+=(U[k]-G[k])*f}G.wind=U.wind;H.lag=H.mode===2?{...G,rot:0,bend:0,sx:1,sy:1}:{...G};
  if(H.off||!q){H.k=0;H.ho=0;H.mode=0;return}if(H.film)return;
  if(t>H.n2){H.n2=t+rnd(90,520)*g;H.c2=turn(H.c2)}if(t>H.n3){H.n3=t+rnd(50,190)*g;H.c3=turn(H.c3)}
  if(H.mode){/* somebody else shows */
    H.k=H.kt;H.amp=H.am*(.55+.45*Math.random());if(H.pn!==U.name&&!(H.mode===1&&HERO[U.name])){H.mode=0}else if(H.pn!==U.name){wear(U,Math.max(40,H.mt-t),{mute:1})}
    if(H.mode&&t>H.mt){if(H.mode===1&&(H.stm>t||H.tw>0)){const tw=H.tw-1;wear(U,rnd(60,150),{mute:1});H.tw=tw}else{H.mode=0;H.set=null;H.m=any(SELF);H.kt=.75;H.at=1;H.np=t+rnd(50,120);H.nk=t+rnd(500,1500)}}return}
  /* and the rest of the time it is torn itself */
  if(t>H.n1){H.n1=t+rnd(160,900)*g;H.c1=turn(H.c1)}
  if(t>H.nk){H.nk=t+rnd(700,2400)*g;const m=H.m;for(let i=0;i<6&&H.m===m;i++)H.m=any(SELF);H.c1=turn(H.c1)}
  if(t>H.np){const r=Math.random();H.np=t+(r<.5?rnd(140,620):r<.82?rnd(90,360):rnd(60,210))*g;H.kt=r<.5?rnd(.14,.3):r<.82?rnd(.3,.55):rnd(.6,.95);H.at=(r<.5?rnd(.2,.5):r<.82?rnd(.4,.8):rnd(.7,1))*(g>1?.5:1)*(H.m===9?.55:1)}
  H.k+=(H.kt-H.k)*Math.min(1,dt*(H.m===6||H.m===5?7:26));H.amp=H.at;
  /* black patches with a red and a cyan line, never for long */
  if(H.he){if(t>H.he){H.he=0;H.ho=0;H.nb=t+rnd(3800,9500)*g}else if(t>H.hj){H.hj=t+rnd(60,200);H.hs=turn(H.hs)}}else if(t>H.nb){H.he=t+rnd(180,460);H.hj=0;H.ho=rnd(.34,.46)}
  if(U.dead)return;if(t>(H.ni||(H.ni=t+rnd(4000,8000)))){H.ni=t+rnd(6500,14000);if(!A.now&&!W.own)fx('last_idle',{v:rnd(.5,.9),p:.35})}const f=.55+.45*clamp((H.hp==null?AT:H.hp)/AT,0,1);
  if(t>H.nh){H.nh=t+rnd(1500,4300)*f*g;wear(U,0,{twice:Math.random()<.4?1:0})}
  else if(t>H.no){if(U.name!==NEW){H.no=t+500;return}/* never in the middle of a blow */H.no=t+rnd(6000,13500)*f*g;was(U)}};
const haunt=U0.haunt;U0.haunt=function(dt){return this.gh&&this.gh.last?live(this,dt):haunt.call(this,dt)};
/* the picture over the picture: its own, or somebody else's */
const faces=S0.faces;S0.faces=function(x){const H=x.gh;if(!H||!H.last)return faces.call(this,x);if(H.off||H.k<=.01)return null;let n=H.set?H.set[0]:x.name;const man=n==='@'&&H.man;if(man)n=man.n;else if(n==='@')return null;const T=this.tex[url(n)];if(!T||!T.t)return null;return [{n:1,T,M:this.tex['mask:'+n],m:man?man.dim():x.dim(n),dx:man?man.dx():0,rg:[0,0,1,1],gd:[1,1]}]};
for(const k of ['show','leave','seize'])if(U0[k]){const f=U0[k];U0[k]=function(){if(this.gh&&this.gh.last)return;return f.apply(this,arguments)}}
const mirror=U0.mirror;U0.mirror=function(ms,o){const H=this.gh;if(H&&H.last)return this.storm(ms||1200);const t=mirror.call(this,ms,o),B=MT.bt;if(t&&MT.box&&MT.box.meta&&!MT.box.meta.mir){MT.box.meta.mir=1;MT.save&&MT.save()}/* the first time it happens he says what it is */if(t&&B&&B.fin3&&!(o&&o.mute)&&!(B.said&&B.said[0])&&!this.dead)tell(B,0,{wait:600}).then(()=>0),setTimeout(()=>{if(W.own&&W.own.k===SAYS[0][0])H.tu=Math.max(H.tu,H.t+4200)},120);return t};
const reveal=U0.reveal;U0.reveal=function(ms,must){if(!this.gh||!this.gh.last)return reveal.call(this,ms,must);wear(this,rnd(160,320),{twice:1})};
/* when it strikes, he strikes himself */
const pose=U0.pose;U0.pose=function(p){const r=pose.call(this,p),H=this.gh;if(H&&H.last&&!this.dead&&!H.film&&(p==='attack'||p==='windup'||p==='cast')&&Math.random()<(p==='attack'?.85:.5)){const n=this.name;setTimeout(()=>{if(this.name===n&&!this.dead)wear(this,rnd(110,230),{twice:p==='attack'?1:0})},p==='attack'?rnd(20,70):rnd(90,220))}return r};
const hurt=U0.hurt;U0.hurt=function(face,k){hurt.call(this,face,k);const H=this.gh;if(!H||!H.last||H.off||H.film||this.dead||!MT.glOn()||H.t<(H.nq||0))return;H.nq=H.t+420;const r=Math.random();if(r<.14)was(this,rnd(90,150));else{H.mode=0;H.set=null;H.m=any([9,1,3,5]);H.k=H.kt=.85;H.at=1;H.np=H.t+rnd(120,220);if(r<.75)setTimeout(()=>{if(!this.dead)wear(this,rnd(90,210),{twice:r<.45?1:0})},rnd(310,420))}};
const release=U0.release;U0.release=function(){if(this.gh&&this.gh.last){this.gh.off=1;this.gh.k=0;this.gh.ho=0;return}return release.call(this)};
/* where its mouth is, for the moments when the picture jumps close */
L.mouth=U=>[U.x+U.ox-.277*U.h,U.y+U.oy-.455*U.h];
/* ---------- the film ---------- */
/* places in the chosen painting, 2048 wide. This point stands on the ground */
const AX=1040,AY=1950,body=()=>{const u=MT.UNITS[NEW];return u[1]/u[4]};
const ALL='침묵은 끝났어',ALLE='The silence is over.';
/* what is cut when, in seconds of the song. set: the stage, seen through a lens that frames the box b (bt on an upright screen) and goes from z0 to z1.
   pic: a close shot, seen around the point p. say: a syllable, alone in the dark. big: the word that stands behind him.
   The sound (last_film) is cut to the same times by hand: sfx/filmsound.py. Whoever moves a cut here moves it there too */
const CUT=[
 {t:20.05,k:'hit'},
 {t:20.36,k:'dark'},
 {t:20.52,k:'set',n:'k1',b:[420,1330,1700,2020],bt:[640,1380,1300,2010],z:[1,1.1],sh:4},
 {t:21.36,k:'set',n:'k1',b:[640,1420,1180,1745],bt:[700,1430,1020,1760],z:[1,1.07],alt:'k1h'},
 {t:21.85,k:'say',w:'침묵은',i:0},
 {t:21.99,k:'pic',n:'c1',p:[.42,.47],z:[1.06,1.24],alt:'c1h'},
 {t:22.42,k:'say',w:'침묵은',i:1},
 {t:22.53,k:'set',n:'k2',b:[540,920,1790,2020],bt:[740,900,1640,2040],z:[1,1.05],swell:1},
 {t:22.8,k:'say',w:'침묵은',i:2},
 {t:22.9,k:'set',n:'k2',b:[960,1000,1660,1440],bt:[1060,980,1560,1640],z:[1,1.13],swell:1,sh:5},
 {t:23.3,k:'pic',n:'c2',p:[.5,.46],z:[1.02,1.16]},
 {t:23.72,k:'set',n:'k3',b:[330,580,1720,2030],bt:[560,520,1500,2080],z:[1.3,1.1],big:1,slam:1,sh:26},
 {t:24.55,k:'pic',n:'c3',p:[.43,.48],z:[1.05,1.22]},
 {t:25,k:'set',n:'k4',b:[140,620,2100,2040],bt:[470,560,1660,2080],z:[1.24,1.1],big:1,sh:14},
 {t:25.6,k:'pic',n:'c5',p:[.5,.47],z:[1.3,1],roll:1},
 {t:25.95,k:'set',n:'k5',b:[60,-20,2040,1480],bt:[330,-30,1560,2070],z:[1.1,1],big:1,wear:NEW+'_windup',sh:16},
 {t:26.35,k:'say',w:'끝났어',i:1,hot:1},
 {t:26.46,k:'pic',n:'c4',p:[.49,.53],z:[1.02,2.5],scream:1,sh:12},
 {t:27.15,k:'storm',b:[-20,-30,2100,2040],bt:[150,0,1960,2070],z:[1.05,1.3]},
 {t:27.62,k:'card'},
 {t:28.02,k:'end'}];
const T0=CUT[0].t,T1=CUT[CUT.length-1].t;
class Film{
  constructor(B,v,M){W.key='machine';Object.assign(this,{B,v,M,O:v.unit,S:MT.stage,t0:now(),t:T0,n:now(),i:-1,at0:now(),nx:0,soft:X.soft(),still:MT.glq()===0,L:{slam:0},done:null});this.p=new Promise(r=>this.done=r);const S=this.S;this.keep={dim:S.bg.dim,hv:B.hero.vis,air:S.air};this.tm=setTimeout(()=>{if(W.T==null)this.close()},14000)}
  /* the clock of the song, or its own where there is no song */
  time(){const n=now();if(W.T!=null){this.t=W.T;this.n=n;return this.t}let t=this.t+(n-this.n)/1000;this.n=n;const c=X.clock();if(c&&c.n==='machine'){const d=c.t-t;if(Math.abs(d)<.6)t+=d*.14}return this.t=t}
  skip(){if(this.end)return;A.jump('machine',T1-.02);if(this.snd)try{this.snd.stop()}catch(e){}this.close()}
  close(){if(this.end)return;this.end=1;clearTimeout(this.tm);const S=this.S;S.film=null;S.cam.x=S.cam.y=0;S.cam.z=1;S.bg.dim=this.keep.dim;this.B.hero.vis=this.keep.hv;this.done(1)}
  enter(s){const S=this.S,f=this;f.s=s;f.sd=rnd(1,90);f.nx=0;f.hv=null;f.j=-1;if(s.sh&&!f.soft)S.shake(s.sh);const M=f.M,H=M.gh;
    if(s.k==='card')wide(f.B);/* behind the black picture the hall changes */X.pageAs(true,s.k==='hit'&&!f.soft);S.bg.dim=s.k==='hit'?f.keep.dim:.5;f.B.hero.vis=s.k==='hit';f.O.vis=s.k==='hit';M.vis=s.k==='set'||s.k==='storm';if(s.n&&s.k==='set')f.put(NEW+'_'+s.n);H.film=1;H.set=null;H.ho=0;H.m=any([1,1,3]);H.c1=rnd(1,60);H.c2=rnd(1,60);H.c3=rnd(1,60);
    if(s.slam&&!f.soft){const x=M.x+(1250-AX)*M.h/body(),y=M.y-.33*M.h,u=MT.u,z=S.cam.z||1;S.bits('shard',x,y,22,{v:760,w:M.h*.3,h:M.h*.3,s:8*u,sp:6.28});S.bits('wisp',x,y,8,{v:260,w:M.h*.4,h:M.h*.3,sp:6.28,s:26*u,al:.5});S.blocks&&S.blocks(x,y,26,{w:M.h*.7,h:M.h*.7,s:1.2})}}
  put(n){const M=this.M;if(M.name===n)return;if(!there(this.S,n))return;M.name=n;M.tex=url(n);M.xf=null}
  lens(b,z){const S=this.S,M=this.M,s=M.h/body(),c=S.cam;c.x=M.x+((b[0]+b[2])/2-AX)*s-S.W/2;c.y=M.y-(AY-(b[1]+b[3])/2)*s-S.H/2;c.z=Math.min(S.W/((b[2]-b[0])*s),S.H/((b[3]-b[1])*s))*z}
  /* a word behind him, as high as the picture. It swells with the voice */
  behind(S){const f=this,s=f.s;if(!s||!s.big)return;const t=f.t,sh=X.sheet(S,'끝'),v=X.vol(t),a=t-23.72,g=sm(0,2.63,a),sz=Math.min(S.W*1.02,S.H*.94)*(1+.34*g)*(1+.03*v),u=X.begin(S,[0,0],1),x=S.W/2,y=S.H*.48,tear=f.soft?0:.035+.13*g*(.4+.6*v)+Math.exp(-(t-s.t)*17)*.7;
    if(!f.soft)for(let q=0;q<2;q++)X.glyph(S,u,sh,0,{x:x+(q?1:-1)*sz*(.03+.09*v*g),y,s:sz,t,sd:3+q*5,op:.34,lit:.3,tr:Math.min(1,tear+.25),gl:0,dk:0,hot:q?0:1});
    X.glyph(S,u,sh,0,{x,y,s:sz,t,sd:1,op:.96,lit:.26+.34*v+.5*Math.exp(-(t-23.72)*6),tr:Math.min(1,tear),sm:f.soft?0:.04+.12*g,hot:.92,gl:1.25,dk:.3})}
  say(S,w,i,a,hot){const sh=X.sheet(S,w),sz=Math.min(S.W*.84,S.H*.84),u=X.begin(S,[0,0],1),t=this.t,e=this.soft?0:Math.exp(-a*16),k={x:S.W/2,y:S.H*.49,t,op:1,hot:hot?.8:0};if(!this.soft)for(let q=-1;q<2;q+=2)X.glyph(S,u,sh,i,{...k,x:k.x+q*sz*(.04+.4*e),s:sz,sd:i+q+5,op:.35,lit:.3,tr:Math.min(1,e+.3),gl:0,dk:0,hot:q>0?1:0});X.glyph(S,u,sh,i,{...k,s:sz*(1+.3*e),sd:i*3+1,lit:.75+.4*X.vol(t),tr:Math.min(1,e*.9+.04),sm:e*.4,gl:1.1,dk:.6})}
  black(S){const gl=S.gl;gl.bindFramebuffer(gl.FRAMEBUFFER,null);gl.viewport(0,0,S.cv.width,S.cv.height);gl.clearColor(.012,.010,.016,1);gl.clear(gl.COLOR_BUFFER_BIT)}
  cover(T,p){const a=T.w/T.h,b=this.S.W/this.S.H,w=Math.min(1,b/a),h=Math.min(1,a/b),x=clamp(p[0]-w/2,0,1-w),y=clamp(p[1]-h/2,0,1-h);return [w,-h,x,y+h]}
  draw(S,scene){const f=this,t=f.time();let i=CUT.length-1;while(i>0&&t<CUT[i].t)i--;const s=CUT[i];if(s.k==='end'||f.end){f.black(S);if(!f.end)f.close();return}
    if(i!==f.i){f.i=i;f.enter(s)}const a=Math.max(0,t-s.t),len=CUT[i+1].t-s.t,e=clamp(a/len,0,1),v=X.vol(t),H=f.M.gh,q=now();
    /* how broken the whole picture is: it tears in, holds, and now and then it slips */
    if(q>f.nx){f.nx=q+rnd(60,190);f.sl=Math.random()<.22?rnd(.2,.5):0;f.sq=rnd(1,90)}
    let k=f.soft?0:Math.min(1,Math.exp(-a*(len<.45?30:19))*.95+.03+.04*v+(f.sl||0)*.5),dk=f.still?1-sm(0,.1,a)*(1-sm(len-.1,len,a)):s.k==='pic'?-.08:-.2,bit=0,roll=0;
    if(s.k==='dark')return f.black(S);
    if(s.k==='say'){f.black(S);f.say(S,s.w,s.i,a,s.hot);return}
    if(s.k==='card'){f.black(S);const Y=X.spread(ALL,S.W/2,S.H*.46,S.W*.86,S.H*.52,S.W<S.H?2:1),sh=X.sheet(S,ALL),u=X.begin(S,[0,0],1),z=f.soft?0:Math.exp(-a*18);Y.P.forEach((p,j)=>X.glyph(S,u,sh,j,{x:p.x+(f.soft?0:(Math.random()-.5)*p.s*.012),y:p.y,s:p.s*(1+.25*z),t,sd:j*3+1,op:1,lit:.9,tr:Math.min(1,z+.03),sm:z*.4,gl:1,dk:.5}));const en=X.strip(S,ALLE,1),es=clamp(Y.s*.26,18,Math.min(70,S.W*.86/en.ar));X.glyph(S,u,en,0,{x:S.W/2,y:Y.b+es*1.05,s:es,t,op:1,tr:z*.5,lit:1,flat:1,gl:.5,dk:.8,px:1.2,sd:4});return}
    if(s.k==='pic'){let n=s.n;/* and for a blink it is he himself who kneels there */if(s.alt&&seen(S,s.alt)&&!f.still){const on=(a>len*.3&&a<len*.3+.085)||(a>len*.62&&a<len*.62+.13);if(on)n=s.alt;if(on!==f.on){f.on=on;f.sd=rnd(1,90);f.sq=rnd(1,90);}if(on)k=Math.max(k,.3)}
      const T=S.tex[shot(n)];if(!T||!T.t)return f.black(S);T.at=q;let z=lerp(s.z[0],s.z[1],s.scream?Math.pow(e,2.2):e);if(s.scream&&!f.soft){k=Math.max(k,.06+.34*e*e);z*=1+.012*Math.sin(t*140)*v}if(s.roll&&!f.soft&&a<.07)roll=(a*9)%1;
      const C=f.cover(T,s.p);/* the lens goes towards the point, wherever the edge of the screen cuts the picture */X.broken(S,T.t,{s:f.sq,k,dk,roll,zm:z,at:[clamp((s.p[0]-C[2])/C[0],0,1),clamp(1-(s.p[1]-(C[3]+C[1]))/-C[1],0,1)],bit,cov:C});return}
    /* the stage. hit: the last thing you see of the fight */
    if(s.k==='hit'){k=f.soft?0:.35+.5*e;dk=Math.max(dk,f.soft?sm(.1,.3,a):sm(.2,.31,a));const G=f.O.gh;if(G&&!f.soft){const all=(G.all||[]).filter(n=>there(S,n)),j=Math.floor(a/.072);if(all.length&&j!==f.j){f.j=j;G.set=[all[j%all.length],all[j%all.length]];G.mx=0;G.m=any([1,3,9]);G.c1=rnd(1,60);G.c2=rnd(1,60)}G.film=1;G.k=j%3===2?0:.97;G.amp=.9;G.lv=0}roll=f.soft?0:(a*2.4)%1;S.cam.x=S.cam.y=0;S.cam.z=1+.16*e}
    else{const b=S.W<S.H*.8&&s.bt||s.b;f.lens(b,lerp(s.z[0],s.z[1],s.slam?1-Math.pow(1-e,3):e));const M=f.M;
      if(!f.soft){const w=4/S.cam.z;S.cam.x+=Math.sin(t*5.1)*w+Math.sin(t*11.7)*w*.4;S.cam.y+=Math.cos(t*4.3)*w}
      /* his back swells in time with the voice */
      if(s.swell){const p=f.soft?0:.5+.5*Math.sin(t*31);M.sy=1+.02*e+.014*p*v;M.sx=1+.03*e+.02*p*v}else M.sx=M.sy=1;
      H.k=f.still?0:f.soft?.1:Math.min(1,.10+.15*v+Math.exp(-a*(len<.45?34:20))*.7);H.amp=f.soft?.15:Math.min(1,.16+.22*v+Math.exp(-a*(len<.45?34:20)));H.set=null;if(t>(f.hc||0)||t<(f.hc||0)-1){f.hc=t+rnd(.05,.16);H.c1=turn(H.c1);H.c2=turn(H.c2);H.c3=turn(H.c3);if(Math.random()<.3)H.m=any([1,1,3])}
      if(s.k==='storm'){const j=f.still?0:Math.floor(a/.094),P=HERO[NEW].filter(n=>there(S,n));if(P.length&&j!==f.j){f.j=j;f.put(P[(j+2)%P.length]);f.sd=f.sq=rnd(1,90);}H.k=.22;H.amp=.4;H.m=1;k=f.soft?0:a%.094<.026?.55:.09;const c=S.cam;c.z*=[1,1.5,1.08,1.9,1.2][j%5];if(j%5===1||j%5===3){const m=M.h/body();c.x=M.x+(700-AX)*m-S.W/2;c.y=M.y-(AY-900)*m-S.H/2}}
      else if(s.wear&&!f.soft){const P=(HERO[s.wear]||[]).filter(n=>there(S,n)),on=a>len*.34&&a<len*.34+.10?0:a>len*.72&&a<len*.72+.11?1:-1;if(P.length&&on>=0){f.put(P[on%P.length]);if(f.on!==on){f.on=on;f.sq=rnd(1,90);}k=Math.max(k,.22)}else{f.on=-1;f.put(NEW+'_'+s.n)}}
      /* for a blink it is himself who kneels there */else if(s.alt&&!f.still){const on=a>len*.42&&a<len*.42+.15&&there(S,NEW+'_'+s.alt);f.put(NEW+'_'+(on?s.alt:s.n));if(on!==f.on){f.on=on;f.sq=rnd(1,90);}if(on)k=Math.max(k,.12)}}
    if(S.low){S.gl.bindFramebuffer(S.gl.FRAMEBUFFER,null);S.gl.viewport(0,0,S.cv.width,S.cv.height);scene();return}
    const K=X.target(S),gl=S.gl;gl.bindFramebuffer(gl.FRAMEBUFFER,K.f);scene();gl.bindFramebuffer(gl.FRAMEBUFFER,null);X.broken(S,K.t,{s:f.sq,k,dk,roll,bit,zm:1})}
}
/* ---------- from one to the other ---------- */
const change=(B,v,M)=>{const O=v.unit;v.old=O;v.unit=M;v.last=1;O.vis=false;if(O.gh){O.gh.film=1;O.gh.off=1;O.gh.k=0;O.gh.set=null}if(B.far)O.h*=B.fz;/* he shows as small as everybody else */M.vis=true;M.al=1;M.sx=M.sy=1;M.ox=M.oy=0;M.name=NEW;M.tex=url(NEW);M.xf=null;M.live=1;const H=M.gh;H.film=0;H.set=null;H.mode=0;H.man={n:OLD,dim:()=>O.dim(OLD),dx:()=>0};
  const w=v.dom.querySelector('.who');if(w)w.innerHTML=`${MT.esc(L.k)}<small>${MT.esc(L.e)}</small>`;v.dom.classList.add('gh','lst');const mt=MT.box&&MT.box.meta;if(mt&&!mt.last){mt.last=1;MT.save&&MT.save()}v.ik=null;B.layout(1);M.preload()};
/* the last blow has landed: now it happens. Done when he can go on playing */
L.go=async B=>{const v=B.due;B.due=null;const S=MT.stage;if(!v||v.dead||v.last||!S||!has(NEW))return;const u=MT.u;A.hush&&A.hush();
  const ok=S.gl&&!S.lost?await Promise.race([L.load(B).then(()=>1),new Promise(r=>{const n=now(),c=()=>B.lastOk?r(1):now()-n>3500?r(0):setTimeout(c,60);c()})]):0;if(v.dead||MT.bt!==B)return;
  const O=v.unit,M=S.unit({name:NEW,x:v.x,y:v.y,z:10,h:O.h,vis:false});M.h=L.height(MT.W,u,MT.tall,B.ground,S.topY);M.gh&&(M.gh.film=1);
  if(ok&&S.gl&&!S.lost&&there(S,NEW)){
    /* his last moment: he shudders, and the song dies under him */
    if(!X.soft())A.brk({k:'stop',dur:.42,rest:4});const pre=[fx('x_loss',{v:.5}),fx('v_mukwang',{r:.7,v:.9})];O.jt=22*u;S.shake(14);S.stop(150);if(O.mirror)O.mirror(900,{mute:1});await S.wait(430);if(v.dead||MT.bt!==B){S.units=S.units.filter(x=>x!==M);return}
    M.x=O.x;M.y=v.y;const f=new Film(B,v,M);const song=await Promise.race([A.jump('machine',T0),new Promise(r=>setTimeout(()=>r(0),500))]);if(A.gx)A.gx.port.postMessage({k:'clear'});MT.back();for(const s of pre)try{s&&s.stop()}catch(e){}f.snd=A.fx('last_film',{v:.85,j:0});/* the choir stands in front of everything now */A.soft(1.9,.06);f.n=f.t0=now();f.t=T0;f.song=song;S.film=f;S.px=null;await f.p;}
  /* it lands */
  X.pageAs(true,false);await wide(B);B.layout(1);change(B,v,M);S.bg.dim=B.dim0||0;const H=B.hero;H.vis=true;MT.back();if(A.gx)A.gx.port.postMessage({k:'clear'});
  const soft=X.soft(),x=M.x,y=M.y,z=M.h;M.sy=soft?1:.84;M.sx=soft?1:1.1;S.to(M,{sy:1,sx:1},620,'back');S.cam.x=S.cam.y=0;const far=B.far&&!soft,P=far?pull(B,2600):null;if(!soft){if(!far){S.cam.z=1.13;S.to(S.cam,{z:1},900,'out3')}S.shake(30);S.stop(70);MT.post&&MT.post({must:1,mute:1,L:3,n:['loss','slice'],ms:420})}
  fx('last_land',{v:1,j:0});A.soft(1.35,.4);setTimeout(()=>A.soft(1),3200);S.light(x,y-z*.5,520*u,[1,.5,.5],.5,420);S.strip('fx_quake',x,y-z*.1,z*1.5,{ms:900,op:.95,under:1,add:.35,tint:[.9,.8,.85]});S.bits('stone',x,y-10*u,16,{v:620,a:-Math.PI/2,sp:2.2,w:z*.7,s:13*u});S.bits('wisp',x,y-14*u,12,{v:300,w:z*.9,a:-Math.PI/2,sp:2.8,s:34*u,al:.45});if(S.blocks)S.blocks(x,y-z*.5,40,{w:z*.9,h:z*.9,s:1.5*u+.4});
  /* and he is pushed back by it */
  H.ox=-60*B.hu();H.wind=-2.4;if(H.has('guard'))H.pose('guard');S.to(H,{ox:0},900,'out3');setTimeout(()=>{if(!H.dead&&H.name.endsWith('_guard'))H.pose('')},far?2300:1100);
  if(M.storm)M.storm(520);if(far){/* the ground shakes as long as he rises, and dust blows past the man */fx('last_wide',{v:1,j:0});for(let i=0;i<9;i++)setTimeout(()=>{if(MT.bt!==B)return;S.shake(15-i*1.4);S.bits('wisp',H.x+rnd(40,260)*u,y-rnd(0,90)*u,3,{v:420,a:Math.PI,sp:.5,w:120*u,s:15*u+2,al:.3});if(i%2)S.bits('stone',H.x+rnd(60,300)*u,y-6*u,3,{v:300,a:-2.2,sp:.9,w:120*u,s:5*u+1})},i*210);setTimeout(()=>{if(!M.dead&&M.storm)M.storm(360)},1500);await P}else await S.wait(260);X.pageAs(false);B.sync();B.banner(L.k,L.e,1750,far?'foe low':'foe');tidy(S);await S.wait(1500);
  tell(B,3);await S.wait(260)};
/* ---------- and how it ends ---------- */
/* what the man who won answers. It is the answer to the call that nobody picked up. A tap goes on */
const VOW=[['미안해… 받았어야 했는데.','I’m sorry… I should have answered.',{fx:'last_vow1',ms:550,at:[.76,.93,1.12,1.32,2.27,2.42,2.50,2.66,2.82,3.02,3.21,3.4]}],
 ['잊지 않을게.','I won’t forget.',{fx:'last_vow2',ms:2700,at:[.10,.40,1.28,1.48,1.72,1.95]}]];/*vow*/
const answer=async i=>{if(!W.tell)return 0;const t=now(),on=e=>{if(now()-t<700||!W.own||e.type==='keydown'&&e.repeat)return;W.own.end=0;A.hush&&A.hush()};for(const k of ['pointerdown','keydown'])R.addEventListener(k,on,{passive:true});const r=await Promise.race([W.tell(VOW[i][0],VOW[i][1],{way:'film',plain:1,...VOW[i][2]}),new Promise(r=>setTimeout(r,9500))]);for(const k of ['pointerdown','keydown'])R.removeEventListener(k,on);return r};
/* everybody lets go of him at once. What is left is an old man on his knees, and for a blink it is you */
L.fall=async(B,v)=>{const S=MT.stage,M=v.unit,H=M.gh,u=MT.u,soft=X.soft(),m=M.h/body();B.sync();B.back();B.closeIns&&B.closeIns();A.hush&&A.hush();if(W.own)W.own.end=0;S.stop(120);MT.halt&&MT.halt();fx('last_fall',{v:1,j:0});S.shake(22);M.jt=26*u;M.pose('hurt');
  if(!soft&&MT.glOn()){H.film=1;const P=HERO[NEW].filter(n=>there(S,n));for(let i=0;i<9;i++){const n=i%4===3?'@':P.length?P[i%P.length]:null;M.name=NEW;M.tex=url(NEW);H.set=n?[n,n]:null;H.k=n==='@'?1.2:.97;H.amp=.5+.3*Math.random();H.m=any([1,3,5]);H.c1=rnd(1,60);H.c2=rnd(1,60);H.c3=rnd(1,60);H.lag=null;S.shake(5);if(S.blocks)S.blocks(M.x+rnd(-.3,.3)*M.h,M.y-M.h*rnd(.2,.8),9,{w:M.h*.5,h:M.h*.4,s:1.4*u+.4});await S.wait(i<5?92:70)}}
  /* it goes. The page goes with it: only the two of them are left */
  X.pageAs(true,false);const kn=has(NEW+'_k1')?NEW+'_k1':null;S.bits('wisp',M.x,M.y-M.h*.5,18,{v:360,w:M.h*.8,h:M.h*.7,sp:6.28,s:40*u,al:.4});if(S.blocks)S.blocks(M.x,M.y-M.h*.5,90,{w:M.h,h:M.h*.9,s:1.7*u+.5});S.paper(M.x,M.y-M.h*.6,26,{v:430,w:M.h*.8,h:M.h*.6,s:12*u});MT.post&&!soft&&MT.post({must:1,mute:1,L:3,n:['loss','slice'],ms:360});
  if(kn){await S.load(url(kn));const g=S.unit({name:NEW,x:M.x,y:M.y,z:9,h:M.h});g.gh.film=1;g.gh.set=null;/* the body tears away upwards */M.name=kn;M.tex=url(kn);M.xf=null;M.sx=M.sy=1;H.k=0;H.set=null;g.gh.m=6;g.gh.k=.6;g.gh.amp=1;S.to(g,{diss:1},760,'lin').then(()=>{g.vis=false;S.units=S.units.filter(x=>x!==g)});M.jt=0;M.halo=.3;
    /* and we come closer */
    const tall=S.W<S.H*.8,z=(tall?2.5:2.7)*(B.far?L.height(MT.W,u,MT.tall,B.ground,S.topY)/M.h:1),cx=M.x-(tall?90:430)*m,cy=M.y-(tall?420:300)*m;S.to(S.cam,{z,x:clamp(cx-S.W/2,-S.W*(.5-.5/z),S.W*(.5-.5/z)),y:clamp(cy-S.H/2,-S.H*(.5-.5/z),S.H*(.5-.5/z))},1900,'io');S.to(S.bg,{dim:.3},1500);await S.wait(1900);
    /* who kneels there. He sees himself, and now he has an answer */
    const me=NEW+'_k1h',put=(n,q)=>{M.name=n;M.tex=url(n);if(q){fx('g_slip',{v:.34,r:.8});if(S.blocks)S.blocks(M.x-90*m,M.y-210*m,7,{w:M.h*.22,h:M.h*.16,s:.7*u+.2})}};
    if(has(me)&&MT.glOn()){await S.load(url(me));for(const [n,ms] of [[me,90],[kn,70],[me,110]]){put(n,n===me);await S.wait(ms)}}
    /* first he looks at himself, and then at the old man again */
    await answer(0);if(M.name===me)for(const [n,ms] of [[kn,70],[me,90],[kn,60],[me,50],[kn,320]]){put(n,n===me);await S.wait(ms)}else await S.wait(260);await answer(1)}
  else{await answer(0);await answer(1)}
  H.off=1;H.k=0;v.kn=1};
/* the old man turns to ash, without a sound of the fight. He is no enemy any more */
const ash=async(B,v,d)=>{const S=MT.stage,M=v.unit,u=MT.u,m=M.h/body();v.dead=1;B.sync();if(B.tg===v)B.aimAt(null);if(v.bub){v.bub.remove();v.bub=null}v.dom.remove();M.dead=1;M.live=0;fx('last_ash',{v:.9});for(let i=0;i<14;i++)S.wait(i*90).then(()=>{const y=M.y-(430-i*26)*m;S.bits('fleck',M.x-40*m,y,5,{v:90,a:-Math.PI/2,sp:1.8,w:420*m,h:40*m,s:7*u+1,c:[.2,.18,.22]});S.bits('wisp',M.x-40*m,y,1,{v:70,w:300*m,s:20*u,al:.25});if(i%3===0)S.glow(M.x-40*m,y,2,{w:300*m,v:120,c:[.62,.55,1],s:5*u+1})});S.to(M,{halo:0},900);await S.to(M,{diss:1},1500,'lin');M.vis=false;/* and he stands alone in the great hall */S.to(S.cam,{x:0,y:0,z:1},B.far?2600:900,'io');S.to(S.bg,{dim:B.dim0||0},B.far?2400:900);B.vs.delete(d.t);/* the page stays away until the fight is cleared up */setTimeout(()=>{if(MT.bt===B||!MT.bt)X.pageAs(false)},9000);await S.wait(B.far?2200:700)};
/* ---------- the fight ---------- */
const SAFE=new Set(['toDiscard','gone','again','turn','ready','enemyAct','idle','discardHand','draw']);
const ev=B0.fx;B0.fx=function(n,d){if(this.due&&SAFE.has(n)){const go=L.go(this).catch(e=>{console.error('last',e);const S=MT.stage;if(S.film)S.film.close();X.pageAs(false)});return go.then(()=>ev.call(this,n,d))}return ev.call(this,n,d)};
const hit=B0.on_hit;B0.on_hit=async function(d){await hit.call(this,d);if(!this.fin3||this.g.over)return;const v=this.vw(d.t);if(!v||v.dead||!v.e.def.final)return;const k=v.e.hp/v.e.maxHp;if(v.last){if(k>0&&k<=.11&&!(this.said&&this.said[5]))tell(this,5,{wait:9000});return}if(k<=AT&&v.e.hp>0&&has(NEW))this.due=v};
const sync=B0.sync;B0.sync=function(){sync.call(this);if(this.fin3&&!this.lastP&&this.g&&this.g.E){const e=this.g.E.find(e=>e.def.final);if(e&&e.hp>0&&e.hp/e.maxHp<=EARLY)L.load(this)}};
const die=B0.on_die;B0.on_die=async function(d){const v=this.vw(d.t);this.due=null;if(v&&v.last&&!v.dead&&!v.gone1){v.gone1=1;await L.fall(this,v);if(v.kn)return ash(this,v,d)}return die.call(this,d)};
/* what he says, he says with the face of the man he fights: first what he is, as soon as it is quiet in the second turn, and after every gate what he found in there */
const face=(B,i)=>{tell(B,i,{wait:30000});const c=setInterval(()=>{if(W.own&&W.own.k===SAYS[i][0]){clearInterval(c);const v=[...B.vs.values()].find(v=>v.e.def.final);if(v&&!v.dead&&!v.last)v.unit.mirror(4300)}else if(MT.bt!==B||!B.said[i])clearInterval(c)},80);setTimeout(()=>clearInterval(c),40000)};
const onTurn=B0.on_turn;B0.on_turn=async function(d){const r=await onTurn.call(this,d);if(this.fin3&&d.me&&d.n===2&&!(this.said&&this.said[0]))setTimeout(()=>{if(MT.bt===this&&!this.g.over&&!(this.said&&this.said[0]))face(this,0)},600);if(this.fin3&&d.me){const v=[...this.vs.values()].find(v=>v.last&&!v.dead);const past=()=>this.said&&(this.said[4]||this.said[5])/* whoever has begged no longer invites */;if(v&&!past())setTimeout(()=>{if(MT.bt===this&&!this.g.over&&!past())tell(this,4,{wait:9000})},500)}return r};
const exam=B0.exam;B0.exam=async function(q,e){const r=await exam.call(this,q,e);if(this.fin3&&!this.g.over)setTimeout(()=>face(this,Math.min(2,e.gi||1)),500);return r};
const stopAll=B0.stopAll;B0.stopAll=function(){const S=MT.stage;if(this.fin3&&S){if(S.film)S.film.close();S.keepU=null;S.celMax=0;S.bg.lock=0;X.pageAs(false)}return stopAll.call(this)};
})(typeof window!=='undefined'?window:globalThis);
