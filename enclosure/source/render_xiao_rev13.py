"""Illustrative product render using actual generated STL surfaces.
Rev 1.3 XIAO Plus open view uses schematic component proxies, not exact manufacturer 3D models. The case STL geometry is unchanged."""
import bpy, math, sys
from pathlib import Path
from mathutils import Vector
root=Path(__file__).resolve().parents[1]
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
def mat(name,color,rough=.48,metal=0):
    m=bpy.data.materials.new(name);m.diffuse_color=(*color,1);m.use_nodes=True
    p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*color,1);p.inputs['Roughness'].default_value=rough;p.inputs['Metallic'].default_value=metal
    return m
navy=mat("Charcoal PETG",(.035,.065,.09),.58)
lidmat=mat("Frosted grey PETG",(.31,.38,.43),.67)
metal=mat("Hardware",(.31,.36,.4),.28,.65)
green=mat("Carrier PCB",(.025,.24,.14),.44)
blue=mat("Relay PCB",(.018,.12,.28),.48)
relayblue=mat("Relay body",(.025,.25,.55),.42)
black=mat("Components",(.018,.022,.028),.34)
gold=mat("Copper",(.52,.28,.05),.28,.6)
floor=mat("Backdrop",(.15,.19,.23),.7)
def stl(name,m,x=0,y=0,z=0,rot=0):
    bpy.ops.wm.stl_import(filepath=str(root/'STL'/(name+'.stl')))
    o=bpy.context.object;o.name=name;o.data.materials.append(m);o.location=(x,y,z);o.rotation_euler=(rot,0,0)
    return o
def cube(name,center,size,m,bevel=.35):
    bpy.ops.mesh.primitive_cube_add(size=1,location=center);o=bpy.context.object;o.name=name;o.dimensions=size;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);o.data.materials.append(m)
    if bevel:
        b=o.modifiers.new('Edges','BEVEL');b.width=bevel;b.segments=3
        o.modifiers.new('Normals','WEIGHTED_NORMAL')
    return o
def cyl(name,center,r,dep,m):
    bpy.ops.mesh.primitive_cylinder_add(vertices=40,radius=r,depth=dep,location=center);o=bpy.context.object;o.name=name;o.data.materials.append(m);return o
def screw(x,y,z):
    o=cyl("Screw head",(x,y,z),2.65,1.0,metal)
    # horizontal slit as dark inset visual only
    cube("Screw head slot",(x,y,z+.51),(3.8,.5,.08),black,.05)
def target(obj,p):obj.rotation_euler=(Vector(p)-obj.location).to_track_quat('-Z','Y').to_euler()
def area(name,loc,energy,size,color,aim):
    d=bpy.data.lights.new(name,'AREA');d.energy=energy;d.shape='DISK';d.size=size;d.color=color
    o=bpy.data.objects.new(name,d);bpy.context.collection.objects.link(o);o.location=loc;target(o,aim)
scene=bpy.context.scene
scene.render.engine='CYCLES';scene.cycles.samples=48;scene.cycles.use_denoising=False
scene.render.resolution_x=1440;scene.render.resolution_y=1000;scene.render.resolution_percentage=100
scene.world.color=(.12,.12,.12)
scene.view_settings.view_transform='AgX'
stl("controller_base",navy)
stl("relay_base",navy,86)
for y in [16,74]:stl("bridge",navy,76,y-7,-2.8)
ctrl=stl("controller_lid",lidmat,0,90,37.8,math.pi)
rel=stl("relay_lid",lidmat,86,90,37.8,math.pi)
for w,offset in [(86,0),(78,86)]:
    for x in [6.4,w-6.4]:
        for y in [6.4,83.6]:screw(offset+x,y,38.3)
cube("Studio", (82,45,-4.4),(1000,1000,2),floor,0)
area("Key",(50,-140,260),1800000,150,(1,.90,.77),(82,45,20))
area("Fill",(265,5,170),1400000,140,(.73,.85,1),(82,45,20))
area("Rim",(30,200,200),2000000,140,(.9,.95,1),(82,45,20))
bpy.ops.object.camera_add(location=(240,-190,215));cam=bpy.context.object;cam.data.type='ORTHO';cam.data.ortho_scale=223;target(cam,(82,45,15));scene.camera=cam
scene.render.image_settings.file_format='JPEG';scene.render.image_settings.quality=93;scene.render.filepath=str(root/'docs'/'XIAO_Rev1.3_Contenitore.jpg')
bpy.ops.render.render(write_still=True)
# Open view: the same meshes, lids placed behind case. Board proxies show nominal fit.
for o in bpy.data.objects:
    if o.name.startswith("Screw head"):o.hide_render=True
