from playwright.sync_api import sync_playwright
with sync_playwright() as p:
  b=p.chromium.launch();c=b.new_context();pg=c.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto('http://127.0.0.1:8765/index.html',wait_until='load');pg.wait_for_timeout(1500);J=pg.evaluate
  J("()=>{startLife('shade');document.getElementById('modal').hidden=true;S.day=42;save()}");pg.wait_for_timeout(1500)
  J("()=>localStorage.clear()")
  pg.reload(wait_until='load');pg.wait_for_timeout(2000)
  print('PASS restored' if J("()=>{const s=JSON.parse(localStorage.getItem('thuglife')||'null');return s&&s.day}")==42 else 'FAIL restored')
  J("()=>{startLife('shade');document.getElementById('modal').hidden=true;S.age=17;S.owner=S.owner.map(o=>o==='me'?null:o);tab='block';render()}")
  print('PASS hint' if J("()=>{S.age=15;return /At 16/.test(paneBlock())}") else 'FAIL hint')
  print(errs);b.close()
