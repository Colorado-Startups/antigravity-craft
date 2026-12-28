# CH-06: Atmospheric MHD Lorentz Lift

## Problem Statement

Wingless **Regional Field Craft** (Tier 3, 10 to 20+ year horizon) could theoretically manipulate ionized atmospheric air using Lorentz forces (`F = J x B`) driven by compact high-field superconducting magnets. Today, ionization energy cost, Joule heating, and magnet/powerplant mass prevent net hover.

## Current State

Clock 1/3 baseline: MHD plasma actuators and hypersonic flow control are active aerospace research topics. Generating sufficient atmospheric conductivity at sea-level pressure without prohibitive thermal losses and multi-ton magnet/powerplant mass remains unsolved.

## Target Goal

Clock 3 goal: build an honest first-principles MHD trade study and stdlib Python calculator (`flux_pinning_mhd_starter.py`) quantifying required ionization power, magnetic field (`B`), current density (`J`), waste heat, and REBCO magnet mass across sea-level and high-altitude regimes.

## Null-Test & Safety Gate

Every MHD lift claim must balance `J x B` body force against ambient-air momentum flux, power-supply mass, and thermal radiation/convection. High-field magnet quench protection, RF/plasma radiation shielding, and HV/ozone/NOx interlocks apply to any experimental rig.

## How to Contribute

Contribute verified plasma-conductivity models, REBCO mass-scaling data, or open `OpenFOAM` MHD boundary-condition templates.
