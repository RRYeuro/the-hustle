from playwright.sync_api import sync_playwright
import json,re
BAD=re.compile(r'undefined|NaN|\[object|\bnull\b|Infinity')
SETUPS0={
 'teen_broke':"()=>{startLife('val');S.age=16;S.cash=200;S.day=30}",
 'adult_mid':"()=>{startLife('val');S.age=22;S.cash=20000;S.day=120;S.soldiers=3;S.gf={name:'Ni',rel:70};S.rl=S.rl||{};S.rl.store=70;S.known=[0,1,2];S.inbox=[{d:119,f:'Deuce',t:'yo'},{d:120,f:'Ni',t:'hey'}]}",
 'rich_late':"()=>{startLife('val');S.age=28;S.cash=900000;S.clean=500000;S.day=400;S.soldiers=6;S.gf={name:'Ni',rel:90};S.rl=S.rl||{};S.rl.store=90;S.rapOn=1;S.known=[0,1,2,3,4,5]}",
}
SETUPS={k:v for k,v in SETUPS0.items() if k=='rich_late'}
DBG=[]
issues=[];stats={}
with sync_playwright() as p:
  b=p.chromium.launch()
  for nm,setup in SETUPS.items():
    pg=b.new_page(viewport={'width':393,'height':852});errs=[]
    pg.on('pageerror',lambda e,errs=errs:errs.append('PAGEERR '+str(e)[:200]));pg.on('console',lambda m,errs=errs:errs.append('CONSOLE '+m.text[:200]) if m.type=='error' else None)
    pg.goto('http://127.0.0.1:8765/index.html',wait_until='load');pg.wait_for_timeout(1200);J=pg.evaluate
    J(setup)
    def reset():
        J("()=>{document.getElementById('modal').hidden=true;S.tut73='skip';S.noTips=1;S.tp232={};window._rph=null;tab='phone';render()}");pg.wait_for_timeout(120)
        J("()=>{const u=document.querySelector('[data-unlock=\"1\"]');if(u)u.click()}");pg.wait_for_timeout(120)
    def txt():return J("()=>{const e=document.querySelector('.phx')||document.getElementById('pane');return (e?e.innerText:'')+' '+(document.getElementById('mcard')&&!document.getElementById('modal').hidden?document.getElementById('mcard').innerText:'')}")
    def scan(tag):
        t=txt()
        for m in BAD.finditer(t):issues.append(f'{nm}|{tag}|bad text {t[max(0,m.start()-30):m.end()+20]!r}')
        ov=J("()=>{const w=document.documentElement.clientWidth;return [...document.querySelectorAll('.phx *,#mcard *')].filter(e=>{const r=e.getBoundingClientRect();return r.width>0&&(r.right>w+2||r.left<-2)}).slice(0,3).map(e=>e.tagName+'.'+e.className+' '+Math.round(e.getBoundingClientRect().right))}")
        if ov:issues.append(f'{nm}|{tag}|off-screen {ov}')
    reset();apps=J("()=>[...new Set([...document.querySelectorAll('[data-rph]')].map(b=>b.dataset.rph))]")
    stats[nm]={'apps':len(apps),'clicks':0}
    for a in apps:
        reset()
        ok=J("(a)=>{const b=document.querySelector('[data-rph=\"'+a+'\"]');if(!b)return false;b.click();return true}",a);pg.wait_for_timeout(200)
        if not ok:issues.append(f'{nm}|app {a}|missing');continue
        scan('app:'+a)
        n=J("()=>document.querySelectorAll('.phx button:not([data-unlock]):not([data-rph]),.phx [data-says],.phx .row,.phx [data-c]').length")
        for i in range(min(n,25)):
            reset();J("(a)=>{const b=document.querySelector('[data-rph=\"'+a+'\"]');if(b)b.click()}",a);pg.wait_for_timeout(150)
            lab=J(f"()=>{{const L=[...document.querySelectorAll('.phx button:not([data-unlock]):not([data-rph]),.phx [data-says],.phx .row,.phx [data-c]')];const b=L[{i}];if(!b)return null;if(b.disabled)return 'DIS';const l=(b.innerText||b.title||'').trim().replace(/\\n/g,' ').slice(0,28);b.click();return l}}")
            DBG.append((a,i,lab))
            if lab is None or lab=='DIS':continue
            pg.wait_for_timeout(120);stats[nm]['clicks']+=1;scan(f'{a}>{lab}')
            # one level deeper: modal options
            for o in J("()=>[...document.querySelectorAll('#mcard button')].filter(b=>!b.disabled&&!document.getElementById('modal').hidden).map(b=>(b.innerText||'').trim().slice(0,22)).slice(0,4)"):
                J("(o)=>{const b=[...document.querySelectorAll('#mcard button')].find(x=>(x.innerText||'').trim().startsWith(o));if(b)b.click()}",o);pg.wait_for_timeout(100);stats[nm]['clicks']+=1;scan(f'{a}>{lab}>{o}')
    reset();J("()=>{for(let i=0;i<30;i++){try{nextDay();document.getElementById('modal').hidden=true}catch(e){window.__e=String(e)}}}")
    if J("()=>window.__e||''"):issues.append(f'{nm}|nextDay|{J("()=>window.__e")}')
    stats[nm]['errs']=len(set(errs))
    for e in sorted(set(errs)):issues.append(f'{nm}|{e}')
    pg.screenshot(path=f'/tmp/ph_{nm}.png');pg.close()
  b.close()
print(json.dumps(stats));seen=set()
for i in issues:
  k=i.split('|',1)[1]
  if k in seen:continue
  seen.add(k);print(i)
print('issues',len(issues),'unique',len(seen))

print(DBG[:30])
