from playwright.sync_api import sync_playwright
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':393,'height':852});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.goto('http://127.0.0.1:8765/index.html',wait_until='load');pg.wait_for_timeout(1500);J=pg.evaluate
  bad=0
  for i in range(25):
    r=J("""()=>{startLife('shade');document.getElementById('modal').hidden=true;return S.known.map(i=>PINFO[i].lvl+':'+PLUGS[i])}""")
    if any(not x.startswith('Low') for x in r) or not r:bad+=1;print(r)
  print('bad',bad,errs)
  b.close()
