# two devices sharing one account through a stand-in for the platform's database
import asyncio,json
from playwright.async_api import async_playwright
store={}
FAKE="""
window.claude={use:async n=>{if(n==='db')return {collection:p=>({doc:d=>({get:async()=>{const r=await window.__get(p+'/'+d);return {exists:!!r,metadata:{fromCache:false},data:()=>r}},set:async v=>{await window.__set(p+'/'+d,v)},delete:async()=>{await window.__set(p+'/'+d,null)}})})};if(n==='user')return {id:async()=>'u1'};if(n==='desktop')return {install:{state:async()=>window.__st||'available',request:async()=>'installed',open:async()=>'opened'}};return null},hot:{data:window.__hot||{},snapshot:f=>{window.__snap=f},ready:f=>f(window.__hot||{})}};
"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']);errs=[]
        async def dev(w,h,extra=''):
            c=await b.new_context(viewport={'width':w,'height':h});pg=await c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:errs.append(m.text) if m.type=='error' or 'cloud' in m.text else None)
            async def g(k):return store.get(k)
            async def s(k,v):store[k]=v
            await pg.expose_function('__get',g);await pg.expose_function('__set',s);await pg.add_init_script(extra+FAKE);await pg.goto('http://127.0.0.1:8123/');
            if '__hot' in extra:await pg.wait_for_selector('#map',timeout=20000)
            else:await pg.wait_for_selector('.menu')
            await pg.wait_for_timeout(700);return pg
        A=await dev(1280,720)
        print('A menu:',(await A.locator('.menu').inner_text()).replace('\n',' | '))
        await A.evaluate("()=>{MT.S.setStart(0,0,0);MT.box.meta.taught=1;MT.box.meta.pts=50;for(const i of MT.S.ordB.slice(0,12))MT.S.S.w[i]={b:2,d:MT.S.today+2,n:3,ok:3,s:MT.S.today,t:Date.now()};MT.S.save();const r=MT.newRun('x');r.act=1;r.floor=6;r.at={s:'map'};r.map=MT.makeMap(r);MT.box.run=r;MT.save(1)}")
        await A.wait_for_timeout(9500);k=list(store);print('stored',k,len(json.dumps(store[k[0]])),'bytes')
        B=await dev(390,844);print('B menu:',(await B.locator('.menu').inner_text()).replace('\n',' | ')[:120]);print('B words',await B.evaluate("()=>[Object.keys(MT.S.S.w).length,MT.box.meta.pts]"))
        # both play while apart: B learns 5 new words, A learns 4 others
        await B.evaluate("()=>{for(const i of MT.S.ordB.slice(20,25))MT.S.S.w[i]={b:1,d:MT.S.today+1,n:1,ok:1,t:Date.now()};MT.box.meta.pts=90;MT.S.save();MT.save(1)}")
        await A.evaluate("()=>{for(const i of MT.S.ordB.slice(30,34))MT.S.S.w[i]={b:1,d:MT.S.today+1,n:1,ok:1,t:Date.now()};MT.box.meta.pts=70;MT.S.save();MT.save(1)}")
        await A.wait_for_timeout(10500)
        await A.evaluate("()=>{MT.save(1)}");await B.evaluate("()=>{MT.save(1)}");await A.wait_for_timeout(10500)
        await A.evaluate("()=>{MT.save(1)}");await A.wait_for_timeout(9500)
        for n,x in (('A',A),('B',B)):print(n,'now',await x.evaluate("()=>[Object.keys(MT.S.S.w).length,MT.box.meta.pts]"))
        # reload both: everything together
        for n,x in (('A',A),('B',B)):
            await x.reload();await x.wait_for_selector('.menu');await x.wait_for_timeout(900);print(n,'reloaded',await x.evaluate("()=>[Object.keys(MT.S.S.w).length,MT.box.meta.pts,!!MT.box.run]"))
        # an update arrives in the middle of a climb
        await A.context.add_init_script("if(sessionStorage.up1){window.claude.hot.ready=f=>f({climbing:true})}");await A.evaluate("()=>{sessionStorage.up1=1}");await A.reload();await A.wait_for_selector('#map',timeout=20000);await A.wait_for_timeout(800);print('after an update:',await A.evaluate("()=>[!!MT.run,MT.run&&MT.run.floor,document.querySelector('#map')?'on the map':'?',window.__snap&&JSON.stringify(window.__snap())]"));await A.evaluate("()=>{sessionStorage.clear();MT.quit()}");await A.wait_for_timeout(1200)
        # erase on A, open B
        await A.evaluate("async()=>{localStorage.removeItem('muktap.v1');await MT.cloudWipe()}");await A.reload();await A.wait_for_selector('.menu');await A.wait_for_timeout(900);print('A erased',await A.evaluate("()=>[Object.keys(MT.S.S.w).length,!!MT.box.run]"))
        await B.reload();await B.wait_for_selector('.menu');await B.wait_for_timeout(1200);print('B after erase',await B.evaluate("()=>[Object.keys(MT.S.S.w).length,!!MT.box.run]"))
        print('errors',errs[:6]);await b.close()
asyncio.run(main())
