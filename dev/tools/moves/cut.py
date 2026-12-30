import sys;sys.path.insert(0,'/home/claude/up')
from up import up
from PIL import Image
import numpy as np,cv2
U='/mnt/user-data/uploads/';FN=dict(gd='f1f2c695',gu='2844459f',ck='d3e2ebde',m0='b6518c46',m1='6834485c',h0='404a2931',h1='9ce03f59',b0='96d15b12',b1='a597fb2b',fg='ad5564b1')
KS=['tank','slick','shade','val','country','lucky'];S=900
def panels(im):
  a=np.array(im.convert('RGB')).astype(int);d=a.max(2)<60;H,W=d.shape
  def lines(v,n):
    idx=[i for i in range(len(v)) if v[i]>.8];g=[]
    for i in idx:
      if g and i-g[-1][1]<=2:g[-1][1]=i
      else:g.append([i,i])
    return g
  X=lines(d.mean(0),W);Y=lines(d.mean(1),H)
  if len(X)==2:X=[[-1,-1]]+X+[[W,W]];Y=[[-1,-1]]+Y+[[H,H]];xs=[(X[i][1]+1,X[i+1][0]) for i in range(3)];ys=[(Y[i][1]+1,Y[i+1][0]) for i in range(2)]
  else:xs=[(X[i][1]+1,X[i+1][0]) for i in(0,2,4)];ys=[(Y[i][1]+1,Y[i+1][0]) for i in(0,2)]
  return xs,ys
def cut(c,sheet,k):
  c=c.resize((225*2,225*2),3) if False else c
  im=up(c).resize((S,S),1);a=np.array(im).astype(int);bgc=np.median(np.concatenate([a[8:60,8:200].reshape(-1,3),a[8:60,-200:-8].reshape(-1,3)]),0)
  near=(np.abs(a-bgc).max(2)<13);n,l,st,_=cv2.connectedComponentsWithStats(near.astype('uint8'),connectivity=4)
  seed=set(l[3])|set(l[:,3]);
  if sheet not in('b0','b1','fg'):seed|=set(l[:,-4])
  bg=np.zeros((S,S),bool)
  for i in range(1,n):
    m=l==i if (i in seed and st[i,4]>200) or st[i,4]>(700 if sheet!='ck' else 1500) else None
    if m is None:continue
    if i in seed or np.abs(a[m]-bgc).max(1).mean()<5:bg|=m
  bg=cv2.dilate(bg.astype('uint8'),np.ones((3,3),'uint8'));al=cv2.GaussianBlur((1-bg).astype('float32'),(0,0),1.0);al=np.clip((al-.35)/.45,0,1)
  n,l,st,_=cv2.connectedComponentsWithStats((al>.3).astype('uint8'));al*=np.isin(l,[i for i in range(1,n) if st[i,4]>3000])
  return Image.fromarray(np.dstack([a.astype('uint8'),(al*255).astype('uint8')]),'RGBA')
if __name__=='__main__':
  for s in sys.argv[1:] or FN:
    im=Image.open(U+FN[s]+'-image.png');xs,ys=panels(im);print(s,im.size,xs,ys);o=Image.new('RGB',(1800,1200),'#a040c0')
    for i,k in enumerate(KS):
      x0,x1=xs[i%3];y0,y1=ys[i//3];c=im.convert('RGB').crop((x0+2,y0+2,x1-2,y1-2));r=cut(c,s,k);r.save(f'{s}_{k}.png');t=r.resize((600,600));o.paste(t,(i%3*600,i//3*600),t)
    o.save(f'C_{s}.png')
