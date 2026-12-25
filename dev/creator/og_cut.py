# cuts the painted OG portraits (2 green grids of 8) into art/np_*.webp. python3 dev/creator/og_cut.py gridA gridB
import sys,numpy as np;from PIL import Image,ImageFilter
IDS='reta rock antwain ricky otto mojo fdr figgy drizzy lack dozier heaven euro kessler ruiz dawkins'.split()
def spans(line,mn):
    o=[];s=None
    for i,v in enumerate(list(line)+[False]):
        if v and s is None:s=i
        if not v and s is not None:
            if i-s>mn:o.append((s,i))
            s=None
    return o
for n,f in enumerate(sys.argv[1:3]):
    im=Image.open(f).convert('RGB');a=np.asarray(im).astype(int);H,W,_=a.shape
    g=(a[...,1]>200)&(a[...,0]<90)&(a[...,2]<90)
    xs=spans(g[8+H//50:H//50+20].mean(0)>.5,200);rows=[spans(g[:,xs[0][0]+6:xs[0][0]+14].mean(1)>.5,30)]
    # panel tops: first green row in each half; bottoms from the dark border
    t1=np.where(g[:H//2,xs[0][0]+20:xs[0][0]+60].all(1))[0][0];t2=H//2+np.where(g[H//2:,xs[0][0]+20:xs[0][0]+60].all(1))[0]
    t2=t2[t2>H//2+4][0] if not g[H//2+1,xs[0][0]+30] else t2[0]
    h=(t2-t1)-8 if n==0 else (t2-t1)-5
    print(f[-20:],xs,t1,t2,h)
    for i in range(8):
        x0,x1=xs[i%4];y0=(t1,t2)[i//4];p=im.crop((x0+2,y0+2,x1-2,min(H-3,y0+h-3)));s=800/p.width;p=p.resize((800,round(p.height*s)),Image.LANCZOS)
        q=np.asarray(p).astype(float);r,gg,b=q[...,0],q[...,1],q[...,2];m=np.maximum(r,b);d=gg-m
        al=np.clip(1-(d-18)/110,0,1);al[d<18]=1
        q[...,1]=np.where(d>0,m+np.minimum(d,4),gg)      # take the green spill off the edges
        A=Image.fromarray((al*255).astype('uint8')).filter(ImageFilter.MinFilter(3));A=np.asarray(A).astype(float)
        fx=np.clip(np.minimum(np.arange(800),799-np.arange(800))/22,0,1);A=A*fx[None]
        o=Image.fromarray(np.dstack([q,A]).clip(0,255).astype('uint8'),'RGBA').crop((0,0,800,800)).resize((400,400),Image.LANCZOS)
        o.save(f'art/np_{IDS[n*8+i]}.webp',quality=88,method=6)
