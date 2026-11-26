# Smart Wheel print guide for the next release

This guide uses the v0.1 models as its baseline. The grass wheel has a 120 mm PETG core, a 55 mm axial width, and twelve replaceable 8 mm TPU treads for a 136 mm assembled diameter. [Released v0.1 package](../release/v0.1/README.md) · [Printed-parts sheet](../release/v0.1/views/printed-parts.png) · [Exploded view](../release/v0.1/views/exploded-view.png)

## What each part does

The dimensions are the STL bounding boxes in the supplied build orientation. Import at **100% scale in millimeters**. The quantities are for one wheel module and a complete four-wheel rover.

| Part | Description and first fit check | Functional material | One wheel / 4WD | STL size in mm |
| --- | --- | --- | ---: | --- |
| [Reinforced carrier](../release/v0.1/models/carrier.stl) | Stationary frame. It holds both bearings, cradles the N20 motor, carries the snap-in electronics mounts, and bolts to the chassis. Check bearing seating, motor fit, PCB snaps, and access to the coupling screws. | PETG | 1 / 4 | 72.8 × 83.5 × 32 |
| [Swept-spoke wheel core](../release/v0.1/models/wheel-core.stl) | Rigid wheel body. Six curved spokes connect the rim to a reinforced center ring. The rim has sockets for twelve treads. Check the 20 mm hub opening, three mounting holes, and one tread fit. | PETG | 1 / 4 | 120 × 120 × 55 |
| [Hub and magnet arm](../release/v0.1/models/hub-magnet-arm.stl) | Couples the wheel core to the 5 mm output shaft and holds the rotating Hall magnet. Check the shaft fit, three wheel fasteners, and magnet seating. | PETG | 1 / 4 | 36 × 46 × 16 |
| [Motor snap cap](../release/v0.1/models/motor-snap-cap.stl) | Removable U-shaped cap. Its two latches engage the carrier and its rear tabs limit motor movement. Check that both latches seat and release without whitening or cracking. | PETG | 1 / 4 | 15.5 × 25.2 × 17.3 |
| [Replaceable V-tread](../release/v0.1/models/tpu-v-tread.stl) | Flexible traction shoe. Two studs snap into the rim and the raised V rib grips the grass. Check that both stud heads seat and that one shoe can be removed without tearing before printing the set. | TPU | 12 / 48 | 16.03 × 13.5 × 44 |
| [Compliant motor pad](../release/v0.1/models/optional-compliant-motor-pad.stl) | Thin cushion between the motor and the cap. It takes up fit variation and should compress slightly with both latches seated. If the 1 mm pad leaves play with the cap seated, cut a thicker pad from suitable flexible sheet. | Flexible TPU or compliant sheet | 1 / 4 if printed | 8 × 12 × 1 |
| [Interior chassis backing plate](../release/v0.1/models/optional-chassis-backing-plate.stl) | Plate inside the chassis, opposite the carrier flange. It spreads the four mounting screw loads across the panel. Check bolt alignment and panel clearance. It can also be made from suitable stiff sheet. | Stiff printed or sheet material | 1 / 4 if printed | 48 × 44 × 2 |

The motor, boards, bearings, shafts, magnet, and fasteners shown in the exploded view are separate components.

## Novi Public Library form

Submit **one form per distinct STL**, with one object in the file. Enter additional copies of the same part in **Number of Copies Needed**. For a first fit check, submit the wheel core and carrier on **two forms with one copy each**. Novi's service uses PLA and accepts parts within 254 × 254 × 254 mm with a print time under 15 hours. Staff quote and slice each request, and the requester removes supports. Use the PLA parts for dimensional checks. Print the functional structural parts in PETG and the treads and any printed motor pad in flexible material. [Novi request form and policy](https://novilibrary.org/3dprinting/3d-printing-request-form/)

### Notes to paste into the form

Use the note that matches the uploaded STL. The library form has a separate field for the copy count.

| STL | Copy-ready note |
| --- | --- |
| `carrier.stl` | Smart Wheel carrier for a PLA fit check. Print at 100% scale in millimeters. Expected size: 72.8 × 83.5 × 32 mm. Supports are fine if needed. |
| `wheel-core.stl` | Smart Wheel swept-spoke wheel core for a PLA fit check. Print at 100% scale in millimeters. Expected size: 120 × 120 × 55 mm. Supports are fine if needed. |
| `hub-magnet-arm.stl` | Smart Wheel shaft hub and magnet arm for a PLA fit check. Print at 100% scale in millimeters. Expected size: 36 × 46 × 16 mm. Supports are fine if needed. |
| `motor-snap-cap.stl` | Smart Wheel motor cap for a PLA fit check. Print at 100% scale in millimeters. Expected size: 15.5 × 25.2 × 17.3 mm. Supports are fine if needed. |
| `optional-chassis-backing-plate.stl` | Smart Wheel chassis backing plate for a PLA fit check. Print flat at 100% scale in millimeters. Expected size: 48 × 44 × 2 mm. |

## Carry forward to the next release

The linked v0.1 meshes and slicer reports verify the current baseline. Refresh the STL links, dimensions, quantities, views and slicer checks if the geometry changes. Before a loaded grass trial, check the PETG carrier and wheel at 30 N radial working load, 50 N radial proof load and 15 N side load, and check tread retention and assembled weight. [Mesh validation](../release/v0.1/mesh-validation.json) · [Slice validation](../release/v0.1/slice-validation.json) · [Engineering test notes](engineering.md)
