from playwright.sync_api import sync_playwright
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':393,'height':852});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));J=pg.evaluate
  pg.goto('http://127.0.0.1:8765/index.html',wait_until='load');pg.wait_for_timeout(1500)
  J("""()=>{startLife('val');document.getElementById('modal').hidden=true;S.tut73='skip';S.age=24;S.school='out';S.day=80;S.tp232={};S.noTips=1;S.tips={};S.cash=250000;S.owner=S.owner||{};for(let i=0;i<BLOCKS.length;i++)S.owner[i]='me';
   S.workers=[{id:'w1',name:'Rosa',hustle:5,loyal:6,wage:200,pct:100,stash:{},sq:{},held:640,sales:7}];S.traps={};S.traps[0]={w:'w1',g:null,sz:2};tab='spots';render()}""")
  pg.wait_for_timeout(500)
  print('fm26 map present:',J("()=>!!document.getElementById('fm26')"),'| svg city map present:',J("()=>!!document.querySelector('#pane svg[aria-label=\"City map\"]')"))
  print('t239m markers in DOM:',J("()=>document.querySelectorAll('[data-t239m]').length"),'visible:',J("()=>[...document.querySelectorAll('[data-t239m]')].filter(e=>{const r=e.getBoundingClientRect();return r.width>0&&r.height>0}).length"))
  print('fm26 buttons:',J("()=>document.querySelectorAll('#fm26 .mapp').length"))
  pg.screenshot(path='/tmp/mv239.png');print(errs);b.close()
