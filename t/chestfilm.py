# chestfilm.py size out : opens the chest in real time and takes pictures as fast as it can
import asyncio,sys,json,time,io
from PIL import Image
from playwright.async_api import async_playwright
sys.path.insert(0,'/home/claude/g/t')
SZ={'pc':(1120,630,1),'phone':(390,844,1),'phonel':(844,390,1),'ipadp':(820,1180,1)}
H="window.MT={SHOT:1,VEXT:'.webm',testHook(){MT.box.meta.taught=1;MT.box.meta.pts=500;MT.S.setStart(0,0,0);const run=MT.run=MT.newRun('seedR');run.act=1;run.map=MT.makeMap(run);run.floor=5;run.gold=230;run.hp=61;run.at={s:'chest',rel:[MT.rollRelic(run)],gold:44};MT.flow()}};"
async def main(size,out):
    w,h,d=SZ[size]
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required'])
        pg=await (await b.new_context(viewport={'width':w,'height':h},device_scale_factor=d)).new_page();er=[]
        pg.on('pageerror',lambda e:er.append(str(e)))
        await pg.add_init_script(H);await pg.goto('http://127.0.0.1:8123/',wait_until='load')
        await pg.wait_for_function("window.MT&&!MT.wiping&&!MT.cover&&document.querySelector('.chestb')",timeout=40000);await pg.wait_for_timeout(1500)
        print('vd',await pg.evaluate("()=>{const d=MT.stage.vd;return d?[d.n,d.v.readyState,d.v.duration]:null}"))
        await pg.evaluate("()=>{document.querySelector('.chestb').click()}");t0=time.time();F=[]
        for i in range(14):
            z=await pg.screenshot(type='jpeg',quality=80);ct=await pg.evaluate("()=>MT.stage.vd?[+MT.stage.vd.v.currentTime.toFixed(2),+MT.stage.vd.k.toFixed(2)]:0");F.append((round(time.time()-t0,2),ct,Image.open(io.BytesIO(z)).convert('RGB')))
        print([(a,c) for a,c,_ in F]);print(er or 'no errors');await b.close()
    n=7;s=min(1,420/F[0][2].width) if w>h else .5;W,Hh=int(w*s),int(h*s);o=Image.new('RGB',(n*W,2*Hh))
    for i,(a,c,im) in enumerate(F):o.paste(im.resize((W,Hh)),((i%n)*W,(i//n)*Hh))
    o.save(out,quality=86)
asyncio.run(main(sys.argv[1],sys.argv[2]))
