# ways.py WxH : runs every change of scene for real at several health stages and looks for errors, leftovers and strange times
import asyncio,sys
from playwright.async_api import async_playwright
async def main():
    w,h=map(int,(sys.argv[1] if len(sys.argv)>1 else '1280x720').split('x'));init="window.MT={SHOT:1,DEV:1,testHook(){MT.box.meta.taught=1;MT.S.setStart(46,8,4);const run=MT.run=MT.newRun('seedB');run.act=1;run.floor=4;run.map=MT.makeMap(run);MT.hud(1);MT.langUp(1);window.RDY=1}}"
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist']);pg=await (await b.new_context(viewport={'width':w,'height':h})).new_page();E=[]
        pg.on('pageerror',lambda e:E.append(str(e)[:300]));pg.on('console',lambda m:E.append(m.text[:300]) if m.type=='error' else None)
        await pg.add_init_script(init);await pg.goto('http://127.0.0.1:8123/',wait_until='load');await pg.wait_for_function('window.RDY',timeout=60000)
        await pg.evaluate("()=>{const B=window.B=new MT.Battle(MT.run,['egg'],'enemy');B.start()}");await pg.wait_for_timeout(3000);await pg.evaluate("async()=>{B.closeIns&&B.closeIns();const Y=MT.WAYS;for(const k in Y.LOADS){await Y.fetchPic(Y.LOADS[k]);await Y.fetchPic(Y.twin(k))}MT.spd=2}")
        ks=await pg.evaluate("Object.keys(MT.WAYS.WAY)")
        for L in (0,1,3):
            r=await pg.evaluate("async([ks,L])=>{MT.sickAs=L;const o=[];for(const k of ks){if(!L&&(MT.WAYS.SIG[k]||MT.WAYS.HOR.has(k)))continue;const t=performance.now();let built=0;await MT.wipe(async()=>{built=1;await new Promise(r=>setTimeout(r,20))},k==='gate'?'boss':'enemy',{way:[k,k],L});const c=document.querySelector('.cutc');o.push(k+' '+Math.round(performance.now()-t)+(built?'':' NOT BUILT')+(c.style.display!=='none'||MT.wiping||MT.cover?' LEFT':''))}return o}",[ks,L]);print(L,' | '.join(r))
        # what is chosen, by stage and place
        for L in (0,1,2,3):print(L,await pg.evaluate("L=>{const c={};for(let i=0;i<600;i++){const to=['enemy','enemy','event','map','map','shop','rest','chest','elite'][i%9],w=MT.WAYS.pick(to,1+i%3,L),k=MT.WAYS.HOR.has(w[0])?'horror':MT.WAYS.SIG[w[0]]?'signal':'city';c[k]=(c[k]||0)+1}return JSON.stringify(c)}",L))
        print('textures',await pg.evaluate("MT.WAYS.want().join(' ')"));print(list(dict.fromkeys(E))[:6]);await b.close()
asyncio.run(main())
