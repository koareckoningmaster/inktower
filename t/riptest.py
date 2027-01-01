# riptest.py out.jpg hp : frames of a fight at low health, and how many parts tear in ten seconds
import asyncio,sys,io
from PIL import Image
from playwright.async_api import async_playwright
FIGHT="window.MT={SHOT:1,DEV:1,testHook(){MT.box.meta.taught=1;MT.S.setStart(46,8,4);const run=MT.run=MT.newRun('seedB');run.act=1;run.floor=7;run.gold=143;run.hp=%s;run.map=MT.makeMap(run);run.deck=['slash','guard','burst','grow','ambush','carve','regret','kindwords','slash','guard','snap','offer'].filter(i=>MT.CARDS[i]).map(i=>MT.mkCard(i));MT.S.seal(run);MT.hud(1);MT.langUp(1);window.RDY=1}}"
async def main():
    out=sys.argv[1];hp=sys.argv[2];w,h=(map(int,sys.argv[3].split('x')) if len(sys.argv)>3 else (1280,720))
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist']);pg=await (await b.new_context(viewport={'width':w,'height':h})).new_page();E=[]
        pg.on('pageerror',lambda e:E.append(str(e)[:300]));pg.on('console',lambda m:E.append(m.text[:200]) if m.type=='error' else None)
        await pg.add_init_script(FIGHT%hp);await pg.goto('http://127.0.0.1:8123/',wait_until='load');await pg.wait_for_function('window.RDY',timeout=60000)
        await pg.evaluate("()=>{const B=window.B=new MT.Battle(MT.run,['egg','water'],'enemy');B.start()}");await pg.wait_for_function('window.B&&B.g&&B.g.ready&&B.g.turn===1',timeout=90000);await pg.wait_for_timeout(1500)
        await pg.evaluate("()=>{B.closeIns();B.g.wLeft=0;B.sync();MT.infect.fetchTo(3);window.CN=0;const o=MT.infect;window.LOG=[]}");await pg.wait_for_timeout(5000)
        R=[];tw=w//2 if w>900 else w
        for i,js in enumerate(["()=>{for(const q of ['.foe.me .bar','.nrg','.end','#top'])MT.infect.rip(document.querySelector(q),1500,.8)}","()=>{const H=MT.infect.hand();H.forEach((e,i)=>i%2||MT.infect.rip(e,1500,.9));MT.infect.jolt(document.querySelector('.nrg'),1500,1)}","()=>{const L=MT.infect;L.loose(3,false)}","()=>{const L=MT.infect;L.loose(3,false);L.loose(3,false)}"]):
            await pg.evaluate(js);await pg.wait_for_timeout(120 if i<2 else 60)
            for k in range(2):
                await pg.wait_for_timeout(90);R.append(Image.open(io.BytesIO(await pg.screenshot(type='jpeg',quality=92))))
            await pg.wait_for_timeout(1700)
        n=2 if w>900 else 4;tw=930 if w>900 else 460;th=round(tw*h/w);o=Image.new('RGB',(n*(tw+4),-(-len(R)//n)*(th+4)))
        for i,im in enumerate(R):o.paste(im.resize((tw,th)),((i%n)*(tw+4),(i//n)*(th+4)))
        o.save(out,quality=86)
        c=await pg.evaluate("()=>new Promise(r=>{let n=0,was=new Set();const t=setInterval(()=>{const a=new Set([...document.querySelectorAll('.bar,.nrg,.end,#top,.pile,.card .fr')].filter(e=>/rip/.test(e.style.filter)));for(const e of a)if(!was.has(e))n++;was=a},30);setTimeout(()=>{clearInterval(t);r(n)},10000)})");print('tears in 10 s:',c,E[:5]);await b.close()
asyncio.run(main())
