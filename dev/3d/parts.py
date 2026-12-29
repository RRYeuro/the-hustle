import bpy,numpy as np,json,math
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from prev import *
from body import norms,D
z=np.load('tank0.npz');r=np.load('rest.npz');V=r['V'];W=r['W'];F=z['F'];G=z['G'];sk=json.load(open('sk.json'));H={k:np.array(v) for k,v in sk['H'].items()};N=sk['names'];c=np.load('cloth.npz')
Fb=F[G=='body'];Nm=norms(V,Fb);hp,hf=c['hp'],c['hf']
hb=BVHTree.FromPolygons(hp.tolist(),hf.tolist());bb=BVHTree.FromPolygons(V.tolist(),Fb.tolist())
def tube(P,rad,n=10,closed=False,flat=None,up=None):
    P=np.array(P);m=len(P);t=np.roll(P,-1,0)-np.roll(P,1,0)
    if not closed:t[0]=P[1]-P[0];t[-1]=P[-1]-P[-2]
    t/=np.linalg.norm(t,axis=1,keepdims=True);vs=[];u=np.array([0,1,0.]) if up is None else up
    for i in range(m):
        uu=u[i] if np.ndim(u)==2 else u;a=uu-t[i]*(uu@t[i]);a/=np.linalg.norm(a);b=np.cross(t[i],a);R=rad[i] if np.ndim(rad) else rad;ra,rb=(R if np.ndim(R) else (R,R))
        for k in range(n):
            q=2*math.pi*k/n;vs.append(P[i]+a*math.cos(q)*ra+b*math.sin(q)*rb)
    fs=[]
    for i in range(m if closed else m-1):
        for k in range(n):fs.append([i*n+k,i*n+(k+1)%n,((i+1)%m)*n+(k+1)%n,((i+1)%m)*n+k])
    if not closed:
        for e,o in((0,1),(m-1,-1)):
            ci=len(vs);vs.append(P[e])
            for k in range(n):q=[e*n+k,e*n+(k+1)%n,ci,ci];fs.append(q[::-1] if o==1 else q)
    return np.array(vs),np.array(fs)
OUT={}
# hood lying down: a thick collar that opens in front and falls down the back
nk=H['neck01'];cx=np.array([0,nk[1]+.012,nk[2]+.012]);m=56;P=[];R=[];U=[]
for i in range(m):
    a=2*math.pi*i/m;s,co=math.sin(a),math.cos(a) # co=1 front
    back=max(0,-co);fr=max(0,co)
    rx,rz=.100+.010*abs(s),.086+.020*fr;p=cx+np.array([s*rx,0,co*rz]);p[1]+=.014*back-.118*fr**2.6+.024*abs(s)**2;p[2]-=.055*back**1.5
    P.append(p);R.append((.017+.012*abs(s)+.046*back**1.2,.013+.006*abs(s)+.030*back));U.append([s*.35,1,co*.35-.75*back])
v,f=tube(P,R,14,True,up=np.array(U,float));OUT['collar']=(v,f)
# the bag of the hood down the back
vs=[];nu,nv=22,14
for j in range(nv):
    t=j/(nv-1)
    for i in range(nu):
        u=-1+2*i/(nu-1);wd=.108*(1-.58*t**1.7)*(.86+.14*min(1,t*5));y=nk[1]+.03-.235*t*(1-.18*u*u)
        x=u*wd
        h=hb.ray_cast(Vector((x,y,-1)),Vector((0,0,1)))[0];zb=(h.z if h and h.z<nk[2]-.02 else nk[2]-.075)
        th=.062*math.sin(math.pi*min(1,.18+t*.86))*(1-abs(u)**2.6)+.008+.007*math.sin(u*7+t*5)*(1-abs(u))
        vs.append([x,y,min(zb,nk[2]-.055)-th])
fs=[[j*nu+i,(j+1)*nu+i,(j+1)*nu+i+1,j*nu+i+1] for j in range(nv-1) for i in range(nu-1)]
OUT['bag']=(np.array(vs),np.array(fs)[:,::-1] if 0 else np.array(fs))
# strings
for s in(1,-1):
    pts=[];y=nk[1]-.092
    for k in range(15):
        x=s*(.03+.004*math.sin(k*.5+(0 if s>0 else 1)));yy=y-k*.0082*(1 if s>0 else .92);h=hb.ray_cast(Vector((x,yy,1)),Vector((0,0,-1)))[0];pts.append([x,yy,(h.z if h else .1)+.007])
    OUT['str'+('L' if s>0 else 'R')]=tube(pts,[.0034]*12+[.0045]*3,7)
