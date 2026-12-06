import cadquery as cq, pathlib, math, trimesh, json
p=pathlib.Path(__file__).resolve().parent
W,D,H=165,105,51
T,F,L=2.5,2.8,3
B=lambda x,y,z,a,b,c:['box',x,y,z,a,b,c]
C=lambda x,y,z,r,h:['cyl',x,y,z,r,h]
base=[('add',B(0,0,0,W,D,H)),('cut',B(T,T,F,W-2*T,D-2*T,H))]
# Pi board x76..161 y39..95, ports toward +X; USB-C along y39
for s in [B(161.8,37,5.5,5,60,21),B(115,-1,8,24,5,15),B(-1,23,7,5,43,22),B(19,-1,12,25,5,16)]:base.append(('cut',s))
for x in [79.5,137.5]:
 for y in [42.5,91.5]:
  base += [('add',C(x,y,F,3.8,5)),('cut',C(x,y,F+.3,1.05,5.2))]
# converter universal rails with cable tie tunnels
for y in [16,36,56,76,88]:
 base.append(('add',B(9,y,F,56,7,4.5)))
 for x in [15,30,45,58]:base.append(('cut',B(x,y-.1,F+.8,4,7.2,2.3)))
# cable tie bridges within front bay
for x in [84,140]:
 base += [('add',B(x,13,F,12,8,5)),('cut',B(x+4,12.9,F+1,4,8.2,2.5))]
mounts=[(6.5,6.5),(W-6.5,6.5),(6.5,D-6.5),(W-6.5,D-6.5),(72,6.5),(72,D-6.5)]
for x,y in mounts:base += [('add',C(x,y,F,4.3,H-F)),('cut',C(x,y,H-10,1.25,11))]
# sidewall vents; leave solid around openings and screw bosses
for x in range(15,151,10):
 for y in [-1]:
  if y==101 and (15<=x<=45 or 65<=x<=75):continue
  if y==-1 and 65<=x<=75:continue
  base.append(('cut',B(x,y,34,4,5,10)))
for y in [14,29,44,59,74,89]:
 base.append(('cut',B(-1,y,35,5,4,9)))
# Reinforced cable-free rear mounting wall (y=105). HDD magnets on their steel backplates.
# Two flat mounting zones 62 x 36 mm; universal horizontal slots for M3/M3.5 bolts.
for x in [10,88]:
 base.append(('add',B(x,100,8,62,5,36)))
 for z in [15,34]:
  for dx in [5,35]:
   base.append(('cut',B(x+dx,99,z,22,7,3.8)))
# top and front ventilation remain open when wall is against steel.
# bottom intake slots below Pi and in cable bay, not under pillars
for x in [90,100,110,120,130,148]:
 for y in [50,70]:base.append(('cut',B(x,y,-1,4,13,5)))
# Lid designed directly in assembly XY, z is inward depth from outer face.
lid=[('add',B(0,0,0,W,D,L))]
for x,y in mounts:lid.append(('cut',C(x,y,-1,1.65,5)))
# C779 x75..125 y52..87; HDMI faces -X. Board mounts underside, holes assumed 43x28.
for x in [78.5,121.5]:
 for y in [55.5,83.5]:
  lid += [('add',C(x,y,L,3.5,5)),('cut',C(x,y,L+.6,1.05,5))]
# fan mounted externally on top, 40 mm footprint, 32 mm hole pitch
for x in [128,160]:
 for y in [51,83]:lid.append(('cut',C(x,y,-1,1.65,5)))
for i in range(-15,16,5):
 half=math.sqrt(17**2-i*i)-1
 lid.append(('cut',B(144+i-1.25,67-half,-1,2.5,2*half,5)))
# open vent pattern over converter and around PoE; leave C779 bosses solid
for x in range(15,65,10):
 for y in [19,36,53,70,85]:lid.append(('cut',B(x,y,-1,5,10,5)))
for x in [82,94,106,118,130,142]:
 for y in [15,30]:lid.append(('cut',B(x,y,-1,5,10,5)))
