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
- M2 hardware is planned for motor retention. M3 screws with brass heat-set inserts are planned for removable module and wheel attachments. Shelf features show placement only. Hardware, attachment details, strain relief and optional TPU traction require mechanical review.
- Solid CAD volume of the three PETG features is approximately 71.2 cm³. At an assumed density of 1.27 g/cm³, that corresponds to approximately 90 g of solid PETG. The 150 g assembled target remains unverified pending print settings and weighed hardware.
- A positive-volume overlap check covers the displayed position. Continuous conservative swept envelopes check stationary interference with the wheel, hub arm, magnet boss, coupling and collars. The nominal drawing includes 2 mm coupling radial clearance and 2 mm between shaft ends. These checks use ideal envelopes and omit tolerance, cable routing and deformation.

## Mechanical review items

1. Measure the actual parts and validate coupling engagement, motor mounting, collar access, fit tolerances and axial retention. The nominal collar faces are 1 mm from adjacent bearing faces. Decide how to set endplay and retain each bearing and the hub without binding.
2. Review shaft loads, bearing spacing, housing attachment and wheel retention with the expected robot mass and maneuver loads.
3. Check wiring and mating connector clearance and verify motor supply current and boost-converter capacity. Bench-test the Hall signal at the chosen gap.
4. Weigh the module and test starts, turns and traction on grass with the intended chassis load. Evaluate optional TPU treads after the baseline test.
5. Record mechanical assembly approval before generating manufacturing STL files.
