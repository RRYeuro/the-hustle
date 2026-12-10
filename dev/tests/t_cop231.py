from playwright.sync_api import sync_playwright
R=[]
def ok(n,c):R.append(c);print(('PASS ' if c else 'FAIL ')+n)
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':393,'height':852});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto('http://127.0.0.1:8765/index.html',wait_until='load');pg.wait_for_timeout(1500);J=pg.evaluate
  def run(h,cash=100000):
    return J("""([h,cash])=>{startLife('shade');document.getElementById('modal').hidden=true;S.age=25;S.cash=cash;S.clean=0;S.heat=h;S.rep=80;S.soldiers=2;S.traps={0:1};S.fx.lawyer=0;S.strikes=0;window.noPrison=1;
      Math.random=()=>0.9;busted();return {cash:S.cash,rep:S.rep,traps:JSON.stringify(S.traps),sold:S.soldiers,heat:S.heat,strikes:S.strikes,hb:S.hb231||0,log:S.log.slice(0,3).map(x=>x.t)}}""",[h,cash])
  lo=run(10);hi=run(90)
  print(lo);print(hi)
  ok('low heat: no heavy case',lo['hb']==0)
  ok('high heat: more cash lost',hi['cash']<lo['cash'])
  ok('high heat: rep lost',hi['rep']<80)
  ok('high heat: trap raided',hi['traps'] in ('{"0":0}',))
  ok('high heat: still cops on you',hi['heat']>=45)
  ok('no errors',not errs);print(errs);b.close()
