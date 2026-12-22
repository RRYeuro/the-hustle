from PIL import Image,ImageDraw,ImageFilter
import numpy as np
K=3;S=Image.open('spot_night.jpg').convert('RGBA');S=S.resize((S.width*K,S.height*K),Image.LANCZOS);W,H=S.size;T=S.copy()
p=Image.open('shilla1.png');a=np.array(p).astype(int)
# leftover screen color in the gap by his arm: pink or green see-through pixels
r,g,b,al=[a[...,i] for i in range(4)];sat=a[...,:3].max(2)-a[...,:3].min(2);bad=(al<235)&(sat>25);a[...,3][bad]=np.where(al[bad]<150,0,al[bad]);a[...,:3][bad]=(a[...,:3][bad].mean(1,keepdims=True)*.6).astype(int)
p=Image.fromarray(a.astype('uint8'));k=.62*H/p.height;p=p.resize((int(p.width*k),int(p.height*k)),Image.LANCZOS);T.alpha_composite(p,((W-p.width)//2,int(H*.87)-p.height))
m=Image.new('L',(W,H),0);ImageDraw.Draw(m).polygon([(a*W,b*H) for a,b in((.145,.795),(.92,.795),(1,.89),(1,1),(0,1),(0,.89))],fill=255);T.paste(S,(0,0),m)
g=Image.open('predator.png').rotate(-43,expand=True,resample=Image.BICUBIC);g=g.crop(g.getbbox())
# laying flat: squashed from our angle, leaning back with the table, all of it between the back and front edge
w=int(W*.56);h=int(H*.074);g=g.resize((w,h),Image.LANCZOS);sk=.35;g=g.transform((w+int(h*sk),h),Image.AFFINE,(1,sk,-h*sk+0,0,1,0),Image.BICUBIC)
x,y=(W-g.width)//2,int(H*.806);sh=Image.new('RGBA',(W,H),(0,0,0,0));sh.paste((0,0,0,170),(x+4*K,y+4*K),g.getchannel('A').point(lambda v:int(v*.65)));T.alpha_composite(sh.filter(ImageFilter.GaussianBlur(3*K)));T.alpha_composite(g,(x,y))
T.convert('RGB').save('/home/claude/out/shilla spot.png')
