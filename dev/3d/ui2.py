import subprocess,time
from playwright.sync_api import sync_playwright
sv=subprocess.Popen(['python3','-m','http.server','8798'],stdout=-3,stderr=-3);time.sleep(1);er=[]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']);g=b.new_page(viewport={'width':390,'height':844},has_touch=True);g.on('pageerror',lambda e:er.append(str(e)));g.on('console',lambda m:er.append(m.text[:200]) if m.type=='error' else None)
    g.goto('http://127.0.0.1:8798/index.html?t=1');g.wait_for_function('window.ready',timeout=60000)
    g.goto('http://127.0.0.1:8798/index.html');g.wait_for_function('window.TK&&!document.getElementById("ld")',timeout=60000);g.wait_for_timeout(3000);g.locator('#talk').tap(no_wait_after=True,timeout=60000);g.wait_for_timeout(1500);g.screenshot(path='ui.png');print(er);b.close()
sv.kill()
