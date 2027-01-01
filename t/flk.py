# flk.py out.jpg : every interface overlay at both strengths, held still at its strongest moment
import asyncio,sys,io
from PIL import Image
from playwright.async_api import async_playwright
FIGHT="window.MT={SHOT:1,DEV:1,testHook(){MT.box.meta.taught=1;MT.S.setStart(46,8,4);const run=MT.run=MT.newRun('seedB');run.act=1;run.floor=7;run.gold=143;run.hp=26;run.map=MT.makeMap(run);run.deck=['slash','guard','burst','grow','ambush','carve','regret','kindwords','slash','guard','snap','offer'].filter(i=>MT.CARDS[i]).map(i=>MT.mkCard(i));MT.S.seal(run);MT.hud(1);MT.langUp(1);window.RDY=1}}"
async def main():
    out=sys.argv[1];w,h=(map(int,sys.argv[2].split('x')) if len(sys.argv)>2 else (1280,720))
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist']);pg=await (await b.new_context(viewport={'width':w,'height':h})).new_page();E=[]
        pg.on('pageerror',lambda e:E.append(str(e)[:300]));pg.on('console',lambda m:E.append(m.text[:200]) if m.type=='error' else None)
        await pg.add_init_script(FIGHT);await pg.goto('http://127.0.0.1:8123/',wait_until='load');await pg.wait_for_function('window.RDY',timeout=60000)
        await pg.evaluate("()=>{const B=window.B=new MT.Battle(MT.run,['egg','water'],'enemy');B.start()}");await pg.wait_for_function('window.B&&B.g&&B.g.ready&&B.g.turn===1',timeout=90000);await pg.wait_for_timeout(1500)
        await pg.evaluate("()=>{B.closeIns();MT.infect.fetchTo(3);MT.sickAs=0;window.Q=(L,k)=>{const I=MT.infect,o=[];for(const [p,E] of I.parts.map(p=>[p,[...document.querySelectorAll(p.q)]]))for(const e of E){const v=p[L][k%p[L].length];o.push([p.n,v,I.flick(p,e,L,{ms:9000,now:1,n:0,v,top:window.TOP||0})])}I.hand().forEach((c,i)=>I.card(c,L,{ms:9000,now:1,n:0}));for(const z of document.querySelectorAll('z-l'))for(const a of z.getAnimations()){a.currentTime=9000*.38;a.pause()}return o}}");await pg.wait_for_timeout(5000)
        for k in range(3):await pg.evaluate("k=>{Q(2,k);Q(3,k)}",k);await pg.wait_for_timeout(900)
        R=[]
        for L in (2,3):
            for k in range(2):
                r=await pg.evaluate("([L,k])=>Q(L,k)",[L,k]);print(L,k,[x for x in r if not x[2]],len(r));await pg.wait_for_timeout(250);R.append(Image.open(io.BytesIO(await pg.screenshot(type='jpeg',quality=92))))
        o=Image.new('RGB',(2*R[0].width+4,2*R[0].height+4))
        for i,im in enumerate(R):o.paste(im,((i%2)*(im.width+4),(i//2)*(im.height+4)))
        o.save(out,quality=86);print(E[:4],o.size);await b.close()
asyncio.run(main())
