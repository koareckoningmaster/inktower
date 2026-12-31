# record a moment frame by frame: slow the game down, then take pictures
import asyncio,sys,json
from playwright.async_api import async_playwright
from PIL import Image
import io
async def main(name,init,ready,action,n,gap,crop):
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader'])
        pg=await (await b.new_context(viewport={'width':1600,'height':900})).new_page()
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:errs.append(m.text) if m.type=='error' and '404' not in m.text else None)
        await pg.add_init_script(init);await pg.goto('http://127.0.0.1:8123/');await pg.wait_for_function(ready,timeout=30000)
        await pg.wait_for_timeout(700)
        await pg.evaluate("()=>{MT.spd=.1;MT.stage.scale=.1}")
        await pg.evaluate(action)
        await pg.wait_for_timeout(int(a.get('skip',0)))
        fr=[]
        t=0
        for i in range(n):
            fr.append(Image.open(io.BytesIO(await pg.screenshot(type='jpeg',quality=80))).convert('RGB'))
            await pg.wait_for_timeout(gap)
        w,h=crop[2]-crop[0],crop[3]-crop[1]
        cols=int(a.get('cols',3));W=1560//cols;sc=W/w;H=int(h*sc)
        sh=Image.new('RGB',(W*cols,H*((n+cols-1)//cols)))
        for i,f in enumerate(fr):sh.paste(f.crop(crop).resize((W,H),Image.LANCZOS),((i%cols)*W,(i//cols)*H))
        sh.save('/home/claude/g/t/'+name+'.jpg',quality=84)
        print('errors:',errs[:5], await pg.evaluate("()=>MT.lastErr"))
        await b.close()
a=json.load(open(sys.argv[1]))
asyncio.run(main(a['name'],a['init'],a['ready'],a['action'],a.get('n',16),a.get('gap',60),a.get('crop',[0,60,1600,660])))
