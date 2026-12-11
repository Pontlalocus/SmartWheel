# Engineering decisions and mechanical review

## CAD environment

Windows FreeCAD 1.1.4, revision 4fd3bf320, was detected and its version confirmed at runtime.

- Desktop executable is `C:\Program Files\FreeCAD 1.1\bin\freecad.exe`.
- Console executable is `C:\Program Files\FreeCAD 1.1\bin\freecadcmd.exe`.
- FreeCAD ran the project FCMacro when launched with the macro path as its file argument. The report records GUI execution, and the output FCStd contains the saved GUI appearance data.

## Layout decisions

- The stationary PETG carrier supports both bearings so wheel loads can pass through the 5 mm shaft and bearings into the carrier. The rigid coupling transfers torque from the integral N20 D-shaft. The motor housing stays fixed.
- The wheel, hub, independent shaft, coupling, magnet and two shaft collars turn together. The integral motor output stub turns inside the fixed motor housing. Bearing envelopes represent the fixed outer mounting surfaces and leave the internal race motion implicit.
- The wheel width parameter extends the rim outboard from the web at X = 0. The inboard stack and Hall sensor remain in place.
- The single magnet is recessed into the rotating hub arm and crosses the stationary Hall package once per turn. The nominal package gap is 1 mm. Magnet polarity, sensor switching distance and alignment with the sensing element require a bench check.
- The holeless motor uses a removable PETG snap cap. M3 hardware secures the hub and chassis. Electronics use provisional printed snap mounts. Strain relief and optional TPU traction require mechanical review.
- Before adding the hub flange, the three PETG features totaled approximately 75.3 cm³, or 96 g at an assumed density of 1.27 g/cm³. The 150 g assembled target remains unverified pending print settings and weighed hardware.
- A positive-volume overlap check covers the displayed position. Continuous conservative swept envelopes check stationary interference with the wheel, hub arm, magnet boss, coupling and collars. The nominal drawing includes 2 mm coupling radial clearance and 2 mm between shaft ends. These checks use ideal envelopes and omit tolerance, cable routing and deformation.

## Mechanical review items

1. Measure the actual parts and validate coupling engagement, motor mounting, collar access, fit tolerances and axial retention. The provisional axial shims leave 0.10 mm nominal clearance per side. Decide how to set endplay and retain each bearing and the hub without binding.
2. Review shaft loads, bearing spacing, housing attachment and wheel retention with the expected robot mass and maneuver loads.
3. Check wiring and mating connector clearance and verify motor supply current and boost-converter capacity. Bench-test the Hall signal at the chosen gap.
4. Weigh the module and test starts, turns and traction on grass with the intended chassis load. Evaluate optional TPU treads after the baseline test.
5. Record mechanical assembly approval before generating manufacturing STL files.

## Preliminary mechanical review of the initial layout

The following results describe the initial 7 mm bearing-span layout and use nominal CAD dimensions.

| Check | Result | Required before approval |
| --- | --- | --- |
| Radial load path | Bearing centers are at X = -15.5 and -8.5 mm. A radial force applied at the wheel midplane (X = 27.5 mm) has 36 mm of overhang beyond the front bearing. In a simple two-support static model, the front and rear reactions are 6.14 and 5.14 times that force in opposite directions. | Establish the chassis load and expected impact loads. Review a wider bearing span or move the bearings closer to the wheel load plane, then check the shaft, bearings and printed carrier. The midplane model is an assumed load case. |
| Coupling engagement | Nominal insertion is 8 mm for the N20 shaft and 5 mm for the output shaft, with 2 mm between the shaft ends. | Measure both usable bore depths, the motor shaft flat and the actual screw positions. Verify torque retention and driver access before deciding the carrier access geometry. |
| Axial travel and Hall clearance | Each collar starts 1 mm from the adjacent bearing face. If the output stack could move independently, inboard travel up to the front collar would consume the 1 mm Hall gap at magnet alignment. The rigid coupling may constrain this travel through the motor shaft. | Define bearing outer-race retention and locate the output shaft against the inner races using verified contact geometry. Avoid relying on the gearmotor for axial location. Verify minimum Hall clearance under tolerance and load. |
| Assembly and service | The rear bearing seat, rear collar and coupling share the motor-side bore. The 14 mm service bore leaves 2 mm nominal radial clearance around the coupling and models no cross-access for a radial driver. | Select the coupling and collars, confirm the installation order and verify fastener and tool access with the motor installed. |
| Torque transfer and wheel retention | CAD shows nominal coaxial mating surfaces at the hub and wheel. The shaft-to-hub and hub-to-wheel fasteners are undefined. | Define positive drive and axial retention at both interfaces. Check insert wall thickness, fastener access and the rotor sweep after adding the hardware. |

