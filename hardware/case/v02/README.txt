PiKVM v0.2 — compact stacked layout (all dimensions mm)
Assembled size 165 x 105 x 54 (without external fan). Walls 2.5, floor 2.8, lid 3.
Base.stl and Lid.stl are ready in print orientation; no mirroring required.
Base.step and Lid.step are editable solid models in print orientation.
Lid_assembled.step is the lid in its assembled position relative to Base.step.
PiKVM_v02.FCMacro creates native editable FreeCAD boxes, cylinders, fusions and
cuts. Run via Macro > Macros > Execute, then save FCStd using the dialog.
The macro has not yet been run in FreeCAD.

Placement: origin at lower-left outside base, XY in mm.
Pi PCB x76..161 y39..95, holes x79.5/137.5 y42.5/91.5, pilot dia 2.1.
PoE HAT stays on the Pi. Measure maximum PoE height before printing.
C779 PCB x75..125 y52..87, mounted upside down under the lid, HDMI pointing
left toward VGA converter. Hole pitch assumed 43 x 28, pilot dia 2.1.
Bosses extend 5 mm under lid; PCB assumed 1.6 mm, components up to 7 mm
below PCB, giving lowest C779 point z37.4 from outer bottom. Keep PoE top
below z33 (absolute from bottom), or increase height / adjust mounting.
Leave slack in the CSI ribbon so lid can be removed; use insulation where needed.
Converter rails x9..65 y16..95, 4mm tie tunnels. Approx 60 x 80 mounting zone;
actual converter and plug clearance must be checked. VGA opening on left.
Internal HDMI cable from converter to C779, short flexible/right-angle plug
recommended. Rear opening is a cable feed-through for alternative HDMI source,
not a fixed HDMI socket. No external HDMI loop needed for internal converter.
Front cable bay nominal 35 mm depth for USB-C to USB-A cable; exit front wall
24 x 15. Use PiKVM-compatible USB data cable isolating VBUS from server.
Fan 40 x 40 (32 pitch), intended outside lid; use short screws or check clearance.
Six lid screws M3, board screws M2.5; pilot holes intended for threading plastic.
PETG, 0.2mm, 3-4 perimeters. Supports may be needed on side windows and tie tunnels.
CAD solids valid, STL meshes watertight and single connected bodies. Physical fit
and FreeCAD macro execution not tested. Test dimensions before full print.
