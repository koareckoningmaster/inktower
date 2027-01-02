# fullfilm.py size name [seconds] [plain]: films the whole last fight in one piece, in exact game time, with the song running along. fullmix.py puts the sound to it.
# The fight is real, only shorter: a robot plays the cards, and the health of the boss is set forward in three places.
# plain: nothing is asked and nothing has to be read or heard, for people who only want to see the fight. The health of the hero falls through all its stages there
import asyncio,sys,json,os,shutil,time,subprocess
from playwright.async_api import async_playwright
SZ={'pc':(1280,720,1),'hd':(1600,900,1),'phone':(390,844,2)}
size,name=sys.argv[1:3];LIM=float(sys.argv[3]) if len(sys.argv)>3 else 1e9;PLAIN='plain' in sys.argv;FPS=30;O=f'/home/claude/mov/{name}/'
DECK="['slash','guard','burst','slash','grind','slash','guard','carve','sever','grow']"
INIT="window.MT={SHOT:1,testHook(){MT.box.meta.taught=1;MT.S.setStart(46,8,4);const run=MT.run=MT.newRun('seedA');run.act=3;run.map=MT.makeMap(run);run.floor=15;run.gold=143;for(const i of ['cloth','coral','abacus'])if(MT.RELICS[i])MT.gainRelic(run,i,1);run.deck="+DECK+".filter(i=>MT.CARDS[i]).map(i=>MT.mkCard(i));MT.S.seal(run);MT.hud(1);MT.langUp(1);window.B=new MT.Battle(run,['mukwang'],'boss');B.start()}}"
# everything that makes a sound is written down with its time instead of being played
HOOK="""VD=>{const A=MT.A;A.unlock();A.vol.voice=1;A.vol.sfx=.75;A.vol.music=.5;const log=(...x)=>VC.log.push([VC.t,...x]);window.SG=null;const GX={port:{postMessage:o=>log('gx',o)}};log('tables',{WET:A.WET,TONE:[...A.TONE],AL:A.AL,pace:A.pace||1});
 A.fx=(n,o)=>{log('fx',n,{v:o&&o.v,r:o&&o.r,p:o&&o.p,d:o&&o.d,j:o&&o.j,w:o&&o.w});const i=VC.log.length-1;return {stop(){log('cut',i)}}};
 A.clip=k=>{const i=A.idx[k];return Promise.resolve(i?{k,dur:VD[k]||i[2]/5000}:null)};A.slow=(b,f)=>({...b,dur:b.dur*f,r:1/f});
 A.play1=(b,tok)=>new Promise(ok=>{if(!b||tok!==A.tok)return ok(false);log('voice',b.k,b.r||1);const i=VC.log.length-1,s={};const id=setTimeout(()=>{if(A.now===s)A.now=null;ok(true)},b.dur*1000);s.stop=()=>{clearTimeout(id);log('cut',i)};A.now=s});
 A.duck=on=>log('duck',+on||0);A.far=on=>log('far',on?1:0);A.soft=(v,s)=>log('soft',v,s||.9);
 A.jump=(n,t)=>{log('jump',n,t);SG={t:VC.t,s:t};return Promise.resolve(true)};A.brk=(o,w)=>{log('brk',o,w||0);return true};Object.defineProperty(A,'gx',{get:()=>GX,set(){}});
 A.music=(g,f)=>{log('music',g,f)};A.amb=g=>log('amb',g);A.beat=()=>null;A.songs=()=>0;
 const C=MT.quiz;MT.quiz=(q,o)=>{window.LQ=q;return C(q,o)};
 setInterval(()=>{MT.words.T=SG?(VC.t-SG.t)/1000+SG.s:null},10)}"""
