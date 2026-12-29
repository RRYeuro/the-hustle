import numpy as np,json,math,bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree
from PIL import Image,ImageFilter
from body import norms,D,tgt
z=np.load('tank0.npz');r=np.load('rest.npz');V=r['V'];W=r['W'];F=z['F'];FT=z['FT'];TX=z['T'];G=z['G'];sk=json.load(open('sk.json'));H={k:np.array(v) for k,v in sk['H'].items()};N=sk['names'];par=sk['par'];c=np.load('cloth.npz');Pz=np.load('parts.npz')
isb=G=='body';Fb=F[isb];FTb=FT[isb];Nm=norms(V,Fb)
def tri(f):
    f=np.asarray(f);t=np.r_[f[:,[0,1,2]],f[:,[0,2,3]]];return t[(t[:,0]!=t[:,1])&(t[:,1]!=t[:,2])&(t[:,0]!=t[:,2])]
def nbr(f,n):
    f=np.asarray(f);e=np.r_[f[:,[0,1]],f[:,[1,2]],f[:,[2,3]],f[:,[3,0]]];e=e[e[:,0]!=e[:,1]];e=np.unique(np.sort(e,1),axis=0);return e
def smooth(P,f,it,w=None,k=.5):
    e=nbr(f,len(P));d=np.maximum(np.bincount(e.ravel(),minlength=len(P)),1)[:,None];w=1 if w is None else w[:,None]
    for _ in range(it):
        S=np.zeros_like(P);np.add.at(S,e[:,0],P[e[:,1]]);np.add.at(S,e[:,1],P[e[:,0]]);P=P+(S/d-P)*k*w
    return P
# ---- bones used in the game
BN=['root','spine05','spine04','spine03','spine02','spine01','neck01','head','clavicle.L','upperarm01.L','lowerarm01.L','wrist.L','clavicle.R','upperarm01.R','lowerarm01.R','wrist.R','upperleg01.L','lowerleg01.L','foot.L','toe1-1.L','upperleg01.R','lowerleg01.R','foot.R','toe1-1.R']+[f'finger{f}-{k}.{S}' for S in 'LR' for f in range(1,6) for k in (1,2)]+['sw_hem','sw_strL','sw_strR','sw_chain']
bi={n:i for i,n in enumerate(BN)}
def m2(n):
    if n in bi:return bi[n]
    S='.'+n[-1] if n[-2:] in('.L','.R') else ''
    if n.startswith('finger'):return bi[n[:8]+'2'+S]
    for a,b in(('breast','spine02'),('shoulder','clavicle'+S),('upperarm02','upperarm01'+S),('lowerarm02','lowerarm01'+S),('finger','wrist'+S),('metacarpal','wrist'+S),('pelvis','root'),('upperleg02','upperleg01'+S),('lowerleg02','lowerleg01'+S),('toe','toe1-1'+S),('neck','neck01')):
        if n.startswith(a):return bi[b]
    return bi['head']
W2=np.zeros((len(V),len(BN)))
for i,n in enumerate(N):W2[:,m2(n)]+=W[:,i]
PAR=[-1]+[None]*(len(BN)-1);Pn={'spine05':'root','spine04':'spine05','spine03':'spine04','spine02':'spine03','spine01':'spine02','neck01':'spine01','head':'neck01'}
for S in'LR':
    for a,b in(('clavicle','spine01'),('upperarm01','clavicle.'+S),('lowerarm01','upperarm01.'+S),('wrist','lowerarm01.'+S),('upperleg01','root'),('lowerleg01','upperleg01.'+S),('foot','lowerleg01.'+S),('toe1-1','foot.'+S)):Pn[a+'.'+S]=b
for S in'LR':
    for f_ in range(1,6):Pn[f'finger{f_}-1.{S}']='wrist.'+S;Pn[f'finger{f_}-2.{S}']=f'finger{f_}-1.{S}'
Pn.update({'sw_hem':'root','sw_strL':'spine02','sw_strR':'spine02','sw_chain':'spine02'})
H['sw_hem']=np.array([0,float(c['hem'])+.2,0.])
for k_ in('strL','strR'):q_=Pz[k_+'_p'];H['sw_'+k_]=q_[np.argsort(-q_[:,1])[:12]].mean(0)
q_=Pz['chain_p'];H['sw_chain']=np.array([0,q_[:,1].max(),np.median(q_[q_[:,1]>q_[:,1].max()-.02][:,2])])
def swing(w,k,n):
    w=w*(1-k[:,None]);w[:,bi[n]]+=k;return w
PAR=[-1 if n=='root' else bi[Pn[n]] for n in BN]
ub=np.unique(Fb);bt=BVHTree.FromPolygons(V.tolist(),tri(Fb).tolist());TB=tri(Fb)
def wt(P,sm=0,f=None):
    o=np.zeros((len(P),len(BN)))
    for i,p in enumerate(P):
        h=bt.find_nearest(Vector(p));t=TB[h[2]];d=np.linalg.norm(V[t]-np.array(h[0]),axis=1)+1e-5;w=1/d;w/=w.sum();o[i]=w@W2[t]
    if sm:o=smooth(o,f,sm)
    return o
