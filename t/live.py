# live.py [size]: opens the published page like a new visitor (no test settings) and goes from the first screen into the first fight
import asyncio,sys,os,time
from playwright.async_api import async_playwright
SZ={'pc':(1600,900),'phone':(390,844)}
async def main(s):
    w,h=SZ[s]
    async with async_playwright() as p:
        b=await p.chromium.launch(proxy={'server':os.environ['HTTPS_PROXY']},args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required'])
        c=await b.new_context(viewport={'width':w,'height':h},has_touch=s=='phone',is_mobile=s=='phone',device_scale_factor=1);g=await c.new_page();er=[];bad=[]
        g.on('pageerror',lambda e:er.append(str(e)[:200]));g.on('response',lambda r:bad.append((r.status,r.url[-60:])) if r.status>=400 else None);g.on('requestfailed',lambda r:bad.append((str(r.failure)[:40],r.url[-60:])))
        t=time.time();await g.goto('https://koareckoningmaster.github.io/inktower/',wait_until='load',timeout=90000);print('load',round(time.time()-t,1))
        for i in range(60):
            await g.wait_for_timeout(1000)
            if await g.evaluate("!!(window.MT&&!MT.cover&&document.querySelector('.btn'))"):break
        print('ready',round(time.time()-t,1));await g.wait_for_timeout(4000);await g.screenshot(path=f'live_{s}_1.png')
        print(await g.evaluate("[...document.querySelectorAll('button')].filter(b=>b.offsetWidth).map(b=>b.textContent.trim().slice(0,30))"))
        print('errors',er,'bad',bad[:10]);print(await g.evaluate("navigator.serviceWorker.getRegistrations().then(r=>r.length)"));await b.close()
asyncio.run(main(sys.argv[1] if len(sys.argv)>1 else 'pc'))
