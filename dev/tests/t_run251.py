from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('http://localhost:8765/index.html');pg.wait_for_timeout(1500);ev=pg.evaluate
    ev("startLife('tank')");pg.wait_for_timeout(200)
    ev("S.tut73='done';S.noTips=1;S.cash=50000;S.day=30;S.age=18;document.getElementById('modal').hidden=true;render()")
    print('odds cold/burning hustle3/9',ev("(()=>{const w={hustle:3},v={hustle:9},o=[];for(const h of [10,85]){S.heat=h;o.push(l251.catchOdds(w).toFixed(3),l251.catchOdds(v).toFixed(3))}return o})()"))
    ev("S.workers=[{id:'A1',name:'Lil Dre',hustle:4,loyal:5,wage:200,sales:0,from:0}];S.traps=S.traps||{};S.owner[0]='me';S.traps[0]={w:'A1'};S.inv.loud=200")
    ev("S.workers[0].f251=1;try{runTraps()}catch(e){console.log(e)}");pg.wait_for_timeout(1200)
    print('caught',ev("JSON.stringify(S.workers[0].jail)"),ev("S.traps[0].w"),ev("document.querySelector('#mcard h2')&&document.querySelector('#mcard h2').textContent"))
    ev("document.getElementById('modal').hidden=true")
    h=ev("paneTraps()");print('locked row','Locked up' in h,'Bond out' in h)
    ev("(()=>{const x=document.createElement('button');x.dataset.j251='books';x.dataset.id='A1';document.body.appendChild(x);x.click();x.remove()})()")
    print('books loyal',ev("S.workers[0].loyal"))
    ev("(()=>{const x=document.createElement('button');x.dataset.j251='bond';x.dataset.id='A1';document.body.appendChild(x);x.click();x.remove()})()")
    print('bonded',ev("[S.workers[0].jail.out,S.workers[0].low===S.day]"))
    ev("document.getElementById('modal').hidden=true")
    print('snitch odds',ev("l251.snitchOdds(S.workers[0]).toFixed(2)"))
    # court runs
    res={}
    for i in range(40):
        r=ev("""()=>{S.workers=[{id:'B',name:'Moe',hustle:4,loyal:5,sales:0,from:0,jail:{d:S.day,court:S.day,bond:2000,books:S.day-20,out:0,st:'county'}}];S.heat=30;delete S.x8;l251.tick();document.getElementById('modal').hidden=true;const w=S.workers[0];return !w?'snitch':w.jail?w.jail.st:'walked'}""")
        res[r]=res.get(r,0)+1
    print('court neglected',res)
    r=ev("""()=>{S.workers=[{id:'B',name:'Moe',hustle:4,loyal:5,sales:0,from:0,jail:{d:S.day,court:S.day,bond:2000,books:S.day-20,out:0,st:'county'}}];S.workers[0].f251s=1;S.heat=30;l251.tick();return [S.workers.length,S.heat,!!(S.x8&&S.x8.case)]}""");print('snitch',r)
    pg.wait_for_timeout(1200);print(ev("document.querySelector('#mcard h2')&&document.querySelector('#mcard h2').textContent"))
    ev("document.getElementById('modal').hidden=true;devPanel()");print('dev',ev("document.querySelectorAll('[data-d251]').length"))
    print('errs',errs);b.close()
