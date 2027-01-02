import sys,numpy as np
from PIL import Image,ImageDraw,ImageFilter
from scipy import ndimage as nd
src,outE,outP=sys.argv[1:4]
im=Image.open(src).convert('RGB');w,h=im.size;a=np.asarray(im).astype(float)
def mask(ps,b=0):
  m=Image.new('L',(w,h),0);D=ImageDraw.Draw(m)
  for p in ps:D.polygon([(x*w/100,y*h/100) for x,y in p],fill=255)
  if b:m=m.filter(ImageFilter.GaussianBlur(b))
  return np.asarray(m).astype(float)/255
L=[(2,58),(6,48),(12,40.5),(30,40.5),(44,41.5),(47.5,58),(47,71),(44,78),(39,90),(22,90),(20,80),(21.5,74),(20,67),(15,64.5),(10,64.5),(4,69),(2,66)]
RR=[(53,58),(56,42),(70,40.5),(90,42),(97,54),(95.5,55.6),(95,56.4),(92,58.3),(86,59),(82.8,60.5),(82.6,68),(83.2,80),(82.5,84),(79.5,84),(77,90),(61,90),(58,80),(54,72)]
M=mask([L,RR])>.5
Y,X=np.mgrid[0:h,0:w];x=X/w*100;y=Y/h*100
seam=np.where(x<22,65.5+(22-x)*.95,65.5);seam=np.where(x>79,65.5+(x-79)*.95,seam)
wall=y<seam
out=a.copy();k=6
for reg in(wall,~wall):
  # smooth fill from the clean pixels around it
  good=(~nd.binary_dilation(M,iterations=int(w*.008)))&reg&((y>34)|~wall)
  green=(a[...,1]>a[...,0]*1.06)&(a[...,1]>a[...,2]*1.06);dark=a.sum(2)<(200 if reg is wall else 230);good&=~green&~nd.binary_dilation(dark,iterations=3)
  good&=~((x<24)&(y>64))&~((x>70)&(y>86))
  num=np.zeros_like(a);den=np.zeros((h,w));tot=np.zeros_like(a);td=np.zeros((h,w))
  for s,wt in((w*.02,1),(w*.05,.05),(w*.13,.002),(w*.3,.00005)):
    g=nd.gaussian_filter(good.astype(float),s);td+=wt*g
    for c in range(3):tot[...,c]+=wt*nd.gaussian_filter(a[...,c]*good,s)
  f=tot/np.maximum(td,1e-9)[...,None]
  m=M&reg;rng=np.random.default_rng(3);n=nd.gaussian_filter(rng.normal(size=(h,w)),w*.012);n=n/n.std();n2=nd.gaussian_filter(rng.normal(size=(h,w)),w*.03);n2=(n2/n2.std()>.9)
  f=f+(n*2.2)[...,None]-(n2*7.)[...,None]
  out[m]=f[m]
q=Image.fromarray(out.clip(0,255).astype('uint8'))
gr=(a[...,1]>a[...,0]*1.05)&(a[...,1]>a[...,2]*1.12)&(y>40)&(y<76)&~M;gr=nd.binary_dilation(gr,iterations=max(1,int(w*.003)));gr=gr&(((x<28)&(y>60))|((x>78)&(y>54)))
FX=nd.gaussian_filter(gr.astype(float),w*.0015)[...,None]
# the line where the wall meets the floor
ln=Image.new('L',(w*2,h*2),0);D=ImageDraw.Draw(ln);P=[(0,86.4),(22,65.5),(79,65.5),(100,85.5)]
D.line([(px*w/50,py*h/50) for px,py in P],fill=255,width=round(w*.0075),joint='curve');D.line([(26*w/50,20*h/50),(26.2*w/50,65.5*h/50)],fill=255,width=round(w*.005));
D.line([(74*w/50,20*h/50),(74*w/50,65.5*h/50)],fill=255,width=round(w*.005))
# cracks so it isn't flat
import random;random.seed(5)
for cx,cy in((33,54),(60,50),(36,78),(66,76),(52,84),(90,47)):
  p=[(cx,cy)]
  for _ in range(5):p.append((p[-1][0]+random.uniform(-1.6,2.2),p[-1][1]+random.uniform(-1,1.3)))
  D.line([(u*w/50,v*h/50) for u,v in p],fill=170,width=round(w*.0035))
