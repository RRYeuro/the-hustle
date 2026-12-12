from playwright.sync_api import sync_playwright
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':393,'height':852});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));J=pg.evaluate
  pg.goto('http://127.0.0.1:8765/index.html',wait_until='load');pg.wait_for_timeout(1500)
  J("()=>{startLife('val');document.getElementById('modal').hidden=true;S.tut73='skip';S.age=22;S.day=60;S.cash=20000;S.rapOn=1;S.rap=S.rap||{fans:0,hype:0,songs:[],show:0,signed:0};S.en=100;S.at=3;window.flowGame=(t,cb)=>cb(80)}")
  d0=J("()=>S.day");J("()=>openPlace('studio')");pg.wait_for_timeout(300)
  print('studio tap: day',d0,'->',J("()=>S.day"),'tab',J("()=>tab"),'(want same day, rap)')
  J("()=>act('rec')");pg.wait_for_timeout(300);print('energy after rec',J("()=>S.en"),'(want 90)')
  # gender text: playing as Val => partner is male
  J("()=>{document.getElementById('modal').hidden=true;S.gf={name:'Marcus',rel:50,plug:null};S.at=placeAt('mall');const B=b5();B.giftD=-99;S.cash=5000}")
  J("()=>{act('w5b_gift')}");pg.wait_for_timeout(200)
  print('gift line:',J("()=>S.log&&S.log[0]&&(S.log[0].t||S.log[0])"))
  print(errs);b.close()
