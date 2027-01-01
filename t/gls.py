import asyncio,json
from playwright.async_api import async_playwright
init="window.MT={SHOT:1,DEV:1,testHook(){MT.box.meta.taught=1;MT.S.setStart(46,8,4);const run=MT.run=MT.newRun('seedB');run.act=1;run.map=MT.makeMap(run);MT.hud(1);MT.langUp(1);window.RDY=1}}"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required']);pg=await (await b.new_context(viewport={'width':640,'height':360})).new_page();errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
        await pg.add_init_script(init);await pg.goto('http://127.0.0.1:8123/',wait_until='load');await pg.wait_for_function("window.RDY",timeout=60000)
        await pg.evaluate("MT.stage.on=0;MT.A.unlock();MT.A.music('act1')");await pg.wait_for_timeout(3500)
        r=await pg.evaluate("""async()=>{const A=MT.A,C=A.ctx,n=C.createAnalyser();n.fftSize=2048;A.gx.connect(n);const rms=()=>{const b=new Float32Array(2048);n.getFloatTimeDomainData(b);let s=0;for(const v of b)s+=v*v;return Math.round(20*Math.log10(Math.sqrt(s/2048)+1e-9))};const out={sr:C.sampleRate};
          for(const [k,o] of [['none',{}],['crush',{dur:1.2}],['redux',{dur:1.5,rest:.6}],['skip',{len:.3,n:4}],['chew',{dur:1.2}],['stop',{dur:1,rest:.4}],['rewind',{dur:.6}],['screech',{dur:.7}],['crank',{dur:1.3}],['drop',{dur:.5}]]){if(k!=='none')A.brk({k,...o});const t0=C.currentTime,L=[];while(C.currentTime<t0+2.4){await new Promise(r=>setTimeout(r,140));L.push([+(C.currentTime-t0).toFixed(2),rms()])}out[k]=L.map(x=>x.join(':')).join(' ')}return out}""")
        for k in r:print(k,r[k])
        print(errs[:5]);await b.close()
asyncio.run(main())
