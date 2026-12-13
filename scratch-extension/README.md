# SmartWheel Arduino deployment prototype

This first PHS-006/PHS-008 prototype adds a SmartWheel Arduino category to a local copy of the Scratch editor. It builds a repeating Nano LED sequence from Scratch blocks and downloads the generated sketch. Each selected pulse is followed by 500 ms with the LED off. The Arduino deployment script compiles that file and can upload it after a local confirmation. The wheel Nano will run the LED demo in place of its current firmware if you upload it to that board.

## Start the local editor

From the SmartWheel repository in PowerShell, with Git and Node.js installed:

```powershell
git clone https://github.com/scratchfoundation/scratch-editor.git ../scratch-editor-smartwheel
git -C ../scratch-editor-smartwheel checkout 4b58123a16654221839f67e021269c8460604c79
node scratch-extension/install.mjs ../scratch-editor-smartwheel
Set-Location ../scratch-editor-smartwheel
npm ci
npm run build
npm start
```

Run `node deployment/scratch-launcher.mjs` from the SmartWheel repository in a separate terminal. The launcher accepts requests from the local editor at port 8601. Open that editor, load `SmartWheel-LED-Demo.sb3`, and click the green flag to save and open the generated sketch in Arduino IDE. In your own Scratch project, use **open sketch in Arduino IDE** or **open Arduino sketch folder** after adding the LED pulses. Each open creates a new sketch under `%USERPROFILE%\SmartWheel\Scratch`, preserving any edits made in Arduino IDE.

Uploading the generated `SmartWheelDemo.ino` makes the onboard LED blink continuously, with 500 ms on and 500 ms off. The **Arduino export status** reporter shows feedback. The **download Arduino sketch** block still works without the launcher.

The **Arduino connection** panel opens when SmartWheel Arduino loads. The launcher scans Windows USB serial ports through Arduino CLI, displays the board or adapter name and COM port, and refreshes automatically. A CH340/CH341 or FTDI adapter can indicate a Nano clone, so the panel marks it as a possible Nano. It can detect the port without opening it, even while Arduino IDE has the Serial Monitor open. Use **Scan again** for an immediate refresh.

The panel also lets you choose the Nano processor and upload port. The launcher automatically uses the port when there is exactly one Nano candidate and writes both defaults to the generated sketch's `sketch.yaml` using Arduino CLI. Arduino IDE 2.3.11 on Windows opened the sketch but did not apply those defaults to its board selector in the local trial. Use the IDE's board selector before uploading when it displays **Select Board**. Arduino CLI can read the saved defaults from the sketch folder.

This is a local editor integration. The LED blocks are specific to the prototype. Movement blocks and ICD-004 robot commands belong to a later iteration, after the demo passes in the editor. The extension records pulses as Scratch executes the blocks. Editing a script alone leaves the current buffer unchanged.

## Compile and upload

From the SmartWheel repository, use Arduino CLI 1.6.0 and Arduino AVR Boards 1.8.8. The script defaults to the CLI bundled with Arduino IDE on Windows and the old bootloader profile used by the wheel Nano.

```powershell
& ./deployment/Deploy-SmartWheelDemo.ps1 -Sketch "$env:USERPROFILE/Downloads/SmartWheelDemo.ino"
```

To upload, disconnect motor power and select the COM port of your intended Nano. Use a spare Nano if you want to keep the wheel firmware on the current board.

```powershell
& ./deployment/Deploy-SmartWheelDemo.ps1 -Sketch "$env:USERPROFILE/Downloads/SmartWheelDemo.ino" -Upload -Port COM3
```

Use `-Processor atmega328` for a Nano with the newer bootloader. You can also open the exported sketch in Arduino IDE by placing it inside a folder named `SmartWheelDemo`.

## Verification

```powershell
node --test tests/extension/demo.test.cjs
```

Verified with Node.js 24.24.0. Both mock tests passed. The registration patch applied to the pinned upstream checkout, and the generated demo compiled for `arduino:avr:nano:cpu=atmega328old` using 1,026 bytes of flash and 9 bytes of RAM. Physical upload remains pending.
