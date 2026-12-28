# CH-10: Open Aerospace CAD, CFD, and Blender CI Bridge

## Problem Statement

Heavy aerospace tools (`build123d`, `FreeCAD`, `OpenFOAM`, `SU2`, headless `Blender`) are slow on laptops and break community reproducibility when tied to proprietary licenses or paid cloud services.

## Current State

Clock 1 baseline: `.github/workflows/cloud-test.yml` and `.github/cloud-test.json` are wired to pinned `Colorado-Startups/.github` shared workflows (`python: "3.11"`). Heavy jobs are not yet populated because `03_hardware/` starters are queued on Board #67.

## Target Goal

Clock 1/2 goal: run every Python starter's stdlib `--dry-run` in fast CI (`<30s`, `$0`), and run heavy `build123d` STEP/STL, containerized `OpenFOAM`/`SU2` CFD (apt/container installs, not bare `pip`), and headless `Blender` GLB exports in `.github/cloud-test.json` (Board #67 P2, Issue #8).

## Null-Test & Safety Gate

Verify CFD mesh/convergence residuals and grid independence before comparing thrust numbers against benchtop experiments. Every generated 3D/CAD asset must carry a `CC0 1.0`-compatible entry in `05_3d_vision/provenance.json` with explicit `ai_generated` disclosure. Paid Meshy credits stay deferred per Brand ToS 2.6.

## How to Contribute

Add reproducible Docker/apt container notes for `OpenFOAM`/`SU2` or pick up [Issue #8](https://github.com/Colorado-Startups/antigravity-craft/issues/8) once `craft_chassis.py` lands.
