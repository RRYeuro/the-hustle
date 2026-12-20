from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('http://localhost:8765/index.html');pg.wait_for_timeout(1500)
    ev=pg.evaluate
    ev("startLife('val')");pg.wait_for_timeout(200)
    ev("S.tut73='done';S.noTips=1;S.cash=50000;S.day=30;S.age=17;S.home='apt';S.cap=9999;document.getElementById('modal').hidden=true;render()")
    clk=lambda a,i=None,k=None: ev("(()=>{const x=document.createElement('button');x.dataset.h250='%s';%s%sdocument.body.appendChild(x);x.click();x.remove();document.getElementById('modal').hidden=true})()"%(a,("x.dataset.i='%s';"%i) if i is not None else '',("x.dataset.k='%s';"%k) if k else ''))
    def grow(adds):
        ev("S.h250.grow=[]");clk('pot');clk('seed',0)
        for a in adds:clk('add',0,a)
        d=0
        for s in range(3):
            clk('water',0)
            while ev("S.h250.grow[0].st")==s+1 and d<20:
                ev("S.day+=1;l250.dayTick();document.getElementById('modal').hidden=true");d+=1
        w0=ev("S.inv.loud||0");ev("S.q.loud=50");clk('harv',0)
        return d,ev("S.inv.loud")-w0,ev("S.paid.loud"),ev("S.q.loud")
    ev("S.inv.loud=0")
    for adds in [[],['fert'],['speed'],['pgr'],['fert','speed','pgr']]:
        ev("S.inv.loud=0;S.paid.loud=0");print(adds,'days,grams,paid/g,q',grow(adds))
    html=ev("S.h250.grow[0].st=1;paneTraps()");print('add btns' ,html.count('data-h250=\"add\"'))
    # deferred stop
    r=ev("""()=>{S.h250.stopD=-99;S.inv.loud=10;S.heat=90;modal('<h2>Other</h2>');S.h250.pstop=0;let k=0;for(let i=0;i<80&&!S.h250.pstop;i++){S.at=(S.at+1)%6;render();}return S.h250.pstop}""")
    print('pending',r);ev("document.getElementById('modal').hidden=true;render()");pg.wait_for_timeout(1000)
    print('stop shows after',ev("document.querySelector('#mcard h2')&&document.querySelector('#mcard h2').textContent"))
    ev("document.getElementById('modal').hidden=true;render()");pg.wait_for_timeout(1000);print('then',ev("document.querySelector('#mcard h2').textContent"),ev('document.getElementById(\'modal\').hidden'))
    print('HTC',ev("[window.HTC, typeof heatTier]"))
    print('errs',errs);b.close()
