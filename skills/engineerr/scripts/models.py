"""Editable examples. Each builder returns a list of Engineerr parts in millimeters."""
from math import pi, cos, sin, radians
import argparse
from pathlib import Path

from engineerr import Part, export


def dial(bore=12.6, axle=12.0, flutes=36):
    """A four-piece tabletop fit study. No fastener or retention mechanism."""
    import cadquery as cq
    if not (8 <= axle < bore <= 16 and 16 <= flutes <= 48):
        raise ValueError("Use 8 <= axle < bore <= 16 mm and 16..48 flutes")
    def plane(z):
        return cq.Workplane("XY", origin=(0,0,z))

    base = (plane(0).rect(88,80).extrude(12).edges('|Z').fillet(8)
            .edges('>Z').chamfer(1.2).edges('<Z').chamfer(.6))
    mounts = [(x,y) for x in (-36,36) for y in (-32,32)]
    base = base.faces('>Z').workplane().pushPoints(mounts).cboreHole(4.5, 8, 3.2)
    marks = []
    for i in range(-15,16):
        major = i % 5 == 0
        tick = (plane(11.2).center(0,32).rect(1.4 if major else .8, 6 if major else 3)
                .extrude(1.1).rotate((0,0,0),(0,0,1),i*9))
        marks.append(tick.val())
    base = base.cut(cq.Compound.makeCompound(marks))
    shaft = plane(12).circle(axle/2).extrude(15).edges('>Z').chamfer(.8)
    base = base.union(shaft)
    collar = plane(12).circle(27).circle(13.8).extrude(3).edges('>Z').chamfer(.45)
    grip = plane(15).circle(26).extrude(18).edges('>Z').chamfer(1.5)
    cuts = [(26.2*cos(i*2*pi/flutes),26.2*sin(i*2*pi/flutes)) for i in range(flutes)]
    grip = grip.cut(plane(14).pushPoints(cuts).circle(1.35).extrude(21))
    grip = grip.union(plane(12.3).circle(13.5).extrude(2.7))
    grip = grip.cut(plane(12).circle(bore/2).extrude(16))
    def bar(z, length, width, height):
        return (plane(z).center(0,15).slot2D(length,width,90).extrude(height)
                .rotate((0,0,0),(0,0,1),27))
    grip = grip.cut(bar(31,16,4,3))
    pointer = bar(31,15.6,3.6,2.35).edges('>Z').chamfer(.32)
    return [Part.cad('Housing','#303842',base), Part.cad('Collar','#94A5AC',collar),
            Part.cad('Grip','#EFE8D4',grip), Part.cad('Index','#FF4C14',pointer)]


PALETTE = ['#242D37','#ACB9C2','#F1E6CD','#FF5025','#FFC743','#40C299','#246CB6','#7F5BAE']


def swatch(colors=PALETTE):
    """One colored base and N-1 individually named raised chips, touching at z=2."""
    import cadquery as cq
    if len(colors) < 2:
        raise ValueError("Supply at least a base and one chip")
    n = len(colors)-1
    base = cq.Workplane().rect(12*n+8,32).extrude(2).edges('|Z').fillet(3)
    parts = [Part.cad('Tray',colors[0],base)]
    for i, color in enumerate(colors[1:]):
        x = (i - (n-1)/2)*12
        chip = (cq.Workplane("XY", origin=(x,0,2)).rect(10,24).extrude(2.4)
                .edges('|Z').fillet(2).edges('>Z').chamfer(.5))
        parts.append(Part.cad(f'Chip_{i+1:02}',color,chip))
    return parts


def helix(height=94., twist=42., lobes=12, color='#DC572E'):
    """Open pen cup. One connected shell, inner wall, floor and top lip."""
    if not (40 <= height <= 180 and abs(twist) <= 75 and 4 <= lobes <= 20):
        raise ValueError("Keep height 40..180, twist ±75 degrees and lobes 4..20")
    points, faces = [], []
    count, levels = lobes*10, 24
    def ring(z, inset):
        row = []
        for i in range(count):
            theta = 2*pi*i/count
            radius = 33+3*sin(pi*z/height)+1.85*cos(lobes*theta)-inset
            a = theta+radians(twist)*z/height
            row.append(len(points))
            points.append((radius*cos(a),radius*sin(a),z))
        return row

    rows = [ring(height*i/levels,0) for i in range(levels+1)]
    rows += [ring(3+(height-3)*i/levels,3.2) for i in range(levels,-1,-1)]
    for low, high in zip(rows,rows[1:]):
        for j in range(count):
            i = j-1
            faces.extend([(low[i],low[j],high[j]),(low[i],high[j],high[i])])
    for side, z in ((0,0),(-1,3)):
        center = len(points)
        points.append((0,0,z))
        for j in range(count):
            a,b = rows[side][j-1],rows[side][j]
            faces.append((center,b,a) if side == 0 else (center,a,b))
    return [Part('Helix',color,points,faces)]


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('model', choices=['dial','swatch','helix'])
    cli.add_argument('output', type=Path, help='New folder for this build')
    cli.add_argument('--colors', nargs='+', help='Quoted #RRGGBB colors, tray first (swatch only)')
    cli.add_argument('--formats', nargs='+', choices=['step','stl','3mf','obj','glb'])
    args = cli.parse_args()
    if args.colors and args.model != 'swatch':
        cli.error('--colors applies only to swatch')
    builders = {'dial':dial,'swatch':lambda: swatch(args.colors or PALETTE),'helix':helix}
    defaults = ['stl','3mf','obj','glb'] + ([] if args.model == 'helix' else ['step'])
    result = export(builders[args.model](), args.output, args.model, args.formats or defaults)
    print(f"{args.model}: {len(result['parts'])} parts, {len(result['colors'])} colors in {args.output}")
