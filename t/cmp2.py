# a few exact moments, large: cmp2.py out card enemies act kind "t1,t2,..." "x0,y0,x1,y1" [extra js run before]
import asyncio,sys,io,json
from playwright.async_api import async_playwright
from PIL import Image
OUT,CARD,ENC,ACT,KIND,TS,CROP=sys.argv[1:8];PRE=sys.argv[8] if len(sys.argv)>8 else '';SIZE=sys.argv[9] if len(sys.argv)>9 else 'pc';COLS=int(sys.argv[10]) if len(sys.argv)>10 else 3
W0,H0={'pc':(1600,900),'phone':(390,844),'ipad':(1180,820)}[SIZE];TS=[float(x) for x in TS.split(',')];CROP=[int(x) for x in CROP.split(',')]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader'])
        pg=await (await b.new_context(viewport={'width':W0,'height':H0},device_scale_factor=2 if SIZE=='phone' else 1,has_touch=SIZE!='pc')).new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
        deck=[CARD]+['guard','slash','slash','guard']
        await pg.add_init_script("window.MT={SHOT:1,testHook(){MT.box.meta.taught=1;MT.S.setStart(46,8,4);const run=MT.run=MT.newRun('seedA');run.act=%s;run.map=MT.makeMap(run);run.floor=3;run.deck=%s.map(i=>MT.mkCard(i));MT.S.seal(run);MT.hud(1);MT.langUp(1);window.B=new MT.Battle(run,%s,'%s');B.start()}}"%(ACT,json.dumps(deck),json.dumps(ENC.split(',')),KIND))
        await pg.goto('http://127.0.0.1:8123/');await pg.wait_for_function("window.B&&B.g&&B.g.ready&&B.g.turn===1",timeout=40000);await pg.wait_for_timeout(1400)
        await pg.evaluate("()=>{B.closeIns()}");await pg.wait_for_timeout(400);await pg.evaluate("()=>{MT.spd=.06;MT.stage.scale=.06}")
        if PRE.startswith('!'):await pg.evaluate("()=>{const g=B.g;window.T0=MT.stage.t;%s}"%PRE[1:])
        else:await pg.evaluate("()=>{const g=B.g;g.wLeft=0;g.en=9;%s;for(const x of g.hand)x.ask=0;const c=g.hand.find(c=>c.id==='%s')||g.hand[0];const v=B.cv.get(c);window.T0=MT.stage.t;B.go(v,g.needsTarget(c)?g.E[0]:null)}"%(PRE,CARD))
        fr=[]
        for t in TS:
            for _ in range(4000):
                if (await pg.evaluate("()=>MT.stage.t-T0"))>=t:break
                await pg.wait_for_timeout(18)
            fr.append(Image.open(io.BytesIO(await pg.screenshot(type='jpeg',quality=86))).convert('RGB').crop(tuple(CROP)))
        w=1980//COLS;h=int(w*fr[0].height/fr[0].width);sh=Image.new('RGB',(w*COLS,h*((len(fr)+COLS-1)//COLS)))
        for i,f in enumerate(fr):sh.paste(f.resize((w,h),Image.LANCZOS),((i%COLS)*w,(i//COLS)*h))
        sh.save(OUT+'.jpg',quality=86);print(sh.size,errs[:4],await pg.evaluate("()=>MT.lastErr"));await b.close()
asyncio.run(main())
