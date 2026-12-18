import sys,json
from PIL import Image
# usage: slice_grid.py sheet-N.png N   (N = sheet number from art-revamp.html; reads dev/sheets.json)
p,n=sys.argv[1],int(sys.argv[2]);S=json.load(open('/home/claude/the-hustle/dev/sheets.json'))[n-1]
im=Image.open(p).convert('RGB');W,H=im.size;r,c=S['r'],S['c'];pw,ph=W/c,H/r;m=.025
import os;os.makedirs('/tmp/slices',exist_ok=True)
for k,key in enumerate(S['keys']):
    x,y=k%c,k//c;box=(int(x*pw+pw*m),int(y*ph+ph*m),int((x+1)*pw-pw*m),int((y+1)*ph-ph*m))
    im.crop(box).resize((256,256)).save('/tmp/slices/'+key.replace(':','_')+'.jpg',quality=88)
print('cut',len(S['keys']))
