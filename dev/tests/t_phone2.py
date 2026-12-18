from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':393,'height':852});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('http://localhost:8765/index.html');pg.wait_for_timeout(1500)
    pg.evaluate("startLife('slick')");pg.wait_for_timeout(300)
    pg.evaluate("document.querySelector('#tgo')&&document.querySelector('#tgo').click()");pg.wait_for_timeout(300)
    pg.evaluate("S.tut73='done';S.noTips=1;window.l73start=()=>{};S.cash=3000;S.day=20;S.age=19;S.lvl=6;document.getElementById('modal').hidden=true;render()")
    pg.wait_for_timeout(300)
    pg.evaluate("document.getElementById('phtab').click()");pg.wait_for_timeout(500);pg.screenshot(path='/tmp/ph2.png',full_page=False)
    print(pg.evaluate("document.querySelector('#phtab').className+' | tab='+(typeof S.tab!=='undefined'?S.tab:'?')"))
    pg.evaluate("document.getElementById('modal').hidden=true")
    # More tab for other phone
    pg.evaluate("[...document.querySelectorAll('button')].find(b=>/More/.test(b.textContent)).click()");pg.wait_for_timeout(500);pg.screenshot(path='/tmp/ph3.png')
    print(pg.evaluate("[...document.querySelectorAll('#modal button,#mcard button,.pane button')].map(b=>b.textContent.trim().slice(0,18)).slice(0,40).join(' | ')"))
    print(errs);b.close()