M=[]
def add(name,P,f,wgt,mat,col=(1,1,1),uv=None,nrm=None):M.append(dict(n=name,P=np.asarray(P,float),T=tri(f),W=wgt,m=mat,c=np.broadcast_to(np.asarray(col,float),(len(P),3)).copy(),uv=uv,N=nrm))
# ---- hoodie
hem=float(c['hem']);nk=H['neck01'];hp,hf=c['hp'],c['hf'];hp=smooth(hp,hf,2,k=.45)
el,wr=H['lowerarm01.L'],H['wrist.L'];b=wr-el;tw=lambda p:((np.c_[np.abs(p[:,0]),p[:,1:]]-el)@b)/(b@b)
def loopband(ctr,ax1,ax2,h,rx,rz,n=44,rows=5,squash=.0):
    vs=[];
    for j in range(rows):
        t=j/(rows-1)
        for i in range(n):
            a=2*math.pi*i/n;k=1+.018*math.sin(math.pi*t)+(.0045*(i%2)/rx*.0);vs.append(ctr+h*(t-.5)*np.cross(ax1,ax2)*1+ax1*math.sin(a)*rx*k+ax2*math.cos(a)*rz*k)
    fs=[[j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i] for j in range(rows-1) for i in range(n)]
    return np.array(vs),np.array(fs)
# hem band fitted to the bottom of the hoodie
bc=hp[(hp[:,1]<hem+.03)&(np.abs(hp[:,0])<.25)];n=64;rows=6;ce=np.array([0,0,(bc[:,2].min()+bc[:,2].max())/2]);rad=[]
for i in range(n):
    a=2*math.pi*i/n;d=np.array([math.sin(a),0,math.cos(a)]);q=bc-ce;q[:,1]=0;l=np.linalg.norm(q,axis=1);s=(q@d)/l>.985;rad.append(np.median(l[s]) if s.any() else np.nan)
rad=np.array(rad);rad=np.where(np.isnan(rad),np.nanmedian(rad),rad)
for _ in range(4):rad=(np.roll(rad,1)+np.roll(rad,-1)+2*rad)/4
hv=[]
for j in range(rows):
    t=j/(rows-1)
    for i in range(n):
        a=2*math.pi*i/n;R=rad[i]+.011+.006*math.sin(math.pi*t)-(.012 if j==0 else 0)+(.0012 if i%2 else -.0012);hv.append([math.sin(a)*R,hem-.034+.062*t,ce[2]+math.cos(a)*R])
bf=np.array([[j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i] for j in range(rows-1) for i in range(n)]);add('hem',hv,bf,wt(np.array(hv),14,bf),'hood',(.8,.8,.8))
# tuck the hoodie edge into the band
k=np.clip((hem+.03-hp[:,1])/.03,0,1)*(np.abs(hp[:,0])<.25);hp=hp-np.c_[hp[:,0],0*k,hp[:,2]-ce[2]]*(k*.07)[:,None];hp[:,1]=np.maximum(hp[:,1],np.where(np.abs(hp[:,0])<.25,hem-.01,-9))
for s,S in((1,'L'),(-1,'R')):
    t=tw(hp);q=hp[(t>.9)&(hp[:,0]*s>.2)];ctr=q.mean(0);ax=H['wrist.'+S]-H['lowerarm01.'+S];ax/=np.linalg.norm(ax);u=np.cross(ax,[0,0,1.]);u/=np.linalg.norm(u);v=np.cross(ax,u);wc=H['wrist.'+S]-ax*.012;vs=[]
    for j in range(6):
        for i in range(28):
            a=2*math.pi*i/28;R=.0415+.0035*math.sin(math.pi*j/5)-(.006 if j==5 else 0)+(.0009 if i%2 else -.0009);vs.append(wc+ax*(-.05+.058*j/5)+(u*math.cos(a)*R*.93+v*math.sin(a)*R*1.1))
    cf=np.array([[j*28+i,j*28+(i+1)%28,(j+1)*28+(i+1)%28,(j+1)*28+i] for j in range(5) for i in range(28)]);add('cuff'+S,vs,cf,wt(np.array(vs)),'hood',(.8,.8,.8))
t=tw(hp);kk=np.clip((t-.86)/.1,0,1)*(np.abs(hp[:,0])>.25)
for s,S in((1,'L'),(-1,'R')):
    g=(hp[:,0]*s>0);ax=H['wrist.'+S]-H['lowerarm01.'+S];ax/=np.linalg.norm(ax);o=H['lowerarm01.'+S]+((hp-H['lowerarm01.'+S])@ax)[:,None]*ax;d=hp-o;l=np.linalg.norm(d,axis=1,keepdims=True);hp=np.where((g&(kk>0))[:,None],o+d/l*(l*(1-kk[:,None])+.033*kk[:,None]),hp)
jb=BVHTree.FromPolygons(c['jp'].tolist(),tri(c['jf']).tolist())
for _ in range(3):
    for i in np.where((hp[:,1]<hem+.14)&(np.abs(hp[:,0])<.25))[0]:
        q=hp[i];h_=jb.find_nearest(Vector(q),.09)
        if h_[0]:
            d=q-np.array([0,q[1],ce[2]]);d/=np.linalg.norm(d)+1e-9;g=(np.array(h_[0])-q)@d+.011
            if g>0:hp[i]=q+d*g
    lwm=np.clip((hem+.2-hp[:,1])/.08,0,1)*(np.abs(hp[:,0])<.25);hp=smooth(hp,hf,2,lwm,.5)
