# cuts the Dec 30 sheets: heads and bodies off green, places into scenes
from PIL import Image
import numpy as np,sys
U='/mnt/user-data/uploads/';A='/home/claude/the-hustle/art/'
def panels(im,nx,ny):
  a=np.asarray(im.convert('RGB')).astype(int);H,W=a.shape[:2]
  return [(W*x//nx,H*y//ny,W*(x+1)//nx,H*(y+1)//ny) for y in range(ny) for x in range(nx)]
def key(c):
  a=np.asarray(c.convert('RGB')).astype(float);r,g,b=a[...,0],a[...,1],a[...,2];m=np.maximum(r,b);ex=g-m
  al=np.clip(1-(ex-30)/110,0,1);g2=np.where(ex>0,np.minimum(g,m+np.minimum(ex,6)),g)
  # tank's hoodie is green too: keep its colour where nothing is keyed
  keep=al>=.999;g2=np.where(keep,g,g2)
  o=np.dstack([r,g2,b,al*255]).clip(0,255).astype('uint8');return Image.fromarray(o)
def clean(o,pad=3):
  from scipy import ndimage as nd
  a=np.asarray(o).copy();m=a[...,3]>40;l,n=nd.label(m);
  if n>1:
    s=nd.sum(m,l,range(1,n+1));k=s.argmax()+1;big=s.max();ok=np.isin(l,[i+1 for i in range(n) if s[i]>big*.02]);a[...,3]=np.where(ok|~m&(nd.binary_dilation(ok,iterations=2)),a[...,3],0)
  return Image.fromarray(a)
def cut(f,nx,ny,rows,pre,inset):
  im=Image.open(U+f)
  for i,(x0,y0,x1,y1) in enumerate(panels(im,nx,ny)):
    c=im.crop((x0+inset,y0+inset,x1-inset,y1-inset));o=clean(key(c));bb=o.getchannel('A').point(lambda v:255 if v>30 else 0).getbbox();o=o.crop(bb);o=o.resize((o.width*2,o.height*2),Image.LANCZOS)
    o.save(f'{A}{pre}_{rows[i//nx]}_{i%nx}.webp',quality=86)
cut('b496035a-image.png',6,3,['tank','slick','shade'],'hd',5);cut('a31a62b2-image.png',6,3,['val','country','lucky'],'hd',5)
cut('ae5ce99c-image.png',5,3,['tank','slick','shade'],'bd',13);cut('2cfa699b-image.png',5,3,['val','country','lucky'],'bd',13)
N=[['cu_lock','cu_loud','cu_no','cu_open','pl_car','pl_bike','pl_suv','pl_porch','sl_car','sl_couch','sl_shelter','sl_out','st_late','st_home','mk_javi','mk_spot'],['ev_dry','ev_flood','ev_feds','ev_bad','ev_war','ev_check','ev_dark','ev_norm','lw_desk','lw_ring','lw_file','lw_diner','re_office','re_shop','re_clerk','hm_wake']]
for f,L in zip(['1c15e029-image.png','75689133-image.png'],N):
  im=Image.open(U+f).convert('RGB');a=np.asarray(im).astype(int).sum(2)
  for i,(x0,y0,x1,y1) in enumerate(panels(im,4,4)):
    c=im.crop((x0+17,y0+17,x1-17,y1-17));c=c.resize((560,round(560*c.height/c.width)),Image.LANCZOS);c.save(f'{A}z_{L[i]}.webp',quality=84)
