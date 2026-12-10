import bpy, math, os, random
from mathutils import Vector

# Independent three-house neighborhood prototype. No original meshes are imported.
random.seed(23)
OUT = "three-house-prototype"
os.makedirs(OUT, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)

def mat(name, color, rough=0.85, metallic=0.0):
    m=bpy.data.materials.new(name); m.diffuse_color=(*color,1); m.use_nodes=True
    p=m.node_tree.nodes.get("Principled BSDF")
    p.inputs["Base Color"].default_value=(*color,1)
    p.inputs["Roughness"].default_value=rough
    p.inputs["Metallic"].default_value=metallic
    return m

def noise_mat(name, a, b, scale, rough=0.9):
    m=mat(name,a,rough); n=m.node_tree.nodes; l=m.node_tree.links; p=n.get("Principled BSDF")
    tex=n.new("ShaderNodeTexNoise"); tex.inputs["Scale"].default_value=scale; tex.inputs["Detail"].default_value=3
    ramp=n.new("ShaderNodeValToRGB"); ramp.color_ramp.elements[0].color=(*a,1); ramp.color_ramp.elements[1].color=(*b,1)
    l.new(tex.outputs["Fac"],ramp.inputs["Fac"]); l.new(ramp.outputs["Color"],p.inputs["Base Color"])
    bump=n.new("ShaderNodeBump"); bump.inputs["Strength"].default_value=.025; bump.inputs["Distance"].default_value=.003
    l.new(tex.outputs["Fac"],bump.inputs["Height"]); l.new(bump.outputs["Normal"],p.inputs["Normal"])
    return m

siding=[noise_mat("Warm off-white painted siding",(.43,.41,.37),(.52,.49,.44),12),
        noise_mat("Weathered sage painted siding",(.17,.22,.17),(.23,.28,.21),13),
        noise_mat("Muted blue-gray painted siding",(.19,.23,.26),(.26,.30,.32),13)]
trim=mat("Warm white painted trim",(.68,.64,.56)); darktrim=mat("Slim dark window frames",(.075,.09,.095))
roof= noise_mat("Dark weathered asphalt shingles",(.045,.052,.055),(.12,.13,.13),65)
brick=noise_mat("Muted red-brown brick",(.20,.105,.07),(.34,.19,.12),24)
concrete=noise_mat("Concrete sidewalks",(.30,.30,.28),(.43,.42,.39),22)
asphalt=noise_mat("Road asphalt",(.035,.041,.044),(.095,.10,.10),48)
grass=noise_mat("Natural lawn",(.055,.10,.038),(.16,.20,.075),9)
soil=noise_mat("Garden soil",(.09,.065,.04),(.19,.13,.075),14)
wood=mat("Fence cedar",(.25,.16,.09)); bark=mat("Tree bark",(.12,.075,.04))
leaves=[mat("Foliage deep green",(.035,.085,.035)),mat("Foliage natural green",(.07,.15,.055)),mat("Foliage sunlit green",(.13,.20,.075))]
glass=mat("Window glass",(.035,.075,.095),.12,.28)
metal=mat("Dark metal",(.075,.085,.085),.55,.55)
door_mats=[mat("Front door muted red",(.27,.095,.065)),mat("Front door dark green",(.08,.16,.12)),mat("Front door blue",(.075,.12,.17))]

