from playwright.sync_api import sync_playwright
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':393,'height':852});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));J=pg.evaluate
  pg.goto('http://127.0.0.1:8765/index.html',wait_until='load');pg.wait_for_timeout(1500)
  J("()=>{startLife('val');document.getElementById('modal').hidden=true;S.tut73='skip';S.noTips=1;S.age=22;S.day=40;S.cash=20000;S.soldiers=3;S.tp232={};S.custos=[{name:'Dre',loy:30}];tab='block';render()}")
  print('crews alive:',J("()=>(S.crews||[]).filter(c=>c&&c.alive).length"),'skin ok:',J("()=>!!window.l240"))
  g=J("()=>{const g=l240.create(true);return g&&{k:g.k,n:g.n,r:g.r}}");print('created',g)
  J("()=>{tab='block';render()}");pg.wait_for_timeout(200)
  print('row shown:',J("()=>document.body.innerText.toLowerCase().includes('are after')"))
  J("()=>l240.menu(0)");pg.wait_for_timeout(200)
  t=J("()=>document.getElementById('mcard').innerText.toLowerCase()");print('menu:','hit back' in t,'buy them back' in t,'let it go' in t)
  pg.screenshot(path='/tmp/pb240.png')
  J("()=>document.querySelector('[data-p240=buy]').click()");print('after buy q:',J("()=>l240.V().q.length"),'cash',J("()=>S.cash"))
  for k in ['hit','let']:
    J("()=>{S.soldiers=3;l240.create(true)}");J(f"()=>document.querySelector('[data-p240m]')&&0");J("()=>l240.menu(0)");J(f"()=>document.querySelector('[data-p240={k}]').click()");print(k,'q',J("()=>l240.V().q.length"),'won/lost',J("()=>[l240.V().won,l240.V().lost]"))
  J("()=>{l240.create(true);l240.V().q[0].d-=5;l240.dayRun()}");print('expired ok q',J("()=>l240.V().q.length"))
  J("()=>{for(let i=0;i<30;i++)nextDay()}");print(errs);b.close()
