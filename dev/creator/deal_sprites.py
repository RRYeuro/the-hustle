from playwright.sync_api import sync_playwright
import base64,re,shutil
R='/home/claude/the-hustle/'
s=open(R+'index.html').read()
a="const bg=SI[SBG[q.b]];if(q.z)";assert s.count(a)==1;s=s.replace(a,"const bg=SI[SBG[q.b]];if(o.nb){}else if(q.z)")
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':390,'height':844})
  pg.route('**/index.html',lambda r:r.fulfill(body=s,content_type='text/html'))
  pg.goto('http://127.0.0.1:8765/index.html',wait_until='load');pg.wait_for_timeout(1500);
  for k in range(6):
    r=pg.evaluate("async()=>{try{await L264.sceneLoad();return 'ok'}catch(e){return String(e&&e.message||e)}}");print('load',r)
    if r=='ok':break
    pg.wait_for_timeout(1500)
  print(pg.evaluate("()=>{startLife('slick');const o=[];for(const k of ['PLUGPICS','PPICS','PLUGIMG','PLUGPIC','PORTRAITS','FACES'])try{const v=eval(k);o.push(k+':'+(Array.isArray(v)?v:Object.keys(v).slice(0,8).map(q=>q+'='+String(v[q]).slice(0,34))).slice(0,8))}catch(e){}return o.join(' | ')}"))
  pg.on('requestfailed',lambda r:print('fail',r.url[-40:]))
  LK=[dict(fem=0,face=1,skin=5,hair='',top='hood',tc=3),dict(fem=1,face=2,skin=4,top='hood',tc=6),dict(fem=0,face=3,skin=6,top='tee',tc=9),dict(fem=0,face=0,skin=3,top='puff',tc=5)]
  for i,l in enumerate(LK):
    for n in(4,7,10):
      d=pg.evaluate("""([i,l,n])=>{window._K=window._K||{};if(!_K[i]){let L;for(let k=0;k<60;k++){L=L264.rand(l.fem);if(L.mask==='none'&&L.glass==='none'&&(l.i===0||!/shav|bald|none/.test(L.hair)))break}delete l.hair;Object.assign(L,l);_K[i]=L}return L264.scene(_K[i],{b:0,p:n,x:.5,t:'#d8d6ea'},{nb:1,w:900}).toDataURL('image/png')}""",[i,l,n]);open(f'p{i}_{n}.png','wb').write(base64.b64decode(d.split(',')[1]))
  b.close()
for n,f in(('street','148787ec031a.jpg'),('dre','af66136f9b4a.jpg'),('car','0524395e41ef.webp')):shutil.copy(R+'art/'+f,n+'.'+f.split('.')[1])
shutil.copy('/tmp/claude-0/iP.png','percs.png')
from PIL import Image
o=Image.new('RGB',(1800,1100),'#556')
for i in range(4):
  for j,n in enumerate((4,7,10)):
    m=Image.open(f'p{i}_{n}.png');m.thumbnail((440,340));o.paste(m,(i*450,j*340),m)
o.paste(Image.open('street.jpg').resize((100,75)),(0,1020));print(Image.open('street.jpg').size,Image.open('dre.jpg').size,Image.open('car.webp').size);o.save('/tmp/claude-0/sp.png')