def cube(name, loc, scale, material, bevel=0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    o=bpy.context.object; o.name=name; o.dimensions=scale; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    if material:o.data.materials.append(material)
    if bevel:
        mod=o.modifiers.new("Small softened edges","BEVEL"); mod.width=bevel; mod.segments=2
        o.modifiers.new("Weighted corner normals","WEIGHTED_NORMAL")
    return o

def roof_gable(cx,cy,z,w,d,rise,material):
    # Two sloped roof planes meet along the ridge; front and rear gable ends remain visible.
    ridge=z+rise
    verts=[(cx-w/2,cy-d/2,z),(cx+w/2,cy-d/2,z),(cx,cy-d/2,ridge),
           (cx-w/2,cy+d/2,z),(cx+w/2,cy+d/2,z),(cx,cy+d/2,ridge)]
    faces=[(0,2,5,3),(2,1,4,5)]
    mesh=bpy.data.meshes.new("Gabled roof mesh"); mesh.from_pydata(verts,[],faces); mesh.materials.append(material)
    ob=bpy.data.objects.new("Pitched gable roof",mesh); bpy.context.collection.objects.link(ob)
    sol=ob.modifiers.new("Roof thickness","SOLIDIFY"); sol.thickness=.12
    return ob

def window(x,y,z,w=1.0,h=1.15,front=True):
    # House fronts face toward negative Y.
    cube("Recessed dark window", (x,y+.14,z),(w-.10,.045,h-.10),glass,.015)
    cube("Window left frame",(x-w/2-.025,y-.035,z),(.055,.075,h+.10),trim,.008)
    cube("Window right frame",(x+w/2+.025,y-.035,z),(.055,.075,h+.10),trim,.008)
    cube("Window top frame",(x,y-.035,z+h/2),(w+.10,.075,.055),trim,.008)
    cube("Window sill",(x,y-.065,z-h/2),(w+.14,.12,.075),trim,.012)
    cube("Window center mullion",(x,y-.075,z),(.025,.04,h),darktrim,.004)
    cube("Window crossbar",(x,y-.075,z),(w,.04,.025),darktrim,.004)


def side_window(x,y,z,w=1.15,h=1.20,side=1):
    # Side-wall window assembly. The glass and trim face outward along +/- X.
    face_x=x+side*.045
    cube("Recessed side window glass",(face_x,y,z),(.045,w-.10,h-.10),glass,.012)
    cube("Side window near frame",(face_x+side*.045,y-w/2,z),(.075,.055,h+.10),trim,.008)
    cube("Side window far frame",(face_x+side*.045,y+w/2,z),(.075,.055,h+.10),trim,.008)
    cube("Side window head",(face_x+side*.045,y,z+h/2),(.075,w+.10,.055),trim,.008)
    cube("Side window sill",(face_x+side*.075,y,z-h/2),(.12,w+.14,.075),trim,.012)
    cube("Side window vertical mullion",(face_x+side*.08,y,z),(.04,.025,h),darktrim,.004)
    cube("Side window horizontal mullion",(face_x+side*.08,y,z),(.04,w,.025),darktrim,.004)

def house(cx,cy,kind):
    # Distinct footprints and heights, all sized like ordinary single-storey homes.
    if kind==0: w,d,h=9.2,8.4,2.85
    elif kind==1: w,d,h=8.0,9.4,3.45
    else: w,d,h=11.4,7.4,2.75
    z=.22
    wall=siding[kind]; door=door_mats[kind]
    dx=cx+(1.1 if kind==1 else 0)
    if kind==0: positions=[cx-3.15,cx+3.15]
    elif kind==1: positions=[cx-2.65,cx+2.65]
    else: positions=[cx-3.65,cx+3.65]
    win_w=1.35 if kind!=2 else 1.5
    win_h=1.35
    cube("Concrete foundation",(cx,cy,z/2),(w+.28,d+.28,z),concrete,.05)
    # Cut real door and window openings through the front wall so trim and glass do not sit on top of solid siding.
    wall_obj=cube("House exterior walls",(cx,cy,z+h/2),(w,d,h),wall,0)
    front_y=cy-d/2
    openings=[(dx,z+1.0,1.08,2.02)]
    openings += [(wx,z+1.85,win_w+.12,win_h+.12) for wx in positions]
    if kind==1: openings.append((cx-1.1,z+2.15,.90,1.67))
    for ox,oz,ow,oh in openings:
        cutter=cube("Temporary wall opening cutter",(ox,front_y+.12,oz),(ow,.42,oh),None)
        mod=wall_obj.modifiers.new("Architectural wall opening","BOOLEAN")
        mod.operation="DIFFERENCE"; mod.solver="EXACT"; mod.object=cutter
        bpy.context.view_layer.objects.active=wall_obj
        bpy.ops.object.modifier_apply(modifier=mod.name)
        bpy.data.objects.remove(cutter,do_unlink=True)
    # Matching side-wall openings prevent the side elevations from reading as blank boxes.
    side_window_y=cy+1.0
    for side in (-1,1):
        cutter=cube("Temporary side window opening cutter",
                    (cx+side*(w/2-.12),side_window_y,z+1.82),(.42,1.30,1.28),None)
        mod=wall_obj.modifiers.new("Side elevation window opening","BOOLEAN")
        mod.operation="DIFFERENCE"; mod.solver="EXACT"; mod.object=cutter
        bpy.context.view_layer.objects.active=wall_obj
        bpy.ops.object.modifier_apply(modifier=mod.name)
        bpy.data.objects.remove(cutter,do_unlink=True)
    bevel=wall_obj.modifiers.new("Soft wall edges","BEVEL"); bevel.width=.035; bevel.segments=2
    wall_obj.modifiers.new("Weighted wall normals","WEIGHTED_NORMAL")
    # Gable roof: two clean sloping planes with overhangs.
    roof_rise=[1.65,2.15,1.35][kind]
    roof_gable(cx,cy,z+h,w+.8,d+.65,roof_rise,roof)
    # Proper triangular gable infill at both ends, rather than a rectangular block poking through the roof.
    for gy in [cy-d/2-.012,cy+d/2+.012]:
        verts=[(cx-w/2,gy,z+h),(cx+w/2,gy,z+h),(cx,gy,z+h+roof_rise-.04)]
        mesh=bpy.data.meshes.new("Triangular gable infill mesh"); mesh.from_pydata(verts,[],[(0,1,2)]); mesh.materials.append(wall)
        g=bpy.data.objects.new("Triangular gable infill",mesh); bpy.context.collection.objects.link(g)
    # Continuous roof edge trim and gutters make the roof sit properly on the walls.
    cube("Front fascia",(cx,cy-d/2-.12,z+h+.05),(w+.65,.16,.20),trim,.025)
    cube("Front rain gutter",(cx,cy-d/2-.24,z+h-.02),(w+.72,.12,.10),metal,.025)
    for gx in (cx-w/2-.30,cx+w/2+.30):
        cube("Gutter downspout",(gx,cy-d/2-.24,z+h/2-.03),(.075,.075,h/2),metal,.018)
        cube("Downspout shoe",(gx,cy-d/2-.36,.18),(.09,.28,.10),metal,.015)
    # A compact sloped canopy sits directly over the doorway and is fixed to the wall.
    awning_w=1.95
    awning_back_y=front_y-.02
    awning_front_y=front_y-.92
    awning_back_z=z+2.38
    awning_front_z=z+2.22
    verts=[(dx-awning_w/2,awning_back_y,awning_back_z),
           (dx+awning_w/2,awning_back_y,awning_back_z),
           (dx+awning_w/2,awning_front_y,awning_front_z),
           (dx-awning_w/2,awning_front_y,awning_front_z)]
    mesh=bpy.data.meshes.new("Entry awning sloped canopy mesh")
    mesh.from_pydata(verts,[],[(0,1,2,3)]); mesh.materials.append(roof)
    canopy=bpy.data.objects.new("Sloped wall-mounted entry awning",mesh)
    bpy.context.collection.objects.link(canopy)
    solid=canopy.modifiers.new("Awning roof thickness","SOLIDIFY"); solid.thickness=.10
    bevel=canopy.modifiers.new("Awning softened edges","BEVEL"); bevel.width=.025; bevel.segments=2
    # Finished front fascia makes the thin canopy read as a real roof edge.
    cube("Awning front fascia",(dx,awning_front_y-.015,awning_front_z-.015),(awning_w+.08,.10,.16),trim,.018)
    # Two compact triangular wall gussets support the canopy. They stop at the wall
    # and canopy: there are deliberately NO porch posts or supports reaching the ground.
    for side_x in (dx-awning_w*.38, dx+awning_w*.38):
        gx=side_x
        verts=[(gx-.035,front_y-.045,z+2.36),
               (gx-.035,front_y-.045,z+2.04),
               (gx-.035,awning_front_y+.08,awning_front_z-.08),
               (gx+.035,front_y-.045,z+2.36),
               (gx+.035,front_y-.045,z+2.04),
               (gx+.035,awning_front_y+.08,awning_front_z-.08)]
        faces=[(0,1,2),(3,5,4),(0,3,4,1),(1,4,5,2),(2,5,3,0)]
        bm=bpy.data.meshes.new("Triangular wall-mounted awning gusset mesh")
        bm.from_pydata(verts,[],faces); bm.materials.append(darktrim)
        bracket=bpy.data.objects.new("Short triangular awning wall gusset",bm)
        bpy.context.collection.objects.link(bracket)
        bevel=bracket.modifiers.new("Gusset softened edges","BEVEL")
        bevel.width=.012; bevel.segments=2
        bracket.modifiers.new("Gusset weighted normals","WEIGHTED_NORMAL")
    # Entry door with casing, step, knob.
    cube("Front door",(dx,front_y+.025,z+.98),(.98,.055,1.92),door,.025)
    cube("Door casing",(dx-.55,front_y-.045,z+1.0),(.12,.10,2.08),trim,.02)
    cube("Door casing",(dx+.55,front_y-.045,z+1.0),(.12,.10,2.08),trim,.02)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=12,ring_count=8,radius=.055,location=(dx+.32,front_y-.075,z+.95))
    bpy.context.object.name="Door handle"; bpy.context.object.data.materials.append(metal)
    cube("Front step",(dx,cy-d/2-.42,.13),(1.25,.62,.26),concrete,.04)
    # Subtle horizontal lap-siding courses catch light without noisy, blotchy walls.
    for course in range(1,math.floor(h/.28)):
        cube("Fine horizontal siding seam",(cx,front_y-.012,z+course*.28),(w-.10,.018,.012),trim if False else darktrim,.002)
    # Front windows vary per design.
    for wx in positions: window(wx,front_y,z+1.85,win_w,win_h)
    if kind==1:
        window(cx-1.1,front_y,z+2.15,.78,1.55)
    # Realistic facade articulation: corner boards, window shutters, and a framed gable vent.
    for edge_x in (cx-w/2+.10,cx+w/2-.10):
        cube("Front facade corner board",(edge_x,front_y-.055,z+h/2),(.16,.11,h-.08),trim,.018)
    for wx in positions:
        shutter_w=.30
        for shutter_side in (-1,1):
            sx=wx+shutter_side*(win_w/2+.19)
            cube("Raised wooden window shutter",(sx,front_y-.075,z+1.85),(shutter_w,.075,win_h+.12),wood,.018)
            for slat in range(5):
                cube("Shutter horizontal slat",(sx,front_y-.12,z+1.35+slat*.25),
                     (shutter_w-.045,.035,.035),trim,.006)
    # Small triangular gable vent, centered above the front windows.
    bpy.ops.mesh.primitive_torus_add(major_radius=.22,minor_radius=.045,major_segments=20,
        minor_segments=8,location=(cx,front_y-.055,z+h+roof_rise*.58),rotation=(math.pi/2,0,0))
    vent=bpy.context.object; vent.name="Round framed gable attic vent"; vent.data.materials.append(trim)
    bpy.ops.mesh.primitive_cylinder_add(vertices=20,radius=.19,depth=.035,
        location=(cx,front_y-.055,z+h+roof_rise*.58),rotation=(math.pi/2,0,0))
    ventglass=bpy.context.object; ventglass.name="Dark gable vent inset"; ventglass.data.materials.append(darktrim)
    # Side windows are cut into both side elevations and receive matching exterior trim.
    for side in (-1,1):
        side_window(cx+side*(w/2-.015),side_window_y,z+1.82,1.20,1.18,side)
    # Side windows and garage/side extension distinguish house 3.
    if kind==2:
        cube("Attached single garage",(cx+w/2+1.35,cy+.65,z+1.35),(2.7,4.8,2.7),wall,.05)
        cube("Garage door",(cx+w/2+1.35,cy-1.78,z+1.18),(2.35,.12,2.15),trim,.025)
        for i in range(5):
            cube("Garage door horizontal panel",(cx+w/2+1.35,cy-1.86,z+.42+i*.34),(2.2,.035,.035),darktrim,.005)
    # Small roof vent/chimney.
    if kind!=1:
        cube("Chimney",(cx-w*.28,cy+.7,z+h+1.5),(.65,.7,1.35),brick,.035)
        cube("Chimney cap",(cx-w*.28,cy+.7,z+h+2.2),(.78,.82,.12),concrete,.02)
    # Walkway from porch to sidewalk.
    cube("Front garden path",(cx,cy-d/2-4.4,.10),(1.25,4.5,.16),concrete,.025)
    # Foundation planting beds and shrubs.
    for side in [-1,1]:
        cube("Mulch planting bed",(cx+side*(w*.34),cy-d/2-.30,.07),(1.55,.85,.10),soil,.025)
        for j in range(3):
            x=cx+side*(w*.34)+(j-1)*.48
            bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=.38,location=(x,cy-d/2-.48,.48))
            sh=bpy.context.object; sh.name="Foundation shrub"; sh.scale=(1,.75,.72); sh.data.materials.append(leaves[(j+kind)%3])

