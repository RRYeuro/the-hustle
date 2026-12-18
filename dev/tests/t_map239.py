from playwright.sync_api import sync_playwright
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':393,'height':852});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));J=pg.evaluate
  pg.goto('http://127.0.0.1:8765/index.html',wait_until='load');pg.wait_for_timeout(1500)
  J("()=>{startLife('val');document.getElementById('modal').hidden=true;S.tut73='skip';S.age=22;S.day=30;S.tp232={};S.cash=90000;S.owner=S.owner||{};S.owner[S.at]='me';S.traps={};S.traps[S.at]={w:'w1',g:null,sz:2};S.workers=[{id:'w1',name:'Rosa',hustle:5,loyal:6,wage:200,pct:100,stash:{},sq:{},held:640,sales:3}];S.h239=[{k:'hire',ti:S.at,id:'x1',name:'Juice',hustle:5,tier:'pr'}];S.inv.loud=10}")
  print('markers on map:',J("()=>(cityMap().match(/data-t239m/g)||[]).length"))
  J("()=>{document.body.insertAdjacentHTML('beforeend','<div id=mm style=\"position:fixed;top:60px;left:0;right:0;z-index:50;background:#0b0b10\">'+cityMap()+'</div>')}")
  J("()=>document.querySelector('#mm [data-t239m]').dispatchEvent(new MouseEvent('click',{bubbles:true}))");pg.wait_for_timeout(400)
  print('popup:',J("()=>document.getElementById('mcard').innerText.slice(0,160).replace(/\\n/g,' | ')"))
  pg.screenshot(path='/tmp/m239.png')
  c0=J("()=>S.cash");J("()=>document.querySelector('[data-t239p^=collect]').click()");pg.wait_for_timeout(300)
  print('collected',J("(c0)=>S.cash-c0",c0),'held',J("()=>S.workers[0].held"))
  print(errs);b.close()
