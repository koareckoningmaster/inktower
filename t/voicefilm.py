# voicefilm.py name times.json key_prefix voices_prefix : a short film of the last form saying its three lines, with one attack in between, in exact game time.
# times.json: {"<prefix>_1": {at, beat, cut, end}, ...}. The voice itself is put in by fullmix.py with VOPT=voices_prefix
import asyncio,sys,json,os,re,shutil,time,subprocess
from playwright.async_api import async_playwright
name,tf,key,vp=sys.argv[1:5];FPS=30;O=f'/home/claude/mov/{name}/';J=json.load(open(tf));SRC=open('/home/claude/g/t/fullfilm.py').read()
HOOK=re.search(r'HOOK="""(.*?)"""',SRC,re.S).group(1)
DECK="['slash','guard','burst','slash','grind','slash','guard','carve','sever','grow']"
INIT="window.MT={SHOT:1,testHook(){MT.box.meta.taught=1;MT.S.setStart(46,8,4);const run=MT.run=MT.newRun('seedA');run.act=3;run.map=MT.makeMap(run);run.floor=15;run.gold=143;for(const i of ['cloth','coral','abacus'])if(MT.RELICS[i])MT.gainRelic(run,i,1);run.deck="+DECK+".filter(i=>MT.CARDS[i]).map(i=>MT.mkCard(i));MT.S.seal(run);MT.hud(1);MT.langUp(1);window.B=new MT.Battle(run,['mukwang'],'boss');B.nextQ=()=>{};B.start()}}"
L=[('이제 우리는 하나야.','Now we are one.',1),('너도 들어와.','Come in. You too.',2),('우리를 두고 가지 마!','Don’t leave us behind!',3)]
def patch(js):
    for k,e,i in L:
        d=J[f'{key}_{i}'];at=[round(x,2) for x in d['at']];at.append(round(min(d['end']-.1,at[-1]+.34),2));o=f"{{fx:'last_say{i}',ms:{round((d['end']-at[-1])*1000+650)},at:{json.dumps(at)},beat:{json.dumps([round(x,2) for x in d['beat']])},cut:{json.dumps([[round(a,3),round(b,3)] for a,b in d['cut']])}}}"
        js,n=re.subn(r"\['"+re.escape(k)+r"','"+re.escape(e)+r"',\{.*?\}\]",lambda m:f"['{k}','{e}',{o}]",js,count=1,flags=re.S);assert n==1,k
    return js
RUN="""()=>{const W=ms=>new Promise(r=>setTimeout(r,ms)),un=async f=>{while(!f())await W(30)},note=n=>VC.log.push([VC.t,'note',n]);VC.log.push([VC.t,'jump','machine',66.2]);MT.S.mark=f=>{for(const c of f.hand)c.ask=0};
 (async()=>{const g=B.g,e=g.E[0],run=MT.run,v=()=>[...B.vs.values()][0];g.wLeft=0;g.sLeft=0;for(const c of g.hand)c.ask=0;B.sync();
  const struck=async(id,hp,h)=>{const M=e.def.moves[id];e.int={...M,id};v().acted=0;v().ik=null;B.sync();await W(420);await B.on_enemyAct({e,m:e.int});h=h||1;const all=run.hp-hp;for(let i=0;i<h;i++){const n=i<h-1?Math.round(all/h):run.hp-hp;run.hp-=n;await B.on_hitMe({e,n,b:0,o:{i,h}})}};
  const say=async i=>{B.said[i]=0;MT.LAST.tell(B,i,{wait:4000});await un(()=>MT.words.own);note('line '+(i+1));await un(()=>!MT.words.own)};
  await W(500);await say(3);await W(250);await say(4);await W(150);note('attack');await struck('six',18,3);await W(650);await say(5);await W(500);window.FIN=1})().catch(e=>{console.error('film '+(e.stack||e));window.FIN=1})}"""
async def main():
    shutil.rmtree(O,ignore_errors=True);os.makedirs(O);VD={}
    for i in(1,2,3):VD[f'st_{124+i}']=J[f'{key}_{i}']['end']+.12
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required'])
        pg=await (await b.new_context(viewport={'width':1600,'height':900},device_scale_factor=1,service_workers='block')).new_page();er=[];pg.on('pageerror',lambda e:er.append(str(e)[:400]));pg.on('console',lambda m:er.append(m.text[:300]) if m.type=='error' and '404' not in m.text else None)
        async def last(r):x=await r.fetch();await r.fulfill(response=x,body=patch(await x.text()))
        await pg.route(re.compile(r'.*/js/last\.js.*'),last)
        await pg.add_init_script(path='/home/claude/g/t/vclock.js');await pg.add_init_script(INIT);await pg.goto('http://127.0.0.1:8123/');await pg.wait_for_function('window.B&&B.g&&B.g.ready&&B.g.turn===1',timeout=90000)
        await pg.evaluate("()=>{B.closeIns();B.g.sLeft=0;MT.run.hp=MT.run.maxHp;const e=B.g.E[0];e.gi=2;e.hp=150;B.sync();B.said={0:1,1:1,2:1,3:1,4:1,5:1};const v=[...B.vs.values()][0];v.unit.prep('atk','atk2','cast')}");await pg.wait_for_function('B.lastP&&B.lastOk===1',timeout=90000);await pg.evaluate("()=>B.lastP");await pg.wait_for_timeout(3000)
        await pg.evaluate("()=>{document.querySelector('#ask').innerHTML='';document.querySelector('#modal').innerHTML=''}");await pg.evaluate(HOOK,VD);await pg.evaluate('VC.start()')
        await pg.evaluate("()=>{window.DONE=0;B.due=[...B.vs.values()][0];MT.LAST.go(B).then(()=>{DONE=1})}")
        for i in range(900):
            await pg.evaluate('VC.step(33.4)')
            await pg.evaluate("()=>{const f=MT.stage.film;if(f&&f.t<27.5)f.t=27.5}")
            if await pg.evaluate('DONE'):break
        for i in range(40):await pg.evaluate('VC.step(33.4)')
        await pg.evaluate("()=>{MT.run.hp=26;B.sync();VC.log.length=0;window.T0=VC.t;VC.log.push([VC.t,'tables',{WET:MT.A.WET,TONE:[...MT.A.TONE],AL:MT.A.AL,pace:MT.A.pace||1}])}");await pg.evaluate(RUN);t0=time.time();i=0;end=None
        while i<FPS*40:
            await pg.evaluate(f'VC.step({1000/FPS})');i+=1;await pg.screenshot(path=O+f'{i:05d}.jpg',type='jpeg',quality=91)
            if end is None and i%3==0 and await pg.evaluate('!!window.FIN'):end=i+FPS//4
            if end and i>=end:break
        Lg=await pg.evaluate('VC.log');T0=await pg.evaluate('T0');Lg=[[x[0]-T0]+x[1:] for x in Lg];json.dump({'fps':FPS,'t0':0,'log':Lg,'errs':er},open(O+'log.json','w'),ensure_ascii=False);print(name,i,'pictures',round(i/FPS,1),'s film,',round(time.time()-t0),'s, done',bool(end),'errors',er[:4],[[round(x[0]/1000,2),x[2]] for x in Lg if x[1]=='note']);await b.close()
asyncio.run(main())
