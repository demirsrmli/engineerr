"""Preliminary linear-elastic beam screening; not a CAD solver or safety rating."""
import argparse
import json
import math


def beam(case, length, width, height, force, modulus):
    if case not in ("cantilever", "simply-supported"):
        raise ValueError("Unsupported load case")
    values = (length, width, height, force, modulus)
    if any(type(v) not in (int, float) or not math.isfinite(v) or v <= 0 for v in values):
        raise ValueError("All dimensions, force and modulus must be positive finite numbers")
    inertia = width * height**3 / 12
    if case == "cantilever":
        moment = force * length
        deflection = force * length**3 / (3 * modulus * inertia)
    else:
        moment = force * length / 4
        deflection = force * length**3 / (48 * modulus * inertia)
    stress = moment * height / (2 * inertia)
    slenderness = length / height
    warnings = []
    if slenderness < 10:
        warnings.append("Short/deep beam: shear deformation may be significant.")
    if deflection / length > 0.05:
        warnings.append("Large displacement: small-deflection assumption may be invalid.")
    if not all(math.isfinite(v) for v in (inertia, moment, stress, deflection, slenderness)):
        raise ValueError("Numerical range exceeded")
    return {
        "case": case,
        "inputs": dict(length_mm=length, width_mm=width, height_mm=height,
                       force_n=force, modulus_mpa=modulus),
        "inertia_mm4": inertia, "max_moment_n_mm": moment,
        "nominal_bending_stress_mpa": stress, "max_deflection_mm": deflection,
        "length_to_height": slenderness, "warnings": warnings,
        "method": "Euler-Bernoulli linear-elastic rectangular beam; static point load",
        "limitations": "No shear deformation, local stress concentration, anisotropy, fatigue, creep, buckling or failure prediction.",
        "safety_certification": False,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", choices=["cantilever", "simply-supported"])
    for key, unit in (("length", "mm"), ("width", "mm"), ("height", "mm"),
                      ("force", "N"), ("modulus", "MPa")):
        parser.add_argument("--" + key, type=float, required=True, help=unit)
    args = parser.parse_args()
    try:
        result = beam(**vars(args))
    except (ValueError, OverflowError, ZeroDivisionError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
