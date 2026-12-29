# real motion capture (CMU, free to use) moved onto Tank -> anim.json
import numpy as np,json,re,sys
from scipy.spatial.transform import Rotation as R,Slerp
hd=json.load(open('tank.json'));BN=[b['n'] for b in hd['bones']];PA=[b['p'] for b in hd['bones']];H=np.array([b['h'] for b in hd['bones']]);bi={n:i for i,n in enumerate(BN)}
def bvh(f):
    L=open(f).read().split('\n');J=[];st=[];i=0
    while 'MOTION' not in L[i]:
        q=L[i].split()
        if q and q[0] in('ROOT','JOINT'):J.append(dict(n=q[1],p=st[-1] if st else -1,o=None));st.append(len(J)-1)
        elif q and q[0]=='End':st.append(-2)
        elif q and q[0]=='OFFSET' and st[-1]!=-2:J[st[-1]]['o']=np.array(list(map(float,q[1:4])))
        elif q and q[0]=='}':st.pop()
        i+=1
    X=np.array([list(map(float,l.split())) for l in L[i+3:] if l.strip()])[1:]  # frame 0 is the T pose
    ix={j['n']:k for k,j in enumerate(J)};n=len(X);G=[None]*len(J);P=[None]*len(J)
    for k,j in enumerate(J):
        c=3+3*k;r=R.from_euler('ZYX',X[:,c:c+3],degrees=True)
        if k==0:G[0]=r;P[0]=X[:,:3]
        else:G[k]=G[j['p']]*r;P[k]=P[j['p']]+G[j['p']].apply(j['o'])
    return J,ix,G,P
un=lambda v:v/np.linalg.norm(v)
def mn(a,b):# smallest turn a->b
    a,b=un(a),un(b);c=np.cross(a,b);s=np.linalg.norm(c);return R.from_rotvec(c/s*np.arctan2(s,a@b)) if s>1e-8 else R.identity()
MAP={'root':'Hips','spine05':'LowerBack','spine04':'Spine','spine03':'Spine','spine02':'Spine1','spine01':'Spine1','neck01':'Neck1','head':'Head'}
SEG={}
for S,Q in(('L','Left'),('R','Right')):
    SEG.update({'clavicle.'+S:(Q+'Shoulder',None,None),'upperarm01.'+S:(Q+'Arm',Q+'ForeArm','lowerarm01.'+S),'lowerarm01.'+S:(Q+'ForeArm',Q+'Hand','wrist.'+S),'upperleg01.'+S:(Q+'UpLeg',Q+'Leg','lowerleg01.'+S),'lowerleg01.'+S:(Q+'Leg',Q+'Foot','foot.'+S),'foot.'+S:(Q+'Foot',None,None),'toe1-1.'+S:(Q+'ToeBase',None,None),'wrist.'+S:(Q+'Hand',None,None)})
N=40
def fk(loc,ry=None):# loc: bone->Rotation(N)
    G=[];P=[]
    for i,n in enumerate(BN):
        r=loc.get(n,R.identity(len(next(iter(loc.values())))));
        if i==0:G.append(r);P.append(np.tile(H[0],(len(r),1)))
        else:p=PA[i];G.append(G[p]*r);P.append(P[p]+G[p].apply(H[i]-H[p]))
    return G,P
def feet(loc):
    G,P=fk(loc);o={}
    for S in'LR':
        f,t=bi['foot.'+S],bi['toe1-1.'+S];o[S]=np.stack([P[f]+G[f].apply([0,-H[f][1],-.075]),P[t]+G[t].apply([0,-H[t][1],0]),P[t]+G[t].apply([0,-H[t][1]+.008,.075])],1)
    return o