# chain hanging over the hoodie, medallion on the end
yb,yt=1.432,nk[1]-.012;pts=[]
for k in range(61):
    u=k/30-1;x=.092*(abs(u)**.72)*np.sign(u);yy=yb+(yt-yb)*abs(u)**1.7;h=hb.ray_cast(Vector((x,yy,1)),Vector((0,0,-1)))[0];pts.append([x,yy,(h.z if h else .1)+.0085])
pts=np.array(pts)
for _ in range(4):q=(pts[:-2]+pts[2:]+pts[1:-1]*2)/4;q[:,2]=np.maximum(q[:,2],pts[1:-1,2]);pts[1:-1]=q
uu=np.clip((np.abs(np.linspace(-1,1,61))-.8)/.2,0,1);pts[:,2]-=uu**1.5*.05;pts[:,1]+=uu*.012
sl=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))];nl=int(sl[-1]/.0088);cv=[];cf=[];at=lambda q:np.array([np.interp(q,sl,pts[:,c_]) for c_ in range(3)])
for k in range(nl):
    s0=sl[-1]*(k+.5)/nl;c0=at(s0);tg=at(min(sl[-1],s0+.004))-at(max(0,s0-.004));tg/=np.linalg.norm(tg);out=np.array([0,0,1.]);sd=np.cross(tg,out);sd/=np.linalg.norm(sd);out=np.cross(sd,tg);q=.7;s2=sd*math.cos(q)+out*math.sin(q);o2=np.cross(tg,s2);b0=len(cv);L_=.0074
    for a in range(10):
        A=2*math.pi*a/10;rd=tg*math.cos(A)+s2*math.sin(A);c1=c0+out*.002+tg*math.cos(A)*L_+s2*math.sin(A)*.0062
        for b in range(6):
            E_=2*math.pi*b/6;cv.append(c1+rd*math.cos(E_)*.0025+o2*math.sin(E_)*.0025)
    cf+=[[b0+a*6+b,b0+a*6+(b+1)%6,b0+((a+1)%10)*6+(b+1)%6,b0+((a+1)%10)*6+b] for a in range(10) for b in range(6)]
pz=pts[30][2]+.004;pc=np.array([0,yb-.034,pz])
def ringm(c,R_,r_,n1=36,n2=8,sq=1.):
    b0=len(cv)
    for i in range(n1):
        a=2*math.pi*i/n1
        for j in range(n2):e=2*math.pi*j/n2;cv.append(c+np.array([math.sin(a)*(R_+r_*math.cos(e)),math.cos(a)*(R_+r_*math.cos(e))*sq,r_*math.sin(e)]))
    cf.extend([[b0+i*n2+j,b0+i*n2+(j+1)%n2,b0+((i+1)%n1)*n2+(j+1)%n2,b0+((i+1)%n1)*n2+j] for i in range(n1) for j in range(n2)])
ringm(np.array([0,yb-.004,pz]),.0052,.0017,14,6);ringm(pc,.0245,.0034)
b0=len(cv);cv.append(pc+[0,0,.0012])
for i in range(36):a=2*math.pi*i/36;cv.append(pc+[math.sin(a)*.0245,math.cos(a)*.0245,.0002])
cf+=[[b0,b0+1+(i+1)%36,b0+1+i,b0+1+i] for i in range(36)]
# raised crown on the medallion
cr=np.array([[-.0135,-.0095],[.0135,-.0095],[.0155,.009],[.0068,.0005],[0,.013],[-.0068,.0005],[-.0155,.009]]);b0=len(cv)
for z_,k_ in((.0008,1.08),(.0046,1.),(.0052,.8)):
    for x,y in cr:cv.append(pc+[x*k_,y*k_,z_])
