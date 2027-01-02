/* foes.js: who stands in his way. Everybody here is a person or a stray animal. Some of them have a rogue AI in their heads: it moves them, and
   only he can see it, through the implant in his own head. And who you meet in each act */
(function(R){
const MT=R.MT=R.MT||{};const E=MT.ENEMIES={};
const foe=(id,k,e,hp,o)=>{E[id]={id,k,e,hp,...o}};
/* a move: k and e are its name, ic its picture, d damage, h hits, b block, run anything else, say is what a whispering enemy says out loud */
const A=(k,e,d,h,o)=>({k,e,ic:h&&h!==1?'multi':'atk',d,h:h||1,...o}),D=(k,e,b,o)=>({k,e,ic:'def',b,...o}),B=(k,e,run,o)=>({k,e,ic:'buff',run,...o}),X=(k,e,run,o)=>({k,e,ic:'bad',run,...o});
const cyc=(...l)=>(g,e)=>l[e.n%l.length];
const noRep=(g,e,w,max)=>{const h=e.hist;const l=w.filter(x=>!(h.length>=(max||2)&&h.slice(-(max||2)).every(y=>y===x[0])));return g.d.weighted(l.length?l:w)};
const me=g=>g.P,junk=(id,n,where)=>g=>g.add(id,where||'disc',n);

/* ===================== Act 1: 불 꺼진 골목 ===================== */
foe('egg','얼굴 없는 직원','Faceless Clerk',[56,61],{art:'en_egg',ai:(g,e)=>noRep(g,e,[['bump',4],['blank',3],['shell',2]],1),
 onHurt:async(g,e)=>{if(!e.mem.c&&e.hp<=e.maxHp/2){e.mem.c=1;e.block=0;await g.pow(e,'cracked',1);await g.pow(e,'str',3);await g.pow(e,'vuln',2)}},
 moves:{bump:A('도끼 휘두르기','Axe Swing',13),blank:A('텅 빈 얼굴','Blank Face',9,1,{ic:'atkbad',run:g=>g.pow(me(g),'frail',2)}),shell:D('도끼 고쳐 잡기','Regrip',8,{run:(g,e)=>g.pow(e,'str',1),ic:'defbuff'})}});
foe('wisp','불 까마귀','Fire Crow',[22,26],{art:'en_wisp',ai:(g,e)=>noRep(g,e,[['flick',5],['dazzle',2]],2),onDeath:async(g,e)=>{for(const x of g.alive())await g.pow(x,'str',1)},
 moves:{flick:A('튀는 불꽃','Spark',8),dazzle:X('눈부심','Dazzle',g=>g.pow(me(g),'weak',1))}});
foe('water','하수구 낚시꾼','Sewer Angler',[66,72],{art:'en_water',ai:cyc('grab','pull','drown'),moves:{grab:A('발목 잡기','Grab the Ankle',11,1,{ic:'atkbad',run:g=>g.pow(me(g),'grab',1)}),pull:A('작살 찌르기','Harpoon Jab',8,2),drown:A('물속으로 끌기','Drag Under',21)}});
foe('post','문지기','Doorman',[52,57],{art:'en_post',pw:{stay:1},init:(g,e)=>{e.block=10},ai:(g,e)=>e.n<1?'stand':e.n%3===1?'fall':e.n%3===2?'stand':'roar',moves:{stand:D('버티기','Stand Firm',7),fall:A('몽둥이질','Club Swing',21),roar:X('노려보기','Glare',async g=>{await g.pow(me(g),'vuln',2)},{b:5})}});
foe('shoe','신발 도둑','Shoe Thief',[48,54],{art:'en_shoe',ai:(g,e)=>e.n>=3?'run':'steal',onDeath:async(g,e)=>{const n=(e.mem.g||0)+12;g.run.gold+=n;await g.fx('gold',{n})},
 moves:{steal:A('신발 훔치기','Steal Shoes',11,1,{ic:'atkbad',run:async(g,e)=>{const n=Math.min(g.run.gold,12);g.run.gold-=n;e.mem.g=(e.mem.g||0)+n;await g.fx('gold',{n:-n})}}),run:{k:'도망가기',e:'Run Away',ic:'run',run:(g,e)=>g.flee(e)}}});
foe('scare','골목 감시꾼','Alley Lookout',[56,62],{art:'en_scare',ai:cyc('nails','stuff','swing'),moves:{nails:A('못 박힌 방망이','Nailed Bats',6,2),stuff:D('못 더 박기','More Nails',8,{ic:'defbuff',run:(g,e)=>g.pow(e,'thorns',3)}),swing:A('크게 휘두르기','Big Swing',16,1,{run:(g,e)=>{if(e.pw.thorns)g.setPow(e,'thorns',0)}})}});
foe('dog','세 눈 들개','Three-Eyed Stray',[130,137],{art:'el_dog',elite:1,pw:{eyes:1},onPlay:async(g,e)=>{if(g.t.played>4)await g.pow(e,'str',1)},ai:cyc('howl','bite','pounce'),
 moves:{howl:X('울부짖기','Howl',async g=>{await g.pow(me(g),'vuln',2)}),bite:A('물어뜯기','Bite',6,3),pounce:A('덮치기','Pounce',23)}});
foe('wrestler','내기 싸움꾼','Prizefighter',[136,143],{art:'el_wrestler',elite:1,pw:{sash:38},onTurnEnd:async(g,e)=>{if((e.turnDmg||0)>38&&!e.mem.f){e.mem.f=2;await g.pow(e,'stun',1)}else if(e.mem.f)e.mem.f--},ai:cyc('grip','trip','charge','throw'),
 moves:{grip:A('멱살 잡기','Grab by the Collar',16,1,{b:8,ic:'atkdef'}),trip:A('다리 걸기','Leg Trip',11,2),charge:B('기합','Battle Cry',(g,e)=>g.pow(e,'str',3)),throw:A('내던지기','Big Throw',36)}});
foe('jangsanbeom','그리운 목소리','The Voice You Miss',[280,280],{art:'boss_jangsanbeom',boss:1,gates:[.66,.33],pw:{whisper:1},ai:(g,e)=>e.n%4===0?'call':e.n%4===1?'claw':e.n%4===2?'fur':'pounce',
 moves:{call:X('목소리 흉내','Copied Voice',async g=>{await g.add('charm','draw',2);await g.pow(me(g),'weak',2)},{say:['내 목소리에 홀려라.','Fall under the spell of my voice.']}),claw:A('할퀴기','Claw',12,2,{say:['여러 번 할퀴어 주마.','I’ll scratch you again and again.']}),fur:D('어둠 속으로 숨기','Slip into the Dark',14,{ic:'defbuff',run:(g,e)=>g.pow(e,'str',2),say:['몸을 지키면서 힘을 모으겠다.','I’ll guard myself while I gather strength.']}),pounce:A('덮치기','Pounce',32,1,{say:['한 번에 끝내 주마.','I’ll finish you in one go.']})}});
foe('imugi','막차 기관사','The Last Train Driver',[280,280],{art:'boss_imugi',boss:1,gates:[.66,.33],ai:cyc('coil','bite','gather','tail'),onGate:async(g,e)=>{if(e.gi===2){for(const k of ['ink','weak','vuln'])if(e.pw[k])g.setPow(e,k,0);await g.pow(e,'str',2)}},
 moves:{coil:A('쇠사슬 감기','Chain Coil',14,1,{b:10,ic:'atkdef'}),bite:A('갈고리 던지기','Hook Throw',26,1),gather:B('출발 준비','Ready to Depart',async(g,e)=>{await g.pow(e,'str',2)},{b:8}),tail:A('쇠사슬 휘두르기','Chain Lash',6,4)}});

/* ===================== Act 2: 지하 장터 ===================== */
foe('bride','칼춤 무용수','Blade Dancer',[74,80],{art:'en_bride',ai:(g,e)=>noRep(g,e,[['sleeve',4],['shy',3],['cheer',g.alive().length>1?4:0]],1),
 moves:{sleeve:A('칼춤','Blade Dance',10,2),shy:X('차가운 눈길','Cold Glance',g=>g.pow(me(g),'frail',2),{b:8}),cheer:B('흥 돋우기','Lift the Mood',async(g,e)=>{for(const x of g.alive())if(x!==e)g.healE(x,10);e.block+=10;await g.fx('eblock',{e,n:10})})}});
foe('noble','사채업자','Loan Shark',[80,86],{art:'en_noble',ai:(g,e)=>noRep(g,e,[['fan',4],['order',g.alive().length>1?4:1],['cough',2]],1),
 moves:{fan:A('칼 휘두르기','Saber Slash',19),order:B('호통','Bark Orders',async(g,e)=>{const o=g.alive().filter(x=>x!==e);for(const x of o.length?o:[e])await g.pow(x,'str',2)}),cough:X('빚 독촉','Demand Payment',g=>g.pow(me(g),'weak',2),{b:10})}});
foe('sackman','고물 장수','Scrap Dealer',[128,136],{art:'en_sack',ai:cyc('snatch','pipe','swing'),onHurt:async(g,e,n)=>{if(e.mem.s&&e.mem.s.length){e.mem.d=(e.mem.d||0)+n;if(e.mem.d>=20)await back(g,e)}},onDeath:(g,e)=>back(g,e),
 moves:{snatch:X('그물에 넣기','Into the Net',async(g,e)=>{if(!g.draw.length&&g.disc.length){g.draw=g.d.shuffle(g.disc);g.disc=[]}const c=g.draw.pop();if(c){(e.mem.s=e.mem.s||[]).push(c);e.mem.d=0;e.pw.sack=e.mem.s.length;await g.fx('stolen',{e,c})}},{b:8}),pipe:A('낫 휘두르기','Sickle Swing',26),swing:A('고물 던지기','Throw Scrap',13,2)}});
async function back(g,e){const l=e.mem.s||[];if(!l.length)return;e.mem.s=[];e.mem.d=0;delete e.pw.sack;for(const c of l){if(g.hand.length<10)g.hand.push(c);else g.disc.push(c)}await g.fx('toHand',{cards:l})}
foe('dark','철거꾼','The Wrecker',[122,128],{art:'en_dark',pw:{looming:1},onPlay:async(g,e,a)=>{if(a.t===e&&MT.def(a.c).t==='A')await g.pow(e,'str',1)},ai:(g,e)=>noRep(g,e,[['loom',4],['swallow',3],['dusk',2]],1),
 moves:{loom:A('망치질','Hammer Blow',21),swallow:A('벽 부수기','Wall Breaker',29),dusk:X('불 끄기','Lights Out',async g=>{await g.pow(me(g),'vuln',1);await g.pow(me(g),'frail',1)},{b:10})}});
foe('tigerghost','호객꾼','The Tout',[104,110],{art:'en_tigerghost',pw:{whisper:1},ai:(g,e)=>noRep(g,e,[['call',e.n?2:9],['claw',4],['pull',3]],1),
 moves:{call:X('이름 부르기','Call Your Name',g=>g.add('charm','draw',2),{b:6,say:['내 목소리에 홀려라.','Fall under the spell of my voice.']}),claw:A('갈고리 지팡이','Hooked Cane',23,1,{say:['한 번에 끝내 주마.','I’ll finish you in one go.']}),pull:A('끌고 가기','Drag Away',10,2,{say:['두 번 때려 주마.','I’ll hit you twice.']})}});
foe('rat','얼굴 도둑','Face Thief',[122,130],{art:'en_rat',pw:{copycat:1},ai:(g,e)=>e.n%2===0?'mimic':noRep(g,e,[['gnaw',3],['hide',2]],1),
 moves:{mimic:A('흉내 내기','Mimic',(g,e)=>e.mem.cp||20,1,{setup:(g,e)=>{e.mem.cp=Math.max(20,Math.min(34,g.lastHit||20))}}),gnaw:A('마구 베기','Wild Slashes',10,3),hide:D('얼굴 바꾸기','Change Faces',14,{ic:'defbuff',run:(g,e)=>g.pow(e,'str',2)})}});
foe('exec','정육점 주인','The Butcher',[222,232],{art:'el_exec',elite:1,ai:cyc('dance','spray','slash','cut'),moves:{dance:B('칼 갈기','Sharpen the Blade',(g,e)=>g.pow(e,'str',2),{b:12}),spray:X('술 뿜기','Spit Liquor',async g=>{await g.pow(me(g),'vuln',1);await g.add('burn','disc',1)}),slash:A('휘두르기','Slash',15,2),cut:A('단칼','One Clean Cut',46)}});
foe('yeongno','배고픈 은행장','The Hungry Banker',[236,246],{art:'el_yeongno',elite:1,pw:{count:95},ai:(g,e)=>['snap','bibi','devour'][e.n%3],onRoundEnd:async(g,e)=>{if(e.pw.count<100){e.pw.count++;if(e.pw.count===100){await g.pow(e,'str',6);await g.fx('say',{e,k:'백 명!',e2:'One hundred!'})}else g.fx('pow',{x:e,k:'count',n:1,quiet:1})}},
 moves:{snap:A('집게로 집기','Claw Grab',27),bibi:X('경고음','Warning Beep',async g=>{await g.pow(me(g),'weak',2);await g.pow(me(g),'frail',2)},{b:12}),devour:A('삼키기','Devour',15,2,{run:(g,e)=>g.healE(e,8)})}});
foe('jeongisu','라디오 이야기꾼','The Radio Storyteller',[430,430],{art:'boss_jeongisu',boss:1,gates:[.66,.33],pw:{story:1},ai:cyc('open','rise','crisis','climax'),init:(g,e)=>{e.mem.r=0},
 moves:{open:X('발단','The Beginning',async g=>{await g.pow(me(g),'weak',2);await g.pow(me(g),'frail',2)},{b:14}),rise:A('전개','Rising Action',19,2),crisis:B('위기','The Crisis',(g,e)=>g.pow(e,'str',3),{b:18}),
  climax:A('절정','The Climax',(g,e)=>g.tot.right-(e.mem.r||0)>=3?30:60,1,{run:(g,e)=>{e.mem.r=g.tot.right}})}});
foe('gumiho','가상 아이돌','The Virtual Idol',[425,425],{art:'boss_gumiho',boss:1,gates:[.66,.33],pw:{tails:9},ai:cyc('lash','charm','fire','lash','drain'),onHurt:async(g,e)=>{const n=Math.max(1,Math.ceil(e.hp/e.maxHp*9));if(n<e.pw.tails)g.setPow(e,'tails',n)},
 moves:{lash:A('전선 채찍','Wire Whip',5,(g,e)=>Math.max(2,Math.ceil((e.pw.tails||1)/2)+1)),charm:X('팬 서비스','Fan Service',async g=>{await g.add('charm','draw',2);await g.pow(me(g),'vuln',2)},{b:12}),fire:A('무대 불꽃','Stage Fire',26,1,{ic:'atkbad',run:g=>g.add('burn','disc',1)}),drain:A('환호 삼키기','Swallow the Cheers',24,1,{ic:'atkbuff',run:(g,e)=>g.healE(e,12)})}});

/* ===================== Act 3: 말 없는 궁 ===================== */
foe('soldier','녹슨 병사','Rusted Soldier',[74,80],{art:'en_soldier',onDeath:g=>g.over?0:g.add('stain','disc',1),ai:(g,e)=>noRep(g,e,[['spear',5],['wall',2],['rush',3]],1),moves:{spear:A('창 찌르기','Spear Thrust',19),wall:D('방패 벽','Shield Wall',9,{run:async g=>{for(const x of g.alive()){x.block+=5}}}),rush:A('돌격','Charge',9,2)}});
foe('historian','눈먼 기록관','The Blind Archivist',[186,194],{art:'en_historian',pw:{record:0.0001},init:(g,e)=>{e.mem.t={A:0,S:0,P:0};e.pw.record=0.0001},onPlay:(g,e,a)=>{const t=MT.def(a.c).t;if(e.mem.t[t]!=null)e.mem.t[t]++;e.pw.record=Math.max(...Object.values(e.mem.t))||0.0001},ai:cyc('stab','write','verdict'),
 moves:{stab:A('강철 펜','Steel Pen',35),write:B('받아쓰기','Take It Down',(g,e)=>g.pow(e,'str',1),{b:16}),verdict:A('기록 공개','Read the Record',(g,e)=>Math.min(54,14+4*Math.round(e.pw.record||0)),1,{run:(g,e)=>{e.mem.t={A:0,S:0,P:0};e.pw.record=0.0001}})}});
foe('lady','접속자','The Connected',[118,126],{art:'en_lady',ai:(g,e)=>noRep(g,e,[['needle',4],['dark',3],['mend',g.alive().length>1?3:0]],1),moves:{needle:A('바늘','Needles',10,3),dark:X('보라색 불빛','Violet Light',async g=>{await g.pow(me(g),'fog',2);await g.pow(me(g),'weak',2)},{b:12}),mend:B('전원 공급','Power Supply',async(g,e)=>{for(const x of g.alive())g.healE(x,14)})}});
foe('bell','종지기','Bell Keeper',[206,216],{art:'en_bell',pw:{toll:3},ai:(g,e)=>e.pw.toll<=1?'toll':noRep(g,e,[['swing',3],['stand',2]],1),onRoundEnd:async(g,e)=>{},moves:{swing:A('쇠망치','Iron Hammer',30,1,{run:(g,e)=>{e.pw.toll--}}),stand:D('버티기','Brace',18,{run:(g,e)=>{e.pw.toll--}}),toll:A('종 치기','Ring the Bell',54,1,{run:(g,e)=>{e.pw.toll=3}})}});
foe('haetae','검열관','The Censor',[190,198],{art:'en_haetae',pw:{judge:1},onRight:(g,e)=>{if(!e.half){e.half=1;g.fx('say',{e,k:'옳다.',e2:'Right.'});g.fx('refresh',{})}},ai:cyc('roar','judge','charge'),moves:{roar:X('경고 방송','Warning Broadcast',g=>g.pow(me(g),'vuln',2),{b:14}),judge:A('심판','Judgment',52),charge:A('방패 돌진','Shield Charge',20,2)}});
foe('painter','떠돌이 화가','Wandering Painter',[170,178],{art:'en_painter',ai:cyc('stroke','flock','sign'),moves:{stroke:A('페인트 뿌리기','Splash Paint',13,2,{ic:'atkbad',run:g=>g.add('stain','draw',2)}),flock:B('새 그리기','Paint Birds',(g,e)=>g.pow(e,'str',2),{b:15}),sign:A('서명','Signature',36)}});
foe('bulgasari','쇠 먹는 멧돼지','Iron-Eating Boar',[330,342],{art:'el_bulgasari',elite:1,ai:cyc('eat','chew','ram'),moves:{eat:B('쇠 먹기','Eat Iron',async(g,e)=>{const l=g.disc.concat(g.draw).filter(c=>MT.def(c).t==='A');if(l.length)await g.exhaust(g.d.pick(l));await g.pow(e,'str',2)},{b:16}),chew:A('씹기','Chew',15,3),ram:A('들이받기','Ram',48)}});
foe('gangcheori','불타는 기술자','The Burning Engineer',[322,334],{art:'el_gangcheori',elite:1,ai:cyc('breath','drought','tail'),moves:{breath:A('불 뿜기','Flamethrower',37,1,{ic:'atkbad',run:g=>g.add('burn','disc',2)}),drought:X('정전','Blackout',async g=>{g.next.en-=1;await g.pow(me(g),'weak',2)},{b:18}),tail:A('불길 휩쓸기','Sweeping Fire',16,3)}});
foe('mukwang','마지막 관리자','The Last Administrator',[660,660],{art:'boss_mukwang',boss:1,final:1,gates:[.66,.33],ai:(g,e)=>{const p=e.gi||0;const m=e.mem.k=(e.mem.k==null?-1:e.mem.k)+1;return p===0?['decree','strike','hands'][m%3]:p===1?['six','steal','strike','six'][m%4]:['rise','end','six'][m%3]},onGate:async(g,e)=>{e.mem.k=-1;for(const k of ['weak','vuln'])if(e.pw[k])g.setPow(e,k,0);if(e.gi===2)await g.pow(e,'str',2)},
 moves:{decree:X('접속 차단','Access Denied',async g=>{await g.pow(me(g),'fog',3);await g.pow(me(g),'frail',2)},{b:20}),strike:A('검 내려치기','Sword Strike',40),hands:A('두 손','Two Hands',20,2),six:A('여섯 손','Six Hands',9,6),steal:X('말 삭제','Delete Words',async g=>{const l=g.draw.concat(g.disc).filter(c=>!'XC'.includes(MT.def(c).t));for(const c of g.d.shuffle(l).slice(0,2))await g.exhaust(c);await g.add('stain','draw',2)},{b:22}),rise:B('전체 재시작','Full Restart',(g,e)=>g.pow(e,'str',2),{b:18}),end:A('연결 종료','Disconnect',62)}});

/* who it is, in one line. p a person, a an animal, g a person with a rogue AI in the head */
MT.WHO={
egg:['g','회사 안내 인공지능에게 얼굴을 빼앗긴 직원이다.','An office worker. The company’s reception AI took her face.'],
wisp:['a','불붙은 전선을 훔쳐 가는 까마귀다.','A crow that steals burning wire.'],
water:['g','하수구에서 낚시하는 사람이다. 물속의 손들이 그를 움직인다.','He fishes in the sewers. The hands in the water move him.'],
post:['p','그날부터 문 앞을 떠나지 않는 문지기다.','A doorman who has not left his door since that day.'],
shoe:['p','남의 신발을 훔쳐서 파는 사람이다.','Someone who steals other people’s shoes and sells them.'],
scare:['p','하루 종일 움직이지 않고 골목을 감시하는 사람이다.','Someone who watches the alley all day without moving.'],
dog:['a','떠돌이 개들의 대장이다. 이마에 고장 난 카메라가 박혀 있다.','The leader of the stray dogs. A broken camera is stuck in its forehead.'],
wrestler:['p','예전에는 씨름 선수였다. 지금은 건전지를 걸고 싸운다.','He used to be a traditional wrestler. Now he fights for a stake of batteries.'],
jangsanbeom:['g','전화 인공지능이 그리운 사람의 목소리로 너를 부른다.','A phone AI calls you in the voice of someone you miss.'],
imugi:['g','지하철 인공지능이 기관사의 몸을 움직인다. 승객들은 아직 내리지 못했다.','The subway AI moves the driver’s body. The passengers still haven’t gotten off.'],
bride:['p','탈을 쓴 무용수다. 소매 끝에 칼날이 달려 있다.','A masked dancer. Blades hang from the ends of her sleeves.'],
noble:['p','전기를 빌려주고 비싼 이자를 받는 사람이다.','He lends electricity and charges high interest.'],
sackman:['p','고장 난 칩을 모아서 파는 노인이다.','An old man who collects broken chips and sells them.'],
dark:['g','철거 인공지능이 들어간 사람이다. 오래 볼수록 점점 커진다.','A wrecking AI got into him. The longer you look, the bigger he gets.'],
tigerghost:['g','사람의 이름을 불러서 데려간다. 따라간 사람은 아무도 돌아오지 않았다.','He calls people by name and leads them away. No one who followed him has come back.'],
rat:['g','남의 얼굴을 훔쳐서 그 사람인 척한다.','He steals other people’s faces and pretends to be them.'],
exec:['p','낮에는 고기를 자른다. 술을 마시면 사람도 벤다.','By day he cuts meat. When he drinks, he cuts people too.'],
yeongno:['g','은행 인공지능이 부자 아흔아홉 명을 삼켰다. 백 번째 사람을 찾고 있다.','A bank AI has swallowed ninety-nine rich people. It is looking for the hundredth.'],
jeongisu:['p','그날부터 한숨도 자지 않고 라디오로 이야기하는 사람이다.','He has been telling stories over the radio since that day without a moment of sleep.'],
gumiho:['g','온 나라가 사랑하던 가상 가수다. 혼자 있는 것을 견디지 못한다.','A virtual singer the whole country loved. She can’t bear to be alone.'],
soldier:['p','탑을 지키는 병사다. 몸속의 칩에 녹이 슬었다.','A soldier who guards the tower. The chips in his body have rusted.'],
historian:['p','기억을 잃을까 봐 모든 일을 기록하는 사람이다.','Afraid of losing his memory, he writes everything down.'],
lady:['p','탑에 연결된 채로 신호를 기다리는 사람이다.','She is plugged into the tower and waits for the signal.'],
bell:['p','아무 소리도 듣지 못하는 종지기다.','A bell keeper who can’t hear a sound.'],
haetae:['g','온 나라의 메시지를 검사하던 인공지능이 경찰의 몸에 들어갔다.','The AI that used to check every message in the country got into a policeman’s body.'],
painter:['p','빈 탑에서 혼자 그림을 그리는 노인이다.','An old man who paints alone in the empty tower.'],
bulgasari:['a','산에서 내려온 멧돼지다. 쇠를 먹고 산다.','A wild boar that came down from the mountains. It lives on iron.'],
gangcheori:['g','발전소 인공지능과 함께 타 버린 기술자다. 아직도 불을 끄지 못한다.','An engineer who burned up together with the power station’s AI. He still can’t put out the fire.'],
mukwang:['g','모두를 연결하려고 만든 마지막 인공지능이다. 끝났다는 것을 받아들이지 못한다. 상대의 죄책감을 읽고 그 사람의 얼굴로 나타난다.','The last AI, built to connect everyone. It can’t accept that it is over. It reads the guilt of whoever stands before it and appears with that person’s face.']};
MT.WHAT={p:['사람','Person'],a:['짐승','Animal'],g:['인공지능에 감염된 사람','Person infected by a rogue AI']};
/* who you meet: the first fights of an act come from the easy list */
MT.ENC={
1:{k:'불 꺼진 골목',e:'The Unlit Alleys',easyN:3,easy:[['egg'],['shoe'],['wisp','wisp']],hard:[['wisp','wisp','wisp'],['water'],['post'],['scare','wisp'],['egg','wisp'],['shoe','wisp']],elite:[['dog'],['wrestler']],boss:[['jangsanbeom'],['imugi']]},
2:{k:'지하 장터',e:'The Underground Market',easyN:2,easy:[['sackman'],['tigerghost'],['noble','bride']],hard:[['dark'],['rat'],['tigerghost','shoe'],['sackman','wisp','wisp'],['noble','bride','wisp'],['water','scare']],elite:[['exec'],['yeongno']],boss:[['jeongisu'],['gumiho']]},
3:{k:'말 없는 궁',e:'The Wordless Palace',easyN:2,easy:[['soldier','soldier'],['painter'],['lady','soldier']],hard:[['soldier','soldier','soldier'],['historian'],['bell'],['haetae'],['lady','lady'],['painter','soldier']],elite:[['bulgasari'],['gangcheori']],boss:[['mukwang']]}};
/* never the same fight twice in an act; two elites never the same in a row */
MT.pickFight=(run,kind)=>{const d=MT.dice(run,'fight'),T=MT.ENC[run.act];if(kind==='boss')return run.bosses[run.act-1];
  if(kind==='elite'){const last=run.seen.elites[run.seen.elites.length-1];const l=T.elite.filter(x=>x.join()!==last);const p=d.pick(l.length?l:T.elite);run.seen.elites.push(p.join());return p}
  const done=run.seen.fights.filter(x=>x.a===run.act);const easy=done.length<T.easyN;let l=(easy?T.easy:T.hard).filter(x=>!done.some(y=>y.f===x.join()));if(!l.length)l=T.hard;const p=d.pick(l);run.seen.fights.push({a:run.act,f:p.join()});return p};
})(typeof window!=='undefined'?window:globalThis);