hw=wt(hp,22,hf);hw=smooth(hw,hf,14,np.clip((hem+.16-hp[:,1])/.1,0,1)*(np.abs(hp[:,0])<.25));add('hoodie',hp,hf,hw,'hood')
hb=BVHTree.FromPolygons(hp.tolist(),tri(hf).tolist())
for k in('collar','bag'):p,f=Pz[k+'_p'],Pz[k+'_f'];f=f[:,::-1] if k=='bag' else f;w=wt(p,8,f);w[:,bi['head']]=0;w/=np.maximum(w.sum(1,keepdims=True),1e-6);add(k,p,f,w,'hood')
def patch(x0,x1,y0,y1,nx,ny,off,shape=None):
    vs=[];uv=[]
    for j in range(ny):
        for i in range(nx):
            u,v=i/(nx-1),j/(ny-1);y=y0+(y1-y0)*v;x=x0+(x1-x0)*u
            if shape:x=shape(u,v,x)
            h=hb.ray_cast(Vector((x,y,1)),Vector((0,0,-1)))[0];vs.append([x,y,(h.z if h else np.nan)]);uv.append([u,v])
    vs=np.array(vs);z_=vs[:,2].reshape(ny,nx);z_=np.where(np.isnan(z_),np.nanmedian(z_),z_)
    for _ in range(2):zz=np.pad(z_,1,'edge');z_=np.maximum(z_,(zz[2:,1:-1]+zz[:-2,1:-1]+zz[1:-1,2:]+zz[1:-1,:-2])/4)
    vs[:,2]=z_.ravel()+off;return vs,np.array([[j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i] for j in range(ny-1) for i in range(nx-1)]),np.array(uv)
