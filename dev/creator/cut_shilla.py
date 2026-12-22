src=open('/home/claude/the-hustle/dev/creator/cut_shoot.py').read();exec(src[:src.index('meta={}')])
A=np.array(Image.open('/mnt/user-data/uploads/a95d36bd-image.webp').convert('RGB'));B=np.array(Image.open('/mnt/user-data/uploads/9c8d355d-image.webp').convert('RGB'));print(A.shape,B.shape)
def cuts(a,n,ax):
    L=a.shape[1-ax];lu=a.max(2).mean(ax);o=[0]
    for i in range(1,n):
        g=L*i//n;o.append(g-10+int(np.argmin(lu[g-10:g+11])))
    return o+[L]
X=cuts(A,4,0);Y=cuts(A,3,1);N=['p_s0','p_s1','p_b0','p_b1','k_s0','k_s1','k_b0','k_b1','shilla0','shilla1','side','case']
for i,n in enumerate(N):
    x,y=i%4,i//4;c=A[Y[y]+(5 if y else 1):Y[y+1]-5,X[x]+(5 if x else 1):X[x+1]-5]
    q=key(c).astype(np.uint8);al=q[...,3]
    if n[0]=='p' or n=='side':   # camo is green on purpose: anything that is not the screen stays solid, own color
        r,g,b=[c[...,k].astype(int) for k in range(3)];s=nd.binary_opening((g-np.maximum(r,b))<95);ins=nd.binary_erosion(s,iterations=2);al[ins]=255;q[...,:3][ins]=c[ins]
    lab,k=nd.label(al>40);z=nd.sum(al>40,lab,range(1,k+1))
    for j,v in enumerate(z):
        if v<max(z)*.02:al[nd.binary_dilation(lab==j+1,iterations=2)]=0
    im=Image.fromarray(q)
    if i>9:im=im.crop(im.getchannel('A').point(lambda v:255*(v>40)).getbbox())
    im.save(n+'.png')
w=B.min(2)>235;cols=np.where(w.mean(0)<.5)[0];rows=np.where(w.mean(1)<.5)[0]
def runs(v):
    s=np.split(v,np.where(np.diff(v)>5)[0]+1);return [(int(a[0]),int(a[-1])) for a in s if len(a)>100]
C,R=runs(cols),runs(rows);print(C,R)
for i,n in enumerate(['spot_night','spot_day','ship','face']):
    a,b=C[i%2];c,d=R[i//2];Image.fromarray(B[c+4:d-3,a+4:b-3]).save(n+'.jpg',quality=93)
S=Image.open('spot_night.jpg').convert('RGBA');W,H=S.size;h=H;T=S.copy();p=Image.open('shilla1.png');k=.62*H/p.height;p=p.resize((int(p.width*k),int(p.height*k)));T.alpha_composite(p,((W-p.width)//2,int(H*.86)-p.height))
m=Image.new('L',(W,H),0);from PIL import ImageDraw;ImageDraw.Draw(m).polygon([(a*W,b*H) for a,b in((.145,.795),(.92,.795),(1,.89),(1,1),(0,1),(0,.89))],fill=255);T.paste(S,(0,0),m)
g=Image.open('predator.png').rotate(-43,expand=True,resample=Image.BICUBIC);g=g.crop(g.getbbox());g=g.resize((int(W*.62),int(W*.62*g.height/g.width)));T.alpha_composite(g,(int(W*.2),int(H*.9)-g.height//2-10))
o=Image.new('RGB',(1500,1130),'#5b5470');o.paste(T.convert('RGB').resize((int(W*620/H),620)),(10,10))
for i,n in enumerate(['p_s0','p_s1','p_b0','p_b1','k_s0','k_s1','k_b0','k_b1']):q=Image.open(n+'.png').resize((245,245));o.paste(q,(480+i%4*252,60+i//4*280),q)
for i,n in enumerate(['shilla0','shilla1','side','case']):q=Image.open(n+'.png');q.thumbnail((340,440));o.paste(q,(20+i*370,670),q)
o.save('/tmp/claude-0/sh_p.png')