ctrl.location.y=191;rel.location.y=191
ctrl.location.z=0;rel.location.z=0
# Keep lid top facing up and rest it near backside, z=2.2+2.8; local origin at top.
ctrl.location.z=5.0;rel.location.z=5.0
# board models exact carrier outline / approximate components; PCB positions from prior layout.
cx,cy=(86-66.04)/2,(90-50.8)/2
cube("Carrier PCB",(cx+33.02,cy+25.4,9.0),(66.04,50.8,1.6),green,.18)
for x,y in [(3.81,3.81),(3.81,46.99),(62.23,3.81),(62.23,46.99)]:
    cyl("Nylon fastening",(cx+x,cy+y,10),2.6,1.4,lidmat)
# XIAO Plus: nominal 17.8 x 21 mm, two seven-pin rows, USB toward J2/J3 pin 1.
# Geometry is illustrative and cannot establish actual fit.
for x in [10.16,25.4]:
    cube("XIAO female socket",(cx+x,cy+35.56,13.4),(2.6,17.78,5),black,.12)
    for i in range(7):
        y=cy+27.94+i*2.54
        cube("XIAO header pin",(cx+x,y,16.9),(.65,.65,6),gold,.03)
cube("XIAO ESP32-S3 Plus board",(cx+17.78,cy+35.56,19.5),(17.8,21,1.4),black,.15)
cube("XIAO USB-C proxy",(cx+17.78,cy+26.6,21.15),(8.6,5.8,2.6),metal,.25)
cube("XIAO IC proxy",(cx+17.78,cy+35,20.7),(7,7,1.2),metal,.2)
cyl("XIAO antenna connector proxy",(cx+21,cy+43.1,20.8),1.25,1.1,gold)
for x in [10.16,25.4]:
    for i in range(7):
        cyl("XIAO header pad",(cx+x,cy+27.94+i*2.54,20.22),.78,.08,gold)
def label(name, pos, size, material):
    c=bpy.data.curves.new(name,"FONT");c.body=name;c.align_x="CENTER";c.size=size;c.extrude=.01
    o=bpy.data.objects.new(name,c);bpy.context.collection.objects.link(o);o.location=pos;o.data.materials.append(material)
label("XIAO S3+",(cx+17.78,cy+41,20.25),1.6,lidmat)
cube("5V terminal",(cx+15.24,cy+7.62,14),(11,9,9),green,.5)
cyl("Capacitor",(cx+11.41,cy+19.05,15),4,10,black)
cyl("Cap top",(cx+11.41,cy+19.05,20),3.7,.3,metal)
for i in range(4):
    y=cy+8.89+10.16*i
    for dy in [0,3.81]:cube("Through-hole resistor",(cx+36.83,y+dy,11.3),(6.3,2.5,2.5),gold,.7)
    cube("Transistor",(cx+49.53,y+1.27,12.7),(5.2,3.6,5.7),black,1.0)
cube("Relay connector",(cx+60.96,cy+24.13,12.5),(2.7,15.2,5.0),black,.2)
# Relay module nominal 75 x55, long in Y, terminals facing right.
rx=86+(78-55)/2;ry=(90-75)/2
cube("Relay PCB",(rx+27.5,45,10.0),(55,75,1.6),blue,.18)
for i in range(4):
    y=ry+10+i*18.3
    cube("Relay",(rx+32,y,19),(19,15.5,15.3),relayblue,.65)
    cube("Screw terminal",(rx+50,y,16),(9,14,9.5),relayblue,.3)
    for dy in [-4.3,0,4.3]:cyl("Terminal screw",(rx+50,y+dy,21),1.6,.6,metal)
    cube("Optocoupler",(rx+15,y,12.6),(5,5,2.8),black,.3)
cube("Relay input",(rx+4,44,13),(2.8,15.2,4.6),black,.2)
# draw a flexible illustrative cable via beveled curve across matching notch.
def cable(pts):
    c=bpy.data.curves.new('Cable','CURVE');c.dimensions='3D';c.bevel_depth=1.6;c.bevel_resolution=4
    s=c.splines.new('BEZIER');s.bezier_points.add(len(pts)-1)
    for bp,co in zip(s.bezier_points,pts):bp.co=co;bp.handle_left_type='AUTO';bp.handle_right_type='AUTO'
    o=bpy.data.objects.new('6-wire harness (illustrative)',c);bpy.context.collection.objects.link(o);o.data.materials.append(black)
cable([(cx+61,cy+24,15),(78,44,23),(86,44,24),(96,44,23),(rx+4,44,16)])
cam.location=(265,-210,320);cam.data.ortho_scale=270;target(cam,(82,86,9))
scene.render.filepath=str(root/'docs'/'XIAO_Rev1.3_Interno.jpg');bpy.ops.render.render(write_still=True)
