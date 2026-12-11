from playwright.sync_api import sync_playwright
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':393,'height':852});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));J=pg.evaluate
  pg.goto('http://127.0.0.1:8765/index.html',wait_until='load');pg.wait_for_timeout(1500)
  J("()=>{startLife('shade');document.getElementById('modal').hidden=true;S.age=25;S.cash=50000;S.day=30;S.tp232={};const nm=CONNECTS[0];addConnect({name:nm,from:-1,last:-9});CMODE[nm]='mail';Math.random=()=>0.9;connectBuy(conList()[0],GOODS[0],GOODS[0].step||1);document.getElementById('modal').hidden=true;S.dq233=[];S.ship.forEach(p=>p.day=S.day);S.pr={start:S.day,len:30,until:S.day+30,place:'county jail',charge:'x'};S.inJail=1;shipDay();render()}")
  for i in range(6):
    pg.wait_for_timeout(1500)
    t=J("()=>document.getElementById('modal').hidden?'(hidden)':document.getElementById('mcard').innerText")
    print(i,t[:120].replace('\n',' | '))
    if 'Delivery' in t:break
    J("()=>{document.getElementById('modal').hidden=true;render()}")
  print(J("()=>({pr:!!S.pr,q:S.dq233.length,ship:S.ship.length})"),errs);b.close()
