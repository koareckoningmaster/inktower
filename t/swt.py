import asyncio,subprocess
from playwright.async_api import async_playwright
U='http://127.0.0.1:8132/'
def build(note):
    p='/tmp/app1/js/map.js';s=open(p,encoding='utf-8').read().split('\n/*V*/')[0]+'\n/*V*/window.VV='+repr(note)+';';open(p,'w',encoding='utf-8').write(s);print(subprocess.run(['python3','/home/claude/g/site/mksite.py','/tmp/app1','/tmp/site1'],capture_output=True,text=True).stdout.strip())
async def main():
    build('one')
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required']);errs=[]
        c=await b.new_context(viewport={'width':1280,'height':720});pg=await c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));loads=[0]
        pg.on('load',lambda *_:loads.__setitem__(0,loads[0]+1))
        await pg.goto(U);await pg.wait_for_selector('.menu');await pg.wait_for_function("()=>!!navigator.serviceWorker.controller",timeout=30000);await pg.wait_for_timeout(1500)
        print('first visit: loads',loads[0],'version',await pg.evaluate("()=>window.VV"),'kept',await pg.evaluate("async()=>{const r=await MT.O.count();return [r.v,r.n,r.n-r.left.length]}"))
        await pg.mouse.click(5,5);await pg.wait_for_timeout(2500)
        await c.set_offline(True);await pg.reload();await pg.wait_for_selector('.menu',timeout=20000);print('offline title ok, loads',loads[0]);await c.set_offline(False)
        # everything for offline play
        await pg.evaluate("()=>MT.openSettings()");await pg.wait_for_timeout(900);await pg.locator('.setp').evaluate("e=>e.scrollTop=1e5");await pg.wait_for_timeout(300);await pg.screenshot(path='off1.png')
        await pg.get_by_text('모두 내려받기').click();await pg.wait_for_timeout(2500);await pg.screenshot(path='off1b.png')
        for _ in range(100):
            if await pg.evaluate("async()=>{const r=await MT.O.count();return r&&!r.left.length}"):break
            await pg.wait_for_timeout(1000);await pg.wait_for_timeout(700);await pg.locator('.setp').evaluate("e=>e.scrollTop=1e5");await pg.screenshot(path='off2.png');print('all kept',await pg.evaluate("async()=>{const r=await MT.O.count();return [r.got,r.bytes,r.left.length]}"))
        await c.set_offline(True);await pg.reload();await pg.wait_for_selector('.menu',timeout=20000)
        await pg.evaluate("()=>{MT.S.setStart(0,0,0);MT.box.meta.taught=1;MT.start({seed:'a'})}");await pg.wait_for_timeout(4000);await pg.screenshot(path='off3.png');print('offline climb',await pg.evaluate("()=>[MT.run.at.s,MT.lastErr]"),'song',await pg.evaluate("()=>MT.A.mus&&MT.A.mus.cur&&MT.A.mus.cur.n"),'voice',await pg.evaluate("async()=>{MT.A.unlock();const b=await MT.A.clip(MT.wKey(3));return b&&b.duration}"))
        await c.set_offline(False)
        # an update while he is climbing: nothing happens until the title screen
        build('two');n=loads[0];await pg.evaluate("async()=>{const r=await navigator.serviceWorker.getRegistration();await r.update()}");await pg.wait_for_timeout(3000);print('told:',(await pg.locator('#toast').inner_text()));print('during the climb: loads +',loads[0]-n,'version',await pg.evaluate("()=>window.VV"),'waiting',await pg.evaluate("()=>!!MT.O.fresh"),'told',await pg.locator('#toast').inner_text())
        await pg.evaluate("()=>MT.quit()");await pg.wait_for_timeout(5000);await pg.wait_for_selector('.menu');print('on the title: loads +',loads[0]-n,'version',await pg.evaluate("()=>window.VV"),'climb kept',await pg.evaluate("()=>!!MT.box.run"),'files kept',await pg.evaluate("async()=>{const r=await MT.O.count();return [r.v,r.left.length]}"))
        # an update while the title is open
        await pg.evaluate("()=>sessionStorage.clear()");build('three');n=loads[0];await pg.evaluate("async()=>{const r=await navigator.serviceWorker.getRegistration();await r.update()}");await pg.wait_for_timeout(6000);await pg.wait_for_selector('.menu');print('title open: loads +',loads[0]-n,'version',await pg.evaluate("()=>window.VV"),await pg.evaluate("async()=>caches.keys()"))
        # a half-finished upload (sw.js new, a file old) must not break anything
        s=open('/tmp/site1/js/map.js',encoding='utf-8').read();build('four');open('/tmp/site1/js/map.js','w',encoding='utf-8').write(s);n=loads[0];await pg.evaluate("async()=>{sessionStorage.clear();const r=await navigator.serviceWorker.getRegistration();try{await r.update()}catch(e){}}");await pg.wait_for_timeout(5000);print('half upload: loads +',loads[0]-n,'version',await pg.evaluate("()=>window.VV"))
        print('errors',errs[:5]);await b.close()
asyncio.run(main())
