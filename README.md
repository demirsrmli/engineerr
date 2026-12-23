![Engineerr — Industrial design by Demir Sürmeli](docs/engineerr.svg)

[Install](#install) · [Example files](#example-files) · [Multicolor 3MF](#multicolor-3mf) · [Field guides](#field-guides) · [Türkçe](README.tr.md) · [MIT](LICENSE)

# Industrial design for AI agents

Engineerr is an open-source skill for designing mechanical parts, assemblies and 3D objects. It gives an agent a way to work from measurements, build editable geometry and deliver **STEP, STL, 3MF, OBJ and GLB** files. The Python tools can also run on their own.

![Four-part dial in its assembled position at left. At right the orange index, fluted grip and collar lift away from the mounting plate.](docs/dial.jpg)

**01 / Dial** · 88 × 80 × 33.35 mm · Four solids · Four colors<br>
[Download the 3MF](https://github.com/demirsrmli/engineerr/raw/refs/heads/main/examples/dial.3mf) · [Get every format](https://github.com/demirsrmli/engineerr/raw/refs/heads/main/examples/dial.zip) · [Edit the source](skills/engineerr/scripts/models.py)

The dial began with a 12 mm shaft. Its grip has a 12.6 mm bore, leaving 0.30 mm of nominal space on each side. The distinction matters. If you asked for a 0.6 mm gap **per side**, the same shaft would need a 13.2 mm bore.

Engineerr asks the agent to record that distinction, check the assembled geometry and make a test piece when the fit depends on a printer. The render above comes from the exported GLB. Only the right-hand view separates the parts.

## Install

From your project directory, use the [Skills CLI](https://github.com/vercel-labs/skills) with Node.js installed.

```sh
npx skills add demirsrmli/engineerr --skill engineerr
```

For a manual Codex installation, copy the entire [skills/engineerr](skills/engineerr) directory to `.agents/skills/engineerr/` in your project. The skill includes [instructions](skills/engineerr/SKILL.md), six field guides and four Python tools.

**To generate the files locally**, clone the repository and install the Python dependencies. These commands use Python 3.12 in a fresh virtual environment. The skill installation and the modeling libraries are separate.

```sh
git clone https://github.com/demirsrmli/engineerr.git
cd engineerr
python -m venv .venv
```

Activate the environment with `.venv\Scripts\Activate.ps1` in PowerShell or `source .venv/bin/activate` in Bash. Then run the following commands.

```sh
python -m pip install -r skills/engineerr/scripts/requirements.txt
python skills/engineerr/scripts/models.py dial build/dial
```

Open `build/dial/report.json` to see each part's color, triangle count, bounds and volume. Choose a new output directory for each revision. The tools leave existing builds untouched.

## Start with a real design brief

> Use $engineerr to design a 64 × 38 × 5 mm mounting plate. Round the four outside corners to R4. Put four Ø4.5 through holes on a 50 × 24 mm pattern. Cut a horizontal 18 × 6 mm slot through the center, with 18 mm measured end to end. Return the generator, STEP, 3MF and GLB. Reopen the files and report the measured hole spacing.

For a revision, name the interfaces that have to stay fixed.

> Widen the plate to 76 mm. Keep the hole centers fixed relative to the origin. Add a separate colored insert for the slot with a 0.2 mm gap on each side. Show a section and explain how the insert stays in place.

For an organic model, describe the silhouette and the intended use.

> Use $engineerr to make a 105 mm tall pen cup with eight lobes and a 30° twist. Keep the opening clear, close the floor and give me a printable STL and an orange GLB. Report the difference between radial inset and wall thickness.

## Example files

Each package contains generated geometry, a machine-readable inspection report and the license. The editable builders live in [models.py](skills/engineerr/scripts/models.py) and [fit.py](skills/engineerr/scripts/fit.py). No slicer or printer profile is embedded.

| Model | Direct download | Complete package |
| --- | --- | --- |
| **01 / Dial** · Rotating fit study | [4-color 3MF](https://github.com/demirsrmli/engineerr/raw/refs/heads/main/examples/dial.3mf) | [STEP, 4 STLs, 3MF, OBJ + MTL, GLB and parts manifest](https://github.com/demirsrmli/engineerr/raw/refs/heads/main/examples/dial.zip) |
| **02 / Swatch** · Raised color chips | [8-color 3MF](https://github.com/demirsrmli/engineerr/raw/refs/heads/main/examples/swatch.3mf) | [STEP, 8 STLs, 3MF, OBJ + MTL and GLB](https://github.com/demirsrmli/engineerr/raw/refs/heads/main/examples/swatch.zip) |
| **03 / Helix** · Twisted pen cup | [3MF](https://github.com/demirsrmli/engineerr/raw/refs/heads/main/examples/helix.3mf) | [STL, 3MF, OBJ + MTL and GLB](https://github.com/demirsrmli/engineerr/raw/refs/heads/main/examples/helix.zip) |
| **04 / Fit** · Pin and five trial bores | [3MF](https://github.com/demirsrmli/engineerr/raw/refs/heads/main/examples/fit.3mf) | [STEP, 2 STLs, 3MF and bore measurements in CSV](https://github.com/demirsrmli/engineerr/raw/refs/heads/main/examples/fit.zip) |

### 01 / Inside the dial

| Part | Function | Design detail |
| --- | --- | --- |
| Housing | Locates the rotation axis | 72 × 64 mm mounting pattern, four Ø4.5 mm through holes with Ø8 × 3.2 mm counterbores |
| Collar | Supports the grip above the scale | Ø54 mm outside, Ø27.6 mm inside, 3 mm high |
| Grip | Provides a finger surface | 36 flutes, a blind bore and a recessed index slot |
| Index | Shows orientation | Orange insert with 0.2 mm nominal side clearance |

This is a **loose assembly study**. The collar and pointer have no retention mechanism. Print the pieces separately and place each on the bed in a suitable orientation. Assembly-space STL coordinates preserve their relative positions, so several parts start above Z0. Inspect the grip's lower shoulder and blind bore for support needs. Avoid printing the assembled dial as one fused part.

### 02 / Swatch and 03 / Helix

| Swatch · 92 × 32 × 4.4 mm | Helix · 94 mm tall |
| --- | --- |
| ![Seven colored chips arranged on a dark tray.](docs/swatch.jpg) | ![Orange pen cup with twelve twisting lobes, an open mouth and a joined rim.](docs/helix.jpg) |
| Seven raised chips meet the tray at Z2. Use it to check whether a slicer keeps all eight regions aligned. | Twelve lobes turn through 42°. The mesh joins the outer wall, rim, inner wall and floor in one closed shell. |

The Helix generator works directly with indexed triangles. The 3.2 mm radial inset changes the inner profile. It does not guarantee a constant wall thickness perpendicular to the surface. Use the CAD path for editable solid geometry and STEP exchange.

### 04 / Measure the fit before printing the assembly

![Top view of the fit coupon with a notch on the left and nominal bores from 12.2 to 13.0 mm. A 12 mm pin is illustrated in the central bore.](docs/fit.svg)

The notch marks the first bore. The drawing shows the pin in the middle hole. The files place it beside the plate for printing. Use the same material, orientation and settings planned for the final part. If the real counterpart is a metal shaft, try that too.

```sh
python skills/engineerr/scripts/fit.py build/fit --diameter 12 --gaps 0.2 0.4 0.6 0.8 1.0
```

The gap values are **diametral**. Read the included CSV from the notch outward. Record the actual sizes and how each fit feels before choosing a clearance for your model.

## Multicolor 3MF

Start with four colors. The first value sets the tray color. The others create individual raised chips.

```sh
python skills/engineerr/scripts/models.py swatch build/four --colors "#202831" "#F0E9D4" "#FF5025" "#449F92" --formats 3mf stl
```

For the eight-color example, run the default builder.

```sh
python skills/engineerr/scripts/models.py swatch build/eight
```

The exporter assigns one color to each named mesh using the [3MF Materials and Properties Extension](https://github.com/3MFConsortium/spec_materials). Multiple parts can share a color. There is no hard-coded four-color limit. The number you can print at once depends on your slicer, printer and loaded materials.

**Check the slicer's part list and filament assignments.** An RGB value does not select a physical feed. If the importer ignores colors, load the STLs together as aligned parts of one object and assign filaments by name. For the eight-color swatch, seven chips share the same layers. Simple height changes cannot reproduce all seven side by side.

### Recolor your own parts

Place one closed STL or single-solid STEP file per region in a common coordinate system. Create `parts.json` beside the files. The dial ZIP already includes a working manifest. Change any color and run the following command.

```sh
python skills/engineerr/scripts/pack.py dial/parts.json build/recolored --formats 3mf glb obj
```

This assumes you extracted the dial package into `dial/`. The tool preserves part placement. A single unsegmented STL needs to be split into regions before this workflow can color them independently. See the [manifest example](skills/engineerr/references/tools.md#pack-existing-models).

## Choose an output

| Format | Use it for | What to keep in mind |
| --- | --- | --- |
| STEP | Solid CAD exchange | A compound of solids. Keep the Python source for parameters and feature edits. |
| STL | Printing individual parts | Binary triangles in mm by convention. No color assignments. |
| 3MF | Aligned multicolor geometry | One grouped assembly with per-mesh colors. Check import behavior in your slicer. |
| OBJ + MTL | Mesh editing and material interchange | Keep both files together. Coordinates are in mm, Z up. |
| GLB | Portable product previews | Meters, Y up, static meshes and solid-color materials. No animation or UV authoring. |

## From sketches to CAD and preliminary strength analysis

- Convert a dimensioned drawing into an editable CAD generator. The [sketch workflow](skills/engineerr/references/sketch.md) includes a structured JSON polygon-to-solid tool with circular through holes and checked STEP, STL and 3MF export.
- Use the [structural screening guide](skills/engineerr/references/strength.md) and its bundled calculator to estimate nominal bending stress and deflection for two idealized rectangular beam cases. For more complex shapes, the skill can prepare or run an installed FEM solver when available. This is not a bundled general-purpose FEA solver or a certification of strength.

## Field guides

- [Industrial design](skills/engineerr/references/industrial.md) covers datums, enclosures, control surfaces, brackets and mechanisms.
- [Fits and manufacturing](skills/engineerr/references/manufacturing.md) covers tolerance stacks, calibration, orientation, machining and sheet work.
- [Mesh and scene design](skills/engineerr/references/mesh.md) covers procedural surfaces, silhouette, print variants and presentation.
- [Multicolor handoff](skills/engineerr/references/color.md) covers partitioning, aligned regions and slicer checks.
- [Tool recipes](skills/engineerr/references/tools.md) includes an editable plate, custom palettes and troubleshooting.
- [Verification](skills/engineerr/references/verification.md) covers geometry, file exchange, provenance and handoff.

## How the examples were checked

The Python tools check triangle winding, edge pairs, vertex connectivity and signed volume. With CAD solids, they also check for pairwise interference in the supplied pose. STEP is reopened through CadQuery. 3MF is read back in strict mode through lib3mf to compare names, colors and triangle counts.

The [test suite](tests/test_engineerr.py) exercises round trips, palette reuse, alternate parameters, invalid geometry and collision rejection. The [render script](tests/render.py) imports the GLBs into Blender, checks dimensions and triangle counts, then adds lighting and small presentation bevels. The images are digital renders. The examples have not been sliced or physically printed. These checks do not certify mechanical strength, surface self-intersection, fit or printer compatibility.

```sh
python -m unittest discover -s tests -v
```

To reproduce the studio images after generating all three models in `build/`, use Blender 4.3 with Cycles.

```sh
python skills/engineerr/scripts/models.py helix build/helix
python skills/engineerr/scripts/models.py swatch build/swatch
blender -b -t 6 --python-exit-code 1 -P tests/render.py -- build docs
```

## License and contributions

Engineerr and the included original example designs are released under the [MIT License](LICENSE). Keep the license notice with redistributed copies. External tools and imported assets retain their own terms. A software license cannot clear third-party rights in a particular product design. Record the sources and permissions for anything you add.

For a contribution, include a small reproducible brief, the generator, expected measurements and an example of a failure the change prevents. Keep private customer files out of public issues.

Created by [Demir Sürmeli](https://github.com/demirsrmli).
