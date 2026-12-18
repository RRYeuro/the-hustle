from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1280,'height':800});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('http://localhost:8765/index.html');pg.wait_for_timeout(1500)
    pg.evaluate("startLife('slick')");pg.wait_for_timeout(300)
    pg.evaluate("document.querySelector('#tgo')&&document.querySelector('#tgo').click()");pg.wait_for_timeout(300)
    pg.evaluate("S.tut73='done';S.noTips=1;window.l73start=()=>{};S.cash=9000;S.day=60;S.age=21;S.lvl=14;S.rep=500;S.custos=[{name:'A',n:3}];document.getElementById('modal').hidden=true;render()")
    for k in ['news','rides','backer','hustle','social','messages','modern','turf','contacts']:
        pg.evaluate("document.getElementById('modal').hidden=true;render()")
        pg.evaluate("document.getElementById('phtab').click()");pg.wait_for_timeout(250)
        pg.evaluate("document.getElementById('modal').hidden=true");pg.mouse.click(640,600);pg.wait_for_timeout(250)
        r=pg.evaluate("""(k)=>{const b=document.querySelector('[data-rph="'+k+'"]');if(!b)return 'nob';b.click();return 1}""",k)
        pg.wait_for_timeout(350)
        t=pg.evaluate("(()=>{const e=document.querySelector('#view,.pane,#main')||document.body;return document.body.innerText})()")
        i=t.find('PHONE')
        print(k,r,'| trapphone' if 'Trap phone' in t else '','| open' if "I'm open" in t else '', '|',t.replace('\n',' / ')[600:760])
    print(errs);b.close()
