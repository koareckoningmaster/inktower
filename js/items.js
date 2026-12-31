/* items.js: relics, everyday goods used as potions, spirits and events */
(function(R){
const MT=R.MT=R.MT||{};const L=MT.RELICS={};
const rel=(id,k,e,r,x,xe,o)=>{L[id]={id,k,e,r,x,xe,...o}};
const t1=f=>(g,r)=>g.turn===1?f(g,r):0;
rel('knife','낡은 조각칼','Old Carving Knife','B','첫 턴에 카드를 2장 더 뽑는다.','Draw 2 more cards on the first turn.',{drawCount:(g,r,v)=>g.turn===1?v+2:v});
rel('inkstone','벼루','Inkstone','C','전투를 시작할 때 모든 적에게 먹을 4 바른다.','Start each fight by applying 4 Ink to all enemies.',{onStart:g=>g.powAll('ink',4)});
rel('lamp','등잔','Oil Lamp','C','전투를 시작할 때 각인을 2 얻는다.','Start each fight with 2 Imprints.',{onStart:g=>g.imprint(2)});
rel('shoes','짚신','Straw Shoes','C','전투를 시작할 때 민첩을 1 얻는다.','Start each fight with 1 Dexterity.',{onStart:g=>g.pow(g.P,'dex',1)});
rel('coins','엽전 꾸러미','String of Coins','C','금화를 120 얻는다.','Gain 120 gold.',{get:run=>{run.gold+=120}});
rel('ricecake','떡','Rice Cakes','C','최대 체력이 8 늘어난다.','Raise your max HP by 8.',{get:run=>MT.addMax(run,8)});
rel('bandage','붕대','Bandage','C','전투를 시작할 때 체력을 2 회복한다.','Recover 2 HP at the start of each fight.',{onStart:g=>g.heal(2)});
rel('umbrella','우산','Umbrella','C','전투를 시작할 때 방어를 9 얻는다.','Start each fight with 9 Block.',{onTurnStart:t1(g=>g.block(9,{raw:1}))});
rel('bells','방울','Shaman Bells','U','내 차례에 카드를 버릴 때마다 무작위 적에게 피해를 3 준다.','Every card you discard on your turn deals 3 damage to a random enemy.',{onDiscard:g=>g.alive().length?g.hurt(g.d.pick(g.alive()),3,{}):0});
rel('tag','호패','Name Tag','C','강적이나 우두머리와 싸울 때 힘을 1 얻고 시작한다.','Start fights against elites and bosses with 1 Strength.',{onStart:g=>g.kind!=='enemy'&&g.pow(g.P,'str',1)});
rel('needles','바늘쌈','Packet of Needles','C','가시를 3 얻고 전투를 시작한다.','Start each fight with 3 Thorns.',{onStart:g=>g.pow(g.P,'thorns',3)});
rel('notes','메모지','Sticky Notes','C','오답이 나와도 방어를 5 얻는다. 실수에서 배운다.','A wrong answer still gives 5 Block. You learn from mistakes.',{onWrong:g=>g.block(5,{raw:1})});
rel('earphones','이어폰','Earphones','C','글자를 보지 않고 듣기만으로 맞히면 각인을 1 더 얻는다.','Get an answer right by ear alone and gain 1 more Imprint.',{onRight:(g,r,a)=>a.kind==='ear'&&g.imprint(1)});
rel('warmer','손난로','Hand Warmer','C','턴이 끝날 때 남은 기운을 1까지 다음 턴에 쓴다.','Carry up to 1 unused energy into the next turn.',{onTurnEnd:g=>{g.saved=Math.min(1,g.en)}});
rel('talisman','부적','Paper Talisman','U','전투마다 첫 번째 나쁜 효과를 막는다.','Blocks the first bad effect in each fight.',{onStart:(g,r)=>{r.n=1},ward:(g,r,v)=>{if(v)return v;if(r.n){r.n=0;return true}return v}});
rel('glass','모래시계','Hourglass','U','턴을 시작할 때마다 모든 적에게 피해를 3 준다.','Deal 3 damage to all enemies at the start of each turn.',{onTurnStart:async g=>{for(const e of g.alive())await g.hurt(e,3,{})}});
rel('lens','돋보기','Magnifying Glass','U','정답을 맞힌 턴에는 공격 피해가 2 늘어난다.','On turns with a right answer, attacks deal 2 more damage.',{cardDmg:(g,r,v)=>g.t.right?v+2:v});
rel('scissors','가위','Taffy Scissors','U','내 차례에 카드를 버릴 때마다 방어를 3 얻는다.','Gain 3 Block for every card you discard on your turn.',{onDiscard:g=>g.block(3,{raw:1})});
rel('mask','하회탈','Hahoe Mask','U','공격 카드를 10장 쓸 때마다 그 공격의 피해가 두 배가 된다.','Every 10th attack card deals double damage.',{cardDmg:(g,r,v,a)=>r.n===9&&!(a.c&&MT.def(a.c).token)?v*2:v,onPlay:(g,r,a)=>{if(MT.def(a.c).t==='A'&&!MT.def(a.c).token)r.n=(r.n+1)%10}});
rel('lantern','청사초롱','Silk Lantern','U','첫 턴에 기운을 1 더 얻는다.','Gain 1 more energy on the first turn.',{onTurnStart:t1(g=>g.energy(1))});
rel('herbs','한약','Herbal Medicine','U','물건을 쓸 때마다 체력을 5 회복한다.','Recover 5 HP whenever you use an item.',{onPotion:g=>g.heal(5)});
rel('key','열쇠','Fish-Lock Key','U','보물 상자에서 유물을 하나 더 얻는다.','Treasure chests give 1 more relic.');
rel('scarf','목도리','Scarf','U','쉴 때 체력을 12 더 회복한다.','Recover 12 more HP when you rest.');
rel('skein','실타래','Skein of Thread','U','뿌리가 같은 낱말 카드를 이어서 쓰면 방어를 5 얻는다.','Play two cards in a row whose words share a root and gain 5 Block.',{onLink:g=>g.block(5,{raw:1})});
rel('typecase','활자 상자','Type Case','U','전투를 시작할 때 활자를 2개 만든다.','Start each fight with 2 type blocks.',{onTurnStart:t1(g=>g.types(2))});
rel('abacus','주판','Abacus','U','가게의 모든 물건이 20% 싸진다.','Everything in shops is 20% cheaper.');
rel('compass','나침반','Compass','U','물음표 방에 들어갈 때마다 체력을 5 회복한다.','Recover 5 HP whenever you enter a “?” room.');
rel('calendar','달력','Tear-Off Calendar','U','7번째 턴이 끝나면 모든 적에게 피해를 45 준다.','At the end of turn 7, deal 45 damage to all enemies.',{onTurnEnd:async g=>{if(g.turn===7)for(const e of g.alive())await g.hurt(e,45,{})}});
rel('metaltype','금속활자','Metal Type','R','활자가 주는 피해가 4 늘어난다.','Type blocks deal 4 more damage.',{cardDmg:(g,r,v,a)=>a.c&&MT.def(a.c).token?v+4:v});
rel('seal','낙관','Artist’s Seal','R','턴마다 첫 번째 각인은 써도 사라지지 않는다.','The first Imprint you use each turn isn’t used up.',{onTurnStart:(g,r)=>{r.n=1},freeImp:(g,r,v)=>{if(v)return v;if(r.n){r.n=0;return true}return v}});
rel('tigerclaw','호랑이 발톱','Tiger Claw','R','전투를 시작할 때 힘을 2 얻는다.','Start each fight with 2 Strength.',{onStart:g=>g.pow(g.P,'str',2)});
rel('turtle','거북 등껍질','Turtle Shell','R','턴이 시작돼도 방어가 10까지 남는다.','Up to 10 Block stays when a new turn starts.',{keepBlock:(g,r,v)=>Math.max(v,10)});
rel('pearl','여의주','Dragon’s Pearl','R','전투마다 처음 쓰는 카드를 한 번 더 쓴다.','The first card you play each fight is played one more time.',{replay:(g,r,v)=>g.tot.played===1?v+1:v});
rel('ginseng','산삼','Wild Ginseng','R','쓰러지면 한 번 체력 절반으로 되살아난다.','If you fall, come back once with half your HP.',{onDying:(g,r,v)=>{if(v)return v;if(r.used)return v;r.used=1;g.run.hp=Math.floor(g.run.maxHp/2);return '산삼'}});
rel('silverknife','은장도','Silver Knife','R','한 턴에 공격 카드를 3장 쓸 때마다 힘을 1 얻는다.','Every 3 attack cards in one turn give 1 Strength.',{onPlay:(g,r,a)=>MT.def(a.c).t==='A'&&!MT.def(a.c).token&&g.t.atk%3===0?g.pow(g.P,'str',1):0});
rel('zither','거문고','Geomungo','R','한 턴에 스킬 카드를 3장 쓸 때마다 모든 적에게 피해를 7 준다.','Every 3 skill cards in one turn deal 7 damage to all enemies.',{onPlay:async(g,r,a)=>{if(MT.def(a.c).t==='S'&&g.t.skill%3===0)for(const e of g.alive())await g.hurt(e,7,{})}});
rel('brazier','화로','Brazier','R','쉬는 곳에서 카드를 2장 새길 수 있다.','At rest sites you can engrave 2 cards.');
rel('cloth','보자기','Wrapping Cloth','S','물건을 2개 더 들고 다닐 수 있다.','Carry 2 more items.',{get:run=>{run.potions.push(null,null)}});
rel('recorder','녹음기','Recorder','S','턴마다 문장을 하나 더 풀 수 있다.','Answer 1 more sentence each turn.');
rel('goldaxe','금도끼','Golden Axe','X','턴마다 기운을 1 더 얻는다. 더 이상 금화를 얻을 수 없다.','Gain 1 more energy each turn. You can no longer gain gold.',{en:1,nogold:1});
rel('silveraxe','은도끼','Silver Axe','X','카드 3장을 새긴다. 최대 체력이 6 줄어든다.','Engrave 3 cards. Your max HP drops by 6.',{get:run=>MT.addMax(run,-6),todo:['up',3]});
rel('ironaxe','쇠도끼','Iron Axe','X','정직에 대한 상이다. 최대 체력이 10 늘어나고 금화를 60 얻는다.','A reward for honesty. Max HP +10 and 60 gold.',{get:run=>{MT.addMax(run,10);run.gold+=60}});
rel('redthread','붉은 실','Red Thread','X','턴마다 카드를 1장 더 뽑는다. 덱에 걱정이 2장 들어간다.','Draw 1 more card each turn. Adds 2 Worries to your deck.',{drawCount:(g,r,v)=>v+1,get:run=>{run.deck.push(MT.mkCard('worry'),MT.mkCard('worry'))}});
rel('soup','미역국','Seaweed Soup','X','체력을 모두 회복하고 최대 체력이 12 늘어난다.','Recover all HP and raise your max HP by 12.',{get:run=>{MT.addMax(run,12);run.hp=run.maxHp}});
rel('babycoat','배냇저고리','Newborn’s Jacket','X','전투마다 첫 번째 공격을 피한다.','Avoid the first hit in each fight.',{onStart:g=>g.pow(g.P,'slip',1)});
rel('coral','산호 가지','Coral Branch','X','턴마다 기운을 1 더 얻는다. 쉬는 곳에서 체력을 회복할 수 없다.','Gain 1 more energy each turn. You can’t recover HP at rest sites.',{en:1,norest:1});
rel('clam','진주 조개','Pearl Clam','X','희귀 카드 1장을 고르고, 카드 1장을 덱에서 없앤다.','Choose a rare card, and remove a card from your deck.',{todo:['rare',1,'cut',1]});
rel('scale','용의 비늘','Dragon Scale','X','턴을 시작할 때마다 방어를 6 얻는다.','Gain 6 Block at the start of each turn.',{onTurnStart:g=>g.block(6,{raw:1})});
MT.RELIC_ART=['knife inkstone lamp shoes coins ricecake bandage umbrella bells tag needles notes earphones warmer talisman glass lens scissors mask lantern herbs key scarf skein'.split(' '),'typecase abacus compass calendar metaltype seal tigerclaw turtle pearl ginseng silverknife zither brazier cloth recorder goldaxe silveraxe ironaxe redthread soup babycoat coral clam scale'.split(' ')];

/* ---------- everyday goods: the products from the reading section, used like potions. w is the product word ---------- */
const P=MT.POTIONS={};const pot=(id,k,e,x,xe,o)=>{P[id]={id,k,e,x,xe,...o}};
pot('coldmed','감기약','Cold Medicine','나에게 걸린 나쁜 효과를 모두 없앤다.','Clears every bad effect on you.',{use:g=>{for(const k of ['weak','vuln','frail','fog','grab'])if(g.P.pw[k])g.setPow(g.P,k,0);if((g.P.pw.str||0)<0)g.setPow(g.P,'str',0)}});
pot('digest','소화제','Digestive Medicine','손에 있는 나쁜 카드를 없애고 카드를 3장 뽑는다.','Bad cards in your hand vanish. Draw 3 cards.',{use:async g=>{for(const c of g.hand.slice())if('XC'.includes(MT.def(c).t))await g.exhaust(c);await g.drawN(3)}});
pot('eyedrops','안약','Eye Drops','눈이 맑아진다. 각인을 3 얻는다.','Your eyes clear up. Gain 3 Imprints.',{use:g=>g.imprint(3)});
pot('milk','우유','Milk','체력을 15 회복한다.','Recover 15 HP.',{use:g=>g.heal(15),any:run=>MT.heal(run,15)});
pot('juice','주스','Juice','기운을 2 얻는다.','Gain 2 energy.',{use:g=>g.energy(2)});
pot('gum','껌','Chewing Gum','모든 적이 3턴 동안 약화된다.','All enemies are Weak for 3 turns.',{use:g=>g.powAll('weak',3)});
pot('soap','비누','Soap','미끄러워서 다음 공격을 피한다.','You’re so slippery that you avoid the next hit.',{use:g=>g.pow(g.P,'slip',1)});
pot('perfume','향수','Perfume','모든 적이 2턴 동안 취약해진다.','All enemies are Vulnerable for 2 turns.',{use:g=>g.powAll('vuln',2)});
pot('shampoo','샴푸','Shampoo','거품이 몸을 감싼다. 방어를 15 얻는다.','Bubbles wrap around you. Gain 15 Block.',{use:g=>g.block(15,{raw:1})});
pot('dye','염색약','Hair Dye','적에게 먹을 10 바른다.','Apply 10 Ink to an enemy.',{tg:1,use:(g,t)=>g.pow(t,'ink',10)});
pot('detergent','세제','Laundry Detergent','적의 힘과 방어를 씻어 내고 피해를 12 준다.','Wash away an enemy’s Strength and Block, then deal 12 damage.',{tg:1,use:async(g,t)=>{t.block=0;if((t.pw.str||0)>0)g.setPow(t,'str',0);await g.hurt(t,12,{})}});
pot('toothpaste','치약','Toothpaste','민첩을 2 얻는다.','Gain 2 Dexterity.',{use:g=>g.pow(g.P,'dex',2)});
pot('tissue','휴지','Tissue','카드를 3장 뽑는다.','Draw 3 cards.',{use:g=>g.drawN(3)});
pot('newspaper','신문','Newspaper','신문지를 말아서 적을 때린다. 피해를 22 준다.','Roll it up and whack an enemy for 22 damage.',{tg:1,use:(g,t)=>g.hurt(t,22,{})});
pot('bread','빵','Bread','최대 체력이 5 늘어난다.','Raise your max HP by 5.',{use:g=>{MT.addMax(g.run,5);g.fx('heal',{n:5})},any:run=>MT.addMax(run,5)});
pot('thermo','체온계','Thermometer','열이 오른다. 힘을 2 얻는다.','Your temperature rises. Gain 2 Strength.',{use:g=>g.pow(g.P,'str',2)});
MT.POTION_ART='coldmed digest eyedrops milk juice gum soap perfume shampoo dye detergent toothpaste tissue newspaper bread thermo'.split(' ');

/* ---------- a spirit greets you at the start of every act ---------- */
MT.SPIRITS={
1:{id:'sp_mountain',k:'산신령',e:'The Mountain Spirit',say:[['어서 오너라.','Welcome.'],['이 도끼가 네 도끼냐?','Is this axe yours?']],gifts:['goldaxe','silveraxe','ironaxe']},
2:{id:'sp_samsin',k:'삼신할머니',e:'Grandmother Samsin',say:[['아이고, 많이 다쳤구나.','Oh dear, you’re badly hurt.'],['하나만 골라 보렴.','Go on, pick one.']],gifts:['redthread','soup','babycoat']},
3:{id:'sp_dragonking',k:'용왕',e:'The Dragon King',say:[['여기까지 온 사람은 네가 처음이다.','You are the first to come this far.'],['바다의 선물을 주겠다.','I will give you a gift from the sea.']],gifts:['coral','clam','scale']}};

/* ---------- things that happen in “?” rooms. do(run,ui) returns a line to show ---------- */
const lose=(run,n)=>MT.hurtRun(run,n);
MT.EVENTS=[
{id:'well',art:['events_1',0],k:'우물 속 목소리',e:'The Voice in the Well',tx:[['깊은 우물에서 작은 목소리가 들린다.','A small voice is coming from a deep well.'],['“내 말을 들어 주면 선물을 줄게.”','“If you listen to me, I’ll give you a gift.”']],
 o:[{k:'귀를 기울인다',e:'Listen closely',f:'체력 -8, 유물 1개',fe:'−8 HP, gain a relic',do:async(run,ui)=>{lose(run,8);await ui.relic(MT.rollRelic(run));return ['목소리는 차가웠지만 약속을 지켰다.','The voice was cold, but it kept its promise.']}},
  {k:'동전을 던진다',e:'Throw in a coin',f:'금화 -40, 체력 +25',fe:'−40 gold, +25 HP',can:r=>r.gold>=40,do:run=>{run.gold-=40;MT.heal(run,25);return ['따뜻한 물이 솟아올랐다.','Warm water came rising up.']}},
  {k:'그냥 지나간다',e:'Just walk past',f:'아무 일도 없다',fe:'Nothing happens',do:()=>['목소리가 점점 작아졌다.','The voice grew fainter and fainter.']}]},
{id:'goblin',art:['events_1',1],k:'도깨비와 메밀묵',e:'The Goblin and the Buckwheat Jelly',tx:[['배고픈 도깨비가 길을 막고 있다.','A hungry goblin is blocking the road.'],['도깨비는 메밀묵을 아주 좋아한다.','Goblins love buckwheat jelly.']],
 o:[{k:'메밀묵을 사 준다',e:'Buy him some buckwheat jelly',f:'금화 -50, 유물 1개',fe:'−50 gold, gain a relic',can:r=>r.gold>=50,do:async(run,ui)=>{run.gold-=50;await ui.relic(MT.rollRelic(run,'U'));return ['도깨비가 웃으면서 선물을 주었다.','The goblin laughed and gave you a present.']}},
  {k:'씨름을 하자고 한다',e:'Challenge him to wrestle',f:'문제를 맞히면 카드 1장, 틀리면 체력 -9',fe:'Right answer: a rare card. Wrong: −9 HP',do:async(run,ui)=>{if(await ui.quiz()){await ui.cards(MT.cardChoices(run,3,{rar:'R'}));return ['도깨비가 넘어졌다. 도깨비는 약속을 지켰다.','The goblin fell over, and he kept his word.']}lose(run,9);return ['도깨비의 힘이 훨씬 셌다.','The goblin was much stronger.']}},
  {k:'돌아간다',e:'Go around him',f:'아무 일도 없다',fe:'Nothing happens',do:()=>['도깨비가 섭섭한 얼굴로 손을 흔들었다.','The goblin waved with a disappointed look.']}]},
{id:'robe',art:['events_1',2],k:'선녀의 날개옷',e:'The Heavenly Maiden’s Robe',tx:[['소나무에 빛나는 날개옷이 걸려 있다.','A shining winged robe is hanging on a pine tree.'],['선녀가 옷을 찾고 있다.','A heavenly maiden is looking for her clothes.']],
 o:[{k:'옷을 돌려준다',e:'Give the robe back',f:'카드 1장을 덱에서 없앤다',fe:'Remove a card from your deck',do:async(run,ui)=>{await ui.cut(1);return ['선녀는 고맙다고 말하고 하늘로 올라갔다.','She thanked you and rose into the sky.']}},
  {k:'옷을 숨긴다',e:'Hide the robe',f:'유물 1개, 저주 “후회”',fe:'Gain a relic and the curse Regret',do:async(run,ui)=>{await ui.relic(MT.rollRelic(run,'R'));ui.curse('regret');return ['선녀는 울면서 떠났다. 마음이 무겁다.','She left in tears. Your heart feels heavy.']}}]},
{id:'gourd',art:['events_1',3],k:'흥부의 박',e:'Heungbu’s Gourd',tx:[['커다란 박이 길에 놓여 있다.','A huge gourd is lying in the road.'],['옆에 톱도 하나 있다.','There is a saw next to it.']],
 o:[{k:'박을 탄다',e:'Saw it open',f:'무엇이 나올지 모른다',fe:'You don’t know what will come out',do:async(run,ui)=>{const r=MT.dice(run,'event').int(0,3);if(r===0){MT.gold(run,110);return ['박에서 금화가 쏟아져 나왔다!','Gold coins poured out of the gourd!']}if(r===1){await ui.potion(MT.rollPotion(run));await ui.potion(MT.rollPotion(run));return ['박에서 쓸 만한 물건이 나왔다.','Some useful things came out.']}if(r===2){await ui.up(1);return ['박에서 좋은 조각칼이 나왔다.','A fine carving knife came out.']}MT.gold(run,160);ui.curse('debt');return ['금화가 나왔지만 빚쟁이도 따라 나왔다.','Gold came out, but so did a debt collector.']}},
  {k:'박을 그대로 둔다',e:'Leave it alone',f:'체력 +10',fe:'+10 HP',do:run=>{MT.heal(run,10);return ['박 옆에서 잠깐 쉬었다.','You rested beside the gourd for a moment.']}}]},
{id:'tiger',art:['events_2',0],k:'떡 하나 주면',e:'If You Give Me a Rice Cake',tx:[['호랑이가 길을 막고 말한다.','A tiger blocks the path and speaks.'],['“떡 하나 주면 안 잡아먹지.”','“Give me one rice cake and I won’t eat you.”']],
 o:[{k:'가지고 있는 물건을 준다',e:'Give it something you’re carrying',f:'물건 -1, 카드 2장 새기기',fe:'Lose an item, engrave 2 cards',can:r=>r.potions.some(Boolean),do:async(run,ui)=>{const i=run.potions.findIndex(Boolean);run.potions[i]=null;await ui.up(2);return ['호랑이가 맛있게 먹고 길을 비켜 주었다.','The tiger ate happily and moved out of the way.']}},
  {k:'금화를 준다',e:'Give it gold',f:'금화 -60',fe:'−60 gold',can:r=>r.gold>=60,do:run=>{run.gold-=60;return ['호랑이는 금화도 좋아했다.','It turns out tigers like gold too.']}},
  {k:'맞서 싸운다',e:'Fight back',f:'체력 -11, 카드 1장',fe:'−11 HP, choose a better card',do:async(run,ui)=>{lose(run,11);await ui.cards(MT.cardChoices(run,3,{rar:'U'}));return ['크게 다쳤지만 호랑이도 도망갔다.','You were badly hurt, but the tiger ran away too.']}}]},
{id:'tray',art:['events_2',1],k:'빈 활자판',e:'The Empty Type Tray',tx:[['활자판에 한 자리가 비어 있다.','One space in the type tray is empty.'],['먹 냄새가 아직 남아 있다.','It still smells of ink.']],
 o:[{k:'카드 1장을 똑같이 찍는다',e:'Print a copy of one card',f:'카드 1장 복사',fe:'Duplicate a card',do:async(run,ui)=>{await ui.dup();return ['종이에서 똑같은 카드가 나왔다.','The same card came off the paper.']}},
  {k:'글자를 다시 새긴다',e:'Carve the letters again',f:'체력 -7, 카드 2장 새기기',fe:'−7 HP, engrave 2 cards',do:async(run,ui)=>{lose(run,7);await ui.up(2);return ['손을 다쳤지만 글자는 아름다웠다.','You hurt your hand, but the letters were beautiful.']}},
  {k:'활자판을 정리한다',e:'Tidy up the tray',f:'금화 +35',fe:'+35 gold',do:run=>{MT.gold(run,35);return ['활자 밑에 금화가 있었다.','There was gold under the type.']}}]},
{id:'magpie',art:['events_2',2],k:'까치의 종',e:'The Magpies’ Bell',tx:[['까치들이 머리로 큰 종을 치고 있다.','Magpies are striking a great bell with their heads.'],['옛날에 한 나그네가 구해 준 까치들이다.','A traveler once saved these magpies.']],
 o:[{k:'까치들을 돕는다',e:'Help the magpies',f:'체력 -6, 최대 체력 +9',fe:'−6 HP, max HP +9',do:run=>{lose(run,6);MT.addMax(run,9);return ['종이 세 번 울렸다.','The bell rang three times.']}},
  {k:'종소리를 듣는다',e:'Listen to the bell',f:'체력 +20',fe:'+20 HP',do:run=>{MT.heal(run,20);return ['종소리를 듣고 마음이 편해졌다.','The sound of the bell put you at ease.']}}]},
{id:'mirror',art:['events_2',3],k:'거울 속의 나',e:'Me in the Mirror',tx:[['거울 속의 내가 나와 다르게 움직인다.','The me in the mirror moves differently from me.'],['거울 속의 내가 손을 내민다.','It holds out its hand.']],
 o:[{k:'손을 잡는다',e:'Join hands',f:'카드 2장이 다른 카드로 변한다',fe:'Transform 2 cards',do:async(run,ui)=>{await ui.trans(2);return ['누가 진짜인지 알 수 없게 되었다.','You can no longer tell which one is real.']}},
  {k:'거울을 깬다',e:'Break the mirror',f:'유물 1개, 저주 “걱정”',fe:'Gain a relic and the curse Worry',do:async(run,ui)=>{await ui.relic(MT.rollRelic(run));ui.curse('worry');return ['깨진 거울 뒤에 무언가가 있었다.','There was something behind the broken mirror.']}},
  {k:'눈을 감는다',e:'Close your eyes',f:'체력 +8',fe:'+8 HP',do:run=>{MT.heal(run,8);return ['눈을 뜨니까 거울이 없었다.','When you opened your eyes, the mirror was gone.']}}]},
{id:'train',art:['events_3',0],k:'막차',e:'The Last Train',tx:[['물에 잠긴 골목에 지하철이 서 있다.','A subway train is standing in the flooded alley.'],['오늘의 마지막 열차다.','It is the last train of the day.']],
 o:[{k:'자리에 앉아서 쉰다',e:'Sit down and rest',f:'체력 +22',fe:'+22 HP',do:run=>{MT.heal(run,22);return ['잠깐 잠이 들었다가 깼다.','You dozed off for a moment and woke up.']}},
  {k:'떨어진 가방을 연다',e:'Open the lost bag',f:'물건 2개, 저주 “빚”',fe:'2 items and the curse Debt',do:async(run,ui)=>{await ui.potion(MT.rollPotion(run));await ui.potion(MT.rollPotion(run));ui.curse('debt');return ['가방 주인이 곧 찾으러 올 것이다.','The owner will come looking for it soon.']}},
  {k:'문이 닫히기 전에 내린다',e:'Get off before the doors close',f:'금화 +30',fe:'+30 gold',do:run=>{MT.gold(run,30);return ['승강장에서 금화를 주웠다.','You picked up some gold on the platform.']}}]},
{id:'fortune',art:['events_3',1],k:'점집',e:'The Fortune Teller',tx:[['작은 방에 촛불이 가득하다.','A small room is full of candles.'],['“앞날을 알고 싶으면 앉으세요.”','“Sit down if you want to know your future.”']],
 o:[{k:'점을 본다',e:'Have your fortune told',f:'금화 -35, 카드 5장 중 1장',fe:'−35 gold, choose 1 of 5 cards',can:r=>r.gold>=35,do:async(run,ui)=>{run.gold-=35;await ui.cards(MT.cardChoices(run,5));return ['“이 카드가 당신을 도와줄 거예요.”','“This card will help you.”']}},
  {k:'손금을 보여 준다',e:'Show her your palm',f:'최대 체력 -4, 카드 1장 없애기',fe:'Max HP −4, remove a card',do:async(run,ui)=>{MT.addMax(run,-4);await ui.cut(1);return ['손에서 줄 하나가 사라졌다.','One line disappeared from your palm.']}},
  {k:'믿지 않는다',e:'Don’t believe her',f:'아무 일도 없다',fe:'Nothing happens',do:()=>['촛불이 한꺼번에 꺼졌다.','All the candles went out at once.']}]},
{id:'sewing',art:['events_3',2],k:'낡은 재봉틀',e:'The Old Sewing Machine',tx:[['낡은 재봉틀 위에 만들다 만 코트가 있다.','A half-made coat lies on an old sewing machine.'],['바늘에 붉은 실이 끼워져 있다.','Red thread is still in the needle.']],
 o:[{k:'코트를 완성한다',e:'Finish the coat',f:'금화 -30, 최대 체력 +8',fe:'−30 gold, max HP +8',can:r=>r.gold>=30,do:run=>{run.gold-=30;MT.addMax(run,8);return ['코트가 몸에 꼭 맞았다.','The coat fit you perfectly.']}},
  {k:'안감을 덧댄다',e:'Sew in a lining',f:'카드 1장의 새김 +2',fe:'One card gains 2 engraving marks',do:async(run,ui)=>{await ui.mark(2);return ['안감에 글자를 새겨 넣었다.','You stitched letters into the lining.']}},
  {k:'실만 가져간다',e:'Take only the thread',f:'물건 1개',fe:'Gain an item',do:async(run,ui)=>{await ui.potion(MT.rollPotion(run));return ['서랍 안에 다른 물건도 있었다.','There was something else in the drawer too.']}}]}];
MT.gold=(run,n)=>{if(n>0&&run.relics.some(r=>MT.RELICS[r.id].nogold))return 0;run.gold=Math.max(0,run.gold+n);return n};
})(typeof window!=='undefined'?window:globalThis);