v,f,uv=patch(-.108,.108,1.172,1.371,30,30,.0022);add('print',v,f,wt(v),'print',uv=uv)
# front pocket with thickness
v,f,uv=patch(-.15,.15,hem+.03,hem+.2,26,14,.0,lambda u,v,x:x*(1-.42*max(0,(v-.18)/.82)));e=np.minimum(np.minimum(uv[:,0],1-uv[:,0])/.05,np.minimum(uv[:,1],1-uv[:,1])/.1);v[:,2]+=.0085*np.clip(e,0,1)-.002;pc=np.where((e<.55)[:,None],.72,1.);add('pocket',v,f,wt(v),'hood',pc)
for k in('strL','strR'):p,f=Pz[k+'_p'],Pz[k+'_f'];add(k,p,f,wt(p),'cream',(.93,.88,.74))
p,f=Pz['chain_p'],Pz['chain_f'];add('chain',p,f,wt(p),'gold',(1,.76,.25))
# ---- jeans
jp,jf=c['jp'],c['jf'];ank=H['foot.L'][1];lw=np.clip((ank+.12-jp[:,1])/.06,0,1);jp=smooth(jp,jf,10,lw,.6);jp=smooth(jp,jf,1,k=.4);low=jp[:,1].min();q=np.clip((ank+.06-jp[:,1])/.05,0,1);jp[:,1]-=q*.022
jw=wt(jp,8,jf);jw[:,[bi['toe1-1.L'],bi['toe1-1.R']]]=0;ft_=jw[:,[bi['foot.L'],bi['foot.R']]].copy();jw[:,[bi['lowerleg01.L'],bi['lowerleg01.R']]]+=ft_*.85;jw[:,[bi['foot.L'],bi['foot.R']]]*=.15;jf=jf[jp[jf][:,:,1].min(1)<hem-.004];add('jeans',jp,jf,jw/jw.sum(1,keepdims=True),'jean')
def sneaker(S):
    # a clean sneaker built from cross sections: u runs heel (0) to toe (1), a runs over the top from the outside to the inside
    q=Pz['shoe'+S+'_p'];s_=1 if S=='L' else -1;z0,z1=q[:,2].min()-.006,q[:,2].max()+.010;fx,tx=H['foot.'+S][0],H['toe1-1.'+S][0];zt=H['toe1-1.'+S][2];zf=H['foot.'+S][2]
    U=np.array([0,.03,.08,.16,.28,.42,.56,.68,.78,.87,.94,.98,1.]);WO=np.array([.012,.024,.033,.038,.039,.041,.047,.052,.052,.046,.035,.022,.008]);WI=np.array([.012,.024,.032,.036,.035,.036,.042,.046,.046,.041,.031,.020,.008])
    HT=np.array([.060,.078,.088,.094,.096,.092,.076,.060,.051,.046,.040,.032,.020]);I=lambda A,u:np.interp(u,U,A)
    def smo(A):
        g=np.linspace(0,1,201);y=np.interp(g,U,A)
        for _ in range(40):y[1:-1]=(y[:-2]+y[2:]+2*y[1:-1])/4
        return lambda u:np.interp(u,g,y)
    wo,wi,ht=smo(WO),smo(WI),smo(HT);cx=lambda z:fx+(tx-fx)*np.clip((z-zf)/(zt-zf),-.4,1.5);zz=lambda u:z0+(z1-z0)*u;spring=lambda u:.012*np.clip((u-.72)/.28,0,1)**2;SH=.030
    def pt(u,a,off=0):# a 0..1
        t=np.pi*a;c_,n_=np.cos(t),np.sin(t);w=(wo(u) if c_>0 else wi(u))+off;x=np.sign(c_)*abs(c_)**.62*w;y=SH-.006+spring(u)+(ht(u)+off)*n_**.72;return np.array([cx(zz(u))+s_*x,y,zz(u)+(off if u>.6 else -off if u<.15 else 0)])
    def patch_(us,as_,off):
        n=len(as_);v=np.array([pt(u,a,off) for u in us for a in as_]);fc=np.array([[i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j] for i in range(len(us)-1) for j in range(n-1)]);return v,(fc if s_>0 else fc[:,::-1])
    def wts(v):
        tq=np.clip((v[:,2]-(zt-.018))/.036,0,1);tq=tq*tq*(3-2*tq);w=np.zeros((len(v),len(BN)));w[:,bi['foot.'+S]]=1-tq;w[:,bi['toe1-1.'+S]]=tq;return w
    def put_(n,v,fc,col):add(n+S,v,fc,wts(np.asarray(v,float)),'shoe',col)
    W_=(.97,.97,.95);G_=(.06,.34,.17);A7=np.linspace(0,1,33);E7=lambda a,b,n:np.linspace(a,b,n)
    ue=np.r_[0,.006,.015,E7(.03,.97,44),.985,.994,1];v_,f_=patch_(ue,A7,0);n_=len(A7);m0=v_[:n_].mean(0);m1=v_[-n_:].mean(0);m0[1]=m1[1]=SH-.008;m1[1]+=.012;o_=len(v_);v_=np.r_[v_,[m0,m1]];l_=o_-n_
    cp=[[o_,j+1,j,j] for j in range(n_-1)]+[[o_+1,l_+j,l_+j+1,l_+j+1] for j in range(n_-1)];cp=np.array(cp);f_=np.r_[f_,cp if s_>0 else cp[:,[0,2,1,1]]*1];put_('shoe',v_,f_,W_)
    put_('heeltab',*patch_(np.r_[.004,.012,E7(.03,.17,7)],E7(.05,.95,29),.0022),G_)
    put_('toecap',*patch_(np.r_[E7(.80,.93,9)],E7(.03,.97,29),.0020),(.90,.90,.87))
    for k,(a0,a1) in enumerate(((.03,.33),(.67,.97))):
        put_(f'eyestay{k}',*patch_(E7(.36,.70,14),(E7(.30,.405,5) if k==0 else E7(.595,.70,5)),.0030),W_)
        # one slanted side panel
        us,as_=E7(0,1,9),E7(0,1,9);n=9;v=np.array([pt(.30+.15*p_+.16*(1-q_),(.04+.25*q_) if k==0 else (.96-.25*q_),.0028) for p_ in us for q_ in as_]);fc=np.array([[i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j] for i in range(8) for j in range(8)]);fc=fc[:,::-1] if (s_>0)==(k==1) else fc;put_(f'side{k}',v,fc,G_)
    put_('tongue',*patch_(E7(.24,.68,16),E7(.40,.60,7),.0046),(.90,.90,.87))
    lv=[];lf=[]
    for k in range(6):
        u0=.40+.054*k
        for (ua,ub) in ((u0,u0+.012),):
            o=len(lv);nn=11
            for i in range(nn):
                a=.355+.29*i/(nn-1);p0=pt(ua,a,.0062);p1=pt(ub,a,.0062);d=(p1-p0);d/=np.linalg.norm(d)+1e-9;m_=(p0+p1)/2;up=np.array([0,1.,0])
                for j in range(6):e=2*np.pi*j/6;lv.append(m_+d*np.cos(e)*.0033+up*np.sin(e)*.0022)
            lf+=[[o+i*6+j,o+i*6+(j+1)%6,o+(i+1)*6+(j+1)%6,o+(i+1)*6+j] for i in range(nn-1) for j in range(6)]
    lf=np.array(lf);put_('lace',np.array(lv),lf if s_>0 else lf[:,::-1],(1,1,1))
    # sole: outline pushed out, straight wall, thin green line
    g=np.linspace(0,1,41);out=[(1,u) for u in g]+[(-1,u) for u in g[::-1][1:-1]];n=len(out)
    def ring(y,off,k=1.):
        r=[]
        for c_,u in out:
            w=(wo(u) if c_>0 else wi(u));e_=(1-(2*u-1)**8);r.append([cx(zz(u))+s_*c_*(w*k+off*e_),y+spring(u),zz(u)+off*np.sign(2*u-1)*abs(2*u-1)**6])
        return np.array(r)
    def band(rs,cap=False):
        v=np.concatenate(rs);fc=[[j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i] for j in range(len(rs)-1) for i in range(n)]
        if cap:o=len(v);v=np.r_[v,[rs[0].mean(0)]];fc+=[[o,(i+1)%n,i,i] for i in range(n)]
        fc=np.array(fc);return v,(fc[:,::-1] if s_>0 else fc)
    put_('sole',*band([ring(.0,-.003),ring(.003,.003),ring(.012,.0055),ring(.024,.0055),ring(.031,.0035),ring(.0325,-.004)],True),(.99,.98,.95));put_('line',*band([ring(.0135,.0062),ring(.0175,.0062)]),G_)
    # padded collar and sock so there is no hole at the ankle
    cz=H['foot.'+S][2];cv_=[];nk_=28
    for i in range(nk_):
        t=2*np.pi*i/nk_
        for j in range(8):e=2*np.pi*j/8;rr=.0065*np.cos(e);cv_.append([cx(cz)+np.sin(t)*(.034+rr),.112+.008*-np.cos(t)+.0065*np.sin(e),cz-.004+np.cos(t)*(.046+rr)])
    cf_=np.array([[i*8+j,i*8+(j+1)%8,((i+1)%nk_)*8+(j+1)%8,((i+1)%nk_)*8+j] for i in range(nk_) for j in range(8)]);add('collar_'+S,cv_,cf_,np.eye(len(BN))[[bi['foot.'+S]]*len(cv_)],'shoe',(.90,.90,.87))
    sv=[];
    for y,r_ in((.09,.040),(.12,.036),(.17,.035)):
        for i in range(20):t=2*np.pi*i/20;sv.append([cx(cz)+np.sin(t)*r_*.95,y,cz-.004+np.cos(t)*r_*1.15])
    sf=np.array([[j*20+i,j*20+(i+1)%20,(j+1)*20+(i+1)%20,(j+1)*20+i] for j in range(2) for i in range(20)]);sw_=np.zeros((60,len(BN)));sw_[:20,bi['foot.'+S]]=1;sw_[20:40,bi['foot.'+S]]=.5;sw_[20:40,bi['lowerleg01.'+S]]=.5;sw_[40:,bi['lowerleg01.'+S]]=1;add('sock'+S,sv,sf,sw_,'shoe',(.93,.93,.92))
