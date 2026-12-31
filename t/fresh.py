# fresh.py size : a brand-new player, only real clicks
import asyncio,sys
from playwright.async_api import async_playwright
SZ={'pc':(1600,900,1),'ipad':(1180,820,1),'ipadp':(820,1180,1),'phone':(390,844,2),'phonel':(844,390,2)}
async def main(size):
    w,h,d=SZ[size]
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required'])
        c=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=d,has_touch=size!='pc');pg=await c.new_page();errs=[]
        pg.on('console',lambda m:(errs.append(m.text) if m.type=='error' else None));pg.on('pageerror',lambda e:errs.append('PAGE '+str(e)));pg.on('response',lambda r:errs.append(str(r.status)+' '+r.url[-60:]) if r.status>=400 else None)
        n=0
        async def shot(t):
            nonlocal n;n+=1;await pg.screenshot(path=f'/home/claude/g/t/fr_{size}_{n:02d}.png');print(n,t)
        async def tap(sel,i=0,wait=900):
            l=pg.locator(sel);k=await l.count()
            vis=[l.nth(j) for j in range(k) if await l.nth(j).is_visible()]
            if len(vis)<=i:print('  not found',sel,k);return False
            try:
                bx=await vis[i].bounding_box();x,y=bx['x']+bx['width']/2,bx['y']+bx['height']/2
                hit=await pg.evaluate("([x,y,s])=>{const e=document.elementFromPoint(x,y);return !e?'nothing':e.closest(s)?'':(e.id||e.className||e.tagName)+''}",[x,y,sel.split('>>')[0]])
                if hit!='':print('  COVERED',sel,'by',hit[:60],int(x),int(y))
                if size=='pc':await pg.mouse.click(x,y)
                else:await pg.touchscreen.tap(x,y)
            except Exception as e:print('  CLICK FAIL',sel,str(e)[:260].replace('\n',' '));return False
            await pg.wait_for_timeout(wait);return True
        await pg.goto('http://127.0.0.1:8123/',wait_until='load');await pg.wait_for_timeout(2200);await shot('title')
        await tap('.mi',0,1500);await shot('after first menu item')
        for i in range(40):
            st=await pg.evaluate("()=>({ask:!!document.querySelector('#ask').lastElementChild,modal:!!document.querySelector('#modal').lastElementChild,coach:!!document.querySelector('.coach'),room:(document.querySelector('#room').firstElementChild||{}).className||'',at:MT.run&&MT.run.at&&MT.run.at.s,bt:!!MT.bt,ready:!!(MT.bt&&MT.bt.g&&MT.bt.g.ready),turn:MT.bt&&MT.bt.g&&MT.bt.g.turn})")
            if st['coach']:
                await shot('coach '+(await pg.locator('.coach').inner_text())[:90].replace('\n',' / '));await tap('.coach .btn',0,600);continue
            if st['bt'] and st['ready']:break
            if st['modal']:
                await shot('modal '+(await pg.locator('#modal').inner_text())[:80].replace('\n',' / '))
                if await pg.locator('#modal .shw').count():await tap('#modal .shw',0,900)
                elif not await tap('#modal .btn.big',0,1400):
                    if not await tap('#modal .op',0,1400):await tap('#modal .btn',0,1400)
                continue
            if await pg.locator('.stn').count():await shot('story');await tap('.stn',0,900);continue
            if st['at']=='spirit':
                await pg.wait_for_timeout(1500)
                if await pg.locator('.spr .li').count():await shot('spirit');await tap('.spr .li',2,2600)
                elif await pg.locator('.nxt').count():await tap('.nxt',0,500)
                continue
            if st['at']=='map':
                await pg.wait_for_timeout(2600);await shot('map');await tap('.nd.nx',0,2500);continue
            await pg.wait_for_timeout(700)
        await pg.wait_for_timeout(600);await shot('fight')
        for i in range(12):
            if await pg.locator('.coach').count():await shot('coach '+(await pg.locator('.coach').inner_text())[:140].replace('\n',' / '));await tap('.coach .btn',0,700)
            else:break
        await shot('after coach')
        print('errors',errs[:6],await pg.evaluate("()=>MT.lastErr||null"));await b.close()
asyncio.run(main(sys.argv[1]))
