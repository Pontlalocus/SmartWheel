# Smart Wheel V3.0

Smart Wheel V3.0 is a modular, low-cost, 3D-printable drive wheel for a four-wheel-drive STEM robot intended to run on grass. This repository is independent of David's cardboard rover.

Open [SmartWheelV3.FCStd](cad/SmartWheelV3.FCStd) in FreeCAD for mechanical review. The native document contains named, editable solid features grouped by subsystem. Edit [assembly.json](config/assembly.json) and rerun the macro to regenerate the assembly from its centralized dimensions.

In FreeCAD, choose **Macro → Macros**, select [BuildSmartWheel.FCMacro](cad/BuildSmartWheel.FCMacro), and execute it. Close any open copy of the assembly first. The macro writes the FCStd and a geometry report next to itself. The X axis is the drive axis, with the inboard wheel face at X = 0. Set the wheel width in the JSON to change the rim's outboard extent.

- [Dimension register](docs/dimensions.md)
- [Engineering decisions and review items](docs/engineering.md)
- [Generated geometry report](cad/geometry-report.txt)

The [v0.2 mechanical prototype release](release/v0.2/README.md) includes the revised PCB clips, separate Nano tray, one-piece TPU tread, and oriented STLs. Physical fit and load testing remain pending. The [v0.1 print package](release/v0.1/README.md) documents the previous design and its Novi Library compatibility check.

## Electronics

The [wiring guide](electronics/README.md) includes the board-to-board diagram, provisional vehicle-header pinout, and a separate FreeCAD harness model.

## Rotation simulation

Run [SimulateRotation.FCMacro](cad/SimulateRotation.FCMacro) in FreeCAD to animate the wheel, driveline and magnet about the X axis. It creates a separate, unsaved simulation document and starts playback at 100 RPM. Use the speed control for slow motion, **Pause** to inspect the pose, or **Reset** to return to 0 degrees. Closing the controls stops playback.

This kinematic preview prescribes rotation speed and holds the carrier, motor housing and electronics fixed. Torque, acceleration under load, bearing friction, tire contact and grass traction are outside the model.

## Mechanical-only wheel variant

The electronics-free companion module is under review in [studies/mechanical-only](studies/mechanical-only/README.md). Its editable FreeCAD assembly, build/render macros, geometry report, and assembled/exploded views are included. It shares the SmartWheel wheel-axis and vehicle mounting datums. The actual square chassis dimensions still need confirmation; this variant is not manufacturing-approved and has no STL files.

## Platform development plan
Start with [PMP-001 — Project Master Plan](docs/00-governance/PMP-001-Project-Master-Plan.md) and [agent instructions](AGENTS.md). Ten independent work packages cover communication, wheel hardware/firmware, master, Scratch extension, SB3 compiler, deployment, integration and education. The proposed RS-485 architecture does not replace the existing TTL wiring until reviewed. Scratch Foundation approval and physical validation are pending.
