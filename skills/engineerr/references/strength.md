# Preliminary strength and stiffness

A structural estimate is a design tool, not a safety certification. Keep the intended load path and the CAD revision traceable. Do not calculate or optimize weapon-specific parts.

## Start with evidence

- Identify the actual load application points, support conditions, orientation, load combinations and anticipated deformation/failure modes.
- Use material properties with units and a source applicable to the manufacturing method (including build direction, layer adhesion, temperature and moisture). Printed polymer properties cannot be inferred reliably from generic bulk plastic.
- Use realistic dimensions from actual geometry or a labeled simplification. Record concentrated loads, notches, fastener contact, creep, buckling, fatigue and other effects outside the model.

## Bundled analytical check

`scripts/strength.py` evaluates small-deflection, linear-elastic rectangular prismatic beams under a static point load: cantilever with tip load or simply supported with centered load. Width is perpendicular to the bending plane; height is the dimension along the bending direction. Use millimeters, newtons, MPa (N/mm²).

```sh
python scripts/strength.py cantilever --length 80 --width 20 --height 8 --force 10 --modulus 2000
```

The report includes second moment of area, maximum bending moment, nominal bending stress and maximum deflection. It has no default material strength or pass/fail threshold. It does not account for shear deformation, stress concentrations, anisotropy, creep, buckling or fracture. Flag a slenderness ratio below 10 or deflection above 5% of length; do not rely on the small-deflection result in those cases. Do not apply this tool to arbitrary CAD shapes.

## Numerical simulation when appropriate

If a suitable local FEM solver is installed, export the actual solid, create a mesh, specify material data, constraints and load cases. Document solver and version, element type, mesh sizes, convergence of displacement and stress away from singularities, reactions versus external forces, and an analytical sanity check where possible. For linear-static models, check the applicability of assumptions and do not use isolated singular stress peaks as a failure prediction. Treat layered prints separately from isotropic stock. Use actual solver outputs, not a fabricated stress plot. When the solver is unavailable, provide an analysis setup and supported analytical estimate only. The bundled calculator is not a finite-element solver.

Report units, model revision, assumptions, quantities computed, uncertainty and a physical validation plan. For applications where failure may injure someone, leave design decisions to qualified engineering review and appropriate physical validation.