def clip(f,lo,hi,arm=0,lean=0,fly=80):
    J,ix,G,P=bvh(f);n=len(P[0]);lg=np.linalg.norm(P[ix['LeftUpLeg']]-P[ix['LeftLeg']],axis=1).mean()+np.linalg.norm(P[ix['LeftFoot']]-P[ix['LeftLeg']],axis=1).mean()
    k=(np.linalg.norm(H[bi['upperleg01.L']]-H[bi['lowerleg01.L']])+np.linalg.norm(H[bi['foot.L']]-H[bi['lowerleg01.L']]))/lg
    rel=np.stack([P[ix[x]]-P[0] for x in('LeftFoot','RightFoot','LeftHand','RightHand','LeftLeg','RightLeg','Head')],1).reshape(n,-1);best=(9e9,)
    for T in range(lo,min(hi,n-6)):
        for a in range(2,n-T-3,2):
            e=((rel[a]-rel[a+T])**2).sum()+4*(((rel[a+3]-rel[a])-(rel[a+T+2]-rel[a+T-1]))**2).sum();best=min(best,(e,a,T))
    e,a,T=best;d=P[0][a+T]-P[0][a];yaw=np.arctan2(d[0],d[2]);Y=R.from_euler('y',-yaw);t=np.linspace(a,a+T,N+1)
    def smp(r):return Slerp(np.arange(n),r)(t)
    g={}
    for b,s in MAP.items():g[b]=Y*smp(G[ix[s]])
    for b,(s,c,tb) in SEG.items():
        m=R.identity()
        if c:m=mn(H[bi[tb]]-H[bi[b]],J[ix[c]]['o'])
        elif b.startswith('wrist'):m=mn(H[bi[b]]-H[bi['lowerarm01.'+b[-1]]],J[ix[s]]['o'])
        g[b]=Y*smp(G[ix[s]])*m
    loc={}
    for i,b in enumerate(BN):
        if b in g:q=PA[i];loc[b]=(g[BN[q]].inv()*g[b]) if q>=0 else g[b]
    # take out standing offsets the camera rig adds to back and neck
    for b in('spine05','spine04','spine03','spine02','spine01','neck01','head'):
        v=loc[b].as_rotvec();v-=v.mean(0);loc[b]=R.from_rotvec(v)
    v=loc['root'].as_euler('YXZ');v[:,1]+=-v[:,1].mean()+np.radians(lean*.4);v[:,2]-=v[:,2].mean();v[:,0]-=v[:,0].mean();
    old=loc['root'];loc['root']=R.from_euler('YXZ',v);fix=loc['root'].inv()*old
    for S in'LR':loc['upperleg01.'+S]=fix*loc['upperleg01.'+S]   # legs keep their real direction
    for b,x in(('spine05',.2),('spine04',.2),('spine02',.2),('neck01',-.45),('head',-.45)):loc[b]=R.from_euler('x',lean*x,degrees=True)*loc[b]
    for S,s in(('L',1),('R',-1)):
        c=loc['clavicle.'+S].as_rotvec();loc['clavicle.'+S]=R.from_rotvec((c-c.mean(0))*.8);loc['upperarm01.'+S]=R.from_euler('z',s*arm,degrees=True)*loc['upperarm01.'+S];loc['wrist.'+S]=R.from_rotvec(loc['wrist.'+S].as_rotvec()*.5)
    for b,r in loc.items():# close the loop
        er=(r[-1].inv()*r[0]).as_rotvec();loc[b]=(r*R.from_rotvec(np.outer(np.linspace(-.5,.5,N+1),er)))[:N]
    y=np.interp(t,np.arange(n),P[0][:,1])*k;y-=np.linspace(-.5,.5,N+1)*(y[-1]-y[0]);y=y[:N]
    fz=feet(loc);s=int(np.argmax(fz['L'][:,0,2]));loc={b:R.from_quat(np.roll(r.as_quat(),-s,0)) for b,r in loc.items()};y=np.roll(y,-s);fz=feet(loc)
    low=np.minimum(fz['L'][...,1].min(1),fz['R'][...,1].min(1));g_=-low;h=y-y.mean();c=np.percentile(g_-h,fly);yy=np.maximum(g_,h+c);w=np.array([.25,.5,.25]);yy=np.maximum(g_,sum(np.roll(yy,q)*a_ for q,a_ in zip((-1,0,1),w)))
    # ground speed from the planted foot
    dt=T/120/N;sp=[]
    for S in'LR':
        F=fz[S]+np.c_[np.zeros(N),yy,np.zeros(N)][:,None];v=(np.roll(F,-1,0)-np.roll(F,1,0))/(2*dt);on=F[...,1]<.012;sp+=list(-v[...,2][on])
    sp=np.array(sp);v0=np.hypot(d[0],d[2])*k/(T/120)
    print(f,'err %.1f'%e,'T %.2fs'%(T/120),'real speed %.2f'%v0,'foot speed %.2f sd %.2f'%(np.median(sp),sp.std()),'bob %.3f'%np.ptp(yy),'air %.0f%%'%(100*np.mean(yy>g_+.006)))
    return dict(T=T/120,v=float(np.median(sp)),y=np.round(yy,4).tolist(),q={b:np.round(r.as_quat(),4).ravel().tolist() for b,r in loc.items()}),v0
if __name__=='__main__':
    o={'run':clip('mocap/09_01.bvh',62,105,arm=7,lean=9)[0],'walk':clip('mocap/35_01.bvh',105,165,arm=6,lean=1,fly=35)[0]}
    hd['anim']=o;json.dump(hd,open('tank.json','w'))
