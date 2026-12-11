# Dimension register

All geometry dimensions are in millimeters. The JSON records nominal CAD values.

## Requirements supplied for this project

| Item | Specified value |
| --- | --- |
| Wheel outside diameter | 120 |
| Wheel width | 55 target, adjustable |
| N20 drive | 6 V, 100 RPM, straight 3 mm D-shaped shaft |
| Rigid shaft coupling | 3 mm to 5 mm |
| Independent steel output shaft | 5 diameter |
| 685-2RS bearings | Two, 5 bore × 11 outside diameter × 5 width |
| Shaft collars | Two, 5 bore |
| Fasteners and inserts | M2 and M3 screws, M3 brass heat-set inserts |
| Materials | PETG structure, optional TPU traction |
| Hall magnet | One, 5 diameter × 2 thick |
| Electronics | DRV8871, MT3608, A3144, five-pin connector |

## Verified in CAD

The saved rim-and-spoke feature measures 120 mm outside diameter and 55 mm axial width. The assembly report checks coaxial cylindrical faces, nominal clearances and interference.

## Received N20 motor dimensions

The measured motor body is **26 × 12 × 10 mm**. Length from the gearbox face to the wire solder point is **27 mm**, a local extension of 1 mm beyond the body. The body dimensions match the CAD housing. The solder-point length is recorded in `motor_reference` in `config/assembly.json`. The location and width of the solder joint across the terminal end and the wire exit geometry still need verification against the clamp.

The [motor reference photo](references/n20-motor-terminal-end.jpeg) shows the red and black leads soldered to separate points at the rear of the motor, opposite the gearbox and output shaft. Its original filename contains `20 x 12 x 10`. The design uses the manually confirmed 26 mm body length and 27 mm length at the solder point.

## v0.2 PCB clip dimensions

The combined review uses `pcb_snaps_v02` in `config/assembly.json`. Beam length is 15 mm, thickness is 1.80 mm, and the under-arm gap is 0.60 mm. The hook is 2.60 mm long and projects 0.90 mm from the beam across a 0.30 mm side gap, giving 0.60 mm of nominal board engagement. Board positions and recorded board dimensions carry over from the carrier study.

## Preliminary assumptions

