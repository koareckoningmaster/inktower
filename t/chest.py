import asyncio,sys,io
from playwright.async_api import async_playwright
from PIL import Image,ImageDraw
SZ={'pc':(1600,900,1),'ipad':(1180,820,1),'phone':(390,844,2),'phonel':(844,390,2)}
async def main(size,out):
    w,h,d=SZ[size]
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required'])
        pg=await (await b.new_context(viewport={'width':w,'height':h},device_scale_factor=d)).new_page();errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:300]));pg.on('console',lambda m:errs.append(m.text[:300]) if m.type=='error' and '404' not in m.text else None)
        await pg.add_init_script("window.MT={SHOT:1,VEXT:'.webm',testHook(){MT.box.meta.taught=1;MT.S.setStart(46,8,4);const run=MT.run=MT.newRun('seedA');run.act=1;run.map=MT.makeMap(run);run.floor=3;MT.hud(1);MT.langUp(1);run.at={s:'chest',rel:['tag'],gold:20};MT.flow()}}")
        await pg.goto('http://127.0.0.1:8123/');await pg.wait_for_selector('.chestb',timeout=60000);await pg.wait_for_function("()=>MT.stage.vd&&MT.stage.vd.v.readyState>=3",timeout=30000);await pg.wait_for_timeout(900)
        fr=[Image.open(io.BytesIO(await pg.screenshot(type='jpeg',quality=85))).convert('RGB')]
        await pg.click('.chestb')
        import time;t0=time.time();T=[0]
        for i in range(11):
            await pg.wait_for_timeout(120);T.append(round((time.time()-t0)*1000));fr.append(Image.open(io.BytesIO(await pg.screenshot(type='jpeg',quality=85))).convert('RGB'))
        print('errors',errs[:5],await pg.evaluate("()=>[MT.lastErr,MT.stage.vd&&MT.stage.vd.k,MT.stage.vd&&MT.stage.vd.v.currentTime]"));await b.close()
    cols=4 if w>h else 6;W=1960//cols;H=round(W*h/w);S=Image.new('RGB',(W*cols,H*((len(fr)+cols-1)//cols)));D=ImageDraw.Draw(S)
    for i,f in enumerate(fr):S.paste(f.resize((W,H)),((i%cols)*W,(i//cols)*H));D.text(((i%cols)*W+4,(i//cols)*H+3),str(T[i]),fill=(255,255,120))
    S.save(out,quality=85);print(S.size)
asyncio.run(main(sys.argv[1],sys.argv[2]))