## Wider bearing layout

The rear bearing center moved inboard 14 mm to X = -29.5 mm, giving a 21 mm span. The rear collar, coupling and motor moved inboard with it, and the carrier and 5 mm shaft extend 14 mm farther inboard. The front bearing, wheel, magnet, Hall sensor and electronics keep their previous locations. Check the additional inboard envelope against the robot chassis.

With the same assumed wheel-midplane load and 36 mm overhang, the static reactions are now 2.71 and 1.71 times the applied force at the front and rear bearings, respectively, in opposite directions. This reduces the modeled front reaction by about 56%. Bearing ratings, shaft deflection, carrier stiffness and impact loads still require verification against the selected parts and loaded chassis.

In the first wider-span layout, each collar had a 0.30 mm nominal gap to its adjacent bearing face. If the shaft reaches the inboard collar stop, the nominal Hall package clearance is 0.70 mm. That calculation assumes the collar can bear on the inner race without rubbing the seal or outer race. Confirm race-contact geometry, retention, operating endplay, tolerances and service access before detailing the hardware. Shaft insertion and coupling radial clearance stay at their original nominal values.

## Provisional axial stops

Each collar moved 0.30 mm away from its bearing to make room for a 0.50 mm shim. The shims sit against the collar faces and are intended to transmit axial load to the bearing inner races. The nominal remaining travel is 0.10 mm per direction, and the Hall package has 0.90 mm of nominal clearance at the inboard stop. The macro checks both shim solids for alignment and full-rotation interference in the nominal assembly.

The shim diameters are provisional. Measure the accessible inner-race face and seal recess on the selected 685-2RS before selecting washers. Confirm that the shims clear the seals and stationary outer races, that the carrier captures the outer races axially, and that the rigid coupling allows assembly with the collars set without preloading the motor gearbox.

## Provisional hub fastening

A hub flange behind the wheel web carries three M3 inserts on alternating spokes. Three screws enter from the inboard face of the wheel. Install the wheel screws while the rotor is off the stationary carrier. The radial M3 set screw bears on a local flat on the 5 mm output shaft to locate the hub and resist slip. The set screw is accessed from within the outboard rim opening. Confirm tool clearance with the chosen screw and driver.

The geometry report covers the fastener envelopes and screw-head sweep. Verify heat-set insert pocket dimensions and surrounding PETG strength, screw engagement, hub runout and torque retention on actual parts. The set screw concept depends on clamping and the machined flat. Test it under reversing drive loads before approving the hub. Electronics and chassis attachment details remain open.

The flange revision brings the three modeled PETG parts to 79.0 cm³, equivalent to about 100 g of solid PETG at 1.27 g/cm³. The assembled mass remains open pending print settings and measured hardware.

## Drive-side service access

Three top access ports let a straight driver reach the nominal coupling and rear collar screw positions. Rotate the shaft by hand until the target screw faces its port. The driver clearance check models the tool down to the target outer surface. The screw recesses and insertion angles are hardware-dependent and remain open.

The original ports left 2.4 mm of axial material between the closest pair at the top face. Review carrier stiffness around the ports and check installed chassis and wiring clearance before freezing their locations. Confirm the actual screw positions and required driver diameter before sizing the openings for a print.

## Bearing outer-race retention

