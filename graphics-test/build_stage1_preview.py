import bpy, math, os, random
from mathutils import Vector

random.seed(27)
OUT = "/tmp/stage1-preview"
os.makedirs(OUT, exist_ok=True)

# Start with a clean scene.
bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)
for datablocks in (bpy.data.materials,):
    for block in list(datablocks):
        if block.users == 0:
            datablocks.remove(block)

def mat(name, color, rough=0.82, metallic=0.0):
    m = bpy.data.materials.new(name)
    m.diffuse_color = (*color, 1)
    m.use_nodes = True
    p = m.node_tree.nodes.get("Principled BSDF")
    p.inputs["Base Color"].default_value = (*color, 1)
    p.inputs["Roughness"].default_value = rough
    p.inputs["Metallic"].default_value = metallic
    return m

asphalt = mat("Road | worn charcoal asphalt", (0.105,0.115,0.12))
concrete = mat("Concrete | warm grey", (0.43,0.42,0.38))
grass = [mat("Lawn | natural green", (0.16,0.23,0.105)), mat("Lawn | sun faded", (0.23,0.27,0.13))]
soil = mat("Planting soil", (0.19,0.12,0.075))
white = mat("Paint | aged white", (0.78,0.76,0.68))
dark = mat("Trim | deep brown", (0.095,0.075,0.06))
glass = mat("Window glass | muted blue", (0.105,0.19,0.22), 0.22, 0.12)
roofm = [mat("Roof | dark slate", (0.105,0.12,0.14)), mat("Roof | weathered brown", (0.19,0.12,0.085))]
brick = mat("Brick | muted red", (0.39,0.19,0.13))
siding = [mat("Siding | warm off-white", (0.69,0.63,0.51)), mat("Siding | faded sage", (0.32,0.39,0.31)), mat("Siding | dusty blue", (0.29,0.37,0.42))]
wood = mat("Wood | porch", (0.31,0.20,0.12))
metal = mat("Painted metal", (0.12,0.14,0.14), 0.48, 0.35)
leaf = [mat("Foliage | deep green", (0.075,0.15,0.065)), mat("Foliage | lighter green", (0.14,0.22,0.075))]
bark = mat("Tree bark", (0.20,0.13,0.075))
red = mat("Mailbox | faded red", (0.38,0.10,0.07))
yellow = mat("Warm porch light", (0.95,0.63,0.28), 0.35)

def cube(name, loc, scale, material, bevel=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    o=bpy.context.object; o.name=name; o.dimensions=scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if material: o.data.materials.append(material)
    if bevel:
        mod=o.modifiers.new("Soft edge highlights","BEVEL"); mod.width=bevel; mod.segments=2
        o.modifiers.new("Weighted corner normals","WEIGHTED_NORMAL")
    return o

def cyl(name, loc, radius, depth, material, vertices=12):
    bpy.ops.mesh.primitive_cylinder_add(vertices=vertices, radius=radius, depth=depth, location=loc)
    o=bpy.context.object; o.name=name
    if material:o.data.materials.append(material)
    return o

def sphere(name, loc, scale, material):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8, location=loc)
    o=bpy.context.object; o.name=name; o.scale=scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    o.data.materials.append(material)
    return o

def gable_roof(cx, cy, z, width, depth, rise, material, name):
    # Ridge runs along the street-facing depth axis.
    verts=[(cx-width/2,cy-depth/2,z),(cx+width/2,cy-depth/2,z),
           (cx,cy-depth/2,z+rise),(cx-width/2,cy+depth/2,z),
           (cx+width/2,cy+depth/2,z),(cx,cy+depth/2,z+rise)]
    faces=[(0,1,2),(3,5,4),(0,3,4,1),(0,2,5,3),(1,4,5,2)]
    mesh=bpy.data.meshes.new(name); mesh.from_pydata(verts,[],faces); mesh.materials.append(material)
    ob=bpy.data.objects.new(name,mesh); bpy.context.collection.objects.link(ob)
    return ob

def window(x,y,z,w=1.05,h=1.15):
    cube("Window surround",(x,y,z),(w+0.18,0.12,h+0.18),dark,0.025)
    cube("Window glass",(x,y-0.075,z),(w,0.035,h),glass,0.015)
    cube("Window centre bar",(x,y-0.10,z),(0.045,0.035,h),white)
    cube("Window crossbar",(x,y-0.10,z),(w,0.035,0.045),white)
    cube("Window sill",(x,y-0.13,z-h/2-0.07),(w+0.22,0.20,0.10),white,0.02)

