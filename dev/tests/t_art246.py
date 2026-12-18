from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':393,'height':852});errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('http://localhost:8765/index.html');pg.wait_for_timeout(1500)
    r=pg.evaluate("""async()=>{const out=[];for(const k of l246.K){const u=ART2[k];const ok=await new Promise(res=>{const i=new Image();i.onload=()=>res(i.naturalWidth>0);i.onerror=()=>res(false);i.src=u});if(!ok)out.push(k)}return {n:l246.K.length,bad:out}}""")
    print(r,errs);b.close()
