const J='/home/claude/g/app/js/';for(const f of ['core','cards','foes','items','study','map'])require(J+f+'.js');const M=globalThis.MT;const D=require('./study.json');
const N=+process.argv[2]||60,P=+process.argv[3]||.78,VERB=process.argv[4];
const mem=()=>{let s=null;return {load:()=>s,save:x=>{s=x}}};
const day={};
function mkUI(p){return {fx(){return Promise.resolve()},option(){return Promise.resolve(Math.random()<.5?0:1)},choose(o){const l=o.list.slice();let v=c=>{const d=M.def(c);if(o.why==='discard'&&d.sly)return -20;let s=d.t==='C'||d.t==='X'?-9:d.r==='B'?0:d.r==='C'?2:d.r==='U'?3:5;return s+(c.up?1:0)};l.sort((a,b)=>v(a)-v(b));const n=o.n;if(o.why==='take'||o.why==='copy'||o.why==='keep')l.reverse();if(o.why==='exhaust'&&!o.min)return Promise.resolve(l.filter(c=>v(c)<1).slice(0,n));return Promise.resolve(l.slice(0,n))}}}
const sui=p=>({meet:()=>Promise.resolve(Math.random()<.2?'known':'ok'),askWord:()=>Promise.resolve(Math.random()<p),exam:()=>Promise.resolve(Math.random()<p*.85)});
const inc=f=>f.alive().reduce((s,e)=>{if(e.pw.stun)return s;const i=f.intentDmg(e);return s+(i?i.n*i.h:0)},0);
async function drain(f){while(f.busy&&!f.over)await new Promise(r=>setImmediate(r))}
function score(f,c,t){const d=M.def(c);let s=0;const need=Math.max(0,inc(f)-f.P.block);const al=f.alive();const k=f.costOf(c);const kc=k==='X'?f.en:k;
  if(d.d!=null&&d.t==='A'){const h=(M.val(c,'h')||1)*(1+(M.val(c,'rep')||0));const ts=d.tg?[t]:al;for(const e of ts){const n=f.num(c,'d',e)*h*(k==='X'?f.en:1);const eff=Math.min(n,e.hp+e.block);s+=eff;if(n>=e.hp+e.block){s+=8;const i=f.intentDmg(e);if(i)s+=i.n*i.h*.8}}}
  if(d.b!=null){const n=f.num(c,'b');s+=Math.min(n,need)*1.15+Math.max(0,n-need)*.1}
  const ink=n=>{const h=t?t.hp:0;return t?Math.min(h,n*Math.min(4,2.2+(t.pw.ink||0)*.1)):0},sl=f.hand.filter(x=>x!==c&&M.def(x).sly).length,junk=f.hand.filter(x=>x!==c&&'XC'.includes(M.def(x).t)).length;
  if(['stab','grind'].includes(c.id))s+=ink(M.val(c,'m'));if(c.id==='spread')s+=al.length*M.val(c,'m')*2.2;if(c.id==='bleed')s+=(t.pw.ink||0)*2.4;if(c.id==='rubbing')s-=(t.pw.ink||0)*2;
  if(d.t==='P')s+=f.turn<=3?14:5;if(['quit','ready','swap','offer'].includes(c.id))s+=sl*9+junk*2;if(c.id==='increase')s+=0;if(['warn','press','ankle','deal','smear'].includes(c.id))s+=need>0?5:1;if(['analyze','ruin','thinear'].includes(c.id))s+=5;if(['ready','swap','refill','watch','widefoot','speed','review','leeway','heat','remove','rest','save'].includes(c.id))s+=6;if(c.id==='build')s+=M.val(c,'m')*5;if(c.id==='chain')s+=M.val(c,'m')*5;if(c.id==='type')s+=8;if(c.id==='hush')s+=t&&f.intentDmg(t)?f.intentDmg(t).n*f.intentDmg(t).h:0;if(c.id==='free'||c.id==='change')s+=f.hand.length<4?8:sl*5;if(c.id==='slip')s=.2;if(c.id==='memory')s+=7;if(c.id==='comfort')s+=6;if(c.id==='miracle')s+=9;if(c.id==='bighand')s+=5;if(c.id==='handsoff')s+=sl*8-3;if(c.id==='perfect')s+=need>0?15:3;if(c.id==='store')s+=2;
  return s/Math.max(.6,kc)+(c.ask?2:0)}