ln=np.asarray(ln.resize((w,h),1)).astype(float)/255*(M if 1 else 1)
o=np.asarray(q).astype(float);o=o*(1-ln[...,None]*.88)+np.array([30,28,30])*ln[...,None]*.88
sm=mask([L,RR],w*.003);o=a*(1-sm[...,None])+o*sm[...,None]
lu=o.mean(2,keepdims=True);o=o*(1-FX)+(lu*.35+np.array([128,123,110])*.55)*FX
Image.fromarray(o.clip(0,255).astype('uint8')).save(outE,quality=84,method=6)
# one plant
c=[(31,42),(33,46.5),(35.2,47.5),(34.6,50),(37.4,52),(36.8,54.5),(39.6,57),(38.4,59.5),(41,62.5),(39,65),(40,67.5),(36.4,69),(34,71.5),(32.4,73),(32.4,73.6),(36.5,74),(37.8,75.5),(37.2,77.6),(36,86.6),(31,88),(26,86.6),(24.9,77.6),(24.2,75.5),(25.6,74),(29.8,73.4),(29.6,72.6),(27.6,71),(24.5,69.6),(21.6,68.6),(22.6,66),(20.6,63.6),(23.4,60.4),(21.4,57.6),(25,55),(23.8,52),(27.2,50),(26.8,47.6),(29.4,46.2)]
al=mask([c],w*.0016);z=np.dstack([a,al*255]).clip(0,255).astype('uint8');z=Image.fromarray(z,'RGBA');z.crop((int(.2*w),int(.415*h),int(.415*w),int(.885*h))).save(outP+'3.webp',quality=90,method=6)
# just the pot, with dirt and a sprout
pot=[(24.9,74.6),(31,73.2),(37.2,74.6),(37.8,75.5),(37.2,77.6),(36,86.6),(31,88),(26,86.6),(24.9,77.6),(24.2,75.5)]
al=mask([pot],w*.0016);z=Image.fromarray(np.dstack([a,al*255]).clip(0,255).astype('uint8'),'RGBA');Z=3;big=z.resize((w*Z,h*Z),1);D=ImageDraw.Draw(big);S=lambda u,v:(u*w*Z/100,v*h*Z/100);lw=round(w*Z*.0042)
D.ellipse([*S(25.6,73.9),*S(36.4,77.2)],fill=(74,55,44,255),outline=(26,24,28,255),width=lw)
for u,v in((28,75.2),(31,76),(34,75.1),(30,74.8)):D.ellipse([*S(u,v),*S(u+.8,v+.5)],fill=(98,76,60,255))
bx=lambda i:i.crop((int(.235*w*Z),int(.60*h*Z),int(.385*w*Z),int(.885*h*Z))).resize((int(.15*w),int(.285*h)),1)
bx(big).save(outP+'0.webp',quality=90,method=6)
D.line([S(31,75.6),S(31.1,71)],fill=(26,40,24,255),width=lw*3);D.line([S(31,75.6),S(31.1,71)],fill=(98,140,70,255),width=lw)
for q in([(31.1,71.4),(28.6,70.6),(26.9,68.2),(29.9,68.8)],[(31.1,71),(33.4,69.8),(35.2,67.2),(32.1,68.2)]):
  D.polygon([S(*p) for p in q],fill=(92,140,70,255));D.line([S(*p) for p in q+q[:2]],fill=(26,40,24,255),width=lw,joint='curve')
bx(big).save(outP+'1.webp',quality=90,method=6)
