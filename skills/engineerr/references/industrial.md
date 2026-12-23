# Industrial design field guide

## From a brief to a constraint system

Describe the action in one sentence. “A technician can rotate the knob with a gloved hand and see its position from above” implies a swept finger volume, an index, a reference scale and a mounting plane. A generic request for a knob does not imply any particular encoder, spline or retention method.

Build a compact ledger before modeling. Replace the example values for a different part.

| Feature | Value | Basis | Check |
| --- | --- | --- | --- |
| Housing | 88 × 80 × 12 mm | Example envelope | Measure body excluding axle |
| Shaft | Ø12 × 15 mm | Nominal | Axis on XY origin, starts at Z12 |
| Bore | Ø12.6 mm | Trial | Check radial and axial space |
| Fastener pattern | 72 × 64 mm | Derived from ±36 and ±32 | Inspect corner material |
| Index | 15.6 × 3.6 mm overall | Trial | Fits 16 × 4 slot with rounded ends |

Do not quote XYZ extents as the size of a tilted slot. Measure along its local axis. Do not dimension an assembly by the bounding box of an exploded render.

## Reference hierarchy

1. Choose a primary plane that contacts the host or supports the part. Assign a useful origin such as the locating bore axis or inside corner.
2. Use a secondary edge or centerline to set rotation. Choose a third feature to remove the remaining ambiguity. Define positive directions and handedness.
3. Build a skeleton of axes, hole centers, rail paths, travel limits and keep-out envelopes. Relate feature locations to it. Do not build an alignment chain through decorative fillets.
4. Add stock with named limits. Cut in functional order. Keep structural features separate from edge finishing.
5. Regenerate at the nominal size and two sizes near the ends of the intended range when feasible. State which sizes were actually checked.

## Surface language

Choose a family of transitions. A flat hard-use control can use a broad top edge, small lower edge breaks and a tactile band. A hand-held housing benefits from a softer palm region and a clear parting line. A machined block should leave room for real cutters.

Inspect highlights at grazing angles. G0 continuity joins positions, G1 keeps tangent directions continuous and G2 also matches curvature at the join. Choose continuity by function. Deliberately crisp interruptions can signal a grip or access edge. Avoid claiming curvature continuity based on shading alone.

Look at silhouettes in front, side and three-quarter views. Check whether draft, chamfers and corner breaks erase thin features. Run a section through the narrowest web after every late shell or offset operation.

## Feature playbooks

### Enclosure and lid

- Start with a dummy component stack. Include the tallest underside feature, connector shoulders, cable bend space and the tool path required to undo the screws.
- Offset from the actual occupied volume. Define board-to-wall, boss-to-edge, cover-to-component and lid-to-shell gaps separately.
- Locate bosses from board holes. Avoid assuming the screw head fits inside the circular boss. Check both the insertion path and the driver.
- Section the rim at straight runs and corners. Ensure the lip does not bottom before the seating faces meet. Decide where a person can lift the lid.
- Place vents only after checking component obstructions and wall continuity. Treat airflow or thermal performance as unverified until analyzed.

### Rotating control

- Separate mounting, bearing surface, retention and grip. Pick a clearance model for the shaft. Add drive flats only when the mating shaft calls for them.
- Locate the pointer relative to a physical zero. Define direction of increasing values and angular travel. A decorative scale is not a calibrated instrument.
- Check the largest swept radius of the entire knob including pointer overhang and eccentricity. Check the axially lowest moving surface above the panel.
- Specify whether the cap is captive, adhesive-mounted, threaded or a loose trial. The bundled dial is a loose fit study with a separate pointer and collar.

### Bracket or jig

- Name the contact planes and load direction. Locate parts with stops and datum faces. Reserve a clamping path that does not pull the part off its references.
- Sweep a cylinder representing the tool and holder through each fastening axis. Include assembly access with neighboring parts installed.
- Add ribs to connect real support regions. Evaluate interference with washers and clamping faces. Do not claim a load rating from rib thickness.
- Keep a way to remove the workpiece. Include clearance for debris or burrs where they can alter registration.

### Slides, guides and detents

- Check first contact, full engagement, maximum travel and extraction. Sketch the swept cross section of both moving bodies.
- Avoid binding from redundant parallel locating features. Consider using one fixed datum and a secondary slot for alignment variation.
- Keep stops accessible and account for runout at the end of a track. Model any flexible detent in the insertion position as well as the relaxed position. Evaluate stress and life separately.

### Decorative object with a mechanical interface

Freeze the mounting plug or mating plane before sculpting. Keep a protected band around it. Compare the final mesh to a gauge at several section heights. If the outer shell is remeshed, re-cut calibrated interfaces from the master after the artistic pass.

## Drawing handoff

Include the unit, revision, quantity, relevant process and material assumptions, hole types, interface dimensions and unresolved tolerances. Use a section to show blind depths and a detail for hidden undercuts. Mark reference dimensions as such. Match the drawing to the delivered revision and remove any exploratory annotations.