async function fight(run,st,enc,kind,p){const f=new M.Fight(run,enc,{ui:mkUI(p),study:st,kind});st.begin(f);await f.start();let guard=0;
  while(!f.over&&guard++<60){st.mark(f);for(let i=0;i<4&&f.sLeft>0&&!f.over;i++){const c=st.current(f);if(!c)break;await st.answer(f,c.l,c.q,Math.random()<p,c.q.mode==='ear'&&Math.random()<.5)}
    for(let pi=0;pi<run.potions.length;pi++){const id=run.potions[pi];if(id&&(kind!=='enemy'||run.hp<run.maxHp*.35)&&f.turn<=2&&!f.over){await f.usePotion(pi,f.alive()[0]);await drain(f)}}
    let g2=0;while(!f.over&&g2++<40){const opts=[];for(const c of f.hand){const ts=M.def(c).tg?f.alive():[null];for(const t of ts)if(f.can(c,t)==='ok')opts.push([score(f,c,t),c,t])}if(!opts.length)break;opts.sort((a,b)=>b[0]-a[0]);if(opts[0][0]<=.1)break;f.play(opts[0][1],opts[0][2]);await drain(f)}
    if(f.over)break;f.endTurn();await drain(f)}
  if(!f.over){f.over='stall'}return f}
const rank={R:5,U:3,C:2,N:3};
async function runOne(p,i){const run=M.newRun('sim'+i+'-'+p),st=new M.Study(D,mem(),sui(p));st.setStart(...(process.env.BEG?[0,0,0]:[46,8,5]));const log=[];st.seal(run);
  for(run.act=1;run.act<=3;run.act++){const sp=M.SPIRITS[run.act];M.heal(run,run.act===1?0:run.maxHp);const g=sp.gifts[Math.floor(Math.random()*3)];M.gainRelic(run,g);const m=M.makeMap(run);run.map=m;let pos=null;
    for(;;){const nx=M.mapNext(m);let n=nx[0]==='boss'?null:nx.slice().sort((a,b)=>w(b)-w(a))[0];function w(z){const h=run.hp/run.maxHp;return {enemy:2,event:2.5,elite:h>.72?4:-3,rest:h<.55?5:2,shop:run.gold>140?4:1.5,chest:3}[z.t]+Math.random()}
      let kind;if(!n)kind='boss';else{m.at=n;run.floor++;kind=n.t}
      if(kind==='event'){const u=M.unknown(run);if(u==='enemy')kind='enemy';else if(u==='shop')kind='shop';else if(u==='chest')kind='chest';else if(u==='wall'){run.gold+=30;const r=Math.random();if(r<.5)up(run);else cut(run);continue}else{const e=M.pickEvent(run);const uix={relic:async id=>M.gainRelic(run,id),cards:async l=>{pick(run,l,st)},up:async n=>{for(let k=0;k<n;k++)up(run)},cut:async()=>cut(run),dup:async()=>{},mark:async()=>{},trans:async()=>{},curse:id=>run.deck.push(M.mkCard(id)),potion:async id=>M.addPotion(run,id),quiz:async()=>Math.random()<p};const os=e.o.filter(o=>!o.can||o.can(run));const o=os[Math.floor(Math.random()*os.length)];await o.do(run,uix);continue}}
      if(kind==='rest'){if(run.hp<run.maxHp*.55&&!M.has(run,'coral'))M.heal(run,run.maxHp*.3);else up(run);M.heal(run,6);continue}
      if(kind==='shop'){const s=M.makeShop(run);if(run.gold>=s.cut){run.gold-=s.cut;run.removeCost+=25;cut(run)}for(const r of s.rel)if(run.gold>=r.p){run.gold-=r.p;M.gainRelic(run,r.id)}for(const c of s.cards)if(run.gold>=c.p&&rank[M.CARDS[c.c.id].r]>=3){run.gold-=c.p;add(run,c.c,st)}continue}
      if(kind==='chest'){M.gainRelic(run,M.rollRelic(run));M.gold(run,M.dice(run,'misc').int(42,53));continue}
      const enc=M.pickFight(run,kind);const h0=run.hp;const f=await fight(run,st,enc,kind,p);log.push([run.act,kind,enc.join('+'),h0-run.hp,f.turn,f.over]);
      if(f.over!=='win'){return {win:0,act:run.act,floor:run.floor,by:enc.join('+'),log,run,st}}
      const dg=M.dice(run,'misc');M.gold(run,kind==='boss'?100:kind==='elite'?dg.int(35,45):dg.int(10,20));if(kind==='elite')M.gainRelic(run,M.rollRelic(run));if(dg.next()*100<run.potChance){M.addPotion(run,M.rollPotion(run));run.potChance-=10}else run.potChance+=10;
      if(kind!=='boss'||run.act<3)pick(run,M.cardChoices(run,3,kind==='boss'?{rar:'R'}:{elite:kind==='elite'}),st);
      if(f.sDone.length){const cs=run.deck.filter(c=>M.canEnchant(c,f.sDone[0]));if(cs.length)cs.sort((a,b)=>rank2(b)-rank2(a))[0].en=f.sDone[0]}
      if(kind==='boss')break}}
  return {win:1,act:3,log,run,st}}
