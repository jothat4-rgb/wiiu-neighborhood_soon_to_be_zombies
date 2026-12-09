import bpy, math, os, random
from mathutils import Vector

random.seed(57)
OUT = "stage1-preview"
OBJ = "extracted/output/neighborhood.obj"
os.makedirs(OUT, exist_ok=True)

# Start clean, then import the actual neighborhood models and their MTL textures.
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

def simple_material(name, color, rough=0.9):
    m = bpy.data.materials.new(name)
    m.diffuse_color = (*color, 1)
    m.use_nodes = True
    p = m.node_tree.nodes.get("Principled BSDF")
    p.inputs["Base Color"].default_value = (*color, 1)
    p.inputs["Roughness"].default_value = rough
    return m

# Give imported surfaces subtle real-world roughness without deleting their original textures.
def improve_imported_material(mat):
    if not mat or not mat.use_nodes:
        return
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    bsdf = nodes.get("Principled BSDF")
    if not bsdf or bsdf.get("stage1_detail_added"):
        return
    base = bsdf.inputs.get("Base Color")
    if base and base.is_linked:
        source = base.links[0].from_socket
        hue = nodes.new("ShaderNodeHueSaturation")
        hue.name = "Subtle natural color correction"
        hue.label = "Slightly reduce toy-like saturation"
        hue.inputs["Saturation"].default_value = 0.78
        hue.inputs["Value"].default_value = 0.94
        links.new(source, hue.inputs["Color"])
        links.new(hue.outputs["Color"], base)
    elif base:
        c = base.default_value
        # Mute vivid flat colors while preserving the material's recognizable color.
        avg = (c[0] + c[1] + c[2]) / 3.0
        base.default_value = (avg + (c[0]-avg)*0.78, avg + (c[1]-avg)*0.78, avg + (c[2]-avg)*0.78, c[3])
        base.default_value = (base.default_value[0]*0.94, base.default_value[1]*0.94, base.default_value[2]*0.94, 1)
    tex = nodes.new("ShaderNodeTexNoise")
    tex.name = "Fine surface variation"
    tex.inputs["Scale"].default_value = 42.0
    tex.inputs["Detail"].default_value = 3.0
    tex.inputs["Roughness"].default_value = 0.72
    bump = nodes.new("ShaderNodeBump")
    bump.name = "Very subtle surface texture"
    bump.inputs["Strength"].default_value = 0.10
    bump.inputs["Distance"].default_value = 0.012
    links.new(tex.outputs["Fac"], bump.inputs["Height"])
    links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    bsdf.inputs["Roughness"].default_value = max(0.62, min(0.88, bsdf.inputs["Roughness"].default_value))
    bsdf["stage1_detail_added"] = True

for mat in bpy.data.materials:
    improve_imported_material(mat)

# Natural grass base: mottled color and tiny surface relief rather than a flat green sheet.
ground_mat = simple_material("Custom varied neighborhood grass", (0.12, 0.17, 0.085))
gn = ground_mat.node_tree.nodes
gl = ground_mat.node_tree.links
gp = gn.get("Principled BSDF")
noise = gn.new("ShaderNodeTexNoise")
noise.inputs["Scale"].default_value = 7.0
noise.inputs["Detail"].default_value = 5.0
noise.inputs["Roughness"].default_value = 0.8
ramp = gn.new("ShaderNodeValToRGB")
ramp.color_ramp.elements[0].position = 0.20
ramp.color_ramp.elements[0].color = (0.075, 0.105, 0.045, 1)
ramp.color_ramp.elements[1].position = 0.82
ramp.color_ramp.elements[1].color = (0.20, 0.25, 0.11, 1)
gl.new(noise.outputs["Fac"], ramp.inputs["Fac"])
gl.new(ramp.outputs["Color"], gp.inputs["Base Color"])
gbump = gn.new("ShaderNodeBump")
gbump.inputs["Strength"].default_value = 0.16
gbump.inputs["Distance"].default_value = 0.035
gl.new(noise.outputs["Fac"], gbump.inputs["Height"])
gl.new(gbump.outputs["Normal"], gp.inputs["Normal"])

trunk_mat = simple_material("Muted tree bark", (0.105, 0.065, 0.038))
leaf_mats = [
    simple_material("Natural foliage dark", (0.035, 0.085, 0.035)),
    simple_material("Natural foliage mid", (0.065, 0.13, 0.052)),
    simple_material("Natural foliage light", (0.11, 0.17, 0.07))
]
hill_mat = simple_material("Distant wooded hills", (0.075, 0.12, 0.07))

