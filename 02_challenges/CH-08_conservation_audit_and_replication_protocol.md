# CH-08: Conservation Audit and Replication Protocol

## Problem Statement

Exotic propulsion literature suffers from cherry-picked positive spikes, missing raw logs, and unpublished null results. Open science needs a single machine-readable telemetry schema that treats clean null runs as first-class contributions.

## Current State

Clock 1 baseline: our 5-gate standard is defined in `01_vision/falsifiability_and_null_test_standard.md`, modeled after TU Dresden SpaceDrive practices. No community-wide JSON Schema or sample null-run dataset exists in this repository yet.

## Target Goal

Clock 2 goal: ship a versioned JSON Schema plus stdlib Python validator (Board #67 P2) capturing voltage, current, ambient pressure, temperature, seismic noise, magnetic field, 180-deg flip flag, dummy-load run, and residual force time series.

## Null-Test & Safety Gate

Any submission omitting control/dummy-load runs, orientation flips, or raw unsmoothed time-series data fails the audit automatically. Safety metadata must log HV interlock verification, ozone ppm reading, and LN2 ventilation status when applicable.

## How to Contribute

Propose schema fields, add stdlib pytest/unittest validation fixtures, or submit anonymized clean null-test datasets from benchtop rigs.
