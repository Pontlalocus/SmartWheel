"""Build a wiring-review overlay from the released Smart Wheel assembly."""
from copy import deepcopy
from itertools import combinations
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import xml.etree.ElementTree as ET
from zipfile import ZIP_DEFLATED, ZipFile

import FreeCAD as App
import Part


REPO = Path(__file__).resolve().parents[1]
SOURCE = REPO / "cad" / "SmartWheelV3.FCStd"
OUTPUT = REPO / "electronics"
DATA = json.loads((REPO / "config" / "wiring.json").read_text(encoding="utf-8"))
MECHANICAL = json.loads((REPO / "config" / "assembly.json").read_text(encoding="utf-8"))
WIRE_VIEW_TEMPLATES = {
    "+5V": "Magnet", "GND": "MotorHousing", "VM": "Hub", "VM_RETURN": "MotorHousing",
    "PWM_A": "ArduinoNano", "PWM_B": "Carrier", "HALL": "MT3608",
    "UART_RX": "DRV8871", "UART_TX": "DRV8871", "MOTOR_A": "Coupling", "MOTOR_B": "OutputShaft",
}


def tube(points, radius):
    pieces = [Part.makeCylinder(radius, (b - a).Length, a, b - a)
              for a, b in zip(points, points[1:])]
    pieces.extend(Part.makeSphere(radius, center) for center in points[1:-1])
    return pieces[0].fuse(pieces[1:]).removeSplitter()


def service_envelopes():
    service = MECHANICAL["service_access"]
    carrier = MECHANICAL["carrier"]
    coupling = MECHANICAL["coupling"]
    collar = MECHANICAL["collar"]
    xpos = [coupling["x"] + dx for dx in service["coupling_offsets_x"]]
    xpos.append(collar["starts_x"][0] + collar["width"] / 2)
    top = carrier["half_width"] + service["external_reach"]
    for index, x in enumerate(xpos, 1):
        yield (f"DriveToolAccess{index}",
               Part.makeCylinder(service["driver_diameter"] / 2, top - 5, App.Vector(x, 0, 5)))


def intersection_names(shape, keepouts):
    return [name for name, candidate in keepouts
            if shape.BoundBox.intersect(candidate.BoundBox)
            and shape.common(candidate).Volume > 1e-4]


def preserve_view(raw_path, output, wire_views):
    with ZipFile(SOURCE) as prior, ZipFile(raw_path) as raw:
        gui = ET.fromstring(prior.read("GuiDocument.xml"))
        providers = gui.find("ViewProviderData")
        lookup = {item.get("name"): item for item in providers}
        entry = ET.SubElement(providers, "ViewProvider", name="Harness", expanded="0", treeRank="-1")
        properties = ET.SubElement(entry, "Properties", Count="2", TransientCount="0")
        for prop_name in ("ShowInTree", "Visibility"):
            prop = ET.SubElement(properties, "Property", name=prop_name, type="App::PropertyBool", status="1")
            ET.SubElement(prop, "Bool", value="true")
        for name, net in wire_views:
            provider = deepcopy(lookup[WIRE_VIEW_TEMPLATES[net]])
            provider.set("name", name)
            providers.append(provider)
        providers.set("Count", str(len(providers)))
        referenced = {item.get("file") for item in gui.iter() if item.get("file")}
        with ZipFile(output, "w", ZIP_DEFLATED) as archive:
            for name in raw.namelist():
                archive.writestr(name, raw.read(name))
            for name in sorted(referenced.difference(raw.namelist())):
                archive.writestr(name, prior.read(name))
            archive.writestr("GuiDocument.xml", ET.tostring(gui, encoding="utf-8", xml_declaration=True))


def main():
    doc = App.openDocument(str(SOURCE))
    doc.Label = "Smart Wheel - Wiring review"
    obstacles = [(obj.Name, obj.Shape) for group in
                 (doc.Stationary, doc.Rotating, doc.Electronics, doc.ChassisReference)
                 for obj in group.Group]
    keepouts = list(service_envelopes())
    for name in ("HeaderPlugAccess", "NanoUsbAccess"):
        obj = doc.getObject(name)
        if obj:
            keepouts.append((name, obj.Shape))
    group = doc.addObject("App::DocumentObjectGroup", "Harness")
    group.Label = "Provisional wire routing"
    records, views = [], []
    modeled_wires = []
    for index, route in enumerate(DATA["wires"], 1):
        start, end = (DATA["nodes"][route[key]] for key in ("from", "to"))
        points = [App.Vector(*point) for point in [start, *route["via"], end]]
        name = f"HarnessWire{index:02d}"
        wire = doc.addObject("Part::Feature", name)
        wire.Label = f'{route["net"]} | {route["from"]} to {route["to"]}'
        shape = tube(points, route["od"] / 2)
        if not shape.isValid() or len(shape.Solids) != 1:
            raise ValueError(f"{name} does not form a valid wire envelope.")
        wire.Shape = shape
        group.addObject(wire)
        views.append((name, route["net"]))
        modeled_wires.append((name, {route["from"], route["to"]}, shape))
        records.append({
            "name": name, "net": route["net"], "from": route["from"], "to": route["to"],
            "length_mm": round(sum((b - a).Length for a, b in zip(points, points[1:])), 1),
            "solid_intersections": intersection_names(shape, obstacles),
            "access_intersections": intersection_names(shape, keepouts),
        })
    overlaps = []
    for (first, first_ends, a), (second, second_ends, b) in combinations(modeled_wires, 2):
        if first_ends.isdisjoint(second_ends) and a.BoundBox.intersect(b.BoundBox):
            volume = a.common(b).Volume
            if volume > 0.01:
                overlaps.append({"wires": [first, second], "overlap_mm3": round(volume, 3)})
    doc.recompute()
    with TemporaryDirectory() as scratch:
        raw_path = Path(scratch) / "harness.FCStd"
        doc.saveAs(str(raw_path))
        preserve_view(raw_path, OUTPUT / "SmartWheel-Wiring.FCStd", views)
    report = {"status": "Routing review only", "wire_routes": records, "wire_crossings": overlaps,
              "scope": "Nominal static solids and selected tool/plug access envelopes. Shared-endpoint wire intersections are excluded. Bend radius, "
                       "flex, actual terminals, rotating dynamics and slack require physical review."}
    (OUTPUT / "routing-report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    for record in records:
        if record["solid_intersections"] or record["access_intersections"]:
            print(record["name"], record["net"], record["solid_intersections"], record["access_intersections"])


if __name__ == "__main__":
    main()
