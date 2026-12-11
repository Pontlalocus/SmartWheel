"""Regenerate the review assembly and nominal rotation report together."""
import json
import runpy
import FreeCAD as App
import Part
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
config = json.loads((ROOT / "config/assembly.json").read_text())
if globals().get("v02_board_clips"):
    config["pcb_snaps"].update(config["pcb_snaps_v02"])
boards = config["boards"]
refs = config["board_references"]
for name, xy in (("DRV8871", "overall_xy"), ("MT3608", "pcb_xy")):
    measured = refs[name]["measured"]
    board = boards[name]
    old_x, old_y, _ = board["size"]
    length, width = measured[xy]
    board["origin"][0] += (old_x - length) / 2
    if name == "DRV8871":
        board["origin"][1] += old_y - width
    board["size"][:2] = [length, width]
    board["thickness"] = measured["pcb_thickness"]

half = config["carrier"]["half_width"]
shelves = []
for name in ("DRV8871", "MT3608"):
    x, y, _ = boards[name]["origin"]
    length, width, _ = boards[name]["size"]
    start_y, end_y = (y - 1, -half) if name == "DRV8871" else (half, y + width + 1)
    shelves.append([[x-1, start_y, -7], [length+2, end_y-start_y, 2]])
    window = config["board_solder_windows"][name]
    window["origin"][:2] = [x+2, y+2]
    window["size"][:2] = [length-4, width-4]
shelves.append([[-10.6, half, -4], [2, 39-half, 8]])
hall = config["hall"]
hall_board = refs["A3144"]["measured"]
layout = refs["A3144"]["assumed"]
length, width, pcb_t = hall_board["pcb_xyz"]
body_l, body_w, body_h = layout["sensor_body_xyz"]
face_x = hall["origin"][0] + hall["size"][0]
center_y = config["magnet"]["radial_offset"]
base_x = face_x - (hall_board["sensor_total_height"] - layout["solder_protrusion_below_pcb"])
base_y = center_y + layout["sensor_bend_x"] + hall_board["sensor_horizontal_run"] - body_l / 2
hall.update(connector_outward=True, breakout_origin=[base_x,base_y,width/2],
            breakout_size=[length,width,pcb_t], origin=[face_x-body_h,center_y-body_l/2,-body_w/2],
            size=[body_h,body_l,body_w])
boards["HallBreakout"] = {"thickness":pcb_t}
# Connect both edge rails to the existing Hall support behind the board.
shelves.append([[base_x-2,base_y-length+2,-width/2-1], [2,4,width+2]])
config["carrier_shelves"] = shelves
tray_parts = {}
joint = config["carrier_print_review"]


