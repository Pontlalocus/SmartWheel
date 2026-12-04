"""Generate the standalone Hall module and a drawing from the same native geometry."""

import json
from math import isclose, pi
from pathlib import Path

import FreeCAD as App


OUTPUT = Path(__file__).resolve().parent
CONFIG = OUTPUT.parent / "config" / "assembly.json"
PALETTE = {"PCB": "#357b70", "Header": "#46587b", "HeaderPin": "#77859c",
           "Sensor": "#263347", "SensorPin": "#b47939"}


def build(measured, assumed):
    doc = App.newDocument("A3144Reference")
    doc.Label = "A3144 - Módulo Hall de referencia"
    module = doc.addObject("App::Part", "Module")
    module.Label = "Módulo del sensor magnético"
    dimensions = doc.addObject("App::FeaturePython", "Dimensions")
    dimensions.Label = "Dimensiones (mm)"
    x, y, thickness = measured["pcb_xyz"]
    for name, value in {
        "BoardX": x, "BoardY": y, "BoardThickness": thickness,
        "HeaderCenterX": measured["connector_center_x"], "HeaderHeight": measured["connector_total_height"],
        "HeaderRun": measured["connector_solder_axis_to_tip_x"], "SensorHeight": measured["sensor_total_height"],
        "SensorRun": measured["sensor_horizontal_run"],
    }.items():
        dimensions.addProperty("App::PropertyLength", name, "Medidas")
        setattr(dimensions, name, value)
    for name, key in {
        "SolderDepth": "solder_protrusion_below_pcb", "SensorBendX": "sensor_bend_x",
        "HoleDiameter": "mounting_hole_diameter", "HoleFromRight": "mounting_hole_center_from_right",
        "HoleFromSide": "mounting_hole_center_from_top_and_bottom",
    }.items():
        dimensions.addProperty("App::PropertyLength", name, "Estimaciones")
        setattr(dimensions, name, assumed[key])

    def box(name, label, size, origin=(0, 0, 0)):
        part = doc.addObject("Part::Box", name)
        module.addObject(part)
        part.Label = label
        for prop, value in zip(("Length", "Width", "Height", "Placement.Base.x", "Placement.Base.y", "Placement.Base.z"),
                               (*size, *origin)):
            if isinstance(value, str):
                part.setExpression(prop, value)
            elif prop.startswith("Placement"):
                axis = prop[-1]
                placement = part.Placement
                setattr(placement.Base, axis, value)
                part.Placement = placement
            else:
                setattr(part, prop, value)
        return part

    board = box("Blank", "PCB | placa bruta", ("Dimensions.BoardX", "Dimensions.BoardY", "Dimensions.BoardThickness"))
    for i, y_position in enumerate(("Dimensions.HoleFromSide", "Dimensions.BoardY - Dimensions.HoleFromSide"), 1):
        tool = doc.addObject("Part::Cylinder", f"HoleTool{i}")
        module.addObject(tool)
        tool.Label = f"Agujero de montaje {i} | estimado de la foto"
        tool.setExpression("Radius", "Dimensions.HoleDiameter / 2")
        tool.setExpression("Height", "Dimensions.BoardThickness + 0.02 mm")
        tool.setExpression("Placement.Base.x", "Dimensions.BoardX - Dimensions.HoleFromRight")
        tool.setExpression("Placement.Base.y", y_position)
        tool.Placement.Base = App.Vector(0, 0, -0.01)
        cut = doc.addObject("Part::Cut", f"PCB{i}")
        module.addObject(cut)
        cut.Base, cut.Tool = board, tool
        board.Visibility = tool.Visibility = False
        board = cut
    board.Label = "PCB | dos agujeros de montaje estimados"

    box("Header", "Cuerpo del conector acodado", assumed["connector_body_xyz"],
        ("Dimensions.HeaderCenterX - Length / 2", "(Dimensions.BoardY - Width) / 2", "Dimensions.BoardThickness"))
    box("Sensor", "Encapsulado del sensor Hall", assumed["sensor_body_xyz"],
        ("Dimensions.SensorBendX + Dimensions.SensorRun - Length", "(Dimensions.BoardY - Width) / 2",
         "Dimensions.SensorHeight - Dimensions.SolderDepth - Height"))
    visible = [(board, "PCB"), (doc.Header, "Header"), (doc.Sensor, "Sensor")]
    for prefix, bend, pitch, width, z, start, top in (
        ("HeaderPin", "Dimensions.HeaderCenterX", assumed["connector_pin_pitch"], assumed["connector_pin_width"],
         "Dimensions.HeaderHeight - Dimensions.SolderDepth - Height", "Dimensions.HeaderCenterX - Dimensions.HeaderRun",
         "Header.Placement.Base.z + Header.Height"),
        ("SensorPin", "Dimensions.SensorBendX", assumed["sensor_pin_pitch"], assumed["sensor_pin_width"],
         "Sensor.Placement.Base.z", "Dimensions.SensorBendX", "Dimensions.BoardThickness"),
    ):
        for i, offset in enumerate((-pitch, 0, pitch), 1):
            row = f"(Dimensions.BoardY - Width) / 2 + ({offset:g} mm)"
            length = "Dimensions.HeaderRun + Width / 2" if prefix == "HeaderPin" else "Dimensions.SensorRun - Sensor.Length"
            pin = box(f"{prefix}{i}", f"{prefix} {i} | tramo horizontal", (length, width, width), (start, row, z))
            vertical_x = f"{bend} - Length / 2" if prefix == "HeaderPin" else bend
            leg = box(f"{prefix}Riser{i}", f"{prefix} {i} | tramo vertical",
                      (width, width, f"{pin.Name}.Placement.Base.z - ({top})"), (vertical_x, row, top))
            solder = box(f"{prefix}Solder{i}", f"{prefix} {i} | soldadura bajo el PCB",
                         (width, width, "Dimensions.SolderDepth"), (vertical_x, row, "-Height"))
            visible.extend((part, prefix) for part in (pin, leg, solder))

    doc.recompute()
    for part, _ in visible:
        if not part.Shape.isValid() or len(part.Shape.Solids) != 1 or part.Shape.Volume <= 0:
            raise ValueError(f"Invalid Hall-module feature: {part.Name}")
    expected_board_volume = (x * y - 2 * pi * (dimensions.HoleDiameter.Value / 2)**2) * thickness
    assert isclose(board.Shape.Volume, expected_board_volume)
    doc.saveAs(str(OUTPUT / "A3144-Reference.FCStd"))
    return doc, visible


