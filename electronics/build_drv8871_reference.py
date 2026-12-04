"""Build the standalone DRV8871 FCStd and its dimensioned drawing from assembly.json."""

import json
from math import isclose, pi
from pathlib import Path

import FreeCAD as App


OUTPUT = Path(__file__).resolve().parent
CONFIG = OUTPUT.parent / "config" / "assembly.json"


def reference_geometry(measured, assumed):
    x, y = measured["overall_xy"]
    pcb = measured["pcb_thickness"]
    upper = measured["without_green_terminals_z"]
    solder = round(measured["with_green_terminal_solder_z"] - upper, 3)
    header_height = measured["female_header_height_above_pcb"]
    header_tails = round(measured["female_header_total_height"] - header_height - pcb, 3)
    return {
        "PCB": ("PCB | huella exterior provisional", (0, 0, 0), (x, y, pcb), "#327c71"),
        "GreenTerminal": ("Bornera verde | planta provisional",
                          (*assumed["green_terminal_origin_xy"], pcb),
                          (*assumed["green_terminal_xy"], upper - pcb), "#75a04f"),
        "SolderZone": ("Soldadura de la bornera | volumen de referencia",
                       (*assumed["green_solder_origin_xy"], -solder),
                       (*assumed["green_solder_zone_xy"], solder), "#8998a6"),
        "FemaleHeader": ("Header hembra | posición y huella provisionales",
                         (*assumed["female_header_origin_xy"], pcb),
                         (*assumed["female_header_xy"], header_height), "#425373"),
        "FemaleHeaderTails": ("Terminales del header bajo el PCB | volumen de referencia",
                              (*assumed["female_header_origin_xy"], -header_tails),
                              (*assumed["female_header_xy"], header_tails), "#8998a6"),
    }


def build_model(geometry, measured, hole_y_offsets):
    doc = App.newDocument("DRV8871Reference")
    doc.Label = "DRV8871 - Referencia dimensional"
    dimensions = doc.addObject("App::FeaturePython", "Dimensions")
    dimensions.Label = "Medidas recibidas (mm)"
    for axis, length in zip(("OverallX", "OverallY"), measured["overall_xy"]):
        dimensions.addProperty("App::PropertyLength", axis, "Medidas recibidas")
        setattr(dimensions, axis, length)
    group = doc.addObject("App::Part", "Module")
    group.Label = "Módulo DRV8871 (referencia)"
    for name, label in {
        "with_green_terminal_solder_z": "HeightWithSolder",
        "without_green_terminals_z": "HeightWithoutGreenTerminals",
        "pcb_thickness": "PCBThickness",
        "female_header_total_height": "FemaleHeaderTotalHeight",
        "female_header_height_above_pcb": "FemaleHeaderHeightAbovePCB",
        "mounting_hole_diameter": "MountingHoleDiameter",
        "mounting_hole_edge_gap": "MountingHoleEdgeGap",
    }.items():
        dimensions.addProperty("App::PropertyLength", label, "Medidas recibidas")
        setattr(dimensions, label, measured[name])
    solid_objects = {}
    for name, (label, origin, size, _) in geometry.items():
        box = doc.addObject("Part::Box", name)
        group.addObject(box)
        box.Label = label
        box.Length, box.Width, box.Height = size
        box.Placement.Base = App.Vector(*origin)
        solid_objects[name] = box
    solid_objects["PCB"].setExpression("Length", "Dimensions.OverallX")
    solid_objects["PCB"].setExpression("Width", "Dimensions.OverallY")
    solid_objects["PCB"].setExpression("Height", "Dimensions.PCBThickness")
    solid_objects["GreenTerminal"].setExpression("Height", "Dimensions.HeightWithoutGreenTerminals - Dimensions.PCBThickness")
    solid_objects["GreenTerminal"].setExpression("Placement.Base.z", "Dimensions.PCBThickness")
    solid_objects["SolderZone"].setExpression("Height", "Dimensions.HeightWithSolder - Dimensions.HeightWithoutGreenTerminals")
    solid_objects["SolderZone"].setExpression("Placement.Base.z", "-Height")
    solid_objects["FemaleHeader"].setExpression("Height", "Dimensions.FemaleHeaderHeightAbovePCB")
    solid_objects["FemaleHeader"].setExpression("Placement.Base.z", "Dimensions.PCBThickness")
    tails = solid_objects["FemaleHeaderTails"]
    for prop in ("Length", "Width", "Placement.Base.x", "Placement.Base.y"):
        tails.setExpression(prop, f"FemaleHeader.{prop}")
    tails.setExpression("Height", "Dimensions.FemaleHeaderTotalHeight - Dimensions.FemaleHeaderHeightAbovePCB - Dimensions.PCBThickness")
    tails.setExpression("Placement.Base.z", "-Height")
    pcb = solid_objects["PCB"]
    pcb.Label = "PCB | placa bruta"
    for index, (edge, offset) in enumerate(zip(("inferior", "superior"), hole_y_offsets), start=1):
        position = f"Hole{index}CenterFromEdge"
        dimensions.addProperty("App::PropertyLength", position, "Posiciones estimadas de la foto")
        setattr(dimensions, position, offset)
        tool = doc.addObject("Part::Cylinder", f"HoleTool{index}")
        tool.Label = f"Agujero {edge} derecho | posición Y estimada"
        group.addObject(tool)
        tool.setExpression("Radius", "Dimensions.MountingHoleDiameter / 2")
        tool.setExpression("Height", "Dimensions.PCBThickness + 0.02 mm")
        tool.Placement.Base = App.Vector(0, 0, -0.01)
        tool.setExpression("Placement.Base.x", "Dimensions.OverallX - Dimensions.MountingHoleEdgeGap - Radius")
        y_expression = f"Dimensions.{position}"
        if edge == "superior":
            y_expression = f"Dimensions.OverallY - {y_expression}"
        tool.setExpression("Placement.Base.y", y_expression)
        cut = doc.addObject("Part::Cut", f"PCBWithHole{index}")
        cut.Label = f"PCB | {index} agujero(s) pasante(s)"
        group.addObject(cut)
        cut.Base, cut.Tool = pcb, tool
        pcb.Visibility = tool.Visibility = False
        pcb = cut
    solid_objects["PCB"] = pcb
    doc.recompute()
    for name, obj in solid_objects.items():
        shape = obj.Shape
        _, origin, size, _ = geometry[name]
        bounds = shape.BoundBox
        actual = (bounds.XMin, bounds.YMin, bounds.ZMin, bounds.XLength, bounds.YLength, bounds.ZLength)
        if not shape.isValid() or len(shape.Solids) != 1 or any(abs(a - b) > 1e-6 for a, b in zip(actual, (*origin, *size))):
            raise ValueError(f"Invalid DRV8871 reference geometry: {name}")
    radius = measured["mounting_hole_diameter"] / 2
    x, y = measured["overall_xy"]
    expected_volume = (x * y - len(hole_y_offsets) * pi * radius**2) * measured["pcb_thickness"]
    if not isclose(pcb.Shape.Volume, expected_volume, abs_tol=1e-6):
        raise ValueError("The PCB holes do not remove the expected through-hole volume.")
    doc.saveAs(str(OUTPUT / "DRV8871-Reference.FCStd"))


