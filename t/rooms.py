import json,sys,subprocess
# rooms.py size room...  : opens a room directly and takes its picture
H="window.MT={SHOT:1,VEXT:'.webm',testHook(){MT.box.meta.taught=1;MT.box.meta.pts=500;MT.S.setStart(%s);for(const i of MT.S.ordB.slice(0,60))MT.S.S.w[i]={b:i%%4,d:MT.S.today-(i%%3?0:-2),n:2,ok:1,s:MT.S.today-3};const run=MT.run=MT.newRun('%s');run.act=%d;run.map=MT.makeMap(run);run.floor=5;run.gold=230;run.hp=41;for(const i of ['cloth','coral','abacus'])if(MT.RELICS[i])MT.gainRelic(run,i,1);MT.addPotion(run,Object.keys(MT.POTIONS)[0]);MT.addPotion(run,Object.keys(MT.POTIONS)[3]);run.deck.push(...['burst','cloud','tightlip','kindwords','overcome'].map((x,i)=>{const c=MT.mkCard(x);c.up=i%%2;return c}));MT.S.seal(run);MT.hud(1);MT.langUp(1);%s}}"
R={
 'spirit':("run.at={s:'spirit'};MT.flow()",[['wait',7600]]),
 'map':("run.at={s:'map'};run.map.seen=1;MT.actCard=0;MT.flow()",[['wait',2200]]),
 'mapink':("run.at={s:'map'};run.map.seen=1;MT.actCard=0;MT.flow()",[['wait', 2200], ['js', "document.querySelector('.penb:not(.s)').click()"], ['wait', 300], ['move', 759.3428974609111, 309.56974630323936, 1], ['down'], ['move', 770, 315, 3], ['move', 778, 325, 3], ['move', 785, 337, 3], ['move', 790, 351, 3], ['move', 793, 364, 3], ['move', 792, 377, 3], ['move', 786, 387, 3], ['move', 775, 397, 3], ['move', 763, 404, 3], ['move', 750, 410, 3], ['move', 738, 412, 3], ['move', 725, 411, 3], ['move', 712, 406, 3], ['move', 700, 398, 3], ['move', 692, 386, 3], ['move', 688, 373, 3], ['move', 688, 359, 3], ['move', 692, 347, 3], ['move', 698, 335, 3], ['move', 705, 326, 3], ['move', 714, 318, 3], ['move', 725, 312, 3], ['move', 739, 308, 3], ['move', 753, 308, 3], ['move', 765, 312, 3], ['move', 774, 320, 3], ['up'], ['move', 720, 520.0, 1], ['down'], ['move', 729, 529, 2], ['move', 738, 530, 2], ['move', 747, 520, 2], ['move', 756, 503, 2], ['move', 765, 486, 2], ['move', 774, 478, 2], ['move', 783, 481, 2], ['move', 792, 490, 2], ['move', 801, 498, 2], ['move', 810, 498, 2], ['move', 819, 487, 2], ['move', 828, 469, 2], ['move', 837, 453, 2], ['move', 846, 446, 2], ['move', 855, 450, 2], ['move', 864, 460, 2], ['move', 873, 467, 2], ['move', 882, 465, 2], ['move', 891, 453, 2], ['move', 900, 435, 2], ['move', 909, 420, 2], ['up'], ['wait', 300], ['js', '[MT.run.map.ink.length,JSON.stringify(MT.run.map.ink).length]'], ['js', "document.querySelector('.penb:not(.s)').click()"], ['wait', 300]]),
 'story':("MT.pages([[4,'글자를 새기던 한 사람이 조각칼을 들었다. 그 사람도 이름이 없었다. 탑에 오르면 말을 되찾을 수 있을 것이다.','One person, who used to carve type, picked up his knife. He had no name either. If he climbs the tower, he can win the words back.']])",[['wait',2600]]),
 'setup':("MT.setup(1)",[['wait',1200],['js',"document.querySelector('.pinm').scrollTop=9999"],['wait',400]]),
 'loot':("run.at={s:'loot',k:'enemy',w:[[20,1],[33,0],[41,2],[57,1],[62,1]],L:MT.rollLoot(run,'elite',{sDone:['f03']})};MT.setScene('bg_act1',1,0).then(()=>MT.flow())",[['wait',1600]]),
 'pick':("MT.setScene('bg_act1',1,0);MT.cardPick(['frozen','infiltrate','slash'].map((x,i)=>{const c=MT.mkCard(x);c.w=MT.S.ordB[i+20];return c}))",[['wait',1800]]),
 'pickr':("MT.setScene('bg_act1',1,0);MT.cardPick(['rest','repeat','slash'].map((x,i)=>{const c=MT.mkCard(x);c.w=MT.S.ordB[i+20];return c}))",[['wait',1800]]),
 'sure':("MT.touch=1;MT.setScene('bg_act1',1,0);MT.sureCard((()=>{const c=MT.mkCard('frozen');c.w=MT.S.ordB[24];return c})(),{k:'산다 (54)',e:'Buy it'})",[['wait',1500]]),
 'shop2':("run.at={s:'shop',d:MT.makeShop(run)};MT.flow()",[['wait',2400],['js',"document.querySelector('.shop').scrollTop=9999"],['wait',400]]),
 'shop':("run.at={s:'shop',d:MT.makeShop(run)};MT.flow()",[['wait',2400]]),
 'hawk':("run.at={s:'shop',d:MT.makeShop(run)};MT.flow()",[['wait',2400],['js',"(()=>{const e=document.createElement('div');e.className='hawk bubb';e.innerHTML=MT.ke(MT.ko('비가 많이 오네요. 들어와서 좀 쉬세요.'),'It’s raining a lot. Come in and rest a little.');document.querySelector('#room').append(e)})()"],['wait',200]]),
 'foe':("MT.setScene('bg_act1',1,0);MT.openFoe('egg')",[['wait',1500]]),
 'foe2':("MT.setScene('bg_act1',1,0);MT.openFoe('gumiho')",[['wait',1300],['js',"document.querySelector('.fo').click()"],['wait',500]]),
 'foe3':("MT.setScene('bg_act1',1,0);MT.openFoe('dog')",[['wait',1500]]),
 'sp2':("run.act=2;run.map=null;run.first=0;run.gf={2:['gloves','knitting','soup']};run.at={s:'spirit'};MT.flow()",[['wait',15000]]),
 'sp3':("run.act=3;run.map=null;run.first=0;run.gf={3:['airtank','net','coral']};run.at={s:'spirit'};MT.flow()",[['wait',15000]]),
 'sp1':("run.first=0;run.gf={1:['ticket','spade','ironaxe']};run.at={s:'spirit'};MT.flow()",[['wait',15000]]),
 'rest3':("for(const i of ['campbed','spade','dumbbell'])MT.gainRelic(run,i,1);run.at={s:'rest'};MT.flow()",[['wait',2600]]),
 'ride':("MT.gainRelic(run,'ticket',1);{let x=run.map.rows[3].find(Boolean).x;run.map.path=[[x,3]];for(let y=2;y>=0;y--){const p=run.map.rows[y].find(n=>n&&n.to.includes(x));x=p.x;run.map.path.unshift([x,y])}}run.map.at=run.map.rows[3][run.map.path[3][0]];run.map.seen=1;MT.actCard=0;run.at={s:'map'};MT.flow()",[['wait',2600]]),
 'rideq':("MT.gainRelic(run,'ticket',1);{let x=run.map.rows[3].find(Boolean).x;run.map.path=[[x,3]];for(let y=2;y>=0;y--){const p=run.map.rows[y].find(n=>n&&n.to.includes(x));x=p.x;run.map.path.unshift([x,y])}}run.map.at=run.map.rows[3][run.map.path[3][0]];run.map.seen=1;MT.actCard=0;run.at={s:'map'};MT.flow()",[['wait',2600],['js',"document.querySelector('.nd.ride').click()"],['wait',700]]),
 'pick4':("MT.setScene('bg_act1',1,0);MT.cardPick(['frozen','infiltrate','slash','miracle'].map((x,i)=>{const c=MT.mkCard(x);c.w=MT.S.ordB[i+20];return c}))",[['wait',1900]]),
 'gotad':("MT.setScene('bg_act1',1,0);MT.gotRelic('bike')",[['wait',1700]]),
 'knit':("MT.setScene('bg_act1',1,0);MT.gotRelic('knitting')",[['wait',1600],['js',"document.querySelector('.shw').click()"],['wait',1700]]),
 'potm':("MT.setScene('bg_act1',1,0);run.potions=['fan','boots','camera'];MT.hud(1);setTimeout(()=>document.querySelector('.pot.has').click(),500)",[['wait',1500]]),
 'rest':("run.at={s:'rest'};MT.flow()",[['wait',2400]]),
 'chest':("run.at={s:'chest',rel:[MT.rollRelic(run)],gold:44};MT.flow()",[['wait',2200]]),
 'event':("run.at={s:'event',id:MT.EVENTS[1].id};MT.flow()",[['until','document.querySelector(\'.ev .li\')',15000],['wait',900]]),
 'omap':("run.map.at={x:run.map.rows[3].find(Boolean).x,y:3};{let x=run.map.at.x;run.map.path=[[x,3]];for(let y=2;y>=0;y--){const p=run.map.rows[y].find(n=>n&&n.to.includes(x));x=p.x;run.map.path.unshift([x,y])}}run.map.at=run.map.rows[3][run.map.at.x];MT.setScene('bg_act1',1,0).then(()=>MT.openMap())",[['wait',1800]]),
 'relic':("MT.setScene('bg_act1',1,0);MT.gotRelic('umbrella' in MT.RELICS?'umbrella':Object.keys(MT.RELICS)[6])",[['wait',1500]]),
 'wall':("run.at={s:'wall'};MT.flow()",[['wait',2400]]),
 'actend':("run.at={s:'actend'};MT.flow()",[['wait',2800]]),
 'win':("run.act=3;run.stats.right=88;run.stats.wrong=14;run.stats.words=21;run.lw=[[20,1],[33,0],[41,2],[57,1],[62,1],[70,2],[81,0],[90,1],[101,1],[120,2],[133,1],[140,0],[150,1],[161,1],[170,2],[181,1],[190,1],[201,0],[210,1],[222,1],[230,2]];run.at={s:'end',win:1};MT.flow()",[['wait',8600]]),
 'lose':("MT.beat=()=>{};run.stats.right=38;run.stats.wrong=14;run.stats.words=9;run.lw=[[20,1],[33,0],[41,2],[57,1],[62,1],[70,2],[81,0],[90,1],[101,1],[120,2],[133,1],[140,0]];run.at={s:'end',win:0};MT.flow()",[['wait',8200]]),
 'title':("const k=MT.run;k.at={s:'map'};MT.box.run=k;MT.run=null;MT.title()",[['wait',2000]]),
 'logdeck':("for(const [w,by,f,ac] of [[0,'dog',7,1]]){run.floor=f;run.act=ac;run.stats.right=30+f;run.stats.wrong=9;run.deck[0].en='f07';MT.logRun(run,{win:w,by})}MT.setScene('bg_act1',1,0);MT.openChron()",[['wait',1200],['js',"document.querySelector('.rl1').click()"],['wait',1400]]),
 'ear':("MT.setScene('bg_act1',1,0);MT.ask(MT.wordSheet({i:5,ty:'l',o:['window','house, home','tomorrow','school'],a:0}))",[['wait',1400]]),
 'note':("MT.setScene('bg_act1',1,0);MT.openCodex('g');setTimeout(()=>{const d=[...document.querySelectorAll('.gi')].slice(46,49);d.forEach(x=>x.open=true);d[0].scrollIntoView()},300)",[['wait',1600]]),
 'codexc2':("MT.setScene('bg_act1',1,0);MT.openCodex('c');setTimeout(()=>{const e=document.querySelector('.lkt');if(e)e.scrollIntoView({block:'center'})},500)",[['wait',1800]]),
 'log':("for(const [w,by,f,ac] of [[0,'dog',7,1],[1,'',45,3],[0,'imugi',30,2],[0,'',3,1]]){run.floor=f;run.act=ac;run.stats.right=30+f;run.stats.wrong=9;MT.logRun(run,{win:w,by})}MT.setScene('bg_act1',1,0);MT.openChron()",[['wait',1400],['js',"document.querySelector('.pinm').scrollTop=9999"],['wait',300]]),
 'chron':("MT.setScene('bg_act1',1,0);MT.openChron()",[['wait',1400]]),
 'codexw':("MT.setScene('bg_act1',1,0);MT.openCodex('w')",[['wait',1400]]),
 'codexg':("MT.setScene('bg_act1',1,0);MT.openCodex('g')",[['wait',1400]]),
 'codexc':("MT.setScene('bg_act1',1,0);MT.openCodex('c')",[['wait',2000]]),
 'codexr':("MT.setScene('bg_act1',1,0);MT.openCodex('r')",[['wait',1400]]),
 'codexm':("MT.setScene('bg_act1',1,0);MT.openCodex('m')",[['wait',1800]]),
 'codexx':("MT.S.S.x={r01:1,r02:1,r03:1};MT.setScene('bg_act1',1,0);MT.openCodex('x')",[['wait',1400]]),
 'settings':("MT.setScene('bg_act1',1,0);MT.openSettings()",[['wait',1200]]),
 'settings2':("MT.setScene('bg_act1',1,0);MT.openSettings()",[['wait',1200],['js',"document.querySelector('.pinm').scrollTop=9999"],['wait',300]]),
 'deck':("MT.setScene('bg_act1',1,0);MT.pileView('내 덱','Your deck',run.deck,1)",[['wait',1600],['js',"document.querySelector('.tg').click()"],['wait',500]]),
 'up':("MT.setScene('bg_act1',1,0);MT.doUp(1)",[['wait',1300]]),
 'mem':("MT.setScene('sc_defeat',0,0);MT.openMem([MT.MEM[1]])",[['wait',6500]]),
 'hero':("MT.run=null;MT.hud(1);MT.box.meta.top=3;MT.S.S.set.f0=0;MT.begin()",[['until','document.querySelector(".hsel")',20000],['wait',2600]]),
 'intro':("MT.run=null;MT.hud(1);MT.intro4()",[['wait',2600]]),
 'meet':("MT.setScene('bg_act1',1,0);MT.ask(MT.meetSheet(5))",[['wait',1400]]),
 'word':("MT.setScene('bg_act1',1,0);MT.ask(MT.wordSheet(MT.S.wordQ(5,0)))",[['wait',1400]]),
 'spell':("MT.setScene('bg_act1',1,0);MT.ask(MT.wordSheet(MT.S.wordQ(5,0,'s')))",[['wait',1400]]),
 'exam':("MT.setScene('bg_act1',1,0);const q=MT.S.examQ(MT.DATA.e[4]);q.mode='ear';MT.ask(MT.quiz(q,{chip:'듣기 시험 · 기초',keys:'1234'}))",[['wait',1400]]),
}
size=sys.argv[1];names=sys.argv[2:] or list(R)
start='0,0,0'
for n in names:
    act=1
    if ':' in n:n,act=n.split(':');act=int(act)
    if n.startswith('ev-'):R[n]=("run.at={s:'event',id:'%s'};MT.flow()"%n[3:],[['until','document.querySelector(\'.ev .li\')',15000],['wait',900]])
    if n.startswith('st-'):k=int(n[3:]);R[n]=("MT.run=null;MT.hud(1);MT.intro4()" if k<5 else "run.at={s:'actend'};MT.flow()",[['wait',3000]]+[['js',"document.querySelector('.stn').click()"],['wait',3400]]*(k-1 if k<5 else 1))
    code,steps=R[n];f=f'r_{size}_{n}' if act==1 else f'r_{size}_{n}{act}'
    U=['until','window.MT&&!MT.wiping&&!MT.cover&&document.readyState==="complete"',30000];W=steps[:1]+[U,['wait',500]]+[y for z in steps[1:] for y in((z,U) if z[0]=='js' else (z,))]
    json.dump([['init',H%(start,'seedR',act,code)],['go']]+W+[U,['shot',f],['js','MT.lastErr||null']],open('/tmp/r_%d.json'%__import__('os').getpid(),'w'),ensure_ascii=False)
    o=subprocess.run(['python3','sh.py',size,'/tmp/r_%d.json'%__import__('os').getpid()],capture_output=True,text=True).stdout
    o='\n'.join(l for l in o.split('\n') if 'ReadPixels' not in l and l.strip())
    print(n,'|',o[:600])
