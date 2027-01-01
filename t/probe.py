# probe.py WxH "js" [start] : a fight against the egg, then the answer of one script
import asyncio,sys
from playwright.async_api import async_playwright
async def main():
    w,h=map(int,sys.argv[1].split('x'));js=sys.argv[2];st=sys.argv[3] if len(sys.argv)>3 else '46,8,4';shot=sys.argv[4] if len(sys.argv)>4 else ''
    init="window.MT={SHOT:1,DEV:1,testHook(){MT.box.meta.taught=1;MT.S.setStart(%s);const run=MT.run=MT.newRun('seedB');run.act=1;run.floor=4;run.map=MT.makeMap(run);MT.hud(1);MT.langUp(1);window.RDY=1}}"%st
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required']);mob=w<h or h<500
        c=await b.new_context(viewport={'width':w,'height':h},has_touch=mob,is_mobile=mob,device_scale_factor=2 if mob else 1);pg=await c.new_page();E=[]
        pg.on('pageerror',lambda e:E.append(str(e)[:400]))
        await pg.add_init_script(init);await pg.goto('http://127.0.0.1:8123/',wait_until='load');await pg.wait_for_function('window.RDY',timeout=60000)
        await pg.evaluate("()=>{const B=window.B=new MT.Battle(MT.run,['egg'],'enemy');B.start()}");await pg.wait_for_timeout(4200)
        print(await pg.evaluate(js))
        if shot:await pg.wait_for_timeout(900);await pg.screenshot(path=shot,type='jpeg',quality=90)
        print(E[:5]);await b.close()
asyncio.run(main())
