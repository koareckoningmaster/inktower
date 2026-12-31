import asyncio,json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader'])
        c2=await b.new_context(viewport={'width':390,'height':844},has_touch=True);p2=await c2.new_page();p2.on('pageerror',lambda e:print('ERR',e));p2.on('console',lambda m:print('C',m.text) if m.type=='error' else None);await p2.goto('http://127.0.0.1:8123/');await p2.wait_for_timeout(1500)
        code=await p2.evaluate("()=>{const o=JSON.parse(JSON.stringify(MT.box));o.meta={pts:77,taught:1};o.set.name='김하늘';return btoa(unescape(encodeURIComponent(JSON.stringify(o))))}")
        await p2.evaluate("()=>MT.openSettings()");await p2.wait_for_timeout(300);await p2.evaluate("()=>[...document.querySelectorAll('.setp .btn')].find(x=>x.textContent.includes('저장 코드')).click()");await p2.wait_for_timeout(300)
        await p2.locator('textarea.cod').fill(code)
        await p2.screenshot(path='code1.png')
        await p2.evaluate("()=>[...document.querySelectorAll('.act .btn')].find(x=>x.textContent.includes('가져오기')).click()");await p2.wait_for_timeout(500)
        await p2.screenshot(path='code2.png');print(await p2.evaluate("()=>[...document.querySelectorAll('#modal .btn')].map(x=>x.textContent)"),await p2.evaluate("()=>document.querySelector('#toast').textContent"))
        await p2.evaluate("()=>[...document.querySelectorAll('#modal .btn')].filter(x=>x.textContent.includes('Yes')).pop().click()");await p2.wait_for_timeout(2500)
        print(await p2.evaluate("()=>[MT.box.meta,MT.name(),!!document.querySelector('#modal').lastElementChild]"));await b.close()
asyncio.run(main())
