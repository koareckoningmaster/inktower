/* foes.js: enemies from Korean folklore, and who you meet in each act */
(function(R){
const MT=R.MT=R.MT||{};const E=MT.ENEMIES={};
const foe=(id,k,e,hp,o)=>{E[id]={id,k,e,hp,...o}};
/* a move: k and e are its name, ic its picture, d damage, h hits, b block, run anything else, say is what a whispering enemy says out loud */
const A=(k,e,d,h,o)=>({k,e,ic:h&&h!==1?'multi':'atk',d,h:h||1,...o}),D=(k,e,b,o)=>({k,e,ic:'def',b,...o}),B=(k,e,run,o)=>({k,e,ic:'buff',run,...o}),X=(k,e,run,o)=>({k,e,ic:'bad',run,...o});
const cyc=(...l)=>(g,e)=>l[e.n%l.length];
const noRep=(g,e,w,max)=>{const h=e.hist;const l=w.filter(x=>!(h.length>=(max||2)&&h.slice(-(max||2)).every(y=>y===x[0])));return g.d.weighted(l.length?l:w)};
const me=g=>g.P,junk=(id,n,where)=>g=>g.add(id,where||'disc',n);

/* ===================== Act 1: 잠긴 골목 ===================== */
foe('egg','달걀귀신','Egg Ghost',[56,61],{art:'en_egg',ai:(g,e)=>noRep(g,e,[['bump',4],['blank',3],['shell',2]],1),
 onHurt:async(g,e)=>{if(!e.mem.c&&e.hp<=e.maxHp/2){e.mem.c=1;e.block=0;await g.pow(e,'cracked',1);await g.pow(e,'str',3);await g.pow(e,'vuln',2)}},
 moves:{bump:A('들이받기','Headbutt',13),blank:A('텅 빈 얼굴','Blank Face',9,1,{ic:'atkbad',run:g=>g.pow(me(g),'frail',2)}),shell:D('껍데기','Shell',8,{run:(g,e)=>g.pow(e,'str',1),ic:'defbuff'})}});
foe('wisp','도깨비불','Goblin Fire',[22,26],{art:'en_wisp',ai:(g,e)=>noRep(g,e,[['flick',5],['dazzle',2]],2),onDeath:async(g,e)=>{for(const x of g.alive())await g.pow(x,'str',1)},
 moves:{flick:A('튀는 불꽃','Spark',8),dazzle:X('눈부심','Dazzle',g=>g.pow(me(g),'weak',1))}});
foe('water','물귀신','Water Ghost',[66,72],{art:'en_water',ai:cyc('grab','pull','drown'),moves:{grab:A('발목 잡기','Grab the Ankle',11,1,{ic:'atkbad',run:g=>g.pow(me(g),'grab',1)}),pull:A('끌어당기기','Pull Under',8,2),drown:A('물속으로','Into the Water',21)}});
foe('post','장승','Guardian Post',[52,57],{art:'en_post',pw:{stay:1},init:(g,e)=>{e.block=10},ai:(g,e)=>e.n<1?'stand':e.n%3===1?'fall':e.n%3===2?'stand':'roar',moves:{stand:D('버티기','Stand Firm',7),fall:A('쓰러지기','Topple',21),roar:X('부릅뜬 눈','Glare',async g=>{await g.pow(me(g),'vuln',2)},{b:5})}});
foe('shoe','야광귀','Shoe Thief Ghost',[48,54],{art:'en_shoe',ai:(g,e)=>e.n>=3?'run':'steal',onDeath:async(g,e)=>{const n=(e.mem.g||0)+12;g.run.gold+=n;await g.fx('gold',{n})},
 moves:{steal:A('신발 훔치기','Steal Shoes',11,1,{ic:'atkbad',run:async(g,e)=>{const n=Math.min(g.run.gold,12);g.run.gold-=n;e.mem.g=(e.mem.g||0)+n;await g.fx('gold',{n:-n})}}),run:{k:'도망가기',e:'Run Away',ic:'run',run:(g,e)=>g.flee(e)}}});
foe('scare','허수아비','Scarecrow',[56,62],{art:'en_scare',ai:cyc('nails','stuff','swing'),moves:{nails:A('녹슨 못','Rusty Nails',6,2),stuff:D('못 세우기','Raise the Nails',8,{ic:'defbuff',run:(g,e)=>g.pow(e,'thorns',3)}),swing:A('팔 휘두르기','Arm Swing',16,1,{run:(g,e)=>{if(e.pw.thorns)g.setPow(e,'thorns',0)}})}});
foe('dog','삼목구','Three-Eyed Dog',[130,137],{art:'el_dog',elite:1,pw:{eyes:1},onPlay:async(g,e)=>{if(g.t.played>4)await g.pow(e,'str',1)},ai:cyc('howl','bite','pounce'),
 moves:{howl:X('울부짖기','Howl',async g=>{await g.pow(me(g),'vuln',2)}),bite:A('물어뜯기','Bite',6,3),pounce:A('덮치기','Pounce',23)}});
foe('wrestler','씨름 도깨비','Goblin Wrestler',[136,143],{art:'el_wrestler',elite:1,pw:{sash:38},onTurnEnd:async(g,e)=>{if((e.turnDmg||0)>38&&!e.mem.f){e.mem.f=2;await g.pow(e,'stun',1)}else if(e.mem.f)e.mem.f--},ai:cyc('grip','trip','charge','throw'),
 moves:{grip:A('샅바 잡기','Grab the Sash',16,1,{b:8,ic:'atkdef'}),trip:A('다리 걸기','Leg Trip',11,2),charge:B('기합','Battle Cry',(g,e)=>g.pow(e,'str',3)),throw:A('뒤집기','Big Throw',36)}});
foe('jangsanbeom','장산범','Jangsan Tiger',[280,280],{art:'boss_jangsanbeom',boss:1,gates:[.66,.33],pw:{whisper:1},ai:(g,e)=>e.n%4===0?'call':e.n%4===1?'claw':e.n%4===2?'fur':'pounce',
 moves:{call:X('목소리 흉내','Copied Voice',async g=>{await g.add('charm','draw',2);await g.pow(me(g),'weak',2)},{say:['내 목소리에 홀려라.','Fall under the spell of my voice.']}),claw:A('할퀴기','Claw',12,2,{say:['여러 번 할퀴어 주마.','I’ll scratch you again and again.']}),fur:D('흰 털','White Fur',14,{ic:'defbuff',run:(g,e)=>g.pow(e,'str',2),say:['몸을 지키면서 힘을 모으겠다.','I’ll guard myself while I gather strength.']}),pounce:A('덮치기','Pounce',32,1,{say:['한 번에 끝내 주마.','I’ll finish you in one go.']})}});
foe('imugi','이무기','Imugi',[280,280],{art:'boss_imugi',boss:1,gates:[.66,.33],ai:cyc('coil','bite','gather','tail'),onGate:async(g,e)=>{if(e.gi===2){for(const k of ['ink','weak','vuln'])if(e.pw[k])g.setPow(e,k,0);await g.pow(e,'str',2)}},
 moves:{coil:A('휘감기','Coil',14,1,{b:10,ic:'atkdef'}),bite:A('독니','Fangs',26,1),gather:B('승천 준비','Preparing to Rise',async(g,e)=>{await g.pow(e,'str',2)},{b:8}),tail:A('꼬리 치기','Tail Lash',6,4)}});

/* ===================== Act 2: 끊어진 장터 ===================== */
foe('bride','각시탈','Bride Mask',[74,80],{art:'en_bride',ai:(g,e)=>noRep(g,e,[['sleeve',4],['shy',3],['cheer',g.alive().length>1?4:0]],1),
 moves:{sleeve:A('소매 춤','Sleeve Dance',10,2),shy:X('수줍은 눈길','Shy Glance',g=>g.pow(me(g),'frail',2),{b:8}),cheer:B('흥 돋우기','Lift the Mood',async(g,e)=>{for(const x of g.alive())if(x!==e)g.healE(x,10);e.block+=10;await g.fx('eblock',{e,n:10})})}});
foe('noble','양반탈','Nobleman Mask',[80,86],{art:'en_noble',ai:(g,e)=>noRep(g,e,[['fan',4],['order',g.alive().length>1?4:1],['cough',2]],1),
 moves:{fan:A('부채질','Fan Strike',19),order:B('호통','Bark Orders',async(g,e)=>{const o=g.alive().filter(x=>x!==e);for(const x of o.length?o:[e])await g.pow(x,'str',2)}),cough:X('헛기침','Fake Cough',g=>g.pow(me(g),'weak',2),{b:10})}});
foe('sackman','망태 할아범','Old Man with the Sack',[128,136],{art:'en_sack',ai:cyc('snatch','pipe','swing'),onHurt:async(g,e,n)=>{if(e.mem.s&&e.mem.s.length){e.mem.d=(e.mem.d||0)+n;if(e.mem.d>=20)await back(g,e)}},onDeath:(g,e)=>back(g,e),
 moves:{snatch:X('망태기에 넣기','Into the Sack',async(g,e)=>{if(!g.draw.length&&g.disc.length){g.draw=g.d.shuffle(g.disc);g.disc=[]}const c=g.draw.pop();if(c){(e.mem.s=e.mem.s||[]).push(c);e.mem.d=0;e.pw.sack=e.mem.s.length;await g.fx('stolen',{e,c})}},{b:8}),pipe:A('긴 담뱃대','Long Pipe',26),swing:A('망태기 휘두르기','Sack Swing',13,2)}});
async function back(g,e){const l=e.mem.s||[];if(!l.length)return;e.mem.s=[];e.mem.d=0;delete e.pw.sack;for(const c of l){if(g.hand.length<10)g.hand.push(c);else g.disc.push(c)}await g.fx('toHand',{cards:l})}
foe('dark','어둑시니','Eoduksini',[122,128],{art:'en_dark',pw:{looming:1},onPlay:async(g,e,a)=>{if(a.t===e&&MT.def(a.c).t==='A')await g.pow(e,'str',1)},ai:(g,e)=>noRep(g,e,[['loom',4],['swallow',3],['dusk',2]],1),
 moves:{loom:A('내려다보기','Loom Over',21),swallow:A('삼키기','Swallow',29),dusk:X('어둠','Darkness',async g=>{await g.pow(me(g),'vuln',1);await g.pow(me(g),'frail',1)},{b:10})}});
foe('tigerghost','창귀','Tiger’s Ghost',[104,110],{art:'en_tigerghost',pw:{whisper:1},ai:(g,e)=>noRep(g,e,[['call',e.n?2:9],['claw',4],['pull',3]],1),
 moves:{call:X('이름 부르기','Call Your Name',g=>g.add('charm','draw',2),{b:6,say:['내 목소리에 홀려라.','Fall under the spell of my voice.']}),claw:A('찢긴 손톱','Torn Claws',23,1,{say:['한 번에 끝내 주마.','I’ll finish you in one go.']}),pull:A('끌고 가기','Drag Away',10,2,{say:['두 번 때려 주마.','I’ll hit you twice.']})}});
foe('rat','손톱 먹은 쥐','Nail-Eating Rat',[122,130],{art:'en_rat',pw:{copycat:1},ai:(g,e)=>e.n%2===0?'mimic':noRep(g,e,[['gnaw',3],['hide',2]],1),
 moves:{mimic:A('흉내 내기','Mimic',(g,e)=>e.mem.cp||20,1,{setup:(g,e)=>{e.mem.cp=Math.max(20,Math.min(34,g.lastHit||20))}}),gnaw:A('갉아먹기','Gnaw',10,3),hide:D('쥐구멍','Rat Hole',14,{ic:'defbuff',run:(g,e)=>g.pow(e,'str',2)})}});
foe('exec','망나니','Executioner',[222,232],{art:'el_exec',elite:1,ai:cyc('dance','spray','slash','cut'),moves:{dance:B('칼춤','Sword Dance',(g,e)=>g.pow(e,'str',2),{b:12}),spray:X('술 뿜기','Spit Wine',async g=>{await g.pow(me(g),'vuln',1);await g.add('burn','disc',1)}),slash:A('휘두르기','Slash',15,2),cut:A('단칼','One Clean Cut',46)}});
foe('yeongno','영노','Eater of Nobles',[236,246],{art:'el_yeongno',elite:1,pw:{count:95},ai:(g,e)=>['snap','bibi','devour'][e.n%3],onRoundEnd:async(g,e)=>{if(e.pw.count<100){e.pw.count++;if(e.pw.count===100){await g.pow(e,'str',6);await g.fx('say',{e,k:'백 명!',e2:'One hundred!'})}else g.fx('pow',{x:e,k:'count',n:1,quiet:1})}},
 moves:{snap:A('물어뜯기','Snap',27),bibi:X('비비 소리','“Bi, bi”',async g=>{await g.pow(me(g),'weak',2);await g.pow(me(g),'frail',2)},{b:12}),devour:A('삼키기','Devour',15,2,{run:(g,e)=>g.healE(e,8)})}});
foe('jeongisu','전기수','Storyteller',[430,430],{art:'boss_jeongisu',boss:1,gates:[.66,.33],pw:{story:1},ai:cyc('open','rise','crisis','climax'),init:(g,e)=>{e.mem.r=0},
 moves:{open:X('발단','The Beginning',async g=>{await g.pow(me(g),'weak',2);await g.pow(me(g),'frail',2)},{b:14}),rise:A('전개','Rising Action',19,2),crisis:B('위기','The Crisis',(g,e)=>g.pow(e,'str',3),{b:18}),
  climax:A('절정','The Climax',(g,e)=>g.tot.right-(e.mem.r||0)>=3?30:60,1,{run:(g,e)=>{e.mem.r=g.tot.right}})}});
foe('gumiho','구미호','Nine-Tailed Fox',[425,425],{art:'boss_gumiho',boss:1,gates:[.66,.33],pw:{tails:9},ai:cyc('lash','charm','fire','lash','drain'),onHurt:async(g,e)=>{const n=Math.max(1,Math.ceil(e.hp/e.maxHp*9));if(n<e.pw.tails)g.setPow(e,'tails',n)},
 moves:{lash:A('꼬리 채찍','Tail Whip',5,(g,e)=>Math.max(2,Math.ceil((e.pw.tails||1)/2)+1)),charm:X('유혹','Temptation',async g=>{await g.add('charm','draw',2);await g.pow(me(g),'vuln',2)},{b:12}),fire:A('여우불','Foxfire',26,1,{ic:'atkbad',run:g=>g.add('burn','disc',1)}),drain:A('간 빼먹기','Steal the Liver',24,1,{ic:'atkbuff',run:(g,e)=>g.healE(e,12)})}});

/* ===================== Act 3: 말 없는 궁 ===================== */
foe('soldier','먹물 병사','Ink Soldier',[74,80],{art:'en_soldier',onDeath:g=>g.over?0:g.add('stain','disc',1),ai:(g,e)=>noRep(g,e,[['spear',5],['wall',2],['rush',3]],1),moves:{spear:A('창 찌르기','Spear Thrust',19),wall:D('방패 벽','Shield Wall',9,{run:async g=>{for(const x of g.alive()){x.block+=5}}}),rush:A('돌격','Charge',9,2)}});
foe('historian','사관','Court Historian',[186,194],{art:'en_historian',pw:{record:0.0001},init:(g,e)=>{e.mem.t={A:0,S:0,P:0};e.pw.record=0.0001},onPlay:(g,e,a)=>{const t=MT.def(a.c).t;if(e.mem.t[t]!=null)e.mem.t[t]++;e.pw.record=Math.max(...Object.values(e.mem.t))||0.0001},ai:cyc('stab','write','verdict'),
 moves:{stab:A('붓끝','Brush Tip',35),write:B('받아쓰기','Take It Down',(g,e)=>g.pow(e,'str',1),{b:16}),verdict:A('기록 공개','Read the Record',(g,e)=>Math.min(54,14+4*Math.round(e.pw.record||0)),1,{run:(g,e)=>{e.mem.t={A:0,S:0,P:0};e.pw.record=0.0001}})}});
foe('lady','그림자 궁녀','Shadow Court Lady',[118,126],{art:'en_lady',ai:(g,e)=>noRep(g,e,[['needle',4],['dark',3],['mend',g.alive().length>1?3:0]],1),moves:{needle:A('바늘','Needles',10,3),dark:X('검은 등불','Black Lantern',async g=>{await g.pow(me(g),'fog',2);await g.pow(me(g),'weak',2)},{b:12}),mend:B('바느질','Mending',async(g,e)=>{for(const x of g.alive())g.healE(x,14)})}});
foe('bell','종지기','Bell Keeper',[206,216],{art:'en_bell',pw:{toll:3},ai:(g,e)=>e.pw.toll<=1?'toll':noRep(g,e,[['swing',3],['stand',2]],1),onRoundEnd:async(g,e)=>{},moves:{swing:A('통나무','Swinging Log',30,1,{run:(g,e)=>{e.pw.toll--}}),stand:D('버티기','Brace',18,{run:(g,e)=>{e.pw.toll--}}),toll:A('종 치기','Ring the Bell',54,1,{run:(g,e)=>{e.pw.toll=3}})}});
foe('haetae','해태','Haetae',[190,198],{art:'en_haetae',pw:{judge:1},onRight:(g,e)=>{if(!e.half){e.half=1;g.fx('say',{e,k:'옳다.',e2:'Right.'});g.fx('refresh',{})}},ai:cyc('roar','judge','charge'),moves:{roar:X('포효','Roar',g=>g.pow(me(g),'vuln',2),{b:14}),judge:A('심판','Judgment',52),charge:A('돌진','Charge',20,2)}});
foe('painter','묵객','Wandering Painter',[170,178],{art:'en_painter',ai:cyc('stroke','flock','sign'),moves:{stroke:A('붓질','Brush Strokes',13,2,{ic:'atkbad',run:g=>g.add('stain','draw',2)}),flock:B('새 그리기','Paint Birds',(g,e)=>g.pow(e,'str',2),{b:15}),sign:A('낙관 찍기','Press the Seal',36)}});
foe('bulgasari','불가사리','Iron Eater',[330,342],{art:'el_bulgasari',elite:1,ai:cyc('eat','chew','ram'),moves:{eat:B('쇠 먹기','Eat Iron',async(g,e)=>{const l=g.disc.concat(g.draw).filter(c=>MT.def(c).t==='A');if(l.length)await g.exhaust(g.d.pick(l));await g.pow(e,'str',2)},{b:16}),chew:A('씹기','Chew',15,3),ram:A('들이받기','Ram',48)}});
foe('gangcheori','강철이','Scorched Dragon',[322,334],{art:'el_gangcheori',elite:1,ai:cyc('breath','drought','tail'),moves:{breath:A('불 뿜기','Fire Breath',37,1,{ic:'atkbad',run:g=>g.add('burn','disc',2)}),drought:X('가뭄','Drought',async g=>{g.next.en-=1;await g.pow(me(g),'weak',2)},{b:18}),tail:A('꼬리 치기','Tail Lash',16,3)}});
foe('mukwang','묵왕','King of Silence',[660,660],{art:'boss_mukwang',boss:1,final:1,gates:[.66,.33],ai:(g,e)=>{const p=e.gi||0;const m=e.mem.k=(e.mem.k==null?-1:e.mem.k)+1;return p===0?['decree','strike','hands'][m%3]:p===1?['six','steal','strike','six'][m%4]:['rise','end','six'][m%3]},onGate:async(g,e)=>{e.mem.k=-1;for(const k of ['weak','vuln'])if(e.pw[k])g.setPow(e,k,0);if(e.gi===2)await g.pow(e,'str',2)},
 moves:{decree:X('침묵 명령','Decree of Silence',async g=>{await g.pow(me(g),'fog',3);await g.pow(me(g),'frail',2)},{b:20}),strike:A('먹물 손','Ink Hand',40),hands:A('두 손','Two Hands',20,2),six:A('여섯 손','Six Hands',9,6),steal:X('말 빼앗기','Steal Words',async g=>{const l=g.draw.concat(g.disc).filter(c=>!'XC'.includes(MT.def(c).t));for(const c of g.d.shuffle(l).slice(0,2))await g.exhaust(c);await g.add('stain','draw',2)},{b:22}),rise:B('먹물이 차오른다','The Ink Rises',(g,e)=>g.pow(e,'str',2),{b:18}),end:A('마지막 침묵','The Last Silence',62)}});

/* who you meet: the first fights of an act come from the easy list */
MT.ENC={
1:{k:'잠긴 골목',e:'The Drowned Alleys',easyN:3,easy:[['egg'],['shoe'],['wisp','wisp']],hard:[['wisp','wisp','wisp'],['water'],['post'],['scare','wisp'],['egg','wisp'],['shoe','wisp']],elite:[['dog'],['wrestler']],boss:[['jangsanbeom'],['imugi']]},
2:{k:'끊어진 장터',e:'The Severed Market',easyN:2,easy:[['sackman'],['tigerghost'],['noble','bride']],hard:[['dark'],['rat'],['tigerghost','shoe'],['sackman','wisp','wisp'],['noble','bride','wisp'],['water','scare']],elite:[['exec'],['yeongno']],boss:[['jeongisu'],['gumiho']]},
3:{k:'말 없는 궁',e:'The Wordless Palace',easyN:2,easy:[['soldier','soldier'],['painter'],['lady','soldier']],hard:[['soldier','soldier','soldier'],['historian'],['bell'],['haetae'],['lady','lady'],['painter','soldier']],elite:[['bulgasari'],['gangcheori']],boss:[['mukwang']]}};
/* never the same fight twice in an act; two elites never the same in a row */
MT.pickFight=(run,kind)=>{const d=MT.dice(run,'fight'),T=MT.ENC[run.act];if(kind==='boss')return run.bosses[run.act-1];
  if(kind==='elite'){const last=run.seen.elites[run.seen.elites.length-1];const l=T.elite.filter(x=>x.join()!==last);const p=d.pick(l.length?l:T.elite);run.seen.elites.push(p.join());return p}
  const done=run.seen.fights.filter(x=>x.a===run.act);const easy=done.length<T.easyN;let l=(easy?T.easy:T.hard).filter(x=>!done.some(y=>y.f===x.join()));if(!l.length)l=T.hard;const p=d.pick(l);run.seen.fights.push({a:run.act,f:p.join()});return p};
})(typeof window!=='undefined'?window:globalThis);
