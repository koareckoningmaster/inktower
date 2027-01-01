# wfilm.py A|B : every change of scene from one place to the next, in exact game time -> /home/claude/mov/ws/<nn>/ and ws_<lane>.json
import asyncio,sys,json,os,shutil
from playwright.async_api import async_playwright
lane=sys.argv[1];only=set(sys.argv[2].split(',')) if len(sys.argv)>2 else None;O='/home/claude/mov/ws/';os.makedirs(O,exist_ok=True);FPS=24
# section, name, way, to, level, from place, to place, note
C=[('THE CITY','Steel slats','stuck','enemy',0,0,1,''),('THE CITY','Shop shutter','shutter','chest',0,1,2,''),('THE CITY','Street lamps fail','lamps','enemy',0,2,0,''),('THE CITY','One cut of the knife','slash','enemy',0,0,2,''),('THE CITY','Breaking glass','glass','enemy',0,2,1,''),('THE CITY','Poster wall','tear','event',0,1,0,''),('THE CITY','Crows','birds','enemy',0,0,1,'only in the alleys'),('THE CITY','Tarps','cloth','shop',0,3,4,'the way to the shop'),('THE CITY','Freight lift','lift','enemy',0,5,6,'only in the tower'),('THE CITY','Fire','burn','rest',0,4,3,'the way to a campfire'),('THE CITY','Smoke','mist','event',0,5,6,''),('THE CITY','Warning tags','tags','elite',0,3,4,'an elite is waiting'),('THE CITY','Blast door','gate','boss',0,1,2,'a boss is waiting'),('THE CITY','Black water','drip','end0',0,4,3,'defeat'),('THE CITY','Daybreak','dawn','end1',0,6,5,'victory'),
('IT LOOKS THROUGH','Steel slats','stuck','enemy',2,0,1,'below 40 %'),('IT LOOKS THROUGH','Shop shutter','shutter','chest',3,1,2,'10 HP or less'),('IT LOOKS THROUGH','Poster wall','tear','event',2,2,0,'below 40 %'),('IT LOOKS THROUGH','Crows','birds','enemy',3,0,1,'10 HP or less'),('IT LOOKS THROUGH','Tarps','cloth','shop',2,3,4,'below 40 %'),('IT LOOKS THROUGH','Freight lift','lift','enemy',3,5,6,'10 HP or less'),('IT LOOKS THROUGH','Smoke','mist','event',2,6,5,'below 40 %'),('IT LOOKS THROUGH','Warning tags','tags','elite',3,4,3,'10 HP or less'),('IT LOOKS THROUGH','Blast door','gate','boss',3,1,2,'10 HP or less'),('IT LOOKS THROUGH','The dark looks back','lamps','enemy',2,5,6,'below 40 %'),
('THE GHOST TRAIN','Empty','train','enemy',1,0,2,'below 2/3, only he can see it'),('THE GHOST TRAIN','Full','train','enemy',3,3,4,'10 HP or less'),
('SIGNAL LOST','Packet loss','loss','enemy',1,0,1,'below 2/3'),('SIGNAL LOST','Slice offset','slice','enemy',2,3,4,'below 40 %'),('SIGNAL LOST','Circuit bending','circuit','enemy',2,5,6,'below 40 %'),('SIGNAL LOST','One bit','onebit','enemy',3,1,0,'10 HP or less'),
('ROGUE AI','Jaws','jaw','enemy',3,0,1,''),('ROGUE AI','Hands on the glass','hands','enemy',3,3,4,''),('ROGUE AI','Swallowed','maw','enemy',3,1,2,''),('ROGUE AI','A wall of eyes','wall','enemy',3,5,6,''),('ROGUE AI','Grown shut','veins','enemy',3,4,3,''),
('TO THE NEXT ACT','Down to the market','climb2','x',0,1,3,'healthy'),('TO THE NEXT ACT','Up into the tower','climb3','x',3,4,5,'10 HP or less')]
INIT="""window.MT={SHOT:1,DEV:1,testHook(){MT.box.meta.taught=1;const run=MT.run=MT.newRun('seedB');run.act=1;run.floor=4;window.RDY=1}}"""
JS="""()=>{const S=MT.stage;document.querySelectorAll('#app>*:not(canvas)').forEach(e=>{if(!e.querySelector('canvas')&&e.tagName!=='CANVAS')e.style.visibility='hidden'});
 const PL=window.PL=[[1,'bg_act1',['en_egg','en_shoe']],[1,'bg_act1b',['en_post']],[1,'bg_act1c',['en_water','en_wisp']],[2,'bg_act2',['en_bride','en_noble']],[2,'bg_act2c',['en_rat']],[3,'bg_act3',['en_soldier','en_lady']],[3,'bg_act3b',['en_bell']]];const UH={en_egg:320,en_shoe:326,en_post:374,en_water:250,en_wisp:236,en_bride:344,en_noble:346,en_rat:330,en_soldier:348,en_lady:342,en_bell:340};
 window.GOTO=async i=>{const [a,bg,E]=PL[i];S.clear();MT.run.act=a;S.bg.s0=(640-118)/720;S.bg.feet=640/720;await MT.setScene(bg,a,0);S.bg.dim=.12;S.unit({name:'hero_idle',x:300,y:640,h:400,z:5});E.forEach((n,k)=>S.unit({name:n,x:E.length>1?820+k*250:950,y:640,h:UH[n]*1.18,z:k}));await Promise.all(S.units.map(u=>S.load('img/u/'+u.base+'.webp')))}}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist']);pg=await (await b.new_context(viewport={'width':1280,'height':720})).new_page();E=[];LIST=[]
        pg.on('pageerror',lambda e:E.append(str(e)[:300]));pg.on('console',lambda m:E.append(m.text[:300]) if m.type=='error' and '404' not in m.text else None)
        await pg.add_init_script(path='/home/claude/g/t/vclock.js');await pg.add_init_script(INIT);await pg.goto('http://127.0.0.1:8123/',wait_until='load');await pg.wait_for_function('window.RDY',timeout=60000);await pg.evaluate(JS)
        await pg.evaluate("async()=>{const Y=MT.WAYS;for(const k in Y.LOADS){await Y.fetchPic(Y.LOADS[k]);await Y.fetchPic(Y.twin(k))}for(let i=0;i<PL.length;i++)await GOTO(i)}")
        await pg.wait_for_timeout(1500);await pg.evaluate('VC.start()')
        for n,(sec,nm,k,to,L,a,z,note) in enumerate(C):
            if (n%2==0)!=(lane=='A') or only and str(n) not in only:continue
            D=f'{O}{n:02d}/';shutil.rmtree(D,ignore_errors=True);os.makedirs(D)
            await pg.evaluate("async([a,L])=>{MT.sickAs=L;await GOTO(a)}",[a,L])
            for _ in range(8):await pg.evaluate('VC.step(60)')
            f=0;end=None
            while f<170:
                if f==9:
                    if k.startswith('climb'):await pg.evaluate("([z,ac])=>{window.DONE=0;MT.run.act=ac;MT.climb(()=>GOTO(z)).then(()=>window.DONE=1)}",[z,int(k[5])])
                    else:await pg.evaluate("([z,k,to,L])=>{window.DONE=0;MT.wipe(()=>GOTO(z),to,{way:[k,k],L}).then(()=>window.DONE=1)}",[z,k,to,L])
                await pg.evaluate(f'VC.step({1000/FPS})');await pg.screenshot(path=f'{D}{f:04d}.jpg',type='jpeg',quality=90);f+=1
                if f>12 and end is None and await pg.evaluate('window.DONE'):end=f
                if end and f>end+9:break
            LIST.append(dict(i=n,dir=D,name=nm,n=f,subs=[],note=note,sec=sec));print(lane,n,nm,f,flush=True)
        json.dump(LIST,open(f'{O}ws_{lane}{"_" if only else ""}.json','w'));print('done',list(dict.fromkeys(E))[:6]);await b.close()
asyncio.run(main())
