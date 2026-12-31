import asyncio,json,urllib.request
from playwright.async_api import async_playwright
U='http://127.0.0.1:8130/';S='http://127.0.0.1:8131/'
KEY='github_pat_TESTONLY'+'a1B2c3D4e5'*5
def get(p):return json.loads(urllib.request.urlopen(S+p).read())
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']);errs=[]
        async def dev(w,h,extra='',sw='block'):
            c=await b.new_context(viewport={'width':w,'height':h},has_touch=w<700,service_workers=sw);pg=await c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
            await pg.add_init_script("localStorage.setItem('muktap.sync.api','"+S[:-1]+"');"+extra);await pg.goto(U);await pg.wait_for_selector('.menu');await pg.wait_for_timeout(600);return pg
        st="()=>[Object.keys(MT.S.S.w).length,MT.box.meta.pts||0,MT.box.meta.runs||0,MT.box.run?MT.box.run.act+'-'+MT.box.run.floor:'no climb',MT.S.logOf('q'),MT.box.set.name]"
        A=await dev(1280,720,"localStorage.setItem('tpbsync.tok','"+KEY+"');localStorage.setItem('topikG125','[0,1,2]');localStorage.setItem('topikL3','[\"l12\"]');localStorage.setItem('topikMet',JSON.stringify({'가격':{d:'x'},'결과':{d:'y'}}));")
        print('topik found',await A.evaluate("()=>MT.topik()"))
        await A.evaluate("()=>{MT.S.setStart(0,0,0);console.log(1);window.BR=MT.bringTopik();MT.box.meta.taught=1;MT.set('name','김하늘');MT.earn('pts',50);MT.earn('runs',1);for(const i of MT.S.ordB.slice(0,12))MT.S.S.w[i]={b:2,d:MT.S.today+2,n:3,ok:3,s:MT.S.today,t:Date.now()};MT.S.log('q',10);MT.S.log('ok',8);MT.S.save();const r=MT.newRun('x');r.act=1;r.floor=6;r.at={s:'map'};r.map=MT.makeMap(r);MT.run=r;MT.saveRun();MT.run=null;MT.save(1);MT.title()}")
        print('brought',await A.evaluate("()=>[window.BR,MT.S.S.set.g0,MT.S.S.set.u0]"))
        await A.evaluate("()=>MT.openCloud()");await A.wait_for_timeout(500);await A.screenshot(path='cl_a1.png')
        await A.get_by_text('TOPIK 앱의 열쇠 쓰기').click();await A.wait_for_timeout(1500);await A.screenshot(path='cl_a2.png')
        d=get('_dump');print('gists',{k:(v['description'],v['public'],list(v['files'])) for k,v in d['g'].items()},'key in file:',KEY in json.dumps(d['g']))
        print('A',await A.evaluate(st))
        B=await dev(390,844)
        await B.evaluate("()=>MT.openCloud()");await B.wait_for_timeout(400);await B.screenshot(path='cl_b1.png')
        await B.fill('.ctok','hello');await B.get_by_text('연결하기').click();await B.wait_for_timeout(300);print('bad key:',await B.locator('.cmsg').inner_text())
        await B.fill('.ctok',' '+KEY+'\n');await B.get_by_text('연결하기').click();await B.wait_for_timeout(1500);await B.screenshot(path='cl_b2.png');print('B',await B.evaluate(st));print('B menu:',(await B.locator('.menu').inner_text()).replace('\n',' | ')[:140])
        # both play while apart
        await B.evaluate("()=>{for(const i of MT.S.ordB.slice(20,25))MT.S.S.w[i]={b:1,d:MT.S.today+1,n:1,ok:1,t:Date.now()};MT.earn('pts',30);MT.S.log('q',5);const r=MT.box.run;r.floor=9;MT.run=r;MT.saveRun();MT.run=null;MT.save(1)}")
        await A.evaluate("()=>{for(const i of MT.S.ordB.slice(30,34))MT.S.S.w[i]={b:1,d:MT.S.today+1,n:1,ok:1,t:Date.now()};MT.earn('pts',7);MT.S.log('q',3);MT.S.save();MT.save(1)}")
        for x in (A,B,A,B):await x.evaluate("()=>MT.C.sync()");await x.wait_for_timeout(300)
        print('A after',await A.evaluate(st));print('B after',await B.evaluate(st));print('A menu:',(await A.locator('.menu').inner_text()).replace('\n',' | ')[:140])
        # the same word answered on both: the later one stands
        await A.evaluate("()=>{const i=MT.S.ordB[0];MT.S.S.w[i]={b:0,d:1,n:9,ok:1,t:Date.now()+5000};MT.S.save();MT.save(1)}")
        for x in (A,B):await x.evaluate("()=>MT.C.sync()")
        print('same word on B',await B.evaluate("()=>MT.S.S.w[MT.S.ordB[0]].n"))
        # reload B: nothing doubles
        await B.reload();await B.wait_for_selector('.menu');await B.wait_for_timeout(1500);print('B reloaded',await B.evaluate(st))
        # a save on its own reaches the other side within half a minute
        await A.evaluate("()=>{MT.S.log('q',1);MT.S.save()}");await A.wait_for_timeout(23000);await B.evaluate("()=>MT.C.sync()");print('B hears by itself',await B.evaluate(st))
        # no internet, a dead key, too many requests
        for m in ('slow','401','403','ok'):
            get('_mode/'+m);await A.evaluate("()=>{MT.S.log('zz',1);MT.S.save();MT.save(1)}");await A.evaluate("()=>MT.C.sync()");print(m,'->',await A.evaluate("()=>JSON.parse(localStorage['muktap.sync.st']).err"))
        # erase on A
        await A.evaluate("()=>MT.C.wipe()");await A.reload();await A.wait_for_selector('.menu');await A.wait_for_timeout(1500);print('A erased',await A.evaluate(st))
        await B.evaluate("()=>MT.C.sync()");await B.wait_for_timeout(500);print('B after erase',await B.evaluate(st));await B.evaluate("()=>{MT.earn('pts',4);MT.S.log('q',2);MT.S.save();MT.save(1)}");await B.evaluate("()=>MT.C.sync()");await A.evaluate("()=>MT.C.sync()");print('A then',await A.evaluate(st))
        # a new third device joins later: old erased files stay out
        C=await dev(1180,820);await C.evaluate("k=>MT.C.connect(k)",KEY);print('C',await C.evaluate(st))
        # disconnect keeps progress here
        await C.evaluate("()=>MT.C.off()");print('C off',await C.evaluate("()=>[MT.C.on(),Object.keys(localStorage)]"));print('requests',len(get('_dump')['log']))
        print('errors',[e for e in errs if '401' not in e and '403' not in e][:6]);await b.close()
asyncio.run(main())
