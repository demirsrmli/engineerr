"""Engineerr: export one closed shell per named, solid-color part. All inputs in mm."""
from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import dataclass
from itertools import combinations
import json
from pathlib import Path
import re
import struct
import tempfile

import numpy as np


@dataclass
class Part:
    name: str
    color: str
    vertices: object
    triangles: object
    solid: object = None

    def __post_init__(self):
        if not re.fullmatch(r'[A-Za-z][A-Za-z0-9_-]{0,62}', self.name):
            raise ValueError("Use a short ASCII part slug starting with a letter")
        if not re.fullmatch(r'#[0-9a-fA-F]{6}', self.color):
            raise ValueError("Expected #RRGGBB")
        self.color = self.color.upper()
        v = np.asarray(self.vertices, dtype=np.float64)
        f = np.asarray(self.triangles)
        if v.ndim != 2 or v.shape[1] != 3 or not len(v) or not np.isfinite(v).all():
            raise ValueError("Expected finite XYZ vertices")
        if f.ndim != 2 or f.shape[1] != 3 or not len(f) or f.dtype.kind not in 'iu':
            raise ValueError("Expected an integer array of triangles")
        if f.min() < 0 or f.max() >= len(v):
            raise ValueError("Triangle index out of bounds")
        # Check the actual precision delivered to STL, GLB and lib3mf.
        self.vertices, remap = np.unique(v.round(6).astype('<f4'), axis=0, return_inverse=True)
        self.triangles = remap.ravel()[f].astype('<u4')
        self.check()

    def check(self):
        v, f = self.vertices.astype(float), self.triangles
        if not np.isfinite(v).all() or len(np.unique(f)) != len(v):
            raise ValueError(f"{self.name}: nonfinite or unused vertex")
        a, b, c = v[f].transpose(1, 0, 2)
        cross = np.cross(b-a, c-a)
        if np.any(np.linalg.norm(cross, axis=1) < 1e-10):
            raise ValueError(f"{self.name}: collapsed triangle")
        edges = Counter()
        fans = defaultdict(dict)
        faces = set()
        for i, j, k in f.tolist():
            face = tuple(sorted((i, j, k)))
            if face in faces:
                raise ValueError(f"{self.name}: duplicate triangle")
            faces.add(face)
            for x, y, z in ((i,j,k), (j,k,i), (k,i,j)):
                edges[x,y] += 1
                fans[x][y] = z
        if any(n != 1 or edges[y,x] != 1 for (x,y), n in edges.items()):
            raise ValueError(f"{self.name}: open, non-manifold or inconsistently wound edge")
        for ring in fans.values():
            start = cur = next(iter(ring))
            seen = set()
            while cur not in seen:
                seen.add(cur)
                cur = ring[cur]
            if cur != start or len(seen) != len(ring):
                raise ValueError(f"{self.name}: non-manifold vertex")
        visited, pending = set(), [0]
        while pending:
            key = pending.pop()
            if key not in visited:
                visited.add(key)
                pending.extend(fans[key])
        if len(visited) != len(v):
            raise ValueError(f"{self.name}: split disconnected shells into parts")
        volume = np.einsum('ij,ij->', a-v[0], cross) / 6
        if volume <= 0:
            raise ValueError(f"{self.name}: nonpositive signed volume")
        return dict(name=self.name, color=self.color, triangles=len(f),
                    min_mm=v.min(0).tolist(), max_mm=v.max(0).tolist(),
                    mesh_mm3=round(float(volume), 5))

    @classmethod
    def cad(cls, name, color, work, tolerance=0.04, angle=0.16):
        """Tessellate a single CadQuery solid. Use its assembly coordinates."""
        import cadquery as cq
        solids = work.solids().vals() if isinstance(work, cq.Workplane) else work.Solids()
        if len(solids) != 1 or not solids[0].isValid() or solids[0].Volume() <= 0:
            raise ValueError(f"{name}: expected one valid positive CAD solid")
        solid = solids[0]
        pts, faces = solid.tessellate(tolerance, angle)
        return cls(name, color, [p.toTuple() for p in pts], faces, solid)


