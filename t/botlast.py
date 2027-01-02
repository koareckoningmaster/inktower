# a robot plays the whole last fight with the real song: python3 botlast.py size name seconds gl
import asyncio,sys,json,re,time
from playwright.async_api import async_playwright
SZ={'pc':(1280,720,1),'ipad':(1180,820,1),'ipadp':(820,1180,1),'phone':(390,844,1),'phonel':(844,390,1)}
k,out,secs,gl=sys.argv[1],sys.argv[2],float(sys.argv[3]),sys.argv[4]
src=open('/home/claude/g/t/auto.py').read();BOT=src[src.index('BOT=r"""')+8:src.index('"""\nasync def main')]
INIT="window.MT={testHook(){MT.sickAs=null;MT.box.set.gl=%s;MT.box.meta.taught=1;MT.S.setStart(46,8,4);const run=MT.run=MT.newRun('seedA');run.act=3;run.map=MT.makeMap(run);run.floor=3;run.maxHp=900;run.hp=900;run.deck=['slash','guard','slash','grind','guard','slash','burst','carve','slash','sever'].filter(i=>MT.CARDS[i]).map(i=>MT.mkCard(i));MT.S.seal(run);MT.hud(1);MT.langUp(1);window.GO=()=>{MT.A.unlock();MT.A.music('final');window.B=new MT.Battle(run,['mukwang'],'boss');B.start().then(r=>{window.RES=r})}}}"%gl
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required'])
        w,h,d=SZ[k];pg=await (await b.new_context(viewport={'width':w,'height':h},device_scale_factor=d)).new_page();er=[];pg.on('pageerror',lambda e:er.append('PAGE '+str(e)[:300]+(e.stack or '')[:400]));pg.on('console',lambda m:er.append(m.text[:300]) if m.type=='error' and '404' not in m.text else None)
        await pg.add_init_script(INIT);await pg.goto('http://127.0.0.1:8123/');await pg.wait_for_function('!!window.GO',timeout=60000);await pg.evaluate("()=>GO()");await pg.wait_for_function('window.B&&B.g&&B.g.ready&&B.g.turn===1',timeout=90000)
        await pg.evaluate(BOT+"""
          /* he hits four times as hard, so that the fight is over in time */
          const H=MT.Fight.prototype.hurt;MT.Fight.prototype.hurt=function(t,n,o){return H.call(this,t,t&&t.def&&t.def.final?n*4:n,o)};
          window.EV=[];const say=x=>{if(EV.length<300)EV.push([Math.round(performance.now()/100)/10,x])};let st='';
          setInterval(()=>{try{BOT.step()}catch(e){say('bot '+e.message)}},420);
          setInterval(()=>{const S=MT.stage,v=[...B.vs.values()][0],s=[S.film?'FILM':'',S.fail?'FAIL':'',MT.words.own?'SAY '+MT.words.own.k:'',MT.words.line&&!MT.words.line.own?'LINE '+(MT.words.line.k||MT.words.line.e):'',v&&v.last?'last':'',v&&v.unit.gh&&v.unit.gh.up===2?'hero':''].join('|');if(s!==st){st=s;const c=MT.A.lane&&MT.A.lane.place&&MT.A.lane.place.cur;say(s+' hp '+(v?v.e.hp:'-')+' song '+(c?c.e.currentTime.toFixed(1):'-'))}},60)""")
        t0=time.time();i=0
        while time.time()-t0<secs:
            await pg.wait_for_timeout(700)
            f=await pg.evaluate("()=>[!!MT.stage.film,window.RES||'',B.said||{},[...B.vs.values()].map(v=>v.e.hp)]")
            if i%6==0 or f[0]:await pg.screenshot(path=f'/tmp/{out}_{i:03d}.jpg',type='jpeg',quality=70)
            i+=1
            if f[1]:break
        ev=await pg.evaluate('EV');print(k,'errors',er[:5],'result',f[1:], 'lastErr',await pg.evaluate('MT.lastErr||null'))
        for e in ev:print(e[0],e[1])
        await b.close()
asyncio.run(main())
