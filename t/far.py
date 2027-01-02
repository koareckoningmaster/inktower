# the last seconds of the film, the camera move and the last form in the great hall: python3 far.py size name step_frames count [js after]
import asyncio,sys
from playwright.async_api import async_playwright
SZ={'pc':(1600,900,1),'pc7':(1280,720,1),'phone':(390,844,2),'phonel':(844,390,2),'ipad':(1180,820,1),'ipadp':(820,1180,1)}
size,name,st,cnt=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]);JS=sys.argv[5] if len(sys.argv)>5 else ''
INIT="window.MT={SHOT:1,testHook(){MT.sickAs=0;MT.box.meta.taught=1;MT.S.setStart(46,8,4);const run=MT.run=MT.newRun('seedA');run.act=3;run.map=MT.makeMap(run);run.floor=3;run.deck=['slash','guard','slash','grind','guard'].map(i=>MT.mkCard(i));MT.S.seal(run);MT.hud(1);MT.langUp(1);window.B=new MT.Battle(run,['mukwang'],'boss');B.start()}}"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required'])
        w,h,d=SZ[size];pg=await (await b.new_context(viewport={'width':w,'height':h},device_scale_factor=d)).new_page();er=[];pg.on('pageerror',lambda e:er.append(str(e)[:400]));pg.on('console',lambda m:er.append(m.text[:300]) if m.type=='error' else None)
        await pg.add_init_script(path='/home/claude/g/t/vclock.js');await pg.add_init_script(INIT);await pg.goto('http://127.0.0.1:8123/');await pg.wait_for_function('window.B&&B.g&&B.g.ready&&B.g.turn===1',timeout=90000)
        await pg.evaluate("()=>{B.closeIns();B.g.sLeft=0;const e=B.g.E[0];e.gi=2;e.hp=150;B.sync();B.said={0:1,1:1,2:1};for(const q of ['atk','atk2','atk3','stab'])B.hero.prep(q)}");await pg.wait_for_function('B.lastP&&B.lastOk===1',timeout=90000);await pg.evaluate("()=>B.lastP");await pg.wait_for_timeout(2500)
        await pg.evaluate("()=>{VC.start();window.DONE=0;B.due=[...B.vs.values()][0];MT.LAST.go(B).then(()=>{DONE=1})}")
        for i in range(120):
            await pg.evaluate('VC.step(33.4)')
            if await pg.evaluate("()=>{const f=MT.stage.film;if(f){f.t=Math.max(f.t,27.5);return 1}return 0}"):break
        i=0;n=0;js=0
        while n<cnt:
            await pg.evaluate('VC.step(33.4)');i+=1
            if JS and not js and await pg.evaluate('DONE'):js=1;await pg.evaluate(JS)
            if i%st==0 and (not JS or js):await pg.screenshot(path=f'/tmp/{name}_{n:02d}.jpg',type='jpeg',quality=84);n+=1
        print(size,er[:5],await pg.evaluate("()=>{const v=[...B.vs.values()][0];return {done:DONE,far:B.far,fz:+(B.fz||0).toFixed(2),hero:Math.round(B.me.hh),boss:v&&Math.round(v.unit.h),bw:v&&Math.round(v.w),vx:v&&Math.round(v.x),mx:Math.round(B.me.x),G:Math.round(B.ground),scene:MT.sceneNow}}"));await b.close()
asyncio.run(main())
