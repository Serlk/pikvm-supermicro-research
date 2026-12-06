PiKVM enclosure v0.1 — dimensions in mm
Outer size assembled: 180 x 155 x 43. Base wall 2.5, floor 2.8, lid 3.
Base.stl / Lid.stl: print separately, as oriented in files.
Base.step / Lid.step: editable solid geometry for importing into FreeCAD.
PiKVM.FCMacro: execute in FreeCAD via Macro > Macros; creates native editable
Part boxes/cylinders and boolean operations, then prompts to save FCStd.
The macro has not yet been run in FreeCAD.
Lid is exported outside-face-down: flip about X for assembly; fan remains above Pi.
Layout coordinates on base, origin lower-left, XY in mm:
Pi PCB x91..176 y48..104, hole pitch 58 x 49, pilots 2.1 mm.
C779 PCB x9..59 y110..145, assumed hole pitch 43 x 28, pilots 2.1 mm.
Converter rails x8..78 y13..84; tie slots 3.5 mm wide.
USB-C cable bay in front of Pi: approximately 85 x 40 mm; use right-angle plug if necessary.
Right wall: shared USB-A/RJ45 opening; left wall: VGA cable/connector opening.
Front wall: USB cable exit; rear wall: HDMI or converter cable exit.
Lid screws: six M3, pilot 2.5 mm; fan 40 mm, hole pitch 32 mm.
Use PETG, 0.2 mm layers, 3-4 perimeters; supports may be needed over side openings.
Verify actual C779 hole pitch, PoE height, plug bend radii and converter fit before full print.
Fan: preferably top/external mount if PoE board does not leave 10 mm clearance internally.
Use a PiKVM-compatible USB data cable with VBUS isolated from the server when powered by PoE.