def tree(x,y,s=1):
    bpy.ops.mesh.primitive_cylinder_add(vertices=10,radius=.17*s,depth=2.4*s,location=(x,y,1.2*s))
    t=bpy.context.object;t.name="Tree trunk";t.data.materials.append(bark)
    for dx,dy,dz,sz in [(0,0,3.0,1.35),(-.48,.1,2.8,.95),(.45,-.12,3.15,1.0)]:
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=sz*s,location=(x+dx*s,y+dy*s,dz*s))
        o=bpy.context.object;o.name="Irregular tree crown";o.scale=(1,.88,1.18);o.data.materials.append(random.choice(leaves))

# Ground plane and a complete residential street cross-section.
# The street is intentionally unmarked: a quiet neighborhood road, not a highway.
cube("Continuous terrain base",(0,0,-.34),(70,58,.68),grass)
cube("Residential asphalt road",(0,-15,.015),(70,9.2,.12),asphalt)
# Narrow concrete gutters sit between asphalt and raised curb faces.
for side in (-1,1):
    curb_y=-15+side*4.72
    gutter_y=-15+side*4.53
    cube("Cast concrete curb gutter",(0,gutter_y,.075),(70,.34,.10),concrete,.018)
    cube("Continuous raised concrete curb",(0,curb_y,.16),(70,.18,.30),concrete,.035)
