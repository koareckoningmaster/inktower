# arena2.py size out scene:act:foes ... : one fight picture in each named place, all on one sheet
import json,sys,asyncio
from playwright.async_api import async_playwright
from PIL import Image
import io
SZ={'pc':(1600,900,1),'ipad':(1180,820,1),'phone':(390,844,2),'phonel':(844,390,2)}
async def main(size,out,jobs):
    w,h,d=SZ[size];P=[]
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader'])
        for j in jobs:
            sc,act,foes=j.split(':')[:3];kind=(j.split(':')+['enemy'])[3];c=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=d);pg=await c.new_page();er=[];pg.on('pageerror',lambda e:er.append(str(e)+str(getattr(e,'stack',''))[:400]))
            await pg.add_init_script("window.MT={SHOT:1,VEXT:'.webm',testHook(){MT.box.meta.taught=1;MT.S.setStart(46,8,4);const run=MT.run=MT.newRun('seedB');run.act=%s;run.map=MT.makeMap(run);run.floor=7;MT.sceneFor=()=>'%s';MT.S.seal(run);MT.hud(1);MT.langUp(1);window.B=new MT.Battle(run,%s,'%s');B.start()}}"%(act,sc,json.dumps(foes.split(',')),kind))
            await pg.goto('http://127.0.0.1:8123/',wait_until='load');await pg.wait_for_function('window.B&&B.g&&B.g.ready&&B.g.turn===1',timeout=60000);await pg.wait_for_timeout(1500);await pg.evaluate('B.closeIns()');await pg.wait_for_timeout(900)
            P.append(Image.open(io.BytesIO(await pg.screenshot())).convert('RGB'));print(j,er);await c.close()
        await b.close()
    n=len(P);cols=2 if w>h else 5;cw=900 if w>h else 360;ch=round(cw*h/w);S=Image.new('RGB',(cols*cw,((n+cols-1)//cols)*ch))
    for i,a in enumerate(P):S.paste(a.resize((cw,ch),Image.LANCZOS),((i%cols)*cw,(i//cols)*ch))
    S.save(out,quality=86)
asyncio.run(main(sys.argv[1],sys.argv[2],sys.argv[3:]))
