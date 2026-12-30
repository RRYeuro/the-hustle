from PIL import Image,ImageDraw
import numpy as np,cv2,os,sys
KS=['tank','slick','shade','val','country','lucky']
def fix(p,cl=None):
  a=np.array(Image.open(p).convert('RGBA')).astype(int);al=a[...,3]/255.;c=a[...,:3];lt=((c.max(2)-c.min(2))<22)&(c.min(2)>150)
  bg=(al<.5)
  for _ in range(9):
    g=cv2.dilate(bg.astype('uint8'),np.ones((3,3)))>0;bg|=g&lt
  if cl:
    n,l,st,ce=cv2.connectedComponentsWithStats((lt&~bg).astype('uint8'),connectivity=4)
    for i in range(1,n):
      if 12<st[i,4]<4000 and cl(ce[i][0],ce[i][1]) and np.median(c[l==i].min(1))>195:bg|=cv2.dilate((l==i).astype('uint8'),np.ones((3,3)))>0
  b=cv2.dilate(bg.astype('uint8'),np.ones((3,3)));A=cv2.GaussianBlur((1-b).astype('float32'),(0,0),1.0);A=np.clip((A-.35)/.45,0,1)
  n,l,st,_=cv2.connectedComponentsWithStats((A>.3).astype('uint8'));A*=np.isin(l,[i for i in range(1,n) if st[i,4]>3000])
  return Image.fromarray(np.dstack([c.astype('uint8'),(A*255).astype('uint8')]),'RGBA')
HR={**{('fg',k):(lambda x,y:y<480) for k in KS},('gu','val'):lambda x,y:x<212 or (x>428 and y<300),('gu','lucky'):lambda x,y:x<150 or (470<x<600 and y<500),('gd','val'):lambda x,y:x<400 and y<330,('gd','lucky'):lambda x,y:x<420 or x>560,
 ('h0','val'):lambda x,y:x<400 and y<340,('h0','lucky'):lambda x,y:x<410 or x>575,('h1','lucky'):lambda x,y:x<300 or (x>500 and y<560),('h1','slick'):lambda x,y:x<270 and y>650,('h1','val'):lambda x,y:(x<290 and y<420) or (x<210 and y>700)}
if __name__=='__main__':
  for s in sys.argv[1:]:
    o=Image.new('RGB',(1800,1200),'#a040c0')
    for i,k in enumerate(KS):
      h=HR.get((s,k));r=fix(f'{s}_{k}.png',(lambda x,y:(h and h(x,y)) or y>520) if s=='gd' else (lambda x,y:y<480 and (x<250 or x>650)) if (s,k)==('ck','tank') else h);r.save(f'{s}_{k}_p.png');t=r.resize((600,600),1);o.paste(t,(i%3*600,i//3*600),t)
    o.save(f'P_{s}.png')
