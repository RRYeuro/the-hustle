import sys,os,glob,numpy as np
from PIL import Image,ImageFilter,ImageDraw
from scipy import ndimage as nd
O='/home/claude/the-hustle/art/h386_'
# window glass in percent of the picture
WIN={'ch_tr_liv':[(53,32,71.5,53.5)],'ch_tr_kit':[(54,31,70,49)],'ch_tr_bed':[(55,32.5,72,53)],'ch_low_liv':[(53.5,30,78,57.5)],'ch_low_kit':[(66.5,25,85.5,47)],'ch_low_bed':[(54.5,37,74,59)],'ch_couch':[(49,26,69.5,53.5)],
'ni_apt_liv':[(40,32,77,65)],'ni_apt_bed':[(46.5,29,73,58)],'ni_con_liv':[(38,26,80.5,65)],'ni_con_bed':[(46.5,29,73,57)],'ni_loft_liv':[(38,24,54,57),(64,23,81.5,57)],
'ri_pen_liv':[(22,28.5,78,66),(79,18,92,73)],'ri_pen_bed':[(31,28,70,66)],'ri_man_hall':[(44,31,56,42)],'ri_man_liv':[(21,23,36,66),(64,23,79,66),(87,12,99,70)],'ri_man_bed':[(40,33,60,71)],'ri_pen_deck':[(0,0,100,65)],'ri_pool':[(0,0,100,62)]}
def day(im,W,outdoor):
  a=np.asarray(im).astype(float);h,w,_=a.shape;Y,X=np.mgrid[0:h,0:w];x=X/w*100;y=Y/h*100;R,G,B=a[...,0],a[...,1],a[...,2];l=a.mean(2)
  o=255*((a/255)**(.62 if outdoor else .86))
  if outdoor:g=o.mean(2,keepdims=True);o=g+(o-g)*1.1;o*=np.array([1.04,1.02,.95])
  for x0,y0,x1,y1 in W:
    bx=(x>=x0)&(x<=x1)&(y>=y0)&(y<=y1);blue=(bx&(B>G*1.28)&(l<110)&~((x>58)&(y>np.where(x<85,38-(x-60)*.53,25+(x-85)*.45)))) if outdoor else bx&(B>R+6)&(B>=G-1)&(l<128)
    cty=bx&~blue&(l<118)&(np.abs(R-B)<60)&(l>24)
    if not outdoor:blue|=cty&nd.binary_dilation(blue,iterations=int(w*.006))
    m=nd.gaussian_filter(nd.median_filter(blue.astype(float),5),1.0)[...,None]
    t=((y-y0)/(y1-y0)).clip(0,1)[...,None];sky=np.array([104,180,228])*(1-t)+np.array([212,232,238])*t
    q=l[blue] if blue.any() else np.array([40.]);med=np.percentile(q,55);dark=((med-l)/max(10,med)).clip(0,1)[...,None]
    lit=((l-med*1.5)/60).clip(0,1)[...,None]
    c=sky*(1-dark*.75)+np.array([120,140,152])*dark*.35+lit*25
    o=o*(1-m)+c*m
  return Image.fromarray(o.clip(0,255).astype('uint8'))
