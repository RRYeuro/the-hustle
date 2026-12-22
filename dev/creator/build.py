import json,hashlib,re,shutil,sys
R='/home/claude/the-hustle/';D='/tmp/claude-0/cr/'
F={}
for k in('face','hm','hf','ex','hc','top','back','bg'):
    b=open(D+k+'.webp','rb').read();n='art/'+hashlib.sha1(b).hexdigest()[:12]+'.webp';open(R+n,'wb').write(b);F[k]=n
import os
if os.path.exists(D+'promo.webp'):
    b=open(D+'promo.webp','rb').read();PR='art/'+hashlib.sha1(b).hexdigest()[:12]+'.webp';open(R+PR,'wb').write(b)
else:PR=''
meta=[[m[k] for k in('x0','x1','y0','y1')] for m in json.load(open(D+'meta.json'))['top']]
lib="/* skin264 art: Gemini pieces cut off green, recolored and stacked on a canvas */\nconst PROMO="+json.dumps(PR)+",META="+json.dumps(meta)+";\n"+open(D+'comp.js').read().replace("FILES=window.CR_FILES","FILES="+json.dumps(F))+open(D+'cal.js').read()+r"""
const HAIRC=['#2a2220','#33211a','#5a3826','#8a5a34','#c79a52','#e9d3a0','#8c2f26','#b8432f','#7a3fa8','#2f5fc4','#d94f8c','#9a9aa4'],CLOTH=['#34333c','#f0eee9','#7c7f88','#b3262e','#d9702b','#e6b32e','#2f7a48','#1f4d3a','#2d58b0','#1d2b4f','#6d3f9e','#c7a27c','#5a3b2a','#d97fa6','#6f8fb5'];
const HAIR=[['shaved','Shaved'],['waves','Waves',0],['fade','Low fade',1],['taper','Curly taper',2],['afro','Afro',3],['hightop','High top',4],['twists','Short twists',5],['locs','Locs',6],['locbun','Loc bun',7],['rows','Cornrows',8],['boxb','Box braids',9],['curlytop','Sponge curls',10],['slick','Slick back',11],['curls','Big curls',12],['puffs','Afro puffs',13],['topbun','Top bun',14],['lowbun','Low bun',15],['pony','High ponytail',16],['bob','Bob',17],['silk','Silk press',18],['bangs','Bangs',19],['knot','Knotless braids',20],['llocs','Long locs',21],['halfup','Half up locs',22],['fro','Round afro',23]].map(a=>({k:a[0],n:a[1],i:a[2]}));
const BEARD=[{k:'none',n:'Clean'},{k:'stub',n:'Stubble',i:0,a:18},{k:'stache',n:'Mustache',i:1,a:16},{k:'goat',n:'Goatee',i:2,a:18},{k:'strap',n:'Chinstrap',i:3,a:18},{k:'full',n:'Full beard',i:4,a:18},{k:'long',n:'Long beard',i:5,a:18}];
const FACES=[['Calm','Mean','Smirk','Tired','Baby face','Strong jaw'],['Calm','Mean','Smirk','Tired','Round','Sharp']],BODY=[{k:'slim',n:'Slim'},{k:'reg',n:'Regular'},{k:'fit',n:'Athletic'},{k:'big',n:'Big'}];
const HAT=[{k:'none',n:'None'},{k:'cap',n:'Fitted',i:0},{k:'back',n:'Backwards',i:1},{k:'beanie',n:'Beanie',i:2},{k:'durag',n:'Durag',i:3},{k:'bucket',n:'Bucket',i:4},{k:'band',n:'Headband',i:5}],GLASS=[{k:'none',n:'None'},{k:'shades',n:'Shades',i:6},{k:'round',n:'Round',i:7},{k:'gold',n:'Gold frames',i:8}],MASK=[{k:'none',n:'None'},{k:'face',n:'Face mask',i:1},{k:'ski',n:'Ski mask',i:2}],CHAIN=[{k:'none',n:'None'},{k:'thin',n:'Thin gold',i:0},{k:'cuban',n:'Gold Cuban',i:1},{k:'ice',n:'Silver Cuban',i:2},{k:'cross',n:'Cross',i:3},{k:'two',n:'Two chains',i:4},{k:'pearl',n:'Pearls',i:5}],EAR=[{k:'none',n:'None'},{k:'hoop',n:'Gold hoops',i:1}],MARK=[{k:'none',n:'None'},{k:'scar',n:'Cheek scar'},{k:'mole',n:'Beauty mark'},{k:'freck',n:'Freckles'},{k:'aid',n:'Bandage'},{k:'neck',n:'Neck tattoo',a:18},{k:'star',n:'Face tattoo',a:18}];
const TOP=[{k:'tee',n:'Tee',i:0},{k:'gtee',n:'Graphic tee',i:0},{k:'hood',n:'Hoodie',i:1},{k:'hoodup',n:'Hood up',i:2},{k:'crew',n:'Crewneck',i:3},{k:'puff',n:'Puffer',i:4},{k:'vars',n:'Varsity',i:5},{k:'flan',n:'Flannel',i:6},{k:'track',n:'Track jacket',i:7},{k:'denim',n:'Denim jacket',i:8},{k:'polo',n:'Polo',i:9},{k:'turtle',n:'Turtleneck',i:10},{k:'suit',n:'Suit',i:11}];
const by=(A,k)=>A.find(x=>x.k===k)||A[0],VIEW={face:[-36,2,360,360],full:[-116,0,520,520],wide:[-276,-6,840,420],chest:[-96,150,480,400]};
/* a saved look to a picture */
function draw(L,o){o=o||{};const age=o.age||21,ok=(A,k)=>{const x=by(A,k);return x.a&&age<x.a?A[0]:x},j=o.jail,v=VIEW[o.view||'face'],w=o.w||(o.view==='wide'?840:o.view==='full'?640:460);
  return person({fem:L.fem,face:Math.min(5,L.face||0),skin:L.skin,body:L.body,hair:(x=>x==null?null:x)(by(HAIR,L.hair).i),hc:HAIRC[L.hc]||HAIRC[0],beard:(x=>x==null?null:x)(L.fem?null:ok(BEARD,L.beard).i),mark:(k=>k==='none'?0:k)(ok(MARK,L.mark).k),glass:j?0:by(GLASS,L.glass).i,mask:j?0:by(MASK,L.mask).i,ear:j?0:by(EAR,L.ear).i,hat:j?null:(x=>x==null?null:x)(by(HAT,L.hat).i),htc:CLOTH[L.htc]||CLOTH[0],chain:j?null:(x=>x==null?null:x)(by(CHAIN,L.chain).i),top:j?0:by(TOP,L.top).i,tc:j?'#d9702b':CLOTH[L.tc]||CLOTH[0],print:!j&&L.top==='gtee'?(L.gr||0)%4:null},{v,w,h:Math.round(w*v[3]/v[2]),lo:o.lo,bg:o.bg})}
const BLANK='data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7',isUp=()=>!!IM.bg&&!!IM.top&&!!IM.back;
const uri=(L,o)=>{if(!isUp()){load().catch(()=>{ready=null});return BLANK}try{return draw(L,o).toDataURL(o&&o.lo?'image/webp':'image/webp',o&&o.lo?.8:.88)}catch(e){console.error('sk264 draw',e);return BLANK}};
"""
open('/home/claude/tools/look264.js','w').write(lib);print(F,PR)
