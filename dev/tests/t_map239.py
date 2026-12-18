from playwright.sync_api import sync_playwright
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':393,'height':852});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));J=pg.evaluate
  pg.goto('http://127.0.0.1:8765/index.html',wait_until='load');pg.wait_for_timeout(1500)
  J("()=>{startLife('val');document.getElementById('modal').hidden=true;S.tut73='skip';S.age=22;S.day=30;S.tp232={};S.cash=90000;S.owner=S.owner||{};S.owner[S.at]='me';S.traps={};S.traps[S.at]={w:'w1',g:null,sz:2};S.workers=[{id:'w1',name:'Rosa',hustle:5,loyal:6,wage:200,pct:100,stash:{},sq:{},held:640,sales:3}];S.h239=[{k:'hire',ti:S.at,id:'x1',name:'Juice',hustle:5,tier:'pr'}]}")
  print('svg markers gone:',J("()=>(cityMap().match(/data-t239m/g)||[]).length==0"))
  J("(i)=>openPlace('trap'+i)",J("()=>S.at"));pg.wait_for_timeout(400)
  t=J("()=>document.getElementById('mcard').innerText");print('existing popup + house row:','Staff and style'.lower() in t.lower(),'BIG HOUSE' in t.upper())
  pg.screenshot(path='/tmp/m239.png')
  J("()=>document.querySelector('[data-t239^=house]').click()");pg.wait_for_timeout(300)
  print('house modal opens:',J("()=>document.getElementById('mcard').innerText.toLowerCase().includes('how you sell')"))
  print(errs);b.close()
