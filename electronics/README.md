# Smart Wheel wiring and harness review

This is a provisional wiring plan for **one module** with a 5 V Arduino Nano Classic, the DRV8871 driver, AITRIP MT3608 USB-C boost board, HiLetgo A3144 Hall breakout, and a 6 V N20 brushed motor. Check the exact board silkscreens before soldering. The vehicle supply is assumed to be a regulated 5 V source.

- [Wiring diagram](wiring-diagram.png) · [Scalable SVG](wiring-diagram.svg)
- [FreeCAD harness overlay](SmartWheel-Wiring.FCStd) · [Harness preview](harness-preview.png) · [Routing report](routing-report.json)
- [Pin assignments and route waypoints](../config/wiring.json)
- DRV8871 dimensional reference for the received board · [Dimensioned drawing](DRV8871-Dimensions.png) · [Standalone editable FreeCAD model](DRV8871-Reference.FCStd) · [Measurements and assumptions](../docs/dimensions.md#received-drv8871-dimensional-reference)
- MT3608 boost converter dimensional reference · [Dimensioned drawing](MT3608-Dimensions.png) · [Standalone editable FreeCAD model](MT3608-Reference.FCStd) · [Measurements and assumptions](../docs/dimensions.md#received-mt3608-dimensional-reference)
- A3144 Hall module dimensional reference · [Dimensioned drawing](A3144-Dimensions.png) · [Standalone editable FreeCAD model](A3144-Reference.FCStd) · [Measurements and assumptions](../docs/dimensions.md#received-a3144-dimensional-reference)

## Vehicle connector J1

Assign the five positions consecutively along the 2.54 mm header. Mark pin 1 on both mating halves. The bare strip has no key. Use a keyed or otherwise orientation-controlled connector for an installed harness, and verify the current rating of both mating halves before carrying motor power through it.

| J1 pin | Function | Module connection |
| --- | --- | --- |
| 1 | Regulated 5 V in | P5 splice to Nano 5V, Hall VCC, and MT3608 IN+ |
| 2 | Ground | G0 splice to Nano GND, Hall GND, and MT3608 IN− |
| 3 | Host TX | Nano D10 software UART RX |
| 4 | Host RX | Nano D11 software UART TX |
| 5 | Spare | Leave open |

UART is a point-to-point logic-level link. Verify the host input/output levels, add appropriate level shifting if required, and give each module a separate link or an appropriate bus interface. Leave Nano D0 and D1 available for the onboard USB serial interface. [Arduino Nano pinout](https://docs.arduino.cc/resources/pinouts/A000005-full-pinout.pdf)

## Local wiring

| From | To | Function |
| --- | --- | --- |
| MT3608 OUT+ | DRV8871 VM | Adjustable motor driver supply. Start with the provisional 7.2 V target. |
| MT3608 OUT− | DRV8871 GND | Short driver power return. Verify continuity between MT3608 IN− and OUT− with the module unpowered. |
| Nano D5 and D6 | DRV8871 IN1 and IN2, respectively | Motor control PWM. Initialize both inputs low and use the driver's truth table. |
| DRV8871 OUT1 and OUT2 | N20 terminals A and B, respectively | Motor pair. Neither terminal goes to vehicle ground. |
| Hall S | Nano D2 | Wheel pulse input. Confirm the signal pull-up to 5 V and check the active state with the fitted magnet. |

TI specifies 6.5 V as the minimum operating supply for the DRV8871. The boost rail is for VM. Apply the regulated 5 V to the Nano 5V pin and Hall VCC. Verify the Nano variant supports the 5 V input. Disconnect the external 5 V feed before plugging the Nano into USB until you have confirmed power isolation on your board. Use the labeled MT3608 input pads for the harness and check the USB-C and input-pad relationship before attaching another supply. [TI DRV8871 datasheet](https://www.ti.com/lit/ds/symlink/drv8871.pdf) · [Arduino Nano datasheet](https://docs.arduino.cc/resources/datasheets/A000005-datasheet.pdf) · [Selected Hall breakout](https://www.amazon.com/dp/B01NBE2XIR)

## First bench test

1. With power off, check continuity and polarity through J1 and the splices. Confirm the two boost return pads are common. Leave the motor and driver supply disconnected while adjusting the boost output with a meter.
2. Test the Nano and Hall on regulated 5 V first. Rotate the wheel by hand and verify one pulse per revolution. Test the UART connection against the intended host.
3. Verify the exact motor's rated and stall currents and the fitted DRV8871 current-limit resistor. Start with a current-limited bench supply and low PWM. The 7.2 V rail produces pulses above the motor's nominal 6 V rating. Validate the permissible motor PWM, current, and temperature on the actual motor. Do not treat a duty-cycle limit alone as motor protection.
4. Check that the boost rail stays above the driver minimum during loaded starts and does not overshoot during deceleration. Check the boost module, wire and header current ratings against measured peak and continuous demand. For example, a 0.5 A load at 7.2 V draws roughly 0.85 A from 5 V at an assumed 85% converter efficiency, before the logic load. The module's advertised current does not establish the usable output under this load.

## FreeCAD routing model

Open the model and expand **Provisional wire routing**. It contains one feature for each of the 17 wire runs and keeps the mechanical assembly in view. The modeled endpoints are approximate landing zones above connector pads. Wire outside diameters of 1.05 and 1.60 mm are packaging placeholders. Route lengths in the report are centerlines for layout review. Allow for terminal engagement, bends, service slack and strain relief before cutting wire.

The clearance check uses the nominal assembly and the selected Nano USB, five-pin mating, and coupling-driver access envelopes. The nominal wires clear the modeled solids and selected access spaces. The report flags 11 crossings between separate wire envelopes. Separate those wires in the physical bundle and verify bend radius, unplugging and motor withdrawal with the actual connectors. Keep the harness clipped to the stationary side. Disconnect and move the motor leads clear before removing the motor.

Regenerate the schematic with `draw_wiring_diagram.py` and the separate overlay with `build_wiring_model.py` after editing the wiring configuration. Both run under FreeCAD's bundled Python. The overlay builder requires the FreeCAD bin directory on the Python import path.