# Continuous ground beneath the whole neighborhood.
margin = span * 0.18
ground_size = max(width, depth) + margin * 2
bpy.ops.mesh.primitive_plane_add(size=ground_size, location=(center.x, center.y, ground_z))
ground = bpy.context.object
ground.name = "Continuous natural ground beneath neighborhood"
ground.data.materials.append(ground_mat)

# Soft low hills give the world a natural edge instead of a hard wall.
outer = max(width, depth) * 0.62 + margin
for i in range(12):
    a = 2 * math.pi * i / 12
    x = center.x + math.cos(a) * outer
    y = center.y + math.sin(a) * outer
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, radius=1, location=(x, y, ground_z + span*0.035))
    hill = bpy.context.object
    hill.name = "Distant low wooded hill"
    hill.scale = (span*0.13, span*0.10, span*0.045)
    for poly in hill.data.polygons:
        poly.use_smooth = True
    hill.data.materials.append(hill_mat)

# A varied perimeter tree line. The crowns are softened and use less saturated greens.
def tree(x, y, s):
    bpy.ops.mesh.primitive_cylinder_add(vertices=9, radius=span*0.0022*s, depth=span*0.035*s, location=(x, y, ground_z+span*0.0175*s))
    trunk = bpy.context.object
    trunk.name = "Boundary tree trunk"
    trunk.data.materials.append(trunk_mat)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8, radius=1, location=(x, y, ground_z+span*0.045*s))
    crown = bpy.context.object
    crown.name = "Boundary tree canopy"
    crown.scale = (span*0.020*s, span*0.019*s, span*0.026*s)
    for poly in crown.data.polygons:
        poly.use_smooth = True
    crown.data.materials.append(random.choice(leaf_mats))

step = max(span*0.035, 2.0)
x0, x1 = lo.x-margin, hi.x+margin
y0, y1 = lo.y-margin, hi.y+margin
x = x0
while x <= x1:
    tree(x, y0, random.uniform(0.85, 1.3))
    tree(x, y1, random.uniform(0.85, 1.3))
    x += step
y = y0 + step
while y < y1:
    tree(x0, y, random.uniform(0.85, 1.3))
    tree(x1, y, random.uniform(0.85, 1.3))
    y += step

# Outdoor lighting, contact shadows, and ambient occlusion help objects sit on the ground.
scene = bpy.context.scene
scene.render.engine = "BLENDER_EEVEE"
scene.eevee.taa_render_samples = 48
if hasattr(scene.eevee, "use_gtao"):
    scene.eevee.use_gtao = True
    scene.eevee.gtao_distance = span * 0.012
    scene.eevee.gtao_factor = 1.25
scene.render.resolution_x = 1400
scene.render.resolution_y = 900
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "PNG"
scene.view_settings.view_transform = "Standard"
scene.view_settings.look = "Medium High Contrast"
world = bpy.data.worlds.new("Soft natural blue sky")
scene.world = world
world.use_nodes = True
bg = world.node_tree.nodes.get("Background")
bg.inputs["Color"].default_value = (0.30, 0.37, 0.45, 1)
bg.inputs["Strength"].default_value = 0.55
bpy.ops.object.light_add(type="SUN", location=center+Vector((span, -span, span*1.5)))
sun = bpy.context.object
sun.name = "Soft afternoon sunlight"
sun.data.energy = 1.65
sun.data.angle = math.radians(8)
sun.rotation_euler = (center-sun.location).to_track_quat("-Z", "Y").to_euler()

def render(name, loc, target, lens=45):
    bpy.ops.object.camera_add(location=loc)
    cam = bpy.context.object
    cam.name = "Camera " + name
    cam.rotation_euler = (Vector(target)-cam.location).to_track_quat("-Z", "Y").to_euler()
    cam.data.lens = lens
    cam.data.clip_end = span*8
    scene.camera = cam
    scene.render.filepath = os.path.join(OUT, name+".png")
    bpy.ops.render.render(write_still=True)
    bpy.data.objects.remove(cam, do_unlink=True)

render("01_original_mesh_overview", Vector((center.x, center.y-span*0.85, span*1.1)), center)
render("02_original_mesh_street_view", center+Vector((span*0.72, -span*0.85, span*0.48)), center, 48)

bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "original_neighborhood_with_ground_and_boundary.blend"))
print("SUCCESS: imported original mesh objects:", len(meshes))
print("Map dimensions:", width, depth, "Ground size:", ground_size)
print("Imported materials receive restrained color and surface treatment; ground uses procedural grass.")