for S in'LR':sneaker(S)
# ---- head and hands
headw=W2[:,bi['head']]+W2[:,bi['neck01']];handw=W2[:,[i for i,n in enumerate(BN) if n.startswith(('wrist','finger'))]].sum(1)
keep=((headw[Fb].min(1)>.25)&(V[Fb][:,:,1].min(1)>nk[1]-.03))|((tw(V[Fb].mean(1))>.93)&(np.abs(V[Fb].mean(1)[:,0])>.25)&(V[Fb].mean(1)[:,1]>.5))|(handw[Fb].min(1)>.9)
sk_=[]
eyeC={s:V[np.unique(F[G==f'helper-{s}-eye'])] for s in'lr'};EC={s:(e.min(0)+e.max(0))/2 for s,e in eyeC.items()};ER=np.linalg.norm(eyeC['l']-EC['l'],axis=1).max();print('eye',EC['l'],ER)
def tm(p):
    i,d=tgt(p);m=np.zeros(len(V));m[i]=np.linalg.norm(d,axis=1);return m/max(m.max(),1e-9)
lipU,lipL=tm('mouth/mouth-upperlip-volume-incr'),tm('mouth/mouth-lowerlip-volume-incr')
# texture by position
SZ=2048;pos=np.zeros((SZ,SZ,3),np.float32);nn=np.zeros((SZ,SZ,3),np.float32);msk=np.zeros((SZ,SZ),bool);aux=np.zeros((SZ,SZ,4),np.float32);dep=np.full((SZ,SZ),-1.,np.float32)
eyd=np.minimum(np.linalg.norm(V-EC['l'],axis=1),np.linalg.norm(V-EC['r'],axis=1))
at=np.c_[lipU,lipL,eyd,handw]
kf=Fb[keep]
hc=np.array([0,EC['l'][1]-.012,EC['l'][2]-.08]);ishand=handw[kf].mean(1)>.5;UVn=[];kt=np.zeros_like(kf);key={}
def uvp(v,hd_,ref):
    q=V[v]
    if hd_:
        lo=V[np.where(handw>.5)[0]];return (.02+.4*(q[2]-lo[:,2].min())/np.ptp(lo[:,2])+(.5 if q[0]<0 else 0),.005+.1*(q[1]-lo[:,1].min())/np.ptp(lo[:,1]))
    d=q-hc;a=math.atan2(d[0],d[2]);e=math.atan2(d[1],math.hypot(d[0],d[2]))
    if ref is not None:a+=2*math.pi*round((ref-a)/(2*math.pi))
    return (.5+a/(2*math.pi)*.94,.14+.86*(e+1.35)/(1.35+math.pi/2))
for fi,f in enumerate(kf):
    qm=V[f].mean(0)-hc;ref=math.atan2(qm[0],qm[2])
    for k,v in enumerate(f):
        u_=uvp(v,ishand[fi],ref);kk=(int(v),round(u_[0],5),round(u_[1],5))
        if kk not in key:key[kk]=len(UVn);UVn.append(u_)
        kt[fi,k]=key[kk]
TX=np.array(UVn)
for a,b in(((0,1,2),(0,1,2)),((0,2,3),(0,2,3))):
    for f,t in zip(kf[:,a],kt[:,b]):
        q=TX[t]*[SZ,SZ];x0,y0=np.floor(q.min(0)).astype(int)-1;x1,y1=np.ceil(q.max(0)).astype(int)+2;X,Y=np.meshgrid(np.arange(x0,x1)+.5,np.arange(y0,y1)+.5);d=(q[1,1]-q[2,1])*(q[0,0]-q[2,0])+(q[2,0]-q[1,0])*(q[0,1]-q[2,1])
        if abs(d)<1e-9:continue
        l0=((q[1,1]-q[2,1])*(X-q[2,0])+(q[2,0]-q[1,0])*(Y-q[2,1]))/d;l1=((q[2,1]-q[0,1])*(X-q[2,0])+(q[0,0]-q[2,0])*(Y-q[2,1]))/d;l2=1-l0-l1;e=-.6/max(1,abs(d)**.5);ins=(l0>=e)&(l1>=e)&(l2>=e)
        if not ins.any():continue
        yy=(SZ-1-np.floor(Y[ins])).astype(int).clip(0,SZ-1);xx=np.floor(X[ins]).astype(int).clip(0,SZ-1);L=np.c_[l0[ins],l1[ins],l2[ins]];P_=L@V[f];dd=np.linalg.norm(P_-hc,axis=1);ok=dd>dep[yy,xx];yy,xx,L,P_,dd=yy[ok],xx[ok],L[ok],P_[ok],dd[ok];dep[yy,xx]=dd;pos[yy,xx]=P_;nn[yy,xx]=L@Nm[f];aux[yy,xx]=L@at[f];msk[yy,xx]=1
