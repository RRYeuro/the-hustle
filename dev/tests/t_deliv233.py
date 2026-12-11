from playwright.sync_api import sync_playwright
R=[]
def ok(n,c):R.append(c);print(('PASS ' if c else 'FAIL ')+n)
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':393,'height':852});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:m.type=='error' and errs.append(m.text))
  pg.goto('http://127.0.0.1:8765/index.html',wait_until='load');pg.wait_for_timeout(1500);J=pg.evaluate
  J("()=>{startLife('shade');document.getElementById('modal').hidden=true;S.age=25;S.cash=50000;S.day=30;S.tp232={};S.known=S.known&&S.known.length?S.known:[0];const nm=CONNECTS[0];addConnect({name:nm,from:-1,last:-9});CMODE[nm]='mail';S.dq233=[];Math.random=()=>0.9;render()}")
  n=J("()=>conList().length");ok('connect exists',n>=1)
  J("()=>{const C=conList()[0],g=GOODS[0];window.__C=C;connectBuy(C,g,g.step||1)}")
  pg.wait_for_timeout(1500)
  t=J("()=>document.getElementById('modal').hidden?'':document.getElementById('mcard').innerText")
  print(t[:200]);ok('order placed popup',"Order placed" in t and "caught" in t)
  J("()=>{document.getElementById('modal').hidden=true;S.ship.forEach(p=>p.day=S.day)}")
  J("()=>{Math.random=()=>0.9;shipDay();render()}");pg.wait_for_timeout(1500)
  t=''
  for _ in range(5):
    t=J("()=>document.getElementById('modal').hidden?'':document.getElementById('mcard').innerText")
    if 'Delivery arrived' in t:break
    J("()=>{document.getElementById('modal').hidden=true;render()}");pg.wait_for_timeout(1500)
  print(t[:200]);ok('arrived popup',"Delivery arrived" in t)
  J("()=>{document.getElementById('modal').hidden=true;const C=conList()[0],g=GOODS[0];connectBuy(C,g,g.step||1);document.getElementById('modal').hidden=true;S.dq233=[];S.ship.forEach(p=>{p.day=S.day;p.risk=1});shipDay();render()}");pg.wait_for_timeout(1500)
  t=J("()=>document.getElementById('modal').hidden?'':document.getElementById('mcard').innerText");print(t[:200]);ok('caught popup',"got caught" in t and "lost" in t)
  J("()=>{document.getElementById('modal').hidden=true;const C=conList()[0],g=GOODS[0];connectBuy(C,g,g.step||1);document.getElementById('modal').hidden=true;S.dq233=[];S.cap=0;S.ship.forEach(p=>p.day=S.day);shipDay();S.cap=500;render()}");pg.wait_for_timeout(1500)
  t=J("()=>document.getElementById('modal').hidden?'':document.getElementById('mcard').innerText");print(t[:200]);ok('no room popup',"Package waiting" in t and "not lost" in t)
  ok('no errors',not errs);print(errs);b.close()
