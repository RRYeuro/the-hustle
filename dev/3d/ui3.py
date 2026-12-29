import subprocess,time
from playwright.sync_api import sync_playwright
from PIL import Image
sv=subprocess.Popen(['python3','-m','http.server','8798'],stdout=-3,stderr=-3);time.sleep(1);er=[]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required']);g=b.new_page(viewport={'width':1000,'height':600});g.on('pageerror',lambda e:er.append(str(e)));g.on('console',lambda m:er.append(m.text[:200]) if m.type=='error' else None)
    g.goto('http://127.0.0.1:8798/index.html');g.wait_for_function('window.TK&&!document.getElementById("ld")',timeout=60000);g.wait_for_timeout(2500)
    g.evaluate("()=>{const o=AudioContext.prototype.createBufferSource;window.pl=[];AudioContext.prototype.createBufferSource=function(){const s=o.call(this),st=s.start.bind(s);s.start=()=>{const d=s.buffer.getChannelData(0);let m=0;for(const x of d)m=Math.max(m,Math.abs(x));pl.push([Math.round(performance.now()-window.kt),+s.buffer.duration.toFixed(2),+m.toFixed(2),this.state]);st()};return s}}")
    I=[];g.evaluate("addEventListener('keydown',()=>window.kt=performance.now(),true)")
    for n in range(4):
        g.keyboard.press('t');mx=0
        for i in range(4):
            g.wait_for_timeout(350);mx=max(mx,g.evaluate('TK.F0.open'))
            if i==2:g.screenshot(path=f'u{n}.png');I.append(Image.open(f'u{n}.png').convert('RGB'))
        g.wait_for_timeout(1800);print('mouth',round(mx,2),'after',round(g.evaluate('TK.F0.open'),2))
    print(g.evaluate('pl'),er,'quality step',g.evaluate('TK.lv()'));b.close()
o=Image.new('RGB',(2000,1200))
for i,x in enumerate(I):o.paste(x,(i%2*1000,i//2*600))
o.save('ui.png');sv.kill()
