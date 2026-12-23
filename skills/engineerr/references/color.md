# Multicolor 3MF and manufacturing handoff

## Choose the color strategy

| Design intent | Representation | Handoff |
| --- | --- | --- |
| Interchangeable colored parts | Separate solids | Individual STL files plus an aligned assembly |
| Raised lettering or colored inlay | Partitioned volumes | One grouped 3MF and a part-to-color table |
| Painted triangles or smooth gradients | Material-aware mesh pipeline | Preserve face properties using compatible tools |
| Photorealistic texture | Textured scene | GLB or OBJ with texture resources |
| Changes only at horizontal layers | Layer schedule | Confirm the slice and machine profile before planning swaps |

The helper creates a 3MF Materials and Properties color group. It assigns one color property to each mesh object and groups those objects in a component assembly. Each part has its own indexed triangles. Repeated colors share an entry. The exporter accepts a variable palette, with no four-color constant. Practical limits come from file size, memory, consumers and hardware. A color entry does not command a feeder, material or tool.

## Partition an object

1. Establish one watertight master and a common origin. Name the regions before assigning colors. For a four-color badge, consider a backing, a border, lettering and a separate accent.
2. Build color cutters with finite thickness. Intersect each cutter with the master, then subtract that region from the remaining material. Use one cut order to resolve overlaps explicitly.
3. Keep the interface between adjacent print-in-place materials coincident where contact is intended. Do not duplicate the entire master under every color. For separate assembled inserts, apply a deliberate clearance and specify retention.
4. Split disconnected pieces into separately named shells and reuse the same color on each as needed. Give every triangle a valid property path. Eliminate zero-thickness scraps.
5. Compare the sum of region volumes to the target. Account for gaps, missing stock and intentional raised features. Check pairwise intersections and inspect sections through thin lettering. Matching total volume can hide a gap and an overlap of equal size.
6. Tessellate adjoining curved faces consistently. CAD faces that share an analytic surface can develop small mesh overlaps if tessellated independently. Refine locally or reuse the same interface triangles and inspect the slice.

## Four-channel planning

Start with the requested palette. If a target machine provides four simultaneous feeds, map named regions to four loaded filaments. Assign a real spool to each entry only when the user supplies that information. Example mapping for the dial, subject to user choice:

| Region | Hex | Suggested role |
| --- | --- | --- |
| Housing | #303842 | Dark foundation |
| Collar | #94A5AC | Cool separator |
| Grip | #EFE8D4 | Light touch surface |
| Index | #FF4C14 | High-contrast orientation mark |

The dial is intended for separate printing and loose assembly. The swatch is a different case. It uses a common tray touching raised chips, so preserving shared positions matters when printing the colors together.

For more colors than feeders, consider separately printed inserts, multiple plates, substitution at non-overlapping heights or a user-approved palette reduction. Do not assume that a pause can replace multiple colors at the same height. In the eight-color swatch the seven raised chips occupy the same layers.

## Slicer verification

- Inspect the build tree before moving anything. Confirm the expected names, scale, grouping, orientation and relative positions. Keep the assembly intact for an inlay.
- If a slicer drops the 3MF colors, import all aligned STLs together as parts of one object when that option exists. If it centers files separately, stop and restore the assembly coordinates. Assign filaments by name using the report.
- If printing loose pieces separately, orient and place each on the bed. Assembly-space STLs may sit above Z0. Check underside geometry and supports.
- Slice with the intended nozzle, material and machine profile. Examine the bottom, first transition, narrowest feature, transition back to a single color and top skin. Compare the tool legend to the region table.
- Estimate purge and tool changes from the actual slice. Watch for unsupported islands, missing fine details, tower collisions and material contamination.
- Keep a vendor project separate from the portable 3MF. Never relabel a plain model archive as a machine-specific project or G-code.

## Standards

Consult the [3MF Core Specification](https://github.com/3MFConsortium/spec_core) and [Materials and Properties Extension](https://github.com/3MFConsortium/spec_materials) for package conventions. A base material's display color alone is insufficient evidence of print-color intent. The included implementation uses a color group through lib3mf and verifies the returned colors after import.
