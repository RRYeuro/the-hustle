from playwright.sync_api import sync_playwright
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':393,'height':852});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]));J=pg.evaluate
  pg.goto('http://127.0.0.1:8765/index.html',wait_until='load');pg.wait_for_timeout(1300)
  J("()=>{startLife('val')}");pg.wait_for_timeout(250)
  J("()=>{const b=document.getElementById('tgo');if(b)b.click()}");pg.wait_for_timeout(250)
  J("()=>{document.getElementById('modal').hidden=true;S.tut73='done';S.noTips=1;window.l73start=()=>{};S.cash=60000;S.at=2;S.meet={bi:2,how:'text',d:S.day};S.sk.talk=5;S.known.push(2);S.trust[2]=50}")
  J("()=>qtyModal('buy',G('loud'))");pg.wait_for_timeout(100)
  J("()=>document.getElementById('tk').click()");pg.wait_for_timeout(300)
  print([x.inner_text() for x in pg.query_selector_all('#mcard .btn')][:8])
  J("()=>[...document.querySelectorAll('#mcard .btn')].find(b=>/ASK 10/.test(b.innerText)).click()");pg.wait_for_timeout(500)
  print([x.inner_text() for x in pg.query_selector_all('#mcard .btn')][:8])
  J("()=>[...document.querySelectorAll('#mcard .btn')].find(b=>/START/.test(b.innerText)).click()");pg.wait_for_timeout(600)
  print('html',J("()=>document.getElementById('mcard').innerHTML.slice(0,400)"));print('opts',J("()=>document.querySelectorAll('[data-k]').length"))
  J("()=>{window.__c=0;document.querySelectorAll('[data-k]').forEach(b=>b.addEventListener('click',()=>window.__c++))}")
  n0=J("()=>document.querySelector('#mcard').innerText.length")
  for k in ['1','2']:
    pg.keyboard.press(k);pg.wait_for_timeout(120)
  print('clicks',J('()=>window.__c'));print('still ok',J("()=>!!document.getElementById('mcard')"),errs)
