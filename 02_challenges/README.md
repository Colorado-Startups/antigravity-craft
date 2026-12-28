# Grand Challenges (`CH-01` to `CH-10`)

Ten open physics, metrology, safety, and aerospace walls separating today's benchtop rigs from our 5, 10, and 20+ year Antigravity Craft vision. Every challenge carries five integrity-checked headings, including a mandatory `## Null-Test & Safety Gate`.

```mermaid
flowchart LR
  CH02["CH-02<br/>Torsion Balance"] --> CH08["CH-08<br/>Open Telemetry"]
  CH01["CH-01<br/>EAD Thrust"] --> CH03["CH-03<br/>HV & Ozone"]
  CH03 --> CH07["CH-07<br/>Reliability & FAA"]
  CH04["CH-04<br/>Quiet Ducts"] --> CH07
  CH05["CH-05<br/>YBCO & Cryo"] --> CH06["CH-06<br/>MHD Lorentz Lift"]
  CH08 --> CH09["CH-09<br/>GR & Bounds"]
  CH10["CH-10<br/>Cloud CAD/CFD CI"] --> CH01
```

| ID | Challenge | Horizon Clock | Track |
| --- | --- | --- | --- |
| [`CH-01`](CH-01_ead_thrust_density_and_efficiency.md) | Electroaerodynamic thrust density and efficiency | Clock 1/2 | Propulsion / EAD |
| [`CH-02`](CH-02_open_torsion_balance_null_metrology.md) | Open torsion-balance null-test metrology | Clock 1/2 | Metrology / Null Tests |
| [`CH-03`](CH-03_high_voltage_power_and_ozone_mitigation.md) | High-voltage power delivery and ozone scrubbing | Clock 1/2 | Power / Safety |
| [`CH-04`](CH-04_acoustic_metamaterial_silent_propulsion.md) | Acoustic-metamaterial silent propulsion at commuter scale | Clock 2/3 | Acoustics / VTOL |
| [`CH-05`](CH-05_superconducting_flux_pinning_and_cryo_mass.md) | Superconducting flux pinning and cryogenic mass budget | Clock 1/3 | HTS / Cryogenics |
| [`CH-06`](CH-06_atmospheric_mhd_lorentz_lift.md) | Atmospheric MHD Lorentz lift reality check | Clock 3 | Plasma / MHD |
| [`CH-07`](CH-07_extreme_flight_reliability_and_redundancy.md) | Extreme flight reliability and FAA Part 107 / Part 194 SFAR | Clock 2/3 | Safety / Airspace |
| [`CH-08`](CH-08_conservation_audit_and_replication_protocol.md) | Conservation-of-momentum audit and open telemetry schema | Clock 1/2 | Reproducibility |
| [`CH-09`](CH-09_gravitomagnetic_bounds_and_metric_theory.md) | Gravitomagnetic bounds and theoretical GR metric math | Clock 1/3 | Fundamental Physics |
| [`CH-10`](CH-10_open_aerospace_cad_cfd_ci_bridge.md) | Open aerospace CAD, CFD, and Blender cloud CI bridge | Clock 1/2 | Tooling / CI |
