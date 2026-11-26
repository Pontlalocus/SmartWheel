"""Export one oriented, watertight STL per v0.1 part using FreeCAD's Python."""
import hashlib
import json
from pathlib import Path

import FreeCAD as App
import Mesh
import MeshPart
import Part


RELEASE = Path(__file__).resolve().parent
CAD = RELEASE.parents[1] / "cad" / "SmartWheelV3.FCStd"
AXIAL_UP = App.Rotation(App.Vector(1, 0, 0), App.Vector(0, 0, 1))
AXIAL_DOWN = App.Rotation(App.Vector(1, 0, 0), App.Vector(0, 0, -1))
PARTS = [
    ("Carrier", "carrier", App.Rotation(), 1, "PETG"),
    ("Wheel", "wheel-core", AXIAL_UP, 1, "PETG"),
    ("Hub", "hub-magnet-arm", AXIAL_DOWN, 1, "PETG"),
    ("MotorClampCap", "motor-snap-cap", AXIAL_DOWN, 1, "PETG"),
    ("GrassTread01", "tpu-v-tread", AXIAL_UP, 12, "TPU"),
    ("MotorClampPad", "optional-compliant-motor-pad", App.Rotation(), 1, "Flexible material"),
    ("ChassisBacking", "optional-chassis-backing-plate", App.Rotation(), 1, "Stiff material"),
]


def main():
    validation_path = RELEASE / "mesh-validation.json"
    source_hash = hashlib.sha256(CAD.read_bytes()).hexdigest()
    if validation_path.exists():
        recorded = json.loads(validation_path.read_text(encoding="utf-8"))
        if recorded["source_sha256"] != source_hash:
            raise ValueError("Check out tag v0.1 before regenerating these release files.")
    model = App.openDocument(str(CAD))
    output = RELEASE / "models"
    output.mkdir(exist_ok=True)
    parts = []
    for name, filename, rotation, quantity, material in PARTS:
        shape = model.getObject(name).Shape.copy()
        if not shape.isValid() or len(shape.Solids) != 1:
            raise ValueError(f"{name}: expected one valid solid")
        shape.Placement = App.Placement(App.Vector(), rotation).multiply(shape.Placement)
        vertices, _ = shape.tessellate(0.04)
        shape.translate(App.Vector(
            -(min(p.x for p in vertices) + max(p.x for p in vertices)) / 2,
            -(min(p.y for p in vertices) + max(p.y for p in vertices)) / 2,
            -min(p.z for p in vertices),
        ))
        mesh = MeshPart.meshFromShape(Shape=shape, LinearDeflection=0.06,
                                      AngularDeflection=0.15, Relative=False)
        path = output / (filename + ".stl")
        mesh.write(str(path))
        loaded = Mesh.Mesh(str(path))
        if not loaded.isSolid() or len(loaded.getSeparateComponents()) != 1:
            raise ValueError(f"{filename}: STL did not reopen as one watertight mesh")
        bounds = loaded.BoundBox
        dimensions = [round(d, 2) for d in (bounds.XLength, bounds.YLength, bounds.ZLength)]
        if any(d <= 0 or d > 254 for d in dimensions) or abs(bounds.ZMin) > 0.02:
            raise ValueError(f"{filename}: invalid print dimensions or bed alignment")
        parts.append({
            "file": f"models/{path.name}", "cad_object": name, "material": material,
            "quantity_per_wheel": quantity, "bounds_mm": dimensions,
            "facets": loaded.CountFacets, "watertight": True, "connected_components": 1,
            "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        })
    report = {"units": "mm", "freecad_version": ".".join(App.Version()[:3]),
              "source_sha256": source_hash, "parts": parts}
    validation_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    App.closeDocument(model.Name)


if __name__ == "__main__":
    main()
