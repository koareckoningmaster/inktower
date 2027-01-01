# pentap.py: with the pencil on, a tap on the next room must enter it and a line must still draw
import asyncio,json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required'])
        for touch,w,h in((True,390,844),(False,1280,720)):
            c=await b.new_context(viewport={'width':w,'height':h},has_touch=touch);pg=await c.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.add_init_script("window.MT={VEXT:'.webm',testHook(){MT.box.meta.taught=1;const run=MT.run=MT.newRun('pen1');run.map=MT.makeMap(run);run.at={s:'map'};run.map.seen=1;MT.actCard=0;MT.flow()}}")
            await pg.goto('http://127.0.0.1:8123/');await pg.wait_for_selector('.nd.nx',timeout=60000);await pg.wait_for_timeout(2500)
            await pg.click('.penb:not(.s)');await pg.wait_for_timeout(200);q=await pg.evaluate("()=>{const r=document.querySelector('#map').getBoundingClientRect();return [r.left+r.width*.3,r.top+r.height*.4]}")
            await pg.mouse.move(*q);await pg.mouse.down();await pg.mouse.move(q[0]+80,q[1]+20,steps=6);await pg.mouse.up();ink=await pg.evaluate('MT.run.map.ink.length');on=await pg.evaluate("document.querySelector('#map').classList.contains('pen')")
            n=await pg.evaluate("()=>{const r=document.querySelector('.nd.nx').getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]}")
            if touch:await pg.touchscreen.tap(*n)
            else:await pg.mouse.click(*n)
            await pg.wait_for_timeout(1800);print('touch' if touch else 'mouse','lines',ink,'pencil stays on',on,'-> now at',await pg.evaluate('MT.run.at.s'),'lines after',await pg.evaluate('MT.run.map.ink.length'),errs)
        await b.close()
asyncio.run(main())
