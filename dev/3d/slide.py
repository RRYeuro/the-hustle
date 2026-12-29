import subprocess,time
from playwright.sync_api import sync_playwright
sv=subprocess.Popen(['python3','-m','http.server','8797'],stdout=-3,stderr=-3);time.sleep(1)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']);g=b.new_page(viewport={'width':200,'height':200});g.goto('http://127.0.0.1:8797/index.html?t=1');g.wait_for_function('window.ready')
    for sh in(0,1):
        print(sh,g.evaluate("""sh=>{TK.set({yaw:0,pos:[-6,0,1.2],head:Math.PI/2,view:'body',keys:{d:1,shift:sh}});for(let i=0;i<30;i++)TK.step(1/120);TK.set({pos:[-6,0,1.2]});const o=[];let a=TK.feet();for(let i=0;i<(sh?170:330);i++){TK.step(1/120);const f=TK.feet();[0,1].forEach(k=>{if(f[k][1]<.045+ (sh?.02:0))o.push((f[k][0]-a[k][0])*120)});a=f}o.sort((x,y)=>x-y);return [TK.get().spd,'n',o.length,'median slide m/s',o[o.length>>1],'10-90%',o[Math.floor(o.length*.1)],o[Math.floor(o.length*.9)]]}""",sh))
    b.close()
sv.kill()
