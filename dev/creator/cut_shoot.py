# cuts the shootout grids off green. Hands, 5 shooters, crew: atlases of 12 cells (4x3, 288x384). Cover: 12 trimmed pieces. Scenes: 6 jpgs
import numpy as np,cv2,json
from PIL import Image
from scipy import ndimage as nd
U='/mnt/user-data/uploads/%s-image.png';F={'h0':'764e4c17','h1':'00a60010','a':'dc022fb8','b':'3bf509dd','c':'b445befb','d':'4426664f','e':'d956907c','w':'5d0b85e4','v':'faaa084c'};CW,CH=288,384
def key(p,lo=14):
    p=p.astype(np.float32);r,g,b=p[...,0],p[...,1],p[...,2];d=g-np.maximum(r,b);a=1-np.clip((d-lo)/(205-lo),0,1);a[(d>70)&(r<75)&(b<75)&(g<215)&(g>130)]=0;a=np.where(a<.08,0,a);a3=np.maximum(a,.08)[...,None]
    col=(p-(1-a[...,None])*np.array([15,250,10],np.float32))/a3;m=np.maximum(col[...,0],col[...,2]);lim=m+(4 if lo<40 else 60);col[...,1]=np.minimum(col[...,1],lim)
    if lo<40:dk=col.mean(2)<105;col[...,1]=np.where(dk,np.minimum(col[...,1],(col[...,0]+col[...,2])/2+1),col[...,1])
    return np.dstack([np.clip(col,0,255),a*255])
def panel(im,i,nx=4,ny=3):
    H,W=im.shape[:2];cw,ch=W/nx,H/ny;x0,y0,x1,y1=[round(v) for v in((i%nx)*cw,(i//nx)*ch,(i%nx+1)*cw,(i//nx+1)*ch)];p=im[y0:y1,x0:x1].astype(int);lum=p.mean(2);line=(lum<70)|(lum>232);n=int(W*.026)
    def side(v,rev):
        k=0
        for j in range(n):
            if v[-1-j if rev else j]>.55:k=j+1
        return k+2
    cc,rr=line.mean(0),line.mean(1);l,r,t,b=side(cc,0),side(cc,1),side(rr,0),side(rr,1);return p[t:p.shape[0]-b,l:p.shape[1]-r].astype(np.uint8)
meta={}
for n,f in F.items():
    im=np.array(Image.open(U%f).convert('RGB'));print(n,im.shape);at=np.zeros((3*CH,4*CW,4),np.uint8);mk=np.zeros((3*CH,4*CW),np.uint8)
    for i in range(12):
        q=panel(im,i)
        if n=='v':
            q=key(cv2.resize(q,None,fx=1.6,fy=1.6,interpolation=cv2.INTER_CUBIC),95 if i in(2,3) else 14);al=q[...,3];lab,k=nd.label(al>60);sz=nd.sum(al>60,lab,range(1,k+1))
            for j,s in enumerate(sz):
                if s<max(sz)*.002:al[lab==j+1]=0
            ys,xs=np.where(al>60);q=q[ys.min():ys.max()+1,xs.min():xs.max()+1].astype(np.uint8);w=min(360,q.shape[1]);q=cv2.resize(q,(w,int(q.shape[0]*w/q.shape[1])),interpolation=cv2.INTER_AREA);Image.fromarray(q).save(f'cov{i}.webp',quality=82,method=6);meta.setdefault('cov',[]).append(q.shape[:2]);continue
        q=key(cv2.resize(q,(CW,CH),interpolation=cv2.INTER_CUBIC));q[:,:3,3]=0;q[:,-3:,3]=0;al=q[...,3];lab,k=nd.label(al>40);sz=nd.sum(al>40,lab,range(1,k+1))
        for j,s in enumerate(sz):
            if s<max(sz)*.02:al[nd.binary_dilation(lab==j+1,iterations=2)]=0
        c=q[...,:3];s=c.max(2)-c.min(2);lu=c.mean(2);A=q[...,3]>120;cd=A&(s<34)&(lu>104)&((cv2.medianBlur(lu.astype(np.uint8),17)>148)|(n!='a'))&((n!='h0')|(i!=11)|(c[...,0]-c[...,2]<9))&~(c[...,2]>c[...,0]+9);lab,k=nd.label(nd.binary_erosion(cd,iterations=2));sz=nd.sum(np.ones_like(lab),lab,range(1,k+1));keep=np.zeros_like(cd)
        for j,z in enumerate(sz):
            if z>CW*CH*.0016:
                if n=='h0':
                    ys,xs=np.where(lab==j+1)
                    if z<CW*CH*.012 or not(ys.max()>CH-14 or xs.min()<10 or xs.max()>CW-11) or np.median(lu[lab==j+1])<135:continue
                keep|=lab==j+1
        if n in('h1','e'):keep[:]=0
        big=nd.binary_dilation(keep,iterations=7)&(q[...,3]>8)&(s<44)&(lu>66);g=cv2.GaussianBlur((nd.binary_closing(big,iterations=2)*255).astype(np.uint8),(0,0),1);y,x=i//4*CH,i%4*CW;at[y:y+CH,x:x+CW]=q.astype(np.uint8);mk[y:y+CH,x:x+CW]=g
    if n=='v':continue
    R=at[...,:3].astype(int);a=at[...,3]>200;sk=a&(R[...,0]-R[...,2]>50)&(R.mean(2)>90);cl=mk>200;meta[n]={'skin':[int(v) for v in np.percentile(R[sk],60,axis=0)],'cloth':int(np.percentile(R[cl].mean(1),70)) if cl.any() else 200}
    Image.fromarray(at).save(f'{n}.webp',quality=84,alpha_quality=88,method=6);Image.fromarray(mk).resize((2*CW,3*CH//2),Image.LANCZOS).save(f'{n}_m.webp',quality=55,method=6)
    bg=Image.new('RGBA',(4*CW,3*CH),(120,60,130,255));bg.alpha_composite(Image.fromarray(at));t=np.array(bg.convert('RGB'));t[mk>120]=(t[mk>120]*[.4,.7,1.0]).astype(np.uint8);Image.fromarray(t).resize((576,576)).save(f'{n}_p.png')
im=np.array(Image.open(U%'318fc3f8').convert('RGB'));print('scene',im.shape)
for i in range(6):
    q=panel(im,i,3,2);Image.fromarray(q).save(f'sc{i}.jpg',quality=86);meta.setdefault('sc',[]).append(q.shape[:2])
json.dump(meta,open('meta.json','w'));print(meta)

# the car hood you hide behind, off the old street picture
b=np.array(Image.open('/home/claude/the-hustle/art/436a205cb144.jpg').convert('RGB'));H,W=b.shape[:2];P=np.array([[0,600],[130,533],[300,508],[450,503],[640,510],[780,533],[900,605],[900,675],[0,675]],float)*W/900
m=np.zeros((H*4,W*4),np.uint8);cv2.fillPoly(m,[(P*4).astype(np.int32)],255);m=cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA);y=int(498*W/900);Image.fromarray(np.dstack([b,m])[y:]).save('hood.webp',quality=86,method=6)
