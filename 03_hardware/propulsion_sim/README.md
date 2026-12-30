# Propulsion & Null-Test Simulator (Stdlib)

Standard-library Python calculations for Tier 1 **Combined Benchtop Kit v1** physics checks (`CH-01`, `CH-02`, `CH-03`).

**Line-1 honesty note:** Solid-state electroaerodynamic (EAD) ionic-wind thrusters push against neutral air molecules and produce **zero thrust (`0.0 N`) in vacuum**. True gravitational shielding and reactionless thrust are unproven in physics today.

## What `ead_and_torsion_sim.py` computes

| Module | Model | Key Output |
| --- | --- | --- |
| **1D EAD ionic wind** | $T/P = 1 / v_i = d / (\mu V)$ with Mott-Gurney space-charge-limited current check | Thrust (`N`), `T/P` (`N/kW`), `I / I_MG` ratio, explicit `0.0 N` in vacuum |
| **Torsion-balance error budget** | Quadrature sum of thermal drift, Lorentz wire torque (`I L B_earth`), residual gas, and seismic floor (`uN`) | Combined `1-sigma` systematic uncertainty and `5x` minimum detectable signal threshold (`uN`) |
| **Safety interlock gate** | HV (`20 to 40 kV DC`), OSHA ozone (`0.1 ppm` 8-hr TWA) / NIOSH (`0.1 ppm` ceiling), `77 K` LN2 `O_2`-depletion & vent checks | Explicit pass/fail list of mandatory interlocks |

## Run

```bash
python3 03_hardware/propulsion_sim/ead_and_torsion_sim.py --dry-run
python3 03_hardware/propulsion_sim/ead_and_torsion_sim.py --self-test
```
