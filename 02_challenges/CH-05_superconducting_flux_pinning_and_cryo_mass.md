# CH-05: Superconducting Flux Pinning and Cryo Mass

## Problem Statement

Type-II superconductors (`YBCO`/`REBCO`) cooled below `Tc` enable passive, stable 6-DOF magnetic levitation (flux pinning) without active feedback loops. However, airborne use requires lightweight cryocoolers, high-field magnets, and strict cryogenic safety.

## Current State

Clock 1 baseline: `77 K` liquid-nitrogen YBCO/REBCO flux-pinning levitation is well-established benchtop physics (ETH Zurich, Max Planck, and university labs worldwide). Modern REBCO coated conductors reach high upper critical fields (`>100 T`) and support high-density cryo electric machines and magnetic shielding research.

## Target Goal

Clock 1/3 goal: ship a modular 77 K YBCO flux-pinning bay in the Combined Benchtop Kit CAD (`CH-05` + Board #67 P1 `flux_pinning_mhd_starter.py`) and quantify airborne cryocooler + REBCO mass fractions honestly.

## Null-Test & Safety Gate

Distinguish classical magnetic flux-pinning forces (requiring an external magnet track/guideway) from gravity modification. Mandatory LN2 safety: `O_2`-depletion sensor and active room ventilation, cryogenic gloves and face shield, and **never seal** LN2 vessels (pressure-relief vent required).

## How to Contribute

Add YBCO/REBCO tape mass/thermal-leak spreadsheets, open 3D-printed dewar/foam-bay geometries, or peer-reviewed airborne cryocooler benchmarks.
