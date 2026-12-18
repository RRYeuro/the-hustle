from playwright.sync_api import sync_playwright
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));J=pg.evaluate
  pg.goto('http://127.0.0.1:8765/index.html',wait_until='load');pg.wait_for_timeout(1500)
  print(J("()=>[GUNPICS.pistol,GUNPICS.hound,GUNPICS.ak,faceOf('mateo','c'),faceOf('zay','b'),faceOf('tiara','g'),faceOf('sam','c')]"))
  bad=J("""async()=>{const u=[...new Set(Object.values(ART3).flatMap(o=>Object.values(o)).concat(Object.values(GUNPICS)))].filter(x=>x&&!x.startsWith('data'));let b=[];for(const x of u){const r=await fetch(x);if(!r.ok)b.push(x)}return [u.length,b]}""")
  print('files',bad,errs);b.close()
