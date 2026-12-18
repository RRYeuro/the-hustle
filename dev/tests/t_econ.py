from playwright.sync_api import sync_playwright
import json
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':393,'height':852});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]));pg.on('console',lambda m:errs.append(m.text[:200]) if m.type=='error' else None);J=pg.evaluate
  pg.goto('http://127.0.0.1:8765/index.html',wait_until='load');pg.wait_for_timeout(1300)
  def setup():
    J("()=>{startLife('val')}");pg.wait_for_timeout(250)
    J("()=>{const b=document.getElementById('tgo');if(b)b.click()}");pg.wait_for_timeout(250)
    J("()=>{document.getElementById('modal').hidden=true;S.tut73='done';S.noTips=1;S.sb232={};S.se232={};S.tp232={t_keys:1,t_sale:1,t_dirty:1,t_heat:1,t_arrest:1};S.age=24;S.day=45;S.pts=0;S.skp=0;S.cash=60000;S.clean=60000;S.en=100;S.sk=S.sk||{};S.sk.talk=6;S.deals=S.deals||{};for(let i=0;i<6;i++)S.deals[i]=9;S.inv={};S.heat=0}")
  J("()=>{window.__q=f=>{const q=document.getElementById('q');if(!q)return null;q.value=f(q);q.dispatchEvent(new Event('input'));return true}}")
  J("()=>{window.__fl=()=>{for(let i=0;i<12;i++){const m=document.getElementById('modal');if(m.hidden)break;const x=[...m.querySelectorAll('button')].find(b=>/^✕|close|got it|^ok|no more tips|skip|say no|pass|no thanks|not now|nah|bet$/i.test(b.innerText.trim()));try{x?x.click():close()}catch(e){}}}}")
  J("()=>{window.l73start=()=>{}}")
  setup();res={'buy':[],'sell':[],'arb':[],'edge':[],'haggle':[],'cap':None,'prices':None}
  goods=J("()=>GOODS.map(g=>g.id)")
  # 1 prices sane in every block
  res['prices']=J("()=>{let bad=[];for(let bi=0;bi<6;bi++)for(const g of GOODS){const v=S.prices&&S.prices[bi]&&S.prices[bi][g.id];if(!(v>0)||!isFinite(v))bad.push([bi,g.id,v])}return bad}")
  # 2 buy each good: cash and inventory move correctly
  for g in goods:
    setup();J("()=>{S.at=2;S.meet={bi:2,how:'text',d:S.day}}")
    pre=J("(g)=>[S.cash,S.inv[g]||0]",g)
    J("(g)=>{(window.__fl(),qtyModal('buy',G(g)))}",g);pg.wait_for_timeout(150)
    ok=J("()=>!!document.getElementById('q')")
    if not ok:res['buy'].append((g,'no qty modal'));continue
    J("(g)=>window.__q(q=>Math.max(+q.min||1,(G(g).step||1)*2))",g);pg.wait_for_timeout(80)
    J("()=>{const o=document.getElementById('ok');if(o)o.click()}");pg.wait_for_timeout(250)
    post=J("(g)=>[S.cash,S.inv[g]||0]",g)
    spent=pre[0]-post[0];got=post[1]-pre[1]
    res['buy'].append((g,'spent',spent,'got',round(got,2),'perUnit',round(spent/got,2) if got else None))
    J("()=>{document.getElementById('modal').hidden=true}")
  # 3 buy then sell to plug right away on same block: must not be free money
  for g in goods:
    setup();J("()=>{S.at=2;S.meet={bi:2,how:'text',d:S.day}}");c0=J("()=>S.cash")
    J("(g)=>{(window.__fl(),qtyModal('buy',G(g)))}",g);pg.wait_for_timeout(120)
    J("(g)=>window.__q(q=>Math.min(+q.max||10,(G(g).step||1)*10))",g);J("()=>{const o=document.getElementById('ok');if(o)o.click()}");pg.wait_for_timeout(200)
    J("()=>{document.getElementById('modal').hidden=true}")
    inv=J("(g)=>S.inv[g]||0",g)
    J("(g)=>{(window.__fl(),qtyModal('sell',G(g),'plug'))}",g);pg.wait_for_timeout(120)
    if J("()=>!!document.getElementById('q')"):
      J("()=>window.__q(q=>q.max)");J("()=>{const o=document.getElementById('ok');if(o)o.click()}");pg.wait_for_timeout(200)
    c1=J("()=>S.cash");res['arb'].append((g,'net',c1-c0,'invLeft',J("(g)=>S.inv[g]||0",g)))
    J("()=>{document.getElementById('modal').hidden=true}")
  # 4 edge inputs on buy
  setup();J("()=>{S.at=2;S.meet={bi:2,how:'text',d:S.day}}");g='loud'
  for val in ['0','-5','abc','1e9','99999999','0.0001']:
    setup();J("()=>{S.at=2;S.meet={bi:2,how:'text',d:S.day}}");pre=J("()=>[S.cash,S.inv.loud||0]")
    J("()=>(window.__fl(),qtyModal('buy',G('loud')))");pg.wait_for_timeout(100)
    J("(v)=>window.__q(q=>v)",val);J("()=>{const o=document.getElementById('ok');if(o)o.click()}");pg.wait_for_timeout(200)
    post=J("()=>[S.cash,S.inv.loud||0,isFinite(S.cash)]");res['edge'].append((val,'cash',pre[0],'->',post[0],'inv',pre[1],'->',post[1],post[2]))
    J("()=>{document.getElementById('modal').hidden=true}")
  # 5 haggle: one try per block per day, price effect bounded
  setup();J("()=>{S.at=2;S.meet={bi:2,how:'text',d:S.day}}")
  for i in range(3):
    J("()=>(window.__fl(),qtyModal('buy',G('snow')))");pg.wait_for_timeout(100)
    can=J("()=>{const t=document.getElementById('tk');return t?[t.disabled,t.innerText]:null}")
    p0=J("()=>{const e=document.querySelector('#mcard');return e?e.innerText.match(/\\$[\\d,]+/g):null}")
    J("()=>{const t=document.getElementById('tk');if(t&&!t.disabled)t.click()}");pg.wait_for_timeout(300)
    txt=J("()=>document.getElementById('mcard').innerText.slice(0,160).replace(/\\n/g,' ')")
    res['haggle'].append((i,can,txt));J("()=>{document.getElementById('modal').hidden=true}")
  # 6 daily deal cap
  setup();J("()=>{S.at=2;S.meet={bi:2,how:'text',d:S.day}}");made=0
  for i in range(12):
    J("()=>(window.__fl(),qtyModal('buy',G('loud')))");pg.wait_for_timeout(100)
    if not J("()=>!!document.getElementById('q')"):break
    J("()=>window.__q(q=>q.min||1)");J("()=>{const o=document.getElementById('ok');if(o)o.click()}");pg.wait_for_timeout(160);made+=1
    J("()=>{document.getElementById('modal').hidden=true}")
  res['cap']=made
  for k,v in res.items():
    print('==',k)
    if isinstance(v,list):
      for r in v:print(' ',r)
    else:print(' ',v)
  print('errors',sorted(set(errs)));b.close()
