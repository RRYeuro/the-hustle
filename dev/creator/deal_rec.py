from playwright.sync_api import sync_playwright
import base64,subprocess,sys
S=[float(a) for a in sys.argv[1:]]
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':390,'height':844});pg.on('pageerror',lambda e:print(e));pg.on('console',lambda m:print(m.text))
  pg.goto('http://127.0.0.1:8766/demo.html');pg.evaluate("()=>ready")
  g=lambda t,q:base64.b64decode(pg.evaluate("([t,q])=>{frame(t);return document.getElementById('c').toDataURL('image/jpeg',q)}",[t,q]).split(',')[1])
  if S:
    from PIL import Image;import io
    o=Image.new('RGB',(400*len(S),844),'#555')
    for i,t in enumerate(S):o.paste(Image.open(io.BytesIO(g(t,.9))).resize((390,844)),(i*400,0))
    o.save('/tmp/claude-0/fr.png')
  else:
    f=subprocess.Popen('ffmpeg -y -loglevel error -f image2pipe -framerate 30 -c:v mjpeg -i - -c:v libx264 -crf 20 -preset fast -pix_fmt yuv420p -movflags +faststart'.split()+['/home/claude/out/deal preview 2.mp4'],stdin=subprocess.PIPE)
    for k in range(int(pg.evaluate('()=>DUR')*30)):f.stdin.write(g(k/30,.92))
    f.stdin.close();f.wait()
  b.close()
