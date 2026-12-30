from PIL import Image,ImageDraw,ImageFilter
import numpy as np,cv2,sys
from scipy.interpolate import LinearNDInterpolator as LN
S=900;NF=21
C={
'tank':dict(w=177,mid=148,dy=232,L=dict(S=(322,345),E=(212,322),W=(214,177),pl=[(189,165),(160,245)],seam=[(302,296),(302,308),(318,330),(330,355),(333,378),(318,384),(303,404)]),R=dict(S=(578,345),E=(688,322),W=(685,177),pl=[(711,170),(728,240)],seam=[(595,296),(595,308),(576,342),(570,376),(590,381),(601,404)])),
'slick':dict(w=173,mid=146,dy=238,L=dict(S=(335,360),E=(232,308),W=(224,173),pl=[(187,170),(165,240)],seam=[(316,310),(318,324),(330,347),(344,390),(333,401),(319,404)]),R=dict(S=(567,360),E=(668,308),W=(677,173),pl=[(711,170),(728,245)],seam=[(585,310),(583,324),(570,353),(557,392),(567,401),(581,404)])),
'shade':dict(w=173,mid=145,dy=228,L=dict(S=(352,358),E=(248,308),W=(244,173),pl=[(216,165),(190,235)],seam=[(334,302),(336,316),(347,353),(361,398),(342,402)]),R=dict(S=(575,350),E=(668,308),W=(655,173),pl=[(702,165),(716,245)],seam=[(587,300),(585,314),(570,342),(559,387),(578,386),(598,402)])),
'val':dict(w=167,mid=137,dy=225,L=dict(S=(345,352),E=(252,292),W=(232,167),pl=[(186,165),(168,235)],seam=[(356,290),(354,330),(346,370),(337,404)]),R=dict(S=(555,352),E=(648,292),W=(668,167),pl=[(711,165),(728,240)],seam=[(546,290),(547,330),(554,370),(563,404)])),
'country':dict(w=164,mid=135,dy=230,L=dict(S=(325,335),E=(210,305),W=(218,164),pl=[(180,150),(168,200),(160,240)],seam=[(305,288),(307,300),(328,336),(339,376),(322,377),(308,391)]),R=dict(S=(575,335),E=(690,305),W=(680,164),pl=[(719,160),(722,200),(735,240)],seam=[(595,288),(593,300),(576,336),(564,376),(581,376),(595,391)])),
'lucky':dict(w=161,mid=133,dy=228,L=dict(S=(352,345),E=(274,290),W=(251,161),pl=[(206,160),(195,230)],poly=[(206,155),(300,155),(303,272),(319,284),(345,305),(367,325),(363,370),(356,409),(338,381),(326,372),(290,346),(250,305),(215,240)]),R=dict(S=(541,345),E=(618,290),W=(635,161),pl=[(702,160),(715,235)],poly=[(702,155),(596,155),(590,272),(576,282),(550,305),(529,328),(529,370),(538,409),(556,381),(569,372),(605,345),(645,305),(690,240)])),
}
NEW={'tank': ([(373, 296), (372, 316), (358, 370), (345, 392), (333, 386), (318, 384), (303, 404)], [(529, 296), (530, 316), (545, 376), (557, 390), (570, 385), (590, 381), (601, 404)]), 'slick': ([(377, 322), (375, 342), (361, 398), (344, 396), (333, 401), (319, 404)], [(523, 322), (525, 342), (542, 398), (557, 396), (567, 401), (581, 404)]), 'shade': ([(390, 310), (390, 338), (368, 398), (358, 402), (342, 402)], [(528, 306), (528, 335), (541, 392), (559, 392), (578, 386), (598, 402)]), 'val': ([(385, 290), (380, 340), (360, 396), (337, 404)], [(515, 290), (520, 340), (540, 396), (563, 404)]), 'country': ([(371, 290), (370, 312), (355, 372), (343, 386), (322, 377), (308, 391)], [(528, 290), (529, 312), (545, 372), (558, 386), (581, 376), (595, 391)])}
for k,(l,r) in NEW.items():C[k]['L']['seam']=l;C[k]['R']['seam']=r
C['val']['L']['seam']=[(370,290),(367,340),(352,392),(337,404)];C['val']['R']['seam']=[(531,290),(533,340),(548,392),(563,404)]
def pm(p):
  m=Image.new('L',(S*2,S*2));ImageDraw.Draw(m).polygon([(x*2,y*2) for x,y in p],fill=255);return np.array(m.resize((S,S),1)).astype('float32')/255
