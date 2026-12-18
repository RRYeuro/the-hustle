from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1280,'height':800});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('http://localhost:8765/index.html');pg.wait_for_timeout(1500)
    pg.evaluate("startLife('slick')");pg.wait_for_timeout(300)
    pg.evaluate("document.querySelector('#tgo')&&document.querySelector('#tgo').click()");pg.wait_for_timeout(300)
    pg.evaluate("S.tut73='done';S.noTips=1;window.l73start=()=>{};S.cash=9000;S.day=60;S.age=21;S.lvl=14;S.rep=500;S.custos=[{name:'A',n:3}];document.getElementById('modal').hidden=true;render()")
    pg.evaluate("document.getElementById('phtab').click()");pg.wait_for_timeout(400)
    pg.evaluate("document.getElementById('modal').hidden=true");pg.mouse.click(640,600);pg.wait_for_timeout(500)
    icons=pg.evaluate("[...document.querySelectorAll('[data-rph],.ph-app,[data-ph]')].map(b=>(b.dataset.rph||b.dataset.ph||b.className)+':'+b.textContent.trim().slice(0,14))")
    print(icons)
    for k in [i.split(':')[0] for i in icons][:20]:
        pg.evaluate("document.getElementById('modal').hidden=true")
        r=pg.evaluate("""(k)=>{const b=document.querySelector('[data-rph="'+k+'"]');if(!b)return 'nob';b.click();const t=document.body.innerText;return {trap:/Trap phone/.test(t),open:/I.m open/.test(t),len:t.length}}""",k)
        print(k,r)
        pg.evaluate("(()=>{const b=document.querySelector('.ph-back,[data-phback],#phback');if(b)b.click()})()")
    print(pg.evaluate("typeof panePhone+' '+typeof phoneHTML+' '+typeof window._rph"));print(errs);b.close()
