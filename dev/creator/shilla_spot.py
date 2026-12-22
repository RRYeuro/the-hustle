from PIL import Image,ImageDraw,ImageFilter
import numpy as np
K=3;S=Image.open('spot_night.jpg').convert('RGBA');S=S.resize((S.width*K,S.height*K),Image.LANCZOS);W,H=S.size;T=S.copy()
p=Image.open('shilla1.png');a=np.array(p).astype(int)
# leftover screen color in the gap by his arm: pink or green see-through pixels
r,g,b,al=[a[...,i] for i in range(4)];sat=a[...,:3].max(2)-a[...,:3].min(2);bad=(al<235)&(sat>25);a[...,3][bad]=np.where(al[bad]<150,0,al[bad]);a[...,:3][bad]=(a[...,:3][bad].mean(1,keepdims=True)*.6).astype(int)
p=Image.fromarray(a.astype('uint8'));k=.62*H/p.height;p=p.resize((int(p.width*k),int(p.height*k)),Image.LANCZOS);T.alpha_composite(p,((W-p.width)//2,int(H*.818)-p.height))
m=Image.new('L',(W,H),0);ImageDraw.Draw(m).polygon([(a*W,b*H) for a,b in((.145,.795),(.92,.795),(1,.89),(1,1),(0,1),(0,.89))],fill=255);T.paste(S,(0,0),m)
g=Image.open('predator.png').rotate(-43,expand=True,resample=Image.BICUBIC);g=g.crop(g.getbbox())
# on a display stand: wood base on the table, two posts, a hook in front that holds the gun
w=int(W*.6);h=int(w*g.height/g.width);g=g.resize((w,h),Image.LANCZOS);GA=np.array(g.getchannel('A'))>128
base_y=int(H*.868);gx=(W-w)//2+int(W*.015);gy=base_y-h-int(H*.012)
def low(fx):
    c=int(fx*w);return gy+int(np.where(GA[:,c-3:c+4].any(1))[0].max())
def layer():return Image.new('RGBA',(W,H),(0,0,0,0))
s=layer();d=ImageDraw.Draw(s);d.ellipse((gx-10*K,base_y-3*K,gx+w+10*K,base_y+19*K),fill=(0,0,0,150));T.alpha_composite(s.filter(ImageFilter.GaussianBlur(4*K)))
L=(18,15,20,255);X=[gx+int(f*w) for f in (.27,.86)];Yb=[low(f) for f in (.27,.86)]
q=layer();d=ImageDraw.Draw(q);o=int(1.4*K)
for x,y in zip(X,Yb):   # posts, behind the gun
    d.rounded_rectangle((x-4*K,y-9*K,x+4*K,base_y+4*K),2*K,fill=(62,60,68,255),outline=L,width=o);d.rectangle((x-2*K,y-6*K,x-1*K,base_y),fill=(120,118,128,255))
x0,x1=X[0]-16*K,X[1]+16*K
d.polygon([(x0+7*K,base_y-1*K),(x1-7*K,base_y-1*K),(x1,base_y+7*K),(x0,base_y+7*K)],fill=(104,62,38,255),outline=L,width=o)
d.rounded_rectangle((x0,base_y+6*K,x1,base_y+15*K),2*K,fill=(74,42,26,255),outline=L,width=o);d.rectangle((x0+3*K,base_y+9*K,x1-3*K,base_y+10*K),fill=(214,170,72,255))
for x in X:d.rounded_rectangle((x-4*K,base_y-6*K,x+4*K,base_y+4*K),2*K,fill=(62,60,68,255),outline=L,width=o)
T.alpha_composite(q);T.alpha_composite(g,(gx,gy))
q=layer();d=ImageDraw.Draw(q)
for x,y in zip(X,Yb):d.rounded_rectangle((x-5*K,y-7*K,x+5*K,y+4*K),2*K,fill=(78,76,86,255),outline=L,width=o);d.rectangle((x-3*K,y-5*K,x-2*K,y+1*K),fill=(150,148,158,255))
T.alpha_composite(q);T.convert('RGB').save('/home/claude/out/shilla spot.png')
