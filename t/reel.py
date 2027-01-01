# reel.py part out-dir : short scenes on the real stage in exact game time (30 pictures a second), for showing how the overlay moves
import asyncio,sys,json,os,shutil,time
from playwright.async_api import async_playwright
part=sys.argv[1];O=sys.argv[2];W,H,FPS=1280,720,30
SC={
'a':[('fight','bg_act1','en_egg',1,320,'atk',8200),('fight','bg_boss_jangsanbeom','boss_jangsanbeom',1,300,'atk',6400)],
'b':[('fight','bg_act2','el_yeongno',2,380,'atk',6200),('fight','bg_boss_gumiho','boss_gumiho',3,424,'atk',6400)],
'c':[('place','sp_samsin',1,2700),('place','sc_shop',2,2600),('place','sc_chest',1,2500),('place','ev_mirror',3,2500),('icons',1,4600)]}
async def main():
    shutil.rmtree(O,ignore_errors=True);os.makedirs(O);n=0;t0=time.time()
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader'])
        for s in SC[part]:
            pg=await (await b.new_context(viewport={'width':W,'height':H})).new_page();E=[];pg.on('pageerror',lambda e:E.append(str(e)[:300]))
            act=s[3] if s[0]=='fight' else s[2] if s[0]=='place' else s[1];await pg.add_init_script(path='/home/claude/g/t/vclock.js')
            await pg.add_init_script("window.MT={SHOT:1,DEV:1,testHook(){MT.box.meta.taught=1;const run=MT.run=MT.newRun('seedB');run.act=%d;run.floor=4;window.RDY=1}}"%act)
            await pg.goto('http://127.0.0.1:8123/',wait_until='load');await pg.wait_for_function('window.RDY',timeout=60000)
            await pg.evaluate("document.querySelectorAll('#app>*:not(canvas)').forEach(e=>{if(!e.querySelector('canvas')&&e.tagName!=='CANVAS')e.style.visibility='hidden'})")
            if s[0]=='fight':
                _,bg,who,act,h,mv,ms=s
                await pg.evaluate("""async([bg,who,act,h,mv])=>{const S=MT.stage,k=.86;S.clear();const G=528;S.bg.s0=(G-84)/720;S.bg.feet=G/720;MT.u=.8;await MT.setScene(bg,act,0);S.bg.dim=0;const e=window.E=S.unit({name:who,x:930,y:G,h:h*k,z:10}),H=window.H=S.unit({name:'hero_idle',x:300,y:G+6,h:330*k,z:50});e.prep(mv,'die','cast');H.prep('atk','atk2','stab','guard');e.gh.wait=1500;for(let i=0;i<200&&!(e.can(mv)&&e.can('die')&&H.can('atk2')&&H.can('stab')&&S.tex['img/a/g_'+who+'_'+mv+'.webp']&&S.tex['img/a/g_'+who+'_'+mv+'.webp'].t);i++)await new Promise(r=>setTimeout(r,100))}""",[bg,who,act,h,mv])
                acts=[(2900,"E.slip(420,1)"),(4000,"(async()=>{const S=MT.stage;await E.windup(-1,260,1.2,'%s');S.to(E,{ox:-300},150,'in2');await E.blow(0,1);H.hurt(-1,1.1);S.shake(9);S.strip&&S.blocks(H.x,H.y-140,18,{w:120,h:200});await S.wait(260);E.settle(420)})()"%mv)]
                if who=='en_egg':acts+=[(5500,"(async()=>{const S=MT.stage;H.go('atk2');const M=MT.ANIM.hero_atk2;H.cl.i=M.s;S.to(H,{ox:360},120,'in2');await H.run(M.hit[0],M.c);E.hurt(1,1.2);S.shake(11);S.arc(E.x,E.y-150,150,110,-1.1,3.6,{w:34,ms:120,out:240,tint:[1,.9,.86],core:[1,1,1]});await S.wait(180);H.settle(360);await S.wait(520);E.die(1)})()")]
                else:acts+=[(5300,"E.hurt(1,1.4);MT.stage.shake(9)")]
            elif s[0]=='place':
                _,bg,act,ms=s;await pg.evaluate("""async([bg])=>{const S=MT.stage;S.clear();S.bg.s0=null;await MT.setScene(bg,0,0);S.bg.dim=0;S.air=null;await S.load('img/bg/'+bg+'_h1.webp');await S.load('img/bg/'+bg+'_h2.webp')}""",[bg]);acts=[(800,"MT.glOn=()=>1;MT.haunt({must:1,n:0})"),(1650,"MT.stage.hn=null;MT.haunt({must:1,long:1,n:1})")]
            else:
                ms=s[2];await pg.evaluate("""async()=>{const S=MT.stage;S.clear();await MT.setScene('style_key',0,0);S.bg.dim=.72;const d=document.createElement('div');d.id='ig';d.style.cssText='position:absolute;inset:0;display:grid;grid-template-columns:repeat(6,132px);gap:34px 44px;align-content:center;justify-content:center;z-index:50';let h='';const L=[['s',10],['s',2],['s',5],['s',13],['s',0],['s',23],['m',0],['m',1],['m',2],['m',4],['n',3],['m',7],['a',18],['a',20],['b',7],['b',10],['p',3],['p',12]];d.innerHTML=L.map(([a,i])=>MT.ic(a,i)).join('');document.querySelector('#app').append(d);d.querySelectorAll('.i').forEach(e=>{e.style.width=e.style.height='132px';e.style.display='block'});for(const n of ['relics_1','relics_2','potions','icons_status','icons_status_2','icons_map','icons_map_2'])for(const k of ['','_h'])await new Promise(r=>{const i=new Image();i.onload=i.onerror=r;i.src='img/ui/'+n+k+'.webp'})}""")
                import random;random.seed(5);o=list(range(18));random.shuffle(o);acts=[(600+i*190,f"MT.hauntIcon(document.querySelectorAll('#ig .i')[{k}])") for i,k in enumerate(o)]
            await pg.wait_for_timeout(400);await pg.evaluate('VC.start();if(window.E&&E.gh){Object.assign(E.gh,{on:0,k:0,t:0,q:[],wait:1350,win:null,off:0,n1:0,n2:0,n3:0,ns:5200,nt:9e9,nd:9e9})}');t=0;Q=sorted(acts)
            while t<ms:
                while Q and Q[0][0]<=t:
                    a=Q.pop(0);await pg.evaluate("(c)=>{(0,eval)(c);return 0}",a[1])
                await pg.evaluate(f'VC.step({1000/FPS})');t+=1000/FPS;n+=1;await pg.screenshot(path=f'{O}/{n:05d}.jpg',type='jpeg',quality=90)
            print(s[:3],n,round(time.time()-t0),'s',E[:3],flush=True);await pg.context.close()
        await b.close()
asyncio.run(main())
