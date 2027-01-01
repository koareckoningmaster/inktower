/* cards.js: every card. The Korean name is a real word whose meaning is what the card does.
   t: A attack, S skill, P power, X status, C curse · r: B basic, C common, U uncommon, R rare, N idiom card
   c cost · d damage · h hits · b block · m, n other numbers · u what an upgrade changes · tg needs a target · ex vanishes after use */
(function(R){
const MT=R.MT=R.MT||{};const C=MT.CARDS={};
const card=(id,k,e,we,t,r,c,o)=>{C[id]={id,k,e,we,t,r,c,...o}};
const rnd=g=>g.d.pick(g.alive());
const drop=async(g,n,min,k,e)=>{n=Math.min(n,g.hand.length);if(n<=0)return [];const p=await g.choose({list:g.hand,n,min:Math.min(n,min),k:k||'버릴 카드를 고르세요.',e:e||'Choose what to discard.',why:'discard'});for(const x of p)if(g.hand.includes(x)&&!g.over)await g.discard(x);return p};
/* The hero fights like a rogue: rust that keeps spreading (녹, kept in the code as ink), free glass letters to throw (글자, in the
   code: type) and cards that play themselves when you throw them away (몰래). Signal (신호) is called imp in the code. */
/* ---------- basic: five cuts, five blocks, one dirty trick, one way out ---------- */
card('slash','베기','Slash','cutting (베다: to cut)','A','B',1,{tg:1,d:6,u:{d:9},x:'피해를 {d} 준다.',xe:'Deal {d} damage.',play:(g,c,t)=>g.hit(c,t)});
card('guard','막기','Block','blocking (막다: to block)','S','B',1,{b:5,u:{b:8},x:'방어를 {b} 얻는다.',xe:'Gain {b} Block.',play:(g,c)=>g.cardBlock(c)});
card('smear','끄기','Switch Off','switching off (끄다: to switch off)','A','B',0,{tg:1,d:3,m:1,u:{d:4,m:2},x:'피해를 {d} 준다. 적을 {m}턴 동안 약화시킨다.',xe:'Deal {d} damage. The enemy is Weak for {m} turn(s).',play:async(g,c,t)=>{await g.hit(c,t);await g.pow(t,'weak',MT.val(c,'m'))}});
card('quit','포기','Give Up','giving up','S','B',1,{b:8,u:{b:11},x:'방어를 {b} 얻는다. 카드 1장을 포기하고 버린다.',xe:'Gain {b} Block. Give up on 1 card and discard it.',play:async(g,c)=>{await g.cardBlock(c);await drop(g,1,1,'포기할 카드를 고르세요.','Choose a card to give up.')}});
/* ---------- common attacks ---------- */
card('carve','켜기','Switch On','switching on (켜다: to switch on)','A','C',1,{tg:1,d:8,m:1,u:{d:11},x:'피해를 {d} 준다. 신호를 {m}칸 얻는다.',xe:'Deal {d} damage. Gain {m} Signal.',play:async(g,c,t)=>{await g.hit(c,t);await g.imprint(MT.val(c,'m'))}});
card('stab','찌르기','Stab','stabbing (찌르다: to stab)','A','C',1,{tg:1,d:6,m:3,u:{d:8,m:4},x:'피해를 {d} 준다. 적에게 녹이 {m} 슨다.',xe:'Deal {d} damage. Apply {m} Rust.',play:async(g,c,t)=>{await g.hit(c,t);await g.pow(t,'ink',MT.val(c,'m'))}});
card('chain','연속','In a Row','one after another','A','C',1,{tg:1,d:3,m:2,u:{d:6},x:'피해를 {d} 준다. 글자를 {m}개 만든다.',xe:'Deal {d} damage. Make {m} letters.',play:async(g,c,t)=>{await g.hit(c,t);if(!g.over)await g.types(MT.val(c,'m'))}});
card('spread','확산','Spread','spreading out','A','C',2,{sly:1,d:5,m:4,u:{d:7,m:5},x:'몰래. 모든 적에게 피해를 {d} 준다. 모두에게 녹이 {m} 슨다.',xe:'Sneaky. Deal {d} damage and apply {m} Rust to all enemies.',play:async(g,c)=>{await g.all(c);await g.powAll('ink',MT.val(c,'m'))}});
card('press','압박','Pressure','pressure','A','C',1,{tg:1,d:8,m:1,u:{d:10,m:2},x:'피해를 {d} 준다. 적을 {m}턴 동안 약화시킨다.',xe:'Deal {d} damage. The enemy is Weak for {m} turn(s).',play:async(g,c,t)=>{await g.hit(c,t);await g.pow(t,'weak',MT.val(c,'m'))}});
card('ruin','파괴','Destroy','destruction','A','C',2,{tg:1,d:11,m:2,u:{d:14,m:3},x:'피해를 {d} 준다. 적은 {m}턴 동안 취약해진다.',xe:'Deal {d} damage. The enemy is Vulnerable for {m} turns.',play:async(g,c,t)=>{await g.hit(c,t);await g.pow(t,'vuln',MT.val(c,'m'))}});
card('ambush','기습','Surprise Attack','surprise attack','A','C',2,{sly:1,tg:1,d:12,u:{d:16},x:'몰래. 피해를 {d} 준다.',xe:'Sneaky. Deal {d} damage.',play:(g,c,t)=>g.hit(c,t)});
card('riposte','반격','Counterattack','counterattack','A','C',1,{tg:1,d:5,b:5,u:{d:7,b:7},x:'방어를 {b} 얻고 피해를 {d} 준다.',xe:'Gain {b} Block and deal {d} damage.',play:async(g,c,t)=>{await g.cardBlock(c);await g.hit(c,t)}});
card('offer','희생','Sacrifice','sacrifice','A','C',1,{tg:1,d:9,u:{d:12},x:'피해를 {d} 준다. 카드를 1장 뽑고 1장을 희생해서 버린다.',xe:'Deal {d} damage. Draw 1 card, then sacrifice 1 (discard it).',play:async(g,c,t)=>{await g.hit(c,t);if(g.over)return;await g.drawN(1);await drop(g,1,1,'희생할 카드를 고르세요.','Choose a card to sacrifice.')}});
card('chase','추격','Pursuit','chasing after','A','C',2,{tg:1,d:14,m:2,u:{d:19},x:'피해를 {d} 준다. 다음 턴에 카드를 {m}장 더 뽑는다.',xe:'Deal {d} damage. Draw {m} more cards next turn.',play:async(g,c,t)=>{await g.hit(c,t);g.next.draw+=MT.val(c,'m')}});
/* ---------- common skills ---------- */
card('shield','보호','Protect','protection','S','C',1,{b:8,u:{b:11},x:'방어를 {b} 얻는다.',xe:'Gain {b} Block.',play:(g,c)=>g.cardBlock(c)});
card('ready','준비','Prepare','preparation','S','C',0,{m:1,u:{m:2},x:'카드를 {m}장 뽑고 {m}장 버린다.',xe:'Draw {m} card(s), then discard {m}.',play:async(g,c)=>{const m=MT.val(c,'m');await g.drawN(m);await drop(g,m,m)}});
card('swap','교환','Exchange','exchange','S','C',1,{m:3,u:{m:4},x:'카드를 {m}장 뽑고 1장 버린다.',xe:'Draw {m} cards, then discard 1.',play:async(g,c)=>{await g.drawN(MT.val(c,'m'));await drop(g,1,1)}});
card('grind','뿌리기','Spray','spraying, sprinkling (뿌리다: to spray)','S','C',1,{tg:1,m:5,u:{m:7},x:'녹물을 뿌린다. 적에게 녹이 {m} 슨다.',xe:'Spray rust water. Apply {m} Rust to an enemy.',play:(g,c,t)=>g.pow(t,'ink',MT.val(c,'m'))});
card('build','조립','Assemble','assembly','S','C',1,{m:3,u:{m:4},x:'글자를 {m}개 만든다.',xe:'Make {m} letters.',play:(g,c)=>g.types(MT.val(c,'m'))});
card('warn','경고','Warning','warning','S','C',1,{tg:1,b:6,m:1,u:{b:8,m:2},x:'방어를 {b} 얻는다. 적을 {m}턴 동안 약화시킨다.',xe:'Gain {b} Block. The enemy is Weak for {m} turn(s).',play:async(g,c,t)=>{await g.cardBlock(c);await g.pow(t,'weak',MT.val(c,'m'))}});
card('rest','휴식','Rest','rest, a break','S','C',1,{b:5,m:2,u:{b:8},x:'방어를 {b} 얻는다. 쉬면서 카드를 {m}장 뽑는다.',xe:'Gain {b} Block. Draw {m} cards while you rest.',play:async(g,c)=>{await g.cardBlock(c);await g.drawN(MT.val(c,'m'))}});
card('watch','관찰','Observe','observation','S','C',0,{m:3,u:{m:5},x:'뽑을 카드 {m}장을 보고 1장을 손에 넣는다.',xe:'Look at the next {m} cards. Take 1.',play:async(g,c)=>{if(!g.draw.length&&g.disc.length){g.draw=g.d.shuffle(g.disc);g.disc=[]}const l=g.draw.slice(-MT.val(c,'m')).reverse();if(!l.length)return;const p=await g.choose({list:l,n:1,min:1,k:'손에 넣을 카드를 고르세요.',e:'Choose a card to take.',why:'take'});for(const x of p){g.draw.splice(g.draw.indexOf(x),1);if(g.hand.length<10)g.hand.push(x);else g.disc.push(x);await g.fx('toHand',{cards:[x]})}}});
card('yield','양보','Give Way','giving way to someone','S','C',1,{sly:1,b:7,u:{b:10},x:'몰래. 방어를 {b} 얻는다.',xe:'Sneaky. Gain {b} Block.',play:(g,c)=>g.cardBlock(c)});
card('store','저장','Store','storing, saving','S','C',1,{b:4,m:4,u:{b:6,m:6},x:'방어를 {b} 얻는다. 다음 턴에 쓸 방어도 {m} 저장한다.',xe:'Gain {b} Block. Store {m} more for next turn.',play:async(g,c)=>{await g.cardBlock(c);g.next.block+=MT.val(c,'m')}});
/* ---------- uncommon attacks ---------- */
card('shock','충격','Impact','shock, impact','A','U',2,{tg:1,d:18,u:{d:24},x:'적의 방어를 모두 없애고 피해를 {d} 준다.',xe:'Remove all of the enemy’s Block, then deal {d} damage.',play:async(g,c,t)=>{t.block=0;await g.hit(c,t)}});
card('bleed','번짐','Creeping Stain','the spreading of a stain (번지다: to spread)','A','U',1,{tg:1,d:4,ex:1,u:{c:0},x:'피해를 {d} 준다. 적에게 슨 녹이 두 배가 된다. 소멸.',xe:'Deal {d} damage. The Rust on the enemy doubles. Vanishes.',play:async(g,c,t)=>{await g.hit(c,t);if(t.hp>0&&t.pw.ink)await g.pow(t,'ink',t.pw.ink)}});
card('repeat','반복','Repeat','repetition','A','U',1,{tg:1,d:6,rep:1,u:{d:8},x:'피해를 {d} 준다. 한 번 더 반복한다.',xe:'Deal {d} damage. Repeat it once.',play:(g,c,t)=>g.hit(c,t)});
card('increase','증가','Increase','increase','A','U',1,{tg:1,d:8,m:5,u:{d:10,m:7},x:'피해를 {d} 준다. 이번 턴에 버린 카드 1장마다 피해가 {m} 증가한다.',xe:'Deal {d} damage. It increases by {m} for each card you discarded this turn.',base:(g,c)=>g.t.disc*MT.val(c,'m'),show:(g,c)=>MT.val(c,'d'),play:(g,c,t)=>g.hit(c,t)});
card('rubbing','붕괴','Collapse','collapse, falling in','A','U',1,{tg:1,d:0,m:3,u:{m:4},x:'적에게 슨 녹의 {m}배만큼 피해를 준다. 녹은 사라진다.',xe:'Deal damage equal to {m} times the enemy’s Rust. The Rust is used up.',base:(g,c,t)=>t?(t.pw.ink||0)*MT.val(c,'m'):0,play:async(g,c,t)=>{await g.hit(c,t);if(t.hp>0)g.setPow(t,'ink',0)}});
card('print','인쇄','Print','printing','A','U',1,{tg:1,d:5,u:{d:8},x:'피해를 {d} 준다. 이번 턴에 쓴 글자 수만큼 반복한다.',xe:'Deal {d} damage. Repeat for each letter played this turn.',play:(g,c,t)=>g.hits(c,t,1+g.t.types)});
card('burst','폭발','Explosion','explosion','A','U',2,{d:9,m:5,noimp:1,u:{d:12,m:7},x:'신호를 모두 쓴다. 모든 적에게 피해를 {d} 주고, 신호 1칸마다 {m} 더 준다.',xe:'Use up all your Signal. Deal {d} damage to all enemies, plus {m} per Signal.',play:async(g,c)=>{const n=g.imp;g.imp=0;g.fx('imprint',{n:-n});await g.all(c,{add:n*MT.val(c,'m')})}});
card('sever','단절','Sever','a break in a connection','A','U',2,{tg:1,d:13,u:{d:18},x:'적의 방어와 힘을 없애고 피해를 {d} 준다.',xe:'Remove the enemy’s Block and Strength, then deal {d} damage.',play:async(g,c,t)=>{t.block=0;if((t.pw.str||0)>0)g.setPow(t,'str',0);await g.hit(c,t)}});
card('venture','모험','Adventure','adventure, risk','A','U',1,{tg:1,d:16,u:{d:22},x:'피해를 {d} 준다. 뽑을 카드 더미에 실수를 1장 섞는다.',xe:'Deal {d} damage. Shuffle a Mistake into your draw pile.',play:async(g,c,t)=>{await g.hit(c,t);if(!g.over)await g.add('slip','draw',1)}});
card('dare','도전','Challenge','challenge','A','U',2,{tg:1,d:13,m:8,u:{d:16,m:11},x:'피해를 {d} 준다. 적의 체력이 나보다 많으면 {m} 더 준다.',xe:'Deal {d} damage. If the enemy has more HP than you, {m} more.',play:(g,c,t)=>g.hit(c,t,{add:t.hp>g.run.hp?MT.val(c,'m'):0})});
card('speed','속도','Speed','speed','A','U',0,{tg:1,d:4,u:{d:7},x:'피해를 {d} 준다. 카드를 1장 뽑는다.',xe:'Deal {d} damage. Draw 1 card.',play:async(g,c,t)=>{await g.hit(c,t);if(!g.over)await g.drawN(1)}});
/* ---------- uncommon skills ---------- */
card('review','복습','Review','going over again','S','U',1,{b:4,u:{b:7},x:'방어를 {b} 얻는다. 버린 카드 1장을 다시 손에 넣는다.',xe:'Gain {b} Block. Take 1 card from your discard pile back into your hand.',play:async(g,c)=>{await g.cardBlock(c);if(!g.disc.length)return;const p=await g.choose({list:g.disc,n:1,min:1,k:'다시 손에 넣을 카드를 고르세요.',e:'Choose a card to take back.',why:'take'});for(const x of p){g.disc.splice(g.disc.indexOf(x),1);g.hand.push(x);await g.fx('toHand',{cards:[x]})}}});
card('analyze','분석','Analyze','analysis','S','U',1,{tg:1,m:2,n:1,u:{m:3,n:2},x:'적은 {m}턴 동안 취약해진다. 카드를 {n}장 뽑는다.',xe:'The enemy is Vulnerable for {m} turns. Draw {n} card(s).',play:async(g,c,t)=>{await g.pow(t,'vuln',MT.val(c,'m'));await g.drawN(MT.val(c,'n'))}});
card('deal','협상','Negotiate','negotiation','S','U',2,{tg:1,b:13,m:4,u:{b:17,m:6},x:'방어를 {b} 얻는다. 이번 턴 동안 적의 힘을 {m} 낮춘다.',xe:'Gain {b} Block. Lower the enemy’s Strength by {m} this turn.',play:async(g,c,t)=>{await g.cardBlock(c);await g.pow(t,'str',-MT.val(c,'m'));t.pw.strdown=(t.pw.strdown||0)+MT.val(c,'m')}});
card('save','절약','Save Up','saving, not wasting','S','U',1,{sly:1,m:1,u:{m:2},x:'몰래. 전력을 {m} 얻는다. 카드를 1장 뽑는다.',xe:'Sneaky. Gain {m} energy. Draw 1 card.',play:async(g,c)=>{g.energy(MT.val(c,'m'));await g.drawN(1)}});
card('refill','보충','Refill','adding what is missing','S','U',1,{m:6,u:{m:8},x:'손에 카드가 {m}장이 될 때까지 뽑는다.',xe:'Draw until you have {m} cards in hand.',play:(g,c)=>g.drawN(Math.max(0,MT.val(c,'m')-g.hand.length))});
card('calm','침착','Composure','calmness, composure','S','U',2,{sly:1,b:12,u:{b:16},x:'몰래. 방어를 {b} 얻는다.',xe:'Sneaky. Gain {b} Block.',play:(g,c)=>g.cardBlock(c)});
card('remove','제거','Remove','removal','S','U',0,{m:2,u:{m:3},x:'손에 있는 카드를 {m}장까지 제거한다. 1장마다 카드를 1장 뽑는다.',xe:'Remove up to {m} cards from your hand (they vanish). Draw 1 card for each.',play:async(g,c)=>{if(!g.hand.length)return;const p=await g.choose({list:g.hand,n:MT.val(c,'m'),min:0,k:'제거할 카드를 고르세요.',e:'Choose cards to remove.',why:'exhaust'});for(const x of p)await g.exhaust(x);if(p.length)await g.drawN(p.length)}});
card('copy','복사','Copy','copying','S','U',1,{u:{c:0},x:'손에 있는 카드 1장을 복사한다. 복사한 카드는 이번 턴에 비용이 0이고, 한 번 쓰면 소멸한다.',xe:'Copy a card in your hand. The copy costs 0 this turn and vanishes after one use.',play:async(g,c)=>{if(!g.hand.length)return;const p=await g.choose({list:g.hand,n:1,min:1,k:'복사할 카드를 고르세요.',e:'Choose a card to copy.',why:'copy'});for(const x of p)await g.add(x.id,g.hand.length<10?'hand':'disc',1,{up:x.up,set:{en:x.en,lv:x.lv,ex1:1,free:1}})}});
card('change','변화','Change','change','S','U',0,{ex:1,u:{ex:0},x:'손에 있는 카드를 모두 버리고 그만큼 새로 뽑는다. 소멸.',xe:'Discard your whole hand and draw that many new cards. Vanishes.',ux:'손에 있는 카드를 모두 버리고 그만큼 새로 뽑는다.',uxe:'Discard your whole hand and draw that many new cards.',play:async(g)=>{const l=g.hand.slice();for(const x of l)if(g.hand.includes(x)&&!g.over)await g.discard(x);if(!g.over)await g.drawN(l.length)}});
card('comfort','위로','Comfort','comfort, consolation','S','U',1,{m:4,ex:1,u:{m:6},x:'체력을 {m} 회복한다. 소멸.',xe:'Recover {m} HP. Vanishes.',play:(g,c)=>g.heal(MT.val(c,'m'))});
card('unite','협력','Cooperate','cooperation','S','U',1,{b:5,u:{b:7},x:'손에 있는 카드 종류 하나마다 방어를 {b} 얻는다.',xe:'Gain {b} Block for each card type in your hand.',play:async(g,c)=>{const n=new Set(g.hand.map(x=>MT.def(x).t)).size;for(let i=0;i<Math.max(1,n);i++)await g.cardBlock(c)}});
/* ---------- uncommon powers ---------- */
const pw=(id,k,e,we,r,c,p,o)=>card(id,k,e,we,'P',r,c,{...o,play:(g,x)=>g.pow(g.P,p,MT.val(x,'m')||1)});
pw('habit','습관','Habit','habit','U',1,'dex',{m:2,u:{m:3},x:'피하는 것이 습관이 된다. 민첩을 {m} 얻는다.',xe:'Dodging becomes a habit. Gain {m} Dexterity.'});
pw('cloud','먹구름','Dark Clouds','dark rain clouds','U',1,'cloud',{m:2,u:{m:3},x:'턴을 시작할 때마다 모든 적에게 녹이 {m} 슨다.',xe:'At the start of each turn, apply {m} Rust to all enemies.'});
pw('curious','호기심','Curiosity','curiosity','U',1,'curious',{m:1,u:{c:0},x:'턴마다 처음 정답을 맞히면 카드를 {m}장 뽑는다.',xe:'The first right answer each turn draws {m} card.'});
pw('confident','자신감','Confidence','self-confidence','U',1,'confident',{m:4,u:{m:6},x:'정답을 맞힐 때마다 방어를 {m} 얻는다.',xe:'Every right answer gives {m} Block.'});
pw('order','질서','Order','order','U',2,'order',{m:1,u:{c:1},x:'턴을 시작할 때마다 글자를 2개 만든다.',xe:'At the start of each turn, make 2 letters.'});
pw('tradition','전통','Tradition','tradition','U',1,'trad',{m:4,u:{m:6},x:'글자가 피해를 {m} 더 준다.',xe:'Letters deal {m} more damage.'});
pw('revenge','복수','Revenge','revenge','U',1,'revenge',{m:4,u:{m:6},x:'버려진 카드가 복수한다. 카드를 버릴 때마다 무작위 적에게 피해를 {m} 준다.',xe:'Discarded cards take revenge. Each one deals {m} damage to a random enemy.'});
pw('influence','영향','Influence','influence, effect','U',1,'influence',{m:1,u:{m:2},x:'적에게 녹이 슬 때마다 {m} 더 슨다.',xe:'Whenever you apply Rust, apply {m} more.'});
/* ---------- rare ---------- */
card('overcome','극복','Overcome','overcoming','A','R',4,{tg:1,d:32,u:{d:42},cheap:g=>g.t.disc,x:'피해를 {d} 준다. 이번 턴에 버린 카드 1장마다 비용이 1 줄어든다.',xe:'Deal {d} damage. Costs 1 less for each card you discarded this turn.',play:(g,c,t)=>g.hit(c,t)});
card('complete','완성','Completion','completion','A','R',2,{tg:1,d:5,u:{d:7},x:'이번 전투에서 맞힌 정답 하나마다 피해를 {d} 준다. (최대 8번)',xe:'Deal {d} damage for each right answer this fight. (up to 8)',base:(g,c)=>MT.val(c,'d')*(Math.max(1,Math.min(8,g.tot.right))-1),show:(g,c)=>MT.val(c,'d'),play:(g,c,t)=>g.hit(c,t)});
card('climax','절정','Climax','climax, peak','A','R',1,{tg:1,d:6,u:{d:8},x:'이번 턴에 쓴 공격 하나마다 피해를 {d} 준다.',xe:'Deal {d} damage for each attack you played this turn.',play:(g,c,t)=>g.hits(c,t,Math.max(1,g.t.atk))});
card('shower','소나기','Sudden Shower','a sudden rain shower','A','R','X',{d:6,u:{d:9},x:'남은 전력을 모두 쓴다. 전력 1마다 모든 적에게 피해를 {d} 준다. 모두에게 녹도 1 슨다.',xe:'Use all your energy. For each, deal {d} damage and apply 1 Rust to all enemies.',play:async(g,c)=>{for(let i=0;i<(c.x||0)&&!g.over;i++){await g.all(c);await g.powAll('ink',1)}}});
card('miracle','기적','Miracle','miracle','S','R',1,{ex:1,u:{c:0},x:'희귀 카드 3장 중 1장을 고른다. 이번 턴에는 비용이 0이다. 소멸.',xe:'Choose 1 of 3 rare cards. It costs 0 this turn. Vanishes.',play:async(g)=>{const pool=g.d.shuffle(Object.keys(C).filter(k=>C[k].r==='R'&&k!=='miracle')).slice(0,3).map(id=>({...MT.mkCard(id),g:0,k:0,temp:1}));const p=await g.choose({list:pool,n:1,min:1,k:'카드를 고르세요.',e:'Choose a card.',why:'take'});for(const x of p){x.free=1;if(g.hand.length<10)g.hand.push(x);else g.disc.push(x);await g.fx('add',{cards:[x],where:'hand'})}}});
card('leeway','여유','Room to Breathe','room to spare','S','R',0,{m:1,ex:1,u:{m:2},x:'전력을 {m} 얻고 카드를 2장 뽑는다. 소멸.',xe:'Gain {m} energy and draw 2 cards. Vanishes.',play:async(g,c)=>{g.energy(MT.val(c,'m'));await g.drawN(2)}});
card('memory','기억','Memory','memory','S','R',1,{u:{c:0},x:'이번 전투에서 마지막으로 쓴 공격이나 스킬을 다시 쓴다.',xe:'Play your last attack or skill of this fight again.',need:g=>!!g.last,play:async(g,c)=>{const p=g.last;if(!p)return;const d=MT.def(p.c);let t=p.t&&p.t.hp>0?p.t:g.alive()[0];if(d.tg&&!t)return;await g.fx('again',{c:p.c,t});p.c.hot=c.hot;await d.play(g,p.c,t);p.c.hot=0}});
card('hush','침묵','Silence','silence','S','R',2,{tg:1,ex:1,u:{c:1},x:'적을 침묵시킨다. 그 적은 다음 행동을 하지 못한다. 소멸.',xe:'Silence an enemy. It can’t act next turn. Vanishes.',play:(g,c,t)=>g.pow(t,'stun',1)});
pw('predict','예측','Prediction','prediction','R',1,'predict',{m:1,u:{c:0},x:'턴을 시작할 때마다 카드를 1장 더 뽑고 1장 버린다.',xe:'At the start of each turn, draw 1 more card, then discard 1.'});
pw('grow','성장','Growth','growth','R',2,'grow',{m:1,u:{c:1},x:'턴을 시작할 때마다 힘을 1 얻는다.',xe:'At the start of each turn, gain 1 Strength.'});
card('passion','열정','Passion','passion','P','R',1,{m:1,u:{n:1},x:'턴마다 전력을 1 더 얻는다. 턴을 시작할 때 체력을 1 잃는다.',xe:'Gain 1 more energy each turn. Lose 1 HP at the start of each turn.',ux:'턴마다 전력을 1 더 얻는다.',uxe:'Gain 1 more energy each turn.',play:(g,c)=>g.pow(g.P,c.up?'passion2':'passion',1)});
pw('sure','확신','Certainty','certainty','R',2,'sure',{m:1,u:{c:1},x:'신호가 카드를 두 배로 강하게 만든다.',xe:'Signal makes cards twice as strong (instead of 50%).'});
pw('endure','인내','Endurance','patience, endurance','R',1,'endure',{m:10,u:{m:18},x:'턴이 시작돼도 방어가 {m}까지 남는다.',xe:'Up to {m} Block stays when a new turn starts.'});
pw('hope','희망','Hope','hope','R',2,'hope',{m:1,u:{c:1},x:'이번 전투에서 쓰러지면 한 번 체력 20으로 다시 일어난다.',xe:'If you fall in this fight, get up once with 20 HP.'});
card('perfect','완벽','Perfection','perfection','S','R',2,{m:2,ex:1,u:{m:3},x:'완벽하게 피한다. 다음 공격 {m}번을 맞지 않는다. 소멸.',xe:'A perfect dodge. The next {m} hits miss you. Vanishes.',play:(g,c)=>g.pow(g.P,'slip',MT.val(c,'m'))});
card('free','해방','Liberation','liberation','S','R',1,{ex:1,u:{c:0},x:'카드를 2장 뽑는다. 이번 턴 동안 모든 카드에 ‘몰래’가 붙는다. 소멸.',xe:'Draw 2 cards. For this turn, every card is Sneaky. Vanishes.',play:async g=>{await g.drawN(2);await g.pow(g.P,'freed',1)}});
/* ---------- idioms and sayings ---------- */
const idi=(id,k,e,we,lit,t,c,o)=>card(id,k,e,we,t,'N',c,{neutral:1,lit,...o});
idi('widefoot','발이 넓다','Wide Feet','to know a lot of people','“feet are wide”','S',1,{m:3,u:{m:4},x:'아는 사람이 많다. 카드를 {m}장 뽑는다.',xe:'You know a lot of people. Draw {m} cards.',play:(g,c)=>g.drawN(MT.val(c,'m'))});
idi('bighand','손이 크다','Big Hands','to be generous','“hand is big”','S',0,{ex:1,u:{ex:0},x:'이번 턴에 다음 카드를 한 번 더 쓴다. 소멸.',xe:'Your next card this turn is played one more time. Vanishes.',ux:'이번 턴에 다음 카드를 한 번 더 쓴다.',uxe:'Your next card this turn is played one more time.',play:async(g)=>{g.P.pw.twice=(g.P.pw.twice||0)+1;await g.fx('pow',{x:g.P,k:'twice',n:1})}});
idi('thinear','귀가 얇다','Thin Ears','to be easily persuaded','“ears are thin”','S',0,{tg:1,m:1,u:{m:2},x:'적이 쉽게 속는다. {m}턴 동안 약화되고 취약해진다.',xe:'The enemy is easily fooled. Weak and Vulnerable for {m} turn(s).',play:async(g,c,t)=>{await g.pow(t,'weak',MT.val(c,'m'));await g.pow(t,'vuln',MT.val(c,'m'))}});
idi('grit','이를 갈다','Grit Your Teeth','to be determined to win or get even','“grind one’s teeth”','P',1,{m:2,u:{m:3},x:'힘을 {m} 얻는다.',xe:'Gain {m} Strength.',play:(g,c)=>g.pow(g.P,'str',MT.val(c,'m'))});
idi('wall','담을 쌓다','Build a Wall','to cut off contact','“build a wall”','S',2,{b:17,u:{b:23},x:'방어를 {b} 얻는다. 이번 턴에는 카드를 더 뽑을 수 없다.',xe:'Gain {b} Block. You can’t draw more cards this turn.',play:async(g,c)=>{await g.cardBlock(c);g.P.pw.nodraw=1}});
idi('handsoff','손을 떼다','Hands Off','to quit, wash your hands of it','“take one’s hands off”','S',1,{b:4,u:{b:6},x:'손에 있는 카드를 모두 버린다. 1장마다 방어를 {b} 얻는다.',xe:'Discard your whole hand. Gain {b} Block for each card.',play:async(g,c)=>{for(const x of g.hand.slice()){if(!g.hand.includes(x)||g.over)continue;await g.cardBlock(c);await g.discard(x)}}});
idi('heat','열을 올리다','Turn Up the Heat','to put great effort into something','“raise the heat”','S',0,{m:2,u:{m:3},x:'체력을 3 잃고 전력을 {m} 얻는다.',xe:'Lose 3 HP and gain {m} energy.',play:async(g,c)=>{await g.loseHp(3);g.energy(MT.val(c,'m'))}});
idi('dust','티끌 모아 태산','Dust to Mountain','many small things add up','“gather dust, get a great mountain”','P',2,{m:1,u:{c:1},x:'카드를 쓸 때마다 방어를 {m} 얻는다.',xe:'Every card you play gives {m} Block.',play:(g,c)=>g.pow(g.P,'dust',MT.val(c,'m'))});
idi('barn','소 잃고 외양간 고친다','Fix the Barn','acting too late','“lose the cow, then fix the barn”','S',1,{ks:'소 잃고 외양간…',b:6,m:10,u:{b:8,m:14},x:'방어를 {b} 얻는다. 지난 턴에 체력을 잃었으면 {m} 더 얻는다.',xe:'Gain {b} Block. If you lost HP last turn, {m} more.',play:(g,c)=>g.cardBlock(c,{n:g.num(c,'b')+(g.t.lost?MT.val(c,'m'):0)})});
idi('porridge','식은 죽 먹기','Cold Porridge','very easy','“eating cold porridge”','A',0,{tg:1,d:6,ret:1,u:{d:9},x:'아주 쉽다. 피해를 {d} 준다. 턴이 끝나도 손에 남는다.',xe:'Very easy. Deal {d} damage. Stays in your hand at end of turn.',play:(g,c,t)=>g.hit(c,t)});
idi('ankle','발목을 잡다','Grab the Ankle','to hold someone back','“grab the ankle”','S',1,{m:6,ex:1,u:{m:8},x:'이번 턴 동안 모든 적의 힘을 {m} 낮춘다. 소멸.',xe:'Lower every enemy’s Strength by {m} this turn. Vanishes.',play:async(g,c)=>{const m=MT.val(c,'m');for(const t of g.alive()){await g.pow(t,'str',-m);if(t.hp>0)t.pw.strdown=(t.pw.strdown||0)+m}}});
idi('star','하늘의 별 따기','Pick a Star','almost impossible','“picking a star from the sky”','A',3,{tg:1,d:45,u:{d:60},need:g=>g.imp>=3,x:'신호가 3칸 이상일 때만 쓸 수 있다. 피해를 {d} 준다.',xe:'Only playable with 3 or more Signal. Deal {d} damage.',play:(g,c,t)=>g.hit(c,t)});
/* ---------- cards that come back with the hero’s memories (see MEM in pages.js) ---------- */
idi('tightlip','입이 무겁다','Heavy Mouth','to keep a secret well','“mouth is heavy”','S',1,{b:6,u:{b:9},x:'방어를 {b} 얻는다. 이번 턴이 끝나도 손에 있는 카드를 버리지 않는다.',xe:'Gain {b} Block. At the end of this turn you keep the cards in your hand.',play:async(g,c)=>{await g.cardBlock(c);g.t.keepAll=1}});
idi('higheyes','눈이 높다','High Eyes','to be picky, to have high standards','“eyes are high”','S',0,{m:4,u:{m:6},x:'뽑을 카드 {m}장 중에서 가장 좋은 1장을 고른다. 나머지는 버린다.',xe:'Look at the next {m} cards. Take the best one and discard the rest.',play:async(g,c)=>{if(!g.draw.length&&g.disc.length){g.draw=g.d.shuffle(g.disc);g.disc=[]}const l=g.draw.slice(-MT.val(c,'m')).reverse();if(!l.length)return;const p=await g.choose({list:l,n:1,min:1,k:'가장 좋은 카드를 고르세요.',e:'Choose the best card.',why:'take'});for(const x of l){if(g.over)return;g.draw.splice(g.draw.indexOf(x),1);if(p.includes(x)&&g.hand.length<10){g.hand.push(x);await g.fx('toHand',{cards:[x]})}else await g.discard(x)}}});
idi('sweat','진땀을 빼다','Cold Sweat','to struggle hard with something difficult','“pour out sticky sweat”','S',1,{b:12,u:{b:16},x:'방어를 {b} 얻는다. 힘들어서 다음 턴에 카드를 1장 덜 뽑는다.',xe:'Gain {b} Block. It wears you out: draw 1 fewer card next turn.',play:async(g,c)=>{await g.cardBlock(c);g.next.draw-=1}});
idi('ripoff','바가지를 쓰다','Ripped Off','to be charged far too much','“wear a gourd bowl on your head”','A',1,{tg:1,d:17,u:{d:23},need:g=>g.run.gold>=10,x:'건전지를 10개 내고 피해를 {d} 준다.',xe:'Pay 10 batteries and deal {d} damage.',play:async(g,c,t)=>{g.run.gold=Math.max(0,g.run.gold-10);await g.fx('gold',{n:-10});await g.hit(c,t)}});
idi('ricepic','그림의 떡','Painted Rice Cake','something you want but can’t really have','“a rice cake in a picture”','S',0,{m:0,ex:1,u:{m:1},x:'희귀 카드 1장이 손에 들어온다. 하지만 이번 턴이 끝나면 사라진다. 소멸.',xe:'A random rare card comes to your hand, but it is gone at the end of the turn. Vanishes.',ux:'희귀 카드 1장이 손에 들어온다. 비용이 1 줄어든다. 하지만 이번 턴이 끝나면 사라진다. 소멸.',uxe:'A random rare card comes to your hand and costs 1 less, but it is gone at the end of the turn. Vanishes.',play:async(g,c)=>{const l=Object.keys(C).filter(k=>C[k].r==='R'&&k!=='miracle');await g.add(g.d.pick(l),'hand',1,{set:{eth:1,ex1:1,k:-MT.val(c,'m')}})}});
idi('kindwords','가는 말이 고와야 오는 말이 곱다','Kind Words Return','people treat you the way you treat them','“the words that go out must be kind for the words that come back to be kind”','P',1,{ks:'가는 말이 고와야…',m:3,u:{m:5},x:'공격을 받을 때마다 피해를 {m} 돌려준다.',xe:'Every time you are attacked, {m} damage goes back.',play:(g,c)=>g.pow(g.P,'thorns',MT.val(c,'m'))});
card('frozen','꽁꽁','Frozen Solid','(frozen or wrapped) hard, tight','S','U',2,{b:12,u:{b:16},x:'방어를 {b} 얻는다. 방어가 다음 턴까지 꽁꽁 얼어 있다.',xe:'Gain {b} Block. Your Block stays frozen through your next turn.',play:async(g,c)=>{await g.cardBlock(c);await g.pow(g.P,'ice',1)}});
card('leap','껑충','Big Leap','(jumping) with one big leap','S','C',1,{b:5,m:1,u:{b:8},x:'방어를 {b} 얻는다. 다음 턴에 전력을 {m} 더 얻는다.',xe:'Gain {b} Block. Next turn you get {m} more energy.',play:async(g,c)=>{await g.cardBlock(c);g.next.en+=MT.val(c,'m')}});
card('snap','뚝','Snap','(breaking, dropping, stopping) all at once','A','U',1,{tg:1,d:8,m:1,u:{d:12},x:'피해를 {d} 준다. 적의 힘이 {m} 뚝 떨어진다.',xe:'Deal {d} damage. The enemy’s Strength drops by {m}.',play:async(g,c,t)=>{await g.hit(c,t);await g.pow(t,'str',-MT.val(c,'m'))}});
card('falter','주춤','Falter','hesitating, holding back for a moment','S','C',1,{tg:1,m:1,n:2,u:{m:2},x:'적이 주춤한다. {m}턴 동안 약화시키고 카드를 {n}장 뽑는다.',xe:'The enemy hesitates. Weak for {m} turn(s). Draw {n} cards.',play:async(g,c,t)=>{await g.pow(t,'weak',MT.val(c,'m'));await g.drawN(MT.val(c,'n'))}});
card('oneafter','잇따라','One After Another','one after another','A','U',1,{tg:1,d:5,m:3,u:{d:7,m:4},x:'피해를 {d} 준다. 이번 턴에 먼저 쓴 카드 1장마다 피해가 {m} 늘어난다.',xe:'Deal {d} damage, plus {m} for each card you already played this turn.',base:(g,c)=>Math.max(0,g.t.played-(c.res?1:0))*MT.val(c,'m'),show:(g,c)=>MT.val(c,'d'),play:(g,c,t)=>g.hit(c,t)});
card('surge','급증','Sudden Increase','a sudden, sharp increase','S','U',1,{tg:1,m:4,n:4,u:{m:5,n:6},x:'적에게 녹이 {m} 슨다. 이미 녹이 슬어 있으면 {n} 더 슨다.',xe:'Apply {m} Rust. If the enemy already has Rust, {n} more.',play:(g,c,t)=>g.pow(t,'ink',MT.val(c,'m')+(t.pw.ink?MT.val(c,'n'):0))});
card('dodge','회피','Evasion','avoiding, evasion','S','C',1,{b:6,m:5,u:{b:8,m:7},x:'방어를 {b} 얻는다. 이번 턴에 공격하지 않았으면 {m} 더 얻는다.',xe:'Gain {b} Block. If you have not attacked this turn, {m} more.',play:(g,c)=>g.cardBlock(c,{n:g.num(c,'b')+(g.t.atk?0:MT.val(c,'m'))})});
card('trap','함정','Trap','a trap','S','U',1,{m:10,u:{m:14},x:'함정을 놓는다. 다음 내 차례까지 적이 공격할 때마다 피해를 {m} 준다.',xe:'Set a trap. Until your next turn, every attack on you costs the enemy {m} HP.',play:(g,c)=>g.pow(g.P,'trap',MT.val(c,'m'))});
card('shadow','그림자','Shadow','a shadow','S','U',0,{m:3,u:{m:5},x:'카드를 1장 뽑는다. 이번 턴에 카드를 버릴 때마다 방어를 {m} 얻는다.',xe:'Draw 1 card. This turn, every card you discard gives {m} Block.',play:async(g,c)=>{await g.pow(g.P,'shade',MT.val(c,'m'));await g.drawN(1)}});
card('trick','속임수','Trickery','a trick, deception','S','C',1,{b:6,m:1,u:{m:2},x:'방어를 {b} 얻는다. 글자를 {m}개 만든다.',xe:'Gain {b} Block. Make {m} letter(s).',play:async(g,c)=>{await g.cardBlock(c);await g.types(MT.val(c,'m'))}});
card('smoke','연막','Smoke Screen','a smoke screen','S','U',1,{b:4,m:1,u:{b:6,m:2},x:'방어를 {b} 얻는다. 모든 적을 {m}턴 동안 약화시킨다.',xe:'Gain {b} Block. All enemies are Weak for {m} turn(s).',play:async(g,c)=>{await g.cardBlock(c);await g.powAll('weak',MT.val(c,'m'))}});
card('hidden','암기','By Heart','memorizing; in martial-arts stories 암기 is also a hidden weapon','S','U',1,{m:2,n:1,u:{m:3},x:'글자를 {m}개 만든다. 이번 턴에 정답을 맞혔으면 카드를 {n}장 뽑는다.',xe:'Make {m} letters. If you got an answer right this turn, draw {n} card.',play:async(g,c)=>{await g.types(MT.val(c,'m'));if(g.t.right)await g.drawN(MT.val(c,'n'))}});
card('edit','편집','Editing','editing','S','C',0,{m:2,u:{m:3},x:'카드를 {m}장까지 버리고, 버린 만큼 뽑는다.',xe:'Discard up to {m} cards, then draw that many.',play:async(g,c)=>{const p=await drop(g,MT.val(c,'m'),0);if(!g.over&&p.length)await g.drawN(p.length)}});
card('proof','교정','Proofreading','proofreading, correcting','S','U',1,{m:2,u:{m:3},x:'손에 있는 실수, 상태, 저주 카드를 모두 지운다. 카드를 {m}장 뽑는다.',xe:'Erase every Mistake, Status and Curse in your hand. Draw {m} cards.',play:async(g,c)=>{for(const x of g.hand.slice())if('XC'.includes(MT.def(x).t))await g.exhaust(x);await g.drawN(MT.val(c,'m'))}});
card('draft','초안','First Draft','a first draft','S','C',1,{b:4,m:2,u:{b:7},x:'방어를 {b} 얻는다. 다음 턴에 카드를 {m}장 더 뽑는다.',xe:'Gain {b} Block. Next turn you draw {m} more cards.',play:async(g,c)=>{await g.cardBlock(c);g.next.draw+=MT.val(c,'m')}});
card('hurry','재촉','Hurry Up!','urging someone to be quick','S','U',0,{m:2,n:3,u:{n:2},x:'카드를 {n}장 버리고 전력을 {m} 얻는다.',xe:'Discard {n} cards and gain {m} energy.',play:async(g,c)=>{const n=MT.val(c,'n');await drop(g,n,n);if(!g.over)g.energy(MT.val(c,'m'))}});
card('reverse','역전','Comeback','turning the tables','S','U',1,{tg:1,n:2,m:2,ex:1,u:{n:3},x:'신호를 {n}칸 얻는다. 적보다 체력이 적으면 {m}칸 더 얻는다. 소멸.',xe:'Gain {n} Signal. If you have less HP than the enemy, {m} more. Vanishes.',play:(g,c,t)=>g.imprint(MT.val(c,'n')+(t&&t.hp>g.run.hp?MT.val(c,'m'):0))});
pw('infiltrate','침투','Infiltration','seeping in, getting inside','U',1,'seep',{m:2,u:{m:3},x:'카드를 버릴 때마다 무작위 적에게 녹이 {m} 슨다.',xe:'Every card you discard puts {m} Rust on a random enemy.'});
/* ---------- status and curses ---------- */
const bad=(id,k,e,we,t,c,o)=>card(id,k,e,we,t,'Z',c,{neutral:1,play(){},...o});
bad('slip','실수','Mistake','mistake','X',1,{ex:1,x:'아무 효과도 없다. 쓰면 사라진다.',xe:'Does nothing. Vanishes when played.'});
bad('charm','해킹','Hacked','hacking, being hacked','X',-1,{un:1,eth:1,held:g=>g.loseHp(2),x:'쓸 수 없다. 턴이 끝날 때 손에 있으면 체력을 2 잃고 사라진다.',xe:'Can’t be played. At end of turn, lose 2 HP and it vanishes.'});
bad('burn','화상','Burn','a burn','X',-1,{un:1,held:g=>g.loseHp(2),x:'쓸 수 없다. 턴이 끝날 때 손에 있으면 체력을 2 잃는다.',xe:'Can’t be played. At end of turn, lose 2 HP if it’s in your hand.'});
bad('stain','얼룩','Stain','a stain','X',-1,{un:1,eth:1,x:'쓸 수 없다. 턴이 끝나면 사라진다.',xe:'Can’t be played. Vanishes at end of turn.'});
bad('regret','후회','Regret','regret','C',-1,{un:1,held:g=>g.loseHp(Math.max(1,Math.min(5,g.hand.length))),x:'쓸 수 없다. 턴이 끝날 때 손에 있는 카드 수만큼 체력을 잃는다. (최대 5)',xe:'Can’t be played. At end of turn, lose HP equal to the cards in your hand. (up to 5)'});
bad('worry','걱정','Worry','worry','C',-1,{un:1,x:'쓸 수 없다.',xe:'Can’t be played.'});
bad('debt','빚','Debt','debt','C',-1,{un:1,onDraw:g=>{g.run.gold=Math.max(0,g.run.gold-5);g.fx('gold',{n:-5})},x:'쓸 수 없다. 뽑을 때마다 건전지를 5개 잃는다.',xe:'Can’t be played. Lose 5 batteries each time you draw it.'});
bad('forget','망각','Oblivion','forgetting everything','C',-1,{un:1,x:'쓸 수 없다. 손에 있는 동안 영어가 보이지 않는다.',xe:'Can’t be played. English is hidden while it’s in your hand.'});
card('type','글자','Letter','a letter, a written character','A','Z',0,{neutral:1,token:1,noimp:1,tg:1,d:4,x:'피해를 {d} 준다. 순서대로 쓰면 낱말이 완성된다. 소멸.',xe:'Deal {d} damage. Play them in order to spell the word. Vanishes.',play:async(g,c,t)=>{await g.hit(c,t);if(!g.over&&g.alive().length)await g.typed(c)}});

MT.STARTER=['slash','slash','slash','slash','slash','guard','guard','guard','guard','guard','smear','quit'];
/* order of the card pictures on the art sheets */
MT.CARD_ART='slash guard carve smear stab chain spread press ruin ambush riposte shock offer chase shield ready swap grind build warn rest watch yield store bleed repeat increase rubbing print burst sever venture dare speed review analyze deal save refill calm quit remove copy change comfort unite habit cloud curious confident order tradition revenge influence overcome complete climax shower miracle leeway memory hush predict grow passion sure endure hope perfect free slip charm widefoot bighand thinear grit wall handsoff heat dust barn porridge ankle star burn worry regret debt type forget'.split(' ');

/* ---------- powers: marks on you or an enemy ---------- */
const P=MT.POWERS={
ink:{k:'녹',e:'Rust',bad:1,x:'녹이 퍼진다. 자기 차례가 되면 체력을 {n} 잃고, 녹은 1 줄어든다.',xe:'The rust spreads. On its turn it loses {n} HP, then the Rust drops by 1.'},
str:{k:'힘',e:'Strength',x:'공격 피해가 {n} 늘어난다.',xe:'Attacks deal {n} more damage.'},
dex:{k:'민첩',e:'Dexterity',x:'카드로 얻는 방어가 {n} 늘어난다.',xe:'Cards give {n} more Block.'},
weak:{k:'약화',e:'Weak',bad:1,x:'공격 피해가 25% 줄어든다. {n}턴 남았다.',xe:'Attacks deal 25% less damage. {n} turn(s) left.'},
vuln:{k:'취약',e:'Vulnerable',bad:1,x:'공격으로 받는 피해가 50% 늘어난다. {n}턴 남았다.',xe:'Takes 50% more damage from attacks. {n} turn(s) left.'},
frail:{k:'손상',e:'Frail',bad:1,x:'얻는 방어가 25% 줄어든다. {n}턴 남았다.',xe:'Gains 25% less Block. {n} turn(s) left.'},
fog:{k:'안개',e:'Fog',bad:1,x:'카드의 영어가 보이지 않는다. {n}턴 남았다.',xe:'English on cards is hidden. {n} turn(s) left.'},
grab:{k:'발목 잡힘',e:'Held Back',bad:1,x:'다음 턴에 카드를 {n}장 덜 뽑는다.',xe:'Draw {n} fewer card(s) next turn.'},
thorns:{k:'가시',e:'Thorns',x:'공격받을 때마다 피해를 {n} 돌려준다.',xe:'Deals {n} damage back when hit.'},
regen:{k:'재생',e:'Regeneration',x:'턴이 끝날 때 체력을 {n} 회복한다.',xe:'Recovers {n} HP at the end of the turn.',onTurnEnd:async(g,p,a,n)=>{await g.heal(n);g.setPow(p,'regen',n-1)}},
stun:{k:'기절',e:'Stunned',bad:1,x:'다음 행동을 하지 못한다.',xe:'Can’t act next turn.'},
ward:{k:'방화벽',e:'Firewall',x:'나쁜 효과를 {n}번 막는다.',xe:'Blocks the next {n} bad effect(s).'},
stay:{k:'문 지키기',e:'Guarding the Door',x:'방어가 사라지지 않는다.',xe:'Its Block does not go away.'},
slip:{k:'미끄러움',e:'Slippery',x:'다음 공격 {n}번을 맞지 않는다.',xe:'The next {n} hit(s) miss.'},
cloud:{k:'먹구름',e:'Dark Clouds',x:'턴을 시작할 때마다 모든 적에게 녹이 {n} 슨다.',xe:'Apply {n} Rust to all enemies at the start of each turn.',onTurnStart:(g,p,a,n)=>g.powAll('ink',n)},
curious:{k:'호기심',e:'Curiosity',x:'턴마다 처음 정답을 맞히면 카드를 {n}장 뽑는다.',xe:'The first right answer each turn draws {n} card(s).',onRight:async(g,p,a,n)=>{if(g.t.right===1)await g.drawN(n)}},
confident:{k:'자신감',e:'Confidence',x:'정답을 맞힐 때마다 방어를 {n} 얻는다.',xe:'Every right answer gives {n} Block.',onRight:(g,p,a,n)=>g.block(n,{raw:1})},
order:{k:'질서',e:'Order',x:'턴을 시작할 때마다 글자를 2개 만든다.',xe:'Make 2 letters at the start of each turn.',onTurnStart:async(g,p,a,n)=>{for(let i=0;i<n;i++)await g.types(2)}},
ice:{k:'꽁꽁',e:'Frozen Solid',x:'방어가 다음 턴까지 사라지지 않는다.',xe:'Your Block stays through your next turn.',keepBlock:()=>999,onTurnStart:g=>g.setPow(g.P,'ice',0)},
trap:{k:'함정',e:'Trap',x:'다음 내 차례까지 적이 공격할 때마다 피해를 {n} 준다.',xe:'Until your next turn, every attack on you costs the enemy {n} HP.',onTurnStart:g=>g.setPow(g.P,'trap',0)},
shade:{k:'그림자',e:'Shadow',x:'이번 턴에 카드를 버릴 때마다 방어를 {n} 얻는다.',xe:'This turn, every card you discard gives {n} Block.',onDiscard:(g,p,a,n)=>g.block(n,{raw:1}),onRoundEnd:g=>g.setPow(g.P,'shade',0)},
seep:{k:'침투',e:'Infiltration',x:'카드를 버릴 때마다 무작위 적에게 녹이 {n} 슨다.',xe:'Every card you discard puts {n} Rust on a random enemy.',onDiscard:(g,p,a,n)=>g.alive().length?g.pow(rnd(g),'ink',n):0},
trad:{k:'전통',e:'Tradition',x:'글자가 피해를 {n} 더 준다.',xe:'Letters deal {n} more damage.',cardDmg:(g,p,v,a,n)=>a.c&&MT.def(a.c).token?v+n:v},
revenge:{k:'복수',e:'Revenge',x:'카드를 버릴 때마다 무작위 적에게 피해를 {n} 준다.',xe:'Every card you discard deals {n} damage to a random enemy.',onDiscard:(g,p,a,n)=>g.alive().length?g.hurt(rnd(g),n,{}):0},
freed:{k:'해방',e:'Liberation',x:'이번 턴 동안 모든 카드에 ‘몰래’가 붙는다.',xe:'Every card is Sneaky this turn.'},
influence:{k:'영향',e:'Influence',x:'적에게 녹이 슬 때마다 {n} 더 슨다.',xe:'Apply {n} more Rust each time.',inkUp:(g,p,v,a,n)=>v+n},
predict:{k:'예측',e:'Prediction',x:'턴을 시작할 때마다 카드를 {n}장 더 뽑고 {n}장 버린다.',xe:'At the start of each turn, draw {n} more card(s), then discard {n}.',drawCount:(g,p,v,a,n)=>v+n,onTurnStart:(g,p,a,n)=>drop(g,n,n)},
grow:{k:'성장',e:'Growth',x:'턴을 시작할 때마다 힘을 {n} 얻는다.',xe:'Gain {n} Strength at the start of each turn.',onTurnStart:(g,p,a,n)=>g.pow(g.P,'str',n)},
passion:{k:'열정',e:'Passion',x:'턴마다 전력을 {n} 더 얻고 체력을 1 잃는다.',xe:'Gain {n} more energy and lose 1 HP each turn.',onTurnStart:async(g,p,a,n)=>{g.energy(n);await g.loseHp(1)}},
passion2:{k:'열정',e:'Passion',x:'턴마다 전력을 {n} 더 얻는다.',xe:'Gain {n} more energy each turn.',onTurnStart:(g,p,a,n)=>g.energy(n)},
sure:{k:'확신',e:'Certainty',x:'신호가 카드를 두 배로 강하게 만든다.',xe:'Signal makes cards twice as strong.'},
endure:{k:'인내',e:'Endurance',x:'방어가 {n}까지 사라지지 않는다.',xe:'Up to {n} Block stays between turns.',keepBlock:(g,p,v,a,n)=>Math.max(v,n)},
hope:{k:'희망',e:'Hope',x:'쓰러지면 한 번 체력 20으로 다시 일어난다.',xe:'If you fall, get up once with 20 HP.',onDying:(g,p,v,a,n)=>{if(v)return v;g.run.hp=20;g.setPow(g.P,'hope',n-1);return '희망'}},
dust:{k:'티끌 모아 태산',e:'Dust to Mountain',x:'카드를 쓸 때마다 방어를 {n} 얻는다.',xe:'Every card played gives {n} Block.',onPlay:(g,p,a,n)=>g.block(n,{raw:1})},
twice:{k:'손이 크다',e:'Big Hands',x:'다음 카드를 한 번 더 쓴다.',xe:'Your next card is played one more time.'},
nodraw:{k:'담',e:'Walled In',x:'이번 턴에는 카드를 더 뽑을 수 없다.',xe:'You can’t draw more cards this turn.'},
tails:{k:'전선',e:'Wires',x:'전선이 {n}개 남았다. 체력이 줄면 전선도 끊어진다.',xe:'{n} wires left. They snap as it loses HP.'},
count:{k:'아흔아홉',e:'Ninety-Nine',x:'부자를 {n}명 먹었다. 백 명이 되면 아주 강해진다.',xe:'Has eaten {n} rich people. At one hundred it becomes much stronger.'},
eyes:{k:'세 번째 눈',e:'Third Eye',x:'한 턴에 카드를 4장보다 많이 쓰면 그때마다 힘을 1 얻는다.',xe:'After your 4th card in a turn, it gains 1 Strength per card.'},
sash:{k:'균형',e:'Balance',x:'한 턴에 피해를 {n} 넘게 주면 균형을 잃고 기절한다.',xe:'Deal more than {n} damage in one turn and he loses his balance, stunned.'},
looming:{k:'커지는 그림자',e:'Growing Shadow',x:'쳐다볼수록 커진다. 이 적을 공격할 때마다 힘이 1 늘어난다.',xe:'The more you look, the bigger it gets. Each attack on it gives it 1 Strength.'},
copycat:{k:'흉내',e:'Copycat',x:'지난 턴에 네가 준 가장 큰 피해를 그대로 따라 한다.',xe:'It copies the biggest hit you dealt last turn.'},
sack:{k:'그물',e:'Net',x:'카드를 {n}장 훔쳤다. 피해를 20 주면 돌려준다.',xe:'Stole {n} card(s). Deal 20 damage to get them back.'},
whisper:{k:'속삭임',e:'Whisper',x:'계획을 말로만 알려 준다. 듣고 알아맞혀야 한다.',xe:'It only tells you its plan out loud. Listen and work it out.'},
record:{k:'기록',e:'Records',x:'네가 가장 많이 쓴 카드 종류를 기록한다. 지금까지 {n}장.',xe:'It records the card type you use most. {n} so far.'},
judge:{k:'검열',e:'Censorship',x:'틀린 말을 싫어한다. 정답을 맞히면 이번 턴의 공격이 절반이 된다.',xe:'It hates wrong words. Answer right and its attack this turn is halved.'},
toll:{k:'종소리',e:'Bell Toll',x:'{n}턴 뒤에 큰 종이 울린다.',xe:'The great bell rings in {n} turn(s).'},
story:{k:'이야기',e:'The Story',x:'절정이 오기 전에 정답을 3번 맞히면 절정의 피해가 절반이 된다.',xe:'Get 3 right answers before the climax and its damage is halved.'},
cracked:{k:'금이 감',e:'Cracked',x:'하얀 얼굴에 금이 갔다. 이제 더 세게 때린다.',xe:'The white face has cracked. Now it hits harder.'}};
for(const k of ['freed','nodraw'])P[k].onRoundEnd=(g)=>g.setPow(g.P,k,0);

MT.KEYS={
몰래:{e:'Sneaky',x:'내 차례에 이 카드를 버리면 전력을 쓰지 않고 저절로 쓰인다.',xe:'“secretly”. Throw this card away on your turn and it plays itself for free.'},
소멸:{e:'Vanish',x:'이번 전투 동안 덱에서 사라진다.',xe:'Gone for the rest of this fight.'},
신호:{e:'Signal',x:'정답을 맞히면 신호가 잡힌다. 신호가 1칸 있으면 다음 공격이나 방어 카드의 효과가 50% 커진다.',xe:'You get Signal for right answers. Each bar makes your next attack or block card 50% stronger.'},
글자:{e:'Letter',x:'빛나는 유리 글자다. 비용이 0인 작은 공격 카드다. 순서대로 쓰면 낱말이 완성되고, 모든 적이 피해를 6 받는다.',xe:'A letter of glowing glass: a small attack that costs 0. Play them in order to spell a word, and the word deals 6 damage to all enemies.'},
방어:{e:'Block',x:'다음 내 차례까지 피해를 막아 준다.',xe:'Stops damage until your next turn.'},
실수:{e:'Mistake',x:'아무 효과도 없는 나쁜 카드다.',xe:'A bad card that does nothing.'}};
/* ---------- grammar on cards: each rule is written with the grammar it teaches ---------- */
const foeAtk=g=>g.alive().some(e=>e.int&&e.int.d!=null),tOr=(g,t)=>t&&t.hp>0?t:(g.alive()[0]||null);
MT.ENCHANT={
b1g0:{x:'이 카드를 쓰다가 멈추고 방어를 4 얻는다.',xe:'Partway through this card, you stop and gain 4 Block.',run:g=>g.block(4,{raw:1})},
b1g1:{x:'이 카드를 쓰고 나서 카드를 1장 뽑는다.',xe:'After playing this card, draw 1 card.',run:g=>g.drawN(1)},
b1g2:{x:'비용은 같은데 효과가 더 크다. (+3)',xe:'The cost is the same, but the effect is bigger. (+3)',plus:()=>3},
b1g3:{x:'적을 막으려고 약화를 1 건다.',xe:'To stop the enemy, it applies 1 Weak.',run:(g,c,t)=>g.pow(tOr(g,t),'weak',1)},
b1g4:{x:'더 강하게 쓰려면 이번 턴에 가장 먼저 써야 한다. (+5)',xe:'If you want it stronger, you have to play it first this turn. (+5)',plus:(g,c)=>(c.res?g.t.played<=1:g.t.played<1)?5:0},
b1g5:{x:'힘을 쓰느라고 체력을 1 잃는다. 대신 효과가 6 커진다.',xe:'Busy using your strength, you lose 1 HP. In exchange, +6.',plus:()=>6,run:g=>g.loseHp(1)},
b1g6:{x:'적에게 녹이 슬어 있어야 효과가 5 커진다.',xe:'Only if the enemy has Rust on it does the effect grow by 5.',plus:(g,c,t)=>(t?t.pw.ink:g.alive().some(e=>e.pw.ink))?5:0},
b1g7:{x:'적이 공격할까 봐 방어를 5 얻는다.',xe:'Worried the enemy might attack, you gain 5 Block. (only if one is about to)',run:g=>foeAtk(g)&&g.block(5,{raw:1})},
b1g8:{x:'카드를 1장 뽑거나 방어를 5 얻는다.',xe:'Draw 1 card or gain 5 Block.',run:async g=>{const i=await g.ui.option({k:'하나를 고르세요.',e:'Pick one.',o:[['카드를 1장 뽑는다','Draw 1 card'],['방어를 5 얻는다','Gain 5 Block']]});if(i===1)await g.block(5,{raw:1});else await g.drawN(1)}},
b1g9:{x:'이 카드를 뽑자마자 방어를 3 얻는다.',xe:'As soon as you draw this card, gain 3 Block.'},
b1g10:{x:'쓰면 쓸수록 강해진다. (쓸 때마다 +2)',xe:'The more you play it, the stronger it gets. (+2 each time)',run:(g,c)=>{c.g=(c.g||0)+2}},
b1g11:{x:'녹이 번져서 모든 적에게 2씩 슨다.',xe:'The rust spreads, so every enemy gets 2 Rust.',run:g=>g.powAll('ink',2)},
b1g12:{x:'운이 좋아서 그런지 가끔 카드가 1장 더 들어온다. (50%)',xe:'Maybe because you’re lucky, sometimes an extra card comes in. (50%)',run:async g=>{if(g.d.chance(.5))await g.drawN(1)}},
b1g13:{x:'지난번에는 약하더니 이번에는 강하다. (두 번째마다 +8)',xe:'Last time it was weak, but this time it’s strong. (+8 every second play)',plus:(g,c)=>(c.uses||0)%2===1?8:0},
b1g14:{x:'어떤 효과가 나올지 모른다.',xe:'You don’t know which effect will come out. (random)',run:async(g,c,t)=>{const r=g.d.int(0,3);if(r===0)await g.drawN(1);else if(r===1)await g.block(7,{raw:1});else if(r===2)await g.imprint(1);else await g.pow(tOr(g,t),'ink',5)}},
b1g15:{x:'이 카드를 쓰면서 적에게 녹물을 뿌린다. (녹 2)',xe:'While playing this card, you spray rust water at an enemy. (2 Rust)',run:(g,c,t)=>g.pow(tOr(g,t),'ink',2)},
b1g16:{x:'뒤집어 보니까 글자가 하나 숨어 있었다.',xe:'I flipped it over and found a letter hidden there.',run:g=>g.types(1)},
b1g17:{x:'체력이 절반보다 적으면 효과가 6 커진다.',xe:'If your HP is below half, the effect grows by 6.',plus:g=>g.run.hp<g.run.maxHp/2?6:0},
b1g18:{x:'언제 쓰든지 효과가 3 커진다.',xe:'No matter when you play it, the effect grows by 3.',plus:()=>3},
b1g19:{x:'효과가 2 커지는 데다가 카드도 1장 뽑는다.',xe:'The effect grows by 2, and on top of that you draw a card.',plus:()=>2,run:g=>g.drawN(1)},
b1g20:{x:'전력을 쓰는 대신에 체력을 3 잃는다.',xe:'Instead of using energy, you lose 3 HP.'},
b1g21:{x:'전력이 없어도 쓸 수 있다. (+1, 모자란 전력 1마다 체력 -2)',xe:'You can play it even if you have no energy. (+1; −2 HP per missing energy)',plus:()=>1},
b1g22:{x:'이 카드를 쓰는 김에 방어도 4 얻는다.',xe:'While you’re at it, you gain 4 Block too.',run:g=>g.block(4,{raw:1})},
b1g23:{x:'적에게 맞는 바람에 이 카드가 손으로 튀어나온다. (+1)',xe:'Because an enemy suddenly hits you, this card pops back into your hand. (+1)',plus:()=>1},
b1g24:{x:'손에 든 채로 다음 턴을 맞는다. (+1)',xe:'You meet the next turn still holding it. (+1)',plus:()=>1},
b2g0:{x:'신호가 있는 덕분에 전력을 1 돌려받는다.',xe:'Thanks to your Signal, you get 1 energy back.',run:(g,c)=>{if(c.hot)g.energy(1)}},
b2g1:{x:'다음 카드가 강해지도록 신호를 1칸 얻는다.',xe:'So that the next card gets stronger, you gain 1 Signal.',run:g=>g.imprint(1)},
b2g2:{x:'적이 공격하지 않길래 더 세게 썼다. (+5)',xe:'I saw the enemy wasn’t attacking, so I used it harder. (+5)',plus:g=>foeAtk(g)?0:5},
b2g3:{x:'약해지더라도 이 카드의 효과는 줄지 않는다. (+2)',xe:'Even if you are weakened, this card’s effect doesn’t shrink. (+2)',plus:()=>2},
b2g4:{x:'자꾸 쓰다 보면 비용이 줄어든다. (+1, 두 번 쓸 때마다 비용 -1)',xe:'If you keep using it, its cost goes down. (+1; costs 1 less every two plays)',plus:()=>1},
b2g5:{x:'미리 준비해 놓아서 첫 손에 들어온다. (+1)',xe:'It was prepared ahead of time, so it comes in your first hand. (+1)',plus:()=>1},
b2g6:{x:'다음 턴에 카드를 1장 더 뽑기로 했다.',xe:'You decided to draw 1 more card next turn.',run:g=>{g.next.draw++}},
b2g7:{x:'전력 1만 쓰면 된다. (비용이 1 이하이면 +3)',xe:'You just have to pay 1 energy. (+3 if it already costs 1 or less)',plus:(g,c)=>{const v=MT.val(c,'c');return v!=='X'&&v<=1?3:0}},
b2g8:{x:'적을 떨게 해서 힘을 1 낮춘다.',xe:'It makes the enemy tremble and lose 1 Strength.',run:(g,c,t)=>g.pow(tOr(g,t),'str',-1)},
b2g9:{x:'세 번 쓰면 훨씬 강해지게 된다. (+7)',xe:'Once you’ve played it three times, it ends up much stronger. (+7)',plus:(g,c)=>(c.uses||0)>=3?7:0},
b2g10:{x:'이번 전투에서 맞은 적이 있으면 효과가 4 커진다.',xe:'If you have been hit in this fight, the effect grows by 4.',plus:g=>g.tot.hitOnce?4:0},
b2g11:{x:'적이 녹슬어 있으면 카드를 1장 뽑는다.',xe:'If the enemy is rusted, draw 1 card.',run:async(g,c,t)=>{if(t?t.pw.ink:g.alive().some(e=>e.pw.ink))await g.drawN(1)}},
b2g12:{x:'턴이 지나면서 점점 강해져 간다. (턴마다 +1)',xe:'It keeps getting stronger as the turns go by. (+1 per turn)',plus:g=>Math.min(9,g.turn)},
b2g13:{x:'한 장을 써도 두 장을 쓴 셈이다. (+2)',xe:'Playing one basically counts as playing two. (+2)',plus:()=>2},
b2g14:{x:'지금까지 모아 온 신호만큼 강해진다. (1칸마다 +2)',xe:'It gets stronger by the Signal you have been collecting. (+2 per bar)',plus:g=>g.imp*2},
b2g15:{x:'버려질 뻔했지만 손에 남는다. (+1, 전투마다 한 번, 비용 -1)',xe:'It was almost discarded, but it stays in your hand. (+1; once per fight, costs 1 less)',plus:()=>1},
b2g16:{x:'적들이 겁을 먹었나 보다. (모든 적에게 약화 1)',xe:'The enemies must be scared. (1 Weak to all)',run:g=>g.powAll('weak',1)},
b2g17:{x:'많이 맞은 적은 쓰러지기 마련이다. (맞은 횟수만큼 +1, 최대 8)',xe:'An enemy that’s been hit a lot is bound to fall. (+1 per hit taken, up to 8)',plus:(g,c,t)=>t?Math.min(8,t.hits||0):0},
b2g18:{x:'적이 힘을 모으는 모양이다. 공격하지 않을 때 방어를 6 얻는다.',xe:'It looks like the enemy is gathering strength. When it isn’t attacking, gain 6 Block.',run:g=>!foeAtk(g)&&g.block(6,{raw:1})},
b2g19:{x:'한 번에 다 써 버린다. (+10, 소멸)',xe:'You use it all up at once. (+10, then it vanishes)',plus:()=>10},
b2g20:{x:'약해 보이지만 강하다. (+4)',xe:'It looks weak, but it’s strong. (+4)',plus:()=>4},
b2g21:{x:'공격하는 척하면서 방어를 5 얻는다.',xe:'While pretending to attack, you gain 5 Block.',run:g=>g.block(5,{raw:1})},
b2g22:{x:'한 번 더 쓰일지도 모른다. (35%)',xe:'It might be played one more time. (35%)'},
b2g23:{x:'전력을 1 남겨 둔다. 다음 턴에 쓸 수 있다.',xe:'You leave 1 energy saved up. You can use it next turn.',run:g=>{g.next.en++}},
b2g24:{x:'빗나갈 리가 없다. 적의 방어를 무시한다. (+2)',xe:'There’s no way it misses. It ignores enemy Block. (+2)',plus:()=>2}};
/* the same for the foundation: easy sentences, small effects */
Object.assign(MT.ENCHANT,{
f01:{x:'다음 턴에 카드를 1장 더 뽑을 거예요.',xe:'Next turn you will draw 1 more card.',run:g=>{g.next.draw++}},
f02:{x:'카드를 뽑을까요? 방어를 얻을까요?',xe:'Shall we draw a card, or gain 5 Block? (you choose)',run:async g=>{const i=await g.ui.option({k:'뭐 할까요?',e:'What shall we do?',o:[['카드를 뽑을까요?','Draw 1 card'],['방어를 얻을까요?','Gain 5 Block']]});if(i===1)await g.block(5,{raw:1});else await g.drawN(1)}},
f03:{x:'이 카드를 쓰고 방어를 3 얻어요.',xe:'You play this card and gain 3 Block.',run:g=>g.block(3,{raw:1})},
f04:{x:'체력을 1 잃지만 효과가 5 커져요.',xe:'You lose 1 HP, but the effect grows by 5.',plus:()=>5,run:g=>g.loseHp(1)},
f05:{x:'녹이 슬어서 적이 아파요. (녹 2)',xe:'The enemy gets rusty, so it hurts. (2 Rust)',run:(g,c,t)=>g.pow(tOr(g,t),'ink',2)},
f06:{x:'적이 세게 못 때려요. (약화 1)',xe:'The enemy can’t hit hard. (1 Weak)',run:(g,c,t)=>g.pow(tOr(g,t),'weak',1)},
f07:{x:'카드를 1장 더 뽑을 수 있어요.',xe:'You can draw 1 more card.',run:g=>g.drawN(1)},
f08:{x:'가장 먼저 써야 해요. 그러면 5 더 강해요.',xe:'You have to play it first this turn. Then it’s 5 stronger.',plus:(g,c)=>(c.res?g.t.played<=1:g.t.played<1)?5:0},
f09:{x:'글자를 찾으러 가요. (글자 1개)',xe:'You go to look for a letter. (make 1)',run:g=>g.types(1)},
f10:{x:'저를 지켜 주세요. (방어 4)',xe:'Please protect me. (4 Block)',run:g=>g.block(4,{raw:1})},
f11:{x:'때리지 마세요! (적의 힘 -1)',xe:'Please don’t hit me! (enemy Strength −1)',run:(g,c,t)=>g.pow(tOr(g,t),'str',-1)},
f12:{x:'적이 공격을 준비하고 있어요. 그때 방어를 6 얻어요.',xe:'When the enemy is getting ready to attack, you gain 6 Block.',run:g=>foeAtk(g)&&g.block(6,{raw:1})},
f13:{x:'체력이 절반보다 적으면 6 더 강해요.',xe:'If your HP is below half, it’s 6 stronger.',plus:g=>g.run.hp<g.run.maxHp/2?6:0},
f14:{x:'녹물로 그려요. (녹 3)',xe:'You draw with rust water. (3 Rust)',run:(g,c,t)=>g.pow(tOr(g,t),'ink',3)},
f15:{x:'모든 적한테 녹물을 뿌려요. (녹 2)',xe:'You spray rust water at every enemy. (2 Rust)',run:g=>g.powAll('ink',2)},
f16:{x:'첫 번째 턴부터 세 번째 턴까지 4 더 강해요.',xe:'From turn 1 to turn 3 it’s 4 stronger.',plus:g=>g.turn<=3?4:0},
f17:{x:'강한 카드예요. (+3)',xe:'It’s a strong card. (+3)',plus:()=>3},
f18:{x:'공격하는 적한테 4 더 강해요.',xe:'It’s 4 stronger against an enemy that is attacking.',plus:(g,c,t)=>(t?t.int&&t.int.d!=null:foeAtk(g))?4:0},
f19:{x:'녹이 슨 적한테 4 더 강해요.',xe:'It’s 4 stronger against an enemy that has got rusty.',plus:(g,c,t)=>(t?t.pw.ink:g.alive().some(e=>e.pw.ink))?4:0},
f20:{x:'다음 턴에 쓸 방어를 5 남겨요.',xe:'You save 5 Block to use next turn.',run:g=>{g.next.block+=5}},
f21:{x:'카드를 버리는 것이 좋아요. (이번 턴에 버린 카드마다 +2)',xe:'Throwing cards away is good. (+2 for each card you discarded this turn)',plus:g=>g.t.disc*2},
f22:{x:'적이 움직이기 전에 방어를 4 얻어요.',xe:'Before the enemy moves, you gain 4 Block.',run:g=>g.block(4,{raw:1})},
f23:{x:'이 카드를 쓴 후에 카드를 1장 뽑아요.',xe:'After you play this card, you draw 1.',run:g=>g.drawN(1)},
f24:{x:'손에 카드가 별로 없을 때 5 더 강해요. (3장 이하)',xe:'When you have few cards in hand, it’s 5 stronger. (3 or fewer)',plus:g=>g.hand.length<=3?5:0},
f25:{x:'한번 써 보세요. 무슨 일이 생길까요?',xe:'Try it once. What will happen? (a random bonus)',run:async(g,c,t)=>{const r=g.d.int(0,3);if(r===0)await g.drawN(1);else if(r===1)await g.block(7,{raw:1});else if(r===2)await g.imprint(1);else await g.pow(tOr(g,t),'ink',5)}},
f26:{x:'다른 카드보다 3 더 강해요.',xe:'It’s 3 stronger than other cards.',plus:()=>3},
f27:{x:'적이 하나밖에 없으면 4 더 강해요.',xe:'If there is only one enemy, it’s 4 stronger.',plus:g=>g.alive().length===1?4:0},
f28:{x:'조금 쉬어도 돼요. (방어 4)',xe:'You may rest a little. (4 Block)',run:g=>g.block(4,{raw:1})},
f29:{x:'여기에서 지면 안 돼요! (체력이 절반보다 적으면 +6)',xe:'You must not lose here! (+6 if your HP is below half)',plus:g=>g.run.hp<g.run.maxHp/2?6:0},
f30:{x:'다음 턴에 카드를 1장 더 줄게요.',xe:'I’ll give you 1 more card next turn.',run:g=>{g.next.draw++}},
f31:{x:'와, 정말 강하네요! (+3)',xe:'Wow, it’s really strong! (+3)',plus:()=>3},
f32:{x:'스승님이 도와주세요. (신호 1칸)',xe:'Your teacher helps you. (1 Signal)',run:g=>g.imprint(1)},
f33:{x:'오늘은 운이 좋을 것 같아요. (50%로 카드 1장)',xe:'I think you’ll be lucky today. (50% to draw 1 card)',run:async g=>{if(g.d.chance(.5))await g.drawN(1)}},
f34:{x:'녹 때문에 적이 약해요. (약화 1)',xe:'Because of the rust, the enemy is weak. (1 Weak)',run:(g,c,t)=>g.pow(tOr(g,t),'weak',1)},
f35:{x:'적이 공격하지 않는 동안 방어를 6 얻어요.',xe:'While the enemy isn’t attacking, you gain 6 Block.',run:g=>!foeAtk(g)&&g.block(6,{raw:1})},
f36:{x:'쓸 때마다 점점 강해져요. (+2)',xe:'It gets stronger every time you play it. (+2)',run:(g,c)=>{c.g=(c.g||0)+2}},
f37:{x:'싸움을 시작한 지 세 턴이 지나면 5 더 강해요.',xe:'Once three turns have passed since the fight began, it’s 5 stronger.',plus:g=>g.turn>3?5:0},
f38:{x:'칼처럼 날카로워요. (+3)',xe:'It’s sharp, like a knife. (+3)',plus:()=>3},
f39:{x:'카드나 방어를 고르세요.',xe:'Choose: 1 card, or 5 Block.',run:async g=>{const i=await g.ui.option({k:'하나를 고르세요.',e:'Pick one.',o:[['카드 1장','Draw 1 card'],['방어 5','Gain 5 Block']]});if(i===1)await g.block(5,{raw:1});else await g.drawN(1)}},
f40:{x:'신호 한 칸마다 2 더 강해요.',xe:'It’s 2 stronger for every bar of Signal you have.',plus:g=>g.imp*2},
f41:{x:'무슨 일이 생기는지 보세요.',xe:'See what happens. (a random bonus)',run:async(g,c,t)=>{const r=g.d.int(0,3);if(r===0)await g.drawN(1);else if(r===1)await g.block(7,{raw:1});else if(r===2)await g.imprint(1);else await g.pow(tOr(g,t),'ink',5)}},
f42:{x:'야, 비켜! (약화 1)',xe:'Hey, move! (1 Weak)',run:(g,c,t)=>g.pow(tOr(g,t),'weak',1)},
f43:{x:'적의 힘이 1 줄어든다.',xe:'The enemy’s Strength drops by 1.',run:(g,c,t)=>g.pow(tOr(g,t),'str',-1)},
f44:{x:'이 카드가 강하다고 해요. (+4)',xe:'They say this card is strong. (+4)',plus:()=>4},
f45:{x:'스승님이 막으라고 하셨어요. (방어 5)',xe:'Your teacher told you to block. (5 Block)',run:g=>g.block(5,{raw:1})},
f46:{x:'녹이 번진대요. (모든 적에게 녹 2)',xe:'They say the rust spreads. (2 Rust on every enemy)',run:g=>g.powAll('ink',2)}});
MT.canEnchant=(c,id)=>{const d=MT.def(c);if('XC'.includes(d.t)||c.en)return false;const e=MT.ENCHANT[id];const num=d.d!=null||d.b!=null;if(id==='b2g24'&&d.t!=='A')return false;if(id==='b2g19'&&d.t==='P')return false;if(e.plus&&!e.run)return num&&!(d.d===0&&d.b==null);if(d.t==='P')return id==='b2g5'||!!e.run;return true};
})(typeof window!=='undefined'?window:globalThis);
