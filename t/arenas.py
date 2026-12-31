# arenas.py size : one picture of every arena with fighters standing in it
import asyncio,sys,json,io
from playwright.async_api import async_playwright
from PIL import Image,ImageDraw
SZ={'pc':(1600,900,1),'fhd':(1920,1080,1),'ipad':(1180,820,1),'ipadp':(820,1180,1),'phone':(390,844,2),'phonel':(844,390,2),'panel':(1000,820,1)}
L=[(1,'bg_act1',['egg','wisp'],'enemy'),(1,'bg_act1b',['water','shoe'],'enemy'),(1,'bg_act1c',['post'],'enemy'),(1,'bg_boss_jangsanbeom',['jangsanbeom'],'boss'),(1,'bg_boss_imugi',['imugi'],'boss'),
(2,'bg_act2',['noble','bride'],'enemy'),(2,'bg_act2b',['sackman','rat'],'enemy'),(2,'bg_act2c',['tigerghost'],'enemy'),(2,'bg_boss_jeongisu',['jeongisu'],'boss'),(2,'bg_boss_gumiho',['gumiho'],'boss'),
(3,'bg_act3',['soldier','lady'],'enemy'),(3,'bg_act3b',['bell'],'enemy'),(3,'bg_act3c',['haetae'],'enemy'),(3,'bg_boss_mukwang',['mukwang'],'boss')]
async def main(size,only):
    w,h,d=SZ[size]
    out=[]
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader'])
        c=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=d,has_touch=size!='pc' and size!='fhd');
        for i,(act,bg,enc,kind) in enumerate(L):
            if only and str(i) not in only:continue
            pg=await c.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:errs.append(m.text) if m.type=='error' and '404' not in m.text else None)
            init="window.MT={SHOT:1,testHook(){MT.box.meta.taught=1;MT.S.setStart(0,0,0);const run=MT.run=MT.newRun('seedB');run.act=%d;run.map=MT.makeMap(run);run.floor=3;run.deck=['slash','shield','cloud','thinear','grind','smear','calm','burst'].map(i=>MT.mkCard(i));MT.S.seal(run);MT.hud(1);MT.langUp(1);MT.sceneFor=()=>'%s';window.B=new MT.Battle(run,%s,'%s');B.start()}}"%(act,bg,json.dumps(enc),kind)
            await pg.add_init_script(init);await pg.goto('http://127.0.0.1:8123/');await pg.wait_for_function("window.B&&B.g&&B.g.ready",timeout=40000)
            await pg.evaluate("()=>{B.closeIns();}");await pg.wait_for_timeout(500);await pg.evaluate("()=>{B.closeIns();document.querySelectorAll('.coach,.ban').forEach(e=>e.remove())}");await pg.wait_for_timeout(300)
            im=Image.open(io.BytesIO(await pg.screenshot(type='jpeg',quality=88))).convert('RGB');out.append((bg+' '+'+'.join(enc),im));print(i,bg,errs[:3],await pg.evaluate("()=>MT.lastErr||null"));await pg.close()
        await b.close()
    land=w>h;cols=(2 if land else 5);W=(1000 if land else 390);sc=W/out[0][1].width;H=int(out[0][1].height*sc)
    per=cols*(3 if land else 1)
    for k in range(0,len(out),per):
        part=out[k:k+per];sh=Image.new('RGB',(W*cols,H*((len(part)+cols-1)//cols)))
        for i,(n,im) in enumerate(part):
            t=im.resize((W,H),Image.LANCZOS);ImageDraw.Draw(t).text((W//2-60,6),n,fill=(255,230,120));sh.paste(t,((i%cols)*W,(i//cols)*H))
        sh.save(f'/home/claude/g/t/ar_{size}_{k//per}.jpg',quality=86)
asyncio.run(main(sys.argv[1],sys.argv[2].split(',') if len(sys.argv)>2 else None))
