import subprocess,time
from playwright.sync_api import sync_playwright
from PIL import Image
sv=subprocess.Popen(['python3','-m','http.server','8797'],stdout=-3,stderr=-3);time.sleep(1);er=[]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader'])
    for n,(w,h,m) in enumerate(((390,760,True),(1100,640,False))):
        c=b.new_context(viewport={'width':w,'height':h},has_touch=m,is_mobile=m);g=c.new_page();g.on('console',lambda m:er.append(m.text[:300]) if m.type=='error' else None);g.on('pageerror',lambda e:er.append(str(e)[:300]));g.goto('http://127.0.0.1:8797/index.html');g.wait_for_function('window.TK&&!document.getElementById("ld")',timeout=60000);g.wait_for_timeout(6000);p0=g.evaluate('TK.get().pos')
        if m:g.locator('[data-v=face]').tap()
        else:g.keyboard.down('d');g.wait_for_timeout(5000);g.keyboard.up('d')
        g.wait_for_timeout(9000);print(p0,g.evaluate('TK.get()'));g.screenshot(path=f'/tmp/u{n}.png',timeout=90000);c.close()
    b.close()
sv.kill();print(er[:4])
a,b_=Image.open('/tmp/u0.png').convert('RGB'),Image.open('/tmp/u1.png').convert('RGB');o=Image.new('RGB',(a.width+b_.width,max(a.height,b_.height)));o.paste(a,(0,0));o.paste(b_,(a.width,0));o.save('u.png')
