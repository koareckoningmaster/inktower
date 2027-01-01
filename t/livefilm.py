# livefilm.py size out room[:act] ... : watches the living paintings in the game: the still, just after the film came in, and along its way
import asyncio,sys,json,time,io
from PIL import Image
from playwright.async_api import async_playwright
SZ={'pc':(1120,630,1),'phone':(390,844,1),'phonel':(844,390,1),'ipadp':(820,1180,1)}
CODE={'title':"const k=MT.run;k.at={s:'map'};MT.box.run=k;MT.run=null;MT.title()",'shop':"run.at={s:'shop',d:MT.makeShop(run)};MT.flow()",'rest':"run.at={s:'rest'};MT.flow()",'spirit':"run.at={s:'spirit'};MT.flow()",'win':"run.act=3;run.stats.right=88;run.stats.wrong=14;run.at={s:'end',win:1};MT.flow()",'lose':"run.stats.right=38;run.stats.wrong=14;run.at={s:'end',win:0};MT.flow()"}
H="window.MT={SHOT:1,VEXT:'.webm',testHook(){MT.box.meta.taught=1;MT.box.meta.pts=500;MT.S.setStart(0,0,0);const run=MT.run=MT.newRun('seedR');run.act=%d;run.map=MT.makeMap(run);run.floor=5;run.gold=230;run.hp=61;%s}};"
async def one(b,size,n):
    w,h,d=SZ[size];act=1
    if ':' in n:n,act=n.split(':')
    pg=await (await b.new_context(viewport={'width':w,'height':h},device_scale_factor=d)).new_page();er=[];pg.on('pageerror',lambda e:er.append(str(e)))
    await pg.add_init_script(H%(int(act),CODE[n]));await pg.goto('http://127.0.0.1:8123/',wait_until='load')
    await pg.wait_for_function("window.MT&&MT.stage&&MT.stage.bg.a&&!MT.wiping&&!MT.cover",timeout=40000);F=[]
    async def shot():
        z=await pg.screenshot(type='jpeg',quality=82);F.append((await pg.evaluate("()=>{const d=MT.stage.vd;return d?[d.n,+d.v.currentTime.toFixed(1),+d.k.toFixed(2)]:0}"),Image.open(io.BytesIO(z)).convert('RGB')))
    await shot()
    try:await pg.wait_for_function("MT.stage.vd&&MT.stage.vd.k>.98",timeout=20000)
    except Exception as e:er.append('no film')
    for t in (0,3000,3000,3000):await pg.wait_for_timeout(t);await shot()
    try:await pg.wait_for_function("MT.stage.vd&&MT.stage.vd.go===0&&MT.stage.vd.k<.02",timeout=20000)
    except Exception as e:er.append('did not rest')
    await shot();print(n,[c for c,_ in F],er or 'ok',flush=True);await pg.close();return [im for _,im in F]
async def main(size,out,names):
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required']);R=[]
        for n in names:R.append(await one(b,size,n))
        await b.close()
    w,h,_=SZ[size];s=(400/w) if w>h else .5;W,Hh=int(w*s),int(h*s);o=Image.new('RGB',(6*W,len(R)*Hh))
    for j,r in enumerate(R):
        for i,im in enumerate(r):o.paste(im.resize((W,Hh),Image.LANCZOS),(i*W,j*Hh))
    o.save(out,quality=86)
asyncio.run(main(sys.argv[1],sys.argv[2],sys.argv[3:]))
