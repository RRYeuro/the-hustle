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
def straight(loc,out=.06):
    # knees bend forward over the feet, never out to the side
    G,P=fk(loc);nn_=lambda v:v/np.linalg.norm(v,axis=-1,keepdims=True)
    fr=lambda d,x:(lambda y,z:np.stack([np.cross(y,z),y,z],-1))(nn_(d),nn_(np.cross(x,d)))
    for S,s_ in(('L',1),('R',-1)):
        a,b,c=(bi[q+S] for q in('upperleg01.','lowerleg01.','foot.'));l1=np.linalg.norm(H[b]-H[a]);l2=np.linalg.norm(H[c]-H[b]);d=P[c]-P[a];D_=np.linalg.norm(d,axis=1,keepdims=True);D_=np.minimum(D_,(l1+l2)*.9995);u=nn_(d)
        rt=G[0].apply([1.,0,0]);pole=np.cross(rt,np.array([0,1.,0]))+rt*s_*out;pole=nn_(pole-(pole*u).sum(1,keepdims=True)*u);x=(l1*l1-l2*l2+D_**2)/(2*D_);h=np.sqrt(np.maximum(l1*l1-x*x,0));K=P[a]+u*x+pole*h;A=P[a]+u*D_
        side=np.cross(pole,-u);side=nn_(side);X0=np.array([1.,0,0])
        side=np.where((side@X0)[:,None]<0,-side,side)
        def rot(p,q,r0):return R.from_matrix(fr(q-p,side)@np.transpose(fr(np.tile(r0,(len(p),1)),np.tile(X0,(len(p),1))),(0,2,1)))
        g1=rot(P[a],K,H[b]-H[a]);g2=rot(K,A,H[c]-H[b]);loc['upperleg01.'+S]=G[0].inv()*g1;loc['lowerleg01.'+S]=g1.inv()*g2;
        # feet: toes a touch out, never rolled on their side, flat while they carry weight
        yaw0=np.unwrap(G[0].as_euler('YXZ')[:,0]);e=G[c].as_euler('YXZ');t_=bi['toe1-1.'+S];hy=P[c][:,1]+G[c].apply([0,-H[c][1],-.075])[:,1];by=P[t_][:,1]+G[t_].apply([0,-H[t_][1],0])[:,1]
        yy=(e[:,0]-yaw0+np.pi)%(2*np.pi)-np.pi;pt=e[:,1];st=np.abs(hy-by)<.03;ln=np.maximum(hy,by)<np.percentile(np.maximum(hy,by),45);fl=pt[ln];pt=pt-(np.median(fl) if len(fl) else 0)
        rz=H[t_]-H[c];z_=yaw0*.35-np.arctan2(rz[0],rz[2])+s_*np.radians(6)+(yy-yy.mean())*.2;fg=R.from_euler('YXZ',np.c_[z_,np.clip(pt,-.75,1.25),e[:,2]*0]);tg=(G[c].inv()*G[t_]).as_euler('XYZ')[:,0];tg=np.clip(tg-np.median(tg),-.6,.1)
        loc['foot.'+S]=g2.inv()*fg;loc['toe1-1.'+S]=R.from_euler('x',tg[:,None])
    return loc