p=pos.reshape(-1,3);X,Y,Zz=p.T;nx,ny,nz=nn.reshape(-1,3).T;lu,ll,ed,hd=aux.reshape(-1,4).T;ey=EC['l'][1];ex=EC['l'][0];ez=EC['l'][2];ax=np.abs(X)
def sm(a,b,x):t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
rng=np.random.default_rng(4)
def noise(sc,o=0):
    q=p*sc+o;i=np.floor(q).astype(int);fr=q-i;fr=fr*fr*(3-2*fr);h=lambda a,b,c_:((np.sin(a*127.1+b*311.7+c_*74.7)*43758.5453)%1);v=0
    for a in(0,1):
        for b_ in(0,1):
            for c_ in(0,1):v=v+h(i[:,0]+a,i[:,1]+b_,i[:,2]+c_)*(fr[:,0] if a else 1-fr[:,0])*(fr[:,1] if b_ else 1-fr[:,1])*(fr[:,2] if c_ else 1-fr[:,2])
    return v
base=np.array([.250,.126,.072]);C=np.ones((len(p),3))*base;C*=(.93+.12*noise(60)+.05*(noise(420)-.5))[:,None]
mouth=V[np.argsort(-(lipU+lipL))[:40]].mean(0);print('mouth',mouth);my=mouth[1]
warm=np.exp(-(((ax-.043)/.02)**2+((Y-(ey-.035))/.018)**2))*(Zz>ez-.02);C*=1+warm[:,None]*np.array([.14,-.01,-.03])
nose=np.exp(-((ax/.02)**2+((Y-(ey-.038))/.018)**2))*(Zz>ez);C*=1+nose[:,None]*np.array([.1,-.02,-.04])
lp=np.clip(np.maximum(sm(.28,.6,lu),sm(.28,.6,ll)),0,1);lc=np.where((ll>lu)[:,None],np.array([.30,.115,.09]),np.array([.17,.07,.055]));C=C*(1-lp[:,None])+lc*lp[:,None]
C*=(1-.6*(1-sm(ER*.985,ER*1.07,ed))*(hd<.1))[:,None]
C*=(1-.2*np.exp(-(((ax-ex)/.022)**2+((Y-(ey-.012))/.007)**2))*(Zz>ez-.01))[:,None]
face=(Zz>ez-.03)&(hd<.1);dk=np.array([.010,.006,.005])
def ink(a):
    global C;a=np.clip(a,0,1)[:,None];C=C*(1-a)+dk*a
# brows
u=(ax-.014)/(.060-.014);bc_=ey+.0235+.0055*np.sin(np.clip(u,0,1)*2.3)-.0075*np.clip(u-.62,0,1)*1.6;th=.0056*(1-.62*sm(.45,1,u))*sm(-.05,.12,u);st=.5+.5*np.sin((X*np.sign(X)*900+Y*1500));ink(face*(u>-.05)*(u<1.02)*(1-sm(th*.55,th*1.15,np.abs(Y-bc_)))*(.8+.2*st)*1.0)
# goatee and mustache
chin=V[ub][(np.abs(V[ub][:,0])<.004)&(V[ub][:,2]>ez-.01)&(V[ub][:,1]>my-.075)][:,1].min();gr=.55+.45*noise(900);w=.021+.012*np.clip((my-Y)/.04,0,1);g=sm(my-.010,my-.0165,Y)*0
under=my-.0135;ch=(1-sm(w*.6,w*1.25,ax))*(1-sm(under-.006,under+.001,Y))*sm(-.012,.014,Zz-(ez-.03));ink(ch*(hd<.1)*.84*gr**.5*sm(my-.078,my-.062,Y))
soul=(1-sm(.006,.010,ax))*(1-sm(.0,.004,np.abs(Y-(my-.0125))-.004));ink(soul*face*.8)
mu=my+.0125;mt=(1-sm(.0028,.0062,np.abs(Y-(mu+.0035-.25*np.clip(ax-.012,0,1)))))*sm(.0015,.006,ax)*(1-sm(.026,.032,ax));ink(mt*face*(1-lp)*.85*gr**.4)
side=(1-sm(.0015,.0075,np.abs(ax-.0285-.12*np.clip(my-Y,0,.02))))*(1-sm(my+.002,my+.013,Y))*sm(my-.034,my-.016,Y);ink(side*face*(1-lp)*.6*gr**.6)
# hair: sharp line up in front, faded sides
earz=ez-.085;hl=ey+.066;front=sm(hl-.0012,hl+.0012,Y+.06*np.clip(ax-.035,0,1)*0);sidez=earz+.046
temple=np.where(Zz>sidez,front*(ax<.064)+(ax>=.064)*sm(-.0012,.0012,Y-(hl-.0))*1,1.)
hair=np.where(Zz>sidez,temple,sm(-.0012,.0012,sidez-Zz)*0+1)
bot=np.where(Zz>earz+.018,ey-.024,ey-.075+.092*sm(earz-.034,earz-.012,Zz));dens=sm(0,1,(Y-(ey-.03))/.066)**.8;dens=np.where(Zz>sidez,1,dens);hair=hair*sm(bot-.001,bot+np.where(Zz>earz+.018,.02,.007),Y)*(hd<.1);skull=(Zz<sidez)|(Y>hl-.01)
ink(hair*skull*np.clip(dens*1.05,.0,1)*(.86+.14*noise(1300)))
C=np.clip(C,0,1)
im=(np.where(C<=.0031308,C*12.92,1.055*C**(1/2.4)-.055)*255).astype(np.uint8).reshape(SZ,SZ,3)
from scipy import ndimage as nd
ix_=nd.distance_transform_edt(~msk,return_distances=False,return_indices=True);im=im[ix_[0],ix_[1]];Image.fromarray(im).save('skin.png')
uk,inv=np.unique(np.c_[kf.ravel(),kt.ravel()],axis=0,return_inverse=True);inv=inv.reshape(-1,4);add('skin',V[uk[:,0]],inv,W2[uk[:,0]],'skin',uv=TX[uk[:,1]],nrm=Nm[uk[:,0]])
def dl(l):
    o=np.zeros((len(V),3))
    for n_,w_ in l:
        i_,d_=tgt('expression/units/african/'+n_);o[i_]+=d_*w_/10
    return o
