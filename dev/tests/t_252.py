from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('http://localhost:8765/index.html');pg.wait_for_timeout(1500);ev=pg.evaluate
    ev("startLife('lucky')");pg.wait_for_timeout(200)
    ev("S.tut73='done';S.noTips=1;S.cash=50000;S.clean=50000;S.day=30;S.age=18;document.getElementById('modal').hidden=true;render()")
    ev("S.workers=[{id:'A1',name:'Lil Dre',hustle:4,loyal:8,wage:200,sales:0,from:0,jail:{d:30,court:35,bond:3000,books:20,out:0,st:'county'}}]")
    h=ev("paneTraps()");print('cole btn','Cole takes the case' in h)
    clk=lambda a:ev("(()=>{const x=document.createElement('button');x.dataset.j251='%s';x.dataset.id='A1';document.body.appendChild(x);x.click();x.remove()})()"%a)
    clk('cole');print('cole on',ev("[S.workers[0].jail.cole,S.clean]"));clk('books');pg.wait_for_timeout(1200)
    print('visit',ev("document.querySelector('#mcard h2')&&document.querySelector('#mcard h2').textContent"),ev("document.querySelector('#mcard p')&&document.querySelector('#mcard p').textContent.slice(-60)"))
    ev("document.getElementById('modal').hidden=true")
    print('odds with cole',ev("l251.snitchOdds(S.workers[0]).toFixed(2)"))
    res={}
    for i in range(40):
        r=ev("""()=>{S.workers=[{id:'B',name:'Moe',hustle:4,loyal:5,sales:0,from:0,jail:{d:S.day,court:S.day,bond:2000,books:S.day,out:0,st:'county',cole:1}}];l251.tick();document.getElementById('modal').hidden=true;const w=S.workers[0];return !w?'snitch':w.jail?w.jail.st+(w.jail.rel-S.day):'walked'}""")
        k=r if not r.startswith('prison') else 'prison';res[k]=res.get(k,0)+1
    print('court w/ cole',res)
    ev("S.cands=[{name:'Ty',hustle:8,loyal:5,wage:100},{name:'Bo',hustle:2,loyal:5,wage:100}];S.candDay=S.day")
    t=ev("document.body.innerHTML.length");html=ev("(()=>{try{return paneTraps()+paneCrew()+(typeof paneBlock==='function'?paneBlock():'')}catch(e){return String(e)}})()")
    print('risk tags','Careful' in html or 'Sloppy' in html)
    ev("S.g252={};S.heat=60;S.home='apt';S.owner[1]='me';document.getElementById('modal').hidden=true;l252.check()");print('guide1',ev("document.querySelector('#mcard h2').textContent"))
    ev("document.getElementById('g252ok').click();l252.check()");print('guide2',ev("document.querySelector('#mcard h2').textContent"))
    print('errs',errs);b.close()
