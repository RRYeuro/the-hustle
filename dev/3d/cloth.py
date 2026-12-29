import bpy,bmesh,numpy as np,json,math
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree
from prev import *
z=np.load('tank0.npz');r=np.load('rest.npz');V=r['V'];W=r['W'];F=z['F'];G=z['G'];sk=json.load(open('sk.json'));H={k:np.array(v) for k,v in sk['H'].items()};T={k:np.array(v) for k,v in sk['T'].items()};N=sk['names'];ix={n:i for i,n in enumerate(N)}
from body import norms
Fb=F[G=='body'];Nm=norms(V,Fb)
def bw(pred):return W[:,[i for i,n in enumerate(N) if pred(n)]].sum(1)
arm=bw(lambda n:n.startswith(('upperarm','lowerarm','shoulder','clavicle','wrist','finger','metacarpal')));hand=bw(lambda n:n.startswith(('wrist','finger','metacarpal')))
head=bw(lambda n:n.startswith(('head','neck','jaw','oris','levator','special','eye','orbic','risor','tempor','oculi','tongue')))
leg=bw(lambda n:n.startswith(('upperleg','lowerleg','foot','toe','pelvis')));foot=bw(lambda n:n.startswith(('foot','toe')))
fc=V[Fb].mean(1)
def sub(mask):
    f=Fb[mask];u,i=np.unique(f,return_inverse=True);return u,i.reshape(-1,4)
def smoothm(P,Fc,it,keep=None):
    E=set()
    for f in Fc:
        for a,b in zip(f,np.roll(f,-1)):E.add((min(a,b),max(a,b)))
    E=np.array(list(E));deg=np.bincount(E.ravel(),minlength=len(P))[:,None]
    cnt={}
    for f in Fc:
        for a,b in zip(f,np.roll(f,-1)):k=(min(a,b),max(a,b));cnt[k]=cnt.get(k,0)+1
    be=[k for k,c in cnt.items() if c==1];bd=np.zeros(len(P),bool);bn={}
    for a,b in be:bd[a]=bd[b]=True;bn.setdefault(a,[]).append(b);bn.setdefault(b,[]).append(a)
    for _ in range(it):
        S=np.zeros_like(P);np.add.at(S,E[:,0],P[E[:,1]]);np.add.at(S,E[:,1],P[E[:,0]]);Q=S/np.maximum(deg,1)
        for a,l in bn.items():Q[a]=(P[a]*2+sum(P[b] for b in l))/(2+len(l))
        P=P*.45+Q*.55
    return P,bd
reset();sc=bpy.context.scene
ub=np.unique(Fb);rm=np.zeros(len(V),int);rm[ub]=np.arange(len(ub));Ps,_=smoothm(V[ub],rm[Fb],30);tw=np.clip((1-arm[ub])*(V[ub][:,1]>H['upperleg01.L'][1]-.02)*(1-head[ub]),0,1)[:,None];Vc=V.copy();Vc[ub]=V[ub]*(1-tw)+(Ps+Nm[ub]*.012)*tw
B=mesh('body',Vc,Fb);bpy.context.view_layer.objects.active=B
mod=B.modifiers.new('c','COLLISION');B.collision.thickness_outer=.006;B.collision.cloth_friction=8
def garment(name,mask,off,sm,frames,q,shrink=0,pinf=None,press=0):
    u,f=sub(mask);P=V[u]+Nm[u]*off(u)[:,None];P,bd=smoothm(P,f,sm)
    o=mesh(name,P,f,(.05,.16,.09) if name=='hood' else (.07,.1,.2));m=o.modifiers.new('s','SUBSURF');m.levels=m.render_levels=1
    bpy.context.view_layer.objects.active=o;o.select_set(True);bpy.ops.object.modifier_apply(modifier='s')
    if pinf:
        vg=o.vertex_groups.new(name='pin')
        for v in o.data.vertices:
            w=pinf(np.array([v.co.x,v.co.z,-v.co.y]))
            if w>0:vg.add([v.index],w,'REPLACE')
    c=o.modifiers.new('cl','CLOTH');s=c.settings;s.quality=q;s.mass=.35;s.tension_stiffness=s.compression_stiffness=18;s.shear_stiffness=8;s.bending_stiffness=.6;s.tension_damping=8;s.air_damping=2;s.shrink_min=shrink
    if pinf:s.vertex_group_mass='pin';s.pin_stiffness=1
    c.collision_settings.collision_quality=3;c.collision_settings.distance_min=.006;c.collision_settings.use_self_collision=False;c.point_cache.frame_end=frames
    for k in range(1,frames+1):sc.frame_set(k)
    dg=bpy.context.evaluated_depsgraph_get();e=o.evaluated_get(dg).to_mesh()
    P=np.array([v.co[:] for v in e.vertices]);P=np.c_[P[:,0],P[:,2],-P[:,1]];Fq=np.array([p.vertices[:] for p in e.polygons]);sc.frame_set(1);bpy.data.objects.remove(o)
    return P,Fq
hem=H['upperleg01.L'][1]-.035;nk=H['neck01'][1]
a=arm[Fb].mean(1);hd=hand[Fb].mean(1);he=head[Fb].mean(1);lg=leg[Fb].mean(1)
el=H['lowerarm01.L'];wr=H['wrist.L']
def wristT(p):
    b=wr-el;return ((np.c_[np.abs(p[:,0]),p[:,1:]]-el)@b)/(b@b)
ht=(fc[:,1]>hem-.0)|(a>.5)
mh=(wristT(fc)<.985)&(a>.3)|((a<=.3)&(fc[:,1]>hem))
mh&=(fc[:,1]<nk+.012)&(hd<.6)
mh&=~((a<=.3)&(fc[:,1]<hem))
def offh(u):
    p=V[u];o=np.full(len(u),.036);t=wristT(p);ar=arm[u]>.6;o[ar]=.03+.004*np.clip(t[ar],0,1);bel=(p[:,1]<1.25)&(arm[u]<.4);o[bel]=.045;return o
wl=1.0*0
def pinh(p):
    t=wristT(p[None])[0]
    if abs(p[0])>.25 and t>.93:return 1.
    if p[1]<hem+.03 and abs(p[0])<.24:return .9
    if p[1]>nk-.03 and abs(p[0])<.12:return 1.
    return 0
hood=garment('hood',mh,offh,26,44,9,shrink=-.05,pinf=pinh);print('hood',len(hood[0]),len(hood[1]))
ank=H['foot.L'][1]
mj=(a<.3)&(fc[:,1]<hem+.075)&(fc[:,1]>ank+.015)
def offj(u):
    p=V[u];k=np.clip((H['upperleg01.L'][1]-p[:,1])/.9,0,1);return .013+.03*k
def pinj(p):return 1. if p[1]>hem+.045 else (.8 if p[1]<ank+.045 else 0)
jean=garment('jean',mj,offj,14,40,9,shrink=-.085,pinf=pinj);print('jean',len(jean[0]),len(jean[1]))
np.savez('cloth.npz',hp=hood[0],hf=hood[1],jp=jean[0],jf=jean[1],hem=hem,nk=nk)
