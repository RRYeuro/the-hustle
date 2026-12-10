from playwright.sync_api import sync_playwright
R=[]
def ok(n,c):R.append(c);print(('PASS ' if c else 'FAIL ')+n)
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':393,'height':852});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto('http://127.0.0.1:8765/index.html',wait_until='load');pg.wait_for_timeout(1500);J=pg.evaluate
  J("()=>{startLife('shade');document.getElementById('modal').hidden=true;S.tut73='skip';S.age=19;S.cash=20000;S.clean=0;S.lvl=1}")
  # every season event: run each option, check no throw and state moves
  n=J("""()=>{let bad=[];let cnt=0;window.noPrison=1;
   const all=[...document.querySelectorAll('x')];
   return SPECN=0}""") if False else 0
  res=J("""()=>{const out=[];const ids=[];
    const sp=[...Array(1)];
    return 1}""")
  # drive via dev: iterate showing each event and clicking each option
  out=J("""async()=>{const bad=[];let shown=0;
    const E=window.l232show;
    const mk=(kind,e)=>({kind,e,key:'t:'+Math.random()});
    // pull the lists back out through the dev panel markup
    devPanel&&devPanel();
    const ids=[...document.querySelectorAll('[data-d232]')].map(b=>b.dataset.d232).filter(k=>/^[sbt]:/.test(k));
    document.getElementById('modal').hidden=true;
    for(const k of ids){
      for(let o=0;o<3;o++){
        S.cash=20000;S.clean=0;S.hp=100;S.age=19;
        document.getElementById('modal').hidden=true;
        const b=document.createElement('button');b.dataset.d232=k;document.body.appendChild(b);b.click();b.remove();
        await new Promise(r=>setTimeout(r,120));
        const btn=document.querySelector('#mcard [data-s232="'+o+'"]');
        shown++;
        if(btn&&!btn.disabled){const c0=S.cash;btn.click();await new Promise(r=>setTimeout(r,60))}
        else if(o===0&&!document.querySelector('#mcard')){bad.push('nomodal '+k)}
        document.getElementById('modal').hidden=true;
      }
    }
    return {shown,n:ids.length,bad}}""")
  print(out)
  ok('all events open and run',out['n']>=30 and not out['bad'])
  # season trigger by date
  J("()=>{startLife('shade');document.getElementById('modal').hidden=true;S.tut73='skip';S.age=17;S.cal=1;S.day=3}")
  r=J("()=>{S.day=40;let hit=null;for(let d=3;d<400;d++){S.day=d;S.sb232={};S.tp232={};S.lvl=1;const p=l232pick();if(p&&p.kind==='season'){hit=hit||[];hit.push(p.e.id)}}return hit}")
  print(r)
  ok('season events trigger on dates',r and len(set(r))>=13)
  ok('no errors',not errs);print(errs);b.close()
