# Smart Wheel v0.1 print guide

Prototype release for the grass-wheel module. The PETG core is 120 × 55 mm. Twelve replaceable 8 mm TPU treads bring the assembled diameter to 136 mm. This package includes the reinforced swept spokes and center mounting ring.

## Drawings

- [Exploded assembly](views/exploded-view.png)
- [Illustrated printed-parts sheet](views/printed-parts.png)
- [Editable FreeCAD assembly](../../cad/SmartWheelV3.FCStd)
- [Assembly geometry checks](../../cad/geometry-report.txt)

## Files and quantities

Each STL contains one object. Import in **millimeters at 100% scale**. The dimensions below are in the supplied build orientation. The tread underside shown on the parts sheet is another view of the same TPU file.

| STL | Per wheel | Four wheels | Functional material | Exported size in mm |
| --- | ---: | ---: | --- | --- |
| [Carrier](models/carrier.stl) | 1 | 4 | PETG | 72.8 × 83.5 × 32 |
| [Swept-spoke wheel core](models/wheel-core.stl) | 1 | 4 | PETG | 120 × 120 × 55 |
| [Hub and magnet arm](models/hub-magnet-arm.stl) | 1 | 4 | PETG | 36 × 46 × 16 |
| [Motor snap cap](models/motor-snap-cap.stl) | 1 | 4 | PETG | 15.5 × 25.2 × 17.3 |
| [Replaceable V-tread](models/tpu-v-tread.stl) | 12 | 48 | TPU | 16.03 × 13.5 × 44 |
| [Compliant motor pad](models/optional-compliant-motor-pad.stl) | 1 if printed | 4 if printed | Flexible TPU or compliant sheet cut to fit | 8 × 12 × 1 |
| [Interior backing plate](models/optional-chassis-backing-plate.stl) | 1 if printed | 4 if printed | Stiff printed or sheet material | 48 × 44 × 2 |

Hardware, electronics and the cardboard chassis are represented in the exploded drawing. Use the corresponding purchased or fabricated parts for those items.

## Slicing and first prototype

The meshes reopened as single watertight components in FreeCAD 1.1.4. Every STL produced extrusion toolpaths in PrusaSlicer 2.9.5 without reported slicer warnings. The generic FFF screen used a 254 mm cubic build space, 0.4 mm nozzle, 0.20 mm layers, four perimeters and 20% infill. Supports were generated for the carrier, wheel, hub, snap cap and tread. Use the actual printer and filament profiles and inspect support removal access around the snaps, bearing seats and tread sockets. [Mesh validation](mesh-validation.json) · [Slice validation](slice-validation.json)

1. Print one wheel core and one TPU tread first. Check both stud heads seat and can be released without tearing. Confirm the 20 mm wheel-to-hub opening and three screw holes against the actual hub.
2. Test the carrier with the actual bearings, motor and PCBs. Check bearing-seat fit, driver access and repeated snap engagement before printing the remaining carriers.
3. For the first loaded rover, check the 30 N radial working load, the 50 N radial proof load, and the 15 N side load on a rigid fixture before grass trials. Inspect for cracking, permanent set, tread withdrawal and binding. Weigh the assembled module against the 150 g target. [Engineering notes](../../docs/engineering.md)

The package is for prototype printing. Printer-specific fit, load capacity, and grass performance are still pending physical tests.

## Novi Public Library iCube

Novi's request service accepts **one STL object per request**, uses **PLA only**, and requires the object to fit inside **10 × 10 × 10 inches (254 mm per axis)** and the job to take **under 15 hours**. Its equipment page lists a Bambu Lab P1S and H2C. Use the service limits for submission. Staff quote the job and handle their own slicing. The requester removes any required support material. [Library printing policy](https://www.novilibrary.org/3dprinting/) · [iCube equipment](https://novilibrary.org/icube/red-equipment/)

| PLA fit-check STL | Local estimated time per object |
| --- | ---: |
| Wheel core | 6 h 27 min |
| Carrier | 4 h 22 min |
| Hub and magnet arm | 46 min |
| Motor snap cap | 12 min |
| Optional backing plate | 28 min |

The five rigid models fit the published build space and each PLA screening time is below 15 hours. Use PLA prints for dimensional fit checks on this prototype, especially for the snaps and load-bearing parts. Print the functional structural parts in PETG and use a TPU-capable printer for the treads and optional flexible pad. The estimates above come from the generic profile. Final timing and acceptance depend on the Library's own slice. [Novi 3D printing request form](https://novilibrary.org/3dprinting/3d-printing-request-form/)