RUN="""()=>{const W=ms=>new Promise(r=>setTimeout(r,ms)),un=async f=>{while(!f())await W(30)},T=t=>un(()=>MT.words.T>=t),note=n=>VC.log.push([VC.t,'note',n]);SG={t:VC.t,s:0};VC.log.push([VC.t,'jump','machine',0]);
 MT.S.mark=f=>{for(const c of f.hand)c.ask=0};
 (async()=>{const run=MT.run;run.hp=run.maxHp;const B=window.B=new MT.Battle(run,['mukwang'],'boss');B.nextQ=()=>{};B.start();await un(()=>B.g&&B.g.ready&&B.g.turn===1);
  const g=B.g,e=g.E[0],v=()=>[...B.vs.values()][0];g.wLeft=0;for(const c of g.hand)c.ask=0;B.sync();
  const play=async t=>{const c=g.hand.find(c=>MT.def(c).t===t&&g.can(c)==='ok'&&B.cv.has(c));if(!c)return note('no '+t);await B.go(B.cv.get(c),t==='A'?e:undefined);await un(()=>!g.busy)};
  const blow=async(n,h)=>{for(let i=0;i<(h||1);i++){const c=MT.mkCard('slash');if(!i)B.cur={c,t:e,acted:0,n:0};e.hp=Math.max(0,e.hp-n);await B.on_hit({t:e,n,b:0,o:{atk:1,c,i,h:h||1}})}B.back()};
  /* the choir sings, he fights */
  await T(5.5);await play('A');await T(8.7);await play('S');await T(10.7);await play('A');await T(12.75);run.hp=Math.min(run.hp,61);B.end();await un(()=>g.turn===2&&g.ready);
  /* the whole game fails, twice */
  await T(24.5);e.hp=442;B.sync();await un(()=>B.said&&B.said[0]&&MT.words.own);note('line 1');await un(()=>!MT.words.own);await W(1200);
  /* a gate */
  note('gate');e.block=0;e.hp=440;B.sync();window.LQ=null;const ga=play('A');await un(()=>LQ&&document.querySelector('#ask .op'));let q=0;await un(()=>{if(MT.A.now)q=1;return q});let s=VC.t;await un(()=>{if(MT.A.now)s=VC.t;return VC.t-s>900});
  {const i=LQ.o.findIndex(x=>x.ok);document.querySelectorAll('#ask .op')[i].click()}await W(1700);const nx=document.querySelector('#ask [data-nx]');if(nx)nx.click();await ga;
  await un(()=>B.said[1]&&MT.words.own);note('line 2');await un(()=>!MT.words.own);await W(700);
  e.gi=2;B.sync();await blow(74,3);await W(700);note('line 3');MT.LAST.tell(B,2,{wait:3000});await W(140);v().unit.mirror(4200);await W(4500);
  /* and now he is almost dead */
  await B.lastP;note('film');await blow(58);await B.fx('toDiscard',{c:MT.mkCard('slash')});note('last form');await W(3100);
  let M=e.def.moves.end;e.int={...M,id:'end'};B.sync();await W(800);await B.on_enemyAct({e,m:e.int});run.hp=Math.max(1,run.hp-34);await B.on_hitMe({e,n:34,b:0,o:{i:0,h:1}});await W(1500);await blow(21,3);await W(1000);
  M=e.def.moves.six;e.int={...M,id:'six'};v().acted=0;v().ik=null;B.sync();await W(600);await B.on_enemyAct({e,m:e.int});for(let i=0;i<3;i++){run.hp-=3;await B.on_hitMe({e,n:3,b:5,o:{i,h:3}})}await W(1500);await blow(38,2);await W(1200);e.hp=Math.min(e.hp,24);B.sync();
  note('last blow');const c=MT.mkCard('slash');B.cur={c,t:e,acted:0,n:0};e.hp=0;await B.on_hit({t:e,n:41,b:0,o:{atk:1,c,i:0,h:1}});B.back();g.over='win';await B.on_die({t:e});note('over');await B.on_win();await W(500);window.FIN=1})().catch(e=>{console.error('film '+(e.stack||e));window.FIN=1})}"""
# the same fight without any question. Health of the hero: 70, 58, 44 (two thirds), 27 (two fifths), 18 (below twenty), 9 (ten or less)
BARE="""()=>{const W=ms=>new Promise(r=>setTimeout(r,ms)),un=async f=>{while(!f())await W(30)},T=t=>un(()=>MT.words.T>=t),note=n=>VC.log.push([VC.t,'note',n]);SG={t:VC.t,s:0};VC.log.push([VC.t,'jump','machine',0]);
 MT.S.mark=f=>{for(const c of f.hand)c.ask=0};MT.Battle.prototype.exam=async()=>({ok:1});
 (async()=>{const run=MT.run;run.hp=run.maxHp;const B=window.B=new MT.Battle(run,['mukwang'],'boss');B.nextQ=()=>{};B.start();await un(()=>B.g&&B.g.ready&&B.g.turn===1);
  const g=B.g,e=g.E[0],v=()=>[...B.vs.values()][0];g.wLeft=0;g.sLeft=0;for(const c of g.hand)c.ask=0;B.sync();
  const play=async t=>{const c=g.hand.find(c=>MT.def(c).t===t&&g.can(c)==='ok'&&B.cv.has(c));if(!c)return note('no '+t);await B.go(B.cv.get(c),t==='A'?e:undefined);await un(()=>!g.busy)};
  const blow=async(n,h)=>{for(let i=0;i<(h||1);i++){const c=MT.mkCard('slash');if(!i)B.cur={c,t:e,acted:0,n:0};e.hp=Math.max(1,e.hp-n);await B.on_hit({t:e,n,b:0,o:{atk:1,c,i,h:h||1}})}B.back()};
  /* he strikes: the health of the hero goes down to hp */
  const struck=async(id,hp,h)=>{const M=e.def.moves[id];e.int={...M,id};v().acted=0;v().ik=null;B.sync();await W(520);await B.on_enemyAct({e,m:e.int});h=h||1;const all=run.hp-hp;for(let i=0;i<h;i++){const n=i<h-1?Math.round(all/h):run.hp-hp;run.hp-=n;await B.on_hitMe({e,n,b:0,o:{i,h}})}};
  const said=async(i,after)=>{await un(()=>B.said&&B.said[i]&&MT.words.own);note('line '+(i+1));if(after)await after();await un(()=>!MT.words.own)};
  await T(5.2);await play('A');await T(8.2);await play('S');await T(10.2);await play('A');await T(12.4);B.end();await un(()=>g.turn===2&&g.ready);run.hp=Math.min(run.hp,58);B.sync();
  /* the whole game fails, twice */
  await T(24.4);e.gi=1;e.hp=430;B.sync();await said(0);await W(500);note('fight');
  await struck('strike',44);await W(700);await play('A');await W(500);await blow(36,2);await W(500);
  note('two fifths');await struck('six',27,6);await W(1900);MT.LAST.tell(B,1,{wait:3000});await said(1,async()=>{v().unit.mirror(4300)});await W(200);
  await play('A');await W(300);await blow(30,3);await W(400);note('below twenty');await struck('strike',18);await W(500);
  MT.LAST.tell(B,2,{wait:3000});await said(2,async()=>{v().unit.mirror(4200)});
  /* and now he is almost dead */
  e.gi=2;e.hp=Math.min(e.hp,205);B.sync();await B.lastP;note('film');await blow(58);await B.fx('toDiscard',{c:MT.mkCard('slash')});note('last form');await said(3);await W(300);
  note('ten');await struck('end',9);await W(1100);await blow(21,3);await W(900);
  MT.LAST.tell(B,4,{wait:4000});await said(4);await W(200);await struck('six',4,3);await W(700);e.hp=Math.max(e.hp,64);B.sync();note('below eleven');await blow(20,2);await said(5);await W(250);
  note('last blow');const c=MT.mkCard('slash');B.cur={c,t:e,acted:0,n:0};e.hp=0;await B.on_hit({t:e,n:41,b:0,o:{atk:1,c,i:0,h:1}});B.back();g.over='win';await B.on_die({t:e});note('over');await W(1500);window.FIN=1})().catch(e=>{console.error('film '+(e.stack||e));window.FIN=1})}"""
