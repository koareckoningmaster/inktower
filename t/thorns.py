# thorns.py : every enemy makes every one of its attacks at a hero with thorns. Nobody may get stuck or break the picture
import asyncio,sys,json
from playwright.async_api import async_playwright
JS="""async()=>{const sleep=ms=>new Promise(r=>setTimeout(r,ms)),O=[];MT.spd=3;MT.stage.stop=()=>0;
 for(const [act,ids] of [[1,'egg wisp water post shoe scare dog wrestler jangsanbeom imugi'],[2,'bride noble sackman dark tigerghost rat exec yeongno jeongisu gumiho'],[3,'soldier historian lady bell haetae painter bulgasari gangcheori mukwang']])for(const id of ids.split(' ')){const run=MT.run;run.act=act;run.hp=run.maxHp=9999;run.at={s:'fight',k:'enemy',enc:[id]};const B=new MT.Battle(run,[id],'enemy');const P=B.start();P.catch&&P.catch(e=>O.push(id+' start '+e));for(let i=0;i<80&&!(B.g&&B.g.E.length&&B.vs.size);i++)await sleep(100);await sleep(700);const g=B.g,e=g.E[0];e.hp=e.maxHp=9999;e.pw.whisper=0;g.P.pw.thorns=3;
  for(const m in e.def.moves){const M=e.def.moves[m];if(M.d==null)continue;const h=typeof M.h==='function'?M.h(g,e):M.h||1;const v=B.vw(e);e.int={id:m,...M};let bad=null;const t0=performance.now();const go=(async()=>{await B.on_foeMove?0:0;const k='atk';v.unit.windup&&await v.unit.windup(-1,210,1,(B.mvOf?B.mvOf(e,e.int):'atk'));for(let i=0;i<h;i++){await B.on_hitMe({e,n:5,b:0,o:{i,h}});v.unit.hurt(1,.7)}})();await Promise.race([go.catch(x=>bad=String(x)),sleep(9000).then(()=>{bad=bad||'STUCK'})]);O.push(id+'.'+m+' x'+h+' '+(bad||'ok')+' '+Math.round(performance.now()-t0)+'ms')}
  MT.stage.clear();document.querySelector('#bt').innerHTML='';document.querySelector('#hand').innerHTML=''}
 return O}"""
async def main():
    init="window.MT={SHOT:1,DEV:1,testHook(){MT.box.meta.taught=1;MT.S.setStart(46,8,4);const run=MT.run=MT.newRun('seedB');run.act=1;run.floor=4;run.map=MT.makeMap(run);MT.hud(1);MT.langUp(1);window.RDY=1}}"
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required']);pg=await (await b.new_context(viewport={'width':640,'height':360})).new_page();E=[]
        pg.on('pageerror',lambda e:E.append(str(e)+' '+str(getattr(e,'stack',''))[:300]));pg.set_default_timeout(560000)
        await pg.add_init_script(init);await pg.goto('http://127.0.0.1:8123/',wait_until='load');await pg.wait_for_function('window.RDY',timeout=60000)
        R=await pg.evaluate(JS);print('\n'.join(R));print('errors',len(E),list(dict.fromkeys(E))[:6]);await b.close()
asyncio.run(main())