def house(cx, front_y, style):
    # Each house has a different footprint, roof, facade and entry arrangement.
    if style==0:
        w,d,h=9.0,7.0,3.2; body=siding[0]; roof=roofm[0]
        cube("House 1 | main walls",(cx,front_y+d/2,1.6),(w,d,h),body,0.04)
        gable_roof(cx,front_y+d/2,3.2,w+0.55,d+0.45,2.0,roof,"House 1 | pitched roof")
        cube("House 1 | porch floor",(cx-1.8,front_y-0.8,0.18),(3.4,1.8,0.3),concrete,0.04)
        for x in (cx-3.1,cx-0.5): cube("Porch post",(x,front_y-1.35,1.45),(0.16,0.16,2.55),white,0.02)
        cube("Front door",(cx-1.8,front_y-0.035,1.1),(1.05,0.12,2.2),wood,0.025)
        for x in (cx-3.3,cx+1.5): window(x,front_y-0.07,1.9,1.15,1.2)
        cube("Chimney",(cx+2.8,front_y+d/2+0.5,4.5),(0.75,0.8,2.4),brick,0.03)
    elif style==1:
        w,d,h=10.0,8.0,3.0; body=siding[1]; roof=roofm[1]
        cube("House 2 | main walls",(cx,front_y+d/2,1.5),(w,d,h),body,0.035)
        # Low hip-like roof built as a broad roof cap with raised ridge.
        gable_roof(cx,front_y+d/2,3.0,w+0.5,d+0.45,1.25,roof,"House 2 | low roof")
        cube("House 2 | garage",(cx+2.6,front_y-0.25,1.25),(4.2,0.22,2.45),white,0.035)
        for i in range(5):
            cube("Garage panel seam",(cx+2.6,front_y-0.38,0.35+i*0.42),(4.0,0.025,0.025),concrete)
        cube("Front door",(cx-2.6,front_y-0.06,1.05),(0.95,0.13,2.1),dark,0.02)
        window(cx-2.6,front_y-0.08,2.1,1.25,0.85)
        cube("Small porch canopy",(cx-2.6,front_y-0.7,2.5),(2.3,1.25,0.16),roof,0.04)
    else:
        w,d,h=8.0,9.0,5.4; body=brick; roof=roofm[0]
        cube("House 3 | brick lower and upper",(cx,front_y+d/2,2.7),(w,d,h),body,0.035)
        cube("House 3 | upper siding",(cx,front_y+d/2,4.15),(w+0.02,d+0.02,2.5),siding[2],0.025)
        gable_roof(cx,front_y+d/2,5.4,w+0.55,d+0.5,1.75,roof,"House 3 | steep roof")
        cube("House 3 | entry porch",(cx,front_y-0.65,0.17),(3.0,1.5,0.28),wood,0.03)
        for x in (cx-1.25,cx+1.25): cube("Entry column",(x,front_y-1.1,1.45),(0.14,0.14,2.5),white,0.02)
        cube("Front door",(cx,front_y-0.06,1.1),(1.05,0.13,2.2),dark,0.02)
        window(cx-2.5,front_y-0.08,2.0,1.0,1.25)
        window(cx+2.5,front_y-0.08,2.0,1.0,1.25)
    # Fascia and roof edge details help break up the silhouettes.
    cube("Front fascia",(cx,front_y-0.16,3.05 if style!=2 else 5.2),(w+0.65,0.16,0.18),dark,0.015)
    # Foundation strip
    cube("Foundation",(cx,front_y+d/2,0.22),(w+0.18,d+0.12,0.42),concrete,0.025)
    # Walkway to sidewalk
    cube("Front path",(cx,front_y-3.0,0.12),(1.35,4.5,0.18),concrete,0.025)

# Ground and street. Houses face toward negative Y.
cube("Large terrain",(0,0,-0.42),(62,62,0.8),grass[0])
cube("Road",(0,-10,-0.015),(58,12,0.12),asphalt)
cube("Near sidewalk",(0,-3.35,0.04),(58,1.8,0.18),concrete)
cube("Far sidewalk",(0,-16.65,0.04),(58,1.8,0.18),concrete)
for x in range(-27,29,6):
    cube("Dashed road centre line",(x,-10,0.055),(3.1,0.13,0.025),white)
# Curb lips
cube("Near curb",(0,-4.25,0.12),(58,0.22,0.28),white,0.025)
cube("Far curb",(0,-15.75,0.12),(58,0.22,0.28),white,0.025)

# Three homes, deliberately different widths and forms.
house(-17, -0.5, 0)
house(0, -0.5, 1)
house(17, -0.5, 2)