def write_3mf(path, parts):
    import lib3mf as mf
    w = mf.get_wrapper()
    model = w.CreateModel()
    colors = model.AddColorGroup()
    index = {}
    meshes = []
    for part in parts:
        if part.color not in index:
            rgb = bytes.fromhex(part.color[1:])
            index[part.color] = colors.AddColor(w.RGBAToColor(*rgb, 255))
        mesh = model.AddMeshObject()
        mesh.SetName(part.name)
        mesh.SetGeometry([mf.Position(tuple(p)) for p in part.vertices.tolist()],
                         [mf.Triangle(tuple(t)) for t in part.triangles.tolist()])
        mesh.SetObjectLevelProperty(colors.GetResourceID(), index[part.color])
        meshes.append(mesh)
    group = model.AddComponentsObject()
    group.SetName(path.stem)
    for mesh in meshes:
        group.AddComponent(mesh, w.GetIdentityTransform())
    model.AddBuildItem(group, w.GetIdentityTransform())
    model.QueryWriter("3mf").WriteToFile(str(path))
    if inspect_3mf(path) != {p.name: (p.color, len(p.triangles)) for p in parts}:
        raise ValueError("3MF color or triangle count changed during round trip")


def inspect_3mf(path):
    """Strict readback for Engineerr's one-color-per-mesh 3MF layout."""
    import lib3mf as mf
    w = mf.get_wrapper()
    model = w.CreateModel()
    reader = model.QueryReader("3mf")
    reader.SetStrictModeActive(True)
    reader.ReadFromFile(str(path))
    if reader.GetWarningCount():
        raise ValueError(reader.GetWarning(0))
    it, found = model.GetMeshObjects(), {}
    while it.MoveNext():
        obj = it.GetCurrentMeshObject()
        gid, pid, present = obj.GetObjectLevelProperty()
        if not (present and obj.IsManifoldAndOriented() and obj.IsValid()):
            raise ValueError(f"Check topology or color of {obj.GetName()}")
        col = model.GetColorGroupByID(gid).GetColor(pid)
        found[obj.GetName()] = (f"#{col.Red:02X}{col.Green:02X}{col.Blue:02X}", obj.GetTriangleCount())
    return found


def write_stl(path, part):
    tris = part.vertices[part.triangles].astype(float)
    normals = np.cross(tris[:,1]-tris[:,0], tris[:,2]-tris[:,0])
    normals /= np.linalg.norm(normals, axis=1)[:, None]
    with path.open('wb') as out:
        out.write(struct.pack('<80sI', b'Engineerr / mm', len(tris)))
        for normal, tri in zip(normals, tris):
            out.write(struct.pack('<12fH', *normal, *tri.ravel(), 0))


def write_obj(path, parts):
    offset = 1
    with path.open('w', encoding='ascii') as obj, path.with_suffix('.mtl').open('w', encoding='ascii') as mtl:
        obj.write(f'# mm, Z up\nmtllib {path.stem}.mtl\n')
        for p in parts:
            rgb = np.array(list(bytes.fromhex(p.color[1:]))) / 255.
            mtl.write(f"newmtl {p.name}\nKd %.7f %.7f %.7f\nillum 1\n\n" % tuple(rgb))
            obj.write(f'o {p.name}\nusemtl {p.name}\n')
            for v in p.vertices:
                obj.write("v %.9g %.9g %.9g\n" % tuple(v))
            for f in p.triangles + offset:
                obj.write("f %d %d %d\n" % tuple(f))
            offset += len(p.vertices)


