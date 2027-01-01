# cuts.py size out kinds[,..]  : every way from one place to the next, moment by moment, over a real scene
import asyncio,sys,json,io
from PIL import Image,ImageDraw
from playwright.async_api import async_playwright
SZ={'pc':(1280,720),'phone':(390,844),'phonel':(844,390)}
size,out=sys.argv[1:3];kinds=sys.argv[3].split(',');TO={'gate':'boss','cloth':'shop','burn':'rest','tags':'elite','drip':'end0','dawn':'end1','mist':'spirit','ink':'enemy','shutter':'boss','data':'spirit','train':'shop'}
async def main():
    w,h=SZ[size]
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader'])
        c=await b.new_context(viewport={'width':w,'height':h});pg=await c.new_page();errs=[]
        pg.on('pageerror',lambda e:errs.append('PAGE '+str(e)[:300]));pg.on('console',lambda m:errs.append(m.text[:400]) if m.type=='error' else None)
        await pg.add_init_script("window.MT={SHOT:1,testHook(){window.OK=1}}");await pg.goto('http://127.0.0.1:8123/');await pg.wait_for_function('window.OK',timeout=60000)
        await pg.evaluate("async()=>{const S=MT.stage;await MT.setScene('bg_act2',2,0);S.on=true;const u=MT.u;const a=S.unit({name:'hero_idle',x:MT.W*.24,y:MT.H*.64,h:330*u,z:50}),q=S.unit({name:'boss_jeongisu',x:MT.W*.74,y:MT.H*.64,h:380*u,z:40});await Promise.all(S.units.map(x=>S.load('img/u/'+x.base+'.webp')));for(const k of ['gate','cloth','mist','tear','wave','tags','birds','climb'])await 0;MT.WAYS.frame('ink',0,.01,{c:[.5,.5],sd:.3});for(const k of ['shutter','gate','cloth','mist','tear','wave','tags','birds','climb'])await MT.WAYS.pic(k);}")
        T=[.06,.2,.34,.48,.62,.76,.9,1.];tw=230 if w>h else 150;th=int(tw*h/w);rows=[]
        for k in kinds:
            for d in (0,1):
                if k=='drip' and d:continue
                await pg.evaluate("window.KK={c:[.5,.5],sd:.37,T0:1.3}")
                for i,t in enumerate(T):
                    await pg.evaluate(f"MT.WAYS.frame('{k}',{d},{t},window.KK,'{TO.get(k,'')}')");im=Image.open(io.BytesIO(await pg.screenshot(type='jpeg',quality=85))).resize((tw,th),Image.LANCZOS)
                    if i==0:row=Image.new('RGB',(tw*len(T),th))
                    row.paste(im,(i*tw,0))
                ImageDraw.Draw(row).text((4,3),f"{k} {'opens' if d else 'covers'}",fill=(255,230,60));rows.append(row)
        S=Image.new('RGB',(rows[0].width,sum(r.height+3 for r in rows)));y=0
        for r in rows:S.paste(r,(0,y));y+=r.height+3
        S.save(out,quality=88);print(S.size,'errors',list(dict.fromkeys(errs))[:6]);await b.close()
asyncio.run(main())
