import sys;sys.path.insert(0,'/home/claude/tools');import patch as P
s=P.load();c='<script id="skin264js">\n(function(){if(window._sk264)return;window._sk264=1;\n'+open('/home/claude/tools/look264.js').read()+open('/home/claude/tools/skin264.part.html').read()+'})();\n</script>'
open('/home/claude/tools/skin264.html','w').write(c)
i=s.find('<script id="skin264js">')
if i>=0:
  j=s.find('</script>',i)+9;s=s[:i]+c+s[j:]
else:
  s=P.add_skin(s,c,'skin264js')
  s=P.rep(s,"let c='';try{c=S&&S.char?ART2[k+'_'+S.char]:''}catch(e){}","let c='';try{c=S&&S.char?ART2[k+'_'+S.char]||(window._art264?_art264(k):''):''}catch(e){}")
  a="if(id==='lawyer'&&window.L259)d.appendChild(L259.office());";b=a+"if((id==='barber'||id==='mall')&&window.L264)d.insertBefore(L264.shopRow(id),d.querySelector('.row')&&d.querySelector('.row').parentNode===d?d.querySelector('.row'):null);"
  s=P.rep(s,a,b);p='/home/claude/tools/skin257.html';t=open(p).read();assert t.count(a)==1;open(p,'w').write(t.replace(a,b))
  a="Life has plans you don't know about yet.</p>\n    \n"
  assert s.count(a)==1
  s=s.replace(a,"Life has plans you don't know about yet.</p>\n    <button class=\"btn go\" data-who=\"own\" style=\"text-align:left;white-space:normal;text-transform:none;letter-spacing:0;padding:12px\">${window.L264?`<img src=\"${L264.uri(L264.rand(),{})}\" alt=\"\" style=\"width:64px;height:64px;border-radius:6px;object-fit:cover;float:right;margin-left:10px\">`:''}<b>Make your own</b><span style=\"display:block;font-family:var(--body);font-weight:400;font-size:14px;margin-top:3px\">Your face, hair, beard, clothes and story.</span></button>\n")
P.save(s)
