"""Run from the repository root with python -m unittest discover -s tests."""
from pathlib import Path
import json
import struct
import sys
import tempfile
import unittest
from xml.etree import ElementTree as ET
import zipfile

import cadquery as cq
import numpy as np

SCRIPTS = Path(__file__).resolve().parents[1]/'skills'/'engineerr'/'scripts'
sys.path.insert(0, str(SCRIPTS))
from engineerr import Part, export, inspect_3mf
from models import dial, helix, swatch, PALETTE
from fit import coupon
from pack import read_stl, pack


class ModelTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def test_dial_and_repack(self):
        parts = dial()
        dest = self.root/'dial'
        report = export(parts, dest, 'dial', ['step','3mf','glb','obj','stl'])
        self.assertTrue(report['cad_pair_intersections_checked'])
        self.assertEqual(len(report['colors']),4)
        body = cq.importers.importStep(str(dest/'dial.step')).val()
        box = body.BoundingBox()
        np.testing.assert_allclose([box.xlen,box.ylen,box.zlen],[88,80,33.35],atol=.001)
        self.assertEqual(len(body.Solids()), 4)
        self.assertEqual(len(inspect_3mf(dest/'dial.3mf')),4)
        self.check_build(dest/'dial.3mf',4)
        self.check_graphics(dest,parts,'dial')
        spec = dict(name='control',unit='mm',parts=[])
        for part in parts:
            source = dest/(part.name+'.stl')
            copy = Part(part.name,part.color,*read_stl(source))
            np.testing.assert_allclose(copy.vertices,part.vertices,atol=.00001)
            spec['parts'].append(dict(file=source.name,name=part.name,color=part.color))
        path = dest/'manifest.json'
        path.write_text(json.dumps(spec))
        pack(path,self.root/'repacked')
        self.assertEqual(inspect_3mf(dest/'dial.3mf'), inspect_3mf(self.root/'repacked/control.3mf'))

    def check_build(self,path,count):
        with zipfile.ZipFile(path) as archive:
            self.assertIsNone(archive.testzip())
            root = ET.fromstring(archive.read('3D/3dmodel.model'))
        self.assertEqual(root.attrib['unit'],'millimeter')
        items = root.findall('./{*}build/{*}item')
        self.assertEqual(len(items),1)
        bodies = {o.get('id'):o for o in root.findall('./{*}resources/{*}object')}
        assembly = bodies[items[0].get('objectid')]
        refs = assembly.findall('./{*}components/{*}component')
        self.assertEqual(len(refs), count)
        self.assertEqual({c.get('objectid') for c in refs},set(bodies)-{assembly.get('id')})
        for ref in refs+items:
            if ref.get('transform'):
                np.testing.assert_allclose(list(map(float,ref.get('transform').split())),
                                           [1,0,0,0,1,0,0,0,1,0,0,0])

    def check_graphics(self, dest, parts, name):
        glb = (dest/(name+'.glb')).read_bytes()
        magic,version,length,n,kind = struct.unpack_from('<4sIII4s',glb)
        self.assertEqual((magic,version,length,kind),(b'glTF',2,len(glb),b'JSON'))
        doc = json.loads(glb[20:20+n])
        self.assertEqual(len(doc['nodes']),len(parts))
        binary = glb[28+n:]
        self.assertEqual(len(binary),doc['buffers'][0]['byteLength'])
        for mesh,p in zip(doc['meshes'],parts):
            self.assertEqual(mesh['name'],p.name)
            view = doc['bufferViews'][mesh['primitives'][0]['attributes']['POSITION']]
            vs = np.frombuffer(binary, '<f4',count=len(p.vertices)*3,offset=view['byteOffset']).reshape(-1,3)
            np.testing.assert_allclose(vs[:,[0,2,1]]*[1000,-1000,1000],p.vertices,atol=.00001)
        lines = (dest/(name+'.obj')).read_text().splitlines()
        mtl = (dest/(name+'.mtl')).read_text()
        self.assertIn('mtllib '+name+'.mtl',lines)
        self.assertEqual([x[2:] for x in lines if x.startswith('o ')],[p.name for p in parts])
        self.assertEqual(mtl.count('newmtl '),len(parts))
        faces = [list(map(int,x[2:].split())) for x in lines if x.startswith('f ')]
        self.assertEqual(len(faces),sum(len(p.triangles) for p in parts))
        self.assertEqual(np.min(faces),1)
        self.assertEqual(np.max(faces),sum(len(p.vertices) for p in parts))

    def test_palette_sizes_and_reuse(self):
        for k,colors in enumerate((PALETTE[:4],PALETTE,PALETTE+['#123456','#123456'])):
            folder = self.root/str(k)
            parts = swatch(colors)
            report = export(parts,folder,'swatch',['3mf'])
            self.assertEqual(len(report['colors']),len(set(colors)))
            self.check_build(folder/'swatch.3mf',len(colors))
            self.assertEqual({p[0] for p in inspect_3mf(folder/'swatch.3mf').values()},set(colors))

    def test_mesh_variants(self):
        for k,parts in enumerate([helix(),helix(height=50,twist=-15,lobes=7)]):
            folder = self.root/str(k)
            export(parts,folder,'helix')
            self.check_graphics(folder,parts,'helix')
            self.assertAlmostEqual(parts[0].check()['max_mm'][2],[94,50][k])
            with self.assertRaises(ValueError):
                export(parts,self.root/'faceted','bad',['step'])

    def test_fits(self):
        parts = coupon(gaps=(.2,.4,.6,.8,1))
        report = export(parts,self.root/'fit','fit',['step','3mf'])
        self.assertEqual(len(report['parts']),2)
        self.assertEqual(len(parts[0].solid.Faces()),len(coupon(gaps=(.2,.4))[0].solid.Faces())+3)
        with self.assertRaises(ValueError):
            dial(bore=12,axle=12)
        self.assertEqual(len(dial(13.0,12.2,24)),4)

    def test_interference_and_bad_geometry(self):
        a = Part.cad('Block','#C0FFEE',cq.Workplane().box(2,2,2))
        b = Part.cad('Other','#CCDDEE',cq.Workplane().box(2,2,2).translate((1,0,0)))
        with self.assertRaisesRegex(ValueError,'Interference'):
            export([a,b],self.root/'collision','bad')
        self.assertFalse((self.root/'collision').exists())
        for triangles in (a.triangles[:-1],a.triangles[:,::-1],
                          np.vstack([a.triangles,a.triangles[0]]),[[1,1,1]],[[0,1,100]]):
            with self.assertRaises(ValueError):
                Part('Mesh',a.color,a.vertices,triangles)
        with self.assertRaises(FileExistsError):
            export([a],self.root,'existing')
        with self.assertRaises(ValueError):
            Part('../bad',a.color,a.vertices,a.triangles)

    def test_ascii_and_step_inputs(self):
        part = Part.cad('Test','#13579B',cq.Workplane().box(4,8,3))
        dest = self.root/'single'
        export([part],dest,'test',['step'])
        part.solid.exportStl(str(dest/'ascii.stl'),ascii=True)
        copy = Part('Copy',part.color,*read_stl(dest/'ascii.stl'))
        self.assertAlmostEqual(copy.check()['mesh_mm3'],96)
        manifest = dest/'parts.json'
        row = dict(name='Block',color='#1144FF',file='test.step')
        manifest.write_text(json.dumps(dict(name='One',unit='mm',parts=[row])))
        pack(manifest,self.root/'one')
        self.assertEqual(inspect_3mf(self.root/'one/One.3mf')['Block'][0],'#1144FF')
        row['file']='../outside.step'
        manifest.write_text(json.dumps(dict(name='Bad',unit='mm',parts=[row])))
        with self.assertRaises(ValueError):
            pack(manifest,self.root/'bad')
