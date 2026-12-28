# CH-02: Open Torsion-Balance Null-Test Metrology

## Problem Statement

Micro-Newton (`uN`) and nano-Newton (`nN`) thrust claims routinely collapse into false positives caused by thermal expansion, convection currents, electrostatic attraction, or current-carrying cables interacting with Earth's magnetic field. Makers need an affordable, open-source torsion balance built to falsify bad claims honestly.

## Current State

Clock 1 baseline: Prof. Martin Tajmar's SpaceDrive project at TU Dresden (2021) pushed vacuum torsion-balance limits down to nanonewtons, tracing EMDrive and Mach-Effect anomalies to thermal warping and Lorentz cable artifacts. NIST Boulder maintains Electrostatic Force Balances (EFBs) and Kibble balances for traceable micro-force standards.

## Target Goal

Clock 2 goal: ship an open-source torsion-balance mechanical CAD module and stdlib Python systematic error-budget simulator (`03_hardware/torsion_balance/null_test_error_budget.py`, Board #67 P0) enabling independent builders to verify `>= 5x` signal-to-artifact separation.

## Null-Test & Safety Gate

Every run requires: (1) 180-degree thruster orientation flip, (2) equal-power resistive dummy load, (3) Earth-field Lorentz cable check, (4) seismic/drift baseline logging, and (5) pressure/vacuum sweep. Vacuum chamber implosion shields and HV feedthrough insulation required when running under vacuum.

## How to Contribute

Help calibrate optical/interferometric displacement readouts, refine the Python error budget, or post raw clean null runs under `Show and tell` in [Discussions](https://github.com/Colorado-Startups/antigravity-craft/discussions).
