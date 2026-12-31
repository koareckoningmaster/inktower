# film.py size out.jpg shots game-ms-per-shot cols job job ... : films moves inside a real fight
#   job: act:enemy[+enemy]:move[:hits]   or  act:enemy:hero:card[:hits]   or act:enemy:die
import asyncio,sys,json,io
from playwright.async_api import async_playwright
from PIL import Image,ImageDraw
SZ={'pc':(1600,900,1),'fhd':(1920,1080,1),'ipad':(1180,820,1),'phone':(390,844,2),'phonel':(844,390,2)}
size,out,n,step,cols=sys.argv[1],sys.argv[2],int(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]);jobs=sys.argv[6:]
async def main():
    w,h,d=SZ[size];rows=[]
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required'])
        for J in jobs:
            q=J.split(':');act,enc,mv=q[0],q[1].split('+'),q[2]
            pg=await (await b.new_context(viewport={'width':w,'height':h},device_scale_factor=d)).new_page();errs=[]
            pg.on('pageerror',lambda e:errs.append(str(e)[:200]));pg.on('console',lambda m:errs.append(m.text[:200]) if m.type=='error' and '404' not in m.text else None)
            hero=mv=='hero';NE=['die'] if mv=='die' else ['run'] if mv=='run' else ([] if hero else ['atk','atk2','cast']);NH=['atk','atk2','atk3','stab','spin','throw','ink','guard','focus'] if hero else ['guard']
            if len(q)>3 and q[-1].startswith('k='):NE=q.pop()[2:].split(',')
            init="window.MT={SHOT:1,testHook(){const NE=%s,NH=%s,P0=MT.Unit.prototype.prep;MT.Unit.prototype.prep=function(...k){return P0.apply(this,k.filter(x=>(this.base.startsWith('hero')?NH:NE).includes(x)))};MT.box.meta.taught=1;MT.S.setStart(46,8,4);const run=MT.run=MT.newRun('seedA');run.act=%s;run.map=MT.makeMap(run);run.floor=3;run.deck=['guard','guard','guard','guard','guard'].map(i=>MT.mkCard(i));MT.S.seal(run);MT.hud(1);MT.langUp(1);window.B=new MT.Battle(run,%s,%s);B.start()}}"%(json.dumps(NE),json.dumps(NH),act,json.dumps(enc),json.dumps('boss' if q[1] in('jangsanbeom','imugi','jeongisu','gumiho','mukwang') else 'enemy'))
            await pg.add_init_script(init);await pg.goto('http://127.0.0.1:8123/');await pg.wait_for_function('window.B&&B.g&&B.g.ready&&B.g.turn===1',timeout=60000)
            await pg.evaluate("()=>{B.closeIns()}")
            try:await pg.wait_for_function("([NE,NH])=>{for(const v of B.vs.values())v.unit.prep(...NE);B.hero.prep(...NH);const need=(u,k)=>!u.cid(k)||u.can(k);return [...B.vs.values()].every(v=>NE.every(k=>need(v.unit,k)))&&NH.every(k=>need(B.hero,k))}",arg=[NE,NH],timeout=60000,polling=300)
            except Exception as e:print('not all loaded',J)
            await pg.wait_for_timeout(500);SP=.12
            await pg.evaluate("(s)=>{MT.spd=s;MT.stage.scale=s}",SP)
            if hero:
                hits=int(q[4]) if len(q)>4 else 1
                a="()=>{const g=B.g,e=g.E[0],c=MT.mkCard(%s);(async()=>{window.T0=performance.now();await B.on_played({c,t:e});const D=MT.def(c);if(D.t==='A')for(let i=0;i<%d;i++){e.hp=Math.max(9,e.hp-9);await B.on_hit({t:e,n:%s,b:0,o:{atk:1,c,i,h:%d}})}else if(MT.val(c,'b')!=null)await B.on_block({n:8});else await B.on_pow({x:e,k:'ink',n:4});await B.back()})()}"%(json.dumps(q[3]),hits,'22' if len(q)>5 else '9',hits)
            elif mv=='die':a="()=>{const e=B.g.E[0];B.on_die({t:e})}"
            elif mv=='run':a="()=>{const e=B.g.E[0];B.on_flee({e})}"
            else:
                hits=int(q[3]) if len(q)>3 else 0
                a="()=>{const g=B.g,e=g.E[0],M=e.def.moves[%s];e.move=%s;e.int={...M,id:%s};g.phase='foe';const H=%d||(typeof M.h==='function'?M.h(g,e):M.h)||1;(async()=>{await B.on_enemyAct({e,m:e.int});if(M.d!=null)for(let i=0;i<H;i++)await B.on_hitMe({e,n:9,b:0,o:{i,h:H}})})()}"%(json.dumps(mv),json.dumps(mv),json.dumps(mv),hits)
            fr=[];t0=await pg.evaluate("()=>MT.stage.t*1000");await pg.evaluate(a);nxt=0
            if mv not in('die','run') :nxt=200 if not hero else 120
            for i in range(n):
                for _ in range(400):
                    t=await pg.evaluate("()=>MT.stage.t*1000")
                    if t-t0>=nxt:break
                    await pg.wait_for_timeout(12)
                fr.append((round(t-t0),Image.open(io.BytesIO(await pg.screenshot(type='jpeg',quality=82))).convert('RGB')));nxt+=step
            L=await pg.evaluate("()=>MT.lastErr");print(J,'errors:',errs[:4],L or '')
            rows.append((J,fr));await pg.context.close()
        await b.close()
    top=.06 if w>h else .10;bot=.78 if w>h else .62;W=1960//cols;H=int(W*h*(bot-top)/w);R=sum((len(f)+cols-1)//cols for _,f in rows);S=Image.new('RGB',(W*cols,R*(H+2)));D=ImageDraw.Draw(S);y=0
    for J,f in rows:
        for i,(t,im) in enumerate(f):
            c=im.crop((0,int(im.height*top),im.width,int(im.height*bot))).resize((W,H),Image.LANCZOS);x=(i%cols)*W;yy=y+(i//cols)*(H+2);S.paste(c,(x,yy));D.text((x+4,yy+3),(J+'  ' if i==0 else '')+str(t),fill=(255,255,140))
        y+=((len(f)+cols-1)//cols)*(H+2)
    S.save(out,quality=86);print(S.size)
asyncio.run(main())
