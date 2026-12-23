"""Convert already aligned, one-solid STEP or one-shell STL files via a JSON manifest."""
import argparse
import json
from pathlib import Path
import struct

import numpy as np

from engineerr import Part, export


def read_stl(path):
    data = path.read_bytes()
    if len(data) >= 84 and 84 + 50*struct.unpack_from('<I', data, 80)[0] == len(data):
        dt = np.dtype([('n','<f4',3),('points','<f4',(3,3)),('attr','<u2')])
        points = np.frombuffer(data, dtype=dt, offset=84)['points'].reshape(-1,3)
    else:
        lines = [line.split() for line in data.decode('ascii').splitlines() if line.strip()]
        if not lines or lines[0][0].lower() != 'solid' or lines[-1][0].lower() != 'endsolid':
            raise ValueError(f"Invalid STL header or length: {path}")
        points = []
        state = ['facet','outer','vertex','vertex','vertex','endloop','endfacet']
        for i, line in enumerate(lines[1:-1]):
            if line[0].lower() != state[i%7]:
                raise ValueError(f"Malformed ASCII STL: {path}")
            if line[0].lower() == 'vertex':
                points.append([float(x) for x in line[1:]])
        if (len(lines)-2)%7:
            raise ValueError("Incomplete ASCII STL")
    return points, np.arange(len(points)).reshape(-1,3)


def pack(manifest, output, formats=('3mf',)):
    manifest = Path(manifest)
    spec = json.loads(manifest.read_text(encoding='utf-8-sig'))
    if set(spec) != {'name','unit','parts'} or spec['unit'] != 'mm':
        raise ValueError('Use exactly name, unit (mm) and parts')
    parts = []
    for row in spec['parts']:
        if set(row) != {'name','file','color'}:
            raise ValueError("Each row needs only name, file and color")
        path = (manifest.parent/row['file']).resolve()
        if not path.is_relative_to(manifest.resolve().parent):
            raise ValueError("Keep source files within the manifest directory")
        ext = path.suffix.lower()
        if ext == '.stl':
            p = Part(row['name'],row['color'],*read_stl(path))
        elif ext in {'.step','.stp'}:
            import cadquery as cq
            p = Part.cad(row['name'],row['color'],cq.importers.importStep(str(path)))
        else:
            raise ValueError(f'Expected STL or STEP: {path}')
        parts.append(p)
    return export(parts, output, spec['name'], formats)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('manifest', type=Path)
    cli.add_argument('output', type=Path)
    cli.add_argument('--formats',nargs='+',choices=['3mf','stl','obj','glb','step'], default=['3mf'])
    args = cli.parse_args()
    result = pack(args.manifest, args.output, args.formats)
    print(json.dumps(result, indent=2))
