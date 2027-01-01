# modes.py out act "name:mode:k:amp:mx:lv,..." ... : one row of figures per picture, every one broken in its own way
import asyncio,sys,json,re
from playwright.async_api import async_playwright
UH=re.search(r"const UH=(\{.*?\});",open('/home/claude/g/app/js/battle.js').read(),re.S)[1]
async def main():
    out=sys.argv[1];act=int(sys.argv[2])
    init="window.MT={SHOT:1,DEV:1,testHook(){MT.box.meta.taught=1;const run=MT.run=MT.newRun('seedB');run.act=%d;run.floor=4;window.RDY=1}}"%act
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
        for i,row in enumerate(sys.argv[3:]):
            L=[x.split(':') for x in row.split(',')];pg=await (await b.new_context(viewport={'width':1600,'height':720})).new_page();E=[]
            pg.on('pageerror',lambda e:E.append(str(e)[:400]));pg.on('console',lambda m:E.append(m.text[:900]) if m.type=='error' else None)
            await pg.add_init_script(init);await pg.goto('http://127.0.0.1:8123/',wait_until='load');await pg.wait_for_function('window.RDY',timeout=60000)
            await pg.evaluate("""async([L,act])=>{const S=MT.stage,UH=%s;UH.hero_idle=330;document.querySelectorAll('#app>*:not(canvas)').forEach(e=>{if(!e.querySelector('canvas')&&e.tagName!=='CANVAS')e.style.visibility='hidden'});S.clear();const G=590;S.bg.s0=(G-118)/720;S.bg.feet=G/720;await MT.setScene(MT.sceneFor(MT.run,'enemy'),act,0);S.bg.dim=.35;window.U=L.map((l,i)=>{const u=S.unit({name:l[0],x:1600*(i+.5)/L.length,y:G,h:UH[l[0]]*1.2*Math.min(1,6/L.length),z:i});return u});await new Promise(r=>setTimeout(r,2600));U.forEach((u,i)=>{const H=u.gh,l=L[i];if(!H)return;H.on=1;u.haunt=()=>0;H.lag=null;H.m=+l[1];H.k=+l[2];H.amp=+l[3];H.mx=+(l[4]||0);H.lv=+(l[5]||0);H.c1=7.3+i*3;H.c2=11.1+i*5;H.c3=3.7+i;H.win=null;H.ho=+(l[6]||0);H.hs=3+i*4.7})}"""%UH,[L,act])
            await pg.wait_for_timeout(300);await pg.screenshot(path=f'{out}_{i}.jpg',type='jpeg',quality=90);print(i,E[:3]);await pg.context.close()
        await b.close()
asyncio.run(main())
