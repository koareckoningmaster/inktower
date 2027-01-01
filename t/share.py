# share.py: the picture that messengers show next to the link, taken from the title screen (1200 x 630)
import asyncio,io
from PIL import Image
from playwright.async_api import async_playwright
H="window.MT={SHOT:1,VEXT:'.webm',testHook(){MT.box.meta.taught=1;MT.box.meta.pts=500;MT.S.setStart(0,0,0);MT.run=null;MT.title()}};"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader'])
        pg=await (await b.new_context(viewport={'width':1200,'height':630},device_scale_factor=2)).new_page()
        await pg.add_init_script(H);await pg.goto('http://127.0.0.1:8123/',wait_until='load');await pg.wait_for_function("window.MT&&MT.stage&&MT.stage.bg.a&&document.querySelector('.lg1')",timeout=40000)
        await pg.add_style_tag(content=".menu,.dday{display:none!important}.lg1{left:5%!important;top:8%!important}.lg1 b{font-size:150px!important}.lg1 small{font-size:30px!important}.off{animation:none!important}")
        await pg.wait_for_timeout(2600);z=await pg.screenshot(type='png');im=Image.open(io.BytesIO(z)).convert('RGB').resize((1200,630),Image.LANCZOS);im.save('/home/claude/g/app/img/share.jpg',quality=86,optimize=True,progressive=True);await b.close()
asyncio.run(main())
