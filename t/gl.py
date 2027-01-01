# gl.py out.jpg act foe kinds... : every kind of glitch on a real fight, one picture each, and what the song does meanwhile
import asyncio,sys,io,json
from playwright.async_api import async_playwright
from PIL import Image,ImageDraw
out,act,foe=sys.argv[1],int(sys.argv[2]),sys.argv[3];kinds=sys.argv[4:] or ['strip','tape','block','gone','twice','redux'];W,H=1280,720
init="window.MT={SHOT:1,DEV:1,VEXT:'.webm',testHook(){MT.box.meta.taught=1;MT.S.setStart(46,8,4);const run=MT.run=MT.newRun('seedB');run.act=%d;run.map=MT.makeMap(run);run.floor=7;run.gold=143;run.hp=49;run.deck=['slash','guard','smear','grind','ambush','carve','burst'].filter(i=>MT.CARDS[i]).map(i=>MT.mkCard(i));MT.S.seal(run);MT.hud(1);MT.langUp(1);window.B=new MT.Battle(run,['%s'],'%s');B.start()}}"%(act,foe,'boss' if foe in('jangsanbeom','imugi','jeongisu','gumiho','mukwang') else 'enemy')
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport={'width':W,'height':H});pg=await c.new_page();errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
        await pg.add_init_script(init);await pg.goto('http://127.0.0.1:8123/',wait_until='load');await pg.wait_for_function("window.B&&B.g&&B.g.ready&&B.g.turn===1",timeout=60000);await pg.wait_for_timeout(1500)
        await pg.evaluate("MT.A.unlock();MT.A.music('act%d')"%act);await pg.wait_for_timeout(2500)
        await pg.evaluate("(()=>{const A=MT.A,n=A.ctx.createAnalyser();n.fftSize=2048;(A.gx||A.gD).connect(n);window.RMS=()=>{const b=new Float32Array(2048);n.getFloatTimeDomainData(b);let s=0;for(const v of b)s+=v*v;return +(20*Math.log10(Math.sqrt(s/2048)+1e-9)).toFixed(1)}})()")
        print('worklet',await pg.evaluate("!!MT.A.gx"),'state',await pg.evaluate("MT.A.ctx.state"),'beat',await pg.evaluate("JSON.stringify(MT.A.beat())"),'level',await pg.evaluate("RMS()"))
        F=[]
        for k in kinds:
            U="[...B.vs.values()][0].unit"
            if k=='redux':
                for q in (.25,.5,.75,.95):
                    await pg.evaluate("(q)=>{const S=MT.stage;S.gz=[];S.tear('redux',()=>[0,0,S.W,S.H],{ms:60000});S.gz[0].t0-=60000*q}",q);await pg.wait_for_timeout(500);F.append((f'redux {q}',Image.open(io.BytesIO(await pg.screenshot(type='jpeg',quality=85))).convert('RGB')))
                await pg.evaluate("MT.stage.gz=[];MT.redux(1500,1)");L=await pg.evaluate("new Promise(ok=>{const L=[],t=performance.now(),i=setInterval(()=>{const d=performance.now()-t;L.push([Math.round(d),RMS()]);if(d>2400){clearInterval(i);ok(L)}},150)})");print('collapse',L)
                await pg.wait_for_timeout(700);print('held level',await pg.evaluate("RMS()"));await pg.evaluate("MT.back()");await pg.wait_for_timeout(200);print('back level',await pg.evaluate("RMS()"));continue
            # freeze the picture in the middle of the glitch: long duration, one shot
            await pg.evaluate("(k)=>{const S=MT.stage,U=%s;window.SP=null;S.gz=[];const n={strip:3,tape:1,block:9,gone:3,twice:1}[k];S.tear(k,(()=>{const m=U.dim(U.base),w=Math.max(m.w,m.h*.55),h=m.h,X=U.x+U.ox,Y=U.y+U.oy;return k==='strip'?[X-w*.1,Y-h*1.02,w*.95,h*.8]:k==='tape'?[X-w*.8,Y-h*.72,w*1.6,h*.2]:k==='gone'?[X-w*.62,Y-h*.6,w*1.24,h*.055]:k==='block'?[X-w*.55,Y-h*1.04,w*1.1,h*.66]:[X-w*.75,Y-h*1.05,w*1.5,h*1.08]})(),{ms:2400,n})}"%U,k)
            await pg.wait_for_timeout(1100);im=Image.open(io.BytesIO(await pg.screenshot(type='jpeg',quality=85))).convert('RGB');F.append((k,im));await pg.wait_for_timeout(1500)
        w=640;h=360;C=3;R=-(-len(F)//C);S=Image.new('RGB',(C*w,R*h));D=ImageDraw.Draw(S)
        for i,(n,im) in enumerate(F):S.paste(im.resize((w,h),Image.LANCZOS),((i%C)*w,(i//C)*h));D.text(((i%C)*w+4,(i//C)*h+3),n,fill=(255,255,80))
        S.save(out,quality=88);print('errors',errs[:6],await pg.evaluate('MT.lastErr||null'));await b.close()
asyncio.run(main())
