from playwright.sync_api import sync_playwright
import collections,json
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':393,'height':852});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));J=pg.evaluate
  pg.goto('http://127.0.0.1:8765/index.html',wait_until='load');pg.wait_for_timeout(1500)
  J("""()=>{startLife('val');document.getElementById('modal').hidden=true;S.tut73='skip';S.age=24;S.day=80;S.tp232={};S.cash=250000;S.rapOn=1;S.rap=S.rap||{fans:500,hype:30,songs:[],show:0,signed:0};S.soldiers=4;crewList();
   S.owner=S.owner||{};for(let i=0;i<BLOCKS.length;i++)S.owner[i]='me';S.rl={law:60,store:80,d:{}};
   S.workers=[{id:'w1',name:'Rosa',hustle:5,loyal:6,wage:200,pct:100,stash:{loud:5},sq:{},held:640,sales:7},{id:'w2',name:'Mateo',hustle:6,loyal:7,wage:220,pct:100,stash:{},sq:{},held:0,sales:0}];
   S.traps={};S.traps[0]={w:'w1',g:null,sz:2};S.traps[1]={w:'w2',g:null,sz:1};S.gf={name:'Marcus',rel:70,plug:null};S.vest=1;S.inv.loud=10;
   S.h239=[{k:'hire',ti:0,id:'x1',name:'Juice',hustle:5,tier:'pr'}];render()}""")
  tabs=J("()=>[...document.querySelectorAll('[role=tab]')].map(b=>b.dataset.t)")
  out={}
  for t in tabs:
    J("(t)=>{document.getElementById('modal').hidden=true;const b=document.querySelector('[role=tab][data-t=\"'+t+'\"]');b&&(b.hidden=false);b&&b.click()}",t);pg.wait_for_timeout(250)
    items=J("""()=>{const root=document.querySelector('#view,#main,main')||document.body;const sel='.row .t, .sec, h3, .card .t, .info .t';return [...root.querySelectorAll(sel)].filter(e=>e.offsetParent!==null).map(e=>e.innerText.trim().replace(/\\s+/g,' ')).filter(x=>x.length>2)}""")
    c=collections.Counter(items);d={k:v for k,v in c.items() if v>1}
    out[t]=(len(items),d)
    if t in('biz','block'):print(t,items[:70])
  for t,d in out.items():print(t,d)
  # phone contacts duplicates
  J("()=>{S.rl.store=80;l237.dayTick()}")
  names=J("()=>_MC().map(x=>x.n)");print('contacts dup:',[n for n,v in collections.Counter(names).items() if v>1])
  print(errs);b.close()
