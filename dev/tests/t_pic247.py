from playwright.sync_api import sync_playwright
T=['Fresh haircut','Count it','First paycheck','Broke','Late night','You got the job','Block party','Narcan saved','Parole check-in','Corner store','Retire your career?','Meet the connect']
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':393,'height':852});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('http://localhost:8765/index.html');pg.wait_for_timeout(1500)
    for t in T:
        r=pg.evaluate("""async(t)=>{modal('<h2>'+t+'</h2><p>test</p><button class=btn id=zz>ok</button>');const i=document.querySelector('#mcard img');if(!i)return 'none';await new Promise(r=>{if(i.complete)r();else{i.onload=r;i.onerror=r}});return i.naturalWidth+'x'+i.naturalHeight}""",t)
        print(t,'->',r)
    pg.evaluate("modal('<h2>Count it</h2><img src=\"art/x.jpg\"><p>x</p>')");print('with-img n=',pg.evaluate("document.querySelectorAll('#mcard img').length"))
    print(errs);b.close()
