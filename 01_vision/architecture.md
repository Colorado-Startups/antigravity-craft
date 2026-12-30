# Antigravity Craft Architecture

Three modular physical tiers powered by one shared **Open Propulsion & Null-Test Lab Core**, designed under strict Three-Clock Scientific Honesty for **[Graviton Upland](https://github.com/Colorado-Startups/graviton-upland)** (live hub [`graviton-upland.coloradostartups.org`](https://graviton-upland.coloradostartups.org)).

```mermaid
flowchart TB
  CORE["Shared Open Propulsion & Null-Test Lab Core (180 x 180 x 120 mm)<br/>Combined Benchtop Kit v1: EAD Bay + Torsion-Balance Mount + YBCO Cryo Bay"]
  CORE --> T1["Tier 1: Benchtop Hover & Null-Test Core<br/>Clock 1 / 2 · Buildable today ($0 CAD/Sims)<br/>Ionic wind · uN balance · 77 K flux pinning"]
  CORE --> T2["Tier 2: Personal Silent Craft<br/>Clock 2 / 3 · 1 to 2 person VTOL<br/>Ducted metamaterial + EAD flow control<br/>Centennial (APA) <-> Watkins (CASP)"]
  CORE --> T3["Tier 3: Regional Field Craft (Wingless)<br/>Clock 3 · 10 to 20+ yr horizon<br/>Atmospheric MHD Lorentz lift · Gravitomagnetic bounds · GR math"]
```

## Shared Open Propulsion & Null-Test Lab Core

| Parameter | v1 Goal Specification | Notes |
| --- | --- | --- |
| Footprint | `180 x 180 x 120 mm` open bay | Parametric target for `03_hardware/mechanical_cad/craft_chassis.py` (`build123d`, Board #67 P0) |
| v1 Starter Priority | **Combined Benchtop Kit** | EAD ionic-wind thruster + open torsion-balance null-test rig + modular 77 K YBCO flux-pinning bay |
| Safety Interlocks | HV `20 to 40 kV DC` + Ozone + LN2 | Current-limited PSU, bleed resistor, enclosed insulation, OSHA `0.1 ppm` 8-hr TWA / NIOSH `0.1 ppm` ceiling ozone check, `O_2`-depletion ventilation |
| Telemetry | Open JSON schema (`CH-08`) | Records raw power, pressure, temperature, seismic noise, 180-deg flip state, and clean null results |

## Three Physical Tiers

| Tier | Clock | Propulsion / Measurement Stack | Key Design Constraint |
| --- | --- | --- | --- |
| **1. Benchtop Hover & Null-Test Core** | Clock 1 / 2 | Solid-state electroaerodynamic (EAD) ionic-wind thruster, TU Dresden-style vacuum/ambient torsion balance, YBCO/REBCO 77 K flux-pinning levitation module | **Zero thrust in vacuum** for EAD; null tests must clear thermal, magnetic, electrostatic, and seismic artifacts |
| **2. Personal Silent Craft (1 to 2 person)** | Clock 2 / 3 | Whisper-quiet ducted acoustic-metamaterial VTOL paired with solid-state EAD/plasma boundary-layer flow control | Compact `>16 kHz` BPF scaling (`Whisper Aero eQ120`) is unproven at commuter scale; Part 107 / Part 194 SFAR No. 120 compliance |
| **3. Regional Field Craft (wingless)** | Clock 3 (10 to 20+ yr) | Atmospheric MHD Lorentz lift (`F = J x B`), superconducting gravitomagnetic bounds, and theoretical positive-energy GR metric math | Power-to-weight and ionization losses dominate MHD; GR warp metrics are **unproven math with zero known engineering path** |

## Visual Brand & Interactive Explorer Blueprint (Board #67 P1)

| Element | Specification |
| --- | --- |
| Palette | Light-only Colorado Startups Prism tokens: Navy floor `#001970` (zero pure black, zero CSS keyword `navy`, zero `#131A33`), Snowfield `#F6F7FB`, White `#FFFFFF`, Red Rocks glow `#FD7276` (graphics/fills, 5.71:1 with `#001970`), State Red ink `#C3002F` (6.25:1 on white), Red Rocks mark `#DE565D`, mist `#FEEFEF`, Ion Violet `#5636D6`/`#7B5CFF`, Gold Deep `#8A6212` |
| Planned `viewer/` | Vendored MIT Three.js `0.170.0` (zero external CDNs, `LICENSES/MIT-threejs.txt`), switching across all 3 tiers with explode slider, animated flow-vector toggle (`prefers-reduced-motion` safe), clickable `CH-01..CH-10` panel, and Line-1 Honesty Banner |
| Planned `05_3d_vision/` | Procedural headless Blender script + `provenance.json` (`$0` open tools; paid Meshy credits deferred per Brand ToS 2.6) |
| Required Footer | `a Colorado Startups project` / `A joint effort with Colorado Compute` |
