# Builds and renders the keys and desks. Needs Python 3.13 and `pip install bpy` (Blender as a Python package).
# python keys.py laptop 1050 36 /full/path/laptop.png   Other scenes: hook, cap, accounts, owner, off, list, back, desk1, desk2
import os,sys; _d=os.path.dirname(os.path.abspath(__file__)); exec(open(_d+'/lib.py').read()); exec(open(_d+'/plant.py').read())
a=sys.argv; mode,px,spp,out=a[1],int(a[2]),int(a[3]),a[4]
GREEN='#0d7a55'; CORAL='#ff6b4a'; BUT='#ffd23f'; SKY='#8fd3ff'; PINK='#ffa9c6'; WHITE='#ffffff'; NAVY='#17324a'; LIL='#c5b3ff'
BRASS=mat('#e8b64c',.22,.9); STEEL=mat('#dfe6ea',.2,.95)
def fdisc(x,y,z,r,d,m,bev=.03,v=96): o=cyl(x,y,z,r,d,m,bev=bev,rot=(math.pi/2,0,0),v=v); o.location=(x,y,z); return o
def torus(x,y,z,R,r,m,rot=(math.pi/2,0,0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,location=(x,y,z),rotation=rot,major_segments=96,minor_segments=24); return fin(bpy.context.object,m)
def group(fn,pivot,ang,yaw=0):
    before=set(bpy.data.objects); fn(); new=[o for o in bpy.data.objects if o not in before]
    e=bpy.data.objects.new('e',None); C.objects.link(e); e.location=pivot; bpy.context.view_layer.update()
    for o in new:
        if o.parent is None: o.parent=e; o.matrix_parent_inverse=e.matrix_world.inverted()
    e.rotation_euler=(0,ang,yaw)
def catcher(rot,loc):
    bpy.ops.mesh.primitive_plane_add(size=80,location=loc,rotation=rot); g=bpy.context.object; g.is_shadow_catcher=True; g.data.materials.append(mat('#ffffff',.9))
def key(col,cut):
    y=-.44
    def f():
        o=fdisc(0,y,-1.12,.5,.17,mat(col,.32,0,0,.5),0)
        h=cyl(0,y,-.79,.125,1,mat(col,.32,0,0,.5),bev=0,rot=(math.pi/2,0,0)); h.location=(0,y,-.79); m=o.modifiers.new('h','BOOLEAN'); m.object=h; m.operation='DIFFERENCE'; h.hide_render=True; h.display_type='WIRE'
        b=o.modifiers.new('bb','BEVEL'); b.width=.045; b.segments=4; b.limit_method='ANGLE'; b.angle_limit=.6
        fdisc(0,y-.075,-1.24,.24,.05,mat(col,.32,0,0,.5),.02)
        box(-.17,y-.075,-1.74,.34,.15,.17,BRASS,.03); box(-.125,y-.045,-2.95,.25,.09,1.3,BRASS,.03)
        for i,w in enumerate(cut): box(.1,y-.045,-2.86+i*.17,w,.09,.13,BRASS,.02)
        box(-.035,y-.052,-2.75,.05,.02,1.0,mat('#b9862c',.35,.8),.005)
    return f
def charm(k):
    y=-.72
    def f():
        tube([(0,-.5,-.56),(0,y+.05,-.8),(0,y+.05,-1.02)],.022,STEEL)
        z=-1.38
        if k=='laptop':
            box(-.42,y-.03,z-.2,.84,.07,.56,NAVY,.05); box(-.36,y-.045,z-.14,.72,.02,.44,mat(SKY,.3,0,.9),.01); box(-.48,y-.36,z-.29,.96,.42,.07,STEEL,.03); box(-.38,y-.28,z-.225,.76,.2,.012,NAVY,.005)
        if k=='accounts':
            box(-.46,y-.1,z-.2,.92,.2,.6,WHITE,.12); o=cyl(-.2,y,z-.36,.12,.24,WHITE,r2=.01,bev=0); o.rotation_euler=(math.pi,0,0); o.location=(-.2,y,z-.27)
            for i in range(3): sph(-.23+i*.23,y-.12,z+.1,.07,CORAL,(1,.5,1))
        if k=='owner':
            sph(0,y,z+.13,.235,mat('#f2b48c',.6)); sph(0,y+.02,z+.22,.245,mat('#4a2c20',.7),(1,.95,.8)); sph(0,y,z+.1,.222,mat('#f2b48c',.6),(1,1.12,1))
            o=sph(0,y+.02,z-.4,.4,CORAL,(1.02,.62,.8)); sph(-.07,y-.245,z+.12,.026,NAVY); sph(.09,y-.245,z+.12,.026,NAVY)
        if k=='off':
            fdisc(0,y,z,.44,.2,WHITE,.05); fdisc(0,y-.1,z,.35,.06,CORAL,.02)
            tube([(.17*math.cos(t),y-.15,z+.17*math.sin(t)) for t in [math.radians(125+i*290/24) for i in range(25)]],.034,WHITE); tube([(0,y-.15,z+.03),(0,y-.15,z+.24)],.034,WHITE,poly=True)
        if k=='list':
            box(-.36,y-.05,z-.5,.72,.1,.94,'#c98d4b',.05); box(-.29,y-.075,z-.43,.58,.03,.76,WHITE,.01); box(-.14,y-.1,z+.34,.28,.1,.14,STEEL,.03)
            for i in range(4): box(-.22,y-.09,z+.17-i*.16,.09,.02,.09,(GREEN,GREEN,GREEN,CORAL)[i],.01); box(-.08,y-.09,z+.195-i*.16,.3-(i%2)*.08,.015,.04,'#aab4ba',.005)
        if k=='back':
            box(-.42,y-.24,z-.36,.84,.5,.62,'#d9a066',.02); box(-.09,y-.25,z-.355,.18,.52,.625,'#f3dcb8',.005); box(.14,y-.255,z-.28,.2,.015,.14,WHITE,.004)
    return f
K={'laptop':(BUT,(.2,.12,.24,.1)),'accounts':(CORAL,(.12,.24,.1,.2)),'owner':(PINK,(.24,.1,.2,.16)),'off':(SKY,(.1,.22,.14,.24)),'list':(LIL,(.2,.22,.08,.18)),'back':(WHITE,(.16,.1,.24,.12))}
wall=True; cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); C.objects.link(co); S.camera=co
def area(loc,to,e,sz,col=(1,1,1)):
    l=bpy.data.lights.new('a','AREA'); l.energy=e; l.size=sz; l.color=col; o=bpy.data.objects.new('a',l); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); C.objects.link(o)
