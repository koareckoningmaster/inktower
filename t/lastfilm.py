# lastfilm.py size name [from]: films the end of the last fight in exact game time, with everything that sounds written down for lastmix.py
import asyncio,sys,json,os,shutil,time
from playwright.async_api import async_playwright
SZ={'pc':(1280,720,1),'hd':(1600,900,1),'phone':(390,844,2),'phonel':(844,390,2),'ipad':(1180,820,1)}
size,name=sys.argv[1:3];FPS=30;part=int(sys.argv[3]) if len(sys.argv)>3 else 0
O=f'/home/claude/mov/{name}/'
INIT="window.MT={SHOT:1,testHook(){MT.sickAs=0;MT.box.meta.taught=1;MT.S.setStart(46,8,4);const run=MT.run=MT.newRun('seedA');run.act=3;run.map=MT.makeMap(run);run.floor=3;run.deck=['slash','guard','slash','grind','guard'].map(i=>MT.mkCard(i));MT.S.seal(run);MT.hud(1);MT.langUp(1);window.B=new MT.Battle(run,['mukwang'],'boss');B.start()}}"
# what happens when (seconds)
ACT=[(.5,"()=>{const e=B.g.E[0],c=MT.mkCard('slash');e.hp=158;(async()=>{B.cur={c,t:e,acted:0,n:0};await B.on_hit({t:e,n:34,b:0,o:{atk:1,c,i:0,h:1}});B.back();await B.fx('toDiscard',{c});window.BACK=VC.t})()}")]
LATER=[(2.2,"()=>{const g=B.g,e=g.E[0],M=e.def.moves.six;e.int={...M,id:'six'};B.sync()}"),
 (3.4,"()=>{const g=B.g,e=g.E[0],M=e.def.moves.end;e.int={...M,id:'end'};(async()=>{await B.on_enemyAct({e,m:e.int});MT.run.hp=36;await B.on_hitMe({e,n:34,b:0,o:{i:0,h:1}})})()}"),
 (6.9,"()=>{const e=B.g.E[0];(async()=>{for(let i=0;i<3;i++){const c=MT.mkCard('slash');if(!i)B.cur={c,t:e,acted:0,n:0};e.hp=Math.max(18,e.hp-22);await B.on_hit({t:e,n:22,b:0,o:{atk:1,c,i,h:3}})}B.back()})()}"),
 (10.4,"()=>{const e=B.g.E[0];e.hp=18;B.sync()}"),
 (11.2,"()=>{const g=B.g,e=g.E[0],c=MT.mkCard('slash');(async()=>{B.cur={c,t:e,acted:0,n:0};e.hp=0;await B.on_hit({t:e,n:41,b:0,o:{atk:1,c,i:0,h:1}});B.back();g.over='win';await B.on_die({t:e});await B.on_win();window.FIN=VC.t})()}")]
async def main():
    shutil.rmtree(O,ignore_errors=True);os.makedirs(O);w,h,d=SZ[size]
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required'])
        pg=await (await b.new_context(viewport={'width':w,'height':h},device_scale_factor=d)).new_page();er=[];pg.on('pageerror',lambda e:er.append(str(e)[:400]));pg.on('console',lambda m:er.append(m.text[:300]) if m.type=='error' and '404' not in m.text else None)
        await pg.add_init_script(path='/home/claude/g/t/vclock.js');await pg.add_init_script(INIT);await pg.goto('http://127.0.0.1:8123/');await pg.wait_for_function('window.B&&B.g&&B.g.ready&&B.g.turn===1',timeout=90000)
        await pg.evaluate("()=>{B.closeIns();const e=B.g.E[0];e.gi=2;e.hp=192;B.g.wLeft=0;B.sync();B.said={0:1}}");await pg.wait_for_function('B.lastP&&B.lastOk===1',timeout=90000);await pg.evaluate("()=>B.lastP");await pg.wait_for_timeout(2500)
        await pg.evaluate("""()=>{const A=MT.A,F=A.fx,S=A.say;A.fx=(n,o)=>{VC.log.push([VC.t,'fx',n,{v:o&&o.v,r:o&&o.r,p:o&&o.p,d:o&&o.d,j:o&&o.j}]);return F(n,o)};A.say=(k,o)=>{VC.log.push([VC.t,'say',k]);return Promise.resolve(true)};const J=A.jump;A.jump=(n,t)=>{VC.log.push([VC.t,'jump',n,t]);return Promise.resolve(false)};const Q=A.soft;A.soft=(v,s)=>{VC.log.push([VC.t,'soft',v,s||.9]);return Q(v,s)};const H=MT.halt;MT.halt=()=>{VC.log.push([VC.t,'halt']);return H()};const B0=A.brk;A.brk=(o,w)=>{VC.log.push([VC.t,'brk',o,w||0]);return true};const M=A.music;A.music=(g,f)=>{VC.log.push([VC.t,'music',g,f]);return M(g,f)};
          /* the page thinks that it can speak, so that the letters come with the voice */A.unlock();A.vol.voice=1;VC.start()}""")
        t=0;i=0;Q=list(ACT);t0=time.time();base=None;end=None
        while True:
            while Q and Q[0][0]<=t+1e-6:await pg.evaluate(Q.pop(0)[1])
            await pg.evaluate(f'VC.step({1000/FPS})');t+=1/FPS;i+=1;await pg.screenshot(path=O+f'{i:05d}.jpg',type='jpeg',quality=90)
            if base is None and i%3==0:
                x=await pg.evaluate('window.BACK||0')
                if x:base=x/1000;Q=[(base+a,j) for a,j in LATER]
            if base and end is None and i%3==0:
                x=await pg.evaluate('window.FIN||0')
                if x:end=t+.4
            if end and t>end or t>75 or time.time()-t0>1500:break
        json.dump({'fps':FPS,'log':await pg.evaluate('VC.log'),'errs':er,'base':base},open(O+'log.json','w'),ensure_ascii=False);print(name,i,'pictures',round(time.time()-t0),'s, errors',er[:4]);await b.close()
asyncio.run(main())
