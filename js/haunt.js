/* haunt.js: what the chip in his head does to his eyes. People stand there, and over some of them it lays the machine that wants him.
   How much of it he sees depends on his health: 0 healthy: only now and then, only on enemies. 1 below two thirds: more on enemies, seldom a
   break in the picture behind them. 2 below two fifths: both more often. 3 ten points or less: chaos.
   Nothing here changes the game. It leaves words alone, and the glitch switch in the settings turns it off. */
(function(R){
const MT=R.MT,A=MT.A,S0=MT.Stage.prototype,U0=MT.Unit.prototype;
const rnd=(a,b)=>a+Math.random()*(b-a),clamp=(v,a,b)=>v<a?a:v>b?b:v,now=()=>performance.now(),any=L=>L[Math.floor(Math.random()*L.length)];
/* how each act breaks: 1 a stuck record, 2 chewed tape, 3 data that runs out; and the color of the torn edge (red, green; blue is always full) */
const EDGE={1:[.12,.86],2:[1,.42],3:[.7,.3]};
const act=()=>(MT.run&&MT.run.act)||1;
const fx=(n,o)=>A.sfxI&&A.sfxI[n]&&A.fx(n,o);
MT.quietEyes=()=>!MT.glOn();
MT.sick=()=>{if(MT.sickAs!=null)return MT.sickAs;const r=MT.run;if(!r)return 0;/* the tower is dark: nothing haunts him after he has won */if(r.at&&(r.at.s==='end'&&r.at.win||r.at.s==='actend'&&r.act===3))return 0;const q=MT.glq();if(!q)return 0;const L=!(r.hp>0)||r.hp<=10?3:r.hp<=r.maxHp*.4?2:r.hp<=r.maxHp*.66?1:0;return q<1?Math.min(1,L):L};
/* ---------- figures ---------- */
/* the kinds of damage, see HELD in stage.js */
const TEAR=1,TAPE=2,BLOCK=3,DITHER=4,MOSH=5,SORT=6,SCAN=7,DOUBLE=8,SLICE=9,GLASS=10;
/* wrong colors. One bit and folded colors are only ever a blink; color that runs out of its lines may stay a moment */
const BIT=-3,FOLD=-4,RUN=-6,blink=()=>Math.random()<.5?BIT:FOLD;
/* low: how long only the person stands there, up: how long the machine stays, act: how often it shows when the
   enemy acts, hol: pause between two holes in the picture, blink: how often a color flips, hero: pause before it reaches for himself. All in ms */
const PACE=[
 {low:[4200,9500],up:[500,1200],act:.55,hol:[150000,300000],blink:.07,hero:null},
 {low:[1700,4600],up:[1000,2700],act:.85,hol:[90000,190000],blink:.16,hero:null},
 {low:[600,2000],up:[1900,4600],act:1,hol:[60000,130000],blink:.28,hero:[5500,13000]},
 {low:[80,480],up:[900,2800],act:1,hol:[34000,80000],blink:.5,hero:[1300,4200]}];
MT.PACE=PACE;
/* how each kind looks while it stays: k how much of the machine, am how torn, lv how few colors (0 all) */
const REST={1:{k:.8,am:.1},2:{k:.8,am:.12},3:{k:.79,am:.12},4:{k:.66,am:.1,lv:6},5:{k:.74,am:.16},6:{k:.86,am:.22},7:{k:.56,am:.4},8:{k:.0,am:.25},9:{k:.74,am:.1},10:{k:.7,am:.3}};
/* ten ways to break, all equally likely. Only the same one never comes twice in a row */
const ALL=[TEAR,TAPE,BLOCK,DITHER,MOSH,SORT,SCAN,DOUBLE,SLICE,GLASS],kind=not=>any(ALL.filter(m=>m!==not));
/* the last administrator reads what the man before him cannot forgive himself, and puts on his face. This is no blink: he is meant to see it.
   me: the boss with the look of the hero, more: what the machine makes of that look. low: pauses, up: how long it stays, odds: how often it is this
   and not the old horror. Three stages, by what is left of the boss */
const MIRROR={boss_mukwang:{me:'m1_boss_mukwang',more:['m2_boss_mukwang','m3_boss_mukwang','m4_boss_mukwang'],low:[[9000,16000],[6000,11000],[3000,6000]],up:[[2000,3000],[2400,3700],[2800,4600]],odds:[.6,.75,.85]}};
const HARD=[TEAR,BLOCK,MOSH,SORT,SLICE,DITHER],stage=H=>H.hp==null||H.hp>.66?0:H.hp>.33?1:2;
U0.possess=function(){const n=this.base,U=MT.UNITS||{},S=this.S,hero=n.startsWith('hero'),twin=!!U['g1_'+n];if(!twin&&!/^(en|el|boss)_/.test(n))return;const st=act();
  this.gh={k:0,amp:.12,mx:Math.random()<.5?0:1,m:GLASS,lv:0,t:0,q:[],c1:rnd(1,60),c2:rnd(1,60),c3:rnd(1,60),n1:0,n2:0,n3:0,ns:rnd(1600,3600),nt:rnd(6000,11000),nw:rnd(1200,3000),nf:0,st,ho:0,hs:rnd(1,60),hn:rnd(40000,200000),he:0,col:EDGE[st]||EDGE[1],hero,twin,on:1,up:0,tu:rnd(1500,3400),off:0,vs:1,vz:1.06};
  if(!twin)return;const D=MIRROR[n],all=D?[D.me,...D.more].filter(x=>U[x]):[];if(all.length>1){this.gh.mir=D;this.gh.all=all}for(const g of ['g1_'+n,'g2_'+n,...all]){S.load('img/u/'+g+'.webp');const m='mask:'+g;if(MT.MASKS&&MT.MASKS[g]&&!S.tex[m]){const T=S.tex[m]={};const im=new Image();im.onload=()=>{T.im=im;S.upload(T)};im.src='data:image/png;base64,'+MT.MASKS[g]}}};
/* a script, one step after the other: {ms, k from, to until, am, m kind, mx which face, lv colors, cut 0: the pattern stays} */
const st=(ms,k,am,o)=>({ms,k,am,...(o||{})});
const run=(H,L,end)=>{H.q=L;H.i=0;H.end=end||null;H.u=0};
/* ---- how the machine comes and goes. Every way has its own rhythm */
const COME={
 [TEAR]:m=>[st(70,.3,1,{m}),st(60,.06,.6,{m}),st(110,.62,1,{m}),st(60,.34,.9,{m}),st(90,.85,.7,{m}),st(60,.7,.4,{m})],
 [DITHER]:m=>[st(620,.02,.3,{m,to:.7,lv:4}),st(90,.5,1,{m,lv:3})],
 [MOSH]:m=>[st(130,.12,1,{m,to:.3}),st(150,.3,1,{m,to:.42,cut:0}),st(220,.42,.9,{m,to:.86,cut:0})],
 [SORT]:m=>[st(560,.0,.9,{m,to:.95}),st(120,.95,.5,{m,to:.86,cut:0})],
 [SCAN]:m=>[st(90,.9,1,{m:DOUBLE}),st(260,.2,1,{m,to:1.2}),st(80,.3,1,{m:SLICE})],
 [DOUBLE]:m=>[st(90,.7,1,{m}),st(80,.1,1,{m}),st(160,.95,.6,{m}),st(110,.2,1,{m}),st(140,.8,.5,{m})],
 [SLICE]:m=>[st(80,.3,1,{m}),st(80,.7,.8,{m}),st(70,.4,1,{m}),st(120,.8,.45,{m})],
 [GLASS]:m=>[st(110,.0,.8,{m,to:.55}),st(50,.18,1,{m}),st(120,.4,.6,{m,to:.85})]};
COME[TAPE]=COME[BLOCK]=COME[TEAR];
/* while he is well it is only a blink, whatever the way */
const BRIEF=m=>m===GLASS?COME[GLASS](m):m===DITHER||m===SORT||m===MOSH?[st(150,.1,.9,{m,to:.6}),st(70,.6,1,{m,cut:0})]:[st(60,.5,1,{m}),st(50,.1,.9,{m}),st(80,.7,1,{m})];
const gone=m=>({[GLASS]:[st(70,.5,.8,{m}),st(50,.16,1,{m}),st(150,.4,.6,{m,to:0})],[DITHER]:[st(260,.62,.3,{m,to:-.1,lv:4})],[MOSH]:[st(90,.7,1,{m,to:.45}),st(160,.45,1,{m,to:-.1,cut:0})],[SORT]:[st(300,.86,.9,{m,to:-.1})],[SLICE]:[st(70,.6,1,{m}),st(70,.3,1,{m})],[SCAN]:[st(180,.6,1,{m,to:0,cut:0})],[DOUBLE]:[st(60,.6,1,{m}),st(60,.2,1,{m})]}[m]||[st(60,.5,1,{m}),st(50,.68,1,{m}),st(70,.22,.9,{m})]);
/* it shows itself: for a blink while he is well, longer the less is left of him */
U0.show=function(ms,m){const H=this.gh;if(!H||!H.twin||H.off||H.hero||this.dead)return;if(H.mir&&!m&&Math.random()<H.mir.odds[stage(H)]&&this.mirror(ms))return;H.set=null;const L=MT.sick(),P=PACE[L];m=m||kind(H.m);const t=ms||rnd(P.up[0],P.up[1]);H.up=1;H.mx=Math.random()<.5?0:1;if(m===GLASS){H.c1=H.v!=null?H.v:Math.floor(rnd(0,4))+4*Math.floor(rnd(0,14));H.vz=rnd(1.03,1.12)}const q=(L?COME[m]||COME[TEAR]:BRIEF)(m);H.tu=H.t+t+q.reduce((a,x)=>a+x.ms,0);run(H,q,()=>{H.m=m});this.shards(L?5:3);fx('g_slip',{v:.24+.06*L})};
/* and lets go again: only the person stands there */
U0.leave=function(){const H=this.gh,P=PACE[MT.sick()],low=H.mir?H.mir.low[stage(H)]:P.low;H.up=0;H.tu=H.t+rnd(low[0],low[1]);run(H,gone(H.m),()=>{H.k=0;H.lv=0;H.set=null})};
/* the face of the man he fights. It tears in, stays for a few seconds, and in the middle of it the machine shows what it is made of. o.more: begins with that */
U0.mirror=function(ms,o){o=o||{};const H=this.gh,D=H&&H.mir;if(!D||H.off||this.dead||MT.quietEyes()||!this.S.tex['img/u/'+D.me+'.webp']||!this.S.tex['img/u/'+D.me+'.webp'].t)return 0;const p=stage(H),m=any(HARD.filter(x=>x!==H.m)),t=Math.max(ms||0,rnd(D.up[p][0],D.up[p][1]));H.fc=any(H.all.slice(1).filter(x=>x!==H.fc));H.set=[D.me,H.fc];H.mx=o.more?1:0;H.up=2;const q=COME[m](m);H.tu=H.t+t+q.reduce((a,x)=>a+x.ms,0);H.fl=H.t+rnd(.38,.6)*t;run(H,q,()=>{H.m=m});this.shards(8);if(!o.mute)fx('g_slip',{v:.36,r:rnd(.8,.95)});return t};
/* when an enemy acts, it is often the machine that strikes */
U0.reveal=function(ms,must){const H=this.gh;if(!H||!H.twin||H.off||H.hero||MT.quietEyes()||!must&&Math.random()>PACE[MT.sick()].act)return;if(H.up)H.tu=Math.max(H.tu,H.t+ms);else this.show(ms)};
/* it takes hold of him: the hero, when little is left of him */
U0.seize=function(k){const H=this.gh;if(!H||H.off||H.q.length)return;const m=any([TEAR,DITHER,MOSH,DOUBLE,SLICE,GLASS].filter(x=>x!==H.m));H.m=m;const mx=Math.random()<.5?0:1,p=.42+.45*k;if(m===GLASS)H.c1=Math.floor(rnd(0,60));run(H,m===GLASS?[st(90,.0,.8,{m,mx,to:.6}),st(50,.2,1,{m}),st(160+260*k,.55+.3*k,.5,{m}),st(140,.5,.8,{m,to:0})]:m===DOUBLE?[st(80,p,1,{m,mx}),st(70,.1,1,{m}),st(120+140*k,p+.1,.6,{m}),st(60,.15,1,{m})]:m===MOSH?[st(140,.1,1,{m,mx,to:p}),st(90+120*k,p,1,{m,cut:0}),st(120,p,1,{m,to:-.1,cut:0})]:m===DITHER?[st(180,.05,.4,{m,mx,to:p,lv:4}),st(80+120*k,p,1,{m,lv:3}),st(160,p,.4,{m,to:-.1,lv:4,cut:0})]:[st(60,.34,1,{m,mx}),st(60,.1,1,{m}),st(110+130*k,p,.9,{m}),st(60,.22,1,{m})]);this.shards(4);fx('g_slip',{v:.3,r:.85})};
/* the machine is gone for good: only the person falls */
U0.release=function(){const H=this.gh;if(!H)return;H.ho=0;H.he=0;H.hn=1e12;if(!H.up||!H.twin){H.off=1;H.k=0;H.lv=0;H.q=[];return}run(H,gone(any([SORT,DITHER,SLICE,TEAR])),()=>{H.off=1;H.k=0});this.shards(16)};
/* splinters of the broken picture jump out along the body */
U0.shards=function(n){const m=this.mid(),S=this.S;if(S.blocks)S.blocks(this.x+this.ox,this.y+this.oy-m.h*.5,n,{w:Math.min(m.w,m.h)*.9,h:m.h*.9,s:this.h/330})};
const turn=c=>(c+rnd(3,17))%61;
/* a hole in the picture is something rare: only one figure at a time, and then nobody for a good while */
const HOLLOW=[140000,90000,55000,30000];let holT=now()+40000;
U0.haunt=function(dt){const H=this.gh;const ms=dt*1000;H.t+=ms;const t=H.t,still=MT.quietEyes(),L=MT.sick(),P=PACE[L],gl=H.m===GLASS;
  /* the picture of the machine lags a little behind the body; in some kinds it drops frames. Behind glass it is a little larger than the person and drifts */
  const G=H.lg||(H.lg={x:this.x,y:this.y,ox:this.ox,oy:this.oy,sx:1,sy:1,rot:0,bend:0,wind:0});const jump=H.m===SLICE||H.m===MOSH;H.lt=(H.lt||0)+ms;if(!jump||H.lt>110){const f=jump?.85:Math.min(1,dt*17);H.lt=0;for(const k of ['x','y','ox','oy','sx','sy','rot','bend'])G[k]+=(this[k]-G[k])*f}G.wind=this.wind;H.vs+=((gl?H.vz:1)-H.vs)*Math.min(1,dt*9);const dr=gl&&!still?this.h*.012:0;H.lag={...G,sx:G.sx*H.vs,sy:G.sy*H.vs,ox:G.ox+dr*(Math.sin(t*.0017+this.ph)+.6*Math.sin(t*.0049))};
  if(H.off){H.k=0;H.ho=0;return}
  if(!still){const slow=H.m===DITHER||H.m===MOSH||H.m===SORT;if(t>H.n1&&!H.q.length&&!gl){H.n1=t+rnd(1000,2700)*(slow?1.7:1);H.c1=turn(H.c1)}if(t>H.n2){H.n2=t+rnd(160,720);H.c2=turn(H.c2)}if(t>H.n3){H.n3=t+rnd(70,210);H.c3=turn(H.c3)}}
  /* hollow: black inside, a red and a cyan line around the hole */
  if(!still&&!this.dead){const can=H.hero?L>=3:H.twin||L>=1;if(H.he){if(t>H.he){H.he=0;H.ho=0;H.hn=t+rnd(P.hol[0],P.hol[1])*(H.hero?1.3:1)}else if(t>H.hj){H.hj=t+rnd(70,240);H.hs=turn(H.hs);H.ho=H.hm*rnd(.9,1.06)}}else if(can&&t>H.hn){if(now()<holT)H.hn=t+rnd(2500,9000);else{H.he=t+rnd(220,500)*(1+L*.6);holT=now()+HOLLOW[L];H.hj=t+rnd(120,500);H.hs=turn(H.hs);H.hm=H.hero?rnd(.38,.5):rnd(.4,.52);H.ho=H.hm}}}else H.ho=0;
  if(H.q.length){const q=H.q[0];if(!H.u&&q.cut!==0&&!(q.m===GLASS||!q.m&&gl)){H.c1=turn(H.c1);H.c2=turn(H.c2)}H.u=(H.u||0)+ms;const e=clamp(H.u/q.ms,0,1);H.k=q.to==null?q.k:q.k+(q.to-q.k)*e;H.amp=q.am;if(q.m)H.m=q.m;if(q.mx!=null)H.mx=q.mx;H.lv=q.lv||0;if(H.u>=q.ms){H.q.shift();H.u=0;if(!H.q.length){const f=H.end;H.end=null;H.lv=0;if(f)f()}}return}
  if(still){/* no flicker at all: a quiet reflection marks the enemies that are not people */H.m=GLASS;H.k=H.twin&&!H.hero?.5:0;H.amp=0;H.lv=0;return}
  if(H.hero){H.k=0;H.lv=0;if(P.hero&&!this.cl&&!this.dead&&t>H.ns){H.ns=t+rnd(P.hero[0],P.hero[1]);this.seize(L>=3?rnd(.6,1):rnd(.1,.5))}return}
  /* people are real. Only when he is weak, a color flips on them too */
  if(!H.twin){H.k=0;H.lv=0;if(L&&t>H.ns&&!this.dead){H.ns=t+rnd(3500,9000)*[1,1,.55,.2][L];const r=Math.random();run(H,r<.6?[st(rnd(50,95),0,0,{lv:blink()})]:[st(rnd(140,320),0,0,{lv:RUN})])}return}
  if(!H.up){H.k=0;H.lv=0;if(t>H.tu&&!this.dead)this.show();return}
  if(t>H.tu&&!this.cl){this.leave();return}
  if(H.up===2){/* nearly whole, so he can be recognized; only a few bands of the old man are left. Once or twice it turns into something worse and back */
    const c=this.cl;H.win=null;H.lv=0;H.k=(c?.93:.89)+.035*Math.sin(t*.0013+this.ph);H.amp=c?.24:.13;if(!c&&t>H.fl&&H.tu-t>420){const to=H.mx>.5?0:1,m=H.m,n=HARD.includes(m)?m:TEAR;H.fl=t+(to?rnd(460,1250):rnd(800,1700));if(!to)H.fc=any(H.all.slice(1).filter(x=>x!==H.fc));run(H,[st(55,.55,1,{m:SLICE}),st(45,.24,1,{m:TEAR,mx:to}),st(95,1,1,{m:TEAR}),st(50,.7,.9,{m:n})],()=>{H.m=m;if(!to)H.set=[H.mir.me,H.fc]});this.shards(4);fx('g_slip',{v:.2,r:to?.72:1.05})}return}
  /* through one slot the eyes of the person look out */
  if(t>H.nw){if(H.win){H.win=null;H.nw=t+rnd(1800,5200)}else{H.eye=1;H.nw=t+rnd(900,2600)}}if(H.eye){const C=this.core()||[930,0,0,200];H.win=[C[1]/1000,(C[0]-66)/1000,.075+.03*Math.random(),.017+.006*Math.random()];H.eye=0}
  const c=this.cl,Q=REST[H.m]||REST[1];H.lv=Q.lv||0;
  if(H.m===GLASS||H.m===DOUBLE){/* the person stays. The machine comes through in uneven pulses */
    if(t>H.nf){const on=!(H.f>.3);H.f=on?rnd(.55,1):gl?rnd(.12,.3):0;H.nf=t+(on?rnd(140,620):rnd(60,gl?190:500));H.fa=on?rnd(.1,.7):.1;if(on&&Math.random()<.2)H.mx=H.mx>.5?0:1}H.kf=(H.kf||0)+((H.f||0)-(H.kf||0))*Math.min(1,dt*(gl?15:30));H.k=c?Math.max(.6,H.kf):Math.max(.07,H.kf);H.amp=c?.4:H.fa||.1}
  else{H.k=c?(c.i<=1?Q.k+.06:Q.k-.05):Q.k+.035*Math.sin(t*.0011+this.ph);H.amp=c?.3:Q.am}
  if(c)return;
  /* when he is weak it keeps changing the way it is broken, or shows its other face */
  if(L>=2&&t>H.nt){H.nt=t+(L>=3?rnd(900,2600):rnd(3000,7000));if(Math.random()<.8){const m=kind(H.m);if(m===GLASS)H.c1=Math.floor(rnd(0,60));run(H,(COME[m]||COME[TEAR])(m),()=>{H.m=m});H.tu=Math.max(H.tu,t+900)}else H.mx=H.mx>.5?0:1;this.shards(3);return}
  if(t>H.ns){H.ns=t+rnd(1900,5200)*[1.3,1,.7,.35][L];const r=Math.random(),m=H.m;if(r<P.blink)run(H,[st(rnd(50,95),H.k,.8,{m,lv:blink()})]);else if(r<P.blink+.16)run(H,[st(rnd(160,360),H.k,.6,{m,lv:RUN})]);else if(m!==DOUBLE&&m!==GLASS)run(H,r<.5?[st(60,Q.k-.18,1),st(50,Q.k-.02,.6)]:r<.75?[st(50,Q.k-.1,.9),st(40,Q.k+.04,.3),st(60,Q.k-.2,1)]:[st(110,.5,1,{m:SLICE})],()=>{H.m=m})}};
/* a heavy blow shakes the picture: what was hidden shows for a moment, what was there lets go */
const hurt=U0.hurt;U0.hurt=function(face,k){hurt.call(this,face,k);const H=this.gh;if(!H||H.off||H.hero||MT.quietEyes()||H.t<(H.nh||0))return;H.nh=H.t+600;const L=MT.sick(),P=PACE[L];if(!H.twin){if(L&&Math.random()<P.blink*1.4)run(H,[st(rnd(45,80),0,0,{lv:blink()})]);return}
  const m=H.m;if(H.up){if(k>=.8&&L<3&&H.up!==2&&Math.random()<.45)this.leave();else run(H,[st(50,H.k*.6,1,{m:SLICE}),...(Math.random()<P.blink*1.3?[st(rnd(45,80),Math.max(.5,H.k),1,{m,lv:blink()})]:[]),st(60,H.k,1,{m})],()=>{H.m=m})}else if(Math.random()<.22+.2*L)this.show(rnd(160,420))};
const die=U0.die;U0.die=function(f){if(this.gh&&!this.gh.hero)this.release();return die.call(this,f)};
/* ---------- splinters of a picture ---------- */
const BC={1:[[.25,.95,1],[1,.22,.3],[.92,.97,1]],2:[[1,.55,.2],[1,.25,.72],[.3,.95,.85]],3:[[.72,.5,1],[.3,.95,1],[1,.25,.4]]};
/* they come in swarms: mostly small squares, some dashes, seldom a line, and they jump instead of flying */
S0.blocks=function(x,y,n,o){o=o||{};const C=BC[act()]||BC[1],z=o.s||1,W=o.w||80,H=o.h||80;if(this.low)n=Math.ceil(n/2);let i=0;while(i<n){const m=Math.min(n-i,2+Math.floor(Math.random()*5)),cx=x+(Math.random()-.5)*W,cy=y+(Math.random()-.5)*H,c=C[Math.floor(Math.random()*C.length)],l=rnd(.12,.5);for(let k=0;k<m;k++,i++){const q=Math.random(),sq=q<.62,s=(sq?rnd(1.6,4.6):rnd(.9,2))*z;this.add({k:5,x:cx+(Math.random()-.5)*46*z,y:cy+Math.round((Math.random()-.5)*5)*4.5*z,vx:0,vy:0,jp:rnd(26,90)*z,dr:1,g:0,s,wd:sq?rnd(.9,1.7):q<.95?rnd(3,8):rnd(12,24),l:l*rnd(.6,1.1),c:Math.random()<.78?c:C[2],a:rnd(.5,1)})}}};
/* ---------- where the enemies stand, in parts of the width: that is where the picture breaks ---------- */
MT.side=()=>{const B=MT.bt,S=MT.stage;if(!B||!S||!B.vs)return null;let a=1e9,b=-1e9;for(const v of B.vs.values()){if(v.dead)continue;const m=v.unit.dim(v.unit.base);a=Math.min(a,v.x-m.w*.62);b=Math.max(b,v.x+m.w*.62)}if(a>b)return [.56,1.05];a/=S.W;b/=S.W;return [clamp(a-.02,.36,.8)-(MT.sick()>=3?.08:0),b>.86?1.08:b+.03]};
/* ---------- places and pictures ---------- */
const twin=S=>{const u=S.ev?S.ev.url:(S.bg.b?null:S.bg.a);if(!u)return null;const n=u.replace(/^.*\//,'').replace('.webp','');const L=['_h1','_h2'].filter(k=>MT.HASB&&MT.HASB.has(n+k));return L.length?L.map(k=>'img/bg/'+n+k+'.webp'):null};
/* pauses between two breaks by health. In a fight a healthy man sees none at all */
const GAP=[[34000,80000],[28000,58000],[11000,26000],[3600,9500]],pause=()=>{const g=GAP[MT.sick()];return rnd(g[0],g[1])};
let next=now()+16000,seen='',seenT=0;
/* the ways a place breaks: a blink, or a long one for a big moment: torn bands, a see-through other picture, slices, a scanner. {ms, k, to, a how torn, m kind, keep the pattern} */
const Q=(ms,k,a,m,to,same)=>({ms,k,a,m,to,same});
const BLINK={
 tear:m=>[Q(60,.34,1,m),Q(60,.1,.8,m),Q(130,.8,1,m),Q(60,.36,1,m),Q(50,.12,1,m)],
 double:()=>[Q(90,.0,.6,8,.5),Q(60,.16,1,8),Q(210,.5,.5,8,.62),Q(160,.5,.8,8,0)],
 slice:()=>[Q(70,.35,1,9),Q(70,.0,.9,9),Q(120,.75,1,9),Q(60,.2,1,9)],
 scan:()=>[Q(90,.25,1,7),Q(330,.5,1,7,.7,1)]};
const LONG={
 tear:m=>[Q(70,.36,1,m),Q(70,.12,1,m),Q(210,.94,.7,m),Q(70,.6,1,m),Q(230,1,.35,m),Q(70,.5,1,m),Q(60,.16,1,m)],
 double:()=>[Q(120,.0,.6,8,.6),Q(70,.2,1,8),Q(420,.6,.5,8,.75),Q(70,.3,1,8),Q(220,.6,.8,8,0)],
 slice:()=>[Q(80,.4,1,9),Q(80,.1,1,9),Q(90,.8,1,9),Q(240,1,.12,9),Q(80,.6,1,9),Q(70,.15,1,9)],
 scan:()=>[Q(110,.3,1,7),Q(520,.6,1,7,.9,1),Q(70,.5,1,9)]};
const FIT={1:['tear','tear','slice','double'],2:['tear','double','slice','scan'],3:['tear','scan','double','slice']};let lastWay='';
const way=long=>{const L=long?Object.keys(LONG):FIT[act()]||FIT[1];let w=lastWay;for(let i=0;i<8&&w===lastWay;i++)w=any(L);lastWay=w;return (long?LONG:BLINK)[w](act())};
S0.haunted=function(dt){const n=this.hn;if(!n)return;n.u+=dt;while(n.q.length&&n.u>=n.q[0].ms){n.u-=n.q[0].ms;n.q.shift();if(n.q.length&&!n.q[0].same)n.s=rnd(1,60)}if(!n.q.length){this.hn=null;return}const q=n.q[0],e=clamp(n.u/q.ms,0,1);n.k=q.to==null?q.k:q.k+(q.to-q.k)*e;n.a=q.a;n.st=q.m};
const fr=S0.frame;S0.frame=function(t){if(this.hn)this.haunted(Math.min(110,t-this.last));fr.call(this,t)};
MT.haunt=async o=>{o=o||{};const S=MT.stage,L0=MT.sick();if(!S||!S.gl||S.low||MT.quietEyes()||S.hn||S.px||document.hidden)return false;if(MT.bt&&L0<1&&!o.force)return false;if(!o.must&&now()<next)return false;const L=twin(S);if(!L)return false;const u=L[o.n!=null?Math.min(o.n,L.length-1):Math.floor(Math.random()*L.length)],E=S.ev,B=S.bg.a;const T=await S.load(u);if(!T||!T.t||S.hn||S.ev!==E||(!E&&S.bg.a!==B))return false;next=now()+pause();
  const sd=E?null:MT.side();S.hn={url:u,k:0,a:1,s:rnd(1,60),st:act(),u:0,sd:sd?[sd[0],sd[1],.1]:null,q:o.way?(o.long?LONG:BLINK)[o.way](act()):way(o.long)};const ms=S.hn.q.reduce((a,x)=>a+x.ms,0);
  const r=E&&E.el&&E.el.getBoundingClientRect(),X=r&&r.width>4?[r.left+r.width/2,r.top+r.height/2,r.width,r.height]:sd?[S.W*(sd[0]+Math.min(1,sd[1]))/2,S.H*.4,S.W*(Math.min(1,sd[1])-sd[0]),S.H*.6]:[S.W/2,S.H*.42,S.W,S.H*.7];const go=()=>S.blocks(X[0],X[1],o.long?30:14,{w:X[2],h:X[3],s:clamp(MT.u*1.7,1,2.4)});go();setTimeout(go,ms*.45);
  fx(o.long?'g_big':'g_scene',{v:o.long?.75:.4});if(!A.now)A.brk(o.long?{k:'crush',dur:ms/1000}:{k:'skip',len:.07,n:Math.max(2,Math.round(ms/90)),knock:0},0);return ms};
/* a beat of the story: what are the odds, by health, that the picture breaks right now? */
MT.beat=(P,t,long)=>{if(MT.quietEyes()||Math.random()>=P[MT.sick()])return;setTimeout(()=>{if(!MT.clearEyes())MT.haunt({must:1,long})},(t||0)/(MT.spd||1))};
/* ---------- icons: only when he is weak ---------- */
const HOT=/(relics_[123]|potions(?:_2)?|icons_status(_2)?|icons_map(_2)?|i_(heart|gold|deck|map|gear|stair))\.webp/;
let iconT=now()+9000,ready=0;
const wake=()=>{if(ready)return;ready=1;for(const n of ['relics_1','relics_2','relics_3','potions','potions_2','icons_status','icons_status_2','icons_map','icons_map_2'])if(MT.HAS&&MT.HAS[n+'_h']){const i=new Image();i.src='img/ui/'+n+'_h.webp'}};
/* the sick picture fades over the healthy one and is gone again */
MT.hauntIcon=e=>{if(!e||e.hx||!e.animate)return false;const b=e.style.backgroundImage,m=b&&b.match(HOT);if(!m||!MT.HAS[m[1]+'_h'])return false;const r=e.getBoundingClientRect();if(r.width<14||r.bottom<0||r.top>innerHeight)return false;e.hx=1;const z=document.createElement('z-l');z.className='zic';z.style.backgroundImage=b.replace(m[1]+'.webp',m[1]+'_h.webp');z.style.backgroundSize=e.style.backgroundSize;z.style.backgroundPosition=e.style.backgroundPosition;e.append(z);const L=MT.sick(),p=L>=3?rnd(.75,1):rnd(.5,.75);z.animate([{opacity:0},{opacity:p*.7,offset:.14},{opacity:p*.2,offset:.26},{opacity:p,offset:.4},{opacity:p*.9,offset:.72},{opacity:0}],{duration:rnd(320,560)+L*60,easing:'linear'}).finished.catch(()=>0).then(()=>{z.remove();e.hx=0});const S=MT.stage;if(S&&S.blocks&&!S.low)S.blocks(r.left+r.width/2,r.top+r.height/2,4,{w:r.width*1.4,h:r.height*1.1,s:clamp(r.width/44,.7,1.5)});fx('g_tick',{v:.2,r:rnd(.9,1.2)});return true};
const anyIcon=()=>{const L=[...document.querySelectorAll('.i')].filter(e=>!e.hx&&HOT.test(e.style.backgroundImage)&&!e.closest('.card,#tip,[aria-hidden=true]')&&e.offsetParent!==null);for(let i=0;i<4&&L.length;i++){const e=L.splice(Math.floor(Math.random()*L.length),1)[0],r=e.getBoundingClientRect();if(r.width>=16&&r.top>=0&&r.bottom<=innerHeight&&r.left>=0&&r.right<=innerWidth){const q=document.elementFromPoint(r.left+r.width/2,r.top+r.height/2);if(q&&(q===e||e.contains(q)||q.contains(e)||(q.parentElement&&q.parentElement.contains(e))))return MT.hauntIcon(e)}}return false};
/* during a listening test and while a place changes, his eyes stay clear */
MT.clearEyes=()=>!!document.querySelector('.ladder,.exam')||!!MT.cover;
setInterval(()=>{const S=MT.stage;if(!S||document.hidden||MT.quietEyes())return;const t=now(),L=MT.sick(),u=S.ev?S.ev.url:S.bg.a;if(u!==seen){seen=u;seenT=t;next=Math.max(next,t+rnd(5000,12000)*(L>=3?.3:1))}if(MT.clearEyes())return;if(next-t>GAP[L][1])next=t+pause();if(t>next&&t-seenT>4500)MT.haunt();if(L<2)return;wake();if(iconT-t>20000)iconT=t+4000;if(t>iconT){iconT=t+(L>=3?rnd(1400,4200):rnd(8000,18000));anyIcon()}},600);
})(typeof window!=='undefined'?window:globalThis);
