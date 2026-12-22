# 24 empty places + 3 sheets of 12 headless poses
import numpy as np,cv2,json,hashlib,os
from PIL import Image
from scipy import ndimage as nd
U='/mnt/user-data/uploads/%s-image.png';C=512;out={'bg':[],'body':[],'mask':[]}
def save(im,ext,**k):
    p='/tmp/_s.'+ext;im.save(p,**k);b=open(p,'rb').read();n=f"art/{hashlib.md5(b).hexdigest()[:12]}.{ext}";open(n,'wb').write(b);return n
for f in('496a52e6','a3db14b1'):
    im=Image.open(U%f).convert('RGB');W,H=im.size;print(im.size)
    for i in range(12):
        x0,y0,x1,y1=(i%3)*W/3,(i//3)*H/4,(i%3+1)*W/3,(i//3+1)*H/4;g=W/1024*3.2;c=im.crop((round(x0+g),round(y0+g),round(x1-g),round(y1-g))).resize((680,510),Image.LANCZOS);out['bg'].append(save(c,'jpg',quality=80,optimize=True))
exec(open('dev/creator/cut_fight.py').read().split('out={}')[0].split('def key(p):')[1].join(['def key(p):','']))
for f in('649ac689','3c0f8047','428f2dc1'):
    im=np.array(Image.open(U%f).convert('RGB'));H,W=im.shape[:2];print(im.shape);cw,ch=W/4,H/3;at=np.zeros((3*C,4*C,4),np.uint8);mk=np.zeros((3*C,4*C),np.uint8)
    for i in range(12):
        g=W/1152*3.5;x0,y0,x1,y1=round((i%4)*cw+g),round((i//4)*ch+g),round((i%4+1)*cw-g),round((i//4+1)*ch-g);q=key(cv2.resize(im[y0:y1,x0:x1],(C,C),interpolation=cv2.INTER_CUBIC));al=q[...,3]
        lab,k=nd.label(al>40);sz=nd.sum(al>40,lab,range(1,k+1))
        for j,s in enumerate(sz):
            if s<900:al[nd.binary_dilation(lab==j+1,iterations=2)]=0
        c=q[...,:3];s=c.max(2)-c.min(2);lu=c.mean(2);A=al>120;cd=A&(s<20)&(lu>84);lab,k=nd.label(nd.binary_erosion(cd,iterations=2));sz=nd.sum(np.ones_like(lab),lab,range(1,k+1));keep=np.zeros_like(cd)
        for j,z in enumerate(sz):
            if z>450:keep|=lab==j+1
        big=nd.binary_dilation(keep,iterations=8)&(al>8)&(s<30)&(lu>30);big=nd.binary_closing(big,iterations=2)
        if i==11:big&=~(lu<95)|nd.binary_dilation(keep,iterations=3)
        mk[(i//4)*C:(i//4+1)*C,(i%4)*C:(i%4+1)*C]=cv2.GaussianBlur((big*255).astype(np.uint8),(0,0),1.1);at[(i//4)*C:(i//4+1)*C,(i%4)*C:(i%4+1)*C]=q.astype(np.uint8)
    a=at[...,3]>200;R=at[...,:3].astype(int);m=(mk>200)&a;print('cloth',np.percentile(R[m].mean(1),70),'skin',np.percentile(R[a&(R[...,0]-R[...,2]>60)&(R.mean(2)>95)],60,axis=0))
    out['body'].append(save(Image.fromarray(at),'webp',quality=84,alpha_quality=88,method=6));out['mask'].append(save(Image.fromarray(mk).resize((4*C//2,3*C//2),Image.LANCZOS),'webp',quality=60,method=6))
json.dump(out,open('/tmp/claude-0/scn.json','w'));print(sum(os.path.getsize(x) for v in out.values() for x in v)//1024,'KB')
