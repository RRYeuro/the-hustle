import bpy,numpy as np,json,math,sys
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from body import *
import body as Bd
V,T,F,FT,G=load();F=np.array(F);FT=np.array(FT)
V=shape(V,mus=.78,wt=.42,h=.12,det=TANK)
sk=json.load(open(D+'rigs/default.mhskel'));WW=json.load(open(D+'rigs/default_weights.mhw'))['weights']
J=lambda n:V[sk['joints'][n]].mean(0)
names=list(sk['bones']);idx={n:i for i,n in enumerate(names)}
H={n:J(sk['bones'][n]['head']) for n in names};TL={n:J(sk['bones'][n]['tail']) for n in names};par={n:sk['bones'][n]['parent'] for n in names}
W=np.zeros((len(V),len(names)))
for n,l in WW.items():
    if n in idx:
        for i,w in l:W[i,idx[n]]+=w
s=W.sum(1);W[s<1e-6,idx['root']]=1;W/=W.sum(1,keepdims=True)
def rot(a,t):
    a=a/np.linalg.norm(a);c,s=math.cos(t),math.sin(t);x,y,z=a;C=1-c
    return np.array([[c+x*x*C,x*y*C-z*s,x*z*C+y*s],[y*x*C+z*s,c+y*y*C,y*z*C-x*s],[z*x*C-y*s,z*y*C+x*s,c+z*z*C]])
def fromto(a,b):
    a=a/np.linalg.norm(a);b=b/np.linalg.norm(b);v=np.cross(a,b);n=np.linalg.norm(v)
    return np.eye(3) if n<1e-8 else rot(v,math.atan2(n,a@b))
order=[]
def walk(n):
    order.append(n);[walk(c) for c in names if par[c]==n]
[walk(n) for n in names if par[n] is None]
extra={}
def repose():
    M={}
    for n in order:
        P=M[par[n]] if par[n] else np.eye(4);h=P[:3,:3]@H[n]+P[:3,3];R=P[:3,:3]
        if n in extra:R=extra[n](R,n)@R
        m=np.eye(4);m[:3,:3]=R;m[:3,3]=h-R@H[n];M[n]=m
    A=np.stack([M[n] for n in names]);Vh=np.c_[V,np.ones(len(V))]
    out=np.einsum('vb,bij,vj->vi',W,A[:,:3,:],Vh)
    for n in names:H[n],TL[n]=(M[n]@np.r_[H[n],1])[:3],(M[n]@np.r_[TL[n],1])[:3]
    return out
for S,sx in(('L',1),('R',-1)):
    el=H['lowerarm01.'+S];wr=H['wrist.'+S]
    ua=el-H['upperarm01.'+S]
    extra['upperarm01.'+S]=lambda R,n,ua=ua,sx=sx:fromto(R@ua,np.array([sx*.235,-.96,-.03]))
    fa=wr-el;extra['lowerarm01.'+S]=lambda R,n,fa=fa,sx=sx:fromto(R@fa,np.array([sx*.10,-.97,.17]))
    for f in range(1,6):
        for k in(1,2,3):
            n=f'finger{f}-{k}.{S}'
            a={1:.16,2:.36,3:.42,4:.48,5:.54}[f]*(1.15 if k==2 else .9)
            def g(R,n,a=a,f=f,S=S):
                kn=R@(H[f'finger5-1.{S}']-H[f'finger2-1.{S}']);ax=kn if S=='L' else -kn
                return rot(ax,a if S=='L' else a)
            extra[n]=g
V0=V.copy();V=repose()
# scale metres, feet on the floor
bf=F[G=='body'];bu=np.unique(bf);y0=V[bu][:,1].min()
V=(V-[0,y0,0])/10
for d in(H,TL):
    for n in d:d[n]=(d[n]-[0,y0,0])/10
print('height',V[bu][:,1].max(),'crotch',H['upperleg01.L'],'wrist',H['wrist.L'],'neck',H['neck01'],'head',H['head'])
np.savez('rest.npz',V=V,W=W)
json.dump({'H':{n:H[n].tolist() for n in names},'T':{n:TL[n].tolist() for n in names},'names':names,'par':par},open('sk.json','w'))
