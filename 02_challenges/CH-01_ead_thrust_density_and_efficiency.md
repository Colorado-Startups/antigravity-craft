# CH-01: Electroaerodynamic Thrust Density and Efficiency

## Problem Statement

Solid-state electroaerodynamic (EAD) ionic-wind thrusters have zero moving parts and produce quiet thrust, but suffer a steep trade-off between thrust density (`N/m^2`) and thrust-to-power (`N/kW`). Scaling from fragile indoor demonstrators to useful payloads requires multistaged ducted geometry without arcing.

## Current State

Clock 1 baseline: MIT Xu & Barrett (*Nature*, Nov 2018) flew a `2.45 kg`, `5 m` wingspan EAD aircraft 60 m indoors. Gomez-Vega & Barrett (*AIAA Journal*, Apr 2024) demonstrated an order-of-magnitude thrust-density improvement using multistaged ducted thrusters. EAD relies on ambient air ionization and produces **zero thrust in vacuum**.

## Target Goal

Clock 2 goal: publish an open, reproducible multistaged ducted EAD testbed (`03_hardware/ead_thruster/ead_ionic_wind_model.py`, Board #67 P0) paired with the Combined Benchtop Kit CAD core, measuring repeatable thrust density, thrust-to-power, and pressure scaling.

## Null-Test & Safety Gate

Ambient-air control-volume momentum accounting required; test at reduced pressure to verify ionic-wind scaling toward zero in vacuum. Mandatory HV (`20 to 40 kV DC`) interlocks, current-limited PSU, bleed resistor, insulated enclosure, and OSHA `0.1 ppm` 8-hr TWA / NIOSH `0.1 ppm` ceiling ozone ventilation.

## How to Contribute

Pick up the Board #67 `ead_ionic_wind_model.py` card or share peer-reviewed EAD papers and measured thrust/power curves (including failures and arcing limits) in [Discussions](https://github.com/Colorado-Startups/antigravity-craft/discussions).
