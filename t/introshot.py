# introshot.py out WxH : the first page of a new grammar step in a fight, then its first question
import asyncio,sys
from playwright.async_api import async_playwright
async def main():
    out=sys.argv[1];w,h=map(int,sys.argv[2].split('x'));st=sys.argv[3] if len(sys.argv)>3 else '0,0,0'
    init="window.MT={SHOT:1,DEV:1,testHook(){MT.box.meta.taught=1;MT.S.setStart(%s);const run=MT.run=MT.newRun('seedB');run.act=1;run.floor=4;run.map=MT.makeMap(run);MT.hud(1);MT.langUp(1);window.RDY=1}}"%st
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required']);mob=w<h or h<500
        c=await b.new_context(viewport={'width':w,'height':h},has_touch=mob,is_mobile=mob,device_scale_factor=2 if mob else 1);pg=await c.new_page();E=[]
        pg.on('pageerror',lambda e:E.append(str(e)[:400]))
        await pg.add_init_script(init);await pg.goto('http://127.0.0.1:8123/',wait_until='load');await pg.wait_for_function('window.RDY',timeout=60000)
        await pg.evaluate("()=>{const B=window.B=new MT.Battle(MT.run,['egg'],'enemy');B.start()}")
        await pg.wait_for_function("()=>document.querySelector('#ins .sheet')",timeout=30000);await pg.wait_for_timeout(1200);await pg.screenshot(path=f'{out}_0.jpg',type='jpeg',quality=90)
        for i in range(1,3):
            await pg.evaluate("()=>{const b=document.querySelector('#ins [data-nx]');if(b)b.click()}");await pg.wait_for_timeout(1500);await pg.screenshot(path=f'{out}_{i}.jpg',type='jpeg',quality=90)
            await pg.evaluate("()=>{const b=document.querySelector('#ins .op');if(b)b.click()}");await pg.wait_for_timeout(900);await pg.screenshot(path=f'{out}_{i}b.jpg',type='jpeg',quality=90)
        print(E[:5]);await b.close()
asyncio.run(main())
