from playwright.sync_api import sync_playwright
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':393,'height':852});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));J=pg.evaluate
  pg.goto('http://127.0.0.1:8765/index.html',wait_until='load');pg.wait_for_timeout(1500)
  J("()=>{startLife('val');document.getElementById('modal').hidden=true;S.tut73='skip';S.age=22;S.day=30;S.tp232={};S.heat=60;S.comm=10;S.home='sec8';S.hlog=[{d:S.day,m:{selling:20,drops:6}}];S.lkDay=S.day;S.gf={name:'Marcus',rel:70,plug:null}}")
  J("()=>raid()");pg.wait_for_timeout(300)
  t=J("()=>document.getElementById('mcard').innerText");print('raid why:', 'Why this happened' in t);print(t[:420].replace('\n',' | '))
  print('react queued',J("()=>S.rx238&&S.rx238.length"))
  J("()=>{document.getElementById('modal').hidden=true;const c=S.crews[0];c.beef=50;ambush(c)}");pg.wait_for_timeout(300)
  t=J("()=>document.getElementById('mcard').innerText");print('ambush why:','Why this happened' in t,'beef' in t)
  J("()=>{document.getElementById('modal').hidden=true;S.heat=70;busted()}");pg.wait_for_timeout(200)
  print('bust log has why:',J("()=>S.log.slice(0,6).some(l=>(l.t||'').startsWith('Why:'))"))
  J("()=>{document.getElementById('modal').hidden=true;S.rx238.forEach(r=>r.d=S.day);S.inJail=0;S.pr=null;l238.reactTick()}")
  print('gf text sent:',J("()=>(S.inbox||[]).some(m=>m.f==='Marcus')"),'rel',J("()=>S.gf.rel"))
  print(errs);b.close()
