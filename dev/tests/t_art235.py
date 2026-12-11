from playwright.sync_api import sync_playwright
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':393,'height':852});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));J=pg.evaluate
  pg.goto('http://127.0.0.1:8765/index.html',wait_until='load');pg.wait_for_timeout(1500)
  print(J("()=>['se_july4','se_league','se_heatwave','se_backpack','se_homecoming','se_halloween','se_xmas','se_nye','se_thanks','se_snow','se_tax','se_420','sb_table','sb_name','sb_top','sb_hurt','sb_3am','se_springbreak','sb_oldfriend','sb_shoes','sb_mirror','sb_tahoe'].map(k=>k+':'+(ARTX(k)?1:0)).join(' ')"))
  J("()=>{startLife('shade');document.getElementById('modal').hidden=true;S.day=30;S.tp232={}}")
  J("()=>{const b=document.createElement('x');}")
  pg.evaluate("()=>{render();document.getElementById('modal').hidden=true}")
  print(errs);b.close()
