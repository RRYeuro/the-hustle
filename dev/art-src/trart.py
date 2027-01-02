import sys;sys.path.insert(0,'/tmp/up')
from post2 import *
for r in 'hall front kit bag stash count porch up'.split():load('tr_'+r).filter(ImageFilter.UnsharpMask(1.4,35,2)).save(f'/home/claude/the-hustle/art/h385_{r}.webp',quality=82,method=6)

WIN.update({'tr_hall':[(42,21,52,34),(87,34,94,58)],'tr_front':[(41,29,60,58)],'tr_kit':[(45,28,62,50)],'tr_porch':[(13,15,100,52)]})
for r in 'hall front kit porch'.split():
  im=load('tr_'+r)
  if r=='porch':
    a=np.asarray(im).astype(float);h,w,_=a.shape;Y,X=np.mgrid[0:h,0:w];x=X/w*100;y=Y/h*100;o=255*(a/255)**.6;g=o.mean(2,keepdims=True);o=(g+(o-g)*1.12)*np.array([1.05,1.02,.94])
    P=Image.new('L',(w*2,h*2),0);D=ImageDraw.Draw(P);D.polygon([(u*w/50,v*h/50) for u,v in [(12.6,15.4),(88.4,15.4),(88.4,24),(85,25.4),(82,28.4),(78.5,31),(77,35),(73,36),(72.5,32),(58.5,30),(56.5,33),(53.5,36),(51,38.5),(50,42),(48.6,42),(47,37.5),(42.5,36),(39.2,34.5),(38.4,26),(33.6,21),(13.4,21.6)]],fill=255);D.ellipse([46.9*w/50,14*h/50,53.1*w/50,22.6*h/50],fill=0)
    m=np.asarray(P.resize((w,h),1)).astype(float)[...,None]/255
    t=((y-10)/35).clip(0,1)[...,None];sky=np.array([112,184,228])*(1-t)+np.array([212,232,238])*t;im=Image.fromarray((o*(1-m)+sky*m).clip(0,255).astype('uint8')).resize((w*2,h*2),1);D=ImageDraw.Draw(im)
    Z=lambda u,v:(u*w/50,v*h/50);K=(52,48,46);D.ellipse([*Z(47.9,16),*Z(52.1,22.2)],fill=(255,244,205),outline=(70,58,44),width=5);D.rectangle([*Z(49.2,14),*Z(50.8,16.8)],fill=(74,66,58))
    D.rectangle([*Z(71.6,17),*Z(73,45)],fill=(92,74,58),outline=K,width=3);D.rectangle([*Z(68.6,19),*Z(76,20)],fill=(92,74,58),outline=K,width=3)
    for a0,b0 in((21.6,20.4),(23,20.2),(34.5,26)):
      q=[Z(38+34*k/20,a0+(b0-a0)*k/20+4*(k/20)*(1-k/20)*3) for k in range(21)];D.line(q,fill=K,width=3)
    for cx,cy in((24,18),(62,24),(82,20)):
      for dx,dy,rr in((-2.6,.3,1.5),(0,0,2.1),(2.6,.4,1.4)):D.ellipse([*Z(cx+dx-rr*1.3,cy+dy-rr*.6),*Z(cx+dx+rr*1.3,cy+dy+rr*.6)],fill=(238,246,249))
    im=im.resize((w,h),1)
  else:im=day(im,WIN['tr_'+r],False)
  im.save(f'/home/claude/the-hustle/art/h385_{r}_d.webp',quality=82,method=6)
