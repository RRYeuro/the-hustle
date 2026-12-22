# makes a background without the main character for each story moment: cut him out, fill the hole
import json,cv2,numpy as np
from PIL import Image
K={r[0]:dict(zip(['base','tank','slick','shade','val','lucky','country'],r[1:])) for r in json.load(open('/tmp/claude-0/v7.json'))}
# scene: version to use, box around the person (x0,y0,x1,y1 in fractions)
B={'stop':('h250_stop','lucky',(.36,.1,1,1)),'callin':('h250_callin','lucky',(.16,.08,.54,1)),'lawsave':('h250_lawsave','lucky',(.5,.2,.8,1)),'harvest':('h250_harvest','lucky',(.16,.1,.68,.86)),'plantraid':('h250_plantraid','lucky',(.12,.08,.6,1)),'cook':('h250_cook','tank',(.14,.06,.58,1)),'cookbad':('h250_cookbad','lucky',(.46,.16,.82,1)),'retake':('h250_retake','lucky',(.38,.22,.66,1)),'retakewin':('h250_retakewin','lucky',(.34,.14,.66,1)),'caught':('h251_caught','lucky',(.26,.14,.7,1)),'visit':('h251_visit','lucky',(.06,.18,.56,1)),'bond':('h251_bond','lucky',(.1,.12,.56,1)),'out':('h251_out','lucky',(.64,.24,.98,1)),'cole':('h252_cole','lucky',(0,.16,.5,1)),'top':('sb_top','lucky',(.16,.04,.86,1))}
S=Image.new('RGB',(5*404,3*2*300),'#111')
for i,(n,(k,c,b)) in enumerate(B.items()):
    im=cv2.imread(K[k][c]);h,w=im.shape[:2];r=(int(b[0]*w),int(b[1]*h),int((b[2]-b[0])*w)-1,int((b[3]-b[1])*h)-1);m=np.zeros((h,w),np.uint8)
    cv2.grabCut(im,m,r,np.zeros((1,65)),np.zeros((1,65)),7,cv2.GC_INIT_WITH_RECT);f=((m==1)|(m==3)).astype(np.uint8);f=cv2.morphologyEx(f,cv2.MORPH_CLOSE,np.ones((9,9)));f=cv2.dilate(f,np.ones((13,13)))
    q=.35;sm=cv2.resize(im,None,fx=q,fy=q,interpolation=cv2.INTER_AREA);fm=(cv2.resize(f*255,(sm.shape[1],sm.shape[0]))>20).astype(np.uint8);fill=cv2.resize(cv2.inpaint(sm,fm,5,cv2.INPAINT_TELEA),(w,h),interpolation=cv2.INTER_CUBIC);a=cv2.GaussianBlur(f.astype(np.float32),(0,0),3)[...,None];o=(im*(1-a)+fill*a);o=cv2.GaussianBlur(o.astype(np.uint8),(0,0),1.3)
    Image.fromarray(o[...,::-1]).save(f'/tmp/claude-0/pl/{n}.jpg',quality=82)
    for j,z in enumerate((im,o)):
        t=Image.fromarray(z[...,::-1]);t.thumbnail((400,296));S.paste(t,((i%5)*404,(i//5)*600+j*300))
S.save('/tmp/claude-0/pl.png')