# Driveways, lawn beds, fences, and varied shrubs.
for cx,w in [(-17,9),(0,10),(17,8)]:
    cube("Driveway",(cx,-2.7,0.08),(w*0.60,3.1,0.16),concrete,0.035)
    cube("Front planting bed",(cx,-0.15,0.03),(w+1.5,0.75,0.12),soil,0.04)
    for j in range(5):
        x=cx-w/2-0.7+j*(w+1.4)/4
        sphere("Low shrub",(x,-0.15,0.55+random.uniform(-0.08,0.12)),(0.55,0.38,0.52),leaf[j%2])
    # Fence sections at property edges, with gaps near driveways.
    for side in (-1,1):
        x=cx+side*(w/2+1.3)
        for y in (-0.2,1.0,2.2,3.4,4.6):
            cube("Fence post",(x,y,0.65),(0.13,0.13,1.3),white,0.015)
        cube("Fence rail",(x,2.2,0.48),(0.12,5.1,0.12),wood)
        cube("Fence rail",(x,2.2,0.92),(0.12,5.1,0.12),wood)

# Trees: trunk plus clustered irregular foliage masses.
for x,y,s in [(-25,2,1.0),(-10,5,0.85),(9,4,1.0),(26,3,0.9),(-24,-19,0.8),(22,-19,0.9)]:
    cyl("Tree trunk",(x,y,1.8*s),0.22*s,3.6*s,bark)
    for dx,dy,dz,sc in [(0,0,3.9,1.35),(-0.65,0.05,3.65,0.9),(0.55,0.12,4.15,0.95),(0.1,-0.45,4.45,0.85)]:
        sphere("Tree canopy",(x+dx*s,y+dy*s,dz*s),(sc*s,sc*s,sc*s),leaf[random.randrange(2)])

# Street lamps and small neighborhood objects.
for x in (-27,-8,11,27):
    cyl("Streetlight pole",(x,-4.0,2.5),0.075,5.0,metal)
    cube("Streetlight arm",(x+0.45,-4.0,4.85),(0.95,0.10,0.10),metal)
    cube("Streetlight head",(x+0.85,-4.0,4.75),(0.55,0.32,0.18),yellow,0.05)
for x in (-20,-3,14):
    cyl("Mailbox post",(x,-2.0,0.75),0.07,1.5,wood)
    cube("Mailbox body",(x,-2.0,1.45),(0.65,0.42,0.42),red,0.09)
for x in (-13,4,21):
    cube("Wheelie bin",(x,-1.5,0.62),(0.62,0.72,1.15),metal,0.08)
    cube("Bin lid",(x,-1.5,1.22),(0.72,0.78,0.12),dark,0.04)

# Small road wear patches, deliberately subtle.
for i in range(18):
    x=random.uniform(-27,27); y=random.uniform(-15,-5)
    cube("Asphalt repair patch",(x,y,0.052),(random.uniform(0.25,1.0),random.uniform(0.15,0.5),0.012),dark,0.01)

# Lighting and world.
world=bpy.context.scene.world
world.color=(0.18,0.18,0.18)
world.use_nodes=True
world.node_tree.nodes["Background"].inputs["Color"].default_value=(0.24,0.29,0.34,1)
world.node_tree.nodes["Background"].inputs["Strength"].default_value=0.45
bpy.ops.object.light_add(type="SUN", location=(0,-10,18))
sun=bpy.context.object; sun.name="Late afternoon sun"; sun.rotation_euler=(math.radians(28),math.radians(-22),math.radians(-25))
sun.data.energy=2.0; sun.data.angle=math.radians(18)

scene=bpy.context.scene
scene.render.engine="BLENDER_EEVEE_NEXT"
scene.eevee.taa_render_samples=32
scene.render.resolution_x=1400; scene.render.resolution_y=900; scene.render.resolution_percentage=100
scene.view_settings.view_transform="AgX"
scene.render.image_settings.file_format="PNG"

def camera(name, loc, target, lens=48):
    bpy.ops.object.camera_add(location=loc)
    cam=bpy.context.object; cam.name=name
    direction=Vector(target)-cam.location
    cam.rotation_euler=direction.to_track_quat("-Z","Y").to_euler()
    cam.data.lens=lens
    scene.camera=cam
    return cam

def render(name, loc, target, lens=48):
    camera("Camera | "+name,loc,target,lens)
    scene.render.filepath=os.path.join(OUT,name+".png")
    bpy.ops.render.render(write_still=True)

render("01_overview",(0,-31,34),(0,-7,0),42)
render("02_street_angle",(31,-34,19),(0,-5,1),52)
render("03_house_left_close",(-24,-14,9),(-17,-0.3,2),58)
render("04_house_middle_close",(4,-15,8),(0,-0.2,2),58)
render("05_house_right_close",(24,-16,10),(17,-0.2,3),58)

# Save the editable Blender scene for future changes.
scene.camera=None
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT,"stage1_neighborhood.blend"))
print("STAGE 1 SCENE COMPLETE:", OUT)
