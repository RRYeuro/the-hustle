# splits the dark inside of each wig onto its own layer (drawn behind the head) and removes thin leftovers on the collars
import numpy as np,cv2,hashlib,sys
from PIL import Image
def save(a,q=84):
    Image.fromarray(a).save('/tmp/_x.webp',quality=q,alpha_quality=90,method=6);h=hashlib.md5(open('/tmp/_x.webp','rb').read()).hexdigest()[:12];open(f'art/{h}.webp','wb').write(open('/tmp/_x.webp','rb').read());return f'art/{h}.webp'
out={}
for n,f in(('hm',sys.argv[1]),('hf',sys.argv[2])):
    a=np.array(Image.open(f).convert('RGBA'));B=np.load(f'/tmp/claude-0/{n}_in.npy');Y,X=np.mgrid[0:a.shape[0],0:a.shape[1]];y,x=Y%576,X%576
    # only over the cheeks, jaw and neck: the hairline and the ears stay as they are
    zone=(y>258)&(y<486)&(np.abs(x-288)<np.where(y<372,114,np.interp(y,[372,470,486],[114,72,70])))
    # the smooth inner edge of the patch goes too
    m=(B&zone);m=cv2.dilate(m.astype(np.uint8),np.ones((11,11)))>0;m=(m&zone&(a[...,:3].mean(2)<66))
    s=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.0);fr=a.copy();fr[...,3]=(a[...,3]*(1-np.where(m,1,np.minimum(1,s*1.6)))).astype(np.uint8);bk=a.copy();bk[...,3]=np.where(cv2.dilate(m.astype(np.uint8),np.ones((9,9)))>0,a[...,3],0)
    out[n]=save(fr);out[n+'b']=save(bk,70)
t=np.array(Image.open(sys.argv[3]).convert('RGBA'));al=t[...,3]
for i in range(12):
    if i==2:continue
    y,x=(i//4)*576,(i%4)*576;c=al[y:y+576,x:x+576];o=cv2.morphologyEx((c>30).astype(np.uint8),cv2.MORPH_OPEN,np.ones((9,9)));o=cv2.dilate(o,np.ones((7,7)));c[(o==0)]=0
out['top']=save(t,86);print(out)
