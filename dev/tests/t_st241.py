from playwright.sync_api import sync_playwright
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':393,'height':852});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));J=pg.evaluate
  pg.goto('http://127.0.0.1:8765/index.html',wait_until='load');pg.wait_for_timeout(1500)
  J("()=>{startLife('val');document.getElementById('modal').hidden=true;S.tut73='skip';S.noTips=1;S.age=22;S.day=40;S.cash=20000;S.tp232={};S.gf={name:'Ni',rel:70};tab='block';render()}")
  seen=[]
  for i in range(8):
    J("()=>{l241.V().cur=null;l241.create(true)}");c=J("()=>l241.V().cur&&l241.V().cur.id");seen.append(c)
    J("()=>{tab='block';render()}");pg.wait_for_timeout(100)
    if c:
      J("()=>l241.open()");t=J("()=>document.getElementById('mcard').innerText.toLowerCase()")
      assert 'later' in t,t
      J("()=>l241.choose(0)")
  print('events seen',seen,'flags',J("()=>JSON.stringify(l241.V().flag)"))
  J("()=>{S.gf={name:'Ni',rel:70};const v=l241.V();v.done={};v.flag={lied:1};S.day=20;v.cur=null;l241.create(true)}");print('callback event',J("()=>l241.V().cur&&l241.V().cur.id"))
  J("()=>{for(let i=0;i<40;i++)nextDay()}");print('crash free days ok',errs);pg.screenshot(path='/tmp/st241.png');b.close()
