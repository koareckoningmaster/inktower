# tshot.py out.jpg WxH ms : the title screen as a player sees it
import asyncio,sys
from playwright.async_api import async_playwright
async def main():
    out=sys.argv[1];w,h=map(int,sys.argv[2].split('x'));ms=int(sys.argv[3])
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist']);pg=await (await b.new_context(viewport={'width':w,'height':h})).new_page();E=[]
        pg.on('pageerror',lambda e:E.append(str(e)[:300]));pg.on('console',lambda m:E.append(m.text[:200]) if m.type=='error' else None)
        await pg.add_init_script("window.MT={SHOT:1,VEXT:'.webm'}")
        await pg.goto('http://127.0.0.1:8123/',wait_until='load');await pg.wait_for_timeout(ms);await pg.screenshot(path=out,type='jpeg',quality=88);print(E[:5],await pg.evaluate("[!!document.querySelector('.tt'),document.querySelectorAll('.mi').length,MT.lastErr||0]"));await b.close()
asyncio.run(main())
