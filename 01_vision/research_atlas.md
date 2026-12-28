# Global Research Atlas

Curated, dated tracker of verified breakthroughs, Colorado anchors, open-source tools, and theoretical papers informing Antigravity Craft (checked `2026-12-27`). Flag stale entries with a [Fact Correction Issue](https://github.com/Colorado-Startups/antigravity-craft/issues/new?template=2-fact-correction.yml).

## Colorado and Graviton Upland *(formerly Aero Plateau)*

| Institution / Anchor | Verified Role (checked `2026-12-27`) | Boundary | Clock | Primary Source |
| --- | --- | --- | --- | --- |
| **Centennial Airport (`APA`)** | Busiest US general aviation airport in 2023; 125+ aviation businesses; Class D controlled airspace (LAANC/ATC for Part 107) | Inside boundary | Clock 1/2 | [centennialairport.com](https://centennialairport.com/) |
| **Buckley Space Force Base** | U.S. Space Force installation in Aurora (`12,000+` personnel, 2024) | Inside boundary | Clock 1 | [buckley.spaceforce.mil](https://www.buckley.spaceforce.mil/) |
| **Denver International Airport (`DIA`)** | Northern High Plains international aviation gateway | Outside (nearby) | Clock 1 | [flydenver.com](https://www.flydenver.com/) |
| **Colorado Air and Space Port (`Watkins`)** | Colorado's first FAA-licensed commercial spaceport (horizontal launch/landing) | Outside (nearby) | Clock 1/2 | [coloradoairandspaceport.com](https://www.coloradoairandspaceport.com/) |
| **CU Boulder (Smead Aerospace)** | Precision instrumentation, aerospace systems, and space accelerometers | Front Range peer | Clock 1 | [colorado.edu/aerospace](https://www.colorado.edu/aerospace/) |
| **Colorado School of Mines** | Mechanical, electrical, and materials engineering near Golden | Front Range peer | Clock 1 | [mines.edu](https://www.mines.edu/) |
| **NIST Boulder & JILA** | Millimeter-scale strontium optical-lattice gravitational redshift (`7.6e-21` uncertainty, *Nature* 2022, Jun Ye group); Kibble balance & Electrostatic Force Balance (EFB) micro-force metrology | Front Range peer | Clock 1 | [nist.gov](https://www.nist.gov/) |

## Global labs, benchmarks, and theoretical math

| Institution / Group | Verified Result (checked `2026-12-27`) | Clock / Status | Takeaway for Antigravity Craft |
| --- | --- | --- | --- |
| **MIT (Haofeng Xu & Steven Barrett)** | Solid-state EAD ionic-wind airplane (*Nature*, Nov 2018): `2.45 kg`, `5 m` wingspan, sustained 60 m indoor flight with zero moving parts. Follow-up: Gomez-Vega & Barrett (*AIAA Journal*, Apr 2024) multistaged ducted EAD thrust-density jump | Clock 1 (demo) / Clock 2 | Baseline physics for Tier 1 Benchtop EAD thruster (`CH-01`) |
| **TU Dresden (Martin Tajmar, SpaceDrive)** | Ultra-sensitive vacuum torsion balances pushing EMDrive and Mach-Effect null limits down to nanonewtons (2021); traced apparent thrust to thermal warping and Earth-field Lorentz cable forces; Podkletnov/gravitomagnetic null bounds | Clock 1 (metrology) | Blueprint for `CH-02` open torsion-balance null-test rig and `CH-08` error budget |
| **CERN ALPHA / ALPHA-g** | ALPHA-2 laser-cooled antihydrogen (*Nature* 2021). ALPHA-g (*Nature*, Sept 2023, `10.1038/s41586-023-06527-1`) measured `g_bar = 0.75 +/- 0.13 (stat+syst) +/- 0.16 (sim) g`: antimatter falls downward. Direct laser-cooling integration inside ALPHA-g is upgrading precision | Clock 1 (2023 drop) / Clock 2 (laser-cooled upgrade) | Rules out simple repulsive antimatter antigravity; keeps Weak Equivalence tests honest |
| **Whisper Aero** | High-blade-count electric ducted propulsor `eQ120` (5-inch): `34.1 dBA` (`<35 dBA`) at 100 ft, `~7.8 lbf` thrust, BPF `>16 kHz` (ultrasonic). Acoustic scaling at 1 to 2 person scale unproven | Clock 1 (compact) / Clock 2 (scaled) | Near-term acoustic baseline for Tier 2 Personal Silent Craft (`CH-04`) |
| **ETH Zurich & Max Planck** | Foundational HTS YBCO/REBCO vortex pinning dynamics, plasma physics, and high-field superconducting magnets | Clock 1 (lab) / Clock 3 (airborne) | Feeds `CH-05` cryo flux-pinning bay and `CH-06` MHD Lorentz lift |
| **NASA Glenn (BPP) & NIAC** | Legacy Breakthrough Propulsion Physics (1996 to 2002) standards and ongoing NIAC advanced propulsion studies | Clock 1 (history) / Clock 3 | Source for rigorous null-test evaluation standards |
| **Bobrick & Martire (2021), Fuchs et al. (2024), Lentz (2021)** | *Classical and Quantum Gravity* positive-energy warp-drive math (Fuchs et al. 2024 subluminal constant-velocity numerical solution). **Critical caveat:** Santiago, Schuster, and Visser (*Phys. Rev. D*, 2022) proved generic warp drives including Lentz-class solitons still fail to satisfy null/weak energy conditions for all timelike observers | **Clock 3 (unproven theoretical GR math only)** | Strictly separated from buildable hardware; **zero known engineering path** |

## Open-source toolchain (`$0` spend, Clock 1)

- **Parametric CAD:** `build123d` (Python CAD-as-code), `FreeCAD`
- **Aerodynamics / CFD / EHD / MHD:** `OpenFOAM`, `SU2`, stdlib Python physics and error-budget starters
- **3D & Web Explorer:** `Blender` (procedural Python), vendored MIT `Three.js 0.170.0` (zero CDNs; paid Meshy credits deferred per Brand ToS 2.6)
