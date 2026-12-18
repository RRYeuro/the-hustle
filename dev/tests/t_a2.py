from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('http://localhost:8765/index.html');pg.wait_for_timeout(1500)
    print(pg.evaluate("""()=>{const o={};for(const k of ['g_stop','g_air','g_yard','g_ladder']){let h='';try{h=a2(k,340)}catch(e){h='ERR '+e}const m=/src="([^"]+)"/.exec(h);o[k]=m?m[1].slice(0,30):h.slice(0,40);o[k+'_ok']=m?m[1]===ART2[k]:null}return o}"""),errs);b.close()
