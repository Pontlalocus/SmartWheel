"""Generate the independent boost-converter reference and dimensioned diagram."""

import json
from itertools import combinations, product
from math import isclose
from pathlib import Path

import FreeCAD as App


OUTPUT = Path(__file__).resolve().parent
CONFIG = OUTPUT.parent / "config" / "assembly.json"
COLORS = {"PCB": "#34796e", "USB": "#8796a5", "Inductor": "#425575",
          "Trimmer": "#ba7027", "Terminal": "#645278"}


def build(measured, assumed, terminal_reference):
    doc = App.newDocument("MT3608Reference")
    doc.Label = "MT3608 - Convertidor DC/DC de referencia"
    dimensions = doc.addObject("App::FeaturePython", "Dimensions")
    dimensions.Label = "Dimensiones (mm)"
    x, y = measured["pcb_xy"]
    values = {
        "BoardX": x, "BoardY": y, "OverallX": measured["overall_x_with_usb"],
        "PCBThickness": measured["pcb_thickness"],
        "USBHeight": measured["usb_height_from_pcb_bottom_axis_to_confirm"],
        "InductorHeight": measured["inductor_height_from_pcb_bottom"],
        "TrimmerHeight": measured["trimmer_height_from_pcb_bottom"],
        "TerminalAbovePCB": terminal_reference["female_header_height_above_pcb"],
        "TerminalTotalHeight": terminal_reference["female_header_total_height"],
    }
    for key, value in values.items():
        dimensions.addProperty("App::PropertyLength", key, "Medidas y referencia DRV8871")
        setattr(dimensions, key, value)
    module = doc.addObject("App::Part", "Module")
    module.Label = "Convertidor DC/DC boost"

    def box(name, label, xy, origin_xy, height, base_z):
        part = doc.addObject("Part::Box", name)
        module.addObject(part)
        part.Label = label
        part.Length, part.Width = xy
        part.Placement.Base = App.Vector(*origin_xy, 0)
        part.setExpression("Height", height)
        if base_z:
            part.setExpression("Placement.Base.z", base_z)
        return part

    pcb = box("PCB", "PCB", (x, y), (0, 0), "Dimensions.PCBThickness", None)
    pcb.setExpression("Length", "Dimensions.BoardX")
    pcb.setExpression("Width", "Dimensions.BoardY")
    usb = box("USB", "Conector USB", assumed["usb_xy"], (0, 0),
              "Dimensions.USBHeight - Dimensions.PCBThickness", "Dimensions.PCBThickness")
    usb.setExpression("Placement.Base.x", "Dimensions.OverallX - Length")
    usb.setExpression("Placement.Base.y", "(Dimensions.BoardY - Width) / 2")
    for name, label, key in (("Inductor", "Inductor", "inductor"), ("Trimmer", "Resistencia de precisión", "trimmer")):
        box(name, label, assumed[f"{key}_xy"], assumed[f"{key}_origin_xy"],
            f"Dimensions.{name}Height - Dimensions.PCBThickness", "Dimensions.PCBThickness")

    terminal_xy = assumed["terminal_xy"]
    mx, my = assumed["terminal_edge_margin_xy"]
    for index, (right, upper) in enumerate(product((False, True), repeat=2), start=1):
        terminal = box(f"Terminal{index}", f"Terminal hembra {index} | posición provisional", terminal_xy, (mx, my),
                       "Dimensions.TerminalAbovePCB", "Dimensions.PCBThickness")
        if right:
            terminal.setExpression("Placement.Base.x", f"Dimensions.BoardX - Length - {mx:g} mm")
        if upper:
            terminal.setExpression("Placement.Base.y", f"Dimensions.BoardY - Width - {my:g} mm")
        tails = box(f"Tails{index}", f"Terminal {index} bajo el PCB | envolvente", terminal_xy, (0, 0),
                    "Dimensions.TerminalTotalHeight - Dimensions.TerminalAbovePCB - Dimensions.PCBThickness", "-Height")
        for prop in ("Length", "Width", "Placement.Base.x", "Placement.Base.y"):
            tails.setExpression(prop, f"{terminal.Name}.{prop}")

    doc.recompute()
    for part in module.Group:
        if not part.Shape.isValid() or len(part.Shape.Solids) != 1:
            raise ValueError(f"Invalid shape for {part.Name}")
    for first, second in combinations(module.Group, 2):
        if first.Shape.common(second.Shape).Volume > 1e-6:
            raise ValueError(f"Overlapping envelopes: {first.Name} and {second.Name}")
    for name in ("USB", "Inductor", "Trimmer"):
        assert isclose(doc.getObject(name).Shape.BoundBox.ZMax, values[f"{name}Height"])
    assert isclose(usb.Shape.BoundBox.XMax, values["OverallX"])
    doc.saveAs(str(OUTPUT / "MT3608-Reference.FCStd"))
    return doc