if not mode.startswith('desk'):
    if mode in('hook','demo'):
        fdisc(0,-.05,0,.46,.1,mat(WHITE,.4,0,0,.3),.04); o=cyl(0,-.35,0,.085,.62,WHITE,bev=0,rot=(math.pi/2,0,0)); o.location=(0,-.38,0)
    if mode in('hook','cap','demo'): fdisc(0,-.72,0,.17,.12,mat(WHITE,.4,0,0,.3),.05)
    if mode in K or mode=='demo':
        k='off' if mode=='demo' else mode; col,cut=K[k]
        torus(0,-.44,-.27,.36,.038,STEEL,(math.pi/2,0,.25)); group(key(col,cut),(0,-.44,-.6),math.radians(13)); group(charm(k),(0,-.5,-.56),math.radians(-21))
    if mode!='cap': catcher((math.pi/2,0,0),(0,0,0))
    cam.type='ORTHO'; cam.ortho_scale=4.4; az,el=math.radians(9),math.radians(12); tgt=Vector((0,-.4,-1.35)); d=30
    S.render.resolution_x=round(px*.96); S.render.resolution_y=px
    area((-3.2,-6,5),(0,0,-1),620,1.6,(1,.95,.88)); area((5,-6,1),(0,0,-1),130,4,(.85,.92,1)); amb=.75
