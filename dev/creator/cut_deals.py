src=open('/home/claude/the-hustle/dev/creator/cut_shoot.py').read();exec(src[:src.index('meta={}')])
F=['5ca92bb5','5a7e4b3c','405fa706','68e706a1','bc3d3cca'];A=[np.array(Image.open(f'/mnt/user-data/uploads/{f}-image.webp').convert('RGB')) for f in F];print([a.shape for a in A])
def cells(a,c,r):
    # black border lines near the even split
    h,w=a.shape[:2];lu=a.max(2)
    def cuts(n,L,ax):
        o=[0]
        for i in range(1,n):
            g=L*i//n;v=(lu.mean(ax))[g-10:g+11];k=g-10+int(np.argmin(v));o.append(k)
        return o+[L]
    X=cuts(c,w,0);Y=cuts(r,h,1);m=5*w//1152
    return [a[Y[j]+(m if j else 1):Y[j+1]-m, X[i]+(m if i else 1):X[i+1]-m] for j in range(r) for i in range(c)]
for n,a in zip(('day','night','spot'),A[:3]):
    for i,c in enumerate(cells(a,3,2)):Image.fromarray(c).save(f'{n}{i}.jpg',quality=92)
print(cells(A[0],3,2)[0].shape)
for i,c in enumerate(cells(A[3],4,3)):
    s=c.shape[1];q=key(c).astype(np.uint8);al=q[...,3];lab,k=nd.label(al>40);z=nd.sum(al>40,lab,range(1,k+1))
    for j,v in enumerate(z):
        if v<max(z)*.02:al[nd.binary_dilation(lab==j+1,iterations=2)]=0
    if i//2==2: # green hoodie: everything that is not the screen itself is solid
        rr,gg,bb=[c[...,k].astype(int) for k in range(3)];solid=nd.binary_opening(~((gg-np.maximum(rr,bb))>95),iterations=1);lab,k=nd.label(solid);z=nd.sum(solid,lab,range(1,k+1));solid=nd.binary_fill_holes(lab==1+int(np.argmax(z)));al[nd.binary_erosion(solid,iterations=2)]=255
    ins=nd.binary_erosion(al>245,iterations=3);sm=cv2.GaussianBlur(ins.astype(np.float32),(0,0),1)[...,None];q[...,:3]=(q[...,:3]*(1-sm)+c*sm).astype(np.uint8)
    Image.fromarray(q).save(f'plug{i//2}_{i%2}.png')
IT=['weed','weedbig','bars','percs','snow','kicks','lean','leanbig','bills','stack','pile','bag']
for i,c in enumerate(cells(A[4],4,3)):
    f=c.astype(float);r,g,b=f[...,0],f[...,1],f[...,2];mx=np.maximum(r,b);bgc=np.median(c[:20,:20].reshape(-1,3),0).astype(float)
    ex=np.clip((g-mx)/(bgc[1]-max(bgc[0],bgc[2])),0,1)
    ex=np.where(ex<.12,ex*np.clip((ex-.04)/.08,0,1),ex)   # olive buds and money are a little green on purpose
    if i in(0,1,8,9,10):ex=np.where(ex<.2,0,ex)
    a=1-ex;a=np.where(a<.06,0,a);C=np.where(a[...,None]>0,(f-(1-a[...,None])*bgc)/np.maximum(a[...,None],.05),0).clip(0,255)
    o=np.dstack([C,a*255]).astype(np.uint8);lab,k=nd.label(a>.15);z=nd.sum(a>.15,lab,range(1,k+1));keep=nd.binary_dilation(lab==1+int(np.argmax(z)),iterations=2);keep=nd.binary_fill_holes(keep);o[~keep,3]=0
    ys,xs=np.where(o[...,3]>30);Image.fromarray(o[ys.min():ys.max()+1,xs.min():xs.max()+1]).save(f'it_{IT[i]}.png')
P=Image.new('RGB',(1800,1000),'#5a4668')
for i in range(12):
    m=Image.open(f'plug{i//2}_{i%2}.png');m.thumbnail((300,300));P.paste(m,(i%6*300,i//6*300),m);m=Image.open(f'it_{IT[i]}.png');m.thumbnail((145,190));P.paste(m,(i*150,700),m)
P.save('/tmp/claude-0/dl.png')
