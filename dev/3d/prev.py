import bpy,numpy as np,sys,math
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
def mesh(n,V,F,col=(.35,.2,.13),smooth=True,vc=None):
    m=bpy.data.meshes.new(n);m.from_pydata([(v[0],-v[2],v[1]) for v in V.tolist()],[],[list(map(int,f)) for f in F]);m.update()
    if smooth:m.shade_smooth()
    o=bpy.data.objects.new(n,m);bpy.context.scene.collection.objects.link(o)
    k=bpy.data.materials.new(n);k.use_nodes=True;b=k.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=.6;m.materials.append(k);return o
def shoot(path,cams,res=(420,640),smp=12):
    from PIL import Image
    s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=smp;s.cycles.use_denoising=False;s.render.resolution_x,s.render.resolution_y=res
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.5,.55,.65,1);w.node_tree.nodes['Background'].inputs[1].default_value=.55
    l=bpy.data.lights.new('l','SUN');l.energy=3.2;l.angle=.2;lo=bpy.data.objects.new('l',l);lo.rotation_euler=(.9,0,.7);s.collection.objects.link(lo)
    c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);s.collection.objects.link(co);s.camera=co;ims=[]
    import mathutils
    for i,(pos,tg,fl) in enumerate(cams):
        co.location=pos;co.rotation_euler=(mathutils.Vector(tg)-mathutils.Vector(pos)).to_track_quat('-Z','Y').to_euler();c.lens=fl;s.render.filepath=f'/tmp/pv{i}.png';bpy.ops.render.render(write_still=True);ims.append(Image.open(f'/tmp/pv{i}.png').convert('RGB'))
    o=Image.new('RGB',(res[0]*len(ims),res[1]));[o.paste(i,(n*res[0],0)) for n,i in enumerate(ims)];o.save(path)
if __name__=='__main__':
    reset();z=np.load('tank0.npz');V=z['V']/10;V[:,1]-=V[z['F'][z['G']=='body']].reshape(-1,3)[:,1].min();G=z['G']
    mesh('b',V,z['F'][G=='body']);h=V[:,1].max()
    for g in('helper-l-eye','helper-r-eye'):mesh(g,V,z['F'][G==g],(.9,.9,.9))
    H=V[np.unique(z['F'][G=='body'])][:,1].max()
    shoot('p0.png',[((0,-5.2,1),(0,0,.95),62),((3.6,-3.6,1.1),(0,0,.95),62),((0,-1.3,H-.12),(0,0,H-.13),75),((.9,-.95,H-.1),(0,0,H-.13),75)])
