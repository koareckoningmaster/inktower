from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader']);g=b.new_page(viewport={'width':900,'height':600});g.goto('http://127.0.0.1:8123/index.html?t');g.wait_for_timeout(2500)
    print(g.evaluate("""()=>{const o={};const C=MT.CARDS||MT.C;if(!C)return Object.keys(MT).filter(k=>/card/i.test(k)).join(' ');for(const k in C){const f=MT.frame(C[k]);(o[f]=o[f]||[]).push(k)}return o}"""));b.close()
