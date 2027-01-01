# duel.py out WxH "enc,enc" act kind ms,ms,... [js after start] : one fight, pictures at the given times
import asyncio,sys,json
from playwright.async_api import async_playwright
async def main():
    out=sys.argv[1];w,h=map(int,sys.argv[2].split('x'));enc=sys.argv[3].split(',');act=int(sys.argv[4]);kind=sys.argv[5];T=[int(x) for x in sys.argv[6].split(',')];js=sys.argv[7] if len(sys.argv)>7 else ''
    init="window.MT={SHOT:1,DEV:1,testHook(){MT.box.meta.taught=1;MT.S.setStart(46,8,4);const run=MT.run=MT.newRun('seedB');run.act=%d;run.floor=4;run.map=MT.makeMap(run);MT.hud(1);MT.langUp(1);window.RDY=1}}"%act
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required']);mob=w<h
        c=await b.new_context(viewport={'width':w,'height':h},has_touch=mob,is_mobile=mob);pg=await c.new_page();E=[]
        pg.on('pageerror',lambda e:E.append(str(e)[:400]));pg.on('console',lambda m:E.append(m.text[:600]) if m.type in('error','warning') else None)
        await pg.add_init_script(init);await pg.goto('http://127.0.0.1:8123/',wait_until='load');await pg.wait_for_function('window.RDY',timeout=60000)
        await pg.evaluate("([enc,kind])=>{const B=window.B=new MT.Battle(MT.run,enc,kind);B.start()}",[enc,kind])
        t=0
        for i,x in enumerate(T):
            await pg.wait_for_timeout(max(1,x-t));t=x
            if js and i==1:await pg.evaluate(js)
            await pg.screenshot(path=f'{out}_{i}.jpg',type='jpeg',quality=88)
        print(E[:8]);print(await pg.evaluate("JSON.stringify({fps:Math.round(MT.stage.fps),scene:MT.sceneNow,u:MT.stage.units.map(u=>[u.name,Math.round(u.h),u.gh?[+u.gh.k.toFixed(2),u.gh.mx,u.gh.on]:0])})"));await b.close()
asyncio.run(main())
