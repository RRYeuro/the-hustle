from playwright.sync_api import sync_playwright
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':393,'height':852});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));J=pg.evaluate
  pg.goto('http://127.0.0.1:8765/index.html',wait_until='load');pg.wait_for_timeout(1500)
  J("()=>{startLife('val');document.getElementById('modal').hidden=true;S.tut73='skip';S.age=22;S.day=30;S.tp232={};S.cash=90000;S.soldiers=3;crewList();S.owner=S.owner||{};S.owner[S.at]='me';S.heat=10}")
  # open via panel html
  html=J("()=>paneTraps()");print('panel has House/Medium btns:', 'data-t239="open:' in html, 'Medium' in html)
  J("()=>{document.querySelector('[data-t239]')&&0}")
  # open a medium house through click handler
  bi=J("()=>S.at")
  J("(bi)=>{const d=document.createElement('button');d.dataset.t239='open:'+bi+':1';document.body.appendChild(d);d.click();d.remove()}",bi)
  print('size',J("(bi)=>S.traps[bi].sz",bi),'cash',J("()=>S.cash"))
  # worker + stash
  J("(bi)=>{const w={id:'w1',name:'Rosa',hustle:5,loyal:6,wage:200,pct:100,stash:{},sq:{},held:0,sales:0};S.workers=[w];S.traps[bi].w='w1';S.inv.loud=40;S.q.loud=S.q.loud||3}",bi)
  # gang + hire
  J("(bi)=>{const m=crewList()[0];const d=document.createElement('button');d.dataset.t239='gang:'+bi+':'+m.name;document.body.appendChild(d);d.click();d.remove()}",bi)
  print('gang hands',J("(bi)=>H239()",bi) if False else J("(bi)=>S.h239.filter(h=>h.k==='gang').length",bi),'crew busy',J("()=>crewList()[0].busy&&crewList()[0].busy.r"))
  J("(bi)=>{const c=l239.pool()[0];const d=document.createElement('button');d.dataset.t239='hire:'+bi+':'+c.id+':sw';document.body.appendChild(d);d.click();d.remove()}",bi)
  print('hired',J("()=>S.h239.filter(h=>h.k==='hire').length"))
  J("(bi)=>l239.houseModal(bi)",bi);print('modal ok',J("()=>document.getElementById('mcard').innerText.includes('Hired hands')"))
  # technique: drive thru needs medium OK
  J("(bi)=>{const d=document.createElement('button');d.dataset.t239='tech:'+bi+':drive';document.body.appendChild(d);d.click();d.remove()}",bi)
  print('tech',J("(bi)=>S.traps[bi].tech",bi))
  # compare output with and without hands (same seed-ish): run day
  J("()=>{document.getElementById('modal').hidden=true}")
  m0=J("()=>S.cash");h0=J("()=>S.workers[0].held||0");J("()=>runTraps()");print('held after',J("()=>S.workers[0].held"),'cash delta',J("(m0)=>S.cash-m0",m0),'hustle restored',J("()=>S.workers[0].hustle"),'(want 5)')
  print('log',J("()=>S.log.slice(0,5).map(l=>l.t)"))
  # no worker => hands released
  J("(bi)=>{S.traps[bi].w=null}",bi);J("()=>runTraps()");print('released',J("()=>S.h239.length"),'crew busy cleared',J("()=>!crewList()[0].busy"))
  # pizza requires car
  print('pizza reason:',J("(bi)=>l239.techOk(bi,S.traps[bi],'pizza')",bi))
  J("()=>{document.getElementById('modal').hidden=true;render()}")
  print(errs);b.close()
