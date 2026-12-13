# Scratch deployment prototype evidence

SmartWheel baseline `e684d4b`. Scratch editor pinned at `4b58123a16654221839f67e021269c8460604c79`.

| Check | Result |
| --- | --- |
| `node --test tests/extension/demo.test.cjs` on Node.js 24.24.0 | Two passed. Block metadata and generated LED sequence verified. Invalid input and the pulse count limit checked. |
| `node scratch-extension/install.mjs <scratch-editor checkout>` | VM and editor registrations applied. Scratch checkout passed `git diff --check`. |
| `Deploy-SmartWheelDemo.ps1 -Sketch <generated demo>` | Arduino CLI 1.6.0 and AVR core 1.8.8 compiled the Nano old bootloader profile. Flash 1,026 bytes. RAM 9 bytes. |
| Deployment with `-Upload -Port COM999` | Rejected because Arduino CLI did not detect that port. |
| Windows Scratch editor | Build passed. The SmartWheel Arduino panel displayed the CH340/CH341 USB adapter on COM4. |
| Hardware LED trial | Owner confirmed continuous blinking after a manual Arduino IDE upload to the legacy Nano on COM4. |
| IDE handoff | Verified the sketch opened and `sketch.yaml` contained COM4 and the Nano Old Bootloader profile. The IDE board selector did not apply the defaults. |
| Wheel wiring and powered operation | Wiring still being finalized. Powered motor validation pending. |

See the [prototype instructions](../../../scratch-extension/README.md) for the reproduction steps. These checks provide partial evidence for PHS-006/PHS-008 and do not close TST-07/08/09/10.