def draw(doc, visible):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Circle, Rectangle

    ink = "#172536"
    d = doc.Dimensions
    x, y, t = (getattr(d, name).Value for name in ("BoardX", "BoardY", "BoardThickness"))
    hx, sx = d.HeaderCenterX.Value, d.SensorBendX.Value
    ht, st = doc.HeaderPin2.Shape.BoundBox.XMin, doc.Sensor.Shape.BoundBox.XMax
    low = -d.SolderDepth.Value
    zh, zs = low + d.HeaderHeight.Value, low + d.SensorHeight.Value
    fig, (top, side) = plt.subplots(2, 1, figsize=(10, 8.2), gridspec_kw={"height_ratios": [1.5, 1]})
    fig.subplots_adjust(left=.08, right=.92, top=.82, bottom=.17, hspace=.34)
    fig.text(.08, .94, "A3144 · Módulo del sensor Hall", fontsize=23, weight="bold", color=ink)
    fig.text(.08, .89, "Cotas en mm · Conector y sensor acodados 90°", fontsize=12, color=ink)

    def dim(ax, start, end, label, offset, vertical=False):
        ax.annotate("", xy=end, xytext=start, arrowprops={"arrowstyle": "<->", "color": ink, "shrinkA": 0, "shrinkB": 0})
        middle = tuple((a + b) / 2 for a, b in zip(start, end))
        ax.annotate(label, middle, xytext=offset, textcoords="offset points", ha="center", va="center",
                    fontsize=10, rotation=90 if vertical else 0, color=ink)

    for ax, axis, title in ((top, "Y", "Vista superior · X/Y"), (side, "Z", "Vista lateral · X/Z")):
        ax.set_title(title, color=ink, loc="left", weight="bold", fontsize=12)
        ax.set_aspect("equal")
        ax.axis("off")
        ax.set_xlim(ht - 6, st + 6)
        for obj, color in visible:
            if axis == "Y" and "Solder" in obj.Name:
                continue
            bb = obj.Shape.BoundBox
            ax.add_patch(Rectangle((bb.XMin, getattr(bb, f"{axis}Min")), bb.XLength, getattr(bb, f"{axis}Length"),
                                   facecolor=PALETTE[color], edgecolor=ink, linewidth=.35))

    for tool in (doc.HoleTool1, doc.HoleTool2):
        center = tool.Placement.Base
        top.add_patch(Circle((center.x, center.y), tool.Radius.Value, facecolor="white", edgecolor=ink, linewidth=.55))
    top.set_ylim(-3.8, y + 4.5)
    top.vlines((0, x), y, y + 2.7, color=ink, linewidth=.5)
    top.hlines((0, y), x, st + 3.7, color=ink, linewidth=.5)
    dim(top, (0, y + 2.4), (x, y + 2.4), f"X {x:g}", (0, 8))
    dim(top, (st + 3.3, 0), (st + 3.3, y), f"Y {y:g}", (9, 0), True)
    top.text(x / 2, y - 2.3, "PCB", color="white", ha="center", va="center", fontsize=10)
    top.annotate(f"Centro del conector a {hx:g} del canto izquierdo", xy=(hx, doc.Header.Shape.BoundBox.YMin), xytext=(0, -2.6),
                 ha="left", color=ink, fontsize=9, arrowprops={"arrowstyle": "-", "linewidth": .55, "color": ink})

    side.set_ylim(-4.7, zh + 4)
    side.vlines(hx, low - .4, zh + 2.3, color=ink, linewidth=.55, linestyles="dashdot")
    for start, end, elevation, value in ((ht, hx, zh, d.HeaderRun.Value), (sx, st, zs, d.SensorRun.Value)):
        side.vlines(start, elevation, elevation + 2.3, color=ink, linewidth=.5)
        if end != hx:
            side.vlines(end, elevation, elevation + 2.3, color=ink, linewidth=.5)
        dim(side, (start, elevation + 1.9), (end, elevation + 1.9), f"{value:g}", (0, 8))
    for x_dim, feature_x, solder_x, top_z, height in ((ht - 2.5, ht, hx, zh, d.HeaderHeight.Value),
                                                      (st + 2.5, st, sx, zs, d.SensorHeight.Value)):
        side.hlines(top_z, min(x_dim, feature_x), max(x_dim, feature_x), color=ink, linewidth=.5)
        side.hlines(low, min(x_dim, solder_x), max(x_dim, solder_x), color=ink, linewidth=.5)
        dim(side, (x_dim, low), (x_dim, top_z), f"{height:g}", (-9 if x_dim < 0 else 9, 0), True)
    side.annotate(f"PCB {t:g}", xy=(x / 2, t / 2), xytext=(x / 2 + 1.8, -3.1), fontsize=9, color=ink,
                  arrowprops={"arrowstyle": "->", "linewidth": .6, "color": ink})
    fig.text(.08, .093, "Conector: 8 mm en X desde el eje de las terminales soldadas hasta las puntas.", fontsize=10, color=ink)
    fig.text(.08, .071, "Sensor: 14 mm en X desde el doblez hasta el extremo, origen por confirmar.", fontsize=9, color=ink)
    fig.text(.08, .052, "Posición del doblez del sensor, agujeros, huellas y reparto de altura de soldadura estimados.", fontsize=9, color=ink)
    fig.savefig(OUTPUT / "A3144-Dimensions.png", dpi=170)
    plt.close(fig)


if __name__ == "__main__":
    data = json.loads(CONFIG.read_text(encoding="utf-8"))["board_references"]["A3144"]
    draw(*build(data["measured"], data["assumed"]))