def relieve_components(carrier, frames, nano_features):
    # Clip relief around component envelopes, preserving the PCB edge itself.
    clearance = config["pcb_snaps"]["side_gap"]
    models = {}
    for name, source in (("DRV8871","DRV8871"),("MT3608","MT3608"),("HallBreakout","A3144")):
        doc = App.openDocument(str(ROOT / "electronics" / f"{source}-Reference.FCStd"))
        base, rotation, (length,width), _ = frames[name]
        frame = App.Placement(base, rotation)
        seat = Part.makeBox(length + 2*clearance, width + 2*clearance,
                            boards[name]["thickness"] + 0.05, App.Vector(-clearance,-clearance,0))
        seat.Placement = frame.multiply(seat.Placement)
        carrier = carrier.cut(seat)
        if name == "MT3608":
            # Allow the USB-end PCB corners to rise while releasing the side hooks.
            end_relief = Part.makeBox(3+clearance, width+2*clearance,
                                      boards[name]["thickness"]+0.7, App.Vector(length-3,-clearance,0))
            end_relief.Placement = frame.multiply(end_relief.Placement)
            carrier = carrier.cut(end_relief)
        solids = []
        for obj in doc.Module.Group:
            if not obj.Visibility or not hasattr(obj, "Shape"):
                continue
            if name != "HallBreakout" or obj.Name != "Sensor":
                solids.append(obj.Shape.copy())
            if obj.Name.startswith("PCB"):
                continue
            b = obj.Shape.BoundBox
            # Keep support contact on the underside of the laminate.
            bottom = b.ZMin if b.ZMin >= 0 else b.ZMin - clearance
            upper = b.ZMax + 2*config["pcb_snaps"]["vertical_gap"] + clearance
            pocket = Part.makeBox(b.XLength+2*clearance,b.YLength+2*clearance,upper-bottom,
                                  App.Vector(b.XMin-clearance,b.YMin-clearance,bottom))
            pocket.Placement = App.Placement(base,rotation).multiply(pocket.Placement)
            if carrier.common(pocket).Volume > 0.0001:
                carrier = carrier.cut(pocket)
        models[name] = Part.makeCompound(solids)
        models[name].Placement = frame
        App.closeDocument(doc.Name)
    # Form two 7 mm lap joints with M2 fasteners outside the Nano PCB.
    deck = nano_features[0].multiFuse(nano_features[1:]).removeSplitter()
    z0 = config["nano_mount"]["bridge_z"]
    center_y = (joint["nano_lap_start_y"] + joint["nano_lap_end_y"])/2
    centers = [(x+config["nano_mount"]["bridge_width"]/2,center_y)
               for x in config["nano_mount"]["bridge_x"]]
    for x,y in centers:
        pad = Part.makeCylinder(joint["pad_radius"],joint["pad_top_z"]-z0,App.Vector(x,y,z0))
        deck = deck.fuse(pad)
        carrier = carrier.fuse(pad)
        bore = Part.makeCylinder(joint["bore_radius"],12,App.Vector(x,y,-2))
        carrier = carrier.cut(bore)
        deck = deck.cut(bore)
    upper = Part.makeBox(90,80,30,App.Vector(-80,joint["nano_lap_start_y"],joint["nano_lap_contact_z"]))
    distal = Part.makeBox(90,80,40,App.Vector(-80,joint["nano_lap_end_y"],-5))
    tray = deck.common(upper.fuse(distal)).removeSplitter()
    main = carrier.cut(tray).removeSplitter()
    assert all(p.isValid() and len(p.Solids)==1 for p in (main,tray))
    tray_parts.update(main=main,tray=tray,centers=centers)
    return carrier.removeSplitter(), models


def finish(doc, sweeps, checks):
    carrier = doc.getObject("Carrier")
    carrier.Shape = tray_parts["main"]
    deck = doc.addObject("Part::Feature","NanoTray")
    deck.Label = "Bandeja Nano desmontable"
    deck.Shape = tray_parts["tray"]
    doc.Stationary.addObject(deck)
    assert carrier.Shape.common(deck.Shape).Volume < 1e-4
    for x,y in tray_parts["centers"]:
        top = joint["pad_top_z"]
        shank = Part.makeCylinder(config["hardware"]["M2_diameter"]/2,joint["bolt_length"],
                                  App.Vector(x,y,top-joint["bolt_length"]))
        head = Part.makeCylinder(joint["head_radius"],joint["head_height"],App.Vector(x,y,top))
        nut = Part.makeCylinder(joint["nut_radius"],joint["nut_height"],
                                App.Vector(x,y,config["nano_mount"]["bridge_z"]-joint["nut_height"])).cut(shank)
        bolt = doc.addObject("Part::Feature","TrayFastener")
        bolt.Label = "M2 x 10 + tuerca | envolvente"
        bolt.Shape = shank.fuse(head).fuse(nut)
        for obj in doc.Stationary.Group + doc.Electronics.Group + doc.ChassisReference.Group:
            assert bolt.Shape.common(obj.Shape).Volume < 1e-4, obj.Name
        assert all(bolt.Shape.common(sweep).Volume < 1e-4 for sweep in sweeps.values())
        doc.Stationary.addObject(bolt)
    doc.recompute()
    checks.append("PASS  Carrier and NanoTray each form one valid solid with zero common volume. Two M2 fastener envelopes clear stationary objects and rotor sweeps.")


runpy.run_path(
    str(ROOT / "cad/BuildSmartWheel.FCMacro"),
    init_globals={
        "review_config": config,
        "review_output": globals().get("review_output", HERE),
        "review_reliefs": relieve_components,
        "review_finish": finish,
        "continuous_tread_review": globals().get("continuous_tread_review", False),
    },
)
