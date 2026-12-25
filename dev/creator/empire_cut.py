# slices the Empire art. empire_cut.py desk map out cams attacks cities story starter
import sys,numpy as np;from PIL import Image,ImageFilter
D,M,O,C,X,Y,S,K=[Image.open(f).convert('RGB') for f in sys.argv[1:9]]
XW=[(16,329),(347,663),(681,997),(1016,1328)];YW=[(16,370),(388,740)];XB=[(5,332),(340,668),(676,1004),(1012,1339)];YB=[(5,374),(382,750)]
def cut(im,X,Y,pre,ids):
    for i,k in enumerate(ids):
        (l,r),(t,b)=X[i%4],Y[i//4];im.crop((l+2,t+2,r-2,b-2)).save(f'art/em_{pre}{k}.webp',quality=84,method=6)
B='stash grow chop trap studio ware laundry mansion'.split()
cut(O,XB,YB,'o_',B);cut(C,XW,YW,'i_',B[:7]+['wreck']);cut(X,XW,YW,'x_',B[:7]+['guard'])
cut(Y,XB,YB,'c_','home charlotte atlanta houston miami newyork losangeles chicago'.split());cut(S,XW,YW,'s_','plug sit truck tail robbed take feds top'.split())
M.crop((140,60,1215,712)).save('art/em_map.webp',quality=86,method=6)
def holes(im,n):   # green screens become see-through
    q=np.asarray(im).astype(float);r,g,b=q[...,0],q[...,1],q[...,2];m=np.maximum(r,b);d=g-m
    big=np.asarray(Image.fromarray(((d>60)*255).astype('uint8')).filter(ImageFilter.MaxFilter(7)))>0
    al=np.where(big,np.clip(1-(d-10)/90,0,1),1);q[...,1]=np.where(big&(d>0),m,g)
    Image.fromarray(np.dstack([q,al*255]).clip(0,255).astype('uint8'),'RGBA').save(f'art/em_{n}.webp',quality=86,method=6)
    from scipy import ndimage as N
    lab,k=N.label(al<.3)
    for i in range(1,k+1):
        ys,xs=np.where(lab==i)
        if len(xs)<2000:continue
        c=[(xs+ys).argmin(),(xs-ys).argmax(),(xs+ys).argmax(),(xs-ys).argmin()];print(n,[(int(xs[j]),int(ys[j])) for j in c])
holes(D,'desk');holes(K,'start')
