// things_test.js: every new relic and everyday good does exactly what its text says
const J=process.env.APP||'/home/claude/g/app/js/';for(const f of ['core','cards','foes','items','study','map'])require(J+f+'.js');const M=globalThis.MT;
let bad=0,n=0;const ok=(k,a,b)=>{n++;if(JSON.stringify(a)!==JSON.stringify(b)){bad++;console.log('FAIL',k,'got',JSON.stringify(a),'want',JSON.stringify(b))}};
const log=[];const UI=o=>({fx(k,d){log.push([k,d]);return Promise.resolve()},option(){return Promise.resolve(0)},ask(){return Promise.resolve(null)},choose(q){return Promise.resolve(o&&o.choose?o.choose(q):q.list.slice(0,q.min==null?q.n:q.min))}});
let sd=0;const run=(rel,o)=>{const r=M.newRun('t'+(++sd));r.relics=[];for(const id of rel||[])M.gainRelic(r,id);r.hp=(o&&o.hp)||70;return r};
const fight=async(r,o)=>{o=o||{};if(o.deck)r.deck=o.deck.map(x=>typeof x==='string'?M.mkCard(x):x);const f=new M.Fight(r,o.enc||['soldier'],{ui:UI(o),kind:o.kind});log.length=0;await f.start();await f.pump();return f};
const go=async f=>{let i=0;while(f.busy&&i++<5000)await Promise.resolve()};
const play=async(f,id,t)=>{const c=f.hand.find(x=>x.id===id);if(!c)throw new Error('no '+id+' in '+f.hand.map(x=>x.id));const r=f.play(c,t||f.alive()[0]);await go(f);return r};
const end=async f=>{f.endTurn();await go(f)};const pot=async(f,id,t)=>{f.run.potions[0]=id;await f.usePotion(0,t||null);await go(f)};
const S=(a,b)=>Array(a).fill('slash').concat(Array(b||0).fill('guard'));
(async()=>{let f,r;
// relics
r=run(['chair']);f=await fight(r,{deck:S(5,5)});ok('chair t1',f.P.block,0);f.E[0].pw.stun=1;await end(f);ok('chair t2',f.P.block,14);f.E[0].pw.stun=1;await end(f);ok('chair t3',f.P.block,0);
r=run(['bike']);r.relics[0].n=4;f=await fight(r,{deck:S(10)});f.E[0].hp=f.E[0].maxHp=400;await play(f,'slash');ok('bike 5',[f.en,r.relics[0].n],[2,5]);await play(f,'slash');ok('bike 6',[f.en,r.relics[0].n],[2,0]);
r=run(['pillow']);M.onRest(r);f=await fight(r,{deck:S(5,5)});ok('pillow',[f.en,f.hand.length,r.relics[0].n],[5,7,0]);f=await fight(r,{deck:S(5,5)});ok('pillow used up',f.en,3);
r=run(['ring'],{hp:34});f=await fight(r,{deck:S(10)});ok('ring low',f.num(f.hand[0],'d',f.E[0]),9);r.hp=35;ok('ring half',f.num(f.hand[0],'d',f.E[0]),6);
r=run(['clock']);f=await fight(r,{deck:S(10,10)});f.E[0].pw.stun=1;await end(f);ok('clock',f.hand.length,7);f.E[0].hp=f.E[0].maxHp=900;f.en=9;for(let i=0;i<4;i++)await play(f,f.hand[0].id);f.E[0].pw.stun=1;await end(f);ok('clock after 4',f.hand.length,5);
r=run(['laptop']);r.relics[0].n=7;f=await fight(r,{deck:S(10)});await play(f,'slash');ok('laptop',f.hand.length,5);
r=run(['washer']);f=await fight(r,{deck:S(3,3)});f.E[0].pw.stun=1;await end(f);ok('washer',f.P.block,8);
r=run(['wardrobe']);f=await fight(r,{deck:['smear','slash','slash','guard','guard','guard','slash','slash','slash','slash','slash']});f.hand=[M.mkCard('smear'),M.mkCard('slash')];f.E[0].pw.stun=1;let bw=0;const fb=f.block.bind(f);f.block=(n,o)=>{bw+=n;return fb(n,o)};await end(f);ok('wardrobe',[f.hand.filter(c=>c.id==='smear').length>=1,f.hand.length,bw],[true,6,2]);
r=run(['desk']);f=await fight(r,{deck:S(5,7),choose:q=>q.why==='swap'?q.list.slice(0,3):[]});ok('desk',[f.hand.length,f.disc.length],[6,3]);
r=run(['humid']);f=await fight(r,{deck:['stab','stab','stab','stab','stab']});await play(f,'stab');ok('humid',f.E[0].pw.ink,4);
r=run(['purifier']);f=await fight(r,{deck:['worry','worry'].concat(S(8))});{const j=f.hand.filter(c=>c.id==='worry').length;ok('purifier',f.hand.length,5+j)}
r=run(['vacuum']);f=await fight(r,{deck:S(10),enc:['wisp','wisp']});f.E[0].hp=1;const e0=f.en;await play(f,'slash',f.E[0]);ok('vacuum',[f.en,f.hand.length],[e0,6]);
r=run(['glasses']);ok('glasses',M.nCards(r),4);ok('no glasses',M.nCards(run([])),3);
r=run(['cardoor']);f=await fight(r,{deck:S(5)});await f.hitMe(f.E[0],35,{});ok('car door',r.hp,50);await f.hitMe(f.E[0],10,{});ok('car door twice',r.hp,50);f.E[0].pw.stun=1;await end(f);await f.hitMe(f.E[0],5,{});ok('car door next turn',r.hp,45);
r=run(['fridge','warmer']);f=await fight(r,{deck:S(5)});f.E[0].pw.stun=1;await end(f);ok('fridge',f.en,6);
r=run(['warmer','fridge']);f=await fight(r,{deck:S(5)});f.E[0].pw.stun=1;await end(f);ok('fridge 2',f.en,6);
r=run(['warmer']);f=await fight(r,{deck:S(5)});f.E[0].pw.stun=1;await end(f);ok('warmer',f.en,4);
r=run(['piano']);f=await fight(r,{deck:['habit','slash','slash','slash','slash']});await play(f,'habit');ok('piano',f.hand.filter(c=>f.costOf(c)===0).length,1);r=run(['piano']);f=await fight(r,{deck:['habit','slash','slash','slash','slash','slash','slash']});f.hand=f.hand.filter(c=>c.id!=='habit').concat(f.draw.filter(c=>c.id!=='habit')).slice(0,4).concat(M.mkCard('habit'));f.draw=[M.mkCard('slash')];await play(f,'habit');ok('piano draws',f.hand.length,5);
r=run(['dumbbell']);f=await fight(r,{deck:S(5)});ok('dumbbell',f.P.pw.str,1);r.relics[0].n=3;f=await fight(r,{deck:S(5)});ok('dumbbell 3',f.P.pw.str,3);
r=run(['gloves']);f=await fight(r,{deck:S(8,8)});f.E[0].pw.stun=1;await end(f);ok('gloves',f.hand.length,10);
r=run(['airtank']);f=await fight(r,{deck:Array(12).fill('smear')});ok('air tank energy',f.en,4);f.E[0].hp=f.E[0].maxHp=900;f.hand=Array(8).fill(0).map(()=>M.mkCard('smear'));for(let i=0;i<6;i++)await play(f,'smear');ok('air tank limit',[f.can(f.hand[0]),f.t.played],['breath',6]);
r=run(['net']);f=await fight(r,{deck:S(5),enc:['wisp','wisp']});ok('net',f.E.map(e=>[e.pw.weak,e.pw.vuln]),[[2,2],[2,2]]);
r=run([]);r.deck[0].w=7;r.deck[1].up=1;const b0=r.deck.length;M.gainRelic(r,'knitting');ok('knitting',[r.deck.length,r.deck.filter(c=>c.id==='slash'||c.id==='guard').length,r.deck[0].w,M.knitted.length,M.knitted.every(c=>c.up||!M.def(c).u)],[b0,0,7,10,true]);
// the cable car
r=run(['ticket']);r.map=M.makeMap(r);ok('ticket at the start',M.mapRide(r).length,0);{const a=r.map.rows[0].find(Boolean);r.map.at=a;const row=r.map.rows[1].filter(Boolean);ok('ticket',M.mapRide(r).length,row.filter(x=>!a.to.includes(x.x)).length);r.relics[0].n=0;ok('ticket used up',M.mapRide(r).length,0)}
// the helpers
for(const a of [1,2,3]){r=run([]);r.act=a;const g=M.giftsOf(r);ok('gifts '+a,[g.length,new Set(g).size,g.every(x=>M.RELICS[x].r==='X')],[3,3,true]);ok('gifts stay',M.giftsOf(r),g)}r=run([]);r.first=1;ok('first climb',M.giftsOf(r),['goldaxe','silveraxe','ironaxe']);
// goods
f=await fight(run([]),{deck:S(5,0)});await pot(f,'toothbrush');ok('toothbrush',[f.hand.every(c=>c.up),f.run.deck.every(c=>!c.up)],[true,true]);
f=await fight(run([]),{deck:S(5)});{const h=f.E[0].hp;await pot(f,'mirror');await play(f,'slash');ok('mirror',h-f.E[0].hp,12);await play(f,'slash');ok('mirror once',h-f.E[0].hp,18)}
f=await fight(run([],{hp:30}),{deck:S(5)});await pot(f,'cosmetics');for(let i=0;i<6;i++){f.E[0].pw.stun=1;await end(f)}ok('cosmetics',f.run.hp,45);
f=await fight(run([]),{deck:S(5),enc:['wisp','wisp']});{const h=f.E.map(e=>e.hp);await pot(f,'plate');ok('plate',f.E.map((e,i)=>h[i]-e.hp),h.map(x=>Math.min(x,12)))}
f=await fight(run([]),{deck:S(10)});await play(f,'slash');await pot(f,'camera');ok('camera',[f.hand.length,f.disc.length,f.hand.filter(c=>f.costOf(c)===0).length],[5,0,1]);
f=await fight(run([]),{deck:S(5)});await pot(f,'book');ok('book',[f.hand.length,f.hand.filter(c=>c.temp&&(f.costOf(c)===0||f.costOf(c)==='X')).length,f.run.deck.length],[6,1,5]);
f=await fight(run([]),{deck:S(12)});f.E[0].hp=f.E[0].maxHp=200;{const h=200;await pot(f,'toy');ok('toy',[h-f.E[0].hp,f.hand.length,f.disc.length,f.en],[18,5,3,3])}
f=await fight(run([]),{deck:['worry','worry','worry'].concat(S(5))});f.hand=f.hand.concat(f.draw);f.draw=f.hand.filter(c=>c.id==='worry');f.hand=f.hand.filter(c=>c.id!=='worry');await pot(f,'toy');ok('toy with bad cards',[f.disc.length,f.over],[3,null]);
f=await fight(run([]),{deck:S(5)});await pot(f,'blanket');ok('blanket',f.P.block,12);f.E[0].pw.stun=1;await end(f);ok('blanket next turn',f.P.block,12);f.E[0].pw.stun=1;await end(f);ok('blanket gone',f.P.block,0);
f=await fight(run([]),{deck:S(5)});await pot(f,'bag');ok('bag',[f.run.potions.every(Boolean),f.run.potions.includes('bag')],[true,false]);r=run([]);r.potions[0]=null;M.POTIONS.bag.any(r);ok('bag outside',r.potions.every(Boolean),true);
f=await fight(run([]),{deck:S(10),choose:q=>q.list.slice(0,2)});await pot(f,'fan');ok('fan',[f.hand.length,f.disc.length],[5,2]);
f=await fight(run([]),{deck:S(5)});await pot(f,'sportswear');ok('sportswear',f.P.pw.str,5);f.E[0].pw.stun=1;await end(f);ok('sportswear gone',[f.P.pw.str||0,f.P.pw.strdown||0],[0,0]);
f=await fight(run([]),{deck:S(5)});await pot(f,'boots');ok('shoes',f.over,'ran');f=await fight(run([]),{deck:S(5),kind:'boss',enc:['mukwang']});f.run.potions[0]='boots';await f.usePotion(0);await go(f);ok('shoes and boss',[f.over,f.run.potions[0]],[null,'boots']);
f=await fight(run([]),{deck:S(5)});{await pot(f,'cooler');ok('cooler',f.E[0].pw.str,-6);const d=f.E[0];f.P.block=99;await end(f);ok('cooler gone',d.pw.str||0,0)}
f=await fight(run([]),{deck:S(5)});await pot(f,'cap');ok('cap',f.P.pw.freed,1);{const h=f.E[0].hp;f.discard(f.hand[0]);await go(f);for(let i=0;i<50;i++)await Promise.resolve();ok('cap plays',h-f.E[0].hp,6)}
f=await fight(run([]),{deck:S(5)});await pot(f,'magazine');ok('magazine',f.hand.filter(c=>c.id==='type').length,4);
f=await fight(run([]),{deck:S(5)});await pot(f,'coffee');f.E[0].pw.stun=1;await end(f);f.E[0].pw.stun=1;await end(f);ok('coffee',f.P.pw.str,2);
console.log(n,'checks,',bad,'wrong');process.exit(bad?1:0)})().catch(e=>{console.log(e);process.exit(1)});
