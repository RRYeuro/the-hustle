src=open('/home/claude/the-hustle/dev/creator/cut_shoot.py').read();exec(src[:src.index('meta={}')])
import cv2
from scipy import ndimage as nd
F='459ad740 c58c00a3 e17e7f26 ad7e25dc a00e2023 80b5321d 2d7babe0 d870cbae 0cca6188 80c2cd67 e014b0bc 6883f6c3'.split()
A=[np.array(Image.open(f'/mnt/user-data/uploads/{f}-image.webp').convert('RGB')) for f in F]
def cells(a,c,r,m=5):
    h,w=a.shape[:2];lu=a.max(2)
    def cuts(n,L,ax):
        o=[0]
        for i in range(1,n):
            g=L*i//n;v=(lu.mean(ax))[g-10:g+11];o.append(g-10+int(np.argmin(v)))
        return o+[L]
    X=cuts(c,w,0);Y=cuts(r,h,1)
    return [a[Y[j]+m:Y[j+1]-m, X[i]+m:X[i+1]-m] for j in range(r) for i in range(c)]
R=['barber','gym','store','tire','pawn','pharm','hosp','mall','lawyer','airport','realty','school','home','park','rec','stadium','carlot','drive']
i=0
for a in A[:3]:
    for c in cells(a,3,2,6):Image.fromarray(c).save(f'bg_{R[i]}.jpg',quality=90);i+=1
P=[['barber0','barber1','trainer0','trainer1','raj0','raj1','unc0','unc1','pawn0','pawn1','pharm0','pharm1'],
['doc0','doc1','clerk0','clerk1','cole0','cole1','agent0','agent1','realtor0','realtor1','teacher0','teacher1'],
['coach0','coach1','sales0','sales1','friend0','friend1','girl0','girl1','raj2','pharm2','bounce0','bounce1'],
['slick0','slick1','tank0','tank1','shade0','shade1','val0','val1','country0','country1','lucky0','lucky1'],
['bar0','bar1','glove0','glove1','pay','open','can','bar_s','broom','plate','pen','wheel'],None,
['drink','snackbar','shake','spray','phone','carkey','housekey','chain','grill','ring','watch','pend'],
['hoodie','polo','suit','drip','mask','duffel','safe','shades','clip','ticket','paper','dice'],
['g1','g2','g3','g4','scan','printer','parts','grocery','box','roll','ball','trash']]
def cut(c):
    f=c.astype(np.float32);r,g,b=f[...,0],f[...,1],f[...,2];mx=np.maximum(r,b)
    bg=np.median(np.concatenate([c[:8].reshape(-1,3),c[:60,:8].reshape(-1,3)]),0).astype(float);d=bg[1]-max(bg[0],bg[2])
    ex=np.clip((g-mx)/d,0,1);ex=np.where(ex<.13,0,ex);ex=np.where(ex>.9,1,ex);a=1-ex
    # a green that is not joined to the screen is art (money, cloth): keep only strong key there
    o=f.copy();k=ex>0;am=np.maximum(a,.05)[...,None];un=(f-(1-a)[...,None]*bg)/am;o[k]=np.clip(un[k],0,255)
    o[...,1]=np.where(k,np.minimum(o[...,1],np.maximum(o[...,0],o[...,2])),o[...,1])
    al=(a*255).astype(np.uint8);lab,n=nd.label(al>40)
    if n:
        z=nd.sum(al>40,lab,range(1,n+1))
        for j,v in enumerate(z):
            if v<max(z)*.004:al[nd.binary_dilation(lab==j+1,iterations=2)]=0
    return np.dstack([o.astype(np.uint8),al])
for gi,a in enumerate(A[3:]):
    names=P[gi];pre='pp_' if gi<3 else 'mi_' if gi==3 else 'h1_' if gi==4 else 'h0_' if gi==5 else 'it_'
    if names is None:names=P[4]
    for nme,c in zip(names,cells(a,4,3,17 if gi==7 else 5)):
        q=cut(c);im=Image.fromarray(q)
        if pre=='it_':im=im.crop(im.getchannel('A').point(lambda v:255*(v>40)).getbbox())
        im.save(f'{pre}{nme}.png')
