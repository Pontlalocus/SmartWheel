"""Save printable-part review geometry and evaluate an axial TPU slice."""
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

import FreeCAD as App
import Mesh
import MeshPart

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "carrier"))
from render_models import render, COLORS
from slice_study import filament, preview

assembly = App.openDocument(str(HERE / "SmartWheelV3.FCStd"))
tire = assembly.ContinuousTread.Shape.copy()
tire.rotate(App.Vector(), App.Vector(0, 1, 0), -90)
tire.translate(App.Vector(0, 0, -tire.BoundBox.ZMin))
part = App.newDocument("ContinuousTreadReview")
feature = part.addObject("Part::Feature", "ContinuousTread")
feature.Label = "Banda TPU V-tread, eje vertical"
feature.Shape = tire
part.recompute()
part.saveAs(str(HERE / "V-Tread-TPU.FCStd"))

COLORS.update(Wheel="#546d80", ContinuousTread="#338775")
legend = [("Wheel", "Núcleo PETG"), ("ContinuousTread", "Banda TPU")]
render(assembly, ["Wheel", "ContinuousTread"], HERE / "rueda-montada.png", "Rueda con banda TPU de una pieza", legend)
render(assembly, ["Wheel", "ContinuousTread"], HERE / "rueda-despiece.png", "Banda continua · Montaje sobre el núcleo",
       legend, {"ContinuousTread": (66,0,0)})

slicer = sys.argv[1]
options = ["--export-gcode", "--layer-height", "0.2", "--first-layer-height", "0.2",
           "--nozzle-diameter", "0.4", "--filament-diameter", "1.75", "--perimeters", "2",
           "--fill-density", "15%", "--temperature", "225", "--bed-temperature", "50",
           "--max-print-speed", "30", "--skirts", "0", "--threads", "4"]
with TemporaryDirectory() as scratch:
    path = Path(scratch)
    stl = path / "trial.stl"
    mesh = MeshPart.meshFromShape(Shape=tire, LinearDeflection=0.06, AngularDeflection=0.15, Relative=False)
    mesh.write(str(stl))
    mesh = Mesh.Mesh(str(stl))
    assert mesh.isSolid() and len(mesh.getSeparateComponents()) == 1
    rows = ["case,total_filament_m,support_and_interface_m"]
    trials = [
        ("continuous_no_support", stl, ["--no-support-material"], 1),
        ("continuous_organic", stl, ["--support-material", "--support-material-style", "organic",
                                   "--support-material-threshold", "45"], 1),
        ("original_12_treads_no_support", HERE.parents[1] / "release/v0.1/models/tpu-v-tread.stl",
         ["--no-support-material"], 12),
    ]
    for name, source, flags, quantity in trials:
        gcode = path / (name + ".gcode")
        subprocess.run([slicer, *options, *flags, "--output", str(gcode), str(source)], check=True)
        total, support = filament(gcode)
        assert total > 0 and (support == 0 if "--no-support-material" in flags else support > 0)
        rows.append(f"{name},{total*quantity/1000:.3f},{support*quantity/1000:.3f}")
        if name == "continuous_organic":
            preview(gcode, HERE / "banda-laminada.png")
    (HERE / "slicing.csv").write_text("\n".join(rows) + "\n", encoding="utf-8")
