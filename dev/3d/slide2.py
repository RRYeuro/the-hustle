import subprocess,time
from playwright.sync_api import sync_playwright
sv=subprocess.Popen(['python3','-m','http.server','8798'],stdout=-3,stderr=-3);time.sleep(1);er=[]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']);g=b.new_page(viewport={'width':390,'height':844},has_touch=True);g.on('pageerror',lambda e:er.append(str(e)));g.on('console',lambda m:er.append(m.text[:200]) if m.type=='error' else None)
    g.goto('http://127.0.0.1:8798/index.html?t=1');g.wait_for_function('window.ready',timeout=60000)
    for k in('walk','run'):print(k,g.evaluate('''k=>{TK.set({pos:[-6,0,1.2],head:1.57,yaw:0,view:'body',keys:{d:1,shift:k==='run'?1:0}});for(let i=0;i<30;i++)TK.step(1/60);let P=TK.feet(),S=[],L=9,NaNs=0;for(let i=0;i<(k==='run'?90:240);i++){TK.step(1/60);const q=TK.feet();q.forEach((f,j)=>{if(f.some(isNaN))NaNs++;if(f[1]<.034&&P[j][1]<.034)S.push(Math.abs(f[0]-P[j][0])*60)});P=q;L=Math.min(L,TK.get().low)}S.sort((a,b)=>a-b);return {n:S.length,med:S[S.length>>1],p80:S[Math.floor(S.length*.8)],low:L,NaNs}}''',k))
    print('swing',g.evaluate('''()=>{let m={};const see=()=>{for(const n of['sw_hem','sw_strL','sw_chain']){const r=TK.B[n].rotation;m[n]=[Math.min(m[n]?.[0]??9,r.x).toFixed(3)*1,Math.max(m[n]?.[1]??-9,r.x).toFixed(3)*1]}};TK.set({keys:{shift:0,d:0}});for(let i=0;i<60;i++){TK.step(1/60);see()}const e=TK.B.sw_strL.rotation.x;return [m,e]}'''))
    print('idle spin',g.evaluate('''()=>{const a=[];for(let i=0;i<1800;i++){TK.step(1/60);if(i%300===0)a.push(+TK.B.spine01.quaternion.w.toFixed(3))}return a}'''))
    g.goto('http://127.0.0.1:8798/index.html');g.wait_for_function('window.ready',timeout=60000);g.wait_for_timeout(500);g.click('#talk');g.wait_for_timeout(1500);g.screenshot(path='ui.png');print(er);b.close()
sv.kill()