# Continuous sidewalks beyond the curb, with believable slab joints.
cube("Left residential sidewalk",(0,-9.95,.105),(70,1.65,.18),concrete,.035)
cube("Right residential sidewalk",(0,-20.05,.105),(70,1.65,.18),concrete,.035)
# Slightly darker asphalt edge wear and occasional repaired patches; no painted center stripe.
edge_asphalt=mat("Subtle asphalt edge wear",(.065,.071,.070))
patch_asphalt=mat("Repaired asphalt patch",(.075,.079,.076))
for side in (-1,1):
    cube("Worn asphalt edge",(0,-15+side*4.39,.079),(69,.045,.012),edge_asphalt,.004)
for px,py,pw,pl in [(-18,-17.4,2.1,.85),(7,-12.7,1.5,.65),(25,-16.8,2.5,.75)]:
    cube("Subtle asphalt repair patch",(px,py,.082),(pw,pl,.012),patch_asphalt,.04)
# Sidewalk expansion joints and occasional control joints.
for side_y in (-9.95,-20.05):
    for x in range(-34,35,3):
        cube("Sidewalk expansion joint",(x,side_y,.199),(.018,1.52,.008),darktrim,.002)
# Storm drains sit in the gutter, aligned with the curb rather than floating on the sidewalk.
for x in (-25,-5,15,30):
    for gy in (-10.23,-19.77):
        cube("Storm drain frame",(x,gy,.145),(.72,.30,.035),metal,.015)
        for k in range(6):
            cube("Storm drain slot",(x-.27+k*.108,gy,.166),(.035,.23,.012),darktrim,.003)
