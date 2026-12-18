from playwright.sync_api import sync_playwright
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':393,'height':852});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));J=pg.evaluate
  pg.goto('http://127.0.0.1:8765/index.html',wait_until='load');pg.wait_for_timeout(1500)
  J("()=>{startLife('val');document.getElementById('modal').hidden=true;S.tut73='skip';S.age=20;S.day=30;S.tp232={}}")
  for h in ['family','couch','gfplace','low','trailer','duplex']:
    print(h,J("(h)=>{S.home=h;return _canCook()}",h))
  J("()=>{S.home='family';b5().re=[{id:'dup',n:'Duplex',cost:45000,rent:300,v:45000,vac:0}]}");print('owns property:',J("()=>_canCook()"))
  print(errs);b.close()
