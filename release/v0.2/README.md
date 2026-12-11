# Smart Wheel v0.2 mechanical prototype release

The approved v0.2 mechanical assembly combines the enlarged PCB clips, split electronics carrier and Nano tray, board reference geometry, and continuous TPU tread. The wheel has a 120 × 55 mm PETG core and a nominal assembled diameter of 136 mm.

## CAD and drawings

- [Editable FreeCAD assembly](cad/SmartWheel-v0.2.FCStd) and [nominal geometry report](cad/geometry-report.txt)
- [Individual FreeCAD part files](cad/parts/) and [part manifest](cad/part-manifest.json)
- [Exploded assembly](views/assembly-exploded.png), [printed-parts sheet](views/printed-parts.png), [carrier exploded view](views/carrier-exploded.png), [Nano clip detail](views/nano-clip-detail.png), and [installed board locations](views/board-locations.png)
- [DRV8871](cad/references/DRV8871-Reference.FCStd), [MT3608](cad/references/MT3608-Reference.FCStd), and [A3144](cad/references/A3144-Reference.FCStd) reference CAD
- [Wiring diagram](views/wiring-diagram.png) and [provisional harness CAD](cad/references/SmartWheel-Wiring.FCStd). The harness uses the earlier board layout and requires a routing review for this carrier.
- [N20 motor reference photo](views/n20-motor-terminal-end.jpeg)
- [v0.1 drive assembly guide](SmartWheel-v0.1-Drive-Assembly-Guide.pdf) for the shared motor, coupling, shaft, collars, hub, and bearing sequence. Use the v0.2 drawings for the board tray and tread.

## Print files

Import in millimeters at 100% scale. The bearings, motor, electronics, magnet, shafts, coupling, and fasteners are purchased hardware.

| STL | Per wheel | Four wheels | Material | Exported size in mm |
| --- | ---: | ---: | --- | --- |
| [Carrier](models/carrier.stl) | 1 | 4 | PETG | 72.5 × 84.85 × 32 |
| [Removable Nano tray](models/nano-tray.stl) | 1 | 4 | PETG | 48.6 × 33.1 × 12.5 |
| [Swept-spoke wheel core](models/wheel-core.stl) | 1 | 4 | PETG | 120 × 120 × 55 |
| [Hub and magnet arm](models/hub-magnet-arm.stl) | 1 | 4 | PETG | 36 × 46 × 16 |
| [Motor snap cap](models/motor-snap-cap.stl) | 1 | 4 | PETG | 15.5 × 25.2 × 17.3 |
| [Continuous V-tread band](models/tpu-v-tread-band.stl) | 1 | 4 | TPU | 136 × 136 × 44 |
| [Optional compliant motor pad](models/optional-compliant-motor-pad.stl) | 1 if printed | 4 if printed | Flexible TPU or compliant sheet | 8 × 12 × 1 |
| [Optional interior backing plate](models/optional-chassis-backing-plate.stl) | 1 if printed | 4 if printed | PETG or stiff sheet | 48 × 44 × 2 |

## Validation and first print

All eight STLs reopened as single watertight meshes and generated extrusion toolpaths in PrusaSlicer 2.9.7 using a 0.4 mm nozzle and 0.20 mm layers. The CAD checks pass for modeled board capture, release travel, shaft alignment, and full-rotation clearance. [Mesh validation](mesh-validation.json) · [Slice validation](slice-validation.json)

The revised PCB clips use a 1.80 mm arm, 0.60 mm under-arm gap, and 2.60 mm long hook with 0.60 mm nominal board-edge engagement. Check clip detail and support removal in the X3D slice before printing multiple carriers. On the first print, test board insertion and release, tread stud seating, and free rotation. Physical fit and loaded operation remain unverified.

The N20 body measures 26 × 12 × 10 mm and reaches 27 mm locally at the wire solder point. Rear-stop clearance, wire exit, physical fit, and loaded operation still need verification.

Use X3D Studios' Standard PETG profile for the carrier and tray check, with a 0.4 mm nozzle and 0.20 mm layers. [Local slice screen](clip-slice-screen.json) · [X3D print settings](https://x3dstudios.com/docs/file-formats) · [X3D fit guidance](https://x3dstudios.com/docs/farm/quality)

The carrier retains the optional J1 adapter mount from the approved CAD. Leave it empty if using the two-pin JST-XH power pigtail and a separate UART harness.
