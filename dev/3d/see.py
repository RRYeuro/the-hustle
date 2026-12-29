import sys,subprocess,time
from playwright.sync_api import sync_playwright
from PIL import Image
def run(shots,w=560,h=800,out='s.png'):
    sv=subprocess.Popen(['python3','-m','http.server','8797'],stdout=-3,stderr=-3);time.sleep(1);er=[];I=[]
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']);g=b.new_page(viewport={'width':w,'height':h});g.on('console',lambda m:er.append(m.text[:400]) if m.type in('error','warning') else None);g.on('pageerror',lambda e:er.append(str(e)[:300]));g.goto('http://127.0.0.1:8797/index.html?t=1');g.wait_for_function('window.ready',timeout=60000);g.wait_for_timeout(900)
        for i,(o,n) in enumerate(shots):
            g.evaluate('([o,n])=>{TK.set(o);for(let i=0;i<n;i++)TK.step(1/60);TK.render()}',[o,n]);u=g.evaluate("()=>document.querySelector('canvas').toDataURL('image/jpeg',.93)");import base64,io;I.append(Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB'))
        print(g.evaluate('TK.get()'),[e for e in er if 'GPU stall' not in e][:4]);b.close()
    sv.kill();W=min(2000,sum(i.width for i in I));k=W/sum(i.width for i in I);J=[i.resize((round(i.width*k),round(i.height*k)),3) for i in I];o=Image.new('RGB',(sum(i.width for i in J),J[0].height));x=0
    for i in J:o.paste(i,(x,0));x+=i.width
    o.save(out)
if __name__=='__main__':
    a=sys.argv[1] if len(sys.argv)>1 else 'look'
    if a=='look':run([({'yaw':.75,'pit':.09,'dist':3.3,'head':.35},5),({'yaw':.42,'pit':.0,'dist':.62,'head':.35,'view':'face'},60),({'yaw':-.55,'pit':.3,'dist':5,'head':.1,'pos':[1.2,0,1.2],'view':'body'},30),({'yaw':3.4,'pit':.16,'dist':3.7,'head':.4,'keys':{'w':1}},50)])
    else:
        k={'shift':1 if a=='run' else 0,'d':1};S=[({'yaw':0,'pit':.06,'dist':3.1,'head':1.57,'pos':[-4,0,1.2],'keys':k,'view':'body'},50)]
        for i in range(7):S.append(({'yaw':0},(9 if a=='walk' else 5)))
        run(S,360,620)