MO=[('blink',dl([('eye-left-closure',1),('eye-right-closure',1)])),('smile',dl([('mouth-corner-puller',1),('mouth-retraction',.25)])),('open',dl([('mouth-open',1)])),('oo',dl([('mouth-pursing',.8),('mouth-protusion',.4)])),('up',dl([('eyebrows-left-up',1),('eyebrows-right-up',1)])),('down',dl([('eyebrows-left-down',1),('eyebrows-right-down',1)]))]
M[-1]['x']=[d_[uk[:,0]] for _,d_ in MO]
tu=V[np.unique(F[G=='helper-upper-teeth'])];zf=tu[:,2].max()+.0045;tv=[];tc=[];nx_=25
for j,y_ in enumerate((mouth[1]-.0065,mouth[1]-.001,mouth[1]+.006)):
    for i_ in range(nx_):
        x_=-.0225+.045*i_/(nx_-1);tv.append([x_,y_+(.0012*abs(x_)/.0225 if j==0 else 0),zf-.0015*(j==0)-30*x_*x_]);tc.append(np.array((.93,.9,.84))*(.72 if i_%3==0 else 1)*(1-.45*(abs(x_)/.0225)**3))
tf=np.array([[j*nx_+i_,j*nx_+i_+1,(j+1)*nx_+i_+1,(j+1)*nx_+i_] for j in range(2) for i_ in range(nx_-1)])
add('teeth',tv,tf,np.eye(len(BN))[[bi['head']]*len(tv)],'teeth',np.array(tc),nrm=np.tile([0,0,1.],(len(tv),1)));M[-1]['x']=[np.zeros((len(tv),3)) for _ in MO]
# hair cap
def sub4(P,f,ats):
    f=np.asarray(f);e=np.sort(np.r_[f[:,[0,1]],f[:,[1,2]],f[:,[2,3]],f[:,[3,0]]],1);ue,iv=np.unique(e,axis=0,return_inverse=True);iv=iv.ravel();n=len(P);m=len(f);E_=n+iv.reshape(4,m);c_=n+len(ue)+np.arange(m)
    g=lambda A:np.r_[A,(A[ue[:,0]]+A[ue[:,1]])/2,A[f].mean(1)]
    q=np.r_[np.c_[f[:,0],E_[0],c_,E_[3]],np.c_[f[:,1],E_[1],c_,E_[0]],np.c_[f[:,2],E_[2],c_,E_[1]],np.c_[f[:,3],E_[3],c_,E_[2]]]
    return g(P),q,[g(A) for A in ats]
hf0=Fb[(headw[Fb].min(1)>.5)&(V[Fb][:,:,1].max(1)>ey+.03)];uq,iv=np.unique(hf0,return_inverse=True);iv=iv.reshape(-1,4);P=V[uq];AT=[Nm[uq],W2[uq]]
for _ in range(2):P,iv,AT=sub4(P,iv,AT)
Nh=AT[0]/np.linalg.norm(AT[0],axis=1,keepdims=True)
P=P+0;Yv,Zv,axv=P[:,1],P[:,2],np.abs(P[:,0]);lo=np.where(Zv>sidez,hl,np.minimum(ey+.047+.0*Zv,hl)) ;rampz=np.clip((sidez+.012-Zv)/.02,0,1);lo=hl*(1-rampz)+(ey+.046)*rampz
inn=Yv-lo;kf2=(inn[iv].min(1)>0)
lift=np.clip(inn/.022,0,1)**.6;frontk=np.clip((Zv-sidez)/.01,0,1);top=np.clip((Yv-(ey+.055))/.04,0,1);amt=.0008+lift*(.0035+.0095*top)
P=P+Nh*amt[:,None];ff=iv[kf2];uq2,iv2=np.unique(ff,return_inverse=True);add('hair',P[uq2],iv2.reshape(-1,4),AT[1][uq2],'hair',(1,1,1))
# eyes
ob=D+'eyes/high-poly/high-poly';vs=[];ts=[];ef=[];et=[]
for l in open(ob+'.obj'):
    q=l.split()
    if not q:continue
    if q[0]=='v':vs.append(1)
    elif q[0]=='vt':ts.append([float(x) for x in q[1:3]])
    elif q[0]=='f':a=[x.split('/') for x in q[1:]];a=(a+[a[-1]])[:4];ef.append([int(x[0])-1 for x in a]);et.append([int(x[1])-1 for x in a])
sc=[1,1,1];rows=[];on=False
for l in open(ob+'.mhclo'):
    q=l.split()
    if not q:continue
    if q[0] in('x_scale','y_scale','z_scale'):k='xyz'.index(q[0][0]);sc[k]=abs(V[int(q[1])][k]-V[int(q[2])][k])/float(q[3])
    elif q[0]=='verts':on=True
    elif on:
        if q[0].lstrip('-').isdigit():rows.append(q)
        else:on=False
