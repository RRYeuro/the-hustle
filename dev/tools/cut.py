import sys;sys.path.insert(0,'/home/claude/up')
from up import up
from PIL import Image,ImageDraw,ImageFilter
import numpy as np,cv2
S=900
for k in ['tank','slick','shade','val','country','lucky']:
  im=up(Image.open(f'{k}_up0.png')).resize((S,S),1);a=np.array(im).astype(int)
  mx=a.max(2);mn=a.min(2);neu=((mx-mn)<16)&(mn>138)
  n,l,st,_=cv2.connectedComponentsWithStats(neu.astype('uint8'),connectivity=4)
  bg=np.zeros((S,S),bool);edge=set(l[0])|set(l[-1])|set(l[:,0])|set(l[:,-1])
  for i in range(1,n):
    m=l==i
    if i in edge or (st[i,4]>900 and np.median(mn[m])>205) or (k=='shade' and st[i,4]>60 and st[i,1]>640) or (k in('val','lucky') and st[i,4]>25 and st[i,1]<400 and np.median(mn[m])>205 and not(405<st[i,0]+st[i,2]/2<495)):bg|=m
  if k=='shade':bg[118:143,285:602]=False
  bg=cv2.dilate(bg.astype('uint8'),np.ones((3,3),'uint8'))
  al=cv2.GaussianBlur((1-bg).astype('float32'),(0,0),1.0);al=np.clip((al-.35)/.45,0,1)
  n,l,st,_=cv2.connectedComponentsWithStats((al>.3).astype('uint8'));big=np.isin(l,[i for i in range(1,n) if st[i,4]>2500]);al*=big
  Image.fromarray(np.dstack([a.astype('uint8'),(al*255).astype('uint8')]),'RGBA').save(f'{k}_cut.png')
