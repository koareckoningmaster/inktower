import asyncio,sys,json,os
from playwright.async_api import async_playwright
# usage: sh.py size script.js  ; the script gets (page helpers) via python steps file
SZ={'pc':(1600,900,1),'fhd':(1920,1080,1),'ipad':(1180,820,1),'ipadp':(820,1180,1),'phone':(390,844,2),'phonel':(844,390,2),'panel':(1000,820,1)}
async def main(size,steps):
    w,h,d=SZ[size]
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required'])
        c=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=d,has_touch=size.startswith('phone') or size.startswith('ipad'))
        pg=await c.new_page()
        errs=[]
        pg.on('console',lambda m:(errs.append(m.type+': '+m.text) if m.type in('error','warning') else None))
        pg.on('pageerror',lambda e:errs.append('PAGE '+str(e)+' '+str(getattr(e,'stack',''))[:500]))
        pg.on('requestfailed',lambda r:errs.append('REQ '+r.url[-60:]))
        pg.on('response',lambda r:errs.append(str(r.status)+' '+r.url[-60:]) if r.status>=400 else None)
        for s in steps:
            k=s[0]
            try:
                if k=='init':await pg.add_init_script(s[1])
                elif k=='go':await pg.goto('http://127.0.0.1:8123/'+(s[1] if len(s)>1 else ''),wait_until='load')
                elif k=='wait':await pg.wait_for_timeout(s[1])
                elif k=='js':
                    r=await pg.evaluate(s[1])
                    last=r if isinstance(r,list) else None
                    if r is not None:print('JS>',json.dumps(r,ensure_ascii=False)[:3000])
                elif k=='aim':
                    x,y=last[0],last[1];await pg.mouse.move(x,y,steps=4);await pg.mouse.down();await pg.mouse.move(w*.5,h*.6,steps=8);await pg.mouse.move(w*.72,h*.45,steps=10);await pg.wait_for_timeout(500)
                elif k=='tip':
                    await pg.mouse.move(last[0],last[1],steps=5);await pg.wait_for_timeout(700)
                elif k=='until':await pg.wait_for_function(s[1],timeout=s[2] if len(s)>2 else 20000)
                elif k=='shot':await pg.screenshot(path='/home/claude/g/t/'+s[1]+'.png')
                elif k=='move':await pg.mouse.move(s[1],s[2],steps=s[3] if len(s)>3 else 6)
                elif k=='down':await pg.mouse.down()
                elif k=='up':await pg.mouse.up()
                elif k=='click':await pg.mouse.click(s[1],s[2])
                elif k=='key':await pg.keyboard.press(s[1])
                elif k=='tap':await pg.touchscreen.tap(s[1],s[2])
            except Exception as e:print('STEP FAIL',s[:2],str(e)[:400])
        print('\n'.join(dict.fromkeys(errs)) [:4000] or 'no errors')
        await b.close()
if __name__=='__main__':
    steps=json.load(open(sys.argv[2]));asyncio.run(main(sys.argv[1],steps))
