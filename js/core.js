/* core.js: seeded dice, the run, and the fight engine. No page code in here, so it can be tested on its own. */
(function(R){
const MT=R.MT=R.MT||{};
/* ---------- seeded dice: one stream per system, so a shuffle never changes a shop ---------- */
const hash=s=>{let h=2166136261>>>0;for(const c of String(s)){h^=c.codePointAt(0);h=Math.imul(h,16777619)}return h>>>0};
class Rng{
  constructor(s){this.s=typeof s==='number'?s>>>0:hash(s)}
  next(){let t=this.s=(this.s+0x6D2B79F5)>>>0;t=Math.imul(t^t>>>15,t|1);t^=t+Math.imul(t^t>>>7,t|61);return((t^t>>>14)>>>0)/4294967296}
  int(a,b){return a+Math.floor(this.next()*(b-a+1))}
  chance(p){return this.next()<p}
  pick(a){return a[Math.floor(this.next()*a.length)]}
  shuffle(a){const b=a.slice();for(let i=b.length-1;i>0;i--){const j=Math.floor(this.next()*(i+1));[b[i],b[j]]=[b[j],b[i]]}return b}
  weighted(l){let t=0;for(const x of l)t+=x[1];let r=this.next()*t;for(const x of l){r-=x[1];if(r<0)return x[0]}return l[l.length-1][0]}
}
MT.hash=hash;MT.Rng=Rng;
const STREAMS=['map','card','relic','event','shop','fight','misc'];
let UID=1;const uid=()=>'c'+(UID++).toString(36)+Math.floor(Math.random()*1296).toString(36);
MT.uid=uid;

/* ---------- the run ---------- */
/* ---------- how hard the tower is: every level adds one rule to the ones before it. −1 is the gentle climb ---------- */
MT.LEVELS=[['보통','The normal climb'],['강적이 더 자주 나온다','More elites on the map'],['적의 체력이 10% 늘어난다','Enemies have 10% more HP'],['적의 공격이 10% 강해진다','Enemies hit 10% harder'],['건전지를 25% 적게 얻는다','You find 25% fewer batteries'],['덱에 걱정 1장을 넣고 시작한다','You start with a Worry in your deck'],['강적이 10% 더 강해진다','Elites get 10% more HP and hit 10% harder'],['쉴 때 체력을 덜 회복한다','Resting heals 22% of your HP instead of 30%'],['막이 바뀔 때 잃은 체력의 80%만 돌아온다','Between acts only 80% of your lost HP comes back'],['우두머리가 10% 더 강해진다','Bosses get 10% more HP and hit 10% harder'],['모든 적이 힘을 1 가지고 싸운다','Every enemy starts with 1 Strength']];
MT.EASY=['쉬움','The easy climb: enemies hit 25% softer'];
MT.restHeal=run=>Math.floor(run.maxHp*((run.stage||0)>=7?.22:.3))+(MT.has(run,'scarf')?12:0);
MT.actHeal=run=>MT.heal(run,Math.ceil((run.maxHp-run.hp)*((run.stage||0)>=8?.8:1)));
MT.lootGold=(run,n)=>(run.stage||0)>=4?Math.round(n*.75):n;
MT.newRun=(seed,o)=>{
  const run={v:1,seed:String(seed),act:1,floor:0,hp:70,maxHp:70,gold:99,deck:[],relics:[],potions:[null,null,null],rng:{},pity:-2,potChance:40,removeCost:75,removed:0,
    seen:{fights:[],elites:[],events:[]},stats:{right:0,wrong:0,fights:0,elites:0,bosses:0,words:0,dmg:0,turns:0,time:0},stage:(o&&o.stage)||0,at:'start',started:Date.now()};
  STREAMS.forEach(k=>run.rng[k]=hash(seed+'|'+k));
  for(const id of MT.STARTER)run.deck.push(MT.mkCard(id));if(run.stage>=5)run.deck.push(MT.mkCard('worry'));
  const bossRng=new Rng(seed+'|boss');run.bosses=[1,2,3].map(a=>bossRng.pick(MT.ENC[a].boss));
  MT.gainRelic(run,'knife',1);
  return run};
/* a dice stream that remembers where it stopped, stored inside the run */
MT.dice=(run,k)=>{const r=new Rng(run.rng[k]);const wrap={};for(const m of ['next','int','chance','pick','shuffle','weighted'])wrap[m]=(...a)=>{const v=r[m](...a);run.rng[k]=r.s;return v};return wrap};
MT.mkCard=(id,up)=>({u:uid(),id,up:up?1:0,en:null,w:null,wc:0,lv:0});
MT.def=c=>MT.CARDS[c.id];
/* a number printed on a card, with its upgrade */
MT.val=(c,k)=>{const d=MT.def(c);return c.up&&d.u&&d.u[k]!=null?d.u[k]:d[k]};
MT.WORD={d:6,n:0};
MT.cost=c=>{const v=MT.val(c,'c');return v};
MT.has=(run,id)=>run.relics.some(r=>r.id===id);
MT.gainRelic=(run,id,quiet)=>{if(MT.has(run,id))return;const r={id,n:0};run.relics.push(r);const d=MT.RELICS[id];if(d.get)d.get(run,r);if(!quiet)run.stats.relics=(run.stats.relics||0)+1};
MT.heal=(run,n)=>{const b=run.hp;run.hp=Math.min(run.maxHp,run.hp+Math.max(0,Math.floor(n)));return run.hp-b};
MT.hurtRun=(run,n)=>{run.hp=Math.max(1,run.hp-n)};
MT.addMax=(run,n)=>{run.maxHp=Math.max(1,run.maxHp+n);if(n>0)run.hp+=n;run.hp=Math.min(run.hp,run.maxHp)};
MT.potSlots=run=>run.potions.length;
MT.addPotion=(run,id)=>{const i=run.potions.indexOf(null);if(i<0)return false;run.potions[i]=id;return true};

/* ---------- rewards ---------- */
MT.rollCard=(run,o)=>{o=o||{};const d=MT.dice(run,'card');let rar=o.rar;if(!rar){const p=d.next()*100;const rare=(o.elite?10:3)+run.pity;rar=p<rare?'R':p<rare+(o.elite?40:37)?'U':'C';if(!o.keepPity){if(rar==='R')run.pity=-3;else if(rar==='C')run.pity=Math.min(30,run.pity+1)}}
  const locked=MT.lockedCards?MT.lockedCards():null;
  let pool=Object.keys(MT.CARDS).filter(id=>{const c=MT.CARDS[id];return c.r===rar&&!c.neutral&&!(o.not||[]).includes(id)&&(!o.type||c.t===o.type)&&!(locked&&locked.has(id))});
  if(!pool.length)pool=Object.keys(MT.CARDS).filter(id=>MT.CARDS[id].r==='C'&&!MT.CARDS[id].neutral);return d.pick(pool)};
MT.cardChoices=(run,n,o)=>{const out=[];while(out.length<n){const id=MT.rollCard(run,{...(o||{}),not:out});if(!out.includes(id))out.push(id)}const d=MT.dice(run,'card');return out.map(id=>{const c=MT.mkCard(id);if(MT.CARDS[id].r!=='R'&&d.chance((run.act-1)*.2))c.up=1;return c})};
MT.rollRelic=(run,tier)=>{const d=MT.dice(run,'relic');const t=tier||d.weighted([['C',50],['U',33],['R',17]]);const locked=MT.lockedRelics?MT.lockedRelics():null;
  for(const k of [t,'U','C','R']){const p=Object.keys(MT.RELICS).filter(id=>MT.RELICS[id].r===k&&!MT.has(run,id)&&!(locked&&locked.has(id)));if(p.length)return d.pick(p)}return 'ricecake'};
MT.rollPotion=(run,not)=>MT.dice(run,'relic').weighted(Object.keys(MT.POTIONS).filter(id=>id!==not).map(id=>[id,{C:6,U:4,R:2}[MT.POTIONS[id].r]||6]));
/* how many cards a reward shows */
MT.nCards=run=>3+(MT.has(run,'glasses')?1:0);
/* three of the five things the helper of this act could give; on the very first climb the old man brings his three axes */
MT.giftsOf=run=>{const g=run.gf=run.gf||{};if(!g[run.act]){const l=MT.SPIRITS[run.act].gifts;g[run.act]=run.first&&run.act===1?l.slice(0,3):MT.dice(run,'relic').shuffle(l).slice(0,3).sort((a,b)=>l.indexOf(a)-l.indexOf(b))}return g[run.act]};
/* a rest site: some relics notice that you came by */
MT.onRest=run=>{for(const r of run.relics){const f=MT.RELICS[r.id].onRest;if(f)f(run,r)}};
/* every Slash and Block becomes another card and keeps its word */
MT.reknit=run=>{const out=[];run.deck.forEach((c,i)=>{if(c.id!=='slash'&&c.id!=='guard')return;const k=MT.mkCard(MT.rollCard(run,{keepPity:1}));k.w=c.w;k.lv=c.lv;k.up=MT.def(k).u?1:0;if(c.en&&MT.canEnchant&&MT.canEnchant(k,c.en))k.en=c.en;run.deck[i]=k;out.push(k)});return out};
/* rooms of the next floor that no path leads to: the cable car goes there */
MT.mapRide=run=>{const m=run.map,r=run.relics.find(x=>x.id==='ticket');if(!m||!m.at||!r||!(r.n>0)||m.at.y>=MT.ROWS-1)return [];return m.rows[m.at.y+1].filter(n=>n&&!m.at.to.includes(n.x))};

/* ---------- the fight ---------- */
const NOUI={fx(){return Promise.resolve()},choose(o){const l=o.list.slice();return Promise.resolve(l.slice(0,o.min==null?o.n:Math.max(o.min,Math.min(o.n,l.length))))},ask(){return Promise.resolve(null)},option(){return Promise.resolve(0)}};
class Fight{
  constructor(run,enc,o){o=o||{};this.run=run;this.ui=o.ui||NOUI;this.study=o.study||null;this.kind=o.kind||'enemy';this.d=MT.dice(run,'fight');
    this.P={me:1,name:'me',pw:{},block:0};this.E=[];this.hand=[];this.draw=[];this.disc=[];this.gone=[];this.turn=0;this.en=0;this.maxEn=3;this.imp=0;this.q=[];this.busy=false;this.over=null;
    this.t={played:0,atk:0,skill:0,types:0,right:0,lost:0,words:0,dealt:0,disc:0};this.tot={right:0,words:0,types:0,lostHp:0,played:0,hitOnce:0,disc:0};this.next={en:0,draw:0,block:0};this.last=null;
    enc.forEach(id=>this.spawn(id,1))}
  get hp(){return this.run.hp}
  alive(){return this.E.filter(e=>e.hp>0&&!e.fled)}
  /* everything the player does goes through one line, so effects never run over each other */
  push(f){this.q.push(f);return this.pump()}
  async pump(){if(this.busy)return;this.busy=true;try{while(this.q.length&&!this.over)await this.q.shift()()}finally{this.busy=false}if(!this.over)this.ui.fx('idle',{})}
  /* a relic that does something is seen doing it: the first thing it causes brings up its picture */
  fx(n,d){const r=this.src;if(r&&n!=='relic'){this.src=null;this.ui.fx('relic',{id:r})}return this.ui.fx(n,d||{})||Promise.resolve()}
  /* hooks: relics, then powers on you, then powers and traits on enemies, then cards in hand */
  async emit(h,a){for(const r of this.run.relics.slice()){const f=MT.RELICS[r.id][h];if(f){this.src=r.id;await f(this,r,a||{});this.src=null}}
    for(const k of Object.keys(this.P.pw)){const f=MT.POWERS[k]&&MT.POWERS[k][h];if(f&&this.P.pw[k])await f(this,this.P,a||{},this.P.pw[k])}
    for(const e of this.E.slice()){if(e.hp<=0&&h!=='onEnemyDeath')continue;for(const k of Object.keys(e.pw)){const f=MT.POWERS[k]&&MT.POWERS[k]['e_'+h];if(f&&e.pw[k])await f(this,e,a||{},e.pw[k])}const t=e.def[h];if(t)await t(this,e,a||{})}
    if(h==='onTurnEnd')for(const c of this.hand.slice()){const f=MT.def(c).held;if(f)await f(this,c)}}
  mod(h,v,a,say){for(const r of this.run.relics){const f=MT.RELICS[r.id][h];if(f){const w=f(this,r,v,a);if(say&&w!==v)this.ui.fx('relic',{id:r.id});v=w}}for(const k in this.P.pw){const f=MT.POWERS[k]&&MT.POWERS[k][h];if(f)v=f(this,this.P,v,a,this.P.pw[k])}return v}

  spawn(id,quiet,at){const def=MT.ENEMIES[id];const lo=def.hp[0],hi=def.hp[1];let hp=this.d.int(lo,hi);const s=this.run.stage||0;hp=Math.round(hp*(s>=2?1.1:1)*((s>=6&&this.kind==='elite')||(s>=9&&this.kind==='boss')?1.1:1));
    const e={uid:'e'+(this.eid=(this.eid||0)+1),id,def,hp,maxHp:hp,block:0,pw:{...(def.pw||{})},n:0,mem:{},hist:[],hits:0};if(s>=10)e.pw.str=(e.pw.str||0)+1;if(at==null)this.E.push(e);else this.E.splice(at,0,e);if(def.init)def.init(this,e);if(!quiet){this.plan(e);this.fx('spawn',{e})}return e}
  plan(e){const id=e.def.ai(this,e);e.move=id;e.hist.push(id);const m=e.def.moves[id];e.int={...m,id};if(m.setup)m.setup(this,e)}
  intentDmg(e){const m=e.int;if(!m||m.d==null)return null;const base=typeof m.d==='function'?m.d(this,e):m.d;return {n:this.calcE(e,base),h:typeof m.h==='function'?m.h(this,e):(m.h||1)}}
  calcE(e,base){const s=this.run.stage||0;let n=base*(s<0?.75:s>=3?1.1:1)*((s>=6&&this.kind==='elite')||(s>=9&&this.kind==='boss')?1.1:1)+(e.pw.str||0);if(e.pw.weak)n*=.75;if(this.P.pw.vuln)n*=1.5;if(e.half)n*=.5;return Math.max(0,Math.floor(n))}

  async start(){const r=this.run;this.maxEn=3+(r.relics.reduce((s,x)=>s+(MT.RELICS[x.id].en||0),0));
    const deck=this.d.shuffle(r.deck.map(c=>({...c,src:c,g:0,k:0})));const first=deck.filter(c=>this.innate(c)),rest=deck.filter(c=>!this.innate(c));this.draw=rest.concat(first);
    await this.fx('battle',{});for(const e of this.E)this.plan(e);await this.emit('onStart');await this.turnStart()}
  innate(c){return MT.def(c).innate||(MT.val(c,'innate'))||c.en==='b2g5'}

  /* ---------- turns ---------- */
  async turnStart(){if(this.over)return;this.turn++;this.run.stats.turns++;this.phase='me';this.lastBig=this.lastHit||0;this.lastHit=0;this.E.forEach(e=>{e.turnDmg=0;e.half=0});this.t={played:0,atk:0,skill:0,types:0,right:0,lost:this.t.lostNow||0,words:0,dealt:0,lostNow:0,disc:0};
    const keep=this.mod('keepBlock',0,{});this.P.block=Math.min(this.P.block,this.P.pw.wall?999:keep);
    this.en=this.maxEn+this.next.en+(this.saved||0);this.saved=0;const extra=this.next.draw;if(this.next.block)await this.block(this.next.block,{raw:1});this.next={en:0,draw:0,block:0};
    await this.fx('turn',{me:1,n:this.turn});if(this.study)this.study.turn(this);
    await this.drawN(Math.max(0,this.mod('drawCount',5,{},1)+extra-(this.P.pw.grab||0)));if(this.P.pw.grab)this.setPow(this.P,'grab',0);
    await this.emit('onTurnStart');if(this.over)return;this.ready=true;this.fx('ready',{})}
  endTurn(){if(this.phase!=='me'||!this.ready||this.over)return;this.ready=false;return this.push(()=>this.finishTurn())}
  async finishTurn(){this.phase='foe';await this.emit('onTurnEnd');if(this.over)return;for(const l of [this.hand,this.disc,this.draw])for(const c of l)if(c.free)delete c.free;/* “costs 0 this turn” ends here */
    const kept=[],out=[];for(const c of this.hand){if(this.keeps(c)||(this.t.keepAll&&!MT.def(c).eth&&!c.eth))kept.push(c);else out.push(c)}
    {const h=kept.map(c=>this.holds(c)).find(Boolean);if(h)this.ui.fx('relic',{id:h})}for(const c of kept){c.keep=0;if(c.en==='b2g15'&&!c.almost){c.almost=1;c.k-=1}}
    this.hand=kept;for(const c of out){if(MT.def(c).eth||c.eth){this.gone.push(c)}else this.disc.push(c)}if(out.length)await this.fx('discardHand',{cards:out});
    /* what is already on you runs down after the enemies have acted; what they add now stays whole for your next turn */
    const had=['weak','vuln','frail','fog'].filter(k=>this.P.pw[k]);await this.fx('turn',{me:0});
    for(const e of this.alive()){if(!e.pw.stay)e.block=0}
    for(const e of this.alive()){if(this.over)return;await this.soak(e);if(this.over)return;if(e.hp<=0)continue;if(e.pw.stun){this.setPow(e,'stun',0);await this.fx('say',{e,k:'기절',e2:'Stunned'});this.after(e);continue}
      await this.act(e);if(this.over)return;this.after(e)}
    for(const k of had)if(this.P.pw[k])this.setPow(this.P,k,this.P.pw[k]-1);if(this.P.pw.strdown){this.setPow(this.P,'str',(this.P.pw.str||0)+this.P.pw.strdown);this.setPow(this.P,'strdown',0)}
    for(const e of this.alive())this.plan(e);
    await this.emit('onRoundEnd');if(this.over)return;await this.turnStart()}
  /* ink soaks in at the start of its owner's turn */
  async soak(e){const n=e.pw.ink||0;if(n<=0)return;await this.fx('soak',{e,n});await this.hurt(e,n,{pierce:1,ink:1});if(e.hp>0&&(e.pw.ink||0)>0)this.setPow(e,'ink',e.pw.ink-1)}
  keeps(c){return c.keep||MT.val(c,'ret')||c.en==='b1g24'||(c.en==='b2g15'&&!c.almost)||!!this.holds(c)}
  holds(c){for(const r of this.run.relics){const f=MT.RELICS[r.id].keeps;if(f&&f(this,c))return r.id}return null}
  after(e){this.tick(e)}
  tick(x){for(const k of ['weak','vuln','frail','fog'])if(x.pw[k])this.setPow(x,k,x.pw[k]-1);if(x.pw.regen&&x!==this.P){this.healE(x,x.pw.regen);this.setPow(x,'regen',x.pw.regen-1)}if(x.pw.strdown){this.setPow(x,'str',(x.pw.str||0)+x.pw.strdown);this.setPow(x,'strdown',0)}}
  async act(e){const m=e.int;await this.fx('enemyAct',{e,m});if(m.d!=null){const h=this.intentDmg(e).h;for(let i=0;i<h&&!this.over&&e.hp>0;i++){const base=typeof m.d==='function'?m.d(this,e):m.d;await this.hitMe(e,this.calcE(e,base),{i,h})}}
    if(this.over)return;if(m.b){e.block+=m.b;await this.fx('eblock',{e,n:m.b})}if(m.run)await m.run(this,e);e.n++}

  /* ---------- damage ---------- */
  bonus(c,k){let n=(c.lv||0)*2+(c.g||0);const f=MT.ENCHANT&&c.en&&MT.ENCHANT[c.en];if(f&&f.plus)n+=f.plus(this,c,this.aim);const h=MT.val(c,'h')||1;return h>1&&k==='d'?Math.ceil(n/2):n}
  num(c,k,t){const v=MT.val(c,k);if(v==null)return 0;if(k!=='d'&&k!=='b')return v;this.aim=t||null;let n=v+this.bonus(c,k);const dd=MT.def(c);if(k==='d'&&dd.base)n+=dd.base(this,c,t);const imp=c.hot||this.wouldImp(c);const m=imp?(this.P.pw.sure?2:1.5):1;
    if(k==='d'){n=this.mod('cardDmg',n+(this.P.pw.str||0),{c,t});n*=m;if(this.P.pw.weak&&c.en!=='b2g3')n*=.75;if(t&&t.pw.vuln)n*=1.5;if(t&&t.def.modIn)n=t.def.modIn(this,t,n,c)}
    else{n=n+(this.P.pw.dex||0);n*=m;if(this.P.pw.frail&&c.en!=='b2g3')n*=.75}return Math.max(0,Math.floor(n))}
  wouldImp(c){return !c.res&&this.imp>0&&(MT.val(c,'d')!=null||MT.val(c,'b')!=null)&&!MT.def(c).noimp}
  async hit(c,t,o){o=o||{};if(!t||t.hp<=0||this.over)return 0;let n;if(o.n!=null){n=o.n}else{n=this.num(c,'d',t)}if(o.add)n+=o.add;return this.hurt(t,n,{c,atk:1,pierce:c&&c.en==='b2g24',i:o.i||0,...o})}
  async hits(c,t,h,o){for(let i=0;i<h;i++){if(!t||t.hp<=0)break;await this.hit(c,t,{...(o||{}),i})}}
  async all(c,o){for(const e of this.alive())await this.hit(c,e,o)}
  async hurt(t,n,o){o=o||{};if(t.hp<=0)return 0;let b=0;if(!o.pierce){b=Math.min(t.block,n);t.block-=b}let real=Math.min(t.hp,n-b);let gate=0;if(t.def.gates&&(t.gi||0)<t.def.gates.length){const g=Math.ceil(t.maxHp*t.def.gates[t.gi||0]);if(t.hp-real<=g){real=Math.max(0,t.hp-g);gate=1}}t.hp-=real;if(o.atk)t.hits++;this.t.dealt+=real;this.run.stats.dmg+=real;t.turnDmg=(t.turnDmg||0)+real;
    await this.fx('hit',{t,n:n-b,b,o});if(o.atk){this.lastHit=Math.max(this.lastHit||0,n)}
    if(gate){t.gi=(t.gi||0)+1;await this.gate(t)}if(real>0&&t.def.onHurt)await t.def.onHurt(this,t,real,o);if(o.atk&&t.pw.thorns&&!this.over)await this.loseHp(t.pw.thorns,{thorn:1});
    if(t.hp<=0)await this.die(t);return real}
  async gate(t){await this.fx('gate',{t});const r=this.study?await this.study.exam(this,t):'right';if(this.over)return;if(r==='right'){this.setPow(t,'stun',1);t.block=0;await this.imprint(2);await this.right('exam')}else{await this.pow(t,'str',2);t.block+=12;await this.fx('eblock',{e:t,n:12});await this.wrong()}if(t.def.onGate)await t.def.onGate(this,t,r)}
  async die(t){if(t.dead)return;if(t.def.phase&&await t.def.phase(this,t))return;t.dead=1;t.hp=0;await this.fx('die',{t});if(t.def.onDeath)await t.def.onDeath(this,t);await this.emit('onEnemyDeath',{t});if(!this.alive().filter(e=>!e.def.minion).length){for(const e of this.alive()){e.hp=0;e.dead=1;await this.fx('die',{t:e})}await this.win()}}
  async win(){if(this.over)return;this.over='win';this.q=[];await this.emit('onWin');await this.fx('win',{})}
  /* the hero runs: the fight is over and nothing is won */
  async escape(){if(this.over)return;this.over='ran';this.q=[];await this.fx('ran',{})}
  async flee(e){e.fled=1;await this.fx('flee',{e});if(!this.alive().length)await this.win()}
  async hitMe(e,n,o){if(this.over)return;n=this.mod('hurtMe',n,{e});if(this.P.pw.slip){this.setPow(this.P,'slip',this.P.pw.slip-1);await this.fx('miss',{e});return}const b=Math.min(this.P.block,n);this.P.block-=b;const real=this.mod('loseCap',n-b,{},1);await this.fx('hitMe',{e,n:real,b,o});
    if(real>0){await this.loseHp(real,{e,shown:1})}if(this.over)return;
    const th=(this.P.pw.thorns||0)+(this.P.pw.trap||0);if(th&&e&&e.hp>0)await this.hurt(e,th,{});if(real>0&&e&&e.hp>0)await this.emit('onHurtMe',{e,n:real});
    if(real>0)for(const c of this.disc.slice())if(c.en==='b1g23'&&this.hand.length<10){this.disc.splice(this.disc.indexOf(c),1);this.hand.push(c);await this.fx('toHand',{cards:[c]})}}
  async loseHp(n,o){o=o||{};n=this.mod('loseCap',n,{},1);if(n<=0||this.over)return;this.run.hp=Math.max(0,this.run.hp-n);this.t.lostNow=(this.t.lostNow||0)+n;this.tot.lostHp+=n;this.tot.hitOnce=1;if(!o.shown)await this.fx('lose',{n});
    if(this.run.hp<=0){const saved=this.mod('onDying',false,{});if(saved){await this.fx('saved',{k:saved});return}this.over='lose';this.q=[];await this.fx('lose_fight',{})}}
  async heal(n){const v=MT.heal(this.run,n);if(v)await this.fx('heal',{n:v})}
  healE(e,n){const v=Math.min(e.maxHp-e.hp,n);e.hp+=v;if(v)this.fx('healE',{e,n:v})}

  /* ---------- block, powers, energy ---------- */
  async block(n,o){o=o||{};if(!o.raw){n+=(this.P.pw.dex||0);if(this.P.pw.frail)n*=.75}n=Math.max(0,Math.floor(n));if(!n)return;this.P.block=Math.min(999,this.P.block+n);await this.fx('block',{n});await this.emit('onBlock',{n})}
  async cardBlock(c,o){const n=o&&o.n!=null?o.n:this.num(c,'b');this.P.block=Math.min(999,this.P.block+n);await this.fx('block',{n});await this.emit('onBlock',{n})}
  setPow(x,k,n){if(!n)delete x.pw[k];else x.pw[k]=n;this.fx('pow',{x,k,n,quiet:1})}
  async pow(x,k,n){if(!x||(x!==this.P&&x.hp<=0))return;const d=MT.POWERS[k];const bad=d.bad?(n>0):(k==='str'||k==='dex')&&n<0;if(bad&&x===this.P&&this.mod('ward',false,{k})){await this.fx('ward',{});return}if(bad&&x!==this.P&&x.pw.ward){this.setPow(x,'ward',x.pw.ward-1);await this.fx('say',{e:x,k:'막음',e2:'Resisted'});return}
    if(k==='ink'&&x!==this.P)n=this.mod('inkUp',n,{x},1);x.pw[k]=(x.pw[k]||0)+n;if(!x.pw[k])delete x.pw[k];await this.fx('pow',{x,k,n});if(x!==this.P&&bad)await this.emit('onDebuff',{x,k,n})}
  async powAll(k,n){for(const e of this.alive())await this.pow(e,k,n)}
  energy(n){this.en=Math.max(0,this.en+n);this.fx('energy',{n})}
  async imprint(n){this.imp=Math.min(9,this.imp+n);await this.fx('imprint',{n})}

  /* ---------- cards ---------- */
  async drawN(n){const got=[];for(let i=0;i<n;i++){if(this.P.pw.nodraw)break;if(this.hand.length>=10)break;if(!await this.refill())break;const c=this.draw.pop();this.hand.push(c);got.push(c);if(this.study)this.study.drew(this,c);await this.fx('draw',{cards:[c],i});if(c.en==='b1g9')await this.block(3,{raw:1});const od=MT.def(c).onDraw;if(od)await od(this,c);if('XC'.includes(MT.def(c).t))await this.emit('onJunk',{c})}return got}
  async refill(){if(this.draw.length)return true;if(!this.disc.length)return false;this.draw=this.d.shuffle(this.disc);this.disc=[];await this.fx('shuffle',{n:this.draw.length});await this.emit('onShuffle',{});return this.draw.length>0}
  /* the top cards of the pile play themselves */
  async runTop(n){for(let i=0;i<n&&!this.over;i++){if(!await this.refill())break;const c=this.draw.pop(),d=MT.def(c);if(d.un||(d.need&&!d.need(this,c))||!this.alive().length){this.disc.push(c);await this.fx('auto',{c,no:1});continue}await this.fx('auto',{c});c.x=MT.val(c,'c')==='X'?this.en:0;await this.resolve(c,d.tg?this.d.pick(this.alive()):null,0,1)}}
  async add(id,where,n,o){const out=[];for(let i=0;i<(n||1);i++){const c={...MT.mkCard(id,o&&o.up),g:0,k:0,temp:1,...(o&&o.set||{})};if(where==='hand'&&this.hand.length>=10)where='disc';if(where==='draw')this.draw.splice(this.d.int(0,this.draw.length),0,c);else this[where].push(c);out.push(c)}await this.fx('add',{cards:out,where});return out}
  async exhaust(c,from){const L=from||(this.hand.includes(c)?this.hand:this.disc.includes(c)?this.disc:this.draw);const i=L.indexOf(c);if(i>=0)L.splice(i,1);this.gone.push(c);await this.fx('exhaust',{c});await this.emit('onExhaust',{c})}
  async discard(c){const i=this.hand.indexOf(c);if(i>=0)this.hand.splice(i,1);this.disc.push(c);await this.fx('discard',{c});this.t.disc++;this.tot.disc++;await this.emit('onDiscard',{c});if(!this.over&&this.phase==='me'&&this.sneaky(c))await this.sneak(c)}
  /* 몰래: thrown away on your turn, it plays itself for free */
  sneaky(c){const d=MT.def(c);return !!((d.sly||this.P.pw.freed)&&!d.un&&!d.token)}
  async sneak(c){const d=MT.def(c),i=this.disc.indexOf(c);if(i<0||!this.alive().length||(d.need&&!d.need(this,c)))return;this.disc.splice(i,1);await this.fx('sneak',{c});c.x=0;await this.resolve(c,d.tg?this.d.pick(this.alive()):null,0,1)}
  costOf(c){const d=MT.def(c);let v=MT.val(c,'c');if(v==='X')return 'X';if(v==null||v<0)return v;if(c.free)return 0;if(c.en==='b1g20')return 0;if(c.en==='b2g7'&&v>1)v=1;if(c.en==='b2g4')v-=Math.floor((c.uses||0)/2);if(d.cheap)v-=d.cheap(this,c);v+=c.k||0;return Math.max(0,v)}
  can(c,t){const d=MT.def(c);if(this.over||this.phase!=='me'||!this.ready)return '';if(d.un)return 'un';const lim=this.limit();if(lim&&this.t.played>=lim)return 'breath';const k=this.costOf(c);if(k!=='X'&&k>this.en&&!(c.en==='b1g21'&&this.run.hp>(k-this.en)*2))return 'energy';if(d.need&&!d.need(this,c))return 'need';return 'ok'}
  limit(){for(const r of this.run.relics){const m=MT.RELICS[r.id].max;if(m)return m}return 0}
  needsTarget(c){return !!MT.def(c).tg}
  play(c,t){if(this.can(c,t)!=='ok')return false;const d=MT.def(c);if(d.tg&&(!t||t.hp<=0)){const a=this.alive();if(a.length===1)t=a[0];else return false}
    const i=this.hand.indexOf(c);if(i<0)return false;this.hand.splice(i,1);let k=this.costOf(c),x=0;if(k==='X'){x=this.en;k=this.en}let pay=0;if(k>this.en){pay=(k-this.en)*2;k=this.en}this.en-=k;c.x=x;this.fx('picked',{c,t});this.push(()=>this.resolve(c,t,pay));return true}
  async resolve(c,t,pay,sly){const d=MT.def(c);if(d.tg&&(!t||t.hp<=0)){t=this.alive()[0];if(!t)return}
    c.res=1;c.hot=0;await this.fx('played',{c,t});if(pay)await this.loseHp(pay);if(c.en==='b1g20')await this.loseHp(3);if(this.over)return;
    /* the word on the card: right answer makes this card stronger */
    if(this.study&&!c.temp&&!sly){const r=await this.study.word(this,c);if(r==='right'||r==='met'){c.hot=1;if(r==='right')await this.right(1)}else if(r==='wrong')await this.wrong()}
    const uses=(MT.val(c,'d')!=null||MT.val(c,'b')!=null)&&!d.noimp&&!sly;if(!c.hot&&uses&&this.imp>0){c.hot=1;if(!this.mod('freeImp',false,{c})){this.imp--;this.fx('imprint',{n:-1})}}
    this.t.played++;this.tot.played++;if(d.t==='A')this.t.atk++;if(d.t==='S')this.t.skill++;
    let times=1+(MT.val(c,'rep')||0);if(this.P.pw.twice){times++;this.setPow(this.P,'twice',this.P.pw.twice-1)}if(c.en==='b2g22'&&this.d.chance(.35))times++;times=this.mod('replay',times,{c});
    if((d.t==='A'||d.t==='S')&&c.id!=='memory'&&!d.token)this.last={c,t};
    for(let i=0;i<times&&!this.over;i++){if(d.tg&&t.hp<=0){t=this.alive()[0];if(!t)break}if(i)await this.fx('again',{c,t});await d.play(this,c,t,i);const f=c.en&&MT.ENCHANT[c.en];if(f&&f.run&&!this.over)await f.run(this,c,t)}
    c.uses=(c.uses||0)+1;if(this.over){return}
    await this.emit('onPlay',{c,t});if(c.en==='b2g13')await this.emit('onPlay',{c,t,twice:1});
    const hot=c.hot;c.res=0;c.hot=0;if(d.t==='P'){await this.fx('gone',{c,power:1})}else if(MT.val(c,'ex')||d.token||c.en==='b2g19'||c.ex1){this.gone.push(c);await this.fx('gone',{c});await this.emit('onExhaust',{c})}else{this.disc.push(c);await this.fx('toDiscard',{c})}
    if(!this.over&&!this.alive().length)await this.win()}
  async usePotion(i,t){const id=this.run.potions[i];if(!id||this.over)return;const p=MT.POTIONS[id];if(p.can&&!p.can(this))return;if(p.tg&&!t){const a=this.alive();if(a.length===1)t=a[0];else return}this.run.potions[i]=null;return this.push(async()=>{await this.fx('potion',{id,t});await p.use(this,t);await this.emit('onPotion',{id});if(!this.over&&!this.alive().length)await this.win()})}
  choose(o){return this.ui.choose(o)}

  /* ---------- letters: two or three glass letters that spell a real word: MT.WORD.d damage to everyone, MT.WORD.n cards ---------- */
  async types(n){for(const k of n===4?[2,2]:n>4?[3,n-3]:[n]){const w=this.study&&k>1?this.study.spell(k):null;const syl=w?w.syl:null,g='s'+(this.sg=(this.sg||0)+1);for(let i=0;i<k;i++)await this.add('type','hand',1,{set:{syl:syl?syl[i]:this.d.pick([...'글말뜻힘꿈빛길집']),sw:w,si:i,sg:g,sn:w?w.syl.length:0}})}}
  async typed(c){this.t.types++;this.tot.types++;const s=this.spelling=this.spelling&&this.spelling.g===c.sg?this.spelling:{g:c.sg,at:0};if(c.sw&&c.si===s.at){s.at++;if(s.at===c.sn){this.spelling=null;this.t.words++;this.tot.words++;await this.fx('spelled',{w:c.sw});if(this.study)this.study.spelled(c.sw,true);const n=MT.WORD.d+(this.P.pw.trad||0);for(const e of this.alive())await this.hurt(e,n,{});await this.emit('onWord',{});if(!this.over&&MT.WORD.n)await this.drawN(MT.WORD.n)}}else if(c.sw){if(this.study&&s.at!==-1)this.study.spelled(c.sw,false);s.at=-1}}

  /* ---------- answers ---------- */
  async right(kind){this.t.right++;this.tot.right++;this.run.stats.right++;await this.emit('onRight',{kind})}
  async wrong(){this.run.stats.wrong++;await this.emit('onWrong',{})}
}
MT.Fight=Fight;MT.NOUI=NOUI;
})(typeof window!=='undefined'?window:globalThis);
