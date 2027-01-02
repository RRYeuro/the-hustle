import sys;sys.path.insert(0,'/tmp/up')
from post2 import *
A='/home/claude/the-hustle/art/p386_'
def sv(i,n,mx=620):
  i=i.crop(i.getchannel('A').point(lambda v:255 if v>90 else 0).getbbox());i.thumbnail((mx,mx),1);i.save(A+n+'.webp',quality=86,method=6);print(n,i.size);return i
def key(n,shift=0):
  im=load('fu_'+n);im=im if im.width>800 else im.resize((im.width*3,im.height*3),1);a=np.asarray(im).astype(float);R,G,B=a[...,0],a[...,1],a[...,2]
  ex=G-np.maximum(R,B);al=1-((ex-26)/70).clip(0,1);al=nd.minimum_filter(al,3)
  a[...,1]=np.minimum(G,np.maximum(R,B)*1.02+4);lab,k=nd.label(al>.5);sz=nd.sum(al>.5,lab,range(1,k+1));bad=np.zeros(al.shape,bool)
  for i,v in enumerate(sz):
    w=np.where(lab==i+1)
    if v<max(sz)*.004 or (w[0].min()<3 or w[1].min()<3 or w[0].max()>al.shape[0]-4 or w[1].max()>al.shape[1]-4) and v<max(sz)*.5:bad|=lab==i+1
  al[nd.binary_dilation(bad,iterations=3)]=0;al=nd.gaussian_filter(al,.7)
  return Image.fromarray(np.dstack([a,al*255]).clip(0,255).astype('uint8'),'RGBA')
def poly(n,p,f=None):
  im=load(n);im=im if im.width>800 else im.resize((im.width*3,im.height*3),1);w,h=im.size;m=Image.new('L',(w*2,h*2),0);ImageDraw.Draw(m).polygon([(x*w/50,y*h/50) for x,y in p],fill=255);m=m.resize((w,h),1).filter(ImageFilter.GaussianBlur(.6));a=np.asarray(im).astype(float)
  if f:a=f(a)
  return Image.fromarray(np.dstack([a,np.asarray(m)]).clip(0,255).astype('uint8'),'RGBA')
def main():
  from PIL import ImageOps
  for n in('bed1','bed2'):sv(ImageOps.mirror(key(n)),n)
  for n in('tv1','tv2','mic'):sv(key(n),n)
  r=key('rug');w,h=r.size;a=np.asarray(r).copy()
  # lamp and rug apart: the rug is redrawn whole, the lamp keeps its glow out
  L=a.copy();Y,X=np.mgrid[0:h,0:w];x=X/w*100;y=Y/h*100;lamp=(x>64)&(x<87)&(y<60)|(x>67.5)&(x<83)&(y>=60)&(y<72)
  glow=a[...,:3].astype(float);halo=(np.abs(x-75.5)>10.5)|(y<26.2);red=(glow[...,0]>glow[...,1]*1.45)&(y>58);lamp&=~nd.binary_dilation(red,iterations=2);L[...,3]=np.where(lamp&~((y<38)&halo),L[...,3],0)
  sv(Image.fromarray(L),'lamp',520)
  z=3;W,H=900,290;i=Image.new('RGBA',(W*z,H*z),(0,0,0,0));D=ImageDraw.Draw(i);E=lambda d,f,o=None,k=0:D.ellipse([d*z*1.0,d*z*.33,(W-d)*z,(H-d*.33)*z],fill=f,outline=o,width=k*z)
  E(4,(64,24,24,255));D.ellipse([6*z,2*z,(W-6)*z,(H-16)*z],fill=(132,48,50,255),outline=(44,20,20,255),width=5*z);D.ellipse([86*z,28*z,(W-86)*z,(H-44)*z],fill=(158,68,66,255),outline=(112,38,42,255),width=5*z);D.ellipse([210*z,68*z,(W-210)*z,(H-86)*z],outline=(122,44,48,255),width=4*z);sv(i.resize((W,H),1),'rug')
  teal=lambda a:(a.mean(2,keepdims=True)*np.array([.52,.86,.86])+np.array([2,8,10]))
  sv(poly('tr_front',[(0,56.3),(9,56),(16,54.6),(19.6,55.3),(21.7,57),(23,61.3),(27,61.4),(33.4,61.6),(34.3,63.5),(34.2,67),(33.6,76),(31.5,78),(17.6,91.8),(16.6,93.8),(12.2,94),(11.5,92.7),(0,91)],teal),'couch1')
  def blk(a):l=a.mean(2,keepdims=True);return (l/255)**1.35*255*np.array([.62,.6,.63])+np.array([8,7,8])
  sv(poly('tr_front',CP,blk),'couch2')
CP=[(0,56.3),(9,56),(16,54.6),(19.6,55.3),(21.7,57),(23,61.3),(27,61.4),(33.4,61.6),(34.3,63.5),(34.2,67),(33.6,76),(31.5,78),(17.6,91.8),(16.6,93.8),(12.2,94),(11.5,92.7),(0,91)]
COU=[(76.5,68.5),(80,67.3),(83,67),(84.5,58),(87,56.6),(100,55.5),(100,90),(97,89.5),(93,87.5),(77.5,79),(76.6,76)]
# a bare mattress on the floor, inked like the rest
def mat():
  z=3;i=Image.new('RGBA',(640*z,330*z),(0,0,0,0));D=ImageDraw.Draw(i);K=(40,30,28,255);P=lambda p,f,w=6:(D.polygon([(x*z,y*z) for x,y in p],f),D.line([(x*z,y*z) for x,y in p+p[:2]],K,w*z,'curve'))
  P([(20,190),(250,300),(250,322),(20,214)],(150,142,126,255));P([(250,300),(622,96),(622,122),(250,322)],(172,163,146,255));P([(20,190),(392,20),(622,96),(250,300)],(206,198,180,255))
  for k in range(1,6):t=k/6;D.line([((20+(392-20)*t)*z,(190-170*t)*z),((250+372*t)*z,(300-204*t)*z)],(176,167,150,255),3*z)
  for x,y,r in((210,214,26),(330,120,18)):D.ellipse([(x-r)*z,(y-r*.5)*z,(x+r)*z,(y+r*.5)*z],(190,176,146,255))
  P([(20,190),(190,112),(300,140),(340,178),(300,206),(336,240),(250,300),(250,314),(140,262),(18,206)],(112,116,126,255));P([(190,112),(214,102),(330,136),(372,176),(340,178),(300,140)],(138,142,152,255),5)
  for p in([(70,186),(150,220),(190,262)],[(150,148),(220,176),(262,222)],[(232,142),(270,166),(286,196)]):D.line([(x*z,y*z) for x,y in p],(82,85,95,255),4*z,'curve')
  P([(392,42),(430,26),(566,70),(590,92),(560,112),(520,120),(400,80),(380,60)],(226,222,210,255));D.line([(410*z,58*z),(470*z,78*z),(548*z,96*z)],(184,178,164,255),4*z,'curve')
  return i.resize((640,330),1)
if __name__=='__main__':main();sv(mat(),'bed0')
