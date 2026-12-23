# Fits and manufacturing

## Work from measured process behavior

Record the machine, process, stock or filament, nozzle and extrusion width if relevant, layer height, orientation, support settings, finishing steps and environmental conditions that matter. Distinguish the intended manufactured dimension from the modeled dimension and the slicer's compensation. Never apply the same correction in two places.

Use one coordinate system for all mating parts. Name each gap as radial, diametral, axial or per side. State the sign convention. For a round shaft in a bore, a positive gap means free space.

- Nominal diametral gap = bore diameter − shaft diameter.
- Nominal radial gap = diametral gap / 2 for concentric circles.
- Smallest diametral gap = minimum bore − maximum shaft.
- Largest diametral gap = maximum bore − minimum shaft.
- For a centered rectangular insert, calculate the total difference and per-side gap independently on each axis.

Worked example. A nominal 12.60 ± 0.10 mm bore and a 12.00 ± 0.08 mm shaft have a nominal 0.60 mm diametral gap. The limiting gaps are 0.42 and 0.78 mm. The nominal radial gap is 0.30 mm. This calculation assumes coaxial round parts. Position error, ovality, roughness, tilt and shrinkage consume additional room. The tolerance values in this illustration are hypothetical.

A bore measuring 12.32 mm from a 12.60 mm design has a signed error of −0.28 mm. An initial compensation trial to reach 12.60 mm would model 12.88 mm if that local error repeats and no slicer correction is active. Measure several specimens and check at the actual depth. Do not scale the entire part to correct one hole.

## Run a fit experiment

Use the bundled fit generator to test an actual shaft size. Preserve the production orientation, hole depth, wall neighborhood and seam location where possible.

1. Choose a pin diameter and a range of diametral gaps around the provisional target. Order them from the notch outward.
2. Keep the CSV beside the printed ladder. The notch identifies bore one. The pin has a lead-in chamfer at the top. Measure the straight section.
3. Measure the pin at two heights and in two orthogonal directions. Measure each bore near the entrance and at depth using suitable gauges.
4. Record insertion behavior, running friction, wobble and repeatability. For a real metal shaft, test the actual counterpart in addition to the printed pin.
5. Transfer the selected gap to the master parameter. Recheck wall thickness and fit after reorientation. An altered filament, printer, orientation or process can invalidate the result.

## Material extrusion

- Choose a bed plane that protects the most important contact surface. Keep functional holes and mating shoulders away from support scars when feasible. Check the first layers for edge expansion.
- Compare the thinnest wall to actual toolpaths. As a starting layout, three nominal 0.45 mm lines occupy 1.35 mm. Slicer line spacing and variable widths can change the result. Inspect the generated paths.
- Compare shallow relief depth to layer height. A 0.6 mm recess spans three 0.2 mm layers only when the boundaries align. Check the preview rather than trusting the arithmetic alone.
- Mark bridges, horizontal bores, downward-facing countersinks and isolated islands. Estimate bridge span along the intended strand direction. Prefer a split, arch or accessible support where an unsupported surface defines a fit.
- Review stress direction relative to layer interfaces. Use physical coupons and appropriate load tests for performance claims.
- Check for trapped support inside channels. Confirm that tools can reach the support and the debris can exit.
- For multipart colors, inspect purge structure footprint, tool changes and whether the material pair can bond. A shared layer height is no guarantee of adhesion.

## Resin and powder processes

Identify suction cups and enclosed resin or unsintered powder pockets in the intended orientation. Design accessible drain, cleaning and inspection paths with the chosen service. Keep supports off precision faces. Verify post-processing and dimensional changes with the selected material supplier. Do not invent drainage diameters, exposure parameters or cure schedules.

## Machining

Choose working datums and a setup sequence. For each pocket, compare tool radius with the smallest internal radius and flute reach with depth. Check holder clearance, workholding and a path for chips. If a square tab must enter a milled corner, consider accessible relief or a rounded mating tab.

Document counterbore diameter and depth separately from through diameter. Check remaining stock behind a blind feature. Indicate whether a thread is modeled or specified on the drawing. Obtain pitch, class and engagement requirements before claiming standard hardware compatibility.

## Sheet and molded products

For sheet work define gauge, inside bend radius, bend direction and tooling. Use the fabricator's bend table or confirmed K-factor. For a constant-radius bend, bend allowance equals bend angle in radians times (inside radius + K × thickness). Check relief and forming order in the folded part. Avoid delivering a nominal flat pattern as a validated shop blank without process data.

For molded parts select a pull direction and examine undercuts, draft, parting line, wall transitions and ejection access. Coordinate shrink allowance and gate placement with the toolmaker. Keep post-assembly contact geometry separate from tooling compensation.

## Acceptance record

Capture revision, nominal dimension, measured value, tool and resolution, temperature if relevant, first-layer orientation, pass/fail criterion and actual result. Flag any result based only on a render, simulated clearance or unverified machine profile.