# Two subtle curb ramps at the ends of the block.
for x in (-33,33):
    for side_y in (-9.95,-20.05):
        ramp=cube("Sidewalk curb ramp",(x,side_y,.105),(1.8,1.25,.12),concrete,.025)
        ramp.rotation_euler[2]=0

# Three houses with staggered placement and individual yard areas.
house(-19,0,0)
house(0,1.0,1)
house(19,0,2)
# Driveways from each property to the street-side sidewalk.
for x,w in [(-19,3.2),(0,3.0),(19,4.0)]:
    # Each driveway crosses the lawn, sidewalk, gutter and curb as one continuous apron.
    cube("Concrete driveway apron",(x,-7.45,.112),(w,7.35,.17),concrete,.025)
    # Expansion joint at the sidewalk edge keeps the driveway from reading as one huge slab.
    cube("Driveway sidewalk joint",(x,-9.95,.204),(w-.12,.025,.012),darktrim,.003)
# Front lawns are separate slightly varied plots.
for x,w in [(-19,18),(0,16),(19,20)]:
    cube("Front lawn",(x,-3.0,.005),(w,6.8,.10),grass)
# Low wood fences along outer property edges, with gates near driveways.
for x0,x1 in [(-28,-23),(-15,-7),(5,14),(24,28)]:
    for x in [x0+i*.65 for i in range(int((x1-x0)/.65)+1)]:
        cube("Fence picket",(x,3.7,.72),(.12,.16,1.35),wood,.025)
    cube("Fence top rail",((x0+x1)/2,3.7,1.25),(x1-x0,.16,.12),wood,.025)
    cube("Fence lower rail",((x0+x1)/2,3.7,.55),(x1-x0,.14,.10),wood,.02)
