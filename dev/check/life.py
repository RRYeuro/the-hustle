import socket,subprocess,time  # autosrv
def _srv():
  k=socket.socket()
  if k.connect_ex(('127.0.0.1',8765)):
    subprocess.Popen(['setsid','bash','/tmp/claude-0/srv.sh'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(2)
  k.close()
_srv()
from playwright.sync_api import sync_playwright
from PIL import Image
import sys
errs=[]
def life(b,w,h,mob,ch='slick'):
  pg=b.new_page(viewport={'width':w,'height':h},has_touch=mob,is_mobile=mob,device_scale_factor=1);J=pg.evaluate
  pg.on('response',lambda r:errs.append('404 '+r.url) if r.status==404 and 'gb_' in r.url or r.status==404 and 'rv_' in r.url else None)
  pg.on('pageerror',lambda e:errs.append((e.stack or str(e))[:300]));pg.on('console',lambda m:errs.append(m.text[:300]) if m.type=='error' and '404' not in m.text else None)
  pg.goto('http://127.0.0.1:8765/index.html',wait_until='load');pg.wait_for_timeout(1200)
  J("(c)=>{localStorage.setItem('tl-tut','1');localStorage.setItem('tl-t291','1');localStorage.setItem('tl-open','1');startLife(c);const b=document.getElementById('tgo');if(b)b.click();S.tut73='skip';S.noTips=1;S.age=21;S.day=60;S.school='grad';S.cash=2500;S.bag=1;S.en=60;render()}",ch)
  for _ in range(7):
    pg.wait_for_timeout(250);J("()=>{const b=[...document.querySelectorAll('#mcard button')].find(b=>/no more tips/i.test(b.innerText));if(b)b.click();document.getElementById('modal').hidden=true}")
  return pg,J
if __name__=='__main__':
 with sync_playwright() as p:
  b=p.chromium.launch();shots=[]
  for nm,w,h,mob in(('ph',390,664,True),('sm',360,600,True),('lap',1280,720,False)):
    pg,J=life(b,w,h,mob);n=0
    def snap(l):
      f=f'/tmp/claude-0/q_{nm}_{l}.png';pg.screenshot(path=f);shots.append((nm,f))
    J("()=>{S.at=0;S.trust[0]=60;if(!S.known.includes(0))S.known.push(0);S.stockd=0;l31Meet(0);render()}");pg.wait_for_timeout(500)
    J("()=>{document.getElementById('modal').hidden=true;const g=G(PINFO[0].carries.includes('percs')?'percs':PINFO[0].carries[0]);qtyModal('buy',g)}");pg.wait_for_timeout(1900);snap('buy')
    print(nm,J("()=>{const o=document.getElementById('ok').getBoundingClientRect(),p=document.querySelector('.d5p');return [Math.round(o.bottom),innerHeight,p.scrollHeight-p.clientHeight,document.querySelector('.d5s').getBoundingClientRect().height,PINFO[0].carries.join()]}"))
    J("()=>document.getElementById('ok').click()");pg.wait_for_timeout(1000);snap('buying');pg.wait_for_timeout(1400);snap('bought');pg.wait_for_timeout(3000)
    print('  after',J("()=>[!!document.getElementById('dl275'),document.getElementById('modal').hidden,JSON.stringify(S.inv),S.cash]"))
    J("()=>{l31End(true);S.inv.percs=60;S.q.percs=70;S.paid.percs=8;render()}");pg.wait_for_timeout(300);snap('block')
    J("()=>qtyModal('sell',G('percs'))");pg.wait_for_timeout(2500);snap('sell')
    J("()=>{window._f275={low:1,cop:1};document.getElementById('ok').click();window._f275=null}")
    for i,t in enumerate((1000,900,900,1500,1500)):pg.wait_for_timeout(t);snap('s%d'%i)
    pg.wait_for_timeout(9000);print('  sold',J("()=>[!!document.getElementById('dl275'),JSON.stringify(S.inv),S.cash,S.log.slice(0,3).map(l=>l.t)]"));pg.close()
  print('errs',errs[:6]);b.close()
  for nm in('ph','sm','lap'):
    F=[Image.open(f).convert('RGB') for n,f in shots if n==nm]
    if nm=='lap':F=[i.resize((960,540)) for i in F]
    c=5 if nm!='lap' else 3;W,H=F[0].size;o=Image.new('RGB',(c*(W+8),-(-len(F)//c)*(H+8)),'#a33')
    for i,m in enumerate(F):o.paste(m,(i%c*(W+8),i//c*(H+8)))
    o.save(f'/tmp/claude-0/Q_{nm}.png')
