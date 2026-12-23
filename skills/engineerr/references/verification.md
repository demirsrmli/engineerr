# Verification and release

## Define acceptance before export

Write down the critical dimensions and the maximum acceptable error for each. Separate CAD accuracy, tessellation error, process variation and assembly clearance. An agreed fit cannot be validated by comparing only the overall bounding box.

| Check | Evidence | Common missed defect |
| --- | --- | --- |
| Source integrity | Valid solid or intended mesh topology | Hidden bodies, mirrored normals |
| Functional geometry | Measured section and datum offsets | Correct outside size, wrong hole pitch |
| Motion | Swept envelope and extreme positions | Interference midway through travel |
| Print feasibility | Layer preview, orientation, test piece | Missing line or trapped support |
| Color | Readback by named part and tool legend | Right preview, wrong actual filament |
| Transfer | Reopened file, material links, revision | OBJ separated from MTL |

## Understand the bundled checks

The exporter validates finite coordinates, indices, repeated faces, collapsed triangles, directed edge pairs, local vertex fans, connectivity and positive signed volume per part. It rejects duplicate part names and existing output folders. It does not prove absence of self-intersections, minimum wall thickness, durability or printability.

For all-CAD input it checks validity when creating each part and computes pairwise intersection volumes at the supplied pose. The numerical rejection threshold is 0.00001 cubic millimeters. This is a diagnostic, not a design tolerance. It does not test travel or inserted fasteners. For mixed or mesh-only data, use a separate spatial intersection tool. The report identifies whether the CAD pair check ran.

STEP is a compound of analytic bodies without feature history, constraints or a guaranteed color hierarchy. The helper reopens it and compares the number, validity and sorted volumes of the solids. Check placement independently because a translation preserves volume. For critical interfaces, compare key dimensions in a second CAD application.

The 3MF helper uses strict lib3mf readback. It checks orientation, validity and each mesh's name, RGB property and triangle count. Independently inspect the build item, transforms, component order and target slicer behavior. Never infer machine compatibility from archive validity.

STL uses binary triangles in assembly coordinates. Re-read a known length and check which face reaches the bed. OBJ uses a relative MTL and one object per part. GLB packs mesh data in meters with Y up. Reopen the exported files before claiming a successful exchange. Confirm the part count, orientation, extents and expected materials.

## Repair without hiding damage

Keep the source unchanged. Work on a copy and describe every operation. Remove exact duplicate faces before welding. Set weld distance well below any designed clearance. Recompute orientation per connected component. For a gap, establish whether it is an intended opening or an unexpected boundary. Reconstruct missing geometry locally. Compare dimensions and signed volume before and after. Reject a repair that alters important contact faces without approval.

When a round trip disagrees, isolate the failure. Compare the native model, tessellation, writer and receiving importer. A coarse circle can reduce a bore even when the CAD diameter is exact. For a regular n-sided approximation of a radius R, the midpoint radial deficit is R × (1 − cos(π/n)). Inspect the actual tessellation, which may have uneven segments.

## Provenance and permissions

Create original geometry from the user's dimensions and functional needs. Record each imported mesh, reference, font, texture or logo, its origin, license or permission, modifications and required attribution. Keep a plain-text provenance note with shared work. Use generic markings when third-party branding is unnecessary.

Before redistribution, distinguish the project's software license from rights in input assets, product designs, names and manufacturing processes. Avoid promising that a design is free of patent, design, trademark or copyright claims. When commercial release depends on an unresolved right, flag the specific asset or feature and suggest appropriate clearance. Do not silently redistribute a third party's files with generated examples.

Remove unintended personal metadata, local file paths and hidden reference geometry. Inspect archive contents before publishing. Include source and required notices where applicable. Do not package a user's existing confidential models into public samples.

## Handoff pattern

Give the files first, followed by a short useful record. Example fields follow.

- Revision, units, overall size and origin.
- Part names, quantities, material suggestions and color mapping.
- Parameters taken from the user and assumptions still awaiting measurement.
- Checks performed, actual results and any failures.
- Orientation and assembly sequence, including where to verify clearance.
- Remaining work, such as a slicer inspection or an unprinted test coupon.

Never describe an unprinted model as physically tested. Do not claim a renderer has measured geometry. A successful file import establishes only what was actually checked.
