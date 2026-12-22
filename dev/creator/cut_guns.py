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

# cuts the two gun grids (square panels) into 4x3 atlases; art sits at the bottom of a 288x384 cell
import hashlib,shutil
tips={};names={}
for n,f in {'g0':'d695f59d','g1':'9dffdff6'}.items():
    im=np.array(Image.open(U%f).convert('RGB'));at=np.zeros((3*CH,4*CW,4),np.uint8);mk=np.zeros((3*CH,4*CW),np.uint8);tips[n]=[]
    for i in range(12):
        q=key(cv2.resize(panel(im,i),(CW,CW),interpolation=cv2.INTER_CUBIC));q[:,:3,3]=0;q[:,-3:,3]=0;q[:3,:,3]=0;q[-3:,:,3]=0;al=q[...,3];lab,k=nd.label(al>40);sz=nd.sum(al>40,lab,range(1,k+1))
        for j,s in enumerate(sz):
            if s<max(sz)*.02:al[nd.binary_dilation(lab==j+1,iterations=2)]=0
        c=q[...,:3];s=c.max(2)-c.min(2);lu=c.mean(2);A=al>120;keep=np.zeros(A.shape,bool)
        if n=='g0':
            cd=A&(s<34)&(lu>118);cd=nd.binary_erosion(cd,iterations=1);lab,k=nd.label(cd)
            for j in range(1,k+1):
                L=lab==j
                if L.sum()<CW*CW*.004:continue
                ys,xs=np.where(L)
                if ys.max()>CW-17 and np.median(lu[L])>140:keep|=L
        big=nd.binary_dilation(keep,iterations=6)&(al>8)&(s<44)&(lu>66);g=cv2.GaussianBlur((nd.binary_closing(big,iterations=2)*255).astype(np.uint8),(0,0),1);y,x=i//4*CH+CH-CW,i%4*CW;at[y:y+CW,x:x+CW]=q.astype(np.uint8);mk[y:y+CW,x:x+CW]=g
        if i%2==0:
            ys,xs=np.where(al[:int(CW*.5)]>150);x0=xs.min();yy=ys[xs<=x0+5].mean();tips[n].append([round(float(x0+2)/CW,3),round(float(yy+CH-CW)/CH,3)])
    R=at[...,:3].astype(int);a=at[...,3]>200;sk=a&(R[...,0]-R[...,2]>50)&(R.mean(2)>90)&(R[...,1]>100);cl=mk>200
    names[n]={'base':[[int(v) for v in np.percentile(R[sk],60,axis=0)],int(np.percentile(R[cl].mean(1),70)) if cl.any() else 200]}
    Image.fromarray(at).save(f'{n}.webp',quality=84,alpha_quality=88,method=6);Image.fromarray(mk).resize((2*CW,3*CH//2),Image.LANCZOS).save(f'{n}_m.webp',quality=55,method=6)
    bg=Image.new('RGBA',(4*CW,3*CH),(120,60,130,255));bg.alpha_composite(Image.fromarray(at));t=np.array(bg.convert('RGB'));t[mk>120]=(t[mk>120]*[.4,.7,1.0]).astype(np.uint8);Image.fromarray(t).resize((700,700)).save(f'{n}_p.png')
    for k,p in(('at',f'{n}.webp'),('mk',f'{n}_m.webp')):
        if k=='mk' and n=='g1':continue
        h='art/'+hashlib.md5(open(p,'rb').read()).hexdigest()[:12]+'.webp';shutil.copy(p,'/home/claude/the-hustle/'+h);names[n][k]=h
json.dump([tips,names],open('g.json','w'));print(tips,names)
