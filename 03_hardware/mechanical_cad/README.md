# Mechanical CAD Starters (`build123d`)

Parametric Python CAD definitions for the shared `180 x 180 x 120 mm` **Open Propulsion & Null-Test Lab Core** (`Combined Benchtop Kit v1`) and all three Antigravity Craft physical envelopes. All dimensions are millimeters and represent community `v0.1` design goals, not flight-certified structures.

**Line-1 honesty note:** True gravitational shielding and negative-mass antigravity are unproven in physics today. `regional_field_craft` is a Clock 3 horizon envelope for open discussion and CAD/CFD layout only.

| Assembly | Envelope (`W x D x H mm`) | Horizon Clock | Key Feature |
| --- | --- | --- | --- |
| `benchtop_core` | `180 x 180 x 120` | Clock 1 / 2 | Shared open cage with EAD emitter-collector rails, Faraday torsion bay, and modular YBCO cryo tray |
| `personal_silent_craft` | `3200 x 2600 x 1450` | Clock 2 / 3 | 1 to 2 person tandem-ducted acoustic-metamaterial VTOL envelope with EAD/plasma flow-control rails |
| `regional_field_craft` | `9000 x 9000 x 2600` | Clock 3 (unproven theory) | Wingless lifting-body shell concept reserving toroidal MHD coil and cryostat volume |

Note: `craft_chassis.py` exports compact scale-model solids for the two large envelopes (`1:20` for `personal_silent_craft`, `1:50` for `regional_field_craft`) so cloud CI STEP/STL exports stay fast and easy to inspect alongside the full-scale `benchtop_core` (`1:1`).

## Run

```bash
python3 03_hardware/mechanical_cad/craft_chassis.py --dry-run
python3 03_hardware/mechanical_cad/craft_chassis.py --out build/
```

## Safety gates required before physical fabrication

- **High voltage (`20 to 40 kV DC`):** Enclosed interlock, current-limited supply, bleed resistor, and grounding wand (`CH-03`).
- **Ozone (`O_3`):** Active ventilation or carbon scrubbing below OSHA PEL `0.1 ppm` 8-hr TWA and NIOSH `0.1 ppm` ceiling.
- **Cryogenics (`77 K` LN2):** Unsealed vessel with pressure-relief vent, `O_2`-depletion monitoring, and cryo PPE (`CH-05`).
- **Flight hardware:** Uncrewed tests follow `14 CFR Part 107`; crewed powered-lift follows `14 CFR Part 194 / SFAR No. 120` (`CH-07`).