def ss(a,b,x):t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def seg(p,a,b):
  a=np.array(a,float);b=np.array(b,float);d=b-a;t=np.clip(((p-a)@d)/(d@d),0,1);return np.linalg.norm(p-(a+t[:,None]*d),axis=1)
def over(dst,src):
  a=src[...,3:4];dst[...,:3]=src[...,:3]*a+dst[...,:3]*(1-a);o=a+dst[...,3:4]*(1-a);dst[...,3:4]=o;return dst
# premultiplied helpers
def pover(d,s):return s+d*(1-s[...,3:4])
def lab(a):return cv2.cvtColor(a.astype('float32'),cv2.COLOR_RGB2LAB)
def skmask(L):return (L[...,1]>9)&(L[...,2]>14)&(L[...,0]>22)
def skin(im):
  R=np.array(Image.open('/home/claude/the-hustle/art/h355_me_val.webp').convert('RGBA')).astype('float32')/255;r=lab(R[...,:3]);m=skmask(r)&(R[...,3]>.9)
  L=lab(im[...,:3]);q=skmask(L)&(im[...,3]>.9);print('val',[np.percentile(r[m][:,c],[25,50,75]).round() for c in range(3)],[np.percentile(L[q][:,c],[25,50,75]).round() for c in range(3)])
  w=cv2.GaussianBlur((np.clip((L[...,1]-6)/6,0,1)*np.clip((L[...,2]-9)/8,0,1)*np.clip((L[...,0]-14)/14,0,1)).astype('float32'),(0,0),.8)
  N=L.copy()
  for c in range(3):
    N[...,c]=(L[...,c]-np.median(L[q][:,c]))*(1.0 if c==0 else .8)+np.median(r[m][:,c])
  o=im.copy();o[...,:3]=np.clip(im[...,:3]*(1-w[...,None])+cv2.cvtColor(np.clip(N,[0,-60,-60],[96,60,80]).astype('float32'),cv2.COLOR_LAB2RGB)*w[...,None],0,1);return o
