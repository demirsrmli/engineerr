# Mesh and scene design

## Choose the representation

Use a CAD solid for controlled interfaces, an indexed mesh for direct topology or procedural surfaces, and a native DCC scene for subdivision, rigs, UVs and texture authoring. The bundled mesh exporter targets closed triangular surfaces with flat-color parts. Use a scene exporter for animations, image textures, tangents, skinning, transparent materials or authored normals.

## Plan the model

- Choose hero, secondary and detail scales. Block the silhouette from front, side and top before bevels or fine texture. Compare the object's negative spaces as well as its outer contour.
- Define scene units at creation. Locate the origin where the user will rotate, place or assemble the asset. For a mechanism, preserve each pivot in the source scene.
- Build the large masses first. Apply symmetry before asymmetrical wear. Preserve a clean copy before remeshing, triangulation or decimation.
- For surfaces seen close up, inspect reflected bands and grazing highlights. A bevel that looks good in a render still needs real thickness for printing.
- For game assets, set a target based on the actual camera distance and platform. Spend geometry on the silhouette and articulation. Test lower-detail versions at their transition distances.

## Procedural sections

When sweeping a profile along a path, carry a stable local frame. Watch for frame flips around inflections. Keep the same point order along consecutive rings. Connect the final vertex to the first by wrapping the index. Avoid duplicating the terminal seam vertex unless a UV seam requires it in a display mesh.

For a twisted cup, generate the outer rings from bottom to rim. Reverse the inner sequence so its surface normals face the cavity. Connect the rim, then close the outside bottom and inside floor separately. The opening stays usable while the solid has a closed boundary. Check the narrowest wall on sloped portions. A constant radial inset does not give constant normal thickness.

In the bundled Helix example the radial profile consists of a sinusoidal belly and twelve lobes. The outer wall rotates 42 degrees across 94 mm. The floor starts 3 mm above the bottom. A 3.2 mm radial inset defines the inner profile. Keep the floor below the lowest useful opening and inspect the seam after changing the number of lobes.

## From display to print

1. Duplicate the authored scene. Resolve instances and necessary modifiers. Apply transforms intentionally. Recheck scale with a measured feature.
2. Replace visual-only thickness with a real closed wall. Displacement needs enough geometry. Normal maps, opacity and bump do not add material.
3. Remove interior duplicates and accidental loose geometry. Unite overlapping regions meant to be one material. Preserve interfaces between separate materials.
4. Check boundary edges, vertex fans, winding, self-intersection and clearance. Use a spatial intersection test or a dedicated mesh inspector when available. A positive volume alone is insufficient.
5. Rebuild sharp mechanical regions after sculpting if needed. Avoid automatic hole filling across vents or a functional mouth.
6. Export a print variant in millimeters and keep the visual asset in its native convention. Compare bounding boxes after reimport.

## Color and presentation

Keep material names stable across representations. Treat hex values as sRGB. Convert base-color factors to linear RGB for glTF. Store textures with their correct color-space tags. Keep packed masks as data and check their channel order.

For GLB, use meters and a right-handed Y-up scene. For a conventional Z-up CAD point in mm, the helper writes (x, z, −y) / 1000. This rotation preserves winding. The helper bakes position into static geometry and does not transfer joint pivots. For a display scene with moving parts, use authored transforms and hierarchy.

For OBJ, keep the MTL file adjacent with its relative material-library reference. Supply scale and up-axis notes. Verify that a receiving application resolves names and materials. When exporting textured work include all referenced images and permission records.

## Product renders

Use the actual exported geometry. Start with a neutral matte ground, one broad key light and a smaller rim source. Set an orthographic camera for shape comparison. Use perspective only where it helps show depth. Prevent a bright environment from erasing edge detail. Keep an assembled view beside an exploded view and distinguish the display offsets.

For technical images, generate dimensions from the source or measured model. Avoid asking an illustrative renderer to invent hole patterns, text, colors or dimensions. Clearly mark any presentation-only edge highlights, lighting and nonphysical separation.
