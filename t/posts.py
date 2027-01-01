# posts.py out.jpg act enc [names|colors] : every way the whole picture breaks, one still each, on a real fight
import asyncio,sys,io
from PIL import Image,ImageDraw
from playwright.async_api import async_playwright
out=sys.argv[1];act=int(sys.argv[2]);enc=sys.argv[3].split(',');what=sys.argv[4] if len(sys.argv)>4 else 'all'
async def main():
    init="window.MT={SHOT:1,DEV:1,testHook(){MT.box.meta.taught=1;MT.S.setStart(46,8,4);const run=MT.run=MT.newRun('seedB');run.act=%d;run.floor=7;run.map=MT.makeMap(run);MT.hud(1);MT.langUp(1);window.RDY=1}}"%act
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required']);pg=await b.new_page(viewport={'width':1280,'height':720});E=[]
        pg.on('pageerror',lambda e:E.append(str(e)[:400]));pg.on('console',lambda m:E.append(m.text[:900]) if m.type=='error' else None)
        await pg.add_init_script(init);await pg.goto('http://127.0.0.1:8123/',wait_until='load');await pg.wait_for_function('window.RDY',timeout=60000)
        await pg.evaluate("enc=>{const B=window.B=new MT.Battle(MT.run,enc,'enemy');B.start()}",enc);await pg.wait_for_function('window.B&&B.g&&B.g.ready&&B.g.turn===1',timeout=60000);await pg.wait_for_timeout(1800)
        await pg.evaluate("B.closeIns();for(const q of ['#hand','#bt','#top','#rel','#aim'])for(const e of document.querySelectorAll(q))e.style.visibility='hidden'");J=[]
        names=await pg.evaluate("Object.keys(MT.POST.M)") if what in('all','names') else [] if what=='colors' else what.split(',')
        for n in names:J.append((n,'none'))
        if what in('all','colors'):
            for c in await pg.evaluate("Object.keys(MT.POST.COL).filter(c=>c!=='none')"):J.append(('ghost' if 0 else 'jelly',c))
        L=[]
        for n,c in J:
            await pg.wait_for_function('!MT.stage.px',timeout=20000);await pg.evaluate("([n,c])=>{const q=MT.post({n,c,must:1,ms:2600,mute:1,k:c==='none'?1:.02});if(c==='onebit'||c==='solar')MT.stage.px.q[0].ms=900;return q}",[n,c]);await pg.wait_for_timeout(1050 if c not in('onebit','solar') else 60);im=Image.open(io.BytesIO(await pg.screenshot(type='jpeg',quality=92)));L.append((n if c=='none' else 'color '+c,im.resize((620,349),Image.LANCZOS)));await pg.evaluate("MT.stage.px=null")
        C=3;S=Image.new('RGB',(C*626,-(-len(L)//C)*368),(20,22,26));d=ImageDraw.Draw(S)
        for i,(n,im) in enumerate(L):x,y=(i%C)*626,(i//C)*368;S.paste(im,(x,y));d.text((x+6,y+352),n,fill=(255,255,255))
        S.save(out,quality=88);print(S.size,E[:4]);await b.close()
asyncio.run(main())
