/* items.js: relics, everyday goods used as potions, spirits and events */
(function(R){
const MT=R.MT=R.MT||{};const L=MT.RELICS={};
const rel=(id,k,e,r,x,xe,o)=>{L[id]={id,k,e,r,x,xe,...o}};
const t1=f=>(g,r)=>g.turn===1?f(g,r):0;
/* throw away as many cards as you like and draw the same number */
const swapAny=async g=>{if(!g.hand.length)return;const p=await g.choose({list:g.hand,n:g.hand.length,min:0,k:'버릴 카드를 고르세요. 그만큼 다시 뽑습니다.',e:'Choose any number of cards to discard. You draw that many.',why:'swap'});let n=0;for(const c of p)if(!g.over&&g.hand.includes(c)){await g.discard(c);n++}if(n&&!g.over)await g.drawN(n)};
rel('knife','낡은 유리칼','Old Glass Cutter','B','첫 턴에 카드를 2장 더 뽑는다.','Draw 2 more cards on the first turn.',{drawCount:(g,r,v)=>g.turn===1?v+2:v});
rel('inkstone','녹슨 물통','Rusty Water Can','C','전투를 시작할 때 모든 적에게 녹이 4 슨다.','Start each fight by applying 4 Rust to all enemies.',{onStart:g=>g.powAll('ink',4)});
rel('lamp','라디오','Radio','C','전투를 시작할 때 신호를 2칸 얻는다.','Start each fight with 2 Signal.',{onStart:g=>g.imprint(2)});
rel('shoes','운동화','Sneakers','C','전투를 시작할 때 민첩을 1 얻는다.','Start each fight with 1 Dexterity.',{onStart:g=>g.pow(g.P,'dex',1)});
rel('coins','돼지 저금통','Piggy Bank','C','건전지를 120개 얻는다.','Gain 120 batteries.',{get:run=>{run.gold+=120}});
rel('ricecake','통조림','Canned Food','C','최대 체력이 8 늘어난다.','Raise your max HP by 8.',{get:run=>MT.addMax(run,8)});
rel('bandage','붕대','Bandage','C','전투를 시작할 때 체력을 2 회복한다.','Recover 2 HP at the start of each fight.',{onStart:g=>g.heal(2)});
rel('umbrella','우산','Umbrella','C','전투를 시작할 때 방어를 10 얻는다.','Start each fight with 10 Block.',{onTurnStart:t1(g=>g.block(10,{raw:1}))});
rel('bells','새총','Slingshot','U','내 차례에 카드를 버릴 때마다 무작위 적에게 피해를 3 준다.','Every card you discard on your turn deals 3 damage to a random enemy.',{onDiscard:g=>g.alive().length?g.hurt(g.d.pick(g.alive()),3,{}):0});
rel('tag','권투 장갑','Boxing Gloves','C','강적이나 우두머리와 싸울 때 힘을 2 얻고 시작한다.','Start fights against elites and bosses with 2 Strength.',{onStart:g=>g.kind!=='enemy'&&g.pow(g.P,'str',2)});
rel('needles','철조망','Barbed Wire','C','가시를 3 얻고 전투를 시작한다.','Start each fight with 3 Thorns.',{onStart:g=>g.pow(g.P,'thorns',3)});
rel('notes','메모지','Sticky Notes','C','오답이 나와도 방어를 5 얻는다. 실수에서 배운다.','A wrong answer still gives 5 Block. You learn from mistakes.',{onWrong:g=>g.block(5,{raw:1})});
rel('earphones','이어폰','Earphones','C','글자를 보지 않고 듣기만으로 맞히면 신호를 1칸 더 얻는다.','Get an answer right by ear alone and gain 1 more Signal.',{onRight:(g,r,a)=>a.kind==='ear'&&g.imprint(1)});
rel('warmer','손난로','Hand Warmer','C','턴이 끝날 때 남은 전력을 1까지 다음 턴에 쓴다.','Carry up to 1 unused energy into the next turn.',{onTurnEnd:g=>{const k=Math.min(1,g.en);g.saved=Math.max(g.saved||0,k);if(k){g.src=null;g.fx('relic',{id:'warmer'})}}});
rel('talisman','회로 부적','Circuit Charm','U','전투마다 첫 번째 나쁜 효과를 막는다.','Blocks the first bad effect in each fight.',{onStart:(g,r)=>{r.n=1},ward:(g,r,v)=>{if(v)return v;if(r.n){r.n=0;return true}return v}});
rel('glass','모래시계','Hourglass','U','턴을 시작할 때마다 모든 적에게 피해를 3 준다.','Deal 3 damage to all enemies at the start of each turn.',{onTurnStart:async g=>{for(const e of g.alive())await g.hurt(e,3,{})}});
rel('lens','돋보기','Magnifying Glass','U','정답을 맞힌 턴에는 공격 피해가 2 늘어난다.','On turns with a right answer, attacks deal 2 more damage.',{cardDmg:(g,r,v)=>g.t.right?v+2:v});
rel('scissors','가위','Scissors','U','내 차례에 카드를 버릴 때마다 방어를 3 얻는다.','Gain 3 Block for every card you discard on your turn.',{onDiscard:g=>g.block(3,{raw:1})});
rel('mask','방독면','Gas Mask','U','공격 카드를 10장 쓸 때마다 그 공격의 피해가 두 배가 된다.','Every 10th attack card deals double damage.',{cnt:r=>r.n||0,cardDmg:(g,r,v)=>r.n===9?v*2:v,onPlay:(g,r,a)=>{if(MT.def(a.c).t==='A')r.n=((r.n||0)+1)%10}});
rel('lantern','손전등','Flashlight','U','첫 턴에 전력을 1 더 얻는다.','Gain 1 more energy on the first turn.',{onTurnStart:t1(g=>g.energy(1))});
rel('herbs','구급상자','First-Aid Kit','U','물건을 쓸 때마다 체력을 5 회복한다.','Recover 5 HP whenever you use an item.',{onPotion:g=>g.heal(5)});
rel('key','열쇠 꾸러미','Bunch of Keys','U','보물 상자에서 유물을 하나 더 얻는다.','Treasure chests give 1 more relic.');
rel('scarf','목도리','Scarf','U','쉴 때 체력을 12 더 회복한다.','Recover 12 more HP when you rest.');
rel('skein','구리 전선','Copper Wire','U','뿌리가 같은 낱말 카드를 이어서 쓰면 방어를 5 얻는다.','Play two cards in a row whose words share a root and gain 5 Block.',{onLink:g=>g.block(5,{raw:1})});
rel('typecase','글자 상자','Box of Letters','U','전투를 시작할 때 글자를 2개 만든다.','Start each fight with 2 letters.',{onTurnStart:t1(g=>g.types(2))});
rel('abacus','주판','Abacus','U','가게의 모든 물건이 20% 싸진다.','Everything in shops is 20% cheaper.');
rel('compass','나침반','Compass','U','물음표 방에 들어갈 때마다 체력을 5 회복한다.','Recover 5 HP whenever you enter a “?” room.');
rel('calendar','달력','Tear-Off Calendar','U','7번째 턴이 끝나면 모든 적에게 피해를 45 준다.','At the end of turn 7, deal 45 damage to all enemies.',{onTurnEnd:async g=>{if(g.turn===7)for(const e of g.alive())await g.hurt(e,45,{})}});
rel('metaltype','변압기','Transformer','R','글자가 주는 피해가 4 늘어난다.','Letters deal 4 more damage.',{cardDmg:(g,r,v,a)=>a.c&&MT.def(a.c).token?v+4:v});
rel('seal','안테나','Antenna','R','턴마다 첫 번째 신호는 써도 사라지지 않는다.','The first Signal you use each turn isn’t used up.',{onTurnStart:(g,r)=>{r.n=1},freeImp:(g,r,v)=>{if(v)return v;if(r.n){r.n=0;return true}return v}});
rel('tigerclaw','기계 팔','Mechanical Arm','R','전투를 시작할 때 힘을 2 얻는다.','Start each fight with 2 Strength.',{onStart:g=>g.pow(g.P,'str',2)});
rel('turtle','방탄조끼','Bulletproof Vest','R','턴이 시작돼도 방어가 10까지 남는다.','Up to 10 Block stays when a new turn starts.',{keepBlock:(g,r,v)=>Math.max(v,10)});
rel('pearl','카세트테이프','Cassette Tape','R','전투마다 처음 쓰는 카드를 한 번 더 쓴다.','The first card you play each fight is played one more time.',{replay:(g,r,v)=>g.tot.played===1?v+1:v});
rel('ginseng','태엽 심장','Clockwork Heart','R','쓰러지면 한 번 체력 절반으로 되살아난다.','If you fall, come back once with half your HP.',{onDying:(g,r,v)=>{if(v)return v;if(r.used)return v;r.used=1;g.run.hp=Math.floor(g.run.maxHp/2);return '태엽 심장'}});
rel('silverknife','톱니바퀴','Cogwheel','R','한 턴에 공격 카드를 3장 쓸 때마다 힘을 1 얻는다.','Every 3 attack cards in one turn give 1 Strength.',{onPlay:(g,r,a)=>MT.def(a.c).t==='A'&&g.t.atk%3===0?g.pow(g.P,'str',1):0});
rel('zither','기타','Guitar','R','한 턴에 스킬 카드를 3장 쓸 때마다 모든 적에게 피해를 7 준다.','Every 3 skill cards in one turn deal 7 damage to all enemies.',{onPlay:async(g,r,a)=>{if(MT.def(a.c).t==='S'&&g.t.skill%3===0)for(const e of g.alive())await g.hurt(e,7,{})}});
rel('brazier','공구 상자','Toolbox','R','쉬는 곳에서 카드를 2장 고칠 수 있다.','At rest sites you can fix up 2 cards.');
rel('cloth','배낭','Backpack','S','물건을 2개 더 들고 다닐 수 있다.','Carry 2 more items.',{get:run=>{run.potions.push(null,null)}});
rel('recorder','녹음기','Recorder','S','턴마다 문장을 하나 더 풀 수 있다.','Answer 1 more sentence each turn.');
rel('goldaxe','전기 도끼','Electric Axe','X','턴마다 전력을 1 더 얻는다. 더 이상 건전지를 얻을 수 없다.','Gain 1 more energy each turn. You can no longer gain batteries.',{en:1,nogold:1});
rel('silveraxe','은색 도끼','Silver Axe','X','카드 3장을 고친다. 최대 체력이 6 줄어든다.','Fix up 3 cards. Your max HP drops by 6.',{get:run=>MT.addMax(run,-6),todo:['up',3]});
rel('ironaxe','평범한 도끼','Ordinary Axe','X','정직에 대한 상이다. 최대 체력이 10 늘어나고 건전지를 60개 얻는다.','A reward for honesty. Max HP +10 and 60 batteries.',{get:run=>{MT.addMax(run,10);run.gold+=60}});
rel('redthread','붉은 실','Red Thread','X','턴마다 카드를 1장 더 뽑는다. 덱에 걱정이 2장 들어간다.','Draw 1 more card each turn. Adds 2 Worries to your deck.',{drawCount:(g,r,v)=>v+1,get:run=>{run.deck.push(MT.mkCard('worry'),MT.mkCard('worry'))}});
rel('soup','미역국','Seaweed Soup','X','체력을 모두 회복하고 최대 체력이 12 늘어난다.','Recover all HP and raise your max HP by 12.',{get:run=>{MT.addMax(run,12);run.hp=run.maxHp}});
rel('babycoat','아기 옷','Baby Clothes','X','전투마다 첫 번째 공격을 피한다.','Avoid the first hit in each fight.',{onStart:g=>g.pow(g.P,'slip',1)});
rel('coral','전선 산호','Wire Coral','X','턴마다 전력을 1 더 얻는다. 쉬는 곳에서 체력을 회복할 수 없다.','Gain 1 more energy each turn. You can’t recover HP at rest sites.',{en:1,norest:1});
rel('clam','진주 조개','Pearl Clam','X','희귀 카드 1장을 고르고, 카드 1장을 덱에서 없앤다.','Choose a rare card, and remove a card from your deck.',{todo:['rare',1,'cut',1]});
rel('scale','빛나는 비늘','Glowing Scale','X','턴을 시작할 때마다 방어를 6 얻는다.','Gain 6 Block at the start of each turn.',{onTurnStart:g=>g.block(6,{raw:1})});
/* ---------- the second load: things from the product lists of the reading test (w: the product word, its advert stands in the tooltip). cnt: a number shown on the picture ---------- */
const zero=(g,c)=>!MT.def(c).un&&!MT.def(c).eth&&!c.eth&&g.costOf(c)===0;
const note=(g,id)=>{g.src=null;g.fx('relic',{id})};
const every=(n,f,only)=>({cnt:r=>r.n||0,onPlay:async(g,r,a)=>{if(only&&MT.def(a.c).t!==only)return;r.n=((r.n||0)+1)%n;if(!r.n)await f(g)}});
rel('bike','자전거','Bicycle','C','바퀴를 돌려서 전기를 만든다. 공격 카드를 6장 쓸 때마다 전력을 1 얻는다.','Its wheels make electricity. Every 6 attack cards give 1 energy.',every(6,g=>g.energy(1),'A'));
rel('chair','의자','Folding Chair','C','두 번째 턴을 시작할 때 방어를 14 얻는다.','Gain 14 Block at the start of your second turn.',{onTurnStart:g=>g.turn===2?g.block(14,{raw:1}):0});
rel('pillow','베개','Pillow','C','쉬는 곳에 들르면 다음 전투의 첫 턴에 전력을 2 더 얻고 카드를 2장 더 뽑는다.','After a rest site, the first turn of your next fight gives 2 more energy and 2 more cards.',{cnt:r=>r.n?'!':0,onRest:(run,r)=>{r.n=1},onTurnStart:async(g,r)=>{if(g.turn===1&&r.n){r.n=0;g.energy(2);await g.drawN(2)}}});
rel('ring','반지','Ring','C','약속을 떠올리면 힘이 난다. 체력이 절반보다 적으면 공격 피해가 3 늘어난다.','Remembering a promise gives you strength. Below half your HP, attacks deal 3 more damage.',{cardDmg:(g,r,v)=>g.run.hp<g.run.maxHp/2?v+3:v});
rel('clock','시계','Wristwatch','U','한 턴에 카드를 3장까지만 쓰면 다음 턴에 카드를 2장 더 뽑는다.','Play no more than 3 cards in a turn and you draw 2 more next turn.',{onTurnEnd:g=>{if(g.t.played<=3){g.next.draw+=2;note(g,'clock')}}});
rel('laptop','노트북','Laptop','U','카드를 8장 쓸 때마다 카드를 1장 뽑는다.','Every 8 cards you play draw 1 card.',every(8,g=>g.drawN(1)));
rel('washer','세탁기','Washing Machine','U','카드 더미를 다시 섞을 때마다 방어를 8 얻는다.','Gain 8 Block whenever your draw pile is shuffled again.',{onShuffle:g=>g.block(8,{raw:1})});
rel('wardrobe','옷장','Wardrobe','U','비용이 0인 카드는 턴이 끝나도 손에 남는다. 그런 카드 1장마다 방어를 2 얻는다.','Cards that cost 0 stay in your hand at the end of your turn. Each of them gives 2 Block.',{keeps:(g,c)=>zero(g,c),onTurnEnd:g=>{const n=g.hand.filter(c=>zero(g,c)).length;return n?g.block(n*2,{raw:1}):0}});
rel('desk','책상','Folding Desk','U','첫 턴에 카드를 1장 더 뽑는다. 그리고 원하는 만큼 버리고 그만큼 다시 뽑는다.','On your first turn, draw 1 more card. Then discard any number of cards and draw that many.',{drawCount:(g,r,v)=>g.turn===1?v+1:v,onTurnStart:t1(g=>swapAny(g))});
rel('humid','가습기','Humidifier','U','공기가 축축해진다. 적에게 녹이 슬 때마다 1 더 슨다.','The air turns damp: whenever you apply Rust, apply 1 more.',{inkUp:(g,r,v)=>v+1});
rel('purifier','정수기','Water Purifier','U','나쁜 카드를 뽑을 때마다 카드를 1장 더 뽑는다.','Whenever you draw a bad card, draw 1 more.',{onJunk:g=>g.drawN(1)});
rel('vacuum','청소기','Vacuum Cleaner','U','적이 쓰러질 때마다 전력을 1 얻고 카드를 2장 뽑는다.','Whenever an enemy falls, gain 1 energy and draw 2 cards.',{onEnemyDeath:async g=>{if(g.over||!g.alive().length)return;g.energy(1);await g.drawN(2)}});
rel('glasses','안경','Glasses','U','더 잘 보인다. 전투에서 이기면 3장이 아니라 4장 중에서 카드를 고른다.','You see better: after a fight you choose from 4 cards instead of 3.');
rel('cardoor','자동차 문','Car Door','R','방패처럼 들고 다닌다. 한 턴에 체력을 20 넘게 잃지 않는다.','You carry it like a shield: you never lose more than 20 HP in one turn.',{w:'자동차',loseCap:(g,r,v)=>Math.min(v,Math.max(0,20-(g.t.lostNow||0)))});
rel('campbed','침대','Camp Bed','R','쉬는 곳에서 두 가지를 할 수 있다.','At rest sites you can do two things.');
rel('fridge','냉장고','Refrigerator','R','쓰지 않은 전력이 다음 턴까지 남는다.','Energy you don’t use stays for the next turn.',{onTurnEnd:g=>{if(g.en>0){g.saved=Math.max(g.saved||0,g.en);note(g,'fridge')}}});
rel('piano','피아노','Toy Piano','R','파워 카드를 쓸 때마다 카드를 1장 뽑는다. 그리고 손에 있는 카드 1장의 비용이 이번 턴에 0이 된다.','Whenever you play a power, draw 1 card. Then one card in your hand costs 0 this turn.',{onPlay:async(g,r,a)=>{if(MT.def(a.c).t!=='P')return;await g.drawN(1);const l=g.hand.filter(c=>!MT.def(c).un&&g.costOf(c)!=='X'&&g.costOf(c)>0);if(!l.length)return;g.d.pick(l).free=1;note(g,'piano')}});
rel('dumbbell','아령','Dumbbell','R','전투를 시작할 때 힘을 1 얻는다. 쉬는 곳에서 운동하면 1씩 늘어난다. 3까지 늘릴 수 있다.','Start each fight with 1 Strength. Work out at rest sites to raise it by 1 each time, up to 3.',{cnt:r=>r.n||0,get:(run,r)=>{r.n=1},onStart:(g,r)=>r.n?g.pow(g.P,'str',r.n):0});
rel('ticket','케이블카 표','Cable Car Ticket','X','길이 이어지지 않은 방에도 5번 갈 수 있다.','Five times, ride to a room that no path leads to.',{cnt:r=>r.n,get:(run,r)=>{r.n=5}});
rel('spade','삽','Folding Spade','X','쉬는 곳에서 땅을 파면 유물이 나온다.','At rest sites you can dig up a relic.');
rel('gloves','장갑','Knitted Gloves','X','턴이 끝나도 손에 있는 카드를 버리지 않는다.','You no longer discard your hand at the end of your turn.',{onTurnEnd:g=>{g.t.keepAll=1;if(g.hand.length)note(g,'gloves')}});
rel('knitting','뜨개바늘','Knitting Needles','X','덱에 있는 베기와 막기를 모두 풀어서 다른 카드로 다시 뜬다. 새로 뜬 카드는 모두 고친 카드다.','Unravel every Slash and Block in your deck and knit them into other cards, all of them already fixed up.',{get:run=>{MT.knitted=MT.reknit(run)},todo:['knit',1]});
rel('airtank','산소통','Air Tank','X','턴마다 전력을 1 더 얻는다. 숨이 차서 한 턴에 카드를 6장까지만 쓸 수 있다.','Gain 1 more energy each turn. You run short of breath: play at most 6 cards a turn.',{en:1,max:6});
rel('net','그물','Fishing Net','X','전투를 시작할 때 모든 적이 2턴 동안 약화되고 취약해진다.','Every fight starts with all enemies Weak and Vulnerable for 2 turns.',{onStart:async g=>{await g.powAll('weak',2);await g.powAll('vuln',2)}});
MT.RELIC_ART=['knife inkstone lamp shoes coins ricecake bandage umbrella bells tag needles notes earphones warmer talisman glass lens scissors mask lantern herbs key scarf skein'.split(' '),'typecase abacus compass calendar metaltype seal tigerclaw turtle pearl ginseng silverknife zither brazier cloth recorder goldaxe silveraxe ironaxe redthread soup babycoat coral clam scale'.split(' '),'clock bike laptop washer chair cardoor desk wardrobe campbed pillow humid fridge purifier vacuum glasses ring piano dumbbell ticket spade gloves knitting airtank net'.split(' ')];

/* ---------- everyday goods: the products from the reading section, used like potions. w is the product word ---------- */
const P=MT.POTIONS={};const pot=(id,k,e,x,xe,o)=>{P[id]={id,k,e,x,xe,r:'C',...o}};/* r: how often it turns up, and its price */
pot('coldmed','감기약','Cold Medicine','나에게 걸린 나쁜 효과를 모두 없앤다.','Clears every bad effect on you.',{use:g=>{for(const k of ['weak','vuln','frail','fog','grab'])if(g.P.pw[k])g.setPow(g.P,k,0);if((g.P.pw.str||0)<0)g.setPow(g.P,'str',0)}});
pot('digest','소화제','Digestive Medicine','손에 있는 나쁜 카드를 없애고 카드를 3장 뽑는다.','Bad cards in your hand vanish. Draw 3 cards.',{use:async g=>{for(const c of g.hand.slice())if('XC'.includes(MT.def(c).t))await g.exhaust(c);await g.drawN(3)}});
pot('eyedrops','안약','Eye Drops','눈이 맑아진다. 신호를 3칸 얻는다.','Your eyes clear up. Gain 3 Signal.',{use:g=>g.imprint(3)});
pot('milk','우유','Milk','체력을 15 회복한다.','Recover 15 HP.',{r:'U',use:g=>g.heal(15),any:run=>MT.heal(run,15)});
pot('juice','주스','Juice','전력을 2 얻는다.','Gain 2 energy.',{r:'U',use:g=>g.energy(2)});
pot('gum','껌','Chewing Gum','모든 적이 3턴 동안 약화된다.','All enemies are Weak for 3 turns.',{use:g=>g.powAll('weak',3)});
pot('soap','비누','Soap','미끄러워서 다음 공격을 피한다.','You’re so slippery that you avoid the next hit.',{r:'U',use:g=>g.pow(g.P,'slip',1)});
pot('perfume','향수','Perfume','모든 적이 2턴 동안 취약해진다.','All enemies are Vulnerable for 2 turns.',{use:g=>g.powAll('vuln',2)});
pot('shampoo','샴푸','Shampoo','거품이 몸을 감싼다. 방어를 15 얻는다.','Bubbles wrap around you. Gain 15 Block.',{use:g=>g.block(15,{raw:1})});
pot('dye','염색약','Hair Dye','머리 대신 쇠에 바른다. 적에게 녹이 10 슨다.','You put it on metal instead of hair. Apply 10 Rust to an enemy.',{r:'U',tg:1,use:(g,t)=>g.pow(t,'ink',10)});
pot('detergent','세제','Laundry Detergent','적의 힘과 방어를 씻어 내고 피해를 12 준다.','Wash away an enemy’s Strength and Block, then deal 12 damage.',{tg:1,use:async(g,t)=>{t.block=0;if((t.pw.str||0)>0)g.setPow(t,'str',0);await g.hurt(t,12,{})}});
pot('toothpaste','치약','Toothpaste','민첩을 2 얻는다.','Gain 2 Dexterity.',{use:g=>g.pow(g.P,'dex',2)});
pot('tissue','휴지','Tissue','카드를 3장 뽑는다.','Draw 3 cards.',{use:g=>g.drawN(3)});
pot('newspaper','신문','Newspaper','신문지를 말아서 적을 때린다. 피해를 22 준다.','Roll it up and whack an enemy for 22 damage.',{tg:1,use:(g,t)=>g.hurt(t,22,{})});
pot('bread','빵','Bread','최대 체력이 5 늘어난다.','Raise your max HP by 5.',{r:'R',use:g=>{MT.addMax(g.run,5);g.fx('heal',{n:5})},any:run=>MT.addMax(run,5)});
pot('thermo','체온계','Thermometer','열이 오른다. 힘을 2 얻는다.','Your temperature rises. Gain 2 Strength.',{use:g=>g.pow(g.P,'str',2)});
/* the other half of the product list */
const nowAll=(g,n)=>Promise.all(g.alive().map(async e=>{await g.pow(e,'str',-n);if(e.pw)e.pw.strdown=(e.pw.strdown||0)+n}));
pot('toothbrush','칫솔','Toothbrush','손에 있는 카드를 깨끗하게 닦는다. 이번 전투 동안 모두 고친 카드가 된다.','Scrub the cards in your hand: all of them count as fixed up for this fight.',{r:'U',use:async g=>{const l=g.hand.filter(c=>!c.up&&MT.def(c).u);for(const c of l)c.up=1;await g.fx('polish',{cards:l})}});
pot('mirror','거울','Mirror','다음에 쓰는 카드가 거울에 비쳐서 한 번 더 나온다.','Your next card is reflected and played one more time.',{r:'U',use:g=>g.pow(g.P,'twice',1)});
pot('cosmetics','화장품','Cosmetics','피부가 다시 좋아진다. 재생을 5 얻는다.','Your skin heals. Gain 5 Regeneration.',{use:g=>g.pow(g.P,'regen',5)});
pot('plate','접시','Plate','접시를 던진다. 깨진 조각이 모든 적에게 피해를 12 준다.','Throw it. The pieces deal 12 damage to all enemies.',{use:async g=>{for(const e of g.alive())await g.hurt(e,12,{})}});
pot('camera','카메라','Camera','다시 보고 싶은 카드를 찍는다. 버린 카드 1장을 손에 넣는다. 그 카드는 이번 턴에 비용이 0이다.','Take back a card you want to see again from your discard pile. It costs 0 this turn.',{r:'U',use:async g=>{const l=g.disc.filter(c=>!MT.def(c).un);if(!l.length||g.hand.length>=10)return;const p=await g.choose({list:l,n:1,min:1,k:'다시 볼 카드를 고르세요.',e:'Choose a card to take back.',why:'take'});for(const c of p){g.disc.splice(g.disc.indexOf(c),1);c.free=1;g.hand.push(c);await g.fx('toHand',{cards:[c]})}}});
pot('book','책','Book','책에서 방법을 찾는다. 카드 3장 중 1장을 고른다. 그 카드는 이번 턴에 비용이 0이다.','Look for a way in a book: choose 1 of 3 cards. It costs 0 this turn.',{r:'U',use:async g=>{const C=MT.CARDS,pool=g.d.shuffle(Object.keys(C).filter(k=>'CUR'.includes(C[k].r)&&!C[k].neutral)).slice(0,3).map(k=>{const c=MT.mkCard(k);c.temp=1;c.free=1;return c});const p=await g.choose({list:pool,n:1,min:1,k:'카드 1장을 고르세요.',e:'Choose a card.',why:'take'});for(const c of p){if(g.hand.length>=10)break;g.hand.push(c);await g.fx('add',{cards:[c],where:'hand'})}}});
pot('toy','장난감','Wind-Up Toy','태엽을 감으면 혼자 움직인다. 뽑을 카드 3장이 저절로 쓰인다.','Wind it up and it runs by itself: the next 3 cards of your draw pile play themselves.',{r:'U',use:g=>g.runTop(3)});
pot('blanket','이불','Blanket','이불로 몸을 감싼다. 방어를 12 얻는다. 방어가 다음 턴까지 남는다.','Wrap yourself up. Gain 12 Block. Your Block stays through your next turn.',{r:'U',use:async g=>{await g.block(12,{raw:1});await g.pow(g.P,'ice',1)}});
pot('bag','가방','Bag','가방 안에 물건이 가득하다. 빈 칸이 모두 물건으로 찬다.','It’s full of things. Every empty item slot is filled.',{r:'R',use:g=>{fillBag(g.run);return g.fx('pots',{})},any:run=>fillBag(run)});
pot('fan','선풍기','Electric Fan','카드를 바람에 날린다. 원하는 만큼 버리고 그만큼 다시 뽑는다.','Let the wind take your cards: discard any number and draw that many.',{use:g=>swapAny(g)});
pot('sportswear','운동복','Sportswear','몸이 가벼워진다. 이번 턴 동안 힘을 5 얻는다.','You move easily. Gain 5 Strength for this turn.',{use:async g=>{await g.pow(g.P,'str',5);g.P.pw.strdown=(g.P.pw.strdown||0)-5}});
pot('boots','신발','Shoes','신발 끈을 묶고 도망친다. 전투는 끝나지만 전리품은 없다. 우두머리한테서는 도망칠 수 없다.','Tie your laces and run. The fight ends, but there is no loot. You can’t run from a boss.',{r:'U',can:g=>g.kind!=='boss',no:['우두머리한테서는 도망칠 수 없습니다.','You can’t run from a boss.'],use:g=>g.escape()});
pot('cooler','에어컨','Air Conditioner','찬 바람에 적들이 떤다. 이번 턴 동안 모든 적의 힘이 6 줄어든다.','Cold air makes them shiver. Every enemy loses 6 Strength this turn.',{use:g=>nowAll(g,6)});
pot('cap','모자','Cap','모자로 얼굴을 가린다. 이번 턴 동안 모든 카드에 ‘몰래’가 붙는다.','It hides your face. This turn, every card is Sneaky.',{r:'U',use:g=>g.pow(g.P,'freed',1)});
pot('magazine','잡지','Magazine','잡지에서 글자를 오려 낸다. 글자를 4개 만든다.','Cut letters out of it. Make 4 letters.',{use:g=>g.types(4)});
pot('coffee','커피','Coffee','마실수록 힘이 난다. 턴을 시작할 때마다 힘을 1 얻는다.','The more you drink, the stronger you get: gain 1 Strength at the start of each turn.',{r:'R',use:g=>g.pow(g.P,'grow',1)});
const fillBag=run=>{for(let i=0;i<run.potions.length;i++)if(!run.potions[i])run.potions[i]=MT.rollPotion(run,'bag')};
MT.POTION_ART='coldmed digest eyedrops milk juice gum soap perfume shampoo dye detergent toothpaste tissue newspaper bread thermo'.split(' ').concat('toothbrush mirror cosmetics plate camera book toy blanket bag fan sportswear boots cooler cap magazine coffee'.split(' '));

/* ---------- somebody helps you at the start of every act: an old man at the fallen cable car, a grandmother in her van, a diver in the flooded aquarium ---------- */
MT.SPIRITS={
1:{id:'sp_mountain',k:'케이블카 노인',e:'The Old Man at the Cable Car',say:[['어서 오너라.','Welcome.'],['이 도끼가 네 도끼냐?','Is this axe yours?']],gifts:['goldaxe','silveraxe','ironaxe','ticket','spade'],alt:[['어서 오너라.','Welcome.'],['이 중에서 하나를 가져가거라.','Take one of these with you.']]},
2:{id:'sp_samsin',k:'뜨개질하는 할머니',e:'The Knitting Grandmother',say:[['아이고, 많이 다쳤구나.','Oh dear, you’re badly hurt.'],['하나만 골라 보렴.','Go on, pick one.']],gifts:['redthread','soup','babycoat','gloves','knitting']},
3:{id:'sp_dragonking',k:'늙은 잠수부',e:'The Old Diver',say:[['여기까지 온 사람은 네가 처음이다.','You are the first to come this far.'],['물속에서 찾은 물건을 주겠다.','I will give you something I found under the water.']],gifts:['coral','clam','scale','airtank','net']}};

/* ---------- things that happen in “?” rooms. do(run,ui) returns a line to show ---------- */
const lose=(run,n)=>MT.hurtRun(run,n);
MT.EVENTS=[
{id:'well',art:['events_1',0],k:'공중전화',e:'The Payphone',tx:[['선이 끊어진 공중전화에서 작은 목소리가 들린다.','A small voice is coming from a payphone whose line has been cut.'],['“내 말을 들어 주면 선물을 줄게.”','“If you listen to me, I’ll give you a gift.”']],
 o:[{k:'귀를 기울인다',e:'Listen closely',f:'체력 -8, 유물 1개',fe:'−8 HP, gain a relic',do:async(run,ui)=>{lose(run,8);await ui.relic(MT.rollRelic(run));return ['목소리는 차가웠지만 약속을 지켰다.','The voice was cold, but it kept its promise.']}},
  {k:'건전지를 넣는다',e:'Put in some batteries',f:'건전지 -40, 체력 +25',fe:'−40 batteries, +25 HP',can:r=>r.gold>=40,do:run=>{run.gold-=40;MT.heal(run,25);return ['그리운 목소리를 듣고 마음이 따뜻해졌다.','Hearing a voice you had missed warmed your heart.']}},
  {k:'그냥 지나간다',e:'Just walk past',f:'아무 일도 없다',fe:'Nothing happens',do:()=>['목소리가 점점 작아졌다.','The voice grew fainter and fainter.']}]},
{id:'goblin',art:['events_1',1],k:'포장마차',e:'The Food Tent',tx:[['아주 큰 남자가 포장마차에서 라면을 먹고 있다.','A huge man is eating noodles in a street-food tent.'],['전기가 끊겨도 라면은 끓는다.','Even with the power cut, noodles still boil.']],
 o:[{k:'라면을 한 그릇 더 사 준다',e:'Buy him another bowl',f:'건전지 -50, 유물 1개',fe:'−50 batteries, gain a relic',can:r=>r.gold>=50,do:async(run,ui)=>{run.gold-=50;await ui.relic(MT.rollRelic(run,'U'));return ['남자가 웃으면서 선물을 주었다.','The man laughed and gave you a present.']}},
  {k:'팔씨름을 하자고 한다',e:'Challenge him to arm-wrestle',f:'문제를 맞히면 카드 1장, 틀리면 체력 -9',fe:'Right: a rare card. Wrong: −9 HP',do:async(run,ui)=>{if(await ui.quiz()){await ui.cards(MT.cardChoices(run,3,{rar:'R'}));return ['네가 이겼다. 남자는 약속을 지켰다.','You won, and the man kept his word.']}lose(run,9);return ['남자의 힘이 훨씬 셌다.','The man was much stronger.']}},
  {k:'조용히 지나간다',e:'Walk past quietly',f:'아무 일도 없다',fe:'Nothing happens',do:()=>['남자가 섭섭한 얼굴로 손을 흔들었다.','The man waved with a disappointed look.']}]},
{id:'robe',art:['events_1',2],k:'날개옷',e:'The Wingsuit',tx:[['옥상 빨랫줄에 은색 날개옷이 걸려 있다.','A silver wingsuit is hanging on a rooftop clothesline.'],['배달원 한 명이 그 옷을 찾고 있다. 그 옷이 없으면 일을 할 수 없다.','A courier is looking for it. She can’t work without it.']],
 o:[{k:'옷을 돌려준다',e:'Give the suit back',f:'카드 1장을 덱에서 없앤다',fe:'Remove a card from your deck',do:async(run,ui)=>{await ui.cut(1);return ['배달원은 고맙다고 말하고 옥상에서 날아올랐다.','The courier thanked you and flew off the roof.']}},
  {k:'옷을 숨긴다',e:'Hide the suit',f:'유물 1개, 저주 “후회”',fe:'Gain a relic and the curse Regret',do:async(run,ui)=>{await ui.relic(MT.rollRelic(run,'R'));ui.curse('regret');return ['배달원은 울면서 떠났다. 마음이 무겁다.','The courier left in tears. Your heart feels heavy.']}}]},
{id:'gourd',art:['events_1',3],k:'자판기',e:'The Vending Machine',tx:[['커다란 자판기가 골목에 쓰러져 있다.','A huge vending machine is lying on its side in the alley.'],['옆에 망치도 하나 있다.','There is a hammer next to it.']],
 o:[{k:'자판기를 부순다',e:'Smash it open',f:'무엇이 나올지 모른다',fe:'You don’t know what will come out',do:async(run,ui)=>{const r=MT.dice(run,'event').int(0,3);if(r===0){MT.gold(run,110);return ['자판기에서 건전지가 쏟아져 나왔다!','Batteries came pouring out of the machine!']}if(r===1){await ui.potion(MT.rollPotion(run));await ui.potion(MT.rollPotion(run));return ['자판기에서 쓸 만한 물건이 나왔다.','Some useful things came out.']}if(r===2){await ui.up(1);return ['자판기에서 좋은 공구가 나왔다.','Some fine tools came out.']}MT.gold(run,160);ui.curse('debt');return ['건전지가 나왔지만 빚쟁이도 나타났다.','Batteries came out, but a debt collector showed up too.']}},
  {k:'자판기를 그대로 둔다',e:'Leave it alone',f:'체력 +10',fe:'+10 HP',do:run=>{MT.heal(run,10);return ['자판기 옆에서 잠깐 쉬었다.','You rested beside the machine for a moment.']}}]},
{id:'tiger',art:['events_2',0],k:'통행료',e:'The Toll',tx:[['호랑이 탈을 쓴 남자가 다리를 막고 있다.','A man in a tiger mask is blocking the bridge.'],['“지나가고 싶으면 통행료를 내.”','“If you want to pass, pay the toll.”']],
 o:[{k:'가지고 있는 물건을 준다',e:'Give him something you’re carrying',f:'물건 -1, 카드 2장 고치기',fe:'Lose an item, fix up 2 cards',can:r=>r.potions.some(Boolean),do:async(run,ui)=>{const i=run.potions.findIndex(Boolean);run.potions[i]=null;await ui.up(2);return ['남자가 웃으면서 카드를 고쳐 주었다.','The man laughed and fixed up your cards.']}},
  {k:'건전지를 준다',e:'Give him batteries',f:'건전지 -60',fe:'−60 batteries',can:r=>r.gold>=60,do:run=>{run.gold-=60;return ['남자는 건전지를 세고 길을 비켜 주었다.','The man counted the batteries and let you pass.']}},
  {k:'맞서 싸운다',e:'Fight back',f:'체력 -11, 카드 1장',fe:'−11 HP, choose a better card',do:async(run,ui)=>{lose(run,11);await ui.cards(MT.cardChoices(run,3,{rar:'U'}));return ['크게 다쳤지만 남자도 도망갔다.','You were badly hurt, but the man ran away too.']}}]},
{id:'tray',art:['events_2',1],k:'불 꺼진 간판',e:'The Dead Sign',tx:[['작업실에 불 꺼진 간판이 놓여 있다.','A dead neon sign is lying in a workshop.'],['유리관 하나가 빠져 있다.','One of its glass tubes is missing.']],
 o:[{k:'카드 1장을 똑같이 만든다',e:'Make a copy of one card',f:'카드 1장 복사',fe:'Duplicate a card',do:async(run,ui)=>{await ui.dup();return ['똑같은 카드가 하나 더 생겼다.','Now you have one more of the same card.']}},
  {k:'유리관을 새로 만든다',e:'Bend a new glass tube',f:'체력 -7, 카드 2장 고치기',fe:'−7 HP, fix up 2 cards',do:async(run,ui)=>{lose(run,7);await ui.up(2);return ['손을 다쳤지만 간판에 다시 불이 들어왔다.','You hurt your hand, but the sign lit up again.']}},
  {k:'작업실을 정리한다',e:'Tidy up the workshop',f:'건전지 +35',fe:'+35 batteries',do:run=>{MT.gold(run,35);return ['서랍 속에 건전지가 남아 있었다.','There were still batteries in the drawer.']}}]},
{id:'magpie',art:['events_2',2],k:'옥상의 종',e:'The Bell on the Roof',tx:[['까치들이 옥상의 종에 계속 부딪친다.','Magpies keep flying into the bell on the roof.'],['전기가 끊긴 뒤로 이 종이 시간을 알려 준다.','Since the power went out, this bell has told people the time.']],
 o:[{k:'까치들을 돕는다',e:'Help the magpies',f:'체력 -6, 최대 체력 +9',fe:'−6 HP, max HP +9',do:run=>{lose(run,6);MT.addMax(run,9);return ['종이 세 번 울렸다.','The bell rang three times.']}},
  {k:'종소리를 듣는다',e:'Listen to the bell',f:'체력 +20',fe:'+20 HP',do:run=>{MT.heal(run,20);return ['종소리를 듣고 마음이 편해졌다.','The sound of the bell put you at ease.']}}]},
{id:'mirror',art:['events_2',3],k:'꺼진 화면 속의 나',e:'Me in the Dead Screen',tx:[['꺼진 화면 속의 내가 나와 다르게 움직인다.','The me in the dead screen moves differently from me.'],['화면 속의 내가 손을 내민다.','It holds out its hand.']],
 o:[{k:'손을 잡는다',e:'Join hands',f:'카드 2장이 다른 카드로 변한다',fe:'Transform 2 cards',do:async(run,ui)=>{await ui.trans(2);return ['누가 진짜인지 알 수 없게 되었다.','You can no longer tell which one is real.']}},
  {k:'화면을 깬다',e:'Break the screen',f:'유물 1개, 저주 “걱정”',fe:'Gain a relic and the curse Worry',do:async(run,ui)=>{await ui.relic(MT.rollRelic(run));ui.curse('worry');return ['깨진 화면 뒤에 무언가가 있었다.','There was something behind the broken screen.']}},
  {k:'눈을 감는다',e:'Close your eyes',f:'체력 +8',fe:'+8 HP',do:run=>{MT.heal(run,8);return ['눈을 뜨니까 아무도 없었다.','When you opened your eyes, no one was there.']}}]},
{id:'train',art:['events_3',0],k:'막차',e:'The Last Train',tx:[['물에 잠긴 터널에 지하철이 서 있다.','A subway train is standing in the flooded tunnel.'],['그날 밤의 막차였다.','It was the last train of that night.']],
 o:[{k:'자리에 앉아서 쉰다',e:'Sit down and rest',f:'체력 +22',fe:'+22 HP',do:run=>{MT.heal(run,22);return ['잠깐 잠이 들었다가 깼다.','You dozed off for a moment and woke up.']}},
  {k:'떨어진 가방을 연다',e:'Open the lost bag',f:'물건 2개, 저주 “빚”',fe:'2 items and the curse Debt',do:async(run,ui)=>{await ui.potion(MT.rollPotion(run));await ui.potion(MT.rollPotion(run));ui.curse('debt');return ['가방 주인이 곧 찾으러 올 것이다.','The owner will come looking for it soon.']}},
  {k:'승강장을 살펴본다',e:'Look around the platform',f:'건전지 +30',fe:'+30 batteries',do:run=>{MT.gold(run,30);return ['승강장에서 건전지를 주웠다.','You picked up some batteries on the platform.']}}]},
{id:'fortune',art:['events_3',1],k:'점집',e:'The Fortune Teller',tx:[['꺼진 휴대폰마다 촛불이 켜져 있다.','A candle is burning on every dead phone.'],['“앞날을 알고 싶으면 앉으세요.”','“Sit down if you want to know your future.”']],
 o:[{k:'점을 본다',e:'Have your fortune told',f:'건전지 -35, 카드 5장 중 1장',fe:'−35 batteries, choose 1 of 5 cards',can:r=>r.gold>=35,do:async(run,ui)=>{run.gold-=35;await ui.cards(MT.cardChoices(run,5));return ['“이 카드가 당신을 도와줄 거예요.”','“This card will help you.”']}},
  {k:'손금을 보여 준다',e:'Show her your palm',f:'최대 체력 -4, 카드 1장 없애기',fe:'Max HP −4, remove a card',do:async(run,ui)=>{MT.addMax(run,-4);await ui.cut(1);return ['손에서 줄 하나가 사라졌다.','One line disappeared from your palm.']}},
  {k:'믿지 않는다',e:'Don’t believe her',f:'아무 일도 없다',fe:'Nothing happens',do:()=>['촛불이 한꺼번에 꺼졌다.','All the candles went out at once.']}]},
{id:'sewing',art:['events_3',2],k:'낡은 재봉틀',e:'The Old Sewing Machine',tx:[['낡은 재봉틀 위에 만들다 만 코트가 있다.','A half-made coat lies on an old sewing machine.'],['바늘에 붉은 실이 끼워져 있다.','Red thread is still in the needle.']],
 o:[{k:'코트를 완성한다',e:'Finish the coat',f:'건전지 -30, 최대 체력 +8',fe:'−30 batteries, max HP +8',can:r=>r.gold>=30,do:run=>{run.gold-=30;MT.addMax(run,8);return ['코트가 몸에 꼭 맞았다.','The coat fit you perfectly.']}},
  {k:'안감을 덧댄다',e:'Sew in a lining',f:'카드 1장의 빛 +2',fe:'One card gains 2 lights',do:async(run,ui)=>{await ui.mark(2);return ['안감에 빛나는 실을 넣었다.','You worked glowing thread into the lining.']}},
  {k:'실만 가져간다',e:'Take only the thread',f:'물건 1개',fe:'Gain an item',do:async(run,ui)=>{await ui.potion(MT.rollPotion(run));return ['서랍 안에 다른 물건도 있었다.','There was something else in the drawer too.']}}]},
{id:'generator',k:'발전기',e:'The Generator',tx:[['동네 사람들이 발전기 하나를 같이 쓰고 있다.','The people of this neighborhood share one generator.'],['오늘 밤에는 기름이 모자란다.','Tonight there isn’t enough fuel.']],
 o:[{k:'건전지를 나누어 준다',e:'Share your batteries',f:'건전지 -45, 최대 체력 +7',fe:'−45 batteries, max HP +7',can:r=>r.gold>=45,do:run=>{run.gold-=45;MT.addMax(run,7);return ['사람들이 뜨거운 국을 떠 주었다.','The people ladled out some hot soup for you.']}},
  {k:'발전기를 고친다',e:'Repair the generator',f:'문제를 맞히면 유물 1개, 틀리면 체력 -12',fe:'Right: a relic. Wrong: −12 HP',do:async(run,ui)=>{if(await ui.quiz()){await ui.relic(MT.rollRelic(run));return ['발전기가 다시 돌기 시작했다.','The generator started running again.']}lose(run,12);return ['불꽃이 튀어서 손을 다쳤다.','Sparks flew and hurt your hand.']}},
  {k:'조용히 지나간다',e:'Walk past quietly',f:'아무 일도 없다',fe:'Nothing happens',do:()=>['뒤에서 불이 하나씩 꺼졌다.','Behind you, the lights went out one by one.']}]},
{id:'garden',k:'옥상 텃밭',e:'The Rooftop Garden',tx:[['할아버지가 옥상 텃밭에 물을 주고 있다.','An old man is watering the vegetable garden on his roof.'],['“햇빛이 없어도 상추는 자라.”','“Lettuce grows even without sunlight.”']],
 o:[{k:'물통을 옮겨 준다',e:'Carry his water cans',f:'체력 -6, 물건 2개',fe:'−6 HP, 2 items',do:async(run,ui)=>{lose(run,6);await ui.potion(MT.rollPotion(run));await ui.potion(MT.rollPotion(run));return ['할아버지가 주머니에 이것저것 넣어 주었다.','The old man put this and that into your pockets.']}},
  {k:'같이 밥을 먹는다',e:'Eat with him',f:'체력 +18',fe:'+18 HP',do:run=>{MT.heal(run,18);return ['따뜻한 밥을 상추에 싸서 먹었다.','You wrapped warm rice in lettuce and ate it.']}},
  {k:'씨앗을 산다',e:'Buy some seeds',f:'건전지 -40, 최대 체력 +8',fe:'−40 batteries, max HP +8',can:r=>r.gold>=40,do:run=>{run.gold-=40;MT.addMax(run,8);return ['언젠가 이 씨앗을 심을 것이다.','Someday you will plant these seeds.']}}]},
{id:'karaoke',k:'불 켜진 노래방',e:'The Karaoke Room',tx:[['노래방 기계에 아직 불이 켜져 있다.','The karaoke machine is still lit.'],['아무도 없는 방에서 노래가 나온다.','A song is playing in an empty room.']],
 o:[{k:'노래를 부른다',e:'Sing along',f:'문제를 맞히면 카드 1장, 틀리면 저주 “걱정”',fe:'Right: a rare card. Wrong: the curse Worry',do:async(run,ui)=>{if(await ui.quiz()){await ui.cards(MT.cardChoices(run,3,{rar:'R'}));return ['백 점! 화면이 하얗게 빛났다.','One hundred points! The screen shone white.']}ui.curse('worry');return ['마이크에서 다른 사람의 목소리가 나왔다.','Someone else’s voice came out of the microphone.']}},
  {k:'기계를 끈다',e:'Turn the machine off',f:'건전지 +45',fe:'+45 batteries',do:run=>{MT.gold(run,45);return ['기계에서 건전지를 꺼냈다. 방이 조용해졌다.','You took the batteries out of the machine. The room went quiet.']}},
  {k:'소파에서 잠깐 잔다',e:'Nap on the sofa',f:'체력 +14',fe:'+14 HP',do:run=>{MT.heal(run,14);return ['노래를 들으면서 잠이 들었다.','You fell asleep listening to the song.']}}]},
{id:'drones',k:'드론 무덤',e:'The Drone Graveyard',tx:[['고장 난 드론 수백 대가 빈터에 쌓여 있다.','Hundreds of broken drones are piled up in an empty lot.'],['그중 한 대가 아직 깜빡인다.','One of them is still blinking.']],
 o:[{k:'부품을 뜯어낸다',e:'Strip them for parts',f:'체력 -13, 카드 3장 고치기',fe:'−13 HP, fix up 3 cards',do:async(run,ui)=>{lose(run,13);await ui.up(3);return ['손을 다쳤지만 좋은 부품을 얻었다.','You hurt your hand, but you got some good parts.']}},
  {k:'깜빡이는 드론을 데려간다',e:'Take the blinking drone with you',f:'유물 1개, 저주 “망각”',fe:'Gain a relic and the curse Oblivion',do:async(run,ui)=>{await ui.relic(MT.rollRelic(run,'U'));ui.curse('forget');return ['드론이 조용히 뒤를 따라온다.','The drone follows you without a sound.']}},
  {k:'드론을 꺼 준다',e:'Switch it off',f:'건전지 +35',fe:'+35 batteries',do:run=>{MT.gold(run,35);return ['불빛이 천천히 사라졌다.','Its light slowly faded away.']}}]},
{id:'library',k:'물에 잠긴 도서관',e:'The Flooded Library',tx:[['물에 잠긴 도서관에서 사서가 혼자 책을 말리고 있다.','In a flooded library, the librarian is drying books all by himself.'],['“책은 전기가 없어도 읽을 수 있어요.”','“You can read books even without electricity.”']],
 o:[{k:'책을 같이 말린다',e:'Help him dry the books',f:'체력 -5, 카드 1장을 덱에서 없앤다',fe:'−5 HP, remove a card from your deck',do:async(run,ui)=>{lose(run,5);await ui.cut(1);return ['머릿속이 조금 정리되었다.','Your head feels a little tidier.']}},
  {k:'책을 한 권 빌린다',e:'Borrow a book',f:'카드 1장의 빛 +2',fe:'One card gains 2 lights',do:async(run,ui)=>{await ui.mark(2);return ['책 속에 마른 꽃이 들어 있었다.','There was a dried flower inside the book.']}},
  {k:'마른 책으로 불을 피운다',e:'Burn the dry books for warmth',f:'체력 +26, 저주 “후회”',fe:'+26 HP and the curse Regret',do:(run,ui)=>{MT.heal(run,26);ui.curse('regret');return ['몸은 따뜻해졌지만 마음은 추웠다.','Your body grew warm, but your heart stayed cold.']}}]},
{id:'pharmacy',k:'약국 앞의 줄',e:'The Line at the Pharmacy',tx:[['비가 오는데도 약국 앞에 사람들이 줄을 서 있다.','Even in the rain, people are standing in line at the pharmacy.'],['약은 하나밖에 남지 않았다.','There is only one medicine left.']],
 o:[{k:'차례를 양보한다',e:'Give up your turn',f:'최대 체력 +5',fe:'Max HP +5',do:run=>{MT.addMax(run,5);return ['뒤에 있던 사람이 네 손을 꼭 잡았다.','The person behind you held your hand tightly.']}},
  {k:'약을 산다',e:'Buy the medicine',f:'건전지 -35, 체력 +28',fe:'−35 batteries, +28 HP',can:r=>r.gold>=35,do:run=>{run.gold-=35;MT.heal(run,28);return ['약을 먹고 열이 내렸다.','You took the medicine, and your fever went down.']}},
  {k:'새치기를 한다',e:'Cut in line',f:'물건 2개, 저주 “후회”',fe:'2 items and the curse Regret',do:async(run,ui)=>{await ui.potion(MT.rollPotion(run));await ui.potion(MT.rollPotion(run));ui.curse('regret');return ['아무도 말하지 않았다. 모두가 너를 보고 있었다.','No one said a word. Everyone was looking at you.']}}]}];
MT.gold=(run,n)=>{if(n>0&&run.relics.some(r=>MT.RELICS[r.id].nogold))return 0;run.gold=Math.max(0,run.gold+n);return n};
})(typeof window!=='undefined'?window:globalThis);
