# Tool recipes

## Environment

Use Python 3.12 for the tested configuration. Locate the skill directory containing SKILL.md. Use absolute script paths when working elsewhere. The following commands assume the skill directory as the starting point and a separate writable project for output. Use the user's chosen virtual environment.

```sh
python -m pip install -r scripts/requirements.txt
python scripts/models.py dial ../build/dial
python scripts/models.py swatch ../build/eight --formats 3mf glb
python scripts/models.py helix ../build/cup --formats stl obj glb
python scripts/fit.py ../build/gauge --diameter 12 --gaps 0.2 0.4 0.6 0.8 1.0
```

Every output folder must be new. Keep generated files out of the installed skill. For a project-scoped copy, copy the scripts to a new working directory if necessary. Never edit the installed examples for a one-off task.

CadQuery provides CAD operations and STEP exchange. NumPy supports indexed meshes. The lib3mf Python binding writes and reads 3MF. The remaining writers use the Python standard library and NumPy. Check which dependencies are installed before selecting output formats. Blender is optional for rendering and native artistic workflows.

## Build a custom component

Put a working copy of engineerr.py beside the new generator or add the skill's scripts directory to the Python search path. This example uses a plate with rounded outside corners and four through holes. The hole diameter is a trial parameter.

```python
import cadquery as cq
from engineerr import Part, export

length, width, height = 80, 44, 6
edge, hole = 8, 4.5
assert 0 < hole < 2*edge < min(length,width)
points = [(sx*(length/2-edge), sy*(width/2-edge))
          for sx in (-1,1) for sy in (-1,1)]
plate = (cq.Workplane("XY").rect(length,width).extrude(height)
         .edges("|Z").fillet(4)
         .faces(">Z").workplane().pushPoints(points).hole(hole))
parts = [Part.cad("Plate", "#395260", plate)]
export(parts, "plate-r1", "plate", ["step","stl","3mf","obj","glb"])
```

For a mesh, construct `Part("Shell", "#C95734", points, triangles)` with XYZ rows in mm and consistently wound zero-based triangle indices. Use one connected closed shell per part. The mesh path cannot generate analytic STEP. For a CAD assembly, call Part.cad once per solid in its final position and pass the complete list to export.

## Pack existing models

Save this manifest beside the user's registered STL or single-solid STEP files. Keep all files under the manifest directory. Confirm the scale first. STEP is read through CadQuery's unit handling. Raw STL coordinates must already represent millimeters.

```json
{
  "name": "control",
  "unit": "mm",
  "parts": [
    {"name":"Housing","file":"Housing.stl","color":"#303842"},
    {"name":"Collar","file":"Collar.stl","color":"#94A5AC"},
    {"name":"Grip","file":"Grip.stl","color":"#EFE8D4"},
    {"name":"Index","file":"Index.stl","color":"#FF4C14"}
  ]
}
```

```sh
python scripts/pack.py ../project/parts.json ../project/colored --formats 3mf glb obj
```

Input names are distinct ASCII slugs starting with a letter. Use one color per part and repeat a hex value to reuse a color. No centering or automatic scaling takes place. The ASCII STL reader expects ordinary one-solid facet blocks. For more complex input use a dedicated importer and inspect each shell.

## Custom palette

```sh
python scripts/models.py swatch ../build/four --colors "#13212D" "#DEE9F2" "#FA602C" "#29A59A" --formats 3mf stl
```

The first color is the backing. Remaining colors become raised chips in order. The tray width is 12 × chip count + 8 mm. Large palettes can exceed the printable area. Split batches or redesign the layout before slicing.

## Debug the first broken operation

- **CAD construction fails.** Show the last successful feature. Check the sketch for tiny edges or a self-crossing loop. Reduce a finishing radius only after identifying the available edge length. Preserve measured mating dimensions.
- **Unexpected solid count.** Inspect the result of each cut and union. Coincident edges or point contacts can leave separate solids. Split deliberate components explicitly.
- **Topology error.** Inspect duplicate triangles, inconsistent winding, disconnected shells, open boundaries and collapsed vertices. The exporter rounds to six decimals in mm, casts to float32 and welds identical coordinates. Large coordinates can reduce precision. Rebase the entire assembly consistently when needed.
- **Interference.** Inspect the common volume of the two named solids. Resolve intended contact at the correct datum. A mesh-only input needs a separate intersection analysis.
- **STEP discrepancy.** Reimport, compare solid counts and integrated volumes, inspect the local section and measure critical faces. Retain the native source for feature edits.
- **Wrong scale.** Compare a known length on both sides of conversion. Test a 25.4 or 1000 ratio only as a diagnostic. Never silently rescale the user's part.
- **3MF appears monochrome.** Read the color group and part map before changing the file. Use the registered STL fallback if the target ignores color properties.
- **GLB lacks smooth shading.** The lightweight writer omits normals and UVs. Use a native scene exporter for custom normals, realistic materials and textures.
