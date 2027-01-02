from PIL import Image,ImageFilter
import numpy as np
U='/mnt/user-data/uploads/'
F={'71129dcc':('fu',2,3,'bed1 bed2 rug tv1 tv2 mic'),'9c4c53df':('tr',3,3,'hall front kit bag stash count grow porch up'),'95448519':('ch',3,3,'tr_liv tr_kit tr_bed low_liv low_kit low_bed bath couch hallway'),'17636649':('ni',3,3,'apt_liv apt_kit apt_bed con_liv con_kit con_bed loft_liv bath garage'),'782e4a81':('ri',3,3,'pen_liv pen_bed pen_deck man_hall man_liv man_bed closet vault pool'),'5e4b1587':('sh',3,3,'barber pawn black studio booth carlot pharm jewel laundry'),'790782e0':('ci',3,3,'school class hosp hroom lawyer airport club cluboff taq')}
def runs(w):# gutters: mostly white lines
  o=[];s=None
  for i,v in enumerate(w):
    if v and s is None:s=i
    if not v and s is not None:o.append((s,i));s=None
  if s is not None:o.append((s,len(w)))
  return o
for k,(p,R,C,n) in F.items():
  im=Image.open(U+k+'-image.png').convert('RGB');a=np.asarray(im).astype(int);wh=(a.min(2)>232)
  cols=runs(wh.mean(0)>.93);rows=runs(wh.mean(1)>.93)
  def cells(g,L,N):
    e=[(g[i][1],g[i+1][0]) for i in range(len(g)-1) if g[i+1][0]-g[i][1]>L*.2];return e
  X=cells(cols,a.shape[1],C);Y=cells(rows,a.shape[0],R);print(p,im.size,X,Y)
  for j,nm in enumerate(n.split()):
    x0,x1=X[j%C];y0,y1=Y[j//C];m=max(4,round((x1-x0)*.014));c=im.crop((x0+m,y0+m,x1-m,y1-m));c.save(f'/tmp/up/o2/{p}_{nm}.png')
