/* audio.js: voices first, everything else around them. One voice at a time; music and effects duck while someone speaks. */
(function(R){
const MT=R.MT=R.MT||{};
const A=MT.A={ctx:null,ok:false,vol:{master:1,music:.5,sfx:.75,voice:1},idx:{},packs:{},buf:new Map(),sx:{},now:null,tok:0,want:null};
A.index=(aud,sfx)=>{for(const p in aud)for(const [k,s,l] of aud[p])A.idx[k]=[p,s,l];A.sfxI=sfx||{}};
A.has=k=>!!A.idx[k];
A.unlock=()=>{if(!A.ctx){const C=R.AudioContext||R.webkitAudioContext;if(!C)return false;/* on iPhone, keep sounding when the ring switch is off */try{if(navigator.audioSession)navigator.audioSession.type='playback'}catch(e){}A.ctx=new C({latencyHint:'interactive'});const g=n=>{const x=A.ctx.createGain();return x};A.master=g();A.gM=g();A.gQ=g();A.gD=g();A.gS=g();A.gV=g();const cp=A.ctx.createDynamicsCompressor();cp.threshold.value=-14;cp.ratio.value=3.2;cp.attack.value=.004;cp.release.value=.16;A.gM.connect(A.gQ);A.gQ.connect(A.gD);A.gD.connect(A.master);/* a browser's compressor turns everything up by itself; these two gains take that back */const c1=g();c1.gain.value=.7;A.gS.connect(cp);cp.connect(c1);c1.connect(A.master);A.gV.connect(A.master);/* nothing may ever crackle: a fast limiter just below the ceiling */const lim=A.ctx.createDynamicsCompressor();lim.threshold.value=-4;lim.knee.value=3;lim.ratio.value=20;lim.attack.value=.002;lim.release.value=.09;const c2=g();c2.gain.value=.76;A.master.connect(lim);lim.connect(c2);c2.connect(A.ctx.destination);A.lim=c2;
    /* a short dark room for the effects */
    const n=Math.floor(A.ctx.sampleRate*1.1),ir=A.ctx.createBuffer(2,n,A.ctx.sampleRate);for(let c=0;c<2;c++){const d=ir.getChannelData(c);let lp=0;for(let i=0;i<n;i++){const t=i/n;lp+=((Math.random()*2-1)-lp)*(.55-.45*t);d[i]=lp*Math.pow(1-t,3.2)}}A.rev=A.ctx.createConvolver();A.rev.buffer=ir;const rg=g();rg.gain.value=.34;A.rev.connect(rg);rg.connect(A.gS);A.mix()}
  if(A.ctx.state!=='running')A.ctx.resume();A.players();A.ok=true;if(A.want&&!A.lane.place&&!A.lane.road)A.music(A.want);else A.pl.forEach(p=>{if(p.on&&p.e.paused&&!document.hidden)play(p.e)});if(A.wantAmb&&!A.am)A.amb(A.wantAmb);return true};
A.mix=()=>{if(!A.ctx)return;const v=A.vol;A.master.gain.value=v.master;A.gM.gain.value=v.music*.7;A.gS.gain.value=v.sfx;A.gV.gain.value=v.voice*1.25};
/* ---------- voices ---------- */
A.pack=p=>A.packs[p]=A.packs[p]||fetch('audio/'+p+'.mp3').then(r=>{if(!r.ok)throw 0;return r.arrayBuffer()}).catch(()=>{delete A.packs[p];return null});
A.ready=keys=>{const s=new Set();(Array.isArray(keys)?keys:[keys]).forEach(k=>{const i=A.idx[k];if(i)s.add(i[0])});s.forEach(p=>A.pack(p))};
A.clip=async k=>{if(A.buf.has(k)){const b=A.buf.get(k);A.buf.delete(k);A.buf.set(k,b);return b}const i=A.idx[k];if(!i||!A.ctx)return null;const d=await A.pack(i[0]);if(!d)return null;try{const b=await new Promise((ok,no)=>{const p=A.ctx.decodeAudioData(d.slice(i[1],i[1]+i[2]),ok,no);if(p&&p.catch)p.catch(no)});A.buf.set(k,b);if(A.buf.size>90)A.buf.delete(A.buf.keys().next().value);return b}catch(e){return null}};
/* slower speech at the same pitch: overlapping grains lined up where they match best */
A.slow=(b,f)=>{const sr=b.sampleRate,x=b.getChannelData(0),W=Math.floor(sr*.03),H=W>>1,S=Math.floor(sr*.009),n=Math.floor(x.length*f),out=A.ctx.createBuffer(1,n+W,sr),y=out.getChannelData(0),win=new Float32Array(W);for(let i=0;i<W;i++)win[i]=.5-.5*Math.cos(2*Math.PI*i/W);let prev=0;for(let o=0;o+W<n;o+=H){const t=Math.floor(o/f);let best=t,bs=-1e9;if(o>0){const ref=prev+H;for(let k=-S;k<=S;k+=4){const c=t+k;if(c<0||c+W>=x.length||ref+W>=x.length)continue;let s=0;for(let i=0;i<W;i+=6)s+=x[c+i]*x[ref+i];if(s>bs){bs=s;best=c}}}if(best+W>=x.length)break;for(let i=0;i<W;i++)y[o+i]+=x[best+i]*win[i];prev=best}return out};
A.hush=()=>{A.tok++;if(A.now){try{A.now.onended=null;A.now.stop()}catch(e){}A.now=null}A.duck(0)};
/* on 2: for the lines of the last fight the song goes down further, because something heavy lies over the voice itself */
A.duck=on=>{if(!A.ctx)return;const t=A.ctx.currentTime;A.gD.gain.cancelScheduledValues(t);A.gD.gain.setTargetAtTime(on?on>1?.17:.3:1,t,on?.05:.35)};
A.play1=(b,tok)=>new Promise(ok=>{if(!b||tok!==A.tok)return ok(false);const s=A.ctx.createBufferSource();s.buffer=b;s.connect(A.gV);A.now=s;s.onended=()=>{if(A.now===s)A.now=null;ok(true)};s.start()});
/* A.pace: how fast he wants to hear Korean, from the settings (1 = as recorded).
   say(key or list, {slow, line}) : line(i) is called as each clip starts, line(-1) at the end */
A.say=async(keys,o)=>{o=o||{};const L=(Array.isArray(keys)?keys:[keys]).filter(k=>A.idx[k]);A.hush();if(!L.length||!A.ctx||A.vol.voice<=0){if(o.line)o.line(-1);return false}const tok=A.tok;A.duck(o.own?2:1);const bufs=L.map(k=>A.clip(k));for(let i=0;i<L.length;i++){let b=await bufs[i];if(tok!==A.tok)return false;{const r=(o.slow?o.slow===true?.74:o.slow:1)*(o.own?1:A.pace||1);if(b&&Math.abs(r-1)>.004)b=A.slow(b,1/r)}if(o.line)o.line(i,L[i]);await A.play1(b,tok);if(tok!==A.tok)return false;if(i<L.length-1)await new Promise(r=>setTimeout(r,o.gap==null?260:o.gap));if(tok!==A.tok)return false}A.duck(0);if(o.line)o.line(-1);return true};
/* ---------- effects ----------
   Every sound is a mix of recordings, made by tools/sfx/mix.py; nothing is synthesized. A name has several takes. They are
   unpacked when they are first needed, so that a phone does not hold hundreds of sounds it never plays. */
A.sfxLoad=async()=>{if(A.sfxB||!A.ctx||!Object.keys(A.sfxI||{}).length)return;A.sfxB={};const d=A.sfxD=await A.pack('sfx');if(!d){A.sfxB=null;return}const F=['tap','open','wipe','draw','play','throw','slash','hit','block','right','wrong','pick','stamp','turn','foe','start','map','coin','gold','thud','ink','imprint','die'],all=F.concat(Object.keys(A.sfxI).filter(n=>!F.includes(n)));for(const n of all)A.sfxB[n]=[];for(let i=0;i<all.length;i+=8)await Promise.all(all.slice(i,i+8).map(n=>A.take(n)))};
/* unpack one more take of a sound */
A.take=n=>{const I=A.sfxI[n],L=A.sfxB&&A.sfxB[n],d=A.sfxD;if(!I||!L||!d)return Promise.resolve();const j=L.nx||0;if(j>=I.length)return Promise.resolve();L.nx=j+1;const [s,l]=I[j];return new Promise(ok=>{const p=A.ctx.decodeAudioData(d.slice(s,s+l),b=>{/* skip the few silent milliseconds an mp3 starts with */const x=b.getChannelData(0);let m=0,o=0;for(let i=0;i<x.length;i+=3){const v=Math.abs(x[i]);if(v>m)m=v}m*=.02;while(o<x.length&&Math.abs(x[o])<m)o++;/* what lies over a voice begins exactly with it, silence included */L.push([b,/^last_(say|vow)/.test(n)?0:Math.max(0,o/b.sampleRate-.0015)]);ok()},()=>ok());if(p&&p.catch)p.catch(()=>ok())})};
A.sx={};A.sl={};
A.fx=(n,o)=>{if(!A.ctx||A.vol.sfx<=0||!A.sfxB)return;if(!A.sfxI[n])n=A.AL[n];const L=A.sfxB[n];if(!L)return;o=o||{};if(L.length<A.sfxI[n].length)A.take(n);if(!L.length)return;const t=A.ctx.currentTime+(o.d||0)/1000;let k=Math.floor(Math.random()*L.length);if(L.length>1&&k===A.sx[n])k=(k+1)%L.length;A.sx[n]=k;
  /* the same sound many times at one moment (a blow that hits everyone) must not pile up */
  let v=o.v==null?1:o.v;const q=A.sl[n];if(q&&Math.abs(t-q[0])<.045){q[1]++;v*=Math.pow(.6,q[1])}else A.sl[n]=[t,0];
  const s=A.ctx.createBufferSource();s.buffer=L[k][0];s.playbackRate.value=(o.r||1)*(A.TONE.has(n)?1:1+(Math.random()-.5)*(o.j==null?.08:o.j));const g=A.ctx.createGain();g.gain.value=v;s.connect(g);let out=g;if(o.p&&A.ctx.createStereoPanner){const p=A.ctx.createStereoPanner();p.pan.value=Math.max(-1,Math.min(1,o.p));g.connect(p);out=p}out.connect(A.gS);const w0=o.w||A.WET[n];if(w0){const w=A.ctx.createGain();w.gain.value=w0;out.connect(w);w.connect(A.rev)}s.start(t,L[k][1]);return s};
/* other names for the same sounds */
A.AL={click:'tap',flick:'draw',exhaust:'burn',drum:'foe',wood:'tap',bell:'relic',whoosh:'throw',card:'draw',melt:'die',roar:'beast'};
/* sounds with a note in them keep their pitch */
A.TONE=new Set(['right','won','win','lose','relic','chest','spell','gong','toll','heal','rest','boss']);
A.WET={slash:.05,stab:.05,hit:.07,smash:.1,blade:.07,thud:.07,claw:.07,bite:.09,whip:.07,needle:.06,clash:.12,metal:.12,block:.1,eblock:.1,break:.14,stamp:.06,splat:.05,splash:.08,fire:.1,timber:.12,beast:.16,growl:.14,hiss:.14,power:.14,curse:.18,cast:.16,turn:.1,foe:.16,start:.16,gong:.2,toll:.2,play:.03,coin:.08,gold:.1};
/* one right answer after another climbs a scale */
A.ans=ok=>{if(!ok){A.run=0;A.fx('wrong');return}const n=A.run=Math.min(6,(A.run||0)+1);A.fx('right',{r:Math.pow(2,[0,0,2,5,7,9,12][n]/12)});if(n>=5)A.fx('spell',{v:.32,d:110})};
/* ---------- music ----------
   Every act is one long road of songs. It carries on through the map, ordinary fights and stories: each song plays from its
   first note to its last and only then melts slowly into the next. Elites, bosses, shops, the fire and the spirits have music
   of their own. Meanwhile the road waits, and afterwards it goes on from the very note where it stopped.
   All players are woken inside the first tap, because phones only let a tapped player make sound. */
A.pl=[];A.mem={};A.lane={road:null,place:null};A.blobs={};
const SIL='data:audio/wav;base64,UklGRiQAAABXQVZFZm10IBAAAAABAAEAQB8AAIA+AAACABAAZGF0YQAAAAA=',MELT=8,ROAD={act1:1,act2:2,act3:3};
A.players=()=>{if(A.pl.length)return;for(let i=0;i<4;i++){const e=new Audio();e.preload='auto';e.playsInline=true;const gn=A.ctx.createGain();gn.gain.value=0;gn.connect(A.gM);try{A.ctx.createMediaElementSource(e).connect(gn)}catch(x){}e.src=SIL;const p=e.play();if(p&&p.catch)p.catch(()=>{});A.pl.push({e,gn,k:i<2?'road':'place',n:null,on:0,tok:0})}};
/* loudness curves that keep the sum even while two songs overlap */
const ramp=(p,to,s)=>{const g=p.gn.gain,t=A.ctx.currentTime,from=p.lv||0;p.lv=to;s=Math.max(.06,s);try{g.cancelScheduledValues(t);g.setValueAtTime(p.now?p.now():from,t)}catch(e){}const N=24,c=new Float32Array(N),f0=p.now?p.now():from;for(let i=0;i<N;i++){const u=i/(N-1);c[i]=to>f0?f0+(to-f0)*Math.sin(u*Math.PI/2):to+(f0-to)*Math.cos(u*Math.PI/2)}try{g.cancelScheduledValues(t);g.setValueCurveAtTime(c,t,s)}catch(e){g.cancelScheduledValues(t);g.setValueAtTime(to,t)}p.now=()=>{const u=Math.min(1,Math.max(0,(A.ctx.currentTime-t)/s));return c[Math.min(N-1,Math.round(u*(N-1)))]}};
A.blob=n=>{const S=(MT.SONGS||{})[n];if(!S)return Promise.resolve(null);if(!A.blobs[n]){A.blobs[n]=fetch('music/'+S.f).then(r=>r.ok?r.blob():null).catch(()=>null).then(b=>{if(!b)delete A.blobs[n];return b});const k=Object.keys(A.blobs);if(k.length>4)delete A.blobs[k.find(x=>x!==n)]}return A.blobs[n]};
const play=e=>{const p=e.play();if(p&&p.catch)p.catch(()=>{})};
/* stop a player. keep: it only pauses, and goes on later from the same note */
const hold=(p,s)=>{if(!p||!p.on)return;p.on=0;const k=++p.tok;ramp(p,0,s);setTimeout(()=>{if(p.tok===k)try{p.e.pause()}catch(e){}},s*1000+90)};
/* put a song on a free player of its lane and let it swell */
const cue=async(L,n,from,fade)=>{const S=(MT.SONGS||{})[n];if(!S||L.dead)return false;const b=await A.blob(n);if(!b||L.dead)return false;const old=L.cur,c=A.pl.find(p=>p.k===L.k&&p!==old)||A.pl[0];c.tok++;if(c.url)URL.revokeObjectURL(c.url);c.url=URL.createObjectURL(b);c.n=n;c.on=1;L.cur=c;L.n=n;L.next=null;c.gn.gain.cancelScheduledValues(0);c.gn.gain.value=0;c.lv=0;c.now=null;c.e.onloadedmetadata=()=>{if(from)try{c.e.currentTime=Math.min(from,Math.max(0,c.e.duration-30))}catch(e){}};c.e.src=c.url;if(!document.hidden)play(c.e);ramp(c,S.v||1,fade);if(old&&old!==c)hold(old,fade);heard(n);if(A.onSong&&!from)A.onSong(n,L.k);if(A.songs)A.songs(n,L.k);
  /* near the last notes the next song is fetched, and then the two overlap for a few seconds */
  c.e.ontimeupdate=()=>{if(L.dead||L.cur!==c||!c.on)return;const d=S.end||c.e.duration,t=c.e.currentTime;L.t=t;if(!d||S.once)return;if(t>d-MELT-22&&!L.next){L.next=L.pick();A.blob(L.next)}if(t>d-MELT&&!L.go){L.go=1;cue(L,L.next||L.pick(),0,MELT).then(()=>{L.go=0})}};
  c.e.onended=()=>{if(L.dead||L.cur!==c||S.once||L.go)return;L.go=1;cue(L,L.next||L.pick(),0,.4).then(()=>{L.go=0})};return true};
const mix1=a=>{a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
/* when each song was heard last, kept on this device: what was heard longest ago comes first, and of two takes of one song always the other one */
let HE;const heard=n=>{if(!HE){try{HE=JSON.parse(localStorage.getItem('it_heard'))||{}}catch(e){HE={}}HE.n=HE.n||0}if(n){HE[n]=++HE.n;try{localStorage.setItem('it_heard',JSON.stringify(HE))}catch(e){}}return HE},SG=()=>MT.SONGS||{},key=n=>(SG()[n]||{}).alt||n;
/* fav: a song the player chose himself comes first as long as it was never heard (2: before the other chosen ones, even if another take of its title was heard); the better take of a title comes before its other one */
const alt=n=>SG()[n]&&SG()[n].alt?1:0,fav=n=>+(SG()[n]||{}).fav||0,age=n=>heard()[n]||0,fresh=n=>age(n)?0:fav(n),ageT=k=>Math.max(...Object.keys(SG()).filter(n=>key(n)===k).map(age),0);
/* one take of every title of a pool, and the takes that are left over */
const takes=pool=>{const T={};for(const n of mix1((pool||[]).filter(n=>SG()[n])))(T[key(n)]=T[key(n)]||[]).push(n);const a=[],b=[];for(const k of mix1(Object.keys(T))){const t=T[k].sort((x,y)=>age(x)-age(y)||alt(x)-alt(y));a.push(t[0]);b.push(...t.slice(1))}const top=Math.max(0,...a.map(n=>ageT(key(n))));return[a.sort((x,y)=>(ageT(key(x))>0)-(ageT(key(y))>0)||(ageT(key(x))?0:fav(y)-fav(x))||(top&&ageT(key(x))===top)-(top&&ageT(key(y))===top)),b]};
/* the road of an act: a battle song, a song of the way, a battle song... all of them once, then again in a new order */
const lay=(act,last)=>{const M=MT.MUSIC||{},th=n=>(SG()[n]||{}).th;let best=null,bad=99;
  /* the songs that carry the tune of the title song never stand side by side, so a few orders are tried */
  for(let k=0;k<60&&bad;k++){const [b,b2]=takes(M['act'+act]),[m0,m2]=takes(M.map),m=k>29?mix1(m0):m0,o=[];if(b.length>1&&b[0]===last)b.push(b.shift());while(b.length||m.length){if(b.length)o.push(b.shift());if(m.length)o.push(m.shift())}o.push(...mix1([...b2,...m2]));const v=o.filter((n,i)=>i&&th(n)&&th(o[i-1])).length;if(v<bad){bad=v;best=o}}return best||[]};
const road=(act,back)=>{const L={k:'road',act,list:back&&back.act===act&&back.list.length?back.list.slice():lay(act),i:back&&back.act===act?back.i||0:0,t:0,dead:0};L.pick=()=>{L.i++;if(L.i>=L.list.length){L.list=lay(act,L.n);L.i=0}return L.list[L.i]};return L};
A.tune={lay,heard};/* for the tests */
A.roadState=()=>{const L=A.lane.road;return L?{act:L.act,list:L.list,i:L.i,t:Math.round(L.t||0)}:null};
/* a pool of its own: the title heard longest ago comes first, and of its takes the one heard longest ago */
const place=g=>{const P=((MT.MUSIC||{})[g]||[]).filter(n=>SG()[n]),L={k:'place',g,t:0,dead:0};L.pick=()=>{if(P.length<2)return P[0];const q=P.filter(n=>key(n)!==(L.n&&key(L.n)));return mix1(q.length?q:P).sort((a,b)=>fresh(b)-fresh(a)||ageT(key(a))-ageT(key(b))||fav(b)-fav(a)||age(a)-age(b)||alt(a)-alt(b))[0]};return L};
A.music=(g,fade)=>{A.want=g;if(!A.ctx||!A.ok)return;A.players();const R=A.lane;
  const leave=s=>{const L=R.place;if(!L)return;R.place=null;L.dead=1;if(L.cur&&!MT.SONGS[L.n].once&&L.t>20&&L.g!=='title')A.mem[L.g]={n:L.n,t:L.t};A.pl.filter(p=>p.k==='place').forEach(p=>hold(p,s))};
  if(!g){leave(fade||1.4);if(R.road)A.pl.filter(p=>p.k==='road').forEach(p=>hold(p,fade||1.4));return}
  if(ROAD[g]){const act=ROAD[g];leave(2.6);let L=R.road;if(L&&L.act===act){if(L.cur&&!L.cur.on){const c=L.cur;c.on=1;c.tok++;if(!document.hidden)play(c.e);ramp(c,(MT.SONGS[L.n]||{}).v||1,3.4)}return}
    if(L){L.dead=1;A.pl.filter(p=>p.k==='road').forEach(p=>hold(p,3))}const bk=MT.run&&MT.run.mus,back=bk&&(bk.list||[]).every(n=>SG()[n])?bk:null;L=R.road=road(act,back);cue(L,L.list[L.i],back&&back.act===act?back.t:0,fade==null?2.2:fade);return}
  if(R.place&&R.place.g===g)return;leave(1.6);if(R.road&&!A.pl.length)return;A.pl.filter(p=>p.k==='road').forEach(p=>hold(p,1.6));const L=R.place=place(g),m=A.mem[g];const n=m&&m.t<((MT.SONGS[m.n]||{}).end||0)-45?m.n:L.pick();if(n)cue(L,n,m&&m.n===n?m.t:0,fade==null?1.2:fade)};
/* a song from a given moment on, cut in hard: the last form of the last boss is cut to the music */
A.jump=async(n,t)=>{const L=A.lane.place;if(!L||!A.ok||!SG()[n]||!(A.vol.music>0))return false;if(L.n===n&&L.cur&&L.cur.on&&!L.go){try{L.cur.e.currentTime=t;if(L.cur.e.paused)play(L.cur.e);return true}catch(e){return false}}L.go=0;return cue(L,n,t,.07)};
/* a little softer on the map and in stories, full in a fight */
A.soft=(v,s)=>{if(!A.ctx||!A.gQ)return;A.gQ.gain.setTargetAtTime(v,A.ctx.currentTime,s||.9)};
/* the air of a place: 19 s without a seam (tools/sfx/amb.py) */
const AM={rain:'act1',market:'act2',hall:'act3',fire:'rest',wind:'title'},AB=new Map();
A.amb=async k=>{if(!A.ctx||!A.ok){A.wantAmb=k;return}A.wantAmb=k;k=AM[k]||k;if(A.am&&A.am.k===k)return;const C=A.ctx,o=A.am;if(o){const t=C.currentTime;o.dead=1;if(o.g){o.g.gain.cancelScheduledValues(t);o.g.gain.setTargetAtTime(0,t,.6);setTimeout(()=>{try{o.s.stop()}catch(e){}o.g.disconnect()},3600)}}const m=A.am=k?{k}:null;if(!k)return;let b=AB.get(k);if(!b){try{const r=await fetch(`audio/amb_${k}.mp3`);if(!r.ok)return;const d=await r.arrayBuffer();b=await new Promise((ok,no)=>{const p=C.decodeAudioData(d,ok,no);if(p&&p.catch)p.catch(no)})}catch(e){return}AB.set(k,b);if(AB.size>2)AB.delete(AB.keys().next().value)}if(m.dead||A.am!==m)return;const g=m.g=C.createGain(),s=m.s=C.createBufferSource(),t=C.currentTime;g.gain.setValueAtTime(0,t);g.gain.setTargetAtTime(1,t,1.4);s.buffer=b;s.loop=true;s.loopStart=.16;s.loopEnd=19.16;s.connect(g);g.connect(A.gS);s.start(t,.16+Math.random()*18)};
/* a step back while a question is open: quieter and a little darker, never muffled */
A.far=on=>{if(!A.ctx)return;if(!A.lp){A.lp=A.ctx.createBiquadFilter();A.lp.type='lowpass';A.lp.frequency.value=19000;A.gQ.disconnect();A.gQ.connect(A.lp);A.lp.connect(A.gD)}const t=A.ctx.currentTime;A.lp.frequency.cancelScheduledValues(t);A.lp.frequency.setTargetAtTime(on?3200:19000,t,on?.25:.6);A.lp.Q.value=.3};
if(typeof document!=='undefined')document.addEventListener('visibilitychange',()=>{if(!A.ctx)return;if(document.hidden){A.hush();A.pl.forEach(p=>{if(p.on)try{p.e.pause()}catch(e){}});A.ctx.suspend()}else if(A.ok){A.ctx.resume();A.pl.forEach(p=>{if(p.on)play(p.e)})}});
})(typeof window!=='undefined'?window:globalThis);