Each bearing now sits between a carrier shoulder and a provisional stationary snap-ring envelope. The retaining rings overlap the bearing face by 0.30 mm radially and leave 0.20 mm nominal radial clearance around the rotating collars. The rear collar moved 0.80 mm toward the motor and its shim grew by the same amount, preserving the nominal shim stops and Hall clearance. The smaller rear collar port leaves 0.90 mm nominal axial separation from the rear groove.

Install and remove the rear bearing retainer from the motor side with the drivetrain withdrawn. The front retainer is accessed with the wheel assembly removed. Both CAD rings are closed envelopes. Select real split rings, check their installed and compressed dimensions and plier access, and verify that their bearing contact stays on the outer race and clears the seal. The shoulder contact, groove strength in printed PETG, and axial bearing fit require physical verification.

## Holeless N20 motor mount

The PETG carrier extends under the motor as a saddle. Side rails react motor torque through the rectangular housing. A removable cap uses two integral cantilever hooks that engage catches in the carrier. A compliant pad installed between the cap and motor takes up body variation. A front shoulder and two rear corner tabs on the cap limit axial movement, so motor retention does not rely on pad friction alone.

This mount was chosen for a motor with no threaded holes. It avoids modifying the housing, provides a repeatable seat and can be serviced from above. The rear tabs leave the middle of the terminal end open. Verify the specific terminal and wire exit geometry, make sure the cap bears on the metal housing, and choose a pad whose free thickness gives light compression in the modeled gap. Bench-check snap retention and PETG temperature during a loaded run.

For service, disconnect the wires, loosen the motor-side coupling screw through its port, flex both latch tips outward just enough to clear the catches, and lift off the cap and pad. Pull the motor straight rearward until its shaft clears the coupling. Reserve at least 9 mm of rearward travel in the chassis, plus room for the wires and hands. The geometry check covers the nominal motor and shaft withdrawal envelope after the cap is removed and coupling released.

The wheel, hub, extended carrier and cap total 82.7 cm³ of modeled PETG. At 1.27 g/cm³, the solid PETG equivalent is approximately 105 g. The assembled mass target still requires measured parts and print settings.

## Square chassis attachment

The available history in David Engineering project identifies the original cardboard rover and proposes M3 hardware for wheel-to-chassis mounting. It gives no dimensioned body or existing hardpoint pattern. The square body is represented here by a local floor panel with an assumed thickness. David's project files are independent of this CAD.

The carrier extends downward into a flat, four-point mounting flange. Two ribs transfer bearing loads into the flange. Four M3 screws enter from inside the vehicle, pass through a broad backing plate and the vehicle panel, and thread into brass inserts in the carrier. The backing plate spreads bolt load across the panel and the rectangular bolt pattern resists twisting. Use a stiff, lightweight backing plate and tighten only enough to seat the joint without crushing the panel. This mount assumes an accessible horizontal body panel near the outer edge. The carrier sits above its exterior face and the wheel runs outside the body edge. The screws are reached from the interior below the panel.

Use the flange as the drilling template only after verifying the panel thickness, usable flat area, edge distances, internal access and wheel-to-body clearance at all four corners. Check that the body has a load path from the backing plate to its walls or frame and test the joint for tear-out and loosening under drive reversals and wheel impacts. A weak or damaged panel needs reinforcement tied into the frame before testing. Match screw length to the measured stack and leave bottoming clearance in the inserts. The transparent chassis panel is a fit reference, and the backing plate is on its inner face.

FreeCAD checks all four drive-tool paths from inside the nominal panel stack and includes the panel and backing plate in the stationary interference checks. The wheel module now contains about 92.0 cm³ of modeled PETG (117 g at an assumed 1.27 g/cm³). This excludes the chassis backing and actual purchased hardware. Weigh the complete wheel module before accepting the 150 g target.

## Printing and validating the snap cap

The snap arms have 0.8 mm root fillets and ramped entry faces. The hooks engage by 0.6 mm per side. The cap can rebound 0.2 mm from the press stop to the latched height. Choose a compliant pad that remains lightly compressed across the nominal 1.0 to 1.2 mm gap.