# Trees, smaller ornamental plants, and garden accents. Keep trunks clear of paths,
# driveways, and door approaches; vary scale and spacing so the street is not a prop grid.
for x,y,scale in [(-27,-1,1.05),(-11,1,.75),(-5,2,.82),(9,2,.78),(26,-1,1.1),(-28,8,.9),(28,8,.95)]:
    tree(x,y,scale)

# Low foundation flowers and mixed-height planting soften the otherwise hard lawn edges.
flower_mats=[mat("Muted cream flowers",(.72,.66,.48)),mat("Muted lavender flowers",(.38,.32,.43))]
for hx,hy,kind in [(-19,0,0),(0,1,1),(19,0,2)]:
    house_width=[9.2,8.0,11.4][kind]
    for side in (-1,1):
        for j in range(5):
            px=hx+side*(house_width*.34)+(j-2)*.24
            py=hy-([8.4,9.4,7.4][kind])/2-.82
            bpy.ops.mesh.primitive_uv_sphere_add(segments=8,ring_count=6,radius=.10,
                location=(px,py,.22+random.uniform(-.015,.025)))
            bloom=bpy.context.object; bloom.name="Small garden flower"
            bloom.scale=(.75,.75,1.2); bloom.data.materials.append(flower_mats[(j+kind)%2])

# A continuous, modest perimeter hedge/fence gives the test area a visible edge rather
# than an abrupt floating slab. Keep the front street edge open for road access.
for x in range(-31,32,1):
    for y in (-25.6,25.6):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=.62,location=(x,y,.72))
        hedge=bpy.context.object; hedge.name="Perimeter clipped hedge"
        hedge.scale=(1.0,.72,.9); hedge.data.materials.append(leaves[(x+31)%3])
for y in range(-24,26,2):
    for x in (-32.1,32.1):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=.60,location=(x,y,.68))
        hedge=bpy.context.object; hedge.name="Perimeter clipped hedge"
        hedge.scale=(.72,1.0,.9); hedge.data.materials.append(leaves[(y+24)%3])
# Real-world neighborhood street furniture: fire hydrant and utility service details.
hydrant_red=mat("Fire hydrant safety red",(.55,.055,.035),.55,.18)
for hx in (-29,11):
    bpy.ops.mesh.primitive_cylinder_add(vertices=12,radius=.16,depth=.62,location=(hx,-10.52,.43))
    hy=bpy.context.object; hy.name="Residential fire hydrant barrel"; hy.data.materials.append(hydrant_red)
    bpy.ops.mesh.primitive_cylinder_add(vertices=12,radius=.22,depth=.12,location=(hx,-10.52,.78))
    hy=bpy.context.object; hy.name="Fire hydrant bonnet"; hy.data.materials.append(hydrant_red)
    for side in (-1,1):
        bpy.ops.mesh.primitive_cylinder_add(vertices=10,radius=.075,depth=.18,location=(hx+side*.20,-10.52,.56),rotation=(0,math.pi/2,0))
        hy=bpy.context.object; hy.name="Fire hydrant side outlet"; hy.data.materials.append(metal)

# Mailboxes with posts and simple boxes.
for x in [-25,-6,13]:
    bpy.ops.mesh.primitive_cylinder_add(vertices=10,radius=.075,depth=1.2,location=(x,-7.1,.7))
    bpy.context.object.name="Mailbox post";bpy.context.object.data.materials.append(wood)
    cube("Rural style mailbox",(x,-7.1,1.28),(.75,.38,.42),metal,.12)
