# q.py size scene js : opens a scene of scenes.py and prints the value of a script
import asyncio,sys,json,importlib.util
from playwright.async_api import async_playwright
SZ={'pc':(1280,720,1),'hd':(1600,900,1),'fhd':(1920,1080,1),'ipad':(1180,820,1),'ipadp':(820,1180,1),'phone':(390,844,1.5),'phonel':(844,390,1.5)}
spec=importlib.util.spec_from_file_location('scenes','/home/claude/g/t/scenes.py');S=importlib.util.module_from_spec(spec);spec.loader.exec_module(S)
async def main():
    size,scen,js=sys.argv[1:4];w,h,d=SZ[size]
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']);c=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=d,has_touch=size.startswith(('phone','ipad')));pg=await c.new_page();errs=[]
        pg.on('pageerror',lambda e:errs.append('PAGE '+str(e)[:300]));init,ready,_,_=S.get(scen,size);await pg.add_init_script(init);await pg.goto('http://127.0.0.1:8123/',wait_until='load');await pg.wait_for_function(ready,timeout=60000);await S.prep(pg,scen,size)
        print(json.dumps(await pg.evaluate(js),ensure_ascii=False)[:6000]);
        if len(sys.argv)>4:await pg.screenshot(path=sys.argv[4])
        if errs:print(errs[:4])
        await b.close()
asyncio.run(main())