def write_glb(path, parts):
    data = bytearray()
    doc = dict(asset=dict(version='2.0', generator='Engineerr'), scene=0,
               scenes=[dict(nodes=list(range(len(parts))))], nodes=[], meshes=[],
               materials=[], accessors=[], bufferViews=[])

    def add(array, vertices):
        idx = len(doc['accessors'])
        doc['bufferViews'].append(dict(buffer=0, byteOffset=len(data), byteLength=array.nbytes,
                                       target=34962 if vertices else 34963))
        data.extend(array.tobytes())
        acc = dict(bufferView=idx, componentType=5126 if vertices else 5125,
                   count=len(array), type='VEC3' if vertices else 'SCALAR')
        if vertices:
            acc.update(min=array.min(0).tolist(), max=array.max(0).tolist())
        doc['accessors'].append(acc)
        return idx

    for i, p in enumerate(parts):
        points = (p.vertices[:,[0,2,1]] * [0.001,0.001,-0.001]).astype('<f4')
        rgb = np.array(list(bytes.fromhex(p.color[1:]))) / 255.
        linear = np.where(rgb <= .04045, rgb/12.92, ((rgb+.055)/1.055)**2.4)
        material = dict(baseColorFactor=[*linear.tolist(), 1], metallicFactor=0, roughnessFactor=.47)
        doc['materials'].append(dict(name=p.name, pbrMetallicRoughness=material))
        primitive = dict(attributes=dict(POSITION=add(points, True)),
                         indices=add(p.triangles.ravel(), False), material=i)
        doc['meshes'].append(dict(name=p.name, primitives=[primitive]))
        doc['nodes'].append(dict(mesh=i, name=p.name))
    doc['buffers'] = [dict(byteLength=len(data))]
    meta = json.dumps(doc, separators=(',', ':'), allow_nan=False).encode()
    meta += b' ' * (-len(meta) % 4)
    with path.open('wb') as out:
        out.write(struct.pack('<4sIIII', b'glTF', 2, 28+len(meta)+len(data), len(meta), 0x4e4f534a))
        out.write(meta)
        out.write(struct.pack('<I4s', len(data), b'BIN\x00'))
        out.write(data)


def export(parts, folder, name, formats=('3mf', 'stl', 'obj', 'glb')):
    """Publish into a new folder after all requested outputs pass their checks."""
    parts, formats, dest = list(parts), set(formats), Path(folder)
    if not re.fullmatch(r'[a-zA-Z][a-zA-Z0-9_-]*', name):
        raise ValueError("Expected an ASCII model slug")
    if not parts or len({p.name.lower() for p in parts}) != len(parts):
        raise ValueError("Provide parts with unique names")
    if not formats or formats - {'step', '3mf', 'stl', 'obj', 'glb'}:
        raise ValueError("Unsupported or empty format list")
    if dest.exists():
        raise FileExistsError(f"Choose a fresh destination: {dest}")
    reports = [p.check() for p in parts]
    exact = all(p.solid is not None for p in parts)
    if not exact and 'step' in formats:
        raise ValueError("STEP requires CAD solids for every part")
    if exact:
        for p, row in zip(parts, reports):
            row['cad_mm3'] = round(p.solid.Volume(1e-8), 5)
        for p, q in combinations(parts, 2):
            if p.solid.intersect(q.solid).Volume() > 1e-5:
                raise ValueError(f"Interference: {p.name} / {q.name}")
    dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
        out = Path(tmp) / 'build'
        out.mkdir()
        if 'step' in formats:
            import cadquery as cq
            shape = cq.Compound.makeCompound([p.solid for p in parts])
            path = out / (name+'.step')
            cq.exporters.export(shape, str(path))
            back = cq.importers.importStep(str(path)).solids().vals()
            if (len(back) != len(parts) or not all(s.isValid() for s in back)
                    or not np.allclose(sorted(s.Volume(1e-8) for s in back),
                                       sorted(p.solid.Volume(1e-8) for p in parts), rtol=1e-6)):
                raise ValueError("STEP solid count, validity or volume changed")
        if '3mf' in formats:
            write_3mf(out / (name+'.3mf'), parts)
        if 'glb' in formats:
            write_glb(out / (name+'.glb'), parts)
        if 'obj' in formats:
            write_obj(out / (name+'.obj'), parts)
        if 'stl' in formats:
            for p in parts:
                write_stl(out / (p.name+'.stl'), p)
        report = dict(model=name, unit='mm', colors=list(dict.fromkeys(p.color for p in parts)),
                      formats=sorted(formats), cad_pair_intersections_checked=exact and len(parts)>1,
                      parts=reports)
        (out/'report.json').write_text(json.dumps(report, indent=2)+'\n', encoding='utf-8')
        out.rename(dest)
    return report