else:
    last=mode=='desk2'
    cyl(0,.1,0,2.75,.05,'#ffffff' if last else '#ffffff',bev=.02,v=128); cyl(0,.1,.03,2.5,.05,'#f2694b' if last else '#2f9d74',bev=.02,v=128)
    wood='#e2a868'
    box(-1.75,-.55,1.42,3.5,1.45,.1,WHITE,.04)
    for x,y in((-1.62,-.42),(1.5,-.42),(-1.62,.72),(1.5,.72)): box(x,y,.06,.12,.12,1.37,wood,.03)
    box(.75,-.4,.92,.8,1.15,.5,WHITE,.03); box(.79,-.43,1.19,.72,.04,.19,'#eef1f2',.01); box(.79,-.43,.95,.72,.04,.19,'#eef1f2',.01); sph(1.15,-.45,1.285,.03,BUT); sph(1.15,-.45,1.045,.03,BUT)
    # laptop, still on both days
    box(-.62,-.32,1.52,1.1,.72,.05,'#cfd6da',.02); box(-.52,-.02,1.572,.9,.3,.008,'#3a444b',.003); box(-.2,-.27,1.572,.3,.2,.006,'#b9c2c7',.003)
    sc=box(-.62,.42,1.56,1.1,.05,.74,'#3a444b',.03,rot=(-.18,0,0)); sc.location=(-.07,.47,1.93)
    s2=box(-.57,.4,1.6,1.0,.012,.64,mat('#ffb49e' if last else '#c9f0da',.3,0,1.25),.0,rot=(-.18,0,0)); s2.location=(-.07,.438,1.935)
    if last:
        t=box(-.2,.38,1.9,.26,.015,.2,mat(CORAL,.4,0,.4),.02,rot=(-.18,0,0)); t.location=(-.07,.425,1.88); tube([(-.16,.415,1.96),(-.16,.40,2.05),(-.07,.39,2.1),(.02,.40,2.05),(.02,.402,2.02)],.016,CORAL)
    else:
        for i,(w,c) in enumerate(((.5,GREEN),(.34,'#7ccaa4'),(.42,'#7ccaa4'))): t=box(0,0,0,w,.012,.06,mat(c,.4,0,.3),.01,rot=(-.18,0,0)); t.location=(-.07,.43-i*.024,2.08-i*.13)
    # chair
    def chair():
        cyl(0,-1.3,.08,.45,.05,NAVY); cyl(0,-1.3,.12,.05,.66,NAVY); box(-.45,-1.72,.76,.9,.84,.15,BUT,.07); box(-.42,-1.86,.98,.84,.14,.84,BUT,.07); cyl(0,-1.79,.8,.04,.3,NAVY)
    group(chair,(0,-1.3,0),0,math.radians(152 if not last else 215))
    if last:
        for o in [o for o in bpy.data.objects if o.name=='e' or o.type=='EMPTY']: o.location=(-1.35,-1.15,0)
    else:
        for o in [o for o in bpy.data.objects if o.type=='EMPTY']: o.location=(-.35,-1.25,0)
    def lamp(x,y,z,on=True):
        cyl(x,y,z,.17,.04,NAVY); tube([(x,y,z),(x,y,z+.62),(x-.28,y-.1,z+.86)],.02,NAVY); cyl(x-.34,y-.12,z+.66,.19,.2,CORAL if not last else NAVY,r2=.07,bev=.01)
        if on: sph(x-.34,y-.12,z+.67,.07,mat('#fff0cf',.4,0,12)); light(x-.34,y-.12,z+.55,9)
    if not last:
        lamp(1.45,.55,1.52); leafplant(-1.4,.55,1.52,1.15,CORAL,10)
        cyl(.82,-.1,1.52,.11,.2,BUT); torus(.95,-.1,1.62,.07,.02,BUT,(math.pi/2,0,0)); 
        # welcome note, badge
        box(.95,.15,1.52,.44,.04,.36,WHITE,.02,rot=(-.2,0,.1)); sph(1.17,.125,1.7,.08,CORAL,(1,.3,1))
        box(-1.25,-.3,1.525,.3,.44,.03,WHITE,.03,rot=(0,0,.25)); box(-1.19,-.1,1.553,.17,.16,.01,'#5cc79a',.01,rot=(0,0,.25)); tube([(-1.15,.12,1.54),(-1.42,.2,1.53),(-1.5,-.1,1.53),(-1.3,-.42,1.53),(-1.05,-.4,1.53),(-.95,-.1,1.53),(-1.12,.12,1.54)],.022,GREEN)
        # balloons
        for x,y,z,c in((1.95,.75,3.35,CORAL),(2.3,.55,2.95,BUT),(1.65,.6,2.85,'#8fd3ff')): sph(x,y,z,.3,mat(c,.2,0,0,.8),(1,1,1.2)); cyl(x,y,z-.42,.05,.07,c,r2=.01); tube([(x,y,z-.4),(x*.98,y,z-.9),(1.95,.62,.12)],.008,WHITE)
        cyl(1.95,.62,.06,.12,.1,NAVY)
        # shipped box on the floor
        box(1.5,-1.55,.08,.85,.62,.3,'#d9a066',.02,rot=(0,0,.35)); box(1.86,-1.56,.083,.13,.635,.303,'#f3dcb8',.004,rot=(0,0,.35))
    else:
        # moving box with their things
        def mb():
            x,y,z=.95,-1.62,.08; w,d,h,t=1.15,.9,.72,.05; c='#d9a066'
            box(x,y,z,w,d,t,c,.005); box(x,y,z,w,t,h,c,.005); box(x,y+d-t,z,w,t,h,c,.005); box(x,y,z,t,d,h,c,.005); box(x+w-t,y,z,t,d,h,c,.005)
            o=box(x,y-.32,z+h-.02,w,.34,.03,'#e3b27c',.005,rot=(.5,0,0)); o=box(x+w-.02,y,z+h-.02,.34,d,.03,'#e3b27c',.005,rot=(0,.5,0)); box(x+.35,y-.012,z+.25,.42,.02,.16,WHITE,.004)
            leafplant(x+.32,y+.5,z+.35,1.25,CORAL,10); box(x+.62,y+.35,z+.3,.4,.05,.66,WHITE,.02,rot=(-.15,.15,0)); box(x+.66,y+.335,z+.4,.32,.02,.48,SKY,.0,rot=(-.15,.15,0)); cyl(x+.88,y+.2,z+.58,.1,.2,BUT)
        mb()
        # badge and key left out on the desk
        box(.62,-.42,1.525,.3,.44,.03,WHITE,.03,rot=(0,0,-.3)); box(.68,-.22,1.553,.17,.16,.01,CORAL,.01,rot=(0,0,-.3))
        torus(1.28,-.18,1.55,.13,.018,STEEL,(0,0,0)); fdisc(0,0,0,.001,.001,WHITE,0); o=cyl(1.1,-.02,1.53,.15,.05,mat(BUT,.3,0,0,.5),bev=.015); box(.98,.1,1.535,.07,.42,.035,BRASS,.01,rot=(0,0,.5)); box(.87,.34,1.535,.12,.05,.035,BRASS,.01,rot=(0,0,.5)); box(.83,.42,1.535,.1,.05,.035,BRASS,.01,rot=(0,0,.5))
    catcher((0,0,0),(0,0,0))
    cam.type='PERSP'; cam.lens=85; az,el=math.radians(22),math.radians(24); tgt=Vector((.22,-.15,1.5)); d=17.2
    S.render.resolution_x=px; S.render.resolution_y=round(px*.84)
    area((-6,-6,9),(0,0,1),1500,3,(1,.95,.88)); area((7,-7,5),(0,0,1.4),420,6,(.85,.92,1)); amb=.8