async def main():
    shutil.rmtree(O,ignore_errors=True);os.makedirs(O);w,h,d=SZ[size]
    A=json.load(open('/home/claude/g/app/data/aud.json'));VD={}
    for p in A:
        B=None
        for k,s,l in A[p]:
            if k.startswith('st_'):
                B=B or open(f'/home/claude/g/app/audio/{p}.mp3','rb').read();open('/tmp/vd.mp3','wb').write(B[s:s+l]);VD[k]=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','/tmp/vd.mp3'],capture_output=True,text=True).stdout)
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required'])
        pg=await (await b.new_context(viewport={'width':w,'height':h},device_scale_factor=d)).new_page();er=[];pg.on('pageerror',lambda e:er.append(str(e)[:400]));pg.on('console',lambda m:er.append(m.text[:300]) if m.type=='error' and '404' not in m.text else None)
        await pg.add_init_script(path='/home/claude/g/t/vclock.js');await pg.add_init_script(INIT);await pg.goto('http://127.0.0.1:8123/');await pg.wait_for_function('window.B&&B.g&&B.g.ready&&B.g.turn===1',timeout=90000)
        await pg.evaluate("()=>{const v=[...B.vs.values()][0];v.unit.prep('atk','atk2','cast','die');MT.S.seal&&0}");await pg.wait_for_timeout(6000)
        await pg.evaluate("()=>{B.stopAll();document.querySelector('#ask').innerHTML='';document.querySelector('#modal').innerHTML=''}");await pg.wait_for_timeout(600)
        await pg.evaluate(HOOK,VD);await pg.evaluate('VC.start()');await pg.evaluate('VC.step(40)');await pg.evaluate(BARE if PLAIN else RUN)
        i=0;t0=time.time();end=None
        while i<FPS*170:
            await pg.evaluate(f'VC.step({1000/FPS})');i+=1;await pg.screenshot(path=O+f'{i:05d}.jpg',type='jpeg',quality=91)
            # the pictures of the last form are loaded while time stands still
            if i%3==0:
                if await pg.evaluate("!!(window.B&&B.lastP&&B.lastOk!==1)"):
                    for _ in range(120):
                        if await pg.evaluate("B.lastOk===1"):break
                        await pg.wait_for_timeout(100);await pg.evaluate('VC.step(.001)')
                if end is None and await pg.evaluate('!!window.FIN'):end=i+FPS//3
            if i%300==0:json.dump({'fps':FPS,'t0':40,'log':await pg.evaluate('VC.log'),'errs':er},open(O+'log.json','w'),ensure_ascii=False);print(i,round(time.time()-t0),er[:2],flush=True)
            if end and i>=end or time.time()-t0>LIM:break
        L=await pg.evaluate('VC.log');json.dump({'fps':FPS,'t0':40,'log':L,'errs':er},open(O+'log.json','w'),ensure_ascii=False);print(name,i,'pictures',round(i/FPS,1),'s film,',round(time.time()-t0),'s, done',bool(end),'errors',er[:4]);print([[round(x[0]/1000,2),x[2]] for x in L if x[1]=='note']);await b.close()
asyncio.run(main())
