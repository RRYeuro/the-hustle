from PIL import Image,ImageDraw
import numpy as np,cv2
KS=['tank','slick','shade','val','country','lucky'];S=900;q=900/650;A='/home/claude/the-hustle/art/'
G=[(440,200),(650,200),(650,400),(445,400)]
P={'tank':([(95,305),(175,318),(250,345),(345,336),(422,312)]+G+[(440,388),(400,412),(330,440),(240,468),(150,469),(95,452),(75,380)],372),
'slick':([(152,376),(200,366),(250,364),(330,338),(425,310)]+G+[(435,370),(360,398),(290,436),(220,455),(143,440)],340),
'shade':([(95,318),(175,322),(250,350),(350,338),(420,314)]+G+[(435,388),(400,414),(330,442),(240,469),(150,466),(95,452),(70,390)],348),
'val':([(168,303),(255,350),(335,337),(430,300)]+G+[(445,382),(400,390),(330,430),(250,464),(144,472)],362),
'country':([(95,305),(175,320),(250,348),(345,333),(420,308)]+G+[(430,388),(395,408),(330,436),(240,468),(150,465),(95,450),(70,380)],350),
'lucky':([(95,336),(165,348),(230,370),(330,348),(405,326)]+G+[(430,422),(330,447),(240,457),(150,457),(100,447),(88,400)],352)}
def pm(p):
  m=Image.new('L',(S*2,S*2));ImageDraw.Draw(m).polygon([(x*2*q,y*2*q) for x,y in p],fill=255);return np.array(m.resize((S,S),1))/255.
o=Image.new('RGB',(1800,1200),'#a07050')
for i,k in enumerate(KS):
  a=np.array(Image.open(f'gu_{k}_p.png')).astype('float32');p,xr=P[k];m=pm(p);al=a[...,3]/255
  arm=a.copy();arm[...,3]*=m
  yy,xx=np.mgrid[0:S,0:S];ins=(m>.02)&(xx<xr*q);b=a.copy();b[...,3]*=(1-m)
  h=cv2.dilate(ins.astype('uint8'),np.ones((9,9)));src=a[...,:3].astype('uint8');sm=cv2.resize(src,(300,300),interpolation=cv2.INTER_AREA);hm=(cv2.resize(h,(300,300))>0).astype('uint8')
  # do not pull colour from the face or outside
  out=cv2.resize((al<.5).astype('uint8'),(300,300));f=cv2.inpaint(sm,((hm>0)|(out>0)).astype('uint8'),4,cv2.INPAINT_TELEA);f=cv2.resize(f,(S,S),interpolation=cv2.INTER_CUBIC)
  w=ins&(b[...,3]<250);b[...,:3][ins]=f[ins]*(m[ins][:,None])+a[...,:3][ins]*(1-m[ins][:,None]);b[...,3][ins]=np.maximum(b[...,3][ins],al[ins]*255)
  bi=Image.fromarray(b.clip(0,255).astype('uint8'),'RGBA');ai=Image.fromarray(arm.clip(0,255).astype('uint8'),'RGBA')
  bi.resize((720,720),1).save(A+f'h361_{k}_b.webp',quality=84,method=5);ai.resize((720,720),1).save(A+f'h361_{k}_a.webp',quality=84,method=5)
  Image.open(f'gd_{k}_p.png').resize((720,720),1).save(A+f'h361_{k}_d.webp',quality=82,method=5)
  d=np.array(Image.open(f'gd_{k}_p.png').getchannel('A'))>128;g=al>.5
  def hd(M):
    t=np.where(M.any(1))[0][0];r=M[t:t+90];xs=np.where(r.any(0))[0];return t,(xs[0]+xs[-1])/2,xs[-1]-xs[0]
  print(k,'gu',hd(g),'gd',hd(d))
  c=ai.rotate(-9,center=(115*q,385*q),resample=3);t=Image.alpha_composite(bi,c).resize((600,600),1);o.paste(t,(i%3*600,i//3*600),t)
o.save('GUN.png')
for i,k in enumerate(KS):Image.open(f'ck_{k}_p.png').resize((640,640),1).save(A+f'h361_c{i}.webp',quality=84,method=5)
