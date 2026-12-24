def leafplant(x,y,z,s=1,pot='#ffffff',n=9,col=('#2f8f5b','#45a86c','#237a4b')):
    cyl(x,y,z,.11*s,.2*s,pot,r2=.14*s,bev=.012)
    cyl(x,y,z+.19*s,.122*s,.012,'#5b3a2a',bev=0)
    for i in range(n):
        a=i/n*6.283+random.random()*.5; ln=(.34+random.random()*.26)*s; lean=.35+random.random()*.55
        bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=20,ring_count=12); o=bpy.context.object
        o.scale=(.055*s,.012*s,ln/2)
        o.rotation_euler=(lean,0,a); d=Vector((0,0,ln/2)); d.rotate(o.rotation_euler); o.location=Vector((x,y,z+.2*s))+d
        fin(o,random.choice(col))