def run(k):
  c=C[k];im=np.array(Image.open(k+'_cut.png')).astype('float32')/255;
  if k=='val':im=skin(im)
  P=im.copy();P[...,:3]*=P[...,3:4]
  arms=[];plates=np.zeros((S,S),'float32')
  hands=np.zeros((S,S),'float32')
  for sd in 'LR':
    a=c[sd];q=a['pl'];ox=0 if sd=='L' else S
    pp=[(ox,0),(q[0][0],0)]+q+[(ox,q[-1][1]+10)];plm=pm(pp);plates=np.maximum(plates,plm)
    if 'poly' in a:poly=a['poly'];big=poly
    else:
      e=a['seam'];far=60 if sd=='L' else S-60
      poly=[(e[0][0],c['w']-7)]+e+[(far,e[-1][1]+4),(far,q[-1][1])]+q[::-1]+[(q[0][0],c['w']-7)]
    am=pm(poly)*(1-plm);ex={'shade':(364,140,522,305),'val':(495,140,534,302)}.get(k)
    if ex:am*=1-pm([(ex[0],ex[1]),(ex[2],ex[1]),(ex[2],ex[3]),(ex[0],ex[3])])
    arms.append((sd,am))
    x0,x1=(q[0][0]-3,320) if sd=='L' else (580,q[0][0]+3)
    hands=np.maximum(hands,pm([(x0,0),(x1,0),(x1,c['w']),(x0,c['w'])]))
  bar=np.maximum(np.maximum(plates,hands),pm([(300,0),(600,0),(600,c['mid']),(300,c['mid'])]))
  body=P.copy();er=lambda m:cv2.erode(m,np.ones((7,7)));rm=np.maximum(bar,np.maximum(er(arms[0][1]),er(arms[1][1])));body*=(1-rm)[...,None]
  if k=='val':
    for q in(0,1):
      B=body[:,::-1] if q else body
      X=np.arange(S);line=np.interp(X,[318,330,350,370,392],[352,332,317,309,303])
      yy0=np.arange(S)[:,None];lim=(X<(366 if q else 392))&(X>300)
      B[(yy0<line[None])&lim[None]&(yy0>287)]=0
      sh=pm([(392,303),(370,309),(350,317),(330,332),(318,352),(326,392),(345,404),(392,404)]);ins=cv2.erode(sh,np.ones((7,7)))
      col=np.dstack([ins*.135,ins*.135,ins*.14,sh]);B[:]=col*(1-B[...,3:4])+B
  if k=='lucky':body[:292,:320]=0;body[:292,574:]=0
  _n,_l,_s,_=cv2.connectedComponentsWithStats((body[...,3]>.04).astype('uint8'));body*=np.isin(_l,[q for q in range(1,_n) if _s[q,4]>900])[...,None]
  barL=P*bar[...,None]
  yy,xx=np.mgrid[0:S,0:S]
  fr=[]
  for f in range(NF):
    y=1-f/(NF-1) # f0 = down? invert below
    dn=y;out=body.copy();DY=c['dy']*dn
    for sd,am in arms:
      a=c[sd];SH=np.array(a['S'],float);E=np.array(a['E'],float);W=np.array(a['W'],float)
      E2=E+np.array([(-6 if sd=='L' else 6)*np.sin(dn*3.14),(c['dy']-58)*dn]);W2=W+np.array([0,DY])
      grow=cv2.dilate(am,np.ones((9,9)))*(P[...,3]>.02)
      ys,xs=np.where(grow>.01);st=2;kq=((xs%st==0)&(ys%st==0));p=np.stack([xs[kq],ys[kq]],1).astype(float)
      def aff(a0,b0,a1,b1):
        u=b0-a0;v=b1-a1;lu=np.hypot(*u);lv=np.hypot(*v);e0=u/lu;n0=np.array([-e0[1],e0[0]]);e1=v/lv;n1=np.array([-e1[1],e1[0]]);r=lv/lu
        return lambda q:a1+((q-a0)@e0)[:,None]*r*e1+((q-a0)@n0)[:,None]*n1
      U=aff(SH,E,SH,E2);F=aff(E,W,E2,W2);d1=seg(p,SH,E);d2=seg(p,E,W);wf=ss(-22,22,d1-d2)
      t2=((p-W)@((E-W)/np.hypot(*(E-W))));wh=ss(26,0,t2) if False else 1-ss(0,30,t2)
      Fp=F(p)*(1-wh)[:,None]+(p+np.array([0,DY]))*wh[:,None]
      T=U(p)*(1-wf)[:,None]+Fp*wf[:,None];ax=(E-SH)/np.hypot(*(E-SH));b={'lucky':22,'val':28}.get(k,44);wb=(1-ss(-b,b,(p-SH)@ax))[:,None];T=T*(1-wb)+p*wb
      for part in(0,1):
        sel=(wf<.62) if part==0 else (wf>.38)
        if sel.sum()<10:continue
        it=LN(T[sel],p[sel]);bx=T[sel];x0,y0=np.floor(bx.min(0)).astype(int);x1,y1=np.ceil(bx.max(0)).astype(int)+1;x0=max(0,x0);y0=max(0,y0);x1=min(S,x1);y1=min(S,y1)
        g=np.stack(np.meshgrid(np.arange(x0,x1),np.arange(y0,y1)),-1).reshape(-1,2);m=it(g);ok=~np.isnan(m[:,0])
        mx=np.full(len(g),-10,'float32');my=mx.copy();mx[ok]=m[ok,0];my[ok]=m[ok,1];sh=(y1-y0,x1-x0)
        # only this part's pixels
        wm=np.zeros((S,S),'float32');pi=p[sel].astype(int);wm[pi[:,1],pi[:,0]]=1;wm=cv2.dilate(wm,np.ones((3,3)))
        ap=am
        src=P*(np.minimum(ap,1)*wm)[...,None]
        mx=mx.reshape(sh);my=my.reshape(sh)
        for _ in range(4):
          a5=cv2.medianBlur(mx,5);b5=cv2.medianBlur(my,5);bad=((np.abs(a5-mx)+np.abs(b5-my))>5)&(a5>0)&(mx>0);mx=np.where(bad,a5,mx);my=np.where(bad,b5,my)
        w=cv2.remap(src,mx,my,cv2.INTER_LINEAR,borderValue=0)
        o=out[y0:y1,x0:x1];out[y0:y1,x0:x1]=pover(o,w)
    M=np.float32([[1,0,0],[0,1,DY]]);out=pover(out,cv2.warpAffine(barL,M,(S,S)))
    fr.append(out)
  return fr
def im8(o):
  a=np.clip(o[...,3:4],0,1);c=np.where(a>0,o[...,:3]/np.maximum(a,1e-4),0);return Image.fromarray((np.dstack([np.clip(c,0,1),a])*255).round().astype('uint8'),'RGBA')
if __name__=='__main__':
  import pickle
  ks=sys.argv[1:] or list(C);o=Image.new('RGB',(3*640,2*620),'#caa77a')
  for j,k in enumerate(ks):
    fr=[im8(f) for f in run(k)];[f.save(f'{k}_f{i}.png') for i,f in enumerate(fr)]
    t=fr[0].crop((100,130,800,810)).resize((640,622),1);o.paste(t,(j%3*640,j//3*620),t)
  o.save('RIG.png')
