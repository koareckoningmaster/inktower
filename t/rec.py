import asyncio,sys,json,base64,subprocess
from playwright.async_api import async_playwright
# rec.py out.wav act foes kind secs : plays a fight by itself and records what comes out of the speakers, music and effects apart
out,act,foes,kind,secs=sys.argv[1],int(sys.argv[2]),sys.argv[3].split(','),sys.argv[4],float(sys.argv[5])
init="window.MT={SHOT:1,VEXT:'.webm',testHook(){MT.box.meta.taught=1;MT.S.setStart(46,8,4);const run=MT.run=MT.newRun('seedB');run.act=%d;run.map=MT.makeMap(run);run.floor=7;run.deck=['slash','guard','smear','grind','ambush','carve','burst','slash','guard','stab'].filter(i=>MT.CARDS[i]).map(i=>MT.mkCard(i));MT.S.seal(run);MT.hud(1);MT.langUp(1);window.GO=()=>{window.B=new MT.Battle(run,%s,'%s');B.start()}}}"%(act,json.dumps(foes),kind)
REC="""()=>{const A=MT.A,C=A.ctx;window.R={L:[],n:0};const mk=(src,name)=>{const d=C.createMediaStreamDestination();src.connect(d);const m=new MediaRecorder(d.stream,{mimeType:'audio/webm;codecs=opus',audioBitsPerSecond:128000});const ch=[];m.ondataavailable=e=>ch.push(e.data);R[name]=()=>new Promise(ok=>{m.onstop=async()=>{const b=new Blob(ch);const a=new Uint8Array(await b.arrayBuffer());let s='';for(let i=0;i<a.length;i+=8192)s+=String.fromCharCode(...a.subarray(i,i+8192));ok(btoa(s))};m.stop()});m.start(500)};mk(A.lim||A.master,'all');mk(A.gD,'music');mk(A.gS,'fx');window.FX=[];const o=A.fx;A.fx=(n,q)=>{FX.push([Math.round(performance.now()-window.T0),n,(q&&q.v)||1]);return o(n,q)};window.T0=performance.now()}"""
PLAY="""()=>{const g=window.B&&B.g;if(!g)return '';if(g.over)return 'over';if(!g.ready||g.phase!=='me'||B.busy||window.PB)return '';const c=g.hand.find(c=>g.can(c)==='ok'&&MT.CARDS[c.id].t!=='X');window.PB=1;setTimeout(()=>{window.PB=0},900);if(B.closeIns)B.closeIns();g.wLeft=0;if(c){g.play(c,g.alive()[0]);return c.id}B.end();return 'end'}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required']);pg=await (await b.new_context(viewport={'width':960,'height':540})).new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('requestfailed',lambda r:errs.append('REQ '+r.url[-50:]));pg.on('response',lambda r:errs.append(str(r.status)+' '+r.url[-50:]) if r.status>=400 and 'mp4' not in r.url else None)
        await pg.add_init_script(init);await pg.goto('http://127.0.0.1:8123/',wait_until='load');await pg.wait_for_timeout(4000);print(errs[:3],await pg.evaluate('()=>[typeof GO,MT.lastErr||null,Object.keys(MT).length]'));await pg.wait_for_function('()=>!!window.GO',timeout=15000);await pg.mouse.click(5,300);await pg.wait_for_timeout(2500)
        print('state',await pg.evaluate("()=>({ctx:MT.A.ctx.state,sr:MT.A.ctx.sampleRate,loaded:Object.values(MT.A.sfxB||{}).filter(l=>l.length).length,of:Object.keys(MT.A.sfxI).length,vol:MT.A.vol})"))
        await pg.evaluate(REC);await pg.evaluate("k=>{MT.A.music(k);MT.A.amb('act%d')}"%act,'boss' if kind=='boss' else 'act%d'%act);await pg.wait_for_timeout(1500);await pg.evaluate('()=>GO()');t=0
        while t<secs*1000:
            r=await pg.evaluate(PLAY);await pg.wait_for_timeout(250);t+=250
            if r=='over':break
        for n in('all','music','fx'):
            d=await pg.evaluate("()=>R.%s()"%n);open('/tmp/%s_%s.webm'%(out,n),'wb').write(base64.b64decode(d))
        fx=await pg.evaluate('()=>FX');json.dump(fx,open('/tmp/%s_fx.json'%out,'w'));print('played',len(fx),'names',sorted(set(f[1] for f in fx)));print('unpacked takes',await pg.evaluate("()=>Object.values(MT.A.sfxB).reduce((a,l)=>a+l.length,0)"),'songs',await pg.evaluate("()=>MT.A.hist"));print('errors',errs[:6],await pg.evaluate('MT.lastErr||null'));await b.close()
asyncio.run(main())
