from playwright.sync_api import sync_playwright
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':393,'height':852});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));J=pg.evaluate
  pg.goto('http://127.0.0.1:8765/index.html',wait_until='load');pg.wait_for_timeout(1500)
  J("()=>{startLife('val');document.getElementById('modal').hidden=true;S.tut73='skip';S.age=22;S.day=60;S.cash=40000;S.tp232={};S.rl={law:0,store:50,d:{}}}")
  print('contact before 60:',J("()=>_MC().some(x=>x.n==='Raj')"),'(want False)')
  J("()=>{S.rl.store=60;l237.dayTick()}")
  print('contact at 60:',J("()=>_MC().some(x=>x.n==='Raj')"),'(want True)','intro text:',J("()=>(S.inbox||[]).some(m=>m.f==='Raj')"))
  print('stock keys:',J("()=>l237.cat()"))
  J("()=>{window._mth='Raj'}")
  h=J("()=>l50friend('Raj')");print('thread has order buttons:',h.count('data-r237="buy:'),'locked plate shown:','Relationship 80' in h)
  c0=J("()=>S.cash");J("()=>{const it=l237.item('vest');S.cash-=it.c;l237.X().q.push({k:'vest',day:S.day+1})}")
  print('order queued',J("()=>l237.X().q.length"))
  J("()=>{S.day+=1;shipDay()}");print('vest after delivery:',J("()=>S.vest"),'queue',J("()=>l237.X().q.length"),'dq',J("()=>l237.X().dq.length"))
  J("()=>{S.rl.store=80;S.vest=1}");print('plate price with vest:',J("()=>l237.item('plate').c"),'(want 4500)')
  J("()=>{const it=l237.item('plate');it.give()}");print('vest level',J("()=>S.vest"),'vcut(100)=',J("()=>vcut(100)"),'(want 50)')
  J("()=>{const it=l237.item('sw');S.cash-=it.c;it.give()}");print('switchy owned',J("()=>!!S.guns.switchy"))
  # thread kb through real renderer
  J("()=>{S.rl.store=80}")
  kb=J("()=>{const t={n:'Raj',tx:[]};return window.l91kb?l91kb(t):null}");print('l91kb has raj opts:',bool(kb and 'data-r237' in kb))
  # store in person rows
  J("()=>{S.at=1;S.vest=0;delete S.guns.switchy;openPlace('store')}");pg.wait_for_timeout(300)
  print('store rows:',J("()=>[...document.querySelectorAll('#mcard [data-r237]')].length"))
  J("()=>{document.querySelector('#mcard [data-r237=\"here:sw\"]').click()}");pg.wait_for_timeout(400)
  print('bought switchy in person',J("()=>!!S.guns.switchy"))
  # popup after delivery
  J("()=>{document.getElementById('modal').hidden=true;l237.X().dq.push({k:'ak'});render()}");pg.wait_for_timeout(1800)
  J("()=>{document.getElementById('modal').hidden=true;render()}");pg.wait_for_timeout(2500)
  print('DBG',J("()=>({hid:document.getElementById('modal').hidden,txt:document.getElementById('mcard').innerText.slice(0,80),dq:l237.X().dq.length,over:S.over,ha:S.ha,FF:window.FF,inJail:S.inJail})"))
  print('delivery popup shown',J("()=>!document.getElementById('modal').hidden&&document.getElementById('mcard').innerText.toLowerCase().includes('landed')"))
  # prison hold
  J("()=>{document.getElementById('modal').hidden=true;l237.X().dq=[];l237.X().q.push({k:'ak',day:S.day});S.inJail=1;l237.dayTick()}");print('held in jail',J("()=>l237.X().q.length"),'(want 1)')
  print('errors',errs);b.close()
