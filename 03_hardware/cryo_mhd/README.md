# Cryo Flux Pinning & MHD Reality Check (Stdlib)

Standard-library Python reality check covering **Clock 1 YBCO/REBCO 77 K flux pinning** (`CH-05`) and **Clock 3 atmospheric MHD Lorentz lift** (`CH-06`).

**Line-1 honesty note:** True gravitational shielding (including Podkletnov spinning-superconductor claims) and negative-mass antigravity are **unproven in physics today**. Type-II superconductor levitation is electromagnetic flux pinning against a magnetic track or permanent magnet, not gravity shielding.

## What `ybco_mhd_reality_check.py` computes

| Check | Equation | Reality Check |
| --- | --- | --- |
| **Magnetic levitation pressure** | $P_B = B^2 / (2 \mu_0)$ | At `0.5 T`, ideal peak pressure is `~99.5 kPa` (`~9.9 N/cm^2`) over a local magnet track; decays rapidly with gap height |
| **Atmospheric MHD Joule power floor** | $P_{\text{joule}} = F^2 / (\sigma B^2 V)$ | Even assuming optimistic `1 S/m` ionized plasma and excluding ionization energy and cryocooler mass, sea-level Lorentz hover faces steep power penalties |

## Run

```bash
python3 03_hardware/cryo_mhd/ybco_mhd_reality_check.py --dry-run
```

## Cryogenic safety note

`77 K` liquid nitrogen (`LN2`) displaces oxygen when boiling off. Always use room ventilation, an `O_2`-depletion alarm, cryo gloves, face shield, and an **unsealed vessel with pressure-relief venting**.
