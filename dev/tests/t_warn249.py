from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':393,'height':852});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('http://localhost:8765/index.html');pg.wait_for_timeout(1500)
    pg.evaluate("startLife('slick')");pg.wait_for_timeout(300)
    pg.evaluate("document.querySelector('#tgo')&&document.querySelector('#tgo').click()");pg.wait_for_timeout(300)
    pg.evaluate("S.tut73='done';S.noTips=1;window.l73start=()=>{};S.cash=3000;S.day=20;S.heat=60")
    for k,fn in [('raid','raidWarn()'),('amb',"(()=>{S.crews=S.crews||[];const c=S.crews[0];if(!c)return 'nocrews';c.beef=45;ambWarn(c)})()"),('crew',"(()=>{S.crewM=S.crewM||[];if(!S.crewM.length)S.crewM.push({name:'Test',loy:20,sk:{}});crewWarn(S.crewM[0])})()")]:
        r=pg.evaluate("l249."+fn if False else "("+("l249.raidWarn" if k=='raid' else "0")+")")
        pass
    out=[]
    for i in range(3):
        pg.evaluate("S.cash=3000;S.heat=60;l249.raidWarn()")
        h=pg.evaluate("document.querySelector('#mcard h2').textContent")
        pg.evaluate("document.querySelector('[data-d249=\"%d\"]').click()"%i)
        out.append((h,pg.evaluate("S.cash+' '+S.heat+' '+JSON.stringify(S.w249.pend)")))
    print(out)
    # raid with acted warning
    r=pg.evaluate("""()=>{let saved=0,hit=0;for(let i=0;i<40;i++){S.cash=3000;S.heat=60;S.w249.pend={kind:'raid',d:S.day,acted:1};const lg=S.log.length;try{raid()}catch(e){}if(S.log[0]&&/listened to the warning/.test(S.log[0].t))saved++;else hit++;document.getElementById('modal').hidden=true}return {saved,hit}}""")
    print('raid acted',r)
    r=pg.evaluate("""()=>{const c=(S.crews||[]).find(x=>x.alive!==false)||(S.crews||[])[0];if(!c)return 'no crews';c.beef=45;l249.ambWarn(c);const h=document.querySelector('#mcard h2').textContent;document.querySelector('[data-d249="1"]').click();return h}""")
    print('amb',r)
    r=pg.evaluate("""()=>{S.crewM=S.crewM||[];if(!S.crewM.length)S.crewM.push({name:'Test',loy:20,sk:{}});const m=S.crewM[0];m.loy=20;l249.crewWarn(m);const h=document.querySelector('#mcard h2').textContent;document.querySelector('[data-d249="0"]').click();return h+' loy='+m.loy}""")
    print('crew',r)
    pg.evaluate("S.heat=60;for(let i=0;i<80;i++){try{shipDay()}catch(e){}document.getElementById('modal').hidden=true}");pg.wait_for_timeout(1500)
    print('errs',errs);b.close()
