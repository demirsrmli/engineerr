# Sketch to CAD

Engineerr can turn a description, dimensioned sketch or image into an editable solid and exchange files. Work locally with the input and never upload confidential drawings to external services without permission.

1. Set the units, datum, scale and view orientation. Prefer dimensioned orthographic drawings. Extract the outer profile, feature centers, thicknesses and mating dimensions into a ledger, marking each value measured, specified, derived or provisional. A perspective photograph alone cannot establish hidden geometry or absolute dimensions.
2. Rebuild the geometry using named parameters, closed planar profiles and explicit feature operations. Begin with the largest profile; then add extrusions, revolutions, holes, recesses and edge treatments. For a flat polygonal plate with perpendicular circular through holes, the bundled `scripts/sketch.py` consumes a dimensioned JSON profile. For arcs, slots, curved surfaces and assemblies, write a custom CadQuery generator instead.
3. For an existing STEP/STP file, import with CadQuery and inspect solid validity, units, dimensions and part count. Keep the original; make a separate editable generator if feature history is needed. STEP carries solid geometry, not the original parametric feature tree. Do not assert that an STL has been reconstructed as exact analytic CAD.
4. Rebuild with an alternate parameter set to expose fragile constraints. Check envelope, thickness and visible feature placements against the ledger. Use the existing exporter to reopen STEP and 3MF. For print handoff deliver STEP, STL/3MF and the editable source as requested.
5. When a source is ambiguous, identify the missing dimension and show an explicitly provisional variant; never silently guess a critical mating dimension.

## Structured flat sketch example

Save `plate.json`:

```json
{
  "unit": "mm",
  "name": "Plate",
  "color": "#395260",
  "outline": [[0,0],[60,0],[60,30],[0,30]],
  "thickness": 5,
  "holes": [{"center":[10,15],"diameter":5},{"center":[50,15],"diameter":5}]
}
```

```sh
python scripts/sketch.py plate.json build/plate --formats step stl 3mf
```

The profile is in XY, the extrusion starts at Z=0, and the circular holes go through the entire thickness. Outline points must be ordered along the boundary (no repeated closing point or intersecting edges). Holes must be strictly inside the outline and disjoint. The JSON is the editable dimensional source; the script is not a raster image recognition engine. The agent must interpret the image into dimensions before invoking it.
