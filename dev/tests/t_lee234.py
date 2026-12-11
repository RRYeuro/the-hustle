from playwright.sync_api import sync_playwright
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':393,'height':852});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));J=pg.evaluate
  pg.goto('http://127.0.0.1:8765/index.html',wait_until='load');pg.wait_for_timeout(1500)
  r=J("""()=>{startLife('shade');document.getElementById('modal').hidden=true;S.age=25;S.day=40;S.cash=5000;S.hp=100;
   const out={};out.t=plugThreat(5,500);out.t3=plugThreat(3,500);
   S.known=[5];S.trust[5]=60;S.pk=S.pk||{};S.debt=[{bi:5,princ:400,owe:480,due:S.day-1,ran:0,late:0,g:'weed',n:1}];
   S.pr=null;S.inJail=0;S.mode='life';
   for(let i=0;i<6;i++){S.day++;debtDay()}
   out.debt=S.debt.length;out.ran=(S.debt[0]||{}).ran;out.inbox=S.inbox.length;out.ban=(S.pk[5]||{}).ban;return out}""")
  print(r,errs);b.close()
