# paints every person in skin288 into art/np_*.webp. python3 dev/creator/npcs.py (local server on 8765)
import base64;from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto('http://127.0.0.1:8765/index.html');g.wait_for_timeout(1500)
    R=g.evaluate("""async()=>{await L264.load();const o={};for(const q of Object.values(L288.P).concat(Object.values(L288.COPS)))o[q.id]=L264.draw(q.L,{age:30,w:400,bg:0}).toDataURL('image/webp',.86).split(',')[1];return o}""")
    OG='reta rock antwain ricky otto mojo fdr figgy drizzy lack dozier heaven euro kessler ruiz dawkins'.split()  # painted in Gemini, see og_cut.py
    R={k:v for k,v in R.items() if k not in OG}
    for k,v in R.items():open(f'art/np_{k}.webp','wb').write(base64.b64decode(v))
    print(len(R));b.close()