const rank2=c=>{const d=M.def(c);return (d.r==='B'?1:rank[d.r])+(d.d!=null||d.b!=null?1:0)+Math.random()};
function add(run,c,st){run.deck.push(c);c.w=st.give(run);}
function pick(run,l,st){const b=l.slice().sort((a,b)=>rank2(b)-rank2(a))[0];const n=run.deck.length;if(rank[M.CARDS[b.id].r]>=3||n<20)add(run,b,st)}
function up(run){const l=run.deck.filter(c=>!c.up&&M.def(c).u);if(l.length)l.sort((a,b)=>rank2(b)-rank2(a))[0].up=1}
function cut(run){const order=['worry','regret','debt','slash','guard'];for(const id of order){const i=run.deck.findIndex(c=>c.id===id);if(i>=0){run.deck.splice(i,1);return}}}
(async()=>{const R=[];for(let i=0;i<N;i++){try{R.push(await runOne(P,i))}catch(e){console.log('CRASH run',i,e.stack.split('\n').slice(0,4).join(' | '));process.exitCode=1}}
  const w=R.filter(r=>r.win).length;const die={};R.filter(r=>!r.win).forEach(r=>die[r.act]=(die[r.act]||0)+1);const by={};R.filter(r=>!r.win).forEach(r=>by[r.by]=(by[r.by]||0)+1);
  console.log(`answers right ${P}: ${N} runs, won ${w}, died in act`,die,by);
  const agg={};R.forEach(r=>r.log.forEach(([a,k,e,l,t,o])=>{const x=agg[a+' '+k+' '+e]=agg[a+' '+k+' '+e]||[0,0,0,0];x[0]++;x[1]+=l;x[2]+=t;if(o!=='win')x[3]++}));
  if(VERB)Object.keys(agg).sort().forEach(k=>{const x=agg[k];console.log(k.padEnd(34),'n',String(x[0]).padStart(3),'hp lost',(x[1]/x[0]).toFixed(1).padStart(5),'turns',(x[2]/x[0]).toFixed(1),'deaths',x[3])});
  const s=R.map(r=>r.run.stats);const av=f=>(s.reduce((a,x)=>a+f(x),0)/s.length).toFixed(1);console.log('per run: right',av(x=>x.right),'wrong',av(x=>x.wrong),'words won',av(x=>x.words),'turns',av(x=>x.turns),'fights',(R.reduce((a,r)=>a+r.log.length,0)/R.length).toFixed(1),'deck',(R.reduce((a,r)=>a+r.run.deck.length,0)/R.length).toFixed(1));
  const q=R[0].st;console.log('study after run 0',q.counts(),'today',q.S.d[q.today])})();
