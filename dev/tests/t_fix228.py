# big-plug buy explains why it fails; roof run still plays
from playwright.sync_api import sync_playwright
R=[]
def ok(n,c):R.append(c);print(('PASS ' if c else 'FAIL ')+n)
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':393,'height':852});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto('http://127.0.0.1:8765/index.html',wait_until='load');pg.wait_for_timeout(1500);J=pg.evaluate
  J("()=>{startLife('shade');document.getElementById('modal').hidden=true;S.age=25}")
  for cash,cap in [(2500,5),(500,5000)]:
    r=J("""([cash,cap])=>{const bi=PINFO.findIndex(x=>x&&x.lvl==='Big');if(bi<0)return 'nobig';S.at=bi;S.cash=cash;S.cap=cap;S.meet={bi,from:bi,day:S.day,how:'spot'};document.getElementById('modal').hidden=true;try{const g=G(PINFO[bi].carries[0]);const st=S.offer[bi][g.id];qtyModal('buy',g);const m=document.getElementById('mcard');return m?m.innerText:'nomodal'}catch(e){return 'ERR '+e}}""",[cash,cap])
    print(cash,cap,repr(r[:300]))
    ok('buy modal explains',('Can' in r) and ('Space' in r or 'Money' in r))
  J("()=>{document.getElementById('modal').hidden=true;window.__d=null;m39Roof({},r=>{window.__d=r?1:0})}");pg.wait_for_timeout(300)
  J("()=>{const b=document.querySelector('#mcard .btn.go');if(b)b.click()}");pg.wait_for_timeout(600)
  ok('roof run starts',J("()=>!!window.__rfDbg&&!window.__rfDbg.st().over"))
  ok('no errors',not errs);print(errs)
  b.close()
