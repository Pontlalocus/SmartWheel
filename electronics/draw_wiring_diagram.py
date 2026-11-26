"""Draw the wiring diagram from the same netlist used by the FreeCAD overlay."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch


OUTPUT = Path(__file__).resolve().parent
DATA = json.loads((OUTPUT.parent / "config" / "wiring.json").read_text(encoding="utf-8"))
NETS = {item[end]: item["net"] for item in DATA["wires"] for end in ("from", "to")}
for pin in DATA["external_header"]:
    NETS[f'J1.{pin["pin"]}'] = pin["net"]

CARDS = [
    ("J1", "Five-pin vehicle header", "Pin numbers are an assignment. Mark pin 1.",
     [("1", "Regulated 5 V from host"), ("2", "Return to host"),
      ("3", "Host TX → module RX"), ("4", "Module TX → host RX"), ("5", "Leave open")]),
    ("Boost", "MT3608 boost converter", "Adjust output before connecting the driver.",
     [("IN+", "Regulated 5 V"), ("IN-", "Ground splice G0"),
      ("OUT+", "7.2 V initial setting"), ("OUT-", "Driver power return")]),
    ("Driver", "DRV8871 motor driver", "Motor rail only. Check the board's ILIM resistor.",
     [("VM", "From boost OUT+"), ("GND", "From boost OUT-"),
      ("IN1", "Nano D5 PWM"), ("IN2", "Nano D6 PWM"),
      ("OUT1", "To motor A"), ("OUT2", "To motor B")]),
    ("Nano", "Arduino Nano Classic", "5 V logic assumed. UART uses software serial.",
     [("5V", "Regulated 5 V"), ("GND", "Logic return"), ("D2", "From Hall S"),
      ("D5", "To driver IN1"), ("D6", "To driver IN2"),
      ("D10", "RX from host TX"), ("D11", "TX to host RX")]),
    ("Hall", "A3144 Hall breakout", "Connect by silkscreen. Check pull-up on S.",
     [("VCC", "Regulated 5 V"), ("GND", "Logic return"), ("S", "To Nano D2")]),
    ("Motor", "N20 brushed motor", "6 V rated. Starts and reversals need current checks.",
     [("A", "From driver OUT1"), ("B", "From driver OUT2")]),
]


def main():
    fig = plt.figure(figsize=(15.5, 10), dpi=135, facecolor="#eef3f7")
    ink, muted = "#172539", "#526780"
    fig.text(.046, .941, "Smart Wheel wiring diagram", color=ink, fontsize=27, weight="bold")
    fig.text(.047, .907, "One wheel module • Match the net labels to connect the boards",
             color=muted, fontsize=12)
    fig.text(.047, .864, "POWER  •  J1 regulated 5 V to Nano, Hall and MT3608  →  7.2 V initial boost to DRV8871  →  N20",
             color=ink, fontsize=11.5, weight="bold")
    for i, (prefix, title, caption, pins) in enumerate(CARDS):
        x, y = .047 + (i % 3) * .307, .484 - (i // 3) * .373
        fig.add_artist(FancyBboxPatch((x, y), .282, .323, transform=fig.transFigure,
                                     boxstyle="round,pad=0.009,rounding_size=0.012",
                                     facecolor="white", edgecolor="none"))
        fig.text(x + .009, y + .291, title, color=ink, fontsize=15, weight="bold")
        for j, (pin, detail) in enumerate(pins):
            net = NETS[f"{prefix}.{pin}"]
            net_color = DATA["nets"].get(net, {}).get("color", muted)
            row = y + .253 - j * .028
            fig.text(x + .010, row, pin, fontsize=10.5, color=ink, weight="bold")
            fig.text(x + .052, row, net, fontsize=10.0, color=net_color, weight="bold")
            fig.text(x + .137, row, detail, fontsize=9.4, color=ink)
        fig.text(x + .009, y + .037, caption, fontsize=8.5, color=muted)
    fig.text(.047, .064, "P5 joins +5V branches. G0 joins logic returns with boost IN−. Verify IN− and OUT− are common on the actual module.",
             fontsize=9.5, color=muted)
    fig.text(.047, .041, "Disconnect USB while externally powering the Nano until its power isolation is verified. Match host UART logic levels.",
             fontsize=9.5, color=muted)
    fig.savefig(OUTPUT / "wiring-diagram.png", facecolor=fig.get_facecolor())
    svg_path = OUTPUT / "wiring-diagram.svg"
    fig.savefig(svg_path, facecolor=fig.get_facecolor())
    svg_lines = svg_path.read_text(encoding="utf-8").splitlines()
    svg_path.write_text("\n".join(line.rstrip() for line in svg_lines) + "\n", encoding="utf-8")
    plt.close(fig)


if __name__ == "__main__":
    main()
