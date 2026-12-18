from playwright.sync_api import sync_playwright
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':393,'height':852});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));J=pg.evaluate
  pg.goto('http://127.0.0.1:8765/index.html',wait_until='load');pg.wait_for_timeout(1500)
  print(J("()=>Object.keys(PKGART).map(k=>k+':'+PKGART[k].length).join(' ')"))
  print(J("async()=>{let bad=[];for(const k in PKGART)for(const u of PKGART[k]){const r=await fetch(u);if(!r.ok)bad.push(u)}return bad}"),errs)
  b.close()
