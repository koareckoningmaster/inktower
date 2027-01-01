# gshow.py part : films every effect as a clip of its own, in exact game time. Pictures: /home/claude/mov/gs/<part>_<nn>/, list: <part>.json. gshow_cut.py puts the numbers on and cuts the film
import asyncio,sys,json,os,shutil,re,time
from playwright.async_api import async_playwright
part=sys.argv[1];only=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else None;O='/home/claude/mov/gs2/';os.makedirs(O,exist_ok=True);FPS=24
UH=re.search(r"const UH=(\{.*?\});",open('/home/claude/g/app/js/battle.js').read(),re.S)[1]
FIGHT="window.MT={SHOT:1,DEV:1,testHook(){MT.box.meta.taught=1;MT.S.setStart(46,8,4);const run=MT.run=MT.newRun('seedB');run.act=%d;run.floor=7;run.gold=143;run.hp=%d;run.map=MT.makeMap(run);for(const i of ['cloth','coral','abacus'])if(MT.RELICS[i])MT.gainRelic(run,i,1);run.deck=['slash','guard','burst','grow','ambush','carve','regret','kindwords'].filter(i=>MT.CARDS[i]).map(i=>MT.mkCard(i));MT.addPotion(run,Object.keys(MT.POTIONS)[1]);MT.addPotion(run,Object.keys(MT.POTIONS)[4]);MT.S.seal(run);MT.hud(1);MT.langUp(1);window.RDY=1}}"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required']);LIST=[];n=[0];E=[]
        async def page(init,w=1280,h=720,d=1):
            pg=await (await b.new_context(viewport={'width':w,'height':h},device_scale_factor=d)).new_page();pg.on('pageerror',lambda e:E.append(str(e)[:300]));pg.on('console',lambda m:E.append(m.text[:300]) if m.type=='error' and '404' not in m.text else None)
            await pg.add_init_script(path='/home/claude/g/t/vclock.js');await pg.add_init_script(init);await pg.goto('http://127.0.0.1:8123/',wait_until='load');await pg.wait_for_function('window.RDY',timeout=60000);return pg
        async def clip(pg,name,secs,ev,rect=None,subs=None,note=''):
            i=n[0];n[0]+=1
            if only and i not in only:return
            D=f'{O}{part}_{i:02d}/';os.makedirs(D,exist_ok=True);Q=sorted(ev,key=lambda x:x[0]);N=round(secs*FPS)
            for k in range(N):
                t=k/FPS
                while Q and Q[0][0]<=t+1e-6:
                    try:await pg.evaluate(Q.pop(0)[1])
                    except Exception as e:E.append(name+' '+str(e)[:200])
                await pg.evaluate(f'VC.step({1000/FPS})');o=dict(path=f'{D}{k:04d}.jpg',type='jpeg',quality=88)
                if rect:o['clip']=dict(x=rect[0],y=rect[1],width=rect[2],height=rect[3])
                await pg.screenshot(**o)
            LIST.append(dict(dir=D,name=name,n=N,subs=subs or [],note=note));print(part,i,name,flush=True)
        async def fight(act,enc,hp,w=1280,h=720,d=1,close=True):
            pg=await page(FIGHT%(act,hp),w,h,d);await pg.evaluate("enc=>{const B=window.B=new MT.Battle(MT.run,enc,'enemy');B.start()}",enc);await pg.wait_for_function('window.B&&B.g&&B.g.ready&&B.g.turn===1',timeout=90000);await pg.wait_for_timeout(1800)
            if close:await pg.evaluate("B.closeIns();B.g.wLeft=0;B.sync()")
            await pg.evaluate("MT.cover=1;if(MT.infect)MT.infect.fetchTo(3);for(const c of document.querySelectorAll('#hand .card')){const b=MT.frame(MT.def(c.c));for(const z of ['_w','_a','_o']){const i=new Image();i.src='img/ui/'+b+z+'.webp';(window.KEEP=window.KEEP||[]).push(i)}}");await pg.wait_for_timeout(3500)
            await pg.evaluate("for(let i=0;i<4;i++)0;const q=setInterval(()=>{if(MT.stage.pk&&MT.stage.pk.p.filter(Boolean).length>=4){clearInterval(q);window.PR=1}},100)");await pg.wait_for_function('window.PR',timeout=40000);return pg
        if part=='S':
            pg=await fight(1,['egg','water'],70);await pg.evaluate('VC.start()')
            for k,nm,nt in (('mosh','Datamosh','key frame removed'),('smear','P-frame bloom','one delta frame repeated'),('blocks','Macroblocks','bitrate drops'),('loss','Packet loss','missing chunks'),('drop','Signal drop','frozen picture'),('sort','Pixel sorting','light melts down'),('bend','Databending','picture played as sound'),('slice','Slice offset','strips shoved sideways'),('crack','Polygon fracture','Voronoi'),('dither','Dithering error','Bayer pattern breaks'),('fight','Z-fighting','two surfaces, one depth'),('roll','V-hold roll','picture rolls through'),('lean','H-hold lost','lines start too late'),('track','VHS tracking error','band of snow'),('jelly','Rolling shutter','jello'),('tunnel','Video feedback','camera sees its own screen'),('chip','GPU artifacts','checkers, neon polygons'),('burn','Film burn','light leak'),('hollow','Hollow','nothing behind the picture'),('circuit','Circuit bending','colors fold over'),('ghost','Ghosting','crosstalk')):
                await clip(pg,nm,1.75,[(.25,"()=>{MT.stage.px=null;const m=MT.post({n:'%s',c:'none',must:1,ms:1200,mute:1,k:1});const q=MT.stage.px&&MT.stage.px.q[0];if(q){q.want=0;q.wb=0}return m}"%k)],note=nt)
        if part=='C':
            pg=await fight(2,['rat','tigerghost'],70);await pg.evaluate('VC.start()')
            one=lambda c,x='':"()=>{MT.stage.px=null;MT.post({n:'jelly',c:'%s',must:1,ms:%d,mute:1,k:.001});const q=MT.stage.px.q[0];q.want=0;q.wb=0;q.ck=1;%s}"%(c,150 if c in('solar','onebit') else 900,x)
            await clip(pg,'RGB split',1.4,[(.25,one('none','q.want=1;q.K=1.4'))],note='chromatic aberration')
            for c,nm,nt in (('swap','Channel swap','red becomes blue'),('bleed','Chroma bleed','color runs out of its lines'),('solar','Solarization','one short flash at a time'),('crush','Bit crush','too few colors'),('lines','Scanlines','with a rolling bright band'),('bloom','CRT bloom','burnt in'),('band','Sensor banding','stripes'),('plates','Misregistration','print plates slip'),('dead','Dead pixels','and one dead column'),('onebit','One bit','one short flash at a time'),('snow','Snow','static')):
                await clip(pg,nm,1.4,[(.25,one(c))]+([(.9,one(c))] if c in('solar','onebit') else []),note=nt)
            await clip(pg,'Tape wobble',1.4,[(.25,one('none','q.wb=.03'))],note='warped tape');await clip(pg,'Gate weave',1.4,[(.25,one('none',"q.j=0;const g=setInterval(()=>{if(MT.stage.px){MT.stage.px.q[0].gw=[(Math.random()-.5)*.02,(Math.random()-.5)*.018];MT.stage.px.q[0].sp=[0,0,0,0]}else clearInterval(g)},70)"))],note='loose film')
        if part in('E1','E2'):
            K=[(1,'Torn scan bands','record skips'),(2,'Chewed tape',''),(3,'Data blocks',''),(4,'Dither','dots'),(5,'Datamosh',''),(6,'Pixel sorting','it melts on'),(7,'Scanner window','the machine shows in a moving window'),(8,'See-through machine','the person stays, the machine flashes over'),(9,'Screen tearing','slices')] if part=='E1' else [(11,'Z-fighting','two bodies, one depth'),(12,'Polygon fracture','Voronoi'),(13,'V-hold roll',''),(14,'GPU tiles','checkers and wrong tiles'),(15,'Databending','played as sound'),(16,'P-frame bloom','pulled out of its middle'),(0,'Hollow','black with a red and a cyan line')]
            sets=[(1,['en_egg','en_tigerghost','en_rat','en_water']),(2,['boss_gumiho','en_rat','el_yeongno']),(3,['en_haetae','en_dark','boss_mukwang'])]
            pgs=[]
            for act,L in sets:
                pg=await page("window.MT={SHOT:1,DEV:1,testHook(){MT.box.meta.taught=1;const run=MT.run=MT.newRun('seedB');run.act=%d;run.floor=4;window.RDY=1}}"%act)
                await pg.evaluate("""async([L,act])=>{const S=MT.stage,UH=%s;MT.cover=1;document.querySelectorAll('#app>*:not(canvas)').forEach(e=>{if(!e.querySelector('canvas')&&e.tagName!=='CANVAS')e.style.visibility='hidden'});S.clear();const G=655;S.bg.s0=(G-118)/720;S.bg.feet=G/720;await MT.setScene(MT.sceneFor(MT.run,'enemy'),act,0);S.bg.dim=.25;window.U=L.map((n,i)=>S.unit({name:n,x:1280*(i+.5)/L.length,y:G,h:UH[n]*(L.length>3?1.25:1.35),z:i}));await new Promise(r=>setTimeout(r,4200))}"""%UH,[L,act]);await pg.evaluate('VC.start()');await pg.evaluate("for(const u of U){const H=u.gh;if(H){H.hn=1e12;H.nt=1e12;H.nd=1e12}}");pgs.append(pg)
            for j,(m,nm,nt) in enumerate(K):
                pg=pgs[j%3]
                if m:ev=[(0,"()=>{for(const u of U){const H=u.gh;if(!H)continue;H.hn=1e12;H.ho=0;H.he=0;H.nt=1e12;H.nd=1e12;H.q=[];H.m=%d;H.like=[[%d,1]];H.on=1;H.k=.8;H.ns=H.t+1900}}"%(m,m)),(.35,"()=>{U.forEach((u,i)=>setTimeout(()=>u.slip(330,1),i*70))}")]
                else:ev=[(x,"()=>{for(const u of U){const H=u.gh;if(!H)continue;H.q=[];H.m=8;H.like=[[8,1]];H.on=1;H.hn=0;H.he=0}}") for x in (.15,1.1)]
                await clip(pg,nm,2.15,ev,note=nt)
            if part=='E2':
                for j,(lv,nm,nt) in enumerate(((-1,'Solarized',''),(-2,'Channel swap',''),(-3,'One bit',''),(-4,'Folded colors','circuit bending'),(-5,'Burnt in','overexposed'),(-6,'Chroma run wild',''))):
                    await clip(pgs[j%3],nm,1.2,[(0,"()=>{for(const u of U){const H=u.gh;if(!H)continue;H.hn=1e12;H.ho=0;H.he=0;H.nd=1e12;H.nt=1e12;H.ns=1e12;H.m=1;H.like=[[1,1]];H.on=1;H.q=[{ms:250,k:.8,am:.15},{ms:640,k:.8,am:.35,lv:%d},{ms:400,k:.8,am:.15}];H.u=0;H.end=null}}"%lv)],note=nt or 'flashes for a few frames')
        if part=='U':
            pg=await fight(1,['egg','water'],70,d=2);R=await pg.evaluate("()=>{const o={};for(const [k,q] of [['bar','.foe.me .bar'],['nrg','.nrg'],['end','.end'],['pile','.pile'],['rel','#rel']]){const r=document.querySelector(q).getBoundingClientRect();o[k]=[r.left+r.width/2,r.top+r.height/2,r.width,r.height]}return o}")
            def box(k,w):x,y=R[k][:2];h=w*9/16;return [max(0,min(1280-w,x-w/2)),max(0,min(720-h,y-h/2)),w,h]
            await pg.evaluate('VC.start()');SUB=[(0,'below 2/3 of his health'),(.95,'below 40 %'),(1.9,'10 HP or less')]
            fl=lambda q,n:[(.12+.95*i,"()=>{const p=MT.infect.parts.find(p=>p.n==='%s');document.querySelectorAll('%s').forEach(e=>{e.zz=0;MT.infect.flick(p,e,%d,%d,%s)})}"%(n,q,i+1,[620,620,1000][i],'undefined' if i<2 else "'%s'"%{'bar':'hb3','nrg':'en2','end':'ar3','pile':'cba2','top':'tp2'}[n])) for i in range(3)]+[(3.05,"()=>{const p=MT.infect.parts.find(p=>p.n==='%s');document.querySelectorAll('%s').forEach(e=>{e.zb=null;e.zz=0;MT.infect.heal(e);p.put(e,null)})}"%(n,q))]
            await clip(pg,'Health bar',3.1,[(0,"()=>B.bar(B.me,44,70,0,0)"),(.93,"()=>B.bar(B.me,26,70,0,0)"),(1.88,"()=>B.bar(B.me,9,70,0,0)")]+fl('.foe.me .bar','bar'),box('bar',420),SUB);await clip(pg,'Power cell',3.1,fl('.nrg','nrg'),box('nrg',380),SUB);await clip(pg,'End turn sign',3.1,fl('.end','end'),box('end',420),SUB);await clip(pg,'Card piles',3.1,fl('.pile','pile'),box('pile',330),SUB);await clip(pg,'Steel beam at the top',3.1,fl('#top','top'),[0,0,640,360],SUB)
            for z,nm,nt in (('_w','Cards: mouths','its own metal turns into mouths'),('_a','Cards: the face of the AI',''),('_o','Cards: hollow','')):
                await clip(pg,nm,2.2,[(.2,"()=>{const D=(e,z)=>MT.infect.dress(e,z);document.querySelectorAll('#hand .card').forEach((e,i)=>{let k=0;const go=()=>{if(k>9)return D(e,'');D(e,k%%3===1?'':'%s');MT.infect.heal(e);if(Math.random()<.35&&k<8)MT.infect.BREAK[[0,5,7][k%%3]][1](e.style);k++;setTimeout(go,k%%3===1?150:60+k*14)};setTimeout(go,i*60)})}"%z)],[240,270,800,450],note=nt)
            await clip(pg,'Curse cards','2' and 2.2,[(.1,"()=>{const C=[...document.querySelectorAll('#hand .card')];window.OLD=C.map(e=>e.querySelector('.fr').style.backgroundImage);C.forEach((e,i)=>{e.querySelector('.fr').style.backgroundImage=`url(img/ui/frame_curse_X${['','2','3','4'][i%4]}.webp)`})}"),(1.2,"()=>{document.querySelectorAll('#hand .card .fr').forEach((f,i)=>{if(i%2)f.style.backgroundImage='url(img/ui/frame_curse_X_o.webp)'})}"),(1.4,"()=>{document.querySelectorAll('#hand .card .fr').forEach((f,i)=>{f.style.backgroundImage=`url(img/ui/frame_curse_X${['','2','3','4'][i%4]}.webp)`})}"),(2.1,"()=>{document.querySelectorAll('#hand .card .fr').forEach((f,i)=>{f.style.backgroundImage=OLD[i]})}")],[240,270,800,450],note='four faces of the AI, hollow in between')
            for i,(nm,nt) in enumerate((('Plates: colors apart','on any part of the interface'),('Plates: solarized',''),('Plates: one bit',''),('Plates: channel swap',''),('Plates: burnt in',''),('Plates: out of step',''),('Plates: squeezed',''),('Plates: only a strip',''),('Plates: gone for a frame',''))):
                await clip(pg,nm,1.0,[(x,"()=>{for(const e of document.querySelectorAll('#hand .card,.nrg,.end,.pile,.foe.me .bar')){MT.infect.heal(e);%s}}"%(f"MT.infect.BREAK[{i}][1](e.style)" if on else '')) for x,on in ((.2,1),(.28,1),(.36,0),(.44,1),(.53,1),(.6,0))],None,note=nt or 'a frame or two')
            await clip(pg,'The AI closes in',2.0,[(.2,"()=>MT.infect.sight(3,1400,1)")],note='around the whole view, when he is hit near death');await clip(pg,'Letters fall apart',1.6,[(.15,"()=>{for(const q of ['.end','#top .mid','.foe:not(.me) .who'])document.querySelectorAll(q).forEach(e=>MT.zalgo(e,1100,.8))}")],note='Zalgo, only on signs, never on Korean you study')
            await clip(pg,'Icons',1.9,[(x,"()=>{document.querySelectorAll('#top .i,#rel .i,.int .i,.pws .i').forEach((e,i)=>setTimeout(()=>MT.hauntIcon(e),i*45))}") for x in (.15,1.0)],[0,0,640,360],note='relics, potions, top bar')
        if part=='L':
            pg=await page(FIGHT.replace('window.RDY=1',"run.at={s:'loot',k:'enemy',w:[[20,1],[33,0],[41,2],[57,1],[62,1]],L:MT.rollLoot(run,'elite',{sDone:['f03']})};MT.cover=0;MT.setScene('bg_act1',1,0).then(()=>{MT.flow();window.RDY=1})")%(1,70),d=1);await pg.wait_for_selector('.loot .li',timeout=30000);await pg.wait_for_timeout(2500);await pg.evaluate("MT.cover=1;MT.infect.fetchTo(3)");await pg.wait_for_timeout(3000);await pg.evaluate('VC.start()')
            pan=lambda q:[(.15+.95*i,"()=>{const e=document.querySelector('%s');e.zz=0;MT.infect.panel(e,%d,%d)}"%(q,i+1,[560,620,1000][i])) for i in range(3)];SUB=[(0,'below 2/3 of his health'),(.95,'below 40 %'),(1.9,'10 HP or less')]
            await clip(pg,'Dark panel',3.0,pan('.board'),None,SUB);await clip(pg,'Rows, buttons, banner',2.6,[(.15+.8*i,"()=>{for(const n of ['li','big','rib','btn']){const p=MT.infect.parts.find(p=>p.n===n);document.querySelectorAll(p.q).forEach((e,j)=>{e.zz=0;setTimeout(()=>MT.infect.flick(p,e,%d,520,null),j*40)})}}"%(i+1)) for i in range(3)],None,[(0,'below 2/3 of his health'),(.8,'below 40 %'),(1.6,'10 HP or less')])
            pg=await fight(1,['egg','water'],70,close=False);await pg.evaluate('VC.start()');await clip(pg,'Reading panel',3.0,pan('.sheet'),None,SUB,note='after a wrong answer')
            pg=await page(FIGHT.replace('window.RDY=1',"run.at={s:'map'};run.map.seen=1;MT.actCard=0;MT.flow();window.RDY=1")%(1,8),d=1);await pg.wait_for_selector('#map .sh',timeout=30000);await pg.wait_for_timeout(2500);await pg.evaluate("MT.cover=1;for(const n of ['mpw','mpa']){const i=new Image();i.src='img/ui/'+n+'.webp';(window.KEEP=window.KEEP||[]).push(i)}");await pg.wait_for_timeout(1500);await pg.evaluate('VC.start()')
            await clip(pg,'The map',2.6,[(x,"()=>MT.hauntMap&&MT.hauntMap(%s,%d)"%(k,ms)) for x,k,ms in ((.25,"'mpw'",520),(1.3,"'mpa'",900))],None,[(0,'below 40 %'),(1.1,'10 HP or less')])
        if part=='P':
            pg=await page(FIGHT%(1,70));await pg.evaluate("document.querySelectorAll('#app>*:not(canvas)').forEach(e=>{if(!e.querySelector('canvas')&&e.tagName!=='CANVAS')e.style.visibility='hidden'});MT.cover=1");await pg.evaluate('VC.start()')
            async def go(bg,act):
                await pg.evaluate("([b,a])=>{MT.run.act=a;window.OK=0;MT.stage.clear();MT.stage.hn=null;MT.setScene(b,a,0).then(()=>{for(const k of ['_h1','_h2'])MT.stage.load('img/bg/'+b+k+'.webp');MT.stage.bg.dim=0;window.OK=1})}",[bg,act])
                for _ in range(160):
                    await pg.evaluate('VC.step(40)')
                    if await pg.evaluate("window.OK&&MT.stage.bg.a&&MT.stage.bg.a.endsWith('/%s.webp')&&!MT.stage.bg.b"%bg):break
                    await pg.wait_for_timeout(30)
                await pg.wait_for_timeout(900);await pg.evaluate('VC.step(40)')
            W=[('tear','Torn scan bands','bg_act1',1),('dither','Dither','bg_act3',3),('mosh','Datamosh','bg_act2',2),('sort','Pixel sorting','bg_act1b',1),('double','See-through','bg_act2b',2),('slice','Screen tearing','bg_act1d',1),('scan','Scanner','bg_act3b',3),('hollow','Hollow','bg_act2c',2)]
            for w,nm,bg,a in W:
                await go(bg,a);await clip(pg,nm,1.7,[(.3,"()=>{MT.stage.hn=null;return MT.haunt({must:1,long:%s,n:0,way:'%s'})}"%('false' if w in('double','scan') else 'true',w)),(.95 if w in('double','scan') else 9,"()=>{MT.stage.hn=null;return MT.haunt({must:1,n:1,way:'%s'})}"%w)],note='the place shows its other face')
            for bg,nm in (('sc_shop','Shop'),('sc_rest','Campfire'),('sc_chest','Chest'),('sp_mountain','Spirit')):
                if os.path.exists(f'/home/claude/g/app/img/bg/{bg}_h1.webp'):await go(bg,1);await clip(pg,nm,1.8,[(.3,"()=>{MT.stage.hn=null;return MT.haunt({must:1,long:true})}")],note='random mix')
        if part in('M1','M2'):
            for hp,nm,nt in ((70,'In play: healthy','calm, almost nothing'),(44,'In play: below 2/3','')) if part=='M1' else ((26,'In play: below 40 %',''),(9,'In play: 9 HP','')):
                pg=await fight(1,['egg','water'],hp);await pg.evaluate("for(let i=0;i<1;i++)MT.cover=0");await pg.evaluate('VC.start()')
                for _ in range(6):await pg.evaluate('VC.step(110)')
                hit="()=>{MT.run.hp=Math.max(1,MT.run.hp-%d);B.sync();MT.stage.shake(8);B.hero.hurt&&B.hero.hurt(-1,1)}"
                await clip(pg,nm,6.0,[(1.0,hit%(6 if hp>20 else 2)),(2.6,"()=>{MT.stage.px=null;return MT.post({must:1,mute:1})}")]+([(4.4,"()=>{MT.stage.px=null;return MT.post({must:1,mute:1})}")] if hp<60 else []),note=nt or 'everything mixed by chance');await pg.context.close()
        
        if only:
            old=json.load(open(f'{O}{part}.json'));m={x['dir']:x for x in LIST};LIST=[m.get(x['dir'],x) for x in old]
        json.dump(LIST,open(f'{O}{part}.json','w'));print(part,'done',len(LIST),list(dict.fromkeys(E))[:5]);await b.close()
asyncio.run(main())
