from playwright.sync_api import sync_playwright
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':393,'height':852});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));J=pg.evaluate
  pg.goto('http://127.0.0.1:8765/index.html',wait_until='load');pg.wait_for_timeout(1500)
  J("()=>{startLife('val');document.getElementById('modal').hidden=true;S.tut73='skip';S.noTips=1;S.age=26;S.day=90;S.cash=500000;S.clean=500000;S.rapOn=1;S.tp232={}}")
  print('map size',J("()=>window.l242.count"))
  for nm in ['Car lot','The mall','Pawn shop','Real estate office','Corner store','Pharmacy']:
    J("(n)=>{const p=PLACES.find(x=>x.name===n);S.at=p.bi;document.getElementById('modal').hidden=true;openPlace(p.id)}",nm);pg.wait_for_timeout(500)
    r=J("()=>{const rows=[...document.querySelectorAll('#mcard .row')];return [rows.length,rows.filter(r=>r.querySelector('img')).length,rows.filter(r=>!r.querySelector('img')).map(r=>(r.querySelector('.t')||{}).textContent).slice(0,8)]}");print(nm,r)
    if nm in('The mall','Car lot'):pg.screenshot(path='/tmp/shop_'+nm.replace(' ','')+'.png')
  print(errs);b.close()
