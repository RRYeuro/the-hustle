# slices the OG scene sheets + Shilla sheet. og_scenes.py shilla.webp scenesA.webp scenesB.webp
import sys,numpy as np;from PIL import Image,ImageFilter;from scipy import ndimage as N
S,A,B=[Image.open(f).convert('RGB') for f in sys.argv[1:4]]
def key(p):
    q=np.asarray(p).astype(float);r,g,b=q[...,0],q[...,1],q[...,2];m=np.maximum(r,b);d=g-m
    al=np.clip(1-(d-18)/110,0,1);al[d<18]=1;q[...,1]=np.where(d>0,m+np.minimum(d,4),g)
    a=np.asarray(Image.fromarray((al*255).astype('uint8')).filter(ImageFilter.MinFilter(3))).astype(float)
    return Image.fromarray(np.dstack([q,a]).clip(0,255).astype('uint8'),'RGBA')
# Ricky asked for a black hat
a=np.asarray(A).astype(float).copy();x0,y0,x1,y1=1095,38,1225,118;q=a[y0:y1,x0:x1];l=q.mean(2);sat=q.max(2)-q.min(2)
lab,n=N.label((l>105)&(sat<45));cs=[i for i in range(1,n+1) if (lab==i).sum()>25 and 6<N.center_of_mass(lab==i)[1]<124];k=np.isin(lab,cs);k=N.binary_closing(k,iterations=4)|k;k=N.binary_dilation(k)
k=N.gaussian_filter(k.astype(float),.6)[...,None];q[:]=q*(1-k)+np.stack([l*.24+6,l*.24+6,l*.25+9],2)*k;A=Image.fromarray(a.clip(0,255).astype('uint8'))
X1=[(16,329),(347,663),(681,997),(1015,1328)];X2=[(5,332),(340,668),(676,1004),(1012,1339)]
def cut(im,X,Y,ids):
    for i,k in enumerate(ids):
        if not k:continue
        (l,r),(t,b)=X[i%4],Y[i//4];im.crop((l+1,t+1,r-1,b-1)).save(f'art/og_{k}.webp',quality=86,method=6)
cut(A,X1,[(16,370),(388,740)],'reta rock antwain ricky otto mojo fdr figgy'.split())
cut(B,X2,[(5,374),(382,750)],['drizzy','lack','dozier','heaven','euro','kessler',0,'all'])
p=S.crop((5,5,332,374));p=p.resize((800,round(p.height*800/p.width)),Image.LANCZOS);p=key(p).crop((0,0,800,800));z=np.asarray(p).astype(float).copy();e=np.arange(800);z[...,3]*=np.clip(np.minimum(e,799-e)/22,0,1)[None];Image.fromarray(z.astype('uint8'),'RGBA').resize((400,400),Image.LANCZOS).save('art/np_dozier.webp',quality=88,method=6)
def body(cx,top,name,l,r):
    s=524/(374-top);p=S.crop((l,top-2,r,374));p=key(p.resize((round(p.width*s),round(p.height*s)),Image.LANCZOS));c=Image.new('RGBA',(562,558));c.paste(p,(round(281-(cx-l)*s),558-p.height));c.save(f'art/{name}.webp',quality=88,method=6)
body(671,28,'sh_0',500,840);body(1180,49,'sh_1',1013,1338)
S.crop((5,383,332,710)).resize((384,384),Image.LANCZOS).save('art/sh_face.webp',quality=88);S.crop((341,383,1004,750)).save('art/sh_ship.webp',quality=86);S.crop((1013,383,1338,750)).save('art/sh_call.webp',quality=86)
