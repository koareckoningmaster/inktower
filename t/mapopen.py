# mapopen.py out.jpg WxH : the map unrolls over a place, frame by frame, both ways; and the small ring while something loads
import asyncio,sys,io
from PIL import Image
from playwright.async_api import async_playwright
async def main():
    out=sys.argv[1];w,h=map(int,sys.argv[2].split('x'));R=[]
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist']);E=[]
        for how in ('open','drop'):
            pg=await (await b.new_context(viewport={'width':w,'height':h})).new_page();pg.on('pageerror',lambda e:E.append(str(e)[:300]));pg.on('console',lambda m:E.append(m.text[:200]) if m.type=='error' and '404' not in m.text else None)
            await pg.add_init_script(path='/home/claude/g/t/vclock.js');await pg.add_init_script("window.MT={SHOT:1,DEV:1,testHook(){MT.box.meta.taught=1;const run=MT.run=MT.newRun('seedB');run.act=1;run.floor=4;run.map=MT.makeMap(run);MT.hud(1);MT.langUp(1);window.RDY=1}}")
            await pg.goto('http://127.0.0.1:8123/',wait_until='load');await pg.wait_for_function('window.RDY',timeout=60000);await pg.evaluate("async()=>{await MT.setScene(MT.sceneFor(MT.run,'enemy'),1,0);MT.stage.bg.dim=.1}");await pg.wait_for_timeout(1200)
            await pg.evaluate("how=>{const g=(new Image());MT.MAPWAY=how;VC.start();MT.toMap(async()=>{MT.mapPick(MT.run)},how==='drop',1)}",how)
            for k in range(30):
                await pg.evaluate('VC.step(40)')
                if k in (3,7,9,11,13,16,20,29):R.append(Image.open(io.BytesIO(await pg.screenshot(type='jpeg',quality=90))))
            await pg.context.close()
        pg=await (await b.new_context(viewport={'width':w,'height':h})).new_page();await pg.add_init_script("window.MT={SHOT:1,DEV:1,testHook(){window.RDY=1}}");await pg.goto('http://127.0.0.1:8123/',wait_until='load');await pg.wait_for_function('window.RDY',timeout=60000)
        await pg.evaluate("()=>{const s=document.createElement('div');s.className='late';s.innerHTML='<i></i>';document.querySelector('#app').append(s)}");await pg.wait_for_timeout(700);R.append(Image.open(io.BytesIO(await pg.screenshot(type='jpeg',quality=90))))
        tw=460;th=round(tw*h/w);n=4;o=Image.new('RGB',(n*(tw+4),-(-len(R)//n)*(th+4)))
        for i,im in enumerate(R):o.paste(im.resize((tw,th)),((i%n)*(tw+4),(i//n)*(th+4)))
        o.save(out,quality=86);print(E[:4],o.size);await b.close()
asyncio.run(main())
