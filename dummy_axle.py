"""
Dummy axle: a printed spacer between the dropouts, on an M10 threaded rod with a nut and
washer outside each dropout. Fit it before closing the dies. Without it the dropouts
pulled in from 142 to 102 mm on the first bend.

It is LEN_OVER longer than the measured spacing, so it holds the dropouts slightly wide
while bending; springback brings them back.

Run:  python dummy_axle.py   -> out/dummy_axle.stl (print lying on a flat, no supports)
"""
import math
from pathlib import Path
from build123d import *
import scene

LEN_OVER = 2.0           # longer than the dropout spacing
LEN = scene.OLD + LEN_OVER
AF = 22.0                # hex across flats
BORE = 10.6              # M10 rod
CHAMFER = 1.0
OUT = Path(__file__).parent / "out"


def dummy_axle():
    hexagon = Rot(0, 0, 30) * RegularPolygon(AF / math.sqrt(3), 6, major_radius=True)   # flats at +-x
    a = extrude(hexagon, LEN)
    a = chamfer(a.edges().filter_by(Axis.Z, reverse=True), CHAMFER)
    a -= Cylinder(BORE / 2, 3 * LEN)
    # label on a flat: spacing it holds
    flat = Plane(origin=(AF / 2, 0, LEN / 2), x_dir=(0, 0, 1), z_dir=(1, 0, 0))
    a -= extrude(flat * Text(f"{scene.OLD:g} + {LEN_OVER:g}", 7.0, align=(Align.CENTER, Align.CENTER)), amount=-0.6)
    return a


if __name__ == "__main__":
    a = dummy_axle()
    print(f"dummy axle {LEN:g} mm, hex {AF:g} AF, bore {BORE}, valid {a.is_valid}, {a.volume / 1000:.1f} cm3")
    # lying on the flat opposite the label (label flat +x -> up)
    p = Rot(0, -90, 0) * a
    bb = p.bounding_box()
    p = Pos(-bb.center().X, -bb.center().Y, -bb.min.Z) * p
    export_stl(p, str(OUT / "dummy_axle.stl"), tolerance=0.02, angular_tolerance=0.1)
    print("written", OUT / "dummy_axle.stl", f"{bb.size.X:.0f} x {bb.size.Y:.0f} x {bb.size.Z:.0f}")
