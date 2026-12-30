# Hardware, CAD, and 3D Plan

Implemented deliverables from `PR #18` (`bfc669d3`) are live; remaining items stay queued as session-sized mini-plan cards on **[Project Board #67](https://github.com/orgs/Colorado-Startups/projects/67)** (`$0` open-source spend; paid Meshy credits deferred per Brand ToS 2.6).

| Priority | Status | Deliverable | Path |
| --- | --- | --- | --- |
| `P0` | `Done` (`PR #18`, `bfc669d3`) | Combined Benchtop Kit CAD (`build123d` lazy import + stdlib `--dry-run`) | `03_hardware/mechanical_cad/craft_chassis.py` |
| `P0` | `Done` (`PR #18`, `bfc669d3`) | EAD ionic-wind thrust & OSHA ozone-budget model | `03_hardware/propulsion_sim/ead_and_torsion_sim.py` |
| `P0` | `Done` (`PR #18`, `bfc669d3`) | Open torsion-balance systematic error-budget simulator | `03_hardware/propulsion_sim/ead_and_torsion_sim.py` |
| `P1` | `Done` (`PR #18`, `bfc669d3`) | YBCO flux-pinning & Clock 3 MHD Lorentz calculator | `03_hardware/cryo_mhd/ybco_mhd_reality_check.py` |
| `P1` | `Done` (`PR #18`, `bfc669d3`) | Zero-CDN interactive Three.js `0.170.0` 3D Explorer & Pages | `viewer/` + `.github/workflows/pages.yml` |
| `P1` | `Done` (`PR #18`, `bfc669d3`) | Headless Blender procedural 3D scenes & provenance registry | `05_3d_vision/` (`blender/generate_craft_scenes.py`, `provenance.json`) |
| `P1` | `Next` | HV (`20 to 40 kV`), ozone & `77 K` LN2 safety interlock spec | `CH-03` / `CH-05` |
| `P2` | `Ideas` | Containerized `OpenFOAM` / `SU2` cloud CFD bridge | `.github/cloud-test.json` (`CH-10`) |