co.location=tgt+Vector((math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)))*d; co.rotation_euler=(tgt-co.location).to_track_quat('-Z','Y').to_euler()
wd=bpy.data.worlds.new('w'); S.world=wd; wd.use_nodes=True; bg=wd.node_tree.nodes.get('Background') or wd.node_tree.nodes.new('ShaderNodeBackground'); bg.inputs[0].default_value=(.88,.94,1,1); bg.inputs[1].default_value=amb
S.render.engine='CYCLES'; S.cycles.device='CPU'; S.cycles.samples=spp; S.cycles.use_adaptive_sampling=True; S.cycles.adaptive_threshold=.03; S.cycles.use_denoising=True; S.cycles.max_bounces=6; S.cycles.sample_clamp_indirect=4; S.cycles.caustics_reflective=False; S.cycles.caustics_refractive=False
S.render.film_transparent=True; S.render.image_settings.file_format='PNG'; S.render.image_settings.color_mode='RGBA'; S.view_settings.view_transform='Khronos PBR Neutral'
from bpy_extras.object_utils import world_to_camera_view as w2c
bpy.context.view_layer.update(); p=w2c(S,co,Vector((0,-.44,0))); print('PEG',round(p.x,4),round(1-p.y,4))
S.render.filepath=out; import time; t=time.time(); bpy.ops.render.render(write_still=True); print('TIME',round(time.time()-t))
