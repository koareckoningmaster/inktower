# the same moment as in the recording, sampled 6 times a second of game time: a card is played on an enemy
import asyncio,sys,io,json
from playwright.async_api import async_playwright
from PIL import Image
CARD=sys.argv[1] if len(sys.argv)>1 else 'smear';OUT=sys.argv[2] if len(sys.argv)>2 else 'cmp1';ENC=sys.argv[3] if len(sys.argv)>3 else 'egg,wisp';N=int(sys.argv[4]) if len(sys.argv)>4 else 24;ACT=int(sys.argv[5]) if len(sys.argv)>5 else 1;STEP=float(sys.argv[6]) if len(sys.argv)>6 else 167
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader'])
        pg=await (await b.new_context(viewport={'width':1600,'height':900})).new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.add_init_script("window.MT={SHOT:1,testHook(){MT.box.meta.taught=1;MT.S.setStart(46,8,4);const run=MT.run=MT.newRun('seedA');run.act=%d;run.map=MT.makeMap(run);run.floor=3;run.deck=['%s','guard','slash','slash','guard','slash','guard'].map(i=>MT.mkCard(i));MT.S.seal(run);MT.hud(1);MT.langUp(1);window.B=new MT.Battle(run,%s,'enemy');B.start()}}"%(ACT,CARD,json.dumps(ENC.split(','))))
        await pg.goto('http://127.0.0.1:8123/');await pg.wait_for_function("window.B&&B.g&&B.g.ready&&B.g.turn===1",timeout=30000);await pg.wait_for_timeout(900)
        # the game runs on a clock I move by hand, so every picture is exact
        await pg.evaluate("()=>{B.closeIns()}");await pg.wait_for_timeout(500);await pg.evaluate("()=>{MT.spd=.08;MT.stage.scale=.08}")
        await pg.evaluate("()=>{const g=B.g;g.wLeft=0;for(const x of g.hand)x.ask=0;const c=g.hand.find(c=>c.id==='%s')||g.hand[0];const v=B.cv.get(c);window.T0=MT.stage.t;B.go(v,g.E[0])}"%CARD)
        fr=[]
        for i in range(N):
            tgt=i*STEP/1000
            while (await pg.evaluate("()=>MT.stage.t-T0"))<tgt:await pg.wait_for_timeout(25)
            fr.append(Image.open(io.BytesIO(await pg.screenshot(type='jpeg',quality=82))).convert('RGB'))
        W,H=640,360;sh=Image.new('RGB',(W*4,H*((N+3)//4)))
        for i,f in enumerate(fr):sh.paste(f.resize((W,H),Image.LANCZOS),((i%4)*W,(i//4)*H))
        sh.save(OUT+'.jpg',quality=84);print(errs[:3],await pg.evaluate("()=>MT.lastErr"));await b.close()
asyncio.run(main())