def draw(doc):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle

    ink = "#172536"
    fig, (top, heights) = plt.subplots(1, 2, figsize=(12, 5.5), gridspec_kw={"width_ratios": [1.13, 1]})
    fig.subplots_adjust(left=.055, right=.96, top=.75, bottom=.24, wspace=.26)
    fig.text(.055, .9, "MT3608 · Convertidor DC/DC boost", color=ink, fontsize=24, weight="bold")
    fig.text(.055, .84, "Dimensiones en mm · Referencia de la placa recibida", color=ink, fontsize=12)
    top.set_title("Vista superior · posiciones provisionales", loc="left", weight="bold", color=ink)
    heights.set_title("Alturas desde la cara inferior del PCB", loc="left", weight="bold", color=ink)

    def dimension(start, end, label, offset, rotation=0):
        top.annotate("", xy=end, xytext=start, arrowprops={"arrowstyle": "<->", "color": ink, "shrinkA": 0, "shrinkB": 0})
        midpoint = tuple((a + b) / 2 for a, b in zip(start, end))
        top.annotate(label, midpoint, xytext=offset, textcoords="offset points", ha="center", va="center",
                     fontsize=10, rotation=rotation, color=ink)

    for part in doc.Module.Group:
        if part.Name.startswith("Tails"):
            continue
        bounds = part.Shape.BoundBox
        key = "Terminal" if part.Name.startswith("Terminal") else part.Name
        top.add_patch(Rectangle((bounds.XMin, bounds.YMin), bounds.XLength, bounds.YLength,
                                facecolor=COLORS[key], edgecolor=ink, linewidth=.7))
        label = {"USB": "USB", "Inductor": "Inductor", "Trimmer": "Ajuste", "Terminal": "T"}.get(key)
        if label:
            top.text(bounds.Center.x, bounds.Center.y, label, color="white", ha="center", va="center", fontsize=8.5)

    x, y, overall = (getattr(doc.Dimensions, key).Value for key in ("BoardX", "BoardY", "OverallX"))
    top.vlines((0, x), -2.8, 0, colors=ink, linewidth=.55)
    top.vlines(0, -6.4, -2.8, colors=ink, linewidth=.55)
    top.vlines(overall, -6.4, doc.USB.Shape.BoundBox.YMin, colors=ink, linewidth=.55)
    top.hlines((0, y), -3, 0, colors=ink, linewidth=.55)
    dimension((0, -2.4), (x, -2.4), f"{x:.2f} PCB", (0, -8))
    dimension((0, -6), (overall, -6), f"{overall:.2f} con USB", (0, -8))
    dimension((-2.5, 0), (-2.5, y), f"{y:.2f}", (-9, 0), 90)
    top.set(xlim=(-6, overall + 1.5), ylim=(-8.5, y + 1.5), aspect="equal")
    top.axis("off")

    thickness = doc.Dimensions.PCBThickness.Value
    labels = ("USB*", "Inductor", "Ajuste", "Terminal (×4)")
    for i, name in enumerate(("USB", "Inductor", "Trimmer", "Terminal1")):
        bounds = doc.getObject(name).Shape.BoundBox
        heights.bar(i, thickness, width=.56, color=COLORS["PCB"])
        key = "Terminal" if name == "Terminal1" else name
        heights.bar(i, bounds.ZLength, bottom=thickness, width=.56, color=COLORS[key])
        label = f"{bounds.ZMax:.2f}" if key != "Terminal" else f"{bounds.ZLength:g} sobre PCB"
        heights.text(i, bounds.ZMax + .18, label, ha="center", va="bottom", fontsize=9, color=ink)
    tail = doc.Tails1.Shape.BoundBox
    heights.bar(3, tail.ZMin, width=.56, color=COLORS["USB"])
    heights.axhline(0, color=ink, linewidth=.7)
    heights.set(xticks=range(4), xticklabels=labels, ylim=(tail.ZMin - .8, 12.4), ylabel="Z (mm)")
    heights.spines[["top", "right", "bottom"]].set_visible(False)
    heights.tick_params(axis="x", length=0)
    fig.text(.055, .12, "* USB: se interpretó como Z la altura de 4.31 mm informada en Y. T = terminal hembra.", fontsize=10, color=ink)
    terminal_above = doc.Dimensions.TerminalAbovePCB.Value
    terminal_total = doc.Dimensions.TerminalTotalHeight.Value
    fig.text(.055, .076, f"Terminales · {terminal_above:g} mm sobre el PCB y {terminal_total:g} mm en total. Espesor medido del PCB · {thickness:.2f} mm.",
             fontsize=10, color=ink)
    fig.savefig(OUTPUT / "MT3608-Dimensions.png", dpi=170)
    plt.close(fig)


if __name__ == "__main__":
    references = json.loads(CONFIG.read_text(encoding="utf-8"))["board_references"]
    boost = references["MT3608"]
    draw(build(boost["measured"], boost["assumed"], references[boost["terminal_height_reference"]]["measured"]))