# contact sheet on purple to see fringes
import glob
fs=sorted(glob.glob('*_*.png'));W=13;S=Image.new('RGB',(W*125,((len(fs)+W-1)//W)*125),'#5a3f86')
for i,f in enumerate(fs):
    im=Image.open(f);im.thumbnail((123,123));S.paste(im,(i%W*125,i//W*125),im)
S.save('/tmp/claude-0/cs/all.png');print(len(fs),[Image.open(f'bg_{r}.jpg').size for r in R[:2]],Image.open('pp_raj0.png').size)
# same drink can in your hand as on the counter
D=Image.open('it_drink.png')
for n,(x0,y0,x1,y1) in {'h0':(92,64,176,224),'h1':(107,64,176,214)}.items():
    im=np.array(Image.open(f'{n}_can.png')).astype(int);c=np.zeros_like(im);d=np.array(D.resize((x1-x0,y1-y0),Image.LANCZOS)).astype(int);c[y0:y1,x0:x1]=d
    yy,xx=np.mgrid[:im.shape[0],:im.shape[1]]
    if n=='h0':t=(im[...,0]-im[...,2]>40)&(im[...,1]<im[...,0]*.82)&(im[...,3]>90);keep=nd.binary_closing(nd.binary_dilation(t&(xx>151+np.maximum(0,yy-128)*.45)&(yy>108),iterations=2),iterations=3)|((yy>205)&(xx>140)&t)
    else:
        sk=(im[...,0]-im[...,2]>30);sk=nd.binary_opening(sk,iterations=1);keep=nd.binary_dilation(sk,iterations=3)
    a=(c[...,3:]/255.)*(~keep)[...,None];box=(xx>=x0)&(xx<x1)&(yy>=y0)&(yy<y1)&~keep;im[box&(c[...,3]<40)]=[0,0,0,0]
    im=np.where(box[...,None]&(c[...,3:]>=40),c,im);Image.fromarray(im.astype(np.uint8)).save(f'{n}_can.png')
# the paper is drawn by the game, so take it out from under the hand
for n in('h0','h1'):
    im=np.array(Image.open(f'{n}_pen.png'));r=im[...,:3].astype(int);lu=r.mean(2);s=r.max(2)-r.min(2);yy,xx=np.mgrid[:im.shape[0],:im.shape[1]]
    p=((lu>138)&(s<34)&(im[...,3]>0)&((n=='h0')|(xx<206)|(yy<175)))
    lab,k=nd.label(p);z=nd.sum(p,lab,range(1,k+1));big=lab==1+int(np.argmax(z));im[...,3][nd.binary_dilation(big,iterations=2)]=0
    al=im[...,3];lab,k=nd.label(al>40);z=nd.sum(al>40,lab,range(1,k+1));al[~nd.binary_dilation(lab==1+int(np.argmax(z)),iterations=1)]=0;Image.fromarray(im).save(f'{n}_pen.png')
# loose pieces: the cash alone, the thumb alone (goes over what you hold), one die
info={}
for n in('h0','h1'):
    im=np.array(Image.open(f'{n}_pay.png'));lab,k=nd.label(im[...,3]>40)
    if n=='h1': # only the hand with the money
        z=nd.sum(im[...,3]>40,lab,range(1,k+1));im[...,3][lab!=1+int(np.argmax(z))]=0;Image.fromarray(im).save(f'{n}_pay.png')
    r,g,b=[im[...,i].astype(int) for i in range(3)];m=(g>=r-4)&(g>b)&(im[...,3]>120)&(g>70);m=nd.binary_closing(m,iterations=4);lab,k=nd.label(m);z=nd.sum(m,lab,range(1,k+1));ys,xs=np.where(lab==1+int(np.argmax(z)))
    info[n]=[round((xs.min()+xs.max())/2/im.shape[1],3),round((ys.min()+ys.max())/2/im.shape[0],3),round((ys.max()-ys.min())/im.shape[0],3)]
    o=np.array(Image.open(f'{n}_open.png'));mk=np.zeros(o.shape[:2],np.uint8);cv2.fillPoly(mk,[np.array([[76,84],[106,86],[112,124],[118,160],[100,182],[70,190],[62,150]])],255);mk=cv2.GaussianBlur(mk,(0,0),1.2);o[...,3]=(o[...,3].astype(int)*mk//255).astype(np.uint8);Image.fromarray(o).save(f'{n}_thumb.png')
print(info)
a=A[10];p=np.array([[998,708],[1043,686],[1090,706],[1088,768],[1043,792],[998,768]]);mk=np.zeros(a.shape[:2],np.uint8);cv2.fillPoly(mk,[p],255);q=cut(a[660:800,985:1100]);q[...,3]=(q[...,3].astype(int)*mk[660:800,985:1100]//255).astype(np.uint8);im=Image.fromarray(q);im.crop(im.getchannel('A').getbbox()).save('it_die.png')
im=np.array(Image.open('h0_pay.png'));quad=np.array([[108,76],[152,66],[216,84],[180,206],[118,200]]);mk=np.zeros(im.shape[:2],np.uint8);cv2.fillPoly(mk,[quad],255);r,g,b=[im[...,i].astype(int) for i in range(3)]
sk=((r-b>45)&(r>g+18)|(r+g+b<130))&(mk>0);t=np.zeros_like(mk);cv2.fillPoly(t,[np.array([[100,118],[162,112],[166,140],[122,168],[100,170]])],255);t2=np.where((t>0)&nd.binary_dilation(sk,iterations=3),255,0).astype(np.uint8)
f=cv2.inpaint(im[...,:3].copy(),t2,4,cv2.INPAINT_TELEA);al=np.where((im[...,3]>100)&(mk>0),255,0).astype(np.uint8);al[(r-b>45)&(r>g+18)&(t2==0)]=0;al=cv2.GaussianBlur(al,(0,0),.8);q=Image.fromarray(np.dstack([f,al]));pass
im=np.array(Image.open('h1_pen.png'));yy,xx=np.mgrid[:im.shape[0],:im.shape[1]];c=im[...,:3].astype(int);w=(c.min(2)>205)&(xx<240)&(yy>215)&(c.max(2)-c.min(2)>5);im[...,3][nd.binary_dilation(w)]=0;Image.fromarray(im).save('h1_pen.png')