cv.append(pc+[0,-.002,.0056]);n7=7
cf+=[[b0+j*n7+i,b0+j*n7+(i+1)%n7,b0+(j+1)*n7+(i+1)%n7,b0+(j+1)*n7+i] for j in(0,1) for i in range(n7)]+[[b0+14+i,b0+14+(i+1)%n7,b0+21,b0+21] for i in range(n7)]
OUT['chain']=(np.array(cv),np.array(cf))
# shoes: melt the toes together, puff it up, flatten the bottom
ft=W[:,[i for i,n in enumerate(N) if n.startswith(('foot','toe'))]].sum(1)
def shoe(s):
    reset();msk=(ft[Fb].mean(1)>.35)&(V[Fb].mean(1)[:,0]*s>0)&(V[Fb].mean(1)[:,1]<.125);u,i=np.unique(Fb[msk],return_inverse=True);Pn=V[u]+Nm[u]*.014
    o=mesh('s',Pn,i.reshape(-1,4));bpy.context.view_layer.objects.active=o;o.select_set(True)
    for t,kw in(('SOLIDIFY',dict(thickness=.02,offset=-1)),('REMESH',dict(mode='VOXEL',voxel_size=.0065)),('SMOOTH',dict(factor=.6,iterations=16)),('DECIMATE',dict(ratio=.55))):
        md=o.modifiers.new(t,t);[setattr(md,k,v) for k,v in kw.items()];bpy.ops.object.modifier_apply(modifier=t)
    P=np.array([v.co[:] for v in o.data.vertices]);P=np.c_[P[:,0],P[:,2],-P[:,1]];fc=[list(p.vertices) for p in o.data.polygons];fc=np.array([(q+[q[-1]])[:4] for q in fc])
    zz=P[:,2];hl,to=zz.min(),zz.max();t=(zz-hl)/(to-hl);cxx=np.median(P[:,0])
    P[:,1]=np.where(P[:,1]>.03,P[:,1]+.022*np.clip((t-.62)/.3,0,1)*np.clip((P[:,1]-.03)/.03,0,1)*(1-np.clip((t-.93)/.07,0,1)),P[:,1])
    P[:,1]=P[:,1]+.016
    # sole
    low=P[(P[:,1]<.06)];m=40;ring=[]
    from math import pi
    zs=np.linspace(hl,to,23)
    L=[];Rr=[]
    for a,b in zip(zs[:-1],zs[1:]):
        q=low[(low[:,2]>=a-.004)&(low[:,2]<=b+.004)]
        if len(q):L.append((q[:,0].min(),(a+b)/2));Rr.append((q[:,0].max(),(a+b)/2))
    rg=np.array([( (L[0][0]+Rr[0][0])/2,hl-.004)]+Rr+[((L[-1][0]+Rr[-1][0])/2,to+.006)]+L[::-1])
    for _ in range(2):rg=(np.roll(rg,1,0)+np.roll(rg,-1,0)+2*rg)/4
    ce=rg.mean(0);n=len(rg);lv=[(0.,.955),(.004,1.045),(.02,1.06),(.031,1.045),(.034,.98)];sv=[]
    for y,k in lv:
        for q in rg:
            g=(q-ce)*k+ce;tt=(g[1]-hl)/(to-hl);sv.append([g[0],y+.012*max(0,(tt-.8)/.2)**2+(.007*(1-tt) if y>.01 else 0),g[1]])
    sf=[[j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n,j*n+(i+1)%n] for j in range(4) for i in range(n)]
    c0=len(sv);sv.append([ce[0],0,ce[1]]);sf+=[[i,(i+1)%n,c0,c0] for i in range(n)]
    return P,fc,np.array(sv),np.array(sf)
for s,n in((1,'L'),(-1,'R')):
    P,f,sp,sf=shoe(s);OUT['shoe'+n]=(P,f);OUT['sole'+n]=(sp,sf)
np.savez('parts.npz',**{k+'_p':v[0] for k,v in OUT.items()},**{k+'_f':v[1] for k,v in OUT.items()})
reset();mesh('b',V,Fb);mesh('h',hp,hf,(.04,.16,.08));mesh('j',c['jp'],c['jf'],(.06,.1,.22))
col={'co':(.04,.16,.08),'ba':(.04,.16,.08),'st':(.8,.75,.6),'ch':(.9,.6,.1),'sh':(.8,.8,.8),'so':(.9,.9,.9)}
for k,(p,f) in OUT.items():mesh(k,p,f,col[k[:2]])
shoot('p3.png',[((0,-5.4,1),(0,0,.95),62),((.5,-2.4,1.55),(0,0,1.45),80),((-1.4,2.4,1.5),(0,0,1.35),70),((1,-1.1,.35),(.05,0,.1),62)])
