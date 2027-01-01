# movie.py size name scenario [fps]: films real play in exact game time. Pictures go to /home/claude/mov/<name>/00001.jpg, what happened to log.json
import asyncio,sys,json,os,shutil,time,importlib.util
from playwright.async_api import async_playwright
SZ={'pc':(1280,720,1),'hd':(1600,900,1),'ipad':(1180,820,1),'phone':(390,844,1.5),'phonel':(844,390,1.5)}
size,name,scen=sys.argv[1:4];fps=float(sys.argv[4]) if len(sys.argv)>4 else 30
spec=importlib.util.spec_from_file_location('scenes','/home/claude/g/t/scenes.py');S=importlib.util.module_from_spec(spec);spec.loader.exec_module(S)
async def main():
    w,h,d=SZ[size];O=f'/home/claude/mov/{name}/';shutil.rmtree(O,ignore_errors=True);os.makedirs(O)
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required'])
        c=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=d,has_touch=size.startswith(('phone','ipad')));pg=await c.new_page();errs=[]
        pg.on('pageerror',lambda e:errs.append('PAGE '+str(e)[:300]));pg.on('console',lambda m:errs.append(m.text[:300]) if m.type=='error' and '404' not in m.text else None)
        await pg.add_init_script(path='/home/claude/g/t/vclock.js');init,ready,acts,total=S.get(scen,size);await pg.add_init_script(init)
        await pg.goto('http://127.0.0.1:8123/',wait_until='load');await pg.wait_for_function(ready,timeout=60000)
        await pg.evaluate("()=>{const A=MT.A;const F=A.fx;A.fx=(n,o)=>{VC.log.push([Math.round(VC.t),'fx',n,o&&o.v]);return F(n,o)};const M=A.music;A.music=(...k)=>{VC.log.push([Math.round(VC.t),'music',k[0]]);return M(...k)};window.MARK=(...k)=>VC.log.push([Math.round(VC.t),...k])}")
        await S.prep(pg,scen,size);await pg.evaluate('VC.start()');dt=1000/fps;t=0;i=0;Q=sorted(acts,key=lambda a:a[0]);t0=time.time();pos=[w/2,h/2]
        while t<total:
            while Q and Q[0][0]<=t:
                a=Q.pop(0)
                try:
                    r=await S.act(pg,a[1:],pos)
                    if isinstance(r,(int,float)) and r is not True and r>0:Q=[(x[0]+r,*x[1:]) for x in Q]
                except Exception as e:errs.append(f'act {a[:2]} {str(e)[:200]}')
            await pg.evaluate(f'VC.step({dt})');t+=dt;i+=1;await pg.screenshot(path=O+f'{i:05d}.jpg',type='jpeg',quality=80)
            if i%6==0 and await pg.evaluate('window.DONE&&VC.t-window.DONE>250'):break
        L=await pg.evaluate('VC.log');json.dump({'fps':fps,'log':L,'errs':errs,'lastErr':await pg.evaluate('MT.lastErr||null')},open(O+'log.json','w'),ensure_ascii=False)
        print(name,i,'pictures',round(time.time()-t0),'s; errors',list(dict.fromkeys(errs))[:5]);await b.close()
asyncio.run(main())
