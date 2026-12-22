import numpy as np,cv2,json
from PIL import Image
from scipy import ndimage as nd
U='/mnt/user-data/uploads/%s-image.webp'
F={'face':'0c7381a5','hm':'cf3b6256','hf':'5de4a95a','ex':'35dec8ed','hc':'2f13b08a','top':'c4d55b83'}
S=2;C=288;meta={}
def key(p):
    p=p.astype(np.float32);r,g,b=p[...,0],p[...,1],p[...,2];d=g-np.maximum(r,b)
    a=1-np.clip((d-12)/(222-12),0,1);a[(d>70)&(r<70)&(b<70)&(g<215)]=0
    a=np.where(a<.06,0,a);a3=np.maximum(a,.08)[...,None]
    col=(p-(1-a[...,None])*np.array([0,255,0],np.float32))/a3
    m=np.maximum(col[...,0],col[...,2]);col[...,1]=np.minimum(col[...,1],m+6)
    return np.dstack([np.clip(col,0,255),a*255])
for n,f in F.items():
    im=np.array(Image.open(U%f).convert('RGB'));print(n,im.shape)
    at=np.zeros((3*C*S,4*C*S,4),np.uint8);bk=at.copy();meta[n]=[]
    for i in range(12):
        x0,y0=(i%4)*C,(i//4)*C;p=im[y0+5:y0+C-5,x0+5:x0+C-5];big=cv2.resize(p,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC)
        q=key(big);H,W=q.shape[:2];al=q[...,3];info={}
        lab,k=nd.label(al>40);sz=nd.sum(al>40,lab,range(1,k+1)) if k else []
        # drop specks and unwanted loose bits
        for j,s in enumerate(sz):
            ys,xs=np.where(lab==j+1)
            if s<60 or (n=='hc' and i in(3,5) and s<max(sz)) or (n=='ex' and i<2+4 and s<900 and i!=1):al[lab==j+1]=0
        rgb=q[...,:3];lum=rgb.mean(2)/255;sat=(rgb.max(2)-rgb.min(2))/255
        if n in('hm','hf'):
            tan=(rgb[...,0]-rgb[...,2]>22)&(lum>.2);al*=np.where(tan,np.clip((.42-lum)/.2,0,1),1)
            grn=(rgb[...,1]-rgb[...,2]>25)&(rgb[...,1]>rgb[...,0]-12)&(lum>.17);al*=np.where(grn,.15,1)
            # hair cut off by the panel: give it ends
            xs=np.arange(W);cut=H-6-np.abs(((xs+3)%19)-9.5)*2.6-8*np.sin(xs/23.)
            if (al[-3:]>40).sum()>30:
                Y=np.arange(H)[:,None];al*=np.clip((cut[None,:]-Y)/3,0,1)
        if n=='ex' and i==0:al*=.75
        if (n=='hc' and i in(6,7,9,10)) or (n=='ex' and i in(8,11)):
            gd=(rgb[...,0]>rgb[...,2]+12)&(sat>.1);rgb[...,1]=np.where(gd,np.minimum(rgb[...,1],rgb[...,0]*.8),rgb[...,1]);al[:]=np.where(gd,255*np.power(al/255,.6),al)
        if n=='top':
            g=key(big)[...,3]<20;lab,k=nd.label(g);b0=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])));best=0
            for j in range(1,k+1):
                if j in b0:continue
                m=lab==j;ys,xs=np.where(m)
                if m.sum()>best and abs(xs.mean()-W/2)<45 and ys.mean()<H*.5:best=m.sum();hole=m
            hole=nd.binary_dilation(hole,iterations=2);ys,xs=np.where(hole);info={'x0':int(xs.min())+10,'x1':int(xs.max())+10,'y0':int(ys.min())+10,'y1':int(ys.max())+10}
            top=np.where(hole.any(0),hole.argmax(0),10**6);Y=np.arange(H)[:,None];back=(Y<top[None,:]+1)&hole.any(0)[None,:]
            o=np.dstack([rgb,al]).astype(np.uint8);b2=o.copy();b2[...,3]=np.where(back,b2[...,3],0)
            if i!=2:o[...,3]=np.where(back,0,o[...,3])
            bk[(i//4)*C*S+10:(i//4)*C*S+10+H,(i%4)*C*S+10:(i%4)*C*S+10+W]=b2
            if i==2:
                hh=np.zeros_like(o);hh[...,3]=hole*255;bk[(i//4)*C*S+10:(i//4)*C*S+10+H,(i%4)*C*S+10:(i%4)*C*S+10+W]=hh
        else:o=np.dstack([rgb,al]).astype(np.uint8)
        ys,xs=np.where(o[...,3]>60);info.update(bx=[int(xs.min())+10,int(ys.min())+10,int(xs.max())+10,int(ys.max())+10])
        meta[n].append(info);at[(i//4)*C*S+10:(i//4)*C*S+10+H,(i%4)*C*S+10:(i%4)*C*S+10+W]=o
    Image.fromarray(at).save(n+'.webp',quality=82,alpha_quality=85,method=6)
    if n=='top':Image.fromarray(bk).save('back.webp',quality=88,method=6)
json.dump(meta,open('meta.json','w'))
for n in meta:print(n,[ [v//2 for v in m['bx']] for m in meta[n]])
print([{k:v//2 for k,v in m.items() if k!='bx'} for m in meta['top']])
