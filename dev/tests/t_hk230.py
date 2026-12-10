from playwright.sync_api import sync_playwright
R=[]
def ok(n,c):R.append(c);print(('PASS ' if c else 'FAIL ')+n)
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':1100,'height':800});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto('http://127.0.0.1:8765/index.html',wait_until='load');pg.wait_for_timeout(1500);J=pg.evaluate
  J("()=>{startLife('shade');document.getElementById('modal').hidden=true;S.tut73='skip';render()}")
  sel=lambda t:J("t=>document.querySelector('[role=tab][aria-selected=true]').dataset.t||'more'",t)
  pg.keyboard.press('m');pg.wait_for_timeout(200);ok('M opens Move',sel(0)=='move')
  pg.keyboard.press('u');pg.wait_for_timeout(200);ok('U opens Business',sel(0)=='biz')
  pg.keyboard.press('p');pg.wait_for_timeout(200);ok('P opens Phone',sel(0)=='phone')
  pg.keyboard.press('b');pg.wait_for_timeout(200);ok('B opens Block',sel(0)=='block')
  pg.keyboard.press('h');pg.wait_for_timeout(200);ok('H shows list',J("()=>!document.getElementById('modal').hidden&&/Hotkeys/.test(document.getElementById('mcard').innerText)"))
  pg.keyboard.press('Escape');pg.wait_for_timeout(200);ok('Esc closes',J("()=>document.getElementById('modal').hidden"))
  d0=J("()=>S.day");pg.keyboard.press('n');pg.wait_for_timeout(500)
  J("()=>{const m=document.getElementById('modal');if(!m.hidden){const b=document.querySelector('#mcard button');b&&b.click()}}")
  ok('N advances',J("()=>S.day")>d0)
  J("()=>{modal('<h2>Test</h2><div class=\"btns\"><button class=\"btn\" id=\"a1\">One</button><button class=\"btn\" id=\"a2\">Two</button></div>');window.__c=0;document.getElementById('a2').onclick=()=>{window.__c=2}}")
  pg.keyboard.press('2');pg.wait_for_timeout(100);ok('2 picks 2nd button',J("()=>window.__c")==2)
  ok('no errors',not errs);print(errs);b.close()
