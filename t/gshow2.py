# gshow2.py part : the effects that stayed, after the user's notes, filmed in exact game time. Parts: G glass overlay, X screen, I interface, N0..N3 real fights at four healths
import asyncio,sys,json,os,re
from playwright.async_api import async_playwright
part=sys.argv[1];O='/home/claude/mov/gs3/';os.makedirs(O,exist_ok=True);FPS=24
UH=re.search(r"const UH=(\{.*?\});",open('/home/claude/g/app/js/battle.js').read(),re.S)[1]
FIGHT="window.MT={SHOT:1,DEV:1,testHook(){MT.box.meta.taught=1;MT.S.setStart(46,8,4);const run=MT.run=MT.newRun('seedB');run.act=%d;run.floor=7;run.gold=143;run.hp=%d;run.map=MT.makeMap(run);for(const i of ['cloth','coral','abacus'])if(MT.RELICS[i])MT.gainRelic(run,i,1);run.deck=['slash','guard','burst','grow','ambush','carve','regret','kindwords','slash','guard','snap','offer'].filter(i=>MT.CARDS[i]).map(i=>MT.mkCard(i));MT.addPotion(run,Object.keys(MT.POTIONS)[1]);MT.addPotion(run,Object.keys(MT.POTIONS)[4]);MT.S.seal(run);MT.hud(1);MT.langUp(1);window.RDY=1}}"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required']);LIST=[];n=[0];E=[]
        async def page(init,w=1280,h=720,d=1):
            pg=await (await b.new_context(viewport={'width':w,'height':h},device_scale_factor=d)).new_page();pg.on('pageerror',lambda e:E.append(str(e)[:300]));pg.on('console',lambda m:E.append(m.text[:300]) if m.type=='error' and '404' not in m.text else None)
            await pg.add_init_script(path='/home/claude/g/t/vclock.js');await pg.add_init_script(init);await pg.goto('http://127.0.0.1:8123/',wait_until='load');await pg.wait_for_function('window.RDY',timeout=60000);return pg
        async def clip(pg,name,secs,ev,rect=None,subs=None,note=''):
            i=n[0];n[0]+=1;D=f'{O}{part}_{i:02d}/';os.makedirs(D,exist_ok=True);Q=sorted(ev,key=lambda x:x[0]);N=round(secs*FPS)
            for k in range(N):
                t=k/FPS
                while Q and Q[0][0]<=t+1e-6:
                    try:await pg.evaluate(Q.pop(0)[1])
                    except Exception as e:E.append(name+' '+str(e)[:200])
                await pg.evaluate(f'VC.step({1000/FPS})');o=dict(path=f'{D}{k:04d}.jpg',type='jpeg',quality=90)
                if rect:o['clip']=dict(x=rect[0],y=rect[1],width=rect[2],height=rect[3])
                await pg.screenshot(**o)
            LIST.append(dict(dir=D,name=name,n=N,subs=subs or [],note=note));print(part,i,name,flush=True)
        async def fight(act,enc,hp,d=1,close=True,kind='enemy'):
            pg=await page(FIGHT%(act,hp),d=d);await pg.evaluate("([enc,k])=>{const B=window.B=new MT.Battle(MT.run,enc,k);B.start()}",[enc,kind]);await pg.wait_for_function('window.B&&B.g&&B.g.ready&&B.g.turn===1',timeout=90000);await pg.wait_for_timeout(1800)
            if close:await pg.evaluate("B.closeIns();B.g.wLeft=0;B.g.sLeft=0;B.sync()")
            await pg.evaluate("window.CV=MT.cover;if(MT.infect)MT.infect.fetchTo(3);for(const c of document.querySelectorAll('#hand .card')){const b=MT.frame(MT.def(c.c));for(const z of ['_w','_a','_o']){const i=new Image();i.src='img/ui/'+b+z+'.webp';(window.KEEP=window.KEEP||[]).push(i)}}");await pg.wait_for_timeout(3000)
            await pg.wait_for_function('MT.stage.pk&&MT.stage.pk.p.filter(Boolean).length>=2',timeout=40000);return pg
        if part=='G':
            sets=[(1,['en_egg','en_tigerghost','en_rat','en_water']),(2,['boss_gumiho','en_rat','el_yeongno']),(3,['en_haetae','en_dark','boss_mukwang']),(1,['boss_imugi','en_egg','boss_jangsanbeom'])]
            for j,(nm,nt) in enumerate((('See-through: plain','the person stays whole, the machine is a reflection in front'),('See-through: in bands','parts of the reflection are missing'),('See-through: drifting patches','it comes and goes in clouds'),('See-through: a wave','it runs through the body'))):
                act,L=sets[j];pg=await page("window.MT={SHOT:1,DEV:1,testHook(){MT.box.meta.taught=1;const run=MT.run=MT.newRun('seedB');run.act=%d;run.floor=4;window.RDY=1}}"%act)
                await pg.evaluate("""async([L,act,v])=>{const S=MT.stage,UH=%s;document.querySelectorAll('#app>*:not(canvas)').forEach(e=>{if(!e.querySelector('canvas')&&e.tagName!=='CANVAS')e.style.visibility='hidden'});S.clear();const G=655;S.bg.s0=(G-118)/720;S.bg.feet=G/720;await MT.setScene(MT.sceneFor(MT.run,'enemy'),act,0);S.bg.dim=.25;window.U=L.map((n,i)=>S.unit({name:n,x:1280*(i+.5)/L.length,y:G,h:UH[n]*(L.length>3?1.25:1.35),z:i}));for(const u of U){u.gh.hn=1e12;u.gh.tu=1e12;u.gh.v=v;u.gh.ns=1e12}await new Promise(r=>setTimeout(r,4200))}"""%UH,[L,act,j]);await pg.evaluate('VC.start()')
                await clip(pg,nm,4.6,[(.5,"()=>U.forEach((u,i)=>setTimeout(()=>u.show(900,10),i*160))"),(2.5,"()=>U.forEach((u,i)=>setTimeout(()=>{if(u.gh.up)u.leave();setTimeout(()=>u.show(1200,10),260)},i*90))")],note=nt);await pg.context.close()
        if part=='X':
            for act,enc,L in ((1,['egg','water'],(('loss','Packet loss'),('slice','Slice offset'))),(2,['rat','tigerghost'],(('circuit','Circuit bending'),('onebit','One bit')))):
                pg=await fight(act,enc,40);await pg.evaluate("for(const v of B.vs.values())if(v.unit.gh)v.unit.gh.tu=1e12");await pg.evaluate('VC.start()')
                for k,nm in L:await clip(pg,nm,2.6,[(x,"()=>{MT.stage.px=null;return MT.post({n:'%s',must:1,mute:1,L:2})}"%k) for x in (.3,1.5)],note='only where the enemies stand')
                await pg.context.close()
        if part=='I':
            pg=await fight(1,['egg','water'],26,d=2);await pg.evaluate("()=>{MT.sickAs=0;for(const v of B.vs.values())if(v.unit.gh)v.unit.gh.tu=1e12;window.FK=(n,q,L,ms,v,st)=>{const I=MT.infect,p=I.parts.find(p=>p.n===n);return [...document.querySelectorAll(q)].map(e=>I.flick(p,e,L,{ms,now:1,v,n:st}))};window.CD=(i,L,ms,st)=>{const I=MT.infect,H=I.hand();return H[i]&&I.card(H[i],L,{ms,now:1,n:st})}}")
            await pg.evaluate("()=>{const I=MT.infect;I.fetchTo(3);for(const [n,q] of [['bar','.foe.me .bar'],['nrg','.nrg'],['top','#top']])for(const L of [2,3])for(const v of I.parts.find(p=>p.n===n)[L]){FK(n,q,L,60,v,0)}for(let i=0;i<7;i++)for(const L of [2,3])CD(i,L,60,0)}");await pg.wait_for_timeout(2500);await pg.evaluate('VC.start()');S=lambda *l:[(t,'()=>'+e) for t,e in l]
            bar="'.foe.me .bar'";nr="'.nrg'";tp="'#top'"
            await clip(pg,'Health bar and power cell',5.2,S((.3,f"FK('bar',{bar},2,800,'hb2',0)"),(.9,f"FK('nrg',{nr},2,800,'en1',2)"),(1.6,f"FK('bar',{bar},2,700,'hbh1',3)"),(1.8,f"FK('nrg',{nr},2,700,'enh1',1)"),(2.7,f"FK('bar',{bar},3,900,'hb3',0)"),(2.8,f"FK('nrg',{nr},3,900,'en2',0)"),(3.7,f"FK('bar',{bar},3,700,'hbh3',2)"),(3.8,f"FK('nrg',{nr},3,700,'enh4',3)"),(4.4,f"FK('bar',{bar},3,700,'hb2',0)"),(4.5,f"FK('nrg',{nr},3,600,'enh3',2)")),[20,440,498,280],[(0,'below 40 %'),(2.6,'10 HP or less')])
            await clip(pg,'Cards',5.4,S((.3,"CD(1,2,800,0)"),(.9,"CD(4,2,800,2)"),(1.5,"CD(2,2,800,1)"),(1.9,"CD(5,2,700,3)"),*[(2.8+i*.1,f"CD({i},3,900,{[0,2,0,3,0,1,0][i]})") for i in range(7)],*[(4.2+i*.08,f"CD({6-i},3,800,{[0,0,2,0,3,0,1][i]})") for i in range(7)]),[240,270,800,450],[(0,'below 40 %'),(2.7,'10 HP or less')])
            await clip(pg,'Top beam',4.4,S((.3,f"FK('top',{tp},2,900,'tp1',0)"),(1.3,f"FK('top',{tp},2,800,'tph1',2)"),(2.5,f"FK('top',{tp},3,900,'tp2',0)"),(3.4,f"FK('top',{tp},3,800,'tph2',3)")),[0,0,800,450],[(0,'below 40 %'),(2.4,'10 HP or less')]);await pg.context.close()
        if part[0]=='N':
            k=int(part[1]);hp,nm,nt,enc=[(70,'In play: healthy','no screen or interface effects, enemies now and then',['egg','wisp']),(44,'In play: below 2/3','enemies more often, the screen seldom, interface clean',['tigerghost','shoe']),(26,'In play: below 40 %','more of both, the interface starts softly',['water','egg']),(9,'In play: 9 HP','chaos',['rat','water'])][k]
            pg=await fight([1,2,1,2][k],enc,hp);await pg.evaluate("MT.hurtRun0=MT.hurtRun;const lo=B.g.loseHp.bind(B.g);B.g.loseHp=(n,o)=>{MT.run.hp=Math.max(MT.run.hp,n+%d);return lo(n,o)};"%(hp-3 if k<3 else 4));await pg.evaluate('VC.start()')
            play="()=>{const g=B.g;if(!g.ready||g.over)return;const c=g.hand.find(c=>g.can(c)==='ok'&&'AS'.includes(MT.def(c).t));if(c){const v=B.cv.get(c);B.go(v,MT.def(c).tg?g.alive()[0]:null)}}"
            await clip(pg,nm,15,[(1.4,play),(3.2,play),(4.9,"()=>B.end()"),(11.5,play),(13.0,play)],note=nt);print(await pg.evaluate("JSON.stringify([MT.run.hp,MT.sick(),B.g.turn])"))
        json.dump(LIST,open(f'{O}{part}.json','w'));print(part,'done',len(LIST),list(dict.fromkeys(E))[:5]);await b.close()
asyncio.run(main())
