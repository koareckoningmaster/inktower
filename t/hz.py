# hz.py out WxH enc act "hp:wait,wait;hp:wait" [js] : a fight at several health levels, pictures after each wait. The question is closed first
import asyncio,sys
from playwright.async_api import async_playwright
async def main():
    out=sys.argv[1];w,h=map(int,sys.argv[2].split('x'));enc=sys.argv[3].split(',');act=int(sys.argv[4]);js=sys.argv[6] if len(sys.argv)>6 else ''
    init="window.MT={SHOT:1,DEV:1,testHook(){MT.box.meta.taught=1;MT.S.setStart(46,8,4);const run=MT.run=MT.newRun('seedB');run.act=%d;run.floor=7;run.gold=143;run.map=MT.makeMap(run);for(const i of ['cloth','coral','abacus'])if(MT.RELICS[i])MT.gainRelic(run,i,1);run.deck=['slash','guard','burst','grow','ambush','carve','regret','kindwords'].filter(i=>MT.CARDS[i]).map(i=>MT.mkCard(i));MT.addPotion(run,Object.keys(MT.POTIONS)[1]);MT.S.seal(run);MT.hud(1);MT.langUp(1);window.RDY=1}}"%act
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required']);mob=w<h
        c=await b.new_context(viewport={'width':w,'height':h},has_touch=mob,is_mobile=mob,device_scale_factor=2 if w<600 else 1);pg=await c.new_page();E=[]
        pg.on('pageerror',lambda e:E.append(str(e)[:400]));pg.on('console',lambda m:E.append(m.text[:300]) if m.type=='error' else None);pg.on('response',lambda r:E.append(f'{r.status} {r.url[-60:]}') if r.status>=400 else None)
        await pg.add_init_script(init);await pg.goto('http://127.0.0.1:8123/',wait_until='load');await pg.wait_for_function('window.RDY',timeout=60000)
        await pg.evaluate("([enc,kind])=>{const B=window.B=new MT.Battle(MT.run,enc,kind);B.start()}",[enc,'enemy']);await pg.wait_for_function('window.B&&B.g&&B.g.ready&&B.g.turn===1',timeout=60000);await pg.wait_for_timeout(2000);await pg.evaluate("B.closeIns();B.g.wLeft=0;B.sync()");n=0
        for part in sys.argv[5].split(';'):
            hp,ws=part.split(':');await pg.evaluate("h=>{MT.run.hp=h;B.sync()}",int(hp))
            if js:await pg.evaluate(js)
            for x in ws.split(','):
                await pg.wait_for_timeout(int(x));await pg.screenshot(path=f'{out}_{n}.jpg',type='jpeg',quality=90);n+=1
        print(E[:8]);print(await pg.evaluate("JSON.stringify({sick:MT.sick(),fps:Math.round(MT.stage.fps),zb:MT.infect.live().map(([p,E])=>[p.n,...E.map(e=>e.zb||'')])})"));await b.close()
asyncio.run(main())