| Item | Assumed CAD dimension or placement |
| --- | --- |
| N20 shaft | 10 projection, 2.5 flat-to-opposite-edge |
| Coupling | 10 OD × 15 long, 9 and 6 bore depths |
| Output shaft | 55 long, from X = −43 to 12 |
| Bearings | 21 center spacing, nominal bores and seats, simplified annular envelopes |
| Collars | 10 OD × 4 long, simplified annular envelopes |
| Axial shims | Two provisional washers, 5.1 bore × 6.3 OD. Rear thickness 1.3, front thickness 0.5. Check contact diameter against the selected bearing inner race. |
| DRV8871 module | 25 × 17 × 6 in the current assembly placeholder. See the [received board dimensions](#received-drv8871-dimensional-reference) for the standalone model. |
| MT3608 module | 36 × 17 × 6 |
| A3144 package envelope | 2 × 6 × 4, excludes leads |
| Five-pin interface | Five positions at 2.54 pitch. Header and wiring assumptions are listed below. |
| Magnet | 24 radial offset, 1 nominal package gap at alignment |
| Rim and web | 2.4 rim wall and six 7-wide spokes, 4 axial web thickness |
| Hub | 20 OD × 12 long main body, integral inboard magnet arm |
| Carrier | 18 × 18 core, integrated nominal shelves and sensor support |
| M3 insert | Candidate envelope 4.6 OD × 5 long, verify against selected insert |

Mounting patterns, headers, connector retention and insertion space, set screws, bearing and shaft fits, seal and race details, and wiring space are open.

The owner confirms the selected drive hardware types are a solid rigid 3 mm-to-5 mm coupling with set screws and two split 5 mm shaft collars. This is visual/type confirmation only; the coupling length, outside diameter, bore depths, screw locations and collar dimensions remain unmeasured. The CAD uses simplified envelopes and does not model the collar split or screw geometry.

## CAD-derived review measurements

The current layout gives 8 mm of nominal N20 shaft insertion and 5 mm of nominal output shaft insertion into the coupling. The nominal collar-to-bearing face gaps are 1.40 mm rear and 0.60 mm front, including the shims and 0.10 mm clearance per side. The wheel midplane is 36 mm outboard of the front bearing center. These dimensions follow from the assumed geometry above and await confirmation against the selected hardware.

## Provisional hub fasteners

| Item | Assumed CAD geometry |
| --- | --- |
| Hub flange | 36 OD × 6 axial thickness, spanning X = 4 to 10 |
| Wheel screw pattern | Three M3 envelope screws on alternating spokes at 14 radius. Clearance bores 3.4, head envelope 5.5 OD × 2 thick, and shank length 9. |
| Heat-set inserts | Three axial and one radial M3 insert envelopes, 4.6 OD × 5 long. Radial insert surface is recessed 0.3 from the flange OD along its axis. |
| Shaft flat and screw | Flat spans X = 5 to 9 at Z = 2.2, nominal depth 0.3. Radial screw is centered at X = 7 and has a 15.5 nominal tip-to-end envelope. |

The modeled pockets follow the envelope dimensions. Verify actual hole sizes, screw lengths, engagement and installation tools with the selected hardware.

## Provisional drive-side access

The carrier has two 4 mm coupling ports and one 3.4 mm collar port on its +Z face. The assumed screw axes are at X = -49 mm and -41 mm for the motor and output sides of the rigid coupling, and X = -35.4 mm for the rear collar. A 3 mm cylindrical driver envelope extends from each target OD to 30 mm above the carrier face. The positions assume radial screws and must be checked on the selected coupling and collar.

## Provisional bearing outer-race retainers

The two snap-ring envelopes have a 10.4 mm bore and 0.8 mm thickness. The rear groove is 14.9 mm OD at X = -32.8 to -32.0. The front groove is 12.1 mm OD at X = -6.0 to -5.2. The front entry is 11.2 mm OD and ends at X = -4.5. The dimensions are CAD assumptions for assessing packaging and require a real retaining-ring specification and bearing face measurements.

## Holeless motor saddle and clamp

| Item | Nominal CAD dimensions |
| --- | --- |
| PETG saddle | Extends 22 behind the gearbox face. Floor thickness 3, rail clearance 0.20 per side against the assumed 12 mm motor width. |
| Cap and pad | Cap 8 wide axially and 2.5 thick across the top. Installed pad 1 thick, measured between the cap and the assumed 10 mm-high motor. |
| Integral snap arms | Two PETG cantilevers, 8 wide × 1.4 thick, with 0.8 root fillets and 1.8 entry ramps. |
| Snap fit | 0.60 nominal hook engagement, 0.20 transverse gap and 0.20 vertical overtravel. Pad gap 1.0 at the press stop and 1.2 at the latched height. |
| Axial location | 1 thick front shoulder with 9 opening. Two rear corner tabs have 0.30 clearance to the motor end face. |
| Service | 9 rearward motor travel, including 1 margin beyond nominal shaft disengagement. |

The motor envelope, pad compression, as-printed latch fit and clearances to terminals and wires need to be checked against the physical motor.

## Chassis interface

| Item | Nominal or assumed CAD dimensions |
| --- | --- |
| Integrated PETG flange | 48 × 44 × 4, underside contact plane at Z = -20 |
| Chassis fastener pattern | Four M3 clearance holes on a 36 mm axial × 34 mm transverse rectangle |
| Chassis panel | Local 58 × 54 reference coupon, assumed 3 thick. Actual body dimensions and construction pending. |
| Interior backing plate | 48 × 44 × 2 envelope, provisional |
| Screw stack | 10 mm nominal under-head envelope across the 2 mm backing plate, 3 mm assumed panel and 5 mm insert envelope. Confirm length against the physical stack and insert pocket. |

## Selected electronics for mounting review

| Item | Selected listing | Mounting evidence |
| --- | --- | --- |
| DRV8871 driver | [Amazon B0G4C4KKTB](https://www.amazon.com/dp/B0G4C4KKTB) | Hole diameter, spacing and head clearance remain unverified. M2 × 5 is a provisional candidate with a 1.6 mm PCB and direct seating against the boss. |
| MT3608 boost board | [AITRIP USB-C, B0C6KHYJJN](https://www.amazon.com/dp/B0C6KHYJJN) | PCB mounting holes are unverified. A printed edge cradle is the provisional option if the board has no dedicated mounting holes. Measure the PCB and reserve access to the USB-C port and trimmer. |
| A3144 Hall assembly | [HiLetgo 3144E breakout, B01NBE2XIR](https://www.amazon.com/dp/B01NBE2XIR) | The selected part is a breakout board. The CAD currently shows a sensor package envelope. Measure the PCB, mounting hole and the sensing face location before setting the carrier mount and magnet gap. |

The selected [FFVRVSS heat-set brass insert kit, B0FH4JQ3VB](https://www.amazon.com/dp/B0FH4JQ3VB) is listed with M2, M2.5, M3, M4 and M5 threads. A raised PETG boss provides the board standoff height. The measured insert body diameter, length and usable thread depth will determine the pocket and screw length. M2 × 5 remains provisional for boards that clear an M2 screw. The five-pin interface uses the selected OCR breakaway headers.

## Header and soldering clearances

The selected [OCR breakaway header kit](https://www.amazon.com/dp/B01MQ48T2V) uses 2.54 mm pitch. Five positions span 10.16 mm between the first and last pin centers. The CAD assumes a 12.7 × 2.54 mm header body footprint and a 16 × 10 × 1.6 mm adapter PCB.

| Space | Provisional allowance |
| --- | --- |
| Header solder and wire exit | 10 mm below the adapter, including 3 mm for pins and solder and 7 mm for initial wire routing. The slot is 6 mm wide. |
| Header mating access | 15 mm above the adapter, measured from the board surface and including the installed header. |
| DRV8871 and MT3608 solder sides | 6 mm deep over the modeled shelf relief windows. Actual pad locations, pin protrusion, solder-side orientation and wire exits need measurement. |

## Alternate shielded bearing under review

The [uxcell 685ZZ / 685-2Z listing, B07FW26QBV](https://www.amazon.com/dp/B07FW26QBV) specifies a 5 mm bore, 11 mm OD and 5 mm width. This matches the nominal shaft and seat envelope. The 685-2RS remains the specified bearing for wet or dirty grass because rubber contact seals provide better contamination protection than double metal shields. [NSK bearing catalog, seal and shield comparison](https://www.nsk.com/content/dam/nsk/am/en_us/documents/bearings-americas/Rolling-Bearings-for-Industrial-Machinery.pdf)

The uxcell part may be evaluated for dry prototype testing. Its race-face geometry, shield recess, tolerances and load rating remain unverified. Confirm that the 6.3 mm OD shims touch the inner races only, that the carrier shoulders and snap rings seat on the outer races without touching the shields, and that the shaft spins freely in the assembled carrier.

## Nano and snap-mounted electronics

| Item | Nominal CAD dimensions |
| --- | --- |
| Arduino Nano | 45 × 18 planning footprint from Arduino. The selected board version, installed header height and exact PCB edges remain open. |
| Nano clearances | 6 solder-side clearance within the opening and 15 rearward USB plug access. |
| Hall breakout | 18 × 8 × 1.6 provisional PCB envelope. Measure the actual board and sensing face. |
| PCB snap geometry | Assumed 1.6 PCB thickness. 0.30 transverse gap per edge, 0.40 hook engagement and 0.20 vertical clearance. |
| Printed corner radius | 0.50 on the exterior details identified in the geometry report. 0.80 at the motor cap snap roots. |

[Arduino Nano hardware documentation](https://docs.arduino.cc/hardware/nano/)

## Carrier reinforcement

The Nano support bridges now have a 3.7 mm base thickness and taper from a 7 mm Z coordinate to the 3 mm bridge top by Y = 32 mm. Two chassis supports flare from 14 mm at the housing to 26 mm at the flange. The rear groove zone has two 4 mm wide support ribs beside the ports. These are provisional reinforcement dimensions. The load assumptions and proof-test setup are in the engineering notes.

## Grass tread geometry

| Feature | Nominal CAD value |
| --- | --- |
| Wheel core and width | 120 mm diameter, 55 mm axial width |
| Tread | 12 interchangeable TPU shoes, 8 mm radial height. Final outer diameter 136 mm. |
| Shoe footprint | 44 mm axial width, 15° base sector, 1.4 mm base thickness |
| Attachment | Two 4.40 mm stud shanks per shoe in 4.70 mm sockets. 5.30 mm retention heads give 0.30 mm radial engagement. |
| Reinforcement | 7.80 mm diameter socket doublers, local nominal radial depth 3.5 mm. |

Measure the printed socket and stud fit before printing twelve shoes per wheel.

## Reinforced wheel core

The continuous mounting ring is 39 mm OD with the existing 20 mm hub opening and 4 mm mounting-face thickness. The six curved spokes increase to 6 mm axial depth outside the flange. Spoke junction blends are nominally 1 mm. A CAD section at Y = 38 mm measures 9.91 mm across the swept spoke and 6 mm axially. These are nominal design dimensions and have not been verified on a printed part.

## Wiring overlay assumptions

Harness endpoints are provisional landing zones derived from the model and the board devices. The schematic uses the labeled terminals. Route cylinders model 1.05 mm outside diameter for signal and logic branches and 1.60 mm for the power and motor runs. Select actual wire gauges from tested current, length, and connector specifications. [Wiring configuration](../config/wiring.json)

## Mechanical-only companion module — review A

| Feature | Review dimension | Evidence/status |
| --- | ---: | --- |
| Wheel axis center | Z = 0 | Shared nominal datum from SmartWheel CAD |
| Chassis contact plane | Z = -20 | Shared nominal datum from SmartWheel CAD |
| Mounting flange | 48 × 44 × 4 | Shared SmartWheel CAD; recheck physical vehicle |
| Chassis hole pattern | 36 × 34, four M3 | Shared SmartWheel CAD; actual body holes unverified |
| Vehicle panel and backing | 3 and 2 thick | Assumptions for the mount reference only |
| Motor retention saddle | 22 mm long, 3 mm floor, 0.2 mm side clearance | Reused nominal snap-mount parameters; actual motor needs measurement |
| Motor cap | 8 mm clamp width, 1.4 mm snap arms, paired lower hooks | Preliminary PETG snap envelope, not strain or fatigue validated |
| Wheel core / assembled tread OD | 120 / 136 | Existing SmartWheel grass-wheel target |
| Tread | One-piece TPU ring with twelve V ribs | Review geometry, fit and retention unverified physically |
| Wheel-drive shaft | 5 diameter, 55 long | Project nominal; purchase dimension not verified |
| Bearings | Two 685, 5 × 11 × 5 | Nominal selected bearing envelope |
| Mount screw | M3 × 12 candidate | Derived from assumed panel/backing stack; confirm after measuring vehicle |
| Printed edge corner target | 0.5 radius minimum | Required prior to manufacturing; not verified on every review-model edge |

The source of record is the `mechanical_only_review` object in [`config/assembly.json`](../config/assembly.json). Motor body, coupling, collar, retainer and hub insert geometry remain assumed; refer to its `source_status` field. This module omits all electronics, Hall sensing and magnet hardware. It is a review assembly and has no manufacturing STL output.

## Received DRV8871 dimensional reference

Owner measurements supplied December 4, 2026, in millimeters.

| Feature | Measurement |
| --- | ---: |
| Overall X | 24.62 |
| Overall Y | 21.2 |
| Overall Z including the solder of the green terminals | 14.4 |
| Height reported without the green terminals | 11.6 |
| PCB thickness | 1.26 |
| Female header total height, including terminals | 11.7 |
| Female header height above the PCB top face | 9.0 |
| Two PCB through-hole diameters | Ø3.20 each |
| PCB edge to the nearest edge of each hole | 1.47 |

The owner's top-view photograph shows one hole at each right-hand corner, with the female header between them and the green terminals on the left. The model applies the 1.47 mm gap to the right edge, placing both centers 3.07 mm inboard. The photo gives an approximate 2.3 mm center offset from the lower and upper edges respectively, or 16.6 mm between centers at the reported overall Y dimension. The vertical offsets are estimates pending measurement.

The standalone reference provisionally uses the overall X/Y dimensions as the PCB outline. It places the 11.6 mm height between the underside of the PCB and the top of the green terminal body, and allocates the remaining 2.8 mm below the PCB to the green terminal solder zone. The 2.8 mm is a derived value. The female header body rises 9.0 mm above the PCB. Its pins extend 2.7 mm below the top face by subtraction, leaving 1.44 mm below the 1.26 mm PCB. The model represents that 1.44 mm with a simplified envelope. Solder bulge and connector footprints and offsets need physical measurements. The current assembly still uses the earlier electronics placeholder.

## Received MT3608 dimensional reference

| Feature | Dimension (mm) | Evidence |
| --- | ---: | --- |
| PCB X × Y | 30.15 × 17.06 | Owner measurement |
| Overall X with USB | 31.40 | Owner measurement |
| USB height including PCB | 4.31 | Owner measurement reported in Y, interpreted as Z pending confirmation |
| Inductor height including PCB | 6.16 | Owner measurement |
| Precision trimmer height including PCB | 6.35 | Owner measurement |
| Female terminals, one per corner | 9.0 above PCB, 11.7 total including pins | Owner identifies the same heights as the DRV8871 |
| PCB thickness | 1.20 | Owner measurement |

The model places the 1.25 mm USB overhang at the positive X end and centers the connector across Y as a provisional layout. With that orientation, the top and oblique photos show the inductor near the USB toward positive Y and the trimmer on the opposite half toward negative Y. The trimmer screw faces the Y = 0 edge. Approximate envelopes scaled from the top photo use the measured 30.15 × 17.06 mm board as the reference.

| Component | Lower-left origin (X, Y) | Envelope (X × Y) |
| --- | ---: | ---: |
| Inductor and mounting base | (14.5, 8.0) | 8.2 × 8.5 |
| Trimmer body | (4.2, 0.3) | 9.6 × 10.5 |

These locations and footprints need physical verification along with terminal offsets, solder protrusions and the side access for the adjustment screw. The modeled 1.50 mm below the PCB is calculated from the terminal dimensions and the measured PCB thickness. The standalone CAD does not set the mount geometry in the wheel assembly.

## Received A3144 dimensional reference

| Feature | Owner measurement (mm) |
| --- | ---: |
| PCB X × Y × thickness | 19.2 × 15 × 1.4 |
| Center of the three connector pins from left PCB edge in X | 2.3 |
| 90° connector total height including terminals | 7.25 |
| Connector horizontal distance in X from the soldered pin axes to the tips | 8 |
| 90° Hall sensor height including soldered terminals | 4.04 |
| Sensor length toward the right in X | 14 |

The top and oblique photographs show three connector pins pointing left, the Hall package on three leads pointing right, and two mounting holes near the right-hand corners. The model takes the left PCB edge as X = 0 and centers both pin rows in Y provisionally. The connector pin axes are at X = 2.3 mm, so the tips project 5.7 mm past the left PCB edge. The sensor's 14 mm run is provisionally drawn from the bend to the tip of the Hall package, which places the tip 6.5 mm beyond the right PCB edge. Confirm the X datum of the 14 mm run and the Hall sensing face location before setting the magnet gap.

The 7.25 and 4.04 mm heights start at the respective solder extremities. The model provisionally allocates 0.6 mm below the PCB to each solder envelope. Connector and sensor outlines and leads are simplified. The sensor bend at X = 11.7 mm, the two Ø2.4 mm holes, and their center offsets of 2.0 mm from the right edge and 1.9 mm from the adjacent upper or lower edge are photo estimates. Verify these before locating the carrier or its holes.

## Carrier print-study dimensions

The study variant uses the received board references for the DRV8871, MT3608 and A3144. The new 7 mm lap, two 2.2 mm clearance bores and M2 × 10 fastener envelopes are design values pending physical fit and load tests. The original assembly dimensions above describe the released carrier. [Fit audit and print study](../studies/carrier/README.md)

## Continuous tread study

The one-piece TPU review band has a 0.90 mm continuous wall joining the twelve original chevrons, a nominal 136 mm outside diameter and a 44 mm axial width. The 24 snap studs use the original wheel sockets. Confirm fit, retention under torque and TPU print quality on a physical sample. [Continuous tread study](../studies/continuous-tread/README.md)
