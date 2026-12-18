from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':393,'height':852});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('http://localhost:8765/index.html');pg.wait_for_timeout(1500)
    pg.evaluate("startLife('slick')");pg.wait_for_timeout(300)
    pg.evaluate("document.querySelector('#tgo')&&document.querySelector('#tgo').click()");pg.wait_for_timeout(300)
    pg.evaluate("S.tut73='done';S.noTips=1;window.l73start=()=>{};S.cash=2000;S.day=20;S.heat=30")
    res=[]
    for i in range(7):
        for o in range(2):
            r=pg.evaluate("""([i,o])=>{S.cash=2000;S.heat=30;streetEvent(i);const t=document.querySelector('#mcard h2').textContent;const btn=document.querySelector('[data-d248="'+o+'"]');if(!btn)return t+' nobtn';btn.click();return t+' ok cash='+S.cash+' heat='+S.heat+' bad='+(isNaN(S.cash)||S.cash<0)}""",[i,o])
            res.append(r)
    print('\n'.join(res))
    # follow-ups
    out=pg.evaluate("""()=>{const m=S.sev;S.cash=2000;S.day=40;m.tipIgn=30;m.fh=30;m.fhAmt=150;m.fhDone=0;m.wr={d:30,n:'Mr. Hale'};m.wk=39;m.nh=30;m.nno=2;m.fb=30;l248.follow();return {log:S.log.slice(0,8).map(x=>x.t),cash:S.cash,heat:S.heat,sev:JSON.stringify(m)}}""")
    print(out)
    # 60 days
    pg.evaluate("S.heat=10;for(let i=0;i<60;i++){try{shipDay()}catch(e){}}")
    print('errs',errs);b.close()
