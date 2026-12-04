"""Rank cardinal print poses with a 45-degree ReLU and slice each with PrusaSlicer."""
import argparse
import csv
import math
import re
import subprocess
import tempfile
from pathlib import Path

import FreeCAD as App
import Mesh
import numpy as np

def filament(path):
    total = support = last = 0.
    role = ''
    for line in path.read_text(errors='replace').splitlines():
        if line.startswith(';TYPE:'):
            role = line[6:]
        elif line.startswith('G92 E'):
            last = float(line.split()[1][1:])
        elif line.startswith(('G1 ', 'G0 ')):
            match = re.search(r' E([-\d.]+)', line)
            if match:
                current = float(match[1])
                if (' X' in line or ' Y' in line) and current > last:
                    total += current-last
                    if role.startswith('Support material'):
                        support += current-last
                last = current
    return total, support


def preview(path, destination):
    """Render a sample of the deposited paths in the +Z trial."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.collections import LineCollection

    position = np.zeros(3)
    last_e = 0.
    layer = 0
    support = False
    segments, colors = [], []
    for line in path.read_text(errors="replace").splitlines():
        if line.startswith(";TYPE:"):
            support = line.startswith(";TYPE:Support material")
        elif line == ";LAYER_CHANGE":
            layer += 1
        elif line.startswith("G92 E"):
            last_e = float(line.split()[1][1:])
        elif line.startswith(("G1 ", "G0 ")):
            new_position = position.copy()
            tokens = dict(re.findall(r" ([XYZE])([-\d.]+)", line))
            for i, axis in enumerate("XYZ"):
                if axis in tokens:
                    new_position[i] = float(tokens[axis])
            e = float(tokens.get("E", last_e))
            if e > last_e and ("X" in tokens or "Y" in tokens) and layer % 2 == 0:
                segments.append((position,new_position))
                colors.append("#ba6726" if support else "#24726d")
            position, last_e = new_position, e
    xyz = np.array(segments)
    projection = np.array([[.85,-.24],[-.53,-.38],[0.,1.]])
    fig, ax = plt.subplots(figsize=(5,4))
    ax.add_collection(LineCollection(xyz @ projection,colors=colors,linewidths=.45))
    ax.autoscale()
    ax.set_aspect("equal")
    ax.axis("off")
    fig.savefig(destination,dpi=140,bbox_inches="tight",pad_inches=.04)
    plt.close(fig)


def study(source, slicer, out, style, part, preview_file):
    results = []
    if source.suffix.lower() == '.fcstd':
        import MeshPart
        model = App.openDocument(str(source.resolve()))
        mesh = MeshPart.meshFromShape(Shape=model.getObject(part).Shape, LinearDeflection=0.06, AngularDeflection=0.15, Relative=False)
    else:
        mesh = Mesh.Mesh(str(source))
    pts, faces = mesh.Topology
    triangles = np.array([tuple(p) for p in pts])[np.array(faces)]
    normals = np.cross(triangles[:,1]-triangles[:,0], triangles[:,2]-triangles[:,0])
    area = np.linalg.norm(normals, axis=1)/2
    normals /= np.maximum(2*area[:,None], 1e-12)
    with tempfile.TemporaryDirectory() as tmp:
        for i, axis in enumerate(np.vstack((np.eye(3), -np.eye(3)))):
            if preview_file and i != 2:
                continue
            heights = triangles @ axis
            elevated = heights.max(axis=1) > heights.min()+0.2
            score = np.sum(area*elevated*np.maximum(0, -normals@axis-math.cos(math.pi/4)))
            pose = mesh.copy()
            pose.transform(App.Rotation(App.Vector(*axis),App.Vector(0,0,1)).toMatrix())
            stl, gcode = (Path(tmp)/n for n in ('trial.stl','trial.gcode'))
            pose.write(str(stl))
            subprocess.run([slicer,'--export-gcode','--output',str(gcode),'--layer-height','0.2','--first-layer-height','0.2','--nozzle-diameter','0.4','--filament-diameter','1.75','--perimeters','3','--fill-density','20%','--support-material','--support-material-style',style,'--support-material-threshold','45','--support-material-contact-distance','0.2','--temperature','240','--bed-temperature','80','--skirts','0','--threads','3',str(stl)],check=True,stdout=subprocess.DEVNULL)
            total,support = filament(gcode)
            if preview_file:
                preview(gcode,preview_file)
                return
            assert total > support >= 0
            results.append([('+X','+Y','+Z','-X','-Y','-Z')[i],round(score,2),round(total/1000,3),round(support/1000,3)])
    with out.open('w',newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['up','relu_mm2','total_filament_m','support_and_interface_m'])
        writer.writerows(results)


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    for arg in ('source','slicer','out'):
        p.add_argument(arg,type=Path)
    p.add_argument('--style', choices=('grid','snug','organic'), default='grid')
    p.add_argument('--part', default='Carrier')
    p.add_argument('--preview', type=Path)
    args = p.parse_args()
    study(args.source,args.slicer,args.out,args.style,args.part,args.preview)
