# memtest.py size [dpr] : goes through many places like a real climb and adds up what lies on the graphics card and in the page
import asyncio,sys,json
from playwright.async_api import async_playwright
SZ={'phone':(390,844,3),'pc':(1600,900,1),'ipad':(1180,820,2)}
STEPS=[("title","MT.run=null;MT.title()"),("map1","MT.run=R;R.act=1;R.at={s:'map'};R.map.seen=1;MT.flow()"),("egg+wisp","F(1,['egg','wisp'],'enemy')"),("shop","R.at={s:'shop',d:MT.makeShop(R)};MT.flow()"),("scare+wisp","F(1,['scare','wisp'],'enemy')"),("rest","R.at={s:'rest'};MT.flow()"),("wrestler","F(1,['wrestler'],'elite')"),("chest","R.at={s:'chest',rel:[MT.rollRelic(R)],gold:44};MT.flow()"),("jangsanbeom","F(1,['jangsanbeom'],'boss')"),("event","R.at={s:'event',id:MT.EVENTS[3].id};MT.flow()"),("noble+bride+wisp","F(2,['noble','bride','wisp'],'enemy')"),("exec","F(2,['exec'],'elite')"),("gumiho","F(2,['gumiho'],'boss')"),("soldier x3","F(3,['soldier','soldier','soldier'],'enemy')"),("gangcheori","F(3,['gangcheori'],'elite')"),("mukwang","F(3,['mukwang'],'boss')"),("win","R.at={s:'end',win:1};MT.flow()")]
MEM="""()=>{const G={},K={};let n=0,s=0;for(const u in MT.stage.tex){const T=MT.stage.tex[u];if(!T||!T.t)continue;const im=T.im||{},w=T.w||im.naturalWidth||im.width||0,h=T.h||im.naturalHeight||im.height||0,b=w*h*4;n++;s+=b;const k=u.startsWith('mask')?'mask':u.split('/')[1]||u;G[k]=(G[k]||0)+b}for(const k in G)K[k]=Math.round(G[k]/1e6);return {n,mb:Math.round(s/1e6),K,held:Math.round(Object.values(MT.stage.tex).filter(T=>T&&T.im&&T.im.src).reduce((a,T)=>a+(T.im.naturalWidth||T.im.width||0)*(T.im.naturalHeight||T.im.height||0)*4,0)/1e6),heap:Math.round(performance.memory.usedJSHeapSize/1e6),dom:document.querySelectorAll('*').length}}"""
async def main(size):
    w,h,d=SZ[size]
    init="window.MT={SHOT:1,VEXT:'.webm',testHook(){MT.box.meta.taught=1;MT.S.setStart(46,8,4);const run=window.R=MT.run=MT.newRun('seedB');run.act=1;run.floor=4;run.gold=300;run.map=MT.makeMap(run);window.F=(a,e,k)=>{R.act=a;R.hp=R.maxHp;R.at={s:'fight',k,enc:e};MT.flow()};MT.hud(1);MT.langUp(1);window.RDY=1}}"
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required','--enable-precise-memory-info','--js-flags=--expose-gc'])
        pg=await (await b.new_context(viewport={'width':w,'height':h},device_scale_factor=d,has_touch=size!='pc')).new_page();E=[];pg.on('pageerror',lambda e:E.append(str(e)[:200]))
        await pg.add_init_script(init);await pg.goto('http://127.0.0.1:8123/',wait_until='load');await pg.wait_for_function('window.RDY',timeout=60000)
        for n,js in STEPS:
            await pg.evaluate("()=>{%s}"%js);await pg.wait_for_timeout(9000 if '+' in n or "F(" in js else 4500);await pg.evaluate("()=>{window.gc&&gc()}");m=await pg.evaluate(MEM);print(f"{n:18s}",json.dumps(m),flush=True)
        print('errors',E[:5]);await b.close()
asyncio.run(main(sys.argv[1]))
