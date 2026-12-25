# the six OG looks from their profile pictures + the group shots. og_looks2.py faces scenes group
import sys,numpy as np;from PIL import Image;import importlib.util as U
F,S,G=[Image.open(f).convert('RGB') for f in sys.argv[1:4]]
src=open('dev/creator/og_scenes.py').read();a=src.index('def key');b=src.index('# Ricky');exec("from PIL import ImageFilter\n"+src[a:b])
I='rock otto mojo fdr figgy lack'.split();X=[(5,444),(453,892),(901,1339)];Y=[(5,374),(382,750)];C=[225,672,1120]
for n,k in enumerate(I):
    (l,r),(t,bm)=X[n%3],Y[n//3];S.crop((l+1,t+1,r-1,bm-1)).save(f'art/og_{k}.webp',quality=86,method=6)
    h=bm-t-2;x=C[n%3]-h//2;p=key(F.crop((x,t+1,x+h,t+1+h)).resize((800,800),Image.LANCZOS));z=np.asarray(p).astype(float).copy();e=np.arange(800);z[...,3]*=np.clip(np.minimum(e,799-e)/22,0,1)[None]
    Image.fromarray(z.astype('uint8'),'RGBA').resize((400,400),Image.LANCZOS).save(f'art/np_{k}.webp',quality=88,method=6)
G.crop((4,4,665,750)).save('art/og_crew.webp',quality=86,method=6);G.crop((680,4,1338,750)).save('art/og_all.webp',quality=86,method=6)
