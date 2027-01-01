import asyncio,sys,json,importlib.util
from playwright.async_api import async_playwright
spec=importlib.util.spec_from_file_location('scenes','/home/claude/g/t/scenes.py');S=importlib.util.module_from_spec(spec);spec.loader.exec_module(S)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required'])
        pg=await (await b.new_context(viewport={'width':1280,'height':720})).new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:400]));pg.on('console',lambda m:errs.append(m.text[:300]) if m.type=='error' else None)
        init,ready,acts,total=S.get(sys.argv[1],'pc');await pg.add_init_script(init);await pg.goto('http://127.0.0.1:8123/',wait_until='load');await pg.wait_for_timeout(9000)
        print('ready',await pg.evaluate('()=>!!('+ready+')') if not ready.strip().startswith('()') else await pg.evaluate(ready));print(await pg.evaluate("()=>({err:MT.lastErr||null,phase:window.B&&B.g&&B.g.phase,ready:window.B&&B.g&&B.g.ready,turn:window.B&&B.g&&B.g.turn,hand:window.B&&B.g&&B.g.hand&&B.g.hand.length,rel:window.B&&B.g&&B.g.run.relics.map(r=>r.id)})"));print(errs[:5])
        await pg.screenshot(path='/tmp/pdbg.png');await b.close()
asyncio.run(main())
