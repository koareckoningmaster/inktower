# sick.py WxH hp n ms out : a fight at one health, n pictures ms apart, each with the strength of every overlay
import asyncio,sys
from playwright.async_api import async_playwright
async def main():
    w,h=map(int,sys.argv[1].split('x'));hp=int(sys.argv[2]);n=int(sys.argv[3]);ms=int(sys.argv[4]);out=sys.argv[5]
    init="window.MT={SHOT:1,DEV:1,testHook(){MT.box.meta.taught=1;MT.S.setStart(46,8,4);const run=MT.run=MT.newRun('seedB');run.act=1;run.floor=7;run.gold=143;run.map=MT.makeMap(run);for(const i of ['cloth','coral','abacus'])if(MT.RELICS[i])MT.gainRelic(run,i,1);run.deck=['slash','guard','burst','grow','ambush','carve','regret','kindwords'].filter(i=>MT.CARDS[i]).map(i=>MT.mkCard(i));MT.addPotion(run,Object.keys(MT.POTIONS)[1]);MT.S.seal(run);MT.hud(1);MT.langUp(1);window.RDY=1}}"
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required']);mob=w<h
        c=await b.new_context(viewport={'width':w,'height':h},has_touch=mob,is_mobile=mob,device_scale_factor=2 if w<600 else 1);pg=await c.new_page();E=[]
        pg.on('pageerror',lambda e:E.append(str(e)[:400]));pg.on('console',lambda m:E.append(m.text[:300]) if m.type=='error' else None)
        await pg.add_init_script(init);await pg.goto('http://127.0.0.1:8123/',wait_until='load');await pg.wait_for_function('window.RDY',timeout=60000)
        await pg.evaluate("()=>{const B=window.B=new MT.Battle(MT.run,['egg','water'],'enemy');B.start()}");await pg.wait_for_function('window.B&&B.g&&B.g.ready&&B.g.turn===1',timeout=60000);await pg.wait_for_timeout(1500);await pg.evaluate("B.closeIns();B.g.wLeft=0;B.sync()")
        await pg.evaluate("h=>{MT.run.hp=Math.min(70,h+20);B.sync()}",hp);await pg.wait_for_timeout(1500);await pg.evaluate("h=>{MT.run.hp=h;B.sync()}",hp);await pg.wait_for_timeout(2500)
        for i in range(n):
            await pg.wait_for_timeout(ms);print(await pg.evaluate("[...document.querySelectorAll('.zl')].map(z=>(z.className+' '+(z.parentNode.className||z.parentNode.id)).slice(0,34)+' '+(+getComputedStyle(z).opacity).toFixed(2)+' hold '+z.zs+' '+(getComputedStyle(z).borderImageSource+getComputedStyle(z).backgroundImage).replace(/.*ui\\//,'').slice(0,16)).join(' | ')"));await pg.screenshot(path=f'{out}_{i}.jpg',type='jpeg',quality=92)
        print(E[:8]);await b.close()
asyncio.run(main())
