from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page();pg.goto('http://localhost:8765/index.html');pg.wait_for_timeout(1500)
    r=pg.evaluate("""()=>{const EV=l241.EV;const no=EV.filter(e=>!e.art).map(e=>e.id+':'+(e.who||'')+':'+(e.t||'').slice(0,50));return {n:EV.length,no:no,keys:Object.keys(window).filter(k=>/^(EVENTS|EVS|RANDOM|RE|EVT)/i.test(k)).slice(0,10)}}""")
    print(r);b.close()
