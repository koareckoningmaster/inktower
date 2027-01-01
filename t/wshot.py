# wshot.py out.jpg WxH way[:tint[:level]] ... : every way from one place to the next, at a few moments of covering and opening, over a real fight
import asyncio,sys,io
from PIL import Image
from playwright.async_api import async_playwright
TS=tuple(float(x) for x in __import__("os").environ.get("TS",".3,.55,.8").split(","))
async def main():
    out=sys.argv[1];w,h=map(int,sys.argv[2].split('x'));W=sys.argv[3:];init="window.MT={SHOT:1,DEV:1,testHook(){MT.box.meta.taught=1;MT.S.setStart(46,8,4);const run=MT.run=MT.newRun('seedB');run.act=1;run.floor=4;run.map=MT.makeMap(run);MT.hud(1);MT.langUp(1);window.RDY=1}}"
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist']);pg=await (await b.new_context(viewport={'width':w,'height':h})).new_page();E=[]
        pg.on('pageerror',lambda e:E.append(str(e)[:300]));pg.on('console',lambda m:E.append(m.text[:200]) if m.type=='error' else None)
        await pg.add_init_script(init);await pg.goto('http://127.0.0.1:8123/',wait_until='load');await pg.wait_for_function('window.RDY',timeout=60000)
        await pg.evaluate("()=>{const B=window.B=new MT.Battle(MT.run,['egg'],'enemy');B.start()}");await pg.wait_for_timeout(3500);await pg.evaluate("B.closeIns&&B.closeIns()");R=[];tw=470;th=round(tw*h/w)
        for x in W:
            k,to,lv=(x.split(':')+['',''])[:3];lv=int(lv or 0);await pg.evaluate("async([k,l])=>{const Y=MT.WAYS;await Y.fetchPic(Y.LOADS[k]);if(l){await Y.fetchPic(Y.twin(k));for(const f of ['tr_eyes','tr_maw','tr_veins','tr_mist_X'])await Y.fetchPic(f)}MT.sickAs=l}",[k,lv]);await pg.evaluate('window.K=null;window.KK=null')
            for d,ts in ((0,TS),(1,(.35,))):
                for t in ts:
                    await pg.evaluate("([k,d,t,to,l])=>{window.K=window.KK===k&&d===window.KD?window.K:{c:[.5,.5],sd:.37,T0:1.2};window.KK=k;window.KD=d;if(k==='climb'){K.dist=MT.H*(.6+t*3);K.fade=Math.min(1,t*2)}MT.WAYS.frame(k,d,t,K,to,l)}",[k,d,t,to,lv]);R.append(Image.open(io.BytesIO(await pg.screenshot(type='jpeg',quality=88))).resize((tw,th)))
        n=4;S=Image.new('RGB',(n*(tw+4),-(-len(R)//n)*(th+4)))
        for i,im in enumerate(R):S.paste(im,((i%n)*(tw+4),(i//n)*(th+4)))
        S.save(out,quality=86);print(E[:5],S.size);await b.close()
asyncio.run(main())
