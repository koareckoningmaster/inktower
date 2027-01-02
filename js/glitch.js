/* glitch.js: the signature of this world, the part you hear. The song breaks for a beat or two, and every act breaks in its own way:
   the alleys repeat like a scratched record, the market is chewed tape, the palace runs out of data. Words, voices and sounds never
   break. Used like a spice: there is a long pause between two of them, unless the moment is a big one. What you see: haunt.js
   (enemies and places), post.js (the picture itself), infect.js (everything he sees of himself) */
(function(R){
const MT=R.MT,A=MT.A;
const clamp=(v,a,b)=>v<a?a:v>b?b:v,rnd=(a,b)=>a+Math.random()*(b-a);
/* ---------- the song ---------- */
A.gxOn=()=>{if(A.gxT||!A.ctx||!A.ctx.audioWorklet||!R.AudioWorkletNode)return;A.gxT=1;A.ctx.audioWorklet.addModule('js/glitch-worklet.js').then(()=>{const n=new AudioWorkletNode(A.ctx,'glitch',{numberOfInputs:1,numberOfOutputs:1,outputChannelCount:[2]});n.onprocessorerror=()=>{A.gx=null;try{A.gD.disconnect();A.gD.connect(A.master)}catch(e){}};A.gD.disconnect();A.gD.connect(n);n.connect(A.master);A.gx=n}).catch(()=>{})};
const un=A.unlock;A.unlock=()=>{const r=un();if(r)A.gxOn();return r};
/* the beat of the song that plays now: its length, and how long until the next one */
A.beat=()=>{const L=A.lane.place||A.lane.road,c=L&&L.cur,S=c&&c.on&&(MT.SONGS||{})[L.n];if(!S||c.e.paused)return null;const t=c.e.currentTime;let b=0,p=60/(S.bpm||100);for(const x of S.bs||[]){if(x[0]>t&&b)break;[b,p]=x}return{p,dt:b+Math.ceil((t+.03-b)/p)*p-t}};
/* orders go to the worklet with the exact moment they start */
A.brk=(o,wait)=>{if(!A.gx||!A.ctx||A.ctx.state!=='running'||A.vol.music<=0)return false;A.gx.port.postMessage({...o,at:A.ctx.currentTime+(wait||0)});return true};
/* ---------- how each act breaks: [how often, sound] ---------- */
const OWN={
 1:[[5,p=>({k:'skip',len:p/2,n:3})],[3,p=>({k:'skip',len:p/4,n:5})],[2,p=>({k:'skip',len:p,n:2})],[1,p=>({k:'rewind',dur:p*.9})]],
 2:[[5,p=>({k:'chew',dur:p*2})],[2,p=>({k:'wind',dur:p*2})],[2,p=>({k:'rewind',dur:p*.9})],[1,p=>({k:'screech',dur:p})]],
 3:[[4,p=>({k:'drop',dur:p*.75})],[4,p=>({k:'crush',dur:p*2})],[3,p=>({k:'skip',len:Math.min(.075,p/8),n:Math.round(p/.075),knock:0})],[1,p=>({k:'screech',dur:p})]]};
const pick=L=>{let s=0;for(const x of L)s+=x[0];let r=Math.random()*s;for(const x of L)if((r-=x[0])<0)return x;return L[0]};
const len=o=>o.dur||o.len*(o.n||3);
const BREAKS=new Set('en_egg en_water boss_jangsanbeom boss_imugi en_dark en_tigerghost en_rat el_yeongno boss_gumiho en_haetae el_gangcheori boss_mukwang boss_last'.split(' '));
MT.breaks=U=>!!U&&BREAKS.has(U.base);
let next=0,last=null,held=0;/* how much may break: 1 all, .5 gentle (never more than the first stage), 0 nothing. The player decides in the settings */
const calmer=typeof matchMedia==='function'&&matchMedia('(prefers-reduced-motion: reduce)');MT.glq=()=>{const g=MT.box&&MT.box.set?MT.box.set.gl:null;return g==null?(calmer&&calmer.matches?.5:1):g};MT.glOn=()=>MT.glq()!==0;
/* U: the figure that breaks. must: a big moment that does not wait its turn */
MT.glitch=(U,o)=>{o=o||{};const S=MT.stage,now=performance.now();if(!S||!MT.glOn()||(!o.must&&(now<next||MT.words&&MT.words.singing())))return 0;const act=o.act||(MT.run&&MT.run.act)||1,b=A.beat(),p=b?clamp(b.p<.42?b.p*2:b.p>.95?b.p/2:b.p,.4,.95):.55;let x=pick(OWN[act]);for(let i=0;i<4&&x===last;i++)x=pick(OWN[act]);last=x;const q=x[1](p),wait=b&&b.dt<.6&&!o.now?b.dt:0;A.brk(q,wait);next=now+rnd(22000,42000);
  const ms=len(q)*1000,d=wait*1000;if(U&&U.gh)setTimeout(()=>{if(U.dead)return;if(!U.gh.hero)U.reveal(ms);else if(MT.sick()>=2)U.seize(.5)},d);return d+ms};
/* the whole song sinks into a broken copy of itself and the light goes out, then one breath of nothing. hold: the song stays
   silent until MT.back() lets it slam in again, so a listening test is heard in complete quiet */
MT.redux=(ms,hold)=>{const S=MT.stage;if(!S||!MT.glOn())return Promise.resolve(0);const r=hold?260:560;held=A.brk({k:'redux',dur:ms/1000,rest:hold?900:r/1000})&&hold;if(MT.post)MT.post({must:1,mute:1,n:['slice','onebit'],ms:ms*.5});if(S.cv&&S.cv.animate)S.cv.animate([{opacity:1},{opacity:1,offset:.45},{opacity:0,offset:.88},{opacity:0}],{duration:ms+r});next=performance.now()+30000;return new Promise(ok=>setTimeout(()=>ok(1),S.calm?ms*.6:ms+r))};
MT.back=()=>{if(!held)return;held=0;A.gx.port.postMessage({k:'clear'})};
/* the record is stuck on the last notes, slower every time, and then it stands still */
MT.stuck=()=>{if(!MT.glOn())return;const b=A.beat(),p=b?clamp(b.p<.42?b.p*2:b.p,.4,.9):.6;held=A.brk({k:'skip',len:p*.75,n:6,slow:.13,rest:30})};
/* the motor of the song dies with the boss */
MT.halt=()=>{if(MT.glOn())held=A.brk({k:'stop',dur:1.25,rest:30})};
/* a new song always starts on a whole machine. The light seller winds up his old player by hand */
const mu=A.music;A.music=(g,f)=>{if(g)MT.back();mu(g,f)};
A.songs=(n,k)=>{const L=A.lane.place;if(k==='place'&&L&&L.g==='shop'&&MT.glOn())A.brk({k:'crank',dur:1.5})};
})(typeof window!=='undefined'?window:globalThis);
