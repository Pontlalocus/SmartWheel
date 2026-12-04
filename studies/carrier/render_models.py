"""Render the carrier study from its saved FreeCAD solids."""
from pathlib import Path

import FreeCAD as App
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
from matplotlib.patches import Patch
import numpy as np

HERE = Path(__file__).resolve().parent
COLORS = {
    "Carrier": "#36556c", "NanoTray": "#deab46", "DRV8871": "#a24b77",
    "MT3608": "#338778", "ArduinoNano": "#267cb9", "HallBreakout": "#548049",
    "Hall": "#bc8846", "HeaderAdapter": "#627e53", "Connector5Pin": "#343e48",
    "MotorHousing": "#aebac1", "MotorClampCap": "#789bb1",
}
BASE = ["Carrier", "NanoTray", "MotorHousing", "MotorClampCap", "DRV8871",
        "MT3608", "ArduinoNano", "HallBreakout", "Hall", "HeaderAdapter", "Connector5Pin"]
OFFSETS = {
    "NanoTray": (0, 22, 20), "ArduinoNano": (0, 22, 36),
    "DRV8871": (-3, -17, 17), "MT3608": (19, -27, -23),
    "HallBreakout": (20, 15, 2), "Hall": (20, 15, 2),
    "MotorClampCap": (-6, -3, 22), "MotorHousing": (-20, 0, 10),
    "HeaderAdapter": (-13, -12, 12), "Connector5Pin": (-13, -12, 12),
}


def render(doc, names, filename, title, legend, offsets=None):
    offsets = offsets or {}
    fig, ax = plt.subplots(figsize=(11, 7), facecolor="#f6f8fa")
    ax.set_facecolor("#f6f8fa")
    camera = np.array([.65, -.95, .9])
    camera /= np.linalg.norm(camera)
    horizontal = np.cross([0,0,1], camera)
    horizontal /= np.linalg.norm(horizontal)
    vertical = np.cross(camera, horizontal)
    polygons, depths, shades = [], [], []
    for name in names:
        obj = doc.getObject(name)
        if obj is None:
            continue
        vertices, facets = obj.Shape.tessellate(.12)
        if not facets:
            continue
        triangles = (np.array([tuple(p) for p in vertices]) + offsets.get(name, (0,0,0)))[np.array(facets)]
        normal = np.cross(triangles[:,1] - triangles[:,0], triangles[:,2] - triangles[:,0])
        normal /= np.maximum(np.linalg.norm(normal, axis=1, keepdims=True), 1e-9)
        light = .68 + .32*np.maximum(normal @ np.array([.32,-.32,.89]), 0)
        rgb = np.array(matplotlib.colors.to_rgb(COLORS.get(name, "#7c8994")))
        polygons.extend(triangles @ np.column_stack((horizontal, vertical)))
        depths.extend(triangles.mean(axis=1) @ camera)
        shades.extend(np.minimum(1, light[:, None]*rgb))
    order = np.argsort(depths)
    ax.add_collection(PolyCollection(np.array(polygons)[order], facecolors=np.array(shades)[order],
                                     edgecolors="face", linewidths=.16))
    ax.autoscale()
    ax.set_aspect("equal")
    ax.axis("off")
    fig.suptitle(title, x=.07, y=.94, ha="left", fontsize=23, color="#142838", fontweight="bold")
    fig.legend(handles=[Patch(color=COLORS[key], label=label) for key, label in legend],
               ncol=4, loc="lower center", bbox_to_anchor=(.5,.07), frameon=False, fontsize=11)
    fig.subplots_adjust(left=.06,right=.94,bottom=.18,top=.86)
    fig.savefig(HERE / filename,dpi=155)
    plt.close(fig)


if __name__ == "__main__":
    doc = App.openDocument(str(HERE / "SmartWheelV3.FCStd"))
    hardware = [obj.Name for obj in doc.Stationary.Group if obj.Name.startswith("TrayFastener")]
    legend = [("Carrier","Portador"),("NanoTray","Bandeja Nano"),("DRV8871","DRV8871"),
              ("MT3608","MT3608"),("ArduinoNano","Arduino Nano"),("HallBreakout","Sensor Hall")]
    render(doc, BASE + hardware, "conjunto-portador.png", "Portador revisado · Conjunto montado", legend)
    render(doc, BASE, "despiece-portador.png", "Portador revisado · Vista de despiece", legend, OFFSETS)
    render(doc, ["Carrier","NanoTray"], "piezas-portador.png", "Portador revisado · Piezas evaluadas", legend[:2],
           {"NanoTray": (0,28,6)})