def clip(f,lo,hi,arm=0,lean=0,fly=80,hip=1.,wide=0):
    J,ix,G,P=bvh(f);n=len(P[0]);lg=np.linalg.norm(P[ix['LeftUpLeg']]-P[ix['LeftLeg']],axis=1).mean()+np.linalg.norm(P[ix['LeftFoot']]-P[ix['LeftLeg']],axis=1).mean()
    k=(np.linalg.norm(H[bi['upperleg01.L']]-H[bi['lowerleg01.L']])+np.linalg.norm(H[bi['foot.L']]-H[bi['lowerleg01.L']]))/lg
    rel=np.stack([P[ix[x]]-P[0] for x in('LeftFoot','RightFoot','LeftHand','RightHand','LeftLeg','RightLeg','Head')],1).reshape(n,-1);best=(9e9,)
    for T in range(lo,min(hi,n-6)):
        for a in range(2,n-T-3,2):
            if np.hypot(*(P[0][a+T]-P[0][a])[[0,2]])<lg*1.05:continue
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
    v=loc['root'].as_euler('YXZ');v[:,1]+=-v[:,1].mean()+np.radians(lean*.4);v[:,2]-=v[:,2].mean();v[:,0]-=v[:,0].mean();v[:,2]*=hip;v[:,0]*=.4+.6*hip;
    old=loc['root'];loc['root']=R.from_euler('YXZ',v);fix=loc['root'].inv()*old
    for S in'LR':loc['upperleg01.'+S]=fix*R.from_euler('z',(1 if S=='L' else -1)*wide,degrees=True)*loc['upperleg01.'+S];loc['foot.'+S]=loc['foot.'+S]*R.from_euler('z',-(1 if S=='L' else -1)*wide,degrees=True)   # legs keep their real direction
    for b,x in(('spine05',.2),('spine04',.2),('spine02',.2),('neck01',-.45),('head',-.45)):loc[b]=R.from_euler('x',lean*x,degrees=True)*loc[b]
    for S,s in(('L',1),('R',-1)):
        c=loc['clavicle.'+S].as_rotvec();loc['clavicle.'+S]=R.from_rotvec((c-c.mean(0))*.8);loc['upperarm01.'+S]=R.from_euler('z',s*arm,degrees=True)*loc['upperarm01.'+S];loc['wrist.'+S]=R.from_rotvec(loc['wrist.'+S].as_rotvec()*.5)
    for b,r in loc.items():# close the loop
        er=(r[-1].inv()*r[0]).as_rotvec();loc[b]=(r*R.from_rotvec(np.outer(np.linspace(-.5,.5,N+1),er)))[:N]
    loc=straight(loc)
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
def loop(f,start,dur,n,arm=0,keep=.55,slack=2.,calm=1.,hip=1.,wide=0,pong=False):
    # a stretch of standing around, turned into a loop
    J,ix,G,P=bvh(f);m=len(P[0]);rel=np.stack([P[ix[x]]-P[0] for x in('LeftFoot','RightFoot','LeftHand','RightHand','LeftLeg','RightLeg','Head')],1).reshape(m,-1)
    a0=int(start*120);b0=min(m-2,a0+int(dur*120));sl=int(slack*120);best=(9e9,)
    for a in range(a0,min(a0+sl,b0-120),6):
        for b in range(max(a+240,b0-sl),b0,6):best=min(best,(((rel[a]-rel[b])**2).sum(),a,b))
    e,a,b=best
    if pong:a,b=a0,b0;e=0
    t=np.linspace(a,b,n+1)
    if pong:t=a+(b-a)*(.5-.5*np.cos(np.linspace(0,2*np.pi,n+1)))  # there and back, so it never jumps
    smp=lambda r:Slerp(np.arange(m),r)(t);v=G[0][a:b].as_matrix()[:,:,0].mean(0);yaw=np.arctan2(-v[2],v[0]);Y=R.from_euler('y',-yaw);g={}
    for q,s_ in MAP.items():g[q]=Y*smp(G[ix[s_]])
    for q,(s_,c,tb) in SEG.items():
        mm=R.identity()
        if c:mm=mn(H[bi[tb]]-H[bi[q]],J[ix[c]]['o'])
        elif q.startswith('wrist'):mm=mn(H[bi[q]]-H[bi['lowerarm01.'+q[-1]]],J[ix[s_]]['o'])
        g[q]=Y*smp(G[ix[s_]])*mm
    loc={q:((g[BN[PA[bi[q]]]].inv()*g[q]) if PA[bi[q]]>=0 else g[q]) for q in BN if q in g}
    for q in('spine05','spine04','spine03','spine02','spine01','neck01','head'):
        v=loc[q].as_rotvec();v[:,0]-=v[:,0].mean()*keep*(1.6 if q in('neck01','head') else 1);v[:,1:]-=v[:,1:].mean(0);loc[q]=R.from_rotvec(v)
    for S,s_ in(('L',1),('R',-1)):
        c=loc['clavicle.'+S].as_rotvec();loc['clavicle.'+S]=R.from_rotvec((c-c.mean(0))*.9);loc['upperarm01.'+S]=R.from_euler('z',s_*arm,degrees=True)*loc['upperarm01.'+S];loc['wrist.'+S]=R.from_rotvec(loc['wrist.'+S].as_rotvec()*.6)
    if hip<1 or wide:
        old=loc['root'];v=old.as_euler('YXZ');v[:,2]=v[:,2]*hip;v[:,0]=v[:,0]*hip;loc['root']=R.from_euler('YXZ',v);fx=loc['root'].inv()*old
        for S in'LR':w_=(1 if S=='L' else -1)*wide;loc['upperleg01.'+S]=fx*R.from_euler('z',w_,degrees=True)*loc['upperleg01.'+S];loc['foot.'+S]=loc['foot.'+S]*R.from_euler('z',-w_,degrees=True)
    if calm<1:
        for S in'LR':
            for q,c_ in(('upperarm01.',calm),('lowerarm01.',.5+calm/2)):loc[q+S]=R.from_rotvec(loc[q+S].as_rotvec()*c_)
    k=max(3,n//8)
    for q,r in loc.items():# spread the seam over the whole loop
        er=(r[-1].inv()*r[0]).as_rotvec();w=np.linspace(0,1,n+1);w=np.where(w<.5,-.5*(1-np.minimum(w*n/k,1))**2,.5*(1-np.minimum((1-w)*n/k,1))**2);loc[q]=(r*R.from_rotvec(np.outer(w,er)))[:n]
    loc=straight(loc);fz=feet(loc);ce=(fz['L'][:,1]+fz['R'][:,1]+fz['L'][:,0]+fz['R'][:,0])[:,[0,2]]/4;ce=-(ce-ce.mean(0));y=-np.minimum(fz['L'][...,1].min(1),fz['R'][...,1].min(1));print(f,'seam %.1f'%e,'%.1fs'%((b-a)/120),'feet drift',np.round([np.ptp(fz[S][:,1,[0,2]],0) for S in'LR'],3).tolist())
    return dict(T=(b-a)/120*(2.6 if pong else 1),x=np.round(ce[:,0],4).tolist(),z=np.round(ce[:,1],4).tolist(),y=np.round(y,4).tolist(),q={q:np.round(r.as_quat(),4).ravel().tolist() for q,r in loc.items()})
if __name__=='__main__':
    c=len(sys.argv)>1
    o={'run':clip('mocap/09_01.bvh',62,105,arm=7,lean=9)[0],'walk':clip('mocap/91_23.bvh',105,175,arm=6,lean=1,fly=35,hip=.25,wide=4)[0]}
    o['idle']=loop('mocap/137_41.bvh',2,5.2,150,arm=1,hip=.35,wide=.5,pong=True);o['talk']=loop('mocap/18_08.bvh',3,13,150,arm=0,calm=.6)
    if c:
        o['i2']=loop('mocap/137_41.bvh',14,14,140,arm=5);o['i3']=loop('mocap/111_28.bvh',1,13,140,arm=5)
        o['w2']=clip('mocap/91_23.bvh',105,175,arm=5,lean=0,fly=35)[0];o['w3']=clip('mocap/137_42.bvh',105,185,arm=5,lean=0,fly=35)[0]
    hd['anim']=o;json.dump(hd,open('tank.json','w'))
