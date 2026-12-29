import numpy as np,json,re,glob,os
D='/home/claude/t3d/mh/makehuman/data/'
def load():
    V=[];T=[];F=[];FT=[];G=[];g=''
    for l in open(D+'3dobjs/base.obj'):
        p=l.split()
        if not p:continue
        if p[0]=='v':V.append([float(x) for x in p[1:4]])
        elif p[0]=='vt':T.append([float(x) for x in p[1:3]])
        elif p[0]=='g':g=p[1]
        elif p[0]=='f':
            a=[q.split('/') for q in p[1:]];F.append([int(q[0])-1 for q in a]);FT.append([int(q[1])-1 for q in a]);G.append(g)
    return np.array(V),np.array(T),F,FT,np.array(G)
def tgt(p):
    ix=[];d=[]
    for l in open(D+'targets/'+p+'.target'):
        if l[0]=='#' or not l.strip():continue
        q=l.split();ix.append(int(q[0]));d.append([float(x) for x in q[1:4]])
    return np.array(ix,int),np.array(d).reshape(-1,3)
def ap(V,p,w):
    if w==0:return
    i,d=tgt(p);V[i]+=d*w
def shape(V,mus=.7,wt=.35,h=.4,eth=(1,0,0),sex='male',det={}):
    V=V.copy()
    for e,w in zip(('african','asian','caucasian'),eth):ap(V,f'macrodetails/{e}-{sex}-young',w)
    ms=[('averagemuscle',1-mus),('maxmuscle',mus)] if mus>=0 else [('averagemuscle',1+mus),('minmuscle',-mus)]
    ws=[('averageweight',1-wt),('maxweight',wt)] if wt>=0 else [('averageweight',1+wt),('minweight',-wt)]
    for m,a in ms:
        for w,b in ws:
            ap(V,f'macrodetails/universal-{sex}-young-{m}-{w}',a*b)
            ap(V,f"macrodetails/height/{sex}-young-{m}-{w}-{'max' if h>=0 else 'min'}height",a*b*abs(h))
            p=f'macrodetails/proportions/{sex}-young-{m}-{w}-idealproportions'
            if os.path.exists(D+'targets/'+p+'.target'):ap(V,p,a*b*.6)
    for k,w in det.items():
        if k.startswith('*'):
            for s in'lr':ap(V,k[1:].replace('@',s),w)
        else:ap(V,k,w)
    return V
def norms(V,F):
    N=np.zeros_like(V)
    F=np.asarray(F);a=V[F[:,2]]-V[F[:,0]];b=V[F[:,3]]-V[F[:,1]];n=np.cross(a,b)
    for k in range(4):np.add.at(N,F[:,k],n)
    return N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9)
TANK={'head/head-square':.45,'head/head-fat-incr':.12,'chin/chin-width-incr':.35,'chin/chin-bones-incr':.3,'chin/chin-prominent-incr':.25,'nose/nose-scale-horiz-incr':.12,'mouth/mouth-scale-horiz-incr':.15,'mouth/mouth-angles-up':.7,'mouth/mouth-lowerlip-middle-up':.3,'*cheek/@-cheek-bones-incr':.3,'neck/neck-scale-horiz-incr':.35,'torso/torso-vshape-incr':.35,'*eyes/@-eye-height2-decr':.75,'*eyes/@-eye-height1-decr':.4,'*eyes/@-eye-height3-decr':.5,'*eyes/@-eye-eyefold-down':.35,'*ears/@-ear-scale-decr':.25,'forehead/forehead-nubian-decr':.2}
if __name__=='__main__':
    V,T,F,FT,G=load();V=shape(V,det=TANK);b=G=='body'
    print(len(F),b.sum(),{len(f) for f in F},'height',V[np.unique(np.array(F)[b])][:,1].max()-V[np.unique(np.array(F)[b])][:,1].min())
    for g in('helper-tights','helper-skirt','helper-hair'):
        q=V[np.unique(np.array(F)[G==g])];print(g,(G==g).sum(),q.min(0),q.max(0))
    np.savez('tank0.npz',V=V,T=T,F=np.array(F),FT=np.array(FT),G=G)
