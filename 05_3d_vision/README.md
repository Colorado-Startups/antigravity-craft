# 3D Vision Pipeline & Provenance

This folder tracks procedural 3D scenes, GLB export tooling, and provenance metadata for the three Antigravity Craft tiers.

**Line-1 honesty note:** True gravitational shielding and negative-mass antigravity are unproven in physics today. `regional_field_craft` renders depict a Clock 3 horizon concept, not validated hardware.

## Approved open-source procedural tools

| Tool | Purpose | License Compatibility |
| --- | --- | --- |
| **Blender** (`blender/generate_craft_scenes.py`) | Procedural geometry, materials in `#001970` / `#FD7276` / `#5636D6` / `#8A6212`, GLB exports | CC0 1.0 outputs |
| **`build123d` / FreeCAD** (`03_hardware/mechanical_cad/craft_chassis.py`) | Parametric, Git-diffable mechanical CAD (STEP/STL) | CC0 1.0 outputs |
| **Three.js `0.170.0` (MIT, vendored)** (`viewer/`) | Zero-CDN interactive browser explorer | MIT license (`LICENSES/MIT-threejs.txt`) |
| **Stdlib Python sims** (`03_hardware/propulsion_sim/`, `03_hardware/cryo_mhd/`) | EAD, torsion-balance, YBCO, and MHD reality-check models | CC0 1.0 OR 0BSD |

## Meshy Pro deferral (ToS 2.6)

Paid Meshy credits are deferred per Colorado Startups Brand ToS 2.6 ("Brand art only") and `$0` spend policy. This repository uses **100% open procedural tooling (`Blender`, `build123d`, `Three.js`)** for v1 (`$0` extra spend).

## Provenance rule

Every CAD, simulation, or 3D scene asset must be logged in `05_3d_vision/provenance.json` with `asset`, `tool`, `license`, `ai_generated`, and `source_notes`. `04_tools/check_repo_integrity.py` validates this schema in CI.
