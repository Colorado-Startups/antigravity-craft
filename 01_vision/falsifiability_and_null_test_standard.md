# Falsifiability and Null-Test Standard

**Line-1 Charter:** True gravitational shielding and negative-mass antigravity are **unproven in physics today**. Every exotic propulsion claim submitted to Antigravity Craft passes a mandatory **5-Gate Null-Test & Conservation-of-Momentum Audit** before it can leave Clock 3 hypothesis status.

```mermaid
flowchart LR
  G1["Gate 1<br/>Momentum Balance<br/>(exhaust / air / photons)"] --> G2["Gate 2<br/>180-deg Orientation Flip<br/>& Dummy Thermal Load"]
  G2 --> G3["Gate 3<br/>EM / Lorentz / Seismic<br/>Shielding & Drift Budget"]
  G3 --> G4["Gate 4<br/>Ambient Pressure /<br/>Vacuum Control Check"]
  G4 --> G5["Gate 5<br/>Independent Blind<br/>Replication (Raw Data)"]
```

## Five mandatory null-test gates

| Gate | Question | Pass Criterion |
| --- | --- | --- |
| **1. Conservation of momentum** | What carries equal and opposite momentum (neutral air, ions, photons, recoil mass)? | Full control-volume momentum accounting published; claims of reactionless thrust require extraordinary proof |
| **2. 180-degree flip & dummy load** | Does the measured force vector reverse cleanly on flip and vanish on an equal-power resistive dummy load? | Signal flips sign within error bars and drops to noise floor on dummy load |
| **3. Parasitic artifact audit** | Can thermal expansion, buoyancy convection, Earth-field Lorentz cable forces, electrostatics, or building vibration explain the signal? | Full TU Dresden SpaceDrive-style error budget shows signal `>= 5x` combined systematic uncertainty |
| **4. Pressure / vacuum control** | Does the force persist or vanish as chamber pressure drops? | EAD/ionic wind scales with neutral gas and drops to zero in high vacuum |
| **5. Independent replication** | Can a second lab replicate the result using the raw open telemetry schema (`CH-08`)? | Clean null results are published and celebrated identically to positive results |

## Failed and unreplicated claims ledger

| Claim / Device | Classification (verified `2026-12-27`) | Root Cause / Status |
| --- | --- | --- |
| **EMDrive** | Failed independent replication | TU Dresden SpaceDrive (Tajmar, 2021) pushed vacuum torsion-balance limits to nanonewtons; apparent thrust traced to thermal warping and cable Lorentz forces |
| **Vacuum Biefeld-Brown electrogravitics** | Failed independent replication | High-vacuum tests remove neutral air and eliminate steady thrust; ambient-air thrust is classical ionic wind (EAD) |
| **Podkletnov spinning-superconductor shielding** | Failed independent replication | Independent gravity-shielding replications found null results within measurement noise |
| **Mach-Effect Thruster (MET)** | Failed independent replication | SpaceDrive rigorous thermal/EM isolation eliminated reproducible anomalous thrust signals |
| **IVO Quantum Drive** | **Unreplicated / untested in orbit** | Unreplicated ground claims; Nov 2023 `BARRY-1` orbital test ended in host-satellite power failure (Feb 2024) **before drive turn-on** (not a failed propulsion replication) |

## Physical safety interlocks (mandatory for hardware specs)

| Hazard Domain | Mandatory Controls | Regulatory / Standard Reference |
| --- | --- | --- |
| **High Voltage (`20 to 40 kV DC` EAD)** | Interlocked insulated enclosure, current-limited PSU, automated bleed/discharge resistor, grounding wand procedure, arc-flash & shock PPE, NOx/RF-EMI shielding | Lab HV electrical safety best practice |
| **Ozone (`O_3`) from corona discharge** | Active ventilation / activated-carbon scrubbing, continuous electrochemical ozone logging | OSHA PEL `0.1 ppm` **8-hour TWA** (`0.2 mg/m^3`, 29 CFR 1910.1000 Table Z-1); NIOSH REL `0.1 ppm` ceiling |
| **Cryogenics (`77 K` LN2 / YBCO)** | `O_2`-depletion monitoring and room ventilation, cryo gloves & face shield, **never seal** LN2 vessels (pressure-relief vent required) | Standard cryogenic lab safety |
| **Flight & Airspace Testing** | Uncrewed tests: `14 CFR Part 107` (Class D LAANC/ATC at Centennial Airport `APA`). Crewed powered-lift: `14 CFR Part 194 / SFAR No. 120` (published Nov 21, 2024, effective Jan 21, 2025) & experimental airworthiness | FAA (`faa.gov`) |
