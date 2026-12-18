from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':393,'height':852});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('http://localhost:8765/index.html');pg.wait_for_timeout(1500)
    pg.evaluate("startLife('slick')");pg.wait_for_timeout(300)
    pg.evaluate("document.querySelector('#tgo')&&document.querySelector('#tgo').click()");pg.wait_for_timeout(300)
    pg.evaluate("S.tut73='done';S.noTips=1;window.l73start=()=>{};S.cash=3000;S.day=20")
    pg.evaluate("render()");pg.wait_for_timeout(300)
    print(pg.evaluate("[...document.querySelectorAll('button,[data-tab],.tab')].map(b=>(b.dataset.tab||b.id||'')+':'+b.textContent.trim().slice(0,14)).filter(x=>x.length>2).slice(0,40).join(' | ')"))
    pg.screenshot(path='/tmp/ph0.png')
    pg.keyboard.press('p');pg.wait_for_timeout(500);pg.screenshot(path='/tmp/ph1.png')
    print(pg.evaluate("document.querySelector('#mcard')?document.querySelector('#mcard').innerText.slice(0,200):'no modal'"))
    print(errs);b.close()
