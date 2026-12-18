from playwright.sync_api import sync_playwright
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':393,'height':852});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]));J=pg.evaluate
  pg.goto('http://127.0.0.1:8765/index.html',wait_until='load');pg.wait_for_timeout(1500)
  for ch in ['tank','val','slick','shade','lucky','country','life']:
    J("(c)=>{startLife(c);const b=document.getElementById('tgo');if(b)b.click()}",ch);pg.wait_for_timeout(300)
    J("()=>{document.getElementById('modal').hidden=true;S.tut73='done';S.noTips=1;render()}")
    r=J("()=>[S.char,ART2.yard||ART.yard,ART2.tired||ART.tired]")
    print(ch,r)
  print(errs)
