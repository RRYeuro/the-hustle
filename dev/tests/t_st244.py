from playwright.sync_api import sync_playwright
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':393,'height':852});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None);J=pg.evaluate
  pg.goto('http://127.0.0.1:8765/index.html',wait_until='load');pg.wait_for_timeout(1500)
  J("()=>{startLife('val');const b=document.getElementById('tgo');if(b)b.click()}");pg.wait_for_timeout(300)
  J("()=>{document.getElementById('modal').hidden=true;S.tut73='skip';S.noTips=1;window.l73start=()=>{};S.age=22;S.day=40;S.cash=20000;S.tp232={};S.gf={name:'Ni',rel:70};S.heat=40;S.home='family';S.par={name:'Mom'};S.known=[1,2];try{S.crews&&0}catch(e){};S.trust[1]=50;S.trust[2]=50;tab='block';render()}")
  print('count',J("()=>l244&&l244.count"),'events',J("()=>l241.EV.length"))
  ids=J("()=>l241.EV.map(e=>e.id)")
  bad=[]
  skipped=[]
  for i in ids:
    if not J("(i)=>{l241.V().flag={held:1,covered:1,mar:1,quit:1,pbi:1,lied:1};l241.V().done={};try{return !!l241.EV.find(x=>x.id===i).ok()}catch(e){return false}}",i):skipped.append(i);continue
    for ch in (0,1):
      J("(a)=>{const v=l241.V();v.cur=null;v.done={};v.flag=a[1]?{held:1,covered:1,mar:1,quit:1,pbi:1,lied:1}:{pbi:1};S.day=60;S.cash=20000;const e=l241.EV.find(x=>x.id===a[0]);const m=e.pick?e.pick():null;v.cur={id:e.id,d:S.day,n:e.who(m),m:m?m.name:null,t:e.t(e.who(m)),art:e.art||''}}",[i,1])
      try:
        J("()=>l241.open()");pg.wait_for_timeout(60)
        info=J("()=>{const m=document.getElementById('mcard');return [m.innerText.length,!!m.querySelector('img'),m.innerText.match(/undefined|NaN|\\[object/)]}")
        if info[2]:bad.append((i,'text',info))
        J("(c)=>l241.choose(c)",ch)
      except Exception as e:bad.append((i,ch,str(e)[:100]))
  print('bad',bad,'skipped(not eligible in this state)',skipped)
  print('imgs',J("()=>l241.EV.filter(e=>e.art&&!(ART[e.art]||ART2[e.art])).map(e=>e.id)"))
  J("()=>{const v=l241.V();v.done={};v.cur=null;v.flag={};v.next=0;for(let i=0;i<60;i++)nextDay()}")
  print('days ok','done',J("()=>Object.keys(l241.V().done).length"),errs[:3])
  b.close()
