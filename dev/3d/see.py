import sys,subprocess,time
from playwright.sync_api import sync_playwright
from PIL import Image
def run(shots,w=560,h=800,out='s.png'):
    sv=subprocess.Popen(['python3','-m','http.server','8797'],stdout=-3,stderr=-3);time.sleep(1);er=[];I=[]
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']);g=b.new_page(viewport={'width':w,'height':h});g.on('console',lambda m:er.append(m.text[:400]) if m.type in('error','warning') else None);g.on('pageerror',lambda e:er.append(str(e)[:300]));g.goto('http://127.0.0.1:8797/index.html?t=1');g.wait_for_function('window.ready',timeout=60000);g.wait_for_timeout(900)
        for i,(o,n) in enumerate(shots):
            g.evaluate('([o,n])=>{TK.set(o);if(o.cand){if(o.cand=="talk")TK.setTalk(9);else TK.AN.idle=TK.AN[o.cand];for(let i=0;i<40;i++)TK.step(1/60);TK.setP(o.ip,o.ip)}if(o.wk)TK.AN.walk=TK.AN[o.wk];const FF=o.f;for(let i=0;i<n;i++)TK.step(1/60);if(o.shot)TK.shot(...o.shot);if(FF)for(const s of TK.FACE)TK.HD.morphs.forEach((n,i)=>{if(n in FF)s.morphTargetInfluences[i]=FF[n]});TK.render()}',[o,n]);u=g.evaluate("()=>document.querySelector('canvas').toDataURL('image/jpeg',.93)");import base64,io;I.append(Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB'))
        print(g.evaluate('TK.get()'),[e for e in er if 'GPU stall' not in e][:4]);b.close()
    sv.kill();W=min(9600,sum(i.width for i in I)) if out=='f.png' else min(2000,sum(i.width for i in I));k=W/sum(i.width for i in I);J=[i.resize((round(i.width*k),round(i.height*k)),3) for i in I];o=Image.new('RGB',(sum(i.width for i in J),J[0].height));x=0
    for i in J:o.paste(i,(x,0));x+=i.width
    o.save(out)
if __name__=='__main__':
    a=sys.argv[1] if len(sys.argv)>1 else 'look'
    N={'blink':0,'smile':0,'open':0,'oo':0,'up':0,'down':0};fv={'yaw':.42,'pit':.0,'dist':.6,'head':.35,'view':'face'}
    if a=='face':run([({**fv,'f':N},50),({**fv,'f':{**N,'blink':1}},2),({**fv,'f':{**N,'smile':1}},2),({**fv,'f':{**N,'open':.6}},2),({**fv,'f':{**N,'oo':1,'up':1}},2),({**fv,'f':{**N,'down':1,'open':.25}},2)],420,560);sys.exit()
    if a=='side':run([({**fv,'yaw':1.92,'f':N},8),({**fv,'yaw':1.2,'f':{**N,'open':.6}},3),({**fv,'yaw':.35,'f':{**N,'open':.6}},3)],560,640);sys.exit()
    if a=='hands':
        i={'head':0,'yaw':.5,'pos':[1,0,1]};u={'head':0,'pos':[1,0,1],'keys':{'shift':1,'s':1}}
        run([({**i,'shot':['wrist.L',[.55,.05,.35]]},30),({**i,'shot':['wrist.L',[-.1,.05,.6]]},1),({**u,'shot':['wrist.L',[.45,.1,.35]]},40),({**u,'shot':['wrist.L',[-.25,.05,.6]]},9),({'f':{**N,'open':.6},'keys':{'shift':0,'s':0},'shot':['head',[0,-.02,.6]]},60),({'f':{**N,'open':.25,'smile':.5},'shot':['head',[0,-.02,.6]]},1)],600,600);sys.exit()
    if a=='feet':
        S=[]
        for k in(0,1):
            for v in([1.5,-.05,0],[.25,.1,1.5]) :
                S.append(({'yaw':0,'pit':.05,'dist':3,'head':0,'pos':[-1,0,-1.8],'view':'body','keys':{'s':1,'shift':k},'shot':['root',[v[0],-.75+v[1],v[2]],26]},40))
                for i in range(7):S.append(({'shot':['root',[v[0],-.75+v[1],v[2]],26]},(8 if k==0 else 5)))
        run(S,300,300,'f.png');im=Image.open('f.png');w=im.width//4;o=Image.new('RGB',(w,im.height*4));[o.paste(im.crop((i*w,0,i*w+w,im.height)),(0,i*im.height)) for i in range(4)];o.resize((1800,int(o.height*1800/w)),3).save('s.png');sys.exit()
    if a=='front':
        S=[];o={'yaw':.1,'pit':.05,'dist':3.1,'head':0,'pos':[-1,0,.9],'view':'body','keys':{}}
        for i in range(6):S.append(({**o,'cand':'idle','ip':i/12},1))
        S.append(({'yaw':0,'pit':.05,'dist':3.3,'head':0,'pos':[-1.5,0,-1.6],'view':'body','keys':{'s':1}},35))
        for i in range(5):S.append(({'yaw':0},11))
        run(S,300,640);sys.exit()
    if a=='cand':
        k=sys.argv[2];S=[];o={'yaw':.55,'pit':.06,'dist':2.9,'head':.1,'pos':[1.2,0,.9],'view':'body','keys':{}}
        for i in range(8):S.append(({**o,'cand':k,'ip':i/8},1))
        run(S,420,700);sys.exit()
    if a=='wc':
        S=[({'cand':'','wk':sys.argv[2],'yaw':.4,'pit':.06,'dist':3.1,'head':1.57,'pos':[-4,0,1.2],'keys':{'d':1},'view':'body'},50)]
        for i in range(7):S.append(({'yaw':.4},9))
        run(S,360,620);sys.exit()
    if a=='mix':
        o={'yaw':.9,'pit':.1,'dist':2.4,'head':.35,'view':'body'}
        run([(o,300),({**o,'dist':1.25,'yaw':1.3,'pit':-.05},2),({'yaw':0,'pit':.05,'dist':1.7,'head':0,'pos':[-1.5,0,0],'keys':{'s':1,'shift':1},'view':'body'},55),({'keys':{'s':0,'shift':0}},9),({},6),({},40)],560,700);sys.exit()
    if a=='hand':run([({'yaw':.9,'pit':.1,'dist':1.7,'head':.35,'view':'body'},40),({'yaw':0,'pit':.04,'dist':2.2,'head':1.57,'pos':[-4,0,1.2],'keys':{'shift':1,'d':1}},52)],700,700);sys.exit()
    if a=='look':run([({'yaw':.75,'pit':.09,'dist':3.3,'head':.35},5),({'yaw':.42,'pit':.0,'dist':.62,'head':.35,'view':'face'},60),({'yaw':-.55,'pit':.3,'dist':5,'head':.1,'pos':[1.2,0,1.2],'view':'body'},30),({'yaw':3.4,'pit':.16,'dist':3.7,'head':.4,'keys':{'w':1}},50)])
    else:
        k={'shift':1 if a=='run' else 0,'d':1};S=[({'yaw':0,'pit':.06,'dist':3.1,'head':1.57,'pos':[-4,0,1.2],'keys':k,'view':'body'},50)]
        for i in range(7):S.append(({'yaw':0},(9 if a=='walk' else 5)))
        run(S,360,620)
