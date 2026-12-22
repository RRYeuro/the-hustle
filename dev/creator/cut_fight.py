# cuts the 6 fight grids off green into atlases (12 cells, 4x3, 512px each)
import numpy as np,cv2,json,sys
from PIL import Image
from scipy import ndimage as nd
U='/mnt/user-data/uploads/%s-image.webp';F=['55786251','28e0895e','28214d1f','9a127655','86b5776c','99d0c5d0'];C=512
# panels whose punching fist is on the right, flipped so it is always on the left (1-based)
FL={1:[7],2:[5,7],3:[3,4,7],4:[7],5:[6,7]}
def key(p):
    p=p.astype(np.float32);r,g,b=p[...,0],p[...,1],p[...,2];d=g-np.maximum(r,b)
    a=1-np.clip((d-14)/(205-14),0,1);a[(d>70)&(r<75)&(b<75)&(g<215)]=0;a=np.where(a<.07,0,a);a3=np.maximum(a,.08)[...,None]
    col=(p-(1-a[...,None])*np.array([15,250,10],np.float32))/a3;m=np.maximum(col[...,0],col[...,2]);col[...,1]=np.minimum(col[...,1],m+4);dk=col.mean(2)<105;col[...,1]=np.where(dk,np.minimum(col[...,1],(col[...,0]+col[...,2])/2+1),col[...,1])
    return np.dstack([np.clip(col,0,255),a*255])
out={}
for n,f in enumerate(F):
    im=np.array(Image.open(U%f).convert('RGB'));H,W=im.shape[:2];cw,ch=W/4,H/3;at=np.zeros((3*C,4*C,4),np.uint8);mk=np.zeros((3*C,4*C),np.uint8);print(n,im.shape)
    for i in range(12):
        x0,y0,x1,y1=[round(v) for v in((i%4)*cw,(i//4)*ch,(i%4+1)*cw,(i//4+1)*ch)];p=im[y0:y1,x0:x1].astype(int);lum=p.mean(2);line=(lum<70)|(lum>232)
        def side(v,rev):
            k=0
            for j in range(20):
                if v[-1-j if rev else j]>.55:k=j+1
            return k+2
        cc,rr=line.mean(0),line.mean(1);l,rx,t,bt=side(cc,0),side(cc,1),side(rr,0),side(rr,1);q=p[t:p.shape[0]-bt,l:p.shape[1]-rx].astype(np.uint8)
        q=key(cv2.resize(q,(C,C),interpolation=cv2.INTER_CUBIC));al=q[...,3];lab,k=nd.label(al>40);sz=nd.sum(al>40,lab,range(1,k+1))
        for j,s in enumerate(sz):
            if s<max(sz)*.06:al[nd.binary_dilation(lab==j+1,iterations=2)]=0
        if n and i+1 in FL[n]:q=q[:,::-1]
        # cloth mask: big light gray areas only, so eyes and teeth keep their own color
        c=q[...,:3];s=c.max(2)-c.min(2);lu=c.mean(2);A=q[...,3]>120;cd=A&(s<34)&(lu>78)&~((c[...,2]>c[...,0]+7));lab,k=nd.label(nd.binary_erosion(cd,iterations=2));sz=nd.sum(np.ones_like(lab),lab,range(1,k+1));keep=np.zeros_like(cd)
        for j,z in enumerate(sz):
            ys,xs=np.where(lab==j+1)
            if z>C*C*(.0045) or (z>C*C*.0008 and n and ys.mean()>C*.5) or not n:keep|=lab==j+1
        # small slivers count as cloth when they sit right next to cloth (teeth and eyes sit in skin)
        l2,k2=nd.label(cd&~nd.binary_dilation(keep,iterations=2))
        for _ in range(2):
            near=nd.binary_dilation(keep,iterations=11);cnt=nd.sum(np.ones_like(l2),l2,range(1,k2+1))
            for j,z in enumerate(cnt):
                if z<25:continue
                m2=l2==j+1;rg=nd.binary_dilation(m2,iterations=7)&~m2;skn=(c[...,0]-c[...,2]>45)&A
                if (m2&near).any() and (rg&skn).sum()<rg.sum()*.62:keep|=m2
        big=nd.binary_dilation(keep,iterations=9)&(q[...,3]>8)&(s<46)&~((c[...,2]>c[...,0]+9)&(lu<140));fs=nd.binary_closing(big,iterations=2);g=cv2.GaussianBlur((fs*255).astype(np.uint8),(0,0),1.1)
        mk[(i//4)*C:(i//4+1)*C,(i%4)*C:(i%4+1)*C]=g
        at[(i//4)*C:(i//4+1)*C,(i%4)*C:(i%4+1)*C]=q.astype(np.uint8)
    a=at[...,3]>200;R=at[...,:3].astype(int);sk=a&(R[...,0]-R[...,2]>60)&(R.mean(2)>95);cl=a&(R.max(2)-R.min(2)<16)&(R.mean(2)>150)
    out[n]={'skin':[int(v) for v in np.percentile(R[sk],60,axis=0)],'cloth':int(np.percentile(R[cl].mean(1),70))}
    Image.fromarray(at).save(f'f{n}.webp',quality=84,alpha_quality=88,method=6)
    Image.fromarray(mk).resize((4*C//2,3*C//2),Image.LANCZOS).save(f'm{n}.webp',quality=60,method=6)
    bg=Image.new('RGBA',(4*C,3*C),(150,60,120,255));bg.alpha_composite(Image.fromarray(at));bg.convert('RGB').resize((1024,768)).save(f'p{n}.png')
json.dump(out,open('meta.json','w'));print(out)
