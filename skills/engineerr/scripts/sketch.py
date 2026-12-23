"""Build a prismatic CAD part from an explicit dimensioned polygon and circular holes."""
import argparse
import json
import math
from pathlib import Path

import cadquery as cq
from engineerr import Part, export


def number(value):
    if type(value) not in (int, float) or not math.isfinite(value):
        raise ValueError("Expected finite numeric dimensions")
    return float(value)


def point(value):
    if not isinstance(value, list) or len(value) != 2:
        raise ValueError("A point must contain two XY coordinates")
    return tuple(map(number, value))


def distance_to_segment(p, a, b):
    dx, dy = b[0]-a[0], b[1]-a[1]
    t = max(0, min(1, ((p[0]-a[0])*dx + (p[1]-a[1])*dy)/(dx*dx+dy*dy)))
    return math.hypot(p[0]-a[0]-t*dx, p[1]-a[1]-t*dy)


def inside(p, edges):
    x, y = p
    return sum((a[1] > y) != (b[1] > y) and
               x < a[0] + (y-a[1])*(b[0]-a[0])/(b[1]-a[1])
               for a, b in edges) % 2 == 1


def profile_part(spec):
    if spec.get("unit") != "mm":
        raise ValueError("Sketch unit must be mm")
    thickness = number(spec["thickness"])
    if thickness <= 0:
        raise ValueError("Thickness must be positive")
    outline = [point(p) for p in spec["outline"]]
    if len(outline) < 3 or len(set(outline)) != len(outline):
        raise ValueError("Provide at least three distinct outline vertices")
    edges = list(zip(outline, outline[1:] + outline[:1]))
    solid = cq.Workplane("XY").polyline(outline).close().extrude(thickness)
    bodies = solid.solids().vals()
    if len(bodies) != 1 or not bodies[0].isValid():
        raise ValueError("Outline must form one valid solid")
    # Validate every hole against the original solid and the previous holes.
    stock = bodies[0]
    keep = stock
    previous = []
    eps = 1e-6
    for hole in spec.get("holes", []):
        x, y = point(hole["center"])
        diameter = number(hole["diameter"])
        if diameter <= 0:
            raise ValueError("Hole diameter must be positive")
        radius = diameter / 2
        if any(math.hypot(x - px, y - py) <= radius + pr + eps
               for px, py, pr in previous):
            raise ValueError("Holes overlap or touch")
        # The center must be inside and every straight edge farther than the radius.
        if not inside((x, y), edges) or any(
            distance_to_segment((x, y), a, b) <= radius + eps for a, b in edges
        ):
            raise ValueError("Hole must be strictly inside the outline")
        cutter = cq.Workplane("XY").center(x, y).circle(radius).extrude(thickness).val()
        keep = keep.cut(cutter)
        previous.append((x, y, radius))
    if not keep.isValid() or len(keep.Solids()) != 1:
        raise ValueError("Sketch produced invalid or disconnected geometry")
    return Part.cad(spec["name"], spec.get("color", "#395260"), keep)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sketch", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--formats", nargs="+", default=["step", "stl", "3mf"],
                        choices=["step", "stl", "3mf", "obj", "glb"])
    args = parser.parse_args()
    spec = json.loads(args.sketch.read_text(encoding="utf-8"))
    part = profile_part(spec)
    export([part], args.output, spec["name"], args.formats)


if __name__ == "__main__":
    main()