# Streetlights along curb.
for x in [-29,-1,28]:
    bpy.ops.mesh.primitive_cylinder_add(vertices=12,radius=.09,depth=5.2,location=(x,-8.25,2.7))
    bpy.context.object.name="Streetlight pole";bpy.context.object.data.materials.append(metal)
    cube("Streetlight arm",(x,-8.75,5.15),(.12,1.0,.12),metal,.035)
    cube("Streetlight fixture",(x,-9.15,5.08),(.42,.48,.18),trim,.06)
# Small scattered stones/plant clumps at garden edges.
for x in range(-29,30,2):
    if x not in range(-22,-15) and x not in range(-3,4) and x not in range(16,23):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=.22,location=(x,1.5+random.uniform(-.5,.5),.18))
        o=bpy.context.object;o.name="Low garden plant";o.scale=(1.4,.8,.65);o.data.materials.append(random.choice(leaves))

# Lighting and render setup.
scene=bpy.context.scene; scene.render.engine="BLENDER_EEVEE"
scene.eevee.taa_render_samples=64
if hasattr(scene.eevee,"use_gtao"):
    scene.eevee.use_gtao=True;scene.eevee.gtao_distance=3.0;scene.eevee.gtao_factor=1.25
scene.render.resolution_x=1500;scene.render.resolution_y=950;scene.render.resolution_percentage=100
scene.render.image_settings.file_format="PNG"
scene.view_settings.view_transform="Standard";scene.view_settings.look="Medium High Contrast"
world=bpy.data.worlds.new("Overcast late afternoon");world.use_nodes=True
world.node_tree.nodes["Background"].inputs["Color"].default_value=(.28,.34,.40,1)
world.node_tree.nodes["Background"].inputs["Strength"].default_value=.62;scene.world=world
bpy.ops.object.light_add(type="SUN",location=(0,-25,35));sun=bpy.context.object
sun.data.energy=1.8;sun.data.angle=math.radians(12);sun.rotation_euler=(Vector((0,0,0))-sun.location).to_track_quat("-Z","Y").to_euler()

def camera_render(name,loc,target,lens=45):
    bpy.ops.object.camera_add(location=loc);cam=bpy.context.object
    cam.rotation_euler=(Vector(target)-cam.location).to_track_quat("-Z","Y").to_euler()
    cam.data.lens=lens;cam.data.clip_end=180;scene.camera=cam
    scene.render.filepath=os.path.join(OUT,name+".png");bpy.ops.render.render(write_still=True)
    bpy.data.objects.remove(cam,do_unlink=True)

camera_render("01_three_house_overview",(0,-48,34),(0,-5,1),42)
camera_render("02_street_level_left_house",(-27,-12,2.1),(-19,-1,2.0),48)
camera_render("03_street_level_center_house",(-10,-12,2.0),(0,-1,2.0),48)
camera_render("04_street_level_right_house",(10,-12,2.0),(19,-1,2.0),48)
camera_render("05_sidewalk_and_house_detail",(4,-10,2.0),(0,-1,1.6),55)
camera_render("06_awning_and_front_door_closeup",(-3,-8,2.8),(0,-3.7,2.05),62)
camera_render("07_road_and_landscaping_overview",(0,-32,23),(0,-4,0),42)
# Basic scene audit for the preview artifact.
mesh_objects=[o for o in bpy.context.scene.objects if o.type=="MESH"]
triangles=sum(len(p.vertices)-2 for o in mesh_objects for p in o.data.polygons)
print("SCENE AUDIT: objects=",len(bpy.context.scene.objects),
      "mesh_objects=",len(mesh_objects),"approx_triangles=",triangles)
print("ROAD AUDIT: unmarked residential asphalt, raised curbs, gutters, continuous sidewalks, driveway aprons, slab joints, storm drains and hydrants.")
print("HOUSE AUDIT: front corner boards, shuttered windows, framed gable vents, and cut-through side windows added.")
print("AWNING AUDIT: wall-mounted canopy with short triangular gussets; no ground-reaching posts.")
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT,"three_house_neighborhood_prototype.blend"))
print("SUCCESS: upgraded three-house neighborhood prototype rendered.")