A rectangular cantilever estimate gives 1.94% strain for 1.00 mm deflection, including a 0.25 mm fit allowance and 0.15 mm release margin. The 2% threshold is a provisional geometry screen. Printed PETG strength, fatigue and creep require physical checks. [BASF Snap-Fit Design Manual](https://s3.amazonaws.com/gc-p/files/128687/Snap-Fit%20Design%20Manual.pdf)

After mechanical approval, print the cap with CAD X perpendicular to the bed so the arm lengths lie within the layer plane. Check the slicer preview for continuous toolpaths and a solid section through each arm and fillet. Print a cap and matching catch sample with the intended PETG and settings. Repeat installation and release and inspect for cracking or permanent spread. Confirm both hooks stay engaged after a warm loaded run and repeated drive reversals.

## Header wiring clearance

The external interface uses five positions from a straight 2.54 mm breakaway strip. CAD places the header on a small provisional adapter supported along its edges, with an opening through the shelf for solder tails and wires. The DRV8871 and MT3608 shelves also have solder-side relief windows. Toggle the **Provisional wiring clearance envelopes** group contents to inspect the reserved spaces. The geometry report checks those spaces against the nominal solids.

Before detailing the harness, measure the actual soldered pin protrusion, mated connector stack, and insulated wire diameter and bend radius. Check the board mounting orientation, pad locations and wire routing through the chassis. Add strain relief to the carrier to protect the solder joints when the harness is pulled or unplugged. The snap fit, solder-side clearance and wire routing remain pending measured parts.

## Snap-mounted electronics and rounded parts

Two ribs extend the positive-Y side of the carrier to support the Arduino Nano above the existing electronics. The Nano mounts with the USB end facing the motor. The Nano, DRV8871, MT3608, Hall breakout and five-pin header adapter each use two printed edge hooks and end stops. Press each board into its cradle and flex the hooks outward for removal. The Hall sensing package retains its existing location relative to the magnet.

Each PCB hook has 0.40 mm nominal engagement, a ramped entry and a 0.50 mm root radius. The screening estimate is 1.72% beam strain at 0.65 mm deflection. This is a CAD design check. Confirm solder tails, long-edge strip clearance and actual PCB thickness with the populated boards. Check clip retention and fatigue on an approved PETG test print, and inspect the slicer for layer paths along the beams and support around the overhangs. Keep harness strain off the boards. The Nano is modeled once in this wheel module. The vehicle-level controller arrangement remains an integration decision.

The wheel rim and spokes, hub, carrier, motor cap, pad and chassis backing have 0.50 mm corner rounds. The motor cap snap roots retain their 0.80 mm fillets. Fit-critical edges at bearing seats, insert pockets, mounting faces and retaining ledges retain their nominal geometry. The wheel, hub, carrier and cap total about 94.7 cm³ of PETG geometry, or about 120 g at the assumed 1.27 g/cm³ density. The assembled mass still requires verification.

## Carrier robustness review

The most vulnerable features in the previous CAD were the long Nano bridges, abrupt transitions from the bearing housing to the chassis flange, and material around the rear bearing groove and driver ports. The updated carrier uses two deeper, tapered Nano gussets, flared chassis supports, and two reinforcing ribs beside the rear service ports. The ribs keep the driver path open. Thin snap arms remain flexible by design and need their own retention tests.

### Loads for the first bench test

Assume a 2.0 kg fully loaded rover, a short-duration wheel load three times static weight, and one wheel taking half that load over a bump. The resulting radial target is 2.0 × 9.81 × 3 × 0.5 = 29.4 N, rounded to 30 N. At the wheel midplane, the 36 mm overhang and 21 mm bearing span make the front and rear reaction magnitudes about 81 N and 51 N at 30 N. At a 50 N radial proof load, those reactions rise to about 136 N and 86 N. They are static lever estimates. They do not establish the bearing ratings, printed groove strength or impact life.

| Check | Starting load and setup | Provisional acceptance |
| --- | --- | --- |
| Radial running load | 30 N at the wheel midplane on an unpowered module, with the flange bolted through its backing plate to a rigid fixture. Ramp up gradually. | Track carrier movement relative to the fixture. Use 0.3 mm at the front bearing housing as a preliminary deflection target. Check that the shaft still turns freely. |
| Radial proof | 50 N at the same point for 10 seconds, then unload. This is about 5.1 kg-force and 1.7 times the assumed working load. | No crack, layer split, loose insert or bearing movement. Check for permanent set and binding after unloading. |
| Side load | 15 N parallel to the axle at the bottom of the tread, tested in both directions separately. The 60 mm lever gives 0.90 N·m about the hub. | The retainers stay seated, the shaft turns freely after test, and the carrier returns to its starting position. |
| Electronics extension | 5 N downward at the Nano cradle near the board center using a soft tip. Finish with repeated snap and release cycles using the actual PCB or a thickness-matched coupon. | Hooks retain the board, and the bridges and snap roots show no cracks or permanent spread. |

Use the fixture to isolate the carrier first. Repeat at the working load on the actual square body and backing plate to check for cardboard crushing or tear-out. If the loaded rover weighs more than 2.0 kg, rescale the 30 N working target in proportion to the mass and review the proof load before testing. Drops and impacts from running into obstacles are outside this static check.

### Screening estimates and limits

For a 5 N Nano cradle load shared equally between two 5 × 3 mm bridges at a 33 mm lever, a simple beam model of the original rectangular root gives about 11 MPa nominal bending stress. For the revised shape, the taller root and 3.7 mm bridge with the gusset taper give roughly 2–3 MPa at the screened sections under the same load. These are solid-section estimates. Unequal load sharing, stress concentrations and printed layer orientation can raise local stress. For deflection estimates use 1.5 GPa as an initial modulus, based on one published PETG print dataset. It is a planning input. [Prusament PETG technical data sheet](https://prusament.com/wp-content/uploads/2022/10/PETG_Prusament_TDS_2021_10_EN.pdf)

The rear groove-to-port axial ligament remains 0.90 mm in the nominal CAD. The new side ribs add material around it, and the groove needs inspection during proof testing. Geometry checks cover interference, snap motion and alignment. A printed load test is required to confirm strength, layer adhesion and the assembled load path.

The four structural PETG features now total 97.0 cm³ of solid CAD, about 123 g at 1.27 g/cm³. The reinforcements add about 2.9 g of solid PETG equivalent. Weigh the assembled module against the 150 g target.

Use the intended PETG, print orientation, perimeter count and infill for the test carrier. Record those settings with the load and deflection results, and inspect the bearing groove, layer lines around the ribs, and insert bosses under bright light after unloading.

## Grass tread prototype

The wheel keeps its 120 mm PETG core and 55 mm axial width. Twelve separate TPU shoes give a measured nominal outside diameter of 136 mm. Each shoe starts 5.5 mm inboard from the wheel ends and uses a rounded V rib. Two tapered TPU studs per shoe pass through reinforced rim sockets. For removal, squeeze the tapered heads from inside the rim and push them outward through their sockets. The shoes are retained mechanically without screws or adhesive.

The geometry checks confirm the 136 mm envelope, no nominal interference during a full turn, and that both stud shoulders block a rigid outward pull. Real TPU deforms and creeps. Measure insertion force, release force and pull-out resistance on a single socket-and-shoe sample. Inspect the support-off slicer view of the radial sockets and stud shoulders in the selected print orientations. Print approval and full-set traction testing are pending.

Compared with the 120 mm bare wheel, the 136 mm tread diameter gives about 41 mm nominal clearance below the lowest modeled chassis fastener on a hard surface. The larger lever requires 13.3% more axle torque for the same ground force. The estimated 15 N lateral tread test now applies 1.02 N m at the hub. Test starts, straight travel, and turns on short dry grass first, then repeat on damp or taller grass. Check sustained motor current, drive temperature, and whether either stud has started to withdraw.

CAD gives 96.7 cm³ of solid PETG and 24.8 cm³ of solid TPU per module. At the assumed densities of 1.27 and 1.20 g/cm³, the fully solid equivalent is about 153 g before hardware. Weigh the assembled prototype with the chosen print settings against the 150 g target. The tread inspiration is the separately retained TPU surface and rounded shoulders from the Cornell rover example. [Rover Wheels by David Stone](https://www.davidlahrenstone.com/portfolio/rover-wheels)

## Reinforced swept-spoke wheel core

A continuous PETG mounting ring now links all six swept spokes and carries the existing three-bolt hub pattern. Each spoke grows from the original 4 mm mounting face to 6 mm axial depth outside the hub flange. The profile flares at the rim, and the web has 1 mm blends at the mounting-ring and rim junctions. The 120 × 55 mm core, hub fit, bolt pattern, replaceable TPU treads, and 136 mm assembled outside diameter are retained.

At the measured spoke section 38 mm from the axis along its radial station, the old 7 × 4 mm rounded section had 27.79 mm² area. The new section is about 9.91 × 6 mm with 59.47 mm² area. The approximate section modulus for bending from side load increased from 18.52 to 59.47 mm³. With a 15 N side load at the 68 mm tread radius, a simplified single-spoke estimate using a 30 mm lever gives 24.3 MPa locally for the older spoke and 7.6 MPa for the revision. The comparison is a solid-section elastic screen. It excludes stress concentrations, layer effects, rim flexibility, impacts and test-fixture compliance.

After prototype approval, apply the existing 50 N radial proof load at the tread midplane and the 15 N side load at the tread in each direction. Repeat the radial proof once with load clocked at a spoke and once between spokes. After unloading, inspect the spoke roots, rim junctions, and hub screw seats for cracking, whitening, or permanent set. Check that the wheel still turns without rubbing.

The wheel core grew from 56.3 to 65.8 cm³ of solid PETG geometry, adding about 12 g of solid PETG equivalent. With 106.3 cm³ of total modeled structural PETG and 24.8 cm³ of TPU, the fully solid equivalent is about 165 g before hardware. The sub-150 g assembled target requires a measured print and hardware weight.

## Provisional electrical routing

The single-module wiring design and its separate FreeCAD overlay are in [electronics](../electronics/README.md). The layout assumes a regulated 5 V vehicle supply, a Nano Classic, and a provisional 7.2 V driver rail. Board terminal locations and insulation diameters are modeling assumptions. Confirm the actual host logic levels, connector and motor currents, and the boost and driver behavior before field use.

## Received DRV8871 board review

The standalone DRV8871 reference uses editable FreeCAD boxes for the PCB, green terminal body, green terminal solder zone, and female header. Build the native part and its drawing with `electronics/build_drv8871_reference.py` using the bundled FreeCAD Python. Both read `board_references.DRV8871` in `config/assembly.json`. Keep the board separate from the assembly until its outline, connector reference faces and mounting-edge geometry are confirmed. During integration, check the snap and shelf against the measured board, then recheck solder, plug and wire clearances.

The PCB has two parametric through-cuts along the right edge, one above and one below the female header as shown in the owner's top-view photo. The holes follow the measured diameter and edge gap. Confirm the vertical offsets before using the pattern to locate features on the carrier.

The model separates the 9.0 mm female header body above the board from its terminal envelope below the PCB. The latter derives from the 11.7 mm overall header height and the PCB thickness. Check the actual solder bulge when sizing the carrier opening.

## Received MT3608 boost converter review

The standalone model and drawing use `board_references.MT3608` from `config/assembly.json`. Regenerate both with `electronics/build_mt3608_reference.py` under the bundled FreeCAD Python. The geometry uses individual envelopes for the USB, inductor, precision trimmer, four female terminals and the portions of their pins below the board. Use the measured PCB outline and 1.20 mm thickness for the enclosure study. Confirm the USB orientation, footprints and solder clearances before fitting the carrier or routing the harness.

The top and oblique photographs establish the relative placement of the inductor and trimmer. With USB at positive X, the inductor lies toward positive Y on the input half and the trimmer toward negative Y on the output half. Preserve access from the Y = 0 side to the adjustment screw when integrating the board.

## Mechanical-only companion module — review A

The optional mechanical-only module is generated separately from `studies/mechanical-only/BuildMechanicalWheel.FCMacro`, with its dimensions in the `mechanical_only_review` section of `config/assembly.json`. It reuses SmartWheel's axle datum at Z = 0 mm and the chassis contact plane at Z = -20 mm, plus the 48 × 44 mm flange and four M3 positions at 36 × 34 mm. It keeps the N20 motor and 3-to-5 mm coupling, 5 mm shaft, two 685 bearing envelopes, retainers, collars, hub hardware, 120 mm PETG core and continuous one-piece TPU V-tread. Electronics, sensor and magnet are omitted. The magnet arm is also removed from the hub while retaining the three-hole wheel bolt pattern and shaft clamp.

The holeless N20 motor is captured in an integrated PETG saddle by a removable two-hook snap cap, using the same provisional retention dimensions as the SmartWheel carrier. The mount is a four-point flat flange into M3 heat-set inserts in the PETG carrier. A 3 mm vehicle panel and 2 mm backing plate are only reference envelopes. The actual square vehicle body dimensions and material are not in the repository, so compatibility and screw length are pending its measurements. M3×12 is a starting screw length for the assumed stack, not a released hardware specification. The interface height matches SmartWheel CAD but the body-level fit must be checked on the real chassis.

The first CAD review checks pass for shape validity, 360-degree wheel envelope clearance to stationary motor/carrier/chassis references, shaft-axis centering, axle-end gap, mount plane and bolt pattern. These checks use nominal simplified geometry. They do not establish structural strength or part/vendor fit. The project-wide 0.5 mm minimum printed corner radius remains a manufacturing gate and is not verified for every edge of this review model. See the [module README and views](../studies/mechanical-only/README.md) and its `geometry-report.txt`. No manufacturing STL files are generated pending review and approval.

## Received A3144 Hall module review

The standalone Hall model and drawing are generated by `electronics/build_a3144_reference.py` from `board_references.A3144` in `config/assembly.json`. The photos support a connector that exits to the left and a Hall package on right-facing leads. Treat the inferred bend origin, hole pattern and solder levels as layout references. Before integration, confirm the Hall sensing face relative to the PCB, then check magnet alignment and full-rotation clearance for the stationary package and leads.

## Estudio del portador para impresión

La variante de estudio incorpora las tres placas medidas y una bandeja Nano desmontable. Las holguras geométricas y el consumo de soporte se documentan junto al conjunto nativo y los resultados del laminador. [Estudio en dos fases](../studies/carrier/README.md)

## One-piece V-tread

The one-piece study retains the original tread and stud geometry to reduce the number of TPU parts ordered per wheel. The continuous wall adds material and allows the band to print with its axis vertical. The vendor's part charge determines whether that material trade-off lowers the order price. [Geometry and slicing comparison](../studies/continuous-tread/README.md)

## Combined carrier and tread review

The combined assembly uses the revised carrier and removable Nano tray with the continuous TPU V-tread. Both studies share the wheel-axis datum and mounting geometry, so the combined build reuses their source dimensions. The motor housing, electronics, and Hall sensor remain stationary while the shaft, hub, magnet, and wheel rotate about X. The regenerated report passes the nominal 360-degree swept clearance and drivetrain alignment checks. The Hall envelope has 0.90 mm of clearance at the modeled inboard shim stop. See the [FreeCAD assembly](../studies/combined/SmartWheelV3.FCStd) and [geometry report](../studies/combined/geometry-report.txt).

## v0.2 board clip print review

The revised clip gives the slicer more material at the hook and more open space under the flex arm. Lengthening the beam compensates for the thicker section. The existing lead-in and rounded root are retained. The modeled strain screen gives 1.80% at 0.85 mm of release travel. Two local reliefs clear the inward-facing DRV8871 and MT3608 arm tips. Board capture, clip release, full rotation, and drivetrain alignment pass in the nominal assembly. The local PETG slice used a 0.4 mm nozzle and 0.20 mm layers. Supplier toolpath inspection and fit on the actual boards remain open. [Release review](../release/v0.2/README.md)
