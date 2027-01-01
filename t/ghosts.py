# ghosts.py out "a,b,c" act [k amp mx ms ...] : figures alone on the stage, the overlay held at chosen values
import asyncio,sys,json
from playwright.async_api import async_playwright
UH="{en_egg:320,en_wisp:236,en_water:250,en_post:374,en_shoe:326,en_scare:346,en_bride:344,en_noble:346,en_sack:356,en_dark:414,en_tigerghost:342,en_rat:330,en_soldier:348,en_historian:348,en_lady:342,en_bell:340,en_haetae:378,en_painter:372,el_dog:262,el_wrestler:402,el_exec:378,el_yeongno:380,el_bulgasari:286,el_gangcheori:372,boss_jangsanbeom:300,boss_imugi:418,boss_jeongisu:436,boss_gumiho:424,boss_mukwang:430,hero_idle:330}"
async def main():
    out=sys.argv[1];names=sys.argv[2].split(',');act=int(sys.argv[3]);S=[x.split(':') for x in sys.argv[4:]]
    init="window.MT={SHOT:1,DEV:1,testHook(){MT.box.meta.taught=1;const run=MT.run=MT.newRun('seedB');run.act=%d;run.floor=4;window.RDY=1}}"%act
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist']);pg=await (await b.new_context(viewport={'width':1600,'height':900})).new_page();E=[]
        pg.on('pageerror',lambda e:E.append(str(e)[:400]));pg.on('console',lambda m:E.append(m.text[:600]) if m.type=='error' else None)
        await pg.add_init_script(init);await pg.goto('http://127.0.0.1:8123/',wait_until='load');await pg.wait_for_function('window.RDY',timeout=60000)
        await pg.evaluate("""async([names,act])=>{const S=MT.stage,UH=%s;document.querySelectorAll('#app>*:not(canvas)').forEach(e=>{if(!e.querySelector('canvas')&&e.tagName!=='CANVAS')e.style.visibility='hidden'});S.clear();const G=640;S.bg.s0=(G-118)/900;S.bg.feet=G/900;await MT.setScene(MT.sceneFor(MT.run,'enemy'),act,0);S.bg.dim=0;window.U=names.map((n,i)=>S.unit({name:n,x:1600*(i+.5)/names.length,y:G,h:UH[n]*1.15,z:i}));await new Promise(r=>setTimeout(r,2500));for(const u of U)if(u.gh){u.gh.on=1;u.haunt=()=>0;const H=u.gh;H.lag=null}}"""%UH,[names,act])
        for i,(k,amp,mx,seed) in enumerate(S):
            await pg.evaluate("([k,a,m,s])=>{for(const u of U)if(u.gh){const H=u.gh;H.k=k;H.amp=a;H.mx=m;H.c1=s*1.3+u.x*.01;H.c2=s*2.1+1;H.c3=s*3.7+2;const C=u.core();H.win=s%2?[C[1]/1000,(C[0]-66)/1000,.09,.02]:null}}",[float(k),float(amp),float(mx),float(seed)]);await pg.wait_for_timeout(260);await pg.screenshot(path=f'{out}_{i}.jpg',type='jpeg',quality=90)
        print(E[:6]);await b.close()
asyncio.run(main())
