from PIL import Image,ImageDraw
import numpy as np,cv2
KS=['tank','slick','shade','val','country','lucky'];S=900;A='/home/claude/the-hustle/art/'
def pm(p,s=1):
  m=Image.new('L',(S*2,S*2));ImageDraw.Draw(m).polygon([(x*2*s,y*2*s) for x,y in p],fill=255);return np.array(m.resize((S,S),1)).astype('float32')/255
def im(a):return Image.fromarray(a.clip(0,255).astype('uint8'),'RGBA')
B=[(460,197),(636,240),(540,623),(364,579)];ST=[(238,240),(418,212),(482,620),(302,648)]
o=Image.new('RGB',(1800,1200),'#a07050')
for i,k in enumerate(KS):
  a=np.array(Image.open(f'm1_{k}_p.png')).astype('float32')
  if k=='slick':pass
  bq=pm(B);bd=cv2.dilate(bq,np.ones((13,13)))
  skin=(a[...,0]>a[...,1]+12)&(a[...,3]>100);xx=np.mgrid[0:S,0:S][1]
  _q=(skin&(bq>.5)&(xx>488)).astype('uint8');_n,_l,_s,_=cv2.connectedComponentsWithStats(_q);_q=np.isin(_l,[z for z in range(1,_n) if _s[z,4]>1500]);th=cv2.dilate((skin&_q&(bq>.5)&(xx>488)).astype('uint8'),np.ones((11,11))).astype('float32');th=cv2.GaussianBlur(th,(0,0),1)*bd
  Rp=pm([(644,238),(548,625),(556,900),(900,900),(900,150),(660,150)])
  R=a.copy();R[...,3]*=np.maximum(Rp*(1-bq),0);T=a.copy();T[...,3]*=th
  # clean bill texture
  W,H=181,394;M=cv2.getPerspectiveTransform(np.float32(B),np.float32([(0,0),(W,0),(W,H),(0,H)]));t=cv2.warpPerspective(a[...,:3],M,(W,H));m=cv2.warpPerspective(th,M,(W,H))>.05;m=cv2.dilate(m.astype('uint8'),np.ones((9,9)))>0;rt=t[::-1,::-1];t[m]=rt[m]
  M2=cv2.getPerspectiveTransform(np.float32([(0,0),(W,0),(W,H),(0,H)]),np.float32(ST));w=cv2.warpPerspective(t,M2,(S,S));wm=pm(ST)
  L=a.copy();cutm=np.maximum(bd,Rp);L[...,3]*=(1-cutm);ins=wm*cutm;al=L[...,3:4]/255;oa=al+ins[...,None]*(1-al);L[...,:3]=np.where(oa>0,(L[...,:3]*al+w*ins[...,None]*(1-al))/np.maximum(oa,1e-4),0);L[...,3]=oa[...,0]*255
  for n,q in(('l',L),('r',R),('t',T)):im(q).resize((760,760),1).save(A+f'h361_{k}_m{n}.webp',quality=85,method=5)
  c=im(L);c.alpha_composite(im(R).transform((S,S),Image.AFFINE,(1,0,-90,0,1,-30)));c.alpha_composite(im(T).transform((S,S),Image.AFFINE,(1,0,-90,0,1,-30)));c=c.resize((600,600));o.paste(c,(i%3*600,i//3*600),c)
o.save('HANDS.png')
P={'tank':([(352,268),(366,330),(360,400),(360,500),(372,545),(600,545),(600,250)],(345,300)),'slick':([(318,285),(328,340),(328,470),(332,565),(600,565),(600,280)],(325,320)),'shade':([(325,285),(342,340),(342,500),(348,540),(600,540),(600,270)],(335,315)),
'val':([(325,300),(345,370),(372,425),(357,470),(357,545),(600,545),(600,290)],(340,330)),'country':([(335,270),(358,330),(356,420),(358,570),(600,570),(600,250)],(340,310)),'lucky':([(338,345),(348,400),(352,470),(358,550),(600,550),(600,330)],(340,350))}
o=Image.new('RGB',(1800,1200),'#a07050')
for i,k in enumerate(KS):
  a=np.array(Image.open(f'h1_{k}_p.png')).astype('float32');p,pv=P[k];m=pm(p,1.5);ar=a.copy();ar[...,3]*=cv2.dilate(m,np.ones((9,9)));b=a.copy();b[...,3]*=1-m
  im(b).resize((600,600),1).save(A+f'h361_{k}_hb.webp',quality=84,method=5);im(ar).resize((600,600),1).save(A+f'h361_{k}_ha.webp',quality=84,method=5)
  c=im(ar).rotate(-55,center=(p[0][0]*1.5+6,p[0][1]*1.5+9),resample=3);c.alpha_composite(im(b));c=c.resize((600,600));o.paste(c,(i%3*600,i//3*600),c)
o.save('HB.png')
