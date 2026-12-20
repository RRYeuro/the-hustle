from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':393,'height':852});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('http://localhost:8765/index.html');pg.wait_for_timeout(1500)
    pg.evaluate("startLife('slick')");pg.wait_for_timeout(300)
    pg.evaluate("document.querySelector('#tgo')&&document.querySelector('#tgo').click()");pg.wait_for_timeout(300)
    pg.evaluate("S.tut73='done';S.noTips=1;window.l73start=()=>{};S.cash=50000;S.day=30;S.age=17;S.home='apt';document.getElementById('modal').hidden=true;render()")
    ev=lambda js:pg.evaluate(js)
    # 1 tier label
    for h in [10,35,60,85]:
        ev(f"S.heat={h};render()");print('tier',h,ev("document.getElementById('heat').textContent"))
    # 2 sale heat
    print('saleHeat', ev("[l250.saleHeat(3.5,G('loud')),l250.saleHeat(28,G('snow')),l250.saleHeat(448,G('snow')),l250.saleHeat(10,G('percs'))]"))
    r=ev("""()=>{S.heat=10;S.custos=[{name:'Tee',gid:'loud',size:28,loy:60,buys:5,last:0,uc:false,r250:1}];S.inv.loud=100;S.paid.loud=5;S.q.loud=60;const h0=S.heat;serveCusto(0,false,{});document.getElementById('modal').hidden=true;return [h0,S.heat,S.inv.loud,S.h250.ls]}""")
    print('sale 28g',r)
    # 3 uc reroll
    r=ev("""()=>{let n=0;for(let i=0;i<400;i++){const c={name:'x',gid:'loud',size:7,loy:40,buys:0,last:0,uc:false};S.custos=[c];S.heat=85;S.inv.loud=0;serveCusto(0,false,{});document.getElementById('modal').hidden=true;if(c.uc)n++}return n}""")
    print('uc burning /400',r)
    # 5 stop card + options
    ev("S.inv.loud=20;S.heat=85;l250.copStop('stop')")
    print('stop card',ev("document.querySelector('#mcard h2').textContent"),ev("[...document.querySelectorAll('[data-o250]')].map(b=>b.textContent)"))
    ev("document.querySelector('[data-o250=\"2\"]').click()");print('tossed',ev("[S.inv.loud,S.heat]"))
    # move check triggers stop
    r=ev("""()=>{let n=0;for(let i=0;i<60;i++){S.h250.stopD=-99;S.inv.loud=10;S.heat=90;S.at=(S.at+1)%6;render();}return S.h250.stopD}""");print('move stopD',r,ev('S.day'))
    pg.wait_for_timeout(1200);ev("document.getElementById('modal').hidden=true")
    # 7 quiet day
    ev("S.heat=50;S.h250.ls=S.day-5;S.h250.ll=-99");h0=ev("S.heat");ev("l250.dayTick()");print('quiet',h0,ev("S.heat"))
    # 8 grow
    html=ev("paneTraps()");print('grow sec' in html, 'Grow room' in html, 'Kitchen' in html)
    ev("S.h250.grow=[];S.cash=50000")
    for i in range(2):
        ev("document.body.insertAdjacentHTML('beforeend','<button id=tp data-h250=pot></button>');document.getElementById('tp').click();document.getElementById('tp').remove()")
    print('pots',ev("S.h250.grow.length"))
    ev("const x=document.createElement('button');x.dataset.h250='seed';x.dataset.i='0';document.body.appendChild(x);x.click();x.remove()")
    for st in range(3):
        ev("const x=document.createElement('button');x.dataset.h250='water';x.dataset.i='0';document.body.appendChild(x);x.click();x.remove()")
        ev("S.day+=3;l250.dayTick();document.getElementById('modal').hidden=true")
    print('pot0',ev("JSON.stringify(S.h250.grow[0])"))
    w0=ev("S.inv.loud");ev("S.cap=9999;const x=document.createElement('button');x.dataset.h250='harv';x.dataset.i='0';document.body.appendChild(x);x.click();x.remove()")
    print('harvest',w0,ev("S.inv.loud"),ev("document.querySelector('#mcard h2').textContent"));ev("document.querySelector('[data-o250]').click()")
    # raid rips plants
    ev("S.h250.grow[1].st=2");ev("try{raid()}catch(e){}");pg.wait_for_timeout(200);print('after raid',ev("JSON.stringify(S.h250.grow.map(p=>p.st))"))
    ev("document.getElementById('modal').hidden=true")
    # 9 cook
    ev("S.h250.gear={press:1};S.h250.cookD=-99;S.en=100;S.cash=5000")
    ev("const x=document.createElement('button');x.dataset.h250='cook';x.dataset.k='percs';document.body.appendChild(x);x.click();x.remove()")
    print('cook intro',ev("document.querySelector('#mcard h2').textContent"),ev("!!document.getElementById('c250go')"))
    p0=ev("S.inv.percs||0");ev("document.getElementById('c250go').click()");pg.wait_for_timeout(300)
    pg.keyboard.down('Space');pg.wait_for_timeout(200);pg.keyboard.up('Space')
    ev("__c250.win()");pg.wait_for_timeout(300)
    print('cooked',p0,ev("S.inv.percs"),ev("document.querySelector('#mcard h2').textContent"),ev("mgOn"))
    ev("document.querySelector('[data-o250]').click()")
    # 6 lawyer
    print('law row','Stash defense' in ev("lawBody((t,s,b)=>t+'|'+s+'|'+b,(k,l,d)=>'b')"))
    ev("S.h250.ret=1;S.inv.snow=50;S.paid.snow=60;S.heat=40");ev("try{busted()}catch(e){console.log(e)}");pg.wait_for_timeout(1200)
    print('bust kept snow',ev("[S.inv.snow,S.h250.ret]"))
    ev("document.getElementById('modal').hidden=true;S.pr=null;S.inJail=0;S.prison=0")
    # 10 retake
    r=ev("""()=>{S.owner[2]='me';S.h250.own={2:S.day-30};const c=(S.crews||[]).find(c=>c.alive!==false&&c.id!==S.gang&&!c.ally);if(!c)return 'nocrew';l250.retake(2,c);return document.querySelector('#mcard h2').textContent}""");print('retake',r)
    ev("document.querySelector('[data-o250=\"2\"]').click()");print('after let go',ev("S.owner[2]"))
    # dev panel
    ev("devPanel()");print('dev btns',ev("document.querySelectorAll('[data-d250]').length"))
    ev("document.querySelector('[data-d250=\"rt\"]').click()");pg.wait_for_timeout(1300);print('dev retake',ev("document.querySelector('#mcard h2')&&document.querySelector('#mcard h2').textContent"))
    ev("document.getElementById('modal').hidden=true")
    # soak days
    ev("S.heat=80;for(let i=0;i<60;i++){try{shipDay()}catch(e){}document.getElementById('modal').hidden=true}");pg.wait_for_timeout(1500)
    print('errs',errs);b.close()
