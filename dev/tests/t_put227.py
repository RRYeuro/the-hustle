from playwright.sync_api import sync_playwright
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':393,'height':852});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto('http://127.0.0.1:8765/index.html',wait_until='load');pg.wait_for_timeout(1500);J=pg.evaluate
  for age,rkv,role,dl in [(25,8,'ride',[]),(17,8,'ride',[]),(25,8,'ride',[{'n':'Lexi','loy':80,'fr':1}]),(25,8,'ride',['Dre','Moe','Tasha'])]:
    r=J("""([age,lv,role,dl])=>{startLife('shade');document.getElementById('modal').hidden=true;S.age=age;S.lvl=lv;S.day=170;
     S.friends=[{name:'Lexi',close:100,trait:'real',role:role}];const B=b5();B.dl=dl;
     let h='';try{h=l91kb({n:'Lexi',tx:[]})||'null'}catch(e){h='ERR '+e}
     return {rk:l48rk(),put:/data-a49="put"/.test(h),len:h.length,tail:h.slice(0,60)}}""",[age,10,role,dl])
    print(age,role,dl,r)
  print(errs);b.close()