def draw(geometry, measured, hole_y_offsets):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Circle, Rectangle

    ink, muted = "#172536", "#4a5868"
    fig, (top, side) = plt.subplots(1, 2, figsize=(12, 5.9), facecolor="white")
    fig.subplots_adjust(left=.065, right=.96, bottom=.22, top=.76, wspace=.20)
    fig.text(.065, .92, "DRV8871 · Referencia dimensional", color=ink, fontsize=24, weight="bold")
    fig.text(.065, .86, "Medidas del módulo recibido  |  mm  |  Geometría simplificada", color=muted, fontsize=12)

    def block(ax, name, vertical):
        _, origin, size, color = geometry[name]
        ax.add_patch(Rectangle((origin[0], origin[vertical]), size[0], size[vertical],
                               facecolor=color, edgecolor=ink, linewidth=.8))

    def dimension(ax, start, end, value, offset, vertical=False):
        ax.annotate("", xy=end, xytext=start, arrowprops={"arrowstyle": "<->", "color": ink, "shrinkA": 0, "shrinkB": 0})
        center = tuple((a + b) / 2 for a, b in zip(start, end))
        ax.annotate(f"{value:g}", center, xytext=offset, textcoords="offset points", ha="center", va="center",
                    fontsize=10, color=ink, rotation=90 if vertical else 0)

    x, y = measured["overall_xy"]
    pcb = measured["pcb_thickness"]
    upper = measured["without_green_terminals_z"]
    total = measured["with_green_terminal_solder_z"]
    header = measured["female_header_height_above_pcb"]
    header_total = measured["female_header_total_height"]
    header_top = pcb + header
    header_tip_z = geometry["FemaleHeaderTails"][1][2]
    low = upper - total

    for ax, title in ((top, "Vista superior · X/Y"), (side, "Vista lateral · X/Z")):
        ax.set_title(title, color=ink, loc="left", fontsize=13, pad=10, weight="bold")
        ax.set_aspect("equal", adjustable="box")
        ax.axis("off")

    for name in ("PCB", "GreenTerminal", "FemaleHeader"):
        block(top, name, 1)
    for name, label in (("GreenTerminal", "Bornera"), ("FemaleHeader", "Header")):
        _, origin, size, _ = geometry[name]
        top.text(origin[0] + size[0] / 2, origin[1] + size[1] / 2, label,
                 ha="center", va="center", color="white", fontsize=9, rotation=90)
    diameter = measured["mounting_hole_diameter"]
    gap = measured["mounting_hole_edge_gap"]
    center_from_right = gap + diameter / 2
    center_x = x - center_from_right
    hole_y = (hole_y_offsets[0], y - hole_y_offsets[1])
    for center_y in hole_y:
        top.add_patch(Circle((center_x, center_y), diameter / 2, facecolor="white", edgecolor=ink, linewidth=.8))
    top.annotate(f"{len(hole_y)} × Ø{diameter:.2f}", xy=(center_x - diameter / 2, hole_y[1]), xytext=(center_x - 3.3, hole_y[1]),
                 ha="right", va="center", color="white", fontsize=9, arrowprops={"arrowstyle": "-", "color": "white"})
    top.hlines(hole_y[0], x - gap, x, colors="white", linewidth=1)
    top.text(x + .25, hole_y[0], f"{gap:.2f}", ha="left", va="center", color=ink, fontsize=8)
    top.vlines((0, x), -4.4, 0, color=muted, linewidth=.55)
    top.hlines((0, y), -4.5, 0, color=muted, linewidth=.55)
    dimension(top, (0, -3.6), (x, -3.6), x, (0, -9))
    dimension(top, (-3.6, 0), (-3.6, y), y, (-10, 0), True)
    top.set(xlim=(-7, 28.5), ylim=(-6.5, 23))

    for name in geometry:
        block(side, name, 2)
    side.hlines(0, -8, x + 1, colors=muted, linestyles="dotted", linewidth=.75)
    solder_x = geometry["SolderZone"][1][0]
    terminal_x = geometry["GreenTerminal"][1][0]
    header_right = geometry["FemaleHeader"][1][0] + geometry["FemaleHeader"][2][0]
    for level, start_x, end_x in ((low, -8, solder_x), (upper, -8, terminal_x), (pcb, x, x + 4.5),
                                   (header_top, header_right, x + 8), (header_tip_z, header_right, x + 8)):
        side.hlines(level, start_x, end_x, colors=muted, linewidth=.55)
    dimension(side, (-7, low), (-7, upper), total, (-10, 0), True)
    dimension(side, (-3.4, 0), (-3.4, upper), upper, (-9, 0), True)
    dimension(side, (x + 3.8, pcb), (x + 3.8, header_top), header, (10, 0), True)
    dimension(side, (x + 7.5, header_tip_z), (x + 7.5, header_top), header_total, (10, 0), True)
    side.annotate(f"{pcb:g} PCB", xy=(x, pcb / 2), xytext=(17.5, -5.2), ha="center", fontsize=9,
                  color=ink, arrowprops={"arrowstyle": "->", "color": ink, "linewidth": .7})
    side.set(xlim=(-10, x + 10.5), ylim=(-7, 17))

    fig.text(.065, .165, "Bornera: 14.4 incluye la soldadura · 11.6 sin las terminales verdes.",
             fontsize=10, color=ink)
    fig.text(.065, .127, f"Header: {header:g} sobre el PCB · {header_total:g} total con terminales · {-header_tip_z:.2f} bajo el PCB (calculado).",
             fontsize=10, color=ink)
    fig.text(.065, .09, f"Centros a {center_from_right:.2f} mm del canto derecho · Separación ≈ {hole_y[1] - hole_y[0]:.1f} mm estimada de la foto.",
             fontsize=10, color=muted)
    fig.text(.065, .05, "También por confirmar: huellas de los conectores y caras de referencia de las alturas.", fontsize=10, color=muted)
    fig.savefig(OUTPUT / "DRV8871-Dimensions.png", dpi=170)
    plt.close(fig)


def main():
    data = json.loads(CONFIG.read_text(encoding="utf-8"))["board_references"]["DRV8871"]
    measured = data["measured"]
    geometry = reference_geometry(measured, data["assumed"])
    hole_y_offsets = tuple(data["assumed"][f"mounting_hole_center_from_{edge}_edge"] for edge in ("lower", "upper"))
    build_model(geometry, measured, hole_y_offsets)
    draw(geometry, measured, hole_y_offsets)


if __name__ == "__main__":
    main()
