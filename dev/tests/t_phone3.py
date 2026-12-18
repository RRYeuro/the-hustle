from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1280,'height':800});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('http://localhost:8765/index.html');pg.wait_for_timeout(1500)
    pg.evaluate("startLife('slick')");pg.wait_for_timeout(300)
    pg.evaluate("document.querySelector('#tgo')&&document.querySelector('#tgo').click()");pg.wait_for_timeout(300)
    pg.evaluate("S.tut73='done';S.noTips=1;S.tips=0;window.l73start=()=>{};S.cash=3000;S.day=20;S.age=19;S.lvl=6;document.getElementById('modal').hidden=true;render()")
    pg.evaluate("document.getElementById('phtab').click()");pg.wait_for_timeout(500)
    pg.evaluate("document.getElementById('modal').hidden=true")
    pg.mouse.click(640,600);pg.wait_for_timeout(600);pg.screenshot(path='/tmp/ph5.png')
    print(pg.evaluate("[...document.querySelectorAll('[data-rph]')].map(b=>b.dataset.rph+':'+b.textContent.trim()).join(' | ')"))
    print(errs);b.close()
