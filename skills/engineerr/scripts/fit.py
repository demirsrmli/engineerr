"""Generate a labeled-by-position bore ladder and a separate matching test pin."""
import argparse
from pathlib import Path

import cadquery as cq

from engineerr import Part, export


def coupon(diameter=12, gaps=(0.1,0.2,0.3,0.4,0.5), depth=6):
    """Gaps are DIAMETRAL in mm. A notch marks the first (leftmost) bore."""
    gaps = tuple(gaps)
    if not (2 <= diameter <= 50 and 2 <= depth <= 30 and len(gaps) >= 2
            and all(-1 <= g <= 3 for g in gaps) and len(set(gaps)) == len(gaps)):
        raise ValueError('Use a 2..50 mm pin, 2..30 mm depth and distinct gaps in [-1,3]')
    pitch = diameter+max(gaps)+6
    length = pitch*len(gaps)+6
    plate = cq.Workplane().rect(length,pitch+4).extrude(depth).edges('|Z').fillet(2)
    plate = plate.cut(cq.Workplane().center(-length/2,0).circle(2).extrude(depth))
    for i, gap in enumerate(gaps):
        x = pitch*(i-(len(gaps)-1)/2)
        plate = plate.cut(cq.Workplane().center(x,0).circle((diameter+gap)/2).extrude(depth))
    pin = (cq.Workplane().center(0,-pitch-6).circle(diameter/2).extrude(depth+10)
           .edges('>Z').chamfer(.4))
    return [Part.cad('Ladder','#357387',plate), Part.cad('Pin','#ED632B',pin)]


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('folder',type=Path)
    cli.add_argument('--diameter',type=float,default=12)
    cli.add_argument('--depth',type=float,default=6)
    cli.add_argument('--gaps',nargs='+',type=float,default=[.1,.2,.3,.4,.5])
    args = cli.parse_args()
    parts = coupon(args.diameter,args.gaps,args.depth)
    export(parts,args.folder,'fit',['stl','step','3mf'])
    table = 'from_notch,pin_mm,bore_mm,diametral_gap_mm,radial_gap_mm\n'
    for i,g in enumerate(args.gaps,1):
        table += f'{i},{args.diameter:g},{args.diameter+g:g},{g:g},{g/2:g}\n'
    (args.folder/'bores.csv').write_text(table,encoding='utf-8')
