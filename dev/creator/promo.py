import json,base64
from playwright.sync_api import sync_playwright
lib=open('/home/claude/tools/look264.js').read()
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page();pg.on('pageerror',lambda e:print('ERR',e));pg.goto('http://127.0.0.1:8765/manifest.json')
  r=pg.evaluate("(async()=>{"+lib+"""
  await load();const A=[{fem:0,face:2,skin:5,body:'reg',hair:'twists',hc:0,beard:'goat',mark:'none',ear:'none',hat:'none',htc:0,glass:'none',mask:'none',chain:'cuban',top:'hood',tc:3},{fem:1,face:2,skin:3,body:'reg',hair:'curls',hc:2,beard:'none',mark:'none',ear:'hoop',hat:'none',htc:0,glass:'none',mask:'none',chain:'none',top:'vars',tc:9},{fem:0,face:0,skin:6,body:'fit',hair:'fade',hc:0,beard:'full',mark:'none',ear:'none',hat:'cap',htc:0,glass:'shades',mask:'none',chain:'ice',top:'puff',tc:7}];
  const c=document.createElement('canvas');c.width=600;c.height=200;const x=c.getContext('2d');A.forEach((L,i)=>x.drawImage(draw(L,{w:400}),i*200,0,200,200));return c.toDataURL('image/webp',.88)})()""")
  open('promo.webp','wb').write(base64.b64decode(r.split(',')[1]));b.close()