# locating tabs, avoiding corner screws and side openings
for x,y,a,b in [(18,2.9,37,2),(83,2.9,28,2),(18,100.1,37,2),(86,100.1,50,2),(2.9,72,2,15),(160.1,12,2,16)]:lid.append(('add',B(x,y,L,a,b,2)))
# Reflect y for print orientation; assembly is rotation around X + translation (0,D,H+L).
def mirror(s):
 k,x,y,z,*v=s
 return [k,x,D-y-(v[1] if k=='box' else 0),z,*v]
lid=[(a,mirror(s)) for a,s in lid]
ops={'Base':base,'Lid':lid}
vol={}
def solid(s):
 k,x,y,z,*v=s
 return cq.Solid.makeBox(*v,cq.Vector(x,y,z)) if k=='box' else cq.Solid.makeCylinder(*v,cq.Vector(x,y,z))
for name,seq in ops.items():
 shape=None
 for action,s in seq:
  obj=solid(s);shape=obj if shape is None else (shape.fuse(obj) if action=='add' else shape.cut(obj))
 shape=shape.clean(); assert shape.isValid() and len(shape.Solids())==1
 cq.exporters.export(shape,str(p/(name+'.stl')),tolerance=.045,angularTolerance=.12)
 cq.exporters.export(shape,str(p/(name+'.step')))
 m=trimesh.load(p/(name+'.stl'));assert m.is_watertight and m.is_winding_consistent and len(m.split())==1
 vol[name]=shape.Volume(); print(name,vol[name],m.bounds.tolist(),flush=True)
 if name=='Lid':
  asm=shape.rotate((0,0,0),(1,0,0),180).translate((0,D,H+L))
  cq.exporters.export(asm,str(p/'Lid_assembled.step'))
(p/'validation.json').write_text(json.dumps(vol,indent=2))
# Native FreeCAD boolean feature tree. Geometry same as exports.
macro='''# -*- coding: utf-8 -*-
# PiKVM v0.3. Run in FreeCAD Macro > Macros > Execute.
import FreeCAD as App, Part
from FreeCAD import Vector
D=App.newDocument("PiKVM_v03")
OPS = '''+repr(ops)+'''
for name,seq in OPS.items():
    prev=None
    for i,(action,s) in enumerate(seq):
        kind,x,y,z,*v=s
        obj=D.addObject("Part::Box" if kind=="box" else "Part::Cylinder",name+"Tool%03d"%i)
        obj.Label=name+" / "+action+" / "+str(i)
        if kind=="box": obj.Length,obj.Width,obj.Height=v
        else: obj.Radius,obj.Height=v
        obj.Placement.Base=Vector(x,y,z)
        if prev is None: prev=obj; continue
        result=D.addObject("Part::Fuse" if action=="add" else "Part::Cut",name+"Op%03d"%i)
        result.Base=prev; result.Tool=obj; result.Refine=True
        prev.Visibility=False; obj.Visibility=False; prev=result
    prev.Label=name+" (print orientation)"
    if name=="Lid":
        link=D.addObject("App::Link","LidDisplay")
        link.setLink(prev); link.LinkPlacement=App.Placement(Vector(0,105,54),App.Rotation(Vector(1,0,0),180))
        prev.Visibility=False
        link.Label="Lid (assembled)"
        link.Visibility=False
        printlink=D.addObject("App::Link","LidPrintDisplay")
        printlink.setLink(prev); printlink.LinkPlacement.Base=Vector(175,0,0)
        printlink.Label="Lid (print preview)"
D.recompute()
if App.GuiUp:
    Gui.activeDocument().activeView().viewAxonometric()
    Gui.activeDocument().activeView().fitAll()
    try:
        from PySide import QtWidgets
    except ImportError:
        from PySide2 import QtWidgets
    path,_=QtWidgets.QFileDialog.getSaveFileName(None,"Save editable PiKVM model","PiKVM_v03.FCStd","FreeCAD (*.FCStd)")
    if path: D.saveAs(path if path.endswith(".FCStd") else path+".FCStd")
'''
(p/'PiKVM_v03.FCMacro').write_text(macro)
