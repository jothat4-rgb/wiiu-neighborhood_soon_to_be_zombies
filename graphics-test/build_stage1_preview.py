import bpy, math, os, random
from mathutils import Vector

random.seed(41)
OUT = "stage1-preview"
OBJ = "extracted/output/neighborhood.obj"
os.makedirs(OUT, exist_ok=True)

# Import the actual neighborhood mesh and its MTL materials/textures.
bpy.ops.wm.read_factory_settings(use_empty=True)
if not os.path.isfile(OBJ):
    raise RuntimeError("Original neighborhood OBJ missing: " + OBJ)
if hasattr(bpy.ops.wm, "obj_import"):
    bpy.ops.wm.obj_import(filepath=OBJ)
else:
    bpy.ops.import_scene.obj(filepath=OBJ)

meshes = [o for o in bpy.context.scene.objects if o.type == "MESH"]
if not meshes:
    raise RuntimeError("The original neighborhood OBJ imported no mesh objects.")
bpy.context.view_layer.update()
corners = [o.matrix_world @ Vector(c) for o in meshes for c in o.bound_box]
lo = Vector((min(v.x for v in corners), min(v.y for v in corners), min(v.z for v in corners)))
hi = Vector((max(v.x for v in corners), max(v.y for v in corners), max(v.z for v in corners)))
center = (lo + hi) * 0.5
width, depth = hi.x-lo.x, hi.y-lo.y
span = max(width, depth, 1.0)
ground_z = lo.z - max(0.04, span*0.0005)

def material(name, color, rough=0.9):
    m=bpy.data.materials.new(name); m.diffuse_color=(*color,1); m.use_nodes=True
    p=m.node_tree.nodes.get("Principled BSDF")
    p.inputs["Base Color"].default_value=(*color,1); p.inputs["Roughness"].default_value=rough
    return m

ground_mat=material("Continuous natural ground",(0.19,0.27,0.13))
trunk_mat=material("Distant tree bark",(0.16,0.105,0.065))
leaf_mats=[material("Boundary foliage deep",(0.055,0.13,0.065)),material("Boundary foliage mid",(0.10,0.19,0.085)),material("Boundary foliage light",(0.16,0.23,0.10))]
hill_mat=material("Distant wooded hills",(0.12,0.20,0.12))

# A single continuous ground base under the whole map.
margin=span*0.18
ground_size=max(width,depth)+margin*2
bpy.ops.mesh.primitive_plane_add(size=ground_size, location=(center.x,center.y,ground_z))
ground=bpy.context.object; ground.name="Continuous ground beneath entire neighborhood"
ground.data.materials.append(ground_mat)

# Low, distant hills create a finite horizon beyond the map edges.
outer=max(width,depth)*0.62+margin
for i in range(12):
    a=2*math.pi*i/12
    x=center.x+math.cos(a)*outer
    y=center.y+math.sin(a)*outer
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=8, radius=1, location=(x,y,ground_z+span*0.035))
    hill=bpy.context.object; hill.name="Distant low wooded hill"
    hill.scale=(span*0.13,span*0.10,span*0.045)
    hill.data.materials.append(hill_mat)

# Tree line around the outer perimeter; keep it outside the mapped streets/buildings.
def tree(x,y,s):
    bpy.ops.mesh.primitive_cylinder_add(vertices=7, radius=span*0.0025*s, depth=span*0.035*s, location=(x,y,ground_z+span*0.0175*s))
    t=bpy.context.object; t.name="Boundary tree trunk"; t.data.materials.append(trunk_mat)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=1, location=(x,y,ground_z+span*0.045*s))
    crown=bpy.context.object; crown.name="Distant boundary tree canopy"
    crown.scale=(span*0.018*s,span*0.018*s,span*0.026*s)
    crown.data.materials.append(random.choice(leaf_mats))

step=max(span*0.035,2.0)
x0,x1=lo.x-margin,hi.x+margin
y0,y1=lo.y-margin,hi.y+margin
x=x0
while x<=x1:
    tree(x,y0,random.uniform(0.8,1.35)); tree(x,y1,random.uniform(0.8,1.35)); x+=step
y=y0+step
while y<y1:
    tree(x0,y,random.uniform(0.8,1.35)); tree(x1,y,random.uniform(0.8,1.35)); y+=step

# Lighting and a restrained early-PS3-era presentation.
scene=bpy.context.scene
scene.render.engine="BLENDER_EEVEE"
scene.eevee.taa_render_samples=32
scene.render.resolution_x=1400; scene.render.resolution_y=900; scene.render.resolution_percentage=100
scene.render.image_settings.file_format="PNG"
scene.view_settings.view_transform="Standard"
scene.view_settings.look="Medium High Contrast"
world=bpy.data.worlds.new("Soft blue outdoor sky"); scene.world=world; world.use_nodes=True
bg=world.node_tree.nodes.get("Background")
bg.inputs["Color"].default_value=(0.32,0.42,0.55,1); bg.inputs["Strength"].default_value=0.65
bpy.ops.object.light_add(type="SUN", location=center+Vector((span,-span,span*1.5)))
sun=bpy.context.object; sun.name="Late afternoon sunlight"; sun.data.energy=2.0
sun.rotation_euler=(center-sun.location).to_track_quat("-Z","Y").to_euler()

def render(name,loc,target,lens=45):
    bpy.ops.object.camera_add(location=loc)
    cam=bpy.context.object; cam.name="Camera "+name
    cam.rotation_euler=(Vector(target)-cam.location).to_track_quat("-Z","Y").to_euler()
    cam.data.lens=lens; cam.data.clip_end=span*8; scene.camera=cam
    scene.render.filepath=os.path.join(OUT,name+".png")
    bpy.ops.render.render(write_still=True)
    bpy.data.objects.remove(cam,do_unlink=True)

render("01_original_mesh_overview",Vector((center.x,center.y-span*0.85,span*1.1)),center)
render("02_original_mesh_street_view",center+Vector((span*0.72,-span*0.85,span*0.48)),center,48)

bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT,"original_neighborhood_with_ground_and_boundary.blend"))
print("SUCCESS: imported original mesh objects:",len(meshes))
print("Map dimensions:",width,depth,"Ground size:",ground_size)
print("Continuous ground and distant boundary rendered.")