EP=[]
for q in rows:
    if len(q)==1:EP.append(V[int(q[0])]);continue
    i=[int(x) for x in q[:3]];w=[float(x) for x in q[3:6]];d=[float(x) for x in q[6:9]] if len(q)>=9 else [0,0,0];EP.append(sum(V[a]*b_ for a,b_ in zip(i,w))+np.array(d)*sc)
EP=np.array(EP);ts=np.array(ts);ef=np.array(ef);et=np.array(et);uvm=ts[et].mean(1);gd=~((uvm[:,0]>.86)&(uvm[:,1]<.14));print('eye faces',gd.sum(),len(gd));ef=ef[gd];et=et[gd];uk,inv=np.unique(np.c_[ef.ravel(),et.ravel()],axis=0,return_inverse=True);inv=inv.reshape(-1,4);add('eyes',EP[uk[:,0]],inv,np.eye(len(BN))[[bi['head']]*len(uk)],'eye',uv=ts[uk[:,1]],nrm=norms(EP,ef)[uk[:,0]])
# ---- loose parts get their own swing bones
for m in M:
    P_=m['P']
    if m['n'] in('strL','strR'):t_=np.clip((P_[:,1].max()-.02-P_[:,1])/(np.ptp(P_[:,1])-.02),0,1);m['W']=swing(m['W'],t_**.7,'sw_'+m['n'])
    if m['n']=='chain':t_=(P_[:,1].max()-P_[:,1])/.15;m['W']=swing(m['W'],np.clip((t_-.12)/.75,0,1)*.94,'sw_chain')
    if m['n'] in('hoodie','hem','pocket'):m['W']=swing(m['W'],np.clip((hem+.2-P_[:,1])/.2,0,1)*.5*(np.abs(P_[:,0])<.26),'sw_hem')
# ---- shade in the creases
aP=[];aT=[];o=0
for m in M:
    if m['m'] in('print',):continue
    aP.append(m['P']);aT.append(m['T']+o);o+=len(m['P'])
bv=BVHTree.FromPolygons(np.concatenate(aP).tolist(),np.concatenate(aT).tolist());ds=[]
for i in range(40):
    y=1-2*(i+.5)/40;q=math.pi*(1+5**.5)*i;s=math.sqrt(1-y*y);ds.append((s*math.cos(q),y,s*math.sin(q)))
DS=np.array(ds);nt=0
for m in M:
    f4=np.c_[m['T'],m['T'][:,2]];n_=m['N'] if m['N'] is not None else norms(m['P'],f4);m['N']=n_;ao=np.ones(len(m['P']))
    for i,(p_,q) in enumerate(zip(m['P'],n_)):
        cs=DS@q;hit=0;tot=0
        for d,cc in zip(DS,cs):
            if cc<=.1:continue
            wg=cc*(.65+.35*d[1]);tot+=wg;h=bv.ray_cast(Vector(p_+q*.004),Vector(d),.22)
            if h[0]:hit+=wg*(1-h[3]/.22)**.7
        ao[i]=1-hit/max(tot,1e-6)
    if m['m']=='teeth':ao[:]=1
    if m['m'] in('hood','jean'):ao=smooth(ao[:,None],f4,1)[:,0]
    m['c']=np.c_[m['c'],ao];nt+=len(m['T'])
print('tris',nt)
# merge by material, pack
mats={};
for m in M:mats.setdefault(m['m'],[]).append(m)
buf=bytearray();hdr={'morphs':[n_ for n_,_ in MO],'ax':{S:((H[f'finger5-1.{S}']-H[f'finger2-1.{S}'])*(1 if S=='L' else -1)).tolist() for S in 'LR'},'bones':[{'n':n,'p':PAR[i],'h':H[n].tolist()} for i,n in enumerate(BN)],'meshes':[]}
def put(a):
    while len(buf)%4:buf.append(0)
    o=len(buf);buf.extend(a.tobytes());return[o,a.size]
for k,l in mats.items():
    o=0;I=[]
    for m in l:I.append(m['T']+o);o+=len(m['P'])
    P=np.concatenate([m['P'] for m in l]);Nn=np.concatenate([m['N'] for m in l]);Cc=np.concatenate([m['c'] for m in l]);Ww=np.concatenate([m['W'] for m in l]);UV=np.concatenate([m['uv'] if m['uv'] is not None else np.zeros((len(m['P']),2)) for m in l]);T_=np.concatenate(I);sg=np.argsort(-Ww,1)[:,:4];sw=np.take_along_axis(Ww,sg,1);sw/=sw.sum(1,keepdims=True)
    hdr['meshes'].append({'m':k,'p':put(P.astype('f4')),'n':put((Nn*32767).clip(-32767,32767).astype('i2')),'c':put((Cc*255).clip(0,255).astype('u1')),'u':put(UV.astype('f4')),'j':put(sg.astype('u1')),'w':put((sw*65535).astype('u2')),'i':put(T_.astype('u4').ravel()),**({'x':[put((np.concatenate([m['x'][q_] for m in l])/.03*32767).clip(-32767,32767).astype('i2')) for q_ in range(len(MO))]} if 'x' in l[0] else {})});print(k,len(P),len(T_))
open('tank.bin','wb').write(buf);json.dump(hdr,open('tank.json','w'));Image.open('skin.png').save('skin.webp',quality=86)
Image.open(D+'eyes/materials/brown_eye.png').convert('RGB').resize((512,512)).save('eye.webp',quality=88);print(len(buf))