def city(W,H,seed,far=.5,base=.66):
  '''a daytime skyline, flat and inked like the rest'''
  import random;r=random.Random(seed);z=2;i=Image.new('RGB',(W*z,H*z));p=np.zeros((H*z,W*z,3));t=np.linspace(0,1,H*z)[:,None,None];p[:]=np.array([110,184,230])*(1-t)+np.array([216,234,238])*t
  i=Image.fromarray(p.astype('uint8'));D=ImageDraw.Draw(i);U=H*z
  for cx,cy in((.2,.16),(.72,.1),(.5,.3)):
    for dx,dy,q in((-.07,.01,.035),(0,0,.05),(.07,.012,.036)):D.ellipse([(cx+dx-q)*W*z,(cy*H+(dy-q*.5)*W)*z,(cx+dx+q)*W*z,(cy*H+(dy+q*.5)*W)*z],fill=(238,246,249))
  for lay,(top,bot,cols,ink) in enumerate(((far-.1,far+.12,[(158,186,202),(168,192,204)],(128,156,174)),(far+.02,base+.1,[(150,158,166),(172,160,148),(140,152,168),(186,176,160)],(74,82,96)))):
    x=-10
    while x<W*z:
      w=int(r.uniform(.05,.11)*max(W,H)*z*.8);y=int(r.uniform(top,bot)*U);c=r.choice(cols);D.rectangle([x,y,x+w,U],fill=c,outline=ink,width=max(1,U//260))
      if lay:
        g=max(5,w//6)
        for yy in range(y+g,U,g*2):
          for xx in range(x+g,x+w-g//2,int(g*1.6)):D.rectangle([xx,yy,xx+g*.7,yy+g],fill=(108,134,156) if r.random()<.8 else (214,228,234))
      x+=w+r.choice((0,0,int(.02*W*z)))
  return np.asarray(i.resize((W,H),1)).astype(float)
CITY={'ch_low_liv':[(54,30.6,78.2,57,[(43,44.8)],.1)],'ch_couch':[(50,26.8,69,53,[(38.4,40.6)],.3)],'ni_apt_bed':[(47.2,29.8,73.6,57.6,[(49.2,51.2)],.5)],'ni_con_liv':[(39,26.6,79.8,65.3,[(33.2,35.4)],.55)],'ni_con_bed':[(47.2,29.4,73.6,57.2,[(48.9,50.8)],.5)],
'ni_loft_liv':[(38.3,24.6,53.6,56.6,[(30.2,31.2),(36.8,38),(43.2,44.2),(49.6,50.6)],.5),(65,23.8,81,56.8,[(30.2,31.2),(36.8,38),(43.2,44.2),(49.8,50.8)],.5)],'ri_pen_liv':[(23.3,29,76.8,66,[],.68)],'ri_pen_bed':[(31.3,29.2,70.2,65.6,[],.68)]}
def citywin(n,im,night):
  a=np.asarray(im).astype(float);N=np.asarray(night).astype(float);h,w,_=a.shape
  for j,(x0,y0,x1,y1,hs,fr) in enumerate(CITY[n]):
    X0,Y0,X1,Y1=int(x0*w/100),int(y0*h/100),int(x1*w/100),int(y1*h/100);c=city(X1-X0,Y1-Y0,len(n)*7+j,fr,min(.9,fr+.12));s=N[Y0:Y1,X0:X1];m=np.ones(s.shape[:2])
    # the bars that go up and down: columns that are not blue in the sky part
    e=max(3,int((Y1-Y0)*.16));o=int((Y1-Y0)*.03);q=s[o:o+e];bl=np.median(q[...,2]-q[...,0],0);br=bl<12
    br=nd.binary_dilation(nd.binary_opening(br,iterations=1),iterations=1);m[:,br]=0
    for a0,a1 in hs:m[int(a0*h/100)-Y0:int(a1*h/100)-Y0]=0
    m=nd.gaussian_filter(m,.8)[...,None];k=255*(s/255)**.9
    # glass shine stays
    p1,p2=.6,.6
    a[Y0:Y1,X0:X1]=k*(1-m)+(c*.97)*m
  if n=='ri_pen_liv':
    Y,X=np.mgrid[0:h,0:w];x=X/w*100;y=Y/h*100;P=Image.new('L',(w,h),0);D=ImageDraw.Draw(P)
    for q in ([(80.2,27.5),(83.3,25),(83.3,69),(80.2,67.5)],[(85.2,23.6),(89.4,20.2),(89.4,73),(85.2,70)]):D.polygon([(u*w/100,v*h/100) for u,v in q],fill=255)
    m=np.asarray(P.filter(ImageFilter.GaussianBlur(.8))).astype(float)[...,None]/255;cc=np.zeros_like(a);z=city(w,int(h*.46),31,.68,.8);Yo=int(h*.2);cc[Yo:Yo+z.shape[0]]=z;cc[Yo+z.shape[0]:]=z[-1:].mean(1,keepdims=True)
    b=255*(N/255)**.9;wm=((x>78.6)&(x<91)&(y>15)&(y<76))[...,None];a=np.where(wm,b,a);a=a*(1-m)+cc*m
  return Image.fromarray(a.clip(0,255).astype('uint8'))
def deck(im):
  n=np.asarray(im).astype(float);h,w,_=n.shape;g=n.mean(2,keepdims=True);o=255*(n/255)**.55;gg=o.mean(2,keepdims=True);o=(gg+(o-gg)*1.0)*np.array([1.05,1.02,.94]);Y,X=np.mgrid[0:h,0:w];x=X/w*100;y=Y/h*100
  c=city(w,int(h*.66),9,.66,.84);sk=np.zeros_like(o);sk[:c.shape[0]]=c
  P=Image.new('L',(w,h),0);D=ImageDraw.Draw(P);D.polygon([(u*w/100,v*h/100) for u,v in [(0,0),(100,0),(100,3),(85.5,14),(85.5,22),(80,25.5),(80,33),(94,34),(93.5,56.5),(81,57.5),(80.5,65),(36.5,65),(35,62.3),(14.5,60.5),(15,55),(11,52.4),(7,53.4),(0,53)]],fill=255)
  m=np.asarray(P.filter(ImageFilter.GaussianBlur(.8))).astype(float)[...,None]/255;o=o*(1-m)+sk*m
  i=Image.fromarray(o.clip(0,255).astype('uint8')).resize((w*2,h*2),1);D=ImageDraw.Draw(i,'RGBA');D.rectangle([.15*w*2,.555*h*2,.81*w*2,.65*h*2],fill=(205,228,236,110))
  G=(74,80,88,255);D.rectangle([.145*w*2,.546*h*2,.81*w*2,.558*h*2],fill=G)
  for u in(15,26.5,41.5,57,72,80.3):D.rectangle([(u-.35)*w/50,.55*h*2,(u+.35)*w/50,(.655 if u>30 else .606)*h*2],fill=G)
  # the tub and bush sit in front of the rail
  q=np.asarray(i.resize((w,h),1)).astype(float);return Image.fromarray(q.clip(0,255).astype('uint8'))
def load(n):
  p=f'/tmp/up/outs/{n}.png';return Image.open(p if os.path.exists(p) else f'/tmp/up/o2/{n}.png').convert('RGB')
def mkday(n,im):
  if n=='ri_pen_deck':return deck(im)
  d=day(im,WIN[n],n=='ri_pool')
  return citywin(n,d,im) if n in CITY else d
def go(n):
  im=load(n)
  if im.width<800:im=im.resize((im.width*3,im.height*3),1)
  k=n.split('_',1)[1];im.filter(ImageFilter.UnsharpMask(1.4,35,2)).save(O+k+'.webp',quality=82,method=6)
  if n in WIN:mkday(n,im).save(O+k+'_d.webp',quality=82,method=6)
if __name__=='__main__':
  for n in sys.argv[1:]:go(n)
