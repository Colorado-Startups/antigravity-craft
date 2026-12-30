# Antigravity Craft

**True gravitational shielding and negative-mass antigravity are unproven in physics today.** Past claims including the EMDrive, vacuum Biefeld-Brown electrogravitics, Podkletnov spinning-superconductor gravity shielding, and Mach-Effect Thrusters failed independent replication (and the IVO Quantum Drive has unreplicated ground claims; its Nov 2023 BARRY-1 host satellite suffered power failure in Feb 2024 before drive turn-on).

**Antigravity Craft** is **[Graviton Upland](https://github.com/Colorado-Startups/graviton-upland)**'s public open-source project to design **silent, solid-state, field-propulsion flying craft** with zero noisy propellers or jet turbines, built under **ironclad Three-Clock and Null-Test Scientific Honesty**. We pair real zero-moving-parts flight hardware you can build and measure today with rigorous, falsifiable 10 to 20+ year field-propulsion and frontier-gravity grand challenges.

```mermaid
flowchart TB
  CORE["Shared Open Propulsion & Null-Test Lab Core (180 x 180 x 120 mm)<br/>Combined Benchtop Kit v1: EAD Thruster + Torsion-Balance Rig + YBCO Cryo Bay"]
  CORE --> T1["Tier 1: Benchtop Hover & Null-Test Core<br/>Clock 1 / 2 · Buildable today<br/>Ionic wind · uN balance · 77 K flux pinning"]
  CORE --> T2["Tier 2: Personal Silent Craft<br/>Clock 2 / 3 · 1 to 2 person VTOL<br/>Ducted metamaterial + EAD flow control"]
  CORE --> T3["Tier 3: Regional Field Craft<br/>Clock 3 · 10 to 20+ yr horizon<br/>MHD Lorentz lift · gravitomagnetic bounds · GR math"]
```

## Live surfaces

| Surface | Link | What lives there |
| --- | --- | --- |
| **3D Explorer** | [Interactive 3D Explorer](https://colorado-startups.github.io/antigravity-craft/) | Zero-CDN Three.js `0.170.0` viewer for Benchtop Core, Personal Silent Craft, and Regional Field Craft (deployed via `pages.yml`) |
| **Project Board** | [Project #67 ("Antigravity Craft")](https://github.com/orgs/Colorado-Startups/projects/67) | 15 session-sized mini-plans for features, hardware starters, 3D viewer, and research (`Ideas`, `Next`, `Doing`, `Done`) |
| **GitHub Discussions** | [Discussions (#3 to #6)](https://github.com/Colorado-Startups/antigravity-craft/discussions) | Architecture debates, global research watch, null-test logs, and sci-fi concepts |
| **GitHub Issues** | [Issues (#8 to #10, #14)](https://github.com/Colorado-Startups/antigravity-craft/issues) | Bounded bugs, fact corrections, and quick fixes only (off-board) |
| **Wiki** | [Wiki](https://github.com/Colorado-Startups/antigravity-craft/wiki) | Visual onboarding, falsifiability standard, research atlas, and grand challenges (mirrored via `wiki.yml`) |
| **Parent Region** | [Colorado-Startups/graviton-upland](https://github.com/Colorado-Startups/graviton-upland) | Graviton Upland, live hub [`graviton-upland.coloradostartups.org`](https://graviton-upland.coloradostartups.org) |

## Three clocks (honesty first)

We keep what operates today strictly separate from what is piloting now, what lives on the 5 to 20+ year horizon, and what has failed replication.

| Clock | Status | Examples |
| --- | --- | --- |
| **Clock 1: Operating today (2026)** | Verified physics or runnable open tools | MIT Xu & Barrett solid-state EAD airplane (*Nature* 2018; 2024 multistaged ducted follow-up); TU Dresden SpaceDrive torsion-balance null tests (2021); CERN ALPHA-g antihydrogen drop (*Nature* 2023: antimatter falls downward); NIST/JILA optical-lattice gravitational redshift (*Nature* 2022) & Kibble/EFB metrology; YBCO/REBCO 77 K flux pinning; Whisper Aero `eQ120` ducted fan (`34.1 dBA` at 100 ft); `build123d`, `FreeCAD`, `OpenFOAM`, `SU2`, `Blender` |
| **Clock 2: Piloting or standing up (2026 to 2028)** | Active builds, lab upgrades, and airspace pathways | Combined Benchtop Kit v1 (queued on Board #67); multistaged ducted EAD rigs; FAA Part 107 (Class D LAANC/ATC at APA) and crewed 14 CFR Part 194 / SFAR No. 120 (effective Jan 21, 2025) pathways; direct laser-cooling integration inside CERN ALPHA-g |
| **Clock 3: Horizon vision (2031 to 2046+)** | Open physics and engineering challenges | 1 to 2 person Personal Silent Craft; wingless Regional Field Craft; atmospheric MHD Lorentz lift; superconducting gravitomagnetic bounds; theoretical positive-energy GR warp-metric math (Bobrick & Martire 2021, Fuchs et al. 2024, Lentz 2021 with SSV 2022 energy-condition caveat) strictly labeled unproven math |

## Repository map

| Path | Holds |
| --- | --- |
| `00_project_system/` | Master plan (`MASTER_PLAN.md`), work ledger (`tasks.md`), and lifecycle (`task_protocol.md`) |
| `01_vision/` | Architecture, Three Clocks, Falsifiability & Null-Test Standard, Global Research Atlas, Sci-Fi Archive |
| `02_challenges/` | Ten Grand Challenges (`CH-01` to `CH-10`) with mandatory Null-Test & Safety Gates |
| `03_hardware/` | Parametric `build123d` CAD (`craft_chassis.py`), stdlib EAD & torsion-balance simulator (`ead_and_torsion_sim.py`), and YBCO/MHD reality check (`ybco_mhd_reality_check.py`) |
| `04_tools/` | Standard-library voice lint, integrity/ink-floor/CSS-`navy`/CDN/footer/dash checker |
| `05_3d_vision/` | Headless procedural Blender GLB pipeline (`generate_craft_scenes.py`) and CI-checked `provenance.json` |
| `viewer/` | Zero-CDN interactive Three.js `0.170.0` 3D Explorer (MIT vendored; deployed by `.github/workflows/pages.yml`) |
| `wiki/` | Source Markdown for the GitHub Wiki (mirrored automatically via `.github/workflows/wiki.yml`) |

Read [CONTRIBUTING.md](CONTRIBUTING.md) before your first pull request.

## Licensing

Everything owned by Colorado Startups in this repository is dedicated to the public domain under **CC0 1.0** (`LICENSE`), and code is dual-licensed **CC0 1.0 OR 0BSD**. Third-party exceptions (`voice_lint.py` under Apache 2.0 and `CODE_OF_CONDUCT.md` under CC BY-SA 4.0) are listed in [LICENSING.md](LICENSING.md).

---

a Colorado Startups project
A joint effort with Colorado Compute
