"""Compare measured-board solids in actual carrier mounting frames."""
from pathlib import Path
import csv
import FreeCAD as App
import Part

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def evaluate():
    rows = []
    for variant, assembly in [('v01',ROOT/'cad/SmartWheelV3.FCStd'), ('review',HERE/'SmartWheelV3.FCStd')]:
        doc = App.openDocument(str(assembly))
        for name, filename in [('DRV8871','DRV8871'),('MT3608','MT3608'),('HallBreakout','A3144')]:
            board = App.openDocument(str(ROOT/'electronics'/f'{filename}-Reference.FCStd'))
            solids = [p.Shape for p in board.Module.Group if p.Visibility and hasattr(p,'Shape') and not p.Shape.isNull()]
            shape = Part.makeCompound(solids)
            bounds = doc.getObject(name).Shape.BoundBox
            base = App.Vector(bounds.XMin, bounds.YMin, bounds.ZMin)
            rotation = App.Rotation()
            if name == 'MT3608':
                base = App.Vector(bounds.XMin, bounds.YMax, bounds.ZMax)
                rotation = App.Rotation(App.Vector(1,0,0),180)
            elif name == 'HallBreakout':
                rotation = App.Rotation(App.Vector(0,1,0),App.Vector(0,0,1),App.Vector(1,0,0),'ZXY')
            frame = App.Placement(base,rotation)
            if variant == 'review':
                frame = doc.getObject(name).Shape.Placement
            shape.Placement = frame
            for target in doc.Stationary.Group + doc.Rotating.Group + doc.Electronics.Group + doc.ChassisReference.Group:
                if target.Name == name or (name == 'HallBreakout' and target.Name == 'Hall'):
                    continue
                vol = shape.common(target.Shape).Volume
                if vol > 0.001:
                    rows.append([variant,name,target.Name,round(vol,3)])
            App.closeDocument(board.Name)
        App.closeDocument(doc.Name)
    with (HERE/'measured-overlaps.csv').open('w',newline='') as f:
        writer=csv.writer(f)
        writer.writerow(['variant','board_in_existing_local_frame','intersecting_object','volume_mm3'])
        writer.writerows(rows)


if __name__ == '__main__':
    evaluate()
